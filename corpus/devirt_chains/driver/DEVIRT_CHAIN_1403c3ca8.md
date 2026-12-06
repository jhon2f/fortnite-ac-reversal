# Devirtualized pseudocode — chain driver_1403c3ca8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c3ca8` |
| seed | `0x58f1df28c25b9f80` |
| insns_emulated | `3393` |
| expected_insns | `898` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd95` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 6101 |
| stmts after lifting | 2156 |
| constant-only writes before fold | 1127 |
| constant-only writes after fold  | 1127 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 572 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd97
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2893)
    t2 = (v2895 + v2875)
    t3 = (v2911 + v2903)
    t4 = (v2921 + v2893)
    t5 = (v2976 - v2921)
    t6 = (v2992 + v2984)
    t7 = (v2957 + v3002)
    t8 = (v3066 - v2921)
    t9 = (v3074 - v3002)
   t10 = (v3090 + v3082)
   t11 = (v3650 ^ v3648)
   t12 = (v3654 * v3648)
   t13 = (v3665 >> 0x3c)
   t14 = (v3693 >> 0x8)
   t15 = zext<?>(v3704)
   t16 = (v3697 >> (zext<64>(extract<7:0>(v3667)) & 0x3f))
   t17 = (v3735 ^ v3733)
   t18 = (v3737 * v3733)
   t19 = (v3748 >> 0x3c)
   t20 = (v3757 >> 0x8)
   t21 = zext<?>(v3768)
   t22 = (v3761 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t23 = (v3707 ^ v3661)
   t24 = (v3778 * v3648)
   t25 = (v3771 ^ v3744)
   t26 = (v3789 * v3733)
   t27 = (v3796 ^ v3785)
   t28 = (v3807 ^ v3800)
   t29 = concat(0x0, ((v3821 == 0) ? 0x1 : 0x0))
   t30 = (v3860 ^ v3847)
   t31 = (v3862 * v3847)
   t32 = (v3873 >> 0x3c)
   t33 = (v3882 >> 0x8)
   t34 = zext<?>(v3897)
   t35 = (v3890 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
   t36 = (v3900 ^ v3869)
   t37 = (v3907 * v3847)
   t38 = (v3914 ^ v3785)
   t39 = (v3936 ^ v3929)
   t40 = concat(0x0, ((v3950 == 0) ? 0x1 : 0x0))
   t41 = (v3978 ^ v3976)
   t42 = (v3980 * v3976)
   t43 = (v3991 >> 0x3c)
   t44 = (v4000 >> 0x8)
   t45 = zext<?>(v4011)
   t46 = (v4004 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t47 = (v4014 ^ v3987)
   t48 = (v4021 * v3976)
   t49 = (v4028 ^ v3785)
   t50 = concat(0x0, ((v4061 == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v4061 == 0) ? 0x1 : 0x0))
   t52 = (v4093 ^ v4091)
   t53 = (v4097 * v4091)
   t54 = (v4108 >> 0x3c)
   t55 = (v4134 >> 0x20)
   t56 = zext<?>(v4145)
   t57 = (v4138 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t58 = (v4148 ^ v4104)
   t59 = (v4155 * v4091)
   t60 = (v4168 ^ v4166)
   t61 = (v4170 * v4166)
   t62 = (v4181 >> 0x3c)
   t63 = (v4190 >> 0x20)
   t64 = zext<?>(v4201)
   t65 = (v4194 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t66 = (v4204 ^ v4177)
   t67 = (v4211 * v4166)
   t68 = (v4162 ^ v4218)
   t69 = (v4229 ^ v4222)
   t70 = (v4240 ^ v4238)
   t71 = (v4255 * v4238)
   t72 = (v4266 >> 0x3c)
   t73 = (v4275 >> 0x20)
   t74 = zext<?>(v4292)
   t75 = (v4285 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t76 = (v4295 ^ v4262)
   t77 = (v4302 * v4238)
   t78 = (v4309 ^ v4218)
   t79 = (v4320 ^ v4313)
   t80 = (v4322 | v4231)
   t81 = concat(extract<63:8>(v4313), ((v4347 == 1) ? 0x1 : 0x0))
   t82 = (v4353 ^ v4351)
   t83 = (v4355 * v4351)
   t84 = (v4366 >> 0x3c)
   t85 = (v4375 >> 0x20)
   t86 = zext<?>(v4386)
   t87 = (v4379 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t88 = concat(extract<63:8>(v4313), (((v4347 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v4389 ^ v4362)
   t90 = (v4403 * v4351)
   t91 = (v4410 ^ v4218)
   t92 = concat(0x0, ((v4436 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4502)
   t94 = zext<?>(v4505)
   t95 = (v4506 | v4823)
   t96 = (v4894 | v3834)
   t97 = (v4896 | v3963)
   t98 = (v4910 | v4876)
   t99 = (v4924 * v4917)
  t100 = (v4930 + v4926)
  t101 = (v4942 * v4917)
  t102 = (v4948 + v4944)
  t103 = (v4960 * v4917)
  t104 = (v5027 + v4962)
  t105 = (v4940 * v2050)
  t106 = (v4958 * v2051)
  t107 = (v5572 | v3816)
  t108 = concat(extract<63:8>(v5574), ((v5579 == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (0x1 & ((v5579 == 1) ? 0x1 : 0x0)))
  t110 = zext<?>(v5591)
  t111 = zext<?>(v5596)
  t112 = (v5617 ^ v5615)
  t113 = (v5619 * v5615)
  t114 = (v5630 >> 0x3c)
  t115 = concat(extract<63:8>(v5626), 0x8)
  t116 = (v5639 >> 0x8)
  t117 = zext<?>(v5652)
  t118 = (v5645 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
  t119 = (v5655 ^ v5641)
  t120 = (v5662 * v5615)
  t121 = (v5669 ^ v3785)
  t122 = (v5688 - v5680)
  t123 = (v5698 + v5690)
  t124 = (v5700 * v5597)
  t125 = (v5716 ^ v5714)
  t126 = (v5718 * v5714)
  t127 = (v5729 >> 0x3c)
  t128 = concat(extract<63:8>(v5708), 0x20)
  t129 = (v5738 >> 0x20)
  t130 = zext<?>(v5749)
  t131 = (v5742 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
  t132 = (v5712 + v5680)
  t133 = (v5752 ^ v5725)
  t134 = (v5769 * v5714)
  t135 = (v5776 ^ v4218)
  t136 = (v5673 - v5860)
  t137 = (v5876 + v5868)
  t138 = (v5931 * v5925)
  t139 = (v5937 * v5927)
  t140 = (v5933 + v5939)
  t141 = (v5943 * v5951)
  t142 = (v5819 | v5951)
  t143 = (v5886 * v5951)
  t144 = (v6016 * v5951)
  t145 = (v6057 - v5767)
  t146 = (v6073 - v6059)
  t147 = (v6075 - v6069)
  t148 = (v6175 + v6085)
  t149 = (v6177 * v4506)
  t150 = (v6069 + v6205)
  t151 = (v6209 + v6083)
  t152 = (v6219 - v6083)
  t153 = (v6221 - v6069)
  t154 = (v6229 - v6205)
  t155 = (v6245 - v6211)
  t156 = (v6267 + v6259)
  t157 = (v6211 + v5422)
  t158 = (v6293 + v6285)
  t159 = (v6328 * v5927)
  t160 = (v6330 + v6334)
  t161 = (v5939 - v6334)
  t162 = (v6352 - v5991)
  t163 = (v6368 + v6360)
  t164 = (v6006 - v6024)
  t165 = (v6388 + v6380)
  t166 = (v6380 - v6398)
  t167 = (v6421 + v6413)
  t168 = (v6423 * v4506)
  t169 = (v6413 - v6431)
  t170 = (v6454 + v6446)
  t171 = (v6489 + v6481)
  t172 = (v6508 | v6506)
  t173 = (v6499 | v4876)
  t174 = (v6581 * v6574)
  t175 = (v6587 + v6583)
  t176 = (v6599 | v3834)
  t177 = (v6606 | v3963)
  t178 = (v6589 * v6620)
  t179 = (v6628 * v6630)
  t180 = (v6613 | v6506)
  t181 = (v6636 * v6630)
  t182 = (v6630 * v6658)
  t183 = (v6660 + v6620)
  t184 = (v6344 + v6620)
  t185 = (v6336 + v5953)
  t186 = (v6683 - v5953)
  t187 = (v6344 + v6701)
  t188 = (v6703 - v5953)
  t189 = (v6693 * v6506)
  t190 = (v6685 + v6719)
  t191 = (v6711 - v6719)
  t192 = (v6790 * v6574)
  t193 = (v6796 + v6792)
  t194 = (v6798 * v6701)
  t195 = (v6821 * v6517)
  t196 = (v6827 + v6823)
  t197 = (v6829 * v2792)
  t198 = (v6865 * v6506)
  t199 = -(v6873)
  t200 = (v6944 * v6951)
  t201 = (v6953 + v6632)
  t202 = (v6951 * v6965)
  t203 = (v6967 + v6664)
  t204 = (v7004 + v5991)
  t205 = (v7020 + v7012)
  t206 = (v7120 + v6024)
  t207 = (v7128 + v6398)
  t208 = (v7136 + v6431)
  t209 = (v7168 + v7160)
  t210 = (v7170 + v6753)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v3006)
  t296 = extract<55:48>(v3006)
  t297 = extract<47:40>(v3006)
  t298 = extract<39:32>(v3006)
  t299 = extract<31:24>(v3006)
  t300 = extract<23:16>(v3006)
  t301 = extract<15:8>(v3006)
  t302 = extract<31:0>(v3667)
  t303 = extract<31:0>(v3750)
  t304 = extract<63:56>(v3816)
  t305 = extract<55:48>(v3816)
  t306 = extract<47:40>(v3816)
  t307 = extract<39:32>(v3816)
  t308 = extract<31:24>(v3816)
  t309 = extract<23:16>(v3816)
  t310 = extract<15:8>(v3816)
  t311 = extract<63:56>(v3652)
  t312 = extract<55:48>(v3652)
  t313 = extract<47:40>(v3652)
  t314 = extract<39:32>(v3652)
  t315 = extract<31:24>(v3652)
  t316 = extract<23:16>(v3652)
  t317 = extract<15:8>(v3652)
  t318 = extract<31:0>(v3875)
  t319 = extract<63:56>(v3785)
  t320 = extract<55:48>(v3785)
  t321 = extract<47:40>(v3785)
  t322 = extract<39:32>(v3785)
  t323 = extract<31:24>(v3785)
  t324 = extract<23:16>(v3785)
  t325 = extract<15:8>(v3785)
  t326 = extract<63:56>(v3945)
  t327 = extract<55:48>(v3945)
  t328 = extract<47:40>(v3945)
  t329 = extract<39:32>(v3945)
  t330 = extract<31:24>(v3945)
  t331 = extract<23:16>(v3945)
  t332 = extract<15:8>(v3945)
  t333 = extract<31:0>(v3993)
  t334 = (v4032 - v4039)
  t335 = extract<31:0>(v4110)
  t336 = extract<31:0>(v4183)
  t337 = extract<63:56>(v4095)
  t338 = extract<55:48>(v4095)
  t339 = extract<47:40>(v4095)
  t340 = extract<39:32>(v4095)
  t341 = extract<31:24>(v4095)
  t342 = extract<23:16>(v4095)
  t343 = extract<15:8>(v4095)
  t344 = extract<31:0>(v4268)
  t345 = extract<31:0>(v4368)
  t346 = (v4414 - v4421)
  t347 = (((v4347 == 1) ? 0x1 : 0x0) & 0x1)
  t348 = zext<?>(v4501)
  t349 = (extract<31:0>(v4438) & v4502)
  t350 = extract<63:56>(v4506)
  t351 = extract<55:48>(v4506)
  t352 = extract<47:40>(v4506)
  t353 = extract<39:32>(v4506)
  t354 = extract<31:24>(v4505)
  t355 = extract<23:16>(v4505)
  t356 = extract<15:8>(v4505)
  t357 = extract<63:56>(v4836)
  t358 = extract<55:48>(v4836)
  t359 = extract<47:40>(v4836)
  t360 = extract<39:32>(v4836)
  t361 = extract<31:24>(v4836)
  t362 = extract<23:16>(v4836)
  t363 = extract<15:8>(v4836)
  t364 = extract<63:56>(v4876)
  t365 = extract<55:48>(v4876)
  t366 = extract<47:40>(v4876)
  t367 = extract<39:32>(v4876)
  t368 = extract<31:24>(v4876)
  t369 = extract<23:16>(v4876)
  t370 = extract<15:8>(v4876)
  t371 = extract<63:56>(v5162)
  t372 = extract<55:48>(v5162)
  t373 = extract<47:40>(v5162)
  t374 = extract<39:32>(v5162)
  t375 = extract<31:24>(v5162)
  t376 = extract<23:16>(v5162)
  t377 = extract<15:8>(v5162)
  t378 = extract<63:56>(v5177)
  t379 = extract<55:48>(v5177)
  t380 = extract<47:40>(v5177)
  t381 = extract<39:32>(v5177)
  t382 = extract<31:24>(v5177)
  t383 = extract<23:16>(v5177)
  t384 = extract<15:8>(v5177)
  t385 = extract<63:56>(v5435)
  t386 = extract<55:48>(v5435)
  t387 = extract<47:40>(v5435)
  t388 = extract<39:32>(v5435)
  t389 = extract<31:24>(v5435)
  t390 = extract<23:16>(v5435)
  t391 = extract<15:8>(v5435)
  t392 = extract<63:56>(v5448)
  t393 = extract<55:48>(v5448)
  t394 = extract<47:40>(v5448)
  t395 = extract<39:32>(v5448)
  t396 = extract<31:24>(v5448)
  t397 = extract<23:16>(v5448)
  t398 = extract<15:8>(v5448)
  t399 = extract<63:56>(v5461)
  t400 = extract<55:48>(v5461)
  t401 = extract<47:40>(v5461)
  t402 = extract<39:32>(v5461)
  t403 = extract<31:24>(v5461)
  t404 = extract<23:16>(v5461)
  t405 = extract<15:8>(v5461)
  t406 = (0x1 & ((v5579 == 1) ? 0x1 : 0x0))
  t407 = zext<?>(v5590)
  t408 = (extract<31:0>(v5594) & v5591)
  t409 = extract<63:56>(v5597)
  t410 = extract<55:48>(v5597)
  t411 = extract<47:40>(v5597)
  t412 = extract<39:32>(v5597)
  t413 = extract<31:24>(v5596)
  t414 = extract<23:16>(v5596)
  t415 = extract<15:8>(v5596)
  t416 = extract<31:0>(v5632)
  t417 = extract<31:0>(v5731)
  t418 = extract<63:56>(v5973)
  t419 = extract<55:48>(v5973)
  t420 = extract<47:40>(v5973)
  t421 = extract<39:32>(v5973)
  t422 = extract<31:24>(v5973)
  t423 = extract<23:16>(v5973)
  t424 = extract<15:8>(v5973)
  t425 = extract<63:56>(v5991)
  t426 = extract<55:48>(v5991)
  t427 = extract<47:40>(v5991)
  t428 = extract<39:32>(v5991)
  t429 = extract<31:24>(v5991)
  t430 = extract<23:16>(v5991)
  t431 = extract<15:8>(v5991)
  t432 = extract<63:56>(v6024)
  t433 = extract<55:48>(v6024)
  t434 = extract<47:40>(v6024)
  t435 = extract<39:32>(v6024)
  t436 = extract<31:24>(v6024)
  t437 = extract<23:16>(v6024)
  t438 = extract<15:8>(v6024)
  t439 = extract<63:56>(v6085)
  t440 = extract<55:48>(v6085)
  t441 = extract<47:40>(v6085)
  t442 = extract<39:32>(v6085)
  t443 = extract<31:24>(v6085)
  t444 = extract<23:16>(v6085)
  t445 = extract<15:8>(v6085)
  t446 = extract<63:56>(v6309)
  t447 = extract<55:48>(v6309)
  t448 = extract<47:40>(v6309)
  t449 = extract<39:32>(v6309)
  t450 = extract<31:24>(v6309)
  t451 = extract<23:16>(v6309)
  t452 = extract<15:8>(v6309)
  t453 = extract<63:56>(v6398)
  t454 = extract<55:48>(v6398)
  t455 = extract<47:40>(v6398)
  t456 = extract<39:32>(v6398)
  t457 = extract<31:24>(v6398)
  t458 = extract<23:16>(v6398)
  t459 = extract<15:8>(v6398)
  t460 = extract<63:56>(v6431)
  t461 = extract<55:48>(v6431)
  t462 = extract<47:40>(v6431)
  t463 = extract<39:32>(v6431)
  t464 = extract<31:24>(v6431)
  t465 = extract<23:16>(v6431)
  t466 = extract<15:8>(v6431)
  t467 = extract<63:56>(v6517)
  t468 = extract<55:48>(v6517)
  t469 = extract<47:40>(v6517)
  t470 = extract<39:32>(v6517)
  t471 = extract<31:24>(v6517)
  t472 = extract<23:16>(v6517)
  t473 = extract<15:8>(v6517)
  t474 = extract<63:56>(v6643)
  t475 = extract<55:48>(v6643)
  t476 = extract<47:40>(v6643)
  t477 = extract<39:32>(v6643)
  t478 = extract<31:24>(v6643)
  t479 = extract<23:16>(v6643)
  t480 = extract<15:8>(v6643)
  t481 = extract<63:56>(v6664)
  t482 = extract<55:48>(v6664)
  t483 = extract<47:40>(v6664)
  t484 = extract<39:32>(v6664)
  t485 = extract<31:24>(v6664)
  t486 = extract<23:16>(v6664)
  t487 = extract<15:8>(v6664)
  t488 = extract<63:56>(v6753)
  t489 = extract<55:48>(v6753)
  t490 = extract<47:40>(v6753)
  t491 = extract<39:32>(v6753)
  t492 = extract<31:24>(v6753)
  t493 = extract<23:16>(v6753)
  t494 = extract<15:8>(v6753)
  t495 = extract<63:56>(v6743)
  t496 = extract<55:48>(v6743)
  t497 = extract<47:40>(v6743)
  t498 = extract<39:32>(v6743)
  t499 = extract<31:24>(v6743)
  t500 = extract<23:16>(v6743)
  t501 = extract<15:8>(v6743)
  t502 = extract<63:56>(v6777)
  t503 = extract<55:48>(v6777)
  t504 = extract<47:40>(v6777)
  t505 = extract<39:32>(v6777)
  t506 = extract<31:24>(v6777)
  t507 = extract<23:16>(v6777)
  t508 = extract<15:8>(v6777)
  t509 = extract<63:56>(v6806)
  t510 = extract<55:48>(v6806)
  t511 = extract<47:40>(v6806)
  t512 = extract<39:32>(v6806)
  t513 = extract<31:24>(v6806)
  t514 = extract<23:16>(v6806)
  t515 = extract<15:8>(v6806)
  t516 = extract<63:56>(v6837)
  t517 = extract<55:48>(v6837)
  t518 = extract<47:40>(v6837)
  t519 = extract<39:32>(v6837)
  t520 = extract<31:24>(v6837)
  t521 = extract<23:16>(v6837)
  t522 = extract<15:8>(v6837)
  t523 = extract<63:56>(v6852)
  t524 = extract<55:48>(v6852)
  t525 = extract<47:40>(v6852)
  t526 = extract<39:32>(v6852)
  t527 = extract<31:24>(v6852)
  t528 = extract<23:16>(v6852)
  t529 = extract<15:8>(v6852)
  t530 = extract<63:56>(v6899)
  t531 = extract<55:48>(v6899)
  t532 = extract<47:40>(v6899)
  t533 = extract<39:32>(v6899)
  t534 = extract<31:24>(v6899)
  t535 = extract<23:16>(v6899)
  t536 = extract<15:8>(v6899)
  t537 = extract<63:56>(v6622)
  t538 = extract<55:48>(v6622)
  t539 = extract<47:40>(v6622)
  t540 = extract<39:32>(v6622)
  t541 = extract<31:24>(v6622)
  t542 = extract<23:16>(v6622)
  t543 = extract<15:8>(v6622)
  t544 = extract<63:56>(v6983)
  t545 = extract<55:48>(v6983)
  t546 = extract<47:40>(v6983)
  t547 = extract<39:32>(v6983)
  t548 = extract<31:24>(v6983)
  t549 = extract<23:16>(v6983)
  t550 = extract<15:8>(v6983)
  t551 = extract<63:56>(v7030)
  t552 = extract<55:48>(v7030)
  t553 = extract<47:40>(v7030)
  t554 = extract<39:32>(v7030)
  t555 = extract<31:24>(v7030)
  t556 = extract<23:16>(v7030)
  t557 = extract<15:8>(v7030)
  t558 = extract<7:0>(v7244)
  t559 = (0x2 * extract<7:0>(v7244))
  t560 = (0x3 * extract<7:0>(v7244))
  t561 = (0x4 * extract<7:0>(v7244))
  t562 = (0x5 * extract<7:0>(v7244))
  t563 = (0x6 * extract<7:0>(v7244))
  t564 = (0x7 * extract<7:0>(v7244))
  t565 = (0x8 * extract<7:0>(v7244))
  t566 = (0x9 * extract<7:0>(v7244))
  t567 = (0xa * extract<7:0>(v7244))
  t568 = (0xb * extract<7:0>(v7244))
  t569 = (0xc * extract<7:0>(v7244))
  t570 = (0xd * extract<7:0>(v7244))
  t571 = (0xe * extract<7:0>(v7244))
  t572 = (0xf * extract<7:0>(v7244))
  t573 = (0x10 * extract<7:0>(v7244))
  t574 = (0x11 * extract<7:0>(v7244))
  t575 = (0x12 * extract<7:0>(v7244))
  t576 = (0x13 * extract<7:0>(v7244))
  t577 = (0x14 * extract<7:0>(v7244))
  t578 = (0x15 * extract<7:0>(v7244))
  t579 = (0x16 * extract<7:0>(v7244))
  t580 = (0x17 * extract<7:0>(v7244))
  t581 = (0x18 * extract<7:0>(v7244))
  t582 = (0x19 * extract<7:0>(v7244))
  t583 = (0x1a * extract<7:0>(v7244))
  t584 = (0x1b * extract<7:0>(v7244))
  t585 = (0x1c * extract<7:0>(v7244))
  t586 = (0x1d * extract<7:0>(v7244))
  t587 = (0x1e * extract<7:0>(v7244))
  t588 = (0x1f * extract<7:0>(v7244))
  t589 = (0x20 * extract<7:0>(v7244))
  t590 = (0x21 * extract<7:0>(v7244))
  t591 = (0x22 * extract<7:0>(v7244))
  t592 = (0x23 * extract<7:0>(v7244))
  t593 = (0x24 * extract<7:0>(v7244))
  t594 = (0x25 * extract<7:0>(v7244))
  t595 = (0x26 * extract<7:0>(v7244))
  t596 = (0x27 * extract<7:0>(v7244))
  t597 = (0x28 * extract<7:0>(v7244))
  t598 = (0x29 * extract<7:0>(v7244))
  t599 = (0x2a * extract<7:0>(v7244))
  t600 = (0x2b * extract<7:0>(v7244))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ec989: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419e339c: mov rbp, rsp
    rbp = v2770;

    // 0x1419e33a6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1419e33b5: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1419e33bd: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1419e33c5: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1419e33f5: mov rdi, rdx
    rdi = v2858;

    // 0x1419e3414: sub rcx, rdx
    rcx = t1;

    // 0x1419e3417: add rcx, rax
    rcx = t2;

    // 0x1419e3424: add rax, rcx
    rax = t3;

    // 0x1419e3427: imul rax, rdi
    rax = v2913;

    // 0x1419e343e: mov r9, rdi
    r9 = v2942;

    // 0x1419e3445: lea rdi, [rax + rdx]
    rdi = t4;

    // 0x1419e345c: sub rcx, rax
    rcx = t5;

    // 0x1419e3469: add rdx, rcx
    rdx = t6;

    // 0x1419e346c: imul rdx, r9
    rdx = v2994;

    // 0x1419e3470: add rdi, rdx
    rdi = t7;

    // 0x1419e348a: mov r11, rdi
    r11 = v3042;

    // 0x1419e34a1: sub rcx, rax
    rcx = t8;

    // 0x1419e34a4: sub rcx, rdx
    rcx = t9;

    // 0x1419e34b1: add rax, rcx
    rax = t10;

    // 0x1419e34b4: mov rdx, rax
    rdx = v3092;

    // 0x1419e34bc: mov rdi, r10
    rdi = v2805;

    // 0x1419e34bf: mov r15, r10
    r15 = v2805;

    // 0x1419e34d7: mov rax, rcx
    rax = v3140;

    // 0x1419e34e5: mov r14, rsi
    r14 = v3153;

    // 0x1419e34fe: add r14, r8
    r14 = v3177;

    // 0x1419e3501: mov rbx, r14
    rbx = v3192;

    // 0x1419e3504: add r14, rax
    r14 = v3146;

    // 0x1419e3511: add r8, r8
    r8 = v3212;

    // 0x1419e3519: add rax, r14
    rax = v3227;

    // 0x1419e351c: mov r9, rax
    r9 = v3229;

    // 0x1419e351f: sub rax, r8
    rax = v3229;

    // 0x1419e3532: mov r12, r14
    r12 = v3202;

    // 0x1419e355a: mov r11, r8
    r11 = v3256;

    // 0x1419e35d3: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1419e35da: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1419e3608: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2809;

    // 0x1419e360f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x1419e3613: sub rcx, rdx
    rcx = v3525;

    // 0x1419e3619: mov rbx, r11
    rbx = v3553;

    // 0x1419e361c: sub rbx, rdx
    rbx = v3600;

    // 0x1419e361f: imul rbx, qword ptr [rbp - 0x20]
    rbx = v3602;

    // 0x1419e3634: add rbx, rdx
    rbx = v3610;

    // 0x1419e363c: mov r11, rax
    r11 = v3640;

    // 0x1419e363f: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1419e364e: mov r9, rax
    r9 = v3646;

    // 0x1419e3651: mov rdx, rax
    rdx = v3646;

    // 0x1419e3654: xor r9, r8
    r9 = t11;

    // 0x1419e3657: imul r9, r8
    r9 = t12;

    // 0x1419e365b: mov rax, r9
    rax = v3661;

    // 0x1419e365e: shr rax, 0x3c
    rax = t13;

    // 0x1419e3665: mov r15, rsi
    r15 = v3573;

    // 0x1419e3670: mov r14, r9
    r14 = v3661;

    // 0x1419e3676: shr r14, cl
    r14 = t14;

    // 0x1419e3679: mov ecx, eax
    rcx = t15;

    // 0x1419e367b: shr r14, cl
    r14 = t16;

    // 0x1419e367e: add r11, rbx
    r11 = v3632;

    // 0x1419e368f: mov rdi, rdx
    rdi = v3652;

    // 0x1419e3692: xor rdi, rsi
    rdi = t17;

    // 0x1419e3695: imul rdi, rsi
    rdi = t18;

    // 0x1419e3699: mov rax, rdi
    rax = v3744;

    // 0x1419e369c: shr rax, 0x3c
    rax = t19;

    // 0x1419e36a0: mov r11, rdi
    r11 = v3744;

    // 0x1419e36a6: shr r11, cl
    r11 = t20;

    // 0x1419e36a9: mov ecx, eax
    rcx = t21;

    // 0x1419e36ab: shr r11, cl
    r11 = t22;

    // 0x1419e36ae: xor r14, r9
    r14 = t23;

    // 0x1419e36b1: imul r14, r8
    r14 = t24;

    // 0x1419e36b5: xor r11, rdi
    r11 = t25;

    // 0x1419e36b8: imul r11, rsi
    r11 = t26;

    // 0x1419e36bc: xor r11, r14
    r11 = t27;

    // 0x1419e36cb: xor rcx, r11
    rcx = t28;

    // 0x1419e36d2: setne al
    rax = t29;

    // 0x1419e36ed: mov rdi, rdx
    rdi = v3652;

    // 0x1419e36f0: xor rdi, rsi
    rdi = t30;

    // 0x1419e36f3: imul rdi, rsi
    rdi = t31;

    // 0x1419e36f7: mov rax, rdi
    rax = v3869;

    // 0x1419e36fa: shr rax, 0x3c
    rax = t32;

    // 0x1419e36fe: mov r8, rdi
    r8 = v3869;

    // 0x1419e3708: shr r8, cl
    r8 = t33;

    // 0x1419e370b: mov ecx, eax
    rcx = t34;

    // 0x1419e370d: shr r8, cl
    r8 = t35;

    // 0x1419e3710: xor r8, rdi
    r8 = t36;

    // 0x1419e3713: imul r8, rsi
    r8 = t37;

    // 0x1419e371e: xor r8, r14
    r8 = t38;

    // 0x1419e372d: xor rcx, r8
    rcx = t39;

    // 0x1419e3737: setne al
    rax = t40;

    // 0x1419e374b: mov rdi, rdx
    rdi = v3652;

    // 0x1419e374e: xor rdi, rsi
    rdi = t41;

    // 0x1419e3751: imul rdi, rsi
    rdi = t42;

    // 0x1419e3755: mov rax, rdi
    rax = v3987;

    // 0x1419e3758: shr rax, 0x3c
    rax = t43;

    // 0x1419e375c: mov r8, rdi
    r8 = v3987;

    // 0x1419e3762: shr r8, cl
    r8 = t44;

    // 0x1419e3765: mov ecx, eax
    rcx = t45;

    // 0x1419e3767: shr r8, cl
    r8 = t46;

    // 0x1419e376a: xor r8, rdi
    r8 = t47;

    // 0x1419e376d: imul r8, rsi
    r8 = t48;

    // 0x1419e3771: xor r8, r14
    r8 = t49;

    // 0x1419e3785: sete dl
    rdx = t50;

    // 0x1419e378c: setne cl
    rcx = t51;

    // 0x1419e3796: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1419e37a8: mov rdi, rax
    rdi = v4089;

    // 0x1419e37ab: mov r9, rax
    r9 = v4089;

    // 0x1419e37ae: xor rdi, rsi
    rdi = t52;

    // 0x1419e37b1: imul rdi, rsi
    rdi = t53;

    // 0x1419e37b5: mov rax, rdi
    rax = v4104;

    // 0x1419e37b8: shr rax, 0x3c
    rax = t54;

    // 0x1419e37c5: mov r8, rdi
    r8 = v4104;

    // 0x1419e37ca: shr r8, cl
    r8 = t55;

    // 0x1419e37cd: mov ecx, eax
    rcx = t56;

    // 0x1419e37cf: shr r8, cl
    r8 = t57;

    // 0x1419e37d2: xor r8, rdi
    r8 = t58;

    // 0x1419e37d5: imul r8, rsi
    r8 = t59;

    // 0x1419e37e3: mov rdi, r9
    rdi = v4095;

    // 0x1419e37e6: xor rdi, rsi
    rdi = t60;

    // 0x1419e37e9: imul rdi, rsi
    rdi = t61;

    // 0x1419e37ed: mov rax, rdi
    rax = v4177;

    // 0x1419e37f0: shr rax, 0x3c
    rax = t62;

    // 0x1419e37f4: mov r13, rdi
    r13 = v4177;

    // 0x1419e37f9: shr r13, cl
    r13 = t63;

    // 0x1419e37fc: mov ecx, eax
    rcx = t64;

    // 0x1419e37fe: shr r13, cl
    r13 = t65;

    // 0x1419e3801: xor r13, rdi
    r13 = t66;

    // 0x1419e3804: imul r13, rsi
    r13 = t67;

    // 0x1419e3808: xor r8, r13
    r8 = t68;

    // 0x1419e3815: xor r14, r8
    r14 = t69;

    // 0x1419e3822: mov rdi, r9
    rdi = v4095;

    // 0x1419e3825: mov r11, r9
    r11 = v4095;

    // 0x1419e382f: xor rdi, rsi
    rdi = t70;

    // 0x1419e3832: imul rdi, rsi
    rdi = t71;

    // 0x1419e3836: mov rax, rdi
    rax = v4262;

    // 0x1419e3839: shr rax, 0x3c
    rax = t72;

    // 0x1419e383d: mov r8, rdi
    r8 = v4262;

    // 0x1419e3848: shr r8, cl
    r8 = t73;

    // 0x1419e384b: mov ecx, eax
    rcx = t74;

    // 0x1419e384d: shr r8, cl
    r8 = t75;

    // 0x1419e3850: xor r8, rdi
    r8 = t76;

    // 0x1419e3853: imul r8, rsi
    r8 = t77;

    // 0x1419e3857: xor r8, r13
    r8 = t78;

    // 0x1419e3864: xor rax, r8
    rax = t79;

    // 0x1419e3867: mov rdx, r15
    rdx = v3676;

    // 0x1419e386c: mov r10, qword ptr [rbp - 0x20]
    r10 = v2942;

    // 0x1419e3873: or rax, r14
    rax = t80;

    // 0x1419e3876: sete r8b
    r8 = t81;

    // 0x1419e3884: mov rdi, r11
    rdi = v4242;

    // 0x1419e3887: xor rdi, rsi
    rdi = t82;

    // 0x1419e388a: imul rdi, rsi
    rdi = t83;

    // 0x1419e388e: mov rax, rdi
    rax = v4362;

    // 0x1419e3891: shr rax, 0x3c
    rax = t84;

    // 0x1419e3895: mov r11, rdi
    r11 = v4362;

    // 0x1419e389b: shr r11, cl
    r11 = t85;

    // 0x1419e389e: mov ecx, eax
    rcx = t86;

    // 0x1419e38a0: shr r11, cl
    r11 = t87;

    // 0x1419e38a3: and r8b, r10b
    r8 = t88;

    // 0x1419e38a6: xor r11, rdi
    r11 = t89;

    // 0x1419e38a9: imul r11, rsi
    r11 = t90;

    // 0x1419e38ad: xor r11, r13
    r11 = t91;

    // 0x1419e38c0: sete r9b
    r9 = t92;

    // 0x1419e38ce: mov r12, qword ptr [rbp - 0x30]
    r12 = v2805;

    // 0x1419e38d2: mov r15, r12
    r15 = v4442;

    // 0x1419e38d5: xor r15, r14
    r15 = v4440;

    // 0x1419e38dc: mov rsi, r15
    rsi = v4453;

    // 0x1419e38e9: mov rax, r15
    rax = v4453;

    // 0x1419e38f6: movzx ecx, r8b
    rcx = t93;

    // 0x1419e38fa: and r9d, ecx
    r9 = t94;

    // 0x1419e390b: mov r8, r12
    r8 = v4442;

    // 0x1419e390e: xor r8, rdi
    r8 = v4524;

    // 0x1419e3915: mov rsi, r8
    rsi = v4535;

    // 0x1419e391c: mov r11, r8
    r11 = v4535;

    // 0x1419e393a: mov r14, r11
    r14 = v4586;

    // 0x1419e3947: mov r8, r12
    r8 = v4442;

    // 0x1419e394a: xor r8, rdi
    r8 = v4599;

    // 0x1419e3951: mov rsi, r8
    rsi = v4610;

    // 0x1419e3958: mov r11, r8
    r11 = v4610;

    // 0x1419e3982: mov r10, r14
    r10 = v4597;

    // 0x1419e3996: mov r15, qword ptr [rbp - 0x10]
    r15 = v2809;

    // 0x1419e399d: mov r8, qword ptr [rbp - 0x28]
    r8 = v3042;

    // 0x1419e39b8: mov r11, r12
    r11 = v4442;

    // 0x1419e39bb: xor r11, r8
    r11 = v4725;

    // 0x1419e39c2: mov rsi, r11
    rsi = v4736;

    // 0x1419e39c9: mov r14, r11
    r14 = v4736;

    // 0x1419e39fb: mov rsi, rdx
    rsi = v4803;

    // 0x1419e3a0c: or r9, rdx
    r9 = t95;

    // 0x1419e3a1d: mov rdx, rax
    rdx = v4854;

    // 0x1419e3a20: or rdx, qword ptr [rbp - 0x60]
    rdx = v2828;

    // 0x1419e3a24: or rdx, r9
    rdx = v4836;

    // 0x1419e3a2e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4076;

    // 0x1419e3a35: or rcx, qword ptr [rbp - 0xb8]
    rcx = t96;

    // 0x1419e3a3c: or rcx, qword ptr [rbp - 0xb0]
    rcx = t97;

    // 0x1419e3a43: or rcx, rsi
    rcx = v4903;

    // 0x1419e3a46: or rcx, rdx
    rcx = t98;

    // 0x1419e3a53: imul rax, rcx
    rax = t99;

    // 0x1419e3a61: add rdx, rax
    rdx = t100;

    // 0x1419e3a64: mov r14, rdx
    r14 = v4932;

    // 0x1419e3a71: imul rax, rcx
    rax = t101;

    // 0x1419e3a7f: add rdx, rax
    rdx = t102;

    // 0x1419e3a82: mov rbx, rdx
    rbx = v4950;

    // 0x1419e3a8f: imul rax, rcx
    rax = t103;

    // 0x1419e3a9d: mov r11, r12
    r11 = v4442;

    // 0x1419e3aa0: xor r11, r9
    r11 = v4966;

    // 0x1419e3aa7: mov rdi, r11
    rdi = v4977;

    // 0x1419e3ab9: mov r8, r11
    r8 = v4977;

    // 0x1419e3ad0: add rcx, rax
    rcx = t104;

    // 0x1419e3ad3: mov r15, rcx
    r15 = v5029;

    // 0x1419e3ae7: mov r9, r12
    r9 = v4442;

    // 0x1419e3aea: xor r9, rax
    r9 = v5050;

    // 0x1419e3af1: mov rdi, r9
    rdi = v5061;

    // 0x1419e3af8: mov r10, r9
    r10 = v5061;

    // 0x1419e3b02: shr r10, cl
    r10 = v5078;

    // 0x1419e3b16: mov r9, r12
    r9 = v4442;

    // 0x1419e3b19: xor r9, rax
    r9 = v5105;

    // 0x1419e3b20: mov rdi, r9
    rdi = v5116;

    // 0x1419e3b27: mov r11, r9
    r11 = v5116;

    // 0x1419e3b3b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2673;

    // 0x1419e3b42: imul r14, qword ptr [rdx + 0x30]
    r14 = t105;

    // 0x1419e3b4e: imul rbx, qword ptr [rdx + 0xe8]
    rbx = t106;

    // 0x1419e3ba9: mov r11, r12
    r11 = v4442;

    // 0x1419e3bac: xor r11, r9
    r11 = v5271;

    // 0x1419e3bb3: mov rdi, r11
    rdi = v5282;

    // 0x1419e3bba: mov r15, r11
    r15 = v5282;

    // 0x1419e3bff: xor r12, r11
    r12 = v5378;

    // 0x1419e3c06: mov rdi, r12
    rdi = v5387;

    // 0x1419e3c0d: mov r15, r12
    r15 = v5387;

    // 0x1419e3c1a: mov rcx, rdx
    rcx = v5160;

    // 0x1419e3c1d: mov rbx, qword ptr [rdx]
    rbx = v2710;

    // 0x1419e3c27: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x1419e3c2f: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x1419e3c3d: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x1419e3c48: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3006;

    // 0x1419e3c4c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3288;

    // 0x1419e3c50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3714;

    // 0x1419e3c85: mov r15, rcx
    r15 = v5532;

    // 0x1419e3c88: mov r11, qword ptr [rbp - 0x10]
    r11 = v2809;

    // 0x1419e3c8f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2858;

    // 0x1419e3ca0: sub rdi, rax
    rdi = v5558;

    // 0x1419e3ca3: imul rdi, r11
    rdi = v5560;

    // 0x1419e3ca7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3945;

    // 0x1419e3cae: or rcx, qword ptr [rbp - 0x70]
    rcx = t107;

    // 0x1419e3cb2: sete cl
    rcx = t108;

    // 0x1419e3cb5: and sil, cl
    rsi = t109;

    // 0x1419e3cb8: movzx ecx, sil
    rcx = t110;

    // 0x1419e3cbc: mov r14, qword ptr [rbp - 0x18]
    r14 = v4063;

    // 0x1419e3cc0: and r14d, ecx
    r14 = t111;

    // 0x1419e3cd1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3652;

    // 0x1419e3cd8: xor rcx, r8
    rcx = t112;

    // 0x1419e3cdb: imul rcx, r8
    rcx = t113;

    // 0x1419e3cdf: mov rsi, rcx
    rsi = v5626;

    // 0x1419e3ce2: shr rsi, 0x3c
    rsi = t114;

    // 0x1419e3ce6: mov r9, rcx
    r9 = v5626;

    // 0x1419e3ce9: mov rdx, rcx
    rdx = v5626;

    // 0x1419e3cec: mov cl, byte ptr [rbp - 2]
    rcx = t115;

    // 0x1419e3cef: shr r9, cl
    r9 = t116;

    // 0x1419e3cf2: mov ecx, esi
    rcx = t117;

    // 0x1419e3cf4: shr r9, cl
    r9 = t118;

    // 0x1419e3cf7: xor r9, rdx
    r9 = t119;

    // 0x1419e3cfa: imul r9, r8
    r9 = t120;

    // 0x1419e3cfe: xor r9, qword ptr [rbp - 0xd8]
    r9 = t121;

    // 0x1419e3d05: add rdi, rax
    rdi = v5568;

    // 0x1419e3d08: mov rax, r9
    rax = v5673;

    // 0x1419e3d0b: sub rax, rdi
    rax = t122;

    // 0x1419e3d18: add rcx, rax
    rcx = t123;

    // 0x1419e3d1b: imul rcx, r14
    rcx = t124;

    // 0x1419e3d1f: mov rax, rcx
    rax = v5708;

    // 0x1419e3d2c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4095;

    // 0x1419e3d33: xor rsi, r14
    rsi = t125;

    // 0x1419e3d36: imul rsi, r14
    rsi = t126;

    // 0x1419e3d3a: mov rdx, rsi
    rdx = v5725;

    // 0x1419e3d3d: shr rdx, 0x3c
    rdx = t127;

    // 0x1419e3d41: mov r8, rsi
    r8 = v5725;

    // 0x1419e3d44: mov cl, byte ptr [rbp - 1]
    rcx = t128;

    // 0x1419e3d47: shr r8, cl
    r8 = t129;

    // 0x1419e3d4a: mov ecx, edx
    rcx = t130;

    // 0x1419e3d4c: shr r8, cl
    r8 = t131;

    // 0x1419e3d4f: add rax, rdi
    rax = t132;

    // 0x1419e3d52: mov rdx, rax
    rdx = v5759;

    // 0x1419e3d55: xor r8, rsi
    r8 = t133;

    // 0x1419e3d58: imul r8, r14
    r8 = t134;

    // 0x1419e3d5c: xor r8, r13
    r8 = t135;

    // 0x1419e3d5f: mov rsi, r8
    rsi = v5780;

    // 0x1419e3d62: mov rax, qword ptr [rbp - 0x28]
    rax = v4854;

    // 0x1419e3d66: or rax, r11
    rax = v5551;

    // 0x1419e3d70: or rax, qword ptr [rbp - 0xc8]
    rax = v5798;

    // 0x1419e3d7a: mov r10, rax
    r10 = v5812;

    // 0x1419e3d9c: sub r13, rax
    r13 = v5846;

    // 0x1419e3d9f: imul r13, r11
    r13 = v5848;

    // 0x1419e3da3: add r13, rax
    r13 = v5856;

    // 0x1419e3da6: sub r9, r13
    r9 = t136;

    // 0x1419e3db3: add rax, r9
    rax = t137;

    // 0x1419e3db6: mov r9, rax
    r9 = v5878;

    // 0x1419e3dd4: add rax, rdi
    rax = v5896;

    // 0x1419e3dd7: imul rax, r11
    rax = v5898;

    // 0x1419e3ddb: mov r15, rax
    r15 = v5906;

    // 0x1419e3de2: mov r14, r11
    r14 = v5551;

    // 0x1419e3de5: mov rax, qword ptr [rbp - 0x48]
    rax = v5435;

    // 0x1419e3de9: imul r14, rax
    r14 = v5925;

    // 0x1419e3df7: imul rbx, rax
    rbx = t138;

    // 0x1419e3e05: imul r8, r14
    r8 = t139;

    // 0x1419e3e09: add rbx, r8
    rbx = t140;

    // 0x1419e3e0c: mov rax, qword ptr [rbp - 0x18]
    rax = v5597;

    // 0x1419e3e10: imul rbx, rax
    rbx = t141;

    // 0x1419e3e1c: or r11, rax
    r11 = v5951;

    // 0x1419e3e1f: or r10, rax
    r10 = t142;

    // 0x1419e3e26: imul r9, rax
    r9 = t143;

    // 0x1419e3e3e: imul rcx, rax
    rcx = t144;

    // 0x1419e3e46: mov r10, qword ptr [rbp - 0x30]
    r10 = v2805;

    // 0x1419e3e74: mov rcx, rdx
    rcx = v5767;

    // 0x1419e3e77: sub rax, rdx
    rax = t145;

    // 0x1419e3e7a: imul rax, qword ptr [rbp - 0x58]
    rax = v6061;

    // 0x1419e3e7f: mov rdx, rsi
    rdx = v5787;

    // 0x1419e3e82: sub rdx, rcx
    rdx = t146;

    // 0x1419e3e85: mov rsi, rcx
    rsi = v6059;

    // 0x1419e3e88: sub rdx, rax
    rdx = t147;

    // 0x1419e3e8f: add r9, r10
    r9 = v6039;

    // 0x1419e3e96: mov r12, r15
    r12 = v6053;

    // 0x1419e3e99: sub r12, r10
    r12 = v6123;

    // 0x1419e3ea6: xor r10, rcx
    r10 = v6133;

    // 0x1419e3ead: mov rdx, r10
    rdx = v6142;

    // 0x1419e3eb4: mov r9, r10
    r9 = v6142;

    // 0x1419e3ecf: add rcx, qword ptr [rbp - 0x68]
    rcx = t148;

    // 0x1419e3ee8: imul rcx, qword ptr [rbp - 0x50]
    rcx = t149;

    // 0x1419e3eed: lea rdx, [rax + rcx]
    rdx = t150;

    // 0x1419e3ef1: add rdx, rsi
    rdx = t151;

    // 0x1419e3ef4: mov r10, r9
    r10 = v6198;

    // 0x1419e3ef7: sub r10, rsi
    r10 = t152;

    // 0x1419e3efa: sub r10, rax
    r10 = t153;

    // 0x1419e3efd: sub r10, rcx
    r10 = t154;

    // 0x1419e3f0a: sub rax, rdx
    rax = t155;

    // 0x1419e3f12: sub r10, rax
    r10 = v6237;

    // 0x1419e3f1f: add rcx, r10
    rcx = t156;

    // 0x1419e3f22: add rdx, qword ptr [rbp - 0x98]
    rdx = t157;

    // 0x1419e3f29: add rdx, rax
    rdx = v6277;

    // 0x1419e3f36: add rax, rdx
    rax = t158;

    // 0x1419e3f39: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4803;

    // 0x1419e3f44: add rax, rcx
    rax = v6295;

    // 0x1419e3f58: imul rsi, r14
    rsi = t159;

    // 0x1419e3f5c: mov rax, qword ptr [rbp - 0x48]
    rax = v5435;

    // 0x1419e3f60: add rsi, rax
    rsi = t160;

    // 0x1419e3f63: sub r8, rax
    r8 = t161;

    // 0x1419e3f69: sub r9, qword ptr [rbp - 0x38]
    r9 = t162;

    // 0x1419e3f77: add rax, r9
    rax = t163;

    // 0x1419e3f7a: mov r14, rax
    r14 = v6370;

    // 0x1419e3f7d: sub rdi, qword ptr [rbp - 0x40]
    rdi = t164;

    // 0x1419e3f8b: add rax, rdi
    rax = t165;

    // 0x1419e3f8e: imul rax, qword ptr [rbp - 0x58]
    rax = v6390;

    // 0x1419e3f97: sub rdi, rax
    rdi = t166;

    // 0x1419e3fa4: add rax, rdi
    rax = t167;

    // 0x1419e3fa7: imul rax, qword ptr [rbp - 0x50]
    rax = t168;

    // 0x1419e3fb0: sub rdi, rax
    rdi = t169;

    // 0x1419e3fbd: add rcx, rdi
    rcx = t170;

    // 0x1419e3fc0: mov rax, qword ptr [rbp - 0x28]
    rax = v4854;

    // 0x1419e3fcc: sub rdi, rcx
    rdi = v6446;

    // 0x1419e3fd9: add r10, rdi
    r10 = t171;

    // 0x1419e3fdc: or r11, rdx
    r11 = v5966;

    // 0x1419e3fdf: mov r9, qword ptr [rbp - 0x120]
    r9 = v4836;

    // 0x1419e3fe6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5973;

    // 0x1419e3fea: or rcx, r9
    rcx = t172;

    // 0x1419e3fed: or rcx, rdx
    rcx = v6510;

    // 0x1419e4004: mov r10, rdx
    r10 = v6303;

    // 0x1419e4007: or r10, rax
    r10 = v6464;

    // 0x1419e400a: or r11, qword ptr [rbp - 0x118]
    r11 = t173;

    // 0x1419e401b: imul rdx, r11
    rdx = t174;

    // 0x1419e4029: add rdi, rdx
    rdi = t175;

    // 0x1419e402c: mov rax, qword ptr [rbp - 0x60]
    rax = v2828;

    // 0x1419e4030: or rax, qword ptr [rbp - 0xa8]
    rax = v4076;

    // 0x1419e4037: or rax, qword ptr [rbp - 0xb8]
    rax = t176;

    // 0x1419e403e: or rax, qword ptr [rbp - 0xb0]
    rax = t177;

    // 0x1419e4045: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4095;

    // 0x1419e404c: imul rdi, rdx
    rdi = t178;

    // 0x1419e405e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5461;

    // 0x1419e4062: imul r14, rcx
    r14 = t179;

    // 0x1419e4066: or rax, r9
    rax = t180;

    // 0x1419e4069: imul rax, rcx
    rax = t181;

    // 0x1419e407b: imul rcx, rax
    rcx = t182;

    // 0x1419e407f: add rcx, rdx
    rcx = t183;

    // 0x1419e4086: lea rax, [r8 + rdx]
    rax = t184;

    // 0x1419e408a: add rsi, rbx
    rsi = t185;

    // 0x1419e408d: sub rax, rbx
    rax = t186;

    // 0x1419e4090: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5448;

    // 0x1419e4097: add r8, rdx
    r8 = t187;

    // 0x1419e409a: sub r8, rbx
    r8 = t188;

    // 0x1419e409d: imul rax, r9
    rax = t189;

    // 0x1419e40a1: add rsi, rax
    rsi = t190;

    // 0x1419e40a4: sub r8, rax
    r8 = t191;

    // 0x1419e40ab: add r8, rsi
    r8 = v6723;

    // 0x1419e40ae: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2673;

    // 0x1419e40b5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6309;

    // 0x1419e40c3: mov rax, qword ptr [rbp - 0xf0]
    rax = v5162;

    // 0x1419e40d8: imul rax, r11
    rax = t192;

    // 0x1419e40e6: add rcx, rax
    rcx = t193;

    // 0x1419e40e9: imul rcx, rdx
    rcx = t194;

    // 0x1419e40fe: imul rax, qword ptr [rbp - 0x10]
    rax = t195;

    // 0x1419e410d: add rcx, rax
    rcx = t196;

    // 0x1419e4110: imul rcx, qword ptr [rbp - 0x138]
    rcx = t197;

    // 0x1419e411f: mov rax, qword ptr [rbp - 0xf8]
    rax = v5177;

    // 0x1419e412d: add r12, qword ptr [rbp - 0x128]
    r12 = v3553;

    // 0x1419e4134: imul r12, r9
    r12 = t198;

    // 0x1419e4138: mov rax, qword ptr [rbp - 0x18]
    rax = v6104;

    // 0x1419e413c: add rax, r12
    rax = v6873;

    // 0x1419e413f: sub r15, r12
    r15 = t199;

    // 0x1419e4146: add r15, rax
    r15 = v6879;

    // 0x1419e4150: mov rax, qword ptr [rbp - 0x100]
    rax = v5192;

    // 0x1419e4172: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6643;

    // 0x1419e4176: imul rax, rcx
    rax = t200;

    // 0x1419e417a: add rax, r14
    rax = t201;

    // 0x1419e4187: imul rcx, rdx
    rcx = t202;

    // 0x1419e418b: add rcx, qword ptr [rbp - 0x20]
    rcx = t203;

    // 0x1419e4193: add rcx, rax
    rcx = v6957;

    // 0x1419e419d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5422;

    // 0x1419e41a7: add r13, qword ptr [rbp - 0x38]
    r13 = t204;

    // 0x1419e41b5: add rax, r13
    rax = t205;

    // 0x1419e41b8: add rax, qword ptr [rbp - 0x80]
    rax = v7022;

    // 0x1419e4200: mov r12, rbx
    r12 = v6751;

    // 0x1419e4212: add rax, qword ptr [rbp - 0x130]
    rax = v3525;

    // 0x1419e421d: add rax, qword ptr [rbp - 0x40]
    rax = t206;

    // 0x1419e4221: add rax, qword ptr [rbp - 0x30]
    rax = t207;

    // 0x1419e4225: add rax, qword ptr [rbp - 0x58]
    rax = t208;

    // 0x1419e4229: add rax, qword ptr [rbp - 0x50]
    rax = v7144;

    // 0x1419e422d: add rax, qword ptr [rbp - 0x48]
    rax = v7152;

    // 0x1419e423b: add rcx, rax
    rcx = t209;

    // 0x1419e423e: add rcx, rsi
    rcx = t210;

    // 0x1419e4248: pop rbp
    rbp = v2057;

    // 0x1404816b7: mov rsp, r12
    rsp = v7104;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6743;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6777;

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
    rsi = v6806;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6852;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6899;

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
    r10 = v6918;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6622;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6983;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404816c7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x1403c3cbf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ec99a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ec9ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419e339b: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419e33ae: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1419e33d9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5a1fdc85c555525b;

    // 0x1419e33df: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2828;

    // 0x1419e33ef: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5a1fdc85c555525c;

    // 0x1419e33f8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2858;

    // 0x1419e3409: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2809;

    // 0x1419e3437: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3ea443a0a3a13bec;

    // 0x1419e3441: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2942;

    // 0x1419e3473: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t295;
    *(uint8_t*)0x7fff001fedfe = t296;
    *(uint8_t*)0x7fff001fedfd = t297;
    *(uint8_t*)0x7fff001fedfc = t298;
    *(uint8_t*)0x7fff001fedfb = t299;
    *(uint8_t*)0x7fff001fedfa = t300;
    *(uint8_t*)0x7fff001fedf9 = t301;
    *(uint64_t*)0x7fff001fedf8 = v3006;

    // 0x1419e3483: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf62a6ae6d508ced6;

    // 0x1419e348d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3042;

    // 0x1419e34c5: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1419e34ec: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1419e34fa: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3177;

    // 0x1419e354c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3288;

    // 0x1419e3553: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419e3588: cmp qword ptr [rbp - 0x18], rbx
    *(bytes<0>*)<sym> = v3177;

    // 0x1419e35a9: cmp r8, rbx
    *(bytes<0>*)<sym> = v3256;

    // 0x1419e35ca: cmp r9, r12
    *(bytes<0>*)<sym> = v3274;

    // 0x1419e35e2: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3525;

    // 0x1419e35f7: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xb4;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0xc7;
    *(uint8_t*)0x7fff001fed0a = 0xc8;
    *(uint8_t*)0x7fff001fed09 = 0xba;
    *(uint64_t*)0x7fff001fed08 = v3553;

    // 0x1419e3679: mov ecx, eax
    *(bytes<0>*)<sym> = t302;

    // 0x1419e3681: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3714;

    // 0x1419e36a9: mov ecx, eax
    *(bytes<0>*)<sym> = t303;

    // 0x1419e36ce: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t304;
    *(uint8_t*)0x7fff001fedc6 = t305;
    *(uint8_t*)0x7fff001fedc5 = t306;
    *(uint8_t*)0x7fff001fedc4 = t307;
    *(uint8_t*)0x7fff001fedc3 = t308;
    *(uint8_t*)0x7fff001fedc2 = t309;
    *(uint8_t*)0x7fff001fedc1 = t310;
    *(uint64_t*)0x7fff001fedc0 = v3816;

    // 0x1419e36d5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3834;

    // 0x1419e36e6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t311;
    *(uint8_t*)0x7fff001fed56 = t312;
    *(uint8_t*)0x7fff001fed55 = t313;
    *(uint8_t*)0x7fff001fed54 = t314;
    *(uint8_t*)0x7fff001fed53 = t315;
    *(uint8_t*)0x7fff001fed52 = t316;
    *(uint8_t*)0x7fff001fed51 = t317;
    *(uint64_t*)0x7fff001fed50 = v3652;

    // 0x1419e3701: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x8;

    // 0x1419e370b: mov ecx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x1419e3717: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t319;
    *(uint8_t*)0x7fff001fed5e = t320;
    *(uint8_t*)0x7fff001fed5d = t321;
    *(uint8_t*)0x7fff001fed5c = t322;
    *(uint8_t*)0x7fff001fed5b = t323;
    *(uint8_t*)0x7fff001fed5a = t324;
    *(uint8_t*)0x7fff001fed59 = t325;
    *(uint64_t*)0x7fff001fed58 = v3785;

    // 0x1419e3730: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t326;
    *(uint8_t*)0x7fff001fed66 = t327;
    *(uint8_t*)0x7fff001fed65 = t328;
    *(uint8_t*)0x7fff001fed64 = t329;
    *(uint8_t*)0x7fff001fed63 = t330;
    *(uint8_t*)0x7fff001fed62 = t331;
    *(uint8_t*)0x7fff001fed61 = t332;
    *(uint64_t*)0x7fff001fed60 = v3945;

    // 0x1419e373a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3963;

    // 0x1419e3765: mov ecx, eax
    *(bytes<0>*)<sym> = t333;

    // 0x1419e3782: cmp r8, rax
    *(bytes<0>*)<sym> = t334;

    // 0x1419e3788: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4063;

    // 0x1419e378f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4076;

    // 0x1419e37cd: mov ecx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x1419e37fc: mov ecx, eax
    *(bytes<0>*)<sym> = t336;

    // 0x1419e3828: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v4095;

    // 0x1419e3843: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1419e384b: mov ecx, eax
    *(bytes<0>*)<sym> = t344;

    // 0x1419e389e: mov ecx, eax
    *(bytes<0>*)<sym> = t345;

    // 0x1419e38bd: cmp r11, rax
    *(bytes<0>*)<sym> = t346;

    // 0x1419e38f6: movzx ecx, r8b
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x1419e38fa: and r9d, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x1419e38fd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t350;
    *(uint8_t*)0x7fff001fede6 = t351;
    *(uint8_t*)0x7fff001fede5 = t352;
    *(uint8_t*)0x7fff001fede4 = t353;
    *(uint8_t*)0x7fff001fede3 = t354;
    *(uint8_t*)0x7fff001fede2 = t355;
    *(uint8_t*)0x7fff001fede1 = t356;
    *(uint64_t*)0x7fff001fede0 = v4506;

    // 0x1419e3985: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4597;

    // 0x1419e39ea: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec1877379af629ee;

    // 0x1419e39fe: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4803;

    // 0x1419e3a08: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4823;

    // 0x1419e3a0f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t357;
    *(uint8_t*)0x7fff001fed16 = t358;
    *(uint8_t*)0x7fff001fed15 = t359;
    *(uint8_t*)0x7fff001fed14 = t360;
    *(uint8_t*)0x7fff001fed13 = t361;
    *(uint8_t*)0x7fff001fed12 = t362;
    *(uint8_t*)0x7fff001fed11 = t363;
    *(uint64_t*)0x7fff001fed10 = v4836;

    // 0x1419e3a19: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4854;

    // 0x1419e3a27: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t364;
    *(uint8_t*)0x7fff001fed1e = t365;
    *(uint8_t*)0x7fff001fed1d = t366;
    *(uint8_t*)0x7fff001fed1c = t367;
    *(uint8_t*)0x7fff001fed1b = t368;
    *(uint8_t*)0x7fff001fed1a = t369;
    *(uint8_t*)0x7fff001fed19 = t370;
    *(uint64_t*)0x7fff001fed18 = v4876;

    // 0x1419e3b47: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t371;
    *(uint8_t*)0x7fff001fed46 = t372;
    *(uint8_t*)0x7fff001fed45 = t373;
    *(uint8_t*)0x7fff001fed44 = t374;
    *(uint8_t*)0x7fff001fed43 = t375;
    *(uint8_t*)0x7fff001fed42 = t376;
    *(uint8_t*)0x7fff001fed41 = t377;
    *(uint64_t*)0x7fff001fed40 = v5162;

    // 0x1419e3b56: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t378;
    *(uint8_t*)0x7fff001fed3e = t379;
    *(uint8_t*)0x7fff001fed3d = t380;
    *(uint8_t*)0x7fff001fed3c = t381;
    *(uint8_t*)0x7fff001fed3b = t382;
    *(uint8_t*)0x7fff001fed3a = t383;
    *(uint8_t*)0x7fff001fed39 = t384;
    *(uint64_t*)0x7fff001fed38 = v5177;

    // 0x1419e3b65: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5192;

    // 0x1419e3b6f: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x59;
    *(uint8_t*)0x7fff001fed26 = 0xa6;
    *(uint8_t*)0x7fff001fed25 = 0x5a;
    *(uint8_t*)0x7fff001fed24 = 0xcd;
    *(uint8_t*)0x7fff001fed23 = 0xad;
    *(uint8_t*)0x7fff001fed22 = 0xe1;
    *(uint8_t*)0x7fff001fed21 = 0xa9;
    *(uint64_t*)0x7fff001fed20 = v5207;

    // 0x1419e3b98: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5258;

    // 0x1419e3be4: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5349;

    // 0x1419e3c20: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xe8;
    *(uint8_t*)0x7fff001fed9e = 0x85;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0x4d;
    *(uint8_t*)0x7fff001fed9b = 0xc5;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0x93;
    *(uint64_t*)0x7fff001fed98 = v5422;

    // 0x1419e3c2b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t385;
    *(uint8_t*)0x7fff001fedee = t386;
    *(uint8_t*)0x7fff001feded = t387;
    *(uint8_t*)0x7fff001fedec = t388;
    *(uint8_t*)0x7fff001fedeb = t389;
    *(uint8_t*)0x7fff001fedea = t390;
    *(uint8_t*)0x7fff001fede9 = t391;
    *(uint64_t*)0x7fff001fede8 = v5435;

    // 0x1419e3c36: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t392;
    *(uint8_t*)0x7fff001fed4e = t393;
    *(uint8_t*)0x7fff001fed4d = t394;
    *(uint8_t*)0x7fff001fed4c = t395;
    *(uint8_t*)0x7fff001fed4b = t396;
    *(uint8_t*)0x7fff001fed4a = t397;
    *(uint8_t*)0x7fff001fed49 = t398;
    *(uint64_t*)0x7fff001fed48 = v5448;

    // 0x1419e3c44: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t399;
    *(uint8_t*)0x7fff001fee16 = t400;
    *(uint8_t*)0x7fff001fee15 = t401;
    *(uint8_t*)0x7fff001fee14 = t402;
    *(uint8_t*)0x7fff001fee13 = t403;
    *(uint8_t*)0x7fff001fee12 = t404;
    *(uint8_t*)0x7fff001fee11 = t405;
    *(uint64_t*)0x7fff001fee10 = v5461;

    // 0x1419e3c54: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5478;

    // 0x1419e3c6f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6954b4c2f40cc40;

    // 0x1419e3cb8: movzx ecx, sil
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x1419e3cc0: and r14d, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x1419e3cc3: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t409;
    *(uint8_t*)0x7fff001fee1e = t410;
    *(uint8_t*)0x7fff001fee1d = t411;
    *(uint8_t*)0x7fff001fee1c = t412;
    *(uint8_t*)0x7fff001fee1b = t413;
    *(uint8_t*)0x7fff001fee1a = t414;
    *(uint8_t*)0x7fff001fee19 = t415;
    *(uint64_t*)0x7fff001fee18 = v5597;

    // 0x1419e3cf2: mov ecx, esi
    *(bytes<0>*)<sym> = t416;

    // 0x1419e3d4a: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1419e3d8a: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5543;

    // 0x1419e3dde: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x11;
    *(uint8_t*)0x7fff001fedc6 = 0xc2;
    *(uint8_t*)0x7fff001fedc5 = 0xfd;
    *(uint8_t*)0x7fff001fedc4 = 0x1b;
    *(uint8_t*)0x7fff001fedc3 = 0x4a;
    *(uint8_t*)0x7fff001fedc2 = 0x37;
    *(uint8_t*)0x7fff001fedc1 = 0x37;
    *(uint64_t*)0x7fff001fedc0 = v5906;

    // 0x1419e3e22: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
    *(uint64_t*)0x7fff001fee20 = v5973;

    // 0x1419e3e2a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t425;
    *(uint8_t*)0x7fff001fedfe = t426;
    *(uint8_t*)0x7fff001fedfd = t427;
    *(uint8_t*)0x7fff001fedfc = t428;
    *(uint8_t*)0x7fff001fedfb = t429;
    *(uint8_t*)0x7fff001fedfa = t430;
    *(uint8_t*)0x7fff001fedf9 = t431;
    *(uint64_t*)0x7fff001fedf8 = v5991;

    // 0x1419e3e42: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v6024;

    // 0x1419e3e8b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v6085;

    // 0x1419e3e92: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6104;

    // 0x1419e3f47: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t446;
    *(uint8_t*)0x7fff001fedae = t447;
    *(uint8_t*)0x7fff001fedad = t448;
    *(uint8_t*)0x7fff001fedac = t449;
    *(uint8_t*)0x7fff001fedab = t450;
    *(uint8_t*)0x7fff001fedaa = t451;
    *(uint8_t*)0x7fff001feda9 = t452;
    *(uint64_t*)0x7fff001feda8 = v6309;

    // 0x1419e3f93: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t453;
    *(uint8_t*)0x7fff001fee06 = t454;
    *(uint8_t*)0x7fff001fee05 = t455;
    *(uint8_t*)0x7fff001fee04 = t456;
    *(uint8_t*)0x7fff001fee03 = t457;
    *(uint8_t*)0x7fff001fee02 = t458;
    *(uint8_t*)0x7fff001fee01 = t459;
    *(uint64_t*)0x7fff001fee00 = v6398;

    // 0x1419e3fac: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v6431;

    // 0x1419e3fc8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6466;

    // 0x1419e3ff0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v6517;

    // 0x1419e3ff8: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6535;

    // 0x1419e4000: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6550;

    // 0x1419e406d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t474;
    *(uint8_t*)0x7fff001fedd6 = t475;
    *(uint8_t*)0x7fff001fedd5 = t476;
    *(uint8_t*)0x7fff001fedd4 = t477;
    *(uint8_t*)0x7fff001fedd3 = t478;
    *(uint8_t*)0x7fff001fedd2 = t479;
    *(uint8_t*)0x7fff001fedd1 = t480;
    *(uint64_t*)0x7fff001fedd0 = v6643;

    // 0x1419e4082: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t481;
    *(uint8_t*)0x7fff001fee16 = t482;
    *(uint8_t*)0x7fff001fee15 = t483;
    *(uint8_t*)0x7fff001fee14 = t484;
    *(uint8_t*)0x7fff001fee13 = t485;
    *(uint8_t*)0x7fff001fee12 = t486;
    *(uint8_t*)0x7fff001fee11 = t487;
    *(uint64_t*)0x7fff001fee10 = v6664;

    // 0x1419e40bc: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t488;
    *(uint8_t*)0x7fff001fee46 = t489;
    *(uint8_t*)0x7fff001fee45 = t490;
    *(uint8_t*)0x7fff001fee44 = t491;
    *(uint8_t*)0x7fff001fee43 = t492;
    *(uint8_t*)0x7fff001fee42 = t493;
    *(uint8_t*)0x7fff001fee41 = t494;
    *(uint64_t*)0x7fff001fee40 = v6753;

    // 0x1419e40bf: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v6743;

    // 0x1419e40ca: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v6777;

    // 0x1419e40ed: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t509;
    *(uint8_t*)0x7fff001feece = t510;
    *(uint8_t*)0x7fff001feecd = t511;
    *(uint8_t*)0x7fff001feecc = t512;
    *(uint8_t*)0x7fff001feecb = t513;
    *(uint8_t*)0x7fff001feeca = t514;
    *(uint8_t*)0x7fff001feec9 = t515;
    *(uint64_t*)0x7fff001feec8 = v6806;

    // 0x1419e4118: mov qword ptr [rbx + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t516;
    *(uint8_t*)0x7fff001feeee = t517;
    *(uint8_t*)0x7fff001feeed = t518;
    *(uint8_t*)0x7fff001feeec = t519;
    *(uint8_t*)0x7fff001feeeb = t520;
    *(uint8_t*)0x7fff001feeea = t521;
    *(uint8_t*)0x7fff001feee9 = t522;
    *(uint64_t*)0x7fff001feee8 = v6837;

    // 0x1419e4126: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v6852;

    // 0x1419e4149: mov qword ptr [rbx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v6899;

    // 0x1419e4157: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6918;

    // 0x1419e415e: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t537;
    *(uint8_t*)0x7fff001fef9e = t538;
    *(uint8_t*)0x7fff001fef9d = t539;
    *(uint8_t*)0x7fff001fef9c = t540;
    *(uint8_t*)0x7fff001fef9b = t541;
    *(uint8_t*)0x7fff001fef9a = t542;
    *(uint8_t*)0x7fff001fef99 = t543;
    *(uint64_t*)0x7fff001fef98 = v6622;

    // 0x1419e4196: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t544;
    *(uint8_t*)0x7fff001fefb6 = t545;
    *(uint8_t*)0x7fff001fefb5 = t546;
    *(uint8_t*)0x7fff001fefb4 = t547;
    *(uint8_t*)0x7fff001fefb3 = t548;
    *(uint8_t*)0x7fff001fefb2 = t549;
    *(uint8_t*)0x7fff001fefb1 = t550;
    *(uint64_t*)0x7fff001fefb0 = v6983;

    // 0x1419e41bc: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t551;
    *(uint8_t*)0x7fff001fefde = t552;
    *(uint8_t*)0x7fff001fefdd = t553;
    *(uint8_t*)0x7fff001fefdc = t554;
    *(uint8_t*)0x7fff001fefdb = t555;
    *(uint8_t*)0x7fff001fefda = t556;
    *(uint8_t*)0x7fff001fefd9 = t557;
    *(uint64_t*)0x7fff001fefd8 = v7030;

    // 0x1419e41cd: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x80;
    *(uint8_t*)0x7fff001fefe6 = 0x31;
    *(uint8_t*)0x7fff001fefe5 = 0x98;
    *(uint8_t*)0x7fff001fefe4 = 0xb4;
    *(uint8_t*)0x7fff001fefe3 = 0xe4;
    *(uint8_t*)0x7fff001fefe2 = 0x28;
    *(uint8_t*)0x7fff001fefe1 = 0xc2;
    *(uint64_t*)0x7fff001fefe0 = v7049;

    // 0x1419e41de: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x88;
    *(uint8_t*)0x7fff001fefee = 0xbd;
    *(uint8_t*)0x7fff001fefed = 0x40;
    *(uint8_t*)0x7fff001fefec = 0x48;
    *(uint8_t*)0x7fff001fefeb = 0x72;
    *(uint8_t*)0x7fff001fefea = 0x73;
    *(uint8_t*)0x7fff001fefe9 = 0x32;
    *(uint64_t*)0x7fff001fefe8 = v7062;

    // 0x1419e41f9: mov qword ptr [rbx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xd5;
    *(uint8_t*)0x7fff001feff6 = 0xc4;
    *(uint8_t*)0x7fff001feff5 = 0xf3;
    *(uint8_t*)0x7fff001feff4 = 0x74;
    *(uint8_t*)0x7fff001feff3 = 0xe4;
    *(uint8_t*)0x7fff001feff2 = 0xc6;
    *(uint8_t*)0x7fff001feff1 = 0x79;
    *(uint64_t*)0x7fff001feff0 = v7085;

    // 0x1404816ba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1404816bf;

    // 0x1404816c7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1404816cb;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;
```
