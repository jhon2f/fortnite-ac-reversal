# Devirtualized pseudocode — chain driver_1403a91c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a91c3` |
| seed | `0x774a0a2532067e63` |
| insns_emulated | `2494` |
| expected_insns | `2363` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2284 |
| raw mem_writes | 2000 |
| stmts after lifting | 4284 |
| constant-only writes before fold | 2218 |
| constant-only writes after fold  | 2218 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1582 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2892 * v2792)
    t2 = zext<?>(v2898)
    t3 = (v2903 ^ v2901)
    t4 = (v2905 * v2901)
    t5 = (v2916 >> 0x3c)
    t6 = (v2940 >> 0x1c)
    t7 = zext<?>(v2951)
    t8 = (v2944 >> (zext<64>(extract<7:0>(v2918)) & 0x3f))
    t9 = (v2954 ^ v2912)
   t10 = (v2990 * v2901)
   t11 = (v3003 ^ v3001)
   t12 = (v3005 * v3001)
   t13 = (v3016 >> 0x3c)
   t14 = (v3025 >> 0x1c)
   t15 = zext<?>(v3036)
   t16 = (v3029 >> (zext<64>(extract<7:0>(v3018)) & 0x3f))
   t17 = (v3039 ^ v3012)
   t18 = (v3046 * v3001)
   t19 = (v2997 ^ v3053)
   t20 = (v3064 ^ v3057)
   t21 = (v3075 ^ v3073)
   t22 = (v3077 * v3073)
   t23 = (v3088 >> 0x3c)
   t24 = (v3097 >> 0x1c)
   t25 = zext<?>(v3108)
   t26 = (v3101 >> (zext<64>(extract<7:0>(v3090)) & 0x3f))
   t27 = (v3111 ^ v3084)
   t28 = (v3118 * v3073)
   t29 = (v3125 ^ v3053)
   t30 = (v3147 ^ v3129)
   t31 = (v3149 | v3066)
   t32 = concat(0x0, ((v3189 == 1) ? 0x1 : 0x0))
   t33 = (v3195 ^ v3193)
   t34 = (v3197 * v3193)
   t35 = (v3208 >> 0x3c)
   t36 = (v3217 >> 0x1c)
   t37 = zext<?>(v3228)
   t38 = (v3221 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t39 = (v3231 ^ v3204)
   t40 = (v3238 * v3193)
   t41 = (v3245 ^ v3053)
   t42 = concat(0x0, ((v3264 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3270)
   t44 = (v3291 ^ v3289)
   t45 = (v3293 * v3289)
   t46 = (v3304 >> 0x3c)
   t47 = (v3313 >> 0x1c)
   t48 = zext<?>(v3324)
   t49 = (v3317 >> (zext<64>(extract<7:0>(v3306)) & 0x3f))
   t50 = (v3327 ^ v3300)
   t51 = (v3343 ^ v3341)
   t52 = (v3345 * v3341)
   t53 = (v3356 >> 0x3c)
   t54 = (v3365 >> 0x1c)
   t55 = zext<?>(v3376)
   t56 = (v3369 >> (zext<64>(extract<7:0>(v3358)) & 0x3f))
   t57 = (v3334 * v3289)
   t58 = (v3379 ^ v3352)
   t59 = (v3390 * v3341)
   t60 = (v3386 ^ v3397)
   t61 = (v3410 ^ v3408)
   t62 = (v3412 * v3408)
   t63 = (v3423 >> 0x3c)
   t64 = (v3432 >> 0x1c)
   t65 = zext<?>(v3443)
   t66 = (v3436 >> (zext<64>(extract<7:0>(v3425)) & 0x3f))
   t67 = (v3453 ^ v3401)
   t68 = (v3446 ^ v3419)
   t69 = (v3462 * v3408)
   t70 = (v3469 ^ v3397)
   t71 = (v3491 ^ v3473)
   t72 = (v3493 | v3455)
   t73 = concat(0x0, ((v3512 == 1) ? 0x1 : 0x0))
   t74 = (v3518 ^ v3516)
   t75 = (v3520 * v3516)
   t76 = (v3531 >> 0x3c)
   t77 = (v3540 >> 0x1c)
   t78 = zext<?>(v3551)
   t79 = (v3544 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t80 = (v3554 ^ v3527)
   t81 = (v3561 * v3516)
   t82 = (v3568 ^ v3397)
   t83 = concat(0x0, ((v3594 == 1) ? 0x1 : 0x0))
   t84 = (v3602 ^ v3600)
   t85 = (v3604 * v3600)
   t86 = (v3615 >> 0x3c)
   t87 = (v3624 >> 0x1c)
   t88 = zext<?>(v3635)
   t89 = (v3628 >> (zext<64>(extract<7:0>(v3617)) & 0x3f))
   t90 = zext<?>(v3645)
   t91 = (v3638 ^ v3611)
   t92 = (v3666 * v3600)
   t93 = (v3679 ^ v3677)
   t94 = (v3681 * v3677)
   t95 = (v3692 >> 0x3c)
   t96 = (v3701 >> 0x1c)
   t97 = zext<?>(v3712)
   t98 = (v3705 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t99 = (v3715 ^ v3688)
  t100 = (v3722 * v3677)
  t101 = (v3729 ^ v3673)
  t102 = (v3740 ^ v3733)
  t103 = (v3751 ^ v3749)
  t104 = (v3753 * v3749)
  t105 = (v3764 >> 0x3c)
  t106 = (v3773 >> 0x1c)
  t107 = zext<?>(v3784)
  t108 = (v3777 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
  t109 = (v3787 ^ v3760)
  t110 = (v3794 * v3749)
  t111 = (v3801 ^ v3673)
  t112 = (v3823 ^ v3805)
  t113 = zext<?>(v3834)
  t114 = (v3825 | v3742)
  t115 = concat(0x0, ((v3854 == 1) ? 0x1 : 0x0))
  t116 = (v3860 ^ v3858)
  t117 = (v3862 * v3858)
  t118 = (v3873 >> 0x3c)
  t119 = (v3882 >> 0x1c)
  t120 = zext<?>(v3893)
  t121 = (v3886 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
  t122 = (v3896 ^ v3869)
  t123 = (v3903 * v3858)
  t124 = (v3910 ^ v3673)
  t125 = concat(0x0, ((v3929 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v3935)
  t127 = zext<?>(v3956)
  t128 = zext<?>(v3961)
  t129 = zext<?>(v3971)
  t130 = zext<?>(v3974)
  t131 = zext<?>(v3982)
  t132 = (v3983 * v2971)
  t133 = zext<?>(v4005)
  t134 = zext<?>(v4008)
  t135 = concat(extract<63:16>(v4024), (extract<15:0>(v4008) + zext<?>(v4018)))
  t136 = concat(extract<63:16>(v4009), ((extract<15:0>(v4008) + 0x7fee) + zext<?>(v4036)))
  t137 = zext<?>(v4050)
  t138 = zext<?>(v4058)
  t139 = zext<?>(v4066)
  t140 = concat(extract<63:8>(v4074), (extract<7:0>(v4066) ^ extract<7:0>(v4058)))
  t141 = concat(extract<63:8>(v4074), ((extract<7:0>(v4066) ^ extract<7:0>(v4058)) & extract<7:0>(v4066)))
  t142 = concat(extract<63:8>(v4074), (((extract<7:0>(v4066) ^ extract<7:0>(v4058)) & extract<7:0>(v4066)) ^ extract<7:0>(v4058)))
  t143 = (v4099 ^ v4097)
  t144 = (v4101 * v4097)
  t145 = (v4112 >> 0x3c)
  t146 = (v4121 >> 0x1c)
  t147 = zext<?>(v4132)
  t148 = (v4125 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
  t149 = (v4135 ^ v4108)
  t150 = (v4151 ^ v4149)
  t151 = (v4153 * v4149)
  t152 = (v4164 >> 0x3c)
  t153 = (v4173 >> 0x1c)
  t154 = zext<?>(v4184)
  t155 = (v4177 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
  t156 = (v4142 * v4097)
  t157 = (v4187 ^ v4160)
  t158 = (v4198 * v4149)
  t159 = (v4205 ^ v4194)
  t160 = (v4218 ^ v4216)
  t161 = (v4220 * v4216)
  t162 = (v4231 >> 0x3c)
  t163 = (v4240 >> 0x1c)
  t164 = zext<?>(v4251)
  t165 = (v4244 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
  t166 = (v4261 ^ v4209)
  t167 = (v4254 ^ v4227)
  t168 = (v4270 * v4216)
  t169 = (v4277 ^ v4194)
  t170 = (v4288 ^ v4281)
  t171 = (v4290 | v4263)
  t172 = concat(0x0, ((v4309 == 1) ? 0x1 : 0x0))
  t173 = (v4315 ^ v4313)
  t174 = (v4317 * v4313)
  t175 = (v4328 >> 0x3c)
  t176 = (v4337 >> 0x1c)
  t177 = zext<?>(v4348)
  t178 = (v4341 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
  t179 = (v4351 ^ v4324)
  t180 = (v4358 * v4313)
  t181 = (v4365 ^ v4194)
  t182 = concat(0x0, ((v4384 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v4390)
  t184 = (v4402 ^ v4400)
  t185 = (v4404 * v4400)
  t186 = (v4415 >> 0x3c)
  t187 = (v4424 >> 0x1c)
  t188 = zext<?>(v4435)
  t189 = (v4428 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
  t190 = zext<?>(v4446)
  t191 = (v4398 | v4447)
  t192 = (v4469 ^ v4467)
  t193 = (v4471 * v4467)
  t194 = (v4482 >> 0x3c)
  t195 = (v4491 >> 0x1c)
  t196 = zext<?>(v4502)
  t197 = (v4495 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
  t198 = (v4438 ^ v4411)
  t199 = (v4512 * v4400)
  t200 = (v4505 ^ v4478)
  t201 = (v4523 * v4467)
  t202 = (v4519 ^ v4530)
  t203 = concat(0x0, ((v4556 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v4560)
  t205 = (v4572 ^ v4570)
  t206 = (v4574 * v4570)
  t207 = (v4585 >> 0x3c)
  t208 = (v4594 >> 0x1c)
  t209 = zext<?>(v4607)
  t210 = (v4600 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
  t211 = (v4610 ^ v4581)
  t212 = (v4617 * v4570)
  t213 = (v4624 ^ v4530)
  t214 = concat(0x0, ((v4661 == 1) ? 0x1 : 0x0))
  t215 = (v4680 ^ v4678)
  t216 = (v4682 * v4678)
  t217 = (v4693 >> 0x3c)
  t218 = (v4702 >> 0x1c)
  t219 = zext<?>(v4713)
  t220 = (v4706 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
  t221 = (v4716 ^ v4689)
  t222 = (v4723 * v4678)
  t223 = zext<?>(v4734)
  t224 = concat(extract<63:8>(v4735), (((v4661 == 1) ? 0x1 : 0x0) & ((v4556 == 1) ? 0x1 : 0x0)))
  t225 = (v4730 ^ v4530)
  t226 = concat(0x0, ((v4766 == 1) ? 0x1 : 0x0))
  t227 = (v4779 ^ v4777)
  t228 = (v4781 * v4777)
  t229 = (v4792 >> 0x3c)
  t230 = (v4801 >> 0x1c)
  t231 = zext<?>(v4812)
  t232 = (v4805 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
  t233 = (v4815 ^ v4788)
  t234 = (v4822 * v4777)
  t235 = (v4835 ^ v4833)
  t236 = (v4839 * v4833)
  t237 = (v4850 >> 0x3c)
  t238 = (v4859 >> 0x1c)
  t239 = zext<?>(v4870)
  t240 = (v4863 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
  t241 = (v4873 ^ v4846)
  t242 = (v4880 * v4833)
  t243 = zext<?>(v4892)
  t244 = zext<?>(v4895)
  t245 = (v4829 ^ v4887)
  t246 = concat(0x0, ((v4925 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v4929)
  t248 = (v4941 ^ v4939)
  t249 = (v4943 * v4939)
  t250 = (v4954 >> 0x3c)
  t251 = (v4963 >> 0x1c)
  t252 = zext<?>(v4974)
  t253 = (v4967 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
  t254 = (v4977 ^ v4950)
  t255 = (v4984 * v4939)
  t256 = (v4991 ^ v4887)
  t257 = concat(0x0, ((v5028 == 1) ? 0x1 : 0x0))
  t258 = (v5045 ^ v5043)
  t259 = (v5047 * v5043)
  t260 = (v5058 >> 0x3c)
  t261 = (v5067 >> 0x1c)
  t262 = zext<?>(v5078)
  t263 = (v5071 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
  t264 = (v5081 ^ v5054)
  t265 = (v5088 * v5043)
  t266 = zext<?>(v5099)
  t267 = concat(extract<63:8>(v5100), (((v5028 == 1) ? 0x1 : 0x0) & ((v4925 == 1) ? 0x1 : 0x0)))
  t268 = (v5095 ^ v4887)
  t269 = concat(0x0, ((v5124 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v5138)
  t271 = zext<?>(v5141)
  t272 = zext<?>(v5151)
  t273 = (v5152 * v2971)
  t274 = (v5159 - v3990)
  t275 = (v5163 * v4449)
  t276 = (v5171 + v3990)
  t277 = zext<?>(v5183)
  t278 = zext<?>(v5192)
  t279 = zext<?>(v5200)
  t280 = concat(extract<63:8>(v5208), (extract<7:0>(v4066) ^ extract<7:0>(v5200)))
  t281 = concat(extract<63:8>(v5208), ((extract<7:0>(v4066) ^ extract<7:0>(v5200)) & extract<7:0>(v4066)))
  t282 = concat(extract<63:8>(v5208), (((extract<7:0>(v4066) ^ extract<7:0>(v5200)) & extract<7:0>(v4066)) ^ extract<7:0>(v5200)))
  t283 = (v5233 ^ v5231)
  t284 = (v5235 * v5231)
  t285 = (v5246 >> 0x3c)
  t286 = (v5255 >> 0x1c)
  t287 = zext<?>(v5266)
  t288 = (v5259 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
  t289 = (v5269 ^ v5242)
  t290 = (v5276 * v5231)
  t291 = (v5289 ^ v5287)
  t292 = (v5291 * v5287)
  t293 = (v5302 >> 0x3c)
  t294 = (v5311 >> 0x1c)
  t295 = zext<?>(v5322)
  t296 = (v5315 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
  t297 = (v5325 ^ v5298)
  t298 = (v5332 * v5287)
  t299 = (v5339 ^ v5283)
  t300 = (v5350 ^ v5343)
  t301 = (v5361 ^ v5359)
  t302 = (v5374 * v5359)
  t303 = (v5385 >> 0x3c)
  t304 = (v5394 >> 0x1c)
  t305 = zext<?>(v5409)
  t306 = (v5402 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t307 = (v5412 ^ v5381)
  t308 = (v5419 * v5359)
  t309 = (v5426 ^ v5283)
  t310 = (v5437 ^ v5430)
  t311 = (v5446 + v5175)
  t312 = (v5439 | v5352)
  t313 = concat(0x0, ((v5468 == 1) ? 0x1 : 0x0))
  t314 = (v4837 ^ v5472)
  t315 = (v5474 * v5472)
  t316 = (v5485 >> 0x3c)
  t317 = (v5494 >> 0x1c)
  t318 = zext<?>(v5505)
  t319 = (v5498 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
  t320 = (v5508 ^ v5481)
  t321 = (v5515 * v5472)
  t322 = (v5522 ^ v5283)
  t323 = concat(0x0, ((v5541 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v5547)
  t325 = zext<?>(v5556)
  t326 = (v5548 | v5557)
  t327 = -(v5175)
  t328 = (v5577 * v5559)
  t329 = (v5585 + v5448)
  t330 = (v5627 * v3936)
  t331 = (v5635 + v5601)
  t332 = (v5649 - v5639)
  t333 = (v5664 + v5656)
  t334 = (v5702 * v5142)
  t335 = (v5676 - v5639)
  t336 = (v5714 + v5710)
  t337 = (v5666 * v3646)
  t338 = (v5722 - v5730)
  t339 = (v5742 + v5734)
  t340 = (v5639 + v5754)
  t341 = (v5767 + v5730)
  t342 = (v5783 + v5775)
  t343 = (v5744 * v4449)
  t344 = (v5785 + v5793)
  t345 = (v6435 ^ v6431)
  t346 = (v6437 * v6431)
  t347 = (v6448 >> 0x3c)
  t348 = (v6457 >> 0x1c)
  t349 = zext<?>(v6470)
  t350 = (v6463 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
  t351 = (v6473 ^ v6444)
  t352 = (v6480 * v6431)
  t353 = (v6487 ^ v3053)
  t354 = (v6498 + v6491)
  t355 = (v6510 ^ v6508)
  t356 = (v6512 * v6508)
  t357 = (v6523 >> 0x3c)
  t358 = (v6532 >> 0x1c)
  t359 = zext<?>(v6543)
  t360 = (v6536 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
  t361 = (v6546 ^ v6519)
  t362 = (v6553 * v6508)
  t363 = (v6560 ^ v3673)
  t364 = (v6571 + v6564)
  t365 = (v6583 ^ v6581)
  t366 = (v6585 * v6581)
  t367 = (v6596 >> 0x3c)
  t368 = (v6605 >> 0x1c)
  t369 = zext<?>(v6616)
  t370 = (v6609 >> (zext<64>(extract<7:0>(v6598)) & 0x3f))
  t371 = (v6619 ^ v6592)
  t372 = (v6626 * v6581)
  t373 = (v6633 ^ v3397)
  t374 = (v6644 + v6637)
  t375 = (v6656 ^ v6654)
  t376 = (v6658 * v6654)
  t377 = (v6669 >> 0x3c)
  t378 = (v6678 >> 0x1c)
  t379 = zext<?>(v6689)
  t380 = (v6682 >> (zext<64>(extract<7:0>(v6671)) & 0x3f))
  t381 = zext<?>(v6701)
  t382 = zext<?>(v6709)
  t383 = (v6692 ^ v6665)
  t384 = (v6719 * v6654)
  t385 = (v6726 ^ v4530)
  t386 = (v6500 + v6778)
  t387 = (v6573 + v6829)
  t388 = (v6646 + v6880)
  t389 = (v6730 + v6920)
  t390 = (v6962 + v6952)
  t391 = zext<?>(v6974)
  t392 = zext<?>(v6982)
  t393 = (v6994 ^ v6992)
  t394 = (v6996 * v6992)
  t395 = (v7007 >> 0x3c)
  t396 = (v7016 >> 0x1c)
  t397 = zext<?>(v7029)
  t398 = (v7022 >> (zext<64>(extract<7:0>(v7009)) & 0x3f))
  t399 = (v7032 ^ v7018)
  t400 = (v7039 * v6992)
  t401 = (v7046 ^ v4887)
  t402 = (v7050 + v6920)
  t403 = (v7125 + v7117)
  t404 = -(v7864)
  t405 = (v7854 + v7878)
  t406 = (v7900 + v7878)
  t407 = (v7923 + v7915)
  t408 = (v7864 * v7933)
  t409 = (v7878 + v7971)
  t410 = (v8058 * v6313)
  t411 = (v8050 + v8060)
  t412 = (v7878 + v8064)
  t413 = (v8220 - v8222)
  t414 = -(v8236)
  t415 = (v8264 - v8236)
  t416 = (v8287 + v8279)
  t417 = (v8333 - v8236)
  t418 = (v8374 + v8366)
  t419 = (v8386 - v8236)
  t420 = (v8451 + v8443)
  t421 = -(v8691)
  t422 = (v8711 - v8691)
  t423 = (v8064 - v8952)
  t424 = (v8970 - v8968)
  t425 = -(v8952)
  t426 = (v9228 * v9230)
  t427 = (v9260 * v9230)
  t428 = (v9266 * v9230)
  t429 = (v10015 & v10013)
  t430 = (0x30 + v9996)
  t431 = (v10024 & v10013)
  t432 = (v10033 >> 0x25)
  t433 = zext<?>(v10050)
  t434 = zext<?>(v10053)
  t435 = (v10054 << 0x25)
  t436 = (v10062 | v10026)
  t437 = concat(extract<63:8>(v10026), 0x0)
  t438 = (v10133 - v10069)
  t439 = (v10175 * v9998)
  t440 = (v10192 >> 0x25)
  t441 = (v10177 + 0x14)
  t442 = (v10201 & v10013)
  t443 = zext<?>(v10224)
  t444 = (v10225 << 0x25)
  t445 = (v10233 | v10209)
  t446 = (v10247 - v10240)
  t447 = (v9996 + 0x38)
  t448 = (v10272 & v10013)
  t449 = zext<?>(v10295)
  t450 = (v10296 << 0x25)
  t451 = (v10304 | v10280)
  t452 = (v10459 - v10311)
  t453 = (v12124 ^ v12120)
  t454 = (v12126 * v12120)
  t455 = (v12137 >> 0x3c)
  t456 = (v12163 >> 0x20)
  t457 = zext<?>(v12174)
  t458 = (v12167 >> (zext<64>(extract<7:0>(v12139)) & 0x3f))
  t459 = (v12196 ^ v12194)
  t460 = (v12198 * v12194)
  t461 = (v12209 >> 0x3c)
  t462 = (v12218 >> 0x20)
  t463 = zext<?>(v12229)
  t464 = (v12222 >> (zext<64>(extract<7:0>(v12211)) & 0x3f))
  t465 = (v12177 ^ v12133)
  t466 = (v12239 * v12120)
  t467 = (v12232 ^ v12205)
  t468 = (v12250 * v12194)
  t469 = (v12246 ^ v12257)
  t470 = (v12270 ^ v12268)
  t471 = (v12272 * v12268)
  t472 = (v12283 >> 0x3c)
  t473 = (v12292 >> 0x20)
  t474 = zext<?>(v12303)
  t475 = (v12296 >> (zext<64>(extract<7:0>(v12285)) & 0x3f))
  t476 = (v12313 ^ v12261)
  t477 = (v12306 ^ v12279)
  t478 = (v12322 * v12268)
  t479 = (v12329 ^ v12257)
  t480 = (v12340 ^ v12333)
  t481 = concat(extract<63:8>(v12333), 0x1)
  t482 = (v12349 | v12315)
  t483 = concat(extract<63:8>(v12205), ((v12424 == 1) ? 0x1 : 0x0))
  t484 = (v12441 ^ v12439)
  t485 = (v12443 * v12439)
  t486 = (v12454 >> 0x3c)
  t487 = (v12463 >> 0x20)
  t488 = zext<?>(v12474)
  t489 = (v12467 >> (zext<64>(extract<7:0>(v12456)) & 0x3f))
  t490 = (v12477 ^ v12450)
  t491 = (v12484 * v12439)
  t492 = concat(extract<63:8>(v12205), (((v12424 == 1) ? 0x1 : 0x0) & 0x1))
  t493 = (v12491 ^ v12257)
  t494 = (v12509 ^ v12502)
  t495 = concat(0x0, ((v12523 == 1) ? 0x1 : 0x0))
  t496 = (v12542 ^ v12540)
  t497 = (v12544 * v12540)
  t498 = (v12555 >> 0x3c)
  t499 = (v12564 >> 0x20)
  t500 = zext<?>(v12575)
  t501 = (v12568 >> (zext<64>(extract<7:0>(v12557)) & 0x3f))
  t502 = zext<?>(v12586)
  t503 = zext<?>(v12589)
  t504 = (v12578 ^ v12551)
  t505 = (v12610 * v12540)
  t506 = (v12617 ^ v12257)
  t507 = (v12639 - v12387)
  t508 = (v12641 - v12406)
  t509 = (v12670 + v12662)
  t510 = (v12672 * v12597)
  t511 = concat(extract<63:8>(v12597), 0x0)
  t512 = zext<?>(v12904)
  t513 = concat(extract<63:8>(v12905), 0x0)
  t514 = (v12914 + v12898)
  t515 = (v12916 + v12649)
  t516 = (v12932 - v12924)
  t517 = (v13150 - v12898)
  t518 = (v13174 + v13166)
  t519 = (v12924 + v10963)
  t520 = (v13200 + v13192)
  t521 = (v13272 * v13331)
  t522 = (v13361 - v13237)
  t523 = (v13371 + v13363)
  t524 = (v13373 * v13331)
  t525 = (v13383 + v13391)
  t526 = (v13410 | v12419)
  t527 = concat(0x7b567b3d614329, ((v13417 == 0) ? 0x1 : 0x0))
  t528 = concat(0x7b567b3d614329, (((v13417 == 0) ? 0x1 : 0x0) & 0x5a))
  t529 = zext<?>(v13436)
  t530 = (v13448 * v13439)
  t531 = (v13452 + v10499)
  t532 = (v13525 * v13331)
  t533 = (v13786 * v9998)
  t534 = (v13788 * v13439)
  t535 = (v13792 + v10177)
  t536 = (v13806 * v13331)
  t537 = (v14094 + v12621)
  t538 = (v14102 - v14122)
  t539 = (v14142 + v14134)
  t540 = (v14144 * v14152)
  t541 = (v14154 + v14126)
  t542 = (v14064 - v14158)
  t543 = (v14472 * v14152)
  t544 = (v14462 - v14480)
  t545 = (v14492 + v14484)
  t546 = (v14512 + v14506)
  t547 = (v14548 + v14480)
  t548 = (v14580 + v14572)
  t549 = (v14582 + v13937)
  t550 = (v14766 * v14764)
  t551 = (v14772 >> 0x20)
  t552 = (v14781 >> 0x3c)
  t553 = (v14774 >> (zext<64>(extract<7:0>(v14783)) & 0x3f))
  t554 = (v14790 ^ v14768)
  t555 = (v14799 * v14764)
  t556 = (v14806 ^ v14760)
  t557 = (v14762 << 0x30)
  t558 = (v14817 | v14656)
  t559 = (v14831 * v14810)
  t560 = -(v14833)
  t561 = (v14849 * v14810)
  t562 = (v14855 ^ v14760)
  t563 = (v14857 ^ v14851)
  t564 = (v14871 * v14810)
  t565 = (v14877 - v14873)
  t566 = (v14943 * v14941)
  t567 = (v14949 >> 0x20)
  t568 = (v14958 >> 0x3c)
  t569 = (v14951 >> (zext<64>(extract<7:0>(v14960)) & 0x3f))
  t570 = (v14967 ^ v14945)
  t571 = (v14974 * v14941)
  t572 = (v14981 ^ v14939)
  t573 = (v14992 * v14985)
  t574 = (v14998 ^ v14994)
  t575 = (v15007 * v14985)
  t576 = (v15013 ^ v15009)
  t577 = (v15022 * v14985)
  t578 = (v15028 ^ v15024)
  t579 = (v15047 * v14937)
  t580 = extract<127:64>((zext<?>(v15047) * zext<?>(v14937)))
  t581 = extract<63:0>(bvudiv(concat(v15050, v15049), 0x0))
  t582 = extract<63:0>(bvurem(concat(v15050, v15049), 0x0))
  t583 = extract<63:56>(v2048)
  t584 = extract<55:48>(v2048)
  t585 = extract<47:40>(v2048)
  t586 = extract<39:32>(v2048)
  t587 = extract<31:24>(v2048)
  t588 = extract<23:16>(v2048)
  t589 = extract<15:8>(v2048)
  t590 = extract<63:56>(v2050)
  t591 = extract<55:48>(v2050)
  t592 = extract<47:40>(v2050)
  t593 = extract<39:32>(v2050)
  t594 = extract<31:24>(v2050)
  t595 = extract<23:16>(v2050)
  t596 = extract<15:8>(v2050)
  t597 = extract<63:56>(v2054)
  t598 = extract<55:48>(v2054)
  t599 = extract<47:40>(v2054)
  t600 = extract<39:32>(v2054)
  t601 = extract<31:24>(v2054)
  t602 = extract<23:16>(v2054)
  t603 = extract<15:8>(v2054)
  t604 = extract<63:56>(v2058)
  t605 = extract<55:48>(v2058)
  t606 = extract<47:40>(v2058)
  t607 = extract<39:32>(v2058)
  t608 = extract<31:24>(v2058)
  t609 = extract<23:16>(v2058)
  t610 = extract<15:8>(v2058)
  t611 = extract<63:56>(v2056)
  t612 = extract<55:48>(v2056)
  t613 = extract<47:40>(v2056)
  t614 = extract<39:32>(v2056)
  t615 = extract<31:24>(v2056)
  t616 = extract<23:16>(v2056)
  t617 = extract<15:8>(v2056)
  t618 = extract<63:56>(v2051)
  t619 = extract<55:48>(v2051)
  t620 = extract<47:40>(v2051)
  t621 = extract<39:32>(v2051)
  t622 = extract<31:24>(v2051)
  t623 = extract<23:16>(v2051)
  t624 = extract<15:8>(v2051)
  t625 = extract<63:56>(v2053)
  t626 = extract<55:48>(v2053)
  t627 = extract<47:40>(v2053)
  t628 = extract<39:32>(v2053)
  t629 = extract<31:24>(v2053)
  t630 = extract<23:16>(v2053)
  t631 = extract<15:8>(v2053)
  t632 = extract<63:56>(v2055)
  t633 = extract<55:48>(v2055)
  t634 = extract<47:40>(v2055)
  t635 = extract<39:32>(v2055)
  t636 = extract<31:24>(v2055)
  t637 = extract<23:16>(v2055)
  t638 = extract<15:8>(v2055)
  t639 = extract<63:56>(v2057)
  t640 = extract<55:48>(v2057)
  t641 = extract<47:40>(v2057)
  t642 = extract<39:32>(v2057)
  t643 = extract<31:24>(v2057)
  t644 = extract<23:16>(v2057)
  t645 = extract<15:8>(v2057)
  t646 = extract<63:56>(v2403)
  t647 = extract<55:48>(v2403)
  t648 = extract<47:40>(v2403)
  t649 = extract<39:32>(v2403)
  t650 = extract<31:24>(v2403)
  t651 = extract<23:16>(v2403)
  t652 = extract<15:8>(v2403)
  t653 = extract<63:56>(v2059)
  t654 = extract<55:48>(v2059)
  t655 = extract<47:40>(v2059)
  t656 = extract<39:32>(v2059)
  t657 = extract<31:24>(v2059)
  t658 = extract<23:16>(v2059)
  t659 = extract<15:8>(v2059)
  t660 = extract<63:56>(v2049)
  t661 = extract<55:48>(v2049)
  t662 = extract<47:40>(v2049)
  t663 = extract<39:32>(v2049)
  t664 = extract<31:24>(v2049)
  t665 = extract<23:16>(v2049)
  t666 = extract<15:8>(v2049)
  t667 = extract<63:56>(v2792)
  t668 = extract<55:48>(v2792)
  t669 = extract<47:40>(v2792)
  t670 = extract<39:32>(v2792)
  t671 = extract<31:24>(v2792)
  t672 = extract<23:16>(v2792)
  t673 = extract<15:8>(v2792)
  t674 = extract<31:0>(v2894)
  t675 = extract<31:0>(v2918)
  t676 = extract<31:0>(v3018)
  t677 = extract<31:0>(v3090)
  t678 = extract<63:56>(v3053)
  t679 = extract<55:48>(v3053)
  t680 = extract<47:40>(v3053)
  t681 = extract<39:32>(v3053)
  t682 = extract<31:24>(v3053)
  t683 = extract<23:16>(v3053)
  t684 = extract<15:8>(v3053)
  t685 = extract<31:0>(v3210)
  t686 = (v3249 - v3256)
  t687 = (extract<31:0>(v3268) & extract<31:0>(v3191))
  t688 = extract<63:56>(v3271)
  t689 = extract<55:48>(v3271)
  t690 = extract<47:40>(v3271)
  t691 = extract<39:32>(v3271)
  t692 = extract<31:24>(v3270)
  t693 = extract<23:16>(v3270)
  t694 = extract<15:8>(v3270)
  t695 = extract<31:0>(v3306)
  t696 = extract<31:0>(v3358)
  t697 = extract<31:0>(v3425)
  t698 = extract<63:56>(v3397)
  t699 = extract<55:48>(v3397)
  t700 = extract<47:40>(v3397)
  t701 = extract<39:32>(v3397)
  t702 = extract<31:24>(v3397)
  t703 = extract<23:16>(v3397)
  t704 = extract<15:8>(v3397)
  t705 = extract<31:0>(v3533)
  t706 = (v3572 - v3579)
  t707 = extract<31:0>(v3617)
  t708 = (extract<31:0>(v3598) & extract<31:0>(v3514))
  t709 = extract<63:56>(v3646)
  t710 = extract<55:48>(v3646)
  t711 = extract<47:40>(v3646)
  t712 = extract<39:32>(v3646)
  t713 = extract<31:24>(v3645)
  t714 = extract<23:16>(v3645)
  t715 = extract<15:8>(v3645)
  t716 = extract<31:0>(v3694)
  t717 = extract<31:0>(v3766)
  t718 = extract<63:56>(v3673)
  t719 = extract<55:48>(v3673)
  t720 = extract<47:40>(v3673)
  t721 = extract<39:32>(v3673)
  t722 = extract<31:24>(v3673)
  t723 = extract<23:16>(v3673)
  t724 = extract<15:8>(v3673)
  t725 = (v3645 | v3270)
  t726 = extract<31:0>(v3875)
  t727 = (v3914 - v3921)
  t728 = (extract<31:0>(v3933) & extract<31:0>(v3856))
  t729 = extract<63:56>(v3936)
  t730 = extract<55:48>(v3936)
  t731 = extract<47:40>(v3936)
  t732 = extract<39:32>(v3936)
  t733 = extract<31:24>(v3935)
  t734 = extract<23:16>(v3935)
  t735 = extract<15:8>(v3935)
  t736 = extract<31:0>((v2894 + v3954))
  t737 = (v3956 & 0x1ffff)
  t738 = extract<31:0>((v2894 + v3969))
  t739 = (v3971 & 0x1ffff)
  t740 = (v3834 | v3935)
  t741 = (v4005 >> 0x11)
  t742 = (v3974 - 0x11ff2)
  t743 = (v3961 - 0x11fe6)
  t744 = (extract<31:0>(v4042) >> 0xe)
  t745 = (v4050 & 0x1)
  t746 = (extract<31:0>(v2894) >> 0x1f)
  t747 = extract<31:0>(v4114)
  t748 = extract<31:0>(v4166)
  t749 = extract<31:0>(v4233)
  t750 = extract<31:0>(v4330)
  t751 = (v4369 - v4376)
  t752 = (extract<31:0>(v4388) & extract<31:0>(v4311))
  t753 = extract<31:0>(v4417)
  t754 = (((extract<7:0>(v4066) ^ extract<7:0>(v4058)) & extract<7:0>(v4066)) ^ extract<7:0>(v4058))
  t755 = zext<?>(v4445)
  t756 = extract<63:56>(v4449)
  t757 = extract<55:48>(v4449)
  t758 = extract<47:40>(v4449)
  t759 = extract<39:32>(v4449)
  t760 = extract<31:24>(v4449)
  t761 = extract<23:16>(v4449)
  t762 = extract<15:8>(v4449)
  t763 = extract<31:0>(v4484)
  t764 = (v4534 - v4541)
  t765 = extract<31:0>(v4558)
  t766 = extract<31:0>(v4587)
  t767 = extract<63:56>(v4530)
  t768 = extract<55:48>(v4530)
  t769 = extract<47:40>(v4530)
  t770 = extract<39:32>(v4530)
  t771 = extract<31:24>(v4530)
  t772 = extract<23:16>(v4530)
  t773 = extract<15:8>(v4530)
  t774 = (v4628 - v4646)
  t775 = extract<31:0>(v4695)
  t776 = extract<31:0>(v4665)
  t777 = (v4744 - v4751)
  t778 = extract<31:0>(v4768)
  t779 = extract<31:0>(v4794)
  t780 = extract<31:0>(v4852)
  t781 = (((v4661 == 1) ? 0x1 : 0x0) & ((v4556 == 1) ? 0x1 : 0x0))
  t782 = zext<?>(v4891)
  t783 = (v4892 & extract<31:0>(v4768))
  t784 = (v4903 - v4910)
  t785 = extract<31:0>(v4927)
  t786 = extract<31:0>(v4956)
  t787 = extract<63:56>(v4887)
  t788 = extract<55:48>(v4887)
  t789 = extract<47:40>(v4887)
  t790 = extract<39:32>(v4887)
  t791 = extract<31:24>(v4887)
  t792 = extract<23:16>(v4887)
  t793 = extract<15:8>(v4887)
  t794 = (v5006 - v5013)
  t795 = extract<31:0>(v5060)
  t796 = extract<31:0>(v5030)
  t797 = (v5109 - v5116)
  t798 = ((v5124 == 1) ? 0x1 : 0x0)
  t799 = extract<31:0>(v5128)
  t800 = (((v5028 == 1) ? 0x1 : 0x0) & ((v4925 == 1) ? 0x1 : 0x0))
  t801 = zext<?>(v5137)
  t802 = (v5138 & extract<31:0>(v5128))
  t803 = (v5141 | v4895)
  t804 = (extract<31:0>(v4026) + 0x7fee)
  t805 = (v5183 >> 0xe)
  t806 = (v5192 & 0x1)
  t807 = extract<31:0>(v5248)
  t808 = extract<31:0>(v5304)
  t809 = extract<63:56>(v4837)
  t810 = extract<55:48>(v4837)
  t811 = extract<47:40>(v4837)
  t812 = extract<39:32>(v4837)
  t813 = extract<31:24>(v2894)
  t814 = extract<23:16>(v2894)
  t815 = extract<15:8>(v2894)
  t816 = extract<31:0>(v5387)
  t817 = extract<31:0>(v5487)
  t818 = (v5526 - v5533)
  t819 = (extract<31:0>(v5545) & extract<31:0>(v5470))
  t820 = (((extract<7:0>(v4066) ^ extract<7:0>(v5200)) & extract<7:0>(v4066)) ^ extract<7:0>(v5200))
  t821 = zext<?>(v5555)
  t822 = extract<63:56>(v5559)
  t823 = extract<55:48>(v5559)
  t824 = extract<47:40>(v5559)
  t825 = extract<39:32>(v5559)
  t826 = extract<31:24>(v5559)
  t827 = extract<23:16>(v5559)
  t828 = extract<15:8>(v5559)
  t829 = extract<63:56>(v6274)
  t830 = extract<55:48>(v6274)
  t831 = extract<47:40>(v6274)
  t832 = extract<39:32>(v6274)
  t833 = extract<31:24>(v6274)
  t834 = extract<23:16>(v6274)
  t835 = extract<15:8>(v6274)
  t836 = extract<63:56>(v6287)
  t837 = extract<55:48>(v6287)
  t838 = extract<47:40>(v6287)
  t839 = extract<39:32>(v6287)
  t840 = extract<31:24>(v6287)
  t841 = extract<23:16>(v6287)
  t842 = extract<15:8>(v6287)
  t843 = extract<63:56>(v6300)
  t844 = extract<55:48>(v6300)
  t845 = extract<47:40>(v6300)
  t846 = extract<39:32>(v6300)
  t847 = extract<31:24>(v6300)
  t848 = extract<23:16>(v6300)
  t849 = extract<15:8>(v6300)
  t850 = extract<63:56>(v6313)
  t851 = extract<55:48>(v6313)
  t852 = extract<47:40>(v6313)
  t853 = extract<39:32>(v6313)
  t854 = extract<31:24>(v6313)
  t855 = extract<23:16>(v6313)
  t856 = extract<15:8>(v6313)
  t857 = extract<63:56>(v6326)
  t858 = extract<55:48>(v6326)
  t859 = extract<47:40>(v6326)
  t860 = extract<39:32>(v6326)
  t861 = extract<31:24>(v6326)
  t862 = extract<23:16>(v6326)
  t863 = extract<15:8>(v6326)
  t864 = extract<63:56>(v5797)
  t865 = extract<55:48>(v5797)
  t866 = extract<47:40>(v5797)
  t867 = extract<39:32>(v5797)
  t868 = extract<31:24>(v5797)
  t869 = extract<23:16>(v5797)
  t870 = extract<15:8>(v5797)
  t871 = extract<31:0>(v6450)
  t872 = extract<31:0>(v6525)
  t873 = extract<31:0>(v6598)
  t874 = extract<31:0>(v6671)
  t875 = (extract<31:0>(v6699) & extract<31:0>(v4558))
  t876 = (v6701 & extract<31:0>(v4768))
  t877 = (extract<31:0>(v6972) & extract<31:0>(v4927))
  t878 = (v6974 & extract<31:0>(v5128))
  t879 = extract<31:0>(v7009)
  t880 = extract<63:56>(v8212)
  t881 = extract<55:48>(v8212)
  t882 = extract<47:40>(v8212)
  t883 = extract<39:32>(v8212)
  t884 = extract<31:24>(v8212)
  t885 = extract<23:16>(v8212)
  t886 = extract<15:8>(v8212)
  t887 = extract<63:56>(v8503)
  t888 = extract<55:48>(v8503)
  t889 = extract<47:40>(v8503)
  t890 = extract<39:32>(v8503)
  t891 = extract<31:24>(v8503)
  t892 = extract<23:16>(v8503)
  t893 = extract<15:8>(v8503)
  t894 = extract<63:56>(v8813)
  t895 = extract<55:48>(v8813)
  t896 = extract<47:40>(v8813)
  t897 = extract<39:32>(v8813)
  t898 = extract<31:24>(v8813)
  t899 = extract<23:16>(v8813)
  t900 = extract<15:8>(v8813)
  t901 = extract<63:56>(v9207)
  t902 = extract<55:48>(v9207)
  t903 = extract<47:40>(v9207)
  t904 = extract<39:32>(v9207)
  t905 = extract<31:24>(v9207)
  t906 = extract<23:16>(v9207)
  t907 = extract<15:8>(v9207)
  t908 = extract<63:56>(v9374)
  t909 = extract<55:48>(v9374)
  t910 = extract<47:40>(v9374)
  t911 = extract<39:32>(v9374)
  t912 = extract<31:24>(v9374)
  t913 = extract<23:16>(v9374)
  t914 = extract<15:8>(v9374)
  t915 = extract<63:56>(v9417)
  t916 = extract<55:48>(v9417)
  t917 = extract<47:40>(v9417)
  t918 = extract<39:32>(v9417)
  t919 = extract<31:24>(v9417)
  t920 = extract<23:16>(v9417)
  t921 = extract<15:8>(v9417)
  t922 = extract<63:56>(v9969)
  t923 = extract<55:48>(v9969)
  t924 = extract<47:40>(v9969)
  t925 = extract<39:32>(v9969)
  t926 = extract<31:24>(v9969)
  t927 = extract<23:16>(v9969)
  t928 = extract<15:8>(v9969)
  t929 = extract<63:56>(v9998)
  t930 = extract<55:48>(v9998)
  t931 = extract<47:40>(v9998)
  t932 = extract<39:32>(v9998)
  t933 = extract<31:24>(v9998)
  t934 = extract<23:16>(v9998)
  t935 = extract<15:8>(v9998)
  t936 = (v10026 - v10017)
  t937 = extract<31:0>(v10035)
  t938 = (v10050 + zext<?>(v10044))
  t939 = extract<63:56>(v10177)
  t940 = extract<55:48>(v10177)
  t941 = extract<47:40>(v10177)
  t942 = extract<39:32>(v10177)
  t943 = extract<31:24>(v10177)
  t944 = extract<23:16>(v10177)
  t945 = extract<15:8>(v10177)
  t946 = (v10209 - 0x14)
  t947 = (extract<31:0>(v10194) + zext<?>(v10218))
  t948 = (v10280 - 0x38)
  t949 = (extract<31:0>(v10035) + zext<?>(v10289))
  t950 = extract<63:56>(v10976)
  t951 = extract<55:48>(v10976)
  t952 = extract<47:40>(v10976)
  t953 = extract<39:32>(v10976)
  t954 = extract<31:24>(v10976)
  t955 = extract<23:16>(v10976)
  t956 = extract<15:8>(v10976)
  t957 = extract<63:56>(v10989)
  t958 = extract<55:48>(v10989)
  t959 = extract<47:40>(v10989)
  t960 = extract<39:32>(v10989)
  t961 = extract<31:24>(v10989)
  t962 = extract<23:16>(v10989)
  t963 = extract<15:8>(v10989)
  t964 = extract<63:56>(v11002)
  t965 = extract<55:48>(v11002)
  t966 = extract<47:40>(v11002)
  t967 = extract<39:32>(v11002)
  t968 = extract<31:24>(v11002)
  t969 = extract<23:16>(v11002)
  t970 = extract<15:8>(v11002)
  t971 = extract<63:56>(v11028)
  t972 = extract<55:48>(v11028)
  t973 = extract<47:40>(v11028)
  t974 = extract<39:32>(v11028)
  t975 = extract<31:24>(v11028)
  t976 = extract<23:16>(v11028)
  t977 = extract<15:8>(v11028)
  t978 = extract<31:0>(v12139)
  t979 = extract<31:0>(v12211)
  t980 = extract<31:0>(v12285)
  t981 = extract<63:56>(v12419)
  t982 = extract<55:48>(v12419)
  t983 = extract<47:40>(v12419)
  t984 = extract<39:32>(v12419)
  t985 = extract<31:24>(v12419)
  t986 = extract<23:16>(v12419)
  t987 = extract<15:8>(v12419)
  t988 = extract<31:0>(v12456)
  t989 = extract<63:56>(v12518)
  t990 = extract<55:48>(v12518)
  t991 = extract<47:40>(v12518)
  t992 = extract<39:32>(v12518)
  t993 = extract<31:24>(v12518)
  t994 = extract<23:16>(v12518)
  t995 = extract<15:8>(v12518)
  t996 = extract<31:0>(v12557)
  t997 = (((v12424 == 1) ? 0x1 : 0x0) & 0x1)
  t998 = zext<?>(v12585)
  t999 = (extract<31:0>(v12538) & v12586)
  t1000 = extract<63:56>(v12590)
  t1001 = extract<55:48>(v12590)
  t1002 = extract<47:40>(v12590)
  t1003 = extract<39:32>(v12590)
  t1004 = extract<31:24>(v12589)
  t1005 = extract<23:16>(v12589)
  t1006 = extract<15:8>(v12589)
  t1007 = extract<63:56>(v12621)
  t1008 = extract<55:48>(v12621)
  t1009 = extract<47:40>(v12621)
  t1010 = extract<39:32>(v12621)
  t1011 = extract<31:24>(v12621)
  t1012 = extract<23:16>(v12621)
  t1013 = extract<15:8>(v12621)
  t1014 = extract<31:0>(v12902)
  t1015 = extract<63:56>(v13214)
  t1016 = extract<55:48>(v13214)
  t1017 = extract<47:40>(v13214)
  t1018 = extract<39:32>(v13214)
  t1019 = extract<31:24>(v13214)
  t1020 = extract<23:16>(v13214)
  t1021 = extract<15:8>(v13214)
  t1022 = extract<63:56>(v13342)
  t1023 = extract<55:48>(v13342)
  t1024 = extract<47:40>(v13342)
  t1025 = extract<39:32>(v13342)
  t1026 = extract<31:24>(v13342)
  t1027 = extract<23:16>(v13342)
  t1028 = extract<15:8>(v13342)
  t1029 = (((v13417 == 0) ? 0x1 : 0x0) & 0x5a)
  t1030 = zext<?>(v13435)
  t1031 = extract<63:56>(v13537)
  t1032 = extract<55:48>(v13537)
  t1033 = extract<47:40>(v13537)
  t1034 = extract<39:32>(v13537)
  t1035 = extract<31:24>(v13537)
  t1036 = extract<23:16>(v13537)
  t1037 = extract<15:8>(v13537)
  t1038 = extract<63:56>(v13937)
  t1039 = extract<55:48>(v13937)
  t1040 = extract<47:40>(v13937)
  t1041 = extract<39:32>(v13937)
  t1042 = extract<31:24>(v13937)
  t1043 = extract<23:16>(v13937)
  t1044 = extract<15:8>(v13937)
  t1045 = extract<63:56>(v13950)
  t1046 = extract<55:48>(v13950)
  t1047 = extract<47:40>(v13950)
  t1048 = extract<39:32>(v13950)
  t1049 = extract<31:24>(v13950)
  t1050 = extract<23:16>(v13950)
  t1051 = extract<15:8>(v13950)
  t1052 = extract<63:56>(v13395)
  t1053 = extract<55:48>(v13395)
  t1054 = extract<47:40>(v13395)
  t1055 = extract<39:32>(v13395)
  t1056 = extract<31:24>(v13395)
  t1057 = extract<23:16>(v13395)
  t1058 = extract<15:8>(v13395)
  t1059 = extract<63:56>(v13456)
  t1060 = extract<55:48>(v13456)
  t1061 = extract<47:40>(v13456)
  t1062 = extract<39:32>(v13456)
  t1063 = extract<31:24>(v13456)
  t1064 = extract<23:16>(v13456)
  t1065 = extract<15:8>(v13456)
  t1066 = extract<63:56>(v13985)
  t1067 = extract<55:48>(v13985)
  t1068 = extract<47:40>(v13985)
  t1069 = extract<39:32>(v13985)
  t1070 = extract<31:24>(v13985)
  t1071 = extract<23:16>(v13985)
  t1072 = extract<15:8>(v13985)
  t1073 = extract<63:56>(v13796)
  t1074 = extract<55:48>(v13796)
  t1075 = extract<47:40>(v13796)
  t1076 = extract<39:32>(v13796)
  t1077 = extract<31:24>(v13796)
  t1078 = extract<23:16>(v13796)
  t1079 = extract<15:8>(v13796)
  t1080 = extract<63:56>(v13818)
  t1081 = extract<55:48>(v13818)
  t1082 = extract<47:40>(v13818)
  t1083 = extract<39:32>(v13818)
  t1084 = extract<31:24>(v13818)
  t1085 = extract<23:16>(v13818)
  t1086 = extract<15:8>(v13818)
  t1087 = extract<63:56>(v14180)
  t1088 = extract<55:48>(v14180)
  t1089 = extract<47:40>(v14180)
  t1090 = extract<39:32>(v14180)
  t1091 = extract<31:24>(v14180)
  t1092 = extract<23:16>(v14180)
  t1093 = extract<15:8>(v14180)
  t1094 = extract<63:56>(v14638)
  t1095 = extract<55:48>(v14638)
  t1096 = extract<47:40>(v14638)
  t1097 = extract<39:32>(v14638)
  t1098 = extract<31:24>(v14638)
  t1099 = extract<23:16>(v14638)
  t1100 = extract<15:8>(v14638)
  t1101 = extract<63:56>(v14646)
  t1102 = extract<55:48>(v14646)
  t1103 = extract<47:40>(v14646)
  t1104 = extract<39:32>(v14646)
  t1105 = extract<31:24>(v14646)
  t1106 = extract<23:16>(v14646)
  t1107 = extract<15:8>(v14646)
  t1108 = extract<63:56>(v14678)
  t1109 = extract<55:48>(v14678)
  t1110 = extract<47:40>(v14678)
  t1111 = extract<39:32>(v14678)
  t1112 = extract<31:24>(v14678)
  t1113 = extract<23:16>(v14678)
  t1114 = extract<15:8>(v14678)
  t1115 = extract<63:56>(v14676)
  t1116 = extract<55:48>(v14676)
  t1117 = extract<47:40>(v14676)
  t1118 = extract<39:32>(v14676)
  t1119 = extract<31:24>(v14676)
  t1120 = extract<23:16>(v14676)
  t1121 = extract<15:8>(v14676)
  t1122 = extract<63:56>(v14760)
  t1123 = extract<55:48>(v14760)
  t1124 = extract<47:40>(v14760)
  t1125 = extract<39:32>(v14760)
  t1126 = extract<31:24>(v14760)
  t1127 = extract<23:16>(v14760)
  t1128 = extract<15:8>(v14760)
  t1129 = extract<63:56>(v14797)
  t1130 = extract<55:48>(v14797)
  t1131 = extract<47:40>(v14797)
  t1132 = extract<39:32>(v14797)
  t1133 = extract<31:24>(v14797)
  t1134 = extract<23:16>(v14797)
  t1135 = extract<15:8>(v14797)
  t1136 = extract<63:56>(v14810)
  t1137 = extract<55:48>(v14810)
  t1138 = extract<47:40>(v14810)
  t1139 = extract<39:32>(v14810)
  t1140 = extract<31:24>(v14810)
  t1141 = extract<23:16>(v14810)
  t1142 = extract<15:8>(v14810)
  t1143 = (v15015 & v15000)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141487c3f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b782d2: mov rbp, rsp
    rbp = v2770;

    // 0x141b782dc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141b782e5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141b782f4: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141b78320: mov rsi, rdi
    rsi = v2818;

    // 0x141b78342: mov r9, rcx
    r9 = v2880;

    // 0x141b78353: imul r15, rdx
    r15 = t1;

    // 0x141b78357: mov edi, r15d
    rdi = t2;

    // 0x141b78364: mov rbx, rdi
    rbx = v2899;

    // 0x141b78367: xor rbx, r11
    rbx = t3;

    // 0x141b7836a: imul rbx, r11
    rbx = t4;

    // 0x141b7836e: mov rdx, rbx
    rdx = v2912;

    // 0x141b78371: shr rdx, 0x3c
    rdx = t5;

    // 0x141b7837d: mov r10, rbx
    r10 = v2912;

    // 0x141b78382: shr r10, cl
    r10 = t6;

    // 0x141b78385: mov ecx, edx
    rcx = t7;

    // 0x141b78387: shr r10, cl
    r10 = t8;

    // 0x141b7839b: xor r10, rbx
    r10 = t9;

    // 0x141b7839e: imul r10, r11
    r10 = t10;

    // 0x141b783ac: mov r11, rdi
    r11 = v2899;

    // 0x141b783af: xor r11, r8
    r11 = t11;

    // 0x141b783b2: imul r11, r8
    r11 = t12;

    // 0x141b783b6: mov rdx, r11
    rdx = v3012;

    // 0x141b783b9: shr rdx, 0x3c
    rdx = t13;

    // 0x141b783bd: mov rax, r11
    rax = v3012;

    // 0x141b783c2: shr rax, cl
    rax = t14;

    // 0x141b783c5: mov ecx, edx
    rcx = t15;

    // 0x141b783c7: shr rax, cl
    rax = t16;

    // 0x141b783ca: xor rax, r11
    rax = t17;

    // 0x141b783cd: imul rax, r8
    rax = t18;

    // 0x141b783d1: xor r10, rax
    r10 = t19;

    // 0x141b783de: xor r8, r10
    r8 = t20;

    // 0x141b783eb: mov r11, rdi
    r11 = v2899;

    // 0x141b783ee: xor r11, r10
    r11 = t21;

    // 0x141b783f1: imul r11, r10
    r11 = t22;

    // 0x141b783f5: mov rdx, r11
    rdx = v3084;

    // 0x141b783f8: shr rdx, 0x3c
    rdx = t23;

    // 0x141b783fc: mov rbx, r11
    rbx = v3084;

    // 0x141b78401: shr rbx, cl
    rbx = t24;

    // 0x141b78404: mov ecx, edx
    rcx = t25;

    // 0x141b78406: shr rbx, cl
    rbx = t26;

    // 0x141b78409: xor rbx, r11
    rbx = t27;

    // 0x141b7840c: imul rbx, r10
    rbx = t28;

    // 0x141b78410: xor rbx, rax
    rbx = t29;

    // 0x141b78421: xor rcx, rbx
    rcx = t30;

    // 0x141b78434: or rcx, r8
    rcx = t31;

    // 0x141b78437: sete bl
    rbx = t32;

    // 0x141b78444: mov r10, rdi
    r10 = v2899;

    // 0x141b78447: xor r10, r8
    r10 = t33;

    // 0x141b7844a: imul r10, r8
    r10 = t34;

    // 0x141b7844e: mov rdx, r10
    rdx = v3204;

    // 0x141b78451: shr rdx, 0x3c
    rdx = t35;

    // 0x141b78455: mov r11, r10
    r11 = v3204;

    // 0x141b7845a: shr r11, cl
    r11 = t36;

    // 0x141b7845d: mov ecx, edx
    rcx = t37;

    // 0x141b7845f: shr r11, cl
    r11 = t38;

    // 0x141b78462: xor r11, r10
    r11 = t39;

    // 0x141b78465: imul r11, r8
    r11 = t40;

    // 0x141b78469: xor r11, rax
    r11 = t41;

    // 0x141b7847e: sete al
    rax = t42;

    // 0x141b78481: and eax, ebx
    rax = t43;

    // 0x141b78491: mov r11, rdi
    r11 = v2899;

    // 0x141b78494: xor r11, r10
    r11 = t44;

    // 0x141b78497: imul r11, r10
    r11 = t45;

    // 0x141b7849b: mov rdx, r11
    rdx = v3300;

    // 0x141b7849e: shr rdx, 0x3c
    rdx = t46;

    // 0x141b784a2: mov r8, r11
    r8 = v3300;

    // 0x141b784a7: shr r8, cl
    r8 = t47;

    // 0x141b784aa: mov ecx, edx
    rcx = t48;

    // 0x141b784ac: shr r8, cl
    r8 = t49;

    // 0x141b784af: xor r8, r11
    r8 = t50;

    // 0x141b784bc: mov rbx, rdi
    rbx = v2899;

    // 0x141b784bf: xor rbx, r11
    rbx = t51;

    // 0x141b784c2: imul rbx, r11
    rbx = t52;

    // 0x141b784c6: mov rdx, rbx
    rdx = v3352;

    // 0x141b784c9: shr rdx, 0x3c
    rdx = t53;

    // 0x141b784cd: mov r14, rbx
    r14 = v3352;

    // 0x141b784d2: shr r14, cl
    r14 = t54;

    // 0x141b784d5: mov ecx, edx
    rcx = t55;

    // 0x141b784d7: shr r14, cl
    r14 = t56;

    // 0x141b784da: imul r8, r10
    r8 = t57;

    // 0x141b784de: xor r14, rbx
    r14 = t58;

    // 0x141b784e1: imul r14, r11
    r14 = t59;

    // 0x141b784e5: xor r8, r14
    r8 = t60;

    // 0x141b784f2: mov r11, rdi
    r11 = v2899;

    // 0x141b784f5: xor r11, r10
    r11 = t61;

    // 0x141b784f8: imul r11, r10
    r11 = t62;

    // 0x141b784fc: mov rdx, r11
    rdx = v3419;

    // 0x141b784ff: shr rdx, 0x3c
    rdx = t63;

    // 0x141b78503: mov rbx, r11
    rbx = v3419;

    // 0x141b78508: shr rbx, cl
    rbx = t64;

    // 0x141b7850b: mov ecx, edx
    rcx = t65;

    // 0x141b7850d: shr rbx, cl
    rbx = t66;

    // 0x141b7851a: xor rcx, r8
    rcx = t67;

    // 0x141b7851d: xor rbx, r11
    rbx = t68;

    // 0x141b78520: imul rbx, r10
    rbx = t69;

    // 0x141b78524: xor rbx, r14
    rbx = t70;

    // 0x141b78535: xor rdx, rbx
    rdx = t71;

    // 0x141b7853a: or rdx, rcx
    rdx = t72;

    // 0x141b7853d: sete bl
    rbx = t73;

    // 0x141b7854a: mov r10, rdi
    r10 = v2899;

    // 0x141b7854d: xor r10, r8
    r10 = t74;

    // 0x141b78550: imul r10, r8
    r10 = t75;

    // 0x141b78554: mov rdx, r10
    rdx = v3527;

    // 0x141b78557: shr rdx, 0x3c
    rdx = t76;

    // 0x141b7855b: mov r11, r10
    r11 = v3527;

    // 0x141b78560: shr r11, cl
    r11 = t77;

    // 0x141b78563: mov ecx, edx
    rcx = t78;

    // 0x141b78565: shr r11, cl
    r11 = t79;

    // 0x141b78568: xor r11, r10
    r11 = t80;

    // 0x141b7856b: imul r11, r8
    r11 = t81;

    // 0x141b7856f: xor r11, r14
    r11 = t82;

    // 0x141b78581: sete dl
    rdx = t83;

    // 0x141b78584: mov r11, rdx
    r11 = v3596;

    // 0x141b78591: mov r10, rdi
    r10 = v2899;

    // 0x141b78594: xor r10, r8
    r10 = t84;

    // 0x141b78597: imul r10, r8
    r10 = t85;

    // 0x141b7859b: mov rdx, r10
    rdx = v3611;

    // 0x141b7859e: shr rdx, 0x3c
    rdx = t86;

    // 0x141b785a2: mov r13, r10
    r13 = v3611;

    // 0x141b785a7: shr r13, cl
    r13 = t87;

    // 0x141b785aa: mov ecx, edx
    rcx = t88;

    // 0x141b785ac: shr r13, cl
    r13 = t89;

    // 0x141b785af: and r11d, ebx
    r11 = t90;

    // 0x141b785b2: mov r14, r11
    r14 = v3646;

    // 0x141b785b9: xor r13, r10
    r13 = t91;

    // 0x141b785bc: imul r13, r8
    r13 = t92;

    // 0x141b785ca: mov r10, rdi
    r10 = v2899;

    // 0x141b785cd: xor r10, r8
    r10 = t93;

    // 0x141b785d0: imul r10, r8
    r10 = t94;

    // 0x141b785d4: mov rdx, r10
    rdx = v3688;

    // 0x141b785d7: shr rdx, 0x3c
    rdx = t95;

    // 0x141b785db: mov r11, r10
    r11 = v3688;

    // 0x141b785e0: shr r11, cl
    r11 = t96;

    // 0x141b785e3: mov ecx, edx
    rcx = t97;

    // 0x141b785e5: shr r11, cl
    r11 = t98;

    // 0x141b785e8: xor r11, r10
    r11 = t99;

    // 0x141b785eb: imul r11, r8
    r11 = t100;

    // 0x141b785ef: xor r11, r13
    r11 = t101;

    // 0x141b785fc: xor r8, r11
    r8 = t102;

    // 0x141b78609: mov r11, rdi
    r11 = v2899;

    // 0x141b7860c: xor r11, r10
    r11 = t103;

    // 0x141b7860f: imul r11, r10
    r11 = t104;

    // 0x141b78613: mov rdx, r11
    rdx = v3760;

    // 0x141b78616: shr rdx, 0x3c
    rdx = t105;

    // 0x141b7861a: mov rbx, r11
    rbx = v3760;

    // 0x141b7861f: shr rbx, cl
    rbx = t106;

    // 0x141b78622: mov ecx, edx
    rcx = t107;

    // 0x141b78624: shr rbx, cl
    rbx = t108;

    // 0x141b78627: xor rbx, r11
    rbx = t109;

    // 0x141b7862a: imul rbx, r10
    rbx = t110;

    // 0x141b7862e: xor rbx, r13
    rbx = t111;

    // 0x141b78642: xor rcx, rbx
    rcx = t112;

    // 0x141b78645: mov r11d, r14d
    r11 = t90;

    // 0x141b78648: or r11d, eax
    r11 = t113;

    // 0x141b7864d: or rcx, r8
    rcx = t114;

    // 0x141b78650: sete bl
    rbx = t115;

    // 0x141b7865d: mov r10, rdi
    r10 = v2899;

    // 0x141b78660: xor r10, r8
    r10 = t116;

    // 0x141b78663: imul r10, r8
    r10 = t117;

    // 0x141b78667: mov rdx, r10
    rdx = v3869;

    // 0x141b7866a: shr rdx, 0x3c
    rdx = t118;

    // 0x141b7866e: mov r14, r10
    r14 = v3869;

    // 0x141b78673: shr r14, cl
    r14 = t119;

    // 0x141b78676: mov ecx, edx
    rcx = t120;

    // 0x141b78678: shr r14, cl
    r14 = t121;

    // 0x141b7867b: xor r14, r10
    r14 = t122;

    // 0x141b7867e: imul r14, r8
    r14 = t123;

    // 0x141b78682: xor r14, r13
    r14 = t124;

    // 0x141b78697: sete al
    rax = t125;

    // 0x141b7869a: and eax, ebx
    rax = t126;

    // 0x141b786a5: lea edx, [r15 + rcx]
    rdx = t127;

    // 0x141b786ae: and edx, ebx
    rdx = t128;

    // 0x141b786b6: lea r10d, [r15 + r8]
    r10 = t129;

    // 0x141b786ba: and r10d, ebx
    r10 = t130;

    // 0x141b786bd: or r11d, eax
    r11 = t131;

    // 0x141b786c0: imul r11, r9
    r11 = t132;

    // 0x141b786c8: mov r12d, r15d
    r12 = t133;

    // 0x141b786cb: shr r12d, 0x11
    r12 = t134;

    // 0x141b786d2: mov r14d, r12d
    r14 = t134;

    // 0x141b786d5: adc r14w, 0
    r14 = t135;

    // 0x141b786dc: adc r12w, 0x7fee
    r12 = t136;

    // 0x141b786e2: shr r12d, 0xe
    r12 = t137;

    // 0x141b786e6: and r12d, 1
    r12 = t138;

    // 0x141b786ea: shr r15d, 0x1f
    r15 = t139;

    // 0x141b786ee: mov ebx, r15d
    rbx = t139;

    // 0x141b786f1: xor bl, r12b
    rbx = t140;

    // 0x141b786f4: and bl, r15b
    rbx = t141;

    // 0x141b786f7: xor bl, r12b
    rbx = t142;

    // 0x141b78704: mov r12, rdi
    r12 = v2899;

    // 0x141b78707: xor r12, r10
    r12 = t143;

    // 0x141b7870a: imul r12, r10
    r12 = t144;

    // 0x141b7870e: mov rdx, r12
    rdx = v4108;

    // 0x141b78711: shr rdx, 0x3c
    rdx = t145;

    // 0x141b78715: mov r8, r12
    r8 = v4108;

    // 0x141b7871a: shr r8, cl
    r8 = t146;

    // 0x141b7871d: mov ecx, edx
    rcx = t147;

    // 0x141b7871f: shr r8, cl
    r8 = t148;

    // 0x141b78722: xor r8, r12
    r8 = t149;

    // 0x141b7872f: mov rdx, rdi
    rdx = v2899;

    // 0x141b78732: xor rdx, r13
    rdx = t150;

    // 0x141b78735: imul rdx, r13
    rdx = t151;

    // 0x141b78739: mov rax, rdx
    rax = v4160;

    // 0x141b7873c: shr rax, 0x3c
    rax = t152;

    // 0x141b78740: mov r12, rdx
    r12 = v4160;

    // 0x141b78745: shr r12, cl
    r12 = t153;

    // 0x141b78748: mov ecx, eax
    rcx = t154;

    // 0x141b7874a: shr r12, cl
    r12 = t155;

    // 0x141b7874d: imul r8, r10
    r8 = t156;

    // 0x141b78751: xor r12, rdx
    r12 = t157;

    // 0x141b78754: imul r12, r13
    r12 = t158;

    // 0x141b78758: xor r12, r8
    r12 = t159;

    // 0x141b78765: mov r10, rdi
    r10 = v2899;

    // 0x141b78768: xor r10, rax
    r10 = t160;

    // 0x141b7876b: imul r10, rax
    r10 = t161;

    // 0x141b7876f: mov rdx, r10
    rdx = v4227;

    // 0x141b78772: shr rdx, 0x3c
    rdx = t162;

    // 0x141b78776: mov r13, r10
    r13 = v4227;

    // 0x141b7877b: shr r13, cl
    r13 = t163;

    // 0x141b7877e: mov ecx, edx
    rcx = t164;

    // 0x141b78780: shr r13, cl
    r13 = t165;

    // 0x141b7878d: xor rcx, r12
    rcx = t166;

    // 0x141b78790: xor r13, r10
    r13 = t167;

    // 0x141b78793: imul r13, rax
    r13 = t168;

    // 0x141b78797: xor r13, r8
    r13 = t169;

    // 0x141b787a4: xor rax, r13
    rax = t170;

    // 0x141b787aa: or rax, rcx
    rax = t171;

    // 0x141b787ad: sete r10b
    r10 = t172;

    // 0x141b787bb: mov r12, rdi
    r12 = v2899;

    // 0x141b787be: xor r12, rax
    r12 = t173;

    // 0x141b787c1: imul r12, rax
    r12 = t174;

    // 0x141b787c5: mov rdx, r12
    rdx = v4324;

    // 0x141b787c8: shr rdx, 0x3c
    rdx = t175;

    // 0x141b787cc: mov r13, r12
    r13 = v4324;

    // 0x141b787d1: shr r13, cl
    r13 = t176;

    // 0x141b787d4: mov ecx, edx
    rcx = t177;

    // 0x141b787d6: shr r13, cl
    r13 = t178;

    // 0x141b787d9: xor r13, r12
    r13 = t179;

    // 0x141b787dc: imul r13, rax
    r13 = t180;

    // 0x141b787e0: xor r13, r8
    r13 = t181;

    // 0x141b787f5: sete al
    rax = t182;

    // 0x141b787f8: and eax, r10d
    rax = t183;

    // 0x141b787fb: mov r9, rax
    r9 = v4391;

    // 0x141b78808: mov r13, rdi
    r13 = v2899;

    // 0x141b7880b: xor r13, r12
    r13 = t184;

    // 0x141b7880e: imul r13, r12
    r13 = t185;

    // 0x141b78812: mov rdx, r13
    rdx = v4411;

    // 0x141b78815: shr rdx, 0x3c
    rdx = t186;

    // 0x141b78819: mov r8, r13
    r8 = v4411;

    // 0x141b7881e: shr r8, cl
    r8 = t187;

    // 0x141b78821: mov ecx, edx
    rcx = t188;

    // 0x141b78823: shr r8, cl
    r8 = t189;

    // 0x141b78826: movzx eax, bl
    rax = t190;

    // 0x141b78829: or r9, rax
    r9 = t191;

    // 0x141b7883a: mov rbx, rdi
    rbx = v2899;

    // 0x141b7883d: xor rbx, rax
    rbx = t192;

    // 0x141b78840: imul rbx, rax
    rbx = t193;

    // 0x141b78844: mov rdx, rbx
    rdx = v4478;

    // 0x141b78847: shr rdx, 0x3c
    rdx = t194;

    // 0x141b7884b: mov r9, rbx
    r9 = v4478;

    // 0x141b78850: shr r9, cl
    r9 = t195;

    // 0x141b78853: mov ecx, edx
    rcx = t196;

    // 0x141b78855: shr r9, cl
    r9 = t197;

    // 0x141b78858: xor r8, r13
    r8 = t198;

    // 0x141b7885b: imul r8, r12
    r8 = t199;

    // 0x141b7885f: xor r9, rbx
    r9 = t200;

    // 0x141b78862: imul r9, rax
    r9 = t201;

    // 0x141b78866: xor r8, r9
    r8 = t202;

    // 0x141b78878: sete cl
    rcx = t203;

    // 0x141b7887b: mov r13d, ecx
    r13 = t204;

    // 0x141b7888e: mov r8, rdi
    r8 = v2899;

    // 0x141b78891: xor r8, rax
    r8 = t205;

    // 0x141b78894: imul r8, rax
    r8 = t206;

    // 0x141b78898: mov rdx, r8
    rdx = v4581;

    // 0x141b7889b: shr rdx, 0x3c
    rdx = t207;

    // 0x141b7889f: mov rbx, r8
    rbx = v4581;

    // 0x141b788a7: shr rbx, cl
    rbx = t208;

    // 0x141b788aa: mov ecx, edx
    rcx = t209;

    // 0x141b788ac: shr rbx, cl
    rbx = t210;

    // 0x141b788af: xor rbx, r8
    rbx = t211;

    // 0x141b788b2: imul rbx, rax
    rbx = t212;

    // 0x141b788b6: xor rbx, r9
    rbx = t213;

    // 0x141b788cf: sete cl
    rcx = t214;

    // 0x141b788d2: mov rax, rcx
    rax = v4663;

    // 0x141b788e3: mov r8, rdi
    r8 = v2899;

    // 0x141b788e6: xor r8, rbx
    r8 = t215;

    // 0x141b788e9: imul r8, rbx
    r8 = t216;

    // 0x141b788ed: mov rdx, r8
    rdx = v4689;

    // 0x141b788f0: shr rdx, 0x3c
    rdx = t217;

    // 0x141b788f4: mov r12, r8
    r12 = v4689;

    // 0x141b788f9: shr r12, cl
    r12 = t218;

    // 0x141b788fc: mov ecx, edx
    rcx = t219;

    // 0x141b788fe: shr r12, cl
    r12 = t220;

    // 0x141b78901: xor r12, r8
    r12 = t221;

    // 0x141b78904: imul r12, rbx
    r12 = t222;

    // 0x141b78908: mov ebx, eax
    rbx = t223;

    // 0x141b7890a: and bl, r13b
    rbx = t224;

    // 0x141b7890d: xor r12, r9
    r12 = t225;

    // 0x141b78920: sete r9b
    r9 = t226;

    // 0x141b78935: mov r8, rdi
    r8 = v2899;

    // 0x141b78938: xor r8, rax
    r8 = t227;

    // 0x141b7893b: imul r8, rax
    r8 = t228;

    // 0x141b7893f: mov rdx, r8
    rdx = v4788;

    // 0x141b78942: shr rdx, 0x3c
    rdx = t229;

    // 0x141b78946: mov r12, r8
    r12 = v4788;

    // 0x141b7894b: shr r12, cl
    r12 = t230;

    // 0x141b7894e: mov ecx, edx
    rcx = t231;

    // 0x141b78950: shr r12, cl
    r12 = t232;

    // 0x141b78953: xor r12, r8
    r12 = t233;

    // 0x141b78956: imul r12, rax
    r12 = t234;

    // 0x141b78964: mov r13, rdi
    r13 = v2899;

    // 0x141b78967: mov r8, rdi
    r8 = v2899;

    // 0x141b7896a: xor r13, rax
    r13 = t235;

    // 0x141b7896d: imul r13, rax
    r13 = t236;

    // 0x141b78971: mov rdx, r13
    rdx = v4846;

    // 0x141b78974: shr rdx, 0x3c
    rdx = t237;

    // 0x141b78978: mov rdi, r13
    rdi = v4846;

    // 0x141b7897d: shr rdi, cl
    rdi = t238;

    // 0x141b78980: mov ecx, edx
    rcx = t239;

    // 0x141b78982: shr rdi, cl
    rdi = t240;

    // 0x141b78985: xor rdi, r13
    rdi = t241;

    // 0x141b78988: imul rdi, rax
    rdi = t242;

    // 0x141b7898c: movzx ebx, bl
    rbx = t243;

    // 0x141b7898f: and ebx, r9d
    rbx = t244;

    // 0x141b78992: xor r12, rdi
    r12 = t245;

    // 0x141b789a4: sete cl
    rcx = t246;

    // 0x141b789a7: mov r9d, ecx
    r9 = t247;

    // 0x141b789b7: mov r12, r8
    r12 = v4837;

    // 0x141b789ba: xor r12, rax
    r12 = t248;

    // 0x141b789bd: imul r12, rax
    r12 = t249;

    // 0x141b789c1: mov rdx, r12
    rdx = v4950;

    // 0x141b789c4: shr rdx, 0x3c
    rdx = t250;

    // 0x141b789c8: mov r13, r12
    r13 = v4950;

    // 0x141b789cd: shr r13, cl
    r13 = t251;

    // 0x141b789d0: mov ecx, edx
    rcx = t252;

    // 0x141b789d2: shr r13, cl
    r13 = t253;

    // 0x141b789d5: xor r13, r12
    r13 = t254;

    // 0x141b789d8: imul r13, rax
    r13 = t255;

    // 0x141b789e3: xor r13, rdi
    r13 = t256;

    // 0x141b789f5: sete sil
    rsi = t257;

    // 0x141b78a07: mov r12, r8
    r12 = v4837;

    // 0x141b78a0a: xor r12, rax
    r12 = t258;

    // 0x141b78a0d: imul r12, rax
    r12 = t259;

    // 0x141b78a11: mov rdx, r12
    rdx = v5054;

    // 0x141b78a14: shr rdx, 0x3c
    rdx = t260;

    // 0x141b78a18: mov r13, r12
    r13 = v5054;

    // 0x141b78a1e: shr r13, cl
    r13 = t261;

    // 0x141b78a21: mov ecx, edx
    rcx = t262;

    // 0x141b78a23: shr r13, cl
    r13 = t263;

    // 0x141b78a26: xor r13, r12
    r13 = t264;

    // 0x141b78a29: imul r13, rax
    r13 = t265;

    // 0x141b78a2d: mov eax, esi
    rax = t266;

    // 0x141b78a2f: and al, r9b
    rax = t267;

    // 0x141b78a32: xor r13, rdi
    r13 = t268;

    // 0x141b78a47: sete cl
    rcx = t269;

    // 0x141b78a50: movzx r12d, al
    r12 = t270;

    // 0x141b78a54: and r12d, ecx
    r12 = t271;

    // 0x141b78a57: mov r13d, r12d
    r13 = t271;

    // 0x141b78a5a: or r13d, ebx
    r13 = t272;

    // 0x141b78a5d: imul r13, qword ptr [rbp - 0x28]
    r13 = t273;

    // 0x141b78a62: sub r13, r11
    r13 = t274;

    // 0x141b78a65: imul r13, qword ptr [rbp - 0x10]
    r13 = t275;

    // 0x141b78a6a: add r13, r11
    r13 = t276;

    // 0x141b78a6d: add r14d, 0x7fee
    r14 = t277;

    // 0x141b78a74: shr r14d, 0xe
    r14 = t278;

    // 0x141b78a78: and r14d, 1
    r14 = t279;

    // 0x141b78a7c: mov ebx, r15d
    rbx = t139;

    // 0x141b78a7f: xor bl, r14b
    rbx = t280;

    // 0x141b78a82: and bl, r15b
    rbx = t281;

    // 0x141b78a85: xor bl, r14b
    rbx = t282;

    // 0x141b78a92: mov r11, r8
    r11 = v4837;

    // 0x141b78a95: xor r11, rax
    r11 = t283;

    // 0x141b78a98: imul r11, rax
    r11 = t284;

    // 0x141b78a9c: mov rdx, r11
    rdx = v5242;

    // 0x141b78a9f: shr rdx, 0x3c
    rdx = t285;

    // 0x141b78aa3: mov rdi, r11
    rdi = v5242;

    // 0x141b78aa9: shr rdi, cl
    rdi = t286;

    // 0x141b78aac: mov ecx, edx
    rcx = t287;

    // 0x141b78aae: shr rdi, cl
    rdi = t288;

    // 0x141b78ab1: xor rdi, r11
    rdi = t289;

    // 0x141b78ab4: imul rdi, rax
    rdi = t290;

    // 0x141b78ac2: mov r11, r8
    r11 = v4837;

    // 0x141b78ac5: xor r11, rax
    r11 = t291;

    // 0x141b78ac8: imul r11, rax
    r11 = t292;

    // 0x141b78acc: mov rdx, r11
    rdx = v5298;

    // 0x141b78acf: shr rdx, 0x3c
    rdx = t293;

    // 0x141b78ad3: mov r15, r11
    r15 = v5298;

    // 0x141b78ad9: shr r15, cl
    r15 = t294;

    // 0x141b78adc: mov ecx, edx
    rcx = t295;

    // 0x141b78ade: shr r15, cl
    r15 = t296;

    // 0x141b78ae1: xor r15, r11
    r15 = t297;

    // 0x141b78ae4: imul r15, rax
    r15 = t298;

    // 0x141b78ae8: xor r15, rdi
    r15 = t299;

    // 0x141b78af5: xor r14, r15
    r14 = t300;

    // 0x141b78b02: mov r11, r8
    r11 = v4837;

    // 0x141b78b0c: xor r11, rax
    r11 = t301;

    // 0x141b78b0f: imul r11, rax
    r11 = t302;

    // 0x141b78b13: mov rdx, r11
    rdx = v5381;

    // 0x141b78b16: shr rdx, 0x3c
    rdx = t303;

    // 0x141b78b1a: mov r15, r11
    r15 = v5381;

    // 0x141b78b24: shr r15, cl
    r15 = t304;

    // 0x141b78b27: mov ecx, edx
    rcx = t305;

    // 0x141b78b29: shr r15, cl
    r15 = t306;

    // 0x141b78b2c: xor r15, r11
    r15 = t307;

    // 0x141b78b2f: imul r15, rax
    r15 = t308;

    // 0x141b78b33: xor r15, rdi
    r15 = t309;

    // 0x141b78b40: xor rax, r15
    rax = t310;

    // 0x141b78b43: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3158;

    // 0x141b78b47: add rsi, r13
    rsi = t311;

    // 0x141b78b4d: or rax, r14
    rax = t312;

    // 0x141b78b50: sete r11b
    r11 = t313;

    // 0x141b78b5e: xor r8, rax
    r8 = t314;

    // 0x141b78b61: imul r8, rax
    r8 = t315;

    // 0x141b78b65: mov rdx, r8
    rdx = v5481;

    // 0x141b78b68: shr rdx, 0x3c
    rdx = t316;

    // 0x141b78b6c: mov r15, r8
    r15 = v5481;

    // 0x141b78b72: shr r15, cl
    r15 = t317;

    // 0x141b78b75: mov ecx, edx
    rcx = t318;

    // 0x141b78b77: shr r15, cl
    r15 = t319;

    // 0x141b78b7a: xor r15, r8
    r15 = t320;

    // 0x141b78b7d: imul r15, rax
    r15 = t321;

    // 0x141b78b81: xor r15, rdi
    r15 = t322;

    // 0x141b78b96: sete cl
    rcx = t323;

    // 0x141b78b99: and ecx, r11d
    rcx = t324;

    // 0x141b78b9c: movzx eax, bl
    rax = t325;

    // 0x141b78b9f: or rcx, rax
    rcx = t326;

    // 0x141b78ba6: neg r13
    r13 = t327;

    // 0x141b78ba9: imul r13, rcx
    r13 = t328;

    // 0x141b78bad: add r13, rsi
    r13 = t329;

    // 0x141b78bba: mov r9, qword ptr [rbp - 0x48]
    r9 = v2818;

    // 0x141b78bde: imul rcx, qword ptr [rbp - 0x58]
    rcx = t330;

    // 0x141b78be3: add rcx, rax
    rcx = t331;

    // 0x141b78bf3: sub rax, rcx
    rax = t332;

    // 0x141b78c00: add rdx, rax
    rdx = t333;

    // 0x141b78c2d: imul rdi, r12
    rdi = t334;

    // 0x141b78c31: sub rax, rcx
    rax = t335;

    // 0x141b78c34: add rax, rdi
    rax = t336;

    // 0x141b78c37: imul rdx, qword ptr [rbp - 0x18]
    rdx = t337;

    // 0x141b78c3c: sub rax, rdx
    rax = t338;

    // 0x141b78c49: add rsi, rax
    rsi = t339;

    // 0x141b78c4c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x141b78c50: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x141b78c5e: add rcx, rax
    rcx = t340;

    // 0x141b78c61: add rcx, rdx
    rcx = t341;

    // 0x141b78c6e: add r12, rcx
    r12 = t342;

    // 0x141b78c71: imul rsi, qword ptr [rbp - 0x10]
    rsi = t343;

    // 0x141b78c76: add r12, rsi
    r12 = t344;

    // 0x141b78c79: mov rcx, qword ptr [rdi + 0xf0]
    rcx = v2406;

    // 0x141b78c8a: mov rdi, rcx
    rdi = v5805;

    // 0x141b78c8d: mov r14, rcx
    r14 = v5805;

    // 0x141b78c90: xor rdi, rax
    rdi = v5807;

    // 0x141b78c97: mov rsi, rdi
    rsi = v5820;

    // 0x141b78ca7: mov rbx, rdi
    rbx = v5820;

    // 0x141b78cc5: mov rax, r14
    rax = v5811;

    // 0x141b78cc8: xor rax, r11
    rax = v5881;

    // 0x141b78ccf: mov rsi, rax
    rsi = v5892;

    // 0x141b78cd6: mov r8, rax
    r8 = v5892;

    // 0x141b78cf0: mov r15, r14
    r15 = v5811;

    // 0x141b78cf3: xor r15, rax
    r15 = v5932;

    // 0x141b78cfa: mov rsi, r15
    rsi = v5943;

    // 0x141b78d01: mov rdi, r15
    rdi = v5943;

    // 0x141b78d19: mov rax, qword ptr [rbp - 0x20]
    rax = v2837;

    // 0x141b78d21: mov rsi, r8
    rsi = v5976;

    // 0x141b78d2e: mov rcx, rsi
    rcx = v5999;

    // 0x141b78d4d: mov r9, rcx
    r9 = v6050;

    // 0x141b78d83: mov rsi, r14
    rsi = v5811;

    // 0x141b78d86: xor rsi, rax
    rsi = v6106;

    // 0x141b78d8d: mov r11, rsi
    r11 = v6128;

    // 0x141b78d94: mov rdi, rsi
    rdi = v6128;

    // 0x141b78da9: or r15, r9
    r15 = v6104;

    // 0x141b78dd2: mov rsi, r14
    rsi = v5811;

    // 0x141b78dd5: xor rsi, r9
    rsi = v6215;

    // 0x141b78ddc: mov rdi, rsi
    rdi = v6226;

    // 0x141b78de3: mov r11, rsi
    r11 = v6226;

    // 0x141b78df0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x141b78df4: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141b78dfe: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141b78e09: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x141b78e17: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141b78e25: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x141b78e33: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x141b78e78: or rcx, rax
    rcx = v6402;

    // 0x141b78e7b: or rcx, r15
    rcx = v6404;

    // 0x141b78e7e: mov r11, rcx
    r11 = v6411;

    // 0x141b78e92: mov r12, qword ptr [rbp - 0x118]
    r12 = v4837;

    // 0x141b78e99: mov rsi, r12
    rsi = v6433;

    // 0x141b78e9c: xor rsi, rax
    rsi = t345;

    // 0x141b78e9f: imul rsi, rax
    rsi = t346;

    // 0x141b78ea3: mov rdx, rsi
    rdx = v6444;

    // 0x141b78ea6: shr rdx, 0x3c
    rdx = t347;

    // 0x141b78eaa: mov rdi, rsi
    rdi = v6444;

    // 0x141b78eb4: shr rdi, cl
    rdi = t348;

    // 0x141b78eb7: mov ecx, edx
    rcx = t349;

    // 0x141b78eb9: shr rdi, cl
    rdi = t350;

    // 0x141b78ebc: xor rdi, rsi
    rdi = t351;

    // 0x141b78ebf: imul rdi, rax
    rdi = t352;

    // 0x141b78ec3: xor rdi, qword ptr [rbp - 0x70]
    rdi = t353;

    // 0x141b78ed1: add r15, rdi
    r15 = t354;

    // 0x141b78ede: mov rdi, r12
    rdi = v6433;

    // 0x141b78ee1: xor rdi, rax
    rdi = t355;

    // 0x141b78ee4: imul rdi, rax
    rdi = t356;

    // 0x141b78ee8: mov rdx, rdi
    rdx = v6519;

    // 0x141b78eeb: shr rdx, 0x3c
    rdx = t357;

    // 0x141b78eef: mov r9, rdi
    r9 = v6519;

    // 0x141b78ef5: shr r9, cl
    r9 = t358;

    // 0x141b78ef8: mov ecx, edx
    rcx = t359;

    // 0x141b78efa: shr r9, cl
    r9 = t360;

    // 0x141b78efd: xor r9, rdi
    r9 = t361;

    // 0x141b78f00: imul r9, rax
    r9 = t362;

    // 0x141b78f04: xor r9, qword ptr [rbp - 0xb8]
    r9 = t363;

    // 0x141b78f15: add r13, r9
    r13 = t364;

    // 0x141b78f22: mov rdi, r12
    rdi = v6433;

    // 0x141b78f25: xor rdi, rax
    rdi = t365;

    // 0x141b78f28: imul rdi, rax
    rdi = t366;

    // 0x141b78f2c: mov rdx, rdi
    rdx = v6592;

    // 0x141b78f2f: shr rdx, 0x3c
    rdx = t367;

    // 0x141b78f33: mov r9, rdi
    r9 = v6592;

    // 0x141b78f39: shr r9, cl
    r9 = t368;

    // 0x141b78f3c: mov ecx, edx
    rcx = t369;

    // 0x141b78f3e: shr r9, cl
    r9 = t370;

    // 0x141b78f41: xor r9, rdi
    r9 = t371;

    // 0x141b78f44: imul r9, rax
    r9 = t372;

    // 0x141b78f48: xor r9, qword ptr [rbp - 0x40]
    r9 = t373;

    // 0x141b78f56: add r8, r9
    r8 = t374;

    // 0x141b78f63: mov r9, r12
    r9 = v6433;

    // 0x141b78f66: xor r9, rax
    r9 = t375;

    // 0x141b78f69: imul r9, rax
    r9 = t376;

    // 0x141b78f6d: mov rdx, r9
    rdx = v6665;

    // 0x141b78f70: shr rdx, 0x3c
    rdx = t377;

    // 0x141b78f74: mov rdi, r9
    rdi = v6665;

    // 0x141b78f7a: shr rdi, cl
    rdi = t378;

    // 0x141b78f7d: mov ecx, edx
    rcx = t379;

    // 0x141b78f7f: shr rdi, cl
    rdi = t380;

    // 0x141b78f82: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4663;

    // 0x141b78f86: and ecx, dword ptr [rbp - 0xa0]
    rcx = t381;

    // 0x141b78f8c: and ecx, dword ptr [rbp - 0x88]
    rcx = t382;

    // 0x141b78f92: mov rbx, rcx
    rbx = v6710;

    // 0x141b78f95: xor rdi, r9
    rdi = t383;

    // 0x141b78f98: imul rdi, rax
    rdi = t384;

    // 0x141b78f9c: xor rdi, qword ptr [rbp - 0x90]
    rdi = t385;

    // 0x141b78fa3: mov rcx, r10
    rcx = v6040;

    // 0x141b78fa6: imul rcx, r11
    rcx = v6737;

    // 0x141b78fb1: mov rax, qword ptr [rbp - 0x60]
    rax = v3271;

    // 0x141b78fb5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2837;

    // 0x141b78fbf: mov r10, qword ptr [rbp - 0x108]
    r10 = v6019;

    // 0x141b78fc9: add r15, r10
    r15 = t386;

    // 0x141b78fd7: mov rax, qword ptr [rbp - 0x58]
    rax = v3936;

    // 0x141b78fe1: sub r10, r15
    r10 = v6778;

    // 0x141b78fe4: add r13, r10
    r13 = t387;

    // 0x141b78ff2: mov rax, qword ptr [rbp - 0x18]
    rax = v3646;

    // 0x141b78ffc: sub r10, r13
    r10 = v6829;

    // 0x141b78fff: add r8, r10
    r8 = t388;

    // 0x141b7900d: mov rax, qword ptr [rbp - 0x10]
    rax = v4449;

    // 0x141b79013: sub r10, r8
    r10 = v6880;

    // 0x141b79027: mov r15, rax
    r15 = v6913;

    // 0x141b7902a: add rdi, r10
    rdi = t389;

    // 0x141b7902d: sub rdi, rcx
    rdi = v6944;

    // 0x141b79030: mov rsi, rcx
    rsi = v6938;

    // 0x141b7903d: add r13, rdi
    r13 = t390;

    // 0x141b79040: mov rax, qword ptr [rbp - 0x38]
    rax = v5030;

    // 0x141b79044: and eax, dword ptr [rbp - 0x80]
    rax = t391;

    // 0x141b79047: and eax, dword ptr [rbp - 0xdc]
    rax = t392;

    // 0x141b7904d: mov r11, rax
    r11 = v6983;

    // 0x141b7905a: mov rcx, r12
    rcx = v6433;

    // 0x141b7905d: xor rcx, rax
    rcx = t393;

    // 0x141b79060: imul rcx, rax
    rcx = t394;

    // 0x141b79064: mov rdx, rcx
    rdx = v7003;

    // 0x141b79067: shr rdx, 0x3c
    rdx = t395;

    // 0x141b7906b: mov rdi, rcx
    rdi = v7003;

    // 0x141b7906e: mov r9, rcx
    r9 = v7003;

    // 0x141b79074: shr rdi, cl
    rdi = t396;

    // 0x141b79077: mov ecx, edx
    rcx = t397;

    // 0x141b79079: shr rdi, cl
    rdi = t398;

    // 0x141b7907c: xor rdi, r9
    rdi = t399;

    // 0x141b7907f: imul rdi, rax
    rdi = t400;

    // 0x141b79083: xor rdi, qword ptr [rbp - 0x98]
    rdi = t401;

    // 0x141b79099: add rdi, r10
    rdi = t402;

    // 0x141b790a0: sub rdi, rsi
    rdi = v7090;

    // 0x141b790a3: sub rdi, r13
    rdi = v7109;

    // 0x141b790b0: add r9, rdi
    r9 = t403;

    // 0x141b790c9: sub r10, rax
    r10 = v6920;

    // 0x141b790cc: sub r10, r9
    r10 = v7170;

    // 0x141b790dc: mov rsi, rax
    rsi = v7188;

    // 0x141b790e9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5811;

    // 0x141b790ed: mov r10, rbx
    r10 = v7200;

    // 0x141b790f0: xor r10, rdi
    r10 = v7198;

    // 0x141b790f7: mov rdx, r10
    rdx = v7211;

    // 0x141b790fe: mov r15, r10
    r15 = v7211;

    // 0x141b7911d: mov r10, rbx
    r10 = v7200;

    // 0x141b79120: xor r10, rax
    r10 = v7255;

    // 0x141b79127: mov rdx, r10
    rdx = v7266;

    // 0x141b7912e: mov r11, r10
    r11 = v7266;

    // 0x141b79143: mov rax, qword ptr [rbp - 0x30]
    rax = v5559;

    // 0x141b79147: mov r8, qword ptr [rbp - 0x20]
    r8 = v2837;

    // 0x141b7917b: mov rdx, rbx
    rdx = v7200;

    // 0x141b7917e: xor rdx, rsi
    rdx = v7373;

    // 0x141b79185: mov rax, rdx
    rax = v7384;

    // 0x141b7918c: mov r11, rdx
    r11 = v7384;

    // 0x141b791c4: mov rdx, rbx
    rdx = v7200;

    // 0x141b791c7: xor rdx, rsi
    rdx = v7461;

    // 0x141b791ce: mov rax, rdx
    rax = v7472;

    // 0x141b791d5: mov r11, rdx
    r11 = v7472;

    // 0x141b79207: mov rdi, rax
    rdi = v7544;

    // 0x141b79218: xor rbx, rax
    rbx = v7564;

    // 0x141b7921f: mov rdx, rbx
    rdx = v7573;

    // 0x141b79226: mov r10, rbx
    r10 = v7573;

    // 0x141b79245: mov rax, r10
    rax = v7617;

    // 0x141b79248: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5999;

    // 0x141b79252: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6739;

    // 0x141b7925c: mov r8, qword ptr [rbp - 0x90]
    r8 = v6794;

    // 0x141b79263: sub rax, r8
    rax = v7649;

    // 0x141b79266: mov r10, qword ptr [rbp - 0x88]
    r10 = v6845;

    // 0x141b7926d: sub rax, r10
    rax = v7659;

    // 0x141b79270: mov r11, qword ptr [rbp - 0x110]
    r11 = v6896;

    // 0x141b79277: sub rax, r11
    rax = v7669;

    // 0x141b7927a: sub rax, qword ptr [rbp - 0x40]
    rax = v7679;

    // 0x141b7927e: sub rax, r13
    rax = v7687;

    // 0x141b79281: sub rax, r9
    rax = v7695;

    // 0x141b79284: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7332;

    // 0x141b79288: sub rax, rbx
    rax = v7703;

    // 0x141b79298: mov rax, qword ptr [rbp - 0x100]
    rax = v6261;

    // 0x141b792a9: add rsi, r8
    rsi = v7752;

    // 0x141b792ac: add rsi, r10
    rsi = v7760;

    // 0x141b792af: add rsi, r11
    rsi = v7768;

    // 0x141b792b2: add rsi, qword ptr [rbp - 0x98]
    rsi = v7776;

    // 0x141b792b9: add rsi, r9
    rsi = v7784;

    // 0x141b792bc: add rsi, rbx
    rsi = v7792;

    // 0x141b792d0: add rax, rcx
    rax = v7810;

    // 0x141b792e1: mov r14, qword ptr [rbp - 0x48]
    r14 = v2818;

    // 0x141b792f5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6050;

    // 0x141b792fc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2792;

    // 0x141b79312: mov rax, rsi
    rax = v7872;

    // 0x141b79315: sub rax, rdi
    rax = t404;

    // 0x141b79318: add r8, rax
    r8 = t405;

    // 0x141b7932d: add rdx, rax
    rdx = t406;

    // 0x141b79330: sub rdx, r8
    rdx = v7907;

    // 0x141b7933d: add r9, rdx
    r9 = t407;

    // 0x141b7934e: add rcx, rdi
    rcx = v7864;

    // 0x141b79351: imul rdi, rdx
    rdi = t408;

    // 0x141b79355: sub rsi, r8
    rsi = v7872;

    // 0x141b79358: add rsi, rdi
    rsi = v7947;

    // 0x141b79360: mov r12, qword ptr [rbp - 0xe8]
    r12 = v6287;

    // 0x141b79367: lea r10, [rax + r12]
    r10 = t409;

    // 0x141b7936b: sub r10, r8
    r10 = v7973;

    // 0x141b7936e: sub r10, r9
    r10 = v7975;

    // 0x141b79371: mov rdx, r10
    rdx = v7983;

    // 0x141b79374: mov r13, qword ptr [rbp - 0x18]
    r13 = v6862;

    // 0x141b7937c: sub rsi, r9
    rsi = v7959;

    // 0x141b7937f: sub rsi, rdx
    rsi = v7999;

    // 0x141b79382: mov r11, rsi
    r11 = v8007;

    // 0x141b79385: mov r15, qword ptr [rbp - 0x10]
    r15 = v6942;

    // 0x141b7938d: sub r10, rdx
    r10 = v7983;

    // 0x141b79390: sub r10, r11
    r10 = v8023;

    // 0x141b793b7: imul rbx, qword ptr [rbp - 0xf8]
    rbx = t410;

    // 0x141b793bf: add r14, rbx
    r14 = t411;

    // 0x141b793c2: add rcx, r8
    rcx = v7939;

    // 0x141b793c5: add rax, r14
    rax = t412;

    // 0x141b793c8: sub rax, r8
    rax = v8080;

    // 0x141b793cb: add rcx, r9
    rcx = v8072;

    // 0x141b793ce: sub rax, r9
    rax = v8088;

    // 0x141b793d1: add rcx, rdx
    rcx = v8096;

    // 0x141b793d4: sub rax, rdx
    rax = v8104;

    // 0x141b793d7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7068;

    // 0x141b793df: sub rax, r11
    rax = v8120;

    // 0x141b793e6: sub rax, r10
    rax = v8134;

    // 0x141b793e9: add rcx, rdx
    rcx = v8112;

    // 0x141b793ec: sub rsi, rdx
    rsi = v8007;

    // 0x141b793f4: add rcx, rax
    rcx = v8152;

    // 0x141b793f7: sub rsi, rax
    rsi = v8160;

    // 0x141b793fa: mov rax, qword ptr [rbp - 0x30]
    rax = v7314;

    // 0x141b793fe: or rax, qword ptr [rbp - 0x70]
    rax = v7544;

    // 0x141b7940a: add rsi, rcx
    rsi = v8172;

    // 0x141b7940d: mov rax, r12
    rax = v7971;

    // 0x141b79410: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6274;

    // 0x141b79417: sub rax, rdi
    rax = t413;

    // 0x141b7941f: add rdi, rax
    rdi = v8222;

    // 0x141b79422: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5811;

    // 0x141b79426: sub rcx, rdi
    rcx = t414;

    // 0x141b79429: mov r12, qword ptr [rbp - 0x58]
    r12 = v6811;

    // 0x141b7943b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2818;

    // 0x141b79442: sub r8, rdi
    r8 = t415;

    // 0x141b79445: sub r8, rcx
    r8 = v8271;

    // 0x141b79452: add rdx, r8
    rdx = t416;

    // 0x141b79459: add rax, rcx
    rax = v8256;

    // 0x141b7945c: add rax, rdx
    rax = v8297;

    // 0x141b79462: mov r8, rax
    r8 = v8317;

    // 0x141b79476: mov r15, r10
    r15 = v8262;

    // 0x141b79479: sub r9, rdi
    r9 = t417;

    // 0x141b7947c: sub r9, rcx
    r9 = v8342;

    // 0x141b7947f: sub r9, rdx
    r9 = v8350;

    // 0x141b79482: sub r9, r8
    r9 = v8358;

    // 0x141b7948f: add r10, r9
    r10 = t418;

    // 0x141b7949f: sub r11, rdi
    r11 = t419;

    // 0x141b794a2: lea r9, [rdi + rcx]
    r9 = v8236;

    // 0x141b794a6: sub r11, rcx
    r11 = v8393;

    // 0x141b794a9: add r9, rdx
    r9 = v8401;

    // 0x141b794ac: sub r11, rdx
    r11 = v8403;

    // 0x141b794b3: mov rdi, rbx
    rdi = v8128;

    // 0x141b794b6: sub r11, r8
    r11 = v8419;

    // 0x141b794bd: sub r11, r10
    r11 = v8433;

    // 0x141b794ca: add rdx, r11
    rdx = t420;

    // 0x141b794cd: add r9, rcx
    r9 = v8411;

    // 0x141b794d0: sub rax, rcx
    rax = v8317;

    // 0x141b794d3: mov r15, qword ptr [rbp - 0x38]
    r15 = v7135;

    // 0x141b794db: add r9, rdx
    r9 = v8461;

    // 0x141b794de: sub rax, rdx
    rax = v8469;

    // 0x141b794e6: add rax, r9
    rax = v8483;

    // 0x141b794f7: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2805;

    // 0x141b79504: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6195;

    // 0x141b79512: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x141b79516: mov r11, qword ptr [rbp - 0x20]
    r11 = v7822;

    // 0x141b79528: mov rax, qword ptr [rbp - 0xd0]
    rax = v6387;

    // 0x141b79538: mov rdx, rax
    rdx = v8578;

    // 0x141b7954d: add r10, r8
    r10 = v8517;

    // 0x141b79570: add rax, rdx
    rax = v8622;

    // 0x141b79573: add r13, rdx
    r13 = v8628;

    // 0x141b79576: mov rcx, rax
    rcx = v8632;

    // 0x141b79581: add r10, rcx
    r10 = v8608;

    // 0x141b79584: sub r13, rcx
    r13 = v8640;

    // 0x141b79587: sub rax, rcx
    rax = v8632;

    // 0x141b7958a: mov r11, r12
    r11 = v8254;

    // 0x141b7958d: mov r9, r12
    r9 = v8254;

    // 0x141b79590: or r11, qword ptr [rbp - 0x18]
    r11 = v6862;

    // 0x141b79594: mov r8, qword ptr [rbp - 0x28]
    r8 = v5811;

    // 0x141b79598: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6300;

    // 0x141b7959f: sub r8, rdx
    r8 = t421;

    // 0x141b795a2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6758;

    // 0x141b795a6: mov rcx, rsi
    rcx = v8701;

    // 0x141b795ad: mov rbx, r8
    rbx = v8693;

    // 0x141b795b0: mov r12, r14
    r12 = v8064;

    // 0x141b795b3: sub r12, rdx
    r12 = t422;

    // 0x141b795b6: mov r8, rdx
    r8 = v8691;

    // 0x141b795b9: sub r12, rcx
    r12 = v8713;

    // 0x141b795c0: or r11, rsi
    r11 = v8701;

    // 0x141b795c7: mov rdx, r13
    rdx = v8662;

    // 0x141b795ce: add r10, rdx
    r10 = v8654;

    // 0x141b795d1: sub rax, rdx
    rax = v8670;

    // 0x141b795d4: sub r13, rdx
    r13 = v8662;

    // 0x141b795d7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6942;

    // 0x141b795df: add r10, rax
    r10 = v8759;

    // 0x141b795e2: sub r13, rax
    r13 = v8775;

    // 0x141b795e5: add r12, rcx
    r12 = v8705;

    // 0x141b795e8: add r8, r12
    r8 = v8721;

    // 0x141b795f2: sub rbx, r12
    rbx = v8709;

    // 0x141b795f8: mov rcx, r12
    rcx = v8840;

    // 0x141b79606: mov rax, rdi
    rax = v8431;

    // 0x141b79609: or rax, r15
    rax = v8477;

    // 0x141b7960c: mov r15, rbx
    r15 = v8832;

    // 0x141b7960f: sub r15, rcx
    r15 = v8874;

    // 0x141b79620: imul rdi, qword ptr [rbp - 0xf0]
    rdi = v8888;

    // 0x141b79640: sub rdi, rax
    rdi = v8890;

    // 0x141b7965b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6326;

    // 0x141b79662: sub r14, rcx
    r14 = t423;

    // 0x141b79665: mov rdx, rsi
    rdx = v8701;

    // 0x141b7966c: lea r8, [rdx + rcx]
    r8 = v8952;

    // 0x141b79670: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6287;

    // 0x141b79677: sub r11, r8
    r11 = t424;

    // 0x141b7967e: add rdx, r9
    rdx = v8980;

    // 0x141b79681: mov rax, qword ptr [rbp - 0x28]
    rax = v5811;

    // 0x141b79685: sub rax, rdx
    rax = v8992;

    // 0x141b79688: sub rax, rcx
    rax = t425;

    // 0x141b79690: add r9, rax
    r9 = v9010;

    // 0x141b79693: add rax, rdx
    rax = v8984;

    // 0x141b79696: sub r14, rax
    r14 = v8954;

    // 0x141b7969c: mov rdx, rax
    rdx = v9038;

    // 0x141b7969f: mov rcx, rax
    rcx = v9038;

    // 0x141b796a7: sub r14, rdx
    r14 = v9030;

    // 0x141b796aa: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7068;

    // 0x141b796b2: sub r11, r9
    r11 = v8972;

    // 0x141b796b5: sub r11, rdx
    r11 = v9068;

    // 0x141b796b8: add rdx, r14
    rdx = v9064;

    // 0x141b796bb: sub r11, r14
    r11 = v9076;

    // 0x141b796be: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8850;

    // 0x141b796c5: sub r12, rbx
    r12 = v8840;

    // 0x141b796c8: sub r12, r15
    r12 = v9102;

    // 0x141b796cb: mov r14, qword ptr [rbp - 0x68]
    r14 = v8190;

    // 0x141b796d3: mov rax, qword ptr [rbp - 0x38]
    rax = v7135;

    // 0x141b796db: sub rcx, rdx
    rcx = v9048;

    // 0x141b796de: sub rcx, r11
    rcx = v9130;

    // 0x141b796e5: or r14, rax
    r14 = v9124;

    // 0x141b796e8: or r14, rsi
    r14 = v9062;

    // 0x141b796ef: add r13, r10
    r13 = v8789;

    // 0x141b796f2: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x141b796fd: mov rax, qword ptr [rbp - 0xd8]
    rax = v8813;

    // 0x141b79704: add rax, rbx
    rax = v9189;

    // 0x141b79707: add rax, r15
    rax = v9191;

    // 0x141b7970a: add r12, rax
    r12 = v9199;

    // 0x141b79722: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6313;

    // 0x141b79729: imul rbx, r12
    rbx = t426;

    // 0x141b7972d: mov rax, qword ptr [rbp - 0xd0]
    rax = v8578;

    // 0x141b79746: add r15, rbx
    r15 = v9232;

    // 0x141b79757: imul rsi, r12
    rsi = t427;

    // 0x141b79765: imul rbx, r12
    rbx = t428;

    // 0x141b79769: add rsi, rax
    rsi = v9262;

    // 0x141b7976c: add rbx, rax
    rbx = v9268;

    // 0x141b7976f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6050;

    // 0x141b7977a: add r15, r12
    r15 = v9248;

    // 0x141b7977d: sub rbx, r12
    rbx = v9280;

    // 0x141b79780: sub rsi, r12
    rsi = v9272;

    // 0x141b79783: mov rax, qword ptr [rbp - 0x48]
    rax = v8735;

    // 0x141b7978b: add r15, rax
    r15 = v9294;

    // 0x141b7978e: sub rsi, rax
    rsi = v9310;

    // 0x141b79791: sub rbx, rax
    rbx = v9302;

    // 0x141b79794: mov r12, qword ptr [rbp - 0x10]
    r12 = v6942;

    // 0x141b7979c: add r15, rsi
    r15 = v9324;

    // 0x141b7979f: sub rbx, rsi
    rbx = v9340;

    // 0x141b797a6: add rbx, r15
    rbx = v9354;

    // 0x141b797b0: add r8, r9
    r8 = v8968;

    // 0x141b797b3: add r8, rdx
    r8 = v9393;

    // 0x141b797b6: add r8, r11
    r8 = v9401;

    // 0x141b797b9: add rcx, r8
    rcx = v9409;

    // 0x141b797c3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v8937;

    // 0x141b797ca: sub rdi, r13
    rdi = v8919;

    // 0x141b797e9: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6411;

    // 0x141b797f0: mov rdx, r9
    rdx = v9462;

    // 0x141b797f3: imul rdx, rax
    rdx = v9460;

    // 0x141b797f7: sub rdi, rsi
    rdi = v9438;

    // 0x141b797fd: mov rcx, r12
    rcx = v9348;

    // 0x141b79804: or rcx, r9
    rcx = v9462;

    // 0x141b79811: imul r9, rcx
    r9 = v9499;

    // 0x141b79822: mov r14, qword ptr [rbp - 0x100]
    r14 = v6261;

    // 0x141b79829: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7617;

    // 0x141b79836: mov r8, qword ptr [rbp - 0x30]
    r8 = v7314;

    // 0x141b7983e: sub rbx, r11
    rbx = v9527;

    // 0x141b79858: imul rbx, rcx
    rbx = v9559;

    // 0x141b7985c: add r11, rbx
    r11 = v9561;

    // 0x141b7986c: mov r15, qword ptr [rbp - 0x70]
    r15 = v7544;

    // 0x141b79874: add rbx, r9
    rbx = v9575;

    // 0x141b79888: imul r9, rcx
    r9 = v9608;

    // 0x141b798a3: imul r9, rcx
    r9 = v9624;

    // 0x141b798b8: add rbx, r11
    rbx = v9632;

    // 0x141b798c2: mov r11, qword ptr [rbp - 0x108]
    r11 = v6019;

    // 0x141b798d9: imul r9, rcx
    r9 = v9675;

    // 0x141b79902: add r11, rcx
    r11 = v9715;

    // 0x141b79927: add rcx, r9
    rcx = v9748;

    // 0x141b79931: sub rdi, rax
    rdi = v9470;

    // 0x141b79946: sub rdi, rcx
    rdi = v9781;

    // 0x141b7995b: sub rdi, r9
    rdi = v9803;

    // 0x141b7996f: sub rdi, r11
    rdi = v9825;

    // 0x141b7998a: add rdx, qword ptr [rbp - 0xb0]
    rdx = v9869;

    // 0x141b79991: add rdx, r13
    rdx = v9877;

    // 0x141b79994: add rdx, rsi
    rdx = v9885;

    // 0x141b79997: add rdx, rax
    rdx = v9893;

    // 0x141b7999a: add rdx, rcx
    rdx = v9901;

    // 0x141b7999d: add rdx, r9
    rdx = v9909;

    // 0x141b799a0: add rdx, r11
    rdx = v9917;

    // 0x141b799a3: add rdx, rbx
    rdx = v9925;

    // 0x141b799b7: mov r12, r10
    r12 = v9176;

    // 0x141b799c1: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v9974;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v9374;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v9762;

    // 0x1418a23a5: mov rax, rcx
    rax = v9996;

    // 0x1418a23a8: and rax, r10
    rax = t429;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t430;

    // 0x1418a23af: and rdx, r10
    rdx = t431;

    // 0x1418a23b2: mov r13, rcx
    r13 = v9996;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t432;

    // 0x1418a23bc: mov esi, r13d
    rsi = t433;

    // 0x1418a23bf: adc esi, 0
    rsi = t434;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t435;

    // 0x1418a23c6: or rsi, rdx
    rsi = t436;

    // 0x1418a23d6: seta dl
    rdx = t437;

    // 0x1418a240c: mov rdx, r9
    rdx = v10131;

    // 0x1418a240f: sub rdx, rsi
    rdx = t438;

    // 0x1418a2433: imul rdx, rdi
    rdx = t439;

    // 0x1418a243e: mov r11, rdx
    r11 = v10177;

    // 0x1418a2441: shr r11, 0x25
    r11 = t440;

    // 0x1418a2445: add rdx, 0x14
    rdx = t441;

    // 0x1418a2449: and rdx, r10
    rdx = t442;

    // 0x1418a2450: adc r11d, 0
    r11 = t443;

    // 0x1418a2454: shl r11, 0x25
    r11 = t444;

    // 0x1418a2458: or r11, rdx
    r11 = t445;

    // 0x1418a245b: mov rdx, r9
    rdx = v10131;

    // 0x1418a245e: sub rdx, r11
    rdx = t446;

    // 0x1418a2469: add rcx, 0x38
    rcx = t447;

    // 0x1418a246d: and rcx, r10
    rcx = t448;

    // 0x1418a2474: adc r13d, 0
    r13 = t449;

    // 0x1418a2478: shl r13, 0x25
    r13 = t450;

    // 0x1418a247c: or r13, rcx
    r13 = t451;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v10131;

    // 0x1418a249a: mov rdx, rcx
    rdx = v10331;

    // 0x1418a24b4: add r14, r8
    r14 = v10363;

    // 0x1418a24e9: add r8, rdx
    r8 = v10421;

    // 0x1418a24f3: mov rcx, r9
    rcx = v10131;

    // 0x1418a24f6: sub rcx, r13
    rcx = t452;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v9168;

    // 0x1418a2525: mov rdx, r8
    rdx = v10499;

    // 0x1418a2574: mov rdi, rax
    rdi = v10618;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v9727;

    // 0x1418a258d: mov r12, r14
    r12 = v10628;

    // 0x1418a2597: mov rdx, r12
    rdx = v10652;

    // 0x1418a25a5: mov r15, r12
    r15 = v10652;

    // 0x1418a25c6: mov rdx, r14
    rdx = v10628;

    // 0x1418a25d0: mov r8, rdx
    r8 = v10732;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v10732;

    // 0x1418a25fd: mov r8, r14
    r8 = v10628;

    // 0x1418a2607: mov rdx, r8
    rdx = v10798;

    // 0x1418a260e: mov r9, r8
    r9 = v10798;

    // 0x1418a2663: mov rdx, r14
    rdx = v10628;

    // 0x1418a266d: mov r8, rdx
    r8 = v10928;

    // 0x1418a2674: mov r9, rdx
    r9 = v10928;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9959;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v8539;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v8212;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v8503;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v9207;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v2406;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v9417;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v9589;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v9644;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10143;

    // 0x1418a2714: mov rdx, r14
    rdx = v11128;

    // 0x1418a271b: mov r8, r14
    r8 = v11128;

    // 0x1418a275d: mov rsi, r10
    rsi = v11054;

    // 0x1418a2760: mov r15, r10
    r15 = v11054;

    // 0x1418a276a: mov rdx, r15
    rdx = v11237;

    // 0x1418a2771: mov r10, r15
    r10 = v11237;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10257;

    // 0x1418a2797: mov r8, rsi
    r8 = v11226;

    // 0x1418a279a: mov r12, rsi
    r12 = v11226;

    // 0x1418a27a4: mov rdx, r8
    rdx = v11298;

    // 0x1418a27ab: mov rsi, r8
    rsi = v11298;

    // 0x1418a27d3: mov r8, r12
    r8 = v11289;

    // 0x1418a27dd: mov rdx, r8
    rdx = v11371;

    // 0x1418a27e4: mov r9, r8
    r9 = v11371;

    // 0x1418a27fe: mov r14, rcx
    r14 = v11406;

    // 0x1418a2835: mov r8, r12
    r8 = v11289;

    // 0x1418a283f: mov rdx, r8
    rdx = v11484;

    // 0x1418a2846: mov r9, r8
    r9 = v11484;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v10862;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v10011;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v10469;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v11015;

    // 0x1418a28b9: mov r8, r10
    r8 = v11638;

    // 0x1418a28bc: xor r8, rsi
    r8 = v11636;

    // 0x1418a28c3: mov rdx, r8
    rdx = v11649;

    // 0x1418a28d1: mov rdi, r8
    rdi = v11649;

    // 0x1418a28ef: mov r9, r10
    r9 = v11638;

    // 0x1418a28f2: xor r9, r8
    r9 = v11710;

    // 0x1418a28f9: mov rdx, r9
    rdx = v11721;

    // 0x1418a2900: mov rsi, r9
    rsi = v11721;

    // 0x1418a292e: mov r8, r10
    r8 = v11638;

    // 0x1418a2931: mov r11, r10
    r11 = v11638;

    // 0x1418a2934: xor r8, rdi
    r8 = v11781;

    // 0x1418a293b: mov rdx, r8
    rdx = v11794;

    // 0x1418a2942: mov r10, r8
    r10 = v11794;

    // 0x1418a297c: mov r13, r14
    r13 = v11598;

    // 0x1418a297f: sub rdi, r14
    rdi = v11876;

    // 0x1418a2982: imul rdi, rdx
    rdi = v11880;

    // 0x1418a2997: mov r10, r11
    r10 = v11785;

    // 0x1418a299a: mov r14, r11
    r14 = v11785;

    // 0x1418a299d: xor r10, r9
    r10 = v11901;

    // 0x1418a29a4: mov rdx, r10
    rdx = v11914;

    // 0x1418a29ab: mov r11, r10
    r11 = v11914;

    // 0x1418a29d7: mov r10, rdx
    r10 = v11989;

    // 0x1418a29e7: mov r9, r14
    r9 = v11905;

    // 0x1418a29ea: xor r9, r8
    r9 = v11995;

    // 0x1418a29f1: mov rdx, r9
    rdx = v12006;

    // 0x1418a29f8: mov r11, r9
    r11 = v12006;

    // 0x1418a2a1d: add rdi, r13
    rdi = v11888;

    // 0x1418a2a20: mov rax, r11
    rax = v12068;

    // 0x1418a2a37: mov r10, rcx
    r10 = v12114;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v10989;

    // 0x1418a2a48: mov r9, r14
    r9 = v12122;

    // 0x1418a2a4b: xor r9, r8
    r9 = t453;

    // 0x1418a2a4e: imul r9, r8
    r9 = t454;

    // 0x1418a2a52: mov rdx, r9
    rdx = v12133;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t455;

    // 0x1418a2a60: mov rsi, r9
    rsi = v12133;

    // 0x1418a2a65: shr rsi, cl
    rsi = t456;

    // 0x1418a2a68: mov ecx, edx
    rcx = t457;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t458;

    // 0x1418a2a6d: add r10, rdi
    r10 = v12086;

    // 0x1418a2a70: mov r11, r10
    r11 = v12184;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v12122;

    // 0x1418a2a80: xor rbx, r10
    rbx = t459;

    // 0x1418a2a83: imul rbx, r10
    rbx = t460;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v12205;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t461;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v12205;

    // 0x1418a2a93: shr rdi, cl
    rdi = t462;

    // 0x1418a2a96: mov ecx, edx
    rcx = t463;

    // 0x1418a2a98: shr rdi, cl
    rdi = t464;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t465;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t466;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t467;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t468;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t469;

    // 0x1418a2ab6: mov r9, r14
    r9 = v12122;

    // 0x1418a2ab9: xor r9, r8
    r9 = t470;

    // 0x1418a2abc: imul r9, r8
    r9 = t471;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v12279;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t472;

    // 0x1418a2ac7: mov r10, r9
    r10 = v12279;

    // 0x1418a2acc: shr r10, cl
    r10 = t473;

    // 0x1418a2acf: mov ecx, edx
    rcx = t474;

    // 0x1418a2ad1: shr r10, cl
    r10 = t475;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t476;

    // 0x1418a2ae1: xor r10, r9
    r10 = t477;

    // 0x1418a2ae4: imul r10, r8
    r10 = t478;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t479;

    // 0x1418a2af5: xor rdx, r10
    rdx = t480;

    // 0x1418a2af8: mov r8, rdx
    r8 = v12342;

    // 0x1418a2afb: mov rsi, r15
    rsi = v11611;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t481;

    // 0x1418a2b1c: mov r15, r11
    r15 = v12192;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v12379;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v12402;

    // 0x1418a2b31: or r8, rcx
    r8 = t482;

    // 0x1418a2b3b: sete bl
    rbx = t483;

    // 0x1418a2b48: mov r8, r14
    r8 = v12122;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t484;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t485;

    // 0x1418a2b52: mov rdx, r8
    rdx = v12450;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t486;

    // 0x1418a2b59: mov r9, r8
    r9 = v12450;

    // 0x1418a2b5e: shr r9, cl
    r9 = t487;

    // 0x1418a2b61: mov ecx, edx
    rcx = t488;

    // 0x1418a2b63: shr r9, cl
    r9 = t489;

    // 0x1418a2b66: xor r9, r8
    r9 = t490;

    // 0x1418a2b69: imul r9, rsi
    r9 = t491;

    // 0x1418a2b6d: and bl, r10b
    rbx = t492;

    // 0x1418a2b70: xor r9, rdi
    r9 = t493;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t494;

    // 0x1418a2b89: sete cl
    rcx = t495;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v12536;

    // 0x1418a2b99: mov r8, r14
    r8 = v12122;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t496;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t497;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v12551;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t498;

    // 0x1418a2baa: mov r11, r8
    r11 = v12551;

    // 0x1418a2baf: shr r11, cl
    r11 = t499;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t500;

    // 0x1418a2bb4: shr r11, cl
    r11 = t501;

    // 0x1418a2bb7: movzx eax, bl
    rax = t502;

    // 0x1418a2bba: and r9d, eax
    r9 = t503;

    // 0x1418a2bbd: mov r10, r9
    r10 = v12590;

    // 0x1418a2bc4: xor r11, r8
    r11 = t504;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t505;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t506;

    // 0x1418a2bd5: mov rax, r11
    rax = v12621;

    // 0x1418a2bd8: sub rax, r15
    rax = t507;

    // 0x1418a2bdb: mov r14, r15
    r14 = v12387;

    // 0x1418a2be2: sub rax, r13
    rax = t508;

    // 0x1418a2bef: add r13, rax
    r13 = t509;

    // 0x1418a2bfc: mov r11, r12
    r11 = v11289;

    // 0x1418a2bff: mov r8, r12
    r8 = v11289;

    // 0x1418a2c09: mov rdx, r8
    rdx = v12693;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v10011;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v12693;

    // 0x1418a2c39: mov r8, r12
    r8 = v11289;

    // 0x1418a2c43: mov rdx, r8
    rdx = v12767;

    // 0x1418a2c4a: mov r9, r8
    r9 = v12767;

    // 0x1418a2c78: mov rdi, r12
    rdi = v11289;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v12838;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v12838;

    // 0x1418a2cad: imul r13, r10
    r13 = t510;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t511;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t512;

    // 0x1418a2cb8: and dl, r15b
    rdx = t513;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12402;

    // 0x1418a2cbf: add rsi, r13
    rsi = t514;

    // 0x1418a2cc2: add rsi, r14
    rsi = t515;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t516;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v12988;

    // 0x1418a2d02: mov r15, r12
    r15 = v12988;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10371;

    // 0x1418a2d56: mov r8, r11
    r8 = v13080;

    // 0x1418a2d5d: mov r12, r11
    r12 = v13080;

    // 0x1418a2d7b: mov rax, r12
    rax = v13133;

    // 0x1418a2d86: sub rax, r13
    rax = t517;

    // 0x1418a2d89: sub rax, rdi
    rax = v13158;

    // 0x1418a2d96: add rcx, rax
    rcx = t518;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t519;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v13184;

    // 0x1418a2daa: add rax, rsi
    rax = t520;

    // 0x1418a2db1: add rax, rcx
    rax = v13202;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v10011;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v13067;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v10976;

    // 0x1418a2ddb: sub rax, rsi
    rax = v13270;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v12942;

    // 0x1418a2e00: or r9, r14
    r9 = v13115;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v12590;

    // 0x1418a2e07: imul rax, r9
    rax = t521;

    // 0x1418a2e0b: add rax, rsi
    rax = v13338;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v10989;

    // 0x1418a2e16: sub rax, rdx
    rax = t522;

    // 0x1418a2e23: add rsi, rax
    rsi = t523;

    // 0x1418a2e33: imul rsi, r9
    rsi = t524;

    // 0x1418a2e37: add r13, rsi
    r13 = t525;

    // 0x1418a2e3a: or r14, r8
    r14 = v13291;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v12518;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t526;

    // 0x1418a2e4b: setne bl
    rbx = t527;

    // 0x1418a2e4e: or bl, dil
    rbx = t527;

    // 0x1418a2e51: and bl, r10b
    rbx = t528;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t529;

    // 0x1418a2e58: or r8, r14
    r8 = v13437;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t530;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t531;

    // 0x1418a2e78: mov rsi, r15
    rsi = v13067;

    // 0x1418a2e9d: or r15, rsi
    r15 = v13509;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v11002;

    // 0x1418a2ea4: sub rax, r15
    rax = v13523;

    // 0x1418a2ea7: imul rax, r9
    rax = t532;

    // 0x1418a2eab: add rax, r15
    rax = v13533;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v11289;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v11015;

    // 0x1418a2ed9: add r15, r14
    r15 = v13560;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v11537;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v10440;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v11460;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11099;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v13615;

    // 0x1418a2f22: or rcx, rax
    rcx = v13622;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v11863;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v13636;

    // 0x1418a2f31: or rcx, rax
    rcx = v13629;

    // 0x1418a2f34: mov rax, r15
    rax = v13572;

    // 0x1418a2f37: imul rcx, r15
    rcx = v13572;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11272;

    // 0x1418a2f45: add rbx, r14
    rbx = v13669;

    // 0x1418a2f50: sub rax, rbx
    rax = v13691;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v12590;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v13707;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v11041;

    // 0x1418a2f6a: add rsi, r14
    rsi = v13722;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v13726;

    // 0x1418a2f73: add rcx, rbx
    rcx = v13687;

    // 0x1418a2f76: sub rsi, rax
    rsi = v13742;

    // 0x1418a2f79: add rcx, rax
    rcx = v13716;

    // 0x1418a2f81: add rcx, rsi
    rcx = v13774;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t533;

    // 0x1418a2f96: imul rsi, r8
    rsi = t534;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t535;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v11028;

    // 0x1418a2fa8: sub rax, rdi
    rax = v13804;

    // 0x1418a2fab: imul rax, r9
    rax = t536;

    // 0x1418a2faf: add rax, rdi
    rax = v13814;

    // 0x1418a2fc3: mov r9, r10
    r9 = v13720;

    // 0x1418a2fc6: mov r15, r10
    r15 = v13720;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v10555;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v10581;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v10702;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v9959;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v13214;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v13342;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13537;

    // 0x1418a3069: mov rdx, rcx
    rdx = v14064;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v11578;

    // 0x1418a307a: add rdx, rsi
    rdx = v14057;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v10963;

    // 0x1418a3081: mov rsi, r8
    rsi = v14090;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t537;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v13638;

    // 0x1418a309f: imul rdi, r9
    rdi = v14112;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t538;

    // 0x1418a30b3: add rdi, rsi
    rdi = t539;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v12590;

    // 0x1418a30ba: imul rdi, rax
    rdi = t540;

    // 0x1418a30be: add rdi, rdx
    rdi = t541;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t542;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v13115;

    // 0x1418a30cc: add rcx, rdi
    rcx = v14158;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v10327;

    // 0x1418a30e1: mov rdi, r8
    rdi = v14090;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v14205;

    // 0x1418a30f8: add rsi, rcx
    rsi = v14201;

    // 0x1418a3108: imul rcx, r9
    rcx = v14231;

    // 0x1418a3123: add rsi, rdx
    rsi = v14261;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10842;

    // 0x1418a3155: imul rsi, r9
    rsi = v14316;

    // 0x1418a317d: add rdx, rdi
    rdx = v14356;

    // 0x1418a319d: add rcx, rdx
    rcx = v14294;

    // 0x1418a31bf: add rdx, rcx
    rdx = v14426;

    // 0x1418a31c2: imul rdx, r9
    rdx = v14428;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v14450;

    // 0x1418a31eb: imul rdi, rax
    rdi = t543;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t544;

    // 0x1418a31fc: add r8, rcx
    r8 = t545;

    // 0x1418a3212: sub rcx, r8
    rcx = v14484;

    // 0x1418a3215: add rcx, r9
    rcx = t546;

    // 0x1418a321c: add r10, rbx
    r10 = v14199;

    // 0x1418a3225: add r10, rdi
    r10 = t547;

    // 0x1418a3228: add r10, r8
    r10 = v14556;

    // 0x1418a322b: add r10, rcx
    r10 = v14564;

    // 0x1418a3238: add rcx, r10
    rcx = t548;

    // 0x1418a323b: add rcx, r14
    rcx = t549;

    // 0x1418a323e: mov r12, r11
    r12 = v13935;

    // 0x1418a3248: pop rbp
    rbp = v9969;

    // 0x1403a06c4: mov rsp, r12
    rsp = v14598;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13950;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13395;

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
    r9 = v13985;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13778;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13796;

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
    rdx = v13818;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14632;

    // 0x14014ff7b: mov rax, rcx
    rax = v14626;

    // 0x14014ff88: mov r10, rsi
    r10 = v14760;

    // 0x14014ff8b: imul r10, r8
    r10 = t550;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14768;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t551;

    // 0x14014ff96: mov rcx, r10
    rcx = v14768;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t552;

    // 0x14014ff9d: shr rbx, cl
    rbx = t553;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14682;

    // 0x14014ffa3: xor rbx, r10
    rbx = t554;

    // 0x14014ffa6: imul rbx, r8
    rbx = t555;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t556;

    // 0x14014ffad: shl rax, 0x30
    rax = t557;

    // 0x14014ffb1: or rax, r9
    rax = t558;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t559;

    // 0x14014ffc9: neg rcx
    rcx = t560;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t561;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t562;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t563;

    // 0x14014fff8: imul rdx, rbx
    rdx = t564;

    // 0x140150003: sub r9, rdx
    r9 = t565;

    // 0x140150006: mov rdx, rax
    rdx = v14824;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v14887;

    // 0x140097d94: mov rax, rcx
    rax = v14864;

    // 0x140097da1: mov r10, rcx
    r10 = v14864;

    // 0x140097da4: imul r10, rdx
    r10 = t566;

    // 0x140097da8: mov rsi, r10
    rsi = v14945;

    // 0x140097dab: shr rsi, 0x20
    rsi = t567;

    // 0x140097daf: mov rcx, r10
    rcx = v14945;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t568;

    // 0x140097db6: shr rsi, cl
    rsi = t569;

    // 0x140097db9: xor rsi, r10
    rsi = t570;

    // 0x140097dbc: imul rsi, rdx
    rsi = t571;

    // 0x140097dc0: xor rsi, rax
    rsi = t572;

    // 0x140097dcd: imul rax, rsi
    rax = t573;

    // 0x140097ddb: xor rcx, rax
    rcx = t574;

    // 0x140097de8: imul rax, rsi
    rax = t575;

    // 0x140097df6: xor r11, rax
    r11 = t576;

    // 0x140097e03: imul rax, rsi
    rax = t577;

    // 0x140097e11: xor rsi, rax
    rsi = t578;

    // 0x140097e14: mov r10, rcx
    r10 = v15000;

    // 0x140097e1c: mov rax, r10
    rax = v15037;

    // 0x140097e1f: mul r9
    rax = t579;
    rdx = t580;

    // 0x140097e22: div r8
    rax = t581;
    rdx = t582;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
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
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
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
    *(uint8_t*)0x7fff001fee97 = t597;
    *(uint8_t*)0x7fff001fee96 = t598;
    *(uint8_t*)0x7fff001fee95 = t599;
    *(uint8_t*)0x7fff001fee94 = t600;
    *(uint8_t*)0x7fff001fee93 = t601;
    *(uint8_t*)0x7fff001fee92 = t602;
    *(uint8_t*)0x7fff001fee91 = t603;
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
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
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
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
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
    *(uint8_t*)0x7fff001fef2f = t618;
    *(uint8_t*)0x7fff001fef2e = t619;
    *(uint8_t*)0x7fff001fef2d = t620;
    *(uint8_t*)0x7fff001fef2c = t621;
    *(uint8_t*)0x7fff001fef2b = t622;
    *(uint8_t*)0x7fff001fef2a = t623;
    *(uint8_t*)0x7fff001fef29 = t624;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t625;
    *(uint8_t*)0x7fff001fef3e = t626;
    *(uint8_t*)0x7fff001fef3d = t627;
    *(uint8_t*)0x7fff001fef3c = t628;
    *(uint8_t*)0x7fff001fef3b = t629;
    *(uint8_t*)0x7fff001fef3a = t630;
    *(uint8_t*)0x7fff001fef39 = t631;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t632;
    *(uint8_t*)0x7fff001fef46 = t633;
    *(uint8_t*)0x7fff001fef45 = t634;
    *(uint8_t*)0x7fff001fef44 = t635;
    *(uint8_t*)0x7fff001fef43 = t636;
    *(uint8_t*)0x7fff001fef42 = t637;
    *(uint8_t*)0x7fff001fef41 = t638;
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
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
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
    *(uint8_t*)0x7fff001fef97 = t646;
    *(uint8_t*)0x7fff001fef96 = t647;
    *(uint8_t*)0x7fff001fef95 = t648;
    *(uint8_t*)0x7fff001fef94 = t649;
    *(uint8_t*)0x7fff001fef93 = t650;
    *(uint8_t*)0x7fff001fef92 = t651;
    *(uint8_t*)0x7fff001fef91 = t652;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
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

    // 0x1403a91da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141487c50: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141487c61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b782d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t639;
    *(uint8_t*)0x7fff001fee36 = t640;
    *(uint8_t*)0x7fff001fee35 = t641;
    *(uint8_t*)0x7fff001fee34 = t642;
    *(uint8_t*)0x7fff001fee33 = t643;
    *(uint8_t*)0x7fff001fee32 = t644;
    *(uint8_t*)0x7fff001fee31 = t645;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b782e1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t667;
    *(uint8_t*)0x7fff001fedce = t668;
    *(uint8_t*)0x7fff001fedcd = t669;
    *(uint8_t*)0x7fff001fedcc = t670;
    *(uint8_t*)0x7fff001fedcb = t671;
    *(uint8_t*)0x7fff001fedca = t672;
    *(uint8_t*)0x7fff001fedc9 = t673;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141b782ed: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141b78308: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd5f856f0f09469e6;

    // 0x141b7830f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x141b78323: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141b78357: mov edi, r15d
    *(bytes<0>*)<sym> = t674;

    // 0x141b78385: mov ecx, edx
    *(bytes<0>*)<sym> = t675;

    // 0x141b78397: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2971;

    // 0x141b783c5: mov ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x141b78404: mov ecx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x141b78413: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t678;
    *(uint8_t*)0x7fff001fedc6 = t679;
    *(uint8_t*)0x7fff001fedc5 = t680;
    *(uint8_t*)0x7fff001fedc4 = t681;
    *(uint8_t*)0x7fff001fedc3 = t682;
    *(uint8_t*)0x7fff001fedc2 = t683;
    *(uint8_t*)0x7fff001fedc1 = t684;
    *(uint64_t*)0x7fff001fedc0 = v3053;

    // 0x141b7842e: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3158;

    // 0x141b7845d: mov ecx, edx
    *(bytes<0>*)<sym> = t685;

    // 0x141b78476: cmp r11, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x141b78481: and eax, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x141b78483: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t688;
    *(uint8_t*)0x7fff001fedd6 = t689;
    *(uint8_t*)0x7fff001fedd5 = t690;
    *(uint8_t*)0x7fff001fedd4 = t691;
    *(uint8_t*)0x7fff001fedd3 = t692;
    *(uint8_t*)0x7fff001fedd2 = t693;
    *(uint8_t*)0x7fff001fedd1 = t694;
    *(uint64_t*)0x7fff001fedd0 = v3271;

    // 0x141b784aa: mov ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x141b784d5: mov ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x141b7850b: mov ecx, edx
    *(bytes<0>*)<sym> = t697;

    // 0x141b78527: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t698;
    *(uint8_t*)0x7fff001fedf6 = t699;
    *(uint8_t*)0x7fff001fedf5 = t700;
    *(uint8_t*)0x7fff001fedf4 = t701;
    *(uint8_t*)0x7fff001fedf3 = t702;
    *(uint8_t*)0x7fff001fedf2 = t703;
    *(uint8_t*)0x7fff001fedf1 = t704;
    *(uint64_t*)0x7fff001fedf0 = v3397;

    // 0x141b78563: mov ecx, edx
    *(bytes<0>*)<sym> = t705;

    // 0x141b7857e: cmp r11, rcx
    *(bytes<0>*)<sym> = t706;

    // 0x141b785aa: mov ecx, edx
    *(bytes<0>*)<sym> = t707;

    // 0x141b785af: and r11d, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x141b785b5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t709;
    *(uint8_t*)0x7fff001fee1e = t710;
    *(uint8_t*)0x7fff001fee1d = t711;
    *(uint8_t*)0x7fff001fee1c = t712;
    *(uint8_t*)0x7fff001fee1b = t713;
    *(uint8_t*)0x7fff001fee1a = t714;
    *(uint8_t*)0x7fff001fee19 = t715;
    *(uint64_t*)0x7fff001fee18 = v3646;

    // 0x141b785e3: mov ecx, edx
    *(bytes<0>*)<sym> = t716;

    // 0x141b78622: mov ecx, edx
    *(bytes<0>*)<sym> = t717;

    // 0x141b78631: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t718;
    *(uint8_t*)0x7fff001fed7e = t719;
    *(uint8_t*)0x7fff001fed7d = t720;
    *(uint8_t*)0x7fff001fed7c = t721;
    *(uint8_t*)0x7fff001fed7b = t722;
    *(uint8_t*)0x7fff001fed7a = t723;
    *(uint8_t*)0x7fff001fed79 = t724;
    *(uint64_t*)0x7fff001fed78 = v3673;

    // 0x141b78648: or r11d, eax
    *(bytes<0>*)<sym> = t725;

    // 0x141b78676: mov ecx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x141b7868f: cmp r14, rcx
    *(bytes<0>*)<sym> = t727;

    // 0x141b7869a: and eax, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x141b7869c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t729;
    *(uint8_t*)0x7fff001fedde = t730;
    *(uint8_t*)0x7fff001feddd = t731;
    *(uint8_t*)0x7fff001feddc = t732;
    *(uint8_t*)0x7fff001feddb = t733;
    *(uint8_t*)0x7fff001fedda = t734;
    *(uint8_t*)0x7fff001fedd9 = t735;
    *(uint64_t*)0x7fff001fedd8 = v3936;

    // 0x141b786a5: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t736;

    // 0x141b786ae: and edx, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x141b786b6: lea r10d, [r15 + r8]
    *(bytes<0>*)<sym> = t738;

    // 0x141b786ba: and r10d, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x141b786bd: or r11d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x141b786c4: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141b786c8: mov r12d, r15d
    *(bytes<0>*)<sym> = t674;

    // 0x141b786cb: shr r12d, 0x11
    *(bytes<0>*)<sym> = t741;

    // 0x141b786cf: cmp r10d, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x141b786da: cmp edx, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x141b786e2: shr r12d, 0xe
    *(bytes<0>*)<sym> = t744;

    // 0x141b786e6: and r12d, 1
    *(bytes<0>*)<sym> = t745;

    // 0x141b786ea: shr r15d, 0x1f
    *(bytes<0>*)<sym> = t746;

    // 0x141b7871d: mov ecx, edx
    *(bytes<0>*)<sym> = t747;

    // 0x141b78748: mov ecx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x141b7877e: mov ecx, edx
    *(bytes<0>*)<sym> = t749;

    // 0x141b787d4: mov ecx, edx
    *(bytes<0>*)<sym> = t750;

    // 0x141b787ed: cmp r13, rax
    *(bytes<0>*)<sym> = t751;

    // 0x141b787f8: and eax, r10d
    *(bytes<0>*)<sym> = t752;

    // 0x141b78821: mov ecx, edx
    *(bytes<0>*)<sym> = t753;

    // 0x141b78826: movzx eax, bl
    *(bytes<0>*)<sym> = t754;
    *(bytes<0>*)<sym> = t755;

    // 0x141b7882c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t756;
    *(uint8_t*)0x7fff001fee26 = t757;
    *(uint8_t*)0x7fff001fee25 = t758;
    *(uint8_t*)0x7fff001fee24 = t759;
    *(uint8_t*)0x7fff001fee23 = t760;
    *(uint8_t*)0x7fff001fee22 = t761;
    *(uint8_t*)0x7fff001fee21 = t762;
    *(uint64_t*)0x7fff001fee20 = v4449;

    // 0x141b78853: mov ecx, edx
    *(bytes<0>*)<sym> = t763;

    // 0x141b78875: cmp r8, rax
    *(bytes<0>*)<sym> = t764;

    // 0x141b7887b: mov r13d, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x141b7887e: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = t765;

    // 0x141b788aa: mov ecx, edx
    *(bytes<0>*)<sym> = t766;

    // 0x141b788b9: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t767;
    *(uint8_t*)0x7fff001feda6 = t768;
    *(uint8_t*)0x7fff001feda5 = t769;
    *(uint8_t*)0x7fff001feda4 = t770;
    *(uint8_t*)0x7fff001feda3 = t771;
    *(uint8_t*)0x7fff001feda2 = t772;
    *(uint8_t*)0x7fff001feda1 = t773;
    *(uint64_t*)0x7fff001feda0 = v4530;

    // 0x141b788cc: cmp rbx, rax
    *(bytes<0>*)<sym> = t774;

    // 0x141b788d5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4663;

    // 0x141b788fc: mov ecx, edx
    *(bytes<0>*)<sym> = t775;

    // 0x141b78908: mov ebx, eax
    *(bytes<0>*)<sym> = t776;

    // 0x141b7891d: cmp r12, rax
    *(bytes<0>*)<sym> = t777;

    // 0x141b78924: mov dword ptr [rbp - 0x88], r9d
    *(uint32_t*)0x7fff001feda8 = t778;

    // 0x141b7894e: mov ecx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x141b78980: mov ecx, edx
    *(bytes<0>*)<sym> = t780;

    // 0x141b7898c: movzx ebx, bl
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x141b7898f: and ebx, r9d
    *(bytes<0>*)<sym> = t783;

    // 0x141b789a1: cmp r12, rax
    *(bytes<0>*)<sym> = t784;

    // 0x141b789a7: mov r9d, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x141b789aa: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = t785;

    // 0x141b789d0: mov ecx, edx
    *(bytes<0>*)<sym> = t786;

    // 0x141b789dc: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t787;
    *(uint8_t*)0x7fff001fed9e = t788;
    *(uint8_t*)0x7fff001fed9d = t789;
    *(uint8_t*)0x7fff001fed9c = t790;
    *(uint8_t*)0x7fff001fed9b = t791;
    *(uint8_t*)0x7fff001fed9a = t792;
    *(uint8_t*)0x7fff001fed99 = t793;
    *(uint64_t*)0x7fff001fed98 = v4887;

    // 0x141b789f2: cmp r13, rax
    *(bytes<0>*)<sym> = t794;

    // 0x141b789f9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5030;

    // 0x141b78a21: mov ecx, edx
    *(bytes<0>*)<sym> = t795;

    // 0x141b78a2d: mov eax, esi
    *(bytes<0>*)<sym> = t796;

    // 0x141b78a3f: cmp r13, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x141b78a4a: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed54 = t798;
    *(uint32_t*)0x7fff001fed54 = t799;

    // 0x141b78a50: movzx r12d, al
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x141b78a54: and r12d, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x141b78a5a: or r13d, ebx
    *(bytes<0>*)<sym> = t803;

    // 0x141b78a6d: add r14d, 0x7fee
    *(bytes<0>*)<sym> = t804;

    // 0x141b78a74: shr r14d, 0xe
    *(bytes<0>*)<sym> = t805;

    // 0x141b78a78: and r14d, 1
    *(bytes<0>*)<sym> = t806;

    // 0x141b78aac: mov ecx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x141b78adc: mov ecx, edx
    *(bytes<0>*)<sym> = t808;

    // 0x141b78b05: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t809;
    *(uint8_t*)0x7fff001fed1e = t810;
    *(uint8_t*)0x7fff001fed1d = t811;
    *(uint8_t*)0x7fff001fed1c = t812;
    *(uint8_t*)0x7fff001fed1b = t813;
    *(uint8_t*)0x7fff001fed1a = t814;
    *(uint8_t*)0x7fff001fed19 = t815;
    *(uint64_t*)0x7fff001fed18 = v4837;

    // 0x141b78b27: mov ecx, edx
    *(bytes<0>*)<sym> = t816;

    // 0x141b78b75: mov ecx, edx
    *(bytes<0>*)<sym> = t817;

    // 0x141b78b8e: cmp r15, rax
    *(bytes<0>*)<sym> = t818;

    // 0x141b78b99: and ecx, r11d
    *(bytes<0>*)<sym> = t819;

    // 0x141b78b9c: movzx eax, bl
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x141b78ba2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t822;
    *(uint8_t*)0x7fff001fee06 = t823;
    *(uint8_t*)0x7fff001fee05 = t824;
    *(uint8_t*)0x7fff001fee04 = t825;
    *(uint8_t*)0x7fff001fee03 = t826;
    *(uint8_t*)0x7fff001fee02 = t827;
    *(uint8_t*)0x7fff001fee01 = t828;
    *(uint64_t*)0x7fff001fee00 = v5559;

    // 0x141b78c57: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v5754;

    // 0x141b78d27: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5999;

    // 0x141b78d34: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6019;

    // 0x141b78d50: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6050;

    // 0x141b78d6a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6086;

    // 0x141b78d7f: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5811;

    // 0x141b78dbe: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6195;

    // 0x141b78df7: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v6261;

    // 0x141b78e02: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t829;
    *(uint8_t*)0x7fff001fed0e = t830;
    *(uint8_t*)0x7fff001fed0d = t831;
    *(uint8_t*)0x7fff001fed0c = t832;
    *(uint8_t*)0x7fff001fed0b = t833;
    *(uint8_t*)0x7fff001fed0a = t834;
    *(uint8_t*)0x7fff001fed09 = t835;
    *(uint64_t*)0x7fff001fed08 = v6274;

    // 0x141b78e10: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t836;
    *(uint8_t*)0x7fff001fed4e = t837;
    *(uint8_t*)0x7fff001fed4d = t838;
    *(uint8_t*)0x7fff001fed4c = t839;
    *(uint8_t*)0x7fff001fed4b = t840;
    *(uint8_t*)0x7fff001fed4a = t841;
    *(uint8_t*)0x7fff001fed49 = t842;
    *(uint64_t*)0x7fff001fed48 = v6287;

    // 0x141b78e1e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t843;
    *(uint8_t*)0x7fff001fed5e = t844;
    *(uint8_t*)0x7fff001fed5d = t845;
    *(uint8_t*)0x7fff001fed5c = t846;
    *(uint8_t*)0x7fff001fed5b = t847;
    *(uint8_t*)0x7fff001fed5a = t848;
    *(uint8_t*)0x7fff001fed59 = t849;
    *(uint64_t*)0x7fff001fed58 = v6300;

    // 0x141b78e2c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t850;
    *(uint8_t*)0x7fff001fed3e = t851;
    *(uint8_t*)0x7fff001fed3d = t852;
    *(uint8_t*)0x7fff001fed3c = t853;
    *(uint8_t*)0x7fff001fed3b = t854;
    *(uint8_t*)0x7fff001fed3a = t855;
    *(uint8_t*)0x7fff001fed39 = t856;
    *(uint64_t*)0x7fff001fed38 = v6313;

    // 0x141b78e3a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t857;
    *(uint8_t*)0x7fff001fed06 = t858;
    *(uint8_t*)0x7fff001fed05 = t859;
    *(uint8_t*)0x7fff001fed04 = t860;
    *(uint8_t*)0x7fff001fed03 = t861;
    *(uint8_t*)0x7fff001fed02 = t862;
    *(uint8_t*)0x7fff001fed01 = t863;
    *(uint64_t*)0x7fff001fed00 = v6326;

    // 0x141b78e48: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001fecf7 = t864;
    *(uint8_t*)0x7fff001fecf6 = t865;
    *(uint8_t*)0x7fff001fecf5 = t866;
    *(uint8_t*)0x7fff001fecf4 = t867;
    *(uint8_t*)0x7fff001fecf3 = t868;
    *(uint8_t*)0x7fff001fecf2 = t869;
    *(uint8_t*)0x7fff001fecf1 = t870;
    *(uint64_t*)0x7fff001fecf0 = v5797;

    // 0x141b78e63: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5a9f709befaf7e5;

    // 0x141b78e69: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v6387;

    // 0x141b78e81: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6411;

    // 0x141b78eb7: mov ecx, edx
    *(bytes<0>*)<sym> = t871;

    // 0x141b78ef8: mov ecx, edx
    *(bytes<0>*)<sym> = t872;

    // 0x141b78f3c: mov ecx, edx
    *(bytes<0>*)<sym> = t873;

    // 0x141b78f7d: mov ecx, edx
    *(bytes<0>*)<sym> = t874;

    // 0x141b78f86: and ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t875;

    // 0x141b78f8c: and ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t876;

    // 0x141b78faa: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6739;

    // 0x141b78fbb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6758;

    // 0x141b78fd0: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v6794;

    // 0x141b78fdd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6811;

    // 0x141b78feb: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v6845;

    // 0x141b78ff8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6862;

    // 0x141b79006: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v6896;

    // 0x141b79044: and eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t877;

    // 0x141b79047: and eax, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t878;

    // 0x141b79077: mov ecx, edx
    *(bytes<0>*)<sym> = t879;

    // 0x141b7908a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6942;

    // 0x141b79091: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v7068;

    // 0x141b7909c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6960;

    // 0x141b790b6: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7135;

    // 0x141b790c2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7157;

    // 0x141b7914e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7314;

    // 0x141b79156: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7332;

    // 0x141b7916a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e70c73e91e3a139;

    // 0x141b791b3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe4e3f201d67e0e88;

    // 0x141b791f7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb77a94939b8b6db;

    // 0x141b7920a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7544;

    // 0x141b7923e: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v7617;

    // 0x141b792a2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7733;

    // 0x141b792d3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7822;

    // 0x141b79402: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8190;

    // 0x141b7951a: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fee40 = v8539;

    // 0x141b7951d: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t880;
    *(uint8_t*)0x7fff001fee4e = t881;
    *(uint8_t*)0x7fff001fee4d = t882;
    *(uint8_t*)0x7fff001fee4c = t883;
    *(uint8_t*)0x7fff001fee4b = t884;
    *(uint8_t*)0x7fff001fee4a = t885;
    *(uint8_t*)0x7fff001fee49 = t886;
    *(uint64_t*)0x7fff001fee48 = v8212;

    // 0x141b79521: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t887;
    *(uint8_t*)0x7fff001fee76 = t888;
    *(uint8_t*)0x7fff001fee75 = t889;
    *(uint8_t*)0x7fff001fee74 = t890;
    *(uint8_t*)0x7fff001fee73 = t891;
    *(uint8_t*)0x7fff001fee72 = t892;
    *(uint8_t*)0x7fff001fee71 = t893;
    *(uint64_t*)0x7fff001fee70 = v8503;

    // 0x141b79531: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8578;

    // 0x141b795c3: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8735;

    // 0x141b795eb: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t894;
    *(uint8_t*)0x7fff001fed5e = t895;
    *(uint8_t*)0x7fff001fed5d = t896;
    *(uint8_t*)0x7fff001fed5c = t897;
    *(uint8_t*)0x7fff001fed5b = t898;
    *(uint8_t*)0x7fff001fed5a = t899;
    *(uint8_t*)0x7fff001fed59 = t900;
    *(uint64_t*)0x7fff001fed58 = v8813;

    // 0x141b795ff: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8850;

    // 0x141b79639: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8904;

    // 0x141b79654: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8937;

    // 0x141b796f6: mov qword ptr [r10 + 0xa8], r13
    *(uint64_t*)0x7fff001feee8 = v9168;

    // 0x141b7970d: mov qword ptr [r10 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t901;
    *(uint8_t*)0x7fff001fef2e = t902;
    *(uint8_t*)0x7fff001fef2d = t903;
    *(uint8_t*)0x7fff001fef2c = t904;
    *(uint8_t*)0x7fff001fef2b = t905;
    *(uint8_t*)0x7fff001fef2a = t906;
    *(uint8_t*)0x7fff001fef29 = t907;
    *(uint64_t*)0x7fff001fef28 = v9207;

    // 0x141b797a9: mov qword ptr [r10 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t908;
    *(uint8_t*)0x7fff001fef66 = t909;
    *(uint8_t*)0x7fff001fef65 = t910;
    *(uint8_t*)0x7fff001fef64 = t911;
    *(uint8_t*)0x7fff001fef63 = t912;
    *(uint8_t*)0x7fff001fef62 = t913;
    *(uint8_t*)0x7fff001fef61 = t914;
    *(uint64_t*)0x7fff001fef60 = v9374;

    // 0x141b797bc: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t915;
    *(uint8_t*)0x7fff001fefb6 = t916;
    *(uint8_t*)0x7fff001fefb5 = t917;
    *(uint8_t*)0x7fff001fefb4 = t918;
    *(uint8_t*)0x7fff001fefb3 = t919;
    *(uint8_t*)0x7fff001fefb2 = t920;
    *(uint8_t*)0x7fff001fefb1 = t921;
    *(uint64_t*)0x7fff001fefb0 = v9417;

    // 0x141b79877: mov qword ptr [r10 + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v9589;

    // 0x141b798bb: mov qword ptr [r10 + 0x1a0], rbx
    *(uint64_t*)0x7fff001fefe0 = v9644;

    // 0x141b79905: mov qword ptr [r10 + 0x1a8], r11
    *(uint64_t*)0x7fff001fefe8 = v9727;

    // 0x141b7992a: mov qword ptr [r10 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v9762;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t922;
    *(uint8_t*)0x7fff001fee36 = t923;
    *(uint8_t*)0x7fff001fee35 = t924;
    *(uint8_t*)0x7fff001fee34 = t925;
    *(uint8_t*)0x7fff001fee33 = t926;
    *(uint8_t*)0x7fff001fee32 = t927;
    *(uint8_t*)0x7fff001fee31 = t928;
    *(uint64_t*)0x7fff001fee30 = v9969;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t929;
    *(uint8_t*)0x7fff001fece6 = t930;
    *(uint8_t*)0x7fff001fece5 = t931;
    *(uint8_t*)0x7fff001fece4 = t932;
    *(uint8_t*)0x7fff001fece3 = t933;
    *(uint8_t*)0x7fff001fece2 = t934;
    *(uint8_t*)0x7fff001fece1 = t935;
    *(uint64_t*)0x7fff001fece0 = v9998;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t936;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t937;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t938;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10143;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t939;
    *(uint8_t*)0x7fff001fecee = t940;
    *(uint8_t*)0x7fff001feced = t941;
    *(uint8_t*)0x7fff001fecec = t942;
    *(uint8_t*)0x7fff001feceb = t943;
    *(uint8_t*)0x7fff001fecea = t944;
    *(uint8_t*)0x7fff001fece9 = t945;
    *(uint64_t*)0x7fff001fece8 = v10177;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t946;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t947;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10257;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t948;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t949;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v10371;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v10327;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v10440;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10469;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v10484;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v10499;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v10555;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10581;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v10011;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v9959;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v10702;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v10842;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10862;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10904;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v10963;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t950;
    *(uint8_t*)0x7fff001fede6 = t951;
    *(uint8_t*)0x7fff001fede5 = t952;
    *(uint8_t*)0x7fff001fede4 = t953;
    *(uint8_t*)0x7fff001fede3 = t954;
    *(uint8_t*)0x7fff001fede2 = t955;
    *(uint8_t*)0x7fff001fede1 = t956;
    *(uint64_t*)0x7fff001fede0 = v10976;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t957;
    *(uint8_t*)0x7fff001fedd6 = t958;
    *(uint8_t*)0x7fff001fedd5 = t959;
    *(uint8_t*)0x7fff001fedd4 = t960;
    *(uint8_t*)0x7fff001fedd3 = t961;
    *(uint8_t*)0x7fff001fedd2 = t962;
    *(uint8_t*)0x7fff001fedd1 = t963;
    *(uint64_t*)0x7fff001fedd0 = v10989;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t964;
    *(uint8_t*)0x7fff001fedde = t965;
    *(uint8_t*)0x7fff001feddd = t966;
    *(uint8_t*)0x7fff001feddc = t967;
    *(uint8_t*)0x7fff001feddb = t968;
    *(uint8_t*)0x7fff001fedda = t969;
    *(uint8_t*)0x7fff001fedd9 = t970;
    *(uint64_t*)0x7fff001fedd8 = v11002;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11015;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t971;
    *(uint8_t*)0x7fff001fed36 = t972;
    *(uint8_t*)0x7fff001fed35 = t973;
    *(uint8_t*)0x7fff001fed34 = t974;
    *(uint8_t*)0x7fff001fed33 = t975;
    *(uint8_t*)0x7fff001fed32 = t976;
    *(uint8_t*)0x7fff001fed31 = t977;
    *(uint64_t*)0x7fff001fed30 = v11028;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v11041;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11099;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11195;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11272;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v11406;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11460;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v11537;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11578;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v11272;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11863;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12039;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v12068;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t978;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t979;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t980;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12389;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12402;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t981;
    *(uint8_t*)0x7fff001fed9e = t982;
    *(uint8_t*)0x7fff001fed9d = t983;
    *(uint8_t*)0x7fff001fed9c = t984;
    *(uint8_t*)0x7fff001fed9b = t985;
    *(uint8_t*)0x7fff001fed9a = t986;
    *(uint8_t*)0x7fff001fed99 = t987;
    *(uint64_t*)0x7fff001fed98 = v12419;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t988;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t989;
    *(uint8_t*)0x7fff001feda6 = t990;
    *(uint8_t*)0x7fff001feda5 = t991;
    *(uint8_t*)0x7fff001feda4 = t992;
    *(uint8_t*)0x7fff001feda3 = t993;
    *(uint8_t*)0x7fff001feda2 = t994;
    *(uint8_t*)0x7fff001feda1 = t995;
    *(uint64_t*)0x7fff001feda0 = v12518;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t996;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t997;
    *(bytes<0>*)<sym> = t998;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t999;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t1000;
    *(uint8_t*)0x7fff001fee1e = t1001;
    *(uint8_t*)0x7fff001fee1d = t1002;
    *(uint8_t*)0x7fff001fee1c = t1003;
    *(uint8_t*)0x7fff001fee1b = t1004;
    *(uint8_t*)0x7fff001fee1a = t1005;
    *(uint8_t*)0x7fff001fee19 = t1006;
    *(uint64_t*)0x7fff001fee18 = v12590;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t1007;
    *(uint8_t*)0x7fff001fed96 = t1008;
    *(uint8_t*)0x7fff001fed95 = t1009;
    *(uint8_t*)0x7fff001fed94 = t1010;
    *(uint8_t*)0x7fff001fed93 = t1011;
    *(uint8_t*)0x7fff001fed92 = t1012;
    *(uint8_t*)0x7fff001fed91 = t1013;
    *(uint64_t*)0x7fff001fed90 = v12621;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v12387;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t1014;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12942;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v11289;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1015;
    *(uint8_t*)0x7fff001fee0e = t1016;
    *(uint8_t*)0x7fff001fee0d = t1017;
    *(uint8_t*)0x7fff001fee0c = t1018;
    *(uint8_t*)0x7fff001fee0b = t1019;
    *(uint8_t*)0x7fff001fee0a = t1020;
    *(uint8_t*)0x7fff001fee09 = t1021;
    *(uint64_t*)0x7fff001fee08 = v13214;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13115;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1022;
    *(uint8_t*)0x7fff001fede6 = t1023;
    *(uint8_t*)0x7fff001fede5 = t1024;
    *(uint8_t*)0x7fff001fede4 = t1025;
    *(uint8_t*)0x7fff001fede3 = t1026;
    *(uint8_t*)0x7fff001fede2 = t1027;
    *(uint8_t*)0x7fff001fede1 = t1028;
    *(uint64_t*)0x7fff001fede0 = v13342;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t1029;
    *(bytes<0>*)<sym> = t1030;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1031;
    *(uint8_t*)0x7fff001fedde = t1032;
    *(uint8_t*)0x7fff001feddd = t1033;
    *(uint8_t*)0x7fff001feddc = t1034;
    *(uint8_t*)0x7fff001feddb = t1035;
    *(uint8_t*)0x7fff001fedda = t1036;
    *(uint8_t*)0x7fff001fedd9 = t1037;
    *(uint64_t*)0x7fff001fedd8 = v13537;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13638;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13886;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t1038;
    *(uint8_t*)0x7fff001fee46 = t1039;
    *(uint8_t*)0x7fff001fee45 = t1040;
    *(uint8_t*)0x7fff001fee44 = t1041;
    *(uint8_t*)0x7fff001fee43 = t1042;
    *(uint8_t*)0x7fff001fee42 = t1043;
    *(uint8_t*)0x7fff001fee41 = t1044;
    *(uint64_t*)0x7fff001fee40 = v13937;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1045;
    *(uint8_t*)0x7fff001fee4e = t1046;
    *(uint8_t*)0x7fff001fee4d = t1047;
    *(uint8_t*)0x7fff001fee4c = t1048;
    *(uint8_t*)0x7fff001fee4b = t1049;
    *(uint8_t*)0x7fff001fee4a = t1050;
    *(uint8_t*)0x7fff001fee49 = t1051;
    *(uint64_t*)0x7fff001fee48 = v13950;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t1052;
    *(uint8_t*)0x7fff001fee76 = t1053;
    *(uint8_t*)0x7fff001fee75 = t1054;
    *(uint8_t*)0x7fff001fee74 = t1055;
    *(uint8_t*)0x7fff001fee73 = t1056;
    *(uint8_t*)0x7fff001fee72 = t1057;
    *(uint8_t*)0x7fff001fee71 = t1058;
    *(uint64_t*)0x7fff001fee70 = v13395;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t1059;
    *(uint8_t*)0x7fff001feeee = t1060;
    *(uint8_t*)0x7fff001feeed = t1061;
    *(uint8_t*)0x7fff001feeec = t1062;
    *(uint8_t*)0x7fff001feeeb = t1063;
    *(uint8_t*)0x7fff001feeea = t1064;
    *(uint8_t*)0x7fff001feee9 = t1065;
    *(uint64_t*)0x7fff001feee8 = v13456;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1066;
    *(uint8_t*)0x7fff001fef2e = t1067;
    *(uint8_t*)0x7fff001fef2d = t1068;
    *(uint8_t*)0x7fff001fef2c = t1069;
    *(uint8_t*)0x7fff001fef2b = t1070;
    *(uint8_t*)0x7fff001fef2a = t1071;
    *(uint8_t*)0x7fff001fef29 = t1072;
    *(uint64_t*)0x7fff001fef28 = v13985;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13778;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1073;
    *(uint8_t*)0x7fff001fef66 = t1074;
    *(uint8_t*)0x7fff001fef65 = t1075;
    *(uint8_t*)0x7fff001fef64 = t1076;
    *(uint8_t*)0x7fff001fef63 = t1077;
    *(uint8_t*)0x7fff001fef62 = t1078;
    *(uint8_t*)0x7fff001fef61 = t1079;
    *(uint64_t*)0x7fff001fef60 = v13796;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1080;
    *(uint8_t*)0x7fff001fefb6 = t1081;
    *(uint8_t*)0x7fff001fefb5 = t1082;
    *(uint8_t*)0x7fff001fefb4 = t1083;
    *(uint8_t*)0x7fff001fefb3 = t1084;
    *(uint8_t*)0x7fff001fefb2 = t1085;
    *(uint8_t*)0x7fff001fefb1 = t1086;
    *(uint64_t*)0x7fff001fefb0 = v13818;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1087;
    *(uint8_t*)0x7fff001fefde = t1088;
    *(uint8_t*)0x7fff001fefdd = t1089;
    *(uint8_t*)0x7fff001fefdc = t1090;
    *(uint8_t*)0x7fff001fefdb = t1091;
    *(uint8_t*)0x7fff001fefda = t1092;
    *(uint8_t*)0x7fff001fefd9 = t1093;
    *(uint64_t*)0x7fff001fefd8 = v14180;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v14273;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v14368;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v14401;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1094;
    *(uint8_t*)0x7fff001feff6 = t1095;
    *(uint8_t*)0x7fff001feff5 = t1096;
    *(uint8_t*)0x7fff001feff4 = t1097;
    *(uint8_t*)0x7fff001feff3 = t1098;
    *(uint8_t*)0x7fff001feff2 = t1099;
    *(uint8_t*)0x7fff001feff1 = t1100;
    *(uint64_t*)0x7fff001feff0 = v14638;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1101;
    *(uint8_t*)0x7fff001fefee = t1102;
    *(uint8_t*)0x7fff001fefed = t1103;
    *(uint8_t*)0x7fff001fefec = t1104;
    *(uint8_t*)0x7fff001fefeb = t1105;
    *(uint8_t*)0x7fff001fefea = t1106;
    *(uint8_t*)0x7fff001fefe9 = t1107;
    *(uint64_t*)0x7fff001fefe8 = v14646;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1108;
    *(uint8_t*)0x7fff001fefe6 = t1109;
    *(uint8_t*)0x7fff001fefe5 = t1110;
    *(uint8_t*)0x7fff001fefe4 = t1111;
    *(uint8_t*)0x7fff001fefe3 = t1112;
    *(uint8_t*)0x7fff001fefe2 = t1113;
    *(uint8_t*)0x7fff001fefe1 = t1114;
    *(uint64_t*)0x7fff001fefe0 = v14678;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1115;
    *(uint8_t*)0x7fff001fefde = t1116;
    *(uint8_t*)0x7fff001fefdd = t1117;
    *(uint8_t*)0x7fff001fefdc = t1118;
    *(uint8_t*)0x7fff001fefdb = t1119;
    *(uint8_t*)0x7fff001fefda = t1120;
    *(uint8_t*)0x7fff001fefd9 = t1121;
    *(uint64_t*)0x7fff001fefd8 = v14676;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1122;
    *(uint8_t*)0x7fff001fefa6 = t1123;
    *(uint8_t*)0x7fff001fefa5 = t1124;
    *(uint8_t*)0x7fff001fefa4 = t1125;
    *(uint8_t*)0x7fff001fefa3 = t1126;
    *(uint8_t*)0x7fff001fefa2 = t1127;
    *(uint8_t*)0x7fff001fefa1 = t1128;
    *(uint64_t*)0x7fff001fefa0 = v14760;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1129;
    *(uint8_t*)0x7fff001fef9e = t1130;
    *(uint8_t*)0x7fff001fef9d = t1131;
    *(uint8_t*)0x7fff001fef9c = t1132;
    *(uint8_t*)0x7fff001fef9b = t1133;
    *(uint8_t*)0x7fff001fef9a = t1134;
    *(uint8_t*)0x7fff001fef99 = t1135;
    *(uint64_t*)0x7fff001fef98 = v14797;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1136;
    *(uint8_t*)0x7fff001fef96 = t1137;
    *(uint8_t*)0x7fff001fef95 = t1138;
    *(uint8_t*)0x7fff001fef94 = t1139;
    *(uint8_t*)0x7fff001fef93 = t1140;
    *(uint8_t*)0x7fff001fef92 = t1141;
    *(uint8_t*)0x7fff001fef91 = t1142;
    *(uint64_t*)0x7fff001fef90 = v14810;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1143;
```
