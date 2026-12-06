# Devirtualized pseudocode — chain driver_1403fc48c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fc48c` |
| seed | `0xdb2b6c23048a37d6` |
| insns_emulated | `4000` |
| expected_insns | `1436` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x62e9c0f15376c00e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1381 |
| raw mem_writes | 6402 |
| stmts after lifting | 2923 |
| constant-only writes before fold | 1187 |
| constant-only writes after fold  | 1187 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 732 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.26 |

## Final register state (meta.final_regs)

```
   rax = 0x2c86836752962e70
   rcx = 0xe1ce41a03843a67d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x62e9c0f15376c010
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
  t103 = (v4438 ^ v4436)
  t104 = (v4440 * v4436)
  t105 = (v4451 >> 0x3c)
  t106 = (v4460 >> 0x20)
  t107 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
  t108 = (v4476 + v4426)
  t109 = (v4469 ^ v4447)
  t110 = (v4486 * v4436)
  t111 = (v4499 ^ v4497)
  t112 = (v4501 * v4497)
  t113 = (v4512 >> 0x3c)
  t114 = (v4521 >> 0x20)
  t115 = (v4523 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
  t116 = (v4530 ^ v4508)
  t117 = (v4537 * v4497)
  t118 = (v4493 ^ v4544)
  t119 = (v4555 ^ v4548)
  t120 = (v4566 ^ v4564)
  t121 = (v4568 * v4564)
  t122 = (v4579 >> 0x3c)
  t123 = (v4590 >> 0x20)
  t124 = (v4592 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
  t125 = (v4599 ^ v4575)
  t126 = (v4606 * v4564)
  t127 = (v4613 ^ v4544)
  t128 = (v4624 ^ v4617)
  t129 = (v4660 - v4652)
  t130 = (v4626 | v4557)
  t131 = concat(extract<63:8>(v4557), ((v4692 == 1) ? 0x1 : 0x0))
  t132 = (v4698 ^ v4696)
  t133 = (v4711 * v4696)
  t134 = (v4722 >> 0x3c)
  t135 = (v4731 >> 0x20)
  t136 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
  t137 = concat(extract<63:8>(v4557), 0x0)
  t138 = (v4740 ^ v4718)
  t139 = (v4754 * v4696)
  t140 = (v4761 ^ v4544)
  t141 = concat(0x0, ((v4780 == 1) ? 0x1 : 0x0))
  t142 = (v4434 ^ v4808)
  t143 = (v4810 * v4808)
  t144 = (v4821 >> 0x3c)
  t145 = (v4830 >> 0x20)
  t146 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
  t147 = (v4839 ^ v4817)
  t148 = (v4846 * v4808)
  t149 = (v4853 ^ v4544)
  t150 = (v4875 - v4039)
  t151 = (v4909 + v4901)
  t152 = (v4652 + v4919)
  t153 = zext<?>(v4975)
  t154 = zext<?>(v4978)
  t155 = zext<?>(v4986)
  t156 = zext<?>(v4989)
  t157 = zext<?>(v4997)
  t158 = zext<?>(v5006)
  t159 = zext<?>(v5009)
  t160 = zext<?>(v5017)
  t161 = zext<?>(v5026)
  t162 = zext<?>(v5029)
  t163 = zext<?>(v5038)
  t164 = (v5046 >> 0x17)
  t165 = zext<?>(v5055)
  t166 = zext<?>(v5058)
  t167 = (v5066 >> 0x16)
  t168 = zext<?>(v5077)
  t169 = concat(0x0, (((~(v5094) & ~(v5098)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5110)
  t171 = zext<?>(v5203)
  t172 = zext<?>(v5212)
  t173 = (v5213 << 0x17)
  t174 = (v5039 | v5223)
  t175 = zext<?>(v5237)
  t176 = zext<?>(v5245)
  t177 = (v5255 >> 0x2e)
  t178 = (v5253 >> 0x2d)
  t179 = zext<?>(v5271)
  t180 = concat(0x0, (((~(v5288) & ~(v5292)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5303)
  t182 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v5314)
  t184 = zext<?>(v5322)
  t185 = zext<?>(v5330)
  t186 = zext<?>(v5347)
  t187 = zext<?>(v5356)
  t188 = (v5365 & v5230)
  t189 = zext<?>(v5374)
  t190 = (v5375 << 0x2e)
  t191 = (v5367 | v5383)
  t192 = (v5417 * v5390)
  t193 = (v5483 - v5390)
  t194 = (v5493 + v5390)
  t195 = (v5390 - v5505)
  t196 = (v5529 - v5521)
  t197 = (v5531 + v5401)
  t198 = (v5419 - v5521)
  t199 = (v5571 + v5569)
  t200 = (v5639 + v5637)
  t201 = (v5641 + 0x3423a)
  t202 = (v5701 - v5699)
  t203 = (v5718 + v5699)
  t204 = (v5699 - v5741)
  t205 = (v5757 | v5764)
  t206 = (v5780 * v5751)
  t207 = (v5787 + v5741)
  t208 = (v5898 * v5878)
  t209 = (v5950 - v5952)
  t210 = zext<?>(v5977)
  t211 = zext<?>(v5980)
  t212 = zext<?>(v5988)
  t213 = (v5997 + v5975)
  t214 = (v5999 - v5989)
  t215 = (v6019 & v6017)
  t216 = (v6007 & v6017)
  t217 = (v6035 >> 0x23)
  t218 = (v5975 >> 0x22)
  t219 = zext<?>(v6051)
  t220 = zext<?>(v6067)
  t221 = (v6009 & v6017)
  t222 = zext<?>(v6091)
  t223 = zext<?>(v6111)
  t224 = (v6112 << 0x23)
  t225 = (v6076 - v5952)
  t226 = (v6129 + v6120)
  t227 = (v6208 + v3945)
  t228 = (v6210 * v5764)
  t229 = (v6222 - v6218)
  t230 = (v6232 + v6224)
  t231 = (v6218 + v6246)
  t232 = (v6264 - v6256)
  t233 = (v6274 + v6256)
  t234 = (v6309 + v4857)
  t235 = (v6336 | v3822)
  t236 = (v6338 * v6347)
  t237 = (v6353 + v6349)
  t238 = (v6345 * v6367)
  t239 = (v6367 + v6373)
  t240 = (v6401 + v6393)
  t241 = (v6415 + v6423)
  t242 = (v6369 + v2869)
  t243 = (v6477 + v6469)
  t244 = (v6479 + v5649)
  t245 = concat(0x0, ((v6549 == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, (((~(v6579) & ~(v6583)) == 1) ? 0x1 : 0x0))
  t247 = (v6598 ^ v6536)
  t248 = (v6600 + v6609)
  t249 = (v6625 + v6617)
  t250 = (v6627 * v6585)
  t251 = concat(0x0, (((~(v6650) & ~(v6654)) == 1) ? 0x1 : 0x0))
  t252 = (v6658 ^ v6536)
  t253 = (v6660 + v6609)
  t254 = (v6667 - v6635)
  t255 = (v6683 + v6675)
  t256 = (v6693 ^ v6536)
  t257 = (v6702 ^ v6536)
  t258 = (v6704 - v6534)
  t259 = (v6722 - v6695)
  t260 = (v6738 + v6730)
  t261 = (v6695 + v6534)
  t262 = (v6756 + v6748)
  t263 = (v6740 * v6656)
  t264 = (v6758 + v6779)
  t265 = (v6635 + v6607)
  t266 = (v6685 * v6656)
  t267 = (v6894 ^ v6536)
  t268 = (v6896 + v6609)
  t269 = (v6911 + v6903)
  t270 = (v6921 ^ v6536)
  t271 = (v6923 + v6609)
  t272 = (v6938 + v6930)
  t273 = (v6913 * v6656)
  t274 = (v6940 * v6656)
  t275 = (v6971 * v6969)
  t276 = (v6973 + v4952)
  t277 = (v6996 ^ v6536)
  t278 = (v6998 + v6609)
  t279 = (v7013 + v7005)
  t280 = (v7023 ^ v6536)
  t281 = (v7025 + v6609)
  t282 = (v7042 ^ v7040)
  t283 = (v7044 * v7040)
  t284 = (v7055 >> 0x3c)
  t285 = (v7064 >> 0x20)
  t286 = (v7066 >> (zext<64>(extract<7:0>(v7057)) & 0x3f))
  t287 = (v7080 + v7032)
  t288 = (v7073 ^ v7051)
  t289 = (v7090 * v7040)
  t290 = (v7103 ^ v7101)
  t291 = (v7105 * v7101)
  t292 = (v7116 >> 0x3c)
  t293 = (v7125 >> 0x20)
  t294 = (v7127 >> (zext<64>(extract<7:0>(v7118)) & 0x3f))
  t295 = (v7134 ^ v7112)
  t296 = (v7141 * v7101)
  t297 = (v7097 ^ v7148)
  t298 = (v7161 ^ v7159)
  t299 = (v7163 * v7159)
  t300 = (v7174 >> 0x3c)
  t301 = (v7183 >> 0x20)
  t302 = (v7185 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t303 = (v7199 + v7152)
  t304 = (v7192 ^ v7170)
  t305 = (v7209 * v7159)
  t306 = (v7216 ^ v7148)
  t307 = (v7229 ^ v7227)
  t308 = (v7231 * v7227)
  t309 = (v7242 >> 0x3c)
  t310 = (v7251 >> 0x20)
  t311 = (v7253 >> (zext<64>(extract<7:0>(v7244)) & 0x3f))
  t312 = (v7267 ^ v7220)
  t313 = (v7260 ^ v7238)
  t314 = (v7276 * v7227)
  t315 = (v7283 ^ v7148)
  t316 = (v7294 ^ v7287)
  t317 = (v7015 * v6656)
  t318 = (v7082 * v6656)
  t319 = (v7296 | v7269)
  t320 = concat(0x0, ((v7345 == 1) ? 0x1 : 0x0))
  t321 = (v6829 ^ v7349)
  t322 = (v7351 * v7349)
  t323 = (v7362 >> 0x3c)
  t324 = (v7371 >> 0x20)
  t325 = (v7373 >> (zext<64>(extract<7:0>(v7364)) & 0x3f))
  t326 = (v7380 ^ v7358)
  t327 = (v7387 * v7349)
  t328 = (v7394 ^ v7148)
  t329 = concat(0x0, ((v7413 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v7419)
  t331 = (v7420 * v7201)
  t332 = concat(0x0, (((~(v7458) & ~(v7462)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v7679)
  t334 = zext<?>(v7682)
  t335 = zext<?>(v7691)
  t336 = (v7705 - v7431)
  t337 = (v7720 + 0x111a45)
  t338 = (v7728 * v7692)
  t339 = (v7736 + v7707)
  t340 = (v7942 - v7934)
  t341 = (v7952 + v7944)
  t342 = zext<?>(v8159)
  t343 = concat(extract<63:8>(v8160), (extract<7:0>(v6536) & (((~(v6579) & ~(v6583)) == 1) ? 0x1 : 0x0)))
  t344 = (v8171 - v7966)
  t345 = zext<?>(v8182)
  t346 = (v8173 * v8183)
  t347 = concat(extract<63:8>(v8160), 0x0)
  t348 = (v8386 - v7966)
  t349 = (v8388 - v8196)
  t350 = (v8404 + v8396)
  t351 = (v8431 ^ v8429)
  t352 = (v8433 * v8429)
  t353 = (v8444 >> 0x3c)
  t354 = (v8453 >> 0x20)
  t355 = (v8455 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t356 = (v8462 ^ v8440)
  t357 = (v8478 ^ v8476)
  t358 = (v8480 * v8476)
  t359 = (v8491 >> 0x3c)
  t360 = (v8500 >> 0x20)
  t361 = (v8502 >> (zext<64>(extract<7:0>(v8493)) & 0x3f))
  t362 = (v8469 * v8429)
  t363 = (v8509 ^ v8487)
  t364 = (v8520 * v8476)
  t365 = (v8527 ^ v8516)
  t366 = (v8540 ^ v8538)
  t367 = (v8542 * v8538)
  t368 = (v8553 >> 0x3c)
  t369 = (v8562 >> 0x20)
  t370 = (v8564 >> (zext<64>(extract<7:0>(v8555)) & 0x3f))
  t371 = (v8578 ^ v8531)
  t372 = (v8571 ^ v8549)
  t373 = (v8587 * v8538)
  t374 = (v8594 ^ v8516)
  t375 = (v8605 ^ v8598)
  t376 = zext<?>(v8629)
  t377 = concat(extract<63:8>(v8630), (extract<7:0>(v6536) ^ 0x1))
  t378 = zext<?>(v8643)
  t379 = concat(extract<63:8>(v8644), (extract<7:0>(v6536) & (((~(v6650) & ~(v6654)) == 1) ? 0x1 : 0x0)))
  t380 = (v8655 + v7966)
  t381 = (v8665 - v8657)
  t382 = zext<?>(v8676)
  t383 = (v8667 * v8677)
  t384 = (v8607 | v8580)
  t385 = concat(extract<63:8>(v7314), ((v8699 == 1) ? 0x1 : 0x0))
  t386 = (v8705 ^ v8703)
  t387 = (v8707 * v8703)
  t388 = (v8718 >> 0x3c)
  t389 = (v8727 >> 0x20)
  t390 = (v8729 >> (zext<64>(extract<7:0>(v8720)) & 0x3f))
  t391 = concat(extract<63:8>(v7314), (((v8699 == 1) ? 0x1 : 0x0) & (((~(v6650) & ~(v6654)) == 1) ? 0x1 : 0x0)))
  t392 = (v8736 ^ v8714)
  t393 = (v8750 * v8703)
  t394 = (v8757 ^ v8516)
  t395 = concat(0x0, ((v8783 == 1) ? 0x1 : 0x0))
  t396 = (v8791 ^ v8789)
  t397 = (v8793 * v8789)
  t398 = (v8804 >> 0x3c)
  t399 = (v8813 >> 0x20)
  t400 = (v8815 >> (zext<64>(extract<7:0>(v8806)) & 0x3f))
  t401 = zext<?>(v8830)
  t402 = zext<?>(v8833)
  t403 = (v8822 ^ v8800)
  t404 = (v8841 * v8789)
  t405 = (v8848 ^ v8516)
  t406 = (v8870 - v7966)
  t407 = (v8872 - v8196)
  t408 = (v8888 - v8690)
  t409 = (v8904 + v8896)
  t410 = (v8657 + v6766)
  t411 = (v8914 + v8690)
  t412 = (v8906 * v8834)
  t413 = (v8922 + v8930)
  t414 = (v8959 & v8955)
  t415 = (v8961 + v8961)
  t416 = (v8955 + v8957)
  t417 = (v8976 - v8968)
  t418 = (v8996 & v8994)
  t419 = (v8984 & v8994)
  t420 = (v8986 & v8994)
  t421 = (v9028 * v9030)
  t422 = (v9036 * v9032)
  t423 = (v9038 + v9030)
  t424 = (v9050 >> 0x24)
  t425 = (v9059 >> 0x23)
  t426 = zext<?>(v9068)
  t427 = concat(0x0, (((~(v9085) & ~(v9089)) == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v9093)
  t429 = zext<?>(v9109)
  t430 = zext<?>(v9118)
  t431 = (v9127 * v9032)
  t432 = zext<?>(v9133)
  t433 = (v9134 << 0x24)
  t434 = (v9012 - v9030)
  t435 = (v9149 + v9142)
  t436 = (v9157 + v9129)
  t437 = (v9165 * v9173)
  t438 = (v9042 + v9175)
  t439 = (v9129 - v9175)
  t440 = (v9195 * v9030)
  t441 = (v9197 + v9187)
  t442 = (v9231 | v8934)
  t443 = (v9223 * v9233)
  t444 = (v9240 + v9215)
  t445 = (v9252 - v8957)
  t446 = (v9254 * v9233)
  t447 = (v9262 + v8957)
  t448 = zext<?>(v9300)
  t449 = (v9307 * v9266)
  t450 = (v9327 - v9329)
  t451 = (v9331 * v9266)
  t452 = (v9339 + v9329)
  t453 = (v9362 * v9298)
  t454 = zext<?>(v9376)
  t455 = zext<?>(v9381)
  t456 = concat(extract<63:8>(v8934), ((v7437 == 1) ? 0x1 : 0x0))
  t457 = concat(extract<63:8>(v9377), (v9375 | ((v7437 == 1) ? 0x1 : 0x0)))
  t458 = (0xffffffffffeee5bb + (v9411 + v8947))
  t459 = concat(extract<63:8>(v9450), 0x1)
  t460 = concat(extract<63:8>(v9450), (0x1 | ((v7437 == 1) ? 0x1 : 0x0)))
  t461 = concat(extract<63:8>(v9450), ((0x1 | ((v7437 == 1) ? 0x1 : 0x0)) & (v9375 | ((v7437 == 1) ? 0x1 : 0x0))))
  t462 = zext<?>(v9504)
  t463 = (v9505 | v9368)
  t464 = (v9507 * v9298)
  t465 = (v9520 * v9514)
  t466 = (v9527 + v9364)
  t467 = (v9514 * v9539)
  t468 = (v9541 + v6977)
  t469 = (v9545 * v9553)
  t470 = (v9555 + v9531)
  t471 = (v9578 ^ v9580)
  t472 = (v9589 - v9582)
  t473 = (v9599 + v9591)
  t474 = (v9609 | v9382)
  t475 = (v9620 | v9553)
  t476 = (v9627 * v9601)
  t477 = (v9638 + v9582)
  t478 = (v9640 + v9634)
  t479 = (v9667 ^ v9580)
  t480 = (v9678 - v9669)
  t481 = (v9688 + v9680)
  t482 = (v9690 * v7692)
  t483 = (v9680 - v9698)
  t484 = (v9710 + v9702)
  t485 = (v9712 + v7916)
  t486 = (v9702 + v8368)
  t487 = (v9748 + v9740)
  t488 = (v9409 - v9669)
  t489 = (v9762 - v9698)
  t490 = (v9794 + v9786)
  t491 = (v9698 + v9669)
  t492 = (v9828 + v9820)
  t493 = (v9796 * v9553)
  t494 = (v9830 + v9840)
  t495 = (v9863 ^ v9580)
  t496 = (v9874 + v9872)
  t497 = (v9865 - v9876)
  t498 = (v9884 - v9894)
  t499 = (v9904 + v9896)
  t500 = (v9906 * v9838)
  t501 = (v9894 + v9892)
  t502 = (v9918 + v9914)
  t503 = (v9934 + v9926)
  t504 = (v9936 + 0x59928)
  t505 = (v9957 + v8852)
  t506 = (v9959 * v8834)
  t507 = (v9892 + v9934)
  t508 = (v9971 + v9967)
  t509 = (v9021 * v10000)
  t510 = (v10006 + v10002)
  t511 = (v10008 * v8183)
  t512 = (v9998 * v9411)
  t513 = (v10002 - v10016)
  t514 = (v9411 + v10024)
  t515 = (v10052 + v10044)
  t516 = (v10054 * v9838)
  t517 = (v10020 + v9872)
  t518 = (v10066 + v10016)
  t519 = (v10082 + v10062)
  t520 = (v10098 + v10090)
  t521 = (v10100 + v9413)
  t522 = (v10272 * v10270)
  t523 = (v10278 >> 0x20)
  t524 = (v10287 >> 0x3c)
  t525 = (v10280 >> (zext<64>(extract<7:0>(v10289)) & 0x3f))
  t526 = (v10296 ^ v10274)
  t527 = (v10303 * v10270)
  t528 = (v10310 ^ v10268)
  t529 = (v10321 * v10314)
  t530 = (v10327 ^ v10268)
  t531 = (v10329 ^ v10323)
  t532 = (v10343 * v10314)
  t533 = (v10349 ^ v10345)
  t534 = (v10358 * v10314)
  t535 = (v10364 - v10360)
  t536 = extract<63:56>(v2048)
  t537 = extract<55:48>(v2048)
  t538 = extract<47:40>(v2048)
  t539 = extract<39:32>(v2048)
  t540 = extract<31:24>(v2048)
  t541 = extract<23:16>(v2048)
  t542 = extract<15:8>(v2048)
  t543 = extract<63:56>(v2050)
  t544 = extract<55:48>(v2050)
  t545 = extract<47:40>(v2050)
  t546 = extract<39:32>(v2050)
  t547 = extract<31:24>(v2050)
  t548 = extract<23:16>(v2050)
  t549 = extract<15:8>(v2050)
  t550 = extract<63:56>(v2054)
  t551 = extract<55:48>(v2054)
  t552 = extract<47:40>(v2054)
  t553 = extract<39:32>(v2054)
  t554 = extract<31:24>(v2054)
  t555 = extract<23:16>(v2054)
  t556 = extract<15:8>(v2054)
  t557 = extract<63:56>(v2058)
  t558 = extract<55:48>(v2058)
  t559 = extract<47:40>(v2058)
  t560 = extract<39:32>(v2058)
  t561 = extract<31:24>(v2058)
  t562 = extract<23:16>(v2058)
  t563 = extract<15:8>(v2058)
  t564 = extract<63:56>(v2056)
  t565 = extract<55:48>(v2056)
  t566 = extract<47:40>(v2056)
  t567 = extract<39:32>(v2056)
  t568 = extract<31:24>(v2056)
  t569 = extract<23:16>(v2056)
  t570 = extract<15:8>(v2056)
  t571 = extract<63:56>(v2051)
  t572 = extract<55:48>(v2051)
  t573 = extract<47:40>(v2051)
  t574 = extract<39:32>(v2051)
  t575 = extract<31:24>(v2051)
  t576 = extract<23:16>(v2051)
  t577 = extract<15:8>(v2051)
  t578 = extract<63:56>(v2053)
  t579 = extract<55:48>(v2053)
  t580 = extract<47:40>(v2053)
  t581 = extract<39:32>(v2053)
  t582 = extract<31:24>(v2053)
  t583 = extract<23:16>(v2053)
  t584 = extract<15:8>(v2053)
  t585 = extract<63:56>(v2055)
  t586 = extract<55:48>(v2055)
  t587 = extract<47:40>(v2055)
  t588 = extract<39:32>(v2055)
  t589 = extract<31:24>(v2055)
  t590 = extract<23:16>(v2055)
  t591 = extract<15:8>(v2055)
  t592 = extract<63:56>(v2057)
  t593 = extract<55:48>(v2057)
  t594 = extract<47:40>(v2057)
  t595 = extract<39:32>(v2057)
  t596 = extract<31:24>(v2057)
  t597 = extract<23:16>(v2057)
  t598 = extract<15:8>(v2057)
  t599 = extract<63:56>(v2403)
  t600 = extract<55:48>(v2403)
  t601 = extract<47:40>(v2403)
  t602 = extract<39:32>(v2403)
  t603 = extract<31:24>(v2403)
  t604 = extract<23:16>(v2403)
  t605 = extract<15:8>(v2403)
  t606 = extract<63:56>(v2059)
  t607 = extract<55:48>(v2059)
  t608 = extract<47:40>(v2059)
  t609 = extract<39:32>(v2059)
  t610 = extract<31:24>(v2059)
  t611 = extract<23:16>(v2059)
  t612 = extract<15:8>(v2059)
  t613 = extract<63:56>(v2049)
  t614 = extract<55:48>(v2049)
  t615 = extract<47:40>(v2049)
  t616 = extract<39:32>(v2049)
  t617 = extract<31:24>(v2049)
  t618 = extract<23:16>(v2049)
  t619 = extract<15:8>(v2049)
  t620 = extract<63:56>(v3237)
  t621 = extract<55:48>(v3237)
  t622 = extract<47:40>(v3237)
  t623 = extract<39:32>(v3237)
  t624 = extract<31:24>(v3237)
  t625 = extract<23:16>(v3237)
  t626 = extract<15:8>(v3237)
  t627 = (v3472 - v3479)
  t628 = (extract<31:0>(v3496) & extract<31:0>(v3419))
  t629 = extract<63:56>(v3646)
  t630 = extract<55:48>(v3646)
  t631 = extract<47:40>(v3646)
  t632 = extract<39:32>(v3646)
  t633 = extract<31:24>(v3646)
  t634 = extract<23:16>(v3646)
  t635 = extract<15:8>(v3646)
  t636 = (extract<31:0>(v3871) & 0x1)
  t637 = extract<63:56>(v3874)
  t638 = extract<55:48>(v3874)
  t639 = extract<47:40>(v3874)
  t640 = extract<39:32>(v3874)
  t641 = extract<31:24>(v3873)
  t642 = extract<23:16>(v3873)
  t643 = extract<15:8>(v3873)
  t644 = extract<63:56>(v3945)
  t645 = extract<55:48>(v3945)
  t646 = extract<47:40>(v3945)
  t647 = extract<39:32>(v3945)
  t648 = extract<31:24>(v3945)
  t649 = extract<23:16>(v3945)
  t650 = extract<15:8>(v3945)
  t651 = extract<63:56>(v4434)
  t652 = extract<55:48>(v4434)
  t653 = extract<47:40>(v4434)
  t654 = extract<39:32>(v4434)
  t655 = extract<31:24>(v4434)
  t656 = extract<23:16>(v4434)
  t657 = extract<15:8>(v4434)
  t658 = (v4765 - v4772)
  t659 = extract<63:56>(v4857)
  t660 = extract<55:48>(v4857)
  t661 = extract<47:40>(v4857)
  t662 = extract<39:32>(v4857)
  t663 = extract<31:24>(v4857)
  t664 = extract<23:16>(v4857)
  t665 = extract<15:8>(v4857)
  t666 = extract<63:56>(v4952)
  t667 = extract<55:48>(v4952)
  t668 = extract<47:40>(v4952)
  t669 = extract<39:32>(v4952)
  t670 = extract<31:24>(v4952)
  t671 = extract<23:16>(v4952)
  t672 = extract<15:8>(v4952)
  t673 = extract<31:0>(v4973)
  t674 = (v4975 & 0x7fffff)
  t675 = (v4986 & 0x3b567)
  t676 = (v4989 + v4989)
  t677 = extract<31:0>((0x43b567 + v4973))
  t678 = (v5006 & 0x7fffff)
  t679 = -(v4997)
  t680 = extract<31:0>((v4973 + v5018))
  t681 = (v5026 + 0x43b567)
  t682 = (v5029 & 0x7fffff)
  t683 = extract<31:0>(v5048)
  t684 = (v5055 & 0x7fffff)
  t685 = (extract<31:0>(v5070) & 0x17cdff)
  t686 = (v5038 - v5009)
  t687 = (v5009 - v4978)
  t688 = ((extract<31:0>(v5048) + 0x4be6ff) + zext<?>(v5104))
  t689 = extract<63:56>(v5119)
  t690 = extract<55:48>(v5119)
  t691 = extract<47:40>(v5119)
  t692 = extract<39:32>(v5119)
  t693 = extract<31:24>(v5119)
  t694 = extract<23:16>(v5119)
  t695 = extract<15:8>(v5119)
  t696 = extract<63:56>(v5132)
  t697 = extract<55:48>(v5132)
  t698 = extract<47:40>(v5132)
  t699 = extract<39:32>(v5132)
  t700 = extract<31:24>(v5132)
  t701 = extract<23:16>(v5132)
  t702 = extract<15:8>(v5132)
  t703 = extract<63:56>(v5145)
  t704 = extract<55:48>(v5145)
  t705 = extract<47:40>(v5145)
  t706 = extract<39:32>(v5145)
  t707 = extract<31:24>(v5145)
  t708 = extract<23:16>(v5145)
  t709 = extract<15:8>(v5145)
  t710 = extract<63:56>(v5158)
  t711 = extract<55:48>(v5158)
  t712 = extract<47:40>(v5158)
  t713 = extract<39:32>(v5158)
  t714 = extract<31:24>(v5158)
  t715 = extract<23:16>(v5158)
  t716 = extract<15:8>(v5158)
  t717 = (v5110 - v5077)
  t718 = (v5203 - extract<31:0>(v5100))
  t719 = (v5212 & 0x7fffff)
  t720 = (v5110 & 0x7fffff)
  t721 = (extract<31:0>(v5264) & 0x3f585)
  t722 = (v5237 - v5245)
  t723 = (v5077 + extract<31:0>(v5100))
  t724 = (extract<31:0>(v5312) & extract<31:0>(v5100))
  t725 = (v5314 | extract<31:0>(v5294))
  t726 = (v5322 + v5271)
  t727 = (v5245 - v5058)
  t728 = (extract<31:0>(v5257) + zext<?>(v5341))
  t729 = (v5347 - v5330)
  t730 = (v5356 + 0x1fac2)
  t731 = extract<63:56>(v5649)
  t732 = extract<55:48>(v5649)
  t733 = extract<47:40>(v5649)
  t734 = extract<39:32>(v5649)
  t735 = extract<31:24>(v5649)
  t736 = extract<23:16>(v5649)
  t737 = extract<15:8>(v5649)
  t738 = extract<63:56>(v5629)
  t739 = extract<55:48>(v5629)
  t740 = extract<47:40>(v5629)
  t741 = extract<39:32>(v5629)
  t742 = extract<31:24>(v5629)
  t743 = extract<23:16>(v5629)
  t744 = extract<15:8>(v5629)
  t745 = extract<63:56>(v5722)
  t746 = extract<55:48>(v5722)
  t747 = extract<47:40>(v5722)
  t748 = extract<39:32>(v5722)
  t749 = extract<31:24>(v5722)
  t750 = extract<23:16>(v5722)
  t751 = extract<15:8>(v5722)
  t752 = extract<63:56>(v5791)
  t753 = extract<55:48>(v5791)
  t754 = extract<47:40>(v5791)
  t755 = extract<39:32>(v5791)
  t756 = extract<31:24>(v5791)
  t757 = extract<23:16>(v5791)
  t758 = extract<15:8>(v5791)
  t759 = extract<63:56>(v5497)
  t760 = extract<55:48>(v5497)
  t761 = extract<47:40>(v5497)
  t762 = extract<39:32>(v5497)
  t763 = extract<31:24>(v5497)
  t764 = extract<23:16>(v5497)
  t765 = extract<15:8>(v5497)
  t766 = extract<31:0>(v5975)
  t767 = (v5977 & 0xdee91e3)
  t768 = (v5980 + v5980)
  t769 = (extract<31:0>(v6044) & 0xc0f4813)
  t770 = (v6028 - v6021)
  t771 = (extract<31:0>(v6037) + zext<?>(v6061))
  t772 = (v6028 - v6076)
  t773 = (v6067 - (v6051 + zext<?>(v6085)))
  t774 = extract<63:56>(v5942)
  t775 = extract<55:48>(v5942)
  t776 = extract<47:40>(v5942)
  t777 = extract<39:32>(v5942)
  t778 = extract<31:24>(v5942)
  t779 = extract<23:16>(v5942)
  t780 = extract<15:8>(v5942)
  t781 = (v6091 + 0x607a409)
  t782 = extract<63:56>(v6189)
  t783 = extract<55:48>(v6189)
  t784 = extract<47:40>(v6189)
  t785 = extract<39:32>(v6189)
  t786 = extract<31:24>(v6189)
  t787 = extract<23:16>(v6189)
  t788 = extract<15:8>(v6189)
  t789 = extract<63:56>(v6288)
  t790 = extract<55:48>(v6288)
  t791 = extract<47:40>(v6288)
  t792 = extract<39:32>(v6288)
  t793 = extract<31:24>(v6288)
  t794 = extract<23:16>(v6288)
  t795 = extract<15:8>(v6288)
  t796 = extract<63:56>(v6317)
  t797 = extract<55:48>(v6317)
  t798 = extract<47:40>(v6317)
  t799 = extract<39:32>(v6317)
  t800 = extract<31:24>(v6317)
  t801 = extract<23:16>(v6317)
  t802 = extract<15:8>(v6317)
  t803 = extract<63:56>(v6505)
  t804 = extract<55:48>(v6505)
  t805 = extract<47:40>(v6505)
  t806 = extract<39:32>(v6505)
  t807 = extract<31:24>(v6505)
  t808 = extract<23:16>(v6505)
  t809 = extract<15:8>(v6505)
  t810 = (v6536 - v6538)
  t811 = (v6536 - v6568)
  t812 = (v6536 - v6639)
  t813 = extract<63:56>(v6766)
  t814 = extract<55:48>(v6766)
  t815 = extract<47:40>(v6766)
  t816 = extract<39:32>(v6766)
  t817 = extract<31:24>(v6766)
  t818 = extract<23:16>(v6766)
  t819 = extract<15:8>(v6766)
  t820 = extract<63:56>(v6791)
  t821 = extract<55:48>(v6791)
  t822 = extract<47:40>(v6791)
  t823 = extract<39:32>(v6791)
  t824 = extract<31:24>(v6791)
  t825 = extract<23:16>(v6791)
  t826 = extract<15:8>(v6791)
  t827 = extract<63:56>(v6816)
  t828 = extract<55:48>(v6816)
  t829 = extract<47:40>(v6816)
  t830 = extract<39:32>(v6816)
  t831 = extract<31:24>(v6816)
  t832 = extract<23:16>(v6816)
  t833 = extract<15:8>(v6816)
  t834 = extract<63:56>(v6844)
  t835 = extract<55:48>(v6844)
  t836 = extract<47:40>(v6844)
  t837 = extract<39:32>(v6844)
  t838 = extract<31:24>(v6844)
  t839 = extract<23:16>(v6844)
  t840 = extract<15:8>(v6844)
  t841 = extract<63:56>(v6857)
  t842 = extract<55:48>(v6857)
  t843 = extract<47:40>(v6857)
  t844 = extract<39:32>(v6857)
  t845 = extract<31:24>(v6857)
  t846 = extract<23:16>(v6857)
  t847 = extract<15:8>(v6857)
  t848 = extract<63:56>(v6870)
  t849 = extract<55:48>(v6870)
  t850 = extract<47:40>(v6870)
  t851 = extract<39:32>(v6870)
  t852 = extract<31:24>(v6870)
  t853 = extract<23:16>(v6870)
  t854 = extract<15:8>(v6870)
  t855 = extract<63:56>(v6783)
  t856 = extract<55:48>(v6783)
  t857 = extract<47:40>(v6783)
  t858 = extract<39:32>(v6783)
  t859 = extract<31:24>(v6783)
  t860 = extract<23:16>(v6783)
  t861 = extract<15:8>(v6783)
  t862 = extract<63:56>(v6952)
  t863 = extract<55:48>(v6952)
  t864 = extract<47:40>(v6952)
  t865 = extract<39:32>(v6952)
  t866 = extract<31:24>(v6952)
  t867 = extract<23:16>(v6952)
  t868 = extract<15:8>(v6952)
  t869 = extract<63:56>(v6977)
  t870 = extract<55:48>(v6977)
  t871 = extract<47:40>(v6977)
  t872 = extract<39:32>(v6977)
  t873 = extract<31:24>(v6977)
  t874 = extract<23:16>(v6977)
  t875 = extract<15:8>(v6977)
  t876 = extract<63:56>(v7318)
  t877 = extract<55:48>(v7318)
  t878 = extract<47:40>(v7318)
  t879 = extract<39:32>(v7318)
  t880 = extract<31:24>(v7318)
  t881 = extract<23:16>(v7318)
  t882 = extract<15:8>(v7318)
  t883 = (v7398 - v7405)
  t884 = (extract<31:0>(v7417) & extract<31:0>(v7347))
  t885 = (v6536 - v7433)
  t886 = ((v7437 == 1) ? 0x1 : 0x0)
  t887 = (v6536 - v7447)
  t888 = extract<31:0>(v6536)
  t889 = (v7679 & extract<31:0>(v7464))
  t890 = extract<7:0>(v7682)
  t891 = zext<?>(v7690)
  t892 = extract<63:56>(v7692)
  t893 = extract<55:48>(v7692)
  t894 = extract<47:40>(v7692)
  t895 = extract<39:32>(v7692)
  t896 = extract<31:24>(v7691)
  t897 = extract<23:16>(v7691)
  t898 = extract<15:8>(v7691)
  t899 = extract<63:56>(v7431)
  t900 = extract<55:48>(v7431)
  t901 = extract<47:40>(v7431)
  t902 = extract<39:32>(v7431)
  t903 = extract<31:24>(v7431)
  t904 = extract<23:16>(v7431)
  t905 = extract<15:8>(v7431)
  t906 = (extract<7:0>(v6536) & (((~(v6579) & ~(v6583)) == 1) ? 0x1 : 0x0))
  t907 = zext<?>(v8181)
  t908 = extract<63:56>(v8183)
  t909 = extract<55:48>(v8183)
  t910 = extract<47:40>(v8183)
  t911 = extract<39:32>(v8183)
  t912 = extract<31:24>(v8182)
  t913 = extract<23:16>(v8182)
  t914 = extract<15:8>(v8182)
  t915 = extract<63:56>(v6536)
  t916 = extract<55:48>(v6536)
  t917 = extract<47:40>(v6536)
  t918 = extract<39:32>(v6536)
  t919 = extract<31:24>(v6536)
  t920 = extract<23:16>(v6536)
  t921 = extract<15:8>(v6536)
  t922 = (extract<7:0>(v6536) ^ 0x1)
  t923 = (extract<7:0>(v6536) & (((~(v6650) & ~(v6654)) == 1) ? 0x1 : 0x0))
  t924 = zext<?>(v8675)
  t925 = extract<63:56>(v8677)
  t926 = extract<55:48>(v8677)
  t927 = extract<47:40>(v8677)
  t928 = extract<39:32>(v8677)
  t929 = extract<31:24>(v8676)
  t930 = extract<23:16>(v8676)
  t931 = extract<15:8>(v8676)
  t932 = (v8761 - v8768)
  t933 = (((v8699 == 1) ? 0x1 : 0x0) & (((~(v6650) & ~(v6654)) == 1) ? 0x1 : 0x0))
  t934 = zext<?>(v8829)
  t935 = (extract<31:0>(v8787) & v8830)
  t936 = extract<63:56>(v8852)
  t937 = extract<55:48>(v8852)
  t938 = extract<47:40>(v8852)
  t939 = extract<39:32>(v8852)
  t940 = extract<31:24>(v8852)
  t941 = extract<23:16>(v8852)
  t942 = extract<15:8>(v8852)
  t943 = extract<63:56>(v8834)
  t944 = extract<55:48>(v8834)
  t945 = extract<47:40>(v8834)
  t946 = extract<39:32>(v8834)
  t947 = extract<31:24>(v8833)
  t948 = extract<23:16>(v8833)
  t949 = extract<15:8>(v8833)
  t950 = (extract<31:0>(v9061) & 0xfef88ac)
  t951 = (v9012 - v9005)
  t952 = (extract<31:0>(v9091) | v9068)
  t953 = (v9005 - v8998)
  t954 = (extract<31:0>(v9052) + zext<?>(v9103))
  t955 = (v9109 - v9093)
  t956 = (v9118 + 0x7f7c456)
  t957 = extract<63:56>(v9233)
  t958 = extract<55:48>(v9233)
  t959 = extract<47:40>(v9233)
  t960 = extract<39:32>(v9233)
  t961 = extract<31:24>(v9233)
  t962 = extract<23:16>(v9233)
  t963 = extract<15:8>(v9233)
  t964 = extract<63:56>(v9279)
  t965 = extract<55:48>(v9279)
  t966 = extract<47:40>(v9279)
  t967 = extract<39:32>(v9279)
  t968 = extract<31:24>(v9279)
  t969 = extract<23:16>(v9279)
  t970 = extract<15:8>(v9279)
  t971 = (extract<31:0>(v9298) * 0x9b52d2f7)
  t972 = zext<?>(v9375)
  t973 = (v9376 & 0x1)
  t974 = extract<63:56>(v9413)
  t975 = extract<55:48>(v9413)
  t976 = extract<47:40>(v9413)
  t977 = extract<39:32>(v9413)
  t978 = extract<31:24>(v9413)
  t979 = extract<23:16>(v9413)
  t980 = extract<15:8>(v9413)
  t981 = extract<63:56>(v9244)
  t982 = extract<55:48>(v9244)
  t983 = extract<47:40>(v9244)
  t984 = extract<39:32>(v9244)
  t985 = extract<31:24>(v9244)
  t986 = extract<23:16>(v9244)
  t987 = extract<15:8>(v9244)
  t988 = extract<63:56>(v9450)
  t989 = extract<55:48>(v9450)
  t990 = extract<47:40>(v9450)
  t991 = extract<39:32>(v9450)
  t992 = extract<31:24>(v9450)
  t993 = extract<23:16>(v9450)
  t994 = extract<15:8>(v9450)
  t995 = extract<63:56>(v9319)
  t996 = extract<55:48>(v9319)
  t997 = extract<47:40>(v9319)
  t998 = extract<39:32>(v9319)
  t999 = extract<31:24>(v9319)
  t1000 = extract<23:16>(v9319)
  t1001 = extract<15:8>(v9319)
  t1002 = extract<63:56>(v9343)
  t1003 = extract<55:48>(v9343)
  t1004 = extract<47:40>(v9343)
  t1005 = extract<39:32>(v9343)
  t1006 = extract<31:24>(v9343)
  t1007 = extract<23:16>(v9343)
  t1008 = extract<15:8>(v9343)
  t1009 = ((0x1 | ((v7437 == 1) ? 0x1 : 0x0)) & (v9375 | ((v7437 == 1) ? 0x1 : 0x0)))
  t1010 = zext<?>(v9503)
  t1011 = extract<63:56>(v9559)
  t1012 = extract<55:48>(v9559)
  t1013 = extract<47:40>(v9559)
  t1014 = extract<39:32>(v9559)
  t1015 = extract<31:24>(v9559)
  t1016 = extract<23:16>(v9559)
  t1017 = extract<15:8>(v9559)
  t1018 = extract<63:56>(v9648)
  t1019 = extract<55:48>(v9648)
  t1020 = extract<47:40>(v9648)
  t1021 = extract<39:32>(v9648)
  t1022 = extract<31:24>(v9648)
  t1023 = extract<23:16>(v9648)
  t1024 = extract<15:8>(v9648)
  t1025 = extract<63:56>(v9844)
  t1026 = extract<55:48>(v9844)
  t1027 = extract<47:40>(v9844)
  t1028 = extract<39:32>(v9844)
  t1029 = extract<31:24>(v9844)
  t1030 = extract<23:16>(v9844)
  t1031 = extract<15:8>(v9844)
  t1032 = extract<63:56>(v9938)
  t1033 = extract<55:48>(v9938)
  t1034 = extract<47:40>(v9938)
  t1035 = extract<39:32>(v9938)
  t1036 = extract<31:24>(v9938)
  t1037 = extract<23:16>(v9938)
  t1038 = extract<15:8>(v9938)
  t1039 = extract<63:56>(v9979)
  t1040 = extract<55:48>(v9979)
  t1041 = extract<47:40>(v9979)
  t1042 = extract<39:32>(v9979)
  t1043 = extract<31:24>(v9979)
  t1044 = extract<23:16>(v9979)
  t1045 = extract<15:8>(v9979)
  t1046 = extract<63:56>(v10164)
  t1047 = extract<55:48>(v10164)
  t1048 = extract<47:40>(v10164)
  t1049 = extract<39:32>(v10164)
  t1050 = extract<31:24>(v10164)
  t1051 = extract<23:16>(v10164)
  t1052 = extract<15:8>(v10164)
  t1053 = extract<63:56>(v10196)
  t1054 = extract<55:48>(v10196)
  t1055 = extract<47:40>(v10196)
  t1056 = extract<39:32>(v10196)
  t1057 = extract<31:24>(v10196)
  t1058 = extract<23:16>(v10196)
  t1059 = extract<15:8>(v10196)
  t1060 = extract<63:56>(v10194)
  t1061 = extract<55:48>(v10194)
  t1062 = extract<47:40>(v10194)
  t1063 = extract<39:32>(v10194)
  t1064 = extract<31:24>(v10194)
  t1065 = extract<23:16>(v10194)
  t1066 = extract<15:8>(v10194)
  t1067 = extract<7:0>(v10360)
  t1068 = (0x2 * extract<7:0>(v10360))
  t1069 = (0x3 * extract<7:0>(v10360))
  t1070 = (0x4 * extract<7:0>(v10360))
  t1071 = (0x5 * extract<7:0>(v10360))
  t1072 = (0x6 * extract<7:0>(v10360))
  t1073 = (0x7 * extract<7:0>(v10360))
  t1074 = (0x8 * extract<7:0>(v10360))
  t1075 = (0x9 * extract<7:0>(v10360))
  t1076 = (0xa * extract<7:0>(v10360))
  t1077 = (0xb * extract<7:0>(v10360))
  t1078 = (0xc * extract<7:0>(v10360))
  t1079 = (0xd * extract<7:0>(v10360))
  t1080 = (0xe * extract<7:0>(v10360))
  t1081 = (0xf * extract<7:0>(v10360))
  t1082 = (0x10 * extract<7:0>(v10360))
  t1083 = (0x11 * extract<7:0>(v10360))
  t1084 = (0x12 * extract<7:0>(v10360))
  t1085 = (0x13 * extract<7:0>(v10360))
  t1086 = (0x14 * extract<7:0>(v10360))
  t1087 = (0x15 * extract<7:0>(v10360))
  t1088 = (0x16 * extract<7:0>(v10360))
  t1089 = (0x17 * extract<7:0>(v10360))
  t1090 = (0x18 * extract<7:0>(v10360))
  t1091 = (0x19 * extract<7:0>(v10360))
  t1092 = (0x1a * extract<7:0>(v10360))
  t1093 = (0x1b * extract<7:0>(v10360))
  t1094 = (0x1c * extract<7:0>(v10360))
  t1095 = (0x1d * extract<7:0>(v10360))
  t1096 = (0x1e * extract<7:0>(v10360))
  t1097 = (0x1f * extract<7:0>(v10360))
  t1098 = (0x20 * extract<7:0>(v10360))
  t1099 = (0x21 * extract<7:0>(v10360))
  t1100 = (0x22 * extract<7:0>(v10360))
  t1101 = (0x23 * extract<7:0>(v10360))
  t1102 = (0x24 * extract<7:0>(v10360))
  t1103 = (0x25 * extract<7:0>(v10360))
  t1104 = (0x26 * extract<7:0>(v10360))
  t1105 = (0x27 * extract<7:0>(v10360))
  t1106 = (0x28 * extract<7:0>(v10360))
  t1107 = (0x29 * extract<7:0>(v10360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dde9d: mov rax, qword ptr [r12]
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

    // 0x14018895c: add rdi, rdx
    rdi = v2891;

    // 0x1401889a3: sub rax, rdx
    rax = v3002;

    // 0x1401889b3: mov r14, rcx
    r14 = v3020;

    // 0x1401889f0: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1401889f9: mov r15, rdi
    r15 = v2991;

    // 0x140188a00: add rsi, rdx
    rsi = v3076;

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
    rax = v4418;

    // 0x140188e5c: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140188e6e: mov r10, rdi
    r10 = v4434;

    // 0x140188e71: xor r10, r9
    r10 = t103;

    // 0x140188e74: imul r10, r9
    r10 = t104;

    // 0x140188e78: mov rcx, r10
    rcx = v4447;

    // 0x140188e7b: shr rcx, 0x3c
    rcx = t105;

    // 0x140188e7f: mov rdx, r10
    rdx = v4447;

    // 0x140188e82: shr rdx, 0x20
    rdx = t106;

    // 0x140188e86: shr rdx, cl
    rdx = t107;

    // 0x140188e93: add r11, rax
    r11 = t108;

    // 0x140188e96: xor rdx, r10
    rdx = t109;

    // 0x140188e99: imul rdx, r9
    rdx = t110;

    // 0x140188ea7: mov r10, rdi
    r10 = v4434;

    // 0x140188eaa: xor r10, r9
    r10 = t111;

    // 0x140188ead: imul r10, r9
    r10 = t112;

    // 0x140188eb1: mov rcx, r10
    rcx = v4508;

    // 0x140188eb4: shr rcx, 0x3c
    rcx = t113;

    // 0x140188eb8: mov rsi, r10
    rsi = v4508;

    // 0x140188ebb: shr rsi, 0x20
    rsi = t114;

    // 0x140188ebf: shr rsi, cl
    rsi = t115;

    // 0x140188ec2: xor rsi, r10
    rsi = t116;

    // 0x140188ec5: imul rsi, r9
    rsi = t117;

    // 0x140188ec9: xor rdx, rsi
    rdx = t118;

    // 0x140188ed6: xor r10, rdx
    r10 = t119;

    // 0x140188ee3: mov r9, rdi
    r9 = v4434;

    // 0x140188ee6: xor r9, rdx
    r9 = t120;

    // 0x140188ee9: imul r9, rdx
    r9 = t121;

    // 0x140188eed: mov rcx, r9
    rcx = v4575;

    // 0x140188ef0: shr rcx, 0x3c
    rcx = t122;

    // 0x140188ef4: mov r15, r12
    r15 = v2673;

    // 0x140188ef7: mov r12, r9
    r12 = v4575;

    // 0x140188efa: shr r12, 0x20
    r12 = t123;

    // 0x140188efe: shr r12, cl
    r12 = t124;

    // 0x140188f01: xor r12, r9
    r12 = t125;

    // 0x140188f04: imul r12, rdx
    r12 = t126;

    // 0x140188f08: xor r12, rsi
    r12 = t127;

    // 0x140188f15: xor rcx, r12
    rcx = t128;

    // 0x140188f1c: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x140188f23: mov r9, qword ptr [rbp - 8]
    r9 = v2991;

    // 0x140188f2e: add r8, rbx
    r8 = v4039;

    // 0x140188f3b: sub rdx, r8
    rdx = t129;

    // 0x140188f4a: or rcx, r10
    rcx = t130;

    // 0x140188f4d: sete r10b
    r10 = t131;

    // 0x140188f5b: mov rax, rdi
    rax = v4434;

    // 0x140188f62: xor rax, r12
    rax = t132;

    // 0x140188f65: imul rax, r12
    rax = t133;

    // 0x140188f69: mov rcx, rax
    rcx = v4718;

    // 0x140188f6c: shr rcx, 0x3c
    rcx = t134;

    // 0x140188f70: mov r13, rax
    r13 = v4718;

    // 0x140188f73: shr r13, 0x20
    r13 = t135;

    // 0x140188f77: shr r13, cl
    r13 = t136;

    // 0x140188f7a: and r10b, r9b
    r10 = t137;

    // 0x140188f7d: xor r13, rax
    r13 = t138;

    // 0x140188f80: imul r13, r12
    r13 = t139;

    // 0x140188f84: xor r13, rsi
    r13 = t140;

    // 0x140188f99: sete cl
    rcx = t141;

    // 0x140188fa2: mov r12, rcx
    r12 = v4788;

    // 0x140188fb3: xor rdi, rax
    rdi = t142;

    // 0x140188fb6: imul rdi, rax
    rdi = t143;

    // 0x140188fba: mov rcx, rdi
    rcx = v4817;

    // 0x140188fbd: shr rcx, 0x3c
    rcx = t144;

    // 0x140188fc1: mov r9, rdi
    r9 = v4817;

    // 0x140188fc4: shr r9, 0x20
    r9 = t145;

    // 0x140188fc8: shr r9, cl
    r9 = t146;

    // 0x140188fcb: xor r9, rdi
    r9 = t147;

    // 0x140188fce: imul r9, rax
    r9 = t148;

    // 0x140188fd2: xor r9, rsi
    r9 = t149;

    // 0x140188fdc: mov rax, r9
    rax = v4857;

    // 0x140188fdf: sub rax, rbx
    rax = t150;

    // 0x140188fe2: sub rax, r14
    rax = v4877;

    // 0x140188fe5: sub rax, r11
    rax = v4885;

    // 0x140188fe8: sub rax, rdx
    rax = v4893;

    // 0x140188ff5: add rcx, rax
    rcx = t151;

    // 0x140188ff8: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x140188fff: add r8, rax
    r8 = t152;

    // 0x140189002: add r8, rdx
    r8 = v4932;

    // 0x140189009: add r8, rcx
    r8 = v4940;

    // 0x140189016: mov r9, qword ptr [rbp - 0x18]
    r9 = v3646;

    // 0x14018901a: mov ecx, r9d
    rcx = t153;

    // 0x14018901d: and ecx, r8d
    rcx = t154;

    // 0x140189020: mov eax, r9d
    rax = t155;

    // 0x140189023: and eax, 0x3b567
    rax = t156;

    // 0x140189028: add eax, eax
    rax = t157;

    // 0x14018902a: lea edx, [r9 + 0x43b567]
    rdx = t158;

    // 0x140189031: and edx, r8d
    rdx = t159;

    // 0x140189034: neg eax
    rax = t160;

    // 0x140189036: lea esi, [r9 + rax]
    rsi = t161;

    // 0x14018903a: add esi, 0x43b567
    rsi = t162;

    // 0x140189040: and esi, r8d
    rsi = t163;

    // 0x140189043: mov rax, r9
    rax = v4973;

    // 0x140189046: shr rax, 0x17
    rax = t164;

    // 0x14018904a: mov edi, eax
    rdi = t165;

    // 0x14018904c: and edi, r8d
    rdi = t166;

    // 0x14018904f: mov r10, r9
    r10 = v4973;

    // 0x140189052: mov rbx, r9
    rbx = v4973;

    // 0x140189055: shr r10, 0x16
    r10 = t167;

    // 0x140189059: and r10d, 0x17cdff
    r10 = t168;

    // 0x140189065: seta r13b
    r13 = t169;

    // 0x14018906b: adc eax, 0x4be6ff
    rax = t170;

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
    rcx = t170;

    // 0x1401890bc: sub ecx, r10d
    rcx = t171;

    // 0x1401890bf: sub ecx, r13d
    rcx = t172;

    // 0x1401890c2: mov r11d, ecx
    r11 = t172;

    // 0x1401890c5: shl rcx, 0x17
    rcx = t173;

    // 0x1401890c9: or rsi, rcx
    rsi = t174;

    // 0x1401890cc: and r11d, r8d
    r11 = t175;

    // 0x1401890cf: and eax, r8d
    rax = t176;

    // 0x1401890d2: mov rcx, rbx
    rcx = v5068;

    // 0x1401890d5: mov r8, rbx
    r8 = v5068;

    // 0x1401890d8: shr r8, 0x2e
    r8 = t177;

    // 0x1401890dc: shr rcx, 0x2d
    rcx = t178;

    // 0x1401890e0: and ecx, 0x3f585
    rcx = t179;

    // 0x1401890eb: seta dl
    rdx = t180;

    // 0x1401890f1: add r10d, r13d
    r10 = t181;

    // 0x1401890f4: sete r11b
    r11 = t182;

    // 0x1401890f8: and r11d, r13d
    r11 = t183;

    // 0x1401890fb: or r11d, edx
    r11 = t184;

    // 0x1401890fe: add r11d, ecx
    r11 = t185;

    // 0x140189103: adc r8d, 0
    r8 = t186;

    // 0x140189107: sub r8d, r11d
    r8 = t187;

    // 0x140189114: and rcx, rsi
    rcx = t188;

    // 0x140189117: add r8d, 0x1fac2
    r8 = t189;

    // 0x14018911e: shl r8, 0x2e
    r8 = t190;

    // 0x140189122: or rcx, r8
    rcx = t191;

    // 0x14018912f: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x14018914d: imul r13, rcx
    r13 = t192;

    // 0x14018915b: mov r9, qword ptr [rbp - 8]
    r9 = v4788;

    // 0x14018915f: mov rbx, r9
    rbx = v5434;

    // 0x140189162: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4670;

    // 0x140189166: or rbx, rdi
    rbx = v5438;

    // 0x140189169: mov rax, qword ptr [rbp - 0x20]
    rax = v2837;

    // 0x14018916d: or rax, r8
    rax = v5447;

    // 0x140189170: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4329;

    // 0x140189174: or rax, rsi
    rax = v5449;

    // 0x140189177: or rax, rbx
    rax = v5458;

    // 0x14018917e: mov r10, qword ptr [rbp - 0x18]
    r10 = v3646;

    // 0x140189182: sub r10, rcx
    r10 = t193;

    // 0x140189185: imul r10, rax
    r10 = v5485;

    // 0x140189189: add r10, rcx
    r10 = t194;

    // 0x14018918c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3237;

    // 0x140189193: sub rcx, rax
    rcx = t195;

    // 0x140189196: mov r11, qword ptr [rbp - 0x90]
    r11 = v4211;

    // 0x1401891a1: add rax, rcx
    rax = v5505;

    // 0x1401891a4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x1401891ab: sub rdx, rax
    rdx = t196;

    // 0x1401891ae: add rdx, r12
    rdx = t197;

    // 0x1401891b1: sub r13, rax
    r13 = t198;

    // 0x1401891b8: mov r12, rsi
    r12 = v5456;

    // 0x1401891bb: sub rdx, r13
    rdx = v5539;

    // 0x1401891be: mov rsi, rdx
    rsi = v5561;

    // 0x1401891cb: add rdx, rsi
    rdx = t199;

    // 0x1401891ce: add rax, r13
    rax = v5521;

    // 0x1401891d1: add r13, rcx
    r13 = v5517;

    // 0x1401891d8: add rax, rdx
    rax = v5581;

    // 0x1401891db: add r13, rdx
    r13 = v5597;

    // 0x1401891e5: add r13, rax
    r13 = v5601;

    // 0x1401891f2: mov rax, qword ptr [rbp - 0x58]
    rax = v4952;

    // 0x1401891f6: add rax, rcx
    rax = t200;

    // 0x1401891f9: add rax, 0x3423a
    rax = t201;

    // 0x14018920a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2961;

    // 0x140189211: or rcx, r8
    rcx = v5690;

    // 0x140189214: mov rax, qword ptr [rbp - 0x38]
    rax = v5132;

    // 0x140189218: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5119;

    // 0x14018921c: sub rsi, rax
    rsi = t202;

    // 0x14018921f: or rcx, r9
    rcx = v5692;

    // 0x140189222: imul rcx, rsi
    rcx = v5703;

    // 0x140189226: add rcx, rax
    rcx = t203;

    // 0x14018922d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5171;

    // 0x140189231: sub rax, rsi
    rax = t204;

    // 0x140189234: mov rcx, rax
    rcx = v5743;

    // 0x140189237: mov rax, qword ptr [rbp - 0x30]
    rax = v3822;

    // 0x14018923b: mov rdx, r11
    rdx = v5515;

    // 0x14018923e: or rax, r11
    rax = v5753;

    // 0x140189241: mov r11, qword ptr [rbp - 0x78]
    r11 = v3874;

    // 0x140189245: or rax, r11
    rax = t205;

    // 0x140189248: or rax, rbx
    rax = v5766;

    // 0x14018924b: or rax, r12
    rax = v5773;

    // 0x14018924e: imul rax, rcx
    rax = t206;

    // 0x140189252: add rax, rsi
    rax = t207;

    // 0x140189260: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3997;

    // 0x140189277: imul rax, qword ptr [rbp - 0x20]
    rax = v5833;

    // 0x140189293: mov rax, rdx
    rax = v5755;

    // 0x140189296: mov r14, rdx
    r14 = v5755;

    // 0x140189299: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4434;

    // 0x1401892af: add rdx, rcx
    rdx = v5878;

    // 0x1401892bc: imul r8, rcx
    r8 = t208;

    // 0x1401892ce: add r8, rcx
    r8 = v5900;

    // 0x1401892d5: add rdx, r8
    rdx = v5890;

    // 0x1401892d8: sub rcx, r8
    rcx = v5906;

    // 0x1401892df: add rcx, rdx
    rcx = v5922;

    // 0x1401892e2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5145;

    // 0x1401892e6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5158;

    // 0x1401892ea: sub rdx, rbx
    rdx = t209;

    // 0x1401892ed: mov rdi, r12
    rdi = v5559;

    // 0x1401892f0: or rdi, r14
    rdi = v5876;

    // 0x1401892f7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3646;

    // 0x1401892fb: mov eax, esi
    rax = t210;

    // 0x1401892fd: and eax, 0xdee91e3
    rax = t211;

    // 0x140189302: add eax, eax
    rax = t212;

    // 0x14018930e: add r8, rsi
    r8 = t213;

    // 0x140189311: mov rdx, r8
    rdx = v5999;

    // 0x140189314: sub r8, rax
    r8 = t214;

    // 0x140189321: mov r9, rsi
    r9 = v5975;

    // 0x140189324: and r9, rax
    r9 = t215;

    // 0x140189327: and rdx, rax
    rdx = t216;

    // 0x14018932a: mov r10, rsi
    r10 = v5975;

    // 0x14018932d: shr r10, 0x23
    r10 = t217;

    // 0x140189331: shr rsi, 0x22
    rsi = t218;

    // 0x140189335: and esi, 0xc0f4813
    rsi = t219;

    // 0x14018933e: adc r10d, 0
    r10 = t220;

    // 0x140189342: and r8, rax
    r8 = t221;

    // 0x140189348: sbb r10d, esi
    r10 = t222;

    // 0x140189352: add r10d, 0x607a409
    r10 = t223;

    // 0x140189359: shl r10, 0x23
    r10 = t224;

    // 0x14018935d: mov rax, rbx
    rax = v5952;

    // 0x140189360: sub r8, rbx
    r8 = t225;

    // 0x140189363: add r8, r10
    r8 = t226;

    // 0x140189366: sub r8, rdi
    r8 = v6137;

    // 0x140189369: mov r9, qword ptr [rbp - 0x28]
    r9 = v4670;

    // 0x140189371: add r8, rdi
    r8 = v5971;

    // 0x140189374: add rax, r8
    rax = v6127;

    // 0x14018937a: mov r10, qword ptr [rbp - 8]
    r10 = v4788;

    // 0x140189382: add r8, rax
    r8 = v6167;

    // 0x140189396: add rax, qword ptr [rbp - 0xc0]
    rax = t227;

    // 0x14018939d: imul rax, r11
    rax = t228;

    // 0x1401893a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4398;

    // 0x1401893a8: sub rdx, rax
    rdx = t229;

    // 0x1401893b5: add rcx, rdx
    rcx = t230;

    // 0x1401893bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4919;

    // 0x1401893c0: add rax, rsi
    rax = t231;

    // 0x1401893c3: add rax, rcx
    rax = v6248;

    // 0x1401893d0: sub rcx, rax
    rcx = t232;

    // 0x1401893dd: add rdx, rax
    rdx = t233;

    // 0x1401893e4: add rdx, rcx
    rdx = v6276;

    // 0x1401893fb: add rax, qword ptr [rbp - 0x88]
    rax = t234;

    // 0x140189409: mov rsi, r11
    rsi = v5764;

    // 0x14018940c: or rsi, qword ptr [rbp - 0x30]
    rsi = t235;

    // 0x140189410: mov rcx, rsi
    rcx = v6338;

    // 0x14018941d: imul rsi, rax
    rsi = t236;

    // 0x14018942b: add rax, rsi
    rax = t237;

    // 0x14018943c: imul rcx, rdx
    rcx = t238;

    // 0x140189440: sub rsi, rax
    rsi = v6349;

    // 0x140189443: add rdx, rsi
    rdx = t239;

    // 0x14018944a: sub rsi, rdx
    rsi = v6373;

    // 0x140189457: add rdi, rsi
    rdi = t240;

    // 0x14018945e: sub rsi, rdi
    rsi = v6393;

    // 0x14018946b: add rsi, r8
    rsi = t241;

    // 0x140189472: add rcx, qword ptr [rbp - 0xe0]
    rcx = t242;

    // 0x140189479: add rcx, rax
    rcx = v6437;

    // 0x14018947c: add rcx, rdx
    rcx = v6445;

    // 0x14018947f: add rcx, rdi
    rcx = v6453;

    // 0x140189482: add rcx, rsi
    rcx = v6461;

    // 0x14018948f: add rax, rcx
    rax = t243;

    // 0x140189492: add rax, qword ptr [rbp - 0x10]
    rax = t244;

    // 0x140189496: mov r12, r15
    r12 = v4588;

    // 0x1401894a0: pop rbp
    rbp = v2057;

    // 0x142c100db: mov rbp, rsp
    rbp = v6510;

    // 0x142c100e5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142c100ed: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142c100f5: mov r15, qword ptr [r12 + 0x198]
    r15 = v6288;

    // 0x142c1010c: setb dl
    rdx = t245;

    // 0x142c10125: seta al
    rax = t246;

    // 0x142c10136: xor rsi, r15
    rsi = t247;

    // 0x142c10140: add rsi, rcx
    rsi = t248;

    // 0x142c1014d: add rdx, rsi
    rdx = t249;

    // 0x142c10150: imul rdx, rax
    rdx = t250;

    // 0x142c10164: seta r10b
    r10 = t251;

    // 0x142c10172: xor rsi, r15
    rsi = t252;

    // 0x142c10175: add rsi, rcx
    rsi = t253;

    // 0x142c10178: sub rsi, rdx
    rsi = t254;

    // 0x142c10185: add rdi, rsi
    rdi = t255;

    // 0x142c10192: xor rsi, r15
    rsi = t256;

    // 0x142c1019f: xor r8, r15
    r8 = t257;

    // 0x142c101a9: sub r8, r11
    r8 = t258;

    // 0x142c101ac: sub r8, rsi
    r8 = t259;

    // 0x142c101b9: add r9, r8
    r9 = t260;

    // 0x142c101bc: add rsi, r11
    rsi = t261;

    // 0x142c101c9: add r8, rsi
    r8 = t262;

    // 0x142c101cc: mov rsi, qword ptr [r12]
    rsi = v5649;

    // 0x142c101d4: imul r9, r10
    r9 = t263;

    // 0x142c101d8: add r8, r9
    r8 = t264;

    // 0x142c101db: mov rax, qword ptr [r12 + 8]
    rax = v5629;

    // 0x142c101e4: add rdx, rbx
    rdx = t265;

    // 0x142c101e7: imul rdi, r10
    rdi = t266;

    // 0x142c101eb: mov rax, qword ptr [r12 + 0x88]
    rax = v5497;

    // 0x142c101fa: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142c10202: mov rax, qword ptr [r12 + 0xf0]
    rax = v5855;

    // 0x142c1020e: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142c1021d: mov rax, qword ptr [r12 + 0x158]
    rax = v5942;

    // 0x142c1022c: mov r9, qword ptr [r12 + 0x170]
    r9 = v6189;

    // 0x142c10249: xor rdx, r15
    rdx = t267;

    // 0x142c1024c: add rdx, rcx
    rdx = t268;

    // 0x142c10259: add rdi, rdx
    rdi = t269;

    // 0x142c10266: xor rdx, r15
    rdx = t270;

    // 0x142c10269: add rdx, rcx
    rdx = t271;

    // 0x142c10276: add r8, rdx
    r8 = t272;

    // 0x142c10279: imul rdi, r10
    rdi = t273;

    // 0x142c1027d: mov rdx, qword ptr [rdi + rbx]
    rdx = v4952;

    // 0x142c10288: imul r8, r10
    r8 = t274;

    // 0x142c10296: mov rdx, rax
    rdx = v6857;

    // 0x142c10299: imul rdx, rdi
    rdx = t275;

    // 0x142c1029d: add rdx, qword ptr [r8 + rbx]
    rdx = t276;

    // 0x142c102b2: xor rdx, r15
    rdx = t277;

    // 0x142c102b5: add rdx, rcx
    rdx = t278;

    // 0x142c102c2: add r13, rdx
    r13 = t279;

    // 0x142c102cf: xor rdx, r15
    rdx = t280;

    // 0x142c102d2: add rdx, rcx
    rdx = t281;

    // 0x142c102df: mov r9, rsi
    r9 = v6829;

    // 0x142c102e2: xor r9, rdi
    r9 = t282;

    // 0x142c102e5: imul r9, rdi
    r9 = t283;

    // 0x142c102e9: mov rcx, r9
    rcx = v7051;

    // 0x142c102ec: shr rcx, 0x3c
    rcx = t284;

    // 0x142c102f0: mov r8, r9
    r8 = v7051;

    // 0x142c102f3: shr r8, 0x20
    r8 = t285;

    // 0x142c102f7: shr r8, cl
    r8 = t286;

    // 0x142c10304: add rax, rdx
    rax = t287;

    // 0x142c10307: xor r8, r9
    r8 = t288;

    // 0x142c1030a: imul r8, rdi
    r8 = t289;

    // 0x142c10318: mov r9, rsi
    r9 = v6829;

    // 0x142c1031b: xor r9, rdi
    r9 = t290;

    // 0x142c1031e: imul r9, rdi
    r9 = t291;

    // 0x142c10322: mov rcx, r9
    rcx = v7112;

    // 0x142c10325: shr rcx, 0x3c
    rcx = t292;

    // 0x142c10329: mov rdx, r9
    rdx = v7112;

    // 0x142c1032c: shr rdx, 0x20
    rdx = t293;

    // 0x142c10330: shr rdx, cl
    rdx = t294;

    // 0x142c10333: xor rdx, r9
    rdx = t295;

    // 0x142c10336: imul rdx, rdi
    rdx = t296;

    // 0x142c1033a: xor r8, rdx
    r8 = t297;

    // 0x142c10347: mov r14, rsi
    r14 = v6829;

    // 0x142c1034a: xor r14, r11
    r14 = t298;

    // 0x142c1034d: imul r14, r11
    r14 = t299;

    // 0x142c10351: mov rcx, r14
    rcx = v7170;

    // 0x142c10354: shr rcx, 0x3c
    rcx = t300;

    // 0x142c10358: mov r9, r14
    r9 = v7170;

    // 0x142c1035b: shr r9, 0x20
    r9 = t301;

    // 0x142c1035f: shr r9, cl
    r9 = t302;

    // 0x142c1036c: add rdi, r8
    rdi = t303;

    // 0x142c1036f: xor r9, r14
    r9 = t304;

    // 0x142c10372: imul r9, r11
    r9 = t305;

    // 0x142c10376: xor r9, rdx
    r9 = t306;

    // 0x142c10383: mov r11, rsi
    r11 = v6829;

    // 0x142c10386: xor r11, r8
    r11 = t307;

    // 0x142c10389: imul r11, r8
    r11 = t308;

    // 0x142c1038d: mov rcx, r11
    rcx = v7238;

    // 0x142c10390: shr rcx, 0x3c
    rcx = t309;

    // 0x142c10394: mov r14, r11
    r14 = v7238;

    // 0x142c10397: shr r14, 0x20
    r14 = t310;

    // 0x142c1039b: shr r14, cl
    r14 = t311;

    // 0x142c103a8: xor rcx, r9
    rcx = t312;

    // 0x142c103ab: xor r14, r11
    r14 = t313;

    // 0x142c103ae: imul r14, r8
    r14 = t314;

    // 0x142c103b2: xor r14, rdx
    r14 = t315;

    // 0x142c103bf: xor r9, r14
    r9 = t316;

    // 0x142c103c6: imul r13, r10
    r13 = t317;

    // 0x142c103ca: imul rax, r10
    rax = t318;

    // 0x142c103d8: or r9, rcx
    r9 = t319;

    // 0x142c103db: sete r8b
    r8 = t320;

    // 0x142c103e9: xor rsi, r9
    rsi = t321;

    // 0x142c103ec: imul rsi, r9
    rsi = t322;

    // 0x142c103f0: mov rcx, rsi
    rcx = v7358;

    // 0x142c103f3: shr rcx, 0x3c
    rcx = t323;

    // 0x142c103f7: mov r11, rsi
    r11 = v7358;

    // 0x142c103fa: shr r11, 0x20
    r11 = t324;

    // 0x142c103fe: shr r11, cl
    r11 = t325;

    // 0x142c10401: xor r11, rsi
    r11 = t326;

    // 0x142c10404: imul r11, r9
    r11 = t327;

    // 0x142c10408: xor r11, rdx
    r11 = t328;

    // 0x142c1041d: sete cl
    rcx = t329;

    // 0x142c10420: and ecx, r8d
    rcx = t330;

    // 0x142c10423: imul rcx, rdi
    rcx = t331;

    // 0x142c10427: mov r11, rcx
    r11 = v7427;

    // 0x142c1044a: seta dl
    rdx = t332;

    // 0x142c10457: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6831;

    // 0x142c1045b: mov r8, rbx
    r8 = v7468;

    // 0x142c1045e: xor r8, rsi
    r8 = v7466;

    // 0x142c10465: mov rcx, r8
    rcx = v7479;

    // 0x142c1046c: mov rdi, r8
    rdi = v7479;

    // 0x142c10487: mov r9, rbx
    r9 = v7468;

    // 0x142c1048a: xor r9, r8
    r9 = v7519;

    // 0x142c10491: mov rcx, r9
    rcx = v7530;

    // 0x142c10498: mov rsi, r9
    rsi = v7530;

    // 0x142c104b9: mov r14, rax
    r14 = v7579;

    // 0x142c104cd: mov r8, rbx
    r8 = v7468;

    // 0x142c104d0: xor r8, rdi
    r8 = v7599;

    // 0x142c104d7: mov rcx, r8
    rcx = v7610;

    // 0x142c104de: mov r9, r8
    r9 = v7610;

    // 0x142c104ff: mov rdi, rax
    rdi = v7659;

    // 0x142c10509: mov ecx, r15d
    rcx = t333;

    // 0x142c1050c: and ecx, edx
    rcx = t334;

    // 0x142c1050e: movzx eax, cl
    rax = t335;

    // 0x142c1051f: mov r10, r11
    r10 = v7431;

    // 0x142c10529: sub r9, r11
    r9 = t336;

    // 0x142c1052c: add r9, 0x111a45
    r9 = t337;

    // 0x142c10533: imul r9, rax
    r9 = t338;

    // 0x142c10537: mov rcx, r14
    rcx = v7586;

    // 0x142c1054b: mov r11, rbx
    r11 = v7468;

    // 0x142c1054e: xor r11, r8
    r11 = v7751;

    // 0x142c10555: mov rcx, r11
    rcx = v7762;

    // 0x142c1055c: mov r14, r11
    r14 = v7762;

    // 0x142c10593: mov r8, rbx
    r8 = v7468;

    // 0x142c10596: xor r8, rdi
    r8 = v7845;

    // 0x142c1059d: mov rcx, r8
    rcx = v7856;

    // 0x142c105a4: mov r11, r8
    r11 = v7856;

    // 0x142c105c8: add r9, r10
    r9 = t339;

    // 0x142c105cb: mov rcx, r11
    rcx = v7916;

    // 0x142c105ce: sub rcx, r9
    rcx = t340;

    // 0x142c105db: add rdi, rcx
    rdi = t341;

    // 0x142c105e2: add rdi, r9
    rdi = v7934;

    // 0x142c105ef: mov r9, rbx
    r9 = v7468;

    // 0x142c105f2: xor r9, r8
    r9 = v7974;

    // 0x142c105f9: mov rcx, r9
    rcx = v7985;

    // 0x142c10600: mov rsi, r9
    rsi = v7985;

    // 0x142c10614: mov r14, rbx
    r14 = v7468;

    // 0x142c10617: xor r14, r11
    r14 = v8014;

    // 0x142c1061e: mov rcx, r14
    rcx = v8025;

    // 0x142c10625: mov rdx, r14
    rdx = v8025;

    // 0x142c10657: mov r9, rbx
    r9 = v7468;

    // 0x142c1065a: xor r9, rsi
    r9 = v8092;

    // 0x142c10661: mov rcx, r9
    rcx = v8103;

    // 0x142c10668: mov r11, r9
    r11 = v8103;

    // 0x142c10689: mov esi, r15d
    rsi = t342;

    // 0x142c1068c: mov r10, qword ptr [rbp - 0x10]
    r10 = v6585;

    // 0x142c10690: and sil, r10b
    rsi = t343;

    // 0x142c1069d: sub r11, rdi
    r11 = t344;

    // 0x142c106a0: movzx eax, sil
    rax = t345;

    // 0x142c106a8: imul r11, rax
    r11 = t346;

    // 0x142c106af: sete sil
    rsi = t347;

    // 0x142c106bd: mov r9, rbx
    r9 = v7468;

    // 0x142c106c0: xor r9, r8
    r9 = v8209;

    // 0x142c106c7: mov rcx, r9
    rcx = v8220;

    // 0x142c106ce: mov r14, r9
    r14 = v8220;

    // 0x142c106d8: and sil, r10b
    rsi = t347;

    // 0x142c106f7: mov r9, rcx
    r9 = v8291;

    // 0x142c10704: mov r8, rbx
    r8 = v7468;

    // 0x142c10707: xor r8, rax
    r8 = v8295;

    // 0x142c1070e: mov rcx, r8
    rcx = v8306;

    // 0x142c10715: mov r10, r8
    r10 = v8306;

    // 0x142c10726: mov rbx, r9
    rbx = v8337;

    // 0x142c1073b: mov rax, r10
    rax = v8368;

    // 0x142c1073e: sub rax, rdi
    rax = t348;

    // 0x142c10741: sub rax, r11
    rax = t349;

    // 0x142c1074e: add rsi, rax
    rsi = t350;

    // 0x142c10759: mov r12, qword ptr [r13 + rax]
    r12 = v4952;

    // 0x142c10768: mov r8, r12
    r8 = v8427;

    // 0x142c1076b: xor r8, rdx
    r8 = t351;

    // 0x142c1076e: imul r8, rdx
    r8 = t352;

    // 0x142c10772: mov rcx, r8
    rcx = v8440;

    // 0x142c10775: shr rcx, 0x3c
    rcx = t353;

    // 0x142c10779: mov rax, r8
    rax = v8440;

    // 0x142c1077c: shr rax, 0x20
    rax = t354;

    // 0x142c10780: shr rax, cl
    rax = t355;

    // 0x142c10783: xor rax, r8
    rax = t356;

    // 0x142c10790: mov r14, r12
    r14 = v8427;

    // 0x142c10793: xor r14, r9
    r14 = t357;

    // 0x142c10796: imul r14, r9
    r14 = t358;

    // 0x142c1079a: mov rcx, r14
    rcx = v8487;

    // 0x142c1079d: shr rcx, 0x3c
    rcx = t359;

    // 0x142c107a1: mov r8, r14
    r8 = v8487;

    // 0x142c107a4: shr r8, 0x20
    r8 = t360;

    // 0x142c107a8: shr r8, cl
    r8 = t361;

    // 0x142c107ab: imul rax, rdx
    rax = t362;

    // 0x142c107af: xor r8, r14
    r8 = t363;

    // 0x142c107b2: imul r8, r9
    r8 = t364;

    // 0x142c107b6: xor r8, rax
    r8 = t365;

    // 0x142c107c3: mov r9, r12
    r9 = v8427;

    // 0x142c107c6: xor r9, rdx
    r9 = t366;

    // 0x142c107c9: imul r9, rdx
    r9 = t367;

    // 0x142c107cd: mov rcx, r9
    rcx = v8549;

    // 0x142c107d0: shr rcx, 0x3c
    rcx = t368;

    // 0x142c107d4: mov r14, r9
    r14 = v8549;

    // 0x142c107d7: shr r14, 0x20
    r14 = t369;

    // 0x142c107db: shr r14, cl
    r14 = t370;

    // 0x142c107e8: xor rcx, r8
    rcx = t371;

    // 0x142c107eb: xor r14, r9
    r14 = t372;

    // 0x142c107ee: imul r14, rdx
    r14 = t373;

    // 0x142c107f2: xor r14, rax
    r14 = t374;

    // 0x142c107ff: xor r8, r14
    r8 = t375;

    // 0x142c1080a: mov edx, r15d
    rdx = t376;

    // 0x142c1080d: xor dl, 1
    rdx = t377;

    // 0x142c10813: mov r14d, r15d
    r14 = t378;

    // 0x142c10816: mov r9, qword ptr [rbp - 0x20]
    r9 = v6656;

    // 0x142c1081a: and r14b, r9b
    r14 = t379;

    // 0x142c1081d: lea r10, [r11 + rsi]
    r10 = v8196;

    // 0x142c10821: add r10, rdi
    r10 = t380;

    // 0x142c1082e: sub rdx, r10
    rdx = t381;

    // 0x142c10831: movzx ebx, r14b
    rbx = t382;

    // 0x142c10839: imul rdx, rbx
    rdx = t383;

    // 0x142c1083d: or r8, rcx
    r8 = t384;

    // 0x142c10840: sete r13b
    r13 = t385;

    // 0x142c1084e: mov r15, r12
    r15 = v8427;

    // 0x142c10851: xor r15, r8
    r15 = t386;

    // 0x142c10854: imul r15, r8
    r15 = t387;

    // 0x142c10858: mov rcx, r15
    rcx = v8714;

    // 0x142c1085b: shr rcx, 0x3c
    rcx = t388;

    // 0x142c1085f: mov rbx, r15
    rbx = v8714;

    // 0x142c10862: shr rbx, 0x20
    rbx = t389;

    // 0x142c10866: shr rbx, cl
    rbx = t390;

    // 0x142c10869: and r13b, r9b
    r13 = t391;

    // 0x142c1086c: xor rbx, r15
    rbx = t392;

    // 0x142c1086f: imul rbx, r8
    rbx = t393;

    // 0x142c10873: xor rbx, rax
    rbx = t394;

    // 0x142c10886: sete r8b
    r8 = t395;

    // 0x142c1088a: mov r9, r8
    r9 = v8785;

    // 0x142c10897: mov rbx, r12
    rbx = v8427;

    // 0x142c1089a: xor rbx, r8
    rbx = t396;

    // 0x142c1089d: imul rbx, r8
    rbx = t397;

    // 0x142c108a1: mov rcx, rbx
    rcx = v8800;

    // 0x142c108a4: shr rcx, 0x3c
    rcx = t398;

    // 0x142c108a8: mov r14, rbx
    r14 = v8800;

    // 0x142c108ab: shr r14, 0x20
    r14 = t399;

    // 0x142c108af: shr r14, cl
    r14 = t400;

    // 0x142c108b2: movzx ecx, r13b
    rcx = t401;

    // 0x142c108b6: and r9d, ecx
    r9 = t402;

    // 0x142c108b9: xor r14, rbx
    r14 = t403;

    // 0x142c108bc: imul r14, r8
    r14 = t404;

    // 0x142c108c0: xor r14, rax
    r14 = t405;

    // 0x142c108c7: mov rax, r14
    rax = v8852;

    // 0x142c108ca: sub rax, rdi
    rax = t406;

    // 0x142c108cd: sub rax, r11
    rax = t407;

    // 0x142c108d0: sub rax, rsi
    rax = v8880;

    // 0x142c108d3: sub rax, rdx
    rax = t408;

    // 0x142c108e0: add rcx, rax
    rcx = t409;

    // 0x142c108e3: add r10, qword ptr [rbp - 0x50]
    r10 = t410;

    // 0x142c108e7: add r10, rdx
    r10 = t411;

    // 0x142c108ea: imul rcx, r9
    rcx = t412;

    // 0x142c108ee: mov r8, r9
    r8 = v8834;

    // 0x142c108f5: add r10, rcx
    r10 = t413;

    // 0x142c10902: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6816;

    // 0x142c10909: mov rcx, r13
    rcx = v8957;

    // 0x142c1090c: and rcx, rax
    rcx = t414;

    // 0x142c1090f: add rcx, rcx
    rcx = t415;

    // 0x142c10912: add rax, r13
    rax = t416;

    // 0x142c10915: mov rdx, rax
    rdx = v8976;

    // 0x142c10918: sub rax, rcx
    rax = t417;

    // 0x142c10925: mov rcx, r13
    rcx = v8957;

    // 0x142c10928: and rcx, rsi
    rcx = t418;

    // 0x142c1092b: and rdx, rsi
    rdx = t419;

    // 0x142c1092e: and rax, rsi
    rax = t420;

    // 0x142c10931: mov r14, qword ptr [rbp - 0x40]
    r14 = v7887;

    // 0x142c10935: or r14, qword ptr [rbp - 0x48]
    r14 = v7692;

    // 0x142c10939: mov r11, r14
    r11 = v9021;

    // 0x142c1093c: mov r9, qword ptr [rbp - 0x28]
    r9 = v6791;

    // 0x142c10940: imul r11, r9
    r11 = t421;

    // 0x142c1094e: imul rsi, r11
    rsi = t422;

    // 0x142c10952: add rsi, r9
    rsi = t423;

    // 0x142c10955: mov rdi, r13
    rdi = v8957;

    // 0x142c10958: shr rdi, 0x24
    rdi = t424;

    // 0x142c1095c: mov rbx, r13
    rbx = v8957;

    // 0x142c1095f: shr rbx, 0x23
    rbx = t425;

    // 0x142c10963: and ebx, 0xfef88ac
    rbx = t426;

    // 0x142c1096f: seta r15b
    r15 = t427;

    // 0x142c10973: or r15d, ebx
    r15 = t428;

    // 0x142c10979: adc edi, 0
    rdi = t429;

    // 0x142c1097c: sub edi, r15d
    rdi = t430;

    // 0x142c10989: imul rcx, r11
    rcx = t431;

    // 0x142c1098d: add edi, 0x7f7c456
    rdi = t432;

    // 0x142c10993: shl rdi, 0x24
    rdi = t433;

    // 0x142c10997: sub rax, r9
    rax = t434;

    // 0x142c1099a: add rax, rdi
    rax = t435;

    // 0x142c1099d: add rax, rcx
    rax = t436;

    // 0x142c109a0: mov r11, qword ptr [rbp - 0x38]
    r11 = v8183;

    // 0x142c109a4: imul rax, r11
    rax = t437;

    // 0x142c109a8: add rsi, rax
    rsi = t438;

    // 0x142c109ab: sub rcx, rax
    rcx = t439;

    // 0x142c109b8: imul rdx, r9
    rdx = t440;

    // 0x142c109bc: add rdx, rcx
    rdx = t441;

    // 0x142c109bf: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8337;

    // 0x142c109c7: add rsi, rcx
    rsi = v9179;

    // 0x142c109ca: sub rdx, rcx
    rdx = v9201;

    // 0x142c109cd: mov rax, qword ptr [rbp - 0x10]
    rax = v8677;

    // 0x142c109d1: or rax, r8
    rax = t442;

    // 0x142c109d4: imul rdx, rax
    rdx = t443;

    // 0x142c109d8: add rdx, rsi
    rdx = t444;

    // 0x142c109db: mov rcx, r12
    rcx = v8427;

    // 0x142c109de: sub rcx, r13
    rcx = t445;

    // 0x142c109e1: imul rcx, rax
    rcx = t446;

    // 0x142c109e5: mov rdi, rax
    rdi = v9233;

    // 0x142c109ec: add rcx, r13
    rcx = t447;

    // 0x142c109f3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6857;

    // 0x142c109fa: imul ecx, r12d, 0x9b52d2f7
    rcx = t448;

    // 0x142c10a01: mov rax, qword ptr [rbp - 0x18]
    rax = v6831;

    // 0x142c10a05: sub rcx, rax
    rcx = v9301;

    // 0x142c10a08: imul rcx, rdi
    rcx = t449;

    // 0x142c10a0c: add rcx, rax
    rcx = v9315;

    // 0x142c10a0f: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6952;

    // 0x142c10a16: mov rax, qword ptr [rbp - 0xc8]
    rax = v6844;

    // 0x142c10a1d: sub r13, rax
    r13 = t450;

    // 0x142c10a20: imul r13, rdi
    r13 = t451;

    // 0x142c10a24: add r13, rax
    r13 = t452;

    // 0x142c10a27: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7825;

    // 0x142c10a40: imul r9, r12
    r9 = t453;

    // 0x142c10a44: or rbx, r11
    rbx = v9173;

    // 0x142c10a47: movzx r15d, byte ptr [rbp - 1]
    r15 = t454;

    // 0x142c10a4c: mov r11d, r15d
    r11 = t454;

    // 0x142c10a4f: and r11d, 1
    r11 = t455;

    // 0x142c10a53: mov r8b, byte ptr [rbp - 2]
    r8 = t456;

    // 0x142c10a57: or r15b, r8b
    r15 = t457;

    // 0x142c10a65: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7318;

    // 0x142c10a6c: mov rsi, qword ptr [rdi + rsi]
    rsi = v4952;

    // 0x142c10a7a: lea rax, [rdi + r10 - 0x111a45]
    rax = t458;

    // 0x142c10a86: mov r10, qword ptr [rbp - 0x70]
    r10 = v6495;

    // 0x142c10a91: mov rax, qword ptr [rbp - 0x28]
    rax = v9279;

    // 0x142c10aaa: mov r13, r10
    r13 = v9426;

    // 0x142c10aad: setne al
    rax = t459;

    // 0x142c10ab0: or al, r8b
    rax = t460;

    // 0x142c10ab3: and al, r15b
    rax = t461;

    // 0x142c10ab6: movzx eax, al
    rax = t462;

    // 0x142c10ab9: or rax, rbx
    rax = t463;

    // 0x142c10abc: imul rax, r12
    rax = t464;

    // 0x142c10acd: imul rdx, rax
    rdx = t465;

    // 0x142c10ad1: add rdx, r9
    rdx = t466;

    // 0x142c10ade: imul rax, rcx
    rax = t467;

    // 0x142c10ae2: add rax, qword ptr [rbp - 0xd0]
    rax = t468;

    // 0x142c10ae9: mov r10, qword ptr [rbp - 0x10]
    r10 = v9233;

    // 0x142c10aed: imul rax, r10
    rax = t469;

    // 0x142c10af1: add rax, rdx
    rax = t470;

    // 0x142c10b05: mov r9, qword ptr [rbp - 0x68]
    r9 = v6536;

    // 0x142c10b09: xor rax, r9
    rax = t471;

    // 0x142c10b0c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6870;

    // 0x142c10b13: sub rdx, rax
    rdx = t472;

    // 0x142c10b20: add rcx, rdx
    rcx = t473;

    // 0x142c10b23: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6555;

    // 0x142c10b2a: or rdx, r11
    rdx = t474;

    // 0x142c10b2d: mov r8, qword ptr [rbp - 0x30]
    r8 = v8337;

    // 0x142c10b31: or rdx, r8
    rdx = v9611;

    // 0x142c10b34: or rdx, r10
    rdx = t475;

    // 0x142c10b37: imul rdx, rcx
    rdx = t476;

    // 0x142c10b45: add rcx, rax
    rcx = t477;

    // 0x142c10b48: add rcx, rdx
    rcx = t478;

    // 0x142c10b5c: xor rdx, r9
    rdx = t479;

    // 0x142c10b5f: mov r15, qword ptr [rbp - 0x50]
    r15 = v6766;

    // 0x142c10b63: mov r11, r15
    r11 = v9676;

    // 0x142c10b66: sub r11, rdx
    r11 = t480;

    // 0x142c10b73: add rax, r11
    rax = t481;

    // 0x142c10b76: imul rax, qword ptr [rbp - 0x48]
    rax = t482;

    // 0x142c10b7b: sub r11, rax
    r11 = t483;

    // 0x142c10b88: add rcx, r11
    rcx = t484;

    // 0x142c10b8b: add rcx, qword ptr [rbp - 0x98]
    rcx = t485;

    // 0x142c10b97: add r11, qword ptr [rbp - 0x78]
    r11 = t486;

    // 0x142c10b9b: sub r11, rcx
    r11 = v9732;

    // 0x142c10ba8: add rbx, r11
    rbx = t487;

    // 0x142c10baf: sub rsi, rdx
    rsi = t488;

    // 0x142c10bb2: sub rsi, rax
    rsi = t489;

    // 0x142c10bb5: sub rsi, rcx
    rsi = v9770;

    // 0x142c10bb8: sub rsi, rbx
    rsi = v9778;

    // 0x142c10bc5: add r11, rsi
    r11 = t490;

    // 0x142c10bc8: add rax, rdx
    rax = t491;

    // 0x142c10bcb: add rax, rcx
    rax = v9804;

    // 0x142c10bce: add rax, rbx
    rax = v9812;

    // 0x142c10bdb: add rcx, rax
    rcx = t492;

    // 0x142c10bde: mov rbx, r10
    rbx = v9553;

    // 0x142c10be1: imul r11, r10
    r11 = t493;

    // 0x142c10be5: add rcx, r11
    rcx = t494;

    // 0x142c10bf9: xor rax, r9
    rax = t495;

    // 0x142c10bfc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6534;

    // 0x142c10c03: mov rcx, r15
    rcx = v9676;

    // 0x142c10c06: add rcx, rsi
    rcx = t496;

    // 0x142c10c09: sub rax, rcx
    rax = t497;

    // 0x142c10c0c: mov rdx, rcx
    rdx = v9876;

    // 0x142c10c0f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7431;

    // 0x142c10c16: sub rax, r10
    rax = t498;

    // 0x142c10c23: add rcx, rax
    rcx = t499;

    // 0x142c10c26: imul rcx, rbx
    rcx = t500;

    // 0x142c10c2a: add r10, rdx
    r10 = t501;

    // 0x142c10c2d: add r10, rcx
    r10 = t502;

    // 0x142c10c3a: lea rcx, [rax + r10]
    rcx = t503;

    // 0x142c10c3e: add rcx, 0x59928
    rcx = t504;

    // 0x142c10c56: add rcx, qword ptr [rbp - 0x60]
    rcx = t505;

    // 0x142c10c5a: imul rcx, qword ptr [rbp - 0x20]
    rcx = t506;

    // 0x142c10c5f: add rdx, rax
    rdx = t507;

    // 0x142c10c62: add rdx, rcx
    rdx = t508;

    // 0x142c10c6c: mov rax, r14
    rax = v9021;

    // 0x142c10c79: imul r14, rcx
    r14 = t509;

    // 0x142c10c87: add rcx, r14
    rcx = t510;

    // 0x142c10c8a: imul rcx, qword ptr [rbp - 0x38]
    rcx = t511;

    // 0x142c10c8f: imul rax, rdi
    rax = t512;

    // 0x142c10c93: sub r14, rcx
    r14 = t513;

    // 0x142c10c96: add rdi, r14
    rdi = t514;

    // 0x142c10c9d: sub r14, rdi
    r14 = v10024;

    // 0x142c10caa: add rdx, r14
    rdx = t515;

    // 0x142c10cad: imul rdx, rbx
    rdx = t516;

    // 0x142c10cb1: add rax, rsi
    rax = t517;

    // 0x142c10cb4: add rax, rcx
    rax = t518;

    // 0x142c10cb7: add rax, rdi
    rax = v10074;

    // 0x142c10cba: add rax, rdx
    rax = t519;

    // 0x142c10cc7: add rcx, rax
    rcx = t520;

    // 0x142c10cca: add rcx, qword ptr [rbp - 0x18]
    rcx = t521;

    // 0x142c10cce: mov r12, r13
    r12 = v9485;

    // 0x142c10cd8: pop rbp
    rbp = v6505;

    // 0x140488412: mov rsp, r12
    rsp = v10116;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9244;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5722;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5791;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9450;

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
    rax = v9319;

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
    rbx = v9343;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9559;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9648;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10200;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10144;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10144;

    // 0x1401b0898: imul rdx, rax
    rdx = t522;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10274;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t523;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10274;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t524;

    // 0x1401b08aa: shr rbx, cl
    rbx = t525;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t526;

    // 0x1401b08b0: imul rbx, rax
    rbx = t527;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t528;

    // 0x1401b08c1: imul rax, rbx
    rax = t529;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t530;

    // 0x1401b08d2: xor rcx, rax
    rcx = t531;

    // 0x1401b08df: imul rax, rbx
    rax = t532;

    // 0x1401b08ed: xor r8, rax
    r8 = t533;

    // 0x1401b08fa: imul rax, rbx
    rax = t534;

    // 0x1401b0905: sub r9, rax
    r9 = t535;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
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
    *(uint8_t*)0x7fff001fee77 = t543;
    *(uint8_t*)0x7fff001fee76 = t544;
    *(uint8_t*)0x7fff001fee75 = t545;
    *(uint8_t*)0x7fff001fee74 = t546;
    *(uint8_t*)0x7fff001fee73 = t547;
    *(uint8_t*)0x7fff001fee72 = t548;
    *(uint8_t*)0x7fff001fee71 = t549;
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
    *(uint8_t*)0x7fff001fee97 = t550;
    *(uint8_t*)0x7fff001fee96 = t551;
    *(uint8_t*)0x7fff001fee95 = t552;
    *(uint8_t*)0x7fff001fee94 = t553;
    *(uint8_t*)0x7fff001fee93 = t554;
    *(uint8_t*)0x7fff001fee92 = t555;
    *(uint8_t*)0x7fff001fee91 = t556;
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
    *(uint8_t*)0x7fff001feecf = t557;
    *(uint8_t*)0x7fff001feece = t558;
    *(uint8_t*)0x7fff001feecd = t559;
    *(uint8_t*)0x7fff001feecc = t560;
    *(uint8_t*)0x7fff001feecb = t561;
    *(uint8_t*)0x7fff001feeca = t562;
    *(uint8_t*)0x7fff001feec9 = t563;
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
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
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
    *(uint8_t*)0x7fff001fef2f = t571;
    *(uint8_t*)0x7fff001fef2e = t572;
    *(uint8_t*)0x7fff001fef2d = t573;
    *(uint8_t*)0x7fff001fef2c = t574;
    *(uint8_t*)0x7fff001fef2b = t575;
    *(uint8_t*)0x7fff001fef2a = t576;
    *(uint8_t*)0x7fff001fef29 = t577;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t578;
    *(uint8_t*)0x7fff001fef3e = t579;
    *(uint8_t*)0x7fff001fef3d = t580;
    *(uint8_t*)0x7fff001fef3c = t581;
    *(uint8_t*)0x7fff001fef3b = t582;
    *(uint8_t*)0x7fff001fef3a = t583;
    *(uint8_t*)0x7fff001fef39 = t584;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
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
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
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
    *(uint8_t*)0x7fff001fef97 = t599;
    *(uint8_t*)0x7fff001fef96 = t600;
    *(uint8_t*)0x7fff001fef95 = t601;
    *(uint8_t*)0x7fff001fef94 = t602;
    *(uint8_t*)0x7fff001fef93 = t603;
    *(uint8_t*)0x7fff001fef92 = t604;
    *(uint8_t*)0x7fff001fef91 = t605;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t606;
    *(uint8_t*)0x7fff001fef9e = t607;
    *(uint8_t*)0x7fff001fef9d = t608;
    *(uint8_t*)0x7fff001fef9c = t609;
    *(uint8_t*)0x7fff001fef9b = t610;
    *(uint8_t*)0x7fff001fef9a = t611;
    *(uint8_t*)0x7fff001fef99 = t612;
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
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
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

    // 0x1403fc4a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ddeae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ddebc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401dded1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1401888d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t592;
    *(uint8_t*)0x7fff001fee36 = t593;
    *(uint8_t*)0x7fff001fee35 = t594;
    *(uint8_t*)0x7fff001fee34 = t595;
    *(uint8_t*)0x7fff001fee33 = t596;
    *(uint8_t*)0x7fff001fee32 = t597;
    *(uint8_t*)0x7fff001fee31 = t598;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401888e6: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x140188901: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc76bbd2703cadf37;

    // 0x140188907: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x140188918: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc76bbd2703cadf38;

    // 0x140188927: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2869;

    // 0x14018895f: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v2925;

    // 0x140188972: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x54bef3358b90c829;

    // 0x140188979: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v2961;

    // 0x14018898c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x54bef3358b90c82a;

    // 0x1401889fc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2991;

    // 0x140188a03: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3103;

    // 0x140188ac1: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t620;
    *(uint8_t*)0x7fff001fed6e = t621;
    *(uint8_t*)0x7fff001fed6d = t622;
    *(uint8_t*)0x7fff001fed6c = t623;
    *(uint8_t*)0x7fff001fed6b = t624;
    *(uint8_t*)0x7fff001fed6a = t625;
    *(uint8_t*)0x7fff001fed69 = t626;
    *(uint64_t*)0x7fff001fed68 = v3237;

    // 0x140188afb: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3390;

    // 0x140188b46: cmp r10, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x140188b4c: and eax, esi
    *(bytes<0>*)<sym> = t628;

    // 0x140188b5e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2108b0d77377f28e;

    // 0x140188c29: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t629;
    *(uint8_t*)0x7fff001fee1e = t630;
    *(uint8_t*)0x7fff001fee1d = t631;
    *(uint8_t*)0x7fff001fee1c = t632;
    *(uint8_t*)0x7fff001fee1b = t633;
    *(uint8_t*)0x7fff001fee1a = t634;
    *(uint8_t*)0x7fff001fee19 = t635;
    *(uint64_t*)0x7fff001fee18 = v3646;

    // 0x140188c62: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x140188c69: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3822;

    // 0x140188c90: and ecx, edx
    *(bytes<0>*)<sym> = t636;

    // 0x140188c95: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v3874;

    // 0x140188cc8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t644;
    *(uint8_t*)0x7fff001fed76 = t645;
    *(uint8_t*)0x7fff001fed75 = t646;
    *(uint8_t*)0x7fff001fed74 = t647;
    *(uint8_t*)0x7fff001fed73 = t648;
    *(uint8_t*)0x7fff001fed72 = t649;
    *(uint8_t*)0x7fff001fed71 = t650;
    *(uint64_t*)0x7fff001fed70 = v3945;

    // 0x140188db2: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4211;

    // 0x140188dd3: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3997;

    // 0x140188e06: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1644ec5d82e974f4;

    // 0x140188e19: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4329;

    // 0x140188e4c: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4398;

    // 0x140188f42: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4670;

    // 0x140188f5e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t651;
    *(uint8_t*)0x7fff001fedc6 = t652;
    *(uint8_t*)0x7fff001fedc5 = t653;
    *(uint8_t*)0x7fff001fedc4 = t654;
    *(uint8_t*)0x7fff001fedc3 = t655;
    *(uint8_t*)0x7fff001fedc2 = t656;
    *(uint8_t*)0x7fff001fedc1 = t657;
    *(uint64_t*)0x7fff001fedc0 = v4434;

    // 0x140188f91: cmp r13, rax
    *(bytes<0>*)<sym> = t658;

    // 0x140188fa5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4788;

    // 0x140188fd5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t659;
    *(uint8_t*)0x7fff001fedae = t660;
    *(uint8_t*)0x7fff001fedad = t661;
    *(uint8_t*)0x7fff001fedac = t662;
    *(uint8_t*)0x7fff001fedab = t663;
    *(uint8_t*)0x7fff001fedaa = t664;
    *(uint8_t*)0x7fff001feda9 = t665;
    *(uint64_t*)0x7fff001feda8 = v4857;

    // 0x140188ffb: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4919;

    // 0x14018900c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t666;
    *(uint8_t*)0x7fff001fedde = t667;
    *(uint8_t*)0x7fff001feddd = t668;
    *(uint8_t*)0x7fff001feddc = t669;
    *(uint8_t*)0x7fff001feddb = t670;
    *(uint8_t*)0x7fff001fedda = t671;
    *(uint8_t*)0x7fff001fedd9 = t672;
    *(uint64_t*)0x7fff001fedd8 = v4952;

    // 0x14018901a: mov ecx, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x14018901d: and ecx, r8d
    *(bytes<0>*)<sym> = t674;

    // 0x140189020: mov eax, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x140189023: and eax, 0x3b567
    *(bytes<0>*)<sym> = t675;

    // 0x140189028: add eax, eax
    *(bytes<0>*)<sym> = t676;

    // 0x14018902a: lea edx, [r9 + 0x43b567]
    *(bytes<0>*)<sym> = t677;

    // 0x140189031: and edx, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x140189034: neg eax
    *(bytes<0>*)<sym> = t679;

    // 0x140189036: lea esi, [r9 + rax]
    *(bytes<0>*)<sym> = t680;

    // 0x14018903a: add esi, 0x43b567
    *(bytes<0>*)<sym> = t681;

    // 0x140189040: and esi, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x14018904a: mov edi, eax
    *(bytes<0>*)<sym> = t683;

    // 0x14018904c: and edi, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x140189059: and r10d, 0x17cdff
    *(bytes<0>*)<sym> = t685;

    // 0x140189063: cmp esi, edx
    *(bytes<0>*)<sym> = t686;

    // 0x140189069: cmp edx, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x14018906b: adc eax, 0x4be6ff
    *(bytes<0>*)<sym> = t688;

    // 0x140189074: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v5119;

    // 0x14018907c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t696;
    *(uint8_t*)0x7fff001fedfe = t697;
    *(uint8_t*)0x7fff001fedfd = t698;
    *(uint8_t*)0x7fff001fedfc = t699;
    *(uint8_t*)0x7fff001fedfb = t700;
    *(uint8_t*)0x7fff001fedfa = t701;
    *(uint8_t*)0x7fff001fedf9 = t702;
    *(uint64_t*)0x7fff001fedf8 = v5132;

    // 0x140189087: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t703;
    *(uint8_t*)0x7fff001fedd6 = t704;
    *(uint8_t*)0x7fff001fedd5 = t705;
    *(uint8_t*)0x7fff001fedd4 = t706;
    *(uint8_t*)0x7fff001fedd3 = t707;
    *(uint8_t*)0x7fff001fedd2 = t708;
    *(uint8_t*)0x7fff001fedd1 = t709;
    *(uint64_t*)0x7fff001fedd0 = v5145;

    // 0x140189092: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t710;
    *(uint8_t*)0x7fff001fede6 = t711;
    *(uint8_t*)0x7fff001fede5 = t712;
    *(uint8_t*)0x7fff001fede4 = t713;
    *(uint8_t*)0x7fff001fede3 = t714;
    *(uint8_t*)0x7fff001fede2 = t715;
    *(uint8_t*)0x7fff001fede1 = t716;
    *(uint64_t*)0x7fff001fede0 = v5158;

    // 0x14018909d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5171;

    // 0x1401890b6: mov qword ptr [r9 + rcx], rdx
    *(uint64_t*)0x7fff001fed48 = v5186;

    // 0x1401890bc: sub ecx, r10d
    *(bytes<0>*)<sym> = t717;

    // 0x1401890bf: sub ecx, r13d
    *(bytes<0>*)<sym> = t718;

    // 0x1401890cc: and r11d, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x1401890cf: and eax, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x1401890e0: and ecx, 0x3f585
    *(bytes<0>*)<sym> = t721;

    // 0x1401890e8: cmp r11d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1401890f1: add r10d, r13d
    *(bytes<0>*)<sym> = t723;

    // 0x1401890f8: and r11d, r13d
    *(bytes<0>*)<sym> = t724;

    // 0x1401890fb: or r11d, edx
    *(bytes<0>*)<sym> = t725;

    // 0x1401890fe: add r11d, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x140189101: cmp eax, edi
    *(bytes<0>*)<sym> = t727;

    // 0x140189103: adc r8d, 0
    *(bytes<0>*)<sym> = t728;

    // 0x140189107: sub r8d, r11d
    *(bytes<0>*)<sym> = t729;

    // 0x140189117: add r8d, 0x1fac2
    *(bytes<0>*)<sym> = t730;

    // 0x14018917a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5465;

    // 0x1401891ff: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t731;
    *(uint8_t*)0x7fff001fee26 = t732;
    *(uint8_t*)0x7fff001fee25 = t733;
    *(uint8_t*)0x7fff001fee24 = t734;
    *(uint8_t*)0x7fff001fee23 = t735;
    *(uint8_t*)0x7fff001fee22 = t736;
    *(uint8_t*)0x7fff001fee21 = t737;
    *(uint64_t*)0x7fff001fee20 = v5649;

    // 0x140189203: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t731;
    *(uint8_t*)0x7fff001fee46 = t732;
    *(uint8_t*)0x7fff001fee45 = t733;
    *(uint8_t*)0x7fff001fee44 = t734;
    *(uint8_t*)0x7fff001fee43 = t735;
    *(uint8_t*)0x7fff001fee42 = t736;
    *(uint8_t*)0x7fff001fee41 = t737;
    *(uint64_t*)0x7fff001fee40 = v5649;

    // 0x140189206: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t738;
    *(uint8_t*)0x7fff001fee4e = t739;
    *(uint8_t*)0x7fff001fee4d = t740;
    *(uint8_t*)0x7fff001fee4c = t741;
    *(uint8_t*)0x7fff001fee4b = t742;
    *(uint8_t*)0x7fff001fee4a = t743;
    *(uint8_t*)0x7fff001fee49 = t744;
    *(uint64_t*)0x7fff001fee48 = v5629;

    // 0x140189229: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t745;
    *(uint8_t*)0x7fff001fee76 = t746;
    *(uint8_t*)0x7fff001fee75 = t747;
    *(uint8_t*)0x7fff001fee74 = t748;
    *(uint8_t*)0x7fff001fee73 = t749;
    *(uint8_t*)0x7fff001fee72 = t750;
    *(uint8_t*)0x7fff001fee71 = t751;
    *(uint64_t*)0x7fff001fee70 = v5722;

    // 0x140189255: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t752;
    *(uint8_t*)0x7fff001fee96 = t753;
    *(uint8_t*)0x7fff001fee95 = t754;
    *(uint8_t*)0x7fff001fee94 = t755;
    *(uint8_t*)0x7fff001fee93 = t756;
    *(uint8_t*)0x7fff001fee92 = t757;
    *(uint8_t*)0x7fff001fee91 = t758;
    *(uint64_t*)0x7fff001fee90 = v5791;

    // 0x140189259: mov qword ptr [r15 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t759;
    *(uint8_t*)0x7fff001feece = t760;
    *(uint8_t*)0x7fff001feecd = t761;
    *(uint8_t*)0x7fff001feecc = t762;
    *(uint8_t*)0x7fff001feecb = t763;
    *(uint8_t*)0x7fff001feeca = t764;
    *(uint8_t*)0x7fff001feec9 = t765;
    *(uint64_t*)0x7fff001feec8 = v5497;

    // 0x14018928c: mov qword ptr [r15 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v5855;

    // 0x1401892fb: mov eax, esi
    *(bytes<0>*)<sym> = t766;

    // 0x1401892fd: and eax, 0xdee91e3
    *(bytes<0>*)<sym> = t767;

    // 0x140189302: add eax, eax
    *(bytes<0>*)<sym> = t768;

    // 0x140189335: and esi, 0xc0f4813
    *(bytes<0>*)<sym> = t769;

    // 0x14018933b: cmp rdx, r9
    *(bytes<0>*)<sym> = t770;

    // 0x14018933e: adc r10d, 0
    *(bytes<0>*)<sym> = t771;

    // 0x140189345: cmp rdx, r8
    *(bytes<0>*)<sym> = t772;

    // 0x140189348: sbb r10d, esi
    *(bytes<0>*)<sym> = t773;

    // 0x14018934b: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t774;
    *(uint8_t*)0x7fff001fef9e = t775;
    *(uint8_t*)0x7fff001fef9d = t776;
    *(uint8_t*)0x7fff001fef9c = t777;
    *(uint8_t*)0x7fff001fef9b = t778;
    *(uint8_t*)0x7fff001fef9a = t779;
    *(uint8_t*)0x7fff001fef99 = t780;
    *(uint64_t*)0x7fff001fef98 = v5942;

    // 0x140189352: add r10d, 0x607a409
    *(bytes<0>*)<sym> = t781;

    // 0x140189385: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t782;
    *(uint8_t*)0x7fff001fefb6 = t783;
    *(uint8_t*)0x7fff001fefb5 = t784;
    *(uint8_t*)0x7fff001fefb4 = t785;
    *(uint8_t*)0x7fff001fefb3 = t786;
    *(uint8_t*)0x7fff001fefb2 = t787;
    *(uint8_t*)0x7fff001fefb1 = t788;
    *(uint64_t*)0x7fff001fefb0 = v6189;

    // 0x1401893e7: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t789;
    *(uint8_t*)0x7fff001fefde = t790;
    *(uint8_t*)0x7fff001fefdd = t791;
    *(uint8_t*)0x7fff001fefdc = t792;
    *(uint8_t*)0x7fff001fefdb = t793;
    *(uint8_t*)0x7fff001fefda = t794;
    *(uint8_t*)0x7fff001fefd9 = t795;
    *(uint64_t*)0x7fff001fefd8 = v6288;

    // 0x140189402: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t796;
    *(uint8_t*)0x7fff001fefe6 = t797;
    *(uint8_t*)0x7fff001fefe5 = t798;
    *(uint8_t*)0x7fff001fefe4 = t799;
    *(uint8_t*)0x7fff001fefe3 = t800;
    *(uint8_t*)0x7fff001fefe2 = t801;
    *(uint8_t*)0x7fff001fefe1 = t802;
    *(uint64_t*)0x7fff001fefe0 = v6317;

    // 0x142c100da: push rbp
    *(uint8_t*)0x7fff001fee37 = t803;
    *(uint8_t*)0x7fff001fee36 = t804;
    *(uint8_t*)0x7fff001fee35 = t805;
    *(uint8_t*)0x7fff001fee34 = t806;
    *(uint8_t*)0x7fff001fee33 = t807;
    *(uint8_t*)0x7fff001fee32 = t808;
    *(uint8_t*)0x7fff001fee31 = t809;
    *(uint64_t*)0x7fff001fee30 = v6505;

    // 0x142c10109: cmp r15, rax
    *(bytes<0>*)<sym> = t810;

    // 0x142c1010f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6555;

    // 0x142c10122: cmp r15, rdx
    *(bytes<0>*)<sym> = t811;

    // 0x142c10128: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6585;

    // 0x142c10161: cmp r15, rsi
    *(bytes<0>*)<sym> = t812;

    // 0x142c101a2: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v6534;

    // 0x142c101d0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t813;
    *(uint8_t*)0x7fff001fede6 = t814;
    *(uint8_t*)0x7fff001fede5 = t815;
    *(uint8_t*)0x7fff001fede4 = t816;
    *(uint8_t*)0x7fff001fede3 = t817;
    *(uint8_t*)0x7fff001fede2 = t818;
    *(uint8_t*)0x7fff001fede1 = t819;
    *(uint64_t*)0x7fff001fede0 = v6766;

    // 0x142c101e0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t820;
    *(uint8_t*)0x7fff001fee0e = t821;
    *(uint8_t*)0x7fff001fee0d = t822;
    *(uint8_t*)0x7fff001fee0c = t823;
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint64_t*)0x7fff001fee08 = v6791;

    // 0x142c101f3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t827;
    *(uint8_t*)0x7fff001fed86 = t828;
    *(uint8_t*)0x7fff001fed85 = t829;
    *(uint8_t*)0x7fff001fed84 = t830;
    *(uint8_t*)0x7fff001fed83 = t831;
    *(uint8_t*)0x7fff001fed82 = t832;
    *(uint8_t*)0x7fff001fed81 = t833;
    *(uint64_t*)0x7fff001fed80 = v6816;

    // 0x142c1020a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6831;

    // 0x142c10216: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t834;
    *(uint8_t*)0x7fff001fed6e = t835;
    *(uint8_t*)0x7fff001fed6d = t836;
    *(uint8_t*)0x7fff001fed6c = t837;
    *(uint8_t*)0x7fff001fed6b = t838;
    *(uint8_t*)0x7fff001fed6a = t839;
    *(uint8_t*)0x7fff001fed69 = t840;
    *(uint64_t*)0x7fff001fed68 = v6844;

    // 0x142c10225: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t841;
    *(uint8_t*)0x7fff001fed7e = t842;
    *(uint8_t*)0x7fff001fed7d = t843;
    *(uint8_t*)0x7fff001fed7c = t844;
    *(uint8_t*)0x7fff001fed7b = t845;
    *(uint8_t*)0x7fff001fed7a = t846;
    *(uint8_t*)0x7fff001fed79 = t847;
    *(uint64_t*)0x7fff001fed78 = v6857;

    // 0x142c10234: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t848;
    *(uint8_t*)0x7fff001fed5e = t849;
    *(uint8_t*)0x7fff001fed5d = t850;
    *(uint8_t*)0x7fff001fed5c = t851;
    *(uint8_t*)0x7fff001fed5b = t852;
    *(uint8_t*)0x7fff001fed5a = t853;
    *(uint8_t*)0x7fff001fed59 = t854;
    *(uint64_t*)0x7fff001fed58 = v6870;

    // 0x142c1023b: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff00f = t855;
    *(uint8_t*)0x7fff001ff00e = t856;
    *(uint8_t*)0x7fff001ff00d = t857;
    *(uint8_t*)0x7fff001ff00c = t858;
    *(uint8_t*)0x7fff001ff00b = t859;
    *(uint8_t*)0x7fff001ff00a = t860;
    *(uint8_t*)0x7fff001ff009 = t861;
    *(uint64_t*)0x7fff001ff008 = v6783;

    // 0x142c10281: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t862;
    *(uint8_t*)0x7fff001fed76 = t863;
    *(uint8_t*)0x7fff001fed75 = t864;
    *(uint8_t*)0x7fff001fed74 = t865;
    *(uint8_t*)0x7fff001fed73 = t866;
    *(uint8_t*)0x7fff001fed72 = t867;
    *(uint8_t*)0x7fff001fed71 = t868;
    *(uint64_t*)0x7fff001fed70 = v6952;

    // 0x142c102a1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t869;
    *(uint8_t*)0x7fff001fed66 = t870;
    *(uint8_t*)0x7fff001fed65 = t871;
    *(uint8_t*)0x7fff001fed64 = t872;
    *(uint8_t*)0x7fff001fed63 = t873;
    *(uint8_t*)0x7fff001fed62 = t874;
    *(uint8_t*)0x7fff001fed61 = t875;
    *(uint64_t*)0x7fff001fed60 = v6977;

    // 0x142c103c2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6656;

    // 0x142c103ce: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t876;
    *(uint8_t*)0x7fff001fed8e = t877;
    *(uint8_t*)0x7fff001fed8d = t878;
    *(uint8_t*)0x7fff001fed8c = t879;
    *(uint8_t*)0x7fff001fed8b = t880;
    *(uint8_t*)0x7fff001fed8a = t881;
    *(uint8_t*)0x7fff001fed89 = t882;
    *(uint64_t*)0x7fff001fed88 = v7318;

    // 0x142c10415: cmp r11, rcx
    *(bytes<0>*)<sym> = t883;

    // 0x142c10420: and ecx, r8d
    *(bytes<0>*)<sym> = t884;

    // 0x142c10434: cmp r15, rcx
    *(bytes<0>*)<sym> = t885;

    // 0x142c10437: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t886;
    *(uint8_t*)0x7fff001fee2e = t886;

    // 0x142c10447: cmp r15, rcx
    *(bytes<0>*)<sym> = t887;

    // 0x142c104bc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc5;
    *(uint8_t*)0x7fff001fedae = 0x29;
    *(uint8_t*)0x7fff001fedad = 0x7;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0xe;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0x4d;
    *(uint64_t*)0x7fff001feda8 = v7579;

    // 0x142c10502: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xa0;
    *(uint8_t*)0x7fff001feda6 = 0x1a;
    *(uint8_t*)0x7fff001feda5 = 0x28;
    *(uint8_t*)0x7fff001feda4 = 0x4a;
    *(uint8_t*)0x7fff001feda3 = 0x97;
    *(uint8_t*)0x7fff001feda2 = 0x1a;
    *(uint8_t*)0x7fff001feda1 = 0x15;
    *(uint64_t*)0x7fff001feda0 = v7659;

    // 0x142c10509: mov ecx, r15d
    *(bytes<0>*)<sym> = t888;

    // 0x142c1050c: and ecx, edx
    *(bytes<0>*)<sym> = t889;

    // 0x142c1050e: movzx eax, cl
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x142c10511: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t892;
    *(uint8_t*)0x7fff001fedee = t893;
    *(uint8_t*)0x7fff001feded = t894;
    *(uint8_t*)0x7fff001fedec = t895;
    *(uint8_t*)0x7fff001fedeb = t896;
    *(uint8_t*)0x7fff001fedea = t897;
    *(uint8_t*)0x7fff001fede9 = t898;
    *(uint64_t*)0x7fff001fede8 = v7692;

    // 0x142c10522: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t899;
    *(uint8_t*)0x7fff001fed96 = t900;
    *(uint8_t*)0x7fff001fed95 = t901;
    *(uint8_t*)0x7fff001fed94 = t902;
    *(uint8_t*)0x7fff001fed93 = t903;
    *(uint8_t*)0x7fff001fed92 = t904;
    *(uint8_t*)0x7fff001fed91 = t905;
    *(uint64_t*)0x7fff001fed90 = v7431;

    // 0x142c10582: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xbf;
    *(uint8_t*)0x7fff001fedb6 = 0x84;
    *(uint8_t*)0x7fff001fedb5 = 0xf9;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x7c;
    *(uint8_t*)0x7fff001fedb2 = 0xdd;
    *(uint8_t*)0x7fff001fedb1 = 0xdd;
    *(uint64_t*)0x7fff001fedb0 = v7825;

    // 0x142c105b3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7887;

    // 0x142c105c1: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x6a;
    *(uint8_t*)0x7fff001fed9e = 0x57;
    *(uint8_t*)0x7fff001fed9d = 0x18;
    *(uint8_t*)0x7fff001fed9c = 0x14;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x89;
    *(uint8_t*)0x7fff001fed99 = 0x9a;
    *(uint64_t*)0x7fff001fed98 = v7916;

    // 0x142c10689: mov esi, r15d
    *(bytes<0>*)<sym> = t888;

    // 0x142c106a0: movzx eax, sil
    *(bytes<0>*)<sym> = t906;
    *(bytes<0>*)<sym> = t907;

    // 0x142c106a4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t908;
    *(uint8_t*)0x7fff001fedfe = t909;
    *(uint8_t*)0x7fff001fedfd = t910;
    *(uint8_t*)0x7fff001fedfc = t911;
    *(uint8_t*)0x7fff001fedfb = t912;
    *(uint8_t*)0x7fff001fedfa = t913;
    *(uint8_t*)0x7fff001fedf9 = t914;
    *(uint64_t*)0x7fff001fedf8 = v8183;

    // 0x142c106f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9c839a0357532719;

    // 0x142c10729: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8337;

    // 0x142c10737: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x8a;
    *(uint8_t*)0x7fff001fedbe = 0x88;
    *(uint8_t*)0x7fff001fedbd = 0x67;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x57;
    *(uint8_t*)0x7fff001fedba = 0x73;
    *(uint8_t*)0x7fff001fedb9 = 0xb3;
    *(uint64_t*)0x7fff001fedb8 = v8368;

    // 0x142c10751: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6495;

    // 0x142c10806: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t915;
    *(uint8_t*)0x7fff001fedce = t916;
    *(uint8_t*)0x7fff001fedcd = t917;
    *(uint8_t*)0x7fff001fedcc = t918;
    *(uint8_t*)0x7fff001fedcb = t919;
    *(uint8_t*)0x7fff001fedca = t920;
    *(uint8_t*)0x7fff001fedc9 = t921;
    *(uint64_t*)0x7fff001fedc8 = v6536;

    // 0x142c1080a: mov edx, r15d
    *(bytes<0>*)<sym> = t888;

    // 0x142c10810: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t922;
    *(uint8_t*)0x7fff001fee2f = t922;

    // 0x142c10813: mov r14d, r15d
    *(bytes<0>*)<sym> = t888;

    // 0x142c10831: movzx ebx, r14b
    *(bytes<0>*)<sym> = t923;
    *(bytes<0>*)<sym> = t924;

    // 0x142c10835: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t925;
    *(uint8_t*)0x7fff001fee26 = t926;
    *(uint8_t*)0x7fff001fee25 = t927;
    *(uint8_t*)0x7fff001fee24 = t928;
    *(uint8_t*)0x7fff001fee23 = t929;
    *(uint8_t*)0x7fff001fee22 = t930;
    *(uint8_t*)0x7fff001fee21 = t931;
    *(uint64_t*)0x7fff001fee20 = v8677;

    // 0x142c10883: cmp rbx, rcx
    *(bytes<0>*)<sym> = t932;

    // 0x142c108b2: movzx ecx, r13b
    *(bytes<0>*)<sym> = t933;
    *(bytes<0>*)<sym> = t934;

    // 0x142c108b6: and r9d, ecx
    *(bytes<0>*)<sym> = t935;

    // 0x142c108c3: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t936;
    *(uint8_t*)0x7fff001fedd6 = t937;
    *(uint8_t*)0x7fff001fedd5 = t938;
    *(uint8_t*)0x7fff001fedd4 = t939;
    *(uint8_t*)0x7fff001fedd3 = t940;
    *(uint8_t*)0x7fff001fedd2 = t941;
    *(uint8_t*)0x7fff001fedd1 = t942;
    *(uint64_t*)0x7fff001fedd0 = v8852;

    // 0x142c108f1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t943;
    *(uint8_t*)0x7fff001fee16 = t944;
    *(uint8_t*)0x7fff001fee15 = t945;
    *(uint8_t*)0x7fff001fee14 = t946;
    *(uint8_t*)0x7fff001fee13 = t947;
    *(uint8_t*)0x7fff001fee12 = t948;
    *(uint8_t*)0x7fff001fee11 = t949;
    *(uint64_t*)0x7fff001fee10 = v8834;

    // 0x142c10963: and ebx, 0xfef88ac
    *(bytes<0>*)<sym> = t950;

    // 0x142c1096c: cmp rax, rdx
    *(bytes<0>*)<sym> = t951;

    // 0x142c10973: or r15d, ebx
    *(bytes<0>*)<sym> = t952;

    // 0x142c10976: cmp rdx, rcx
    *(bytes<0>*)<sym> = t953;

    // 0x142c10979: adc edi, 0
    *(bytes<0>*)<sym> = t954;

    // 0x142c1097c: sub edi, r15d
    *(bytes<0>*)<sym> = t955;

    // 0x142c1098d: add edi, 0x7f7c456
    *(bytes<0>*)<sym> = t956;

    // 0x142c109e8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t957;
    *(uint8_t*)0x7fff001fee26 = t958;
    *(uint8_t*)0x7fff001fee25 = t959;
    *(uint8_t*)0x7fff001fee24 = t960;
    *(uint8_t*)0x7fff001fee23 = t961;
    *(uint8_t*)0x7fff001fee22 = t962;
    *(uint8_t*)0x7fff001fee21 = t963;
    *(uint64_t*)0x7fff001fee20 = v9233;

    // 0x142c109ef: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t964;
    *(uint8_t*)0x7fff001fee0e = t965;
    *(uint8_t*)0x7fff001fee0d = t966;
    *(uint8_t*)0x7fff001fee0c = t967;
    *(uint8_t*)0x7fff001fee0b = t968;
    *(uint8_t*)0x7fff001fee0a = t969;
    *(uint8_t*)0x7fff001fee09 = t970;
    *(uint64_t*)0x7fff001fee08 = v9279;

    // 0x142c109fa: imul ecx, r12d, 0x9b52d2f7
    *(bytes<0>*)<sym> = t971;

    // 0x142c10a47: movzx r15d, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t972;

    // 0x142c10a4f: and r11d, 1
    *(bytes<0>*)<sym> = t973;

    // 0x142c10a82: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t974;
    *(uint8_t*)0x7fff001fee1e = t975;
    *(uint8_t*)0x7fff001fee1d = t976;
    *(uint8_t*)0x7fff001fee1c = t977;
    *(uint8_t*)0x7fff001fee1b = t978;
    *(uint8_t*)0x7fff001fee1a = t979;
    *(uint8_t*)0x7fff001fee19 = t980;
    *(uint64_t*)0x7fff001fee18 = v9413;

    // 0x142c10a8a: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t974;
    *(uint8_t*)0x7fff001fee46 = t975;
    *(uint8_t*)0x7fff001fee45 = t976;
    *(uint8_t*)0x7fff001fee44 = t977;
    *(uint8_t*)0x7fff001fee43 = t978;
    *(uint8_t*)0x7fff001fee42 = t979;
    *(uint8_t*)0x7fff001fee41 = t980;
    *(uint64_t*)0x7fff001fee40 = v9413;

    // 0x142c10a8d: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t981;
    *(uint8_t*)0x7fff001fee4e = t982;
    *(uint8_t*)0x7fff001fee4d = t983;
    *(uint8_t*)0x7fff001fee4c = t984;
    *(uint8_t*)0x7fff001fee4b = t985;
    *(uint8_t*)0x7fff001fee4a = t986;
    *(uint8_t*)0x7fff001fee49 = t987;
    *(uint64_t*)0x7fff001fee48 = v9244;

    // 0x142c10a95: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t988;
    *(uint8_t*)0x7fff001feece = t989;
    *(uint8_t*)0x7fff001feecd = t990;
    *(uint8_t*)0x7fff001feecc = t991;
    *(uint8_t*)0x7fff001feecb = t992;
    *(uint8_t*)0x7fff001feeca = t993;
    *(uint8_t*)0x7fff001feec9 = t994;
    *(uint64_t*)0x7fff001feec8 = v9450;

    // 0x142c10a9c: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t995;
    *(uint8_t*)0x7fff001fef36 = t996;
    *(uint8_t*)0x7fff001fef35 = t997;
    *(uint8_t*)0x7fff001fef34 = t998;
    *(uint8_t*)0x7fff001fef33 = t999;
    *(uint8_t*)0x7fff001fef32 = t1000;
    *(uint8_t*)0x7fff001fef31 = t1001;
    *(uint64_t*)0x7fff001fef30 = v9319;

    // 0x142c10aa3: mov qword ptr [r10 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t1002;
    *(uint8_t*)0x7fff001fef96 = t1003;
    *(uint8_t*)0x7fff001fef95 = t1004;
    *(uint8_t*)0x7fff001fef94 = t1005;
    *(uint8_t*)0x7fff001fef93 = t1006;
    *(uint8_t*)0x7fff001fef92 = t1007;
    *(uint8_t*)0x7fff001fef91 = t1008;
    *(uint64_t*)0x7fff001fef90 = v9343;

    // 0x142c10ab6: movzx eax, al
    *(bytes<0>*)<sym> = t1009;
    *(bytes<0>*)<sym> = t1010;

    // 0x142c10af4: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1011;
    *(uint8_t*)0x7fff001fef9e = t1012;
    *(uint8_t*)0x7fff001fef9d = t1013;
    *(uint8_t*)0x7fff001fef9c = t1014;
    *(uint8_t*)0x7fff001fef9b = t1015;
    *(uint8_t*)0x7fff001fef9a = t1016;
    *(uint8_t*)0x7fff001fef99 = t1017;
    *(uint64_t*)0x7fff001fef98 = v9559;

    // 0x142c10b4b: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1018;
    *(uint8_t*)0x7fff001fefb6 = t1019;
    *(uint8_t*)0x7fff001fefb5 = t1020;
    *(uint8_t*)0x7fff001fefb4 = t1021;
    *(uint8_t*)0x7fff001fefb3 = t1022;
    *(uint8_t*)0x7fff001fefb2 = t1023;
    *(uint8_t*)0x7fff001fefb1 = t1024;
    *(uint64_t*)0x7fff001fefb0 = v9648;

    // 0x142c10be8: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1025;
    *(uint8_t*)0x7fff001fefde = t1026;
    *(uint8_t*)0x7fff001fefdd = t1027;
    *(uint8_t*)0x7fff001fefdc = t1028;
    *(uint8_t*)0x7fff001fefdb = t1029;
    *(uint8_t*)0x7fff001fefda = t1030;
    *(uint8_t*)0x7fff001fefd9 = t1031;
    *(uint64_t*)0x7fff001fefd8 = v9844;

    // 0x142c10c45: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1032;
    *(uint8_t*)0x7fff001fefe6 = t1033;
    *(uint8_t*)0x7fff001fefe5 = t1034;
    *(uint8_t*)0x7fff001fefe4 = t1035;
    *(uint8_t*)0x7fff001fefe3 = t1036;
    *(uint8_t*)0x7fff001fefe2 = t1037;
    *(uint8_t*)0x7fff001fefe1 = t1038;
    *(uint64_t*)0x7fff001fefe0 = v9938;

    // 0x142c10c65: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1039;
    *(uint8_t*)0x7fff001fefee = t1040;
    *(uint8_t*)0x7fff001fefed = t1041;
    *(uint8_t*)0x7fff001fefec = t1042;
    *(uint8_t*)0x7fff001fefeb = t1043;
    *(uint8_t*)0x7fff001fefea = t1044;
    *(uint8_t*)0x7fff001fefe9 = t1045;
    *(uint64_t*)0x7fff001fefe8 = v9979;

    // 0x140488415: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x14048841a;

    // 0x140488422: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x140488426;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1046;
    *(uint8_t*)0x7fff001feff6 = t1047;
    *(uint8_t*)0x7fff001feff5 = t1048;
    *(uint8_t*)0x7fff001feff4 = t1049;
    *(uint8_t*)0x7fff001feff3 = t1050;
    *(uint8_t*)0x7fff001feff2 = t1051;
    *(uint8_t*)0x7fff001feff1 = t1052;
    *(uint64_t*)0x7fff001feff0 = v10164;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1053;
    *(uint8_t*)0x7fff001fefee = t1054;
    *(uint8_t*)0x7fff001fefed = t1055;
    *(uint8_t*)0x7fff001fefec = t1056;
    *(uint8_t*)0x7fff001fefeb = t1057;
    *(uint8_t*)0x7fff001fefea = t1058;
    *(uint8_t*)0x7fff001fefe9 = t1059;
    *(uint64_t*)0x7fff001fefe8 = v10196;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1060;
    *(uint8_t*)0x7fff001fefe6 = t1061;
    *(uint8_t*)0x7fff001fefe5 = t1062;
    *(uint8_t*)0x7fff001fefe4 = t1063;
    *(uint8_t*)0x7fff001fefe3 = t1064;
    *(uint8_t*)0x7fff001fefe2 = t1065;
    *(uint8_t*)0x7fff001fefe1 = t1066;
    *(uint64_t*)0x7fff001fefe0 = v10194;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x62e9c0f15376acc2: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1067;
    *(uint8_t*)0x2c86836752962e70 = t1067;

    // 0x62e9c0f15376acc4: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1068;
    *(uint8_t*)0x2c86836752962e70 = t1068;

    // 0x62e9c0f15376acc6: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1069;
    *(uint8_t*)0x2c86836752962e70 = t1069;

    // 0x62e9c0f15376acc8: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1070;
    *(uint8_t*)0x2c86836752962e70 = t1070;

    // 0x62e9c0f15376acca: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1071;
    *(uint8_t*)0x2c86836752962e70 = t1071;

    // 0x62e9c0f15376accc: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1072;
    *(uint8_t*)0x2c86836752962e70 = t1072;

    // 0x62e9c0f15376acce: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1073;
    *(uint8_t*)0x2c86836752962e70 = t1073;

    // 0x62e9c0f15376acd0: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1074;
    *(uint8_t*)0x2c86836752962e70 = t1074;

    // 0x62e9c0f15376acd2: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1075;
    *(uint8_t*)0x2c86836752962e70 = t1075;

    // 0x62e9c0f15376acd4: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1076;
    *(uint8_t*)0x2c86836752962e70 = t1076;

    // 0x62e9c0f15376acd6: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1077;
    *(uint8_t*)0x2c86836752962e70 = t1077;

    // 0x62e9c0f15376acd8: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1078;
    *(uint8_t*)0x2c86836752962e70 = t1078;

    // 0x62e9c0f15376acda: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1079;
    *(uint8_t*)0x2c86836752962e70 = t1079;

    // 0x62e9c0f15376acdc: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1080;
    *(uint8_t*)0x2c86836752962e70 = t1080;

    // 0x62e9c0f15376acde: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1081;
    *(uint8_t*)0x2c86836752962e70 = t1081;

    // 0x62e9c0f15376ace0: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1082;
    *(uint8_t*)0x2c86836752962e70 = t1082;

    // 0x62e9c0f15376ace2: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1083;
    *(uint8_t*)0x2c86836752962e70 = t1083;

    // 0x62e9c0f15376ace4: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1084;
    *(uint8_t*)0x2c86836752962e70 = t1084;

    // 0x62e9c0f15376ace6: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1085;
    *(uint8_t*)0x2c86836752962e70 = t1085;

    // 0x62e9c0f15376ace8: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1086;
    *(uint8_t*)0x2c86836752962e70 = t1086;

    // 0x62e9c0f15376acea: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1087;
    *(uint8_t*)0x2c86836752962e70 = t1087;

    // 0x62e9c0f15376acec: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1088;
    *(uint8_t*)0x2c86836752962e70 = t1088;

    // 0x62e9c0f15376acee: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1089;
    *(uint8_t*)0x2c86836752962e70 = t1089;

    // 0x62e9c0f15376acf0: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1090;
    *(uint8_t*)0x2c86836752962e70 = t1090;

    // 0x62e9c0f15376acf2: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1091;
    *(uint8_t*)0x2c86836752962e70 = t1091;

    // 0x62e9c0f15376acf4: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1092;
    *(uint8_t*)0x2c86836752962e70 = t1092;

    // 0x62e9c0f15376acf6: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1093;
    *(uint8_t*)0x2c86836752962e70 = t1093;

    // 0x62e9c0f15376acf8: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1094;
    *(uint8_t*)0x2c86836752962e70 = t1094;

    // 0x62e9c0f15376acfa: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1095;
    *(uint8_t*)0x2c86836752962e70 = t1095;

    // 0x62e9c0f15376acfc: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1096;
    *(uint8_t*)0x2c86836752962e70 = t1096;

    // 0x62e9c0f15376acfe: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1097;
    *(uint8_t*)0x2c86836752962e70 = t1097;

    // 0x62e9c0f15376ad00: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1098;
    *(uint8_t*)0x2c86836752962e70 = t1098;

    // 0x62e9c0f15376ad02: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1099;
    *(uint8_t*)0x2c86836752962e70 = t1099;

    // 0x62e9c0f15376ad04: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1100;
    *(uint8_t*)0x2c86836752962e70 = t1100;

    // 0x62e9c0f15376ad06: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1101;
    *(uint8_t*)0x2c86836752962e70 = t1101;

    // 0x62e9c0f15376ad08: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1102;
    *(uint8_t*)0x2c86836752962e70 = t1102;

    // 0x62e9c0f15376ad0a: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1103;
    *(uint8_t*)0x2c86836752962e70 = t1103;

    // 0x62e9c0f15376ad0c: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1104;
    *(uint8_t*)0x2c86836752962e70 = t1104;

    // 0x62e9c0f15376ad0e: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1105;
    *(uint8_t*)0x2c86836752962e70 = t1105;

    // 0x62e9c0f15376ad10: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1106;
    *(uint8_t*)0x2c86836752962e70 = t1106;

    // 0x62e9c0f15376ad12: add byte ptr [rax], al
    *(uint8_t*)0x2c86836752962e70 = t1107;
    *(uint8_t*)0x2c86836752962e70 = t1107;
```
