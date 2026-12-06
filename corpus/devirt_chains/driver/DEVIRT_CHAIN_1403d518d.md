# Devirtualized pseudocode — chain driver_1403d518d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d518d` |
| seed | `0x95a838d45abe6b1e` |
| insns_emulated | `3573` |
| expected_insns | `1122` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf29b21948cf8bc1b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6057 |
| stmts after lifting | 2552 |
| constant-only writes before fold | 1108 |
| constant-only writes after fold  | 1108 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 554 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.89 |

## Final register state (meta.final_regs)

```
   rax = 0x2ac0ecab0fc00dca
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf29b21948cf8bc1d
```

## CSE common sub-expressions

```
    t1 = (v2987 * v2792)
    t2 = (v2995 ^ v2993)
    t3 = (v2999 * v2993)
    t4 = (v3010 >> 0x3c)
    t5 = (v3019 >> 0x20)
    t6 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
    t7 = (v3028 ^ v3006)
    t8 = (v3062 * v2993)
    t9 = (v3075 ^ v3073)
   t10 = (v3077 * v3073)
   t11 = (v3088 >> 0x3c)
   t12 = (v3097 >> 0x20)
   t13 = (v3099 >> (zext<64>(extract<7:0>(v3090)) & 0x3f))
   t14 = (v3115 ^ v3113)
   t15 = (v3128 * v3113)
   t16 = (v3139 >> 0x3c)
   t17 = (v3148 >> 0x20)
   t18 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t19 = (v3106 ^ v3084)
   t20 = (v3164 * v3073)
   t21 = (v3157 ^ v3135)
   t22 = (v3175 * v3113)
   t23 = (v3188 ^ v3186)
   t24 = (v3190 * v3186)
   t25 = (v3201 >> 0x3c)
   t26 = (v3210 >> 0x20)
   t27 = (v3212 >> (zext<64>(extract<7:0>(v3203)) & 0x3f))
   t28 = (v3241 * v3226)
   t29 = (v3249 ^ v3247)
   t30 = (v3253 * v3247)
   t31 = (v3264 >> 0x3c)
   t32 = (v3273 >> 0x20)
   t33 = (v3275 >> (zext<64>(extract<7:0>(v3266)) & 0x3f))
   t34 = (v3219 ^ v3197)
   t35 = (v3289 * v3186)
   t36 = (v3282 ^ v3260)
   t37 = (v3300 * v3247)
   t38 = (v3315 ^ v3313)
   t39 = (v3317 * v3313)
   t40 = (v3328 >> 0x3c)
   t41 = (v3337 >> 0x20)
   t42 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t43 = (v3346 ^ v3324)
   t44 = (v3360 * v2049)
   t45 = (v3353 * v3313)
   t46 = (v3171 ^ v3069)
   t47 = (v3182 ^ v3069)
   t48 = (v3296 ^ v3069)
   t49 = (v3366 ^ v3307)
   t50 = concat(0x0, ((v3424 == 1) ? 0x1 : 0x0))
   t51 = concat(extract<63:8>(v2055), ((v3424 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v3463 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3463 == 1) ? 0x1 : 0x0))
   t54 = (v3480 ^ v3388)
   t55 = concat(0x0, ((v3494 == 0) ? 0x1 : 0x0))
   t56 = (v3509 ^ v3381)
   t57 = concat(0x0, ((v3523 == 0) ? 0x1 : 0x0))
   t58 = (v3518 | v3489)
   t59 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3554)
   t61 = (v3588 ^ v3573)
   t62 = (v3590 * v3573)
   t63 = (v3601 >> 0x3c)
   t64 = (v3610 >> 0x20)
   t65 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t66 = (v3619 ^ v3597)
   t67 = (v3626 * v3573)
   t68 = (v3633 ^ v3311)
   t69 = (v3666 ^ v3659)
   t70 = (v3575 ^ v3690)
   t71 = (v3692 * v3690)
   t72 = (v3703 >> 0x3c)
   t73 = (v3712 >> 0x20)
   t74 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t75 = (v3721 ^ v3699)
   t76 = (v3728 * v3690)
   t77 = (v3735 ^ v3311)
   t78 = (v3746 ^ v3739)
   t79 = concat(extract<63:8>(v3251), ((v3753 == 0) ? 0x1 : 0x0))
   t80 = (v3772 ^ v3770)
   t81 = (v3774 * v3770)
   t82 = (v3785 >> 0x3c)
   t83 = (v3794 >> 0x20)
   t84 = (v3796 >> (zext<64>(extract<7:0>(v3787)) & 0x3f))
   t85 = (v3803 ^ v3781)
   t86 = (v3810 * v3770)
   t87 = (v3823 ^ v3821)
   t88 = (v3825 * v3821)
   t89 = (v3836 >> 0x3c)
   t90 = (v3856 >> 0x20)
   t91 = (v3858 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
   t92 = (v3865 ^ v3832)
   t93 = (v3872 * v3821)
   t94 = (v3879 ^ v3817)
   t95 = concat(0x3f13b12bf54212, ((v3909 == 1) ? 0x1 : 0x0))
   t96 = (v3919 ^ v3917)
   t97 = (v3932 * v3917)
   t98 = (v3943 >> 0x3c)
   t99 = (v3952 >> 0x20)
  t100 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
  t101 = (v3961 ^ v3939)
  t102 = (v3968 * v3917)
  t103 = (v3975 ^ v3817)
  t104 = concat(extract<63:8>(v3555), ((v4005 == 1) ? 0x1 : 0x0))
  t105 = (v3768 ^ v4013)
  t106 = (v4015 * v4013)
  t107 = (v4026 >> 0x3c)
  t108 = (v4035 >> 0x20)
  t109 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
  t110 = (v4044 ^ v4022)
  t111 = (v4051 * v4013)
  t112 = (v4058 ^ v3817)
  t113 = concat(0x6326e68993a2b6, ((v4077 == 1) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v3251), (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v2055), (((v3424 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(extract<63:8>(v2055), ((((v3424 == 0) ? 0x1 : 0x0) | 0x1) | (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0))))
  t117 = concat(0xf54212, (0x49 & ((((v3424 == 0) ? 0x1 : 0x0) | 0x1) | (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0)))))
  t118 = concat(extract<63:8>(v3555), (((v4005 == 1) ? 0x1 : 0x0) & ((v3909 == 1) ? 0x1 : 0x0)))
  t119 = concat(extract<63:8>(v3555), ((((v4005 == 1) ? 0x1 : 0x0) & ((v3909 == 1) ? 0x1 : 0x0)) & ((v4077 == 1) ? 0x1 : 0x0)))
  t120 = zext<?>(v4137)
  t121 = zext<?>(v4190)
  t122 = (v4211 * v4204)
  t123 = (v4217 + v4213)
  t124 = (v4229 * v4204)
  t125 = zext<?>(v4254)
  t126 = zext<?>(v4257)
  t127 = (v4265 + v4231)
  t128 = zext<?>(v4277)
  t129 = zext<?>(v4306)
  t130 = zext<?>(v4314)
  t131 = (v4227 * v2057)
  t132 = zext<?>(v4373)
  t133 = zext<?>(v4381)
  t134 = zext<?>(v4488)
  t135 = (v4502 * v4489)
  t136 = (v4508 + v4504)
  t137 = (v4510 * v3555)
  t138 = (v4504 - v4518)
  t139 = (v4480 + v4533)
  t140 = (v4571 * v2792)
  t141 = zext<?>(v4577)
  t142 = zext<?>(v4580)
  t143 = zext<?>(v4588)
  t144 = zext<?>(v4593)
  t145 = (v4610 >> 0x18)
  t146 = zext<?>(v4619)
  t147 = zext<?>(v4622)
  t148 = concat(0x0, (((~(v4639) & ~(v4643)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v4647)
  t150 = zext<?>(v4656)
  t151 = (v4657 << 0x18)
  t152 = (v4661 | v4594)
  t153 = zext<?>(v4675)
  t154 = (v4690 >> 0x30)
  t155 = zext<?>(v4699)
  t156 = concat(0x0, (((~(v4717) & ~(v4721)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, ((v4737 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v4741)
  t159 = zext<?>(v4749)
  t160 = zext<?>(v4757)
  t161 = (v4758 << 0x30)
  t162 = (v4668 & v4773)
  t163 = (v4775 | v4766)
  t164 = (v4789 - v4782)
  t165 = zext<?>(v4950)
  t166 = zext<?>(v4955)
  t167 = concat(0x0, (((~(v4994) & ~(v4998)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5002)
  t169 = zext<?>(v5011)
  t170 = zext<?>(v5022)
  t171 = (v5012 << 0x18)
  t172 = (v5030 | v4956)
  t173 = zext<?>(v5053)
  t174 = concat(0x0, (((~(v5071) & ~(v5075)) == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((v5091 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5095)
  t177 = zext<?>(v5103)
  t178 = zext<?>(v5111)
  t179 = (v5037 & v5120)
  t180 = (v5112 << 0x30)
  t181 = (v5122 | v5129)
  t182 = zext<?>(v5152)
  t183 = zext<?>(v5184)
  t184 = zext<?>(v5192)
  t185 = (v5202 - v5136)
  t186 = zext<?>(v5225)
  t187 = concat(extract<63:16>(v5226), (extract<15:0>(v5225) + zext<?>(v5258)))
  t188 = zext<?>(v5272)
  t189 = zext<?>(v5281)
  t190 = zext<?>(v5289)
  t191 = (v5587 * v5595)
  t192 = (v5556 + v5597)
  t193 = (v5601 - v5597)
  t194 = (v5634 - v5597)
  t195 = (v5642 - v5654)
  t196 = (v5666 + v5658)
  t197 = (v5609 + v5654)
  t198 = (v5617 - v5654)
  t199 = (v5822 * v5595)
  t200 = (v5845 - v5830)
  t201 = (v5861 + v5853)
  t202 = (v5830 + v5890)
  t203 = (v5560 - v5913)
  t204 = (v5882 + v5915)
  t205 = (v5905 - v5830)
  t206 = (v5931 - v5890)
  t207 = (v5913 + v2782)
  t208 = (v5947 + 0xfffffffffffffe88)
  t209 = (v5977 + v5969)
  t210 = (v5987 - v5989)
  t211 = (v6001 + v5991)
  t212 = (v6016 + v6008)
  t213 = (v6028 + v5991)
  t214 = (v6047 - v5989)
  t215 = (v6043 + v5989)
  t216 = (v6049 - v6043)
  t217 = (v6035 - v6043)
  t218 = (v6095 + v6087)
  t219 = (v6119 ^ v6117)
  t220 = (v6121 * v6117)
  t221 = (v6132 >> 0x3c)
  t222 = (v6141 >> 0x20)
  t223 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t224 = (v6150 ^ v6128)
  t225 = (v6172 * v6117)
  t226 = (v6189 ^ v6185)
  t227 = (v6191 * v6185)
  t228 = (v6202 >> 0x3c)
  t229 = (v6211 >> 0x20)
  t230 = (v6213 >> (zext<64>(extract<7:0>(v6204)) & 0x3f))
  t231 = (v6183 ^ v3069)
  t232 = (v6220 ^ v6198)
  t233 = (v6245 * v6185)
  t234 = (v6258 ^ v6256)
  t235 = (v6260 * v6256)
  t236 = (v6271 >> 0x3c)
  t237 = (v6280 >> 0x20)
  t238 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
  t239 = (v6289 ^ v6267)
  t240 = (v6296 * v6256)
  t241 = (v6252 ^ v6303)
  t242 = (v6314 ^ v6307)
  t243 = (v6325 ^ v6323)
  t244 = (v6327 * v6323)
  t245 = (v6338 >> 0x3c)
  t246 = (v6347 >> 0x20)
  t247 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
  t248 = (v6356 ^ v6334)
  t249 = (v6363 * v6323)
  t250 = (v6370 ^ v6303)
  t251 = (v6383 ^ v6381)
  t252 = (v6385 * v6381)
  t253 = (v6396 >> 0x3c)
  t254 = (v6405 >> 0x20)
  t255 = (v6407 >> (zext<64>(extract<7:0>(v6398)) & 0x3f))
  t256 = (v6421 ^ v6374)
  t257 = (v6423 | v6316)
  t258 = (v6414 ^ v6392)
  t259 = (v6437 * v6381)
  t260 = (v6444 ^ v6303)
  t261 = (v6455 ^ v6448)
  t262 = (v6464 + v6227)
  t263 = (v6466 * v5834)
  t264 = (v6498 - v6474)
  t265 = (v6457 | v6430)
  t266 = concat(0x0, ((v6517 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6523)
  t268 = (v6535 ^ v6533)
  t269 = (v6537 * v6533)
  t270 = (v6548 >> 0x3c)
  t271 = (v6557 >> 0x20)
  t272 = (v6559 >> (zext<64>(extract<7:0>(v6550)) & 0x3f))
  t273 = (v6566 ^ v6544)
  t274 = (v6573 * v6533)
  t275 = (v6580 ^ v6303)
  t276 = (v6508 + v6474)
  t277 = (v6584 - v6591)
  t278 = (v6607 + v6599)
  t279 = (v6609 * v6531)
  t280 = (v6617 + v6591)
  t281 = (v6653 - v6632)
  t282 = (v6671 | v3668)
  t283 = concat(0x0, ((v6678 == 1) ? 0x1 : 0x0))
  t284 = (v6691 ^ v6689)
  t285 = (v6693 * v6689)
  t286 = (v6704 >> 0x3c)
  t287 = (v6713 >> 0x20)
  t288 = (v6715 >> (zext<64>(extract<7:0>(v6706)) & 0x3f))
  t289 = (v6722 ^ v6700)
  t290 = (v6740 * v6689)
  t291 = (v6747 ^ v3311)
  t292 = (v6769 - v6632)
  t293 = (v6789 ^ v6787)
  t294 = (v6791 * v6787)
  t295 = (v6802 >> 0x3c)
  t296 = (v6811 >> 0x20)
  t297 = (v6813 >> (zext<64>(extract<7:0>(v6804)) & 0x3f))
  t298 = (v6827 + v6779)
  t299 = (v6820 ^ v6798)
  t300 = (v6837 * v6787)
  t301 = (v6844 ^ v3817)
  t302 = (v6869 - v6632)
  t303 = (v6895 - v6861)
  t304 = (v6861 + v4389)
  t305 = (v6935 + v6927)
  t306 = (v6970 - v6977)
  t307 = (v6987 + v6979)
  t308 = (v6989 * v3555)
  t309 = (v6997 + v6977)
  t310 = -(v7001)
  t311 = (v7019 + v7011)
  t312 = (v6531 | v6480)
  t313 = (v7036 * v7029)
  t314 = (v5526 - v7001)
  t315 = (v7055 - v7038)
  t316 = (v7071 + v7063)
  t317 = (v7021 - v7038)
  t318 = (v7038 + v7001)
  t319 = (v7128 + v7120)
  t320 = (v7165 - v7169)
  t321 = (v7179 + v7171)
  t322 = (v7206 - v7169)
  t323 = (v7288 | v3496)
  t324 = (v7290 | v7042)
  t325 = (v7297 | v3465)
  t326 = (v7304 * v7315)
  t327 = (v7329 - v7323)
  t328 = (v7341 + v7333)
  t329 = (v7359 - v7355)
  t330 = (v7369 + v7361)
  t331 = (v7315 - v7357)
  t332 = (v7415 + v7407)
  t333 = -(v7450)
  t334 = concat(0xa9e690a7798b05, ((v4077 == 1) ? 0x1 : 0x0))
  t335 = concat(0xa9e690a7798b05, (((v4077 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)))
  t336 = concat(0xa9e690a7798b05, ((((v4077 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)) & ((v3909 == 1) ? 0x1 : 0x0)))
  t337 = zext<?>(v7565)
  t338 = (v7540 * v7584)
  t339 = (v7584 * v7532)
  t340 = (v7595 + v5414)
  t341 = (v7591 + zext<?>(v7601))
  t342 = (v7626 * v4489)
  t343 = (v7628 + v4518)
  t344 = zext<?>(v7642)
  t345 = zext<?>(v7645)
  t346 = zext<?>(v7653)
  t347 = zext<?>(v7662)
  t348 = zext<?>(v7667)
  t349 = zext<?>(v7675)
  t350 = zext<?>(v7684)
  t351 = zext<?>(v7687)
  t352 = zext<?>(v7696)
  t353 = (v7704 >> 0x1f)
  t354 = (v7715 >> 0x1e)
  t355 = zext<?>(v7724)
  t356 = concat(0x0, ((v7741 == 1) ? 0x1 : 0x0))
  t357 = concat(0x0, (((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v7766)
  t359 = zext<?>(v7777)
  t360 = zext<?>(v7782)
  t361 = zext<?>(v7790)
  t362 = zext<?>(v7799)
  t363 = zext<?>(v7808)
  t364 = (v7800 << 0x1f)
  t365 = (v7697 | v7816)
  t366 = (v7830 >> 0x3e)
  t367 = (v7706 >> 0x3d)
  t368 = concat(0x4542a7, ((v7848 == 1) ? 0x1 : 0x0))
  t369 = concat(extract<63:8>(v7767), ((v7861 == 1) ? 0x1 : 0x0))
  t370 = concat(0x0, (((v7741 == 1) ? 0x1 : 0x0) & ((v7861 == 1) ? 0x1 : 0x0)))
  t371 = concat(0x0, ((((v7741 == 1) ? 0x1 : 0x0) & ((v7861 == 1) ? 0x1 : 0x0)) | ((v7848 == 1) ? 0x1 : 0x0)))
  t372 = zext<?>(v7879)
  t373 = concat(extract<63:8>(v7880), ((v7885 == 1) ? 0x1 : 0x0))
  t374 = concat(0x0, ((((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0) & ((v7885 == 1) ? 0x1 : 0x0)))
  t375 = concat(extract<63:8>(v7880), (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0))
  t376 = concat(extract<63:8>(v7880), ((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) | ((((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0) & ((v7885 == 1) ? 0x1 : 0x0))))
  t377 = concat(extract<63:8>(v7880), (((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) | ((((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0) & ((v7885 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7839)))
  t378 = concat(0x0, (((((v7741 == 1) ? 0x1 : 0x0) & ((v7861 == 1) ? 0x1 : 0x0)) | ((v7848 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7832)))
  t379 = concat(extract<63:8>(v7880), ~((((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) | ((((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0) & ((v7885 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7839))))
  t380 = concat(extract<63:8>(v7880), (~((((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) | ((((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0) & ((v7885 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7839))) + (((((v7741 == 1) ? 0x1 : 0x0) & ((v7861 == 1) ? 0x1 : 0x0)) | ((v7848 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7832))))
  t381 = (v8054 & v7823)
  t382 = zext<?>(v8064)
  t383 = (v8065 << 0x3e)
  t384 = (v8056 | v8067)
  t385 = (v8074 + v8081)
  t386 = (v8083 * v7029)
  t387 = (v8097 + v8081)
  t388 = (v8081 - v8091)
  t389 = (v8120 + v8112)
  t390 = (v8104 - v8091)
  t391 = (v8152 + v8144)
  t392 = (v7632 + v8091)
  t393 = (v8170 - v8091)
  t394 = (v8241 + v6227)
  t395 = (v8243 * v8251)
  t396 = (v8257 - v8253)
  t397 = (v8279 - v8271)
  t398 = (v8289 + v8281)
  t399 = (v6848 - v8271)
  t400 = (v8319 + v8311)
  t401 = (v8271 + v4389)
  t402 = (v8345 + v8337)
  t403 = (v8380 * v8251)
  t404 = (v8386 * v8251)
  t405 = (v8392 + v8388)
  t406 = (v8388 - v8402)
  t407 = (v8414 + v8406)
  t408 = (v8416 * v6531)
  t409 = (v8406 - v8424)
  t410 = (v8436 + v8428)
  t411 = (v8458 + v8450)
  t412 = (v8480 + v8472)
  t413 = (v8502 + v8494)
  t414 = (v8382 + v4402)
  t415 = (v8516 + v8402)
  t416 = (v8524 + v8424)
  t417 = (v8572 + v8564)
  t418 = (v8574 + v6949)
  t419 = zext<?>(v8672)
  t420 = (v8675 * v8769)
  t421 = (v8775 >> 0x20)
  t422 = (v8784 >> 0x3c)
  t423 = (v8793 >> (zext<64>(extract<7:0>(v8786)) & 0x3f))
  t424 = (v8795 ^ v8771)
  t425 = (v8811 * v8769)
  t426 = (v8818 ^ v8765)
  t427 = (v8777 >> (zext<64>(extract<7:0>(v8786)) & 0x3f))
  t428 = (v8829 ^ v8771)
  t429 = (v8836 * v8769)
  t430 = (v8843 ^ v8765)
  t431 = (v8854 * v8822)
  t432 = -(v8856)
  t433 = (v8872 * v8822)
  t434 = -(v8874)
  t435 = (v8890 * v8847)
  t436 = (v8896 ^ v8765)
  t437 = (v8898 ^ v8892)
  t438 = (v8928 * v8822)
  t439 = (v8934 - v8930)
  t440 = extract<63:56>(v2048)
  t441 = extract<55:48>(v2048)
  t442 = extract<47:40>(v2048)
  t443 = extract<39:32>(v2048)
  t444 = extract<31:24>(v2048)
  t445 = extract<23:16>(v2048)
  t446 = extract<15:8>(v2048)
  t447 = extract<63:56>(v2050)
  t448 = extract<55:48>(v2050)
  t449 = extract<47:40>(v2050)
  t450 = extract<39:32>(v2050)
  t451 = extract<31:24>(v2050)
  t452 = extract<23:16>(v2050)
  t453 = extract<15:8>(v2050)
  t454 = extract<63:56>(v2054)
  t455 = extract<55:48>(v2054)
  t456 = extract<47:40>(v2054)
  t457 = extract<39:32>(v2054)
  t458 = extract<31:24>(v2054)
  t459 = extract<23:16>(v2054)
  t460 = extract<15:8>(v2054)
  t461 = extract<63:56>(v2058)
  t462 = extract<55:48>(v2058)
  t463 = extract<47:40>(v2058)
  t464 = extract<39:32>(v2058)
  t465 = extract<31:24>(v2058)
  t466 = extract<23:16>(v2058)
  t467 = extract<15:8>(v2058)
  t468 = extract<63:56>(v2056)
  t469 = extract<55:48>(v2056)
  t470 = extract<47:40>(v2056)
  t471 = extract<39:32>(v2056)
  t472 = extract<31:24>(v2056)
  t473 = extract<23:16>(v2056)
  t474 = extract<15:8>(v2056)
  t475 = extract<63:56>(v2051)
  t476 = extract<55:48>(v2051)
  t477 = extract<47:40>(v2051)
  t478 = extract<39:32>(v2051)
  t479 = extract<31:24>(v2051)
  t480 = extract<23:16>(v2051)
  t481 = extract<15:8>(v2051)
  t482 = extract<63:56>(v2053)
  t483 = extract<55:48>(v2053)
  t484 = extract<47:40>(v2053)
  t485 = extract<39:32>(v2053)
  t486 = extract<31:24>(v2053)
  t487 = extract<23:16>(v2053)
  t488 = extract<15:8>(v2053)
  t489 = extract<63:56>(v2055)
  t490 = extract<55:48>(v2055)
  t491 = extract<47:40>(v2055)
  t492 = extract<39:32>(v2055)
  t493 = extract<31:24>(v2055)
  t494 = extract<23:16>(v2055)
  t495 = extract<15:8>(v2055)
  t496 = extract<63:56>(v2057)
  t497 = extract<55:48>(v2057)
  t498 = extract<47:40>(v2057)
  t499 = extract<39:32>(v2057)
  t500 = extract<31:24>(v2057)
  t501 = extract<23:16>(v2057)
  t502 = extract<15:8>(v2057)
  t503 = extract<63:56>(v2403)
  t504 = extract<55:48>(v2403)
  t505 = extract<47:40>(v2403)
  t506 = extract<39:32>(v2403)
  t507 = extract<31:24>(v2403)
  t508 = extract<23:16>(v2403)
  t509 = extract<15:8>(v2403)
  t510 = extract<63:56>(v2059)
  t511 = extract<55:48>(v2059)
  t512 = extract<47:40>(v2059)
  t513 = extract<39:32>(v2059)
  t514 = extract<31:24>(v2059)
  t515 = extract<23:16>(v2059)
  t516 = extract<15:8>(v2059)
  t517 = extract<63:56>(v2049)
  t518 = extract<55:48>(v2049)
  t519 = extract<47:40>(v2049)
  t520 = extract<39:32>(v2049)
  t521 = extract<31:24>(v2049)
  t522 = extract<23:16>(v2049)
  t523 = extract<15:8>(v2049)
  t524 = extract<63:56>(v2792)
  t525 = extract<55:48>(v2792)
  t526 = extract<47:40>(v2792)
  t527 = extract<39:32>(v2792)
  t528 = extract<31:24>(v2792)
  t529 = extract<23:16>(v2792)
  t530 = extract<15:8>(v2792)
  t531 = extract<63:56>(v2997)
  t532 = extract<55:48>(v2997)
  t533 = extract<47:40>(v2997)
  t534 = extract<39:32>(v2997)
  t535 = extract<31:24>(v2997)
  t536 = extract<23:16>(v2997)
  t537 = extract<15:8>(v2997)
  t538 = extract<63:56>(v3226)
  t539 = extract<55:48>(v3226)
  t540 = extract<47:40>(v3226)
  t541 = extract<39:32>(v3226)
  t542 = extract<31:24>(v3226)
  t543 = extract<23:16>(v3226)
  t544 = extract<15:8>(v3226)
  t545 = extract<63:56>(v3069)
  t546 = extract<55:48>(v3069)
  t547 = extract<47:40>(v3069)
  t548 = extract<39:32>(v3069)
  t549 = extract<31:24>(v3069)
  t550 = extract<23:16>(v3069)
  t551 = extract<15:8>(v3069)
  t552 = (v3402 - v3409)
  t553 = (v3395 - v3441)
  t554 = (extract<31:0>(v3478) & extract<31:0>(v3552))
  t555 = extract<63:56>(v3555)
  t556 = extract<55:48>(v3555)
  t557 = extract<47:40>(v3555)
  t558 = extract<39:32>(v3555)
  t559 = extract<31:24>(v3554)
  t560 = extract<23:16>(v3554)
  t561 = extract<15:8>(v3554)
  t562 = extract<63:56>(v3251)
  t563 = extract<55:48>(v3251)
  t564 = extract<47:40>(v3251)
  t565 = extract<39:32>(v3251)
  t566 = extract<31:24>(v3251)
  t567 = extract<23:16>(v3251)
  t568 = extract<15:8>(v3251)
  t569 = extract<63:56>(v3311)
  t570 = extract<55:48>(v3311)
  t571 = extract<47:40>(v3311)
  t572 = extract<39:32>(v3311)
  t573 = extract<31:24>(v3311)
  t574 = extract<23:16>(v3311)
  t575 = extract<15:8>(v3311)
  t576 = extract<63:56>(v3668)
  t577 = extract<55:48>(v3668)
  t578 = extract<47:40>(v3668)
  t579 = extract<39:32>(v3668)
  t580 = extract<31:24>(v3668)
  t581 = extract<23:16>(v3668)
  t582 = extract<15:8>(v3668)
  t583 = extract<63:56>(v3748)
  t584 = extract<55:48>(v3748)
  t585 = extract<47:40>(v3748)
  t586 = extract<39:32>(v3748)
  t587 = extract<31:24>(v3748)
  t588 = extract<23:16>(v3748)
  t589 = extract<15:8>(v3748)
  t590 = (v3894 - v3901)
  t591 = ((v3909 == 1) ? 0x1 : 0x0)
  t592 = extract<63:56>(v3768)
  t593 = extract<55:48>(v3768)
  t594 = extract<47:40>(v3768)
  t595 = extract<39:32>(v3768)
  t596 = extract<31:24>(v3768)
  t597 = extract<23:16>(v3768)
  t598 = extract<15:8>(v3768)
  t599 = extract<63:56>(v3817)
  t600 = extract<55:48>(v3817)
  t601 = extract<47:40>(v3817)
  t602 = extract<39:32>(v3817)
  t603 = extract<31:24>(v3817)
  t604 = extract<23:16>(v3817)
  t605 = extract<15:8>(v3817)
  t606 = (v3979 - v3997)
  t607 = ((v4005 == 1) ? 0x1 : 0x0)
  t608 = (v4062 - v4069)
  t609 = ((v4077 == 1) ? 0x1 : 0x0)
  t610 = ((((v4005 == 1) ? 0x1 : 0x0) & ((v3909 == 1) ? 0x1 : 0x0)) & ((v4077 == 1) ? 0x1 : 0x0))
  t611 = zext<?>(v4136)
  t612 = (0x49 & ((((v3424 == 0) ? 0x1 : 0x0) | 0x1) | (((v3753 == 0) ? 0x1 : 0x0) | ((v3673 == 0) ? 0x1 : 0x0))))
  t613 = zext<?>(v4189)
  t614 = extract<63:56>(v4191)
  t615 = extract<55:48>(v4191)
  t616 = extract<47:40>(v4191)
  t617 = extract<39:32>(v4191)
  t618 = extract<31:24>(v4190)
  t619 = extract<23:16>(v4190)
  t620 = extract<15:8>(v4190)
  t621 = extract<31:0>(v3362)
  t622 = (v4254 << 0x11)
  t623 = (v4257 ^ extract<31:0>(v3362))
  t624 = (v4277 >> 0x5)
  t625 = (v4306 ^ v4277)
  t626 = extract<63:56>(v4324)
  t627 = extract<55:48>(v4324)
  t628 = extract<47:40>(v4324)
  t629 = extract<39:32>(v4324)
  t630 = extract<31:24>(v4324)
  t631 = extract<23:16>(v4324)
  t632 = extract<15:8>(v4324)
  t633 = (v4314 << 0x19)
  t634 = (v4373 ^ v4314)
  t635 = extract<63:56>(v4415)
  t636 = extract<55:48>(v4415)
  t637 = extract<47:40>(v4415)
  t638 = extract<39:32>(v4415)
  t639 = extract<31:24>(v4415)
  t640 = extract<23:16>(v4415)
  t641 = extract<15:8>(v4415)
  t642 = extract<63:56>(v4441)
  t643 = extract<55:48>(v4441)
  t644 = extract<47:40>(v4441)
  t645 = extract<39:32>(v4441)
  t646 = extract<31:24>(v4441)
  t647 = extract<23:16>(v4441)
  t648 = extract<15:8>(v4441)
  t649 = ~(v4381)
  t650 = extract<63:56>(v4489)
  t651 = extract<55:48>(v4489)
  t652 = extract<47:40>(v4489)
  t653 = extract<39:32>(v4489)
  t654 = extract<31:24>(v4488)
  t655 = extract<23:16>(v4488)
  t656 = extract<15:8>(v4488)
  t657 = extract<63:56>(v4518)
  t658 = extract<55:48>(v4518)
  t659 = extract<47:40>(v4518)
  t660 = extract<39:32>(v4518)
  t661 = extract<31:24>(v4518)
  t662 = extract<23:16>(v4518)
  t663 = extract<15:8>(v4518)
  t664 = extract<63:56>(v4533)
  t665 = extract<55:48>(v4533)
  t666 = extract<47:40>(v4533)
  t667 = extract<39:32>(v4533)
  t668 = extract<31:24>(v4533)
  t669 = extract<23:16>(v4533)
  t670 = extract<15:8>(v4533)
  t671 = extract<63:56>(v4552)
  t672 = extract<55:48>(v4552)
  t673 = extract<47:40>(v4552)
  t674 = extract<39:32>(v4552)
  t675 = extract<31:24>(v4552)
  t676 = extract<23:16>(v4552)
  t677 = extract<15:8>(v4552)
  t678 = extract<31:0>(v4573)
  t679 = (v4577 & 0xfffffc)
  t680 = (v4588 & 0xffffff)
  t681 = extract<31:0>(v4612)
  t682 = (v4619 & 0xffffff)
  t683 = (v4580 - v4593)
  t684 = extract<31:0>(v4645)
  t685 = extract<31:0>((v4648 + v4612))
  t686 = (v4656 & 0xffffff)
  t687 = extract<31:0>(v4692)
  t688 = (v4622 - v4675)
  t689 = (v4647 & 0xffffff)
  t690 = (extract<31:0>(v4739) & extract<31:0>(v4645))
  t691 = (v4741 | extract<31:0>(v4723))
  t692 = (v4749 + v4699)
  t693 = (v4950 & 0xffffff)
  t694 = (v4580 - v4955)
  t695 = extract<31:0>(v5000)
  t696 = (extract<31:0>(v4612) + v5002)
  t697 = (v5011 & 0xffffff)
  t698 = (v4622 - v5022)
  t699 = (v5002 & 0xffffff)
  t700 = (extract<31:0>(v5093) & extract<31:0>(v5000))
  t701 = (v5095 | extract<31:0>(v5077))
  t702 = (v5103 + v5053)
  t703 = (v5152 & 0x3ffff)
  t704 = (extract<31:0>(v3362) >> 0x12)
  t705 = extract<31:0>(v5264)
  t706 = (v5272 << 0x12)
  t707 = (v5281 | v5192)
  t708 = extract<31:24>(v5289)
  t709 = extract<23:16>(v5289)
  t710 = extract<15:8>(v5289)
  t711 = extract<63:56>(v6109)
  t712 = extract<55:48>(v6109)
  t713 = extract<47:40>(v6109)
  t714 = extract<39:32>(v6109)
  t715 = extract<31:24>(v6109)
  t716 = extract<23:16>(v6109)
  t717 = extract<15:8>(v6109)
  t718 = extract<63:56>(v6227)
  t719 = extract<55:48>(v6227)
  t720 = extract<47:40>(v6227)
  t721 = extract<39:32>(v6227)
  t722 = extract<31:24>(v6227)
  t723 = extract<23:16>(v6227)
  t724 = extract<15:8>(v6227)
  t725 = (extract<31:0>(v6521) & 0x1)
  t726 = extract<63:56>(v6531)
  t727 = extract<55:48>(v6531)
  t728 = extract<47:40>(v6531)
  t729 = extract<39:32>(v6531)
  t730 = extract<31:24>(v6523)
  t731 = extract<23:16>(v6523)
  t732 = extract<15:8>(v6523)
  t733 = extract<63:56>(v6751)
  t734 = extract<55:48>(v6751)
  t735 = extract<47:40>(v6751)
  t736 = extract<39:32>(v6751)
  t737 = extract<31:24>(v6751)
  t738 = extract<23:16>(v6751)
  t739 = extract<15:8>(v6751)
  t740 = extract<63:56>(v6949)
  t741 = extract<55:48>(v6949)
  t742 = extract<47:40>(v6949)
  t743 = extract<39:32>(v6949)
  t744 = extract<31:24>(v6949)
  t745 = extract<23:16>(v6949)
  t746 = extract<15:8>(v6949)
  t747 = extract<63:56>(v7029)
  t748 = extract<55:48>(v7029)
  t749 = extract<47:40>(v7029)
  t750 = extract<39:32>(v7029)
  t751 = extract<31:24>(v7029)
  t752 = extract<23:16>(v7029)
  t753 = extract<15:8>(v7029)
  t754 = extract<63:56>(v7144)
  t755 = extract<55:48>(v7144)
  t756 = extract<47:40>(v7144)
  t757 = extract<39:32>(v7144)
  t758 = extract<31:24>(v7144)
  t759 = extract<23:16>(v7144)
  t760 = extract<15:8>(v7144)
  t761 = extract<63:56>(v7269)
  t762 = extract<55:48>(v7269)
  t763 = extract<47:40>(v7269)
  t764 = extract<39:32>(v7269)
  t765 = extract<31:24>(v7269)
  t766 = extract<23:16>(v7269)
  t767 = extract<15:8>(v7269)
  t768 = extract<63:56>(v7431)
  t769 = extract<55:48>(v7431)
  t770 = extract<47:40>(v7431)
  t771 = extract<39:32>(v7431)
  t772 = extract<31:24>(v7431)
  t773 = extract<23:16>(v7431)
  t774 = extract<15:8>(v7431)
  t775 = ((((v4077 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)) & ((v3909 == 1) ? 0x1 : 0x0))
  t776 = zext<?>(v7564)
  t777 = extract<63:56>(v7599)
  t778 = extract<55:48>(v7599)
  t779 = extract<47:40>(v7599)
  t780 = extract<39:32>(v7599)
  t781 = extract<31:24>(v7599)
  t782 = extract<23:16>(v7599)
  t783 = extract<15:8>(v7599)
  t784 = extract<31:0>(v6187)
  t785 = (v7642 & 0x2274fdc2)
  t786 = (v7645 + v7645)
  t787 = extract<31:0>((v7640 + v6187))
  t788 = (v7662 & 0x7fffffff)
  t789 = -(v7653)
  t790 = extract<31:0>((v7676 + v6187))
  t791 = (v7684 + 0x2274fdc2)
  t792 = (v7687 & 0x7fffffff)
  t793 = (extract<31:0>(v7717) & 0xa854f14)
  t794 = (v7667 - 0x2274fdc2)
  t795 = (v7696 - v7667)
  t796 = (extract<31:0>(v7708) + extract<31:0>(v7747))
  t797 = extract<31:0>((v7767 + v7775))
  t798 = (v7777 & 0x7fffffff)
  t799 = (v7777 - v7724)
  t800 = (v7790 - extract<31:0>(v7764))
  t801 = (0x7fffffff & v7799)
  t802 = (v7782 - 0x4542a78a)
  t803 = (v7766 & 0x7fffffff)
  t804 = (v7724 | extract<31:0>(v7764))
  t805 = (v7808 - v7782)
  t806 = extract<63:56>(v7906)
  t807 = extract<55:48>(v7906)
  t808 = extract<47:40>(v7906)
  t809 = extract<39:32>(v7906)
  t810 = extract<31:24>(v7906)
  t811 = extract<23:16>(v7906)
  t812 = extract<15:8>(v7906)
  t813 = extract<63:56>(v7919)
  t814 = extract<55:48>(v7919)
  t815 = extract<47:40>(v7919)
  t816 = extract<39:32>(v7919)
  t817 = extract<31:24>(v7919)
  t818 = extract<23:16>(v7919)
  t819 = extract<15:8>(v7919)
  t820 = extract<63:56>(v7932)
  t821 = extract<55:48>(v7932)
  t822 = extract<47:40>(v7932)
  t823 = extract<39:32>(v7932)
  t824 = extract<31:24>(v7932)
  t825 = extract<23:16>(v7932)
  t826 = extract<15:8>(v7932)
  t827 = extract<63:56>(v7945)
  t828 = extract<55:48>(v7945)
  t829 = extract<47:40>(v7945)
  t830 = extract<39:32>(v7945)
  t831 = extract<31:24>(v7945)
  t832 = extract<23:16>(v7945)
  t833 = extract<15:8>(v7945)
  t834 = extract<63:56>(v7958)
  t835 = extract<55:48>(v7958)
  t836 = extract<47:40>(v7958)
  t837 = extract<39:32>(v7958)
  t838 = extract<31:24>(v7958)
  t839 = extract<23:16>(v7958)
  t840 = extract<15:8>(v7958)
  t841 = extract<63:56>(v7500)
  t842 = extract<55:48>(v7500)
  t843 = extract<47:40>(v7500)
  t844 = extract<39:32>(v7500)
  t845 = extract<31:24>(v7500)
  t846 = extract<23:16>(v7500)
  t847 = extract<15:8>(v7500)
  t848 = extract<63:56>(v7618)
  t849 = extract<55:48>(v7618)
  t850 = extract<47:40>(v7618)
  t851 = extract<39:32>(v7618)
  t852 = extract<31:24>(v7618)
  t853 = extract<23:16>(v7618)
  t854 = extract<15:8>(v7618)
  t855 = extract<63:56>(v8006)
  t856 = extract<55:48>(v8006)
  t857 = extract<47:40>(v8006)
  t858 = extract<39:32>(v8006)
  t859 = extract<31:24>(v8006)
  t860 = extract<23:16>(v8006)
  t861 = extract<15:8>(v8006)
  t862 = (~((((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) | ((((~(v7758) & ~(v7762)) == 1) ? 0x1 : 0x0) & ((v7885 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7839))) + (((((v7741 == 1) ? 0x1 : 0x0) & ((v7861 == 1) ? 0x1 : 0x0)) | ((v7848 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7832)))
  t863 = zext<?>(v8063)
  t864 = extract<63:56>(v8222)
  t865 = extract<55:48>(v8222)
  t866 = extract<47:40>(v8222)
  t867 = extract<39:32>(v8222)
  t868 = extract<31:24>(v8222)
  t869 = extract<23:16>(v8222)
  t870 = extract<15:8>(v8222)
  t871 = extract<63:56>(v8361)
  t872 = extract<55:48>(v8361)
  t873 = extract<47:40>(v8361)
  t874 = extract<39:32>(v8361)
  t875 = extract<31:24>(v8361)
  t876 = extract<23:16>(v8361)
  t877 = extract<15:8>(v8361)
  t878 = concat(v7996, v7997, v7998, v7999, v8000, v8001, v8002, v8003, v8009, v8010, v8011, v8012, v8013, v8014, v8015, v8016)
  t879 = extract<63:56>(v8654)
  t880 = extract<55:48>(v8654)
  t881 = extract<47:40>(v8654)
  t882 = extract<39:32>(v8654)
  t883 = extract<31:24>(v8654)
  t884 = extract<23:16>(v8654)
  t885 = extract<15:8>(v8654)
  t886 = extract<63:56>(v8630)
  t887 = extract<55:48>(v8630)
  t888 = extract<47:40>(v8630)
  t889 = extract<39:32>(v8630)
  t890 = extract<31:24>(v8630)
  t891 = extract<23:16>(v8630)
  t892 = extract<15:8>(v8630)
  t893 = extract<63:56>(v8638)
  t894 = extract<55:48>(v8638)
  t895 = extract<47:40>(v8638)
  t896 = extract<39:32>(v8638)
  t897 = extract<31:24>(v8638)
  t898 = extract<23:16>(v8638)
  t899 = extract<15:8>(v8638)
  t900 = extract<63:56>(v8670)
  t901 = extract<55:48>(v8670)
  t902 = extract<47:40>(v8670)
  t903 = extract<39:32>(v8670)
  t904 = extract<31:24>(v8670)
  t905 = extract<23:16>(v8670)
  t906 = extract<15:8>(v8670)
  t907 = extract<63:56>(v8668)
  t908 = extract<55:48>(v8668)
  t909 = extract<47:40>(v8668)
  t910 = extract<39:32>(v8668)
  t911 = extract<31:24>(v8668)
  t912 = extract<23:16>(v8668)
  t913 = extract<15:8>(v8668)
  t914 = (v8767 - 0xfffffffffffffffd)
  t915 = extract<7:0>(v8930)
  t916 = (0x2 * extract<7:0>(v8930))
  t917 = (0x3 * extract<7:0>(v8930))
  t918 = (0x4 * extract<7:0>(v8930))
  t919 = (0x5 * extract<7:0>(v8930))
  t920 = (0x6 * extract<7:0>(v8930))
  t921 = (0x7 * extract<7:0>(v8930))
  t922 = (0x8 * extract<7:0>(v8930))
  t923 = (0x9 * extract<7:0>(v8930))
  t924 = (0xa * extract<7:0>(v8930))
  t925 = (0xb * extract<7:0>(v8930))
  t926 = (0xc * extract<7:0>(v8930))
  t927 = (0xd * extract<7:0>(v8930))
  t928 = (0xe * extract<7:0>(v8930))
  t929 = (0xf * extract<7:0>(v8930))
  t930 = (0x10 * extract<7:0>(v8930))
  t931 = (0x11 * extract<7:0>(v8930))
  t932 = (0x12 * extract<7:0>(v8930))
  t933 = (0x13 * extract<7:0>(v8930))
  t934 = (0x14 * extract<7:0>(v8930))
  t935 = (0x15 * extract<7:0>(v8930))
  t936 = (0x16 * extract<7:0>(v8930))
  t937 = (0x17 * extract<7:0>(v8930))
  t938 = (0x18 * extract<7:0>(v8930))
  t939 = (0x19 * extract<7:0>(v8930))
  t940 = (0x1a * extract<7:0>(v8930))
  t941 = (0x1b * extract<7:0>(v8930))
  t942 = (0x1c * extract<7:0>(v8930))
  t943 = (0x1d * extract<7:0>(v8930))
  t944 = (0x1e * extract<7:0>(v8930))
  t945 = (0x1f * extract<7:0>(v8930))
  t946 = (0x20 * extract<7:0>(v8930))
  t947 = (0x21 * extract<7:0>(v8930))
  t948 = (0x22 * extract<7:0>(v8930))
  t949 = (0x23 * extract<7:0>(v8930))
  t950 = (0x24 * extract<7:0>(v8930))
  t951 = (0x25 * extract<7:0>(v8930))
  t952 = (0x26 * extract<7:0>(v8930))
  t953 = (0x27 * extract<7:0>(v8930))
  t954 = (0x28 * extract<7:0>(v8930))
  t955 = (0x29 * extract<7:0>(v8930))
  t956 = (0x2a * extract<7:0>(v8930))
  t957 = (0x2b * extract<7:0>(v8930))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401865a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd1078: mov rbp, rsp
    rbp = v2770;

    // 0x141cd1082: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141cd108b: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141cd1093: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141cd1121: imul rax, rdx
    rax = v2975;

    // 0x141cd112f: imul rcx, rsi
    rcx = t1;

    // 0x141cd113d: mov rsi, rcx
    rsi = v2989;

    // 0x141cd1140: mov rdi, rcx
    rdi = v2989;

    // 0x141cd1143: xor rsi, rdx
    rsi = t2;

    // 0x141cd1146: imul rsi, rdx
    rsi = t3;

    // 0x141cd114a: mov rcx, rsi
    rcx = v3006;

    // 0x141cd114d: shr rcx, 0x3c
    rcx = t4;

    // 0x141cd1151: mov r13, rsi
    r13 = v3006;

    // 0x141cd1154: shr r13, 0x20
    r13 = t5;

    // 0x141cd1158: shr r13, cl
    r13 = t6;

    // 0x141cd1165: xor r13, rsi
    r13 = t7;

    // 0x141cd1168: imul r13, rdx
    r13 = t8;

    // 0x141cd1176: mov r8, rdi
    r8 = v2997;

    // 0x141cd1179: xor r8, rsi
    r8 = t9;

    // 0x141cd117c: imul r8, rsi
    r8 = t10;

    // 0x141cd1180: mov rcx, r8
    rcx = v3084;

    // 0x141cd1183: shr rcx, 0x3c
    rcx = t11;

    // 0x141cd1187: mov rax, r8
    rax = v3084;

    // 0x141cd118a: shr rax, 0x20
    rax = t12;

    // 0x141cd118e: shr rax, cl
    rax = t13;

    // 0x141cd119b: mov r11, rdi
    r11 = v2997;

    // 0x141cd11a2: xor r11, r9
    r11 = t14;

    // 0x141cd11a5: imul r11, r9
    r11 = t15;

    // 0x141cd11a9: mov rcx, r11
    rcx = v3135;

    // 0x141cd11ac: shr rcx, 0x3c
    rcx = t16;

    // 0x141cd11b0: mov rdx, r11
    rdx = v3135;

    // 0x141cd11b3: shr rdx, 0x20
    rdx = t17;

    // 0x141cd11b7: shr rdx, cl
    rdx = t18;

    // 0x141cd11ba: xor rax, r8
    rax = t19;

    // 0x141cd11bd: imul rax, rsi
    rax = t20;

    // 0x141cd11c1: xor rdx, r11
    rdx = t21;

    // 0x141cd11c4: imul rdx, r9
    rdx = t22;

    // 0x141cd11d2: mov r9, rdi
    r9 = v2997;

    // 0x141cd11d5: xor r9, rsi
    r9 = t23;

    // 0x141cd11d8: imul r9, rsi
    r9 = t24;

    // 0x141cd11dc: mov rcx, r9
    rcx = v3197;

    // 0x141cd11df: shr rcx, 0x3c
    rcx = t25;

    // 0x141cd11e3: mov r8, r9
    r8 = v3197;

    // 0x141cd11e6: shr r8, 0x20
    r8 = t26;

    // 0x141cd11ea: shr r8, cl
    r8 = t27;

    // 0x141cd11ed: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141cd120a: imul rdi, rcx
    rdi = t28;

    // 0x141cd1218: mov rbx, rdi
    rbx = v3243;

    // 0x141cd121b: mov r14, rdi
    r14 = v3243;

    // 0x141cd121e: xor rbx, r11
    rbx = t29;

    // 0x141cd1221: imul rbx, r11
    rbx = t30;

    // 0x141cd1225: mov rcx, rbx
    rcx = v3260;

    // 0x141cd1228: shr rcx, 0x3c
    rcx = t31;

    // 0x141cd122c: mov rdi, rbx
    rdi = v3260;

    // 0x141cd122f: shr rdi, 0x20
    rdi = t32;

    // 0x141cd1233: shr rdi, cl
    rdi = t33;

    // 0x141cd1236: xor r8, r9
    r8 = t34;

    // 0x141cd1239: imul r8, rsi
    r8 = t35;

    // 0x141cd123d: xor rdi, rbx
    rdi = t36;

    // 0x141cd1240: imul rdi, r11
    rdi = t37;

    // 0x141cd1244: mov rbx, rdi
    rbx = v3307;

    // 0x141cd1251: mov rsi, r14
    rsi = v3251;

    // 0x141cd1254: xor rsi, r9
    rsi = t38;

    // 0x141cd1257: imul rsi, r9
    rsi = t39;

    // 0x141cd125b: mov rcx, rsi
    rcx = v3324;

    // 0x141cd125e: shr rcx, 0x3c
    rcx = t40;

    // 0x141cd1262: mov r11, rsi
    r11 = v3324;

    // 0x141cd1265: shr r11, 0x20
    r11 = t41;

    // 0x141cd1269: shr r11, cl
    r11 = t42;

    // 0x141cd126c: xor r11, rsi
    r11 = t43;

    // 0x141cd1279: imul r10, qword ptr [r12 + 0x170]
    r10 = t44;

    // 0x141cd1282: imul r11, r9
    r11 = t45;

    // 0x141cd128a: xor rax, r13
    rax = t46;

    // 0x141cd128d: xor rdx, r13
    rdx = t47;

    // 0x141cd1290: xor r8, r13
    r8 = t48;

    // 0x141cd1293: xor r11, rdi
    r11 = t49;

    // 0x141cd12a5: sete sil
    rsi = t50;

    // 0x141cd12b0: setne r15b
    r15 = t51;

    // 0x141cd12c6: setne r9b
    r9 = t52;

    // 0x141cd12d1: sete sil
    rsi = t53;

    // 0x141cd12e2: xor rcx, rdx
    rcx = t54;

    // 0x141cd12e5: setne r8b
    r8 = t55;

    // 0x141cd12fd: xor rdx, rax
    rdx = t56;

    // 0x141cd1300: setne r8b
    r8 = t57;

    // 0x141cd130d: or rdx, rcx
    rdx = t58;

    // 0x141cd1310: sete al
    rax = t59;

    // 0x141cd1313: and esi, eax
    rsi = t60;

    // 0x141cd1323: mov r9, r14
    r9 = v3251;

    // 0x141cd132d: mov rdx, r14
    rdx = v3251;

    // 0x141cd1330: xor rdx, rax
    rdx = t61;

    // 0x141cd1333: imul rdx, rax
    rdx = t62;

    // 0x141cd1337: mov rcx, rdx
    rcx = v3597;

    // 0x141cd133a: shr rcx, 0x3c
    rcx = t63;

    // 0x141cd133e: mov r8, rdx
    r8 = v3597;

    // 0x141cd1341: shr r8, 0x20
    r8 = t64;

    // 0x141cd1345: shr r8, cl
    r8 = t65;

    // 0x141cd1348: xor r8, rdx
    r8 = t66;

    // 0x141cd134b: imul r8, rax
    r8 = t67;

    // 0x141cd134f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x141cd135b: xor r8, rbx
    r8 = t68;

    // 0x141cd1368: xor rcx, r8
    rcx = t69;

    // 0x141cd1380: xor r9, rdx
    r9 = t70;

    // 0x141cd1383: imul r9, rdx
    r9 = t71;

    // 0x141cd1387: mov rcx, r9
    rcx = v3699;

    // 0x141cd138a: shr rcx, 0x3c
    rcx = t72;

    // 0x141cd138e: mov r11, r9
    r11 = v3699;

    // 0x141cd1391: shr r11, 0x20
    r11 = t73;

    // 0x141cd1395: shr r11, cl
    r11 = t74;

    // 0x141cd1398: xor r11, r9
    r11 = t75;

    // 0x141cd139b: imul r11, rdx
    r11 = t76;

    // 0x141cd139f: xor r11, rbx
    r11 = t77;

    // 0x141cd13ac: xor rcx, r11
    rcx = t78;

    // 0x141cd13b6: setne r14b
    r14 = t79;

    // 0x141cd13ba: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141cd13cc: mov r11, rbx
    r11 = v3768;

    // 0x141cd13cf: xor r11, r9
    r11 = t80;

    // 0x141cd13d2: imul r11, r9
    r11 = t81;

    // 0x141cd13d6: mov rcx, r11
    rcx = v3781;

    // 0x141cd13d9: shr rcx, 0x3c
    rcx = t82;

    // 0x141cd13dd: mov rdx, r11
    rdx = v3781;

    // 0x141cd13e0: shr rdx, 0x20
    rdx = t83;

    // 0x141cd13e4: shr rdx, cl
    rdx = t84;

    // 0x141cd13e7: xor rdx, r11
    rdx = t85;

    // 0x141cd13ea: imul rdx, r9
    rdx = t86;

    // 0x141cd13f8: mov r11, rbx
    r11 = v3768;

    // 0x141cd13fb: xor r11, r9
    r11 = t87;

    // 0x141cd13fe: imul r11, r9
    r11 = t88;

    // 0x141cd1402: mov rcx, r11
    rcx = v3832;

    // 0x141cd1405: shr rcx, 0x3c
    rcx = t89;

    // 0x141cd1410: mov r12, r11
    r12 = v3832;

    // 0x141cd1413: shr r12, 0x20
    r12 = t90;

    // 0x141cd1417: shr r12, cl
    r12 = t91;

    // 0x141cd141a: xor r12, r11
    r12 = t92;

    // 0x141cd141d: imul r12, r9
    r12 = t93;

    // 0x141cd1421: mov r8, qword ptr [rbp - 0x50]
    r8 = v2881;

    // 0x141cd142b: xor r12, rdx
    r12 = t94;

    // 0x141cd143b: sete dil
    rdi = t95;

    // 0x141cd144d: mov r11, rbx
    r11 = v3768;

    // 0x141cd1457: xor r11, r9
    r11 = t96;

    // 0x141cd145a: imul r11, r9
    r11 = t97;

    // 0x141cd145e: mov rcx, r11
    rcx = v3939;

    // 0x141cd1461: shr rcx, 0x3c
    rcx = t98;

    // 0x141cd1465: mov r12, r11
    r12 = v3939;

    // 0x141cd1468: shr r12, 0x20
    r12 = t99;

    // 0x141cd146c: shr r12, cl
    r12 = t100;

    // 0x141cd146f: xor r12, r11
    r12 = t101;

    // 0x141cd1472: imul r12, r9
    r12 = t102;

    // 0x141cd1476: xor r12, rdx
    r12 = t103;

    // 0x141cd148d: sete sil
    rsi = t104;

    // 0x141cd149f: xor rbx, r9
    rbx = t105;

    // 0x141cd14a2: imul rbx, r9
    rbx = t106;

    // 0x141cd14a6: mov rcx, rbx
    rcx = v4022;

    // 0x141cd14a9: shr rcx, 0x3c
    rcx = t107;

    // 0x141cd14ad: mov r12, rbx
    r12 = v4022;

    // 0x141cd14b0: shr r12, 0x20
    r12 = t108;

    // 0x141cd14b4: shr r12, cl
    r12 = t109;

    // 0x141cd14b7: xor r12, rbx
    r12 = t110;

    // 0x141cd14ba: imul r12, r9
    r12 = t111;

    // 0x141cd14be: xor r12, rdx
    r12 = t112;

    // 0x141cd14ce: sete r9b
    r9 = t113;

    // 0x141cd14d6: or r14b, byte ptr [rbp - 0x28]
    r14 = t114;

    // 0x141cd14dd: or r15b, cl
    r15 = t115;

    // 0x141cd14e0: or r15b, r14b
    r15 = t116;

    // 0x141cd14e5: and al, r15b
    rax = t117;

    // 0x141cd14e8: and sil, dil
    rsi = t118;

    // 0x141cd14eb: and sil, r9b
    rsi = t119;

    // 0x141cd14ee: movzx ecx, sil
    rcx = t120;

    // 0x141cd1507: or rcx, rdx
    rcx = v4158;

    // 0x141cd1511: movzx eax, al
    rax = t121;

    // 0x141cd1518: or rax, rcx
    rax = v4191;

    // 0x141cd1525: imul rcx, rax
    rcx = t122;

    // 0x141cd1533: add rdx, rcx
    rdx = t123;

    // 0x141cd1536: mov rdi, rdx
    rdi = v4219;

    // 0x141cd1543: imul rdx, rax
    rdx = t124;

    // 0x141cd1547: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x141cd1554: mov eax, r10d
    rax = t125;

    // 0x141cd1557: shl eax, cl
    rax = t126;

    // 0x141cd1563: add rcx, rdx
    rcx = t127;

    // 0x141cd1566: mov r8, rcx
    r8 = v4267;

    // 0x141cd1569: xor eax, r10d
    rax = t128;

    // 0x141cd156f: mov rbx, r14
    rbx = v4235;

    // 0x141cd1578: mov edx, eax
    rdx = t128;

    // 0x141cd157a: shr edx, cl
    rdx = t129;

    // 0x141cd157c: xor edx, eax
    rdx = t130;

    // 0x141cd157e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x141cd1585: imul rdi, qword ptr [rsi + 0x120]
    rdi = t131;

    // 0x141cd15ab: mov edi, edx
    rdi = t130;

    // 0x141cd15ad: shl edi, cl
    rdi = t132;

    // 0x141cd15af: xor edi, edx
    rdi = t133;

    // 0x141cd15b1: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x141cd15bb: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x141cd15c9: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x141cd15d7: mov rax, qword ptr [rsi + 0xf0]
    rax = v2406;

    // 0x141cd15e5: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x141cd160c: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x141cd161d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3043;

    // 0x141cd1625: not edi
    rdi = t134;

    // 0x141cd1638: imul rax, rdi
    rax = t135;

    // 0x141cd163c: mov rdx, r10
    rdx = v3362;

    // 0x141cd163f: add rdx, rax
    rdx = t136;

    // 0x141cd1642: imul rdx, qword ptr [rbp - 0x58]
    rdx = t137;

    // 0x141cd164e: sub rax, rdx
    rax = t138;

    // 0x141cd1658: add rcx, rax
    rcx = t139;

    // 0x141cd166c: imul r8, qword ptr [rbp - 0x48]
    r8 = t140;

    // 0x141cd1671: mov r13d, r8d
    r13 = t141;

    // 0x141cd1674: and r13d, 0xfffffc
    r13 = t142;

    // 0x141cd167b: lea edx, [rsi + r8]
    rdx = t143;

    // 0x141cd1684: and edx, eax
    rdx = t144;

    // 0x141cd1686: mov r11, rsi
    r11 = v4486;

    // 0x141cd168d: mov rdi, r8
    rdi = v4573;

    // 0x141cd1690: shr rdi, 0x18
    rdi = t145;

    // 0x141cd1694: mov r14d, edi
    r14 = t146;

    // 0x141cd1697: and r14d, eax
    r14 = t147;

    // 0x141cd16a0: seta r12b
    r12 = t148;

    // 0x141cd16a4: add r11d, r12d
    r11 = t149;

    // 0x141cd16a7: lea r9d, [r11 + rdi]
    r9 = t150;

    // 0x141cd16ab: mov ecx, r9d
    rcx = t150;

    // 0x141cd16ae: shl r9, 0x18
    r9 = t151;

    // 0x141cd16b2: or r9, rdx
    r9 = t152;

    // 0x141cd16b5: and ecx, eax
    rcx = t153;

    // 0x141cd16bb: mov rdx, r8
    rdx = v4573;

    // 0x141cd16be: shr rdx, 0x30
    rdx = t154;

    // 0x141cd16c2: add esi, edx
    rsi = t155;

    // 0x141cd16c9: seta al
    rax = t156;

    // 0x141cd16d5: sete cl
    rcx = t157;

    // 0x141cd16d8: and ecx, r12d
    rcx = t158;

    // 0x141cd16db: or ecx, eax
    rcx = t159;

    // 0x141cd16dd: add ecx, esi
    rcx = t160;

    // 0x141cd16df: shl rcx, 0x30
    rcx = t161;

    // 0x141cd16ed: and r9, rax
    r9 = t162;

    // 0x141cd16f0: or r9, rcx
    r9 = t163;

    // 0x141cd16fa: sub rax, r9
    rax = t164;

    // 0x141cd16fd: mov r11, qword ptr [rbp - 0x38]
    r11 = v2911;

    // 0x141cd1701: imul rax, r11
    rax = v4791;

    // 0x141cd1723: mov r12, rbx
    r12 = v4287;

    // 0x141cd1736: imul r9, r11
    r9 = v4837;

    // 0x141cd173d: mov rax, qword ptr [rbp - 0x18]
    rax = v2935;

    // 0x141cd1766: sub rax, rsi
    rax = v4890;

    // 0x141cd1776: mov r15, qword ptr [rbp - 0x40]
    r15 = v2805;

    // 0x141cd177d: add r9, rsi
    r9 = v4918;

    // 0x141cd1785: add r9, r11
    r9 = v4926;

    // 0x141cd1796: lea esi, [rax + r8]
    rsi = t165;

    // 0x141cd179f: and esi, ebx
    rsi = t166;

    // 0x141cd17a1: mov r9, rax
    r9 = v4948;

    // 0x141cd17a4: mov r11, rax
    r11 = v4948;

    // 0x141cd17b7: seta al
    rax = t167;

    // 0x141cd17ba: add r9d, eax
    r9 = t168;

    // 0x141cd17bd: add edi, r9d
    rdi = t169;

    // 0x141cd17c0: mov r8d, edi
    r8 = t169;

    // 0x141cd17c3: and r8d, ebx
    r8 = t170;

    // 0x141cd17c6: shl rdi, 0x18
    rdi = t171;

    // 0x141cd17ca: or rdi, rsi
    rdi = t172;

    // 0x141cd17cd: mov rsi, r11
    rsi = v4965;

    // 0x141cd17d4: add esi, edx
    rsi = t173;

    // 0x141cd17db: seta dl
    rdx = t174;

    // 0x141cd17e8: sete r8b
    r8 = t175;

    // 0x141cd17ec: and r8d, eax
    r8 = t176;

    // 0x141cd17ef: or r8d, edx
    r8 = t177;

    // 0x141cd17f2: add r8d, esi
    r8 = t178;

    // 0x141cd17ff: and rdi, rax
    rdi = t179;

    // 0x141cd1802: shl r8, 0x30
    r8 = t180;

    // 0x141cd1806: or rdi, r8
    rdi = t181;

    // 0x141cd180e: lea eax, [rcx + r10]
    rax = t182;

    // 0x141cd1812: mov ebx, eax
    rbx = t182;

    // 0x141cd1814: sub eax, edx
    rax = t182;

    // 0x141cd1816: sub eax, edx
    rax = t182;

    // 0x141cd1823: and ebx, esi
    rbx = t183;

    // 0x141cd1825: and eax, esi
    rax = t184;

    // 0x141cd182e: mov rsi, r14
    rsi = v5200;

    // 0x141cd1831: sub rsi, rdi
    rsi = t185;

    // 0x141cd1834: mov r11, qword ptr [rbp - 0x38]
    r11 = v2911;

    // 0x141cd1838: imul rsi, r11
    rsi = v5204;

    // 0x141cd183f: shr r10d, 0x12
    r10 = t186;

    // 0x141cd184f: adc r10w, cx
    r10 = t187;

    // 0x141cd1853: sub r10d, edx
    r10 = t188;

    // 0x141cd1856: shl r10d, 0x12
    r10 = t189;

    // 0x141cd185a: or r10d, eax
    r10 = t190;

    // 0x141cd186e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2935;

    // 0x141cd1872: mov rdx, rsi
    rdx = v5313;

    // 0x141cd188f: mov rdi, r15
    rdi = v4916;

    // 0x141cd1898: mov r10, rdx
    r10 = v5347;

    // 0x141cd189f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2881;

    // 0x141cd18ac: imul rax, rcx
    rax = v5327;

    // 0x141cd1913: imul rdx, rcx
    rdx = v5496;

    // 0x141cd194c: mov rax, rdi
    rax = v5337;

    // 0x141cd196f: mov r9, qword ptr [rbp - 0x58]
    r9 = v3555;

    // 0x141cd1973: imul rdi, r9
    rdi = t191;

    // 0x141cd197a: add rcx, rdi
    rcx = t192;

    // 0x141cd197d: sub r14, rdi
    r14 = t193;

    // 0x141cd1990: sub rsi, rdi
    rsi = t194;

    // 0x141cd1993: mov rdi, r14
    rdi = v5617;

    // 0x141cd1996: mov rdx, r11
    rdx = v5212;

    // 0x141cd1999: imul rdi, r11
    rdi = v5650;

    // 0x141cd199d: sub rsi, rdi
    rsi = t195;

    // 0x141cd19aa: add r8, rsi
    r8 = t196;

    // 0x141cd19ad: add rcx, rdi
    rcx = t197;

    // 0x141cd19b0: sub r14, rdi
    r14 = t198;

    // 0x141cd19b3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2837;

    // 0x141cd19bb: add rcx, r8
    rcx = v5676;

    // 0x141cd19be: sub r14, r8
    r14 = v5684;

    // 0x141cd19ce: mov r11, qword ptr [rbp - 0x88]
    r11 = v4402;

    // 0x141cd19e9: mov r10, qword ptr [rbp - 0x98]
    r10 = v4428;

    // 0x141cd1a01: add rdi, rsi
    rdi = v5754;

    // 0x141cd1a16: add rdi, rsi
    rdi = v5772;

    // 0x141cd1a3e: imul rcx, r9
    rcx = t199;

    // 0x141cd1a42: mov r8, r9
    r8 = v5595;

    // 0x141cd1a55: sub rdi, rcx
    rdi = t200;

    // 0x141cd1a62: add rsi, rdi
    rsi = t201;

    // 0x141cd1a7f: imul rsi, rdx
    rsi = v5863;

    // 0x141cd1a83: mov r14, rdx
    r14 = v5652;

    // 0x141cd1a96: lea r10, [rcx + rsi]
    r10 = t202;

    // 0x141cd1a9a: sub rax, r10
    rax = t203;

    // 0x141cd1a9d: add r9, rax
    r9 = t204;

    // 0x141cd1aa0: sub rdi, rcx
    rdi = t205;

    // 0x141cd1aa3: sub rdi, rsi
    rdi = t206;

    // 0x141cd1aa6: lea rax, [r10 + rbp]
    rax = t207;

    // 0x141cd1aaa: add rax, -0x178
    rax = t208;

    // 0x141cd1ab4: add rax, r9
    rax = v5949;

    // 0x141cd1ab7: sub rdi, r9
    rdi = v5939;

    // 0x141cd1ac4: add rsi, rdi
    rsi = t209;

    // 0x141cd1ac7: mov rcx, r11
    rcx = v5723;

    // 0x141cd1aca: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4441;

    // 0x141cd1ace: sub rcx, rdx
    rcx = t210;

    // 0x141cd1ade: add rdi, rcx
    rdi = t211;

    // 0x141cd1aeb: add r9, rdi
    r9 = t212;

    // 0x141cd1afb: add rdi, rcx
    rdi = t213;

    // 0x141cd1afe: imul r9, r14
    r9 = v6018;

    // 0x141cd1b02: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5347;

    // 0x141cd1b06: sub rcx, rdx
    rcx = t214;

    // 0x141cd1b09: lea r10, [r9 + rdx]
    r10 = t215;

    // 0x141cd1b0d: sub rcx, r9
    rcx = t216;

    // 0x141cd1b10: sub rdi, r9
    rdi = t217;

    // 0x141cd1b17: add r10, rcx
    r10 = v6057;

    // 0x141cd1b1a: sub rdi, rcx
    rdi = v6067;

    // 0x141cd1b27: add r9, rdi
    r9 = t218;

    // 0x141cd1b2e: add r9, r10
    r9 = v6079;

    // 0x141cd1b3b: mov r10, qword ptr [rbp - 0x70]
    r10 = v2997;

    // 0x141cd1b3f: xor r10, rdi
    r10 = t219;

    // 0x141cd1b42: imul r10, rdi
    r10 = t220;

    // 0x141cd1b46: mov rcx, r10
    rcx = v6128;

    // 0x141cd1b49: shr rcx, 0x3c
    rcx = t221;

    // 0x141cd1b4d: mov r11, r10
    r11 = v6128;

    // 0x141cd1b50: shr r11, 0x20
    r11 = t222;

    // 0x141cd1b54: shr r11, cl
    r11 = t223;

    // 0x141cd1b5f: xor r11, r10
    r11 = t224;

    // 0x141cd1b62: imul r11, rdi
    r11 = t225;

    // 0x141cd1b66: mov rdx, r11
    rdx = v6179;

    // 0x141cd1b73: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3768;

    // 0x141cd1b7a: mov rsi, r13
    rsi = v6187;

    // 0x141cd1b7d: xor rsi, rax
    rsi = t226;

    // 0x141cd1b80: imul rsi, rax
    rsi = t227;

    // 0x141cd1b84: mov rcx, rsi
    rcx = v6198;

    // 0x141cd1b87: shr rcx, 0x3c
    rcx = t228;

    // 0x141cd1b8b: mov rdi, rsi
    rdi = v6198;

    // 0x141cd1b8e: shr rdi, 0x20
    rdi = t229;

    // 0x141cd1b92: shr rdi, cl
    rdi = t230;

    // 0x141cd1b95: xor rdx, qword ptr [rbp - 0x68]
    rdx = t231;

    // 0x141cd1b9d: xor rdi, rsi
    rdi = t232;

    // 0x141cd1ba0: imul rdi, rax
    rdi = t233;

    // 0x141cd1bae: mov r9, r13
    r9 = v6187;

    // 0x141cd1bb1: xor r9, rsi
    r9 = t234;

    // 0x141cd1bb4: imul r9, rsi
    r9 = t235;

    // 0x141cd1bb8: mov rcx, r9
    rcx = v6267;

    // 0x141cd1bbb: shr rcx, 0x3c
    rcx = t236;

    // 0x141cd1bbf: mov rax, r9
    rax = v6267;

    // 0x141cd1bc2: shr rax, 0x20
    rax = t237;

    // 0x141cd1bc6: shr rax, cl
    rax = t238;

    // 0x141cd1bc9: xor rax, r9
    rax = t239;

    // 0x141cd1bcc: imul rax, rsi
    rax = t240;

    // 0x141cd1bd0: xor rdi, rax
    rdi = t241;

    // 0x141cd1bdd: xor rsi, rdi
    rsi = t242;

    // 0x141cd1bea: mov r10, r13
    r10 = v6187;

    // 0x141cd1bed: xor r10, r9
    r10 = t243;

    // 0x141cd1bf0: imul r10, r9
    r10 = t244;

    // 0x141cd1bf4: mov rcx, r10
    rcx = v6334;

    // 0x141cd1bf7: shr rcx, 0x3c
    rcx = t245;

    // 0x141cd1bfb: mov rdi, r10
    rdi = v6334;

    // 0x141cd1bfe: shr rdi, 0x20
    rdi = t246;

    // 0x141cd1c02: shr rdi, cl
    rdi = t247;

    // 0x141cd1c05: xor rdi, r10
    rdi = t248;

    // 0x141cd1c08: imul rdi, r9
    rdi = t249;

    // 0x141cd1c0c: xor rdi, rax
    rdi = t250;

    // 0x141cd1c19: mov r10, r13
    r10 = v6187;

    // 0x141cd1c1c: xor r10, r9
    r10 = t251;

    // 0x141cd1c1f: imul r10, r9
    r10 = t252;

    // 0x141cd1c23: mov rcx, r10
    rcx = v6392;

    // 0x141cd1c26: shr rcx, 0x3c
    rcx = t253;

    // 0x141cd1c2a: mov r11, r10
    r11 = v6392;

    // 0x141cd1c2d: shr r11, 0x20
    r11 = t254;

    // 0x141cd1c31: shr r11, cl
    r11 = t255;

    // 0x141cd1c3e: xor rcx, rdi
    rcx = t256;

    // 0x141cd1c41: or rcx, rsi
    rcx = t257;

    // 0x141cd1c44: xor r11, r10
    r11 = t258;

    // 0x141cd1c47: imul r11, r9
    r11 = t259;

    // 0x141cd1c4b: xor r11, rax
    r11 = t260;

    // 0x141cd1c58: xor r9, r11
    r9 = t261;

    // 0x141cd1c65: add rdi, rdx
    rdi = t262;

    // 0x141cd1c68: imul rdi, r8
    rdi = t263;

    // 0x141cd1c80: sub rsi, rdi
    rsi = t264;

    // 0x141cd1c83: imul rsi, rdx
    rsi = v6500;

    // 0x141cd1c87: or r9, rcx
    r9 = t265;

    // 0x141cd1c8f: sete cl
    rcx = t266;

    // 0x141cd1c92: and ecx, r14d
    rcx = t267;

    // 0x141cd1c95: mov r14, rcx
    r14 = v6524;

    // 0x141cd1ca2: mov r10, r13
    r10 = v6187;

    // 0x141cd1ca5: xor r10, r9
    r10 = t268;

    // 0x141cd1ca8: imul r10, r9
    r10 = t269;

    // 0x141cd1cac: mov rcx, r10
    rcx = v6544;

    // 0x141cd1caf: shr rcx, 0x3c
    rcx = t270;

    // 0x141cd1cb3: mov r11, r10
    r11 = v6544;

    // 0x141cd1cb6: shr r11, 0x20
    r11 = t271;

    // 0x141cd1cba: shr r11, cl
    r11 = t272;

    // 0x141cd1cbd: xor r11, r10
    r11 = t273;

    // 0x141cd1cc0: imul r11, r9
    r11 = t274;

    // 0x141cd1cc4: xor r11, rax
    r11 = t275;

    // 0x141cd1cc7: add rsi, rdi
    rsi = t276;

    // 0x141cd1cca: sub r11, rsi
    r11 = t277;

    // 0x141cd1cd7: add rax, r11
    rax = t278;

    // 0x141cd1cda: imul rax, r14
    rax = t279;

    // 0x141cd1ce2: add rax, rsi
    rax = t280;

    // 0x141cd1ce8: mov rdx, r12
    rdx = v4825;

    // 0x141cd1ceb: mov rdi, rbx
    rdi = v5692;

    // 0x141cd1cfb: sub rsi, rax
    rsi = t281;

    // 0x141cd1d05: mov r8, rcx
    r8 = v6663;

    // 0x141cd1d08: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3748;

    // 0x141cd1d0f: or rcx, qword ptr [rbp - 0x108]
    rcx = t282;

    // 0x141cd1d16: sete bl
    rbx = t283;

    // 0x141cd1d26: mov r9, qword ptr [rbp - 0x110]
    r9 = v3251;

    // 0x141cd1d2d: xor r9, rdi
    r9 = t284;

    // 0x141cd1d30: imul r9, rdi
    r9 = t285;

    // 0x141cd1d34: mov rcx, r9
    rcx = v6700;

    // 0x141cd1d37: shr rcx, 0x3c
    rcx = t286;

    // 0x141cd1d3b: mov r10, r9
    r10 = v6700;

    // 0x141cd1d3e: shr r10, 0x20
    r10 = t287;

    // 0x141cd1d42: shr r10, cl
    r10 = t288;

    // 0x141cd1d48: mov r11, qword ptr [rbp - 0x90]
    r11 = v3426;

    // 0x141cd1d52: xor r10, r9
    r10 = t289;

    // 0x141cd1d55: imul r10, rdi
    r10 = t290;

    // 0x141cd1d59: xor r10, qword ptr [rbp - 0x78]
    r10 = t291;

    // 0x141cd1d61: mov rdi, r10
    rdi = v6751;

    // 0x141cd1d64: sub rdi, rax
    rdi = t292;

    // 0x141cd1d67: sub rdi, rsi
    rdi = v6771;

    // 0x141cd1d74: mov r10, r13
    r10 = v6187;

    // 0x141cd1d77: xor r10, r9
    r10 = t293;

    // 0x141cd1d7a: imul r10, r9
    r10 = t294;

    // 0x141cd1d7e: mov rcx, r10
    rcx = v6798;

    // 0x141cd1d81: shr rcx, 0x3c
    rcx = t295;

    // 0x141cd1d85: mov r12, r10
    r12 = v6798;

    // 0x141cd1d88: shr r12, 0x20
    r12 = t296;

    // 0x141cd1d8c: shr r12, cl
    r12 = t297;

    // 0x141cd1d99: add rcx, rdi
    rcx = t298;

    // 0x141cd1d9c: xor r12, r10
    r12 = t299;

    // 0x141cd1d9f: imul r12, r9
    r12 = t300;

    // 0x141cd1da3: xor r12, qword ptr [rbp - 0xf8]
    r12 = t301;

    // 0x141cd1db2: add rdi, rax
    rdi = v6632;

    // 0x141cd1db5: mov r9, r12
    r9 = v6848;

    // 0x141cd1db8: sub r9, rax
    r9 = t302;

    // 0x141cd1dbb: sub r9, rsi
    r9 = v6871;

    // 0x141cd1dbe: sub r9, rcx
    r9 = v6879;

    // 0x141cd1dcb: sub rax, rdi
    rax = t303;

    // 0x141cd1dce: add rdi, qword ptr [rbp - 0xb8]
    rdi = t304;

    // 0x141cd1dd5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4158;

    // 0x141cd1de0: add rdi, rax
    rdi = v6905;

    // 0x141cd1de3: sub r9, rax
    r9 = v6887;

    // 0x141cd1df0: add rax, r9
    rax = t305;

    // 0x141cd1dfb: add rax, rdi
    rax = v6919;

    // 0x141cd1e0f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x141cd1e13: sub rax, rsi
    rax = t306;

    // 0x141cd1e20: add rcx, rax
    rcx = t307;

    // 0x141cd1e23: imul rcx, qword ptr [rbp - 0x58]
    rcx = t308;

    // 0x141cd1e28: add rcx, rsi
    rcx = t309;

    // 0x141cd1e2b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4948;

    // 0x141cd1e32: sub rsi, rcx
    rsi = t310;

    // 0x141cd1e3f: add rax, rsi
    rax = t311;

    // 0x141cd1e42: or r14, qword ptr [rbp - 0x18]
    r14 = t312;

    // 0x141cd1e46: mov rsi, rax
    rsi = v7021;

    // 0x141cd1e49: imul rsi, r14
    rsi = t313;

    // 0x141cd1e4d: mov rbx, r14
    rbx = v7029;

    // 0x141cd1e54: sub r15, rcx
    r15 = t314;

    // 0x141cd1e57: sub r15, rsi
    r15 = t315;

    // 0x141cd1e64: add rdi, r15
    rdi = t316;

    // 0x141cd1e67: sub rax, rsi
    rax = t317;

    // 0x141cd1e6a: add rsi, rcx
    rsi = t318;

    // 0x141cd1e6d: mov rdx, r11
    rdx = v6733;

    // 0x141cd1e70: mov r14, r11
    r14 = v6733;

    // 0x141cd1e73: or r14, r8
    r14 = v6669;

    // 0x141cd1e7a: sub rax, rdi
    rax = v7081;

    // 0x141cd1e7d: add rsi, rdi
    rsi = v7089;

    // 0x141cd1e8a: add rcx, rsi
    rcx = t319;

    // 0x141cd1e8d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4171;

    // 0x141cd1e98: add rcx, rax
    rcx = v7130;

    // 0x141cd1eae: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4415;

    // 0x141cd1eb5: sub rax, rsi
    rax = t320;

    // 0x141cd1ec2: add rcx, rax
    rcx = t321;

    // 0x141cd1ec9: mov rdi, r8
    rdi = v6669;

    // 0x141cd1ed0: mov rax, qword ptr [rbp - 0x10]
    rax = v5347;

    // 0x141cd1ed4: sub rax, rsi
    rax = t322;

    // 0x141cd1ed7: sub rax, rcx
    rax = v7208;

    // 0x141cd1ede: mov r8, r11
    r8 = v6733;

    // 0x141cd1ee8: add rax, rcx
    rax = v7189;

    // 0x141cd1eeb: add rsi, rax
    rsi = v7169;

    // 0x141cd1ef5: add rax, rsi
    rax = v7249;

    // 0x141cd1efc: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3525;

    // 0x141cd1f03: or rsi, qword ptr [rbp - 0x160]
    rsi = t323;

    // 0x141cd1f0a: or rsi, rbx
    rsi = t324;

    // 0x141cd1f0d: or rsi, qword ptr [rbp - 0x168]
    rsi = t325;

    // 0x141cd1f1e: mov r11, qword ptr [rbp - 0x98]
    r11 = v4428;

    // 0x141cd1f25: add rax, r11
    rax = v7311;

    // 0x141cd1f28: imul rsi, rax
    rsi = t326;

    // 0x141cd1f3e: sub rcx, rsi
    rcx = t327;

    // 0x141cd1f4b: add rdx, rcx
    rdx = t328;

    // 0x141cd1f52: lea rcx, [rsi + rdx]
    rcx = v7323;

    // 0x141cd1f56: mov rdi, rsi
    rdi = v7323;

    // 0x141cd1f59: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5725;

    // 0x141cd1f60: sub rbx, rcx
    rbx = t329;

    // 0x141cd1f6d: add rsi, rbx
    rsi = t330;

    // 0x141cd1f70: sub rax, rdi
    rax = t331;

    // 0x141cd1f73: sub rax, rdx
    rax = v7379;

    // 0x141cd1f7a: sub rax, rsi
    rax = v7387;

    // 0x141cd1f7d: add rsi, rcx
    rsi = v7355;

    // 0x141cd1f8a: add rcx, rsi
    rcx = t332;

    // 0x141cd1f8d: mov rsi, r9
    rsi = v7138;

    // 0x141cd1f94: add rcx, rax
    rcx = v7417;

    // 0x141cd1f9b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3226;

    // 0x141cd1fb4: add rax, rdx
    rax = v7450;

    // 0x141cd1fb7: mov rcx, rax
    rcx = v7462;

    // 0x141cd1fbd: sub rax, rdx
    rax = t333;

    // 0x141cd1fce: add r9, rax
    r9 = v7474;

    // 0x141cd1fd5: add r9, rcx
    r9 = v7470;

    // 0x141cd1fd8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4467;

    // 0x141cd1ff0: mov r15, qword ptr [rbp - 0x120]
    r15 = v4454;

    // 0x141cd200a: mov al, byte ptr [rbp - 1]
    rax = t334;

    // 0x141cd200d: and al, byte ptr [rbp - 2]
    rax = t335;

    // 0x141cd2010: and al, byte ptr [rbp - 3]
    rax = t336;

    // 0x141cd2013: movzx eax, al
    rax = t337;

    // 0x141cd2019: or rax, r10
    rax = v6913;

    // 0x141cd201c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4191;

    // 0x141cd2020: or rdx, rax
    rdx = v7582;

    // 0x141cd2023: imul r15, rdx
    r15 = t338;

    // 0x141cd2027: imul rdx, rcx
    rdx = t339;

    // 0x141cd202b: add rdx, qword ptr [rbp - 0xe8]
    rdx = t340;

    // 0x141cd2036: adc r15, qword ptr [rbp - 0x30]
    r15 = t341;

    // 0x141cd2044: imul r14, qword ptr [rbp - 0x130]
    r14 = t342;

    // 0x141cd204c: add r14, qword ptr [rbp - 0x128]
    r14 = t343;

    // 0x141cd2058: mov eax, r13d
    rax = t344;

    // 0x141cd205b: and eax, esi
    rax = t345;

    // 0x141cd205d: add eax, eax
    rax = t346;

    // 0x141cd205f: lea edi, [rsi + r13]
    rdi = t347;

    // 0x141cd2068: and edi, ebx
    rdi = t348;

    // 0x141cd206a: neg eax
    rax = t349;

    // 0x141cd206c: lea r11d, [rax + r13]
    r11 = t350;

    // 0x141cd2070: add r11d, 0x2274fdc2
    r11 = t351;

    // 0x141cd2077: and r11d, ebx
    r11 = t352;

    // 0x141cd207a: mov rdx, r13
    rdx = v6187;

    // 0x141cd207d: mov r10, r13
    r10 = v6187;

    // 0x141cd2080: shr rdx, 0x1f
    rdx = t353;

    // 0x141cd2084: mov rcx, r13
    rcx = v6187;

    // 0x141cd2087: shr rcx, 0x1e
    rcx = t354;

    // 0x141cd208b: and ecx, 0xa854f14
    rcx = t355;

    // 0x141cd2095: setb al
    rax = t356;

    // 0x141cd209d: seta sil
    rsi = t357;

    // 0x141cd20a1: add edx, eax
    rdx = t358;

    // 0x141cd20a9: lea r8d, [rdx + r13]
    r8 = t359;

    // 0x141cd20ad: mov edi, r8d
    rdi = t359;

    // 0x141cd20b0: and edi, ebx
    rdi = t360;

    // 0x141cd20b2: sub r8d, ecx
    r8 = t361;

    // 0x141cd20b5: sub r8d, esi
    r8 = t362;

    // 0x141cd20b8: and ebx, r8d
    rbx = t363;

    // 0x141cd20bb: shl r8, 0x1f
    r8 = t364;

    // 0x141cd20bf: or r11, r8
    r11 = t365;

    // 0x141cd20c2: mov r8, r10
    r8 = v7706;

    // 0x141cd20c5: shr r8, 0x3e
    r8 = t366;

    // 0x141cd20c9: shr r10, 0x3d
    r10 = t367;

    // 0x141cd20d0: setb r13b
    r13 = t368;

    // 0x141cd20da: sete dl
    rdx = t369;

    // 0x141cd20dd: and al, dl
    rax = t370;

    // 0x141cd20df: or al, r13b
    rax = t371;

    // 0x141cd20e2: or ecx, esi
    rcx = t372;

    // 0x141cd20e4: sete cl
    rcx = t373;

    // 0x141cd20e7: and sil, cl
    rsi = t374;

    // 0x141cd20ec: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x141cd20f3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6949;

    // 0x141cd20fb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7144;

    // 0x141cd2103: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7269;

    // 0x141cd210e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7431;

    // 0x141cd2119: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4324;

    // 0x141cd2127: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4339;

    // 0x141cd2143: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7599;

    // 0x141cd214e: seta cl
    rcx = t375;

    // 0x141cd2151: or cl, sil
    rcx = t376;

    // 0x141cd2154: add cl, r10b
    rcx = t377;

    // 0x141cd2157: add al, r8b
    rax = t378;

    // 0x141cd215a: not cl
    rcx = t379;

    // 0x141cd215c: add cl, al
    rcx = t380;

    // 0x141cd2168: and rax, r11
    rax = t381;

    // 0x141cd216b: movzx ecx, cl
    rcx = t382;

    // 0x141cd216e: shl rcx, 0x3e
    rcx = t383;

    // 0x141cd2172: or rax, rcx
    rax = t384;

    // 0x141cd2175: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4533;

    // 0x141cd217c: add rax, rdx
    rax = t385;

    // 0x141cd217f: imul rax, qword ptr [rbp - 0x78]
    rax = t386;

    // 0x141cd2192: add rcx, rdx
    rcx = t387;

    // 0x141cd2195: sub rdx, rax
    rdx = t388;

    // 0x141cd21a2: add rsi, rdx
    rsi = t389;

    // 0x141cd21a5: mov r8, qword ptr [rbp - 0x60]
    r8 = v6669;

    // 0x141cd21ad: sub rcx, rax
    rcx = t390;

    // 0x141cd21b0: sub rcx, rsi
    rcx = v8136;

    // 0x141cd21bd: add rdx, rcx
    rdx = t391;

    // 0x141cd21c0: add r14, rax
    r14 = t392;

    // 0x141cd21c3: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4552;

    // 0x141cd21ca: sub rcx, rax
    rcx = t393;

    // 0x141cd21cd: add r14, rsi
    r14 = v8162;

    // 0x141cd21d0: sub rcx, rsi
    rcx = v8172;

    // 0x141cd21d3: mov r9, qword ptr [rbp - 0x90]
    r9 = v7097;

    // 0x141cd21de: add r14, rdx
    r14 = v8180;

    // 0x141cd21e1: sub rcx, rdx
    rcx = v8188;

    // 0x141cd21ec: add rcx, r14
    rcx = v8202;

    // 0x141cd2200: add rcx, qword ptr [rbp - 0x70]
    rcx = t394;

    // 0x141cd2204: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3555;

    // 0x141cd2208: imul rcx, rsi
    rcx = t395;

    // 0x141cd2216: sub rax, rcx
    rax = t396;

    // 0x141cd221d: add rax, rcx
    rax = v8253;

    // 0x141cd2220: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6751;

    // 0x141cd2224: sub rdx, rax
    rdx = t397;

    // 0x141cd2231: add rcx, rdx
    rcx = t398;

    // 0x141cd2238: sub r12, rax
    r12 = t399;

    // 0x141cd223b: sub r12, rcx
    r12 = v8303;

    // 0x141cd2248: add rdx, r12
    rdx = t400;

    // 0x141cd224b: add rax, qword ptr [rbp - 0xb8]
    rax = t401;

    // 0x141cd2252: add rax, rcx
    rax = v8329;

    // 0x141cd225f: add rcx, rax
    rcx = t402;

    // 0x141cd2262: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4140;

    // 0x141cd226d: add rcx, rdx
    rcx = v8347;

    // 0x141cd2281: imul rax, rsi
    rax = t403;

    // 0x141cd228f: imul rdx, rsi
    rdx = t404;

    // 0x141cd229d: add rcx, rdx
    rcx = t405;

    // 0x141cd22a0: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8394;

    // 0x141cd22a5: sub rdx, rcx
    rdx = t406;

    // 0x141cd22b2: add rsi, rdx
    rsi = t407;

    // 0x141cd22b5: imul rsi, qword ptr [rbp - 0x68]
    rsi = t408;

    // 0x141cd22ba: sub rdx, rsi
    rdx = t409;

    // 0x141cd22c7: add rdi, rdx
    rdi = t410;

    // 0x141cd22ce: sub rdx, rdi
    rdx = v8428;

    // 0x141cd22db: add r8, rdx
    r8 = t411;

    // 0x141cd22e2: sub rdx, r8
    rdx = v8450;

    // 0x141cd22ef: add r9, rdx
    r9 = t412;

    // 0x141cd22fa: sub rdx, r9
    rdx = v8472;

    // 0x141cd2307: add r10, rdx
    r10 = t413;

    // 0x141cd230e: add rax, qword ptr [rbp - 0x88]
    rax = t414;

    // 0x141cd2315: add rax, rcx
    rax = t415;

    // 0x141cd2318: add rax, rsi
    rax = t416;

    // 0x141cd231b: add rax, rdi
    rax = v8532;

    // 0x141cd231e: add rax, r8
    rax = v8540;

    // 0x141cd2321: add rax, r9
    rax = v8548;

    // 0x141cd2324: add rax, r10
    rax = v8556;

    // 0x141cd2331: add rcx, rax
    rcx = t417;

    // 0x141cd2334: add rcx, qword ptr [rbp - 0x20]
    rcx = t418;

    // 0x141cd2338: mov r12, r13
    r12 = v7904;

    // 0x141cd2342: pop rbp
    rbp = v2057;

    // 0x1403cdd9b: mov rsp, r12
    rsp = v8590;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7919;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v7932;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7945;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7958;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7971;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7500;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t419;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8222;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146aa3: mov rsi, rdx
    rsi = v8675;

    // 0x140146aa6: mov rdi, rcx
    rdi = v8618;

    // 0x140146ab3: imul rdx, rax
    rdx = t420;

    // 0x140146ab7: mov r15, rdx
    r15 = v8771;

    // 0x140146aba: shr r15, 0x20
    r15 = t421;

    // 0x140146abe: mov rcx, rdx
    rcx = v8771;

    // 0x140146ac1: shr rcx, 0x3c
    rcx = t422;

    // 0x140146ac5: mov r14, r15
    r14 = v8777;

    // 0x140146ac8: shr r14, cl
    r14 = t423;

    // 0x140146ad5: xor r14, rdx
    r14 = t424;

    // 0x140146ad8: imul r14, rax
    r14 = t425;

    // 0x140146adc: xor r14, rsi
    r14 = t426;

    // 0x140146adf: shr r15, cl
    r15 = t427;

    // 0x140146ae2: xor r15, rdx
    r15 = t428;

    // 0x140146ae5: imul r15, rax
    r15 = t429;

    // 0x140146ae9: xor r15, rsi
    r15 = t430;

    // 0x140146af6: imul rax, r14
    rax = t431;

    // 0x140146b01: neg rax
    rax = t432;

    // 0x140146b12: imul rax, r14
    rax = t433;

    // 0x140146b1d: neg rax
    rax = t434;

    // 0x140146b20: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140146b2e: imul rax, r15
    rax = t435;

    // 0x140146b3c: xor r8, rsi
    r8 = t436;

    // 0x140146b3f: xor r8, rax
    r8 = t437;

    // 0x140146b4c: and r9, rcx
    r9 = 0x0;

    // 0x140146b4f: shr rcx, 0x30
    rcx = 0x0;

    // 0x140146b5d: imul rax, r14
    rax = t438;

    // 0x140146b68: sub r10, rax
    r10 = t439;

    // 0x140146b6b: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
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
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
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
    *(uint8_t*)0x7fff001fee97 = t454;
    *(uint8_t*)0x7fff001fee96 = t455;
    *(uint8_t*)0x7fff001fee95 = t456;
    *(uint8_t*)0x7fff001fee94 = t457;
    *(uint8_t*)0x7fff001fee93 = t458;
    *(uint8_t*)0x7fff001fee92 = t459;
    *(uint8_t*)0x7fff001fee91 = t460;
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
    *(uint8_t*)0x7fff001feecf = t461;
    *(uint8_t*)0x7fff001feece = t462;
    *(uint8_t*)0x7fff001feecd = t463;
    *(uint8_t*)0x7fff001feecc = t464;
    *(uint8_t*)0x7fff001feecb = t465;
    *(uint8_t*)0x7fff001feeca = t466;
    *(uint8_t*)0x7fff001feec9 = t467;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t468;
    *(uint8_t*)0x7fff001fee26 = t469;
    *(uint8_t*)0x7fff001fee25 = t470;
    *(uint8_t*)0x7fff001fee24 = t471;
    *(uint8_t*)0x7fff001fee23 = t472;
    *(uint8_t*)0x7fff001fee22 = t473;
    *(uint8_t*)0x7fff001fee21 = t474;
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
    *(uint8_t*)0x7fff001fef2f = t475;
    *(uint8_t*)0x7fff001fef2e = t476;
    *(uint8_t*)0x7fff001fef2d = t477;
    *(uint8_t*)0x7fff001fef2c = t478;
    *(uint8_t*)0x7fff001fef2b = t479;
    *(uint8_t*)0x7fff001fef2a = t480;
    *(uint8_t*)0x7fff001fef29 = t481;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t489;
    *(uint8_t*)0x7fff001fef46 = t490;
    *(uint8_t*)0x7fff001fef45 = t491;
    *(uint8_t*)0x7fff001fef44 = t492;
    *(uint8_t*)0x7fff001fef43 = t493;
    *(uint8_t*)0x7fff001fef42 = t494;
    *(uint8_t*)0x7fff001fef41 = t495;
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
    *(uint8_t*)0x7fff001fef67 = t496;
    *(uint8_t*)0x7fff001fef66 = t497;
    *(uint8_t*)0x7fff001fef65 = t498;
    *(uint8_t*)0x7fff001fef64 = t499;
    *(uint8_t*)0x7fff001fef63 = t500;
    *(uint8_t*)0x7fff001fef62 = t501;
    *(uint8_t*)0x7fff001fef61 = t502;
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
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t510;
    *(uint8_t*)0x7fff001fef9e = t511;
    *(uint8_t*)0x7fff001fef9d = t512;
    *(uint8_t*)0x7fff001fef9c = t513;
    *(uint8_t*)0x7fff001fef9b = t514;
    *(uint8_t*)0x7fff001fef9a = t515;
    *(uint8_t*)0x7fff001fef99 = t516;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d51a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401865ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401865cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd1077: push rbp
    *(uint8_t*)0x7fff001fee37 = t496;
    *(uint8_t*)0x7fff001fee36 = t497;
    *(uint8_t*)0x7fff001fee35 = t498;
    *(uint8_t*)0x7fff001fee34 = t499;
    *(uint8_t*)0x7fff001fee33 = t500;
    *(uint8_t*)0x7fff001fee32 = t501;
    *(uint8_t*)0x7fff001fee31 = t502;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd1087: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t524;
    *(uint8_t*)0x7fff001fedee = t525;
    *(uint8_t*)0x7fff001feded = t526;
    *(uint8_t*)0x7fff001fedec = t527;
    *(uint8_t*)0x7fff001fedeb = t528;
    *(uint8_t*)0x7fff001fedea = t529;
    *(uint8_t*)0x7fff001fede9 = t530;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141cd109b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x3f;
    *(uint8_t*)0x7fff001fedb6 = 0x13;
    *(uint8_t*)0x7fff001fedb5 = 0xb1;
    *(uint8_t*)0x7fff001fedb4 = 0x2b;
    *(uint8_t*)0x7fff001fedb3 = 0xf5;
    *(uint8_t*)0x7fff001fedb2 = 0x42;
    *(uint8_t*)0x7fff001fedb1 = 0x12;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x141cd10ab: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd2928bf48089db86;

    // 0x141cd10b1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2837;

    // 0x141cd10bf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd2928bf48089db85;

    // 0x141cd10d2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa53bf6c2eab5e45e;

    // 0x141cd10d8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2881;

    // 0x141cd10e8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1669d9fd360686b8;

    // 0x141cd10ee: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2911;

    // 0x141cd1109: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2935;

    // 0x141cd110d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141cd1161: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3043;

    // 0x141cd119e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v2997;

    // 0x141cd11f5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t538;
    *(uint8_t*)0x7fff001fecc6 = t539;
    *(uint8_t*)0x7fff001fecc5 = t540;
    *(uint8_t*)0x7fff001fecc4 = t541;
    *(uint8_t*)0x7fff001fecc3 = t542;
    *(uint8_t*)0x7fff001fecc2 = t543;
    *(uint8_t*)0x7fff001fecc1 = t544;
    *(uint64_t*)0x7fff001fecc0 = v3226;

    // 0x141cd1286: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t545;
    *(uint8_t*)0x7fff001fedce = t546;
    *(uint8_t*)0x7fff001fedcd = t547;
    *(uint8_t*)0x7fff001fedcc = t548;
    *(uint8_t*)0x7fff001fedcb = t549;
    *(uint8_t*)0x7fff001fedca = t550;
    *(uint8_t*)0x7fff001fedc9 = t551;
    *(uint64_t*)0x7fff001fedc8 = v3069;

    // 0x141cd12a2: cmp r11, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x141cd12a9: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3426;

    // 0x141cd12c3: cmp r8, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x141cd12ca: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3465;

    // 0x141cd12e9: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3496;

    // 0x141cd1304: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3525;

    // 0x141cd1313: and esi, eax
    *(bytes<0>*)<sym> = t554;

    // 0x141cd1315: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t555;
    *(uint8_t*)0x7fff001fedde = t556;
    *(uint8_t*)0x7fff001feddd = t557;
    *(uint8_t*)0x7fff001feddc = t558;
    *(uint8_t*)0x7fff001feddb = t559;
    *(uint8_t*)0x7fff001fedda = t560;
    *(uint8_t*)0x7fff001fedd9 = t561;
    *(uint64_t*)0x7fff001fedd8 = v3555;

    // 0x141cd1326: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t562;
    *(uint8_t*)0x7fff001fed26 = t563;
    *(uint8_t*)0x7fff001fed25 = t564;
    *(uint8_t*)0x7fff001fed24 = t565;
    *(uint8_t*)0x7fff001fed23 = t566;
    *(uint8_t*)0x7fff001fed22 = t567;
    *(uint8_t*)0x7fff001fed21 = t568;
    *(uint64_t*)0x7fff001fed20 = v3251;

    // 0x141cd1357: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t569;
    *(uint8_t*)0x7fff001fedbe = t570;
    *(uint8_t*)0x7fff001fedbd = t571;
    *(uint8_t*)0x7fff001fedbc = t572;
    *(uint8_t*)0x7fff001fedbb = t573;
    *(uint8_t*)0x7fff001fedba = t574;
    *(uint8_t*)0x7fff001fedb9 = t575;
    *(uint64_t*)0x7fff001fedb8 = v3311;

    // 0x141cd136b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t576;
    *(uint8_t*)0x7fff001fed2e = t577;
    *(uint8_t*)0x7fff001fed2d = t578;
    *(uint8_t*)0x7fff001fed2c = t579;
    *(uint8_t*)0x7fff001fed2b = t580;
    *(uint8_t*)0x7fff001fed2a = t581;
    *(uint8_t*)0x7fff001fed29 = t582;
    *(uint64_t*)0x7fff001fed28 = v3668;

    // 0x141cd13af: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t583;
    *(uint8_t*)0x7fff001fed36 = t584;
    *(uint8_t*)0x7fff001fed35 = t585;
    *(uint8_t*)0x7fff001fed34 = t586;
    *(uint8_t*)0x7fff001fed33 = t587;
    *(uint8_t*)0x7fff001fed32 = t588;
    *(uint8_t*)0x7fff001fed31 = t589;
    *(uint64_t*)0x7fff001fed30 = v3748;

    // 0x141cd1409: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141cd1438: cmp r12, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x141cd143f: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t591;
    *(uint8_t*)0x7fff001fee2d = t591;

    // 0x141cd1450: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t592;
    *(uint8_t*)0x7fff001fed5e = t593;
    *(uint8_t*)0x7fff001fed5d = t594;
    *(uint8_t*)0x7fff001fed5c = t595;
    *(uint8_t*)0x7fff001fed5b = t596;
    *(uint8_t*)0x7fff001fed5a = t597;
    *(uint8_t*)0x7fff001fed59 = t598;
    *(uint64_t*)0x7fff001fed58 = v3768;

    // 0x141cd1479: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t599;
    *(uint8_t*)0x7fff001fed3e = t600;
    *(uint8_t*)0x7fff001fed3d = t601;
    *(uint8_t*)0x7fff001fed3c = t602;
    *(uint8_t*)0x7fff001fed3b = t603;
    *(uint8_t*)0x7fff001fed3a = t604;
    *(uint8_t*)0x7fff001fed39 = t605;
    *(uint64_t*)0x7fff001fed38 = v3817;

    // 0x141cd148a: cmp r12, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x141cd1491: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t607;
    *(uint8_t*)0x7fff001fee2e = t607;

    // 0x141cd14cb: cmp r12, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x141cd14d2: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t609;
    *(uint8_t*)0x7fff001fee2f = t609;

    // 0x141cd14ee: movzx ecx, sil
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x141cd14f5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4140;

    // 0x141cd1500: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4158;

    // 0x141cd150a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4171;

    // 0x141cd1511: movzx eax, al
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x141cd1514: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t614;
    *(uint8_t*)0x7fff001fee0e = t615;
    *(uint8_t*)0x7fff001fee0d = t616;
    *(uint8_t*)0x7fff001fee0c = t617;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v4191;

    // 0x141cd1554: mov eax, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x141cd1557: shl eax, cl
    *(bytes<0>*)<sym> = t622;

    // 0x141cd1569: xor eax, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x141cd157a: shr edx, cl
    *(bytes<0>*)<sym> = t624;

    // 0x141cd157c: xor edx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x141cd158d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t626;
    *(uint8_t*)0x7fff001fecee = t627;
    *(uint8_t*)0x7fff001feced = t628;
    *(uint8_t*)0x7fff001fecec = t629;
    *(uint8_t*)0x7fff001feceb = t630;
    *(uint8_t*)0x7fff001fecea = t631;
    *(uint8_t*)0x7fff001fece9 = t632;
    *(uint64_t*)0x7fff001fece8 = v4324;

    // 0x141cd159c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4339;

    // 0x141cd15ad: shl edi, cl
    *(bytes<0>*)<sym> = t633;

    // 0x141cd15af: xor edi, edx
    *(bytes<0>*)<sym> = t634;

    // 0x141cd15b4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0x51;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0xad;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0x6d;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4389;

    // 0x141cd15c2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v4402;

    // 0x141cd15d0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t635;
    *(uint8_t*)0x7fff001fed46 = t636;
    *(uint8_t*)0x7fff001fed45 = t637;
    *(uint8_t*)0x7fff001fed44 = t638;
    *(uint8_t*)0x7fff001fed43 = t639;
    *(uint8_t*)0x7fff001fed42 = t640;
    *(uint8_t*)0x7fff001fed41 = t641;
    *(uint64_t*)0x7fff001fed40 = v4415;

    // 0x141cd15de: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4428;

    // 0x141cd15ec: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t642;
    *(uint8_t*)0x7fff001fedd6 = t643;
    *(uint8_t*)0x7fff001fedd5 = t644;
    *(uint8_t*)0x7fff001fedd4 = t645;
    *(uint8_t*)0x7fff001fedd3 = t646;
    *(uint8_t*)0x7fff001fedd2 = t647;
    *(uint8_t*)0x7fff001fedd1 = t648;
    *(uint64_t*)0x7fff001fedd0 = v4441;

    // 0x141cd15f7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4454;

    // 0x141cd1605: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4467;

    // 0x141cd1625: not edi
    *(bytes<0>*)<sym> = t649;

    // 0x141cd1627: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t650;
    *(uint8_t*)0x7fff001fed06 = t651;
    *(uint8_t*)0x7fff001fed05 = t652;
    *(uint8_t*)0x7fff001fed04 = t653;
    *(uint8_t*)0x7fff001fed03 = t654;
    *(uint8_t*)0x7fff001fed02 = t655;
    *(uint8_t*)0x7fff001fed01 = t656;
    *(uint64_t*)0x7fff001fed00 = v4489;

    // 0x141cd1647: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t657;
    *(uint8_t*)0x7fff001fed0e = t658;
    *(uint8_t*)0x7fff001fed0d = t659;
    *(uint8_t*)0x7fff001fed0c = t660;
    *(uint8_t*)0x7fff001fed0b = t661;
    *(uint8_t*)0x7fff001fed0a = t662;
    *(uint8_t*)0x7fff001fed09 = t663;
    *(uint64_t*)0x7fff001fed08 = v4518;

    // 0x141cd1651: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t664;
    *(uint8_t*)0x7fff001fecfe = t665;
    *(uint8_t*)0x7fff001fecfd = t666;
    *(uint8_t*)0x7fff001fecfc = t667;
    *(uint8_t*)0x7fff001fecfb = t668;
    *(uint8_t*)0x7fff001fecfa = t669;
    *(uint8_t*)0x7fff001fecf9 = t670;
    *(uint64_t*)0x7fff001fecf8 = v4533;

    // 0x141cd165b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t671;
    *(uint8_t*)0x7fff001fece6 = t672;
    *(uint8_t*)0x7fff001fece5 = t673;
    *(uint8_t*)0x7fff001fece4 = t674;
    *(uint8_t*)0x7fff001fece3 = t675;
    *(uint8_t*)0x7fff001fece2 = t676;
    *(uint8_t*)0x7fff001fece1 = t677;
    *(uint64_t*)0x7fff001fece0 = v4552;

    // 0x141cd1671: mov r13d, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x141cd1674: and r13d, 0xfffffc
    *(bytes<0>*)<sym> = t679;

    // 0x141cd167b: lea edx, [rsi + r8]
    *(bytes<0>*)<sym> = t678;

    // 0x141cd1684: and edx, eax
    *(bytes<0>*)<sym> = t680;

    // 0x141cd1694: mov r14d, edi
    *(bytes<0>*)<sym> = t681;

    // 0x141cd1697: and r14d, eax
    *(bytes<0>*)<sym> = t682;

    // 0x141cd169d: cmp r13d, edx
    *(bytes<0>*)<sym> = t683;

    // 0x141cd16a4: add r11d, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x141cd16a7: lea r9d, [r11 + rdi]
    *(bytes<0>*)<sym> = t685;

    // 0x141cd16b5: and ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x141cd16c2: add esi, edx
    *(bytes<0>*)<sym> = t687;

    // 0x141cd16c6: cmp r14d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x141cd16ce: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t689;

    // 0x141cd16d8: and ecx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x141cd16db: or ecx, eax
    *(bytes<0>*)<sym> = t691;

    // 0x141cd16dd: add ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x141cd1796: lea esi, [rax + r8]
    *(bytes<0>*)<sym> = t678;

    // 0x141cd179f: and esi, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x141cd17a7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4948;

    // 0x141cd17b4: cmp r13d, esi
    *(bytes<0>*)<sym> = t694;

    // 0x141cd17ba: add r9d, eax
    *(bytes<0>*)<sym> = t695;

    // 0x141cd17bd: add edi, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x141cd17c3: and r8d, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x141cd17d4: add esi, edx
    *(bytes<0>*)<sym> = t687;

    // 0x141cd17d8: cmp r14d, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x141cd17e1: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t699;

    // 0x141cd17ec: and r8d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x141cd17ef: or r8d, edx
    *(bytes<0>*)<sym> = t701;

    // 0x141cd17f2: add r8d, esi
    *(bytes<0>*)<sym> = t702;

    // 0x141cd180e: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t621;

    // 0x141cd1823: and ebx, esi
    *(bytes<0>*)<sym> = t703;

    // 0x141cd1825: and eax, esi
    *(bytes<0>*)<sym> = t703;

    // 0x141cd183f: shr r10d, 0x12
    *(bytes<0>*)<sym> = t704;

    // 0x141cd1846: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd184c: cmp ebx, r8d
    *(bytes<0>*)<sym> = v5184;

    // 0x141cd1853: sub r10d, edx
    *(bytes<0>*)<sym> = t705;

    // 0x141cd1856: shl r10d, 0x12
    *(bytes<0>*)<sym> = t706;

    // 0x141cd185a: or r10d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x141cd185d: mov dword ptr [rsi + rdi], r10d
    *(uint8_t*)0x7fff001feca3 = t708;
    *(uint8_t*)0x7fff001feca2 = t709;
    *(uint8_t*)0x7fff001feca1 = t710;
    *(uint32_t*)0x7fff001feca0 = v5289;

    // 0x141cd189b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5347;

    // 0x141cd18bd: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xe7;
    *(uint8_t*)0x7fff001fed56 = 0xc4;
    *(uint8_t*)0x7fff001fed55 = 0x6f;
    *(uint8_t*)0x7fff001fed54 = 0xb4;
    *(uint8_t*)0x7fff001fed53 = 0x45;
    *(uint8_t*)0x7fff001fed52 = 0x86;
    *(uint8_t*)0x7fff001fed51 = 0xdb;
    *(uint64_t*)0x7fff001fed50 = v5387;

    // 0x141cd18d3: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0xe7;
    *(uint8_t*)0x7fff001fed4d = 0x70;
    *(uint8_t*)0x7fff001fed4c = 0x21;
    *(uint8_t*)0x7fff001fed4b = 0x9;
    *(uint8_t*)0x7fff001fed4a = 0x4a;
    *(uint8_t*)0x7fff001fed49 = 0xbf;
    *(uint64_t*)0x7fff001fed48 = v5414;

    // 0x141cd18de: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5433;

    // 0x141cd18f0: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x8be77021094abf44;

    // 0x141cd1941: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001feca0 = v5535;

    // 0x141cd19d8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xcf;
    *(uint8_t*)0x7fff001fed6e = 0x4e;
    *(uint8_t*)0x7fff001fed6d = 0x21;
    *(uint8_t*)0x7fff001fed6c = 0xc1;
    *(uint8_t*)0x7fff001fed6b = 0xdd;
    *(uint8_t*)0x7fff001fed6a = 0xb7;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v5725;

    // 0x141cd1a1d: mov qword ptr [r14 + rcx], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5780;

    // 0x141cd1b5b: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001ff00f = t711;
    *(uint8_t*)0x7fff001ff00e = t712;
    *(uint8_t*)0x7fff001ff00d = t713;
    *(uint8_t*)0x7fff001ff00c = t714;
    *(uint8_t*)0x7fff001ff00b = t715;
    *(uint8_t*)0x7fff001ff00a = t716;
    *(uint8_t*)0x7fff001ff009 = t717;
    *(uint64_t*)0x7fff001ff008 = v6109;

    // 0x141cd1b99: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t718;
    *(uint8_t*)0x7fff001fedc6 = t719;
    *(uint8_t*)0x7fff001fedc5 = t720;
    *(uint8_t*)0x7fff001fedc4 = t721;
    *(uint8_t*)0x7fff001fedc3 = t722;
    *(uint8_t*)0x7fff001fedc2 = t723;
    *(uint8_t*)0x7fff001fedc1 = t724;
    *(uint64_t*)0x7fff001fedc0 = v6227;

    // 0x141cd1c72: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6480;

    // 0x141cd1c92: and ecx, r14d
    *(bytes<0>*)<sym> = t725;

    // 0x141cd1cde: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t726;
    *(uint8_t*)0x7fff001fedce = t727;
    *(uint8_t*)0x7fff001fedcd = t728;
    *(uint8_t*)0x7fff001fedcc = t729;
    *(uint8_t*)0x7fff001fedcb = t730;
    *(uint8_t*)0x7fff001fedca = t731;
    *(uint8_t*)0x7fff001fedc9 = t732;
    *(uint64_t*)0x7fff001fedc8 = v6531;

    // 0x141cd1d5d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t733;
    *(uint8_t*)0x7fff001fedfe = t734;
    *(uint8_t*)0x7fff001fedfd = t735;
    *(uint8_t*)0x7fff001fedfc = t736;
    *(uint8_t*)0x7fff001fedfb = t737;
    *(uint8_t*)0x7fff001fedfa = t738;
    *(uint8_t*)0x7fff001fedf9 = t739;
    *(uint64_t*)0x7fff001fedf8 = v6751;

    // 0x141cd1dfe: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t740;
    *(uint8_t*)0x7fff001fee16 = t741;
    *(uint8_t*)0x7fff001fee15 = t742;
    *(uint8_t*)0x7fff001fee14 = t743;
    *(uint8_t*)0x7fff001fee13 = t744;
    *(uint8_t*)0x7fff001fee12 = t745;
    *(uint8_t*)0x7fff001fee11 = t746;
    *(uint64_t*)0x7fff001fee10 = v6949;

    // 0x141cd1e50: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t747;
    *(uint8_t*)0x7fff001fedbe = t748;
    *(uint8_t*)0x7fff001fedbd = t749;
    *(uint8_t*)0x7fff001fedbc = t750;
    *(uint8_t*)0x7fff001fedbb = t751;
    *(uint8_t*)0x7fff001fedba = t752;
    *(uint8_t*)0x7fff001fedb9 = t753;
    *(uint64_t*)0x7fff001fedb8 = v7029;

    // 0x141cd1e9b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t754;
    *(uint8_t*)0x7fff001fedee = t755;
    *(uint8_t*)0x7fff001feded = t756;
    *(uint8_t*)0x7fff001fedec = t757;
    *(uint8_t*)0x7fff001fedeb = t758;
    *(uint8_t*)0x7fff001fedea = t759;
    *(uint8_t*)0x7fff001fede9 = t760;
    *(uint64_t*)0x7fff001fede8 = v7144;

    // 0x141cd1ecc: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6669;

    // 0x141cd1ee1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7097;

    // 0x141cd1ef8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t761;
    *(uint8_t*)0x7fff001fee26 = t762;
    *(uint8_t*)0x7fff001fee25 = t763;
    *(uint8_t*)0x7fff001fee24 = t764;
    *(uint8_t*)0x7fff001fee23 = t765;
    *(uint8_t*)0x7fff001fee22 = t766;
    *(uint8_t*)0x7fff001fee21 = t767;
    *(uint64_t*)0x7fff001fee20 = v7269;

    // 0x141cd1f97: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t768;
    *(uint8_t*)0x7fff001fedf6 = t769;
    *(uint8_t*)0x7fff001fedf5 = t770;
    *(uint8_t*)0x7fff001fedf4 = t771;
    *(uint8_t*)0x7fff001fedf3 = t772;
    *(uint8_t*)0x7fff001fedf2 = t773;
    *(uint8_t*)0x7fff001fedf1 = t774;
    *(uint64_t*)0x7fff001fedf0 = v7431;

    // 0x141cd2013: movzx eax, al
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x141cd2032: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t777;
    *(uint8_t*)0x7fff001fee0e = t778;
    *(uint8_t*)0x7fff001fee0d = t779;
    *(uint8_t*)0x7fff001fee0c = t780;
    *(uint8_t*)0x7fff001fee0b = t781;
    *(uint8_t*)0x7fff001fee0a = t782;
    *(uint8_t*)0x7fff001fee09 = t783;
    *(uint64_t*)0x7fff001fee08 = v7599;

    // 0x141cd2058: mov eax, r13d
    *(bytes<0>*)<sym> = t784;

    // 0x141cd205b: and eax, esi
    *(bytes<0>*)<sym> = t785;

    // 0x141cd205d: add eax, eax
    *(bytes<0>*)<sym> = t786;

    // 0x141cd205f: lea edi, [rsi + r13]
    *(bytes<0>*)<sym> = t787;

    // 0x141cd2068: and edi, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x141cd206a: neg eax
    *(bytes<0>*)<sym> = t789;

    // 0x141cd206c: lea r11d, [rax + r13]
    *(bytes<0>*)<sym> = t790;

    // 0x141cd2070: add r11d, 0x2274fdc2
    *(bytes<0>*)<sym> = t791;

    // 0x141cd2077: and r11d, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x141cd208b: and ecx, 0xa854f14
    *(bytes<0>*)<sym> = t793;

    // 0x141cd2093: cmp edi, esi
    *(bytes<0>*)<sym> = t794;

    // 0x141cd209a: cmp r11d, edi
    *(bytes<0>*)<sym> = t795;

    // 0x141cd20a1: add edx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x141cd20a9: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t797;

    // 0x141cd20b0: and edi, ebx
    *(bytes<0>*)<sym> = t798;

    // 0x141cd20b2: sub r8d, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x141cd20b5: sub r8d, esi
    *(bytes<0>*)<sym> = t800;

    // 0x141cd20b8: and ebx, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x141cd20cd: cmp edi, r13d
    *(bytes<0>*)<sym> = t802;

    // 0x141cd20d4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t803;

    // 0x141cd20e2: or ecx, esi
    *(bytes<0>*)<sym> = t804;

    // 0x141cd20ea: cmp ebx, edi
    *(bytes<0>*)<sym> = t805;

    // 0x141cd20f7: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v7906;

    // 0x141cd20ff: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t813;
    *(uint8_t*)0x7fff001fee4e = t814;
    *(uint8_t*)0x7fff001fee4d = t815;
    *(uint8_t*)0x7fff001fee4c = t816;
    *(uint8_t*)0x7fff001fee4b = t817;
    *(uint8_t*)0x7fff001fee4a = t818;
    *(uint8_t*)0x7fff001fee49 = t819;
    *(uint64_t*)0x7fff001fee48 = v7919;

    // 0x141cd2107: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t820;
    *(uint8_t*)0x7fff001fef2e = t821;
    *(uint8_t*)0x7fff001fef2d = t822;
    *(uint8_t*)0x7fff001fef2c = t823;
    *(uint8_t*)0x7fff001fef2b = t824;
    *(uint8_t*)0x7fff001fef2a = t825;
    *(uint8_t*)0x7fff001fef29 = t826;
    *(uint64_t*)0x7fff001fef28 = v7932;

    // 0x141cd2112: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t827;
    *(uint8_t*)0x7fff001fef36 = t828;
    *(uint8_t*)0x7fff001fef35 = t829;
    *(uint8_t*)0x7fff001fef34 = t830;
    *(uint8_t*)0x7fff001fef33 = t831;
    *(uint8_t*)0x7fff001fef32 = t832;
    *(uint8_t*)0x7fff001fef31 = t833;
    *(uint64_t*)0x7fff001fef30 = v7945;

    // 0x141cd2120: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t834;
    *(uint8_t*)0x7fff001fef66 = t835;
    *(uint8_t*)0x7fff001fef65 = t836;
    *(uint8_t*)0x7fff001fef64 = t837;
    *(uint8_t*)0x7fff001fef63 = t838;
    *(uint8_t*)0x7fff001fef62 = t839;
    *(uint8_t*)0x7fff001fef61 = t840;
    *(uint64_t*)0x7fff001fef60 = v7958;

    // 0x141cd212e: mov qword ptr [r13 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7971;

    // 0x141cd2135: mov qword ptr [r13 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t841;
    *(uint8_t*)0x7fff001fef9e = t842;
    *(uint8_t*)0x7fff001fef9d = t843;
    *(uint8_t*)0x7fff001fef9c = t844;
    *(uint8_t*)0x7fff001fef9b = t845;
    *(uint8_t*)0x7fff001fef9a = t846;
    *(uint8_t*)0x7fff001fef99 = t847;
    *(uint64_t*)0x7fff001fef98 = v7500;

    // 0x141cd213c: mov qword ptr [r13 + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = t848;
    *(uint8_t*)0x7fff001fefae = t849;
    *(uint8_t*)0x7fff001fefad = t850;
    *(uint8_t*)0x7fff001fefac = t851;
    *(uint8_t*)0x7fff001fefab = t852;
    *(uint8_t*)0x7fff001fefaa = t853;
    *(uint8_t*)0x7fff001fefa9 = t854;
    *(uint64_t*)0x7fff001fefa8 = v7618;

    // 0x141cd2147: mov qword ptr [r13 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t855;
    *(uint8_t*)0x7fff001fefa6 = t856;
    *(uint8_t*)0x7fff001fefa5 = t857;
    *(uint8_t*)0x7fff001fefa4 = t858;
    *(uint8_t*)0x7fff001fefa3 = t859;
    *(uint8_t*)0x7fff001fefa2 = t860;
    *(uint8_t*)0x7fff001fefa1 = t861;
    *(uint64_t*)0x7fff001fefa0 = v8006;

    // 0x141cd216b: movzx ecx, cl
    *(bytes<0>*)<sym> = t862;
    *(bytes<0>*)<sym> = t863;

    // 0x141cd21ef: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t864;
    *(uint8_t*)0x7fff001fefb6 = t865;
    *(uint8_t*)0x7fff001fefb5 = t866;
    *(uint8_t*)0x7fff001fefb4 = t867;
    *(uint8_t*)0x7fff001fefb3 = t868;
    *(uint8_t*)0x7fff001fefb2 = t869;
    *(uint8_t*)0x7fff001fefb1 = t870;
    *(uint64_t*)0x7fff001fefb0 = v8222;

    // 0x141cd2270: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t871;
    *(uint8_t*)0x7fff001fefde = t872;
    *(uint8_t*)0x7fff001fefdd = t873;
    *(uint8_t*)0x7fff001fefdc = t874;
    *(uint8_t*)0x7fff001fefdb = t875;
    *(uint8_t*)0x7fff001fefda = t876;
    *(uint8_t*)0x7fff001fefd9 = t877;
    *(uint64_t*)0x7fff001fefd8 = v8361;

    // 0x1403cdd9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1403cdda3;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t878;

    // 0x1403cddab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1403cddaf;

    // 0x140146a98: push r15
    *(uint8_t*)0x7fff001feff7 = t879;
    *(uint8_t*)0x7fff001feff6 = t880;
    *(uint8_t*)0x7fff001feff5 = t881;
    *(uint8_t*)0x7fff001feff4 = t882;
    *(uint8_t*)0x7fff001feff3 = t883;
    *(uint8_t*)0x7fff001feff2 = t884;
    *(uint8_t*)0x7fff001feff1 = t885;
    *(uint64_t*)0x7fff001feff0 = v8654;

    // 0x140146a9a: push r14
    *(uint8_t*)0x7fff001fefef = t886;
    *(uint8_t*)0x7fff001fefee = t887;
    *(uint8_t*)0x7fff001fefed = t888;
    *(uint8_t*)0x7fff001fefec = t889;
    *(uint8_t*)0x7fff001fefeb = t890;
    *(uint8_t*)0x7fff001fefea = t891;
    *(uint8_t*)0x7fff001fefe9 = t892;
    *(uint64_t*)0x7fff001fefe8 = v8630;

    // 0x140146a9c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t893;
    *(uint8_t*)0x7fff001fefe6 = t894;
    *(uint8_t*)0x7fff001fefe5 = t895;
    *(uint8_t*)0x7fff001fefe4 = t896;
    *(uint8_t*)0x7fff001fefe3 = t897;
    *(uint8_t*)0x7fff001fefe2 = t898;
    *(uint8_t*)0x7fff001fefe1 = t899;
    *(uint64_t*)0x7fff001fefe0 = v8638;

    // 0x140146a9d: push rdi
    *(uint8_t*)0x7fff001fefdf = t900;
    *(uint8_t*)0x7fff001fefde = t901;
    *(uint8_t*)0x7fff001fefdd = t902;
    *(uint8_t*)0x7fff001fefdc = t903;
    *(uint8_t*)0x7fff001fefdb = t904;
    *(uint8_t*)0x7fff001fefda = t905;
    *(uint8_t*)0x7fff001fefd9 = t906;
    *(uint64_t*)0x7fff001fefd8 = v8670;

    // 0x140146a9e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t907;
    *(uint8_t*)0x7fff001fefd6 = t908;
    *(uint8_t*)0x7fff001fefd5 = t909;
    *(uint8_t*)0x7fff001fefd4 = t910;
    *(uint8_t*)0x7fff001fefd3 = t911;
    *(uint8_t*)0x7fff001fefd2 = t912;
    *(uint8_t*)0x7fff001fefd1 = t913;
    *(uint64_t*)0x7fff001fefd0 = v8668;

    // 0x140146acb: cmp rdi, -3
    *(bytes<0>*)<sym> = t914;

    // 0x140146b6b: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0x6b;
    *(uint64_t*)0x7fff001fef98 = 0x140146b6e;

    // 0xf29b21948cf8a9d1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t915;
    *(uint8_t*)0x2ac0ecab0fc00dca = t915;

    // 0xf29b21948cf8a9d3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t916;
    *(uint8_t*)0x2ac0ecab0fc00dca = t916;

    // 0xf29b21948cf8a9d5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t917;
    *(uint8_t*)0x2ac0ecab0fc00dca = t917;

    // 0xf29b21948cf8a9d7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t918;
    *(uint8_t*)0x2ac0ecab0fc00dca = t918;

    // 0xf29b21948cf8a9d9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t919;
    *(uint8_t*)0x2ac0ecab0fc00dca = t919;

    // 0xf29b21948cf8a9db: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t920;
    *(uint8_t*)0x2ac0ecab0fc00dca = t920;

    // 0xf29b21948cf8a9dd: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t921;
    *(uint8_t*)0x2ac0ecab0fc00dca = t921;

    // 0xf29b21948cf8a9df: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t922;
    *(uint8_t*)0x2ac0ecab0fc00dca = t922;

    // 0xf29b21948cf8a9e1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t923;
    *(uint8_t*)0x2ac0ecab0fc00dca = t923;

    // 0xf29b21948cf8a9e3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t924;
    *(uint8_t*)0x2ac0ecab0fc00dca = t924;

    // 0xf29b21948cf8a9e5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t925;
    *(uint8_t*)0x2ac0ecab0fc00dca = t925;

    // 0xf29b21948cf8a9e7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t926;
    *(uint8_t*)0x2ac0ecab0fc00dca = t926;

    // 0xf29b21948cf8a9e9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t927;
    *(uint8_t*)0x2ac0ecab0fc00dca = t927;

    // 0xf29b21948cf8a9eb: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t928;
    *(uint8_t*)0x2ac0ecab0fc00dca = t928;

    // 0xf29b21948cf8a9ed: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t929;
    *(uint8_t*)0x2ac0ecab0fc00dca = t929;

    // 0xf29b21948cf8a9ef: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t930;
    *(uint8_t*)0x2ac0ecab0fc00dca = t930;

    // 0xf29b21948cf8a9f1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t931;
    *(uint8_t*)0x2ac0ecab0fc00dca = t931;

    // 0xf29b21948cf8a9f3: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t932;
    *(uint8_t*)0x2ac0ecab0fc00dca = t932;

    // 0xf29b21948cf8a9f5: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t933;
    *(uint8_t*)0x2ac0ecab0fc00dca = t933;

    // 0xf29b21948cf8a9f7: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t934;
    *(uint8_t*)0x2ac0ecab0fc00dca = t934;

    // 0xf29b21948cf8a9f9: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t935;
    *(uint8_t*)0x2ac0ecab0fc00dca = t935;

    // 0xf29b21948cf8a9fb: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t936;
    *(uint8_t*)0x2ac0ecab0fc00dca = t936;

    // 0xf29b21948cf8a9fd: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t937;
    *(uint8_t*)0x2ac0ecab0fc00dca = t937;

    // 0xf29b21948cf8a9ff: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t938;
    *(uint8_t*)0x2ac0ecab0fc00dca = t938;

    // 0xf29b21948cf8aa01: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t939;
    *(uint8_t*)0x2ac0ecab0fc00dca = t939;

    // 0xf29b21948cf8aa03: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t940;
    *(uint8_t*)0x2ac0ecab0fc00dca = t940;

    // 0xf29b21948cf8aa05: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t941;
    *(uint8_t*)0x2ac0ecab0fc00dca = t941;

    // 0xf29b21948cf8aa07: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t942;
    *(uint8_t*)0x2ac0ecab0fc00dca = t942;

    // 0xf29b21948cf8aa09: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t943;
    *(uint8_t*)0x2ac0ecab0fc00dca = t943;

    // 0xf29b21948cf8aa0b: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t944;
    *(uint8_t*)0x2ac0ecab0fc00dca = t944;

    // 0xf29b21948cf8aa0d: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t945;
    *(uint8_t*)0x2ac0ecab0fc00dca = t945;

    // 0xf29b21948cf8aa0f: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t946;
    *(uint8_t*)0x2ac0ecab0fc00dca = t946;

    // 0xf29b21948cf8aa11: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t947;
    *(uint8_t*)0x2ac0ecab0fc00dca = t947;

    // 0xf29b21948cf8aa13: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t948;
    *(uint8_t*)0x2ac0ecab0fc00dca = t948;

    // 0xf29b21948cf8aa15: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t949;
    *(uint8_t*)0x2ac0ecab0fc00dca = t949;

    // 0xf29b21948cf8aa17: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t950;
    *(uint8_t*)0x2ac0ecab0fc00dca = t950;

    // 0xf29b21948cf8aa19: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t951;
    *(uint8_t*)0x2ac0ecab0fc00dca = t951;

    // 0xf29b21948cf8aa1b: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t952;
    *(uint8_t*)0x2ac0ecab0fc00dca = t952;

    // 0xf29b21948cf8aa1d: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t953;
    *(uint8_t*)0x2ac0ecab0fc00dca = t953;

    // 0xf29b21948cf8aa1f: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t954;
    *(uint8_t*)0x2ac0ecab0fc00dca = t954;

    // 0xf29b21948cf8aa21: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t955;
    *(uint8_t*)0x2ac0ecab0fc00dca = t955;

    // 0xf29b21948cf8aa23: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t956;
    *(uint8_t*)0x2ac0ecab0fc00dca = t956;

    // 0xf29b21948cf8aa25: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = t957;
    *(uint8_t*)0x2ac0ecab0fc00dca = t957;
```
