# Devirtualized pseudocode — chain driver_1403fa8d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fa8d8` |
| seed | `0x54bf8a1b81d4a9b8` |
| insns_emulated | `3523` |
| expected_insns | `861` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x479ac6ca5f8ce385` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 6260 |
| stmts after lifting | 2045 |
| constant-only writes before fold | 793 |
| constant-only writes after fold  | 793 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 295 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x9d161c62d658510d
   rcx = 0x8784480b98ff91d7
   rdx = 0x479ac6ca5f8ccf6f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x479ac6ca5f8ce387
```

## CSE common sub-expressions

```
    t1 = (v3089 ^ v3087)
    t2 = (v3091 * v3087)
    t3 = (v3102 >> 0x3c)
    t4 = (v3111 >> 0x20)
    t5 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
    t6 = (v3120 ^ v3098)
    t7 = (v3136 ^ v3134)
    t8 = (v3138 * v3134)
    t9 = (v3149 >> 0x3c)
   t10 = (v3158 >> 0x20)
   t11 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t12 = (v3127 * v3087)
   t13 = (v3167 ^ v3145)
   t14 = (v3178 * v3134)
   t15 = (v3185 ^ v3174)
   t16 = (v3198 ^ v3196)
   t17 = (v3211 * v3196)
   t18 = (v3222 >> 0x3c)
   t19 = (v3231 >> 0x20)
   t20 = (v3233 >> (zext<64>(extract<7:0>(v3224)) & 0x3f))
   t21 = (v3247 ^ v3189)
   t22 = (v3240 ^ v3218)
   t23 = (v3256 * v3196)
   t24 = (v3263 ^ v3174)
   t25 = (v3274 ^ v3267)
   t26 = (v3276 | v3249)
   t27 = (v3292 ^ v3290)
   t28 = (v3294 * v3290)
   t29 = (v3305 >> 0x3c)
   t30 = (v3314 >> 0x20)
   t31 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t32 = (v3323 ^ v3301)
   t33 = (v3330 * v3290)
   t34 = (v3337 ^ v3174)
   t35 = (v3348 ^ v3341)
   t36 = (v3350 | v3283)
   t37 = concat(0x0, ((v3382 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3388)
   t39 = (v3422 ^ v3420)
   t40 = (v3426 * v3420)
   t41 = (v3437 >> 0x3c)
   t42 = (v3446 >> 0x20)
   t43 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t44 = (v3464 ^ v3462)
   t45 = (v3468 * v3462)
   t46 = (v3479 >> 0x3c)
   t47 = (v3488 >> 0x20)
   t48 = (v3490 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t49 = (v3455 ^ v3433)
   t50 = (v3504 * v3420)
   t51 = (v3497 ^ v3475)
   t52 = (v3515 * v3462)
   t53 = (v3522 ^ v3511)
   t54 = (v3533 ^ v3526)
   t55 = (v3557 ^ v3542)
   t56 = (v3559 * v3542)
   t57 = (v3570 >> 0x3c)
   t58 = (v3579 >> 0x20)
   t59 = (v3581 >> (zext<64>(extract<7:0>(v3572)) & 0x3f))
   t60 = (v3588 ^ v3566)
   t61 = (v3595 * v3542)
   t62 = (v3602 ^ v3511)
   t63 = (v3613 ^ v3606)
   t64 = (v3615 | v3535)
   t65 = concat(extract<63:8>(v3466), ((v3647 == 1) ? 0x1 : 0x0))
   t66 = (v3653 ^ v3651)
   t67 = (v3655 * v3651)
   t68 = (v3666 >> 0x3c)
   t69 = (v3675 >> 0x20)
   t70 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t71 = concat(extract<63:8>(v3466), (((v3647 == 1) ? 0x1 : 0x0) & 0x1))
   t72 = (v3684 ^ v3662)
   t73 = (v3698 * v3651)
   t74 = (v3705 ^ v3511)
   t75 = concat(0x0, ((v3724 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3731)
   t77 = zext<?>(v3734)
   t78 = (v3748 ^ v3746)
   t79 = (v3750 * v3746)
   t80 = (v3761 >> 0x3c)
   t81 = (v3770 >> 0x20)
   t82 = (v3772 >> (zext<64>(extract<7:0>(v3763)) & 0x3f))
   t83 = (v3788 ^ v3786)
   t84 = (v3790 * v3786)
   t85 = (v3801 >> 0x3c)
   t86 = (v3810 >> 0x20)
   t87 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t88 = (v3779 ^ v3757)
   t89 = (v3826 * v3746)
   t90 = (v3819 ^ v3797)
   t91 = (v3837 * v3786)
   t92 = (v3833 ^ v3844)
   t93 = (v3855 ^ v3848)
   t94 = (v3866 ^ v3864)
   t95 = (v3868 * v3864)
   t96 = (v3879 >> 0x3c)
   t97 = (v3888 >> 0x20)
   t98 = (v3890 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t99 = (v3897 ^ v3875)
  t100 = (v3904 * v3864)
  t101 = (v3911 ^ v3844)
  t102 = (v3922 ^ v3915)
  t103 = (v3933 ^ v3931)
  t104 = (v3935 * v3931)
  t105 = (v3946 >> 0x3c)
  t106 = (v3955 >> 0x20)
  t107 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
  t108 = (v3924 | v3857)
  t109 = (v3964 ^ v3942)
  t110 = (v3978 * v3931)
  t111 = (v3985 ^ v3844)
  t112 = (v3996 ^ v3989)
  t113 = (v3998 | v3971)
  t114 = concat(0x0, ((v4019 == 1) ? 0x1 : 0x0))
  t115 = (v4093 | v3742)
  t116 = (v4118 | v4125)
  t117 = (v4134 * v4127)
  t118 = (v4142 ^ v4140)
  t119 = (v4144 * v4140)
  t120 = (v4155 >> 0x3c)
  t121 = (v4164 >> 0x20)
  t122 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
  t123 = (v4180 + v4136)
  t124 = (v4173 ^ v4151)
  t125 = (v4192 * v4140)
  t126 = (v4205 ^ v4203)
  t127 = (v4207 * v4203)
  t128 = (v4218 >> 0x3c)
  t129 = (v4227 >> 0x20)
  t130 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
  t131 = (v4236 ^ v4214)
  t132 = (v4243 * v4203)
  t133 = (v4250 ^ v4199)
  t134 = (v4261 + v4254)
  t135 = (v4273 ^ v4271)
  t136 = (v4275 * v4271)
  t137 = (v4286 >> 0x3c)
  t138 = (v4295 >> 0x20)
  t139 = (v4297 >> (zext<64>(extract<7:0>(v4288)) & 0x3f))
  t140 = (v4304 ^ v4282)
  t141 = (v4311 * v4271)
  t142 = (v4318 ^ v4199)
  t143 = (v4331 ^ v4329)
  t144 = (v4344 * v4329)
  t145 = (v4355 >> 0x3c)
  t146 = (v4364 >> 0x20)
  t147 = (v4366 >> (zext<64>(extract<7:0>(v4357)) & 0x3f))
  t148 = (v4380 ^ v4322)
  t149 = (v4373 ^ v4351)
  t150 = (v4389 * v4329)
  t151 = (v4396 ^ v4199)
  t152 = (v4407 ^ v4400)
  t153 = (v4190 * v2051)
  t154 = (v4409 | v4382)
  t155 = concat(0x0, ((v4445 == 1) ? 0x1 : 0x0))
  t156 = (v3744 ^ v4449)
  t157 = (v4451 * v4449)
  t158 = (v4462 >> 0x3c)
  t159 = (v4471 >> 0x20)
  t160 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
  t161 = (v4480 ^ v4458)
  t162 = (v4487 * v4449)
  t163 = (v4494 ^ v4199)
  t164 = concat(0x0, ((v4513 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v4519)
  t166 = (v4520 * v4263)
  t167 = (v4533 ^ v4531)
  t168 = (v4535 * v4531)
  t169 = (v4546 >> 0x3c)
  t170 = (v4555 >> 0x20)
  t171 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
  t172 = (v4564 ^ v4542)
  t173 = (v4571 * v4531)
  t174 = (v4578 ^ v3174)
  t175 = (v4600 - v4527)
  t176 = (v4527 + v4612)
  t177 = (v4628 - v4618)
  t178 = (v4638 + v4630)
  t179 = (v4650 ^ v4648)
  t180 = (v4652 * v4648)
  t181 = (v4663 >> 0x3c)
  t182 = (v4672 >> 0x20)
  t183 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
  t184 = (v4681 ^ v4659)
  t185 = (v4688 * v4648)
  t186 = (v4695 ^ v3511)
  t187 = (v4640 * v4125)
  t188 = (v4618 + v4708)
  t189 = (v4708 + v4612)
  t190 = (v4728 - v4712)
  t191 = (v4699 - v4626)
  t192 = (v4774 - v4720)
  t193 = (v4776 - v4738)
  t194 = (v4792 + v4784)
  t195 = (v4794 * v3742)
  t196 = (v4738 + v4802)
  t197 = (v4808 - v4712)
  t198 = (v4810 - v4806)
  t199 = (v4828 ^ v4826)
  t200 = (v4830 * v4826)
  t201 = (v4841 >> 0x3c)
  t202 = (v4850 >> 0x20)
  t203 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
  t204 = (v4859 ^ v4837)
  t205 = (v4866 * v4826)
  t206 = (v4873 ^ v3844)
  t207 = (v4877 - v4712)
  t208 = (v4884 - v4738)
  t209 = (v4892 - v4802)
  t210 = (v4920 + v4912)
  t211 = (v4761 + v4932)
  t212 = (v4720 + v4945)
  t213 = (v4958 + v4806)
  t214 = (v4974 + v4986)
  t215 = (v5019 * v5015)
  t216 = (v5025 | v4706)
  t217 = (v5027 * v5015)
  t218 = (v5062 * v5060)
  t219 = (v5064 + v5021)
  t220 = (v5045 * v5017)
  t221 = (v5091 * v5015)
  t222 = (v5093 + v5087)
  t223 = zext<?>(v5141)
  t224 = zext<?>(v5144)
  t225 = zext<?>(v5152)
  t226 = zext<?>(v5155)
  t227 = zext<?>(v5163)
  t228 = zext<?>(v5183)
  t229 = zext<?>(v5186)
  t230 = zext<?>(v5197)
  t231 = zext<?>(v5206)
  t232 = (v5216 >> 0x15)
  t233 = zext<?>(v5225)
  t234 = zext<?>(v5228)
  t235 = (v5236 >> 0x14)
  t236 = zext<?>(v5245)
  t237 = zext<?>(v5253)
  t238 = zext<?>(v5264)
  t239 = zext<?>(v5280)
  t240 = zext<?>(v5291)
  t241 = concat(0x0, (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v5334)
  t243 = zext<?>(v5345)
  t244 = zext<?>(v5354)
  t245 = zext<?>(v5367)
  t246 = (v5375 << 0x15)
  t247 = (v5377 | v5308)
  t248 = (v5391 >> 0x2a)
  t249 = zext<?>(v5400)
  t250 = zext<?>(v5403)
  t251 = (v5413 >> 0x29)
  t252 = zext<?>(v5433)
  t253 = zext<?>(v5452)
  t254 = zext<?>(v5468)
  t255 = zext<?>(v5471)
  t256 = zext<?>(v5493)
  t257 = concat(0x0, (((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v5528)
  t259 = zext<?>(v5531)
  t260 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v5542)
  t262 = zext<?>(v5545)
  t263 = zext<?>(v5553)
  t264 = zext<?>(v5561)
  t265 = zext<?>(v5594)
  t266 = (v5595 << 0x2a)
  t267 = (v5384 & v5606)
  t268 = (v5608 | v5599)
  t269 = zext<?>(v5624)
  t270 = (v5632 >> 0x3f)
  t271 = zext<?>(v5643)
  t272 = zext<?>(v5654)
  t273 = concat(extract<63:8>(v5404), (((~(v5664) & ~(v5668)) == 1) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v5404), ((((~(v5664) & ~(v5668)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5634)))
  t275 = concat(0x0, (((v5538 == 1) ? 0x1 : 0x0) & (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, ((((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0) | (((v5538 == 1) ? 0x1 : 0x0) & (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0))))
  t277 = zext<?>(v5697)
  t278 = zext<?>(v5706)
  t279 = concat(extract<63:8>(v5707), ((v5720 == 1) ? 0x1 : 0x0))
  t280 = concat(extract<63:8>(v5707), (((v5720 == 1) ? 0x1 : 0x0) & ((((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0) | (((v5538 == 1) ? 0x1 : 0x0) & (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0)))))
  t281 = concat(extract<63:8>(v5655), (((~(v5733) & ~(v5737)) == 1) ? 0x1 : 0x0))
  t282 = concat(extract<63:8>(v5655), ((((~(v5733) & ~(v5737)) == 1) ? 0x1 : 0x0) | (((v5720 == 1) ? 0x1 : 0x0) & ((((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0) | (((v5538 == 1) ? 0x1 : 0x0) & (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0))))))
  t283 = concat(extract<63:8>(v5655), (((((~(v5733) & ~(v5737)) == 1) ? 0x1 : 0x0) | (((v5720 == 1) ? 0x1 : 0x0) & ((((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0) | (((v5538 == 1) ? 0x1 : 0x0) & (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v5664) & ~(v5668)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5634))))
  t284 = zext<?>(v5756)
  t285 = (v5757 << 0x3f)
  t286 = ((extract<0:0>((v5615 >> 0x3f)) == 0) ? v5615 : (v5615 & (v5615 - 0x8000000000000000)))
  t287 = (v5767 | v5759)
  t288 = concat(extract<63:8>(v5759), 0x22)
  t289 = (v5769 >> 0x22)
  t290 = (v5785 * v5787)
  t291 = (v5778 + v5793)
  t292 = (v5087 - v5803)
  t293 = (v5807 + v5789)
  t294 = (v5827 & v5823)
  t295 = (v5829 + v5829)
  t296 = (v5823 + v5825)
  t297 = (v5844 - v5836)
  t298 = (v5815 * v3742)
  t299 = (v5866 & v5870)
  t300 = (v5852 & v5870)
  t301 = zext<?>(v5888)
  t302 = (v5854 & v5870)
  t303 = concat(0x0, (((~(v5912) & ~(v5916)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v5920)
  t305 = zext<?>(v5936)
  t306 = zext<?>(v5945)
  t307 = zext<?>(v5954)
  t308 = (v5955 << 0x2a)
  t309 = (v5963 + v5896)
  t310 = (v5970 + v5793)
  t311 = (v5978 - v5862)
  t312 = (v5986 - v5803)
  t313 = (v5803 + v5068)
  t314 = (v6002 + v5862)
  t315 = zext<?>(v6032)
  t316 = zext<?>(v6041)
  t317 = zext<?>(v6050)
  t318 = zext<?>(v6061)
  t319 = concat(0x0, ((v6082 == 0) ? 0x1 : 0x0))
  t320 = zext<?>(v6086)
  t321 = concat(0x0, (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v6174)
  t323 = zext<?>(v6185)
  t324 = zext<?>(v6195)
  t325 = zext<?>(v6206)
  t326 = zext<?>(v6215)
  t327 = (v6216 << 0x15)
  t328 = (v6226 | v6102)
  t329 = zext<?>(v6242)
  t330 = zext<?>(v6250)
  t331 = zext<?>(v6258)
  t332 = concat(0x0, ((v6275 == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, ((v6296 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v6300)
  t335 = zext<?>(v6303)
  t336 = zext<?>(v6311)
  t337 = zext<?>(v6319)
  t338 = zext<?>(v6328)
  t339 = concat(0x0, ((v6349 == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v6353)
  t341 = zext<?>(v6356)
  t342 = concat(0x0, (((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0))
  t343 = (v6233 & v6381)
  t344 = zext<?>(v6390)
  t345 = zext<?>(v6400)
  t346 = zext<?>(v6409)
  t347 = (v6410 << 0x2a)
  t348 = (v6383 | v6420)
  t349 = concat(0x0, (((v6296 == 1) ? 0x1 : 0x0) & ((v6082 == 0) ? 0x1 : 0x0)))
  t350 = concat(0x0, (((v6275 == 1) ? 0x1 : 0x0) | (((v6296 == 1) ? 0x1 : 0x0) & ((v6082 == 0) ? 0x1 : 0x0))))
  t351 = zext<?>(v6450)
  t352 = zext<?>(v6460)
  t353 = concat(extract<63:8>(v6461), ((v6476 == 1) ? 0x1 : 0x0))
  t354 = concat(extract<63:8>(v6461), (((v6476 == 1) ? 0x1 : 0x0) & (((v6275 == 1) ? 0x1 : 0x0) | (((v6296 == 1) ? 0x1 : 0x0) & ((v6082 == 0) ? 0x1 : 0x0)))))
  t355 = zext<?>(v6489)
  t356 = zext<?>(v6498)
  t357 = concat(0x1fff, (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0))
  t358 = concat(0x0, (((v6349 == 1) ? 0x1 : 0x0) & (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0)))
  t359 = concat(0x0, ((((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0) | (((v6349 == 1) ? 0x1 : 0x0) & (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0))))
  t360 = zext<?>(v6532)
  t361 = zext<?>(v6541)
  t362 = zext<?>(v6550)
  t363 = zext<?>(v6559)
  t364 = concat(extract<63:8>(v6560), ((v6573 == 1) ? 0x1 : 0x0))
  t365 = concat(extract<63:8>(v6560), (((v6573 == 1) ? 0x1 : 0x0) & ((((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0) | (((v6349 == 1) ? 0x1 : 0x0) & (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0)))))
  t366 = concat(extract<63:8>(v6560), ((((v6573 == 1) ? 0x1 : 0x0) & ((((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0) | (((v6349 == 1) ? 0x1 : 0x0) & (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0)))) | (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0)))
  t367 = concat(extract<63:8>(v6560), (((((v6573 == 1) ? 0x1 : 0x0) & ((((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0) | (((v6349 == 1) ? 0x1 : 0x0) & (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0)))) | (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0)) ^ (((v6476 == 1) ? 0x1 : 0x0) & (((v6275 == 1) ? 0x1 : 0x0) | (((v6296 == 1) ? 0x1 : 0x0) & ((v6082 == 0) ? 0x1 : 0x0))))))
  t368 = zext<?>(v6623)
  t369 = (v6624 << 0x3f)
  t370 = ((extract<0:0>((v6427 >> 0x3f)) == 0) ? v6427 : (v6427 & (v6427 - 0x8000000000000000)))
  t371 = (v6634 | v6626)
  t372 = -(v6681)
  t373 = (v6701 - v6699)
  t374 = (v6703 * v6674)
  t375 = (v6715 - v6699)
  t376 = (v6717 - v6711)
  t377 = (v6744 - v6636)
  t378 = (v6746 * v6737)
  t379 = (v6754 + v6636)
  t380 = (v6809 + v6699)
  t381 = (v6838 - v4626)
  t382 = (v6854 + v6846)
  t383 = (v6856 * v6864)
  t384 = (v6870 - v6866)
  t385 = (v6880 + v6872)
  t386 = (v6866 + v4945)
  t387 = (v6898 + v6890)
  t388 = (v6882 * v6672)
  t389 = (v6900 + v6908)
  t390 = (v6931 + v4582)
  t391 = (v6933 * v3389)
  t392 = (v6959 + v6941)
  t393 = (v6986 * v6864)
  t394 = (v6994 * v6864)
  t395 = (v7006 + v7002)
  t396 = (v7002 - v7016)
  t397 = (v7028 + v7020)
  t398 = (v7030 + 0x2f55c)
  t399 = (v7038 * v6672)
  t400 = (v7020 - v7046)
  t401 = (v7058 + v7050)
  t402 = (v7082 + v7080)
  t403 = (v6988 + v6945)
  t404 = (v7096 + v7016)
  t405 = (v7104 + v7046)
  t406 = (v7136 + v7128)
  t407 = (v7138 + v6575)
  t408 = (v7292 << 0x22)
  t409 = (v7294 | v7188)
  t410 = (v7310 * v7308)
  t411 = (v7316 >> 0x20)
  t412 = (v7325 >> 0x3c)
  t413 = (v7318 >> (zext<64>(extract<7:0>(v7327)) & 0x3f))
  t414 = (v7334 ^ v7312)
  t415 = (v7341 * v7308)
  t416 = (v7348 ^ v7301)
  t417 = concat(extract<63:8>(v7232), 0x0)
  t418 = (v7363 * v7352)
  t419 = (v7369 ^ v7301)
  t420 = (v7371 ^ v7365)
  t421 = (v7385 * v7352)
  t422 = (v7391 - v7387)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v2792)
  t508 = extract<55:48>(v2792)
  t509 = extract<47:40>(v2792)
  t510 = extract<39:32>(v2792)
  t511 = extract<31:24>(v2792)
  t512 = extract<23:16>(v2792)
  t513 = extract<15:8>(v2792)
  t514 = (extract<31:0>(v3386) & 0x1)
  t515 = extract<63:56>(v3389)
  t516 = extract<55:48>(v3389)
  t517 = extract<47:40>(v3389)
  t518 = extract<39:32>(v3389)
  t519 = extract<31:24>(v3388)
  t520 = extract<23:16>(v3388)
  t521 = extract<15:8>(v3388)
  t522 = extract<63:56>(v3466)
  t523 = extract<55:48>(v3466)
  t524 = extract<47:40>(v3466)
  t525 = extract<39:32>(v3466)
  t526 = extract<31:24>(v3466)
  t527 = extract<23:16>(v3466)
  t528 = extract<15:8>(v3466)
  t529 = (v3709 - v3716)
  t530 = (((v3647 == 1) ? 0x1 : 0x0) & 0x1)
  t531 = zext<?>(v3730)
  t532 = (extract<31:0>(v3728) & v3731)
  t533 = extract<63:56>(v3742)
  t534 = extract<55:48>(v3742)
  t535 = extract<47:40>(v3742)
  t536 = extract<39:32>(v3742)
  t537 = extract<31:24>(v3734)
  t538 = extract<23:16>(v3734)
  t539 = extract<15:8>(v3734)
  t540 = extract<63:56>(v3744)
  t541 = extract<55:48>(v3744)
  t542 = extract<47:40>(v3744)
  t543 = extract<39:32>(v3744)
  t544 = extract<31:24>(v3744)
  t545 = extract<23:16>(v3744)
  t546 = extract<15:8>(v3744)
  t547 = extract<63:56>(v4418)
  t548 = extract<55:48>(v4418)
  t549 = extract<47:40>(v4418)
  t550 = extract<39:32>(v4418)
  t551 = extract<31:24>(v4418)
  t552 = extract<23:16>(v4418)
  t553 = extract<15:8>(v4418)
  t554 = (v4498 - v4505)
  t555 = (extract<31:0>(v4517) & extract<31:0>(v4447))
  t556 = extract<63:56>(v4582)
  t557 = extract<55:48>(v4582)
  t558 = extract<47:40>(v4582)
  t559 = extract<39:32>(v4582)
  t560 = extract<31:24>(v4582)
  t561 = extract<23:16>(v4582)
  t562 = extract<15:8>(v4582)
  t563 = extract<63:56>(v4742)
  t564 = extract<55:48>(v4742)
  t565 = extract<47:40>(v4742)
  t566 = extract<39:32>(v4742)
  t567 = extract<31:24>(v4742)
  t568 = extract<23:16>(v4742)
  t569 = extract<15:8>(v4742)
  t570 = extract<63:56>(v4626)
  t571 = extract<55:48>(v4626)
  t572 = extract<47:40>(v4626)
  t573 = extract<39:32>(v4626)
  t574 = extract<31:24>(v4626)
  t575 = extract<23:16>(v4626)
  t576 = extract<15:8>(v4626)
  t577 = extract<63:56>(v4945)
  t578 = extract<55:48>(v4945)
  t579 = extract<47:40>(v4945)
  t580 = extract<39:32>(v4945)
  t581 = extract<31:24>(v4945)
  t582 = extract<23:16>(v4945)
  t583 = extract<15:8>(v4945)
  t584 = extract<63:56>(v4996)
  t585 = extract<55:48>(v4996)
  t586 = extract<47:40>(v4996)
  t587 = extract<39:32>(v4996)
  t588 = extract<31:24>(v4996)
  t589 = extract<23:16>(v4996)
  t590 = extract<15:8>(v4996)
  t591 = extract<63:56>(v5027)
  t592 = extract<55:48>(v5027)
  t593 = extract<47:40>(v5027)
  t594 = extract<39:32>(v5027)
  t595 = extract<31:24>(v5027)
  t596 = extract<23:16>(v5027)
  t597 = extract<15:8>(v5027)
  t598 = extract<63:56>(v5015)
  t599 = extract<55:48>(v5015)
  t600 = extract<47:40>(v5015)
  t601 = extract<39:32>(v5015)
  t602 = extract<31:24>(v5015)
  t603 = extract<23:16>(v5015)
  t604 = extract<15:8>(v5015)
  t605 = extract<63:56>(v5068)
  t606 = extract<55:48>(v5068)
  t607 = extract<47:40>(v5068)
  t608 = extract<39:32>(v5068)
  t609 = extract<31:24>(v5068)
  t610 = extract<23:16>(v5068)
  t611 = extract<15:8>(v5068)
  t612 = extract<63:56>(v5097)
  t613 = extract<55:48>(v5097)
  t614 = extract<47:40>(v5097)
  t615 = extract<39:32>(v5097)
  t616 = extract<31:24>(v5097)
  t617 = extract<23:16>(v5097)
  t618 = extract<15:8>(v5097)
  t619 = extract<31:0>(v5139)
  t620 = (v5141 & 0x1fffff)
  t621 = (v5152 & 0x2b610)
  t622 = (v5155 + v5155)
  t623 = extract<63:56>(v5164)
  t624 = extract<55:48>(v5164)
  t625 = extract<47:40>(v5164)
  t626 = extract<39:32>(v5164)
  t627 = extract<31:24>(v5163)
  t628 = extract<23:16>(v5163)
  t629 = extract<15:8>(v5163)
  t630 = (v5183 - v5163)
  t631 = (v5186 + 0x12b610)
  t632 = (v5197 & 0x1fffff)
  t633 = extract<31:0>(v5218)
  t634 = (v5225 & 0x1fffff)
  t635 = (extract<31:0>(v5238) & 0x2da5)
  t636 = (0x12b610 + extract<31:0>(v5139))
  t637 = (v5253 & 0x1fffff)
  t638 = (v5264 - v5144)
  t639 = (extract<31:0>(v5218) + zext<?>(v5274))
  t640 = (v5280 - v5245)
  t641 = (v5206 - v5264)
  t642 = extract<63:56>(v5214)
  t643 = extract<55:48>(v5214)
  t644 = extract<47:40>(v5214)
  t645 = extract<39:32>(v5214)
  t646 = extract<31:24>(v5206)
  t647 = extract<23:16>(v5206)
  t648 = extract<15:8>(v5206)
  t649 = (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0)
  t650 = extract<31:0>(v5323)
  t651 = (v5291 - extract<31:0>(v5323))
  t652 = (v5334 + 0x16d2)
  t653 = (v5280 + 0x16d2)
  t654 = (v5345 & 0x1fffff)
  t655 = extract<31:0>(v5393)
  t656 = (v5400 & 0x1fffff)
  t657 = extract<63:56>(v5415)
  t658 = extract<55:48>(v5415)
  t659 = extract<47:40>(v5415)
  t660 = extract<39:32>(v5415)
  t661 = extract<31:24>(v5415)
  t662 = extract<23:16>(v5415)
  t663 = extract<15:8>(v5415)
  t664 = (extract<31:0>(v5415) & 0x1e37ea)
  t665 = extract<63:56>(v5434)
  t666 = extract<55:48>(v5434)
  t667 = extract<47:40>(v5434)
  t668 = extract<39:32>(v5434)
  t669 = extract<31:24>(v5433)
  t670 = extract<23:16>(v5433)
  t671 = extract<15:8>(v5433)
  t672 = (v5354 & 0x1fffff)
  t673 = (v5452 - v5228)
  t674 = (v5468 + zext<?>(v5462))
  t675 = extract<63:56>(v5472)
  t676 = extract<55:48>(v5472)
  t677 = extract<47:40>(v5472)
  t678 = extract<39:32>(v5472)
  t679 = extract<31:24>(v5471)
  t680 = extract<23:16>(v5471)
  t681 = extract<15:8>(v5471)
  t682 = (v5471 - v5433)
  t683 = (v5367 - v5452)
  t684 = (v5245 + v5528)
  t685 = extract<31:0>(v5540)
  t686 = (v5542 & v5528)
  t687 = (v5545 | extract<31:0>(v5519))
  t688 = (v5493 - v5553)
  t689 = extract<63:56>(v5562)
  t690 = extract<55:48>(v5562)
  t691 = extract<47:40>(v5562)
  t692 = extract<39:32>(v5562)
  t693 = extract<31:24>(v5561)
  t694 = extract<23:16>(v5561)
  t695 = extract<15:8>(v5561)
  t696 = extract<63:56>(v5554)
  t697 = extract<55:48>(v5554)
  t698 = extract<47:40>(v5554)
  t699 = extract<39:32>(v5554)
  t700 = extract<31:24>(v5553)
  t701 = extract<23:16>(v5553)
  t702 = extract<15:8>(v5553)
  t703 = extract<31:0>((v5562 + v5592))
  t704 = (v5594 & 0x1fffff)
  t705 = (0xf1bf5 + v5471)
  t706 = (v5643 & 0x1fffff)
  t707 = (v5403 - v5654)
  t708 = (v5433 + v5553)
  t709 = -(v5697)
  t710 = (v5706 & 0x1fffff)
  t711 = (v5624 - v5654)
  t712 = (((((~(v5733) & ~(v5737)) == 1) ? 0x1 : 0x0) | (((v5720 == 1) ? 0x1 : 0x0) & ((((~(v5513) & ~(v5517)) == 1) ? 0x1 : 0x0) | (((v5538 == 1) ? 0x1 : 0x0) & (((~(v5302) & ~(v5306)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v5664) & ~(v5668)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5634)))
  t713 = zext<?>(v5755)
  t714 = (extract<31:0>(v5886) & 0x4e8f2)
  t715 = (v5896 - v5879)
  t716 = (extract<31:0>(v5918) | v5888)
  t717 = (v5879 - v5872)
  t718 = (extract<31:0>(v5393) + zext<?>(v5930))
  t719 = (v5936 - v5920)
  t720 = (v5945 + 0x27479)
  t721 = -(v5163)
  t722 = (v6032 + extract<31:0>(v5868))
  t723 = (v6041 + 0x12b60f)
  t724 = (v6050 & 0x1fffff)
  t725 = (v6061 - 0x1fffff)
  t726 = (v5291 + extract<31:0>(v6084))
  t727 = (v5206 - v6061)
  t728 = extract<63:56>(v6131)
  t729 = extract<55:48>(v6131)
  t730 = extract<47:40>(v6131)
  t731 = extract<39:32>(v6131)
  t732 = extract<31:24>(v6131)
  t733 = extract<23:16>(v6131)
  t734 = extract<15:8>(v6131)
  t735 = extract<63:56>(v6144)
  t736 = extract<55:48>(v6144)
  t737 = extract<47:40>(v6144)
  t738 = extract<39:32>(v6144)
  t739 = extract<31:24>(v6144)
  t740 = extract<23:16>(v6144)
  t741 = extract<15:8>(v6144)
  t742 = (v6086 - v5528)
  t743 = (v5345 | 0x1fff)
  t744 = (v6174 + 0x36d1)
  t745 = (v6195 - extract<31:0>(v6112))
  t746 = (v6206 - v6185)
  t747 = (v6174 & 0x1fffff)
  t748 = (v6195 & 0x1fffff)
  t749 = (v6215 & 0x1fffff)
  t750 = (v6250 - 0x1fff)
  t751 = (v6242 - 0x1fe92e)
  t752 = extract<31:0>(v6298)
  t753 = (v6300 & extract<31:0>(v6084))
  t754 = (v6303 | extract<31:0>(v6281))
  t755 = (v6185 + extract<31:0>(v6112))
  t756 = -(v6319)
  t757 = (v6328 & 0x1fffff)
  t758 = extract<31:0>(v6351)
  t759 = (v6353 & extract<31:0>(v6112))
  t760 = (v6258 - v6250)
  t761 = (v6356 | extract<31:0>(v6379))
  t762 = (v5561 + v6311)
  t763 = (v6311 - v6390)
  t764 = (v6409 & 0x1fffff)
  t765 = (v6400 & 0x1fffff)
  t766 = (v6460 - 0x10e40b)
  t767 = (v6400 + 0xf1bf5)
  t768 = (v6489 & 0x1fffff)
  t769 = (v6450 - v6498)
  t770 = (v5433 - v5471)
  t771 = (v6532 + v5553)
  t772 = (v6541 - v6390)
  t773 = (v6550 & 0x1fffff)
  t774 = (v6559 - 0xf1bf5)
  t775 = extract<63:56>(v6575)
  t776 = extract<55:48>(v6575)
  t777 = extract<47:40>(v6575)
  t778 = extract<39:32>(v6575)
  t779 = extract<31:24>(v6575)
  t780 = extract<23:16>(v6575)
  t781 = extract<15:8>(v6575)
  t782 = extract<63:56>(v6022)
  t783 = extract<55:48>(v6022)
  t784 = extract<47:40>(v6022)
  t785 = extract<39:32>(v6022)
  t786 = extract<31:24>(v6022)
  t787 = extract<23:16>(v6022)
  t788 = extract<15:8>(v6022)
  t789 = (((((v6573 == 1) ? 0x1 : 0x0) & ((((~(v6373) & ~(v6377)) == 1) ? 0x1 : 0x0) | (((v6349 == 1) ? 0x1 : 0x0) & (((~(v6106) & ~(v6110)) == 1) ? 0x1 : 0x0)))) | (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0)) ^ (((v6476 == 1) ? 0x1 : 0x0) & (((v6275 == 1) ? 0x1 : 0x0) | (((v6296 == 1) ? 0x1 : 0x0) & ((v6082 == 0) ? 0x1 : 0x0)))))
  t790 = zext<?>(v6622)
  t791 = extract<63:56>(v6758)
  t792 = extract<55:48>(v6758)
  t793 = extract<47:40>(v6758)
  t794 = extract<39:32>(v6758)
  t795 = extract<31:24>(v6758)
  t796 = extract<23:16>(v6758)
  t797 = extract<15:8>(v6758)
  t798 = extract<63:56>(v6777)
  t799 = extract<55:48>(v6777)
  t800 = extract<47:40>(v6777)
  t801 = extract<39:32>(v6777)
  t802 = extract<31:24>(v6777)
  t803 = extract<23:16>(v6777)
  t804 = extract<15:8>(v6777)
  t805 = extract<63:56>(v6790)
  t806 = extract<55:48>(v6790)
  t807 = extract<47:40>(v6790)
  t808 = extract<39:32>(v6790)
  t809 = extract<31:24>(v6790)
  t810 = extract<23:16>(v6790)
  t811 = extract<15:8>(v6790)
  t812 = extract<63:56>(v6817)
  t813 = extract<55:48>(v6817)
  t814 = extract<47:40>(v6817)
  t815 = extract<39:32>(v6817)
  t816 = extract<31:24>(v6817)
  t817 = extract<23:16>(v6817)
  t818 = extract<15:8>(v6817)
  t819 = extract<63:56>(v6912)
  t820 = extract<55:48>(v6912)
  t821 = extract<47:40>(v6912)
  t822 = extract<39:32>(v6912)
  t823 = extract<31:24>(v6912)
  t824 = extract<23:16>(v6912)
  t825 = extract<15:8>(v6912)
  t826 = extract<63:56>(v6967)
  t827 = extract<55:48>(v6967)
  t828 = extract<47:40>(v6967)
  t829 = extract<39:32>(v6967)
  t830 = extract<31:24>(v6967)
  t831 = extract<23:16>(v6967)
  t832 = extract<15:8>(v6967)
  t833 = extract<63:56>(v7202)
  t834 = extract<55:48>(v7202)
  t835 = extract<47:40>(v7202)
  t836 = extract<39:32>(v7202)
  t837 = extract<31:24>(v7202)
  t838 = extract<23:16>(v7202)
  t839 = extract<15:8>(v7202)
  t840 = extract<63:56>(v7232)
  t841 = extract<55:48>(v7232)
  t842 = extract<47:40>(v7232)
  t843 = extract<39:32>(v7232)
  t844 = extract<31:24>(v7232)
  t845 = extract<23:16>(v7232)
  t846 = extract<15:8>(v7232)
  t847 = extract<7:0>(v7387)
  t848 = (0x2 * extract<7:0>(v7387))
  t849 = (0x3 * extract<7:0>(v7387))
  t850 = (0x4 * extract<7:0>(v7387))
  t851 = (0x5 * extract<7:0>(v7387))
  t852 = (0x6 * extract<7:0>(v7387))
  t853 = (0x7 * extract<7:0>(v7387))
  t854 = (0x8 * extract<7:0>(v7387))
  t855 = (0x9 * extract<7:0>(v7387))
  t856 = (0xa * extract<7:0>(v7387))
  t857 = (0xb * extract<7:0>(v7387))
  t858 = (0xc * extract<7:0>(v7387))
  t859 = (0xd * extract<7:0>(v7387))
  t860 = (0xe * extract<7:0>(v7387))
  t861 = (0xf * extract<7:0>(v7387))
  t862 = (0x10 * extract<7:0>(v7387))
  t863 = (0x11 * extract<7:0>(v7387))
  t864 = (0x12 * extract<7:0>(v7387))
  t865 = (0x13 * extract<7:0>(v7387))
  t866 = (0x14 * extract<7:0>(v7387))
  t867 = (0x15 * extract<7:0>(v7387))
  t868 = (0x16 * extract<7:0>(v7387))
  t869 = (0x17 * extract<7:0>(v7387))
  t870 = (0x18 * extract<7:0>(v7387))
  t871 = (0x19 * extract<7:0>(v7387))
  t872 = (0x1a * extract<7:0>(v7387))
  t873 = (0x1b * extract<7:0>(v7387))
  t874 = (0x1c * extract<7:0>(v7387))
  t875 = (0x1d * extract<7:0>(v7387))
  t876 = (0x1e * extract<7:0>(v7387))
  t877 = (0x1f * extract<7:0>(v7387))
  t878 = (0x20 * extract<7:0>(v7387))
  t879 = (0x21 * extract<7:0>(v7387))
  t880 = (0x22 * extract<7:0>(v7387))
  t881 = (0x23 * extract<7:0>(v7387))
  t882 = (0x24 * extract<7:0>(v7387))
  t883 = (0x25 * extract<7:0>(v7387))
  t884 = (0x26 * extract<7:0>(v7387))
  t885 = (0x27 * extract<7:0>(v7387))
  t886 = (0x28 * extract<7:0>(v7387))
  t887 = (0x29 * extract<7:0>(v7387))
  t888 = (0x2a * extract<7:0>(v7387))
  t889 = (0x2b * extract<7:0>(v7387))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f77900: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14170964f: mov rbp, rsp
    rbp = v2770;

    // 0x141709659: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x14170965e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141709666: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14170969a: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1417096a2: mov r15, r12
    r15 = v2673;

    // 0x1417096d3: imul rdi, rsi
    rdi = v2891;

    // 0x14170975c: add rcx, rdi
    rcx = v3041;

    // 0x141709783: mov r9, rbx
    r9 = v2792;

    // 0x141709786: xor r9, r8
    r9 = t1;

    // 0x141709789: imul r9, r8
    r9 = t2;

    // 0x14170978d: mov rcx, r9
    rcx = v3098;

    // 0x141709790: shr rcx, 0x3c
    rcx = t3;

    // 0x141709794: mov r12, r9
    r12 = v3098;

    // 0x141709797: shr r12, 0x20
    r12 = t4;

    // 0x14170979b: shr r12, cl
    r12 = t5;

    // 0x14170979e: xor r12, r9
    r12 = t6;

    // 0x1417097ab: mov r11, rbx
    r11 = v2792;

    // 0x1417097ae: xor r11, r10
    r11 = t7;

    // 0x1417097b1: imul r11, r10
    r11 = t8;

    // 0x1417097b5: mov rcx, r11
    rcx = v3145;

    // 0x1417097b8: shr rcx, 0x3c
    rcx = t9;

    // 0x1417097bc: mov r9, r11
    r9 = v3145;

    // 0x1417097bf: shr r9, 0x20
    r9 = t10;

    // 0x1417097c3: shr r9, cl
    r9 = t11;

    // 0x1417097c6: imul r12, r8
    r12 = t12;

    // 0x1417097ca: xor r9, r11
    r9 = t13;

    // 0x1417097cd: imul r9, r10
    r9 = t14;

    // 0x1417097d1: xor r9, r12
    r9 = t15;

    // 0x1417097de: mov r10, rbx
    r10 = v2792;

    // 0x1417097e8: xor r10, r8
    r10 = t16;

    // 0x1417097eb: imul r10, r8
    r10 = t17;

    // 0x1417097ef: mov rcx, r10
    rcx = v3218;

    // 0x1417097f2: shr rcx, 0x3c
    rcx = t18;

    // 0x1417097f6: mov r11, r10
    r11 = v3218;

    // 0x1417097f9: shr r11, 0x20
    r11 = t19;

    // 0x1417097fd: shr r11, cl
    r11 = t20;

    // 0x14170980a: xor rcx, r9
    rcx = t21;

    // 0x14170980d: xor r11, r10
    r11 = t22;

    // 0x141709810: imul r11, r8
    r11 = t23;

    // 0x141709814: xor r11, r12
    r11 = t24;

    // 0x141709821: xor r8, r11
    r8 = t25;

    // 0x141709824: or r8, rcx
    r8 = t26;

    // 0x141709831: mov r10, rbx
    r10 = v2792;

    // 0x141709834: xor r10, r9
    r10 = t27;

    // 0x141709837: imul r10, r9
    r10 = t28;

    // 0x14170983b: mov rcx, r10
    rcx = v3301;

    // 0x14170983e: shr rcx, 0x3c
    rcx = t29;

    // 0x141709842: mov r11, r10
    r11 = v3301;

    // 0x141709845: shr r11, 0x20
    r11 = t30;

    // 0x141709849: shr r11, cl
    r11 = t31;

    // 0x14170984c: xor r11, r10
    r11 = t32;

    // 0x14170984f: imul r11, r9
    r11 = t33;

    // 0x141709853: xor r11, r12
    r11 = t34;

    // 0x141709860: xor rcx, r11
    rcx = t35;

    // 0x14170986c: or rcx, r8
    rcx = t36;

    // 0x141709874: sete al
    rax = t37;

    // 0x141709877: and eax, edi
    rax = t38;

    // 0x141709881: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x141709892: mov r8, rcx
    r8 = v3418;

    // 0x141709895: mov r11, rcx
    r11 = v3418;

    // 0x141709898: xor r8, rdi
    r8 = t39;

    // 0x14170989b: imul r8, rdi
    r8 = t40;

    // 0x14170989f: mov rcx, r8
    rcx = v3433;

    // 0x1417098a2: shr rcx, 0x3c
    rcx = t41;

    // 0x1417098a6: mov r13, r8
    r13 = v3433;

    // 0x1417098a9: shr r13, 0x20
    r13 = t42;

    // 0x1417098ad: shr r13, cl
    r13 = t43;

    // 0x1417098ba: mov r10, r11
    r10 = v3424;

    // 0x1417098bd: mov rbx, r11
    rbx = v3424;

    // 0x1417098c0: xor r10, r9
    r10 = t44;

    // 0x1417098c3: imul r10, r9
    r10 = t45;

    // 0x1417098c7: mov rcx, r10
    rcx = v3475;

    // 0x1417098ca: shr rcx, 0x3c
    rcx = t46;

    // 0x1417098ce: mov r11, r10
    r11 = v3475;

    // 0x1417098d1: shr r11, 0x20
    r11 = t47;

    // 0x1417098d5: shr r11, cl
    r11 = t48;

    // 0x1417098d8: xor r13, r8
    r13 = t49;

    // 0x1417098db: imul r13, rdi
    r13 = t50;

    // 0x1417098df: xor r11, r10
    r11 = t51;

    // 0x1417098e2: imul r11, r9
    r11 = t52;

    // 0x1417098e6: xor r11, r13
    r11 = t53;

    // 0x1417098f3: xor r8, r11
    r8 = t54;

    // 0x141709900: mov r11, rbx
    r11 = v3466;

    // 0x141709907: mov r9, rbx
    r9 = v3466;

    // 0x14170990a: xor r9, rdi
    r9 = t55;

    // 0x14170990d: imul r9, rdi
    r9 = t56;

    // 0x141709911: mov rcx, r9
    rcx = v3566;

    // 0x141709914: shr rcx, 0x3c
    rcx = t57;

    // 0x141709918: mov r10, r9
    r10 = v3566;

    // 0x14170991b: shr r10, 0x20
    r10 = t58;

    // 0x14170991f: shr r10, cl
    r10 = t59;

    // 0x141709922: xor r10, r9
    r10 = t60;

    // 0x141709925: imul r10, rdi
    r10 = t61;

    // 0x141709929: xor r10, r13
    r10 = t62;

    // 0x141709936: xor rcx, r10
    rcx = t63;

    // 0x141709943: or rcx, r8
    rcx = t64;

    // 0x141709946: sete bl
    rbx = t65;

    // 0x141709953: mov r9, r11
    r9 = v3544;

    // 0x141709956: xor r9, r8
    r9 = t66;

    // 0x141709959: imul r9, r8
    r9 = t67;

    // 0x14170995d: mov rcx, r9
    rcx = v3662;

    // 0x141709960: shr rcx, 0x3c
    rcx = t68;

    // 0x141709964: mov r10, r9
    r10 = v3662;

    // 0x141709967: shr r10, 0x20
    r10 = t69;

    // 0x14170996b: shr r10, cl
    r10 = t70;

    // 0x14170996e: and bl, sil
    rbx = t71;

    // 0x141709971: xor r10, r9
    r10 = t72;

    // 0x141709974: imul r10, r8
    r10 = t73;

    // 0x141709978: xor r10, r13
    r10 = t74;

    // 0x14170998d: sete sil
    rsi = t75;

    // 0x141709991: movzx ecx, bl
    rcx = t76;

    // 0x141709994: and esi, ecx
    rsi = t77;

    // 0x141709996: mov rbx, rsi
    rbx = v3735;

    // 0x141709999: mov rax, qword ptr [r15 + 0x50]
    rax = v2054;

    // 0x1417099a7: mov r9, rax
    r9 = v3744;

    // 0x1417099aa: xor r9, rsi
    r9 = t78;

    // 0x1417099ad: imul r9, rsi
    r9 = t79;

    // 0x1417099b1: mov rcx, r9
    rcx = v3757;

    // 0x1417099b4: shr rcx, 0x3c
    rcx = t80;

    // 0x1417099b8: mov r8, r9
    r8 = v3757;

    // 0x1417099bb: shr r8, 0x20
    r8 = t81;

    // 0x1417099bf: shr r8, cl
    r8 = t82;

    // 0x1417099cc: mov r11, rax
    r11 = v3744;

    // 0x1417099cf: xor r11, r10
    r11 = t83;

    // 0x1417099d2: imul r11, r10
    r11 = t84;

    // 0x1417099d6: mov rcx, r11
    rcx = v3797;

    // 0x1417099d9: shr rcx, 0x3c
    rcx = t85;

    // 0x1417099dd: mov r15, r11
    r15 = v3797;

    // 0x1417099e0: shr r15, 0x20
    r15 = t86;

    // 0x1417099e4: shr r15, cl
    r15 = t87;

    // 0x1417099e7: xor r8, r9
    r8 = t88;

    // 0x1417099ea: imul r8, rsi
    r8 = t89;

    // 0x1417099ee: xor r15, r11
    r15 = t90;

    // 0x1417099f1: imul r15, r10
    r15 = t91;

    // 0x1417099f5: xor r8, r15
    r8 = t92;

    // 0x141709a02: xor rsi, r8
    rsi = t93;

    // 0x141709a0f: mov r9, rax
    r9 = v3744;

    // 0x141709a12: xor r9, r8
    r9 = t94;

    // 0x141709a15: imul r9, r8
    r9 = t95;

    // 0x141709a19: mov rcx, r9
    rcx = v3875;

    // 0x141709a1c: shr rcx, 0x3c
    rcx = t96;

    // 0x141709a20: mov r10, r9
    r10 = v3875;

    // 0x141709a23: shr r10, 0x20
    r10 = t97;

    // 0x141709a27: shr r10, cl
    r10 = t98;

    // 0x141709a2a: xor r10, r9
    r10 = t99;

    // 0x141709a2d: imul r10, r8
    r10 = t100;

    // 0x141709a31: xor r10, r15
    r10 = t101;

    // 0x141709a3e: xor r8, r10
    r8 = t102;

    // 0x141709a4b: mov r10, rax
    r10 = v3744;

    // 0x141709a4e: xor r10, r9
    r10 = t103;

    // 0x141709a51: imul r10, r9
    r10 = t104;

    // 0x141709a55: mov rcx, r10
    rcx = v3942;

    // 0x141709a58: shr rcx, 0x3c
    rcx = t105;

    // 0x141709a5c: mov r11, r10
    r11 = v3942;

    // 0x141709a5f: shr r11, 0x20
    r11 = t106;

    // 0x141709a63: shr r11, cl
    r11 = t107;

    // 0x141709a66: or r8, rsi
    r8 = t108;

    // 0x141709a69: xor r11, r10
    r11 = t109;

    // 0x141709a6c: imul r11, r9
    r11 = t110;

    // 0x141709a70: xor r11, r15
    r11 = t111;

    // 0x141709a7d: xor rcx, r11
    rcx = t112;

    // 0x141709a85: or rcx, r8
    rcx = t113;

    // 0x141709a8d: sete cl
    rcx = t114;

    // 0x141709a9e: mov rsi, rcx
    rsi = v4025;

    // 0x141709aa1: or rsi, rdx
    rsi = v4043;

    // 0x141709ab0: mov r11, qword ptr [rbp - 0x30]
    r11 = v3359;

    // 0x141709ab4: mov rcx, r11
    rcx = v4089;

    // 0x141709abe: or rcx, rbx
    rcx = t115;

    // 0x141709ac1: or rcx, rsi
    rcx = v4111;

    // 0x141709ac4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3389;

    // 0x141709ac8: or rcx, rbx
    rcx = t116;

    // 0x141709ad5: imul rsi, rcx
    rsi = t117;

    // 0x141709ae3: mov r8, rax
    r8 = v3744;

    // 0x141709ae6: xor r8, rdi
    r8 = t118;

    // 0x141709ae9: imul r8, rdi
    r8 = t119;

    // 0x141709aed: mov rcx, r8
    rcx = v4151;

    // 0x141709af0: shr rcx, 0x3c
    rcx = t120;

    // 0x141709af4: mov rdx, r8
    rdx = v4151;

    // 0x141709af7: shr rdx, 0x20
    rdx = t121;

    // 0x141709afb: shr rdx, cl
    rdx = t122;

    // 0x141709b08: add rcx, rsi
    rcx = t123;

    // 0x141709b0b: mov r14, rcx
    r14 = v4182;

    // 0x141709b0e: xor rdx, r8
    rdx = t124;

    // 0x141709b11: imul rdx, rdi
    rdx = t125;

    // 0x141709b1f: mov rdi, rax
    rdi = v3744;

    // 0x141709b22: xor rdi, rsi
    rdi = t126;

    // 0x141709b25: imul rdi, rsi
    rdi = t127;

    // 0x141709b29: mov rcx, rdi
    rcx = v4214;

    // 0x141709b2c: shr rcx, 0x3c
    rcx = t128;

    // 0x141709b30: mov r8, rdi
    r8 = v4214;

    // 0x141709b33: shr r8, 0x20
    r8 = t129;

    // 0x141709b37: shr r8, cl
    r8 = t130;

    // 0x141709b3a: xor r8, rdi
    r8 = t131;

    // 0x141709b3d: imul r8, rsi
    r8 = t132;

    // 0x141709b41: xor r8, rdx
    r8 = t133;

    // 0x141709b4e: add rsi, r8
    rsi = t134;

    // 0x141709b5b: mov r9, rax
    r9 = v3744;

    // 0x141709b5e: xor r9, r8
    r9 = t135;

    // 0x141709b61: imul r9, r8
    r9 = t136;

    // 0x141709b65: mov rcx, r9
    rcx = v4282;

    // 0x141709b68: shr rcx, 0x3c
    rcx = t137;

    // 0x141709b6c: mov rdi, r9
    rdi = v4282;

    // 0x141709b6f: shr rdi, 0x20
    rdi = t138;

    // 0x141709b73: shr rdi, cl
    rdi = t139;

    // 0x141709b76: xor rdi, r9
    rdi = t140;

    // 0x141709b79: imul rdi, r8
    rdi = t141;

    // 0x141709b7d: xor rdi, rdx
    rdi = t142;

    // 0x141709b8a: mov r9, rax
    r9 = v3744;

    // 0x141709b91: xor r9, r8
    r9 = t143;

    // 0x141709b94: imul r9, r8
    r9 = t144;

    // 0x141709b98: mov rcx, r9
    rcx = v4351;

    // 0x141709b9b: shr rcx, 0x3c
    rcx = t145;

    // 0x141709b9f: mov r10, r9
    r10 = v4351;

    // 0x141709ba2: shr r10, 0x20
    r10 = t146;

    // 0x141709ba6: shr r10, cl
    r10 = t147;

    // 0x141709bb3: xor rcx, rdi
    rcx = t148;

    // 0x141709bb6: xor r10, r9
    r10 = t149;

    // 0x141709bb9: imul r10, r8
    r10 = t150;

    // 0x141709bbd: xor r10, rdx
    r10 = t151;

    // 0x141709bca: xor r8, r10
    r8 = t152;

    // 0x141709bcd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2849;

    // 0x141709bd1: imul r14, qword ptr [rdi + 0xe8]
    r14 = t153;

    // 0x141709be2: or r8, rcx
    r8 = t154;

    // 0x141709be5: sete dil
    rdi = t155;

    // 0x141709bf3: xor rax, r8
    rax = t156;

    // 0x141709bf6: imul rax, r8
    rax = t157;

    // 0x141709bfa: mov rcx, rax
    rcx = v4458;

    // 0x141709bfd: shr rcx, 0x3c
    rcx = t158;

    // 0x141709c01: mov r10, rax
    r10 = v4458;

    // 0x141709c04: shr r10, 0x20
    r10 = t159;

    // 0x141709c08: shr r10, cl
    r10 = t160;

    // 0x141709c0b: xor r10, rax
    r10 = t161;

    // 0x141709c0e: imul r10, r8
    r10 = t162;

    // 0x141709c12: xor r10, rdx
    r10 = t163;

    // 0x141709c27: sete al
    rax = t164;

    // 0x141709c2a: and eax, edi
    rax = t165;

    // 0x141709c2c: imul rax, rsi
    rax = t166;

    // 0x141709c3a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x141709c41: xor rsi, rdx
    rsi = t167;

    // 0x141709c44: imul rsi, rdx
    rsi = t168;

    // 0x141709c48: mov rcx, rsi
    rcx = v4542;

    // 0x141709c4b: shr rcx, 0x3c
    rcx = t169;

    // 0x141709c4f: mov rdi, rsi
    rdi = v4542;

    // 0x141709c52: shr rdi, 0x20
    rdi = t170;

    // 0x141709c56: shr rdi, cl
    rdi = t171;

    // 0x141709c59: xor rdi, rsi
    rdi = t172;

    // 0x141709c5c: imul rdi, rdx
    rdi = t173;

    // 0x141709c60: xor rdi, r12
    rdi = t174;

    // 0x141709c74: mov rcx, rax
    rcx = v4527;

    // 0x141709c77: sub rdx, rax
    rdx = t175;

    // 0x141709c7a: imul rdx, r11
    rdx = v4604;

    // 0x141709c7e: mov r12, r11
    r12 = v4089;

    // 0x141709c81: add rax, rdx
    rax = t176;

    // 0x141709c84: mov r8, rcx
    r8 = v4602;

    // 0x141709c87: mov rcx, rdi
    rcx = v4582;

    // 0x141709c8a: sub rcx, rax
    rcx = t177;

    // 0x141709c97: add r14, rcx
    r14 = t178;

    // 0x141709ca4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3466;

    // 0x141709ca8: xor rdi, rsi
    rdi = t179;

    // 0x141709cab: imul rdi, rsi
    rdi = t180;

    // 0x141709caf: mov rcx, rdi
    rcx = v4659;

    // 0x141709cb2: shr rcx, 0x3c
    rcx = t181;

    // 0x141709cb6: mov r9, rdi
    r9 = v4659;

    // 0x141709cb9: shr r9, 0x20
    r9 = t182;

    // 0x141709cbd: shr r9, cl
    r9 = t183;

    // 0x141709cc0: xor r9, rdi
    r9 = t184;

    // 0x141709cc3: imul r9, rsi
    r9 = t185;

    // 0x141709cc7: xor r9, r13
    r9 = t186;

    // 0x141709cca: mov r13, rbx
    r13 = v4125;

    // 0x141709ccd: imul r14, rbx
    r14 = t187;

    // 0x141709cd1: add rax, r14
    rax = t188;

    // 0x141709cd4: add r14, rdx
    r14 = t189;

    // 0x141709ce1: sub rdi, rax
    rdi = t190;

    // 0x141709ce4: imul rdi, qword ptr [rbp - 0x40]
    rdi = v4730;

    // 0x141709ce9: sub r9, r8
    r9 = t191;

    // 0x141709cf3: mov rbx, r8
    rbx = v4626;

    // 0x141709cfd: mov rcx, r9
    rcx = v4742;

    // 0x141709d00: sub rcx, r14
    rcx = t192;

    // 0x141709d03: sub rcx, rdi
    rcx = t193;

    // 0x141709d10: add r8, rcx
    r8 = t194;

    // 0x141709d13: imul r8, qword ptr [rbp - 0x38]
    r8 = t195;

    // 0x141709d18: lea rdx, [rdi + r8]
    rdx = t196;

    // 0x141709d26: sub rsi, rax
    rsi = t197;

    // 0x141709d29: sub rsi, rdx
    rsi = t198;

    // 0x141709d36: mov r10, qword ptr [rbp - 0x60]
    r10 = v3744;

    // 0x141709d3a: xor r10, r9
    r10 = t199;

    // 0x141709d3d: imul r10, r9
    r10 = t200;

    // 0x141709d41: mov rcx, r10
    rcx = v4837;

    // 0x141709d44: shr rcx, 0x3c
    rcx = t201;

    // 0x141709d48: mov r11, r10
    r11 = v4837;

    // 0x141709d4b: shr r11, 0x20
    r11 = t202;

    // 0x141709d4f: shr r11, cl
    r11 = t203;

    // 0x141709d52: xor r11, r10
    r11 = t204;

    // 0x141709d55: imul r11, r9
    r11 = t205;

    // 0x141709d59: xor r11, r15
    r11 = t206;

    // 0x141709d5c: sub r11, rax
    r11 = t207;

    // 0x141709d5f: sub r11, rdi
    r11 = t208;

    // 0x141709d62: sub r11, r8
    r11 = t209;

    // 0x141709d6a: sub r11, rsi
    r11 = v4900;

    // 0x141709d77: add rax, r11
    rax = t210;

    // 0x141709d7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2849;

    // 0x141709d7e: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x141709d88: lea rdi, [rbx + rcx]
    rdi = t211;

    // 0x141709d93: add r14, rdi
    r14 = t212;

    // 0x141709d96: add r14, rdx
    r14 = t213;

    // 0x141709d99: add r14, rsi
    r14 = v4966;

    // 0x141709dab: add r14, rcx
    r14 = t214;

    // 0x141709dae: add r14, rax
    r14 = v4988;

    // 0x141709db8: mov rdi, qword ptr [r8 + 8]
    rdi = v2048;

    // 0x141709dca: imul rcx, rdi
    rcx = t215;

    // 0x141709dce: mov r10, r12
    r10 = v4616;

    // 0x141709dd1: or r10, r13
    r10 = t216;

    // 0x141709dd8: imul r10, rdi
    r10 = t217;

    // 0x141709ded: mov rdx, r10
    rdx = v5045;

    // 0x141709df0: imul rdx, rsi
    rdx = t218;

    // 0x141709df4: add rdx, rcx
    rdx = t219;

    // 0x141709dfb: imul r10, rax
    r10 = t220;

    // 0x141709e03: imul rax, rdi
    rax = t221;

    // 0x141709e07: add rax, r10
    rax = t222;

    // 0x141709e11: mov rax, qword ptr [rbp - 0x70]
    rax = v2796;

    // 0x141709e22: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3466;

    // 0x141709e26: mov eax, ecx
    rax = t223;

    // 0x141709e28: and eax, r9d
    rax = t224;

    // 0x141709e2b: mov esi, ecx
    rsi = t225;

    // 0x141709e2d: and esi, 0x2b610
    rsi = t226;

    // 0x141709e33: add esi, esi
    rsi = t227;

    // 0x141709e39: mov edx, ecx
    rdx = t228;

    // 0x141709e3b: sub edx, esi
    rdx = t229;

    // 0x141709e42: add edx, esi
    rdx = t230;

    // 0x141709e44: and edx, r9d
    rdx = t231;

    // 0x141709e47: mov rdi, rdx
    rdi = v5207;

    // 0x141709e4a: mov rdx, rcx
    rdx = v5139;

    // 0x141709e4d: shr rdx, 0x15
    rdx = t232;

    // 0x141709e51: mov ebx, edx
    rbx = t233;

    // 0x141709e53: and ebx, r9d
    rbx = t234;

    // 0x141709e56: mov r8, rcx
    r8 = v5139;

    // 0x141709e59: shr r8, 0x14
    r8 = t235;

    // 0x141709e5d: and r8d, 0x2da5
    r8 = t236;

    // 0x141709e64: add esi, ecx
    rsi = t237;

    // 0x141709e66: mov r15, rcx
    r15 = v5139;

    // 0x141709e69: and esi, r9d
    rsi = t238;

    // 0x141709e6e: adc edx, 0
    rdx = t239;

    // 0x141709e71: mov r9d, edx
    r9 = t239;

    // 0x141709e74: sub r9d, r8d
    r9 = t240;

    // 0x141709e79: mov r14, rdi
    r14 = v5214;

    // 0x141709e88: seta al
    rax = t241;

    // 0x141709e8e: mov r11d, r9d
    r11 = t240;

    // 0x141709e91: sub r11d, eax
    r11 = t242;

    // 0x141709e99: add r11d, eax
    r11 = t243;

    // 0x141709e9c: add edx, eax
    rdx = t244;

    // 0x141709e9e: mov ecx, r11d
    rcx = t243;

    // 0x141709ea6: and ecx, esi
    rcx = t245;

    // 0x141709ea8: mov rdi, r11
    rdi = v5346;

    // 0x141709eab: shl rdi, 0x15
    rdi = t246;

    // 0x141709eaf: or rdi, r14
    rdi = t247;

    // 0x141709eb2: mov rax, r15
    rax = v5262;

    // 0x141709eb5: shr rax, 0x2a
    rax = t248;

    // 0x141709eb9: mov r14d, eax
    r14 = t249;

    // 0x141709ebc: and r14d, esi
    r14 = t250;

    // 0x141709ec5: mov rsi, r15
    rsi = v5262;

    // 0x141709ec8: shr rsi, 0x29
    rsi = t251;

    // 0x141709ed3: and esi, 0x1e37ea
    rsi = t252;

    // 0x141709edd: and edx, r12d
    rdx = t253;

    // 0x141709ee2: mov r13d, eax
    r13 = t254;

    // 0x141709ee5: adc r13d, 0
    r13 = t255;

    // 0x141709ee9: mov r15d, r13d
    r15 = t255;

    // 0x141709ef3: sub r15d, esi
    r15 = t256;

    // 0x141709ef6: mov rbx, r15
    rbx = v5494;

    // 0x141709efd: seta sil
    rsi = t257;

    // 0x141709f03: mov r15d, dword ptr [rbp - 0x44]
    r15 = t258;

    // 0x141709f07: add r8d, r15d
    r8 = t259;

    // 0x141709f0a: sete dl
    rdx = t260;

    // 0x141709f0d: mov r12d, edx
    r12 = t261;

    // 0x141709f10: and r12d, r15d
    r12 = t262;

    // 0x141709f13: or r12d, esi
    r12 = t263;

    // 0x141709f16: sub ebx, r12d
    rbx = t264;

    // 0x141709f2c: lea r8d, [rbx + rcx]
    r8 = t265;

    // 0x141709f30: mov ebx, r8d
    rbx = t265;

    // 0x141709f33: shl r8, 0x2a
    r8 = t266;

    // 0x141709f41: and rdi, rcx
    rdi = t267;

    // 0x141709f44: or rdi, r8
    rdi = t268;

    // 0x141709f4c: and ebx, ecx
    rbx = t269;

    // 0x141709f4e: mov r8, qword ptr [rbp - 0x10]
    r8 = v3466;

    // 0x141709f52: shr r8, 0x3f
    r8 = t270;

    // 0x141709f5b: add ecx, r13d
    rcx = t271;

    // 0x141709f64: and ecx, r13d
    rcx = t272;

    // 0x141709f6a: seta r14b
    r14 = t273;

    // 0x141709f6e: xor r14b, r8b
    r14 = t274;

    // 0x141709f71: and dl, r15b
    rdx = t275;

    // 0x141709f74: mov r13d, r15d
    r13 = t258;

    // 0x141709f77: or sil, dl
    rsi = t276;

    // 0x141709f7a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5434;

    // 0x141709f7e: add edx, r12d
    rdx = t277;

    // 0x141709f81: neg edx
    rdx = t278;

    // 0x141709f89: sete dl
    rdx = t279;

    // 0x141709f8c: and dl, sil
    rdx = t280;

    // 0x141709f91: seta cl
    rcx = t281;

    // 0x141709f94: or cl, dl
    rcx = t282;

    // 0x141709f96: xor cl, r14b
    rcx = t283;

    // 0x141709f99: movzx ecx, cl
    rcx = t284;

    // 0x141709f9c: shl rcx, 0x3f
    rcx = t285;

    // 0x141709fa0: btr rdi, 0x3f
    rdi = t286;

    // 0x141709fa5: or rdi, rcx
    rdi = t287;

    // 0x141709fa8: mov cl, byte ptr [rbp - 1]
    rcx = t288;

    // 0x141709fab: shr rdi, cl
    rdi = t289;

    // 0x141709fae: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5015;

    // 0x141709fbf: imul rcx, rdx
    rcx = t290;

    // 0x141709fc3: mov r8, qword ptr [rbp - 0x98]
    r8 = v5097;

    // 0x141709fca: add rdi, r8
    rdi = t291;

    // 0x141709fcd: imul rdi, qword ptr [rbp - 0x40]
    rdi = v5795;

    // 0x141709fd2: sub r10, rdi
    r10 = t292;

    // 0x141709fd5: add r10, rcx
    r10 = t293;

    // 0x141709fe2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3466;

    // 0x141709fe6: mov rdx, rbx
    rdx = v5825;

    // 0x141709fe9: and rdx, rcx
    rdx = t294;

    // 0x141709fec: add rdx, rdx
    rdx = t295;

    // 0x141709fef: add rcx, rbx
    rcx = t296;

    // 0x141709ff2: mov rsi, rcx
    rsi = v5844;

    // 0x141709ff5: sub rcx, rdx
    rcx = t297;

    // 0x141709ff8: imul r10, qword ptr [rbp - 0x38]
    r10 = t298;

    // 0x141709ffd: mov rdx, rbx
    rdx = v5825;

    // 0x14170a000: mov r14, rbx
    r14 = v5825;

    // 0x14170a00d: and rdx, rbx
    rdx = t299;

    // 0x14170a010: and rsi, rbx
    rsi = t300;

    // 0x14170a013: mov r15, qword ptr [rbp - 0x90]
    r15 = v5415;

    // 0x14170a01a: and r15d, 0x4e8f2
    r15 = t301;

    // 0x14170a021: and rcx, rbx
    rcx = t302;

    // 0x14170a029: seta bl
    rbx = t303;

    // 0x14170a02c: or ebx, r15d
    rbx = t304;

    // 0x14170a032: adc eax, 0
    rax = t305;

    // 0x14170a035: sub eax, ebx
    rax = t306;

    // 0x14170a037: add eax, 0x27479
    rax = t307;

    // 0x14170a03c: shl rax, 0x2a
    rax = t308;

    // 0x14170a040: add rax, rcx
    rax = t309;

    // 0x14170a043: add rax, r8
    rax = t310;

    // 0x14170a046: sub rax, r10
    rax = t311;

    // 0x14170a049: sub rax, rdi
    rax = t312;

    // 0x14170a04c: add rdi, qword ptr [rbp - 0x20]
    rdi = t313;

    // 0x14170a050: add rdi, r10
    rdi = t314;

    // 0x14170a058: add rdi, rax
    rdi = v6010;

    // 0x14170a05b: mov rax, qword ptr [rbp - 0x18]
    rax = v5164;

    // 0x14170a05f: neg eax
    rax = t315;

    // 0x14170a061: add eax, r14d
    rax = t316;

    // 0x14170a064: add eax, 0x12b60f
    rax = t317;

    // 0x14170a06e: and eax, ecx
    rax = t318;

    // 0x14170a075: setne r12b
    r12 = t319;

    // 0x14170a079: add r9d, r12d
    r9 = t320;

    // 0x14170a07f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5214;

    // 0x14170a089: seta r8b
    r8 = t321;

    // 0x14170a08d: mov r14, qword ptr [rbp - 0x28]
    r14 = v2849;

    // 0x14170a0a0: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x14170a0ab: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x14170a0b6: mov rax, qword ptr [rbp - 0x110]
    rax = v2903;

    // 0x14170a0bd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2976;

    // 0x14170a0c4: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3049;

    // 0x14170a0cf: sub r9d, r13d
    r9 = t322;

    // 0x14170a0d7: or r11d, eax
    r11 = t323;

    // 0x14170a0da: mov ebx, r9d
    rbx = t322;

    // 0x14170a0dd: add r9d, 0x36d1
    r9 = t324;

    // 0x14170a0e4: mov edx, r9d
    rdx = t324;

    // 0x14170a0e7: sub r9d, r8d
    r9 = t325;

    // 0x14170a0ea: sub r9d, r11d
    r9 = t326;

    // 0x14170a0ed: mov esi, r9d
    rsi = t326;

    // 0x14170a0f0: shl r9, 0x15
    r9 = t327;

    // 0x14170a0f4: or r9, r10
    r9 = t328;

    // 0x14170a0fc: and ebx, ecx
    rbx = t329;

    // 0x14170a0fe: and edx, ecx
    rdx = t330;

    // 0x14170a100: and esi, ecx
    rsi = t331;

    // 0x14170a107: setb r10b
    r10 = t332;

    // 0x14170a113: sete cl
    rcx = t333;

    // 0x14170a116: mov eax, ecx
    rax = t334;

    // 0x14170a118: and eax, r12d
    rax = t335;

    // 0x14170a11b: or eax, r10d
    rax = t336;

    // 0x14170a11e: add r11d, r8d
    r11 = t337;

    // 0x14170a121: neg r11d
    r11 = t338;

    // 0x14170a12e: sete r13b
    r13 = t339;

    // 0x14170a132: mov r11d, r13d
    r11 = t340;

    // 0x14170a135: and r11d, r8d
    r11 = t341;

    // 0x14170a13c: seta bl
    rbx = t342;

    // 0x14170a149: and r9, rdx
    r9 = t343;

    // 0x14170a14c: or r11d, ebx
    r11 = t344;

    // 0x14170a14f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5562;

    // 0x14170a156: add esi, eax
    rsi = t345;

    // 0x14170a158: sub eax, r11d
    rax = t346;

    // 0x14170a15b: mov edx, eax
    rdx = t346;

    // 0x14170a15d: shl rax, 0x2a
    rax = t347;

    // 0x14170a161: or r9, rax
    r9 = t348;

    // 0x14170a164: and cl, r12b
    rcx = t349;

    // 0x14170a167: or r10b, cl
    r10 = t350;

    // 0x14170a16f: and edx, ecx
    rdx = t351;

    // 0x14170a171: mov eax, esi
    rax = t345;

    // 0x14170a173: and eax, ecx
    rax = t352;

    // 0x14170a180: sete al
    rax = t353;

    // 0x14170a183: and al, r10b
    rax = t354;

    // 0x14170a18c: add esi, r10d
    rsi = t355;

    // 0x14170a18f: and esi, r12d
    rsi = t356;

    // 0x14170a194: seta cl
    rcx = t357;

    // 0x14170a197: and r13b, r8b
    r13 = t358;

    // 0x14170a19a: or bl, r13b
    rbx = t359;

    // 0x14170a19d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5434;

    // 0x14170a1a1: sub edx, dword ptr [rbp - 0xc0]
    rdx = t360;

    // 0x14170a1a7: add edx, dword ptr [rbp - 0xb0]
    rdx = t361;

    // 0x14170a1ad: sub edx, r11d
    rdx = t362;

    // 0x14170a1b0: and edx, r12d
    rdx = t363;

    // 0x14170a1b6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4996;

    // 0x14170a1c4: sete dl
    rdx = t364;

    // 0x14170a1c7: and dl, bl
    rdx = t365;

    // 0x14170a1c9: or dl, cl
    rdx = t366;

    // 0x14170a1cb: xor dl, al
    rdx = t367;

    // 0x14170a1cd: movzx eax, dl
    rax = t368;

    // 0x14170a1d0: shl rax, 0x3f
    rax = t369;

    // 0x14170a1d4: btr r9, 0x3f
    r9 = t370;

    // 0x14170a1d9: or r9, rax
    r9 = t371;

    // 0x14170a1e6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2796;

    // 0x14170a1f5: or rcx, qword ptr [rbp - 0x120]
    rcx = v2815;

    // 0x14170a1fc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3742;

    // 0x14170a200: or rcx, rsi
    rcx = v6672;

    // 0x14170a203: mov r12, qword ptr [rbp - 0x18]
    r12 = v6131;

    // 0x14170a207: sub r15, r12
    r15 = t372;

    // 0x14170a20a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4058;

    // 0x14170a212: mov r11, r15
    r11 = v6693;

    // 0x14170a215: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3744;

    // 0x14170a219: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6144;

    // 0x14170a21d: sub rbx, rdi
    rbx = t373;

    // 0x14170a220: imul rbx, rcx
    rbx = t374;

    // 0x14170a224: mov r15, qword ptr [rbp - 0x10]
    r15 = v6116;

    // 0x14170a228: sub r15, rdi
    r15 = t375;

    // 0x14170a22b: sub r15, rbx
    r15 = t376;

    // 0x14170a232: or rdx, rcx
    rdx = v6674;

    // 0x14170a235: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2792;

    // 0x14170a23c: sub rcx, r9
    rcx = t377;

    // 0x14170a23f: imul rcx, rdx
    rcx = t378;

    // 0x14170a243: add rcx, r9
    rcx = t379;

    // 0x14170a24a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4418;

    // 0x14170a258: add r11, r12
    r11 = v6681;

    // 0x14170a262: add r15, rbx
    r15 = v6711;

    // 0x14170a265: add r15, rdi
    r15 = t380;

    // 0x14170a26f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4932;

    // 0x14170a279: sub rax, qword ptr [rbp - 0xd8]
    rax = t381;

    // 0x14170a28a: add rcx, rax
    rcx = t382;

    // 0x14170a28d: mov r9, qword ptr [rbp - 0x30]
    r9 = v5027;

    // 0x14170a291: imul rcx, r9
    rcx = t383;

    // 0x14170a295: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4742;

    // 0x14170a29c: sub rdx, rcx
    rdx = t384;

    // 0x14170a2a9: add rax, rdx
    rax = t385;

    // 0x14170a2ac: add rcx, qword ptr [rbp - 0xe0]
    rcx = t386;

    // 0x14170a2bd: add rdx, rcx
    rdx = t387;

    // 0x14170a2c0: imul rax, rsi
    rax = t388;

    // 0x14170a2c4: add rdx, rax
    rdx = t389;

    // 0x14170a2d8: add rax, qword ptr [rbp - 0xf0]
    rax = t390;

    // 0x14170a2df: imul rax, qword ptr [rbp - 0x58]
    rax = t391;

    // 0x14170a2e4: mov r8, qword ptr [rbp - 0x118]
    r8 = v2847;

    // 0x14170a2eb: mov rdx, rdi
    rdx = v6836;

    // 0x14170a2fe: add rcx, rax
    rcx = t392;

    // 0x14170a312: imul rax, r9
    rax = t393;

    // 0x14170a327: imul rdi, r9
    rdi = t394;

    // 0x14170a335: add rcx, rdi
    rcx = t395;

    // 0x14170a338: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7008;

    // 0x14170a33d: sub rdi, rcx
    rdi = t396;

    // 0x14170a34a: add rdx, rdi
    rdx = t397;

    // 0x14170a34d: add rdx, 0x2f55c
    rdx = t398;

    // 0x14170a354: imul rdx, rsi
    rdx = t399;

    // 0x14170a358: sub rdi, rdx
    rdi = t400;

    // 0x14170a365: add rsi, rdi
    rsi = t401;

    // 0x14170a36d: sub rdi, rsi
    rdi = v7050;

    // 0x14170a370: mov r9, rdi
    r9 = v7072;

    // 0x14170a37d: add rdi, r9
    rdi = t402;

    // 0x14170a385: add rax, r8
    rax = t403;

    // 0x14170a388: add rax, rcx
    rax = t404;

    // 0x14170a38b: add rax, rdx
    rax = t405;

    // 0x14170a38e: add rax, rsi
    rax = v7112;

    // 0x14170a391: add rax, rdi
    rax = v7120;

    // 0x14170a39e: add rcx, rax
    rcx = t406;

    // 0x14170a3a1: add rcx, r10
    rcx = t407;

    // 0x14170a3a4: mov r12, r14
    r12 = v6114;

    // 0x14170a3ae: pop rbp
    rbp = v2057;

    // 0x1403d463a: mov rsp, r12
    rsp = v7154;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6022;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6758;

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
    r9 = v6777;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6790;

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
    rdx = v6817;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401dd510: mov rax, rcx
    rax = v7182;

    // 0x1401dd513: shl rax, 0x22
    rax = t408;

    // 0x1401dd517: or rax, r8
    rax = t409;

    // 0x1401dd51a: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401dd524: mov r9, rax
    r9 = v7301;

    // 0x1401dd527: imul r9, r8
    r9 = t410;

    // 0x1401dd52b: mov r10, r9
    r10 = v7312;

    // 0x1401dd52e: shr r10, 0x20
    r10 = t411;

    // 0x1401dd532: mov rcx, r9
    rcx = v7312;

    // 0x1401dd535: shr rcx, 0x3c
    rcx = t412;

    // 0x1401dd539: shr r10, cl
    r10 = t413;

    // 0x1401dd53c: xor r10, r9
    r10 = t414;

    // 0x1401dd53f: imul r10, r8
    r10 = t415;

    // 0x1401dd543: xor r10, rax
    r10 = t416;

    // 0x1401dd546: mov bl, byte ptr [rdx + 8]
    rbx = t417;

    // 0x1401dd549: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401dd55c: imul rdx, r10
    rdx = t418;

    // 0x1401dd56a: xor rcx, rax
    rcx = t419;

    // 0x1401dd56d: xor rcx, rdx
    rcx = t420;

    // 0x1401dd57a: imul rax, r10
    rax = t421;

    // 0x1401dd585: sub rdx, rax
    rdx = t422;

    // 0x1401dd588: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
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
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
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
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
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
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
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
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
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
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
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
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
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
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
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

    // 0x1403fa8ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f77911: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f77922: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14170964e: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14170967a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x104641a7f06ac267;

    // 0x141709680: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2815;

    // 0x141709693: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x104641a7f06ac268;

    // 0x1417096a5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2847;

    // 0x1417096da: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2903;

    // 0x1417096ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf1a8e59c85981266;

    // 0x141709717: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2976;

    // 0x14170975f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x1d;
    *(uint8_t*)0x7fff001fed31 = 0xd5;
    *(uint64_t*)0x7fff001fed30 = v3049;

    // 0x141709772: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1f4e5fcdabd35be2;

    // 0x1417097e1: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t507;
    *(uint8_t*)0x7fff001fedae = t508;
    *(uint8_t*)0x7fff001fedad = t509;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint8_t*)0x7fff001fedab = t511;
    *(uint8_t*)0x7fff001fedaa = t512;
    *(uint8_t*)0x7fff001feda9 = t513;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141709868: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3359;

    // 0x141709877: and eax, edi
    *(bytes<0>*)<sym> = t514;

    // 0x141709879: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t515;
    *(uint8_t*)0x7fff001fedde = t516;
    *(uint8_t*)0x7fff001feddd = t517;
    *(uint8_t*)0x7fff001feddc = t518;
    *(uint8_t*)0x7fff001feddb = t519;
    *(uint8_t*)0x7fff001fedda = t520;
    *(uint8_t*)0x7fff001fedd9 = t521;
    *(uint64_t*)0x7fff001fedd8 = v3389;

    // 0x14170987d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2849;

    // 0x141709903: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v3466;

    // 0x14170993c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0xc1;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0xd7;
    *(uint8_t*)0x7fff001fedc4 = 0x10;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xc9;
    *(uint8_t*)0x7fff001fedc1 = 0xd1;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x141709985: cmp r10, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x141709991: movzx ecx, bl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x141709994: and esi, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x141709a92: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4025;

    // 0x141709a9a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4043;

    // 0x141709aa4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4058;

    // 0x141709aac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4076;

    // 0x141709aba: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t533;
    *(uint8_t*)0x7fff001fedfe = t534;
    *(uint8_t*)0x7fff001fedfd = t535;
    *(uint8_t*)0x7fff001fedfc = t536;
    *(uint8_t*)0x7fff001fedfb = t537;
    *(uint8_t*)0x7fff001fedfa = t538;
    *(uint8_t*)0x7fff001fedf9 = t539;
    *(uint64_t*)0x7fff001fedf8 = v3742;

    // 0x141709b8d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t540;
    *(uint8_t*)0x7fff001fedd6 = t541;
    *(uint8_t*)0x7fff001fedd5 = t542;
    *(uint8_t*)0x7fff001fedd4 = t543;
    *(uint8_t*)0x7fff001fedd3 = t544;
    *(uint8_t*)0x7fff001fedd2 = t545;
    *(uint8_t*)0x7fff001fedd1 = t546;
    *(uint64_t*)0x7fff001fedd0 = v3744;

    // 0x141709bd9: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t547;
    *(uint8_t*)0x7fff001fed3e = t548;
    *(uint8_t*)0x7fff001fed3d = t549;
    *(uint8_t*)0x7fff001fed3c = t550;
    *(uint8_t*)0x7fff001fed3b = t551;
    *(uint8_t*)0x7fff001fed3a = t552;
    *(uint8_t*)0x7fff001fed39 = t553;
    *(uint64_t*)0x7fff001fed38 = v4418;

    // 0x141709c1f: cmp r10, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x141709c2a: and eax, edi
    *(bytes<0>*)<sym> = t555;

    // 0x141709c63: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t556;
    *(uint8_t*)0x7fff001fed46 = t557;
    *(uint8_t*)0x7fff001fed45 = t558;
    *(uint8_t*)0x7fff001fed44 = t559;
    *(uint8_t*)0x7fff001fed43 = t560;
    *(uint8_t*)0x7fff001fed42 = t561;
    *(uint8_t*)0x7fff001fed41 = t562;
    *(uint64_t*)0x7fff001fed40 = v4582;

    // 0x141709cec: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t563;
    *(uint8_t*)0x7fff001fed4e = t564;
    *(uint8_t*)0x7fff001fed4d = t565;
    *(uint8_t*)0x7fff001fed4c = t566;
    *(uint8_t*)0x7fff001fed4b = t567;
    *(uint8_t*)0x7fff001fed4a = t568;
    *(uint8_t*)0x7fff001fed49 = t569;
    *(uint64_t*)0x7fff001fed48 = v4742;

    // 0x141709cf6: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t570;
    *(uint8_t*)0x7fff001fed5e = t571;
    *(uint8_t*)0x7fff001fed5d = t572;
    *(uint8_t*)0x7fff001fed5c = t573;
    *(uint8_t*)0x7fff001fed5b = t574;
    *(uint8_t*)0x7fff001fed5a = t575;
    *(uint8_t*)0x7fff001fed59 = t576;
    *(uint64_t*)0x7fff001fed58 = v4626;

    // 0x141709d81: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x3c;
    *(uint8_t*)0x7fff001fed66 = 0x43;
    *(uint8_t*)0x7fff001fed65 = 0xb0;
    *(uint8_t*)0x7fff001fed64 = 0x7e;
    *(uint8_t*)0x7fff001fed63 = 0x7b;
    *(uint8_t*)0x7fff001fed62 = 0x7f;
    *(uint8_t*)0x7fff001fed61 = 0x76;
    *(uint64_t*)0x7fff001fed60 = v4932;

    // 0x141709d8c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t577;
    *(uint8_t*)0x7fff001fed56 = t578;
    *(uint8_t*)0x7fff001fed55 = t579;
    *(uint8_t*)0x7fff001fed54 = t580;
    *(uint8_t*)0x7fff001fed53 = t581;
    *(uint8_t*)0x7fff001fed52 = t582;
    *(uint8_t*)0x7fff001fed51 = t583;
    *(uint64_t*)0x7fff001fed50 = v4945;

    // 0x141709db1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t584;
    *(uint8_t*)0x7fff001fed6e = t585;
    *(uint8_t*)0x7fff001fed6d = t586;
    *(uint8_t*)0x7fff001fed6c = t587;
    *(uint8_t*)0x7fff001fed6b = t588;
    *(uint8_t*)0x7fff001fed6a = t589;
    *(uint8_t*)0x7fff001fed69 = t590;
    *(uint64_t*)0x7fff001fed68 = v4996;

    // 0x141709dd4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t591;
    *(uint8_t*)0x7fff001fee06 = t592;
    *(uint8_t*)0x7fff001fee05 = t593;
    *(uint8_t*)0x7fff001fee04 = t594;
    *(uint8_t*)0x7fff001fee03 = t595;
    *(uint8_t*)0x7fff001fee02 = t596;
    *(uint8_t*)0x7fff001fee01 = t597;
    *(uint64_t*)0x7fff001fee00 = v5027;

    // 0x141709ddc: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t598;
    *(uint8_t*)0x7fff001fed96 = t599;
    *(uint8_t*)0x7fff001fed95 = t600;
    *(uint8_t*)0x7fff001fed94 = t601;
    *(uint8_t*)0x7fff001fed93 = t602;
    *(uint8_t*)0x7fff001fed92 = t603;
    *(uint8_t*)0x7fff001fed91 = t604;
    *(uint64_t*)0x7fff001fed90 = v5015;

    // 0x141709df7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t605;
    *(uint8_t*)0x7fff001fee16 = t606;
    *(uint8_t*)0x7fff001fee15 = t607;
    *(uint8_t*)0x7fff001fee14 = t608;
    *(uint8_t*)0x7fff001fee13 = t609;
    *(uint8_t*)0x7fff001fee12 = t610;
    *(uint8_t*)0x7fff001fee11 = t611;
    *(uint64_t*)0x7fff001fee10 = v5068;

    // 0x141709e0a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t612;
    *(uint8_t*)0x7fff001fed9e = t613;
    *(uint8_t*)0x7fff001fed9d = t614;
    *(uint8_t*)0x7fff001fed9c = t615;
    *(uint8_t*)0x7fff001fed9b = t616;
    *(uint8_t*)0x7fff001fed9a = t617;
    *(uint8_t*)0x7fff001fed99 = t618;
    *(uint64_t*)0x7fff001fed98 = v5097;

    // 0x141709e19: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x141709e26: mov eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141709e28: and eax, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x141709e2b: mov esi, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141709e2d: and esi, 0x2b610
    *(bytes<0>*)<sym> = t621;

    // 0x141709e33: add esi, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141709e35: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t623;
    *(uint8_t*)0x7fff001fee1e = t624;
    *(uint8_t*)0x7fff001fee1d = t625;
    *(uint8_t*)0x7fff001fee1c = t626;
    *(uint8_t*)0x7fff001fee1b = t627;
    *(uint8_t*)0x7fff001fee1a = t628;
    *(uint8_t*)0x7fff001fee19 = t629;
    *(uint64_t*)0x7fff001fee18 = v5164;

    // 0x141709e39: mov edx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141709e3b: sub edx, esi
    *(bytes<0>*)<sym> = t630;

    // 0x141709e42: add edx, esi
    *(bytes<0>*)<sym> = t631;

    // 0x141709e44: and edx, r9d
    *(bytes<0>*)<sym> = t632;

    // 0x141709e51: mov ebx, edx
    *(bytes<0>*)<sym> = t633;

    // 0x141709e53: and ebx, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x141709e5d: and r8d, 0x2da5
    *(bytes<0>*)<sym> = t635;

    // 0x141709e64: add esi, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x141709e69: and esi, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x141709e6c: cmp esi, eax
    *(bytes<0>*)<sym> = t638;

    // 0x141709e6e: adc edx, 0
    *(bytes<0>*)<sym> = t639;

    // 0x141709e74: sub r9d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x141709e77: cmp edi, esi
    *(bytes<0>*)<sym> = t641;

    // 0x141709e7c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t642;
    *(uint8_t*)0x7fff001fed8e = t643;
    *(uint8_t*)0x7fff001fed8d = t644;
    *(uint8_t*)0x7fff001fed8c = t645;
    *(uint8_t*)0x7fff001fed8b = t646;
    *(uint8_t*)0x7fff001fed8a = t647;
    *(uint8_t*)0x7fff001fed89 = t648;
    *(uint64_t*)0x7fff001fed88 = v5214;

    // 0x141709e8b: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t649;
    *(uint32_t*)0x7fff001fedec = t650;

    // 0x141709e91: sub r11d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x141709e99: add r11d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x141709e9c: add edx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x141709ea6: and ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x141709eb9: mov r14d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x141709ebc: and r14d, esi
    *(bytes<0>*)<sym> = t656;

    // 0x141709ecc: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t657;
    *(uint8_t*)0x7fff001feda6 = t658;
    *(uint8_t*)0x7fff001feda5 = t659;
    *(uint8_t*)0x7fff001feda4 = t660;
    *(uint8_t*)0x7fff001feda3 = t661;
    *(uint8_t*)0x7fff001feda2 = t662;
    *(uint8_t*)0x7fff001feda1 = t663;
    *(uint64_t*)0x7fff001feda0 = v5415;

    // 0x141709ed3: and esi, 0x1e37ea
    *(bytes<0>*)<sym> = t664;

    // 0x141709ed9: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t665;
    *(uint8_t*)0x7fff001fede6 = t666;
    *(uint8_t*)0x7fff001fede5 = t667;
    *(uint8_t*)0x7fff001fede4 = t668;
    *(uint8_t*)0x7fff001fede3 = t669;
    *(uint8_t*)0x7fff001fede2 = t670;
    *(uint8_t*)0x7fff001fede1 = t671;
    *(uint64_t*)0x7fff001fede0 = v5434;

    // 0x141709edd: and edx, r12d
    *(bytes<0>*)<sym> = t672;

    // 0x141709ee0: cmp edx, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x141709ee2: mov r13d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x141709ee5: adc r13d, 0
    *(bytes<0>*)<sym> = t674;

    // 0x141709eec: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t675;
    *(uint8_t*)0x7fff001fed76 = t676;
    *(uint8_t*)0x7fff001fed75 = t677;
    *(uint8_t*)0x7fff001fed74 = t678;
    *(uint8_t*)0x7fff001fed73 = t679;
    *(uint8_t*)0x7fff001fed72 = t680;
    *(uint8_t*)0x7fff001fed71 = t681;
    *(uint64_t*)0x7fff001fed70 = v5472;

    // 0x141709ef3: sub r15d, esi
    *(bytes<0>*)<sym> = t682;

    // 0x141709efb: cmp ecx, edx
    *(bytes<0>*)<sym> = t683;

    // 0x141709f03: mov r15d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t650;

    // 0x141709f07: add r8d, r15d
    *(bytes<0>*)<sym> = t684;

    // 0x141709f0d: mov r12d, edx
    *(bytes<0>*)<sym> = t685;

    // 0x141709f10: and r12d, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x141709f13: or r12d, esi
    *(bytes<0>*)<sym> = t687;

    // 0x141709f16: sub ebx, r12d
    *(bytes<0>*)<sym> = t688;

    // 0x141709f19: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t689;
    *(uint8_t*)0x7fff001fed7e = t690;
    *(uint8_t*)0x7fff001fed7d = t691;
    *(uint8_t*)0x7fff001fed7c = t692;
    *(uint8_t*)0x7fff001fed7b = t693;
    *(uint8_t*)0x7fff001fed7a = t694;
    *(uint8_t*)0x7fff001fed79 = t695;
    *(uint64_t*)0x7fff001fed78 = v5562;

    // 0x141709f20: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t696;
    *(uint8_t*)0x7fff001fed86 = t697;
    *(uint8_t*)0x7fff001fed85 = t698;
    *(uint8_t*)0x7fff001fed84 = t699;
    *(uint8_t*)0x7fff001fed83 = t700;
    *(uint8_t*)0x7fff001fed82 = t701;
    *(uint8_t*)0x7fff001fed81 = t702;
    *(uint64_t*)0x7fff001fed80 = v5554;

    // 0x141709f2c: lea r8d, [rbx + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x141709f4c: and ebx, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x141709f5b: add ecx, r13d
    *(bytes<0>*)<sym> = t705;

    // 0x141709f64: and ecx, r13d
    *(bytes<0>*)<sym> = t706;

    // 0x141709f67: cmp r14d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x141709f7e: add edx, r12d
    *(bytes<0>*)<sym> = t708;

    // 0x141709f81: neg edx
    *(bytes<0>*)<sym> = t709;

    // 0x141709f83: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t710;

    // 0x141709f8f: cmp ebx, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x141709f99: movzx ecx, cl
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x14170a01a: and r15d, 0x4e8f2
    *(bytes<0>*)<sym> = t714;

    // 0x14170a026: cmp rcx, rsi
    *(bytes<0>*)<sym> = t715;

    // 0x14170a02c: or ebx, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x14170a02f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t717;

    // 0x14170a032: adc eax, 0
    *(bytes<0>*)<sym> = t718;

    // 0x14170a035: sub eax, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x14170a037: add eax, 0x27479
    *(bytes<0>*)<sym> = t720;

    // 0x14170a05f: neg eax
    *(bytes<0>*)<sym> = t721;

    // 0x14170a061: add eax, r14d
    *(bytes<0>*)<sym> = t722;

    // 0x14170a064: add eax, 0x12b60f
    *(bytes<0>*)<sym> = t723;

    // 0x14170a06e: and eax, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x14170a073: cmp eax, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x14170a079: add r9d, r12d
    *(bytes<0>*)<sym> = t726;

    // 0x14170a086: cmp r10d, eax
    *(bytes<0>*)<sym> = t727;

    // 0x14170a095: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x60;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x4;
    *(uint64_t*)0x7fff001fee20 = v6116;

    // 0x14170a0a7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t728;
    *(uint8_t*)0x7fff001fee1e = t729;
    *(uint8_t*)0x7fff001fee1d = t730;
    *(uint8_t*)0x7fff001fee1c = t731;
    *(uint8_t*)0x7fff001fee1b = t732;
    *(uint8_t*)0x7fff001fee1a = t733;
    *(uint8_t*)0x7fff001fee19 = t734;
    *(uint64_t*)0x7fff001fee18 = v6131;

    // 0x14170a0b2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t735;
    *(uint8_t*)0x7fff001fee16 = t736;
    *(uint8_t*)0x7fff001fee15 = t737;
    *(uint8_t*)0x7fff001fee14 = t738;
    *(uint8_t*)0x7fff001fee13 = t739;
    *(uint8_t*)0x7fff001fee12 = t740;
    *(uint8_t*)0x7fff001fee11 = t741;
    *(uint64_t*)0x7fff001fee10 = v6144;

    // 0x14170a0cb: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xd5;
    *(uint64_t*)0x7fff001ff008 = v6161;

    // 0x14170a0cf: sub r9d, r13d
    *(bytes<0>*)<sym> = t742;

    // 0x14170a0d7: or r11d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x14170a0dd: add r9d, 0x36d1
    *(bytes<0>*)<sym> = t744;

    // 0x14170a0e7: sub r9d, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x14170a0ea: sub r9d, r11d
    *(bytes<0>*)<sym> = t746;

    // 0x14170a0fc: and ebx, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x14170a0fe: and edx, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x14170a100: and esi, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x14170a105: cmp edx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x14170a10d: cmp ebx, 0x1fe92e
    *(bytes<0>*)<sym> = t751;

    // 0x14170a116: mov eax, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x14170a118: and eax, r12d
    *(bytes<0>*)<sym> = t753;

    // 0x14170a11b: or eax, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x14170a11e: add r11d, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x14170a121: neg r11d
    *(bytes<0>*)<sym> = t756;

    // 0x14170a127: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t757;

    // 0x14170a132: mov r11d, r13d
    *(bytes<0>*)<sym> = t758;

    // 0x14170a135: and r11d, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x14170a13a: cmp esi, edx
    *(bytes<0>*)<sym> = t760;

    // 0x14170a14c: or r11d, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x14170a156: add esi, eax
    *(bytes<0>*)<sym> = t762;

    // 0x14170a158: sub eax, r11d
    *(bytes<0>*)<sym> = t763;

    // 0x14170a16f: and edx, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x14170a173: and eax, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x14170a17b: cmp eax, 0x10e40b
    *(bytes<0>*)<sym> = t766;

    // 0x14170a18c: add esi, r10d
    *(bytes<0>*)<sym> = t767;

    // 0x14170a18f: and esi, r12d
    *(bytes<0>*)<sym> = t768;

    // 0x14170a192: cmp edx, esi
    *(bytes<0>*)<sym> = t769;

    // 0x14170a1a1: sub edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t770;

    // 0x14170a1a7: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t771;

    // 0x14170a1ad: sub edx, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x14170a1b0: and edx, r12d
    *(bytes<0>*)<sym> = t773;

    // 0x14170a1b3: cmp edx, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x14170a1bd: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee47 = t775;
    *(uint8_t*)0x7fff001fee46 = t776;
    *(uint8_t*)0x7fff001fee45 = t777;
    *(uint8_t*)0x7fff001fee44 = t778;
    *(uint8_t*)0x7fff001fee43 = t779;
    *(uint8_t*)0x7fff001fee42 = t780;
    *(uint8_t*)0x7fff001fee41 = t781;
    *(uint64_t*)0x7fff001fee40 = v6575;

    // 0x14170a1c0: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t782;
    *(uint8_t*)0x7fff001fee4e = t783;
    *(uint8_t*)0x7fff001fee4d = t784;
    *(uint8_t*)0x7fff001fee4c = t785;
    *(uint8_t*)0x7fff001fee4b = t786;
    *(uint8_t*)0x7fff001fee4a = t787;
    *(uint8_t*)0x7fff001fee49 = t788;
    *(uint64_t*)0x7fff001fee48 = v6022;

    // 0x14170a1cd: movzx eax, dl
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x14170a246: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t791;
    *(uint8_t*)0x7fff001fee76 = t792;
    *(uint8_t*)0x7fff001fee75 = t793;
    *(uint8_t*)0x7fff001fee74 = t794;
    *(uint8_t*)0x7fff001fee73 = t795;
    *(uint8_t*)0x7fff001fee72 = t796;
    *(uint8_t*)0x7fff001fee71 = t797;
    *(uint64_t*)0x7fff001fee70 = v6758;

    // 0x14170a251: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t798;
    *(uint8_t*)0x7fff001fef2e = t799;
    *(uint8_t*)0x7fff001fef2d = t800;
    *(uint8_t*)0x7fff001fef2c = t801;
    *(uint8_t*)0x7fff001fef2b = t802;
    *(uint8_t*)0x7fff001fef2a = t803;
    *(uint8_t*)0x7fff001fef29 = t804;
    *(uint64_t*)0x7fff001fef28 = v6777;

    // 0x14170a25b: mov qword ptr [r14 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t805;
    *(uint8_t*)0x7fff001fef66 = t806;
    *(uint8_t*)0x7fff001fef65 = t807;
    *(uint8_t*)0x7fff001fef64 = t808;
    *(uint8_t*)0x7fff001fef63 = t809;
    *(uint8_t*)0x7fff001fef62 = t810;
    *(uint8_t*)0x7fff001fef61 = t811;
    *(uint64_t*)0x7fff001fef60 = v6790;

    // 0x14170a268: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t812;
    *(uint8_t*)0x7fff001fefb6 = t813;
    *(uint8_t*)0x7fff001fefb5 = t814;
    *(uint8_t*)0x7fff001fefb4 = t815;
    *(uint8_t*)0x7fff001fefb3 = t816;
    *(uint8_t*)0x7fff001fefb2 = t817;
    *(uint8_t*)0x7fff001fefb1 = t818;
    *(uint64_t*)0x7fff001fefb0 = v6817;

    // 0x14170a2c7: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t819;
    *(uint8_t*)0x7fff001fefde = t820;
    *(uint8_t*)0x7fff001fefdd = t821;
    *(uint8_t*)0x7fff001fefdc = t822;
    *(uint8_t*)0x7fff001fefdb = t823;
    *(uint8_t*)0x7fff001fefda = t824;
    *(uint8_t*)0x7fff001fefd9 = t825;
    *(uint64_t*)0x7fff001fefd8 = v6912;

    // 0x14170a301: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t826;
    *(uint8_t*)0x7fff001fefe6 = t827;
    *(uint8_t*)0x7fff001fefe5 = t828;
    *(uint8_t*)0x7fff001fefe4 = t829;
    *(uint8_t*)0x7fff001fefe3 = t830;
    *(uint8_t*)0x7fff001fefe2 = t831;
    *(uint8_t*)0x7fff001fefe1 = t832;
    *(uint64_t*)0x7fff001fefe0 = v6967;

    // 0x1403d463d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4642;

    // 0x1403d464a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1403d464e;

    // 0x1401dd50a: push rsi
    *(uint8_t*)0x7fff001feff7 = t833;
    *(uint8_t*)0x7fff001feff6 = t834;
    *(uint8_t*)0x7fff001feff5 = t835;
    *(uint8_t*)0x7fff001feff4 = t836;
    *(uint8_t*)0x7fff001feff3 = t837;
    *(uint8_t*)0x7fff001feff2 = t838;
    *(uint8_t*)0x7fff001feff1 = t839;
    *(uint64_t*)0x7fff001feff0 = v7202;

    // 0x1401dd50b: push rbx
    *(uint8_t*)0x7fff001fefef = t840;
    *(uint8_t*)0x7fff001fefee = t841;
    *(uint8_t*)0x7fff001fefed = t842;
    *(uint8_t*)0x7fff001fefec = t843;
    *(uint8_t*)0x7fff001fefeb = t844;
    *(uint8_t*)0x7fff001fefea = t845;
    *(uint8_t*)0x7fff001fefe9 = t846;
    *(uint64_t*)0x7fff001fefe8 = v7232;

    // 0x1401dd588: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1d;
    *(uint8_t*)0x7fff001fefb9 = 0xd5;
    *(uint64_t*)0x7fff001fefb8 = 0x1401dd58a;

    // 0x479ac6ca5f8ccf6f: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t847;
    *(uint8_t*)0x9d161c62d658510d = t847;

    // 0x479ac6ca5f8ccf71: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t848;
    *(uint8_t*)0x9d161c62d658510d = t848;

    // 0x479ac6ca5f8ccf73: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t849;
    *(uint8_t*)0x9d161c62d658510d = t849;

    // 0x479ac6ca5f8ccf75: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t850;
    *(uint8_t*)0x9d161c62d658510d = t850;

    // 0x479ac6ca5f8ccf77: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t851;
    *(uint8_t*)0x9d161c62d658510d = t851;

    // 0x479ac6ca5f8ccf79: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t852;
    *(uint8_t*)0x9d161c62d658510d = t852;

    // 0x479ac6ca5f8ccf7b: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t853;
    *(uint8_t*)0x9d161c62d658510d = t853;

    // 0x479ac6ca5f8ccf7d: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t854;
    *(uint8_t*)0x9d161c62d658510d = t854;

    // 0x479ac6ca5f8ccf7f: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t855;
    *(uint8_t*)0x9d161c62d658510d = t855;

    // 0x479ac6ca5f8ccf81: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t856;
    *(uint8_t*)0x9d161c62d658510d = t856;

    // 0x479ac6ca5f8ccf83: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t857;
    *(uint8_t*)0x9d161c62d658510d = t857;

    // 0x479ac6ca5f8ccf85: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t858;
    *(uint8_t*)0x9d161c62d658510d = t858;

    // 0x479ac6ca5f8ccf87: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t859;
    *(uint8_t*)0x9d161c62d658510d = t859;

    // 0x479ac6ca5f8ccf89: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t860;
    *(uint8_t*)0x9d161c62d658510d = t860;

    // 0x479ac6ca5f8ccf8b: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t861;
    *(uint8_t*)0x9d161c62d658510d = t861;

    // 0x479ac6ca5f8ccf8d: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t862;
    *(uint8_t*)0x9d161c62d658510d = t862;

    // 0x479ac6ca5f8ccf8f: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t863;
    *(uint8_t*)0x9d161c62d658510d = t863;

    // 0x479ac6ca5f8ccf91: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t864;
    *(uint8_t*)0x9d161c62d658510d = t864;

    // 0x479ac6ca5f8ccf93: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t865;
    *(uint8_t*)0x9d161c62d658510d = t865;

    // 0x479ac6ca5f8ccf95: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t866;
    *(uint8_t*)0x9d161c62d658510d = t866;

    // 0x479ac6ca5f8ccf97: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t867;
    *(uint8_t*)0x9d161c62d658510d = t867;

    // 0x479ac6ca5f8ccf99: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t868;
    *(uint8_t*)0x9d161c62d658510d = t868;

    // 0x479ac6ca5f8ccf9b: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t869;
    *(uint8_t*)0x9d161c62d658510d = t869;

    // 0x479ac6ca5f8ccf9d: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t870;
    *(uint8_t*)0x9d161c62d658510d = t870;

    // 0x479ac6ca5f8ccf9f: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t871;
    *(uint8_t*)0x9d161c62d658510d = t871;

    // 0x479ac6ca5f8ccfa1: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t872;
    *(uint8_t*)0x9d161c62d658510d = t872;

    // 0x479ac6ca5f8ccfa3: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t873;
    *(uint8_t*)0x9d161c62d658510d = t873;

    // 0x479ac6ca5f8ccfa5: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t874;
    *(uint8_t*)0x9d161c62d658510d = t874;

    // 0x479ac6ca5f8ccfa7: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t875;
    *(uint8_t*)0x9d161c62d658510d = t875;

    // 0x479ac6ca5f8ccfa9: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t876;
    *(uint8_t*)0x9d161c62d658510d = t876;

    // 0x479ac6ca5f8ccfab: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t877;
    *(uint8_t*)0x9d161c62d658510d = t877;

    // 0x479ac6ca5f8ccfad: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t878;
    *(uint8_t*)0x9d161c62d658510d = t878;

    // 0x479ac6ca5f8ccfaf: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t879;
    *(uint8_t*)0x9d161c62d658510d = t879;

    // 0x479ac6ca5f8ccfb1: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t880;
    *(uint8_t*)0x9d161c62d658510d = t880;

    // 0x479ac6ca5f8ccfb3: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t881;
    *(uint8_t*)0x9d161c62d658510d = t881;

    // 0x479ac6ca5f8ccfb5: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t882;
    *(uint8_t*)0x9d161c62d658510d = t882;

    // 0x479ac6ca5f8ccfb7: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t883;
    *(uint8_t*)0x9d161c62d658510d = t883;

    // 0x479ac6ca5f8ccfb9: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t884;
    *(uint8_t*)0x9d161c62d658510d = t884;

    // 0x479ac6ca5f8ccfbb: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t885;
    *(uint8_t*)0x9d161c62d658510d = t885;

    // 0x479ac6ca5f8ccfbd: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t886;
    *(uint8_t*)0x9d161c62d658510d = t886;

    // 0x479ac6ca5f8ccfbf: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t887;
    *(uint8_t*)0x9d161c62d658510d = t887;

    // 0x479ac6ca5f8ccfc1: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t888;
    *(uint8_t*)0x9d161c62d658510d = t888;

    // 0x479ac6ca5f8ccfc3: add byte ptr [rax], al
    *(uint8_t*)0x9d161c62d658510d = t889;
    *(uint8_t*)0x9d161c62d658510d = t889;
```
