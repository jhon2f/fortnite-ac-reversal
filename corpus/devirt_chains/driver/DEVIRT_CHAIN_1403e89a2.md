# Devirtualized pseudocode — chain driver_1403e89a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e89a2` |
| seed | `0x38ef4b63f3be592a` |
| insns_emulated | `3525` |
| expected_insns | `917` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f0a9676d706e924` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 6102 |
| stmts after lifting | 2119 |
| constant-only writes before fold | 1087 |
| constant-only writes after fold  | 1087 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 574 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfa393b1e78734104
   rdx = 0xdaf4f91825610ada
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x8f0a9676d706e926
```

## CSE common sub-expressions

```
    t1 = (v3487 * v3341)
    t2 = zext<?>(v3493)
    t3 = zext<?>(v3496)
    t4 = zext<?>(v3504)
    t5 = zext<?>(v3509)
    t6 = (v3526 >> 0x19)
    t7 = zext<?>(v3535)
    t8 = zext<?>(v3538)
    t9 = concat(0x0, (((~(v3555) & ~(v3559)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3563)
   t11 = zext<?>(v3572)
   t12 = (v3573 << 0x19)
   t13 = (v3510 | v3577)
   t14 = zext<?>(v3591)
   t15 = (v3617 >> 0x32)
   t16 = zext<?>(v3626)
   t17 = concat(0x0, (((~(v3644) & ~(v3648)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3664 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3668)
   t20 = zext<?>(v3676)
   t21 = zext<?>(v3684)
   t22 = (v3685 << 0x32)
   t23 = (v3584 & v3700)
   t24 = (v3702 | v3693)
   t25 = (v3718 - v3709)
   t26 = zext<?>(v3841)
   t27 = zext<?>(v3844)
   t28 = concat(0x0, (((~(v3881) & ~(v3885)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3889)
   t30 = zext<?>(v3898)
   t31 = zext<?>(v3907)
   t32 = (v3899 << 0x19)
   t33 = (v3845 | v3915)
   t34 = zext<?>(v3938)
   t35 = concat(0x0, (((~(v3956) & ~(v3960)) == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v3976 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3980)
   t38 = zext<?>(v3988)
   t39 = zext<?>(v3996)
   t40 = (v3922 & v4005)
   t41 = (v3997 << 0x32)
   t42 = (v4007 | v4014)
   t43 = zext<?>(v4028)
   t44 = zext<?>(v4086)
   t45 = zext<?>(v4094)
   t46 = (v3716 - v4021)
   t47 = zext<?>(v4121)
   t48 = concat(extract<63:16>(v4122), (extract<15:0>(v4121) + zext<?>(v4154)))
   t49 = zext<?>(v4168)
   t50 = zext<?>(v4177)
   t51 = zext<?>(v4185)
   t52 = (v4232 * v3341)
   t53 = (v4240 ^ v4238)
   t54 = (v4244 * v4238)
   t55 = (v4255 >> 0x3c)
   t56 = (v4264 >> 0x20)
   t57 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t58 = (v4282 ^ v4280)
   t59 = (v4284 * v4280)
   t60 = (v4295 >> 0x3c)
   t61 = (v4304 >> 0x20)
   t62 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t63 = (v4273 ^ v4251)
   t64 = (v4320 * v4238)
   t65 = (v4313 ^ v4291)
   t66 = (v4331 * v4280)
   t67 = (v4327 ^ v4338)
   t68 = (v4349 ^ v4342)
   t69 = (v4384 ^ v4371)
   t70 = (v4386 * v4371)
   t71 = (v4397 >> 0x3c)
   t72 = (v4406 >> 0x20)
   t73 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t74 = (v4415 ^ v4393)
   t75 = (v4422 * v4371)
   t76 = (v4429 ^ v4338)
   t77 = (v4451 ^ v4433)
   t78 = (v4453 | v4358)
   t79 = concat(0x0, ((v4483 == 1) ? 0x1 : 0x0))
   t80 = (v4489 ^ v4487)
   t81 = (v4491 * v4487)
   t82 = (v4502 >> 0x3c)
   t83 = (v4511 >> 0x20)
   t84 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t85 = (v4520 ^ v4498)
   t86 = (v4534 * v4487)
   t87 = (v4541 ^ v4338)
   t88 = (v4552 ^ v4545)
   t89 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4576)
   t91 = (v4224 * v4577)
   t92 = (v4605 - v4584)
   t93 = (v4584 + v4193)
   t94 = (v4694 * v4588)
   t95 = (v4712 + v4704)
   t96 = (v4702 + v4741)
   t97 = (v4733 - v4741)
   t98 = (v4763 + v4755)
   t99 = (v4782 - v4784)
  t100 = (v4786 + v4775)
  t101 = (v4802 + v4794)
  t102 = (v4814 + v4784)
  t103 = (v5132 ^ v5128)
  t104 = (v5134 * v5128)
  t105 = (v5145 >> 0x3c)
  t106 = (v5154 >> 0x20)
  t107 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t108 = (v5163 ^ v5141)
  t109 = (v5179 * v5128)
  t110 = (v5192 ^ v5190)
  t111 = (v5194 * v5190)
  t112 = (v5205 >> 0x3c)
  t113 = (v5214 >> 0x20)
  t114 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
  t115 = (v5223 ^ v5201)
  t116 = (v5230 * v5190)
  t117 = (v5186 ^ v5237)
  t118 = (v5250 ^ v5248)
  t119 = (v5252 * v5248)
  t120 = (v5263 >> 0x3c)
  t121 = (v5272 >> 0x20)
  t122 = (v5274 >> (zext<64>(extract<7:0>(v5265)) & 0x3f))
  t123 = (v5288 ^ v5241)
  t124 = (v5281 ^ v5259)
  t125 = (v5297 * v5248)
  t126 = (v5304 ^ v5237)
  t127 = (v5130 ^ v5315)
  t128 = (v5317 * v5315)
  t129 = (v5328 >> 0x3c)
  t130 = (v5337 >> 0x20)
  t131 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
  t132 = (v5353 ^ v5308)
  t133 = (v5355 | v5290)
  t134 = (v5346 ^ v5324)
  t135 = (v5369 * v5315)
  t136 = (v5376 ^ v5237)
  t137 = (v5387 ^ v5380)
  t138 = (v5389 | v5362)
  t139 = concat(0x0, ((v5474 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((v5474 == 0) ? 0x1 : 0x0))
  t141 = (v5630 ^ v5628)
  t142 = (v5632 * v5628)
  t143 = (v5643 >> 0x3c)
  t144 = (v5652 >> 0x20)
  t145 = (v5654 >> (zext<64>(extract<7:0>(v5645)) & 0x3f))
  t146 = zext<?>(v5676)
  t147 = (v5661 ^ v5639)
  t148 = (v5684 * v5628)
  t149 = (v5691 ^ v4338)
  t150 = zext<?>(v5704)
  t151 = (v5775 - v5668)
  t152 = (v5777 - v5763)
  t153 = (v5793 + v5785)
  t154 = (v5795 * v5705)
  t155 = (v5763 + v5803)
  t156 = (v5820 - v5807)
  t157 = (v5872 + v5822)
  t158 = (v6223 - v5803)
  t159 = (v6231 - v6051)
  t160 = (v6247 + v6239)
  t161 = (v6257 + v5807)
  t162 = (v6265 + v6051)
  t163 = (v6321 * v6317)
  t164 = (v6327 * v6317)
  t165 = (v6323 + v6315)
  t166 = (v6341 + v6329)
  t167 = (v6329 - v6315)
  t168 = (v6351 - v6390)
  t169 = (v6434 + v6426)
  t170 = (v6333 + v6390)
  t171 = (v6418 - v6390)
  t172 = (v6436 * v6460)
  t173 = (v6444 + v6462)
  t174 = (v6452 - v6462)
  t175 = (v6491 + v6466)
  t176 = concat(extract<63:8>(v6462), 0x0)
  t177 = (v6543 * v6545)
  t178 = (v6551 | v6460)
  t179 = (v6553 * v6545)
  t180 = (v6568 * v6562)
  t181 = (v6570 + v6547)
  t182 = (v6545 * v6566)
  t183 = (v6562 * v6541)
  t184 = (v6594 + v6586)
  t185 = (v6630 + v6574)
  t186 = (v6623 - v6642)
  t187 = (v6652 + v6642)
  t188 = (v6664 | v4351)
  t189 = (v6666 | v4453)
  t190 = (0xa858d + (v6687 + v6296))
  t191 = concat(0x0, ((v6685 == 0) ? 0x1 : 0x0))
  t192 = zext<?>(v6739)
  t193 = (v6749 | v6740)
  t194 = (v6763 * v6756)
  t195 = zext<?>(v6790)
  t196 = (v6798 + v6765)
  t197 = zext<?>(v6808)
  t198 = zext<?>(v6835)
  t199 = zext<?>(v6843)
  t200 = zext<?>(v6888)
  t201 = zext<?>(v6911)
  t202 = zext<?>(v6919)
  t203 = (v6922 * v6920)
  t204 = (v6924 - v6928)
  t205 = (v6940 + v6928)
  t206 = (v6853 - v6944)
  t207 = (v6960 + v6952)
  t208 = (v6970 - v6944)
  t209 = (v6972 + v6862)
  t210 = (v6962 * v6560)
  t211 = (v6980 - v6988)
  t212 = (v7002 + v7000)
  t213 = (v6988 + v6944)
  t214 = (v7016 + v7012)
  t215 = (v5767 - v7081)
  t216 = (v7113 - v7109)
  t217 = (v7129 + v7121)
  t218 = (v7131 * v6560)
  t219 = (v7157 + v7165)
  t220 = (v7230 * v6560)
  t221 = (v7220 - v7238)
  t222 = (v7250 + v7242)
  t223 = (v7242 - v7260)
  t224 = (v7274 + v7272)
  t225 = (v7296 + v7238)
  t226 = (v7304 + v7260)
  t227 = (v7328 + v7320)
  t228 = (v7330 + v6689)
  t229 = (v7380 * v7548)
  t230 = (v7554 >> 0x20)
  t231 = (v7563 >> 0x3c)
  t232 = (v7556 >> (zext<64>(extract<7:0>(v7565)) & 0x3f))
  t233 = (v7572 ^ v7550)
  t234 = (v7579 * v7548)
  t235 = (v7586 ^ v7544)
  t236 = zext<?>(v7599)
  t237 = zext<?>(v7604)
  t238 = (v7404 << 0x5)
  t239 = (v7546 | v7623)
  t240 = zext<?>(v7637)
  t241 = zext<?>(v7640)
  t242 = concat(extract<63:8>(v7641), (extract<7:0>(v7640) ^ 0x26))
  t243 = (v7665 * v7590)
  t244 = (v7671 ^ v7667)
  t245 = (v7698 * v7590)
  t246 = (v7704 ^ v7544)
  t247 = (v7706 ^ v7700)
  t248 = (v7720 * v7590)
  t249 = (v7726 - v7722)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v3341)
  t335 = extract<55:48>(v3341)
  t336 = extract<47:40>(v3341)
  t337 = extract<39:32>(v3341)
  t338 = extract<31:24>(v3341)
  t339 = extract<23:16>(v3341)
  t340 = extract<15:8>(v3341)
  t341 = extract<63:56>(v3371)
  t342 = extract<55:48>(v3371)
  t343 = extract<47:40>(v3371)
  t344 = extract<39:32>(v3371)
  t345 = extract<31:24>(v3371)
  t346 = extract<23:16>(v3371)
  t347 = extract<15:8>(v3371)
  t348 = extract<63:56>(v3397)
  t349 = extract<55:48>(v3397)
  t350 = extract<47:40>(v3397)
  t351 = extract<39:32>(v3397)
  t352 = extract<31:24>(v3397)
  t353 = extract<23:16>(v3397)
  t354 = extract<15:8>(v3397)
  t355 = extract<63:56>(v3410)
  t356 = extract<55:48>(v3410)
  t357 = extract<47:40>(v3410)
  t358 = extract<39:32>(v3410)
  t359 = extract<31:24>(v3410)
  t360 = extract<23:16>(v3410)
  t361 = extract<15:8>(v3410)
  t362 = extract<63:56>(v3436)
  t363 = extract<55:48>(v3436)
  t364 = extract<47:40>(v3436)
  t365 = extract<39:32>(v3436)
  t366 = extract<31:24>(v3436)
  t367 = extract<23:16>(v3436)
  t368 = extract<15:8>(v3436)
  t369 = extract<63:56>(v3449)
  t370 = extract<55:48>(v3449)
  t371 = extract<47:40>(v3449)
  t372 = extract<39:32>(v3449)
  t373 = extract<31:24>(v3449)
  t374 = extract<23:16>(v3449)
  t375 = extract<15:8>(v3449)
  t376 = extract<31:0>(v3489)
  t377 = (v3493 & 0x1fffffc)
  t378 = (v3504 & 0x1ffffff)
  t379 = extract<31:0>(v3528)
  t380 = (v3535 & 0x1ffffff)
  t381 = (v3496 - v3509)
  t382 = extract<31:0>(v3561)
  t383 = extract<31:0>((v3564 + v3528))
  t384 = (v3572 & 0x1ffffff)
  t385 = extract<31:0>(v3619)
  t386 = (v3538 - v3591)
  t387 = (v3563 & 0x1ffffff)
  t388 = (extract<31:0>(v3666) & extract<31:0>(v3561))
  t389 = (v3668 | extract<31:0>(v3650))
  t390 = (v3676 + v3626)
  t391 = (v3841 & 0x1ffffff)
  t392 = (v3496 - v3844)
  t393 = extract<31:0>(v3887)
  t394 = (extract<31:0>(v3528) + v3889)
  t395 = (0x1ffffff & v3898)
  t396 = (v3538 - v3907)
  t397 = (v3889 & 0x1ffffff)
  t398 = (extract<31:0>(v3978) & extract<31:0>(v3887))
  t399 = (v3980 | extract<31:0>(v3962))
  t400 = (v3988 + v3938)
  t401 = (extract<31:0>(v3449) * 0xd84d1eb9)
  t402 = extract<63:56>(v4029)
  t403 = extract<55:48>(v4029)
  t404 = extract<47:40>(v4029)
  t405 = extract<39:32>(v4029)
  t406 = extract<31:24>(v4028)
  t407 = extract<23:16>(v4028)
  t408 = extract<15:8>(v4028)
  t409 = (v4028 & 0xfffff)
  t410 = (v4028 >> 0x14)
  t411 = extract<31:0>(v4160)
  t412 = (v4168 << 0x14)
  t413 = (v4177 | v4094)
  t414 = extract<63:56>(v4351)
  t415 = extract<55:48>(v4351)
  t416 = extract<47:40>(v4351)
  t417 = extract<39:32>(v4351)
  t418 = extract<31:24>(v4351)
  t419 = extract<23:16>(v4351)
  t420 = extract<15:8>(v4351)
  t421 = extract<63:56>(v4242)
  t422 = extract<55:48>(v4242)
  t423 = extract<47:40>(v4242)
  t424 = extract<39:32>(v4242)
  t425 = extract<31:24>(v4242)
  t426 = extract<23:16>(v4242)
  t427 = extract<15:8>(v4242)
  t428 = extract<63:56>(v4338)
  t429 = extract<55:48>(v4338)
  t430 = extract<47:40>(v4338)
  t431 = extract<39:32>(v4338)
  t432 = extract<31:24>(v4338)
  t433 = extract<23:16>(v4338)
  t434 = extract<15:8>(v4338)
  t435 = extract<63:56>(v4453)
  t436 = extract<55:48>(v4453)
  t437 = extract<47:40>(v4453)
  t438 = extract<39:32>(v4453)
  t439 = extract<31:24>(v4453)
  t440 = extract<23:16>(v4453)
  t441 = extract<15:8>(v4453)
  t442 = extract<31:24>(v4185)
  t443 = extract<23:16>(v4185)
  t444 = extract<15:8>(v4185)
  t445 = extract<63:56>(v4554)
  t446 = extract<55:48>(v4554)
  t447 = extract<47:40>(v4554)
  t448 = extract<39:32>(v4554)
  t449 = extract<31:24>(v4554)
  t450 = extract<23:16>(v4554)
  t451 = extract<15:8>(v4554)
  t452 = (extract<31:0>(v4574) & extract<31:0>(v4485))
  t453 = extract<63:56>(v4577)
  t454 = extract<55:48>(v4577)
  t455 = extract<47:40>(v4577)
  t456 = extract<39:32>(v4577)
  t457 = extract<31:24>(v4576)
  t458 = extract<23:16>(v4576)
  t459 = extract<15:8>(v4576)
  t460 = extract<63:56>(v4818)
  t461 = extract<55:48>(v4818)
  t462 = extract<47:40>(v4818)
  t463 = extract<39:32>(v4818)
  t464 = extract<31:24>(v4818)
  t465 = extract<23:16>(v4818)
  t466 = extract<15:8>(v4818)
  t467 = ((v5474 == 0) ? 0x1 : 0x0)
  t468 = extract<31:0>(v5478)
  t469 = (extract<31:0>(v5476) | v4576)
  t470 = (v5676 & 0x1)
  t471 = extract<63:56>(v5705)
  t472 = extract<55:48>(v5705)
  t473 = extract<47:40>(v5705)
  t474 = extract<39:32>(v5705)
  t475 = extract<31:24>(v5704)
  t476 = extract<23:16>(v5704)
  t477 = extract<15:8>(v5704)
  t478 = extract<63:56>(v5807)
  t479 = extract<55:48>(v5807)
  t480 = extract<47:40>(v5807)
  t481 = extract<39:32>(v5807)
  t482 = extract<31:24>(v5807)
  t483 = extract<23:16>(v5807)
  t484 = extract<15:8>(v5807)
  t485 = extract<63:56>(v6689)
  t486 = extract<55:48>(v6689)
  t487 = extract<47:40>(v6689)
  t488 = extract<39:32>(v6689)
  t489 = extract<31:24>(v6689)
  t490 = extract<23:16>(v6689)
  t491 = extract<15:8>(v6689)
  t492 = extract<63:56>(v6495)
  t493 = extract<55:48>(v6495)
  t494 = extract<47:40>(v6495)
  t495 = extract<39:32>(v6495)
  t496 = extract<31:24>(v6495)
  t497 = extract<23:16>(v6495)
  t498 = extract<15:8>(v6495)
  t499 = extract<63:56>(v6634)
  t500 = extract<55:48>(v6634)
  t501 = extract<47:40>(v6634)
  t502 = extract<39:32>(v6634)
  t503 = extract<31:24>(v6634)
  t504 = extract<23:16>(v6634)
  t505 = extract<15:8>(v6634)
  t506 = extract<63:56>(v6656)
  t507 = extract<55:48>(v6656)
  t508 = extract<47:40>(v6656)
  t509 = extract<39:32>(v6656)
  t510 = extract<31:24>(v6656)
  t511 = extract<23:16>(v6656)
  t512 = extract<15:8>(v6656)
  t513 = (extract<31:0>(v6737) & extract<31:0>(v5478))
  t514 = (v4028 << 0x13)
  t515 = (v6790 ^ v4028)
  t516 = (v6808 >> 0x7)
  t517 = (v6835 ^ v6808)
  t518 = (v6843 << 0x1b)
  t519 = (v6888 ^ v6843)
  t520 = ~(v6911)
  t521 = extract<63:56>(v7024)
  t522 = extract<55:48>(v7024)
  t523 = extract<47:40>(v7024)
  t524 = extract<39:32>(v7024)
  t525 = extract<31:24>(v7024)
  t526 = extract<23:16>(v7024)
  t527 = extract<15:8>(v7024)
  t528 = extract<63:56>(v7169)
  t529 = extract<55:48>(v7169)
  t530 = extract<47:40>(v7169)
  t531 = extract<39:32>(v7169)
  t532 = extract<31:24>(v7169)
  t533 = extract<23:16>(v7169)
  t534 = extract<15:8>(v7169)
  t535 = extract<63:56>(v7410)
  t536 = extract<55:48>(v7410)
  t537 = extract<47:40>(v7410)
  t538 = extract<39:32>(v7410)
  t539 = extract<31:24>(v7410)
  t540 = extract<23:16>(v7410)
  t541 = extract<15:8>(v7410)
  t542 = extract<63:56>(v7386)
  t543 = extract<55:48>(v7386)
  t544 = extract<47:40>(v7386)
  t545 = extract<39:32>(v7386)
  t546 = extract<31:24>(v7386)
  t547 = extract<23:16>(v7386)
  t548 = extract<15:8>(v7386)
  t549 = extract<63:56>(v7394)
  t550 = extract<55:48>(v7394)
  t551 = extract<47:40>(v7394)
  t552 = extract<39:32>(v7394)
  t553 = extract<31:24>(v7394)
  t554 = extract<23:16>(v7394)
  t555 = extract<15:8>(v7394)
  t556 = extract<63:56>(v7426)
  t557 = extract<55:48>(v7426)
  t558 = extract<47:40>(v7426)
  t559 = extract<39:32>(v7426)
  t560 = extract<31:24>(v7426)
  t561 = extract<23:16>(v7426)
  t562 = extract<15:8>(v7426)
  t563 = extract<63:56>(v7416)
  t564 = extract<55:48>(v7416)
  t565 = extract<47:40>(v7416)
  t566 = extract<39:32>(v7416)
  t567 = extract<31:24>(v7416)
  t568 = extract<23:16>(v7416)
  t569 = extract<15:8>(v7416)
  t570 = extract<63:56>(v7424)
  t571 = extract<55:48>(v7424)
  t572 = extract<47:40>(v7424)
  t573 = extract<39:32>(v7424)
  t574 = extract<31:24>(v7424)
  t575 = extract<23:16>(v7424)
  t576 = extract<15:8>(v7424)
  t577 = (extract<31:0>(v7590) * 0xffff8f4c)
  t578 = (v7599 ^ 0x80f2)
  t579 = -(extract<15:0>(v7604))
  t580 = extract<31:0>((v7590 + (v7590 * 0x8)))
  t581 = -(v7637)
  t582 = extract<15:8>(v7680)
  t583 = extract<7:0>(v7680)
  t584 = extract<15:0>(v7680)
  t585 = extract<7:0>(v7722)
  t586 = (0x2 * extract<7:0>(v7722))
  t587 = (0x3 * extract<7:0>(v7722))
  t588 = (0x4 * extract<7:0>(v7722))
  t589 = (0x5 * extract<7:0>(v7722))
  t590 = (0x6 * extract<7:0>(v7722))
  t591 = (0x7 * extract<7:0>(v7722))
  t592 = (0x8 * extract<7:0>(v7722))
  t593 = (0x9 * extract<7:0>(v7722))
  t594 = (0xa * extract<7:0>(v7722))
  t595 = (0xb * extract<7:0>(v7722))
  t596 = (0xc * extract<7:0>(v7722))
  t597 = (0xd * extract<7:0>(v7722))
  t598 = (0xe * extract<7:0>(v7722))
  t599 = (0xf * extract<7:0>(v7722))
  t600 = (0x10 * extract<7:0>(v7722))
  t601 = (0x11 * extract<7:0>(v7722))
  t602 = (0x12 * extract<7:0>(v7722))
  t603 = (0x13 * extract<7:0>(v7722))
  t604 = (0x14 * extract<7:0>(v7722))
  t605 = (0x15 * extract<7:0>(v7722))
  t606 = (0x16 * extract<7:0>(v7722))
  t607 = (0x17 * extract<7:0>(v7722))
  t608 = (0x18 * extract<7:0>(v7722))
  t609 = (0x19 * extract<7:0>(v7722))
  t610 = (0x1a * extract<7:0>(v7722))
  t611 = (0x1b * extract<7:0>(v7722))
  t612 = (0x1c * extract<7:0>(v7722))
  t613 = (0x1d * extract<7:0>(v7722))
  t614 = (0x1e * extract<7:0>(v7722))
  t615 = (0x1f * extract<7:0>(v7722))
  t616 = (0x20 * extract<7:0>(v7722))
  t617 = (0x21 * extract<7:0>(v7722))
  t618 = (0x22 * extract<7:0>(v7722))
  t619 = (0x23 * extract<7:0>(v7722))
  t620 = (0x24 * extract<7:0>(v7722))
  t621 = (0x25 * extract<7:0>(v7722))
  t622 = (0x26 * extract<7:0>(v7722))
  t623 = (0x27 * extract<7:0>(v7722))
  t624 = (0x28 * extract<7:0>(v7722))
  t625 = (0x29 * extract<7:0>(v7722))
  t626 = (0x2a * extract<7:0>(v7722))
  t627 = (0x2b * extract<7:0>(v7722))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bf917: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410e1931: mov rbp, rsp
    rbp = v2770;

    // 0x1410e193b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410e1947: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1410e1973: mov r9, rdi
    r9 = v2844;

    // 0x1410e197a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1410e19b6: or rax, r9
    rax = v2846;

    // 0x1410e19b9: mov rsi, rax
    rsi = v2916;

    // 0x1410e19ca: mov rdx, rax
    rdx = v2944;

    // 0x1410e19cd: mov rbx, rax
    rbx = v2944;

    // 0x1410e19e0: imul rax, rsi
    rax = v2960;

    // 0x1410e19f1: mov rdx, rdi
    rdx = v2859;

    // 0x1410e19f4: xor rdi, rsi
    rdi = v2980;

    // 0x1410e19fb: mov rcx, rdi
    rcx = v2991;

    // 0x1410e1a02: mov r8, rdi
    r8 = v2991;

    // 0x1410e1a16: mov r10, rdx
    r10 = v2982;

    // 0x1410e1a19: mov r11, rdx
    r11 = v2982;

    // 0x1410e1a1c: xor r10, r9
    r10 = v3020;

    // 0x1410e1a23: mov rcx, r10
    rcx = v3033;

    // 0x1410e1a2a: mov rdx, r10
    rdx = v3033;

    // 0x1410e1a5c: mov r8, r11
    r8 = v3024;

    // 0x1410e1a5f: xor r8, rdi
    r8 = v3101;

    // 0x1410e1a66: mov rcx, r8
    rcx = v3112;

    // 0x1410e1a6d: mov r9, r8
    r9 = v3112;

    // 0x1410e1a98: mov r9, r11
    r9 = v3024;

    // 0x1410e1a9f: xor r9, r8
    r9 = v3168;

    // 0x1410e1aa6: mov rcx, r9
    rcx = v3190;

    // 0x1410e1aad: mov r10, r9
    r10 = v3190;

    // 0x1410e1ae2: mov r9, r11
    r9 = v3024;

    // 0x1410e1ae5: xor r9, rdi
    r9 = v3262;

    // 0x1410e1aec: mov rcx, r9
    rcx = v3273;

    // 0x1410e1af3: mov r10, r9
    r10 = v3273;

    // 0x1410e1b1f: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1410e1b2f: mov rsi, rcx
    rsi = v3354;

    // 0x1410e1b36: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1410e1b4b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1410e1b54: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1410e1b60: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1410e1b6c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1410e1b7b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1410e1b8a: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1410e1b9c: add rdx, rsi
    rdx = v3462;

    // 0x1410e1bb0: imul r8, rdi
    r8 = t1;

    // 0x1410e1bb4: mov edx, r8d
    rdx = t2;

    // 0x1410e1bb7: and edx, 0x1fffffc
    rdx = t3;

    // 0x1410e1bbd: lea eax, [r10 + r8]
    rax = t4;

    // 0x1410e1bc6: and eax, ecx
    rax = t5;

    // 0x1410e1bc8: mov r14, r10
    r14 = v3466;

    // 0x1410e1bcf: mov r15, r8
    r15 = v3489;

    // 0x1410e1bd2: shr r15, 0x19
    r15 = t6;

    // 0x1410e1bd6: mov esi, r15d
    rsi = t7;

    // 0x1410e1bd9: and esi, ecx
    rsi = t8;

    // 0x1410e1be0: seta r13b
    r13 = t9;

    // 0x1410e1be4: add r14d, r13d
    r14 = t10;

    // 0x1410e1be7: lea edi, [r14 + r15]
    rdi = t11;

    // 0x1410e1beb: mov r9d, edi
    r9 = t11;

    // 0x1410e1bee: shl rdi, 0x19
    rdi = t12;

    // 0x1410e1bf2: or rax, rdi
    rax = t13;

    // 0x1410e1bf5: and r9d, ecx
    r9 = t14;

    // 0x1410e1c03: mov r12, r8
    r12 = v3489;

    // 0x1410e1c06: shr r12, 0x32
    r12 = t15;

    // 0x1410e1c0a: add r10d, r12d
    r10 = t16;

    // 0x1410e1c12: seta dil
    rdi = t17;

    // 0x1410e1c20: sete r9b
    r9 = t18;

    // 0x1410e1c24: and r9d, r13d
    r9 = t19;

    // 0x1410e1c27: or r9d, edi
    r9 = t20;

    // 0x1410e1c2a: add r9d, r10d
    r9 = t21;

    // 0x1410e1c2d: shl r9, 0x32
    r9 = t22;

    // 0x1410e1c3b: and rax, rdi
    rax = t23;

    // 0x1410e1c3e: or rax, r9
    rax = t24;

    // 0x1410e1c41: mov r11, rbx
    r11 = v2948;

    // 0x1410e1c44: mov rdi, rbx
    rdi = v2948;

    // 0x1410e1c47: sub rdi, rax
    rdi = t25;

    // 0x1410e1c4a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2916;

    // 0x1410e1c4e: imul rdi, rbx
    rdi = v3720;

    // 0x1410e1c5f: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x1410e1c66: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x1410e1c6a: mov r14, r13
    r14 = v3747;

    // 0x1410e1c84: imul r9, qword ptr [rbp - 0x10]
    r9 = v3780;

    // 0x1410e1cac: imul r10, qword ptr [rbp - 0x20]
    r10 = v3819;

    // 0x1410e1cb5: lea r10d, [rdi + r8]
    r10 = t26;

    // 0x1410e1cb9: and r10d, ecx
    r10 = t27;

    // 0x1410e1cbc: mov r9, rdi
    r9 = v3839;

    // 0x1410e1cd0: seta r8b
    r8 = t28;

    // 0x1410e1cd4: add r9d, r8d
    r9 = t29;

    // 0x1410e1cd7: add r15d, r9d
    r15 = t30;

    // 0x1410e1cda: and ecx, r15d
    rcx = t31;

    // 0x1410e1cdd: shl r15, 0x19
    r15 = t32;

    // 0x1410e1ce1: or r10, r15
    r10 = t33;

    // 0x1410e1ce4: mov rdx, rdi
    rdx = v3839;

    // 0x1410e1ceb: add edx, r12d
    rdx = t34;

    // 0x1410e1cf2: seta dil
    rdi = t35;

    // 0x1410e1cff: sete cl
    rcx = t36;

    // 0x1410e1d02: and ecx, r8d
    rcx = t37;

    // 0x1410e1d05: or ecx, edi
    rcx = t38;

    // 0x1410e1d07: add ecx, edx
    rcx = t39;

    // 0x1410e1d13: and r10, rdx
    r10 = t40;

    // 0x1410e1d16: shl rcx, 0x32
    rcx = t41;

    // 0x1410e1d1a: or r10, rcx
    r10 = t42;

    // 0x1410e1d1d: imul edx, dword ptr [rbp - 0x90], 0xd84d1eb9
    rdx = t43;

    // 0x1410e1d2d: lea ecx, [rax + rdx]
    rcx = t43;

    // 0x1410e1d30: mov rsi, rdx
    rsi = v4029;

    // 0x1410e1d3a: mov edi, ecx
    rdi = t43;

    // 0x1410e1d3c: sub ecx, r8d
    rcx = t43;

    // 0x1410e1d3f: sub ecx, r8d
    rcx = t43;

    // 0x1410e1d4d: and edi, edx
    rdi = t44;

    // 0x1410e1d4f: and ecx, edx
    rcx = t45;

    // 0x1410e1d51: sub r11, r10
    r11 = t46;

    // 0x1410e1d54: imul r11, rbx
    r11 = v4102;

    // 0x1410e1d5b: shr esi, 0x14
    rsi = t47;

    // 0x1410e1d6c: adc si, ax
    rsi = t48;

    // 0x1410e1d6f: sub esi, r8d
    rsi = t49;

    // 0x1410e1d72: shl esi, 0x14
    rsi = t50;

    // 0x1410e1d75: or esi, ecx
    rsi = t51;

    // 0x1410e1d7e: mov r12, r13
    r12 = v3747;

    // 0x1410e1dac: imul rax, qword ptr [rbp - 0x88]
    rax = t52;

    // 0x1410e1dbe: mov r8, rax
    r8 = v4234;

    // 0x1410e1dc1: mov rbx, rax
    rbx = v4234;

    // 0x1410e1dc4: xor r8, rdi
    r8 = t53;

    // 0x1410e1dc7: imul r8, rdi
    r8 = t54;

    // 0x1410e1dcb: mov rcx, r8
    rcx = v4251;

    // 0x1410e1dce: shr rcx, 0x3c
    rcx = t55;

    // 0x1410e1dd2: mov rax, r8
    rax = v4251;

    // 0x1410e1dd5: shr rax, 0x20
    rax = t56;

    // 0x1410e1dd9: shr rax, cl
    rax = t57;

    // 0x1410e1de6: mov r9, rbx
    r9 = v4242;

    // 0x1410e1de9: xor r9, rdx
    r9 = t58;

    // 0x1410e1dec: imul r9, rdx
    r9 = t59;

    // 0x1410e1df0: mov rcx, r9
    rcx = v4291;

    // 0x1410e1df3: shr rcx, 0x3c
    rcx = t60;

    // 0x1410e1df7: mov r14, r9
    r14 = v4291;

    // 0x1410e1dfa: shr r14, 0x20
    r14 = t61;

    // 0x1410e1dfe: shr r14, cl
    r14 = t62;

    // 0x1410e1e01: xor rax, r8
    rax = t63;

    // 0x1410e1e04: imul rax, rdi
    rax = t64;

    // 0x1410e1e08: xor r14, r9
    r14 = t65;

    // 0x1410e1e0b: imul r14, rdx
    r14 = t66;

    // 0x1410e1e0f: xor rax, r14
    rax = t67;

    // 0x1410e1e1c: xor rcx, rax
    rcx = t68;

    // 0x1410e1e1f: mov r8, rcx
    r8 = v4351;

    // 0x1410e1e37: mov rdx, rbx
    rdx = v4242;

    // 0x1410e1e3a: xor rdx, rax
    rdx = t69;

    // 0x1410e1e3d: imul rdx, rax
    rdx = t70;

    // 0x1410e1e41: mov rcx, rdx
    rcx = v4393;

    // 0x1410e1e44: shr rcx, 0x3c
    rcx = t71;

    // 0x1410e1e48: mov rdi, rdx
    rdi = v4393;

    // 0x1410e1e4b: shr rdi, 0x20
    rdi = t72;

    // 0x1410e1e4f: shr rdi, cl
    rdi = t73;

    // 0x1410e1e52: xor rdi, rdx
    rdi = t74;

    // 0x1410e1e55: imul rdi, rax
    rdi = t75;

    // 0x1410e1e59: xor rdi, r14
    rdi = t76;

    // 0x1410e1e6a: xor rcx, rdi
    rcx = t77;

    // 0x1410e1e76: or rcx, r8
    rcx = t78;

    // 0x1410e1e79: sete al
    rax = t79;

    // 0x1410e1e86: mov rdi, rbx
    rdi = v4242;

    // 0x1410e1e89: xor rdi, rdx
    rdi = t80;

    // 0x1410e1e8c: imul rdi, rdx
    rdi = t81;

    // 0x1410e1e90: mov rcx, rdi
    rcx = v4498;

    // 0x1410e1e93: shr rcx, 0x3c
    rcx = t82;

    // 0x1410e1e97: mov r8, rdi
    r8 = v4498;

    // 0x1410e1e9a: shr r8, 0x20
    r8 = t83;

    // 0x1410e1e9e: shr r8, cl
    r8 = t84;

    // 0x1410e1ea5: xor r8, rdi
    r8 = t85;

    // 0x1410e1ea8: imul r8, rdx
    r8 = t86;

    // 0x1410e1eac: xor r8, r14
    r8 = t87;

    // 0x1410e1eb9: xor rcx, r8
    rcx = t88;

    // 0x1410e1ec8: sete cl
    rcx = t89;

    // 0x1410e1ecb: and ecx, eax
    rcx = t90;

    // 0x1410e1ecd: imul r13, rcx
    r13 = t91;

    // 0x1410e1ed1: mov r8, rcx
    r8 = v4577;

    // 0x1410e1ee2: mov rax, r9
    rax = v4601;

    // 0x1410e1ee8: sub rax, r13
    rax = t92;

    // 0x1410e1eeb: imul rax, qword ptr [rbp - 0x18]
    rax = v4613;

    // 0x1410e1efa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x1410e1f0b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3423;

    // 0x1410e1f15: add r13, r15
    r13 = t93;

    // 0x1410e1f39: mov rdx, r9
    rdx = v4601;

    // 0x1410e1f3f: imul rcx, r8
    rcx = t94;

    // 0x1410e1f43: add rcx, r15
    rcx = t95;

    // 0x1410e1f57: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4716;

    // 0x1410e1f5c: add rdx, rcx
    rdx = t96;

    // 0x1410e1f5f: mov r8, rdx
    r8 = v4745;

    // 0x1410e1f62: sub rax, rcx
    rax = t97;

    // 0x1410e1f6f: add rcx, rax
    rcx = t98;

    // 0x1410e1f7f: mov rdx, rsi
    rdx = v4638;

    // 0x1410e1f82: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3397;

    // 0x1410e1f86: sub rdx, rsi
    rdx = t99;

    // 0x1410e1f89: add rdx, rax
    rdx = t100;

    // 0x1410e1f96: add rax, rdx
    rax = t101;

    // 0x1410e1f99: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2844;

    // 0x1410e1f9d: imul rax, rdx
    rax = v4804;

    // 0x1410e1fa1: add rax, rsi
    rax = t102;

    // 0x1410e1fa4: imul rcx, rdx
    rcx = v4765;

    // 0x1410e1fcd: mov r10, rdi
    r10 = v4627;

    // 0x1410e1fde: mov r12, qword ptr [rbp - 0x30]
    r12 = v3384;

    // 0x1410e1fe2: mov rdi, r12
    rdi = v4878;

    // 0x1410e1fec: mov rcx, rdi
    rcx = v4889;

    // 0x1410e1ff3: mov rax, rdi
    rax = v4889;

    // 0x1410e2007: mov r9, r12
    r9 = v4878;

    // 0x1410e2011: mov rcx, r9
    rcx = v4929;

    // 0x1410e2018: mov r15, r9
    r15 = v4929;

    // 0x1410e201f: shr r15, cl
    r15 = v4944;

    // 0x1410e204a: mov rdi, r12
    rdi = v4878;

    // 0x1410e2054: mov rcx, rdi
    rcx = v5007;

    // 0x1410e205b: mov r8, rdi
    r8 = v5007;

    // 0x1410e2086: mov r9, r12
    r9 = v4878;

    // 0x1410e2090: mov rcx, r9
    rcx = v5074;

    // 0x1410e2097: mov rax, r9
    rax = v5074;

    // 0x1410e20b8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3410;

    // 0x1410e20bc: mov r9, rdx
    r9 = v5130;

    // 0x1410e20bf: xor r9, r8
    r9 = t103;

    // 0x1410e20c2: imul r9, r8
    r9 = t104;

    // 0x1410e20c6: mov rcx, r9
    rcx = v5141;

    // 0x1410e20c9: shr rcx, 0x3c
    rcx = t105;

    // 0x1410e20cd: mov r14, r9
    r14 = v5141;

    // 0x1410e20d0: shr r14, 0x20
    r14 = t106;

    // 0x1410e20d4: shr r14, cl
    r14 = t107;

    // 0x1410e20e4: xor r14, r9
    r14 = t108;

    // 0x1410e20e7: imul r14, r8
    r14 = t109;

    // 0x1410e20f5: mov r8, rdx
    r8 = v5130;

    // 0x1410e20f8: xor r8, rax
    r8 = t110;

    // 0x1410e20fb: imul r8, rax
    r8 = t111;

    // 0x1410e20ff: mov rcx, r8
    rcx = v5201;

    // 0x1410e2102: shr rcx, 0x3c
    rcx = t112;

    // 0x1410e2106: mov rbx, r8
    rbx = v5201;

    // 0x1410e2109: shr rbx, 0x20
    rbx = t113;

    // 0x1410e210d: shr rbx, cl
    rbx = t114;

    // 0x1410e2110: xor rbx, r8
    rbx = t115;

    // 0x1410e2113: imul rbx, rax
    rbx = t116;

    // 0x1410e2117: xor r14, rbx
    r14 = t117;

    // 0x1410e2124: mov r9, rdx
    r9 = v5130;

    // 0x1410e2127: xor r9, r8
    r9 = t118;

    // 0x1410e212a: imul r9, r8
    r9 = t119;

    // 0x1410e212e: mov rcx, r9
    rcx = v5259;

    // 0x1410e2131: shr rcx, 0x3c
    rcx = t120;

    // 0x1410e2135: mov rax, r9
    rax = v5259;

    // 0x1410e2138: shr rax, 0x20
    rax = t121;

    // 0x1410e213c: shr rax, cl
    rax = t122;

    // 0x1410e2149: xor r11, r14
    r11 = t123;

    // 0x1410e214c: xor rax, r9
    rax = t124;

    // 0x1410e214f: imul rax, r8
    rax = t125;

    // 0x1410e2153: xor rax, rbx
    rax = t126;

    // 0x1410e2160: xor rdx, r8
    rdx = t127;

    // 0x1410e2163: imul rdx, r8
    rdx = t128;

    // 0x1410e2167: mov rcx, rdx
    rcx = v5324;

    // 0x1410e216a: shr rcx, 0x3c
    rcx = t129;

    // 0x1410e216e: mov r9, rdx
    r9 = v5324;

    // 0x1410e2171: shr r9, 0x20
    r9 = t130;

    // 0x1410e2175: shr r9, cl
    r9 = t131;

    // 0x1410e2182: xor rcx, rax
    rcx = t132;

    // 0x1410e2185: or rcx, r11
    rcx = t133;

    // 0x1410e2188: xor r9, rdx
    r9 = t134;

    // 0x1410e218b: imul r9, r8
    r9 = t135;

    // 0x1410e218f: xor r9, rbx
    r9 = t136;

    // 0x1410e219c: xor rax, r9
    rax = t137;

    // 0x1410e219f: mov rbx, r10
    rbx = v4872;

    // 0x1410e21ac: mov r9, qword ptr [rbp - 0x70]
    r9 = v3354;

    // 0x1410e21b0: mov r10, r9
    r10 = v5418;

    // 0x1410e21c7: sub r14, r9
    r14 = v5441;

    // 0x1410e21ca: imul r14, r11
    r14 = v5443;

    // 0x1410e21d3: or rax, rcx
    rax = t138;

    // 0x1410e21d6: sete r8b
    r8 = t139;

    // 0x1410e21da: setne dl
    rdx = t140;

    // 0x1410e21ef: mov rsi, rax
    rsi = v5507;

    // 0x1410e2200: mov rdx, r12
    rdx = v4878;

    // 0x1410e220a: mov rcx, rdx
    rcx = v5538;

    // 0x1410e2211: mov rdi, rdx
    rdi = v5538;

    // 0x1410e2225: sub rdi, r9
    rdi = v5578;

    // 0x1410e222c: mov rax, rdi
    rax = v5585;

    // 0x1410e224d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4242;

    // 0x1410e2251: xor rdx, rax
    rdx = t141;

    // 0x1410e2254: imul rdx, rax
    rdx = t142;

    // 0x1410e2258: mov rcx, rdx
    rcx = v5639;

    // 0x1410e225b: shr rcx, 0x3c
    rcx = t143;

    // 0x1410e225f: mov r12, rdx
    r12 = v5639;

    // 0x1410e2262: shr r12, 0x20
    r12 = t144;

    // 0x1410e2266: shr r12, cl
    r12 = t145;

    // 0x1410e2269: add r11, r14
    r11 = v5451;

    // 0x1410e226c: or r8d, dword ptr [rbp - 0xa0]
    r8 = t146;

    // 0x1410e2273: xor r12, rdx
    r12 = t147;

    // 0x1410e2276: imul r12, rax
    r12 = t148;

    // 0x1410e227a: xor r12, qword ptr [rbp - 0x48]
    r12 = t149;

    // 0x1410e227e: mov rax, qword ptr [rbp - 0x10]
    rax = v2878;

    // 0x1410e2282: and r8d, eax
    r8 = t150;

    // 0x1410e228b: mov r14, r10
    r14 = v5422;

    // 0x1410e22a5: imul r15, rax
    r15 = v5742;

    // 0x1410e22a9: sub r12, r9
    r12 = v5695;

    // 0x1410e22ac: mov rax, r12
    rax = v5767;

    // 0x1410e22af: sub rax, r11
    rax = t151;

    // 0x1410e22b2: sub rax, r15
    rax = t152;

    // 0x1410e22bf: add r10, rax
    r10 = t153;

    // 0x1410e22c2: imul r10, r8
    r10 = t154;

    // 0x1410e22c6: lea rax, [r15 + r10]
    rax = t155;

    // 0x1410e22ce: mov r8, r14
    r8 = v5732;

    // 0x1410e22d1: sub r8, rax
    r8 = t156;

    // 0x1410e22de: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3024;

    // 0x1410e22e2: mov rax, rbx
    rax = v5832;

    // 0x1410e22e5: xor rax, r9
    rax = v5830;

    // 0x1410e22ec: mov rcx, rax
    rcx = v5843;

    // 0x1410e22f3: mov rdx, rax
    rdx = v5843;

    // 0x1410e2307: add r13, r8
    r13 = t157;

    // 0x1410e231b: mov r8, rbx
    r8 = v5832;

    // 0x1410e231e: xor r8, rax
    r8 = v5893;

    // 0x1410e2325: mov rcx, r8
    rcx = v5904;

    // 0x1410e232c: mov r9, r8
    r9 = v5904;

    // 0x1410e234a: mov rax, rbx
    rax = v5832;

    // 0x1410e234d: xor rax, rsi
    rax = v5951;

    // 0x1410e2354: mov rcx, rax
    rcx = v5962;

    // 0x1410e235b: mov r8, rax
    r8 = v5962;

    // 0x1410e2389: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x1410e238d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2844;

    // 0x1410e239c: imul r13, rsi
    r13 = v5874;

    // 0x1410e23b1: mov r9, rbx
    r9 = v5832;

    // 0x1410e23b4: xor r9, rax
    r9 = v6064;

    // 0x1410e23bb: mov rcx, r9
    rcx = v6075;

    // 0x1410e23c2: mov rsi, r9
    rsi = v6075;

    // 0x1410e23eb: mov r9, rcx
    r9 = v6146;

    // 0x1410e23f8: xor rbx, rdi
    rbx = v6150;

    // 0x1410e23ff: mov rcx, rbx
    rcx = v6159;

    // 0x1410e2406: mov rsi, rbx
    rsi = v6159;

    // 0x1410e2427: sub rsi, r10
    rsi = t158;

    // 0x1410e242a: sub rsi, r13
    rsi = t159;

    // 0x1410e2437: add rax, rsi
    rax = t160;

    // 0x1410e2441: add r11, qword ptr [rbp - 0x40]
    r11 = t161;

    // 0x1410e2445: add r11, r13
    r11 = t162;

    // 0x1410e2450: add r11, rax
    r11 = v6273;

    // 0x1410e2453: mov r15, qword ptr [rbp - 0x38]
    r15 = v5507;

    // 0x1410e2457: or r15, qword ptr [rbp - 0x18]
    r15 = v5400;

    // 0x1410e245b: mov rax, r15
    rax = v6306;

    // 0x1410e245e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3341;

    // 0x1410e2465: imul rax, rdx
    rax = v6315;

    // 0x1410e2473: imul rcx, rax
    rcx = t163;

    // 0x1410e2481: imul r10, rax
    r10 = t164;

    // 0x1410e2485: add rcx, rdx
    rcx = t165;

    // 0x1410e2492: add r8, r10
    r8 = t166;

    // 0x1410e2495: sub r10, rdx
    r10 = t167;

    // 0x1410e24a2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2805;

    // 0x1410e24ba: mov r13, qword ptr [rbp - 0x30]
    r13 = v5750;

    // 0x1410e24be: imul r8, r13
    r8 = v6343;

    // 0x1410e24d2: add rdx, r10
    rdx = v6351;

    // 0x1410e24d5: sub r10, r8
    r10 = t168;

    // 0x1410e24e2: add rsi, r10
    rsi = t169;

    // 0x1410e24e5: add rcx, r8
    rcx = t170;

    // 0x1410e24e8: sub rdx, r8
    rdx = t171;

    // 0x1410e24eb: mov r14, qword ptr [rbp - 0x48]
    r14 = v5705;

    // 0x1410e24ef: imul rsi, r14
    rsi = t172;

    // 0x1410e24f3: add rcx, rsi
    rcx = t173;

    // 0x1410e24f6: sub rdx, rsi
    rdx = t174;

    // 0x1410e24f9: mov r10, r9
    r10 = v6190;

    // 0x1410e24fc: or r10, qword ptr [rbp - 0x10]
    r10 = v6038;

    // 0x1410e2500: imul rdx, r10
    rdx = v6474;

    // 0x1410e2504: add rdx, rcx
    rdx = t175;

    // 0x1410e250b: mov sil, byte ptr [rbp - 0x58]
    rsi = t176;

    // 0x1410e2530: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3371;

    // 0x1410e2537: imul rdi, r9
    rdi = t177;

    // 0x1410e253f: or r8, r14
    r8 = t178;

    // 0x1410e2542: mov r13, r14
    r13 = v6460;

    // 0x1410e2545: imul r8, r9
    r8 = t179;

    // 0x1410e2557: imul r14, r8
    r14 = t180;

    // 0x1410e255b: add r14, rdi
    r14 = t181;

    // 0x1410e255e: imul r9, rcx
    r9 = t182;

    // 0x1410e2562: add r9, qword ptr [rbp - 0xd0]
    r9 = v6582;

    // 0x1410e2569: imul r8, rsi
    r8 = t183;

    // 0x1410e256d: add r8, r9
    r8 = t184;

    // 0x1410e257b: imul r8, r10
    r8 = v6598;

    // 0x1410e257f: add r8, r14
    r8 = t185;

    // 0x1410e2582: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3436;

    // 0x1410e2589: sub rax, rcx
    rax = t186;

    // 0x1410e258c: imul rax, r10
    rax = v6644;

    // 0x1410e2590: add rax, rcx
    rax = t187;

    // 0x1410e2593: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4554;

    // 0x1410e259a: or rsi, qword ptr [rbp - 0xb8]
    rsi = t188;

    // 0x1410e25a3: or rsi, qword ptr [rbp - 0xc0]
    rsi = t189;

    // 0x1410e25b4: lea r11, [r14 + r11 + 0xa858d]
    r11 = t190;

    // 0x1410e25bc: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2673;

    // 0x1410e25d5: setne cl
    rcx = t191;

    // 0x1410e25d8: and ecx, dword ptr [rbp - 0x64]
    rcx = t192;

    // 0x1410e25db: mov rax, qword ptr [rbp - 0xf0]
    rax = v2903;

    // 0x1410e25e2: or rax, r10
    rax = v6484;

    // 0x1410e25e5: or rax, rcx
    rax = t193;

    // 0x1410e25f2: imul rdx, rax
    rdx = t194;

    // 0x1410e25fe: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4029;

    // 0x1410e2605: mov esi, edi
    rsi = t43;

    // 0x1410e2607: shl esi, cl
    rsi = t195;

    // 0x1410e2613: add rax, rdx
    rax = t196;

    // 0x1410e2616: xor esi, edi
    rsi = t197;

    // 0x1410e2620: mov edx, esi
    rdx = t197;

    // 0x1410e2622: shr edx, cl
    rdx = t198;

    // 0x1410e2624: xor edx, esi
    rdx = t199;

    // 0x1410e2648: mov edi, edx
    rdi = t199;

    // 0x1410e264a: shl edi, cl
    rdi = t200;

    // 0x1410e2658: xor edi, edx
    rdi = t201;

    // 0x1410e265a: not edi
    rdi = t202;

    // 0x1410e2666: imul rax, rdi
    rax = t203;

    // 0x1410e266a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3449;

    // 0x1410e2671: sub rax, rcx
    rax = t204;

    // 0x1410e2674: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5750;

    // 0x1410e2678: imul rax, rdi
    rax = v6930;

    // 0x1410e267c: add rax, rcx
    rax = t205;

    // 0x1410e267f: sub r8, rax
    r8 = t206;

    // 0x1410e268c: add rcx, r8
    rcx = t207;

    // 0x1410e268f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x1410e2693: sub rdx, rax
    rdx = t208;

    // 0x1410e2696: add rdx, rsi
    rdx = t209;

    // 0x1410e2699: imul rcx, r13
    rcx = t210;

    // 0x1410e269d: sub rdx, rcx
    rdx = t211;

    // 0x1410e26a0: mov rsi, rdx
    rsi = v6992;

    // 0x1410e26ad: add rdx, rsi
    rdx = t212;

    // 0x1410e26b0: imul rdx, r10
    rdx = v7004;

    // 0x1410e26b4: add rcx, rax
    rcx = t213;

    // 0x1410e26b7: add rcx, rdx
    rcx = t214;

    // 0x1410e26cb: sub rcx, qword ptr [rbp - 0x70]
    rcx = v7043;

    // 0x1410e26cf: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7045;

    // 0x1410e26d4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5585;

    // 0x1410e26ed: add rax, rcx
    rax = v7053;

    // 0x1410e26f0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5422;

    // 0x1410e2707: imul rcx, rdi
    rcx = v7101;

    // 0x1410e270b: sub r12, rax
    r12 = t215;

    // 0x1410e270e: sub r12, rcx
    r12 = t216;

    // 0x1410e271b: add rdx, r12
    rdx = t217;

    // 0x1410e2735: imul rdx, r13
    rdx = t218;

    // 0x1410e2739: add rcx, rdx
    rcx = t219;

    // 0x1410e274d: imul rax, r15
    rax = v7188;

    // 0x1410e2762: imul rsi, r15
    rsi = v7196;

    // 0x1410e2769: imul r14, rdi
    r14 = v7208;

    // 0x1410e277d: imul rcx, r13
    rcx = t220;

    // 0x1410e2781: sub rsi, rcx
    rsi = t221;

    // 0x1410e278e: add rdx, rsi
    rdx = t222;

    // 0x1410e2791: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7252;

    // 0x1410e2796: sub rsi, rdx
    rsi = t223;

    // 0x1410e2799: mov rdi, rsi
    rdi = v7264;

    // 0x1410e27a6: add rsi, rdi
    rsi = t224;

    // 0x1410e27b5: add rax, rcx
    rax = t225;

    // 0x1410e27b8: add rax, rdx
    rax = t226;

    // 0x1410e27bb: add rax, rsi
    rax = v7312;

    // 0x1410e27c8: add rcx, rax
    rcx = t227;

    // 0x1410e27cb: add rcx, r11
    rcx = t228;

    // 0x1410e27ce: mov r12, r9
    r12 = v6691;

    // 0x1410e27d8: pop rbp
    rbp = v2057;

    // 0x1403c5c8c: mov rsp, r12
    rsp = v7346;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6495;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6634;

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
    r9 = v6656;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6896;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7024;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140067916: mov rdi, r8
    rdi = v7380;

    // 0x140067919: mov rsi, rcx
    rsi = v7374;

    // 0x140067926: imul r8, rax
    r8 = t229;

    // 0x14006792a: mov r15, r8
    r15 = v7550;

    // 0x14006792d: shr r15, 0x20
    r15 = t230;

    // 0x140067931: mov rcx, r8
    rcx = v7550;

    // 0x140067934: shr rcx, 0x3c
    rcx = t231;

    // 0x140067938: shr r15, cl
    r15 = t232;

    // 0x14006793b: xor r15, r8
    r15 = t233;

    // 0x14006793e: imul r15, rax
    r15 = t234;

    // 0x140067942: xor r15, rdi
    r15 = t235;

    // 0x140067948: imul ecx, r15d, 0xffff8f4c
    rcx = t236;

    // 0x14006794f: xor ecx, 0x80f2
    rcx = t237;

    // 0x14006796c: mov rbx, rdx
    rbx = v7430;

    // 0x14006796f: shl r9, 5
    r9 = t238;

    // 0x140067973: or rsi, r9
    rsi = t239;

    // 0x140067976: lea ecx, [r15 + r15*8]
    rcx = t240;

    // 0x14006797a: neg ecx
    rcx = t241;

    // 0x14006797c: xor cl, 0x26
    rcx = t242;

    // 0x14006798e: imul rcx, r15
    rcx = t243;

    // 0x14006799c: xor rdx, rcx
    rdx = t244;

    // 0x14006799f: add rdx, rax
    rdx = v7673;

    // 0x1400679b3: imul rax, r15
    rax = t245;

    // 0x1400679c1: xor rcx, rdi
    rcx = t246;

    // 0x1400679c4: xor rcx, rax
    rcx = t247;

    // 0x1400679d1: imul rax, r15
    rax = t248;

    // 0x1400679dc: sub r8, rax
    r8 = t249;

    // 0x1400679df: call r8
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e89b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bf928: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bf939: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410e1930: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410e1943: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1410e194f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xf5;
    *(uint8_t*)0x7fff001fee0e = 0x39;
    *(uint8_t*)0x7fff001fee0d = 0xc5;
    *(uint8_t*)0x7fff001fee0c = 0x49;
    *(uint8_t*)0x7fff001fee0b = 0x6e;
    *(uint8_t*)0x7fff001fee0a = 0x71;
    *(uint8_t*)0x7fff001fee09 = 0xf3;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1410e196c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3ef2aca133ef6c96;

    // 0x1410e1976: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x1410e198f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f40a71d571ae5c4;

    // 0x1410e1996: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x1410e19a4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5f40a71d571ae5c3;

    // 0x1410e19af: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2903;

    // 0x1410e19bc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x1410e1a9b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x1410e1b11: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcdc913c882848ce9;

    // 0x1410e1b24: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v3341;

    // 0x1410e1b32: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3354;

    // 0x1410e1b3b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v3371;

    // 0x1410e1b47: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3384;

    // 0x1410e1b50: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t348;
    *(uint8_t*)0x7fff001fedde = t349;
    *(uint8_t*)0x7fff001feddd = t350;
    *(uint8_t*)0x7fff001feddc = t351;
    *(uint8_t*)0x7fff001feddb = t352;
    *(uint8_t*)0x7fff001fedda = t353;
    *(uint8_t*)0x7fff001fedd9 = t354;
    *(uint64_t*)0x7fff001fedd8 = v3397;

    // 0x1410e1b5c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t355;
    *(uint8_t*)0x7fff001fedfe = t356;
    *(uint8_t*)0x7fff001fedfd = t357;
    *(uint8_t*)0x7fff001fedfc = t358;
    *(uint8_t*)0x7fff001fedfb = t359;
    *(uint8_t*)0x7fff001fedfa = t360;
    *(uint8_t*)0x7fff001fedf9 = t361;
    *(uint64_t*)0x7fff001fedf8 = v3410;

    // 0x1410e1b68: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3423;

    // 0x1410e1b74: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t362;
    *(uint8_t*)0x7fff001fed4e = t363;
    *(uint8_t*)0x7fff001fed4d = t364;
    *(uint8_t*)0x7fff001fed4c = t365;
    *(uint8_t*)0x7fff001fed4b = t366;
    *(uint8_t*)0x7fff001fed4a = t367;
    *(uint8_t*)0x7fff001fed49 = t368;
    *(uint64_t*)0x7fff001fed48 = v3436;

    // 0x1410e1b83: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v3449;

    // 0x1410e1b9f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x64;
    *(uint8_t*)0x7fff001fed9e = 0x22;
    *(uint8_t*)0x7fff001fed9d = 0x2c;
    *(uint8_t*)0x7fff001fed9c = 0x63;
    *(uint8_t*)0x7fff001fed9b = 0xe7;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0x12;
    *(uint64_t*)0x7fff001fed98 = v3468;

    // 0x1410e1bb4: mov edx, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x1410e1bb7: and edx, 0x1fffffc
    *(bytes<0>*)<sym> = t377;

    // 0x1410e1bbd: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t376;

    // 0x1410e1bc6: and eax, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x1410e1bd6: mov esi, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x1410e1bd9: and esi, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x1410e1bde: cmp edx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1410e1be4: add r14d, r13d
    *(bytes<0>*)<sym> = t382;

    // 0x1410e1be7: lea edi, [r14 + r15]
    *(bytes<0>*)<sym> = t383;

    // 0x1410e1bf5: and r9d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x1410e1bfc: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1410e1c0a: add r10d, r12d
    *(bytes<0>*)<sym> = t385;

    // 0x1410e1c0f: cmp esi, r9d
    *(bytes<0>*)<sym> = t386;

    // 0x1410e1c19: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t387;

    // 0x1410e1c24: and r9d, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x1410e1c27: or r9d, edi
    *(bytes<0>*)<sym> = t389;

    // 0x1410e1c2a: add r9d, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x1410e1c73: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3751;

    // 0x1410e1cb5: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t376;

    // 0x1410e1cb9: and r10d, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x1410e1cbf: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3839;

    // 0x1410e1ccd: cmp edx, r10d
    *(bytes<0>*)<sym> = t392;

    // 0x1410e1cd4: add r9d, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x1410e1cd7: add r15d, r9d
    *(bytes<0>*)<sym> = t394;

    // 0x1410e1cda: and ecx, r15d
    *(bytes<0>*)<sym> = t395;

    // 0x1410e1ceb: add edx, r12d
    *(bytes<0>*)<sym> = t385;

    // 0x1410e1cf0: cmp esi, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x1410e1cf8: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t397;

    // 0x1410e1d02: and ecx, r8d
    *(bytes<0>*)<sym> = t398;

    // 0x1410e1d05: or ecx, edi
    *(bytes<0>*)<sym> = t399;

    // 0x1410e1d07: add ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x1410e1d1d: imul edx, dword ptr [rbp - 0x90], 0xd84d1eb9
    *(bytes<0>*)<sym> = t401;

    // 0x1410e1d33: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t402;
    *(uint8_t*)0x7fff001fed6e = t403;
    *(uint8_t*)0x7fff001fed6d = t404;
    *(uint8_t*)0x7fff001fed6c = t405;
    *(uint8_t*)0x7fff001fed6b = t406;
    *(uint8_t*)0x7fff001fed6a = t407;
    *(uint8_t*)0x7fff001fed69 = t408;
    *(uint64_t*)0x7fff001fed68 = v4029;

    // 0x1410e1d4d: and edi, edx
    *(bytes<0>*)<sym> = t409;

    // 0x1410e1d4f: and ecx, edx
    *(bytes<0>*)<sym> = t409;

    // 0x1410e1d5b: shr esi, 0x14
    *(bytes<0>*)<sym> = t410;

    // 0x1410e1d62: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e1d69: cmp edi, r9d
    *(bytes<0>*)<sym> = v4086;

    // 0x1410e1d6f: sub esi, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x1410e1d72: shl esi, 0x14
    *(bytes<0>*)<sym> = t412;

    // 0x1410e1d75: or esi, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x1410e1e22: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t414;
    *(uint8_t*)0x7fff001fed7e = t415;
    *(uint8_t*)0x7fff001fed7d = t416;
    *(uint8_t*)0x7fff001fed7c = t417;
    *(uint8_t*)0x7fff001fed7b = t418;
    *(uint8_t*)0x7fff001fed7a = t419;
    *(uint8_t*)0x7fff001fed79 = t420;
    *(uint64_t*)0x7fff001fed78 = v4351;

    // 0x1410e1e33: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t421;
    *(uint8_t*)0x7fff001fedf6 = t422;
    *(uint8_t*)0x7fff001fedf5 = t423;
    *(uint8_t*)0x7fff001fedf4 = t424;
    *(uint8_t*)0x7fff001fedf3 = t425;
    *(uint8_t*)0x7fff001fedf2 = t426;
    *(uint8_t*)0x7fff001fedf1 = t427;
    *(uint64_t*)0x7fff001fedf0 = v4242;

    // 0x1410e1e5c: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v4338;

    // 0x1410e1e6d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t435;
    *(uint8_t*)0x7fff001fed76 = t436;
    *(uint8_t*)0x7fff001fed75 = t437;
    *(uint8_t*)0x7fff001fed74 = t438;
    *(uint8_t*)0x7fff001fed73 = t439;
    *(uint8_t*)0x7fff001fed72 = t440;
    *(uint8_t*)0x7fff001fed71 = t441;
    *(uint64_t*)0x7fff001fed70 = v4453;

    // 0x1410e1ea1: mov dword ptr [r11 + r10], esi
    *(uint8_t*)0x7fff001fed3b = t442;
    *(uint8_t*)0x7fff001fed3a = t443;
    *(uint8_t*)0x7fff001fed39 = t444;
    *(uint32_t*)0x7fff001fed38 = v4185;

    // 0x1410e1ebc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t445;
    *(uint8_t*)0x7fff001fed86 = t446;
    *(uint8_t*)0x7fff001fed85 = t447;
    *(uint8_t*)0x7fff001fed84 = t448;
    *(uint8_t*)0x7fff001fed83 = t449;
    *(uint8_t*)0x7fff001fed82 = t450;
    *(uint8_t*)0x7fff001fed81 = t451;
    *(uint64_t*)0x7fff001fed80 = v4554;

    // 0x1410e1ecb: and ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1410e1ed4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t453;
    *(uint8_t*)0x7fff001fed96 = t454;
    *(uint8_t*)0x7fff001fed95 = t455;
    *(uint8_t*)0x7fff001fed94 = t456;
    *(uint8_t*)0x7fff001fed93 = t457;
    *(uint8_t*)0x7fff001fed92 = t458;
    *(uint8_t*)0x7fff001fed91 = t459;
    *(uint64_t*)0x7fff001fed90 = v4577;

    // 0x1410e1f18: mov qword ptr [rax + r13], rdx
    *(uint8_t*)0x7fff001fed3f = 0x5d;
    *(uint8_t*)0x7fff001fed3e = 0xd0;
    *(uint8_t*)0x7fff001fed3d = 0xaa;
    *(uint8_t*)0x7fff001fed3c = 0x93;
    *(uint8_t*)0x7fff001fed3b = 0x79;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0x9c;
    *(uint64_t*)0x7fff001fed38 = v4648;

    // 0x1410e1fa8: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = t460;
    *(uint8_t*)0x7fff001ff00e = t461;
    *(uint8_t*)0x7fff001ff00d = t462;
    *(uint8_t*)0x7fff001ff00c = t463;
    *(uint8_t*)0x7fff001ff00b = t464;
    *(uint8_t*)0x7fff001ff00a = t465;
    *(uint8_t*)0x7fff001ff009 = t466;
    *(uint64_t*)0x7fff001ff008 = v4818;

    // 0x1410e1fb6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x89463ac261187c43;

    // 0x1410e1fca: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x89463ac261187c44;

    // 0x1410e21a8: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5400;

    // 0x1410e21b6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5422;

    // 0x1410e21dd: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t467;
    *(uint32_t*)0x7fff001fedcc = t468;

    // 0x1410e21e8: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1410e21f2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5507;

    // 0x1410e2228: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x6;
    *(uint8_t*)0x7fff001fede6 = 0xe;
    *(uint8_t*)0x7fff001fede5 = 0x92;
    *(uint8_t*)0x7fff001fede4 = 0x7f;
    *(uint8_t*)0x7fff001fede3 = 0xde;
    *(uint8_t*)0x7fff001fede2 = 0x46;
    *(uint8_t*)0x7fff001fede1 = 0xd5;
    *(uint64_t*)0x7fff001fede0 = v5585;

    // 0x1410e226c: or r8d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t469;

    // 0x1410e2282: and r8d, eax
    *(bytes<0>*)<sym> = t470;

    // 0x1410e2285: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t471;
    *(uint8_t*)0x7fff001fedee = t472;
    *(uint8_t*)0x7fff001feded = t473;
    *(uint8_t*)0x7fff001fedec = t474;
    *(uint8_t*)0x7fff001fedeb = t475;
    *(uint8_t*)0x7fff001fedea = t476;
    *(uint8_t*)0x7fff001fede9 = t477;
    *(uint64_t*)0x7fff001fede8 = v5705;

    // 0x1410e22a1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5750;

    // 0x1410e22ca: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t478;
    *(uint8_t*)0x7fff001fedf6 = t479;
    *(uint8_t*)0x7fff001fedf5 = t480;
    *(uint8_t*)0x7fff001fedf4 = t481;
    *(uint8_t*)0x7fff001fedf3 = t482;
    *(uint8_t*)0x7fff001fedf2 = t483;
    *(uint8_t*)0x7fff001fedf1 = t484;
    *(uint64_t*)0x7fff001fedf0 = v5807;

    // 0x1410e2398: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6038;

    // 0x1410e23e5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5a2267ed0705f257;

    // 0x1410e244c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6190;

    // 0x1410e25c3: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t485;
    *(uint8_t*)0x7fff001fee46 = t486;
    *(uint8_t*)0x7fff001fee45 = t487;
    *(uint8_t*)0x7fff001fee44 = t488;
    *(uint8_t*)0x7fff001fee43 = t489;
    *(uint8_t*)0x7fff001fee42 = t490;
    *(uint8_t*)0x7fff001fee41 = t491;
    *(uint64_t*)0x7fff001fee40 = v6689;

    // 0x1410e25c6: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x1410e25ca: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v6634;

    // 0x1410e25ce: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v6656;

    // 0x1410e25d8: and ecx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t513;

    // 0x1410e2607: shl esi, cl
    *(bytes<0>*)<sym> = t514;

    // 0x1410e2616: xor esi, edi
    *(bytes<0>*)<sym> = t515;

    // 0x1410e2622: shr edx, cl
    *(bytes<0>*)<sym> = t516;

    // 0x1410e2624: xor edx, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1410e264a: shl edi, cl
    *(bytes<0>*)<sym> = t518;

    // 0x1410e2651: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6896;

    // 0x1410e2658: xor edi, edx
    *(bytes<0>*)<sym> = t519;

    // 0x1410e265a: not edi
    *(bytes<0>*)<sym> = t520;

    // 0x1410e26ba: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
    *(uint64_t*)0x7fff001fefb0 = v7024;

    // 0x1410e273c: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t528;
    *(uint8_t*)0x7fff001fefde = t529;
    *(uint8_t*)0x7fff001fefdd = t530;
    *(uint8_t*)0x7fff001fefdc = t531;
    *(uint8_t*)0x7fff001fefdb = t532;
    *(uint8_t*)0x7fff001fefda = t533;
    *(uint8_t*)0x7fff001fefd9 = t534;
    *(uint64_t*)0x7fff001fefd8 = v7169;

    // 0x1403c5c8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1403c5c94;

    // 0x1403c5c9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5ca0;

    // 0x140067908: push r15
    *(uint8_t*)0x7fff001feff7 = t535;
    *(uint8_t*)0x7fff001feff6 = t536;
    *(uint8_t*)0x7fff001feff5 = t537;
    *(uint8_t*)0x7fff001feff4 = t538;
    *(uint8_t*)0x7fff001feff3 = t539;
    *(uint8_t*)0x7fff001feff2 = t540;
    *(uint8_t*)0x7fff001feff1 = t541;
    *(uint64_t*)0x7fff001feff0 = v7410;

    // 0x14006790a: push r14
    *(uint8_t*)0x7fff001fefef = t542;
    *(uint8_t*)0x7fff001fefee = t543;
    *(uint8_t*)0x7fff001fefed = t544;
    *(uint8_t*)0x7fff001fefec = t545;
    *(uint8_t*)0x7fff001fefeb = t546;
    *(uint8_t*)0x7fff001fefea = t547;
    *(uint8_t*)0x7fff001fefe9 = t548;
    *(uint64_t*)0x7fff001fefe8 = v7386;

    // 0x14006790c: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7384;

    // 0x14006790e: push rsi
    *(uint8_t*)0x7fff001fefdf = t549;
    *(uint8_t*)0x7fff001fefde = t550;
    *(uint8_t*)0x7fff001fefdd = t551;
    *(uint8_t*)0x7fff001fefdc = t552;
    *(uint8_t*)0x7fff001fefdb = t553;
    *(uint8_t*)0x7fff001fefda = t554;
    *(uint8_t*)0x7fff001fefd9 = t555;
    *(uint64_t*)0x7fff001fefd8 = v7394;

    // 0x14006790f: push rdi
    *(uint8_t*)0x7fff001fefd7 = t556;
    *(uint8_t*)0x7fff001fefd6 = t557;
    *(uint8_t*)0x7fff001fefd5 = t558;
    *(uint8_t*)0x7fff001fefd4 = t559;
    *(uint8_t*)0x7fff001fefd3 = t560;
    *(uint8_t*)0x7fff001fefd2 = t561;
    *(uint8_t*)0x7fff001fefd1 = t562;
    *(uint64_t*)0x7fff001fefd0 = v7426;

    // 0x140067910: push rbp
    *(uint8_t*)0x7fff001fefcf = t563;
    *(uint8_t*)0x7fff001fefce = t564;
    *(uint8_t*)0x7fff001fefcd = t565;
    *(uint8_t*)0x7fff001fefcc = t566;
    *(uint8_t*)0x7fff001fefcb = t567;
    *(uint8_t*)0x7fff001fefca = t568;
    *(uint8_t*)0x7fff001fefc9 = t569;
    *(uint64_t*)0x7fff001fefc8 = v7416;

    // 0x140067911: push rbx
    *(uint8_t*)0x7fff001fefc7 = t570;
    *(uint8_t*)0x7fff001fefc6 = t571;
    *(uint8_t*)0x7fff001fefc5 = t572;
    *(uint8_t*)0x7fff001fefc4 = t573;
    *(uint8_t*)0x7fff001fefc3 = t574;
    *(uint8_t*)0x7fff001fefc2 = t575;
    *(uint8_t*)0x7fff001fefc1 = t576;
    *(uint64_t*)0x7fff001fefc0 = v7424;

    // 0x140067948: imul ecx, r15d, 0xffff8f4c
    *(bytes<0>*)<sym> = t577;

    // 0x14006794f: xor ecx, 0x80f2
    *(bytes<0>*)<sym> = t578;

    // 0x140067955: cmp ax, cx
    *(bytes<0>*)<sym> = t579;

    // 0x140067976: lea ecx, [r15 + r15*8]
    *(bytes<0>*)<sym> = t580;

    // 0x14006797a: neg ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1400679a2: mov word ptr [rsi], ax
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint16_t*)0x7fff001ff0a0 = 0x0;

    // 0x1400679a5: mov word ptr [rsi + 2], dx
    *(uint8_t*)0x7fff001ff0a3 = t582;
    *(uint8_t*)0x7fff001ff0a2 = t583;
    *(uint16_t*)0x7fff001ff0a2 = t584;

    // 0x1400679df: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x6;
    *(uint8_t*)0x7fff001fef89 = 0x79;
    *(uint64_t*)0x7fff001fef88 = 0x1400679e2;

    // 0x8f0a9676d706d5a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8f0a9676d706d5a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8f0a9676d706d5a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8f0a9676d706d5aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8f0a9676d706d5ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8f0a9676d706d5ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8f0a9676d706d5b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f0a9676d706d5b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f0a9676d706d5b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f0a9676d706d5b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f0a9676d706d5b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f0a9676d706d5ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f0a9676d706d5bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f0a9676d706d5be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f0a9676d706d5c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f0a9676d706d5c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8f0a9676d706d5c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8f0a9676d706d5c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8f0a9676d706d5c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8f0a9676d706d5ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x8f0a9676d706d5cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x8f0a9676d706d5ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x8f0a9676d706d5d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x8f0a9676d706d5d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x8f0a9676d706d5d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x8f0a9676d706d5d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x8f0a9676d706d5d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x8f0a9676d706d5da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x8f0a9676d706d5dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x8f0a9676d706d5de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x8f0a9676d706d5e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8f0a9676d706d5e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x8f0a9676d706d5e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x8f0a9676d706d5e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x8f0a9676d706d5e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x8f0a9676d706d5ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x8f0a9676d706d5ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x8f0a9676d706d5ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x8f0a9676d706d5f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x8f0a9676d706d5f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x8f0a9676d706d5f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x8f0a9676d706d5f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x8f0a9676d706d5f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;
```
