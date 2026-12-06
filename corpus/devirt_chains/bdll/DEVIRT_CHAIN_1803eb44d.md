# Devirtualized pseudocode — chain bdll_1803eb44d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb44d` |
| seed | `0xb21d50cd13a48dbd` |
| insns_emulated | `3676` |
| expected_insns | `961` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808b06` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 6407 |
| stmts after lifting | 2266 |
| constant-only writes before fold | 995 |
| constant-only writes after fold  | 995 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808b08
```

## CSE common sub-expressions

```
    t1 = (v2835 & v2833)
    t2 = (v2844 * v2792)
    t3 = (v2805 + v2846)
    t4 = (v2850 & v2833)
    t5 = (v2805 >> 0x24)
    t6 = (v2866 >> 0x24)
    t7 = zext<?>(v2885)
    t8 = (v2886 << 0x24)
    t9 = (v2905 | v2852)
   t10 = (v3020 - v2912)
   t11 = -(v3223)
   t12 = (v3225 & v2833)
   t13 = -(v2868)
   t14 = zext<?>(v3265)
   t15 = zext<?>(v3274)
   t16 = (v3242 & v2833)
   t17 = zext<?>(v3298)
   t18 = (v3299 << 0x24)
   t19 = (v3307 | v3283)
   t20 = (v3323 ^ v3321)
   t21 = (v3325 * v3321)
   t22 = (v3336 >> 0x3c)
   t23 = (v3345 >> 0x20)
   t24 = (v3347 >> (zext<64>(extract<7:0>(v3338)) & 0x3f))
   t25 = (v3354 ^ v3332)
   t26 = (v3361 * v3321)
   t27 = (v3374 ^ v3372)
   t28 = (v3376 * v3372)
   t29 = (v3387 >> 0x3c)
   t30 = (v3396 >> 0x20)
   t31 = (v3398 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
   t32 = (v3405 ^ v3383)
   t33 = (v3412 * v3372)
   t34 = zext<?>(v3423)
   t35 = zext<?>(v3426)
   t36 = (v3419 ^ v3368)
   t37 = (v3441 ^ v3434)
   t38 = (v3450 + v3443)
   t39 = (v3460 & v3462)
   t40 = (v3452 >> 0x12)
   t41 = (v3479 & v3462)
   t42 = zext<?>(v3524)
   t43 = zext<?>(v3532)
   t44 = zext<?>(v3539)
   t45 = zext<?>(v3549)
   t46 = zext<?>(v3558)
   t47 = concat(extract<63:8>(v3520), (extract<7:0>(v3426) ^ 0x30))
   t48 = concat(extract<63:8>(v3520), ((extract<7:0>(v3426) ^ 0x30) + 0xc2))
   t49 = zext<?>(v3581)
   t50 = concat(extract<63:8>(v3582), (((extract<7:0>(v3426) ^ 0x30) + 0xc2) & 0x1f))
   t51 = concat(extract<63:8>(v3522), (extract<7:0>(v3426) ^ 0xc0))
   t52 = concat(extract<63:8>(v3522), ((extract<7:0>(v3426) ^ 0xc0) + 0x6c))
   t53 = zext<?>(v3606)
   t54 = concat(0x0, (extract<15:0>(v3606) + zext<?>(v3625)))
   t55 = zext<?>(v3639)
   t56 = zext<?>(v3642)
   t57 = zext<?>(v3650)
   t58 = concat(extract<63:8>(v3651), (extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)))
   t59 = zext<?>(v3666)
   t60 = zext<?>(v3669)
   t61 = concat(extract<63:8>(v3651), ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) | ((extract<7:0>(v3426) ^ 0xc0) + 0x6c)))
   t62 = concat(extract<63:8>(v3670), (extract<7:0>((v3658 + v3598)) - ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) | ((extract<7:0>(v3426) ^ 0xc0) + 0x6c))))
   t63 = concat(extract<63:8>(v3667), ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) & 0x1f))
   t64 = concat(extract<63:8>(v3679), (extract<7:0>((v3658 + v3598)) & 0x1f))
   t65 = concat(extract<63:8>(v3520), (((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5))
   t66 = concat(extract<63:8>(v3522), (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5))
   t67 = concat(extract<63:8>(v3520), ((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)))
   t68 = zext<?>(v3733)
   t69 = concat(extract<63:8>(v3734), (((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) | (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)))
   t70 = concat(extract<63:8>(v3520), ((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) + (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3745)))
   t71 = concat(extract<63:8>(v3670), ((extract<7:0>((v3658 + v3598)) - ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) | ((extract<7:0>(v3426) ^ 0xc0) + 0x6c))) & 0x1f))
   t72 = concat(extract<63:8>(v3520), (((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) + (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3745)) - ((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) | (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3768))))
   t73 = concat(extract<63:8>(v3520), ((((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) + (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3745)) - ((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) | (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3768))) << 0x5))
   t74 = concat(extract<63:8>(v3520), (((((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) + (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3745)) - ((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) | (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3768))) << 0x5) | ((extract<7:0>((v3658 + v3598)) - ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) | ((extract<7:0>(v3426) ^ 0xc0) + 0x6c))) & 0x1f)))
   t75 = zext<?>(v3796)
   t76 = zext<?>(v3804)
   t77 = zext<?>(v3823)
   t78 = (v3842 * v3824)
   t79 = zext<?>(v3981)
   t80 = zext<?>(v3984)
   t81 = zext<?>(v3992)
   t82 = zext<?>(v3995)
   t83 = (v4003 >> 0x19)
   t84 = zext<?>(v4023)
   t85 = zext<?>(v4026)
   t86 = zext<?>(v4042)
   t87 = zext<?>(v4051)
   t88 = (v4043 << 0x19)
   t89 = (v3996 | v4059)
   t90 = (v4073 >> 0x32)
   t91 = concat(extract<63:16>(v4075), (extract<15:0>(v4075) + zext<?>(v4084)))
   t92 = (v4098 & v4066)
   t93 = zext<?>(v4108)
   t94 = (v4109 << 0x32)
   t95 = (v4100 | v4111)
   t96 = concat(extract<63:8>(v4090), 0x1)
   t97 = concat(extract<63:8>(v3679), 0x1)
   t98 = (v4192 - v4118)
   t99 = (v4210 ^ v4208)
  t100 = (v4212 * v4208)
  t101 = (v4223 >> 0x3c)
  t102 = (v4232 >> 0x20)
  t103 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
  t104 = (v4241 ^ v4219)
  t105 = (v4257 ^ v4255)
  t106 = (v4259 * v4255)
  t107 = (v4270 >> 0x3c)
  t108 = (v4279 >> 0x20)
  t109 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
  t110 = (v4248 * v4208)
  t111 = (v4288 ^ v4266)
  t112 = (v4299 * v4255)
  t113 = (v4312 ^ v4310)
  t114 = (v4314 * v4310)
  t115 = (v4325 >> 0x3c)
  t116 = (v4334 >> 0x20)
  t117 = (v4336 >> (zext<64>(extract<7:0>(v4327)) & 0x3f))
  t118 = (v4343 ^ v4321)
  t119 = (v4350 * v4310)
  t120 = (v4357 ^ v4295)
  t121 = (v4368 ^ v4361)
  t122 = (v4392 ^ v4390)
  t123 = (v4394 * v4390)
  t124 = (v4405 >> 0x3c)
  t125 = (v4414 >> 0x20)
  t126 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
  t127 = (v4423 ^ v4401)
  t128 = (v4430 * v4390)
  t129 = (v4306 ^ v4295)
  t130 = (v4459 + v4441)
  t131 = (v4437 ^ v4295)
  t132 = (v4476 ^ v4469)
  t133 = concat(0x0, ((v4490 == 0) ? 0x1 : 0x0))
  t134 = (v4485 | v4377)
  t135 = concat(0x0, ((v4517 == 1) ? 0x1 : 0x0))
  t136 = (v3314 ^ v4521)
  t137 = (v4523 * v4521)
  t138 = (v4534 >> 0x3c)
  t139 = (v4543 >> 0x20)
  t140 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
  t141 = (v4552 ^ v4530)
  t142 = (v4559 * v4521)
  t143 = (v4566 ^ v4295)
  t144 = (v4577 ^ v4570)
  t145 = concat(0x0, ((v4584 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v4601)
  t147 = (v4624 ^ v4622)
  t148 = (v4626 * v4622)
  t149 = (v4637 >> 0x3c)
  t150 = (v4646 >> 0x20)
  t151 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
  t152 = (v4664 ^ v4662)
  t153 = (v4666 * v4662)
  t154 = (v4677 >> 0x3c)
  t155 = (v4686 >> 0x20)
  t156 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
  t157 = (v4655 ^ v4633)
  t158 = (v4702 * v4622)
  t159 = (v4695 ^ v4673)
  t160 = (v4713 * v4662)
  t161 = (v4720 ^ v4709)
  t162 = (v4731 ^ v4724)
  t163 = (v4742 ^ v4740)
  t164 = (v4744 * v4740)
  t165 = (v4755 >> 0x3c)
  t166 = (v4764 >> 0x20)
  t167 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
  t168 = (v4773 ^ v4751)
  t169 = (v4780 * v4740)
  t170 = (v4787 ^ v4709)
  t171 = (v4798 ^ v4791)
  t172 = (v4461 * v4609)
  t173 = (v4833 - v4807)
  t174 = (v4800 | v4733)
  t175 = concat(extract<63:8>(v4733), ((v4852 == 1) ? 0x1 : 0x0))
  t176 = (v4858 ^ v4856)
  t177 = (v4860 * v4856)
  t178 = (v4871 >> 0x3c)
  t179 = (v4880 >> 0x20)
  t180 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
  t181 = (v4889 ^ v4867)
  t182 = (v4896 * v4856)
  t183 = concat(0x0, (0x1 & ((v4852 == 1) ? 0x1 : 0x0)))
  t184 = (v4903 ^ v4709)
  t185 = concat(0x0, ((v4936 == 1) ? 0x1 : 0x0))
  t186 = (v3945 ^ v4944)
  t187 = (v4946 * v4944)
  t188 = (v4957 >> 0x3c)
  t189 = (v4966 >> 0x20)
  t190 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
  t191 = zext<?>(v4983)
  t192 = zext<?>(v4986)
  t193 = (v4975 ^ v4953)
  t194 = (v5005 * v4944)
  t195 = (v5012 ^ v4709)
  t196 = (v4843 + v4807)
  t197 = (v5042 - v5034)
  t198 = (v5052 + v5044)
  t199 = (v5054 * v4987)
  t200 = (v5062 + v5034)
  t201 = (v5272 - v5066)
  t202 = (v5463 - v5066)
  t203 = (v5470 - v5295)
  t204 = (v5528 + v5478)
  t205 = (v5689 + v5066)
  t206 = (v5723 - v5691)
  t207 = (v5691 + v3878)
  t208 = (v5733 + v5754)
  t209 = (v5921 - v5066)
  t210 = (v5928 - v5295)
  t211 = (v5944 - v5754)
  t212 = (v5960 + v5952)
  t213 = (v6008 * v6010)
  t214 = (v6018 | v4987)
  t215 = (v6061 | v4370)
  t216 = concat(0x0, ((v6068 == 0) ? 0x1 : 0x0))
  t217 = (v6072 | v4492)
  t218 = (v6074 | v6054)
  t219 = (v6092 * v6010)
  t220 = (v6105 * v6103)
  t221 = (v6107 + v6012)
  t222 = (v6099 * v6006)
  t223 = (v6123 * v6010)
  t224 = (v6146 >> 0x9)
  t225 = (v6125 + v6148)
  t226 = (v6166 + v6119)
  t227 = (v6103 * v6010)
  t228 = (v6182 + v6119)
  t229 = (v6111 + v6196)
  t230 = (v6188 - v6196)
  t231 = (v6230 * v6237)
  t232 = concat(extract<63:8>(v6010), 0x0)
  t233 = concat(extract<63:8>(v6010), 0x20)
  t234 = (v6290 | v6186)
  t235 = (v6186 + v6288)
  t236 = (v6301 - v6294)
  t237 = (v6319 * v6237)
  t238 = (v6327 & v6325)
  t239 = (v6309 & v6325)
  t240 = (v6288 >> 0x22)
  t241 = (v6292 >> 0x22)
  t242 = zext<?>(v6357)
  t243 = zext<?>(v6360)
  t244 = zext<?>(v6376)
  t245 = (v6311 & v6325)
  t246 = zext<?>(v6400)
  t247 = (v6401 << 0x22)
  t248 = (v6435 | v6385)
  t249 = (v6455 * v6272)
  t250 = (v6321 + v6442)
  t251 = (v6280 + v6487)
  t252 = (v6477 - v6487)
  t253 = (v6534 - v6536)
  t254 = concat(extract<63:8>(v6220), 0x20)
  t255 = (0x1 + v6609)
  t256 = (v6611 & v6613)
  t257 = zext<?>(v6632)
  t258 = (v6633 << 0x24)
  t259 = (v6641 | v6615)
  t260 = (v6655 * v6648)
  t261 = (v6663 * v6661)
  t262 = (v6609 + v6665)
  t263 = (v6678 * v6686)
  t264 = (v6665 - v6688)
  t265 = (v6700 + v6692)
  t266 = (v6671 + v6692)
  t267 = (v6054 * v6702)
  t268 = (v6710 - v6718)
  t269 = (v6730 + v6722)
  t270 = (v6740 + v6657)
  t271 = (v6750 - v6718)
  t272 = (v6742 + v6718)
  t273 = (v6752 - v6770)
  t274 = (v6760 + v6770)
  t275 = (v6813 * v3824)
  t276 = zext<?>(v6819)
  t277 = concat(extract<63:8>(v6820), 0x20)
  t278 = (v6831 - v6829)
  t279 = (v6863 * v6833)
  t280 = (v6829 + v6870)
  t281 = (v6906 - v6874)
  t282 = (v6442 - v6874)
  t283 = (v6931 - v6916)
  t284 = (v6951 * v6686)
  t285 = (v6957 + v6953)
  t286 = (v6953 - v6967)
  t287 = (v6979 + v6971)
  t288 = (v6981 * v6861)
  t289 = (v6971 - v6989)
  t290 = (v7012 + v7004)
  t291 = (v7004 - v7022)
  t292 = (v7034 + v7026)
  t293 = (v7058 + v7050)
  t294 = (v7074 | v6025)
  t295 = (v7095 | v7088)
  t296 = (v7104 * v7097)
  t297 = (v7106 + v6815)
  t298 = (v7131 - v7133)
  t299 = (v7168 + v7170)
  t300 = (v7170 + v6870)
  t301 = (v7188 - v7180)
  t302 = (v7172 + v6947)
  t303 = (v7190 - v6947)
  t304 = (v7255 * v3805)
  t305 = (v7257 + v7251)
  t306 = (v7261 * v6686)
  t307 = (v7245 + v7277)
  t308 = (v7269 - v7277)
  t309 = (v7289 * v7088)
  t310 = (v7297 + v7281)
  t311 = (v7320 * v7097)
  t312 = (v7326 + v7322)
  t313 = (v7351 + v4441)
  t314 = (v7353 * v6686)
  t315 = (v7367 + v7361)
  t316 = (v7371 - v7369)
  t317 = (v7361 + v7381)
  t318 = (v7393 - v7385)
  t319 = (v7403 + v7395)
  t320 = (v7405 * v4987)
  t321 = (v7385 + v7413)
  t322 = (v7425 - v7417)
  t323 = (v7381 + v7369)
  t324 = (v7439 + v7413)
  t325 = (v7455 + v7447)
  t326 = (v7457 + v7435)
  t327 = (v7531 * v7365)
  t328 = (v7533 + v3906)
  t329 = (v7050 - v7068)
  t330 = (v7553 + v7545)
  t331 = (v6967 + v7537)
  t332 = (v7567 + v6989)
  t333 = (v7575 + v7022)
  t334 = (v7591 + v7068)
  t335 = (v7615 + v7607)
  t336 = (v7617 + v5987)
  t337 = (v7835 * v7833)
  t338 = (v7841 >> 0x20)
  t339 = (v7850 >> 0x3c)
  t340 = zext<?>(v7861)
  t341 = (v7859 >> (zext<64>(extract<7:0>(v7852)) & 0x3f))
  t342 = (v7864 ^ v7837)
  t343 = (v7871 * v7833)
  t344 = (v7878 ^ v7831)
  t345 = (v7829 << 0x9)
  t346 = (v7889 | v7665)
  t347 = zext<?>(v7904)
  t348 = (v7843 >> (zext<64>(extract<7:0>(v7852)) & 0x3f))
  t349 = (v7837 ^ v7907)
  t350 = (v7914 * v7833)
  t351 = (v7921 ^ v7831)
  t352 = (v7932 * v7882)
  t353 = -(v7934)
  t354 = (v7950 * v7882)
  t355 = -(v7952)
  t356 = (v7968 * v7882)
  t357 = -(v7970)
  t358 = (v7986 * v7882)
  t359 = -(v7988)
  t360 = (v8004 * v7925)
  t361 = (v8010 ^ v7831)
  t362 = (v8012 ^ v8006)
  t363 = (v8026 * v7882)
  t364 = (v8032 - v8028)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2056)
  t380 = extract<55:48>(v2056)
  t381 = extract<47:40>(v2056)
  t382 = extract<39:32>(v2056)
  t383 = extract<31:24>(v2056)
  t384 = extract<23:16>(v2056)
  t385 = extract<15:8>(v2056)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2055)
  t401 = extract<55:48>(v2055)
  t402 = extract<47:40>(v2055)
  t403 = extract<39:32>(v2055)
  t404 = extract<31:24>(v2055)
  t405 = extract<23:16>(v2055)
  t406 = extract<15:8>(v2055)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2051)
  t415 = extract<55:48>(v2051)
  t416 = extract<47:40>(v2051)
  t417 = extract<39:32>(v2051)
  t418 = extract<31:24>(v2051)
  t419 = extract<23:16>(v2051)
  t420 = extract<15:8>(v2051)
  t421 = extract<63:56>(v2247)
  t422 = extract<55:48>(v2247)
  t423 = extract<47:40>(v2247)
  t424 = extract<39:32>(v2247)
  t425 = extract<31:24>(v2247)
  t426 = extract<23:16>(v2247)
  t427 = extract<15:8>(v2247)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2792)
  t450 = extract<55:48>(v2792)
  t451 = extract<47:40>(v2792)
  t452 = extract<39:32>(v2792)
  t453 = extract<31:24>(v2792)
  t454 = extract<23:16>(v2792)
  t455 = extract<15:8>(v2792)
  t456 = extract<63:56>(v2805)
  t457 = extract<55:48>(v2805)
  t458 = extract<47:40>(v2805)
  t459 = extract<39:32>(v2805)
  t460 = extract<31:24>(v2805)
  t461 = extract<23:16>(v2805)
  t462 = extract<15:8>(v2805)
  t463 = (v2852 - v2837)
  t464 = ((extract<31:0>(v2859) + extract<31:0>(v2870)) + zext<?>(v2879))
  t465 = extract<63:56>(v2870)
  t466 = extract<55:48>(v2870)
  t467 = extract<47:40>(v2870)
  t468 = extract<39:32>(v2870)
  t469 = extract<31:24>(v2870)
  t470 = extract<23:16>(v2870)
  t471 = extract<15:8>(v2870)
  t472 = extract<63:56>(v2868)
  t473 = extract<55:48>(v2868)
  t474 = extract<47:40>(v2868)
  t475 = extract<39:32>(v2868)
  t476 = extract<31:24>(v2868)
  t477 = extract<23:16>(v2868)
  t478 = extract<15:8>(v2868)
  t479 = (v3233 - 0x1)
  t480 = (0xffffffff + zext<?>(v3259))
  t481 = (v3265 - extract<31:0>(v2870))
  t482 = (v3283 - v3233)
  t483 = (v3274 + zext<?>(v3292))
  t484 = extract<31:0>(v3368)
  t485 = (v3423 ^ extract<31:0>(v3419))
  t486 = (v3426 ^ 0xeca98b21)
  t487 = extract<31:0>((0xffffffff81eb6bdb + v3525))
  t488 = (v3532 & 0xfffff)
  t489 = (v3524 + 0x81eb6bdb)
  t490 = (v3549 & 0xfffff)
  t491 = extract<31:0>(v3573)
  t492 = (v3532 >> 0x14)
  t493 = (v3558 - v3539)
  t494 = extract<31:0>(v3631)
  t495 = (v3639 >> 0x8)
  t496 = (v3642 & 0xf)
  t497 = extract<31:0>(v3658)
  t498 = extract<31:0>((v3658 + v3598))
  t499 = (((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) & 0x1f) - (((extract<7:0>(v3426) ^ 0x30) + 0xc2) & 0x1f))
  t500 = extract<31:0>(v3725)
  t501 = ((extract<7:0>((v3658 + v3598)) & 0x1f) - ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) & 0x1f))
  t502 = ((extract<7:0>((v3658 + v3598)) & 0x1f) - ((extract<7:0>((v3658 + v3598)) - ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) | ((extract<7:0>(v3426) ^ 0xc0) + 0x6c))) & 0x1f))
  t503 = (extract<31:0>(v3631) << 0x14)
  t504 = (v3796 | v3558)
  t505 = extract<63:56>(v3805)
  t506 = extract<55:48>(v3805)
  t507 = extract<47:40>(v3805)
  t508 = extract<39:32>(v3805)
  t509 = extract<31:24>(v3804)
  t510 = extract<23:16>(v3804)
  t511 = extract<15:8>(v3804)
  t512 = (v3804 >> (zext<32>((((((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) + (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3745)) - ((((((extract<7:0>(v3426) ^ 0x30) + 0xc2) >> 0x5) + zext<?>(v3719)) | (((extract<7:0>(v3426) ^ 0xc0) + 0x6c) >> 0x5)) + zext<?>(v3768))) << 0x5) | ((extract<7:0>((v3658 + v3598)) - ((extract<7:0>(v3650) + ((extract<7:0>(v3426) ^ 0x30) + 0xc2)) | ((extract<7:0>(v3426) ^ 0xc0) + 0x6c))) & 0x1f))) & 0x1f))
  t513 = extract<63:56>(v3824)
  t514 = extract<55:48>(v3824)
  t515 = extract<47:40>(v3824)
  t516 = extract<39:32>(v3824)
  t517 = extract<31:24>(v3823)
  t518 = extract<23:16>(v3823)
  t519 = extract<15:8>(v3823)
  t520 = extract<63:56>(v3859)
  t521 = extract<55:48>(v3859)
  t522 = extract<47:40>(v3859)
  t523 = extract<39:32>(v3859)
  t524 = extract<31:24>(v3859)
  t525 = extract<23:16>(v3859)
  t526 = extract<15:8>(v3859)
  t527 = extract<63:56>(v3893)
  t528 = extract<55:48>(v3893)
  t529 = extract<47:40>(v3893)
  t530 = extract<39:32>(v3893)
  t531 = extract<31:24>(v3893)
  t532 = extract<23:16>(v3893)
  t533 = extract<15:8>(v3893)
  t534 = extract<63:56>(v3919)
  t535 = extract<55:48>(v3919)
  t536 = extract<47:40>(v3919)
  t537 = extract<39:32>(v3919)
  t538 = extract<31:24>(v3919)
  t539 = extract<23:16>(v3919)
  t540 = extract<15:8>(v3919)
  t541 = extract<63:56>(v3932)
  t542 = extract<55:48>(v3932)
  t543 = extract<47:40>(v3932)
  t544 = extract<39:32>(v3932)
  t545 = extract<31:24>(v3932)
  t546 = extract<23:16>(v3932)
  t547 = extract<15:8>(v3932)
  t548 = extract<63:56>(v3947)
  t549 = extract<55:48>(v3947)
  t550 = extract<47:40>(v3947)
  t551 = extract<39:32>(v3947)
  t552 = extract<31:24>(v3947)
  t553 = extract<23:16>(v3947)
  t554 = extract<15:8>(v3947)
  t555 = extract<31:0>(v3891)
  t556 = (v3981 & 0x1ffffff)
  t557 = extract<31:0>((0x8 + v3891))
  t558 = (v3992 & 0x1ffffff)
  t559 = extract<63:56>(v3891)
  t560 = extract<55:48>(v3891)
  t561 = extract<47:40>(v3891)
  t562 = extract<39:32>(v3891)
  t563 = extract<31:24>(v3891)
  t564 = extract<23:16>(v3891)
  t565 = extract<15:8>(v3891)
  t566 = extract<31:0>(v4016)
  t567 = (v4023 & 0x1ffffff)
  t568 = (v3995 - v3984)
  t569 = (extract<31:0>(v4016) + zext<?>(v4036))
  t570 = (0x1ffffff & v4042)
  t571 = (v4051 - v4026)
  t572 = (extract<15:0>(v4075) + zext<?>(v4084))
  t573 = zext<?>(v4107)
  t574 = extract<63:56>(v4370)
  t575 = extract<55:48>(v4370)
  t576 = extract<47:40>(v4370)
  t577 = extract<39:32>(v4370)
  t578 = extract<31:24>(v4370)
  t579 = extract<23:16>(v4370)
  t580 = extract<15:8>(v4370)
  t581 = extract<63:56>(v4441)
  t582 = extract<55:48>(v4441)
  t583 = extract<47:40>(v4441)
  t584 = extract<39:32>(v4441)
  t585 = extract<31:24>(v4441)
  t586 = extract<23:16>(v4441)
  t587 = extract<15:8>(v4441)
  t588 = extract<63:56>(v4579)
  t589 = extract<55:48>(v4579)
  t590 = extract<47:40>(v4579)
  t591 = extract<39:32>(v4579)
  t592 = extract<31:24>(v4579)
  t593 = extract<23:16>(v4579)
  t594 = extract<15:8>(v4579)
  t595 = (extract<31:0>(v4599) & extract<31:0>(v4519))
  t596 = extract<63:56>(v4602)
  t597 = extract<55:48>(v4602)
  t598 = extract<47:40>(v4602)
  t599 = extract<39:32>(v4602)
  t600 = extract<31:24>(v4601)
  t601 = extract<23:16>(v4601)
  t602 = extract<15:8>(v4601)
  t603 = (v4914 - v4921)
  t604 = (0x1 & ((v4852 == 1) ? 0x1 : 0x0))
  t605 = zext<?>(v4982)
  t606 = (extract<31:0>(v4942) & v4983)
  t607 = extract<63:56>(v4987)
  t608 = extract<55:48>(v4987)
  t609 = extract<47:40>(v4987)
  t610 = extract<39:32>(v4987)
  t611 = extract<31:24>(v4986)
  t612 = extract<23:16>(v4986)
  t613 = extract<15:8>(v4986)
  t614 = extract<63:56>(v5016)
  t615 = extract<55:48>(v5016)
  t616 = extract<47:40>(v5016)
  t617 = extract<39:32>(v5016)
  t618 = extract<31:24>(v5016)
  t619 = extract<23:16>(v5016)
  t620 = extract<15:8>(v5016)
  t621 = extract<63:56>(v5987)
  t622 = extract<55:48>(v5987)
  t623 = extract<47:40>(v5987)
  t624 = extract<39:32>(v5987)
  t625 = extract<31:24>(v5987)
  t626 = extract<23:16>(v5987)
  t627 = extract<15:8>(v5987)
  t628 = extract<63:56>(v6025)
  t629 = extract<55:48>(v6025)
  t630 = extract<47:40>(v6025)
  t631 = extract<39:32>(v6025)
  t632 = extract<31:24>(v6025)
  t633 = extract<23:16>(v6025)
  t634 = extract<15:8>(v6025)
  t635 = extract<63:56>(v6074)
  t636 = extract<55:48>(v6074)
  t637 = extract<47:40>(v6074)
  t638 = extract<39:32>(v6074)
  t639 = extract<31:24>(v6074)
  t640 = extract<23:16>(v6074)
  t641 = extract<15:8>(v6074)
  t642 = extract<63:56>(v6148)
  t643 = extract<55:48>(v6148)
  t644 = extract<47:40>(v6148)
  t645 = extract<39:32>(v6148)
  t646 = extract<31:24>(v6148)
  t647 = extract<23:16>(v6148)
  t648 = extract<15:8>(v6148)
  t649 = extract<31:0>(v6343)
  t650 = (v6357 | extract<31:0>(v6350))
  t651 = (v6336 - v6329)
  t652 = ((extract<31:0>(v6343) + extract<31:0>(v6350)) + zext<?>(v6370))
  t653 = (v6336 - v6385)
  t654 = (v6376 - (v6360 + zext<?>(v6394)))
  t655 = extract<63:56>(v6411)
  t656 = extract<55:48>(v6411)
  t657 = extract<47:40>(v6411)
  t658 = extract<39:32>(v6411)
  t659 = extract<31:24>(v6411)
  t660 = extract<23:16>(v6411)
  t661 = extract<15:8>(v6411)
  t662 = extract<63:56>(v6220)
  t663 = extract<55:48>(v6220)
  t664 = extract<47:40>(v6220)
  t665 = extract<39:32>(v6220)
  t666 = extract<31:24>(v6220)
  t667 = extract<23:16>(v6220)
  t668 = extract<15:8>(v6220)
  t669 = extract<63:56>(v6513)
  t670 = extract<55:48>(v6513)
  t671 = extract<47:40>(v6513)
  t672 = extract<39:32>(v6513)
  t673 = extract<31:24>(v6513)
  t674 = extract<23:16>(v6513)
  t675 = extract<15:8>(v6513)
  t676 = extract<63:56>(v6588)
  t677 = extract<55:48>(v6588)
  t678 = extract<47:40>(v6588)
  t679 = extract<39:32>(v6588)
  t680 = extract<31:24>(v6588)
  t681 = extract<23:16>(v6588)
  t682 = extract<15:8>(v6588)
  t683 = (v6615 - 0x1)
  t684 = (extract<31:0>(v6630) + zext<?>(v6624))
  t685 = extract<63:56>(v6794)
  t686 = extract<55:48>(v6794)
  t687 = extract<47:40>(v6794)
  t688 = extract<39:32>(v6794)
  t689 = extract<31:24>(v6794)
  t690 = extract<23:16>(v6794)
  t691 = extract<15:8>(v6794)
  t692 = extract<31:0>(v6548)
  t693 = extract<63:56>(v6833)
  t694 = extract<55:48>(v6833)
  t695 = extract<47:40>(v6833)
  t696 = extract<39:32>(v6833)
  t697 = extract<31:24>(v6833)
  t698 = extract<23:16>(v6833)
  t699 = extract<15:8>(v6833)
  t700 = extract<63:56>(v6874)
  t701 = extract<55:48>(v6874)
  t702 = extract<47:40>(v6874)
  t703 = extract<39:32>(v6874)
  t704 = extract<31:24>(v6874)
  t705 = extract<23:16>(v6874)
  t706 = extract<15:8>(v6874)
  t707 = extract<63:56>(v6916)
  t708 = extract<55:48>(v6916)
  t709 = extract<47:40>(v6916)
  t710 = extract<39:32>(v6916)
  t711 = extract<31:24>(v6916)
  t712 = extract<23:16>(v6916)
  t713 = extract<15:8>(v6916)
  t714 = extract<63:56>(v6989)
  t715 = extract<55:48>(v6989)
  t716 = extract<47:40>(v6989)
  t717 = extract<39:32>(v6989)
  t718 = extract<31:24>(v6989)
  t719 = extract<23:16>(v6989)
  t720 = extract<15:8>(v6989)
  t721 = extract<63:56>(v7110)
  t722 = extract<55:48>(v7110)
  t723 = extract<47:40>(v7110)
  t724 = extract<39:32>(v7110)
  t725 = extract<31:24>(v7110)
  t726 = extract<23:16>(v7110)
  t727 = extract<15:8>(v7110)
  t728 = extract<63:56>(v7147)
  t729 = extract<55:48>(v7147)
  t730 = extract<47:40>(v7147)
  t731 = extract<39:32>(v7147)
  t732 = extract<31:24>(v7147)
  t733 = extract<23:16>(v7147)
  t734 = extract<15:8>(v7147)
  t735 = extract<63:56>(v7220)
  t736 = extract<55:48>(v7220)
  t737 = extract<47:40>(v7220)
  t738 = extract<39:32>(v7220)
  t739 = extract<31:24>(v7220)
  t740 = extract<23:16>(v7220)
  t741 = extract<15:8>(v7220)
  t742 = extract<63:56>(v7301)
  t743 = extract<55:48>(v7301)
  t744 = extract<47:40>(v7301)
  t745 = extract<39:32>(v7301)
  t746 = extract<31:24>(v7301)
  t747 = extract<23:16>(v7301)
  t748 = extract<15:8>(v7301)
  t749 = extract<63:56>(v7465)
  t750 = extract<55:48>(v7465)
  t751 = extract<47:40>(v7465)
  t752 = extract<39:32>(v7465)
  t753 = extract<31:24>(v7465)
  t754 = extract<23:16>(v7465)
  t755 = extract<15:8>(v7465)
  t756 = extract<63:56>(v7681)
  t757 = extract<55:48>(v7681)
  t758 = extract<47:40>(v7681)
  t759 = extract<39:32>(v7681)
  t760 = extract<31:24>(v7681)
  t761 = extract<23:16>(v7681)
  t762 = extract<15:8>(v7681)
  t763 = extract<63:56>(v7685)
  t764 = extract<55:48>(v7685)
  t765 = extract<47:40>(v7685)
  t766 = extract<39:32>(v7685)
  t767 = extract<31:24>(v7685)
  t768 = extract<23:16>(v7685)
  t769 = extract<15:8>(v7685)
  t770 = extract<63:56>(v7705)
  t771 = extract<55:48>(v7705)
  t772 = extract<47:40>(v7705)
  t773 = extract<39:32>(v7705)
  t774 = extract<31:24>(v7705)
  t775 = extract<23:16>(v7705)
  t776 = extract<15:8>(v7705)
  t777 = extract<63:56>(v7701)
  t778 = extract<55:48>(v7701)
  t779 = extract<47:40>(v7701)
  t780 = extract<39:32>(v7701)
  t781 = extract<31:24>(v7701)
  t782 = extract<23:16>(v7701)
  t783 = extract<15:8>(v7701)
  t784 = extract<63:56>(v7659)
  t785 = extract<55:48>(v7659)
  t786 = extract<47:40>(v7659)
  t787 = extract<39:32>(v7659)
  t788 = extract<31:24>(v7659)
  t789 = extract<23:16>(v7659)
  t790 = extract<15:8>(v7659)
  t791 = extract<63:56>(v7693)
  t792 = extract<55:48>(v7693)
  t793 = extract<47:40>(v7693)
  t794 = extract<39:32>(v7693)
  t795 = extract<31:24>(v7693)
  t796 = extract<23:16>(v7693)
  t797 = extract<15:8>(v7693)
  t798 = extract<31:0>(v7852)
  t799 = extract<7:0>(v8028)
  t800 = (0x2 * extract<7:0>(v8028))
  t801 = (0x3 * extract<7:0>(v8028))
  t802 = (0x4 * extract<7:0>(v8028))
  t803 = (0x5 * extract<7:0>(v8028))
  t804 = (0x6 * extract<7:0>(v8028))
  t805 = (0x7 * extract<7:0>(v8028))
  t806 = (0x8 * extract<7:0>(v8028))
  t807 = (0x9 * extract<7:0>(v8028))
  t808 = (0xa * extract<7:0>(v8028))
  t809 = (0xb * extract<7:0>(v8028))
  t810 = (0xc * extract<7:0>(v8028))
  t811 = (0xd * extract<7:0>(v8028))
  t812 = (0xe * extract<7:0>(v8028))
  t813 = (0xf * extract<7:0>(v8028))
  t814 = (0x10 * extract<7:0>(v8028))
  t815 = (0x11 * extract<7:0>(v8028))
  t816 = (0x12 * extract<7:0>(v8028))
  t817 = (0x13 * extract<7:0>(v8028))
  t818 = (0x14 * extract<7:0>(v8028))
  t819 = (0x15 * extract<7:0>(v8028))
  t820 = (0x16 * extract<7:0>(v8028))
  t821 = (0x17 * extract<7:0>(v8028))
  t822 = (0x18 * extract<7:0>(v8028))
  t823 = (0x19 * extract<7:0>(v8028))
  t824 = (0x1a * extract<7:0>(v8028))
  t825 = (0x1b * extract<7:0>(v8028))
  t826 = (0x1c * extract<7:0>(v8028))
  t827 = (0x1d * extract<7:0>(v8028))
  t828 = (0x1e * extract<7:0>(v8028))
  t829 = (0x1f * extract<7:0>(v8028))
  t830 = (0x20 * extract<7:0>(v8028))
  t831 = (0x21 * extract<7:0>(v8028))
  t832 = (0x22 * extract<7:0>(v8028))
  t833 = (0x23 * extract<7:0>(v8028))
  t834 = (0x24 * extract<7:0>(v8028))
  t835 = (0x25 * extract<7:0>(v8028))
  t836 = (0x26 * extract<7:0>(v8028))
  t837 = (0x27 * extract<7:0>(v8028))
  t838 = (0x28 * extract<7:0>(v8028))
  t839 = (0x29 * extract<7:0>(v8028))
  t840 = (0x2a * extract<7:0>(v8028))
  t841 = (0x2b * extract<7:0>(v8028))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810a10bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814e1da5: mov rbp, rsp
    rbp = v2770;

    // 0x1814e1daf: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814e1dbe: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1814e1dca: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1814e1dd6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1814e1de8: mov rax, r11
    rax = v2805;

    // 0x1814e1deb: and rax, r14
    rax = t1;

    // 0x1814e1df8: imul rdx, rcx
    rdx = t2;

    // 0x1814e1dfc: lea rcx, [r11 + rdx]
    rcx = t3;

    // 0x1814e1e00: and rcx, r14
    rcx = t4;

    // 0x1814e1e03: shr r11, 0x24
    r11 = t5;

    // 0x1814e1e07: mov r9, rdx
    r9 = v2846;

    // 0x1814e1e0a: mov r8, rdx
    r8 = v2846;

    // 0x1814e1e0d: shr r9, 0x24
    r9 = t6;

    // 0x1814e1e14: adc r11d, r9d
    r11 = t7;

    // 0x1814e1e1e: shl r11, 0x24
    r11 = t8;

    // 0x1814e1e22: or r11, rcx
    r11 = t9;

    // 0x1814e1e4c: mov rdx, rcx
    rdx = v2961;

    // 0x1814e1e5f: mov r13, r15
    r13 = v2976;

    // 0x1814e1e88: add rax, rcx
    rax = v3002;

    // 0x1814e1e92: sub rbx, r11
    rbx = t10;

    // 0x1814e1e95: imul rbx, rdx
    rbx = v3022;

    // 0x1814e1e99: mov rsi, rax
    rsi = v3012;

    // 0x1814e1f11: mov rax, r8
    rax = v2868;

    // 0x1814e1f14: neg rax
    rax = t11;

    // 0x1814e1f17: and rax, r14
    rax = t12;

    // 0x1814e1f1a: mov rcx, rsi
    rcx = v3208;

    // 0x1814e1f1d: sub rcx, r8
    rcx = t13;

    // 0x1814e1f28: adc esi, -1
    rsi = t14;

    // 0x1814e1f2b: sub esi, r9d
    rsi = t15;

    // 0x1814e1f2e: and rcx, r14
    rcx = t16;

    // 0x1814e1f34: adc esi, 0
    rsi = t17;

    // 0x1814e1f37: shl rsi, 0x24
    rsi = t18;

    // 0x1814e1f3b: or rsi, rcx
    rsi = t19;

    // 0x1814e1f48: mov rdx, rsi
    rdx = v3314;

    // 0x1814e1f4b: xor rdx, rax
    rdx = t20;

    // 0x1814e1f4e: imul rdx, rax
    rdx = t21;

    // 0x1814e1f52: mov rcx, rdx
    rcx = v3332;

    // 0x1814e1f55: shr rcx, 0x3c
    rcx = t22;

    // 0x1814e1f59: mov r14, rdx
    r14 = v3332;

    // 0x1814e1f5c: shr r14, 0x20
    r14 = t23;

    // 0x1814e1f60: shr r14, cl
    r14 = t24;

    // 0x1814e1f63: xor r14, rdx
    r14 = t25;

    // 0x1814e1f66: imul r14, rax
    r14 = t26;

    // 0x1814e1f74: mov rdi, rsi
    rdi = v3314;

    // 0x1814e1f77: xor rdi, rdx
    rdi = t27;

    // 0x1814e1f7a: imul rdi, rdx
    rdi = t28;

    // 0x1814e1f7e: mov rcx, rdi
    rcx = v3383;

    // 0x1814e1f81: shr rcx, 0x3c
    rcx = t29;

    // 0x1814e1f85: mov rax, rdi
    rax = v3383;

    // 0x1814e1f88: shr rax, 0x20
    rax = t30;

    // 0x1814e1f8c: shr rax, cl
    rax = t31;

    // 0x1814e1f8f: xor rax, rdi
    rax = t32;

    // 0x1814e1f92: imul rax, rdx
    rax = t33;

    // 0x1814e1f96: mov edx, r14d
    rdx = t34;

    // 0x1814e1f99: xor edx, eax
    rdx = t35;

    // 0x1814e1f9b: xor rax, r14
    rax = t36;

    // 0x1814e1fa8: xor rcx, rax
    rcx = t37;

    // 0x1814e1fb5: add r14, rcx
    r14 = t38;

    // 0x1814e1fb8: mov rax, r14
    rax = v3452;

    // 0x1814e1fc0: and rax, rcx
    rax = t39;

    // 0x1814e1fcb: shr r14, 0x12
    r14 = t40;

    // 0x1814e1fcf: and r14, rcx
    r14 = t41;

    // 0x1814e1fd6: add r14, r10
    r14 = v3475;

    // 0x1814e1fdd: add r14, rax
    r14 = v3471;

    // 0x1814e1fe0: mov ecx, edx
    rcx = t35;

    // 0x1814e1fe2: mov r9d, edx
    r9 = t35;

    // 0x1814e1fe5: xor edx, 0xeca98b21
    rdx = t42;

    // 0x1814e1feb: lea r10d, [rdx - 0x7e149425]
    r10 = t43;

    // 0x1814e1ff2: mov r13d, r10d
    r13 = t43;

    // 0x1814e1ffa: and r10d, eax
    r10 = t44;

    // 0x1814e1ffd: lea edi, [r14 + rdx]
    rdi = t42;

    // 0x1814e2001: add edi, 0x81eb6bdb
    rdi = t45;

    // 0x1814e2007: and edi, eax
    rdi = t46;

    // 0x1814e2009: xor cl, 0x30
    rcx = t47;

    // 0x1814e200c: add cl, 0xc2
    rcx = t48;

    // 0x1814e200f: mov eax, ecx
    rax = t49;

    // 0x1814e2011: and al, 0x1f
    rax = t50;

    // 0x1814e2013: xor r9b, 0xc0
    r9 = t51;

    // 0x1814e2017: add r9b, 0x6c
    r9 = t52;

    // 0x1814e201b: shr r13d, 0x14
    r13 = t53;

    // 0x1814e201f: mov r8, r14
    r8 = v3512;

    // 0x1814e2029: adc r8w, r13w
    r8 = t54;

    // 0x1814e202d: mov r10d, r8d
    r10 = t55;

    // 0x1814e2030: shr r10d, 8
    r10 = t56;

    // 0x1814e2034: and r10d, 0xf
    r10 = t57;

    // 0x1814e2038: add r10b, cl
    r10 = t58;

    // 0x1814e203b: mov r14d, r10d
    r14 = t59;

    // 0x1814e203e: lea edx, [r10 + r9]
    rdx = t60;

    // 0x1814e2042: or r10b, r9b
    r10 = t61;

    // 0x1814e2045: mov r13d, edx
    r13 = t60;

    // 0x1814e2048: sub dl, r10b
    rdx = t62;

    // 0x1814e204b: and r14b, 0x1f
    r14 = t63;

    // 0x1814e204f: and r13b, 0x1f
    r13 = t64;

    // 0x1814e2053: shr cl, 5
    rcx = t65;

    // 0x1814e2056: shr r9b, 5
    r9 = t66;

    // 0x1814e205d: adc cl, 0
    rcx = t67;

    // 0x1814e2060: mov eax, ecx
    rax = t68;

    // 0x1814e2062: or al, r9b
    rax = t69;

    // 0x1814e2068: adc cl, r9b
    rcx = t70;

    // 0x1814e206b: and dl, 0x1f
    rdx = t71;

    // 0x1814e2071: sbb cl, al
    rcx = t72;

    // 0x1814e2073: shl cl, 5
    rcx = t73;

    // 0x1814e2076: or cl, dl
    rcx = t74;

    // 0x1814e2078: shl r8d, 0x14
    r8 = t75;

    // 0x1814e207c: or r8d, edi
    r8 = t76;

    // 0x1814e2086: shr r8d, cl
    r8 = t77;

    // 0x1814e209a: imul rax, r8
    rax = t78;

    // 0x1814e20a2: add rax, qword ptr [r12 + 0x88]
    rax = v3844;

    // 0x1814e20b1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814e20bc: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1814e20c1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1814e20cd: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1814e20d9: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1814e20e2: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1814e20f1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1814e20f9: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1814e2120: mov edx, r9d
    rdx = t79;

    // 0x1814e2123: and edx, ecx
    rdx = t80;

    // 0x1814e2125: lea eax, [r9 + 8]
    rax = t81;

    // 0x1814e2129: and eax, ecx
    rax = t82;

    // 0x1814e212b: mov rdi, r9
    rdi = v3891;

    // 0x1814e2135: shr rdi, 0x19
    rdi = t83;

    // 0x1814e2139: mov ebx, edi
    rbx = t84;

    // 0x1814e213b: and ebx, ecx
    rbx = t85;

    // 0x1814e213f: adc edi, 0
    rdi = t86;

    // 0x1814e2142: and ecx, edi
    rcx = t87;

    // 0x1814e2144: shl rdi, 0x19
    rdi = t88;

    // 0x1814e2148: or rax, rdi
    rax = t89;

    // 0x1814e214b: mov rdx, r9
    rdx = v3891;

    // 0x1814e214e: shr rdx, 0x32
    rdx = t90;

    // 0x1814e2154: adc dx, 0
    rdx = t91;

    // 0x1814e2162: and r10, rax
    r10 = t92;

    // 0x1814e2165: movzx eax, dx
    rax = t93;

    // 0x1814e2168: shl rax, 0x32
    rax = t94;

    // 0x1814e216c: or r10, rax
    r10 = t95;

    // 0x1814e2179: mov r12, qword ptr [rbp - 0x10]
    r12 = v2831;

    // 0x1814e2191: seta dl
    rdx = t96;

    // 0x1814e21a4: seta r13b
    r13 = t97;

    // 0x1814e21c4: sub rbx, r10
    rbx = t98;

    // 0x1814e21ca: imul rbx, rax
    rbx = v4194;

    // 0x1814e21d8: mov rdx, rsi
    rdx = v3314;

    // 0x1814e21db: xor rdx, rax
    rdx = t99;

    // 0x1814e21de: imul rdx, rax
    rdx = t100;

    // 0x1814e21e2: mov rcx, rdx
    rcx = v4219;

    // 0x1814e21e5: shr rcx, 0x3c
    rcx = t101;

    // 0x1814e21e9: mov r14, rdx
    r14 = v4219;

    // 0x1814e21ec: shr r14, 0x20
    r14 = t102;

    // 0x1814e21f0: shr r14, cl
    r14 = t103;

    // 0x1814e21f3: xor r14, rdx
    r14 = t104;

    // 0x1814e2200: mov rdi, rsi
    rdi = v3314;

    // 0x1814e2203: xor rdi, rdx
    rdi = t105;

    // 0x1814e2206: imul rdi, rdx
    rdi = t106;

    // 0x1814e220a: mov rcx, rdi
    rcx = v4266;

    // 0x1814e220d: shr rcx, 0x3c
    rcx = t107;

    // 0x1814e2211: mov r9, rdi
    r9 = v4266;

    // 0x1814e2214: shr r9, 0x20
    r9 = t108;

    // 0x1814e2218: shr r9, cl
    r9 = t109;

    // 0x1814e221b: imul r14, rax
    r14 = t110;

    // 0x1814e221f: xor r9, rdi
    r9 = t111;

    // 0x1814e2222: imul r9, rdx
    r9 = t112;

    // 0x1814e2230: mov rdx, rsi
    rdx = v3314;

    // 0x1814e2233: xor rdx, rax
    rdx = t113;

    // 0x1814e2236: imul rdx, rax
    rdx = t114;

    // 0x1814e223a: mov rcx, rdx
    rcx = v4321;

    // 0x1814e223d: shr rcx, 0x3c
    rcx = t115;

    // 0x1814e2241: mov rdi, rdx
    rdi = v4321;

    // 0x1814e2244: shr rdi, 0x20
    rdi = t116;

    // 0x1814e2248: shr rdi, cl
    rdi = t117;

    // 0x1814e224b: xor rdi, rdx
    rdi = t118;

    // 0x1814e224e: imul rdi, rax
    rdi = t119;

    // 0x1814e2252: xor rdi, r14
    rdi = t120;

    // 0x1814e225f: xor rax, rdi
    rax = t121;

    // 0x1814e2262: mov r15, rax
    r15 = v4370;

    // 0x1814e2273: mov rdx, rsi
    rdx = v3314;

    // 0x1814e2276: xor rdx, rax
    rdx = t122;

    // 0x1814e2279: imul rdx, rax
    rdx = t123;

    // 0x1814e227d: mov rcx, rdx
    rcx = v4401;

    // 0x1814e2280: shr rcx, 0x3c
    rcx = t124;

    // 0x1814e2284: mov rdi, rdx
    rdi = v4401;

    // 0x1814e2287: shr rdi, 0x20
    rdi = t125;

    // 0x1814e228b: shr rdi, cl
    rdi = t126;

    // 0x1814e228e: xor rdi, rdx
    rdi = t127;

    // 0x1814e2291: imul rdi, rax
    rdi = t128;

    // 0x1814e2295: xor r9, r14
    r9 = t129;

    // 0x1814e22a9: add r11, r9
    r11 = t130;

    // 0x1814e22ac: xor rdi, r14
    rdi = t131;

    // 0x1814e22bb: xor rcx, rdi
    rcx = t132;

    // 0x1814e22be: setne al
    rax = t133;

    // 0x1814e22c7: or rcx, r15
    rcx = t134;

    // 0x1814e22ca: sete al
    rax = t135;

    // 0x1814e22d7: xor rsi, rdx
    rsi = t136;

    // 0x1814e22da: imul rsi, rdx
    rsi = t137;

    // 0x1814e22de: mov rcx, rsi
    rcx = v4530;

    // 0x1814e22e1: shr rcx, 0x3c
    rcx = t138;

    // 0x1814e22e5: mov rdi, rsi
    rdi = v4530;

    // 0x1814e22e8: shr rdi, 0x20
    rdi = t139;

    // 0x1814e22ec: shr rdi, cl
    rdi = t140;

    // 0x1814e22ef: xor rdi, rsi
    rdi = t141;

    // 0x1814e22f2: imul rdi, rdx
    rdi = t142;

    // 0x1814e22f6: xor rdi, r14
    rdi = t143;

    // 0x1814e2303: xor rcx, rdi
    rcx = t144;

    // 0x1814e2312: sete cl
    rcx = t145;

    // 0x1814e2315: and ecx, eax
    rcx = t146;

    // 0x1814e2317: mov r15, rcx
    r15 = v4602;

    // 0x1814e232b: mov rdx, r8
    rdx = v3945;

    // 0x1814e232e: xor rdx, rax
    rdx = t147;

    // 0x1814e2331: imul rdx, rax
    rdx = t148;

    // 0x1814e2335: mov rcx, rdx
    rcx = v4633;

    // 0x1814e2338: shr rcx, 0x3c
    rcx = t149;

    // 0x1814e233c: mov r14, rdx
    r14 = v4633;

    // 0x1814e233f: shr r14, 0x20
    r14 = t150;

    // 0x1814e2343: shr r14, cl
    r14 = t151;

    // 0x1814e2350: mov r9, r8
    r9 = v3945;

    // 0x1814e2353: xor r9, rsi
    r9 = t152;

    // 0x1814e2356: imul r9, rsi
    r9 = t153;

    // 0x1814e235a: mov rcx, r9
    rcx = v4673;

    // 0x1814e235d: shr rcx, 0x3c
    rcx = t154;

    // 0x1814e2361: mov rdi, r9
    rdi = v4673;

    // 0x1814e2364: shr rdi, 0x20
    rdi = t155;

    // 0x1814e2368: shr rdi, cl
    rdi = t156;

    // 0x1814e236b: xor r14, rdx
    r14 = t157;

    // 0x1814e236e: imul r14, rax
    r14 = t158;

    // 0x1814e2372: xor rdi, r9
    rdi = t159;

    // 0x1814e2375: imul rdi, rsi
    rdi = t160;

    // 0x1814e2379: xor rdi, r14
    rdi = t161;

    // 0x1814e2386: xor rax, rdi
    rax = t162;

    // 0x1814e2393: mov rsi, r8
    rsi = v3945;

    // 0x1814e2396: xor rsi, rdx
    rsi = t163;

    // 0x1814e2399: imul rsi, rdx
    rsi = t164;

    // 0x1814e239d: mov rcx, rsi
    rcx = v4751;

    // 0x1814e23a0: shr rcx, 0x3c
    rcx = t165;

    // 0x1814e23a4: mov rdi, rsi
    rdi = v4751;

    // 0x1814e23a7: shr rdi, 0x20
    rdi = t166;

    // 0x1814e23ab: shr rdi, cl
    rdi = t167;

    // 0x1814e23ae: xor rdi, rsi
    rdi = t168;

    // 0x1814e23b1: imul rdi, rdx
    rdi = t169;

    // 0x1814e23b5: xor rdi, r14
    rdi = t170;

    // 0x1814e23c2: xor rcx, rdi
    rcx = t171;

    // 0x1814e23c5: imul r11, r15
    r11 = t172;

    // 0x1814e23cc: mov r15, qword ptr [rbp - 0x18]
    r15 = v2961;

    // 0x1814e23e1: sub rdi, r11
    rdi = t173;

    // 0x1814e23e4: imul rdi, rdx
    rdi = v4835;

    // 0x1814e23e8: or rcx, rax
    rcx = t174;

    // 0x1814e23eb: sete al
    rax = t175;

    // 0x1814e23f8: mov rsi, r8
    rsi = v3945;

    // 0x1814e23fb: xor rsi, rdx
    rsi = t176;

    // 0x1814e23fe: imul rsi, rdx
    rsi = t177;

    // 0x1814e2402: mov rcx, rsi
    rcx = v4867;

    // 0x1814e2405: shr rcx, 0x3c
    rcx = t178;

    // 0x1814e2409: mov r9, rsi
    r9 = v4867;

    // 0x1814e240c: shr r9, 0x20
    r9 = t179;

    // 0x1814e2410: shr r9, cl
    r9 = t180;

    // 0x1814e2413: xor r9, rsi
    r9 = t181;

    // 0x1814e2416: imul r9, rdx
    r9 = t182;

    // 0x1814e241a: and r15b, al
    r15 = t183;

    // 0x1814e241d: xor r9, r14
    r9 = t184;

    // 0x1814e2433: sete cl
    rcx = t185;

    // 0x1814e2436: mov rdx, rcx
    rdx = v4940;

    // 0x1814e2443: xor r8, rax
    r8 = t186;

    // 0x1814e2446: imul r8, rax
    r8 = t187;

    // 0x1814e244a: mov rcx, r8
    rcx = v4953;

    // 0x1814e244d: shr rcx, 0x3c
    rcx = t188;

    // 0x1814e2451: mov rsi, r8
    rsi = v4953;

    // 0x1814e2454: shr rsi, 0x20
    rsi = t189;

    // 0x1814e2458: shr rsi, cl
    rsi = t190;

    // 0x1814e245b: movzx ecx, r15b
    rcx = t191;

    // 0x1814e245f: and edx, ecx
    rdx = t192;

    // 0x1814e2465: xor rsi, r8
    rsi = t193;

    // 0x1814e2468: imul rsi, rax
    rsi = t194;

    // 0x1814e246c: xor rsi, r14
    rsi = t195;

    // 0x1814e2476: add rdi, r11
    rdi = t196;

    // 0x1814e2479: mov rax, rsi
    rax = v5016;

    // 0x1814e247c: sub rax, rdi
    rax = t197;

    // 0x1814e2489: add r14, rax
    r14 = t198;

    // 0x1814e248c: imul r14, rdx
    r14 = t199;

    // 0x1814e2490: add r14, rdi
    r14 = t200;

    // 0x1814e249d: mov rsi, r9
    rsi = v4938;

    // 0x1814e24a0: mov rdi, r9
    rdi = v4938;

    // 0x1814e24aa: mov rcx, rdi
    rcx = v5087;

    // 0x1814e24b1: mov rax, rdi
    rax = v5087;

    // 0x1814e24cc: mov rcx, r9
    rcx = v5125;

    // 0x1814e24d3: mov r10, r9
    r10 = v5125;

    // 0x1814e24da: shr r10, cl
    r10 = v5140;

    // 0x1814e2505: mov r10, rsi
    r10 = v5076;

    // 0x1814e2508: mov r8, rsi
    r8 = v5076;

    // 0x1814e2512: mov rcx, r8
    rcx = v5205;

    // 0x1814e2519: mov r9, r8
    r9 = v5205;

    // 0x1814e253d: mov rbx, r12
    rbx = v4127;

    // 0x1814e254d: sub r12, r14
    r12 = t201;

    // 0x1814e2558: imul r12, rsi
    r12 = v5274;

    // 0x1814e256d: mov r8, r10
    r8 = v5194;

    // 0x1814e257b: mov rcx, r8
    rcx = v5330;

    // 0x1814e2582: mov r9, r8
    r9 = v5330;

    // 0x1814e25b7: mov r9, r10
    r9 = v5194;

    // 0x1814e25c1: mov rcx, r9
    rcx = v5414;

    // 0x1814e25c8: mov rdx, r9
    rdx = v5414;

    // 0x1814e25e3: sub rdx, r14
    rdx = t202;

    // 0x1814e25e6: sub rdx, r12
    rdx = t203;

    // 0x1814e25f3: mov r8, qword ptr [rbp - 0x80]
    r8 = v2818;

    // 0x1814e25f7: mov rdi, r8
    rdi = v5488;

    // 0x1814e25fa: xor rdi, rax
    rdi = v5486;

    // 0x1814e2601: mov rcx, rdi
    rcx = v5499;

    // 0x1814e2608: mov r15, rdi
    r15 = v5499;

    // 0x1814e261c: add r11, rdx
    r11 = t204;

    // 0x1814e2630: mov rdx, r8
    rdx = v5488;

    // 0x1814e2633: xor rdx, rax
    rdx = v5549;

    // 0x1814e263a: mov rcx, rdx
    rcx = v5560;

    // 0x1814e2641: mov rdi, rdx
    rdi = v5560;

    // 0x1814e266c: mov rdi, r8
    rdi = v5488;

    // 0x1814e266f: mov r10, r8
    r10 = v5488;

    // 0x1814e2672: xor rdi, rax
    rdi = v5616;

    // 0x1814e2679: mov rcx, rdi
    rcx = v5629;

    // 0x1814e2680: mov r8, rdi
    r8 = v5629;

    // 0x1814e2687: shr r8, cl
    r8 = v5644;

    // 0x1814e26a5: lea rdx, [r12 + r11]
    rdx = v5295;

    // 0x1814e26a9: add rdx, r14
    rdx = t205;

    // 0x1814e26ac: mov rax, rbx
    rax = v5263;

    // 0x1814e26c8: sub rdi, rdx
    rdi = t206;

    // 0x1814e26cb: add rdx, qword ptr [rbp - 0x88]
    rdx = t207;

    // 0x1814e26da: imul rdi, rsi
    rdi = v5725;

    // 0x1814e26de: add rdx, rdi
    rdx = t208;

    // 0x1814e26f1: mov r9, r10
    r9 = v5620;

    // 0x1814e26f4: mov rsi, r10
    rsi = v5620;

    // 0x1814e26f7: xor r9, r8
    r9 = v5775;

    // 0x1814e26fe: mov rcx, r9
    rcx = v5788;

    // 0x1814e2705: mov r10, r9
    r10 = v5788;

    // 0x1814e272d: mov r9, rax
    r9 = v5859;

    // 0x1814e273a: xor rsi, r8
    rsi = v5863;

    // 0x1814e2741: mov rcx, rsi
    rcx = v5872;

    // 0x1814e2748: mov r10, rsi
    r10 = v5872;

    // 0x1814e2762: sub r10, r14
    r10 = t209;

    // 0x1814e2765: sub r10, r12
    r10 = t210;

    // 0x1814e2768: sub r10, r11
    r10 = v5936;

    // 0x1814e276b: sub r10, rdi
    r10 = t211;

    // 0x1814e2778: add rax, r10
    rax = t212;

    // 0x1814e277f: mov r10, r9
    r10 = v5903;

    // 0x1814e2786: add rax, rdx
    rax = v5758;

    // 0x1814e279b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3891;

    // 0x1814e27a2: imul rcx, rdx
    rcx = t213;

    // 0x1814e27a6: mov r15, qword ptr [rbp - 0x58]
    r15 = v5282;

    // 0x1814e27ae: or r15, qword ptr [rbp - 0x18]
    r15 = t214;

    // 0x1814e27c0: or r15, r13
    r15 = v6025;

    // 0x1814e27c3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4579;

    // 0x1814e27ca: or rsi, qword ptr [rbp - 0x38]
    rsi = t215;

    // 0x1814e27d3: setne dil
    rdi = t216;

    // 0x1814e27d7: or rdi, qword ptr [rbp - 0x40]
    rdi = t217;

    // 0x1814e27df: or rdi, r15
    rdi = t218;

    // 0x1814e27e2: imul rdi, rdx
    rdi = t219;

    // 0x1814e27f0: mov rsi, rdi
    rsi = v6099;

    // 0x1814e27f3: imul rsi, r9
    rsi = t220;

    // 0x1814e27f7: add rsi, rcx
    rsi = t221;

    // 0x1814e27fa: imul rdi, rax
    rdi = t222;

    // 0x1814e2802: imul rax, rdx
    rax = t223;

    // 0x1814e2806: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x1814e2810: mov r8, rdx
    r8 = v6010;

    // 0x1814e2813: shr r8, cl
    r8 = t224;

    // 0x1814e281a: add rax, r8
    rax = t225;

    // 0x1814e281d: add rax, rdi
    rax = t226;

    // 0x1814e2820: imul r9, rdx
    r9 = t227;

    // 0x1814e2824: mov rcx, rdx
    rcx = v6010;

    // 0x1814e2827: add r9, rdi
    r9 = t228;

    // 0x1814e282a: imul rax, qword ptr [rbp - 0x70]
    rax = v6174;

    // 0x1814e282f: add rsi, rax
    rsi = t229;

    // 0x1814e2832: sub r9, rax
    r9 = t230;

    // 0x1814e2839: add r9, rsi
    r9 = v6200;

    // 0x1814e2849: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3893;

    // 0x1814e2850: imul rax, r12
    rax = t231;

    // 0x1814e2854: mov dl, byte ptr [rbp - 2]
    rdx = t232;

    // 0x1814e2857: or dl, byte ptr [rbp - 1]
    rdx = t233;

    // 0x1814e2860: or rsi, r13
    rsi = v5445;

    // 0x1814e2871: mov r11, rsi
    r11 = v6268;

    // 0x1814e2878: add r11, rax
    r11 = v6239;

    // 0x1814e287b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2805;

    // 0x1814e287f: mov rax, rbx
    rax = v6288;

    // 0x1814e2882: mov rdi, rcx
    rdi = v6186;

    // 0x1814e2885: or rax, rcx
    rax = t234;

    // 0x1814e2888: add rcx, rbx
    rcx = t235;

    // 0x1814e288b: mov r10, rcx
    r10 = v6301;

    // 0x1814e288e: sub rcx, rax
    rcx = t236;

    // 0x1814e2895: imul rax, r12
    rax = t237;

    // 0x1814e28a3: mov r8, rbx
    r8 = v6288;

    // 0x1814e28a6: and r8, r14
    r8 = t238;

    // 0x1814e28a9: and r10, r14
    r10 = t239;

    // 0x1814e28ac: shr rbx, 0x22
    rbx = t240;

    // 0x1814e28b0: shr rdi, 0x22
    rdi = t241;

    // 0x1814e28b4: mov edx, ebx
    rdx = t242;

    // 0x1814e28b6: or edx, edi
    rdx = t243;

    // 0x1814e28bb: adc ebx, edi
    rbx = t244;

    // 0x1814e28bd: and rcx, r14
    rcx = t245;

    // 0x1814e28c3: sbb ebx, edx
    rbx = t246;

    // 0x1814e28c5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x1814e28c9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5987;

    // 0x1814e28d4: shl rbx, 0x22
    rbx = t247;

    // 0x1814e28d8: or rbx, rcx
    rbx = t248;

    // 0x1814e28e9: mov rcx, r12
    rcx = v6237;

    // 0x1814e28ec: imul rcx, r13
    rcx = t249;

    // 0x1814e28f0: add rax, rbx
    rax = t250;

    // 0x1814e28f3: add rax, rsi
    rax = v6461;

    // 0x1814e28f6: add rcx, rsi
    rcx = v6457;

    // 0x1814e28f9: mov r8, qword ptr [rbp - 0x70]
    r8 = v5741;

    // 0x1814e28fd: imul rax, r8
    rax = v6469;

    // 0x1814e2901: add r11, rax
    r11 = t251;

    // 0x1814e2904: sub rcx, rax
    rcx = t252;

    // 0x1814e2907: mov r12, qword ptr [rbp - 0x68]
    r12 = v5903;

    // 0x1814e290f: add rcx, r11
    rcx = v6491;

    // 0x1814e2912: mov rdi, rdx
    rdi = v6409;

    // 0x1814e2919: mov rax, qword ptr [rbp - 0x48]
    rax = v3919;

    // 0x1814e291d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3932;

    // 0x1814e2924: sub rax, rcx
    rax = t253;

    // 0x1814e292a: mov r9b, byte ptr [rbp - 1]
    r9 = t254;

    // 0x1814e2937: or rdx, r12
    rdx = v6507;

    // 0x1814e2942: add rax, rcx
    rax = v6536;

    // 0x1814e2949: mov r14, rdi
    r14 = v6521;

    // 0x1814e294c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2868;

    // 0x1814e2953: lea rax, [rdi + 1]
    rax = t255;

    // 0x1814e2961: and rax, rcx
    rax = t256;

    // 0x1814e2968: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2870;

    // 0x1814e296f: adc ecx, 0
    rcx = t257;

    // 0x1814e2972: shl rcx, 0x24
    rcx = t258;

    // 0x1814e2976: or rcx, rax
    rcx = t259;

    // 0x1814e2983: imul rax, rcx
    rax = t260;

    // 0x1814e2987: mov rdx, rcx
    rdx = v6648;

    // 0x1814e2994: imul rcx, rdx
    rcx = t261;

    // 0x1814e29a6: add rdi, rcx
    rdi = t262;

    // 0x1814e29a9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4602;

    // 0x1814e29b0: imul rdi, r10
    rdi = t263;

    // 0x1814e29b4: sub rcx, rdi
    rcx = t264;

    // 0x1814e29b7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2792;

    // 0x1814e29be: add rsi, rcx
    rsi = t265;

    // 0x1814e29c1: add rdx, rcx
    rdx = t266;

    // 0x1814e29c4: imul r15, rsi
    r15 = t267;

    // 0x1814e29c8: sub rdx, r15
    rdx = t268;

    // 0x1814e29d5: add rcx, rdx
    rcx = t269;

    // 0x1814e29d8: mov rdx, rdi
    rdx = v6688;

    // 0x1814e29db: add rdx, rax
    rdx = t270;

    // 0x1814e29de: mov rax, rsi
    rax = v6702;

    // 0x1814e29e1: sub rax, r15
    rax = t271;

    // 0x1814e29e4: add rdx, r15
    rdx = t272;

    // 0x1814e29e7: mov r11, r8
    r11 = v6485;

    // 0x1814e29ea: imul rcx, r8
    rcx = v6732;

    // 0x1814e29ee: sub rax, rcx
    rax = t273;

    // 0x1814e29f1: add rdx, rcx
    rdx = t274;

    // 0x1814e29f8: add rdx, rax
    rdx = v6782;

    // 0x1814e2a0c: imul r8, qword ptr [rbp - 0xd0]
    r8 = t275;

    // 0x1814e2a14: mov eax, r9d
    rax = t276;

    // 0x1814e2a17: or al, byte ptr [rbp - 4]
    rax = t277;

    // 0x1814e2a1a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3960;

    // 0x1814e2a1e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x1814e2a22: sub rdx, rdi
    rdx = t278;

    // 0x1814e2a2f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4987;

    // 0x1814e2a33: or rcx, rsi
    rcx = v6861;

    // 0x1814e2a36: imul rcx, rdx
    rcx = t279;

    // 0x1814e2a3a: add rdi, rcx
    rdi = t280;

    // 0x1814e2a41: mov r12, qword ptr [rbp - 0x90]
    r12 = v5445;

    // 0x1814e2a48: mov rax, r12
    rax = v6893;

    // 0x1814e2a4b: mov r9, qword ptr [rbp - 0x58]
    r9 = v5282;

    // 0x1814e2a4f: or rax, r9
    rax = v6897;

    // 0x1814e2a52: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5194;

    // 0x1814e2a56: sub rdx, rdi
    rdx = t281;

    // 0x1814e2a59: imul rdx, rax
    rdx = v6908;

    // 0x1814e2a61: sub rbx, rdi
    rbx = t282;

    // 0x1814e2a64: sub rbx, rdx
    rbx = t283;

    // 0x1814e2a67: imul rbx, r11
    rbx = v6939;

    // 0x1814e2a75: imul r13, r10
    r13 = t284;

    // 0x1814e2a83: add r14, r13
    r14 = t285;

    // 0x1814e2a86: imul r14, qword ptr [rbp - 0x20]
    r14 = v6959;

    // 0x1814e2a8b: sub r13, r14
    r13 = t286;

    // 0x1814e2a98: add rax, r13
    rax = t287;

    // 0x1814e2a9b: imul rax, rsi
    rax = t288;

    // 0x1814e2aa3: sub r13, rax
    r13 = t289;

    // 0x1814e2ab0: add rdi, r13
    rdi = t290;

    // 0x1814e2ab3: imul rdi, r9
    rdi = v7014;

    // 0x1814e2ab7: sub r13, rdi
    r13 = t291;

    // 0x1814e2ac4: add rsi, r13
    rsi = t292;

    // 0x1814e2ac7: mov r9, r12
    r9 = v6893;

    // 0x1814e2ace: sub r13, rsi
    r13 = v7026;

    // 0x1814e2adb: add rdx, r13
    rdx = t293;

    // 0x1814e2ade: imul rdx, r11
    rdx = v7060;

    // 0x1814e2ae2: mov r12, qword ptr [rbp - 0x68]
    r12 = v5903;

    // 0x1814e2ae6: or r11, r12
    r11 = v6768;

    // 0x1814e2ae9: or r11, qword ptr [rbp - 0x98]
    r11 = t294;

    // 0x1814e2af0: or r11, r9
    r11 = v7081;

    // 0x1814e2af3: mov r15, qword ptr [rbp - 0x40]
    r15 = v6074;

    // 0x1814e2af7: or r15, r11
    r15 = t295;

    // 0x1814e2afa: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3859;

    // 0x1814e2b01: imul r9, r15
    r9 = t296;

    // 0x1814e2b05: add r9, r8
    r9 = t297;

    // 0x1814e2b08: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1814e2b13: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3947;

    // 0x1814e2b1a: mov r9, qword ptr [rbp - 0x38]
    r9 = v6148;

    // 0x1814e2b1e: sub r8, r9
    r8 = t298;

    // 0x1814e2b26: add r8, r9
    r8 = v7133;

    // 0x1814e2b29: mov r9, rax
    r9 = v7118;

    // 0x1814e2b33: mov r8, qword ptr [rbp - 0x60]
    r8 = v6874;

    // 0x1814e2b37: mov rax, qword ptr [rbp - 0x50]
    rax = v6916;

    // 0x1814e2b3b: add r8, rax
    r8 = t299;

    // 0x1814e2b3e: add rax, rcx
    rax = t300;

    // 0x1814e2b41: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6833;

    // 0x1814e2b45: sub rcx, rax
    rcx = t301;

    // 0x1814e2b48: add r8, rbx
    r8 = t302;

    // 0x1814e2b4b: sub rcx, rbx
    rcx = t303;

    // 0x1814e2b52: mov rax, r12
    rax = v7072;

    // 0x1814e2b55: add rcx, r8
    rcx = v7198;

    // 0x1814e2b5f: mov r12, r9
    r12 = v7155;

    // 0x1814e2b6c: mov r9, qword ptr [rbp - 0x118]
    r9 = v3159;

    // 0x1814e2b8f: imul r9, qword ptr [rbp - 0x100]
    r9 = t304;

    // 0x1814e2b97: add r9, r8
    r9 = t305;

    // 0x1814e2b9a: add r8, qword ptr [rbp - 0x80]
    r8 = v7251;

    // 0x1814e2b9e: imul r9, r10
    r9 = t306;

    // 0x1814e2ba2: add rcx, r9
    rcx = t307;

    // 0x1814e2ba5: sub r8, r9
    r8 = t308;

    // 0x1814e2ba8: imul r8, r11
    r8 = t309;

    // 0x1814e2bac: add r8, rcx
    r8 = t310;

    // 0x1814e2bc1: imul rcx, r15
    rcx = t311;

    // 0x1814e2bcf: add r8, rcx
    r8 = t312;

    // 0x1814e2bec: add rcx, qword ptr [rbp - 0xd8]
    rcx = t313;

    // 0x1814e2bf3: imul rcx, r10
    rcx = t314;

    // 0x1814e2bf7: mov r15, r10
    r15 = v6686;

    // 0x1814e2bfa: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3878;

    // 0x1814e2c01: lea r8, [rbx + rcx]
    r8 = t315;

    // 0x1814e2c0f: sub r9, r8
    r9 = t316;

    // 0x1814e2c12: imul r9, qword ptr [rbp - 0x20]
    r9 = v7373;

    // 0x1814e2c17: add rcx, r9
    rcx = t317;

    // 0x1814e2c1a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5016;

    // 0x1814e2c21: sub r11, rcx
    r11 = t318;

    // 0x1814e2c2e: add r10, r11
    r10 = t319;

    // 0x1814e2c31: imul r10, qword ptr [rbp - 0x18]
    r10 = t320;

    // 0x1814e2c36: add rcx, r10
    rcx = t321;

    // 0x1814e2c43: sub r11, rcx
    r11 = t322;

    // 0x1814e2c46: imul r11, qword ptr [rbp - 0x58]
    r11 = v7427;

    // 0x1814e2c4b: add r9, r8
    r9 = t323;

    // 0x1814e2c4e: add r9, r10
    r9 = t324;

    // 0x1814e2c5b: add rcx, r9
    rcx = t325;

    // 0x1814e2c5e: add rcx, r11
    rcx = t326;

    // 0x1814e2cac: imul rcx, r15
    rcx = t327;

    // 0x1814e2cb0: add rcx, qword ptr [rbp - 0x108]
    rcx = t328;

    // 0x1814e2cb7: sub r13, rdx
    r13 = t329;

    // 0x1814e2cc4: add r8, r13
    r8 = t330;

    // 0x1814e2ccb: add r14, rcx
    r14 = t331;

    // 0x1814e2cce: add r14, qword ptr [rbp - 0x10]
    r14 = t332;

    // 0x1814e2cd2: add r14, rdi
    r14 = t333;

    // 0x1814e2cd5: add r14, rsi
    r14 = v7583;

    // 0x1814e2cd8: add r14, rdx
    r14 = t334;

    // 0x1814e2cdb: add r14, r8
    r14 = v7599;

    // 0x1814e2ce8: add rax, r14
    rax = t335;

    // 0x1814e2ceb: add rax, qword ptr [rbp - 0x28]
    rax = t336;

    // 0x1814e2cf6: pop rbp
    rbp = v2057;

    // 0x1803d690a: mov rsp, r12
    rsp = v7239;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6220;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6513;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6588;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6794;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7110;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7147;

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
    rsi = v7220;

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
    rax = v7301;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7336;

    // 0x180185f47: mov rsi, r9
    rsi = v7687;

    // 0x180185f4a: mov rdi, rcx
    rdi = v7673;

    // 0x180185f57: mov r15, rcx
    r15 = v7673;

    // 0x180185f5a: imul r15, r14
    r15 = t337;

    // 0x180185f5e: mov r13, r15
    r13 = v7837;

    // 0x180185f61: shr r13, 0x20
    r13 = t338;

    // 0x180185f65: mov rbx, r15
    rbx = v7837;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t339;

    // 0x180185f6c: mov r12, r13
    r12 = v7843;

    // 0x180185f6f: mov ecx, ebx
    rcx = t340;

    // 0x180185f71: shr r12, cl
    r12 = t341;

    // 0x180185f74: xor r12, r15
    r12 = t342;

    // 0x180185f77: imul r12, r14
    r12 = t343;

    // 0x180185f7b: xor r12, rdi
    r12 = t344;

    // 0x180185f7e: shl rsi, 9
    rsi = t345;

    // 0x180185f82: or rsi, r8
    rsi = t346;

    // 0x180185f97: mov ecx, ebx
    rcx = t347;

    // 0x180185f99: shr r13, cl
    r13 = t348;

    // 0x180185f9c: xor r15, r13
    r15 = t349;

    // 0x180185f9f: imul r15, r14
    r15 = t350;

    // 0x180185fa3: xor r15, rdi
    r15 = t351;

    // 0x180185fb0: imul rax, r12
    rax = t352;

    // 0x180185fbb: neg rax
    rax = t353;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t354;

    // 0x180185fd7: neg rax
    rax = t355;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t356;

    // 0x180185ff3: neg rax
    rax = t357;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t358;

    // 0x18018600f: neg rax
    rax = t359;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t360;

    // 0x18018602e: xor r8, rdi
    r8 = t361;

    // 0x180186031: xor r8, rax
    r8 = t362;

    // 0x18018603e: imul rax, r12
    rax = t363;

    // 0x180186049: sub r9, rax
    r9 = t364;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee7f = t372;
    *(uint8_t*)0x7fff001fee7e = t373;
    *(uint8_t*)0x7fff001fee7d = t374;
    *(uint8_t*)0x7fff001fee7c = t375;
    *(uint8_t*)0x7fff001fee7b = t376;
    *(uint8_t*)0x7fff001fee7a = t377;
    *(uint8_t*)0x7fff001fee79 = t378;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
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
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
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
    *(uint8_t*)0x7fff001feee7 = t400;
    *(uint8_t*)0x7fff001feee6 = t401;
    *(uint8_t*)0x7fff001feee5 = t402;
    *(uint8_t*)0x7fff001feee4 = t403;
    *(uint8_t*)0x7fff001feee3 = t404;
    *(uint8_t*)0x7fff001feee2 = t405;
    *(uint8_t*)0x7fff001feee1 = t406;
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
    *(uint8_t*)0x7fff001feeff = t407;
    *(uint8_t*)0x7fff001feefe = t408;
    *(uint8_t*)0x7fff001feefd = t409;
    *(uint8_t*)0x7fff001feefc = t410;
    *(uint8_t*)0x7fff001feefb = t411;
    *(uint8_t*)0x7fff001feefa = t412;
    *(uint8_t*)0x7fff001feef9 = t413;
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
    *(uint8_t*)0x7fff001fef0f = t414;
    *(uint8_t*)0x7fff001fef0e = t415;
    *(uint8_t*)0x7fff001fef0d = t416;
    *(uint8_t*)0x7fff001fef0c = t417;
    *(uint8_t*)0x7fff001fef0b = t418;
    *(uint8_t*)0x7fff001fef0a = t419;
    *(uint8_t*)0x7fff001fef09 = t420;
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
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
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
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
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
    *(uint8_t*)0x7fff001fef7f = t435;
    *(uint8_t*)0x7fff001fef7e = t436;
    *(uint8_t*)0x7fff001fef7d = t437;
    *(uint8_t*)0x7fff001fef7c = t438;
    *(uint8_t*)0x7fff001fef7b = t439;
    *(uint8_t*)0x7fff001fef7a = t440;
    *(uint8_t*)0x7fff001fef79 = t441;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t442;
    *(uint8_t*)0x7fff001fefbe = t443;
    *(uint8_t*)0x7fff001fefbd = t444;
    *(uint8_t*)0x7fff001fefbc = t445;
    *(uint8_t*)0x7fff001fefbb = t446;
    *(uint8_t*)0x7fff001fefba = t447;
    *(uint8_t*)0x7fff001fefb9 = t448;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eb464: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810a10cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810a10de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814e1da4: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814e1db7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1814e1dc6: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t456;
    *(uint8_t*)0x7fff001fee06 = t457;
    *(uint8_t*)0x7fff001fee05 = t458;
    *(uint8_t*)0x7fff001fee04 = t459;
    *(uint8_t*)0x7fff001fee03 = t460;
    *(uint8_t*)0x7fff001fee02 = t461;
    *(uint8_t*)0x7fff001fee01 = t462;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1814e1dd2: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1814e1e11: cmp rcx, rax
    *(bytes<0>*)<sym> = t463;

    // 0x1814e1e14: adc r11d, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x1814e1e17: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v2870;

    // 0x1814e1e2f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1814e1e33: cmp r10, rax
    *(bytes<0>*)<sym> = 0x720cc6e44f9c0df7;

    // 0x1814e1e36: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1814e1e46: cmp r10, rax
    *(bytes<0>*)<sym> = 0x720cc6e44f9c0df8;

    // 0x1814e1e4f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2961;

    // 0x1814e1eae: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814e1ec8: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0xf1;

    // 0x1814e1ece: cmp dl, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x1814e1edf: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xca;
    *(uint8_t*)0x7fff001fed1a = 0xc0;
    *(uint8_t*)0x7fff001fed19 = 0xbe;
    *(uint64_t*)0x7fff001fed18 = v3159;

    // 0x1814e1eea: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x6560;

    // 0x1814e1ef5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3193;

    // 0x1814e1f0a: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t472;
    *(uint8_t*)0x7fff001fed4e = t473;
    *(uint8_t*)0x7fff001fed4d = t474;
    *(uint8_t*)0x7fff001fed4c = t475;
    *(uint8_t*)0x7fff001fed4b = t476;
    *(uint8_t*)0x7fff001fed4a = t477;
    *(uint8_t*)0x7fff001fed49 = t478;
    *(uint64_t*)0x7fff001fed48 = v2868;

    // 0x1814e1f24: cmp rax, 1
    *(bytes<0>*)<sym> = t479;

    // 0x1814e1f28: adc esi, -1
    *(bytes<0>*)<sym> = t480;

    // 0x1814e1f2b: sub esi, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x1814e1f31: cmp rcx, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1814e1f34: adc esi, 0
    *(bytes<0>*)<sym> = t483;

    // 0x1814e1f96: mov edx, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x1814e1f99: xor edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1814e1fe5: xor edx, 0xeca98b21
    *(bytes<0>*)<sym> = t486;

    // 0x1814e1feb: lea r10d, [rdx - 0x7e149425]
    *(bytes<0>*)<sym> = t487;

    // 0x1814e1ffa: and r10d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1814e2001: add edi, 0x81eb6bdb
    *(bytes<0>*)<sym> = t489;

    // 0x1814e2007: and edi, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1814e200f: mov eax, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1814e201b: shr r13d, 0x14
    *(bytes<0>*)<sym> = t492;

    // 0x1814e2026: cmp edi, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x1814e202d: mov r10d, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x1814e2030: shr r10d, 8
    *(bytes<0>*)<sym> = t495;

    // 0x1814e2034: and r10d, 0xf
    *(bytes<0>*)<sym> = t496;

    // 0x1814e203b: mov r14d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x1814e203e: lea edx, [r10 + r9]
    *(bytes<0>*)<sym> = t498;

    // 0x1814e205a: cmp r14b, al
    *(bytes<0>*)<sym> = t499;

    // 0x1814e2060: mov eax, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x1814e2065: cmp r13b, r14b
    *(bytes<0>*)<sym> = t501;

    // 0x1814e206e: cmp r13b, dl
    *(bytes<0>*)<sym> = t502;

    // 0x1814e2078: shl r8d, 0x14
    *(bytes<0>*)<sym> = t503;

    // 0x1814e207c: or r8d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x1814e207f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t505;
    *(uint8_t*)0x7fff001fed36 = t506;
    *(uint8_t*)0x7fff001fed35 = t507;
    *(uint8_t*)0x7fff001fed34 = t508;
    *(uint8_t*)0x7fff001fed33 = t509;
    *(uint8_t*)0x7fff001fed32 = t510;
    *(uint8_t*)0x7fff001fed31 = t511;
    *(uint64_t*)0x7fff001fed30 = v3805;

    // 0x1814e2086: shr r8d, cl
    *(bytes<0>*)<sym> = t512;

    // 0x1814e2089: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t513;
    *(uint8_t*)0x7fff001fed66 = t514;
    *(uint8_t*)0x7fff001fed65 = t515;
    *(uint8_t*)0x7fff001fed64 = t516;
    *(uint8_t*)0x7fff001fed63 = t517;
    *(uint8_t*)0x7fff001fed62 = t518;
    *(uint8_t*)0x7fff001fed61 = t519;
    *(uint64_t*)0x7fff001fed60 = v3824;

    // 0x1814e209e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1814e20aa: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t520;
    *(uint8_t*)0x7fff001fed3e = t521;
    *(uint8_t*)0x7fff001fed3d = t522;
    *(uint8_t*)0x7fff001fed3c = t523;
    *(uint8_t*)0x7fff001fed3b = t524;
    *(uint8_t*)0x7fff001fed3a = t525;
    *(uint8_t*)0x7fff001fed39 = t526;
    *(uint64_t*)0x7fff001fed38 = v3859;

    // 0x1814e20b5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x78;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0x23;
    *(uint8_t*)0x7fff001fedab = 0x7;
    *(uint8_t*)0x7fff001fedaa = 0x63;
    *(uint8_t*)0x7fff001feda9 = 0x8a;
    *(uint64_t*)0x7fff001feda8 = v3878;

    // 0x1814e20c6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t527;
    *(uint8_t*)0x7fff001fed7e = t528;
    *(uint8_t*)0x7fff001fed7d = t529;
    *(uint8_t*)0x7fff001fed7c = t530;
    *(uint8_t*)0x7fff001fed7b = t531;
    *(uint8_t*)0x7fff001fed7a = t532;
    *(uint8_t*)0x7fff001fed79 = t533;
    *(uint64_t*)0x7fff001fed78 = v3893;

    // 0x1814e20d2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3906;

    // 0x1814e20de: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t534;
    *(uint8_t*)0x7fff001fedee = t535;
    *(uint8_t*)0x7fff001feded = t536;
    *(uint8_t*)0x7fff001fedec = t537;
    *(uint8_t*)0x7fff001fedeb = t538;
    *(uint8_t*)0x7fff001fedea = t539;
    *(uint8_t*)0x7fff001fede9 = t540;
    *(uint64_t*)0x7fff001fede8 = v3919;

    // 0x1814e20ea: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t541;
    *(uint8_t*)0x7fff001fed6e = t542;
    *(uint8_t*)0x7fff001fed6d = t543;
    *(uint8_t*)0x7fff001fed6c = t544;
    *(uint8_t*)0x7fff001fed6b = t545;
    *(uint8_t*)0x7fff001fed6a = t546;
    *(uint8_t*)0x7fff001fed69 = t547;
    *(uint64_t*)0x7fff001fed68 = v3932;

    // 0x1814e2101: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t548;
    *(uint8_t*)0x7fff001fed46 = t549;
    *(uint8_t*)0x7fff001fed45 = t550;
    *(uint8_t*)0x7fff001fed44 = t551;
    *(uint8_t*)0x7fff001fed43 = t552;
    *(uint8_t*)0x7fff001fed42 = t553;
    *(uint8_t*)0x7fff001fed41 = t554;
    *(uint64_t*)0x7fff001fed40 = v3947;

    // 0x1814e2110: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3960;

    // 0x1814e2117: mov byte ptr [rbx + r11], al
    *(uint8_t*)0x7fff001fed08 = 0x60;

    // 0x1814e2120: mov edx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x1814e2123: and edx, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x1814e2125: lea eax, [r9 + 8]
    *(bytes<0>*)<sym> = t557;

    // 0x1814e2129: and eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1814e212e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t559;
    *(uint8_t*)0x7fff001fed86 = t560;
    *(uint8_t*)0x7fff001fed85 = t561;
    *(uint8_t*)0x7fff001fed84 = t562;
    *(uint8_t*)0x7fff001fed83 = t563;
    *(uint8_t*)0x7fff001fed82 = t564;
    *(uint8_t*)0x7fff001fed81 = t565;
    *(uint64_t*)0x7fff001fed80 = v3891;

    // 0x1814e2139: mov ebx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1814e213b: and ebx, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1814e213d: cmp eax, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1814e213f: adc edi, 0
    *(bytes<0>*)<sym> = t569;

    // 0x1814e2142: and ecx, edi
    *(bytes<0>*)<sym> = t570;

    // 0x1814e2152: cmp ecx, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x1814e2165: movzx eax, dx
    *(bytes<0>*)<sym> = t572;
    *(bytes<0>*)<sym> = t573;

    // 0x1814e217d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xda78afb7ab2f25d;

    // 0x1814e2180: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1814e218e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xda78afb7ab2f25e;

    // 0x1814e21a1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2d629306b9475a38;

    // 0x1814e21b2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2d629306b9475a37;

    // 0x1814e21b8: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1814e2265: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t574;
    *(uint8_t*)0x7fff001fedfe = t575;
    *(uint8_t*)0x7fff001fedfd = t576;
    *(uint8_t*)0x7fff001fedfc = t577;
    *(uint8_t*)0x7fff001fedfb = t578;
    *(uint8_t*)0x7fff001fedfa = t579;
    *(uint8_t*)0x7fff001fedf9 = t580;
    *(uint64_t*)0x7fff001fedf8 = v4370;

    // 0x1814e2298: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t581;
    *(uint8_t*)0x7fff001fed5e = t582;
    *(uint8_t*)0x7fff001fed5d = t583;
    *(uint8_t*)0x7fff001fed5c = t584;
    *(uint8_t*)0x7fff001fed5b = t585;
    *(uint8_t*)0x7fff001fed5a = t586;
    *(uint8_t*)0x7fff001fed59 = t587;
    *(uint64_t*)0x7fff001fed58 = v4441;

    // 0x1814e22c1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4492;

    // 0x1814e2306: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t588;
    *(uint8_t*)0x7fff001fed96 = t589;
    *(uint8_t*)0x7fff001fed95 = t590;
    *(uint8_t*)0x7fff001fed94 = t591;
    *(uint8_t*)0x7fff001fed93 = t592;
    *(uint8_t*)0x7fff001fed92 = t593;
    *(uint8_t*)0x7fff001fed91 = t594;
    *(uint64_t*)0x7fff001fed90 = v4579;

    // 0x1814e2315: and ecx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1814e231a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t596;
    *(uint8_t*)0x7fff001fed8e = t597;
    *(uint8_t*)0x7fff001fed8d = t598;
    *(uint8_t*)0x7fff001fed8c = t599;
    *(uint8_t*)0x7fff001fed8b = t600;
    *(uint8_t*)0x7fff001fed8a = t601;
    *(uint8_t*)0x7fff001fed89 = t602;
    *(uint64_t*)0x7fff001fed88 = v4602;

    // 0x1814e23d3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4815;

    // 0x1814e242c: cmp r9, rax
    *(bytes<0>*)<sym> = t603;

    // 0x1814e245b: movzx ecx, r15b
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x1814e245f: and edx, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x1814e2461: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t607;
    *(uint8_t*)0x7fff001fee1e = t608;
    *(uint8_t*)0x7fff001fee1d = t609;
    *(uint8_t*)0x7fff001fee1c = t610;
    *(uint8_t*)0x7fff001fee1b = t611;
    *(uint8_t*)0x7fff001fee1a = t612;
    *(uint8_t*)0x7fff001fee19 = t613;
    *(uint64_t*)0x7fff001fee18 = v4987;

    // 0x1814e246f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t614;
    *(uint8_t*)0x7fff001fed76 = t615;
    *(uint8_t*)0x7fff001fed75 = t616;
    *(uint8_t*)0x7fff001fed74 = t617;
    *(uint8_t*)0x7fff001fed73 = t618;
    *(uint8_t*)0x7fff001fed72 = t619;
    *(uint8_t*)0x7fff001fed71 = t620;
    *(uint64_t*)0x7fff001fed70 = v5016;

    // 0x1814e2554: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5282;

    // 0x1814e2570: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5194;

    // 0x1814e25a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x349adc3863a5b69c;

    // 0x1814e26b2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x1814e26d6: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5741;

    // 0x1814e2727: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe28cbf194dfdfe6b;

    // 0x1814e2782: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5903;

    // 0x1814e2789: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t621;
    *(uint8_t*)0x7fff001fee0e = t622;
    *(uint8_t*)0x7fff001fee0d = t623;
    *(uint8_t*)0x7fff001fee0c = t624;
    *(uint8_t*)0x7fff001fee0b = t625;
    *(uint8_t*)0x7fff001fee0a = t626;
    *(uint8_t*)0x7fff001fee09 = t627;
    *(uint64_t*)0x7fff001fee08 = v5987;

    // 0x1814e27b2: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t628;
    *(uint8_t*)0x7fff001fed9e = t629;
    *(uint8_t*)0x7fff001fed9d = t630;
    *(uint8_t*)0x7fff001fed9c = t631;
    *(uint8_t*)0x7fff001fed9b = t632;
    *(uint8_t*)0x7fff001fed9a = t633;
    *(uint8_t*)0x7fff001fed99 = t634;
    *(uint64_t*)0x7fff001fed98 = v6025;

    // 0x1814e27b9: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5445;

    // 0x1814e27db: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t635;
    *(uint8_t*)0x7fff001fedf6 = t636;
    *(uint8_t*)0x7fff001fedf5 = t637;
    *(uint8_t*)0x7fff001fedf4 = t638;
    *(uint8_t*)0x7fff001fedf3 = t639;
    *(uint8_t*)0x7fff001fedf2 = t640;
    *(uint8_t*)0x7fff001fedf1 = t641;
    *(uint64_t*)0x7fff001fedf0 = v6074;

    // 0x1814e2816: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t642;
    *(uint8_t*)0x7fff001fedfe = t643;
    *(uint8_t*)0x7fff001fedfd = t644;
    *(uint8_t*)0x7fff001fedfc = t645;
    *(uint8_t*)0x7fff001fedfb = t646;
    *(uint8_t*)0x7fff001fedfa = t647;
    *(uint8_t*)0x7fff001fedf9 = t648;
    *(uint64_t*)0x7fff001fedf8 = v6148;

    // 0x1814e28b4: mov edx, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x1814e28b6: or edx, edi
    *(bytes<0>*)<sym> = t650;

    // 0x1814e28b8: cmp r10, r8
    *(bytes<0>*)<sym> = t651;

    // 0x1814e28bb: adc ebx, edi
    *(bytes<0>*)<sym> = t652;

    // 0x1814e28c0: cmp r10, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x1814e28c3: sbb ebx, edx
    *(bytes<0>*)<sym> = t654;

    // 0x1814e28cd: mov qword ptr [rdx], rdi
    *(uint8_t*)0x7fff001fee47 = t655;
    *(uint8_t*)0x7fff001fee46 = t656;
    *(uint8_t*)0x7fff001fee45 = t657;
    *(uint8_t*)0x7fff001fee44 = t658;
    *(uint8_t*)0x7fff001fee43 = t659;
    *(uint8_t*)0x7fff001fee42 = t660;
    *(uint8_t*)0x7fff001fee41 = t661;
    *(uint64_t*)0x7fff001fee40 = v6411;

    // 0x1814e28d0: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t662;
    *(uint8_t*)0x7fff001fee4e = t663;
    *(uint8_t*)0x7fff001fee4d = t664;
    *(uint8_t*)0x7fff001fee4c = t665;
    *(uint8_t*)0x7fff001fee4b = t666;
    *(uint8_t*)0x7fff001fee4a = t667;
    *(uint8_t*)0x7fff001fee49 = t668;
    *(uint64_t*)0x7fff001fee48 = v6220;

    // 0x1814e2915: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t669;
    *(uint8_t*)0x7fff001fee7e = t670;
    *(uint8_t*)0x7fff001fee7d = t671;
    *(uint8_t*)0x7fff001fee7c = t672;
    *(uint8_t*)0x7fff001fee7b = t673;
    *(uint8_t*)0x7fff001fee7a = t674;
    *(uint8_t*)0x7fff001fee79 = t675;
    *(uint64_t*)0x7fff001fee78 = v6513;

    // 0x1814e293a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6566;

    // 0x1814e2945: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t676;
    *(uint8_t*)0x7fff001feebe = t677;
    *(uint8_t*)0x7fff001feebd = t678;
    *(uint8_t*)0x7fff001feebc = t679;
    *(uint8_t*)0x7fff001feebb = t680;
    *(uint8_t*)0x7fff001feeba = t681;
    *(uint8_t*)0x7fff001feeb9 = t682;
    *(uint64_t*)0x7fff001feeb8 = v6588;

    // 0x1814e2964: cmp rax, 1
    *(bytes<0>*)<sym> = t683;

    // 0x1814e296f: adc ecx, 0
    *(bytes<0>*)<sym> = t684;

    // 0x1814e29fb: mov qword ptr [r14 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t685;
    *(uint8_t*)0x7fff001feec6 = t686;
    *(uint8_t*)0x7fff001feec5 = t687;
    *(uint8_t*)0x7fff001feec4 = t688;
    *(uint8_t*)0x7fff001feec3 = t689;
    *(uint8_t*)0x7fff001feec2 = t690;
    *(uint8_t*)0x7fff001feec1 = t691;
    *(uint64_t*)0x7fff001feec0 = v6794;

    // 0x1814e2a14: mov eax, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x1814e2a25: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t693;
    *(uint8_t*)0x7fff001fee06 = t694;
    *(uint8_t*)0x7fff001fee05 = t695;
    *(uint8_t*)0x7fff001fee04 = t696;
    *(uint8_t*)0x7fff001fee03 = t697;
    *(uint8_t*)0x7fff001fee02 = t698;
    *(uint8_t*)0x7fff001fee01 = t699;
    *(uint64_t*)0x7fff001fee00 = v6833;

    // 0x1814e2a3d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t700;
    *(uint8_t*)0x7fff001fedd6 = t701;
    *(uint8_t*)0x7fff001fedd5 = t702;
    *(uint8_t*)0x7fff001fedd4 = t703;
    *(uint8_t*)0x7fff001fedd3 = t704;
    *(uint8_t*)0x7fff001fedd2 = t705;
    *(uint8_t*)0x7fff001fedd1 = t706;
    *(uint64_t*)0x7fff001fedd0 = v6874;

    // 0x1814e2a5d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t707;
    *(uint8_t*)0x7fff001fede6 = t708;
    *(uint8_t*)0x7fff001fede5 = t709;
    *(uint8_t*)0x7fff001fede4 = t710;
    *(uint8_t*)0x7fff001fede3 = t711;
    *(uint8_t*)0x7fff001fede2 = t712;
    *(uint8_t*)0x7fff001fede1 = t713;
    *(uint64_t*)0x7fff001fede0 = v6916;

    // 0x1814e2a9f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t714;
    *(uint8_t*)0x7fff001fee26 = t715;
    *(uint8_t*)0x7fff001fee25 = t716;
    *(uint8_t*)0x7fff001fee24 = t717;
    *(uint8_t*)0x7fff001fee23 = t718;
    *(uint8_t*)0x7fff001fee22 = t719;
    *(uint8_t*)0x7fff001fee21 = t720;
    *(uint64_t*)0x7fff001fee20 = v6989;

    // 0x1814e2b0c: mov qword ptr [rax + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t721;
    *(uint8_t*)0x7fff001feece = t722;
    *(uint8_t*)0x7fff001feecd = t723;
    *(uint8_t*)0x7fff001feecc = t724;
    *(uint8_t*)0x7fff001feecb = t725;
    *(uint8_t*)0x7fff001feeca = t726;
    *(uint8_t*)0x7fff001feec9 = t727;
    *(uint64_t*)0x7fff001feec8 = v7110;

    // 0x1814e2b2c: mov qword ptr [rax + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t728;
    *(uint8_t*)0x7fff001fef0e = t729;
    *(uint8_t*)0x7fff001fef0d = t730;
    *(uint8_t*)0x7fff001fef0c = t731;
    *(uint8_t*)0x7fff001fef0b = t732;
    *(uint8_t*)0x7fff001fef0a = t733;
    *(uint8_t*)0x7fff001fef09 = t734;
    *(uint64_t*)0x7fff001fef08 = v7147;

    // 0x1814e2b58: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t735;
    *(uint8_t*)0x7fff001fef66 = t736;
    *(uint8_t*)0x7fff001fef65 = t737;
    *(uint8_t*)0x7fff001fef64 = t738;
    *(uint8_t*)0x7fff001fef63 = t739;
    *(uint8_t*)0x7fff001fef62 = t740;
    *(uint8_t*)0x7fff001fef61 = t741;
    *(uint64_t*)0x7fff001fef60 = v7220;

    // 0x1814e2baf: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t742;
    *(uint8_t*)0x7fff001fefb6 = t743;
    *(uint8_t*)0x7fff001fefb5 = t744;
    *(uint8_t*)0x7fff001fefb4 = t745;
    *(uint8_t*)0x7fff001fefb3 = t746;
    *(uint8_t*)0x7fff001fefb2 = t747;
    *(uint8_t*)0x7fff001fefb1 = t748;
    *(uint64_t*)0x7fff001fefb0 = v7301;

    // 0x1814e2bda: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v7336;

    // 0x1814e2c61: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t749;
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint8_t*)0x7fff001fefdc = t752;
    *(uint8_t*)0x7fff001fefdb = t753;
    *(uint8_t*)0x7fff001fefda = t754;
    *(uint8_t*)0x7fff001fefd9 = t755;
    *(uint64_t*)0x7fff001fefd8 = v7465;

    // 0x1814e2c73: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7484;

    // 0x1814e2c85: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7497;

    // 0x1814e2c9a: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7512;

    // 0x1803d690d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1803d6912;

    // 0x1803d691a: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1803d691f;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t756;
    *(uint8_t*)0x7fff001feff6 = t757;
    *(uint8_t*)0x7fff001feff5 = t758;
    *(uint8_t*)0x7fff001feff4 = t759;
    *(uint8_t*)0x7fff001feff3 = t760;
    *(uint8_t*)0x7fff001feff2 = t761;
    *(uint8_t*)0x7fff001feff1 = t762;
    *(uint64_t*)0x7fff001feff0 = v7681;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v7685;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t770;
    *(uint8_t*)0x7fff001fefe6 = t771;
    *(uint8_t*)0x7fff001fefe5 = t772;
    *(uint8_t*)0x7fff001fefe4 = t773;
    *(uint8_t*)0x7fff001fefe3 = t774;
    *(uint8_t*)0x7fff001fefe2 = t775;
    *(uint8_t*)0x7fff001fefe1 = t776;
    *(uint64_t*)0x7fff001fefe0 = v7705;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7695;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t777;
    *(uint8_t*)0x7fff001fefd6 = t778;
    *(uint8_t*)0x7fff001fefd5 = t779;
    *(uint8_t*)0x7fff001fefd4 = t780;
    *(uint8_t*)0x7fff001fefd3 = t781;
    *(uint8_t*)0x7fff001fefd2 = t782;
    *(uint8_t*)0x7fff001fefd1 = t783;
    *(uint64_t*)0x7fff001fefd0 = v7701;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t784;
    *(uint8_t*)0x7fff001fefce = t785;
    *(uint8_t*)0x7fff001fefcd = t786;
    *(uint8_t*)0x7fff001fefcc = t787;
    *(uint8_t*)0x7fff001fefcb = t788;
    *(uint8_t*)0x7fff001fefca = t789;
    *(uint8_t*)0x7fff001fefc9 = t790;
    *(uint64_t*)0x7fff001fefc8 = v7659;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t791;
    *(uint8_t*)0x7fff001fefc6 = t792;
    *(uint8_t*)0x7fff001fefc5 = t793;
    *(uint8_t*)0x7fff001fefc4 = t794;
    *(uint8_t*)0x7fff001fefc3 = t795;
    *(uint8_t*)0x7fff001fefc2 = t796;
    *(uint8_t*)0x7fff001fefc1 = t797;
    *(uint64_t*)0x7fff001fefc0 = v7693;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t798;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t798;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;
```
