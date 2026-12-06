# Devirtualized pseudocode — chain driver_1403fe036

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fe036` |
| seed | `0x5beaf410bd9d0ada` |
| insns_emulated | `3418` |
| expected_insns | `846` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a09ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 838 |
| raw mem_writes | 6006 |
| stmts after lifting | 1962 |
| constant-only writes before fold | 886 |
| constant-only writes after fold  | 886 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 395 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a09d0
```

## CSE common sub-expressions

```
    t1 = (v3551 ^ v3549)
    t2 = (v3553 * v3549)
    t3 = (v3564 >> 0x3c)
    t4 = (v3573 >> 0x20)
    t5 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
    t6 = (v3582 ^ v3560)
    t7 = (v3598 ^ v3596)
    t8 = (v3600 * v3596)
    t9 = (v3611 >> 0x3c)
   t10 = (v3620 >> 0x20)
   t11 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t12 = (v3589 * v3549)
   t13 = (v3629 ^ v3607)
   t14 = (v3640 * v3596)
   t15 = (v3636 ^ v3647)
   t16 = (v3660 ^ v3658)
   t17 = (v3662 * v3658)
   t18 = (v3673 >> 0x3c)
   t19 = (v3682 >> 0x20)
   t20 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t21 = (v3698 + v3651)
   t22 = (v3691 ^ v3669)
   t23 = (v3708 * v3658)
   t24 = (v3715 ^ v3647)
   t25 = (v3726 ^ v3719)
   t26 = (v3737 ^ v3735)
   t27 = (v3739 * v3735)
   t28 = (v3750 >> 0x3c)
   t29 = (v3759 >> 0x20)
   t30 = (v3761 >> (zext<64>(extract<7:0>(v3752)) & 0x3f))
   t31 = (v3768 ^ v3746)
   t32 = (v3775 * v3735)
   t33 = (v3782 ^ v3647)
   t34 = (v3793 ^ v3786)
   t35 = (v3795 | v3728)
   t36 = concat(0x0, ((v3814 == 1) ? 0x1 : 0x0))
   t37 = (v3820 ^ v3818)
   t38 = (v3822 * v3818)
   t39 = (v3833 >> 0x3c)
   t40 = (v3842 >> 0x20)
   t41 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t42 = (v3851 ^ v3829)
   t43 = (v3858 * v3818)
   t44 = (v3865 ^ v3647)
   t45 = concat(0x0, ((v3884 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3890)
   t47 = (v3913 ^ v3909)
   t48 = (v3915 * v3909)
   t49 = (v3926 >> 0x3c)
   t50 = (v3935 >> 0x20)
   t51 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t52 = (v3944 ^ v3922)
   t53 = (v3960 ^ v3958)
   t54 = (v3962 * v3958)
   t55 = (v3973 >> 0x3c)
   t56 = (v3982 >> 0x20)
   t57 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
   t58 = (v3951 * v3909)
   t59 = (v3991 ^ v3969)
   t60 = (v4002 * v3958)
   t61 = (v4009 ^ v3998)
   t62 = (v4022 ^ v4020)
   t63 = (v4026 * v4020)
   t64 = (v4037 >> 0x3c)
   t65 = (v4046 >> 0x20)
   t66 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t67 = (v4062 ^ v4013)
   t68 = (v4055 ^ v4033)
   t69 = (v4084 * v4020)
   t70 = (v4091 ^ v3998)
   t71 = (v4102 ^ v4095)
   t72 = (v3700 * v3891)
   t73 = (v4157 - v4122)
   t74 = (v4171 | v4104)
   t75 = concat(extract<63:8>(v3911), ((v4178 == 1) ? 0x1 : 0x0))
   t76 = (v4184 ^ v4182)
   t77 = (v4186 * v4182)
   t78 = (v4197 >> 0x3c)
   t79 = (v4206 >> 0x20)
   t80 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t81 = (v4215 ^ v4193)
   t82 = (v4222 * v4182)
   t83 = concat(0x0, (0x1 & ((v4178 == 1) ? 0x1 : 0x0)))
   t84 = (v4229 ^ v3998)
   t85 = (v4247 ^ v4240)
   t86 = concat(0x0, ((v4261 == 1) ? 0x1 : 0x0))
   t87 = (v4280 ^ v4278)
   t88 = (v4282 * v4278)
   t89 = (v4293 >> 0x3c)
   t90 = (v4302 >> 0x20)
   t91 = (v4304 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
   t92 = zext<?>(v4319)
   t93 = zext<?>(v4322)
   t94 = (v4311 ^ v4289)
   t95 = (v4341 * v4278)
   t96 = (v4348 ^ v3998)
   t97 = (v4167 + v4122)
   t98 = (v4378 - v4370)
   t99 = (v4388 + v4380)
  t100 = (v4390 * v4323)
  t101 = (v4398 + v4370)
  t102 = (v4610 - v4402)
  t103 = (v4825 - v4402)
  t104 = (v4827 - v4633)
  t105 = (v4845 ^ v4843)
  t106 = (v4847 * v4843)
  t107 = (v4858 >> 0x3c)
  t108 = (v4867 >> 0x20)
  t109 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
  t110 = (v4883 + v4835)
  t111 = (v4876 ^ v4854)
  t112 = (v4893 * v4843)
  t113 = (v4906 ^ v4904)
  t114 = (v4908 * v4904)
  t115 = (v4919 >> 0x3c)
  t116 = (v4928 >> 0x20)
  t117 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
  t118 = (v4937 ^ v4915)
  t119 = (v4944 * v4904)
  t120 = (v4951 ^ v4900)
  t121 = (v4964 ^ v4962)
  t122 = (v4966 * v4962)
  t123 = (v4977 >> 0x3c)
  t124 = (v4986 >> 0x20)
  t125 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
  t126 = (v5002 ^ v4955)
  t127 = (v4995 ^ v4973)
  t128 = (v5011 * v4962)
  t129 = (v5018 ^ v4900)
  t130 = (v5029 ^ v5022)
  t131 = (v5031 | v5004)
  t132 = (v5047 ^ v5045)
  t133 = (v5049 * v5045)
  t134 = (v5060 >> 0x3c)
  t135 = (v5069 >> 0x20)
  t136 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t137 = (v5078 ^ v5056)
  t138 = (v5085 * v5045)
  t139 = (v5092 ^ v4900)
  t140 = (v5103 ^ v5096)
  t141 = (v5129 + v4402)
  t142 = (v5139 - v5131)
  t143 = (v5105 | v5038)
  t144 = concat(0x0, ((v5178 == 1) ? 0x1 : 0x0))
  t145 = (v5186 ^ v5184)
  t146 = (v5188 * v5184)
  t147 = (v5199 >> 0x3c)
  t148 = (v5208 >> 0x20)
  t149 = (v5210 >> (zext<64>(extract<7:0>(v5201)) & 0x3f))
  t150 = (v5217 ^ v5195)
  t151 = (v5242 * v5184)
  t152 = (v5249 ^ v4900)
  t153 = (v5253 - v4402)
  t154 = (v5271 - v4633)
  t155 = (v5303 + v5295)
  t156 = (v5131 + v2792)
  t157 = (v5329 + v5321)
  t158 = (v5362 & v3005)
  t159 = (v5364 + v5364)
  t160 = (v5379 + v3005)
  t161 = (v5381 - v5371)
  t162 = (v5435 * v5437)
  t163 = (v5453 | v5455)
  t164 = (v5479 & v5477)
  t165 = (v5389 & v5477)
  t166 = (v5495 >> 0x26)
  t167 = (v5504 >> 0x25)
  t168 = zext<?>(v5513)
  t169 = zext<?>(v5529)
  t170 = (v5391 & v5477)
  t171 = zext<?>(v5553)
  t172 = zext<?>(v5562)
  t173 = (v5563 << 0x26)
  t174 = (v5571 | v5538)
  t175 = (v5585 - v5443)
  t176 = (v5587 * v5464)
  t177 = (v5599 - v5443)
  t178 = (v5443 + v5595)
  t179 = (v5601 - v5595)
  t180 = (v5595 + v5439)
  t181 = (v5427 - v5625)
  t182 = (v5609 + v5645)
  t183 = (v5633 - v5645)
  t184 = (v5674 | v5455)
  t185 = (v5676 | v5643)
  t186 = (v5746 | v5690)
  t187 = (v5760 - v5762)
  t188 = (v5764 * v5753)
  t189 = (v5772 + v5762)
  t190 = (v5795 | v4104)
  t191 = (v3005 - v5578)
  t192 = (v5797 | v4064)
  t193 = concat(extract<63:8>(v5825), ((v5830 == 0) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v5825), (((v5830 == 0) ? 0x1 : 0x0) & 0xa0))
  t195 = zext<?>(v5849)
  t196 = (v5850 | v5643)
  t197 = (v5808 * v5859)
  t198 = (v5866 + v5578)
  t199 = zext<?>(v5895)
  t200 = zext<?>(v5903)
  t201 = zext<?>(v5918)
  t202 = zext<?>(v5921)
  t203 = zext<?>(v5929)
  t204 = (v5944 >> 0x18)
  t205 = zext<?>(v5953)
  t206 = zext<?>(v5956)
  t207 = zext<?>(v5973)
  t208 = zext<?>(v5976)
  t209 = concat(0x0, (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6028)
  t211 = zext<?>(v6044)
  t212 = zext<?>(v6053)
  t213 = (v6045 << 0x18)
  t214 = (v5893 >> 0x30)
  t215 = zext<?>(v6091)
  t216 = concat(0x0, (((~(v6163) & ~(v6167)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6225)
  t218 = zext<?>(v6234)
  t219 = concat(0x0, ((v6255 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6259)
  t221 = zext<?>(v6267)
  t222 = zext<?>(v6275)
  t223 = zext<?>(v6284)
  t224 = zext<?>(v6301)
  t225 = (v6310 & v6068)
  t226 = (v6302 << 0x30)
  t227 = (v6312 | v6319)
  t228 = (v6333 - v6326)
  t229 = (v6335 * v5753)
  t230 = (v6343 + v6326)
  t231 = (v6389 * v5859)
  t232 = (v6403 + v6397)
  t233 = (v6434 * v6436)
  t234 = (v6454 * v6456)
  t235 = (v6464 - v6458)
  t236 = (v6472 * v6480)
  t237 = (v6480 * v6436)
  t238 = (v6492 * v6490)
  t239 = (v6494 + v6438)
  t240 = (v6508 * v6436)
  t241 = (v6486 * v6432)
  t242 = (v6526 * v6490)
  t243 = (v6514 + v6522)
  t244 = (v6528 + v6522)
  t245 = (v6498 + v6550)
  t246 = (v6540 - v6550)
  t247 = (v6595 + v6458)
  t248 = (v6613 - v6597)
  t249 = -(v6597)
  t250 = (v6605 + v6631)
  t251 = (v6615 - v6631)
  t252 = (v6678 - v6676)
  t253 = (v6688 + v6680)
  t254 = (v6712 - v6704)
  t255 = (v6728 - v6704)
  t256 = (v6748 + v6746)
  t257 = (v6704 + v2792)
  t258 = (v6774 + v6766)
  t259 = (v6809 * v6456)
  t260 = (v6815 * v6456)
  t261 = (v6821 + v6817)
  t262 = (v6817 - v6831)
  t263 = (v6843 + v6835)
  t264 = (v6845 * v4323)
  t265 = (v6835 - v6853)
  t266 = (v6865 + v6857)
  t267 = (v6857 - v6875)
  t268 = (v6887 + v6879)
  t269 = (v6909 + v6901)
  t270 = (v6931 + v6923)
  t271 = (v6811 + v2849)
  t272 = (v6945 + v6831)
  t273 = (v6953 + v6853)
  t274 = (v6961 + v6875)
  t275 = (v7001 + v6993)
  t276 = (v7003 + v5343)
  t277 = (v7159 * v7157)
  t278 = (v7165 >> 0x20)
  t279 = (v7174 >> 0x3c)
  t280 = (v7167 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t281 = (v7183 ^ v7161)
  t282 = (v7190 * v7157)
  t283 = (v7197 ^ v7101)
  t284 = concat(extract<63:8>(v7095), 0x0)
  t285 = (v7212 * v7201)
  t286 = (v7218 ^ v7101)
  t287 = (v7220 ^ v7214)
  t288 = (v7234 * v7201)
  t289 = (v7240 - v7236)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v2953)
  t375 = extract<55:48>(v2953)
  t376 = extract<47:40>(v2953)
  t377 = extract<39:32>(v2953)
  t378 = extract<31:24>(v2953)
  t379 = extract<23:16>(v2953)
  t380 = extract<15:8>(v2953)
  t381 = extract<63:56>(v2979)
  t382 = extract<55:48>(v2979)
  t383 = extract<47:40>(v2979)
  t384 = extract<39:32>(v2979)
  t385 = extract<31:24>(v2979)
  t386 = extract<23:16>(v2979)
  t387 = extract<15:8>(v2979)
  t388 = extract<63:56>(v2992)
  t389 = extract<55:48>(v2992)
  t390 = extract<47:40>(v2992)
  t391 = extract<39:32>(v2992)
  t392 = extract<31:24>(v2992)
  t393 = extract<23:16>(v2992)
  t394 = extract<15:8>(v2992)
  t395 = extract<63:56>(v3009)
  t396 = extract<55:48>(v3009)
  t397 = extract<47:40>(v3009)
  t398 = extract<39:32>(v3009)
  t399 = extract<31:24>(v3009)
  t400 = extract<23:16>(v3009)
  t401 = extract<15:8>(v3009)
  t402 = extract<63:56>(v3035)
  t403 = extract<55:48>(v3035)
  t404 = extract<47:40>(v3035)
  t405 = extract<39:32>(v3035)
  t406 = extract<31:24>(v3035)
  t407 = extract<23:16>(v3035)
  t408 = extract<15:8>(v3035)
  t409 = extract<63:56>(v3048)
  t410 = extract<55:48>(v3048)
  t411 = extract<47:40>(v3048)
  t412 = extract<39:32>(v3048)
  t413 = extract<31:24>(v3048)
  t414 = extract<23:16>(v3048)
  t415 = extract<15:8>(v3048)
  t416 = extract<63:56>(v3061)
  t417 = extract<55:48>(v3061)
  t418 = extract<47:40>(v3061)
  t419 = extract<39:32>(v3061)
  t420 = extract<31:24>(v3061)
  t421 = extract<23:16>(v3061)
  t422 = extract<15:8>(v3061)
  t423 = extract<63:56>(v3074)
  t424 = extract<55:48>(v3074)
  t425 = extract<47:40>(v3074)
  t426 = extract<39:32>(v3074)
  t427 = extract<31:24>(v3074)
  t428 = extract<23:16>(v3074)
  t429 = extract<15:8>(v3074)
  t430 = extract<63:56>(v3087)
  t431 = extract<55:48>(v3087)
  t432 = extract<47:40>(v3087)
  t433 = extract<39:32>(v3087)
  t434 = extract<31:24>(v3087)
  t435 = extract<23:16>(v3087)
  t436 = extract<15:8>(v3087)
  t437 = (v3869 - v3876)
  t438 = (extract<31:0>(v3888) & extract<31:0>(v3816))
  t439 = extract<63:56>(v3891)
  t440 = extract<55:48>(v3891)
  t441 = extract<47:40>(v3891)
  t442 = extract<39:32>(v3891)
  t443 = extract<31:24>(v3890)
  t444 = extract<23:16>(v3890)
  t445 = extract<15:8>(v3890)
  t446 = extract<63:56>(v4064)
  t447 = extract<55:48>(v4064)
  t448 = extract<47:40>(v4064)
  t449 = extract<39:32>(v4064)
  t450 = extract<31:24>(v4064)
  t451 = extract<23:16>(v4064)
  t452 = extract<15:8>(v4064)
  t453 = extract<63:56>(v4104)
  t454 = extract<55:48>(v4104)
  t455 = extract<47:40>(v4104)
  t456 = extract<39:32>(v4104)
  t457 = extract<31:24>(v4104)
  t458 = extract<23:16>(v4104)
  t459 = extract<15:8>(v4104)
  t460 = extract<63:56>(v4256)
  t461 = extract<55:48>(v4256)
  t462 = extract<47:40>(v4256)
  t463 = extract<39:32>(v4256)
  t464 = extract<31:24>(v4256)
  t465 = extract<23:16>(v4256)
  t466 = extract<15:8>(v4256)
  t467 = (0x1 & ((v4178 == 1) ? 0x1 : 0x0))
  t468 = zext<?>(v4318)
  t469 = (extract<31:0>(v4276) & v4319)
  t470 = extract<63:56>(v4323)
  t471 = extract<55:48>(v4323)
  t472 = extract<47:40>(v4323)
  t473 = extract<39:32>(v4323)
  t474 = extract<31:24>(v4322)
  t475 = extract<23:16>(v4322)
  t476 = extract<15:8>(v4322)
  t477 = extract<63:56>(v4352)
  t478 = extract<55:48>(v4352)
  t479 = extract<47:40>(v4352)
  t480 = extract<39:32>(v4352)
  t481 = extract<31:24>(v4352)
  t482 = extract<23:16>(v4352)
  t483 = extract<15:8>(v4352)
  t484 = extract<63:56>(v5253)
  t485 = extract<55:48>(v5253)
  t486 = extract<47:40>(v5253)
  t487 = extract<39:32>(v5253)
  t488 = extract<31:24>(v5253)
  t489 = extract<23:16>(v5253)
  t490 = extract<15:8>(v5253)
  t491 = extract<63:56>(v5343)
  t492 = extract<55:48>(v5343)
  t493 = extract<47:40>(v5343)
  t494 = extract<39:32>(v5343)
  t495 = extract<31:24>(v5343)
  t496 = extract<23:16>(v5343)
  t497 = extract<15:8>(v5343)
  t498 = extract<63:56>(v5457)
  t499 = extract<55:48>(v5457)
  t500 = extract<47:40>(v5457)
  t501 = extract<39:32>(v5457)
  t502 = extract<31:24>(v5457)
  t503 = extract<23:16>(v5457)
  t504 = extract<15:8>(v5457)
  t505 = (extract<31:0>(v5506) & 0xf5d8f7)
  t506 = (v5488 - v5481)
  t507 = (extract<31:0>(v5497) + zext<?>(v5523))
  t508 = (v5488 - v5538)
  t509 = (v5529 - (v5513 + zext<?>(v5547)))
  t510 = (v5553 + 0x27aec7b)
  t511 = extract<63:56>(v5727)
  t512 = extract<55:48>(v5727)
  t513 = extract<47:40>(v5727)
  t514 = extract<39:32>(v5727)
  t515 = extract<31:24>(v5727)
  t516 = extract<23:16>(v5727)
  t517 = extract<15:8>(v5727)
  t518 = extract<63:56>(v5776)
  t519 = extract<55:48>(v5776)
  t520 = extract<47:40>(v5776)
  t521 = extract<39:32>(v5776)
  t522 = extract<31:24>(v5776)
  t523 = extract<23:16>(v5776)
  t524 = extract<15:8>(v5776)
  t525 = (((v5830 == 0) ? 0x1 : 0x0) & 0xa0)
  t526 = zext<?>(v5848)
  t527 = extract<63:56>(v5870)
  t528 = extract<55:48>(v5870)
  t529 = extract<47:40>(v5870)
  t530 = extract<39:32>(v5870)
  t531 = extract<31:24>(v5870)
  t532 = extract<23:16>(v5870)
  t533 = extract<15:8>(v5870)
  t534 = extract<31:0>(v5893)
  t535 = (v5918 & 0xffffff)
  t536 = (v5903 & 0xffffff)
  t537 = extract<31:0>(v5946)
  t538 = (v5953 & 0xffffff)
  t539 = -(v5929)
  t540 = (v5973 & 0xffffff)
  t541 = -(extract<31:0>(v6016))
  t542 = (0xffffff & v6044)
  t543 = extract<31:0>(v6075)
  t544 = (v6053 - v6028)
  t545 = extract<63:56>(v6169)
  t546 = extract<55:48>(v6169)
  t547 = extract<47:40>(v6169)
  t548 = extract<39:32>(v6169)
  t549 = extract<31:24>(v6169)
  t550 = extract<23:16>(v6169)
  t551 = extract<15:8>(v6169)
  t552 = extract<63:56>(v6184)
  t553 = extract<55:48>(v6184)
  t554 = extract<47:40>(v6184)
  t555 = extract<39:32>(v6184)
  t556 = extract<31:24>(v6184)
  t557 = extract<23:16>(v6184)
  t558 = extract<15:8>(v6184)
  t559 = extract<63:56>(v6197)
  t560 = extract<55:48>(v6197)
  t561 = extract<47:40>(v6197)
  t562 = extract<39:32>(v6197)
  t563 = extract<31:24>(v6197)
  t564 = extract<23:16>(v6197)
  t565 = extract<15:8>(v6197)
  t566 = extract<63:56>(v6210)
  t567 = extract<55:48>(v6210)
  t568 = extract<47:40>(v6210)
  t569 = extract<39:32>(v6210)
  t570 = extract<31:24>(v6210)
  t571 = extract<23:16>(v6210)
  t572 = extract<15:8>(v6210)
  t573 = (v5976 + extract<31:0>(v6016))
  t574 = -(v6225)
  t575 = (v6234 & 0xffffff)
  t576 = (extract<31:0>(v6257) & extract<31:0>(v6016))
  t577 = (v6259 | extract<31:0>(v6223))
  t578 = (v6267 + v6091)
  t579 = (v6284 - v6275)
  t580 = extract<63:56>(v6347)
  t581 = extract<55:48>(v6347)
  t582 = extract<47:40>(v6347)
  t583 = extract<39:32>(v6347)
  t584 = extract<31:24>(v6347)
  t585 = extract<23:16>(v6347)
  t586 = extract<15:8>(v6347)
  t587 = extract<63:56>(v6411)
  t588 = extract<55:48>(v6411)
  t589 = extract<47:40>(v6411)
  t590 = extract<39:32>(v6411)
  t591 = extract<31:24>(v6411)
  t592 = extract<23:16>(v6411)
  t593 = extract<15:8>(v6411)
  t594 = extract<63:56>(v6576)
  t595 = extract<55:48>(v6576)
  t596 = extract<47:40>(v6576)
  t597 = extract<39:32>(v6576)
  t598 = extract<31:24>(v6576)
  t599 = extract<23:16>(v6576)
  t600 = extract<15:8>(v6576)
  t601 = extract<63:56>(v6657)
  t602 = extract<55:48>(v6657)
  t603 = extract<47:40>(v6657)
  t604 = extract<39:32>(v6657)
  t605 = extract<31:24>(v6657)
  t606 = extract<23:16>(v6657)
  t607 = extract<15:8>(v6657)
  t608 = extract<63:56>(v6790)
  t609 = extract<55:48>(v6790)
  t610 = extract<47:40>(v6790)
  t611 = extract<39:32>(v6790)
  t612 = extract<31:24>(v6790)
  t613 = extract<23:16>(v6790)
  t614 = extract<15:8>(v6790)
  t615 = extract<63:56>(v7065)
  t616 = extract<55:48>(v7065)
  t617 = extract<47:40>(v7065)
  t618 = extract<39:32>(v7065)
  t619 = extract<31:24>(v7065)
  t620 = extract<23:16>(v7065)
  t621 = extract<15:8>(v7065)
  t622 = extract<63:56>(v7095)
  t623 = extract<55:48>(v7095)
  t624 = extract<47:40>(v7095)
  t625 = extract<39:32>(v7095)
  t626 = extract<31:24>(v7095)
  t627 = extract<23:16>(v7095)
  t628 = extract<15:8>(v7095)
  t629 = extract<7:0>(v7236)
  t630 = (0x2 * extract<7:0>(v7236))
  t631 = (0x3 * extract<7:0>(v7236))
  t632 = (0x4 * extract<7:0>(v7236))
  t633 = (0x5 * extract<7:0>(v7236))
  t634 = (0x6 * extract<7:0>(v7236))
  t635 = (0x7 * extract<7:0>(v7236))
  t636 = (0x8 * extract<7:0>(v7236))
  t637 = (0x9 * extract<7:0>(v7236))
  t638 = (0xa * extract<7:0>(v7236))
  t639 = (0xb * extract<7:0>(v7236))
  t640 = (0xc * extract<7:0>(v7236))
  t641 = (0xd * extract<7:0>(v7236))
  t642 = (0xe * extract<7:0>(v7236))
  t643 = (0xf * extract<7:0>(v7236))
  t644 = (0x10 * extract<7:0>(v7236))
  t645 = (0x11 * extract<7:0>(v7236))
  t646 = (0x12 * extract<7:0>(v7236))
  t647 = (0x13 * extract<7:0>(v7236))
  t648 = (0x14 * extract<7:0>(v7236))
  t649 = (0x15 * extract<7:0>(v7236))
  t650 = (0x16 * extract<7:0>(v7236))
  t651 = (0x17 * extract<7:0>(v7236))
  t652 = (0x18 * extract<7:0>(v7236))
  t653 = (0x19 * extract<7:0>(v7236))
  t654 = (0x1a * extract<7:0>(v7236))
  t655 = (0x1b * extract<7:0>(v7236))
  t656 = (0x1c * extract<7:0>(v7236))
  t657 = (0x1d * extract<7:0>(v7236))
  t658 = (0x1e * extract<7:0>(v7236))
  t659 = (0x1f * extract<7:0>(v7236))
  t660 = (0x20 * extract<7:0>(v7236))
  t661 = (0x21 * extract<7:0>(v7236))
  t662 = (0x22 * extract<7:0>(v7236))
  t663 = (0x23 * extract<7:0>(v7236))
  t664 = (0x24 * extract<7:0>(v7236))
  t665 = (0x25 * extract<7:0>(v7236))
  t666 = (0x26 * extract<7:0>(v7236))
  t667 = (0x27 * extract<7:0>(v7236))
  t668 = (0x28 * extract<7:0>(v7236))
  t669 = (0x29 * extract<7:0>(v7236))
  t670 = (0x2a * extract<7:0>(v7236))
  t671 = (0x2b * extract<7:0>(v7236))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c1398f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142315df1: mov rbp, rsp
    rbp = v2770;

    // 0x142315dfb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142315e06: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142315e40: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x142315e4f: mov rax, rcx
    rax = v2851;

    // 0x142315e55: mov rsi, rax
    rsi = v2855;

    // 0x142315e68: imul rdi, r14
    rdi = v2875;

    // 0x142315e8f: mov r10, r8
    r10 = v2922;

    // 0x142315e92: imul r10, r14
    r10 = v2930;

    // 0x142315ea5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142315eb8: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142315ec1: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142315ecd: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142315ed5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142315edd: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x142315eec: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142315ef8: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x142315f04: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x142315f13: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x142315f22: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142315f2e: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142315f5c: mov r11, rsi
    r11 = v3007;

    // 0x142315f78: imul r9, rdx
    r9 = v3160;

    // 0x142315fac: add rdi, r8
    rdi = v3234;

    // 0x142315fee: imul rdi, r14
    rdi = v3308;

    // 0x142316012: imul r9, rdx
    r9 = v3347;

    // 0x142316036: add rdi, r8
    rdi = v3401;

    // 0x142316063: imul r8, r14
    r8 = v3449;

    // 0x14231609a: imul r9, rdx
    r9 = v3488;

    // 0x14231609e: mov r12, rdx
    r12 = v2966;

    // 0x1423160bc: mov rsi, r13
    rsi = v3005;

    // 0x1423160bf: xor rsi, r8
    rsi = t1;

    // 0x1423160c2: imul rsi, r8
    rsi = t2;

    // 0x1423160c6: mov rcx, rsi
    rcx = v3560;

    // 0x1423160c9: shr rcx, 0x3c
    rcx = t3;

    // 0x1423160cd: mov rdi, rsi
    rdi = v3560;

    // 0x1423160d0: shr rdi, 0x20
    rdi = t4;

    // 0x1423160d4: shr rdi, cl
    rdi = t5;

    // 0x1423160d7: xor rdi, rsi
    rdi = t6;

    // 0x1423160e4: mov r10, r13
    r10 = v3005;

    // 0x1423160e7: xor r10, r9
    r10 = t7;

    // 0x1423160ea: imul r10, r9
    r10 = t8;

    // 0x1423160ee: mov rcx, r10
    rcx = v3607;

    // 0x1423160f1: shr rcx, 0x3c
    rcx = t9;

    // 0x1423160f5: mov rsi, r10
    rsi = v3607;

    // 0x1423160f8: shr rsi, 0x20
    rsi = t10;

    // 0x1423160fc: shr rsi, cl
    rsi = t11;

    // 0x1423160ff: imul rdi, r8
    rdi = t12;

    // 0x142316103: xor rsi, r10
    rsi = t13;

    // 0x142316106: imul rsi, r9
    rsi = t14;

    // 0x14231610a: xor rdi, rsi
    rdi = t15;

    // 0x142316117: mov r10, r13
    r10 = v3005;

    // 0x14231611a: xor r10, r9
    r10 = t16;

    // 0x14231611d: imul r10, r9
    r10 = t17;

    // 0x142316121: mov rcx, r10
    rcx = v3669;

    // 0x142316124: shr rcx, 0x3c
    rcx = t18;

    // 0x142316128: mov r11, r10
    r11 = v3669;

    // 0x14231612b: shr r11, 0x20
    r11 = t19;

    // 0x14231612f: shr r11, cl
    r11 = t20;

    // 0x14231613c: add r8, rdi
    r8 = t21;

    // 0x14231613f: xor r11, r10
    r11 = t22;

    // 0x142316142: imul r11, r9
    r11 = t23;

    // 0x142316146: xor r11, rsi
    r11 = t24;

    // 0x142316153: xor r9, r11
    r9 = t25;

    // 0x142316160: mov r10, r13
    r10 = v3005;

    // 0x142316163: xor r10, rdi
    r10 = t26;

    // 0x142316166: imul r10, rdi
    r10 = t27;

    // 0x14231616a: mov rcx, r10
    rcx = v3746;

    // 0x14231616d: shr rcx, 0x3c
    rcx = t28;

    // 0x142316171: mov r11, r10
    r11 = v3746;

    // 0x142316174: shr r11, 0x20
    r11 = t29;

    // 0x142316178: shr r11, cl
    r11 = t30;

    // 0x14231617b: xor r11, r10
    r11 = t31;

    // 0x14231617e: imul r11, rdi
    r11 = t32;

    // 0x142316182: xor r11, rsi
    r11 = t33;

    // 0x14231618f: xor rcx, r11
    rcx = t34;

    // 0x142316194: or rcx, r9
    rcx = t35;

    // 0x142316197: sete dil
    rdi = t36;

    // 0x1423161a5: mov r10, r13
    r10 = v3005;

    // 0x1423161a8: xor r10, r9
    r10 = t37;

    // 0x1423161ab: imul r10, r9
    r10 = t38;

    // 0x1423161af: mov rcx, r10
    rcx = v3829;

    // 0x1423161b2: shr rcx, 0x3c
    rcx = t39;

    // 0x1423161b6: mov r11, r10
    r11 = v3829;

    // 0x1423161b9: shr r11, 0x20
    r11 = t40;

    // 0x1423161bd: shr r11, cl
    r11 = t41;

    // 0x1423161c0: xor r11, r10
    r11 = t42;

    // 0x1423161c3: imul r11, r9
    r11 = t43;

    // 0x1423161c7: xor r11, rsi
    r11 = t44;

    // 0x1423161dc: sete dl
    rdx = t45;

    // 0x1423161df: and edx, edi
    rdx = t46;

    // 0x1423161ef: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3074;

    // 0x1423161f3: mov r9, rbx
    r9 = v3911;

    // 0x1423161f6: xor r9, rdi
    r9 = t47;

    // 0x1423161f9: imul r9, rdi
    r9 = t48;

    // 0x1423161fd: mov rcx, r9
    rcx = v3922;

    // 0x142316200: shr rcx, 0x3c
    rcx = t49;

    // 0x142316204: mov rsi, r9
    rsi = v3922;

    // 0x142316207: shr rsi, 0x20
    rsi = t50;

    // 0x14231620b: shr rsi, cl
    rsi = t51;

    // 0x14231620e: xor rsi, r9
    rsi = t52;

    // 0x14231621b: mov r11, rbx
    r11 = v3911;

    // 0x14231621e: xor r11, r10
    r11 = t53;

    // 0x142316221: imul r11, r10
    r11 = t54;

    // 0x142316225: mov rcx, r11
    rcx = v3969;

    // 0x142316228: shr rcx, 0x3c
    rcx = t55;

    // 0x14231622c: mov r9, r11
    r9 = v3969;

    // 0x14231622f: shr r9, 0x20
    r9 = t56;

    // 0x142316233: shr r9, cl
    r9 = t57;

    // 0x142316236: imul rsi, rdi
    rsi = t58;

    // 0x14231623a: xor r9, r11
    r9 = t59;

    // 0x14231623d: imul r9, r10
    r9 = t60;

    // 0x142316241: xor r9, rsi
    r9 = t61;

    // 0x14231624e: mov r10, rbx
    r10 = v3911;

    // 0x142316251: mov rax, rbx
    rax = v3911;

    // 0x142316254: xor r10, rdi
    r10 = t62;

    // 0x142316257: imul r10, rdi
    r10 = t63;

    // 0x14231625b: mov rcx, r10
    rcx = v4033;

    // 0x14231625e: shr rcx, 0x3c
    rcx = t64;

    // 0x142316262: mov r11, r10
    r11 = v4033;

    // 0x142316265: shr r11, 0x20
    r11 = t65;

    // 0x142316269: shr r11, cl
    r11 = t66;

    // 0x142316276: xor rcx, r9
    rcx = t67;

    // 0x142316279: mov r9, rcx
    r9 = v4064;

    // 0x142316283: xor r11, r10
    r11 = t68;

    // 0x142316286: imul r11, rdi
    r11 = t69;

    // 0x14231628a: xor r11, rsi
    r11 = t70;

    // 0x142316297: xor r10, r11
    r10 = t71;

    // 0x1423162a1: imul r8, rdx
    r8 = t72;

    // 0x1423162bd: sub rdi, r8
    rdi = t73;

    // 0x1423162c0: imul rdi, rcx
    rdi = v4159;

    // 0x1423162c4: mov rcx, r9
    rcx = v4071;

    // 0x1423162c7: or rcx, r10
    rcx = t74;

    // 0x1423162ca: sete bl
    rbx = t75;

    // 0x1423162d7: mov r10, rax
    r10 = v4024;

    // 0x1423162da: xor r10, r9
    r10 = t76;

    // 0x1423162dd: imul r10, r9
    r10 = t77;

    // 0x1423162e1: mov rcx, r10
    rcx = v4193;

    // 0x1423162e4: shr rcx, 0x3c
    rcx = t78;

    // 0x1423162e8: mov r11, r10
    r11 = v4193;

    // 0x1423162eb: shr r11, 0x20
    r11 = t79;

    // 0x1423162ef: shr r11, cl
    r11 = t80;

    // 0x1423162f2: xor r11, r10
    r11 = t81;

    // 0x1423162f5: imul r11, r9
    r11 = t82;

    // 0x1423162f9: and r14b, bl
    r14 = t83;

    // 0x1423162fc: xor r11, rsi
    r11 = t84;

    // 0x14231630b: xor rdx, r11
    rdx = t85;

    // 0x142316315: sete cl
    rcx = t86;

    // 0x142316318: mov rdx, rcx
    rdx = v4274;

    // 0x142316325: mov r10, rax
    r10 = v4024;

    // 0x142316328: xor r10, r9
    r10 = t87;

    // 0x14231632b: imul r10, r9
    r10 = t88;

    // 0x14231632f: mov rcx, r10
    rcx = v4289;

    // 0x142316332: shr rcx, 0x3c
    rcx = t89;

    // 0x142316336: mov rbx, r10
    rbx = v4289;

    // 0x142316339: shr rbx, 0x20
    rbx = t90;

    // 0x14231633d: shr rbx, cl
    rbx = t91;

    // 0x142316340: movzx ecx, r14b
    rcx = t92;

    // 0x142316344: and edx, ecx
    rdx = t93;

    // 0x14231634a: xor rbx, r10
    rbx = t94;

    // 0x14231634d: imul rbx, r9
    rbx = t95;

    // 0x142316351: xor rbx, rsi
    rbx = t96;

    // 0x14231635b: add rdi, r8
    rdi = t97;

    // 0x14231635e: mov rcx, rbx
    rcx = v4352;

    // 0x142316361: sub rcx, rdi
    rcx = t98;

    // 0x14231636e: add rbx, rcx
    rbx = t99;

    // 0x142316371: imul rbx, rdx
    rbx = t100;

    // 0x142316375: add rbx, rdi
    rbx = t101;

    // 0x142316382: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3022;

    // 0x142316386: mov r8, rdx
    r8 = v4412;

    // 0x142316389: xor r8, rdi
    r8 = v4410;

    // 0x142316390: mov rcx, r8
    rcx = v4423;

    // 0x142316397: mov rsi, r8
    rsi = v4423;

    // 0x1423163a1: mov r9, rdx
    r9 = v4412;

    // 0x1423163a4: mov rax, rdx
    rax = v4412;

    // 0x1423163b1: xor r9, r10
    r9 = v4456;

    // 0x1423163b8: mov rcx, r9
    rcx = v4465;

    // 0x1423163bf: mov rdx, r9
    rdx = v4465;

    // 0x1423163e7: mov rsi, rax
    rsi = v4454;

    // 0x1423163f4: xor rsi, r8
    rsi = v4534;

    // 0x1423163fb: mov rcx, rsi
    rcx = v4543;

    // 0x142316402: mov r9, rsi
    r9 = v4543;

    // 0x142316409: shr r9, cl
    r9 = v4558;

    // 0x142316426: mov r14, r12
    r14 = v3526;

    // 0x142316436: sub r12, rbx
    r12 = t102;

    // 0x142316441: imul r12, rsi
    r12 = v4612;

    // 0x14231644c: mov r8, rax
    r8 = v4454;

    // 0x14231644f: mov r11, rax
    r11 = v4454;

    // 0x14231645c: xor r8, r9
    r8 = v4650;

    // 0x142316463: mov rcx, r8
    rcx = v4659;

    // 0x14231646a: mov r10, r8
    r10 = v4659;

    // 0x142316493: mov rsi, rcx
    rsi = v4730;

    // 0x142316496: mov rax, r11
    rax = v4648;

    // 0x1423164a3: xor rax, r8
    rax = v4736;

    // 0x1423164aa: mov rcx, rax
    rcx = v4745;

    // 0x1423164b1: mov r9, rax
    r9 = v4745;

    // 0x1423164c1: mov r10, rsi
    r10 = v4776;

    // 0x1423164d9: mov rdx, r9
    rdx = v4807;

    // 0x1423164dc: sub rdx, rbx
    rdx = t103;

    // 0x1423164df: sub rdx, r12
    rdx = t104;

    // 0x1423164ec: mov r8, r13
    r8 = v3005;

    // 0x1423164ef: xor r8, rdi
    r8 = t105;

    // 0x1423164f2: imul r8, rdi
    r8 = t106;

    // 0x1423164f6: mov rcx, r8
    rcx = v4854;

    // 0x1423164f9: shr rcx, 0x3c
    rcx = t107;

    // 0x1423164fd: mov r15, r8
    r15 = v4854;

    // 0x142316500: shr r15, 0x20
    r15 = t108;

    // 0x142316504: shr r15, cl
    r15 = t109;

    // 0x142316511: add rsi, rdx
    rsi = t110;

    // 0x142316514: xor r15, r8
    r15 = t111;

    // 0x142316517: imul r15, rdi
    r15 = t112;

    // 0x142316525: mov r8, r13
    r8 = v3005;

    // 0x142316528: xor r8, rdi
    r8 = t113;

    // 0x14231652b: imul r8, rdi
    r8 = t114;

    // 0x14231652f: mov rcx, r8
    rcx = v4915;

    // 0x142316532: shr rcx, 0x3c
    rcx = t115;

    // 0x142316536: mov rdx, r8
    rdx = v4915;

    // 0x142316539: shr rdx, 0x20
    rdx = t116;

    // 0x14231653d: shr rdx, cl
    rdx = t117;

    // 0x142316540: xor rdx, r8
    rdx = t118;

    // 0x142316543: imul rdx, rdi
    rdx = t119;

    // 0x142316547: xor rdx, r15
    rdx = t120;

    // 0x142316554: mov r8, r13
    r8 = v3005;

    // 0x142316557: xor r8, rdi
    r8 = t121;

    // 0x14231655a: imul r8, rdi
    r8 = t122;

    // 0x14231655e: mov rcx, r8
    rcx = v4973;

    // 0x142316561: shr rcx, 0x3c
    rcx = t123;

    // 0x142316565: mov r9, r8
    r9 = v4973;

    // 0x142316568: shr r9, 0x20
    r9 = t124;

    // 0x14231656c: shr r9, cl
    r9 = t125;

    // 0x142316579: xor rcx, rdx
    rcx = t126;

    // 0x14231657c: xor r9, r8
    r9 = t127;

    // 0x14231657f: imul r9, rdi
    r9 = t128;

    // 0x142316583: xor r9, r15
    r9 = t129;

    // 0x142316590: xor r8, r9
    r8 = t130;

    // 0x142316593: or r8, rcx
    r8 = t131;

    // 0x1423165a0: mov rdi, r13
    rdi = v3005;

    // 0x1423165a3: xor rdi, rdx
    rdi = t132;

    // 0x1423165a6: imul rdi, rdx
    rdi = t133;

    // 0x1423165aa: mov rcx, rdi
    rcx = v5056;

    // 0x1423165ad: shr rcx, 0x3c
    rcx = t134;

    // 0x1423165b1: mov r9, rdi
    r9 = v5056;

    // 0x1423165b4: shr r9, 0x20
    r9 = t135;

    // 0x1423165b8: shr r9, cl
    r9 = t136;

    // 0x1423165bb: xor r9, rdi
    r9 = t137;

    // 0x1423165be: imul r9, rdx
    r9 = t138;

    // 0x1423165c2: xor r9, r15
    r9 = t139;

    // 0x1423165cf: xor rcx, r9
    rcx = t140;

    // 0x1423165d6: mov r11, qword ptr [rbp - 8]
    r11 = v3189;

    // 0x1423165dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v2805;

    // 0x1423165e4: lea rdx, [r12 + rsi]
    rdx = v4633;

    // 0x1423165e8: add rdx, rbx
    rdx = t141;

    // 0x1423165f5: sub rdi, rdx
    rdi = t142;

    // 0x142316607: or rcx, r8
    rcx = t143;

    // 0x14231660a: sete r9b
    r9 = t144;

    // 0x14231660e: mov r14, r9
    r14 = v5180;

    // 0x14231661b: mov rax, r13
    rax = v3005;

    // 0x14231661e: xor rax, r8
    rax = t145;

    // 0x142316621: imul rax, r8
    rax = t146;

    // 0x142316625: mov rcx, rax
    rcx = v5195;

    // 0x142316628: shr rcx, 0x3c
    rcx = t147;

    // 0x14231662c: mov r9, rax
    r9 = v5195;

    // 0x14231662f: shr r9, 0x20
    r9 = t148;

    // 0x142316633: shr r9, cl
    r9 = t149;

    // 0x14231663d: xor r9, rax
    r9 = t150;

    // 0x142316640: imul r9, r8
    r9 = t151;

    // 0x142316644: xor r9, r15
    r9 = t152;

    // 0x14231664e: sub r9, rbx
    r9 = t153;

    // 0x142316651: sub r9, r12
    r9 = t154;

    // 0x142316654: sub r9, rsi
    r9 = v5279;

    // 0x142316657: sub r9, rdi
    r9 = v5287;

    // 0x142316664: add rax, r9
    rax = t155;

    // 0x142316667: add rdx, qword ptr [rbp - 0x88]
    rdx = t156;

    // 0x14231666e: add rdx, rdi
    rdx = v5313;

    // 0x14231667b: add rcx, rdx
    rcx = t157;

    // 0x142316682: add rcx, rax
    rcx = v5331;

    // 0x142316693: and rax, r13
    rax = t158;

    // 0x142316696: add rax, rax
    rax = t159;

    // 0x1423166a3: add rdx, r13
    rdx = t160;

    // 0x1423166a6: mov rsi, rdx
    rsi = v5381;

    // 0x1423166a9: sub rdx, rax
    rdx = t161;

    // 0x1423166b5: mov r15, qword ptr [rbp - 0x80]
    r15 = v3102;

    // 0x1423166bc: mov r14, qword ptr [rbp - 0x28]
    r14 = v2953;

    // 0x1423166c0: sub r14, r15
    r14 = v5425;

    // 0x1423166c3: mov rcx, r14
    rcx = v5427;

    // 0x1423166c6: mov r10, qword ptr [rbp - 0x60]
    r10 = v3891;

    // 0x1423166ca: imul rcx, r10
    rcx = t162;

    // 0x1423166ce: add r15, rcx
    r15 = v5439;

    // 0x1423166d1: mov r11, qword ptr [rbp - 0x48]
    r11 = v4323;

    // 0x1423166d5: mov rax, r11
    rax = v5451;

    // 0x1423166d8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4139;

    // 0x1423166dc: or rax, rbx
    rax = t163;

    // 0x1423166df: mov r12, rax
    r12 = v5457;

    // 0x1423166f3: mov r8, r13
    r8 = v3005;

    // 0x1423166f6: and r8, rdi
    r8 = t164;

    // 0x1423166f9: and rsi, rdi
    rsi = t165;

    // 0x1423166fc: mov rax, r13
    rax = v3005;

    // 0x1423166ff: shr rax, 0x26
    rax = t166;

    // 0x142316703: mov r9, r13
    r9 = v3005;

    // 0x142316706: shr r9, 0x25
    r9 = t167;

    // 0x14231670a: and r9d, 0xf5d8f7
    r9 = t168;

    // 0x142316714: adc eax, 0
    rax = t169;

    // 0x142316717: and rdx, rdi
    rdx = t170;

    // 0x14231671d: sbb eax, r9d
    rax = t171;

    // 0x142316720: add eax, 0x27aec7b
    rax = t172;

    // 0x142316725: shl rax, 0x26
    rax = t173;

    // 0x142316729: or rax, rdx
    rax = t174;

    // 0x14231672c: mov rdx, rax
    rdx = v5578;

    // 0x14231672f: sub rdx, r15
    rdx = t175;

    // 0x142316732: imul rdx, r12
    rdx = t176;

    // 0x142316736: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3035;

    // 0x14231673a: sub rsi, r15
    rsi = t177;

    // 0x14231673d: add r15, rdx
    r15 = t178;

    // 0x142316740: sub rsi, rdx
    rsi = t179;

    // 0x142316743: add rdx, rcx
    rdx = t180;

    // 0x142316746: sub r14, rdx
    r14 = t181;

    // 0x142316749: mov rcx, rsi
    rcx = v5617;

    // 0x14231674c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4620;

    // 0x142316750: imul rcx, rsi
    rcx = v5641;

    // 0x142316754: add r15, rcx
    r15 = t182;

    // 0x142316757: sub r14, rcx
    r14 = t183;

    // 0x14231675a: mov r12, qword ptr [rbp - 0x50]
    r12 = v5224;

    // 0x14231675e: or r12, qword ptr [rbp - 0x68]
    r12 = v5149;

    // 0x142316762: mov rcx, r10
    rcx = v5437;

    // 0x142316765: or rcx, rbx
    rcx = t184;

    // 0x142316768: or rcx, rsi
    rcx = t185;

    // 0x14231676b: or rcx, r12
    rcx = v5683;

    // 0x14231676e: mov rdx, r12
    rdx = v5667;

    // 0x142316771: mov r12, qword ptr [rbp - 0x38]
    r12 = v4776;

    // 0x142316775: or rdx, r12
    rdx = v5699;

    // 0x142316778: mov r8, r14
    r8 = v5657;

    // 0x14231677f: mov rdi, rdx
    rdi = v5701;

    // 0x142316786: add r8, r15
    r8 = v5649;

    // 0x14231678d: or r12, r11
    r12 = v5451;

    // 0x142316790: or r12, rcx
    r12 = t186;

    // 0x142316793: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2979;

    // 0x142316797: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3061;

    // 0x14231679e: sub rcx, rdx
    rcx = t187;

    // 0x1423167a1: imul rcx, r12
    rcx = t188;

    // 0x1423167a5: add rcx, rdx
    rcx = t189;

    // 0x1423167ac: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4256;

    // 0x1423167b3: or rdx, qword ptr [rbp - 0xb0]
    rdx = t190;

    // 0x1423167ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x1423167c0: sub r13, rax
    r13 = t191;

    // 0x1423167c8: or rdx, qword ptr [rbp - 0xb8]
    rdx = t192;

    // 0x1423167cf: setne dl
    rdx = t193;

    // 0x1423167d2: or dl, bl
    rdx = t193;

    // 0x1423167d4: and dl, cl
    rdx = t194;

    // 0x1423167d6: movzx r15d, dl
    r15 = t195;

    // 0x1423167da: or r15, rsi
    r15 = t196;

    // 0x1423167dd: or r15, rdi
    r15 = v5852;

    // 0x1423167e0: imul r13, r15
    r13 = t197;

    // 0x1423167e4: add r13, rax
    r13 = t198;

    // 0x1423167eb: mov r11, qword ptr [rbp - 0x80]
    r11 = v3102;

    // 0x1423167f2: mov r14, qword ptr [rbp - 0x78]
    r14 = v3074;

    // 0x1423167f6: or eax, r14d
    rax = t199;

    // 0x1423167f9: lea r10d, [r11 + r14]
    r10 = t200;

    // 0x1423167fd: mov edi, r10d
    rdi = t200;

    // 0x142316808: mov ebx, r14d
    rbx = t201;

    // 0x14231680b: and ebx, esi
    rbx = t202;

    // 0x14231680d: and edi, esi
    rdi = t203;

    // 0x142316812: mov rax, r14
    rax = v5893;

    // 0x142316815: shr rax, 0x18
    rax = t204;

    // 0x142316819: mov r9d, eax
    r9 = t205;

    // 0x14231681c: and r9d, esi
    r9 = t206;

    // 0x14231681f: mov rcx, r11
    rcx = v5889;

    // 0x142316826: lea r13d, [rcx + rax]
    r13 = t207;

    // 0x14231682a: or eax, ecx
    rax = t208;

    // 0x14231683a: seta bl
    rbx = t209;

    // 0x14231683d: add r13d, r8d
    r13 = t207;

    // 0x142316840: mov edi, r13d
    rdi = t207;

    // 0x142316843: and edi, esi
    rdi = t210;

    // 0x142316848: sub r13d, ebx
    r13 = t211;

    // 0x14231684b: and esi, r13d
    rsi = t212;

    // 0x14231684e: shl r13, 0x18
    r13 = t213;

    // 0x142316852: or r10, r13
    r10 = v6061;

    // 0x142316855: shr r14, 0x30
    r14 = t214;

    // 0x142316860: or r13d, r14d
    r13 = t215;

    // 0x142316885: mov rdx, qword ptr [rbp - 8]
    rdx = v5343;

    // 0x142316889: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2673;

    // 0x142316893: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5727;

    // 0x14231689b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5776;

    // 0x1423168a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5870;

    // 0x1423168ae: seta cl
    rcx = t216;

    // 0x1423168b1: add eax, ebx
    rax = t217;

    // 0x1423168b3: neg eax
    rax = t218;

    // 0x1423168bc: sete dl
    rdx = t219;

    // 0x1423168bf: and edx, ebx
    rdx = t220;

    // 0x1423168c1: or edx, ecx
    rdx = t221;

    // 0x1423168c3: add edx, r13d
    rdx = t222;

    // 0x1423168c6: add r11d, r14d
    r11 = t223;

    // 0x1423168c9: add r11d, r9d
    r11 = t223;

    // 0x1423168cc: sub r11d, edx
    r11 = t224;

    // 0x1423168d9: and rax, r10
    rax = t225;

    // 0x1423168dc: shl r11, 0x30
    r11 = t226;

    // 0x1423168e0: or rax, r11
    rax = t227;

    // 0x1423168e3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3009;

    // 0x1423168ea: sub rcx, rax
    rcx = t228;

    // 0x1423168ed: imul rcx, r12
    rcx = t229;

    // 0x1423168f1: add rcx, rax
    rcx = t230;

    // 0x142316909: mov r9, qword ptr [rbp - 0x70]
    r9 = v3022;

    // 0x14231690d: mov rcx, r9
    rcx = v6375;

    // 0x142316920: imul rdx, r15
    rdx = t231;

    // 0x142316931: add rcx, rdx
    rcx = t232;

    // 0x14231693b: mov r12, rsi
    r12 = v6171;

    // 0x14231694c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3048;

    // 0x142316953: imul rcx, rbx
    rcx = t233;

    // 0x142316957: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3087;

    // 0x14231695e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3267;

    // 0x142316965: sub r11, r15
    r11 = v6442;

    // 0x142316968: mov rdx, r11
    rdx = v6446;

    // 0x14231696b: mov r14, qword ptr [rbp - 0x60]
    r14 = v3891;

    // 0x14231696f: imul rdx, r14
    rdx = t234;

    // 0x142316973: mov r10, qword ptr [rbp - 0x100]
    r10 = v2992;

    // 0x14231697a: sub r10, r15
    r10 = v6462;

    // 0x14231697d: sub r10, rdx
    r10 = t235;

    // 0x142316980: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5457;

    // 0x142316987: imul r10, rsi
    r10 = t236;

    // 0x14231698b: imul rsi, rbx
    rsi = t237;

    // 0x142316999: mov r8, rsi
    r8 = v6486;

    // 0x14231699c: imul r8, rdi
    r8 = t238;

    // 0x1423169a0: add r8, rcx
    r8 = t239;

    // 0x1423169aa: imul r9, rbx
    r9 = t240;

    // 0x1423169ae: add rcx, r9
    rcx = v6510;

    // 0x1423169b1: imul rsi, rax
    rsi = t241;

    // 0x1423169b5: mov rax, rbx
    rax = v6436;

    // 0x1423169b8: imul rax, rdi
    rax = t242;

    // 0x1423169bc: add rcx, rsi
    rcx = t243;

    // 0x1423169bf: add rax, rsi
    rax = t244;

    // 0x1423169c2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4620;

    // 0x1423169c6: imul rcx, rsi
    rcx = v6532;

    // 0x1423169ca: add r8, rcx
    r8 = t245;

    // 0x1423169cd: sub rax, rcx
    rax = t246;

    // 0x1423169d0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5701;

    // 0x1423169d8: add rax, r8
    rax = v6554;

    // 0x1423169e3: mov rax, r10
    rax = v6482;

    // 0x1423169e6: add rax, rdx
    rax = t247;

    // 0x1423169e9: add r15, rax
    r15 = v6597;

    // 0x1423169ec: mov rcx, r11
    rcx = v6446;

    // 0x1423169ef: sub rcx, rax
    rcx = t248;

    // 0x1423169f2: neg rax
    rax = t249;

    // 0x1423169f5: imul rax, rsi
    rax = v6623;

    // 0x1423169f9: mov r8, rsi
    r8 = v6548;

    // 0x1423169fc: add r15, rax
    r15 = t250;

    // 0x1423169ff: sub rcx, rax
    rcx = t251;

    // 0x142316a06: add rcx, r15
    rcx = v6637;

    // 0x142316a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4352;

    // 0x142316a18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4807;

    // 0x142316a1f: sub rdx, rcx
    rdx = t252;

    // 0x142316a2c: add rax, rdx
    rax = t253;

    // 0x142316a2f: mov r9, qword ptr [rbp - 0x38]
    r9 = v4776;

    // 0x142316a37: add rax, rcx
    rax = v6676;

    // 0x142316a44: sub rcx, rax
    rcx = t254;

    // 0x142316a47: mov r10, qword ptr [rbp - 0x68]
    r10 = v5149;

    // 0x142316a4f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5253;

    // 0x142316a56: sub rdx, rax
    rdx = t255;

    // 0x142316a59: sub rdx, rcx
    rdx = v6730;

    // 0x142316a5c: mov rsi, rdx
    rsi = v6738;

    // 0x142316a69: add rdx, rsi
    rdx = t256;

    // 0x142316a6c: add rax, qword ptr [rbp - 0x88]
    rax = t257;

    // 0x142316a73: add rax, rcx
    rax = v6758;

    // 0x142316a80: add rcx, rax
    rcx = t258;

    // 0x142316a83: mov r11, qword ptr [rbp - 0x50]
    r11 = v5224;

    // 0x142316a8b: add rcx, rdx
    rcx = v6776;

    // 0x142316aa0: imul rax, r14
    rax = t259;

    // 0x142316aae: imul rdx, r14
    rdx = t260;

    // 0x142316abc: add rcx, rdx
    rcx = t261;

    // 0x142316abf: imul rcx, qword ptr [rbp - 0x58]
    rcx = v6823;

    // 0x142316ac4: sub rdx, rcx
    rdx = t262;

    // 0x142316ad1: add rsi, rdx
    rsi = t263;

    // 0x142316ad4: imul rsi, qword ptr [rbp - 0x48]
    rsi = t264;

    // 0x142316ad9: sub rdx, rsi
    rdx = t265;

    // 0x142316ae6: add rdi, rdx
    rdi = t266;

    // 0x142316ae9: imul rdi, r8
    rdi = v6867;

    // 0x142316aed: sub rdx, rdi
    rdx = t267;

    // 0x142316afa: add r8, rdx
    r8 = t268;

    // 0x142316b01: sub rdx, r8
    rdx = v6879;

    // 0x142316b0e: add r9, rdx
    r9 = t269;

    // 0x142316b15: sub rdx, r9
    rdx = v6901;

    // 0x142316b22: add r10, rdx
    r10 = t270;

    // 0x142316b29: add rax, qword ptr [rbp - 0xf8]
    rax = t271;

    // 0x142316b30: add rax, rcx
    rax = t272;

    // 0x142316b33: add rax, rsi
    rax = t273;

    // 0x142316b36: add rax, rdi
    rax = t274;

    // 0x142316b39: add rax, r8
    rax = v6969;

    // 0x142316b3c: add rax, r9
    rax = v6977;

    // 0x142316b3f: add rax, r10
    rax = v6985;

    // 0x142316b4c: add rcx, rax
    rcx = t275;

    // 0x142316b4f: add rcx, qword ptr [rbp - 8]
    rcx = t276;

    // 0x142316b5a: pop rbp
    rbp = v2057;

    // 0x1404974d0: mov rsp, r12
    rsp = v6430;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6184;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6197;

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
    rsi = v6210;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6347;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6411;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6576;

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
    rdx = v6657;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v7045;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v7101;

    // 0x14000b692: imul r9, r8
    r9 = t277;

    // 0x14000b696: mov r10, r9
    r10 = v7161;

    // 0x14000b699: shr r10, 0x20
    r10 = t278;

    // 0x14000b69d: mov rcx, r9
    rcx = v7161;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t279;

    // 0x14000b6a4: shr r10, cl
    r10 = t280;

    // 0x14000b6a7: xor r10, r9
    r10 = t281;

    // 0x14000b6aa: imul r10, r8
    r10 = t282;

    // 0x14000b6ae: xor r10, rdx
    r10 = t283;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t284;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t285;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t286;

    // 0x14000b6d8: xor rcx, rax
    rcx = t287;

    // 0x14000b6e5: imul rax, r10
    rax = t288;

    // 0x14000b6f0: sub rdx, rax
    rdx = t289;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x1403fe04d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c139a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c139b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142315df0: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142315dff: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x38;
    *(uint8_t*)0x7fff001fedae = 0x3a;
    *(uint8_t*)0x7fff001fedad = 0x48;
    *(uint8_t*)0x7fff001fedac = 0x82;
    *(uint8_t*)0x7fff001fedab = 0x1f;
    *(uint8_t*)0x7fff001fedaa = 0x89;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142315e25: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5f60a719e519beb5;

    // 0x142315e39: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5f60a719e519beb6;

    // 0x142315ea2: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x4101637c4d073ee8;

    // 0x142315eaa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t374;
    *(uint8_t*)0x7fff001fee0e = t375;
    *(uint8_t*)0x7fff001fee0d = t376;
    *(uint8_t*)0x7fff001fee0c = t377;
    *(uint8_t*)0x7fff001fee0b = t378;
    *(uint8_t*)0x7fff001fee0a = t379;
    *(uint8_t*)0x7fff001fee09 = t380;
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x142315eb1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x142315ebd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v2979;

    // 0x142315ec6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t388;
    *(uint8_t*)0x7fff001fed36 = t389;
    *(uint8_t*)0x7fff001fed35 = t390;
    *(uint8_t*)0x7fff001fed34 = t391;
    *(uint8_t*)0x7fff001fed33 = t392;
    *(uint8_t*)0x7fff001fed32 = t393;
    *(uint8_t*)0x7fff001fed31 = t394;
    *(uint64_t*)0x7fff001fed30 = v2992;

    // 0x142315ee5: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t395;
    *(uint8_t*)0x7fff001fed5e = t396;
    *(uint8_t*)0x7fff001fed5d = t397;
    *(uint8_t*)0x7fff001fed5c = t398;
    *(uint8_t*)0x7fff001fed5b = t399;
    *(uint8_t*)0x7fff001fed5a = t400;
    *(uint8_t*)0x7fff001fed59 = t401;
    *(uint64_t*)0x7fff001fed58 = v3009;

    // 0x142315ef4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3022;

    // 0x142315f00: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v3035;

    // 0x142315f0c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v3048;

    // 0x142315f1b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t416;
    *(uint8_t*)0x7fff001fed66 = t417;
    *(uint8_t*)0x7fff001fed65 = t418;
    *(uint8_t*)0x7fff001fed64 = t419;
    *(uint8_t*)0x7fff001fed63 = t420;
    *(uint8_t*)0x7fff001fed62 = t421;
    *(uint8_t*)0x7fff001fed61 = t422;
    *(uint64_t*)0x7fff001fed60 = v3061;

    // 0x142315f2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t423;
    *(uint8_t*)0x7fff001fedbe = t424;
    *(uint8_t*)0x7fff001fedbd = t425;
    *(uint8_t*)0x7fff001fedbc = t426;
    *(uint8_t*)0x7fff001fedbb = t427;
    *(uint8_t*)0x7fff001fedba = t428;
    *(uint8_t*)0x7fff001fedb9 = t429;
    *(uint64_t*)0x7fff001fedb8 = v3074;

    // 0x142315f36: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t430;
    *(uint8_t*)0x7fff001fed46 = t431;
    *(uint8_t*)0x7fff001fed45 = t432;
    *(uint8_t*)0x7fff001fed44 = t433;
    *(uint8_t*)0x7fff001fed43 = t434;
    *(uint8_t*)0x7fff001fed42 = t435;
    *(uint8_t*)0x7fff001fed41 = t436;
    *(uint64_t*)0x7fff001fed40 = v3087;

    // 0x142315f4b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3102;

    // 0x142315f88: cmp r15, r11
    *(bytes<0>*)<sym> = 0xf1cb19663806d6b4;

    // 0x142315f94: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2849;

    // 0x142315fa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3189;

    // 0x142315fbd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3267;

    // 0x1423160ae: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v3528;

    // 0x1423161d4: cmp r11, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x1423161df: and edx, edi
    *(bytes<0>*)<sym> = t438;

    // 0x1423161e1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t439;
    *(uint8_t*)0x7fff001fedd6 = t440;
    *(uint8_t*)0x7fff001fedd5 = t441;
    *(uint8_t*)0x7fff001fedd4 = t442;
    *(uint8_t*)0x7fff001fedd3 = t443;
    *(uint8_t*)0x7fff001fedd2 = t444;
    *(uint8_t*)0x7fff001fedd1 = t445;
    *(uint64_t*)0x7fff001fedd0 = v3891;

    // 0x14231627c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t446;
    *(uint8_t*)0x7fff001fed7e = t447;
    *(uint8_t*)0x7fff001fed7d = t448;
    *(uint8_t*)0x7fff001fed7c = t449;
    *(uint8_t*)0x7fff001fed7b = t450;
    *(uint8_t*)0x7fff001fed7a = t451;
    *(uint8_t*)0x7fff001fed79 = t452;
    *(uint64_t*)0x7fff001fed78 = v4064;

    // 0x14231629a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t453;
    *(uint8_t*)0x7fff001fed86 = t454;
    *(uint8_t*)0x7fff001fed85 = t455;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint8_t*)0x7fff001fed83 = t457;
    *(uint8_t*)0x7fff001fed82 = t458;
    *(uint8_t*)0x7fff001fed81 = t459;
    *(uint64_t*)0x7fff001fed80 = v4104;

    // 0x1423162a8: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0xcd;
    *(uint8_t*)0x7fff001fee16 = 0x96;
    *(uint8_t*)0x7fff001fee15 = 0x82;
    *(uint8_t*)0x7fff001fee14 = 0xba;
    *(uint8_t*)0x7fff001fee13 = 0xbb;
    *(uint8_t*)0x7fff001fee12 = 0x8d;
    *(uint8_t*)0x7fff001fee11 = 0x9c;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1423162af: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4139;

    // 0x14231630e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t460;
    *(uint8_t*)0x7fff001fed8e = t461;
    *(uint8_t*)0x7fff001fed8d = t462;
    *(uint8_t*)0x7fff001fed8c = t463;
    *(uint8_t*)0x7fff001fed8b = t464;
    *(uint8_t*)0x7fff001fed8a = t465;
    *(uint8_t*)0x7fff001fed89 = t466;
    *(uint64_t*)0x7fff001fed88 = v4256;

    // 0x142316340: movzx ecx, r14b
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x142316344: and edx, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x142316346: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t470;
    *(uint8_t*)0x7fff001fedee = t471;
    *(uint8_t*)0x7fff001feded = t472;
    *(uint8_t*)0x7fff001fedec = t473;
    *(uint8_t*)0x7fff001fedeb = t474;
    *(uint8_t*)0x7fff001fedea = t475;
    *(uint8_t*)0x7fff001fede9 = t476;
    *(uint64_t*)0x7fff001fede8 = v4323;

    // 0x142316354: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t477;
    *(uint8_t*)0x7fff001fed6e = t478;
    *(uint8_t*)0x7fff001fed6d = t479;
    *(uint8_t*)0x7fff001fed6c = t480;
    *(uint8_t*)0x7fff001fed6b = t481;
    *(uint8_t*)0x7fff001fed6a = t482;
    *(uint8_t*)0x7fff001fed69 = t483;
    *(uint64_t*)0x7fff001fed68 = v4352;

    // 0x14231643d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4620;

    // 0x14231648d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6e398b89ab1d3b77;

    // 0x1423164c4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4776;

    // 0x1423164d2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0x8f;
    *(uint8_t*)0x7fff001fed75 = 0x4d;
    *(uint8_t*)0x7fff001fed74 = 0xd2;
    *(uint8_t*)0x7fff001fed73 = 0x6d;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0xcd;
    *(uint64_t*)0x7fff001fed70 = v4807;

    // 0x1423165fc: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5149;

    // 0x142316639: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5224;

    // 0x142316647: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t484;
    *(uint8_t*)0x7fff001fed9e = t485;
    *(uint8_t*)0x7fff001fed9d = t486;
    *(uint8_t*)0x7fff001fed9c = t487;
    *(uint8_t*)0x7fff001fed9b = t488;
    *(uint8_t*)0x7fff001fed9a = t489;
    *(uint8_t*)0x7fff001fed99 = t490;
    *(uint64_t*)0x7fff001fed98 = v5253;

    // 0x142316685: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t491;
    *(uint8_t*)0x7fff001fee2e = t492;
    *(uint8_t*)0x7fff001fee2d = t493;
    *(uint8_t*)0x7fff001fee2c = t494;
    *(uint8_t*)0x7fff001fee2b = t495;
    *(uint8_t*)0x7fff001fee2a = t496;
    *(uint8_t*)0x7fff001fee29 = t497;
    *(uint64_t*)0x7fff001fee28 = v5343;

    // 0x1423166e2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v5457;

    // 0x14231670a: and r9d, 0xf5d8f7
    *(bytes<0>*)<sym> = t505;

    // 0x142316711: cmp rsi, r8
    *(bytes<0>*)<sym> = t506;

    // 0x142316714: adc eax, 0
    *(bytes<0>*)<sym> = t507;

    // 0x14231671a: cmp rsi, rdx
    *(bytes<0>*)<sym> = t508;

    // 0x14231671d: sbb eax, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x142316720: add eax, 0x27aec7b
    *(bytes<0>*)<sym> = t510;

    // 0x142316782: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5701;

    // 0x142316789: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v5727;

    // 0x1423167a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v5776;

    // 0x1423167d6: movzx r15d, dl
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x1423167e7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t527;
    *(uint8_t*)0x7fff001fee1e = t528;
    *(uint8_t*)0x7fff001fee1d = t529;
    *(uint8_t*)0x7fff001fee1c = t530;
    *(uint8_t*)0x7fff001fee1b = t531;
    *(uint8_t*)0x7fff001fee1a = t532;
    *(uint8_t*)0x7fff001fee19 = t533;
    *(uint64_t*)0x7fff001fee18 = v5870;

    // 0x1423167f6: or eax, r14d
    *(bytes<0>*)<sym> = t534;

    // 0x1423167f9: lea r10d, [r11 + r14]
    *(bytes<0>*)<sym> = t534;

    // 0x142316808: mov ebx, r14d
    *(bytes<0>*)<sym> = t534;

    // 0x14231680b: and ebx, esi
    *(bytes<0>*)<sym> = t535;

    // 0x14231680d: and edi, esi
    *(bytes<0>*)<sym> = t536;

    // 0x142316819: mov r9d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x14231681c: and r9d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x142316826: lea r13d, [rcx + rax]
    *(bytes<0>*)<sym> = t537;

    // 0x14231682a: or eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x14231682f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316837: cmp r10d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x142316843: and edi, esi
    *(bytes<0>*)<sym> = t540;

    // 0x142316848: sub r13d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x14231684b: and esi, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x142316860: or r13d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x142316865: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316871: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316883: cmp esi, edi
    *(bytes<0>*)<sym> = t544;

    // 0x142316890: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t545;
    *(uint8_t*)0x7fff001fee46 = t546;
    *(uint8_t*)0x7fff001fee45 = t547;
    *(uint8_t*)0x7fff001fee44 = t548;
    *(uint8_t*)0x7fff001fee43 = t549;
    *(uint8_t*)0x7fff001fee42 = t550;
    *(uint8_t*)0x7fff001fee41 = t551;
    *(uint64_t*)0x7fff001fee40 = v6169;

    // 0x142316897: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t552;
    *(uint8_t*)0x7fff001fee4e = t553;
    *(uint8_t*)0x7fff001fee4d = t554;
    *(uint8_t*)0x7fff001fee4c = t555;
    *(uint8_t*)0x7fff001fee4b = t556;
    *(uint8_t*)0x7fff001fee4a = t557;
    *(uint8_t*)0x7fff001fee49 = t558;
    *(uint64_t*)0x7fff001fee48 = v6184;

    // 0x14231689f: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t559;
    *(uint8_t*)0x7fff001fee76 = t560;
    *(uint8_t*)0x7fff001fee75 = t561;
    *(uint8_t*)0x7fff001fee74 = t562;
    *(uint8_t*)0x7fff001fee73 = t563;
    *(uint8_t*)0x7fff001fee72 = t564;
    *(uint8_t*)0x7fff001fee71 = t565;
    *(uint64_t*)0x7fff001fee70 = v6197;

    // 0x1423168a7: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t566;
    *(uint8_t*)0x7fff001feece = t567;
    *(uint8_t*)0x7fff001feecd = t568;
    *(uint8_t*)0x7fff001feecc = t569;
    *(uint8_t*)0x7fff001feecb = t570;
    *(uint8_t*)0x7fff001feeca = t571;
    *(uint8_t*)0x7fff001feec9 = t572;
    *(uint64_t*)0x7fff001feec8 = v6210;

    // 0x1423168b1: add eax, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x1423168b3: neg eax
    *(bytes<0>*)<sym> = t574;

    // 0x1423168b7: test eax, 0xffffff
    *(bytes<0>*)<sym> = t575;

    // 0x1423168bf: and edx, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x1423168c1: or edx, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1423168c3: add edx, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x1423168c6: add r11d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x1423168cc: sub r11d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x1423168f4: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t580;
    *(uint8_t*)0x7fff001fef2e = t581;
    *(uint8_t*)0x7fff001fef2d = t582;
    *(uint8_t*)0x7fff001fef2c = t583;
    *(uint8_t*)0x7fff001fef2b = t584;
    *(uint8_t*)0x7fff001fef2a = t585;
    *(uint8_t*)0x7fff001fef29 = t586;
    *(uint64_t*)0x7fff001fef28 = v6347;

    // 0x142316934: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t587;
    *(uint8_t*)0x7fff001fef36 = t588;
    *(uint8_t*)0x7fff001fef35 = t589;
    *(uint8_t*)0x7fff001fef34 = t590;
    *(uint8_t*)0x7fff001fef33 = t591;
    *(uint8_t*)0x7fff001fef32 = t592;
    *(uint8_t*)0x7fff001fef31 = t593;
    *(uint64_t*)0x7fff001fef30 = v6411;

    // 0x1423169db: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t594;
    *(uint8_t*)0x7fff001fef66 = t595;
    *(uint8_t*)0x7fff001fef65 = t596;
    *(uint8_t*)0x7fff001fef64 = t597;
    *(uint8_t*)0x7fff001fef63 = t598;
    *(uint8_t*)0x7fff001fef62 = t599;
    *(uint8_t*)0x7fff001fef61 = t600;
    *(uint64_t*)0x7fff001fef60 = v6576;

    // 0x142316a09: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v6657;

    // 0x142316a8e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v6790;

    // 0x1404974d3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1404974d8;

    // 0x1404974e0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1404974e4;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t615;
    *(uint8_t*)0x7fff001feff6 = t616;
    *(uint8_t*)0x7fff001feff5 = t617;
    *(uint8_t*)0x7fff001feff4 = t618;
    *(uint8_t*)0x7fff001feff3 = t619;
    *(uint8_t*)0x7fff001feff2 = t620;
    *(uint8_t*)0x7fff001feff1 = t621;
    *(uint64_t*)0x7fff001feff0 = v7065;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v7095;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d0635949f668: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xc255d0635949f66a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xc255d0635949f66c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xc255d0635949f66e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xc255d0635949f670: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xc255d0635949f672: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xc255d0635949f674: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xc255d0635949f676: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xc255d0635949f678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xc255d0635949f67a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xc255d0635949f67c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xc255d0635949f67e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xc255d0635949f680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xc255d0635949f682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xc255d0635949f684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xc255d0635949f686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xc255d0635949f688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xc255d0635949f68a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xc255d0635949f68c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xc255d0635949f68e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xc255d0635949f690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xc255d0635949f692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xc255d0635949f694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xc255d0635949f696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xc255d0635949f698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xc255d0635949f69a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xc255d0635949f69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xc255d0635949f69e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xc255d0635949f6a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xc255d0635949f6a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xc255d0635949f6a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xc255d0635949f6a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xc255d0635949f6a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xc255d0635949f6aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xc255d0635949f6ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xc255d0635949f6ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xc255d0635949f6b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xc255d0635949f6b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xc255d0635949f6b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xc255d0635949f6b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xc255d0635949f6b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xc255d0635949f6ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xc255d0635949f6bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;
```
