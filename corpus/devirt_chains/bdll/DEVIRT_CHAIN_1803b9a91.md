# Devirtualized pseudocode — chain bdll_1803b9a91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b9a91` |
| seed | `0x30f78f6f63a8a004` |
| insns_emulated | `3813` |
| expected_insns | `1266` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x997a48e59750f832` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1217 |
| raw mem_writes | 6415 |
| stmts after lifting | 2822 |
| constant-only writes before fold | 1431 |
| constant-only writes after fold  | 1431 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 766 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.08 |

## Final register state (meta.final_regs)

```
   rax = 0x997a48e59750e514
   rcx = 0x1dcc
   rdx = 0x21e1d30c158a6
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x997a48e59750f834
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2792)
    t2 = (v2875 - v2807)
    t3 = (v2902 + v2894)
    t4 = (v2807 + v2873)
    t5 = (v2924 + v2912)
    t6 = (v3392 * v3400)
    t7 = (v3413 + v2926)
    t8 = (v3427 ^ v3425)
    t9 = (v3431 * v3425)
   t10 = (v3442 >> 0x3c)
   t11 = (v3451 >> 0x20)
   t12 = (v3453 >> (zext<64>(extract<7:0>(v3444)) & 0x3f))
   t13 = (v3460 ^ v3438)
   t14 = (v3467 * v3425)
   t15 = (v3480 ^ v3478)
   t16 = (v3482 * v3478)
   t17 = (v3493 >> 0x3c)
   t18 = (v3502 >> 0x20)
   t19 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t20 = (v3511 ^ v3489)
   t21 = (v3527 ^ v3525)
   t22 = (v3540 * v3525)
   t23 = (v3551 >> 0x3c)
   t24 = (v3560 >> 0x20)
   t25 = (v3562 >> (zext<64>(extract<7:0>(v3553)) & 0x3f))
   t26 = (v3518 * v3478)
   t27 = (v3569 ^ v3547)
   t28 = (v3580 * v3525)
   t29 = (v3593 ^ v3591)
   t30 = (v3595 * v3591)
   t31 = (v3606 >> 0x3c)
   t32 = (v3615 >> 0x20)
   t33 = (v3617 >> (zext<64>(extract<7:0>(v3608)) & 0x3f))
   t34 = (v3648 ^ v3633)
   t35 = (v3650 * v3633)
   t36 = (v3661 >> 0x3c)
   t37 = (v3670 >> 0x20)
   t38 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t39 = (v3624 ^ v3602)
   t40 = (v3686 * v3591)
   t41 = (v3679 ^ v3657)
   t42 = (v3697 * v3633)
   t43 = (v3712 ^ v3710)
   t44 = (v3714 * v3710)
   t45 = (v3725 >> 0x3c)
   t46 = (v3734 >> 0x20)
   t47 = (v3736 >> (zext<64>(extract<7:0>(v3727)) & 0x3f))
   t48 = (v3743 ^ v3721)
   t49 = (v3750 * v3710)
   t50 = (v3765 ^ v3763)
   t51 = (v3769 * v3763)
   t52 = (v3780 >> 0x3c)
   t53 = (v3789 >> 0x20)
   t54 = (v3791 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
   t55 = (v3798 ^ v3776)
   t56 = (v3761 ^ v3812)
   t57 = (v3814 * v3812)
   t58 = (v3825 >> 0x3c)
   t59 = (v3834 >> 0x20)
   t60 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
   t61 = (v3805 * v3763)
   t62 = (v3843 ^ v3821)
   t63 = (v3854 * v3812)
   t64 = (v3861 ^ v3850)
   t65 = (v3874 ^ v3872)
   t66 = (v3887 * v3872)
   t67 = (v3898 >> 0x3c)
   t68 = (v3907 >> 0x20)
   t69 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t70 = (v3923 ^ v3865)
   t71 = (v3916 ^ v3894)
   t72 = (v3932 * v3872)
   t73 = (v3939 ^ v3850)
   t74 = (v3950 ^ v3943)
   t75 = (v3952 | v3925)
   t76 = (v3968 ^ v3966)
   t77 = (v3970 * v3966)
   t78 = (v3981 >> 0x3c)
   t79 = (v3990 >> 0x20)
   t80 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t81 = (v3999 ^ v3977)
   t82 = (v4006 * v3966)
   t83 = (v4013 ^ v3850)
   t84 = (v4024 ^ v4017)
   t85 = (v3576 ^ v3474)
   t86 = (v3587 ^ v3474)
   t87 = (v3693 ^ v3474)
   t88 = (v3757 ^ v3708)
   t89 = (v4026 | v3959)
   t90 = concat(0x0, ((v4086 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4090)
   t92 = concat(0x0, ((v4126 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v4126 == 0) ? 0x1 : 0x0))
   t94 = concat(0x0, ((v4165 == 0) ? 0x1 : 0x0))
   t95 = concat(0x0, ((v4165 == 1) ? 0x1 : 0x0))
   t96 = (v4182 ^ v4051)
   t97 = concat(0x0, ((v4196 == 0) ? 0x1 : 0x0))
   t98 = (v4211 ^ v4044)
   t99 = concat(0x0, ((v4225 == 0) ? 0x1 : 0x0))
  t100 = (v4220 | v4191)
  t101 = concat(0x0, ((v4252 == 1) ? 0x1 : 0x0))
  t102 = (v4269 ^ v4256)
  t103 = (v4271 * v4256)
  t104 = (v4282 >> 0x3c)
  t105 = (v4291 >> 0x20)
  t106 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
  t107 = zext<?>(v4307)
  t108 = (v4300 ^ v4278)
  t109 = (v4328 * v4256)
  t110 = (v4335 ^ v4065)
  t111 = (v4357 ^ v4350)
  t112 = concat(0x0, ((v4371 == 0) ? 0x1 : 0x0))
  t113 = (v3631 ^ v4397)
  t114 = (v4399 * v4397)
  t115 = (v4410 >> 0x3c)
  t116 = (v4419 >> 0x20)
  t117 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
  t118 = (v4428 ^ v4406)
  t119 = (v4435 * v4397)
  t120 = (v4442 ^ v4065)
  t121 = (v4453 ^ v4446)
  t122 = concat(0x0, ((v4467 == 0) ? 0x1 : 0x0))
  t123 = zext<?>(v4612)
  t124 = concat(extract<63:8>(v4091), 0x0)
  t125 = (v4480 | v4384)
  t126 = (v4141 | v4902)
  t127 = (v4909 | v5002)
  t128 = (v5027 | v4613)
  t129 = (v5041 * v5034)
  t130 = (v5047 + v5043)
  t131 = (v5057 * v5034)
  t132 = (v5063 + v5059)
  t133 = (v5049 * v2058)
  t134 = (v5065 * v2053)
  t135 = (v5740 - v5742)
  t136 = (v5752 - v5738)
  t137 = (v5730 * v5784)
  t138 = (v5786 + v5776)
  t139 = (v5766 - v5800)
  t140 = (v5818 + v2782)
  t141 = (v5826 + 0xffffffffffffff30)
  t142 = -(v5818)
  t143 = (v5854 * v5784)
  t144 = (v5862 + v5776)
  t145 = (v6015 - v5874)
  t146 = (v6051 + v2782)
  t147 = (v6059 + 0xffffffffffffff30)
  t148 = -(v6051)
  t149 = (v6156 * v4308)
  t150 = (v6178 - v6186)
  t151 = (v6188 + v6164)
  t152 = (v6111 + v6186)
  t153 = (v6245 - v6235)
  t154 = (v6247 + v6206)
  t155 = (v6263 - v6273)
  t156 = (v6285 + v6277)
  t157 = (v6170 + v2875)
  t158 = (v6295 - v6273)
  t159 = (v6235 + v6273)
  t160 = (v6462 ^ v6460)
  t161 = (v6464 * v6460)
  t162 = (v6475 >> 0x3c)
  t163 = (v6484 >> 0x20)
  t164 = (v6486 >> (zext<64>(extract<7:0>(v6477)) & 0x3f))
  t165 = (v6493 ^ v6471)
  t166 = (v6500 * v6460)
  t167 = (v6507 ^ v4065)
  t168 = (v6529 + v6511)
  t169 = (v6546 | v4366)
  t170 = concat(0x0, ((v6553 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6559)
  t172 = (v6569 ^ v6567)
  t173 = (v6571 * v6567)
  t174 = (v6582 >> 0x3c)
  t175 = (v6591 >> 0x20)
  t176 = (v6593 >> (zext<64>(extract<7:0>(v6584)) & 0x3f))
  t177 = (v6600 ^ v6578)
  t178 = (v6607 * v6567)
  t179 = (v6614 ^ v3474)
  t180 = (v6531 * v6560)
  t181 = (v6642 - v6636)
  t182 = (v6654 + v6636)
  t183 = (v6666 - v6658)
  t184 = (v6676 + v6668)
  t185 = (v6678 * v6686)
  t186 = (v6688 + v6658)
  t187 = (v6771 - v6734)
  t188 = (v6787 - v6734)
  t189 = (v6805 + v6797)
  t190 = (v6864 - v6734)
  t191 = (v6911 - v6879)
  t192 = (v6935 + v6927)
  t193 = (v6879 + v5107)
  t194 = (v6961 + v6953)
  t195 = (v6998 * v7000)
  t196 = (v7006 | v6640)
  t197 = (v7021 | v6686)
  t198 = (v7030 * v7000)
  t199 = (v7045 * v7043)
  t200 = (v7047 + v7002)
  t201 = (v7037 * v6996)
  t202 = (v7063 * v7041)
  t203 = (v7080 + v7065)
  t204 = (v7096 + v7088)
  t205 = (v7106 * v7043)
  t206 = (v7098 + v7059)
  t207 = (v7108 + v7059)
  t208 = (v7206 - v7208)
  t209 = (v7247 * v7210)
  t210 = -(v7208)
  t211 = (v7262 - v7254)
  t212 = (v7210 - v7284)
  t213 = (v7284 + v7208)
  t214 = -(v7314)
  t215 = (v7355 * v7357)
  t216 = (v7363 * v7357)
  t217 = (v7373 * v7371)
  t218 = (v7375 + v7359)
  t219 = (v7365 * v7353)
  t220 = (v7391 * v7369)
  t221 = (v7369 * v7371)
  t222 = (v7393 + v7387)
  t223 = (v7418 + v7403)
  t224 = (v7420 + v7422)
  t225 = (v7424 + v7410)
  t226 = (v7387 - v7442)
  t227 = (v7446 + v7397)
  t228 = (v7379 + v7442)
  t229 = (v7410 + v7472)
  t230 = (v7479 - v7442)
  t231 = (v7495 * v7454)
  t232 = (v7462 + v7497)
  t233 = (v7487 - v7497)
  t234 = (v7454 - v7497)
  t235 = (v7509 + v7525)
  t236 = concat(0xffdfffefffff7f, (0x1 & ((v4086 == 0) ? 0x1 : 0x0)))
  t237 = concat(0xffdfffefffff7f, ((0x1 & ((v4086 == 0) ? 0x1 : 0x0)) | 0x1))
  t238 = concat(0xffdfffefffff7f, (((0x1 & ((v4086 == 0) ? 0x1 : 0x0)) | 0x1) & 0x13))
  t239 = zext<?>(v7634)
  t240 = (v7637 * v7571)
  t241 = (v7650 + v5161)
  t242 = (v7652 - v7667)
  t243 = (v7693 + v5657)
  t244 = (v7727 | v4198)
  t245 = (v7754 | v7729)
  t246 = (v7768 * v7761)
  t247 = (v7774 + v7770)
  t248 = (v7776 * v7667)
  t249 = (v7799 - v7472)
  t250 = (v7809 + v7801)
  t251 = (v7821 + v7829)
  t252 = (v7841 * v7843)
  t253 = (v7849 * v7843)
  t254 = (v7855 * v7851)
  t255 = (v7857 + v7845)
  t256 = (v7869 * v7843)
  t257 = (v7875 * v7851)
  t258 = (v7877 + v7871)
  t259 = (v7891 + v7881)
  t260 = (v7861 + v7907)
  t261 = (v7881 - v7907)
  t262 = (v7919 * v7927)
  t263 = (v7934 + v7911)
  t264 = (v8691 * v8693)
  t265 = (v8699 * v8693)
  t266 = (v8693 * v8705)
  t267 = (v8711 * v8707)
  t268 = (v8713 + v8695)
  t269 = (v8725 * v8707)
  t270 = (v8727 + v8701)
  t271 = (v8741 | v8748)
  t272 = (v8750 * v8731)
  t273 = (v8757 + v8717)
  t274 = zext<?>(v8853)
  t275 = concat(extract<63:8>(v8854), ((v4086 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v8864)
  t277 = (v8961 + v6511)
  t278 = (v8963 * v8705)
  t279 = (v8975 - v8971)
  t280 = (v8985 + v8977)
  t281 = (v8987 * v8748)
  t282 = (v8999 - v8971)
  t283 = (v9001 - v8995)
  t284 = (v9019 + v9017)
  t285 = (v8971 + v5107)
  t286 = (v9029 + v8995)
  t287 = (v9045 + v9037)
  t288 = (v9080 * v8705)
  t289 = (v9086 * v8705)
  t290 = (v9092 + v9088)
  t291 = (v9088 - v9102)
  t292 = (v9114 + v9106)
  t293 = (v9116 * v8748)
  t294 = (v9106 - v9124)
  t295 = (v9136 + v9128)
  t296 = (v9158 + v9150)
  t297 = (v9180 + v9172)
  t298 = (v9202 + v9194)
  t299 = (v9082 + v5133)
  t300 = (v9216 + v9102)
  t301 = (v9224 + v9124)
  t302 = (v9272 + v9264)
  t303 = (v9274 + v8484)
  t304 = (v9504 * v9502)
  t305 = (v9510 >> 0x20)
  t306 = (v9519 >> 0x3c)
  t307 = (v9512 >> (zext<64>(extract<7:0>(v9521)) & 0x3f))
  t308 = (v9528 ^ v9506)
  t309 = (v9535 * v9502)
  t310 = (v9542 ^ v9500)
  t311 = (0x168 + v9498)
  t312 = (v9555 * v9546)
  t313 = (v9561 ^ v9500)
  t314 = (v9563 ^ v9557)
  t315 = (v9577 & v9570)
  t316 = (v9570 >> 0x32)
  t317 = (v9593 * v9546)
  t318 = (v9599 - v9595)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2247)
  t376 = extract<55:48>(v2247)
  t377 = extract<47:40>(v2247)
  t378 = extract<39:32>(v2247)
  t379 = extract<31:24>(v2247)
  t380 = extract<23:16>(v2247)
  t381 = extract<15:8>(v2247)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2875)
  t404 = extract<55:48>(v2875)
  t405 = extract<47:40>(v2875)
  t406 = extract<39:32>(v2875)
  t407 = extract<31:24>(v2875)
  t408 = extract<23:16>(v2875)
  t409 = extract<15:8>(v2875)
  t410 = extract<63:56>(v2873)
  t411 = extract<55:48>(v2873)
  t412 = extract<47:40>(v2873)
  t413 = extract<39:32>(v2873)
  t414 = extract<31:24>(v2873)
  t415 = extract<23:16>(v2873)
  t416 = extract<15:8>(v2873)
  t417 = extract<63:56>(v2979)
  t418 = extract<55:48>(v2979)
  t419 = extract<47:40>(v2979)
  t420 = extract<39:32>(v2979)
  t421 = extract<31:24>(v2979)
  t422 = extract<23:16>(v2979)
  t423 = extract<15:8>(v2979)
  t424 = extract<63:56>(v3400)
  t425 = extract<55:48>(v3400)
  t426 = extract<47:40>(v3400)
  t427 = extract<39:32>(v3400)
  t428 = extract<31:24>(v3400)
  t429 = extract<23:16>(v3400)
  t430 = extract<15:8>(v3400)
  t431 = extract<63:56>(v3429)
  t432 = extract<55:48>(v3429)
  t433 = extract<47:40>(v3429)
  t434 = extract<39:32>(v3429)
  t435 = extract<31:24>(v3429)
  t436 = extract<23:16>(v3429)
  t437 = extract<15:8>(v3429)
  t438 = extract<63:56>(v3767)
  t439 = extract<55:48>(v3767)
  t440 = extract<47:40>(v3767)
  t441 = extract<39:32>(v3767)
  t442 = extract<31:24>(v3767)
  t443 = extract<23:16>(v3767)
  t444 = extract<15:8>(v3767)
  t445 = extract<63:56>(v3474)
  t446 = extract<55:48>(v3474)
  t447 = extract<47:40>(v3474)
  t448 = extract<39:32>(v3474)
  t449 = extract<31:24>(v3474)
  t450 = extract<23:16>(v3474)
  t451 = extract<15:8>(v3474)
  t452 = extract<31:0>(v4088)
  t453 = ((v4086 == 1) ? 0x1 : 0x0)
  t454 = ((v4086 == 0) ? 0x1 : 0x0)
  t455 = (v4067 - v4104)
  t456 = (v4058 - v4143)
  t457 = extract<63:56>(v3631)
  t458 = extract<55:48>(v3631)
  t459 = extract<47:40>(v3631)
  t460 = extract<39:32>(v3631)
  t461 = extract<31:24>(v3631)
  t462 = extract<23:16>(v3631)
  t463 = extract<15:8>(v3631)
  t464 = (extract<31:0>(v4180) & extract<31:0>(v4254))
  t465 = extract<63:56>(v4308)
  t466 = extract<55:48>(v4308)
  t467 = extract<47:40>(v4308)
  t468 = extract<39:32>(v4308)
  t469 = extract<31:24>(v4307)
  t470 = extract<23:16>(v4307)
  t471 = extract<15:8>(v4307)
  t472 = extract<63:56>(v4065)
  t473 = extract<55:48>(v4065)
  t474 = extract<47:40>(v4065)
  t475 = extract<39:32>(v4065)
  t476 = extract<31:24>(v4065)
  t477 = extract<23:16>(v4065)
  t478 = extract<15:8>(v4065)
  t479 = extract<63:56>(v4366)
  t480 = extract<55:48>(v4366)
  t481 = extract<47:40>(v4366)
  t482 = extract<39:32>(v4366)
  t483 = extract<31:24>(v4366)
  t484 = extract<23:16>(v4366)
  t485 = extract<15:8>(v4366)
  t486 = extract<63:56>(v4462)
  t487 = extract<55:48>(v4462)
  t488 = extract<47:40>(v4462)
  t489 = extract<39:32>(v4462)
  t490 = extract<31:24>(v4462)
  t491 = extract<23:16>(v4462)
  t492 = extract<15:8>(v4462)
  t493 = (0x1 & v4307)
  t494 = extract<63:56>(v4613)
  t495 = extract<55:48>(v4613)
  t496 = extract<47:40>(v4613)
  t497 = extract<39:32>(v4613)
  t498 = extract<31:24>(v4612)
  t499 = extract<23:16>(v4612)
  t500 = extract<15:8>(v4612)
  t501 = extract<63:56>(v5075)
  t502 = extract<55:48>(v5075)
  t503 = extract<47:40>(v5075)
  t504 = extract<39:32>(v5075)
  t505 = extract<31:24>(v5075)
  t506 = extract<23:16>(v5075)
  t507 = extract<15:8>(v5075)
  t508 = extract<63:56>(v5092)
  t509 = extract<55:48>(v5092)
  t510 = extract<47:40>(v5092)
  t511 = extract<39:32>(v5092)
  t512 = extract<31:24>(v5092)
  t513 = extract<23:16>(v5092)
  t514 = extract<15:8>(v5092)
  t515 = extract<63:56>(v5120)
  t516 = extract<55:48>(v5120)
  t517 = extract<47:40>(v5120)
  t518 = extract<39:32>(v5120)
  t519 = extract<31:24>(v5120)
  t520 = extract<23:16>(v5120)
  t521 = extract<15:8>(v5120)
  t522 = extract<63:56>(v5135)
  t523 = extract<55:48>(v5135)
  t524 = extract<47:40>(v5135)
  t525 = extract<39:32>(v5135)
  t526 = extract<31:24>(v5135)
  t527 = extract<23:16>(v5135)
  t528 = extract<15:8>(v5135)
  t529 = extract<63:56>(v5148)
  t530 = extract<55:48>(v5148)
  t531 = extract<47:40>(v5148)
  t532 = extract<39:32>(v5148)
  t533 = extract<31:24>(v5148)
  t534 = extract<23:16>(v5148)
  t535 = extract<15:8>(v5148)
  t536 = extract<63:56>(v5161)
  t537 = extract<55:48>(v5161)
  t538 = extract<47:40>(v5161)
  t539 = extract<39:32>(v5161)
  t540 = extract<31:24>(v5161)
  t541 = extract<23:16>(v5161)
  t542 = extract<15:8>(v5161)
  t543 = extract<63:56>(v5187)
  t544 = extract<55:48>(v5187)
  t545 = extract<47:40>(v5187)
  t546 = extract<39:32>(v5187)
  t547 = extract<31:24>(v5187)
  t548 = extract<23:16>(v5187)
  t549 = extract<15:8>(v5187)
  t550 = extract<63:56>(v6343)
  t551 = extract<55:48>(v6343)
  t552 = extract<47:40>(v6343)
  t553 = extract<39:32>(v6343)
  t554 = extract<31:24>(v6343)
  t555 = extract<23:16>(v6343)
  t556 = extract<15:8>(v6343)
  t557 = extract<63:56>(v6511)
  t558 = extract<55:48>(v6511)
  t559 = extract<47:40>(v6511)
  t560 = extract<39:32>(v6511)
  t561 = extract<31:24>(v6511)
  t562 = extract<23:16>(v6511)
  t563 = extract<15:8>(v6511)
  t564 = (extract<31:0>(v6557) & extract<31:0>(v6555))
  t565 = extract<63:56>(v6618)
  t566 = extract<55:48>(v6618)
  t567 = extract<47:40>(v6618)
  t568 = extract<39:32>(v6618)
  t569 = extract<31:24>(v6618)
  t570 = extract<23:16>(v6618)
  t571 = extract<15:8>(v6618)
  t572 = extract<63:56>(v6977)
  t573 = extract<55:48>(v6977)
  t574 = extract<47:40>(v6977)
  t575 = extract<39:32>(v6977)
  t576 = extract<31:24>(v6977)
  t577 = extract<23:16>(v6977)
  t578 = extract<15:8>(v6977)
  t579 = extract<63:56>(v6640)
  t580 = extract<55:48>(v6640)
  t581 = extract<47:40>(v6640)
  t582 = extract<39:32>(v6640)
  t583 = extract<31:24>(v6559)
  t584 = extract<23:16>(v6559)
  t585 = extract<15:8>(v6559)
  t586 = extract<63:56>(v7176)
  t587 = extract<55:48>(v7176)
  t588 = extract<47:40>(v7176)
  t589 = extract<39:32>(v7176)
  t590 = extract<31:24>(v7176)
  t591 = extract<23:16>(v7176)
  t592 = extract<15:8>(v7176)
  t593 = extract<63:56>(v7334)
  t594 = extract<55:48>(v7334)
  t595 = extract<47:40>(v7334)
  t596 = extract<39:32>(v7334)
  t597 = extract<31:24>(v7334)
  t598 = extract<23:16>(v7334)
  t599 = extract<15:8>(v7334)
  t600 = (((0x1 & ((v4086 == 0) ? 0x1 : 0x0)) | 0x1) & 0x13)
  t601 = zext<?>(v7633)
  t602 = extract<63:56>(v7708)
  t603 = extract<55:48>(v7708)
  t604 = extract<47:40>(v7708)
  t605 = extract<39:32>(v7708)
  t606 = extract<31:24>(v7708)
  t607 = extract<23:16>(v7708)
  t608 = extract<15:8>(v7708)
  t609 = extract<63:56>(v7784)
  t610 = extract<55:48>(v7784)
  t611 = extract<47:40>(v7784)
  t612 = extract<39:32>(v7784)
  t613 = extract<31:24>(v7784)
  t614 = extract<23:16>(v7784)
  t615 = extract<15:8>(v7784)
  t616 = extract<63:56>(v7946)
  t617 = extract<55:48>(v7946)
  t618 = extract<47:40>(v7946)
  t619 = extract<39:32>(v7946)
  t620 = extract<31:24>(v7946)
  t621 = extract<23:16>(v7946)
  t622 = extract<15:8>(v7946)
  t623 = extract<63:56>(v8484)
  t624 = extract<55:48>(v8484)
  t625 = extract<47:40>(v8484)
  t626 = extract<39:32>(v8484)
  t627 = extract<31:24>(v8484)
  t628 = extract<23:16>(v8484)
  t629 = extract<15:8>(v8484)
  t630 = extract<63:56>(v8497)
  t631 = extract<55:48>(v8497)
  t632 = extract<47:40>(v8497)
  t633 = extract<39:32>(v8497)
  t634 = extract<31:24>(v8497)
  t635 = extract<23:16>(v8497)
  t636 = extract<15:8>(v8497)
  t637 = extract<63:56>(v8510)
  t638 = extract<55:48>(v8510)
  t639 = extract<47:40>(v8510)
  t640 = extract<39:32>(v8510)
  t641 = extract<31:24>(v8510)
  t642 = extract<23:16>(v8510)
  t643 = extract<15:8>(v8510)
  t644 = extract<63:56>(v7559)
  t645 = extract<55:48>(v7559)
  t646 = extract<47:40>(v7559)
  t647 = extract<39:32>(v7559)
  t648 = extract<31:24>(v7559)
  t649 = extract<23:16>(v7559)
  t650 = extract<15:8>(v7559)
  t651 = extract<63:56>(v8534)
  t652 = extract<55:48>(v8534)
  t653 = extract<47:40>(v8534)
  t654 = extract<39:32>(v8534)
  t655 = extract<31:24>(v8534)
  t656 = extract<23:16>(v8534)
  t657 = extract<15:8>(v8534)
  t658 = extract<63:56>(v8547)
  t659 = extract<55:48>(v8547)
  t660 = extract<47:40>(v8547)
  t661 = extract<39:32>(v8547)
  t662 = extract<31:24>(v8547)
  t663 = extract<23:16>(v8547)
  t664 = extract<15:8>(v8547)
  t665 = extract<63:56>(v8560)
  t666 = extract<55:48>(v8560)
  t667 = extract<47:40>(v8560)
  t668 = extract<39:32>(v8560)
  t669 = extract<31:24>(v8560)
  t670 = extract<23:16>(v8560)
  t671 = extract<15:8>(v8560)
  t672 = extract<63:56>(v7833)
  t673 = extract<55:48>(v7833)
  t674 = extract<47:40>(v7833)
  t675 = extract<39:32>(v7833)
  t676 = extract<31:24>(v7833)
  t677 = extract<23:16>(v7833)
  t678 = extract<15:8>(v7833)
  t679 = extract<63:56>(v7938)
  t680 = extract<55:48>(v7938)
  t681 = extract<47:40>(v7938)
  t682 = extract<39:32>(v7938)
  t683 = extract<31:24>(v7938)
  t684 = extract<23:16>(v7938)
  t685 = extract<15:8>(v7938)
  t686 = extract<63:56>(v8595)
  t687 = extract<55:48>(v8595)
  t688 = extract<47:40>(v8595)
  t689 = extract<39:32>(v8595)
  t690 = extract<31:24>(v8595)
  t691 = extract<23:16>(v8595)
  t692 = extract<15:8>(v8595)
  t693 = extract<63:56>(v8608)
  t694 = extract<55:48>(v8608)
  t695 = extract<47:40>(v8608)
  t696 = extract<39:32>(v8608)
  t697 = extract<31:24>(v8608)
  t698 = extract<23:16>(v8608)
  t699 = extract<15:8>(v8608)
  t700 = extract<63:56>(v8761)
  t701 = extract<55:48>(v8761)
  t702 = extract<47:40>(v8761)
  t703 = extract<39:32>(v8761)
  t704 = extract<31:24>(v8761)
  t705 = extract<23:16>(v8761)
  t706 = extract<15:8>(v8761)
  t707 = zext<?>(v8863)
  t708 = extract<63:56>(v9061)
  t709 = extract<55:48>(v9061)
  t710 = extract<47:40>(v9061)
  t711 = extract<39:32>(v9061)
  t712 = extract<31:24>(v9061)
  t713 = extract<23:16>(v9061)
  t714 = extract<15:8>(v9061)
  t715 = extract<63:56>(v9338)
  t716 = extract<55:48>(v9338)
  t717 = extract<47:40>(v9338)
  t718 = extract<39:32>(v9338)
  t719 = extract<31:24>(v9338)
  t720 = extract<23:16>(v9338)
  t721 = extract<15:8>(v9338)
  t722 = extract<63:56>(v9342)
  t723 = extract<55:48>(v9342)
  t724 = extract<47:40>(v9342)
  t725 = extract<39:32>(v9342)
  t726 = extract<31:24>(v9342)
  t727 = extract<23:16>(v9342)
  t728 = extract<15:8>(v9342)
  t729 = extract<63:56>(v9362)
  t730 = extract<55:48>(v9362)
  t731 = extract<47:40>(v9362)
  t732 = extract<39:32>(v9362)
  t733 = extract<31:24>(v9362)
  t734 = extract<23:16>(v9362)
  t735 = extract<15:8>(v9362)
  t736 = extract<63:56>(v9358)
  t737 = extract<55:48>(v9358)
  t738 = extract<47:40>(v9358)
  t739 = extract<39:32>(v9358)
  t740 = extract<31:24>(v9358)
  t741 = extract<23:16>(v9358)
  t742 = extract<15:8>(v9358)
  t743 = extract<63:56>(v9316)
  t744 = extract<55:48>(v9316)
  t745 = extract<47:40>(v9316)
  t746 = extract<39:32>(v9316)
  t747 = extract<31:24>(v9316)
  t748 = extract<23:16>(v9316)
  t749 = extract<15:8>(v9316)
  t750 = extract<63:56>(v9372)
  t751 = extract<55:48>(v9372)
  t752 = extract<47:40>(v9372)
  t753 = extract<39:32>(v9372)
  t754 = extract<31:24>(v9372)
  t755 = extract<23:16>(v9372)
  t756 = extract<15:8>(v9372)
  t757 = extract<63:56>(v9350)
  t758 = extract<55:48>(v9350)
  t759 = extract<47:40>(v9350)
  t760 = extract<39:32>(v9350)
  t761 = extract<31:24>(v9350)
  t762 = extract<23:16>(v9350)
  t763 = extract<15:8>(v9350)
  t764 = extract<7:0>(v9601)
  t765 = (0x2 * extract<7:0>(v9601))
  t766 = (0x3 * extract<7:0>(v9601))
  t767 = (0x4 * extract<7:0>(v9601))
  t768 = (0x5 * extract<7:0>(v9601))
  t769 = (0x6 * extract<7:0>(v9601))
  t770 = (0x7 * extract<7:0>(v9601))
  t771 = (0x8 * extract<7:0>(v9601))
  t772 = (0x9 * extract<7:0>(v9601))
  t773 = (0xa * extract<7:0>(v9601))
  t774 = (0xb * extract<7:0>(v9601))
  t775 = (0xc * extract<7:0>(v9601))
  t776 = (0xd * extract<7:0>(v9601))
  t777 = (0xe * extract<7:0>(v9601))
  t778 = (0xf * extract<7:0>(v9601))
  t779 = (0x10 * extract<7:0>(v9601))
  t780 = (0x11 * extract<7:0>(v9601))
  t781 = (0x12 * extract<7:0>(v9601))
  t782 = (0x13 * extract<7:0>(v9601))
  t783 = (0x14 * extract<7:0>(v9601))
  t784 = (0x15 * extract<7:0>(v9601))
  t785 = (0x16 * extract<7:0>(v9601))
  t786 = (0x17 * extract<7:0>(v9601))
  t787 = (0x18 * extract<7:0>(v9601))
  t788 = (0x19 * extract<7:0>(v9601))
  t789 = (0x1a * extract<7:0>(v9601))
  t790 = (0x1b * extract<7:0>(v9601))
  t791 = (0x1c * extract<7:0>(v9601))
  t792 = (0x1d * extract<7:0>(v9601))
  t793 = (0x1e * extract<7:0>(v9601))
  t794 = (0x1f * extract<7:0>(v9601))
  t795 = (0x20 * extract<7:0>(v9601))
  t796 = (0x21 * extract<7:0>(v9601))
  t797 = (0x22 * extract<7:0>(v9601))
  t798 = (0x23 * extract<7:0>(v9601))
  t799 = (0x24 * extract<7:0>(v9601))
  t800 = (0x25 * extract<7:0>(v9601))
  t801 = (0x26 * extract<7:0>(v9601))
  t802 = (0x27 * extract<7:0>(v9601))
  t803 = (0x28 * extract<7:0>(v9601))
  t804 = (0x29 * extract<7:0>(v9601))
  t805 = (0x2a * extract<7:0>(v9601))
  t806 = (0x2b * extract<7:0>(v9601))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180226574: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804576bb: mov rbp, rsp
    rbp = v2770;

    // 0x1804576c5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1804576cd: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1804576d5: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1804576ea: mov rsi, rax
    rsi = v2800;

    // 0x180457718: mov rdi, rcx
    rdi = v2856;

    // 0x180457726: mov rcx, rdx
    rcx = v2792;

    // 0x180457729: sub rax, rdx
    rax = t1;

    // 0x180457730: sub rax, rsi
    rax = t2;

    // 0x18045773d: add rdx, rax
    rdx = t3;

    // 0x180457740: imul rdx, rdi
    rdx = v2904;

    // 0x180457744: add rsi, rcx
    rsi = t4;

    // 0x180457747: mov r8, rsi
    r8 = v2916;

    // 0x18045774a: mov r10, rcx
    r10 = v2873;

    // 0x18045775b: mov rsi, r11
    rsi = v2794;

    // 0x18045775e: xor rsi, rax
    rsi = v2939;

    // 0x180457765: mov rcx, rsi
    rcx = v2950;

    // 0x18045776c: mov rdi, rsi
    rdi = v2950;

    // 0x180457776: add r8, rdx
    r8 = t5;

    // 0x18045778e: mov rdx, r11
    rdx = v2794;

    // 0x180457791: xor rdx, rax
    rdx = v3009;

    // 0x180457798: mov rcx, rdx
    rcx = v3020;

    // 0x18045779f: mov rsi, rdx
    rsi = v3020;

    // 0x1804577ca: mov rsi, r11
    rsi = v2794;

    // 0x1804577d1: xor rsi, rdx
    rsi = v3076;

    // 0x1804577d8: mov rcx, rsi
    rcx = v3098;

    // 0x1804577df: mov r8, rsi
    r8 = v3098;

    // 0x1804577e6: shr r8, cl
    r8 = v3113;

    // 0x180457828: mov rdx, r11
    rdx = v2794;

    // 0x18045782b: xor rdx, rax
    rdx = v3201;

    // 0x180457832: mov rcx, rdx
    rcx = v3212;

    // 0x180457839: mov rsi, rdx
    rsi = v3212;

    // 0x1804578c4: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1804578d3: imul rcx, rax
    rcx = t6;

    // 0x1804578d7: add rcx, r10
    rcx = t7;

    // 0x1804578e4: mov rsi, rcx
    rsi = v3417;

    // 0x1804578e7: mov rdx, rcx
    rdx = v3417;

    // 0x1804578ea: xor rsi, rax
    rsi = t8;

    // 0x1804578ed: imul rsi, rax
    rsi = t9;

    // 0x1804578f1: mov rcx, rsi
    rcx = v3438;

    // 0x1804578f4: shr rcx, 0x3c
    rcx = t10;

    // 0x1804578f8: mov rdi, rsi
    rdi = v3438;

    // 0x1804578fb: shr rdi, 0x20
    rdi = t11;

    // 0x1804578ff: shr rdi, cl
    rdi = t12;

    // 0x180457902: xor rdi, rsi
    rdi = t13;

    // 0x180457905: imul rdi, rax
    rdi = t14;

    // 0x180457913: mov r8, rdx
    r8 = v3429;

    // 0x180457916: xor r8, rax
    r8 = t15;

    // 0x180457919: imul r8, rax
    r8 = t16;

    // 0x18045791d: mov rcx, r8
    rcx = v3489;

    // 0x180457920: shr rcx, 0x3c
    rcx = t17;

    // 0x180457924: mov rsi, r8
    rsi = v3489;

    // 0x180457927: shr rsi, 0x20
    rsi = t18;

    // 0x18045792b: shr rsi, cl
    rsi = t19;

    // 0x18045792e: xor rsi, r8
    rsi = t20;

    // 0x18045793b: mov r11, rdx
    r11 = v3429;

    // 0x180457945: xor r11, r9
    r11 = t21;

    // 0x180457948: imul r11, r9
    r11 = t22;

    // 0x18045794c: mov rcx, r11
    rcx = v3547;

    // 0x18045794f: shr rcx, 0x3c
    rcx = t23;

    // 0x180457953: mov r8, r11
    r8 = v3547;

    // 0x180457956: shr r8, 0x20
    r8 = t24;

    // 0x18045795a: shr r8, cl
    r8 = t25;

    // 0x18045795d: imul rsi, rax
    rsi = t26;

    // 0x180457961: xor r8, r11
    r8 = t27;

    // 0x180457964: imul r8, r9
    r8 = t28;

    // 0x180457972: mov r11, rdx
    r11 = v3429;

    // 0x180457975: xor r11, rax
    r11 = t29;

    // 0x180457978: imul r11, rax
    r11 = t30;

    // 0x18045797c: mov rcx, r11
    rcx = v3602;

    // 0x18045797f: shr rcx, 0x3c
    rcx = t31;

    // 0x180457983: mov rbx, r11
    rbx = v3602;

    // 0x180457986: shr rbx, 0x20
    rbx = t32;

    // 0x18045798a: shr rbx, cl
    rbx = t33;

    // 0x18045798d: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x18045799c: mov r9, r12
    r9 = v2673;

    // 0x1804579a6: mov r12, r14
    r12 = v3631;

    // 0x1804579a9: xor r12, r15
    r12 = t34;

    // 0x1804579ac: imul r12, r15
    r12 = t35;

    // 0x1804579b0: mov rcx, r12
    rcx = v3657;

    // 0x1804579b3: shr rcx, 0x3c
    rcx = t36;

    // 0x1804579b7: mov rdx, r12
    rdx = v3657;

    // 0x1804579ba: shr rdx, 0x20
    rdx = t37;

    // 0x1804579be: shr rdx, cl
    rdx = t38;

    // 0x1804579c1: xor rbx, r11
    rbx = t39;

    // 0x1804579c4: imul rbx, rax
    rbx = t40;

    // 0x1804579c8: xor rdx, r12
    rdx = t41;

    // 0x1804579cb: imul rdx, r15
    rdx = t42;

    // 0x1804579cf: mov r10, rdx
    r10 = v3704;

    // 0x1804579dc: mov r15, r14
    r15 = v3631;

    // 0x1804579df: xor r15, rax
    r15 = t43;

    // 0x1804579e2: imul r15, rax
    r15 = t44;

    // 0x1804579e6: mov rcx, r15
    rcx = v3721;

    // 0x1804579e9: shr rcx, 0x3c
    rcx = t45;

    // 0x1804579ed: mov r11, r15
    r11 = v3721;

    // 0x1804579f0: shr r11, 0x20
    r11 = t46;

    // 0x1804579f4: shr r11, cl
    r11 = t47;

    // 0x1804579f7: xor r11, r15
    r11 = t48;

    // 0x1804579fa: imul r11, rax
    r11 = t49;

    // 0x1804579fe: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x180457a0f: mov r12, rax
    r12 = v3761;

    // 0x180457a12: mov r9, rax
    r9 = v3761;

    // 0x180457a15: xor r12, r15
    r12 = t50;

    // 0x180457a18: imul r12, r15
    r12 = t51;

    // 0x180457a1c: mov rcx, r12
    rcx = v3776;

    // 0x180457a1f: shr rcx, 0x3c
    rcx = t52;

    // 0x180457a23: mov rdx, r12
    rdx = v3776;

    // 0x180457a26: shr rdx, 0x20
    rdx = t53;

    // 0x180457a2a: shr rdx, cl
    rdx = t54;

    // 0x180457a2d: xor rdx, r12
    rdx = t55;

    // 0x180457a3a: xor rax, r13
    rax = t56;

    // 0x180457a3d: imul rax, r13
    rax = t57;

    // 0x180457a41: mov rcx, rax
    rcx = v3821;

    // 0x180457a44: shr rcx, 0x3c
    rcx = t58;

    // 0x180457a48: mov r12, rax
    r12 = v3821;

    // 0x180457a4b: shr r12, 0x20
    r12 = t59;

    // 0x180457a4f: shr r12, cl
    r12 = t60;

    // 0x180457a52: imul rdx, r15
    rdx = t61;

    // 0x180457a56: xor r12, rax
    r12 = t62;

    // 0x180457a59: imul r12, r13
    r12 = t63;

    // 0x180457a5d: xor r12, rdx
    r12 = t64;

    // 0x180457a6a: mov r15, r9
    r15 = v3767;

    // 0x180457a74: xor r15, rax
    r15 = t65;

    // 0x180457a77: imul r15, rax
    r15 = t66;

    // 0x180457a7b: mov rcx, r15
    rcx = v3894;

    // 0x180457a7e: shr rcx, 0x3c
    rcx = t67;

    // 0x180457a82: mov r13, r15
    r13 = v3894;

    // 0x180457a85: shr r13, 0x20
    r13 = t68;

    // 0x180457a89: shr r13, cl
    r13 = t69;

    // 0x180457a96: xor rcx, r12
    rcx = t70;

    // 0x180457a99: xor r13, r15
    r13 = t71;

    // 0x180457a9c: imul r13, rax
    r13 = t72;

    // 0x180457aa0: xor r13, rdx
    r13 = t73;

    // 0x180457aad: xor r15, r13
    r15 = t74;

    // 0x180457ab0: or r15, rcx
    r15 = t75;

    // 0x180457abd: mov r12, r9
    r12 = v3767;

    // 0x180457ac0: xor r12, rax
    r12 = t76;

    // 0x180457ac3: imul r12, rax
    r12 = t77;

    // 0x180457ac7: mov rcx, r12
    rcx = v3977;

    // 0x180457aca: shr rcx, 0x3c
    rcx = t78;

    // 0x180457ace: mov r13, r12
    r13 = v3977;

    // 0x180457ad1: shr r13, 0x20
    r13 = t79;

    // 0x180457ad5: shr r13, cl
    r13 = t80;

    // 0x180457ad8: xor r13, r12
    r13 = t81;

    // 0x180457adb: imul r13, rax
    r13 = t82;

    // 0x180457adf: xor r13, rdx
    r13 = t83;

    // 0x180457aec: xor rax, r13
    rax = t84;

    // 0x180457af6: xor rsi, rdi
    rsi = t85;

    // 0x180457af9: xor r8, rdi
    r8 = t86;

    // 0x180457afc: xor rbx, rdi
    rbx = t87;

    // 0x180457aff: mov r9, r10
    r9 = v3708;

    // 0x180457b02: xor r11, r10
    r11 = t88;

    // 0x180457b07: or rax, r15
    rax = t89;

    // 0x180457b0a: sete cl
    rcx = t90;

    // 0x180457b0d: mov eax, ecx
    rax = t91;

    // 0x180457b2b: sete dl
    rdx = t92;

    // 0x180457b32: setne r10b
    r10 = t93;

    // 0x180457b47: setne dl
    rdx = t94;

    // 0x180457b51: sete dil
    rdi = t95;

    // 0x180457b61: xor rcx, r8
    rcx = t96;

    // 0x180457b64: setne dl
    rdx = t97;

    // 0x180457b7b: xor rdx, rsi
    rdx = t98;

    // 0x180457b7e: setne r8b
    r8 = t99;

    // 0x180457b8b: or rdx, rcx
    rdx = t100;

    // 0x180457b8e: sete sil
    rsi = t101;

    // 0x180457ba0: mov r8, r14
    r8 = v3631;

    // 0x180457ba3: xor r8, rdx
    r8 = t102;

    // 0x180457ba6: imul r8, rdx
    r8 = t103;

    // 0x180457baa: mov rcx, r8
    rcx = v4278;

    // 0x180457bad: shr rcx, 0x3c
    rcx = t104;

    // 0x180457bb1: mov rbx, r8
    rbx = v4278;

    // 0x180457bb4: shr rbx, 0x20
    rbx = t105;

    // 0x180457bb8: shr rbx, cl
    rbx = t106;

    // 0x180457bbb: and edi, esi
    rdi = t107;

    // 0x180457bbd: mov r11, rdi
    r11 = v4308;

    // 0x180457bc4: xor rbx, r8
    rbx = t108;

    // 0x180457bc7: imul rbx, rdx
    rbx = t109;

    // 0x180457bd2: xor rbx, r9
    rbx = t110;

    // 0x180457be1: xor rcx, rbx
    rcx = t111;

    // 0x180457beb: setne dl
    rdx = t112;

    // 0x180457bfc: xor r14, rdx
    r14 = t113;

    // 0x180457bff: imul r14, rdx
    r14 = t114;

    // 0x180457c03: mov rcx, r14
    rcx = v4406;

    // 0x180457c06: shr rcx, 0x3c
    rcx = t115;

    // 0x180457c0a: mov r15, r14
    r15 = v4406;

    // 0x180457c0d: shr r15, 0x20
    r15 = t116;

    // 0x180457c11: shr r15, cl
    r15 = t117;

    // 0x180457c14: xor r15, r14
    r15 = t118;

    // 0x180457c17: imul r15, rdx
    r15 = t119;

    // 0x180457c1b: xor r15, r9
    r15 = t120;

    // 0x180457c2a: xor rcx, r15
    rcx = t121;

    // 0x180457c34: setne bl
    rbx = t122;

    // 0x180457c41: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2794;

    // 0x180457c45: mov r12, rdi
    r12 = v4484;

    // 0x180457c48: xor r12, r15
    r12 = v4482;

    // 0x180457c4f: mov rcx, r12
    rcx = v4495;

    // 0x180457c56: mov r13, r12
    r13 = v4495;

    // 0x180457c6a: mov rsi, rdi
    rsi = v4484;

    // 0x180457c6d: xor rsi, rdx
    rsi = v4524;

    // 0x180457c74: mov rcx, rsi
    rcx = v4535;

    // 0x180457c7b: mov r8, rsi
    r8 = v4535;

    // 0x180457c93: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2796;

    // 0x180457c99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2856;

    // 0x180457ca5: and edx, r11d
    rdx = t123;

    // 0x180457caf: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3368;

    // 0x180457cbc: mov r14d, eax
    r14 = t91;

    // 0x180457cbf: or r14d, dword ptr [rbp - 0x10]
    r14 = t91;

    // 0x180457cd0: mov r9, qword ptr [rbp - 0x78]
    r9 = v3338;

    // 0x180457cff: mov rsi, rdi
    rsi = v4484;

    // 0x180457d02: xor rsi, rdx
    rsi = v4717;

    // 0x180457d09: mov rcx, rsi
    rcx = v4728;

    // 0x180457d10: mov r13, rsi
    r13 = v4728;

    // 0x180457d24: mov rdx, r8
    rdx = v4582;

    // 0x180457d3b: sete al
    rax = t124;

    // 0x180457d4b: xor rdi, r8
    rdi = v4804;

    // 0x180457d52: mov rcx, rdi
    rcx = v4813;

    // 0x180457d59: mov r13, rdi
    r13 = v4813;

    // 0x180457d8d: or rbx, qword ptr [rbp - 0x28]
    rbx = t125;

    // 0x180457d91: or r10, rbx
    r10 = t126;

    // 0x180457da0: or r14, rcx
    r14 = v4918;

    // 0x180457dc0: mov rsi, rdx
    rsi = v4954;

    // 0x180457dc3: or rsi, rcx
    rsi = v4967;

    // 0x180457dcd: mov rcx, rsi
    rcx = v4982;

    // 0x180457dd0: or rcx, qword ptr [rbp - 0x68]
    rcx = v4592;

    // 0x180457ddb: or r10, rcx
    r10 = t127;

    // 0x180457dde: or r10, r14
    r10 = v5020;

    // 0x180457de1: or r10, qword ptr [rbp - 0xa0]
    r10 = t128;

    // 0x180457df2: imul rcx, r10
    rcx = t129;

    // 0x180457e00: add rdx, rcx
    rdx = t130;

    // 0x180457e0d: imul rcx, r10
    rcx = t131;

    // 0x180457e1b: add rsi, rcx
    rsi = t132;

    // 0x180457e1e: mov rax, qword ptr [rbp - 0x100]
    rax = v2673;

    // 0x180457e25: imul rdx, qword ptr [rax + 0x120]
    rdx = t133;

    // 0x180457e3b: imul rsi, qword ptr [rax + 0x138]
    rsi = t134;

    // 0x180457e4a: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180457e54: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180457e5f: mov r12, qword ptr [rax + 0x50]
    r12 = v2234;

    // 0x180457e63: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180457e6b: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180457e79: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x180457e84: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2398;

    // 0x180457e8f: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180457ec3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2979;

    // 0x180457ed5: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x180457ee3: mov rax, rcx
    rax = v5260;

    // 0x180457efa: mov r11, qword ptr [rbp - 0x10]
    r11 = v3292;

    // 0x180457f16: mov r8, r9
    r8 = v5307;

    // 0x180457f27: mov r13, r12
    r13 = v5133;

    // 0x180457f30: sub rbx, rdx
    rbx = v5334;

    // 0x180457f3d: add rdi, rdx
    rdi = v5350;

    // 0x180457f40: or r8, qword ptr [rbp - 0x78]
    r8 = v5309;

    // 0x180457f44: imul rbx, r8
    rbx = v5342;

    // 0x180457f66: mov rdi, rcx
    rdi = v5260;

    // 0x180457f69: mov r10, qword ptr [rbp - 0x18]
    r10 = v5174;

    // 0x180457f92: sub rsi, r12
    rsi = v5447;

    // 0x180457f98: add rdx, r12
    rdx = v5463;

    // 0x180457f9b: imul rsi, r8
    rsi = v5455;

    // 0x180457fd4: sub rsi, rax
    rsi = v5539;

    // 0x180457fda: add rdx, rax
    rdx = v5559;

    // 0x180457fdd: imul rsi, r8
    rsi = v5551;

    // 0x18045801c: sub rbx, rax
    rbx = v5627;

    // 0x18045801f: imul rbx, r8
    rbx = v5635;

    // 0x18045803a: add rax, rdx
    rax = v5657;

    // 0x180458062: mov r8, qword ptr [rbp - 0x50]
    r8 = v3631;

    // 0x180458066: mov rdx, r8
    rdx = v5738;

    // 0x180458070: sub rdx, r10
    rdx = t135;

    // 0x180458073: mov rsi, rcx
    rsi = v5260;

    // 0x180458076: sub rsi, r8
    rsi = t136;

    // 0x18045807d: add rsi, rdx
    rsi = v5744;

    // 0x180458080: mov rdx, rcx
    rdx = v5260;

    // 0x180458086: mov r11, qword ptr [rbp - 0x48]
    r11 = v4308;

    // 0x18045808a: imul rax, r11
    rax = t137;

    // 0x18045808e: add rax, rdx
    rax = t138;

    // 0x180458091: mov r8, qword ptr [rbp - 0x20]
    r8 = v2856;

    // 0x180458095: imul rax, r8
    rax = v5790;

    // 0x180458099: sub rsi, rax
    rsi = t139;

    // 0x18045809c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3368;

    // 0x1804580a7: add rsi, rax
    rsi = v5800;

    // 0x1804580aa: lea rax, [rsi + rbp]
    rax = t140;

    // 0x1804580ae: add rax, -0xd0
    rax = t141;

    // 0x1804580b4: neg rsi
    rsi = t142;

    // 0x1804580b7: mov r14, qword ptr [rbp - 0x78]
    r14 = v3338;

    // 0x1804580c3: mov rax, rbx
    rax = v5850;

    // 0x1804580c9: imul rax, r11
    rax = t143;

    // 0x1804580cd: add rax, rdx
    rax = t144;

    // 0x1804580d0: imul rax, r8
    rax = v5866;

    // 0x1804580e5: mov r8, rbx
    r8 = v5850;

    // 0x1804580ff: or r8, rsi
    r8 = v5891;

    // 0x180458105: mov rsi, rbx
    rsi = v5850;

    // 0x180458127: or r8, rdx
    r8 = v5991;

    // 0x18045812a: mov rdx, rcx
    rdx = v5260;

    // 0x180458133: mov r12, qword ptr [rbp - 0x10]
    r12 = v3292;

    // 0x18045813b: sub r8, rax
    r8 = t145;

    // 0x18045813e: add r8, rdx
    r8 = v6029;

    // 0x180458145: mov r11, r9
    r11 = v5812;

    // 0x180458148: add r8, rax
    r8 = v5874;

    // 0x18045814b: lea rax, [r8 + rbp]
    rax = t146;

    // 0x18045814f: add rax, -0xd0
    rax = t147;

    // 0x180458155: neg r8
    r8 = t148;

    // 0x180458158: mov r10, r14
    r10 = v5844;

    // 0x180458185: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x18045819e: add rdx, rbx
    rdx = v6148;

    // 0x1804581a1: imul rdx, qword ptr [rbp - 0x48]
    rdx = t149;

    // 0x1804581b6: mov r8, qword ptr [rbp - 0x38]
    r8 = v2873;

    // 0x1804581ba: sub rcx, r8
    rcx = t150;

    // 0x1804581bd: add rcx, rdx
    rcx = t151;

    // 0x1804581e1: add r13, r8
    r13 = t152;

    // 0x1804581e4: mov r12, qword ptr [rbp - 0x18]
    r12 = v5174;

    // 0x1804581e8: mov rdi, r12
    rdi = v6243;

    // 0x1804581eb: sub rdi, r13
    rdi = t153;

    // 0x1804581ee: add rdi, rdx
    rdi = t154;

    // 0x1804581f1: add rdi, rsi
    rdi = v6255;

    // 0x1804581f4: mov r8, qword ptr [rbp - 0x20]
    r8 = v2856;

    // 0x1804581f8: imul rcx, r8
    rcx = v6196;

    // 0x1804581fc: sub rdi, rcx
    rdi = t155;

    // 0x180458209: add rdx, rdi
    rdx = t156;

    // 0x18045820c: add rax, qword ptr [rbp - 0x80]
    rax = t157;

    // 0x180458210: sub rax, rcx
    rax = t158;

    // 0x180458213: add r13, rcx
    r13 = t159;

    // 0x18045821a: sub rax, rdx
    rax = v6303;

    // 0x18045821d: add r13, rdx
    r13 = v6311;

    // 0x180458224: add r13, rax
    r13 = v6331;

    // 0x180458248: imul rdx, r8
    rdx = v6381;

    // 0x180458273: add rax, rcx
    rax = v6437;

    // 0x180458287: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3631;

    // 0x18045828b: xor rdx, rax
    rdx = t160;

    // 0x18045828e: imul rdx, rax
    rdx = t161;

    // 0x180458292: mov rcx, rdx
    rcx = v6471;

    // 0x180458295: shr rcx, 0x3c
    rcx = t162;

    // 0x180458299: mov rsi, rdx
    rsi = v6471;

    // 0x18045829c: shr rsi, 0x20
    rsi = t163;

    // 0x1804582a0: shr rsi, cl
    rsi = t164;

    // 0x1804582a3: xor rsi, rdx
    rsi = t165;

    // 0x1804582a6: imul rsi, rax
    rsi = t166;

    // 0x1804582aa: xor rsi, qword ptr [rbp - 0x128]
    rsi = t167;

    // 0x1804582bf: add rax, rsi
    rax = t168;

    // 0x1804582c4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4462;

    // 0x1804582cb: or rdx, qword ptr [rbp - 0x138]
    rdx = t169;

    // 0x1804582d2: sete cl
    rcx = t170;

    // 0x1804582d5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4128;

    // 0x1804582d9: and esi, ecx
    rsi = t171;

    // 0x1804582e5: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3429;

    // 0x1804582ec: xor rdi, rdx
    rdi = t172;

    // 0x1804582ef: imul rdi, rdx
    rdi = t173;

    // 0x1804582f3: mov rcx, rdi
    rcx = v6578;

    // 0x1804582f6: shr rcx, 0x3c
    rcx = t174;

    // 0x1804582fa: mov r8, rdi
    r8 = v6578;

    // 0x1804582fd: shr r8, 0x20
    r8 = t175;

    // 0x180458301: shr r8, cl
    r8 = t176;

    // 0x180458304: xor r8, rdi
    r8 = t177;

    // 0x180458307: imul r8, rdx
    r8 = t178;

    // 0x18045830b: xor r8, qword ptr [rbp - 0x158]
    r8 = t179;

    // 0x180458316: imul rax, rsi
    rax = t180;

    // 0x18045831a: mov r9, rsi
    r9 = v6560;

    // 0x180458327: sub rdi, rax
    rdi = t181;

    // 0x18045832a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4592;

    // 0x18045832e: imul rdi, rbx
    rdi = v6644;

    // 0x180458332: add rdi, rax
    rdi = t182;

    // 0x180458335: mov rax, r8
    rax = v6618;

    // 0x180458338: sub rax, rdi
    rax = t183;

    // 0x180458345: add rdx, rax
    rdx = t184;

    // 0x180458348: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4613;

    // 0x18045834f: imul rdx, r15
    rdx = t185;

    // 0x18045835d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x180458361: mov rsi, r10
    rsi = v6694;

    // 0x180458364: xor rsi, rax
    rsi = v6692;

    // 0x18045836b: mov rcx, rsi
    rcx = v6705;

    // 0x180458372: mov r8, rsi
    r8 = v6705;

    // 0x18045837c: add rdx, rdi
    rdx = t186;

    // 0x18045839b: sub rax, rdx
    rax = t187;

    // 0x18045839e: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4954;

    // 0x1804583a9: mov rcx, r8
    rcx = v6753;

    // 0x1804583ac: sub rcx, rdx
    rcx = t188;

    // 0x1804583af: sub rcx, rax
    rcx = v6789;

    // 0x1804583bc: add rdi, rcx
    rdi = t189;

    // 0x1804583c9: xor r10, rsi
    r10 = v6815;

    // 0x1804583d0: mov rcx, r10
    rcx = v6824;

    // 0x1804583d7: mov r11, r10
    r11 = v6824;

    // 0x1804583ef: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4651;

    // 0x1804583fe: add rcx, rdx
    rcx = v6734;

    // 0x180458401: sub r11, rdx
    r11 = t190;

    // 0x180458404: sub r11, rax
    r11 = v6887;

    // 0x180458407: sub r11, rdi
    r11 = v6895;

    // 0x180458414: sub rax, rcx
    rax = t191;

    // 0x180458417: mov r10, qword ptr [rbp - 0x98]
    r10 = v4967;

    // 0x180458422: sub r11, rax
    r11 = v6903;

    // 0x18045842f: add rdx, r11
    rdx = t192;

    // 0x180458432: add rcx, qword ptr [rbp - 0xf0]
    rcx = t193;

    // 0x180458439: add rcx, rax
    rcx = v6945;

    // 0x180458446: add rax, rcx
    rax = t194;

    // 0x180458449: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4918;

    // 0x180458454: add rax, rdx
    rax = v6963;

    // 0x18045846c: mov rax, qword ptr [rbp - 0x90]
    rax = v5120;

    // 0x180458473: imul rdi, rax
    rdi = t195;

    // 0x180458477: mov rcx, rbx
    rcx = v6652;

    // 0x18045847a: mov r14, r9
    r14 = v6640;

    // 0x180458481: or rcx, r9
    rcx = t196;

    // 0x180458484: mov r9, r15
    r9 = v6686;

    // 0x180458487: or rcx, r15
    rcx = t197;

    // 0x18045848a: imul rcx, rax
    rcx = t198;

    // 0x18045848e: mov rbx, rax
    rbx = v7000;

    // 0x18045849b: mov rax, rcx
    rax = v7037;

    // 0x18045849e: imul rax, rdx
    rax = t199;

    // 0x1804584a2: add rax, rdi
    rax = t200;

    // 0x1804584a5: imul rcx, rsi
    rcx = t201;

    // 0x1804584ad: imul rsi, rbx
    rsi = t202;

    // 0x1804584bb: mov r15, qword ptr [rbp - 0x40]
    r15 = v2796;

    // 0x1804584c5: add rdi, rsi
    rdi = t203;

    // 0x1804584d2: add rsi, rdi
    rsi = t204;

    // 0x1804584d5: mov rdi, rbx
    rdi = v7041;

    // 0x1804584d8: imul rdi, rdx
    rdi = t205;

    // 0x1804584dc: add rsi, rcx
    rsi = t206;

    // 0x1804584df: add rdi, rcx
    rdi = t207;

    // 0x1804584e2: mov rcx, rdi
    rcx = v7120;

    // 0x1804584e5: mov rdi, r13
    rdi = v6781;

    // 0x1804584ec: add rax, rsi
    rax = v7051;

    // 0x1804584ef: sub rcx, rsi
    rcx = v7128;

    // 0x1804584f2: mov rdx, r11
    rdx = v6971;

    // 0x1804584f5: or rdx, r10
    rdx = v6921;

    // 0x1804584f8: mov rsi, r8
    rsi = v6871;

    // 0x1804584fb: mov r10, r8
    r10 = v6871;

    // 0x1804584fe: or r10, rdx
    r10 = v7154;

    // 0x180458505: add rcx, rax
    rcx = v7136;

    // 0x180458512: mov r12, r15
    r12 = v7071;

    // 0x180458517: mov r11, qword ptr [rbp - 0x28]
    r11 = v5135;

    // 0x18045851b: mov r15, qword ptr [rbp - 0x58]
    r15 = v5161;

    // 0x18045851f: sub r11, r15
    r11 = t208;

    // 0x18045852c: mov rax, qword ptr [rbp - 0x108]
    rax = v2826;

    // 0x180458533: or rax, rbx
    rax = v7231;

    // 0x180458536: or rax, r9
    rax = v7028;

    // 0x180458539: imul rax, r11
    rax = t209;

    // 0x18045853d: mov r13, qword ptr [rbp - 0x60]
    r13 = v2794;

    // 0x180458541: mov rcx, r13
    rcx = v7258;

    // 0x180458544: sub rcx, r15
    rcx = t210;

    // 0x180458547: sub rcx, rax
    rcx = t211;

    // 0x18045854e: mov r8, rdi
    r8 = v7130;

    // 0x180458551: add rcx, rax
    rcx = v7254;

    // 0x180458554: sub r11, rcx
    r11 = t212;

    // 0x18045855b: lea rax, [rcx + r15]
    rax = t213;

    // 0x18045855f: add rax, r11
    rax = v7304;

    // 0x180458562: add r11, rcx
    r11 = v7284;

    // 0x180458565: neg r11
    r11 = t214;

    // 0x18045856c: add r11, rax
    r11 = v7306;

    // 0x180458581: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5148;

    // 0x180458588: imul rcx, rsi
    rcx = t215;

    // 0x18045858c: mov r15, r14
    r15 = v7008;

    // 0x18045858f: imul r15, rsi
    r15 = t216;

    // 0x180458593: mov r14, rsi
    r14 = v7357;

    // 0x1804585a0: mov r11, r15
    r11 = v7365;

    // 0x1804585a3: imul r11, rsi
    r11 = t217;

    // 0x1804585a7: add r11, rcx
    r11 = t218;

    // 0x1804585aa: imul r15, rax
    r15 = t219;

    // 0x1804585b2: imul rax, r14
    rax = t220;

    // 0x1804585b6: imul r14, rsi
    r14 = t221;

    // 0x1804585c7: add rax, r15
    rax = t222;

    // 0x1804585ca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2873;

    // 0x1804585ce: lea rdi, [rsi + rcx]
    rdi = t223;

    // 0x1804585dc: add rdi, rsi
    rdi = t224;

    // 0x1804585df: add rdi, rax
    rdi = t225;

    // 0x1804585e2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4592;

    // 0x1804585e6: imul rdi, rsi
    rdi = v7432;

    // 0x1804585ea: sub r15, rdi
    r15 = t226;

    // 0x1804585ed: add r15, r14
    r15 = t227;

    // 0x1804585f0: add r11, rdi
    r11 = t228;

    // 0x180458600: add rax, r14
    rax = t229;

    // 0x180458603: sub rax, rdi
    rax = t230;

    // 0x180458606: mov rdi, r9
    rdi = v7028;

    // 0x180458609: imul rdi, r15
    rdi = t231;

    // 0x18045860d: add r11, rdi
    r11 = t232;

    // 0x180458610: sub rax, rdi
    rax = t233;

    // 0x180458613: sub r15, rdi
    r15 = t234;

    // 0x180458620: add rax, rdi
    rax = t235;

    // 0x180458627: add r11, rax
    r11 = v7501;

    // 0x18045862a: sub r15, rax
    r15 = v7517;

    // 0x180458631: add r15, r11
    r15 = v7539;

    // 0x180458634: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3400;

    // 0x18045863b: mov r12, r13
    r12 = v7258;

    // 0x18045863e: sub rdi, r13
    rdi = v7567;

    // 0x180458641: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3261;

    // 0x180458652: and al, byte ptr [rbp - 1]
    rax = t236;

    // 0x180458655: mov r10, qword ptr [rbp - 0x150]
    r10 = v5307;

    // 0x18045865c: or al, r10b
    rax = t237;

    // 0x18045865f: mov r13, qword ptr [rbp - 0x10]
    r13 = v7218;

    // 0x18045866a: and al, r13b
    rax = t238;

    // 0x18045866d: movzx eax, al
    rax = t239;

    // 0x180458670: or rax, rdx
    rax = v7635;

    // 0x180458673: imul rax, rdi
    rax = t240;

    // 0x180458677: mov r11, rax
    r11 = v7644;

    // 0x18045867a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5602;

    // 0x18045867e: add rdx, qword ptr [rbp - 0x58]
    rdx = t241;

    // 0x180458682: or rbx, r10
    rbx = v7597;

    // 0x180458685: mov r8, qword ptr [rbp - 0x18]
    r8 = v5174;

    // 0x180458689: sub rdx, r8
    rdx = t242;

    // 0x18045868c: or rbx, qword ptr [rbp - 0x98]
    rbx = v7660;

    // 0x180458693: mov rax, qword ptr [rbp - 0xf8]
    rax = v4936;

    // 0x18045869a: or rbx, rax
    rbx = v7677;

    // 0x18045869d: imul rdx, rbx
    rdx = v7669;

    // 0x1804586a5: add rdx, qword ptr [rbp - 0x140]
    rdx = t243;

    // 0x1804586b0: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4227;

    // 0x1804586b7: or rdi, qword ptr [rbp - 0x190]
    rdi = t244;

    // 0x1804586be: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4167;

    // 0x1804586c5: or rdx, qword ptr [rbp - 0x108]
    rdx = v7736;

    // 0x1804586cc: mov r10, qword ptr [rbp - 0x170]
    r10 = v4982;

    // 0x1804586d3: or r10, rax
    r10 = v7684;

    // 0x1804586d6: or rdx, r10
    rdx = v7738;

    // 0x1804586d9: or rdx, rdi
    rdx = t245;

    // 0x1804586e6: imul rax, rdx
    rax = t246;

    // 0x1804586f4: add rdx, rax
    rdx = t247;

    // 0x1804586f7: imul rdx, r8
    rdx = t248;

    // 0x1804586ff: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5187;

    // 0x180458706: sub rdx, r14
    rdx = t249;

    // 0x180458713: add rax, rdx
    rax = t250;

    // 0x180458723: imul rax, rbx
    rax = v7811;

    // 0x180458727: add r14, rax
    r14 = t251;

    // 0x180458734: mov r8, qword ptr [rbp - 0x38]
    r8 = v2873;

    // 0x180458738: imul rdx, r8
    rdx = t252;

    // 0x18045873c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6640;

    // 0x180458740: imul rdi, r8
    rdi = t253;

    // 0x18045874e: imul rax, rdi
    rax = t254;

    // 0x180458752: add rax, rdx
    rax = t255;

    // 0x18045875f: imul rdx, r8
    rdx = t256;

    // 0x18045876d: imul r13, rdi
    r13 = t257;

    // 0x180458771: add r13, rdx
    r13 = t258;

    // 0x180458781: add rcx, r13
    rcx = t259;

    // 0x180458784: imul rcx, rsi
    rcx = v7899;

    // 0x180458788: add rax, rcx
    rax = t260;

    // 0x18045878b: sub r13, rcx
    r13 = t261;

    // 0x18045878e: or r10, r9
    r10 = v7028;

    // 0x180458791: imul r13, r10
    r13 = t262;

    // 0x180458795: add r13, rax
    r13 = t263;

    // 0x180458798: add r11, r12
    r11 = v7648;

    // 0x18045879f: mov r8, qword ptr [rbp - 0x110]
    r8 = v6083;

    // 0x1804587d1: mov rdx, r8
    rdx = v7965;

    // 0x1804587de: mov rax, r8
    rax = v7965;

    // 0x1804587e1: mov rdi, r8
    rdi = v7965;

    // 0x180458800: mov r12, qword ptr [rbp - 0x80]
    r12 = v6343;

    // 0x180458804: mov r11, qword ptr [rbp - 0x118]
    r11 = v6441;

    // 0x18045882e: mov r8, rdi
    r8 = v8049;

    // 0x1804588a0: mov rax, rcx
    rax = v8323;

    // 0x1804588a6: mov r8, rax
    r8 = v8334;

    // 0x1804588ba: mov rax, rsi
    rax = v8316;

    // 0x1804588da: mov rdi, rax
    rdi = v8362;

    // 0x180458904: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x18045890b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6977;

    // 0x180458916: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7176;

    // 0x180458922: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7334;

    // 0x180458933: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7946;

    // 0x18045893f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7708;

    // 0x18045894b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7784;

    // 0x180458967: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5075;

    // 0x180458976: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5092;

    // 0x180458998: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x18045899f: imul rax, qword ptr [rbp - 0x58]
    rax = v8660;

    // 0x1804589b9: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3767;

    // 0x1804589c0: imul rax, rdx
    rax = t264;

    // 0x1804589ce: imul rcx, rdx
    rcx = t265;

    // 0x1804589d2: mov r11, qword ptr [rbp - 0x70]
    r11 = v6640;

    // 0x1804589d6: imul rdx, r11
    rdx = t266;

    // 0x1804589e4: imul rsi, rdx
    rsi = t267;

    // 0x1804589e8: add rsi, rax
    rsi = t268;

    // 0x1804589f5: imul rax, rdx
    rax = t269;

    // 0x1804589f9: add rax, rcx
    rax = t270;

    // 0x1804589fc: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5002;

    // 0x180458a03: or rcx, qword ptr [rbp - 0xf8]
    rcx = v8739;

    // 0x180458a0a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4613;

    // 0x180458a11: or rcx, r10
    rcx = t271;

    // 0x180458a14: imul rcx, rax
    rcx = t272;

    // 0x180458a18: add rcx, rsi
    rcx = t273;

    // 0x180458a2d: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v5213;

    // 0x180458a34: sub r8, rsi
    r8 = v8784;

    // 0x180458a3c: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v5200;

    // 0x180458a43: sbb r9, rdi
    r9 = v8796;

    // 0x180458a4f: mov rax, qword ptr [rbp - 0x78]
    rax = v3338;

    // 0x180458a53: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x180458a5f: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4704;

    // 0x180458a74: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t274;

    // 0x180458a7a: or cl, al
    rcx = t275;

    // 0x180458a7c: movzx eax, cl
    rax = t276;

    // 0x180458a8c: or rcx, r14
    rcx = v8876;

    // 0x180458a8f: or rcx, rdx
    rcx = v8883;

    // 0x180458a92: or rcx, rax
    rcx = v8890;

    // 0x180458a95: mov rax, rcx
    rax = v8897;

    // 0x180458a9f: add rcx, rdx
    rcx = v8911;

    // 0x180458aa2: add rax, rsi
    rax = v8782;

    // 0x180458ac2: add rax, qword ptr [rbp - 0x20]
    rax = t277;

    // 0x180458ac6: imul rax, r11
    rax = t278;

    // 0x180458aca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6618;

    // 0x180458ace: sub rdx, rax
    rdx = t279;

    // 0x180458adb: add rcx, rdx
    rcx = t280;

    // 0x180458ade: imul rcx, r10
    rcx = t281;

    // 0x180458ae2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6753;

    // 0x180458ae6: sub rdx, rax
    rdx = t282;

    // 0x180458ae9: sub rdx, rcx
    rdx = t283;

    // 0x180458aec: mov r8, rdx
    r8 = v9009;

    // 0x180458af9: add rdx, r8
    rdx = t284;

    // 0x180458afc: add rax, qword ptr [rbp - 0xf0]
    rax = t285;

    // 0x180458b03: add rax, rcx
    rax = t286;

    // 0x180458b10: add rcx, rax
    rcx = t287;

    // 0x180458b13: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4651;

    // 0x180458b1e: add rcx, rdx
    rcx = v9047;

    // 0x180458b33: imul rax, r11
    rax = t288;

    // 0x180458b41: imul rdx, r11
    rdx = t289;

    // 0x180458b4f: add rcx, rdx
    rcx = t290;

    // 0x180458b52: imul rcx, qword ptr [rbp - 0x68]
    rcx = v9094;

    // 0x180458b57: sub rdx, rcx
    rdx = t291;

    // 0x180458b64: add rsi, rdx
    rsi = t292;

    // 0x180458b67: imul rsi, r10
    rsi = t293;

    // 0x180458b6b: sub rdx, rsi
    rdx = t294;

    // 0x180458b78: add rdi, rdx
    rdi = t295;

    // 0x180458b83: sub rdx, rdi
    rdx = v9128;

    // 0x180458b90: add r8, rdx
    r8 = t296;

    // 0x180458b97: sub rdx, r8
    rdx = v9150;

    // 0x180458ba4: add r9, rdx
    r9 = t297;

    // 0x180458baf: sub rdx, r9
    rdx = v9172;

    // 0x180458bbc: add r10, rdx
    r10 = t298;

    // 0x180458bc7: add rax, qword ptr [rbp - 0x1b8]
    rax = t299;

    // 0x180458bce: add rax, rcx
    rax = t300;

    // 0x180458bd1: add rax, rsi
    rax = t301;

    // 0x180458bd4: add rax, rdi
    rax = v9232;

    // 0x180458bd7: add rax, r8
    rax = v9240;

    // 0x180458bda: add rax, r9
    rax = v9248;

    // 0x180458bdd: add rax, r10
    rax = v9256;

    // 0x180458bea: add rcx, rax
    rcx = t302;

    // 0x180458bed: add rcx, rbx
    rcx = t303;

    // 0x180458bf7: pop rbp
    rbp = v2057;

    // 0x1803b9a7c: mov rsp, r12
    rsp = v8482;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8497;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8510;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7559;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8534;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8547;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7833;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7938;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8595;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8608;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8672;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8761;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180018d2e: mov rsi, rdx
    rsi = v9332;

    // 0x180018d31: mov rdi, rcx
    rdi = v9330;

    // 0x180018d3e: mov rdx, rcx
    rdx = v9330;

    // 0x180018d41: imul rdx, rax
    rdx = t304;

    // 0x180018d45: mov r12, rdx
    r12 = v9506;

    // 0x180018d48: shr r12, 0x20
    r12 = t305;

    // 0x180018d4c: mov rcx, rdx
    rcx = v9506;

    // 0x180018d4f: shr rcx, 0x3c
    rcx = t306;

    // 0x180018d53: shr r12, cl
    r12 = t307;

    // 0x180018d56: xor r12, rdx
    r12 = t308;

    // 0x180018d59: imul r12, rax
    r12 = t309;

    // 0x180018d5d: xor r12, rdi
    r12 = t310;

    // 0x180018d60: lea r8, [rsi + 0x168]
    r8 = t311;

    // 0x180018d71: imul rax, r12
    rax = t312;

    // 0x180018d7f: xor rbx, rdi
    rbx = t313;

    // 0x180018d82: xor rbx, rax
    rbx = t314;

    // 0x180018d8f: and r14, rbx
    r14 = t315;

    // 0x180018d92: shr rbx, 0x32
    rbx = t316;

    // 0x180018da0: imul r13, r12
    r13 = t317;

    // 0x180018dab: sub rax, r13
    rax = t318;

    // 0x180018dae: mov rcx, rbx
    rcx = v9586;

    // 0x180018db1: mov rdx, r14
    rdx = v9579;

    // 0x180018db4: call rax
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001feebf = t340;
    *(uint8_t*)0x7fff001feebe = t341;
    *(uint8_t*)0x7fff001feebd = t342;
    *(uint8_t*)0x7fff001feebc = t343;
    *(uint8_t*)0x7fff001feebb = t344;
    *(uint8_t*)0x7fff001feeba = t345;
    *(uint8_t*)0x7fff001feeb9 = t346;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t347;
    *(uint8_t*)0x7fff001feec6 = t348;
    *(uint8_t*)0x7fff001feec5 = t349;
    *(uint8_t*)0x7fff001feec4 = t350;
    *(uint8_t*)0x7fff001feec3 = t351;
    *(uint8_t*)0x7fff001feec2 = t352;
    *(uint8_t*)0x7fff001feec1 = t353;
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
    *(uint8_t*)0x7fff001feee7 = t354;
    *(uint8_t*)0x7fff001feee6 = t355;
    *(uint8_t*)0x7fff001feee5 = t356;
    *(uint8_t*)0x7fff001feee4 = t357;
    *(uint8_t*)0x7fff001feee3 = t358;
    *(uint8_t*)0x7fff001feee2 = t359;
    *(uint8_t*)0x7fff001feee1 = t360;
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
    *(uint8_t*)0x7fff001feeff = t361;
    *(uint8_t*)0x7fff001feefe = t362;
    *(uint8_t*)0x7fff001feefd = t363;
    *(uint8_t*)0x7fff001feefc = t364;
    *(uint8_t*)0x7fff001feefb = t365;
    *(uint8_t*)0x7fff001feefa = t366;
    *(uint8_t*)0x7fff001feef9 = t367;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t368;
    *(uint8_t*)0x7fff001fef0e = t369;
    *(uint8_t*)0x7fff001fef0d = t370;
    *(uint8_t*)0x7fff001fef0c = t371;
    *(uint8_t*)0x7fff001fef0b = t372;
    *(uint8_t*)0x7fff001fef0a = t373;
    *(uint8_t*)0x7fff001fef09 = t374;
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
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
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
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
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
    *(uint8_t*)0x7fff001fef7f = t389;
    *(uint8_t*)0x7fff001fef7e = t390;
    *(uint8_t*)0x7fff001fef7d = t391;
    *(uint8_t*)0x7fff001fef7c = t392;
    *(uint8_t*)0x7fff001fef7b = t393;
    *(uint8_t*)0x7fff001fef7a = t394;
    *(uint8_t*)0x7fff001fef79 = t395;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t396;
    *(uint8_t*)0x7fff001fefbe = t397;
    *(uint8_t*)0x7fff001fefbd = t398;
    *(uint8_t*)0x7fff001fefbc = t399;
    *(uint8_t*)0x7fff001fefbb = t400;
    *(uint8_t*)0x7fff001fefba = t401;
    *(uint8_t*)0x7fff001fefb9 = t402;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b9aa8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180226585: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180226596: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804576ba: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804576f9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbb6a79b278e5e3f;

    // 0x1804576ff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2826;

    // 0x180457712: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbb6a79b278e5e40;

    // 0x18045771b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x18045772c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v2875;

    // 0x18045774d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t410;
    *(uint8_t*)0x7fff001fedfe = t411;
    *(uint8_t*)0x7fff001fedfd = t412;
    *(uint8_t*)0x7fff001fedfc = t413;
    *(uint8_t*)0x7fff001fedfb = t414;
    *(uint8_t*)0x7fff001fedfa = t415;
    *(uint8_t*)0x7fff001fedf9 = t416;
    *(uint64_t*)0x7fff001fedf8 = v2873;

    // 0x180457779: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t417;
    *(uint8_t*)0x7fff001fee06 = t418;
    *(uint8_t*)0x7fff001fee05 = t419;
    *(uint8_t*)0x7fff001fee04 = t420;
    *(uint8_t*)0x7fff001fee03 = t421;
    *(uint8_t*)0x7fff001fee02 = t422;
    *(uint8_t*)0x7fff001fee01 = t423;
    *(uint64_t*)0x7fff001fee00 = v2979;

    // 0x1804577cd: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1804577f3: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3005;

    // 0x18045780c: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xcb;
    *(uint8_t*)0x7fff001fec5e = 0x97;
    *(uint8_t*)0x7fff001fec5d = 0xfd;
    *(uint8_t*)0x7fff001fec5c = 0xef;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0x7f;
    *(uint64_t*)0x7fff001fec58 = v3172;

    // 0x180457818: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18045785a: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0xb6;
    *(uint8_t*)0x7fff001fec66 = 0xca;
    *(uint8_t*)0x7fff001fec65 = 0xe7;
    *(uint8_t*)0x7fff001fec64 = 0x8b;
    *(uint8_t*)0x7fff001fec63 = 0x47;
    *(uint8_t*)0x7fff001fec62 = 0x48;
    *(uint8_t*)0x7fff001fec61 = 0x15;
    *(uint64_t*)0x7fff001fec60 = v3261;

    // 0x180457869: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180457873: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3292;

    // 0x180457883: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x2c;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0x88;
    *(uint8_t*)0x7fff001fedf4 = 0xc0;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0x7f;
    *(uint8_t*)0x7fff001fedf1 = 0xf7;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x180457887: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7a760d8af971df62;

    // 0x18045788d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3338;

    // 0x18045789d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd5f9be25c094f2f6;

    // 0x1804578a3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3368;

    // 0x1804578cc: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t424;
    *(uint8_t*)0x7fff001fec6e = t425;
    *(uint8_t*)0x7fff001fec6d = t426;
    *(uint8_t*)0x7fff001fec6c = t427;
    *(uint8_t*)0x7fff001fec6b = t428;
    *(uint8_t*)0x7fff001fec6a = t429;
    *(uint8_t*)0x7fff001fec69 = t430;
    *(uint64_t*)0x7fff001fec68 = v3400;

    // 0x18045793e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t431;
    *(uint8_t*)0x7fff001fecce = t432;
    *(uint8_t*)0x7fff001feccd = t433;
    *(uint8_t*)0x7fff001feccc = t434;
    *(uint8_t*)0x7fff001feccb = t435;
    *(uint8_t*)0x7fff001fecca = t436;
    *(uint8_t*)0x7fff001fecc9 = t437;
    *(uint64_t*)0x7fff001fecc8 = v3429;

    // 0x18045799f: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180457a6d: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t438;
    *(uint8_t*)0x7fff001fec56 = t439;
    *(uint8_t*)0x7fff001fec55 = t440;
    *(uint8_t*)0x7fff001fec54 = t441;
    *(uint8_t*)0x7fff001fec53 = t442;
    *(uint8_t*)0x7fff001fec52 = t443;
    *(uint8_t*)0x7fff001fec51 = t444;
    *(uint64_t*)0x7fff001fec50 = v3767;

    // 0x180457aef: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t445;
    *(uint8_t*)0x7fff001fecde = t446;
    *(uint8_t*)0x7fff001fecdd = t447;
    *(uint8_t*)0x7fff001fecdc = t448;
    *(uint8_t*)0x7fff001fecdb = t449;
    *(uint8_t*)0x7fff001fecda = t450;
    *(uint8_t*)0x7fff001fecd9 = t451;
    *(uint64_t*)0x7fff001fecd8 = v3474;

    // 0x180457b0d: mov eax, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x180457b0f: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t453;
    *(uint32_t*)0x7fff001fed80 = t452;

    // 0x180457b15: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t454;
    *(uint8_t*)0x7fff001fee2f = t454;

    // 0x180457b28: cmp r11, rcx
    *(bytes<0>*)<sym> = t455;

    // 0x180457b2e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4128;

    // 0x180457b44: cmp rbx, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x180457b4a: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4167;

    // 0x180457b67: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4198;

    // 0x180457b82: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4227;

    // 0x180457b9c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t457;
    *(uint8_t*)0x7fff001fede6 = t458;
    *(uint8_t*)0x7fff001fede5 = t459;
    *(uint8_t*)0x7fff001fede4 = t460;
    *(uint8_t*)0x7fff001fede3 = t461;
    *(uint8_t*)0x7fff001fede2 = t462;
    *(uint8_t*)0x7fff001fede1 = t463;
    *(uint64_t*)0x7fff001fede0 = v3631;

    // 0x180457bbb: and edi, esi
    *(bytes<0>*)<sym> = t464;

    // 0x180457bc0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t465;
    *(uint8_t*)0x7fff001fedee = t466;
    *(uint8_t*)0x7fff001feded = t467;
    *(uint8_t*)0x7fff001fedec = t468;
    *(uint8_t*)0x7fff001fedeb = t469;
    *(uint8_t*)0x7fff001fedea = t470;
    *(uint8_t*)0x7fff001fede9 = t471;
    *(uint64_t*)0x7fff001fede8 = v4308;

    // 0x180457bcb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t472;
    *(uint8_t*)0x7fff001fed0e = t473;
    *(uint8_t*)0x7fff001fed0d = t474;
    *(uint8_t*)0x7fff001fed0c = t475;
    *(uint8_t*)0x7fff001fed0b = t476;
    *(uint8_t*)0x7fff001fed0a = t477;
    *(uint8_t*)0x7fff001fed09 = t478;
    *(uint64_t*)0x7fff001fed08 = v4065;

    // 0x180457be4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t479;
    *(uint8_t*)0x7fff001fecfe = t480;
    *(uint8_t*)0x7fff001fecfd = t481;
    *(uint8_t*)0x7fff001fecfc = t482;
    *(uint8_t*)0x7fff001fecfb = t483;
    *(uint8_t*)0x7fff001fecfa = t484;
    *(uint8_t*)0x7fff001fecf9 = t485;
    *(uint64_t*)0x7fff001fecf8 = v4366;

    // 0x180457bee: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4384;

    // 0x180457c2d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t486;
    *(uint8_t*)0x7fff001fed06 = t487;
    *(uint8_t*)0x7fff001fed05 = t488;
    *(uint8_t*)0x7fff001fed04 = t489;
    *(uint8_t*)0x7fff001fed03 = t490;
    *(uint8_t*)0x7fff001fed02 = t491;
    *(uint8_t*)0x7fff001fed01 = t492;
    *(uint64_t*)0x7fff001fed00 = v4462;

    // 0x180457c9f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4592;

    // 0x180457ca5: and edx, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x180457ca8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t494;
    *(uint8_t*)0x7fff001fed96 = t495;
    *(uint8_t*)0x7fff001fed95 = t496;
    *(uint8_t*)0x7fff001fed94 = t497;
    *(uint8_t*)0x7fff001fed93 = t498;
    *(uint8_t*)0x7fff001fed92 = t499;
    *(uint8_t*)0x7fff001fed91 = t500;
    *(uint64_t*)0x7fff001fed90 = v4613;

    // 0x180457cc6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4651;

    // 0x180457ce7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe078fdc5b9cd06df;

    // 0x180457cee: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4704;

    // 0x180457d27: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0xd8;
    *(uint8_t*)0x7fff001fed16 = 0xf0;
    *(uint8_t*)0x7fff001fed15 = 0xd4;
    *(uint8_t*)0x7fff001fed14 = 0x24;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0x7f;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v4582;

    // 0x180457d38: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x57da245fb0bb92cd;

    // 0x180457d3e: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180457d81: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x9f5bd05c04dcfa74;

    // 0x180457d87: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180457d99: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4918;

    // 0x180457da3: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4936;

    // 0x180457dae: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4954;

    // 0x180457db9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4967;

    // 0x180457dc6: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4982;

    // 0x180457dd4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5002;

    // 0x180457e2d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t501;
    *(uint8_t*)0x7fff001fecb6 = t502;
    *(uint8_t*)0x7fff001fecb5 = t503;
    *(uint8_t*)0x7fff001fecb4 = t504;
    *(uint8_t*)0x7fff001fecb3 = t505;
    *(uint8_t*)0x7fff001fecb2 = t506;
    *(uint8_t*)0x7fff001fecb1 = t507;
    *(uint64_t*)0x7fff001fecb0 = v5075;

    // 0x180457e43: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t508;
    *(uint8_t*)0x7fff001fecbe = t509;
    *(uint8_t*)0x7fff001fecbd = t510;
    *(uint8_t*)0x7fff001fecbc = t511;
    *(uint8_t*)0x7fff001fecbb = t512;
    *(uint8_t*)0x7fff001fecba = t513;
    *(uint8_t*)0x7fff001fecb9 = t514;
    *(uint64_t*)0x7fff001fecb8 = v5092;

    // 0x180457e4d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x7f;
    *(uint8_t*)0x7fff001fed46 = 0x8c;
    *(uint8_t*)0x7fff001fed45 = 0x1;
    *(uint8_t*)0x7fff001fed44 = 0xe6;
    *(uint8_t*)0x7fff001fed43 = 0x6a;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x6c;
    *(uint64_t*)0x7fff001fed40 = v5107;

    // 0x180457e58: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t515;
    *(uint8_t*)0x7fff001feda6 = t516;
    *(uint8_t*)0x7fff001feda5 = t517;
    *(uint8_t*)0x7fff001feda4 = t518;
    *(uint8_t*)0x7fff001feda3 = t519;
    *(uint8_t*)0x7fff001feda2 = t520;
    *(uint8_t*)0x7fff001feda1 = t521;
    *(uint64_t*)0x7fff001feda0 = v5120;

    // 0x180457e67: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v5135;

    // 0x180457e72: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t529;
    *(uint8_t*)0x7fff001fecee = t530;
    *(uint8_t*)0x7fff001feced = t531;
    *(uint8_t*)0x7fff001fecec = t532;
    *(uint8_t*)0x7fff001feceb = t533;
    *(uint8_t*)0x7fff001fecea = t534;
    *(uint8_t*)0x7fff001fece9 = t535;
    *(uint64_t*)0x7fff001fece8 = v5148;

    // 0x180457e80: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t536;
    *(uint8_t*)0x7fff001fedde = t537;
    *(uint8_t*)0x7fff001feddd = t538;
    *(uint8_t*)0x7fff001feddc = t539;
    *(uint8_t*)0x7fff001feddb = t540;
    *(uint8_t*)0x7fff001fedda = t541;
    *(uint8_t*)0x7fff001fedd9 = t542;
    *(uint64_t*)0x7fff001fedd8 = v5161;

    // 0x180457e8b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5174;

    // 0x180457e96: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t543;
    *(uint8_t*)0x7fff001fecd6 = t544;
    *(uint8_t*)0x7fff001fecd5 = t545;
    *(uint8_t*)0x7fff001fecd4 = t546;
    *(uint8_t*)0x7fff001fecd3 = t547;
    *(uint8_t*)0x7fff001fecd2 = t548;
    *(uint8_t*)0x7fff001fecd1 = t549;
    *(uint64_t*)0x7fff001fecd0 = v5187;

    // 0x180457ea4: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5200;

    // 0x180457eb2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5213;

    // 0x180457f0f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xd5f9be25c094f2f5;

    // 0x180457f19: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5307;

    // 0x180457f36: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v5133;

    // 0x18045800d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5602;

    // 0x180458033: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x33;
    *(uint8_t*)0x7fff001fecf6 = 0xc;
    *(uint8_t*)0x7fff001fecf5 = 0x13;
    *(uint8_t*)0x7fff001fecf4 = 0x8c;
    *(uint8_t*)0x7fff001fecf3 = 0x46;
    *(uint8_t*)0x7fff001fecf2 = 0x71;
    *(uint8_t*)0x7fff001fecf1 = 0x2a;
    *(uint64_t*)0x7fff001fecf0 = v5657;

    // 0x18045803d: movdqu xmmword ptr [rbx + rax], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1804580f2: cmp esi, edx
    *(bytes<0>*)<sym> = 0x38;

    // 0x18045810c: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180458163: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6083;

    // 0x180458190: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180458227: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t550;
    *(uint8_t*)0x7fff001fedb6 = t551;
    *(uint8_t*)0x7fff001fedb5 = t552;
    *(uint8_t*)0x7fff001fedb4 = t553;
    *(uint8_t*)0x7fff001fedb3 = t554;
    *(uint8_t*)0x7fff001fedb2 = t555;
    *(uint8_t*)0x7fff001fedb1 = t556;
    *(uint64_t*)0x7fff001fedb0 = v6343;

    // 0x180458276: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6441;

    // 0x1804582b1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t557;
    *(uint8_t*)0x7fff001fee16 = t558;
    *(uint8_t*)0x7fff001fee15 = t559;
    *(uint8_t*)0x7fff001fee14 = t560;
    *(uint8_t*)0x7fff001fee13 = t561;
    *(uint8_t*)0x7fff001fee12 = t562;
    *(uint8_t*)0x7fff001fee11 = t563;
    *(uint64_t*)0x7fff001fee10 = v6511;

    // 0x1804582d9: and esi, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x180458312: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t565;
    *(uint8_t*)0x7fff001fede6 = t566;
    *(uint8_t*)0x7fff001fede5 = t567;
    *(uint8_t*)0x7fff001fede4 = t568;
    *(uint8_t*)0x7fff001fede3 = t569;
    *(uint8_t*)0x7fff001fede2 = t570;
    *(uint8_t*)0x7fff001fede1 = t571;
    *(uint64_t*)0x7fff001fede0 = v6618;

    // 0x18045838d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x63;
    *(uint8_t*)0x7fff001feded = 0x85;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0xcb;
    *(uint8_t*)0x7fff001fedea = 0xb0;
    *(uint8_t*)0x7fff001fede9 = 0x42;
    *(uint64_t*)0x7fff001fede8 = v6753;

    // 0x180458457: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t572;
    *(uint8_t*)0x7fff001fedae = t573;
    *(uint8_t*)0x7fff001fedad = t574;
    *(uint8_t*)0x7fff001fedac = t575;
    *(uint8_t*)0x7fff001fedab = t576;
    *(uint8_t*)0x7fff001fedaa = t577;
    *(uint8_t*)0x7fff001feda9 = t578;
    *(uint64_t*)0x7fff001feda8 = v6977;

    // 0x18045847d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t579;
    *(uint8_t*)0x7fff001fedc6 = t580;
    *(uint8_t*)0x7fff001fedc5 = t581;
    *(uint8_t*)0x7fff001fedc4 = t582;
    *(uint8_t*)0x7fff001fedc3 = t583;
    *(uint8_t*)0x7fff001fedc2 = t584;
    *(uint8_t*)0x7fff001fedc1 = t585;
    *(uint64_t*)0x7fff001fedc0 = v6640;

    // 0x180458508: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t586;
    *(uint8_t*)0x7fff001feda6 = t587;
    *(uint8_t*)0x7fff001feda5 = t588;
    *(uint8_t*)0x7fff001feda4 = t589;
    *(uint8_t*)0x7fff001feda3 = t590;
    *(uint8_t*)0x7fff001feda2 = t591;
    *(uint8_t*)0x7fff001feda1 = t592;
    *(uint64_t*)0x7fff001feda0 = v7176;

    // 0x180458525: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7218;

    // 0x18045856f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t593;
    *(uint8_t*)0x7fff001fee0e = t594;
    *(uint8_t*)0x7fff001fee0d = t595;
    *(uint8_t*)0x7fff001fee0c = t596;
    *(uint8_t*)0x7fff001fee0b = t597;
    *(uint8_t*)0x7fff001fee0a = t598;
    *(uint8_t*)0x7fff001fee09 = t599;
    *(uint64_t*)0x7fff001fee08 = v7334;

    // 0x180458666: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7608;

    // 0x18045866d: movzx eax, al
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x1804586a1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7686;

    // 0x1804586ac: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t602;
    *(uint8_t*)0x7fff001fee06 = t603;
    *(uint8_t*)0x7fff001fee05 = t604;
    *(uint8_t*)0x7fff001fee04 = t605;
    *(uint8_t*)0x7fff001fee03 = t606;
    *(uint8_t*)0x7fff001fee02 = t607;
    *(uint8_t*)0x7fff001fee01 = t608;
    *(uint64_t*)0x7fff001fee00 = v7708;

    // 0x1804586fb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t609;
    *(uint8_t*)0x7fff001fee1e = t610;
    *(uint8_t*)0x7fff001fee1d = t611;
    *(uint8_t*)0x7fff001fee1c = t612;
    *(uint8_t*)0x7fff001fee1b = t613;
    *(uint8_t*)0x7fff001fee1a = t614;
    *(uint8_t*)0x7fff001fee19 = t615;
    *(uint64_t*)0x7fff001fee18 = v7784;

    // 0x18045879b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t616;
    *(uint8_t*)0x7fff001fedfe = t617;
    *(uint8_t*)0x7fff001fedfd = t618;
    *(uint8_t*)0x7fff001fedfc = t619;
    *(uint8_t*)0x7fff001fedfb = t620;
    *(uint8_t*)0x7fff001fedfa = t621;
    *(uint8_t*)0x7fff001fedf9 = t622;
    *(uint64_t*)0x7fff001fedf8 = v7946;

    // 0x1804587f0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045880b: mov qword ptr [r8 + r12], r11
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8086;

    // 0x18045880f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x3222380;

    // 0x180458843: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180458850: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045885f: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x2f787e0;

    // 0x1804588e6: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff25fb80;

    // 0x180458901: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x87e875;

    // 0x180458912: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t623;
    *(uint8_t*)0x7fff001fee46 = t624;
    *(uint8_t*)0x7fff001fee45 = t625;
    *(uint8_t*)0x7fff001fee44 = t626;
    *(uint8_t*)0x7fff001fee43 = t627;
    *(uint8_t*)0x7fff001fee42 = t628;
    *(uint8_t*)0x7fff001fee41 = t629;
    *(uint64_t*)0x7fff001fee40 = v8484;

    // 0x18045891d: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t630;
    *(uint8_t*)0x7fff001fee7e = t631;
    *(uint8_t*)0x7fff001fee7d = t632;
    *(uint8_t*)0x7fff001fee7c = t633;
    *(uint8_t*)0x7fff001fee7b = t634;
    *(uint8_t*)0x7fff001fee7a = t635;
    *(uint8_t*)0x7fff001fee79 = t636;
    *(uint64_t*)0x7fff001fee78 = v8497;

    // 0x180458926: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t637;
    *(uint8_t*)0x7fff001feebe = t638;
    *(uint8_t*)0x7fff001feebd = t639;
    *(uint8_t*)0x7fff001feebc = t640;
    *(uint8_t*)0x7fff001feebb = t641;
    *(uint8_t*)0x7fff001feeba = t642;
    *(uint8_t*)0x7fff001feeb9 = t643;
    *(uint64_t*)0x7fff001feeb8 = v8510;

    // 0x18045892b: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t644;
    *(uint8_t*)0x7fff001feec6 = t645;
    *(uint8_t*)0x7fff001feec5 = t646;
    *(uint8_t*)0x7fff001feec4 = t647;
    *(uint8_t*)0x7fff001feec3 = t648;
    *(uint8_t*)0x7fff001feec2 = t649;
    *(uint8_t*)0x7fff001feec1 = t650;
    *(uint64_t*)0x7fff001feec0 = v7559;

    // 0x180458937: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t651;
    *(uint8_t*)0x7fff001feee6 = t652;
    *(uint8_t*)0x7fff001feee5 = t653;
    *(uint8_t*)0x7fff001feee4 = t654;
    *(uint8_t*)0x7fff001feee3 = t655;
    *(uint8_t*)0x7fff001feee2 = t656;
    *(uint8_t*)0x7fff001feee1 = t657;
    *(uint64_t*)0x7fff001feee0 = v8534;

    // 0x180458943: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t658;
    *(uint8_t*)0x7fff001feefe = t659;
    *(uint8_t*)0x7fff001feefd = t660;
    *(uint8_t*)0x7fff001feefc = t661;
    *(uint8_t*)0x7fff001feefb = t662;
    *(uint8_t*)0x7fff001feefa = t663;
    *(uint8_t*)0x7fff001feef9 = t664;
    *(uint64_t*)0x7fff001feef8 = v8547;

    // 0x18045894f: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = t665;
    *(uint8_t*)0x7fff001fef06 = t666;
    *(uint8_t*)0x7fff001fef05 = t667;
    *(uint8_t*)0x7fff001fef04 = t668;
    *(uint8_t*)0x7fff001fef03 = t669;
    *(uint8_t*)0x7fff001fef02 = t670;
    *(uint8_t*)0x7fff001fef01 = t671;
    *(uint64_t*)0x7fff001fef00 = v8560;

    // 0x180458957: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t672;
    *(uint8_t*)0x7fff001fef0e = t673;
    *(uint8_t*)0x7fff001fef0d = t674;
    *(uint8_t*)0x7fff001fef0c = t675;
    *(uint8_t*)0x7fff001fef0b = t676;
    *(uint8_t*)0x7fff001fef0a = t677;
    *(uint8_t*)0x7fff001fef09 = t678;
    *(uint64_t*)0x7fff001fef08 = v7833;

    // 0x18045895f: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t679;
    *(uint8_t*)0x7fff001fef36 = t680;
    *(uint8_t*)0x7fff001fef35 = t681;
    *(uint8_t*)0x7fff001fef34 = t682;
    *(uint8_t*)0x7fff001fef33 = t683;
    *(uint8_t*)0x7fff001fef32 = t684;
    *(uint8_t*)0x7fff001fef31 = t685;
    *(uint64_t*)0x7fff001fef30 = v7938;

    // 0x18045896e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t686;
    *(uint8_t*)0x7fff001fef66 = t687;
    *(uint8_t*)0x7fff001fef65 = t688;
    *(uint8_t*)0x7fff001fef64 = t689;
    *(uint8_t*)0x7fff001fef63 = t690;
    *(uint8_t*)0x7fff001fef62 = t691;
    *(uint8_t*)0x7fff001fef61 = t692;
    *(uint64_t*)0x7fff001fef60 = v8595;

    // 0x18045897d: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t693;
    *(uint8_t*)0x7fff001fef7e = t694;
    *(uint8_t*)0x7fff001fef7d = t695;
    *(uint8_t*)0x7fff001fef7c = t696;
    *(uint8_t*)0x7fff001fef7b = t697;
    *(uint8_t*)0x7fff001fef7a = t698;
    *(uint8_t*)0x7fff001fef79 = t699;
    *(uint64_t*)0x7fff001fef78 = v8608;

    // 0x1804589a7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8672;

    // 0x180458a1b: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t700;
    *(uint8_t*)0x7fff001fefbe = t701;
    *(uint8_t*)0x7fff001fefbd = t702;
    *(uint8_t*)0x7fff001fefbc = t703;
    *(uint8_t*)0x7fff001fefbb = t704;
    *(uint8_t*)0x7fff001fefba = t705;
    *(uint8_t*)0x7fff001fefb9 = t706;
    *(uint64_t*)0x7fff001fefb8 = v8761;

    // 0x180458a74: mov ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t452;

    // 0x180458a7c: movzx eax, cl
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t707;

    // 0x180458aa8: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v8931;

    // 0x180458ab0: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8923;

    // 0x180458b21: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t708;
    *(uint8_t*)0x7fff001fefde = t709;
    *(uint8_t*)0x7fff001fefdd = t710;
    *(uint8_t*)0x7fff001fefdc = t711;
    *(uint8_t*)0x7fff001fefdb = t712;
    *(uint8_t*)0x7fff001fefda = t713;
    *(uint8_t*)0x7fff001fefd9 = t714;
    *(uint64_t*)0x7fff001fefd8 = v9061;

    // 0x1803b9a7f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9a84;

    // 0x1803b9a8c: call 0x180018d1e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1803b9a91;

    // 0x180018d1e: push r15
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v9338;

    // 0x180018d20: push r14
    *(uint8_t*)0x7fff001fefef = t722;
    *(uint8_t*)0x7fff001fefee = t723;
    *(uint8_t*)0x7fff001fefed = t724;
    *(uint8_t*)0x7fff001fefec = t725;
    *(uint8_t*)0x7fff001fefeb = t726;
    *(uint8_t*)0x7fff001fefea = t727;
    *(uint8_t*)0x7fff001fefe9 = t728;
    *(uint64_t*)0x7fff001fefe8 = v9342;

    // 0x180018d22: push r13
    *(uint8_t*)0x7fff001fefe7 = t729;
    *(uint8_t*)0x7fff001fefe6 = t730;
    *(uint8_t*)0x7fff001fefe5 = t731;
    *(uint8_t*)0x7fff001fefe4 = t732;
    *(uint8_t*)0x7fff001fefe3 = t733;
    *(uint8_t*)0x7fff001fefe2 = t734;
    *(uint8_t*)0x7fff001fefe1 = t735;
    *(uint64_t*)0x7fff001fefe0 = v9362;

    // 0x180018d24: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9352;

    // 0x180018d26: push rsi
    *(uint8_t*)0x7fff001fefd7 = t736;
    *(uint8_t*)0x7fff001fefd6 = t737;
    *(uint8_t*)0x7fff001fefd5 = t738;
    *(uint8_t*)0x7fff001fefd4 = t739;
    *(uint8_t*)0x7fff001fefd3 = t740;
    *(uint8_t*)0x7fff001fefd2 = t741;
    *(uint8_t*)0x7fff001fefd1 = t742;
    *(uint64_t*)0x7fff001fefd0 = v9358;

    // 0x180018d27: push rdi
    *(uint8_t*)0x7fff001fefcf = t743;
    *(uint8_t*)0x7fff001fefce = t744;
    *(uint8_t*)0x7fff001fefcd = t745;
    *(uint8_t*)0x7fff001fefcc = t746;
    *(uint8_t*)0x7fff001fefcb = t747;
    *(uint8_t*)0x7fff001fefca = t748;
    *(uint8_t*)0x7fff001fefc9 = t749;
    *(uint64_t*)0x7fff001fefc8 = v9316;

    // 0x180018d28: push rbp
    *(uint8_t*)0x7fff001fefc7 = t750;
    *(uint8_t*)0x7fff001fefc6 = t751;
    *(uint8_t*)0x7fff001fefc5 = t752;
    *(uint8_t*)0x7fff001fefc4 = t753;
    *(uint8_t*)0x7fff001fefc3 = t754;
    *(uint8_t*)0x7fff001fefc2 = t755;
    *(uint8_t*)0x7fff001fefc1 = t756;
    *(uint64_t*)0x7fff001fefc0 = v9372;

    // 0x180018d29: push rbx
    *(uint8_t*)0x7fff001fefbf = t757;
    *(uint8_t*)0x7fff001fefbe = t758;
    *(uint8_t*)0x7fff001fefbd = t759;
    *(uint8_t*)0x7fff001fefbc = t760;
    *(uint8_t*)0x7fff001fefbb = t761;
    *(uint8_t*)0x7fff001fefba = t762;
    *(uint8_t*)0x7fff001fefb9 = t763;
    *(uint64_t*)0x7fff001fefb8 = v9350;

    // 0x180018db4: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x1;
    *(uint8_t*)0x7fff001fef89 = 0x8d;
    *(uint64_t*)0x7fff001fef88 = 0x180018db6;

    // 0x997a48e59750e514: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t764;
    *(uint8_t*)0x997a48e59750e514 = t764;

    // 0x997a48e59750e516: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t765;
    *(uint8_t*)0x997a48e59750e514 = t765;

    // 0x997a48e59750e518: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t766;
    *(uint8_t*)0x997a48e59750e514 = t766;

    // 0x997a48e59750e51a: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t767;
    *(uint8_t*)0x997a48e59750e514 = t767;

    // 0x997a48e59750e51c: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t768;
    *(uint8_t*)0x997a48e59750e514 = t768;

    // 0x997a48e59750e51e: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t769;
    *(uint8_t*)0x997a48e59750e514 = t769;

    // 0x997a48e59750e520: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t770;
    *(uint8_t*)0x997a48e59750e514 = t770;

    // 0x997a48e59750e522: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t771;
    *(uint8_t*)0x997a48e59750e514 = t771;

    // 0x997a48e59750e524: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t772;
    *(uint8_t*)0x997a48e59750e514 = t772;

    // 0x997a48e59750e526: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t773;
    *(uint8_t*)0x997a48e59750e514 = t773;

    // 0x997a48e59750e528: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t774;
    *(uint8_t*)0x997a48e59750e514 = t774;

    // 0x997a48e59750e52a: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t775;
    *(uint8_t*)0x997a48e59750e514 = t775;

    // 0x997a48e59750e52c: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t776;
    *(uint8_t*)0x997a48e59750e514 = t776;

    // 0x997a48e59750e52e: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t777;
    *(uint8_t*)0x997a48e59750e514 = t777;

    // 0x997a48e59750e530: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t778;
    *(uint8_t*)0x997a48e59750e514 = t778;

    // 0x997a48e59750e532: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t779;
    *(uint8_t*)0x997a48e59750e514 = t779;

    // 0x997a48e59750e534: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t780;
    *(uint8_t*)0x997a48e59750e514 = t780;

    // 0x997a48e59750e536: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t781;
    *(uint8_t*)0x997a48e59750e514 = t781;

    // 0x997a48e59750e538: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t782;
    *(uint8_t*)0x997a48e59750e514 = t782;

    // 0x997a48e59750e53a: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t783;
    *(uint8_t*)0x997a48e59750e514 = t783;

    // 0x997a48e59750e53c: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t784;
    *(uint8_t*)0x997a48e59750e514 = t784;

    // 0x997a48e59750e53e: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t785;
    *(uint8_t*)0x997a48e59750e514 = t785;

    // 0x997a48e59750e540: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t786;
    *(uint8_t*)0x997a48e59750e514 = t786;

    // 0x997a48e59750e542: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t787;
    *(uint8_t*)0x997a48e59750e514 = t787;

    // 0x997a48e59750e544: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t788;
    *(uint8_t*)0x997a48e59750e514 = t788;

    // 0x997a48e59750e546: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t789;
    *(uint8_t*)0x997a48e59750e514 = t789;

    // 0x997a48e59750e548: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t790;
    *(uint8_t*)0x997a48e59750e514 = t790;

    // 0x997a48e59750e54a: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t791;
    *(uint8_t*)0x997a48e59750e514 = t791;

    // 0x997a48e59750e54c: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t792;
    *(uint8_t*)0x997a48e59750e514 = t792;

    // 0x997a48e59750e54e: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t793;
    *(uint8_t*)0x997a48e59750e514 = t793;

    // 0x997a48e59750e550: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t794;
    *(uint8_t*)0x997a48e59750e514 = t794;

    // 0x997a48e59750e552: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t795;
    *(uint8_t*)0x997a48e59750e514 = t795;

    // 0x997a48e59750e554: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t796;
    *(uint8_t*)0x997a48e59750e514 = t796;

    // 0x997a48e59750e556: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t797;
    *(uint8_t*)0x997a48e59750e514 = t797;

    // 0x997a48e59750e558: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t798;
    *(uint8_t*)0x997a48e59750e514 = t798;

    // 0x997a48e59750e55a: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t799;
    *(uint8_t*)0x997a48e59750e514 = t799;

    // 0x997a48e59750e55c: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t800;
    *(uint8_t*)0x997a48e59750e514 = t800;

    // 0x997a48e59750e55e: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t801;
    *(uint8_t*)0x997a48e59750e514 = t801;

    // 0x997a48e59750e560: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t802;
    *(uint8_t*)0x997a48e59750e514 = t802;

    // 0x997a48e59750e562: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t803;
    *(uint8_t*)0x997a48e59750e514 = t803;

    // 0x997a48e59750e564: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t804;
    *(uint8_t*)0x997a48e59750e514 = t804;

    // 0x997a48e59750e566: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t805;
    *(uint8_t*)0x997a48e59750e514 = t805;

    // 0x997a48e59750e568: add byte ptr [rax], al
    *(uint8_t*)0x997a48e59750e514 = t806;
    *(uint8_t*)0x997a48e59750e514 = t806;
```
