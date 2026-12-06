# Devirtualized pseudocode — chain driver_1404511ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404511ef` |
| seed | `0xc93d234edad972b` |
| insns_emulated | `1312` |
| expected_insns | `1181` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1185 |
| raw mem_writes | 1378 |
| stmts after lifting | 2563 |
| constant-only writes before fold | 892 |
| constant-only writes after fold  | 892 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 454 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = (v2790 ^ v2788)
    t2 = (v2792 * v2788)
    t3 = (v2803 >> 0x3c)
    t4 = (v2829 >> 0x3a)
    t5 = zext<?>(v2840)
    t6 = (v2833 >> (zext<64>(extract<7:0>(v2805)) & 0x3f))
    t7 = (v2843 ^ v2799)
    t8 = (v2859 ^ v2857)
    t9 = (v2861 * v2857)
   t10 = (v2872 >> 0x3c)
   t11 = (v2881 >> 0x3a)
   t12 = zext<?>(v2892)
   t13 = (v2885 >> (zext<64>(extract<7:0>(v2874)) & 0x3f))
   t14 = (v2850 * v2788)
   t15 = (v2895 ^ v2868)
   t16 = (v2906 * v2857)
   t17 = (v2913 ^ v2902)
   t18 = (v2924 - v2917)
   t19 = (v2964 ^ v2962)
   t20 = (v2966 * v2962)
   t21 = (v2977 >> 0x3c)
   t22 = (v2986 >> 0x3a)
   t23 = zext<?>(v2997)
   t24 = (v2990 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
   t25 = (v3000 ^ v2973)
   t26 = (v3007 * v2962)
   t27 = (v3014 ^ v2902)
   t28 = concat(0x0, ((v3040 == 0) ? 0x1 : 0x0))
   t29 = (v3042 | v2955)
   t30 = (v3053 ^ v3051)
   t31 = (v3055 * v3051)
   t32 = (v3066 >> 0x3c)
   t33 = (v3075 >> 0x3a)
   t34 = zext<?>(v3086)
   t35 = (v3079 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t36 = (v3089 ^ v3062)
   t37 = (v3096 * v3051)
   t38 = (v3103 ^ v2902)
   t39 = concat(0x0, ((v3129 == 0) ? 0x1 : 0x0))
   t40 = (v2782 ^ v3133)
   t41 = (v3135 * v3133)
   t42 = (v3146 >> 0x3c)
   t43 = (v3155 >> 0x3a)
   t44 = zext<?>(v3166)
   t45 = (v3159 >> (zext<64>(extract<7:0>(v3148)) & 0x3f))
   t46 = (v3169 ^ v3142)
   t47 = (v3176 * v3133)
   t48 = (v3183 ^ v2902)
   t49 = concat(0x0, ((v3209 == 0) ? 0x1 : 0x0))
   t50 = (v3211 | v3131)
   t51 = (v3213 | v3044)
   t52 = (v2926 * v3220)
   t53 = (v3233 ^ v3231)
   t54 = (v3235 * v3231)
   t55 = (v3246 >> 0x3c)
   t56 = (v3270 >> 0x20)
   t57 = zext<?>(v3281)
   t58 = (v3274 >> (zext<64>(extract<7:0>(v3248)) & 0x3f))
   t59 = (v3284 ^ v3242)
   t60 = (v3291 * v3231)
   t61 = (v3304 ^ v3302)
   t62 = (v3306 * v3302)
   t63 = (v3317 >> 0x3c)
   t64 = (v3326 >> 0x20)
   t65 = zext<?>(v3337)
   t66 = (v3330 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t67 = (v3340 ^ v3313)
   t68 = (v3347 * v3302)
   t69 = (v3298 ^ v3354)
   t70 = (v3365 ^ v3358)
   t71 = (v3376 ^ v3374)
   t72 = (v3378 * v3374)
   t73 = (v3389 >> 0x3c)
   t74 = (v3398 >> 0x20)
   t75 = zext<?>(v3409)
   t76 = (v3402 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
   t77 = (v3412 ^ v3385)
   t78 = (v3419 * v3374)
   t79 = (v3426 ^ v3354)
   t80 = (v3437 ^ v3430)
   t81 = (v3439 | v3367)
   t82 = concat(extract<63:8>(v3446), ((v3451 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (0x1 & ((v3451 == 1) ? 0x1 : 0x0)))
   t84 = (v3464 ^ v3462)
   t85 = (v3466 * v3462)
   t86 = (v3477 >> 0x3c)
   t87 = (v3486 >> 0x20)
   t88 = zext<?>(v3497)
   t89 = (v3490 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t90 = (v3500 ^ v3473)
   t91 = (v3507 * v3462)
   t92 = (v3514 ^ v3354)
   t93 = concat(0x0, ((v3540 == 1) ? 0x1 : 0x0))
   t94 = (v2784 ^ v3544)
   t95 = (v3546 * v3544)
   t96 = (v3557 >> 0x3c)
   t97 = (v3566 >> 0x20)
   t98 = zext<?>(v3577)
   t99 = (v3570 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
  t100 = zext<?>(v3588)
  t101 = zext<?>(v3591)
  t102 = (v3580 ^ v3553)
  t103 = (v3599 * v3544)
  t104 = (v3606 ^ v3354)
  t105 = (v3617 + v3610)
  t106 = (v3610 - v2917)
  t107 = (v3627 - v3227)
  t108 = (v3643 + v3635)
  t109 = (v2917 + v3653)
  t110 = (v3655 + v3227)
  t111 = (v3671 + v3663)
  t112 = (v3645 * v3592)
  t113 = (v3673 + v3683)
  t114 = (v3220 | v3592)
  t115 = (v3704 * v3695)
  t116 = (v3708 + v3681)
  t117 = (v3744 * v3720)
  t118 = (v3746 * v3695)
  t119 = (v3750 + v3720)
  t120 = (v3619 * v3592)
  t121 = (v3818 + v3812)
  t122 = (v3845 * v3695)
  t123 = (v3851 + v3847)
  t124 = (v3687 + v2390)
  t125 = (v3853 + v3861)
  t126 = (v3923 & v3921)
  t127 = (0x30 + v3904)
  t128 = (v3932 & v3921)
  t129 = (v3941 >> 0x25)
  t130 = zext<?>(v3958)
  t131 = zext<?>(v3961)
  t132 = (v3962 << 0x25)
  t133 = (v3970 | v3934)
  t134 = concat(extract<63:8>(v3934), (((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0))
  t135 = concat(0x8a2b1fa5451236, ((v4018 == 1) ? 0x1 : 0x0))
  t136 = concat(0x8a2b1fa5451236, (((v4018 == 1) ? 0x1 : 0x0) | (((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0)))
  t137 = zext<?>(v4038)
  t138 = (v4043 - v3977)
  t139 = (v4045 * v4039)
  t140 = zext<?>(v4068)
  t141 = zext<?>(v4071)
  t142 = zext<?>(v4079)
  t143 = (v4088 * v3906)
  t144 = (v4105 >> 0x25)
  t145 = (v4090 + 0x14)
  t146 = (v4114 & v3921)
  t147 = zext<?>(v4137)
  t148 = (v4138 << 0x25)
  t149 = (v4146 | v4122)
  t150 = (v4160 - v4153)
  t151 = (v4162 * v4039)
  t152 = (v3904 + 0x38)
  t153 = (v4185 & v3921)
  t154 = zext<?>(v4208)
  t155 = (v4209 << 0x25)
  t156 = (v4217 | v4193)
  t157 = (v4231 ^ v3919)
  t158 = (v4252 - v4233)
  t159 = (v4262 + v4254)
  t160 = (v4264 * v4039)
  t161 = (v4233 + v4240)
  t162 = (v4276 + v4272)
  t163 = (v4303 ^ v3919)
  t164 = (v4244 - v4305)
  t165 = (v4320 + v4312)
  t166 = (v4322 * v4039)
  t167 = (v4305 + v4240)
  t168 = (v4334 + v4330)
  t169 = (v4372 - v4224)
  t170 = (v4374 * v4039)
  t171 = (v4410 * v4397)
  t172 = (v4427 >> 0x25)
  t173 = (0x8 + v4412)
  t174 = (v4436 & v3921)
  t175 = zext<?>(v4453)
  t176 = (v4454 << 0x25)
  t177 = (v4462 | v4438)
  t178 = (v4041 - v4469)
  t179 = (v4487 * v4039)
  t180 = (v4510 ^ v3919)
  t181 = zext<?>(v4579)
  t182 = concat(extract<63:8>(v4580), (extract<7:0>(v3919) ^ 0x59))
  t183 = concat(extract<63:8>(v4580), ((extract<7:0>(v3919) ^ 0x59) + 0x44))
  t184 = zext<?>(v4599)
  t185 = (v4597 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t186 = (v4602 >> 0xf)
  t187 = (v4540 + v4523)
  t188 = zext<?>(v4663)
  t189 = (v4661 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t190 = (v4666 >> 0xf)
  t191 = (v4611 ^ v4566)
  t192 = (v4682 * v4544)
  t193 = (v4675 ^ v4648)
  t194 = (v4693 * v4637)
  t195 = zext<?>(v4730)
  t196 = (v4728 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t197 = (v4733 >> 0xc)
  t198 = (v4742 ^ v4715)
  t199 = (v4749 * v4704)
  t200 = (v4700 ^ v4689)
  t201 = (v4778 + v4760)
  t202 = (v4756 ^ v4689)
  t203 = (v4806 ^ v4799)
  t204 = concat(0x0, ((v4820 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v4861)
  t206 = (v4859 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t207 = (v4864 >> 0x6)
  t208 = (v4873 ^ v4846)
  t209 = (v4984 * v4835)
  t210 = (v4991 ^ v4689)
  t211 = (v5002 ^ v4995)
  t212 = concat(0x0, ((v5016 == 0) ? 0x1 : 0x0))
  t213 = (v5011 | v4815)
  t214 = zext<?>(v5062)
  t215 = (v5060 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t216 = (v5065 >> 0x8)
  t217 = (v5074 ^ v5047)
  t218 = (v5081 * v5038)
  t219 = (v5088 ^ v4689)
  t220 = (v5099 ^ v5092)
  t221 = concat(0x0, ((v5113 == 0) ? 0x1 : 0x0))
  t222 = (v5108 | v5031)
  t223 = concat(0x0, ((v5140 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v5172)
  t225 = (v5170 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t226 = (v5175 >> 0x8)
  t227 = zext<?>(v5234)
  t228 = (v5232 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t229 = (v5237 >> 0x6)
  t230 = (v5184 ^ v5157)
  t231 = (v5253 * v5144)
  t232 = (v5246 ^ v5219)
  t233 = (v5264 * v5206)
  t234 = (v5260 ^ v5271)
  t235 = zext<?>(v5308)
  t236 = (v5306 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t237 = (v5311 >> 0xe)
  t238 = (v5327 ^ v5275)
  t239 = (v5320 ^ v5293)
  t240 = (v5349 * v5282)
  t241 = (v5356 ^ v5271)
  t242 = (v5367 ^ v5360)
  t243 = concat(0x0, ((v5381 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v5422)
  t245 = (v5420 >> (zext<64>(((extract<7:0>(v3919) ^ 0x59) + 0x44)) & 0x3f))
  t246 = (v5425 >> 0xf)
  t247 = (v5434 ^ v5407)
  t248 = (v5441 * v5396)
  t249 = (v5448 ^ v5271)
  t250 = (v5459 ^ v5452)
  t251 = (v5376 | v5336)
  t252 = (v5479 | v5461)
  t253 = concat(0x0, ((v5498 == 0) ? 0x1 : 0x0))
  t254 = zext<?>(v5502)
  t255 = (v5521 * v5503)
  t256 = concat(0x0, (((~(v5540) & ~(v5544)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v5587)
  t258 = concat(extract<63:8>(v5588), (extract<7:0>(v5536) ^ 0x9b))
  t259 = concat(extract<63:8>(v5588), ((extract<7:0>(v5536) ^ 0x9b) + 0xe2))
  t260 = zext<?>(v5607)
  t261 = (v5605 >> (zext<64>(((extract<7:0>(v5536) ^ 0x9b) + 0xe2)) & 0x3f))
  t262 = (v5610 >> 0xf)
  t263 = (v5619 ^ v5574)
  t264 = (v5626 * v5561)
  t265 = zext<?>(v5663)
  t266 = (v5661 >> (zext<64>(((extract<7:0>(v5536) ^ 0x9b) + 0xe2)) & 0x3f))
  t267 = (v5666 >> 0x9)
  t268 = (v5675 ^ v5648)
  t269 = (v5682 * v5637)
  t270 = (v5633 ^ v5689)
  t271 = (v5700 ^ v5693)
  t272 = zext<?>(v5737)
  t273 = (v5735 >> (zext<64>(((extract<7:0>(v5536) ^ 0x9b) + 0xe2)) & 0x3f))
  t274 = (v5740 >> 0x6)
  t275 = (v5749 ^ v5722)
  t276 = (v5756 * v5709)
  t277 = (v5763 ^ v5689)
  t278 = (v5774 ^ v5767)
  t279 = zext<?>(v5783)
  t280 = zext<?>(v5786)
  t281 = zext<?>(v5795)
  t282 = (v5809 - v5523)
  t283 = (v5813 * v5796)
  t284 = (v5776 | v5702)
  t285 = concat(0x6671cd2e328ff5, ((v5830 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v5862)
  t287 = (v5860 >> (zext<64>(((extract<7:0>(v5536) ^ 0x9b) + 0xe2)) & 0x3f))
  t288 = (v5865 >> 0x3)
  t289 = (v5874 ^ v5847)
  t290 = (v5881 * v5834)
  t291 = concat(0x0, ((((~(v5540) & ~(v5544)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0)))
  t292 = (v5888 ^ v5689)
  t293 = concat(0x0, ((v5921 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v5928)
  t295 = zext<?>(v5957)
  t296 = (v5955 >> (zext<64>(((extract<7:0>(v5536) ^ 0x9b) + 0xe2)) & 0x3f))
  t297 = (v5960 >> 0x6)
  t298 = zext<?>(v5976)
  t299 = (v5969 ^ v5942)
  t300 = (v5995 * v5931)
  t301 = (v6002 ^ v5689)
  t302 = (v5821 + v5811)
  t303 = (v6032 - v6024)
  t304 = (v6042 + v6034)
  t305 = (v6044 * v5977)
  t306 = (v6062 ^ v6058)
  t307 = (v6064 * v6058)
  t308 = (v6075 >> 0x3c)
  t309 = zext<?>(v6084)
  t310 = concat(extract<63:8>(v6085), (extract<7:0>(v5536) ^ 0xd2))
  t311 = concat(extract<63:8>(v6085), ((extract<7:0>(v5536) ^ 0xd2) + 0x97))
  t312 = zext<?>(v6104)
  t313 = (v6102 >> (zext<64>(((extract<7:0>(v5536) ^ 0xd2) + 0x97)) & 0x3f))
  t314 = zext<?>(v6114)
  t315 = (v6107 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t316 = (v6056 + v6024)
  t317 = (v6136 ^ v6134)
  t318 = (v6138 * v6134)
  t319 = (v6149 >> 0x3c)
  t320 = zext<?>(v6160)
  t321 = (v6158 >> (zext<64>(((extract<7:0>(v5536) ^ 0xd2) + 0x97)) & 0x3f))
  t322 = zext<?>(v6170)
  t323 = (v6163 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t324 = (v6117 ^ v6071)
  t325 = (v6180 * v6058)
  t326 = (v6173 ^ v6145)
  t327 = (v6191 * v6134)
  t328 = (v6187 ^ v6198)
  t329 = (v6211 ^ v6209)
  t330 = (v6213 * v6209)
  t331 = (v6224 >> 0x3c)
  t332 = zext<?>(v6235)
  t333 = (v6233 >> (zext<64>(((extract<7:0>(v5536) ^ 0xd2) + 0x97)) & 0x3f))
  t334 = zext<?>(v6245)
  t335 = (v6238 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t336 = (v6255 ^ v6202)
  t337 = (v6248 ^ v6220)
  t338 = (v6264 * v6209)
  t339 = (v6271 ^ v6198)
  t340 = (v6282 ^ v6275)
  t341 = zext<?>(v6295)
  t342 = concat(extract<63:8>(v6296), (extract<7:0>(v6293) ^ 0x1))
  t343 = zext<?>(v6309)
  t344 = concat(extract<63:8>(v6275), (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0))
  t345 = concat(extract<63:8>(v6310), (extract<7:0>(v6293) & (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0)))
  t346 = (v6321 - v6132)
  t347 = zext<?>(v6334)
  t348 = (v6323 * v6335)
  t349 = (v6291 | v6257)
  t350 = concat(extract<63:8>(v6145), ((v6370 == 1) ? 0x1 : 0x0))
  t351 = (v6387 ^ v6385)
  t352 = (v6389 * v6385)
  t353 = (v6400 >> 0x3c)
  t354 = zext<?>(v6411)
  t355 = (v6409 >> (zext<64>(((extract<7:0>(v5536) ^ 0xd2) + 0x97)) & 0x3f))
  t356 = zext<?>(v6421)
  t357 = (v6414 >> (zext<64>(extract<7:0>(v6402)) & 0x3f))
  t358 = (v6424 ^ v6396)
  t359 = (v6431 * v6385)
  t360 = concat(extract<63:8>(v6145), (((v6370 == 1) ? 0x1 : 0x0) & (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0)))
  t361 = (v6438 ^ v6198)
  t362 = (v6456 ^ v6449)
  t363 = concat(0x0, ((v6470 == 1) ? 0x1 : 0x0))
  t364 = (v6489 ^ v6487)
  t365 = (v6491 * v6487)
  t366 = (v6502 >> 0x3c)
  t367 = zext<?>(v6513)
  t368 = (v6511 >> (zext<64>(((extract<7:0>(v5536) ^ 0xd2) + 0x97)) & 0x3f))
  t369 = zext<?>(v6523)
  t370 = (v6516 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
  t371 = zext<?>(v6534)
  t372 = zext<?>(v6537)
  t373 = (v6526 ^ v6498)
  t374 = (v6558 * v6487)
  t375 = (v6565 ^ v6198)
  t376 = (v6587 - v6331)
  t377 = (v6589 - v6352)
  t378 = (v6618 + v6610)
  t379 = zext<?>(v6656)
  t380 = concat(extract<63:8>(v6657), (extract<7:0>(v6654) ^ 0x89))
  t381 = concat(extract<63:8>(v6657), ((extract<7:0>(v6654) ^ 0x89) + 0x74))
  t382 = zext<?>(v6676)
  t383 = (v6674 >> (zext<64>(((extract<7:0>(v6654) ^ 0x89) + 0x74)) & 0x3f))
  t384 = (v6679 >> 0x7)
  t385 = (v6688 ^ v6641)
  t386 = (v6695 * v6628)
  t387 = zext<?>(v6732)
  t388 = (v6730 >> (zext<64>(((extract<7:0>(v6654) ^ 0x89) + 0x74)) & 0x3f))
  t389 = (v6735 >> 0x2)
  t390 = (v6744 ^ v6717)
  t391 = (v6751 * v6706)
  t392 = (v6702 ^ v6758)
  t393 = (v6769 ^ v6762)
  t394 = zext<?>(v6804)
  t395 = (v6802 >> (zext<64>(((extract<7:0>(v6654) ^ 0x89) + 0x74)) & 0x3f))
  t396 = (v6807 >> 0xe)
  t397 = (v6816 ^ v6789)
  t398 = (v6823 * v6778)
  t399 = (v6830 ^ v6758)
  t400 = (v6841 ^ v6834)
  t401 = (v6620 * v6545)
  t402 = concat(extract<63:8>(v6545), (((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v6856)
  t404 = concat(extract<63:8>(v6857), ((((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6654)))
  t405 = (v6866 + v6850)
  t406 = (v6868 + v6597)
  t407 = (v6884 - v6876)
  t408 = zext<?>(v6895)
  t409 = (v6886 * v6896)
  t410 = (v6843 | v6771)
  t411 = concat(extract<63:8>(v6834), ((v6918 == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v6957)
  t413 = (v6955 >> (zext<64>(((extract<7:0>(v6654) ^ 0x89) + 0x74)) & 0x3f))
  t414 = (v6960 >> 0xe)
  t415 = (v6969 ^ v6942)
  t416 = (v6976 * v6922)
  t417 = concat(extract<63:8>(v6834), (((v6918 == 1) ? 0x1 : 0x0) & (((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0)))
  t418 = (v6983 ^ v6758)
  t419 = concat(0x0, ((v7016 == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v7050)
  t421 = (v7048 >> (zext<64>(((extract<7:0>(v6654) ^ 0x89) + 0x74)) & 0x3f))
  t422 = (v7053 >> 0x9)
  t423 = zext<?>(v7070)
  t424 = zext<?>(v7073)
  t425 = (v7062 ^ v7035)
  t426 = (v7081 * v7026)
  t427 = (v7088 ^ v6758)
  t428 = (v7099 - v6331)
  t429 = (v7101 - v6348)
  t430 = (v7109 - v6850)
  t431 = (v7117 - v6909)
  t432 = (v7133 + v7125)
  t433 = (v6876 + v4882)
  t434 = (v7143 + v6909)
  t435 = (v7159 + v7151)
  t436 = (v7135 * v7074)
  t437 = (v7161 + v7169)
  t438 = (v7192 ^ v7194)
  t439 = zext<?>(v7203)
  t440 = concat(extract<63:8>(v7204), (extract<7:0>(v7194) ^ 0x90))
  t441 = concat(extract<63:8>(v7204), ((extract<7:0>(v7194) ^ 0x90) + 0x65))
  t442 = concat(extract<63:8>(v6909), ((v4018 == 1) ? 0x1 : 0x0))
  t443 = concat(extract<63:8>(v6834), (extract<7:0>(v6293) ^ 0x1))
  t444 = concat(extract<63:8>(v6834), ((extract<7:0>(v6293) ^ 0x1) | ((v4018 == 1) ? 0x1 : 0x0)))
  t445 = concat(extract<63:8>(v7253), (v6894 | ((extract<7:0>(v6293) ^ 0x1) | ((v4018 == 1) ? 0x1 : 0x0))))
  t446 = zext<?>(v7262)
  t447 = zext<?>(v7266)
  t448 = zext<?>(v7269)
  t449 = (v7270 | v7074)
  t450 = (v7288 | v6538)
  t451 = (v7232 * v7295)
  t452 = (v7325 - v7196)
  t453 = (v7335 + v7327)
  t454 = (v7345 + v7196)
  t455 = (v7337 * v7295)
  t456 = (v7347 + v7355)
  t457 = (v7074 | v7251)
  t458 = (v7374 | v6365)
  t459 = concat(extract<63:8>(v6834), ((v7381 == 0) ? 0x1 : 0x0))
  t460 = concat(extract<63:8>(v6834), (((v7381 == 0) ? 0x1 : 0x0) | ((v4018 == 1) ? 0x1 : 0x0)))
  t461 = concat(extract<63:8>(v6834), ((((v7381 == 0) ? 0x1 : 0x0) | ((v4018 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v6293) ^ 0x1) | ((v4018 == 1) ? 0x1 : 0x0))))
  t462 = zext<?>(v7400)
  t463 = (v7401 | v7367)
  t464 = (v7410 * v4397)
  t465 = (v7412 * v7403)
  t466 = (v7416 + v4412)
  t467 = (v7489 * v7295)
  t468 = (v7551 | v5329)
  t469 = concat(0x0, ((v7558 == 1) ? 0x1 : 0x0))
  t470 = zext<?>(v7570)
  t471 = (v7578 | v5115)
  t472 = (v7580 | v4822)
  t473 = (v7587 | v7571)
  t474 = (v7601 | v5977)
  t475 = (v7594 | v7603)
  t476 = (v7621 * v7536)
  t477 = (v7524 - v7630)
  t478 = (v7644 * v6335)
  t479 = (v7628 - v7630)
  t480 = (v7656 - v7652)
  t481 = (v7672 | v6896)
  t482 = (v7664 * v7674)
  t483 = (v7687 + v7634)
  t484 = (v7630 + v7530)
  t485 = (v7691 - v7652)
  t486 = (v7699 + v7652)
  t487 = (v7707 - v7681)
  t488 = (v7715 + v7681)
  t489 = (v7723 * v7074)
  t490 = (v7731 + v7739)
  t491 = (v7751 * v3906)
  t492 = (v7753 * v7403)
  t493 = (v7757 + v4090)
  t494 = (v7771 * v7295)
  t495 = (v8033 * v8041)
  t496 = (v8043 + v8022)
  t497 = (v8057 - v8047)
  t498 = (v8059 + v6569)
  t499 = (v8075 - v8047)
  t500 = (v8077 * v8085)
  t501 = (v8047 + v8087)
  t502 = (v8067 - v8087)
  t503 = (v8107 + v8099)
  t504 = (v8109 * v8117)
  t505 = (v8119 + v8091)
  t506 = (v8029 - v8123)
  t507 = (v8131 * v8139)
  t508 = (v8141 + v8123)
  t509 = (v8055 + v8164)
  t510 = (v8172 - v8166)
  t511 = (v8174 * v8041)
  t512 = (v8182 + v8166)
  t513 = (v8194 - v8186)
  t514 = (v8196 * v8085)
  t515 = (v8204 + v8186)
  t516 = (v8170 - v8208)
  t517 = (v8224 + v8208)
  t518 = (v8216 * v8139)
  t519 = (v8226 + v8234)
  t520 = (v8257 + v8168)
  t521 = (v8168 + v8267)
  t522 = (v7092 - v8267)
  t523 = (v8279 - v8269)
  t524 = (v8281 * v8085)
  t525 = (v8271 - v8289)
  t526 = (v8301 + v8293)
  t527 = (v8289 + v8269)
  t528 = (v8319 + v8311)
  t529 = (v8303 * v8139)
  t530 = (v8321 + v8329)
  t531 = (v8352 + v6006)
  t532 = (v8354 * v5977)
  t533 = (v8259 + v8362)
  t534 = (v8385 * v8041)
  t535 = (v8391 + v8387)
  t536 = (v8393 * v8085)
  t537 = (v8387 - v8401)
  t538 = (v8413 + v8405)
  t539 = (v8415 * v6335)
  t540 = (v8405 - v8423)
  t541 = (v8435 + v8427)
  t542 = (v8437 * v8117)
  t543 = (v8427 - v8445)
  t544 = (v8457 + v8449)
  t545 = (v8459 * v6896)
  t546 = (v8041 * v8471)
  t547 = (v8449 - v8467)
  t548 = (v8477 + v8471)
  t549 = (v8485 * v8139)
  t550 = (v8473 + v8164)
  t551 = (v8497 + v8401)
  t552 = (v8505 + v8423)
  t553 = (v8513 + v8445)
  t554 = (v8521 + v8467)
  t555 = (v8529 + v8493)
  t556 = (v8545 + v8537)
  t557 = (v8547 + v7902)
  t558 = (v8731 * v8729)
  t559 = (v8737 >> 0x20)
  t560 = (v8746 >> 0x3c)
  t561 = (v8739 >> (zext<64>(extract<7:0>(v8748)) & 0x3f))
  t562 = (v8755 ^ v8733)
  t563 = (v8764 * v8729)
  t564 = (v8771 ^ v8725)
  t565 = (v8727 << 0x30)
  t566 = (v8782 | v8621)
  t567 = (v8796 * v8775)
  t568 = -(v8798)
  t569 = (v8814 * v8775)
  t570 = (v8820 ^ v8725)
  t571 = (v8822 ^ v8816)
  t572 = (v8836 * v8775)
  t573 = (v8842 - v8838)
  t574 = (v8908 * v8906)
  t575 = (v8914 >> 0x20)
  t576 = (v8923 >> 0x3c)
  t577 = (v8916 >> (zext<64>(extract<7:0>(v8925)) & 0x3f))
  t578 = (v8932 ^ v8910)
  t579 = (v8939 * v8906)
  t580 = (v8946 ^ v8904)
  t581 = (v8957 * v8950)
  t582 = (v8963 ^ v8959)
  t583 = (v8972 * v8950)
  t584 = (v8978 ^ v8974)
  t585 = (v8987 * v8950)
  t586 = (v8993 ^ v8989)
  t587 = (v9012 * v8902)
  t588 = extract<127:64>((zext<?>(v9012) * zext<?>(v8902)))
  t589 = extract<63:0>(bvudiv(concat(v9015, v9014), 0x0))
  t590 = extract<63:0>(bvurem(concat(v9015, v9014), 0x0))
  t591 = extract<63:56>(v2048)
  t592 = extract<55:48>(v2048)
  t593 = extract<47:40>(v2048)
  t594 = extract<39:32>(v2048)
  t595 = extract<31:24>(v2048)
  t596 = extract<23:16>(v2048)
  t597 = extract<15:8>(v2048)
  t598 = extract<63:56>(v2050)
  t599 = extract<55:48>(v2050)
  t600 = extract<47:40>(v2050)
  t601 = extract<39:32>(v2050)
  t602 = extract<31:24>(v2050)
  t603 = extract<23:16>(v2050)
  t604 = extract<15:8>(v2050)
  t605 = extract<63:56>(v2054)
  t606 = extract<55:48>(v2054)
  t607 = extract<47:40>(v2054)
  t608 = extract<39:32>(v2054)
  t609 = extract<31:24>(v2054)
  t610 = extract<23:16>(v2054)
  t611 = extract<15:8>(v2054)
  t612 = extract<63:56>(v2058)
  t613 = extract<55:48>(v2058)
  t614 = extract<47:40>(v2058)
  t615 = extract<39:32>(v2058)
  t616 = extract<31:24>(v2058)
  t617 = extract<23:16>(v2058)
  t618 = extract<15:8>(v2058)
  t619 = extract<63:56>(v2056)
  t620 = extract<55:48>(v2056)
  t621 = extract<47:40>(v2056)
  t622 = extract<39:32>(v2056)
  t623 = extract<31:24>(v2056)
  t624 = extract<23:16>(v2056)
  t625 = extract<15:8>(v2056)
  t626 = extract<63:56>(v2051)
  t627 = extract<55:48>(v2051)
  t628 = extract<47:40>(v2051)
  t629 = extract<39:32>(v2051)
  t630 = extract<31:24>(v2051)
  t631 = extract<23:16>(v2051)
  t632 = extract<15:8>(v2051)
  t633 = extract<63:56>(v2053)
  t634 = extract<55:48>(v2053)
  t635 = extract<47:40>(v2053)
  t636 = extract<39:32>(v2053)
  t637 = extract<31:24>(v2053)
  t638 = extract<23:16>(v2053)
  t639 = extract<15:8>(v2053)
  t640 = extract<63:56>(v2055)
  t641 = extract<55:48>(v2055)
  t642 = extract<47:40>(v2055)
  t643 = extract<39:32>(v2055)
  t644 = extract<31:24>(v2055)
  t645 = extract<23:16>(v2055)
  t646 = extract<15:8>(v2055)
  t647 = extract<63:56>(v2057)
  t648 = extract<55:48>(v2057)
  t649 = extract<47:40>(v2057)
  t650 = extract<39:32>(v2057)
  t651 = extract<31:24>(v2057)
  t652 = extract<23:16>(v2057)
  t653 = extract<15:8>(v2057)
  t654 = extract<63:56>(v2403)
  t655 = extract<55:48>(v2403)
  t656 = extract<47:40>(v2403)
  t657 = extract<39:32>(v2403)
  t658 = extract<31:24>(v2403)
  t659 = extract<23:16>(v2403)
  t660 = extract<15:8>(v2403)
  t661 = extract<63:56>(v2059)
  t662 = extract<55:48>(v2059)
  t663 = extract<47:40>(v2059)
  t664 = extract<39:32>(v2059)
  t665 = extract<31:24>(v2059)
  t666 = extract<23:16>(v2059)
  t667 = extract<15:8>(v2059)
  t668 = extract<63:56>(v2049)
  t669 = extract<55:48>(v2049)
  t670 = extract<47:40>(v2049)
  t671 = extract<39:32>(v2049)
  t672 = extract<31:24>(v2049)
  t673 = extract<23:16>(v2049)
  t674 = extract<15:8>(v2049)
  t675 = extract<31:0>(v2805)
  t676 = extract<31:0>(v2874)
  t677 = extract<31:0>(v2979)
  t678 = (v3018 - v3025)
  t679 = extract<31:0>(v3068)
  t680 = (v3107 - v3114)
  t681 = extract<31:0>(v3148)
  t682 = (v3187 - v3194)
  t683 = extract<31:0>(v3248)
  t684 = extract<31:0>(v3319)
  t685 = extract<31:0>(v3391)
  t686 = extract<31:0>(v3479)
  t687 = (v3518 - v3525)
  t688 = extract<31:0>(v3559)
  t689 = (0x1 & ((v3451 == 1) ? 0x1 : 0x0))
  t690 = zext<?>(v3587)
  t691 = (extract<31:0>(v3542) & v3588)
  t692 = extract<63:56>(v3687)
  t693 = extract<55:48>(v3687)
  t694 = extract<47:40>(v3687)
  t695 = extract<39:32>(v3687)
  t696 = extract<31:24>(v3687)
  t697 = extract<23:16>(v3687)
  t698 = extract<15:8>(v3687)
  t699 = extract<63:56>(v3712)
  t700 = extract<55:48>(v3712)
  t701 = extract<47:40>(v3712)
  t702 = extract<39:32>(v3712)
  t703 = extract<31:24>(v3712)
  t704 = extract<23:16>(v3712)
  t705 = extract<15:8>(v3712)
  t706 = extract<63:56>(v3754)
  t707 = extract<55:48>(v3754)
  t708 = extract<47:40>(v3754)
  t709 = extract<39:32>(v3754)
  t710 = extract<31:24>(v3754)
  t711 = extract<23:16>(v3754)
  t712 = extract<15:8>(v3754)
  t713 = extract<63:56>(v3826)
  t714 = extract<55:48>(v3826)
  t715 = extract<47:40>(v3826)
  t716 = extract<39:32>(v3826)
  t717 = extract<31:24>(v3826)
  t718 = extract<23:16>(v3826)
  t719 = extract<15:8>(v3826)
  t720 = extract<63:56>(v3877)
  t721 = extract<55:48>(v3877)
  t722 = extract<47:40>(v3877)
  t723 = extract<39:32>(v3877)
  t724 = extract<31:24>(v3877)
  t725 = extract<23:16>(v3877)
  t726 = extract<15:8>(v3877)
  t727 = extract<63:56>(v3906)
  t728 = extract<55:48>(v3906)
  t729 = extract<47:40>(v3906)
  t730 = extract<39:32>(v3906)
  t731 = extract<31:24>(v3906)
  t732 = extract<23:16>(v3906)
  t733 = extract<15:8>(v3906)
  t734 = (v3934 - v3925)
  t735 = extract<31:0>(v3943)
  t736 = (v3958 + zext<?>(v3952))
  t737 = (v3919 - v3984)
  t738 = (v3919 - v4000)
  t739 = (v3919 - v4014)
  t740 = ((v4018 == 1) ? 0x1 : 0x0)
  t741 = (((v4018 == 1) ? 0x1 : 0x0) | (((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0))
  t742 = zext<?>(v4037)
  t743 = extract<63:56>(v4053)
  t744 = extract<55:48>(v4053)
  t745 = extract<47:40>(v4053)
  t746 = extract<39:32>(v4053)
  t747 = extract<31:24>(v4053)
  t748 = extract<23:16>(v4053)
  t749 = extract<15:8>(v4053)
  t750 = extract<31:0>(v3919)
  t751 = (v4068 ^ 0xe6f4f2bb)
  t752 = (v4071 + 0x4b190920)
  t753 = extract<63:56>(v4090)
  t754 = extract<55:48>(v4090)
  t755 = extract<47:40>(v4090)
  t756 = extract<39:32>(v4090)
  t757 = extract<31:24>(v4090)
  t758 = extract<23:16>(v4090)
  t759 = extract<15:8>(v4090)
  t760 = (v4122 - 0x14)
  t761 = (extract<31:0>(v4107) + zext<?>(v4131))
  t762 = extract<63:56>(v4170)
  t763 = extract<55:48>(v4170)
  t764 = extract<47:40>(v4170)
  t765 = extract<39:32>(v4170)
  t766 = extract<31:24>(v4170)
  t767 = extract<23:16>(v4170)
  t768 = extract<15:8>(v4170)
  t769 = (v4193 - 0x38)
  t770 = (extract<31:0>(v3943) + zext<?>(v4202))
  t771 = extract<63:56>(v4284)
  t772 = extract<55:48>(v4284)
  t773 = extract<47:40>(v4284)
  t774 = extract<39:32>(v4284)
  t775 = extract<31:24>(v4284)
  t776 = extract<23:16>(v4284)
  t777 = extract<15:8>(v4284)
  t778 = extract<63:56>(v4353)
  t779 = extract<55:48>(v4353)
  t780 = extract<47:40>(v4353)
  t781 = extract<39:32>(v4353)
  t782 = extract<31:24>(v4353)
  t783 = extract<23:16>(v4353)
  t784 = extract<15:8>(v4353)
  t785 = extract<63:56>(v4382)
  t786 = extract<55:48>(v4382)
  t787 = extract<47:40>(v4382)
  t788 = extract<39:32>(v4382)
  t789 = extract<31:24>(v4382)
  t790 = extract<23:16>(v4382)
  t791 = extract<15:8>(v4382)
  t792 = extract<63:56>(v4397)
  t793 = extract<55:48>(v4397)
  t794 = extract<47:40>(v4397)
  t795 = extract<39:32>(v4397)
  t796 = extract<31:24>(v4397)
  t797 = extract<23:16>(v4397)
  t798 = extract<15:8>(v4397)
  t799 = extract<63:56>(v4412)
  t800 = extract<55:48>(v4412)
  t801 = extract<47:40>(v4412)
  t802 = extract<39:32>(v4412)
  t803 = extract<31:24>(v4412)
  t804 = extract<23:16>(v4412)
  t805 = extract<15:8>(v4412)
  t806 = (v4438 - 0x8)
  t807 = (extract<31:0>(v4429) + zext<?>(v4447))
  t808 = extract<63:56>(v4469)
  t809 = extract<55:48>(v4469)
  t810 = extract<47:40>(v4469)
  t811 = extract<39:32>(v4469)
  t812 = extract<31:24>(v4469)
  t813 = extract<23:16>(v4469)
  t814 = extract<15:8>(v4469)
  t815 = extract<63:56>(v4495)
  t816 = extract<55:48>(v4495)
  t817 = extract<47:40>(v4495)
  t818 = extract<39:32>(v4495)
  t819 = extract<31:24>(v4495)
  t820 = extract<23:16>(v4495)
  t821 = extract<15:8>(v4495)
  t822 = extract<63:56>(v3919)
  t823 = extract<55:48>(v3919)
  t824 = extract<47:40>(v3919)
  t825 = extract<39:32>(v3919)
  t826 = extract<31:24>(v3919)
  t827 = extract<23:16>(v3919)
  t828 = extract<15:8>(v3919)
  t829 = extract<31:0>(v4589)
  t830 = extract<63:56>(v4618)
  t831 = extract<55:48>(v4618)
  t832 = extract<47:40>(v4618)
  t833 = extract<39:32>(v4618)
  t834 = extract<31:24>(v4618)
  t835 = extract<23:16>(v4618)
  t836 = extract<15:8>(v4618)
  t837 = extract<63:56>(v4760)
  t838 = extract<55:48>(v4760)
  t839 = extract<47:40>(v4760)
  t840 = extract<39:32>(v4760)
  t841 = extract<31:24>(v4760)
  t842 = extract<23:16>(v4760)
  t843 = extract<15:8>(v4760)
  t844 = extract<63:56>(v4780)
  t845 = extract<55:48>(v4780)
  t846 = extract<47:40>(v4780)
  t847 = extract<39:32>(v4780)
  t848 = extract<31:24>(v4780)
  t849 = extract<23:16>(v4780)
  t850 = extract<15:8>(v4780)
  t851 = extract<63:56>(v4882)
  t852 = extract<55:48>(v4882)
  t853 = extract<47:40>(v4882)
  t854 = extract<39:32>(v4882)
  t855 = extract<31:24>(v4882)
  t856 = extract<23:16>(v4882)
  t857 = extract<15:8>(v4882)
  t858 = extract<63:56>(v4895)
  t859 = extract<55:48>(v4895)
  t860 = extract<47:40>(v4895)
  t861 = extract<39:32>(v4895)
  t862 = extract<31:24>(v4895)
  t863 = extract<23:16>(v4895)
  t864 = extract<15:8>(v4895)
  t865 = extract<63:56>(v4908)
  t866 = extract<55:48>(v4908)
  t867 = extract<47:40>(v4908)
  t868 = extract<39:32>(v4908)
  t869 = extract<31:24>(v4908)
  t870 = extract<23:16>(v4908)
  t871 = extract<15:8>(v4908)
  t872 = extract<63:56>(v4921)
  t873 = extract<55:48>(v4921)
  t874 = extract<47:40>(v4921)
  t875 = extract<39:32>(v4921)
  t876 = extract<31:24>(v4921)
  t877 = extract<23:16>(v4921)
  t878 = extract<15:8>(v4921)
  t879 = extract<63:56>(v4947)
  t880 = extract<55:48>(v4947)
  t881 = extract<47:40>(v4947)
  t882 = extract<39:32>(v4947)
  t883 = extract<31:24>(v4947)
  t884 = extract<23:16>(v4947)
  t885 = extract<15:8>(v4947)
  t886 = extract<31:24>(v4079)
  t887 = extract<23:16>(v4079)
  t888 = extract<15:8>(v4079)
  t889 = extract<7:0>(v4079)
  t890 = extract<63:56>(v5329)
  t891 = extract<55:48>(v5329)
  t892 = extract<47:40>(v5329)
  t893 = extract<39:32>(v5329)
  t894 = extract<31:24>(v5329)
  t895 = extract<23:16>(v5329)
  t896 = extract<15:8>(v5329)
  t897 = extract<63:56>(v5461)
  t898 = extract<55:48>(v5461)
  t899 = extract<47:40>(v5461)
  t900 = extract<39:32>(v5461)
  t901 = extract<31:24>(v5461)
  t902 = extract<23:16>(v5461)
  t903 = extract<15:8>(v5461)
  t904 = (extract<31:0>(v5142) & extract<31:0>(v5500))
  t905 = extract<63:56>(v5503)
  t906 = extract<55:48>(v5503)
  t907 = extract<47:40>(v5503)
  t908 = extract<39:32>(v5503)
  t909 = extract<31:24>(v5502)
  t910 = extract<23:16>(v5502)
  t911 = extract<15:8>(v5502)
  t912 = (v5536 - v5527)
  t913 = extract<31:0>(v5536)
  t914 = extract<31:0>(v5597)
  t915 = (v5783 & extract<31:0>(v5546))
  t916 = extract<7:0>(v5786)
  t917 = zext<?>(v5794)
  t918 = extract<63:56>(v5796)
  t919 = extract<55:48>(v5796)
  t920 = extract<47:40>(v5796)
  t921 = extract<39:32>(v5796)
  t922 = extract<31:24>(v5795)
  t923 = extract<23:16>(v5795)
  t924 = extract<15:8>(v5795)
  t925 = (v5899 - v5906)
  t926 = ((((~(v5540) & ~(v5544)) == 1) ? 0x1 : 0x0) & ((v5830 == 1) ? 0x1 : 0x0))
  t927 = zext<?>(v5927)
  t928 = (extract<31:0>(v5925) & v5928)
  t929 = extract<63:56>(v5977)
  t930 = extract<55:48>(v5977)
  t931 = extract<47:40>(v5977)
  t932 = extract<39:32>(v5977)
  t933 = extract<31:24>(v5976)
  t934 = extract<23:16>(v5976)
  t935 = extract<15:8>(v5976)
  t936 = extract<63:56>(v6006)
  t937 = extract<55:48>(v6006)
  t938 = extract<47:40>(v6006)
  t939 = extract<39:32>(v6006)
  t940 = extract<31:24>(v6006)
  t941 = extract<23:16>(v6006)
  t942 = extract<15:8>(v6006)
  t943 = extract<31:0>(v6094)
  t944 = extract<31:0>(v6077)
  t945 = extract<31:0>(v6151)
  t946 = extract<31:0>(v6226)
  t947 = extract<31:0>(v6293)
  t948 = (extract<7:0>(v6293) ^ 0x1)
  t949 = (extract<7:0>(v6293) & (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0))
  t950 = zext<?>(v6333)
  t951 = extract<63:56>(v6335)
  t952 = extract<55:48>(v6335)
  t953 = extract<47:40>(v6335)
  t954 = extract<39:32>(v6335)
  t955 = extract<31:24>(v6334)
  t956 = extract<23:16>(v6334)
  t957 = extract<15:8>(v6334)
  t958 = extract<63:56>(v6348)
  t959 = extract<55:48>(v6348)
  t960 = extract<47:40>(v6348)
  t961 = extract<39:32>(v6348)
  t962 = extract<31:24>(v6348)
  t963 = extract<23:16>(v6348)
  t964 = extract<15:8>(v6348)
  t965 = extract<63:56>(v6365)
  t966 = extract<55:48>(v6365)
  t967 = extract<47:40>(v6365)
  t968 = extract<39:32>(v6365)
  t969 = extract<31:24>(v6365)
  t970 = extract<23:16>(v6365)
  t971 = extract<15:8>(v6365)
  t972 = extract<31:0>(v6402)
  t973 = extract<63:56>(v6465)
  t974 = extract<55:48>(v6465)
  t975 = extract<47:40>(v6465)
  t976 = extract<39:32>(v6465)
  t977 = extract<31:24>(v6465)
  t978 = extract<23:16>(v6465)
  t979 = extract<15:8>(v6465)
  t980 = extract<31:0>(v6504)
  t981 = (((v6370 == 1) ? 0x1 : 0x0) & (((~(v4004) & ~(v4008)) == 1) ? 0x1 : 0x0))
  t982 = zext<?>(v6533)
  t983 = (extract<31:0>(v6485) & v6534)
  t984 = extract<63:56>(v6538)
  t985 = extract<55:48>(v6538)
  t986 = extract<47:40>(v6538)
  t987 = extract<39:32>(v6538)
  t988 = extract<31:24>(v6537)
  t989 = extract<23:16>(v6537)
  t990 = extract<15:8>(v6537)
  t991 = extract<63:56>(v6569)
  t992 = extract<55:48>(v6569)
  t993 = extract<47:40>(v6569)
  t994 = extract<39:32>(v6569)
  t995 = extract<31:24>(v6569)
  t996 = extract<23:16>(v6569)
  t997 = extract<15:8>(v6569)
  t998 = extract<63:56>(v6331)
  t999 = extract<55:48>(v6331)
  t1000 = extract<47:40>(v6331)
  t1001 = extract<39:32>(v6331)
  t1002 = extract<31:24>(v6331)
  t1003 = extract<23:16>(v6331)
  t1004 = extract<15:8>(v6331)
  t1005 = extract<31:0>(v6654)
  t1006 = extract<31:0>(v6666)
  t1007 = extract<31:0>(v6854)
  t1008 = ((((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6654))
  t1009 = zext<?>(v6894)
  t1010 = extract<63:56>(v6896)
  t1011 = extract<55:48>(v6896)
  t1012 = extract<47:40>(v6896)
  t1013 = extract<39:32>(v6896)
  t1014 = extract<31:24>(v6895)
  t1015 = extract<23:16>(v6895)
  t1016 = extract<15:8>(v6895)
  t1017 = (v6994 - v7001)
  t1018 = (((v6918 == 1) ? 0x1 : 0x0) & (((~(v3988) & ~(v3992)) == 1) ? 0x1 : 0x0))
  t1019 = zext<?>(v7069)
  t1020 = (extract<31:0>(v7024) & v7070)
  t1021 = extract<63:56>(v7173)
  t1022 = extract<55:48>(v7173)
  t1023 = extract<47:40>(v7173)
  t1024 = extract<39:32>(v7173)
  t1025 = extract<31:24>(v7173)
  t1026 = extract<23:16>(v7173)
  t1027 = extract<15:8>(v7173)
  t1028 = extract<31:0>(v7194)
  t1029 = extract<31:0>(v7244)
  t1030 = (v6894 | ((extract<7:0>(v6293) ^ 0x1) | ((v4018 == 1) ? 0x1 : 0x0)))
  t1031 = zext<?>(v7265)
  t1032 = (v7266 & 0x1)
  t1033 = extract<63:56>(v7074)
  t1034 = extract<55:48>(v7074)
  t1035 = extract<47:40>(v7074)
  t1036 = extract<39:32>(v7074)
  t1037 = extract<31:24>(v7073)
  t1038 = extract<23:16>(v7073)
  t1039 = extract<15:8>(v7073)
  t1040 = extract<63:56>(v7306)
  t1041 = extract<55:48>(v7306)
  t1042 = extract<47:40>(v7306)
  t1043 = extract<39:32>(v7306)
  t1044 = extract<31:24>(v7306)
  t1045 = extract<23:16>(v7306)
  t1046 = extract<15:8>(v7306)
  t1047 = ((((v7381 == 0) ? 0x1 : 0x0) | ((v4018 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v6293) ^ 0x1) | ((v4018 == 1) ? 0x1 : 0x0)))
  t1048 = zext<?>(v7399)
  t1049 = extract<63:56>(v7501)
  t1050 = extract<55:48>(v7501)
  t1051 = extract<47:40>(v7501)
  t1052 = extract<39:32>(v7501)
  t1053 = extract<31:24>(v7501)
  t1054 = extract<23:16>(v7501)
  t1055 = extract<15:8>(v7501)
  t1056 = (extract<31:0>(v7568) & extract<31:0>(v7566))
  t1057 = extract<63:56>(v7603)
  t1058 = extract<55:48>(v7603)
  t1059 = extract<47:40>(v7603)
  t1060 = extract<39:32>(v7603)
  t1061 = extract<31:24>(v7603)
  t1062 = extract<23:16>(v7603)
  t1063 = extract<15:8>(v7603)
  t1064 = extract<63:56>(v7851)
  t1065 = extract<55:48>(v7851)
  t1066 = extract<47:40>(v7851)
  t1067 = extract<39:32>(v7851)
  t1068 = extract<31:24>(v7851)
  t1069 = extract<23:16>(v7851)
  t1070 = extract<15:8>(v7851)
  t1071 = extract<63:56>(v7902)
  t1072 = extract<55:48>(v7902)
  t1073 = extract<47:40>(v7902)
  t1074 = extract<39:32>(v7902)
  t1075 = extract<31:24>(v7902)
  t1076 = extract<23:16>(v7902)
  t1077 = extract<15:8>(v7902)
  t1078 = extract<63:56>(v7915)
  t1079 = extract<55:48>(v7915)
  t1080 = extract<47:40>(v7915)
  t1081 = extract<39:32>(v7915)
  t1082 = extract<31:24>(v7915)
  t1083 = extract<23:16>(v7915)
  t1084 = extract<15:8>(v7915)
  t1085 = extract<63:56>(v7359)
  t1086 = extract<55:48>(v7359)
  t1087 = extract<47:40>(v7359)
  t1088 = extract<39:32>(v7359)
  t1089 = extract<31:24>(v7359)
  t1090 = extract<23:16>(v7359)
  t1091 = extract<15:8>(v7359)
  t1092 = extract<63:56>(v7420)
  t1093 = extract<55:48>(v7420)
  t1094 = extract<47:40>(v7420)
  t1095 = extract<39:32>(v7420)
  t1096 = extract<31:24>(v7420)
  t1097 = extract<23:16>(v7420)
  t1098 = extract<15:8>(v7420)
  t1099 = extract<63:56>(v7950)
  t1100 = extract<55:48>(v7950)
  t1101 = extract<47:40>(v7950)
  t1102 = extract<39:32>(v7950)
  t1103 = extract<31:24>(v7950)
  t1104 = extract<23:16>(v7950)
  t1105 = extract<15:8>(v7950)
  t1106 = extract<63:56>(v7743)
  t1107 = extract<55:48>(v7743)
  t1108 = extract<47:40>(v7743)
  t1109 = extract<39:32>(v7743)
  t1110 = extract<31:24>(v7743)
  t1111 = extract<23:16>(v7743)
  t1112 = extract<15:8>(v7743)
  t1113 = extract<63:56>(v7761)
  t1114 = extract<55:48>(v7761)
  t1115 = extract<47:40>(v7761)
  t1116 = extract<39:32>(v7761)
  t1117 = extract<31:24>(v7761)
  t1118 = extract<23:16>(v7761)
  t1119 = extract<15:8>(v7761)
  t1120 = extract<63:56>(v7783)
  t1121 = extract<55:48>(v7783)
  t1122 = extract<47:40>(v7783)
  t1123 = extract<39:32>(v7783)
  t1124 = extract<31:24>(v7783)
  t1125 = extract<23:16>(v7783)
  t1126 = extract<15:8>(v7783)
  t1127 = extract<63:56>(v8145)
  t1128 = extract<55:48>(v8145)
  t1129 = extract<47:40>(v8145)
  t1130 = extract<39:32>(v8145)
  t1131 = extract<31:24>(v8145)
  t1132 = extract<23:16>(v8145)
  t1133 = extract<15:8>(v8145)
  t1134 = extract<63:56>(v8238)
  t1135 = extract<55:48>(v8238)
  t1136 = extract<47:40>(v8238)
  t1137 = extract<39:32>(v8238)
  t1138 = extract<31:24>(v8238)
  t1139 = extract<23:16>(v8238)
  t1140 = extract<15:8>(v8238)
  t1141 = extract<63:56>(v8333)
  t1142 = extract<55:48>(v8333)
  t1143 = extract<47:40>(v8333)
  t1144 = extract<39:32>(v8333)
  t1145 = extract<31:24>(v8333)
  t1146 = extract<23:16>(v8333)
  t1147 = extract<15:8>(v8333)
  t1148 = extract<63:56>(v8366)
  t1149 = extract<55:48>(v8366)
  t1150 = extract<47:40>(v8366)
  t1151 = extract<39:32>(v8366)
  t1152 = extract<31:24>(v8366)
  t1153 = extract<23:16>(v8366)
  t1154 = extract<15:8>(v8366)
  t1155 = extract<63:56>(v8603)
  t1156 = extract<55:48>(v8603)
  t1157 = extract<47:40>(v8603)
  t1158 = extract<39:32>(v8603)
  t1159 = extract<31:24>(v8603)
  t1160 = extract<23:16>(v8603)
  t1161 = extract<15:8>(v8603)
  t1162 = extract<63:56>(v8611)
  t1163 = extract<55:48>(v8611)
  t1164 = extract<47:40>(v8611)
  t1165 = extract<39:32>(v8611)
  t1166 = extract<31:24>(v8611)
  t1167 = extract<23:16>(v8611)
  t1168 = extract<15:8>(v8611)
  t1169 = extract<63:56>(v8643)
  t1170 = extract<55:48>(v8643)
  t1171 = extract<47:40>(v8643)
  t1172 = extract<39:32>(v8643)
  t1173 = extract<31:24>(v8643)
  t1174 = extract<23:16>(v8643)
  t1175 = extract<15:8>(v8643)
  t1176 = extract<63:56>(v8641)
  t1177 = extract<55:48>(v8641)
  t1178 = extract<47:40>(v8641)
  t1179 = extract<39:32>(v8641)
  t1180 = extract<31:24>(v8641)
  t1181 = extract<23:16>(v8641)
  t1182 = extract<15:8>(v8641)
  t1183 = extract<63:56>(v8725)
  t1184 = extract<55:48>(v8725)
  t1185 = extract<47:40>(v8725)
  t1186 = extract<39:32>(v8725)
  t1187 = extract<31:24>(v8725)
  t1188 = extract<23:16>(v8725)
  t1189 = extract<15:8>(v8725)
  t1190 = extract<63:56>(v8762)
  t1191 = extract<55:48>(v8762)
  t1192 = extract<47:40>(v8762)
  t1193 = extract<39:32>(v8762)
  t1194 = extract<31:24>(v8762)
  t1195 = extract<23:16>(v8762)
  t1196 = extract<15:8>(v8762)
  t1197 = extract<63:56>(v8775)
  t1198 = extract<55:48>(v8775)
  t1199 = extract<47:40>(v8775)
  t1200 = extract<39:32>(v8775)
  t1201 = extract<31:24>(v8775)
  t1202 = extract<23:16>(v8775)
  t1203 = extract<15:8>(v8775)
  t1204 = (v8980 & v8965)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14168f4db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401d5ca9: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1401d5cb1: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1401d5cb9: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1401d5ccb: mov rdi, r10
    rdi = v2782;

    // 0x1401d5cce: xor rdi, r8
    rdi = t1;

    // 0x1401d5cd1: imul rdi, r8
    rdi = t2;

    // 0x1401d5cd5: mov rsi, rdi
    rsi = v2799;

    // 0x1401d5cd8: shr rsi, 0x3c
    rsi = t3;

    // 0x1401d5ce4: mov r11, rdi
    r11 = v2799;

    // 0x1401d5ce9: shr r11, cl
    r11 = t4;

    // 0x1401d5cec: mov ecx, esi
    rcx = t5;

    // 0x1401d5cee: shr r11, cl
    r11 = t6;

    // 0x1401d5cf1: xor r11, rdi
    r11 = t7;

    // 0x1401d5cfe: mov r14, r10
    r14 = v2782;

    // 0x1401d5d01: xor r14, rbx
    r14 = t8;

    // 0x1401d5d04: imul r14, rbx
    r14 = t9;

    // 0x1401d5d08: mov rsi, r14
    rsi = v2868;

    // 0x1401d5d0b: shr rsi, 0x3c
    rsi = t10;

    // 0x1401d5d0f: mov rdi, r14
    rdi = v2868;

    // 0x1401d5d14: shr rdi, cl
    rdi = t11;

    // 0x1401d5d17: mov ecx, esi
    rcx = t12;

    // 0x1401d5d19: shr rdi, cl
    rdi = t13;

    // 0x1401d5d1c: imul r11, r8
    r11 = t14;

    // 0x1401d5d20: xor rdi, r14
    rdi = t15;

    // 0x1401d5d23: imul rdi, rbx
    rdi = t16;

    // 0x1401d5d27: xor rdi, r11
    rdi = t17;

    // 0x1401d5d34: sub r8, rdi
    r8 = t18;

    // 0x1401d5d59: mov r13, r10
    r13 = v2782;

    // 0x1401d5d5c: xor r13, r14
    r13 = t19;

    // 0x1401d5d5f: imul r13, r14
    r13 = t20;

    // 0x1401d5d63: mov rsi, r13
    rsi = v2973;

    // 0x1401d5d66: shr rsi, 0x3c
    rsi = t21;

    // 0x1401d5d6a: mov rbp, r13
    rbp = v2973;

    // 0x1401d5d6f: shr rbp, cl
    rbp = t22;

    // 0x1401d5d72: mov ecx, esi
    rcx = t23;

    // 0x1401d5d74: shr rbp, cl
    rbp = t24;

    // 0x1401d5d77: xor rbp, r13
    rbp = t25;

    // 0x1401d5d7a: imul rbp, r14
    rbp = t26;

    // 0x1401d5d7e: xor rbp, r11
    rbp = t27;

    // 0x1401d5d91: setne r14b
    r14 = t28;

    // 0x1401d5d95: or r14, r15
    r14 = t29;

    // 0x1401d5da2: mov r13, r10
    r13 = v2782;

    // 0x1401d5da5: xor r13, r15
    r13 = t30;

    // 0x1401d5da8: imul r13, r15
    r13 = t31;

    // 0x1401d5dac: mov rsi, r13
    rsi = v3062;

    // 0x1401d5daf: shr rsi, 0x3c
    rsi = t32;

    // 0x1401d5db3: mov rbp, r13
    rbp = v3062;

    // 0x1401d5db8: shr rbp, cl
    rbp = t33;

    // 0x1401d5dbb: mov ecx, esi
    rcx = t34;

    // 0x1401d5dbd: shr rbp, cl
    rbp = t35;

    // 0x1401d5dc0: xor rbp, r13
    rbp = t36;

    // 0x1401d5dc3: imul rbp, r15
    rbp = t37;

    // 0x1401d5dc7: xor rbp, r11
    rbp = t38;

    // 0x1401d5dda: setne r15b
    r15 = t39;

    // 0x1401d5de8: xor r10, r13
    r10 = t40;

    // 0x1401d5deb: imul r10, r13
    r10 = t41;

    // 0x1401d5def: mov rsi, r10
    rsi = v3142;

    // 0x1401d5df2: shr rsi, 0x3c
    rsi = t42;

    // 0x1401d5df6: mov rbp, r10
    rbp = v3142;

    // 0x1401d5dfb: shr rbp, cl
    rbp = t43;

    // 0x1401d5dfe: mov ecx, esi
    rcx = t44;

    // 0x1401d5e00: shr rbp, cl
    rbp = t45;

    // 0x1401d5e03: xor rbp, r10
    rbp = t46;

    // 0x1401d5e06: imul rbp, r13
    rbp = t47;

    // 0x1401d5e0a: xor rbp, r11
    rbp = t48;

    // 0x1401d5e1c: setne sil
    rsi = t49;

    // 0x1401d5e20: or rsi, r15
    rsi = t50;

    // 0x1401d5e23: or rsi, r14
    rsi = t51;

    // 0x1401d5e26: imul r8, rsi
    r8 = t52;

    // 0x1401d5e34: mov r14, r9
    r14 = v2784;

    // 0x1401d5e37: xor r14, r11
    r14 = t53;

    // 0x1401d5e3a: imul r14, r11
    r14 = t54;

    // 0x1401d5e3e: mov rdx, r14
    rdx = v3242;

    // 0x1401d5e41: shr rdx, 0x3c
    rdx = t55;

    // 0x1401d5e49: mov r10, r14
    r10 = v3242;

    // 0x1401d5e4e: shr r10, cl
    r10 = t56;

    // 0x1401d5e51: mov ecx, edx
    rcx = t57;

    // 0x1401d5e53: shr r10, cl
    r10 = t58;

    // 0x1401d5e56: xor r10, r14
    r10 = t59;

    // 0x1401d5e59: imul r10, r11
    r10 = t60;

    // 0x1401d5e67: mov r15, r9
    r15 = v2784;

    // 0x1401d5e6a: xor r15, r14
    r15 = t61;

    // 0x1401d5e6d: imul r15, r14
    r15 = t62;

    // 0x1401d5e71: mov rdx, r15
    rdx = v3313;

    // 0x1401d5e74: shr rdx, 0x3c
    rdx = t63;

    // 0x1401d5e78: mov r11, r15
    r11 = v3313;

    // 0x1401d5e7d: shr r11, cl
    r11 = t64;

    // 0x1401d5e80: mov ecx, edx
    rcx = t65;

    // 0x1401d5e82: shr r11, cl
    r11 = t66;

    // 0x1401d5e85: xor r11, r15
    r11 = t67;

    // 0x1401d5e88: imul r11, r14
    r11 = t68;

    // 0x1401d5e8c: xor r10, r11
    r10 = t69;

    // 0x1401d5e99: xor r14, r10
    r14 = t70;

    // 0x1401d5ea6: mov r15, r9
    r15 = v2784;

    // 0x1401d5ea9: xor r15, r10
    r15 = t71;

    // 0x1401d5eac: imul r15, r10
    r15 = t72;

    // 0x1401d5eb0: mov rdx, r15
    rdx = v3385;

    // 0x1401d5eb3: shr rdx, 0x3c
    rdx = t73;

    // 0x1401d5eb7: mov r13, r15
    r13 = v3385;

    // 0x1401d5ebc: shr r13, cl
    r13 = t74;

    // 0x1401d5ebf: mov ecx, edx
    rcx = t75;

    // 0x1401d5ec1: shr r13, cl
    r13 = t76;

    // 0x1401d5ec4: xor r13, r15
    r13 = t77;

    // 0x1401d5ec7: imul r13, r10
    r13 = t78;

    // 0x1401d5ecb: xor r13, r11
    r13 = t79;

    // 0x1401d5ed8: xor rcx, r13
    rcx = t80;

    // 0x1401d5edb: or rcx, r14
    rcx = t81;

    // 0x1401d5ede: sete cl
    rcx = t82;

    // 0x1401d5ee1: and bl, cl
    rbx = t83;

    // 0x1401d5eed: mov r14, r9
    r14 = v2784;

    // 0x1401d5ef0: xor r14, r10
    r14 = t84;

    // 0x1401d5ef3: imul r14, r10
    r14 = t85;

    // 0x1401d5ef7: mov rdx, r14
    rdx = v3473;

    // 0x1401d5efa: shr rdx, 0x3c
    rdx = t86;

    // 0x1401d5efe: mov r15, r14
    r15 = v3473;

    // 0x1401d5f03: shr r15, cl
    r15 = t87;

    // 0x1401d5f06: mov ecx, edx
    rcx = t88;

    // 0x1401d5f08: shr r15, cl
    r15 = t89;

    // 0x1401d5f0b: xor r15, r14
    r15 = t90;

    // 0x1401d5f0e: imul r15, r10
    r15 = t91;

    // 0x1401d5f12: xor r15, r11
    r15 = t92;

    // 0x1401d5f25: sete r10b
    r10 = t93;

    // 0x1401d5f33: xor r9, r15
    r9 = t94;

    // 0x1401d5f36: imul r9, r15
    r9 = t95;

    // 0x1401d5f3a: mov rdx, r9
    rdx = v3553;

    // 0x1401d5f3d: shr rdx, 0x3c
    rdx = t96;

    // 0x1401d5f41: mov r14, r9
    r14 = v3553;

    // 0x1401d5f46: shr r14, cl
    r14 = t97;

    // 0x1401d5f49: mov ecx, edx
    rcx = t98;

    // 0x1401d5f4b: shr r14, cl
    r14 = t99;

    // 0x1401d5f4e: movzx eax, bl
    rax = t100;

    // 0x1401d5f51: and r10d, eax
    r10 = t101;

    // 0x1401d5f54: xor r14, r9
    r14 = t102;

    // 0x1401d5f57: imul r14, r15
    r14 = t103;

    // 0x1401d5f5b: xor r14, r11
    r14 = t104;

    // 0x1401d5f68: add rcx, r14
    rcx = t105;

    // 0x1401d5f6b: sub r14, rdi
    r14 = t106;

    // 0x1401d5f6e: sub r14, r8
    r14 = t107;

    // 0x1401d5f7b: add r9, r14
    r9 = t108;

    // 0x1401d5f7e: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1401d5f82: add rdi, rdx
    rdi = t109;

    // 0x1401d5f85: add rdi, r8
    rdi = t110;

    // 0x1401d5f92: add rax, rdi
    rax = t111;

    // 0x1401d5f95: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1401d5f9d: imul r9, r10
    r9 = t112;

    // 0x1401d5fa1: add rax, r9
    rax = t113;

    // 0x1401d5fa4: or rsi, r10
    rsi = t114;

    // 0x1401d5fb5: imul r8, rsi
    r8 = t115;

    // 0x1401d5fb9: add r8, rdi
    r8 = t116;

    // 0x1401d5fbc: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1401d5fda: imul r8, rdi
    r8 = t117;

    // 0x1401d5fde: imul r8, rsi
    r8 = t118;

    // 0x1401d5fe2: add r8, rdi
    r8 = t119;

    // 0x1401d6023: imul rcx, r10
    rcx = t120;

    // 0x1401d6034: add rdi, rcx
    rdi = t121;

    // 0x1401d6049: imul rcx, rsi
    rcx = t122;

    // 0x1401d6057: add rdx, rcx
    rdx = t123;

    // 0x1401d605a: add rax, qword ptr [r12 + 0xc0]
    rax = t124;

    // 0x1401d6062: add rdx, rax
    rdx = t125;

    // 0x1401d6065: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v3882;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v3754;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v3826;

    // 0x1418a23a5: mov rax, rcx
    rax = v3904;

    // 0x1418a23a8: and rax, r10
    rax = t126;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t127;

    // 0x1418a23af: and rdx, r10
    rdx = t128;

    // 0x1418a23b2: mov r13, rcx
    r13 = v3904;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t129;

    // 0x1418a23bc: mov esi, r13d
    rsi = t130;

    // 0x1418a23bf: adc esi, 0
    rsi = t131;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t132;

    // 0x1418a23c6: or rsi, rdx
    rsi = t133;

    // 0x1418a23d6: seta dl
    rdx = t134;

    // 0x1418a23fa: setb al
    rax = t135;

    // 0x1418a2400: or al, dl
    rax = t136;

    // 0x1418a2402: movzx eax, al
    rax = t137;

    // 0x1418a240c: mov rdx, r9
    rdx = v4041;

    // 0x1418a240f: sub rdx, rsi
    rdx = t138;

    // 0x1418a2412: imul rdx, rax
    rdx = t139;

    // 0x1418a241a: mov ebx, r15d
    rbx = t140;

    // 0x1418a241d: xor ebx, 0xe6f4f2bb
    rbx = t141;

    // 0x1418a2423: add ebx, 0x4b190920
    rbx = t142;

    // 0x1418a2433: imul rdx, rdi
    rdx = t143;

    // 0x1418a243e: mov r11, rdx
    r11 = v4090;

    // 0x1418a2441: shr r11, 0x25
    r11 = t144;

    // 0x1418a2445: add rdx, 0x14
    rdx = t145;

    // 0x1418a2449: and rdx, r10
    rdx = t146;

    // 0x1418a2450: adc r11d, 0
    r11 = t147;

    // 0x1418a2454: shl r11, 0x25
    r11 = t148;

    // 0x1418a2458: or r11, rdx
    r11 = t149;

    // 0x1418a245b: mov rdx, r9
    rdx = v4041;

    // 0x1418a245e: sub rdx, r11
    rdx = t150;

    // 0x1418a2461: imul rdx, rax
    rdx = t151;

    // 0x1418a2469: add rcx, 0x38
    rcx = t152;

    // 0x1418a246d: and rcx, r10
    rcx = t153;

    // 0x1418a2474: adc r13d, 0
    r13 = t154;

    // 0x1418a2478: shl r13, 0x25
    r13 = t155;

    // 0x1418a247c: or r13, rcx
    r13 = t156;

    // 0x1418a2489: xor r14, r15
    r14 = t157;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v4041;

    // 0x1418a249a: mov rdx, rcx
    rdx = v4244;

    // 0x1418a249d: sub rdx, r14
    rdx = t158;

    // 0x1418a24aa: add r8, rdx
    r8 = t159;

    // 0x1418a24ad: imul r8, rax
    r8 = t160;

    // 0x1418a24b1: add r14, rdi
    r14 = t161;

    // 0x1418a24b4: add r14, r8
    r14 = t162;

    // 0x1418a24c8: xor r8, r15
    r8 = t163;

    // 0x1418a24cb: sub rcx, r8
    rcx = t164;

    // 0x1418a24d8: add rdx, rcx
    rdx = t165;

    // 0x1418a24db: imul rdx, rax
    rdx = t166;

    // 0x1418a24df: add r8, rdi
    r8 = t167;

    // 0x1418a24e9: add r8, rdx
    r8 = t168;

    // 0x1418a24f3: mov rcx, r9
    rcx = v4041;

    // 0x1418a24f6: sub rcx, r13
    rcx = t169;

    // 0x1418a24f9: imul rcx, rax
    rcx = t170;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v3712;

    // 0x1418a251a: imul r8, rcx
    r8 = t171;

    // 0x1418a2525: mov rdx, r8
    rdx = v4412;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t172;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t173;

    // 0x1418a2530: and rcx, r10
    rcx = t174;

    // 0x1418a2537: adc edx, 0
    rdx = t175;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t176;

    // 0x1418a253e: or rdx, rcx
    rdx = t177;

    // 0x1418a2548: sub r9, rdx
    r9 = t178;

    // 0x1418a254b: imul r9, rax
    r9 = t179;

    // 0x1418a2564: xor r9, r15
    r9 = t180;

    // 0x1418a2574: mov rdi, rax
    rdi = v4532;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v3799;

    // 0x1418a258d: mov r12, r14
    r12 = v4542;

    // 0x1418a2597: mov rdx, r12
    rdx = v4566;

    // 0x1418a259e: mov eax, r15d
    rax = t181;

    // 0x1418a25a1: xor al, 0x59
    rax = t182;

    // 0x1418a25a3: add al, 0x44
    rax = t183;

    // 0x1418a25a5: mov r15, r12
    r15 = v4566;

    // 0x1418a25a8: mov ecx, eax
    rcx = t184;

    // 0x1418a25aa: shr r15, cl
    r15 = t185;

    // 0x1418a25af: shr r15, cl
    r15 = t186;

    // 0x1418a25b2: add rdi, r9
    rdi = t187;

    // 0x1418a25c6: mov rdx, r14
    rdx = v4542;

    // 0x1418a25d0: mov r8, rdx
    r8 = v4648;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v4648;

    // 0x1418a25da: mov ecx, eax
    rcx = t188;

    // 0x1418a25dc: shr rdi, cl
    rdi = t189;

    // 0x1418a25e2: shr rdi, cl
    rdi = t190;

    // 0x1418a25e5: xor r15, r12
    r15 = t191;

    // 0x1418a25e8: imul r15, r10
    r15 = t192;

    // 0x1418a25ec: xor rdi, rdx
    rdi = t193;

    // 0x1418a25ef: imul rdi, r9
    rdi = t194;

    // 0x1418a25fd: mov r8, r14
    r8 = v4542;

    // 0x1418a2607: mov rdx, r8
    rdx = v4715;

    // 0x1418a260e: mov r9, r8
    r9 = v4715;

    // 0x1418a2611: mov ecx, eax
    rcx = t195;

    // 0x1418a2613: shr r9, cl
    r9 = t196;

    // 0x1418a2618: shr r9, cl
    r9 = t197;

    // 0x1418a261b: xor r9, r8
    r9 = t198;

    // 0x1418a261e: imul r9, r10
    r9 = t199;

    // 0x1418a2622: xor rdi, r15
    rdi = t200;

    // 0x1418a2636: add rcx, rdi
    rcx = t201;

    // 0x1418a263d: xor r9, r15
    r9 = t202;

    // 0x1418a264c: xor r12, r9
    r12 = t203;

    // 0x1418a264f: setne cl
    rcx = t204;

    // 0x1418a2663: mov rdx, r14
    rdx = v4542;

    // 0x1418a266d: mov r8, rdx
    r8 = v4846;

    // 0x1418a2674: mov r9, rdx
    r9 = v4846;

    // 0x1418a2677: mov ecx, eax
    rcx = t205;

    // 0x1418a2679: shr r9, cl
    r9 = t206;

    // 0x1418a267f: shr r9, cl
    r9 = t207;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v3687;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v2406;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v3773;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v3786;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4053;

    // 0x1418a26dd: xor r9, rdx
    r9 = t208;

    // 0x1418a26e0: imul r9, rdi
    r9 = t209;

    // 0x1418a26e4: xor r9, r15
    r9 = t210;

    // 0x1418a26f3: xor rsi, r9
    rsi = t211;

    // 0x1418a26f6: setne cl
    rcx = t212;

    // 0x1418a2700: or rsi, r12
    rsi = t213;

    // 0x1418a2714: mov rdx, r14
    rdx = v5047;

    // 0x1418a271b: mov r8, r14
    r8 = v5047;

    // 0x1418a271e: mov ecx, eax
    rcx = t214;

    // 0x1418a2720: shr r8, cl
    r8 = t215;

    // 0x1418a2725: shr r8, cl
    r8 = t216;

    // 0x1418a2728: xor r8, r14
    r8 = t217;

    // 0x1418a272b: imul r8, rdi
    r8 = t218;

    // 0x1418a272f: xor r8, r15
    r8 = t219;

    // 0x1418a273e: xor rcx, r8
    rcx = t220;

    // 0x1418a2741: setne dl
    rdx = t221;

    // 0x1418a274d: or rcx, rsi
    rcx = t222;

    // 0x1418a2750: sete bl
    rbx = t223;

    // 0x1418a275d: mov rsi, r10
    rsi = v4973;

    // 0x1418a2760: mov r15, r10
    r15 = v4973;

    // 0x1418a276a: mov rdx, r15
    rdx = v5157;

    // 0x1418a2771: mov r10, r15
    r10 = v5157;

    // 0x1418a2774: mov ecx, eax
    rcx = t224;

    // 0x1418a2776: shr r10, cl
    r10 = t225;

    // 0x1418a277b: shr r10, cl
    r10 = t226;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4170;

    // 0x1418a2797: mov r8, rsi
    r8 = v5146;

    // 0x1418a279a: mov r12, rsi
    r12 = v5146;

    // 0x1418a27a4: mov rdx, r8
    rdx = v5219;

    // 0x1418a27ab: mov rsi, r8
    rsi = v5219;

    // 0x1418a27ae: mov ecx, eax
    rcx = t227;

    // 0x1418a27b0: shr rsi, cl
    rsi = t228;

    // 0x1418a27b5: shr rsi, cl
    rsi = t229;

    // 0x1418a27b8: xor r10, r15
    r10 = t230;

    // 0x1418a27bb: imul r10, r14
    r10 = t231;

    // 0x1418a27bf: xor rsi, r8
    rsi = t232;

    // 0x1418a27c2: imul rsi, rdi
    rsi = t233;

    // 0x1418a27c6: xor r10, rsi
    r10 = t234;

    // 0x1418a27d3: mov r8, r12
    r8 = v5210;

    // 0x1418a27dd: mov rdx, r8
    rdx = v5293;

    // 0x1418a27e4: mov r9, r8
    r9 = v5293;

    // 0x1418a27e7: mov ecx, eax
    rcx = t235;

    // 0x1418a27e9: shr r9, cl
    r9 = t236;

    // 0x1418a27ee: shr r9, cl
    r9 = t237;

    // 0x1418a27fb: xor rcx, r10
    rcx = t238;

    // 0x1418a27fe: mov r14, rcx
    r14 = v5329;

    // 0x1418a2808: xor r9, r8
    r9 = t239;

    // 0x1418a280b: imul r9, rdi
    r9 = t240;

    // 0x1418a280f: xor r9, rsi
    r9 = t241;

    // 0x1418a281e: xor r10, r9
    r10 = t242;

    // 0x1418a2821: sete cl
    rcx = t243;

    // 0x1418a2835: mov r8, r12
    r8 = v5210;

    // 0x1418a283f: mov rdx, r8
    rdx = v5407;

    // 0x1418a2846: mov r9, r8
    r9 = v5407;

    // 0x1418a2849: mov ecx, eax
    rcx = t244;

    // 0x1418a284b: shr r9, cl
    r9 = t245;

    // 0x1418a2850: shr r9, cl
    r9 = t246;

    // 0x1418a2853: xor r9, r8
    r9 = t247;

    // 0x1418a2856: imul r9, rdi
    r9 = t248;

    // 0x1418a285a: xor r9, rsi
    r9 = t249;

    // 0x1418a2867: xor rcx, r9
    rcx = t250;

    // 0x1418a2871: or r10, r14
    r10 = t251;

    // 0x1418a2876: or r10, rcx
    r10 = t252;

    // 0x1418a2879: setne al
    rax = t253;

    // 0x1418a287c: and ebx, eax
    rbx = t254;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v4780;

    // 0x1418a2889: imul r14, rbx
    r14 = t255;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v3919;

    // 0x1418a28a0: seta bl
    rbx = t256;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v4382;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v4934;

    // 0x1418a28b9: mov r8, r10
    r8 = v5563;

    // 0x1418a28bc: xor r8, rsi
    r8 = v5561;

    // 0x1418a28c3: mov rdx, r8
    rdx = v5574;

    // 0x1418a28ca: mov eax, r15d
    rax = t257;

    // 0x1418a28cd: xor al, 0x9b
    rax = t258;

    // 0x1418a28cf: add al, 0xe2
    rax = t259;

    // 0x1418a28d1: mov rdi, r8
    rdi = v5574;

    // 0x1418a28d4: mov ecx, eax
    rcx = t260;

    // 0x1418a28d6: shr rdi, cl
    rdi = t261;

    // 0x1418a28db: shr rdi, cl
    rdi = t262;

    // 0x1418a28de: xor rdi, r8
    rdi = t263;

    // 0x1418a28e1: imul rdi, rsi
    rdi = t264;

    // 0x1418a28ef: mov r9, r10
    r9 = v5563;

    // 0x1418a28f2: xor r9, r8
    r9 = v5637;

    // 0x1418a28f9: mov rdx, r9
    rdx = v5648;

    // 0x1418a2900: mov rsi, r9
    rsi = v5648;

    // 0x1418a2903: mov ecx, eax
    rcx = t265;

    // 0x1418a2905: shr rsi, cl
    rsi = t266;

    // 0x1418a290a: shr rsi, cl
    rsi = t267;

    // 0x1418a290d: xor rsi, r9
    rsi = t268;

    // 0x1418a2910: imul rsi, r8
    rsi = t269;

    // 0x1418a2914: xor rdi, rsi
    rdi = t270;

    // 0x1418a2921: xor r9, rdi
    r9 = t271;

    // 0x1418a292e: mov r8, r10
    r8 = v5563;

    // 0x1418a2931: mov r11, r10
    r11 = v5563;

    // 0x1418a2934: xor r8, rdi
    r8 = v5709;

    // 0x1418a293b: mov rdx, r8
    rdx = v5722;

    // 0x1418a2942: mov r10, r8
    r10 = v5722;

    // 0x1418a2945: mov ecx, eax
    rcx = t272;

    // 0x1418a2947: shr r10, cl
    r10 = t273;

    // 0x1418a294c: shr r10, cl
    r10 = t274;

    // 0x1418a294f: xor r10, r8
    r10 = t275;

    // 0x1418a2952: imul r10, rdi
    r10 = t276;

    // 0x1418a2956: xor r10, rsi
    r10 = t277;

    // 0x1418a2963: xor rcx, r10
    rcx = t278;

    // 0x1418a2966: mov edx, r15d
    rdx = t279;

    // 0x1418a2969: and edx, ebx
    rdx = t280;

    // 0x1418a296b: movzx edx, dl
    rdx = t281;

    // 0x1418a297c: mov r13, r14
    r13 = v5523;

    // 0x1418a297f: sub rdi, r14
    rdi = t282;

    // 0x1418a2982: imul rdi, rdx
    rdi = t283;

    // 0x1418a2986: or rcx, r9
    rcx = t284;

    // 0x1418a2989: sete r8b
    r8 = t285;

    // 0x1418a2997: mov r10, r11
    r10 = v5713;

    // 0x1418a299a: mov r14, r11
    r14 = v5713;

    // 0x1418a299d: xor r10, r9
    r10 = v5834;

    // 0x1418a29a4: mov rdx, r10
    rdx = v5847;

    // 0x1418a29ab: mov r11, r10
    r11 = v5847;

    // 0x1418a29ae: mov ecx, eax
    rcx = t286;

    // 0x1418a29b0: shr r11, cl
    r11 = t287;

    // 0x1418a29b5: shr r11, cl
    r11 = t288;

    // 0x1418a29b8: xor r11, r10
    r11 = t289;

    // 0x1418a29bb: imul r11, r9
    r11 = t290;

    // 0x1418a29bf: and bl, r8b
    rbx = t291;

    // 0x1418a29c2: xor r11, rsi
    r11 = t292;

    // 0x1418a29d4: sete dl
    rdx = t293;

    // 0x1418a29d7: mov r10, rdx
    r10 = v5923;

    // 0x1418a29da: movzx ebx, bl
    rbx = t294;

    // 0x1418a29e7: mov r9, r14
    r9 = v5838;

    // 0x1418a29ea: xor r9, r8
    r9 = v5931;

    // 0x1418a29f1: mov rdx, r9
    rdx = v5942;

    // 0x1418a29f8: mov r11, r9
    r11 = v5942;

    // 0x1418a29fb: mov ecx, eax
    rcx = t295;

    // 0x1418a29fd: shr r11, cl
    r11 = t296;

    // 0x1418a2a02: shr r11, cl
    r11 = t297;

    // 0x1418a2a05: and r10d, ebx
    r10 = t298;

    // 0x1418a2a0c: xor r11, r9
    r11 = t299;

    // 0x1418a2a0f: imul r11, r8
    r11 = t300;

    // 0x1418a2a13: xor r11, rsi
    r11 = t301;

    // 0x1418a2a1d: add rdi, r13
    rdi = t302;

    // 0x1418a2a20: mov rax, r11
    rax = v6006;

    // 0x1418a2a23: sub rax, rdi
    rax = t303;

    // 0x1418a2a30: add rcx, rax
    rcx = t304;

    // 0x1418a2a33: imul rcx, r10
    rcx = t305;

    // 0x1418a2a37: mov r10, rcx
    r10 = v6052;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v4908;

    // 0x1418a2a48: mov r9, r14
    r9 = v6060;

    // 0x1418a2a4b: xor r9, r8
    r9 = t306;

    // 0x1418a2a4e: imul r9, r8
    r9 = t307;

    // 0x1418a2a52: mov rdx, r9
    rdx = v6071;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t308;

    // 0x1418a2a59: mov eax, r15d
    rax = t309;

    // 0x1418a2a5c: xor al, 0xd2
    rax = t310;

    // 0x1418a2a5e: add al, 0x97
    rax = t311;

    // 0x1418a2a60: mov rsi, r9
    rsi = v6071;

    // 0x1418a2a63: mov ecx, eax
    rcx = t312;

    // 0x1418a2a65: shr rsi, cl
    rsi = t313;

    // 0x1418a2a68: mov ecx, edx
    rcx = t314;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t315;

    // 0x1418a2a6d: add r10, rdi
    r10 = t316;

    // 0x1418a2a70: mov r11, r10
    r11 = v6124;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v6060;

    // 0x1418a2a80: xor rbx, r10
    rbx = t317;

    // 0x1418a2a83: imul rbx, r10
    rbx = t318;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v6145;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t319;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v6145;

    // 0x1418a2a91: mov ecx, eax
    rcx = t320;

    // 0x1418a2a93: shr rdi, cl
    rdi = t321;

    // 0x1418a2a96: mov ecx, edx
    rcx = t322;

    // 0x1418a2a98: shr rdi, cl
    rdi = t323;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t324;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t325;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t326;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t327;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t328;

    // 0x1418a2ab6: mov r9, r14
    r9 = v6060;

    // 0x1418a2ab9: xor r9, r8
    r9 = t329;

    // 0x1418a2abc: imul r9, r8
    r9 = t330;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v6220;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t331;

    // 0x1418a2ac7: mov r10, r9
    r10 = v6220;

    // 0x1418a2aca: mov ecx, eax
    rcx = t332;

    // 0x1418a2acc: shr r10, cl
    r10 = t333;

    // 0x1418a2acf: mov ecx, edx
    rcx = t334;

    // 0x1418a2ad1: shr r10, cl
    r10 = t335;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t336;

    // 0x1418a2ae1: xor r10, r9
    r10 = t337;

    // 0x1418a2ae4: imul r10, r8
    r10 = t338;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t339;

    // 0x1418a2af5: xor rdx, r10
    rdx = t340;

    // 0x1418a2af8: mov r8, rdx
    r8 = v6284;

    // 0x1418a2afb: mov rsi, r15
    rsi = v5536;

    // 0x1418a2afe: mov edx, esi
    rdx = t341;

    // 0x1418a2b00: xor dl, 1
    rdx = t342;

    // 0x1418a2b06: mov edx, esi
    rdx = t343;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t344;

    // 0x1418a2b0c: and dl, r10b
    rdx = t345;

    // 0x1418a2b19: sub rsi, r11
    rsi = t346;

    // 0x1418a2b1c: mov r15, r11
    r15 = v6132;

    // 0x1418a2b1f: movzx edx, dl
    rdx = t347;

    // 0x1418a2b26: imul rsi, rdx
    rsi = t348;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v6348;

    // 0x1418a2b31: or r8, rcx
    r8 = t349;

    // 0x1418a2b3b: sete bl
    rbx = t350;

    // 0x1418a2b48: mov r8, r14
    r8 = v6060;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t351;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t352;

    // 0x1418a2b52: mov rdx, r8
    rdx = v6396;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t353;

    // 0x1418a2b59: mov r9, r8
    r9 = v6396;

    // 0x1418a2b5c: mov ecx, eax
    rcx = t354;

    // 0x1418a2b5e: shr r9, cl
    r9 = t355;

    // 0x1418a2b61: mov ecx, edx
    rcx = t356;

    // 0x1418a2b63: shr r9, cl
    r9 = t357;

    // 0x1418a2b66: xor r9, r8
    r9 = t358;

    // 0x1418a2b69: imul r9, rsi
    r9 = t359;

    // 0x1418a2b6d: and bl, r10b
    rbx = t360;

    // 0x1418a2b70: xor r9, rdi
    r9 = t361;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t362;

    // 0x1418a2b89: sete cl
    rcx = t363;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v6483;

    // 0x1418a2b99: mov r8, r14
    r8 = v6060;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t364;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t365;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v6498;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t366;

    // 0x1418a2baa: mov r11, r8
    r11 = v6498;

    // 0x1418a2bad: mov ecx, eax
    rcx = t367;

    // 0x1418a2baf: shr r11, cl
    r11 = t368;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t369;

    // 0x1418a2bb4: shr r11, cl
    r11 = t370;

    // 0x1418a2bb7: movzx eax, bl
    rax = t371;

    // 0x1418a2bba: and r9d, eax
    r9 = t372;

    // 0x1418a2bbd: mov r10, r9
    r10 = v6538;

    // 0x1418a2bc4: xor r11, r8
    r11 = t373;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t374;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t375;

    // 0x1418a2bd5: mov rax, r11
    rax = v6569;

    // 0x1418a2bd8: sub rax, r15
    rax = t376;

    // 0x1418a2bdb: mov r14, r15
    r14 = v6331;

    // 0x1418a2be2: sub rax, r13
    rax = t377;

    // 0x1418a2bef: add r13, rax
    r13 = t378;

    // 0x1418a2bfc: mov r11, r12
    r11 = v5210;

    // 0x1418a2bff: mov r8, r12
    r8 = v5210;

    // 0x1418a2c09: mov rdx, r8
    rdx = v6641;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v3919;

    // 0x1418a2c14: mov eax, r15d
    rax = t379;

    // 0x1418a2c17: xor al, 0x89
    rax = t380;

    // 0x1418a2c19: add al, 0x74
    rax = t381;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v6641;

    // 0x1418a2c1e: mov ecx, eax
    rcx = t382;

    // 0x1418a2c20: shr rsi, cl
    rsi = t383;

    // 0x1418a2c25: shr rsi, cl
    rsi = t384;

    // 0x1418a2c28: xor rsi, r8
    rsi = t385;

    // 0x1418a2c2b: imul rsi, rdi
    rsi = t386;

    // 0x1418a2c39: mov r8, r12
    r8 = v5210;

    // 0x1418a2c43: mov rdx, r8
    rdx = v6717;

    // 0x1418a2c4a: mov r9, r8
    r9 = v6717;

    // 0x1418a2c4d: mov ecx, eax
    rcx = t387;

    // 0x1418a2c4f: shr r9, cl
    r9 = t388;

    // 0x1418a2c54: shr r9, cl
    r9 = t389;

    // 0x1418a2c57: xor r9, r8
    r9 = t390;

    // 0x1418a2c5a: imul r9, rdi
    r9 = t391;

    // 0x1418a2c5e: xor rsi, r9
    rsi = t392;

    // 0x1418a2c6b: xor r8, rsi
    r8 = t393;

    // 0x1418a2c78: mov rdi, r12
    rdi = v5210;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v6789;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v6789;

    // 0x1418a2c8c: mov ecx, eax
    rcx = t394;

    // 0x1418a2c8e: shr rbx, cl
    rbx = t395;

    // 0x1418a2c93: shr rbx, cl
    rbx = t396;

    // 0x1418a2c96: xor rbx, rdi
    rbx = t397;

    // 0x1418a2c99: imul rbx, rsi
    rbx = t398;

    // 0x1418a2c9d: xor rbx, r9
    rbx = t399;

    // 0x1418a2caa: xor rcx, rbx
    rcx = t400;

    // 0x1418a2cad: imul r13, r10
    r13 = t401;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t402;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t403;

    // 0x1418a2cb8: and dl, r15b
    rdx = t404;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6348;

    // 0x1418a2cbf: add rsi, r13
    rsi = t405;

    // 0x1418a2cc2: add rsi, r14
    rsi = t406;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t407;

    // 0x1418a2cd2: movzx edx, dl
    rdx = t408;

    // 0x1418a2cd9: imul rdi, rdx
    rdi = t409;

    // 0x1418a2cdd: or rcx, r8
    rcx = t410;

    // 0x1418a2ce0: sete bl
    rbx = t411;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v6942;

    // 0x1418a2d02: mov r15, r12
    r15 = v6942;

    // 0x1418a2d05: mov ecx, eax
    rcx = t412;

    // 0x1418a2d07: shr r15, cl
    r15 = t413;

    // 0x1418a2d0c: shr r15, cl
    r15 = t414;

    // 0x1418a2d0f: xor r15, r12
    r15 = t415;

    // 0x1418a2d12: imul r15, r8
    r15 = t416;

    // 0x1418a2d16: and bl, r10b
    rbx = t417;

    // 0x1418a2d19: xor r15, r9
    r15 = t418;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4284;

    // 0x1418a2d41: sete r14b
    r14 = t419;

    // 0x1418a2d56: mov r8, r11
    r8 = v7035;

    // 0x1418a2d5d: mov r12, r11
    r12 = v7035;

    // 0x1418a2d60: mov ecx, eax
    rcx = t420;

    // 0x1418a2d62: shr r12, cl
    r12 = t421;

    // 0x1418a2d68: shr r12, cl
    r12 = t422;

    // 0x1418a2d6b: movzx eax, bl
    rax = t423;

    // 0x1418a2d6e: and r14d, eax
    r14 = t424;

    // 0x1418a2d71: xor r12, r11
    r12 = t425;

    // 0x1418a2d74: imul r12, r10
    r12 = t426;

    // 0x1418a2d78: xor r12, r9
    r12 = t427;

    // 0x1418a2d7b: mov rax, r12
    rax = v7092;

    // 0x1418a2d7e: sub rax, qword ptr [rbp - 0x80]
    rax = t428;

    // 0x1418a2d82: sub rax, qword ptr [rbp - 0x28]
    rax = t429;

    // 0x1418a2d86: sub rax, r13
    rax = t430;

    // 0x1418a2d89: sub rax, rdi
    rax = t431;

    // 0x1418a2d96: add rcx, rax
    rcx = t432;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t433;

    // 0x1418a2d9d: add rsi, rdi
    rsi = t434;

    // 0x1418a2daa: add rax, rsi
    rax = t435;

    // 0x1418a2dad: imul rcx, r14
    rcx = t436;

    // 0x1418a2db1: add rax, rcx
    rax = t437;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v3919;

    // 0x1418a2dc6: xor rdx, rax
    rdx = t438;

    // 0x1418a2dc9: mov ecx, eax
    rcx = t439;

    // 0x1418a2dcb: xor cl, 0x90
    rcx = t440;

    // 0x1418a2dce: add cl, 0x65
    rcx = t441;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v7022;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v4895;

    // 0x1418a2ddb: sub rax, rsi
    rax = v7230;

    // 0x1418a2dde: mov dil, byte ptr [rbp - 2]
    rdi = t442;

    // 0x1418a2de2: mov bl, byte ptr [rbp - 1]
    rbx = t443;

    // 0x1418a2de5: or bl, dil
    rbx = t444;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v6896;

    // 0x1418a2dec: mov ecx, r8d
    rcx = t408;

    // 0x1418a2def: or cl, bl
    rcx = t445;

    // 0x1418a2df1: mov r10d, ebx
    r10 = t446;

    // 0x1418a2df4: movzx r9d, cl
    r9 = t447;

    // 0x1418a2df8: and r9d, 1
    r9 = t448;

    // 0x1418a2e00: or r9, r14
    r9 = t449;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = t450;

    // 0x1418a2e07: imul rax, r9
    rax = t451;

    // 0x1418a2e0b: add rax, rsi
    rax = v7302;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v4908;

    // 0x1418a2e16: sub rax, rdx
    rax = t452;

    // 0x1418a2e23: add rsi, rax
    rsi = t453;

    // 0x1418a2e30: add r13, rdx
    r13 = t454;

    // 0x1418a2e33: imul rsi, r9
    rsi = t455;

    // 0x1418a2e37: add r13, rsi
    r13 = t456;

    // 0x1418a2e3a: or r14, r8
    r14 = t457;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v6465;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t458;

    // 0x1418a2e4b: setne bl
    rbx = t459;

    // 0x1418a2e4e: or bl, dil
    rbx = t460;

    // 0x1418a2e51: and bl, r10b
    rbx = t461;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t462;

    // 0x1418a2e58: or r8, r14
    r8 = t463;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t464;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t465;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t466;

    // 0x1418a2e78: mov rsi, r15
    rsi = v7022;

    // 0x1418a2e9d: or r15, rsi
    r15 = v7473;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v4921;

    // 0x1418a2ea4: sub rax, r15
    rax = v7487;

    // 0x1418a2ea7: imul rax, r9
    rax = t467;

    // 0x1418a2eab: add rax, r15
    rax = v7497;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v5210;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v4934;

    // 0x1418a2ed9: add r15, r14
    r15 = v7524;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v5461;

    // 0x1418a2ee5: or rax, qword ptr [rbp - 0xb0]
    rax = t468;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v4353;

    // 0x1418a2f01: sete bl
    rbx = t469;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v5383;

    // 0x1418a2f0b: and eax, ebx
    rax = t470;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5018;

    // 0x1418a2f14: or rcx, qword ptr [rbp - 0xe0]
    rcx = t471;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = t472;

    // 0x1418a2f22: or rcx, rax
    rcx = t473;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v5796;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = t474;

    // 0x1418a2f31: or rcx, rax
    rcx = t475;

    // 0x1418a2f34: mov rax, r15
    rax = v7536;

    // 0x1418a2f37: imul rcx, r15
    rcx = t476;

    // 0x1418a2f3b: sub r14, rcx
    r14 = t477;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5193;

    // 0x1418a2f45: add rbx, r14
    rbx = v7634;

    // 0x1418a2f48: imul rbx, qword ptr [rbp - 0x38]
    rbx = t478;

    // 0x1418a2f4d: sub rax, rcx
    rax = t479;

    // 0x1418a2f50: sub rax, rbx
    rax = t480;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v6538;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = t481;

    // 0x1418a2f5b: imul rax, r10
    rax = t482;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4960;

    // 0x1418a2f6a: add rsi, r14
    rsi = t483;

    // 0x1418a2f6d: add rcx, r11
    rcx = t484;

    // 0x1418a2f70: sub rsi, rbx
    rsi = t485;

    // 0x1418a2f73: add rcx, rbx
    rcx = t486;

    // 0x1418a2f76: sub rsi, rax
    rsi = t487;

    // 0x1418a2f79: add rcx, rax
    rcx = t488;

    // 0x1418a2f7c: imul rsi, qword ptr [rbp - 0x30]
    rsi = t489;

    // 0x1418a2f81: add rcx, rsi
    rcx = t490;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t491;

    // 0x1418a2f96: imul rsi, r8
    rsi = t492;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t493;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v4947;

    // 0x1418a2fa8: sub rax, rdi
    rax = v7769;

    // 0x1418a2fab: imul rax, r9
    rax = t494;

    // 0x1418a2faf: add rax, rdi
    rax = v7779;

    // 0x1418a2fc3: mov r9, r10
    r9 = v7685;

    // 0x1418a2fc6: mov r15, r10
    r15 = v7685;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v4469;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v4495;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v4618;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v2673;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v7173;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v7306;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7501;

    // 0x1418a3069: mov rdx, rcx
    rdx = v8029;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5503;

    // 0x1418a3076: imul rdx, r10
    rdx = t495;

    // 0x1418a307a: add rdx, rsi
    rdx = t496;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v4882;

    // 0x1418a3081: mov rsi, r8
    rsi = v8055;

    // 0x1418a3084: sub rsi, rdx
    rsi = t497;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t498;

    // 0x1418a3098: sub rdi, rdx
    rdi = t499;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v7603;

    // 0x1418a309f: imul rdi, r9
    rdi = t500;

    // 0x1418a30a3: add rdx, rdi
    rdx = t501;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t502;

    // 0x1418a30b3: add rdi, rsi
    rdi = t503;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v6538;

    // 0x1418a30ba: imul rdi, rax
    rdi = t504;

    // 0x1418a30be: add rdi, rdx
    rdi = t505;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t506;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v7074;

    // 0x1418a30c8: imul rcx, r15
    rcx = t507;

    // 0x1418a30cc: add rcx, rdi
    rcx = t508;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4240;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t509;

    // 0x1418a30e1: mov rdi, r8
    rdi = v8055;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v8170;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t510;

    // 0x1418a30f4: imul rsi, r10
    rsi = t511;

    // 0x1418a30f8: add rsi, rcx
    rsi = t512;

    // 0x1418a3105: sub rcx, rsi
    rcx = t513;

    // 0x1418a3108: imul rcx, r9
    rcx = t514;

    // 0x1418a310c: add rcx, rsi
    rcx = t515;

    // 0x1418a310f: sub rdx, rcx
    rdx = t516;

    // 0x1418a311c: add rsi, rcx
    rsi = t517;

    // 0x1418a311f: imul rdx, r15
    rdx = t518;

    // 0x1418a3123: add rsi, rdx
    rsi = t519;

    // 0x1418a3137: add rcx, rdi
    rcx = t520;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4760;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t521;

    // 0x1418a3145: sub r12, rsi
    r12 = t522;

    // 0x1418a3152: sub rsi, rdx
    rsi = t523;

    // 0x1418a3155: imul rsi, r9
    rsi = t524;

    // 0x1418a3159: sub r12, rsi
    r12 = t525;

    // 0x1418a3166: add rdi, r12
    rdi = t526;

    // 0x1418a3169: add rsi, rdx
    rsi = t527;

    // 0x1418a3176: add rdx, rsi
    rdx = t528;

    // 0x1418a3179: imul rdi, r15
    rdi = t529;

    // 0x1418a317d: add rdx, rdi
    rdx = t530;

    // 0x1418a3191: add rdx, qword ptr [rbp - 0xc8]
    rdx = t531;

    // 0x1418a3198: imul rdx, qword ptr [rbp - 0x40]
    rdx = t532;

    // 0x1418a319d: add rcx, rdx
    rcx = t533;

    // 0x1418a31b1: imul rcx, r10
    rcx = t534;

    // 0x1418a31bf: add rdx, rcx
    rdx = t535;

    // 0x1418a31c2: imul rdx, r9
    rdx = t536;

    // 0x1418a31c6: sub rcx, rdx
    rcx = t537;

    // 0x1418a31d3: add rsi, rcx
    rsi = t538;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = t539;

    // 0x1418a31db: sub rcx, rsi
    rcx = t540;

    // 0x1418a31e8: add rdi, rcx
    rdi = t541;

    // 0x1418a31eb: imul rdi, rax
    rdi = t542;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t543;

    // 0x1418a31fc: add r8, rcx
    r8 = t544;

    // 0x1418a31ff: imul r8, qword ptr [rbp - 0x10]
    r8 = t545;

    // 0x1418a320e: imul r10, r9
    r10 = t546;

    // 0x1418a3212: sub rcx, r8
    rcx = t547;

    // 0x1418a3215: add rcx, r9
    rcx = t548;

    // 0x1418a3218: imul rcx, r15
    rcx = t549;

    // 0x1418a321c: add r10, rbx
    r10 = t550;

    // 0x1418a321f: add r10, rdx
    r10 = t551;

    // 0x1418a3222: add r10, rsi
    r10 = t552;

    // 0x1418a3225: add r10, rdi
    r10 = t553;

    // 0x1418a3228: add r10, r8
    r10 = t554;

    // 0x1418a322b: add r10, rcx
    r10 = t555;

    // 0x1418a3238: add rcx, r10
    rcx = t556;

    // 0x1418a323b: add rcx, r14
    rcx = t557;

    // 0x1418a323e: mov r12, r11
    r12 = v7900;

    // 0x1418a3248: pop rbp
    rbp = v3877;

    // 0x1403a06c4: mov rsp, r12
    rsp = v8563;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7915;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7359;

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
    r9 = v7950;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7743;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7761;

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
    rdx = v7783;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8597;

    // 0x14014ff7b: mov rax, rcx
    rax = v8591;

    // 0x14014ff88: mov r10, rsi
    r10 = v8725;

    // 0x14014ff8b: imul r10, r8
    r10 = t558;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8733;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t559;

    // 0x14014ff96: mov rcx, r10
    rcx = v8733;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t560;

    // 0x14014ff9d: shr rbx, cl
    rbx = t561;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8647;

    // 0x14014ffa3: xor rbx, r10
    rbx = t562;

    // 0x14014ffa6: imul rbx, r8
    rbx = t563;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t564;

    // 0x14014ffad: shl rax, 0x30
    rax = t565;

    // 0x14014ffb1: or rax, r9
    rax = t566;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t567;

    // 0x14014ffc9: neg rcx
    rcx = t568;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t569;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t570;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t571;

    // 0x14014fff8: imul rdx, rbx
    rdx = t572;

    // 0x140150003: sub r9, rdx
    r9 = t573;

    // 0x140150006: mov rdx, rax
    rdx = v8789;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v8852;

    // 0x140097d94: mov rax, rcx
    rax = v8829;

    // 0x140097da1: mov r10, rcx
    r10 = v8829;

    // 0x140097da4: imul r10, rdx
    r10 = t574;

    // 0x140097da8: mov rsi, r10
    rsi = v8910;

    // 0x140097dab: shr rsi, 0x20
    rsi = t575;

    // 0x140097daf: mov rcx, r10
    rcx = v8910;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t576;

    // 0x140097db6: shr rsi, cl
    rsi = t577;

    // 0x140097db9: xor rsi, r10
    rsi = t578;

    // 0x140097dbc: imul rsi, rdx
    rsi = t579;

    // 0x140097dc0: xor rsi, rax
    rsi = t580;

    // 0x140097dcd: imul rax, rsi
    rax = t581;

    // 0x140097ddb: xor rcx, rax
    rcx = t582;

    // 0x140097de8: imul rax, rsi
    rax = t583;

    // 0x140097df6: xor r11, rax
    r11 = t584;

    // 0x140097e03: imul rax, rsi
    rax = t585;

    // 0x140097e11: xor rsi, rax
    rsi = t586;

    // 0x140097e14: mov r10, rcx
    r10 = v8965;

    // 0x140097e1c: mov rax, r10
    rax = v9002;

    // 0x140097e1f: mul r9
    rax = t587;
    rdx = t588;

    // 0x140097e22: div r8
    rax = t589;
    rdx = t590;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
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
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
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
    *(uint8_t*)0x7fff001fee97 = t605;
    *(uint8_t*)0x7fff001fee96 = t606;
    *(uint8_t*)0x7fff001fee95 = t607;
    *(uint8_t*)0x7fff001fee94 = t608;
    *(uint8_t*)0x7fff001fee93 = t609;
    *(uint8_t*)0x7fff001fee92 = t610;
    *(uint8_t*)0x7fff001fee91 = t611;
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
    *(uint8_t*)0x7fff001feecf = t612;
    *(uint8_t*)0x7fff001feece = t613;
    *(uint8_t*)0x7fff001feecd = t614;
    *(uint8_t*)0x7fff001feecc = t615;
    *(uint8_t*)0x7fff001feecb = t616;
    *(uint8_t*)0x7fff001feeca = t617;
    *(uint8_t*)0x7fff001feec9 = t618;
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
    *(uint8_t*)0x7fff001fee27 = t619;
    *(uint8_t*)0x7fff001fee26 = t620;
    *(uint8_t*)0x7fff001fee25 = t621;
    *(uint8_t*)0x7fff001fee24 = t622;
    *(uint8_t*)0x7fff001fee23 = t623;
    *(uint8_t*)0x7fff001fee22 = t624;
    *(uint8_t*)0x7fff001fee21 = t625;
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
    *(uint8_t*)0x7fff001fef2f = t626;
    *(uint8_t*)0x7fff001fef2e = t627;
    *(uint8_t*)0x7fff001fef2d = t628;
    *(uint8_t*)0x7fff001fef2c = t629;
    *(uint8_t*)0x7fff001fef2b = t630;
    *(uint8_t*)0x7fff001fef2a = t631;
    *(uint8_t*)0x7fff001fef29 = t632;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t633;
    *(uint8_t*)0x7fff001fef3e = t634;
    *(uint8_t*)0x7fff001fef3d = t635;
    *(uint8_t*)0x7fff001fef3c = t636;
    *(uint8_t*)0x7fff001fef3b = t637;
    *(uint8_t*)0x7fff001fef3a = t638;
    *(uint8_t*)0x7fff001fef39 = t639;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t640;
    *(uint8_t*)0x7fff001fef46 = t641;
    *(uint8_t*)0x7fff001fef45 = t642;
    *(uint8_t*)0x7fff001fef44 = t643;
    *(uint8_t*)0x7fff001fef43 = t644;
    *(uint8_t*)0x7fff001fef42 = t645;
    *(uint8_t*)0x7fff001fef41 = t646;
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
    *(uint8_t*)0x7fff001fef67 = t647;
    *(uint8_t*)0x7fff001fef66 = t648;
    *(uint8_t*)0x7fff001fef65 = t649;
    *(uint8_t*)0x7fff001fef64 = t650;
    *(uint8_t*)0x7fff001fef63 = t651;
    *(uint8_t*)0x7fff001fef62 = t652;
    *(uint8_t*)0x7fff001fef61 = t653;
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
    *(uint8_t*)0x7fff001fef97 = t654;
    *(uint8_t*)0x7fff001fef96 = t655;
    *(uint8_t*)0x7fff001fef95 = t656;
    *(uint8_t*)0x7fff001fef94 = t657;
    *(uint8_t*)0x7fff001fef93 = t658;
    *(uint8_t*)0x7fff001fef92 = t659;
    *(uint8_t*)0x7fff001fef91 = t660;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t661;
    *(uint8_t*)0x7fff001fef9e = t662;
    *(uint8_t*)0x7fff001fef9d = t663;
    *(uint8_t*)0x7fff001fef9c = t664;
    *(uint8_t*)0x7fff001fef9b = t665;
    *(uint8_t*)0x7fff001fef9a = t666;
    *(uint8_t*)0x7fff001fef99 = t667;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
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

    // 0x140451206: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14168f4ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14168f4fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401d5ca8: push rbp
    *(uint8_t*)0x7fff001fee37 = t647;
    *(uint8_t*)0x7fff001fee36 = t648;
    *(uint8_t*)0x7fff001fee35 = t649;
    *(uint8_t*)0x7fff001fee34 = t650;
    *(uint8_t*)0x7fff001fee33 = t651;
    *(uint8_t*)0x7fff001fee32 = t652;
    *(uint8_t*)0x7fff001fee31 = t653;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401d5cec: mov ecx, esi
    *(bytes<0>*)<sym> = t675;

    // 0x1401d5d17: mov ecx, esi
    *(bytes<0>*)<sym> = t676;

    // 0x1401d5d43: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x149a6eb25588118e;

    // 0x1401d5d72: mov ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1401d5d8e: cmp rbp, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x1401d5dbb: mov ecx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1401d5dd7: cmp rbp, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x1401d5dfe: mov ecx, esi
    *(bytes<0>*)<sym> = t681;

    // 0x1401d5e19: cmp rbp, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x1401d5e51: mov ecx, edx
    *(bytes<0>*)<sym> = t683;

    // 0x1401d5e80: mov ecx, edx
    *(bytes<0>*)<sym> = t684;

    // 0x1401d5ebf: mov ecx, edx
    *(bytes<0>*)<sym> = t685;

    // 0x1401d5f06: mov ecx, edx
    *(bytes<0>*)<sym> = t686;

    // 0x1401d5f22: cmp r15, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x1401d5f49: mov ecx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x1401d5f4e: movzx eax, bl
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x1401d5f51: and r10d, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1401d5fc4: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v3687;

    // 0x1401d5fc8: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t699;
    *(uint8_t*)0x7fff001feeee = t700;
    *(uint8_t*)0x7fff001feeed = t701;
    *(uint8_t*)0x7fff001feeec = t702;
    *(uint8_t*)0x7fff001feeeb = t703;
    *(uint8_t*)0x7fff001feeea = t704;
    *(uint8_t*)0x7fff001feee9 = t705;
    *(uint64_t*)0x7fff001feee8 = v3712;

    // 0x1401d5fe5: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t706;
    *(uint8_t*)0x7fff001fef66 = t707;
    *(uint8_t*)0x7fff001fef65 = t708;
    *(uint8_t*)0x7fff001fef64 = t709;
    *(uint8_t*)0x7fff001fef63 = t710;
    *(uint8_t*)0x7fff001fef62 = t711;
    *(uint8_t*)0x7fff001fef61 = t712;
    *(uint64_t*)0x7fff001fef60 = v3754;

    // 0x1401d5ff7: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v3773;

    // 0x1401d6009: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v3786;

    // 0x1401d601b: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v3799;

    // 0x1401d6037: mov qword ptr [r12 + 0x1b0], rdi
    *(uint8_t*)0x7fff001feff7 = t713;
    *(uint8_t*)0x7fff001feff6 = t714;
    *(uint8_t*)0x7fff001feff5 = t715;
    *(uint8_t*)0x7fff001feff4 = t716;
    *(uint8_t*)0x7fff001feff3 = t717;
    *(uint8_t*)0x7fff001feff2 = t718;
    *(uint8_t*)0x7fff001feff1 = t719;
    *(uint64_t*)0x7fff001feff0 = v3826;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t720;
    *(uint8_t*)0x7fff001fee36 = t721;
    *(uint8_t*)0x7fff001fee35 = t722;
    *(uint8_t*)0x7fff001fee34 = t723;
    *(uint8_t*)0x7fff001fee33 = t724;
    *(uint8_t*)0x7fff001fee32 = t725;
    *(uint8_t*)0x7fff001fee31 = t726;
    *(uint64_t*)0x7fff001fee30 = v3877;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t727;
    *(uint8_t*)0x7fff001fece6 = t728;
    *(uint8_t*)0x7fff001fece5 = t729;
    *(uint8_t*)0x7fff001fece4 = t730;
    *(uint8_t*)0x7fff001fece3 = t731;
    *(uint8_t*)0x7fff001fece2 = t732;
    *(uint8_t*)0x7fff001fece1 = t733;
    *(uint64_t*)0x7fff001fece0 = v3906;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t734;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t735;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t736;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = t737;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = t738;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = t739;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t740;
    *(uint8_t*)0x7fff001fee2e = t740;

    // 0x1418a2402: movzx eax, al
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t743;
    *(uint8_t*)0x7fff001fedf6 = t744;
    *(uint8_t*)0x7fff001fedf5 = t745;
    *(uint8_t*)0x7fff001fedf4 = t746;
    *(uint8_t*)0x7fff001fedf3 = t747;
    *(uint8_t*)0x7fff001fedf2 = t748;
    *(uint8_t*)0x7fff001fedf1 = t749;
    *(uint64_t*)0x7fff001fedf0 = v4053;

    // 0x1418a241a: mov ebx, r15d
    *(bytes<0>*)<sym> = t750;

    // 0x1418a241d: xor ebx, 0xe6f4f2bb
    *(bytes<0>*)<sym> = t751;

    // 0x1418a2423: add ebx, 0x4b190920
    *(bytes<0>*)<sym> = t752;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t753;
    *(uint8_t*)0x7fff001fecee = t754;
    *(uint8_t*)0x7fff001feced = t755;
    *(uint8_t*)0x7fff001fecec = t756;
    *(uint8_t*)0x7fff001feceb = t757;
    *(uint8_t*)0x7fff001fecea = t758;
    *(uint8_t*)0x7fff001fece9 = t759;
    *(uint64_t*)0x7fff001fece8 = v4090;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t760;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t761;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t762;
    *(uint8_t*)0x7fff001fee26 = t763;
    *(uint8_t*)0x7fff001fee25 = t764;
    *(uint8_t*)0x7fff001fee24 = t765;
    *(uint8_t*)0x7fff001fee23 = t766;
    *(uint8_t*)0x7fff001fee22 = t767;
    *(uint8_t*)0x7fff001fee21 = t768;
    *(uint64_t*)0x7fff001fee20 = v4170;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t769;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t770;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t771;
    *(uint8_t*)0x7fff001fed5e = t772;
    *(uint8_t*)0x7fff001fed5d = t773;
    *(uint8_t*)0x7fff001fed5c = t774;
    *(uint8_t*)0x7fff001fed5b = t775;
    *(uint8_t*)0x7fff001fed5a = t776;
    *(uint8_t*)0x7fff001fed59 = t777;
    *(uint64_t*)0x7fff001fed58 = v4284;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v4240;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t778;
    *(uint8_t*)0x7fff001fed1e = t779;
    *(uint8_t*)0x7fff001fed1d = t780;
    *(uint8_t*)0x7fff001fed1c = t781;
    *(uint8_t*)0x7fff001fed1b = t782;
    *(uint8_t*)0x7fff001fed1a = t783;
    *(uint8_t*)0x7fff001fed19 = t784;
    *(uint64_t*)0x7fff001fed18 = v4353;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t785;
    *(uint8_t*)0x7fff001fee16 = t786;
    *(uint8_t*)0x7fff001fee15 = t787;
    *(uint8_t*)0x7fff001fee14 = t788;
    *(uint8_t*)0x7fff001fee13 = t789;
    *(uint8_t*)0x7fff001fee12 = t790;
    *(uint8_t*)0x7fff001fee11 = t791;
    *(uint64_t*)0x7fff001fee10 = v4382;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t792;
    *(uint8_t*)0x7fff001fed2e = t793;
    *(uint8_t*)0x7fff001fed2d = t794;
    *(uint8_t*)0x7fff001fed2c = t795;
    *(uint8_t*)0x7fff001fed2b = t796;
    *(uint8_t*)0x7fff001fed2a = t797;
    *(uint8_t*)0x7fff001fed29 = t798;
    *(uint64_t*)0x7fff001fed28 = v4397;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t799;
    *(uint8_t*)0x7fff001fed26 = t800;
    *(uint8_t*)0x7fff001fed25 = t801;
    *(uint8_t*)0x7fff001fed24 = t802;
    *(uint8_t*)0x7fff001fed23 = t803;
    *(uint8_t*)0x7fff001fed22 = t804;
    *(uint8_t*)0x7fff001fed21 = t805;
    *(uint64_t*)0x7fff001fed20 = v4412;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t806;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t807;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t808;
    *(uint8_t*)0x7fff001fed06 = t809;
    *(uint8_t*)0x7fff001fed05 = t810;
    *(uint8_t*)0x7fff001fed04 = t811;
    *(uint8_t*)0x7fff001fed03 = t812;
    *(uint8_t*)0x7fff001fed02 = t813;
    *(uint8_t*)0x7fff001fed01 = t814;
    *(uint64_t*)0x7fff001fed00 = v4469;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t815;
    *(uint8_t*)0x7fff001fed0e = t816;
    *(uint8_t*)0x7fff001fed0d = t817;
    *(uint8_t*)0x7fff001fed0c = t818;
    *(uint8_t*)0x7fff001fed0b = t819;
    *(uint8_t*)0x7fff001fed0a = t820;
    *(uint8_t*)0x7fff001fed09 = t821;
    *(uint64_t*)0x7fff001fed08 = v4495;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t822;
    *(uint8_t*)0x7fff001fedee = t823;
    *(uint8_t*)0x7fff001feded = t824;
    *(uint8_t*)0x7fff001fedec = t825;
    *(uint8_t*)0x7fff001fedeb = t826;
    *(uint8_t*)0x7fff001fedea = t827;
    *(uint8_t*)0x7fff001fede9 = t828;
    *(uint64_t*)0x7fff001fede8 = v3919;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1418a259e: mov eax, r15d
    *(bytes<0>*)<sym> = t750;

    // 0x1418a25a8: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t830;
    *(uint8_t*)0x7fff001fed16 = t831;
    *(uint8_t*)0x7fff001fed15 = t832;
    *(uint8_t*)0x7fff001fed14 = t833;
    *(uint8_t*)0x7fff001fed13 = t834;
    *(uint8_t*)0x7fff001fed12 = t835;
    *(uint8_t*)0x7fff001fed11 = t836;
    *(uint64_t*)0x7fff001fed10 = v4618;

    // 0x1418a25da: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2611: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t837;
    *(uint8_t*)0x7fff001fecfe = t838;
    *(uint8_t*)0x7fff001fecfd = t839;
    *(uint8_t*)0x7fff001fecfc = t840;
    *(uint8_t*)0x7fff001fecfb = t841;
    *(uint8_t*)0x7fff001fecfa = t842;
    *(uint8_t*)0x7fff001fecf9 = t843;
    *(uint64_t*)0x7fff001fecf8 = v4760;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t844;
    *(uint8_t*)0x7fff001fedfe = t845;
    *(uint8_t*)0x7fff001fedfd = t846;
    *(uint8_t*)0x7fff001fedfc = t847;
    *(uint8_t*)0x7fff001fedfb = t848;
    *(uint8_t*)0x7fff001fedfa = t849;
    *(uint8_t*)0x7fff001fedf9 = t850;
    *(uint64_t*)0x7fff001fedf8 = v4780;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4822;

    // 0x1418a2677: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t851;
    *(uint8_t*)0x7fff001fedbe = t852;
    *(uint8_t*)0x7fff001fedbd = t853;
    *(uint8_t*)0x7fff001fedbc = t854;
    *(uint8_t*)0x7fff001fedbb = t855;
    *(uint8_t*)0x7fff001fedba = t856;
    *(uint8_t*)0x7fff001fedb9 = t857;
    *(uint64_t*)0x7fff001fedb8 = v4882;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t858;
    *(uint8_t*)0x7fff001fede6 = t859;
    *(uint8_t*)0x7fff001fede5 = t860;
    *(uint8_t*)0x7fff001fede4 = t861;
    *(uint8_t*)0x7fff001fede3 = t862;
    *(uint8_t*)0x7fff001fede2 = t863;
    *(uint8_t*)0x7fff001fede1 = t864;
    *(uint64_t*)0x7fff001fede0 = v4895;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t865;
    *(uint8_t*)0x7fff001fedd6 = t866;
    *(uint8_t*)0x7fff001fedd5 = t867;
    *(uint8_t*)0x7fff001fedd4 = t868;
    *(uint8_t*)0x7fff001fedd3 = t869;
    *(uint8_t*)0x7fff001fedd2 = t870;
    *(uint8_t*)0x7fff001fedd1 = t871;
    *(uint64_t*)0x7fff001fedd0 = v4908;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t872;
    *(uint8_t*)0x7fff001fedde = t873;
    *(uint8_t*)0x7fff001feddd = t874;
    *(uint8_t*)0x7fff001feddc = t875;
    *(uint8_t*)0x7fff001feddb = t876;
    *(uint8_t*)0x7fff001fedda = t877;
    *(uint8_t*)0x7fff001fedd9 = t878;
    *(uint64_t*)0x7fff001fedd8 = v4921;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4934;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t879;
    *(uint8_t*)0x7fff001fed36 = t880;
    *(uint8_t*)0x7fff001fed35 = t881;
    *(uint8_t*)0x7fff001fed34 = t882;
    *(uint8_t*)0x7fff001fed33 = t883;
    *(uint8_t*)0x7fff001fed32 = t884;
    *(uint8_t*)0x7fff001fed31 = t885;
    *(uint64_t*)0x7fff001fed30 = v4947;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v4960;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = t886;
    *(uint8_t*)0x32 = t887;
    *(uint8_t*)0x31 = t888;
    *(uint8_t*)0x30 = t889;
    *(uint32_t*)0x30 = v4079;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5018;

    // 0x1418a271e: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5115;

    // 0x1418a2774: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5193;

    // 0x1418a27ae: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a27e7: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t890;
    *(uint8_t*)0x7fff001fed86 = t891;
    *(uint8_t*)0x7fff001fed85 = t892;
    *(uint8_t*)0x7fff001fed84 = t893;
    *(uint8_t*)0x7fff001fed83 = t894;
    *(uint8_t*)0x7fff001fed82 = t895;
    *(uint8_t*)0x7fff001fed81 = t896;
    *(uint64_t*)0x7fff001fed80 = v5329;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5383;

    // 0x1418a2849: mov ecx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t897;
    *(uint8_t*)0x7fff001fed8e = t898;
    *(uint8_t*)0x7fff001fed8d = t899;
    *(uint8_t*)0x7fff001fed8c = t900;
    *(uint8_t*)0x7fff001fed8b = t901;
    *(uint8_t*)0x7fff001fed8a = t902;
    *(uint8_t*)0x7fff001fed89 = t903;
    *(uint64_t*)0x7fff001fed88 = v5461;

    // 0x1418a287c: and ebx, eax
    *(bytes<0>*)<sym> = t904;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t905;
    *(uint8_t*)0x7fff001fed66 = t906;
    *(uint8_t*)0x7fff001fed65 = t907;
    *(uint8_t*)0x7fff001fed64 = t908;
    *(uint8_t*)0x7fff001fed63 = t909;
    *(uint8_t*)0x7fff001fed62 = t910;
    *(uint8_t*)0x7fff001fed61 = t911;
    *(uint64_t*)0x7fff001fed60 = v5503;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = t912;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v5193;

    // 0x1418a28ca: mov eax, r15d
    *(bytes<0>*)<sym> = t913;

    // 0x1418a28d4: mov ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1418a2903: mov ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1418a2945: mov ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1418a2966: mov edx, r15d
    *(bytes<0>*)<sym> = t913;

    // 0x1418a2969: and edx, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x1418a296b: movzx edx, dl
    *(bytes<0>*)<sym> = t916;
    *(bytes<0>*)<sym> = t917;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t918;
    *(uint8_t*)0x7fff001fee16 = t919;
    *(uint8_t*)0x7fff001fee15 = t920;
    *(uint8_t*)0x7fff001fee14 = t921;
    *(uint8_t*)0x7fff001fee13 = t922;
    *(uint8_t*)0x7fff001fee12 = t923;
    *(uint8_t*)0x7fff001fee11 = t924;
    *(uint64_t*)0x7fff001fee10 = v5796;

    // 0x1418a29ae: mov ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t925;

    // 0x1418a29da: movzx ebx, bl
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t927;

    // 0x1418a29fb: mov ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1418a2a05: and r10d, ebx
    *(bytes<0>*)<sym> = t928;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t929;
    *(uint8_t*)0x7fff001fedf6 = t930;
    *(uint8_t*)0x7fff001fedf5 = t931;
    *(uint8_t*)0x7fff001fedf4 = t932;
    *(uint8_t*)0x7fff001fedf3 = t933;
    *(uint8_t*)0x7fff001fedf2 = t934;
    *(uint8_t*)0x7fff001fedf1 = t935;
    *(uint64_t*)0x7fff001fedf0 = v5977;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t936;
    *(uint8_t*)0x7fff001fed6e = t937;
    *(uint8_t*)0x7fff001fed6d = t938;
    *(uint8_t*)0x7fff001fed6c = t939;
    *(uint8_t*)0x7fff001fed6b = t940;
    *(uint8_t*)0x7fff001fed6a = t941;
    *(uint8_t*)0x7fff001fed69 = t942;
    *(uint64_t*)0x7fff001fed68 = v6006;

    // 0x1418a2a59: mov eax, r15d
    *(bytes<0>*)<sym> = t913;

    // 0x1418a2a63: mov ecx, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t944;

    // 0x1418a2a91: mov ecx, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t945;

    // 0x1418a2aca: mov ecx, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t946;

    // 0x1418a2afe: mov edx, esi
    *(bytes<0>*)<sym> = t947;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t948;
    *(uint8_t*)0x7fff001fee2f = t948;

    // 0x1418a2b06: mov edx, esi
    *(bytes<0>*)<sym> = t947;

    // 0x1418a2b1f: movzx edx, dl
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t951;
    *(uint8_t*)0x7fff001fedfe = t952;
    *(uint8_t*)0x7fff001fedfd = t953;
    *(uint8_t*)0x7fff001fedfc = t954;
    *(uint8_t*)0x7fff001fedfb = t955;
    *(uint8_t*)0x7fff001fedfa = t956;
    *(uint8_t*)0x7fff001fedf9 = t957;
    *(uint64_t*)0x7fff001fedf8 = v6335;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t958;
    *(uint8_t*)0x7fff001fee0e = t959;
    *(uint8_t*)0x7fff001fee0d = t960;
    *(uint8_t*)0x7fff001fee0c = t961;
    *(uint8_t*)0x7fff001fee0b = t962;
    *(uint8_t*)0x7fff001fee0a = t963;
    *(uint8_t*)0x7fff001fee09 = t964;
    *(uint64_t*)0x7fff001fee08 = v6348;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t965;
    *(uint8_t*)0x7fff001fed9e = t966;
    *(uint8_t*)0x7fff001fed9d = t967;
    *(uint8_t*)0x7fff001fed9c = t968;
    *(uint8_t*)0x7fff001fed9b = t969;
    *(uint8_t*)0x7fff001fed9a = t970;
    *(uint8_t*)0x7fff001fed99 = t971;
    *(uint64_t*)0x7fff001fed98 = v6365;

    // 0x1418a2b5c: mov ecx, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t972;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t973;
    *(uint8_t*)0x7fff001feda6 = t974;
    *(uint8_t*)0x7fff001feda5 = t975;
    *(uint8_t*)0x7fff001feda4 = t976;
    *(uint8_t*)0x7fff001feda3 = t977;
    *(uint8_t*)0x7fff001feda2 = t978;
    *(uint8_t*)0x7fff001feda1 = t979;
    *(uint64_t*)0x7fff001feda0 = v6465;

    // 0x1418a2bad: mov ecx, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t980;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t981;
    *(bytes<0>*)<sym> = t982;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t983;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t984;
    *(uint8_t*)0x7fff001fee1e = t985;
    *(uint8_t*)0x7fff001fee1d = t986;
    *(uint8_t*)0x7fff001fee1c = t987;
    *(uint8_t*)0x7fff001fee1b = t988;
    *(uint8_t*)0x7fff001fee1a = t989;
    *(uint8_t*)0x7fff001fee19 = t990;
    *(uint64_t*)0x7fff001fee18 = v6538;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t991;
    *(uint8_t*)0x7fff001fed96 = t992;
    *(uint8_t*)0x7fff001fed95 = t993;
    *(uint8_t*)0x7fff001fed94 = t994;
    *(uint8_t*)0x7fff001fed93 = t995;
    *(uint8_t*)0x7fff001fed92 = t996;
    *(uint8_t*)0x7fff001fed91 = t997;
    *(uint64_t*)0x7fff001fed90 = v6569;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t998;
    *(uint8_t*)0x7fff001fedb6 = t999;
    *(uint8_t*)0x7fff001fedb5 = t1000;
    *(uint8_t*)0x7fff001fedb4 = t1001;
    *(uint8_t*)0x7fff001fedb3 = t1002;
    *(uint8_t*)0x7fff001fedb2 = t1003;
    *(uint8_t*)0x7fff001fedb1 = t1004;
    *(uint64_t*)0x7fff001fedb0 = v6331;

    // 0x1418a2c14: mov eax, r15d
    *(bytes<0>*)<sym> = t1005;

    // 0x1418a2c1e: mov ecx, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1418a2c4d: mov ecx, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1418a2c8c: mov ecx, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x1418a2cd2: movzx edx, dl
    *(bytes<0>*)<sym> = t1008;
    *(bytes<0>*)<sym> = t1009;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1010;
    *(uint8_t*)0x7fff001fee26 = t1011;
    *(uint8_t*)0x7fff001fee25 = t1012;
    *(uint8_t*)0x7fff001fee24 = t1013;
    *(uint8_t*)0x7fff001fee23 = t1014;
    *(uint8_t*)0x7fff001fee22 = t1015;
    *(uint8_t*)0x7fff001fee21 = t1016;
    *(uint64_t*)0x7fff001fee20 = v6896;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v5210;

    // 0x1418a2d05: mov ecx, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = t1017;

    // 0x1418a2d60: mov ecx, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1418a2d6b: movzx eax, bl
    *(bytes<0>*)<sym> = t1018;
    *(bytes<0>*)<sym> = t1019;

    // 0x1418a2d6e: and r14d, eax
    *(bytes<0>*)<sym> = t1020;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1021;
    *(uint8_t*)0x7fff001fee0e = t1022;
    *(uint8_t*)0x7fff001fee0d = t1023;
    *(uint8_t*)0x7fff001fee0c = t1024;
    *(uint8_t*)0x7fff001fee0b = t1025;
    *(uint8_t*)0x7fff001fee0a = t1026;
    *(uint8_t*)0x7fff001fee09 = t1027;
    *(uint64_t*)0x7fff001fee08 = v7173;

    // 0x1418a2dc9: mov ecx, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x1418a2df1: mov r10d, ebx
    *(bytes<0>*)<sym> = t1029;

    // 0x1418a2df4: movzx r9d, cl
    *(bytes<0>*)<sym> = t1030;
    *(bytes<0>*)<sym> = t1031;

    // 0x1418a2df8: and r9d, 1
    *(bytes<0>*)<sym> = t1032;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t1033;
    *(uint8_t*)0x7fff001fee06 = t1034;
    *(uint8_t*)0x7fff001fee05 = t1035;
    *(uint8_t*)0x7fff001fee04 = t1036;
    *(uint8_t*)0x7fff001fee03 = t1037;
    *(uint8_t*)0x7fff001fee02 = t1038;
    *(uint8_t*)0x7fff001fee01 = t1039;
    *(uint64_t*)0x7fff001fee00 = v7074;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1040;
    *(uint8_t*)0x7fff001fede6 = t1041;
    *(uint8_t*)0x7fff001fede5 = t1042;
    *(uint8_t*)0x7fff001fede4 = t1043;
    *(uint8_t*)0x7fff001fede3 = t1044;
    *(uint8_t*)0x7fff001fede2 = t1045;
    *(uint8_t*)0x7fff001fede1 = t1046;
    *(uint64_t*)0x7fff001fede0 = v7306;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t1047;
    *(bytes<0>*)<sym> = t1048;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1049;
    *(uint8_t*)0x7fff001fedde = t1050;
    *(uint8_t*)0x7fff001feddd = t1051;
    *(uint8_t*)0x7fff001feddc = t1052;
    *(uint8_t*)0x7fff001feddb = t1053;
    *(uint8_t*)0x7fff001fedda = t1054;
    *(uint8_t*)0x7fff001fedd9 = t1055;
    *(uint64_t*)0x7fff001fedd8 = v7501;

    // 0x1418a2f0b: and eax, ebx
    *(bytes<0>*)<sym> = t1056;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1057;
    *(uint8_t*)0x7fff001fee16 = t1058;
    *(uint8_t*)0x7fff001fee15 = t1059;
    *(uint8_t*)0x7fff001fee14 = t1060;
    *(uint8_t*)0x7fff001fee13 = t1061;
    *(uint8_t*)0x7fff001fee12 = t1062;
    *(uint8_t*)0x7fff001fee11 = t1063;
    *(uint64_t*)0x7fff001fee10 = v7603;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = t1064;
    *(uint8_t*)0x7fff001ff00e = t1065;
    *(uint8_t*)0x7fff001ff00d = t1066;
    *(uint8_t*)0x7fff001ff00c = t1067;
    *(uint8_t*)0x7fff001ff00b = t1068;
    *(uint8_t*)0x7fff001ff00a = t1069;
    *(uint8_t*)0x7fff001ff009 = t1070;
    *(uint64_t*)0x7fff001ff008 = v7851;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t1071;
    *(uint8_t*)0x7fff001fee46 = t1072;
    *(uint8_t*)0x7fff001fee45 = t1073;
    *(uint8_t*)0x7fff001fee44 = t1074;
    *(uint8_t*)0x7fff001fee43 = t1075;
    *(uint8_t*)0x7fff001fee42 = t1076;
    *(uint8_t*)0x7fff001fee41 = t1077;
    *(uint64_t*)0x7fff001fee40 = v7902;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1078;
    *(uint8_t*)0x7fff001fee4e = t1079;
    *(uint8_t*)0x7fff001fee4d = t1080;
    *(uint8_t*)0x7fff001fee4c = t1081;
    *(uint8_t*)0x7fff001fee4b = t1082;
    *(uint8_t*)0x7fff001fee4a = t1083;
    *(uint8_t*)0x7fff001fee49 = t1084;
    *(uint64_t*)0x7fff001fee48 = v7915;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t1085;
    *(uint8_t*)0x7fff001fee76 = t1086;
    *(uint8_t*)0x7fff001fee75 = t1087;
    *(uint8_t*)0x7fff001fee74 = t1088;
    *(uint8_t*)0x7fff001fee73 = t1089;
    *(uint8_t*)0x7fff001fee72 = t1090;
    *(uint8_t*)0x7fff001fee71 = t1091;
    *(uint64_t*)0x7fff001fee70 = v7359;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t1092;
    *(uint8_t*)0x7fff001feeee = t1093;
    *(uint8_t*)0x7fff001feeed = t1094;
    *(uint8_t*)0x7fff001feeec = t1095;
    *(uint8_t*)0x7fff001feeeb = t1096;
    *(uint8_t*)0x7fff001feeea = t1097;
    *(uint8_t*)0x7fff001feee9 = t1098;
    *(uint64_t*)0x7fff001feee8 = v7420;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1099;
    *(uint8_t*)0x7fff001fef2e = t1100;
    *(uint8_t*)0x7fff001fef2d = t1101;
    *(uint8_t*)0x7fff001fef2c = t1102;
    *(uint8_t*)0x7fff001fef2b = t1103;
    *(uint8_t*)0x7fff001fef2a = t1104;
    *(uint8_t*)0x7fff001fef29 = t1105;
    *(uint64_t*)0x7fff001fef28 = v7950;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1106;
    *(uint8_t*)0x7fff001fef36 = t1107;
    *(uint8_t*)0x7fff001fef35 = t1108;
    *(uint8_t*)0x7fff001fef34 = t1109;
    *(uint8_t*)0x7fff001fef33 = t1110;
    *(uint8_t*)0x7fff001fef32 = t1111;
    *(uint8_t*)0x7fff001fef31 = t1112;
    *(uint64_t*)0x7fff001fef30 = v7743;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1113;
    *(uint8_t*)0x7fff001fef66 = t1114;
    *(uint8_t*)0x7fff001fef65 = t1115;
    *(uint8_t*)0x7fff001fef64 = t1116;
    *(uint8_t*)0x7fff001fef63 = t1117;
    *(uint8_t*)0x7fff001fef62 = t1118;
    *(uint8_t*)0x7fff001fef61 = t1119;
    *(uint64_t*)0x7fff001fef60 = v7761;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1120;
    *(uint8_t*)0x7fff001fefb6 = t1121;
    *(uint8_t*)0x7fff001fefb5 = t1122;
    *(uint8_t*)0x7fff001fefb4 = t1123;
    *(uint8_t*)0x7fff001fefb3 = t1124;
    *(uint8_t*)0x7fff001fefb2 = t1125;
    *(uint8_t*)0x7fff001fefb1 = t1126;
    *(uint64_t*)0x7fff001fefb0 = v7783;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1127;
    *(uint8_t*)0x7fff001fefde = t1128;
    *(uint8_t*)0x7fff001fefdd = t1129;
    *(uint8_t*)0x7fff001fefdc = t1130;
    *(uint8_t*)0x7fff001fefdb = t1131;
    *(uint8_t*)0x7fff001fefda = t1132;
    *(uint8_t*)0x7fff001fefd9 = t1133;
    *(uint64_t*)0x7fff001fefd8 = v8145;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1134;
    *(uint8_t*)0x7fff001fefe6 = t1135;
    *(uint8_t*)0x7fff001fefe5 = t1136;
    *(uint8_t*)0x7fff001fefe4 = t1137;
    *(uint8_t*)0x7fff001fefe3 = t1138;
    *(uint8_t*)0x7fff001fefe2 = t1139;
    *(uint8_t*)0x7fff001fefe1 = t1140;
    *(uint64_t*)0x7fff001fefe0 = v8238;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1141;
    *(uint8_t*)0x7fff001fefee = t1142;
    *(uint8_t*)0x7fff001fefed = t1143;
    *(uint8_t*)0x7fff001fefec = t1144;
    *(uint8_t*)0x7fff001fefeb = t1145;
    *(uint8_t*)0x7fff001fefea = t1146;
    *(uint8_t*)0x7fff001fefe9 = t1147;
    *(uint64_t*)0x7fff001fefe8 = v8333;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1148;
    *(uint8_t*)0x7fff001feff6 = t1149;
    *(uint8_t*)0x7fff001feff5 = t1150;
    *(uint8_t*)0x7fff001feff4 = t1151;
    *(uint8_t*)0x7fff001feff3 = t1152;
    *(uint8_t*)0x7fff001feff2 = t1153;
    *(uint8_t*)0x7fff001feff1 = t1154;
    *(uint64_t*)0x7fff001feff0 = v8366;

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
    *(uint8_t*)0x7fff001feff7 = t1155;
    *(uint8_t*)0x7fff001feff6 = t1156;
    *(uint8_t*)0x7fff001feff5 = t1157;
    *(uint8_t*)0x7fff001feff4 = t1158;
    *(uint8_t*)0x7fff001feff3 = t1159;
    *(uint8_t*)0x7fff001feff2 = t1160;
    *(uint8_t*)0x7fff001feff1 = t1161;
    *(uint64_t*)0x7fff001feff0 = v8603;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1162;
    *(uint8_t*)0x7fff001fefee = t1163;
    *(uint8_t*)0x7fff001fefed = t1164;
    *(uint8_t*)0x7fff001fefec = t1165;
    *(uint8_t*)0x7fff001fefeb = t1166;
    *(uint8_t*)0x7fff001fefea = t1167;
    *(uint8_t*)0x7fff001fefe9 = t1168;
    *(uint64_t*)0x7fff001fefe8 = v8611;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1169;
    *(uint8_t*)0x7fff001fefe6 = t1170;
    *(uint8_t*)0x7fff001fefe5 = t1171;
    *(uint8_t*)0x7fff001fefe4 = t1172;
    *(uint8_t*)0x7fff001fefe3 = t1173;
    *(uint8_t*)0x7fff001fefe2 = t1174;
    *(uint8_t*)0x7fff001fefe1 = t1175;
    *(uint64_t*)0x7fff001fefe0 = v8643;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1176;
    *(uint8_t*)0x7fff001fefde = t1177;
    *(uint8_t*)0x7fff001fefdd = t1178;
    *(uint8_t*)0x7fff001fefdc = t1179;
    *(uint8_t*)0x7fff001fefdb = t1180;
    *(uint8_t*)0x7fff001fefda = t1181;
    *(uint8_t*)0x7fff001fefd9 = t1182;
    *(uint64_t*)0x7fff001fefd8 = v8641;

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
    *(uint8_t*)0x7fff001fefa7 = t1183;
    *(uint8_t*)0x7fff001fefa6 = t1184;
    *(uint8_t*)0x7fff001fefa5 = t1185;
    *(uint8_t*)0x7fff001fefa4 = t1186;
    *(uint8_t*)0x7fff001fefa3 = t1187;
    *(uint8_t*)0x7fff001fefa2 = t1188;
    *(uint8_t*)0x7fff001fefa1 = t1189;
    *(uint64_t*)0x7fff001fefa0 = v8725;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1190;
    *(uint8_t*)0x7fff001fef9e = t1191;
    *(uint8_t*)0x7fff001fef9d = t1192;
    *(uint8_t*)0x7fff001fef9c = t1193;
    *(uint8_t*)0x7fff001fef9b = t1194;
    *(uint8_t*)0x7fff001fef9a = t1195;
    *(uint8_t*)0x7fff001fef99 = t1196;
    *(uint64_t*)0x7fff001fef98 = v8762;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1197;
    *(uint8_t*)0x7fff001fef96 = t1198;
    *(uint8_t*)0x7fff001fef95 = t1199;
    *(uint8_t*)0x7fff001fef94 = t1200;
    *(uint8_t*)0x7fff001fef93 = t1201;
    *(uint8_t*)0x7fff001fef92 = t1202;
    *(uint8_t*)0x7fff001fef91 = t1203;
    *(uint64_t*)0x7fff001fef90 = v8775;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1204;
```
