# Devirtualized pseudocode — chain bdll_1803b025d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b025d` |
| seed | `0x2533fde4bfe8433` |
| insns_emulated | `1270` |
| expected_insns | `1132` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1138 |
| raw mem_writes | 1417 |
| stmts after lifting | 2555 |
| constant-only writes before fold | 1068 |
| constant-only writes after fold  | 1068 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 566 |
| CSE duplicate RHS avoided | 30 |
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
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2796 * v2792)
    t2 = (v2815 - v2813)
    t3 = (v2934 * v2921)
    t4 = (v2942 ^ v2940)
    t5 = (v2946 * v2940)
    t6 = (v2957 >> 0x3c)
    t7 = (v2966 >> 0x20)
    t8 = (v2968 >> (zext<64>(extract<7:0>(v2959)) & 0x3f))
    t9 = (v2975 ^ v2953)
   t10 = (v2991 ^ v2989)
   t11 = (v2993 * v2989)
   t12 = (v3004 >> 0x3c)
   t13 = (v3013 >> 0x20)
   t14 = (v3015 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
   t15 = (v2982 * v2940)
   t16 = (v3022 ^ v3000)
   t17 = (v3033 * v2989)
   t18 = (v3029 ^ v3040)
   t19 = (v3053 ^ v3051)
   t20 = (v3055 * v3051)
   t21 = (v3066 >> 0x3c)
   t22 = (v3075 >> 0x20)
   t23 = (v3077 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
   t24 = (v3091 ^ v3044)
   t25 = (v3084 ^ v3062)
   t26 = (v3111 * v3051)
   t27 = (v3118 ^ v3040)
   t28 = (v3129 ^ v3122)
   t29 = (v3151 ^ v3149)
   t30 = (v3153 * v3149)
   t31 = (v3164 >> 0x3c)
   t32 = (v3173 >> 0x20)
   t33 = (v3175 >> (zext<64>(extract<7:0>(v3166)) & 0x3f))
   t34 = (v3182 ^ v3160)
   t35 = (v3189 * v3149)
   t36 = (v3196 ^ v3040)
   t37 = (v3207 ^ v3200)
   t38 = zext<?>(v3229)
   t39 = zext<?>(v3232)
   t40 = zext<?>(v3240)
   t41 = zext<?>(v3243)
   t42 = zext<?>(v3253)
   t43 = zext<?>(v3256)
   t44 = zext<?>(v3267)
   t45 = zext<?>(v3275)
   t46 = zext<?>(v3278)
   t47 = zext<?>(v3293)
   t48 = zext<?>(v3298)
   t49 = zext<?>(v3318)
   t50 = concat(extract<63:16>(v3233), (extract<15:0>(v3232) - (0xffff + zext<?>(v3328))))
   t51 = concat(extract<63:16>(v3352), (extract<15:0>(v3243) + zext<?>(v3344)))
   t52 = zext<?>(v3362)
   t53 = concat(0x0, ((v3384 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3388)
   t55 = zext<?>(v3397)
   t56 = zext<?>(v3405)
   t57 = zext<?>(v3413)
   t58 = zext<?>(v3416)
   t59 = zext<?>(v3424)
   t60 = zext<?>(v3427)
   t61 = concat(extract<63:16>(v3450), (extract<15:0>(v3243) + zext<?>(v3444)))
   t62 = zext<?>(v3484)
   t63 = zext<?>(v3492)
   t64 = zext<?>(v3500)
   t65 = zext<?>(v3503)
   t66 = zext<?>(v3511)
   t67 = zext<?>(v3519)
   t68 = concat(extract<63:8>(v3520), (extract<7:0>(v3519) ^ extract<7:0>(v3405)))
   t69 = zext<?>(v3534)
   t70 = (v3539 ^ v3537)
   t71 = (v3541 * v3537)
   t72 = (v3552 >> 0x3c)
   t73 = (v3561 >> 0x20)
   t74 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
   t75 = concat(extract<63:8>(v3535), ((extract<7:0>(v3519) ^ extract<7:0>(v3405)) & extract<7:0>(v3511)))
   t76 = concat(extract<63:8>(v3535), (((extract<7:0>(v3519) ^ extract<7:0>(v3405)) & extract<7:0>(v3511)) ^ extract<7:0>(v3405)))
   t77 = (v3570 ^ v3548)
   t78 = (v3598 * v3537)
   t79 = (v3611 ^ v3609)
   t80 = (v3613 * v3609)
   t81 = (v3624 >> 0x3c)
   t82 = (v3633 >> 0x20)
   t83 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t84 = (v3642 ^ v3620)
   t85 = (v3649 * v3609)
   t86 = (v3656 ^ v3605)
   t87 = (v3669 ^ v3667)
   t88 = (v3671 * v3667)
   t89 = (v3682 >> 0x3c)
   t90 = (v3691 >> 0x20)
   t91 = (v3693 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t92 = (v3707 ^ v3660)
   t93 = (v3700 ^ v3678)
   t94 = (v3727 * v3667)
   t95 = (v3734 ^ v3605)
   t96 = (v3493 ^ v3745)
   t97 = (v3747 * v3745)
   t98 = (v3758 >> 0x3c)
   t99 = (v3767 >> 0x20)
  t100 = (v3769 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
  t101 = (v3783 ^ v3738)
  t102 = (v3776 ^ v3754)
  t103 = (v3803 * v3745)
  t104 = (v3810 ^ v3605)
  t105 = zext<?>(v3854)
  t106 = zext<?>(v3857)
  t107 = zext<?>(v3868)
  t108 = zext<?>(v3889)
  t109 = zext<?>(v3900)
  t110 = concat(0x0, (((~(v3917) & ~(v3921)) == 1) ? 0x1 : 0x0))
  t111 = concat(extract<63:16>(v3951), (extract<15:0>(v3243) - (0xffff + zext<?>(v3945))))
  t112 = zext<?>(v3961)
  t113 = zext<?>(v3970)
  t114 = zext<?>(v3973)
  t115 = zext<?>(v3981)
  t116 = (v3991 ^ v3989)
  t117 = (v3993 * v3989)
  t118 = (v4004 >> 0x3c)
  t119 = (v4013 >> 0x20)
  t120 = (v4015 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
  t121 = (v4031 ^ v4029)
  t122 = (v4033 * v4029)
  t123 = (v4044 >> 0x3c)
  t124 = (v4053 >> 0x20)
  t125 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
  t126 = (v4022 ^ v4000)
  t127 = (v4069 * v3989)
  t128 = (v4062 ^ v4040)
  t129 = (v4080 * v4029)
  t130 = (v4087 ^ v4076)
  t131 = (v4098 ^ v4091)
  t132 = concat(0x0, ((v4112 == 1) ? 0x1 : 0x0))
  t133 = (v4134 ^ v3814)
  t134 = concat(0x0, ((v4148 == 1) ? 0x1 : 0x0))
  t135 = (v4215 * v4200)
  t136 = (v4181 * v4221)
  t137 = (v4229 & v4227)
  t138 = (v4223 + v4217)
  t139 = (v4240 & v4227)
  t140 = (v4255 >> 0x27)
  t141 = (v4238 >> 0x27)
  t142 = zext<?>(v4279)
  t143 = zext<?>(v4290)
  t144 = zext<?>(v4298)
  t145 = (v4221 >> 0x3f)
  t146 = (v4217 >> 0x3f)
  t147 = zext<?>(v4320)
  t148 = zext<?>(v4328)
  t149 = concat(extract<63:8>(v4329), (extract<7:0>(v4313) ^ extract<7:0>(v4298)))
  t150 = concat(extract<63:8>(v4329), ((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)))
  t151 = concat(extract<63:8>(v4329), (((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298)))
  t152 = (v4280 << 0x27)
  t153 = (v4352 | v4248)
  t154 = (v4368 ^ v4366)
  t155 = (v4370 * v4366)
  t156 = (v4381 >> 0x3c)
  t157 = (v4390 >> 0x20)
  t158 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
  t159 = (v4399 ^ v4377)
  t160 = (v4415 ^ v4413)
  t161 = (v4417 * v4413)
  t162 = (v4428 >> 0x3c)
  t163 = (v4437 >> 0x20)
  t164 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
  t165 = (v4406 * v4366)
  t166 = (v4446 ^ v4424)
  t167 = (v4457 * v4413)
  t168 = (v4453 ^ v4464)
  t169 = (v4477 ^ v4475)
  t170 = (v4479 * v4475)
  t171 = (v4490 >> 0x3c)
  t172 = (v4499 >> 0x20)
  t173 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
  t174 = (v4515 ^ v4468)
  t175 = (v4508 ^ v4486)
  t176 = (v4524 * v4475)
  t177 = (v4531 ^ v4464)
  t178 = (v4542 ^ v4535)
  t179 = (v4544 | v4517)
  t180 = (v4359 ^ v4558)
  t181 = (v4560 * v4558)
  t182 = (v4571 >> 0x3c)
  t183 = (v4580 >> 0x20)
  t184 = (v4582 >> (zext<64>(extract<7:0>(v4573)) & 0x3f))
  t185 = (v4589 ^ v4567)
  t186 = (v4596 * v4558)
  t187 = (v4603 ^ v4464)
  t188 = (v4614 ^ v4607)
  t189 = (v4616 | v4551)
  t190 = concat(extract<63:8>(v4329), ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298))))
  t191 = concat(extract<63:8>(v4551), ((v4628 == 0) ? 0x1 : 0x0))
  t192 = concat(extract<63:8>(v4551), (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298)))))
  t193 = concat(extract<63:8>(v4313), (extract<7:0>(v4313) ^ (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298))))))
  t194 = concat(extract<63:8>(v4313), ((extract<7:0>(v4313) ^ (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298))))) & extract<7:0>(v4320)))
  t195 = concat(extract<63:8>(v4313), (((extract<7:0>(v4313) ^ (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298))))) & extract<7:0>(v4320)) ^ (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298))))))
  t196 = zext<?>(v4663)
  t197 = zext<?>(v4686)
  t198 = zext<?>(v4696)
  t199 = concat(extract<63:16>(v3962), ((extract<15:0>(v3961) + concat(v3939, v3940)) + zext<?>(v4706)))
  t200 = zext<?>(v4722)
  t201 = zext<?>(v4730)
  t202 = zext<?>(v4745)
  t203 = zext<?>(v4753)
  t204 = concat(extract<63:16>(v4780), (extract<15:0>(v3243) + zext<?>(v4774)))
  t205 = zext<?>(v4790)
  t206 = zext<?>(v4810)
  t207 = concat(0x0, extract<7:0>(v4753))
  t208 = concat(0x0, (extract<7:0>(v4753) & extract<7:0>(v4810)))
  t209 = concat(0x0, ((extract<7:0>(v4753) & extract<7:0>(v4810)) ^ extract<7:0>(v4753)))
  t210 = (v4848 ^ v4846)
  t211 = (v4850 * v4846)
  t212 = (v4861 >> 0x3c)
  t213 = (v4870 >> 0x20)
  t214 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
  t215 = (v4879 ^ v4857)
  t216 = (v4886 * v4846)
  t217 = (v4893 ^ v4076)
  t218 = (v4904 ^ v4897)
  t219 = (v3982 ^ v4913)
  t220 = (v4915 * v4913)
  t221 = (v4926 >> 0x3c)
  t222 = (v4935 >> 0x20)
  t223 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
  t224 = (v4944 ^ v4922)
  t225 = (v4951 * v4913)
  t226 = (v4958 ^ v4076)
  t227 = (v4969 ^ v4962)
  t228 = (v5334 | v3131)
  t229 = (v5336 | v5343)
  t230 = concat(extract<63:8>(v5345), ((v5350 == 1) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v5345), (((v5350 == 1) ? 0x1 : 0x0) | 0x1))
  t232 = (v5363 | v3709)
  t233 = (v5365 | v3785)
  t234 = concat(0x0, ((v5377 == 0) ? 0x1 : 0x0))
  t235 = (v4971 | v4906)
  t236 = zext<?>(v5388)
  t237 = concat(extract<63:8>(v5391), ~((((extract<7:0>(v3519) ^ extract<7:0>(v3405)) & extract<7:0>(v3511)) ^ extract<7:0>(v3405))))
  t238 = concat(0x0, (((v5377 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3519) ^ extract<7:0>(v3405)) & extract<7:0>(v3511)) ^ extract<7:0>(v3405)))))
  t239 = concat(0x0, ((((v5377 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3519) ^ extract<7:0>(v3405)) & extract<7:0>(v3511)) ^ extract<7:0>(v3405)))) | (((v5350 == 1) ? 0x1 : 0x0) | 0x1)))
  t240 = zext<?>(v5410)
  t241 = zext<?>(v5436)
  t242 = concat(extract<63:8>(v5437), ~(((extract<7:0>(v4753) & extract<7:0>(v4810)) ^ extract<7:0>(v4753))))
  t243 = concat(0x0, ((v5434 == 0) ? 0x1 : 0x0))
  t244 = concat(0x0, (((v5434 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4753) & extract<7:0>(v4810)) ^ extract<7:0>(v4753)))))
  t245 = concat(extract<63:8>(v4664), ~(v4662))
  t246 = concat(extract<63:8>(v4664), (~(v4662) | 0x1))
  t247 = zext<?>(v5460)
  t248 = zext<?>(v5463)
  t249 = zext<?>(v5479)
  t250 = zext<?>(v5482)
  t251 = zext<?>(v5490)
  t252 = (v5505 * v5498)
  t253 = (v5511 + v5507)
  t254 = (v5529 ^ v5527)
  t255 = (v5531 * v5527)
  t256 = (v5542 >> 0x3c)
  t257 = (v5551 >> 0x20)
  t258 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
  t259 = (v5560 ^ v5538)
  t260 = (v5578 ^ v5576)
  t261 = (v5580 * v5576)
  t262 = (v5591 >> 0x3c)
  t263 = (v5600 >> 0x20)
  t264 = (v5602 >> (zext<64>(extract<7:0>(v5593)) & 0x3f))
  t265 = (v5574 * v5527)
  t266 = (v5609 ^ v5587)
  t267 = (v5620 * v5576)
  t268 = (v5633 ^ v5631)
  t269 = (v5635 * v5631)
  t270 = (v5646 >> 0x3c)
  t271 = (v5655 >> 0x20)
  t272 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
  t273 = (v5664 ^ v5642)
  t274 = (v5671 * v5631)
  t275 = (v5678 ^ v5627)
  t276 = (v5689 ^ v5682)
  t277 = (v5700 ^ v5698)
  t278 = (v5702 * v5698)
  t279 = (v5713 >> 0x3c)
  t280 = (v5722 >> 0x20)
  t281 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
  t282 = (v5731 ^ v5709)
  t283 = (v5738 * v5698)
  t284 = (v5745 ^ v5627)
  t285 = (v5756 ^ v5749)
  t286 = (v5521 * v2054)
  t287 = (v5616 ^ v5627)
  t288 = (v5798 + v5780)
  t289 = (v5758 | v5691)
  t290 = concat(0x0, ((v5820 == 1) ? 0x1 : 0x0))
  t291 = (v5525 ^ v5824)
  t292 = (v5826 * v5824)
  t293 = (v5837 >> 0x3c)
  t294 = (v5846 >> 0x20)
  t295 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t296 = (v5855 ^ v5833)
  t297 = (v5862 * v5824)
  t298 = (v5869 ^ v5627)
  t299 = concat(0x0, ((v5888 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v5894)
  t301 = (v5800 * v5895)
  t302 = (v5950 - v5913)
  t303 = (v5972 | v5343)
  t304 = (v5983 - v5964)
  t305 = (v5974 | v3209)
  t306 = concat(extract<63:8>(v5993), ((v5998 == 0) ? 0x1 : 0x0))
  t307 = (v6016 | v3709)
  t308 = concat(0x0, ((v6023 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v6027)
  t310 = zext<?>(v6030)
  t311 = zext<?>(v6038)
  t312 = zext<?>(v6041)
  t313 = (v5948 - v6075)
  t314 = concat(0x0, ((v6103 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v6107)
  t316 = zext<?>(v6110)
  t317 = zext<?>(v6119)
  t318 = zext<?>(v6122)
  t319 = (v5981 - v6137)
  t320 = (v6178 - v6170)
  t321 = (v6239 - v5964)
  t322 = (v6290 + v6282)
  t323 = (v5964 + v6302)
  t324 = (v6355 + v6347)
  t325 = (v6446 * v6424)
  t326 = (v6489 - v6480)
  t327 = (v6491 + v6510)
  t328 = (v6503 * v6512)
  t329 = zext<?>(v6520)
  t330 = zext<?>(v6528)
  t331 = (v6487 * v6537)
  t332 = (v6529 * v6537)
  t333 = (v6560 >> 0xc)
  t334 = (v6558 >> 0x28)
  t335 = zext<?>(v6576)
  t336 = zext<?>(v6579)
  t337 = zext<?>(v6587)
  t338 = zext<?>(v6596)
  t339 = (v6605 << 0x1c)
  t340 = zext<?>(v6614)
  t341 = zext<?>(v6617)
  t342 = (v6618 | v6607)
  t343 = zext<?>(v6634)
  t344 = zext<?>(v6637)
  t345 = zext<?>(v6645)
  t346 = zext<?>(v6653)
  t347 = (v6510 - v6514)
  t348 = (v6669 + v6661)
  t349 = (v6671 - v6499)
  t350 = (v6491 + v6661)
  t351 = (v6733 + v6661)
  t352 = (v6735 - v6499)
  t353 = concat(0x0, (((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v6799)
  t355 = zext<?>(v6802)
  t356 = concat(extract<63:8>(v6597), (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v6823)
  t358 = zext<?>(v6915)
  t359 = concat(extract<63:8>(v6916), ((v6922 == 1) ? 0x1 : 0x0))
  t360 = concat(0x0, ((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) & ((v6922 == 1) ? 0x1 : 0x0)))
  t361 = concat(0x0, (((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) & ((v6922 == 1) ? 0x1 : 0x0)) | (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0)))
  t362 = concat(0x0, ((((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) & ((v6922 == 1) ? 0x1 : 0x0)) | (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0)) - zext<?>(v6942)))
  t363 = (v6982 & v6625)
  t364 = concat(0x0, -(((((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) & ((v6922 == 1) ? 0x1 : 0x0)) | (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0)) - zext<?>(v6942))))
  t365 = zext<?>(v7000)
  t366 = (v7001 << 0x38)
  t367 = (v6984 + v6661)
  t368 = (v7010 - v7018)
  t369 = (v7020 + v7003)
  t370 = (v6661 + v2798)
  t371 = (v7036 - v7018)
  t372 = (v6514 + v7018)
  t373 = (v7156 + v7148)
  t374 = (v7208 - v7200)
  t375 = (v7210 + v7218)
  t376 = (v7228 * v7230)
  t377 = (v7247 * v7230)
  t378 = (v7230 * v7220)
  t379 = (v7257 - v7200)
  t380 = (v7259 - v7253)
  t381 = (v7267 + v7218)
  t382 = (v7220 - v7253)
  t383 = (v7253 + v7200)
  t384 = (v7319 + v7311)
  t385 = (v7398 * v7400)
  t386 = (v7431 - v7438)
  t387 = (v7448 + v7440)
  t388 = (v7466 * v7438)
  t389 = -(v7438)
  t390 = (v7538 + v7548)
  t391 = (v7585 + v7577)
  t392 = zext<?>(v7672)
  t393 = zext<?>(v7680)
  t394 = (v7691 * v7681)
  t395 = (v7701 * v7697)
  t396 = (v7870 - v7852)
  t397 = (v7880 + v7872)
  t398 = zext<?>(v7937)
  t399 = (v7966 - v7993)
  t400 = (v7993 + v7947)
  t401 = (v8049 + v7249)
  t402 = (v8074 + v8082)
  t403 = (v8256 + v8248)
  t404 = (v8082 + v8280)
  t405 = (v8309 * v7882)
  t406 = (v8322 + v8316)
  t407 = (v8525 + v7995)
  t408 = (v8535 + v8014)
  t409 = (v8576 + v8568)
  t410 = (v7232 + v7966)
  t411 = (v8652 + v8644)
  t412 = (v8654 + v6369)
  t413 = (v8848 * v8846)
  t414 = (v8854 >> 0x20)
  t415 = (v8863 >> 0x3c)
  t416 = (v8856 >> (zext<64>(extract<7:0>(v8865)) & 0x3f))
  t417 = (v8872 ^ v8850)
  t418 = (v8881 * v8846)
  t419 = (v8888 ^ v8844)
  t420 = (v8899 * v8892)
  t421 = -(v8901)
  t422 = (v8917 * v8892)
  t423 = -(v8919)
  t424 = (v8935 * v8892)
  t425 = -(v8937)
  t426 = (v8953 * v8892)
  t427 = (v8959 ^ v8844)
  t428 = (v8961 ^ v8955)
  t429 = (v8975 * v8892)
  t430 = (v8981 - v8977)
  t431 = (v9045 * v9043)
  t432 = (v9051 >> 0x20)
  t433 = (v9060 >> 0x3c)
  t434 = (v9053 >> (zext<64>(extract<7:0>(v9062)) & 0x3f))
  t435 = (v9069 ^ v9047)
  t436 = (v9076 * v9043)
  t437 = (v9083 ^ v8968)
  t438 = (v9094 * v9087)
  t439 = (v9100 ^ v9096)
  t440 = (v9109 * v9087)
  t441 = (v9115 ^ v9111)
  t442 = (v9124 * v9087)
  t443 = (v9130 ^ v9126)
  t444 = extract<63:56>(v2059)
  t445 = extract<55:48>(v2059)
  t446 = extract<47:40>(v2059)
  t447 = extract<39:32>(v2059)
  t448 = extract<31:24>(v2059)
  t449 = extract<23:16>(v2059)
  t450 = extract<15:8>(v2059)
  t451 = extract<63:56>(v2050)
  t452 = extract<55:48>(v2050)
  t453 = extract<47:40>(v2050)
  t454 = extract<39:32>(v2050)
  t455 = extract<31:24>(v2050)
  t456 = extract<23:16>(v2050)
  t457 = extract<15:8>(v2050)
  t458 = extract<63:56>(v2056)
  t459 = extract<55:48>(v2056)
  t460 = extract<47:40>(v2056)
  t461 = extract<39:32>(v2056)
  t462 = extract<31:24>(v2056)
  t463 = extract<23:16>(v2056)
  t464 = extract<15:8>(v2056)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2049)
  t473 = extract<55:48>(v2049)
  t474 = extract<47:40>(v2049)
  t475 = extract<39:32>(v2049)
  t476 = extract<31:24>(v2049)
  t477 = extract<23:16>(v2049)
  t478 = extract<15:8>(v2049)
  t479 = extract<63:56>(v2055)
  t480 = extract<55:48>(v2055)
  t481 = extract<47:40>(v2055)
  t482 = extract<39:32>(v2055)
  t483 = extract<31:24>(v2055)
  t484 = extract<23:16>(v2055)
  t485 = extract<15:8>(v2055)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2051)
  t494 = extract<55:48>(v2051)
  t495 = extract<47:40>(v2051)
  t496 = extract<39:32>(v2051)
  t497 = extract<31:24>(v2051)
  t498 = extract<23:16>(v2051)
  t499 = extract<15:8>(v2051)
  t500 = extract<63:56>(v2247)
  t501 = extract<55:48>(v2247)
  t502 = extract<47:40>(v2247)
  t503 = extract<39:32>(v2247)
  t504 = extract<31:24>(v2247)
  t505 = extract<23:16>(v2247)
  t506 = extract<15:8>(v2247)
  t507 = extract<63:56>(v2058)
  t508 = extract<55:48>(v2058)
  t509 = extract<47:40>(v2058)
  t510 = extract<39:32>(v2058)
  t511 = extract<31:24>(v2058)
  t512 = extract<23:16>(v2058)
  t513 = extract<15:8>(v2058)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2798)
  t529 = extract<55:48>(v2798)
  t530 = extract<47:40>(v2798)
  t531 = extract<39:32>(v2798)
  t532 = extract<31:24>(v2798)
  t533 = extract<23:16>(v2798)
  t534 = extract<15:8>(v2798)
  t535 = extract<63:56>(v2921)
  t536 = extract<55:48>(v2921)
  t537 = extract<47:40>(v2921)
  t538 = extract<39:32>(v2921)
  t539 = extract<31:24>(v2921)
  t540 = extract<23:16>(v2921)
  t541 = extract<15:8>(v2921)
  t542 = extract<63:56>(v3093)
  t543 = extract<55:48>(v3093)
  t544 = extract<47:40>(v3093)
  t545 = extract<39:32>(v3093)
  t546 = extract<31:24>(v3093)
  t547 = extract<23:16>(v3093)
  t548 = extract<15:8>(v3093)
  t549 = extract<63:56>(v3131)
  t550 = extract<55:48>(v3131)
  t551 = extract<47:40>(v3131)
  t552 = extract<39:32>(v3131)
  t553 = extract<31:24>(v3131)
  t554 = extract<23:16>(v3131)
  t555 = extract<15:8>(v3131)
  t556 = extract<63:56>(v3209)
  t557 = extract<55:48>(v3209)
  t558 = extract<47:40>(v3209)
  t559 = extract<39:32>(v3209)
  t560 = extract<31:24>(v3209)
  t561 = extract<23:16>(v3209)
  t562 = extract<15:8>(v3209)
  t563 = extract<31:0>(v3227)
  t564 = (v3229 >> 0x11)
  t565 = extract<31:0>(v2944)
  t566 = (v3240 >> 0x11)
  t567 = -(v3253)
  t568 = (v3256 & 0x1ffff)
  t569 = (v3275 & 0x1ffff)
  t570 = extract<31:24>(v3278)
  t571 = extract<23:16>(v3278)
  t572 = extract<15:8>(v3278)
  t573 = (v3293 - extract<31:0>(v3227))
  t574 = extract<63:56>(v3227)
  t575 = extract<55:48>(v3227)
  t576 = extract<47:40>(v3227)
  t577 = extract<39:32>(v3227)
  t578 = extract<31:24>(v3227)
  t579 = extract<23:16>(v3227)
  t580 = extract<15:8>(v3227)
  t581 = (v3298 & 0x1ffff)
  t582 = (v3267 - 0x1)
  t583 = (v3318 - v3278)
  t584 = (extract<31:0>(v3354) - extract<31:0>(v3334))
  t585 = (v3318 - 0x1ffff)
  t586 = (extract<31:0>(v3386) + v3362)
  t587 = (v3388 >> 0xe)
  t588 = (v3397 & 0x1)
  t589 = (v3413 >> 0x1f)
  t590 = extract<31:0>((0x1 + v2944))
  t591 = (v3424 & 0x1ffff)
  t592 = extract<31:24>(v3427)
  t593 = extract<23:16>(v3427)
  t594 = extract<15:8>(v3427)
  t595 = extract<7:0>(v3427)
  t596 = (v3427 - 0x1)
  t597 = extract<63:56>(v3350)
  t598 = extract<55:48>(v3350)
  t599 = extract<47:40>(v3350)
  t600 = extract<39:32>(v3350)
  t601 = extract<31:24>(v3243)
  t602 = extract<23:16>(v3243)
  t603 = extract<15:8>(v3243)
  t604 = extract<63:56>(v3450)
  t605 = extract<55:48>(v3450)
  t606 = extract<47:40>(v3450)
  t607 = extract<39:32>(v3450)
  t608 = extract<15:8>((extract<15:0>(v3243) + zext<?>(v3444)))
  t609 = (v3362 << 0x11)
  t610 = (v3484 | v3318)
  t611 = extract<31:0>(v3465)
  t612 = (v3500 >> 0xe)
  t613 = (v3416 ^ v3503)
  t614 = (v3503 & 0x1)
  t615 = extract<31:0>(v3527)
  t616 = extract<31:24>(v3519)
  t617 = extract<23:16>(v3519)
  t618 = extract<15:8>(v3519)
  t619 = extract<31:0>(v3584)
  t620 = extract<63:56>(v3709)
  t621 = extract<55:48>(v3709)
  t622 = extract<47:40>(v3709)
  t623 = extract<39:32>(v3709)
  t624 = extract<31:24>(v3709)
  t625 = extract<23:16>(v3709)
  t626 = extract<15:8>(v3709)
  t627 = extract<63:56>(v3785)
  t628 = extract<55:48>(v3785)
  t629 = extract<47:40>(v3785)
  t630 = extract<39:32>(v3785)
  t631 = extract<31:24>(v3785)
  t632 = extract<23:16>(v3785)
  t633 = extract<15:8>(v3785)
  t634 = extract<63:56>(v3296)
  t635 = extract<55:48>(v3296)
  t636 = extract<47:40>(v3296)
  t637 = extract<39:32>(v3296)
  t638 = extract<31:24>(v3296)
  t639 = extract<23:16>(v3296)
  t640 = extract<15:8>(v3296)
  t641 = extract<31:0>(v3296)
  t642 = -(v3854)
  t643 = (v3857 & 0x1ffff)
  t644 = -(extract<31:0>(v3296))
  t645 = (v3889 & 0x1ffff)
  t646 = -(v3900)
  t647 = extract<31:24>(v3900)
  t648 = extract<23:16>(v3900)
  t649 = extract<15:8>(v3900)
  t650 = (v3868 - 0x1)
  t651 = -(extract<31:0>(v3953))
  t652 = extract<31:0>((v3962 + v3930))
  t653 = (v3970 << 0x11)
  t654 = (v3973 | v3900)
  t655 = extract<63:56>(v4107)
  t656 = extract<55:48>(v4107)
  t657 = extract<47:40>(v4107)
  t658 = extract<39:32>(v4107)
  t659 = extract<31:24>(v4107)
  t660 = extract<23:16>(v4107)
  t661 = extract<15:8>(v4107)
  t662 = extract<31:0>(v4125)
  t663 = extract<63:56>(v4143)
  t664 = extract<55:48>(v4143)
  t665 = extract<47:40>(v4143)
  t666 = extract<39:32>(v4143)
  t667 = extract<31:24>(v4143)
  t668 = extract<23:16>(v4143)
  t669 = extract<15:8>(v4143)
  t670 = extract<31:0>(v4161)
  t671 = extract<63:56>(v4200)
  t672 = extract<55:48>(v4200)
  t673 = extract<47:40>(v4200)
  t674 = extract<39:32>(v4200)
  t675 = extract<31:24>(v4200)
  t676 = extract<23:16>(v4200)
  t677 = extract<15:8>(v4200)
  t678 = (v4248 - v4231)
  t679 = ((extract<31:0>(v4264) + extract<31:0>(v4257)) + zext<?>(v4273))
  t680 = (v4279 >> 0x18)
  t681 = (v4290 & 0x1)
  t682 = (extract<31:0>(v4306) ^ extract<31:0>(v4313))
  t683 = extract<31:0>(v4313)
  t684 = (((extract<7:0>(v4313) ^ (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298))))) & extract<7:0>(v4320)) ^ (((v4628 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4313) ^ extract<7:0>(v4298)) & extract<7:0>(v4320)) ^ extract<7:0>(v4298)))))
  t685 = zext<?>(v4662)
  t686 = (v3889 + 0x1)
  t687 = (v4686 & 0x1ffff)
  t688 = (v4696 - v3900)
  t689 = (extract<31:0>(v4720) - 0x1)
  t690 = (v4722 & 0x1ffff)
  t691 = extract<31:24>(v4730)
  t692 = extract<23:16>(v4730)
  t693 = extract<15:8>(v4730)
  t694 = (extract<31:0>(v4712) >> 0xe)
  t695 = (v4745 & 0x1)
  t696 = (v4730 - v3278)
  t697 = (extract<31:0>(v4782) + 0x7fff)
  t698 = extract<63:56>(v4791)
  t699 = extract<55:48>(v4791)
  t700 = extract<47:40>(v4791)
  t701 = extract<39:32>(v4791)
  t702 = extract<31:24>(v4790)
  t703 = extract<23:16>(v4790)
  t704 = extract<15:8>(v4790)
  t705 = (v4790 >> 0xe)
  t706 = ((((v5377 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3519) ^ extract<7:0>(v3405)) & extract<7:0>(v3511)) ^ extract<7:0>(v3405)))) | (((v5350 == 1) ? 0x1 : 0x0) | 0x1))
  t707 = zext<?>(v5409)
  t708 = extract<63:56>((v4107 | v5381))
  t709 = extract<55:48>((v4107 | v5381))
  t710 = extract<47:40>((v4107 | v5381))
  t711 = extract<39:32>((v4107 | v5381))
  t712 = extract<31:24>((v4107 | v5381))
  t713 = extract<23:16>((v4107 | v5381))
  t714 = extract<15:8>((v4107 | v5381))
  t715 = (v4107 | v5381)
  t716 = extract<31:0>(v4839)
  t717 = (~(v4662) | 0x1)
  t718 = zext<?>(v5459)
  t719 = (v5460 & 0x1)
  t720 = extract<31:24>(v5463)
  t721 = extract<23:16>(v5463)
  t722 = extract<15:8>(v5463)
  t723 = extract<7:0>(v5463)
  t724 = (((v5434 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4753) & extract<7:0>(v4810)) ^ extract<7:0>(v4753))))
  t725 = zext<?>(v5478)
  t726 = (v5479 | v5463)
  t727 = (v5482 & v5410)
  t728 = extract<63:56>(v5765)
  t729 = extract<55:48>(v5765)
  t730 = extract<47:40>(v5765)
  t731 = extract<39:32>(v5765)
  t732 = extract<31:24>(v5765)
  t733 = extract<23:16>(v5765)
  t734 = extract<15:8>(v5765)
  t735 = extract<63:56>(v5780)
  t736 = extract<55:48>(v5780)
  t737 = extract<47:40>(v5780)
  t738 = extract<39:32>(v5780)
  t739 = extract<31:24>(v5780)
  t740 = extract<23:16>(v5780)
  t741 = extract<15:8>(v5780)
  t742 = (v5873 - v5880)
  t743 = (extract<31:0>(v5892) & extract<31:0>(v5822))
  t744 = extract<63:56>(v5895)
  t745 = extract<55:48>(v5895)
  t746 = extract<47:40>(v5895)
  t747 = extract<39:32>(v5895)
  t748 = extract<31:24>(v5894)
  t749 = extract<23:16>(v5894)
  t750 = extract<15:8>(v5894)
  t751 = (v6027 & extract<31:0>(v6025))
  t752 = zext<?>(v3595)
  t753 = (v6038 | v6030)
  t754 = (v6107 & extract<31:0>(v6105))
  t755 = ((extract<7:0>(v4753) & extract<7:0>(v4810)) ^ extract<7:0>(v4753))
  t756 = zext<?>(v6118)
  t757 = (v6119 | v6110)
  t758 = extract<63:56>(v6369)
  t759 = extract<55:48>(v6369)
  t760 = extract<47:40>(v6369)
  t761 = extract<39:32>(v6369)
  t762 = extract<31:24>(v6369)
  t763 = extract<23:16>(v6369)
  t764 = extract<15:8>(v6369)
  t765 = (v4790 << 0x11)
  t766 = (v6520 + v4730)
  t767 = extract<63:56>(v6543)
  t768 = extract<55:48>(v6543)
  t769 = extract<47:40>(v6543)
  t770 = extract<39:32>(v6543)
  t771 = extract<31:24>(v6543)
  t772 = extract<23:16>(v6543)
  t773 = extract<15:8>(v6543)
  t774 = extract<31:0>(v6569)
  t775 = (v6576 | 0xff)
  t776 = (0xff + extract<31:0>(v6569))
  t777 = (v6587 - v6579)
  t778 = extract<31:0>(v6562)
  t779 = (v6614 & 0xfffffff)
  t780 = (v6634 & 0xfffffff)
  t781 = (extract<31:0>(v6562) - 0x1)
  t782 = (v6645 & 0xfffffff)
  t783 = (v6637 - v6653)
  t784 = extract<31:0>((v6569 + v6797))
  t785 = (v6799 + 0xff)
  t786 = (v6596 - v6802)
  t787 = extract<31:0>(v2059)
  t788 = extract<63:56>(v6852)
  t789 = extract<55:48>(v6852)
  t790 = extract<47:40>(v6852)
  t791 = extract<39:32>(v6852)
  t792 = extract<31:24>(v6852)
  t793 = extract<23:16>(v6852)
  t794 = extract<15:8>(v6852)
  t795 = extract<63:56>(v6865)
  t796 = extract<55:48>(v6865)
  t797 = extract<47:40>(v6865)
  t798 = extract<39:32>(v6865)
  t799 = extract<31:24>(v6865)
  t800 = extract<23:16>(v6865)
  t801 = extract<15:8>(v6865)
  t802 = extract<63:56>(v6878)
  t803 = extract<55:48>(v6878)
  t804 = extract<47:40>(v6878)
  t805 = extract<39:32>(v6878)
  t806 = extract<31:24>(v6878)
  t807 = extract<23:16>(v6878)
  t808 = extract<15:8>(v6878)
  t809 = extract<7:0>(v2059)
  t810 = (v6579 + extract<31:0>(v6797))
  t811 = (v6802 - extract<31:0>(v6569))
  t812 = extract<63:56>(v6948)
  t813 = extract<55:48>(v6948)
  t814 = extract<47:40>(v6948)
  t815 = extract<39:32>(v6948)
  t816 = extract<31:24>(v6948)
  t817 = extract<23:16>(v6948)
  t818 = extract<15:8>(v6948)
  t819 = extract<63:56>(v6470)
  t820 = extract<55:48>(v6470)
  t821 = extract<47:40>(v6470)
  t822 = extract<39:32>(v6470)
  t823 = extract<31:24>(v6470)
  t824 = extract<23:16>(v6470)
  t825 = extract<15:8>(v6470)
  t826 = -(((((((~(v6791) & ~(v6795)) == 1) ? 0x1 : 0x0) & ((v6922 == 1) ? 0x1 : 0x0)) | (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0)) - zext<?>(v6942)))
  t827 = zext<?>(v6999)
  t828 = extract<63:56>(v7170)
  t829 = extract<55:48>(v7170)
  t830 = extract<47:40>(v7170)
  t831 = extract<39:32>(v7170)
  t832 = extract<31:24>(v7170)
  t833 = extract<23:16>(v7170)
  t834 = extract<15:8>(v7170)
  t835 = extract<63:56>(v7232)
  t836 = extract<55:48>(v7232)
  t837 = extract<47:40>(v7232)
  t838 = extract<39:32>(v7232)
  t839 = extract<31:24>(v7232)
  t840 = extract<23:16>(v7232)
  t841 = extract<15:8>(v7232)
  t842 = extract<63:56>(v7335)
  t843 = extract<55:48>(v7335)
  t844 = extract<47:40>(v7335)
  t845 = extract<39:32>(v7335)
  t846 = extract<31:24>(v7335)
  t847 = extract<23:16>(v7335)
  t848 = extract<15:8>(v7335)
  t849 = extract<63:56>(v7385)
  t850 = extract<55:48>(v7385)
  t851 = extract<47:40>(v7385)
  t852 = extract<39:32>(v7385)
  t853 = extract<31:24>(v7385)
  t854 = extract<23:16>(v7385)
  t855 = extract<15:8>(v7385)
  t856 = extract<63:56>(v7410)
  t857 = extract<55:48>(v7410)
  t858 = extract<47:40>(v7410)
  t859 = extract<39:32>(v7410)
  t860 = extract<31:24>(v7410)
  t861 = extract<23:16>(v7410)
  t862 = extract<15:8>(v7410)
  t863 = extract<63:56>(v7651)
  t864 = extract<55:48>(v7651)
  t865 = extract<47:40>(v7651)
  t866 = extract<39:32>(v7651)
  t867 = extract<31:24>(v7651)
  t868 = extract<23:16>(v7651)
  t869 = extract<15:8>(v7651)
  t870 = (extract<31:0>(v7670) << 0x11)
  t871 = (v7672 + v3427)
  t872 = extract<63:56>(v7882)
  t873 = extract<55:48>(v7882)
  t874 = extract<47:40>(v7882)
  t875 = extract<39:32>(v7882)
  t876 = extract<31:24>(v7882)
  t877 = extract<23:16>(v7882)
  t878 = extract<15:8>(v7882)
  t879 = (0x1 & v5463)
  t880 = extract<63:56>((v7232 + v7966))
  t881 = extract<55:48>((v7232 + v7966))
  t882 = extract<47:40>((v7232 + v7966))
  t883 = extract<39:32>((v7232 + v7966))
  t884 = extract<31:24>((v7232 + v7966))
  t885 = extract<23:16>((v7232 + v7966))
  t886 = extract<15:8>((v7232 + v7966))
  t887 = extract<63:56>(v7995)
  t888 = extract<55:48>(v7995)
  t889 = extract<47:40>(v7995)
  t890 = extract<39:32>(v7995)
  t891 = extract<31:24>(v7995)
  t892 = extract<23:16>(v7995)
  t893 = extract<15:8>(v7995)
  t894 = extract<63:56>(v8014)
  t895 = extract<55:48>(v8014)
  t896 = extract<47:40>(v8014)
  t897 = extract<39:32>(v8014)
  t898 = extract<31:24>(v8014)
  t899 = extract<23:16>(v8014)
  t900 = extract<15:8>(v8014)
  t901 = extract<63:56>(v8330)
  t902 = extract<55:48>(v8330)
  t903 = extract<47:40>(v8330)
  t904 = extract<39:32>(v8330)
  t905 = extract<31:24>(v8330)
  t906 = extract<23:16>(v8330)
  t907 = extract<15:8>(v8330)
  t908 = extract<63:56>(v8549)
  t909 = extract<55:48>(v8549)
  t910 = extract<47:40>(v8549)
  t911 = extract<39:32>(v8549)
  t912 = extract<31:24>(v8549)
  t913 = extract<23:16>(v8549)
  t914 = extract<15:8>(v8549)
  t915 = extract<63:56>(v8720)
  t916 = extract<55:48>(v8720)
  t917 = extract<47:40>(v8720)
  t918 = extract<39:32>(v8720)
  t919 = extract<31:24>(v8720)
  t920 = extract<23:16>(v8720)
  t921 = extract<15:8>(v8720)
  t922 = extract<63:56>(v8724)
  t923 = extract<55:48>(v8724)
  t924 = extract<47:40>(v8724)
  t925 = extract<39:32>(v8724)
  t926 = extract<31:24>(v8724)
  t927 = extract<23:16>(v8724)
  t928 = extract<15:8>(v8724)
  t929 = extract<63:56>(v8740)
  t930 = extract<55:48>(v8740)
  t931 = extract<47:40>(v8740)
  t932 = extract<39:32>(v8740)
  t933 = extract<31:24>(v8740)
  t934 = extract<23:16>(v8740)
  t935 = extract<15:8>(v8740)
  t936 = extract<63:56>(v8698)
  t937 = extract<55:48>(v8698)
  t938 = extract<47:40>(v8698)
  t939 = extract<39:32>(v8698)
  t940 = extract<31:24>(v8698)
  t941 = extract<23:16>(v8698)
  t942 = extract<15:8>(v8698)
  t943 = extract<63:56>(v8732)
  t944 = extract<55:48>(v8732)
  t945 = extract<47:40>(v8732)
  t946 = extract<39:32>(v8732)
  t947 = extract<31:24>(v8732)
  t948 = extract<23:16>(v8732)
  t949 = extract<15:8>(v8732)
  t950 = extract<63:56>(v8879)
  t951 = extract<55:48>(v8879)
  t952 = extract<47:40>(v8879)
  t953 = extract<39:32>(v8879)
  t954 = extract<31:24>(v8879)
  t955 = extract<23:16>(v8879)
  t956 = extract<15:8>(v8879)
  t957 = extract<63:56>(v8844)
  t958 = extract<55:48>(v8844)
  t959 = extract<47:40>(v8844)
  t960 = extract<39:32>(v8844)
  t961 = extract<31:24>(v8844)
  t962 = extract<23:16>(v8844)
  t963 = extract<15:8>(v8844)
  t964 = (v9117 & v9102)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180170e57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180acc61e: mov rbp, rsp
    rbp = v2770;

    // 0x180acc628: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x180acc62d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180acc63f: imul rax, r10
    rax = t1;

    // 0x180acc651: mov rsi, rax
    rsi = v2798;

    // 0x180acc654: sub rsi, rdx
    rsi = t2;

    // 0x180acc6a5: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180acc6be: imul rcx, rax
    rcx = t3;

    // 0x180acc6cc: mov rax, rcx
    rax = v2936;

    // 0x180acc6cf: mov r9, rcx
    r9 = v2936;

    // 0x180acc6d2: xor rax, rsi
    rax = t4;

    // 0x180acc6d5: imul rax, rsi
    rax = t5;

    // 0x180acc6d9: mov rcx, rax
    rcx = v2953;

    // 0x180acc6dc: shr rcx, 0x3c
    rcx = t6;

    // 0x180acc6e0: mov rdx, rax
    rdx = v2953;

    // 0x180acc6e3: shr rdx, 0x20
    rdx = t7;

    // 0x180acc6e7: shr rdx, cl
    rdx = t8;

    // 0x180acc6ea: xor rdx, rax
    rdx = t9;

    // 0x180acc6f7: mov r8, r9
    r8 = v2944;

    // 0x180acc6fa: xor r8, rdi
    r8 = t10;

    // 0x180acc6fd: imul r8, rdi
    r8 = t11;

    // 0x180acc701: mov rcx, r8
    rcx = v3000;

    // 0x180acc704: shr rcx, 0x3c
    rcx = t12;

    // 0x180acc708: mov rax, r8
    rax = v3000;

    // 0x180acc70b: shr rax, 0x20
    rax = t13;

    // 0x180acc70f: shr rax, cl
    rax = t14;

    // 0x180acc712: imul rdx, rsi
    rdx = t15;

    // 0x180acc716: xor rax, r8
    rax = t16;

    // 0x180acc719: imul rax, rdi
    rax = t17;

    // 0x180acc71d: xor rdx, rax
    rdx = t18;

    // 0x180acc72a: mov rdi, r9
    rdi = v2944;

    // 0x180acc72d: xor rdi, rsi
    rdi = t19;

    // 0x180acc730: imul rdi, rsi
    rdi = t20;

    // 0x180acc734: mov rcx, rdi
    rcx = v3062;

    // 0x180acc737: shr rcx, 0x3c
    rcx = t21;

    // 0x180acc73b: mov r8, rdi
    r8 = v3062;

    // 0x180acc73e: shr r8, 0x20
    r8 = t22;

    // 0x180acc742: shr r8, cl
    r8 = t23;

    // 0x180acc74f: xor rcx, rdx
    rcx = t24;

    // 0x180acc759: xor r8, rdi
    r8 = t25;

    // 0x180acc75c: imul r8, rsi
    r8 = t26;

    // 0x180acc760: xor r8, rax
    r8 = t27;

    // 0x180acc76d: xor rcx, r8
    rcx = t28;

    // 0x180acc77e: mov rsi, r9
    rsi = v2944;

    // 0x180acc781: xor rsi, rdx
    rsi = t29;

    // 0x180acc784: imul rsi, rdx
    rsi = t30;

    // 0x180acc788: mov rcx, rsi
    rcx = v3160;

    // 0x180acc78b: shr rcx, 0x3c
    rcx = t31;

    // 0x180acc78f: mov rdi, rsi
    rdi = v3160;

    // 0x180acc792: shr rdi, 0x20
    rdi = t32;

    // 0x180acc796: shr rdi, cl
    rdi = t33;

    // 0x180acc799: xor rdi, rsi
    rdi = t34;

    // 0x180acc79c: imul rdi, rdx
    rdi = t35;

    // 0x180acc7a0: xor rdi, rax
    rdi = t36;

    // 0x180acc7ad: xor rax, rdi
    rax = t37;

    // 0x180acc7b4: mov rsi, r10
    rsi = v2792;

    // 0x180acc7b7: mov edx, esi
    rdx = t38;

    // 0x180acc7b9: shr edx, 0x11
    rdx = t39;

    // 0x180acc7bc: mov eax, r9d
    rax = t40;

    // 0x180acc7bf: shr eax, 0x11
    rax = t41;

    // 0x180acc7c2: mov rdi, rax
    rdi = v3244;

    // 0x180acc7c5: mov eax, esi
    rax = t42;

    // 0x180acc7c7: neg eax
    rax = t43;

    // 0x180acc7cf: and eax, r11d
    rax = t44;

    // 0x180acc7d2: mov ebx, r9d
    rbx = t45;

    // 0x180acc7d5: and ebx, r11d
    rbx = t46;

    // 0x180acc7db: mov ecx, r9d
    rcx = t47;

    // 0x180acc7de: mov r10, r9
    r10 = v2944;

    // 0x180acc7e1: sub ecx, esi
    rcx = t48;

    // 0x180acc7e7: and ecx, r11d
    rcx = t49;

    // 0x180acc7ed: sbb dx, -1
    rdx = t50;

    // 0x180acc7f3: mov r8, rdi
    r8 = v3251;

    // 0x180acc7f6: mov eax, r8d
    rax = t41;

    // 0x180acc7f9: adc ax, 0
    rax = t51;

    // 0x180acc7fd: sub eax, edx
    rax = t52;

    // 0x180acc804: sete dl
    rdx = t53;

    // 0x180acc807: add edx, eax
    rdx = t54;

    // 0x180acc809: shr edx, 0xe
    rdx = t55;

    // 0x180acc80c: and edx, 1
    rdx = t56;

    // 0x180acc80f: mov edi, esi
    rdi = t57;

    // 0x180acc811: shr edi, 0x1f
    rdi = t58;

    // 0x180acc814: lea esi, [r9 + 1]
    rsi = t59;

    // 0x180acc818: and esi, r11d
    rsi = t60;

    // 0x180acc824: mov esi, r8d
    rsi = t41;

    // 0x180acc827: mov r11, r8
    r11 = v3350;

    // 0x180acc82e: adc si, 0
    rsi = t61;

    // 0x180acc839: shl eax, 0x11
    rax = t62;

    // 0x180acc83c: or eax, ecx
    rax = t63;

    // 0x180acc83e: mov ecx, esi
    rcx = t64;

    // 0x180acc840: shr ecx, 0xe
    rcx = t65;

    // 0x180acc843: xor edi, ecx
    rdi = t66;

    // 0x180acc845: and ecx, 1
    rcx = t67;

    // 0x180acc848: xor cl, dl
    rcx = t68;

    // 0x180acc84a: mov ebx, ecx
    rbx = t69;

    // 0x180acc856: mov r9, rax
    r9 = v3493;

    // 0x180acc859: xor r9, r8
    r9 = t70;

    // 0x180acc85c: imul r9, r8
    r9 = t71;

    // 0x180acc860: mov rcx, r9
    rcx = v3548;

    // 0x180acc863: shr rcx, 0x3c
    rcx = t72;

    // 0x180acc867: mov rsi, r9
    rsi = v3548;

    // 0x180acc86a: shr rsi, 0x20
    rsi = t73;

    // 0x180acc86e: shr rsi, cl
    rsi = t74;

    // 0x180acc871: and bl, dil
    rbx = t75;

    // 0x180acc874: xor bl, dl
    rbx = t76;

    // 0x180acc879: xor rsi, r9
    rsi = t77;

    // 0x180acc87c: imul rsi, r8
    rsi = t78;

    // 0x180acc88a: mov r8, rax
    r8 = v3493;

    // 0x180acc88d: xor r8, rdi
    r8 = t79;

    // 0x180acc890: imul r8, rdi
    r8 = t80;

    // 0x180acc894: mov rcx, r8
    rcx = v3620;

    // 0x180acc897: shr rcx, 0x3c
    rcx = t81;

    // 0x180acc89b: mov rdx, r8
    rdx = v3620;

    // 0x180acc89e: shr rdx, 0x20
    rdx = t82;

    // 0x180acc8a2: shr rdx, cl
    rdx = t83;

    // 0x180acc8a5: xor rdx, r8
    rdx = t84;

    // 0x180acc8a8: imul rdx, rdi
    rdx = t85;

    // 0x180acc8ac: xor rdx, rsi
    rdx = t86;

    // 0x180acc8b9: mov r9, rax
    r9 = v3493;

    // 0x180acc8bc: xor r9, r8
    r9 = t87;

    // 0x180acc8bf: imul r9, r8
    r9 = t88;

    // 0x180acc8c3: mov rcx, r9
    rcx = v3678;

    // 0x180acc8c6: shr rcx, 0x3c
    rcx = t89;

    // 0x180acc8ca: mov rdi, r9
    rdi = v3678;

    // 0x180acc8cd: shr rdi, 0x20
    rdi = t90;

    // 0x180acc8d1: shr rdi, cl
    rdi = t91;

    // 0x180acc8de: xor rcx, rdx
    rcx = t92;

    // 0x180acc8e8: xor rdi, r9
    rdi = t93;

    // 0x180acc8eb: imul rdi, r8
    rdi = t94;

    // 0x180acc8ef: xor rdi, rsi
    rdi = t95;

    // 0x180acc8fc: xor rax, r8
    rax = t96;

    // 0x180acc8ff: imul rax, r8
    rax = t97;

    // 0x180acc903: mov rcx, rax
    rcx = v3754;

    // 0x180acc906: shr rcx, 0x3c
    rcx = t98;

    // 0x180acc90a: mov rdx, rax
    rdx = v3754;

    // 0x180acc90d: shr rdx, 0x20
    rdx = t99;

    // 0x180acc911: shr rdx, cl
    rdx = t100;

    // 0x180acc91e: xor rcx, rdi
    rcx = t101;

    // 0x180acc925: xor rdx, rax
    rdx = t102;

    // 0x180acc928: imul rdx, r8
    rdx = t103;

    // 0x180acc92c: xor rdx, rsi
    rdx = t104;

    // 0x180acc92f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180acc949: mov eax, r10d
    rax = t105;

    // 0x180acc94c: neg eax
    rax = t106;

    // 0x180acc953: and eax, edi
    rax = t107;

    // 0x180acc959: mov r8, r12
    r8 = v2673;

    // 0x180acc95f: sub r12d, r10d
    r12 = t108;

    // 0x180acc962: mov esi, r12d
    rsi = t108;

    // 0x180acc965: and esi, edi
    rsi = t109;

    // 0x180acc96e: seta dil
    rdi = t110;

    // 0x180acc979: mov eax, r11d
    rax = t41;

    // 0x180acc97c: sbb ax, -1
    rax = t111;

    // 0x180acc980: sub r14d, eax
    r14 = t112;

    // 0x180acc983: lea r10d, [r14 + rdi]
    r10 = t113;

    // 0x180acc987: shl r10d, 0x11
    r10 = t114;

    // 0x180acc98b: or r10d, esi
    r10 = t115;

    // 0x180acc998: mov rsi, r10
    rsi = v3982;

    // 0x180acc99b: xor rsi, rax
    rsi = t116;

    // 0x180acc99e: imul rsi, rax
    rsi = t117;

    // 0x180acc9a2: mov rcx, rsi
    rcx = v4000;

    // 0x180acc9a5: shr rcx, 0x3c
    rcx = t118;

    // 0x180acc9a9: mov r15, rsi
    r15 = v4000;

    // 0x180acc9ac: shr r15, 0x20
    r15 = t119;

    // 0x180acc9b0: shr r15, cl
    r15 = t120;

    // 0x180acc9bd: mov r11, r10
    r11 = v3982;

    // 0x180acc9c0: xor r11, rdi
    r11 = t121;

    // 0x180acc9c3: imul r11, rdi
    r11 = t122;

    // 0x180acc9c7: mov rcx, r11
    rcx = v4040;

    // 0x180acc9ca: shr rcx, 0x3c
    rcx = t123;

    // 0x180acc9ce: mov rbx, r11
    rbx = v4040;

    // 0x180acc9d1: shr rbx, 0x20
    rbx = t124;

    // 0x180acc9d5: shr rbx, cl
    rbx = t125;

    // 0x180acc9d8: xor r15, rsi
    r15 = t126;

    // 0x180acc9db: imul r15, rax
    r15 = t127;

    // 0x180acc9df: xor rbx, r11
    rbx = t128;

    // 0x180acc9e2: imul rbx, rdi
    rbx = t129;

    // 0x180acc9e6: xor rbx, r15
    rbx = t130;

    // 0x180acc9f5: xor rcx, rbx
    rcx = t131;

    // 0x180acc9fc: sete al
    rax = t132;

    // 0x180acca11: xor rcx, rdx
    rcx = t133;

    // 0x180acca18: sete al
    rax = t134;

    // 0x180acca42: mov rdx, qword ptr [r8 + 0x38]
    rdx = v2050;

    // 0x180acca5b: imul rbx, rdx
    rbx = t135;

    // 0x180acca5f: mov r9, qword ptr [r8 + 0xf0]
    r9 = v2247;

    // 0x180acca66: imul rax, r9
    rax = t136;

    // 0x180acca74: mov rdx, rbx
    rdx = v4217;

    // 0x180acca77: and rdx, rcx
    rdx = t137;

    // 0x180acca7a: mov rsi, rax
    rsi = v4223;

    // 0x180acca7d: add rax, rbx
    rax = t138;

    // 0x180acca80: and rax, rcx
    rax = t139;

    // 0x180acca83: mov rcx, rbx
    rcx = v4217;

    // 0x180acca86: shr rcx, 0x27
    rcx = t140;

    // 0x180acca8a: shr rsi, 0x27
    rsi = t141;

    // 0x180acca91: adc esi, ecx
    rsi = t142;

    // 0x180acca93: mov ecx, esi
    rcx = t142;

    // 0x180acca95: shr ecx, 0x18
    rcx = t143;

    // 0x180acca98: and ecx, 1
    rcx = t144;

    // 0x180acca9b: shr r9, 0x3f
    r9 = t145;

    // 0x180acca9f: shr rbx, 0x3f
    rbx = t146;

    // 0x180accaa3: xor r9d, ebx
    r9 = t147;

    // 0x180accaa6: mov edi, ebx
    rdi = t148;

    // 0x180accaa8: xor dil, cl
    rdi = t149;

    // 0x180accaab: and dil, r9b
    rdi = t150;

    // 0x180accaae: xor dil, cl
    rdi = t151;

    // 0x180accab1: shl rsi, 0x27
    rsi = t152;

    // 0x180accab5: or rsi, rax
    rsi = t153;

    // 0x180accac2: mov rdx, rsi
    rdx = v4359;

    // 0x180accac5: xor rdx, r11
    rdx = t154;

    // 0x180accac8: imul rdx, r11
    rdx = t155;

    // 0x180accacc: mov rcx, rdx
    rcx = v4377;

    // 0x180accacf: shr rcx, 0x3c
    rcx = t156;

    // 0x180accad3: mov rax, rdx
    rax = v4377;

    // 0x180accad6: shr rax, 0x20
    rax = t157;

    // 0x180accada: shr rax, cl
    rax = t158;

    // 0x180accadd: xor rax, rdx
    rax = t159;

    // 0x180accaea: mov r13, rsi
    r13 = v4359;

    // 0x180accaed: xor r13, r8
    r13 = t160;

    // 0x180accaf0: imul r13, r8
    r13 = t161;

    // 0x180accaf4: mov rcx, r13
    rcx = v4424;

    // 0x180accaf7: shr rcx, 0x3c
    rcx = t162;

    // 0x180accafb: mov rdx, r13
    rdx = v4424;

    // 0x180accafe: shr rdx, 0x20
    rdx = t163;

    // 0x180accb02: shr rdx, cl
    rdx = t164;

    // 0x180accb05: imul rax, r11
    rax = t165;

    // 0x180accb09: xor rdx, r13
    rdx = t166;

    // 0x180accb0c: imul rdx, r8
    rdx = t167;

    // 0x180accb10: xor rax, rdx
    rax = t168;

    // 0x180accb1d: mov r11, rsi
    r11 = v4359;

    // 0x180accb20: xor r11, r8
    r11 = t169;

    // 0x180accb23: imul r11, r8
    r11 = t170;

    // 0x180accb27: mov rcx, r11
    rcx = v4486;

    // 0x180accb2a: shr rcx, 0x3c
    rcx = t171;

    // 0x180accb2e: mov r13, r11
    r13 = v4486;

    // 0x180accb31: shr r13, 0x20
    r13 = t172;

    // 0x180accb35: shr r13, cl
    r13 = t173;

    // 0x180accb42: xor rcx, rax
    rcx = t174;

    // 0x180accb45: xor r13, r11
    r13 = t175;

    // 0x180accb48: imul r13, r8
    r13 = t176;

    // 0x180accb4c: xor r13, rdx
    r13 = t177;

    // 0x180accb59: xor rax, r13
    rax = t178;

    // 0x180accb5c: or rax, rcx
    rax = t179;

    // 0x180accb69: xor rsi, r8
    rsi = t180;

    // 0x180accb6c: imul rsi, r8
    rsi = t181;

    // 0x180accb70: mov rcx, rsi
    rcx = v4567;

    // 0x180accb73: shr rcx, 0x3c
    rcx = t182;

    // 0x180accb77: mov r11, rsi
    r11 = v4567;

    // 0x180accb7a: shr r11, 0x20
    r11 = t183;

    // 0x180accb7e: shr r11, cl
    r11 = t184;

    // 0x180accb81: xor r11, rsi
    r11 = t185;

    // 0x180accb84: imul r11, r8
    r11 = t186;

    // 0x180accb88: xor r11, rdx
    r11 = t187;

    // 0x180accb95: xor rcx, r11
    rcx = t188;

    // 0x180accb98: or rcx, rax
    rcx = t189;

    // 0x180accb9b: not dil
    rdi = t190;

    // 0x180accb9e: setne al
    rax = t191;

    // 0x180accba1: and al, dil
    rax = t192;

    // 0x180accba4: xor bl, al
    rbx = t193;

    // 0x180accba6: and bl, r9b
    rbx = t194;

    // 0x180accba9: xor bl, al
    rbx = t195;

    // 0x180accbab: movzx ebx, bl
    rbx = t196;

    // 0x180accbae: mov eax, ebx
    rax = t196;

    // 0x180accbb7: inc r12d
    r12 = t197;

    // 0x180accbbf: and r12d, ecx
    r12 = t198;

    // 0x180accbc6: adc r14w, word ptr [rbp - 0x50]
    r14 = t199;

    // 0x180accbcb: mov rax, qword ptr [rbp - 0xa0]
    rax = v3296;

    // 0x180accbd2: dec eax
    rax = t200;

    // 0x180accbd4: and eax, ecx
    rax = t201;

    // 0x180accbdc: shr r14d, 0xe
    r14 = t202;

    // 0x180accbe0: and r14d, 1
    r14 = t203;

    // 0x180accbe4: mov r8, qword ptr [rbp - 0x20]
    r8 = v3821;

    // 0x180accbf2: mov rax, qword ptr [rbp - 8]
    rax = v3350;

    // 0x180accbf6: adc ax, 0
    rax = t204;

    // 0x180accbfa: add eax, 0x7fff
    rax = t205;

    // 0x180accc03: shr eax, 0xe
    rax = t206;

    // 0x180accc06: xor eax, r11d
    rax = t206;

    // 0x180accc09: xor r11b, r14b
    r11 = t207;

    // 0x180accc0c: and r11b, al
    r11 = t208;

    // 0x180accc0f: xor r11b, r14b
    r11 = t209;

    // 0x180accc1c: mov rdx, r10
    rdx = v3982;

    // 0x180accc1f: xor rdx, rax
    rdx = t210;

    // 0x180accc22: imul rdx, rax
    rdx = t211;

    // 0x180accc26: mov rcx, rdx
    rcx = v4857;

    // 0x180accc29: shr rcx, 0x3c
    rcx = t212;

    // 0x180accc2d: mov rsi, rdx
    rsi = v4857;

    // 0x180accc30: shr rsi, 0x20
    rsi = t213;

    // 0x180accc34: shr rsi, cl
    rsi = t214;

    // 0x180accc37: xor rsi, rdx
    rsi = t215;

    // 0x180accc3a: imul rsi, rax
    rsi = t216;

    // 0x180accc3e: xor rsi, r15
    rsi = t217;

    // 0x180accc4b: xor rdx, rsi
    rdx = t218;

    // 0x180accc58: xor r10, rax
    r10 = t219;

    // 0x180accc5b: imul r10, rax
    r10 = t220;

    // 0x180accc5f: mov rcx, r10
    rcx = v4922;

    // 0x180accc62: shr rcx, 0x3c
    rcx = t221;

    // 0x180accc66: mov rdi, r10
    rdi = v4922;

    // 0x180accc69: shr rdi, 0x20
    rdi = t222;

    // 0x180accc6d: shr rdi, cl
    rdi = t223;

    // 0x180accc70: xor rdi, r10
    rdi = t224;

    // 0x180accc73: imul rdi, rax
    rdi = t225;

    // 0x180accc77: xor rdi, r15
    rdi = t226;

    // 0x180accc84: xor rsi, rdi
    rsi = t227;

    // 0x180accc91: mov r14, r8
    r14 = v4761;

    // 0x180accc94: xor r8, rdi
    r8 = v4978;

    // 0x180accc9b: mov rcx, r8
    rcx = v4989;

    // 0x180accca2: mov rax, r8
    rax = v4989;

    // 0x180acccb6: mov r10, r14
    r10 = v4980;

    // 0x180acccb9: mov r15, r14
    r15 = v4980;

    // 0x180acccbc: xor r10, r9
    r10 = v5018;

    // 0x180acccc3: mov rcx, r10
    rcx = v5031;

    // 0x180acccca: mov r14, r10
    r14 = v5031;

    // 0x180acccfc: mov r9, r15
    r9 = v5022;

    // 0x180acccff: xor r9, rdi
    r9 = v5098;

    // 0x180accd06: mov rcx, r9
    rcx = v5109;

    // 0x180accd0d: mov r10, r9
    r10 = v5109;

    // 0x180accd21: mov r13, rax
    r13 = v5067;

    // 0x180accd38: mov r12, qword ptr [rbp - 0x48]
    r12 = v2794;

    // 0x180accd3f: mov rax, qword ptr [rbp - 0x30]
    rax = v2842;

    // 0x180accd57: mov r10, r15
    r10 = v5022;

    // 0x180accd5a: xor r10, r9
    r10 = v5200;

    // 0x180accd61: mov rcx, r10
    rcx = v5211;

    // 0x180accd68: mov r14, r10
    r14 = v5211;

    // 0x180accd6f: shr r14, cl
    r14 = v5226;

    // 0x180accda6: mov rdi, rax
    rdi = v5281;

    // 0x180accda9: or rdi, rcx
    rdi = v5299;

    // 0x180accdac: mov r9, rdi
    r9 = v5314;

    // 0x180accdb3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3209;

    // 0x180accdb7: or rcx, qword ptr [rbp - 0x40]
    rcx = t228;

    // 0x180accdbb: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3093;

    // 0x180accdc2: or rcx, r13
    rcx = t229;

    // 0x180accdc5: sete cl
    rcx = t230;

    // 0x180accdcf: or cl, r8b
    rcx = t231;

    // 0x180accdd2: mov rax, qword ptr [rbp - 0x78]
    rax = v4143;

    // 0x180accdd6: or rax, qword ptr [rbp - 0x88]
    rax = t232;

    // 0x180accddd: or rax, qword ptr [rbp - 0x80]
    rax = t233;

    // 0x180accde1: setne dil
    rdi = t234;

    // 0x180accde5: or rsi, rdx
    rsi = t235;

    // 0x180accde8: mov eax, dword ptr [rbp - 0x38]
    rax = t236;

    // 0x180accdeb: mov edx, eax
    rdx = t236;

    // 0x180accded: not dl
    rdx = t237;

    // 0x180accdef: and dil, dl
    rdi = t238;

    // 0x180accdf2: or dil, cl
    rdi = t239;

    // 0x180accdf5: movzx ecx, dil
    rcx = t240;

    // 0x180accdf9: or ecx, dword ptr [rbp - 0x68]
    rcx = t240;

    // 0x180acce00: mov edx, r11d
    rdx = t241;

    // 0x180acce03: not dl
    rdx = t242;

    // 0x180acce05: setne dil
    rdi = t243;

    // 0x180acce09: and dil, dl
    rdi = t244;

    // 0x180acce0c: not bl
    rbx = t245;

    // 0x180acce0e: or bl, r8b
    rbx = t246;

    // 0x180acce11: movzx ebx, bl
    rbx = t247;

    // 0x180acce14: and ebx, 1
    rbx = t248;

    // 0x180acce1d: movzx edx, dil
    rdx = t249;

    // 0x180acce21: or edx, ebx
    rdx = t250;

    // 0x180acce23: and edx, ecx
    rdx = t251;

    // 0x180acce25: or rdx, r9
    rdx = v5491;

    // 0x180acce32: imul rcx, rdx
    rcx = t252;

    // 0x180acce40: add rdx, rcx
    rdx = t253;

    // 0x180acce43: mov r15, rdx
    r15 = v5513;

    // 0x180acce46: mov rax, qword ptr [rbp - 0xa8]
    rax = v3885;

    // 0x180acce4d: mov rdx, qword ptr [rax + 0x120]
    rdx = v2058;

    // 0x180acce5e: mov rdi, rdx
    rdi = v5525;

    // 0x180acce61: xor rdi, r8
    rdi = t254;

    // 0x180acce64: imul rdi, r8
    rdi = t255;

    // 0x180acce68: mov rcx, rdi
    rcx = v5538;

    // 0x180acce6b: shr rcx, 0x3c
    rcx = t256;

    // 0x180acce6f: mov r9, rdi
    r9 = v5538;

    // 0x180acce72: shr r9, 0x20
    r9 = t257;

    // 0x180acce76: shr r9, cl
    r9 = t258;

    // 0x180acce79: xor r9, rdi
    r9 = t259;

    // 0x180acce7c: mov r14, r9
    r14 = v5567;

    // 0x180acce89: mov r10, rdx
    r10 = v5525;

    // 0x180acce8c: xor r10, r9
    r10 = t260;

    // 0x180acce8f: imul r10, r9
    r10 = t261;

    // 0x180acce93: mov rcx, r10
    rcx = v5587;

    // 0x180acce96: shr rcx, 0x3c
    rcx = t262;

    // 0x180acce9a: mov rdi, r10
    rdi = v5587;

    // 0x180acce9d: shr rdi, 0x20
    rdi = t263;

    // 0x180accea1: shr rdi, cl
    rdi = t264;

    // 0x180accea4: imul r14, r8
    r14 = t265;

    // 0x180accea8: xor rdi, r10
    rdi = t266;

    // 0x180acceab: imul rdi, r9
    rdi = t267;

    // 0x180acceb9: mov r9, rdx
    r9 = v5525;

    // 0x180accebc: xor r9, r8
    r9 = t268;

    // 0x180accebf: imul r9, r8
    r9 = t269;

    // 0x180accec3: mov rcx, r9
    rcx = v5642;

    // 0x180accec6: shr rcx, 0x3c
    rcx = t270;

    // 0x180acceca: mov r10, r9
    r10 = v5642;

    // 0x180accecd: shr r10, 0x20
    r10 = t271;

    // 0x180acced1: shr r10, cl
    r10 = t272;

    // 0x180acced4: xor r10, r9
    r10 = t273;

    // 0x180acced7: imul r10, r8
    r10 = t274;

    // 0x180accedb: xor r10, rdi
    r10 = t275;

    // 0x180accee8: xor r9, r10
    r9 = t276;

    // 0x180accef5: mov r10, rdx
    r10 = v5525;

    // 0x180accef8: xor r10, r8
    r10 = t277;

    // 0x180accefb: imul r10, r8
    r10 = t278;

    // 0x180acceff: mov rcx, r10
    rcx = v5709;

    // 0x180accf02: shr rcx, 0x3c
    rcx = t279;

    // 0x180accf06: mov rbx, r10
    rbx = v5709;

    // 0x180accf09: shr rbx, 0x20
    rbx = t280;

    // 0x180accf0d: shr rbx, cl
    rbx = t281;

    // 0x180accf10: xor rbx, r10
    rbx = t282;

    // 0x180accf13: imul rbx, r8
    rbx = t283;

    // 0x180accf17: xor rbx, rdi
    rbx = t284;

    // 0x180accf24: xor rcx, rbx
    rcx = t285;

    // 0x180accf27: imul r15, qword ptr [rax + 0xb8]
    r15 = t286;

    // 0x180accf36: xor r14, rdi
    r14 = t287;

    // 0x180accf47: add r8, r14
    r8 = t288;

    // 0x180accf4c: or rcx, r9
    rcx = t289;

    // 0x180accf4f: sete bl
    rbx = t290;

    // 0x180accf5c: xor rdx, r9
    rdx = t291;

    // 0x180accf5f: imul rdx, r9
    rdx = t292;

    // 0x180accf63: mov rcx, rdx
    rcx = v5833;

    // 0x180accf66: shr rcx, 0x3c
    rcx = t293;

    // 0x180accf6a: mov r10, rdx
    r10 = v5833;

    // 0x180accf6d: shr r10, 0x20
    r10 = t294;

    // 0x180accf71: shr r10, cl
    r10 = t295;

    // 0x180accf74: xor r10, rdx
    r10 = t296;

    // 0x180accf77: imul r10, r9
    r10 = t297;

    // 0x180accf7b: xor r10, rdi
    r10 = t298;

    // 0x180accf90: sete al
    rax = t299;

    // 0x180accf93: and eax, ebx
    rax = t300;

    // 0x180accf99: imul r8, rax
    r8 = t301;

    // 0x180accfbc: mov rdx, r12
    rdx = v5948;

    // 0x180accfbf: sub rdx, r8
    rdx = t302;

    // 0x180accfc6: add rdx, r8
    rdx = v5913;

    // 0x180accfc9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3131;

    // 0x180accfcd: or rcx, r13
    rcx = t303;

    // 0x180accfda: mov rdi, r13
    rdi = v5981;

    // 0x180accfdd: sub rdi, rdx
    rdi = t304;

    // 0x180accfe0: or rcx, qword ptr [rbp - 0x10]
    rcx = t305;

    // 0x180accfe4: setne cl
    rcx = t306;

    // 0x180accfeb: mov rax, qword ptr [rbp - 0x80]
    rax = v3785;

    // 0x180accfef: or rax, qword ptr [rbp - 0x88]
    rax = t307;

    // 0x180accff6: sete cl
    rcx = t308;

    // 0x180accff9: mov eax, dword ptr [rbp - 0xc0]
    rax = t309;

    // 0x180accfff: and eax, ecx
    rax = t310;

    // 0x180acd001: movzx ecx, byte ptr [rbp - 0x38]
    rcx = t311;

    // 0x180acd005: or ecx, eax
    rcx = t312;

    // 0x180acd010: mov r14, rax
    r14 = v6051;

    // 0x180acd017: lea rcx, [rdx + rdi]
    rcx = v5964;

    // 0x180acd01b: sub r12, rcx
    r12 = t313;

    // 0x180acd01e: mov r9, qword ptr [rbp - 0x68]
    r9 = v4668;

    // 0x180acd02b: sete bl
    rbx = t314;

    // 0x180acd02e: mov eax, dword ptr [rbp - 0xc8]
    rax = t315;

    // 0x180acd034: and eax, ebx
    rax = t316;

    // 0x180acd036: movzx esi, r11b
    rsi = t317;

    // 0x180acd03a: or esi, eax
    rsi = t318;

    // 0x180acd03f: add rcx, r12
    rcx = v6075;

    // 0x180acd042: sub r13, rcx
    r13 = t319;

    // 0x180acd049: mov rbx, rsi
    rbx = v6130;

    // 0x180acd050: add rcx, r13
    rcx = v6137;

    // 0x180acd05d: sub rsi, rcx
    rsi = t320;

    // 0x180acd06a: mov r10, qword ptr [rbp - 0x20]
    r10 = v3821;

    // 0x180acd06e: xor r10, r8
    r10 = v6188;

    // 0x180acd075: mov rcx, r10
    rcx = v6199;

    // 0x180acd07c: mov r11, r10
    r11 = v6199;

    // 0x180acd099: sub r11, rdx
    r11 = t321;

    // 0x180acd09c: sub r11, rdi
    r11 = v6250;

    // 0x180acd09f: sub r11, r12
    r11 = v6258;

    // 0x180acd0a2: sub r11, r13
    r11 = v6266;

    // 0x180acd0a5: sub r11, rsi
    r11 = v6274;

    // 0x180acd0b2: add rax, r11
    rax = t322;

    // 0x180acd0b5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3885;

    // 0x180acd0bc: mov rcx, qword ptr [rcx]
    rcx = v2710;

    // 0x180acd0c6: add rdx, rcx
    rdx = t323;

    // 0x180acd0c9: add rdx, rdi
    rdx = v6315;

    // 0x180acd0cc: add rdx, r12
    rdx = v6323;

    // 0x180acd0cf: add rdx, r13
    rdx = v6331;

    // 0x180acd0d2: add rdx, rsi
    rdx = v6339;

    // 0x180acd0df: add rcx, rdx
    rcx = t324;

    // 0x180acd0e7: add rcx, rax
    rcx = v6357;

    // 0x180acd0ee: mov rax, r14
    rax = v6062;

    // 0x180acd0f1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5930;

    // 0x180acd0f5: or rax, rdx
    rax = v6390;

    // 0x180acd0f8: or rax, r9
    rax = v6085;

    // 0x180acd0fb: or rax, rbx
    rax = v6157;

    // 0x180acd105: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4200;

    // 0x180acd11e: add rcx, rdi
    rcx = v6424;

    // 0x180acd121: mov rsi, rcx
    rsi = v6436;

    // 0x180acd12e: imul rcx, rdi
    rcx = t325;

    // 0x180acd140: add r12, rcx
    r12 = v6448;

    // 0x180acd148: add r12, rsi
    r12 = v6444;

    // 0x180acd159: mov r13, qword ptr [rbp - 0x60]
    r13 = v3227;

    // 0x180acd15d: mov rsi, r13
    rsi = v6487;

    // 0x180acd160: sub rsi, rax
    rsi = t326;

    // 0x180acd163: mov r14, rax
    r14 = v6480;

    // 0x180acd166: mov r9, qword ptr [rbp - 0x78]
    r9 = v5895;

    // 0x180acd16a: or r9, rdx
    r9 = v6501;

    // 0x180acd177: lea rcx, [rsi + rdx]
    rcx = t327;

    // 0x180acd17b: imul r9, rcx
    r9 = t328;

    // 0x180acd17f: mov rax, qword ptr [rbp - 8]
    rax = v4791;

    // 0x180acd183: shl eax, 0x11
    rax = t329;

    // 0x180acd186: add eax, dword ptr [rbp - 0xb8]
    rax = t330;

    // 0x180acd196: imul r13, rcx
    r13 = t331;

    // 0x180acd19a: imul rax, rcx
    rax = t332;

    // 0x180acd1a2: mov r8, qword ptr [rbp - 0x98]
    r8 = v2798;

    // 0x180acd1a9: mov rcx, r8
    rcx = v6558;

    // 0x180acd1ac: shr rcx, 0xc
    rcx = t333;

    // 0x180acd1b0: shr r8, 0x28
    r8 = t334;

    // 0x180acd1b4: mov ebx, r8d
    rbx = t335;

    // 0x180acd1b7: or ebx, r15d
    rbx = t336;

    // 0x180acd1ba: add r15d, r8d
    r15 = t337;

    // 0x180acd1bd: sub r15d, ebx
    r15 = t338;

    // 0x180acd1c0: mov r10, r15
    r10 = v6597;

    // 0x180acd1c3: shl r10, 0x1c
    r10 = t339;

    // 0x180acd1c7: mov edi, ecx
    rdi = t340;

    // 0x180acd1c9: and edi, 0xfffffff
    rdi = t341;

    // 0x180acd1cf: or rdi, r10
    rdi = t342;

    // 0x180acd1d8: mov r11d, ecx
    r11 = t343;

    // 0x180acd1db: and r11d, r10d
    r11 = t344;

    // 0x180acd1de: dec ecx
    rcx = t345;

    // 0x180acd1e0: and ecx, r10d
    rcx = t346;

    // 0x180acd1e3: sub rdx, r9
    rdx = t347;

    // 0x180acd1e6: mov rax, r13
    rax = v6539;

    // 0x180acd1e9: add rax, rdx
    rax = t348;

    // 0x180acd1f3: sub rax, r14
    rax = t349;

    // 0x180acd1ff: add rsi, rdx
    rsi = t350;

    // 0x180acd202: sub rsi, rax
    rsi = v6713;

    // 0x180acd20a: mov r10, qword ptr [rbp - 8]
    r10 = v6543;

    // 0x180acd20e: add r10, rdx
    r10 = t351;

    // 0x180acd211: sub r10, r14
    r10 = t352;

    // 0x180acd214: sub r10, rax
    r10 = v6743;

    // 0x180acd217: sub r10, rsi
    r10 = v6751;

    // 0x180acd229: seta r10b
    r10 = t353;

    // 0x180acd22d: lea r11d, [r8 + r10]
    r11 = t354;

    // 0x180acd231: add r11d, 0xff
    r11 = t355;

    // 0x180acd23b: seta r15b
    r15 = t356;

    // 0x180acd23f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3885;

    // 0x180acd246: mov r13d, dword ptr [r14 + 8]
    r13 = t357;

    // 0x180acd24a: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2234;

    // 0x180acd260: mov rcx, qword ptr [r14 + 0xc8]
    rcx = v2051;

    // 0x180acd26e: mov rcx, qword ptr [r14 + 0x138]
    rcx = v2053;

    // 0x180acd27c: mov rcx, qword ptr [r14 + 0x178]
    rcx = v2057;

    // 0x180acd29c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2855;

    // 0x180acd2a7: add ebx, r10d
    rbx = t358;

    // 0x180acd2aa: sete bl
    rbx = t359;

    // 0x180acd2ad: and r10b, bl
    r10 = t360;

    // 0x180acd2b0: or r10b, r15b
    r10 = t361;

    // 0x180acd2b6: mov rax, qword ptr [rbp - 0x40]
    rax = v6369;

    // 0x180acd2ba: mov r13, r14
    r13 = v6821;

    // 0x180acd2c4: sbb r10b, 0
    r10 = t362;

    // 0x180acd2d2: and r8, rdi
    r8 = t363;

    // 0x180acd2d5: neg r10b
    r10 = t364;

    // 0x180acd2d8: movzx edi, r10b
    rdi = t365;

    // 0x180acd2dc: shl rdi, 0x38
    rdi = t366;

    // 0x180acd2e0: add r8, rdx
    r8 = t367;

    // 0x180acd2e3: mov rax, qword ptr [rbp - 0xb0]
    rax = v6499;

    // 0x180acd2ea: sub r8, rax
    r8 = t368;

    // 0x180acd2ed: add r8, rdi
    r8 = t369;

    // 0x180acd2f0: add rdx, qword ptr [rbp - 0x98]
    rdx = t370;

    // 0x180acd2f7: sub rdx, rax
    rdx = t371;

    // 0x180acd2fa: add r9, rax
    r9 = t372;

    // 0x180acd2fd: mov rax, qword ptr [rbp - 0x60]
    rax = v6698;

    // 0x180acd301: sub r8, rax
    r8 = v7028;

    // 0x180acd304: sub rdx, rax
    rdx = v7044;

    // 0x180acd307: add r9, rax
    r9 = v7052;

    // 0x180acd30a: sub r8, rsi
    r8 = v7062;

    // 0x180acd30d: sub rdx, rsi
    rdx = v7070;

    // 0x180acd310: add r9, rsi
    r9 = v7078;

    // 0x180acd313: mov rax, qword ptr [rbp - 8]
    rax = v6767;

    // 0x180acd317: sub r8, rax
    r8 = v7086;

    // 0x180acd31a: sub rdx, rax
    rdx = v7094;

    // 0x180acd31d: add r9, rax
    r9 = v7102;

    // 0x180acd325: sub rdx, r8
    rdx = v7120;

    // 0x180acd328: add r9, r8
    r9 = v7128;

    // 0x180acd335: add rsi, r9
    rsi = t373;

    // 0x180acd33d: add rsi, rdx
    rsi = v7158;

    // 0x180acd34e: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x180acd359: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2921;

    // 0x180acd360: sub rdi, rax
    rdi = t374;

    // 0x180acd36d: add rdi, rdx
    rdi = t375;

    // 0x180acd37a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5895;

    // 0x180acd37e: imul rcx, rsi
    rcx = t376;

    // 0x180acd390: imul r12, rsi
    r12 = t377;

    // 0x180acd394: imul rsi, rdi
    rsi = t378;

    // 0x180acd398: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3296;

    // 0x180acd39f: sub r8, rax
    r8 = t379;

    // 0x180acd3a2: sub r8, rsi
    r8 = t380;

    // 0x180acd3a5: add r8, rdx
    r8 = t381;

    // 0x180acd3b0: sub rdi, rsi
    rdi = t382;

    // 0x180acd3b3: add rsi, rax
    rsi = t383;

    // 0x180acd3b6: sub rdi, r8
    rdi = v7287;

    // 0x180acd3b9: add rsi, r8
    rsi = v7295;

    // 0x180acd3c6: add rax, rsi
    rax = t384;

    // 0x180acd3c9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5314;

    // 0x180acd3d1: add rax, rdi
    rax = v7321;

    // 0x180acd3e5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6839;

    // 0x180acd3f4: add rax, rsi
    rax = v7356;

    // 0x180acd3fe: mov rax, qword ptr [rbp - 0xf0]
    rax = v5765;

    // 0x180acd416: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6852;

    // 0x180acd41d: imul rax, rsi
    rax = t385;

    // 0x180acd425: add rax, rsi
    rax = v7400;

    // 0x180acd43c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6865;

    // 0x180acd443: sub rdx, rcx
    rdx = t386;

    // 0x180acd450: add rax, rdx
    rax = t387;

    // 0x180acd453: mov rdx, rax
    rdx = v7450;

    // 0x180acd456: mov r10, qword ptr [rbp - 0x70]
    r10 = v5930;

    // 0x180acd468: imul rsi, rcx
    rsi = t388;

    // 0x180acd46c: sub rsi, rdx
    rsi = v7468;

    // 0x180acd46f: mov r15, qword ptr [rbp - 0x10]
    r15 = v6051;

    // 0x180acd473: mov rdi, r15
    rdi = v7480;

    // 0x180acd47a: add rdx, rdi
    rdx = v7484;

    // 0x180acd47d: sub rax, rdx
    rax = v7450;

    // 0x180acd480: mov r14, qword ptr [rbp - 0x68]
    r14 = v4668;

    // 0x180acd488: add rdi, rax
    rdi = v7506;

    // 0x180acd48b: sub rsi, rdi
    rsi = v7472;

    // 0x180acd48e: lea rdi, [rdx + rcx]
    rdi = v7438;

    // 0x180acd495: mov r8, rdx
    r8 = v7528;

    // 0x180acd498: sub r8, rcx
    r8 = t389;

    // 0x180acd4a8: add r8, rcx
    r8 = t390;

    // 0x180acd4ab: mov r11, qword ptr [rbp - 0x18]
    r11 = v6130;

    // 0x180acd4b3: sub r8, rsi
    r8 = v7555;

    // 0x180acd4b6: sub r8, rax
    r8 = v7569;

    // 0x180acd4c3: add rcx, r8
    rcx = t391;

    // 0x180acd4c6: sub rdx, rsi
    rdx = v7528;

    // 0x180acd4c9: sub rdx, rax
    rdx = v7595;

    // 0x180acd4cc: add rax, rdi
    rax = v7526;

    // 0x180acd4cf: add rax, rsi
    rax = v7611;

    // 0x180acd4d7: sub rdx, rcx
    rdx = v7603;

    // 0x180acd4da: add rax, rcx
    rax = v7619;

    // 0x180acd4e2: add rax, rdx
    rax = v7639;

    // 0x180acd4ec: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3465;

    // 0x180acd4f3: shl edx, 0x11
    rdx = t392;

    // 0x180acd4f6: add edx, dword ptr [rbp - 0xe0]
    rdx = t393;

    // 0x180acd50a: imul rcx, rdx
    rcx = t394;

    // 0x180acd50e: mov rdi, rdx
    rdi = v7681;

    // 0x180acd51f: imul rsi, rdi
    rsi = t395;

    // 0x180acd523: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3821;

    // 0x180acd527: sub rcx, rdi
    rcx = v7693;

    // 0x180acd52e: sub rsi, rdi
    rsi = v7703;

    // 0x180acd531: sub rsi, rcx
    rsi = v7721;

    // 0x180acd534: mov r8, r15
    r8 = v7480;

    // 0x180acd53b: add rsi, rcx
    rsi = v7717;

    // 0x180acd54a: sub rax, rsi
    rax = v7751;

    // 0x180acd551: add rcx, rax
    rcx = v7769;

    // 0x180acd554: add rax, rsi
    rax = v7743;

    // 0x180acd557: sub rdi, rax
    rdi = v7757;

    // 0x180acd55e: add rcx, rdi
    rcx = v7797;

    // 0x180acd564: sub rax, rdi
    rax = v7809;

    // 0x180acd56b: add rax, rcx
    rax = v7801;

    // 0x180acd57f: mov rax, r9
    rax = v7191;

    // 0x180acd589: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6878;

    // 0x180acd590: sub rcx, rdx
    rcx = t396;

    // 0x180acd59d: add rdx, rcx
    rdx = t397;

    // 0x180acd5c7: mov rdx, r8
    rdx = v7737;

    // 0x180acd5ca: and r14d, dword ptr [rbp - 0xdc]
    r14 = t398;

    // 0x180acd5db: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6302;

    // 0x180acd5f1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6826;

    // 0x180acd5fc: mov rax, qword ptr [rbp - 0x58]
    rax = v5780;

    // 0x180acd600: sub rdi, rax
    rdi = t399;

    // 0x180acd60a: add rax, rsi
    rax = t400;

    // 0x180acd611: sub rsi, rcx
    rsi = v7947;

    // 0x180acd630: add rax, r12
    rax = t401;

    // 0x180acd63b: sub r12, rax
    r12 = v7249;

    // 0x180acd648: lea rax, [r12 + r13]
    rax = t402;

    // 0x180acd654: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6891;

    // 0x180acd66a: mov r9, r10
    r9 = v8103;

    // 0x180acd67b: add r9, rbx
    r9 = v8101;

    // 0x180acd68c: add rcx, r8
    rcx = v8109;

    // 0x180acd693: add r9, rdx
    r9 = v8143;

    // 0x180acd69a: sub r8, rdx
    r8 = v8109;

    // 0x180acd69d: add rax, r8
    rax = v8159;

    // 0x180acd6a0: mov r10, qword ptr [rbp - 0x68]
    r10 = v4668;

    // 0x180acd6a8: add rdx, rax
    rdx = v8177;

    // 0x180acd6ab: sub rcx, rdx
    rcx = v8135;

    // 0x180acd6ae: sub rsi, rdi
    rsi = v8033;

    // 0x180acd6b4: mov rdx, r10
    rdx = v8175;

    // 0x180acd6bf: sub rsi, r11
    rsi = v8197;

    // 0x180acd6cf: sub r12, qword ptr [rbp - 0x20]
    r12 = v8074;

    // 0x180acd6dd: add r10, r12
    r10 = t403;

    // 0x180acd6e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6130;

    // 0x180acd6f0: sub r12, r10
    r12 = v8248;

    // 0x180acd6f3: add r13, r12
    r13 = t404;

    // 0x180acd6fa: mov r11, qword ptr [rbp - 0x50]
    r11 = v5314;

    // 0x180acd6fe: or rdx, r11
    rdx = v8300;

    // 0x180acd701: or r14, rdx
    r14 = v7938;

    // 0x180acd704: imul r14, qword ptr [rbp - 0xa0]
    r14 = t405;

    // 0x180acd71a: add rdx, r14
    rdx = t406;

    // 0x180acd71d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3885;

    // 0x180acd739: add rdx, r8
    rdx = v8159;

    // 0x180acd73c: sub rdx, rcx
    rdx = v8357;

    // 0x180acd73f: sub rdx, rax
    rdx = v8365;

    // 0x180acd746: add rax, r9
    rax = v8147;

    // 0x180acd749: add rax, rcx
    rax = v8272;

    // 0x180acd74c: add rax, rdx
    rax = v8381;

    // 0x180acd756: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7951;

    // 0x180acd75d: sub r15, rcx
    r15 = v7968;

    // 0x180acd760: sub r15, rdi
    r15 = v8422;

    // 0x180acd763: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8215;

    // 0x180acd767: sub r15, rdx
    r15 = v8430;

    // 0x180acd76a: sub r15, rsi
    r15 = v8440;

    // 0x180acd77a: add rdi, rcx
    rdi = v8420;

    // 0x180acd77d: add rdi, rdx
    rdi = v8438;

    // 0x180acd780: add rdi, rsi
    rdi = v8276;

    // 0x180acd78d: add rcx, rdi
    rcx = v8490;

    // 0x180acd790: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5299;

    // 0x180acd798: add rcx, rax
    rcx = v8492;

    // 0x180acd7ac: add rax, qword ptr [rbp - 0x98]
    rax = t407;

    // 0x180acd7bd: add rcx, qword ptr [rbp - 0x58]
    rcx = t408;

    // 0x180acd7c5: add rcx, rax
    rcx = v8537;

    // 0x180acd7cf: sub r12, r13
    r12 = v8280;

    // 0x180acd7dc: add rax, r12
    rax = t409;

    // 0x180acd7e3: sub r12, rax
    r12 = v8568;

    // 0x180acd7eb: mov rcx, qword ptr [rbp - 8]
    rcx = t410;

    // 0x180acd7ef: add rcx, qword ptr [rbp - 0x48]
    rcx = v8602;

    // 0x180acd7f3: add rcx, qword ptr [rbp - 0x20]
    rcx = v8604;

    // 0x180acd7f7: add rcx, r10
    rcx = v8612;

    // 0x180acd7fa: add rcx, r13
    rcx = v8620;

    // 0x180acd7fd: add rcx, rax
    rcx = v8628;

    // 0x180acd800: add rcx, r12
    rcx = v8636;

    // 0x180acd80d: add rax, rcx
    rax = t411;

    // 0x180acd810: add rax, qword ptr [rbp - 0x40]
    rax = t412;

    // 0x180acd814: mov r12, r14
    r12 = v8338;

    // 0x180acd81e: pop rbp
    rbp = v2057;

    // 0x1803a5ea6: mov rsp, r12
    rsp = v8670;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6470;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7170;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7335;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7366;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7385;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7410;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7651;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7829;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8330;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8401;

    // 0x180198963: mov rdi, rcx
    rdi = v8712;

    // 0x180198970: mov r8, rcx
    r8 = v8712;

    // 0x180198973: imul r8, rax
    r8 = t413;

    // 0x180198977: mov r14, r8
    r14 = v8850;

    // 0x18019897a: shr r14, 0x20
    r14 = t414;

    // 0x18019897e: mov rcx, r8
    rcx = v8850;

    // 0x180198981: shr rcx, 0x3c
    rcx = t415;

    // 0x180198985: shr r14, cl
    r14 = t416;

    // 0x180198988: mov rsi, rdx
    rsi = v8714;

    // 0x18019898b: xor r14, r8
    r14 = t417;

    // 0x18019898e: imul r14, rax
    r14 = t418;

    // 0x180198992: xor r14, rdi
    r14 = t419;

    // 0x18019899f: imul rax, r14
    rax = t420;

    // 0x1801989aa: neg rax
    rax = t421;

    // 0x1801989bb: imul rax, r14
    rax = t422;

    // 0x1801989c6: neg rax
    rax = t423;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t424;

    // 0x1801989e2: neg rax
    rax = t425;

    // 0x1801989f3: imul rax, r14
    rax = t426;

    // 0x180198a01: xor r8, rdi
    r8 = t427;

    // 0x180198a04: xor r8, rax
    r8 = t428;

    // 0x180198a11: imul rax, r14
    rax = t429;

    // 0x180198a1c: sub r9, rax
    r9 = t430;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v8951;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8915;

    // 0x18000fb89: mov rdx, r8
    rdx = v8968;

    // 0x18000fb8c: imul rdx, rax
    rdx = t431;

    // 0x18000fb90: mov r10, rdx
    r10 = v9047;

    // 0x18000fb93: shr r10, 0x20
    r10 = t432;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9047;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t433;

    // 0x18000fb9e: shr r10, cl
    r10 = t434;

    // 0x18000fba1: xor r10, rdx
    r10 = t435;

    // 0x18000fba4: imul r10, rax
    r10 = t436;

    // 0x18000fba8: xor r10, r8
    r10 = t437;

    // 0x18000fbb5: imul rax, r10
    rax = t438;

    // 0x18000fbc3: xor rcx, rax
    rcx = t439;

    // 0x18000fbd0: imul rax, r10
    rax = t440;

    // 0x18000fbde: xor r8, rax
    r8 = t441;

    // 0x18000fbeb: imul rax, r10
    rax = t442;

    // 0x18000fbf9: xor rsi, rax
    rsi = t443;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9102;

    // 0x18000fc04: mov rax, r10
    rax = v9139;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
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
    *(uint8_t*)0x7fff001fee7f = t451;
    *(uint8_t*)0x7fff001fee7e = t452;
    *(uint8_t*)0x7fff001fee7d = t453;
    *(uint8_t*)0x7fff001fee7c = t454;
    *(uint8_t*)0x7fff001fee7b = t455;
    *(uint8_t*)0x7fff001fee7a = t456;
    *(uint8_t*)0x7fff001fee79 = t457;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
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
    *(uint8_t*)0x7fff001feebf = t465;
    *(uint8_t*)0x7fff001feebe = t466;
    *(uint8_t*)0x7fff001feebd = t467;
    *(uint8_t*)0x7fff001feebc = t468;
    *(uint8_t*)0x7fff001feebb = t469;
    *(uint8_t*)0x7fff001feeba = t470;
    *(uint8_t*)0x7fff001feeb9 = t471;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t472;
    *(uint8_t*)0x7fff001feec6 = t473;
    *(uint8_t*)0x7fff001feec5 = t474;
    *(uint8_t*)0x7fff001feec4 = t475;
    *(uint8_t*)0x7fff001feec3 = t476;
    *(uint8_t*)0x7fff001feec2 = t477;
    *(uint8_t*)0x7fff001feec1 = t478;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t479;
    *(uint8_t*)0x7fff001feee6 = t480;
    *(uint8_t*)0x7fff001feee5 = t481;
    *(uint8_t*)0x7fff001feee4 = t482;
    *(uint8_t*)0x7fff001feee3 = t483;
    *(uint8_t*)0x7fff001feee2 = t484;
    *(uint8_t*)0x7fff001feee1 = t485;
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
    *(uint8_t*)0x7fff001feeff = t486;
    *(uint8_t*)0x7fff001feefe = t487;
    *(uint8_t*)0x7fff001feefd = t488;
    *(uint8_t*)0x7fff001feefc = t489;
    *(uint8_t*)0x7fff001feefb = t490;
    *(uint8_t*)0x7fff001feefa = t491;
    *(uint8_t*)0x7fff001feef9 = t492;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t493;
    *(uint8_t*)0x7fff001fef0e = t494;
    *(uint8_t*)0x7fff001fef0d = t495;
    *(uint8_t*)0x7fff001fef0c = t496;
    *(uint8_t*)0x7fff001fef0b = t497;
    *(uint8_t*)0x7fff001fef0a = t498;
    *(uint8_t*)0x7fff001fef09 = t499;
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
    *(uint8_t*)0x7fff001fef37 = t500;
    *(uint8_t*)0x7fff001fef36 = t501;
    *(uint8_t*)0x7fff001fef35 = t502;
    *(uint8_t*)0x7fff001fef34 = t503;
    *(uint8_t*)0x7fff001fef33 = t504;
    *(uint8_t*)0x7fff001fef32 = t505;
    *(uint8_t*)0x7fff001fef31 = t506;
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
    *(uint8_t*)0x7fff001fef67 = t507;
    *(uint8_t*)0x7fff001fef66 = t508;
    *(uint8_t*)0x7fff001fef65 = t509;
    *(uint8_t*)0x7fff001fef64 = t510;
    *(uint8_t*)0x7fff001fef63 = t511;
    *(uint8_t*)0x7fff001fef62 = t512;
    *(uint8_t*)0x7fff001fef61 = t513;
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
    *(uint8_t*)0x7fff001fef7f = t514;
    *(uint8_t*)0x7fff001fef7e = t515;
    *(uint8_t*)0x7fff001fef7d = t516;
    *(uint8_t*)0x7fff001fef7c = t517;
    *(uint8_t*)0x7fff001fef7b = t518;
    *(uint8_t*)0x7fff001fef7a = t519;
    *(uint8_t*)0x7fff001fef79 = t520;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t521;
    *(uint8_t*)0x7fff001fefbe = t522;
    *(uint8_t*)0x7fff001fefbd = t523;
    *(uint8_t*)0x7fff001fefbc = t524;
    *(uint8_t*)0x7fff001fefbb = t525;
    *(uint8_t*)0x7fff001fefba = t526;
    *(uint8_t*)0x7fff001fefb9 = t527;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b0274: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180170e68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180170e79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180acc61d: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180acc643: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t528;
    *(uint8_t*)0x7fff001fed9e = t529;
    *(uint8_t*)0x7fff001fed9d = t530;
    *(uint8_t*)0x7fff001fed9c = t531;
    *(uint8_t*)0x7fff001fed9b = t532;
    *(uint8_t*)0x7fff001fed9a = t533;
    *(uint8_t*)0x7fff001fed99 = t534;
    *(uint64_t*)0x7fff001fed98 = v2798;

    // 0x180acc663: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdf70acdf1e2a1aa2;

    // 0x180acc669: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x180acc671: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2855;

    // 0x180acc682: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf4840a4eb6dd5d69;

    // 0x180acc698: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf4840a4eb6dd5d6a;

    // 0x180acc69b: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x180acc6a2: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180acc6ad: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t535;
    *(uint8_t*)0x7fff001fed36 = t536;
    *(uint8_t*)0x7fff001fed35 = t537;
    *(uint8_t*)0x7fff001fed34 = t538;
    *(uint8_t*)0x7fff001fed33 = t539;
    *(uint8_t*)0x7fff001fed32 = t540;
    *(uint8_t*)0x7fff001fed31 = t541;
    *(uint64_t*)0x7fff001fed30 = v2921;

    // 0x180acc752: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t542;
    *(uint8_t*)0x7fff001fed66 = t543;
    *(uint8_t*)0x7fff001fed65 = t544;
    *(uint8_t*)0x7fff001fed64 = t545;
    *(uint8_t*)0x7fff001fed63 = t546;
    *(uint8_t*)0x7fff001fed62 = t547;
    *(uint8_t*)0x7fff001fed61 = t548;
    *(uint64_t*)0x7fff001fed60 = v3093;

    // 0x180acc770: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t549;
    *(uint8_t*)0x7fff001fedf6 = t550;
    *(uint8_t*)0x7fff001fedf5 = t551;
    *(uint8_t*)0x7fff001fedf4 = t552;
    *(uint8_t*)0x7fff001fedf3 = t553;
    *(uint8_t*)0x7fff001fedf2 = t554;
    *(uint8_t*)0x7fff001fedf1 = t555;
    *(uint64_t*)0x7fff001fedf0 = v3131;

    // 0x180acc7b0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v3209;

    // 0x180acc7b7: mov edx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x180acc7b9: shr edx, 0x11
    *(bytes<0>*)<sym> = t564;

    // 0x180acc7bc: mov eax, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x180acc7bf: shr eax, 0x11
    *(bytes<0>*)<sym> = t566;

    // 0x180acc7c5: mov eax, esi
    *(bytes<0>*)<sym> = t563;

    // 0x180acc7c7: neg eax
    *(bytes<0>*)<sym> = t567;

    // 0x180acc7cf: and eax, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x180acc7d2: mov ebx, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x180acc7d5: and ebx, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x180acc7d8: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = t570;
    *(uint8_t*)0x7fff001fee0a = t571;
    *(uint8_t*)0x7fff001fee09 = t572;
    *(uint32_t*)0x7fff001fee08 = v3278;

    // 0x180acc7db: mov ecx, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x180acc7e1: sub ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x180acc7e3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t574;
    *(uint8_t*)0x7fff001fedd6 = t575;
    *(uint8_t*)0x7fff001fedd5 = t576;
    *(uint8_t*)0x7fff001fedd4 = t577;
    *(uint8_t*)0x7fff001fedd3 = t578;
    *(uint8_t*)0x7fff001fedd2 = t579;
    *(uint8_t*)0x7fff001fedd1 = t580;
    *(uint64_t*)0x7fff001fedd0 = v3227;

    // 0x180acc7e7: and ecx, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x180acc7ea: cmp eax, 1
    *(bytes<0>*)<sym> = t582;

    // 0x180acc7f1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x180acc7fd: sub eax, edx
    *(bytes<0>*)<sym> = t584;

    // 0x180acc801: cmp ecx, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x180acc807: add edx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x180acc809: shr edx, 0xe
    *(bytes<0>*)<sym> = t587;

    // 0x180acc80c: and edx, 1
    *(bytes<0>*)<sym> = t588;

    // 0x180acc80f: mov edi, esi
    *(bytes<0>*)<sym> = t563;

    // 0x180acc811: shr edi, 0x1f
    *(bytes<0>*)<sym> = t589;

    // 0x180acc814: lea esi, [r9 + 1]
    *(bytes<0>*)<sym> = t590;

    // 0x180acc818: and esi, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x180acc81b: mov dword ptr [rbp - 0xe0], esi
    *(uint8_t*)0x7fff001fed53 = t592;
    *(uint8_t*)0x7fff001fed52 = t593;
    *(uint8_t*)0x7fff001fed51 = t594;
    *(uint8_t*)0x7fff001fed50 = t595;
    *(uint32_t*)0x7fff001fed50 = v3427;

    // 0x180acc821: cmp esi, 1
    *(bytes<0>*)<sym> = t596;

    // 0x180acc82a: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t597;
    *(uint8_t*)0x7fff001fee2e = t598;
    *(uint8_t*)0x7fff001fee2d = t599;
    *(uint8_t*)0x7fff001fee2c = t600;
    *(uint8_t*)0x7fff001fee2b = t601;
    *(uint8_t*)0x7fff001fee2a = t602;
    *(uint8_t*)0x7fff001fee29 = t603;
    *(uint64_t*)0x7fff001fee28 = v3350;

    // 0x180acc832: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t604;
    *(uint8_t*)0x7fff001fed2e = t605;
    *(uint8_t*)0x7fff001fed2d = t606;
    *(uint8_t*)0x7fff001fed2c = t607;
    *(uint8_t*)0x7fff001fed2b = t601;
    *(uint8_t*)0x7fff001fed2a = t602;
    *(uint8_t*)0x7fff001fed29 = t608;
    *(uint64_t*)0x7fff001fed28 = v3465;

    // 0x180acc839: shl eax, 0x11
    *(bytes<0>*)<sym> = t609;

    // 0x180acc83c: or eax, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x180acc83e: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x180acc840: shr ecx, 0xe
    *(bytes<0>*)<sym> = t612;

    // 0x180acc843: xor edi, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x180acc845: and ecx, 1
    *(bytes<0>*)<sym> = t614;

    // 0x180acc84a: mov ebx, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x180acc876: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t616;
    *(uint8_t*)0x7fff001fedfa = t617;
    *(uint8_t*)0x7fff001fedf9 = t618;
    *(uint32_t*)0x7fff001fedf8 = t619;

    // 0x180acc8e1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t620;
    *(uint8_t*)0x7fff001fedae = t621;
    *(uint8_t*)0x7fff001fedad = t622;
    *(uint8_t*)0x7fff001fedac = t623;
    *(uint8_t*)0x7fff001fedab = t624;
    *(uint8_t*)0x7fff001fedaa = t625;
    *(uint8_t*)0x7fff001feda9 = t626;
    *(uint64_t*)0x7fff001feda8 = v3709;

    // 0x180acc921: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t627;
    *(uint8_t*)0x7fff001fedb6 = t628;
    *(uint8_t*)0x7fff001fedb5 = t629;
    *(uint8_t*)0x7fff001fedb4 = t630;
    *(uint8_t*)0x7fff001fedb3 = t631;
    *(uint8_t*)0x7fff001fedb2 = t632;
    *(uint8_t*)0x7fff001fedb1 = t633;
    *(uint64_t*)0x7fff001fedb0 = v3785;

    // 0x180acc937: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3821;

    // 0x180acc942: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t634;
    *(uint8_t*)0x7fff001fed96 = t635;
    *(uint8_t*)0x7fff001fed95 = t636;
    *(uint8_t*)0x7fff001fed94 = t637;
    *(uint8_t*)0x7fff001fed93 = t638;
    *(uint8_t*)0x7fff001fed92 = t639;
    *(uint8_t*)0x7fff001fed91 = t640;
    *(uint64_t*)0x7fff001fed90 = v3296;

    // 0x180acc949: mov eax, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x180acc94c: neg eax
    *(bytes<0>*)<sym> = t642;

    // 0x180acc953: and eax, edi
    *(bytes<0>*)<sym> = t643;

    // 0x180acc95f: sub r12d, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x180acc965: and esi, edi
    *(bytes<0>*)<sym> = t645;

    // 0x180acc969: cmp ecx, esi
    *(bytes<0>*)<sym> = t646;

    // 0x180acc96b: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = t647;
    *(uint8_t*)0x7fff001fedc2 = t648;
    *(uint8_t*)0x7fff001fedc1 = t649;
    *(uint32_t*)0x7fff001fedc0 = v3900;

    // 0x180acc972: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3930;

    // 0x180acc976: cmp eax, 1
    *(bytes<0>*)<sym> = t650;

    // 0x180acc980: sub r14d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x180acc983: lea r10d, [r14 + rdi]
    *(bytes<0>*)<sym> = t652;

    // 0x180acc987: shl r10d, 0x11
    *(bytes<0>*)<sym> = t653;

    // 0x180acc98b: or r10d, esi
    *(bytes<0>*)<sym> = t654;

    // 0x180acc9f8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t655;
    *(uint8_t*)0x7fff001fedde = t656;
    *(uint8_t*)0x7fff001feddd = t657;
    *(uint8_t*)0x7fff001feddc = t658;
    *(uint8_t*)0x7fff001feddb = t659;
    *(uint8_t*)0x7fff001fedda = t660;
    *(uint8_t*)0x7fff001fedd9 = t661;
    *(uint64_t*)0x7fff001fedd8 = v4107;

    // 0x180acc9ff: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = t662;

    // 0x180acca14: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t663;
    *(uint8_t*)0x7fff001fedbe = t664;
    *(uint8_t*)0x7fff001fedbd = t665;
    *(uint8_t*)0x7fff001fedbc = t666;
    *(uint8_t*)0x7fff001fedbb = t667;
    *(uint8_t*)0x7fff001fedba = t668;
    *(uint8_t*)0x7fff001fedb9 = t669;
    *(uint64_t*)0x7fff001fedb8 = v4143;

    // 0x180acca1b: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = t670;

    // 0x180acca3b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v3885;

    // 0x180acca46: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t671;
    *(uint8_t*)0x7fff001fed5e = t672;
    *(uint8_t*)0x7fff001fed5d = t673;
    *(uint8_t*)0x7fff001fed5c = t674;
    *(uint8_t*)0x7fff001fed5b = t675;
    *(uint8_t*)0x7fff001fed5a = t676;
    *(uint8_t*)0x7fff001fed59 = t677;
    *(uint64_t*)0x7fff001fed58 = v4200;

    // 0x180acca8e: cmp rax, rdx
    *(bytes<0>*)<sym> = t678;

    // 0x180acca91: adc esi, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x180acca95: shr ecx, 0x18
    *(bytes<0>*)<sym> = t680;

    // 0x180acca98: and ecx, 1
    *(bytes<0>*)<sym> = t681;

    // 0x180accaa3: xor r9d, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x180accaa6: mov edi, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x180accbab: movzx ebx, bl
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x180accbb3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4668;

    // 0x180accbb7: inc r12d
    *(bytes<0>*)<sym> = t686;

    // 0x180accbbf: and r12d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x180accbc2: cmp r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t688;

    // 0x180accbd2: dec eax
    *(bytes<0>*)<sym> = t689;

    // 0x180accbd4: and eax, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x180accbd6: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t691;
    *(uint8_t*)0x7fff001fed7a = t692;
    *(uint8_t*)0x7fff001fed79 = t693;
    *(uint32_t*)0x7fff001fed78 = v4730;

    // 0x180accbdc: shr r14d, 0xe
    *(bytes<0>*)<sym> = t694;

    // 0x180accbe0: and r14d, 1
    *(bytes<0>*)<sym> = t695;

    // 0x180accbef: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t696;

    // 0x180accbfa: add eax, 0x7fff
    *(bytes<0>*)<sym> = t697;

    // 0x180accbff: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t698;
    *(uint8_t*)0x7fff001fee2e = t699;
    *(uint8_t*)0x7fff001fee2d = t700;
    *(uint8_t*)0x7fff001fee2c = t701;
    *(uint8_t*)0x7fff001fee2b = t702;
    *(uint8_t*)0x7fff001fee2a = t703;
    *(uint8_t*)0x7fff001fee29 = t704;
    *(uint64_t*)0x7fff001fee28 = v4791;

    // 0x180accc03: shr eax, 0xe
    *(bytes<0>*)<sym> = t705;

    // 0x180accd24: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5067;

    // 0x180accd89: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x793977c13b711768;

    // 0x180accd9a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5281;

    // 0x180accda2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5299;

    // 0x180accdaf: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5314;

    // 0x180accde8: mov eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t619;

    // 0x180accdf5: movzx ecx, dil
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x180accdfc: or qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t708;
    *(uint8_t*)0x7fff001fedde = t709;
    *(uint8_t*)0x7fff001feddd = t710;
    *(uint8_t*)0x7fff001feddc = t711;
    *(uint8_t*)0x7fff001feddb = t712;
    *(uint8_t*)0x7fff001fedda = t713;
    *(uint8_t*)0x7fff001fedd9 = t714;
    *(uint64_t*)0x7fff001fedd8 = t715;

    // 0x180acce00: mov edx, r11d
    *(bytes<0>*)<sym> = t716;

    // 0x180acce11: movzx ebx, bl
    *(bytes<0>*)<sym> = t717;
    *(bytes<0>*)<sym> = t718;

    // 0x180acce14: and ebx, 1
    *(bytes<0>*)<sym> = t719;

    // 0x180acce17: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = t720;
    *(uint8_t*)0x7fff001fed56 = t721;
    *(uint8_t*)0x7fff001fed55 = t722;
    *(uint8_t*)0x7fff001fed54 = t723;
    *(uint32_t*)0x7fff001fed54 = v5463;

    // 0x180acce1d: movzx edx, dil
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x180acce21: or edx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x180acce23: and edx, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x180accf2f: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t728;
    *(uint8_t*)0x7fff001fed46 = t729;
    *(uint8_t*)0x7fff001fed45 = t730;
    *(uint8_t*)0x7fff001fed44 = t731;
    *(uint8_t*)0x7fff001fed43 = t732;
    *(uint8_t*)0x7fff001fed42 = t733;
    *(uint8_t*)0x7fff001fed41 = t734;
    *(uint64_t*)0x7fff001fed40 = v5765;

    // 0x180accf39: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t735;
    *(uint8_t*)0x7fff001fedde = t736;
    *(uint8_t*)0x7fff001feddd = t737;
    *(uint8_t*)0x7fff001feddc = t738;
    *(uint8_t*)0x7fff001feddb = t739;
    *(uint8_t*)0x7fff001fedda = t740;
    *(uint8_t*)0x7fff001fedd9 = t741;
    *(uint64_t*)0x7fff001fedd8 = v5780;

    // 0x180accf88: cmp r10, rcx
    *(bytes<0>*)<sym> = t742;

    // 0x180accf93: and eax, ebx
    *(bytes<0>*)<sym> = t743;

    // 0x180accf95: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t744;
    *(uint8_t*)0x7fff001fedbe = t745;
    *(uint8_t*)0x7fff001fedbd = t746;
    *(uint8_t*)0x7fff001fedbc = t747;
    *(uint8_t*)0x7fff001fedbb = t748;
    *(uint8_t*)0x7fff001fedba = t749;
    *(uint8_t*)0x7fff001fedb9 = t750;
    *(uint64_t*)0x7fff001fedb8 = v5895;

    // 0x180accfae: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5930;

    // 0x180accff9: mov eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t670;

    // 0x180accfff: and eax, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x180acd001: movzx ecx, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t752;

    // 0x180acd005: or ecx, eax
    *(bytes<0>*)<sym> = t753;

    // 0x180acd013: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6051;

    // 0x180acd028: test rsi, rsi
    *(bytes<0>*)<sym> = v5381;

    // 0x180acd02e: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t662;

    // 0x180acd034: and eax, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x180acd036: movzx esi, r11b
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x180acd03a: or esi, eax
    *(bytes<0>*)<sym> = t757;

    // 0x180acd04c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6130;

    // 0x180acd0bf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x61;
    *(uint8_t*)0x7fff001fedae = 0xd1;
    *(uint8_t*)0x7fff001fedad = 0x86;
    *(uint8_t*)0x7fff001fedac = 0x4;
    *(uint8_t*)0x7fff001fedab = 0x7b;
    *(uint8_t*)0x7fff001fedaa = 0x9d;
    *(uint8_t*)0x7fff001feda9 = 0xa8;
    *(uint64_t*)0x7fff001feda8 = v6302;

    // 0x180acd0ea: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t758;
    *(uint8_t*)0x7fff001fedf6 = t759;
    *(uint8_t*)0x7fff001fedf5 = t760;
    *(uint8_t*)0x7fff001fedf4 = t761;
    *(uint8_t*)0x7fff001fedf3 = t762;
    *(uint8_t*)0x7fff001fedf2 = t763;
    *(uint8_t*)0x7fff001fedf1 = t764;
    *(uint64_t*)0x7fff001fedf0 = v6369;

    // 0x180acd0fe: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6406;

    // 0x180acd183: shl eax, 0x11
    *(bytes<0>*)<sym> = t765;

    // 0x180acd186: add eax, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t766;

    // 0x180acd19e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t767;
    *(uint8_t*)0x7fff001fee2e = t768;
    *(uint8_t*)0x7fff001fee2d = t769;
    *(uint8_t*)0x7fff001fee2c = t770;
    *(uint8_t*)0x7fff001fee2b = t771;
    *(uint8_t*)0x7fff001fee2a = t772;
    *(uint8_t*)0x7fff001fee29 = t773;
    *(uint64_t*)0x7fff001fee28 = v6543;

    // 0x180acd1b4: mov ebx, r8d
    *(bytes<0>*)<sym> = t774;

    // 0x180acd1b7: or ebx, r15d
    *(bytes<0>*)<sym> = t775;

    // 0x180acd1ba: add r15d, r8d
    *(bytes<0>*)<sym> = t776;

    // 0x180acd1bd: sub r15d, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x180acd1c7: mov edi, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x180acd1c9: and edi, 0xfffffff
    *(bytes<0>*)<sym> = t779;

    // 0x180acd1d8: mov r11d, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x180acd1db: and r11d, r10d
    *(bytes<0>*)<sym> = t780;

    // 0x180acd1de: dec ecx
    *(bytes<0>*)<sym> = t781;

    // 0x180acd1e0: and ecx, r10d
    *(bytes<0>*)<sym> = t782;

    // 0x180acd1ec: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x3f;
    *(uint8_t*)0x7fff001fed86 = 0xe1;
    *(uint8_t*)0x7fff001fed85 = 0x39;
    *(uint8_t*)0x7fff001fed84 = 0x2e;
    *(uint8_t*)0x7fff001fed83 = 0x76;
    *(uint8_t*)0x7fff001fed82 = 0xb3;
    *(uint8_t*)0x7fff001fed81 = 0x5a;
    *(uint64_t*)0x7fff001fed80 = v6499;

    // 0x180acd1fb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6698;

    // 0x180acd21f: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6767;

    // 0x180acd226: cmp r11d, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x180acd22d: lea r11d, [r8 + r10]
    *(bytes<0>*)<sym> = t784;

    // 0x180acd231: add r11d, 0xff
    *(bytes<0>*)<sym> = t785;

    // 0x180acd238: cmp r15d, r11d
    *(bytes<0>*)<sym> = t786;

    // 0x180acd246: mov r13d, dword ptr [r14 + 8]
    *(bytes<0>*)<sym> = t787;

    // 0x180acd24e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v6826;

    // 0x180acd259: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6839;

    // 0x180acd267: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t788;
    *(uint8_t*)0x7fff001fed76 = t789;
    *(uint8_t*)0x7fff001fed75 = t790;
    *(uint8_t*)0x7fff001fed74 = t791;
    *(uint8_t*)0x7fff001fed73 = t792;
    *(uint8_t*)0x7fff001fed72 = t793;
    *(uint8_t*)0x7fff001fed71 = t794;
    *(uint64_t*)0x7fff001fed70 = v6852;

    // 0x180acd275: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t795;
    *(uint8_t*)0x7fff001fed6e = t796;
    *(uint8_t*)0x7fff001fed6d = t797;
    *(uint8_t*)0x7fff001fed6c = t798;
    *(uint8_t*)0x7fff001fed6b = t799;
    *(uint8_t*)0x7fff001fed6a = t800;
    *(uint8_t*)0x7fff001fed69 = t801;
    *(uint64_t*)0x7fff001fed68 = v6865;

    // 0x180acd283: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t802;
    *(uint8_t*)0x7fff001fed5e = t803;
    *(uint8_t*)0x7fff001fed5d = t804;
    *(uint8_t*)0x7fff001fed5c = t805;
    *(uint8_t*)0x7fff001fed5b = t806;
    *(uint8_t*)0x7fff001fed5a = t807;
    *(uint8_t*)0x7fff001fed59 = t808;
    *(uint64_t*)0x7fff001fed58 = v6878;

    // 0x180acd291: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6891;

    // 0x180acd2a3: mov dword ptr [rcx + rax], r13d
    *(uint8_t*)0x7fff001fed4f = t448;
    *(uint8_t*)0x7fff001fed4e = t449;
    *(uint8_t*)0x7fff001fed4d = t450;
    *(uint8_t*)0x7fff001fed4c = t809;
    *(uint32_t*)0x7fff001fed4c = v6823;

    // 0x180acd2a7: add ebx, r10d
    *(bytes<0>*)<sym> = t810;

    // 0x180acd2b3: cmp r11d, r8d
    *(bytes<0>*)<sym> = t811;

    // 0x180acd2bd: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t812;
    *(uint8_t*)0x7fff001fee46 = t813;
    *(uint8_t*)0x7fff001fee45 = t814;
    *(uint8_t*)0x7fff001fee44 = t815;
    *(uint8_t*)0x7fff001fee43 = t816;
    *(uint8_t*)0x7fff001fee42 = t817;
    *(uint8_t*)0x7fff001fee41 = t818;
    *(uint64_t*)0x7fff001fee40 = v6948;

    // 0x180acd2c0: mov qword ptr [r14 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t819;
    *(uint8_t*)0x7fff001fee7e = t820;
    *(uint8_t*)0x7fff001fee7d = t821;
    *(uint8_t*)0x7fff001fee7c = t822;
    *(uint8_t*)0x7fff001fee7b = t823;
    *(uint8_t*)0x7fff001fee7a = t824;
    *(uint8_t*)0x7fff001fee79 = t825;
    *(uint64_t*)0x7fff001fee78 = v6470;

    // 0x180acd2d8: movzx edi, r10b
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x180acd340: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t828;
    *(uint8_t*)0x7fff001feebe = t829;
    *(uint8_t*)0x7fff001feebd = t830;
    *(uint8_t*)0x7fff001feebc = t831;
    *(uint8_t*)0x7fff001feebb = t832;
    *(uint8_t*)0x7fff001feeba = t833;
    *(uint8_t*)0x7fff001feeb9 = t834;
    *(uint64_t*)0x7fff001feeb8 = v7170;

    // 0x180acd382: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t835;
    *(uint8_t*)0x7fff001fee2e = t836;
    *(uint8_t*)0x7fff001fee2d = t837;
    *(uint8_t*)0x7fff001fee2c = t838;
    *(uint8_t*)0x7fff001fee2b = t839;
    *(uint8_t*)0x7fff001fee2a = t840;
    *(uint8_t*)0x7fff001fee29 = t841;
    *(uint64_t*)0x7fff001fee28 = v7232;

    // 0x180acd3d4: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t842;
    *(uint8_t*)0x7fff001feec6 = t843;
    *(uint8_t*)0x7fff001feec5 = t844;
    *(uint8_t*)0x7fff001feec4 = t845;
    *(uint8_t*)0x7fff001feec3 = t846;
    *(uint8_t*)0x7fff001feec2 = t847;
    *(uint8_t*)0x7fff001feec1 = t848;
    *(uint64_t*)0x7fff001feec0 = v7335;

    // 0x180acd3f7: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7366;

    // 0x180acd405: mov qword ptr [r14 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t849;
    *(uint8_t*)0x7fff001feefe = t850;
    *(uint8_t*)0x7fff001feefd = t851;
    *(uint8_t*)0x7fff001feefc = t852;
    *(uint8_t*)0x7fff001feefb = t853;
    *(uint8_t*)0x7fff001feefa = t854;
    *(uint8_t*)0x7fff001feef9 = t855;
    *(uint64_t*)0x7fff001feef8 = v7385;

    // 0x180acd428: mov qword ptr [r14 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t856;
    *(uint8_t*)0x7fff001fef0e = t857;
    *(uint8_t*)0x7fff001fef0d = t858;
    *(uint8_t*)0x7fff001fef0c = t859;
    *(uint8_t*)0x7fff001fef0b = t860;
    *(uint8_t*)0x7fff001fef0a = t861;
    *(uint8_t*)0x7fff001fef09 = t862;
    *(uint64_t*)0x7fff001fef08 = v7410;

    // 0x180acd4e5: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t863;
    *(uint8_t*)0x7fff001fef7e = t864;
    *(uint8_t*)0x7fff001fef7d = t865;
    *(uint8_t*)0x7fff001fef7c = t866;
    *(uint8_t*)0x7fff001fef7b = t867;
    *(uint8_t*)0x7fff001fef7a = t868;
    *(uint8_t*)0x7fff001fef79 = t869;
    *(uint64_t*)0x7fff001fef78 = v7651;

    // 0x180acd4f3: shl edx, 0x11
    *(bytes<0>*)<sym> = t870;

    // 0x180acd4f6: add edx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t871;

    // 0x180acd56e: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7829;

    // 0x180acd585: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x2a;
    *(uint8_t*)0x7fff001fedd6 = 0x3f;
    *(uint8_t*)0x7fff001fedd5 = 0xed;
    *(uint8_t*)0x7fff001fedd4 = 0x4c;
    *(uint8_t*)0x7fff001fedd3 = 0xcd;
    *(uint8_t*)0x7fff001fedd2 = 0x53;
    *(uint8_t*)0x7fff001fedd1 = 0x45;
    *(uint64_t*)0x7fff001fedd0 = v7852;

    // 0x180acd5a0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t872;
    *(uint8_t*)0x7fff001fed96 = t873;
    *(uint8_t*)0x7fff001fed95 = t874;
    *(uint8_t*)0x7fff001fed94 = t875;
    *(uint8_t*)0x7fff001fed93 = t876;
    *(uint8_t*)0x7fff001fed92 = t877;
    *(uint8_t*)0x7fff001fed91 = t878;
    *(uint64_t*)0x7fff001fed90 = v7882;

    // 0x180acd5ca: and r14d, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t879;

    // 0x180acd5ea: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7951;

    // 0x180acd5f8: add qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t880;
    *(uint8_t*)0x7fff001fee2e = t881;
    *(uint8_t*)0x7fff001fee2d = t882;
    *(uint8_t*)0x7fff001fee2c = t883;
    *(uint8_t*)0x7fff001fee2b = t884;
    *(uint8_t*)0x7fff001fee2a = t885;
    *(uint8_t*)0x7fff001fee29 = t886;
    *(uint64_t*)0x7fff001fee28 = t410;

    // 0x180acd603: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t887;
    *(uint8_t*)0x7fff001fed9e = t888;
    *(uint8_t*)0x7fff001fed9d = t889;
    *(uint8_t*)0x7fff001fed9c = t890;
    *(uint8_t*)0x7fff001fed9b = t891;
    *(uint8_t*)0x7fff001fed9a = t892;
    *(uint8_t*)0x7fff001fed99 = t893;
    *(uint64_t*)0x7fff001fed98 = v7995;

    // 0x180acd60d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t894;
    *(uint8_t*)0x7fff001fedde = t895;
    *(uint8_t*)0x7fff001feddd = t896;
    *(uint8_t*)0x7fff001feddc = t897;
    *(uint8_t*)0x7fff001feddb = t898;
    *(uint8_t*)0x7fff001fedda = t899;
    *(uint8_t*)0x7fff001fedd9 = t900;
    *(uint64_t*)0x7fff001fedd8 = v8014;

    // 0x180acd637: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8059;

    // 0x180acd650: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8086;

    // 0x180acd6bb: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8215;

    // 0x180acd724: mov qword ptr [r14 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t901;
    *(uint8_t*)0x7fff001fefbe = t902;
    *(uint8_t*)0x7fff001fefbd = t903;
    *(uint8_t*)0x7fff001fefbc = t904;
    *(uint8_t*)0x7fff001fefbb = t905;
    *(uint8_t*)0x7fff001fefba = t906;
    *(uint8_t*)0x7fff001fefb9 = t907;
    *(uint64_t*)0x7fff001fefb8 = v8330;

    // 0x180acd74f: mov qword ptr [r14 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8401;

    // 0x180acd79b: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8506;

    // 0x180acd7c8: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t908;
    *(uint8_t*)0x7fff001fefe6 = t909;
    *(uint8_t*)0x7fff001fefe5 = t910;
    *(uint8_t*)0x7fff001fefe4 = t911;
    *(uint8_t*)0x7fff001fefe3 = t912;
    *(uint8_t*)0x7fff001fefe2 = t913;
    *(uint8_t*)0x7fff001fefe1 = t914;
    *(uint64_t*)0x7fff001fefe0 = v8549;

    // 0x1803a5ea9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1803a5eae;

    // 0x1803a5eb6: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1803a5ebb;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t915;
    *(uint8_t*)0x7fff001feff6 = t916;
    *(uint8_t*)0x7fff001feff5 = t917;
    *(uint8_t*)0x7fff001feff4 = t918;
    *(uint8_t*)0x7fff001feff3 = t919;
    *(uint8_t*)0x7fff001feff2 = t920;
    *(uint8_t*)0x7fff001feff1 = t921;
    *(uint64_t*)0x7fff001feff0 = v8720;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t922;
    *(uint8_t*)0x7fff001fefee = t923;
    *(uint8_t*)0x7fff001fefed = t924;
    *(uint8_t*)0x7fff001fefec = t925;
    *(uint8_t*)0x7fff001fefeb = t926;
    *(uint8_t*)0x7fff001fefea = t927;
    *(uint8_t*)0x7fff001fefe9 = t928;
    *(uint64_t*)0x7fff001fefe8 = v8724;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t929;
    *(uint8_t*)0x7fff001fefe6 = t930;
    *(uint8_t*)0x7fff001fefe5 = t931;
    *(uint8_t*)0x7fff001fefe4 = t932;
    *(uint8_t*)0x7fff001fefe3 = t933;
    *(uint8_t*)0x7fff001fefe2 = t934;
    *(uint8_t*)0x7fff001fefe1 = t935;
    *(uint64_t*)0x7fff001fefe0 = v8740;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t936;
    *(uint8_t*)0x7fff001fefde = t937;
    *(uint8_t*)0x7fff001fefdd = t938;
    *(uint8_t*)0x7fff001fefdc = t939;
    *(uint8_t*)0x7fff001fefdb = t940;
    *(uint8_t*)0x7fff001fefda = t941;
    *(uint8_t*)0x7fff001fefd9 = t942;
    *(uint64_t*)0x7fff001fefd8 = v8698;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t943;
    *(uint8_t*)0x7fff001fefd6 = t944;
    *(uint8_t*)0x7fff001fefd5 = t945;
    *(uint8_t*)0x7fff001fefd4 = t946;
    *(uint8_t*)0x7fff001fefd3 = t947;
    *(uint8_t*)0x7fff001fefd2 = t948;
    *(uint8_t*)0x7fff001fefd1 = t949;
    *(uint64_t*)0x7fff001fefd0 = v8732;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t950;
    *(uint8_t*)0x7fff001fefa6 = t951;
    *(uint8_t*)0x7fff001fefa5 = t952;
    *(uint8_t*)0x7fff001fefa4 = t953;
    *(uint8_t*)0x7fff001fefa3 = t954;
    *(uint8_t*)0x7fff001fefa2 = t955;
    *(uint8_t*)0x7fff001fefa1 = t956;
    *(uint64_t*)0x7fff001fefa0 = v8879;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t957;
    *(uint8_t*)0x7fff001fef9e = t958;
    *(uint8_t*)0x7fff001fef9d = t959;
    *(uint8_t*)0x7fff001fef9c = t960;
    *(uint8_t*)0x7fff001fef9b = t961;
    *(uint8_t*)0x7fff001fef9a = t962;
    *(uint8_t*)0x7fff001fef99 = t963;
    *(uint64_t*)0x7fff001fef98 = v8844;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8933;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t964;
```
