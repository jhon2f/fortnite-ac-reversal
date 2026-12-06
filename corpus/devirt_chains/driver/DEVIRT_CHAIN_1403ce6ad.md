# Devirtualized pseudocode — chain driver_1403ce6ad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce6ad` |
| seed | `0x4cfe4f5cc7a8eefe` |
| insns_emulated | `3987` |
| expected_insns | `1437` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25938` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1394 |
| raw mem_writes | 6234 |
| stmts after lifting | 2806 |
| constant-only writes before fold | 1359 |
| constant-only writes after fold  | 1359 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 785 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2593a
```

## CSE common sub-expressions

```
    t1 = (v2936 * v2403)
    t2 = zext<?>(v3511)
    t3 = zext<?>(v3514)
    t4 = zext<?>(v3524)
    t5 = zext<?>(v3533)
    t6 = (v3563 >> 0x1a)
    t7 = zext<?>(v3572)
    t8 = zext<?>(v3575)
    t9 = concat(0x0, (((~(v3592) & ~(v3596)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3600)
   t11 = zext<?>(v3609)
   t12 = (v3610 << 0x1a)
   t13 = (v3534 | v3620)
   t14 = (v2963 >> 0x34)
   t15 = zext<?>(v3650)
   t16 = zext<?>(v3659)
   t17 = concat(0x0, (((~(v3676) & ~(v3680)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3700)
   t20 = zext<?>(v3708)
   t21 = zext<?>(v3716)
   t22 = (v3717 << 0x34)
   t23 = (v3627 & v3732)
   t24 = (v3734 | v3725)
   t25 = (v3750 ^ v3748)
   t26 = (v3752 * v3748)
   t27 = (v3763 >> 0x3c)
   t28 = (v3772 >> 0x20)
   t29 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t30 = (v3790 ^ v3788)
   t31 = (v3792 * v3788)
   t32 = (v3803 >> 0x3c)
   t33 = (v3812 >> 0x20)
   t34 = (v3814 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
   t35 = (v3781 ^ v3759)
   t36 = (v3828 * v3748)
   t37 = (v3821 ^ v3799)
   t38 = (v3839 * v3788)
   t39 = (v3846 ^ v3835)
   t40 = (v3857 ^ v3850)
   t41 = (v3868 ^ v3866)
   t42 = (v3870 * v3866)
   t43 = (v3881 >> 0x3c)
   t44 = (v3890 >> 0x20)
   t45 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t46 = (v3899 ^ v3877)
   t47 = (v3906 * v3866)
   t48 = (v3913 ^ v3835)
   t49 = (v3924 ^ v3917)
   t50 = (v3926 | v3859)
   t51 = (v3741 ^ v3940)
   t52 = (v3942 * v3940)
   t53 = (v3953 >> 0x3c)
   t54 = (v3962 >> 0x20)
   t55 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t56 = (v3971 ^ v3949)
   t57 = (v3978 * v3940)
   t58 = (v3985 ^ v3835)
   t59 = (v3996 ^ v3989)
   t60 = (v3998 | v3933)
   t61 = concat(extract<63:8>(v3955), ((v4010 == 0) ? 0x1 : 0x0))
   t62 = zext<?>(v4022)
   t63 = concat(extract<63:8>(v4023), (((v4010 == 0) ? 0x1 : 0x0) - 0xff))
   t64 = (v4005 | v3498)
   t65 = concat(extract<63:8>(v4033), ((v4038 == 0) ? 0x1 : 0x0))
   t66 = zext<?>(v4042)
   t67 = concat(extract<63:8>(v4043), ((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)))
   t68 = concat(extract<63:8>(v4033), (((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0))
   t69 = concat(extract<63:8>(v4043), (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7))
   t70 = zext<?>(v4078)
   t71 = concat(extract<63:8>(v4079), ((((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0) - zext<?>(v4072)))
   t72 = zext<?>(v4089)
   t73 = concat(extract<63:8>(v4090), (extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)))
   t74 = concat(extract<63:8>(v4023), (((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0))
   t75 = (v4132 ^ v4130)
   t76 = (v4134 * v4130)
   t77 = (v4145 >> 0x3c)
   t78 = (v4154 >> 0x20)
   t79 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t80 = (v4163 ^ v4141)
   t81 = (v4180 * v4130)
   t82 = (v4193 ^ v4191)
   t83 = (v4195 * v4191)
   t84 = (v4206 >> 0x3c)
   t85 = (v4215 >> 0x20)
   t86 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t87 = (v4224 ^ v4202)
   t88 = (v4231 * v4191)
   t89 = (v4238 ^ v4187)
   t90 = (v4251 ^ v4249)
   t91 = (v4253 * v4249)
   t92 = (v4264 >> 0x3c)
   t93 = (v4273 >> 0x20)
   t94 = (v4275 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t95 = (v4289 ^ v4242)
   t96 = (v4282 ^ v4260)
   t97 = (v4298 * v4249)
   t98 = (v4305 ^ v4187)
   t99 = (v3058 ^ v4316)
  t100 = (v4318 * v4316)
  t101 = (v4329 >> 0x3c)
  t102 = (v4338 >> 0x20)
  t103 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
  t104 = (v4354 ^ v4309)
  t105 = (v4356 | v4291)
  t106 = (v4347 ^ v4325)
  t107 = (v4370 * v4316)
  t108 = (v4377 ^ v4187)
  t109 = (v4388 ^ v4381)
  t110 = concat(extract<63:8>(v4090), ((extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f))
  t111 = concat(extract<63:8>(v4023), ((((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0) << 0x6))
  t112 = concat(extract<63:8>(v4090), (((extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) - ((((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0) << 0x6)))
  t113 = (v4390 | v4363)
  t114 = (v4470 ^ v4466)
  t115 = (v4472 * v4466)
  t116 = (v4483 >> 0x3c)
  t117 = (v4492 >> 0x20)
  t118 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
  t119 = (v4501 ^ v4479)
  t120 = (v4518 * v4466)
  t121 = (v4531 ^ v4529)
  t122 = (v4533 * v4529)
  t123 = (v4544 >> 0x3c)
  t124 = (v4553 >> 0x20)
  t125 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
  t126 = (v4562 ^ v4540)
  t127 = (v4569 * v4529)
  t128 = (v4576 ^ v4525)
  t129 = (v4589 ^ v4587)
  t130 = (v4591 * v4587)
  t131 = (v4602 >> 0x3c)
  t132 = (v4611 >> 0x20)
  t133 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
  t134 = (v4627 ^ v4580)
  t135 = (v4620 ^ v4598)
  t136 = (v4636 * v4587)
  t137 = (v4643 ^ v4525)
  t138 = (v4468 ^ v4654)
  t139 = (v4656 * v4654)
  t140 = (v4667 >> 0x3c)
  t141 = (v4676 >> 0x20)
  t142 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
  t143 = (v4692 ^ v4647)
  t144 = (v4694 | v4629)
  t145 = (v4685 ^ v4663)
  t146 = (v4708 * v4654)
  t147 = (v4715 ^ v4525)
  t148 = (v4726 ^ v4719)
  t149 = (v4728 | v4701)
  t150 = concat(0x0, 0x0, 0x0, 0x0, v3074, v3075, v3076, v4749)
  t151 = (v5008 ^ v5006)
  t152 = (v5010 * v5006)
  t153 = (v5021 >> 0x3c)
  t154 = (v5030 >> 0x20)
  t155 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
  t156 = (v5048 ^ v5046)
  t157 = (v5050 * v5046)
  t158 = (v5061 >> 0x3c)
  t159 = (v5070 >> 0x20)
  t160 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t161 = (v5039 ^ v5017)
  t162 = (v5086 * v5006)
  t163 = (v5079 ^ v5057)
  t164 = (v5097 * v5046)
  t165 = (v5093 ^ v5104)
  t166 = (v5115 ^ v5108)
  t167 = (v5137 ^ v5124)
  t168 = (v5139 * v5124)
  t169 = (v5150 >> 0x3c)
  t170 = (v5159 >> 0x20)
  t171 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
  t172 = (v5168 ^ v5146)
  t173 = (v5175 * v5124)
  t174 = (v5182 ^ v5104)
  t175 = (v5193 ^ v5186)
  t176 = (v4977 ^ v5202)
  t177 = (v5204 * v5202)
  t178 = (v5215 >> 0x3c)
  t179 = (v5224 >> 0x20)
  t180 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t181 = (v5195 | v5117)
  t182 = (v5233 ^ v5211)
  t183 = (v5247 * v5202)
  t184 = (v5254 ^ v5104)
  t185 = (v5265 ^ v5258)
  t186 = (v5267 | v5240)
  t187 = (v6051 ^ v6047)
  t188 = (v6053 * v6047)
  t189 = (v6064 >> 0x3c)
  t190 = (v6073 >> 0x20)
  t191 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
  t192 = (v6082 ^ v6060)
  t193 = (v6108 * v6047)
  t194 = (v6121 ^ v6119)
  t195 = (v6125 * v6119)
  t196 = (v6136 >> 0x3c)
  t197 = (v6145 >> 0x20)
  t198 = (v6147 >> (zext<64>(extract<7:0>(v6138)) & 0x3f))
  t199 = (v6154 ^ v6132)
  t200 = (v6049 ^ v6170)
  t201 = (v6172 * v6170)
  t202 = (v6183 >> 0x3c)
  t203 = (v6192 >> 0x20)
  t204 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t205 = (v6168 * v6119)
  t206 = (v6201 ^ v6179)
  t207 = (v6212 * v6170)
  t208 = (v6219 ^ v6115)
  t209 = (v6232 ^ v6230)
  t210 = (v6234 * v6230)
  t211 = (v6245 >> 0x3c)
  t212 = (v6254 >> 0x20)
  t213 = (v6256 >> (zext<64>(extract<7:0>(v6247)) & 0x3f))
  t214 = (v6270 ^ v6223)
  t215 = (v6263 ^ v6241)
  t216 = (v6292 * v6230)
  t217 = (v6299 ^ v6115)
  t218 = (v6310 ^ v6303)
  t219 = (v6334 ^ v6332)
  t220 = (v6336 * v6332)
  t221 = (v6347 >> 0x3c)
  t222 = (v6356 >> 0x20)
  t223 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t224 = (v6365 ^ v6343)
  t225 = (v6372 * v6332)
  t226 = (v6208 ^ v6115)
  t227 = (v6379 ^ v6115)
  t228 = (v6408 ^ v6401)
  t229 = (v6526 + v6383)
  t230 = (v6542 | v6279)
  t231 = (v6544 | v6417)
  t232 = concat(0x0, ((v6563 == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v6609)
  t234 = (v6534 * v6617)
  t235 = (v6516 - v6777)
  t236 = (v6798 + v6790)
  t237 = (v7019 - v6821)
  t238 = (v7029 + v7021)
  t239 = (v7031 + v7012)
  t240 = (v7051 - v6821)
  t241 = (v7115 + v7061)
  t242 = (v6790 + v7446)
  t243 = (v7464 - v6821)
  t244 = (v7496 + v7488)
  t245 = (v7516 + v6777)
  t246 = (v7524 + v6821)
  t247 = (v7556 + v7592)
  t248 = (v7631 | v6610)
  t249 = (v7671 * v7653)
  t250 = -(v7707)
  t251 = (v7673 + v7725)
  t252 = (v7623 - v7729)
  t253 = (v7707 + v7725)
  t254 = (v7777 - v7725)
  t255 = (v7785 - v7725)
  t256 = (v7896 - v7898)
  t257 = (v7963 | v6312)
  t258 = (v7965 | v6272)
  t259 = concat(0x0, ((v8006 == 0) ? 0x1 : 0x0))
  t260 = zext<?>(v8020)
  t261 = (v8046 * v7894)
  t262 = (v8048 - v7898)
  t263 = (v8074 - v8070)
  t264 = (v8105 + v7898)
  t265 = (v8132 - v8134)
  t266 = (v8144 | v7723)
  t267 = (v8153 * v8136)
  t268 = (v8160 + v8134)
  t269 = (v8193 - v8164)
  t270 = (v8183 + v8199)
  t271 = (v8195 - v8164)
  t272 = (v8235 + v8227)
  t273 = zext<?>(v8282)
  t274 = zext<?>(v8290)
  t275 = zext<?>(v8321)
  t276 = zext<?>(v8326)
  t277 = zext<?>(v8334)
  t278 = (v8351 >> 0x1a)
  t279 = zext<?>(v8360)
  t280 = zext<?>(v8363)
  t281 = zext<?>(v8382)
  t282 = zext<?>(v8385)
  t283 = concat(0x0, (((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v8437)
  t285 = zext<?>(v8453)
  t286 = zext<?>(v8462)
  t287 = (v8454 << 0x1a)
  t288 = (v8484 >> 0x34)
  t289 = zext<?>(v8504)
  t290 = concat(0x0, (((~(v8576) & ~(v8580)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v8601)
  t292 = zext<?>(v8610)
  t293 = concat(0x0, ((v8631 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8635)
  t295 = zext<?>(v8643)
  t296 = zext<?>(v8651)
  t297 = zext<?>(v8660)
  t298 = zext<?>(v8677)
  t299 = (v8477 & v8686)
  t300 = (v8678 << 0x34)
  t301 = (v8688 | v8695)
  t302 = (v8720 - v8280)
  t303 = (v8734 * v8702)
  t304 = (v8736 - v8280)
  t305 = (v8801 & v8799)
  t306 = (v8789 & v8799)
  t307 = (v8826 >> 0x21)
  t308 = zext<?>(v8837)
  t309 = zext<?>(v8853)
  t310 = zext<?>(v8877)
  t311 = (v8878 << 0x21)
  t312 = (v8900 - v8893)
  t313 = (v8921 * v8902)
  t314 = (v8893 + v8923)
  t315 = zext<?>(v8959)
  t316 = (v8994 >> 0x1c)
  t317 = zext<?>(v9003)
  t318 = zext<?>(v9006)
  t319 = concat(0x0, (((~(v9023) & ~(v9027)) == 1) ? 0x1 : 0x0))
  t320 = concat(0x0, (((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v9050)
  t322 = zext<?>(v9061)
  t323 = zext<?>(v9069)
  t324 = zext<?>(v9078)
  t325 = zext<?>(v9087)
  t326 = (v9079 << 0x1c)
  t327 = (v8280 >> 0x38)
  t328 = concat(0x0, extract<7:0>(v9120))
  t329 = concat(0x0, (((~(v9156) & ~(v9160)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v9181)
  t331 = concat(extract<63:8>(v9182), ((v9195 == 1) ? 0x1 : 0x0))
  t332 = concat(0x0, ((((~(v9023) & ~(v9027)) == 1) ? 0x1 : 0x0) & ((v9195 == 1) ? 0x1 : 0x0)))
  t333 = concat(0x0, (((((~(v9023) & ~(v9027)) == 1) ? 0x1 : 0x0) & ((v9195 == 1) ? 0x1 : 0x0)) | (((~(v9156) & ~(v9160)) == 1) ? 0x1 : 0x0)))
  t334 = concat(extract<63:8>(v9182), (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v9288)
  t336 = zext<?>(v9297)
  t337 = concat(extract<63:8>(v9262), ((v9311 == 1) ? 0x1 : 0x0))
  t338 = concat(0x0, v9135)
  t339 = concat(0x0, (v9135 + (((((~(v9023) & ~(v9027)) == 1) ? 0x1 : 0x0) & ((v9195 == 1) ? 0x1 : 0x0)) | (((~(v9156) & ~(v9160)) == 1) ? 0x1 : 0x0))))
  t340 = concat(0x0, ((((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0) & ((v9311 == 1) ? 0x1 : 0x0)))
  t341 = concat(0x0, (((((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0) & ((v9311 == 1) ? 0x1 : 0x0)) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0)))
  t342 = concat(0x0, ((((((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0) & ((v9311 == 1) ? 0x1 : 0x0)) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9120)))
  t343 = concat(0x0, ((v9135 + (((((~(v9023) & ~(v9027)) == 1) ? 0x1 : 0x0) & ((v9195 == 1) ? 0x1 : 0x0)) | (((~(v9156) & ~(v9160)) == 1) ? 0x1 : 0x0))) - ((((((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0) & ((v9311 == 1) ? 0x1 : 0x0)) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9120))))
  t344 = (v9361 & v9102)
  t345 = zext<?>(v9371)
  t346 = (v9372 << 0x38)
  t347 = (v9363 - v8938)
  t348 = (v9381 + v9374)
  t349 = (v9403 + v9399)
  t350 = (v9413 - v9405)
  t351 = (v9431 * v9433)
  t352 = (v9433 - v8938)
  t353 = (v9447 - v9399)
  t354 = (v9435 - v8938)
  t355 = (v9471 - v9399)
  t356 = (v9399 + v8938)
  t357 = (v9562 | v9571)
  t358 = zext<?>(v9632)
  t359 = (v9633 | v9625)
  t360 = (v9642 * v9635)
  t361 = -(v9778)
  t362 = (v9778 + v9788)
  t363 = (v9792 - v9788)
  t364 = (v9860 * v9571)
  t365 = (v9872 - v9868)
  t366 = (v9882 + v9874)
  t367 = (v9868 + v9848)
  t368 = (v9900 + v9892)
  t369 = (v9933 + v6383)
  t370 = (v9935 * v6610)
  t371 = (v9961 + v9943)
  t372 = (v10014 * v9571)
  t373 = -(v10022)
  t374 = (v10034 + v10026)
  t375 = (v10026 - v10044)
  t376 = (v10056 + v10048)
  t377 = (v10078 + v10070)
  t378 = (v10102 + v10100)
  t379 = (v10116 + v10022)
  t380 = (v10124 + v10044)
  t381 = (v10164 + v10156)
  t382 = (v10166 + v9223)
  t383 = (v10350 * v10348)
  t384 = (v10356 >> 0x20)
  t385 = (v10365 >> 0x3c)
  t386 = (v10358 >> (zext<64>(extract<7:0>(v10367)) & 0x3f))
  t387 = (v10374 ^ v10352)
  t388 = (v10383 * v10348)
  t389 = (v10390 ^ v10344)
  t390 = (v10346 << 0x30)
  t391 = (v10401 | v10240)
  t392 = (v10415 * v10394)
  t393 = -(v10417)
  t394 = (v10433 * v10394)
  t395 = (v10439 ^ v10344)
  t396 = (v10441 ^ v10435)
  t397 = (v10455 * v10394)
  t398 = (v10461 - v10457)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<63:56>(v2403)
  t463 = extract<55:48>(v2403)
  t464 = extract<47:40>(v2403)
  t465 = extract<39:32>(v2403)
  t466 = extract<31:24>(v2403)
  t467 = extract<23:16>(v2403)
  t468 = extract<15:8>(v2403)
  t469 = extract<63:56>(v2059)
  t470 = extract<55:48>(v2059)
  t471 = extract<47:40>(v2059)
  t472 = extract<39:32>(v2059)
  t473 = extract<31:24>(v2059)
  t474 = extract<23:16>(v2059)
  t475 = extract<15:8>(v2059)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2805)
  t484 = extract<55:48>(v2805)
  t485 = extract<47:40>(v2805)
  t486 = extract<39:32>(v2805)
  t487 = extract<31:24>(v2805)
  t488 = extract<23:16>(v2805)
  t489 = extract<15:8>(v2805)
  t490 = extract<63:56>(v2818)
  t491 = extract<55:48>(v2818)
  t492 = extract<47:40>(v2818)
  t493 = extract<39:32>(v2818)
  t494 = extract<31:24>(v2818)
  t495 = extract<23:16>(v2818)
  t496 = extract<15:8>(v2818)
  t497 = extract<63:56>(v2967)
  t498 = extract<55:48>(v2967)
  t499 = extract<47:40>(v2967)
  t500 = extract<39:32>(v2967)
  t501 = extract<31:24>(v2967)
  t502 = extract<23:16>(v2967)
  t503 = extract<15:8>(v2967)
  t504 = extract<63:56>(v2980)
  t505 = extract<55:48>(v2980)
  t506 = extract<47:40>(v2980)
  t507 = extract<39:32>(v2980)
  t508 = extract<31:24>(v2980)
  t509 = extract<23:16>(v2980)
  t510 = extract<15:8>(v2980)
  t511 = extract<63:56>(v3006)
  t512 = extract<55:48>(v3006)
  t513 = extract<47:40>(v3006)
  t514 = extract<39:32>(v3006)
  t515 = extract<31:24>(v3006)
  t516 = extract<23:16>(v3006)
  t517 = extract<15:8>(v3006)
  t518 = extract<63:56>(v3032)
  t519 = extract<55:48>(v3032)
  t520 = extract<47:40>(v3032)
  t521 = extract<39:32>(v3032)
  t522 = extract<31:24>(v3032)
  t523 = extract<23:16>(v3032)
  t524 = extract<15:8>(v3032)
  t525 = extract<63:56>(v3045)
  t526 = extract<55:48>(v3045)
  t527 = extract<47:40>(v3045)
  t528 = extract<39:32>(v3045)
  t529 = extract<31:24>(v3045)
  t530 = extract<23:16>(v3045)
  t531 = extract<15:8>(v3045)
  t532 = extract<63:56>(v3060)
  t533 = extract<55:48>(v3060)
  t534 = extract<47:40>(v3060)
  t535 = extract<39:32>(v3060)
  t536 = extract<31:24>(v3060)
  t537 = extract<23:16>(v3060)
  t538 = extract<15:8>(v3060)
  t539 = extract<31:0>(v2963)
  t540 = (v3511 & 0x3ffffff)
  t541 = (0xa85ba158 + extract<31:0>(v2963))
  t542 = (v3524 & 0x3ffffff)
  t543 = extract<31:0>(v3565)
  t544 = (v3572 & 0x3ffffff)
  t545 = (v3514 - v3533)
  t546 = (0x2a + extract<31:0>(v3598))
  t547 = (extract<31:0>(v3565) + v3600)
  t548 = extract<31:0>(v3643)
  t549 = (v3609 & 0x3ffffff)
  t550 = (v3575 - v3659)
  t551 = (v3600 & 0x3ffffff)
  t552 = (extract<31:0>(v3698) & extract<31:0>(v3598))
  t553 = (v3700 | extract<31:0>(v3682))
  t554 = (v3708 + v3650)
  t555 = extract<31:0>(v4012)
  t556 = extract<31:0>(v4025)
  t557 = (((v4010 == 0) ? 0x1 : 0x0) - (((v4010 == 0) ? 0x1 : 0x0) - 0xff))
  t558 = ((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7))
  t559 = extract<31:0>(v4061)
  t560 = extract<31:0>((v4081 * 0x8))
  t561 = (((((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0) - zext<?>(v4072)) - (((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0))
  t562 = extract<31:24>((v4081 * 0x8))
  t563 = extract<23:16>((v4081 * 0x8))
  t564 = extract<15:8>((v4081 * 0x8))
  t565 = (((extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) - ((((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0) << 0x6))
  t566 = extract<31:0>(v4411)
  t567 = ((v4437 == 1) ? 0x1 : 0x0)
  t568 = ((v4746 == 1) ? 0x1 : 0x0)
  t569 = ((v5283 == 1) ? 0x1 : 0x0)
  t570 = extract<63:56>(v6272)
  t571 = extract<55:48>(v6272)
  t572 = extract<47:40>(v6272)
  t573 = extract<39:32>(v6272)
  t574 = extract<31:24>(v6272)
  t575 = extract<23:16>(v6272)
  t576 = extract<15:8>(v6272)
  t577 = extract<63:56>(v6312)
  t578 = extract<55:48>(v6312)
  t579 = extract<47:40>(v6312)
  t580 = extract<39:32>(v6312)
  t581 = extract<31:24>(v6312)
  t582 = extract<23:16>(v6312)
  t583 = extract<15:8>(v6312)
  t584 = extract<63:56>(v6383)
  t585 = extract<55:48>(v6383)
  t586 = extract<47:40>(v6383)
  t587 = extract<39:32>(v6383)
  t588 = extract<31:24>(v6383)
  t589 = extract<23:16>(v6383)
  t590 = extract<15:8>(v6383)
  t591 = extract<63:56>(v6410)
  t592 = extract<55:48>(v6410)
  t593 = extract<47:40>(v6410)
  t594 = extract<39:32>(v6410)
  t595 = extract<31:24>(v6410)
  t596 = extract<23:16>(v6410)
  t597 = extract<15:8>(v6410)
  t598 = (extract<31:0>(v6565) & 0x1)
  t599 = extract<63:56>(v6610)
  t600 = extract<55:48>(v6610)
  t601 = extract<47:40>(v6610)
  t602 = extract<39:32>(v6610)
  t603 = extract<31:24>(v6609)
  t604 = extract<23:16>(v6609)
  t605 = extract<15:8>(v6609)
  t606 = extract<63:56>(v7602)
  t607 = extract<55:48>(v7602)
  t608 = extract<47:40>(v7602)
  t609 = extract<39:32>(v7602)
  t610 = extract<31:24>(v7602)
  t611 = extract<23:16>(v7602)
  t612 = extract<15:8>(v7602)
  t613 = extract<63:56>(v7633)
  t614 = extract<55:48>(v7633)
  t615 = extract<47:40>(v7633)
  t616 = extract<39:32>(v7633)
  t617 = extract<31:24>(v7633)
  t618 = extract<23:16>(v7633)
  t619 = extract<15:8>(v7633)
  t620 = extract<63:56>(v7653)
  t621 = extract<55:48>(v7653)
  t622 = extract<47:40>(v7653)
  t623 = extract<39:32>(v7653)
  t624 = extract<31:24>(v7653)
  t625 = extract<23:16>(v7653)
  t626 = extract<15:8>(v7653)
  t627 = extract<63:56>(v7875)
  t628 = extract<55:48>(v7875)
  t629 = extract<47:40>(v7875)
  t630 = extract<39:32>(v7875)
  t631 = extract<31:24>(v7875)
  t632 = extract<23:16>(v7875)
  t633 = extract<15:8>(v7875)
  t634 = ((v8006 == 0) ? 0x1 : 0x0)
  t635 = zext<?>(v8019)
  t636 = extract<63:56>(v8113)
  t637 = extract<55:48>(v8113)
  t638 = extract<47:40>(v8113)
  t639 = extract<39:32>(v8113)
  t640 = extract<31:24>(v8113)
  t641 = extract<23:16>(v8113)
  t642 = extract<15:8>(v8113)
  t643 = extract<63:56>(v8257)
  t644 = extract<55:48>(v8257)
  t645 = extract<47:40>(v8257)
  t646 = extract<39:32>(v8257)
  t647 = extract<31:24>(v8257)
  t648 = extract<23:16>(v8257)
  t649 = extract<15:8>(v8257)
  t650 = extract<31:0>(v8280)
  t651 = extract<31:24>(v8280)
  t652 = extract<23:16>(v8280)
  t653 = extract<15:8>(v8280)
  t654 = (v8321 & 0x3ffffff)
  t655 = (v8290 & 0x3ffffff)
  t656 = extract<31:0>(v8353)
  t657 = (v8360 & 0x3ffffff)
  t658 = -(v8334)
  t659 = (v8382 & 0x3ffffff)
  t660 = -(extract<31:0>(v8425))
  t661 = (0x3ffffff & v8453)
  t662 = extract<31:0>(v8486)
  t663 = (v8462 - v8437)
  t664 = (v8385 + extract<31:0>(v8425))
  t665 = -(v8601)
  t666 = (v8610 & 0x3ffffff)
  t667 = (extract<31:0>(v8633) & extract<31:0>(v8425))
  t668 = (v8635 | extract<31:0>(v8599))
  t669 = (v8643 + v8504)
  t670 = (v8660 - v8651)
  t671 = extract<63:56>(v8702)
  t672 = extract<55:48>(v8702)
  t673 = extract<47:40>(v8702)
  t674 = extract<39:32>(v8702)
  t675 = extract<31:24>(v8702)
  t676 = extract<23:16>(v8702)
  t677 = extract<15:8>(v8702)
  t678 = extract<31:0>(v8828)
  t679 = (v8810 - v8803)
  t680 = (extract<31:0>(v8828) + zext<?>(v8847))
  t681 = (v8853 - (v8837 + zext<?>(v8871)))
  t682 = extract<63:56>(v8902)
  t683 = extract<55:48>(v8902)
  t684 = extract<47:40>(v8902)
  t685 = extract<39:32>(v8902)
  t686 = extract<31:24>(v8902)
  t687 = extract<23:16>(v8902)
  t688 = extract<15:8>(v8902)
  t689 = extract<63:56>(v8923)
  t690 = extract<55:48>(v8923)
  t691 = extract<47:40>(v8923)
  t692 = extract<39:32>(v8923)
  t693 = extract<31:24>(v8923)
  t694 = extract<23:16>(v8923)
  t695 = extract<15:8>(v8923)
  t696 = (v8290 & 0xfffffff)
  t697 = extract<31:0>(v8996)
  t698 = -(v8959)
  t699 = (v9003 + extract<31:0>(v9029))
  t700 = (v9050 & 0xfffffff)
  t701 = (v9050 - v9006)
  t702 = (v9069 - extract<31:0>(v9048))
  t703 = (0xfffffff & v9078)
  t704 = extract<63:56>(v9102)
  t705 = extract<55:48>(v9102)
  t706 = extract<47:40>(v9102)
  t707 = extract<39:32>(v9102)
  t708 = extract<31:24>(v9102)
  t709 = extract<23:16>(v9102)
  t710 = extract<15:8>(v9102)
  t711 = extract<63:56>(v9120)
  t712 = extract<55:48>(v9120)
  t713 = extract<47:40>(v9120)
  t714 = extract<39:32>(v9120)
  t715 = extract<31:24>(v9120)
  t716 = extract<23:16>(v9120)
  t717 = extract<15:8>(v9120)
  t718 = -(v9061)
  t719 = (extract<31:0>(v8996) + extract<31:0>(v9029))
  t720 = (v9181 & 0xfffffff)
  t721 = (v9087 - v9061)
  t722 = extract<63:56>(v9223)
  t723 = extract<55:48>(v9223)
  t724 = extract<47:40>(v9223)
  t725 = extract<39:32>(v9223)
  t726 = extract<31:24>(v9223)
  t727 = extract<23:16>(v9223)
  t728 = extract<15:8>(v9223)
  t729 = extract<63:56>(v9236)
  t730 = extract<55:48>(v9236)
  t731 = extract<47:40>(v9236)
  t732 = extract<39:32>(v9236)
  t733 = extract<31:24>(v9236)
  t734 = extract<23:16>(v9236)
  t735 = extract<15:8>(v9236)
  t736 = extract<63:56>(v9249)
  t737 = extract<55:48>(v9249)
  t738 = extract<47:40>(v9249)
  t739 = extract<39:32>(v9249)
  t740 = extract<31:24>(v9249)
  t741 = extract<23:16>(v9249)
  t742 = extract<15:8>(v9249)
  t743 = extract<63:56>(v9262)
  t744 = extract<55:48>(v9262)
  t745 = extract<47:40>(v9262)
  t746 = extract<39:32>(v9262)
  t747 = extract<31:24>(v9262)
  t748 = extract<23:16>(v9262)
  t749 = extract<15:8>(v9262)
  t750 = extract<63:56>(v8768)
  t751 = extract<55:48>(v8768)
  t752 = extract<47:40>(v8768)
  t753 = extract<39:32>(v8768)
  t754 = extract<31:24>(v8768)
  t755 = extract<23:16>(v8768)
  t756 = extract<15:8>(v8768)
  t757 = (v9006 + extract<31:0>(v9048))
  t758 = -(v9288)
  t759 = (v9297 & 0xfffffff)
  t760 = ((v9135 + (((((~(v9023) & ~(v9027)) == 1) ? 0x1 : 0x0) & ((v9195 == 1) ? 0x1 : 0x0)) | (((~(v9156) & ~(v9160)) == 1) ? 0x1 : 0x0))) - ((((((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0) & ((v9311 == 1) ? 0x1 : 0x0)) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9120)))
  t761 = zext<?>(v9370)
  t762 = extract<63:56>(v9531)
  t763 = extract<55:48>(v9531)
  t764 = extract<47:40>(v9531)
  t765 = extract<39:32>(v9531)
  t766 = extract<31:24>(v9531)
  t767 = extract<23:16>(v9531)
  t768 = extract<15:8>(v9531)
  t769 = zext<?>(v4423)
  t770 = extract<63:56>(v9820)
  t771 = extract<55:48>(v9820)
  t772 = extract<47:40>(v9820)
  t773 = extract<39:32>(v9820)
  t774 = extract<31:24>(v9820)
  t775 = extract<23:16>(v9820)
  t776 = extract<15:8>(v9820)
  t777 = extract<63:56>(v9914)
  t778 = extract<55:48>(v9914)
  t779 = extract<47:40>(v9914)
  t780 = extract<39:32>(v9914)
  t781 = extract<31:24>(v9914)
  t782 = extract<23:16>(v9914)
  t783 = extract<15:8>(v9914)
  t784 = extract<63:56>(v9969)
  t785 = extract<55:48>(v9969)
  t786 = extract<47:40>(v9969)
  t787 = extract<39:32>(v9969)
  t788 = extract<31:24>(v9969)
  t789 = extract<23:16>(v9969)
  t790 = extract<15:8>(v9969)
  t791 = extract<63:56>(v10222)
  t792 = extract<55:48>(v10222)
  t793 = extract<47:40>(v10222)
  t794 = extract<39:32>(v10222)
  t795 = extract<31:24>(v10222)
  t796 = extract<23:16>(v10222)
  t797 = extract<15:8>(v10222)
  t798 = extract<63:56>(v10230)
  t799 = extract<55:48>(v10230)
  t800 = extract<47:40>(v10230)
  t801 = extract<39:32>(v10230)
  t802 = extract<31:24>(v10230)
  t803 = extract<23:16>(v10230)
  t804 = extract<15:8>(v10230)
  t805 = extract<63:56>(v10262)
  t806 = extract<55:48>(v10262)
  t807 = extract<47:40>(v10262)
  t808 = extract<39:32>(v10262)
  t809 = extract<31:24>(v10262)
  t810 = extract<23:16>(v10262)
  t811 = extract<15:8>(v10262)
  t812 = extract<63:56>(v10260)
  t813 = extract<55:48>(v10260)
  t814 = extract<47:40>(v10260)
  t815 = extract<39:32>(v10260)
  t816 = extract<31:24>(v10260)
  t817 = extract<23:16>(v10260)
  t818 = extract<15:8>(v10260)
  t819 = extract<7:0>(v10408)
  t820 = (0x2 * extract<7:0>(v10408))
  t821 = (0x3 * extract<7:0>(v10408))
  t822 = (0x4 * extract<7:0>(v10408))
  t823 = (0x5 * extract<7:0>(v10408))
  t824 = (0x6 * extract<7:0>(v10408))
  t825 = (0x7 * extract<7:0>(v10408))
  t826 = (0x8 * extract<7:0>(v10408))
  t827 = (0x9 * extract<7:0>(v10408))
  t828 = (0xa * extract<7:0>(v10408))
  t829 = (0xb * extract<7:0>(v10408))
  t830 = (0xc * extract<7:0>(v10408))
  t831 = (0xd * extract<7:0>(v10408))
  t832 = (0xe * extract<7:0>(v10408))
  t833 = (0xf * extract<7:0>(v10408))
  t834 = (0x10 * extract<7:0>(v10408))
  t835 = (0x11 * extract<7:0>(v10408))
  t836 = (0x12 * extract<7:0>(v10408))
  t837 = (0x13 * extract<7:0>(v10408))
  t838 = (0x14 * extract<7:0>(v10408))
  t839 = (0x15 * extract<7:0>(v10408))
  t840 = (0x16 * extract<7:0>(v10408))
  t841 = (0x17 * extract<7:0>(v10408))
  t842 = (0x18 * extract<7:0>(v10408))
  t843 = (0x19 * extract<7:0>(v10408))
  t844 = (0x1a * extract<7:0>(v10408))
  t845 = (0x1b * extract<7:0>(v10408))
  t846 = (0x1c * extract<7:0>(v10408))
  t847 = (0x1d * extract<7:0>(v10408))
  t848 = (0x1e * extract<7:0>(v10408))
  t849 = (0x1f * extract<7:0>(v10408))
  t850 = (0x20 * extract<7:0>(v10408))
  t851 = (0x21 * extract<7:0>(v10408))
  t852 = (0x22 * extract<7:0>(v10408))
  t853 = (0x23 * extract<7:0>(v10408))
  t854 = (0x24 * extract<7:0>(v10408))
  t855 = (0x25 * extract<7:0>(v10408))
  t856 = (0x26 * extract<7:0>(v10408))
  t857 = (0x27 * extract<7:0>(v10408))
  t858 = (0x28 * extract<7:0>(v10408))
  t859 = (0x29 * extract<7:0>(v10408))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b6c309: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bbc4ed: mov rbp, rsp
    rbp = v2770;

    // 0x141bbc4f7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bbc502: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141bbc50b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bbc51d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bbc529: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141bbc559: mov rax, rdi
    rax = v2844;

    // 0x141bbc562: mov r8, rax
    r8 = v2891;

    // 0x141bbc580: mov rax, r9
    rax = v2857;

    // 0x141bbc595: mov rdx, rax
    rdx = v2925;

    // 0x141bbc5a4: imul r9, qword ptr [r12 + 0x150]
    r9 = t1;

    // 0x141bbc5ad: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141bbc5b9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141bbc5c5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141bbc5d4: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141bbc5e3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141bbc5f2: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141bbc601: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141bbc60d: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141bbc615: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141bbc658: mov rdx, r8
    rdx = v2907;

    // 0x141bbc67e: mov rbx, rax
    rbx = v3162;

    // 0x141bbc688: mov rcx, rbx
    rcx = v3175;

    // 0x141bbc68f: mov r10, rbx
    r10 = v3175;

    // 0x141bbc6aa: mov r12, rax
    r12 = v3162;

    // 0x141bbc6b4: mov rcx, r12
    rcx = v3226;

    // 0x141bbc6bb: mov r13, r12
    r13 = v3226;

    // 0x141bbc6c2: shr r13, cl
    r13 = v3241;

    // 0x141bbc6ed: mov r15, rax
    r15 = v3162;

    // 0x141bbc6f7: mov rcx, r15
    rcx = v3304;

    // 0x141bbc6fe: mov r12, r15
    r12 = v3304;

    // 0x141bbc729: mov r12, rax
    r12 = v3162;

    // 0x141bbc733: mov rcx, r12
    rcx = v3371;

    // 0x141bbc73a: mov r13, r12
    r13 = v3371;

    // 0x141bbc763: mov rcx, rbx
    rcx = v3353;

    // 0x141bbc77b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2946;

    // 0x141bbc7a1: mov r12d, r9d
    r12 = t2;

    // 0x141bbc7a4: and r12d, edx
    r12 = t3;

    // 0x141bbc7a7: mov r11, rax
    r11 = v3162;

    // 0x141bbc7aa: add eax, r9d
    rax = t4;

    // 0x141bbc7ad: and eax, edx
    rax = t5;

    // 0x141bbc7af: mov rcx, r11
    rcx = v3522;

    // 0x141bbc7b2: mov rbx, r11
    rbx = v3522;

    // 0x141bbc7c0: mov r13, r9
    r13 = v2963;

    // 0x141bbc7c3: shr r13, 0x1a
    r13 = t6;

    // 0x141bbc7c7: mov r15d, r13d
    r15 = t7;

    // 0x141bbc7ca: and r15d, edx
    r15 = t8;

    // 0x141bbc7d3: seta r11b
    r11 = t9;

    // 0x141bbc7d7: add ecx, r11d
    rcx = t10;

    // 0x141bbc7da: add r13d, ecx
    r13 = t11;

    // 0x141bbc7dd: mov r12d, r13d
    r12 = t11;

    // 0x141bbc7e0: shl r13, 0x1a
    r13 = t12;

    // 0x141bbc7e4: or rax, r13
    rax = t13;

    // 0x141bbc7e7: mov r13, rbx
    r13 = v3543;

    // 0x141bbc7ee: shr r9, 0x34
    r9 = t14;

    // 0x141bbc7f2: add r9d, r13d
    r9 = t15;

    // 0x141bbc7f5: and r12d, edx
    r12 = t16;

    // 0x141bbc7fe: seta r13b
    r13 = t17;

    // 0x141bbc80b: sete r15b
    r15 = t18;

    // 0x141bbc80f: and r15d, r11d
    r15 = t19;

    // 0x141bbc812: or r15d, r13d
    r15 = t20;

    // 0x141bbc815: add r15d, r9d
    r15 = t21;

    // 0x141bbc818: shl r15, 0x34
    r15 = t22;

    // 0x141bbc826: and rax, rcx
    rax = t23;

    // 0x141bbc829: or rax, r15
    rax = t24;

    // 0x141bbc836: mov r15, rax
    r15 = v3741;

    // 0x141bbc839: xor r15, r11
    r15 = t25;

    // 0x141bbc83c: imul r15, r11
    r15 = t26;

    // 0x141bbc840: mov rcx, r15
    rcx = v3759;

    // 0x141bbc843: shr rcx, 0x3c
    rcx = t27;

    // 0x141bbc847: mov r9, r15
    r9 = v3759;

    // 0x141bbc84a: shr r9, 0x20
    r9 = t28;

    // 0x141bbc84e: shr r9, cl
    r9 = t29;

    // 0x141bbc85b: mov rbx, rax
    rbx = v3741;

    // 0x141bbc85e: xor rbx, r12
    rbx = t30;

    // 0x141bbc861: imul rbx, r12
    rbx = t31;

    // 0x141bbc865: mov rcx, rbx
    rcx = v3799;

    // 0x141bbc868: shr rcx, 0x3c
    rcx = t32;

    // 0x141bbc86c: mov r13, rbx
    r13 = v3799;

    // 0x141bbc86f: shr r13, 0x20
    r13 = t33;

    // 0x141bbc873: shr r13, cl
    r13 = t34;

    // 0x141bbc876: xor r9, r15
    r9 = t35;

    // 0x141bbc879: imul r9, r11
    r9 = t36;

    // 0x141bbc87d: xor r13, rbx
    r13 = t37;

    // 0x141bbc880: imul r13, r12
    r13 = t38;

    // 0x141bbc884: xor r13, r9
    r13 = t39;

    // 0x141bbc891: xor r11, r13
    r11 = t40;

    // 0x141bbc89e: mov r15, rax
    r15 = v3741;

    // 0x141bbc8a1: xor r15, rbx
    r15 = t41;

    // 0x141bbc8a4: imul r15, rbx
    r15 = t42;

    // 0x141bbc8a8: mov rcx, r15
    rcx = v3877;

    // 0x141bbc8ab: shr rcx, 0x3c
    rcx = t43;

    // 0x141bbc8af: mov r12, r15
    r12 = v3877;

    // 0x141bbc8b2: shr r12, 0x20
    r12 = t44;

    // 0x141bbc8b6: shr r12, cl
    r12 = t45;

    // 0x141bbc8b9: xor r12, r15
    r12 = t46;

    // 0x141bbc8bc: imul r12, rbx
    r12 = t47;

    // 0x141bbc8c0: xor r12, r9
    r12 = t48;

    // 0x141bbc8cd: xor rbx, r12
    rbx = t49;

    // 0x141bbc8d0: or rbx, r11
    rbx = t50;

    // 0x141bbc8dd: xor rax, r11
    rax = t51;

    // 0x141bbc8e0: imul rax, r11
    rax = t52;

    // 0x141bbc8e4: mov rcx, rax
    rcx = v3949;

    // 0x141bbc8e7: shr rcx, 0x3c
    rcx = t53;

    // 0x141bbc8eb: mov r15, rax
    r15 = v3949;

    // 0x141bbc8ee: shr r15, 0x20
    r15 = t54;

    // 0x141bbc8f2: shr r15, cl
    r15 = t55;

    // 0x141bbc8f5: xor r15, rax
    r15 = t56;

    // 0x141bbc8f8: imul r15, r11
    r15 = t57;

    // 0x141bbc8fc: xor r15, r9
    r15 = t58;

    // 0x141bbc909: xor rax, r15
    rax = t59;

    // 0x141bbc90c: or rax, rbx
    rax = t60;

    // 0x141bbc90f: setne cl
    rcx = t61;

    // 0x141bbc916: mov ebx, ecx
    rbx = t62;

    // 0x141bbc918: sbb bl, 0xff
    rbx = t63;

    // 0x141bbc91b: or rax, r10
    rax = t64;

    // 0x141bbc91e: setne al
    rax = t65;

    // 0x141bbc921: mov r9d, ebx
    r9 = t66;

    // 0x141bbc924: sub r9b, al
    r9 = t67;

    // 0x141bbc929: seta al
    rax = t68;

    // 0x141bbc92c: and r9b, 7
    r9 = t69;

    // 0x141bbc933: mov ecx, eax
    rcx = t70;

    // 0x141bbc935: sbb cl, 0
    rcx = t71;

    // 0x141bbc938: lea edx, [rcx*8]
    rdx = t72;

    // 0x141bbc93f: or dl, r9b
    rdx = t73;

    // 0x141bbc944: seta bl
    rbx = t74;

    // 0x141bbc954: mov r14, rsi
    r14 = v3464;

    // 0x141bbc957: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2907;

    // 0x141bbc968: mov r15, rdi
    r15 = v3058;

    // 0x141bbc96b: xor r15, r11
    r15 = t75;

    // 0x141bbc96e: imul r15, r11
    r15 = t76;

    // 0x141bbc972: mov rcx, r15
    rcx = v4141;

    // 0x141bbc975: shr rcx, 0x3c
    rcx = t77;

    // 0x141bbc979: mov r10, r15
    r10 = v4141;

    // 0x141bbc97c: shr r10, 0x20
    r10 = t78;

    // 0x141bbc980: shr r10, cl
    r10 = t79;

    // 0x141bbc990: xor r10, r15
    r10 = t80;

    // 0x141bbc993: imul r10, r11
    r10 = t81;

    // 0x141bbc9a1: mov r11, rdi
    r11 = v3058;

    // 0x141bbc9a4: xor r11, rax
    r11 = t82;

    // 0x141bbc9a7: imul r11, rax
    r11 = t83;

    // 0x141bbc9ab: mov rcx, r11
    rcx = v4202;

    // 0x141bbc9ae: shr rcx, 0x3c
    rcx = t84;

    // 0x141bbc9b2: mov r15, r11
    r15 = v4202;

    // 0x141bbc9b5: shr r15, 0x20
    r15 = t85;

    // 0x141bbc9b9: shr r15, cl
    r15 = t86;

    // 0x141bbc9bc: xor r15, r11
    r15 = t87;

    // 0x141bbc9bf: imul r15, rax
    r15 = t88;

    // 0x141bbc9c3: xor r15, r10
    r15 = t89;

    // 0x141bbc9d0: mov r12, rdi
    r12 = v3058;

    // 0x141bbc9d3: xor r12, rax
    r12 = t90;

    // 0x141bbc9d6: imul r12, rax
    r12 = t91;

    // 0x141bbc9da: mov rcx, r12
    rcx = v4260;

    // 0x141bbc9dd: shr rcx, 0x3c
    rcx = t92;

    // 0x141bbc9e1: mov r11, r12
    r11 = v4260;

    // 0x141bbc9e4: shr r11, 0x20
    r11 = t93;

    // 0x141bbc9e8: shr r11, cl
    r11 = t94;

    // 0x141bbc9f5: xor r13, r15
    r13 = t95;

    // 0x141bbc9f8: xor r11, r12
    r11 = t96;

    // 0x141bbc9fb: imul r11, rax
    r11 = t97;

    // 0x141bbc9ff: xor r11, r10
    r11 = t98;

    // 0x141bbca0c: xor rdi, rax
    rdi = t99;

    // 0x141bbca0f: imul rdi, rax
    rdi = t100;

    // 0x141bbca13: mov rcx, rdi
    rcx = v4325;

    // 0x141bbca16: shr rcx, 0x3c
    rcx = t101;

    // 0x141bbca1a: mov r15, rdi
    r15 = v4325;

    // 0x141bbca1d: shr r15, 0x20
    r15 = t102;

    // 0x141bbca21: shr r15, cl
    r15 = t103;

    // 0x141bbca2e: xor rcx, r11
    rcx = t104;

    // 0x141bbca31: or rcx, r13
    rcx = t105;

    // 0x141bbca34: xor r15, rdi
    r15 = t106;

    // 0x141bbca37: imul r15, rax
    r15 = t107;

    // 0x141bbca3b: xor r15, r10
    r15 = t108;

    // 0x141bbca48: xor rax, r15
    rax = t109;

    // 0x141bbca4b: and dl, 0x3f
    rdx = t110;

    // 0x141bbca4e: shl bl, 6
    rbx = t111;

    // 0x141bbca51: sub dl, bl
    rdx = t112;

    // 0x141bbca59: mov r12, qword ptr [rbp - 0x20]
    r12 = v2876;

    // 0x141bbca61: or rax, rcx
    rax = t113;

    // 0x141bbca8e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2980;

    // 0x141bbca92: mov r10, rdx
    r10 = v4468;

    // 0x141bbca95: xor r10, r9
    r10 = t114;

    // 0x141bbca98: imul r10, r9
    r10 = t115;

    // 0x141bbca9c: mov rcx, r10
    rcx = v4479;

    // 0x141bbca9f: shr rcx, 0x3c
    rcx = t116;

    // 0x141bbcaa3: mov r8, r10
    r8 = v4479;

    // 0x141bbcaa6: shr r8, 0x20
    r8 = t117;

    // 0x141bbcaaa: shr r8, cl
    r8 = t118;

    // 0x141bbcaba: xor r8, r10
    r8 = t119;

    // 0x141bbcabd: imul r8, r9
    r8 = t120;

    // 0x141bbcacb: mov r9, rdx
    r9 = v4468;

    // 0x141bbcace: xor r9, rax
    r9 = t121;

    // 0x141bbcad1: imul r9, rax
    r9 = t122;

    // 0x141bbcad5: mov rcx, r9
    rcx = v4540;

    // 0x141bbcad8: shr rcx, 0x3c
    rcx = t123;

    // 0x141bbcadc: mov r10, r9
    r10 = v4540;

    // 0x141bbcadf: shr r10, 0x20
    r10 = t124;

    // 0x141bbcae3: shr r10, cl
    r10 = t125;

    // 0x141bbcae6: xor r10, r9
    r10 = t126;

    // 0x141bbcae9: imul r10, rax
    r10 = t127;

    // 0x141bbcaed: xor r10, r8
    r10 = t128;

    // 0x141bbcafa: mov r11, rdx
    r11 = v4468;

    // 0x141bbcafd: xor r11, rax
    r11 = t129;

    // 0x141bbcb00: imul r11, rax
    r11 = t130;

    // 0x141bbcb04: mov rcx, r11
    rcx = v4598;

    // 0x141bbcb07: shr rcx, 0x3c
    rcx = t131;

    // 0x141bbcb0b: mov r9, r11
    r9 = v4598;

    // 0x141bbcb0e: shr r9, 0x20
    r9 = t132;

    // 0x141bbcb12: shr r9, cl
    r9 = t133;

    // 0x141bbcb1f: xor rbx, r10
    rbx = t134;

    // 0x141bbcb22: xor r9, r11
    r9 = t135;

    // 0x141bbcb25: imul r9, rax
    r9 = t136;

    // 0x141bbcb29: xor r9, r8
    r9 = t137;

    // 0x141bbcb36: xor rdx, rax
    rdx = t138;

    // 0x141bbcb39: imul rdx, rax
    rdx = t139;

    // 0x141bbcb3d: mov rcx, rdx
    rcx = v4663;

    // 0x141bbcb40: shr rcx, 0x3c
    rcx = t140;

    // 0x141bbcb44: mov r10, rdx
    r10 = v4663;

    // 0x141bbcb47: shr r10, 0x20
    r10 = t141;

    // 0x141bbcb4b: shr r10, cl
    r10 = t142;

    // 0x141bbcb58: xor rcx, r9
    rcx = t143;

    // 0x141bbcb5b: or rcx, rbx
    rcx = t144;

    // 0x141bbcb5e: xor r10, rdx
    r10 = t145;

    // 0x141bbcb61: imul r10, rax
    r10 = t146;

    // 0x141bbcb65: xor r10, r8
    r10 = t147;

    // 0x141bbcb72: xor rax, r10
    rax = t148;

    // 0x141bbcb75: mov rsi, r12
    rsi = v4426;

    // 0x141bbcb7c: or rax, rcx
    rax = t149;

    // 0x141bbcb8e: mov r10, r14
    r10 = v4118;

    // 0x141bbcb94: mov rax, qword ptr [rbp - 0x98]
    rax = v3019;

    // 0x141bbcbac: mov rcx, r12
    rcx = v4783;

    // 0x141bbcbaf: mov r9, qword ptr [rbp - 8]
    r9 = v2844;

    // 0x141bbcbf5: mov r11, r13
    r11 = v4439;

    // 0x141bbcbfe: sub rdi, rcx
    rdi = v4884;

    // 0x141bbcc01: add rcx, r8
    rcx = v4756;

    // 0x141bbcc04: imul rdi, rdx
    rdi = v4892;

    // 0x141bbcc32: add rcx, r8
    rcx = v4955;

    // 0x141bbcc3f: mov rdx, qword ptr [rax + rcx]
    rdx = t150;

    // 0x141bbcc6b: mov rbx, rdx
    rbx = v4977;

    // 0x141bbcc6e: xor rbx, r8
    rbx = t151;

    // 0x141bbcc71: imul rbx, r8
    rbx = t152;

    // 0x141bbcc75: mov rcx, rbx
    rcx = v5017;

    // 0x141bbcc78: shr rcx, 0x3c
    rcx = t153;

    // 0x141bbcc7c: mov r9, rbx
    r9 = v5017;

    // 0x141bbcc7f: shr r9, 0x20
    r9 = t154;

    // 0x141bbcc83: shr r9, cl
    r9 = t155;

    // 0x141bbcc90: mov r15, rdx
    r15 = v4977;

    // 0x141bbcc93: xor r15, r14
    r15 = t156;

    // 0x141bbcc96: imul r15, r14
    r15 = t157;

    // 0x141bbcc9a: mov rcx, r15
    rcx = v5057;

    // 0x141bbcc9d: shr rcx, 0x3c
    rcx = t158;

    // 0x141bbcca1: mov rdi, r15
    rdi = v5057;

    // 0x141bbcca4: shr rdi, 0x20
    rdi = t159;

    // 0x141bbcca8: shr rdi, cl
    rdi = t160;

    // 0x141bbccab: xor r9, rbx
    r9 = t161;

    // 0x141bbccae: imul r9, r8
    r9 = t162;

    // 0x141bbccb2: xor rdi, r15
    rdi = t163;

    // 0x141bbccb5: imul rdi, r14
    rdi = t164;

    // 0x141bbccb9: xor r9, rdi
    r9 = t165;

    // 0x141bbccc6: xor r8, r9
    r8 = t166;

    // 0x141bbccd7: mov rbx, rdx
    rbx = v4977;

    // 0x141bbccda: xor rbx, r9
    rbx = t167;

    // 0x141bbccdd: imul rbx, r9
    rbx = t168;

    // 0x141bbcce1: mov rcx, rbx
    rcx = v5146;

    // 0x141bbcce4: shr rcx, 0x3c
    rcx = t169;

    // 0x141bbcce8: mov r14, rbx
    r14 = v5146;

    // 0x141bbcceb: shr r14, 0x20
    r14 = t170;

    // 0x141bbccef: shr r14, cl
    r14 = t171;

    // 0x141bbccf2: xor r14, rbx
    r14 = t172;

    // 0x141bbccf5: imul r14, r9
    r14 = t173;

    // 0x141bbccf9: xor r14, rdi
    r14 = t174;

    // 0x141bbcd06: xor r9, r14
    r9 = t175;

    // 0x141bbcd13: xor rdx, rbx
    rdx = t176;

    // 0x141bbcd16: imul rdx, rbx
    rdx = t177;

    // 0x141bbcd1a: mov rcx, rdx
    rcx = v5211;

    // 0x141bbcd1d: shr rcx, 0x3c
    rcx = t178;

    // 0x141bbcd21: mov r15, rdx
    r15 = v5211;

    // 0x141bbcd24: shr r15, 0x20
    r15 = t179;

    // 0x141bbcd28: shr r15, cl
    r15 = t180;

    // 0x141bbcd2b: or r9, r8
    r9 = t181;

    // 0x141bbcd2e: xor r15, rdx
    r15 = t182;

    // 0x141bbcd31: imul r15, rbx
    r15 = t183;

    // 0x141bbcd35: xor r15, rdi
    r15 = t184;

    // 0x141bbcd42: xor rcx, r15
    rcx = t185;

    // 0x141bbcd49: or rcx, r9
    rcx = t186;

    // 0x141bbcd5e: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2993;

    // 0x141bbcd68: mov rax, r12
    rax = v5300;

    // 0x141bbcd7b: mov r15, qword ptr [rbp - 0x90]
    r15 = v4765;

    // 0x141bbcd86: add rax, rcx
    rax = v5291;

    // 0x141bbcd8c: mov rcx, r13
    rcx = v5342;

    // 0x141bbcd95: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4861;

    // 0x141bbcd99: imul rcx, rdx
    rcx = v5360;

    // 0x141bbcdeb: imul r9, rdi
    r9 = v5450;

    // 0x141bbce1f: add rax, rbx
    rax = v5521;

    // 0x141bbce55: add r12, rax
    r12 = v5558;

    // 0x141bbce5e: imul r13, rdx
    r13 = v5603;

    // 0x141bbce82: imul rcx, rdi
    rcx = v5642;

    // 0x141bbceb6: mov r9, rsi
    r9 = v4735;

    // 0x141bbceb9: add r12, r8
    r12 = v5713;

    // 0x141bbced0: mov r12, qword ptr [rbp - 0x30]
    r12 = v4789;

    // 0x141bbcee8: add r12, rax
    r12 = v5748;

    // 0x141bbcef1: imul r11, rdx
    r11 = v5795;

    // 0x141bbcef5: mov r13, rdx
    r13 = v5368;

    // 0x141bbcf18: imul rcx, rdi
    rcx = v5836;

    // 0x141bbcf4d: add r12, rsi
    r12 = v5907;

    // 0x141bbcf6e: mov rdx, r10
    rdx = v4754;

    // 0x141bbcf81: imul r8, rdi
    r8 = v5968;

    // 0x141bbcfb8: mov r11, rcx
    r11 = v6033;

    // 0x141bbcfc9: mov r10, qword ptr [rbp - 0x10]
    r10 = v2805;

    // 0x141bbcfcd: mov r9, r10
    r9 = v6049;

    // 0x141bbcfd0: xor r9, r8
    r9 = t187;

    // 0x141bbcfd3: imul r9, r8
    r9 = t188;

    // 0x141bbcfd7: mov rcx, r9
    rcx = v6060;

    // 0x141bbcfda: shr rcx, 0x3c
    rcx = t189;

    // 0x141bbcfde: mov rax, r9
    rax = v6060;

    // 0x141bbcfe1: shr rax, 0x20
    rax = t190;

    // 0x141bbcfe5: shr rax, cl
    rax = t191;

    // 0x141bbcfe8: add r11, rsi
    r11 = v6041;

    // 0x141bbcff2: xor rax, r9
    rax = t192;

    // 0x141bbcff5: imul rax, r8
    rax = t193;

    // 0x141bbd003: mov r8, r10
    r8 = v6049;

    // 0x141bbd006: mov r11, r10
    r11 = v6049;

    // 0x141bbd009: xor r8, rsi
    r8 = t194;

    // 0x141bbd00c: imul r8, rsi
    r8 = t195;

    // 0x141bbd010: mov rcx, r8
    rcx = v6132;

    // 0x141bbd013: shr rcx, 0x3c
    rcx = t196;

    // 0x141bbd017: mov r9, r8
    r9 = v6132;

    // 0x141bbd01a: shr r9, 0x20
    r9 = t197;

    // 0x141bbd01e: shr r9, cl
    r9 = t198;

    // 0x141bbd021: xor r9, r8
    r9 = t199;

    // 0x141bbd024: mov rbx, r9
    rbx = v6161;

    // 0x141bbd031: xor r10, r9
    r10 = t200;

    // 0x141bbd034: imul r10, r9
    r10 = t201;

    // 0x141bbd038: mov rcx, r10
    rcx = v6179;

    // 0x141bbd03b: shr rcx, 0x3c
    rcx = t202;

    // 0x141bbd03f: mov r8, r10
    r8 = v6179;

    // 0x141bbd042: shr r8, 0x20
    r8 = t203;

    // 0x141bbd046: shr r8, cl
    r8 = t204;

    // 0x141bbd049: imul rbx, rsi
    rbx = t205;

    // 0x141bbd04d: xor r8, r10
    r8 = t206;

    // 0x141bbd050: imul r8, r9
    r8 = t207;

    // 0x141bbd054: xor r8, rax
    r8 = t208;

    // 0x141bbd061: mov r9, r11
    r9 = v6123;

    // 0x141bbd064: xor r9, rsi
    r9 = t209;

    // 0x141bbd067: imul r9, rsi
    r9 = t210;

    // 0x141bbd06b: mov rcx, r9
    rcx = v6241;

    // 0x141bbd06e: shr rcx, 0x3c
    rcx = t211;

    // 0x141bbd072: mov r10, r9
    r10 = v6241;

    // 0x141bbd075: shr r10, 0x20
    r10 = t212;

    // 0x141bbd079: shr r10, cl
    r10 = t213;

    // 0x141bbd086: xor rcx, r8
    rcx = t214;

    // 0x141bbd089: mov r14, rcx
    r14 = v6272;

    // 0x141bbd090: xor r10, r9
    r10 = t215;

    // 0x141bbd093: imul r10, rsi
    r10 = t216;

    // 0x141bbd097: xor r10, rax
    r10 = t217;

    // 0x141bbd0a4: xor rcx, r10
    rcx = t218;

    // 0x141bbd0a7: mov r10, rcx
    r10 = v6312;

    // 0x141bbd0b8: mov r8, r11
    r8 = v6123;

    // 0x141bbd0bb: xor r8, rsi
    r8 = t219;

    // 0x141bbd0be: imul r8, rsi
    r8 = t220;

    // 0x141bbd0c2: mov rcx, r8
    rcx = v6343;

    // 0x141bbd0c5: shr rcx, 0x3c
    rcx = t221;

    // 0x141bbd0c9: mov r9, r8
    r9 = v6343;

    // 0x141bbd0cc: shr r9, 0x20
    r9 = t222;

    // 0x141bbd0d0: shr r9, cl
    r9 = t223;

    // 0x141bbd0d3: xor r9, r8
    r9 = t224;

    // 0x141bbd0d6: imul r9, rsi
    r9 = t225;

    // 0x141bbd0da: xor rbx, rax
    rbx = t226;

    // 0x141bbd0e4: xor r9, rax
    r9 = t227;

    // 0x141bbd0f1: xor rax, r9
    rax = t228;

    // 0x141bbd0f4: mov r8, rax
    r8 = v6410;

    // 0x141bbd125: mov r12, r15
    r12 = v5328;

    // 0x141bbd136: add rsi, r12
    rsi = v6465;

    // 0x141bbd139: mov rax, rdx
    rax = v5956;

    // 0x141bbd146: mov r15, rdx
    r15 = v5956;

    // 0x141bbd150: imul rsi, rcx
    rsi = v6467;

    // 0x141bbd164: add rax, rbx
    rax = t229;

    // 0x141bbd167: mov rcx, r10
    rcx = v6319;

    // 0x141bbd16a: or rcx, r14
    rcx = t230;

    // 0x141bbd16f: or rcx, r8
    rcx = t231;

    // 0x141bbd172: sete dl
    rdx = t232;

    // 0x141bbd17f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5543;

    // 0x141bbd183: mov r9, rbx
    r9 = v6569;

    // 0x141bbd186: xor r9, r8
    r9 = v6567;

    // 0x141bbd18d: mov rcx, r9
    rcx = v6580;

    // 0x141bbd194: mov r10, r9
    r10 = v6580;

    // 0x141bbd19e: and edx, r13d
    rdx = t233;

    // 0x141bbd1a1: mov r11, rdx
    r11 = v6610;

    // 0x141bbd1bc: mov r9, rbx
    r9 = v6569;

    // 0x141bbd1bf: xor r9, rdx
    r9 = v6641;

    // 0x141bbd1c6: mov rcx, r9
    rcx = v6652;

    // 0x141bbd1cd: mov r8, r9
    r8 = v6652;

    // 0x141bbd1f8: mov r10, rbx
    r10 = v6569;

    // 0x141bbd1fb: mov r14, rbx
    r14 = v6569;

    // 0x141bbd1fe: xor r10, rdx
    r10 = v6708;

    // 0x141bbd205: mov rcx, r10
    rcx = v6721;

    // 0x141bbd20c: mov rbx, r10
    rbx = v6721;

    // 0x141bbd22d: imul rax, r11
    rax = t234;

    // 0x141bbd237: sub r12, rax
    r12 = t235;

    // 0x141bbd244: add rdx, r12
    rdx = t236;

    // 0x141bbd251: imul rdx, rcx
    rdx = v6800;

    // 0x141bbd26f: mov r9, r14
    r9 = v6712;

    // 0x141bbd272: xor r9, rdi
    r9 = v6852;

    // 0x141bbd279: mov rcx, r9
    rcx = v6863;

    // 0x141bbd280: mov r10, r9
    r10 = v6863;

    // 0x141bbd2ad: mov r11, rcx
    r11 = v6937;

    // 0x141bbd2ba: mov r9, r14
    r9 = v6712;

    // 0x141bbd2bd: xor r9, rdi
    r9 = v6941;

    // 0x141bbd2c4: mov rcx, r9
    rcx = v6952;

    // 0x141bbd2cb: mov r10, r9
    r10 = v6952;

    // 0x141bbd2ec: mov rcx, r12
    rcx = v6790;

    // 0x141bbd2ef: sub rcx, rdx
    rcx = t237;

    // 0x141bbd2fc: add rdi, rcx
    rdi = t238;

    // 0x141bbd2ff: add rdi, r10
    rdi = t239;

    // 0x141bbd306: mov r10, r12
    r10 = v6790;

    // 0x141bbd309: sub r10, rdx
    r10 = t240;

    // 0x141bbd30c: sub r10, rdi
    r10 = v7053;

    // 0x141bbd32b: mov r15, r9
    r15 = v7071;

    // 0x141bbd32e: xor r15, r14
    r15 = v7075;

    // 0x141bbd335: mov rcx, r15
    rcx = v7086;

    // 0x141bbd33c: mov rbx, r15
    rbx = v7086;

    // 0x141bbd350: add r8, r10
    r8 = t241;

    // 0x141bbd364: mov r15, r9
    r15 = v7071;

    // 0x141bbd367: xor r15, r14
    r15 = v7136;

    // 0x141bbd36e: mov rcx, r15
    rcx = v7147;

    // 0x141bbd375: mov r10, r15
    r10 = v7147;

    // 0x141bbd3a0: mov r14, r9
    r14 = v7071;

    // 0x141bbd3a3: xor r14, rbx
    r14 = v7203;

    // 0x141bbd3aa: mov rcx, r14
    rcx = v7214;

    // 0x141bbd3b1: mov r13, r14
    r13 = v7214;

    // 0x141bbd3d2: mov r11, qword ptr [rbp - 0x38]
    r11 = v2946;

    // 0x141bbd3d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2876;

    // 0x141bbd3fe: mov r15, r9
    r15 = v7071;

    // 0x141bbd401: xor r15, r14
    r15 = v7316;

    // 0x141bbd408: mov rcx, r15
    rcx = v7327;

    // 0x141bbd40f: mov r13, r15
    r13 = v7327;

    // 0x141bbd44a: xor r9, rbx
    r9 = v7397;

    // 0x141bbd451: mov rcx, r9
    rcx = v7406;

    // 0x141bbd458: mov r11, r9
    r11 = v7406;

    // 0x141bbd473: add r12, r11
    r12 = t242;

    // 0x141bbd476: sub r12, rdx
    r12 = t243;

    // 0x141bbd479: sub r12, r8
    r12 = v7472;

    // 0x141bbd47c: sub r12, rdi
    r12 = v7480;

    // 0x141bbd489: add r9, r12
    r9 = t244;

    // 0x141bbd48c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6442;

    // 0x141bbd493: add rcx, qword ptr [rbp - 0xe0]
    rcx = v2792;

    // 0x141bbd49d: add rcx, rax
    rcx = t245;

    // 0x141bbd4a0: add rcx, rdx
    rcx = t246;

    // 0x141bbd4a3: add rcx, rdi
    rcx = v7532;

    // 0x141bbd4a6: add rcx, r8
    rcx = v7540;

    // 0x141bbd4a9: mov rsi, rcx
    rsi = v7548;

    // 0x141bbd4b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2946;

    // 0x141bbd4bc: mov r15, qword ptr [rbp - 0x80]
    r15 = v5543;

    // 0x141bbd4c0: mov rax, r15
    rax = v7581;

    // 0x141bbd4d0: add rsi, rcx
    rsi = t247;

    // 0x141bbd4d3: add rsi, r9
    rsi = v7594;

    // 0x141bbd4dd: mov r8, qword ptr [rbp - 0x10]
    r8 = v2805;

    // 0x141bbd4e1: sub r8, rax
    r8 = v7621;

    // 0x141bbd4e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6494;

    // 0x141bbd4e8: or rcx, qword ptr [rbp - 0xc8]
    rcx = t248;

    // 0x141bbd4f3: mov r9, qword ptr [rbp - 0x90]
    r9 = v4765;

    // 0x141bbd4fa: or rcx, r9
    rcx = v7633;

    // 0x141bbd501: mov rsi, r8
    rsi = v7623;

    // 0x141bbd504: imul rsi, rcx
    rsi = t249;

    // 0x141bbd50a: mov rdi, rdx
    rdi = v7562;

    // 0x141bbd513: mov rdx, r15
    rdx = v7581;

    // 0x141bbd516: mov r10, r15
    r10 = v7581;

    // 0x141bbd51c: add rax, rsi
    rax = v7673;

    // 0x141bbd51f: sub rdx, rax
    rdx = t250;

    // 0x141bbd522: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6808;

    // 0x141bbd529: imul rdx, r15
    rdx = v7715;

    // 0x141bbd52d: add rsi, rdx
    rsi = t251;

    // 0x141bbd538: mov rdi, r10
    rdi = v7698;

    // 0x141bbd53e: sub r8, rsi
    r8 = t252;

    // 0x141bbd54f: sub rdi, rax
    rdi = t250;

    // 0x141bbd552: sub rsi, rax
    rsi = t250;

    // 0x141bbd555: add rax, rdx
    rax = t253;

    // 0x141bbd558: sub rdi, rdx
    rdi = t254;

    // 0x141bbd55b: sub rsi, rdx
    rsi = t255;

    // 0x141bbd55e: mov rcx, r8
    rcx = v7763;

    // 0x141bbd561: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6983;

    // 0x141bbd56c: add rax, rcx
    rax = v7793;

    // 0x141bbd56f: sub rdi, rcx
    rdi = v7801;

    // 0x141bbd572: sub rsi, rcx
    rsi = v7809;

    // 0x141bbd575: mov r14, qword ptr [rbp - 0x28]
    r14 = v7283;

    // 0x141bbd57d: add rax, rdi
    rax = v7825;

    // 0x141bbd580: sub rsi, rdi
    rsi = v7841;

    // 0x141bbd587: add rsi, rax
    rsi = v7855;

    // 0x141bbd591: mov r8, qword ptr [rbp - 0x68]
    r8 = v3045;

    // 0x141bbd595: mov rdi, r8
    rdi = v7894;

    // 0x141bbd598: mov r10, qword ptr [rbp - 0x70]
    r10 = v2818;

    // 0x141bbd59c: sub rdi, r10
    rdi = t256;

    // 0x141bbd59f: mov rax, qword ptr [rbp - 0xe8]
    rax = v6919;

    // 0x141bbd5d0: mov rax, qword ptr [rbp - 0x100]
    rax = v6410;

    // 0x141bbd5d7: or rax, qword ptr [rbp - 0x50]
    rax = t257;

    // 0x141bbd5db: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5391;

    // 0x141bbd5ee: or rax, qword ptr [rbp - 0x48]
    rax = t258;

    // 0x141bbd5f2: setne cl
    rcx = t259;

    // 0x141bbd5f5: or cl, r9b
    rcx = t259;

    // 0x141bbd5fb: movzx ecx, cl
    rcx = t260;

    // 0x141bbd612: imul rax, r8
    rax = t261;

    // 0x141bbd616: or rdx, r14
    rdx = v8039;

    // 0x141bbd61d: imul rdi, rdx
    rdi = v7900;

    // 0x141bbd621: sub rax, r10
    rax = t262;

    // 0x141bbd624: sub rax, rdi
    rax = t263;

    // 0x141bbd62f: add rax, rdi
    rax = v8070;

    // 0x141bbd632: add rax, r10
    rax = t264;

    // 0x141bbd639: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x141bbd63d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4977;

    // 0x141bbd641: sub rcx, rdx
    rcx = t265;

    // 0x141bbd644: mov rax, qword ptr [rbp - 0x10]
    rax = v7653;

    // 0x141bbd648: or rax, r15
    rax = t266;

    // 0x141bbd64b: or rax, r11
    rax = v8146;

    // 0x141bbd64e: imul rax, rcx
    rax = t267;

    // 0x141bbd652: add rax, rdx
    rax = t268;

    // 0x141bbd67a: mov rdx, qword ptr [rbp - 8]
    rdx = v2844;

    // 0x141bbd682: sub rdx, rax
    rdx = t269;

    // 0x141bbd685: add rsi, rdx
    rsi = t270;

    // 0x141bbd68c: sub rcx, rax
    rcx = t271;

    // 0x141bbd68f: sub rcx, rsi
    rcx = v8219;

    // 0x141bbd69c: add rdx, rcx
    rdx = t272;

    // 0x141bbd69f: add rsi, rax
    rsi = v8164;

    // 0x141bbd6a6: add rsi, rdx
    rsi = v8245;

    // 0x141bbd6ad: mov r13, qword ptr [rbp - 0x80]
    r13 = v5543;

    // 0x141bbd6b4: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2967;

    // 0x141bbd6bb: or eax, r12d
    rax = t273;

    // 0x141bbd6be: lea edx, [r12 + r13]
    rdx = t274;

    // 0x141bbd6c5: mov edi, edx
    rdi = t274;

    // 0x141bbd6cd: mov ecx, r12d
    rcx = t275;

    // 0x141bbd6d5: and ecx, esi
    rcx = t276;

    // 0x141bbd6d7: and edx, esi
    rdx = t277;

    // 0x141bbd6df: mov rax, r12
    rax = v8280;

    // 0x141bbd6e2: shr rax, 0x1a
    rax = t278;

    // 0x141bbd6e6: mov r9d, eax
    r9 = t279;

    // 0x141bbd6e9: and r9d, esi
    r9 = t280;

    // 0x141bbd6f2: mov rsi, r13
    rsi = v8276;

    // 0x141bbd6f9: lea ebx, [rsi + rax]
    rbx = t281;

    // 0x141bbd6fc: or eax, esi
    rax = t282;

    // 0x141bbd70c: seta r10b
    r10 = t283;

    // 0x141bbd710: add ebx, edi
    rbx = t281;

    // 0x141bbd712: mov r8d, ebx
    r8 = t281;

    // 0x141bbd715: and r8d, r11d
    r8 = t284;

    // 0x141bbd71a: sub ebx, r10d
    rbx = t285;

    // 0x141bbd71d: and r11d, ebx
    r11 = t286;

    // 0x141bbd720: shl rbx, 0x1a
    rbx = t287;

    // 0x141bbd724: or r15, rbx
    r15 = v8470;

    // 0x141bbd727: mov r14, r12
    r14 = v8280;

    // 0x141bbd72a: shr r14, 0x34
    r14 = t288;

    // 0x141bbd72e: mov rdx, r13
    rdx = v8276;

    // 0x141bbd737: or ebx, r14d
    rbx = t289;

    // 0x141bbd766: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5727;

    // 0x141bbd775: seta cl
    rcx = t290;

    // 0x141bbd778: add eax, r10d
    rax = t291;

    // 0x141bbd77b: neg eax
    rax = t292;

    // 0x141bbd784: sete sil
    rsi = t293;

    // 0x141bbd788: and esi, r10d
    rsi = t294;

    // 0x141bbd78b: or esi, ecx
    rsi = t295;

    // 0x141bbd78d: add esi, ebx
    rsi = t296;

    // 0x141bbd78f: add edx, r14d
    rdx = t297;

    // 0x141bbd792: add edx, r9d
    rdx = t297;

    // 0x141bbd795: sub edx, esi
    rdx = t298;

    // 0x141bbd7a1: and r15, rax
    r15 = t299;

    // 0x141bbd7a4: shl rdx, 0x34
    rdx = t300;

    // 0x141bbd7a8: or r15, rdx
    r15 = t301;

    // 0x141bbd7af: mov rax, r15
    rax = v8702;

    // 0x141bbd7b2: sub rax, r12
    rax = t302;

    // 0x141bbd7c4: imul rdi, r15
    rdi = t303;

    // 0x141bbd7c8: sub rdi, r12
    rdi = t304;

    // 0x141bbd7cb: sub rdi, rax
    rdi = v8740;

    // 0x141bbd7ce: add rax, r12
    rax = v8280;

    // 0x141bbd7d6: add rdi, rax
    rdi = v8756;

    // 0x141bbd7d9: mov rax, r13
    rax = v8276;

    // 0x141bbd7dc: or rax, r12
    rax = v8280;

    // 0x141bbd7df: lea rcx, [r12 + r13]
    rcx = v8280;

    // 0x141bbd7e3: mov r15, r13
    r15 = v8276;

    // 0x141bbd7e6: mov rdx, rcx
    rdx = v8785;

    // 0x141bbd7f6: mov rsi, r12
    rsi = v8280;

    // 0x141bbd7f9: and rsi, rax
    rsi = t305;

    // 0x141bbd7fc: and rdx, rax
    rdx = t306;

    // 0x141bbd7ff: mov r11, r13
    r11 = v8276;

    // 0x141bbd806: mov r8, r12
    r8 = v8280;

    // 0x141bbd809: shr r8, 0x21
    r8 = t307;

    // 0x141bbd810: or ebx, r8d
    rbx = t308;

    // 0x141bbd816: adc r11d, r8d
    r11 = t309;

    // 0x141bbd81f: sbb r11d, ebx
    r11 = t310;

    // 0x141bbd822: shl r11, 0x21
    r11 = t311;

    // 0x141bbd826: or r11, rcx
    r11 = v8886;

    // 0x141bbd829: mov rax, qword ptr [rbp - 0xa8]
    rax = v3006;

    // 0x141bbd830: sub rax, r11
    rax = t312;

    // 0x141bbd83a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7653;

    // 0x141bbd83e: imul rcx, rax
    rcx = t313;

    // 0x141bbd846: add r11, rcx
    r11 = t314;

    // 0x141bbd853: mov ebx, dword ptr [rbp - 0x48]
    rbx = t274;

    // 0x141bbd856: and ebx, esi
    rbx = t315;

    // 0x141bbd858: mov r9, qword ptr [rbp - 8]
    r9 = v8302;

    // 0x141bbd85f: mov r14, r13
    r14 = v8276;

    // 0x141bbd86c: mov rcx, r12
    rcx = v8280;

    // 0x141bbd86f: shr rcx, 0x1c
    rcx = t316;

    // 0x141bbd873: lea r10d, [r14 + rcx]
    r10 = t317;

    // 0x141bbd877: or r14d, ecx
    r14 = t318;

    // 0x141bbd87e: seta dl
    rdx = t319;

    // 0x141bbd886: mov rbx, r9
    rbx = v8969;

    // 0x141bbd889: seta al
    rax = t320;

    // 0x141bbd88c: add r10d, edx
    r10 = t321;

    // 0x141bbd88f: mov r9d, r10d
    r9 = t321;

    // 0x141bbd892: and r9d, esi
    r9 = t322;

    // 0x141bbd895: sub r10d, r14d
    r10 = t323;

    // 0x141bbd898: sub r10d, eax
    r10 = t324;

    // 0x141bbd89b: and esi, r10d
    rsi = t325;

    // 0x141bbd89e: shl r10, 0x1c
    r10 = t326;

    // 0x141bbd8a2: or rbx, r10
    rbx = v9095;

    // 0x141bbd8a9: shr r12, 0x38
    r12 = t327;

    // 0x141bbd8bb: or bl, r12b
    rbx = t328;

    // 0x141bbd8c1: seta r8b
    r8 = t329;

    // 0x141bbd8cf: mov r13, qword ptr [rbp - 0x30]
    r13 = v5919;

    // 0x141bbd8d3: mov r12, qword ptr [rbp - 0x118]
    r12 = v6089;

    // 0x141bbd8de: add ecx, edx
    rcx = t330;

    // 0x141bbd8e6: sete cl
    rcx = t331;

    // 0x141bbd8e9: and dl, cl
    rdx = t332;

    // 0x141bbd8eb: or dl, r8b
    rdx = t333;

    // 0x141bbd8f1: mov r10, qword ptr [rbp - 0x130]
    r10 = v2673;

    // 0x141bbd8f8: mov r12, qword ptr [rbp - 0x88]
    r12 = v7602;

    // 0x141bbd902: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7875;

    // 0x141bbd90d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8113;

    // 0x141bbd915: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8257;

    // 0x141bbd921: seta cl
    rcx = t334;

    // 0x141bbd924: add r14d, eax
    r14 = t335;

    // 0x141bbd927: neg r14d
    r14 = t336;

    // 0x141bbd931: sete sil
    rsi = t337;

    // 0x141bbd935: add r15b, byte ptr [rbp - 0xa0]
    r15 = t338;

    // 0x141bbd93c: add r15b, dl
    r15 = t339;

    // 0x141bbd93f: and al, sil
    rax = t340;

    // 0x141bbd942: or al, cl
    rax = t341;

    // 0x141bbd944: add al, bl
    rax = t342;

    // 0x141bbd946: sub r15b, al
    r15 = t343;

    // 0x141bbd953: and rax, qword ptr [rbp - 8]
    rax = t344;

    // 0x141bbd957: movzx ecx, r15b
    rcx = t345;

    // 0x141bbd95b: shl rcx, 0x38
    rcx = t346;

    // 0x141bbd95f: sub rax, r11
    rax = t347;

    // 0x141bbd962: add rax, rcx
    rax = t348;

    // 0x141bbd965: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6808;

    // 0x141bbd96c: imul rax, rsi
    rax = v9389;

    // 0x141bbd970: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8923;

    // 0x141bbd974: add rdx, rax
    rdx = t349;

    // 0x141bbd977: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8902;

    // 0x141bbd97e: sub rcx, rdx
    rcx = t350;

    // 0x141bbd981: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6983;

    // 0x141bbd98c: mov rdx, rcx
    rdx = v9425;

    // 0x141bbd999: mov r13, qword ptr [rbp - 0x58]
    r13 = v8702;

    // 0x141bbd99d: imul rcx, r13
    rcx = t351;

    // 0x141bbd9a1: sub r13, r11
    r13 = t352;

    // 0x141bbd9a4: sub r13, rdx
    r13 = v9439;

    // 0x141bbd9a7: sub r13, rax
    r13 = t353;

    // 0x141bbd9aa: sub rcx, r11
    rcx = t354;

    // 0x141bbd9ad: sub rcx, rdx
    rcx = v9463;

    // 0x141bbd9b0: sub rcx, rax
    rcx = t355;

    // 0x141bbd9b3: add rax, r11
    rax = t356;

    // 0x141bbd9b6: add rax, rdx
    rax = v9487;

    // 0x141bbd9b9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7283;

    // 0x141bbd9c1: sub rcx, r13
    rcx = v9479;

    // 0x141bbd9c4: add rax, r13
    rax = v9495;

    // 0x141bbd9c7: mov r14, qword ptr [rbp - 0x20]
    r14 = v7390;

    // 0x141bbd9cf: add rax, rcx
    rax = v9517;

    // 0x141bbd9e7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3019;

    // 0x141bbd9f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v7941;

    // 0x141bbd9f6: or r11, rsi
    r11 = v9560;

    // 0x141bbd9f9: mov r13, rsi
    r13 = v9397;

    // 0x141bbd9fc: mov r15, qword ptr [rbp - 0x18]
    r15 = v7633;

    // 0x141bbda00: or r11, r15
    r11 = t357;

    // 0x141bbda03: or r11, r8
    r11 = v9573;

    // 0x141bbda1c: add rax, rdx
    rax = v9556;

    // 0x141bbda27: add r11, rsi
    r11 = v9611;

    // 0x141bbda2a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3522;

    // 0x141bbda38: movzx ecx, byte ptr [rbp - 0xac]
    rcx = t358;

    // 0x141bbda3f: or rcx, rdx
    rcx = t359;

    // 0x141bbda4c: imul rdx, rcx
    rdx = t360;

    // 0x141bbda50: add rcx, r11
    rcx = v9635;

    // 0x141bbda53: add rdx, r11
    rdx = v9644;

    // 0x141bbda5a: add rax, rcx
    rax = v9664;

    // 0x141bbda5d: sub rdx, rcx
    rdx = v9656;

    // 0x141bbda64: add rdx, rax
    rdx = v9668;

    // 0x141bbda6e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7983;

    // 0x141bbda72: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5391;

    // 0x141bbda79: mov rax, qword ptr [rbp - 0x138]
    rax = v3032;

    // 0x141bbda80: sub rax, rdi
    rax = v9716;

    // 0x141bbda83: or rcx, rbx
    rcx = v9503;

    // 0x141bbda86: or rcx, r14
    rcx = v9525;

    // 0x141bbda89: or rcx, r8
    rcx = v9423;

    // 0x141bbda90: add rcx, rdi
    rcx = v9554;

    // 0x141bbdaa4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8586;

    // 0x141bbdaac: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3060;

    // 0x141bbdab3: sub rcx, rdx
    rcx = t361;

    // 0x141bbdab6: imul rcx, qword ptr [rbp - 0x68]
    rcx = v9780;

    // 0x141bbdabb: sub rax, rdx
    rax = t361;

    // 0x141bbdabe: add rdx, rcx
    rdx = t362;

    // 0x141bbdac1: sub rax, rcx
    rax = t363;

    // 0x141bbdac8: add rax, rdx
    rax = v9800;

    // 0x141bbdae0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2792;

    // 0x141bbdaf7: imul rcx, r15
    rcx = t364;

    // 0x141bbdafb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7446;

    // 0x141bbdb02: sub rdx, rcx
    rdx = t365;

    // 0x141bbdb0f: add rax, rdx
    rax = t366;

    // 0x141bbdb12: add rcx, rsi
    rcx = t367;

    // 0x141bbdb1f: add rdx, rcx
    rdx = t368;

    // 0x141bbdb26: add rdx, rax
    rdx = v9902;

    // 0x141bbdb3a: add rax, qword ptr [rbp - 0x120]
    rax = t369;

    // 0x141bbdb41: imul rax, qword ptr [rbp - 0xc8]
    rax = t370;

    // 0x141bbdb49: mov rdx, rsi
    rdx = v9848;

    // 0x141bbdb4c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2993;

    // 0x141bbdb63: add rcx, rax
    rcx = t371;

    // 0x141bbdb7f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4765;

    // 0x141bbdba2: add rax, rdi
    rax = v10012;

    // 0x141bbdba5: imul rax, r15
    rax = t372;

    // 0x141bbdba9: sub rdi, rax
    rdi = t373;

    // 0x141bbdbb6: add rcx, rdi
    rcx = t374;

    // 0x141bbdbb9: imul rcx, r13
    rcx = v10036;

    // 0x141bbdbbd: sub rdi, rcx
    rdi = t375;

    // 0x141bbdbca: add rdx, rdi
    rdx = t376;

    // 0x141bbdbd1: sub rdi, rdx
    rdi = v10048;

    // 0x141bbdbde: add rsi, rdi
    rsi = t377;

    // 0x141bbdbe5: sub rdi, rsi
    rdi = v10070;

    // 0x141bbdbe8: mov r8, rdi
    r8 = v10092;

    // 0x141bbdbf5: add rdi, r8
    rdi = t378;

    // 0x141bbdbfc: add r11, r9
    r11 = v9949;

    // 0x141bbdbff: add r11, rax
    r11 = t379;

    // 0x141bbdc02: add r11, rcx
    r11 = t380;

    // 0x141bbdc05: add r11, rdx
    r11 = v10132;

    // 0x141bbdc08: add r11, rsi
    r11 = v10140;

    // 0x141bbdc0b: add r11, rdi
    r11 = v10148;

    // 0x141bbdc18: add rax, r11
    rax = t381;

    // 0x141bbdc1b: add rax, r12
    rax = t382;

    // 0x141bbdc1e: mov r12, r10
    r12 = v9221;

    // 0x141bbdc28: pop rbp
    rbp = v2057;

    // 0x1403b2e3f: mov rsp, r12
    rsp = v10182;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9236;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9249;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9262;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8768;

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
    r9 = v9531;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9688;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9751;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v9820;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10216;

    // 0x14014ff7b: mov rax, rcx
    rax = v10210;

    // 0x14014ff88: mov r10, rsi
    r10 = v10344;

    // 0x14014ff8b: imul r10, r8
    r10 = t383;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10352;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t384;

    // 0x14014ff96: mov rcx, r10
    rcx = v10352;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t385;

    // 0x14014ff9d: shr rbx, cl
    rbx = t386;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10266;

    // 0x14014ffa3: xor rbx, r10
    rbx = t387;

    // 0x14014ffa6: imul rbx, r8
    rbx = t388;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t389;

    // 0x14014ffad: shl rax, 0x30
    rax = t390;

    // 0x14014ffb1: or rax, r9
    rax = t391;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t392;

    // 0x14014ffc9: neg rcx
    rcx = t393;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t394;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t395;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t396;

    // 0x14014fff8: imul rdx, rbx
    rdx = t397;

    // 0x140150003: sub r9, rdx
    r9 = t398;

    // 0x140150006: mov rdx, rax
    rdx = v10408;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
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
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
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
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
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
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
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
    *(uint8_t*)0x7fff001fef2f = t434;
    *(uint8_t*)0x7fff001fef2e = t435;
    *(uint8_t*)0x7fff001fef2d = t436;
    *(uint8_t*)0x7fff001fef2c = t437;
    *(uint8_t*)0x7fff001fef2b = t438;
    *(uint8_t*)0x7fff001fef2a = t439;
    *(uint8_t*)0x7fff001fef29 = t440;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t441;
    *(uint8_t*)0x7fff001fef3e = t442;
    *(uint8_t*)0x7fff001fef3d = t443;
    *(uint8_t*)0x7fff001fef3c = t444;
    *(uint8_t*)0x7fff001fef3b = t445;
    *(uint8_t*)0x7fff001fef3a = t446;
    *(uint8_t*)0x7fff001fef39 = t447;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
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
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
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
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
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

    // 0x1403ce6c4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b6c31a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b6c32b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bbc4ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bbc4fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf9;
    *(uint8_t*)0x7fff001fed56 = 0x6c;
    *(uint8_t*)0x7fff001fed55 = 0xb5;
    *(uint8_t*)0x7fff001fed54 = 0x14;
    *(uint8_t*)0x7fff001fed53 = 0x2a;
    *(uint8_t*)0x7fff001fed52 = 0x3f;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141bbc507: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x141bbc510: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t490;
    *(uint8_t*)0x7fff001fedc6 = t491;
    *(uint8_t*)0x7fff001fedc5 = t492;
    *(uint8_t*)0x7fff001fedc4 = t493;
    *(uint8_t*)0x7fff001fedc3 = t494;
    *(uint8_t*)0x7fff001fedc2 = t495;
    *(uint8_t*)0x7fff001fedc1 = t496;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141bbc519: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x141bbc525: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x141bbc53e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfdbf8a73487c3c94;

    // 0x141bbc5b2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t497;
    *(uint8_t*)0x7fff001fed96 = t498;
    *(uint8_t*)0x7fff001fed95 = t499;
    *(uint8_t*)0x7fff001fed94 = t500;
    *(uint8_t*)0x7fff001fed93 = t501;
    *(uint8_t*)0x7fff001fed92 = t502;
    *(uint8_t*)0x7fff001fed91 = t503;
    *(uint64_t*)0x7fff001fed90 = v2967;

    // 0x141bbc5c1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v2980;

    // 0x141bbc5cd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2993;

    // 0x141bbc5dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t511;
    *(uint8_t*)0x7fff001fed8e = t512;
    *(uint8_t*)0x7fff001fed8d = t513;
    *(uint8_t*)0x7fff001fed8c = t514;
    *(uint8_t*)0x7fff001fed8b = t515;
    *(uint8_t*)0x7fff001fed8a = t516;
    *(uint8_t*)0x7fff001fed89 = t517;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x141bbc5eb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3019;

    // 0x141bbc5fa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t518;
    *(uint8_t*)0x7fff001fecfe = t519;
    *(uint8_t*)0x7fff001fecfd = t520;
    *(uint8_t*)0x7fff001fecfc = t521;
    *(uint8_t*)0x7fff001fecfb = t522;
    *(uint8_t*)0x7fff001fecfa = t523;
    *(uint8_t*)0x7fff001fecf9 = t524;
    *(uint64_t*)0x7fff001fecf8 = v3032;

    // 0x141bbc609: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t525;
    *(uint8_t*)0x7fff001fedce = t526;
    *(uint8_t*)0x7fff001fedcd = t527;
    *(uint8_t*)0x7fff001fedcc = t528;
    *(uint8_t*)0x7fff001fedcb = t529;
    *(uint8_t*)0x7fff001fedca = t530;
    *(uint8_t*)0x7fff001fedc9 = t531;
    *(uint64_t*)0x7fff001fedc8 = v3045;

    // 0x141bbc61d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t532;
    *(uint8_t*)0x7fff001fecf6 = t533;
    *(uint8_t*)0x7fff001fecf5 = t534;
    *(uint8_t*)0x7fff001fecf4 = t535;
    *(uint8_t*)0x7fff001fecf3 = t536;
    *(uint8_t*)0x7fff001fecf2 = t537;
    *(uint8_t*)0x7fff001fecf1 = t538;
    *(uint64_t*)0x7fff001fecf0 = v3060;

    // 0x141bbc624: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x7fff001feceb = 0xa8;
    *(uint8_t*)0x7fff001fecea = 0x5b;
    *(uint8_t*)0x7fff001fece9 = 0xa1;
    *(uint32_t*)0x7fff001fece8 = 0xa85ba158;

    // 0x141bbc631: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x95;
    *(uint8_t*)0x7fff001fedfe = 0x90;
    *(uint8_t*)0x7fff001fedfd = 0x4a;
    *(uint8_t*)0x7fff001fedfc = 0x45;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x6c;
    *(uint8_t*)0x7fff001fedf9 = 0x24;
    *(uint64_t*)0x7fff001fedf8 = v2946;

    // 0x141bbc65b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x141bbc6a3: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141bbc75b: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x141bbc7a1: mov r12d, r9d
    *(bytes<0>*)<sym> = t539;

    // 0x141bbc7a4: and r12d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x141bbc7aa: add eax, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x141bbc7ad: and eax, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141bbc7b5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xa8;
    *(uint8_t*)0x7fff001fed0a = 0x5b;
    *(uint8_t*)0x7fff001fed09 = 0xa1;
    *(uint64_t*)0x7fff001fed08 = v3522;

    // 0x141bbc7c7: mov r15d, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x141bbc7ca: and r15d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x141bbc7d0: cmp r12d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x141bbc7d7: add ecx, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x141bbc7da: add r13d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x141bbc7f2: add r9d, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x141bbc7f5: and r12d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141bbc7fb: cmp r15d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x141bbc805: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t551;

    // 0x141bbc80f: and r15d, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x141bbc812: or r15d, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x141bbc815: add r15d, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x141bbc912: cmp r10, 1
    *(bytes<0>*)<sym> = 0xf7ffaffcfdfddffe;

    // 0x141bbc916: mov ebx, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141bbc921: mov r9d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141bbc927: cmp cl, bl
    *(bytes<0>*)<sym> = t557;

    // 0x141bbc930: cmp bl, r9b
    *(bytes<0>*)<sym> = t558;

    // 0x141bbc933: mov ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141bbc938: lea edx, [rcx*8]
    *(bytes<0>*)<sym> = t560;

    // 0x141bbc942: cmp cl, al
    *(bytes<0>*)<sym> = t561;

    // 0x141bbca53: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t562;
    *(uint8_t*)0x7fff001fed86 = t563;
    *(uint8_t*)0x7fff001fed85 = t564;
    *(uint8_t*)0x7fff001fed84 = t565;
    *(uint32_t*)0x7fff001fed84 = t566;

    // 0x141bbca6b: mov byte ptr [r8 + r13], dl
    *(uint8_t*)0x7fff001fece8 = t565;
    *(uint8_t*)0x7fff001fece8 = t565;

    // 0x141bbca6f: sete byte ptr [r9 + r13]
    *(uint8_t*)0x7fff001fece8 = t567;
    *(uint8_t*)0x7fff001fece8 = t567;

    // 0x141bbcb7f: sete byte ptr [rdi + r13]
    *(uint8_t*)0x7fff001fece8 = t568;
    *(uint8_t*)0x7fff001fece8 = t568;

    // 0x141bbcb9e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4765;

    // 0x141bbcbb6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4789;

    // 0x141bbcbd8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x11e1703bf4eed111;

    // 0x141bbcbeb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x11e1703bf4eed112;

    // 0x141bbcbf1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4861;

    // 0x141bbccd3: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddb = v3074;
    *(uint8_t*)0x7fff001fedda = v3075;
    *(uint8_t*)0x7fff001fedd9 = v3076;
    *(uint64_t*)0x7fff001fedd8 = v4977;

    // 0x141bbcd4c: sete byte ptr [rax + r13]
    *(uint8_t*)0x7fff001fece8 = t569;
    *(uint8_t*)0x7fff001fece8 = t569;

    // 0x141bbcdaa: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xc4cf8ccb4e0fecd;

    // 0x141bbcdb1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5391;

    // 0x141bbcdc4: cmp r10, r8
    *(bytes<0>*)<sym> = 0xc4cf8ccb4e0fece;

    // 0x141bbce30: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5543;

    // 0x141bbcebc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0x91;
    *(uint8_t*)0x7fff001fed24 = 0xe9;
    *(uint8_t*)0x7fff001fed23 = 0x2d;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v5727;

    // 0x141bbcf50: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xc1;
    *(uint8_t*)0x7fff001fee06 = 0x8b;
    *(uint8_t*)0x7fff001fee05 = 0x35;
    *(uint8_t*)0x7fff001fee04 = 0x23;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0x4e;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint64_t*)0x7fff001fee00 = v5919;

    // 0x141bbcfeb: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v6089;

    // 0x141bbd08c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t574;
    *(uint8_t*)0x7fff001fedea = t575;
    *(uint8_t*)0x7fff001fede9 = t576;
    *(uint64_t*)0x7fff001fede8 = v6272;

    // 0x141bbd0aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t577;
    *(uint8_t*)0x7fff001fede6 = t578;
    *(uint8_t*)0x7fff001fede5 = t579;
    *(uint8_t*)0x7fff001fede4 = t580;
    *(uint8_t*)0x7fff001fede3 = t581;
    *(uint8_t*)0x7fff001fede2 = t582;
    *(uint8_t*)0x7fff001fede1 = t583;
    *(uint64_t*)0x7fff001fede0 = v6312;

    // 0x141bbd0dd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t584;
    *(uint8_t*)0x7fff001fed16 = t585;
    *(uint8_t*)0x7fff001fed15 = t586;
    *(uint8_t*)0x7fff001fed14 = t587;
    *(uint8_t*)0x7fff001fed13 = t588;
    *(uint8_t*)0x7fff001fed12 = t589;
    *(uint8_t*)0x7fff001fed11 = t590;
    *(uint64_t*)0x7fff001fed10 = v6383;

    // 0x141bbd0f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t591;
    *(uint8_t*)0x7fff001fed36 = t592;
    *(uint8_t*)0x7fff001fed35 = t593;
    *(uint8_t*)0x7fff001fed34 = t594;
    *(uint8_t*)0x7fff001fed33 = t595;
    *(uint8_t*)0x7fff001fed32 = t596;
    *(uint8_t*)0x7fff001fed31 = t597;
    *(uint64_t*)0x7fff001fed30 = v6410;

    // 0x141bbd114: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6442;

    // 0x141bbd14c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6494;

    // 0x141bbd19e: and edx, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x141bbd1a4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t599;
    *(uint8_t*)0x7fff001fed6e = t600;
    *(uint8_t*)0x7fff001fed6d = t601;
    *(uint8_t*)0x7fff001fed6c = t602;
    *(uint8_t*)0x7fff001fed6b = t603;
    *(uint8_t*)0x7fff001fed6a = t604;
    *(uint8_t*)0x7fff001fed69 = t605;
    *(uint64_t*)0x7fff001fed68 = v6610;

    // 0x141bbd24a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6808;

    // 0x141bbd258: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0x7e;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v6825;

    // 0x141bbd2a3: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x1d;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0xde;
    *(uint8_t*)0x7fff001fed4b = 0xa9;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v6919;

    // 0x141bbd2db: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6983;

    // 0x141bbd3e3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7283;

    // 0x141bbd42d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4cbbf11bae9f84f0;

    // 0x141bbd46c: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x1c;
    *(uint8_t*)0x7fff001fed2d = 0xb5;
    *(uint8_t*)0x7fff001fed2c = 0xd8;
    *(uint8_t*)0x7fff001fed2b = 0x4d;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0x45;
    *(uint64_t*)0x7fff001fed28 = v7446;

    // 0x141bbd4d6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t606;
    *(uint8_t*)0x7fff001fedae = t607;
    *(uint8_t*)0x7fff001fedad = t608;
    *(uint8_t*)0x7fff001fedac = t609;
    *(uint8_t*)0x7fff001fedab = t610;
    *(uint8_t*)0x7fff001fedaa = t611;
    *(uint8_t*)0x7fff001feda9 = t612;
    *(uint64_t*)0x7fff001feda8 = v7602;

    // 0x141bbd4ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t613;
    *(uint8_t*)0x7fff001fee1e = t614;
    *(uint8_t*)0x7fff001fee1d = t615;
    *(uint8_t*)0x7fff001fee1c = t616;
    *(uint8_t*)0x7fff001fee1b = t617;
    *(uint8_t*)0x7fff001fee1a = t618;
    *(uint8_t*)0x7fff001fee19 = t619;
    *(uint64_t*)0x7fff001fee18 = v7633;

    // 0x141bbd4fd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t620;
    *(uint8_t*)0x7fff001fee26 = t621;
    *(uint8_t*)0x7fff001fee25 = t622;
    *(uint8_t*)0x7fff001fee24 = t623;
    *(uint8_t*)0x7fff001fee23 = t624;
    *(uint8_t*)0x7fff001fee22 = t625;
    *(uint8_t*)0x7fff001fee21 = t626;
    *(uint64_t*)0x7fff001fee20 = v7653;

    // 0x141bbd58a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t627;
    *(uint8_t*)0x7fff001fed3e = t628;
    *(uint8_t*)0x7fff001fed3d = t629;
    *(uint8_t*)0x7fff001fed3c = t630;
    *(uint8_t*)0x7fff001fed3b = t631;
    *(uint8_t*)0x7fff001fed3a = t632;
    *(uint8_t*)0x7fff001fed39 = t633;
    *(uint64_t*)0x7fff001fed38 = v7875;

    // 0x141bbd5c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7941;

    // 0x141bbd5ea: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7983;

    // 0x141bbd5fb: movzx ecx, cl
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x141bbd619: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8052;

    // 0x141bbd627: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7390;

    // 0x141bbd635: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t636;
    *(uint8_t*)0x7fff001fedc6 = t637;
    *(uint8_t*)0x7fff001fedc5 = t638;
    *(uint8_t*)0x7fff001fedc4 = t639;
    *(uint8_t*)0x7fff001fedc3 = t640;
    *(uint8_t*)0x7fff001fedc2 = t641;
    *(uint8_t*)0x7fff001fedc1 = t642;
    *(uint64_t*)0x7fff001fedc0 = v8113;

    // 0x141bbd6a9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t643;
    *(uint8_t*)0x7fff001fedd6 = t644;
    *(uint8_t*)0x7fff001fedd5 = t645;
    *(uint8_t*)0x7fff001fedd4 = t646;
    *(uint8_t*)0x7fff001fedd3 = t647;
    *(uint8_t*)0x7fff001fedd2 = t648;
    *(uint8_t*)0x7fff001fedd1 = t649;
    *(uint64_t*)0x7fff001fedd0 = v8257;

    // 0x141bbd6bb: or eax, r12d
    *(bytes<0>*)<sym> = t650;

    // 0x141bbd6be: lea edx, [r12 + r13]
    *(bytes<0>*)<sym> = t650;

    // 0x141bbd6c2: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t651;
    *(uint8_t*)0x7fff001fedea = t652;
    *(uint8_t*)0x7fff001fede9 = t653;
    *(uint32_t*)0x7fff001fede8 = v8290;

    // 0x141bbd6c9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8302;

    // 0x141bbd6cd: mov ecx, r12d
    *(bytes<0>*)<sym> = t650;

    // 0x141bbd6d5: and ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x141bbd6d7: and edx, esi
    *(bytes<0>*)<sym> = t655;

    // 0x141bbd6e6: mov r9d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x141bbd6e9: and r9d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x141bbd6f9: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t656;

    // 0x141bbd6fc: or eax, esi
    *(bytes<0>*)<sym> = t656;

    // 0x141bbd700: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd709: cmp r15d, edx
    *(bytes<0>*)<sym> = t658;

    // 0x141bbd715: and r8d, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x141bbd71a: sub ebx, r10d
    *(bytes<0>*)<sym> = t660;

    // 0x141bbd71d: and r11d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x141bbd737: or ebx, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x141bbd73c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd747: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd759: cmp r11d, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x141bbd771: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8586;

    // 0x141bbd778: add eax, r10d
    *(bytes<0>*)<sym> = t664;

    // 0x141bbd77b: neg eax
    *(bytes<0>*)<sym> = t665;

    // 0x141bbd77f: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t666;

    // 0x141bbd788: and esi, r10d
    *(bytes<0>*)<sym> = t667;

    // 0x141bbd78b: or esi, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x141bbd78d: add esi, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x141bbd78f: add edx, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x141bbd795: sub edx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141bbd7ab: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t671;
    *(uint8_t*)0x7fff001fedde = t672;
    *(uint8_t*)0x7fff001feddd = t673;
    *(uint8_t*)0x7fff001feddc = t674;
    *(uint8_t*)0x7fff001feddb = t675;
    *(uint8_t*)0x7fff001fedda = t676;
    *(uint8_t*)0x7fff001fedd9 = t677;
    *(uint64_t*)0x7fff001fedd8 = v8702;

    // 0x141bbd810: or ebx, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x141bbd813: cmp rdx, rsi
    *(bytes<0>*)<sym> = t679;

    // 0x141bbd816: adc r11d, r8d
    *(bytes<0>*)<sym> = t680;

    // 0x141bbd81c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8810;

    // 0x141bbd81f: sbb r11d, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x141bbd833: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t682;
    *(uint8_t*)0x7fff001fed8e = t683;
    *(uint8_t*)0x7fff001fed8d = t684;
    *(uint8_t*)0x7fff001fed8c = t685;
    *(uint8_t*)0x7fff001fed8b = t686;
    *(uint8_t*)0x7fff001fed8a = t687;
    *(uint8_t*)0x7fff001fed89 = t688;
    *(uint64_t*)0x7fff001fed88 = v8902;

    // 0x141bbd842: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t689;
    *(uint8_t*)0x7fff001fee26 = t690;
    *(uint8_t*)0x7fff001fee25 = t691;
    *(uint8_t*)0x7fff001fee24 = t692;
    *(uint8_t*)0x7fff001fee23 = t693;
    *(uint8_t*)0x7fff001fee22 = t694;
    *(uint8_t*)0x7fff001fee21 = t695;
    *(uint64_t*)0x7fff001fee20 = v8923;

    // 0x141bbd856: and ebx, esi
    *(bytes<0>*)<sym> = t696;

    // 0x141bbd873: lea r10d, [r14 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x141bbd877: or r14d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x141bbd87c: cmp eax, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x141bbd883: cmp r9d, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x141bbd88c: add r10d, edx
    *(bytes<0>*)<sym> = t699;

    // 0x141bbd892: and r9d, esi
    *(bytes<0>*)<sym> = t700;

    // 0x141bbd895: sub r10d, r14d
    *(bytes<0>*)<sym> = t701;

    // 0x141bbd898: sub r10d, eax
    *(bytes<0>*)<sym> = t702;

    // 0x141bbd89b: and esi, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x141bbd8a5: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t704;
    *(uint8_t*)0x7fff001fee2e = t705;
    *(uint8_t*)0x7fff001fee2d = t706;
    *(uint8_t*)0x7fff001fee2c = t707;
    *(uint8_t*)0x7fff001fee2b = t708;
    *(uint8_t*)0x7fff001fee2a = t709;
    *(uint8_t*)0x7fff001fee29 = t710;
    *(uint64_t*)0x7fff001fee28 = v9102;

    // 0x141bbd8ad: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t711;
    *(uint8_t*)0x7fff001fed96 = t712;
    *(uint8_t*)0x7fff001fed95 = t713;
    *(uint8_t*)0x7fff001fed94 = t714;
    *(uint8_t*)0x7fff001fed93 = t715;
    *(uint8_t*)0x7fff001fed92 = t716;
    *(uint8_t*)0x7fff001fed91 = t717;
    *(uint64_t*)0x7fff001fed90 = v9120;

    // 0x141bbd8be: cmp r8d, r9d
    *(bytes<0>*)<sym> = t718;

    // 0x141bbd8da: mov qword ptr [r10 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9168;

    // 0x141bbd8de: add ecx, edx
    *(bytes<0>*)<sym> = t719;

    // 0x141bbd8e0: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t720;

    // 0x141bbd8ee: cmp esi, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x141bbd8ff: mov qword ptr [r10], r12
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v9223;

    // 0x141bbd909: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v9236;

    // 0x141bbd911: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v9249;

    // 0x141bbd919: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t743;
    *(uint8_t*)0x7fff001fee8e = t744;
    *(uint8_t*)0x7fff001fee8d = t745;
    *(uint8_t*)0x7fff001fee8c = t746;
    *(uint8_t*)0x7fff001fee8b = t747;
    *(uint8_t*)0x7fff001fee8a = t748;
    *(uint8_t*)0x7fff001fee89 = t749;
    *(uint64_t*)0x7fff001fee88 = v9262;

    // 0x141bbd91d: mov qword ptr [r10 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t750;
    *(uint8_t*)0x7fff001fee96 = t751;
    *(uint8_t*)0x7fff001fee95 = t752;
    *(uint8_t*)0x7fff001fee94 = t753;
    *(uint8_t*)0x7fff001fee93 = t754;
    *(uint8_t*)0x7fff001fee92 = t755;
    *(uint8_t*)0x7fff001fee91 = t756;
    *(uint64_t*)0x7fff001fee90 = v8768;

    // 0x141bbd924: add r14d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x141bbd927: neg r14d
    *(bytes<0>*)<sym> = t758;

    // 0x141bbd92a: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t759;

    // 0x141bbd957: movzx ecx, r15b
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x141bbd9d2: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t762;
    *(uint8_t*)0x7fff001fef2e = t763;
    *(uint8_t*)0x7fff001fef2d = t764;
    *(uint8_t*)0x7fff001fef2c = t765;
    *(uint8_t*)0x7fff001fef2b = t766;
    *(uint8_t*)0x7fff001fef2a = t767;
    *(uint8_t*)0x7fff001fef29 = t768;
    *(uint64_t*)0x7fff001fef28 = v9531;

    // 0x141bbda38: movzx ecx, byte ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t769;

    // 0x141bbda67: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9688;

    // 0x141bbda93: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9751;

    // 0x141bbdacb: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t770;
    *(uint8_t*)0x7fff001fefb6 = t771;
    *(uint8_t*)0x7fff001fefb5 = t772;
    *(uint8_t*)0x7fff001fefb4 = t773;
    *(uint8_t*)0x7fff001fefb3 = t774;
    *(uint8_t*)0x7fff001fefb2 = t775;
    *(uint8_t*)0x7fff001fefb1 = t776;
    *(uint64_t*)0x7fff001fefb0 = v9820;

    // 0x141bbdb29: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v9914;

    // 0x141bbdb66: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v9969;

    // 0x1403b2e42: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1403b2e47;

    // 0x1403b2e4f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1403b2e53;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t791;
    *(uint8_t*)0x7fff001feff6 = t792;
    *(uint8_t*)0x7fff001feff5 = t793;
    *(uint8_t*)0x7fff001feff4 = t794;
    *(uint8_t*)0x7fff001feff3 = t795;
    *(uint8_t*)0x7fff001feff2 = t796;
    *(uint8_t*)0x7fff001feff1 = t797;
    *(uint64_t*)0x7fff001feff0 = v10222;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t798;
    *(uint8_t*)0x7fff001fefee = t799;
    *(uint8_t*)0x7fff001fefed = t800;
    *(uint8_t*)0x7fff001fefec = t801;
    *(uint8_t*)0x7fff001fefeb = t802;
    *(uint8_t*)0x7fff001fefea = t803;
    *(uint8_t*)0x7fff001fefe9 = t804;
    *(uint64_t*)0x7fff001fefe8 = v10230;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t805;
    *(uint8_t*)0x7fff001fefe6 = t806;
    *(uint8_t*)0x7fff001fefe5 = t807;
    *(uint8_t*)0x7fff001fefe4 = t808;
    *(uint8_t*)0x7fff001fefe3 = t809;
    *(uint8_t*)0x7fff001fefe2 = t810;
    *(uint8_t*)0x7fff001fefe1 = t811;
    *(uint64_t*)0x7fff001fefe0 = v10262;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t812;
    *(uint8_t*)0x7fff001fefde = t813;
    *(uint8_t*)0x7fff001fefdd = t814;
    *(uint8_t*)0x7fff001fefdc = t815;
    *(uint8_t*)0x7fff001fefdb = t816;
    *(uint8_t*)0x7fff001fefda = t817;
    *(uint8_t*)0x7fff001fefd9 = t818;
    *(uint64_t*)0x7fff001fefd8 = v10260;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;
```
