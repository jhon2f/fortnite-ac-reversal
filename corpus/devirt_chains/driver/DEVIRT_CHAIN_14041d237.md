# Devirtualized pseudocode — chain driver_14041d237

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d237` |
| seed | `0x25dc6e01df06ced7` |
| insns_emulated | `892` |
| expected_insns | `748` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 1270 |
| stmts after lifting | 2052 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 520 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3124 ^ v3122)
    t2 = (v3128 * v3122)
    t3 = (v3139 >> 0x3c)
    t4 = (v3148 >> 0x20)
    t5 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
    t6 = (v3157 ^ v3135)
    t7 = (v3173 ^ v3171)
    t8 = (v3175 * v3171)
    t9 = (v3186 >> 0x3c)
   t10 = (v3195 >> 0x20)
   t11 = (v3197 >> (zext<64>(extract<7:0>(v3188)) & 0x3f))
   t12 = (v3164 * v3122)
   t13 = (v3204 ^ v3182)
   t14 = (v3215 * v3171)
   t15 = (v3211 ^ v3222)
   t16 = (v3235 ^ v3233)
   t17 = (v3239 * v3233)
   t18 = (v3250 >> 0x3c)
   t19 = (v3259 >> 0x20)
   t20 = (v3261 >> (zext<64>(extract<7:0>(v3252)) & 0x3f))
   t21 = (v3275 + v3226)
   t22 = (v3268 ^ v3246)
   t23 = (v3285 * v3233)
   t24 = (v3292 ^ v3222)
   t25 = (v3303 ^ v3296)
   t26 = (v3314 ^ v3312)
   t27 = (v3327 * v3312)
   t28 = (v3338 >> 0x3c)
   t29 = (v3347 >> 0x20)
   t30 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t31 = (v3356 ^ v3334)
   t32 = (v3363 * v3312)
   t33 = (v3370 ^ v3222)
   t34 = (v3381 ^ v3374)
   t35 = (v3383 | v3305)
   t36 = concat(0x0, ((v3417 == 1) ? 0x1 : 0x0))
   t37 = (v3423 ^ v3421)
   t38 = (v3425 * v3421)
   t39 = (v3436 >> 0x3c)
   t40 = (v3445 >> 0x20)
   t41 = (v3447 >> (zext<64>(extract<7:0>(v3438)) & 0x3f))
   t42 = (v3454 ^ v3432)
   t43 = (v3461 * v3421)
   t44 = (v3468 ^ v3222)
   t45 = concat(0x0, ((v3494 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3498)
   t47 = (v3499 * v3277)
   t48 = (v3533 ^ v3531)
   t49 = (v3537 * v3531)
   t50 = (v3548 >> 0x3c)
   t51 = (v3557 >> 0x20)
   t52 = (v3559 >> (zext<64>(extract<7:0>(v3550)) & 0x3f))
   t53 = (v3566 ^ v3544)
   t54 = (v3573 * v3531)
   t55 = (v3586 ^ v3584)
   t56 = (v3588 * v3584)
   t57 = (v3599 >> 0x3c)
   t58 = (v3608 >> 0x20)
   t59 = (v3610 >> (zext<64>(extract<7:0>(v3601)) & 0x3f))
   t60 = (v3617 ^ v3595)
   t61 = (v3624 * v3584)
   t62 = (v3580 ^ v3631)
   t63 = (v3644 ^ v3642)
   t64 = (v3648 * v3642)
   t65 = (v3659 >> 0x3c)
   t66 = (v3668 >> 0x20)
   t67 = (v3670 >> (zext<64>(extract<7:0>(v3661)) & 0x3f))
   t68 = (v3684 ^ v3635)
   t69 = (v3677 ^ v3655)
   t70 = (v3693 * v3642)
   t71 = (v3700 ^ v3631)
   t72 = (v3711 ^ v3704)
   t73 = (v3713 | v3686)
   t74 = (v3729 ^ v3727)
   t75 = (v3744 * v3727)
   t76 = (v3755 >> 0x3c)
   t77 = (v3764 >> 0x20)
   t78 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t79 = (v3773 ^ v3751)
   t80 = (v3780 * v3727)
   t81 = (v3787 ^ v3631)
   t82 = (v3798 ^ v3791)
   t83 = (v3840 - v3506)
   t84 = (v3842 + 0xd1826)
   t85 = (v3800 | v3720)
   t86 = concat(0x0, ((v3867 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v3873)
   t88 = (v3896 ^ v3894)
   t89 = (v3898 * v3894)
   t90 = (v3909 >> 0x3c)
   t91 = (v3918 >> 0x20)
   t92 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t93 = (v3927 ^ v3905)
   t94 = (v3934 * v3894)
   t95 = (v3941 ^ v3631)
   t96 = (v3858 + v3506)
   t97 = (v3971 - v3963)
   t98 = (v3981 + v3973)
   t99 = (v3983 * v3881)
  t100 = (v4035 + v3963)
  t101 = (v4201 - v4039)
  t102 = (v4416 - v4039)
  t103 = (v4418 - v4224)
  t104 = (v4438 ^ v4436)
  t105 = (v4440 * v4436)
  t106 = (v4451 >> 0x3c)
  t107 = (v4460 >> 0x20)
  t108 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
  t109 = (v4476 + v4426)
  t110 = (v4469 ^ v4447)
  t111 = (v4486 * v4436)
  t112 = (v4499 ^ v4497)
  t113 = (v4501 * v4497)
  t114 = (v4512 >> 0x3c)
  t115 = (v4521 >> 0x20)
  t116 = (v4523 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
  t117 = (v4530 ^ v4508)
  t118 = (v4537 * v4497)
  t119 = (v4493 ^ v4544)
  t120 = (v4555 ^ v4548)
  t121 = (v4566 ^ v4564)
  t122 = (v4568 * v4564)
  t123 = (v4579 >> 0x3c)
  t124 = (v4590 >> 0x20)
  t125 = (v4592 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
  t126 = (v4599 ^ v4575)
  t127 = (v4606 * v4564)
  t128 = (v4613 ^ v4544)
  t129 = (v4624 ^ v4617)
  t130 = (v4650 + v4039)
  t131 = (v4660 - v4652)
  t132 = (v4626 | v4557)
  t133 = concat(extract<63:8>(v4557), ((v4692 == 1) ? 0x1 : 0x0))
  t134 = (v4698 ^ v4696)
  t135 = (v4711 * v4696)
  t136 = (v4722 >> 0x3c)
  t137 = (v4731 >> 0x20)
  t138 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
  t139 = concat(extract<63:8>(v4557), (((v4692 == 1) ? 0x1 : 0x0) & 0x1))
  t140 = (v4740 ^ v4718)
  t141 = (v4754 * v4696)
  t142 = (v4761 ^ v4544)
  t143 = concat(0x0, ((v4780 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v4787)
  t145 = zext<?>(v4790)
  t146 = (v4434 ^ v4811)
  t147 = (v4813 * v4811)
  t148 = (v4824 >> 0x3c)
  t149 = (v4833 >> 0x20)
  t150 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
  t151 = (v4842 ^ v4820)
  t152 = (v4849 * v4811)
  t153 = (v4856 ^ v4544)
  t154 = (v4878 - v4039)
  t155 = (v4880 - v4224)
  t156 = (v4896 - v4683)
  t157 = (v4912 + v4904)
  t158 = (v4652 + v4922)
  t159 = (v4935 + v4683)
  t160 = (v4914 * v4798)
  t161 = (v4943 + v4951)
  t162 = zext<?>(v4978)
  t163 = zext<?>(v4981)
  t164 = zext<?>(v4989)
  t165 = zext<?>(v4992)
  t166 = zext<?>(v5000)
  t167 = zext<?>(v5009)
  t168 = zext<?>(v5012)
  t169 = zext<?>(v5020)
  t170 = zext<?>(v5029)
  t171 = zext<?>(v5032)
  t172 = zext<?>(v5041)
  t173 = (v5049 >> 0x17)
  t174 = zext<?>(v5058)
  t175 = zext<?>(v5061)
  t176 = (v5069 >> 0x16)
  t177 = zext<?>(v5080)
  t178 = concat(0x0, (((~(v5097) & ~(v5101)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5113)
  t180 = zext<?>(v5206)
  t181 = zext<?>(v5215)
  t182 = (v5216 << 0x17)
  t183 = (v5042 | v5226)
  t184 = zext<?>(v5240)
  t185 = zext<?>(v5248)
  t186 = (v5258 >> 0x2e)
  t187 = (v5256 >> 0x2d)
  t188 = zext<?>(v5274)
  t189 = concat(0x0, (((~(v5291) & ~(v5295)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v5306)
  t191 = concat(0x0, ((v5313 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v5317)
  t193 = zext<?>(v5325)
  t194 = zext<?>(v5333)
  t195 = zext<?>(v5350)
  t196 = zext<?>(v5359)
  t197 = (v5368 & v5233)
  t198 = zext<?>(v5377)
  t199 = (v5378 << 0x2e)
  t200 = (v5370 | v5386)
  t201 = (v5420 * v5393)
  t202 = (v5439 | v5441)
  t203 = (v5486 - v5393)
  t204 = (v5488 * v5468)
  t205 = (v5496 + v5393)
  t206 = (v5393 - v5508)
  t207 = (v5508 + v5520)
  t208 = (v5532 - v5524)
  t209 = (v5534 + v5404)
  t210 = (v5422 - v5524)
  t211 = (v5574 + v5572)
  t212 = (v5584 + v5600)
  t213 = (v5592 + v5600)
  t214 = -(v5612)
  t215 = (v5620 * v5437)
  t216 = (v5628 + v5604)
  t217 = (v5642 + v5640)
  t218 = (v5644 + 0x3423a)
  t219 = (v5704 - v5702)
  t220 = (v5714 * v5706)
  t221 = (v5721 + v5702)
  t222 = (v5702 - v5744)
  t223 = (v5760 | v5767)
  t224 = (v5769 | v5443)
  t225 = (v5783 * v5754)
  t226 = (v5790 + v5744)
  t227 = (v5836 * v5468)
  t228 = (v5850 + v5844)
  t229 = (v5887 * v5883)
  t230 = (v5889 + v5881)
  t231 = (v5901 * v5881)
  t232 = (v5907 * v5883)
  t233 = (v5903 + v5909)
  t234 = (v5933 * v5443)
  t235 = (v5941 + v5925)
  t236 = (v5953 - v5955)
  t237 = zext<?>(v5980)
  t238 = zext<?>(v5983)
  t239 = zext<?>(v5991)
  t240 = (v6000 + v5978)
  t241 = (v6002 - v5992)
  t242 = (v6022 & v6020)
  t243 = (v6010 & v6020)
  t244 = (v6038 >> 0x23)
  t245 = (v5978 >> 0x22)
  t246 = zext<?>(v6054)
  t247 = zext<?>(v6070)
  t248 = (v6012 & v6020)
  t249 = zext<?>(v6094)
  t250 = zext<?>(v6114)
  t251 = (v6115 << 0x23)
  t252 = (v6079 - v5955)
  t253 = (v6132 + v6123)
  t254 = (v6140 - v5974)
  t255 = (v6158 + v5974)
  t256 = (v6130 + v6162)
  t257 = -(v6162)
  t258 = (v6178 * v6186)
  t259 = (v6188 + v6170)
  t260 = (v6211 + v3945)
  t261 = (v6213 * v5767)
  t262 = (v6225 - v6221)
  t263 = (v6235 + v6227)
  t264 = (v6221 + v6249)
  t265 = (v6267 - v6259)
  t266 = (v6277 + v6259)
  t267 = (v6269 * v6186)
  t268 = (v6279 + v6287)
  t269 = (v6312 + v4860)
  t270 = (v6339 | v3822)
  t271 = (v6341 * v6350)
  t272 = (v6356 + v6352)
  t273 = (v6348 * v6370)
  t274 = (v6352 - v6366)
  t275 = (v6370 + v6376)
  t276 = (v6404 + v6396)
  t277 = (v6396 - v6414)
  t278 = (v6418 + v6426)
  t279 = (v6428 * v6186)
  t280 = (v6372 + v2869)
  t281 = (v6440 + v6366)
  t282 = (v6456 + v6414)
  t283 = (v6464 + v6436)
  t284 = (v6480 + v6472)
  t285 = (v6482 + v5652)
  t286 = (v6582 * v6797)
  t287 = (v6803 >> 0x20)
  t288 = (v6812 >> 0x3c)
  t289 = (v6805 >> (zext<64>(extract<7:0>(v6814)) & 0x3f))
  t290 = (v6821 ^ v6799)
  t291 = (v6830 * v6797)
  t292 = (v6837 ^ v6793)
  t293 = (v6848 * v6841)
  t294 = (v6854 ^ v6850)
  t295 = concat(extract<63:8>(v6856), 0x0)
  t296 = concat(extract<63:8>(v6856), 0x8)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2403)
  t361 = extract<55:48>(v2403)
  t362 = extract<47:40>(v2403)
  t363 = extract<39:32>(v2403)
  t364 = extract<31:24>(v2403)
  t365 = extract<23:16>(v2403)
  t366 = extract<15:8>(v2403)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2049)
  t375 = extract<55:48>(v2049)
  t376 = extract<47:40>(v2049)
  t377 = extract<39:32>(v2049)
  t378 = extract<31:24>(v2049)
  t379 = extract<23:16>(v2049)
  t380 = extract<15:8>(v2049)
  t381 = extract<63:56>(v3237)
  t382 = extract<55:48>(v3237)
  t383 = extract<47:40>(v3237)
  t384 = extract<39:32>(v3237)
  t385 = extract<31:24>(v3237)
  t386 = extract<23:16>(v3237)
  t387 = extract<15:8>(v3237)
  t388 = (v3472 - v3479)
  t389 = (extract<31:0>(v3496) & extract<31:0>(v3419))
  t390 = extract<63:56>(v3646)
  t391 = extract<55:48>(v3646)
  t392 = extract<47:40>(v3646)
  t393 = extract<39:32>(v3646)
  t394 = extract<31:24>(v3646)
  t395 = extract<23:16>(v3646)
  t396 = extract<15:8>(v3646)
  t397 = (extract<31:0>(v3871) & 0x1)
  t398 = extract<63:56>(v3874)
  t399 = extract<55:48>(v3874)
  t400 = extract<47:40>(v3874)
  t401 = extract<39:32>(v3874)
  t402 = extract<31:24>(v3873)
  t403 = extract<23:16>(v3873)
  t404 = extract<15:8>(v3873)
  t405 = extract<63:56>(v3945)
  t406 = extract<55:48>(v3945)
  t407 = extract<47:40>(v3945)
  t408 = extract<39:32>(v3945)
  t409 = extract<31:24>(v3945)
  t410 = extract<23:16>(v3945)
  t411 = extract<15:8>(v3945)
  t412 = extract<63:56>(v4434)
  t413 = extract<55:48>(v4434)
  t414 = extract<47:40>(v4434)
  t415 = extract<39:32>(v4434)
  t416 = extract<31:24>(v4434)
  t417 = extract<23:16>(v4434)
  t418 = extract<15:8>(v4434)
  t419 = (v4765 - v4772)
  t420 = (((v4692 == 1) ? 0x1 : 0x0) & 0x1)
  t421 = zext<?>(v4786)
  t422 = (extract<31:0>(v4784) & v4787)
  t423 = extract<63:56>(v4791)
  t424 = extract<55:48>(v4791)
  t425 = extract<47:40>(v4791)
  t426 = extract<39:32>(v4791)
  t427 = extract<31:24>(v4790)
  t428 = extract<23:16>(v4790)
  t429 = extract<15:8>(v4790)
  t430 = extract<63:56>(v4860)
  t431 = extract<55:48>(v4860)
  t432 = extract<47:40>(v4860)
  t433 = extract<39:32>(v4860)
  t434 = extract<31:24>(v4860)
  t435 = extract<23:16>(v4860)
  t436 = extract<15:8>(v4860)
  t437 = extract<63:56>(v4955)
  t438 = extract<55:48>(v4955)
  t439 = extract<47:40>(v4955)
  t440 = extract<39:32>(v4955)
  t441 = extract<31:24>(v4955)
  t442 = extract<23:16>(v4955)
  t443 = extract<15:8>(v4955)
  t444 = extract<31:0>(v4976)
  t445 = (v4978 & 0x7fffff)
  t446 = (v4989 & 0x3b567)
  t447 = (v4992 + v4992)
  t448 = extract<31:0>((0x43b567 + v4976))
  t449 = (v5009 & 0x7fffff)
  t450 = -(v5000)
  t451 = extract<31:0>((v4976 + v5021))
  t452 = (v5029 + 0x43b567)
  t453 = (v5032 & 0x7fffff)
  t454 = extract<31:0>(v5051)
  t455 = (v5058 & 0x7fffff)
  t456 = (extract<31:0>(v5073) & 0x17cdff)
  t457 = (v5041 - v5012)
  t458 = (v5012 - v4981)
  t459 = ((extract<31:0>(v5051) + 0x4be6ff) + zext<?>(v5107))
  t460 = extract<63:56>(v5122)
  t461 = extract<55:48>(v5122)
  t462 = extract<47:40>(v5122)
  t463 = extract<39:32>(v5122)
  t464 = extract<31:24>(v5122)
  t465 = extract<23:16>(v5122)
  t466 = extract<15:8>(v5122)
  t467 = extract<63:56>(v5135)
  t468 = extract<55:48>(v5135)
  t469 = extract<47:40>(v5135)
  t470 = extract<39:32>(v5135)
  t471 = extract<31:24>(v5135)
  t472 = extract<23:16>(v5135)
  t473 = extract<15:8>(v5135)
  t474 = extract<63:56>(v5148)
  t475 = extract<55:48>(v5148)
  t476 = extract<47:40>(v5148)
  t477 = extract<39:32>(v5148)
  t478 = extract<31:24>(v5148)
  t479 = extract<23:16>(v5148)
  t480 = extract<15:8>(v5148)
  t481 = extract<63:56>(v5161)
  t482 = extract<55:48>(v5161)
  t483 = extract<47:40>(v5161)
  t484 = extract<39:32>(v5161)
  t485 = extract<31:24>(v5161)
  t486 = extract<23:16>(v5161)
  t487 = extract<15:8>(v5161)
  t488 = (v5113 - v5080)
  t489 = (v5206 - extract<31:0>(v5103))
  t490 = (v5215 & 0x7fffff)
  t491 = (v5113 & 0x7fffff)
  t492 = (extract<31:0>(v5267) & 0x3f585)
  t493 = (v5240 - v5248)
  t494 = (v5080 + extract<31:0>(v5103))
  t495 = (extract<31:0>(v5315) & extract<31:0>(v5103))
  t496 = (v5317 | extract<31:0>(v5297))
  t497 = (v5325 + v5274)
  t498 = (v5248 - v5061)
  t499 = (extract<31:0>(v5260) + zext<?>(v5344))
  t500 = (v5350 - v5333)
  t501 = (v5359 + 0x1fac2)
  t502 = extract<63:56>(v5468)
  t503 = extract<55:48>(v5468)
  t504 = extract<47:40>(v5468)
  t505 = extract<39:32>(v5468)
  t506 = extract<31:24>(v5468)
  t507 = extract<23:16>(v5468)
  t508 = extract<15:8>(v5468)
  t509 = extract<63:56>(v5652)
  t510 = extract<55:48>(v5652)
  t511 = extract<47:40>(v5652)
  t512 = extract<39:32>(v5652)
  t513 = extract<31:24>(v5652)
  t514 = extract<23:16>(v5652)
  t515 = extract<15:8>(v5652)
  t516 = extract<63:56>(v5632)
  t517 = extract<55:48>(v5632)
  t518 = extract<47:40>(v5632)
  t519 = extract<39:32>(v5632)
  t520 = extract<31:24>(v5632)
  t521 = extract<23:16>(v5632)
  t522 = extract<15:8>(v5632)
  t523 = extract<63:56>(v5725)
  t524 = extract<55:48>(v5725)
  t525 = extract<47:40>(v5725)
  t526 = extract<39:32>(v5725)
  t527 = extract<31:24>(v5725)
  t528 = extract<23:16>(v5725)
  t529 = extract<15:8>(v5725)
  t530 = extract<63:56>(v5794)
  t531 = extract<55:48>(v5794)
  t532 = extract<47:40>(v5794)
  t533 = extract<39:32>(v5794)
  t534 = extract<31:24>(v5794)
  t535 = extract<23:16>(v5794)
  t536 = extract<15:8>(v5794)
  t537 = extract<63:56>(v5500)
  t538 = extract<55:48>(v5500)
  t539 = extract<47:40>(v5500)
  t540 = extract<39:32>(v5500)
  t541 = extract<31:24>(v5500)
  t542 = extract<23:16>(v5500)
  t543 = extract<15:8>(v5500)
  t544 = extract<63:56>(v5858)
  t545 = extract<55:48>(v5858)
  t546 = extract<47:40>(v5858)
  t547 = extract<39:32>(v5858)
  t548 = extract<31:24>(v5858)
  t549 = extract<23:16>(v5858)
  t550 = extract<15:8>(v5858)
  t551 = extract<31:0>(v5978)
  t552 = (v5980 & 0xdee91e3)
  t553 = (v5983 + v5983)
  t554 = (extract<31:0>(v6047) & 0xc0f4813)
  t555 = (v6031 - v6024)
  t556 = (extract<31:0>(v6040) + zext<?>(v6064))
  t557 = (v6031 - v6079)
  t558 = (v6070 - (v6054 + zext<?>(v6088)))
  t559 = extract<63:56>(v5945)
  t560 = extract<55:48>(v5945)
  t561 = extract<47:40>(v5945)
  t562 = extract<39:32>(v5945)
  t563 = extract<31:24>(v5945)
  t564 = extract<23:16>(v5945)
  t565 = extract<15:8>(v5945)
  t566 = (v6094 + 0x607a409)
  t567 = extract<63:56>(v6192)
  t568 = extract<55:48>(v6192)
  t569 = extract<47:40>(v6192)
  t570 = extract<39:32>(v6192)
  t571 = extract<31:24>(v6192)
  t572 = extract<23:16>(v6192)
  t573 = extract<15:8>(v6192)
  t574 = extract<63:56>(v6291)
  t575 = extract<55:48>(v6291)
  t576 = extract<47:40>(v6291)
  t577 = extract<39:32>(v6291)
  t578 = extract<31:24>(v6291)
  t579 = extract<23:16>(v6291)
  t580 = extract<15:8>(v6291)
  t581 = extract<63:56>(v6320)
  t582 = extract<55:48>(v6320)
  t583 = extract<47:40>(v6320)
  t584 = extract<39:32>(v6320)
  t585 = extract<31:24>(v6320)
  t586 = extract<23:16>(v6320)
  t587 = extract<15:8>(v6320)
  t588 = extract<63:56>(v6562)
  t589 = extract<55:48>(v6562)
  t590 = extract<47:40>(v6562)
  t591 = extract<39:32>(v6562)
  t592 = extract<31:24>(v6562)
  t593 = extract<23:16>(v6562)
  t594 = extract<15:8>(v6562)
  t595 = extract<63:56>(v6538)
  t596 = extract<55:48>(v6538)
  t597 = extract<47:40>(v6538)
  t598 = extract<39:32>(v6538)
  t599 = extract<31:24>(v6538)
  t600 = extract<23:16>(v6538)
  t601 = extract<15:8>(v6538)
  t602 = extract<63:56>(v6560)
  t603 = extract<55:48>(v6560)
  t604 = extract<47:40>(v6560)
  t605 = extract<39:32>(v6560)
  t606 = extract<31:24>(v6560)
  t607 = extract<23:16>(v6560)
  t608 = extract<15:8>(v6560)
  t609 = extract<63:56>(v6546)
  t610 = extract<55:48>(v6546)
  t611 = extract<47:40>(v6546)
  t612 = extract<39:32>(v6546)
  t613 = extract<31:24>(v6546)
  t614 = extract<23:16>(v6546)
  t615 = extract<15:8>(v6546)
  t616 = extract<63:56>(v6578)
  t617 = extract<55:48>(v6578)
  t618 = extract<47:40>(v6578)
  t619 = extract<39:32>(v6578)
  t620 = extract<31:24>(v6578)
  t621 = extract<23:16>(v6578)
  t622 = extract<15:8>(v6578)
  t623 = extract<63:56>(v6576)
  t624 = extract<55:48>(v6576)
  t625 = extract<47:40>(v6576)
  t626 = extract<39:32>(v6576)
  t627 = extract<31:24>(v6576)
  t628 = extract<23:16>(v6576)
  t629 = extract<15:8>(v6576)
  t630 = (v6856 - 0x40)
  t631 = (v6856 - 0x320)
  t632 = extract<63:56>(v6795)
  t633 = extract<55:48>(v6795)
  t634 = extract<47:40>(v6795)
  t635 = extract<39:32>(v6795)
  t636 = extract<31:24>(v6795)
  t637 = extract<23:16>(v6795)
  t638 = extract<15:8>(v6795)
  t639 = extract<63:56>(v6856)
  t640 = extract<55:48>(v6856)
  t641 = extract<47:40>(v6856)
  t642 = extract<39:32>(v6856)
  t643 = extract<31:24>(v6856)
  t644 = extract<23:16>(v6856)
  t645 = extract<15:8>(v6856)
  t646 = extract<63:56>(v6793)
  t647 = extract<55:48>(v6793)
  t648 = extract<47:40>(v6793)
  t649 = extract<39:32>(v6793)
  t650 = extract<31:24>(v6793)
  t651 = extract<23:16>(v6793)
  t652 = extract<15:8>(v6793)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e9bc42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401888d4: mov rbp, rsp
    rbp = v2783;

    // 0x1401888de: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1401888ed: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14018891f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140188942: mov rcx, rdx
    rcx = v2805;

    // 0x140188958: imul rdx, r9
    rdx = v2913;

    // 0x1401889b3: mov r14, rcx
    r14 = v3020;

    // 0x1401889f0: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1401889f5: imul rdx, rdi
    rdx = v3058;

    // 0x1401889f9: mov r15, rdi
    r15 = v2991;

    // 0x140188a14: mov rax, rcx
    rax = v3084;

    // 0x140188a17: mov r10, rcx
    r10 = v3084;

    // 0x140188a1a: xor rax, rdx
    rax = t1;

    // 0x140188a1d: imul rax, rdx
    rax = t2;

    // 0x140188a21: mov rcx, rax
    rcx = v3135;

    // 0x140188a24: shr rcx, 0x3c
    rcx = t3;

    // 0x140188a28: mov rsi, rax
    rsi = v3135;

    // 0x140188a2b: shr rsi, 0x20
    rsi = t4;

    // 0x140188a2f: shr rsi, cl
    rsi = t5;

    // 0x140188a32: xor rsi, rax
    rsi = t6;

    // 0x140188a3f: mov r8, r10
    r8 = v3126;

    // 0x140188a42: xor r8, rdi
    r8 = t7;

    // 0x140188a45: imul r8, rdi
    r8 = t8;

    // 0x140188a49: mov rcx, r8
    rcx = v3182;

    // 0x140188a4c: shr rcx, 0x3c
    rcx = t9;

    // 0x140188a50: mov rax, r8
    rax = v3182;

    // 0x140188a53: shr rax, 0x20
    rax = t10;

    // 0x140188a57: shr rax, cl
    rax = t11;

    // 0x140188a5a: imul rsi, rdx
    rsi = t12;

    // 0x140188a5e: xor rax, r8
    rax = t13;

    // 0x140188a61: imul rax, rdi
    rax = t14;

    // 0x140188a65: xor rsi, rax
    rsi = t15;

    // 0x140188a72: mov r8, r10
    r8 = v3126;

    // 0x140188a75: mov r11, r10
    r11 = v3126;

    // 0x140188a78: xor r8, rdi
    r8 = t16;

    // 0x140188a7b: imul r8, rdi
    r8 = t17;

    // 0x140188a7f: mov rcx, r8
    rcx = v3246;

    // 0x140188a82: shr rcx, 0x3c
    rcx = t18;

    // 0x140188a86: mov r10, r8
    r10 = v3246;

    // 0x140188a89: shr r10, 0x20
    r10 = t19;

    // 0x140188a8d: shr r10, cl
    r10 = t20;

    // 0x140188a9a: add rdx, rsi
    rdx = t21;

    // 0x140188a9d: xor r10, r8
    r10 = t22;

    // 0x140188aa0: imul r10, rdi
    r10 = t23;

    // 0x140188aa4: xor r10, rax
    r10 = t24;

    // 0x140188ab1: xor rdi, r10
    rdi = t25;

    // 0x140188abe: mov r8, r11
    r8 = v3237;

    // 0x140188ac8: xor r8, rsi
    r8 = t26;

    // 0x140188acb: imul r8, rsi
    r8 = t27;

    // 0x140188acf: mov rcx, r8
    rcx = v3334;

    // 0x140188ad2: shr rcx, 0x3c
    rcx = t28;

    // 0x140188ad6: mov r10, r8
    r10 = v3334;

    // 0x140188ad9: shr r10, 0x20
    r10 = t29;

    // 0x140188add: shr r10, cl
    r10 = t30;

    // 0x140188ae0: xor r10, r8
    r10 = t31;

    // 0x140188ae3: imul r10, rsi
    r10 = t32;

    // 0x140188ae7: xor r10, rax
    r10 = t33;

    // 0x140188af4: xor rcx, r10
    rcx = t34;

    // 0x140188af7: imul r14, r15
    r14 = v3028;

    // 0x140188b04: or rcx, rdi
    rcx = t35;

    // 0x140188b07: sete sil
    rsi = t36;

    // 0x140188b15: mov r8, r11
    r8 = v3237;

    // 0x140188b18: xor r8, rdi
    r8 = t37;

    // 0x140188b1b: imul r8, rdi
    r8 = t38;

    // 0x140188b1f: mov rcx, r8
    rcx = v3432;

    // 0x140188b22: shr rcx, 0x3c
    rcx = t39;

    // 0x140188b26: mov r10, r8
    r10 = v3432;

    // 0x140188b29: shr r10, 0x20
    r10 = t40;

    // 0x140188b2d: shr r10, cl
    r10 = t41;

    // 0x140188b30: xor r10, r8
    r10 = t42;

    // 0x140188b33: imul r10, rdi
    r10 = t43;

    // 0x140188b37: xor r10, rax
    r10 = t44;

    // 0x140188b49: sete al
    rax = t45;

    // 0x140188b4c: and eax, esi
    rax = t46;

    // 0x140188b4e: imul rax, rdx
    rax = t47;

    // 0x140188b64: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140188b76: mov r8, rcx
    r8 = v3529;

    // 0x140188b79: mov r11, rcx
    r11 = v3529;

    // 0x140188b7c: xor r8, rsi
    r8 = t48;

    // 0x140188b7f: imul r8, rsi
    r8 = t49;

    // 0x140188b83: mov rcx, r8
    rcx = v3544;

    // 0x140188b86: shr rcx, 0x3c
    rcx = t50;

    // 0x140188b8a: mov rdi, r8
    rdi = v3544;

    // 0x140188b8d: shr rdi, 0x20
    rdi = t51;

    // 0x140188b91: shr rdi, cl
    rdi = t52;

    // 0x140188b94: xor rdi, r8
    rdi = t53;

    // 0x140188b97: imul rdi, rsi
    rdi = t54;

    // 0x140188ba5: mov r10, r11
    r10 = v3535;

    // 0x140188ba8: xor r10, r8
    r10 = t55;

    // 0x140188bab: imul r10, r8
    r10 = t56;

    // 0x140188baf: mov rcx, r10
    rcx = v3595;

    // 0x140188bb2: shr rcx, 0x3c
    rcx = t57;

    // 0x140188bb6: mov rsi, r10
    rsi = v3595;

    // 0x140188bb9: shr rsi, 0x20
    rsi = t58;

    // 0x140188bbd: shr rsi, cl
    rsi = t59;

    // 0x140188bc0: xor rsi, r10
    rsi = t60;

    // 0x140188bc3: imul rsi, r8
    rsi = t61;

    // 0x140188bc7: xor rdi, rsi
    rdi = t62;

    // 0x140188bd4: mov r10, r11
    r10 = v3535;

    // 0x140188bd7: mov r14, r11
    r14 = v3535;

    // 0x140188bda: xor r10, r8
    r10 = t63;

    // 0x140188bdd: imul r10, r8
    r10 = t64;

    // 0x140188be1: mov rcx, r10
    rcx = v3655;

    // 0x140188be4: shr rcx, 0x3c
    rcx = t65;

    // 0x140188be8: mov r11, r10
    r11 = v3655;

    // 0x140188beb: shr r11, 0x20
    r11 = t66;

    // 0x140188bef: shr r11, cl
    r11 = t67;

    // 0x140188bfc: xor rcx, rdi
    rcx = t68;

    // 0x140188bff: xor r11, r10
    r11 = t69;

    // 0x140188c02: imul r11, r8
    r11 = t70;

    // 0x140188c06: xor r11, rsi
    r11 = t71;

    // 0x140188c13: xor rdi, r11
    rdi = t72;

    // 0x140188c16: or rdi, rcx
    rdi = t73;

    // 0x140188c23: mov r10, r14
    r10 = v3646;

    // 0x140188c26: mov r15, r14
    r15 = v3646;

    // 0x140188c2d: xor r10, r8
    r10 = t74;

    // 0x140188c30: imul r10, r8
    r10 = t75;

    // 0x140188c34: mov rcx, r10
    rcx = v3751;

    // 0x140188c37: shr rcx, 0x3c
    rcx = t76;

    // 0x140188c3b: mov r11, r10
    r11 = v3751;

    // 0x140188c3e: shr r11, 0x20
    r11 = t77;

    // 0x140188c42: shr r11, cl
    r11 = t78;

    // 0x140188c45: xor r11, r10
    r11 = t79;

    // 0x140188c48: imul r11, r8
    r11 = t80;

    // 0x140188c4c: xor r11, rsi
    r11 = t81;

    // 0x140188c59: xor rcx, r11
    rcx = t82;

    // 0x140188c5f: mov r11, rbx
    r11 = v2818;

    // 0x140188c77: sub r8, rax
    r8 = t83;

    // 0x140188c7a: add r8, 0xd1826
    r8 = t84;

    // 0x140188c81: imul r8, r10
    r8 = v3850;

    // 0x140188c85: or rcx, rdi
    rcx = t85;

    // 0x140188c8d: sete cl
    rcx = t86;

    // 0x140188c90: and ecx, edx
    rcx = t87;

    // 0x140188c92: mov r14, rcx
    r14 = v3874;

    // 0x140188ca3: mov rdi, r15
    rdi = v3731;

    // 0x140188ca6: xor rdi, rdx
    rdi = t88;

    // 0x140188ca9: imul rdi, rdx
    rdi = t89;

    // 0x140188cad: mov rcx, rdi
    rcx = v3905;

    // 0x140188cb0: shr rcx, 0x3c
    rcx = t90;

    // 0x140188cb4: mov r10, rdi
    r10 = v3905;

    // 0x140188cb7: shr r10, 0x20
    r10 = t91;

    // 0x140188cbb: shr r10, cl
    r10 = t92;

    // 0x140188cbe: xor r10, rdi
    r10 = t93;

    // 0x140188cc1: imul r10, rdx
    r10 = t94;

    // 0x140188cc5: xor r10, rsi
    r10 = t95;

    // 0x140188ccf: add r8, rax
    r8 = t96;

    // 0x140188cd2: mov rax, r10
    rax = v3945;

    // 0x140188cd5: sub rax, r8
    rax = t97;

    // 0x140188ce2: add rbx, rax
    rbx = t98;

    // 0x140188ce5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140188cf7: mov rsi, rax
    rsi = v3991;

    // 0x140188cfa: mov rdi, rax
    rdi = v3991;

    // 0x140188cfd: xor rsi, rdx
    rsi = v3993;

    // 0x140188d04: mov rcx, rsi
    rcx = v4006;

    // 0x140188d0b: mov rax, rsi
    rax = v4006;

    // 0x140188d15: imul rbx, r14
    rbx = t99;

    // 0x140188d19: add rbx, r8
    rbx = t100;

    // 0x140188d2d: mov r8, rdi
    r8 = v3997;

    // 0x140188d30: xor r8, rsi
    r8 = v4058;

    // 0x140188d37: mov rcx, r8
    rcx = v4069;

    // 0x140188d3e: mov rdx, r8
    rdx = v4069;

    // 0x140188d5c: mov r8, rdi
    r8 = v3997;

    // 0x140188d5f: xor r8, rsi
    r8 = v4116;

    // 0x140188d66: mov rcx, r8
    rcx = v4127;

    // 0x140188d6d: mov r10, r8
    r10 = v4127;

    // 0x140188d74: shr r10, cl
    r10 = v4142;

    // 0x140188dab: sub r14, rbx
    r14 = t101;

    // 0x140188db9: imul r14, rsi
    r14 = v4203;

    // 0x140188dd0: mov r9, rdi
    r9 = v3997;

    // 0x140188dda: xor r9, rsi
    r9 = v4244;

    // 0x140188de1: mov rcx, r9
    rcx = v4266;

    // 0x140188de8: mov r10, r9
    r10 = v4266;

    // 0x140188e27: mov rsi, rdi
    rsi = v3997;

    // 0x140188e2a: xor rsi, rdx
    rsi = v4347;

    // 0x140188e31: mov rcx, rsi
    rcx = v4358;

    // 0x140188e38: mov rdi, rsi
    rdi = v4358;

    // 0x140188e53: mov rax, rdi
    rax = v4398;

    // 0x140188e56: sub rax, rbx
    rax = t102;

    // 0x140188e59: sub rax, r14
    rax = t103;

    // 0x140188e5c: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140188e6e: mov r10, rdi
    r10 = v4434;

    // 0x140188e71: xor r10, r9
    r10 = t104;

    // 0x140188e74: imul r10, r9
    r10 = t105;

    // 0x140188e78: mov rcx, r10
    rcx = v4447;

    // 0x140188e7b: shr rcx, 0x3c
    rcx = t106;

    // 0x140188e7f: mov rdx, r10
    rdx = v4447;

    // 0x140188e82: shr rdx, 0x20
    rdx = t107;

    // 0x140188e86: shr rdx, cl
    rdx = t108;

    // 0x140188e93: add r11, rax
    r11 = t109;

    // 0x140188e96: xor rdx, r10
    rdx = t110;

    // 0x140188e99: imul rdx, r9
    rdx = t111;

    // 0x140188ea7: mov r10, rdi
    r10 = v4434;

    // 0x140188eaa: xor r10, r9
    r10 = t112;

    // 0x140188ead: imul r10, r9
    r10 = t113;

    // 0x140188eb1: mov rcx, r10
    rcx = v4508;

    // 0x140188eb4: shr rcx, 0x3c
    rcx = t114;

    // 0x140188eb8: mov rsi, r10
    rsi = v4508;

    // 0x140188ebb: shr rsi, 0x20
    rsi = t115;

    // 0x140188ebf: shr rsi, cl
    rsi = t116;

    // 0x140188ec2: xor rsi, r10
    rsi = t117;

    // 0x140188ec5: imul rsi, r9
    rsi = t118;

    // 0x140188ec9: xor rdx, rsi
    rdx = t119;

    // 0x140188ed6: xor r10, rdx
    r10 = t120;

    // 0x140188ee3: mov r9, rdi
    r9 = v4434;

    // 0x140188ee6: xor r9, rdx
    r9 = t121;

    // 0x140188ee9: imul r9, rdx
    r9 = t122;

    // 0x140188eed: mov rcx, r9
    rcx = v4575;

    // 0x140188ef0: shr rcx, 0x3c
    rcx = t123;

    // 0x140188ef4: mov r15, r12
    r15 = v2673;

    // 0x140188ef7: mov r12, r9
    r12 = v4575;

    // 0x140188efa: shr r12, 0x20
    r12 = t124;

    // 0x140188efe: shr r12, cl
    r12 = t125;

    // 0x140188f01: xor r12, r9
    r12 = t126;

    // 0x140188f04: imul r12, rdx
    r12 = t127;

    // 0x140188f08: xor r12, rsi
    r12 = t128;

    // 0x140188f15: xor rcx, r12
    rcx = t129;

    // 0x140188f1c: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x140188f23: mov r9, qword ptr [rbp - 8]
    r9 = v2991;

    // 0x140188f2a: lea r8, [r14 + r11]
    r8 = v4224;

    // 0x140188f2e: add r8, rbx
    r8 = t130;

    // 0x140188f3b: sub rdx, r8
    rdx = t131;

    // 0x140188f46: imul rdx, rax
    rdx = v4662;

    // 0x140188f4a: or rcx, r10
    rcx = t132;

    // 0x140188f4d: sete r10b
    r10 = t133;

    // 0x140188f5b: mov rax, rdi
    rax = v4434;

    // 0x140188f62: xor rax, r12
    rax = t134;

    // 0x140188f65: imul rax, r12
    rax = t135;

    // 0x140188f69: mov rcx, rax
    rcx = v4718;

    // 0x140188f6c: shr rcx, 0x3c
    rcx = t136;

    // 0x140188f70: mov r13, rax
    r13 = v4718;

    // 0x140188f73: shr r13, 0x20
    r13 = t137;

    // 0x140188f77: shr r13, cl
    r13 = t138;

    // 0x140188f7a: and r10b, r9b
    r10 = t139;

    // 0x140188f7d: xor r13, rax
    r13 = t140;

    // 0x140188f80: imul r13, r12
    r13 = t141;

    // 0x140188f84: xor r13, rsi
    r13 = t142;

    // 0x140188f99: sete cl
    rcx = t143;

    // 0x140188f9c: movzx eax, r10b
    rax = t144;

    // 0x140188fa0: and ecx, eax
    rcx = t145;

    // 0x140188fa2: mov r12, rcx
    r12 = v4791;

    // 0x140188fb3: xor rdi, rax
    rdi = t146;

    // 0x140188fb6: imul rdi, rax
    rdi = t147;

    // 0x140188fba: mov rcx, rdi
    rcx = v4820;

    // 0x140188fbd: shr rcx, 0x3c
    rcx = t148;

    // 0x140188fc1: mov r9, rdi
    r9 = v4820;

    // 0x140188fc4: shr r9, 0x20
    r9 = t149;

    // 0x140188fc8: shr r9, cl
    r9 = t150;

    // 0x140188fcb: xor r9, rdi
    r9 = t151;

    // 0x140188fce: imul r9, rax
    r9 = t152;

    // 0x140188fd2: xor r9, rsi
    r9 = t153;

    // 0x140188fdc: mov rax, r9
    rax = v4860;

    // 0x140188fdf: sub rax, rbx
    rax = t154;

    // 0x140188fe2: sub rax, r14
    rax = t155;

    // 0x140188fe5: sub rax, r11
    rax = v4888;

    // 0x140188fe8: sub rax, rdx
    rax = t156;

    // 0x140188ff5: add rcx, rax
    rcx = t157;

    // 0x140188ff8: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x140188fff: add r8, rax
    r8 = t158;

    // 0x140189002: add r8, rdx
    r8 = t159;

    // 0x140189005: imul rcx, r12
    rcx = t160;

    // 0x140189009: add r8, rcx
    r8 = t161;

    // 0x140189016: mov r9, qword ptr [rbp - 0x18]
    r9 = v3646;

    // 0x14018901a: mov ecx, r9d
    rcx = t162;

    // 0x14018901d: and ecx, r8d
    rcx = t163;

    // 0x140189020: mov eax, r9d
    rax = t164;

    // 0x140189023: and eax, 0x3b567
    rax = t165;

    // 0x140189028: add eax, eax
    rax = t166;

    // 0x14018902a: lea edx, [r9 + 0x43b567]
    rdx = t167;

    // 0x140189031: and edx, r8d
    rdx = t168;

    // 0x140189034: neg eax
    rax = t169;

    // 0x140189036: lea esi, [r9 + rax]
    rsi = t170;

    // 0x14018903a: add esi, 0x43b567
    rsi = t171;

    // 0x140189040: and esi, r8d
    rsi = t172;

    // 0x140189043: mov rax, r9
    rax = v4976;

    // 0x140189046: shr rax, 0x17
    rax = t173;

    // 0x14018904a: mov edi, eax
    rdi = t174;

    // 0x14018904c: and edi, r8d
    rdi = t175;

    // 0x14018904f: mov r10, r9
    r10 = v4976;

    // 0x140189052: mov rbx, r9
    rbx = v4976;

    // 0x140189055: shr r10, 0x16
    r10 = t176;

    // 0x140189059: and r10d, 0x17cdff
    r10 = t177;

    // 0x140189065: seta r13b
    r13 = t178;

    // 0x14018906b: adc eax, 0x4be6ff
    rax = t179;

    // 0x140189070: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x140189078: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x140189080: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x14018908b: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140189096: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x1401890a1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2925;

    // 0x1401890a8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3103;

    // 0x1401890af: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3390;

    // 0x1401890ba: mov ecx, eax
    rcx = t179;

    // 0x1401890bc: sub ecx, r10d
    rcx = t180;

    // 0x1401890bf: sub ecx, r13d
    rcx = t181;

    // 0x1401890c2: mov r11d, ecx
    r11 = t181;

    // 0x1401890c5: shl rcx, 0x17
    rcx = t182;

    // 0x1401890c9: or rsi, rcx
    rsi = t183;

    // 0x1401890cc: and r11d, r8d
    r11 = t184;

    // 0x1401890cf: and eax, r8d
    rax = t185;

    // 0x1401890d2: mov rcx, rbx
    rcx = v5071;

    // 0x1401890d5: mov r8, rbx
    r8 = v5071;

    // 0x1401890d8: shr r8, 0x2e
    r8 = t186;

    // 0x1401890dc: shr rcx, 0x2d
    rcx = t187;

    // 0x1401890e0: and ecx, 0x3f585
    rcx = t188;

    // 0x1401890eb: seta dl
    rdx = t189;

    // 0x1401890f1: add r10d, r13d
    r10 = t190;

    // 0x1401890f4: sete r11b
    r11 = t191;

    // 0x1401890f8: and r11d, r13d
    r11 = t192;

    // 0x1401890fb: or r11d, edx
    r11 = t193;

    // 0x1401890fe: add r11d, ecx
    r11 = t194;

    // 0x140189103: adc r8d, 0
    r8 = t195;

    // 0x140189107: sub r8d, r11d
    r8 = t196;

    // 0x140189114: and rcx, rsi
    rcx = t197;

    // 0x140189117: add r8d, 0x1fac2
    r8 = t198;

    // 0x14018911e: shl r8, 0x2e
    r8 = t199;

    // 0x140189122: or rcx, r8
    rcx = t200;

    // 0x14018912f: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x14018914d: imul r13, rcx
    r13 = t201;

    // 0x14018915b: mov r9, qword ptr [rbp - 8]
    r9 = v4791;

    // 0x14018915f: mov rbx, r9
    rbx = v5437;

    // 0x140189162: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4670;

    // 0x140189166: or rbx, rdi
    rbx = t202;

    // 0x140189169: mov rax, qword ptr [rbp - 0x20]
    rax = v2837;

    // 0x14018916d: or rax, r8
    rax = v5430;

    // 0x140189170: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4329;

    // 0x140189174: or rax, rsi
    rax = v5459;

    // 0x140189177: or rax, rbx
    rax = v5443;

    // 0x14018917e: mov r10, qword ptr [rbp - 0x18]
    r10 = v3646;

    // 0x140189182: sub r10, rcx
    r10 = t203;

    // 0x140189185: imul r10, rax
    r10 = t204;

    // 0x140189189: add r10, rcx
    r10 = t205;

    // 0x14018918c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3237;

    // 0x140189193: sub rcx, rax
    rcx = t206;

    // 0x140189196: mov r11, qword ptr [rbp - 0x90]
    r11 = v4211;

    // 0x14018919d: imul rcx, r11
    rcx = v5510;

    // 0x1401891a1: add rax, rcx
    rax = t207;

    // 0x1401891a4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x1401891ab: sub rdx, rax
    rdx = t208;

    // 0x1401891ae: add rdx, r12
    rdx = t209;

    // 0x1401891b1: sub r13, rax
    r13 = t210;

    // 0x1401891b8: mov r12, rsi
    r12 = v5459;

    // 0x1401891bb: sub rdx, r13
    rdx = v5542;

    // 0x1401891be: mov rsi, rdx
    rsi = v5564;

    // 0x1401891cb: add rdx, rsi
    rdx = t211;

    // 0x1401891ce: add rax, r13
    rax = v5524;

    // 0x1401891d1: add r13, rcx
    r13 = v5520;

    // 0x1401891d4: imul rdx, rdi
    rdx = v5576;

    // 0x1401891d8: add rax, rdx
    rax = t212;

    // 0x1401891db: add r13, rdx
    r13 = t213;

    // 0x1401891de: neg r13
    r13 = t214;

    // 0x1401891e1: imul r13, r9
    r13 = t215;

    // 0x1401891e5: add r13, rax
    r13 = t216;

    // 0x1401891f2: mov rax, qword ptr [rbp - 0x58]
    rax = v4955;

    // 0x1401891f6: add rax, rcx
    rax = t217;

    // 0x1401891f9: add rax, 0x3423a
    rax = t218;

    // 0x14018920a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2961;

    // 0x140189211: or rcx, r8
    rcx = v5430;

    // 0x140189214: mov rax, qword ptr [rbp - 0x38]
    rax = v5135;

    // 0x140189218: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5122;

    // 0x14018921c: sub rsi, rax
    rsi = t219;

    // 0x14018921f: or rcx, r9
    rcx = v5437;

    // 0x140189222: imul rcx, rsi
    rcx = t220;

    // 0x140189226: add rcx, rax
    rcx = t221;

    // 0x14018922d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5174;

    // 0x140189231: sub rax, rsi
    rax = t222;

    // 0x140189234: mov rcx, rax
    rcx = v5746;

    // 0x140189237: mov rax, qword ptr [rbp - 0x30]
    rax = v3822;

    // 0x14018923b: mov rdx, r11
    rdx = v5518;

    // 0x14018923e: or rax, r11
    rax = v5756;

    // 0x140189241: mov r11, qword ptr [rbp - 0x78]
    r11 = v3874;

    // 0x140189245: or rax, r11
    rax = t223;

    // 0x140189248: or rax, rbx
    rax = t224;

    // 0x14018924b: or rax, r12
    rax = v5776;

    // 0x14018924e: imul rax, rcx
    rax = t225;

    // 0x140189252: add rax, rsi
    rax = t226;

    // 0x140189260: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3997;

    // 0x140189277: imul rax, qword ptr [rbp - 0x20]
    rax = t227;

    // 0x140189289: add rcx, rax
    rcx = t228;

    // 0x140189293: mov rax, rdx
    rax = v5758;

    // 0x140189296: mov r14, rdx
    r14 = v5758;

    // 0x140189299: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4434;

    // 0x14018929d: imul rax, rcx
    rax = v5881;

    // 0x1401892ab: imul rdx, rax
    rdx = t229;

    // 0x1401892af: add rdx, rcx
    rdx = t230;

    // 0x1401892bc: imul r8, rcx
    r8 = t231;

    // 0x1401892ca: imul rcx, rax
    rcx = t232;

    // 0x1401892ce: add r8, rcx
    r8 = t233;

    // 0x1401892d5: add rdx, r8
    rdx = v5893;

    // 0x1401892d8: sub rcx, r8
    rcx = v5909;

    // 0x1401892db: imul rcx, rbx
    rcx = t234;

    // 0x1401892df: add rcx, rdx
    rcx = t235;

    // 0x1401892e2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5148;

    // 0x1401892e6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5161;

    // 0x1401892ea: sub rdx, rbx
    rdx = t236;

    // 0x1401892ed: mov rdi, r12
    rdi = v5562;

    // 0x1401892f0: or rdi, r14
    rdi = v5879;

    // 0x1401892f3: imul rdi, rdx
    rdi = v5957;

    // 0x1401892f7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3646;

    // 0x1401892fb: mov eax, esi
    rax = t237;

    // 0x1401892fd: and eax, 0xdee91e3
    rax = t238;

    // 0x140189302: add eax, eax
    rax = t239;

    // 0x14018930e: add r8, rsi
    r8 = t240;

    // 0x140189311: mov rdx, r8
    rdx = v6002;

    // 0x140189314: sub r8, rax
    r8 = t241;

    // 0x140189321: mov r9, rsi
    r9 = v5978;

    // 0x140189324: and r9, rax
    r9 = t242;

    // 0x140189327: and rdx, rax
    rdx = t243;

    // 0x14018932a: mov r10, rsi
    r10 = v5978;

    // 0x14018932d: shr r10, 0x23
    r10 = t244;

    // 0x140189331: shr rsi, 0x22
    rsi = t245;

    // 0x140189335: and esi, 0xc0f4813
    rsi = t246;

    // 0x14018933e: adc r10d, 0
    r10 = t247;

    // 0x140189342: and r8, rax
    r8 = t248;

    // 0x140189348: sbb r10d, esi
    r10 = t249;

    // 0x140189352: add r10d, 0x607a409
    r10 = t250;

    // 0x140189359: shl r10, 0x23
    r10 = t251;

    // 0x14018935d: mov rax, rbx
    rax = v5955;

    // 0x140189360: sub r8, rbx
    r8 = t252;

    // 0x140189363: add r8, r10
    r8 = t253;

    // 0x140189366: sub r8, rdi
    r8 = t254;

    // 0x140189369: mov r9, qword ptr [rbp - 0x28]
    r9 = v4670;

    // 0x14018936d: imul r8, r9
    r8 = v6148;

    // 0x140189371: add r8, rdi
    r8 = t255;

    // 0x140189374: add rax, r8
    rax = t256;

    // 0x140189377: neg r8
    r8 = t257;

    // 0x14018937a: mov r10, qword ptr [rbp - 8]
    r10 = v4791;

    // 0x14018937e: imul r8, r10
    r8 = t258;

    // 0x140189382: add r8, rax
    r8 = t259;

    // 0x140189396: add rax, qword ptr [rbp - 0xc0]
    rax = t260;

    // 0x14018939d: imul rax, r11
    rax = t261;

    // 0x1401893a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4398;

    // 0x1401893a8: sub rdx, rax
    rdx = t262;

    // 0x1401893b5: add rcx, rdx
    rcx = t263;

    // 0x1401893bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4922;

    // 0x1401893c0: add rax, rsi
    rax = t264;

    // 0x1401893c3: add rax, rcx
    rax = v6251;

    // 0x1401893d0: sub rcx, rax
    rcx = t265;

    // 0x1401893dd: add rdx, rax
    rdx = t266;

    // 0x1401893e0: imul rcx, r10
    rcx = t267;

    // 0x1401893e4: add rdx, rcx
    rdx = t268;

    // 0x1401893fb: add rax, qword ptr [rbp - 0x88]
    rax = t269;

    // 0x140189409: mov rsi, r11
    rsi = v5767;

    // 0x14018940c: or rsi, qword ptr [rbp - 0x30]
    rsi = t270;

    // 0x140189410: mov rcx, rsi
    rcx = v6341;

    // 0x14018941d: imul rsi, rax
    rsi = t271;

    // 0x14018942b: add rax, rsi
    rax = t272;

    // 0x14018942e: imul rax, r14
    rax = v6358;

    // 0x14018943c: imul rcx, rdx
    rcx = t273;

    // 0x140189440: sub rsi, rax
    rsi = t274;

    // 0x140189443: add rdx, rsi
    rdx = t275;

    // 0x14018944a: sub rsi, rdx
    rsi = v6376;

    // 0x140189457: add rdi, rsi
    rdi = t276;

    // 0x14018945a: imul rdi, r9
    rdi = v6406;

    // 0x14018945e: sub rsi, rdi
    rsi = t277;

    // 0x14018946b: add rsi, r8
    rsi = t278;

    // 0x14018946e: imul rsi, r10
    rsi = t279;

    // 0x140189472: add rcx, qword ptr [rbp - 0xe0]
    rcx = t280;

    // 0x140189479: add rcx, rax
    rcx = t281;

    // 0x14018947c: add rcx, rdx
    rcx = v6448;

    // 0x14018947f: add rcx, rdi
    rcx = t282;

    // 0x140189482: add rcx, rsi
    rcx = t283;

    // 0x14018948f: add rax, rcx
    rax = t284;

    // 0x140189492: add rax, qword ptr [rbp - 0x10]
    rax = t285;

    // 0x140189496: mov r12, r15
    r12 = v4588;

    // 0x1401894a0: pop rbp
    rbp = v2057;

    // 0x1403fc478: mov rsp, r12
    rsp = v6498;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5632;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5725;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5794;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5500;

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
    rax = v5858;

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
    rdi = v5945;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v6532;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v6582;

    // 0x14001ac30: mov rdi, rcx
    rdi = v6526;

    // 0x14001ac3d: imul rdx, rax
    rdx = t286;

    // 0x14001ac41: mov r15, rdx
    r15 = v6799;

    // 0x14001ac44: shr r15, 0x20
    r15 = t287;

    // 0x14001ac48: mov rcx, rdx
    rcx = v6799;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t288;

    // 0x14001ac4f: shr r15, cl
    r15 = t289;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t290;

    // 0x14001ac5f: imul r15, rax
    r15 = t291;

    // 0x14001ac63: xor r15, rbx
    r15 = t292;

    // 0x14001ac70: imul rax, r15
    rax = t293;

    // 0x14001ac7e: xor r8, rax
    r8 = t294;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v6870;

    // 0x14027c200: mov rax, rcx
    rax = v6872;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t295;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t296;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t311;
    *(uint8_t*)0x7fff001fee96 = t312;
    *(uint8_t*)0x7fff001fee95 = t313;
    *(uint8_t*)0x7fff001fee94 = t314;
    *(uint8_t*)0x7fff001fee93 = t315;
    *(uint8_t*)0x7fff001fee92 = t316;
    *(uint8_t*)0x7fff001fee91 = t317;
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
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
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
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041d24e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e9bc53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e9bc61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e9bc76: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1401888d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401888e6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x140188901: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x85dd710869f75667;

    // 0x140188907: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x140188918: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x85dd710869f75668;

    // 0x140188927: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2869;

    // 0x14018895f: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xa;
    *(uint8_t*)0x7fff001fed7e = 0xd2;
    *(uint8_t*)0x7fff001fed7d = 0xf0;
    *(uint8_t*)0x7fff001fed7c = 0x99;
    *(uint8_t*)0x7fff001fed7b = 0x4f;
    *(uint8_t*)0x7fff001fed7a = 0xe;
    *(uint8_t*)0x7fff001fed79 = 0xec;
    *(uint64_t*)0x7fff001fed78 = v2925;

    // 0x140188972: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1330a716f1bd3f59;

    // 0x140188979: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2961;

    // 0x14018898c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1330a716f1bd3f5a;

    // 0x1401889fc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2991;

    // 0x140188a03: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x1;
    *(uint8_t*)0x7fff001fed81 = 0xab;
    *(uint64_t*)0x7fff001fed80 = v3103;

    // 0x140188ac1: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t381;
    *(uint8_t*)0x7fff001fed6e = t382;
    *(uint8_t*)0x7fff001fed6d = t383;
    *(uint8_t*)0x7fff001fed6c = t384;
    *(uint8_t*)0x7fff001fed6b = t385;
    *(uint8_t*)0x7fff001fed6a = t386;
    *(uint8_t*)0x7fff001fed69 = t387;
    *(uint64_t*)0x7fff001fed68 = v3237;

    // 0x140188afb: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xf5;
    *(uint8_t*)0x7fff001fed96 = 0x2d;
    *(uint8_t*)0x7fff001fed95 = 0x8f;
    *(uint8_t*)0x7fff001fed94 = 0x65;
    *(uint8_t*)0x7fff001fed93 = 0xb1;
    *(uint8_t*)0x7fff001fed92 = 0x11;
    *(uint8_t*)0x7fff001fed91 = 0x3;
    *(uint64_t*)0x7fff001fed90 = v3390;

    // 0x140188b46: cmp r10, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x140188b4c: and eax, esi
    *(bytes<0>*)<sym> = t389;

    // 0x140188b5e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdf7a64b8d9a469be;

    // 0x140188c29: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t390;
    *(uint8_t*)0x7fff001fee1e = t391;
    *(uint8_t*)0x7fff001fee1d = t392;
    *(uint8_t*)0x7fff001fee1c = t393;
    *(uint8_t*)0x7fff001fee1b = t394;
    *(uint8_t*)0x7fff001fee1a = t395;
    *(uint8_t*)0x7fff001fee19 = t396;
    *(uint64_t*)0x7fff001fee18 = v3646;

    // 0x140188c62: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x140188c69: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3822;

    // 0x140188c90: and ecx, edx
    *(bytes<0>*)<sym> = t397;

    // 0x140188c95: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t398;
    *(uint8_t*)0x7fff001fedbe = t399;
    *(uint8_t*)0x7fff001fedbd = t400;
    *(uint8_t*)0x7fff001fedbc = t401;
    *(uint8_t*)0x7fff001fedbb = t402;
    *(uint8_t*)0x7fff001fedba = t403;
    *(uint8_t*)0x7fff001fedb9 = t404;
    *(uint64_t*)0x7fff001fedb8 = v3874;

    // 0x140188cc8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v3945;

    // 0x140188db2: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4211;

    // 0x140188dd3: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3997;

    // 0x140188e06: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1644ec5d82e974f4;

    // 0x140188e19: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4329;

    // 0x140188e4c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x25;
    *(uint8_t*)0x7fff001fed8e = 0xbe;
    *(uint8_t*)0x7fff001fed8d = 0xf;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0xd9;
    *(uint8_t*)0x7fff001fed89 = 0xe;
    *(uint64_t*)0x7fff001fed88 = v4398;

    // 0x140188f42: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4670;

    // 0x140188f5e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t412;
    *(uint8_t*)0x7fff001fedc6 = t413;
    *(uint8_t*)0x7fff001fedc5 = t414;
    *(uint8_t*)0x7fff001fedc4 = t415;
    *(uint8_t*)0x7fff001fedc3 = t416;
    *(uint8_t*)0x7fff001fedc2 = t417;
    *(uint8_t*)0x7fff001fedc1 = t418;
    *(uint64_t*)0x7fff001fedc0 = v4434;

    // 0x140188f91: cmp r13, rax
    *(bytes<0>*)<sym> = t419;

    // 0x140188f9c: movzx eax, r10b
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x140188fa0: and ecx, eax
    *(bytes<0>*)<sym> = t422;

    // 0x140188fa5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t423;
    *(uint8_t*)0x7fff001fee2e = t424;
    *(uint8_t*)0x7fff001fee2d = t425;
    *(uint8_t*)0x7fff001fee2c = t426;
    *(uint8_t*)0x7fff001fee2b = t427;
    *(uint8_t*)0x7fff001fee2a = t428;
    *(uint8_t*)0x7fff001fee29 = t429;
    *(uint64_t*)0x7fff001fee28 = v4791;

    // 0x140188fd5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t430;
    *(uint8_t*)0x7fff001fedae = t431;
    *(uint8_t*)0x7fff001fedad = t432;
    *(uint8_t*)0x7fff001fedac = t433;
    *(uint8_t*)0x7fff001fedab = t434;
    *(uint8_t*)0x7fff001fedaa = t435;
    *(uint8_t*)0x7fff001feda9 = t436;
    *(uint64_t*)0x7fff001feda8 = v4860;

    // 0x140188ffb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x8;
    *(uint8_t*)0x7fff001fedb6 = 0xe3;
    *(uint8_t*)0x7fff001fedb5 = 0x5a;
    *(uint8_t*)0x7fff001fedb4 = 0xe8;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0xa3;
    *(uint8_t*)0x7fff001fedb1 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v4922;

    // 0x14018900c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t437;
    *(uint8_t*)0x7fff001fedde = t438;
    *(uint8_t*)0x7fff001feddd = t439;
    *(uint8_t*)0x7fff001feddc = t440;
    *(uint8_t*)0x7fff001feddb = t441;
    *(uint8_t*)0x7fff001fedda = t442;
    *(uint8_t*)0x7fff001fedd9 = t443;
    *(uint64_t*)0x7fff001fedd8 = v4955;

    // 0x14018901a: mov ecx, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x14018901d: and ecx, r8d
    *(bytes<0>*)<sym> = t445;

    // 0x140189020: mov eax, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x140189023: and eax, 0x3b567
    *(bytes<0>*)<sym> = t446;

    // 0x140189028: add eax, eax
    *(bytes<0>*)<sym> = t447;

    // 0x14018902a: lea edx, [r9 + 0x43b567]
    *(bytes<0>*)<sym> = t448;

    // 0x140189031: and edx, r8d
    *(bytes<0>*)<sym> = t449;

    // 0x140189034: neg eax
    *(bytes<0>*)<sym> = t450;

    // 0x140189036: lea esi, [r9 + rax]
    *(bytes<0>*)<sym> = t451;

    // 0x14018903a: add esi, 0x43b567
    *(bytes<0>*)<sym> = t452;

    // 0x140189040: and esi, r8d
    *(bytes<0>*)<sym> = t453;

    // 0x14018904a: mov edi, eax
    *(bytes<0>*)<sym> = t454;

    // 0x14018904c: and edi, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x140189059: and r10d, 0x17cdff
    *(bytes<0>*)<sym> = t456;

    // 0x140189063: cmp esi, edx
    *(bytes<0>*)<sym> = t457;

    // 0x140189069: cmp edx, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x14018906b: adc eax, 0x4be6ff
    *(bytes<0>*)<sym> = t459;

    // 0x140189074: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t460;
    *(uint8_t*)0x7fff001fedf6 = t461;
    *(uint8_t*)0x7fff001fedf5 = t462;
    *(uint8_t*)0x7fff001fedf4 = t463;
    *(uint8_t*)0x7fff001fedf3 = t464;
    *(uint8_t*)0x7fff001fedf2 = t465;
    *(uint8_t*)0x7fff001fedf1 = t466;
    *(uint64_t*)0x7fff001fedf0 = v5122;

    // 0x14018907c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t467;
    *(uint8_t*)0x7fff001fedfe = t468;
    *(uint8_t*)0x7fff001fedfd = t469;
    *(uint8_t*)0x7fff001fedfc = t470;
    *(uint8_t*)0x7fff001fedfb = t471;
    *(uint8_t*)0x7fff001fedfa = t472;
    *(uint8_t*)0x7fff001fedf9 = t473;
    *(uint64_t*)0x7fff001fedf8 = v5135;

    // 0x140189087: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t474;
    *(uint8_t*)0x7fff001fedd6 = t475;
    *(uint8_t*)0x7fff001fedd5 = t476;
    *(uint8_t*)0x7fff001fedd4 = t477;
    *(uint8_t*)0x7fff001fedd3 = t478;
    *(uint8_t*)0x7fff001fedd2 = t479;
    *(uint8_t*)0x7fff001fedd1 = t480;
    *(uint64_t*)0x7fff001fedd0 = v5148;

    // 0x140189092: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t481;
    *(uint8_t*)0x7fff001fede6 = t482;
    *(uint8_t*)0x7fff001fede5 = t483;
    *(uint8_t*)0x7fff001fede4 = t484;
    *(uint8_t*)0x7fff001fede3 = t485;
    *(uint8_t*)0x7fff001fede2 = t486;
    *(uint8_t*)0x7fff001fede1 = t487;
    *(uint64_t*)0x7fff001fede0 = v5161;

    // 0x14018909d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xb;
    *(uint8_t*)0x7fff001fedee = 0x4c;
    *(uint8_t*)0x7fff001feded = 0x99;
    *(uint8_t*)0x7fff001fedec = 0x25;
    *(uint8_t*)0x7fff001fedeb = 0x98;
    *(uint8_t*)0x7fff001fedea = 0x68;
    *(uint8_t*)0x7fff001fede9 = 0xb4;
    *(uint64_t*)0x7fff001fede8 = v5174;

    // 0x1401890b6: mov qword ptr [r9 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5189;

    // 0x1401890bc: sub ecx, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x1401890bf: sub ecx, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x1401890cc: and r11d, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1401890cf: and eax, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x1401890e0: and ecx, 0x3f585
    *(bytes<0>*)<sym> = t492;

    // 0x1401890e8: cmp r11d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1401890f1: add r10d, r13d
    *(bytes<0>*)<sym> = t494;

    // 0x1401890f8: and r11d, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x1401890fb: or r11d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1401890fe: add r11d, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x140189101: cmp eax, edi
    *(bytes<0>*)<sym> = t498;

    // 0x140189103: adc r8d, 0
    *(bytes<0>*)<sym> = t499;

    // 0x140189107: sub r8d, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x140189117: add r8d, 0x1fac2
    *(bytes<0>*)<sym> = t501;

    // 0x14018917a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t502;
    *(uint8_t*)0x7fff001fee16 = t503;
    *(uint8_t*)0x7fff001fee15 = t504;
    *(uint8_t*)0x7fff001fee14 = t505;
    *(uint8_t*)0x7fff001fee13 = t506;
    *(uint8_t*)0x7fff001fee12 = t507;
    *(uint8_t*)0x7fff001fee11 = t508;
    *(uint64_t*)0x7fff001fee10 = v5468;

    // 0x1401891ff: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v5652;

    // 0x140189203: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v5652;

    // 0x140189206: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v5632;

    // 0x140189229: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t523;
    *(uint8_t*)0x7fff001fee76 = t524;
    *(uint8_t*)0x7fff001fee75 = t525;
    *(uint8_t*)0x7fff001fee74 = t526;
    *(uint8_t*)0x7fff001fee73 = t527;
    *(uint8_t*)0x7fff001fee72 = t528;
    *(uint8_t*)0x7fff001fee71 = t529;
    *(uint64_t*)0x7fff001fee70 = v5725;

    // 0x140189255: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t530;
    *(uint8_t*)0x7fff001fee96 = t531;
    *(uint8_t*)0x7fff001fee95 = t532;
    *(uint8_t*)0x7fff001fee94 = t533;
    *(uint8_t*)0x7fff001fee93 = t534;
    *(uint8_t*)0x7fff001fee92 = t535;
    *(uint8_t*)0x7fff001fee91 = t536;
    *(uint64_t*)0x7fff001fee90 = v5794;

    // 0x140189259: mov qword ptr [r15 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t537;
    *(uint8_t*)0x7fff001feece = t538;
    *(uint8_t*)0x7fff001feecd = t539;
    *(uint8_t*)0x7fff001feecc = t540;
    *(uint8_t*)0x7fff001feecb = t541;
    *(uint8_t*)0x7fff001feeca = t542;
    *(uint8_t*)0x7fff001feec9 = t543;
    *(uint64_t*)0x7fff001feec8 = v5500;

    // 0x14018928c: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t544;
    *(uint8_t*)0x7fff001fef36 = t545;
    *(uint8_t*)0x7fff001fef35 = t546;
    *(uint8_t*)0x7fff001fef34 = t547;
    *(uint8_t*)0x7fff001fef33 = t548;
    *(uint8_t*)0x7fff001fef32 = t549;
    *(uint8_t*)0x7fff001fef31 = t550;
    *(uint64_t*)0x7fff001fef30 = v5858;

    // 0x1401892fb: mov eax, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1401892fd: and eax, 0xdee91e3
    *(bytes<0>*)<sym> = t552;

    // 0x140189302: add eax, eax
    *(bytes<0>*)<sym> = t553;

    // 0x140189335: and esi, 0xc0f4813
    *(bytes<0>*)<sym> = t554;

    // 0x14018933b: cmp rdx, r9
    *(bytes<0>*)<sym> = t555;

    // 0x14018933e: adc r10d, 0
    *(bytes<0>*)<sym> = t556;

    // 0x140189345: cmp rdx, r8
    *(bytes<0>*)<sym> = t557;

    // 0x140189348: sbb r10d, esi
    *(bytes<0>*)<sym> = t558;

    // 0x14018934b: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t559;
    *(uint8_t*)0x7fff001fef9e = t560;
    *(uint8_t*)0x7fff001fef9d = t561;
    *(uint8_t*)0x7fff001fef9c = t562;
    *(uint8_t*)0x7fff001fef9b = t563;
    *(uint8_t*)0x7fff001fef9a = t564;
    *(uint8_t*)0x7fff001fef99 = t565;
    *(uint64_t*)0x7fff001fef98 = v5945;

    // 0x140189352: add r10d, 0x607a409
    *(bytes<0>*)<sym> = t566;

    // 0x140189385: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t567;
    *(uint8_t*)0x7fff001fefb6 = t568;
    *(uint8_t*)0x7fff001fefb5 = t569;
    *(uint8_t*)0x7fff001fefb4 = t570;
    *(uint8_t*)0x7fff001fefb3 = t571;
    *(uint8_t*)0x7fff001fefb2 = t572;
    *(uint8_t*)0x7fff001fefb1 = t573;
    *(uint64_t*)0x7fff001fefb0 = v6192;

    // 0x1401893e7: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint8_t*)0x7fff001fefdb = t578;
    *(uint8_t*)0x7fff001fefda = t579;
    *(uint8_t*)0x7fff001fefd9 = t580;
    *(uint64_t*)0x7fff001fefd8 = v6291;

    // 0x140189402: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v6320;

    // 0x1403fc47b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1403fc480;

    // 0x1403fc488: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1403fc48c;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t588;
    *(uint8_t*)0x7fff001feff6 = t589;
    *(uint8_t*)0x7fff001feff5 = t590;
    *(uint8_t*)0x7fff001feff4 = t591;
    *(uint8_t*)0x7fff001feff3 = t592;
    *(uint8_t*)0x7fff001feff2 = t593;
    *(uint8_t*)0x7fff001feff1 = t594;
    *(uint64_t*)0x7fff001feff0 = v6562;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t595;
    *(uint8_t*)0x7fff001fefee = t596;
    *(uint8_t*)0x7fff001fefed = t597;
    *(uint8_t*)0x7fff001fefec = t598;
    *(uint8_t*)0x7fff001fefeb = t599;
    *(uint8_t*)0x7fff001fefea = t600;
    *(uint8_t*)0x7fff001fefe9 = t601;
    *(uint64_t*)0x7fff001fefe8 = v6538;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t602;
    *(uint8_t*)0x7fff001fefe6 = t603;
    *(uint8_t*)0x7fff001fefe5 = t604;
    *(uint8_t*)0x7fff001fefe4 = t605;
    *(uint8_t*)0x7fff001fefe3 = t606;
    *(uint8_t*)0x7fff001fefe2 = t607;
    *(uint8_t*)0x7fff001fefe1 = t608;
    *(uint64_t*)0x7fff001fefe0 = v6560;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6536;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t609;
    *(uint8_t*)0x7fff001fefd6 = t610;
    *(uint8_t*)0x7fff001fefd5 = t611;
    *(uint8_t*)0x7fff001fefd4 = t612;
    *(uint8_t*)0x7fff001fefd3 = t613;
    *(uint8_t*)0x7fff001fefd2 = t614;
    *(uint8_t*)0x7fff001fefd1 = t615;
    *(uint64_t*)0x7fff001fefd0 = v6546;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t616;
    *(uint8_t*)0x7fff001fefce = t617;
    *(uint8_t*)0x7fff001fefcd = t618;
    *(uint8_t*)0x7fff001fefcc = t619;
    *(uint8_t*)0x7fff001fefcb = t620;
    *(uint8_t*)0x7fff001fefca = t621;
    *(uint8_t*)0x7fff001fefc9 = t622;
    *(uint64_t*)0x7fff001fefc8 = v6578;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t623;
    *(uint8_t*)0x7fff001fefc6 = t624;
    *(uint8_t*)0x7fff001fefc5 = t625;
    *(uint8_t*)0x7fff001fefc4 = t626;
    *(uint8_t*)0x7fff001fefc3 = t627;
    *(uint8_t*)0x7fff001fefc2 = t628;
    *(uint8_t*)0x7fff001fefc1 = t629;
    *(uint64_t*)0x7fff001fefc0 = v6576;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t630;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t631;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t632;
    *(uint8_t*)0x7fff001fee96 = t633;
    *(uint8_t*)0x7fff001fee95 = t634;
    *(uint8_t*)0x7fff001fee94 = t635;
    *(uint8_t*)0x7fff001fee93 = t636;
    *(uint8_t*)0x7fff001fee92 = t637;
    *(uint8_t*)0x7fff001fee91 = t638;
    *(uint64_t*)0x7fff001fee90 = v6795;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v6897;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t639;
    *(uint8_t*)0x7fff001fee7e = t640;
    *(uint8_t*)0x7fff001fee7d = t641;
    *(uint8_t*)0x7fff001fee7c = t642;
    *(uint8_t*)0x7fff001fee7b = t643;
    *(uint8_t*)0x7fff001fee7a = t644;
    *(uint8_t*)0x7fff001fee79 = t645;
    *(uint64_t*)0x7fff001fee78 = v6856;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6899;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v6872;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v6893;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t646;
    *(uint8_t*)0x7fff001fee26 = t647;
    *(uint8_t*)0x7fff001fee25 = t648;
    *(uint8_t*)0x7fff001fee24 = t649;
    *(uint8_t*)0x7fff001fee23 = t650;
    *(uint8_t*)0x7fff001fee22 = t651;
    *(uint8_t*)0x7fff001fee21 = t652;
    *(uint64_t*)0x7fff001fee20 = v6793;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
