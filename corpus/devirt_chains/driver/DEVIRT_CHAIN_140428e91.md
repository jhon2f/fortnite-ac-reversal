# Devirtualized pseudocode — chain driver_140428e91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140428e91` |
| seed | `0x37ba051cc96660ee` |
| insns_emulated | `4000` |
| expected_insns | `1433` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x55364e5323e6d9fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1324 |
| raw mem_writes | 6618 |
| stmts after lifting | 3012 |
| constant-only writes before fold | 1376 |
| constant-only writes after fold  | 1376 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 730 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x55364e5323e6c66c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x55364e5323e6da00
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2792)
    t2 = (v2807 - v2798)
    t3 = (v2845 + v2837)
    t4 = (v2798 + v2792)
    t5 = (v2974 + v2970)
    t6 = (v3033 * v3007)
    t7 = (v3041 ^ v3039)
    t8 = (v3045 * v3039)
    t9 = (v3056 >> 0x3c)
   t10 = (v3065 >> 0x20)
   t11 = (v3067 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
   t12 = (v3074 ^ v3052)
   t13 = (v3081 * v3039)
   t14 = (v3094 ^ v3092)
   t15 = (v3098 * v3092)
   t16 = (v3109 >> 0x3c)
   t17 = (v3118 >> 0x20)
   t18 = (v3120 >> (zext<64>(extract<7:0>(v3111)) & 0x3f))
   t19 = (v3127 ^ v3105)
   t20 = (v3134 * v3092)
   t21 = (v3141 ^ v3088)
   t22 = (v3152 ^ v3145)
   t23 = concat(0x0, ((v3166 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3181)
   t25 = (v3186 ^ v3184)
   t26 = (v3199 * v3184)
   t27 = (v3210 >> 0x3c)
   t28 = (v3219 >> 0x20)
   t29 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t30 = (v3228 ^ v3206)
   t31 = (v3235 * v3184)
   t32 = (v3242 ^ v3088)
   t33 = (v3264 ^ v3246)
   t34 = concat(0x0, ((v3278 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3293)
   t36 = (v3310 ^ v3308)
   t37 = (v3312 * v3308)
   t38 = (v3323 >> 0x3c)
   t39 = (v3332 >> 0x20)
   t40 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t41 = (v3341 ^ v3319)
   t42 = (v3348 * v3308)
   t43 = (v3355 ^ v3088)
   t44 = (v3366 ^ v3359)
   t45 = concat(0x0, ((v3380 == 1) ? 0x1 : 0x0))
   t46 = (v3410 ^ v3408)
   t47 = (v3414 * v3408)
   t48 = (v3425 >> 0x3c)
   t49 = (v3434 >> 0x20)
   t50 = (v3436 >> (zext<64>(extract<7:0>(v3427)) & 0x3f))
   t51 = (v3443 ^ v3421)
   t52 = (v3459 ^ v3457)
   t53 = (v3461 * v3457)
   t54 = (v3472 >> 0x3c)
   t55 = (v3481 >> 0x20)
   t56 = (v3483 >> (zext<64>(extract<7:0>(v3474)) & 0x3f))
   t57 = (v3450 * v3408)
   t58 = (v3490 ^ v3468)
   t59 = (v3501 * v3457)
   t60 = (v3508 ^ v3497)
   t61 = (v3521 ^ v3512)
   t62 = concat(0x0, ((v3535 == 0) ? 0x1 : 0x0))
   t63 = (v3574 ^ v3561)
   t64 = (v3576 * v3561)
   t65 = (v3587 >> 0x3c)
   t66 = (v3596 >> 0x20)
   t67 = (v3598 >> (zext<64>(extract<7:0>(v3589)) & 0x3f))
   t68 = (v3605 ^ v3583)
   t69 = (v3612 * v3561)
   t70 = (v3619 ^ v3519)
   t71 = (v3641 ^ v3623)
   t72 = concat(0x0, ((v3655 == 0) ? 0x1 : 0x0))
   t73 = (v3683 ^ v3681)
   t74 = (v3685 * v3681)
   t75 = (v3696 >> 0x3c)
   t76 = (v3705 >> 0x20)
   t77 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t78 = (v3714 ^ v3692)
   t79 = (v3732 ^ v3730)
   t80 = (v3734 * v3730)
   t81 = (v3745 >> 0x3c)
   t82 = (v3754 >> 0x20)
   t83 = (v3756 >> (zext<64>(extract<7:0>(v3747)) & 0x3f))
   t84 = (v3721 * v3681)
   t85 = (v3763 ^ v3741)
   t86 = (v3774 * v3730)
   t87 = (v3787 ^ v3785)
   t88 = (v3789 * v3785)
   t89 = (v3800 >> 0x3c)
   t90 = (v3809 >> 0x20)
   t91 = (v3811 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
   t92 = (v3818 ^ v3796)
   t93 = (v3834 ^ v3832)
   t94 = (v3836 * v3832)
   t95 = (v3847 >> 0x3c)
   t96 = (v3856 >> 0x20)
   t97 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t98 = (v3825 * v3785)
   t99 = (v3865 ^ v3843)
  t100 = (v3876 * v3832)
  t101 = (v3889 ^ v3887)
  t102 = (v3891 * v3887)
  t103 = (v3902 >> 0x3c)
  t104 = (v3911 >> 0x20)
  t105 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
  t106 = (v3920 ^ v3898)
  t107 = (v3927 * v3887)
  t108 = (v3770 ^ v3519)
  t109 = (v3781 ^ v3872)
  t110 = (v3883 ^ v3872)
  t111 = (v3934 ^ v3872)
  t112 = (v3977 ^ v3970)
  t113 = concat(0x0, ((v3991 == 0) ? 0x1 : 0x0))
  t114 = (v4006 ^ v3963)
  t115 = concat(0x0, ((v4020 == 0) ? 0x1 : 0x0))
  t116 = (v4035 ^ v3956)
  t117 = concat(0x0, ((v4049 == 0) ? 0x1 : 0x0))
  t118 = concat(0x0, ((v4086 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v4086 == 0) ? 0x1 : 0x0))
  t120 = (v4044 | v4015)
  t121 = (v4114 | v3986)
  t122 = concat(0x0, ((v4133 == 1) ? 0x1 : 0x0))
  t123 = (v4141 ^ v4139)
  t124 = (v4143 * v4139)
  t125 = (v4154 >> 0x3c)
  t126 = (v4163 >> 0x20)
  t127 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
  t128 = (v4172 ^ v4150)
  t129 = (v4188 ^ v4186)
  t130 = (v4190 * v4186)
  t131 = (v4201 >> 0x3c)
  t132 = (v4210 >> 0x20)
  t133 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
  t134 = (v4179 * v4139)
  t135 = (v4219 ^ v4197)
  t136 = (v4230 * v4186)
  t137 = (v4237 ^ v4226)
  t138 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
  t139 = (v4310 ^ v4297)
  t140 = (v4312 * v4297)
  t141 = (v4323 >> 0x3c)
  t142 = (v4332 >> 0x20)
  t143 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
  t144 = (v4341 ^ v4319)
  t145 = (v4348 * v4297)
  t146 = (v4355 ^ v4279)
  t147 = concat(extract<63:8>(v4272), ((v4385 == 1) ? 0x1 : 0x0))
  t148 = (v3728 ^ v4393)
  t149 = (v4395 * v4393)
  t150 = (v4406 >> 0x3c)
  t151 = (v4415 >> 0x20)
  t152 = (v4417 >> (zext<64>(extract<7:0>(v4408)) & 0x3f))
  t153 = (v4424 ^ v4402)
  t154 = (v4431 * v4393)
  t155 = (v4438 ^ v4279)
  t156 = concat(extract<63:8>(v4319), ((v4457 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v4697)
  t158 = concat(extract<63:8>(v4698), (((v4457 == 1) ? 0x1 : 0x0) & ((v4289 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v4698), ((((v4457 == 1) ? 0x1 : 0x0) & ((v4289 == 1) ? 0x1 : 0x0)) & ((v4385 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v4715)
  t161 = (v4766 | v3668)
  t162 = (v4768 | v3548)
  t163 = (v4791 * v4789)
  t164 = extract<127:64>((zext<?>(v4791) * 0xb9fa58e218f39ce0))
  t165 = (v4802 * v4782)
  t166 = (v4800 + v4804)
  t167 = (v4816 * v4782)
  t168 = (v4824 * v4822)
  t169 = extract<127:64>((zext<?>(v4824) * 0x21775c40bb79b9d8))
  t170 = (v4827 + v4818)
  t171 = (v4826 + v4839)
  t172 = ((v4862 + v4831) + zext<?>(v4843))
  t173 = (v4883 + v4798)
  t174 = ((v4906 + v4808) + zext<?>(v4887))
  t175 = (v4936 - v4929)
  t176 = (v4946 + v4938)
  t177 = (v4929 + v2792)
  t178 = (v4960 + v4956)
  t179 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4635, v5000)
  t180 = (v5145 * v3007)
  t181 = zext<?>(v5151)
  t182 = zext<?>(v5154)
  t183 = zext<?>(v5162)
  t184 = zext<?>(v5178)
  t185 = (v5186 >> 0x1d)
  t186 = (v5195 >> 0x1d)
  t187 = zext<?>(v5204)
  t188 = zext<?>(v5207)
  t189 = concat(0x0, (((~(v5224) & ~(v5228)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v5232)
  t191 = zext<?>(v5241)
  t192 = (v5242 << 0x1d)
  t193 = (v5246 | v5179)
  t194 = zext<?>(v5260)
  t195 = (v5143 >> 0x3a)
  t196 = (v5275 >> 0x3a)
  t197 = concat(extract<63:8>(v5268), (extract<7:0>(v5268) + extract<7:0>(v5277)))
  t198 = concat(extract<63:8>(v5208), (((~(v5294) & ~(v5298)) == 1) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v5233), ((v5307 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, ((((~(v5224) & ~(v5228)) == 1) ? 0x1 : 0x0) & ((v5307 == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, (((((~(v5224) & ~(v5228)) == 1) ? 0x1 : 0x0) & ((v5307 == 1) ? 0x1 : 0x0)) | (((~(v5294) & ~(v5298)) == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, ((((((~(v5224) & ~(v5228)) == 1) ? 0x1 : 0x0) & ((v5307 == 1) ? 0x1 : 0x0)) | (((~(v5294) & ~(v5298)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5268) + extract<7:0>(v5277))))
  t203 = zext<?>(v5334)
  t204 = (v5335 << 0x3a)
  t205 = (v5253 & v5344)
  t206 = (v5346 | v5337)
  t207 = (v5360 - v5353)
  t208 = zext<?>(v5376)
  t209 = zext<?>(v5454)
  t210 = zext<?>(v5457)
  t211 = zext<?>(v5465)
  t212 = zext<?>(v5474)
  t213 = (v5482 >> 0x1d)
  t214 = zext<?>(v5491)
  t215 = zext<?>(v5494)
  t216 = concat(0x0, (((~(v5511) & ~(v5515)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v5519)
  t218 = zext<?>(v5528)
  t219 = zext<?>(v5539)
  t220 = (v5529 << 0x1d)
  t221 = (v5547 | v5475)
  t222 = (v5452 >> 0x3a)
  t223 = concat(extract<63:8>(v5561), (extract<7:0>(v5561) + extract<7:0>(v5277)))
  t224 = concat(extract<63:8>(v5277), (((~(v5578) & ~(v5582)) == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v5495), ((v5591 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, ((((~(v5511) & ~(v5515)) == 1) ? 0x1 : 0x0) & ((v5591 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, (((((~(v5511) & ~(v5515)) == 1) ? 0x1 : 0x0) & ((v5591 == 1) ? 0x1 : 0x0)) | (((~(v5578) & ~(v5582)) == 1) ? 0x1 : 0x0)))
  t228 = concat(0x0, ((((((~(v5511) & ~(v5515)) == 1) ? 0x1 : 0x0) & ((v5591 == 1) ? 0x1 : 0x0)) | (((~(v5578) & ~(v5582)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5561) + extract<7:0>(v5277))))
  t229 = (v5554 & v5344)
  t230 = zext<?>(v5625)
  t231 = (v5626 << 0x3a)
  t232 = (v5617 | v5628)
  t233 = zext<?>(v5739)
  t234 = zext<?>(v5747)
  t235 = zext<?>(v5756)
  t236 = zext<?>(v5772)
  t237 = zext<?>(v5890)
  t238 = zext<?>(v5898)
  t239 = (v5906 - v5635)
  t240 = zext<?>(v5931)
  t241 = zext<?>(v5939)
  t242 = zext<?>(v5949)
  t243 = zext<?>(v5966)
  t244 = concat(0x0, (((~(v5984) & ~(v5988)) == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, (((~(v6001) & ~(v6005)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6009)
  t247 = zext<?>(v6020)
  t248 = zext<?>(v6028)
  t249 = zext<?>(v6037)
  t250 = zext<?>(v6046)
  t251 = zext<?>(v6054)
  t252 = zext<?>(v6062)
  t253 = zext<?>(v6072)
  t254 = zext<?>(v6096)
  t255 = zext<?>(v6104)
  t256 = concat(0x93dc80, (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v6131)
  t258 = concat(extract<63:8>(v6132), ((v6145 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, ((((~(v5984) & ~(v5988)) == 1) ? 0x1 : 0x0) & ((v6145 == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, (((((~(v5984) & ~(v5988)) == 1) ? 0x1 : 0x0) & ((v6145 == 1) ? 0x1 : 0x0)) | (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0)))
  t261 = concat(0x93dc80, (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v6173)
  t263 = zext<?>(v6182)
  t264 = concat(extract<63:8>(v6132), ((v6196 == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, ((((~(v6001) & ~(v6005)) == 1) ? 0x1 : 0x0) & ((v6196 == 1) ? 0x1 : 0x0)))
  t266 = concat(0x0, (((((~(v6001) & ~(v6005)) == 1) ? 0x1 : 0x0) & ((v6196 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0)))
  t267 = concat(0x0, ((((((~(v6001) & ~(v6005)) == 1) ? 0x1 : 0x0) & ((v6196 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6096)))
  t268 = concat(0x93dc80, (0x18 + extract<7:0>(v6104)))
  t269 = concat(0x93dc80, ((0x18 + extract<7:0>(v6104)) + (((((~(v5984) & ~(v5988)) == 1) ? 0x1 : 0x0) & ((v6145 == 1) ? 0x1 : 0x0)) | (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0))))
  t270 = concat(0x93dc80, (((0x18 + extract<7:0>(v6104)) + (((((~(v5984) & ~(v5988)) == 1) ? 0x1 : 0x0) & ((v6145 == 1) ? 0x1 : 0x0)) | (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0))) - ((((((~(v6001) & ~(v6005)) == 1) ? 0x1 : 0x0) & ((v6196 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6096))))
  t271 = zext<?>(v6247)
  t272 = zext<?>(v6250)
  t273 = zext<?>(v6258)
  t274 = zext<?>(v6266)
  t275 = zext<?>(v6326)
  t276 = (v6316 * v6327)
  t277 = (v6350 - v6334)
  t278 = (v6334 + v6292)
  t279 = (v6435 * v6338)
  t280 = (v6447 - v6443)
  t281 = (v6443 + v6292)
  t282 = (v6490 * v6338)
  t283 = (v6342 - v6498)
  t284 = (v6521 + v6292)
  t285 = (v6620 * v6338)
  t286 = (v6681 + v6651)
  t287 = (v7234 ^ v7232)
  t288 = (v7236 * v7232)
  t289 = (v7247 >> 0x3c)
  t290 = (v7256 >> 0x20)
  t291 = (v7258 >> (zext<64>(extract<7:0>(v7249)) & 0x3f))
  t292 = (v7265 ^ v7243)
  t293 = (v7272 * v7232)
  t294 = (v7279 ^ v3519)
  t295 = (v7301 + v7283)
  t296 = (v7318 | v3530)
  t297 = concat(0x0, ((v7325 == 1) ? 0x1 : 0x0))
  t298 = (v7333 ^ v7329)
  t299 = (v7335 * v7329)
  t300 = (v7346 >> 0x3c)
  t301 = (v7355 >> 0x20)
  t302 = (v7357 >> (zext<64>(extract<7:0>(v7348)) & 0x3f))
  t303 = zext<?>(v7386)
  t304 = (v7364 ^ v7342)
  t305 = (v7394 * v7329)
  t306 = (v7401 ^ v3872)
  t307 = (v7303 * v7387)
  t308 = (v7453 - v7423)
  t309 = (v7475 - v7467)
  t310 = (v7485 + v7477)
  t311 = (v7520 ^ v7518)
  t312 = (v7522 * v7518)
  t313 = (v7533 >> 0x3c)
  t314 = (v7542 >> 0x20)
  t315 = (v7544 >> (zext<64>(extract<7:0>(v7535)) & 0x3f))
  t316 = (v7551 ^ v7529)
  t317 = (v7578 * v7518)
  t318 = (v7585 ^ v3088)
  t319 = (v7607 - v7501)
  t320 = (v7634 - v7501)
  t321 = (v7652 + v7644)
  t322 = concat(extract<63:8>(v7644), ((v4385 == 1) ? 0x1 : 0x0))
  t323 = concat(extract<63:8>(v7644), (((v4385 == 1) ? 0x1 : 0x0) & ((v4289 == 1) ? 0x1 : 0x0)))
  t324 = concat(extract<63:8>(v7644), ((((v4385 == 1) ? 0x1 : 0x0) & ((v4289 == 1) ? 0x1 : 0x0)) & ((v4457 == 1) ? 0x1 : 0x0)))
  t325 = zext<?>(v7692)
  t326 = (v7780 ^ v7782)
  t327 = (v7784 * v7782)
  t328 = (v7795 >> 0x3c)
  t329 = (v7804 >> 0x20)
  t330 = (v7806 >> (zext<64>(extract<7:0>(v7797)) & 0x3f))
  t331 = (v7813 ^ v7791)
  t332 = (v7820 * v7782)
  t333 = (v7827 ^ v4279)
  t334 = (v7831 - v7501)
  t335 = (v7887 - v7855)
  t336 = (v7922 + v7914)
  t337 = (v7855 + v4459)
  t338 = (v7982 * v7984)
  t339 = (v7986 - v7990)
  t340 = (v7992 * v7427)
  t341 = (v8000 + v7990)
  t342 = (v8023 - v8004)
  t343 = (v8042 + v8050)
  t344 = (v8064 * v7984)
  t345 = (v8066 - v8004)
  t346 = (v7984 - v8004)
  t347 = (v8128 - v8004)
  t348 = (v8167 + v8159)
  t349 = (v8303 * v8316)
  t350 = (v8322 * v8318)
  t351 = (v8328 * v8318)
  t352 = (v8324 + v8316)
  t353 = (v8344 - v8316)
  t354 = (v8359 + v8351)
  t355 = (v8361 + v8330)
  t356 = (v8444 | v3548)
  t357 = (v8451 | v3668)
  t358 = (v8472 * v8465)
  t359 = (v8478 + v8474)
  t360 = (v8480 * v2792)
  t361 = (v8605 * v8618)
  t362 = (v8616 + v8626)
  t363 = -(v8630)
  t364 = (v8599 - v8630)
  t365 = (v8680 - v8630)
  t366 = (v8708 + v8700)
  t367 = (v8618 - v8720)
  t368 = (v8812 * v8786)
  t369 = (v8822 ^ v8818)
  t370 = (v8824 * v8818)
  t371 = (v8835 >> 0x3c)
  t372 = (v8844 >> 0x20)
  t373 = (v8846 >> (zext<64>(extract<7:0>(v8837)) & 0x3f))
  t374 = (v8853 ^ v8831)
  t375 = (v8820 ^ v8867)
  t376 = (v8869 * v8867)
  t377 = (v8880 >> 0x3c)
  t378 = (v8889 >> 0x20)
  t379 = (v8891 >> (zext<64>(extract<7:0>(v8882)) & 0x3f))
  t380 = (v8860 * v8818)
  t381 = (v8898 ^ v8876)
  t382 = (v8909 * v8867)
  t383 = (v8916 ^ v8905)
  t384 = (v8927 ^ v8920)
  t385 = (v8936 * v8929)
  t386 = (v8943 + v8814)
  t387 = (v8987 + v8947)
  t388 = (v9041 | v4051)
  t389 = (v9059 | v9052)
  t390 = (v9043 | v9061)
  t391 = (v9075 | v3161)
  t392 = (v9077 | v3375)
  t393 = (0x96404 + (v9100 + v9102))
  t394 = concat(extract<63:8>(v9217), ((v9098 == 0) ? 0x1 : 0x0))
  t395 = concat(extract<63:8>(v9217), (((v9098 == 0) ? 0x1 : 0x0) | 0x1))
  t396 = zext<?>(v9262)
  t397 = zext<?>(v9265)
  t398 = (v9282 * v9275)
  t399 = (v9288 + v9284)
  t400 = (v9290 * v4563)
  t401 = (v9315 & 0xffffffffffffff00)
  t402 = (v9324 | v9317)
  t403 = (v9313 - v9326)
  t404 = (v9375 + v9326)
  t405 = (v9532 - v9534)
  t406 = (v9544 + v9536)
  t407 = (v9578 - v9563)
  t408 = (v9594 + v9586)
  t409 = (v9563 + v9534)
  t410 = (v9604 + v9612)
  t411 = (v9654 * v9656)
  t412 = (v9662 * v9656)
  t413 = (v9656 * v9668)
  t414 = (v9674 * v9670)
  t415 = (v9680 * v9670)
  t416 = (v9696 - v9668)
  t417 = (v9688 + v9698)
  t418 = (v9720 * v9668)
  t419 = (v9722 + v9726)
  t420 = (v9764 - v9668)
  t421 = (v9782 + v9774)
  t422 = (v9676 + v9668)
  t423 = (v9881 - v9879)
  t424 = (v9891 + v9883)
  t425 = (v9915 - v9907)
  t426 = (v9929 - v9907)
  t427 = (v9949 + v9947)
  t428 = (v9967 - v9907)
  t429 = (v9983 - v9907)
  t430 = (v10023 + v10015)
  t431 = (v9907 + v4459)
  t432 = (v10057 + v10049)
  t433 = (v10094 + v9664)
  t434 = (v10108 + v10116)
  t435 = (v10132 + v10124)
  t436 = (v10116 + v10146)
  t437 = (v10174 + v10166)
  t438 = (v10196 + v10188)
  t439 = (v9658 + v4537)
  t440 = (v10266 + v10258)
  t441 = (v10268 + v9104)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2054)
  t457 = extract<55:48>(v2054)
  t458 = extract<47:40>(v2054)
  t459 = extract<39:32>(v2054)
  t460 = extract<31:24>(v2054)
  t461 = extract<23:16>(v2054)
  t462 = extract<15:8>(v2054)
  t463 = extract<63:56>(v2058)
  t464 = extract<55:48>(v2058)
  t465 = extract<47:40>(v2058)
  t466 = extract<39:32>(v2058)
  t467 = extract<31:24>(v2058)
  t468 = extract<23:16>(v2058)
  t469 = extract<15:8>(v2058)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2053)
  t485 = extract<55:48>(v2053)
  t486 = extract<47:40>(v2053)
  t487 = extract<39:32>(v2053)
  t488 = extract<31:24>(v2053)
  t489 = extract<23:16>(v2053)
  t490 = extract<15:8>(v2053)
  t491 = extract<63:56>(v2055)
  t492 = extract<55:48>(v2055)
  t493 = extract<47:40>(v2055)
  t494 = extract<39:32>(v2055)
  t495 = extract<31:24>(v2055)
  t496 = extract<23:16>(v2055)
  t497 = extract<15:8>(v2055)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<63:56>(v2403)
  t506 = extract<55:48>(v2403)
  t507 = extract<47:40>(v2403)
  t508 = extract<39:32>(v2403)
  t509 = extract<31:24>(v2403)
  t510 = extract<23:16>(v2403)
  t511 = extract<15:8>(v2403)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v2807)
  t527 = extract<55:48>(v2807)
  t528 = extract<47:40>(v2807)
  t529 = extract<39:32>(v2807)
  t530 = extract<31:24>(v2807)
  t531 = extract<23:16>(v2807)
  t532 = extract<15:8>(v2807)
  t533 = extract<63:56>(v2792)
  t534 = extract<55:48>(v2792)
  t535 = extract<47:40>(v2792)
  t536 = extract<39:32>(v2792)
  t537 = extract<31:24>(v2792)
  t538 = extract<23:16>(v2792)
  t539 = extract<15:8>(v2792)
  t540 = extract<63:56>(v3007)
  t541 = extract<55:48>(v3007)
  t542 = extract<47:40>(v3007)
  t543 = extract<39:32>(v3007)
  t544 = extract<31:24>(v3007)
  t545 = extract<23:16>(v3007)
  t546 = extract<15:8>(v3007)
  t547 = extract<63:56>(v3161)
  t548 = extract<55:48>(v3161)
  t549 = extract<47:40>(v3161)
  t550 = extract<39:32>(v3161)
  t551 = extract<31:24>(v3161)
  t552 = extract<23:16>(v3161)
  t553 = extract<15:8>(v3161)
  t554 = extract<31:0>(v3179)
  t555 = extract<63:56>(v3096)
  t556 = extract<55:48>(v3096)
  t557 = extract<47:40>(v3096)
  t558 = extract<39:32>(v3096)
  t559 = extract<31:24>(v3096)
  t560 = extract<23:16>(v3096)
  t561 = extract<15:8>(v3096)
  t562 = extract<63:56>(v3088)
  t563 = extract<55:48>(v3088)
  t564 = extract<47:40>(v3088)
  t565 = extract<39:32>(v3088)
  t566 = extract<31:24>(v3088)
  t567 = extract<23:16>(v3088)
  t568 = extract<15:8>(v3088)
  t569 = extract<63:56>(v3273)
  t570 = extract<55:48>(v3273)
  t571 = extract<47:40>(v3273)
  t572 = extract<39:32>(v3273)
  t573 = extract<31:24>(v3273)
  t574 = extract<23:16>(v3273)
  t575 = extract<15:8>(v3273)
  t576 = (v3181 & extract<31:0>(v3291))
  t577 = extract<31:24>(v3293)
  t578 = extract<23:16>(v3293)
  t579 = extract<15:8>(v3293)
  t580 = extract<63:56>(v3375)
  t581 = extract<55:48>(v3375)
  t582 = extract<47:40>(v3375)
  t583 = extract<39:32>(v3375)
  t584 = extract<31:24>(v3375)
  t585 = extract<23:16>(v3375)
  t586 = extract<15:8>(v3375)
  t587 = extract<63:56>(v3530)
  t588 = extract<55:48>(v3530)
  t589 = extract<47:40>(v3530)
  t590 = extract<39:32>(v3530)
  t591 = extract<31:24>(v3530)
  t592 = extract<23:16>(v3530)
  t593 = extract<15:8>(v3530)
  t594 = extract<63:56>(v3412)
  t595 = extract<55:48>(v3412)
  t596 = extract<47:40>(v3412)
  t597 = extract<39:32>(v3412)
  t598 = extract<31:24>(v3412)
  t599 = extract<23:16>(v3412)
  t600 = extract<15:8>(v3412)
  t601 = extract<63:56>(v3519)
  t602 = extract<55:48>(v3519)
  t603 = extract<47:40>(v3519)
  t604 = extract<39:32>(v3519)
  t605 = extract<31:24>(v3519)
  t606 = extract<23:16>(v3519)
  t607 = extract<15:8>(v3519)
  t608 = extract<63:56>(v3650)
  t609 = extract<55:48>(v3650)
  t610 = extract<47:40>(v3650)
  t611 = extract<39:32>(v3650)
  t612 = extract<31:24>(v3650)
  t613 = extract<23:16>(v3650)
  t614 = extract<15:8>(v3650)
  t615 = extract<63:56>(v3872)
  t616 = extract<55:48>(v3872)
  t617 = extract<47:40>(v3872)
  t618 = extract<39:32>(v3872)
  t619 = extract<31:24>(v3872)
  t620 = extract<23:16>(v3872)
  t621 = extract<15:8>(v3872)
  t622 = (v3938 - v4064)
  t623 = (v4272 - v4281)
  t624 = ((v4289 == 1) ? 0x1 : 0x0)
  t625 = extract<63:56>(v3728)
  t626 = extract<55:48>(v3728)
  t627 = extract<47:40>(v3728)
  t628 = extract<39:32>(v3728)
  t629 = extract<31:24>(v3728)
  t630 = extract<23:16>(v3728)
  t631 = extract<15:8>(v3728)
  t632 = extract<63:56>(v4279)
  t633 = extract<55:48>(v4279)
  t634 = extract<47:40>(v4279)
  t635 = extract<39:32>(v4279)
  t636 = extract<31:24>(v4279)
  t637 = extract<23:16>(v4279)
  t638 = extract<15:8>(v4279)
  t639 = (v4370 - v4377)
  t640 = ((v4385 == 1) ? 0x1 : 0x0)
  t641 = (v4442 - v4449)
  t642 = extract<63:56>(v4472)
  t643 = extract<55:48>(v4472)
  t644 = extract<47:40>(v4472)
  t645 = extract<39:32>(v4472)
  t646 = extract<31:24>(v4472)
  t647 = extract<23:16>(v4472)
  t648 = extract<15:8>(v4472)
  t649 = extract<63:56>(v4498)
  t650 = extract<55:48>(v4498)
  t651 = extract<47:40>(v4498)
  t652 = extract<39:32>(v4498)
  t653 = extract<31:24>(v4498)
  t654 = extract<23:16>(v4498)
  t655 = extract<15:8>(v4498)
  t656 = extract<63:56>(v4563)
  t657 = extract<55:48>(v4563)
  t658 = extract<47:40>(v4563)
  t659 = extract<39:32>(v4563)
  t660 = extract<31:24>(v4563)
  t661 = extract<23:16>(v4563)
  t662 = extract<15:8>(v4563)
  t663 = extract<63:56>(v4576)
  t664 = extract<55:48>(v4576)
  t665 = extract<47:40>(v4576)
  t666 = extract<39:32>(v4576)
  t667 = extract<31:24>(v4576)
  t668 = extract<23:16>(v4576)
  t669 = extract<15:8>(v4576)
  t670 = extract<63:56>(v4602)
  t671 = extract<55:48>(v4602)
  t672 = extract<47:40>(v4602)
  t673 = extract<39:32>(v4602)
  t674 = extract<31:24>(v4602)
  t675 = extract<23:16>(v4602)
  t676 = extract<15:8>(v4602)
  t677 = extract<63:56>(v4615)
  t678 = extract<55:48>(v4615)
  t679 = extract<47:40>(v4615)
  t680 = extract<39:32>(v4615)
  t681 = extract<31:24>(v4615)
  t682 = extract<23:16>(v4615)
  t683 = extract<15:8>(v4615)
  t684 = extract<15:0>(v4563)
  t685 = ((v4457 == 1) ? 0x1 : 0x0)
  t686 = extract<31:0>(v4639)
  t687 = ((((v4457 == 1) ? 0x1 : 0x0) & ((v4289 == 1) ? 0x1 : 0x0)) & ((v4385 == 1) ? 0x1 : 0x0))
  t688 = zext<?>(v4714)
  t689 = extract<63:56>(v4841)
  t690 = extract<55:48>(v4841)
  t691 = extract<47:40>(v4841)
  t692 = extract<39:32>(v4841)
  t693 = extract<31:24>(v4841)
  t694 = extract<23:16>(v4841)
  t695 = extract<15:8>(v4841)
  t696 = extract<63:56>(v4864)
  t697 = extract<55:48>(v4864)
  t698 = extract<47:40>(v4864)
  t699 = extract<39:32>(v4864)
  t700 = extract<31:24>(v4864)
  t701 = extract<23:16>(v4864)
  t702 = extract<15:8>(v4864)
  t703 = extract<63:56>(v4885)
  t704 = extract<55:48>(v4885)
  t705 = extract<47:40>(v4885)
  t706 = extract<39:32>(v4885)
  t707 = extract<31:24>(v4885)
  t708 = extract<23:16>(v4885)
  t709 = extract<15:8>(v4885)
  t710 = extract<63:56>(v4908)
  t711 = extract<55:48>(v4908)
  t712 = extract<47:40>(v4908)
  t713 = extract<39:32>(v4908)
  t714 = extract<31:24>(v4908)
  t715 = extract<23:16>(v4908)
  t716 = extract<15:8>(v4908)
  t717 = extract<31:0>(v5147)
  t718 = (v5151 & 0x1ffffffc)
  t719 = extract<31:0>((v5143 + v5147))
  t720 = (v5162 & 0x1fffffff)
  t721 = extract<31:0>(v5197)
  t722 = (v5204 & 0x1fffffff)
  t723 = (v5154 - v5178)
  t724 = (extract<31:0>(v5188) + extract<31:0>(v5230))
  t725 = extract<31:0>((v5233 + v5197))
  t726 = (v5241 & 0x1fffffff)
  t727 = (v5207 - v5260)
  t728 = (v5232 & 0x1fffffff)
  t729 = ((((((~(v5224) & ~(v5228)) == 1) ? 0x1 : 0x0) & ((v5307 == 1) ? 0x1 : 0x0)) | (((~(v5294) & ~(v5298)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5268) + extract<7:0>(v5277)))
  t730 = zext<?>(v5333)
  t731 = concat(0x0, 0x0, v4635, v5000)
  t732 = extract<31:0>(v5452)
  t733 = (v5454 & 0x1fffffff)
  t734 = (extract<31:0>(v5147) + extract<31:0>(v5452))
  t735 = (v5465 & 0x1fffffff)
  t736 = extract<31:0>(v5484)
  t737 = (v5491 & 0x1fffffff)
  t738 = (v5457 - v5474)
  t739 = (extract<31:0>(v5197) + extract<31:0>(v5517))
  t740 = (extract<31:0>(v5484) + v5519)
  t741 = (v5528 & 0x1fffffff)
  t742 = (v5494 - v5539)
  t743 = (v5519 & 0x1fffffff)
  t744 = ((((((~(v5511) & ~(v5515)) == 1) ? 0x1 : 0x0) & ((v5591 == 1) ? 0x1 : 0x0)) | (((~(v5578) & ~(v5582)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5561) + extract<7:0>(v5277)))
  t745 = zext<?>(v5624)
  t746 = (0x93dc93 & v5376)
  t747 = (v5739 + v5739)
  t748 = extract<31:0>((v5730 + v5377))
  t749 = (v5756 - v5747)
  t750 = (v5376 >> 0xc)
  t751 = (0xc806380d & v5890)
  t752 = (v5756 & 0x1fff)
  t753 = (v5772 & 0x1fff)
  t754 = (v5376 >> 0xd)
  t755 = (0xe4031c06 + v5949)
  t756 = (0x1c93 - extract<15:0>(v5931))
  t757 = (extract<15:0>(v5939) - extract<15:0>(v5931))
  t758 = (v5966 + extract<31:0>(v5990))
  t759 = (v6009 & 0x1fff)
  t760 = (v6009 - v5898)
  t761 = (v6028 - extract<31:0>(v6007))
  t762 = (0x1fff & v6037)
  t763 = (v6037 << 0xd)
  t764 = (v6054 | v5939)
  t765 = (v5376 >> 0x19)
  t766 = (0x49ee4031 & v6072)
  t767 = (v5376 >> 0x1a)
  t768 = (0x1c06 - extract<15:0>(v6020))
  t769 = (v5949 + extract<31:0>(v5990))
  t770 = (v6131 & 0x1fff)
  t771 = (extract<15:0>(v6046) - extract<15:0>(v6020))
  t772 = (v5898 + extract<31:0>(v6007))
  t773 = -(v6173)
  t774 = (v6182 & 0x1fff)
  t775 = (((0x18 + extract<7:0>(v6104)) + (((((~(v5984) & ~(v5988)) == 1) ? 0x1 : 0x0) & ((v6145 == 1) ? 0x1 : 0x0)) | (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0))) - ((((((~(v6001) & ~(v6005)) == 1) ? 0x1 : 0x0) & ((v6196 == 1) ? 0x1 : 0x0)) | (((~(v6165) & ~(v6169)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6096)))
  t776 = zext<?>(v6246)
  t777 = (v6247 << 0x1a)
  t778 = (v6062 & 0x3ffffff)
  t779 = (v6258 | v6250)
  t780 = extract<31:24>(v6266)
  t781 = extract<23:16>(v6266)
  t782 = extract<15:8>(v6266)
  t783 = (extract<31:0>(v6324) & v3293)
  t784 = extract<63:56>(v6338)
  t785 = extract<55:48>(v6338)
  t786 = extract<47:40>(v6338)
  t787 = extract<39:32>(v6338)
  t788 = extract<31:24>(v6326)
  t789 = extract<23:16>(v6326)
  t790 = extract<15:8>(v6326)
  t791 = extract<63:56>(v6523)
  t792 = extract<55:48>(v6523)
  t793 = extract<47:40>(v6523)
  t794 = extract<39:32>(v6523)
  t795 = extract<31:24>(v6523)
  t796 = extract<23:16>(v6523)
  t797 = extract<15:8>(v6523)
  t798 = extract<63:56>(v6628)
  t799 = extract<55:48>(v6628)
  t800 = extract<47:40>(v6628)
  t801 = extract<39:32>(v6628)
  t802 = extract<31:24>(v6628)
  t803 = extract<23:16>(v6628)
  t804 = extract<15:8>(v6628)
  t805 = extract<63:56>(v7283)
  t806 = extract<55:48>(v7283)
  t807 = extract<47:40>(v7283)
  t808 = extract<39:32>(v7283)
  t809 = extract<31:24>(v7283)
  t810 = extract<23:16>(v7283)
  t811 = extract<15:8>(v7283)
  t812 = (extract<31:0>(v7384) & extract<31:0>(v7327))
  t813 = extract<63:56>(v7405)
  t814 = extract<55:48>(v7405)
  t815 = extract<47:40>(v7405)
  t816 = extract<39:32>(v7405)
  t817 = extract<31:24>(v7405)
  t818 = extract<23:16>(v7405)
  t819 = extract<15:8>(v7405)
  t820 = extract<63:56>(v7589)
  t821 = extract<55:48>(v7589)
  t822 = extract<47:40>(v7589)
  t823 = extract<39:32>(v7589)
  t824 = extract<31:24>(v7589)
  t825 = extract<23:16>(v7589)
  t826 = extract<15:8>(v7589)
  t827 = ((((v4385 == 1) ? 0x1 : 0x0) & ((v4289 == 1) ? 0x1 : 0x0)) & ((v4457 == 1) ? 0x1 : 0x0))
  t828 = zext<?>(v7691)
  t829 = extract<63:56>(v7765)
  t830 = extract<55:48>(v7765)
  t831 = extract<47:40>(v7765)
  t832 = extract<39:32>(v7765)
  t833 = extract<31:24>(v7765)
  t834 = extract<23:16>(v7765)
  t835 = extract<15:8>(v7765)
  t836 = extract<63:56>(v7831)
  t837 = extract<55:48>(v7831)
  t838 = extract<47:40>(v7831)
  t839 = extract<39:32>(v7831)
  t840 = extract<31:24>(v7831)
  t841 = extract<23:16>(v7831)
  t842 = extract<15:8>(v7831)
  t843 = extract<63:56>(v7963)
  t844 = extract<55:48>(v7963)
  t845 = extract<47:40>(v7963)
  t846 = extract<39:32>(v7963)
  t847 = extract<31:24>(v7963)
  t848 = extract<23:16>(v7963)
  t849 = extract<15:8>(v7963)
  t850 = extract<63:56>(v7427)
  t851 = extract<55:48>(v7427)
  t852 = extract<47:40>(v7427)
  t853 = extract<39:32>(v7427)
  t854 = extract<31:24>(v7386)
  t855 = extract<23:16>(v7386)
  t856 = extract<15:8>(v7386)
  t857 = extract<63:56>(v8488)
  t858 = extract<55:48>(v8488)
  t859 = extract<47:40>(v8488)
  t860 = extract<39:32>(v8488)
  t861 = extract<31:24>(v8488)
  t862 = extract<23:16>(v8488)
  t863 = extract<15:8>(v8488)
  t864 = extract<63:56>(v9104)
  t865 = extract<55:48>(v9104)
  t866 = extract<47:40>(v9104)
  t867 = extract<39:32>(v9104)
  t868 = extract<31:24>(v9104)
  t869 = extract<23:16>(v9104)
  t870 = extract<15:8>(v9104)
  t871 = extract<63:56>(v8242)
  t872 = extract<55:48>(v8242)
  t873 = extract<47:40>(v8242)
  t874 = extract<39:32>(v8242)
  t875 = extract<31:24>(v8242)
  t876 = extract<23:16>(v8242)
  t877 = extract<15:8>(v8242)
  t878 = extract<63:56>(v8434)
  t879 = extract<55:48>(v8434)
  t880 = extract<47:40>(v8434)
  t881 = extract<39:32>(v8434)
  t882 = extract<31:24>(v8434)
  t883 = extract<23:16>(v8434)
  t884 = extract<15:8>(v8434)
  t885 = extract<63:56>(v9178)
  t886 = extract<55:48>(v9178)
  t887 = extract<47:40>(v9178)
  t888 = extract<39:32>(v9178)
  t889 = extract<31:24>(v9178)
  t890 = extract<23:16>(v9178)
  t891 = extract<15:8>(v9178)
  t892 = extract<63:56>(v9217)
  t893 = extract<55:48>(v9217)
  t894 = extract<47:40>(v9217)
  t895 = extract<39:32>(v9217)
  t896 = extract<31:24>(v9217)
  t897 = extract<23:16>(v9217)
  t898 = extract<15:8>(v9217)
  t899 = extract<63:56>(v8776)
  t900 = extract<55:48>(v8776)
  t901 = extract<47:40>(v8776)
  t902 = extract<39:32>(v8776)
  t903 = extract<31:24>(v8776)
  t904 = extract<23:16>(v8776)
  t905 = extract<15:8>(v8776)
  t906 = extract<63:56>(v9033)
  t907 = extract<55:48>(v9033)
  t908 = extract<47:40>(v9033)
  t909 = extract<39:32>(v9033)
  t910 = extract<31:24>(v9033)
  t911 = extract<23:16>(v9033)
  t912 = extract<15:8>(v9033)
  t913 = (((v9098 == 0) ? 0x1 : 0x0) | 0x1)
  t914 = zext<?>(v9261)
  t915 = (v9262 & extract<31:0>(v9068))
  t916 = extract<63:56>(v9298)
  t917 = extract<55:48>(v9298)
  t918 = extract<47:40>(v9298)
  t919 = extract<39:32>(v9298)
  t920 = extract<31:24>(v9298)
  t921 = extract<23:16>(v9298)
  t922 = extract<15:8>(v9298)
  t923 = extract<63:56>(v9379)
  t924 = extract<55:48>(v9379)
  t925 = extract<47:40>(v9379)
  t926 = extract<39:32>(v9379)
  t927 = extract<31:24>(v9379)
  t928 = extract<23:16>(v9379)
  t929 = extract<15:8>(v9379)
  t930 = extract<63:56>(v9626)
  t931 = extract<55:48>(v9626)
  t932 = extract<47:40>(v9626)
  t933 = extract<39:32>(v9626)
  t934 = extract<31:24>(v9626)
  t935 = extract<23:16>(v9626)
  t936 = extract<15:8>(v9626)
  t937 = extract<63:56>(v9858)
  t938 = extract<55:48>(v9858)
  t939 = extract<47:40>(v9858)
  t940 = extract<39:32>(v9858)
  t941 = extract<31:24>(v9858)
  t942 = extract<23:16>(v9858)
  t943 = extract<15:8>(v9858)
  t944 = extract<63:56>(v10073)
  t945 = extract<55:48>(v10073)
  t946 = extract<47:40>(v10073)
  t947 = extract<39:32>(v10073)
  t948 = extract<31:24>(v10073)
  t949 = extract<23:16>(v10073)
  t950 = extract<15:8>(v10073)
  t951 = extract<7:0>(v10344)
  t952 = (0x2 * extract<7:0>(v10344))
  t953 = (0x3 * extract<7:0>(v10344))
  t954 = (0x4 * extract<7:0>(v10344))
  t955 = (0x5 * extract<7:0>(v10344))
  t956 = (0x6 * extract<7:0>(v10344))
  t957 = (0x7 * extract<7:0>(v10344))
  t958 = (0x8 * extract<7:0>(v10344))
  t959 = (0x9 * extract<7:0>(v10344))
  t960 = (0xa * extract<7:0>(v10344))
  t961 = (0xb * extract<7:0>(v10344))
  t962 = (0xc * extract<7:0>(v10344))
  t963 = (0xd * extract<7:0>(v10344))
  t964 = (0xe * extract<7:0>(v10344))
  t965 = (0xf * extract<7:0>(v10344))
  t966 = (0x10 * extract<7:0>(v10344))
  t967 = (0x11 * extract<7:0>(v10344))
  t968 = (0x12 * extract<7:0>(v10344))
  t969 = (0x13 * extract<7:0>(v10344))
  t970 = (0x14 * extract<7:0>(v10344))
  t971 = (0x15 * extract<7:0>(v10344))
  t972 = (0x16 * extract<7:0>(v10344))
  t973 = (0x17 * extract<7:0>(v10344))
  t974 = (0x18 * extract<7:0>(v10344))
  t975 = (0x19 * extract<7:0>(v10344))
  t976 = (0x1a * extract<7:0>(v10344))
  t977 = (0x1b * extract<7:0>(v10344))
  t978 = (0x1c * extract<7:0>(v10344))
  t979 = (0x1d * extract<7:0>(v10344))
  t980 = (0x1e * extract<7:0>(v10344))
  t981 = (0x1f * extract<7:0>(v10344))
  t982 = (0x20 * extract<7:0>(v10344))
  t983 = (0x21 * extract<7:0>(v10344))
  t984 = (0x22 * extract<7:0>(v10344))
  t985 = (0x23 * extract<7:0>(v10344))
  t986 = (0x24 * extract<7:0>(v10344))
  t987 = (0x25 * extract<7:0>(v10344))
  t988 = (0x26 * extract<7:0>(v10344))
  t989 = (0x27 * extract<7:0>(v10344))
  t990 = (0x28 * extract<7:0>(v10344))
  t991 = (0x29 * extract<7:0>(v10344))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141168d4f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f6f3d2: mov rbp, rsp
    rbp = v2770;

    // 0x140f6f3dc: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140f6f3e1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140f6f3fd: sub rdx, rdi
    rdx = t1;

    // 0x140f6f408: sub rdx, r15
    rdx = t2;

    // 0x140f6f415: add rcx, rdx
    rcx = t3;

    // 0x140f6f43b: mov rsi, rax
    rsi = v2886;

    // 0x140f6f454: mov r14, rax
    r14 = v2918;

    // 0x140f6f472: or r10, rsi
    r10 = v2939;

    // 0x140f6f479: imul rcx, r10
    rcx = v2847;

    // 0x140f6f47d: add r15, rdi
    r15 = t4;

    // 0x140f6f480: add r15, rcx
    r15 = t5;

    // 0x140f6f492: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140f6f4b2: imul rcx, rdx
    rcx = t6;

    // 0x140f6f4c0: mov rdi, rcx
    rdi = v3035;

    // 0x140f6f4c3: mov r8, rcx
    r8 = v3035;

    // 0x140f6f4c6: xor rdi, rdx
    rdi = t7;

    // 0x140f6f4c9: imul rdi, rdx
    rdi = t8;

    // 0x140f6f4cd: mov rcx, rdi
    rcx = v3052;

    // 0x140f6f4d0: shr rcx, 0x3c
    rcx = t9;

    // 0x140f6f4d4: mov rax, rdi
    rax = v3052;

    // 0x140f6f4d7: shr rax, 0x20
    rax = t10;

    // 0x140f6f4db: shr rax, cl
    rax = t11;

    // 0x140f6f4de: xor rax, rdi
    rax = t12;

    // 0x140f6f4e1: imul rax, rdx
    rax = t13;

    // 0x140f6f4ef: mov rdi, r8
    rdi = v3043;

    // 0x140f6f4f2: mov r9, r8
    r9 = v3043;

    // 0x140f6f4f5: xor rdi, rdx
    rdi = t14;

    // 0x140f6f4f8: imul rdi, rdx
    rdi = t15;

    // 0x140f6f4fc: mov rcx, rdi
    rcx = v3105;

    // 0x140f6f4ff: shr rcx, 0x3c
    rcx = t16;

    // 0x140f6f503: mov r8, rdi
    r8 = v3105;

    // 0x140f6f506: shr r8, 0x20
    r8 = t17;

    // 0x140f6f50a: shr r8, cl
    r8 = t18;

    // 0x140f6f50d: xor r8, rdi
    r8 = t19;

    // 0x140f6f510: imul r8, rdx
    r8 = t20;

    // 0x140f6f514: xor r8, rax
    r8 = t21;

    // 0x140f6f523: xor rcx, r8
    rcx = t22;

    // 0x140f6f52d: sete dl
    rdx = t23;

    // 0x140f6f530: mov esi, edx
    rsi = t24;

    // 0x140f6f53c: mov rdi, r9
    rdi = v3096;

    // 0x140f6f546: xor rdi, rdx
    rdi = t25;

    // 0x140f6f549: imul rdi, rdx
    rdi = t26;

    // 0x140f6f54d: mov rcx, rdi
    rcx = v3206;

    // 0x140f6f550: shr rcx, 0x3c
    rcx = t27;

    // 0x140f6f554: mov r8, rdi
    r8 = v3206;

    // 0x140f6f557: shr r8, 0x20
    r8 = t28;

    // 0x140f6f55b: shr r8, cl
    r8 = t29;

    // 0x140f6f55e: xor r8, rdi
    r8 = t30;

    // 0x140f6f561: imul r8, rdx
    r8 = t31;

    // 0x140f6f565: xor r8, rax
    r8 = t32;

    // 0x140f6f57b: xor rdx, r8
    rdx = t33;

    // 0x140f6f585: sete cl
    rcx = t34;

    // 0x140f6f588: and esi, ecx
    rsi = t35;

    // 0x140f6f597: mov rdi, r9
    rdi = v3096;

    // 0x140f6f59a: xor rdi, rdx
    rdi = t36;

    // 0x140f6f59d: imul rdi, rdx
    rdi = t37;

    // 0x140f6f5a1: mov rcx, rdi
    rcx = v3319;

    // 0x140f6f5a4: shr rcx, 0x3c
    rcx = t38;

    // 0x140f6f5a8: mov r8, rdi
    r8 = v3319;

    // 0x140f6f5ab: shr r8, 0x20
    r8 = t39;

    // 0x140f6f5af: shr r8, cl
    r8 = t40;

    // 0x140f6f5b2: xor r8, rdi
    r8 = t41;

    // 0x140f6f5b5: imul r8, rdx
    r8 = t42;

    // 0x140f6f5b9: xor r8, rax
    r8 = t43;

    // 0x140f6f5c8: xor rcx, r8
    rcx = t44;

    // 0x140f6f5d2: sete al
    rax = t45;

    // 0x140f6f5d9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140f6f5eb: mov rdi, rcx
    rdi = v3406;

    // 0x140f6f5ee: mov r11, rcx
    r11 = v3406;

    // 0x140f6f5f1: xor rdi, rdx
    rdi = t46;

    // 0x140f6f5f4: imul rdi, rdx
    rdi = t47;

    // 0x140f6f5f8: mov rcx, rdi
    rcx = v3421;

    // 0x140f6f5fb: shr rcx, 0x3c
    rcx = t48;

    // 0x140f6f5ff: mov rax, rdi
    rax = v3421;

    // 0x140f6f602: shr rax, 0x20
    rax = t49;

    // 0x140f6f606: shr rax, cl
    rax = t50;

    // 0x140f6f609: xor rax, rdi
    rax = t51;

    // 0x140f6f616: mov r8, r11
    r8 = v3412;

    // 0x140f6f619: xor r8, rdi
    r8 = t52;

    // 0x140f6f61c: imul r8, rdi
    r8 = t53;

    // 0x140f6f620: mov rcx, r8
    rcx = v3468;

    // 0x140f6f623: shr rcx, 0x3c
    rcx = t54;

    // 0x140f6f627: mov r9, r8
    r9 = v3468;

    // 0x140f6f62a: shr r9, 0x20
    r9 = t55;

    // 0x140f6f62e: shr r9, cl
    r9 = t56;

    // 0x140f6f631: imul rax, rdx
    rax = t57;

    // 0x140f6f635: xor r9, r8
    r9 = t58;

    // 0x140f6f638: imul r9, rdi
    r9 = t59;

    // 0x140f6f63c: xor r9, rax
    r9 = t60;

    // 0x140f6f63f: mov rsi, rax
    rsi = v3497;

    // 0x140f6f64e: xor rcx, r9
    rcx = t61;

    // 0x140f6f658: setne al
    rax = t62;

    // 0x140f6f670: mov rdi, r11
    rdi = v3412;

    // 0x140f6f673: xor rdi, rdx
    rdi = t63;

    // 0x140f6f676: imul rdi, rdx
    rdi = t64;

    // 0x140f6f67a: mov rcx, rdi
    rcx = v3583;

    // 0x140f6f67d: shr rcx, 0x3c
    rcx = t65;

    // 0x140f6f681: mov r8, rdi
    r8 = v3583;

    // 0x140f6f684: shr r8, 0x20
    r8 = t66;

    // 0x140f6f688: shr r8, cl
    r8 = t67;

    // 0x140f6f68b: xor r8, rdi
    r8 = t68;

    // 0x140f6f68e: imul r8, rdx
    r8 = t69;

    // 0x140f6f692: xor r8, rsi
    r8 = t70;

    // 0x140f6f6a8: xor rcx, r8
    rcx = t71;

    // 0x140f6f6b2: setne al
    rax = t72;

    // 0x140f6f6c3: mov rdi, r11
    rdi = v3412;

    // 0x140f6f6c6: xor rdi, r8
    rdi = t73;

    // 0x140f6f6c9: imul rdi, r8
    rdi = t74;

    // 0x140f6f6cd: mov rcx, rdi
    rcx = v3692;

    // 0x140f6f6d0: shr rcx, 0x3c
    rcx = t75;

    // 0x140f6f6d4: mov rdx, rdi
    rdx = v3692;

    // 0x140f6f6d7: shr rdx, 0x20
    rdx = t76;

    // 0x140f6f6db: shr rdx, cl
    rdx = t77;

    // 0x140f6f6de: xor rdx, rdi
    rdx = t78;

    // 0x140f6f6e1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140f6f6f3: mov r11, rax
    r11 = v3728;

    // 0x140f6f6f6: xor r11, r9
    r11 = t79;

    // 0x140f6f6f9: imul r11, r9
    r11 = t80;

    // 0x140f6f6fd: mov rcx, r11
    rcx = v3741;

    // 0x140f6f700: shr rcx, 0x3c
    rcx = t81;

    // 0x140f6f704: mov rdi, r11
    rdi = v3741;

    // 0x140f6f707: shr rdi, 0x20
    rdi = t82;

    // 0x140f6f70b: shr rdi, cl
    rdi = t83;

    // 0x140f6f70e: imul rdx, r8
    rdx = t84;

    // 0x140f6f712: xor rdi, r11
    rdi = t85;

    // 0x140f6f715: imul rdi, r9
    rdi = t86;

    // 0x140f6f723: mov r8, rax
    r8 = v3728;

    // 0x140f6f726: xor r8, r9
    r8 = t87;

    // 0x140f6f729: imul r8, r9
    r8 = t88;

    // 0x140f6f72d: mov rcx, r8
    rcx = v3796;

    // 0x140f6f730: shr rcx, 0x3c
    rcx = t89;

    // 0x140f6f734: mov r10, r8
    r10 = v3796;

    // 0x140f6f737: shr r10, 0x20
    r10 = t90;

    // 0x140f6f73b: shr r10, cl
    r10 = t91;

    // 0x140f6f73e: xor r10, r8
    r10 = t92;

    // 0x140f6f74b: mov rbx, rax
    rbx = v3728;

    // 0x140f6f74e: xor rbx, r11
    rbx = t93;

    // 0x140f6f751: imul rbx, r11
    rbx = t94;

    // 0x140f6f755: mov rcx, rbx
    rcx = v3843;

    // 0x140f6f758: shr rcx, 0x3c
    rcx = t95;

    // 0x140f6f75c: mov r8, rbx
    r8 = v3843;

    // 0x140f6f75f: shr r8, 0x20
    r8 = t96;

    // 0x140f6f763: shr r8, cl
    r8 = t97;

    // 0x140f6f766: imul r10, r9
    r10 = t98;

    // 0x140f6f76a: xor r8, rbx
    r8 = t99;

    // 0x140f6f76d: imul r8, r11
    r8 = t100;

    // 0x140f6f77b: mov r11, rax
    r11 = v3728;

    // 0x140f6f77e: xor r11, r9
    r11 = t101;

    // 0x140f6f781: imul r11, r9
    r11 = t102;

    // 0x140f6f785: mov rcx, r11
    rcx = v3898;

    // 0x140f6f788: shr rcx, 0x3c
    rcx = t103;

    // 0x140f6f78c: mov rbx, r11
    rbx = v3898;

    // 0x140f6f78f: shr rbx, 0x20
    rbx = t104;

    // 0x140f6f793: shr rbx, cl
    rbx = t105;

    // 0x140f6f796: xor rbx, r11
    rbx = t106;

    // 0x140f6f799: imul rbx, r9
    rbx = t107;

    // 0x140f6f79d: xor rdx, rsi
    rdx = t108;

    // 0x140f6f7a7: xor rdi, r10
    rdi = t109;

    // 0x140f6f7aa: xor r8, r10
    r8 = t110;

    // 0x140f6f7ad: xor rbx, r10
    rbx = t111;

    // 0x140f6f7bd: xor rcx, rbx
    rcx = t112;

    // 0x140f6f7c0: setne r9b
    r9 = t113;

    // 0x140f6f7d8: xor r9, r8
    r9 = t114;

    // 0x140f6f7db: setne r11b
    r11 = t115;

    // 0x140f6f7f3: xor r8, rdi
    r8 = t116;

    // 0x140f6f7f6: setne r11b
    r11 = t117;

    // 0x140f6f813: sete r10b
    r10 = t118;

    // 0x140f6f81e: setne sil
    rsi = t119;

    // 0x140f6f829: or r8, r9
    r8 = t120;

    // 0x140f6f82e: or r8, rcx
    r8 = t121;

    // 0x140f6f831: sete dl
    rdx = t122;

    // 0x140f6f834: mov r10, rdx
    r10 = v4135;

    // 0x140f6f841: mov rdi, rax
    rdi = v3728;

    // 0x140f6f844: xor rdi, rsi
    rdi = t123;

    // 0x140f6f847: imul rdi, rsi
    rdi = t124;

    // 0x140f6f84b: mov rcx, rdi
    rcx = v4150;

    // 0x140f6f84e: shr rcx, 0x3c
    rcx = t125;

    // 0x140f6f852: mov rdx, rdi
    rdx = v4150;

    // 0x140f6f855: shr rdx, 0x20
    rdx = t126;

    // 0x140f6f859: shr rdx, cl
    rdx = t127;

    // 0x140f6f85c: xor rdx, rdi
    rdx = t128;

    // 0x140f6f869: mov r8, rax
    r8 = v3728;

    // 0x140f6f86c: xor r8, rdi
    r8 = t129;

    // 0x140f6f86f: imul r8, rdi
    r8 = t130;

    // 0x140f6f873: mov rcx, r8
    rcx = v4197;

    // 0x140f6f876: shr rcx, 0x3c
    rcx = t131;

    // 0x140f6f87a: mov r9, r8
    r9 = v4197;

    // 0x140f6f87d: shr r9, 0x20
    r9 = t132;

    // 0x140f6f881: shr r9, cl
    r9 = t133;

    // 0x140f6f884: imul rdx, rsi
    rdx = t134;

    // 0x140f6f888: xor r9, r8
    r9 = t135;

    // 0x140f6f88b: imul r9, rdi
    r9 = t136;

    // 0x140f6f88f: mov rbx, r14
    rbx = v2920;

    // 0x140f6f8a0: xor r9, rdx
    r9 = t137;

    // 0x140f6f8a3: mov rsi, rdx
    rsi = v4226;

    // 0x140f6f8b3: sete r14b
    r14 = t138;

    // 0x140f6f8cc: mov rdi, rax
    rdi = v3728;

    // 0x140f6f8cf: xor rdi, rdx
    rdi = t139;

    // 0x140f6f8d2: imul rdi, rdx
    rdi = t140;

    // 0x140f6f8d6: mov rcx, rdi
    rcx = v4319;

    // 0x140f6f8d9: shr rcx, 0x3c
    rcx = t141;

    // 0x140f6f8dd: mov r8, rdi
    r8 = v4319;

    // 0x140f6f8e0: shr r8, 0x20
    r8 = t142;

    // 0x140f6f8e4: shr r8, cl
    r8 = t143;

    // 0x140f6f8e7: xor r8, rdi
    r8 = t144;

    // 0x140f6f8ea: imul r8, rdx
    r8 = t145;

    // 0x140f6f8f5: xor r8, rsi
    r8 = t146;

    // 0x140f6f905: sete r9b
    r9 = t147;

    // 0x140f6f917: xor rax, rdx
    rax = t148;

    // 0x140f6f91a: imul rax, rdx
    rax = t149;

    // 0x140f6f91e: mov rcx, rax
    rcx = v4402;

    // 0x140f6f921: shr rcx, 0x3c
    rcx = t150;

    // 0x140f6f925: mov r8, rax
    r8 = v4402;

    // 0x140f6f928: shr r8, 0x20
    r8 = t151;

    // 0x140f6f92c: shr r8, cl
    r8 = t152;

    // 0x140f6f92f: xor r8, rax
    r8 = t153;

    // 0x140f6f932: imul r8, rdx
    r8 = t154;

    // 0x140f6f936: xor r8, rsi
    r8 = t155;

    // 0x140f6f946: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f6f951: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140f6f969: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f6f981: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140f6f98d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140f6f999: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140f6f9a5: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140f6f9b4: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140f6f9d2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140f6f9e1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140f6fa09: sete dil
    rdi = t156;

    // 0x140f6fa1b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2886;

    // 0x140f6fa26: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3020;

    // 0x140f6fa2e: mov eax, edi
    rax = t157;

    // 0x140f6fa30: and al, r14b
    rax = t158;

    // 0x140f6fa33: and al, r9b
    rax = t159;

    // 0x140f6fa36: movzx eax, al
    rax = t160;

    // 0x140f6fa3b: mov rbx, rcx
    rbx = v4681;

    // 0x140f6fa46: mov rax, qword ptr [rbp - 0x18]
    rax = v3393;

    // 0x140f6fa55: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4101;

    // 0x140f6fa5c: or rcx, qword ptr [rbp - 0x50]
    rcx = t161;

    // 0x140f6fa60: or rcx, qword ptr [rbp - 0x58]
    rcx = t162;

    // 0x140f6fa64: or rcx, rdx
    rcx = v4775;

    // 0x140f6fa71: mov rax, rcx
    rax = v4782;

    // 0x140f6fa74: mul rdx
    rax = t163;
    rdx = t164;

    // 0x140f6fa77: mov rdi, rax
    rdi = v4793;

    // 0x140f6fa7a: mov r8, rdx
    r8 = v4794;

    // 0x140f6fa87: imul rax, rcx
    rax = t165;

    // 0x140f6fa8b: add r8, rax
    r8 = t166;

    // 0x140f6fa98: imul r9, rcx
    r9 = t167;

    // 0x140f6faa6: mov rax, rcx
    rax = v4782;

    // 0x140f6faa9: mul rdx
    rax = t168;
    rdx = t169;

    // 0x140f6faac: add rdx, r9
    rdx = t170;

    // 0x140f6fab9: add rax, rcx
    rax = t171;

    // 0x140f6fabc: mov rsi, rax
    rsi = v4841;

    // 0x140f6fad0: adc rax, rdx
    rax = t172;

    // 0x140f6fae4: add rax, rdi
    rax = t173;

    // 0x140f6fae7: mov rdi, rax
    rdi = v4885;

    // 0x140f6fafb: adc rax, r8
    rax = t174;

    // 0x140f6fb12: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x140f6fb16: sub rdx, rax
    rdx = t175;

    // 0x140f6fb23: add rcx, rdx
    rcx = t176;

    // 0x140f6fb26: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4948;

    // 0x140f6fb2b: add rax, qword ptr [rbp - 0x60]
    rax = t177;

    // 0x140f6fb2f: add rax, rcx
    rax = t178;

    // 0x140f6fb89: mov r11, qword ptr [rbp - 0x78]
    r11 = v4524;

    // 0x140f6fb90: mov rcx, r15
    rcx = v5060;

    // 0x140f6fbc4: imul rdx, r10
    rdx = v5091;

    // 0x140f6fbc8: mov rcx, qword ptr [rdx + rcx]
    rcx = t179;

    // 0x140f6fbd6: imul rdi, qword ptr [rbp - 0x100]
    rdi = t180;

    // 0x140f6fbde: mov edx, edi
    rdx = t181;

    // 0x140f6fbe0: and edx, 0x1ffffffc
    rdx = t182;

    // 0x140f6fbe6: lea eax, [rcx + rdi]
    rax = t183;

    // 0x140f6fbf6: and eax, r12d
    rax = t184;

    // 0x140f6fbf9: mov r8, rcx
    r8 = v5143;

    // 0x140f6fbfc: shr r8, 0x1d
    r8 = t185;

    // 0x140f6fc00: mov r14, rdi
    r14 = v5147;

    // 0x140f6fc03: shr r14, 0x1d
    r14 = t186;

    // 0x140f6fc07: mov ebx, r14d
    rbx = t187;

    // 0x140f6fc0a: and ebx, r12d
    rbx = t188;

    // 0x140f6fc11: seta sil
    rsi = t189;

    // 0x140f6fc15: add r8d, esi
    r8 = t190;

    // 0x140f6fc18: lea edx, [r8 + r14]
    rdx = t191;

    // 0x140f6fc1c: mov r9d, edx
    r9 = t191;

    // 0x140f6fc1f: shl rdx, 0x1d
    rdx = t192;

    // 0x140f6fc23: or rdx, rax
    rdx = t193;

    // 0x140f6fc26: and r9d, r12d
    r9 = t194;

    // 0x140f6fc29: shr rcx, 0x3a
    rcx = t195;

    // 0x140f6fc2d: mov rax, rdi
    rax = v5147;

    // 0x140f6fc30: shr rax, 0x3a
    rax = t196;

    // 0x140f6fc34: add cl, al
    rcx = t197;

    // 0x140f6fc39: seta bl
    rbx = t198;

    // 0x140f6fc43: sete r8b
    r8 = t199;

    // 0x140f6fc47: and sil, r8b
    rsi = t200;

    // 0x140f6fc4a: or sil, bl
    rsi = t201;

    // 0x140f6fc4d: add sil, cl
    rsi = t202;

    // 0x140f6fc50: movzx ecx, sil
    rcx = t203;

    // 0x140f6fc54: shl rcx, 0x3a
    rcx = t204;

    // 0x140f6fc62: and rdx, r9
    rdx = t205;

    // 0x140f6fc65: or rdx, rcx
    rdx = t206;

    // 0x140f6fc6f: sub rcx, rdx
    rcx = t207;

    // 0x140f6fc72: mov r8, r10
    r8 = v5137;

    // 0x140f6fc75: imul rcx, r10
    rcx = v5362;

    // 0x140f6fc79: mov r10d, dword ptr [rcx + rdx]
    r10 = t208;

    // 0x140f6fcae: imul rsi, r8
    rsi = v5398;

    // 0x140f6fcb2: mov r15, r8
    r15 = v5370;

    // 0x140f6fcbc: mov rcx, qword ptr [rsi + rdx]
    rcx = t179;

    // 0x140f6fcc0: mov esi, ecx
    rsi = t209;

    // 0x140f6fcc2: and esi, r12d
    rsi = t210;

    // 0x140f6fcc5: add edi, ecx
    rdi = t211;

    // 0x140f6fcc7: and edi, r12d
    rdi = t212;

    // 0x140f6fcca: mov r11, rcx
    r11 = v5452;

    // 0x140f6fccd: shr r11, 0x1d
    r11 = t213;

    // 0x140f6fcd1: mov ebx, r11d
    rbx = t214;

    // 0x140f6fcd4: and ebx, r12d
    rbx = t215;

    // 0x140f6fcdb: seta dl
    rdx = t216;

    // 0x140f6fcde: add r14d, edx
    r14 = t217;

    // 0x140f6fce1: add r11d, r14d
    r11 = t218;

    // 0x140f6fce4: mov esi, r11d
    rsi = t218;

    // 0x140f6fce7: and esi, r12d
    rsi = t219;

    // 0x140f6fcea: shl r11, 0x1d
    r11 = t220;

    // 0x140f6fcee: or r11, rdi
    r11 = t221;

    // 0x140f6fcf1: shr rcx, 0x3a
    rcx = t222;

    // 0x140f6fcf5: add cl, al
    rcx = t223;

    // 0x140f6fcf9: seta al
    rax = t224;

    // 0x140f6fd03: sete bl
    rbx = t225;

    // 0x140f6fd06: and dl, bl
    rdx = t226;

    // 0x140f6fd08: or dl, al
    rdx = t227;

    // 0x140f6fd0a: add dl, cl
    rdx = t228;

    // 0x140f6fd0c: and r11, r9
    r11 = t229;

    // 0x140f6fd0f: movzx eax, dl
    rax = t230;

    // 0x140f6fd12: shl rax, 0x3a
    rax = t231;

    // 0x140f6fd16: or r11, rax
    r11 = t232;

    // 0x140f6fd5c: and eax, r10d
    rax = t233;

    // 0x140f6fd5f: add eax, eax
    rax = t234;

    // 0x140f6fd61: lea r8d, [rsi + r10]
    r8 = t235;

    // 0x140f6fd6c: mov r9d, r8d
    r9 = t235;

    // 0x140f6fd6f: sub r8d, eax
    r8 = t236;

    // 0x140f6fdb6: mov eax, r10d
    rax = t208;

    // 0x140f6fdb9: shr eax, 0xc
    rax = t237;

    // 0x140f6fdbc: and r13d, eax
    r13 = t238;

    // 0x140f6fdc6: sub r12, r11
    r12 = t239;

    // 0x140f6fdc9: imul r12, r15
    r12 = v5908;

    // 0x140f6fdd6: and r9d, ebx
    r9 = t240;

    // 0x140f6fdd9: and r8d, ebx
    r8 = t241;

    // 0x140f6fddc: mov edi, r10d
    rdi = t208;

    // 0x140f6fddf: shr edi, 0xd
    rdi = t242;

    // 0x140f6fde8: add r14d, edi
    r14 = t243;

    // 0x140f6fdf1: seta sil
    rsi = t244;

    // 0x140f6fdfb: seta al
    rax = t245;

    // 0x140f6fdfe: add r14d, esi
    r14 = t246;

    // 0x140f6fe01: mov r9d, r14d
    r9 = t246;

    // 0x140f6fe04: and r9d, ebx
    r9 = t247;

    // 0x140f6fe07: sub r14d, r13d
    r14 = t248;

    // 0x140f6fe0a: sub r14d, eax
    r14 = t249;

    // 0x140f6fe0d: and ebx, r14d
    rbx = t250;

    // 0x140f6fe10: shl r14d, 0xd
    r14 = t251;

    // 0x140f6fe14: or r14d, r8d
    r14 = t252;

    // 0x140f6fe17: mov r8d, r10d
    r8 = t208;

    // 0x140f6fe1a: shr r10d, 0x19
    r10 = t253;

    // 0x140f6fe28: and edx, r10d
    rdx = t254;

    // 0x140f6fe2b: shr r8d, 0x1a
    r8 = t255;

    // 0x140f6fe3a: seta cl
    rcx = t256;

    // 0x140f6fe3d: add edi, esi
    rdi = t257;

    // 0x140f6fe45: sete dil
    rdi = t258;

    // 0x140f6fe49: and sil, dil
    rsi = t259;

    // 0x140f6fe4c: or sil, cl
    rsi = t260;

    // 0x140f6fe53: seta cl
    rcx = t261;

    // 0x140f6fe56: add r13d, eax
    r13 = t262;

    // 0x140f6fe59: neg r13d
    r13 = t263;

    // 0x140f6fe63: sete dil
    rdi = t264;

    // 0x140f6fe67: and al, dil
    rax = t265;

    // 0x140f6fe6a: or al, cl
    rax = t266;

    // 0x140f6fe6c: add al, dl
    rax = t267;

    // 0x140f6fe6e: add r10b, r8b
    r10 = t268;

    // 0x140f6fe71: add r10b, sil
    r10 = t269;

    // 0x140f6fe74: sub r10b, al
    r10 = t270;

    // 0x140f6fe77: movzx eax, r10b
    rax = t271;

    // 0x140f6fe7b: shl eax, 0x1a
    rax = t272;

    // 0x140f6fe7e: and r14d, 0x3ffffff
    r14 = t273;

    // 0x140f6fe85: or r14d, eax
    r14 = t274;

    // 0x140f6fe96: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x140f6fea4: mov r11, qword ptr [rbp - 0x78]
    r11 = v4524;

    // 0x140f6fea8: mov rax, r11
    rax = v6294;

    // 0x140f6febe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3393;

    // 0x140f6fec2: and edx, dword ptr [rbp - 0x30]
    rdx = t275;

    // 0x140f6fec5: imul rcx, rdx
    rcx = t276;

    // 0x140f6fec9: mov r10, rdx
    r10 = v6327;

    // 0x140f6fed6: mov rdx, r15
    rdx = v6342;

    // 0x140f6fed9: sub rdx, rcx
    rdx = t277;

    // 0x140f6fedc: add rcx, rdi
    rcx = t278;

    // 0x140f6fedf: mov rbx, qword ptr [rbp - 0x128]
    rbx = v5370;

    // 0x140f6fee6: imul rdx, rbx
    rdx = v6352;

    // 0x140f6ff1e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5416;

    // 0x140f6ff25: imul rcx, r10
    rcx = t279;

    // 0x140f6ff29: mov rdx, r15
    rdx = v6342;

    // 0x140f6ff2c: sub rdx, rcx
    rdx = t280;

    // 0x140f6ff2f: add rcx, rdi
    rcx = t281;

    // 0x140f6ff32: imul rdx, rbx
    rdx = v6449;

    // 0x140f6ff3b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5109;

    // 0x140f6ff42: imul rcx, r10
    rcx = t282;

    // 0x140f6ff4a: sub r15, rcx
    r15 = t283;

    // 0x140f6ff4d: mov r9, rcx
    r9 = v6498;

    // 0x140f6ff50: imul r15, rbx
    r15 = v6513;

    // 0x140f6ffbd: add r9, rdi
    r9 = t284;

    // 0x140f6ffc9: imul rsi, r10
    rsi = t285;

    // 0x140f6ffe0: sub rdi, rcx
    rdi = v6673;

    // 0x140f6ffe3: add rdi, rsi
    rdi = t286;

    // 0x140f6ffea: sub rax, rcx
    rax = v6697;

    // 0x140f6fff0: add r8, rcx
    r8 = v6713;

    // 0x140f6fff8: sub rax, rdi
    rax = v6705;

    // 0x140f6fffb: add r8, rdi
    r8 = v6721;

    // 0x140f70003: add r8, rax
    r8 = v6741;

    // 0x140f7000b: mov r9, qword ptr [rbp - 0x38]
    r9 = v4550;

    // 0x140f7000f: mov r10, r9
    r10 = v6763;

    // 0x140f70015: mov r12, r9
    r12 = v6763;

    // 0x140f70026: mov rax, rdi
    rax = v6790;

    // 0x140f70034: mov rsi, r14
    rsi = v6803;

    // 0x140f70042: add rsi, rbx
    rsi = v6816;

    // 0x140f70045: mov r11, rsi
    r11 = v6820;

    // 0x140f70048: add rsi, rax
    rsi = v6796;

    // 0x140f70065: mov r13, rsi
    r13 = v6830;

    // 0x140f7006b: add r13, r13
    r13 = v6858;

    // 0x140f7006e: add rsi, rax
    rsi = v6854;

    // 0x140f70071: mov rdx, rsi
    rdx = v6873;

    // 0x140f70074: sub rsi, r13
    rsi = v6873;

    // 0x140f700b1: mov rdi, rcx
    rdi = v6847;

    // 0x140f700c2: mov r9, qword ptr [rbp - 0x30]
    r9 = v6523;

    // 0x140f700c6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6628;

    // 0x140f70111: mov rdx, rdi
    rdx = v7129;

    // 0x140f7011e: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x140f70139: mov r11, qword ptr [rbp - 0x48]
    r11 = v2920;

    // 0x140f70141: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5416;

    // 0x140f7014c: sub rdi, rcx
    rdi = v7194;

    // 0x140f7014f: add rcx, rdx
    rcx = v7136;

    // 0x140f70152: mov r10, qword ptr [rbp - 0x20]
    r10 = v2886;

    // 0x140f7015a: add rdi, rcx
    rdi = v7210;

    // 0x140f70167: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3412;

    // 0x140f7016e: xor rdx, rax
    rdx = t287;

    // 0x140f70171: imul rdx, rax
    rdx = t288;

    // 0x140f70175: mov rcx, rdx
    rcx = v7243;

    // 0x140f70178: shr rcx, 0x3c
    rcx = t289;

    // 0x140f7017c: mov rsi, rdx
    rsi = v7243;

    // 0x140f7017f: shr rsi, 0x20
    rsi = t290;

    // 0x140f70183: shr rsi, cl
    rsi = t291;

    // 0x140f70186: xor rsi, rdx
    rsi = t292;

    // 0x140f70189: imul rsi, rax
    rsi = t293;

    // 0x140f7018d: xor rsi, qword ptr [rbp - 0x148]
    rsi = t294;

    // 0x140f701a2: add rax, rsi
    rax = t295;

    // 0x140f701a7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3650;

    // 0x140f701ae: or rcx, qword ptr [rbp - 0xa0]
    rcx = t296;

    // 0x140f701b5: sete dl
    rdx = t297;

    // 0x140f701c2: mov r12, qword ptr [rbp - 0x130]
    r12 = v3728;

    // 0x140f701c9: mov r9, r12
    r9 = v7331;

    // 0x140f701cc: xor r9, rsi
    r9 = t298;

    // 0x140f701cf: imul r9, rsi
    r9 = t299;

    // 0x140f701d3: mov rcx, r9
    rcx = v7342;

    // 0x140f701d6: shr rcx, 0x3c
    rcx = t300;

    // 0x140f701da: mov rbx, r9
    rbx = v7342;

    // 0x140f701dd: shr rbx, 0x20
    rbx = t301;

    // 0x140f701e1: shr rbx, cl
    rbx = t302;

    // 0x140f701f2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4088;

    // 0x140f701f9: and ecx, edx
    rcx = t303;

    // 0x140f701fb: xor rbx, r9
    rbx = t304;

    // 0x140f701fe: imul rbx, rsi
    rbx = t305;

    // 0x140f70202: xor rbx, qword ptr [rbp - 0x90]
    rbx = t306;

    // 0x140f7020d: imul rax, rcx
    rax = t307;

    // 0x140f70211: mov r13, rcx
    r13 = v7387;

    // 0x140f70214: mov rcx, r11
    rcx = v7175;

    // 0x140f70217: mov rdi, r14
    rdi = v7140;

    // 0x140f7022e: sub rcx, rax
    rcx = t308;

    // 0x140f70235: add rcx, rax
    rcx = v7423;

    // 0x140f70238: mov rax, rbx
    rax = v7405;

    // 0x140f7023b: sub rax, rcx
    rax = t309;

    // 0x140f70248: add rsi, rax
    rsi = t310;

    // 0x140f7024b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4254;

    // 0x140f70256: add rsi, rcx
    rsi = v7467;

    // 0x140f70268: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3096;

    // 0x140f7026f: xor r8, rax
    r8 = t311;

    // 0x140f70272: imul r8, rax
    r8 = t312;

    // 0x140f70276: mov rcx, r8
    rcx = v7529;

    // 0x140f70279: shr rcx, 0x3c
    rcx = t313;

    // 0x140f7027d: mov r9, r8
    r9 = v7529;

    // 0x140f70280: shr r9, 0x20
    r9 = t314;

    // 0x140f70284: shr r9, cl
    r9 = t315;

    // 0x140f70287: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6338;

    // 0x140f70292: xor r9, r8
    r9 = t316;

    // 0x140f70295: imul r9, rax
    r9 = t317;

    // 0x140f70299: xor r9, qword ptr [rbp - 0xc0]
    r9 = t318;

    // 0x140f702ae: sub r10, rsi
    r10 = t319;

    // 0x140f702bc: mov rcx, r9
    rcx = v7589;

    // 0x140f702bf: sub rcx, rsi
    rcx = t320;

    // 0x140f702c2: sub rcx, r10
    rcx = v7636;

    // 0x140f702cf: add r11, rcx
    r11 = t321;

    // 0x140f702d2: mov cl, byte ptr [rbp - 2]
    rcx = t322;

    // 0x140f702d5: and cl, byte ptr [rbp - 3]
    rcx = t323;

    // 0x140f702d8: and cl, byte ptr [rbp - 4]
    rcx = t324;

    // 0x140f702db: mov rax, rdi
    rax = v7431;

    // 0x140f702e0: mov r9, qword ptr [rbp - 0x40]
    r9 = v3020;

    // 0x140f702e7: movzx edi, cl
    rdi = t325;

    // 0x140f7030a: or rcx, rdi
    rcx = v7735;

    // 0x140f70317: imul r8, rcx
    r8 = v7749;

    // 0x140f70328: imul rax, r12
    rax = v7331;

    // 0x140f70333: mov rax, r12
    rax = v7331;

    // 0x140f70340: xor rax, r12
    rax = t326;

    // 0x140f70343: imul rax, r12
    rax = t327;

    // 0x140f70347: mov rcx, rax
    rcx = v7791;

    // 0x140f7034a: shr rcx, 0x3c
    rcx = t328;

    // 0x140f7034e: mov r8, rax
    r8 = v7791;

    // 0x140f70351: shr r8, 0x20
    r8 = t329;

    // 0x140f70355: shr r8, cl
    r8 = t330;

    // 0x140f70358: xor r8, rax
    r8 = t331;

    // 0x140f7035b: imul r8, r12
    r8 = t332;

    // 0x140f7035f: xor r8, qword ptr [rbp - 0xa8]
    r8 = t333;

    // 0x140f70372: add rbx, rsi
    rbx = v7501;

    // 0x140f70375: sub r8, rsi
    r8 = t334;

    // 0x140f70378: sub r8, r10
    r8 = v7863;

    // 0x140f7037b: sub r8, r11
    r8 = v7871;

    // 0x140f70388: sub rax, rbx
    rax = t335;

    // 0x140f7039a: sub r8, rax
    r8 = v7879;

    // 0x140f703a7: add rdx, r8
    rdx = t336;

    // 0x140f703aa: add rbx, qword ptr [rbp - 0x108]
    rbx = t337;

    // 0x140f703b1: add rbx, rax
    rbx = v7932;

    // 0x140f703bf: add rbx, rdx
    rbx = v7940;

    // 0x140f703d3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4472;

    // 0x140f703da: imul rax, rsi
    rax = t338;

    // 0x140f703de: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4602;

    // 0x140f703e5: sub rax, rcx
    rax = t339;

    // 0x140f703e8: imul rax, r13
    rax = t340;

    // 0x140f703ec: add rax, rcx
    rax = t341;

    // 0x140f703f9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2794;

    // 0x140f7040b: sub r11, rax
    r11 = t342;

    // 0x140f70418: add r11, rcx
    r11 = t343;

    // 0x140f7042a: imul rcx, rsi
    rcx = t344;

    // 0x140f7042e: sub rcx, rax
    rcx = t345;

    // 0x140f70431: sub rcx, r11
    rcx = v8070;

    // 0x140f70434: mov r9, r14
    r9 = v7495;

    // 0x140f7043b: sub rsi, rax
    rsi = t346;

    // 0x140f7043e: sub rsi, r11
    rsi = v8092;

    // 0x140f70441: sub rsi, rcx
    rsi = v8100;

    // 0x140f70444: mov rdx, rsi
    rdx = v8108;

    // 0x140f70447: mov r14, rsi
    r14 = v8108;

    // 0x140f7044a: mov r12, qword ptr [rbp - 0x20]
    r12 = v7617;

    // 0x140f7045f: sub rsi, rax
    rsi = t347;

    // 0x140f70462: sub rsi, r11
    rsi = v8135;

    // 0x140f70465: sub rsi, rcx
    rsi = v8143;

    // 0x140f70468: sub rsi, rdx
    rsi = v8151;

    // 0x140f70475: add r8, rsi
    r8 = t348;

    // 0x140f70478: add r11, rax
    r11 = v8004;

    // 0x140f7047b: add r11, rcx
    r11 = v8177;

    // 0x140f7047e: sub r14, rdx
    r14 = v8118;

    // 0x140f70481: add r11, rdx
    r11 = v8185;

    // 0x140f70484: mov r10, qword ptr [rbp - 0x18]
    r10 = v7560;

    // 0x140f7048c: sub r14, r8
    r14 = v8193;

    // 0x140f7048f: add r11, r8
    r11 = v8201;

    // 0x140f70492: or rdi, r15
    rdi = v7897;

    // 0x140f70499: add r11, r14
    r11 = v8223;

    // 0x140f7049c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4485;

    // 0x140f704a3: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4908;

    // 0x140f704ae: mov rax, qword ptr [rbp - 0x150]
    rax = v4885;

    // 0x140f704bf: add rdx, rsi
    rdx = v8254;

    // 0x140f704c2: add rdx, qword ptr [rbp - 0x158]
    rdx = v5003;

    // 0x140f704d0: mov rax, r13
    rax = v7427;

    // 0x140f704da: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4498;

    // 0x140f704e1: imul rax, rdx
    rax = t349;

    // 0x140f704ef: imul rcx, rax
    rcx = t350;

    // 0x140f704fd: imul r14, rax
    r14 = t351;

    // 0x140f70501: add rcx, rdx
    rcx = t352;

    // 0x140f70511: sub rax, rdx
    rax = t353;

    // 0x140f7051e: add rdx, rax
    rdx = t354;

    // 0x140f70521: add rdx, r14
    rdx = t355;

    // 0x140f70524: mov r15, qword ptr [rbp - 0x10]
    r15 = v7440;

    // 0x140f7052c: add rcx, rdx
    rcx = v8334;

    // 0x140f7052f: sub r14, rdx
    r14 = v8330;

    // 0x140f70532: mov rbx, r12
    rbx = v8120;

    // 0x140f70535: mov rax, r12
    rax = v8120;

    // 0x140f70538: or rax, r9
    rax = v8086;

    // 0x140f7053b: mov r8, r9
    r8 = v8086;

    // 0x140f7053e: or rax, rdi
    rax = v8231;

    // 0x140f70541: mov r12, rdi
    r12 = v8231;

    // 0x140f70544: mov r9, r10
    r9 = v8209;

    // 0x140f70547: or rax, r10
    rax = v8209;

    // 0x140f7054e: add r14, rcx
    r14 = v8383;

    // 0x140f70551: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4101;

    // 0x140f70558: or rcx, r15
    rcx = v8442;

    // 0x140f7055b: or rcx, qword ptr [rbp - 0x58]
    rcx = t356;

    // 0x140f7055f: or rcx, qword ptr [rbp - 0x50]
    rcx = t357;

    // 0x140f70563: or rcx, rax
    rcx = v8458;

    // 0x140f70570: imul rax, rcx
    rax = t358;

    // 0x140f7057e: add rcx, rax
    rcx = t359;

    // 0x140f70581: imul rcx, qword ptr [rbp - 0x60]
    rcx = t360;

    // 0x140f7058a: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4511;

    // 0x140f70591: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4864;

    // 0x140f7059c: mov rax, qword ptr [rbp - 0x168]
    rax = v4841;

    // 0x140f705aa: add rdx, rsi
    rdx = v8507;

    // 0x140f705ad: add rdx, qword ptr [rbp - 0x170]
    rdx = v5018;

    // 0x140f705bf: mov rax, qword ptr [rbp - 0x140]
    rax = v5714;

    // 0x140f705ea: mov rcx, r13
    rcx = v7427;

    // 0x140f705ed: or rcx, r15
    rcx = v8603;

    // 0x140f705f0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4550;

    // 0x140f705f4: mov r13, rsi
    r13 = v8612;

    // 0x140f705f7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7136;

    // 0x140f705fe: imul rcx, r13
    rcx = t361;

    // 0x140f70602: add rdi, rcx
    rdi = t362;

    // 0x140f70613: sub rsi, rdi
    rsi = t363;

    // 0x140f70616: mov r10, r8
    r10 = v8410;

    // 0x140f7061d: sub rax, rdi
    rax = t364;

    // 0x140f70620: sub rax, rsi
    rax = v8658;

    // 0x140f70623: mov r8, rsi
    r8 = v8654;

    // 0x140f7062f: sub rdx, rdi
    rdx = t365;

    // 0x140f70632: sub rdx, rsi
    rdx = v8684;

    // 0x140f70635: sub rdx, rax
    rdx = v8692;

    // 0x140f70642: add rsi, rdx
    rsi = t366;

    // 0x140f70645: lea rdx, [rdi + r8]
    rdx = v8630;

    // 0x140f70649: add r8, rcx
    r8 = v8626;

    // 0x140f7064c: sub r13, r8
    r13 = t367;

    // 0x140f7064f: add rdx, rax
    rdx = v8718;

    // 0x140f70652: sub r13, rax
    r13 = v8728;

    // 0x140f70659: add rdx, rsi
    rdx = v8736;

    // 0x140f7065c: sub r13, rsi
    r13 = v8744;

    // 0x140f70663: add r13, rdx
    r13 = v8756;

    // 0x140f70666: mov rdi, r10
    rdi = v8652;

    // 0x140f70669: mov rax, qword ptr [rbp - 0x100]
    rax = v3007;

    // 0x140f70690: add rdi, rax
    rdi = v8786;

    // 0x140f7069d: imul r10, rax
    r10 = t368;

    // 0x140f706ab: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3096;

    // 0x140f706b2: mov rax, r9
    rax = v8820;

    // 0x140f706b5: xor rax, r15
    rax = t369;

    // 0x140f706b8: imul rax, r15
    rax = t370;

    // 0x140f706bc: mov rcx, rax
    rcx = v8831;

    // 0x140f706bf: shr rcx, 0x3c
    rcx = t371;

    // 0x140f706c3: mov rdx, rax
    rdx = v8831;

    // 0x140f706c6: shr rdx, 0x20
    rdx = t372;

    // 0x140f706ca: shr rdx, cl
    rdx = t373;

    // 0x140f706cd: xor rdx, rax
    rdx = t374;

    // 0x140f706da: xor r9, rbx
    r9 = t375;

    // 0x140f706dd: imul r9, rbx
    r9 = t376;

    // 0x140f706e1: mov rcx, r9
    rcx = v8876;

    // 0x140f706e4: shr rcx, 0x3c
    rcx = t377;

    // 0x140f706e8: mov rax, r9
    rax = v8876;

    // 0x140f706eb: shr rax, 0x20
    rax = t378;

    // 0x140f706ef: shr rax, cl
    rax = t379;

    // 0x140f706f2: imul rdx, r15
    rdx = t380;

    // 0x140f706f6: xor rax, r9
    rax = t381;

    // 0x140f706f9: imul rax, rbx
    rax = t382;

    // 0x140f706fd: xor rax, rdx
    rax = t383;

    // 0x140f7070a: xor rcx, rax
    rcx = t384;

    // 0x140f70710: imul rsi, rcx
    rsi = t385;

    // 0x140f70714: add rsi, r10
    rsi = t386;

    // 0x140f70721: add rax, r8
    rax = v8955;

    // 0x140f70724: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7617;

    // 0x140f7072c: add rdi, rax
    rdi = v8804;

    // 0x140f7072f: sub r8, rax
    r8 = v8794;

    // 0x140f7073c: add rax, rsi
    rax = t387;

    // 0x140f7073f: add rax, r8
    rax = v8989;

    // 0x140f70742: mov r15, qword ptr [rbp - 0x18]
    r15 = v7560;

    // 0x140f7074a: add rdi, rax
    rdi = v8971;

    // 0x140f7074d: sub r8, rax
    r8 = v8979;

    // 0x140f70750: mov rdx, r12
    rdx = v8419;

    // 0x140f70757: add r8, rdi
    r8 = v9011;

    // 0x140f7075a: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v4022;

    // 0x140f70761: or r9, qword ptr [rbp - 0x1a8]
    r9 = t388;

    // 0x140f70768: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v2939;

    // 0x140f7076f: or r10, rcx
    r10 = v9050;

    // 0x140f70772: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3993;

    // 0x140f70779: or rax, r10
    rax = t389;

    // 0x140f7077c: or r9, rax
    r9 = t390;

    // 0x140f7077f: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3273;

    // 0x140f70786: or rax, qword ptr [rbp - 0x1d8]
    rax = t391;

    // 0x140f7078d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7713;

    // 0x140f70797: or rax, qword ptr [rbp - 0x1c8]
    rax = t392;

    // 0x140f707a8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7963;

    // 0x140f707af: lea rax, [rax + rcx + 0x96404]
    rax = t393;

    // 0x140f707bb: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x140f707cb: mov rax, qword ptr [rbp - 0xb8]
    rax = v8284;

    // 0x140f707d7: mov rax, qword ptr [rbp - 0xc8]
    rax = v8260;

    // 0x140f707e8: mov rax, qword ptr [rbp - 0x60]
    rax = v8488;

    // 0x140f707f1: mov rax, qword ptr [rbp - 0x50]
    rax = v8537;

    // 0x140f707fa: mov rax, qword ptr [rbp - 0x58]
    rax = v8513;

    // 0x140f70803: mov rax, qword ptr [rbp - 0x98]
    rax = v7765;

    // 0x140f70822: setne al
    rax = t394;

    // 0x140f70825: or al, byte ptr [rbp - 1]
    rax = t395;

    // 0x140f70828: movzx eax, al
    rax = t396;

    // 0x140f7082b: and eax, r9d
    rax = t397;

    // 0x140f7082e: mov rcx, rdx
    rcx = v9027;

    // 0x140f70831: or rax, rdx
    rax = v9266;

    // 0x140f7083e: imul rdx, rax
    rdx = t398;

    // 0x140f7084c: add rax, rdx
    rax = t399;

    // 0x140f7084f: imul rax, qword ptr [rbp - 0x190]
    rax = t400;

    // 0x140f7085f: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4576;

    // 0x140f70866: mov rax, rsi
    rax = v9313;

    // 0x140f70869: and rax, 0xffffffffffffff00
    rax = t401;

    // 0x140f70873: or rdx, rax
    rdx = t402;

    // 0x140f70876: or r10, rbx
    r10 = v9052;

    // 0x140f70879: sub rsi, rdx
    rsi = t403;

    // 0x140f7087c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4254;

    // 0x140f70883: or r10, rbx
    r10 = v9333;

    // 0x140f70886: mov rax, rcx
    rax = v9273;

    // 0x140f70889: mov rdi, rcx
    rdi = v9273;

    // 0x140f7088c: or rax, r10
    rax = v9350;

    // 0x140f7088f: or rax, r15
    rax = v9361;

    // 0x140f70892: imul rax, rsi
    rax = v9340;

    // 0x140f70896: add rax, rdx
    rax = t404;

    // 0x140f708ab: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v4589;

    // 0x140f708b2: mov rsi, r11
    rsi = v9400;

    // 0x140f708c5: mov rax, r9
    rax = v9408;

    // 0x140f708d6: add rax, rsi
    rax = v9404;

    // 0x140f708d9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4524;

    // 0x140f708dd: sub rsi, r11
    rsi = v9434;

    // 0x140f708f5: add rdx, r8
    rdx = v9450;

    // 0x140f708f8: add r11, r8
    r11 = v9414;

    // 0x140f708ff: add rax, rdx
    rax = v9478;

    // 0x140f70902: sub r11, rdx
    r11 = v9470;

    // 0x140f70910: add r11, rax
    r11 = v9482;

    // 0x140f7091b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3412;

    // 0x140f70922: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8023;

    // 0x140f70929: sub rdx, r8
    rdx = t405;

    // 0x140f70936: add rax, rdx
    rax = t406;

    // 0x140f70939: mov rsi, r10
    rsi = v9350;

    // 0x140f7093c: or rsi, r15
    rsi = v9554;

    // 0x140f7093f: imul rsi, rax
    rsi = v9546;

    // 0x140f7094d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x140f70957: sub rax, rsi
    rax = t407;

    // 0x140f70964: add rdx, rax
    rdx = t408;

    // 0x140f70967: add rsi, r8
    rsi = t409;

    // 0x140f70974: add rsi, rax
    rsi = t410;

    // 0x140f7097b: add rsi, rdx
    rsi = v9614;

    // 0x140f7099d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7427;

    // 0x140f709a4: imul rax, r10
    rax = t411;

    // 0x140f709b2: imul rsi, r10
    rsi = t412;

    // 0x140f709b6: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4615;

    // 0x140f709bd: imul r10, rcx
    r10 = t413;

    // 0x140f709cb: imul r8, r10
    r8 = t414;

    // 0x140f709d9: imul r9, r10
    r9 = t415;

    // 0x140f709ea: mov rdx, r9
    rdx = v9682;

    // 0x140f709ed: sub rdx, rcx
    rdx = t416;

    // 0x140f709f0: add r10, rdx
    r10 = t417;

    // 0x140f709f3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7440;

    // 0x140f70a05: imul rdx, rcx
    rdx = t418;

    // 0x140f70a09: sub r9, r10
    r9 = v9682;

    // 0x140f70a0c: add rdx, r9
    rdx = t419;

    // 0x140f70a0f: mov r15, rbx
    r15 = v9348;

    // 0x140f70a16: sub r9, rdx
    r9 = v9726;

    // 0x140f70a19: mov r11, r9
    r11 = v9748;

    // 0x140f70a1c: mov r13, qword ptr [rbp - 0x20]
    r13 = v7617;

    // 0x140f70a24: mov rbx, r9
    rbx = v9748;

    // 0x140f70a27: sub rbx, rcx
    rbx = t420;

    // 0x140f70a2a: sub rbx, r11
    rbx = v9766;

    // 0x140f70a37: add r14, rbx
    r14 = t421;

    // 0x140f70a3a: mov r12, qword ptr [rbp - 0x18]
    r12 = v7560;

    // 0x140f70a42: sub r9, r11
    r9 = v9748;

    // 0x140f70a45: sub r9, r14
    r9 = v9798;

    // 0x140f70a50: add r8, rcx
    r8 = t422;

    // 0x140f70a53: add r8, r10
    r8 = v9818;

    // 0x140f70a56: add r8, rdx
    r8 = v9826;

    // 0x140f70a59: add r8, r11
    r8 = v9834;

    // 0x140f70a5c: add r8, r14
    r8 = v9842;

    // 0x140f70a5f: add r8, r9
    r8 = v9850;

    // 0x140f70a62: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x140f70a70: mov r8, qword ptr [rbp - 0x30]
    r8 = v7283;

    // 0x140f70a74: mov r9, qword ptr [rbp - 0x28]
    r9 = v7405;

    // 0x140f70a78: sub r9, r8
    r9 = t423;

    // 0x140f70a85: add rdx, r9
    rdx = t424;

    // 0x140f70a8c: mov r14, r15
    r14 = v9742;

    // 0x140f70a8f: add rdx, r8
    rdx = v9879;

    // 0x140f70a9c: sub r8, rdx
    r8 = t425;

    // 0x140f70aa3: mov r9, qword ptr [rbp - 0x48]
    r9 = v7589;

    // 0x140f70aa7: sub r9, rdx
    r9 = t426;

    // 0x140f70aaa: sub r9, r8
    r9 = v9931;

    // 0x140f70aad: mov r10, r9
    r10 = v9939;

    // 0x140f70aba: add r9, r10
    r9 = t427;

    // 0x140f70acf: sub rbx, r10
    rbx = v9965;

    // 0x140f70ad2: sub rbx, rdx
    rbx = t428;

    // 0x140f70ad5: mov r15, qword ptr [rbp - 0x40]
    r15 = v7831;

    // 0x140f70ad9: sub r15, rdx
    r15 = t429;

    // 0x140f70adc: sub r15, r8
    r15 = v9985;

    // 0x140f70adf: sub r15, r9
    r15 = v9993;

    // 0x140f70ae2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7897;

    // 0x140f70aed: sub r15, rbx
    r15 = v10001;

    // 0x140f70afa: add r8, r15
    r8 = t430;

    // 0x140f70afd: add rdx, qword ptr [rbp - 0x108]
    rdx = t431;

    // 0x140f70b04: add rdx, r10
    rdx = v10033;

    // 0x140f70b07: add rdx, rbx
    rdx = v10041;

    // 0x140f70b14: add r9, rdx
    r9 = t432;

    // 0x140f70b17: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v7695;

    // 0x140f70b22: add r9, r8
    r9 = v10059;

    // 0x140f70b2c: mov r15, rcx
    r15 = v9866;

    // 0x140f70b39: add rdx, rsi
    rdx = t433;

    // 0x140f70b40: sub rsi, rdx
    rsi = v9664;

    // 0x140f70b4d: lea r9, [rsi + r8]
    r9 = t434;

    // 0x140f70b55: sub rsi, r9
    rsi = v10108;

    // 0x140f70b62: add rcx, rsi
    rcx = t435;

    // 0x140f70b69: sub rsi, rcx
    rsi = v10124;

    // 0x140f70b6c: add r8, rsi
    r8 = t436;

    // 0x140f70b73: sub rsi, r8
    rsi = v10146;

    // 0x140f70b80: add r10, rsi
    r10 = t437;

    // 0x140f70b87: sub rsi, r10
    rsi = v10166;

    // 0x140f70b94: add r11, rsi
    r11 = t438;

    // 0x140f70b9b: add rax, qword ptr [rbp - 0x70]
    rax = t439;

    // 0x140f70b9f: add rax, rdx
    rax = v10210;

    // 0x140f70ba2: add rax, r9
    rax = v10218;

    // 0x140f70ba5: add rax, rcx
    rax = v10226;

    // 0x140f70ba8: add rax, r8
    rax = v10234;

    // 0x140f70bab: add rax, r10
    rax = v10242;

    // 0x140f70bae: add rax, r11
    rax = v10250;

    // 0x140f70bbb: add rdx, rax
    rdx = t440;

    // 0x140f70bbe: add rdx, qword ptr [rbp - 0x38]
    rdx = t441;

    // 0x140f70bc2: mov r12, r15
    r12 = v10092;

    // 0x140f70bcc: pop rbp
    rbp = v2057;

    // 0x14047557d: mov rsp, r12
    rsp = v10284;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8242;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8434;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9178;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9217;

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
    rax = v8776;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9033;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9298;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9379;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9513;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9626;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9858;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047558d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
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
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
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
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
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
    *(uint8_t*)0x7fff001fef67 = t498;
    *(uint8_t*)0x7fff001fef66 = t499;
    *(uint8_t*)0x7fff001fef65 = t500;
    *(uint8_t*)0x7fff001fef64 = t501;
    *(uint8_t*)0x7fff001fef63 = t502;
    *(uint8_t*)0x7fff001fef62 = t503;
    *(uint8_t*)0x7fff001fef61 = t504;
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
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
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
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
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

    // 0x140428ea8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141168d60: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141168d71: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f6f3d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f6f400: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140f6f404: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t533;
    *(uint8_t*)0x7fff001fedd6 = t534;
    *(uint8_t*)0x7fff001fedd5 = t535;
    *(uint8_t*)0x7fff001fedd4 = t536;
    *(uint8_t*)0x7fff001fedd3 = t537;
    *(uint8_t*)0x7fff001fedd2 = t538;
    *(uint8_t*)0x7fff001fedd1 = t539;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x140f6f422: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb4e0652d884272c1;

    // 0x140f6f425: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140f6f435: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb4e0652d884272c2;

    // 0x140f6f43e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x140f6f44e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1640e0dbbdafe4a;

    // 0x140f6f464: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf1640e0dbbdafe49;

    // 0x140f6f46b: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v2939;

    // 0x140f6f475: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2952;

    // 0x140f6f48f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7a645f33813c208a;

    // 0x140f6f49a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t540;
    *(uint8_t*)0x7fff001fed36 = t541;
    *(uint8_t*)0x7fff001fed35 = t542;
    *(uint8_t*)0x7fff001fed34 = t543;
    *(uint8_t*)0x7fff001fed33 = t544;
    *(uint8_t*)0x7fff001fed32 = t545;
    *(uint8_t*)0x7fff001fed31 = t546;
    *(uint64_t*)0x7fff001fed30 = v3007;

    // 0x140f6f4a4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3020;

    // 0x140f6f526: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t547;
    *(uint8_t*)0x7fff001fec5e = t548;
    *(uint8_t*)0x7fff001fec5d = t549;
    *(uint8_t*)0x7fff001fec5c = t550;
    *(uint8_t*)0x7fff001fec5b = t551;
    *(uint8_t*)0x7fff001fec5a = t552;
    *(uint8_t*)0x7fff001fec59 = t553;
    *(uint64_t*)0x7fff001fec58 = v3161;

    // 0x140f6f530: mov esi, edx
    *(bytes<0>*)<sym> = t554;

    // 0x140f6f53f: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t555;
    *(uint8_t*)0x7fff001fed46 = t556;
    *(uint8_t*)0x7fff001fed45 = t557;
    *(uint8_t*)0x7fff001fed44 = t558;
    *(uint8_t*)0x7fff001fed43 = t559;
    *(uint8_t*)0x7fff001fed42 = t560;
    *(uint8_t*)0x7fff001fed41 = t561;
    *(uint64_t*)0x7fff001fed40 = v3096;

    // 0x140f6f568: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t562;
    *(uint8_t*)0x7fff001fed76 = t563;
    *(uint8_t*)0x7fff001fed75 = t564;
    *(uint8_t*)0x7fff001fed74 = t565;
    *(uint8_t*)0x7fff001fed73 = t566;
    *(uint8_t*)0x7fff001fed72 = t567;
    *(uint8_t*)0x7fff001fed71 = t568;
    *(uint64_t*)0x7fff001fed70 = v3088;

    // 0x140f6f57e: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t569;
    *(uint8_t*)0x7fff001fec66 = t570;
    *(uint8_t*)0x7fff001fec65 = t571;
    *(uint8_t*)0x7fff001fec64 = t572;
    *(uint8_t*)0x7fff001fec63 = t573;
    *(uint8_t*)0x7fff001fec62 = t574;
    *(uint8_t*)0x7fff001fec61 = t575;
    *(uint64_t*)0x7fff001fec60 = v3273;

    // 0x140f6f588: and esi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140f6f58a: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint32_t*)0x7fff001fee00 = v3293;

    // 0x140f6f5cb: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t580;
    *(uint8_t*)0x7fff001fec6e = t581;
    *(uint8_t*)0x7fff001fec6d = t582;
    *(uint8_t*)0x7fff001fec6c = t583;
    *(uint8_t*)0x7fff001fec6b = t584;
    *(uint8_t*)0x7fff001fec6a = t585;
    *(uint8_t*)0x7fff001fec69 = t586;
    *(uint64_t*)0x7fff001fec68 = v3375;

    // 0x140f6f5d5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3393;

    // 0x140f6f651: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t587;
    *(uint8_t*)0x7fff001fed96 = t588;
    *(uint8_t*)0x7fff001fed95 = t589;
    *(uint8_t*)0x7fff001fed94 = t590;
    *(uint8_t*)0x7fff001fed93 = t591;
    *(uint8_t*)0x7fff001fed92 = t592;
    *(uint8_t*)0x7fff001fed91 = t593;
    *(uint64_t*)0x7fff001fed90 = v3530;

    // 0x140f6f65b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3548;

    // 0x140f6f669: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t594;
    *(uint8_t*)0x7fff001fed26 = t595;
    *(uint8_t*)0x7fff001fed25 = t596;
    *(uint8_t*)0x7fff001fed24 = t597;
    *(uint8_t*)0x7fff001fed23 = t598;
    *(uint8_t*)0x7fff001fed22 = t599;
    *(uint8_t*)0x7fff001fed21 = t600;
    *(uint64_t*)0x7fff001fed20 = v3412;

    // 0x140f6f695: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t601;
    *(uint8_t*)0x7fff001fecee = t602;
    *(uint8_t*)0x7fff001feced = t603;
    *(uint8_t*)0x7fff001fecec = t604;
    *(uint8_t*)0x7fff001feceb = t605;
    *(uint8_t*)0x7fff001fecea = t606;
    *(uint8_t*)0x7fff001fece9 = t607;
    *(uint64_t*)0x7fff001fece8 = v3519;

    // 0x140f6f6ab: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t608;
    *(uint8_t*)0x7fff001fed9e = t609;
    *(uint8_t*)0x7fff001fed9d = t610;
    *(uint8_t*)0x7fff001fed9c = t611;
    *(uint8_t*)0x7fff001fed9b = t612;
    *(uint8_t*)0x7fff001fed9a = t613;
    *(uint8_t*)0x7fff001fed99 = t614;
    *(uint64_t*)0x7fff001fed98 = v3650;

    // 0x140f6f6b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3668;

    // 0x140f6f7a0: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t615;
    *(uint8_t*)0x7fff001feda6 = t616;
    *(uint8_t*)0x7fff001feda5 = t617;
    *(uint8_t*)0x7fff001feda4 = t618;
    *(uint8_t*)0x7fff001feda3 = t619;
    *(uint8_t*)0x7fff001feda2 = t620;
    *(uint8_t*)0x7fff001feda1 = t621;
    *(uint64_t*)0x7fff001feda0 = v3872;

    // 0x140f6f7c4: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3993;

    // 0x140f6f7df: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4022;

    // 0x140f6f7fa: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4051;

    // 0x140f6f810: cmp rdx, rdi
    *(bytes<0>*)<sym> = t622;

    // 0x140f6f817: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4088;

    // 0x140f6f822: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4101;

    // 0x140f6f892: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2920;

    // 0x140f6f899: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4254;

    // 0x140f6f8b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x140f6f8b7: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t624;
    *(uint8_t*)0x7fff001fee2d = t624;

    // 0x140f6f8c5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t625;
    *(uint8_t*)0x7fff001fed06 = t626;
    *(uint8_t*)0x7fff001fed05 = t627;
    *(uint8_t*)0x7fff001fed04 = t628;
    *(uint8_t*)0x7fff001fed03 = t629;
    *(uint8_t*)0x7fff001fed02 = t630;
    *(uint8_t*)0x7fff001fed01 = t631;
    *(uint64_t*)0x7fff001fed00 = v3728;

    // 0x140f6f8ee: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t632;
    *(uint8_t*)0x7fff001fed8e = t633;
    *(uint8_t*)0x7fff001fed8d = t634;
    *(uint8_t*)0x7fff001fed8c = t635;
    *(uint8_t*)0x7fff001fed8b = t636;
    *(uint8_t*)0x7fff001fed8a = t637;
    *(uint8_t*)0x7fff001fed89 = t638;
    *(uint64_t*)0x7fff001fed88 = v4279;

    // 0x140f6f902: cmp r8, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x140f6f909: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t640;
    *(uint8_t*)0x7fff001fee2e = t640;

    // 0x140f6f943: cmp r8, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x140f6f94a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb3;
    *(uint8_t*)0x7fff001fed2e = 0x32;
    *(uint8_t*)0x7fff001fed2d = 0xdf;
    *(uint8_t*)0x7fff001fed2c = 0xef;
    *(uint8_t*)0x7fff001fed2b = 0x18;
    *(uint8_t*)0x7fff001fed2a = 0xd4;
    *(uint8_t*)0x7fff001fed29 = 0xb5;
    *(uint64_t*)0x7fff001fed28 = v4459;

    // 0x140f6f956: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t642;
    *(uint8_t*)0x7fff001fed7e = t643;
    *(uint8_t*)0x7fff001fed7d = t644;
    *(uint8_t*)0x7fff001fed7c = t645;
    *(uint8_t*)0x7fff001fed7b = t646;
    *(uint8_t*)0x7fff001fed7a = t647;
    *(uint8_t*)0x7fff001fed79 = t648;
    *(uint64_t*)0x7fff001fed78 = v4472;

    // 0x140f6f962: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4485;

    // 0x140f6f96e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t649;
    *(uint8_t*)0x7fff001fecb6 = t650;
    *(uint8_t*)0x7fff001fecb5 = t651;
    *(uint8_t*)0x7fff001fecb4 = t652;
    *(uint8_t*)0x7fff001fecb3 = t653;
    *(uint8_t*)0x7fff001fecb2 = t654;
    *(uint8_t*)0x7fff001fecb1 = t655;
    *(uint64_t*)0x7fff001fecb0 = v4498;

    // 0x140f6f97a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4511;

    // 0x140f6f989: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v4524;

    // 0x140f6f995: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4537;

    // 0x140f6f9a1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4550;

    // 0x140f6f9ad: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t656;
    *(uint8_t*)0x7fff001feca6 = t657;
    *(uint8_t*)0x7fff001feca5 = t658;
    *(uint8_t*)0x7fff001feca4 = t659;
    *(uint8_t*)0x7fff001feca3 = t660;
    *(uint8_t*)0x7fff001feca2 = t661;
    *(uint8_t*)0x7fff001feca1 = t662;
    *(uint64_t*)0x7fff001feca0 = v4563;

    // 0x140f6f9bc: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t663;
    *(uint8_t*)0x7fff001fec9e = t664;
    *(uint8_t*)0x7fff001fec9d = t665;
    *(uint8_t*)0x7fff001fec9c = t666;
    *(uint8_t*)0x7fff001fec9b = t667;
    *(uint8_t*)0x7fff001fec9a = t668;
    *(uint8_t*)0x7fff001fec99 = t669;
    *(uint64_t*)0x7fff001fec98 = v4576;

    // 0x140f6f9cb: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4589;

    // 0x140f6f9da: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t670;
    *(uint8_t*)0x7fff001fed86 = t671;
    *(uint8_t*)0x7fff001fed85 = t672;
    *(uint8_t*)0x7fff001fed84 = t673;
    *(uint8_t*)0x7fff001fed83 = t674;
    *(uint8_t*)0x7fff001fed82 = t675;
    *(uint8_t*)0x7fff001fed81 = t676;
    *(uint64_t*)0x7fff001fed80 = v4602;

    // 0x140f6f9e9: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t677;
    *(uint8_t*)0x7fff001fec76 = t678;
    *(uint8_t*)0x7fff001fec75 = t679;
    *(uint8_t*)0x7fff001fec74 = t680;
    *(uint8_t*)0x7fff001fec73 = t681;
    *(uint8_t*)0x7fff001fec72 = t682;
    *(uint8_t*)0x7fff001fec71 = t683;
    *(uint64_t*)0x7fff001fec70 = v4615;

    // 0x140f6fa04: mov word ptr [rcx + r15], dx
    *(uint8_t*)0x7fff001fed11 = t662;
    *(uint16_t*)0x7fff001fed10 = t684;

    // 0x140f6fa0d: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t685;
    *(uint8_t*)0x7fff001fee2c = t685;

    // 0x140f6fa2e: mov eax, edi
    *(bytes<0>*)<sym> = t686;

    // 0x140f6fa36: movzx eax, al
    *(bytes<0>*)<sym> = t687;
    *(bytes<0>*)<sym> = t688;

    // 0x140f6fabf: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t689;
    *(uint8_t*)0x7fff001fecce = t690;
    *(uint8_t*)0x7fff001feccd = t691;
    *(uint8_t*)0x7fff001feccc = t692;
    *(uint8_t*)0x7fff001feccb = t693;
    *(uint8_t*)0x7fff001fecca = t694;
    *(uint8_t*)0x7fff001fecc9 = t695;
    *(uint64_t*)0x7fff001fecc8 = v4841;

    // 0x140f6fad3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t696;
    *(uint8_t*)0x7fff001fecbe = t697;
    *(uint8_t*)0x7fff001fecbd = t698;
    *(uint8_t*)0x7fff001fecbc = t699;
    *(uint8_t*)0x7fff001fecbb = t700;
    *(uint8_t*)0x7fff001fecba = t701;
    *(uint8_t*)0x7fff001fecb9 = t702;
    *(uint64_t*)0x7fff001fecb8 = v4864;

    // 0x140f6faea: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t703;
    *(uint8_t*)0x7fff001fece6 = t704;
    *(uint8_t*)0x7fff001fece5 = t705;
    *(uint8_t*)0x7fff001fece4 = t706;
    *(uint8_t*)0x7fff001fece3 = t707;
    *(uint8_t*)0x7fff001fece2 = t708;
    *(uint8_t*)0x7fff001fece1 = t709;
    *(uint64_t*)0x7fff001fece0 = v4885;

    // 0x140f6fafe: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t710;
    *(uint8_t*)0x7fff001fecd6 = t711;
    *(uint8_t*)0x7fff001fecd5 = t712;
    *(uint8_t*)0x7fff001fecd4 = t713;
    *(uint8_t*)0x7fff001fecd3 = t714;
    *(uint8_t*)0x7fff001fecd2 = t715;
    *(uint8_t*)0x7fff001fecd1 = t716;
    *(uint64_t*)0x7fff001fecd0 = v4908;

    // 0x140f6fb3b: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0xd3;

    // 0x140f6fb4f: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5003;

    // 0x140f6fb5a: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5018;

    // 0x140f6fb78: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7a645f33813c2089;

    // 0x140f6fb93: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5060;

    // 0x140f6fbb7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x140f6fbde: mov edx, edi
    *(bytes<0>*)<sym> = t717;

    // 0x140f6fbe0: and edx, 0x1ffffffc
    *(bytes<0>*)<sym> = t718;

    // 0x140f6fbe6: lea eax, [rcx + rdi]
    *(bytes<0>*)<sym> = t719;

    // 0x140f6fbe9: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140f6fbf6: and eax, r12d
    *(bytes<0>*)<sym> = t720;

    // 0x140f6fc07: mov ebx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x140f6fc0a: and ebx, r12d
    *(bytes<0>*)<sym> = t722;

    // 0x140f6fc0f: cmp edx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x140f6fc15: add r8d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x140f6fc18: lea edx, [r8 + r14]
    *(bytes<0>*)<sym> = t725;

    // 0x140f6fc26: and r9d, r12d
    *(bytes<0>*)<sym> = t726;

    // 0x140f6fc36: cmp ebx, r9d
    *(bytes<0>*)<sym> = t727;

    // 0x140f6fc3c: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t728;

    // 0x140f6fc50: movzx ecx, sil
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x140f6fc79: mov r10d, dword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t731;

    // 0x140f6fcaa: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5416;

    // 0x140f6fcb5: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5370;

    // 0x140f6fcc0: mov esi, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x140f6fcc2: and esi, r12d
    *(bytes<0>*)<sym> = t733;

    // 0x140f6fcc5: add edi, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x140f6fcc7: and edi, r12d
    *(bytes<0>*)<sym> = t735;

    // 0x140f6fcd1: mov ebx, r11d
    *(bytes<0>*)<sym> = t736;

    // 0x140f6fcd4: and ebx, r12d
    *(bytes<0>*)<sym> = t737;

    // 0x140f6fcd9: cmp esi, edi
    *(bytes<0>*)<sym> = t738;

    // 0x140f6fcde: add r14d, edx
    *(bytes<0>*)<sym> = t739;

    // 0x140f6fce1: add r11d, r14d
    *(bytes<0>*)<sym> = t740;

    // 0x140f6fce7: and esi, r12d
    *(bytes<0>*)<sym> = t741;

    // 0x140f6fcf7: cmp ebx, esi
    *(bytes<0>*)<sym> = t742;

    // 0x140f6fcfc: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t743;

    // 0x140f6fd0f: movzx eax, dl
    *(bytes<0>*)<sym> = t744;
    *(bytes<0>*)<sym> = t745;

    // 0x140f6fd19: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x3a;
    *(uint8_t*)0x7fff001fedce = 0x14;
    *(uint8_t*)0x7fff001fedcd = 0xf8;
    *(uint8_t*)0x7fff001fedcc = 0x2b;
    *(uint8_t*)0x7fff001fedcb = 0x5b;
    *(uint8_t*)0x7fff001fedca = 0xbf;
    *(uint8_t*)0x7fff001fedc9 = 0x57;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140f6fd5c: and eax, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x140f6fd5f: add eax, eax
    *(bytes<0>*)<sym> = t747;

    // 0x140f6fd61: lea r8d, [rsi + r10]
    *(bytes<0>*)<sym> = t748;

    // 0x140f6fd65: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x93;
    *(uint8_t*)0x7fff001fecf9 = 0xdc;
    *(uint64_t*)0x7fff001fecf8 = v5730;

    // 0x140f6fd6f: sub r8d, eax
    *(bytes<0>*)<sym> = t749;

    // 0x140f6fd7a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x93;
    *(uint8_t*)0x7fff001fecf1 = 0xdc;
    *(uint64_t*)0x7fff001fecf0 = v5714;

    // 0x140f6fdb9: shr eax, 0xc
    *(bytes<0>*)<sym> = t750;

    // 0x140f6fdbc: and r13d, eax
    *(bytes<0>*)<sym> = t751;

    // 0x140f6fdd6: and r9d, ebx
    *(bytes<0>*)<sym> = t752;

    // 0x140f6fdd9: and r8d, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x140f6fddf: shr edi, 0xd
    *(bytes<0>*)<sym> = t754;

    // 0x140f6fde8: add r14d, edi
    *(bytes<0>*)<sym> = t755;

    // 0x140f6fded: cmp ax, r9w
    *(bytes<0>*)<sym> = t756;

    // 0x140f6fdf7: cmp r8w, r9w
    *(bytes<0>*)<sym> = t757;

    // 0x140f6fdfe: add r14d, esi
    *(bytes<0>*)<sym> = t758;

    // 0x140f6fe04: and r9d, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x140f6fe07: sub r14d, r13d
    *(bytes<0>*)<sym> = t760;

    // 0x140f6fe0a: sub r14d, eax
    *(bytes<0>*)<sym> = t761;

    // 0x140f6fe0d: and ebx, r14d
    *(bytes<0>*)<sym> = t762;

    // 0x140f6fe10: shl r14d, 0xd
    *(bytes<0>*)<sym> = t763;

    // 0x140f6fe14: or r14d, r8d
    *(bytes<0>*)<sym> = t764;

    // 0x140f6fe1a: shr r10d, 0x19
    *(bytes<0>*)<sym> = t765;

    // 0x140f6fe1e: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x93;
    *(uint8_t*)0x7fff001fed56 = 0xdc;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x63;
    *(uint32_t*)0x7fff001fed54 = 0x93dc8063;

    // 0x140f6fe28: and edx, r10d
    *(bytes<0>*)<sym> = t766;

    // 0x140f6fe2b: shr r8d, 0x1a
    *(bytes<0>*)<sym> = t767;

    // 0x140f6fe36: cmp r15w, r9w
    *(bytes<0>*)<sym> = t768;

    // 0x140f6fe3d: add edi, esi
    *(bytes<0>*)<sym> = t769;

    // 0x140f6fe3f: test edi, 0x1fff
    *(bytes<0>*)<sym> = t770;

    // 0x140f6fe4f: cmp bx, r9w
    *(bytes<0>*)<sym> = t771;

    // 0x140f6fe56: add r13d, eax
    *(bytes<0>*)<sym> = t772;

    // 0x140f6fe59: neg r13d
    *(bytes<0>*)<sym> = t773;

    // 0x140f6fe5c: test r13d, 0x1fff
    *(bytes<0>*)<sym> = t774;

    // 0x140f6fe77: movzx eax, r10b
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x140f6fe7b: shl eax, 0x1a
    *(bytes<0>*)<sym> = t777;

    // 0x140f6fe7e: and r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t778;

    // 0x140f6fe85: or r14d, eax
    *(bytes<0>*)<sym> = t779;

    // 0x140f6fe88: mov dword ptr [r12 + r11], r14d
    *(uint8_t*)0x7fff001fed13 = t780;
    *(uint8_t*)0x7fff001fed12 = t781;
    *(uint8_t*)0x7fff001fed11 = t782;
    *(uint32_t*)0x7fff001fed10 = v6266;

    // 0x140f6fec2: and edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t783;

    // 0x140f6ff36: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint8_t*)0x7fff001fed18 = 0xff;
    *(uint128_t*)0x7fff001fed10 = 0xffffffffffffffff8b8476937323d0a2;

    // 0x140f6ff46: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t784;
    *(uint8_t*)0x7fff001fee1e = t785;
    *(uint8_t*)0x7fff001fee1d = t786;
    *(uint8_t*)0x7fff001fee1c = t787;
    *(uint8_t*)0x7fff001fee1b = t788;
    *(uint8_t*)0x7fff001fee1a = t789;
    *(uint8_t*)0x7fff001fee19 = t790;
    *(uint64_t*)0x7fff001fee18 = v6338;

    // 0x140f6ff54: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t791;
    *(uint8_t*)0x7fff001fee06 = t792;
    *(uint8_t*)0x7fff001fee05 = t793;
    *(uint8_t*)0x7fff001fee04 = t794;
    *(uint8_t*)0x7fff001fee03 = t795;
    *(uint8_t*)0x7fff001fee02 = t796;
    *(uint8_t*)0x7fff001fee01 = t797;
    *(uint64_t*)0x7fff001fee00 = v6523;

    // 0x140f6ffc0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t798;
    *(uint8_t*)0x7fff001fee26 = t799;
    *(uint8_t*)0x7fff001fee25 = t800;
    *(uint8_t*)0x7fff001fee24 = t801;
    *(uint8_t*)0x7fff001fee23 = t802;
    *(uint8_t*)0x7fff001fee22 = t803;
    *(uint8_t*)0x7fff001fee21 = t804;
    *(uint64_t*)0x7fff001fee20 = v6628;

    // 0x140f700bb: cmp rbx, r11
    *(bytes<0>*)<sym> = v6816;

    // 0x140f700ca: mov qword ptr [r9 + rbx], r15
    *(uint8_t*)0x7fff001fed17 = 0x8d;
    *(uint8_t*)0x7fff001fed16 = 0x83;
    *(uint8_t*)0x7fff001fed15 = 0x98;
    *(uint8_t*)0x7fff001fed14 = 0x7d;
    *(uint8_t*)0x7fff001fed13 = 0xab;
    *(uint8_t*)0x7fff001fed12 = 0x4b;
    *(uint8_t*)0x7fff001fed11 = 0x42;
    *(uint64_t*)0x7fff001fed10 = v6557;

    // 0x140f700ce: cmp rcx, r11
    *(bytes<0>*)<sym> = v6847;

    // 0x140f700e0: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f700fc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f70145: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x55;
    *(uint8_t*)0x7fff001fedb6 = 0x36;
    *(uint8_t*)0x7fff001fedb5 = 0x4e;
    *(uint8_t*)0x7fff001fedb4 = 0x53;
    *(uint8_t*)0x7fff001fedb3 = 0x23;
    *(uint8_t*)0x7fff001fedb2 = 0xe6;
    *(uint8_t*)0x7fff001fedb1 = 0xc6;
    *(uint64_t*)0x7fff001fedb0 = v7136;

    // 0x140f70194: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t805;
    *(uint8_t*)0x7fff001fee06 = t806;
    *(uint8_t*)0x7fff001fee05 = t807;
    *(uint8_t*)0x7fff001fee04 = t808;
    *(uint8_t*)0x7fff001fee03 = t809;
    *(uint8_t*)0x7fff001fee02 = t810;
    *(uint8_t*)0x7fff001fee01 = t811;
    *(uint64_t*)0x7fff001fee00 = v7283;

    // 0x140f701ee: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x55;
    *(uint8_t*)0x7fff001ff00e = 0x36;
    *(uint8_t*)0x7fff001ff00d = 0x4e;
    *(uint8_t*)0x7fff001ff00c = 0x53;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0xe6;
    *(uint8_t*)0x7fff001ff009 = 0xc6;
    *(uint64_t*)0x7fff001ff008 = v7224;

    // 0x140f701f9: and ecx, edx
    *(bytes<0>*)<sym> = t812;

    // 0x140f70209: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t813;
    *(uint8_t*)0x7fff001fee0e = t814;
    *(uint8_t*)0x7fff001fee0d = t815;
    *(uint8_t*)0x7fff001fee0c = t816;
    *(uint8_t*)0x7fff001fee0b = t817;
    *(uint8_t*)0x7fff001fee0a = t818;
    *(uint8_t*)0x7fff001fee09 = t819;
    *(uint64_t*)0x7fff001fee08 = v7405;

    // 0x140f70220: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7440;

    // 0x140f7028e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7560;

    // 0x140f702a0: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t820;
    *(uint8_t*)0x7fff001fedee = t821;
    *(uint8_t*)0x7fff001feded = t822;
    *(uint8_t*)0x7fff001fedec = t823;
    *(uint8_t*)0x7fff001fedeb = t824;
    *(uint8_t*)0x7fff001fedea = t825;
    *(uint8_t*)0x7fff001fede9 = t826;
    *(uint64_t*)0x7fff001fede8 = v7589;

    // 0x140f702b4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7617;

    // 0x140f702e7: movzx edi, cl
    *(bytes<0>*)<sym> = t827;
    *(bytes<0>*)<sym> = t828;

    // 0x140f702f7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7713;

    // 0x140f7032c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t829;
    *(uint8_t*)0x7fff001fed9e = t830;
    *(uint8_t*)0x7fff001fed9d = t831;
    *(uint8_t*)0x7fff001fed9c = t832;
    *(uint8_t*)0x7fff001fed9b = t833;
    *(uint8_t*)0x7fff001fed9a = t834;
    *(uint8_t*)0x7fff001fed99 = t835;
    *(uint64_t*)0x7fff001fed98 = v7765;

    // 0x140f70366: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t836;
    *(uint8_t*)0x7fff001fedf6 = t837;
    *(uint8_t*)0x7fff001fedf5 = t838;
    *(uint8_t*)0x7fff001fedf4 = t839;
    *(uint8_t*)0x7fff001fedf3 = t840;
    *(uint8_t*)0x7fff001fedf2 = t841;
    *(uint8_t*)0x7fff001fedf1 = t842;
    *(uint64_t*)0x7fff001fedf0 = v7831;

    // 0x140f70393: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7897;

    // 0x140f703b8: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7695;

    // 0x140f703c2: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t843;
    *(uint8_t*)0x7fff001feda6 = t844;
    *(uint8_t*)0x7fff001feda5 = t845;
    *(uint8_t*)0x7fff001feda4 = t846;
    *(uint8_t*)0x7fff001feda3 = t847;
    *(uint8_t*)0x7fff001feda2 = t848;
    *(uint8_t*)0x7fff001feda1 = t849;
    *(uint64_t*)0x7fff001feda0 = v7963;

    // 0x140f70404: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xac;
    *(uint8_t*)0x7fff001fed86 = 0x4c;
    *(uint8_t*)0x7fff001fed85 = 0x14;
    *(uint8_t*)0x7fff001fed84 = 0x7d;
    *(uint8_t*)0x7fff001fed83 = 0xe4;
    *(uint8_t*)0x7fff001fed82 = 0x2a;
    *(uint8_t*)0x7fff001fed81 = 0x67;
    *(uint64_t*)0x7fff001fed80 = v8023;

    // 0x140f704b8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8260;

    // 0x140f704c9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8284;

    // 0x140f704d3: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t850;
    *(uint8_t*)0x7fff001fed5e = t851;
    *(uint8_t*)0x7fff001fed5d = t852;
    *(uint8_t*)0x7fff001fed5c = t853;
    *(uint8_t*)0x7fff001fed5b = t854;
    *(uint8_t*)0x7fff001fed5a = t855;
    *(uint8_t*)0x7fff001fed59 = t856;
    *(uint64_t*)0x7fff001fed58 = v7427;

    // 0x140f70586: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t857;
    *(uint8_t*)0x7fff001fedd6 = t858;
    *(uint8_t*)0x7fff001fedd5 = t859;
    *(uint8_t*)0x7fff001fedd4 = t860;
    *(uint8_t*)0x7fff001fedd3 = t861;
    *(uint8_t*)0x7fff001fedd2 = t862;
    *(uint8_t*)0x7fff001fedd1 = t863;
    *(uint64_t*)0x7fff001fedd0 = v8488;

    // 0x140f705a6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8513;

    // 0x140f705b4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8537;

    // 0x140f707b7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t864;
    *(uint8_t*)0x7fff001fedfe = t865;
    *(uint8_t*)0x7fff001fedfd = t866;
    *(uint8_t*)0x7fff001fedfc = t867;
    *(uint8_t*)0x7fff001fedfb = t868;
    *(uint8_t*)0x7fff001fedfa = t869;
    *(uint8_t*)0x7fff001fedf9 = t870;
    *(uint64_t*)0x7fff001fedf8 = v9104;

    // 0x140f707c2: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t864;
    *(uint8_t*)0x7fff001fee46 = t865;
    *(uint8_t*)0x7fff001fee45 = t866;
    *(uint8_t*)0x7fff001fee44 = t867;
    *(uint8_t*)0x7fff001fee43 = t868;
    *(uint8_t*)0x7fff001fee42 = t869;
    *(uint8_t*)0x7fff001fee41 = t870;
    *(uint64_t*)0x7fff001fee40 = v9104;

    // 0x140f707c6: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t871;
    *(uint8_t*)0x7fff001fee4e = t872;
    *(uint8_t*)0x7fff001fee4d = t873;
    *(uint8_t*)0x7fff001fee4c = t874;
    *(uint8_t*)0x7fff001fee4b = t875;
    *(uint8_t*)0x7fff001fee4a = t876;
    *(uint8_t*)0x7fff001fee49 = t877;
    *(uint64_t*)0x7fff001fee48 = v8242;

    // 0x140f707d2: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9141;

    // 0x140f707de: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9154;

    // 0x140f707e3: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t878;
    *(uint8_t*)0x7fff001fee76 = t879;
    *(uint8_t*)0x7fff001fee75 = t880;
    *(uint8_t*)0x7fff001fee74 = t881;
    *(uint8_t*)0x7fff001fee73 = t882;
    *(uint8_t*)0x7fff001fee72 = t883;
    *(uint8_t*)0x7fff001fee71 = t884;
    *(uint64_t*)0x7fff001fee70 = v8434;

    // 0x140f707ec: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t885;
    *(uint8_t*)0x7fff001fee96 = t886;
    *(uint8_t*)0x7fff001fee95 = t887;
    *(uint8_t*)0x7fff001fee94 = t888;
    *(uint8_t*)0x7fff001fee93 = t889;
    *(uint8_t*)0x7fff001fee92 = t890;
    *(uint8_t*)0x7fff001fee91 = t891;
    *(uint64_t*)0x7fff001fee90 = v9178;

    // 0x140f707f5: mov qword ptr [r12 + 0x60], rax
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9191;

    // 0x140f707fe: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9204;

    // 0x140f7080a: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t892;
    *(uint8_t*)0x7fff001feece = t893;
    *(uint8_t*)0x7fff001feecd = t894;
    *(uint8_t*)0x7fff001feecc = t895;
    *(uint8_t*)0x7fff001feecb = t896;
    *(uint8_t*)0x7fff001feeca = t897;
    *(uint8_t*)0x7fff001feec9 = t898;
    *(uint64_t*)0x7fff001feec8 = v9217;

    // 0x140f70812: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t899;
    *(uint8_t*)0x7fff001fef36 = t900;
    *(uint8_t*)0x7fff001fef35 = t901;
    *(uint8_t*)0x7fff001fef34 = t902;
    *(uint8_t*)0x7fff001fef33 = t903;
    *(uint8_t*)0x7fff001fef32 = t904;
    *(uint8_t*)0x7fff001fef31 = t905;
    *(uint64_t*)0x7fff001fef30 = v8776;

    // 0x140f7081a: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t906;
    *(uint8_t*)0x7fff001fef3e = t907;
    *(uint8_t*)0x7fff001fef3d = t908;
    *(uint8_t*)0x7fff001fef3c = t909;
    *(uint8_t*)0x7fff001fef3b = t910;
    *(uint8_t*)0x7fff001fef3a = t911;
    *(uint8_t*)0x7fff001fef39 = t912;
    *(uint64_t*)0x7fff001fef38 = v9033;

    // 0x140f70828: movzx eax, al
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x140f7082b: and eax, r9d
    *(bytes<0>*)<sym> = t915;

    // 0x140f70857: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t916;
    *(uint8_t*)0x7fff001fef46 = t917;
    *(uint8_t*)0x7fff001fef45 = t918;
    *(uint8_t*)0x7fff001fef44 = t919;
    *(uint8_t*)0x7fff001fef43 = t920;
    *(uint8_t*)0x7fff001fef42 = t921;
    *(uint8_t*)0x7fff001fef41 = t922;
    *(uint64_t*)0x7fff001fef40 = v9298;

    // 0x140f70899: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t923;
    *(uint8_t*)0x7fff001fef66 = t924;
    *(uint8_t*)0x7fff001fef65 = t925;
    *(uint8_t*)0x7fff001fef64 = t926;
    *(uint8_t*)0x7fff001fef63 = t927;
    *(uint8_t*)0x7fff001fef62 = t928;
    *(uint8_t*)0x7fff001fef61 = t929;
    *(uint64_t*)0x7fff001fef60 = v9379;

    // 0x140f70905: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9273;

    // 0x140f70913: mov qword ptr [r12 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9513;

    // 0x140f7097e: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t930;
    *(uint8_t*)0x7fff001fef9e = t931;
    *(uint8_t*)0x7fff001fef9d = t932;
    *(uint8_t*)0x7fff001fef9c = t933;
    *(uint8_t*)0x7fff001fef9b = t934;
    *(uint8_t*)0x7fff001fef9a = t935;
    *(uint8_t*)0x7fff001fef99 = t936;
    *(uint64_t*)0x7fff001fef98 = v9626;

    // 0x140f70a69: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t937;
    *(uint8_t*)0x7fff001fefb6 = t938;
    *(uint8_t*)0x7fff001fefb5 = t939;
    *(uint8_t*)0x7fff001fefb4 = t940;
    *(uint8_t*)0x7fff001fefb3 = t941;
    *(uint8_t*)0x7fff001fefb2 = t942;
    *(uint8_t*)0x7fff001fefb1 = t943;
    *(uint64_t*)0x7fff001fefb0 = v9858;

    // 0x140f70b25: mov qword ptr [rcx + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t944;
    *(uint8_t*)0x7fff001fefde = t945;
    *(uint8_t*)0x7fff001fefdd = t946;
    *(uint8_t*)0x7fff001fefdc = t947;
    *(uint8_t*)0x7fff001fefdb = t948;
    *(uint8_t*)0x7fff001fefda = t949;
    *(uint8_t*)0x7fff001fefd9 = t950;
    *(uint64_t*)0x7fff001fefd8 = v10073;

    // 0x140475580: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x140475585;

    // 0x14047558d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x140475591;

    // 0x55364e5323e6c66c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t951;
    *(uint8_t*)0x55364e5323e6c66c = t951;

    // 0x55364e5323e6c66e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t952;
    *(uint8_t*)0x55364e5323e6c66c = t952;

    // 0x55364e5323e6c670: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t953;
    *(uint8_t*)0x55364e5323e6c66c = t953;

    // 0x55364e5323e6c672: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t954;
    *(uint8_t*)0x55364e5323e6c66c = t954;

    // 0x55364e5323e6c674: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t955;
    *(uint8_t*)0x55364e5323e6c66c = t955;

    // 0x55364e5323e6c676: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t956;
    *(uint8_t*)0x55364e5323e6c66c = t956;

    // 0x55364e5323e6c678: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t957;
    *(uint8_t*)0x55364e5323e6c66c = t957;

    // 0x55364e5323e6c67a: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t958;
    *(uint8_t*)0x55364e5323e6c66c = t958;

    // 0x55364e5323e6c67c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t959;
    *(uint8_t*)0x55364e5323e6c66c = t959;

    // 0x55364e5323e6c67e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t960;
    *(uint8_t*)0x55364e5323e6c66c = t960;

    // 0x55364e5323e6c680: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t961;
    *(uint8_t*)0x55364e5323e6c66c = t961;

    // 0x55364e5323e6c682: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t962;
    *(uint8_t*)0x55364e5323e6c66c = t962;

    // 0x55364e5323e6c684: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t963;
    *(uint8_t*)0x55364e5323e6c66c = t963;

    // 0x55364e5323e6c686: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t964;
    *(uint8_t*)0x55364e5323e6c66c = t964;

    // 0x55364e5323e6c688: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t965;
    *(uint8_t*)0x55364e5323e6c66c = t965;

    // 0x55364e5323e6c68a: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t966;
    *(uint8_t*)0x55364e5323e6c66c = t966;

    // 0x55364e5323e6c68c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t967;
    *(uint8_t*)0x55364e5323e6c66c = t967;

    // 0x55364e5323e6c68e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t968;
    *(uint8_t*)0x55364e5323e6c66c = t968;

    // 0x55364e5323e6c690: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t969;
    *(uint8_t*)0x55364e5323e6c66c = t969;

    // 0x55364e5323e6c692: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t970;
    *(uint8_t*)0x55364e5323e6c66c = t970;

    // 0x55364e5323e6c694: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t971;
    *(uint8_t*)0x55364e5323e6c66c = t971;

    // 0x55364e5323e6c696: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t972;
    *(uint8_t*)0x55364e5323e6c66c = t972;

    // 0x55364e5323e6c698: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t973;
    *(uint8_t*)0x55364e5323e6c66c = t973;

    // 0x55364e5323e6c69a: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t974;
    *(uint8_t*)0x55364e5323e6c66c = t974;

    // 0x55364e5323e6c69c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t975;
    *(uint8_t*)0x55364e5323e6c66c = t975;

    // 0x55364e5323e6c69e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t976;
    *(uint8_t*)0x55364e5323e6c66c = t976;

    // 0x55364e5323e6c6a0: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t977;
    *(uint8_t*)0x55364e5323e6c66c = t977;

    // 0x55364e5323e6c6a2: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t978;
    *(uint8_t*)0x55364e5323e6c66c = t978;

    // 0x55364e5323e6c6a4: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t979;
    *(uint8_t*)0x55364e5323e6c66c = t979;

    // 0x55364e5323e6c6a6: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t980;
    *(uint8_t*)0x55364e5323e6c66c = t980;

    // 0x55364e5323e6c6a8: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t981;
    *(uint8_t*)0x55364e5323e6c66c = t981;

    // 0x55364e5323e6c6aa: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t982;
    *(uint8_t*)0x55364e5323e6c66c = t982;

    // 0x55364e5323e6c6ac: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t983;
    *(uint8_t*)0x55364e5323e6c66c = t983;

    // 0x55364e5323e6c6ae: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t984;
    *(uint8_t*)0x55364e5323e6c66c = t984;

    // 0x55364e5323e6c6b0: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t985;
    *(uint8_t*)0x55364e5323e6c66c = t985;

    // 0x55364e5323e6c6b2: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t986;
    *(uint8_t*)0x55364e5323e6c66c = t986;

    // 0x55364e5323e6c6b4: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t987;
    *(uint8_t*)0x55364e5323e6c66c = t987;

    // 0x55364e5323e6c6b6: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t988;
    *(uint8_t*)0x55364e5323e6c66c = t988;

    // 0x55364e5323e6c6b8: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t989;
    *(uint8_t*)0x55364e5323e6c66c = t989;

    // 0x55364e5323e6c6ba: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t990;
    *(uint8_t*)0x55364e5323e6c66c = t990;

    // 0x55364e5323e6c6bc: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t991;
    *(uint8_t*)0x55364e5323e6c66c = t991;
```
