# Devirtualized pseudocode — chain driver_1403e09d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e09d1` |
| seed | `0xc4b2b876a1aaf405` |
| insns_emulated | `3412` |
| expected_insns | `892` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x947a39c722b2aaa2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 865 |
| raw mem_writes | 6037 |
| stmts after lifting | 2128 |
| constant-only writes before fold | 865 |
| constant-only writes after fold  | 865 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 380 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x12374a9026c41af0
   rcx = 0x5d8ba93afd3f73e4
   rdx = 0x947a39c722b297a8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x947a39c722b2aaa4
```

## CSE common sub-expressions

```
    t1 = (v3092 ^ v3090)
    t2 = (v3096 * v3090)
    t3 = (v3107 >> 0x3c)
    t4 = (v3116 >> 0x20)
    t5 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
    t6 = (v3125 ^ v3103)
    t7 = (v3155 * v3090)
    t8 = (v3168 ^ v3166)
    t9 = (v3170 * v3166)
   t10 = (v3181 >> 0x3c)
   t11 = (v3190 >> 0x20)
   t12 = (v3192 >> (zext<64>(extract<7:0>(v3183)) & 0x3f))
   t13 = (v3199 ^ v3177)
   t14 = (v3206 * v3166)
   t15 = (v3162 ^ v3213)
   t16 = (v3239 ^ v3232)
   t17 = concat(0x0, ((v3253 == 0) ? 0x1 : 0x0))
   t18 = (v3270 ^ v3268)
   t19 = (v3283 * v3268)
   t20 = (v3294 >> 0x3c)
   t21 = (v3303 >> 0x20)
   t22 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t23 = (v3312 ^ v3290)
   t24 = (v3319 * v3268)
   t25 = (v3326 ^ v3213)
   t26 = (v3337 ^ v3330)
   t27 = concat(0x0, ((v3351 == 0) ? 0x1 : 0x0))
   t28 = (v3368 ^ v3366)
   t29 = (v3370 * v3366)
   t30 = (v3381 >> 0x3c)
   t31 = (v3390 >> 0x20)
   t32 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t33 = (v3399 ^ v3377)
   t34 = (v3406 * v3366)
   t35 = (v3413 ^ v3213)
   t36 = (v3424 ^ v3417)
   t37 = concat(0x0, ((v3438 == 0) ? 0x1 : 0x0))
   t38 = (v3451 | v3796)
   t39 = (v3814 | v3364)
   t40 = (v3821 | v3266)
   t41 = (v3853 * v3835)
   t42 = (v3865 ^ v3863)
   t43 = (v3869 * v3863)
   t44 = (v3880 >> 0x3c)
   t45 = (v3889 >> 0x20)
   t46 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t47 = (v3905 + v3855)
   t48 = (v3898 ^ v3876)
   t49 = (v3917 * v3863)
   t50 = (v3930 ^ v3928)
   t51 = (v3932 * v3928)
   t52 = (v3943 >> 0x3c)
   t53 = (v3952 >> 0x20)
   t54 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t55 = (v3961 ^ v3939)
   t56 = (v3968 * v3928)
   t57 = (v3924 ^ v3975)
   t58 = (v3988 ^ v3986)
   t59 = (v3990 * v3986)
   t60 = (v4001 >> 0x3c)
   t61 = (v4010 >> 0x20)
   t62 = (v4012 >> (zext<64>(extract<7:0>(v4003)) & 0x3f))
   t63 = (v4026 + v3979)
   t64 = (v4019 ^ v3997)
   t65 = (v4036 * v3986)
   t66 = (v4043 ^ v3975)
   t67 = (v4056 ^ v4054)
   t68 = (v4069 * v4054)
   t69 = (v4080 >> 0x3c)
   t70 = (v4089 >> 0x20)
   t71 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t72 = (v4105 ^ v4047)
   t73 = (v4098 ^ v4076)
   t74 = (v4114 * v4054)
   t75 = (v3915 * v2051)
   t76 = (v4121 ^ v3975)
   t77 = (v4147 ^ v4140)
   t78 = (v4149 | v4107)
   t79 = concat(0x0, ((v4168 == 1) ? 0x1 : 0x0))
   t80 = (v4174 ^ v4172)
   t81 = (v4176 * v4172)
   t82 = (v4187 >> 0x3c)
   t83 = (v4196 >> 0x20)
   t84 = (v4198 >> (zext<64>(extract<7:0>(v4189)) & 0x3f))
   t85 = (v4205 ^ v4183)
   t86 = (v4212 * v4172)
   t87 = (v4219 ^ v3975)
   t88 = concat(0x0, ((v4238 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4244)
   t90 = (v4245 * v4028)
   t91 = (v4295 ^ v4293)
   t92 = (v4299 * v4293)
   t93 = (v4310 >> 0x3c)
   t94 = (v4319 >> 0x20)
   t95 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t96 = (v4328 ^ v4306)
   t97 = (v4335 * v4293)
   t98 = (v4348 ^ v4346)
   t99 = (v4350 * v4346)
  t100 = (v4361 >> 0x3c)
  t101 = (v4370 >> 0x20)
  t102 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
  t103 = (v4379 ^ v4357)
  t104 = (v4386 * v4346)
  t105 = (v4393 ^ v4342)
  t106 = (v4404 ^ v4397)
  t107 = (v4415 ^ v4413)
  t108 = (v4417 * v4413)
  t109 = (v4428 >> 0x3c)
  t110 = (v4437 >> 0x20)
  t111 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
  t112 = (v4446 ^ v4424)
  t113 = (v4453 * v4413)
  t114 = (v4460 ^ v4342)
  t115 = (v4471 ^ v4464)
  t116 = (v4526 - v4256)
  t117 = (v4528 + 0x68457)
  t118 = (v4480 | v4406)
  t119 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
  t120 = (v4570 ^ v4568)
  t121 = (v4585 * v4568)
  t122 = (v4596 >> 0x3c)
  t123 = (v4605 >> 0x20)
  t124 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
  t125 = (v4614 ^ v4592)
  t126 = (v4621 * v4568)
  t127 = concat(0x0, (0x1 & ((v4553 == 1) ? 0x1 : 0x0)))
  t128 = (v4628 ^ v4342)
  t129 = (v4646 ^ v4639)
  t130 = concat(0x0, ((v4653 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v4671)
  t132 = zext<?>(v4674)
  t133 = (v4697 ^ v4695)
  t134 = (v4699 * v4695)
  t135 = (v4710 >> 0x3c)
  t136 = (v4719 >> 0x20)
  t137 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
  t138 = (v4728 ^ v4706)
  t139 = (v4735 * v4695)
  t140 = (v4742 ^ v4342)
  t141 = (v4256 + v4544)
  t142 = (v4779 - v4764)
  t143 = (v4789 + v4781)
  t144 = (v4799 | v3248)
  t145 = (v4791 * v4682)
  t146 = (v4764 + v4808)
  t147 = (v4831 - v4823)
  t148 = (v4801 | v3433)
  t149 = concat(0x0, ((v4872 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v4876)
  t151 = (v4899 ^ v4897)
  t152 = (v4901 * v4897)
  t153 = (v4912 >> 0x3c)
  t154 = (v4921 >> 0x20)
  t155 = (v4923 >> (zext<64>(extract<7:0>(v4914)) & 0x3f))
  t156 = (v4930 ^ v4908)
  t157 = (v4937 * v4897)
  t158 = (v4944 ^ v3213)
  t159 = (v4966 - v4823)
  t160 = (v4968 - v4843)
  t161 = (v4984 + v4976)
  t162 = (v4986 * v4884)
  t163 = (v4843 + v4994)
  t164 = (v5000 - v4823)
  t165 = (v5002 - v4998)
  t166 = (v5069 - v4823)
  t167 = (v5076 - v4843)
  t168 = (v5084 - v4994)
  t169 = (v5092 - v5100)
  t170 = (v5112 + v5104)
  t171 = (v5124 + v4766)
  t172 = (v4544 + v5137)
  t173 = (v5156 + v4808)
  t174 = (v5164 + v4998)
  t175 = (v5172 + v5100)
  t176 = (v5188 + v5180)
  t177 = (v5225 & v5223)
  t178 = (v5238 + v5238)
  t179 = (v5253 + v5223)
  t180 = (v5255 - v5245)
  t181 = (v5275 & v5273)
  t182 = (v5263 & v5273)
  t183 = (v5291 >> 0x23)
  t184 = (v5223 >> 0x22)
  t185 = zext<?>(v5307)
  t186 = zext<?>(v5323)
  t187 = (v5265 & v5273)
  t188 = zext<?>(v5347)
  t189 = zext<?>(v5356)
  t190 = (v5357 << 0x23)
  t191 = (v5332 - v5372)
  t192 = (v5374 + v5365)
  t193 = (v5394 * v5372)
  t194 = (v5396 - v5390)
  t195 = (v5400 * v4877)
  t196 = (v5408 + v5390)
  t197 = zext<?>(v5424)
  t198 = zext<?>(v5427)
  t199 = zext<?>(v5435)
  t200 = zext<?>(v5438)
  t201 = zext<?>(v5446)
  t202 = zext<?>(v5449)
  t203 = zext<?>(v5457)
  t204 = zext<?>(v5466)
  t205 = zext<?>(v5475)
  t206 = zext<?>(v5484)
  t207 = concat(0x0, (((~(v5501) & ~(v5505)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v5526)
  t210 = zext<?>(v5529)
  t211 = (v5538 << 0x15)
  t212 = (v5485 | v5540)
  t213 = zext<?>(v5554)
  t214 = zext<?>(v5557)
  t215 = zext<?>(v5565)
  t216 = concat(0x0, (((~(v5583) & ~(v5587)) == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((~(v5600) & ~(v5604)) == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v5566), (((v5600 | v5604) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v5617)
  t220 = concat(0x0, ((v5624 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v5628)
  t222 = zext<?>(v5631)
  t223 = zext<?>(v5641)
  t224 = zext<?>(v5649)
  t225 = zext<?>(v5652)
  t226 = (v5661 << 0x2a)
  t227 = (v5547 & v5670)
  t228 = (v5672 | v5663)
  t229 = concat(0x0, (((v5624 == 1) ? 0x1 : 0x0) & (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0)))
  t230 = concat(0x0, ((((~(v5600) & ~(v5604)) == 1) ? 0x1 : 0x0) | (((v5624 == 1) ? 0x1 : 0x0) & (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))))
  t231 = concat(0x0, (((((~(v5600) & ~(v5604)) == 1) ? 0x1 : 0x0) | (((v5624 == 1) ? 0x1 : 0x0) & (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))) & (((v5600 | v5604) == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((v5712 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((v5712 == 1) ? 0x1 : 0x0) & (((((~(v5600) & ~(v5604)) == 1) ? 0x1 : 0x0) | (((v5624 == 1) ? 0x1 : 0x0) & (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))) & (((v5600 | v5604) == 1) ? 0x1 : 0x0))))
  t234 = concat(extract<63:8>(v5566), (((~(v5725) & ~(v5729)) == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v5566), ((((~(v5725) & ~(v5729)) == 1) ? 0x1 : 0x0) | (((v5712 == 1) ? 0x1 : 0x0) & (((((~(v5600) & ~(v5604)) == 1) ? 0x1 : 0x0) | (((v5624 == 1) ? 0x1 : 0x0) & (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))) & (((v5600 | v5604) == 1) ? 0x1 : 0x0)))))
  t236 = zext<?>(v5741)
  t237 = (v5742 << 0x3f)
  t238 = ((extract<0:0>((v5679 >> 0x3f)) == 0) ? v5679 : (v5679 & (v5679 - 0x8000000000000000)))
  t239 = (v5752 + v5744)
  t240 = (v5412 + v5372)
  t241 = -(v5412)
  t242 = (v5772 - v5372)
  t243 = (v5774 + v5754)
  t244 = (v5762 + v5792)
  t245 = (v5764 - v5792)
  t246 = (v5837 * v3835)
  t247 = (v5843 + v5839)
  t248 = (v5845 * v2792)
  t249 = (v5887 >> 0x4)
  t250 = (v5898 - v5891)
  t251 = (v5964 * v5960)
  t252 = (v5979 | v4548)
  t253 = concat(extract<63:8>(v5566), ((v5986 == 0) ? 0x1 : 0x0))
  t254 = concat(extract<63:8>(v5566), (((v5986 == 0) ? 0x1 : 0x0) & 0x52))
  t255 = concat(0x0, (0x1 | (((v5986 == 0) ? 0x1 : 0x0) & 0x52)))
  t256 = zext<?>(v6014)
  t257 = (v6015 * v5960)
  t258 = (v6023 * v6021)
  t259 = (v6025 + v5966)
  t260 = (v6017 * v5962)
  t261 = (v6041 * v5960)
  t262 = (v5960 * v6021)
  t263 = (v6043 + v6037)
  t264 = (v6047 + v6037)
  t265 = (v6051 * v6067)
  t266 = (v6029 + v6069)
  t267 = (v6059 - v6069)
  t268 = (v6109 + v6073)
  t269 = (v6142 | v6133)
  t270 = (v6149 * v6125)
  t271 = (v6179 - v5891)
  t272 = (v6223 - v6221)
  t273 = (v6214 * v6225)
  t274 = (v6221 + v6233)
  t275 = zext<?>(v6269)
  t276 = zext<?>(v6274)
  t277 = zext<?>(v6284)
  t278 = zext<?>(v6287)
  t279 = zext<?>(v6295)
  t280 = zext<?>(v6304)
  t281 = zext<?>(v6313)
  t282 = zext<?>(v6321)
  t283 = zext<?>(v6330)
  t284 = zext<?>(v6339)
  t285 = zext<?>(v6348)
  t286 = (v6356 >> 0x15)
  t287 = zext<?>(v6365)
  t288 = zext<?>(v6368)
  t289 = (v6376 >> 0x14)
  t290 = zext<?>(v6385)
  t291 = concat(0x0, (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v6418)
  t293 = zext<?>(v6429)
  t294 = zext<?>(v6438)
  t295 = (v6439 << 0x15)
  t296 = (v6349 | v6449)
  t297 = zext<?>(v6465)
  t298 = (v6473 >> 0x2a)
  t299 = zext<?>(v6482)
  t300 = zext<?>(v6485)
  t301 = (v6500 >> 0x29)
  t302 = zext<?>(v6509)
  t303 = zext<?>(v6517)
  t304 = concat(0x0, (((~(v6534) & ~(v6538)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v6559)
  t306 = zext<?>(v6567)
  t307 = concat(0x0, ((v6588 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v6592)
  t309 = zext<?>(v6595)
  t310 = zext<?>(v6603)
  t311 = zext<?>(v6619)
  t312 = (v6456 & v6628)
  t313 = zext<?>(v6639)
  t314 = zext<?>(v6648)
  t315 = (v6649 << 0x2a)
  t316 = (v6630 | v6659)
  t317 = zext<?>(v6675)
  t318 = zext<?>(v6683)
  t319 = (v6267 >> 0x3f)
  t320 = zext<?>(v6698)
  t321 = concat(extract<63:8>(v6518), (((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0))
  t322 = concat(extract<63:8>(v6518), ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6698)))
  t323 = concat(extract<63:8>(v6822), (((~(v6725) & ~(v6729)) == 1) ? 0x1 : 0x0))
  t324 = concat(0x0, (((v6588 == 1) ? 0x1 : 0x0) & (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0)))
  t325 = concat(0x0, ((((~(v6534) & ~(v6538)) == 1) ? 0x1 : 0x0) | (((v6588 == 1) ? 0x1 : 0x0) & (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0))))
  t326 = zext<?>(v6851)
  t327 = zext<?>(v6859)
  t328 = concat(extract<63:8>(v6860), ((v6873 == 1) ? 0x1 : 0x0))
  t329 = concat(extract<63:8>(v6860), (((v6873 == 1) ? 0x1 : 0x0) & ((((~(v6534) & ~(v6538)) == 1) ? 0x1 : 0x0) | (((v6588 == 1) ? 0x1 : 0x0) & (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0)))))
  t330 = concat(extract<63:8>(v6860), ((((v6873 == 1) ? 0x1 : 0x0) & ((((~(v6534) & ~(v6538)) == 1) ? 0x1 : 0x0) | (((v6588 == 1) ? 0x1 : 0x0) & (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0)))) | (((~(v6725) & ~(v6729)) == 1) ? 0x1 : 0x0)))
  t331 = concat(extract<63:8>(v6860), (((((v6873 == 1) ? 0x1 : 0x0) & ((((~(v6534) & ~(v6538)) == 1) ? 0x1 : 0x0) | (((v6588 == 1) ? 0x1 : 0x0) & (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0)))) | (((~(v6725) & ~(v6729)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6698))))
  t332 = zext<?>(v6899)
  t333 = (v6900 << 0x3f)
  t334 = ((extract<0:0>((v6666 >> 0x3f)) == 0) ? v6666 : (v6666 & (v6666 - 0x8000000000000000)))
  t335 = (v6910 - v6912)
  t336 = (v6914 + v6902)
  t337 = (v6225 - v6233)
  t338 = (v6912 + v6930)
  t339 = (v6934 - v6930)
  t340 = (v6992 + v4746)
  t341 = (v7010 - v7020)
  t342 = (v7034 + v7032)
  t343 = (v7036 * v7052)
  t344 = (v7044 + v7054)
  t345 = (v7066 - v7058)
  t346 = (v7076 + v7058)
  t347 = (v7068 * v7086)
  t348 = (v7078 + v7088)
  t349 = (v7111 - v4256)
  t350 = (v7113 - v7121)
  t351 = (v7133 + v7131)
  t352 = (v7143 + v7121)
  t353 = (v7153 + v7145)
  t354 = (v7135 * v7086)
  t355 = (v7155 + v7163)
  t356 = (v7186 | v7018)
  t357 = (v7195 * v7188)
  t358 = (v7188 * v7201)
  t359 = (v7207 + v7203)
  t360 = (v7203 - v7217)
  t361 = (v7231 + v7229)
  t362 = (v7233 * v7086)
  t363 = (v7229 - v7241)
  t364 = (v7253 + v7245)
  t365 = (v7197 + v7121)
  t366 = (v7267 + v7217)
  t367 = (v7275 + v7241)
  t368 = (v7283 + v7263)
  t369 = (v7299 + v7291)
  t370 = (v7301 + v6733)
  t371 = (v7457 * v7455)
  t372 = (v7463 >> 0x20)
  t373 = (v7472 >> 0x3c)
  t374 = (v7465 >> (zext<64>(extract<7:0>(v7474)) & 0x3f))
  t375 = (v7481 ^ v7459)
  t376 = (v7488 * v7455)
  t377 = (v7495 ^ v7399)
  t378 = (v7349 << 0x4)
  t379 = (v7506 | v7453)
  t380 = concat(extract<63:8>(v7393), 0x0)
  t381 = (v7524 * v7499)
  t382 = (v7530 ^ v7399)
  t383 = (v7532 ^ v7526)
  t384 = (v7546 * v7499)
  t385 = (v7552 - v7548)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2050)
  t394 = extract<55:48>(v2050)
  t395 = extract<47:40>(v2050)
  t396 = extract<39:32>(v2050)
  t397 = extract<31:24>(v2050)
  t398 = extract<23:16>(v2050)
  t399 = extract<15:8>(v2050)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2056)
  t415 = extract<55:48>(v2056)
  t416 = extract<47:40>(v2056)
  t417 = extract<39:32>(v2056)
  t418 = extract<31:24>(v2056)
  t419 = extract<23:16>(v2056)
  t420 = extract<15:8>(v2056)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2055)
  t436 = extract<55:48>(v2055)
  t437 = extract<47:40>(v2055)
  t438 = extract<39:32>(v2055)
  t439 = extract<31:24>(v2055)
  t440 = extract<23:16>(v2055)
  t441 = extract<15:8>(v2055)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2403)
  t450 = extract<55:48>(v2403)
  t451 = extract<47:40>(v2403)
  t452 = extract<39:32>(v2403)
  t453 = extract<31:24>(v2403)
  t454 = extract<23:16>(v2403)
  t455 = extract<15:8>(v2403)
  t456 = extract<63:56>(v2059)
  t457 = extract<55:48>(v2059)
  t458 = extract<47:40>(v2059)
  t459 = extract<39:32>(v2059)
  t460 = extract<31:24>(v2059)
  t461 = extract<23:16>(v2059)
  t462 = extract<15:8>(v2059)
  t463 = extract<63:56>(v2049)
  t464 = extract<55:48>(v2049)
  t465 = extract<47:40>(v2049)
  t466 = extract<39:32>(v2049)
  t467 = extract<31:24>(v2049)
  t468 = extract<23:16>(v2049)
  t469 = extract<15:8>(v2049)
  t470 = extract<63:56>(v3248)
  t471 = extract<55:48>(v3248)
  t472 = extract<47:40>(v3248)
  t473 = extract<39:32>(v3248)
  t474 = extract<31:24>(v3248)
  t475 = extract<23:16>(v3248)
  t476 = extract<15:8>(v3248)
  t477 = extract<63:56>(v3094)
  t478 = extract<55:48>(v3094)
  t479 = extract<47:40>(v3094)
  t480 = extract<39:32>(v3094)
  t481 = extract<31:24>(v3094)
  t482 = extract<23:16>(v3094)
  t483 = extract<15:8>(v3094)
  t484 = extract<63:56>(v3346)
  t485 = extract<55:48>(v3346)
  t486 = extract<47:40>(v3346)
  t487 = extract<39:32>(v3346)
  t488 = extract<31:24>(v3346)
  t489 = extract<23:16>(v3346)
  t490 = extract<15:8>(v3346)
  t491 = extract<63:56>(v3433)
  t492 = extract<55:48>(v3433)
  t493 = extract<47:40>(v3433)
  t494 = extract<39:32>(v3433)
  t495 = extract<31:24>(v3433)
  t496 = extract<23:16>(v3433)
  t497 = extract<15:8>(v3433)
  t498 = extract<63:56>(v3835)
  t499 = extract<55:48>(v3835)
  t500 = extract<47:40>(v3835)
  t501 = extract<39:32>(v3835)
  t502 = extract<31:24>(v3835)
  t503 = extract<23:16>(v3835)
  t504 = extract<15:8>(v3835)
  t505 = extract<63:56>(v3867)
  t506 = extract<55:48>(v3867)
  t507 = extract<47:40>(v3867)
  t508 = extract<39:32>(v3867)
  t509 = extract<31:24>(v3867)
  t510 = extract<23:16>(v3867)
  t511 = extract<15:8>(v3867)
  t512 = extract<63:56>(v4125)
  t513 = extract<55:48>(v4125)
  t514 = extract<47:40>(v4125)
  t515 = extract<39:32>(v4125)
  t516 = extract<31:24>(v4125)
  t517 = extract<23:16>(v4125)
  t518 = extract<15:8>(v4125)
  t519 = (v4223 - v4230)
  t520 = (extract<31:0>(v4242) & extract<31:0>(v4170))
  t521 = extract<63:56>(v4548)
  t522 = extract<55:48>(v4548)
  t523 = extract<47:40>(v4548)
  t524 = extract<39:32>(v4548)
  t525 = extract<31:24>(v4548)
  t526 = extract<23:16>(v4548)
  t527 = extract<15:8>(v4548)
  t528 = extract<63:56>(v4297)
  t529 = extract<55:48>(v4297)
  t530 = extract<47:40>(v4297)
  t531 = extract<39:32>(v4297)
  t532 = extract<31:24>(v4297)
  t533 = extract<23:16>(v4297)
  t534 = extract<15:8>(v4297)
  t535 = extract<63:56>(v4648)
  t536 = extract<55:48>(v4648)
  t537 = extract<47:40>(v4648)
  t538 = extract<39:32>(v4648)
  t539 = extract<31:24>(v4648)
  t540 = extract<23:16>(v4648)
  t541 = extract<15:8>(v4648)
  t542 = (0x1 & ((v4553 == 1) ? 0x1 : 0x0))
  t543 = zext<?>(v4670)
  t544 = (extract<31:0>(v4668) & v4671)
  t545 = extract<63:56>(v4675)
  t546 = extract<55:48>(v4675)
  t547 = extract<47:40>(v4675)
  t548 = extract<39:32>(v4675)
  t549 = extract<31:24>(v4674)
  t550 = extract<23:16>(v4674)
  t551 = extract<15:8>(v4674)
  t552 = extract<63:56>(v4746)
  t553 = extract<55:48>(v4746)
  t554 = extract<47:40>(v4746)
  t555 = extract<39:32>(v4746)
  t556 = extract<31:24>(v4746)
  t557 = extract<23:16>(v4746)
  t558 = extract<15:8>(v4746)
  t559 = extract<63:56>(v4256)
  t560 = extract<55:48>(v4256)
  t561 = extract<47:40>(v4256)
  t562 = extract<39:32>(v4256)
  t563 = extract<31:24>(v4256)
  t564 = extract<23:16>(v4256)
  t565 = extract<15:8>(v4256)
  t566 = (extract<31:0>(v4874) & 0x1)
  t567 = extract<63:56>(v4877)
  t568 = extract<55:48>(v4877)
  t569 = extract<47:40>(v4877)
  t570 = extract<39:32>(v4877)
  t571 = extract<31:24>(v4876)
  t572 = extract<23:16>(v4876)
  t573 = extract<15:8>(v4876)
  t574 = extract<63:56>(v4948)
  t575 = extract<55:48>(v4948)
  t576 = extract<47:40>(v4948)
  t577 = extract<39:32>(v4948)
  t578 = extract<31:24>(v4948)
  t579 = extract<23:16>(v4948)
  t580 = extract<15:8>(v4948)
  t581 = extract<63:56>(v5137)
  t582 = extract<55:48>(v5137)
  t583 = extract<47:40>(v5137)
  t584 = extract<39:32>(v5137)
  t585 = extract<31:24>(v5137)
  t586 = extract<23:16>(v5137)
  t587 = extract<15:8>(v5137)
  t588 = extract<63:56>(v5204)
  t589 = extract<55:48>(v5204)
  t590 = extract<47:40>(v5204)
  t591 = extract<39:32>(v5204)
  t592 = extract<31:24>(v5204)
  t593 = extract<23:16>(v5204)
  t594 = extract<15:8>(v5204)
  t595 = extract<63:56>(v5223)
  t596 = extract<55:48>(v5223)
  t597 = extract<47:40>(v5223)
  t598 = extract<39:32>(v5223)
  t599 = extract<31:24>(v5223)
  t600 = extract<23:16>(v5223)
  t601 = extract<15:8>(v5223)
  t602 = (extract<31:0>(v5300) & 0x10f43f1)
  t603 = (v5284 - v5277)
  t604 = (extract<31:0>(v5293) + zext<?>(v5317))
  t605 = (v5284 - v5332)
  t606 = (v5323 - (v5307 + zext<?>(v5341)))
  t607 = (v5347 + 0x1087a1f8)
  t608 = extract<31:0>(v5422)
  t609 = (v5424 & 0x1fffff)
  t610 = (v5435 | 0xf)
  t611 = extract<31:0>((0xf + v5422))
  t612 = (v5446 & 0x1fffff)
  t613 = -(v5438)
  t614 = (v5457 + extract<31:0>(v5422))
  t615 = (v5466 + 0xf)
  t616 = (v5475 & 0x1fffff)
  t617 = (v5427 - v5449)
  t618 = (v5484 - v5449)
  t619 = extract<31:0>(v5507)
  t620 = (v5526 - extract<31:0>(v5524))
  t621 = (v5554 >> 0x15)
  t622 = (extract<31:0>(v5507) + v5557)
  t623 = (v5557 - v5565)
  t624 = (v5529 - v5565)
  t625 = (v5557 + extract<31:0>(v5524))
  t626 = extract<31:0>(v5626)
  t627 = (v5628 & extract<31:0>(v5524))
  t628 = (v5631 | extract<31:0>(v5606))
  t629 = extract<31:0>(v5589)
  t630 = (v5649 - v5641)
  t631 = (v5652 - extract<31:0>(v5589))
  t632 = ((((~(v5725) & ~(v5729)) == 1) ? 0x1 : 0x0) | (((v5712 == 1) ? 0x1 : 0x0) & (((((~(v5600) & ~(v5604)) == 1) ? 0x1 : 0x0) | (((v5624 == 1) ? 0x1 : 0x0) & (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))) & (((v5600 | v5604) == 1) ? 0x1 : 0x0))))
  t633 = zext<?>(v5740)
  t634 = extract<63:56>(v5818)
  t635 = extract<55:48>(v5818)
  t636 = extract<47:40>(v5818)
  t637 = extract<39:32>(v5818)
  t638 = extract<31:24>(v5818)
  t639 = extract<23:16>(v5818)
  t640 = extract<15:8>(v5818)
  t641 = extract<63:56>(v5853)
  t642 = extract<55:48>(v5853)
  t643 = extract<47:40>(v5853)
  t644 = extract<39:32>(v5853)
  t645 = extract<31:24>(v5853)
  t646 = extract<23:16>(v5853)
  t647 = extract<15:8>(v5853)
  t648 = extract<63:56>(v5939)
  t649 = extract<55:48>(v5939)
  t650 = extract<47:40>(v5939)
  t651 = extract<39:32>(v5939)
  t652 = extract<31:24>(v5939)
  t653 = extract<23:16>(v5939)
  t654 = extract<15:8>(v5939)
  t655 = (0x1 | (((v5986 == 0) ? 0x1 : 0x0) & 0x52))
  t656 = zext<?>(v6013)
  t657 = extract<63:56>(v6160)
  t658 = extract<55:48>(v6160)
  t659 = extract<47:40>(v6160)
  t660 = extract<39:32>(v6160)
  t661 = extract<31:24>(v6160)
  t662 = extract<23:16>(v6160)
  t663 = extract<15:8>(v6160)
  t664 = extract<63:56>(v6193)
  t665 = extract<55:48>(v6193)
  t666 = extract<47:40>(v6193)
  t667 = extract<39:32>(v6193)
  t668 = extract<31:24>(v6193)
  t669 = extract<23:16>(v6193)
  t670 = extract<15:8>(v6193)
  t671 = extract<63:56>(v6233)
  t672 = extract<55:48>(v6233)
  t673 = extract<47:40>(v6233)
  t674 = extract<39:32>(v6233)
  t675 = extract<31:24>(v6233)
  t676 = extract<23:16>(v6233)
  t677 = extract<15:8>(v6233)
  t678 = extract<63:56>(v6248)
  t679 = extract<55:48>(v6248)
  t680 = extract<47:40>(v6248)
  t681 = extract<39:32>(v6248)
  t682 = extract<31:24>(v6248)
  t683 = extract<23:16>(v6248)
  t684 = extract<15:8>(v6248)
  t685 = extract<31:0>(v6267)
  t686 = (v6269 & 0x1fffff)
  t687 = (v6284 & 0x87bc7)
  t688 = (v6287 + v6287)
  t689 = (0x87bc7 + extract<31:0>(v6267))
  t690 = (v6304 & 0x1fffff)
  t691 = -(v6295)
  t692 = (v6321 + extract<31:0>(v6267))
  t693 = (v6330 + 0x87bc7)
  t694 = (v6339 & 0x1fffff)
  t695 = extract<31:0>(v6358)
  t696 = (v6365 & 0x1fffff)
  t697 = (extract<31:0>(v6378) & 0x1004ac)
  t698 = (v6348 - v6313)
  t699 = (v6313 - v6274)
  t700 = ((extract<31:0>(v6358) + 0x80256) + zext<?>(v6412))
  t701 = (v6418 - v6385)
  t702 = (v6429 - extract<31:0>(v6408))
  t703 = (v6438 & 0x1fffff)
  t704 = extract<31:0>(v6475)
  t705 = (v6482 & 0x1fffff)
  t706 = extract<31:24>(v6485)
  t707 = extract<23:16>(v6485)
  t708 = extract<15:8>(v6485)
  t709 = (extract<31:0>(v6502) & 0x1a0028)
  t710 = (v6418 & 0x1fffff)
  t711 = (v6465 - v6517)
  t712 = (v6385 | extract<31:0>(v6408))
  t713 = -(v6559)
  t714 = (v6567 & 0x1fffff)
  t715 = extract<31:0>(v6590)
  t716 = (v6592 & extract<31:0>(v6408))
  t717 = (v6595 | extract<31:0>(v6540))
  t718 = (v6517 - v6368)
  t719 = ((extract<31:0>(v6475) + 0xd0014) + zext<?>(v6613))
  t720 = (v6619 - v6509)
  t721 = (v6639 - v6603)
  t722 = (v6648 & 0x1fffff)
  t723 = (v6619 & 0x1fffff)
  t724 = (extract<31:0>(v6691) ^ 0xbe72d553)
  t725 = (v6485 - v6683)
  t726 = (v6675 - v6683)
  t727 = extract<63:56>(v6733)
  t728 = extract<55:48>(v6733)
  t729 = extract<47:40>(v6733)
  t730 = extract<39:32>(v6733)
  t731 = extract<31:24>(v6733)
  t732 = extract<23:16>(v6733)
  t733 = extract<15:8>(v6733)
  t734 = extract<63:56>(v6746)
  t735 = extract<55:48>(v6746)
  t736 = extract<47:40>(v6746)
  t737 = extract<39:32>(v6746)
  t738 = extract<31:24>(v6746)
  t739 = extract<23:16>(v6746)
  t740 = extract<15:8>(v6746)
  t741 = extract<63:56>(v6759)
  t742 = extract<55:48>(v6759)
  t743 = extract<47:40>(v6759)
  t744 = extract<39:32>(v6759)
  t745 = extract<31:24>(v6759)
  t746 = extract<23:16>(v6759)
  t747 = extract<15:8>(v6759)
  t748 = extract<63:56>(v6772)
  t749 = extract<55:48>(v6772)
  t750 = extract<47:40>(v6772)
  t751 = extract<39:32>(v6772)
  t752 = extract<31:24>(v6772)
  t753 = extract<23:16>(v6772)
  t754 = extract<15:8>(v6772)
  t755 = extract<63:56>(v6785)
  t756 = extract<55:48>(v6785)
  t757 = extract<47:40>(v6785)
  t758 = extract<39:32>(v6785)
  t759 = extract<31:24>(v6785)
  t760 = extract<23:16>(v6785)
  t761 = extract<15:8>(v6785)
  t762 = extract<63:56>(v6113)
  t763 = extract<55:48>(v6113)
  t764 = extract<47:40>(v6113)
  t765 = extract<39:32>(v6113)
  t766 = extract<31:24>(v6113)
  t767 = extract<23:16>(v6113)
  t768 = extract<15:8>(v6113)
  t769 = extract<63:56>(v6809)
  t770 = extract<55:48>(v6809)
  t771 = extract<47:40>(v6809)
  t772 = extract<39:32>(v6809)
  t773 = extract<31:24>(v6809)
  t774 = extract<23:16>(v6809)
  t775 = extract<15:8>(v6809)
  t776 = extract<63:56>(v6822)
  t777 = extract<55:48>(v6822)
  t778 = extract<47:40>(v6822)
  t779 = extract<39:32>(v6822)
  t780 = extract<31:24>(v6822)
  t781 = extract<23:16>(v6822)
  t782 = extract<15:8>(v6822)
  t783 = (v6603 | v6509)
  t784 = -(v6851)
  t785 = (v6859 & 0x1fffff)
  t786 = (((((v6873 == 1) ? 0x1 : 0x0) & ((((~(v6534) & ~(v6538)) == 1) ? 0x1 : 0x0) | (((v6588 == 1) ? 0x1 : 0x0) & (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0)))) | (((~(v6725) & ~(v6729)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6708) & ~(v6712)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6698)))
  t787 = zext<?>(v6898)
  t788 = extract<63:56>(v6962)
  t789 = extract<55:48>(v6962)
  t790 = extract<47:40>(v6962)
  t791 = extract<39:32>(v6962)
  t792 = extract<31:24>(v6962)
  t793 = extract<23:16>(v6962)
  t794 = extract<15:8>(v6962)
  t795 = extract<63:56>(v7092)
  t796 = extract<55:48>(v7092)
  t797 = extract<47:40>(v7092)
  t798 = extract<39:32>(v7092)
  t799 = extract<31:24>(v7092)
  t800 = extract<23:16>(v7092)
  t801 = extract<15:8>(v7092)
  t802 = extract<63:56>(v7167)
  t803 = extract<55:48>(v7167)
  t804 = extract<47:40>(v7167)
  t805 = extract<39:32>(v7167)
  t806 = extract<31:24>(v7167)
  t807 = extract<23:16>(v7167)
  t808 = extract<15:8>(v7167)
  t809 = extract<63:56>(v7363)
  t810 = extract<55:48>(v7363)
  t811 = extract<47:40>(v7363)
  t812 = extract<39:32>(v7363)
  t813 = extract<31:24>(v7363)
  t814 = extract<23:16>(v7363)
  t815 = extract<15:8>(v7363)
  t816 = extract<63:56>(v7393)
  t817 = extract<55:48>(v7393)
  t818 = extract<47:40>(v7393)
  t819 = extract<39:32>(v7393)
  t820 = extract<31:24>(v7393)
  t821 = extract<23:16>(v7393)
  t822 = extract<15:8>(v7393)
  t823 = extract<7:0>(v7548)
  t824 = (0x2 * extract<7:0>(v7548))
  t825 = (0x3 * extract<7:0>(v7548))
  t826 = (0x4 * extract<7:0>(v7548))
  t827 = (0x5 * extract<7:0>(v7548))
  t828 = (0x6 * extract<7:0>(v7548))
  t829 = (0x7 * extract<7:0>(v7548))
  t830 = (0x8 * extract<7:0>(v7548))
  t831 = (0x9 * extract<7:0>(v7548))
  t832 = (0xa * extract<7:0>(v7548))
  t833 = (0xb * extract<7:0>(v7548))
  t834 = (0xc * extract<7:0>(v7548))
  t835 = (0xd * extract<7:0>(v7548))
  t836 = (0xe * extract<7:0>(v7548))
  t837 = (0xf * extract<7:0>(v7548))
  t838 = (0x10 * extract<7:0>(v7548))
  t839 = (0x11 * extract<7:0>(v7548))
  t840 = (0x12 * extract<7:0>(v7548))
  t841 = (0x13 * extract<7:0>(v7548))
  t842 = (0x14 * extract<7:0>(v7548))
  t843 = (0x15 * extract<7:0>(v7548))
  t844 = (0x16 * extract<7:0>(v7548))
  t845 = (0x17 * extract<7:0>(v7548))
  t846 = (0x18 * extract<7:0>(v7548))
  t847 = (0x19 * extract<7:0>(v7548))
  t848 = (0x1a * extract<7:0>(v7548))
  t849 = (0x1b * extract<7:0>(v7548))
  t850 = (0x1c * extract<7:0>(v7548))
  t851 = (0x1d * extract<7:0>(v7548))
  t852 = (0x1e * extract<7:0>(v7548))
  t853 = (0x1f * extract<7:0>(v7548))
  t854 = (0x20 * extract<7:0>(v7548))
  t855 = (0x21 * extract<7:0>(v7548))
  t856 = (0x22 * extract<7:0>(v7548))
  t857 = (0x23 * extract<7:0>(v7548))
  t858 = (0x24 * extract<7:0>(v7548))
  t859 = (0x25 * extract<7:0>(v7548))
  t860 = (0x26 * extract<7:0>(v7548))
  t861 = (0x27 * extract<7:0>(v7548))
  t862 = (0x28 * extract<7:0>(v7548))
  t863 = (0x29 * extract<7:0>(v7548))
  t864 = (0x2a * extract<7:0>(v7548))
  t865 = (0x2b * extract<7:0>(v7548))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413b2ea9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407ba112: mov rbp, rsp
    rbp = v2770;

    // 0x1407ba11c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1407ba128: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1407ba137: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1407ba167: mov r8, rcx
    r8 = v2867;

    // 0x1407ba175: mov rax, rdx
    rax = v2792;

    // 0x1407ba17b: mov rdx, rcx
    rdx = v2882;

    // 0x1407ba19b: imul rsi, r8
    rsi = v2915;

    // 0x1407ba1f3: mov r10, rax
    r10 = v3022;

    // 0x1407ba230: mov r11, rcx
    r11 = v3078;

    // 0x1407ba233: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1407ba242: mov r8, rax
    r8 = v3088;

    // 0x1407ba245: mov rdx, rax
    rdx = v3088;

    // 0x1407ba248: xor r8, rdi
    r8 = t1;

    // 0x1407ba24b: imul r8, rdi
    r8 = t2;

    // 0x1407ba24f: mov rcx, r8
    rcx = v3103;

    // 0x1407ba252: shr rcx, 0x3c
    rcx = t3;

    // 0x1407ba256: mov rax, r8
    rax = v3103;

    // 0x1407ba259: shr rax, 0x20
    rax = t4;

    // 0x1407ba25d: shr rax, cl
    rax = t5;

    // 0x1407ba260: imul rsi, r9
    rsi = v3060;

    // 0x1407ba26e: xor rax, r8
    rax = t6;

    // 0x1407ba271: imul rax, rdi
    rax = t7;

    // 0x1407ba27f: mov r8, rdx
    r8 = v3094;

    // 0x1407ba282: xor r8, rsi
    r8 = t8;

    // 0x1407ba285: imul r8, rsi
    r8 = t9;

    // 0x1407ba289: mov rcx, r8
    rcx = v3177;

    // 0x1407ba28c: shr rcx, 0x3c
    rcx = t10;

    // 0x1407ba290: mov rdi, r8
    rdi = v3177;

    // 0x1407ba293: shr rdi, 0x20
    rdi = t11;

    // 0x1407ba297: shr rdi, cl
    rdi = t12;

    // 0x1407ba29a: xor rdi, r8
    rdi = t13;

    // 0x1407ba29d: imul rdi, rsi
    rdi = t14;

    // 0x1407ba2a1: imul r10, r9
    r10 = v3030;

    // 0x1407ba2ac: xor rax, rdi
    rax = t15;

    // 0x1407ba2bc: xor rcx, rax
    rcx = t16;

    // 0x1407ba2c3: setne r10b
    r10 = t17;

    // 0x1407ba2d1: mov r8, rdx
    r8 = v3094;

    // 0x1407ba2d8: xor r8, rax
    r8 = t18;

    // 0x1407ba2db: imul r8, rax
    r8 = t19;

    // 0x1407ba2df: mov rcx, r8
    rcx = v3290;

    // 0x1407ba2e2: shr rcx, 0x3c
    rcx = t20;

    // 0x1407ba2e6: mov rbx, r8
    rbx = v3290;

    // 0x1407ba2e9: shr rbx, 0x20
    rbx = t21;

    // 0x1407ba2ed: shr rbx, cl
    rbx = t22;

    // 0x1407ba2f0: xor rbx, r8
    rbx = t23;

    // 0x1407ba2f3: imul rbx, rax
    rbx = t24;

    // 0x1407ba2f7: xor rbx, rdi
    rbx = t25;

    // 0x1407ba307: xor rax, rbx
    rax = t26;

    // 0x1407ba30e: setne r8b
    r8 = t27;

    // 0x1407ba31c: mov rbx, rdx
    rbx = v3094;

    // 0x1407ba31f: xor rbx, rax
    rbx = t28;

    // 0x1407ba322: imul rbx, rax
    rbx = t29;

    // 0x1407ba326: mov rcx, rbx
    rcx = v3377;

    // 0x1407ba329: shr rcx, 0x3c
    rcx = t30;

    // 0x1407ba32d: mov r15, rbx
    r15 = v3377;

    // 0x1407ba330: shr r15, 0x20
    r15 = t31;

    // 0x1407ba334: shr r15, cl
    r15 = t32;

    // 0x1407ba337: xor r15, rbx
    r15 = t33;

    // 0x1407ba33a: imul r15, rax
    r15 = t34;

    // 0x1407ba33e: xor r15, rdi
    r15 = t35;

    // 0x1407ba34d: xor rax, r15
    rax = t36;

    // 0x1407ba354: setne sil
    rsi = t37;

    // 0x1407ba358: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1407ba36a: mov r15, r13
    r15 = v3453;

    // 0x1407ba36d: xor r15, rbx
    r15 = v3455;

    // 0x1407ba374: mov rcx, r15
    rcx = v3466;

    // 0x1407ba37b: mov r11, r15
    r11 = v3466;

    // 0x1407ba385: mov rax, r13
    rax = v3453;

    // 0x1407ba392: xor rax, rdx
    rax = v3497;

    // 0x1407ba399: mov rcx, rax
    rcx = v3506;

    // 0x1407ba3a4: mov r12, rax
    r12 = v3506;

    // 0x1407ba3cc: mov rax, r13
    rax = v3453;

    // 0x1407ba3dd: xor rax, rbx
    rax = v3597;

    // 0x1407ba3e4: mov rcx, rax
    rcx = v3606;

    // 0x1407ba3eb: mov r12, rax
    r12 = v3606;

    // 0x1407ba418: mov r15, r13
    r15 = v3453;

    // 0x1407ba425: xor r15, r12
    r15 = v3682;

    // 0x1407ba42c: mov rcx, r15
    rcx = v3691;

    // 0x1407ba433: mov r13, r15
    r13 = v3691;

    // 0x1407ba464: mov rdx, rcx
    rdx = v3761;

    // 0x1407ba475: mov rcx, rax
    rcx = v3781;

    // 0x1407ba478: or rcx, qword ptr [rbp - 0x28]
    rcx = v3794;

    // 0x1407ba483: or rsi, rcx
    rsi = t38;

    // 0x1407ba486: or rsi, r8
    rsi = t39;

    // 0x1407ba489: or rsi, r10
    rsi = t40;

    // 0x1407ba48c: or rsi, rdx
    rsi = v3828;

    // 0x1407ba49d: imul rax, rsi
    rax = t41;

    // 0x1407ba4a1: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x1407ba4a5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1407ba4b4: mov rsi, rcx
    rsi = v3861;

    // 0x1407ba4b7: mov r10, rcx
    r10 = v3861;

    // 0x1407ba4ba: xor rsi, rdx
    rsi = t42;

    // 0x1407ba4bd: imul rsi, rdx
    rsi = t43;

    // 0x1407ba4c1: mov rcx, rsi
    rcx = v3876;

    // 0x1407ba4c4: shr rcx, 0x3c
    rcx = t44;

    // 0x1407ba4c8: mov r8, rsi
    r8 = v3876;

    // 0x1407ba4cb: shr r8, 0x20
    r8 = t45;

    // 0x1407ba4cf: shr r8, cl
    r8 = t46;

    // 0x1407ba4dc: add rcx, rax
    rcx = t47;

    // 0x1407ba4df: mov r9, rcx
    r9 = v3907;

    // 0x1407ba4e2: xor r8, rsi
    r8 = t48;

    // 0x1407ba4e5: imul r8, rdx
    r8 = t49;

    // 0x1407ba4f3: mov rsi, r10
    rsi = v3867;

    // 0x1407ba4f6: xor rsi, rax
    rsi = t50;

    // 0x1407ba4f9: imul rsi, rax
    rsi = t51;

    // 0x1407ba4fd: mov rcx, rsi
    rcx = v3939;

    // 0x1407ba500: shr rcx, 0x3c
    rcx = t52;

    // 0x1407ba504: mov rdx, rsi
    rdx = v3939;

    // 0x1407ba507: shr rdx, 0x20
    rdx = t53;

    // 0x1407ba50b: shr rdx, cl
    rdx = t54;

    // 0x1407ba50e: xor rdx, rsi
    rdx = t55;

    // 0x1407ba511: imul rdx, rax
    rdx = t56;

    // 0x1407ba515: xor r8, rdx
    r8 = t57;

    // 0x1407ba522: mov r15, r10
    r15 = v3867;

    // 0x1407ba525: xor r15, rax
    r15 = t58;

    // 0x1407ba528: imul r15, rax
    r15 = t59;

    // 0x1407ba52c: mov rcx, r15
    rcx = v3997;

    // 0x1407ba52f: shr rcx, 0x3c
    rcx = t60;

    // 0x1407ba533: mov rbx, r15
    rbx = v3997;

    // 0x1407ba536: shr rbx, 0x20
    rbx = t61;

    // 0x1407ba53a: shr rbx, cl
    rbx = t62;

    // 0x1407ba547: add rsi, r8
    rsi = t63;

    // 0x1407ba54a: xor rbx, r15
    rbx = t64;

    // 0x1407ba54d: imul rbx, rax
    rbx = t65;

    // 0x1407ba551: xor rbx, rdx
    rbx = t66;

    // 0x1407ba55e: mov r8, r10
    r8 = v3867;

    // 0x1407ba565: xor r8, rax
    r8 = t67;

    // 0x1407ba568: imul r8, rax
    r8 = t68;

    // 0x1407ba56c: mov rcx, r8
    rcx = v4076;

    // 0x1407ba56f: shr rcx, 0x3c
    rcx = t69;

    // 0x1407ba573: mov r15, r8
    r15 = v4076;

    // 0x1407ba576: shr r15, 0x20
    r15 = t70;

    // 0x1407ba57a: shr r15, cl
    r15 = t71;

    // 0x1407ba587: xor rcx, rbx
    rcx = t72;

    // 0x1407ba58a: xor r15, r8
    r15 = t73;

    // 0x1407ba58d: imul r15, rax
    r15 = t74;

    // 0x1407ba591: imul r9, qword ptr [r12 + 0xe8]
    r9 = t75;

    // 0x1407ba5a1: xor r15, rdx
    r15 = t76;

    // 0x1407ba5ae: xor rax, r15
    rax = t77;

    // 0x1407ba5b3: or rax, rcx
    rax = t78;

    // 0x1407ba5b6: sete bl
    rbx = t79;

    // 0x1407ba5c3: mov r8, r10
    r8 = v3867;

    // 0x1407ba5c6: xor r8, rax
    r8 = t80;

    // 0x1407ba5c9: imul r8, rax
    r8 = t81;

    // 0x1407ba5cd: mov rcx, r8
    rcx = v4183;

    // 0x1407ba5d0: shr rcx, 0x3c
    rcx = t82;

    // 0x1407ba5d4: mov r15, r8
    r15 = v4183;

    // 0x1407ba5d7: shr r15, 0x20
    r15 = t83;

    // 0x1407ba5db: shr r15, cl
    r15 = t84;

    // 0x1407ba5de: xor r15, r8
    r15 = t85;

    // 0x1407ba5e1: imul r15, rax
    r15 = t86;

    // 0x1407ba5e5: xor r15, rdx
    r15 = t87;

    // 0x1407ba5fa: sete al
    rax = t88;

    // 0x1407ba5fd: and eax, ebx
    rax = t89;

    // 0x1407ba5ff: imul rax, rsi
    rax = t90;

    // 0x1407ba603: mov r9, rax
    r9 = v4252;

    // 0x1407ba62a: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1407ba63c: mov rdx, rcx
    rdx = v4291;

    // 0x1407ba63f: mov r10, rcx
    r10 = v4291;

    // 0x1407ba642: xor rdx, rax
    rdx = t91;

    // 0x1407ba645: imul rdx, rax
    rdx = t92;

    // 0x1407ba649: mov rcx, rdx
    rcx = v4306;

    // 0x1407ba64c: shr rcx, 0x3c
    rcx = t93;

    // 0x1407ba650: mov r8, rdx
    r8 = v4306;

    // 0x1407ba653: shr r8, 0x20
    r8 = t94;

    // 0x1407ba657: shr r8, cl
    r8 = t95;

    // 0x1407ba65a: xor r8, rdx
    r8 = t96;

    // 0x1407ba65d: imul r8, rax
    r8 = t97;

    // 0x1407ba66b: mov rdx, r10
    rdx = v4297;

    // 0x1407ba66e: xor rdx, rax
    rdx = t98;

    // 0x1407ba671: imul rdx, rax
    rdx = t99;

    // 0x1407ba675: mov rcx, rdx
    rcx = v4357;

    // 0x1407ba678: shr rcx, 0x3c
    rcx = t100;

    // 0x1407ba67c: mov r15, rdx
    r15 = v4357;

    // 0x1407ba67f: shr r15, 0x20
    r15 = t101;

    // 0x1407ba683: shr r15, cl
    r15 = t102;

    // 0x1407ba686: xor r15, rdx
    r15 = t103;

    // 0x1407ba689: imul r15, rax
    r15 = t104;

    // 0x1407ba68d: xor r15, r8
    r15 = t105;

    // 0x1407ba69a: xor rbx, r15
    rbx = t106;

    // 0x1407ba6a7: mov rdx, r10
    rdx = v4297;

    // 0x1407ba6aa: xor rdx, rax
    rdx = t107;

    // 0x1407ba6ad: imul rdx, rax
    rdx = t108;

    // 0x1407ba6b1: mov rcx, rdx
    rcx = v4424;

    // 0x1407ba6b4: shr rcx, 0x3c
    rcx = t109;

    // 0x1407ba6b8: mov r15, rdx
    r15 = v4424;

    // 0x1407ba6bb: shr r15, 0x20
    r15 = t110;

    // 0x1407ba6bf: shr r15, cl
    r15 = t111;

    // 0x1407ba6c2: xor r15, rdx
    r15 = t112;

    // 0x1407ba6c5: imul r15, rax
    r15 = t113;

    // 0x1407ba6c9: xor r15, r8
    r15 = t114;

    // 0x1407ba6d6: xor rax, r15
    rax = t115;

    // 0x1407ba6d9: mov rcx, rax
    rcx = v4473;

    // 0x1407ba6fe: sub rdx, r9
    rdx = t116;

    // 0x1407ba701: add rdx, 0x68457
    rdx = t117;

    // 0x1407ba708: imul rdx, rax
    rdx = v4536;

    // 0x1407ba70c: or rcx, rbx
    rcx = t118;

    // 0x1407ba716: sete al
    rax = t119;

    // 0x1407ba723: mov r15, r10
    r15 = v4297;

    // 0x1407ba726: mov r13, r10
    r13 = v4297;

    // 0x1407ba72d: xor r15, rbx
    r15 = t120;

    // 0x1407ba730: imul r15, rbx
    r15 = t121;

    // 0x1407ba734: mov rcx, r15
    rcx = v4592;

    // 0x1407ba737: shr rcx, 0x3c
    rcx = t122;

    // 0x1407ba73b: mov r12, r15
    r12 = v4592;

    // 0x1407ba73e: shr r12, 0x20
    r12 = t123;

    // 0x1407ba742: shr r12, cl
    r12 = t124;

    // 0x1407ba745: xor r12, r15
    r12 = t125;

    // 0x1407ba748: imul r12, rbx
    r12 = t126;

    // 0x1407ba74c: and sil, al
    rsi = t127;

    // 0x1407ba74f: xor r12, r8
    r12 = t128;

    // 0x1407ba75c: xor rax, r12
    rax = t129;

    // 0x1407ba76b: sete cl
    rcx = t130;

    // 0x1407ba76e: movzx eax, sil
    rax = t131;

    // 0x1407ba772: and ecx, eax
    rcx = t132;

    // 0x1407ba774: mov r10, rcx
    r10 = v4675;

    // 0x1407ba788: mov rsi, r13
    rsi = v4572;

    // 0x1407ba78b: xor rsi, rax
    rsi = t133;

    // 0x1407ba78e: imul rsi, rax
    rsi = t134;

    // 0x1407ba792: mov rcx, rsi
    rcx = v4706;

    // 0x1407ba795: shr rcx, 0x3c
    rcx = t135;

    // 0x1407ba799: mov rbx, rsi
    rbx = v4706;

    // 0x1407ba79c: shr rbx, 0x20
    rbx = t136;

    // 0x1407ba7a0: shr rbx, cl
    rbx = t137;

    // 0x1407ba7a3: xor rbx, rsi
    rbx = t138;

    // 0x1407ba7a6: imul rbx, rax
    rbx = t139;

    // 0x1407ba7aa: xor rbx, r8
    rbx = t140;

    // 0x1407ba7b4: lea r8, [r9 + rdx]
    r8 = t141;

    // 0x1407ba7b8: mov r13, r9
    r13 = v4256;

    // 0x1407ba7c2: mov rax, rbx
    rax = v4746;

    // 0x1407ba7c5: sub rax, r8
    rax = t142;

    // 0x1407ba7d2: add rsi, rax
    rsi = t143;

    // 0x1407ba7d5: mov r9, qword ptr [rbp - 0x40]
    r9 = v3346;

    // 0x1407ba7d9: or r9, qword ptr [rbp - 0x18]
    r9 = t144;

    // 0x1407ba7dd: imul rsi, r10
    rsi = t145;

    // 0x1407ba7e1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2867;

    // 0x1407ba7ea: add r8, rsi
    r8 = t146;

    // 0x1407ba7f7: sub r12, r8
    r12 = t147;

    // 0x1407ba7fd: imul r12, rax
    r12 = v4833;

    // 0x1407ba801: mov r14, rax
    r14 = v4841;

    // 0x1407ba80a: or r9, qword ptr [rbp - 0x38]
    r9 = t148;

    // 0x1407ba80e: sete al
    rax = t149;

    // 0x1407ba811: and eax, ecx
    rax = t150;

    // 0x1407ba813: mov rbx, rax
    rbx = v4877;

    // 0x1407ba824: mov r10, qword ptr [rbp - 0x48]
    r10 = v3094;

    // 0x1407ba828: xor r10, rax
    r10 = t151;

    // 0x1407ba82b: imul r10, rax
    r10 = t152;

    // 0x1407ba82f: mov rcx, r10
    rcx = v4908;

    // 0x1407ba832: shr rcx, 0x3c
    rcx = t153;

    // 0x1407ba836: mov r9, r10
    r9 = v4908;

    // 0x1407ba839: shr r9, 0x20
    r9 = t154;

    // 0x1407ba83d: shr r9, cl
    r9 = t155;

    // 0x1407ba840: xor r9, r10
    r9 = t156;

    // 0x1407ba843: imul r9, rax
    r9 = t157;

    // 0x1407ba847: xor r9, rdi
    r9 = t158;

    // 0x1407ba84e: mov rax, r9
    rax = v4948;

    // 0x1407ba851: sub rax, r8
    rax = t159;

    // 0x1407ba854: sub rax, r12
    rax = t160;

    // 0x1407ba861: add r10, rax
    r10 = t161;

    // 0x1407ba864: imul r10, rbx
    r10 = t162;

    // 0x1407ba868: lea rdi, [r12 + r10]
    rdi = t163;

    // 0x1407ba876: sub r9, r8
    r9 = t164;

    // 0x1407ba879: sub r9, rdi
    r9 = t165;

    // 0x1407ba87c: mov rax, qword ptr [rbp - 0x20]
    rax = v3453;

    // 0x1407ba88a: xor rax, rbx
    rax = v5020;

    // 0x1407ba891: mov rcx, rax
    rcx = v5029;

    // 0x1407ba898: mov r15, rax
    r15 = v5029;

    // 0x1407ba8ac: sub r15, r8
    r15 = t166;

    // 0x1407ba8af: sub r15, r12
    r15 = t167;

    // 0x1407ba8b2: sub r15, r10
    r15 = t168;

    // 0x1407ba8b5: imul r9, qword ptr [rbp - 0x70]
    r9 = v5010;

    // 0x1407ba8ba: sub r15, r9
    r15 = t169;

    // 0x1407ba8c7: add rax, r15
    rax = t170;

    // 0x1407ba8ca: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x1407ba8ce: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1407ba8d6: add rcx, r13
    rcx = t171;

    // 0x1407ba8dd: add rdx, rcx
    rdx = t172;

    // 0x1407ba8e0: add rdx, rsi
    rdx = t173;

    // 0x1407ba8e3: add rdx, rdi
    rdx = t174;

    // 0x1407ba8e6: add rdx, r9
    rdx = t175;

    // 0x1407ba8f3: add rcx, rdx
    rcx = t176;

    // 0x1407ba8f6: mov r13, qword ptr [rbp - 0x90]
    r13 = v3761;

    // 0x1407ba901: add rcx, rax
    rcx = v5190;

    // 0x1407ba90b: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1407ba924: and rax, r8
    rax = t177;

    // 0x1407ba927: add rax, rax
    rax = t178;

    // 0x1407ba934: add rcx, r8
    rcx = t179;

    // 0x1407ba937: mov rdx, rcx
    rdx = v5255;

    // 0x1407ba93a: sub rcx, rax
    rcx = t180;

    // 0x1407ba947: mov rsi, r8
    rsi = v5223;

    // 0x1407ba94a: and rsi, rax
    rsi = t181;

    // 0x1407ba94d: and rdx, rax
    rdx = t182;

    // 0x1407ba950: mov rdi, r8
    rdi = v5223;

    // 0x1407ba953: shr rdi, 0x23
    rdi = t183;

    // 0x1407ba957: shr r8, 0x22
    r8 = t184;

    // 0x1407ba95b: and r8d, 0x10f43f1
    r8 = t185;

    // 0x1407ba965: adc edi, 0
    rdi = t186;

    // 0x1407ba968: and rcx, rax
    rcx = t187;

    // 0x1407ba96e: sbb edi, r8d
    rdi = t188;

    // 0x1407ba971: add edi, 0x1087a1f8
    rdi = t189;

    // 0x1407ba977: shl rdi, 0x23
    rdi = t190;

    // 0x1407ba97b: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x1407ba980: sub rcx, r11
    rcx = t191;

    // 0x1407ba983: add rcx, rdi
    rcx = t192;

    // 0x1407ba986: imul rcx, r14
    rcx = v5382;

    // 0x1407ba994: imul r14, r11
    r14 = t193;

    // 0x1407ba998: sub r14, rcx
    r14 = t194;

    // 0x1407ba99b: imul r14, qword ptr [rbp - 0x10]
    r14 = t195;

    // 0x1407ba9a0: add r14, rcx
    r14 = t196;

    // 0x1407ba9a8: mov r12, qword ptr [rbp - 0x68]
    r12 = v4297;

    // 0x1407ba9ac: mov edx, r12d
    rdx = t197;

    // 0x1407ba9af: and edx, eax
    rdx = t198;

    // 0x1407ba9b1: mov ecx, r12d
    rcx = t199;

    // 0x1407ba9b4: or ecx, 0xf
    rcx = t200;

    // 0x1407ba9b7: lea esi, [r12 + 0xf]
    rsi = t201;

    // 0x1407ba9bc: and esi, eax
    rsi = t202;

    // 0x1407ba9be: neg ecx
    rcx = t203;

    // 0x1407ba9c0: add ecx, r12d
    rcx = t204;

    // 0x1407ba9c3: add ecx, 0xf
    rcx = t205;

    // 0x1407ba9c6: and ecx, eax
    rcx = t206;

    // 0x1407ba9cc: seta bl
    rbx = t207;

    // 0x1407ba9d3: seta dl
    rdx = t208;

    // 0x1407ba9d6: mov r8d, ebx
    r8 = t209;

    // 0x1407ba9d9: sub r8d, edx
    r8 = t210;

    // 0x1407ba9dc: mov rsi, r8
    rsi = v5530;

    // 0x1407ba9df: shl rsi, 0x15
    rsi = t211;

    // 0x1407ba9e3: or rcx, rsi
    rcx = t212;

    // 0x1407ba9e6: mov r9d, r12d
    r9 = t213;

    // 0x1407ba9e9: shr r9d, 0x15
    r9 = t214;

    // 0x1407ba9ed: add ebx, r9d
    rbx = t215;

    // 0x1407ba9f5: seta sil
    rsi = t216;

    // 0x1407ba9fe: seta dil
    rdi = t217;

    // 0x1407baa02: setbe bl
    rbx = t218;

    // 0x1407baa08: add r9d, edx
    r9 = t219;

    // 0x1407baa0b: sete r8b
    r8 = t220;

    // 0x1407baa0f: mov r9d, r8d
    r9 = t221;

    // 0x1407baa12: and r9d, edx
    r9 = t222;

    // 0x1407baa15: mov r10d, r9d
    r10 = t222;

    // 0x1407baa18: or r10d, edi
    r10 = t223;

    // 0x1407baa1b: mov r15d, esi
    r15 = t224;

    // 0x1407baa1e: sub r15d, r10d
    r15 = t225;

    // 0x1407baa21: mov r10, r15
    r10 = v5653;

    // 0x1407baa24: shl r10, 0x2a
    r10 = t226;

    // 0x1407baa32: and rcx, rax
    rcx = t227;

    // 0x1407baa35: or rcx, r10
    rcx = t228;

    // 0x1407baa38: and r8b, dl
    r8 = t229;

    // 0x1407baa3b: or dil, r8b
    rdi = t230;

    // 0x1407baa3e: and dil, bl
    rdi = t231;

    // 0x1407baa44: sete dl
    rdx = t232;

    // 0x1407baa47: and dl, dil
    rdx = t233;

    // 0x1407baa4d: seta bl
    rbx = t234;

    // 0x1407baa50: or bl, dl
    rbx = t235;

    // 0x1407baa52: movzx edx, bl
    rdx = t236;

    // 0x1407baa55: shl rdx, 0x3f
    rdx = t237;

    // 0x1407baa59: btr rcx, 0x3f
    rcx = t238;

    // 0x1407baa5e: add rcx, rdx
    rcx = t239;

    // 0x1407baa61: lea rdx, [r14 + r11]
    rdx = t240;

    // 0x1407baa65: neg r14
    r14 = t241;

    // 0x1407baa68: mov rsi, r14
    rsi = v5764;

    // 0x1407baa6b: sub rsi, r11
    rsi = t242;

    // 0x1407baa6e: add rsi, rcx
    rsi = t243;

    // 0x1407baa71: mov r10, qword ptr [rbp - 0x70]
    r10 = v3781;

    // 0x1407baa75: imul rsi, r10
    rsi = v5782;

    // 0x1407baa79: add rdx, rsi
    rdx = t244;

    // 0x1407baa7c: sub r14, rsi
    r14 = t245;

    // 0x1407baa7f: mov r15, r13
    r15 = v5198;

    // 0x1407baa86: add r14, rdx
    r14 = v5796;

    // 0x1407baa9a: imul rax, qword ptr [rbp - 0x50]
    rax = t246;

    // 0x1407baaa9: add rcx, rax
    rcx = t247;

    // 0x1407baaac: imul rcx, qword ptr [rbp - 0x60]
    rcx = t248;

    // 0x1407baab5: mov rax, qword ptr [rbp - 0x80]
    rax = v2818;

    // 0x1407baac1: mov rax, r12
    rax = v5422;

    // 0x1407baac4: mov r13, r12
    r13 = v5422;

    // 0x1407baac7: shr rax, cl
    rax = t249;

    // 0x1407baaca: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3867;

    // 0x1407baace: sub rdx, rax
    rdx = t250;

    // 0x1407baadc: mov r12, qword ptr [rbp - 0x58]
    r12 = v2963;

    // 0x1407baae0: or r12, r11
    r12 = v5912;

    // 0x1407baae3: or r12, r15
    r12 = v5812;

    // 0x1407baaea: add rdx, rax
    rdx = v5891;

    // 0x1407baaf1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2673;

    // 0x1407baaf5: mov r14, qword ptr [rdi + 0x100]
    r14 = v2055;

    // 0x1407bab0a: imul rsi, r14
    rsi = t251;

    // 0x1407bab15: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4648;

    // 0x1407bab1c: or r9, qword ptr [rbp - 0xb0]
    r9 = t252;

    // 0x1407bab23: setne bl
    rbx = t253;

    // 0x1407bab26: or bl, r8b
    rbx = t253;

    // 0x1407bab29: and bl, cl
    rbx = t254;

    // 0x1407bab2b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4841;

    // 0x1407bab2f: or cl, bl
    rcx = t255;

    // 0x1407bab31: movzx r8d, cl
    r8 = t256;

    // 0x1407bab35: imul r8, r14
    r8 = t257;

    // 0x1407bab43: mov rcx, r8
    rcx = v6017;

    // 0x1407bab46: imul rcx, r9
    rcx = t258;

    // 0x1407bab4a: add rcx, rsi
    rcx = t259;

    // 0x1407bab4d: imul r8, rdx
    r8 = t260;

    // 0x1407bab5b: imul rdx, r14
    rdx = t261;

    // 0x1407bab5f: imul r14, r9
    r14 = t262;

    // 0x1407bab63: add rdx, r8
    rdx = t263;

    // 0x1407bab66: add r14, r8
    r14 = t264;

    // 0x1407bab69: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4877;

    // 0x1407bab6d: imul rdx, rsi
    rdx = t265;

    // 0x1407bab71: add rcx, rdx
    rcx = t266;

    // 0x1407bab74: sub r14, rdx
    r14 = t267;

    // 0x1407bab77: mov rdx, r15
    rdx = v5812;

    // 0x1407bab7a: or rdx, r10
    rdx = v5790;

    // 0x1407bab81: imul r14, rdx
    r14 = v6081;

    // 0x1407bab85: add r14, rcx
    r14 = t268;

    // 0x1407bab8b: mov rdx, qword ptr [rdi + 0x120]
    rdx = v2057;

    // 0x1407bab92: sub rdx, rcx
    rdx = v6123;

    // 0x1407bab95: or r11, rsi
    r11 = v6067;

    // 0x1407bab98: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3796;

    // 0x1407bab9f: or rsi, r15
    rsi = v6140;

    // 0x1407baba2: or rsi, r11
    rsi = t269;

    // 0x1407baba5: imul rsi, rdx
    rsi = t270;

    // 0x1407baba9: add rsi, rcx
    rsi = v6156;

    // 0x1407babb3: mov rcx, r13
    rcx = v5889;

    // 0x1407babb6: sub rcx, rax
    rcx = t271;

    // 0x1407babbd: add rcx, rax
    rcx = v5891;

    // 0x1407babc4: mov rcx, r11
    rcx = v6133;

    // 0x1407babc7: or rcx, qword ptr [rbp - 0x28]
    rcx = v6212;

    // 0x1407babcb: mov rdx, qword ptr [rdi + 0xf8]
    rdx = v2053;

    // 0x1407babd2: mov r11, qword ptr [rdi + 0x170]
    r11 = v2049;

    // 0x1407babd9: sub r11, rdx
    r11 = t272;

    // 0x1407babdc: imul rcx, r11
    rcx = t273;

    // 0x1407babe4: add rdx, rcx
    rdx = t274;

    // 0x1407babeb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5223;

    // 0x1407babf2: mov edx, edi
    rdx = t275;

    // 0x1407babf9: and edx, ecx
    rdx = t276;

    // 0x1407bac01: mov eax, edi
    rax = t277;

    // 0x1407bac03: and eax, r8d
    rax = t278;

    // 0x1407bac06: add eax, eax
    rax = t279;

    // 0x1407bac08: add r8d, edi
    r8 = t280;

    // 0x1407bac0b: and r8d, ecx
    r8 = t281;

    // 0x1407bac0e: neg eax
    rax = t282;

    // 0x1407bac10: add eax, edi
    rax = t283;

    // 0x1407bac12: add eax, 0x87bc7
    rax = t284;

    // 0x1407bac17: and eax, ecx
    rax = t285;

    // 0x1407bac19: mov r10, rdi
    r10 = v6267;

    // 0x1407bac1c: shr r10, 0x15
    r10 = t286;

    // 0x1407bac20: mov r15d, r10d
    r15 = t287;

    // 0x1407bac23: and r15d, ecx
    r15 = t288;

    // 0x1407bac26: mov rcx, rdi
    rcx = v6267;

    // 0x1407bac29: shr rcx, 0x14
    rcx = t289;

    // 0x1407bac2d: and ecx, 0x1004ac
    rcx = t290;

    // 0x1407bac38: seta bl
    rbx = t291;

    // 0x1407bac3e: adc r10d, 0x80256
    r10 = t292;

    // 0x1407bac45: mov edx, r10d
    rdx = t292;

    // 0x1407bac48: sub edx, ecx
    rdx = t293;

    // 0x1407bac4a: sub edx, ebx
    rdx = t294;

    // 0x1407bac4c: mov esi, edx
    rsi = t294;

    // 0x1407bac4e: shl rdx, 0x15
    rdx = t295;

    // 0x1407bac52: or rax, rdx
    rax = t296;

    // 0x1407bac5a: and esi, edx
    rsi = t297;

    // 0x1407bac5c: mov r9, rdi
    r9 = v6267;

    // 0x1407bac5f: shr r9, 0x2a
    r9 = t298;

    // 0x1407bac63: mov r8d, r9d
    r8 = t299;

    // 0x1407bac66: and r8d, edx
    r8 = t300;

    // 0x1407bac6d: mov r8, rdi
    r8 = v6267;

    // 0x1407bac70: shr r8, 0x29
    r8 = t301;

    // 0x1407bac74: and r8d, 0x1a0028
    r8 = t302;

    // 0x1407bac7b: and r10d, edx
    r10 = t303;

    // 0x1407bac84: seta r13b
    r13 = t304;

    // 0x1407bac88: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2927;

    // 0x1407bac8f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3136;

    // 0x1407bac96: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3217;

    // 0x1407baca1: or ecx, ebx
    rcx = t305;

    // 0x1407baca3: neg ecx
    rcx = t306;

    // 0x1407bacad: sete dl
    rdx = t307;

    // 0x1407bacb0: mov ecx, edx
    rcx = t308;

    // 0x1407bacb2: and ecx, ebx
    rcx = t309;

    // 0x1407bacb4: or ecx, r13d
    rcx = t310;

    // 0x1407bacba: adc r9d, 0xd0014
    r9 = t311;

    // 0x1407baccb: and rax, rsi
    rax = t312;

    // 0x1407bacce: mov esi, r9d
    rsi = t311;

    // 0x1407bacd1: sub esi, r8d
    rsi = t313;

    // 0x1407bacd4: sub esi, ecx
    rsi = t314;

    // 0x1407bacd6: mov r15d, esi
    r15 = t314;

    // 0x1407bacd9: shl rsi, 0x2a
    rsi = t315;

    // 0x1407bacdd: or rax, rsi
    rax = t316;

    // 0x1407bace5: and r15d, esi
    r15 = t317;

    // 0x1407bace8: and r9d, esi
    r9 = t318;

    // 0x1407baceb: shr rdi, 0x3f
    rdi = t319;

    // 0x1407bacef: xor edi, dword ptr [rbp - 0x80]
    rdi = t320;

    // 0x1407bacf6: seta r10b
    r10 = t321;

    // 0x1407bacfa: xor r10b, dil
    r10 = t322;

    // 0x1407bad00: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x1407bad04: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5204;

    // 0x1407bad0f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5818;

    // 0x1407bad1b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5939;

    // 0x1407bad24: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5853;

    // 0x1407bad30: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4125;

    // 0x1407bad47: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6160;

    // 0x1407bad56: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6193;

    // 0x1407bad62: seta sil
    rsi = t323;

    // 0x1407bad66: and dl, bl
    rdx = t324;

    // 0x1407bad68: or r13b, dl
    r13 = t325;

    // 0x1407bad6b: or ecx, r8d
    rcx = t326;

    // 0x1407bad6e: neg ecx
    rcx = t327;

    // 0x1407bad76: sete cl
    rcx = t328;

    // 0x1407bad79: and cl, r13b
    rcx = t329;

    // 0x1407bad7c: or cl, sil
    rcx = t330;

    // 0x1407bad7f: xor cl, r10b
    rcx = t331;

    // 0x1407bad82: movzx ecx, cl
    rcx = t332;

    // 0x1407bad85: shl rcx, 0x3f
    rcx = t333;

    // 0x1407bad89: btr rax, 0x3f
    rax = t334;

    // 0x1407bad8e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6248;

    // 0x1407bad92: sub rax, rdx
    rax = t335;

    // 0x1407bad95: add rax, rcx
    rax = t336;

    // 0x1407bad98: imul rax, qword ptr [rbp - 0x70]
    rax = v6922;

    // 0x1407bad9d: sub r11, qword ptr [rbp - 0x28]
    r11 = t337;

    // 0x1407bada1: add rdx, rax
    rdx = t338;

    // 0x1407bada4: sub r11, rax
    r11 = t339;

    // 0x1407badaf: add r11, rdx
    r11 = v6942;

    // 0x1407badc8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5124;

    // 0x1407baddc: add rdx, qword ptr [rbp - 0xd0]
    rdx = t340;

    // 0x1407bade3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4508;

    // 0x1407badea: imul rcx, rsi
    rcx = v7002;

    // 0x1407badee: sub rdx, rcx
    rdx = t341;

    // 0x1407badf1: mov rdi, rdx
    rdi = v7024;

    // 0x1407badfe: add rdx, rdi
    rdx = t342;

    // 0x1407bae04: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4675;

    // 0x1407bae0b: imul rdx, r8
    rdx = t343;

    // 0x1407bae0f: add rcx, rdx
    rcx = t344;

    // 0x1407bae1c: sub rax, rcx
    rax = t345;

    // 0x1407bae29: add rdx, rcx
    rdx = t346;

    // 0x1407bae2c: mov r9, qword ptr [rbp - 0x10]
    r9 = v4877;

    // 0x1407bae30: imul rax, r9
    rax = t347;

    // 0x1407bae34: add rdx, rax
    rdx = t348;

    // 0x1407bae3f: mov rax, qword ptr [rbp - 0x48]
    rax = v4948;

    // 0x1407bae43: sub rax, qword ptr [rbp - 0xc0]
    rax = t349;

    // 0x1407bae4a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x1407bae51: sub rax, rdi
    rax = t350;

    // 0x1407bae54: mov rcx, rax
    rcx = v7123;

    // 0x1407bae61: add rax, rcx
    rax = t351;

    // 0x1407bae64: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5137;

    // 0x1407bae68: add rdx, rdi
    rdx = t352;

    // 0x1407bae75: add rcx, rdx
    rcx = t353;

    // 0x1407bae78: imul rax, r9
    rax = t354;

    // 0x1407bae7c: add rcx, rax
    rcx = t355;

    // 0x1407bae87: mov rdx, r8
    rdx = v7052;

    // 0x1407bae8a: or rdx, rsi
    rdx = t356;

    // 0x1407bae97: imul rax, rdx
    rax = t357;

    // 0x1407baea5: imul rdx, rcx
    rdx = t358;

    // 0x1407baeb3: add rcx, rdx
    rcx = t359;

    // 0x1407baeb6: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7209;

    // 0x1407baebb: sub rdx, rcx
    rdx = t360;

    // 0x1407baebe: mov r8, rdx
    r8 = v7221;

    // 0x1407baecb: add rdx, r8
    rdx = t361;

    // 0x1407baece: imul rdx, r9
    rdx = t362;

    // 0x1407baed2: sub r8, rdx
    r8 = t363;

    // 0x1407baedf: add rsi, r8
    rsi = t364;

    // 0x1407baee2: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7255;

    // 0x1407baee7: add rax, rdi
    rax = t365;

    // 0x1407baeea: add rax, rcx
    rax = t366;

    // 0x1407baeed: add rax, rdx
    rax = t367;

    // 0x1407baef0: add rax, rsi
    rax = t368;

    // 0x1407baefd: add rcx, rax
    rcx = t369;

    // 0x1407baf00: add rcx, r15
    rcx = t370;

    // 0x1407baf0a: pop rbp
    rbp = v2057;

    // 0x14040e288: mov rsp, r12
    rsp = v6731;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6746;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6759;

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
    r9 = v6785;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6113;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6809;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6822;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6962;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002605e: mov rax, rcx
    rax = v7343;

    // 0x140026061: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14002606b: mov r10, rdx
    r10 = v7399;

    // 0x14002606e: imul r10, r9
    r10 = t371;

    // 0x140026072: mov r11, r10
    r11 = v7459;

    // 0x140026075: shr r11, 0x20
    r11 = t372;

    // 0x140026079: mov rcx, r10
    rcx = v7459;

    // 0x14002607c: shr rcx, 0x3c
    rcx = t373;

    // 0x140026080: shr r11, cl
    r11 = t374;

    // 0x140026083: xor r11, r10
    r11 = t375;

    // 0x140026086: imul r11, r9
    r11 = t376;

    // 0x14002608a: xor r11, rdx
    r11 = t377;

    // 0x14002608d: shl r8, 4
    r8 = t378;

    // 0x140026091: or r8, rax
    r8 = t379;

    // 0x140026094: mov bl, byte ptr [r8 + 8]
    rbx = t380;

    // 0x140026098: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400260ab: imul rax, r11
    rax = t381;

    // 0x1400260b9: xor rcx, rdx
    rcx = t382;

    // 0x1400260bc: xor rcx, rax
    rcx = t383;

    // 0x1400260c9: imul rax, r11
    rax = t384;

    // 0x1400260d4: sub rdx, rax
    rdx = t385;

    // 0x1400260d7: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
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
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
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
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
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
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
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
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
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
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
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
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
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
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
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
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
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
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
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

    // 0x1403e09e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413b2eba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413b2ecb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407ba111: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407ba124: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1407ba130: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x1407ba14b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2caf37cd79ea5fc1;

    // 0x1407ba151: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2837;

    // 0x1407ba161: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2caf37cd79ea5fc2;

    // 0x1407ba16a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1407ba1a2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x29;
    *(uint8_t*)0x7fff001fed3e = 0x57;
    *(uint8_t*)0x7fff001fed3d = 0xf0;
    *(uint8_t*)0x7fff001fed3c = 0xd8;
    *(uint8_t*)0x7fff001fed3b = 0x41;
    *(uint8_t*)0x7fff001fed3a = 0xfb;
    *(uint8_t*)0x7fff001fed39 = 0xf8;
    *(uint64_t*)0x7fff001fed38 = v2927;

    // 0x1407ba1b5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c876852795f9a3;

    // 0x1407ba1bb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2963;

    // 0x1407ba1cc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c876852795f9a4;

    // 0x1407ba267: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x2;
    *(uint8_t*)0x7fff001fed41 = 0x60;
    *(uint64_t*)0x7fff001fed40 = v3136;

    // 0x1407ba2a5: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xd6;
    *(uint8_t*)0x7fff001fed4e = 0xa8;
    *(uint8_t*)0x7fff001fed4d = 0x8f;
    *(uint8_t*)0x7fff001fed4c = 0x26;
    *(uint8_t*)0x7fff001fed4b = 0xbe;
    *(uint8_t*)0x7fff001fed4a = 0x23;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v3217;

    // 0x1407ba2bf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t470;
    *(uint8_t*)0x7fff001fee1e = t471;
    *(uint8_t*)0x7fff001fee1d = t472;
    *(uint8_t*)0x7fff001fee1c = t473;
    *(uint8_t*)0x7fff001fee1b = t474;
    *(uint8_t*)0x7fff001fee1a = t475;
    *(uint8_t*)0x7fff001fee19 = t476;
    *(uint64_t*)0x7fff001fee18 = v3248;

    // 0x1407ba2d4: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t477;
    *(uint8_t*)0x7fff001fedee = t478;
    *(uint8_t*)0x7fff001feded = t479;
    *(uint8_t*)0x7fff001fedec = t480;
    *(uint8_t*)0x7fff001fedeb = t481;
    *(uint8_t*)0x7fff001fedea = t482;
    *(uint8_t*)0x7fff001fede9 = t483;
    *(uint64_t*)0x7fff001fede8 = v3094;

    // 0x1407ba30a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t484;
    *(uint8_t*)0x7fff001fedf6 = t485;
    *(uint8_t*)0x7fff001fedf5 = t486;
    *(uint8_t*)0x7fff001fedf4 = t487;
    *(uint8_t*)0x7fff001fedf3 = t488;
    *(uint8_t*)0x7fff001fedf2 = t489;
    *(uint8_t*)0x7fff001fedf1 = t490;
    *(uint64_t*)0x7fff001fedf0 = v3346;

    // 0x1407ba350: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t491;
    *(uint8_t*)0x7fff001fedfe = t492;
    *(uint8_t*)0x7fff001fedfd = t493;
    *(uint8_t*)0x7fff001fedfc = t494;
    *(uint8_t*)0x7fff001fedfb = t495;
    *(uint8_t*)0x7fff001fedfa = t496;
    *(uint8_t*)0x7fff001fedf9 = t497;
    *(uint64_t*)0x7fff001fedf8 = v3433;

    // 0x1407ba3a0: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1407ba3cf: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3453;

    // 0x1407ba454: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5366481a6a20334f;

    // 0x1407ba467: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3761;

    // 0x1407ba471: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3781;

    // 0x1407ba47c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3796;

    // 0x1407ba48f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v3835;

    // 0x1407ba561: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v3867;

    // 0x1407ba59a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t512;
    *(uint8_t*)0x7fff001fed56 = t513;
    *(uint8_t*)0x7fff001fed55 = t514;
    *(uint8_t*)0x7fff001fed54 = t515;
    *(uint8_t*)0x7fff001fed53 = t516;
    *(uint8_t*)0x7fff001fed52 = t517;
    *(uint8_t*)0x7fff001fed51 = t518;
    *(uint64_t*)0x7fff001fed50 = v4125;

    // 0x1407ba5f2: cmp r15, rax
    *(bytes<0>*)<sym> = t519;

    // 0x1407ba5fd: and eax, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x1407ba610: cmp r14, rax
    *(bytes<0>*)<sym> = 0x786c3d983a18e0ed;

    // 0x1407ba613: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1407ba623: cmp r14, rax
    *(bytes<0>*)<sym> = 0x786c3d983a18e0ee;

    // 0x1407ba6e1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x1407ba6e7: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xe3;
    *(uint8_t*)0x7fff001fedb6 = 0x69;
    *(uint8_t*)0x7fff001fedb5 = 0x86;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0xbe;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xd5;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1407ba6ed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4508;

    // 0x1407ba70f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t521;
    *(uint8_t*)0x7fff001fed86 = t522;
    *(uint8_t*)0x7fff001fed85 = t523;
    *(uint8_t*)0x7fff001fed84 = t524;
    *(uint8_t*)0x7fff001fed83 = t525;
    *(uint8_t*)0x7fff001fed82 = t526;
    *(uint8_t*)0x7fff001fed81 = t527;
    *(uint64_t*)0x7fff001fed80 = v4548;

    // 0x1407ba729: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t528;
    *(uint8_t*)0x7fff001fedce = t529;
    *(uint8_t*)0x7fff001fedcd = t530;
    *(uint8_t*)0x7fff001fedcc = t531;
    *(uint8_t*)0x7fff001fedcb = t532;
    *(uint8_t*)0x7fff001fedca = t533;
    *(uint8_t*)0x7fff001fedc9 = t534;
    *(uint64_t*)0x7fff001fedc8 = v4297;

    // 0x1407ba75f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t535;
    *(uint8_t*)0x7fff001fed8e = t536;
    *(uint8_t*)0x7fff001fed8d = t537;
    *(uint8_t*)0x7fff001fed8c = t538;
    *(uint8_t*)0x7fff001fed8b = t539;
    *(uint8_t*)0x7fff001fed8a = t540;
    *(uint8_t*)0x7fff001fed89 = t541;
    *(uint64_t*)0x7fff001fed88 = v4648;

    // 0x1407ba76e: movzx eax, sil
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x1407ba772: and ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1407ba777: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t545;
    *(uint8_t*)0x7fff001fed6e = t546;
    *(uint8_t*)0x7fff001fed6d = t547;
    *(uint8_t*)0x7fff001fed6c = t548;
    *(uint8_t*)0x7fff001fed6b = t549;
    *(uint8_t*)0x7fff001fed6a = t550;
    *(uint8_t*)0x7fff001fed69 = t551;
    *(uint64_t*)0x7fff001fed68 = v4675;

    // 0x1407ba7ad: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t552;
    *(uint8_t*)0x7fff001fed66 = t553;
    *(uint8_t*)0x7fff001fed65 = t554;
    *(uint8_t*)0x7fff001fed64 = t555;
    *(uint8_t*)0x7fff001fed63 = t556;
    *(uint8_t*)0x7fff001fed62 = t557;
    *(uint8_t*)0x7fff001fed61 = t558;
    *(uint64_t*)0x7fff001fed60 = v4746;

    // 0x1407ba7bb: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t559;
    *(uint8_t*)0x7fff001fed76 = t560;
    *(uint8_t*)0x7fff001fed75 = t561;
    *(uint8_t*)0x7fff001fed74 = t562;
    *(uint8_t*)0x7fff001fed73 = t563;
    *(uint8_t*)0x7fff001fed72 = t564;
    *(uint8_t*)0x7fff001fed71 = t565;
    *(uint64_t*)0x7fff001fed70 = v4256;

    // 0x1407ba804: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4841;

    // 0x1407ba811: and eax, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1407ba816: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v4877;

    // 0x1407ba84a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t574;
    *(uint8_t*)0x7fff001fedee = t575;
    *(uint8_t*)0x7fff001feded = t576;
    *(uint8_t*)0x7fff001fedec = t577;
    *(uint8_t*)0x7fff001fedeb = t578;
    *(uint8_t*)0x7fff001fedea = t579;
    *(uint8_t*)0x7fff001fede9 = t580;
    *(uint64_t*)0x7fff001fede8 = v4948;

    // 0x1407ba8d2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x7e;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0x48;
    *(uint8_t*)0x7fff001fedfc = 0x4a;
    *(uint8_t*)0x7fff001fedfb = 0x33;
    *(uint8_t*)0x7fff001fedfa = 0x6e;
    *(uint8_t*)0x7fff001fedf9 = 0x4f;
    *(uint64_t*)0x7fff001fedf8 = v5124;

    // 0x1407ba8d9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t581;
    *(uint8_t*)0x7fff001fedf6 = t582;
    *(uint8_t*)0x7fff001fedf5 = t583;
    *(uint8_t*)0x7fff001fedf4 = t584;
    *(uint8_t*)0x7fff001fedf3 = t585;
    *(uint8_t*)0x7fff001fedf2 = t586;
    *(uint8_t*)0x7fff001fedf1 = t587;
    *(uint64_t*)0x7fff001fedf0 = v5137;

    // 0x1407ba904: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t588;
    *(uint8_t*)0x7fff001fed7e = t589;
    *(uint8_t*)0x7fff001fed7d = t590;
    *(uint8_t*)0x7fff001fed7c = t591;
    *(uint8_t*)0x7fff001fed7b = t592;
    *(uint8_t*)0x7fff001fed7a = t593;
    *(uint8_t*)0x7fff001fed79 = t594;
    *(uint64_t*)0x7fff001fed78 = v5204;

    // 0x1407ba91d: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t595;
    *(uint8_t*)0x7fff001fed96 = t596;
    *(uint8_t*)0x7fff001fed95 = t597;
    *(uint8_t*)0x7fff001fed94 = t598;
    *(uint8_t*)0x7fff001fed93 = t599;
    *(uint8_t*)0x7fff001fed92 = t600;
    *(uint8_t*)0x7fff001fed91 = t601;
    *(uint64_t*)0x7fff001fed90 = v5223;

    // 0x1407ba95b: and r8d, 0x10f43f1
    *(bytes<0>*)<sym> = t602;

    // 0x1407ba962: cmp rdx, rsi
    *(bytes<0>*)<sym> = t603;

    // 0x1407ba965: adc edi, 0
    *(bytes<0>*)<sym> = t604;

    // 0x1407ba96b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t605;

    // 0x1407ba96e: sbb edi, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x1407ba971: add edi, 0x1087a1f8
    *(bytes<0>*)<sym> = t607;

    // 0x1407ba9ac: mov edx, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x1407ba9af: and edx, eax
    *(bytes<0>*)<sym> = t609;

    // 0x1407ba9b1: mov ecx, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x1407ba9b4: or ecx, 0xf
    *(bytes<0>*)<sym> = t610;

    // 0x1407ba9b7: lea esi, [r12 + 0xf]
    *(bytes<0>*)<sym> = t611;

    // 0x1407ba9bc: and esi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1407ba9be: neg ecx
    *(bytes<0>*)<sym> = t613;

    // 0x1407ba9c0: add ecx, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x1407ba9c3: add ecx, 0xf
    *(bytes<0>*)<sym> = t615;

    // 0x1407ba9c6: and ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1407ba9ca: cmp edx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x1407ba9d1: cmp ecx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x1407ba9d6: mov r8d, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x1407ba9d9: sub r8d, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1407ba9e6: mov r9d, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x1407ba9e9: shr r9d, 0x15
    *(bytes<0>*)<sym> = t621;

    // 0x1407ba9ed: add ebx, r9d
    *(bytes<0>*)<sym> = t622;

    // 0x1407ba9f2: cmp r9d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x1407ba9fb: cmp r8d, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x1407baa08: add r9d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1407baa0f: mov r9d, r8d
    *(bytes<0>*)<sym> = t626;

    // 0x1407baa12: and r9d, edx
    *(bytes<0>*)<sym> = t627;

    // 0x1407baa18: or r10d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x1407baa1b: mov r15d, esi
    *(bytes<0>*)<sym> = t629;

    // 0x1407baa1e: sub r15d, r10d
    *(bytes<0>*)<sym> = t630;

    // 0x1407baa41: test r9d, r9d
    *(bytes<0>*)<sym> = v5631;

    // 0x1407baa4a: cmp r15d, esi
    *(bytes<0>*)<sym> = t631;

    // 0x1407baa52: movzx edx, bl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x1407baa89: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t634;
    *(uint8_t*)0x7fff001fed9e = t635;
    *(uint8_t*)0x7fff001fed9d = t636;
    *(uint8_t*)0x7fff001fed9c = t637;
    *(uint8_t*)0x7fff001fed9b = t638;
    *(uint8_t*)0x7fff001fed9a = t639;
    *(uint8_t*)0x7fff001fed99 = t640;
    *(uint64_t*)0x7fff001fed98 = v5818;

    // 0x1407baab1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t641;
    *(uint8_t*)0x7fff001fede6 = t642;
    *(uint8_t*)0x7fff001fede5 = t643;
    *(uint8_t*)0x7fff001fede4 = t644;
    *(uint8_t*)0x7fff001fede3 = t645;
    *(uint8_t*)0x7fff001fede2 = t646;
    *(uint8_t*)0x7fff001fede1 = t647;
    *(uint64_t*)0x7fff001fede0 = v5853;

    // 0x1407baaed: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v5939;

    // 0x1407bab31: movzx r8d, cl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1407bab7d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6091;

    // 0x1407babac: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t657;
    *(uint8_t*)0x7fff001fedae = t658;
    *(uint8_t*)0x7fff001fedad = t659;
    *(uint8_t*)0x7fff001fedac = t660;
    *(uint8_t*)0x7fff001fedab = t661;
    *(uint8_t*)0x7fff001fedaa = t662;
    *(uint8_t*)0x7fff001feda9 = t663;
    *(uint64_t*)0x7fff001feda8 = v6160;

    // 0x1407babc0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t664;
    *(uint8_t*)0x7fff001fedce = t665;
    *(uint8_t*)0x7fff001fedcd = t666;
    *(uint8_t*)0x7fff001fedcc = t667;
    *(uint8_t*)0x7fff001fedcb = t668;
    *(uint8_t*)0x7fff001fedca = t669;
    *(uint8_t*)0x7fff001fedc9 = t670;
    *(uint64_t*)0x7fff001fedc8 = v6193;

    // 0x1407babe0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t671;
    *(uint8_t*)0x7fff001fee0e = t672;
    *(uint8_t*)0x7fff001fee0d = t673;
    *(uint8_t*)0x7fff001fee0c = t674;
    *(uint8_t*)0x7fff001fee0b = t675;
    *(uint8_t*)0x7fff001fee0a = t676;
    *(uint8_t*)0x7fff001fee09 = t677;
    *(uint64_t*)0x7fff001fee08 = v6233;

    // 0x1407babe7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t678;
    *(uint8_t*)0x7fff001fee16 = t679;
    *(uint8_t*)0x7fff001fee15 = t680;
    *(uint8_t*)0x7fff001fee14 = t681;
    *(uint8_t*)0x7fff001fee13 = t682;
    *(uint8_t*)0x7fff001fee12 = t683;
    *(uint8_t*)0x7fff001fee11 = t684;
    *(uint64_t*)0x7fff001fee10 = v6248;

    // 0x1407babf2: mov edx, edi
    *(bytes<0>*)<sym> = t685;

    // 0x1407babf9: and edx, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x1407bac01: mov eax, edi
    *(bytes<0>*)<sym> = t685;

    // 0x1407bac03: and eax, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x1407bac06: add eax, eax
    *(bytes<0>*)<sym> = t688;

    // 0x1407bac08: add r8d, edi
    *(bytes<0>*)<sym> = t689;

    // 0x1407bac0b: and r8d, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x1407bac0e: neg eax
    *(bytes<0>*)<sym> = t691;

    // 0x1407bac10: add eax, edi
    *(bytes<0>*)<sym> = t692;

    // 0x1407bac12: add eax, 0x87bc7
    *(bytes<0>*)<sym> = t693;

    // 0x1407bac17: and eax, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1407bac20: mov r15d, r10d
    *(bytes<0>*)<sym> = t695;

    // 0x1407bac23: and r15d, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x1407bac2d: and ecx, 0x1004ac
    *(bytes<0>*)<sym> = t697;

    // 0x1407bac35: cmp eax, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x1407bac3b: cmp r8d, edx
    *(bytes<0>*)<sym> = t699;

    // 0x1407bac3e: adc r10d, 0x80256
    *(bytes<0>*)<sym> = t700;

    // 0x1407bac48: sub edx, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x1407bac4a: sub edx, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x1407bac5a: and esi, edx
    *(bytes<0>*)<sym> = t703;

    // 0x1407bac63: mov r8d, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x1407bac66: and r8d, edx
    *(bytes<0>*)<sym> = t705;

    // 0x1407bac69: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = t706;
    *(uint8_t*)0x7fff001fedda = t707;
    *(uint8_t*)0x7fff001fedd9 = t708;
    *(uint32_t*)0x7fff001fedd8 = v6485;

    // 0x1407bac74: and r8d, 0x1a0028
    *(bytes<0>*)<sym> = t709;

    // 0x1407bac7b: and r10d, edx
    *(bytes<0>*)<sym> = t710;

    // 0x1407bac81: cmp esi, r10d
    *(bytes<0>*)<sym> = t711;

    // 0x1407bac9d: mov qword ptr [r12 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6544;

    // 0x1407baca1: or ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1407baca3: neg ecx
    *(bytes<0>*)<sym> = t713;

    // 0x1407baca7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t714;

    // 0x1407bacb0: mov ecx, edx
    *(bytes<0>*)<sym> = t715;

    // 0x1407bacb2: and ecx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x1407bacb4: or ecx, r13d
    *(bytes<0>*)<sym> = t717;

    // 0x1407bacb7: cmp r10d, r15d
    *(bytes<0>*)<sym> = t718;

    // 0x1407bacba: adc r9d, 0xd0014
    *(bytes<0>*)<sym> = t719;

    // 0x1407bacd1: sub esi, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x1407bacd4: sub esi, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x1407bace5: and r15d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1407bace8: and r9d, esi
    *(bytes<0>*)<sym> = t723;

    // 0x1407bacef: xor edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t724;

    // 0x1407bacf2: cmp dword ptr [rbp - 0x58], r9d
    *(bytes<0>*)<sym> = t725;

    // 0x1407bacfd: cmp r15d, r9d
    *(bytes<0>*)<sym> = t726;

    // 0x1407bad0b: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t727;
    *(uint8_t*)0x7fff001fee46 = t728;
    *(uint8_t*)0x7fff001fee45 = t729;
    *(uint8_t*)0x7fff001fee44 = t730;
    *(uint8_t*)0x7fff001fee43 = t731;
    *(uint8_t*)0x7fff001fee42 = t732;
    *(uint8_t*)0x7fff001fee41 = t733;
    *(uint64_t*)0x7fff001fee40 = v6733;

    // 0x1407bad16: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t734;
    *(uint8_t*)0x7fff001fee4e = t735;
    *(uint8_t*)0x7fff001fee4d = t736;
    *(uint8_t*)0x7fff001fee4c = t737;
    *(uint8_t*)0x7fff001fee4b = t738;
    *(uint8_t*)0x7fff001fee4a = t739;
    *(uint8_t*)0x7fff001fee49 = t740;
    *(uint64_t*)0x7fff001fee48 = v6746;

    // 0x1407bad1f: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t741;
    *(uint8_t*)0x7fff001fee76 = t742;
    *(uint8_t*)0x7fff001fee75 = t743;
    *(uint8_t*)0x7fff001fee74 = t744;
    *(uint8_t*)0x7fff001fee73 = t745;
    *(uint8_t*)0x7fff001fee72 = t746;
    *(uint8_t*)0x7fff001fee71 = t747;
    *(uint64_t*)0x7fff001fee70 = v6759;

    // 0x1407bad28: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t748;
    *(uint8_t*)0x7fff001feeee = t749;
    *(uint8_t*)0x7fff001feeed = t750;
    *(uint8_t*)0x7fff001feeec = t751;
    *(uint8_t*)0x7fff001feeeb = t752;
    *(uint8_t*)0x7fff001feeea = t753;
    *(uint8_t*)0x7fff001feee9 = t754;
    *(uint64_t*)0x7fff001feee8 = v6772;

    // 0x1407bad37: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t755;
    *(uint8_t*)0x7fff001fef2e = t756;
    *(uint8_t*)0x7fff001fef2d = t757;
    *(uint8_t*)0x7fff001fef2c = t758;
    *(uint8_t*)0x7fff001fef2b = t759;
    *(uint8_t*)0x7fff001fef2a = t760;
    *(uint8_t*)0x7fff001fef29 = t761;
    *(uint64_t*)0x7fff001fef28 = v6785;

    // 0x1407bad3f: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t762;
    *(uint8_t*)0x7fff001fef46 = t763;
    *(uint8_t*)0x7fff001fef45 = t764;
    *(uint8_t*)0x7fff001fef44 = t765;
    *(uint8_t*)0x7fff001fef43 = t766;
    *(uint8_t*)0x7fff001fef42 = t767;
    *(uint8_t*)0x7fff001fef41 = t768;
    *(uint64_t*)0x7fff001fef40 = v6113;

    // 0x1407bad4e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t769;
    *(uint8_t*)0x7fff001fef66 = t770;
    *(uint8_t*)0x7fff001fef65 = t771;
    *(uint8_t*)0x7fff001fef64 = t772;
    *(uint8_t*)0x7fff001fef63 = t773;
    *(uint8_t*)0x7fff001fef62 = t774;
    *(uint8_t*)0x7fff001fef61 = t775;
    *(uint64_t*)0x7fff001fef60 = v6809;

    // 0x1407bad5a: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t776;
    *(uint8_t*)0x7fff001fef9e = t777;
    *(uint8_t*)0x7fff001fef9d = t778;
    *(uint8_t*)0x7fff001fef9c = t779;
    *(uint8_t*)0x7fff001fef9b = t780;
    *(uint8_t*)0x7fff001fef9a = t781;
    *(uint8_t*)0x7fff001fef99 = t782;
    *(uint64_t*)0x7fff001fef98 = v6822;

    // 0x1407bad6b: or ecx, r8d
    *(bytes<0>*)<sym> = t783;

    // 0x1407bad6e: neg ecx
    *(bytes<0>*)<sym> = t784;

    // 0x1407bad70: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t785;

    // 0x1407bad82: movzx ecx, cl
    *(bytes<0>*)<sym> = t786;
    *(bytes<0>*)<sym> = t787;

    // 0x1407badb2: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t788;
    *(uint8_t*)0x7fff001fefb6 = t789;
    *(uint8_t*)0x7fff001fefb5 = t790;
    *(uint8_t*)0x7fff001fefb4 = t791;
    *(uint8_t*)0x7fff001fefb3 = t792;
    *(uint8_t*)0x7fff001fefb2 = t793;
    *(uint8_t*)0x7fff001fefb1 = t794;
    *(uint64_t*)0x7fff001fefb0 = v6962;

    // 0x1407bae37: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t795;
    *(uint8_t*)0x7fff001fefde = t796;
    *(uint8_t*)0x7fff001fefdd = t797;
    *(uint8_t*)0x7fff001fefdc = t798;
    *(uint8_t*)0x7fff001fefdb = t799;
    *(uint8_t*)0x7fff001fefda = t800;
    *(uint8_t*)0x7fff001fefd9 = t801;
    *(uint64_t*)0x7fff001fefd8 = v7092;

    // 0x1407bae7f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t802;
    *(uint8_t*)0x7fff001fefe6 = t803;
    *(uint8_t*)0x7fff001fefe5 = t804;
    *(uint8_t*)0x7fff001fefe4 = t805;
    *(uint8_t*)0x7fff001fefe3 = t806;
    *(uint8_t*)0x7fff001fefe2 = t807;
    *(uint8_t*)0x7fff001fefe1 = t808;
    *(uint64_t*)0x7fff001fefe0 = v7167;

    // 0x14040e28b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14040e290;

    // 0x14040e298: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14040e29c;

    // 0x140026058: push rsi
    *(uint8_t*)0x7fff001feff7 = t809;
    *(uint8_t*)0x7fff001feff6 = t810;
    *(uint8_t*)0x7fff001feff5 = t811;
    *(uint8_t*)0x7fff001feff4 = t812;
    *(uint8_t*)0x7fff001feff3 = t813;
    *(uint8_t*)0x7fff001feff2 = t814;
    *(uint8_t*)0x7fff001feff1 = t815;
    *(uint64_t*)0x7fff001feff0 = v7363;

    // 0x140026059: push rbx
    *(uint8_t*)0x7fff001fefef = t816;
    *(uint8_t*)0x7fff001fefee = t817;
    *(uint8_t*)0x7fff001fefed = t818;
    *(uint8_t*)0x7fff001fefec = t819;
    *(uint8_t*)0x7fff001fefeb = t820;
    *(uint8_t*)0x7fff001fefea = t821;
    *(uint8_t*)0x7fff001fefe9 = t822;
    *(uint64_t*)0x7fff001fefe8 = v7393;

    // 0x1400260d7: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x1400260d9;

    // 0x947a39c722b297a8: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t823;
    *(uint8_t*)0x12374a9026c41af0 = t823;

    // 0x947a39c722b297aa: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t824;
    *(uint8_t*)0x12374a9026c41af0 = t824;

    // 0x947a39c722b297ac: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t825;
    *(uint8_t*)0x12374a9026c41af0 = t825;

    // 0x947a39c722b297ae: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t826;
    *(uint8_t*)0x12374a9026c41af0 = t826;

    // 0x947a39c722b297b0: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t827;
    *(uint8_t*)0x12374a9026c41af0 = t827;

    // 0x947a39c722b297b2: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t828;
    *(uint8_t*)0x12374a9026c41af0 = t828;

    // 0x947a39c722b297b4: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t829;
    *(uint8_t*)0x12374a9026c41af0 = t829;

    // 0x947a39c722b297b6: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t830;
    *(uint8_t*)0x12374a9026c41af0 = t830;

    // 0x947a39c722b297b8: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t831;
    *(uint8_t*)0x12374a9026c41af0 = t831;

    // 0x947a39c722b297ba: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t832;
    *(uint8_t*)0x12374a9026c41af0 = t832;

    // 0x947a39c722b297bc: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t833;
    *(uint8_t*)0x12374a9026c41af0 = t833;

    // 0x947a39c722b297be: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t834;
    *(uint8_t*)0x12374a9026c41af0 = t834;

    // 0x947a39c722b297c0: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t835;
    *(uint8_t*)0x12374a9026c41af0 = t835;

    // 0x947a39c722b297c2: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t836;
    *(uint8_t*)0x12374a9026c41af0 = t836;

    // 0x947a39c722b297c4: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t837;
    *(uint8_t*)0x12374a9026c41af0 = t837;

    // 0x947a39c722b297c6: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t838;
    *(uint8_t*)0x12374a9026c41af0 = t838;

    // 0x947a39c722b297c8: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t839;
    *(uint8_t*)0x12374a9026c41af0 = t839;

    // 0x947a39c722b297ca: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t840;
    *(uint8_t*)0x12374a9026c41af0 = t840;

    // 0x947a39c722b297cc: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t841;
    *(uint8_t*)0x12374a9026c41af0 = t841;

    // 0x947a39c722b297ce: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t842;
    *(uint8_t*)0x12374a9026c41af0 = t842;

    // 0x947a39c722b297d0: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t843;
    *(uint8_t*)0x12374a9026c41af0 = t843;

    // 0x947a39c722b297d2: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t844;
    *(uint8_t*)0x12374a9026c41af0 = t844;

    // 0x947a39c722b297d4: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t845;
    *(uint8_t*)0x12374a9026c41af0 = t845;

    // 0x947a39c722b297d6: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t846;
    *(uint8_t*)0x12374a9026c41af0 = t846;

    // 0x947a39c722b297d8: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t847;
    *(uint8_t*)0x12374a9026c41af0 = t847;

    // 0x947a39c722b297da: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t848;
    *(uint8_t*)0x12374a9026c41af0 = t848;

    // 0x947a39c722b297dc: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t849;
    *(uint8_t*)0x12374a9026c41af0 = t849;

    // 0x947a39c722b297de: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t850;
    *(uint8_t*)0x12374a9026c41af0 = t850;

    // 0x947a39c722b297e0: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t851;
    *(uint8_t*)0x12374a9026c41af0 = t851;

    // 0x947a39c722b297e2: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t852;
    *(uint8_t*)0x12374a9026c41af0 = t852;

    // 0x947a39c722b297e4: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t853;
    *(uint8_t*)0x12374a9026c41af0 = t853;

    // 0x947a39c722b297e6: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t854;
    *(uint8_t*)0x12374a9026c41af0 = t854;

    // 0x947a39c722b297e8: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t855;
    *(uint8_t*)0x12374a9026c41af0 = t855;

    // 0x947a39c722b297ea: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t856;
    *(uint8_t*)0x12374a9026c41af0 = t856;

    // 0x947a39c722b297ec: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t857;
    *(uint8_t*)0x12374a9026c41af0 = t857;

    // 0x947a39c722b297ee: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t858;
    *(uint8_t*)0x12374a9026c41af0 = t858;

    // 0x947a39c722b297f0: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t859;
    *(uint8_t*)0x12374a9026c41af0 = t859;

    // 0x947a39c722b297f2: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t860;
    *(uint8_t*)0x12374a9026c41af0 = t860;

    // 0x947a39c722b297f4: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t861;
    *(uint8_t*)0x12374a9026c41af0 = t861;

    // 0x947a39c722b297f6: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t862;
    *(uint8_t*)0x12374a9026c41af0 = t862;

    // 0x947a39c722b297f8: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t863;
    *(uint8_t*)0x12374a9026c41af0 = t863;

    // 0x947a39c722b297fa: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t864;
    *(uint8_t*)0x12374a9026c41af0 = t864;

    // 0x947a39c722b297fc: add byte ptr [rax], al
    *(uint8_t*)0x12374a9026c41af0 = t865;
    *(uint8_t*)0x12374a9026c41af0 = t865;
```
