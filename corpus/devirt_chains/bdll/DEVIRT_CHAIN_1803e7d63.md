# Devirtualized pseudocode — chain bdll_1803e7d63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e7d63` |
| seed | `0x331ef120ee5686d5` |
| insns_emulated | `3932` |
| expected_insns | `1266` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c99cba73e587358` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1179 |
| raw mem_writes | 6651 |
| stmts after lifting | 2706 |
| constant-only writes before fold | 1330 |
| constant-only writes after fold  | 1330 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x1c99cba73e585f00
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c99cba73e58735a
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
  t124 = zext<?>(v4651)
  t125 = concat(extract<63:8>(v4091), 0x0)
  t126 = (v4480 | v4384)
  t127 = (v4141 | v4903)
  t128 = (v4910 | v5003)
  t129 = (v5021 | v4937)
  t130 = (v5028 | v4613)
  t131 = (v5042 * v5035)
  t132 = (v5048 + v5044)
  t133 = (v5058 * v5035)
  t134 = (v5064 + v5060)
  t135 = (v5050 * v2058)
  t136 = (v5066 * v2053)
  t137 = (v5741 - v5743)
  t138 = (v5753 - v5739)
  t139 = (v5731 * v5785)
  t140 = (v5787 + v5777)
  t141 = (v5767 - v5801)
  t142 = (v5815 + v5801)
  t143 = (v5819 + v2782)
  t144 = (v5827 + 0xffffffffffffff30)
  t145 = -(v5819)
  t146 = (v5855 * v5785)
  t147 = (v5863 + v5777)
  t148 = (v6016 - v5875)
  t149 = (v6046 + v5875)
  t150 = (v6052 + v2782)
  t151 = (v6060 + 0xffffffffffffff30)
  t152 = -(v6052)
  t153 = (v6157 * v4308)
  t154 = (v6179 - v6187)
  t155 = (v6189 + v6165)
  t156 = (v6112 + v6187)
  t157 = (v6246 - v6236)
  t158 = (v6248 + v6207)
  t159 = (v6264 - v6274)
  t160 = (v6286 + v6278)
  t161 = (v6171 + v2875)
  t162 = (v6296 - v6274)
  t163 = (v6236 + v6274)
  t164 = (v6304 - v6320)
  t165 = (v6312 + v6320)
  t166 = (v6463 ^ v6461)
  t167 = (v6465 * v6461)
  t168 = (v6476 >> 0x3c)
  t169 = (v6485 >> 0x20)
  t170 = (v6487 >> (zext<64>(extract<7:0>(v6478)) & 0x3f))
  t171 = (v6494 ^ v6472)
  t172 = (v6501 * v6461)
  t173 = (v6508 ^ v4065)
  t174 = (v6530 + v6512)
  t175 = (v6547 | v4366)
  t176 = concat(0x0, ((v6554 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6560)
  t178 = (v6570 ^ v6568)
  t179 = (v6572 * v6568)
  t180 = (v6583 >> 0x3c)
  t181 = (v6592 >> 0x20)
  t182 = (v6594 >> (zext<64>(extract<7:0>(v6585)) & 0x3f))
  t183 = (v6601 ^ v6579)
  t184 = (v6608 * v6568)
  t185 = (v6615 ^ v3474)
  t186 = (v6532 * v6561)
  t187 = (v6643 - v6637)
  t188 = (v6655 + v6637)
  t189 = (v6667 - v6659)
  t190 = (v6677 + v6669)
  t191 = (v6679 * v6687)
  t192 = (v6689 + v6659)
  t193 = (v6772 - v6735)
  t194 = (v6788 - v6735)
  t195 = (v6790 - v6784)
  t196 = (v6806 + v6798)
  t197 = (v6808 * v6872)
  t198 = (v6784 + v6874)
  t199 = (v6878 + v6735)
  t200 = (v6865 - v6735)
  t201 = (v6888 - v6784)
  t202 = (v6896 - v6874)
  t203 = (v6912 - v6880)
  t204 = (v6936 + v6928)
  t205 = (v6880 + v5108)
  t206 = (v6962 + v6954)
  t207 = (v6999 * v7001)
  t208 = (v7007 | v6641)
  t209 = (v7022 | v6687)
  t210 = (v7031 * v7001)
  t211 = (v7046 * v7044)
  t212 = (v7048 + v7003)
  t213 = (v7038 * v6997)
  t214 = (v7064 * v7042)
  t215 = (v7081 + v7066)
  t216 = (v7097 + v7089)
  t217 = (v7107 * v7044)
  t218 = (v7099 + v7060)
  t219 = (v7109 + v7060)
  t220 = (v7052 + v7133)
  t221 = (v7129 - v7133)
  t222 = (v7145 * v7166)
  t223 = (v7173 + v7137)
  t224 = (v7207 - v7209)
  t225 = (v7248 * v7211)
  t226 = -(v7209)
  t227 = (v7263 - v7255)
  t228 = (v7279 + v7255)
  t229 = (v7211 - v7285)
  t230 = (v7293 * v7162)
  t231 = (v7285 + v7209)
  t232 = (v7305 + v7301)
  t233 = (v7301 + v7285)
  t234 = -(v7315)
  t235 = (v7356 * v7358)
  t236 = (v7364 * v7358)
  t237 = (v7374 * v7372)
  t238 = (v7376 + v7360)
  t239 = (v7366 * v7354)
  t240 = (v7392 * v7370)
  t241 = (v7370 * v7372)
  t242 = (v7394 + v7388)
  t243 = (v7419 + v7404)
  t244 = (v7421 + v7423)
  t245 = (v7425 + v7411)
  t246 = (v7388 - v7443)
  t247 = (v7447 + v7398)
  t248 = (v7380 + v7443)
  t249 = (v7411 + v7473)
  t250 = (v7480 - v7443)
  t251 = (v7496 * v7455)
  t252 = (v7463 + v7498)
  t253 = (v7488 - v7498)
  t254 = (v7455 - v7498)
  t255 = (v7510 + v7526)
  t256 = (v7502 + v7536)
  t257 = (v7518 - v7536)
  t258 = (v7548 * v7166)
  t259 = (v7556 + v7540)
  t260 = concat(0xffdfffefffff7f, (0x1 & ((v4086 == 0) ? 0x1 : 0x0)))
  t261 = concat(0xffdfffefffff7f, ((0x1 & ((v4086 == 0) ? 0x1 : 0x0)) & 0x72))
  t262 = zext<?>(v7635)
  t263 = (v7638 * v7572)
  t264 = (v7651 + v5162)
  t265 = (v7653 - v7668)
  t266 = (v7670 * v7687)
  t267 = (v7694 + v5658)
  t268 = (v7728 | v4198)
  t269 = (v7746 | v7685)
  t270 = (v7739 | v7748)
  t271 = (v7755 | v7730)
  t272 = (v7769 * v7762)
  t273 = (v7775 + v7771)
  t274 = (v7777 * v7668)
  t275 = (v7800 - v7473)
  t276 = (v7810 + v7802)
  t277 = (v7812 * v7687)
  t278 = (v7842 * v7844)
  t279 = (v7850 * v7844)
  t280 = (v7856 * v7852)
  t281 = (v7858 + v7846)
  t282 = (v7870 * v7844)
  t283 = (v7876 * v7852)
  t284 = (v7878 + v7872)
  t285 = (v7892 + v7882)
  t286 = (v7862 + v7908)
  t287 = (v7882 - v7908)
  t288 = (v7748 | v7029)
  t289 = (v7920 * v7928)
  t290 = (v7935 + v7912)
  t291 = (v8661 * v7687)
  t292 = (v8669 + v8652)
  t293 = (v8692 * v8694)
  t294 = (v8700 * v8694)
  t295 = (v8694 * v8706)
  t296 = (v8712 * v8708)
  t297 = (v8714 + v8696)
  t298 = (v8726 * v8708)
  t299 = (v8728 + v8702)
  t300 = (v8740 | v4937)
  t301 = (v8742 | v8749)
  t302 = (v8751 * v8732)
  t303 = (v8758 + v8718)
  t304 = zext<?>(v8854)
  t305 = concat(extract<63:8>(v8855), ((v4086 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v8865)
  t307 = zext<?>(v8868)
  t308 = (v8899 * v8799)
  t309 = (v8906 * v8787)
  t310 = extract<127:64>((zext<?>(v8906) * 0xffffffffffffffe0))
  t311 = (v8908 + v8913)
  t312 = (v8912 + v8783)
  t313 = (v8917 + zext<?>(v8927))
  t314 = (v8963 + v6512)
  t315 = (v8965 * v8706)
  t316 = (v8977 - v8973)
  t317 = (v8987 + v8979)
  t318 = (v8989 * v8749)
  t319 = (v9001 - v8973)
  t320 = (v9003 - v8997)
  t321 = (v9021 + v9019)
  t322 = (v8973 + v5108)
  t323 = (v9031 + v8997)
  t324 = (v9047 + v9039)
  t325 = (v9023 * v9057)
  t326 = (v9049 + v9059)
  t327 = (v9082 * v8706)
  t328 = (v9088 * v8706)
  t329 = (v9094 + v9090)
  t330 = (v9090 - v9104)
  t331 = (v9116 + v9108)
  t332 = (v9118 * v8749)
  t333 = (v9108 - v9126)
  t334 = (v9138 + v9130)
  t335 = (v9130 - v9148)
  t336 = (v9160 + v9152)
  t337 = (v9162 * v9057)
  t338 = (v9152 - v9170)
  t339 = (v9182 + v9174)
  t340 = (v9204 + v9196)
  t341 = (v9084 + v5134)
  t342 = (v9218 + v9104)
  t343 = (v9226 + v9126)
  t344 = (v9234 + v9148)
  t345 = (v9242 + v9170)
  t346 = (v9274 + v9266)
  t347 = (v9276 + v8485)
  t348 = zext<?>(v9376)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2054)
  t392 = extract<55:48>(v2054)
  t393 = extract<47:40>(v2054)
  t394 = extract<39:32>(v2054)
  t395 = extract<31:24>(v2054)
  t396 = extract<23:16>(v2054)
  t397 = extract<15:8>(v2054)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2247)
  t406 = extract<55:48>(v2247)
  t407 = extract<47:40>(v2247)
  t408 = extract<39:32>(v2247)
  t409 = extract<31:24>(v2247)
  t410 = extract<23:16>(v2247)
  t411 = extract<15:8>(v2247)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2053)
  t420 = extract<55:48>(v2053)
  t421 = extract<47:40>(v2053)
  t422 = extract<39:32>(v2053)
  t423 = extract<31:24>(v2053)
  t424 = extract<23:16>(v2053)
  t425 = extract<15:8>(v2053)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2875)
  t434 = extract<55:48>(v2875)
  t435 = extract<47:40>(v2875)
  t436 = extract<39:32>(v2875)
  t437 = extract<31:24>(v2875)
  t438 = extract<23:16>(v2875)
  t439 = extract<15:8>(v2875)
  t440 = extract<63:56>(v2873)
  t441 = extract<55:48>(v2873)
  t442 = extract<47:40>(v2873)
  t443 = extract<39:32>(v2873)
  t444 = extract<31:24>(v2873)
  t445 = extract<23:16>(v2873)
  t446 = extract<15:8>(v2873)
  t447 = extract<63:56>(v2979)
  t448 = extract<55:48>(v2979)
  t449 = extract<47:40>(v2979)
  t450 = extract<39:32>(v2979)
  t451 = extract<31:24>(v2979)
  t452 = extract<23:16>(v2979)
  t453 = extract<15:8>(v2979)
  t454 = extract<63:56>(v3400)
  t455 = extract<55:48>(v3400)
  t456 = extract<47:40>(v3400)
  t457 = extract<39:32>(v3400)
  t458 = extract<31:24>(v3400)
  t459 = extract<23:16>(v3400)
  t460 = extract<15:8>(v3400)
  t461 = extract<63:56>(v3429)
  t462 = extract<55:48>(v3429)
  t463 = extract<47:40>(v3429)
  t464 = extract<39:32>(v3429)
  t465 = extract<31:24>(v3429)
  t466 = extract<23:16>(v3429)
  t467 = extract<15:8>(v3429)
  t468 = extract<63:56>(v3767)
  t469 = extract<55:48>(v3767)
  t470 = extract<47:40>(v3767)
  t471 = extract<39:32>(v3767)
  t472 = extract<31:24>(v3767)
  t473 = extract<23:16>(v3767)
  t474 = extract<15:8>(v3767)
  t475 = extract<63:56>(v3474)
  t476 = extract<55:48>(v3474)
  t477 = extract<47:40>(v3474)
  t478 = extract<39:32>(v3474)
  t479 = extract<31:24>(v3474)
  t480 = extract<23:16>(v3474)
  t481 = extract<15:8>(v3474)
  t482 = extract<31:0>(v4088)
  t483 = ((v4086 == 1) ? 0x1 : 0x0)
  t484 = ((v4086 == 0) ? 0x1 : 0x0)
  t485 = (v4067 - v4104)
  t486 = (v4058 - v4143)
  t487 = extract<63:56>(v3631)
  t488 = extract<55:48>(v3631)
  t489 = extract<47:40>(v3631)
  t490 = extract<39:32>(v3631)
  t491 = extract<31:24>(v3631)
  t492 = extract<23:16>(v3631)
  t493 = extract<15:8>(v3631)
  t494 = (extract<31:0>(v4180) & extract<31:0>(v4254))
  t495 = extract<63:56>(v4308)
  t496 = extract<55:48>(v4308)
  t497 = extract<47:40>(v4308)
  t498 = extract<39:32>(v4308)
  t499 = extract<31:24>(v4307)
  t500 = extract<23:16>(v4307)
  t501 = extract<15:8>(v4307)
  t502 = extract<63:56>(v4065)
  t503 = extract<55:48>(v4065)
  t504 = extract<47:40>(v4065)
  t505 = extract<39:32>(v4065)
  t506 = extract<31:24>(v4065)
  t507 = extract<23:16>(v4065)
  t508 = extract<15:8>(v4065)
  t509 = extract<63:56>(v4366)
  t510 = extract<55:48>(v4366)
  t511 = extract<47:40>(v4366)
  t512 = extract<39:32>(v4366)
  t513 = extract<31:24>(v4366)
  t514 = extract<23:16>(v4366)
  t515 = extract<15:8>(v4366)
  t516 = extract<63:56>(v4462)
  t517 = extract<55:48>(v4462)
  t518 = extract<47:40>(v4462)
  t519 = extract<39:32>(v4462)
  t520 = extract<31:24>(v4462)
  t521 = extract<23:16>(v4462)
  t522 = extract<15:8>(v4462)
  t523 = (0x1 & v4307)
  t524 = extract<63:56>(v4613)
  t525 = extract<55:48>(v4613)
  t526 = extract<47:40>(v4613)
  t527 = extract<39:32>(v4613)
  t528 = extract<31:24>(v4612)
  t529 = extract<23:16>(v4612)
  t530 = extract<15:8>(v4612)
  t531 = (v4090 & 0x1)
  t532 = extract<63:56>(v4652)
  t533 = extract<55:48>(v4652)
  t534 = extract<47:40>(v4652)
  t535 = extract<39:32>(v4652)
  t536 = extract<31:24>(v4651)
  t537 = extract<23:16>(v4651)
  t538 = extract<15:8>(v4651)
  t539 = extract<63:56>(v4937)
  t540 = extract<55:48>(v4937)
  t541 = extract<47:40>(v4937)
  t542 = extract<39:32>(v4937)
  t543 = extract<63:56>(v5076)
  t544 = extract<55:48>(v5076)
  t545 = extract<47:40>(v5076)
  t546 = extract<39:32>(v5076)
  t547 = extract<31:24>(v5076)
  t548 = extract<23:16>(v5076)
  t549 = extract<15:8>(v5076)
  t550 = extract<63:56>(v5093)
  t551 = extract<55:48>(v5093)
  t552 = extract<47:40>(v5093)
  t553 = extract<39:32>(v5093)
  t554 = extract<31:24>(v5093)
  t555 = extract<23:16>(v5093)
  t556 = extract<15:8>(v5093)
  t557 = extract<63:56>(v5121)
  t558 = extract<55:48>(v5121)
  t559 = extract<47:40>(v5121)
  t560 = extract<39:32>(v5121)
  t561 = extract<31:24>(v5121)
  t562 = extract<23:16>(v5121)
  t563 = extract<15:8>(v5121)
  t564 = extract<63:56>(v5136)
  t565 = extract<55:48>(v5136)
  t566 = extract<47:40>(v5136)
  t567 = extract<39:32>(v5136)
  t568 = extract<31:24>(v5136)
  t569 = extract<23:16>(v5136)
  t570 = extract<15:8>(v5136)
  t571 = extract<63:56>(v5149)
  t572 = extract<55:48>(v5149)
  t573 = extract<47:40>(v5149)
  t574 = extract<39:32>(v5149)
  t575 = extract<31:24>(v5149)
  t576 = extract<23:16>(v5149)
  t577 = extract<15:8>(v5149)
  t578 = extract<63:56>(v5162)
  t579 = extract<55:48>(v5162)
  t580 = extract<47:40>(v5162)
  t581 = extract<39:32>(v5162)
  t582 = extract<31:24>(v5162)
  t583 = extract<23:16>(v5162)
  t584 = extract<15:8>(v5162)
  t585 = extract<63:56>(v5188)
  t586 = extract<55:48>(v5188)
  t587 = extract<47:40>(v5188)
  t588 = extract<39:32>(v5188)
  t589 = extract<31:24>(v5188)
  t590 = extract<23:16>(v5188)
  t591 = extract<15:8>(v5188)
  t592 = extract<63:56>(v6344)
  t593 = extract<55:48>(v6344)
  t594 = extract<47:40>(v6344)
  t595 = extract<39:32>(v6344)
  t596 = extract<31:24>(v6344)
  t597 = extract<23:16>(v6344)
  t598 = extract<15:8>(v6344)
  t599 = extract<63:56>(v6512)
  t600 = extract<55:48>(v6512)
  t601 = extract<47:40>(v6512)
  t602 = extract<39:32>(v6512)
  t603 = extract<31:24>(v6512)
  t604 = extract<23:16>(v6512)
  t605 = extract<15:8>(v6512)
  t606 = (extract<31:0>(v6558) & extract<31:0>(v6556))
  t607 = extract<63:56>(v6619)
  t608 = extract<55:48>(v6619)
  t609 = extract<47:40>(v6619)
  t610 = extract<39:32>(v6619)
  t611 = extract<31:24>(v6619)
  t612 = extract<23:16>(v6619)
  t613 = extract<15:8>(v6619)
  t614 = extract<63:56>(v6978)
  t615 = extract<55:48>(v6978)
  t616 = extract<47:40>(v6978)
  t617 = extract<39:32>(v6978)
  t618 = extract<31:24>(v6978)
  t619 = extract<23:16>(v6978)
  t620 = extract<15:8>(v6978)
  t621 = extract<63:56>(v6641)
  t622 = extract<55:48>(v6641)
  t623 = extract<47:40>(v6641)
  t624 = extract<39:32>(v6641)
  t625 = extract<31:24>(v6560)
  t626 = extract<23:16>(v6560)
  t627 = extract<15:8>(v6560)
  t628 = extract<63:56>(v7177)
  t629 = extract<55:48>(v7177)
  t630 = extract<47:40>(v7177)
  t631 = extract<39:32>(v7177)
  t632 = extract<31:24>(v7177)
  t633 = extract<23:16>(v7177)
  t634 = extract<15:8>(v7177)
  t635 = extract<63:56>(v7335)
  t636 = extract<55:48>(v7335)
  t637 = extract<47:40>(v7335)
  t638 = extract<39:32>(v7335)
  t639 = extract<31:24>(v7335)
  t640 = extract<23:16>(v7335)
  t641 = extract<15:8>(v7335)
  t642 = ((0x1 & ((v4086 == 0) ? 0x1 : 0x0)) & 0x72)
  t643 = zext<?>(v7634)
  t644 = extract<63:56>(v7687)
  t645 = extract<55:48>(v7687)
  t646 = extract<47:40>(v7687)
  t647 = extract<39:32>(v7687)
  t648 = extract<63:56>(v7709)
  t649 = extract<55:48>(v7709)
  t650 = extract<47:40>(v7709)
  t651 = extract<39:32>(v7709)
  t652 = extract<31:24>(v7709)
  t653 = extract<23:16>(v7709)
  t654 = extract<15:8>(v7709)
  t655 = extract<63:56>(v7785)
  t656 = extract<55:48>(v7785)
  t657 = extract<47:40>(v7785)
  t658 = extract<39:32>(v7785)
  t659 = extract<31:24>(v7785)
  t660 = extract<23:16>(v7785)
  t661 = extract<15:8>(v7785)
  t662 = extract<63:56>(v7947)
  t663 = extract<55:48>(v7947)
  t664 = extract<47:40>(v7947)
  t665 = extract<39:32>(v7947)
  t666 = extract<31:24>(v7947)
  t667 = extract<23:16>(v7947)
  t668 = extract<15:8>(v7947)
  t669 = extract<63:56>(v8485)
  t670 = extract<55:48>(v8485)
  t671 = extract<47:40>(v8485)
  t672 = extract<39:32>(v8485)
  t673 = extract<31:24>(v8485)
  t674 = extract<23:16>(v8485)
  t675 = extract<15:8>(v8485)
  t676 = extract<63:56>(v8498)
  t677 = extract<55:48>(v8498)
  t678 = extract<47:40>(v8498)
  t679 = extract<39:32>(v8498)
  t680 = extract<31:24>(v8498)
  t681 = extract<23:16>(v8498)
  t682 = extract<15:8>(v8498)
  t683 = extract<63:56>(v8511)
  t684 = extract<55:48>(v8511)
  t685 = extract<47:40>(v8511)
  t686 = extract<39:32>(v8511)
  t687 = extract<31:24>(v8511)
  t688 = extract<23:16>(v8511)
  t689 = extract<15:8>(v8511)
  t690 = extract<63:56>(v7560)
  t691 = extract<55:48>(v7560)
  t692 = extract<47:40>(v7560)
  t693 = extract<39:32>(v7560)
  t694 = extract<31:24>(v7560)
  t695 = extract<23:16>(v7560)
  t696 = extract<15:8>(v7560)
  t697 = extract<63:56>(v8535)
  t698 = extract<55:48>(v8535)
  t699 = extract<47:40>(v8535)
  t700 = extract<39:32>(v8535)
  t701 = extract<31:24>(v8535)
  t702 = extract<23:16>(v8535)
  t703 = extract<15:8>(v8535)
  t704 = extract<63:56>(v8548)
  t705 = extract<55:48>(v8548)
  t706 = extract<47:40>(v8548)
  t707 = extract<39:32>(v8548)
  t708 = extract<31:24>(v8548)
  t709 = extract<23:16>(v8548)
  t710 = extract<15:8>(v8548)
  t711 = extract<63:56>(v8561)
  t712 = extract<55:48>(v8561)
  t713 = extract<47:40>(v8561)
  t714 = extract<39:32>(v8561)
  t715 = extract<31:24>(v8561)
  t716 = extract<23:16>(v8561)
  t717 = extract<15:8>(v8561)
  t718 = extract<63:56>(v7834)
  t719 = extract<55:48>(v7834)
  t720 = extract<47:40>(v7834)
  t721 = extract<39:32>(v7834)
  t722 = extract<31:24>(v7834)
  t723 = extract<23:16>(v7834)
  t724 = extract<15:8>(v7834)
  t725 = extract<63:56>(v7939)
  t726 = extract<55:48>(v7939)
  t727 = extract<47:40>(v7939)
  t728 = extract<39:32>(v7939)
  t729 = extract<31:24>(v7939)
  t730 = extract<23:16>(v7939)
  t731 = extract<15:8>(v7939)
  t732 = extract<63:56>(v8596)
  t733 = extract<55:48>(v8596)
  t734 = extract<47:40>(v8596)
  t735 = extract<39:32>(v8596)
  t736 = extract<31:24>(v8596)
  t737 = extract<23:16>(v8596)
  t738 = extract<15:8>(v8596)
  t739 = extract<63:56>(v8609)
  t740 = extract<55:48>(v8609)
  t741 = extract<47:40>(v8609)
  t742 = extract<39:32>(v8609)
  t743 = extract<31:24>(v8609)
  t744 = extract<23:16>(v8609)
  t745 = extract<15:8>(v8609)
  t746 = extract<63:56>(v8673)
  t747 = extract<55:48>(v8673)
  t748 = extract<47:40>(v8673)
  t749 = extract<39:32>(v8673)
  t750 = extract<31:24>(v8673)
  t751 = extract<23:16>(v8673)
  t752 = extract<15:8>(v8673)
  t753 = extract<63:56>(v8762)
  t754 = extract<55:48>(v8762)
  t755 = extract<47:40>(v8762)
  t756 = extract<39:32>(v8762)
  t757 = extract<31:24>(v8762)
  t758 = extract<23:16>(v8762)
  t759 = extract<15:8>(v8762)
  t760 = zext<?>(v8864)
  t761 = (v8865 & 0x1)
  t762 = extract<63:56>(v8933)
  t763 = extract<55:48>(v8933)
  t764 = extract<47:40>(v8933)
  t765 = extract<39:32>(v8933)
  t766 = extract<31:24>(v8933)
  t767 = extract<23:16>(v8933)
  t768 = extract<15:8>(v8933)
  t769 = extract<63:56>(v8925)
  t770 = extract<55:48>(v8925)
  t771 = extract<47:40>(v8925)
  t772 = extract<39:32>(v8925)
  t773 = extract<31:24>(v8925)
  t774 = extract<23:16>(v8925)
  t775 = extract<15:8>(v8925)
  t776 = extract<63:56>(v9063)
  t777 = extract<55:48>(v9063)
  t778 = extract<47:40>(v9063)
  t779 = extract<39:32>(v9063)
  t780 = extract<31:24>(v9063)
  t781 = extract<23:16>(v9063)
  t782 = extract<15:8>(v9063)
  t783 = concat(v8942, v8943, v8944, v8945, v8946, v8947, v8948, v8949, v8953, v8954, v8955, v8956, v8957, v8958, v8959, v8960)
  t784 = extract<7:0>(v9372)
  t785 = (0x2 * extract<7:0>(v9372))
  t786 = (0x3 * extract<7:0>(v9372))
  t787 = (0x4 * extract<7:0>(v9372))
  t788 = (0x5 * extract<7:0>(v9372))
  t789 = (0x6 * extract<7:0>(v9372))
  t790 = (0x7 * extract<7:0>(v9372))
  t791 = (0x8 * extract<7:0>(v9372))
  t792 = (0x9 * extract<7:0>(v9372))
  t793 = (0xa * extract<7:0>(v9372))
  t794 = (0xb * extract<7:0>(v9372))
  t795 = (0xc * extract<7:0>(v9372))
  t796 = (0xd * extract<7:0>(v9372))
  t797 = (0xe * extract<7:0>(v9372))
  t798 = (0xf * extract<7:0>(v9372))
  t799 = (0x10 * extract<7:0>(v9372))
  t800 = (0x11 * extract<7:0>(v9372))
  t801 = (0x12 * extract<7:0>(v9372))
  t802 = (0x13 * extract<7:0>(v9372))
  t803 = (0x14 * extract<7:0>(v9372))
  t804 = (0x15 * extract<7:0>(v9372))
  t805 = (0x16 * extract<7:0>(v9372))
  t806 = (0x17 * extract<7:0>(v9372))
  t807 = (0x18 * extract<7:0>(v9372))
  t808 = (0x19 * extract<7:0>(v9372))
  t809 = (0x1a * extract<7:0>(v9372))
  t810 = (0x1b * extract<7:0>(v9372))
  t811 = (0x1c * extract<7:0>(v9372))
  t812 = (0x1d * extract<7:0>(v9372))
  t813 = (0x1e * extract<7:0>(v9372))
  t814 = (0x1f * extract<7:0>(v9372))
  t815 = (0x20 * extract<7:0>(v9372))
  t816 = (0x21 * extract<7:0>(v9372))
  t817 = (0x22 * extract<7:0>(v9372))
  t818 = (0x23 * extract<7:0>(v9372))
  t819 = (0x24 * extract<7:0>(v9372))
  t820 = (0x25 * extract<7:0>(v9372))
  t821 = (0x26 * extract<7:0>(v9372))
  t822 = (0x27 * extract<7:0>(v9372))
  t823 = (0x28 * extract<7:0>(v9372))
  t824 = (0x29 * extract<7:0>(v9372))
  t825 = (0x2a * extract<7:0>(v9372))
  t826 = (0x2b * extract<7:0>(v9372))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016fde2: mov rax, qword ptr [r12]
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

    // 0x180457cc3: and r14d, edx
    r14 = t124;

    // 0x180457cd0: mov r9, qword ptr [rbp - 0x78]
    r9 = v3338;

    // 0x180457cff: mov rsi, rdi
    rsi = v4484;

    // 0x180457d02: xor rsi, rdx
    rsi = v4718;

    // 0x180457d09: mov rcx, rsi
    rcx = v4729;

    // 0x180457d10: mov r13, rsi
    r13 = v4729;

    // 0x180457d24: mov rdx, r8
    rdx = v4582;

    // 0x180457d3b: sete al
    rax = t125;

    // 0x180457d4b: xor rdi, r8
    rdi = v4805;

    // 0x180457d52: mov rcx, rdi
    rcx = v4814;

    // 0x180457d59: mov r13, rdi
    r13 = v4814;

    // 0x180457d8d: or rbx, qword ptr [rbp - 0x28]
    rbx = t126;

    // 0x180457d91: or r10, rbx
    r10 = t127;

    // 0x180457da0: or r14, rcx
    r14 = v4652;

    // 0x180457dc0: mov rsi, rdx
    rsi = v4955;

    // 0x180457dc3: or rsi, rcx
    rsi = v4981;

    // 0x180457dcd: mov rcx, rsi
    rcx = v4983;

    // 0x180457ddb: or r10, rcx
    r10 = t128;

    // 0x180457dde: or r10, r14
    r10 = t129;

    // 0x180457de1: or r10, qword ptr [rbp - 0xa0]
    r10 = t130;

    // 0x180457df2: imul rcx, r10
    rcx = t131;

    // 0x180457e00: add rdx, rcx
    rdx = t132;

    // 0x180457e0d: imul rcx, r10
    rcx = t133;

    // 0x180457e1b: add rsi, rcx
    rsi = t134;

    // 0x180457e1e: mov rax, qword ptr [rbp - 0x100]
    rax = v2673;

    // 0x180457e25: imul rdx, qword ptr [rax + 0x120]
    rdx = t135;

    // 0x180457e3b: imul rsi, qword ptr [rax + 0x138]
    rsi = t136;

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
    rax = v5261;

    // 0x180457efa: mov r11, qword ptr [rbp - 0x10]
    r11 = v3292;

    // 0x180457f16: mov r8, r9
    r8 = v5308;

    // 0x180457f27: mov r13, r12
    r13 = v5134;

    // 0x180457f30: sub rbx, rdx
    rbx = v5335;

    // 0x180457f3d: add rdi, rdx
    rdi = v5351;

    // 0x180457f40: or r8, qword ptr [rbp - 0x78]
    r8 = v3338;

    // 0x180457f48: add rdi, rbx
    rdi = v5370;

    // 0x180457f66: mov rdi, rcx
    rdi = v5261;

    // 0x180457f69: mov r10, qword ptr [rbp - 0x18]
    r10 = v5175;

    // 0x180457f92: sub rsi, r12
    rsi = v5448;

    // 0x180457f98: add rdx, r12
    rdx = v5464;

    // 0x180457f9f: add rdx, rsi
    rdx = v5472;

    // 0x180457fd4: sub rsi, rax
    rsi = v5540;

    // 0x180457fda: add rdx, rax
    rdx = v5560;

    // 0x180457fe1: add rdx, rsi
    rdx = v5568;

    // 0x18045801c: sub rbx, rax
    rbx = v5628;

    // 0x18045803a: add rax, rdx
    rax = v5658;

    // 0x180458062: mov r8, qword ptr [rbp - 0x50]
    r8 = v3631;

    // 0x180458066: mov rdx, r8
    rdx = v5739;

    // 0x180458070: sub rdx, r10
    rdx = t137;

    // 0x180458073: mov rsi, rcx
    rsi = v5261;

    // 0x180458076: sub rsi, r8
    rsi = t138;

    // 0x18045807d: add rsi, rdx
    rsi = v5745;

    // 0x180458080: mov rdx, rcx
    rdx = v5261;

    // 0x180458086: mov r11, qword ptr [rbp - 0x48]
    r11 = v4308;

    // 0x18045808a: imul rax, r11
    rax = t139;

    // 0x18045808e: add rax, rdx
    rax = t140;

    // 0x180458091: mov r8, qword ptr [rbp - 0x20]
    r8 = v2856;

    // 0x180458095: imul rax, r8
    rax = v5791;

    // 0x180458099: sub rsi, rax
    rsi = t141;

    // 0x18045809c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3368;

    // 0x1804580a3: imul rsi, r9
    rsi = v5805;

    // 0x1804580a7: add rsi, rax
    rsi = t142;

    // 0x1804580aa: lea rax, [rsi + rbp]
    rax = t143;

    // 0x1804580ae: add rax, -0xd0
    rax = t144;

    // 0x1804580b4: neg rsi
    rsi = t145;

    // 0x1804580b7: mov r14, qword ptr [rbp - 0x78]
    r14 = v3338;

    // 0x1804580c3: mov rax, rbx
    rax = v5851;

    // 0x1804580c9: imul rax, r11
    rax = t146;

    // 0x1804580cd: add rax, rdx
    rax = t147;

    // 0x1804580d0: imul rax, r8
    rax = v5867;

    // 0x1804580e5: mov r8, rbx
    r8 = v5851;

    // 0x1804580ff: or r8, rsi
    r8 = v5892;

    // 0x180458105: mov rsi, rbx
    rsi = v5851;

    // 0x180458127: or r8, rdx
    r8 = v5992;

    // 0x18045812a: mov rdx, rcx
    rdx = v5261;

    // 0x180458133: mov r12, qword ptr [rbp - 0x10]
    r12 = v3292;

    // 0x18045813b: sub r8, rax
    r8 = t148;

    // 0x18045813e: add r8, rdx
    r8 = v6030;

    // 0x180458141: imul r8, r9
    r8 = v6038;

    // 0x180458145: mov r11, r9
    r11 = v5813;

    // 0x180458148: add r8, rax
    r8 = t149;

    // 0x18045814b: lea rax, [r8 + rbp]
    rax = t150;

    // 0x18045814f: add rax, -0xd0
    rax = t151;

    // 0x180458155: neg r8
    r8 = t152;

    // 0x180458158: mov r10, r14
    r10 = v5845;

    // 0x180458185: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x18045819e: add rdx, rbx
    rdx = v6149;

    // 0x1804581a1: imul rdx, qword ptr [rbp - 0x48]
    rdx = t153;

    // 0x1804581b6: mov r8, qword ptr [rbp - 0x38]
    r8 = v2873;

    // 0x1804581ba: sub rcx, r8
    rcx = t154;

    // 0x1804581bd: add rcx, rdx
    rcx = t155;

    // 0x1804581e1: add r13, r8
    r13 = t156;

    // 0x1804581e4: mov r12, qword ptr [rbp - 0x18]
    r12 = v5175;

    // 0x1804581e8: mov rdi, r12
    rdi = v6244;

    // 0x1804581eb: sub rdi, r13
    rdi = t157;

    // 0x1804581ee: add rdi, rdx
    rdi = t158;

    // 0x1804581f1: add rdi, rsi
    rdi = v6256;

    // 0x1804581f4: mov r8, qword ptr [rbp - 0x20]
    r8 = v2856;

    // 0x1804581f8: imul rcx, r8
    rcx = v6197;

    // 0x1804581fc: sub rdi, rcx
    rdi = t159;

    // 0x180458209: add rdx, rdi
    rdx = t160;

    // 0x18045820c: add rax, qword ptr [rbp - 0x80]
    rax = t161;

    // 0x180458210: sub rax, rcx
    rax = t162;

    // 0x180458213: add r13, rcx
    r13 = t163;

    // 0x180458216: imul rdx, r11
    rdx = v6288;

    // 0x18045821a: sub rax, rdx
    rax = t164;

    // 0x18045821d: add r13, rdx
    r13 = t165;

    // 0x180458224: add r13, rax
    r13 = v6332;

    // 0x180458248: imul rdx, r8
    rdx = v6382;

    // 0x18045826f: imul rcx, r11
    rcx = v6412;

    // 0x180458273: add rax, rcx
    rax = v6438;

    // 0x180458287: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3631;

    // 0x18045828b: xor rdx, rax
    rdx = t166;

    // 0x18045828e: imul rdx, rax
    rdx = t167;

    // 0x180458292: mov rcx, rdx
    rcx = v6472;

    // 0x180458295: shr rcx, 0x3c
    rcx = t168;

    // 0x180458299: mov rsi, rdx
    rsi = v6472;

    // 0x18045829c: shr rsi, 0x20
    rsi = t169;

    // 0x1804582a0: shr rsi, cl
    rsi = t170;

    // 0x1804582a3: xor rsi, rdx
    rsi = t171;

    // 0x1804582a6: imul rsi, rax
    rsi = t172;

    // 0x1804582aa: xor rsi, qword ptr [rbp - 0x128]
    rsi = t173;

    // 0x1804582bf: add rax, rsi
    rax = t174;

    // 0x1804582c4: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4462;

    // 0x1804582cb: or rdx, qword ptr [rbp - 0x138]
    rdx = t175;

    // 0x1804582d2: sete cl
    rcx = t176;

    // 0x1804582d5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4128;

    // 0x1804582d9: and esi, ecx
    rsi = t177;

    // 0x1804582e5: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3429;

    // 0x1804582ec: xor rdi, rdx
    rdi = t178;

    // 0x1804582ef: imul rdi, rdx
    rdi = t179;

    // 0x1804582f3: mov rcx, rdi
    rcx = v6579;

    // 0x1804582f6: shr rcx, 0x3c
    rcx = t180;

    // 0x1804582fa: mov r8, rdi
    r8 = v6579;

    // 0x1804582fd: shr r8, 0x20
    r8 = t181;

    // 0x180458301: shr r8, cl
    r8 = t182;

    // 0x180458304: xor r8, rdi
    r8 = t183;

    // 0x180458307: imul r8, rdx
    r8 = t184;

    // 0x18045830b: xor r8, qword ptr [rbp - 0x158]
    r8 = t185;

    // 0x180458316: imul rax, rsi
    rax = t186;

    // 0x18045831a: mov r9, rsi
    r9 = v6561;

    // 0x180458327: sub rdi, rax
    rdi = t187;

    // 0x18045832a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4592;

    // 0x18045832e: imul rdi, rbx
    rdi = v6645;

    // 0x180458332: add rdi, rax
    rdi = t188;

    // 0x180458335: mov rax, r8
    rax = v6619;

    // 0x180458338: sub rax, rdi
    rax = t189;

    // 0x180458345: add rdx, rax
    rdx = t190;

    // 0x180458348: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4613;

    // 0x18045834f: imul rdx, r15
    rdx = t191;

    // 0x18045835d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x180458361: mov rsi, r10
    rsi = v6695;

    // 0x180458364: xor rsi, rax
    rsi = v6693;

    // 0x18045836b: mov rcx, rsi
    rcx = v6706;

    // 0x180458372: mov r8, rsi
    r8 = v6706;

    // 0x18045837c: add rdx, rdi
    rdx = t192;

    // 0x18045839b: sub rax, rdx
    rax = t193;

    // 0x18045839e: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4955;

    // 0x1804583a5: imul rax, r13
    rax = v6774;

    // 0x1804583a9: mov rcx, r8
    rcx = v6754;

    // 0x1804583ac: sub rcx, rdx
    rcx = t194;

    // 0x1804583af: sub rcx, rax
    rcx = t195;

    // 0x1804583bc: add rdi, rcx
    rdi = t196;

    // 0x1804583c9: xor r10, rsi
    r10 = v6816;

    // 0x1804583d0: mov rcx, r10
    rcx = v6825;

    // 0x1804583d7: mov r11, r10
    r11 = v6825;

    // 0x1804583ef: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4652;

    // 0x1804583f6: imul rdi, r8
    rdi = t197;

    // 0x1804583fa: lea rcx, [rax + rdi]
    rcx = t198;

    // 0x1804583fe: add rcx, rdx
    rcx = t199;

    // 0x180458401: sub r11, rdx
    r11 = t200;

    // 0x180458404: sub r11, rax
    r11 = t201;

    // 0x180458407: sub r11, rdi
    r11 = t202;

    // 0x180458414: sub rax, rcx
    rax = t203;

    // 0x180458417: mov r10, qword ptr [rbp - 0x98]
    r10 = v4968;

    // 0x180458422: sub r11, rax
    r11 = v6904;

    // 0x18045842f: add rdx, r11
    rdx = t204;

    // 0x180458432: add rcx, qword ptr [rbp - 0xf0]
    rcx = t205;

    // 0x180458439: add rcx, rax
    rcx = v6946;

    // 0x180458446: add rax, rcx
    rax = t206;

    // 0x180458449: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4919;

    // 0x180458454: add rax, rdx
    rax = v6964;

    // 0x18045846c: mov rax, qword ptr [rbp - 0x90]
    rax = v5121;

    // 0x180458473: imul rdi, rax
    rdi = t207;

    // 0x180458477: mov rcx, rbx
    rcx = v6653;

    // 0x18045847a: mov r14, r9
    r14 = v6641;

    // 0x180458481: or rcx, r9
    rcx = t208;

    // 0x180458484: mov r9, r15
    r9 = v6687;

    // 0x180458487: or rcx, r15
    rcx = t209;

    // 0x18045848a: imul rcx, rax
    rcx = t210;

    // 0x18045848e: mov rbx, rax
    rbx = v7001;

    // 0x18045849b: mov rax, rcx
    rax = v7038;

    // 0x18045849e: imul rax, rdx
    rax = t211;

    // 0x1804584a2: add rax, rdi
    rax = t212;

    // 0x1804584a5: imul rcx, rsi
    rcx = t213;

    // 0x1804584ad: imul rsi, rbx
    rsi = t214;

    // 0x1804584bb: mov r15, qword ptr [rbp - 0x40]
    r15 = v2796;

    // 0x1804584c5: add rdi, rsi
    rdi = t215;

    // 0x1804584d2: add rsi, rdi
    rsi = t216;

    // 0x1804584d5: mov rdi, rbx
    rdi = v7042;

    // 0x1804584d8: imul rdi, rdx
    rdi = t217;

    // 0x1804584dc: add rsi, rcx
    rsi = t218;

    // 0x1804584df: add rdi, rcx
    rdi = t219;

    // 0x1804584e2: mov rcx, rdi
    rcx = v7121;

    // 0x1804584e5: mov rdi, r13
    rdi = v6782;

    // 0x1804584e8: imul rsi, r13
    rsi = v7113;

    // 0x1804584ec: add rax, rsi
    rax = t220;

    // 0x1804584ef: sub rcx, rsi
    rcx = t221;

    // 0x1804584f2: mov rdx, r11
    rdx = v6972;

    // 0x1804584f5: or rdx, r10
    rdx = v6922;

    // 0x1804584f8: mov rsi, r8
    rsi = v6872;

    // 0x1804584fb: mov r10, r8
    r10 = v6872;

    // 0x1804584fe: or r10, rdx
    r10 = v7164;

    // 0x180458501: imul rcx, r10
    rcx = t222;

    // 0x180458505: add rcx, rax
    rcx = t223;

    // 0x180458512: mov r12, r15
    r12 = v7072;

    // 0x180458517: mov r11, qword ptr [rbp - 0x28]
    r11 = v5136;

    // 0x18045851b: mov r15, qword ptr [rbp - 0x58]
    r15 = v5162;

    // 0x18045851f: sub r11, r15
    r11 = t224;

    // 0x18045852c: mov rax, qword ptr [rbp - 0x108]
    rax = v2826;

    // 0x180458533: or rax, rbx
    rax = v7232;

    // 0x180458536: or rax, r9
    rax = v7029;

    // 0x180458539: imul rax, r11
    rax = t225;

    // 0x18045853d: mov r13, qword ptr [rbp - 0x60]
    r13 = v2794;

    // 0x180458541: mov rcx, r13
    rcx = v7259;

    // 0x180458544: sub rcx, r15
    rcx = t226;

    // 0x180458547: sub rcx, rax
    rcx = t227;

    // 0x18045854a: imul rcx, rdi
    rcx = v7271;

    // 0x18045854e: mov r8, rdi
    r8 = v7131;

    // 0x180458551: add rcx, rax
    rcx = t228;

    // 0x180458554: sub r11, rcx
    r11 = t229;

    // 0x180458557: imul r11, rsi
    r11 = t230;

    // 0x18045855b: lea rax, [rcx + r15]
    rax = t231;

    // 0x18045855f: add rax, r11
    rax = t232;

    // 0x180458562: add r11, rcx
    r11 = t233;

    // 0x180458565: neg r11
    r11 = t234;

    // 0x18045856c: add r11, rax
    r11 = v7307;

    // 0x180458581: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5149;

    // 0x180458588: imul rcx, rsi
    rcx = t235;

    // 0x18045858c: mov r15, r14
    r15 = v7009;

    // 0x18045858f: imul r15, rsi
    r15 = t236;

    // 0x180458593: mov r14, rsi
    r14 = v7358;

    // 0x1804585a0: mov r11, r15
    r11 = v7366;

    // 0x1804585a3: imul r11, rsi
    r11 = t237;

    // 0x1804585a7: add r11, rcx
    r11 = t238;

    // 0x1804585aa: imul r15, rax
    r15 = t239;

    // 0x1804585b2: imul rax, r14
    rax = t240;

    // 0x1804585b6: imul r14, rsi
    r14 = t241;

    // 0x1804585c7: add rax, r15
    rax = t242;

    // 0x1804585ca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2873;

    // 0x1804585ce: lea rdi, [rsi + rcx]
    rdi = t243;

    // 0x1804585dc: add rdi, rsi
    rdi = t244;

    // 0x1804585df: add rdi, rax
    rdi = t245;

    // 0x1804585e2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4592;

    // 0x1804585e6: imul rdi, rsi
    rdi = v7433;

    // 0x1804585ea: sub r15, rdi
    r15 = t246;

    // 0x1804585ed: add r15, r14
    r15 = t247;

    // 0x1804585f0: add r11, rdi
    r11 = t248;

    // 0x180458600: add rax, r14
    rax = t249;

    // 0x180458603: sub rax, rdi
    rax = t250;

    // 0x180458606: mov rdi, r9
    rdi = v7029;

    // 0x180458609: imul rdi, r15
    rdi = t251;

    // 0x18045860d: add r11, rdi
    r11 = t252;

    // 0x180458610: sub rax, rdi
    rax = t253;

    // 0x180458613: sub r15, rdi
    r15 = t254;

    // 0x180458620: add rax, rdi
    rax = t255;

    // 0x180458623: imul rax, r8
    rax = v7528;

    // 0x180458627: add r11, rax
    r11 = t256;

    // 0x18045862a: sub r15, rax
    r15 = t257;

    // 0x18045862d: imul r15, r10
    r15 = t258;

    // 0x180458631: add r15, r11
    r15 = t259;

    // 0x180458634: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3400;

    // 0x18045863b: mov r12, r13
    r12 = v7259;

    // 0x18045863e: sub rdi, r13
    rdi = v7568;

    // 0x180458641: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3261;

    // 0x180458652: and al, byte ptr [rbp - 1]
    rax = t260;

    // 0x180458655: mov r10, qword ptr [rbp - 0x150]
    r10 = v5308;

    // 0x18045865c: or al, r10b
    rax = t260;

    // 0x18045865f: mov r13, qword ptr [rbp - 0x10]
    r13 = v7219;

    // 0x18045866a: and al, r13b
    rax = t261;

    // 0x18045866d: movzx eax, al
    rax = t262;

    // 0x180458670: or rax, rdx
    rax = v7636;

    // 0x180458673: imul rax, rdi
    rax = t263;

    // 0x180458677: mov r11, rax
    r11 = v7645;

    // 0x18045867a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5603;

    // 0x18045867e: add rdx, qword ptr [rbp - 0x58]
    rdx = t264;

    // 0x180458682: or rbx, r10
    rbx = v7598;

    // 0x180458685: mov r8, qword ptr [rbp - 0x18]
    r8 = v5175;

    // 0x180458689: sub rdx, r8
    rdx = t265;

    // 0x18045868c: or rbx, qword ptr [rbp - 0x98]
    rbx = v4968;

    // 0x180458693: mov rax, qword ptr [rbp - 0xf8]
    rax = v4937;

    // 0x18045869a: or rbx, rax
    rbx = v7685;

    // 0x18045869d: imul rdx, rbx
    rdx = t266;

    // 0x1804586a5: add rdx, qword ptr [rbp - 0x140]
    rdx = t267;

    // 0x1804586b0: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4227;

    // 0x1804586b7: or rdi, qword ptr [rbp - 0x190]
    rdi = t268;

    // 0x1804586be: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4167;

    // 0x1804586c5: or rdx, qword ptr [rbp - 0x108]
    rdx = v7737;

    // 0x1804586cc: mov r10, qword ptr [rbp - 0x170]
    r10 = v4983;

    // 0x1804586d3: or r10, rax
    r10 = t269;

    // 0x1804586d6: or rdx, r10
    rdx = t270;

    // 0x1804586d9: or rdx, rdi
    rdx = t271;

    // 0x1804586e6: imul rax, rdx
    rax = t272;

    // 0x1804586f4: add rdx, rax
    rdx = t273;

    // 0x1804586f7: imul rdx, r8
    rdx = t274;

    // 0x1804586ff: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5188;

    // 0x180458706: sub rdx, r14
    rdx = t275;

    // 0x180458713: add rax, rdx
    rax = t276;

    // 0x180458723: imul rax, rbx
    rax = t277;

    // 0x180458727: add r14, rax
    r14 = v7830;

    // 0x180458734: mov r8, qword ptr [rbp - 0x38]
    r8 = v2873;

    // 0x180458738: imul rdx, r8
    rdx = t278;

    // 0x18045873c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6641;

    // 0x180458740: imul rdi, r8
    rdi = t279;

    // 0x18045874e: imul rax, rdi
    rax = t280;

    // 0x180458752: add rax, rdx
    rax = t281;

    // 0x18045875f: imul rdx, r8
    rdx = t282;

    // 0x18045876d: imul r13, rdi
    r13 = t283;

    // 0x180458771: add r13, rdx
    r13 = t284;

    // 0x180458781: add rcx, r13
    rcx = t285;

    // 0x180458784: imul rcx, rsi
    rcx = v7900;

    // 0x180458788: add rax, rcx
    rax = t286;

    // 0x18045878b: sub r13, rcx
    r13 = t287;

    // 0x18045878e: or r10, r9
    r10 = t288;

    // 0x180458791: imul r13, r10
    r13 = t289;

    // 0x180458795: add r13, rax
    r13 = t290;

    // 0x180458798: add r11, r12
    r11 = v7649;

    // 0x18045879f: mov r8, qword ptr [rbp - 0x110]
    r8 = v6084;

    // 0x1804587d1: mov rdx, r8
    rdx = v7966;

    // 0x1804587de: mov rax, r8
    rax = v7966;

    // 0x1804587e1: mov rdi, r8
    rdi = v7966;

    // 0x180458800: mov r12, qword ptr [rbp - 0x80]
    r12 = v6344;

    // 0x180458804: mov r11, qword ptr [rbp - 0x118]
    r11 = v6442;

    // 0x18045882e: mov r8, rdi
    r8 = v8050;

    // 0x1804588a0: mov rax, rcx
    rax = v8324;

    // 0x1804588a6: mov r8, rax
    r8 = v8335;

    // 0x1804588ba: mov rax, rsi
    rax = v8317;

    // 0x1804588da: mov rdi, rax
    rdi = v8363;

    // 0x180458904: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x18045890b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6978;

    // 0x180458916: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7177;

    // 0x180458922: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7335;

    // 0x180458933: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7947;

    // 0x18045893f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7709;

    // 0x18045894b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7785;

    // 0x180458967: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5076;

    // 0x180458976: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5093;

    // 0x180458998: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x18045899f: imul rax, qword ptr [rbp - 0x58]
    rax = t291;

    // 0x1804589a4: add rax, rcx
    rax = t292;

    // 0x1804589b9: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3767;

    // 0x1804589c0: imul rax, rdx
    rax = t293;

    // 0x1804589ce: imul rcx, rdx
    rcx = t294;

    // 0x1804589d2: mov r11, qword ptr [rbp - 0x70]
    r11 = v6641;

    // 0x1804589d6: imul rdx, r11
    rdx = t295;

    // 0x1804589e4: imul rsi, rdx
    rsi = t296;

    // 0x1804589e8: add rsi, rax
    rsi = t297;

    // 0x1804589f5: imul rax, rdx
    rax = t298;

    // 0x1804589f9: add rax, rcx
    rax = t299;

    // 0x1804589fc: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5003;

    // 0x180458a03: or rcx, qword ptr [rbp - 0xf8]
    rcx = t300;

    // 0x180458a0a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4613;

    // 0x180458a11: or rcx, r10
    rcx = t301;

    // 0x180458a14: imul rcx, rax
    rcx = t302;

    // 0x180458a18: add rcx, rsi
    rcx = t303;

    // 0x180458a2d: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v5214;

    // 0x180458a3c: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v5201;

    // 0x180458a4f: mov rax, qword ptr [rbp - 0x78]
    rax = v3338;

    // 0x180458a53: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x180458a5f: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4705;

    // 0x180458a74: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t304;

    // 0x180458a7a: or cl, al
    rcx = t305;

    // 0x180458a7c: movzx eax, cl
    rax = t306;

    // 0x180458a7f: and eax, dword ptr [rbp - 0xa8]
    rax = t307;

    // 0x180458a8c: or rcx, r14
    rcx = v8820;

    // 0x180458a8f: or rcx, rdx
    rcx = v8838;

    // 0x180458a92: or rcx, rax
    rcx = v8869;

    // 0x180458a95: mov rax, rcx
    rax = v8899;

    // 0x180458a98: imul rcx, r9
    rcx = t308;

    // 0x180458a9c: mul r8
    rax = t309;
    rdx = t310;

    // 0x180458a9f: add rcx, rdx
    rcx = t311;

    // 0x180458aa2: add rax, rsi
    rax = t312;

    // 0x180458aa5: adc rcx, rdi
    rcx = t313;

    // 0x180458ac2: add rax, qword ptr [rbp - 0x20]
    rax = t314;

    // 0x180458ac6: imul rax, r11
    rax = t315;

    // 0x180458aca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6619;

    // 0x180458ace: sub rdx, rax
    rdx = t316;

    // 0x180458adb: add rcx, rdx
    rcx = t317;

    // 0x180458ade: imul rcx, r10
    rcx = t318;

    // 0x180458ae2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6754;

    // 0x180458ae6: sub rdx, rax
    rdx = t319;

    // 0x180458ae9: sub rdx, rcx
    rdx = t320;

    // 0x180458aec: mov r8, rdx
    r8 = v9011;

    // 0x180458af9: add rdx, r8
    rdx = t321;

    // 0x180458afc: add rax, qword ptr [rbp - 0xf0]
    rax = t322;

    // 0x180458b03: add rax, rcx
    rax = t323;

    // 0x180458b10: add rcx, rax
    rcx = t324;

    // 0x180458b13: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4652;

    // 0x180458b1a: imul rdx, r9
    rdx = t325;

    // 0x180458b1e: add rcx, rdx
    rcx = t326;

    // 0x180458b33: imul rax, r11
    rax = t327;

    // 0x180458b41: imul rdx, r11
    rdx = t328;

    // 0x180458b4f: add rcx, rdx
    rcx = t329;

    // 0x180458b52: imul rcx, qword ptr [rbp - 0x68]
    rcx = v9096;

    // 0x180458b57: sub rdx, rcx
    rdx = t330;

    // 0x180458b64: add rsi, rdx
    rsi = t331;

    // 0x180458b67: imul rsi, r10
    rsi = t332;

    // 0x180458b6b: sub rdx, rsi
    rdx = t333;

    // 0x180458b78: add rdi, rdx
    rdi = t334;

    // 0x180458b7b: imul rdi, qword ptr [rbp - 0xd8]
    rdi = v9140;

    // 0x180458b83: sub rdx, rdi
    rdx = t335;

    // 0x180458b90: add r8, rdx
    r8 = t336;

    // 0x180458b93: imul r8, r9
    r8 = t337;

    // 0x180458b97: sub rdx, r8
    rdx = t338;

    // 0x180458ba4: add r9, rdx
    r9 = t339;

    // 0x180458baf: sub rdx, r9
    rdx = v9174;

    // 0x180458bbc: add r10, rdx
    r10 = t340;

    // 0x180458bc7: add rax, qword ptr [rbp - 0x1b8]
    rax = t341;

    // 0x180458bce: add rax, rcx
    rax = t342;

    // 0x180458bd1: add rax, rsi
    rax = t343;

    // 0x180458bd4: add rax, rdi
    rax = t344;

    // 0x180458bd7: add rax, r8
    rax = t345;

    // 0x180458bda: add rax, r9
    rax = v9250;

    // 0x180458bdd: add rax, r10
    rax = v9258;

    // 0x180458bea: add rcx, rax
    rcx = t346;

    // 0x180458bed: add rcx, rbx
    rcx = t347;

    // 0x180458bf7: pop rbp
    rbp = v2057;

    // 0x1803bab3c: mov rsp, r12
    rsp = v8483;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8498;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8511;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7560;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8535;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8548;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7834;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7939;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8596;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8609;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8673;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8762;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t348;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803bab4c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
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
    *(uint8_t*)0x7fff001fee7f = t356;
    *(uint8_t*)0x7fff001fee7e = t357;
    *(uint8_t*)0x7fff001fee7d = t358;
    *(uint8_t*)0x7fff001fee7c = t359;
    *(uint8_t*)0x7fff001fee7b = t360;
    *(uint8_t*)0x7fff001fee7a = t361;
    *(uint8_t*)0x7fff001fee79 = t362;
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
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001feebf = t370;
    *(uint8_t*)0x7fff001feebe = t371;
    *(uint8_t*)0x7fff001feebd = t372;
    *(uint8_t*)0x7fff001feebc = t373;
    *(uint8_t*)0x7fff001feebb = t374;
    *(uint8_t*)0x7fff001feeba = t375;
    *(uint8_t*)0x7fff001feeb9 = t376;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t377;
    *(uint8_t*)0x7fff001feec6 = t378;
    *(uint8_t*)0x7fff001feec5 = t379;
    *(uint8_t*)0x7fff001feec4 = t380;
    *(uint8_t*)0x7fff001feec3 = t381;
    *(uint8_t*)0x7fff001feec2 = t382;
    *(uint8_t*)0x7fff001feec1 = t383;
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
    *(uint8_t*)0x7fff001feee7 = t384;
    *(uint8_t*)0x7fff001feee6 = t385;
    *(uint8_t*)0x7fff001feee5 = t386;
    *(uint8_t*)0x7fff001feee4 = t387;
    *(uint8_t*)0x7fff001feee3 = t388;
    *(uint8_t*)0x7fff001feee2 = t389;
    *(uint8_t*)0x7fff001feee1 = t390;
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
    *(uint8_t*)0x7fff001feeff = t391;
    *(uint8_t*)0x7fff001feefe = t392;
    *(uint8_t*)0x7fff001feefd = t393;
    *(uint8_t*)0x7fff001feefc = t394;
    *(uint8_t*)0x7fff001feefb = t395;
    *(uint8_t*)0x7fff001feefa = t396;
    *(uint8_t*)0x7fff001feef9 = t397;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t398;
    *(uint8_t*)0x7fff001fef0e = t399;
    *(uint8_t*)0x7fff001fef0d = t400;
    *(uint8_t*)0x7fff001fef0c = t401;
    *(uint8_t*)0x7fff001fef0b = t402;
    *(uint8_t*)0x7fff001fef0a = t403;
    *(uint8_t*)0x7fff001fef09 = t404;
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
    *(uint8_t*)0x7fff001fef37 = t405;
    *(uint8_t*)0x7fff001fef36 = t406;
    *(uint8_t*)0x7fff001fef35 = t407;
    *(uint8_t*)0x7fff001fef34 = t408;
    *(uint8_t*)0x7fff001fef33 = t409;
    *(uint8_t*)0x7fff001fef32 = t410;
    *(uint8_t*)0x7fff001fef31 = t411;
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
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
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
    *(uint8_t*)0x7fff001fef7f = t419;
    *(uint8_t*)0x7fff001fef7e = t420;
    *(uint8_t*)0x7fff001fef7d = t421;
    *(uint8_t*)0x7fff001fef7c = t422;
    *(uint8_t*)0x7fff001fef7b = t423;
    *(uint8_t*)0x7fff001fef7a = t424;
    *(uint8_t*)0x7fff001fef79 = t425;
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
    *(uint8_t*)0x7fff001fefbf = t426;
    *(uint8_t*)0x7fff001fefbe = t427;
    *(uint8_t*)0x7fff001fefbd = t428;
    *(uint8_t*)0x7fff001fefbc = t429;
    *(uint8_t*)0x7fff001fefbb = t430;
    *(uint8_t*)0x7fff001fefba = t431;
    *(uint8_t*)0x7fff001fefb9 = t432;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e7d7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016fdf3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016fe04: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804576ba: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804576f9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x42b79a2fe13d269f;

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
    *(bytes<0>*)<sym> = 0x42b79a2fe13d26a0;

    // 0x18045771b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x18045772c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t433;
    *(uint8_t*)0x7fff001fedb6 = t434;
    *(uint8_t*)0x7fff001fedb5 = t435;
    *(uint8_t*)0x7fff001fedb4 = t436;
    *(uint8_t*)0x7fff001fedb3 = t437;
    *(uint8_t*)0x7fff001fedb2 = t438;
    *(uint8_t*)0x7fff001fedb1 = t439;
    *(uint64_t*)0x7fff001fedb0 = v2875;

    // 0x18045774d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v2873;

    // 0x180457779: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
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
    *(uint8_t*)0x7fff001fedf7 = 0x63;
    *(uint8_t*)0x7fff001fedf6 = 0x18;
    *(uint8_t*)0x7fff001fedf5 = 0x7b;
    *(uint8_t*)0x7fff001fedf4 = 0x55;
    *(uint8_t*)0x7fff001fedf3 = 0x39;
    *(uint8_t*)0x7fff001fedf2 = 0x2e;
    *(uint8_t*)0x7fff001fedf1 = 0xbf;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x180457887: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb177001fb320a7c2;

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
    *(bytes<0>*)<sym> = 0xcfab0ba7a43bb56;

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
    *(uint8_t*)0x7fff001fec6f = t454;
    *(uint8_t*)0x7fff001fec6e = t455;
    *(uint8_t*)0x7fff001fec6d = t456;
    *(uint8_t*)0x7fff001fec6c = t457;
    *(uint8_t*)0x7fff001fec6b = t458;
    *(uint8_t*)0x7fff001fec6a = t459;
    *(uint8_t*)0x7fff001fec69 = t460;
    *(uint64_t*)0x7fff001fec68 = v3400;

    // 0x18045793e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t461;
    *(uint8_t*)0x7fff001fecce = t462;
    *(uint8_t*)0x7fff001feccd = t463;
    *(uint8_t*)0x7fff001feccc = t464;
    *(uint8_t*)0x7fff001feccb = t465;
    *(uint8_t*)0x7fff001fecca = t466;
    *(uint8_t*)0x7fff001fecc9 = t467;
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
    *(uint8_t*)0x7fff001fec57 = t468;
    *(uint8_t*)0x7fff001fec56 = t469;
    *(uint8_t*)0x7fff001fec55 = t470;
    *(uint8_t*)0x7fff001fec54 = t471;
    *(uint8_t*)0x7fff001fec53 = t472;
    *(uint8_t*)0x7fff001fec52 = t473;
    *(uint8_t*)0x7fff001fec51 = t474;
    *(uint64_t*)0x7fff001fec50 = v3767;

    // 0x180457aef: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v3474;

    // 0x180457b0d: mov eax, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x180457b0f: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t483;
    *(uint32_t*)0x7fff001fed80 = t482;

    // 0x180457b15: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t484;
    *(uint8_t*)0x7fff001fee2f = t484;

    // 0x180457b28: cmp r11, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x180457b2e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4128;

    // 0x180457b44: cmp rbx, rcx
    *(bytes<0>*)<sym> = t486;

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
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v3631;

    // 0x180457bbb: and edi, esi
    *(bytes<0>*)<sym> = t494;

    // 0x180457bc0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v4308;

    // 0x180457bcb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t502;
    *(uint8_t*)0x7fff001fed0e = t503;
    *(uint8_t*)0x7fff001fed0d = t504;
    *(uint8_t*)0x7fff001fed0c = t505;
    *(uint8_t*)0x7fff001fed0b = t506;
    *(uint8_t*)0x7fff001fed0a = t507;
    *(uint8_t*)0x7fff001fed09 = t508;
    *(uint64_t*)0x7fff001fed08 = v4065;

    // 0x180457be4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t509;
    *(uint8_t*)0x7fff001fecfe = t510;
    *(uint8_t*)0x7fff001fecfd = t511;
    *(uint8_t*)0x7fff001fecfc = t512;
    *(uint8_t*)0x7fff001fecfb = t513;
    *(uint8_t*)0x7fff001fecfa = t514;
    *(uint8_t*)0x7fff001fecf9 = t515;
    *(uint64_t*)0x7fff001fecf8 = v4366;

    // 0x180457bee: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4384;

    // 0x180457c2d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t516;
    *(uint8_t*)0x7fff001fed06 = t517;
    *(uint8_t*)0x7fff001fed05 = t518;
    *(uint8_t*)0x7fff001fed04 = t519;
    *(uint8_t*)0x7fff001fed03 = t520;
    *(uint8_t*)0x7fff001fed02 = t521;
    *(uint8_t*)0x7fff001fed01 = t522;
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
    *(bytes<0>*)<sym> = t523;

    // 0x180457ca8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t524;
    *(uint8_t*)0x7fff001fed96 = t525;
    *(uint8_t*)0x7fff001fed95 = t526;
    *(uint8_t*)0x7fff001fed94 = t527;
    *(uint8_t*)0x7fff001fed93 = t528;
    *(uint8_t*)0x7fff001fed92 = t529;
    *(uint8_t*)0x7fff001fed91 = t530;
    *(uint64_t*)0x7fff001fed90 = v4613;

    // 0x180457cc3: and r14d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x180457cc6: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t532;
    *(uint8_t*)0x7fff001fed56 = t533;
    *(uint8_t*)0x7fff001fed55 = t534;
    *(uint8_t*)0x7fff001fed54 = t535;
    *(uint8_t*)0x7fff001fed53 = t536;
    *(uint8_t*)0x7fff001fed52 = t537;
    *(uint8_t*)0x7fff001fed51 = t538;
    *(uint64_t*)0x7fff001fed50 = v4652;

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
    *(uint64_t*)0x7fff001fec70 = v4705;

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
    *(uint64_t*)0x7fff001fed48 = v4919;

    // 0x180457da3: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t539;
    *(uint8_t*)0x7fff001fed3e = t540;
    *(uint8_t*)0x7fff001fed3d = t541;
    *(uint8_t*)0x7fff001fed3c = t542;
    *(uint8_t*)0x7fff001fed3b = t536;
    *(uint8_t*)0x7fff001fed3a = t537;
    *(uint8_t*)0x7fff001fed39 = t538;
    *(uint64_t*)0x7fff001fed38 = v4937;

    // 0x180457dae: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4955;

    // 0x180457db9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4968;

    // 0x180457dc6: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4983;

    // 0x180457dd4: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5003;

    // 0x180457e2d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t543;
    *(uint8_t*)0x7fff001fecb6 = t544;
    *(uint8_t*)0x7fff001fecb5 = t545;
    *(uint8_t*)0x7fff001fecb4 = t546;
    *(uint8_t*)0x7fff001fecb3 = t547;
    *(uint8_t*)0x7fff001fecb2 = t548;
    *(uint8_t*)0x7fff001fecb1 = t549;
    *(uint64_t*)0x7fff001fecb0 = v5076;

    // 0x180457e43: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t550;
    *(uint8_t*)0x7fff001fecbe = t551;
    *(uint8_t*)0x7fff001fecbd = t552;
    *(uint8_t*)0x7fff001fecbc = t553;
    *(uint8_t*)0x7fff001fecbb = t554;
    *(uint8_t*)0x7fff001fecba = t555;
    *(uint8_t*)0x7fff001fecb9 = t556;
    *(uint64_t*)0x7fff001fecb8 = v5093;

    // 0x180457e4d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x7f;
    *(uint8_t*)0x7fff001fed46 = 0x8c;
    *(uint8_t*)0x7fff001fed45 = 0x1;
    *(uint8_t*)0x7fff001fed44 = 0xe6;
    *(uint8_t*)0x7fff001fed43 = 0x6a;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x6c;
    *(uint64_t*)0x7fff001fed40 = v5108;

    // 0x180457e58: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v5121;

    // 0x180457e67: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t564;
    *(uint8_t*)0x7fff001fee0e = t565;
    *(uint8_t*)0x7fff001fee0d = t566;
    *(uint8_t*)0x7fff001fee0c = t567;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v5136;

    // 0x180457e72: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t571;
    *(uint8_t*)0x7fff001fecee = t572;
    *(uint8_t*)0x7fff001feced = t573;
    *(uint8_t*)0x7fff001fecec = t574;
    *(uint8_t*)0x7fff001feceb = t575;
    *(uint8_t*)0x7fff001fecea = t576;
    *(uint8_t*)0x7fff001fece9 = t577;
    *(uint64_t*)0x7fff001fece8 = v5149;

    // 0x180457e80: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t578;
    *(uint8_t*)0x7fff001fedde = t579;
    *(uint8_t*)0x7fff001feddd = t580;
    *(uint8_t*)0x7fff001feddc = t581;
    *(uint8_t*)0x7fff001feddb = t582;
    *(uint8_t*)0x7fff001fedda = t583;
    *(uint8_t*)0x7fff001fedd9 = t584;
    *(uint64_t*)0x7fff001fedd8 = v5162;

    // 0x180457e8b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5175;

    // 0x180457e96: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t585;
    *(uint8_t*)0x7fff001fecd6 = t586;
    *(uint8_t*)0x7fff001fecd5 = t587;
    *(uint8_t*)0x7fff001fecd4 = t588;
    *(uint8_t*)0x7fff001fecd3 = t589;
    *(uint8_t*)0x7fff001fecd2 = t590;
    *(uint8_t*)0x7fff001fecd1 = t591;
    *(uint64_t*)0x7fff001fecd0 = v5188;

    // 0x180457ea4: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5201;

    // 0x180457eb2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5214;

    // 0x180457ec7: movups xmmword ptr [rax + rcx], xmm0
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

    // 0x180457f0f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xcfab0ba7a43bb55;

    // 0x180457f19: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5308;

    // 0x180457f36: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v5134;

    // 0x180457fac: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint8_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint128_t*)0x7fff001ff320 = 0x0;

    // 0x18045800d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5603;

    // 0x180458033: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf3;
    *(uint64_t*)0x7fff001fecf0 = v5658;

    // 0x18045803d: movdqu xmmword ptr [rbx + rax], xmm0
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint128_t*)0x7fff001ff310 = 0x20;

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
    *(uint64_t*)0x7fff001fed20 = v6084;

    // 0x180458190: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180458227: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t592;
    *(uint8_t*)0x7fff001fedb6 = t593;
    *(uint8_t*)0x7fff001fedb5 = t594;
    *(uint8_t*)0x7fff001fedb4 = t595;
    *(uint8_t*)0x7fff001fedb3 = t596;
    *(uint8_t*)0x7fff001fedb2 = t597;
    *(uint8_t*)0x7fff001fedb1 = t598;
    *(uint64_t*)0x7fff001fedb0 = v6344;

    // 0x180458276: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf3;
    *(uint64_t*)0x7fff001fed18 = v6442;

    // 0x1804582b1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v6512;

    // 0x1804582d9: and esi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x180458312: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t607;
    *(uint8_t*)0x7fff001fede6 = t608;
    *(uint8_t*)0x7fff001fede5 = t609;
    *(uint8_t*)0x7fff001fede4 = t610;
    *(uint8_t*)0x7fff001fede3 = t611;
    *(uint8_t*)0x7fff001fede2 = t612;
    *(uint8_t*)0x7fff001fede1 = t613;
    *(uint64_t*)0x7fff001fede0 = v6619;

    // 0x18045838d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x63;
    *(uint8_t*)0x7fff001feded = 0x85;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0xcb;
    *(uint8_t*)0x7fff001fedea = 0xb0;
    *(uint8_t*)0x7fff001fede9 = 0x42;
    *(uint64_t*)0x7fff001fede8 = v6754;

    // 0x180458457: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t614;
    *(uint8_t*)0x7fff001fedae = t615;
    *(uint8_t*)0x7fff001fedad = t616;
    *(uint8_t*)0x7fff001fedac = t617;
    *(uint8_t*)0x7fff001fedab = t618;
    *(uint8_t*)0x7fff001fedaa = t619;
    *(uint8_t*)0x7fff001feda9 = t620;
    *(uint64_t*)0x7fff001feda8 = v6978;

    // 0x18045847d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t621;
    *(uint8_t*)0x7fff001fedc6 = t622;
    *(uint8_t*)0x7fff001fedc5 = t623;
    *(uint8_t*)0x7fff001fedc4 = t624;
    *(uint8_t*)0x7fff001fedc3 = t625;
    *(uint8_t*)0x7fff001fedc2 = t626;
    *(uint8_t*)0x7fff001fedc1 = t627;
    *(uint64_t*)0x7fff001fedc0 = v6641;

    // 0x180458508: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t628;
    *(uint8_t*)0x7fff001feda6 = t629;
    *(uint8_t*)0x7fff001feda5 = t630;
    *(uint8_t*)0x7fff001feda4 = t631;
    *(uint8_t*)0x7fff001feda3 = t632;
    *(uint8_t*)0x7fff001feda2 = t633;
    *(uint8_t*)0x7fff001feda1 = t634;
    *(uint64_t*)0x7fff001feda0 = v7177;

    // 0x180458525: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7219;

    // 0x18045856f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t635;
    *(uint8_t*)0x7fff001fee0e = t636;
    *(uint8_t*)0x7fff001fee0d = t637;
    *(uint8_t*)0x7fff001fee0c = t638;
    *(uint8_t*)0x7fff001fee0b = t639;
    *(uint8_t*)0x7fff001fee0a = t640;
    *(uint8_t*)0x7fff001fee09 = t641;
    *(uint64_t*)0x7fff001fee08 = v7335;

    // 0x180458666: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7609;

    // 0x18045866d: movzx eax, al
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1804586a1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t644;
    *(uint8_t*)0x7fff001fedde = t645;
    *(uint8_t*)0x7fff001feddd = t646;
    *(uint8_t*)0x7fff001feddc = t647;
    *(uint8_t*)0x7fff001feddb = t536;
    *(uint8_t*)0x7fff001fedda = t537;
    *(uint8_t*)0x7fff001fedd9 = t538;
    *(uint64_t*)0x7fff001fedd8 = v7687;

    // 0x1804586ac: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t648;
    *(uint8_t*)0x7fff001fee06 = t649;
    *(uint8_t*)0x7fff001fee05 = t650;
    *(uint8_t*)0x7fff001fee04 = t651;
    *(uint8_t*)0x7fff001fee03 = t652;
    *(uint8_t*)0x7fff001fee02 = t653;
    *(uint8_t*)0x7fff001fee01 = t654;
    *(uint64_t*)0x7fff001fee00 = v7709;

    // 0x1804586fb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t655;
    *(uint8_t*)0x7fff001fee1e = t656;
    *(uint8_t*)0x7fff001fee1d = t657;
    *(uint8_t*)0x7fff001fee1c = t658;
    *(uint8_t*)0x7fff001fee1b = t659;
    *(uint8_t*)0x7fff001fee1a = t660;
    *(uint8_t*)0x7fff001fee19 = t661;
    *(uint64_t*)0x7fff001fee18 = v7785;

    // 0x18045879b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t662;
    *(uint8_t*)0x7fff001fedfe = t663;
    *(uint8_t*)0x7fff001fedfd = t664;
    *(uint8_t*)0x7fff001fedfc = t665;
    *(uint8_t*)0x7fff001fedfb = t666;
    *(uint8_t*)0x7fff001fedfa = t667;
    *(uint8_t*)0x7fff001fedf9 = t668;
    *(uint64_t*)0x7fff001fedf8 = v7947;

    // 0x1804587f0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18045880b: mov qword ptr [r8 + r12], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf3;
    *(uint64_t*)0x7fff001ff020 = v8087;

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
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v8485;

    // 0x18045891d: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t676;
    *(uint8_t*)0x7fff001fee7e = t677;
    *(uint8_t*)0x7fff001fee7d = t678;
    *(uint8_t*)0x7fff001fee7c = t679;
    *(uint8_t*)0x7fff001fee7b = t680;
    *(uint8_t*)0x7fff001fee7a = t681;
    *(uint8_t*)0x7fff001fee79 = t682;
    *(uint64_t*)0x7fff001fee78 = v8498;

    // 0x180458926: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t683;
    *(uint8_t*)0x7fff001feebe = t684;
    *(uint8_t*)0x7fff001feebd = t685;
    *(uint8_t*)0x7fff001feebc = t686;
    *(uint8_t*)0x7fff001feebb = t687;
    *(uint8_t*)0x7fff001feeba = t688;
    *(uint8_t*)0x7fff001feeb9 = t689;
    *(uint64_t*)0x7fff001feeb8 = v8511;

    // 0x18045892b: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t690;
    *(uint8_t*)0x7fff001feec6 = t691;
    *(uint8_t*)0x7fff001feec5 = t692;
    *(uint8_t*)0x7fff001feec4 = t693;
    *(uint8_t*)0x7fff001feec3 = t694;
    *(uint8_t*)0x7fff001feec2 = t695;
    *(uint8_t*)0x7fff001feec1 = t696;
    *(uint64_t*)0x7fff001feec0 = v7560;

    // 0x180458937: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t697;
    *(uint8_t*)0x7fff001feee6 = t698;
    *(uint8_t*)0x7fff001feee5 = t699;
    *(uint8_t*)0x7fff001feee4 = t700;
    *(uint8_t*)0x7fff001feee3 = t701;
    *(uint8_t*)0x7fff001feee2 = t702;
    *(uint8_t*)0x7fff001feee1 = t703;
    *(uint64_t*)0x7fff001feee0 = v8535;

    // 0x180458943: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t704;
    *(uint8_t*)0x7fff001feefe = t705;
    *(uint8_t*)0x7fff001feefd = t706;
    *(uint8_t*)0x7fff001feefc = t707;
    *(uint8_t*)0x7fff001feefb = t708;
    *(uint8_t*)0x7fff001feefa = t709;
    *(uint8_t*)0x7fff001feef9 = t710;
    *(uint64_t*)0x7fff001feef8 = v8548;

    // 0x18045894f: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = t711;
    *(uint8_t*)0x7fff001fef06 = t712;
    *(uint8_t*)0x7fff001fef05 = t713;
    *(uint8_t*)0x7fff001fef04 = t714;
    *(uint8_t*)0x7fff001fef03 = t715;
    *(uint8_t*)0x7fff001fef02 = t716;
    *(uint8_t*)0x7fff001fef01 = t717;
    *(uint64_t*)0x7fff001fef00 = v8561;

    // 0x180458957: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t718;
    *(uint8_t*)0x7fff001fef0e = t719;
    *(uint8_t*)0x7fff001fef0d = t720;
    *(uint8_t*)0x7fff001fef0c = t721;
    *(uint8_t*)0x7fff001fef0b = t722;
    *(uint8_t*)0x7fff001fef0a = t723;
    *(uint8_t*)0x7fff001fef09 = t724;
    *(uint64_t*)0x7fff001fef08 = v7834;

    // 0x18045895f: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t725;
    *(uint8_t*)0x7fff001fef36 = t726;
    *(uint8_t*)0x7fff001fef35 = t727;
    *(uint8_t*)0x7fff001fef34 = t728;
    *(uint8_t*)0x7fff001fef33 = t729;
    *(uint8_t*)0x7fff001fef32 = t730;
    *(uint8_t*)0x7fff001fef31 = t731;
    *(uint64_t*)0x7fff001fef30 = v7939;

    // 0x18045896e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t732;
    *(uint8_t*)0x7fff001fef66 = t733;
    *(uint8_t*)0x7fff001fef65 = t734;
    *(uint8_t*)0x7fff001fef64 = t735;
    *(uint8_t*)0x7fff001fef63 = t736;
    *(uint8_t*)0x7fff001fef62 = t737;
    *(uint8_t*)0x7fff001fef61 = t738;
    *(uint64_t*)0x7fff001fef60 = v8596;

    // 0x18045897d: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t739;
    *(uint8_t*)0x7fff001fef7e = t740;
    *(uint8_t*)0x7fff001fef7d = t741;
    *(uint8_t*)0x7fff001fef7c = t742;
    *(uint8_t*)0x7fff001fef7b = t743;
    *(uint8_t*)0x7fff001fef7a = t744;
    *(uint8_t*)0x7fff001fef79 = t745;
    *(uint64_t*)0x7fff001fef78 = v8609;

    // 0x1804589a7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t746;
    *(uint8_t*)0x7fff001fefb6 = t747;
    *(uint8_t*)0x7fff001fefb5 = t748;
    *(uint8_t*)0x7fff001fefb4 = t749;
    *(uint8_t*)0x7fff001fefb3 = t750;
    *(uint8_t*)0x7fff001fefb2 = t751;
    *(uint8_t*)0x7fff001fefb1 = t752;
    *(uint64_t*)0x7fff001fefb0 = v8673;

    // 0x180458a1b: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t753;
    *(uint8_t*)0x7fff001fefbe = t754;
    *(uint8_t*)0x7fff001fefbd = t755;
    *(uint8_t*)0x7fff001fefbc = t756;
    *(uint8_t*)0x7fff001fefbb = t757;
    *(uint8_t*)0x7fff001fefba = t758;
    *(uint8_t*)0x7fff001fefb9 = t759;
    *(uint64_t*)0x7fff001fefb8 = v8762;

    // 0x180458a74: mov ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t482;

    // 0x180458a7c: movzx eax, cl
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t760;

    // 0x180458a7f: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t761;

    // 0x180458aa8: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t762;
    *(uint8_t*)0x7fff001fefce = t763;
    *(uint8_t*)0x7fff001fefcd = t764;
    *(uint8_t*)0x7fff001fefcc = t765;
    *(uint8_t*)0x7fff001fefcb = t766;
    *(uint8_t*)0x7fff001fefca = t767;
    *(uint8_t*)0x7fff001fefc9 = t768;
    *(uint64_t*)0x7fff001fefc8 = v8933;

    // 0x180458ab0: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t769;
    *(uint8_t*)0x7fff001fefc6 = t770;
    *(uint8_t*)0x7fff001fefc5 = t771;
    *(uint8_t*)0x7fff001fefc4 = t772;
    *(uint8_t*)0x7fff001fefc3 = t773;
    *(uint8_t*)0x7fff001fefc2 = t774;
    *(uint8_t*)0x7fff001fefc1 = t775;
    *(uint64_t*)0x7fff001fefc0 = v8925;

    // 0x180458b21: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t776;
    *(uint8_t*)0x7fff001fefde = t777;
    *(uint8_t*)0x7fff001fefdd = t778;
    *(uint8_t*)0x7fff001fefdc = t779;
    *(uint8_t*)0x7fff001fefdb = t780;
    *(uint8_t*)0x7fff001fefda = t781;
    *(uint8_t*)0x7fff001fefd9 = t782;
    *(uint64_t*)0x7fff001fefd8 = v9063;

    // 0x1803bab3f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1803bab44;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t783;

    // 0x1803bab4c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1803bab4e;

    // 0x1c99cba73e585f00: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t784;
    *(uint8_t*)0x1c99cba73e585f00 = t784;

    // 0x1c99cba73e585f02: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t785;
    *(uint8_t*)0x1c99cba73e585f00 = t785;

    // 0x1c99cba73e585f04: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t786;
    *(uint8_t*)0x1c99cba73e585f00 = t786;

    // 0x1c99cba73e585f06: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t787;
    *(uint8_t*)0x1c99cba73e585f00 = t787;

    // 0x1c99cba73e585f08: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t788;
    *(uint8_t*)0x1c99cba73e585f00 = t788;

    // 0x1c99cba73e585f0a: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t789;
    *(uint8_t*)0x1c99cba73e585f00 = t789;

    // 0x1c99cba73e585f0c: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t790;
    *(uint8_t*)0x1c99cba73e585f00 = t790;

    // 0x1c99cba73e585f0e: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t791;
    *(uint8_t*)0x1c99cba73e585f00 = t791;

    // 0x1c99cba73e585f10: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t792;
    *(uint8_t*)0x1c99cba73e585f00 = t792;

    // 0x1c99cba73e585f12: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t793;
    *(uint8_t*)0x1c99cba73e585f00 = t793;

    // 0x1c99cba73e585f14: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t794;
    *(uint8_t*)0x1c99cba73e585f00 = t794;

    // 0x1c99cba73e585f16: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t795;
    *(uint8_t*)0x1c99cba73e585f00 = t795;

    // 0x1c99cba73e585f18: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t796;
    *(uint8_t*)0x1c99cba73e585f00 = t796;

    // 0x1c99cba73e585f1a: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t797;
    *(uint8_t*)0x1c99cba73e585f00 = t797;

    // 0x1c99cba73e585f1c: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t798;
    *(uint8_t*)0x1c99cba73e585f00 = t798;

    // 0x1c99cba73e585f1e: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t799;
    *(uint8_t*)0x1c99cba73e585f00 = t799;

    // 0x1c99cba73e585f20: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t800;
    *(uint8_t*)0x1c99cba73e585f00 = t800;

    // 0x1c99cba73e585f22: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t801;
    *(uint8_t*)0x1c99cba73e585f00 = t801;

    // 0x1c99cba73e585f24: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t802;
    *(uint8_t*)0x1c99cba73e585f00 = t802;

    // 0x1c99cba73e585f26: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t803;
    *(uint8_t*)0x1c99cba73e585f00 = t803;

    // 0x1c99cba73e585f28: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t804;
    *(uint8_t*)0x1c99cba73e585f00 = t804;

    // 0x1c99cba73e585f2a: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t805;
    *(uint8_t*)0x1c99cba73e585f00 = t805;

    // 0x1c99cba73e585f2c: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t806;
    *(uint8_t*)0x1c99cba73e585f00 = t806;

    // 0x1c99cba73e585f2e: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t807;
    *(uint8_t*)0x1c99cba73e585f00 = t807;

    // 0x1c99cba73e585f30: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t808;
    *(uint8_t*)0x1c99cba73e585f00 = t808;

    // 0x1c99cba73e585f32: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t809;
    *(uint8_t*)0x1c99cba73e585f00 = t809;

    // 0x1c99cba73e585f34: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t810;
    *(uint8_t*)0x1c99cba73e585f00 = t810;

    // 0x1c99cba73e585f36: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t811;
    *(uint8_t*)0x1c99cba73e585f00 = t811;

    // 0x1c99cba73e585f38: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t812;
    *(uint8_t*)0x1c99cba73e585f00 = t812;

    // 0x1c99cba73e585f3a: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t813;
    *(uint8_t*)0x1c99cba73e585f00 = t813;

    // 0x1c99cba73e585f3c: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t814;
    *(uint8_t*)0x1c99cba73e585f00 = t814;

    // 0x1c99cba73e585f3e: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t815;
    *(uint8_t*)0x1c99cba73e585f00 = t815;

    // 0x1c99cba73e585f40: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t816;
    *(uint8_t*)0x1c99cba73e585f00 = t816;

    // 0x1c99cba73e585f42: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t817;
    *(uint8_t*)0x1c99cba73e585f00 = t817;

    // 0x1c99cba73e585f44: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t818;
    *(uint8_t*)0x1c99cba73e585f00 = t818;

    // 0x1c99cba73e585f46: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t819;
    *(uint8_t*)0x1c99cba73e585f00 = t819;

    // 0x1c99cba73e585f48: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t820;
    *(uint8_t*)0x1c99cba73e585f00 = t820;

    // 0x1c99cba73e585f4a: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t821;
    *(uint8_t*)0x1c99cba73e585f00 = t821;

    // 0x1c99cba73e585f4c: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t822;
    *(uint8_t*)0x1c99cba73e585f00 = t822;

    // 0x1c99cba73e585f4e: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t823;
    *(uint8_t*)0x1c99cba73e585f00 = t823;

    // 0x1c99cba73e585f50: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t824;
    *(uint8_t*)0x1c99cba73e585f00 = t824;

    // 0x1c99cba73e585f52: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t825;
    *(uint8_t*)0x1c99cba73e585f00 = t825;

    // 0x1c99cba73e585f54: add byte ptr [rax], al
    *(uint8_t*)0x1c99cba73e585f00 = t826;
    *(uint8_t*)0x1c99cba73e585f00 = t826;
```
