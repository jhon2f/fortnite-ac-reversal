# Devirtualized pseudocode — chain driver_14039ffdf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039ffdf` |
| seed | `0x52242340cde7502a` |
| insns_emulated | `2369` |
| expected_insns | `2308` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14047fc6b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2110 |
| raw mem_writes | 2332 |
| stmts after lifting | 4442 |
| constant-only writes before fold | 2428 |
| constant-only writes after fold  | 2428 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 1663 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0b0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2900 - v2805)
    t2 = (v2902 - v2882)
    t3 = (v2929 + v2921)
    t4 = zext<?>(v2939)
    t5 = (v2944 ^ v2942)
    t6 = (v2948 * v2942)
    t7 = (v2959 >> 0x3c)
    t8 = (v2985 >> 0x2a)
    t9 = zext<?>(v2996)
   t10 = (v2989 >> (zext<64>(extract<7:0>(v2961)) & 0x3f))
   t11 = (v2999 ^ v2955)
   t12 = (v3015 ^ v3013)
   t13 = (v3017 * v3013)
   t14 = (v3028 >> 0x3c)
   t15 = (v3037 >> 0x2a)
   t16 = zext<?>(v3048)
   t17 = (v3041 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
   t18 = (v3006 * v2942)
   t19 = (v3051 ^ v3024)
   t20 = (v3062 * v3013)
   t21 = (v3058 ^ v3069)
   t22 = (v3084 ^ v3082)
   t23 = (v3086 * v3082)
   t24 = (v3097 >> 0x3c)
   t25 = (v3106 >> 0x2a)
   t26 = zext<?>(v3117)
   t27 = (v3110 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t28 = (v3127 ^ v3073)
   t29 = (v3120 ^ v3093)
   t30 = (v3136 * v3082)
   t31 = (v3143 ^ v3080)
   t32 = (v3167 ^ v3165)
   t33 = (v3169 * v3165)
   t34 = (v3180 >> 0x3c)
   t35 = (v3189 >> 0x2a)
   t36 = zext<?>(v3200)
   t37 = (v3193 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t38 = (v3210 ^ v3147)
   t39 = (v3203 ^ v3176)
   t40 = (v3219 * v3165)
   t41 = (v3226 ^ v3080)
   t42 = concat(0x0, ((v3252 == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v3080), ((v3252 == 0) ? 0x1 : 0x0))
   t44 = (v3212 | v3129)
   t45 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v3147), ((v3281 == 0) ? 0x1 : 0x0))
   t47 = (v3296 ^ v3294)
   t48 = (v3298 * v3294)
   t49 = (v3309 >> 0x3c)
   t50 = (v3318 >> 0x2a)
   t51 = zext<?>(v3329)
   t52 = (v3322 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
   t53 = (v3352 ^ v3350)
   t54 = (v3356 * v3350)
   t55 = (v3367 >> 0x3c)
   t56 = (v3376 >> 0x2a)
   t57 = zext<?>(v3387)
   t58 = (v3380 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t59 = (v3332 ^ v3305)
   t60 = (v3397 * v3294)
   t61 = (v3390 ^ v3363)
   t62 = (v3408 * v3350)
   t63 = (v3415 ^ v3404)
   t64 = (v3439 ^ v3426)
   t65 = (v3441 * v3426)
   t66 = (v3452 >> 0x3c)
   t67 = (v3461 >> 0x2a)
   t68 = zext<?>(v3472)
   t69 = (v3465 >> (zext<64>(extract<7:0>(v3454)) & 0x3f))
   t70 = (v3482 ^ v3419)
   t71 = (v3475 ^ v3448)
   t72 = (v3491 * v3426)
   t73 = (v3498 ^ v3404)
   t74 = (v3509 ^ v3502)
   t75 = (v3511 | v3484)
   t76 = (v3540 ^ v3538)
   t77 = (v3542 * v3538)
   t78 = (v3553 >> 0x3c)
   t79 = (v3562 >> 0x2a)
   t80 = zext<?>(v3573)
   t81 = (v3566 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
   t82 = (v3576 ^ v3549)
   t83 = (v3583 * v3538)
   t84 = (v3590 ^ v3404)
   t85 = concat(extract<63:8>(v3147), (((v3281 == 0) ? 0x1 : 0x0) | ((v3252 == 0) ? 0x1 : 0x0)))
   t86 = (v3608 ^ v3594)
   t87 = concat(0x0, ((v3622 == 1) ? 0x1 : 0x0))
   t88 = (v3617 | v3525)
   t89 = concat(0x0, ((v3645 == 0) ? 0x1 : 0x0))
   t90 = zext<?>(v3651)
   t91 = zext<?>(v3654)
   t92 = zext<?>(v3662)
   t93 = zext<?>(v3665)
   t94 = zext<?>(v3675)
   t95 = zext<?>(v3682)
   t96 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v3707)
   t98 = zext<?>(v3718)
   t99 = zext<?>(v3721)
  t100 = concat(extract<63:8>(v3722), ((v3731 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v3708), ((v3744 == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, (((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, (((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)))
  t105 = concat(0x0, ((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1))
  t106 = concat(0x0, (((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20))
  t107 = concat(0x0, ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5))
  t108 = zext<?>(v3791)
  t109 = zext<?>(v3794)
  t110 = concat(extract<63:8>(v3802), (extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)))
  t111 = concat(extract<63:8>(v3802), ((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)))
  t112 = concat(extract<63:8>(v3802), (((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)))
  t113 = zext<?>(v3829)
  t114 = concat(extract<63:8>(v3830), ((((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) ^ 0x1))
  t115 = zext<?>(v3840)
  t116 = zext<?>(v3843)
  t117 = (v3866 - v3862)
  t118 = (v2882 + v3868)
  t119 = (v3884 + v3876)
  t120 = zext<?>(v3895)
  t121 = (v3896 | v3844)
  t122 = (v2931 * v3909)
  t123 = (v3886 + v3916)
  t124 = (v3952 - v3943)
  t125 = (v3962 + v3954)
  t126 = (v3972 + v3864)
  t127 = (v3974 + v3943)
  t128 = (v3964 * v3909)
  t129 = (v3982 - v3862)
  t130 = (v4005 + v4001)
  t131 = (v4041 - v4034)
  t132 = (v4051 + v4043)
  t133 = (v4034 + v3868)
  t134 = (v4069 + v4061)
  t135 = (v4053 * v3909)
  t136 = (v4071 + v4079)
  t137 = (v4111 - v4104)
  t138 = (v4121 + v4113)
  t139 = (v4104 + v3868)
  t140 = (v4139 + v4131)
  t141 = (v4123 * v3909)
  t142 = (v4141 + v4149)
  t143 = (v4181 - v4174)
  t144 = (v4191 + v4183)
  t145 = (v4174 + v3868)
  t146 = (v4209 + v4201)
  t147 = (v4193 * v3909)
  t148 = (v4211 + v4219)
  t149 = (v4240 - v4233)
  t150 = (v4250 + v4242)
  t151 = (v4252 * v3909)
  t152 = (v3909 * v3950)
  t153 = (v4264 + v3868)
  t154 = (v3868 + v4233)
  t155 = (v4276 + v4284)
  t156 = (v4286 + v4260)
  t157 = (v4358 ^ v4354)
  t158 = (v4360 * v4354)
  t159 = (v4371 >> 0x3c)
  t160 = (v4380 >> 0x2a)
  t161 = zext<?>(v4393)
  t162 = (v4386 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
  t163 = (v4396 ^ v4367)
  t164 = (v4403 * v4354)
  t165 = (v4416 ^ v4414)
  t166 = (v4418 * v4414)
  t167 = (v4429 >> 0x3c)
  t168 = (v4438 >> 0x2a)
  t169 = zext<?>(v4449)
  t170 = (v4442 >> (zext<64>(extract<7:0>(v4431)) & 0x3f))
  t171 = (v4452 ^ v4425)
  t172 = (v4459 * v4414)
  t173 = (v4493 + v3864)
  t174 = (v4521 + v4500)
  t175 = (v4542 - v4500)
  t176 = (v4563 + v4544)
  t177 = (v4410 ^ v4466)
  t178 = (v4778 ^ v4771)
  t179 = concat(0x0, ((v4792 == 0) ? 0x1 : 0x0))
  t180 = (v4811 ^ v4807)
  t181 = (v4813 * v4807)
  t182 = (v4824 >> 0x3c)
  t183 = (v4833 >> 0x2a)
  t184 = zext<?>(v4844)
  t185 = (v4837 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
  t186 = (v4847 ^ v4820)
  t187 = (v4854 * v4807)
  t188 = (v4861 ^ v4769)
  t189 = (v4883 ^ v4865)
  t190 = concat(0x0, ((v4897 == 0) ? 0x1 : 0x0))
  t191 = (v4892 | v4787)
  t192 = concat(0x0, ((v4924 == 1) ? 0x1 : 0x0))
  t193 = (v4930 ^ v4928)
  t194 = (v4932 * v4928)
  t195 = (v4943 >> 0x3c)
  t196 = (v4952 >> 0x2a)
  t197 = zext<?>(v4965)
  t198 = (v4958 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
  t199 = (v4968 ^ v4939)
  t200 = (v4975 * v4928)
  t201 = (v4982 ^ v4769)
  t202 = concat(0x0, ((v5008 == 0) ? 0x1 : 0x0))
  t203 = concat(0x0, ((v5008 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v5027)
  t205 = zext<?>(v5048)
  t206 = (v4519 - v5067)
  t207 = (v5069 + v5079)
  t208 = (v5028 * v4335)
  t209 = (v5086 - v5094)
  t210 = (v5117 + v5109)
  t211 = (v5129 ^ v5127)
  t212 = (v5131 * v5127)
  t213 = (v5142 >> 0x3c)
  t214 = (v5151 >> 0x2a)
  t215 = zext<?>(v5162)
  t216 = (v5155 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
  t217 = (v5165 ^ v5138)
  t218 = (v5181 ^ v5179)
  t219 = (v5183 * v5179)
  t220 = (v5194 >> 0x3c)
  t221 = (v5203 >> 0x2a)
  t222 = zext<?>(v5214)
  t223 = (v5207 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
  t224 = (v5172 * v5127)
  t225 = (v5217 ^ v5190)
  t226 = (v5228 * v5179)
  t227 = (v5119 * v5049)
  t228 = (v5235 ^ v5224)
  t229 = concat(0x0, ((v5265 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v5269)
  t231 = (v5281 ^ v5279)
  t232 = (v5283 * v5279)
  t233 = (v5294 >> 0x3c)
  t234 = (v5303 >> 0x2a)
  t235 = zext<?>(v5314)
  t236 = (v5307 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
  t237 = (v5317 ^ v5290)
  t238 = (v5324 * v5279)
  t239 = (v5331 ^ v5224)
  t240 = concat(0x0, ((v5368 == 1) ? 0x1 : 0x0))
  t241 = (v5387 ^ v5385)
  t242 = (v5389 * v5385)
  t243 = (v5400 >> 0x3c)
  t244 = (v5409 >> 0x2a)
  t245 = zext<?>(v5420)
  t246 = (v5413 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t247 = (v5423 ^ v5396)
  t248 = (v5430 * v5385)
  t249 = zext<?>(v5441)
  t250 = concat(extract<63:8>(v5442), (((v5368 == 1) ? 0x1 : 0x0) & ((v5265 == 1) ? 0x1 : 0x0)))
  t251 = (v5437 ^ v5224)
  t252 = concat(0x0, ((v5473 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v5477)
  t254 = (v5489 ^ v5487)
  t255 = (v5491 * v5487)
  t256 = (v5502 >> 0x3c)
  t257 = (v5511 >> 0x2a)
  t258 = zext<?>(v5522)
  t259 = (v5515 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
  t260 = (v5525 ^ v5498)
  t261 = (v5532 * v5487)
  t262 = (v5545 ^ v5543)
  t263 = (v5549 * v5543)
  t264 = (v5560 >> 0x3c)
  t265 = (v5569 >> 0x2a)
  t266 = zext<?>(v5580)
  t267 = (v5573 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
  t268 = (v5583 ^ v5556)
  t269 = (v5590 * v5543)
  t270 = zext<?>(v5602)
  t271 = zext<?>(v5605)
  t272 = (v5597 ^ v5539)
  t273 = concat(0x0, ((v5635 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v5760)
  t275 = (v5772 ^ v5770)
  t276 = (v5774 * v5770)
  t277 = (v5785 >> 0x3c)
  t278 = (v5794 >> 0x2a)
  t279 = zext<?>(v5809)
  t280 = (v5802 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
  t281 = (v5812 ^ v5781)
  t282 = (v5845 * v5770)
  t283 = (v5852 ^ v5539)
  t284 = concat(0x0, ((v5889 == 1) ? 0x1 : 0x0))
  t285 = (v5906 ^ v5904)
  t286 = (v5908 * v5904)
  t287 = (v5919 >> 0x3c)
  t288 = (v5928 >> 0x2a)
  t289 = zext<?>(v5939)
  t290 = (v5932 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
  t291 = (v5942 ^ v5915)
  t292 = (v5977 * v5904)
  t293 = zext<?>(v5988)
  t294 = concat(extract<63:8>(v5989), (((v5889 == 1) ? 0x1 : 0x0) & ((v5635 == 1) ? 0x1 : 0x0)))
  t295 = (v5984 ^ v5539)
  t296 = concat(0x0, ((v6013 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v6027)
  t298 = zext<?>(v6030)
  t299 = zext<?>(v6038)
  t300 = (v6039 * v4335)
  t301 = (v6046 - v6050)
  t302 = (v6060 - v6062)
  t303 = (v6064 + v6050)
  t304 = (v6052 - v5239)
  t305 = (v6072 + v5239)
  t306 = (v6098 + v6096)
  t307 = (v6080 * v6108)
  t308 = (v6100 + v6110)
  t309 = (v6062 + v2805)
  t310 = (v6213 * v5606)
  t311 = (v6225 + v6221)
  t312 = (v6177 * v5049)
  t313 = (v6233 - v6241)
  t314 = (v6253 + v6245)
  t315 = (v6280 + v6241)
  t316 = (v6309 + v6301)
  t317 = (v6255 * v6108)
  t318 = (v6311 + v6319)
  t319 = (v6898 ^ v6894)
  t320 = (v6900 * v6894)
  t321 = (v6911 >> 0x3c)
  t322 = (v6920 >> 0x2a)
  t323 = zext<?>(v6933)
  t324 = (v6926 >> (zext<64>(extract<7:0>(v6913)) & 0x3f))
  t325 = (v6936 ^ v6907)
  t326 = (v6954 * v6894)
  t327 = (v6961 ^ v4769)
  t328 = (v7035 + v7027)
  t329 = (v7049 ^ v7045)
  t330 = (v7051 * v7045)
  t331 = (v7062 >> 0x3c)
  t332 = (v7071 >> 0x2a)
  t333 = zext<?>(v7084)
  t334 = (v7077 >> (zext<64>(extract<7:0>(v7064)) & 0x3f))
  t335 = (v7087 ^ v7058)
  t336 = (v7094 * v7045)
  t337 = (v7107 ^ v7105)
  t338 = (v7111 * v7105)
  t339 = (v7122 >> 0x3c)
  t340 = (v7131 >> 0x2a)
  t341 = zext<?>(v7142)
  t342 = (v7135 >> (zext<64>(extract<7:0>(v7124)) & 0x3f))
  t343 = (v7145 ^ v7118)
  t344 = (v7152 * v7105)
  t345 = (v7159 ^ v7101)
  t346 = (v7194 ^ v7187)
  t347 = concat(0x0, ((v7208 == 1) ? 0x1 : 0x0))
  t348 = (v7225 ^ v7223)
  t349 = (v7227 * v7223)
  t350 = (v7238 >> 0x3c)
  t351 = (v7247 >> 0x2a)
  t352 = zext<?>(v7258)
  t353 = (v7251 >> (zext<64>(extract<7:0>(v7240)) & 0x3f))
  t354 = (v7261 ^ v7234)
  t355 = (v7268 * v7223)
  t356 = (v7275 ^ v7101)
  t357 = (v7293 ^ v7286)
  t358 = concat(0x0, ((v7307 == 1) ? 0x1 : 0x0))
  t359 = (v7324 ^ v7322)
  t360 = (v7326 * v7322)
  t361 = (v7337 >> 0x3c)
  t362 = (v7346 >> 0x2a)
  t363 = zext<?>(v7357)
  t364 = (v7350 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
  t365 = (v7360 ^ v7333)
  t366 = (v7367 * v7322)
  t367 = (v7374 ^ v7101)
  t368 = (v7385 ^ v7378)
  t369 = concat(0x0, ((v7399 == 1) ? 0x1 : 0x0))
  t370 = (v7416 ^ v7414)
  t371 = (v7418 * v7414)
  t372 = (v7429 >> 0x3c)
  t373 = (v7438 >> 0x2a)
  t374 = zext<?>(v7449)
  t375 = (v7442 >> (zext<64>(extract<7:0>(v7431)) & 0x3f))
  t376 = zext<?>(v7459)
  t377 = (v7452 ^ v7425)
  t378 = (v7485 * v7414)
  t379 = (v7492 ^ v7101)
  t380 = (v7536 ^ v7532)
  t381 = (v7538 * v7532)
  t382 = (v7549 >> 0x3c)
  t383 = (v7558 >> 0x2a)
  t384 = zext<?>(v7569)
  t385 = (v7562 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
  t386 = (v7579 + v7524)
  t387 = (v7572 ^ v7545)
  t388 = (v7589 * v7532)
  t389 = (v7596 ^ v3080)
  t390 = (v7634 + v7626)
  t391 = zext<?>(v7675)
  t392 = (v7534 ^ v7683)
  t393 = (v7685 * v7683)
  t394 = (v7696 >> 0x3c)
  t395 = (v7705 >> 0x2a)
  t396 = zext<?>(v7716)
  t397 = (v7709 >> (zext<64>(extract<7:0>(v7698)) & 0x3f))
  t398 = zext<?>(v7726)
  t399 = (v7719 ^ v7692)
  t400 = (v7745 * v7683)
  t401 = (v7752 ^ v5539)
  t402 = (v7821 + v7813)
  t403 = zext<?>(v7833)
  t404 = zext<?>(v7841)
  t405 = (v7851 ^ v7849)
  t406 = (v7853 * v7849)
  t407 = (v7864 >> 0x3c)
  t408 = (v7873 >> 0x2a)
  t409 = zext<?>(v7884)
  t410 = (v7877 >> (zext<64>(extract<7:0>(v7866)) & 0x3f))
  t411 = (v7887 ^ v7860)
  t412 = (v7894 * v7849)
  t413 = (v7901 ^ v5224)
  t414 = (v7967 + v7959)
  t415 = (v8047 | v8045)
  t416 = (v8056 | v8049)
  t417 = (v8065 | v8058)
  t418 = (v8095 + v8087)
  t419 = (v8097 * v8121)
  t420 = (v8158 - v8141)
  t421 = (v8141 + v8078)
  t422 = (v8188 - v8174)
  t423 = (v8211 + v8203)
  t424 = (v8229 + v8221)
  t425 = (v8253 - v4500)
  t426 = (v8268 * v8145)
  t427 = (v8260 - v8270)
  t428 = (v8282 + v8274)
  t429 = (v8311 + v8309)
  t430 = (v8313 - v8270)
  t431 = (v8270 + v4523)
  t432 = concat(0x0, ((v8488 == 1) ? 0x1 : 0x0))
  t433 = zext<?>(v8492)
  t434 = zext<?>(v8495)
  t435 = concat(0x0, (((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)))
  t436 = concat(0x0, ((((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) | 0x1))
  t437 = zext<?>(v8513)
  t438 = zext<?>(v8516)
  t439 = zext<?>(v8524)
  t440 = (v8539 * v8532)
  t441 = (v8545 + v8541)
  t442 = (v8547 * v4314)
  t443 = (v8559 | v7203)
  t444 = (v8309 - v5676)
  t445 = (v8561 | v7394)
  t446 = concat(0x35234dedda15a2, ((v8581 == 0) ? 0x1 : 0x0))
  t447 = concat(0x35234dedda15a2, (((v8581 == 0) ? 0x1 : 0x0) | 0x1))
  t448 = concat(extract<63:8>(v8659), (v3894 | 0x1))
  t449 = zext<?>(v8714)
  t450 = zext<?>(v8725)
  t451 = (v8757 - v8759)
  t452 = (v8855 * v8532)
  t453 = (v8861 + v8857)
  t454 = (v8863 * v2805)
  t455 = (v8890 * v8121)
  t456 = (v8904 - v8898)
  t457 = -(v8924)
  t458 = (v9145 + v7600)
  t459 = (v9185 + v9177)
  t460 = (v9343 - v9345)
  t461 = (v9355 * v9347)
  t462 = (v9345 + v9123)
  t463 = (v9374 + v9366)
  t464 = (v9376 + v9362)
  t465 = zext<?>(v9693)
  t466 = zext<?>(v9754)
  t467 = zext<?>(v9845)
  t468 = zext<?>(v9906)
  t469 = zext<?>(v9937)
  t470 = zext<?>(v9968)
  t471 = zext<?>(v10089)
  t472 = zext<?>(v10240)
  t473 = zext<?>(v10301)
  t474 = zext<?>(v10392)
  t475 = (v13229 - v13222)
  t476 = (v13239 + v13231)
  t477 = (v13251 + v13348)
  t478 = (v13424 - v13417)
  t479 = (v13434 + v13426)
  t480 = (v13466 + v13460)
  t481 = (v13737 * v13583)
  t482 = (v13769 * v13767)
  t483 = (v13771 + v13739)
  t484 = (v13763 * v13735)
  t485 = (v13787 * v13583)
  t486 = (v13583 * v13767)
  t487 = (v13797 + v13783)
  t488 = (v13793 + v13783)
  t489 = (v13775 + v13821)
  t490 = (v13813 - v13821)
  t491 = (v13877 + v13513)
  t492 = (v13879 + v13891)
  t493 = (v13930 - v13926)
  t494 = (v13919 - v13986)
  t495 = (v13978 + v13994)
  t496 = (v14038 + v14030)
  t497 = extract<63:56>(v2048)
  t498 = extract<55:48>(v2048)
  t499 = extract<47:40>(v2048)
  t500 = extract<39:32>(v2048)
  t501 = extract<31:24>(v2048)
  t502 = extract<23:16>(v2048)
  t503 = extract<15:8>(v2048)
  t504 = extract<63:56>(v2050)
  t505 = extract<55:48>(v2050)
  t506 = extract<47:40>(v2050)
  t507 = extract<39:32>(v2050)
  t508 = extract<31:24>(v2050)
  t509 = extract<23:16>(v2050)
  t510 = extract<15:8>(v2050)
  t511 = extract<63:56>(v2054)
  t512 = extract<55:48>(v2054)
  t513 = extract<47:40>(v2054)
  t514 = extract<39:32>(v2054)
  t515 = extract<31:24>(v2054)
  t516 = extract<23:16>(v2054)
  t517 = extract<15:8>(v2054)
  t518 = extract<63:56>(v2058)
  t519 = extract<55:48>(v2058)
  t520 = extract<47:40>(v2058)
  t521 = extract<39:32>(v2058)
  t522 = extract<31:24>(v2058)
  t523 = extract<23:16>(v2058)
  t524 = extract<15:8>(v2058)
  t525 = extract<63:56>(v2056)
  t526 = extract<55:48>(v2056)
  t527 = extract<47:40>(v2056)
  t528 = extract<39:32>(v2056)
  t529 = extract<31:24>(v2056)
  t530 = extract<23:16>(v2056)
  t531 = extract<15:8>(v2056)
  t532 = extract<63:56>(v2051)
  t533 = extract<55:48>(v2051)
  t534 = extract<47:40>(v2051)
  t535 = extract<39:32>(v2051)
  t536 = extract<31:24>(v2051)
  t537 = extract<23:16>(v2051)
  t538 = extract<15:8>(v2051)
  t539 = extract<63:56>(v2053)
  t540 = extract<55:48>(v2053)
  t541 = extract<47:40>(v2053)
  t542 = extract<39:32>(v2053)
  t543 = extract<31:24>(v2053)
  t544 = extract<23:16>(v2053)
  t545 = extract<15:8>(v2053)
  t546 = extract<63:56>(v2055)
  t547 = extract<55:48>(v2055)
  t548 = extract<47:40>(v2055)
  t549 = extract<39:32>(v2055)
  t550 = extract<31:24>(v2055)
  t551 = extract<23:16>(v2055)
  t552 = extract<15:8>(v2055)
  t553 = extract<63:56>(v2057)
  t554 = extract<55:48>(v2057)
  t555 = extract<47:40>(v2057)
  t556 = extract<39:32>(v2057)
  t557 = extract<31:24>(v2057)
  t558 = extract<23:16>(v2057)
  t559 = extract<15:8>(v2057)
  t560 = extract<63:56>(v2403)
  t561 = extract<55:48>(v2403)
  t562 = extract<47:40>(v2403)
  t563 = extract<39:32>(v2403)
  t564 = extract<31:24>(v2403)
  t565 = extract<23:16>(v2403)
  t566 = extract<15:8>(v2403)
  t567 = extract<63:56>(v2059)
  t568 = extract<55:48>(v2059)
  t569 = extract<47:40>(v2059)
  t570 = extract<39:32>(v2059)
  t571 = extract<31:24>(v2059)
  t572 = extract<23:16>(v2059)
  t573 = extract<15:8>(v2059)
  t574 = extract<63:56>(v2049)
  t575 = extract<55:48>(v2049)
  t576 = extract<47:40>(v2049)
  t577 = extract<39:32>(v2049)
  t578 = extract<31:24>(v2049)
  t579 = extract<23:16>(v2049)
  t580 = extract<15:8>(v2049)
  t581 = extract<63:56>(v2792)
  t582 = extract<55:48>(v2792)
  t583 = extract<47:40>(v2792)
  t584 = extract<39:32>(v2792)
  t585 = extract<31:24>(v2792)
  t586 = extract<23:16>(v2792)
  t587 = extract<15:8>(v2792)
  t588 = extract<63:56>(v2805)
  t589 = extract<55:48>(v2805)
  t590 = extract<47:40>(v2805)
  t591 = extract<39:32>(v2805)
  t592 = extract<31:24>(v2805)
  t593 = extract<23:16>(v2805)
  t594 = extract<15:8>(v2805)
  t595 = extract<63:56>(v2902)
  t596 = extract<55:48>(v2902)
  t597 = extract<47:40>(v2902)
  t598 = extract<39:32>(v2902)
  t599 = extract<31:24>(v2902)
  t600 = extract<23:16>(v2902)
  t601 = extract<15:8>(v2902)
  t602 = extract<31:0>(v2792)
  t603 = extract<31:0>(v2961)
  t604 = extract<31:0>(v3030)
  t605 = extract<31:0>(v3099)
  t606 = extract<63:56>(v3080)
  t607 = extract<55:48>(v3080)
  t608 = extract<47:40>(v3080)
  t609 = extract<39:32>(v3080)
  t610 = extract<31:24>(v3080)
  t611 = extract<23:16>(v3080)
  t612 = extract<15:8>(v3080)
  t613 = extract<31:0>(v3182)
  t614 = (v3230 - v3237)
  t615 = extract<31:0>(v3283)
  t616 = extract<31:0>(v3311)
  t617 = extract<31:0>(v3369)
  t618 = extract<63:56>(v3354)
  t619 = extract<55:48>(v3354)
  t620 = extract<47:40>(v3354)
  t621 = extract<39:32>(v3354)
  t622 = extract<31:0>(v3454)
  t623 = extract<63:56>(v3518)
  t624 = extract<55:48>(v3518)
  t625 = extract<47:40>(v3518)
  t626 = extract<39:32>(v3518)
  t627 = extract<31:24>(v3518)
  t628 = extract<23:16>(v3518)
  t629 = extract<15:8>(v3518)
  t630 = extract<31:0>(v3555)
  t631 = ((v3622 == 1) ? 0x1 : 0x0)
  t632 = extract<31:0>(v3624)
  t633 = extract<31:0>(v3649)
  t634 = (v3651 >> 0x1a)
  t635 = (v3662 >> 0xd)
  t636 = extract<31:0>((v3649 + v3673))
  t637 = (v3675 & 0x1fff)
  t638 = (v3682 - 0x1fb6)
  t639 = (v3665 + extract<31:0>(v3705))
  t640 = extract<31:0>((v3708 + v3716))
  t641 = (v3718 & 0x1fff)
  t642 = (v3721 - 0x1ee8)
  t643 = (v3707 & 0x1fff)
  t644 = extract<31:0>(v3678)
  t645 = (v3791 >> 0x1f)
  t646 = (((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5))
  t647 = extract<31:0>(v3818)
  t648 = ((((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) ^ 0x1)
  t649 = zext<?>(v3839)
  t650 = (v3840 & extract<31:0>(v3647))
  t651 = extract<63:56>(v3844)
  t652 = extract<55:48>(v3844)
  t653 = extract<47:40>(v3844)
  t654 = extract<39:32>(v3844)
  t655 = extract<31:24>(v3843)
  t656 = extract<23:16>(v3843)
  t657 = extract<15:8>(v3843)
  t658 = (((v3281 == 0) ? 0x1 : 0x0) | ((v3252 == 0) ? 0x1 : 0x0))
  t659 = zext<?>(v3894)
  t660 = extract<63:56>(v3896)
  t661 = extract<55:48>(v3896)
  t662 = extract<47:40>(v3896)
  t663 = extract<39:32>(v3896)
  t664 = extract<31:24>(v3895)
  t665 = extract<23:16>(v3895)
  t666 = extract<15:8>(v3895)
  t667 = extract<63:56>(v3920)
  t668 = extract<55:48>(v3920)
  t669 = extract<47:40>(v3920)
  t670 = extract<39:32>(v3920)
  t671 = extract<31:24>(v3920)
  t672 = extract<23:16>(v3920)
  t673 = extract<15:8>(v3920)
  t674 = extract<63:56>(v3982)
  t675 = extract<55:48>(v3982)
  t676 = extract<47:40>(v3982)
  t677 = extract<39:32>(v3982)
  t678 = extract<31:24>(v3982)
  t679 = extract<23:16>(v3982)
  t680 = extract<15:8>(v3982)
  t681 = extract<63:56>(v4013)
  t682 = extract<55:48>(v4013)
  t683 = extract<47:40>(v4013)
  t684 = extract<39:32>(v4013)
  t685 = extract<31:24>(v4013)
  t686 = extract<23:16>(v4013)
  t687 = extract<15:8>(v4013)
  t688 = extract<63:56>(v4083)
  t689 = extract<55:48>(v4083)
  t690 = extract<47:40>(v4083)
  t691 = extract<39:32>(v4083)
  t692 = extract<31:24>(v4083)
  t693 = extract<23:16>(v4083)
  t694 = extract<15:8>(v4083)
  t695 = extract<63:56>(v4153)
  t696 = extract<55:48>(v4153)
  t697 = extract<47:40>(v4153)
  t698 = extract<39:32>(v4153)
  t699 = extract<31:24>(v4153)
  t700 = extract<23:16>(v4153)
  t701 = extract<15:8>(v4153)
  t702 = extract<31:0>(v4373)
  t703 = extract<31:0>(v4431)
  t704 = extract<63:56>(v4500)
  t705 = extract<55:48>(v4500)
  t706 = extract<47:40>(v4500)
  t707 = extract<39:32>(v4500)
  t708 = extract<31:24>(v4500)
  t709 = extract<23:16>(v4500)
  t710 = extract<15:8>(v4500)
  t711 = extract<63:56>(v4523)
  t712 = extract<55:48>(v4523)
  t713 = extract<47:40>(v4523)
  t714 = extract<39:32>(v4523)
  t715 = extract<31:24>(v4523)
  t716 = extract<23:16>(v4523)
  t717 = extract<15:8>(v4523)
  t718 = extract<63:56>(v4544)
  t719 = extract<55:48>(v4544)
  t720 = extract<47:40>(v4544)
  t721 = extract<39:32>(v4544)
  t722 = extract<31:24>(v4544)
  t723 = extract<23:16>(v4544)
  t724 = extract<15:8>(v4544)
  t725 = extract<63:56>(v4565)
  t726 = extract<55:48>(v4565)
  t727 = extract<47:40>(v4565)
  t728 = extract<39:32>(v4565)
  t729 = extract<31:24>(v4565)
  t730 = extract<23:16>(v4565)
  t731 = extract<15:8>(v4565)
  t732 = extract<31:0>(v4826)
  t733 = extract<63:56>(v4769)
  t734 = extract<55:48>(v4769)
  t735 = extract<47:40>(v4769)
  t736 = extract<39:32>(v4769)
  t737 = extract<31:24>(v4769)
  t738 = extract<23:16>(v4769)
  t739 = extract<15:8>(v4769)
  t740 = extract<31:0>(v4945)
  t741 = (v4986 - v4993)
  t742 = (extract<31:0>(v5025) & extract<31:0>(v4926))
  t743 = extract<63:56>(v5028)
  t744 = extract<55:48>(v5028)
  t745 = extract<47:40>(v5028)
  t746 = extract<39:32>(v5028)
  t747 = extract<31:24>(v5027)
  t748 = extract<23:16>(v5027)
  t749 = extract<15:8>(v5027)
  t750 = (extract<31:0>(v5046) & extract<31:0>(v3283))
  t751 = extract<63:56>(v5049)
  t752 = extract<55:48>(v5049)
  t753 = extract<47:40>(v5049)
  t754 = extract<39:32>(v5049)
  t755 = extract<31:24>(v5048)
  t756 = extract<23:16>(v5048)
  t757 = extract<15:8>(v5048)
  t758 = extract<63:56>(v5094)
  t759 = extract<55:48>(v5094)
  t760 = extract<47:40>(v5094)
  t761 = extract<39:32>(v5094)
  t762 = extract<31:24>(v5094)
  t763 = extract<23:16>(v5094)
  t764 = extract<15:8>(v5094)
  t765 = extract<31:0>(v5144)
  t766 = extract<31:0>(v5196)
  t767 = (v5243 - v5250)
  t768 = extract<31:0>(v5267)
  t769 = ((v5265 == 1) ? 0x1 : 0x0)
  t770 = extract<31:0>(v5296)
  t771 = extract<63:56>(v5224)
  t772 = extract<55:48>(v5224)
  t773 = extract<47:40>(v5224)
  t774 = extract<39:32>(v5224)
  t775 = extract<31:24>(v5224)
  t776 = extract<23:16>(v5224)
  t777 = extract<15:8>(v5224)
  t778 = (v5346 - v5353)
  t779 = extract<31:0>(v5402)
  t780 = extract<31:0>(v5372)
  t781 = (v5451 - v5458)
  t782 = extract<31:0>(v5475)
  t783 = ((v5473 == 1) ? 0x1 : 0x0)
  t784 = extract<31:0>(v5504)
  t785 = extract<31:0>(v5562)
  t786 = (((v5368 == 1) ? 0x1 : 0x0) & ((v5265 == 1) ? 0x1 : 0x0))
  t787 = zext<?>(v5601)
  t788 = (v5602 & v5477)
  t789 = (v5613 - v5620)
  t790 = extract<63:56>(v5650)
  t791 = extract<55:48>(v5650)
  t792 = extract<47:40>(v5650)
  t793 = extract<39:32>(v5650)
  t794 = extract<31:24>(v5650)
  t795 = extract<23:16>(v5650)
  t796 = extract<15:8>(v5650)
  t797 = extract<63:56>(v5676)
  t798 = extract<55:48>(v5676)
  t799 = extract<47:40>(v5676)
  t800 = extract<39:32>(v5676)
  t801 = extract<31:24>(v5676)
  t802 = extract<23:16>(v5676)
  t803 = extract<15:8>(v5676)
  t804 = extract<63:56>(v5702)
  t805 = extract<55:48>(v5702)
  t806 = extract<47:40>(v5702)
  t807 = extract<39:32>(v5702)
  t808 = extract<31:24>(v5702)
  t809 = extract<23:16>(v5702)
  t810 = extract<15:8>(v5702)
  t811 = extract<63:56>(v5715)
  t812 = extract<55:48>(v5715)
  t813 = extract<47:40>(v5715)
  t814 = extract<39:32>(v5715)
  t815 = extract<31:24>(v5715)
  t816 = extract<23:16>(v5715)
  t817 = extract<15:8>(v5715)
  t818 = extract<31:0>(v5758)
  t819 = ((v5635 == 1) ? 0x1 : 0x0)
  t820 = extract<31:0>(v5787)
  t821 = extract<63:56>(v5539)
  t822 = extract<55:48>(v5539)
  t823 = extract<47:40>(v5539)
  t824 = extract<39:32>(v5539)
  t825 = extract<31:24>(v5539)
  t826 = extract<23:16>(v5539)
  t827 = extract<15:8>(v5539)
  t828 = (v5867 - v5874)
  t829 = extract<31:0>(v5921)
  t830 = extract<31:0>(v5891)
  t831 = (v5998 - v6005)
  t832 = extract<31:0>(v6017)
  t833 = (((v5889 == 1) ? 0x1 : 0x0) & ((v5635 == 1) ? 0x1 : 0x0))
  t834 = zext<?>(v6026)
  t835 = (v6027 & extract<31:0>(v6017))
  t836 = (v6030 | v5605)
  t837 = extract<31:0>(v6913)
  t838 = extract<31:0>(v7064)
  t839 = extract<31:0>(v7124)
  t840 = extract<63:56>(v7203)
  t841 = extract<55:48>(v7203)
  t842 = extract<47:40>(v7203)
  t843 = extract<39:32>(v7203)
  t844 = extract<31:24>(v7203)
  t845 = extract<23:16>(v7203)
  t846 = extract<15:8>(v7203)
  t847 = extract<31:0>(v7240)
  t848 = extract<63:56>(v7302)
  t849 = extract<55:48>(v7302)
  t850 = extract<47:40>(v7302)
  t851 = extract<39:32>(v7302)
  t852 = extract<31:24>(v7302)
  t853 = extract<23:16>(v7302)
  t854 = extract<15:8>(v7302)
  t855 = extract<31:0>(v7339)
  t856 = extract<63:56>(v7394)
  t857 = extract<55:48>(v7394)
  t858 = extract<47:40>(v7394)
  t859 = extract<39:32>(v7394)
  t860 = extract<31:24>(v7394)
  t861 = extract<23:16>(v7394)
  t862 = extract<15:8>(v7394)
  t863 = extract<31:0>(v7431)
  t864 = (extract<31:0>(v7412) & extract<31:0>(v7320))
  t865 = extract<63:56>(v7496)
  t866 = extract<55:48>(v7496)
  t867 = extract<47:40>(v7496)
  t868 = extract<39:32>(v7496)
  t869 = extract<31:24>(v7496)
  t870 = extract<23:16>(v7496)
  t871 = extract<15:8>(v7496)
  t872 = extract<31:0>(v7551)
  t873 = extract<63:56>(v7600)
  t874 = extract<55:48>(v7600)
  t875 = extract<47:40>(v7600)
  t876 = extract<39:32>(v7600)
  t877 = extract<31:24>(v7600)
  t878 = extract<23:16>(v7600)
  t879 = extract<15:8>(v7600)
  t880 = (extract<31:0>(v7673) & extract<31:0>(v5758))
  t881 = extract<31:0>(v7698)
  t882 = (v7675 & extract<31:0>(v6017))
  t883 = extract<63:56>(v7727)
  t884 = extract<55:48>(v7727)
  t885 = extract<47:40>(v7727)
  t886 = extract<39:32>(v7727)
  t887 = extract<31:24>(v7726)
  t888 = extract<23:16>(v7726)
  t889 = extract<15:8>(v7726)
  t890 = (extract<31:0>(v7831) & extract<31:0>(v5267))
  t891 = (v7833 & extract<31:0>(v5475))
  t892 = extract<31:0>(v7866)
  t893 = extract<63:56>(v8121)
  t894 = extract<55:48>(v8121)
  t895 = extract<47:40>(v8121)
  t896 = extract<39:32>(v8121)
  t897 = extract<31:24>(v8121)
  t898 = extract<23:16>(v8121)
  t899 = extract<15:8>(v8121)
  t900 = (v8492 & extract<31:0>(v8490))
  t901 = ((((extract<7:0>(v3794) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) & extract<7:0>(v3794)) ^ ((((((((v3699 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) | ((v3731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3654)) - 0x1) & 0x20) >> 0x5)) | 0x1)
  t902 = zext<?>(v8512)
  t903 = (v8513 | v8495)
  t904 = (0x33 & v8516)
  t905 = extract<63:56>(v8243)
  t906 = extract<55:48>(v8243)
  t907 = extract<47:40>(v8243)
  t908 = extract<39:32>(v8243)
  t909 = extract<31:24>(v8243)
  t910 = extract<23:16>(v8243)
  t911 = extract<15:8>(v8243)
  t912 = extract<63:56>(v8370)
  t913 = extract<55:48>(v8370)
  t914 = extract<47:40>(v8370)
  t915 = extract<39:32>(v8370)
  t916 = extract<31:24>(v8370)
  t917 = extract<23:16>(v8370)
  t918 = extract<15:8>(v8370)
  t919 = extract<63:56>(v8555)
  t920 = extract<55:48>(v8555)
  t921 = extract<47:40>(v8555)
  t922 = extract<39:32>(v8555)
  t923 = extract<31:24>(v8555)
  t924 = extract<23:16>(v8555)
  t925 = extract<15:8>(v8555)
  t926 = (((v8581 == 0) ? 0x1 : 0x0) | 0x1)
  t927 = zext<?>(v8713)
  t928 = (v3894 | 0x1)
  t929 = zext<?>(v8724)
  t930 = extract<63:56>(v8791)
  t931 = extract<55:48>(v8791)
  t932 = extract<47:40>(v8791)
  t933 = extract<39:32>(v8791)
  t934 = extract<31:24>(v8791)
  t935 = extract<23:16>(v8791)
  t936 = extract<15:8>(v8791)
  t937 = extract<63:56>(v8871)
  t938 = extract<55:48>(v8871)
  t939 = extract<47:40>(v8871)
  t940 = extract<39:32>(v8871)
  t941 = extract<31:24>(v8871)
  t942 = extract<23:16>(v8871)
  t943 = extract<15:8>(v8871)
  t944 = extract<63:56>(v8952)
  t945 = extract<55:48>(v8952)
  t946 = extract<47:40>(v8952)
  t947 = extract<39:32>(v8952)
  t948 = extract<31:24>(v8952)
  t949 = extract<23:16>(v8952)
  t950 = extract<15:8>(v8952)
  t951 = extract<63:56>(v9384)
  t952 = extract<55:48>(v9384)
  t953 = extract<47:40>(v9384)
  t954 = extract<39:32>(v9384)
  t955 = extract<31:24>(v9384)
  t956 = extract<23:16>(v9384)
  t957 = extract<15:8>(v9384)
  t958 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8961, v8962, v8963, v8964, v8965, v8966, v8967, v8968)
  t959 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t960 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v8876, v8877, v8878, v8879, v8880, v8881, v8882, v8883)
  t961 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t962 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v8845, v8846, v8847, v8848, v8849, v8850, v8851, v8852)
  t963 = concat(v8800, v8801, v8802, v8803, v8804, v8805, v8806, v8807, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t964 = concat(v8638, v8639, v8640, v8641, v8642, v8643, v8644, v8645, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t965 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t966 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v8616, v8617, v8618, v8619, v8620, v8621, v8622, v8623)
  t967 = concat(v8605, v8606, v8607, v8608, v8609, v8610, v8611, v8612, v8594, v8595, v8596, v8597, v8598, v8599, v8600, v8601)
  t968 = extract<63:56>(v9603)
  t969 = extract<55:48>(v9603)
  t970 = extract<47:40>(v9603)
  t971 = extract<39:32>(v9603)
  t972 = extract<31:24>(v9603)
  t973 = extract<23:16>(v9603)
  t974 = extract<15:8>(v9603)
  t975 = extract<63:56>(v13505)
  t976 = extract<55:48>(v13505)
  t977 = extract<47:40>(v13505)
  t978 = extract<39:32>(v13505)
  t979 = extract<31:24>(v13505)
  t980 = extract<23:16>(v13505)
  t981 = extract<15:8>(v13505)
  t982 = extract<63:56>(v13352)
  t983 = extract<55:48>(v13352)
  t984 = extract<47:40>(v13352)
  t985 = extract<39:32>(v13352)
  t986 = extract<31:24>(v13352)
  t987 = extract<23:16>(v13352)
  t988 = extract<15:8>(v13352)
  t989 = extract<63:56>(v13515)
  t990 = extract<55:48>(v13515)
  t991 = extract<47:40>(v13515)
  t992 = extract<39:32>(v13515)
  t993 = extract<31:24>(v13515)
  t994 = extract<23:16>(v13515)
  t995 = extract<15:8>(v13515)
  t996 = extract<63:56>(v13474)
  t997 = extract<55:48>(v13474)
  t998 = extract<47:40>(v13474)
  t999 = extract<39:32>(v13474)
  t1000 = extract<31:24>(v13474)
  t1001 = extract<23:16>(v13474)
  t1002 = extract<15:8>(v13474)
  t1003 = extract<63:56>(v13856)
  t1004 = extract<55:48>(v13856)
  t1005 = extract<47:40>(v13856)
  t1006 = extract<39:32>(v13856)
  t1007 = extract<31:24>(v13856)
  t1008 = extract<23:16>(v13856)
  t1009 = extract<15:8>(v13856)
  t1010 = extract<63:56>(v14054)
  t1011 = extract<55:48>(v14054)
  t1012 = extract<47:40>(v14054)
  t1013 = extract<39:32>(v14054)
  t1014 = extract<31:24>(v14054)
  t1015 = extract<23:16>(v14054)
  t1016 = extract<15:8>(v14054)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429de376: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a984f6: mov rbp, rsp
    rbp = v2770;

    // 0x140a98500: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140a98509: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140a98518: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140a9856c: sub rax, rdx
    rax = t1;

    // 0x140a98573: sub rax, rdi
    rax = t2;

    // 0x140a98580: add rsi, rax
    rsi = t3;

    // 0x140a98583: mov eax, r8d
    rax = t4;

    // 0x140a98590: mov r9, rax
    r9 = v2940;

    // 0x140a98593: mov r14, rax
    r14 = v2940;

    // 0x140a98596: xor r9, r8
    r9 = t5;

    // 0x140a98599: imul r9, r8
    r9 = t6;

    // 0x140a9859d: mov rdx, r9
    rdx = v2955;

    // 0x140a985a0: shr rdx, 0x3c
    rdx = t7;

    // 0x140a985af: mov rax, r9
    rax = v2955;

    // 0x140a985b5: shr rax, cl
    rax = t8;

    // 0x140a985b8: mov ecx, edx
    rcx = t9;

    // 0x140a985ba: shr rax, cl
    rax = t10;

    // 0x140a985bd: xor rax, r9
    rax = t11;

    // 0x140a985ca: mov r10, r14
    r10 = v2946;

    // 0x140a985cd: xor r10, r9
    r10 = t12;

    // 0x140a985d0: imul r10, r9
    r10 = t13;

    // 0x140a985d4: mov rdx, r10
    rdx = v3024;

    // 0x140a985d7: shr rdx, 0x3c
    rdx = t14;

    // 0x140a985db: mov r11, r10
    r11 = v3024;

    // 0x140a985e1: shr r11, cl
    r11 = t15;

    // 0x140a985e4: mov ecx, edx
    rcx = t16;

    // 0x140a985e6: shr r11, cl
    r11 = t17;

    // 0x140a985e9: imul rax, r8
    rax = t18;

    // 0x140a985ed: xor r11, r10
    r11 = t19;

    // 0x140a985f0: imul r11, r9
    r11 = t20;

    // 0x140a985f4: xor rax, r11
    rax = t21;

    // 0x140a985f7: mov rbx, r11
    rbx = v3069;

    // 0x140a98604: mov r11, r14
    r11 = v2946;

    // 0x140a98607: xor r11, r10
    r11 = t22;

    // 0x140a9860a: imul r11, r10
    r11 = t23;

    // 0x140a9860e: mov rdx, r11
    rdx = v3093;

    // 0x140a98611: shr rdx, 0x3c
    rdx = t24;

    // 0x140a98615: mov r9, r11
    r9 = v3093;

    // 0x140a9861b: shr r9, cl
    r9 = t25;

    // 0x140a9861e: mov ecx, edx
    rcx = t26;

    // 0x140a98620: shr r9, cl
    r9 = t27;

    // 0x140a9862d: xor r8, rax
    r8 = t28;

    // 0x140a98630: xor r9, r11
    r9 = t29;

    // 0x140a98633: imul r9, r10
    r9 = t30;

    // 0x140a98637: xor r9, rbx
    r9 = t31;

    // 0x140a9864b: mov r10, r14
    r10 = v2946;

    // 0x140a9864e: xor r10, rax
    r10 = t32;

    // 0x140a98651: imul r10, rax
    r10 = t33;

    // 0x140a98655: mov rdx, r10
    rdx = v3176;

    // 0x140a98658: shr rdx, 0x3c
    rdx = t34;

    // 0x140a9865c: mov r11, r10
    r11 = v3176;

    // 0x140a98662: shr r11, cl
    r11 = t35;

    // 0x140a98665: mov ecx, edx
    rcx = t36;

    // 0x140a98667: shr r11, cl
    r11 = t37;

    // 0x140a98674: xor rcx, r9
    rcx = t38;

    // 0x140a98677: xor r11, r10
    r11 = t39;

    // 0x140a9867a: imul r11, rax
    r11 = t40;

    // 0x140a9867e: xor r11, rbx
    r11 = t41;

    // 0x140a98690: sete dl
    rdx = t42;

    // 0x140a98697: setne bl
    rbx = t43;

    // 0x140a9869c: or rcx, r8
    rcx = t44;

    // 0x140a9869f: sete al
    rax = t45;

    // 0x140a986a5: setne r9b
    r9 = t46;

    // 0x140a986b3: mov r10, r14
    r10 = v2946;

    // 0x140a986b6: xor r10, rax
    r10 = t47;

    // 0x140a986b9: imul r10, rax
    r10 = t48;

    // 0x140a986bd: mov rdx, r10
    rdx = v3305;

    // 0x140a986c0: shr rdx, 0x3c
    rdx = t49;

    // 0x140a986c4: mov r8, r10
    r8 = v3305;

    // 0x140a986ca: shr r8, cl
    r8 = t50;

    // 0x140a986cd: mov ecx, edx
    rcx = t51;

    // 0x140a986cf: shr r8, cl
    r8 = t52;

    // 0x140a986e3: mov r13, r14
    r13 = v2946;

    // 0x140a986e6: mov r11, r14
    r11 = v2946;

    // 0x140a986e9: xor r13, r12
    r13 = t53;

    // 0x140a986ec: imul r13, r12
    r13 = t54;

    // 0x140a986f0: mov rdx, r13
    rdx = v3363;

    // 0x140a986f3: shr rdx, 0x3c
    rdx = t55;

    // 0x140a986f7: mov r14, r13
    r14 = v3363;

    // 0x140a986fd: shr r14, cl
    r14 = t56;

    // 0x140a98700: mov ecx, edx
    rcx = t57;

    // 0x140a98702: shr r14, cl
    r14 = t58;

    // 0x140a98705: xor r8, r10
    r8 = t59;

    // 0x140a98708: imul r8, rax
    r8 = t60;

    // 0x140a9870c: xor r14, r13
    r14 = t61;

    // 0x140a9870f: imul r14, r12
    r14 = t62;

    // 0x140a98713: xor r14, r8
    r14 = t63;

    // 0x140a98724: mov r10, r11
    r10 = v3354;

    // 0x140a98727: xor r10, rax
    r10 = t64;

    // 0x140a9872a: imul r10, rax
    r10 = t65;

    // 0x140a9872e: mov rdx, r10
    rdx = v3448;

    // 0x140a98731: shr rdx, 0x3c
    rdx = t66;

    // 0x140a98735: mov r12, r10
    r12 = v3448;

    // 0x140a9873b: shr r12, cl
    r12 = t67;

    // 0x140a9873e: mov ecx, edx
    rcx = t68;

    // 0x140a98740: shr r12, cl
    r12 = t69;

    // 0x140a9874d: xor rcx, r14
    rcx = t70;

    // 0x140a98750: xor r12, r10
    r12 = t71;

    // 0x140a98753: imul r12, rax
    r12 = t72;

    // 0x140a98757: xor r12, r8
    r12 = t73;

    // 0x140a98764: xor rax, r12
    rax = t74;

    // 0x140a98767: or rax, rcx
    rax = t75;

    // 0x140a9876a: mov r12, rax
    r12 = v3518;

    // 0x140a9877e: mov r10, r11
    r10 = v3354;

    // 0x140a98781: xor r10, rax
    r10 = t76;

    // 0x140a98784: imul r10, rax
    r10 = t77;

    // 0x140a98788: mov rdx, r10
    rdx = v3549;

    // 0x140a9878b: shr rdx, 0x3c
    rdx = t78;

    // 0x140a9878f: mov r14, r10
    r14 = v3549;

    // 0x140a98795: shr r14, cl
    r14 = t79;

    // 0x140a98798: mov ecx, edx
    rcx = t80;

    // 0x140a9879a: shr r14, cl
    r14 = t81;

    // 0x140a9879d: xor r14, r10
    r14 = t82;

    // 0x140a987a0: imul r14, rax
    r14 = t83;

    // 0x140a987a4: xor r14, r8
    r14 = t84;

    // 0x140a987a7: or r9b, bl
    r9 = t85;

    // 0x140a987b6: xor rcx, r14
    rcx = t86;

    // 0x140a987b9: sete al
    rax = t87;

    // 0x140a987c4: or rcx, r12
    rcx = t88;

    // 0x140a987c7: setne al
    rax = t89;

    // 0x140a987ca: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2792;

    // 0x140a987ce: mov edx, ecx
    rdx = t90;

    // 0x140a987d0: shr edx, 0x1a
    rdx = t91;

    // 0x140a987d3: mov r8d, ecx
    r8 = t92;

    // 0x140a987d6: shr r8d, 0xd
    r8 = t93;

    // 0x140a987e0: lea ebx, [rcx + r10]
    rbx = t94;

    // 0x140a987e4: mov r12, rcx
    r12 = v3649;

    // 0x140a987ed: and ebx, r14d
    rbx = t95;

    // 0x140a987f5: setb cl
    rcx = t96;

    // 0x140a987f8: add r8d, ecx
    r8 = t97;

    // 0x140a98801: lea ebx, [r8 + r10]
    rbx = t98;

    // 0x140a98805: and ebx, r14d
    rbx = t99;

    // 0x140a9880b: setb bl
    rbx = t100;

    // 0x140a98815: sete r8b
    r8 = t101;

    // 0x140a98819: and cl, r8b
    rcx = t102;

    // 0x140a9881c: or cl, bl
    rcx = t103;

    // 0x140a9881e: add cl, dl
    rcx = t104;

    // 0x140a98820: dec cl
    rcx = t105;

    // 0x140a98822: and cl, 0x20
    rcx = t106;

    // 0x140a98825: shr cl, 5
    rcx = t107;

    // 0x140a98828: mov edx, r12d
    rdx = t108;

    // 0x140a9882b: shr edx, 0x1f
    rdx = t109;

    // 0x140a9882e: mov ebx, edx
    rbx = t109;

    // 0x140a98830: xor bl, cl
    rbx = t110;

    // 0x140a98832: and bl, dl
    rbx = t111;

    // 0x140a98834: xor bl, cl
    rbx = t112;

    // 0x140a98839: mov ecx, ebx
    rcx = t113;

    // 0x140a9883b: xor cl, 1
    rcx = t114;

    // 0x140a9883e: movzx ecx, cl
    rcx = t115;

    // 0x140a98841: and ecx, eax
    rcx = t116;

    // 0x140a9884e: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x140a98855: mov r11, rax
    r11 = v3864;

    // 0x140a98858: sub r11, r10
    r11 = t117;

    // 0x140a9885b: add rdi, r11
    rdi = t118;

    // 0x140a98868: add rdx, rdi
    rdx = t119;

    // 0x140a9886b: movzx r12d, r9b
    r12 = t120;

    // 0x140a98876: or r12, rcx
    r12 = t121;

    // 0x140a98879: imul rsi, r12
    rsi = t122;

    // 0x140a9887d: add rdx, rsi
    rdx = t123;

    // 0x140a9888e: mov r14, qword ptr [rbp - 0x60]
    r14 = v2818;

    // 0x140a98895: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2902;

    // 0x140a98899: mov rdx, rdi
    rdx = v3950;

    // 0x140a9889c: sub rdx, rcx
    rdx = t124;

    // 0x140a988a9: add rsi, rdx
    rsi = t125;

    // 0x140a988b6: add rdx, rax
    rdx = t126;

    // 0x140a988b9: add rdx, rcx
    rdx = t127;

    // 0x140a988c3: imul rsi, r12
    rsi = t128;

    // 0x140a988c7: sub rdx, r10
    rdx = t129;

    // 0x140a988ca: add rdx, rsi
    rdx = t130;

    // 0x140a988de: mov rdx, rdi
    rdx = v3950;

    // 0x140a988e1: sub rdx, rcx
    rdx = t131;

    // 0x140a988ee: add rsi, rdx
    rsi = t132;

    // 0x140a988f1: add rcx, r11
    rcx = t133;

    // 0x140a988fe: add rdx, rcx
    rdx = t134;

    // 0x140a98901: imul rsi, r12
    rsi = t135;

    // 0x140a98905: add rdx, rsi
    rdx = t136;

    // 0x140a98919: mov rdx, rdi
    rdx = v3950;

    // 0x140a9891c: sub rdx, rcx
    rdx = t137;

    // 0x140a98929: add rsi, rdx
    rsi = t138;

    // 0x140a9892c: add rcx, r11
    rcx = t139;

    // 0x140a98939: add rdx, rcx
    rdx = t140;

    // 0x140a9893c: imul rsi, r12
    rsi = t141;

    // 0x140a98940: add rdx, rsi
    rdx = t142;

    // 0x140a98954: mov rdx, rdi
    rdx = v3950;

    // 0x140a98957: sub rdx, rcx
    rdx = t143;

    // 0x140a98964: add rsi, rdx
    rsi = t144;

    // 0x140a98967: add rcx, r11
    rcx = t145;

    // 0x140a98974: add rbx, rcx
    rbx = t146;

    // 0x140a98977: imul rsi, r12
    rsi = t147;

    // 0x140a9897b: add rbx, rsi
    rbx = t148;

    // 0x140a9898b: mov rdx, rdi
    rdx = v3950;

    // 0x140a9898e: sub rdx, rcx
    rdx = t149;

    // 0x140a9899b: add rsi, rdx
    rsi = t150;

    // 0x140a9899e: imul rsi, r12
    rsi = t151;

    // 0x140a989a2: imul r12, rdi
    r12 = t152;

    // 0x140a989a6: add r12, r11
    r12 = t153;

    // 0x140a989a9: add r11, rcx
    r11 = t154;

    // 0x140a989b6: add r11, rdi
    r11 = t155;

    // 0x140a989b9: add r11, rsi
    r11 = t156;

    // 0x140a989c6: mov r13, qword ptr [rbp - 0x100]
    r13 = v2673;

    // 0x140a989cd: mov rdx, qword ptr [r13 + 0xa8]
    rdx = v2315;

    // 0x140a989ef: mov r9, qword ptr [rbp - 0x18]
    r9 = v3354;

    // 0x140a989f3: mov r8, r9
    r8 = v4356;

    // 0x140a989f6: xor r8, rdi
    r8 = t157;

    // 0x140a989f9: imul r8, rdi
    r8 = t158;

    // 0x140a989fd: mov rdx, r8
    rdx = v4367;

    // 0x140a98a00: shr rdx, 0x3c
    rdx = t159;

    // 0x140a98a04: mov rsi, r8
    rsi = v4367;

    // 0x140a98a0d: shr rsi, cl
    rsi = t160;

    // 0x140a98a10: mov ecx, edx
    rcx = t161;

    // 0x140a98a12: shr rsi, cl
    rsi = t162;

    // 0x140a98a15: xor rsi, r8
    rsi = t163;

    // 0x140a98a18: imul rsi, rdi
    rsi = t164;

    // 0x140a98a26: mov r8, r9
    r8 = v4356;

    // 0x140a98a29: xor r8, rdi
    r8 = t165;

    // 0x140a98a2c: imul r8, rdi
    r8 = t166;

    // 0x140a98a30: mov rdx, r8
    rdx = v4425;

    // 0x140a98a33: shr rdx, 0x3c
    rdx = t167;

    // 0x140a98a37: mov r9, r8
    r9 = v4425;

    // 0x140a98a3d: shr r9, cl
    r9 = t168;

    // 0x140a98a40: mov ecx, edx
    rcx = t169;

    // 0x140a98a42: shr r9, cl
    r9 = t170;

    // 0x140a98a45: xor r9, r8
    r9 = t171;

    // 0x140a98a48: imul r9, rdi
    r9 = t172;

    // 0x140a98a4c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2867;

    // 0x140a98a53: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3920;

    // 0x140a98a69: mov r15, r14
    r15 = v3941;

    // 0x140a98a6f: add rcx, rax
    rcx = t173;

    // 0x140a98a79: mov rdi, rax
    rdi = v3864;

    // 0x140a98a86: add rax, rcx
    rax = t174;

    // 0x140a98a9a: sub rax, rcx
    rax = t175;

    // 0x140a98aa4: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x140a98aa8: add rcx, rax
    rcx = t176;

    // 0x140a98ab2: mov rax, rdx
    rax = v4470;

    // 0x140a98ab5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4013;

    // 0x140a98ac1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4083;

    // 0x140a98afa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4153;

    // 0x140a98b42: mov r11, r14
    r11 = v3941;

    // 0x140a98b45: mov r15, r9
    r15 = v4466;

    // 0x140a98b48: xor rsi, r9
    rsi = t177;

    // 0x140a98b57: xor r8, rsi
    r8 = t178;

    // 0x140a98b5a: setne al
    rax = t179;

    // 0x140a98b6e: mov r12, qword ptr [rbp - 0x18]
    r12 = v3354;

    // 0x140a98b72: mov r9, r12
    r9 = v4809;

    // 0x140a98b75: xor r9, rsi
    r9 = t180;

    // 0x140a98b78: imul r9, rsi
    r9 = t181;

    // 0x140a98b7c: mov rdx, r9
    rdx = v4820;

    // 0x140a98b7f: shr rdx, 0x3c
    rdx = t182;

    // 0x140a98b83: mov r14, r9
    r14 = v4820;

    // 0x140a98b89: shr r14, cl
    r14 = t183;

    // 0x140a98b8c: mov ecx, edx
    rcx = t184;

    // 0x140a98b8e: shr r14, cl
    r14 = t185;

    // 0x140a98b91: xor r14, r9
    r14 = t186;

    // 0x140a98b94: imul r14, rsi
    r14 = t187;

    // 0x140a98b98: xor r14, r15
    r14 = t188;

    // 0x140a98bae: xor rcx, r14
    rcx = t189;

    // 0x140a98bb1: setne al
    rax = t190;

    // 0x140a98bbd: or rcx, r8
    rcx = t191;

    // 0x140a98bc0: sete sil
    rsi = t192;

    // 0x140a98bce: mov r9, r12
    r9 = v4809;

    // 0x140a98bd1: xor r9, r8
    r9 = t193;

    // 0x140a98bd4: imul r9, r8
    r9 = t194;

    // 0x140a98bd8: mov rdx, r9
    rdx = v4939;

    // 0x140a98bdb: shr rdx, 0x3c
    rdx = t195;

    // 0x140a98bdf: mov r14, r9
    r14 = v4939;

    // 0x140a98be8: shr r14, cl
    r14 = t196;

    // 0x140a98beb: mov ecx, edx
    rcx = t197;

    // 0x140a98bed: shr r14, cl
    r14 = t198;

    // 0x140a98bf0: xor r14, r9
    r14 = t199;

    // 0x140a98bf3: imul r14, r8
    r14 = t200;

    // 0x140a98bf7: xor r14, r15
    r14 = t201;

    // 0x140a98c09: setne al
    rax = t202;

    // 0x140a98c18: sete al
    rax = t203;

    // 0x140a98c1b: and eax, esi
    rax = t204;

    // 0x140a98c24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3254;

    // 0x140a98c28: and esi, dword ptr [rbp - 0x38]
    rsi = t205;

    // 0x140a98c36: sub rdi, rdx
    rdi = t206;

    // 0x140a98c46: add rdi, rdx
    rdi = t207;

    // 0x140a98c49: imul rax, qword ptr [rbp - 0x50]
    rax = t208;

    // 0x140a98c55: sub rdi, rax
    rdi = t209;

    // 0x140a98c62: add r15, rdi
    r15 = t210;

    // 0x140a98c6f: mov r11, r12
    r11 = v4809;

    // 0x140a98c72: xor r11, r9
    r11 = t211;

    // 0x140a98c75: imul r11, r9
    r11 = t212;

    // 0x140a98c79: mov rdx, r11
    rdx = v5138;

    // 0x140a98c7c: shr rdx, 0x3c
    rdx = t213;

    // 0x140a98c80: mov rdi, r11
    rdi = v5138;

    // 0x140a98c86: shr rdi, cl
    rdi = t214;

    // 0x140a98c89: mov ecx, edx
    rcx = t215;

    // 0x140a98c8b: shr rdi, cl
    rdi = t216;

    // 0x140a98c8e: xor rdi, r11
    rdi = t217;

    // 0x140a98c9b: mov rdx, r12
    rdx = v4809;

    // 0x140a98c9e: xor rdx, r11
    rdx = t218;

    // 0x140a98ca1: imul rdx, r11
    rdx = t219;

    // 0x140a98ca5: mov rax, rdx
    rax = v5190;

    // 0x140a98ca8: shr rax, 0x3c
    rax = t220;

    // 0x140a98cac: mov r14, rdx
    r14 = v5190;

    // 0x140a98cb2: shr r14, cl
    r14 = t221;

    // 0x140a98cb5: mov ecx, eax
    rcx = t222;

    // 0x140a98cb7: shr r14, cl
    r14 = t223;

    // 0x140a98cba: imul rdi, r9
    rdi = t224;

    // 0x140a98cbe: xor r14, rdx
    r14 = t225;

    // 0x140a98cc1: imul r14, r11
    r14 = t226;

    // 0x140a98cc5: imul r15, rsi
    r15 = t227;

    // 0x140a98cc9: xor r14, rdi
    r14 = t228;

    // 0x140a98cdb: sete cl
    rcx = t229;

    // 0x140a98cde: mov r9d, ecx
    r9 = t230;

    // 0x140a98cf1: mov rsi, r12
    rsi = v4809;

    // 0x140a98cf4: xor rsi, rax
    rsi = t231;

    // 0x140a98cf7: imul rsi, rax
    rsi = t232;

    // 0x140a98cfb: mov rdx, rsi
    rdx = v5290;

    // 0x140a98cfe: shr rdx, 0x3c
    rdx = t233;

    // 0x140a98d02: mov r11, rsi
    r11 = v5290;

    // 0x140a98d08: shr r11, cl
    r11 = t234;

    // 0x140a98d0b: mov ecx, edx
    rcx = t235;

    // 0x140a98d0d: shr r11, cl
    r11 = t236;

    // 0x140a98d10: xor r11, rsi
    r11 = t237;

    // 0x140a98d13: imul r11, rax
    r11 = t238;

    // 0x140a98d1e: xor r11, rdi
    r11 = t239;

    // 0x140a98d30: sete cl
    rcx = t240;

    // 0x140a98d33: mov r14, rcx
    r14 = v5370;

    // 0x140a98d44: mov rsi, r12
    rsi = v4809;

    // 0x140a98d47: xor rsi, rax
    rsi = t241;

    // 0x140a98d4a: imul rsi, rax
    rsi = t242;

    // 0x140a98d4e: mov rdx, rsi
    rdx = v5396;

    // 0x140a98d51: shr rdx, 0x3c
    rdx = t243;

    // 0x140a98d55: mov r11, rsi
    r11 = v5396;

    // 0x140a98d5b: shr r11, cl
    r11 = t244;

    // 0x140a98d5e: mov ecx, edx
    rcx = t245;

    // 0x140a98d60: shr r11, cl
    r11 = t246;

    // 0x140a98d63: xor r11, rsi
    r11 = t247;

    // 0x140a98d66: imul r11, rax
    r11 = t248;

    // 0x140a98d6a: mov esi, r14d
    rsi = t249;

    // 0x140a98d6d: and sil, r9b
    rsi = t250;

    // 0x140a98d70: xor r11, rdi
    r11 = t251;

    // 0x140a98d82: sete cl
    rcx = t252;

    // 0x140a98d85: mov edi, ecx
    rdi = t253;

    // 0x140a98d97: mov r11, r12
    r11 = v4809;

    // 0x140a98d9a: xor r11, rax
    r11 = t254;

    // 0x140a98d9d: imul r11, rax
    r11 = t255;

    // 0x140a98da1: mov rdx, r11
    rdx = v5498;

    // 0x140a98da4: shr rdx, 0x3c
    rdx = t256;

    // 0x140a98da8: mov r10, r11
    r10 = v5498;

    // 0x140a98dad: shr r10, cl
    r10 = t257;

    // 0x140a98db0: mov ecx, edx
    rcx = t258;

    // 0x140a98db2: shr r10, cl
    r10 = t259;

    // 0x140a98db5: xor r10, r11
    r10 = t260;

    // 0x140a98db8: imul r10, rax
    r10 = t261;

    // 0x140a98dc6: mov r11, r12
    r11 = v4809;

    // 0x140a98dc9: mov r9, r12
    r9 = v4809;

    // 0x140a98dcc: xor r11, rax
    r11 = t262;

    // 0x140a98dcf: imul r11, rax
    r11 = t263;

    // 0x140a98dd3: mov rdx, r11
    rdx = v5556;

    // 0x140a98dd6: shr rdx, 0x3c
    rdx = t264;

    // 0x140a98dda: mov r14, r11
    r14 = v5556;

    // 0x140a98ddf: shr r14, cl
    r14 = t265;

    // 0x140a98de2: mov ecx, edx
    rcx = t266;

    // 0x140a98de4: shr r14, cl
    r14 = t267;

    // 0x140a98de7: xor r14, r11
    r14 = t268;

    // 0x140a98dea: imul r14, rax
    r14 = t269;

    // 0x140a98dee: movzx r12d, sil
    r12 = t270;

    // 0x140a98df2: and r12d, edi
    r12 = t271;

    // 0x140a98df5: xor r14, r10
    r14 = t272;

    // 0x140a98e08: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x140a98e13: mov r8, qword ptr [r13 + 0x88]
    r8 = v2058;

    // 0x140a98e21: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x140a98e2f: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x140a98e3d: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x140a98e4b: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x140a98e59: mov rax, qword ptr [rbp - 0xd0]
    rax = v4523;

    // 0x140a98e67: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4474;

    // 0x140a98e6f: mov rax, qword ptr [rbp - 0x10]
    rax = v4588;

    // 0x140a98e77: mov rax, qword ptr [rbp - 0x30]
    rax = v4605;

    // 0x140a98e7f: sete r11b
    r11 = t273;

    // 0x140a98e83: mov r8d, r11d
    r8 = t274;

    // 0x140a98e97: mov r11, r9
    r11 = v5547;

    // 0x140a98e9a: xor r11, rsi
    r11 = t275;

    // 0x140a98e9d: imul r11, rsi
    r11 = t276;

    // 0x140a98ea1: mov rdx, r11
    rdx = v5781;

    // 0x140a98ea4: shr rdx, 0x3c
    rdx = t277;

    // 0x140a98ea8: mov r14, r11
    r14 = v5781;

    // 0x140a98eb0: shr r14, cl
    r14 = t278;

    // 0x140a98eb3: mov ecx, edx
    rcx = t279;

    // 0x140a98eb5: shr r14, cl
    r14 = t280;

    // 0x140a98eb8: mov rax, qword ptr [rbp - 0x70]
    rax = v4657;

    // 0x140a98ebc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4620;

    // 0x140a98ec4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4678;

    // 0x140a98ed2: xor r14, r11
    r14 = t281;

    // 0x140a98ed5: imul r14, rsi
    r14 = t282;

    // 0x140a98ee0: xor r14, r10
    r14 = t283;

    // 0x140a98ef2: sete sil
    rsi = t284;

    // 0x140a98f04: mov r11, r9
    r11 = v5547;

    // 0x140a98f07: xor r11, rdi
    r11 = t285;

    // 0x140a98f0a: imul r11, rdi
    r11 = t286;

    // 0x140a98f0e: mov rdx, r11
    rdx = v5915;

    // 0x140a98f11: shr rdx, 0x3c
    rdx = t287;

    // 0x140a98f15: mov r14, r11
    r14 = v5915;

    // 0x140a98f1a: shr r14, cl
    r14 = t288;

    // 0x140a98f1d: mov ecx, edx
    rcx = t289;

    // 0x140a98f1f: shr r14, cl
    r14 = t290;

    // 0x140a98f22: mov rcx, rax
    rcx = v5819;

    // 0x140a98f25: mov rax, qword ptr [rbp - 0x80]
    rax = v4717;

    // 0x140a98f2d: mov rax, qword ptr [rbp - 0x90]
    rax = v4732;

    // 0x140a98f38: xor r14, r11
    r14 = t291;

    // 0x140a98f3b: imul r14, rdi
    r14 = t292;

    // 0x140a98f3f: mov eax, esi
    rax = t293;

    // 0x140a98f41: and al, r8b
    rax = t294;

    // 0x140a98f44: xor r14, r10
    r14 = t295;

    // 0x140a98f59: sete cl
    rcx = t296;

    // 0x140a98f62: movzx eax, al
    rax = t297;

    // 0x140a98f65: and eax, ecx
    rax = t298;

    // 0x140a98f67: or eax, r12d
    rax = t299;

    // 0x140a98f6a: imul rax, qword ptr [rbp - 0x50]
    rax = t300;

    // 0x140a98f6f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5094;

    // 0x140a98f76: sub rax, rdx
    rax = t301;

    // 0x140a98f79: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2902;

    // 0x140a98f7d: mov r11, qword ptr [rbp - 0x88]
    r11 = v4749;

    // 0x140a98f84: sub rcx, r11
    rcx = t302;

    // 0x140a98f87: add rcx, rdx
    rcx = t303;

    // 0x140a98f8a: sub rax, r15
    rax = t304;

    // 0x140a98f8d: add rcx, r15
    rcx = t305;

    // 0x140a98f90: mov rdx, rcx
    rdx = v6088;

    // 0x140a98f9d: add rcx, rdx
    rcx = t306;

    // 0x140a98fa0: mov r10, qword ptr [rbp - 0x68]
    r10 = v3844;

    // 0x140a98fa4: imul rax, r10
    rax = t307;

    // 0x140a98fa8: add rcx, rax
    rcx = t308;

    // 0x140a98fab: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2867;

    // 0x140a98fb6: add r11, qword ptr [rbp - 0xc8]
    r11 = t309;

    // 0x140a98fbd: add r11, rcx
    r11 = v6128;

    // 0x140a98fca: mov r15, qword ptr [rbp - 0x60]
    r15 = v2818;

    // 0x140a98fd1: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5663;

    // 0x140a98fd8: mov rax, qword ptr [rbp - 0xa0]
    rax = v4637;

    // 0x140a9901c: imul r8, r12
    r8 = t310;

    // 0x140a99023: add rax, r8
    rax = t311;

    // 0x140a99026: imul rdx, qword ptr [rbp - 0x20]
    rdx = t312;

    // 0x140a9902b: sub rax, rdx
    rax = t313;

    // 0x140a99038: add rsi, rax
    rsi = t314;

    // 0x140a9904e: mov rdi, rax
    rdi = v6265;

    // 0x140a99055: add rcx, rdx
    rcx = t315;

    // 0x140a99062: add rax, rcx
    rax = t316;

    // 0x140a99065: imul rsi, r10
    rsi = t317;

    // 0x140a99069: add rax, rsi
    rax = t318;

    // 0x140a99081: add rax, rcx
    rax = v6337;

    // 0x140a9909f: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4314;

    // 0x140a990a9: mov rcx, r13
    rcx = v6388;

    // 0x140a990c3: add rax, rdx
    rax = v6420;

    // 0x140a990f5: mov r12, rbx
    r12 = v6122;

    // 0x140a990fb: add rcx, rax
    rcx = v6473;

    // 0x140a9910f: mov r8, r11
    r8 = v6438;

    // 0x140a99112: xor r8, rdi
    r8 = v6500;

    // 0x140a99119: mov rsi, r8
    rsi = v6511;

    // 0x140a99129: mov rax, r8
    rax = v6511;

    // 0x140a99143: mov r10, r11
    r10 = v6438;

    // 0x140a99146: mov rbx, r11
    rbx = v6438;

    // 0x140a99149: xor r10, r9
    r10 = v6568;

    // 0x140a99150: mov rsi, r10
    rsi = v6581;

    // 0x140a99157: mov r8, r10
    r8 = v6581;

    // 0x140a9917c: xor r11, r10
    r11 = v6636;

    // 0x140a99183: mov rsi, r11
    rsi = v6645;

    // 0x140a9918a: mov r9, r11
    r9 = v6645;

    // 0x140a99194: shr r9, cl
    r9 = v6662;

    // 0x140a991b8: mov r10, rbx
    r10 = v6572;

    // 0x140a991c2: xor r10, rax
    r10 = v6706;

    // 0x140a991c9: mov rsi, r10
    rsi = v6728;

    // 0x140a991d0: mov r11, r10
    r11 = v6728;

    // 0x140a99213: mov r10, rbx
    r10 = v6572;

    // 0x140a99216: xor r10, r9
    r10 = v6813;

    // 0x140a9921d: mov rsi, r10
    rsi = v6824;

    // 0x140a99224: mov r11, r10
    r11 = v6824;

    // 0x140a99259: mov r13, qword ptr [rbp - 0x18]
    r13 = v3354;

    // 0x140a9925d: mov r8, r13
    r8 = v6896;

    // 0x140a99260: xor r8, rsi
    r8 = t319;

    // 0x140a99263: imul r8, rsi
    r8 = t320;

    // 0x140a99267: mov rdx, r8
    rdx = v6907;

    // 0x140a9926a: shr rdx, 0x3c
    rdx = t321;

    // 0x140a9926e: mov r11, r8
    r11 = v6907;

    // 0x140a99278: shr r11, cl
    r11 = t322;

    // 0x140a9927b: mov ecx, edx
    rcx = t323;

    // 0x140a9927d: shr r11, cl
    r11 = t324;

    // 0x140a99287: xor r11, r8
    r11 = t325;

    // 0x140a9928a: imul r11, rsi
    r11 = t326;

    // 0x140a9928e: xor r11, qword ptr [rbp - 0x98]
    r11 = t327;

    // 0x140a992a9: sub rbx, r9
    rbx = v6981;

    // 0x140a992b7: add rbx, r9
    rbx = v6950;

    // 0x140a992ba: sub r11, rbx
    r11 = v6965;

    // 0x140a992c7: add r9, r11
    r9 = t328;

    // 0x140a992d4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x140a992d8: mov rsi, rdi
    rsi = v7047;

    // 0x140a992db: xor rsi, rax
    rsi = t329;

    // 0x140a992de: imul rsi, rax
    rsi = t330;

    // 0x140a992e2: mov rdx, rsi
    rdx = v7058;

    // 0x140a992e5: shr rdx, 0x3c
    rdx = t331;

    // 0x140a992e9: mov r11, rsi
    r11 = v7058;

    // 0x140a992f2: shr r11, cl
    r11 = t332;

    // 0x140a992f5: mov ecx, edx
    rcx = t333;

    // 0x140a992f7: shr r11, cl
    r11 = t334;

    // 0x140a992fa: xor r11, rsi
    r11 = t335;

    // 0x140a992fd: imul r11, rax
    r11 = t336;

    // 0x140a9930b: mov rsi, rdi
    rsi = v7047;

    // 0x140a9930e: mov r10, rdi
    r10 = v7047;

    // 0x140a99311: xor rsi, rax
    rsi = t337;

    // 0x140a99314: imul rsi, rax
    rsi = t338;

    // 0x140a99318: mov rdx, rsi
    rdx = v7118;

    // 0x140a9931b: shr rdx, 0x3c
    rdx = t339;

    // 0x140a9931f: mov rdi, rsi
    rdi = v7118;

    // 0x140a99325: shr rdi, cl
    rdi = t340;

    // 0x140a99328: mov ecx, edx
    rcx = t341;

    // 0x140a9932a: shr rdi, cl
    rdi = t342;

    // 0x140a9932d: xor rdi, rsi
    rdi = t343;

    // 0x140a99330: imul rdi, rax
    rdi = t344;

    // 0x140a99334: mov rax, qword ptr [rbp - 0xb0]
    rax = v5028;

    // 0x140a99349: xor rdi, r11
    rdi = t345;

    // 0x140a99359: xor rax, rdi
    rax = t346;

    // 0x140a99360: sete r8b
    r8 = t347;

    // 0x140a9936e: mov rsi, r10
    rsi = v7109;

    // 0x140a99371: xor rsi, rax
    rsi = t348;

    // 0x140a99374: imul rsi, rax
    rsi = t349;

    // 0x140a99378: mov rdx, rsi
    rdx = v7234;

    // 0x140a9937b: shr rdx, 0x3c
    rdx = t350;

    // 0x140a9937f: mov rdi, rsi
    rdi = v7234;

    // 0x140a99385: shr rdi, cl
    rdi = t351;

    // 0x140a99388: mov ecx, edx
    rcx = t352;

    // 0x140a9938a: shr rdi, cl
    rdi = t353;

    // 0x140a9938d: xor rdi, rsi
    rdi = t354;

    // 0x140a99390: imul rdi, rax
    rdi = t355;

    // 0x140a99397: xor rdi, r11
    rdi = t356;

    // 0x140a993a6: xor rax, rdi
    rax = t357;

    // 0x140a993ad: sete sil
    rsi = t358;

    // 0x140a993bb: mov rdi, r10
    rdi = v7109;

    // 0x140a993be: xor rdi, rax
    rdi = t359;

    // 0x140a993c1: imul rdi, rax
    rdi = t360;

    // 0x140a993c5: mov rdx, rdi
    rdx = v7333;

    // 0x140a993c8: shr rdx, 0x3c
    rdx = t361;

    // 0x140a993cc: mov r14, rdi
    r14 = v7333;

    // 0x140a993d2: shr r14, cl
    r14 = t362;

    // 0x140a993d5: mov ecx, edx
    rcx = t363;

    // 0x140a993d7: shr r14, cl
    r14 = t364;

    // 0x140a993da: xor r14, rdi
    r14 = t365;

    // 0x140a993dd: imul r14, rax
    r14 = t366;

    // 0x140a993e1: xor r14, r11
    r14 = t367;

    // 0x140a993f0: xor rax, r14
    rax = t368;

    // 0x140a993f7: sete dil
    rdi = t369;

    // 0x140a99405: mov r14, r10
    r14 = v7109;

    // 0x140a99408: xor r14, rax
    r14 = t370;

    // 0x140a9940b: imul r14, rax
    r14 = t371;

    // 0x140a9940f: mov rdx, r14
    rdx = v7425;

    // 0x140a99412: shr rdx, 0x3c
    rdx = t372;

    // 0x140a99416: mov r10, r14
    r10 = v7425;

    // 0x140a9941c: shr r10, cl
    r10 = t373;

    // 0x140a9941f: mov ecx, edx
    rcx = t374;

    // 0x140a99421: shr r10, cl
    r10 = t375;

    // 0x140a99424: and edi, esi
    rdi = t376;

    // 0x140a9942d: xor r10, r14
    r10 = t377;

    // 0x140a99430: imul r10, rax
    r10 = t378;

    // 0x140a99434: xor r10, r11
    r10 = t379;

    // 0x140a9943e: add r9, rbx
    r9 = v7019;

    // 0x140a99441: mov rax, r10
    rax = v7496;

    // 0x140a99444: sub rax, r9
    rax = v7522;

    // 0x140a99451: mov r14, r13
    r14 = v6896;

    // 0x140a99454: mov r8, r13
    r8 = v6896;

    // 0x140a99457: xor r8, r10
    r8 = t380;

    // 0x140a9945a: imul r8, r10
    r8 = t381;

    // 0x140a9945e: mov rdx, r8
    rdx = v7545;

    // 0x140a99461: shr rdx, 0x3c
    rdx = t382;

    // 0x140a99465: mov rbx, r8
    rbx = v7545;

    // 0x140a9946b: shr rbx, cl
    rbx = t383;

    // 0x140a9946e: mov ecx, edx
    rcx = t384;

    // 0x140a99470: shr rbx, cl
    rbx = t385;

    // 0x140a9947d: add r13, rax
    r13 = t386;

    // 0x140a99480: xor rbx, r8
    rbx = t387;

    // 0x140a99483: imul rbx, r10
    rbx = t388;

    // 0x140a99487: xor rbx, qword ptr [rbp - 0xa8]
    rbx = t389;

    // 0x140a9949d: mov rax, rbx
    rax = v7600;

    // 0x140a994a0: sub rax, r11
    rax = v7624;

    // 0x140a994ad: add r8, rax
    r8 = t390;

    // 0x140a994b0: mov r10, qword ptr [rbp - 0x20]
    r10 = v5049;

    // 0x140a994bb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3844;

    // 0x140a994c2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5891;

    // 0x140a994c6: and edi, dword ptr [rbp - 0xd8]
    rdi = t391;

    // 0x140a994d6: xor r14, r12
    r14 = t392;

    // 0x140a994d9: imul r14, r12
    r14 = t393;

    // 0x140a994dd: mov rdx, r14
    rdx = v7692;

    // 0x140a994e0: shr rdx, 0x3c
    rdx = t394;

    // 0x140a994e4: mov rax, r14
    rax = v7692;

    // 0x140a994ea: shr rax, cl
    rax = t395;

    // 0x140a994ed: mov ecx, edx
    rcx = t396;

    // 0x140a994ef: shr rax, cl
    rax = t397;

    // 0x140a994f2: and edi, dword ptr [rbp - 0x90]
    rdi = t398;

    // 0x140a994fc: xor rax, r14
    rax = t399;

    // 0x140a994ff: imul rax, r12
    rax = t400;

    // 0x140a99503: xor rax, qword ptr [rbp - 0x130]
    rax = t401;

    // 0x140a9950e: add r11, r8
    r11 = v7763;

    // 0x140a9951b: sub rsi, r11
    rsi = v7775;

    // 0x140a99522: sub rax, r9
    rax = v7756;

    // 0x140a99525: sub rax, r13
    rax = v7789;

    // 0x140a99528: sub rax, r8
    rax = v7797;

    // 0x140a9952b: sub rax, rsi
    rax = v7805;

    // 0x140a99538: add r14, rax
    r14 = t402;

    // 0x140a9953b: mov r12, qword ptr [rbp - 0x38]
    r12 = v5370;

    // 0x140a9953f: and r12d, dword ptr [rbp - 0xe0]
    r12 = t403;

    // 0x140a99546: and r12d, dword ptr [rbp - 0xdc]
    r12 = t404;

    // 0x140a99557: mov rax, qword ptr [rbp - 0x18]
    rax = v3354;

    // 0x140a9955b: xor rax, rdi
    rax = t405;

    // 0x140a9955e: imul rax, rdi
    rax = t406;

    // 0x140a99562: mov rdx, rax
    rdx = v7860;

    // 0x140a99565: shr rdx, 0x3c
    rdx = t407;

    // 0x140a99569: mov r10, rax
    r10 = v7860;

    // 0x140a9956f: shr r10, cl
    r10 = t408;

    // 0x140a99572: mov ecx, edx
    rcx = t409;

    // 0x140a99574: shr r10, cl
    r10 = t410;

    // 0x140a99577: xor r10, rax
    r10 = t411;

    // 0x140a9957a: imul r10, rdi
    r10 = t412;

    // 0x140a9957e: xor r10, qword ptr [rbp - 0x138]
    r10 = t413;

    // 0x140a99585: sub r10, r9
    r10 = v7905;

    // 0x140a99588: sub r10, r13
    r10 = v7912;

    // 0x140a9958b: sub r10, r8
    r10 = v7920;

    // 0x140a9958e: mov rax, qword ptr [rbp - 0x10]
    rax = v7727;

    // 0x140a99598: mov r15, rax
    r15 = v7938;

    // 0x140a9959b: sub r10, rsi
    r10 = v7928;

    // 0x140a9959e: sub r10, r14
    r10 = v7951;

    // 0x140a995ab: add rax, r10
    rax = t414;

    // 0x140a995ae: add r11, qword ptr [rbp - 0x118]
    r11 = v5637;

    // 0x140a995b5: add r11, rsi
    r11 = v7977;

    // 0x140a995b8: add r11, r14
    r11 = v7985;

    // 0x140a995c8: mov rsi, r12
    rsi = v7842;

    // 0x140a995d1: mov r11, rsi
    r11 = v8013;

    // 0x140a995d4: add rdx, rax
    rdx = v8003;

    // 0x140a995db: mov r13, qword ptr [rbp - 0x188]
    r13 = v2837;

    // 0x140a995e2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5010;

    // 0x140a995e9: or rcx, r13
    rcx = t415;

    // 0x140a995ec: mov rax, qword ptr [rbp - 0x150]
    rax = v4899;

    // 0x140a995f3: or rax, rcx
    rax = t416;

    // 0x140a995f6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4794;

    // 0x140a995fd: or rdx, rax
    rdx = t417;

    // 0x140a9960a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2818;

    // 0x140a9961e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2792;

    // 0x140a99622: add rdi, rcx
    rdi = t418;

    // 0x140a99625: mov r10, qword ptr [rbp - 0x20]
    r10 = v7646;

    // 0x140a99629: or r10, qword ptr [rbp - 0x30]
    r10 = v7467;

    // 0x140a9962d: or rdx, r10
    rdx = v8067;

    // 0x140a99630: or rdx, rbx
    rdx = v8114;

    // 0x140a99633: mov r9, rbx
    r9 = v7666;

    // 0x140a9963a: imul rdi, rdx
    rdi = t419;

    // 0x140a9963e: mov r14, rdx
    r14 = v8121;

    // 0x140a99648: add rcx, qword ptr [rbp - 0x110]
    rcx = v8087;

    // 0x140a9964f: sub rcx, rdi
    rcx = t420;

    // 0x140a99652: add rdi, rax
    rdi = t421;

    // 0x140a99666: sub rax, rdi
    rax = t422;

    // 0x140a99669: sub rax, rcx
    rax = v8195;

    // 0x140a99676: add rdx, rax
    rdx = t423;

    // 0x140a99679: add rdi, rcx
    rdi = v8174;

    // 0x140a99686: add r8, rdi
    r8 = t424;

    // 0x140a9968d: add r8, rdx
    r8 = v8231;

    // 0x140a9969d: sub rax, qword ptr [rbp - 0x160]
    rax = t425;

    // 0x140a996a4: mov rbx, qword ptr [rbp - 0x158]
    rbx = v4565;

    // 0x140a996ab: imul rbx, r14
    rbx = t426;

    // 0x140a996af: sub rax, rbx
    rax = t427;

    // 0x140a996bc: add rcx, rax
    rcx = t428;

    // 0x140a996bf: mov r12, r15
    r12 = v7949;

    // 0x140a996ca: mov r15, qword ptr [rbp - 0x140]
    r15 = v5650;

    // 0x140a996d1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4544;

    // 0x140a996d8: add rdx, r15
    rdx = t429;

    // 0x140a996db: sub rdx, rbx
    rdx = t430;

    // 0x140a996de: sub rdx, rcx
    rdx = v8321;

    // 0x140a996e1: add rbx, qword ptr [rbp - 0xd0]
    rbx = t431;

    // 0x140a996e8: add rbx, rcx
    rbx = v8337;

    // 0x140a996ef: mov r14, r11
    r14 = v8024;

    // 0x140a996f6: add rbx, rdx
    rbx = v8345;

    // 0x140a996f9: mov r11, r15
    r11 = v8309;

    // 0x140a996fc: mov rax, qword ptr [rbp - 0x88]
    rax = v6572;

    // 0x140a99703: sub r11, rax
    r11 = v8378;

    // 0x140a99706: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7002;

    // 0x140a9970a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7165;

    // 0x140a99711: or rcx, rdi
    rcx = v8392;

    // 0x140a99714: or rcx, r10
    rcx = v8107;

    // 0x140a99717: or rcx, r9
    rcx = v8128;

    // 0x140a9971a: or r14, r12
    r14 = v8292;

    // 0x140a9971d: or rcx, r14
    rcx = v8415;

    // 0x140a99724: add r11, rax
    r11 = v8380;

    // 0x140a99733: mov rsi, rdi
    rsi = v8392;

    // 0x140a99743: sete al
    rax = t432;

    // 0x140a99746: mov edi, dword ptr [rbp - 0xe4]
    rdi = t433;

    // 0x140a9974c: and edi, eax
    rdi = t434;

    // 0x140a9974e: mov al, byte ptr [rbp - 2]
    rax = t435;

    // 0x140a99751: or al, r13b
    rax = t436;

    // 0x140a99754: movzx r10d, al
    r10 = t437;

    // 0x140a99758: or r10d, edi
    r10 = t438;

    // 0x140a9975b: and edx, r10d
    rdx = t439;

    // 0x140a9975e: or rdx, r14
    rdx = v8525;

    // 0x140a9976b: imul rax, rdx
    rax = t440;

    // 0x140a99779: add r9, rax
    r9 = t441;

    // 0x140a9977c: imul r9, qword ptr [rbp - 0xf8]
    r9 = t442;

    // 0x140a99784: mov rax, qword ptr [rbp - 0x78]
    rax = v7302;

    // 0x140a99788: or rax, qword ptr [rbp - 0x80]
    rax = t443;

    // 0x140a9978c: sub r15, qword ptr [rbp - 0x108]
    r15 = t444;

    // 0x140a99793: or rax, qword ptr [rbp - 0x70]
    rax = t445;

    // 0x140a997a1: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6481;

    // 0x140a997ac: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x140a997b3: mov rax, qword ptr [rbp - 0x18]
    rax = v8026;

    // 0x140a997d5: setne al
    rax = t446;

    // 0x140a997d8: mov r8, r13
    r8 = v8045;

    // 0x140a997db: or al, r8b
    rax = t447;

    // 0x140a997de: mov r13, qword ptr [rbp - 0x178]
    r13 = v3896;

    // 0x140a997e5: or r13b, r8b
    r13 = t448;

    // 0x140a997f9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7002;

    // 0x140a9980f: add r11, rdi
    r11 = v8695;

    // 0x140a99812: mov rdi, rsi
    rdi = v8466;

    // 0x140a9981c: movzx r8d, al
    r8 = t449;

    // 0x140a99823: movzx eax, r13b
    rax = t450;

    // 0x140a9982d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7949;

    // 0x140a99837: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4523;

    // 0x140a9983e: mov r9, rdi
    r9 = v8755;

    // 0x140a99841: mov r10, qword ptr [rbp - 0x108]
    r10 = v5676;

    // 0x140a99848: sub r9, r10
    r9 = t451;

    // 0x140a9984b: add r10, rax
    r10 = v8759;

    // 0x140a9984e: sub r9, rax
    r9 = v8761;

    // 0x140a99851: mov r15, qword ptr [rbp - 0x38]
    r15 = v8024;

    // 0x140a99859: add r9, r10
    r9 = v8769;

    // 0x140a99864: mov r10, qword ptr [rbp - 0x110]
    r10 = v5689;

    // 0x140a9986b: mov rax, r10
    rax = v8810;

    // 0x140a99883: add r9, qword ptr [rbp - 0x40]
    r9 = v6337;

    // 0x140a99899: imul rax, rdx
    rax = t452;

    // 0x140a998a7: add rcx, rax
    rcx = t453;

    // 0x140a998aa: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t454;

    // 0x140a998ba: mov rcx, r10
    rcx = v8810;

    // 0x140a998bd: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5702;

    // 0x140a998c4: sub rdx, r10
    rdx = v8888;

    // 0x140a998c7: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t455;

    // 0x140a998cf: mov rax, rdi
    rax = v8755;

    // 0x140a998d2: sub rax, r10
    rax = v8902;

    // 0x140a998d5: sub rax, rdx
    rax = t456;

    // 0x140a998dc: add rax, rdx
    rax = v8898;

    // 0x140a998df: add rcx, rax
    rcx = v8924;

    // 0x140a998e2: neg rax
    rax = t457;

    // 0x140a998e9: add rax, rcx
    rax = v8932;

    // 0x140a998fe: mov rcx, rax
    rcx = v8971;

    // 0x140a99901: sub rcx, r14
    rcx = v8973;

    // 0x140a99904: mov rsi, rbx
    rsi = v8678;

    // 0x140a9990b: mov r9, qword ptr [rbp - 0x190]
    r9 = v3982;

    // 0x140a99912: sub r9, r14
    r9 = v8989;

    // 0x140a99919: sub r9, rcx
    r9 = v8991;

    // 0x140a99926: sub rcx, rdx
    rcx = v9009;

    // 0x140a99929: mov r10, qword ptr [rbp - 0x30]
    r10 = v7467;

    // 0x140a99931: add rdx, rcx
    rdx = v9021;

    // 0x140a99934: sub r9, rcx
    r9 = v9001;

    // 0x140a99937: mov r14, qword ptr [rbp - 0x20]
    r14 = v7646;

    // 0x140a9993f: add r9, rdx
    r9 = v9025;

    // 0x140a99942: sub rax, r9
    rax = v8971;

    // 0x140a99945: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7666;

    // 0x140a9994d: add rax, r9
    rax = v9047;

    // 0x140a99970: mov rdx, rcx
    rdx = v9097;

    // 0x140a9997a: mov r15, rsi
    r15 = v8983;

    // 0x140a9997d: add rdx, rax
    rdx = v9090;

    // 0x140a99980: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5637;

    // 0x140a99987: mov rax, qword ptr [rbp - 0xc0]
    rax = v5663;

    // 0x140a99991: mov r13, qword ptr [rbp - 0x50]
    r13 = v6950;

    // 0x140a99995: add r13, rax
    r13 = v9127;

    // 0x140a9999b: add rax, qword ptr [rbp - 0xa8]
    rax = t458;

    // 0x140a999b3: mov rsi, r10
    rsi = v9019;

    // 0x140a999b6: sub rax, r9
    rax = v9153;

    // 0x140a999c3: add r10, rax
    r10 = t459;

    // 0x140a999c6: add r9, rdx
    r9 = v9115;

    // 0x140a999cd: add r9, r10
    r9 = v9195;

    // 0x140a999e4: add rax, rcx
    rax = v9225;

    // 0x140a999f9: mov rcx, rax
    rcx = v9256;

    // 0x140a99a03: add rcx, r13
    rcx = v9137;

    // 0x140a99a17: add rdx, rcx
    rdx = v9272;

    // 0x140a99a2e: add rcx, rax
    rcx = v9312;

    // 0x140a99a43: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7496;

    // 0x140a99a4a: sub rax, rcx
    rax = t460;

    // 0x140a99a4d: or r8, rbx
    r8 = v8715;

    // 0x140a99a50: imul r8, rax
    r8 = t461;

    // 0x140a99a54: add rcx, rdi
    rcx = t462;

    // 0x140a99a61: add rax, rcx
    rax = t463;

    // 0x140a99a64: add rax, r8
    rax = t464;

    // 0x140a99a6f: mov r10, qword ptr [rbp - 0x48]
    r10 = v8680;

    // 0x140a99a73: sub r10, r11
    r10 = v9403;

    // 0x140a99a80: add rcx, r10
    rcx = v9413;

    // 0x140a99a87: sub r10, rcx
    r10 = v9405;

    // 0x140a99a94: add rdi, r10
    rdi = v9435;

    // 0x140a99aa5: mov rdx, r15
    rdx = v9113;

    // 0x140a99aac: sub r10, rdi
    r10 = v9427;

    // 0x140a99aaf: add r8, r10
    r8 = v9449;

    // 0x140a99ab6: sub r10, r8
    r10 = v9457;

    // 0x140a99ac3: add rax, r10
    rax = v9485;

    // 0x140a99acb: sub r10, rax
    r10 = v9477;

    // 0x140a99ad8: add r9, r10
    r9 = v9507;

    // 0x140a99ae0: add rdx, qword ptr [rbp - 0xc0]
    rdx = v5663;

    // 0x140a99ae7: add rdx, r11
    rdx = v9521;

    // 0x140a99aea: add rdx, rcx
    rdx = v9529;

    // 0x140a99aed: add rdx, rdi
    rdx = v9537;

    // 0x140a99af0: add rdx, r8
    rdx = v9545;

    // 0x140a99af3: add rdx, rax
    rdx = v9553;

    // 0x140a99af6: add rdx, r9
    rdx = v9561;

    // 0x140a99b11: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9237;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9324;

    // 0x14038d65a: mov rsp, r12
    rsp = v8589;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t465;
    zmm0 = t466;
    zmm0 = t467;
    zmm0 = t468;
    zmm0 = t469;
    zmm0 = t470;
    zmm0 = t471;
    zmm0 = t472;
    zmm0 = t473;
    zmm0 = t474;

    // 0x14038d691: mov r12, rsp
    r12 = v10415;

    // 0x1415a8f01: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v10479;

    // 0x1415a8f09: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v10494;

    // 0x1415a8f1b: mov rsi, rax
    rsi = v10564;

    // 0x1415a8f1e: mov rbx, rax
    rbx = v10564;

    // 0x1415a8f21: xor rsi, rdi
    rsi = v10570;

    // 0x1415a8f28: mov rdx, rsi
    rdx = v10583;

    // 0x1415a8f36: mov r8, rsi
    r8 = v10583;

    // 0x1415a8f40: shr r8, cl
    r8 = v10617;

    // 0x1415a8f50: mov r11, rbx
    r11 = v10574;

    // 0x1415a8f53: mov r14, rbx
    r14 = v10574;

    // 0x1415a8f56: xor r11, r10
    r11 = v10640;

    // 0x1415a8f5d: mov rdx, r11
    rdx = v10653;

    // 0x1415a8f64: mov rsi, r11
    rsi = v10653;

    // 0x1415a8f93: xor rbx, r11
    rbx = v10710;

    // 0x1415a8f9a: mov rdx, rbx
    rdx = v10719;

    // 0x1415a8fa1: mov r10, rbx
    r10 = v10719;

    // 0x1415a8fcf: mov rbx, r14
    rbx = v10644;

    // 0x1415a8fd2: mov r13, r14
    r13 = v10644;

    // 0x1415a8fda: xor rbx, r11
    rbx = v10780;

    // 0x1415a8fe1: mov rdx, rbx
    rdx = v10804;

    // 0x1415a8fe8: mov r14, rbx
    r14 = v10804;

    // 0x1415a9021: mov r10, r13
    r10 = v10784;

    // 0x1415a9024: xor r10, r8
    r10 = v10887;

    // 0x1415a902b: mov rdx, r10
    rdx = v10898;

    // 0x1415a9032: mov r11, r10
    r11 = v10898;

    // 0x1415a90a0: mov r11, r9
    r11 = v10566;

    // 0x1415a90aa: mov rdx, r11
    rdx = v11045;

    // 0x1415a90b4: mov rsi, r15
    rsi = v10568;

    // 0x1415a90c0: mov r10, r11
    r10 = v11045;

    // 0x1415a90ca: shr r10, cl
    r10 = v11092;

    // 0x1415a90de: mov rbx, r9
    rbx = v10566;

    // 0x1415a90e8: mov rdx, rbx
    rdx = v11130;

    // 0x1415a90ef: mov r8, rbx
    r8 = v11130;

    // 0x1415a9113: mov r14, rcx
    r14 = v11183;

    // 0x1415a9128: mov r11, r9
    r11 = v10566;

    // 0x1415a9132: mov rdx, r11
    rdx = v11214;

    // 0x1415a9139: mov rbx, r11
    rbx = v11214;

    // 0x1415a915d: mov r15, rcx
    r15 = v11267;

    // 0x1415a9172: mov r11, r9
    r11 = v10566;

    // 0x1415a917c: mov rdx, r11
    rdx = v11298;

    // 0x1415a9183: mov rbx, r11
    rbx = v11298;

    // 0x1415a91c2: sub r10, r12
    r10 = v11389;

    // 0x1415a91c5: imul r10, rcx
    r10 = v11391;

    // 0x1415a91c9: mov rcx, r15
    rcx = v11274;

    // 0x1415a91df: mov r15, r9
    r15 = v10566;

    // 0x1415a91e9: mov rdx, r15
    rdx = v11432;

    // 0x1415a91f0: mov r14, r15
    r14 = v11432;

    // 0x1415a920e: mov r13, r9
    r13 = v10566;

    // 0x1415a9218: mov rdx, r13
    rdx = v11487;

    // 0x1415a921f: mov r11, r13
    r11 = v11487;

    // 0x1415a9252: mov r15, r9
    r15 = v10566;

    // 0x1415a925c: mov rdx, r15
    rdx = v11569;

    // 0x1415a9263: mov r13, r15
    r13 = v11569;

    // 0x1415a9296: mov r15, r9
    r15 = v10566;

    // 0x1415a92a0: mov rdx, r15
    rdx = v11651;

    // 0x1415a92a7: mov r13, r15
    r13 = v11651;

    // 0x1415a92e7: mov r14, r9
    r14 = v10566;

    // 0x1415a92f1: mov rdx, r14
    rdx = v11756;

    // 0x1415a92f8: mov r15, r14
    r15 = v11756;

    // 0x1415a930b: mov rcx, rax
    rcx = v11791;

    // 0x1415a9325: add r10, r12
    r10 = v11399;

    // 0x1415a9328: mov rax, r15
    rax = v11822;

    // 0x1415a9349: mov rbp, qword ptr [rsp + 0x20]
    rbp = v10568;

    // 0x1415a9354: add r8, r10
    r8 = v11840;

    // 0x1415a9357: mov rax, qword ptr [rsp + 0x30]
    rax = v10424;

    // 0x1415a936d: mov r11, rdi
    r11 = v11896;

    // 0x1415a9370: xor r11, rsi
    r11 = v11898;

    // 0x1415a9377: mov rdx, r11
    rdx = v11909;

    // 0x1415a9384: mov r10, r11
    r10 = v11909;

    // 0x1415a93a2: mov r14, rdi
    r14 = v11896;

    // 0x1415a93a5: xor r14, r11
    r14 = v11970;

    // 0x1415a93ac: mov rdx, r14
    rdx = v11981;

    // 0x1415a93b3: mov rsi, r14
    rsi = v11981;

    // 0x1415a93e1: mov r14, rdi
    r14 = v11896;

    // 0x1415a93e4: xor r14, r10
    r14 = v12041;

    // 0x1415a93eb: mov rdx, r14
    rdx = v12052;

    // 0x1415a93f2: mov r15, r14
    r15 = v12052;

    // 0x1415a942f: imul r12, rdx
    r12 = v12123;

    // 0x1415a9444: mov r14, rdi
    r14 = v11896;

    // 0x1415a9447: xor r14, r11
    r14 = v12157;

    // 0x1415a944e: mov rdx, r14
    rdx = v12168;

    // 0x1415a9455: mov r13, r14
    r13 = v12168;

    // 0x1415a9481: mov r15, rdx
    r15 = v12243;

    // 0x1415a948e: mov rbx, rdi
    rbx = v11896;

    // 0x1415a9491: xor rbx, r11
    rbx = v12247;

    // 0x1415a9498: mov rdx, rbx
    rdx = v12258;

    // 0x1415a949f: mov r14, rbx
    r14 = v12258;

    // 0x1415a94b0: mov rcx, r15
    rcx = v12245;

    // 0x1415a94fa: mov rdx, rdi
    rdx = v11896;

    // 0x1415a94fd: xor rdx, r14
    rdx = v12387;

    // 0x1415a9504: mov r10, rdx
    r10 = v12398;

    // 0x1415a950d: mov rsi, rbp
    rsi = v11874;

    // 0x1415a9512: mov r11, rdx
    r11 = v12398;

    // 0x1415a952a: mov rbx, rdi
    rbx = v11896;

    // 0x1415a952d: xor rbx, r13
    rbx = v12442;

    // 0x1415a9534: mov rbp, rbx
    rbp = v12453;

    // 0x1415a953b: mov r10, rbx
    r10 = v12453;

    // 0x1415a9548: xor r11, rdx
    r11 = v12398;

    // 0x1415a954f: xor r10, rbx
    r10 = v12453;

    // 0x1415a9563: mov r13, rdi
    r13 = v11896;

    // 0x1415a9566: xor r13, rbx
    r13 = v12515;

    // 0x1415a956d: mov rdx, r13
    rdx = v12526;

    // 0x1415a9574: mov r14, r13
    r14 = v12526;

    // 0x1415a95a2: xor rdi, r11
    rdi = v12586;

    // 0x1415a95a9: mov rdx, rdi
    rdx = v12595;

    // 0x1415a95b0: mov rbx, rdi
    rbx = v12595;

    // 0x1415a95f2: lea r10, [r12 + r15]
    r10 = v12144;

    // 0x1415a961c: mov rdx, r9
    rdx = v10566;

    // 0x1415a9626: mov rdi, rdx
    rdi = v12739;

    // 0x1415a962d: mov r14, rdx
    r14 = v12739;

    // 0x1415a9644: mov r13, r9
    r13 = v10566;

    // 0x1415a964e: mov rbx, r13
    rbx = v12783;

    // 0x1415a9655: mov rdi, r13
    rdi = v12783;

    // 0x1415a9662: xor r14, rdx
    r14 = v12739;

    // 0x1415a967d: mov rbx, r9
    rbx = v10566;

    // 0x1415a9687: mov rdx, rbx
    rdx = v12856;

    // 0x1415a968e: mov r13, rbx
    r13 = v12856;

    // 0x1415a96a8: xor r13, rbx
    r13 = v12856;

    // 0x1415a96cc: mov rbx, r9
    rbx = v10566;

    // 0x1415a96d6: mov rdx, rbx
    rdx = v12943;

    // 0x1415a96dd: mov r13, rbx
    r13 = v12943;

    // 0x1415a9711: mov r13, rcx
    r13 = v13021;

    // 0x1415a9725: mov rdx, r9
    rdx = v13039;

    // 0x1415a972c: mov rdi, r9
    rdi = v13039;

    // 0x1415a9739: xor rdi, r9
    rdi = v13039;

    // 0x1415a9748: mov rax, rdi
    rax = v13083;

    // 0x1415a9751: sub rax, r15
    rax = v13111;

    // 0x1415a9754: sub rax, r11
    rax = v13119;

    // 0x1415a9764: mov r9, qword ptr [rsp + 0x30]
    r9 = v10424;

    // 0x1415a9769: mov rax, qword ptr [r9]
    rax = v10447;

    // 0x1415a9774: add r10, r11
    r10 = v13160;

    // 0x1415a9788: add rax, rdx
    rax = v13178;

    // 0x1415a978f: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12295;

    // 0x1415a9794: or rdi, qword ptr [rsp + 0x60]
    rdi = v12131;

    // 0x1415a97a3: mov rcx, qword ptr [rsp + 0x20]
    rcx = v10568;

    // 0x1415a97ab: mov rdx, qword ptr [r9 + 0x30]
    rdx = v8370;

    // 0x1415a97af: sub rdx, rax
    rdx = t475;

    // 0x1415a97bc: add rsi, rdx
    rsi = t476;

    // 0x1415a97ce: mov r10, rcx
    r10 = v13220;

    // 0x1415a97d9: mov rcx, qword ptr [rsp + 0x38]
    rcx = v11002;

    // 0x1415a97de: or rcx, rdi
    rcx = v13211;

    // 0x1415a97eb: mov rdx, qword ptr [rsp + 0x28]
    rdx = v12680;

    // 0x1415a97f0: or rax, rdx
    rax = v13305;

    // 0x1415a97f8: or rax, r13
    rax = v13028;

    // 0x1415a97fb: or rax, rcx
    rax = v13276;

    // 0x1415a97fe: mov rcx, qword ptr [rsp + 0x40]
    rcx = v11791;

    // 0x1415a9803: or rax, rcx
    rax = v13332;

    // 0x1415a9806: imul rsi, rax
    rsi = v13241;

    // 0x1415a980a: add rbx, rsi
    rbx = t477;

    // 0x1415a980d: or rdx, qword ptr [rsp + 0x48]
    rdx = v11340;

    // 0x1415a9812: mov rbp, qword ptr [rsp + 0x98]
    rbp = v10963;

    // 0x1415a981a: or rdx, rbp
    rdx = v13360;

    // 0x1415a9820: mov rsi, r13
    rsi = v13028;

    // 0x1415a9823: or rsi, rcx
    rsi = v13339;

    // 0x1415a9826: or rsi, rdx
    rsi = v13376;

    // 0x1415a9833: imul rdx, rsi
    rdx = v13399;

    // 0x1415a9851: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v8791;

    // 0x1415a9858: sub rdx, r8
    rdx = t478;

    // 0x1415a9865: add r10, rdx
    r10 = t479;

    // 0x1415a9868: mov rdx, qword ptr [r9 + 8]
    rdx = v8243;

    // 0x1415a9873: sub rdx, rdi
    rdx = v13444;

    // 0x1415a9876: imul rdx, rax
    rdx = v13448;

    // 0x1415a987a: imul r10, rax
    r10 = v13436;

    // 0x1415a988b: add rcx, r10
    rcx = t480;

    // 0x1415a988e: mov r8, qword ptr [r9 + 0x1a0]
    r8 = v10466;

    // 0x1415a98b1: mov rax, qword ptr [rsp + 0x80]
    rax = v11371;

    // 0x1415a98c1: add rdx, rdi
    rdx = v13456;

    // 0x1415a98c4: mov r8, qword ptr [r9 + 0xa8]
    r8 = v8555;

    // 0x1415a98cb: imul r14, r8
    r14 = v13513;

    // 0x1415a98cf: mov rsi, qword ptr [rsp + 8]
    rsi = v10644;

    // 0x1415a98d4: add rsi, r15
    rsi = v13492;

    // 0x1415a98e6: mov rax, qword ptr [rsp + 0x68]
    rax = v11704;

    // 0x1415a98f8: mov rax, r9
    rax = v13145;

    // 0x1415a9907: mov r10, qword ptr [rax + 0x120]
    r10 = v8871;

    // 0x1415a990e: mov r9, qword ptr [rsp]
    r9 = v13190;

    // 0x1415a9937: imul r13, rsi
    r13 = v13521;

    // 0x1415a993b: add r15, rdi
    r15 = v13492;

    // 0x1415a9941: mov rbx, qword ptr [rsp + 0x28]
    rbx = v12680;

    // 0x1415a994a: add r15, r13
    r15 = v13658;

    // 0x1415a9953: mov rcx, qword ptr [rsp + 0x50]
    rcx = v13028;

    // 0x1415a995c: add r15, r11
    r15 = v13692;

    // 0x1415a9966: mov rsi, rax
    rsi = v13568;

    // 0x1415a9977: imul r11, r10
    r11 = t481;

    // 0x1415a997b: mov rdx, rbp
    rdx = v13367;

    // 0x1415a997e: mov r15, qword ptr [rsp + 0x48]
    r15 = v11340;

    // 0x1415a9983: or rdx, r15
    rdx = v13745;

    // 0x1415a9986: mov r13, qword ptr [rsp + 0x40]
    r13 = v11791;

    // 0x1415a998b: or rdx, r13
    rdx = v13747;

    // 0x1415a998e: imul rdx, r10
    rdx = v13583;

    // 0x1415a999c: mov rax, rdx
    rax = v13763;

    // 0x1415a999f: imul rax, r14
    rax = t482;

    // 0x1415a99a3: add rax, r11
    rax = t483;

    // 0x1415a99a6: imul rdx, r9
    rdx = t484;

    // 0x1415a99ae: imul r9, r10
    r9 = t485;

    // 0x1415a99b2: imul r10, r14
    r10 = t486;

    // 0x1415a99b6: add r9, rdi
    r9 = v13789;

    // 0x1415a99b9: add r9, rdx
    r9 = t487;

    // 0x1415a99bc: add r10, rdx
    r10 = t488;

    // 0x1415a99bf: imul r9, qword ptr [rsp + 0x10]
    r9 = v13805;

    // 0x1415a99c5: add rax, r9
    rax = t489;

    // 0x1415a99c8: sub r10, r9
    r10 = t490;

    // 0x1415a99cb: mov rdx, rcx
    rdx = v13708;

    // 0x1415a99ce: mov r12, rcx
    r12 = v13708;

    // 0x1415a99d1: or rdx, rbx
    rdx = v13678;

    // 0x1415a99d8: add r10, rax
    r10 = v13825;

    // 0x1415a99db: mov rcx, rsi
    rcx = v13733;

    // 0x1415a99ef: add r9, r8
    r9 = t491;

    // 0x1415a99fc: mov r14, qword ptr [rsp + 0x20]
    r14 = v10568;

    // 0x1415a9a04: add r9, rax
    r9 = t492;

    // 0x1415a9a11: mov rdx, rdi
    rdx = v13446;

    // 0x1415a9a21: imul r9, r15
    r9 = v13898;

    // 0x1415a9a2f: sub rax, r9
    rax = t493;

    // 0x1415a9a32: mov r10, r13
    r10 = v13754;

    // 0x1415a9a51: add rdx, rdi
    rdx = v13976;

    // 0x1415a9a54: add r9, r10
    r9 = v13926;

    // 0x1415a9a57: sub r8, r9
    r8 = t494;

    // 0x1415a9a5a: add rdx, r8
    rdx = t495;

    // 0x1415a9a61: sub rax, rdx
    rax = v13932;

    // 0x1415a9a64: sub rax, r10
    rax = v14014;

    // 0x1415a9a67: add rdx, r9
    rdx = v13986;

    // 0x1415a9a74: add rsi, rdx
    rsi = t496;

    // 0x1415a9a7b: mov rdi, r12
    rdi = v13843;

    // 0x1415a9a7e: add rsi, rax
    rsi = v14040;

    // 0x1415a9a9f: mov rcx, qword ptr [rsp + 8]
    rcx = v13570;

    // 0x1415a9aaa: mov rdx, qword ptr [rsp + 0x58]
    rdx = v13147;

    // 0x1415a9ac0: imul r9, r15
    r9 = v14108;

    // 0x1415a9ae9: imul rsi, r15
    rsi = v14094;

    // 0x1415a9af7: mov rbx, rbp
    rbx = v13367;

    // 0x1415a9b08: add r10, rcx
    r10 = v14168;

    // 0x1415a9b0b: imul r10, r15
    r10 = v14170;

    // 0x1415a9b39: add rsi, r13
    rsi = v14156;

    // 0x1415a9b4c: mov r8, qword ptr [rsp + 0x28]
    r8 = v12680;

    // 0x1415a9b55: sub r12, rbp
    r12 = v14184;

    // 0x1415a9b58: sub r12, r13
    r12 = v14248;

    // 0x1415a9b5b: add rbp, rsi
    rbp = v14216;

    // 0x1415a9b6f: add rsi, r12
    rsi = v14274;

    // 0x1415a9b72: mov r12, qword ptr [rsp + 0x30]
    r12 = v10424;

    // 0x1415a9b84: sub rdx, rax
    rdx = v14307;

    // 0x1415a9b94: add rax, r9
    rax = v14116;

    // 0x1415a9ba8: add rdx, rsi
    rdx = v14343;

    // 0x1415a9bc9: sub rcx, r11
    rcx = v14196;

    // 0x1415a9bd9: imul rdx, qword ptr [rsp + 0x10]
    rdx = v14401;

    // 0x1415a9bf3: sub rcx, rsi
    rcx = v14413;

    // 0x1415a9bfd: add rax, qword ptr [rsp + 8]
    rax = v13570;

    // 0x1415a9c05: add rax, r11
    rax = v14463;

    // 0x1415a9c0b: add rax, rsi
    rax = v14479;

    // 0x1415a9c0e: add rax, rcx
    rax = v14487;

    // 0x1415a9c29: pop rbp
    rbp = v9603;

    // 0x14047fc5b: mov rsp, r12
    rsp = v14294;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13505;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13352;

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
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13474;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13714;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13856;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v8952;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047fc6b: ret
    rsp = 0x7fff001ff0b0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t497;
    *(uint8_t*)0x7fff001fee4e = t498;
    *(uint8_t*)0x7fff001fee4d = t499;
    *(uint8_t*)0x7fff001fee4c = t500;
    *(uint8_t*)0x7fff001fee4b = t501;
    *(uint8_t*)0x7fff001fee4a = t502;
    *(uint8_t*)0x7fff001fee49 = t503;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t504;
    *(uint8_t*)0x7fff001fee76 = t505;
    *(uint8_t*)0x7fff001fee75 = t506;
    *(uint8_t*)0x7fff001fee74 = t507;
    *(uint8_t*)0x7fff001fee73 = t508;
    *(uint8_t*)0x7fff001fee72 = t509;
    *(uint8_t*)0x7fff001fee71 = t510;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t511;
    *(uint8_t*)0x7fff001fee96 = t512;
    *(uint8_t*)0x7fff001fee95 = t513;
    *(uint8_t*)0x7fff001fee94 = t514;
    *(uint8_t*)0x7fff001fee93 = t515;
    *(uint8_t*)0x7fff001fee92 = t516;
    *(uint8_t*)0x7fff001fee91 = t517;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t518;
    *(uint8_t*)0x7fff001feece = t519;
    *(uint8_t*)0x7fff001feecd = t520;
    *(uint8_t*)0x7fff001feecc = t521;
    *(uint8_t*)0x7fff001feecb = t522;
    *(uint8_t*)0x7fff001feeca = t523;
    *(uint8_t*)0x7fff001feec9 = t524;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t532;
    *(uint8_t*)0x7fff001fef2e = t533;
    *(uint8_t*)0x7fff001fef2d = t534;
    *(uint8_t*)0x7fff001fef2c = t535;
    *(uint8_t*)0x7fff001fef2b = t536;
    *(uint8_t*)0x7fff001fef2a = t537;
    *(uint8_t*)0x7fff001fef29 = t538;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t539;
    *(uint8_t*)0x7fff001fef3e = t540;
    *(uint8_t*)0x7fff001fef3d = t541;
    *(uint8_t*)0x7fff001fef3c = t542;
    *(uint8_t*)0x7fff001fef3b = t543;
    *(uint8_t*)0x7fff001fef3a = t544;
    *(uint8_t*)0x7fff001fef39 = t545;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t546;
    *(uint8_t*)0x7fff001fef46 = t547;
    *(uint8_t*)0x7fff001fef45 = t548;
    *(uint8_t*)0x7fff001fef44 = t549;
    *(uint8_t*)0x7fff001fef43 = t550;
    *(uint8_t*)0x7fff001fef42 = t551;
    *(uint8_t*)0x7fff001fef41 = t552;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t553;
    *(uint8_t*)0x7fff001fef66 = t554;
    *(uint8_t*)0x7fff001fef65 = t555;
    *(uint8_t*)0x7fff001fef64 = t556;
    *(uint8_t*)0x7fff001fef63 = t557;
    *(uint8_t*)0x7fff001fef62 = t558;
    *(uint8_t*)0x7fff001fef61 = t559;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t560;
    *(uint8_t*)0x7fff001fef96 = t561;
    *(uint8_t*)0x7fff001fef95 = t562;
    *(uint8_t*)0x7fff001fef94 = t563;
    *(uint8_t*)0x7fff001fef93 = t564;
    *(uint8_t*)0x7fff001fef92 = t565;
    *(uint8_t*)0x7fff001fef91 = t566;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14039fff6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429de387: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429de398: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a984f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t553;
    *(uint8_t*)0x7fff001fee36 = t554;
    *(uint8_t*)0x7fff001fee35 = t555;
    *(uint8_t*)0x7fff001fee34 = t556;
    *(uint8_t*)0x7fff001fee33 = t557;
    *(uint8_t*)0x7fff001fee32 = t558;
    *(uint8_t*)0x7fff001fee31 = t559;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a98505: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t581;
    *(uint8_t*)0x7fff001fedee = t582;
    *(uint8_t*)0x7fff001feded = t583;
    *(uint8_t*)0x7fff001fedec = t584;
    *(uint8_t*)0x7fff001fedeb = t585;
    *(uint8_t*)0x7fff001fedea = t586;
    *(uint8_t*)0x7fff001fede9 = t587;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140a98511: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t588;
    *(uint8_t*)0x7fff001fed6e = t589;
    *(uint8_t*)0x7fff001fed6d = t590;
    *(uint8_t*)0x7fff001fed6c = t591;
    *(uint8_t*)0x7fff001fed6b = t592;
    *(uint8_t*)0x7fff001fed6a = t593;
    *(uint8_t*)0x7fff001fed69 = t594;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140a9852c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xae4ef5b1cd837e2b;

    // 0x140a98533: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2837;

    // 0x140a98546: cmp r10, rax
    *(bytes<0>*)<sym> = 0xae4ef5b1cd837e2c;

    // 0x140a9854d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2867;

    // 0x140a98561: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x3b;
    *(uint8_t*)0x7fff001fedd6 = 0xaf;
    *(uint8_t*)0x7fff001fedd5 = 0xe5;
    *(uint8_t*)0x7fff001fedd4 = 0xa6;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0x5c;
    *(uint8_t*)0x7fff001fedd1 = 0x60;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140a9856f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t595;
    *(uint8_t*)0x7fff001fedde = t596;
    *(uint8_t*)0x7fff001feddd = t597;
    *(uint8_t*)0x7fff001feddc = t598;
    *(uint8_t*)0x7fff001feddb = t599;
    *(uint8_t*)0x7fff001fedda = t600;
    *(uint8_t*)0x7fff001fedd9 = t601;
    *(uint64_t*)0x7fff001fedd8 = v2902;

    // 0x140a98583: mov eax, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x140a985b8: mov ecx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x140a985e4: mov ecx, edx
    *(bytes<0>*)<sym> = t604;

    // 0x140a9861e: mov ecx, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140a9863a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v3080;

    // 0x140a98665: mov ecx, edx
    *(bytes<0>*)<sym> = t613;

    // 0x140a9868d: cmp r11, rax
    *(bytes<0>*)<sym> = t614;

    // 0x140a98693: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3254;

    // 0x140a986a2: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = t615;

    // 0x140a986cd: mov ecx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x140a986d2: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140a98700: mov ecx, edx
    *(bytes<0>*)<sym> = t617;

    // 0x140a98720: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t618;
    *(uint8_t*)0x7fff001fee1e = t619;
    *(uint8_t*)0x7fff001fee1d = t620;
    *(uint8_t*)0x7fff001fee1c = t621;
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
    *(uint64_t*)0x7fff001fee18 = v3354;

    // 0x140a9873e: mov ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x140a9876d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t623;
    *(uint8_t*)0x7fff001fecb6 = t624;
    *(uint8_t*)0x7fff001fecb5 = t625;
    *(uint8_t*)0x7fff001fecb4 = t626;
    *(uint8_t*)0x7fff001fecb3 = t627;
    *(uint8_t*)0x7fff001fecb2 = t628;
    *(uint8_t*)0x7fff001fecb1 = t629;
    *(uint64_t*)0x7fff001fecb0 = v3518;

    // 0x140a98798: mov ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x140a987bc: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t631;
    *(uint32_t*)0x7fff001fed4c = t632;

    // 0x140a987ce: mov edx, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x140a987d0: shr edx, 0x1a
    *(bytes<0>*)<sym> = t634;

    // 0x140a987d3: mov r8d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x140a987d6: shr r8d, 0xd
    *(bytes<0>*)<sym> = t635;

    // 0x140a987e0: lea ebx, [rcx + r10]
    *(bytes<0>*)<sym> = t636;

    // 0x140a987ed: and ebx, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x140a987f2: cmp ebx, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x140a987f8: add r8d, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x140a98801: lea ebx, [r8 + r10]
    *(bytes<0>*)<sym> = t640;

    // 0x140a98805: and ebx, r14d
    *(bytes<0>*)<sym> = t641;

    // 0x140a98808: cmp ebx, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x140a9880e: test r8d, 0x1fff
    *(bytes<0>*)<sym> = t643;

    // 0x140a98828: mov edx, r12d
    *(bytes<0>*)<sym> = t644;

    // 0x140a9882b: shr edx, 0x1f
    *(bytes<0>*)<sym> = t645;

    // 0x140a98836: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t646;
    *(uint8_t*)0x7fff001fee2e = t646;

    // 0x140a98839: mov ecx, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x140a9883e: movzx ecx, cl
    *(bytes<0>*)<sym> = t648;
    *(bytes<0>*)<sym> = t649;

    // 0x140a98841: and ecx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x140a98843: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t651;
    *(uint8_t*)0x7fff001fedce = t652;
    *(uint8_t*)0x7fff001fedcd = t653;
    *(uint8_t*)0x7fff001fedcc = t654;
    *(uint8_t*)0x7fff001fedcb = t655;
    *(uint8_t*)0x7fff001fedca = t656;
    *(uint8_t*)0x7fff001fedc9 = t657;
    *(uint64_t*)0x7fff001fedc8 = v3844;

    // 0x140a9886b: movzx r12d, r9b
    *(bytes<0>*)<sym> = t658;
    *(bytes<0>*)<sym> = t659;

    // 0x140a9886f: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = t660;
    *(uint8_t*)0x7fff001fecbe = t661;
    *(uint8_t*)0x7fff001fecbd = t662;
    *(uint8_t*)0x7fff001fecbc = t663;
    *(uint8_t*)0x7fff001fecbb = t664;
    *(uint8_t*)0x7fff001fecba = t665;
    *(uint8_t*)0x7fff001fecb9 = t666;
    *(uint64_t*)0x7fff001fecb8 = v3896;

    // 0x140a98880: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t667;
    *(uint8_t*)0x7fff001fee0e = t668;
    *(uint8_t*)0x7fff001fee0d = t669;
    *(uint8_t*)0x7fff001fee0c = t670;
    *(uint8_t*)0x7fff001fee0b = t671;
    *(uint8_t*)0x7fff001fee0a = t672;
    *(uint8_t*)0x7fff001fee09 = t673;
    *(uint64_t*)0x7fff001fee08 = v3920;

    // 0x140a988bc: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t674;
    *(uint8_t*)0x7fff001feca6 = t675;
    *(uint8_t*)0x7fff001feca5 = t676;
    *(uint8_t*)0x7fff001feca4 = t677;
    *(uint8_t*)0x7fff001feca3 = t678;
    *(uint8_t*)0x7fff001feca2 = t679;
    *(uint8_t*)0x7fff001feca1 = t680;
    *(uint64_t*)0x7fff001feca0 = v3982;

    // 0x140a988cd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t681;
    *(uint8_t*)0x7fff001fee26 = t682;
    *(uint8_t*)0x7fff001fee25 = t683;
    *(uint8_t*)0x7fff001fee24 = t684;
    *(uint8_t*)0x7fff001fee23 = t685;
    *(uint8_t*)0x7fff001fee22 = t686;
    *(uint8_t*)0x7fff001fee21 = t687;
    *(uint64_t*)0x7fff001fee20 = v4013;

    // 0x140a98908: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t688;
    *(uint8_t*)0x7fff001fee06 = t689;
    *(uint8_t*)0x7fff001fee05 = t690;
    *(uint8_t*)0x7fff001fee04 = t691;
    *(uint8_t*)0x7fff001fee03 = t692;
    *(uint8_t*)0x7fff001fee02 = t693;
    *(uint8_t*)0x7fff001fee01 = t694;
    *(uint64_t*)0x7fff001fee00 = v4083;

    // 0x140a98943: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t695;
    *(uint8_t*)0x7fff001fedf6 = t696;
    *(uint8_t*)0x7fff001fedf5 = t697;
    *(uint8_t*)0x7fff001fedf4 = t698;
    *(uint8_t*)0x7fff001fedf3 = t699;
    *(uint8_t*)0x7fff001fedf2 = t700;
    *(uint8_t*)0x7fff001fedf1 = t701;
    *(uint64_t*)0x7fff001fedf0 = v4153;

    // 0x140a989d4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v4314;

    // 0x140a989e1: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4335;

    // 0x140a98a10: mov ecx, edx
    *(bytes<0>*)<sym> = t702;

    // 0x140a98a40: mov ecx, edx
    *(bytes<0>*)<sym> = t703;

    // 0x140a98a5b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4474;

    // 0x140a98a72: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t704;
    *(uint8_t*)0x7fff001fecd6 = t705;
    *(uint8_t*)0x7fff001fecd5 = t706;
    *(uint8_t*)0x7fff001fecd4 = t707;
    *(uint8_t*)0x7fff001fecd3 = t708;
    *(uint8_t*)0x7fff001fecd2 = t709;
    *(uint8_t*)0x7fff001fecd1 = t710;
    *(uint64_t*)0x7fff001fecd0 = v4500;

    // 0x140a98a89: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t711;
    *(uint8_t*)0x7fff001fed66 = t712;
    *(uint8_t*)0x7fff001fed65 = t713;
    *(uint8_t*)0x7fff001fed64 = t714;
    *(uint8_t*)0x7fff001fed63 = t715;
    *(uint8_t*)0x7fff001fed62 = t716;
    *(uint8_t*)0x7fff001fed61 = t717;
    *(uint64_t*)0x7fff001fed60 = v4523;

    // 0x140a98a9d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t718;
    *(uint8_t*)0x7fff001fecce = t719;
    *(uint8_t*)0x7fff001feccd = t720;
    *(uint8_t*)0x7fff001feccc = t721;
    *(uint8_t*)0x7fff001feccb = t722;
    *(uint8_t*)0x7fff001fecca = t723;
    *(uint8_t*)0x7fff001fecc9 = t724;
    *(uint64_t*)0x7fff001fecc8 = v4544;

    // 0x140a98aab: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t725;
    *(uint8_t*)0x7fff001fecde = t726;
    *(uint8_t*)0x7fff001fecdd = t727;
    *(uint8_t*)0x7fff001fecdc = t728;
    *(uint8_t*)0x7fff001fecdb = t729;
    *(uint8_t*)0x7fff001fecda = t730;
    *(uint8_t*)0x7fff001fecd9 = t731;
    *(uint64_t*)0x7fff001fecd8 = v4565;

    // 0x140a98abd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4588;

    // 0x140a98ac9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4605;

    // 0x140a98ad1: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4620;

    // 0x140a98ae2: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4637;

    // 0x140a98af6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4657;

    // 0x140a98b02: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4678;

    // 0x140a98b15: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0xa1;
    *(uint8_t*)0x7fff001fed5e = 0x9d;
    *(uint8_t*)0x7fff001fed5d = 0x61;
    *(uint8_t*)0x7fff001fed5c = 0xae;
    *(uint32_t*)0x7fff001fed5c = 0xa19d61ae;

    // 0x140a98b1f: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4717;

    // 0x140a98b27: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4732;

    // 0x140a98b3b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4749;

    // 0x140a98b5d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4794;

    // 0x140a98b8c: mov ecx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x140a98b9b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t733;
    *(uint8_t*)0x7fff001fed9e = t734;
    *(uint8_t*)0x7fff001fed9d = t735;
    *(uint8_t*)0x7fff001fed9c = t736;
    *(uint8_t*)0x7fff001fed9b = t737;
    *(uint8_t*)0x7fff001fed9a = t738;
    *(uint8_t*)0x7fff001fed99 = t739;
    *(uint64_t*)0x7fff001fed98 = v4769;

    // 0x140a98bb4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4899;

    // 0x140a98beb: mov ecx, edx
    *(bytes<0>*)<sym> = t740;

    // 0x140a98c06: cmp r14, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x140a98c0c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5010;

    // 0x140a98c1b: and eax, esi
    *(bytes<0>*)<sym> = t742;

    // 0x140a98c1d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t743;
    *(uint8_t*)0x7fff001fed86 = t744;
    *(uint8_t*)0x7fff001fed85 = t745;
    *(uint8_t*)0x7fff001fed84 = t746;
    *(uint8_t*)0x7fff001fed83 = t747;
    *(uint8_t*)0x7fff001fed82 = t748;
    *(uint8_t*)0x7fff001fed81 = t749;
    *(uint64_t*)0x7fff001fed80 = v5028;

    // 0x140a98c28: and esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t750;

    // 0x140a98c2b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t751;
    *(uint8_t*)0x7fff001fee16 = t752;
    *(uint8_t*)0x7fff001fee15 = t753;
    *(uint8_t*)0x7fff001fee14 = t754;
    *(uint8_t*)0x7fff001fee13 = t755;
    *(uint8_t*)0x7fff001fee12 = t756;
    *(uint8_t*)0x7fff001fee11 = t757;
    *(uint64_t*)0x7fff001fee10 = v5049;

    // 0x140a98c4e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t758;
    *(uint8_t*)0x7fff001fed0e = t759;
    *(uint8_t*)0x7fff001fed0d = t760;
    *(uint8_t*)0x7fff001fed0c = t761;
    *(uint8_t*)0x7fff001fed0b = t762;
    *(uint8_t*)0x7fff001fed0a = t763;
    *(uint8_t*)0x7fff001fed09 = t764;
    *(uint64_t*)0x7fff001fed08 = v5094;

    // 0x140a98c89: mov ecx, edx
    *(bytes<0>*)<sym> = t765;

    // 0x140a98cb5: mov ecx, eax
    *(bytes<0>*)<sym> = t766;

    // 0x140a98cd8: cmp r14, rax
    *(bytes<0>*)<sym> = t767;

    // 0x140a98cde: mov r9d, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x140a98ce1: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t769;
    *(uint32_t*)0x7fff001fed50 = t768;

    // 0x140a98d0b: mov ecx, edx
    *(bytes<0>*)<sym> = t770;

    // 0x140a98d17: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t771;
    *(uint8_t*)0x7fff001fecfe = t772;
    *(uint8_t*)0x7fff001fecfd = t773;
    *(uint8_t*)0x7fff001fecfc = t774;
    *(uint8_t*)0x7fff001fecfb = t775;
    *(uint8_t*)0x7fff001fecfa = t776;
    *(uint8_t*)0x7fff001fecf9 = t777;
    *(uint64_t*)0x7fff001fecf8 = v5224;

    // 0x140a98d2d: cmp r11, rax
    *(bytes<0>*)<sym> = t778;

    // 0x140a98d36: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5370;

    // 0x140a98d5e: mov ecx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x140a98d6a: mov esi, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x140a98d7f: cmp r11, rax
    *(bytes<0>*)<sym> = t781;

    // 0x140a98d85: mov edi, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x140a98d87: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t783;
    *(uint32_t*)0x7fff001fed54 = t782;

    // 0x140a98db0: mov ecx, edx
    *(bytes<0>*)<sym> = t784;

    // 0x140a98de2: mov ecx, edx
    *(bytes<0>*)<sym> = t785;

    // 0x140a98dee: movzx r12d, sil
    *(bytes<0>*)<sym> = t786;
    *(bytes<0>*)<sym> = t787;

    // 0x140a98df2: and r12d, edi
    *(bytes<0>*)<sym> = t788;

    // 0x140a98e05: cmp r14, rax
    *(bytes<0>*)<sym> = t789;

    // 0x140a98e0c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x4;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0x18;
    *(uint8_t*)0x7fff001fed1c = 0xf6;
    *(uint8_t*)0x7fff001fed1b = 0xfc;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0x19;
    *(uint64_t*)0x7fff001fed18 = v5637;

    // 0x140a98e1a: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t790;
    *(uint8_t*)0x7fff001fecf6 = t791;
    *(uint8_t*)0x7fff001fecf5 = t792;
    *(uint8_t*)0x7fff001fecf4 = t793;
    *(uint8_t*)0x7fff001fecf3 = t794;
    *(uint8_t*)0x7fff001fecf2 = t795;
    *(uint8_t*)0x7fff001fecf1 = t796;
    *(uint64_t*)0x7fff001fecf0 = v5650;

    // 0x140a98e28: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v5663;

    // 0x140a98e36: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t797;
    *(uint8_t*)0x7fff001fed2e = t798;
    *(uint8_t*)0x7fff001fed2d = t799;
    *(uint8_t*)0x7fff001fed2c = t800;
    *(uint8_t*)0x7fff001fed2b = t801;
    *(uint8_t*)0x7fff001fed2a = t802;
    *(uint8_t*)0x7fff001fed29 = t803;
    *(uint64_t*)0x7fff001fed28 = v5676;

    // 0x140a98e44: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5689;

    // 0x140a98e52: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t804;
    *(uint8_t*)0x7fff001fecc6 = t805;
    *(uint8_t*)0x7fff001fecc5 = t806;
    *(uint8_t*)0x7fff001fecc4 = t807;
    *(uint8_t*)0x7fff001fecc3 = t808;
    *(uint8_t*)0x7fff001fecc2 = t809;
    *(uint8_t*)0x7fff001fecc1 = t810;
    *(uint64_t*)0x7fff001fecc0 = v5702;

    // 0x140a98e6b: mov qword ptr [rdx + r13], rax
    *(uint8_t*)0x7fff001fec9f = t811;
    *(uint8_t*)0x7fff001fec9e = t812;
    *(uint8_t*)0x7fff001fec9d = t813;
    *(uint8_t*)0x7fff001fec9c = t814;
    *(uint8_t*)0x7fff001fec9b = t815;
    *(uint8_t*)0x7fff001fec9a = t816;
    *(uint8_t*)0x7fff001fec99 = t817;
    *(uint64_t*)0x7fff001fec98 = v5715;

    // 0x140a98e73: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fec98 = v5689;

    // 0x140a98e7b: mov qword ptr [rax + r13], r8
    *(uint8_t*)0x7fff001fec9f = t790;
    *(uint8_t*)0x7fff001fec9e = t791;
    *(uint8_t*)0x7fff001fec9d = t792;
    *(uint8_t*)0x7fff001fec9c = t793;
    *(uint8_t*)0x7fff001fec9b = t794;
    *(uint8_t*)0x7fff001fec9a = t795;
    *(uint8_t*)0x7fff001fec99 = t796;
    *(uint64_t*)0x7fff001fec98 = v5650;

    // 0x140a98e83: mov r8d, r11d
    *(bytes<0>*)<sym> = t818;

    // 0x140a98e86: mov dword ptr [rbp - 0xd8], r11d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t819;
    *(uint32_t*)0x7fff001fed58 = t818;

    // 0x140a98eb3: mov ecx, edx
    *(bytes<0>*)<sym> = t820;

    // 0x140a98ec0: mov qword ptr [rcx + r13], rax
    *(uint64_t*)0x7fff001fec98 = v5819;

    // 0x140a98ece: mov dword ptr [rcx + r13], edx
    *(uint32_t*)0x7fff001fec98 = 0xa19d61ae;

    // 0x140a98ed9: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t821;
    *(uint8_t*)0x7fff001fed06 = t822;
    *(uint8_t*)0x7fff001fed05 = t823;
    *(uint8_t*)0x7fff001fed04 = t824;
    *(uint8_t*)0x7fff001fed03 = t825;
    *(uint8_t*)0x7fff001fed02 = t826;
    *(uint8_t*)0x7fff001fed01 = t827;
    *(uint64_t*)0x7fff001fed00 = v5539;

    // 0x140a98eef: cmp r14, rdx
    *(bytes<0>*)<sym> = t828;

    // 0x140a98ef6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5891;

    // 0x140a98f1d: mov ecx, edx
    *(bytes<0>*)<sym> = t829;

    // 0x140a98f29: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fec98 = v5949;

    // 0x140a98f34: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001fec9f = 0xd4;
    *(uint8_t*)0x7fff001fec9e = 0xe6;
    *(uint8_t*)0x7fff001fec9d = 0x47;
    *(uint8_t*)0x7fff001fec9c = 0x91;
    *(uint8_t*)0x7fff001fec9b = 0x5d;
    *(uint8_t*)0x7fff001fec9a = 0xe2;
    *(uint8_t*)0x7fff001fec99 = 0x61;
    *(uint64_t*)0x7fff001fec98 = v5949;

    // 0x140a98f3f: mov eax, esi
    *(bytes<0>*)<sym> = t830;

    // 0x140a98f51: cmp r14, rcx
    *(bytes<0>*)<sym> = t831;

    // 0x140a98f5c: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t832;

    // 0x140a98f62: movzx eax, al
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x140a98f65: and eax, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x140a98f67: or eax, r12d
    *(bytes<0>*)<sym> = t836;

    // 0x140a99051: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x44;
    *(uint8_t*)0x7fff001fedde = 0xf;
    *(uint8_t*)0x7fff001feddd = 0x8d;
    *(uint8_t*)0x7fff001feddc = 0xe9;
    *(uint8_t*)0x7fff001feddb = 0x5f;
    *(uint8_t*)0x7fff001fedda = 0x27;
    *(uint8_t*)0x7fff001fedd9 = 0x6c;
    *(uint64_t*)0x7fff001fedd8 = v6265;

    // 0x140a9907d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6337;

    // 0x140a9908e: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0xffffffffffffffd7 = 0x0;
    *(uint8_t*)0xffffffffffffffd6 = 0x0;
    *(uint8_t*)0xffffffffffffffd5 = 0x0;
    *(uint8_t*)0xffffffffffffffd4 = 0x0;
    *(uint8_t*)0xffffffffffffffd3 = 0x0;
    *(uint8_t*)0xffffffffffffffd2 = 0x0;
    *(uint8_t*)0xffffffffffffffd1 = 0x0;
    *(uint64_t*)0xffffffffffffffd0 = v6356;

    // 0x140a990fe: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xf4;
    *(uint8_t*)0x7fff001fed96 = 0x3e;
    *(uint8_t*)0x7fff001fed95 = 0xfc;
    *(uint8_t*)0x7fff001fed94 = 0xfd;
    *(uint8_t*)0x7fff001fed93 = 0x9f;
    *(uint8_t*)0x7fff001fed92 = 0x94;
    *(uint8_t*)0x7fff001fed91 = 0xf6;
    *(uint64_t*)0x7fff001fed90 = v6481;

    // 0x140a991bb: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6572;

    // 0x140a99248: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x60576b42e53e6b39;

    // 0x140a9927b: mov ecx, edx
    *(bytes<0>*)<sym> = t837;

    // 0x140a992a5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6950;

    // 0x140a992af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7002;

    // 0x140a992f5: mov ecx, edx
    *(bytes<0>*)<sym> = t838;

    // 0x140a99328: mov ecx, edx
    *(bytes<0>*)<sym> = t839;

    // 0x140a9933e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7165;

    // 0x140a9935c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t840;
    *(uint8_t*)0x7fff001fedb6 = t841;
    *(uint8_t*)0x7fff001fedb5 = t842;
    *(uint8_t*)0x7fff001fedb4 = t843;
    *(uint8_t*)0x7fff001fedb3 = t844;
    *(uint8_t*)0x7fff001fedb2 = t845;
    *(uint8_t*)0x7fff001fedb1 = t846;
    *(uint64_t*)0x7fff001fedb0 = v7203;

    // 0x140a99388: mov ecx, edx
    *(bytes<0>*)<sym> = t847;

    // 0x140a993a9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t848;
    *(uint8_t*)0x7fff001fedbe = t849;
    *(uint8_t*)0x7fff001fedbd = t850;
    *(uint8_t*)0x7fff001fedbc = t851;
    *(uint8_t*)0x7fff001fedbb = t852;
    *(uint8_t*)0x7fff001fedba = t853;
    *(uint8_t*)0x7fff001fedb9 = t854;
    *(uint64_t*)0x7fff001fedb8 = v7302;

    // 0x140a993d5: mov ecx, edx
    *(bytes<0>*)<sym> = t855;

    // 0x140a993f3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t856;
    *(uint8_t*)0x7fff001fedc6 = t857;
    *(uint8_t*)0x7fff001fedc5 = t858;
    *(uint8_t*)0x7fff001fedc4 = t859;
    *(uint8_t*)0x7fff001fedc3 = t860;
    *(uint8_t*)0x7fff001fedc2 = t861;
    *(uint8_t*)0x7fff001fedc1 = t862;
    *(uint64_t*)0x7fff001fedc0 = v7394;

    // 0x140a9941f: mov ecx, edx
    *(bytes<0>*)<sym> = t863;

    // 0x140a99424: and edi, esi
    *(bytes<0>*)<sym> = t864;

    // 0x140a99429: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7467;

    // 0x140a99437: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t865;
    *(uint8_t*)0x7fff001fed9e = t866;
    *(uint8_t*)0x7fff001fed9d = t867;
    *(uint8_t*)0x7fff001fed9c = t868;
    *(uint8_t*)0x7fff001fed9b = t869;
    *(uint8_t*)0x7fff001fed9a = t870;
    *(uint8_t*)0x7fff001fed99 = t871;
    *(uint64_t*)0x7fff001fed98 = v7496;

    // 0x140a9946e: mov ecx, edx
    *(bytes<0>*)<sym> = t872;

    // 0x140a9948e: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t873;
    *(uint8_t*)0x7fff001fed8e = t874;
    *(uint8_t*)0x7fff001fed8d = t875;
    *(uint8_t*)0x7fff001fed8c = t876;
    *(uint8_t*)0x7fff001fed8b = t877;
    *(uint8_t*)0x7fff001fed8a = t878;
    *(uint8_t*)0x7fff001fed89 = t879;
    *(uint64_t*)0x7fff001fed88 = v7600;

    // 0x140a994b7: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7646;

    // 0x140a994c6: and edi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t880;

    // 0x140a994ed: mov ecx, edx
    *(bytes<0>*)<sym> = t881;

    // 0x140a994f2: and edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t882;

    // 0x140a994f8: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t883;
    *(uint8_t*)0x7fff001fee26 = t884;
    *(uint8_t*)0x7fff001fee25 = t885;
    *(uint8_t*)0x7fff001fee24 = t886;
    *(uint8_t*)0x7fff001fee23 = t887;
    *(uint8_t*)0x7fff001fee22 = t888;
    *(uint8_t*)0x7fff001fee21 = t889;
    *(uint64_t*)0x7fff001fee20 = v7727;

    // 0x140a9953f: and r12d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t890;

    // 0x140a99546: and r12d, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t891;

    // 0x140a99572: mov ecx, edx
    *(bytes<0>*)<sym> = t892;

    // 0x140a995d7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x35;
    *(uint8_t*)0x7fff001fee1e = 0x23;
    *(uint8_t*)0x7fff001fee1d = 0x4d;
    *(uint8_t*)0x7fff001fee1c = 0xed;
    *(uint8_t*)0x7fff001fee1b = 0xda;
    *(uint8_t*)0x7fff001fee1a = 0x15;
    *(uint8_t*)0x7fff001fee19 = 0xa2;
    *(uint64_t*)0x7fff001fee18 = v8026;

    // 0x140a99636: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7666;

    // 0x140a99641: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t893;
    *(uint8_t*)0x7fff001fed7e = t894;
    *(uint8_t*)0x7fff001fed7d = t895;
    *(uint8_t*)0x7fff001fed7c = t896;
    *(uint8_t*)0x7fff001fed7b = t897;
    *(uint8_t*)0x7fff001fed7a = t898;
    *(uint8_t*)0x7fff001fed79 = t899;
    *(uint64_t*)0x7fff001fed78 = v8121;

    // 0x140a996c2: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7949;

    // 0x140a996f2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8024;

    // 0x140a9973b: cmp qword ptr [rbp - 0x180], 0
    *(bytes<0>*)<sym> = v3518;

    // 0x140a99746: mov edi, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t632;

    // 0x140a9974c: and edi, eax
    *(bytes<0>*)<sym> = t900;

    // 0x140a99754: movzx r10d, al
    *(bytes<0>*)<sym> = t901;
    *(bytes<0>*)<sym> = t902;

    // 0x140a99758: or r10d, edi
    *(bytes<0>*)<sym> = t903;

    // 0x140a9975b: and edx, r10d
    *(bytes<0>*)<sym> = t904;

    // 0x140a997b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8591;

    // 0x140a997bb: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t905;
    *(uint8_t*)0x7fff001fee4e = t906;
    *(uint8_t*)0x7fff001fee4d = t907;
    *(uint8_t*)0x7fff001fee4c = t908;
    *(uint8_t*)0x7fff001fee4b = t909;
    *(uint8_t*)0x7fff001fee4a = t910;
    *(uint8_t*)0x7fff001fee49 = t911;
    *(uint64_t*)0x7fff001fee48 = v8243;

    // 0x140a997c0: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t912;
    *(uint8_t*)0x7fff001fee76 = t913;
    *(uint8_t*)0x7fff001fee75 = t914;
    *(uint8_t*)0x7fff001fee74 = t915;
    *(uint8_t*)0x7fff001fee73 = t916;
    *(uint8_t*)0x7fff001fee72 = t917;
    *(uint8_t*)0x7fff001fee71 = t918;
    *(uint64_t*)0x7fff001fee70 = v8370;

    // 0x140a997c5: mov qword ptr [r12 + 0x88], r11
    *(uint64_t*)0x7fff001feec8 = v8433;

    // 0x140a997cd: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t919;
    *(uint8_t*)0x7fff001feeee = t920;
    *(uint8_t*)0x7fff001feeed = t921;
    *(uint8_t*)0x7fff001feeec = t922;
    *(uint8_t*)0x7fff001feeeb = t923;
    *(uint8_t*)0x7fff001feeea = t924;
    *(uint8_t*)0x7fff001feee9 = t925;
    *(uint64_t*)0x7fff001feee8 = v8555;

    // 0x140a99801: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8680;

    // 0x140a9981c: movzx r8d, al
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t927;

    // 0x140a99823: movzx eax, r13b
    *(bytes<0>*)<sym> = t928;
    *(bytes<0>*)<sym> = t929;

    // 0x140a9985c: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t930;
    *(uint8_t*)0x7fff001fef2e = t931;
    *(uint8_t*)0x7fff001fef2d = t932;
    *(uint8_t*)0x7fff001fef2c = t933;
    *(uint8_t*)0x7fff001fef2b = t934;
    *(uint8_t*)0x7fff001fef2a = t935;
    *(uint8_t*)0x7fff001fef29 = t936;
    *(uint64_t*)0x7fff001fef28 = v8791;

    // 0x140a99887: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v8836;

    // 0x140a998b2: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t937;
    *(uint8_t*)0x7fff001fef66 = t938;
    *(uint8_t*)0x7fff001fef65 = t939;
    *(uint8_t*)0x7fff001fef64 = t940;
    *(uint8_t*)0x7fff001fef63 = t941;
    *(uint8_t*)0x7fff001fef62 = t942;
    *(uint8_t*)0x7fff001fef61 = t943;
    *(uint64_t*)0x7fff001fef60 = v8871;

    // 0x140a998ec: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t944;
    *(uint8_t*)0x7fff001fefb6 = t945;
    *(uint8_t*)0x7fff001fefb5 = t946;
    *(uint8_t*)0x7fff001fefb4 = t947;
    *(uint8_t*)0x7fff001fefb3 = t948;
    *(uint8_t*)0x7fff001fefb2 = t949;
    *(uint8_t*)0x7fff001fefb1 = t950;
    *(uint64_t*)0x7fff001fefb0 = v8952;

    // 0x140a99950: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9069;

    // 0x140a999e7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9237;

    // 0x140a99a31: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9324;

    // 0x140a99a67: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t951;
    *(uint8_t*)0x7fff001feff6 = t952;
    *(uint8_t*)0x7fff001feff5 = t953;
    *(uint8_t*)0x7fff001feff4 = t954;
    *(uint8_t*)0x7fff001feff3 = t955;
    *(uint8_t*)0x7fff001feff2 = t956;
    *(uint8_t*)0x7fff001feff1 = t957;
    *(uint64_t*)0x7fff001feff0 = v9384;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v9607;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t958;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2644;
    *(uint8_t*)0x7fff001ff066 = v2645;
    *(uint8_t*)0x7fff001ff065 = v2646;
    *(uint8_t*)0x7fff001ff064 = v2647;
    *(uint8_t*)0x7fff001ff063 = v2648;
    *(uint8_t*)0x7fff001ff062 = v2649;
    *(uint8_t*)0x7fff001ff061 = v2650;
    *(uint8_t*)0x7fff001ff060 = v2651;
    *(uint8_t*)0x7fff001ff05f = v8961;
    *(uint8_t*)0x7fff001ff05e = v8962;
    *(uint8_t*)0x7fff001ff05d = v8963;
    *(uint8_t*)0x7fff001ff05c = v8964;
    *(uint8_t*)0x7fff001ff05b = v8965;
    *(uint8_t*)0x7fff001ff05a = v8966;
    *(uint8_t*)0x7fff001ff059 = v8967;
    *(uint128_t*)0x7fff001ff058 = v9693;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t959;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2595;
    *(uint8_t*)0x7fff001ff046 = v2596;
    *(uint8_t*)0x7fff001ff045 = v2597;
    *(uint8_t*)0x7fff001ff044 = v2598;
    *(uint8_t*)0x7fff001ff043 = v2599;
    *(uint8_t*)0x7fff001ff042 = v2600;
    *(uint8_t*)0x7fff001ff041 = v2601;
    *(uint8_t*)0x7fff001ff040 = v2602;
    *(uint8_t*)0x7fff001ff03f = v2584;
    *(uint8_t*)0x7fff001ff03e = v2585;
    *(uint8_t*)0x7fff001ff03d = v2586;
    *(uint8_t*)0x7fff001ff03c = v2587;
    *(uint8_t*)0x7fff001ff03b = v2588;
    *(uint8_t*)0x7fff001ff03a = v2589;
    *(uint8_t*)0x7fff001ff039 = v2590;
    *(uint128_t*)0x7fff001ff038 = v9754;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t960;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2535;
    *(uint8_t*)0x7fff001ff016 = v2536;
    *(uint8_t*)0x7fff001ff015 = v2537;
    *(uint8_t*)0x7fff001ff014 = v2538;
    *(uint8_t*)0x7fff001ff013 = v2539;
    *(uint8_t*)0x7fff001ff012 = v2540;
    *(uint8_t*)0x7fff001ff011 = v2541;
    *(uint8_t*)0x7fff001ff010 = v2542;
    *(uint8_t*)0x7fff001ff00f = v8876;
    *(uint8_t*)0x7fff001ff00e = v8877;
    *(uint8_t*)0x7fff001ff00d = v8878;
    *(uint8_t*)0x7fff001ff00c = v8879;
    *(uint8_t*)0x7fff001ff00b = v8880;
    *(uint8_t*)0x7fff001ff00a = v8881;
    *(uint8_t*)0x7fff001ff009 = v8882;
    *(uint128_t*)0x7fff001ff008 = v9845;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t961;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2494;
    *(uint8_t*)0x7fff001feff6 = v2495;
    *(uint8_t*)0x7fff001feff5 = v2496;
    *(uint8_t*)0x7fff001feff4 = v2497;
    *(uint8_t*)0x7fff001feff3 = v2498;
    *(uint8_t*)0x7fff001feff2 = v2499;
    *(uint8_t*)0x7fff001feff1 = v2500;
    *(uint8_t*)0x7fff001fefef = v2483;
    *(uint8_t*)0x7fff001fefee = v2484;
    *(uint8_t*)0x7fff001fefed = v2485;
    *(uint8_t*)0x7fff001fefec = v2486;
    *(uint8_t*)0x7fff001fefeb = v2487;
    *(uint8_t*)0x7fff001fefea = v2488;
    *(uint8_t*)0x7fff001fefe9 = v2489;
    *(uint128_t*)0x7fff001fefe8 = v9906;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t962;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2472;
    *(uint8_t*)0x7fff001fefe6 = v2473;
    *(uint8_t*)0x7fff001fefe5 = v2474;
    *(uint8_t*)0x7fff001fefe4 = v2475;
    *(uint8_t*)0x7fff001fefe3 = v2476;
    *(uint8_t*)0x7fff001fefe2 = v2477;
    *(uint8_t*)0x7fff001fefe1 = v2478;
    *(uint8_t*)0x7fff001fefdf = v8845;
    *(uint8_t*)0x7fff001fefde = v8846;
    *(uint8_t*)0x7fff001fefdd = v8847;
    *(uint8_t*)0x7fff001fefdc = v8848;
    *(uint8_t*)0x7fff001fefdb = v8849;
    *(uint8_t*)0x7fff001fefda = v8850;
    *(uint8_t*)0x7fff001fefd9 = v8851;
    *(uint128_t*)0x7fff001fefd8 = v9937;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t963;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v8800;
    *(uint8_t*)0x7fff001fefd6 = v8801;
    *(uint8_t*)0x7fff001fefd5 = v8802;
    *(uint8_t*)0x7fff001fefd4 = v8803;
    *(uint8_t*)0x7fff001fefd3 = v8804;
    *(uint8_t*)0x7fff001fefd2 = v8805;
    *(uint8_t*)0x7fff001fefd1 = v8806;
    *(uint8_t*)0x7fff001fefcf = v2431;
    *(uint8_t*)0x7fff001fefce = v2432;
    *(uint8_t*)0x7fff001fefcd = v2433;
    *(uint8_t*)0x7fff001fefcc = v2434;
    *(uint8_t*)0x7fff001fefcb = v2435;
    *(uint8_t*)0x7fff001fefca = v2436;
    *(uint8_t*)0x7fff001fefc9 = v2437;
    *(uint128_t*)0x7fff001fefc8 = v9968;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint128_t*)0x7fff001fefa8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t964;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v8638;
    *(uint8_t*)0x7fff001fef96 = v8639;
    *(uint8_t*)0x7fff001fef95 = v8640;
    *(uint8_t*)0x7fff001fef94 = v8641;
    *(uint8_t*)0x7fff001fef93 = v8642;
    *(uint8_t*)0x7fff001fef92 = v8643;
    *(uint8_t*)0x7fff001fef91 = v8644;
    *(uint8_t*)0x7fff001fef8f = v2285;
    *(uint8_t*)0x7fff001fef8e = v2286;
    *(uint8_t*)0x7fff001fef8d = v2287;
    *(uint8_t*)0x7fff001fef8c = v2288;
    *(uint8_t*)0x7fff001fef8b = v2289;
    *(uint8_t*)0x7fff001fef8a = v2290;
    *(uint8_t*)0x7fff001fef89 = v2291;
    *(uint128_t*)0x7fff001fef88 = v10089;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x2;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t965;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2184;
    *(uint8_t*)0x7fff001fef46 = v2185;
    *(uint8_t*)0x7fff001fef45 = v2186;
    *(uint8_t*)0x7fff001fef44 = v2187;
    *(uint8_t*)0x7fff001fef43 = v2188;
    *(uint8_t*)0x7fff001fef42 = v2189;
    *(uint8_t*)0x7fff001fef41 = v2190;
    *(uint8_t*)0x7fff001fef3f = v2165;
    *(uint8_t*)0x7fff001fef3e = v2166;
    *(uint8_t*)0x7fff001fef3d = v2167;
    *(uint8_t*)0x7fff001fef3c = v2168;
    *(uint8_t*)0x7fff001fef3b = v2169;
    *(uint8_t*)0x7fff001fef3a = v2170;
    *(uint8_t*)0x7fff001fef39 = v2171;
    *(uint128_t*)0x7fff001fef38 = v10240;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x60;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t966;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2143;
    *(uint8_t*)0x7fff001fef26 = v2144;
    *(uint8_t*)0x7fff001fef25 = v2145;
    *(uint8_t*)0x7fff001fef24 = v2146;
    *(uint8_t*)0x7fff001fef23 = v2147;
    *(uint8_t*)0x7fff001fef22 = v2148;
    *(uint8_t*)0x7fff001fef21 = v2149;
    *(uint8_t*)0x7fff001fef20 = v2150;
    *(uint8_t*)0x7fff001fef1f = v8616;
    *(uint8_t*)0x7fff001fef1e = v8617;
    *(uint8_t*)0x7fff001fef1d = v8618;
    *(uint8_t*)0x7fff001fef1c = v8619;
    *(uint8_t*)0x7fff001fef1b = v8620;
    *(uint8_t*)0x7fff001fef1a = v8621;
    *(uint8_t*)0x7fff001fef19 = v8622;
    *(uint128_t*)0x7fff001fef18 = v10301;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t967;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v8605;
    *(uint8_t*)0x7fff001feef6 = v8606;
    *(uint8_t*)0x7fff001feef5 = v8607;
    *(uint8_t*)0x7fff001feef4 = v8608;
    *(uint8_t*)0x7fff001feef3 = v8609;
    *(uint8_t*)0x7fff001feef2 = v8610;
    *(uint8_t*)0x7fff001feef1 = v8611;
    *(uint8_t*)0x7fff001feeef = v8594;
    *(uint8_t*)0x7fff001feeee = v8595;
    *(uint8_t*)0x7fff001feeed = v8596;
    *(uint8_t*)0x7fff001feeec = v8597;
    *(uint8_t*)0x7fff001feeeb = v8598;
    *(uint8_t*)0x7fff001feeea = v8599;
    *(uint8_t*)0x7fff001feee9 = v8600;
    *(uint128_t*)0x7fff001feee8 = v10392;

    // 0x1402162ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feee8 = v10447;

    // 0x1402162bc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff088 = v10466;

    // 0x1402162ce: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff090 = v10479;

    // 0x1402162e3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001ff098 = v10494;

    // 0x1415a8eec: push rbp
    *(uint8_t*)0x7fff001feed7 = t968;
    *(uint8_t*)0x7fff001feed6 = t969;
    *(uint8_t*)0x7fff001feed5 = t970;
    *(uint8_t*)0x7fff001feed4 = t971;
    *(uint8_t*)0x7fff001feed3 = t972;
    *(uint8_t*)0x7fff001feed2 = t973;
    *(uint8_t*)0x7fff001feed1 = t974;
    *(uint64_t*)0x7fff001feed0 = v9603;

    // 0x1415a8ef4: mov qword ptr [rsp + 0x30], r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v10424;

    // 0x1415a8fd5: mov qword ptr [rsp + 8], r14
    *(uint64_t*)0x7fff001fee30 = v10644;

    // 0x1415a9053: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc936be2af9c27adf;

    // 0x1415a9060: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10963;

    // 0x1415a9078: cmp r15, rax
    *(bytes<0>*)<sym> = 0x181be49e60606941;

    // 0x1415a907e: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fee60 = v11002;

    // 0x1415a908f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x181be49e60606942;

    // 0x1415a90b7: mov qword ptr [rsp + 0x20], r15
    *(uint8_t*)0x7fff001fee4f = 0xac;
    *(uint8_t*)0x7fff001fee4e = 0xe1;
    *(uint8_t*)0x7fff001fee4d = 0x61;
    *(uint8_t*)0x7fff001fee4c = 0x90;
    *(uint8_t*)0x7fff001fee4b = 0xcf;
    *(uint8_t*)0x7fff001fee4a = 0xb;
    *(uint8_t*)0x7fff001fee49 = 0x6;
    *(uint64_t*)0x7fff001fee48 = v10568;

    // 0x1415a9116: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001feeb7 = 0xa1;
    *(uint8_t*)0x7fff001feeb6 = 0x33;
    *(uint8_t*)0x7fff001feeb5 = 0x5c;
    *(uint8_t*)0x7fff001feeb4 = 0x82;
    *(uint8_t*)0x7fff001feeb3 = 0x49;
    *(uint8_t*)0x7fff001feeb2 = 0xe7;
    *(uint8_t*)0x7fff001feeb1 = 0x79;
    *(uint64_t*)0x7fff001feeb0 = v11183;

    // 0x1415a9160: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001feebf = 0x60;
    *(uint8_t*)0x7fff001feebe = 0x14;
    *(uint8_t*)0x7fff001feebd = 0xcb;
    *(uint8_t*)0x7fff001feebc = 0xcc;
    *(uint8_t*)0x7fff001feebb = 0x1e;
    *(uint8_t*)0x7fff001feeba = 0xd8;
    *(uint8_t*)0x7fff001feeb9 = 0x8a;
    *(uint64_t*)0x7fff001feeb8 = v11267;

    // 0x1415a9197: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11340;

    // 0x1415a91b0: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001feeaf = 0x5;
    *(uint8_t*)0x7fff001feeae = 0xf1;
    *(uint8_t*)0x7fff001feead = 0x1a;
    *(uint8_t*)0x7fff001feeac = 0x6d;
    *(uint8_t*)0x7fff001feeab = 0x87;
    *(uint8_t*)0x7fff001feeaa = 0xb7;
    *(uint8_t*)0x7fff001feea9 = 0xa2;
    *(uint64_t*)0x7fff001feea8 = v11371;

    // 0x1415a9243: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fee9f = 0xd2;
    *(uint8_t*)0x7fff001fee9e = 0x7f;
    *(uint8_t*)0x7fff001fee9d = 0xed;
    *(uint8_t*)0x7fff001fee9c = 0xb5;
    *(uint8_t*)0x7fff001fee9b = 0xad;
    *(uint8_t*)0x7fff001fee9a = 0x66;
    *(uint8_t*)0x7fff001fee99 = 0xa;
    *(uint64_t*)0x7fff001fee98 = v11540;

    // 0x1415a9287: mov qword ptr [rsp + 0x78], rsi
    *(uint8_t*)0x7fff001feea7 = 0x33;
    *(uint8_t*)0x7fff001feea6 = 0x87;
    *(uint8_t*)0x7fff001feea5 = 0x45;
    *(uint8_t*)0x7fff001feea4 = 0xd8;
    *(uint8_t*)0x7fff001feea3 = 0xd2;
    *(uint8_t*)0x7fff001feea2 = 0x3a;
    *(uint8_t*)0x7fff001feea1 = 0x4e;
    *(uint64_t*)0x7fff001feea0 = v11622;

    // 0x1415a92cb: mov qword ptr [rsp + 0x68], rdx
    *(uint8_t*)0x7fff001fee97 = 0xaa;
    *(uint8_t*)0x7fff001fee96 = 0xca;
    *(uint8_t*)0x7fff001fee95 = 0xa2;
    *(uint8_t*)0x7fff001fee94 = 0xc;
    *(uint8_t*)0x7fff001fee93 = 0xaa;
    *(uint8_t*)0x7fff001fee92 = 0xe7;
    *(uint8_t*)0x7fff001fee91 = 0xf1;
    *(uint64_t*)0x7fff001fee90 = v11704;

    // 0x1415a930e: mov qword ptr [rsp + 0x40], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11791;

    // 0x1415a931d: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001feecf = 0x5;
    *(uint8_t*)0x7fff001feece = 0x1b;
    *(uint8_t*)0x7fff001feecd = 0xd;
    *(uint8_t*)0x7fff001feecc = 0xbc;
    *(uint8_t*)0x7fff001feecb = 0x7;
    *(uint8_t*)0x7fff001feeca = 0xae;
    *(uint8_t*)0x7fff001feec9 = 0xe8;
    *(uint64_t*)0x7fff001feec8 = v11822;

    // 0x1415a934e: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xebbe3ea86d01916;

    // 0x1415a942a: mov qword ptr [rsp + 0x60], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12131;

    // 0x1415a947b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8f92633947cb45c7;

    // 0x1415a94b5: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee38 = v12295;

    // 0x1415a94e7: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xf2bd2dcf38e94c80;

    // 0x1415a94ed: mov dword ptr [rsp], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1415a95ed: mov qword ptr [rsp + 0x28], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12680;

    // 0x1415a9743: mov qword ptr [rsp + 0x18], rdi
    *(uint8_t*)0x7fff001fee47 = 0x3b;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0x6e;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0x94;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0x85;
    *(uint64_t*)0x7fff001fee40 = v13083;

    // 0x1415a976c: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fee87 = 0x3c;
    *(uint8_t*)0x7fff001fee86 = 0x68;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x45;
    *(uint8_t*)0x7fff001fee83 = 0xc8;
    *(uint8_t*)0x7fff001fee82 = 0xfe;
    *(uint8_t*)0x7fff001fee81 = 0x80;
    *(uint64_t*)0x7fff001fee80 = v13147;

    // 0x1415a978b: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fee2f = 0xb4;
    *(uint8_t*)0x7fff001fee2e = 0x6d;
    *(uint8_t*)0x7fff001fee2d = 0x42;
    *(uint8_t*)0x7fff001fee2c = 0xf8;
    *(uint8_t*)0x7fff001fee2b = 0x98;
    *(uint8_t*)0x7fff001fee2a = 0xc0;
    *(uint8_t*)0x7fff001fee29 = 0xf4;
    *(uint64_t*)0x7fff001fee28 = v13190;

    // 0x1415a97e1: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v13276;

    // 0x1415a97e6: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v13211;

    // 0x1415a97f3: mov qword ptr [rsp + 0x50], r13
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v13028;

    // 0x1415a9902: mov qword ptr [rsp + 8], r9
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x3d;
    *(uint64_t*)0x7fff001fee30 = v13570;

    // 0x1415a9912: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001feeef = 0xb4;
    *(uint8_t*)0x7fff001feeee = 0x6d;
    *(uint8_t*)0x7fff001feeed = 0x42;
    *(uint8_t*)0x7fff001feeec = 0xf8;
    *(uint8_t*)0x7fff001feeeb = 0x98;
    *(uint8_t*)0x7fff001feeea = 0xc0;
    *(uint8_t*)0x7fff001feee9 = 0xf4;
    *(uint64_t*)0x7fff001feee8 = v13585;

    // 0x1415a9915: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001feef7 = t975;
    *(uint8_t*)0x7fff001feef6 = t976;
    *(uint8_t*)0x7fff001feef5 = t977;
    *(uint8_t*)0x7fff001feef4 = t978;
    *(uint8_t*)0x7fff001feef3 = t979;
    *(uint8_t*)0x7fff001feef2 = t980;
    *(uint8_t*)0x7fff001feef1 = t981;
    *(uint64_t*)0x7fff001feef0 = v13505;

    // 0x1415a9919: mov qword ptr [rax + 0x30], rbx
    *(uint8_t*)0x7fff001fef1f = t982;
    *(uint8_t*)0x7fff001fef1e = t983;
    *(uint8_t*)0x7fff001fef1d = t984;
    *(uint8_t*)0x7fff001fef1c = t985;
    *(uint8_t*)0x7fff001fef1b = t986;
    *(uint8_t*)0x7fff001fef1a = t987;
    *(uint8_t*)0x7fff001fef19 = t988;
    *(uint64_t*)0x7fff001fef18 = v13352;

    // 0x1415a991d: mov qword ptr [rax + 0xa8], r14
    *(uint8_t*)0x7fff001fef97 = t989;
    *(uint8_t*)0x7fff001fef96 = t990;
    *(uint8_t*)0x7fff001fef95 = t991;
    *(uint8_t*)0x7fff001fef94 = t992;
    *(uint8_t*)0x7fff001fef93 = t993;
    *(uint8_t*)0x7fff001fef92 = t994;
    *(uint8_t*)0x7fff001fef91 = t995;
    *(uint64_t*)0x7fff001fef90 = v13515;

    // 0x1415a9924: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fefd7 = t996;
    *(uint8_t*)0x7fff001fefd6 = t997;
    *(uint8_t*)0x7fff001fefd5 = t998;
    *(uint8_t*)0x7fff001fefd4 = t999;
    *(uint8_t*)0x7fff001fefd3 = t1000;
    *(uint8_t*)0x7fff001fefd2 = t1001;
    *(uint8_t*)0x7fff001fefd1 = t1002;
    *(uint64_t*)0x7fff001fefd0 = v13474;

    // 0x1415a995f: mov qword ptr [rax + 0xf0], r15
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13714;

    // 0x1415a99de: mov qword ptr [rsi + 0x120], r10
    *(uint8_t*)0x7fff001ff00f = t1003;
    *(uint8_t*)0x7fff001ff00e = t1004;
    *(uint8_t*)0x7fff001ff00d = t1005;
    *(uint8_t*)0x7fff001ff00c = t1006;
    *(uint8_t*)0x7fff001ff00b = t1007;
    *(uint8_t*)0x7fff001ff00a = t1008;
    *(uint8_t*)0x7fff001ff009 = t1009;
    *(uint64_t*)0x7fff001ff008 = v13856;

    // 0x1415a9a3d: cmp r8, rdx
    *(bytes<0>*)<sym> = v13919;

    // 0x1415a9a81: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001ff087 = t1010;
    *(uint8_t*)0x7fff001ff086 = t1011;
    *(uint8_t*)0x7fff001ff085 = t1012;
    *(uint8_t*)0x7fff001ff084 = t1013;
    *(uint8_t*)0x7fff001ff083 = t1014;
    *(uint8_t*)0x7fff001ff082 = t1015;
    *(uint8_t*)0x7fff001ff081 = t1016;
    *(uint64_t*)0x7fff001ff080 = v14054;

    // 0x1415a9b77: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff08f = 0xf0;
    *(uint8_t*)0x7fff001ff08e = 0x33;
    *(uint8_t*)0x7fff001ff08d = 0x70;
    *(uint8_t*)0x7fff001ff08c = 0x76;
    *(uint8_t*)0x7fff001ff08b = 0xcc;
    *(uint8_t*)0x7fff001ff08a = 0xc;
    *(uint8_t*)0x7fff001ff089 = 0x19;
    *(uint64_t*)0x7fff001ff088 = v14286;

    // 0x1415a9bab: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x1;
    *(uint8_t*)0x7fff001ff093 = 0x40;
    *(uint8_t*)0x7fff001ff092 = 0x3d;
    *(uint8_t*)0x7fff001ff091 = 0xa4;
    *(uint64_t*)0x7fff001ff090 = v14355;

    // 0x1415a9bb3: mov qword ptr [r12 + 0x1b0], r14
    *(uint8_t*)0x7fff001ff09f = 0xd1;
    *(uint8_t*)0x7fff001ff09e = 0xa9;
    *(uint8_t*)0x7fff001ff09d = 0x2c;
    *(uint8_t*)0x7fff001ff09c = 0xcd;
    *(uint8_t*)0x7fff001ff09b = 0x52;
    *(uint8_t*)0x7fff001ff09a = 0x12;
    *(uint8_t*)0x7fff001ff099 = 0x4;
    *(uint64_t*)0x7fff001ff098 = v14122;

    // 0x14047fc5e: call 0x14038d18e
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x1;
    *(uint8_t*)0x7fff001feee3 = 0x40;
    *(uint8_t*)0x7fff001feee2 = 0x47;
    *(uint8_t*)0x7fff001feee1 = 0xfc;
    *(uint64_t*)0x7fff001feee0 = 0x14047fc63;
```
