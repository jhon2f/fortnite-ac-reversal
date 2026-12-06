# Devirtualized pseudocode — chain driver_1403a96c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a96c2` |
| seed | `0xca661395fd293a3b` |
| insns_emulated | `3688` |
| expected_insns | `1232` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d6630` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1165 |
| raw mem_writes | 6050 |
| stmts after lifting | 2511 |
| constant-only writes before fold | 1320 |
| constant-only writes after fold  | 1320 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 745 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x7fff001ff130
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d6632
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2794)
    t2 = (v3593 ^ v3580)
    t3 = (v3595 * v3580)
    t4 = (v3606 >> 0x3c)
    t5 = (v3615 >> 0x20)
    t6 = (v3617 >> (zext<64>(extract<7:0>(v3608)) & 0x3f))
    t7 = (v3624 ^ v3602)
    t8 = (v3651 * v3580)
    t9 = (v3664 ^ v3662)
   t10 = (v3666 * v3662)
   t11 = (v3677 >> 0x3c)
   t12 = (v3686 >> 0x20)
   t13 = (v3688 >> (zext<64>(extract<7:0>(v3679)) & 0x3f))
   t14 = (v3695 ^ v3673)
   t15 = (v3702 * v3662)
   t16 = (v3658 ^ v3709)
   t17 = (v3720 ^ v3713)
   t18 = (v3731 ^ v3729)
   t19 = (v3744 * v3729)
   t20 = (v3755 >> 0x3c)
   t21 = (v3764 >> 0x20)
   t22 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t23 = (v3773 ^ v3751)
   t24 = (v3780 * v3729)
   t25 = (v3787 ^ v3709)
   t26 = (v3578 ^ v3809)
   t27 = (v3811 * v3809)
   t28 = (v3822 >> 0x3c)
   t29 = (v3831 >> 0x20)
   t30 = (v3833 >> (zext<64>(extract<7:0>(v3824)) & 0x3f))
   t31 = (v3847 ^ v3791)
   t32 = (v3849 | v3722)
   t33 = (v3840 ^ v3818)
   t34 = (v3863 * v3809)
   t35 = (v3870 ^ v3709)
   t36 = (v3881 ^ v3874)
   t37 = (v3883 | v3856)
   t38 = concat(0x0, ((v3915 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3927)
   t40 = (v3977 | v3928)
   t41 = (v4024 * v4017)
   t42 = (v4030 + v4026)
   t43 = (v4063 | v3984)
   t44 = (v4056 | v4065)
   t45 = (v4090 * v4083)
   t46 = (v4096 + v4092)
   t47 = (v4040 * v2055)
   t48 = (v4263 * v4177)
   t49 = zext<?>(v4269)
   t50 = zext<?>(v4272)
   t51 = zext<?>(v4280)
   t52 = zext<?>(v4285)
   t53 = (v4304 >> 0x18)
   t54 = zext<?>(v4313)
   t55 = zext<?>(v4316)
   t56 = concat(0x0, (((~(v4333) & ~(v4337)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4341)
   t58 = zext<?>(v4355)
   t59 = (v4356 << 0x18)
   t60 = (v4286 | v4366)
   t61 = zext<?>(v4380)
   t62 = (v4265 >> 0x30)
   t63 = zext<?>(v4415)
   t64 = concat(0x0, (((~(v4433) & ~(v4437)) == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v4453 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4457)
   t67 = zext<?>(v4465)
   t68 = zext<?>(v4473)
   t69 = (v4474 << 0x30)
   t70 = (v4373 & v4489)
   t71 = (v4491 | v4482)
   t72 = (v4505 - v4498)
   t73 = (v6356 ^ v6352)
   t74 = (v6358 * v6352)
   t75 = (v6369 >> 0x3c)
   t76 = (v6378 >> 0x20)
   t77 = (v6380 >> (zext<64>(extract<7:0>(v6371)) & 0x3f))
   t78 = (v6396 ^ v6394)
   t79 = (v6400 * v6394)
   t80 = (v6411 >> 0x3c)
   t81 = (v6420 >> 0x20)
   t82 = (v6422 >> (zext<64>(extract<7:0>(v6413)) & 0x3f))
   t83 = (v6387 ^ v6365)
   t84 = (v6436 * v6352)
   t85 = (v6429 ^ v6407)
   t86 = (v6447 * v6394)
   t87 = (v6443 ^ v6454)
   t88 = (v6465 + v6458)
   t89 = (v6477 ^ v6475)
   t90 = (v6479 * v6475)
   t91 = (v6490 >> 0x3c)
   t92 = (v6499 >> 0x20)
   t93 = (v6501 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
   t94 = (v6508 ^ v6486)
   t95 = (v6515 * v6475)
   t96 = (v6522 ^ v6454)
   t97 = (v6533 ^ v6526)
   t98 = (v6544 ^ v6542)
   t99 = (v6546 * v6542)
  t100 = (v6557 >> 0x3c)
  t101 = (v6566 >> 0x20)
  t102 = (v6568 >> (zext<64>(extract<7:0>(v6559)) & 0x3f))
  t103 = (v6575 ^ v6553)
  t104 = (v6582 * v6542)
  t105 = (v6589 ^ v6454)
  t106 = (v6600 ^ v6593)
  t107 = (v6602 | v6535)
  t108 = concat(0x0, ((v6621 == 1) ? 0x1 : 0x0))
  t109 = (v6627 ^ v6625)
  t110 = (v6629 * v6625)
  t111 = (v6640 >> 0x3c)
  t112 = (v6649 >> 0x20)
  t113 = (v6651 >> (zext<64>(extract<7:0>(v6642)) & 0x3f))
  t114 = (v6658 ^ v6636)
  t115 = (v6665 * v6625)
  t116 = (v6672 ^ v6454)
  t117 = concat(0x0, ((v6698 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6742)
  t119 = (v6467 * v6743)
  t120 = (v6794 - v6790)
  t121 = (v6804 + v6796)
  t122 = (v6814 + v6790)
  t123 = (v6910 - v6820)
  t124 = (v6881 - v6820)
  t125 = (v6924 - v6920)
  t126 = (v6940 + v6932)
  t127 = (v7021 - v6820)
  t128 = (v7023 - v6920)
  t129 = (v7047 + v7039)
  t130 = (v7061 + v6820)
  t131 = (v7073 - v7065)
  t132 = (v7085 ^ v7083)
  t133 = (v7087 * v7083)
  t134 = (v7098 >> 0x3c)
  t135 = (v7107 >> 0x20)
  t136 = (v7109 >> (zext<64>(extract<7:0>(v7100)) & 0x3f))
  t137 = (v7116 ^ v7094)
  t138 = (v7123 * v7083)
  t139 = (v7130 ^ v3709)
  t140 = (v7152 - v6820)
  t141 = (v7154 - v6920)
  t142 = (v7184 - v7180)
  t143 = (v7200 + v7192)
  t144 = (v6820 + v4138)
  t145 = (v7210 + v7061)
  t146 = (v7226 + v7180)
  t147 = (v7242 + v7234)
  t148 = (v7202 * v3928)
  t149 = (v7244 + v7252)
  t150 = (v7284 * v7286)
  t151 = (v7286 - v7277)
  t152 = (v7292 + v7300)
  t153 = (v7312 * v7302)
  t154 = (v7277 + v7314)
  t155 = (v7300 - v7318)
  t156 = (v7288 + v7326)
  t157 = (v7314 + v7355)
  t158 = (v7302 - v7359)
  t159 = (v7386 - v7318)
  t160 = (v7388 + v7377)
  t161 = (v7326 + v5833)
  t162 = (v7410 - v7406)
  t163 = (v7418 - v7355)
  t164 = (v7396 - v7406)
  t165 = (v7440 - v7355)
  t166 = (v7464 + v7456)
  t167 = (v7482 - v7318)
  t168 = (v7486 - v7406)
  t169 = (v7494 - v7355)
  t170 = (v7510 - v7474)
  t171 = (v7526 + v7518)
  t172 = (v7355 + v7318)
  t173 = (v7536 + v7406)
  t174 = (v7552 + v7474)
  t175 = (v7568 + v7560)
  t176 = (v7528 * v7578)
  t177 = (v7570 + v7580)
  t178 = (v7592 - v4574)
  t179 = (v7594 + v7602)
  t180 = (v7614 | v7310)
  t181 = (v7621 * v7604)
  t182 = (v7645 + v4218)
  t183 = (v7653 - v7639)
  t184 = (v7604 - v7639)
  t185 = (v7639 + v5171)
  t186 = (v7689 * v4065)
  t187 = (v7697 + v7705)
  t188 = (v7733 | v7578)
  t189 = (v7753 * v7735)
  t190 = (v7759 + v7755)
  t191 = (v7761 * v4177)
  t192 = (v7910 * v7310)
  t193 = (v8203 - v7929)
  t194 = -(v8213)
  t195 = (v8213 + v8225)
  t196 = (v8205 - v8225)
  t197 = (v8237 * v7735)
  t198 = (v8245 + v8229)
  t199 = (v8268 * v8270)
  t200 = (v8284 | v8291)
  t201 = (v8293 * v8276)
  t202 = (v8304 - v8300)
  t203 = (v8312 * v8320)
  t204 = (v8322 + v8300)
  t205 = (v8372 - v8374)
  t206 = (v8395 * v8376)
  t207 = (v8374 + v8397)
  t208 = (v8433 - v8412)
  t209 = (v8364 + v8439)
  t210 = (v8435 - v8412)
  t211 = (v8477 + v8469)
  t212 = (v8533 * v8291)
  t213 = (v8539 + v8535)
  t214 = (v8535 - v8549)
  t215 = (v8553 + v8561)
  t216 = (v8553 - v8565)
  t217 = (v8588 + v8580)
  t218 = (v8561 + v8612)
  t219 = (v8702 * v8320)
  t220 = (v8710 + v8694)
  t221 = (v8735 * v8737)
  t222 = (v8749 * v8745)
  t223 = (v8751 + v8739)
  t224 = (v8763 * v8737)
  t225 = (v8769 * v8745)
  t226 = (v8771 + v8765)
  t227 = (v8775 * v7735)
  t228 = (v8783 + v8755)
  t229 = (v8844 - v8836)
  t230 = (v8854 * v4065)
  t231 = (v8874 + v8862)
  t232 = (v8901 - v8505)
  t233 = (v8921 + v8919)
  t234 = (v8923 * v8320)
  t235 = (v8949 + v8957)
  t236 = (v8980 * v6743)
  t237 = (v8994 + v8986)
  t238 = (v8986 - v9004)
  t239 = (v9016 + v9008)
  t240 = (v9018 * v8320)
  t241 = (v8982 + v4192)
  t242 = (v9030 + v8549)
  t243 = (v9038 + v8565)
  t244 = (v9062 + v9004)
  t245 = (v9070 + v9026)
  t246 = (v9086 + v9078)
  t247 = (v9088 + v7256)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v2794)
  t333 = extract<55:48>(v2794)
  t334 = extract<47:40>(v2794)
  t335 = extract<39:32>(v2794)
  t336 = extract<31:24>(v2794)
  t337 = extract<23:16>(v2794)
  t338 = extract<15:8>(v2794)
  t339 = extract<63:56>(v2963)
  t340 = extract<55:48>(v2963)
  t341 = extract<47:40>(v2963)
  t342 = extract<39:32>(v2963)
  t343 = extract<31:24>(v2963)
  t344 = extract<23:16>(v2963)
  t345 = extract<15:8>(v2963)
  t346 = extract<63:56>(v3578)
  t347 = extract<55:48>(v3578)
  t348 = extract<47:40>(v3578)
  t349 = extract<39:32>(v3578)
  t350 = extract<31:24>(v3578)
  t351 = extract<23:16>(v3578)
  t352 = extract<15:8>(v3578)
  t353 = extract<63:56>(v3709)
  t354 = extract<55:48>(v3709)
  t355 = extract<47:40>(v3709)
  t356 = extract<39:32>(v3709)
  t357 = extract<31:24>(v3709)
  t358 = extract<23:16>(v3709)
  t359 = extract<15:8>(v3709)
  t360 = (extract<31:0>(v3925) & 0x1)
  t361 = extract<63:56>(v3928)
  t362 = extract<55:48>(v3928)
  t363 = extract<47:40>(v3928)
  t364 = extract<39:32>(v3928)
  t365 = extract<31:24>(v3927)
  t366 = extract<23:16>(v3927)
  t367 = extract<15:8>(v3927)
  t368 = extract<63:56>(v4065)
  t369 = extract<55:48>(v4065)
  t370 = extract<47:40>(v4065)
  t371 = extract<39:32>(v4065)
  t372 = extract<31:24>(v4065)
  t373 = extract<23:16>(v4065)
  t374 = extract<15:8>(v4065)
  t375 = extract<63:56>(v4108)
  t376 = extract<55:48>(v4108)
  t377 = extract<47:40>(v4108)
  t378 = extract<39:32>(v4108)
  t379 = extract<31:24>(v4108)
  t380 = extract<23:16>(v4108)
  t381 = extract<15:8>(v4108)
  t382 = extract<63:56>(v4151)
  t383 = extract<55:48>(v4151)
  t384 = extract<47:40>(v4151)
  t385 = extract<39:32>(v4151)
  t386 = extract<31:24>(v4151)
  t387 = extract<23:16>(v4151)
  t388 = extract<15:8>(v4151)
  t389 = extract<63:56>(v4164)
  t390 = extract<55:48>(v4164)
  t391 = extract<47:40>(v4164)
  t392 = extract<39:32>(v4164)
  t393 = extract<31:24>(v4164)
  t394 = extract<23:16>(v4164)
  t395 = extract<15:8>(v4164)
  t396 = extract<63:56>(v4177)
  t397 = extract<55:48>(v4177)
  t398 = extract<47:40>(v4177)
  t399 = extract<39:32>(v4177)
  t400 = extract<31:24>(v4177)
  t401 = extract<23:16>(v4177)
  t402 = extract<15:8>(v4177)
  t403 = extract<63:56>(v4205)
  t404 = extract<55:48>(v4205)
  t405 = extract<47:40>(v4205)
  t406 = extract<39:32>(v4205)
  t407 = extract<31:24>(v4205)
  t408 = extract<23:16>(v4205)
  t409 = extract<15:8>(v4205)
  t410 = extract<63:56>(v4218)
  t411 = extract<55:48>(v4218)
  t412 = extract<47:40>(v4218)
  t413 = extract<39:32>(v4218)
  t414 = extract<31:24>(v4218)
  t415 = extract<23:16>(v4218)
  t416 = extract<15:8>(v4218)
  t417 = extract<63:56>(v4231)
  t418 = extract<55:48>(v4231)
  t419 = extract<47:40>(v4231)
  t420 = extract<39:32>(v4231)
  t421 = extract<31:24>(v4231)
  t422 = extract<23:16>(v4231)
  t423 = extract<15:8>(v4231)
  t424 = extract<63:56>(v4244)
  t425 = extract<55:48>(v4244)
  t426 = extract<47:40>(v4244)
  t427 = extract<39:32>(v4244)
  t428 = extract<31:24>(v4244)
  t429 = extract<23:16>(v4244)
  t430 = extract<15:8>(v4244)
  t431 = extract<31:0>(v4265)
  t432 = (v4269 & 0xfffffc)
  t433 = (v4280 & 0xffffff)
  t434 = extract<31:0>(v4306)
  t435 = (v4313 & 0xffffff)
  t436 = (v4272 - v4285)
  t437 = extract<31:0>(v4339)
  t438 = (extract<31:0>(v4306) + v4341)
  t439 = (v4355 & 0xffffff)
  t440 = extract<31:0>(v4408)
  t441 = (v4316 - v4380)
  t442 = (v4341 & 0xffffff)
  t443 = (extract<31:0>(v4455) & extract<31:0>(v4339))
  t444 = (v4457 | extract<31:0>(v4439))
  t445 = (v4465 + v4415)
  t446 = extract<63:56>(v5198)
  t447 = extract<55:48>(v5198)
  t448 = extract<47:40>(v5198)
  t449 = extract<39:32>(v5198)
  t450 = extract<31:24>(v5198)
  t451 = extract<23:16>(v5198)
  t452 = extract<15:8>(v5198)
  t453 = extract<63:56>(v5833)
  t454 = extract<55:48>(v5833)
  t455 = extract<47:40>(v5833)
  t456 = extract<39:32>(v5833)
  t457 = extract<31:24>(v5833)
  t458 = extract<23:16>(v5833)
  t459 = extract<15:8>(v5833)
  t460 = (v6676 - v6683)
  t461 = (extract<31:0>(v6700) & extract<31:0>(v6623))
  t462 = extract<63:56>(v6743)
  t463 = extract<55:48>(v6743)
  t464 = extract<47:40>(v6743)
  t465 = extract<39:32>(v6743)
  t466 = extract<31:24>(v6742)
  t467 = extract<23:16>(v6742)
  t468 = extract<15:8>(v6742)
  t469 = extract<63:56>(v7134)
  t470 = extract<55:48>(v7134)
  t471 = extract<47:40>(v7134)
  t472 = extract<39:32>(v7134)
  t473 = extract<31:24>(v7134)
  t474 = extract<23:16>(v7134)
  t475 = extract<15:8>(v7134)
  t476 = extract<63:56>(v7256)
  t477 = extract<55:48>(v7256)
  t478 = extract<47:40>(v7256)
  t479 = extract<39:32>(v7256)
  t480 = extract<31:24>(v7256)
  t481 = extract<23:16>(v7256)
  t482 = extract<15:8>(v7256)
  t483 = extract<63:56>(v7621)
  t484 = extract<55:48>(v7621)
  t485 = extract<47:40>(v7621)
  t486 = extract<39:32>(v7621)
  t487 = extract<31:24>(v7621)
  t488 = extract<23:16>(v7621)
  t489 = extract<15:8>(v7621)
  t490 = extract<63:56>(v7735)
  t491 = extract<55:48>(v7735)
  t492 = extract<47:40>(v7735)
  t493 = extract<39:32>(v7735)
  t494 = extract<31:24>(v7735)
  t495 = extract<23:16>(v7735)
  t496 = extract<15:8>(v7735)
  t497 = extract<63:56>(v7910)
  t498 = extract<55:48>(v7910)
  t499 = extract<47:40>(v7910)
  t500 = extract<39:32>(v7910)
  t501 = extract<31:24>(v7910)
  t502 = extract<23:16>(v7910)
  t503 = extract<15:8>(v7910)
  t504 = extract<63:56>(v8088)
  t505 = extract<55:48>(v8088)
  t506 = extract<47:40>(v8088)
  t507 = extract<39:32>(v8088)
  t508 = extract<31:24>(v8088)
  t509 = extract<23:16>(v8088)
  t510 = extract<15:8>(v8088)
  t511 = extract<63:56>(v7584)
  t512 = extract<55:48>(v7584)
  t513 = extract<47:40>(v7584)
  t514 = extract<39:32>(v7584)
  t515 = extract<31:24>(v7584)
  t516 = extract<23:16>(v7584)
  t517 = extract<15:8>(v7584)
  t518 = extract<63:56>(v7709)
  t519 = extract<55:48>(v7709)
  t520 = extract<47:40>(v7709)
  t521 = extract<39:32>(v7709)
  t522 = extract<31:24>(v7709)
  t523 = extract<23:16>(v7709)
  t524 = extract<15:8>(v7709)
  t525 = extract<63:56>(v7769)
  t526 = extract<55:48>(v7769)
  t527 = extract<47:40>(v7769)
  t528 = extract<39:32>(v7769)
  t529 = extract<31:24>(v7769)
  t530 = extract<23:16>(v7769)
  t531 = extract<15:8>(v7769)
  t532 = extract<63:56>(v8249)
  t533 = extract<55:48>(v8249)
  t534 = extract<47:40>(v8249)
  t535 = extract<39:32>(v8249)
  t536 = extract<31:24>(v8249)
  t537 = extract<23:16>(v8249)
  t538 = extract<15:8>(v8249)
  t539 = extract<63:56>(v8334)
  t540 = extract<55:48>(v8334)
  t541 = extract<47:40>(v8334)
  t542 = extract<39:32>(v8334)
  t543 = extract<31:24>(v8334)
  t544 = extract<23:16>(v8334)
  t545 = extract<15:8>(v8334)
  t546 = extract<63:56>(v8376)
  t547 = extract<55:48>(v8376)
  t548 = extract<47:40>(v8376)
  t549 = extract<39:32>(v8376)
  t550 = extract<31:24>(v8376)
  t551 = extract<23:16>(v8376)
  t552 = extract<15:8>(v8376)
  t553 = extract<63:56>(v8397)
  t554 = extract<55:48>(v8397)
  t555 = extract<47:40>(v8397)
  t556 = extract<39:32>(v8397)
  t557 = extract<31:24>(v8397)
  t558 = extract<23:16>(v8397)
  t559 = extract<15:8>(v8397)
  t560 = extract<63:56>(v8412)
  t561 = extract<55:48>(v8412)
  t562 = extract<47:40>(v8412)
  t563 = extract<39:32>(v8412)
  t564 = extract<31:24>(v8412)
  t565 = extract<23:16>(v8412)
  t566 = extract<15:8>(v8412)
  t567 = extract<63:56>(v8565)
  t568 = extract<55:48>(v8565)
  t569 = extract<47:40>(v8565)
  t570 = extract<39:32>(v8565)
  t571 = extract<31:24>(v8565)
  t572 = extract<23:16>(v8565)
  t573 = extract<15:8>(v8565)
  t574 = extract<63:56>(v8714)
  t575 = extract<55:48>(v8714)
  t576 = extract<47:40>(v8714)
  t577 = extract<39:32>(v8714)
  t578 = extract<31:24>(v8714)
  t579 = extract<23:16>(v8714)
  t580 = extract<15:8>(v8714)
  t581 = extract<63:56>(v8787)
  t582 = extract<55:48>(v8787)
  t583 = extract<47:40>(v8787)
  t584 = extract<39:32>(v8787)
  t585 = extract<31:24>(v8787)
  t586 = extract<23:16>(v8787)
  t587 = extract<15:8>(v8787)
  t588 = extract<63:56>(v8806)
  t589 = extract<55:48>(v8806)
  t590 = extract<47:40>(v8806)
  t591 = extract<39:32>(v8806)
  t592 = extract<31:24>(v8806)
  t593 = extract<23:16>(v8806)
  t594 = extract<15:8>(v8806)
  t595 = extract<63:56>(v8882)
  t596 = extract<55:48>(v8882)
  t597 = extract<47:40>(v8882)
  t598 = extract<39:32>(v8882)
  t599 = extract<31:24>(v8882)
  t600 = extract<23:16>(v8882)
  t601 = extract<15:8>(v8882)
  t602 = extract<63:56>(v8961)
  t603 = extract<55:48>(v8961)
  t604 = extract<47:40>(v8961)
  t605 = extract<39:32>(v8961)
  t606 = extract<31:24>(v8961)
  t607 = extract<23:16>(v8961)
  t608 = extract<15:8>(v8961)
  t609 = extract<7:0>(v9162)
  t610 = (0x2 * extract<7:0>(v9162))
  t611 = (0x3 * extract<7:0>(v9162))
  t612 = (0x4 * extract<7:0>(v9162))
  t613 = (0x5 * extract<7:0>(v9162))
  t614 = (0x6 * extract<7:0>(v9162))
  t615 = (0x7 * extract<7:0>(v9162))
  t616 = (0x8 * extract<7:0>(v9162))
  t617 = (0x9 * extract<7:0>(v9162))
  t618 = (0xa * extract<7:0>(v9162))
  t619 = (0xb * extract<7:0>(v9162))
  t620 = (0xc * extract<7:0>(v9162))
  t621 = (0xd * extract<7:0>(v9162))
  t622 = (0xe * extract<7:0>(v9162))
  t623 = (0xf * extract<7:0>(v9162))
  t624 = (0x10 * extract<7:0>(v9162))
  t625 = (0x11 * extract<7:0>(v9162))
  t626 = (0x12 * extract<7:0>(v9162))
  t627 = (0x13 * extract<7:0>(v9162))
  t628 = (0x14 * extract<7:0>(v9162))
  t629 = (0x15 * extract<7:0>(v9162))
  t630 = (0x16 * extract<7:0>(v9162))
  t631 = (0x17 * extract<7:0>(v9162))
  t632 = (0x18 * extract<7:0>(v9162))
  t633 = (0x19 * extract<7:0>(v9162))
  t634 = (0x1a * extract<7:0>(v9162))
  t635 = (0x1b * extract<7:0>(v9162))
  t636 = (0x1c * extract<7:0>(v9162))
  t637 = (0x1d * extract<7:0>(v9162))
  t638 = (0x1e * extract<7:0>(v9162))
  t639 = (0x1f * extract<7:0>(v9162))
  t640 = (0x20 * extract<7:0>(v9162))
  t641 = (0x21 * extract<7:0>(v9162))
  t642 = (0x22 * extract<7:0>(v9162))
  t643 = (0x23 * extract<7:0>(v9162))
  t644 = (0x24 * extract<7:0>(v9162))
  t645 = (0x25 * extract<7:0>(v9162))
  t646 = (0x26 * extract<7:0>(v9162))
  t647 = (0x27 * extract<7:0>(v9162))
  t648 = (0x28 * extract<7:0>(v9162))
  t649 = (0x29 * extract<7:0>(v9162))
  t650 = (0x2a * extract<7:0>(v9162))
  t651 = (0x2b * extract<7:0>(v9162))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ead3c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409eaf6d: mov rbp, rsp
    rbp = v2770;

    // 0x1409eaf77: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1409eaf7f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1409eaf8b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1409eaf9a: sub rax, rcx
    rax = t1;

    // 0x1409eaf9d: mov rbx, rax
    rbx = v2811;

    // 0x1409eafc8: mov rsi, rax
    rsi = v2868;

    // 0x1409eafd5: mov rax, rdx
    rax = v2792;

    // 0x1409eafd8: mov r10, rdx
    r10 = v2792;

    // 0x1409eafdb: xor r10, r9
    r10 = v2872;

    // 0x1409eafe2: mov rcx, r10
    rcx = v2885;

    // 0x1409eafe9: mov rdx, r10
    rdx = v2885;

    // 0x1409eb000: mov r11, rax
    r11 = v2874;

    // 0x1409eb003: mov r8, rax
    r8 = v2874;

    // 0x1409eb006: xor r11, r10
    r11 = v2921;

    // 0x1409eb00d: mov rcx, r11
    rcx = v2934;

    // 0x1409eb014: mov rax, r11
    rax = v2934;

    // 0x1409eb01e: imul rbx, rsi
    rbx = v2819;

    // 0x1409eb026: mov r14, rsi
    r14 = v2870;

    // 0x1409eb04e: mov r10, r8
    r10 = v2925;

    // 0x1409eb051: xor r10, rdx
    r10 = v3011;

    // 0x1409eb058: mov rcx, r10
    rcx = v3022;

    // 0x1409eb05f: mov r11, r10
    r11 = v3022;

    // 0x1409eb096: mov r9, r8
    r9 = v2925;

    // 0x1409eb099: xor r9, rdx
    r9 = v3105;

    // 0x1409eb0a0: mov rcx, r9
    rcx = v3116;

    // 0x1409eb0a7: mov r10, r9
    r10 = v3116;

    // 0x1409eb0d2: mov rdx, rax
    rdx = v3177;

    // 0x1409eb0f6: mov r10, r8
    r10 = v2925;

    // 0x1409eb0f9: xor r10, r9
    r10 = v3216;

    // 0x1409eb100: mov rcx, r10
    rcx = v3227;

    // 0x1409eb107: mov rax, r10
    rax = v3227;

    // 0x1409eb122: mov r10, r8
    r10 = v2925;

    // 0x1409eb125: xor r10, r9
    r10 = v3267;

    // 0x1409eb12c: mov rcx, r10
    rcx = v3278;

    // 0x1409eb133: mov rbx, r10
    rbx = v3278;

    // 0x1409eb146: mov rdx, r14
    rdx = v2978;

    // 0x1409eb177: mov rbx, r8
    rbx = v2925;

    // 0x1409eb181: xor rbx, r10
    rbx = v3376;

    // 0x1409eb188: mov rcx, rbx
    rcx = v3398;

    // 0x1409eb18f: mov r14, rbx
    r14 = v3398;

    // 0x1409eb1cc: mov r14, r8
    r14 = v2925;

    // 0x1409eb1cf: xor r14, rbx
    r14 = v3483;

    // 0x1409eb1d6: mov rcx, r14
    rcx = v3494;

    // 0x1409eb1dd: mov r15, r14
    r15 = v3494;

    // 0x1409eb20f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1409eb228: mov r12, rax
    r12 = v3578;

    // 0x1409eb22b: xor r12, r15
    r12 = t2;

    // 0x1409eb22e: imul r12, r15
    r12 = t3;

    // 0x1409eb232: mov rcx, r12
    rcx = v3602;

    // 0x1409eb235: shr rcx, 0x3c
    rcx = t4;

    // 0x1409eb239: mov r14, r12
    r14 = v3602;

    // 0x1409eb23c: shr r14, 0x20
    r14 = t5;

    // 0x1409eb240: shr r14, cl
    r14 = t6;

    // 0x1409eb24f: xor r14, r12
    r14 = t7;

    // 0x1409eb252: imul r14, r15
    r14 = t8;

    // 0x1409eb260: mov r15, rax
    r15 = v3578;

    // 0x1409eb263: xor r15, rbx
    r15 = t9;

    // 0x1409eb266: imul r15, rbx
    r15 = t10;

    // 0x1409eb26a: mov rcx, r15
    rcx = v3673;

    // 0x1409eb26d: shr rcx, 0x3c
    rcx = t11;

    // 0x1409eb271: mov r8, r15
    r8 = v3673;

    // 0x1409eb274: shr r8, 0x20
    r8 = t12;

    // 0x1409eb278: shr r8, cl
    r8 = t13;

    // 0x1409eb27b: xor r8, r15
    r8 = t14;

    // 0x1409eb27e: imul r8, rbx
    r8 = t15;

    // 0x1409eb282: xor r14, r8
    r14 = t16;

    // 0x1409eb28f: xor rbx, r14
    rbx = t17;

    // 0x1409eb29c: mov r12, rax
    r12 = v3578;

    // 0x1409eb2a3: xor r12, r15
    r12 = t18;

    // 0x1409eb2a6: imul r12, r15
    r12 = t19;

    // 0x1409eb2aa: mov rcx, r12
    rcx = v3751;

    // 0x1409eb2ad: shr rcx, 0x3c
    rcx = t20;

    // 0x1409eb2b1: mov r14, r12
    r14 = v3751;

    // 0x1409eb2b4: shr r14, 0x20
    r14 = t21;

    // 0x1409eb2b8: shr r14, cl
    r14 = t22;

    // 0x1409eb2bb: xor r14, r12
    r14 = t23;

    // 0x1409eb2be: imul r14, r15
    r14 = t24;

    // 0x1409eb2c2: xor r14, r8
    r14 = t25;

    // 0x1409eb2d3: xor rax, r15
    rax = t26;

    // 0x1409eb2d6: imul rax, r15
    rax = t27;

    // 0x1409eb2da: mov rcx, rax
    rcx = v3818;

    // 0x1409eb2dd: shr rcx, 0x3c
    rcx = t28;

    // 0x1409eb2e1: mov r13, rax
    r13 = v3818;

    // 0x1409eb2e4: shr r13, 0x20
    r13 = t29;

    // 0x1409eb2e8: shr r13, cl
    r13 = t30;

    // 0x1409eb2f5: xor rcx, r14
    rcx = t31;

    // 0x1409eb2f8: or rcx, rbx
    rcx = t32;

    // 0x1409eb2fb: xor r13, rax
    r13 = t33;

    // 0x1409eb2fe: imul r13, r15
    r13 = t34;

    // 0x1409eb302: xor r13, r8
    r13 = t35;

    // 0x1409eb30f: xor rbx, r13
    rbx = t36;

    // 0x1409eb31c: or rbx, rcx
    rbx = t37;

    // 0x1409eb321: mov r15, rdi
    r15 = v2807;

    // 0x1409eb32b: sete bl
    rbx = t38;

    // 0x1409eb32e: and ebx, esi
    rbx = t39;

    // 0x1409eb330: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3333;

    // 0x1409eb337: or rsi, rdx
    rsi = v3633;

    // 0x1409eb33a: mov rdx, rsi
    rdx = v3937;

    // 0x1409eb34a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2838;

    // 0x1409eb34e: or rcx, rdi
    rcx = v3966;

    // 0x1409eb355: or rcx, rax
    rcx = v3975;

    // 0x1409eb358: mov rsi, rax
    rsi = v3975;

    // 0x1409eb35f: mov rax, rbx
    rax = v3928;

    // 0x1409eb366: or rcx, rbx
    rcx = t40;

    // 0x1409eb369: or rcx, rdx
    rcx = v4010;

    // 0x1409eb376: imul rbx, rcx
    rbx = t41;

    // 0x1409eb384: add rcx, rbx
    rcx = t42;

    // 0x1409eb387: mov rbx, rcx
    rbx = v4032;

    // 0x1409eb38a: or r10, rdi
    r10 = v3472;

    // 0x1409eb390: or r10, r11
    r10 = v4049;

    // 0x1409eb393: mov rcx, rax
    rcx = v3997;

    // 0x1409eb396: or rcx, rsi
    rcx = t43;

    // 0x1409eb3a0: or r10, rcx
    r10 = t44;

    // 0x1409eb3ad: imul rcx, r10
    rcx = t45;

    // 0x1409eb3bb: add rax, rcx
    rax = t46;

    // 0x1409eb3be: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x1409eb3c5: imul rbx, qword ptr [rcx + 0x100]
    rbx = t47;

    // 0x1409eb3e3: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1409eb3ed: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1409eb3f8: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1409eb403: mov r8, qword ptr [rcx + 0x50]
    r8 = v2054;

    // 0x1409eb40e: mov r14, qword ptr [rcx + 0xa8]
    r14 = v2315;

    // 0x1409eb415: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x1409eb423: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x1409eb431: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x1409eb43f: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1409eb44a: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1409eb455: mov rax, qword ptr [rbp - 0x18]
    rax = v2794;

    // 0x1409eb459: mov rcx, qword ptr [rbp - 8]
    rcx = v2963;

    // 0x1409eb46b: imul rsi, r8
    rsi = t48;

    // 0x1409eb46f: mov r9d, esi
    r9 = t49;

    // 0x1409eb472: and r9d, 0xfffffc
    r9 = t50;

    // 0x1409eb479: lea ecx, [rax + rsi]
    rcx = t51;

    // 0x1409eb482: and ecx, r12d
    rcx = t52;

    // 0x1409eb485: mov r13, rax
    r13 = v4261;

    // 0x1409eb488: mov r8, rax
    r8 = v4261;

    // 0x1409eb48f: mov r10, rsi
    r10 = v4265;

    // 0x1409eb492: shr r10, 0x18
    r10 = t53;

    // 0x1409eb496: mov ebx, r10d
    rbx = t54;

    // 0x1409eb499: and ebx, r12d
    rbx = t55;

    // 0x1409eb4a1: seta dil
    rdi = t56;

    // 0x1409eb4a5: lea r9d, [rdi + r13]
    r9 = t57;

    // 0x1409eb4b0: add r10d, r9d
    r10 = t58;

    // 0x1409eb4b3: mov r11d, r10d
    r11 = t58;

    // 0x1409eb4b6: shl r10, 0x18
    r10 = t59;

    // 0x1409eb4ba: or rcx, r10
    rcx = t60;

    // 0x1409eb4bd: and r11d, r12d
    r11 = t61;

    // 0x1409eb4c0: mov rdx, rax
    rdx = v4261;

    // 0x1409eb4ce: shr rsi, 0x30
    rsi = t62;

    // 0x1409eb4d2: add esi, edx
    rsi = t63;

    // 0x1409eb4da: seta r10b
    r10 = t64;

    // 0x1409eb4e8: sete r11b
    r11 = t65;

    // 0x1409eb4ec: and r11d, edi
    r11 = t66;

    // 0x1409eb4ef: or r11d, r10d
    r11 = t67;

    // 0x1409eb4f2: add r11d, esi
    r11 = t68;

    // 0x1409eb4f5: shl r11, 0x30
    r11 = t69;

    // 0x1409eb503: and rcx, rax
    rcx = t70;

    // 0x1409eb506: or rcx, r11
    rcx = t71;

    // 0x1409eb510: sub rsi, rcx
    rsi = t72;

    // 0x1409eb513: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4507;

    // 0x1409eb525: mov rsi, r15
    rsi = v3919;

    // 0x1409eb593: or r14, r9
    r14 = v4693;

    // 0x1409eb5cb: mov rax, r14
    rax = v4700;

    // 0x1409eb5db: or rax, r10
    rax = v4797;

    // 0x1409eb5e8: mov r11, rax
    r11 = v4815;

    // 0x1409eb5eb: xor r11, r10
    r11 = v4822;

    // 0x1409eb5f2: mov rcx, r11
    rcx = v4833;

    // 0x1409eb5f9: mov rdx, r11
    rdx = v4833;

    // 0x1409eb614: mov r11, rax
    r11 = v4815;

    // 0x1409eb617: xor r11, r10
    r11 = v4873;

    // 0x1409eb61e: mov rcx, r11
    rcx = v4884;

    // 0x1409eb625: mov rbx, r11
    rbx = v4884;

    // 0x1409eb650: mov rbx, rax
    rbx = v4815;

    // 0x1409eb65a: xor rbx, r11
    rbx = v4940;

    // 0x1409eb661: mov rcx, rbx
    rcx = v4962;

    // 0x1409eb668: mov r14, rbx
    r14 = v4962;

    // 0x1409eb68f: or rcx, r10
    rcx = v4933;

    // 0x1409eb69f: mov r11, rax
    r11 = v4815;

    // 0x1409eb6a2: xor r11, r10
    r11 = v5045;

    // 0x1409eb6a9: mov rcx, r11
    rcx = v5056;

    // 0x1409eb6b0: mov r14, r11
    r14 = v5056;

    // 0x1409eb6e9: imul rcx, r13
    rcx = v5135;

    // 0x1409eb6f4: mov r9, qword ptr [rbp - 0x70]
    r9 = v4190;

    // 0x1409eb702: mov r14, qword ptr [rbp - 0x10]
    r14 = v2978;

    // 0x1409eb706: imul r10, r14
    r10 = v5155;

    // 0x1409eb722: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4231;

    // 0x1409eb734: mov r12, qword ptr [rbp - 0x68]
    r12 = v3919;

    // 0x1409eb74c: imul r11, r13
    r11 = v5232;

    // 0x1409eb75c: imul r10, r14
    r10 = v5246;

    // 0x1409eb798: imul r11, r13
    r11 = v5324;

    // 0x1409eb7a8: imul r10, r14
    r10 = v5338;

    // 0x1409eb7eb: imul r11, r13
    r11 = v5417;

    // 0x1409eb7fb: imul r10, r14
    r10 = v5431;

    // 0x1409eb83d: imul r11, r13
    r11 = v5512;

    // 0x1409eb84d: imul r10, r14
    r10 = v5526;

    // 0x1409eb880: imul r11, r13
    r11 = v5594;

    // 0x1409eb890: imul r10, r14
    r10 = v5608;

    // 0x1409eb8a5: mov rcx, r9
    rcx = v5143;

    // 0x1409eb8a8: mov rdx, r9
    rdx = v5143;

    // 0x1409eb8df: mov r10, r15
    r10 = v4556;

    // 0x1409eb8f2: mov rbx, r13
    rbx = v5117;

    // 0x1409eb8f5: imul rbx, r10
    rbx = v5719;

    // 0x1409eb8f9: mov r9, qword ptr [rbp - 0x20]
    r9 = v3177;

    // 0x1409eb901: add r8, r10
    r8 = v5719;

    // 0x1409eb911: sub rsi, r8
    rsi = v5767;

    // 0x1409eb91a: mov r11, rdx
    r11 = v5659;

    // 0x1409eb920: add rdi, r8
    rdi = v5801;

    // 0x1409eb923: mov r8, qword ptr [rbp - 0x50]
    r8 = v3214;

    // 0x1409eb927: imul rsi, r8
    rsi = v5783;

    // 0x1409eb938: mov rax, qword ptr [rax + rdi]
    rax = v5198;

    // 0x1409eb97e: mov rcx, r13
    rcx = v5117;

    // 0x1409eb981: imul rcx, rdi
    rcx = v5865;

    // 0x1409eb985: add rax, rdi
    rax = v5865;

    // 0x1409eb9a2: sub rdx, rax
    rdx = v5947;

    // 0x1409eb9b8: add r10, rax
    r10 = v5981;

    // 0x1409eb9bb: imul rsi, r8
    rsi = v5965;

    // 0x1409eb9bf: mov r15, r8
    r15 = v5817;

    // 0x1409eb9e6: mov r9, r12
    r9 = v5213;

    // 0x1409eb9f9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2925;

    // 0x1409eba00: mov rcx, r10
    rcx = v6060;

    // 0x1409eba11: mov rax, rcx
    rax = v6064;

    // 0x1409eba17: mov rsi, rax
    rsi = v6075;

    // 0x1409eba1f: imul r8, r14
    r8 = v6052;

    // 0x1409eba30: mov r12, r10
    r12 = v6060;

    // 0x1409eba40: add rax, rsi
    rax = v6080;

    // 0x1409eba52: add rsi, rsi
    rsi = v6134;

    // 0x1409eba5f: lea rcx, [rax + r10]
    rcx = v6149;

    // 0x1409eba63: mov rbx, rcx
    rbx = v6151;

    // 0x1409eba66: sub rcx, rsi
    rcx = v6151;

    // 0x1409eba6c: mov rdx, rax
    rdx = v6116;

    // 0x1409ebab7: mov rax, rsi
    rax = v6265;

    // 0x1409ebaca: imul rcx, r15
    rcx = v6311;

    // 0x1409ebaef: mov rax, qword ptr [rbp - 0x18]
    rax = v5833;

    // 0x1409ebaf3: mov rdi, rax
    rdi = v6354;

    // 0x1409ebaf6: xor rdi, rdx
    rdi = t73;

    // 0x1409ebaf9: imul rdi, rdx
    rdi = t74;

    // 0x1409ebafd: mov rcx, rdi
    rcx = v6365;

    // 0x1409ebb00: shr rcx, 0x3c
    rcx = t75;

    // 0x1409ebb04: mov rsi, rdi
    rsi = v6365;

    // 0x1409ebb07: shr rsi, 0x20
    rsi = t76;

    // 0x1409ebb0b: shr rsi, cl
    rsi = t77;

    // 0x1409ebb18: mov r10, rax
    r10 = v6354;

    // 0x1409ebb1b: mov r11, rax
    r11 = v6354;

    // 0x1409ebb1e: xor r10, r8
    r10 = t78;

    // 0x1409ebb21: imul r10, r8
    r10 = t79;

    // 0x1409ebb25: mov rcx, r10
    rcx = v6407;

    // 0x1409ebb28: shr rcx, 0x3c
    rcx = t80;

    // 0x1409ebb2c: mov rax, r10
    rax = v6407;

    // 0x1409ebb2f: shr rax, 0x20
    rax = t81;

    // 0x1409ebb33: shr rax, cl
    rax = t82;

    // 0x1409ebb36: xor rsi, rdi
    rsi = t83;

    // 0x1409ebb39: imul rsi, rdx
    rsi = t84;

    // 0x1409ebb3d: xor rax, r10
    rax = t85;

    // 0x1409ebb40: imul rax, r8
    rax = t86;

    // 0x1409ebb44: xor rsi, rax
    rsi = t87;

    // 0x1409ebb51: add rdx, rsi
    rdx = t88;

    // 0x1409ebb5e: mov rdi, r11
    rdi = v6398;

    // 0x1409ebb61: xor rdi, rsi
    rdi = t89;

    // 0x1409ebb64: imul rdi, rsi
    rdi = t90;

    // 0x1409ebb68: mov rcx, rdi
    rcx = v6486;

    // 0x1409ebb6b: shr rcx, 0x3c
    rcx = t91;

    // 0x1409ebb6f: mov r8, rdi
    r8 = v6486;

    // 0x1409ebb72: shr r8, 0x20
    r8 = t92;

    // 0x1409ebb76: shr r8, cl
    r8 = t93;

    // 0x1409ebb79: xor r8, rdi
    r8 = t94;

    // 0x1409ebb7c: imul r8, rsi
    r8 = t95;

    // 0x1409ebb80: xor r8, rax
    r8 = t96;

    // 0x1409ebb8d: xor rdi, r8
    rdi = t97;

    // 0x1409ebb9a: mov r8, r11
    r8 = v6398;

    // 0x1409ebb9d: xor r8, rsi
    r8 = t98;

    // 0x1409ebba0: imul r8, rsi
    r8 = t99;

    // 0x1409ebba4: mov rcx, r8
    rcx = v6553;

    // 0x1409ebba7: shr rcx, 0x3c
    rcx = t100;

    // 0x1409ebbab: mov r10, r8
    r10 = v6553;

    // 0x1409ebbae: shr r10, 0x20
    r10 = t101;

    // 0x1409ebbb2: shr r10, cl
    r10 = t102;

    // 0x1409ebbb5: xor r10, r8
    r10 = t103;

    // 0x1409ebbb8: imul r10, rsi
    r10 = t104;

    // 0x1409ebbbc: xor r10, rax
    r10 = t105;

    // 0x1409ebbc9: xor rcx, r10
    rcx = t106;

    // 0x1409ebbce: or rcx, rdi
    rcx = t107;

    // 0x1409ebbd1: sete sil
    rsi = t108;

    // 0x1409ebbdf: mov r8, r11
    r8 = v6398;

    // 0x1409ebbe2: xor r8, rdi
    r8 = t109;

    // 0x1409ebbe5: imul r8, rdi
    r8 = t110;

    // 0x1409ebbe9: mov rcx, r8
    rcx = v6636;

    // 0x1409ebbec: shr rcx, 0x3c
    rcx = t111;

    // 0x1409ebbf0: mov r10, r8
    r10 = v6636;

    // 0x1409ebbf3: shr r10, 0x20
    r10 = t112;

    // 0x1409ebbf7: shr r10, cl
    r10 = t113;

    // 0x1409ebbfa: xor r10, r8
    r10 = t114;

    // 0x1409ebbfd: imul r10, rdi
    r10 = t115;

    // 0x1409ebc01: xor r10, rax
    r10 = t116;

    // 0x1409ebc14: sete r8b
    r8 = t117;

    // 0x1409ebc22: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4815;

    // 0x1409ebc29: xor rdi, rax
    rdi = v6702;

    // 0x1409ebc30: mov rcx, rdi
    rcx = v6713;

    // 0x1409ebc37: mov r10, rdi
    r10 = v6713;

    // 0x1409ebc41: and r8d, esi
    r8 = t118;

    // 0x1409ebc57: imul rdx, r8
    rdx = t119;

    // 0x1409ebc5b: mov rcx, r10
    rcx = v6772;

    // 0x1409ebc5e: sub rcx, rdx
    rcx = t120;

    // 0x1409ebc6b: add rax, rcx
    rax = t121;

    // 0x1409ebc6e: imul rax, r13
    rax = v6806;

    // 0x1409ebc72: mov r11, r13
    r11 = v5117;

    // 0x1409ebc75: add rax, rdx
    rax = t122;

    // 0x1409ebc82: mov r10, r12
    r10 = v6107;

    // 0x1409ebc85: mov rsi, r12
    rsi = v6107;

    // 0x1409ebc88: xor rsi, rdx
    rsi = v6828;

    // 0x1409ebc8f: mov rcx, rsi
    rcx = v6841;

    // 0x1409ebc96: mov rdi, rsi
    rdi = v6841;

    // 0x1409ebc9d: shr rdi, cl
    rdi = v6856;

    // 0x1409ebcab: mov rcx, r14
    rcx = v5163;

    // 0x1409ebcae: mov r8, r9
    r8 = v6040;

    // 0x1409ebcc2: sub rdx, rax
    rdx = t123;

    // 0x1409ebcc5: imul rdx, rcx
    rdx = v6912;

    // 0x1409ebcc9: sub rdi, rax
    rdi = t124;

    // 0x1409ebccc: sub rdi, rdx
    rdi = t125;

    // 0x1409ebcd9: add rsi, rdi
    rsi = t126;

    // 0x1409ebce6: xor r10, r9
    r10 = v6950;

    // 0x1409ebced: mov rcx, r10
    rcx = v6959;

    // 0x1409ebcf4: mov rdi, r10
    rdi = v6959;

    // 0x1409ebd15: mov rcx, rdi
    rcx = v6999;

    // 0x1409ebd18: sub rcx, rax
    rcx = t127;

    // 0x1409ebd1b: sub rcx, rdx
    rcx = t128;

    // 0x1409ebd1e: sub rcx, rsi
    rcx = v7031;

    // 0x1409ebd2b: add r9, rcx
    r9 = t129;

    // 0x1409ebd36: lea rbx, [rdx + rsi]
    rbx = v6920;

    // 0x1409ebd3a: lea rcx, [rbx + rax]
    rcx = t130;

    // 0x1409ebd3e: add rcx, r9
    rcx = v7063;

    // 0x1409ebd4b: sub r14, rcx
    r14 = t131;

    // 0x1409ebd58: mov r13, qword ptr [rbp - 0x40]
    r13 = v3578;

    // 0x1409ebd5c: xor r13, r15
    r13 = t132;

    // 0x1409ebd5f: imul r13, r15
    r13 = t133;

    // 0x1409ebd63: mov rcx, r13
    rcx = v7094;

    // 0x1409ebd66: shr rcx, 0x3c
    rcx = t134;

    // 0x1409ebd6a: mov rdi, r13
    rdi = v7094;

    // 0x1409ebd6d: shr rdi, 0x20
    rdi = t135;

    // 0x1409ebd71: shr rdi, cl
    rdi = t136;

    // 0x1409ebd74: xor rdi, r13
    rdi = t137;

    // 0x1409ebd77: imul rdi, r15
    rdi = t138;

    // 0x1409ebd7b: xor rdi, qword ptr [rbp - 0x60]
    rdi = t139;

    // 0x1409ebd83: mov rcx, rdi
    rcx = v7134;

    // 0x1409ebd86: sub rcx, rax
    rcx = t140;

    // 0x1409ebd89: sub rcx, rdx
    rcx = t141;

    // 0x1409ebd8c: sub rcx, rsi
    rcx = v7162;

    // 0x1409ebd8f: mov r13, qword ptr [rbp - 0x78]
    r13 = v3975;

    // 0x1409ebd93: imul r14, r13
    r14 = v7075;

    // 0x1409ebd97: sub rcx, r9
    rcx = v7170;

    // 0x1409ebd9a: sub rcx, r14
    rcx = t142;

    // 0x1409ebda7: add rdx, rcx
    rdx = t143;

    // 0x1409ebdaa: add rax, qword ptr [rbp - 0xc8]
    rax = t144;

    // 0x1409ebdb1: add rax, rbx
    rax = t145;

    // 0x1409ebdb4: add rax, r9
    rax = v7218;

    // 0x1409ebdb7: add rax, r14
    rax = t146;

    // 0x1409ebdc4: add rcx, rax
    rcx = t147;

    // 0x1409ebdc7: imul rdx, qword ptr [rbp - 0x80]
    rdx = t148;

    // 0x1409ebdcc: add rcx, rdx
    rcx = t149;

    // 0x1409ebdea: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4151;

    // 0x1409ebdf1: imul rcx, rdx
    rcx = t150;

    // 0x1409ebdf5: sub rdx, rax
    rdx = t151;

    // 0x1409ebe02: add rdx, rsi
    rdx = t152;

    // 0x1409ebe05: mov r12, qword ptr [rbp - 0x20]
    r12 = v6743;

    // 0x1409ebe09: mov r9, r12
    r9 = v7310;

    // 0x1409ebe0c: imul r9, rdx
    r9 = t153;

    // 0x1409ebe10: add rax, r9
    rax = t154;

    // 0x1409ebe13: sub rsi, rax
    rsi = t155;

    // 0x1409ebe16: add rcx, rsi
    rcx = t156;

    // 0x1409ebe19: mov rdi, r11
    rdi = v6818;

    // 0x1409ebe23: imul rcx, r11
    rcx = v7334;

    // 0x1409ebe27: add r9, rcx
    r9 = t157;

    // 0x1409ebe2a: sub rdx, r9
    rdx = t158;

    // 0x1409ebe3a: mov r8, qword ptr [rbp - 0x70]
    r8 = v4190;

    // 0x1409ebe3e: mov rbx, r8
    rbx = v7384;

    // 0x1409ebe41: sub rbx, rax
    rbx = t159;

    // 0x1409ebe44: add rbx, r9
    rbx = t160;

    // 0x1409ebe47: mov r10, qword ptr [rbp - 0x10]
    r10 = v6892;

    // 0x1409ebe4b: imul rdx, r10
    rdx = v7367;

    // 0x1409ebe4f: add rsi, qword ptr [rbp - 0x18]
    rsi = t161;

    // 0x1409ebe53: sub rsi, rdx
    rsi = t162;

    // 0x1409ebe56: sub rsi, rcx
    rsi = t163;

    // 0x1409ebe59: mov r15, qword ptr [rbp - 0x110]
    r15 = v3937;

    // 0x1409ebe64: sub rbx, rdx
    rbx = t164;

    // 0x1409ebe67: sub rbx, rcx
    rbx = t165;

    // 0x1409ebe6a: sub rbx, rsi
    rbx = v7448;

    // 0x1409ebe77: add r9, rbx
    r9 = t166;

    // 0x1409ebe7a: imul r9, r13
    r9 = v7466;

    // 0x1409ebe7e: mov r11, r13
    r11 = v7178;

    // 0x1409ebe8f: sub rbx, rax
    rbx = t167;

    // 0x1409ebe92: sub rbx, rdx
    rbx = t168;

    // 0x1409ebe95: sub rbx, rcx
    rbx = t169;

    // 0x1409ebe98: sub rbx, rsi
    rbx = v7502;

    // 0x1409ebe9b: sub rbx, r9
    rbx = t170;

    // 0x1409ebea8: add r14, rbx
    r14 = t171;

    // 0x1409ebeab: add rcx, rax
    rcx = t172;

    // 0x1409ebeae: add rcx, rdx
    rcx = t173;

    // 0x1409ebeb1: add rcx, rsi
    rcx = v7544;

    // 0x1409ebeb4: add rcx, r9
    rcx = t174;

    // 0x1409ebec1: add r13, rcx
    r13 = t175;

    // 0x1409ebec4: mov rax, qword ptr [rbp - 0x80]
    rax = v3928;

    // 0x1409ebec8: imul r14, rax
    r14 = t176;

    // 0x1409ebecc: add r13, r14
    r13 = t177;

    // 0x1409ebecf: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4164;

    // 0x1409ebed6: sub rdx, qword ptr [rbp - 8]
    rdx = t178;

    // 0x1409ebee4: add rdx, rcx
    rdx = t179;

    // 0x1409ebee7: mov rbx, rdi
    rbx = v7342;

    // 0x1409ebeed: or rbx, r12
    rbx = t180;

    // 0x1409ebef4: imul rbx, rdx
    rbx = t181;

    // 0x1409ebef8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4566;

    // 0x1409ebf02: add rsi, qword ptr [rbp - 0xc0]
    rsi = t182;

    // 0x1409ebf09: sub rsi, rbx
    rsi = t183;

    // 0x1409ebf0c: sub rdx, rbx
    rdx = t184;

    // 0x1409ebf0f: add rbx, qword ptr [rbp - 0xf8]
    rbx = t185;

    // 0x1409ebf1a: sub rdx, rsi
    rdx = v7669;

    // 0x1409ebf1d: add rbx, rsi
    rbx = v7677;

    // 0x1409ebf20: imul rdx, qword ptr [rbp - 0xd0]
    rdx = t186;

    // 0x1409ebf28: add rbx, rdx
    rbx = t187;

    // 0x1409ebf2b: mov r9, r11
    r9 = v7478;

    // 0x1409ebf31: or r9, r15
    r9 = v7719;

    // 0x1409ebf34: mov rcx, r9
    rcx = v7726;

    // 0x1409ebf37: or rcx, rax
    rcx = t188;

    // 0x1409ebf48: imul rax, rcx
    rax = t189;

    // 0x1409ebf56: add r8, rax
    r8 = t190;

    // 0x1409ebf59: imul r8, qword ptr [rbp - 0x138]
    r8 = t191;

    // 0x1409ebf6b: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4815;

    // 0x1409ebf72: mov r15, r11
    r15 = v7775;

    // 0x1409ebf75: xor r15, rdi
    r15 = v7773;

    // 0x1409ebf7c: mov rcx, r15
    rcx = v7786;

    // 0x1409ebf83: mov rax, r15
    rax = v7786;

    // 0x1409ebf9a: mov rax, r11
    rax = v7775;

    // 0x1409ebf9d: xor rax, rdx
    rax = v7822;

    // 0x1409ebfa4: mov rcx, rax
    rcx = v7833;

    // 0x1409ebfab: mov rsi, rax
    rsi = v7833;

    // 0x1409ebfbe: mov rax, qword ptr [rbp - 0x68]
    rax = v3919;

    // 0x1409ebfcc: mov r15, qword ptr [rbp - 0x40]
    r15 = v3578;

    // 0x1409ebfd0: sub r15, r11
    r15 = v7908;

    // 0x1409ebfd7: imul r15, r12
    r15 = t192;

    // 0x1409ebfe0: mov r10, qword ptr [rbp - 0x108]
    r10 = v4519;

    // 0x1409ebff4: mov rax, qword ptr [rbp - 0x120]
    rax = v4261;

    // 0x1409ec020: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6003;

    // 0x1409ec027: mov r12, qword ptr [rbp - 0xe0]
    r12 = v6333;

    // 0x1409ec032: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4297;

    // 0x1409ec045: or rax, r10
    rax = v8057;

    // 0x1409ec04d: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x1409ec054: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7256;

    // 0x1409ec091: or rax, rsi
    rax = v8183;

    // 0x1409ec0a2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7910;

    // 0x1409ec0a6: sub rdx, r15
    rdx = t193;

    // 0x1409ec0a9: lea rax, [r15 + r11]
    rax = v7929;

    // 0x1409ec0ad: sub rcx, rax
    rcx = t194;

    // 0x1409ec0b0: mov r15, qword ptr [rbp - 0x98]
    r15 = v6818;

    // 0x1409ec0b7: imul rcx, r15
    rcx = v8215;

    // 0x1409ec0bb: add rax, rcx
    rax = t195;

    // 0x1409ec0be: sub rdx, rcx
    rdx = t196;

    // 0x1409ec0c1: imul rdx, qword ptr [rbp - 0x30]
    rdx = t197;

    // 0x1409ec0c6: add rdx, rax
    rdx = t198;

    // 0x1409ec0da: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4205;

    // 0x1409ec0e1: imul rax, rcx
    rax = t199;

    // 0x1409ec0e5: sub rcx, r11
    rcx = v8270;

    // 0x1409ec0eb: mov r8, qword ptr [rbp - 0x20]
    r8 = v6743;

    // 0x1409ec0ef: or r9, r8
    r9 = t200;

    // 0x1409ec0f2: imul r9, rcx
    r9 = t201;

    // 0x1409ec0f6: sub rax, r11
    rax = v8272;

    // 0x1409ec0f9: sub rax, r9
    rax = t202;

    // 0x1409ec0fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3928;

    // 0x1409ec100: imul rax, rbx
    rax = t203;

    // 0x1409ec104: add rax, r9
    rax = t204;

    // 0x1409ec107: add rax, r11
    rax = v8326;

    // 0x1409ec12c: mov rax, qword ptr [rbp - 0x28]
    rax = v4244;

    // 0x1409ec130: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5833;

    // 0x1409ec134: sub rax, rsi
    rax = t205;

    // 0x1409ec13b: mov rcx, qword ptr [rbp - 8]
    rcx = v7621;

    // 0x1409ec13f: imul rcx, rax
    rcx = t206;

    // 0x1409ec147: add rsi, rcx
    rsi = t207;

    // 0x1409ec158: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4190;

    // 0x1409ec160: sub rcx, rsi
    rcx = t208;

    // 0x1409ec163: add rdi, rcx
    rdi = t209;

    // 0x1409ec166: mov rax, qword ptr [rbp - 0x90]
    rax = v3333;

    // 0x1409ec171: sub rdx, rsi
    rdx = t210;

    // 0x1409ec174: sub rdx, rdi
    rdx = v8461;

    // 0x1409ec181: add r14, rdx
    r14 = t211;

    // 0x1409ec18e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6772;

    // 0x1409ec195: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6892;

    // 0x1409ec199: imul r9, rsi
    r9 = v8491;

    // 0x1409ec1a0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6999;

    // 0x1409ec1be: imul r11, r8
    r11 = t212;

    // 0x1409ec1cc: add r10, r11
    r10 = t213;

    // 0x1409ec1cf: imul r10, r15
    r10 = v8541;

    // 0x1409ec1d3: sub r11, r10
    r11 = t214;

    // 0x1409ec1e0: lea rcx, [r11 + r8]
    rcx = t215;

    // 0x1409ec1e4: imul rcx, rsi
    rcx = v8563;

    // 0x1409ec1ec: sub r11, rcx
    r11 = t216;

    // 0x1409ec1f9: add r15, r11
    r15 = t217;

    // 0x1409ec200: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3633;

    // 0x1409ec20f: sub r11, r15
    r11 = v8580;

    // 0x1409ec212: add r8, r11
    r8 = t218;

    // 0x1409ec219: mov rax, qword ptr [rbp - 0xa8]
    rax = v2925;

    // 0x1409ec240: add r12, rax
    r12 = v8632;

    // 0x1409ec243: sub r13, rax
    r13 = v8646;

    // 0x1409ec250: mov rax, qword ptr [rbp - 0x58]
    rax = v6265;

    // 0x1409ec258: add rax, r13
    rax = v8668;

    // 0x1409ec25b: add rsi, r13
    rsi = v8670;

    // 0x1409ec25e: imul rax, qword ptr [rbp - 0x78]
    rax = v8674;

    // 0x1409ec263: add r12, rax
    r12 = v8690;

    // 0x1409ec269: imul rsi, rbx
    rsi = t219;

    // 0x1409ec26d: add rsi, r12
    rsi = t220;

    // 0x1409ec270: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x1409ec288: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4218;

    // 0x1409ec28f: imul rax, r13
    rax = t221;

    // 0x1409ec293: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6818;

    // 0x1409ec29a: imul rsi, r13
    rsi = v8737;

    // 0x1409ec2a8: imul r12, rsi
    r12 = t222;

    // 0x1409ec2ac: add r12, rax
    r12 = t223;

    // 0x1409ec2b9: imul rax, r13
    rax = t224;

    // 0x1409ec2c7: imul r13, rsi
    r13 = t225;

    // 0x1409ec2cb: add r13, rax
    r13 = t226;

    // 0x1409ec2ce: imul r13, qword ptr [rbp - 0x30]
    r13 = t227;

    // 0x1409ec2d3: add r13, r12
    r13 = t228;

    // 0x1409ec2dd: mov rax, qword ptr [rbp - 0x150]
    rax = v4108;

    // 0x1409ec2eb: mov rax, qword ptr [rbp - 0x148]
    rax = v4123;

    // 0x1409ec2f9: mov r12, rcx
    r12 = v8722;

    // 0x1409ec2fc: mov rcx, qword ptr [rbp - 8]
    rcx = v8397;

    // 0x1409ec300: add rcx, rdi
    rcx = v8834;

    // 0x1409ec303: mov rax, qword ptr [rbp - 0x28]
    rax = v8376;

    // 0x1409ec307: sub rax, rcx
    rax = t229;

    // 0x1409ec30a: sub rax, r14
    rax = v8846;

    // 0x1409ec30d: imul rax, qword ptr [rbp - 0xd0]
    rax = t230;

    // 0x1409ec315: add rdi, qword ptr [rbp - 0x18]
    rdi = v8412;

    // 0x1409ec319: add rdi, r14
    rdi = v8866;

    // 0x1409ec31c: add rdi, rax
    rdi = t231;

    // 0x1409ec327: mov rax, qword ptr [rbp - 0x60]
    rax = v7134;

    // 0x1409ec32b: sub rax, r9
    rax = t232;

    // 0x1409ec32e: sub rax, rdx
    rax = v8903;

    // 0x1409ec331: mov rsi, rax
    rsi = v8911;

    // 0x1409ec33e: add rax, rsi
    rax = t233;

    // 0x1409ec348: add r9, rdx
    r9 = v8931;

    // 0x1409ec358: imul rax, rbx
    rax = t234;

    // 0x1409ec35c: add rdx, rax
    rdx = t235;

    // 0x1409ec371: imul rax, qword ptr [rbp - 0x20]
    rax = t236;

    // 0x1409ec376: sub r11, r8
    r11 = v8612;

    // 0x1409ec383: add rdx, r11
    rdx = t237;

    // 0x1409ec386: imul rdx, qword ptr [rbp - 0x78]
    rdx = v8996;

    // 0x1409ec38b: sub r11, rdx
    r11 = t238;

    // 0x1409ec398: add rsi, r11
    rsi = t239;

    // 0x1409ec39b: imul rsi, rbx
    rsi = t240;

    // 0x1409ec39f: add rax, qword ptr [rbp - 0xb0]
    rax = t241;

    // 0x1409ec3a6: add rax, r10
    rax = t242;

    // 0x1409ec3a9: add rax, qword ptr [rbp - 0x10]
    rax = t243;

    // 0x1409ec3ad: add rax, r15
    rax = v9046;

    // 0x1409ec3b0: add rax, r8
    rax = v9054;

    // 0x1409ec3b3: add rax, rdx
    rax = t244;

    // 0x1409ec3b6: add rax, rsi
    rax = t245;

    // 0x1409ec3c3: add rcx, rax
    rcx = t246;

    // 0x1409ec3c6: add rcx, qword ptr [rbp - 0x38]
    rcx = t247;

    // 0x1409ec3d1: pop rbp
    rbp = v2057;

    // 0x14044afc6: mov rsp, r12
    rsp = v8832;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7584;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7709;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7769;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8249;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8334;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8714;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8787;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8806;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8819;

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
    rdx = v8882;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044afd6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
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
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x1403a96d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ead4d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ead5e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409eaf6c: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409eaf87: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t332;
    *(uint8_t*)0x7fff001fee1e = t333;
    *(uint8_t*)0x7fff001fee1d = t334;
    *(uint8_t*)0x7fff001fee1c = t335;
    *(uint8_t*)0x7fff001fee1b = t336;
    *(uint8_t*)0x7fff001fee1a = t337;
    *(uint8_t*)0x7fff001fee19 = t338;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x1409eafac: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x46be4a67e9774649;

    // 0x1409eafb2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x1409eafc2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x46be4a67e977464a;

    // 0x1409eb022: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t339;
    *(uint8_t*)0x7fff001fee2e = t340;
    *(uint8_t*)0x7fff001fee2d = t341;
    *(uint8_t*)0x7fff001fee2c = t342;
    *(uint8_t*)0x7fff001fee2b = t343;
    *(uint8_t*)0x7fff001fee2a = t344;
    *(uint8_t*)0x7fff001fee29 = t345;
    *(uint64_t*)0x7fff001fee28 = v2963;

    // 0x1409eb073: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2991;

    // 0x1409eb0c5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3aab3ecda59a73bf;

    // 0x1409eb0d5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3177;

    // 0x1409eb0e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2497bed8eea8d200;

    // 0x1409eb149: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2978;

    // 0x1409eb14f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3333;

    // 0x1409eb17a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2925;

    // 0x1409eb1a3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3263;

    // 0x1409eb205: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd98e77f8676f6856;

    // 0x1409eb221: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1409eb248: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3633;

    // 0x1409eb29f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t346;
    *(uint8_t*)0x7fff001fedf6 = t347;
    *(uint8_t*)0x7fff001fedf5 = t348;
    *(uint8_t*)0x7fff001fedf4 = t349;
    *(uint8_t*)0x7fff001fedf3 = t350;
    *(uint8_t*)0x7fff001fedf2 = t351;
    *(uint8_t*)0x7fff001fedf1 = t352;
    *(uint64_t*)0x7fff001fedf0 = v3578;

    // 0x1409eb2c5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t353;
    *(uint8_t*)0x7fff001fedd6 = t354;
    *(uint8_t*)0x7fff001fedd5 = t355;
    *(uint8_t*)0x7fff001fedd4 = t356;
    *(uint8_t*)0x7fff001fedd3 = t357;
    *(uint8_t*)0x7fff001fedd2 = t358;
    *(uint8_t*)0x7fff001fedd1 = t359;
    *(uint64_t*)0x7fff001fedd0 = v3709;

    // 0x1409eb312: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3214;

    // 0x1409eb32e: and ebx, esi
    *(bytes<0>*)<sym> = t360;

    // 0x1409eb33d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3937;

    // 0x1409eb35b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3975;

    // 0x1409eb362: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t361;
    *(uint8_t*)0x7fff001fedb6 = t362;
    *(uint8_t*)0x7fff001fedb5 = t363;
    *(uint8_t*)0x7fff001fedb4 = t364;
    *(uint8_t*)0x7fff001fedb3 = t365;
    *(uint8_t*)0x7fff001fedb2 = t366;
    *(uint8_t*)0x7fff001fedb1 = t367;
    *(uint64_t*)0x7fff001fedb0 = v3928;

    // 0x1409eb399: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t368;
    *(uint8_t*)0x7fff001fed66 = t369;
    *(uint8_t*)0x7fff001fed65 = t370;
    *(uint8_t*)0x7fff001fed64 = t371;
    *(uint8_t*)0x7fff001fed63 = t372;
    *(uint8_t*)0x7fff001fed62 = t373;
    *(uint8_t*)0x7fff001fed61 = t374;
    *(uint64_t*)0x7fff001fed60 = v4065;

    // 0x1409eb3cd: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t375;
    *(uint8_t*)0x7fff001fece6 = t376;
    *(uint8_t*)0x7fff001fece5 = t377;
    *(uint8_t*)0x7fff001fece4 = t378;
    *(uint8_t*)0x7fff001fece3 = t379;
    *(uint8_t*)0x7fff001fece2 = t380;
    *(uint8_t*)0x7fff001fece1 = t381;
    *(uint64_t*)0x7fff001fece0 = v4108;

    // 0x1409eb3dc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4123;

    // 0x1409eb3e6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x4e;
    *(uint8_t*)0x7fff001fed6e = 0x70;
    *(uint8_t*)0x7fff001fed6d = 0x79;
    *(uint8_t*)0x7fff001fed6c = 0xec;
    *(uint8_t*)0x7fff001fed6b = 0xe2;
    *(uint8_t*)0x7fff001fed6a = 0x98;
    *(uint8_t*)0x7fff001fed69 = 0x8b;
    *(uint64_t*)0x7fff001fed68 = v4138;

    // 0x1409eb3f1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t382;
    *(uint8_t*)0x7fff001fed36 = t383;
    *(uint8_t*)0x7fff001fed35 = t384;
    *(uint8_t*)0x7fff001fed34 = t385;
    *(uint8_t*)0x7fff001fed33 = t386;
    *(uint8_t*)0x7fff001fed32 = t387;
    *(uint8_t*)0x7fff001fed31 = t388;
    *(uint64_t*)0x7fff001fed30 = v4151;

    // 0x1409eb3fc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t389;
    *(uint8_t*)0x7fff001fed1e = t390;
    *(uint8_t*)0x7fff001fed1d = t391;
    *(uint8_t*)0x7fff001fed1c = t392;
    *(uint8_t*)0x7fff001fed1b = t393;
    *(uint8_t*)0x7fff001fed1a = t394;
    *(uint8_t*)0x7fff001fed19 = t395;
    *(uint64_t*)0x7fff001fed18 = v4164;

    // 0x1409eb407: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v4177;

    // 0x1409eb41c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4192;

    // 0x1409eb42a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t403;
    *(uint8_t*)0x7fff001fecf6 = t404;
    *(uint8_t*)0x7fff001fecf5 = t405;
    *(uint8_t*)0x7fff001fecf4 = t406;
    *(uint8_t*)0x7fff001fecf3 = t407;
    *(uint8_t*)0x7fff001fecf2 = t408;
    *(uint8_t*)0x7fff001fecf1 = t409;
    *(uint64_t*)0x7fff001fecf0 = v4205;

    // 0x1409eb438: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t410;
    *(uint8_t*)0x7fff001fed76 = t411;
    *(uint8_t*)0x7fff001fed75 = t412;
    *(uint8_t*)0x7fff001fed74 = t413;
    *(uint8_t*)0x7fff001fed73 = t414;
    *(uint8_t*)0x7fff001fed72 = t415;
    *(uint8_t*)0x7fff001fed71 = t416;
    *(uint64_t*)0x7fff001fed70 = v4218;

    // 0x1409eb446: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t417;
    *(uint8_t*)0x7fff001fedde = t418;
    *(uint8_t*)0x7fff001feddd = t419;
    *(uint8_t*)0x7fff001feddc = t420;
    *(uint8_t*)0x7fff001feddb = t421;
    *(uint8_t*)0x7fff001fedda = t422;
    *(uint8_t*)0x7fff001fedd9 = t423;
    *(uint64_t*)0x7fff001fedd8 = v4231;

    // 0x1409eb451: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t424;
    *(uint8_t*)0x7fff001fee0e = t425;
    *(uint8_t*)0x7fff001fee0d = t426;
    *(uint8_t*)0x7fff001fee0c = t427;
    *(uint8_t*)0x7fff001fee0b = t428;
    *(uint8_t*)0x7fff001fee0a = t429;
    *(uint8_t*)0x7fff001fee09 = t430;
    *(uint64_t*)0x7fff001fee08 = v4244;

    // 0x1409eb46f: mov r9d, esi
    *(bytes<0>*)<sym> = t431;

    // 0x1409eb472: and r9d, 0xfffffc
    *(bytes<0>*)<sym> = t432;

    // 0x1409eb479: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t431;

    // 0x1409eb482: and ecx, r12d
    *(bytes<0>*)<sym> = t433;

    // 0x1409eb496: mov ebx, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x1409eb499: and ebx, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x1409eb49e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x1409eb4a5: lea r9d, [rdi + r13]
    *(bytes<0>*)<sym> = t437;

    // 0x1409eb4a9: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4297;

    // 0x1409eb4b0: add r10d, r9d
    *(bytes<0>*)<sym> = t438;

    // 0x1409eb4bd: and r11d, r12d
    *(bytes<0>*)<sym> = t439;

    // 0x1409eb4c3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4261;

    // 0x1409eb4d2: add esi, edx
    *(bytes<0>*)<sym> = t440;

    // 0x1409eb4d7: cmp ebx, r11d
    *(bytes<0>*)<sym> = t441;

    // 0x1409eb4e1: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t442;

    // 0x1409eb4ec: and r11d, edi
    *(bytes<0>*)<sym> = t443;

    // 0x1409eb4ef: or r11d, r10d
    *(bytes<0>*)<sym> = t444;

    // 0x1409eb4f2: add r11d, esi
    *(bytes<0>*)<sym> = t445;

    // 0x1409eb528: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xbb;
    *(uint8_t*)0x7fff001fedce = 0x5c;
    *(uint8_t*)0x7fff001fedcd = 0xf8;
    *(uint8_t*)0x7fff001fedcc = 0x6d;
    *(uint8_t*)0x7fff001fedcb = 0x64;
    *(uint8_t*)0x7fff001fedca = 0x95;
    *(uint8_t*)0x7fff001fedc9 = 0x2e;
    *(uint64_t*)0x7fff001fedc8 = v3919;

    // 0x1409eb536: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v4190;

    // 0x1409eb54d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4574;

    // 0x1409eb55c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4519;

    // 0x1409eb57f: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409eb59c: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409eb5a6: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409eb5bd: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4770;

    // 0x1409eb653: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4815;

    // 0x1409eb67c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4869;

    // 0x1409eb6ce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409eb6de: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xd4;
    *(uint8_t*)0x7fff001fed46 = 0x1;
    *(uint8_t*)0x7fff001fed45 = 0xa3;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0xce;
    *(uint8_t*)0x7fff001fed42 = 0x8b;
    *(uint8_t*)0x7fff001fed41 = 0xef;
    *(uint64_t*)0x7fff001fed40 = v4566;

    // 0x1409eb718: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x2b;
    *(uint8_t*)0x7fff001fed3e = 0xfe;
    *(uint8_t*)0x7fff001fed3d = 0xdc;
    *(uint8_t*)0x7fff001fed3c = 0xf7;
    *(uint8_t*)0x7fff001fed3b = 0x31;
    *(uint8_t*)0x7fff001fed3a = 0x94;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5171;

    // 0x1409eb726: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v5198;

    // 0x1409eb7c8: mov word ptr [r10 + rcx], bx
    *(uint16_t*)0x7fff001fed58 = 0xf008;

    // 0x1409eb81b: mov dword ptr [r10 + rcx], ebx
    *(uint32_t*)0x7fff001fed58 = 0xd7b3efb8;

    // 0x1409eb85e: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v5198;

    // 0x1409eb8a1: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v5198;

    // 0x1409eb93c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t453;
    *(uint8_t*)0x7fff001fee1e = t454;
    *(uint8_t*)0x7fff001fee1d = t455;
    *(uint8_t*)0x7fff001fee1c = t456;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v5833;

    // 0x1409eb9c5: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x64;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xe6;
    *(uint8_t*)0x7fff001fed4c = 0xd9;
    *(uint8_t*)0x7fff001fed4b = 0x4a;
    *(uint8_t*)0x7fff001fed4a = 0x1e;
    *(uint8_t*)0x7fff001fed49 = 0xc8;
    *(uint64_t*)0x7fff001fed48 = v6003;

    // 0x1409eba8e: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409eba97: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ebaa9: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x2;
    *(uint8_t*)0x7fff001fedde = 0x10;
    *(uint8_t*)0x7fff001feddd = 0x1b;
    *(uint8_t*)0x7fff001feddc = 0x73;
    *(uint8_t*)0x7fff001feddb = 0xc4;
    *(uint8_t*)0x7fff001fedda = 0x9d;
    *(uint8_t*)0x7fff001fedd9 = 0x53;
    *(uint64_t*)0x7fff001fedd8 = v6265;

    // 0x1409ebade: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x2;
    *(uint8_t*)0x7fff001fed56 = 0x10;
    *(uint8_t*)0x7fff001fed55 = 0x1b;
    *(uint8_t*)0x7fff001fed54 = 0x73;
    *(uint8_t*)0x7fff001fed53 = 0xc4;
    *(uint8_t*)0x7fff001fed52 = 0x9d;
    *(uint8_t*)0x7fff001fed51 = 0x53;
    *(uint64_t*)0x7fff001fed50 = v6333;

    // 0x1409ebc11: cmp r10, rax
    *(bytes<0>*)<sym> = t460;

    // 0x1409ebc41: and r8d, esi
    *(bytes<0>*)<sym> = t461;

    // 0x1409ebc44: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t462;
    *(uint8_t*)0x7fff001fee16 = t463;
    *(uint8_t*)0x7fff001fee15 = t464;
    *(uint8_t*)0x7fff001fee14 = t465;
    *(uint8_t*)0x7fff001fee13 = t466;
    *(uint8_t*)0x7fff001fee12 = t467;
    *(uint8_t*)0x7fff001fee11 = t468;
    *(uint64_t*)0x7fff001fee10 = v6743;

    // 0x1409ebc53: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xd9;
    *(uint8_t*)0x7fff001fede6 = 0x33;
    *(uint8_t*)0x7fff001fede5 = 0x26;
    *(uint8_t*)0x7fff001fede4 = 0x79;
    *(uint8_t*)0x7fff001fede3 = 0x9f;
    *(uint8_t*)0x7fff001fede2 = 0x5d;
    *(uint8_t*)0x7fff001fede1 = 0x6f;
    *(uint64_t*)0x7fff001fede0 = v6772;

    // 0x1409ebcb4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6892;

    // 0x1409ebd09: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x37;
    *(uint8_t*)0x7fff001fedee = 0xfa;
    *(uint8_t*)0x7fff001feded = 0x58;
    *(uint8_t*)0x7fff001fedec = 0x16;
    *(uint8_t*)0x7fff001fedeb = 0xe2;
    *(uint8_t*)0x7fff001fedea = 0xc9;
    *(uint8_t*)0x7fff001fede9 = 0x8a;
    *(uint64_t*)0x7fff001fede8 = v6999;

    // 0x1409ebd7f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v7134;

    // 0x1409ebdcf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t476;
    *(uint8_t*)0x7fff001fedfe = t477;
    *(uint8_t*)0x7fff001fedfd = t478;
    *(uint8_t*)0x7fff001fedfc = t479;
    *(uint8_t*)0x7fff001fedfb = t480;
    *(uint8_t*)0x7fff001fedfa = t481;
    *(uint8_t*)0x7fff001fedf9 = t482;
    *(uint64_t*)0x7fff001fedf8 = v7256;

    // 0x1409ebe1c: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6818;

    // 0x1409ebef0: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t483;
    *(uint8_t*)0x7fff001fee2e = t484;
    *(uint8_t*)0x7fff001fee2d = t485;
    *(uint8_t*)0x7fff001fee2c = t486;
    *(uint8_t*)0x7fff001fee2b = t487;
    *(uint8_t*)0x7fff001fee2a = t488;
    *(uint8_t*)0x7fff001fee29 = t489;
    *(uint64_t*)0x7fff001fee28 = v7621;

    // 0x1409ebf3a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t490;
    *(uint8_t*)0x7fff001fee06 = t491;
    *(uint8_t*)0x7fff001fee05 = t492;
    *(uint8_t*)0x7fff001fee04 = t493;
    *(uint8_t*)0x7fff001fee03 = t494;
    *(uint8_t*)0x7fff001fee02 = t495;
    *(uint8_t*)0x7fff001fee01 = t496;
    *(uint64_t*)0x7fff001fee00 = v7735;

    // 0x1409ebfd3: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v7910;

    // 0x1409ec011: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ec02e: mov qword ptr [rdx + rdi], r12
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v8019;

    // 0x1409ec04a: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ec058: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v8088;

    // 0x1409ec05b: mov qword ptr [r14 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v7584;

    // 0x1409ec05f: mov qword ptr [r14 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v7709;

    // 0x1409ec063: mov qword ptr [r14 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v7769;

    // 0x1409ec06c: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409ec0c9: mov qword ptr [r14 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t532;
    *(uint8_t*)0x7fff001feece = t533;
    *(uint8_t*)0x7fff001feecd = t534;
    *(uint8_t*)0x7fff001feecc = t535;
    *(uint8_t*)0x7fff001feecb = t536;
    *(uint8_t*)0x7fff001feeca = t537;
    *(uint8_t*)0x7fff001feec9 = t538;
    *(uint64_t*)0x7fff001feec8 = v8249;

    // 0x1409ec10a: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v8334;

    // 0x1409ec137: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t546;
    *(uint8_t*)0x7fff001fee0e = t547;
    *(uint8_t*)0x7fff001fee0d = t548;
    *(uint8_t*)0x7fff001fee0c = t549;
    *(uint8_t*)0x7fff001fee0b = t550;
    *(uint8_t*)0x7fff001fee0a = t551;
    *(uint8_t*)0x7fff001fee09 = t552;
    *(uint64_t*)0x7fff001fee08 = v8376;

    // 0x1409ec143: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t553;
    *(uint8_t*)0x7fff001fee2e = t554;
    *(uint8_t*)0x7fff001fee2d = t555;
    *(uint8_t*)0x7fff001fee2c = t556;
    *(uint8_t*)0x7fff001fee2b = t557;
    *(uint8_t*)0x7fff001fee2a = t558;
    *(uint8_t*)0x7fff001fee29 = t559;
    *(uint64_t*)0x7fff001fee28 = v8397;

    // 0x1409ec14a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t560;
    *(uint8_t*)0x7fff001fee1e = t561;
    *(uint8_t*)0x7fff001fee1d = t562;
    *(uint8_t*)0x7fff001fee1c = t563;
    *(uint8_t*)0x7fff001fee1b = t564;
    *(uint8_t*)0x7fff001fee1a = t565;
    *(uint8_t*)0x7fff001fee19 = t566;
    *(uint64_t*)0x7fff001fee18 = v8412;

    // 0x1409ec1e8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v8565;

    // 0x1409ec277: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v8714;

    // 0x1409ec2d6: mov qword ptr [rcx + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t581;
    *(uint8_t*)0x7fff001fef3e = t582;
    *(uint8_t*)0x7fff001fef3d = t583;
    *(uint8_t*)0x7fff001fef3c = t584;
    *(uint8_t*)0x7fff001fef3b = t585;
    *(uint8_t*)0x7fff001fef3a = t586;
    *(uint8_t*)0x7fff001fef39 = t587;
    *(uint64_t*)0x7fff001fef38 = v8787;

    // 0x1409ec2e4: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t588;
    *(uint8_t*)0x7fff001fef46 = t589;
    *(uint8_t*)0x7fff001fef45 = t590;
    *(uint8_t*)0x7fff001fef44 = t591;
    *(uint8_t*)0x7fff001fef43 = t592;
    *(uint8_t*)0x7fff001fef42 = t593;
    *(uint8_t*)0x7fff001fef41 = t594;
    *(uint64_t*)0x7fff001fef40 = v8806;

    // 0x1409ec2f2: mov qword ptr [rcx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8819;

    // 0x1409ec31f: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t595;
    *(uint8_t*)0x7fff001fefb6 = t596;
    *(uint8_t*)0x7fff001fefb5 = t597;
    *(uint8_t*)0x7fff001fefb4 = t598;
    *(uint8_t*)0x7fff001fefb3 = t599;
    *(uint8_t*)0x7fff001fefb2 = t600;
    *(uint8_t*)0x7fff001fefb1 = t601;
    *(uint64_t*)0x7fff001fefb0 = v8882;

    // 0x1409ec35f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t602;
    *(uint8_t*)0x7fff001fefde = t603;
    *(uint8_t*)0x7fff001fefdd = t604;
    *(uint8_t*)0x7fff001fefdc = t605;
    *(uint8_t*)0x7fff001fefdb = t606;
    *(uint8_t*)0x7fff001fefda = t607;
    *(uint8_t*)0x7fff001fefd9 = t608;
    *(uint64_t*)0x7fff001fefd8 = v8961;

    // 0x14044afc9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14044afce;

    // 0x14044afd6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14044afda;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t609;
    *(uint8_t*)0x2101b73c49d537c = t609;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t610;
    *(uint8_t*)0x2101b73c49d537c = t610;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t611;
    *(uint8_t*)0x2101b73c49d537c = t611;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t612;
    *(uint8_t*)0x2101b73c49d537c = t612;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t613;
    *(uint8_t*)0x2101b73c49d537c = t613;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t614;
    *(uint8_t*)0x2101b73c49d537c = t614;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t615;
    *(uint8_t*)0x2101b73c49d537c = t615;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t616;
    *(uint8_t*)0x2101b73c49d537c = t616;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t617;
    *(uint8_t*)0x2101b73c49d537c = t617;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t618;
    *(uint8_t*)0x2101b73c49d537c = t618;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t619;
    *(uint8_t*)0x2101b73c49d537c = t619;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t620;
    *(uint8_t*)0x2101b73c49d537c = t620;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t621;
    *(uint8_t*)0x2101b73c49d537c = t621;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t622;
    *(uint8_t*)0x2101b73c49d537c = t622;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t623;
    *(uint8_t*)0x2101b73c49d537c = t623;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t624;
    *(uint8_t*)0x2101b73c49d537c = t624;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t625;
    *(uint8_t*)0x2101b73c49d537c = t625;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t626;
    *(uint8_t*)0x2101b73c49d537c = t626;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t627;
    *(uint8_t*)0x2101b73c49d537c = t627;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t628;
    *(uint8_t*)0x2101b73c49d537c = t628;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t629;
    *(uint8_t*)0x2101b73c49d537c = t629;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t630;
    *(uint8_t*)0x2101b73c49d537c = t630;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t631;
    *(uint8_t*)0x2101b73c49d537c = t631;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t632;
    *(uint8_t*)0x2101b73c49d537c = t632;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t633;
    *(uint8_t*)0x2101b73c49d537c = t633;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t634;
    *(uint8_t*)0x2101b73c49d537c = t634;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t635;
    *(uint8_t*)0x2101b73c49d537c = t635;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t636;
    *(uint8_t*)0x2101b73c49d537c = t636;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t637;
    *(uint8_t*)0x2101b73c49d537c = t637;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t638;
    *(uint8_t*)0x2101b73c49d537c = t638;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t639;
    *(uint8_t*)0x2101b73c49d537c = t639;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t640;
    *(uint8_t*)0x2101b73c49d537c = t640;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t641;
    *(uint8_t*)0x2101b73c49d537c = t641;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t642;
    *(uint8_t*)0x2101b73c49d537c = t642;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t643;
    *(uint8_t*)0x2101b73c49d537c = t643;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t644;
    *(uint8_t*)0x2101b73c49d537c = t644;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t645;
    *(uint8_t*)0x2101b73c49d537c = t645;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t646;
    *(uint8_t*)0x2101b73c49d537c = t646;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t647;
    *(uint8_t*)0x2101b73c49d537c = t647;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t648;
    *(uint8_t*)0x2101b73c49d537c = t648;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t649;
    *(uint8_t*)0x2101b73c49d537c = t649;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t650;
    *(uint8_t*)0x2101b73c49d537c = t650;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t651;
    *(uint8_t*)0x2101b73c49d537c = t651;
```
