# Devirtualized pseudocode — chain bdll_1803ca7fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca7fe` |
| seed | `0xce490e592cf9d162` |
| insns_emulated | `3957` |
| expected_insns | `1220` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b33` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 6662 |
| stmts after lifting | 2745 |
| constant-only writes before fold | 948 |
| constant-only writes after fold  | 948 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 511 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b35
```

## CSE common sub-expressions

```
    t1 = (v2794 * v2792)
    t2 = zext<?>(v2813)
    t3 = zext<?>(v2816)
    t4 = zext<?>(v2831)
    t5 = zext<?>(v2834)
    t6 = (v2842 >> 0x18)
    t7 = zext<?>(v2864)
    t8 = zext<?>(v2867)
    t9 = concat(0x0, ((v2891 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2899)
   t11 = zext<?>(v2902)
   t12 = zext<?>(v2905)
   t13 = (v2913 << 0x18)
   t14 = (v2835 | v2915)
   t15 = (v2844 >> 0x30)
   t16 = concat(0x0, ((v2959 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v2976)
   t18 = zext<?>(v2984)
   t19 = concat(0x0, ((v2999 == 0) ? 0x1 : 0x0))
   t20 = zext<?>(v3003)
   t21 = zext<?>(v3011)
   t22 = zext<?>(v3020)
   t23 = (v3021 << 0x30)
   t24 = (v2922 & v3035)
   t25 = (v3037 | v3028)
   t26 = (v3087 ^ v3085)
   t27 = (v3091 * v3085)
   t28 = (v3102 >> 0x3c)
   t29 = (v3111 >> 0x20)
   t30 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t31 = (v3120 ^ v3098)
   t32 = (v3127 * v3085)
   t33 = (v3142 ^ v3140)
   t34 = (v3146 * v3140)
   t35 = (v3157 >> 0x3c)
   t36 = (v3166 >> 0x20)
   t37 = (v3168 >> (zext<64>(extract<7:0>(v3159)) & 0x3f))
   t38 = (v3175 ^ v3153)
   t39 = (v3182 * v3140)
   t40 = (v3189 ^ v3138)
   t41 = (v3200 ^ v3193)
   t42 = (v3224 ^ v3222)
   t43 = (v3237 * v3222)
   t44 = (v3248 >> 0x3c)
   t45 = (v3257 >> 0x20)
   t46 = (v3259 >> (zext<64>(extract<7:0>(v3250)) & 0x3f))
   t47 = (v3266 ^ v3244)
   t48 = (v3273 * v3222)
   t49 = (v3280 ^ v3138)
   t50 = (v3302 ^ v3284)
   t51 = (v3322 - v3044)
   t52 = (v2792 * v3336)
   t53 = (v3304 | v3209)
   t54 = concat(0x0, ((v3365 == 1) ? 0x1 : 0x0))
   t55 = (v3144 ^ v3369)
   t56 = (v3371 * v3369)
   t57 = (v3382 >> 0x3c)
   t58 = (v3391 >> 0x20)
   t59 = (v3393 >> (zext<64>(extract<7:0>(v3384)) & 0x3f))
   t60 = (v3400 ^ v3378)
   t61 = (v3407 * v3369)
   t62 = (v3414 ^ v3138)
   t63 = (v3425 ^ v3418)
   t64 = concat(0x0, ((v3432 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v3449)
   t66 = (v3500 * v3498)
   t67 = (v3517 >> 0x30)
   t68 = zext<?>(v3526)
   t69 = (v3535 >> 0x18)
   t70 = zext<?>(v3584)
   t71 = zext<?>(v3587)
   t72 = concat(0x0, (((~(v3606) & ~(v3610)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3614)
   t74 = zext<?>(v3633)
   t75 = concat(0x0, (((~(v3650) & ~(v3654)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v3670 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v3674)
   t78 = zext<?>(v3682)
   t79 = zext<?>(v3690)
   t80 = (v3623 << 0x18)
   t81 = (v3588 | v3699)
   t82 = (v3691 << 0x30)
   t83 = (v3706 & v3722)
   t84 = (v3724 | v3715)
   t85 = zext<?>(v3740)
   t86 = zext<?>(v3748)
   t87 = (v3763 * v3496)
   t88 = (v3765 >> 0x3f)
   t89 = zext<?>(v3787)
   t90 = concat(0x0, extract<7:0>(v3748))
   t91 = (v3806 ^ v3804)
   t92 = (v3808 * v3804)
   t93 = (v3819 >> 0x3c)
   t94 = (v3828 >> 0x20)
   t95 = (v3830 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t96 = concat(0x0, (extract<7:0>(v3748) & extract<7:0>(v3780)))
   t97 = concat(0x0, ((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))
   t98 = (v3837 ^ v3815)
   t99 = (v3858 * v3804)
  t100 = (v3871 ^ v3869)
  t101 = (v3875 * v3869)
  t102 = (v3886 >> 0x3c)
  t103 = (v3895 >> 0x20)
  t104 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
  t105 = (v3904 ^ v3882)
  t106 = (v3911 * v3869)
  t107 = (v3918 ^ v3865)
  t108 = (v3931 ^ v3929)
  t109 = (v3944 * v3929)
  t110 = (v3955 >> 0x3c)
  t111 = (v3964 >> 0x20)
  t112 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
  t113 = (v3980 ^ v3922)
  t114 = (v3973 ^ v3951)
  t115 = (v3989 * v3929)
  t116 = (v3996 ^ v3865)
  t117 = (v4007 ^ v4000)
  t118 = (v4009 | v3982)
  t119 = (v4025 ^ v4023)
  t120 = (v4027 * v4023)
  t121 = (v4038 >> 0x3c)
  t122 = (v4047 >> 0x20)
  t123 = (v4049 >> (zext<64>(extract<7:0>(v4040)) & 0x3f))
  t124 = (v4056 ^ v4034)
  t125 = (v4063 * v4023)
  t126 = (v4070 ^ v3865)
  t127 = (v4081 ^ v4074)
  t128 = (v4083 | v4016)
  t129 = concat(0x0, ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748))))
  t130 = concat(extract<63:8>(v4016), ((v4095 == 0) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v4016), (((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))))
  t132 = concat(0x0, (((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))))
  t133 = concat(0x0, ((((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))) & extract<7:0>(v3780)))
  t134 = concat(0x0, (((((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))) & extract<7:0>(v3780)) ^ (((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748))))))
  t135 = zext<?>(v4131)
  t136 = zext<?>(v4136)
  t137 = zext<?>(v4152)
  t138 = (v4153 << 0x18)
  t139 = (v4137 | v4163)
  t140 = zext<?>(v4177)
  t141 = concat(extract<63:16>(v4193), (extract<15:0>(v4193) + zext<?>(v4187)))
  t142 = zext<?>(v4204)
  t143 = (v4205 << 0x30)
  t144 = (v4170 & v4214)
  t145 = (v4216 | v4207)
  t146 = zext<?>(v4242)
  t147 = (v4223 + v4256)
  t148 = (v4258 * v4266)
  t149 = (v4272 - v4268)
  t150 = (v4276 + 0x600000000400)
  t151 = (v4284 * v4243)
  t152 = (v4296 * v4266)
  t153 = (v4298 + v2234)
  t154 = (v4292 + v4268)
  t155 = (v4411 - v4321)
  t156 = (v4405 + v4413)
  t157 = (v4407 + v4473)
  t158 = (v4511 + v4274)
  t159 = (v4534 * v4353)
  t160 = (v4540 >> 0x30)
  t161 = zext<?>(v4562)
  t162 = zext<?>(v4567)
  t163 = zext<?>(v4582)
  t164 = zext<?>(v4585)
  t165 = zext<?>(v4594)
  t166 = zext<?>(v4604)
  t167 = zext<?>(v4613)
  t168 = concat(0x0, (((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v4662)
  t170 = concat(0x0, ((v4677 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v4681)
  t172 = (v4700 >> 0x18)
  t173 = zext<?>(v4709)
  t174 = zext<?>(v4712)
  t175 = concat(0x0, ((v4739 == 0) ? 0x1 : 0x0))
  t176 = zext<?>(v4743)
  t177 = zext<?>(v4746)
  t178 = zext<?>(v4755)
  t179 = zext<?>(v4764)
  t180 = zext<?>(v4773)
  t181 = zext<?>(v4783)
  t182 = concat(0x0, (((~(v4800) & ~(v4804)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v4808)
  t184 = concat(0x0, ((v4835 == 0) ? 0x1 : 0x0))
  t185 = concat(0x0, ((v4835 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v4841)
  t187 = zext<?>(v4849)
  t188 = zext<?>(v4857)
  t189 = zext<?>(v4866)
  t190 = zext<?>(v4875)
  t191 = (v4756 << 0x18)
  t192 = (v4614 | v4884)
  t193 = (v4876 << 0x30)
  t194 = (v4891 & v4214)
  t195 = (v4907 | v4900)
  t196 = zext<?>(v4923)
  t197 = zext<?>(v4931)
  t198 = (v4948 >> 0x3f)
  t199 = zext<?>(v4968)
  t200 = concat(extract<63:8>(v4969), extract<7:0>(v4950))
  t201 = concat(0x0, extract<7:0>(v4931))
  t202 = (v4989 ^ v4987)
  t203 = (v4991 * v4987)
  t204 = (v5002 >> 0x3c)
  t205 = (v5011 >> 0x20)
  t206 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
  t207 = concat(0x0, (extract<7:0>(v4931) & extract<7:0>(v4950)))
  t208 = concat(0x0, ((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))
  t209 = (v5020 ^ v4998)
  t210 = (v5041 * v4987)
  t211 = (v5054 ^ v5052)
  t212 = (v5056 * v5052)
  t213 = (v5067 >> 0x3c)
  t214 = (v5076 >> 0x20)
  t215 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
  t216 = (v5085 ^ v5063)
  t217 = (v5092 * v5052)
  t218 = (v5099 ^ v5048)
  t219 = (v5112 ^ v5110)
  t220 = (v5114 * v5110)
  t221 = (v5125 >> 0x3c)
  t222 = (v5134 >> 0x20)
  t223 = (v5136 >> (zext<64>(extract<7:0>(v5127)) & 0x3f))
  t224 = (v5150 ^ v5103)
  t225 = (v5143 ^ v5121)
  t226 = (v5159 * v5110)
  t227 = (v5166 ^ v5048)
  t228 = (v4914 ^ v5177)
  t229 = (v5179 * v5177)
  t230 = (v5190 >> 0x3c)
  t231 = (v5199 >> 0x20)
  t232 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
  t233 = (v5215 ^ v5170)
  t234 = (v5217 | v5152)
  t235 = (v5208 ^ v5186)
  t236 = (v5231 * v5177)
  t237 = (v5238 ^ v5048)
  t238 = (v5249 ^ v5242)
  t239 = (v5251 | v5224)
  t240 = concat(extract<63:8>(v5258), ((v5263 == 0) ? 0x1 : 0x0))
  t241 = (v5280 + v3338)
  t242 = concat(0x0, ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931))))
  t243 = concat(extract<63:8>(v5258), (((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))))
  t244 = concat(0x0, (((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))))
  t245 = concat(0x0, ((((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))) & extract<7:0>(v4950)))
  t246 = concat(0x0, (((((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))) & extract<7:0>(v4950)) ^ (((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931))))))
  t247 = zext<?>(v5327)
  t248 = (v4513 * v5328)
  t249 = (v5288 - v5341)
  t250 = (v5353 + v5345)
  t251 = (v5341 + v2796)
  t252 = (v5450 ^ v5448)
  t253 = (v5452 * v5448)
  t254 = (v5463 >> 0x3c)
  t255 = (v5472 >> 0x20)
  t256 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
  t257 = (v5481 ^ v5459)
  t258 = (v5488 * v5448)
  t259 = (v5495 ^ v3138)
  t260 = (v5506 + v5499)
  t261 = (v5508 * v3450)
  t262 = (v5535 - v5531)
  t263 = (v5537 * v4243)
  t264 = zext<?>(v5571)
  t265 = zext<?>(v5605)
  t266 = zext<?>(v5672)
  t267 = zext<?>(v5683)
  t268 = zext<?>(v5785)
  t269 = zext<?>(v5813)
  t270 = (v5673 << 0x18)
  t271 = (v5606 | v5823)
  t272 = zext<?>(v5839)
  t273 = (v5794 << 0x30)
  t274 = (v5830 & v5854)
  t275 = (v5856 | v5847)
  t276 = zext<?>(v5872)
  t277 = zext<?>(v5880)
  t278 = concat(extract<63:8>(v5881), (extract<7:0>(v5811) ^ extract<7:0>(v5872)))
  t279 = (v5894 ^ v5892)
  t280 = (v5896 * v5892)
  t281 = (v5907 >> 0x3c)
  t282 = (v5916 >> 0x20)
  t283 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
  t284 = concat(extract<63:8>(v5881), ((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)))
  t285 = concat(extract<63:8>(v5881), (((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872)))
  t286 = (v5925 ^ v5903)
  t287 = (v5946 * v5892)
  t288 = (v5959 ^ v5957)
  t289 = (v5961 * v5957)
  t290 = (v5972 >> 0x3c)
  t291 = (v5981 >> 0x20)
  t292 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t293 = (v5990 ^ v5968)
  t294 = (v5997 * v5957)
  t295 = (v5953 ^ v6004)
  t296 = (v6017 ^ v6015)
  t297 = (v6019 * v6015)
  t298 = (v6030 >> 0x3c)
  t299 = (v6039 >> 0x20)
  t300 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
  t301 = (v6055 ^ v6008)
  t302 = (v6048 ^ v6026)
  t303 = (v6064 * v6015)
  t304 = (v6071 ^ v6004)
  t305 = (v5863 ^ v6082)
  t306 = (v6084 * v6082)
  t307 = (v6095 >> 0x3c)
  t308 = (v6104 >> 0x20)
  t309 = (v6106 >> (zext<64>(extract<7:0>(v6097)) & 0x3f))
  t310 = (v6120 ^ v6075)
  t311 = (v6122 | v6057)
  t312 = (v6113 ^ v6091)
  t313 = (v6136 * v6082)
  t314 = (v6143 ^ v6004)
  t315 = (v6154 ^ v6147)
  t316 = (v6156 | v6129)
  t317 = concat(extract<63:8>(v5881), ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872))))
  t318 = concat(extract<63:8>(v6163), ((v6168 == 0) ? 0x1 : 0x0))
  t319 = concat(extract<63:8>(v6163), (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872)))))
  t320 = concat(extract<63:8>(v5811), (extract<7:0>(v5811) ^ (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872))))))
  t321 = (v6192 ^ v6188)
  t322 = (v6194 * v6188)
  t323 = (v6205 >> 0x3c)
  t324 = (v6214 >> 0x20)
  t325 = (v6216 >> (zext<64>(extract<7:0>(v6207)) & 0x3f))
  t326 = concat(extract<63:8>(v5811), ((extract<7:0>(v5811) ^ (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872))))) & extract<7:0>(v5811)))
  t327 = (v5549 + v5531)
  t328 = (v6223 ^ v6201)
  t329 = (v6245 * v6188)
  t330 = (v6258 ^ v6256)
  t331 = (v6260 * v6256)
  t332 = (v6271 >> 0x3c)
  t333 = (v6280 >> 0x20)
  t334 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
  t335 = (v6289 ^ v6267)
  t336 = (v6296 * v6256)
  t337 = (v6252 ^ v6303)
  t338 = (v6316 ^ v6314)
  t339 = (v6320 * v6314)
  t340 = (v6331 >> 0x3c)
  t341 = (v6340 >> 0x20)
  t342 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
  t343 = (v6356 ^ v6307)
  t344 = (v6349 ^ v6327)
  t345 = (v6365 * v6314)
  t346 = (v6372 ^ v6303)
  t347 = (v6383 ^ v6376)
  t348 = (v6385 | v6358)
  t349 = (v6401 ^ v6399)
  t350 = (v6405 * v6399)
  t351 = (v6416 >> 0x3c)
  t352 = (v6425 >> 0x20)
  t353 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t354 = (v6434 ^ v6412)
  t355 = (v6441 * v6399)
  t356 = (v6448 ^ v6303)
  t357 = (v6459 ^ v6452)
  t358 = concat(extract<63:8>(v5811), (((extract<7:0>(v5811) ^ (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872))))) & extract<7:0>(v5811)) ^ (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872))))))
  t359 = zext<?>(v6476)
  t360 = (v6479 - v6237)
  t361 = (v6483 * v6477)
  t362 = (v6461 | v6392)
  t363 = concat(0x0, ((v6520 == 1) ? 0x1 : 0x0))
  t364 = (v6526 ^ v6524)
  t365 = (v6528 * v6524)
  t366 = (v6539 >> 0x3c)
  t367 = (v6548 >> 0x20)
  t368 = (v6550 >> (zext<64>(extract<7:0>(v6541)) & 0x3f))
  t369 = (v6557 ^ v6535)
  t370 = (v6564 * v6524)
  t371 = (v6571 ^ v6303)
  t372 = zext<?>(v6593)
  t373 = (v6575 - v6481)
  t374 = (v6612 - v6491)
  t375 = (v6620 + v6628)
  t376 = (v6630 * v6594)
  t377 = (v6491 + v6638)
  t378 = (v6481 + v6642)
  t379 = -(v6655)
  t380 = (v6665 * v5328)
  t381 = (v6657 - v6667)
  t382 = (v6679 + v6671)
  t383 = (v7052 - v6481)
  t384 = (v7059 - v6491)
  t385 = (v7067 - v6638)
  t386 = (v7075 - v6667)
  t387 = (v7083 - v6898)
  t388 = (v7099 + v7091)
  t389 = (v6481 + v4340)
  t390 = (v7109 + v6642)
  t391 = (v7117 + v6667)
  t392 = (v7125 + v6898)
  t393 = (v7133 + v7147)
  t394 = (v7176 | v7178)
  t395 = concat(extract<63:8>(v7189), (v6475 ^ 0x1))
  t396 = zext<?>(v7199)
  t397 = (v7200 | v7180)
  t398 = (v7202 * v7222)
  t399 = (v7228 * v7224)
  t400 = (v7230 + v7222)
  t401 = (v7246 - v7244)
  t402 = (v7256 * v7224)
  t403 = (v7248 + v7258)
  t404 = (v7242 + v7272)
  t405 = (v7258 - v7272)
  t406 = (v7306 | v3202)
  t407 = (v7308 | v3304)
  t408 = concat(0x0, ((v7339 == 0) ? 0x1 : 0x0))
  t409 = concat(extract<63:8>(v7350), ~(v4241))
  t410 = zext<?>(v7355)
  t411 = zext<?>(v7358)
  t412 = (v7359 | v7178)
  t413 = (v7366 | v7187)
  t414 = (v7373 * v7319)
  t415 = -(v7380)
  t416 = (v7319 - v7380)
  t417 = (v7394 + v7414)
  t418 = (v7412 - v7414)
  t419 = (v7468 * v4223)
  t420 = (v7470 + v4413)
  t421 = (v7482 + v7484)
  t422 = (v7474 * v7187)
  t423 = (v7486 + v7494)
  t424 = (v7484 + v7494)
  t425 = (v7516 - v7494)
  t426 = (v7528 * v2792)
  t427 = (v7535 - v7508)
  t428 = -(v7547)
  t429 = (v7549 * v7209)
  t430 = (v7500 + v7557)
  t431 = (v7518 - v7557)
  t432 = (v7539 - v7557)
  t433 = (v7561 + v7587)
  t434 = (v7577 - v7587)
  t435 = zext<?>(v7632)
  t436 = zext<?>(v7637)
  t437 = zext<?>(v7645)
  t438 = zext<?>(v7648)
  t439 = (v7656 >> 0x18)
  t440 = zext<?>(v7665)
  t441 = zext<?>(v7668)
  t442 = zext<?>(v7695)
  t443 = zext<?>(v7698)
  t444 = (v7699 << 0x18)
  t445 = (v7649 | v7709)
  t446 = zext<?>(v7723)
  t447 = (v7731 >> 0x30)
  t448 = zext<?>(v7748)
  t449 = concat(extract<63:16>(v7749), (extract<15:0>(v7733) + zext<?>(v7742)))
  t450 = zext<?>(v7760)
  t451 = (v7761 << 0x30)
  t452 = (v7716 & v7770)
  t453 = (v7772 | v7763)
  t454 = (v7790 ^ v7786)
  t455 = (v7792 * v7786)
  t456 = (v7803 >> 0x3c)
  t457 = (v7812 >> 0x20)
  t458 = (v7814 >> (zext<64>(extract<7:0>(v7805)) & 0x3f))
  t459 = (v7821 ^ v7799)
  t460 = (v7788 ^ v7835)
  t461 = (v7837 * v7835)
  t462 = (v7848 >> 0x3c)
  t463 = (v7857 >> 0x20)
  t464 = (v7859 >> (zext<64>(extract<7:0>(v7850)) & 0x3f))
  t465 = (v7828 * v7786)
  t466 = (v7866 ^ v7844)
  t467 = (v7877 * v7835)
  t468 = (v7884 ^ v7873)
  t469 = (v7895 ^ v7888)
  t470 = (v7904 + v7897)
  t471 = (v7914 * v7779)
  t472 = (v7779 * v7920)
  t473 = zext<?>(v7937)
  t474 = (v7940 + v7916)
  t475 = (v7961 | v3450)
  t476 = (v7983 | v7963)
  t477 = (v7985 * v7942)
  t478 = zext<?>(v7996)
  t479 = (v8004 >> 0x18)
  t480 = concat(0x0, (((~(v8022) & ~(v8026)) == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v8047)
  t482 = zext<?>(v8056)
  t483 = zext<?>(v8065)
  t484 = (v8057 << 0x18)
  t485 = (v7997 | v8073)
  t486 = (v7906 >> 0x30)
  t487 = zext<?>(v8094)
  t488 = concat(0x0, (((~(v8112) & ~(v8116)) == 1) ? 0x1 : 0x0))
  t489 = concat(0x0, ((v8184 == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v8188)
  t491 = zext<?>(v8196)
  t492 = zext<?>(v8204)
  t493 = (v8080 & v8213)
  t494 = (v8205 << 0x30)
  t495 = (v8215 | v8222)
  t496 = (v8229 * v8236)
  t497 = (v8238 + v7916)
  t498 = (v8242 - v7992)
  t499 = (v8250 * v6594)
  t500 = (v8258 + v7992)
  t501 = (v8272 * v3496)
  t502 = (v8283 + v3513)
  t503 = zext<?>(v8295)
  t504 = concat(extract<63:8>(v8296), (((v7339 == 0) ? 0x1 : 0x0) | v4241))
  t505 = zext<?>(v8306)
  t506 = (v8307 * v8309)
  t507 = (v8315 + v8311)
  t508 = (v8309 - v8311)
  t509 = (v8285 - v8311)
  t510 = (v8352 - v8317)
  t511 = (v8362 + v8354)
  t512 = (v8364 * v7981)
  t513 = (v8336 - v8372)
  t514 = (v8376 * v8384)
  t515 = (v8344 - v8372)
  t516 = (v8401 - v8386)
  t517 = (v8354 - v8372)
  t518 = (v8434 - v8386)
  t519 = (v8442 - v8419)
  t520 = (v8450 + v8458)
  t521 = (v8470 * v3450)
  t522 = (v8476 + v8472)
  t523 = (v8478 * v8293)
  t524 = (v8529 * v7981)
  t525 = (v8537 * v8531)
  t526 = (v8472 - v8486)
  t527 = (v8543 + v8551)
  t528 = (v8553 + 0x3efd1)
  t529 = (v8555 * v8531)
  t530 = (v8543 - v8563)
  t531 = (v8590 * v8596)
  t532 = (v8596 - v8604)
  t533 = (v8627 + v8619)
  t534 = (v8619 - v8639)
  t535 = (v8651 + v8643)
  t536 = (v8689 + v8262)
  t537 = (v8699 - v8262)
  t538 = -(v8262)
  t539 = (v8709 * v8717)
  t540 = (v8691 + v8719)
  t541 = (v8701 - v8719)
  t542 = (v8739 + v8723)
  t543 = (v8764 + v3765)
  t544 = (v8766 + v8372)
  t545 = (v8774 + v8386)
  t546 = (v8782 + v8419)
  t547 = (v8800 + v8798)
  t548 = (v8906 + v8908)
  t549 = (v8910 + v8539)
  t550 = (v8918 * v6594)
  t551 = (v8539 - v8926)
  t552 = (v8930 * v8717)
  t553 = (v8533 + v4340)
  t554 = (v8942 + v8926)
  t555 = (v8958 + v8950)
  t556 = (v8960 + v8938)
  t557 = (v8486 + v4302)
  t558 = (v8987 + v8563)
  t559 = (v8995 + v8604)
  t560 = (v9003 + v8639)
  t561 = (v9027 + v9019)
  t562 = (v9029 + v7157)
  t563 = (v9265 * v9263)
  t564 = (v9271 >> 0x20)
  t565 = (v9280 >> 0x3c)
  t566 = (v9273 >> (zext<64>(extract<7:0>(v9282)) & 0x3f))
  t567 = (v9267 ^ v9289)
  t568 = (v9327 * v9263)
  t569 = (v9334 ^ v9101)
  t570 = (v9389 * v9338)
  t571 = (v9395 ^ v9391)
  t572 = zext<?>(v9417)
  t573 = (v9427 * v9338)
  t574 = (v9433 ^ v9429)
  t575 = (((~(v9482) & ~(v9486)) == 1) ? v9435 : v9478)
  t576 = (v9490 * v9338)
  t577 = (v9496 ^ v9101)
  t578 = (v9509 ^ v9492)
  t579 = (v9523 * v9338)
  t580 = (v9529 - v9525)
  t581 = extract<63:56>(v2059)
  t582 = extract<55:48>(v2059)
  t583 = extract<47:40>(v2059)
  t584 = extract<39:32>(v2059)
  t585 = extract<31:24>(v2059)
  t586 = extract<23:16>(v2059)
  t587 = extract<15:8>(v2059)
  t588 = extract<63:56>(v2050)
  t589 = extract<55:48>(v2050)
  t590 = extract<47:40>(v2050)
  t591 = extract<39:32>(v2050)
  t592 = extract<31:24>(v2050)
  t593 = extract<23:16>(v2050)
  t594 = extract<15:8>(v2050)
  t595 = extract<63:56>(v2056)
  t596 = extract<55:48>(v2056)
  t597 = extract<47:40>(v2056)
  t598 = extract<39:32>(v2056)
  t599 = extract<31:24>(v2056)
  t600 = extract<23:16>(v2056)
  t601 = extract<15:8>(v2056)
  t602 = extract<63:56>(v2048)
  t603 = extract<55:48>(v2048)
  t604 = extract<47:40>(v2048)
  t605 = extract<39:32>(v2048)
  t606 = extract<31:24>(v2048)
  t607 = extract<23:16>(v2048)
  t608 = extract<15:8>(v2048)
  t609 = extract<63:56>(v2049)
  t610 = extract<55:48>(v2049)
  t611 = extract<47:40>(v2049)
  t612 = extract<39:32>(v2049)
  t613 = extract<31:24>(v2049)
  t614 = extract<23:16>(v2049)
  t615 = extract<15:8>(v2049)
  t616 = extract<63:56>(v2055)
  t617 = extract<55:48>(v2055)
  t618 = extract<47:40>(v2055)
  t619 = extract<39:32>(v2055)
  t620 = extract<31:24>(v2055)
  t621 = extract<23:16>(v2055)
  t622 = extract<15:8>(v2055)
  t623 = extract<63:56>(v2054)
  t624 = extract<55:48>(v2054)
  t625 = extract<47:40>(v2054)
  t626 = extract<39:32>(v2054)
  t627 = extract<31:24>(v2054)
  t628 = extract<23:16>(v2054)
  t629 = extract<15:8>(v2054)
  t630 = extract<63:56>(v2051)
  t631 = extract<55:48>(v2051)
  t632 = extract<47:40>(v2051)
  t633 = extract<39:32>(v2051)
  t634 = extract<31:24>(v2051)
  t635 = extract<23:16>(v2051)
  t636 = extract<15:8>(v2051)
  t637 = extract<63:56>(v2247)
  t638 = extract<55:48>(v2247)
  t639 = extract<47:40>(v2247)
  t640 = extract<39:32>(v2247)
  t641 = extract<31:24>(v2247)
  t642 = extract<23:16>(v2247)
  t643 = extract<15:8>(v2247)
  t644 = extract<63:56>(v2058)
  t645 = extract<55:48>(v2058)
  t646 = extract<47:40>(v2058)
  t647 = extract<39:32>(v2058)
  t648 = extract<31:24>(v2058)
  t649 = extract<23:16>(v2058)
  t650 = extract<15:8>(v2058)
  t651 = extract<63:56>(v2053)
  t652 = extract<55:48>(v2053)
  t653 = extract<47:40>(v2053)
  t654 = extract<39:32>(v2053)
  t655 = extract<31:24>(v2053)
  t656 = extract<23:16>(v2053)
  t657 = extract<15:8>(v2053)
  t658 = extract<63:56>(v2057)
  t659 = extract<55:48>(v2057)
  t660 = extract<47:40>(v2057)
  t661 = extract<39:32>(v2057)
  t662 = extract<31:24>(v2057)
  t663 = extract<23:16>(v2057)
  t664 = extract<15:8>(v2057)
  t665 = extract<63:56>(v2792)
  t666 = extract<55:48>(v2792)
  t667 = extract<47:40>(v2792)
  t668 = extract<39:32>(v2792)
  t669 = extract<31:24>(v2792)
  t670 = extract<23:16>(v2792)
  t671 = extract<15:8>(v2792)
  t672 = extract<31:0>(v2796)
  t673 = (v2813 & 0xffffff)
  t674 = extract<31:24>(v2816)
  t675 = extract<23:16>(v2816)
  t676 = extract<15:8>(v2816)
  t677 = extract<31:0>((0xfffffffffffffff8 + v2796))
  t678 = (v2831 & 0xffffff)
  t679 = extract<63:56>(v2796)
  t680 = extract<55:48>(v2796)
  t681 = extract<47:40>(v2796)
  t682 = extract<39:32>(v2796)
  t683 = extract<31:24>(v2796)
  t684 = extract<23:16>(v2796)
  t685 = extract<15:8>(v2796)
  t686 = extract<31:0>(v2857)
  t687 = (v2864 & 0xffffff)
  t688 = extract<31:24>(v2867)
  t689 = extract<23:16>(v2867)
  t690 = extract<15:8>(v2867)
  t691 = (v2834 - 0xfffff8)
  t692 = extract<31:0>((v2897 + v2857))
  t693 = (v2902 - 0x1)
  t694 = extract<63:56>(v2929)
  t695 = extract<55:48>(v2929)
  t696 = extract<47:40>(v2929)
  t697 = extract<39:32>(v2929)
  t698 = extract<31:24>(v2929)
  t699 = extract<23:16>(v2929)
  t700 = extract<15:8>(v2929)
  t701 = (v2899 & 0xffffff)
  t702 = (extract<31:0>(v2974) & extract<31:0>(v2897))
  t703 = ~(v2905)
  t704 = (v2984 & 0xffffff)
  t705 = (extract<31:0>(v3001) | v2976)
  t706 = (v3003 + extract<31:0>(v2929))
  t707 = (v3011 - 0x1)
  t708 = extract<63:56>(v3202)
  t709 = extract<55:48>(v3202)
  t710 = extract<47:40>(v3202)
  t711 = extract<39:32>(v3202)
  t712 = extract<31:24>(v3202)
  t713 = extract<23:16>(v3202)
  t714 = extract<15:8>(v3202)
  t715 = extract<63:56>(v3144)
  t716 = extract<55:48>(v3144)
  t717 = extract<47:40>(v3144)
  t718 = extract<39:32>(v3144)
  t719 = extract<31:24>(v3144)
  t720 = extract<23:16>(v3144)
  t721 = extract<15:8>(v3144)
  t722 = extract<63:56>(v3138)
  t723 = extract<55:48>(v3138)
  t724 = extract<47:40>(v3138)
  t725 = extract<39:32>(v3138)
  t726 = extract<31:24>(v3138)
  t727 = extract<23:16>(v3138)
  t728 = extract<15:8>(v3138)
  t729 = extract<63:56>(v3304)
  t730 = extract<55:48>(v3304)
  t731 = extract<47:40>(v3304)
  t732 = extract<39:32>(v3304)
  t733 = extract<31:24>(v3304)
  t734 = extract<23:16>(v3304)
  t735 = extract<15:8>(v3304)
  t736 = extract<63:56>(v3338)
  t737 = extract<55:48>(v3338)
  t738 = extract<47:40>(v3338)
  t739 = extract<39:32>(v3338)
  t740 = extract<31:24>(v3338)
  t741 = extract<23:16>(v3338)
  t742 = extract<15:8>(v3338)
  t743 = extract<63:56>(v3427)
  t744 = extract<55:48>(v3427)
  t745 = extract<47:40>(v3427)
  t746 = extract<39:32>(v3427)
  t747 = extract<31:24>(v3427)
  t748 = extract<23:16>(v3427)
  t749 = extract<15:8>(v3427)
  t750 = (extract<31:0>(v3447) & extract<31:0>(v3367))
  t751 = extract<63:56>(v3450)
  t752 = extract<55:48>(v3450)
  t753 = extract<47:40>(v3450)
  t754 = extract<39:32>(v3450)
  t755 = extract<31:24>(v3449)
  t756 = extract<23:16>(v3449)
  t757 = extract<15:8>(v3449)
  t758 = extract<63:56>(v3496)
  t759 = extract<55:48>(v3496)
  t760 = extract<47:40>(v3496)
  t761 = extract<39:32>(v3496)
  t762 = extract<31:24>(v3496)
  t763 = extract<23:16>(v3496)
  t764 = extract<15:8>(v3496)
  t765 = extract<31:0>(v3519)
  t766 = extract<63:56>(v3513)
  t767 = extract<55:48>(v3513)
  t768 = extract<47:40>(v3513)
  t769 = extract<39:32>(v3513)
  t770 = extract<31:24>(v3513)
  t771 = extract<23:16>(v3513)
  t772 = extract<15:8>(v3513)
  t773 = extract<31:0>(v3513)
  t774 = (v3584 & 0xffffff)
  t775 = -(v3587)
  t776 = (extract<31:0>(v3548) + extract<31:0>(v3612))
  t777 = (v3614 & 0xffffff)
  t778 = -(v3633)
  t779 = (extract<31:0>(v3672) & extract<31:0>(v3612))
  t780 = (v3674 | extract<31:0>(v3656))
  t781 = (v3682 + v3526)
  t782 = (v3690 & 0xffff)
  t783 = (v3740 >> 0xf)
  t784 = extract<63:56>(v3765)
  t785 = extract<55:48>(v3765)
  t786 = extract<47:40>(v3765)
  t787 = extract<39:32>(v3765)
  t788 = extract<31:24>(v3765)
  t789 = extract<23:16>(v3765)
  t790 = extract<15:8>(v3765)
  t791 = extract<31:0>(v3780)
  t792 = extract<63:56>(v3873)
  t793 = extract<55:48>(v3873)
  t794 = extract<47:40>(v3873)
  t795 = extract<39:32>(v3873)
  t796 = extract<31:24>(v3873)
  t797 = extract<23:16>(v3873)
  t798 = extract<15:8>(v3873)
  t799 = extract<31:0>((0x20 + v4129))
  t800 = (v4131 & 0xffffff)
  t801 = (v4136 - v2816)
  t802 = (extract<31:0>(v2857) + zext<?>(v4146))
  t803 = (v4152 & 0xffffff)
  t804 = (v4177 - v2867)
  t805 = (extract<15:0>(v4193) + zext<?>(v4187))
  t806 = zext<?>(v4203)
  t807 = extract<63:56>(v4223)
  t808 = extract<55:48>(v4223)
  t809 = extract<47:40>(v4223)
  t810 = extract<39:32>(v4223)
  t811 = extract<31:24>(v4223)
  t812 = extract<23:16>(v4223)
  t813 = extract<15:8>(v4223)
  t814 = (((((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))) & extract<7:0>(v3780)) ^ (((v4095 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3748) & extract<7:0>(v3780)) ^ extract<7:0>(v3748)))))
  t815 = zext<?>(v4241)
  t816 = extract<63:56>(v4243)
  t817 = extract<55:48>(v4243)
  t818 = extract<47:40>(v4243)
  t819 = extract<39:32>(v4243)
  t820 = extract<31:24>(v4242)
  t821 = extract<23:16>(v4242)
  t822 = extract<15:8>(v4242)
  t823 = extract<63:56>(v4302)
  t824 = extract<55:48>(v4302)
  t825 = extract<47:40>(v4302)
  t826 = extract<39:32>(v4302)
  t827 = extract<31:24>(v4302)
  t828 = extract<23:16>(v4302)
  t829 = extract<15:8>(v4302)
  t830 = extract<63:56>(v4321)
  t831 = extract<55:48>(v4321)
  t832 = extract<47:40>(v4321)
  t833 = extract<39:32>(v4321)
  t834 = extract<31:24>(v4321)
  t835 = extract<23:16>(v4321)
  t836 = extract<15:8>(v4321)
  t837 = extract<63:56>(v4353)
  t838 = extract<55:48>(v4353)
  t839 = extract<47:40>(v4353)
  t840 = extract<39:32>(v4353)
  t841 = extract<31:24>(v4353)
  t842 = extract<23:16>(v4353)
  t843 = extract<15:8>(v4353)
  t844 = extract<63:56>(v4366)
  t845 = extract<55:48>(v4366)
  t846 = extract<47:40>(v4366)
  t847 = extract<39:32>(v4366)
  t848 = extract<31:24>(v4366)
  t849 = extract<23:16>(v4366)
  t850 = extract<15:8>(v4366)
  t851 = extract<63:56>(v4392)
  t852 = extract<55:48>(v4392)
  t853 = extract<47:40>(v4392)
  t854 = extract<39:32>(v4392)
  t855 = extract<31:24>(v4392)
  t856 = extract<23:16>(v4392)
  t857 = extract<15:8>(v4392)
  t858 = extract<63:56>(v4413)
  t859 = extract<55:48>(v4413)
  t860 = extract<47:40>(v4413)
  t861 = extract<39:32>(v4413)
  t862 = extract<31:24>(v4413)
  t863 = extract<23:16>(v4413)
  t864 = extract<15:8>(v4413)
  t865 = extract<63:56>(v4432)
  t866 = extract<55:48>(v4432)
  t867 = extract<47:40>(v4432)
  t868 = extract<39:32>(v4432)
  t869 = extract<31:24>(v4432)
  t870 = extract<23:16>(v4432)
  t871 = extract<15:8>(v4432)
  t872 = extract<63:56>(v4492)
  t873 = extract<55:48>(v4492)
  t874 = extract<47:40>(v4492)
  t875 = extract<39:32>(v4492)
  t876 = extract<31:24>(v4492)
  t877 = extract<23:16>(v4492)
  t878 = extract<15:8>(v4492)
  t879 = extract<63:56>(v4542)
  t880 = extract<55:48>(v4542)
  t881 = extract<47:40>(v4542)
  t882 = extract<39:32>(v4542)
  t883 = extract<31:24>(v4542)
  t884 = extract<23:16>(v4542)
  t885 = extract<15:8>(v4542)
  t886 = extract<31:0>(v4536)
  t887 = (v4562 & 0xffffff)
  t888 = extract<31:24>(v4567)
  t889 = extract<23:16>(v4567)
  t890 = extract<15:8>(v4567)
  t891 = -(v4582)
  t892 = (v4585 & 0xffffff)
  t893 = -(extract<31:0>(v4536))
  t894 = (v4604 & 0xffffff)
  t895 = (v4594 - v4613)
  t896 = extract<31:0>(v4638)
  t897 = (v4662 & 0xffffff)
  t898 = (extract<31:0>(v4679) & extract<31:0>(v4638))
  t899 = extract<31:0>(v4702)
  t900 = (v4709 & 0xffffff)
  t901 = extract<31:24>(v4712)
  t902 = extract<23:16>(v4712)
  t903 = extract<15:8>(v4712)
  t904 = extract<31:0>((v4702 + v4741))
  t905 = -(v4743)
  t906 = (v4746 + extract<31:0>(v4638))
  t907 = (v4764 & 0xffffff)
  t908 = (v4755 & 0xffffff)
  t909 = (v4773 - v4783)
  t910 = (extract<31:0>(v4806) | v4681)
  t911 = (extract<31:0>(v4839) & extract<31:0>(v4741))
  t912 = (v4841 | extract<31:0>(v4837))
  t913 = (v4849 + extract<31:0>(v4549))
  t914 = -(v4857)
  t915 = (v4866 + v4808)
  t916 = (v4875 & 0xffff)
  t917 = (v4923 >> 0xf)
  t918 = extract<63:56>(v4950)
  t919 = extract<55:48>(v4950)
  t920 = extract<47:40>(v4950)
  t921 = extract<39:32>(v4950)
  t922 = extract<31:24>(v4950)
  t923 = extract<23:16>(v4950)
  t924 = extract<15:8>(v4950)
  t925 = extract<31:0>(v4950)
  t926 = (((((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))) & extract<7:0>(v4950)) ^ (((v5263 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4931) & extract<7:0>(v4950)) ^ extract<7:0>(v4931)))))
  t927 = zext<?>(v5326)
  t928 = extract<63:56>(v5328)
  t929 = extract<55:48>(v5328)
  t930 = extract<47:40>(v5328)
  t931 = extract<39:32>(v5328)
  t932 = extract<31:24>(v5327)
  t933 = extract<23:16>(v5327)
  t934 = extract<15:8>(v5327)
  t935 = (v5571 & 0xffffff)
  t936 = (v5672 & 0xffffff)
  t937 = extract<31:0>(v4542)
  t938 = extract<31:0>(v5811)
  t939 = (0xffff & v5785)
  t940 = (v5839 >> 0xf)
  t941 = (((extract<7:0>(v5811) ^ (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872))))) & extract<7:0>(v5811)) ^ (((v6168 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5811) ^ extract<7:0>(v5872)) & extract<7:0>(v5811)) ^ extract<7:0>(v5872)))))
  t942 = zext<?>(v6475)
  t943 = extract<63:56>(v6477)
  t944 = extract<55:48>(v6477)
  t945 = extract<47:40>(v6477)
  t946 = extract<39:32>(v6477)
  t947 = extract<31:24>(v6476)
  t948 = extract<23:16>(v6476)
  t949 = extract<15:8>(v6476)
  t950 = extract<63:56>(v6575)
  t951 = extract<55:48>(v6575)
  t952 = extract<47:40>(v6575)
  t953 = extract<39:32>(v6575)
  t954 = extract<31:24>(v6575)
  t955 = extract<23:16>(v6575)
  t956 = extract<15:8>(v6575)
  t957 = (extract<31:0>(v6522) & v6476)
  t958 = extract<63:56>(v6594)
  t959 = extract<55:48>(v6594)
  t960 = extract<47:40>(v6594)
  t961 = extract<39:32>(v6594)
  t962 = extract<31:24>(v6593)
  t963 = extract<23:16>(v6593)
  t964 = extract<15:8>(v6593)
  t965 = extract<63:56>(v6642)
  t966 = extract<55:48>(v6642)
  t967 = extract<47:40>(v6642)
  t968 = extract<39:32>(v6642)
  t969 = extract<31:24>(v6642)
  t970 = extract<23:16>(v6642)
  t971 = extract<15:8>(v6642)
  t972 = extract<63:56>(v7157)
  t973 = extract<55:48>(v7157)
  t974 = extract<47:40>(v7157)
  t975 = extract<39:32>(v7157)
  t976 = extract<31:24>(v7157)
  t977 = extract<23:16>(v7157)
  t978 = extract<15:8>(v7157)
  t979 = (v6475 ^ 0x1)
  t980 = zext<?>(v7198)
  t981 = extract<63:56>(v7180)
  t982 = extract<55:48>(v7180)
  t983 = extract<47:40>(v7180)
  t984 = extract<39:32>(v7180)
  t985 = extract<31:24>(v7180)
  t986 = extract<23:16>(v7180)
  t987 = extract<15:8>(v7180)
  t988 = extract<31:0>(v7341)
  t989 = ~(v4241)
  t990 = zext<?>(v7354)
  t991 = (v7355 & extract<31:0>(v7341))
  t992 = extract<63:56>(v7449)
  t993 = extract<55:48>(v7449)
  t994 = extract<47:40>(v7449)
  t995 = extract<39:32>(v7449)
  t996 = extract<31:24>(v7449)
  t997 = extract<23:16>(v7449)
  t998 = extract<15:8>(v7449)
  t999 = extract<63:56>(v7611)
  t1000 = extract<55:48>(v7611)
  t1001 = extract<47:40>(v7611)
  t1002 = extract<39:32>(v7611)
  t1003 = extract<31:24>(v7611)
  t1004 = extract<23:16>(v7611)
  t1005 = extract<15:8>(v7611)
  t1006 = extract<31:0>(v7630)
  t1007 = (v7632 & 0xffffff)
  t1008 = extract<31:0>((0x10 + v7630))
  t1009 = (v7645 & 0xffffff)
  t1010 = extract<31:0>(v7658)
  t1011 = (v7665 & 0xffffff)
  t1012 = extract<31:24>(v7668)
  t1013 = extract<23:16>(v7668)
  t1014 = extract<15:8>(v7668)
  t1015 = (v7648 - v7637)
  t1016 = (v7695 + zext<?>(v7689))
  t1017 = (v7698 & 0xffffff)
  t1018 = (v7723 - v7668)
  t1019 = extract<31:0>(v7733)
  t1020 = (extract<15:0>(v7733) + zext<?>(v7742))
  t1021 = zext<?>(v7759)
  t1022 = extract<63:56>(v7922)
  t1023 = extract<55:48>(v7922)
  t1024 = extract<47:40>(v7922)
  t1025 = extract<39:32>(v7922)
  t1026 = extract<31:24>(v7922)
  t1027 = extract<23:16>(v7922)
  t1028 = extract<15:8>(v7922)
  t1029 = extract<31:0>((v7906 + v7630))
  t1030 = extract<63:56>(v7942)
  t1031 = extract<55:48>(v7942)
  t1032 = extract<47:40>(v7942)
  t1033 = extract<39:32>(v7942)
  t1034 = extract<31:24>(v7942)
  t1035 = extract<23:16>(v7942)
  t1036 = extract<15:8>(v7942)
  t1037 = extract<63:56>(v7963)
  t1038 = extract<55:48>(v7963)
  t1039 = extract<47:40>(v7963)
  t1040 = extract<39:32>(v7963)
  t1041 = extract<31:24>(v7963)
  t1042 = extract<23:16>(v7963)
  t1043 = extract<15:8>(v7963)
  t1044 = (v7937 & 0xffffff)
  t1045 = (v7637 - v7996)
  t1046 = (extract<31:0>(v8006) + extract<31:0>(v8028))
  t1047 = (extract<31:0>(v7658) + v8047)
  t1048 = (0xffffff & v8056)
  t1049 = (extract<31:0>(v8087) + extract<31:0>(v7733))
  t1050 = (v7668 - v8065)
  t1051 = extract<63:56>(v8120)
  t1052 = extract<55:48>(v8120)
  t1053 = extract<47:40>(v8120)
  t1054 = extract<39:32>(v8120)
  t1055 = extract<31:24>(v8120)
  t1056 = extract<23:16>(v8120)
  t1057 = extract<15:8>(v8120)
  t1058 = extract<63:56>(v7298)
  t1059 = extract<55:48>(v7298)
  t1060 = extract<47:40>(v7298)
  t1061 = extract<39:32>(v7298)
  t1062 = extract<31:24>(v7298)
  t1063 = extract<23:16>(v7298)
  t1064 = extract<15:8>(v7298)
  t1065 = extract<63:56>(v8144)
  t1066 = extract<55:48>(v8144)
  t1067 = extract<47:40>(v8144)
  t1068 = extract<39:32>(v8144)
  t1069 = extract<31:24>(v8144)
  t1070 = extract<23:16>(v8144)
  t1071 = extract<15:8>(v8144)
  t1072 = extract<63:56>(v8157)
  t1073 = extract<55:48>(v8157)
  t1074 = extract<47:40>(v8157)
  t1075 = extract<39:32>(v8157)
  t1076 = extract<31:24>(v8157)
  t1077 = extract<23:16>(v8157)
  t1078 = extract<15:8>(v8157)
  t1079 = (v8047 & 0xffffff)
  t1080 = (extract<31:0>(v8186) & extract<31:0>(v8028))
  t1081 = (v8188 | extract<31:0>(v8170))
  t1082 = (v8196 + v8094)
  t1083 = (((v7339 == 0) ? 0x1 : 0x0) | v4241)
  t1084 = zext<?>(v8305)
  t1085 = extract<63:56>(v8317)
  t1086 = extract<55:48>(v8317)
  t1087 = extract<47:40>(v8317)
  t1088 = extract<39:32>(v8317)
  t1089 = extract<31:24>(v8317)
  t1090 = extract<23:16>(v8317)
  t1091 = extract<15:8>(v8317)
  t1092 = extract<63:56>(v8386)
  t1093 = extract<55:48>(v8386)
  t1094 = extract<47:40>(v8386)
  t1095 = extract<39:32>(v8386)
  t1096 = extract<31:24>(v8386)
  t1097 = extract<23:16>(v8386)
  t1098 = extract<15:8>(v8386)
  t1099 = extract<63:56>(v8419)
  t1100 = extract<55:48>(v8419)
  t1101 = extract<47:40>(v8419)
  t1102 = extract<39:32>(v8419)
  t1103 = extract<31:24>(v8419)
  t1104 = extract<23:16>(v8419)
  t1105 = extract<15:8>(v8419)
  t1106 = extract<63:56>(v8563)
  t1107 = extract<55:48>(v8563)
  t1108 = extract<47:40>(v8563)
  t1109 = extract<39:32>(v8563)
  t1110 = extract<31:24>(v8563)
  t1111 = extract<23:16>(v8563)
  t1112 = extract<15:8>(v8563)
  t1113 = extract<63:56>(v8604)
  t1114 = extract<55:48>(v8604)
  t1115 = extract<47:40>(v8604)
  t1116 = extract<39:32>(v8604)
  t1117 = extract<31:24>(v8604)
  t1118 = extract<23:16>(v8604)
  t1119 = extract<15:8>(v8604)
  t1120 = extract<63:56>(v8743)
  t1121 = extract<55:48>(v8743)
  t1122 = extract<47:40>(v8743)
  t1123 = extract<39:32>(v8743)
  t1124 = extract<31:24>(v8743)
  t1125 = extract<23:16>(v8743)
  t1126 = extract<15:8>(v8743)
  t1127 = extract<63:56>(v8810)
  t1128 = extract<55:48>(v8810)
  t1129 = extract<47:40>(v8810)
  t1130 = extract<39:32>(v8810)
  t1131 = extract<31:24>(v8810)
  t1132 = extract<23:16>(v8810)
  t1133 = extract<15:8>(v8810)
  t1134 = extract<63:56>(v8968)
  t1135 = extract<55:48>(v8968)
  t1136 = extract<47:40>(v8968)
  t1137 = extract<39:32>(v8968)
  t1138 = extract<31:24>(v8968)
  t1139 = extract<23:16>(v8968)
  t1140 = extract<15:8>(v8968)
  t1141 = extract<63:56>(v9095)
  t1142 = extract<55:48>(v9095)
  t1143 = extract<47:40>(v9095)
  t1144 = extract<39:32>(v9095)
  t1145 = extract<31:24>(v9095)
  t1146 = extract<23:16>(v9095)
  t1147 = extract<15:8>(v9095)
  t1148 = extract<63:56>(v9099)
  t1149 = extract<55:48>(v9099)
  t1150 = extract<47:40>(v9099)
  t1151 = extract<39:32>(v9099)
  t1152 = extract<31:24>(v9099)
  t1153 = extract<23:16>(v9099)
  t1154 = extract<15:8>(v9099)
  t1155 = extract<63:56>(v9119)
  t1156 = extract<55:48>(v9119)
  t1157 = extract<47:40>(v9119)
  t1158 = extract<39:32>(v9119)
  t1159 = extract<31:24>(v9119)
  t1160 = extract<23:16>(v9119)
  t1161 = extract<15:8>(v9119)
  t1162 = extract<63:56>(v9115)
  t1163 = extract<55:48>(v9115)
  t1164 = extract<47:40>(v9115)
  t1165 = extract<39:32>(v9115)
  t1166 = extract<31:24>(v9115)
  t1167 = extract<23:16>(v9115)
  t1168 = extract<15:8>(v9115)
  t1169 = extract<63:56>(v9073)
  t1170 = extract<55:48>(v9073)
  t1171 = extract<47:40>(v9073)
  t1172 = extract<39:32>(v9073)
  t1173 = extract<31:24>(v9073)
  t1174 = extract<23:16>(v9073)
  t1175 = extract<15:8>(v9073)
  t1176 = extract<63:56>(v9129)
  t1177 = extract<55:48>(v9129)
  t1178 = extract<47:40>(v9129)
  t1179 = extract<39:32>(v9129)
  t1180 = extract<31:24>(v9129)
  t1181 = extract<23:16>(v9129)
  t1182 = extract<15:8>(v9129)
  t1183 = extract<63:56>(v9107)
  t1184 = extract<55:48>(v9107)
  t1185 = extract<47:40>(v9107)
  t1186 = extract<39:32>(v9107)
  t1187 = extract<31:24>(v9107)
  t1188 = extract<23:16>(v9107)
  t1189 = extract<15:8>(v9107)
  t1190 = extract<63:56>(v9255)
  t1191 = extract<55:48>(v9255)
  t1192 = extract<47:40>(v9255)
  t1193 = extract<39:32>(v9255)
  t1194 = extract<31:24>(v9255)
  t1195 = extract<23:16>(v9255)
  t1196 = extract<15:8>(v9255)
  t1197 = extract<63:56>(v9257)
  t1198 = extract<55:48>(v9257)
  t1199 = extract<47:40>(v9257)
  t1200 = extract<39:32>(v9257)
  t1201 = extract<31:24>(v9257)
  t1202 = extract<23:16>(v9257)
  t1203 = extract<15:8>(v9257)
  t1204 = extract<31:0>(v9397)
  t1205 = -(v9444)
  t1206 = extract<63:56>(v9101)
  t1207 = extract<55:48>(v9101)
  t1208 = extract<47:40>(v9101)
  t1209 = extract<39:32>(v9101)
  t1210 = extract<31:24>(v9101)
  t1211 = extract<23:16>(v9101)
  t1212 = extract<15:8>(v9101)
  t1213 = extract<7:0>(v9525)
  t1214 = (0x2 * extract<7:0>(v9525))
  t1215 = (0x3 * extract<7:0>(v9525))
  t1216 = (0x4 * extract<7:0>(v9525))
  t1217 = (0x5 * extract<7:0>(v9525))
  t1218 = (0x6 * extract<7:0>(v9525))
  t1219 = (0x7 * extract<7:0>(v9525))
  t1220 = (0x8 * extract<7:0>(v9525))
  t1221 = (0x9 * extract<7:0>(v9525))
  t1222 = (0xa * extract<7:0>(v9525))
  t1223 = (0xb * extract<7:0>(v9525))
  t1224 = (0xc * extract<7:0>(v9525))
  t1225 = (0xd * extract<7:0>(v9525))
  t1226 = (0xe * extract<7:0>(v9525))
  t1227 = (0xf * extract<7:0>(v9525))
  t1228 = (0x10 * extract<7:0>(v9525))
  t1229 = (0x11 * extract<7:0>(v9525))
  t1230 = (0x12 * extract<7:0>(v9525))
  t1231 = (0x13 * extract<7:0>(v9525))
  t1232 = (0x14 * extract<7:0>(v9525))
  t1233 = (0x15 * extract<7:0>(v9525))
  t1234 = (0x16 * extract<7:0>(v9525))
  t1235 = (0x17 * extract<7:0>(v9525))
  t1236 = (0x18 * extract<7:0>(v9525))
  t1237 = (0x19 * extract<7:0>(v9525))
  t1238 = (0x1a * extract<7:0>(v9525))
  t1239 = (0x1b * extract<7:0>(v9525))
  t1240 = (0x1c * extract<7:0>(v9525))
  t1241 = (0x1d * extract<7:0>(v9525))
  t1242 = (0x1e * extract<7:0>(v9525))
  t1243 = (0x1f * extract<7:0>(v9525))
  t1244 = (0x20 * extract<7:0>(v9525))
  t1245 = (0x21 * extract<7:0>(v9525))
  t1246 = (0x22 * extract<7:0>(v9525))
  t1247 = (0x23 * extract<7:0>(v9525))
  t1248 = (0x24 * extract<7:0>(v9525))
  t1249 = (0x25 * extract<7:0>(v9525))
  t1250 = (0x26 * extract<7:0>(v9525))
  t1251 = (0x27 * extract<7:0>(v9525))
  t1252 = (0x28 * extract<7:0>(v9525))
  t1253 = (0x29 * extract<7:0>(v9525))
  t1254 = (0x2a * extract<7:0>(v9525))
  t1255 = (0x2b * extract<7:0>(v9525))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181478c09: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811358b5: mov rbp, rsp
    rbp = v2770;

    // 0x1811358bf: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1811358d1: imul rax, rsi
    rax = t1;

    // 0x1811358e1: mov edx, eax
    rdx = t2;

    // 0x1811358e3: and edx, ecx
    rdx = t3;

    // 0x1811358e8: lea edi, [rax - 8]
    rdi = t4;

    // 0x1811358eb: and edi, ecx
    rdi = t5;

    // 0x1811358ed: mov r9, rax
    r9 = v2796;

    // 0x1811358f0: mov r14, rax
    r14 = v2796;

    // 0x1811358f7: shr r9, 0x18
    r9 = t6;

    // 0x1811358fb: mov eax, r9d
    rax = t7;

    // 0x1811358fe: and eax, ecx
    rax = t8;

    // 0x18113590b: setb al
    rax = t9;

    // 0x18113590e: lea ecx, [rax + r9]
    rcx = t10;

    // 0x181135912: lea edx, [rax + r9]
    rdx = t11;

    // 0x181135916: dec edx
    rdx = t12;

    // 0x181135918: mov r8, rdx
    r8 = v2906;

    // 0x18113591b: shl r8, 0x18
    r8 = t13;

    // 0x18113591f: or rdi, r8
    rdi = t14;

    // 0x181135922: shr r14, 0x30
    r14 = t15;

    // 0x181135932: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18113593e: sete bl
    rbx = t16;

    // 0x181135941: and ebx, eax
    rbx = t17;

    // 0x181135943: not edx
    rdx = t18;

    // 0x18113594d: setne al
    rax = t19;

    // 0x181135950: or eax, ebx
    rax = t20;

    // 0x181135952: add eax, r14d
    rax = t21;

    // 0x181135955: dec eax
    rax = t22;

    // 0x181135957: shl rax, 0x30
    rax = t23;

    // 0x181135965: and rdi, rcx
    rdi = t24;

    // 0x181135968: or rdi, rax
    rdi = t25;

    // 0x18113597a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181135985: mov r15, rdx
    r15 = v3070;

    // 0x181135996: mov rdx, rcx
    rdx = v3068;

    // 0x181135999: mov r8, rcx
    r8 = v3068;

    // 0x18113599c: xor rdx, rax
    rdx = t26;

    // 0x18113599f: imul rdx, rax
    rdx = t27;

    // 0x1811359a3: mov rcx, rdx
    rcx = v3098;

    // 0x1811359a6: shr rcx, 0x3c
    rcx = t28;

    // 0x1811359aa: mov r10, rdx
    r10 = v3098;

    // 0x1811359ad: shr r10, 0x20
    r10 = t29;

    // 0x1811359b1: shr r10, cl
    r10 = t30;

    // 0x1811359b4: xor r10, rdx
    r10 = t31;

    // 0x1811359b7: imul r10, rax
    r10 = t32;

    // 0x1811359bb: mov r11, r10
    r11 = v3134;

    // 0x1811359c8: mov rdx, r8
    rdx = v3089;

    // 0x1811359cb: mov r10, r8
    r10 = v3089;

    // 0x1811359ce: xor rdx, rax
    rdx = t33;

    // 0x1811359d1: imul rdx, rax
    rdx = t34;

    // 0x1811359d5: mov rcx, rdx
    rcx = v3153;

    // 0x1811359d8: shr rcx, 0x3c
    rcx = t35;

    // 0x1811359dc: mov r8, rdx
    r8 = v3153;

    // 0x1811359df: shr r8, 0x20
    r8 = t36;

    // 0x1811359e3: shr r8, cl
    r8 = t37;

    // 0x1811359e6: xor r8, rdx
    r8 = t38;

    // 0x1811359e9: imul r8, rax
    r8 = t39;

    // 0x1811359ed: xor r8, r11
    r8 = t40;

    // 0x1811359fa: xor rax, r8
    rax = t41;

    // 0x1811359fd: mov rbx, rax
    rbx = v3202;

    // 0x181135a11: mov rdx, r10
    rdx = v3144;

    // 0x181135a18: xor rdx, rax
    rdx = t42;

    // 0x181135a1b: imul rdx, rax
    rdx = t43;

    // 0x181135a1f: mov rcx, rdx
    rcx = v3244;

    // 0x181135a22: shr rcx, 0x3c
    rcx = t44;

    // 0x181135a26: mov r8, rdx
    r8 = v3244;

    // 0x181135a29: shr r8, 0x20
    r8 = t45;

    // 0x181135a2d: shr r8, cl
    r8 = t46;

    // 0x181135a30: xor r8, rdx
    r8 = t47;

    // 0x181135a33: imul r8, rax
    r8 = t48;

    // 0x181135a37: xor r8, r11
    r8 = t49;

    // 0x181135a48: xor rcx, r8
    rcx = t50;

    // 0x181135a59: sub r14, rdi
    r14 = t51;

    // 0x181135a5c: imul r14, r15
    r14 = v3324;

    // 0x181135a6a: imul rsi, rax
    rsi = t52;

    // 0x181135a74: or rcx, rbx
    rcx = t53;

    // 0x181135a77: sete dl
    rdx = t54;

    // 0x181135a84: xor r10, r8
    r10 = t55;

    // 0x181135a87: imul r10, r8
    r10 = t56;

    // 0x181135a8b: mov rcx, r10
    rcx = v3378;

    // 0x181135a8e: shr rcx, 0x3c
    rcx = t57;

    // 0x181135a92: mov rbx, r10
    rbx = v3378;

    // 0x181135a95: shr rbx, 0x20
    rbx = t58;

    // 0x181135a99: shr rbx, cl
    rbx = t59;

    // 0x181135a9c: xor rbx, r10
    rbx = t60;

    // 0x181135a9f: imul rbx, r8
    rbx = t61;

    // 0x181135aa3: xor rbx, r11
    rbx = t62;

    // 0x181135ab0: xor rax, rbx
    rax = t63;

    // 0x181135abf: sete al
    rax = t64;

    // 0x181135ac2: and eax, edx
    rax = t65;

    // 0x181135ac8: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181135ae5: mov rcx, rdx
    rcx = v3483;

    // 0x181135aec: mov r11, qword ptr [r12 + 0xc8]
    r11 = v2051;

    // 0x181135afe: mov rax, r11
    rax = v3496;

    // 0x181135b08: imul rax, r8
    rax = t66;

    // 0x181135b0c: mov r10, rax
    r10 = v3513;

    // 0x181135b0f: shr r10, 0x30
    r10 = t67;

    // 0x181135b13: add r10d, ecx
    r10 = t68;

    // 0x181135b16: mov rbx, rax
    rbx = v3513;

    // 0x181135b20: shr rbx, 0x18
    rbx = t69;

    // 0x181135b24: mov rcx, rdx
    rcx = v3483;

    // 0x181135b3d: lea esi, [rax + rdx]
    rsi = t70;

    // 0x181135b40: and esi, r13d
    rsi = t71;

    // 0x181135b4e: seta r13b
    r13 = t72;

    // 0x181135b52: add ebx, r13d
    rbx = t73;

    // 0x181135b55: add ecx, ebx
    rcx = t73;

    // 0x181135b57: mov r15d, ecx
    r15 = t73;

    // 0x181135b5a: and r15d, eax
    r15 = t74;

    // 0x181135b62: seta al
    rax = t75;

    // 0x181135b6e: sete r8b
    r8 = t76;

    // 0x181135b72: and r8d, r13d
    r8 = t77;

    // 0x181135b75: or r8d, eax
    r8 = t78;

    // 0x181135b78: add r8d, r10d
    r8 = t79;

    // 0x181135b7b: shl rcx, 0x18
    rcx = t80;

    // 0x181135b7f: or rsi, rcx
    rsi = t81;

    // 0x181135b82: mov r13d, r8d
    r13 = t79;

    // 0x181135b85: shl r8, 0x30
    r8 = t82;

    // 0x181135b93: and rsi, rax
    rsi = t83;

    // 0x181135b96: or rsi, r8
    rsi = t84;

    // 0x181135b9e: and r13d, eax
    r13 = t85;

    // 0x181135ba1: shr r13d, 0xf
    r13 = t86;

    // 0x181135bb3: imul r8, r11
    r8 = t87;

    // 0x181135bbe: shr r8, 0x3f
    r8 = t88;

    // 0x181135bc2: xor r8d, edx
    r8 = t89;

    // 0x181135bc7: xor bl, r13b
    rbx = t90;

    // 0x181135bd4: mov r15, rsi
    r15 = v3731;

    // 0x181135bd7: xor r15, rax
    r15 = t91;

    // 0x181135bda: imul r15, rax
    r15 = t92;

    // 0x181135bde: mov rcx, r15
    rcx = v3815;

    // 0x181135be1: shr rcx, 0x3c
    rcx = t93;

    // 0x181135be5: mov r10, r15
    r10 = v3815;

    // 0x181135be8: shr r10, 0x20
    r10 = t94;

    // 0x181135bec: shr r10, cl
    r10 = t95;

    // 0x181135bef: and bl, r8b
    rbx = t96;

    // 0x181135bf2: xor bl, r13b
    rbx = t97;

    // 0x181135bf5: xor r10, r15
    r10 = t98;

    // 0x181135bf8: imul r10, rax
    r10 = t99;

    // 0x181135c06: mov r15, rsi
    r15 = v3731;

    // 0x181135c09: mov r11, rsi
    r11 = v3731;

    // 0x181135c0c: xor r15, rax
    r15 = t100;

    // 0x181135c0f: imul r15, rax
    r15 = t101;

    // 0x181135c13: mov rcx, r15
    rcx = v3882;

    // 0x181135c16: shr rcx, 0x3c
    rcx = t102;

    // 0x181135c1a: mov r13, r15
    r13 = v3882;

    // 0x181135c1d: shr r13, 0x20
    r13 = t103;

    // 0x181135c21: shr r13, cl
    r13 = t104;

    // 0x181135c24: xor r13, r15
    r13 = t105;

    // 0x181135c27: imul r13, rax
    r13 = t106;

    // 0x181135c2b: xor r13, r10
    r13 = t107;

    // 0x181135c38: mov rax, r11
    rax = v3873;

    // 0x181135c3f: xor rax, rsi
    rax = t108;

    // 0x181135c42: imul rax, rsi
    rax = t109;

    // 0x181135c46: mov rcx, rax
    rcx = v3951;

    // 0x181135c49: shr rcx, 0x3c
    rcx = t110;

    // 0x181135c4d: mov r15, rax
    r15 = v3951;

    // 0x181135c50: shr r15, 0x20
    r15 = t111;

    // 0x181135c54: shr r15, cl
    r15 = t112;

    // 0x181135c61: xor rcx, r13
    rcx = t113;

    // 0x181135c64: xor r15, rax
    r15 = t114;

    // 0x181135c67: imul r15, rsi
    r15 = t115;

    // 0x181135c6b: xor r15, r10
    r15 = t116;

    // 0x181135c78: xor rax, r15
    rax = t117;

    // 0x181135c7b: or rax, rcx
    rax = t118;

    // 0x181135c88: mov r15, r11
    r15 = v3873;

    // 0x181135c8b: xor r15, rsi
    r15 = t119;

    // 0x181135c8e: imul r15, rsi
    r15 = t120;

    // 0x181135c92: mov rcx, r15
    rcx = v4034;

    // 0x181135c95: shr rcx, 0x3c
    rcx = t121;

    // 0x181135c99: mov r13, r15
    r13 = v4034;

    // 0x181135c9c: shr r13, 0x20
    r13 = t122;

    // 0x181135ca0: shr r13, cl
    r13 = t123;

    // 0x181135ca3: xor r13, r15
    r13 = t124;

    // 0x181135ca6: imul r13, rsi
    r13 = t125;

    // 0x181135caa: xor r13, r10
    r13 = t126;

    // 0x181135cb7: xor rcx, r13
    rcx = t127;

    // 0x181135cba: or rcx, rax
    rcx = t128;

    // 0x181135cbd: not bl
    rbx = t129;

    // 0x181135cbf: setne al
    rax = t130;

    // 0x181135cc2: and al, bl
    rax = t131;

    // 0x181135cc4: xor dl, al
    rdx = t132;

    // 0x181135cc6: and dl, r8b
    rdx = t133;

    // 0x181135cc9: xor dl, al
    rdx = t134;

    // 0x181135ccb: mov rax, qword ptr [rbp - 0x10]
    rax = v2796;

    // 0x181135ccf: lea ecx, [rax + 0x20]
    rcx = t135;

    // 0x181135cd7: and ecx, esi
    rcx = t136;

    // 0x181135cdc: adc r9d, 0
    r9 = t137;

    // 0x181135ce0: mov eax, r9d
    rax = t137;

    // 0x181135ce3: shl r9, 0x18
    r9 = t138;

    // 0x181135ce7: or rcx, r9
    rcx = t139;

    // 0x181135cea: and eax, esi
    rax = t140;

    // 0x181135cef: mov rax, qword ptr [rbp - 0x48]
    rax = v2929;

    // 0x181135cf3: adc ax, 0
    rax = t141;

    // 0x181135cf7: movzx eax, ax
    rax = t142;

    // 0x181135cfa: shl rax, 0x30
    rax = t143;

    // 0x181135d08: and rcx, r9
    rcx = t144;

    // 0x181135d0b: or rcx, rax
    rcx = t145;

    // 0x181135d15: movzx edx, dl
    rdx = t146;

    // 0x181135d1c: mov r8, qword ptr [rbp - 0x28]
    r8 = v3338;

    // 0x181135d20: add rcx, r8
    rcx = t147;

    // 0x181135d23: mov rax, qword ptr [rbp - 0x30]
    rax = v3450;

    // 0x181135d27: imul rcx, rax
    rcx = t148;

    // 0x181135d2b: mov rsi, r8
    rsi = v4256;

    // 0x181135d2e: mov r10, r8
    r10 = v4256;

    // 0x181135d31: sub rsi, rcx
    rsi = t149;

    // 0x181135d34: add rsi, qword ptr [r12 + 0xf8]
    rsi = t150;

    // 0x181135d3c: imul rsi, rdx
    rsi = t151;

    // 0x181135d4a: imul rdx, rax
    rdx = t152;

    // 0x181135d4e: add rdx, qword ptr [r12 + 0x50]
    rdx = t153;

    // 0x181135d5a: add rsi, rcx
    rsi = t154;

    // 0x181135d64: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181135d6f: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x181135d7b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181135d87: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181135d93: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181135da2: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181135daa: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181135db6: mov rcx, r10
    rcx = v4274;

    // 0x181135db9: sub rcx, rsi
    rcx = t155;

    // 0x181135dc3: add rax, rcx
    rax = t156;

    // 0x181135df0: add rdx, rcx
    rdx = t157;

    // 0x181135e01: add r15, r10
    r15 = t158;

    // 0x181135e04: mov rdx, rdi
    rdx = v4409;

    // 0x181135e07: mov rcx, rdi
    rcx = v4409;

    // 0x181135e1c: imul r14, r8
    r14 = t159;

    // 0x181135e20: mov rax, r14
    rax = v4536;

    // 0x181135e23: shr rax, 0x30
    rax = t160;

    // 0x181135e27: mov r13, rax
    r13 = v4542;

    // 0x181135e2e: mov esi, r14d
    rsi = t161;

    // 0x181135e36: and esi, eax
    rsi = t162;

    // 0x181135e3b: mov edi, r14d
    rdi = t163;

    // 0x181135e3e: neg edi
    rdi = t164;

    // 0x181135e40: and edi, eax
    rdi = t165;

    // 0x181135e45: sub r10d, r14d
    r10 = t166;

    // 0x181135e48: and r10d, eax
    r10 = t167;

    // 0x181135e56: seta sil
    rsi = t168;

    // 0x181135e5a: mov rax, rdx
    rax = v4521;

    // 0x181135e5d: mov r11, rdx
    r11 = v4521;

    // 0x181135e6b: lea ebx, [rsi + rax]
    rbx = t169;

    // 0x181135e76: sete dl
    rdx = t170;

    // 0x181135e79: and edx, esi
    rdx = t171;

    // 0x181135e82: mov r12, r14
    r12 = v4536;

    // 0x181135e85: shr r12, 0x18
    r12 = t172;

    // 0x181135e89: mov ebx, r12d
    rbx = t173;

    // 0x181135e8c: and ebx, r8d
    rbx = t174;

    // 0x181135e96: setne bl
    rbx = t175;

    // 0x181135e99: lea edi, [r12 + rbx]
    rdi = t176;

    // 0x181135e9d: sub eax, edi
    rax = t177;

    // 0x181135e9f: add eax, esi
    rax = t178;

    // 0x181135ea1: neg edi
    rdi = t179;

    // 0x181135ea3: and edi, r8d
    rdi = t180;

    // 0x181135ea6: mov esi, eax
    rsi = t178;

    // 0x181135ea8: and esi, r8d
    rsi = t181;

    // 0x181135eb0: seta r8b
    r8 = t182;

    // 0x181135eb4: or r8d, edx
    r8 = t183;

    // 0x181135ebd: setne dl
    rdx = t184;

    // 0x181135ec0: sete sil
    rsi = t185;

    // 0x181135ec4: and esi, ebx
    rsi = t186;

    // 0x181135ec6: or esi, edx
    rsi = t187;

    // 0x181135ec8: add esi, r13d
    rsi = t188;

    // 0x181135ecb: sub ecx, esi
    rcx = t189;

    // 0x181135ecd: add ecx, r8d
    rcx = t190;

    // 0x181135ed0: shl rax, 0x18
    rax = t191;

    // 0x181135ed4: or r10, rax
    r10 = t192;

    // 0x181135ed7: mov eax, ecx
    rax = t190;

    // 0x181135ed9: shl rcx, 0x30
    rcx = t193;

    // 0x181135edd: and r10, r9
    r10 = t194;

    // 0x181135ee0: or r10, rcx
    r10 = t195;

    // 0x181135ee8: and eax, ecx
    rax = t196;

    // 0x181135eea: shr eax, 0xf
    rax = t197;

    // 0x181135eed: mov rbx, r11
    rbx = v4642;

    // 0x181135ef4: mov rcx, r14
    rcx = v4536;

    // 0x181135ef7: shr rcx, 0x3f
    rcx = t198;

    // 0x181135eff: mov r11d, ecx
    r11 = t199;

    // 0x181135f02: xor r11b, bl
    r11 = t200;

    // 0x181135f08: xor r8b, al
    r8 = t201;

    // 0x181135f15: mov r13, r10
    r13 = v4914;

    // 0x181135f18: xor r13, rdx
    r13 = t202;

    // 0x181135f1b: imul r13, rdx
    r13 = t203;

    // 0x181135f1f: mov rcx, r13
    rcx = v4998;

    // 0x181135f22: shr rcx, 0x3c
    rcx = t204;

    // 0x181135f26: mov rsi, r13
    rsi = v4998;

    // 0x181135f29: shr rsi, 0x20
    rsi = t205;

    // 0x181135f2d: shr rsi, cl
    rsi = t206;

    // 0x181135f30: and r8b, r11b
    r8 = t207;

    // 0x181135f33: xor r8b, al
    r8 = t208;

    // 0x181135f36: xor rsi, r13
    rsi = t209;

    // 0x181135f39: imul rsi, rdx
    rsi = t210;

    // 0x181135f47: mov r13, r10
    r13 = v4914;

    // 0x181135f4a: xor r13, rdx
    r13 = t211;

    // 0x181135f4d: imul r13, rdx
    r13 = t212;

    // 0x181135f51: mov rcx, r13
    rcx = v5063;

    // 0x181135f54: shr rcx, 0x3c
    rcx = t213;

    // 0x181135f58: mov rax, r13
    rax = v5063;

    // 0x181135f5b: shr rax, 0x20
    rax = t214;

    // 0x181135f5f: shr rax, cl
    rax = t215;

    // 0x181135f62: xor rax, r13
    rax = t216;

    // 0x181135f65: imul rax, rdx
    rax = t217;

    // 0x181135f69: xor rax, rsi
    rax = t218;

    // 0x181135f76: mov r9, r10
    r9 = v4914;

    // 0x181135f79: xor r9, r13
    r9 = t219;

    // 0x181135f7c: imul r9, r13
    r9 = t220;

    // 0x181135f80: mov rcx, r9
    rcx = v5121;

    // 0x181135f83: shr rcx, 0x3c
    rcx = t221;

    // 0x181135f87: mov rdx, r9
    rdx = v5121;

    // 0x181135f8a: shr rdx, 0x20
    rdx = t222;

    // 0x181135f8e: shr rdx, cl
    rdx = t223;

    // 0x181135f9b: xor rdi, rax
    rdi = t224;

    // 0x181135f9e: xor rdx, r9
    rdx = t225;

    // 0x181135fa1: imul rdx, r13
    rdx = t226;

    // 0x181135fa5: xor rdx, rsi
    rdx = t227;

    // 0x181135fb2: xor r10, rax
    r10 = t228;

    // 0x181135fb5: imul r10, rax
    r10 = t229;

    // 0x181135fb9: mov rcx, r10
    rcx = v5186;

    // 0x181135fbc: shr rcx, 0x3c
    rcx = t230;

    // 0x181135fc0: mov r9, r10
    r9 = v5186;

    // 0x181135fc3: shr r9, 0x20
    r9 = t231;

    // 0x181135fc7: shr r9, cl
    r9 = t232;

    // 0x181135fd4: xor rcx, rdx
    rcx = t233;

    // 0x181135fd7: or rcx, rdi
    rcx = t234;

    // 0x181135fda: xor r9, r10
    r9 = t235;

    // 0x181135fdd: imul r9, rax
    r9 = t236;

    // 0x181135fe1: xor r9, rsi
    r9 = t237;

    // 0x181135fee: xor rax, r9
    rax = t238;

    // 0x181135ff1: or rax, rcx
    rax = t239;

    // 0x181135ff4: setne al
    rax = t240;

    // 0x181136001: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2961;

    // 0x181136008: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4379;

    // 0x18113600f: add rcx, qword ptr [rbp - 0x28]
    rcx = t241;

    // 0x181136013: not r8b
    r8 = t242;

    // 0x181136016: and al, r8b
    rax = t243;

    // 0x181136019: xor bl, al
    rbx = t244;

    // 0x18113601b: and bl, r11b
    rbx = t245;

    // 0x18113601e: xor bl, al
    rbx = t246;

    // 0x181136020: movzx eax, bl
    rax = t247;

    // 0x181136027: imul r15, rax
    r15 = t248;

    // 0x18113602b: sub rcx, r15
    rcx = t249;

    // 0x181136038: add rax, rcx
    rax = t250;

    // 0x18113603b: add r15, qword ptr [rbp - 0x10]
    r15 = t251;

    // 0x18113603f: mov r8, qword ptr [rbp - 0x20]
    r8 = v3070;

    // 0x181136043: imul rax, r8
    rax = v5355;

    // 0x181136072: mov rdx, rax
    rdx = v5408;

    // 0x18113609d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3144;

    // 0x1811360a1: xor rsi, rax
    rsi = t252;

    // 0x1811360a4: imul rsi, rax
    rsi = t253;

    // 0x1811360a8: mov rcx, rsi
    rcx = v5459;

    // 0x1811360ab: shr rcx, 0x3c
    rcx = t254;

    // 0x1811360af: mov rdi, rsi
    rdi = v5459;

    // 0x1811360b2: shr rdi, 0x20
    rdi = t255;

    // 0x1811360b6: shr rdi, cl
    rdi = t256;

    // 0x1811360b9: xor rdi, rsi
    rdi = t257;

    // 0x1811360bc: imul rdi, rax
    rdi = t258;

    // 0x1811360c0: xor rdi, qword ptr [rbp - 0x40]
    rdi = t259;

    // 0x1811360ce: add rax, rdi
    rax = t260;

    // 0x1811360d1: imul rdx, r8
    rdx = v5416;

    // 0x1811360dc: imul rax, qword ptr [rbp - 0x30]
    rax = t261;

    // 0x1811360eb: sub rcx, rax
    rcx = t262;

    // 0x1811360ee: imul rcx, qword ptr [rbp - 8]
    rcx = t263;

    // 0x1811360f3: mov r13, rcx
    r13 = v5545;

    // 0x1811360f6: mov r8, r9
    r8 = v5377;

    // 0x1811360f9: mov rcx, r9
    rcx = v5377;

    // 0x181136100: mov rdi, r9
    rdi = v5377;

    // 0x181136107: sub r14d, r8d
    r14 = t264;

    // 0x18113610d: mov rdx, r9
    rdx = v5377;

    // 0x18113611f: and r14d, r10d
    r14 = t265;

    // 0x181136142: add r12d, r9d
    r12 = t266;

    // 0x181136145: mov esi, r12d
    rsi = t266;

    // 0x181136148: and esi, r10d
    rsi = t267;

    // 0x181136185: add esi, dword ptr [rbp - 0x70]
    rsi = t268;

    // 0x181136188: sub esi, r9d
    rsi = t268;

    // 0x18113618b: mov rcx, rdx
    rcx = v5582;

    // 0x181136192: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4950;

    // 0x181136196: mov ebx, edx
    rbx = t269;

    // 0x181136198: xor ebx, ecx
    rbx = t269;

    // 0x18113619a: shl r12, 0x18
    r12 = t270;

    // 0x18113619e: or r14, r12
    r14 = t271;

    // 0x1811361a6: and edi, esi
    rdi = t272;

    // 0x1811361a8: shl rsi, 0x30
    rsi = t273;

    // 0x1811361b6: and r14, rcx
    r14 = t274;

    // 0x1811361b9: or r14, rsi
    r14 = t275;

    // 0x1811361bc: mov ecx, edi
    rcx = t272;

    // 0x1811361be: shr ecx, 0xf
    rcx = t276;

    // 0x1811361c1: mov edi, edx
    rdi = t277;

    // 0x1811361c3: xor dil, cl
    rdi = t278;

    // 0x1811361c6: mov r10d, ecx
    r10 = t276;

    // 0x1811361d3: mov r9, r14
    r9 = v5863;

    // 0x1811361d6: xor r9, rsi
    r9 = t279;

    // 0x1811361d9: imul r9, rsi
    r9 = t280;

    // 0x1811361dd: mov rcx, r9
    rcx = v5903;

    // 0x1811361e0: shr rcx, 0x3c
    rcx = t281;

    // 0x1811361e4: mov r8, r9
    r8 = v5903;

    // 0x1811361e7: shr r8, 0x20
    r8 = t282;

    // 0x1811361eb: shr r8, cl
    r8 = t283;

    // 0x1811361ee: and dil, bl
    rdi = t284;

    // 0x1811361f1: xor dil, r10b
    rdi = t285;

    // 0x1811361f4: xor r8, r9
    r8 = t286;

    // 0x1811361f7: imul r8, rsi
    r8 = t287;

    // 0x181136205: mov r10, r14
    r10 = v5863;

    // 0x181136208: xor r10, r9
    r10 = t288;

    // 0x18113620b: imul r10, r9
    r10 = t289;

    // 0x18113620f: mov rcx, r10
    rcx = v5968;

    // 0x181136212: shr rcx, 0x3c
    rcx = t290;

    // 0x181136216: mov rsi, r10
    rsi = v5968;

    // 0x181136219: shr rsi, 0x20
    rsi = t291;

    // 0x18113621d: shr rsi, cl
    rsi = t292;

    // 0x181136220: xor rsi, r10
    rsi = t293;

    // 0x181136223: imul rsi, r9
    rsi = t294;

    // 0x181136227: xor r8, rsi
    r8 = t295;

    // 0x181136234: mov r11, r14
    r11 = v5863;

    // 0x181136237: xor r11, r9
    r11 = t296;

    // 0x18113623a: imul r11, r9
    r11 = t297;

    // 0x18113623e: mov rcx, r11
    rcx = v6026;

    // 0x181136241: shr rcx, 0x3c
    rcx = t298;

    // 0x181136245: mov r10, r11
    r10 = v6026;

    // 0x181136248: shr r10, 0x20
    r10 = t299;

    // 0x18113624c: shr r10, cl
    r10 = t300;

    // 0x181136259: xor r15, r8
    r15 = t301;

    // 0x18113625c: xor r10, r11
    r10 = t302;

    // 0x18113625f: imul r10, r9
    r10 = t303;

    // 0x181136263: xor r10, rsi
    r10 = t304;

    // 0x181136270: xor r14, r8
    r14 = t305;

    // 0x181136273: imul r14, r8
    r14 = t306;

    // 0x181136277: mov rcx, r14
    rcx = v6091;

    // 0x18113627a: shr rcx, 0x3c
    rcx = t307;

    // 0x18113627e: mov r9, r14
    r9 = v6091;

    // 0x181136281: shr r9, 0x20
    r9 = t308;

    // 0x181136285: shr r9, cl
    r9 = t309;

    // 0x181136292: xor rcx, r10
    rcx = t310;

    // 0x181136295: or rcx, r15
    rcx = t311;

    // 0x181136298: xor r9, r14
    r9 = t312;

    // 0x18113629b: imul r9, r8
    r9 = t313;

    // 0x18113629f: xor r9, rsi
    r9 = t314;

    // 0x1811362ac: xor rsi, r9
    rsi = t315;

    // 0x1811362af: or rsi, rcx
    rsi = t316;

    // 0x1811362b2: not dil
    rdi = t317;

    // 0x1811362b5: setne sil
    rsi = t318;

    // 0x1811362b9: and sil, dil
    rsi = t319;

    // 0x1811362bc: xor dl, sil
    rdx = t320;

    // 0x1811362c9: mov r10, qword ptr [rbp - 0x58]
    r10 = v3873;

    // 0x1811362cd: mov r9, r10
    r9 = v6190;

    // 0x1811362d0: xor r9, r8
    r9 = t321;

    // 0x1811362d3: imul r9, r8
    r9 = t322;

    // 0x1811362d7: mov rcx, r9
    rcx = v6201;

    // 0x1811362da: shr rcx, 0x3c
    rcx = t323;

    // 0x1811362de: mov rdi, r9
    rdi = v6201;

    // 0x1811362e1: shr rdi, 0x20
    rdi = t324;

    // 0x1811362e5: shr rdi, cl
    rdi = t325;

    // 0x1811362e8: and dl, bl
    rdx = t326;

    // 0x1811362ea: add r13, rax
    r13 = t327;

    // 0x1811362ed: xor rdi, r9
    rdi = t328;

    // 0x1811362f0: imul rdi, r8
    rdi = t329;

    // 0x1811362fe: mov r9, r10
    r9 = v6190;

    // 0x181136301: xor r9, r8
    r9 = t330;

    // 0x181136304: imul r9, r8
    r9 = t331;

    // 0x181136308: mov rcx, r9
    rcx = v6267;

    // 0x18113630b: shr rcx, 0x3c
    rcx = t332;

    // 0x18113630f: mov rax, r9
    rax = v6267;

    // 0x181136312: shr rax, 0x20
    rax = t333;

    // 0x181136316: shr rax, cl
    rax = t334;

    // 0x181136319: xor rax, r9
    rax = t335;

    // 0x18113631c: imul rax, r8
    rax = t336;

    // 0x181136320: xor rdi, rax
    rdi = t337;

    // 0x18113632d: mov r9, r10
    r9 = v6190;

    // 0x181136330: mov r11, r10
    r11 = v6190;

    // 0x181136333: xor r9, r8
    r9 = t338;

    // 0x181136336: imul r9, r8
    r9 = t339;

    // 0x18113633a: mov rcx, r9
    rcx = v6327;

    // 0x18113633d: shr rcx, 0x3c
    rcx = t340;

    // 0x181136341: mov r10, r9
    r10 = v6327;

    // 0x181136344: shr r10, 0x20
    r10 = t341;

    // 0x181136348: shr r10, cl
    r10 = t342;

    // 0x181136355: xor rcx, rdi
    rcx = t343;

    // 0x181136358: xor r10, r9
    r10 = t344;

    // 0x18113635b: imul r10, r8
    r10 = t345;

    // 0x18113635f: xor r10, rax
    r10 = t346;

    // 0x18113636c: xor rdi, r10
    rdi = t347;

    // 0x18113636f: or rdi, rcx
    rdi = t348;

    // 0x18113637c: mov r9, r11
    r9 = v6318;

    // 0x18113637f: mov rbx, r11
    rbx = v6318;

    // 0x181136382: xor r9, r8
    r9 = t349;

    // 0x181136385: imul r9, r8
    r9 = t350;

    // 0x181136389: mov rcx, r9
    rcx = v6412;

    // 0x18113638c: shr rcx, 0x3c
    rcx = t351;

    // 0x181136390: mov r10, r9
    r10 = v6412;

    // 0x181136393: shr r10, 0x20
    r10 = t352;

    // 0x181136397: shr r10, cl
    r10 = t353;

    // 0x18113639a: xor r10, r9
    r10 = t354;

    // 0x18113639d: imul r10, r8
    r10 = t355;

    // 0x1811363a1: xor r10, rax
    r10 = t356;

    // 0x1811363ae: xor rcx, r10
    rcx = t357;

    // 0x1811363b1: xor dl, sil
    rdx = t358;

    // 0x1811363b4: movzx esi, dl
    rsi = t359;

    // 0x1811363c1: mov r15, r13
    r15 = v6237;

    // 0x1811363c4: sub r11, r13
    r11 = t360;

    // 0x1811363c7: imul r11, rsi
    r11 = t361;

    // 0x1811363cb: mov rdx, rsi
    rdx = v6477;

    // 0x1811363d5: or rcx, rdi
    rcx = t362;

    // 0x1811363d8: sete r8b
    r8 = t363;

    // 0x1811363e6: mov rdi, rbx
    rdi = v6403;

    // 0x1811363e9: xor rdi, rsi
    rdi = t364;

    // 0x1811363ec: imul rdi, rsi
    rdi = t365;

    // 0x1811363f0: mov rcx, rdi
    rcx = v6535;

    // 0x1811363f3: shr rcx, 0x3c
    rcx = t366;

    // 0x1811363f7: mov r13, rdi
    r13 = v6535;

    // 0x1811363fa: shr r13, 0x20
    r13 = t367;

    // 0x1811363fe: shr r13, cl
    r13 = t368;

    // 0x181136401: xor r13, rdi
    r13 = t369;

    // 0x181136404: imul r13, rsi
    r13 = t370;

    // 0x181136408: xor r13, rax
    r13 = t371;

    // 0x18113640f: and r8d, edx
    r8 = t372;

    // 0x181136416: sub r13, r15
    r13 = t373;

    // 0x181136419: sub r13, r11
    r13 = t374;

    // 0x181136426: add r13, rax
    r13 = t375;

    // 0x181136429: imul r13, r8
    r13 = t376;

    // 0x18113642d: lea rax, [r11 + r13]
    rax = t377;

    // 0x181136435: lea rcx, [r15 + rax]
    rcx = t378;

    // 0x181136439: neg rcx
    rcx = t379;

    // 0x18113643c: mov r12, rcx
    r12 = v6657;

    // 0x18113643f: imul r12, qword ptr [rbp - 0x28]
    r12 = t380;

    // 0x181136444: sub rcx, r12
    rcx = t381;

    // 0x181136451: add rsi, rcx
    rsi = t382;

    // 0x18113645e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3468;

    // 0x181136465: mov r9, rax
    r9 = v6691;

    // 0x181136468: xor r9, rdi
    r9 = v6689;

    // 0x18113646f: mov rcx, r9
    rcx = v6702;

    // 0x181136476: mov r8, r9
    r8 = v6702;

    // 0x18113648a: mov rbx, rax
    rbx = v6691;

    // 0x18113648d: xor rbx, r10
    rbx = v6731;

    // 0x181136494: mov rcx, rbx
    rcx = v6742;

    // 0x18113649b: mov r14, rbx
    r14 = v6742;

    // 0x1811364cd: mov r10, rax
    r10 = v6691;

    // 0x1811364d0: xor r10, r9
    r10 = v6809;

    // 0x1811364d7: mov rcx, r10
    rcx = v6820;

    // 0x1811364de: mov rbx, r10
    rbx = v6820;

    // 0x1811364ff: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2961;

    // 0x181136503: mov r14, qword ptr [rbp - 0x20]
    r14 = v3070;

    // 0x18113650e: imul rsi, rdx
    rsi = v6681;

    // 0x181136522: mov r9, rax
    r9 = v6691;

    // 0x181136525: mov rdx, rax
    rdx = v6691;

    // 0x181136528: xor r9, rdi
    r9 = v6911;

    // 0x18113652f: mov rcx, r9
    rcx = v6924;

    // 0x181136536: mov r10, r9
    r10 = v6924;

    // 0x181136547: mov rdi, r14
    rdi = v6878;

    // 0x181136575: xor rdx, rdi
    rdx = v7003;

    // 0x18113657c: mov rcx, rdx
    rcx = v7012;

    // 0x181136583: mov r10, rdx
    r10 = v7012;

    // 0x181136597: sub r10, r15
    r10 = t383;

    // 0x18113659a: sub r10, r11
    r10 = t384;

    // 0x18113659d: sub r10, r13
    r10 = t385;

    // 0x1811365a0: sub r10, r12
    r10 = t386;

    // 0x1811365a3: sub r10, rsi
    r10 = t387;

    // 0x1811365b0: add rcx, r10
    rcx = t388;

    // 0x1811365b3: add r15, qword ptr [rbp - 0xc0]
    r15 = t389;

    // 0x1811365ba: add r15, qword ptr [rbp - 0x18]
    r15 = t390;

    // 0x1811365be: add r15, r12
    r15 = t391;

    // 0x1811365c1: add r15, rsi
    r15 = t392;

    // 0x1811365c4: mov r9, rax
    r9 = v6996;

    // 0x1811365d5: add r15, rax
    r15 = t393;

    // 0x1811365d8: add r15, rcx
    r15 = v7149;

    // 0x1811365df: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6594;

    // 0x1811365e3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5328;

    // 0x1811365e7: or rdx, rcx
    rdx = t394;

    // 0x1811365ea: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6477;

    // 0x1811365ee: mov eax, ebx
    rax = t359;

    // 0x1811365f0: xor al, 1
    rax = t395;

    // 0x1811365f2: movzx eax, al
    rax = t396;

    // 0x1811365f5: or rax, rdx
    rax = t397;

    // 0x1811365f8: mov r10, rdx
    r10 = v7180;

    // 0x1811365ff: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4353;

    // 0x181136606: imul rax, rdx
    rax = t398;

    // 0x181136614: imul rsi, rax
    rsi = t399;

    // 0x181136618: add rsi, rdx
    rsi = t400;

    // 0x18113661b: mov rdi, rsi
    rdi = v7234;

    // 0x18113661e: mov rsi, rdx
    rsi = v7222;

    // 0x181136621: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4392;

    // 0x181136628: sub rdx, rsi
    rdx = t401;

    // 0x181136635: imul r12, rax
    r12 = t402;

    // 0x181136639: add rdx, r12
    rdx = t403;

    // 0x18113663c: mov r8, qword ptr [rbp - 0x38]
    r8 = v6880;

    // 0x181136640: imul rdx, r8
    rdx = v7262;

    // 0x181136644: add rdi, rdx
    rdi = t404;

    // 0x181136647: sub r12, rdx
    r12 = t405;

    // 0x18113664e: mov r11, r9
    r11 = v7141;

    // 0x181136651: add r12, rdi
    r12 = v7276;

    // 0x181136654: mov rax, qword ptr [rbp - 0x118]
    rax = v3427;

    // 0x18113665b: or rax, qword ptr [rbp - 0x88]
    rax = t406;

    // 0x181136662: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4366;

    // 0x181136669: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4521;

    // 0x181136670: sub rdx, rsi
    rdx = v7315;

    // 0x181136675: or rax, qword ptr [rbp - 0x90]
    rax = t407;

    // 0x18113667c: setne dil
    rdi = t408;

    // 0x181136686: mov rax, qword ptr [rbp - 8]
    rax = v4243;

    // 0x18113668a: not al
    rax = t409;

    // 0x18113668c: movzx eax, al
    rax = t410;

    // 0x18113668f: and eax, edi
    rax = t411;

    // 0x181136691: or rax, rcx
    rax = t412;

    // 0x181136694: or rax, rbx
    rax = t413;

    // 0x181136697: imul rax, rdx
    rax = t414;

    // 0x18113669b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5377;

    // 0x1811366a2: sub r9, rsi
    r9 = v7384;

    // 0x1811366a5: lea rcx, [rax + rsi]
    rcx = v7380;

    // 0x1811366a9: sub r9, rax
    r9 = t415;

    // 0x1811366ac: sub rdx, rax
    rdx = t416;

    // 0x1811366af: mov rax, rdx
    rax = v7404;

    // 0x1811366b2: imul r9, r8
    r9 = v7396;

    // 0x1811366b6: add rcx, r9
    rcx = t417;

    // 0x1811366b9: sub rax, r9
    rax = t418;

    // 0x1811366c4: add rax, rcx
    rax = v7418;

    // 0x1811366d8: imul rax, qword ptr [rbp - 0x110]
    rax = t419;

    // 0x1811366e0: add rax, qword ptr [rbp - 0xf8]
    rax = t420;

    // 0x1811366e7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2796;

    // 0x1811366eb: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4321;

    // 0x1811366f2: add rdx, rsi
    rdx = t421;

    // 0x1811366f5: imul rax, rbx
    rax = t422;

    // 0x1811366f9: mov r15, rbx
    r15 = v7187;

    // 0x1811366fc: add rdx, rax
    rdx = t423;

    // 0x1811366ff: add rsi, rax
    rsi = t424;

    // 0x181136702: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4432;

    // 0x181136709: sub rdi, rax
    rdi = t425;

    // 0x181136719: imul rcx, qword ptr [rbp - 0x98]
    rcx = t426;

    // 0x181136721: sub rcx, rsi
    rcx = t427;

    // 0x181136724: mov rax, rsi
    rax = v7508;

    // 0x181136727: neg rax
    rax = t428;

    // 0x18113672a: imul rax, r10
    rax = t429;

    // 0x18113672e: add rdx, rax
    rdx = t430;

    // 0x181136731: sub rdi, rax
    rdi = t431;

    // 0x181136734: sub rcx, rax
    rcx = t432;

    // 0x181136737: mov rax, rdi
    rax = v7569;

    // 0x18113673a: imul rax, r8
    rax = v7585;

    // 0x18113673e: add rdx, rax
    rdx = t433;

    // 0x181136741: sub rcx, rax
    rcx = t434;

    // 0x181136748: add rcx, rdx
    rcx = v7591;

    // 0x181136752: mov r14, qword ptr [rbp - 0x60]
    r14 = v3144;

    // 0x181136756: mov edi, r14d
    rdi = t435;

    // 0x18113675e: and edi, eax
    rdi = t436;

    // 0x181136760: lea r8d, [r14 + 0x10]
    r8 = t437;

    // 0x181136764: and r8d, eax
    r8 = t438;

    // 0x181136767: mov r13, r14
    r13 = v7630;

    // 0x18113676a: shr r13, 0x18
    r13 = t439;

    // 0x18113676e: mov ecx, r13d
    rcx = t440;

    // 0x181136771: and ecx, eax
    rcx = t441;

    // 0x181136773: mov edx, ecx
    rdx = t441;

    // 0x181136783: mov eax, r13d
    rax = t442;

    // 0x181136786: adc eax, 0
    rax = t443;

    // 0x181136789: mov ecx, eax
    rcx = t443;

    // 0x18113678b: shl rax, 0x18
    rax = t444;

    // 0x18113678f: or r8, rax
    r8 = t445;

    // 0x181136792: and ecx, ebx
    rcx = t446;

    // 0x181136794: mov r11, r14
    r11 = v7630;

    // 0x181136797: shr r11, 0x30
    r11 = t447;

    // 0x18113679d: mov eax, r11d
    rax = t448;

    // 0x1811367a0: adc ax, 0
    rax = t449;

    // 0x1811367a4: movzx eax, ax
    rax = t450;

    // 0x1811367a7: shl rax, 0x30
    rax = t451;

    // 0x1811367b5: and r8, rcx
    r8 = t452;

    // 0x1811367b8: or r8, rax
    r8 = t453;

    // 0x1811367c5: mov rax, qword ptr [rbp - 0x58]
    rax = v3873;

    // 0x1811367c9: mov r9, rax
    r9 = v7788;

    // 0x1811367cc: xor r9, rsi
    r9 = t454;

    // 0x1811367cf: imul r9, rsi
    r9 = t455;

    // 0x1811367d3: mov rcx, r9
    rcx = v7799;

    // 0x1811367d6: shr rcx, 0x3c
    rcx = t456;

    // 0x1811367da: mov rdx, r9
    rdx = v7799;

    // 0x1811367dd: shr rdx, 0x20
    rdx = t457;

    // 0x1811367e1: shr rdx, cl
    rdx = t458;

    // 0x1811367e4: xor rdx, r9
    rdx = t459;

    // 0x1811367f1: xor rax, r9
    rax = t460;

    // 0x1811367f4: imul rax, r9
    rax = t461;

    // 0x1811367f8: mov rcx, rax
    rcx = v7844;

    // 0x1811367fb: shr rcx, 0x3c
    rcx = t462;

    // 0x1811367ff: mov r10, rax
    r10 = v7844;

    // 0x181136802: shr r10, 0x20
    r10 = t463;

    // 0x181136806: shr r10, cl
    r10 = t464;

    // 0x181136809: imul rdx, rsi
    rdx = t465;

    // 0x18113680d: xor r10, rax
    r10 = t466;

    // 0x181136810: imul r10, r9
    r10 = t467;

    // 0x181136814: xor r10, rdx
    r10 = t468;

    // 0x181136821: xor rcx, r10
    rcx = t469;

    // 0x18113682e: add rax, rcx
    rax = t470;

    // 0x18113683b: imul rdx, r8
    rdx = t471;

    // 0x181136849: imul r8, rcx
    r8 = t472;

    // 0x181136851: lea r10d, [rax + r14]
    r10 = t473;

    // 0x181136855: mov r8, r14
    r8 = v7630;

    // 0x181136858: add r8, rdx
    r8 = t474;

    // 0x18113685f: mov rsi, qword ptr [rbp - 8]
    rsi = v4243;

    // 0x181136863: or rsi, qword ptr [rbp - 0x30]
    rsi = t475;

    // 0x18113686b: mov r14, r15
    r14 = v7498;

    // 0x18113686e: mov rcx, r15
    rcx = v7498;

    // 0x181136871: or rcx, rsi
    rcx = t476;

    // 0x181136874: imul rcx, r8
    rcx = t477;

    // 0x181136878: and r10d, ebx
    r10 = t478;

    // 0x18113687b: mov r9, rax
    r9 = v7906;

    // 0x18113687e: shr r9, 0x18
    r9 = t479;

    // 0x181136888: seta r8b
    r8 = t480;

    // 0x181136893: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5429;

    // 0x181136897: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5516;

    // 0x1811368a2: add r9d, r8d
    r9 = t481;

    // 0x1811368a5: add r13d, r9d
    r13 = t482;

    // 0x1811368a8: and ebx, r13d
    rbx = t483;

    // 0x1811368ab: shl r13, 0x18
    r13 = t484;

    // 0x1811368af: or r10, r13
    r10 = t485;

    // 0x1811368b2: shr rax, 0x30
    rax = t486;

    // 0x1811368b6: add eax, r11d
    rax = t487;

    // 0x1811368c1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x1811368c8: mov r11, qword ptr [rbp - 0x18]
    r11 = v7157;

    // 0x1811368d3: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7449;

    // 0x1811368de: mov r11, qword ptr [rbp - 0x98]
    r11 = v7611;

    // 0x1811368ec: seta sil
    rsi = t488;

    // 0x1811368f9: sete dil
    rdi = t489;

    // 0x1811368fd: and edi, r8d
    rdi = t490;

    // 0x181136900: or edi, esi
    rdi = t491;

    // 0x181136902: add edi, eax
    rdi = t492;

    // 0x18113690e: and r10, rax
    r10 = t493;

    // 0x181136911: shl rdi, 0x30
    rdi = t494;

    // 0x181136915: or r10, rdi
    r10 = t495;

    // 0x181136922: imul r10, rax
    r10 = t496;

    // 0x181136926: add r10, rdx
    r10 = t497;

    // 0x181136929: sub r10, rcx
    r10 = t498;

    // 0x18113692c: imul r10, qword ptr [rbp - 0x40]
    r10 = t499;

    // 0x181136931: add r10, rcx
    r10 = t500;

    // 0x181136941: imul rcx, qword ptr [rbp - 0x120]
    rcx = t501;

    // 0x181136949: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4492;

    // 0x181136950: add rdx, qword ptr [rbp - 0x130]
    rdx = t502;

    // 0x181136957: mov r8, qword ptr [rbp - 8]
    r8 = v4243;

    // 0x18113695b: mov eax, dword ptr [rbp - 0x90]
    rax = t503;

    // 0x181136961: or al, r8b
    rax = t504;

    // 0x181136964: movzx eax, al
    rax = t505;

    // 0x181136967: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4473;

    // 0x18113696b: imul rax, rsi
    rax = t506;

    // 0x18113696f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4453;

    // 0x181136973: add rdi, rax
    rdi = t507;

    // 0x18113697a: sub rsi, rax
    rsi = t508;

    // 0x18113697d: sub rdx, rax
    rdx = t509;

    // 0x181136980: mov rax, rcx
    rax = v8279;

    // 0x181136983: sub rax, rdi
    rax = t510;

    // 0x181136990: add r11, rax
    r11 = t511;

    // 0x181136993: imul r11, r14
    r11 = t512;

    // 0x181136997: sub rsi, r11
    rsi = t513;

    // 0x18113699a: mov r15, qword ptr [rbp - 0x20]
    r15 = v7180;

    // 0x18113699e: imul rsi, r15
    rsi = t514;

    // 0x1811369a6: sub rdx, r11
    rdx = t515;

    // 0x1811369a9: sub rdx, rsi
    rdx = t516;

    // 0x1811369ac: mov r13, qword ptr [rbp - 0x38]
    r13 = v6880;

    // 0x1811369b0: imul rdx, r13
    rdx = v8409;

    // 0x1811369bb: sub rax, r11
    rax = t517;

    // 0x1811369be: sub rax, rsi
    rax = t518;

    // 0x1811369c1: sub rax, rdx
    rax = t519;

    // 0x1811369ce: add rax, rcx
    rax = t520;

    // 0x1811369d1: mov rcx, rax
    rcx = v8460;

    // 0x1811369de: imul rax, qword ptr [rbp - 0x30]
    rax = t521;

    // 0x1811369ed: add rbx, rax
    rbx = t522;

    // 0x1811369f0: imul rbx, r8
    rbx = t523;

    // 0x1811369f4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3468;

    // 0x1811369fb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7963;

    // 0x181136a23: add rdx, rsi
    rdx = v8517;

    // 0x181136a30: mov r8, r14
    r8 = v7981;

    // 0x181136a33: imul r12, r14
    r12 = t524;

    // 0x181136a41: imul r14, r8
    r14 = t525;

    // 0x181136a45: sub rax, rbx
    rax = t526;

    // 0x181136a52: lea rdi, [rax + r9]
    rdi = t527;

    // 0x181136a56: add rdi, 0x3efd1
    rdi = t528;

    // 0x181136a5d: imul rdi, r8
    rdi = t529;

    // 0x181136a69: sub rsi, r8
    rsi = v8517;

    // 0x181136a6c: mov r9, r15
    r9 = v8384;

    // 0x181136a73: sub rax, rdi
    rax = t530;

    // 0x181136a76: imul r9, rax
    r9 = t531;

    // 0x181136a7e: sub rax, r9
    rax = t532;

    // 0x181136a8b: add r15, rax
    r15 = t533;

    // 0x181136a8e: mov r9, r13
    r9 = v8417;

    // 0x181136a91: imul r15, r13
    r15 = v8629;

    // 0x181136a95: sub rax, r15
    rax = t534;

    // 0x181136aa2: add r13, rax
    r13 = t535;

    // 0x181136aa5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7296;

    // 0x181136ab5: or rdi, r9
    rdi = v8637;

    // 0x181136ab8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7922;

    // 0x181136abc: add rcx, r10
    rcx = t536;

    // 0x181136abf: mov rax, qword ptr [rbp - 0x60]
    rax = v7942;

    // 0x181136ac3: sub rax, r10
    rax = t537;

    // 0x181136ac6: neg r10
    r10 = t538;

    // 0x181136ac9: mov r9, qword ptr [rbp - 0x28]
    r9 = v5328;

    // 0x181136acd: imul r10, r9
    r10 = t539;

    // 0x181136ad1: add rcx, r10
    rcx = t540;

    // 0x181136ad4: sub rax, r10
    rax = t541;

    // 0x181136ad7: imul rax, rdi
    rax = v8731;

    // 0x181136adb: add rax, rcx
    rax = t542;

    // 0x181136ade: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x181136aec: mov r10, qword ptr [rbp - 0x50]
    r10 = v8317;

    // 0x181136af0: add r10, qword ptr [rbp - 0x138]
    r10 = t543;

    // 0x181136af7: add r10, r11
    r10 = t544;

    // 0x181136afa: add r10, qword ptr [rbp - 0x48]
    r10 = t545;

    // 0x181136afe: add r10, qword ptr [rbp - 0xb0]
    r10 = t546;

    // 0x181136b05: mov r11, r10
    r11 = v8790;

    // 0x181136b12: add r10, r11
    r10 = t547;

    // 0x181136b15: add r10, qword ptr [rbp - 8]
    r10 = v8802;

    // 0x181136b41: add r11, r10
    r11 = v8831;

    // 0x181136b44: add r11, r8
    r11 = v8578;

    // 0x181136b47: sub rdx, r8
    rdx = v8521;

    // 0x181136b4a: add r11, rsi
    r11 = v8592;

    // 0x181136b4d: sub rdx, rsi
    rdx = v8857;

    // 0x181136b54: add rdx, r11
    rdx = v8865;

    // 0x181136b57: mov r8, rcx
    r8 = v8751;

    // 0x181136b61: mov rax, qword ptr [rbp - 0x78]
    rax = v6575;

    // 0x181136b6f: add rax, rcx
    rax = t548;

    // 0x181136b72: add rax, r14
    rax = t549;

    // 0x181136b75: imul rax, qword ptr [rbp - 0x40]
    rax = t550;

    // 0x181136b7a: sub r14, rax
    r14 = t551;

    // 0x181136b7d: imul r14, r9
    r14 = t552;

    // 0x181136b81: add r12, qword ptr [rbp - 0xc0]
    r12 = t553;

    // 0x181136b88: add r12, rax
    r12 = t554;

    // 0x181136b95: add rax, r12
    rax = t555;

    // 0x181136b98: add rax, r14
    rax = t556;

    // 0x181136ba2: add rbx, qword ptr [rbp - 0x128]
    rbx = t557;

    // 0x181136ba9: add rbx, qword ptr [rbp - 0x30]
    rbx = t558;

    // 0x181136bad: add rbx, qword ptr [rbp - 0x20]
    rbx = t559;

    // 0x181136bb1: add rbx, r15
    rbx = t560;

    // 0x181136bb4: add rbx, r13
    rbx = v9011;

    // 0x181136bc1: add rax, rbx
    rax = t561;

    // 0x181136bc4: add rax, qword ptr [rbp - 0x18]
    rax = t562;

    // 0x181136bc8: mov r12, r8
    r12 = v8893;

    // 0x181136bd2: pop rbp
    rbp = v2057;

    // 0x1803df378: mov rsp, r12
    rsp = v9045;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7298;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8144;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8157;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8743;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8810;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8885;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v9079;

    // 0x180019c53: mov rbp, rdx
    rbp = v9089;

    // 0x180019c56: mov rsi, rcx
    rsi = v9087;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v8032;

    // 0x180019c6b: mov rdi, r9
    rdi = v9101;

    // 0x180019c6e: imul rdi, rdx
    rdi = t563;

    // 0x180019c72: mov r8, rdi
    r8 = v9267;

    // 0x180019c75: shr r8, 0x20
    r8 = t564;

    // 0x180019c79: mov rcx, rdi
    rcx = v9267;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t565;

    // 0x180019c80: shr r8, cl
    r8 = t566;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9306;

    // 0x180019c97: sub rcx, r12
    rcx = v9308;

    // 0x180019ca3: xor rdi, r8
    rdi = t567;

    // 0x180019ca6: imul rdi, rdx
    rdi = t568;

    // 0x180019caa: xor rdi, r9
    rdi = t569;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9304;

    // 0x180019cb8: sub rcx, r13
    rcx = v9358;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9261;

    // 0x180019cc4: sub rax, r13
    rax = v9306;

    // 0x180019cd1: imul rcx, rdi
    rcx = t570;

    // 0x180019cdf: xor r15, rcx
    r15 = t571;

    // 0x180019ce7: mov rbp, rax
    rbp = v9381;

    // 0x180019cea: mov ecx, r15d
    rcx = t572;

    // 0x180019cfa: imul rcx, rdi
    rcx = t573;

    // 0x180019d08: xor rdx, rcx
    rdx = t574;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9435;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9442;

    // 0x180019d11: add rbp, rax
    rbp = v9381;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9379;

    // 0x180019d23: cmova rbp, rdx
    rbp = t575;

    // 0x180019d31: imul rax, rdi
    rax = t576;

    // 0x180019d44: xor rcx, r9
    rcx = t577;

    // 0x180019d47: xor rcx, rax
    rcx = t578;

    // 0x180019d54: imul rax, rdi
    rax = t579;

    // 0x180019d5f: sub r8, rax
    r8 = t580;

    // 0x180019d62: mov rdx, rbp
    rdx = v9488;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t581;
    *(uint8_t*)0x7fff001fee4e = t582;
    *(uint8_t*)0x7fff001fee4d = t583;
    *(uint8_t*)0x7fff001fee4c = t584;
    *(uint8_t*)0x7fff001fee4b = t585;
    *(uint8_t*)0x7fff001fee4a = t586;
    *(uint8_t*)0x7fff001fee49 = t587;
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
    *(uint8_t*)0x7fff001fee7f = t588;
    *(uint8_t*)0x7fff001fee7e = t589;
    *(uint8_t*)0x7fff001fee7d = t590;
    *(uint8_t*)0x7fff001fee7c = t591;
    *(uint8_t*)0x7fff001fee7b = t592;
    *(uint8_t*)0x7fff001fee7a = t593;
    *(uint8_t*)0x7fff001fee79 = t594;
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
    *(uint8_t*)0x7fff001fee27 = t595;
    *(uint8_t*)0x7fff001fee26 = t596;
    *(uint8_t*)0x7fff001fee25 = t597;
    *(uint8_t*)0x7fff001fee24 = t598;
    *(uint8_t*)0x7fff001fee23 = t599;
    *(uint8_t*)0x7fff001fee22 = t600;
    *(uint8_t*)0x7fff001fee21 = t601;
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
    *(uint8_t*)0x7fff001feebf = t602;
    *(uint8_t*)0x7fff001feebe = t603;
    *(uint8_t*)0x7fff001feebd = t604;
    *(uint8_t*)0x7fff001feebc = t605;
    *(uint8_t*)0x7fff001feebb = t606;
    *(uint8_t*)0x7fff001feeba = t607;
    *(uint8_t*)0x7fff001feeb9 = t608;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t609;
    *(uint8_t*)0x7fff001feec6 = t610;
    *(uint8_t*)0x7fff001feec5 = t611;
    *(uint8_t*)0x7fff001feec4 = t612;
    *(uint8_t*)0x7fff001feec3 = t613;
    *(uint8_t*)0x7fff001feec2 = t614;
    *(uint8_t*)0x7fff001feec1 = t615;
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
    *(uint8_t*)0x7fff001feee7 = t616;
    *(uint8_t*)0x7fff001feee6 = t617;
    *(uint8_t*)0x7fff001feee5 = t618;
    *(uint8_t*)0x7fff001feee4 = t619;
    *(uint8_t*)0x7fff001feee3 = t620;
    *(uint8_t*)0x7fff001feee2 = t621;
    *(uint8_t*)0x7fff001feee1 = t622;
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
    *(uint8_t*)0x7fff001feeff = t623;
    *(uint8_t*)0x7fff001feefe = t624;
    *(uint8_t*)0x7fff001feefd = t625;
    *(uint8_t*)0x7fff001feefc = t626;
    *(uint8_t*)0x7fff001feefb = t627;
    *(uint8_t*)0x7fff001feefa = t628;
    *(uint8_t*)0x7fff001feef9 = t629;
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
    *(uint8_t*)0x7fff001fef0f = t630;
    *(uint8_t*)0x7fff001fef0e = t631;
    *(uint8_t*)0x7fff001fef0d = t632;
    *(uint8_t*)0x7fff001fef0c = t633;
    *(uint8_t*)0x7fff001fef0b = t634;
    *(uint8_t*)0x7fff001fef0a = t635;
    *(uint8_t*)0x7fff001fef09 = t636;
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
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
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
    *(uint8_t*)0x7fff001fef67 = t644;
    *(uint8_t*)0x7fff001fef66 = t645;
    *(uint8_t*)0x7fff001fef65 = t646;
    *(uint8_t*)0x7fff001fef64 = t647;
    *(uint8_t*)0x7fff001fef63 = t648;
    *(uint8_t*)0x7fff001fef62 = t649;
    *(uint8_t*)0x7fff001fef61 = t650;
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
    *(uint8_t*)0x7fff001fef7f = t651;
    *(uint8_t*)0x7fff001fef7e = t652;
    *(uint8_t*)0x7fff001fef7d = t653;
    *(uint8_t*)0x7fff001fef7c = t654;
    *(uint8_t*)0x7fff001fef7b = t655;
    *(uint8_t*)0x7fff001fef7a = t656;
    *(uint8_t*)0x7fff001fef79 = t657;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t658;
    *(uint8_t*)0x7fff001fefbe = t659;
    *(uint8_t*)0x7fff001fefbd = t660;
    *(uint8_t*)0x7fff001fefbc = t661;
    *(uint8_t*)0x7fff001fefbb = t662;
    *(uint8_t*)0x7fff001fefba = t663;
    *(uint8_t*)0x7fff001fefb9 = t664;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca815: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181478c1a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181478c2b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811358b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811358d5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t665;
    *(uint8_t*)0x7fff001fed9e = t666;
    *(uint8_t*)0x7fff001fed9d = t667;
    *(uint8_t*)0x7fff001fed9c = t668;
    *(uint8_t*)0x7fff001fed9b = t669;
    *(uint8_t*)0x7fff001fed9a = t670;
    *(uint8_t*)0x7fff001fed99 = t671;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1811358e1: mov edx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x1811358e3: and edx, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x1811358e5: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t674;
    *(uint8_t*)0x7fff001fede2 = t675;
    *(uint8_t*)0x7fff001fede1 = t676;
    *(uint32_t*)0x7fff001fede0 = v2816;

    // 0x1811358e8: lea edi, [rax - 8]
    *(bytes<0>*)<sym> = t677;

    // 0x1811358eb: and edi, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x1811358f3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t679;
    *(uint8_t*)0x7fff001fee26 = t680;
    *(uint8_t*)0x7fff001fee25 = t681;
    *(uint8_t*)0x7fff001fee24 = t682;
    *(uint8_t*)0x7fff001fee23 = t683;
    *(uint8_t*)0x7fff001fee22 = t684;
    *(uint8_t*)0x7fff001fee21 = t685;
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x1811358fb: mov eax, r9d
    *(bytes<0>*)<sym> = t686;

    // 0x1811358fe: and eax, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x181135900: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t688;
    *(uint8_t*)0x7fff001fee2a = t689;
    *(uint8_t*)0x7fff001fee29 = t690;
    *(uint32_t*)0x7fff001fee28 = v2867;

    // 0x181135905: cmp edi, 0xfffff8
    *(bytes<0>*)<sym> = t691;

    // 0x18113590e: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t692;

    // 0x181135912: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t692;

    // 0x181135916: dec edx
    *(bytes<0>*)<sym> = t693;

    // 0x181135926: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t694;
    *(uint8_t*)0x7fff001fedee = t695;
    *(uint8_t*)0x7fff001feded = t696;
    *(uint8_t*)0x7fff001fedec = t697;
    *(uint8_t*)0x7fff001fedeb = t698;
    *(uint8_t*)0x7fff001fedea = t699;
    *(uint8_t*)0x7fff001fede9 = t700;
    *(uint64_t*)0x7fff001fede8 = v2929;

    // 0x18113592c: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t701;

    // 0x18113593a: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x181135941: and ebx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x181135943: not edx
    *(bytes<0>*)<sym> = t703;

    // 0x181135947: test edx, 0xffffff
    *(bytes<0>*)<sym> = t704;

    // 0x181135950: or eax, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x181135952: add eax, r14d
    *(bytes<0>*)<sym> = t706;

    // 0x181135955: dec eax
    *(bytes<0>*)<sym> = t707;

    // 0x181135977: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb4ed5cdce5a63e0c;

    // 0x181135988: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3070;

    // 0x181135a00: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t708;
    *(uint8_t*)0x7fff001fedae = t709;
    *(uint8_t*)0x7fff001fedad = t710;
    *(uint8_t*)0x7fff001fedac = t711;
    *(uint8_t*)0x7fff001fedab = t712;
    *(uint8_t*)0x7fff001fedaa = t713;
    *(uint8_t*)0x7fff001feda9 = t714;
    *(uint64_t*)0x7fff001feda8 = v3202;

    // 0x181135a14: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t715;
    *(uint8_t*)0x7fff001fedd6 = t716;
    *(uint8_t*)0x7fff001fedd5 = t717;
    *(uint8_t*)0x7fff001fedd4 = t718;
    *(uint8_t*)0x7fff001fedd3 = t719;
    *(uint8_t*)0x7fff001fedd2 = t720;
    *(uint8_t*)0x7fff001fedd1 = t721;
    *(uint64_t*)0x7fff001fedd0 = v3144;

    // 0x181135a3a: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t722;
    *(uint8_t*)0x7fff001fedf6 = t723;
    *(uint8_t*)0x7fff001fedf5 = t724;
    *(uint8_t*)0x7fff001fedf4 = t725;
    *(uint8_t*)0x7fff001fedf3 = t726;
    *(uint8_t*)0x7fff001fedf2 = t727;
    *(uint8_t*)0x7fff001fedf1 = t728;
    *(uint64_t*)0x7fff001fedf0 = v3138;

    // 0x181135a4b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t729;
    *(uint8_t*)0x7fff001feda6 = t730;
    *(uint8_t*)0x7fff001feda5 = t731;
    *(uint8_t*)0x7fff001feda4 = t732;
    *(uint8_t*)0x7fff001feda3 = t733;
    *(uint8_t*)0x7fff001feda2 = t734;
    *(uint8_t*)0x7fff001feda1 = t735;
    *(uint64_t*)0x7fff001feda0 = v3304;

    // 0x181135a6e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v3338;

    // 0x181135ab3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t743;
    *(uint8_t*)0x7fff001fed1e = t744;
    *(uint8_t*)0x7fff001fed1d = t745;
    *(uint8_t*)0x7fff001fed1c = t746;
    *(uint8_t*)0x7fff001fed1b = t747;
    *(uint8_t*)0x7fff001fed1a = t748;
    *(uint8_t*)0x7fff001fed19 = t749;
    *(uint64_t*)0x7fff001fed18 = v3427;

    // 0x181135ac2: and eax, edx
    *(bytes<0>*)<sym> = t750;

    // 0x181135ac4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t751;
    *(uint8_t*)0x7fff001fee06 = t752;
    *(uint8_t*)0x7fff001fee05 = t753;
    *(uint8_t*)0x7fff001fee04 = t754;
    *(uint8_t*)0x7fff001fee03 = t755;
    *(uint8_t*)0x7fff001fee02 = t756;
    *(uint8_t*)0x7fff001fee01 = t757;
    *(uint64_t*)0x7fff001fee00 = v3450;

    // 0x181135ad0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3468;

    // 0x181135b01: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t758;
    *(uint8_t*)0x7fff001fed16 = t759;
    *(uint8_t*)0x7fff001fed15 = t760;
    *(uint8_t*)0x7fff001fed14 = t761;
    *(uint8_t*)0x7fff001fed13 = t762;
    *(uint8_t*)0x7fff001fed12 = t763;
    *(uint8_t*)0x7fff001fed11 = t764;
    *(uint64_t*)0x7fff001fed10 = v3496;

    // 0x181135b13: add r10d, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x181135b19: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t766;
    *(uint8_t*)0x7fff001fed06 = t767;
    *(uint8_t*)0x7fff001fed05 = t768;
    *(uint8_t*)0x7fff001fed04 = t769;
    *(uint8_t*)0x7fff001fed03 = t770;
    *(uint8_t*)0x7fff001fed02 = t771;
    *(uint8_t*)0x7fff001fed01 = t772;
    *(uint64_t*)0x7fff001fed00 = v3513;

    // 0x181135b3d: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t773;

    // 0x181135b40: and esi, r13d
    *(bytes<0>*)<sym> = t774;

    // 0x181135b4b: cmp r15d, esi
    *(bytes<0>*)<sym> = t775;

    // 0x181135b52: add ebx, r13d
    *(bytes<0>*)<sym> = t776;

    // 0x181135b5a: and r15d, eax
    *(bytes<0>*)<sym> = t777;

    // 0x181135b5f: cmp r8d, r15d
    *(bytes<0>*)<sym> = t778;

    // 0x181135b68: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t777;

    // 0x181135b72: and r8d, r13d
    *(bytes<0>*)<sym> = t779;

    // 0x181135b75: or r8d, eax
    *(bytes<0>*)<sym> = t780;

    // 0x181135b78: add r8d, r10d
    *(bytes<0>*)<sym> = t781;

    // 0x181135b9e: and r13d, eax
    *(bytes<0>*)<sym> = t782;

    // 0x181135ba1: shr r13d, 0xf
    *(bytes<0>*)<sym> = t783;

    // 0x181135bb7: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t784;
    *(uint8_t*)0x7fff001fecfe = t785;
    *(uint8_t*)0x7fff001fecfd = t786;
    *(uint8_t*)0x7fff001fecfc = t787;
    *(uint8_t*)0x7fff001fecfb = t788;
    *(uint8_t*)0x7fff001fecfa = t789;
    *(uint8_t*)0x7fff001fecf9 = t790;
    *(uint64_t*)0x7fff001fecf8 = v3765;

    // 0x181135bc2: xor r8d, edx
    *(bytes<0>*)<sym> = t791;

    // 0x181135c3b: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t792;
    *(uint8_t*)0x7fff001fedde = t793;
    *(uint8_t*)0x7fff001feddd = t794;
    *(uint8_t*)0x7fff001feddc = t795;
    *(uint8_t*)0x7fff001feddb = t796;
    *(uint8_t*)0x7fff001fedda = t797;
    *(uint8_t*)0x7fff001fedd9 = t798;
    *(uint64_t*)0x7fff001fedd8 = v3873;

    // 0x181135ccf: lea ecx, [rax + 0x20]
    *(bytes<0>*)<sym> = t799;

    // 0x181135cd7: and ecx, esi
    *(bytes<0>*)<sym> = t800;

    // 0x181135cd9: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t801;

    // 0x181135cdc: adc r9d, 0
    *(bytes<0>*)<sym> = t802;

    // 0x181135cea: and eax, esi
    *(bytes<0>*)<sym> = t803;

    // 0x181135cec: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t804;

    // 0x181135cf7: movzx eax, ax
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x181135d0e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t807;
    *(uint8_t*)0x7fff001fed26 = t808;
    *(uint8_t*)0x7fff001fed25 = t809;
    *(uint8_t*)0x7fff001fed24 = t810;
    *(uint8_t*)0x7fff001fed23 = t811;
    *(uint8_t*)0x7fff001fed22 = t812;
    *(uint8_t*)0x7fff001fed21 = t813;
    *(uint64_t*)0x7fff001fed20 = v4223;

    // 0x181135d15: movzx edx, dl
    *(bytes<0>*)<sym> = t814;
    *(bytes<0>*)<sym> = t815;

    // 0x181135d18: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t816;
    *(uint8_t*)0x7fff001fee2e = t817;
    *(uint8_t*)0x7fff001fee2d = t818;
    *(uint8_t*)0x7fff001fee2c = t819;
    *(uint8_t*)0x7fff001fee2b = t820;
    *(uint8_t*)0x7fff001fee2a = t821;
    *(uint8_t*)0x7fff001fee29 = t822;
    *(uint64_t*)0x7fff001fee28 = v4243;

    // 0x181135d53: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t823;
    *(uint8_t*)0x7fff001fed0e = t824;
    *(uint8_t*)0x7fff001fed0d = t825;
    *(uint8_t*)0x7fff001fed0c = t826;
    *(uint8_t*)0x7fff001fed0b = t827;
    *(uint8_t*)0x7fff001fed0a = t828;
    *(uint8_t*)0x7fff001fed09 = t829;
    *(uint64_t*)0x7fff001fed08 = v4302;

    // 0x181135d5d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t830;
    *(uint8_t*)0x7fff001fed36 = t831;
    *(uint8_t*)0x7fff001fed35 = t832;
    *(uint8_t*)0x7fff001fed34 = t833;
    *(uint8_t*)0x7fff001fed33 = t834;
    *(uint8_t*)0x7fff001fed32 = t835;
    *(uint8_t*)0x7fff001fed31 = t836;
    *(uint64_t*)0x7fff001fed30 = v4321;

    // 0x181135d68: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x4f;
    *(uint8_t*)0x7fff001fed76 = 0x70;
    *(uint8_t*)0x7fff001fed75 = 0x64;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x37;
    *(uint8_t*)0x7fff001fed72 = 0xb3;
    *(uint8_t*)0x7fff001fed71 = 0xeb;
    *(uint64_t*)0x7fff001fed70 = v4340;

    // 0x181135d74: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t837;
    *(uint8_t*)0x7fff001fed4e = t838;
    *(uint8_t*)0x7fff001fed4d = t839;
    *(uint8_t*)0x7fff001fed4c = t840;
    *(uint8_t*)0x7fff001fed4b = t841;
    *(uint8_t*)0x7fff001fed4a = t842;
    *(uint8_t*)0x7fff001fed49 = t843;
    *(uint64_t*)0x7fff001fed48 = v4353;

    // 0x181135d80: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t844;
    *(uint8_t*)0x7fff001fed96 = t845;
    *(uint8_t*)0x7fff001fed95 = t846;
    *(uint8_t*)0x7fff001fed94 = t847;
    *(uint8_t*)0x7fff001fed93 = t848;
    *(uint8_t*)0x7fff001fed92 = t849;
    *(uint8_t*)0x7fff001fed91 = t850;
    *(uint64_t*)0x7fff001fed90 = v4366;

    // 0x181135d8f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4379;

    // 0x181135d9b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t851;
    *(uint8_t*)0x7fff001fed46 = t852;
    *(uint8_t*)0x7fff001fed45 = t853;
    *(uint8_t*)0x7fff001fed44 = t854;
    *(uint8_t*)0x7fff001fed43 = t855;
    *(uint8_t*)0x7fff001fed42 = t856;
    *(uint8_t*)0x7fff001fed41 = t857;
    *(uint64_t*)0x7fff001fed40 = v4392;

    // 0x181135dbc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t858;
    *(uint8_t*)0x7fff001fed3e = t859;
    *(uint8_t*)0x7fff001fed3d = t860;
    *(uint8_t*)0x7fff001fed3c = t861;
    *(uint8_t*)0x7fff001fed3b = t862;
    *(uint8_t*)0x7fff001fed3a = t863;
    *(uint8_t*)0x7fff001fed39 = t864;
    *(uint64_t*)0x7fff001fed38 = v4413;

    // 0x181135dc6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t865;
    *(uint8_t*)0x7fff001fed2e = t866;
    *(uint8_t*)0x7fff001fed2d = t867;
    *(uint8_t*)0x7fff001fed2c = t868;
    *(uint8_t*)0x7fff001fed2b = t869;
    *(uint8_t*)0x7fff001fed2a = t870;
    *(uint8_t*)0x7fff001fed29 = t871;
    *(uint64_t*)0x7fff001fed28 = v4432;

    // 0x181135ddb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4453;

    // 0x181135dec: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4473;

    // 0x181135df3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t872;
    *(uint8_t*)0x7fff001fed86 = t873;
    *(uint8_t*)0x7fff001fed85 = t874;
    *(uint8_t*)0x7fff001fed84 = t875;
    *(uint8_t*)0x7fff001fed83 = t876;
    *(uint8_t*)0x7fff001fed82 = t877;
    *(uint8_t*)0x7fff001fed81 = t878;
    *(uint64_t*)0x7fff001fed80 = v4492;

    // 0x181135e2a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t879;
    *(uint8_t*)0x7fff001fedc6 = t880;
    *(uint8_t*)0x7fff001fedc5 = t881;
    *(uint8_t*)0x7fff001fedc4 = t882;
    *(uint8_t*)0x7fff001fedc3 = t883;
    *(uint8_t*)0x7fff001fedc2 = t884;
    *(uint8_t*)0x7fff001fedc1 = t885;
    *(uint64_t*)0x7fff001fedc0 = v4542;

    // 0x181135e2e: mov esi, r14d
    *(bytes<0>*)<sym> = t886;

    // 0x181135e36: and esi, eax
    *(bytes<0>*)<sym> = t887;

    // 0x181135e38: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t888;
    *(uint8_t*)0x7fff001fee1a = t889;
    *(uint8_t*)0x7fff001fee19 = t890;
    *(uint32_t*)0x7fff001fee18 = v4567;

    // 0x181135e3b: mov edi, r14d
    *(bytes<0>*)<sym> = t886;

    // 0x181135e3e: neg edi
    *(bytes<0>*)<sym> = t891;

    // 0x181135e40: and edi, eax
    *(bytes<0>*)<sym> = t892;

    // 0x181135e45: sub r10d, r14d
    *(bytes<0>*)<sym> = t893;

    // 0x181135e48: and r10d, eax
    *(bytes<0>*)<sym> = t894;

    // 0x181135e53: cmp edi, r10d
    *(bytes<0>*)<sym> = t895;

    // 0x181135e60: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4521;

    // 0x181135e6b: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t896;

    // 0x181135e70: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t897;

    // 0x181135e79: and edx, esi
    *(bytes<0>*)<sym> = t898;

    // 0x181135e7b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x181135e89: mov ebx, r12d
    *(bytes<0>*)<sym> = t899;

    // 0x181135e8c: and ebx, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x181135e8f: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = t901;
    *(uint8_t*)0x7fff001fedba = t902;
    *(uint8_t*)0x7fff001fedb9 = t903;
    *(uint32_t*)0x7fff001fedb8 = v4712;

    // 0x181135e94: test edi, edi
    *(bytes<0>*)<sym> = v4594;

    // 0x181135e99: lea edi, [r12 + rbx]
    *(bytes<0>*)<sym> = t904;

    // 0x181135e9d: sub eax, edi
    *(bytes<0>*)<sym> = t905;

    // 0x181135e9f: add eax, esi
    *(bytes<0>*)<sym> = t906;

    // 0x181135ea1: neg edi
    *(bytes<0>*)<sym> = t905;

    // 0x181135ea3: and edi, r8d
    *(bytes<0>*)<sym> = t907;

    // 0x181135ea8: and esi, r8d
    *(bytes<0>*)<sym> = t908;

    // 0x181135eae: cmp edi, esi
    *(bytes<0>*)<sym> = t909;

    // 0x181135eb4: or r8d, edx
    *(bytes<0>*)<sym> = t910;

    // 0x181135ebb: test edi, edi
    *(bytes<0>*)<sym> = v4773;

    // 0x181135ec4: and esi, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x181135ec6: or esi, edx
    *(bytes<0>*)<sym> = t912;

    // 0x181135ec8: add esi, r13d
    *(bytes<0>*)<sym> = t913;

    // 0x181135ecb: sub ecx, esi
    *(bytes<0>*)<sym> = t914;

    // 0x181135ecd: add ecx, r8d
    *(bytes<0>*)<sym> = t915;

    // 0x181135ee8: and eax, ecx
    *(bytes<0>*)<sym> = t916;

    // 0x181135eea: shr eax, 0xf
    *(bytes<0>*)<sym> = t917;

    // 0x181135efb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t918;
    *(uint8_t*)0x7fff001fedce = t919;
    *(uint8_t*)0x7fff001fedcd = t920;
    *(uint8_t*)0x7fff001fedcc = t921;
    *(uint8_t*)0x7fff001fedcb = t922;
    *(uint8_t*)0x7fff001fedca = t923;
    *(uint8_t*)0x7fff001fedc9 = t924;
    *(uint64_t*)0x7fff001fedc8 = v4950;

    // 0x181135eff: mov r11d, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x181136020: movzx eax, bl
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t927;

    // 0x181136023: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t928;
    *(uint8_t*)0x7fff001fee0e = t929;
    *(uint8_t*)0x7fff001fee0d = t930;
    *(uint8_t*)0x7fff001fee0c = t931;
    *(uint8_t*)0x7fff001fee0b = t932;
    *(uint8_t*)0x7fff001fee0a = t933;
    *(uint8_t*)0x7fff001fee09 = t934;
    *(uint64_t*)0x7fff001fee08 = v5328;

    // 0x18113608f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5429;

    // 0x1811360d5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x2;
    *(uint64_t*)0x7fff001fed50 = v5516;

    // 0x181136107: sub r14d, r8d
    *(bytes<0>*)<sym> = t886;

    // 0x181136110: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5377;

    // 0x18113611f: and r14d, r10d
    *(bytes<0>*)<sym> = t935;

    // 0x181136125: cmp dword ptr [rbp - 0x18], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113612f: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181136142: add r12d, r9d
    *(bytes<0>*)<sym> = t899;

    // 0x181136148: and esi, r10d
    *(bytes<0>*)<sym> = t936;

    // 0x18113614e: cmp dword ptr [rbp - 0x78], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181136157: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113616e: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181136185: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t937;

    // 0x181136196: mov ebx, edx
    *(bytes<0>*)<sym> = t938;

    // 0x1811361a6: and edi, esi
    *(bytes<0>*)<sym> = t939;

    // 0x1811361be: shr ecx, 0xf
    *(bytes<0>*)<sym> = t940;

    // 0x1811361c1: mov edi, edx
    *(bytes<0>*)<sym> = t938;

    // 0x1811363b4: movzx esi, dl
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t942;

    // 0x1811363ce: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t943;
    *(uint8_t*)0x7fff001fedce = t944;
    *(uint8_t*)0x7fff001fedcd = t945;
    *(uint8_t*)0x7fff001fedcc = t946;
    *(uint8_t*)0x7fff001fedcb = t947;
    *(uint8_t*)0x7fff001fedca = t948;
    *(uint8_t*)0x7fff001fedc9 = t949;
    *(uint64_t*)0x7fff001fedc8 = v6477;

    // 0x18113640b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t950;
    *(uint8_t*)0x7fff001fedbe = t951;
    *(uint8_t*)0x7fff001fedbd = t952;
    *(uint8_t*)0x7fff001fedbc = t953;
    *(uint8_t*)0x7fff001fedbb = t954;
    *(uint8_t*)0x7fff001fedba = t955;
    *(uint8_t*)0x7fff001fedb9 = t956;
    *(uint64_t*)0x7fff001fedb8 = v6575;

    // 0x18113640f: and r8d, edx
    *(bytes<0>*)<sym> = t957;

    // 0x181136412: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t958;
    *(uint8_t*)0x7fff001fedf6 = t959;
    *(uint8_t*)0x7fff001fedf5 = t960;
    *(uint8_t*)0x7fff001fedf4 = t961;
    *(uint8_t*)0x7fff001fedf3 = t962;
    *(uint8_t*)0x7fff001fedf2 = t963;
    *(uint8_t*)0x7fff001fedf1 = t964;
    *(uint64_t*)0x7fff001fedf0 = v6594;

    // 0x181136431: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t965;
    *(uint8_t*)0x7fff001fee1e = t966;
    *(uint8_t*)0x7fff001fee1d = t967;
    *(uint8_t*)0x7fff001fee1c = t968;
    *(uint8_t*)0x7fff001fee1b = t969;
    *(uint8_t*)0x7fff001fee1a = t970;
    *(uint8_t*)0x7fff001fee19 = t971;
    *(uint64_t*)0x7fff001fee18 = v6642;

    // 0x18113650a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6880;

    // 0x18113655a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39560d77bd4a201e;

    // 0x1811365db: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t972;
    *(uint8_t*)0x7fff001fee1e = t973;
    *(uint8_t*)0x7fff001fee1d = t974;
    *(uint8_t*)0x7fff001fee1c = t975;
    *(uint8_t*)0x7fff001fee1b = t976;
    *(uint8_t*)0x7fff001fee1a = t977;
    *(uint8_t*)0x7fff001fee19 = t978;
    *(uint64_t*)0x7fff001fee18 = v7157;

    // 0x1811365f2: movzx eax, al
    *(bytes<0>*)<sym> = t979;
    *(bytes<0>*)<sym> = t980;

    // 0x1811365fb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t981;
    *(uint8_t*)0x7fff001fee16 = t982;
    *(uint8_t*)0x7fff001fee15 = t983;
    *(uint8_t*)0x7fff001fee14 = t984;
    *(uint8_t*)0x7fff001fee13 = t985;
    *(uint8_t*)0x7fff001fee12 = t986;
    *(uint8_t*)0x7fff001fee11 = t987;
    *(uint64_t*)0x7fff001fee10 = v7180;

    // 0x181136680: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t988;

    // 0x18113668c: movzx eax, al
    *(bytes<0>*)<sym> = t989;
    *(bytes<0>*)<sym> = t990;

    // 0x18113668f: and eax, edi
    *(bytes<0>*)<sym> = t991;

    // 0x1811366bc: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7296;

    // 0x1811366c7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t992;
    *(uint8_t*)0x7fff001fed96 = t993;
    *(uint8_t*)0x7fff001fed95 = t994;
    *(uint8_t*)0x7fff001fed94 = t995;
    *(uint8_t*)0x7fff001fed93 = t996;
    *(uint8_t*)0x7fff001fed92 = t997;
    *(uint8_t*)0x7fff001fed91 = t998;
    *(uint64_t*)0x7fff001fed90 = v7449;

    // 0x18113674b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t999;
    *(uint8_t*)0x7fff001fed9e = t1000;
    *(uint8_t*)0x7fff001fed9d = t1001;
    *(uint8_t*)0x7fff001fed9c = t1002;
    *(uint8_t*)0x7fff001fed9b = t1003;
    *(uint8_t*)0x7fff001fed9a = t1004;
    *(uint8_t*)0x7fff001fed99 = t1005;
    *(uint64_t*)0x7fff001fed98 = v7611;

    // 0x181136756: mov edi, r14d
    *(bytes<0>*)<sym> = t1006;

    // 0x18113675e: and edi, eax
    *(bytes<0>*)<sym> = t1007;

    // 0x181136760: lea r8d, [r14 + 0x10]
    *(bytes<0>*)<sym> = t1008;

    // 0x181136764: and r8d, eax
    *(bytes<0>*)<sym> = t1009;

    // 0x18113676e: mov ecx, r13d
    *(bytes<0>*)<sym> = t1010;

    // 0x181136771: and ecx, eax
    *(bytes<0>*)<sym> = t1011;

    // 0x181136775: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = t1012;
    *(uint8_t*)0x7fff001fedaa = t1013;
    *(uint8_t*)0x7fff001feda9 = t1014;
    *(uint32_t*)0x7fff001feda8 = v7668;

    // 0x181136780: cmp r8d, edi
    *(bytes<0>*)<sym> = t1015;

    // 0x181136783: mov eax, r13d
    *(bytes<0>*)<sym> = t1010;

    // 0x181136786: adc eax, 0
    *(bytes<0>*)<sym> = t1016;

    // 0x181136792: and ecx, ebx
    *(bytes<0>*)<sym> = t1017;

    // 0x18113679b: cmp ecx, edx
    *(bytes<0>*)<sym> = t1018;

    // 0x18113679d: mov eax, r11d
    *(bytes<0>*)<sym> = t1019;

    // 0x1811367a4: movzx eax, ax
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x18113684d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t1022;
    *(uint8_t*)0x7fff001fedde = t1023;
    *(uint8_t*)0x7fff001feddd = t1024;
    *(uint8_t*)0x7fff001feddc = t1025;
    *(uint8_t*)0x7fff001feddb = t1026;
    *(uint8_t*)0x7fff001fedda = t1027;
    *(uint8_t*)0x7fff001fedd9 = t1028;
    *(uint64_t*)0x7fff001fedd8 = v7922;

    // 0x181136851: lea r10d, [rax + r14]
    *(bytes<0>*)<sym> = t1029;

    // 0x18113685b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t1030;
    *(uint8_t*)0x7fff001fedd6 = t1031;
    *(uint8_t*)0x7fff001fedd5 = t1032;
    *(uint8_t*)0x7fff001fedd4 = t1033;
    *(uint8_t*)0x7fff001fedd3 = t1034;
    *(uint8_t*)0x7fff001fedd2 = t1035;
    *(uint8_t*)0x7fff001fedd1 = t1036;
    *(uint64_t*)0x7fff001fedd0 = v7942;

    // 0x181136867: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1037;
    *(uint8_t*)0x7fff001fee26 = t1038;
    *(uint8_t*)0x7fff001fee25 = t1039;
    *(uint8_t*)0x7fff001fee24 = t1040;
    *(uint8_t*)0x7fff001fee23 = t1041;
    *(uint8_t*)0x7fff001fee22 = t1042;
    *(uint8_t*)0x7fff001fee21 = t1043;
    *(uint64_t*)0x7fff001fee20 = v7963;

    // 0x181136878: and r10d, ebx
    *(bytes<0>*)<sym> = t1044;

    // 0x181136885: cmp edi, r10d
    *(bytes<0>*)<sym> = t1045;

    // 0x18113689e: mov qword ptr [r15 + rdi], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v8032;

    // 0x1811368a2: add r9d, r8d
    *(bytes<0>*)<sym> = t1046;

    // 0x1811368a5: add r13d, r9d
    *(bytes<0>*)<sym> = t1047;

    // 0x1811368a8: and ebx, r13d
    *(bytes<0>*)<sym> = t1048;

    // 0x1811368b6: add eax, r11d
    *(bytes<0>*)<sym> = t1049;

    // 0x1811368bb: cmp dword ptr [rbp - 0x88], ebx
    *(bytes<0>*)<sym> = t1050;

    // 0x1811368cc: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t1051;
    *(uint8_t*)0x7fff001fee46 = t1052;
    *(uint8_t*)0x7fff001fee45 = t1053;
    *(uint8_t*)0x7fff001fee44 = t1054;
    *(uint8_t*)0x7fff001fee43 = t1055;
    *(uint8_t*)0x7fff001fee42 = t1056;
    *(uint8_t*)0x7fff001fee41 = t1057;
    *(uint64_t*)0x7fff001fee40 = v8120;

    // 0x1811368cf: mov qword ptr [rdi + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t1058;
    *(uint8_t*)0x7fff001fee7e = t1059;
    *(uint8_t*)0x7fff001fee7d = t1060;
    *(uint8_t*)0x7fff001fee7c = t1061;
    *(uint8_t*)0x7fff001fee7b = t1062;
    *(uint8_t*)0x7fff001fee7a = t1063;
    *(uint8_t*)0x7fff001fee79 = t1064;
    *(uint64_t*)0x7fff001fee78 = v7298;

    // 0x1811368da: mov qword ptr [rdi + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t1065;
    *(uint8_t*)0x7fff001feebe = t1066;
    *(uint8_t*)0x7fff001feebd = t1067;
    *(uint8_t*)0x7fff001feebc = t1068;
    *(uint8_t*)0x7fff001feebb = t1069;
    *(uint8_t*)0x7fff001feeba = t1070;
    *(uint8_t*)0x7fff001feeb9 = t1071;
    *(uint64_t*)0x7fff001feeb8 = v8144;

    // 0x1811368e5: mov qword ptr [rdi + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t1072;
    *(uint8_t*)0x7fff001feec6 = t1073;
    *(uint8_t*)0x7fff001feec5 = t1074;
    *(uint8_t*)0x7fff001feec4 = t1075;
    *(uint8_t*)0x7fff001feec3 = t1076;
    *(uint8_t*)0x7fff001feec2 = t1077;
    *(uint8_t*)0x7fff001feec1 = t1078;
    *(uint64_t*)0x7fff001feec0 = v8157;

    // 0x1811368f2: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t1079;

    // 0x1811368fd: and edi, r8d
    *(bytes<0>*)<sym> = t1080;

    // 0x181136900: or edi, esi
    *(bytes<0>*)<sym> = t1081;

    // 0x181136902: add edi, eax
    *(bytes<0>*)<sym> = t1082;

    // 0x18113695b: mov eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t988;

    // 0x181136964: movzx eax, al
    *(bytes<0>*)<sym> = t1083;
    *(bytes<0>*)<sym> = t1084;

    // 0x181136976: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1085;
    *(uint8_t*)0x7fff001fede6 = t1086;
    *(uint8_t*)0x7fff001fede5 = t1087;
    *(uint8_t*)0x7fff001fede4 = t1088;
    *(uint8_t*)0x7fff001fede3 = t1089;
    *(uint8_t*)0x7fff001fede2 = t1090;
    *(uint8_t*)0x7fff001fede1 = t1091;
    *(uint64_t*)0x7fff001fede0 = v8317;

    // 0x1811369a2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t1092;
    *(uint8_t*)0x7fff001fedee = t1093;
    *(uint8_t*)0x7fff001feded = t1094;
    *(uint8_t*)0x7fff001fedec = t1095;
    *(uint8_t*)0x7fff001fedeb = t1096;
    *(uint8_t*)0x7fff001fedea = t1097;
    *(uint8_t*)0x7fff001fede9 = t1098;
    *(uint64_t*)0x7fff001fede8 = v8386;

    // 0x1811369b4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t1099;
    *(uint8_t*)0x7fff001fed86 = t1100;
    *(uint8_t*)0x7fff001fed85 = t1101;
    *(uint8_t*)0x7fff001fed84 = t1102;
    *(uint8_t*)0x7fff001fed83 = t1103;
    *(uint8_t*)0x7fff001fed82 = t1104;
    *(uint8_t*)0x7fff001fed81 = t1105;
    *(uint64_t*)0x7fff001fed80 = v8419;

    // 0x181136a03: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8494;

    // 0x181136a61: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t1106;
    *(uint8_t*)0x7fff001fee06 = t1107;
    *(uint8_t*)0x7fff001fee05 = t1108;
    *(uint8_t*)0x7fff001fee04 = t1109;
    *(uint8_t*)0x7fff001fee03 = t1110;
    *(uint8_t*)0x7fff001fee02 = t1111;
    *(uint8_t*)0x7fff001fee01 = t1112;
    *(uint64_t*)0x7fff001fee00 = v8563;

    // 0x181136a7a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t1113;
    *(uint8_t*)0x7fff001fee16 = t1114;
    *(uint8_t*)0x7fff001fee15 = t1115;
    *(uint8_t*)0x7fff001fee14 = t1116;
    *(uint8_t*)0x7fff001fee13 = t1117;
    *(uint8_t*)0x7fff001fee12 = t1118;
    *(uint8_t*)0x7fff001fee11 = t1119;
    *(uint64_t*)0x7fff001fee10 = v8604;

    // 0x181136aad: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8663;

    // 0x181136ae5: mov qword ptr [rcx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t1120;
    *(uint8_t*)0x7fff001feefe = t1121;
    *(uint8_t*)0x7fff001feefd = t1122;
    *(uint8_t*)0x7fff001feefc = t1123;
    *(uint8_t*)0x7fff001feefb = t1124;
    *(uint8_t*)0x7fff001feefa = t1125;
    *(uint8_t*)0x7fff001feef9 = t1126;
    *(uint64_t*)0x7fff001feef8 = v8743;

    // 0x181136b19: mov qword ptr [rcx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t1127;
    *(uint8_t*)0x7fff001fef0e = t1128;
    *(uint8_t*)0x7fff001fef0d = t1129;
    *(uint8_t*)0x7fff001fef0c = t1130;
    *(uint8_t*)0x7fff001fef0b = t1131;
    *(uint8_t*)0x7fff001fef0a = t1132;
    *(uint8_t*)0x7fff001fef09 = t1133;
    *(uint64_t*)0x7fff001fef08 = v8810;

    // 0x181136b5a: mov qword ptr [rcx + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8885;

    // 0x181136b9b: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1134;
    *(uint8_t*)0x7fff001fefde = t1135;
    *(uint8_t*)0x7fff001fefdd = t1136;
    *(uint8_t*)0x7fff001fefdc = t1137;
    *(uint8_t*)0x7fff001fefdb = t1138;
    *(uint8_t*)0x7fff001fefda = t1139;
    *(uint8_t*)0x7fff001fefd9 = t1140;
    *(uint64_t*)0x7fff001fefd8 = v8968;

    // 0x1803df37b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1803df380;

    // 0x1803df388: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1803df38d;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t1141;
    *(uint8_t*)0x7fff001feff6 = t1142;
    *(uint8_t*)0x7fff001feff5 = t1143;
    *(uint8_t*)0x7fff001feff4 = t1144;
    *(uint8_t*)0x7fff001feff3 = t1145;
    *(uint8_t*)0x7fff001feff2 = t1146;
    *(uint8_t*)0x7fff001feff1 = t1147;
    *(uint64_t*)0x7fff001feff0 = v9095;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t1148;
    *(uint8_t*)0x7fff001fefee = t1149;
    *(uint8_t*)0x7fff001fefed = t1150;
    *(uint8_t*)0x7fff001fefec = t1151;
    *(uint8_t*)0x7fff001fefeb = t1152;
    *(uint8_t*)0x7fff001fefea = t1153;
    *(uint8_t*)0x7fff001fefe9 = t1154;
    *(uint64_t*)0x7fff001fefe8 = v9099;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t1155;
    *(uint8_t*)0x7fff001fefe6 = t1156;
    *(uint8_t*)0x7fff001fefe5 = t1157;
    *(uint8_t*)0x7fff001fefe4 = t1158;
    *(uint8_t*)0x7fff001fefe3 = t1159;
    *(uint8_t*)0x7fff001fefe2 = t1160;
    *(uint8_t*)0x7fff001fefe1 = t1161;
    *(uint64_t*)0x7fff001fefe0 = v9119;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9109;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1162;
    *(uint8_t*)0x7fff001fefd6 = t1163;
    *(uint8_t*)0x7fff001fefd5 = t1164;
    *(uint8_t*)0x7fff001fefd4 = t1165;
    *(uint8_t*)0x7fff001fefd3 = t1166;
    *(uint8_t*)0x7fff001fefd2 = t1167;
    *(uint8_t*)0x7fff001fefd1 = t1168;
    *(uint64_t*)0x7fff001fefd0 = v9115;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t1169;
    *(uint8_t*)0x7fff001fefce = t1170;
    *(uint8_t*)0x7fff001fefcd = t1171;
    *(uint8_t*)0x7fff001fefcc = t1172;
    *(uint8_t*)0x7fff001fefcb = t1173;
    *(uint8_t*)0x7fff001fefca = t1174;
    *(uint8_t*)0x7fff001fefc9 = t1175;
    *(uint64_t*)0x7fff001fefc8 = v9073;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1176;
    *(uint8_t*)0x7fff001fefc6 = t1177;
    *(uint8_t*)0x7fff001fefc5 = t1178;
    *(uint8_t*)0x7fff001fefc4 = t1179;
    *(uint8_t*)0x7fff001fefc3 = t1180;
    *(uint8_t*)0x7fff001fefc2 = t1181;
    *(uint8_t*)0x7fff001fefc1 = t1182;
    *(uint64_t*)0x7fff001fefc0 = v9129;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1183;
    *(uint8_t*)0x7fff001fefbe = t1184;
    *(uint8_t*)0x7fff001fefbd = t1185;
    *(uint8_t*)0x7fff001fefbc = t1186;
    *(uint8_t*)0x7fff001fefbb = t1187;
    *(uint8_t*)0x7fff001fefba = t1188;
    *(uint8_t*)0x7fff001fefb9 = t1189;
    *(uint64_t*)0x7fff001fefb8 = v9107;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9261;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9261;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t1190;
    *(uint8_t*)0x7fff001fefb6 = t1191;
    *(uint8_t*)0x7fff001fefb5 = t1192;
    *(uint8_t*)0x7fff001fefb4 = t1193;
    *(uint8_t*)0x7fff001fefb3 = t1194;
    *(uint8_t*)0x7fff001fefb2 = t1195;
    *(uint8_t*)0x7fff001fefb1 = t1196;
    *(uint64_t*)0x7fff001fefb0 = v9255;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9360;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t1197;
    *(uint8_t*)0x7fff001fef86 = t1198;
    *(uint8_t*)0x7fff001fef85 = t1199;
    *(uint8_t*)0x7fff001fef84 = t1200;
    *(uint8_t*)0x7fff001fef83 = t1201;
    *(uint8_t*)0x7fff001fef82 = t1202;
    *(uint8_t*)0x7fff001fef81 = t1203;
    *(uint64_t*)0x7fff001fef80 = v9257;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t1204;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9379;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t1205;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1206;
    *(uint8_t*)0x7fff001fefa6 = t1207;
    *(uint8_t*)0x7fff001fefa5 = t1208;
    *(uint8_t*)0x7fff001fefa4 = t1209;
    *(uint8_t*)0x7fff001fefa3 = t1210;
    *(uint8_t*)0x7fff001fefa2 = t1211;
    *(uint8_t*)0x7fff001fefa1 = t1212;
    *(uint64_t*)0x7fff001fefa0 = v9101;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1213;
    *(uint8_t*)0x0 = t1213;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1214;
    *(uint8_t*)0x0 = t1214;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1215;
    *(uint8_t*)0x0 = t1215;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1216;
    *(uint8_t*)0x0 = t1216;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1217;
    *(uint8_t*)0x0 = t1217;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1218;
    *(uint8_t*)0x0 = t1218;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1219;
    *(uint8_t*)0x0 = t1219;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1220;
    *(uint8_t*)0x0 = t1220;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1221;
    *(uint8_t*)0x0 = t1221;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1222;
    *(uint8_t*)0x0 = t1222;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1223;
    *(uint8_t*)0x0 = t1223;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1224;
    *(uint8_t*)0x0 = t1224;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1225;
    *(uint8_t*)0x0 = t1225;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1226;
    *(uint8_t*)0x0 = t1226;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1227;
    *(uint8_t*)0x0 = t1227;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1228;
    *(uint8_t*)0x0 = t1228;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1229;
    *(uint8_t*)0x0 = t1229;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1230;
    *(uint8_t*)0x0 = t1230;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1231;
    *(uint8_t*)0x0 = t1231;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1232;
    *(uint8_t*)0x0 = t1232;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1233;
    *(uint8_t*)0x0 = t1233;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1234;
    *(uint8_t*)0x0 = t1234;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1235;
    *(uint8_t*)0x0 = t1235;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1236;
    *(uint8_t*)0x0 = t1236;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1237;
    *(uint8_t*)0x0 = t1237;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1238;
    *(uint8_t*)0x0 = t1238;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1239;
    *(uint8_t*)0x0 = t1239;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1240;
    *(uint8_t*)0x0 = t1240;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1241;
    *(uint8_t*)0x0 = t1241;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1242;
    *(uint8_t*)0x0 = t1242;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1243;
    *(uint8_t*)0x0 = t1243;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1244;
    *(uint8_t*)0x0 = t1244;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1245;
    *(uint8_t*)0x0 = t1245;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1246;
    *(uint8_t*)0x0 = t1246;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1247;
    *(uint8_t*)0x0 = t1247;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1248;
    *(uint8_t*)0x0 = t1248;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1249;
    *(uint8_t*)0x0 = t1249;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1250;
    *(uint8_t*)0x0 = t1250;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1251;
    *(uint8_t*)0x0 = t1251;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1252;
    *(uint8_t*)0x0 = t1252;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1253;
    *(uint8_t*)0x0 = t1253;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1254;
    *(uint8_t*)0x0 = t1254;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1255;
    *(uint8_t*)0x0 = t1255;
```
