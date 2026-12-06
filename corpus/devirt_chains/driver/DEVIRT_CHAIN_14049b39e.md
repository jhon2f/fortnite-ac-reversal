# Devirtualized pseudocode — chain driver_14049b39e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b39e` |
| seed | `0xe39ca3225a2b857c` |
| insns_emulated | `4000` |
| expected_insns | `1752` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1114` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1634 |
| raw mem_writes | 6085 |
| stmts after lifting | 7719 |
| constant-only writes before fold | 6203 |
| constant-only writes after fold  | 6203 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 5377 |
| CSE duplicate RHS avoided | 47 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x100081
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1116
```

## CSE common sub-expressions

```
    t1 = (v3210 + v3486)
    t2 = zext<?>(v3636)
    t3 = (v3641 ^ v3639)
    t4 = (v3645 * v3639)
    t5 = (v3656 >> 0x3c)
    t6 = (v3665 >> 0x20)
    t7 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
    t8 = (v3674 ^ v3652)
    t9 = (v3690 ^ v3688)
   t10 = (v3692 * v3688)
   t11 = (v3703 >> 0x3c)
   t12 = (v3712 >> 0x20)
   t13 = (v3714 >> (zext<64>(extract<7:0>(v3705)) & 0x3f))
   t14 = (v3681 * v3639)
   t15 = (v3721 ^ v3699)
   t16 = (v3732 * v3688)
   t17 = (v3728 ^ v3739)
   t18 = concat(extract<63:8>(v3699), ((v3800 == 1) ? 0x1 : 0x0))
   t19 = (v3810 ^ v3808)
   t20 = (v3812 * v3808)
   t21 = (v3823 >> 0x3c)
   t22 = (v3832 >> 0x20)
   t23 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t24 = (v3841 ^ v3819)
   t25 = (v3848 * v3808)
   t26 = (v3855 ^ v3739)
   t27 = concat(0x0, ((v3894 == 1) ? 0x1 : 0x0))
   t28 = (v3913 ^ v3911)
   t29 = (v3915 * v3911)
   t30 = (v3926 >> 0x3c)
   t31 = (v3935 >> 0x20)
   t32 = (v3937 >> (zext<64>(extract<7:0>(v3928)) & 0x3f))
   t33 = (v3944 ^ v3922)
   t34 = (v3951 * v3911)
   t35 = zext<?>(v3962)
   t36 = concat(extract<63:8>(v3963), (((v3894 == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0)))
   t37 = (v3958 ^ v3866)
   t38 = concat(0x0, ((v3994 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3998)
   t40 = (v4019 * v3041)
   t41 = (v4056 ^ v4041)
   t42 = (v4058 * v4041)
   t43 = (v4069 >> 0x3c)
   t44 = (v4078 >> 0x20)
   t45 = (v4080 >> (zext<64>(extract<7:0>(v4071)) & 0x3f))
   t46 = (v4087 ^ v4065)
   t47 = (v4043 ^ v4101)
   t48 = (v4103 * v4101)
   t49 = (v4114 >> 0x3c)
   t50 = (v4123 >> 0x20)
   t51 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t52 = (v4094 * v4041)
   t53 = (v4132 ^ v4110)
   t54 = (v4143 * v4101)
   t55 = (v4150 ^ v4139)
   t56 = (v4161 ^ v4154)
   t57 = (v4170 + v4163)
   t58 = (v4180 - v4163)
   t59 = zext<?>(v4191)
   t60 = zext<?>(v4194)
   t61 = (v4213 * v4195)
   t62 = (v4221 + v3747)
   t63 = (v4261 & v4257)
   t64 = (v4039 + v4172)
   t65 = (v4280 & v4257)
   t66 = zext<?>(v4300)
   t67 = zext<?>(v4303)
   t68 = zext<?>(v4312)
   t69 = (v4335 >> 0x28)
   t70 = (v4182 & v4257)
   t71 = (v4327 - v4172)
   t72 = (v4172 >> 0x28)
   t73 = (v4377 & v4257)
   t74 = zext<?>(v4394)
   t75 = zext<?>(v4411)
   t76 = zext<?>(v4420)
   t77 = (v4351 + v4429)
   t78 = (v4431 & v4257)
   t79 = zext<?>(v4456)
   t80 = zext<?>(v4465)
   t81 = zext<?>(v4473)
   t82 = (v4278 >> 0x28)
   t83 = zext<?>(v4496)
   t84 = zext<?>(v4518)
   t85 = zext<?>(v4526)
   t86 = concat(extract<63:8>(v4534), (extract<7:0>(v4526) & extract<7:0>(v4473)))
   t87 = concat(extract<63:8>(v4534), ((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473)))
   t88 = (v4421 << 0x28)
   t89 = (v4550 | v4379)
   t90 = (v4566 ^ v4564)
   t91 = (v4568 * v4564)
   t92 = (v4579 >> 0x3c)
   t93 = (v4588 >> 0x20)
   t94 = (v4590 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t95 = (v4597 ^ v4575)
   t96 = (v4613 ^ v4611)
   t97 = (v4615 * v4611)
   t98 = (v4626 >> 0x3c)
   t99 = (v4635 >> 0x20)
  t100 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
  t101 = (v4604 * v4564)
  t102 = (v4644 ^ v4622)
  t103 = (v4655 * v4611)
  t104 = (v4651 ^ v4662)
  t105 = (v4675 ^ v4673)
  t106 = (v4677 * v4673)
  t107 = (v4688 >> 0x3c)
  t108 = (v4697 >> 0x20)
  t109 = (v4699 >> (zext<64>(extract<7:0>(v4690)) & 0x3f))
  t110 = (v4713 ^ v4666)
  t111 = (v4706 ^ v4684)
  t112 = (v4722 * v4673)
  t113 = (v4729 ^ v4662)
  t114 = (v4740 ^ v4733)
  t115 = (v4742 | v4715)
  t116 = (v4557 ^ v4756)
  t117 = (v4758 * v4756)
  t118 = (v4769 >> 0x3c)
  t119 = (v4778 >> 0x20)
  t120 = (v4780 >> (zext<64>(extract<7:0>(v4771)) & 0x3f))
  t121 = (v4787 ^ v4765)
  t122 = (v4794 * v4756)
  t123 = (v4801 ^ v4662)
  t124 = (v4812 ^ v4805)
  t125 = (v4814 | v4749)
  t126 = concat(extract<63:8>(v4534), ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473))))
  t127 = concat(extract<63:8>(v4749), ((v4826 == 0) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v4749), (((v4826 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473)))))
  t129 = concat(extract<63:8>(v4527), (extract<7:0>(v4526) & (((v4826 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473))))))
  t130 = concat(extract<63:8>(v4527), ((extract<7:0>(v4526) & (((v4826 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473))))) ^ (((v4826 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473))))))
  t131 = zext<?>(v4854)
  t132 = zext<?>(v4857)
  t133 = zext<?>(v4877)
  t134 = zext<?>(v4886)
  t135 = (v4923 * v4931)
  t136 = (v4933 + v4937)
  t137 = zext<?>(v4953)
  t138 = zext<?>(v4962)
  t139 = zext<?>(v4967)
  t140 = (v5000 * v4931)
  t141 = (v5061 + v5049)
  t142 = (v5105 - v5107)
  t143 = (v5176 * v4931)
  t144 = (v5178 + v4937)
  t145 = (v5239 * v4931)
  t146 = (v5284 + v5272)
  t147 = (v5330 - v5348)
  t148 = (v5358 + v5350)
  t149 = (v5412 * v4931)
  t150 = (v5420 + v4937)
  t151 = (v5479 * v4931)
  t152 = (v5535 + v5512)
  t153 = (v5583 - v5593)
  t154 = (v5647 * v4931)
  t155 = (v5692 + v5680)
  t156 = (v5983 - v5990)
  t157 = (v6000 + v5992)
  t158 = (v6194 - v5990)
  t159 = (v6213 + v5886)
  t160 = (v6235 - v5990)
  t161 = (v6258 + v6250)
  t162 = (v7140 * v7164)
  t163 = (v7166 + v7156)
  t164 = (v7289 * v7164)
  t165 = (v7319 + v7327)
  t166 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t167 = (v7515 * v7331)
  t168 = (v7577 + v7565)
  t169 = (v7109 - v7345)
  t170 = (v7653 + v7674)
  t171 = (v7692 + v7674)
  t172 = (v7719 + v7711)
  t173 = (v7753 ^ v7749)
  t174 = (v7755 * v7749)
  t175 = (v7766 >> 0x3c)
  t176 = (v7775 >> 0x20)
  t177 = (v7777 >> (zext<64>(extract<7:0>(v7768)) & 0x3f))
  t178 = (v7793 ^ v7791)
  t179 = (v7797 * v7791)
  t180 = (v7808 >> 0x3c)
  t181 = (v7817 >> 0x20)
  t182 = (v7819 >> (zext<64>(extract<7:0>(v7810)) & 0x3f))
  t183 = (v7784 ^ v7762)
  t184 = (v7833 * v7749)
  t185 = (v7826 ^ v7804)
  t186 = (v7844 * v7791)
  t187 = (v7851 ^ v7840)
  t188 = (v7862 + v7855)
  t189 = (v7874 ^ v7872)
  t190 = (v7876 * v7872)
  t191 = (v7887 >> 0x3c)
  t192 = (v7896 >> 0x20)
  t193 = (v7898 >> (zext<64>(extract<7:0>(v7889)) & 0x3f))
  t194 = (v7905 ^ v7883)
  t195 = (v7912 * v7872)
  t196 = (v7919 ^ v7840)
  t197 = (v7930 ^ v7923)
  t198 = (v7941 ^ v7939)
  t199 = (v7943 * v7939)
  t200 = (v7954 >> 0x3c)
  t201 = (v7963 >> 0x20)
  t202 = (v7965 >> (zext<64>(extract<7:0>(v7956)) & 0x3f))
  t203 = (v7972 ^ v7950)
  t204 = (v7979 * v7939)
  t205 = (v7986 ^ v7840)
  t206 = (v7997 ^ v7990)
  t207 = (v7999 | v7932)
  t208 = concat(0x0, ((v8018 == 1) ? 0x1 : 0x0))
  t209 = (v8024 ^ v8022)
  t210 = (v8026 * v8022)
  t211 = (v8037 >> 0x3c)
  t212 = (v8046 >> 0x20)
  t213 = (v8048 >> (zext<64>(extract<7:0>(v8039)) & 0x3f))
  t214 = (v8055 ^ v8033)
  t215 = (v8062 * v8022)
  t216 = (v8069 ^ v7840)
  t217 = concat(0x0, ((v8095 == 1) ? 0x1 : 0x0))
  t218 = (v8103 ^ v8099)
  t219 = (v8105 * v8099)
  t220 = (v8116 >> 0x3c)
  t221 = (v8125 >> 0x20)
  t222 = (v8127 >> (zext<64>(extract<7:0>(v8118)) & 0x3f))
  t223 = zext<?>(v8141)
  t224 = (v8134 ^ v8112)
  t225 = (v8160 * v8099)
  t226 = (v8173 ^ v8171)
  t227 = (v8175 * v8171)
  t228 = (v8186 >> 0x3c)
  t229 = (v8195 >> 0x20)
  t230 = (v8197 >> (zext<64>(extract<7:0>(v8188)) & 0x3f))
  t231 = (v8204 ^ v8182)
  t232 = (v8211 * v8171)
  t233 = (v8218 ^ v8167)
  t234 = (v8229 ^ v8222)
  t235 = (v8240 ^ v8238)
  t236 = (v8242 * v8238)
  t237 = (v8253 >> 0x3c)
  t238 = (v8262 >> 0x20)
  t239 = (v8264 >> (zext<64>(extract<7:0>(v8255)) & 0x3f))
  t240 = (v8271 ^ v8249)
  t241 = (v8278 * v8238)
  t242 = (v8285 ^ v8167)
  t243 = (v8298 ^ v8296)
  t244 = (v8300 * v8296)
  t245 = (v8311 >> 0x3c)
  t246 = (v8320 >> 0x20)
  t247 = (v8322 >> (zext<64>(extract<7:0>(v8313)) & 0x3f))
  t248 = (v8336 ^ v8289)
  t249 = (v8338 | v8231)
  t250 = (v8329 ^ v8307)
  t251 = (v8352 * v8296)
  t252 = (v8359 ^ v8167)
  t253 = (v8370 ^ v8363)
  t254 = (v7864 * v8142)
  t255 = (v8403 - v8379)
  t256 = (v8372 | v8345)
  t257 = concat(0x0, ((v8429 == 1) ? 0x1 : 0x0))
  t258 = (v8441 ^ v8439)
  t259 = (v8443 * v8439)
  t260 = (v8454 >> 0x3c)
  t261 = (v8463 >> 0x20)
  t262 = (v8465 >> (zext<64>(extract<7:0>(v8456)) & 0x3f))
  t263 = (v8472 ^ v8450)
  t264 = (v8520 * v8439)
  t265 = (v8527 ^ v8167)
  t266 = (v8557 - v8549)
  t267 = (v8567 + v8559)
  t268 = -(v8824)
  t269 = (v8834 - v8581)
  t270 = (v9067 + v9059)
  t271 = (v9069 + v9039)
  t272 = (v9107 ^ v9105)
  t273 = (v9109 * v9105)
  t274 = (v9120 >> 0x3c)
  t275 = (v9129 >> 0x20)
  t276 = (v9131 >> (zext<64>(extract<7:0>(v9122)) & 0x3f))
  t277 = (v9145 + v9097)
  t278 = (v9138 ^ v9116)
  t279 = (v9155 * v9105)
  t280 = (v9162 ^ v3739)
  t281 = (v9166 + v9059)
  t282 = (v9225 + v9217)
  t283 = (v8581 + v2792)
  t284 = zext<?>(v9301)
  t285 = zext<?>(v9304)
  t286 = zext<?>(v9312)
  t287 = zext<?>(v9323)
  t288 = zext<?>(v9328)
  t289 = zext<?>(v9336)
  t290 = zext<?>(v9345)
  t291 = zext<?>(v9348)
  t292 = zext<?>(v9357)
  t293 = (v9365 >> 0x1d)
  t294 = concat(0x0, ((v9383 == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, (((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v9423)
  t297 = zext<?>(v9426)
  t298 = zext<?>(v9434)
  t299 = zext<?>(v9442)
  t300 = zext<?>(v9445)
  t301 = zext<?>(v9454)
  t302 = zext<?>(v9464)
  t303 = zext<?>(v9469)
  t304 = zext<?>(v9477)
  t305 = zext<?>(v9486)
  t306 = zext<?>(v9495)
  t307 = (v9487 << 0x1d)
  t308 = (v9358 | v9503)
  t309 = (v9517 >> 0x3a)
  t310 = zext<?>(v9526)
  t311 = zext<?>(v9529)
  t312 = concat(extract<63:8>(v9527), (extract<7:0>((v8101 + v8101)) & extract<7:0>(v9519)))
  t313 = concat(extract<63:8>(v9530), (extract<7:0>((v9527 + v9519)) - (extract<7:0>((v8101 + v8101)) & extract<7:0>(v9519))))
  t314 = concat(extract<63:8>(v9527), ((v9549 == 1) ? 0x1 : 0x0))
  t315 = concat(0xf47b7, ((v9562 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, (((v9383 == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)))
  t317 = concat(0x0, ((((v9383 == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)) | ((v9549 == 1) ? 0x1 : 0x0)))
  t318 = concat(extract<63:8>(v9527), (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v9590)
  t320 = zext<?>(v9599)
  t321 = concat(extract<63:8>(v9600), ((v9613 == 1) ? 0x1 : 0x0))
  t322 = concat(0x0, ((((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)))
  t323 = concat(0x0, (((((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0)))
  t324 = zext<?>(v9642)
  t325 = concat(extract<63:8>(v9643), (extract<7:0>((v9539 + v9539)) & 0xe))
  t326 = concat(extract<63:8>(v9643), ((extract<7:0>((v9539 + v9539)) & 0xe) | (((((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0))))
  t327 = concat(0x0, (((((v9383 == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)) | ((v9549 == 1) ? 0x1 : 0x0)) + (extract<7:0>((v9527 + v9519)) - (extract<7:0>((v8101 + v8101)) & extract<7:0>(v9519)))))
  t328 = concat(0x0, ((((((v9383 == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)) | ((v9549 == 1) ? 0x1 : 0x0)) + (extract<7:0>((v9527 + v9519)) - (extract<7:0>((v8101 + v8101)) & extract<7:0>(v9519)))) - ((extract<7:0>((v9539 + v9539)) & 0xe) | (((((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0)))))
  t329 = concat(0x0, (((((((v9383 == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)) | ((v9549 == 1) ? 0x1 : 0x0)) + (extract<7:0>((v9527 + v9519)) - (extract<7:0>((v8101 + v8101)) & extract<7:0>(v9519)))) - ((extract<7:0>((v9539 + v9539)) & 0xe) | (((((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0)))) + 0x27))
  t330 = zext<?>(v9684)
  t331 = (v9685 << 0x3a)
  t332 = (v9510 & v9694)
  t333 = (v9696 - v9703)
  t334 = (v9705 + v9687)
  t335 = (v9299 - v9727)
  t336 = -(v9727)
  t337 = (v8101 - v9887)
  t338 = (v9879 ^ v3145)
  t339 = (v9919 - v9887)
  t340 = (0xad6f8 + (v10041 + v9291))
  t341 = concat(extract<63:8>(v9956), 0x1)
  t342 = (v10184 + v10182)
  t343 = (v10186 + v10174)
  t344 = (v10222 - v10218)
  t345 = (v10224 + v10182)
  t346 = (v10194 - v10218)
  t347 = (v10240 - v10218)
  t348 = (v10306 + v10298)
  t349 = (v10316 + v10218)
  t350 = (v10348 + v10340)
  t351 = (v10383 - v10381)
  t352 = (v10385 - v10395)
  t353 = (v10395 + v10381)
  t354 = -(v10407)
  t355 = zext<?>(v10645)
  t356 = concat(extract<63:8>(v10646), 0x0)
  t357 = zext<?>(v11042)
  t358 = (v11088 - v11081)
  t359 = (v11098 + v11090)
  t360 = (v11108 << 0x28)
  t361 = (v11100 + v11110)
  t362 = (v11125 * v11117)
  t363 = (v11131 + v11127)
  t364 = (v11185 + v11177)
  t365 = (v11220 - v11228)
  t366 = (v11300 & v11302)
  t367 = zext<?>(v11311)
  t368 = (v11312 << 0x3a)
  t369 = (v11304 | v11314)
  t370 = (v11328 - v11321)
  t371 = (v11321 + v11338)
  t372 = (v11330 - v11338)
  t373 = -(v11342)
  t374 = (v11576 + v11568)
  t375 = (v11568 + v11590)
  t376 = (v11651 + v11653)
  t377 = (v11657 - v11655)
  t378 = (v11667 + v11659)
  t379 = (v11689 - v11681)
  t380 = (v11707 + v11699)
  t381 = (v11827 * v11829)
  t382 = (v11835 * v11829)
  t383 = (v11841 + v11837)
  t384 = (v11855 + v11863)
  t385 = (v11879 + v11871)
  t386 = (v11863 + v11893)
  t387 = (v11923 + v11913)
  t388 = (v11831 + v11788)
  t389 = (v11985 + v11977)
  t390 = (v11987 + v10043)
  t391 = extract<63:56>(v2048)
  t392 = extract<55:48>(v2048)
  t393 = extract<47:40>(v2048)
  t394 = extract<39:32>(v2048)
  t395 = extract<31:24>(v2048)
  t396 = extract<23:16>(v2048)
  t397 = extract<15:8>(v2048)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2054)
  t406 = extract<55:48>(v2054)
  t407 = extract<47:40>(v2054)
  t408 = extract<39:32>(v2054)
  t409 = extract<31:24>(v2054)
  t410 = extract<23:16>(v2054)
  t411 = extract<15:8>(v2054)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2056)
  t420 = extract<55:48>(v2056)
  t421 = extract<47:40>(v2056)
  t422 = extract<39:32>(v2056)
  t423 = extract<31:24>(v2056)
  t424 = extract<23:16>(v2056)
  t425 = extract<15:8>(v2056)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2053)
  t434 = extract<55:48>(v2053)
  t435 = extract<47:40>(v2053)
  t436 = extract<39:32>(v2053)
  t437 = extract<31:24>(v2053)
  t438 = extract<23:16>(v2053)
  t439 = extract<15:8>(v2053)
  t440 = extract<63:56>(v2055)
  t441 = extract<55:48>(v2055)
  t442 = extract<47:40>(v2055)
  t443 = extract<39:32>(v2055)
  t444 = extract<31:24>(v2055)
  t445 = extract<23:16>(v2055)
  t446 = extract<15:8>(v2055)
  t447 = extract<63:56>(v2057)
  t448 = extract<55:48>(v2057)
  t449 = extract<47:40>(v2057)
  t450 = extract<39:32>(v2057)
  t451 = extract<31:24>(v2057)
  t452 = extract<23:16>(v2057)
  t453 = extract<15:8>(v2057)
  t454 = extract<63:56>(v2403)
  t455 = extract<55:48>(v2403)
  t456 = extract<47:40>(v2403)
  t457 = extract<39:32>(v2403)
  t458 = extract<31:24>(v2403)
  t459 = extract<23:16>(v2403)
  t460 = extract<15:8>(v2403)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2049)
  t469 = extract<55:48>(v2049)
  t470 = extract<47:40>(v2049)
  t471 = extract<39:32>(v2049)
  t472 = extract<31:24>(v2049)
  t473 = extract<23:16>(v2049)
  t474 = extract<15:8>(v2049)
  t475 = extract<63:56>(v3002)
  t476 = extract<55:48>(v3002)
  t477 = extract<47:40>(v3002)
  t478 = extract<39:32>(v3002)
  t479 = extract<31:24>(v3002)
  t480 = extract<23:16>(v3002)
  t481 = extract<15:8>(v3002)
  t482 = extract<63:56>(v3015)
  t483 = extract<55:48>(v3015)
  t484 = extract<47:40>(v3015)
  t485 = extract<39:32>(v3015)
  t486 = extract<31:24>(v3015)
  t487 = extract<23:16>(v3015)
  t488 = extract<15:8>(v3015)
  t489 = extract<63:56>(v3041)
  t490 = extract<55:48>(v3041)
  t491 = extract<47:40>(v3041)
  t492 = extract<39:32>(v3041)
  t493 = extract<31:24>(v3041)
  t494 = extract<23:16>(v3041)
  t495 = extract<15:8>(v3041)
  t496 = extract<63:56>(v3054)
  t497 = extract<55:48>(v3054)
  t498 = extract<47:40>(v3054)
  t499 = extract<39:32>(v3054)
  t500 = extract<31:24>(v3054)
  t501 = extract<23:16>(v3054)
  t502 = extract<15:8>(v3054)
  t503 = extract<63:56>(v3119)
  t504 = extract<55:48>(v3119)
  t505 = extract<47:40>(v3119)
  t506 = extract<39:32>(v3119)
  t507 = extract<31:24>(v3119)
  t508 = extract<23:16>(v3119)
  t509 = extract<15:8>(v3119)
  t510 = extract<63:56>(v3132)
  t511 = extract<55:48>(v3132)
  t512 = extract<47:40>(v3132)
  t513 = extract<39:32>(v3132)
  t514 = extract<31:24>(v3132)
  t515 = extract<23:16>(v3132)
  t516 = extract<15:8>(v3132)
  t517 = extract<63:56>(v3145)
  t518 = extract<55:48>(v3145)
  t519 = extract<47:40>(v3145)
  t520 = extract<39:32>(v3145)
  t521 = extract<31:24>(v3145)
  t522 = extract<23:16>(v3145)
  t523 = extract<15:8>(v3145)
  t524 = extract<63:56>(v3158)
  t525 = extract<55:48>(v3158)
  t526 = extract<47:40>(v3158)
  t527 = extract<39:32>(v3158)
  t528 = extract<31:24>(v3158)
  t529 = extract<23:16>(v3158)
  t530 = extract<15:8>(v3158)
  t531 = extract<63:56>(v3197)
  t532 = extract<55:48>(v3197)
  t533 = extract<47:40>(v3197)
  t534 = extract<39:32>(v3197)
  t535 = extract<31:24>(v3197)
  t536 = extract<23:16>(v3197)
  t537 = extract<15:8>(v3197)
  t538 = extract<63:56>(v3505)
  t539 = extract<55:48>(v3505)
  t540 = extract<47:40>(v3505)
  t541 = extract<39:32>(v3505)
  t542 = extract<31:24>(v3505)
  t543 = extract<23:16>(v3505)
  t544 = extract<15:8>(v3505)
  t545 = extract<15:0>(v3054)
  t546 = zext<?>(v3635)
  t547 = (v3785 - v3792)
  t548 = ((v3800 == 1) ? 0x1 : 0x0)
  t549 = extract<63:56>(v3739)
  t550 = extract<55:48>(v3739)
  t551 = extract<47:40>(v3739)
  t552 = extract<39:32>(v3739)
  t553 = extract<31:24>(v3739)
  t554 = extract<23:16>(v3739)
  t555 = extract<15:8>(v3739)
  t556 = (v3859 - v3879)
  t557 = extract<31:0>(v3898)
  t558 = (v3972 - v3979)
  t559 = extract<31:0>(v3996)
  t560 = ((v3994 == 1) ? 0x1 : 0x0)
  t561 = extract<63:56>(v3643)
  t562 = extract<55:48>(v3643)
  t563 = extract<47:40>(v3643)
  t564 = extract<39:32>(v3643)
  t565 = extract<31:24>(v3636)
  t566 = extract<23:16>(v3636)
  t567 = (((v3894 == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0))
  t568 = zext<?>(v4190)
  t569 = (v4191 & v3998)
  t570 = extract<63:56>(v4195)
  t571 = extract<55:48>(v4195)
  t572 = extract<47:40>(v4195)
  t573 = extract<39:32>(v4195)
  t574 = extract<31:24>(v4194)
  t575 = extract<23:16>(v4194)
  t576 = extract<15:8>(v4194)
  t577 = extract<63:56>(v4282)
  t578 = extract<55:48>(v4282)
  t579 = extract<47:40>(v4282)
  t580 = extract<39:32>(v4282)
  t581 = extract<31:24>(v4282)
  t582 = extract<23:16>(v4282)
  t583 = extract<15:8>(v4282)
  t584 = extract<31:0>(v4270)
  t585 = (v4300 - 0x62d571c6)
  t586 = (v4303 + 0xffffcbb2)
  t587 = (v4379 - v4344)
  t588 = (extract<31:0>(v4337) + zext<?>(v4388))
  t589 = (v4344 - 0x1)
  t590 = ((v4394 + 0xffffffff) + zext<?>(v4405))
  t591 = (v4411 - extract<31:0>(v4359))
  t592 = (v4439 - v4429)
  t593 = (v4420 + zext<?>(v4448))
  t594 = (v4456 >> 0x17)
  t595 = (v4465 & 0x1)
  t596 = (v4282 - v4263)
  t597 = ((extract<31:0>(v4481) + extract<31:0>(v4359)) + zext<?>(v4490))
  t598 = extract<63:56>(v4497)
  t599 = extract<55:48>(v4497)
  t600 = extract<47:40>(v4497)
  t601 = extract<39:32>(v4497)
  t602 = extract<31:24>(v4496)
  t603 = extract<23:16>(v4496)
  t604 = extract<15:8>(v4496)
  t605 = (v4496 >> 0x17)
  t606 = (v4518 & 0x1)
  t607 = ((extract<7:0>(v4526) & (((v4826 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473))))) ^ (((v4826 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4526) & extract<7:0>(v4473)) ^ extract<7:0>(v4473)))))
  t608 = zext<?>(v4853)
  t609 = (v4312 * v4854)
  t610 = extract<63:56>(v4855)
  t611 = extract<55:48>(v4855)
  t612 = extract<47:40>(v4855)
  t613 = extract<39:32>(v4855)
  t614 = extract<31:24>(v4854)
  t615 = extract<23:16>(v4854)
  t616 = extract<15:8>(v4854)
  t617 = (0x62d571c6 + v4857)
  t618 = (v4877 + 0x344e)
  t619 = extract<15:8>(v4886)
  t620 = extract<15:0>(v4886)
  t621 = (extract<31:0>(v4270) + 0x10004)
  t622 = (v4953 * v4854)
  t623 = (v4962 + 0xfffffffe)
  t624 = extract<15:8>(v4967)
  t625 = extract<15:0>(v4967)
  t626 = extract<63:56>(v5123)
  t627 = extract<55:48>(v5123)
  t628 = extract<47:40>(v5123)
  t629 = extract<39:32>(v5123)
  t630 = extract<31:24>(v5123)
  t631 = extract<23:16>(v5123)
  t632 = extract<15:8>(v5123)
  t633 = extract<63:56>(v5372)
  t634 = extract<55:48>(v5372)
  t635 = extract<47:40>(v5372)
  t636 = extract<39:32>(v5372)
  t637 = extract<31:24>(v5372)
  t638 = extract<23:16>(v5372)
  t639 = extract<15:8>(v5372)
  t640 = extract<63:56>(v5607)
  t641 = extract<55:48>(v5607)
  t642 = extract<47:40>(v5607)
  t643 = extract<39:32>(v5607)
  t644 = extract<31:24>(v5607)
  t645 = extract<23:16>(v5607)
  t646 = extract<15:8>(v5607)
  t647 = extract<63:56>(v6014)
  t648 = extract<55:48>(v6014)
  t649 = extract<47:40>(v6014)
  t650 = extract<39:32>(v6014)
  t651 = extract<31:24>(v6014)
  t652 = extract<23:16>(v6014)
  t653 = extract<15:8>(v6014)
  t654 = extract<63:56>(v6282)
  t655 = extract<55:48>(v6282)
  t656 = extract<47:40>(v6282)
  t657 = extract<39:32>(v6282)
  t658 = extract<31:24>(v6282)
  t659 = extract<23:16>(v6282)
  t660 = extract<15:8>(v6282)
  t661 = (v8073 - v8080)
  t662 = (extract<31:0>(v8097) & extract<31:0>(v8020))
  t663 = extract<63:56>(v8142)
  t664 = extract<55:48>(v8142)
  t665 = extract<47:40>(v8142)
  t666 = extract<39:32>(v8142)
  t667 = extract<31:24>(v8141)
  t668 = extract<23:16>(v8141)
  t669 = extract<15:8>(v8141)
  t670 = extract<63:56>(v8531)
  t671 = extract<55:48>(v8531)
  t672 = extract<47:40>(v8531)
  t673 = extract<39:32>(v8531)
  t674 = extract<31:24>(v8531)
  t675 = extract<23:16>(v8531)
  t676 = extract<15:8>(v8531)
  t677 = extract<31:0>(v9299)
  t678 = (v9301 & 0xf847914)
  t679 = (v9304 + v9304)
  t680 = extract<31:0>((v9299 + v9321))
  t681 = (v9323 & 0x1fffffff)
  t682 = -(v9312)
  t683 = extract<31:0>((v9299 + v9337))
  t684 = (v9345 + 0x1f847914)
  t685 = (v9348 & 0x1fffffff)
  t686 = (v9328 - 0x1f847914)
  t687 = (v9357 - v9328)
  t688 = (v9423 >> 0x1c)
  t689 = (v9426 & 0x1)
  t690 = extract<31:0>((v9435 + (v9367 * 0x2)))
  t691 = (extract<31:0>(v9367) + extract<31:0>(v9389))
  t692 = (v9442 & 0x1e8f6f3f)
  t693 = extract<31:0>((v9446 + v9462))
  t694 = (v9464 & 0x1fffffff)
  t695 = (v9464 - extract<31:0>(v9406))
  t696 = (v9477 - v9454)
  t697 = (0x1fffffff & v9486)
  t698 = extract<31:0>((v8101 + v8101))
  t699 = extract<31:0>((v9527 + v9519))
  t700 = (v9469 - 0xf47b79f)
  t701 = (v9445 & 0x1fffffff)
  t702 = (v9495 - v9469)
  t703 = (v9454 + extract<31:0>(v9406))
  t704 = -(v9590)
  t705 = (v9599 & 0x1fffffff)
  t706 = extract<63:56>(v9530)
  t707 = extract<55:48>(v9530)
  t708 = extract<47:40>(v9530)
  t709 = extract<39:32>(v9530)
  t710 = extract<31:24>((v9527 + v9519))
  t711 = extract<23:16>((v9527 + v9519))
  t712 = extract<15:8>((v9527 + v9519))
  t713 = extract<31:0>((v9539 + v9539))
  t714 = (((((((v9383 == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)) | ((v9549 == 1) ? 0x1 : 0x0)) + (extract<7:0>((v9527 + v9519)) - (extract<7:0>((v8101 + v8101)) & extract<7:0>(v9519)))) - ((extract<7:0>((v9539 + v9539)) & 0xe) | (((((~(v9400) & ~(v9404)) == 1) ? 0x1 : 0x0) & ((v9613 == 1) ? 0x1 : 0x0)) | (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0)))) + 0x27)
  t715 = zext<?>(v9683)
  t716 = extract<63:56>(v10043)
  t717 = extract<55:48>(v10043)
  t718 = extract<47:40>(v10043)
  t719 = extract<39:32>(v10043)
  t720 = extract<31:24>(v10043)
  t721 = extract<23:16>(v10043)
  t722 = extract<15:8>(v10043)
  t723 = extract<63:56>(v9858)
  t724 = extract<55:48>(v9858)
  t725 = extract<47:40>(v9858)
  t726 = extract<39:32>(v9858)
  t727 = extract<31:24>(v9858)
  t728 = extract<23:16>(v9858)
  t729 = extract<15:8>(v9858)
  t730 = extract<63:56>(v9956)
  t731 = extract<55:48>(v9956)
  t732 = extract<47:40>(v9956)
  t733 = extract<39:32>(v9956)
  t734 = extract<31:24>(v9956)
  t735 = extract<23:16>(v9956)
  t736 = extract<15:8>(v9956)
  t737 = extract<63:56>(v10362)
  t738 = extract<55:48>(v10362)
  t739 = extract<47:40>(v10362)
  t740 = extract<39:32>(v10362)
  t741 = extract<31:24>(v10362)
  t742 = extract<23:16>(v10362)
  t743 = extract<15:8>(v10362)
  t744 = extract<63:56>(v10449)
  t745 = extract<55:48>(v10449)
  t746 = extract<47:40>(v10449)
  t747 = extract<39:32>(v10449)
  t748 = extract<31:24>(v10449)
  t749 = extract<23:16>(v10449)
  t750 = extract<15:8>(v10449)
  t751 = extract<63:56>(v10760)
  t752 = extract<55:48>(v10760)
  t753 = extract<47:40>(v10760)
  t754 = extract<39:32>(v10760)
  t755 = extract<31:24>(v10760)
  t756 = extract<23:16>(v10760)
  t757 = extract<15:8>(v10760)
  t758 = (extract<31:0>(v3041) * 0x4718bea3)
  t759 = extract<63:56>(v11244)
  t760 = extract<55:48>(v11244)
  t761 = extract<47:40>(v11244)
  t762 = extract<39:32>(v11244)
  t763 = extract<31:24>(v11244)
  t764 = extract<23:16>(v11244)
  t765 = extract<15:8>(v11244)
  t766 = extract<63:56>(v11281)
  t767 = extract<55:48>(v11281)
  t768 = extract<47:40>(v11281)
  t769 = extract<39:32>(v11281)
  t770 = extract<31:24>(v11281)
  t771 = extract<23:16>(v11281)
  t772 = extract<15:8>(v11281)
  t773 = zext<?>(v9639)
  t774 = extract<63:56>(v11392)
  t775 = extract<55:48>(v11392)
  t776 = extract<47:40>(v11392)
  t777 = extract<39:32>(v11392)
  t778 = extract<31:24>(v11392)
  t779 = extract<23:16>(v11392)
  t780 = extract<15:8>(v11392)
  t781 = extract<63:56>(v11427)
  t782 = extract<55:48>(v11427)
  t783 = extract<47:40>(v11427)
  t784 = extract<39:32>(v11427)
  t785 = extract<31:24>(v11427)
  t786 = extract<23:16>(v11427)
  t787 = extract<15:8>(v11427)
  t788 = extract<63:56>(v11723)
  t789 = extract<55:48>(v11723)
  t790 = extract<47:40>(v11723)
  t791 = extract<39:32>(v11723)
  t792 = extract<31:24>(v11723)
  t793 = extract<23:16>(v11723)
  t794 = extract<15:8>(v11723)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a8f5d5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d3fa94: mov rbp, rsp
    rbp = v2770;

    // 0x140d3fa9e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d3faa9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140d3fae1: mov rdi, rdx
    rdi = v2847;

    // 0x140d3faeb: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140d3fb1b: mov rsi, rdx
    rsi = v2911;

    // 0x140d3fb2c: mov rdx, rcx
    rdx = v2926;

    // 0x140d3fb2f: mov r15, rcx
    r15 = v2926;

    // 0x140d3fb35: mov rcx, rdx
    rcx = v2932;

    // 0x140d3fb38: mov rbx, rdx
    rbx = v2932;

    // 0x140d3fb4b: or rsi, rdi
    rsi = v2913;

    // 0x140d3fb4e: imul rdx, rsi
    rdx = v2954;

    // 0x140d3fb52: mov r9, rsi
    r9 = v2962;

    // 0x140d3fb5f: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d3fb6b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140d3fb80: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x140d3fb89: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140d3fb95: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140d3fbc2: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140d3fbd1: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140d3fbe0: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140d3fbef: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140d3fbfe: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d3fc2b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140d3fc3a: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140d3fc5d: mov rcx, rbx
    rcx = v2942;

    // 0x140d3fc70: imul rdx, r9
    rdx = v3246;

    // 0x140d3fc95: mov rcx, rbx
    rcx = v2942;

    // 0x140d3fcaf: imul rdx, r9
    rdx = v3319;

    // 0x140d3fcd4: mov rcx, rbx
    rcx = v2942;

    // 0x140d3fce7: imul rdx, r9
    rdx = v3381;

    // 0x140d3fcff: mov rax, r8
    rax = v2862;

    // 0x140d3fd02: mov r14, r8
    r14 = v2862;

    // 0x140d3fd41: add rdi, rcx
    rdi = t1;

    // 0x140d3fd5d: mov rdi, rcx
    rdi = v3541;

    // 0x140d3fd8c: mov rdx, rax
    rdx = v3577;

    // 0x140d3fd8f: mov r10, r15
    r10 = v2930;

    // 0x140d3fdba: movzx ecx, word ptr [rcx + r10]
    rcx = t2;

    // 0x140d3fdc9: mov rdi, rcx
    rdi = v3637;

    // 0x140d3fdcc: mov r11, rcx
    r11 = v3637;

    // 0x140d3fdcf: xor rdi, rsi
    rdi = t3;

    // 0x140d3fdd2: imul rdi, rsi
    rdi = t4;

    // 0x140d3fdd6: mov rcx, rdi
    rcx = v3652;

    // 0x140d3fdd9: shr rcx, 0x3c
    rcx = t5;

    // 0x140d3fddd: mov rdx, rdi
    rdx = v3652;

    // 0x140d3fde0: shr rdx, 0x20
    rdx = t6;

    // 0x140d3fde4: shr rdx, cl
    rdx = t7;

    // 0x140d3fde7: xor rdx, rdi
    rdx = t8;

    // 0x140d3fdf4: mov r8, r11
    r8 = v3643;

    // 0x140d3fdf7: xor r8, rdi
    r8 = t9;

    // 0x140d3fdfa: imul r8, rdi
    r8 = t10;

    // 0x140d3fdfe: mov rcx, r8
    rcx = v3699;

    // 0x140d3fe01: shr rcx, 0x3c
    rcx = t11;

    // 0x140d3fe05: mov r9, r8
    r9 = v3699;

    // 0x140d3fe08: shr r9, 0x20
    r9 = t12;

    // 0x140d3fe0c: shr r9, cl
    r9 = t13;

    // 0x140d3fe0f: imul rdx, rsi
    rdx = t14;

    // 0x140d3fe13: xor r9, r8
    r9 = t15;

    // 0x140d3fe16: imul r9, rdi
    r9 = t16;

    // 0x140d3fe21: mov rcx, rsi
    rcx = v3743;

    // 0x140d3fe32: xor rdx, r9
    rdx = t17;

    // 0x140d3fe42: sete r8b
    r8 = t18;

    // 0x140d3fe54: mov rsi, r11
    rsi = v3643;

    // 0x140d3fe57: xor rsi, rdx
    rsi = t19;

    // 0x140d3fe5a: imul rsi, rdx
    rsi = t20;

    // 0x140d3fe5e: mov rcx, rsi
    rcx = v3819;

    // 0x140d3fe61: shr rcx, 0x3c
    rcx = t21;

    // 0x140d3fe65: mov rdi, rsi
    rdi = v3819;

    // 0x140d3fe68: shr rdi, 0x20
    rdi = t22;

    // 0x140d3fe6c: shr rdi, cl
    rdi = t23;

    // 0x140d3fe6f: xor rdi, rsi
    rdi = t24;

    // 0x140d3fe72: imul rdi, rdx
    rdi = t25;

    // 0x140d3fe76: xor rdi, r9
    rdi = t26;

    // 0x140d3fe79: mov r10, r9
    r10 = v3739;

    // 0x140d3fe8f: sete dl
    rdx = t27;

    // 0x140d3fe92: mov r9, rdx
    r9 = v3896;

    // 0x140d3fea6: mov rsi, r11
    rsi = v3643;

    // 0x140d3fea9: xor rsi, rdx
    rsi = t28;

    // 0x140d3feac: imul rsi, rdx
    rsi = t29;

    // 0x140d3feb0: mov rcx, rsi
    rcx = v3922;

    // 0x140d3feb3: shr rcx, 0x3c
    rcx = t30;

    // 0x140d3feb7: mov rdi, rsi
    rdi = v3922;

    // 0x140d3feba: shr rdi, 0x20
    rdi = t31;

    // 0x140d3febe: shr rdi, cl
    rdi = t32;

    // 0x140d3fec1: xor rdi, rsi
    rdi = t33;

    // 0x140d3fec4: imul rdi, rdx
    rdi = t34;

    // 0x140d3fec8: mov edx, r9d
    rdx = t35;

    // 0x140d3fecb: and dl, r8b
    rdx = t36;

    // 0x140d3fece: xor rdi, r10
    rdi = t37;

    // 0x140d3fee0: sete sil
    rsi = t38;

    // 0x140d3fee4: mov ebx, esi
    rbx = t39;

    // 0x140d3ff06: imul rsi, qword ptr [rbp - 0x30]
    rsi = t40;

    // 0x140d3ff0b: add rsi, rax
    rsi = v4027;

    // 0x140d3ff0e: mov r10, rsi
    r10 = v4031;

    // 0x140d3ff1b: mov r8, r11
    r8 = v3643;

    // 0x140d3ff25: mov rdi, r11
    rdi = v3643;

    // 0x140d3ff28: xor rdi, rax
    rdi = t41;

    // 0x140d3ff2b: imul rdi, rax
    rdi = t42;

    // 0x140d3ff2f: mov rcx, rdi
    rcx = v4065;

    // 0x140d3ff32: shr rcx, 0x3c
    rcx = t43;

    // 0x140d3ff36: mov rsi, rdi
    rsi = v4065;

    // 0x140d3ff39: shr rsi, 0x20
    rsi = t44;

    // 0x140d3ff3d: shr rsi, cl
    rsi = t45;

    // 0x140d3ff40: xor rsi, rdi
    rsi = t46;

    // 0x140d3ff4d: xor r8, rdi
    r8 = t47;

    // 0x140d3ff50: imul r8, rdi
    r8 = t48;

    // 0x140d3ff54: mov rcx, r8
    rcx = v4110;

    // 0x140d3ff57: shr rcx, 0x3c
    rcx = t49;

    // 0x140d3ff5b: mov r9, r8
    r9 = v4110;

    // 0x140d3ff5e: shr r9, 0x20
    r9 = t50;

    // 0x140d3ff62: shr r9, cl
    r9 = t51;

    // 0x140d3ff65: imul rsi, rax
    rsi = t52;

    // 0x140d3ff69: xor r9, r8
    r9 = t53;

    // 0x140d3ff6c: imul r9, rdi
    r9 = t54;

    // 0x140d3ff70: xor r9, rsi
    r9 = t55;

    // 0x140d3ff7d: xor rax, r9
    rax = t56;

    // 0x140d3ff8a: add rcx, rax
    rcx = t57;

    // 0x140d3ff97: sub rdi, rax
    rdi = t58;

    // 0x140d3ff9a: movzx eax, dl
    rax = t59;

    // 0x140d3ff9d: and eax, ebx
    rax = t60;

    // 0x140d3ffa6: imul r15, rax
    r15 = t61;

    // 0x140d3ffaa: add r15, qword ptr [rbp - 0x10]
    r15 = t62;

    // 0x140d3ffcb: mov rdx, r10
    rdx = v4039;

    // 0x140d3ffce: mov rax, r10
    rax = v4039;

    // 0x140d3ffd1: and rax, rbx
    rax = t63;

    // 0x140d3ffd4: add r10, rcx
    r10 = t64;

    // 0x140d3ffd7: mov r8, rdx
    r8 = v4259;

    // 0x140d3ffda: mov r11, r10
    r11 = v4270;

    // 0x140d3ffdd: and r11, rbx
    r11 = t65;

    // 0x140d3ffe7: mov r14d, r10d
    r14 = t66;

    // 0x140d3ffea: sub r14d, r9d
    r14 = t67;

    // 0x140d3ffed: add r14d, 0xffffcbb2
    r14 = t68;

    // 0x140d40006: add r9, qword ptr [rbp - 0x30]
    r9 = v3041;

    // 0x140d4000a: mov rsi, r9
    rsi = v4327;

    // 0x140d4000d: shr rsi, 0x28
    rsi = t69;

    // 0x140d40011: and rdi, rbx
    rdi = t70;

    // 0x140d40014: sub r9, rcx
    r9 = t71;

    // 0x140d40017: shr rcx, 0x28
    rcx = t72;

    // 0x140d40022: mov r12, r9
    r12 = v4351;

    // 0x140d40025: and r12, rbx
    r12 = t73;

    // 0x140d4002b: adc esi, 0
    rsi = t74;

    // 0x140d40032: adc esi, -1
    rsi = t75;

    // 0x140d40035: sub esi, ecx
    rsi = t76;

    // 0x140d4003c: add r9, rdx
    r9 = t77;

    // 0x140d4003f: and r9, rbx
    r9 = t78;

    // 0x140d40045: mov r9d, esi
    r9 = t76;

    // 0x140d40048: adc r9d, 0
    r9 = t79;

    // 0x140d4004c: shr r9d, 0x17
    r9 = t80;

    // 0x140d40050: and r9d, 1
    r9 = t81;

    // 0x140d40054: shr r8, 0x28
    r8 = t82;

    // 0x140d4005b: adc r8d, ecx
    r8 = t83;

    // 0x140d40065: mov edi, r8d
    rdi = t83;

    // 0x140d40068: shr edi, 0x17
    rdi = t84;

    // 0x140d4006b: and edi, 1
    rdi = t85;

    // 0x140d4006e: mov ebx, edi
    rbx = t85;

    // 0x140d40070: and bl, r9b
    rbx = t86;

    // 0x140d40073: xor bl, r9b
    rbx = t87;

    // 0x140d40076: shl rsi, 0x28
    rsi = t88;

    // 0x140d4007a: or rsi, r12
    rsi = t89;

    // 0x140d40087: mov r12, rsi
    r12 = v4557;

    // 0x140d4008a: xor r12, r9
    r12 = t90;

    // 0x140d4008d: imul r12, r9
    r12 = t91;

    // 0x140d40091: mov rcx, r12
    rcx = v4575;

    // 0x140d40094: shr rcx, 0x3c
    rcx = t92;

    // 0x140d40098: mov rax, r12
    rax = v4575;

    // 0x140d4009b: shr rax, 0x20
    rax = t93;

    // 0x140d4009f: shr rax, cl
    rax = t94;

    // 0x140d400a2: xor rax, r12
    rax = t95;

    // 0x140d400af: mov rdx, rsi
    rdx = v4557;

    // 0x140d400b2: xor rdx, r8
    rdx = t96;

    // 0x140d400b5: imul rdx, r8
    rdx = t97;

    // 0x140d400b9: mov rcx, rdx
    rcx = v4622;

    // 0x140d400bc: shr rcx, 0x3c
    rcx = t98;

    // 0x140d400c0: mov r12, rdx
    r12 = v4622;

    // 0x140d400c3: shr r12, 0x20
    r12 = t99;

    // 0x140d400c7: shr r12, cl
    r12 = t100;

    // 0x140d400ca: imul rax, r9
    rax = t101;

    // 0x140d400ce: xor r12, rdx
    r12 = t102;

    // 0x140d400d1: imul r12, r8
    r12 = t103;

    // 0x140d400d5: xor rax, r12
    rax = t104;

    // 0x140d400e2: mov r8, rsi
    r8 = v4557;

    // 0x140d400e5: xor r8, rdx
    r8 = t105;

    // 0x140d400e8: imul r8, rdx
    r8 = t106;

    // 0x140d400ec: mov rcx, r8
    rcx = v4684;

    // 0x140d400ef: shr rcx, 0x3c
    rcx = t107;

    // 0x140d400f3: mov r9, r8
    r9 = v4684;

    // 0x140d400f6: shr r9, 0x20
    r9 = t108;

    // 0x140d400fa: shr r9, cl
    r9 = t109;

    // 0x140d40107: xor rcx, rax
    rcx = t110;

    // 0x140d4010a: xor r9, r8
    r9 = t111;

    // 0x140d4010d: imul r9, rdx
    r9 = t112;

    // 0x140d40111: xor r9, r12
    r9 = t113;

    // 0x140d4011e: xor rax, r9
    rax = t114;

    // 0x140d40121: or rax, rcx
    rax = t115;

    // 0x140d4012e: xor rsi, rdx
    rsi = t116;

    // 0x140d40131: imul rsi, rdx
    rsi = t117;

    // 0x140d40135: mov rcx, rsi
    rcx = v4765;

    // 0x140d40138: shr rcx, 0x3c
    rcx = t118;

    // 0x140d4013c: mov r8, rsi
    r8 = v4765;

    // 0x140d4013f: shr r8, 0x20
    r8 = t119;

    // 0x140d40143: shr r8, cl
    r8 = t120;

    // 0x140d40146: xor r8, rsi
    r8 = t121;

    // 0x140d40149: imul r8, rdx
    r8 = t122;

    // 0x140d4014d: xor r8, r12
    r8 = t123;

    // 0x140d4015a: xor rcx, r8
    rcx = t124;

    // 0x140d4015d: or rcx, rax
    rcx = t125;

    // 0x140d40160: not bl
    rbx = t126;

    // 0x140d40162: setne al
    rax = t127;

    // 0x140d40165: and al, bl
    rax = t128;

    // 0x140d40167: and dil, al
    rdi = t129;

    // 0x140d4016a: xor dil, al
    rdi = t130;

    // 0x140d4016d: movzx eax, dil
    rax = t131;

    // 0x140d40171: imul r14d, eax
    r14 = t132;

    // 0x140d40175: mov rdx, rax
    rdx = v4855;

    // 0x140d4017f: mov rax, qword ptr [rbp - 0x58]
    rax = v4239;

    // 0x140d40183: add eax, r14d
    rax = t133;

    // 0x140d40186: add eax, 0x344e
    rax = t134;

    // 0x140d401a4: mov r11, qword ptr [rbp - 0x20]
    r11 = v3766;

    // 0x140d401b8: mov r15, qword ptr [rbp - 0x28]
    r15 = v4195;

    // 0x140d401bc: imul rcx, r15
    rcx = t135;

    // 0x140d401c0: mov r9, qword ptr [rbp - 0x10]
    r9 = v3747;

    // 0x140d401c4: add rcx, r9
    rcx = t136;

    // 0x140d401c7: mov r12, qword ptr [rbp - 0x40]
    r12 = v3541;

    // 0x140d401cf: add r10d, 0x10004
    r10 = t137;

    // 0x140d401d6: imul r10d, edx
    r10 = t138;

    // 0x140d401da: add r10d, -2
    r10 = t139;

    // 0x140d4021a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2942;

    // 0x140d40225: mov r14, qword ptr [rbp - 0x18]
    r14 = v2962;

    // 0x140d40229: imul rdi, r14
    rdi = v5029;

    // 0x140d40234: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2862;

    // 0x140d4023e: imul rdx, r15
    rdx = t140;

    // 0x140d40248: add rsi, rdx
    rsi = t141;

    // 0x140d40255: add rax, rsi
    rax = v5085;

    // 0x140d40258: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3041;

    // 0x140d4025c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3158;

    // 0x140d40263: sub rdx, rsi
    rdx = t142;

    // 0x140d4026a: mov r8, r12
    r8 = v4947;

    // 0x140d4026d: add rdx, rsi
    rdx = v5107;

    // 0x140d4029f: mov r12, r11
    r12 = v4911;

    // 0x140d402a6: imul rax, r15
    rax = t143;

    // 0x140d402aa: add rax, r9
    rax = t144;

    // 0x140d40306: imul rdi, r14
    rdi = v5266;

    // 0x140d4030a: imul rdx, r15
    rdx = t145;

    // 0x140d40314: add rsi, rdx
    rsi = t146;

    // 0x140d40321: add rax, rsi
    rax = v5308;

    // 0x140d40338: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3132;

    // 0x140d4033f: sub rdx, rdi
    rdx = t147;

    // 0x140d4034c: add rsi, rdx
    rsi = t148;

    // 0x140d40353: add rsi, rdi
    rsi = v5348;

    // 0x140d40381: imul rdx, r15
    rdx = t149;

    // 0x140d40385: add rdx, r9
    rdx = t150;

    // 0x140d403d8: imul rdi, r14
    rdi = v5506;

    // 0x140d403dc: imul rdx, r15
    rdx = t151;

    // 0x140d403ea: add rsi, rdx
    rsi = t152;

    // 0x140d403ed: mov rdx, rcx
    rdx = v5039;

    // 0x140d403fa: add rax, rsi
    rax = v5561;

    // 0x140d403fd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3612;

    // 0x140d40404: mov r9, rdx
    r9 = v5551;

    // 0x140d40407: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3145;

    // 0x140d4040e: sub rcx, rdx
    rcx = t153;

    // 0x140d40415: add rcx, rdx
    rcx = v5593;

    // 0x140d40461: imul rdi, r14
    rdi = v5674;

    // 0x140d40465: imul rdx, r15
    rdx = t154;

    // 0x140d4046f: add rsi, rdx
    rsi = t155;

    // 0x140d40478: mov r14, r8
    r14 = v5121;

    // 0x140d4047f: add rax, rsi
    rax = v5716;

    // 0x140d404b3: mov rdx, rsi
    rdx = v5749;

    // 0x140d404b6: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3093;

    // 0x140d404bd: sub rdx, r8
    rdx = v5789;

    // 0x140d404c0: mov rsi, rdi
    rsi = v5770;

    // 0x140d404c3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3080;

    // 0x140d404ca: sbb rsi, rdi
    rsi = v5801;

    // 0x140d404d5: add rdx, r8
    rdx = v5791;

    // 0x140d40512: mov r15, r13
    r15 = v2805;

    // 0x140d40515: mov rdx, rsi
    rdx = v5875;

    // 0x140d40518: mov r10, rsi
    r10 = v5875;

    // 0x140d40532: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2881;

    // 0x140d4053a: mov rdx, rbx
    rdx = v5027;

    // 0x140d40540: sub rdx, rsi
    rdx = v5925;

    // 0x140d40553: add rax, rsi
    rax = v5951;

    // 0x140d40556: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2847;

    // 0x140d40561: add rax, rdi
    rax = v5959;

    // 0x140d40571: mov r11, qword ptr [rbp - 0x30]
    r11 = v3041;

    // 0x140d40575: sub rdx, r11
    rdx = t156;

    // 0x140d40582: add rsi, rdx
    rsi = t157;

    // 0x140d40589: add rsi, r11
    rsi = v5990;

    // 0x140d405a7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3067;

    // 0x140d405ae: mov rdx, r12
    rdx = v6044;

    // 0x140d405d8: add rax, rsi
    rax = v6066;

    // 0x140d405fc: mov r13, rbx
    r13 = v5027;

    // 0x140d405ff: mov rdx, rbx
    rdx = v5027;

    // 0x140d40605: sub rdx, rsi
    rdx = v6138;

    // 0x140d40618: add rax, rsi
    rax = v6164;

    // 0x140d4061f: add rax, rdi
    rax = v6172;

    // 0x140d40636: sub rdx, r11
    rdx = t158;

    // 0x140d40639: add rdx, r10
    rdx = t159;

    // 0x140d4064d: sub rsi, r11
    rsi = t160;

    // 0x140d40650: sub rsi, rdx
    rsi = v6242;

    // 0x140d4065d: add rdi, rsi
    rdi = t161;

    // 0x140d40660: add rdx, r11
    rdx = v5990;

    // 0x140d40667: mov rbx, r8
    rbx = v5967;

    // 0x140d4066a: add rdi, rdx
    rdi = v6268;

    // 0x140d40688: mov r10, r13
    r10 = v6134;

    // 0x140d4068b: mov rdx, r13
    rdx = v6134;

    // 0x140d406a5: add rax, rsi
    rax = v6338;

    // 0x140d406d1: mov rdx, r13
    rdx = v6134;

    // 0x140d406e8: mov r13, rcx
    r13 = v5917;

    // 0x140d406ee: add rax, rsi
    rax = v6415;

    // 0x140d4071a: mov rdx, r10
    rdx = v6312;

    // 0x140d40734: add rax, rsi
    rax = v6490;

    // 0x140d40760: mov rdx, r10
    rdx = v6312;

    // 0x140d4077a: add rax, rsi
    rax = v6565;

    // 0x140d407a6: mov rdx, r10
    rdx = v6312;

    // 0x140d407c0: add rax, rsi
    rax = v6640;

    // 0x140d407ec: mov rax, r10
    rax = v6312;

    // 0x140d40808: imul rsi, rax
    rsi = v6703;

    // 0x140d4082e: mov rsi, r10
    rsi = v6312;

    // 0x140d40841: imul rdi, rax
    rdi = v6767;

    // 0x140d4086d: mov rsi, r10
    rsi = v6312;

    // 0x140d40880: imul rdi, rax
    rdi = v6831;

    // 0x140d408ac: mov rsi, r10
    rsi = v6312;

    // 0x140d408bf: imul rdi, rax
    rdi = v6895;

    // 0x140d408eb: mov rsi, r10
    rsi = v6312;

    // 0x140d408fe: imul rdi, rax
    rdi = v6959;

    // 0x140d4092a: mov rsi, r10
    rsi = v6312;

    // 0x140d4093d: imul rdi, rax
    rdi = v7023;

    // 0x140d40941: mov r8, r9
    r8 = v5591;

    // 0x140d4096c: mov rdx, r9
    rdx = v5591;

    // 0x140d40989: mov rax, r12
    rax = v6044;

    // 0x140d4098c: mov r14, r12
    r14 = v6044;

    // 0x140d409b6: mov r12, rbx
    r12 = v6280;

    // 0x140d409bd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3747;

    // 0x140d409c1: sub rdx, rsi
    rdx = v7154;

    // 0x140d409c4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4195;

    // 0x140d409c8: imul rdi, rbx
    rdi = t162;

    // 0x140d409cc: add rdi, rdx
    rdi = t163;

    // 0x140d409cf: add rsi, r11
    rsi = v7079;

    // 0x140d409d2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3541;

    // 0x140d409fc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3028;

    // 0x140d40a00: mov rdi, r11
    rdi = v7079;

    // 0x140d40a0a: add rdi, rdx
    rdi = v7224;

    // 0x140d40a0d: mov r11, rdi
    r11 = v7240;

    // 0x140d40a10: mov rdi, r8
    rdi = v7035;

    // 0x140d40a13: mov rdx, r8
    rdx = v7035;

    // 0x140d40a3d: mov r8, r12
    r8 = v7148;

    // 0x140d40a43: add r11, rsi
    r11 = v7248;

    // 0x140d40a46: sub rcx, rsi
    rcx = v7303;

    // 0x140d40a49: imul rax, rbx
    rax = t164;

    // 0x140d40a4d: mov r12, rbx
    r12 = v7164;

    // 0x140d40a50: add rcx, rax
    rcx = t165;

    // 0x140d40a57: mov r11, qword ptr [rcx + r11]
    r11 = t166;

    // 0x140d40a68: mov rax, r10
    rax = v6312;

    // 0x140d40a7b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7368;

    // 0x140d40a83: mov rcx, rdi
    rcx = v7250;

    // 0x140d40b1b: sub r10, rax
    r10 = v7533;

    // 0x140d40b22: imul rdi, r12
    rdi = t167;

    // 0x140d40b26: sub rdx, rax
    rdx = v7541;

    // 0x140d40b29: sub rdx, r10
    rdx = v7569;

    // 0x140d40b2c: add rdx, rdi
    rdx = t168;

    // 0x140d40b32: add rsi, rax
    rsi = v7593;

    // 0x140d40b35: add rsi, r10
    rsi = v7601;

    // 0x140d40b38: mov rdi, r9
    rdi = v7186;

    // 0x140d40b3f: add rsi, rdx
    rsi = v7609;

    // 0x140d40b63: mov r9, r11
    r9 = v7345;

    // 0x140d40b6d: sub r14, r11
    r14 = t169;

    // 0x140d40b70: add rcx, r14
    rcx = t170;

    // 0x140d40b80: add rdx, r14
    rdx = t171;

    // 0x140d40b87: sub rdx, rcx
    rdx = v7699;

    // 0x140d40b94: add r11, rdx
    r11 = t172;

    // 0x140d40b97: add rcx, r9
    rcx = v7661;

    // 0x140d40b9e: add r11, rcx
    r11 = v7729;

    // 0x140d40bab: mov r10, qword ptr [rbp - 0x78]
    r10 = v3054;

    // 0x140d40baf: mov rdi, r10
    rdi = v7751;

    // 0x140d40bb2: xor rdi, rax
    rdi = t173;

    // 0x140d40bb5: imul rdi, rax
    rdi = t174;

    // 0x140d40bb9: mov rcx, rdi
    rcx = v7762;

    // 0x140d40bbc: shr rcx, 0x3c
    rcx = t175;

    // 0x140d40bc0: mov rdx, rdi
    rdx = v7762;

    // 0x140d40bc3: shr rdx, 0x20
    rdx = t176;

    // 0x140d40bc7: shr rdx, cl
    rdx = t177;

    // 0x140d40bd4: mov r9, r10
    r9 = v7751;

    // 0x140d40bd7: mov r14, r10
    r14 = v7751;

    // 0x140d40bda: xor r9, r8
    r9 = t178;

    // 0x140d40bdd: imul r9, r8
    r9 = t179;

    // 0x140d40be1: mov rcx, r9
    rcx = v7804;

    // 0x140d40be4: shr rcx, 0x3c
    rcx = t180;

    // 0x140d40be8: mov r10, r9
    r10 = v7804;

    // 0x140d40beb: shr r10, 0x20
    r10 = t181;

    // 0x140d40bef: shr r10, cl
    r10 = t182;

    // 0x140d40bf2: xor rdx, rdi
    rdx = t183;

    // 0x140d40bf5: imul rdx, rax
    rdx = t184;

    // 0x140d40bf9: xor r10, r9
    r10 = t185;

    // 0x140d40bfc: imul r10, r8
    r10 = t186;

    // 0x140d40c00: xor r10, rdx
    r10 = t187;

    // 0x140d40c0d: add rsi, r10
    rsi = t188;

    // 0x140d40c1a: mov r8, r14
    r8 = v7795;

    // 0x140d40c1d: xor r8, rdi
    r8 = t189;

    // 0x140d40c20: imul r8, rdi
    r8 = t190;

    // 0x140d40c24: mov rcx, r8
    rcx = v7883;

    // 0x140d40c27: shr rcx, 0x3c
    rcx = t191;

    // 0x140d40c2b: mov r9, r8
    r9 = v7883;

    // 0x140d40c2e: shr r9, 0x20
    r9 = t192;

    // 0x140d40c32: shr r9, cl
    r9 = t193;

    // 0x140d40c35: xor r9, r8
    r9 = t194;

    // 0x140d40c38: imul r9, rdi
    r9 = t195;

    // 0x140d40c3c: xor r9, rdx
    r9 = t196;

    // 0x140d40c49: xor r8, r9
    r8 = t197;

    // 0x140d40c56: mov r9, r14
    r9 = v7795;

    // 0x140d40c59: xor r9, rdi
    r9 = t198;

    // 0x140d40c5c: imul r9, rdi
    r9 = t199;

    // 0x140d40c60: mov rcx, r9
    rcx = v7950;

    // 0x140d40c63: shr rcx, 0x3c
    rcx = t200;

    // 0x140d40c67: mov r10, r9
    r10 = v7950;

    // 0x140d40c6a: shr r10, 0x20
    r10 = t201;

    // 0x140d40c6e: shr r10, cl
    r10 = t202;

    // 0x140d40c71: xor r10, r9
    r10 = t203;

    // 0x140d40c74: imul r10, rdi
    r10 = t204;

    // 0x140d40c78: xor r10, rdx
    r10 = t205;

    // 0x140d40c85: xor rcx, r10
    rcx = t206;

    // 0x140d40c8a: or rcx, r8
    rcx = t207;

    // 0x140d40c8d: sete dil
    rdi = t208;

    // 0x140d40c9b: mov r9, r14
    r9 = v7795;

    // 0x140d40c9e: xor r9, r8
    r9 = t209;

    // 0x140d40ca1: imul r9, r8
    r9 = t210;

    // 0x140d40ca5: mov rcx, r9
    rcx = v8033;

    // 0x140d40ca8: shr rcx, 0x3c
    rcx = t211;

    // 0x140d40cac: mov r10, r9
    r10 = v8033;

    // 0x140d40caf: shr r10, 0x20
    r10 = t212;

    // 0x140d40cb3: shr r10, cl
    r10 = t213;

    // 0x140d40cb6: xor r10, r9
    r10 = t214;

    // 0x140d40cb9: imul r10, r8
    r10 = t215;

    // 0x140d40cbd: xor r10, rdx
    r10 = t216;

    // 0x140d40ccf: sete al
    rax = t217;

    // 0x140d40cdc: mov r12, qword ptr [rbp - 0x98]
    r12 = v3015;

    // 0x140d40ce3: mov r9, r12
    r9 = v8101;

    // 0x140d40ce6: xor r9, r8
    r9 = t218;

    // 0x140d40ce9: imul r9, r8
    r9 = t219;

    // 0x140d40ced: mov rcx, r9
    rcx = v8112;

    // 0x140d40cf0: shr rcx, 0x3c
    rcx = t220;

    // 0x140d40cf4: mov rdx, r9
    rdx = v8112;

    // 0x140d40cf7: shr rdx, 0x20
    rdx = t221;

    // 0x140d40cfb: shr rdx, cl
    rdx = t222;

    // 0x140d40cfe: and eax, edi
    rax = t223;

    // 0x140d40d07: xor rdx, r9
    rdx = t224;

    // 0x140d40d0a: imul rdx, r8
    rdx = t225;

    // 0x140d40d18: mov r8, r12
    r8 = v8101;

    // 0x140d40d1b: xor r8, rdi
    r8 = t226;

    // 0x140d40d1e: imul r8, rdi
    r8 = t227;

    // 0x140d40d22: mov rcx, r8
    rcx = v8182;

    // 0x140d40d25: shr rcx, 0x3c
    rcx = t228;

    // 0x140d40d29: mov r9, r8
    r9 = v8182;

    // 0x140d40d2c: shr r9, 0x20
    r9 = t229;

    // 0x140d40d30: shr r9, cl
    r9 = t230;

    // 0x140d40d33: xor r9, r8
    r9 = t231;

    // 0x140d40d36: imul r9, rdi
    r9 = t232;

    // 0x140d40d3a: xor r9, rdx
    r9 = t233;

    // 0x140d40d47: xor rdi, r9
    rdi = t234;

    // 0x140d40d54: mov r10, r12
    r10 = v8101;

    // 0x140d40d57: xor r10, r9
    r10 = t235;

    // 0x140d40d5a: imul r10, r9
    r10 = t236;

    // 0x140d40d5e: mov rcx, r10
    rcx = v8249;

    // 0x140d40d61: shr rcx, 0x3c
    rcx = t237;

    // 0x140d40d65: mov r8, r10
    r8 = v8249;

    // 0x140d40d68: shr r8, 0x20
    r8 = t238;

    // 0x140d40d6c: shr r8, cl
    r8 = t239;

    // 0x140d40d6f: xor r8, r10
    r8 = t240;

    // 0x140d40d72: imul r8, r9
    r8 = t241;

    // 0x140d40d76: xor r8, rdx
    r8 = t242;

    // 0x140d40d83: mov r10, r12
    r10 = v8101;

    // 0x140d40d86: xor r10, r9
    r10 = t243;

    // 0x140d40d89: imul r10, r9
    r10 = t244;

    // 0x140d40d8d: mov rcx, r10
    rcx = v8307;

    // 0x140d40d90: shr rcx, 0x3c
    rcx = t245;

    // 0x140d40d94: mov r14, r10
    r14 = v8307;

    // 0x140d40d97: shr r14, 0x20
    r14 = t246;

    // 0x140d40d9b: shr r14, cl
    r14 = t247;

    // 0x140d40da8: xor rcx, r8
    rcx = t248;

    // 0x140d40dab: or rcx, rdi
    rcx = t249;

    // 0x140d40dae: xor r14, r10
    r14 = t250;

    // 0x140d40db1: imul r14, r9
    r14 = t251;

    // 0x140d40db5: xor r14, rdx
    r14 = t252;

    // 0x140d40dc2: xor rdi, r14
    rdi = t253;

    // 0x140d40dc5: imul rsi, rax
    rsi = t254;

    // 0x140d40ddd: sub r8, rsi
    r8 = t255;

    // 0x140d40de6: or rdi, rcx
    rdi = t256;

    // 0x140d40df6: sete al
    rax = t257;

    // 0x140d40e03: mov r9, r12
    r9 = v8101;

    // 0x140d40e06: xor r9, rdi
    r9 = t258;

    // 0x140d40e09: imul r9, rdi
    r9 = t259;

    // 0x140d40e0d: mov rcx, r9
    rcx = v8450;

    // 0x140d40e10: shr rcx, 0x3c
    rcx = t260;

    // 0x140d40e14: mov r10, r9
    r10 = v8450;

    // 0x140d40e17: shr r10, 0x20
    r10 = t261;

    // 0x140d40e1b: shr r10, cl
    r10 = t262;

    // 0x140d40e2c: mov rcx, rax
    rcx = v8437;

    // 0x140d40e36: xor r10, r9
    r10 = t263;

    // 0x140d40e39: imul r10, rdi
    r10 = t264;

    // 0x140d40e3d: xor r10, rdx
    r10 = t265;

    // 0x140d40e47: add r8, rsi
    r8 = v8379;

    // 0x140d40e4a: mov rax, r10
    rax = v8531;

    // 0x140d40e4d: sub rax, r8
    rax = t266;

    // 0x140d40e5a: add r10, rax
    r10 = t267;

    // 0x140d40e61: add r10, r8
    r10 = v8549;

    // 0x140d40e6e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7192;

    // 0x140d40e72: mov rsi, rdi
    rsi = v8591;

    // 0x140d40e75: xor rsi, rdx
    rsi = v8589;

    // 0x140d40e7c: mov rcx, rsi
    rcx = v8602;

    // 0x140d40e83: mov rax, rsi
    rax = v8602;

    // 0x140d40e97: mov r9, rdi
    r9 = v8591;

    // 0x140d40e9a: xor r9, r8
    r9 = v8631;

    // 0x140d40ea1: mov rcx, r9
    rcx = v8642;

    // 0x140d40ea8: mov r14, r9
    r14 = v8642;

    // 0x140d40ed0: mov r9, rcx
    r9 = v8702;

    // 0x140d40ee4: mov rsi, rdi
    rsi = v8591;

    // 0x140d40ee7: mov rbx, rdi
    rbx = v8591;

    // 0x140d40eea: xor rsi, rdx
    rsi = v8722;

    // 0x140d40ef1: mov rcx, rsi
    rcx = v8735;

    // 0x140d40ef8: mov r8, rsi
    r8 = v8735;

    // 0x140d40f27: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2847;

    // 0x140d40f31: mov rsi, r10
    rsi = v8581;

    // 0x140d40f34: neg rsi
    rsi = t268;

    // 0x140d40f41: sub rdx, r10
    rdx = t269;

    // 0x140d40f4f: mov rcx, r9
    rcx = v8709;

    // 0x140d40f63: mov r9, rbx
    r9 = v8726;

    // 0x140d40f66: xor r9, r8
    r9 = v8872;

    // 0x140d40f6d: mov rcx, r9
    rcx = v8883;

    // 0x140d40f74: mov r13, r9
    r13 = v8883;

    // 0x140d40f7b: shr r13, cl
    r13 = v8898;

    // 0x140d40fa4: mov rdi, rcx
    rdi = v8964;

    // 0x140d40fb1: mov r13, rbx
    r13 = v8726;

    // 0x140d40fb4: xor r13, r8
    r13 = v8968;

    // 0x140d40fbb: mov rcx, r13
    rcx = v8979;

    // 0x140d40fc2: mov rbx, r13
    rbx = v8979;

    // 0x140d40fc9: shr rbx, cl
    rbx = v8994;

    // 0x140d40fe7: mov r14, rsi
    r14 = v8826;

    // 0x140d40fea: sub r14, rdx
    r14 = v9057;

    // 0x140d40ff7: add rax, r14
    rax = t270;

    // 0x140d40ffa: add rax, rbx
    rax = t271;

    // 0x140d41001: sub rsi, rdx
    rsi = v8826;

    // 0x140d41004: sub rsi, rax
    rsi = v9089;

    // 0x140d41011: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3643;

    // 0x140d41018: xor rdi, r8
    rdi = t272;

    // 0x140d4101b: imul rdi, r8
    rdi = t273;

    // 0x140d4101f: mov rcx, rdi
    rcx = v9116;

    // 0x140d41022: shr rcx, 0x3c
    rcx = t274;

    // 0x140d41026: mov r13, rdi
    r13 = v9116;

    // 0x140d41029: shr r13, 0x20
    r13 = t275;

    // 0x140d4102d: shr r13, cl
    r13 = t276;

    // 0x140d4103a: add rcx, rsi
    rcx = t277;

    // 0x140d4103d: xor r13, rdi
    r13 = t278;

    // 0x140d41040: imul r13, r8
    r13 = t279;

    // 0x140d41044: xor r13, qword ptr [rbp - 0x48]
    r13 = t280;

    // 0x140d41048: add r13, r14
    r13 = t281;

    // 0x140d4104e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3541;

    // 0x140d41061: sub r13, rcx
    r13 = v9173;

    // 0x140d41064: sub r13, rax
    r13 = v9209;

    // 0x140d41071: add rsi, r13
    rsi = t282;

    // 0x140d41074: add r10, qword ptr [rbp - 0x120]
    r10 = t283;

    // 0x140d4107b: add r10, rdx
    r10 = v9235;

    // 0x140d4107e: add r10, rax
    r10 = v9243;

    // 0x140d41081: add r10, rcx
    r10 = v9251;

    // 0x140d41084: mov rax, qword ptr [rbp - 0x28]
    rax = v4195;

    // 0x140d41092: add r10, rsi
    r10 = v9259;

    // 0x140d41095: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3002;

    // 0x140d4109c: mov eax, r15d
    rax = t284;

    // 0x140d4109f: and eax, 0xf847914
    rax = t285;

    // 0x140d410a4: add eax, eax
    rax = t286;

    // 0x140d410ab: lea r8d, [r15 + rsi]
    r8 = t287;

    // 0x140d410b5: and r8d, r9d
    r8 = t288;

    // 0x140d410b8: neg eax
    rax = t289;

    // 0x140d410ba: lea edx, [r15 + rax]
    rdx = t290;

    // 0x140d410be: add edx, 0x1f847914
    rdx = t291;

    // 0x140d410c4: and edx, r9d
    rdx = t292;

    // 0x140d410c7: mov r14, r15
    r14 = v9299;

    // 0x140d410ca: shr r14, 0x1d
    r14 = t293;

    // 0x140d410d3: setb cl
    rcx = t294;

    // 0x140d410db: seta sil
    rsi = t295;

    // 0x140d410e9: mov rax, qword ptr [rbp - 0x88]
    rax = v7623;

    // 0x140d410f4: mov r8d, r15d
    r8 = t296;

    // 0x140d410f7: shr r8d, 0x1c
    r8 = t297;

    // 0x140d410fb: and r8d, 1
    r8 = t298;

    // 0x140d410ff: lea ebx, [r8 + r14*2]
    rbx = t299;

    // 0x140d41103: add r14d, ecx
    r14 = t300;

    // 0x140d41106: and ebx, 0x1e8f6f3f
    rbx = t301;

    // 0x140d41112: lea r13d, [r14 + r8]
    r13 = t302;

    // 0x140d41116: mov r11d, r13d
    r11 = t302;

    // 0x140d41119: and r11d, r9d
    r11 = t303;

    // 0x140d4111c: sub r13d, esi
    r13 = t304;

    // 0x140d4111f: sub r13d, ebx
    r13 = t305;

    // 0x140d41122: and r9d, r13d
    r9 = t306;

    // 0x140d41125: shl r13, 0x1d
    r13 = t307;

    // 0x140d41129: or rdx, r13
    rdx = t308;

    // 0x140d4112c: mov r13, r15
    r13 = v9299;

    // 0x140d4112f: shr r13, 0x3a
    r13 = t309;

    // 0x140d41133: lea eax, [r12 + r12]
    rax = t310;

    // 0x140d41137: lea edi, [rax + r13]
    rdi = t311;

    // 0x140d4113b: and al, r13b
    rax = t312;

    // 0x140d4113e: sub dil, al
    rdi = t313;

    // 0x140d41144: setb al
    rax = t314;

    // 0x140d4114e: sete r8b
    r8 = t315;

    // 0x140d41152: and cl, r8b
    rcx = t316;

    // 0x140d41155: or cl, al
    rcx = t317;

    // 0x140d4115a: seta al
    rax = t318;

    // 0x140d4115d: add ebx, esi
    rbx = t319;

    // 0x140d4115f: neg ebx
    rbx = t320;

    // 0x140d41167: sete bl
    rbx = t321;

    // 0x140d4116a: and sil, bl
    rsi = t322;

    // 0x140d4116d: or sil, al
    rsi = t323;

    // 0x140d41177: lea eax, [rdi + rdi]
    rax = t324;

    // 0x140d4117a: and al, 0xe
    rax = t325;

    // 0x140d4117c: or al, sil
    rax = t326;

    // 0x140d4117f: add cl, dil
    rcx = t327;

    // 0x140d41182: sub cl, al
    rcx = t328;

    // 0x140d41184: add cl, 0x27
    rcx = t329;

    // 0x140d41187: movzx eax, cl
    rax = t330;

    // 0x140d4118a: shl rax, 0x3a
    rax = t331;

    // 0x140d41198: and rdx, rcx
    rdx = t332;

    // 0x140d4119b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3158;

    // 0x140d411a2: sub rdx, rcx
    rdx = t333;

    // 0x140d411a5: add rdx, rax
    rdx = t334;

    // 0x140d411a8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8385;

    // 0x140d411b0: add rdx, rcx
    rdx = v9703;

    // 0x140d411b3: mov rax, qword ptr [rbp - 0x18]
    rax = v8844;

    // 0x140d411b7: or rax, qword ptr [rbp - 0x38]
    rax = v9010;

    // 0x140d411bf: mov r11, qword ptr [rbp - 0x48]
    r11 = v9192;

    // 0x140d411c3: mov rcx, r11
    rcx = v9755;

    // 0x140d411c6: mov r13, qword ptr [rbp - 0x20]
    r13 = v8502;

    // 0x140d411ca: or rcx, r13
    rcx = v9759;

    // 0x140d411cd: or rcx, rax
    rcx = v9737;

    // 0x140d411d0: mov rdi, rcx
    rdi = v9768;

    // 0x140d411d3: mov r8, qword ptr [rbp - 0x138]
    r8 = v5882;

    // 0x140d411e3: mov r14, qword ptr [rbp - 0x10]
    r14 = v7192;

    // 0x140d411ea: sub r15, rdx
    r15 = t335;

    // 0x140d411f8: sub r14, rdx
    r14 = t336;

    // 0x140d411fb: add rdx, r15
    rdx = v9727;

    // 0x140d411fe: sub r14, r15
    r14 = v9828;

    // 0x140d41201: mov r9, qword ptr [rbp - 0x28]
    r9 = v9269;

    // 0x140d41209: add r14, rdx
    r14 = v9836;

    // 0x140d41219: mov r15, r8
    r15 = v9777;

    // 0x140d41229: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3119;

    // 0x140d41230: sub r12, rcx
    r12 = t337;

    // 0x140d41233: or rdi, rsi
    rdi = v9721;

    // 0x140d41241: xor rax, qword ptr [rbp - 0xc0]
    rax = t338;

    // 0x140d41248: sub rax, rcx
    rax = t339;

    // 0x140d4124b: sub rax, r12
    rax = v9926;

    // 0x140d4124e: add r12, rcx
    r12 = v9887;

    // 0x140d41251: mov rdx, r9
    rdx = v9852;

    // 0x140d41258: add rax, r12
    rax = v9942;

    // 0x140d4125b: mov r9, qword ptr [rbp - 0x148]
    r9 = v8946;

    // 0x140d41266: mov rdi, qword ptr [rbp - 0x168]
    rdi = v7055;

    // 0x140d4126d: mov r8, qword ptr [rbp - 0x68]
    r8 = v3028;

    // 0x140d41271: sub r8, rdi
    r8 = v9975;

    // 0x140d41274: or rdx, r11
    rdx = v9755;

    // 0x140d412a4: lea r10, [r9 + r10 + 0xad6f8]
    r10 = t340;

    // 0x140d412b0: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v2673;

    // 0x140d412c5: setne al
    rax = t341;

    // 0x140d412c8: or al, cl
    rax = t341;

    // 0x140d412ca: and al, sil
    rax = t341;

    // 0x140d412d0: or rcx, rdx
    rcx = v10107;

    // 0x140d412de: mov rax, r8
    rax = v9977;

    // 0x140d412e1: imul rax, rcx
    rax = v10138;

    // 0x140d412e5: add rax, rdi
    rax = v10140;

    // 0x140d412fa: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v3437;

    // 0x140d4130e: mov rax, qword ptr [rbp - 0x30]
    rax = v3041;

    // 0x140d41312: add rax, r10
    rax = t342;

    // 0x140d41315: add rax, rcx
    rax = t343;

    // 0x140d41318: or rbx, qword ptr [rbp - 0x118]
    rbx = v2911;

    // 0x140d4131f: or rbx, r13
    rbx = v10202;

    // 0x140d41322: mov r14, rbx
    r14 = v10209;

    // 0x140d41325: imul r14, rax
    r14 = v10194;

    // 0x140d41329: mov rsi, rcx
    rsi = v10174;

    // 0x140d4132c: sub rsi, r14
    rsi = t344;

    // 0x140d4132f: add rsi, r10
    rsi = t345;

    // 0x140d41339: add rsi, qword ptr [rbp - 0x10]
    rsi = v10232;

    // 0x140d4133d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9737;

    // 0x140d41345: sub rax, r14
    rax = t346;

    // 0x140d41348: sub rax, rsi
    rax = v10262;

    // 0x140d4134f: sub rcx, r14
    rcx = t347;

    // 0x140d41352: sub rcx, rsi
    rcx = v10282;

    // 0x140d41355: sub rcx, rax
    rcx = v10290;

    // 0x140d41362: add r10, rcx
    r10 = t348;

    // 0x140d4136c: add r8, r14
    r8 = t349;

    // 0x140d4136f: add r8, rsi
    r8 = v10324;

    // 0x140d41372: add r8, rax
    r8 = v10332;

    // 0x140d4137f: add rax, r8
    rax = t350;

    // 0x140d41387: add rax, r10
    rax = v10350;

    // 0x140d4138f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3197;

    // 0x140d41396: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3054;

    // 0x140d4139a: sub rsi, rcx
    rsi = t351;

    // 0x140d4139d: mov rax, rbx
    rax = v10209;

    // 0x140d413a0: imul rax, rsi
    rax = v10385;

    // 0x140d413a4: sub rsi, rax
    rsi = t352;

    // 0x140d413a7: add rax, rcx
    rax = t353;

    // 0x140d413aa: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6989;

    // 0x140d413b1: sub rcx, rax
    rcx = t354;

    // 0x140d413b8: add rax, rcx
    rax = v10407;

    // 0x140d413bb: sub rsi, rcx
    rsi = v10399;

    // 0x140d413c2: add rsi, rax
    rsi = v10429;

    // 0x140d413c9: mov rax, qword ptr [rbp - 0x170]
    rax = v7400;

    // 0x140d413d0: mov r8, rax
    r8 = v10468;

    // 0x140d413e8: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3093;

    // 0x140d413f2: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3080;

    // 0x140d4140c: mov rax, qword ptr [rbp - 0x118]
    rax = v2911;

    // 0x140d4141c: or rdx, qword ptr [rbp - 0x20]
    rdx = v10541;

    // 0x140d41420: mov r14, rdx
    r14 = v10548;

    // 0x140d41427: imul rdx, r9
    rdx = v10514;

    // 0x140d4142b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2847;

    // 0x140d4143b: sbb rcx, r14
    rcx = v10484;

    // 0x140d41443: add r8, r10
    r8 = v10581;

    // 0x140d41450: adc rcx, r10
    rcx = v10589;

    // 0x140d4145d: mov r10, rcx
    r10 = v10635;

    // 0x140d41464: mov eax, dword ptr [rbp - 0xcc]
    rax = t355;

    // 0x140d4146a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3541;

    // 0x140d4146e: and al, sil
    rax = t356;

    // 0x140d41471: and al, byte ptr [rbp - 1]
    rax = t356;

    // 0x140d41477: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3896;

    // 0x140d41493: sbb rdi, r14
    rdi = v10522;

    // 0x140d41496: sub r9, r8
    r9 = v10704;

    // 0x140d41499: sbb rdi, r10
    rdi = v10712;

    // 0x140d414ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10449;

    // 0x140d414b8: add rdx, r8
    rdx = v10641;

    // 0x140d414be: add rdx, r9
    rdx = v10740;

    // 0x140d414d4: mov r8, qword ptr [rbp - 0x140]
    r8 = v9897;

    // 0x140d414e3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7192;

    // 0x140d414e7: mov rax, rdi
    rax = v10833;

    // 0x140d41505: mov rdx, rdi
    rdx = v10833;

    // 0x140d4150b: add rdx, qword ptr [rbp - 0x200]
    rdx = v3486;

    // 0x140d41516: add rdx, rax
    rdx = v10882;

    // 0x140d41519: sub rdx, r8
    rdx = v10897;

    // 0x140d4151c: mov rax, qword ptr [rbp - 0x208]
    rax = v3458;

    // 0x140d41523: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2862;

    // 0x140d4152d: add rax, r8
    rax = v10917;

    // 0x140d41530: mov rcx, rax
    rcx = v10925;

    // 0x140d41540: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9269;

    // 0x140d41548: add rax, rdx
    rax = v10937;

    // 0x140d41553: mov rax, qword ptr [rbp - 0x100]
    rax = v3106;

    // 0x140d4155a: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6194;

    // 0x140d41561: sub rcx, rax
    rcx = v10972;

    // 0x140d4156b: mov r14, qword ptr [rbp - 0x50]
    r14 = v8385;

    // 0x140d41581: sub r10, rcx
    r10 = v10998;

    // 0x140d41589: add r10, rcx
    r10 = v10992;

    // 0x140d41593: mov rsi, r10
    rsi = v11024;

    // 0x140d41596: sub rsi, rax
    rsi = v11032;

    // 0x140d41599: imul eax, dword ptr [rbp - 0x30], 0x4718bea3
    rax = t357;

    // 0x140d415a0: add rax, rsi
    rax = v11043;

    // 0x140d415a3: mov r13, qword ptr [rbp - 0x18]
    r13 = v9737;

    // 0x140d415ab: sub r10, rax
    r10 = v11024;

    // 0x140d415b8: add r8, r10
    r8 = v11069;

    // 0x140d415c8: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4282;

    // 0x140d415cf: sub rcx, r11
    rcx = t358;

    // 0x140d415dc: add r10, rcx
    r10 = t359;

    // 0x140d415df: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4497;

    // 0x140d415e6: shl rcx, 0x28
    rcx = t360;

    // 0x140d415ea: add r10, rcx
    r10 = t361;

    // 0x140d415ed: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v4855;

    // 0x140d415f4: imul rcx, r10
    rcx = t362;

    // 0x140d415f8: add r11, rsi
    r11 = v11081;

    // 0x140d415fb: add r11, rcx
    r11 = t363;

    // 0x140d415fe: add rdx, rax
    rdx = v11057;

    // 0x140d41601: sub r11, rax
    r11 = v11139;

    // 0x140d41604: mov r10, qword ptr [rbp - 0x48]
    r10 = v9192;

    // 0x140d4160c: add rdx, r8
    rdx = v11165;

    // 0x140d4160f: sub r11, r8
    r11 = v11155;

    // 0x140d4161c: add rax, r11
    rax = t364;

    // 0x140d41623: add rax, rdx
    rax = v11169;

    // 0x140d4162e: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5155;

    // 0x140d41638: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3119;

    // 0x140d4163f: sub rax, rcx
    rax = t365;

    // 0x140d41646: mov r11, rdi
    r11 = v10945;

    // 0x140d41649: add rax, rcx
    rax = v11228;

    // 0x140d41654: mov rax, qword ptr [rbp - 0xf0]
    rax = v3132;

    // 0x140d4165b: mov rcx, qword ptr [rbp - 0x188]
    rcx = v6861;

    // 0x140d41662: sub rax, rcx
    rax = v11263;

    // 0x140d41665: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10109;

    // 0x140d41669: imul rax, rsi
    rax = v11267;

    // 0x140d4166d: add rax, rcx
    rax = v11277;

    // 0x140d41678: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3002;

    // 0x140d41689: and rdx, rax
    rdx = t366;

    // 0x140d4168c: movzx eax, byte ptr [rbp - 0x88]
    rax = t367;

    // 0x140d41693: shl rax, 0x3a
    rax = t368;

    // 0x140d41697: or rdx, rax
    rdx = t369;

    // 0x140d4169a: mov rax, qword ptr [rbp - 0xc0]
    rax = v3145;

    // 0x140d416a1: sub rax, rdx
    rax = t370;

    // 0x140d416a4: imul rbx, rax
    rbx = v11330;

    // 0x140d416a8: add rdx, rbx
    rdx = t371;

    // 0x140d416ab: sub rax, rbx
    rax = t372;

    // 0x140d416ae: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6797;

    // 0x140d416b5: sub rcx, rdx
    rcx = t373;

    // 0x140d416bc: add rdx, rcx
    rdx = v11342;

    // 0x140d416bf: sub rax, rcx
    rax = v11350;

    // 0x140d416ca: add rax, rdx
    rax = v11372;

    // 0x140d416d5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3158;

    // 0x140d416dc: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6925;

    // 0x140d416e3: sub rax, rcx
    rax = v11411;

    // 0x140d416e6: imul rax, rsi
    rax = v11415;

    // 0x140d416ea: add rax, rcx
    rax = v11423;

    // 0x140d416f5: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3184;

    // 0x140d416fc: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5749;

    // 0x140d41703: sub rdx, rcx
    rdx = v11448;

    // 0x140d41706: mov rax, qword ptr [rbp - 0x218]
    rax = v3171;

    // 0x140d4170d: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v5770;

    // 0x140d41714: sbb rsi, rax
    rsi = v11460;

    // 0x140d41717: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10668;

    // 0x140d41726: add rdx, rcx
    rdx = v11446;

    // 0x140d4176a: add rdx, rax
    rdx = v11520;

    // 0x140d4177a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3197;

    // 0x140d41781: add rcx, rax
    rcx = t374;

    // 0x140d4178c: mov r8, qword ptr [rbp - 0x180]
    r8 = v7345;

    // 0x140d41793: add rax, r8
    rax = t375;

    // 0x140d41796: sub rax, rcx
    rax = v11592;

    // 0x140d41799: add rcx, rdx
    rcx = v11558;

    // 0x140d4179c: mov rdx, rcx
    rdx = v11608;

    // 0x140d417b0: add rcx, rax
    rcx = v11620;

    // 0x140d417bb: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2792;

    // 0x140d417c2: mov r9, qword ptr [rbp - 0x160]
    r9 = v8531;

    // 0x140d417c9: lea rax, [rsi + r9]
    rax = t376;

    // 0x140d417cd: mov rdx, r8
    rdx = v11590;

    // 0x140d417d0: sub rdx, rax
    rdx = t377;

    // 0x140d417dd: add rcx, rdx
    rcx = t378;

    // 0x140d417e4: add r9, rcx
    r9 = v11653;

    // 0x140d417f1: sub rdx, r9
    rdx = t379;

    // 0x140d417f4: add rcx, rax
    rcx = v11655;

    // 0x140d41801: add rax, rcx
    rax = t380;

    // 0x140d41804: mov r9, r10
    r9 = v11163;

    // 0x140d4180b: add rax, rdx
    rax = v11709;

    // 0x140d4184e: mov rdx, rsi
    rdx = v11651;

    // 0x140d41851: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3067;

    // 0x140d41868: add rcx, rax
    rcx = v11800;

    // 0x140d4187d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8142;

    // 0x140d41884: imul rax, rcx
    rax = t381;

    // 0x140d41892: imul rdx, rcx
    rdx = t382;

    // 0x140d418a0: add rcx, rdx
    rcx = t383;

    // 0x140d418a7: sub rdx, rcx
    rdx = v11837;

    // 0x140d418b4: lea rsi, [rdx + r8]
    rsi = t384;

    // 0x140d418bd: sub rdx, rsi
    rdx = v11855;

    // 0x140d418ca: add rdi, rdx
    rdi = t385;

    // 0x140d418d1: sub rdx, rdi
    rdx = v11871;

    // 0x140d418d4: add r8, rdx
    r8 = t386;

    // 0x140d418db: sub rdx, r8
    rdx = v11893;

    // 0x140d418de: mov r9, r8
    r9 = v11909;

    // 0x140d418eb: add r8, rdx
    r8 = t387;

    // 0x140d418f2: add rax, r10
    rax = t388;

    // 0x140d418f5: add rax, rcx
    rax = v11937;

    // 0x140d418f8: add rax, rsi
    rax = v11945;

    // 0x140d418fb: add rax, rdi
    rax = v11953;

    // 0x140d418fe: add rax, r9
    rax = v11961;

    // 0x140d41901: add rax, r8
    rax = v11969;

    // 0x140d4190e: add rcx, rax
    rcx = t389;

    // 0x140d41911: add rcx, qword ptr [rbp - 0x68]
    rcx = t390;

    // 0x140d4191c: pop rbp
    rbp = v2057;

    // 0x14047c89d: mov rsp, r12
    rsp = v10056;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9858;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9956;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10144;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10362;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10760;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10951;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11199;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11244;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11281;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11392;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11427;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047c8ad: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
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
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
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
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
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
    *(uint8_t*)0x7fff001feecf = t412;
    *(uint8_t*)0x7fff001feece = t413;
    *(uint8_t*)0x7fff001feecd = t414;
    *(uint8_t*)0x7fff001feecc = t415;
    *(uint8_t*)0x7fff001feecb = t416;
    *(uint8_t*)0x7fff001feeca = t417;
    *(uint8_t*)0x7fff001feec9 = t418;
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
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t426;
    *(uint8_t*)0x7fff001fef2e = t427;
    *(uint8_t*)0x7fff001fef2d = t428;
    *(uint8_t*)0x7fff001fef2c = t429;
    *(uint8_t*)0x7fff001fef2b = t430;
    *(uint8_t*)0x7fff001fef2a = t431;
    *(uint8_t*)0x7fff001fef29 = t432;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t433;
    *(uint8_t*)0x7fff001fef3e = t434;
    *(uint8_t*)0x7fff001fef3d = t435;
    *(uint8_t*)0x7fff001fef3c = t436;
    *(uint8_t*)0x7fff001fef3b = t437;
    *(uint8_t*)0x7fff001fef3a = t438;
    *(uint8_t*)0x7fff001fef39 = t439;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t440;
    *(uint8_t*)0x7fff001fef46 = t441;
    *(uint8_t*)0x7fff001fef45 = t442;
    *(uint8_t*)0x7fff001fef44 = t443;
    *(uint8_t*)0x7fff001fef43 = t444;
    *(uint8_t*)0x7fff001fef42 = t445;
    *(uint8_t*)0x7fff001fef41 = t446;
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
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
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
    *(uint8_t*)0x7fff001fef97 = t454;
    *(uint8_t*)0x7fff001fef96 = t455;
    *(uint8_t*)0x7fff001fef95 = t456;
    *(uint8_t*)0x7fff001fef94 = t457;
    *(uint8_t*)0x7fff001fef93 = t458;
    *(uint8_t*)0x7fff001fef92 = t459;
    *(uint8_t*)0x7fff001fef91 = t460;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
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

    // 0x14049b3b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a8f5e6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a8f5f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d3fa93: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d3faa2: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x96;
    *(uint8_t*)0x7fff001fed16 = 0x1a;
    *(uint8_t*)0x7fff001fed15 = 0xdb;
    *(uint8_t*)0x7fff001fed14 = 0x43;
    *(uint8_t*)0x7fff001fed13 = 0x82;
    *(uint8_t*)0x7fff001fed12 = 0x6b;
    *(uint8_t*)0x7fff001fed11 = 0x2d;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140d3fac8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8432953fdcd1b92f;

    // 0x140d3fadb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8432953fdcd1b930;

    // 0x140d3fae4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2847;

    // 0x140d3faff: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9edfe22745bff7ec;

    // 0x140d3fb05: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2881;

    // 0x140d3fb15: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9edfe22745bff7eb;

    // 0x140d3fb1e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2911;

    // 0x140d3fb55: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2962;

    // 0x140d3fb64: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t475;
    *(uint8_t*)0x7fff001fed3e = t476;
    *(uint8_t*)0x7fff001fed3d = t477;
    *(uint8_t*)0x7fff001fed3c = t478;
    *(uint8_t*)0x7fff001fed3b = t479;
    *(uint8_t*)0x7fff001fed3a = t480;
    *(uint8_t*)0x7fff001fed39 = t481;
    *(uint64_t*)0x7fff001fed38 = v3002;

    // 0x140d3fb70: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t482;
    *(uint8_t*)0x7fff001fed9e = t483;
    *(uint8_t*)0x7fff001fed9d = t484;
    *(uint8_t*)0x7fff001fed9c = t485;
    *(uint8_t*)0x7fff001fed9b = t486;
    *(uint8_t*)0x7fff001fed9a = t487;
    *(uint8_t*)0x7fff001fed99 = t488;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x140d3fb7c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3028;

    // 0x140d3fb85: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t489;
    *(uint8_t*)0x7fff001fee06 = t490;
    *(uint8_t*)0x7fff001fee05 = t491;
    *(uint8_t*)0x7fff001fee04 = t492;
    *(uint8_t*)0x7fff001fee03 = t493;
    *(uint8_t*)0x7fff001fee02 = t494;
    *(uint8_t*)0x7fff001fee01 = t495;
    *(uint64_t*)0x7fff001fee00 = v3041;

    // 0x140d3fb91: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t496;
    *(uint8_t*)0x7fff001fedbe = t497;
    *(uint8_t*)0x7fff001fedbd = t498;
    *(uint8_t*)0x7fff001fedbc = t499;
    *(uint8_t*)0x7fff001fedbb = t500;
    *(uint8_t*)0x7fff001fedba = t501;
    *(uint8_t*)0x7fff001fedb9 = t502;
    *(uint64_t*)0x7fff001fedb8 = v3054;

    // 0x140d3fb9d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x140d3fbac: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3080;

    // 0x140d3fbbb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3093;

    // 0x140d3fbca: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3106;

    // 0x140d3fbd9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t503;
    *(uint8_t*)0x7fff001fed2e = t504;
    *(uint8_t*)0x7fff001fed2d = t505;
    *(uint8_t*)0x7fff001fed2c = t506;
    *(uint8_t*)0x7fff001fed2b = t507;
    *(uint8_t*)0x7fff001fed2a = t508;
    *(uint8_t*)0x7fff001fed29 = t509;
    *(uint64_t*)0x7fff001fed28 = v3119;

    // 0x140d3fbe8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t510;
    *(uint8_t*)0x7fff001fed46 = t511;
    *(uint8_t*)0x7fff001fed45 = t512;
    *(uint8_t*)0x7fff001fed44 = t513;
    *(uint8_t*)0x7fff001fed43 = t514;
    *(uint8_t*)0x7fff001fed42 = t515;
    *(uint8_t*)0x7fff001fed41 = t516;
    *(uint64_t*)0x7fff001fed40 = v3132;

    // 0x140d3fbf7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t517;
    *(uint8_t*)0x7fff001fed76 = t518;
    *(uint8_t*)0x7fff001fed75 = t519;
    *(uint8_t*)0x7fff001fed74 = t520;
    *(uint8_t*)0x7fff001fed73 = t521;
    *(uint8_t*)0x7fff001fed72 = t522;
    *(uint8_t*)0x7fff001fed71 = t523;
    *(uint64_t*)0x7fff001fed70 = v3145;

    // 0x140d3fc06: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v3158;

    // 0x140d3fc15: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3171;

    // 0x140d3fc24: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3184;

    // 0x140d3fc33: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t531;
    *(uint8_t*)0x7fff001fed26 = t532;
    *(uint8_t*)0x7fff001fed25 = t533;
    *(uint8_t*)0x7fff001fed24 = t534;
    *(uint8_t*)0x7fff001fed23 = t535;
    *(uint8_t*)0x7fff001fed22 = t536;
    *(uint8_t*)0x7fff001fed21 = t537;
    *(uint64_t*)0x7fff001fed20 = v3197;

    // 0x140d3fc4c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed07 = t503;
    *(uint8_t*)0x7fff001fed06 = t504;
    *(uint8_t*)0x7fff001fed05 = t505;
    *(uint8_t*)0x7fff001fed04 = t506;
    *(uint8_t*)0x7fff001fed03 = t507;
    *(uint8_t*)0x7fff001fed02 = t508;
    *(uint8_t*)0x7fff001fed01 = t509;
    *(uint64_t*)0x7fff001fed00 = v3119;

    // 0x140d3fc84: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed07 = t489;
    *(uint8_t*)0x7fff001fed06 = t490;
    *(uint8_t*)0x7fff001fed05 = t491;
    *(uint8_t*)0x7fff001fed04 = t492;
    *(uint8_t*)0x7fff001fed03 = t493;
    *(uint8_t*)0x7fff001fed02 = t494;
    *(uint8_t*)0x7fff001fed01 = t495;
    *(uint64_t*)0x7fff001fed00 = v3041;

    // 0x140d3fc98: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v2942;

    // 0x140d3fcc3: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fed00 = v3028;

    // 0x140d3fcfb: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed07 = t496;
    *(uint8_t*)0x7fff001fed06 = t497;
    *(uint8_t*)0x7fff001fed05 = t498;
    *(uint8_t*)0x7fff001fed04 = t499;
    *(uint8_t*)0x7fff001fed03 = t500;
    *(uint8_t*)0x7fff001fed02 = t501;
    *(uint8_t*)0x7fff001fed01 = t502;
    *(uint64_t*)0x7fff001fed00 = v3054;

    // 0x140d3fd05: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2862;

    // 0x140d3fd0f: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0x80;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xe0;
    *(uint8_t*)0x7fff001fec41 = 0x10;
    *(uint64_t*)0x7fff001fec40 = v3437;

    // 0x140d3fd23: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x99;
    *(uint8_t*)0x7fff001fec2e = 0x5e;
    *(uint8_t*)0x7fff001fec2d = 0x60;
    *(uint8_t*)0x7fff001fec2c = 0x55;
    *(uint8_t*)0x7fff001fec2b = 0x75;
    *(uint8_t*)0x7fff001fec2a = 0x3a;
    *(uint8_t*)0x7fff001fec29 = 0x97;
    *(uint64_t*)0x7fff001fec28 = v3458;

    // 0x140d3fd3a: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0x80;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xe0;
    *(uint8_t*)0x7fff001fec31 = 0xf;
    *(uint64_t*)0x7fff001fec30 = v3486;

    // 0x140d3fd44: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = t538;
    *(uint8_t*)0x7fff001fec3e = t539;
    *(uint8_t*)0x7fff001fec3d = t540;
    *(uint8_t*)0x7fff001fec3c = t541;
    *(uint8_t*)0x7fff001fec3b = t542;
    *(uint8_t*)0x7fff001fec3a = t543;
    *(uint8_t*)0x7fff001fec39 = t544;
    *(uint64_t*)0x7fff001fec38 = v3505;

    // 0x140d3fd57: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4f06888a5ae42594;

    // 0x140d3fd60: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3541;

    // 0x140d3fdb2: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3612;

    // 0x140d3fdba: movzx ecx, word ptr [rcx + r10]
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x140d3fe27: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3747;

    // 0x140d3fe2e: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3766;

    // 0x140d3fe3f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t547;

    // 0x140d3fe46: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t548;
    *(uint8_t*)0x7fff001fee2f = t548;

    // 0x140d3fe7c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t549;
    *(uint8_t*)0x7fff001fedee = t550;
    *(uint8_t*)0x7fff001feded = t551;
    *(uint8_t*)0x7fff001fedec = t552;
    *(uint8_t*)0x7fff001fedeb = t553;
    *(uint8_t*)0x7fff001fedea = t554;
    *(uint8_t*)0x7fff001fede9 = t555;
    *(uint64_t*)0x7fff001fede8 = v3739;

    // 0x140d3fe8c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t556;

    // 0x140d3fe95: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3896;

    // 0x140d3fec8: mov edx, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x140d3fedd: cmp rdi, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x140d3fee4: mov ebx, esi
    *(bytes<0>*)<sym> = t559;

    // 0x140d3fee6: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t560;
    *(uint32_t*)0x7fff001fed64 = t559;

    // 0x140d3ff1e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t561;
    *(uint8_t*)0x7fff001fed96 = t562;
    *(uint8_t*)0x7fff001fed95 = t563;
    *(uint8_t*)0x7fff001fed94 = t564;
    *(uint8_t*)0x7fff001fed93 = t565;
    *(uint8_t*)0x7fff001fed92 = t566;
    *(uint8_t*)0x7fff001fed91 = t502;
    *(uint64_t*)0x7fff001fed90 = v3643;

    // 0x140d3ff9a: movzx eax, dl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x140d3ff9d: and eax, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x140d3ff9f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t570;
    *(uint8_t*)0x7fff001fee0e = t571;
    *(uint8_t*)0x7fff001fee0d = t572;
    *(uint8_t*)0x7fff001fee0c = t573;
    *(uint8_t*)0x7fff001fee0b = t574;
    *(uint8_t*)0x7fff001fee0a = t575;
    *(uint8_t*)0x7fff001fee09 = t576;
    *(uint64_t*)0x7fff001fee08 = v4195;

    // 0x140d3ffbd: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4239;

    // 0x140d3ffe0: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = t577;
    *(uint8_t*)0x7fff001fec56 = t578;
    *(uint8_t*)0x7fff001fec55 = t579;
    *(uint8_t*)0x7fff001fec54 = t580;
    *(uint8_t*)0x7fff001fec53 = t581;
    *(uint8_t*)0x7fff001fec52 = t582;
    *(uint8_t*)0x7fff001fec51 = t583;
    *(uint64_t*)0x7fff001fec50 = v4282;

    // 0x140d3ffe7: mov r14d, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x140d3ffea: sub r14d, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x140d3ffed: add r14d, 0xffffcbb2
    *(bytes<0>*)<sym> = t586;

    // 0x140d4001b: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xee;
    *(uint64_t*)0x7fff001fec68 = v2673;

    // 0x140d40028: cmp r12, rdi
    *(bytes<0>*)<sym> = t587;

    // 0x140d4002b: adc esi, 0
    *(bytes<0>*)<sym> = t588;

    // 0x140d4002e: cmp rdi, 1
    *(bytes<0>*)<sym> = t589;

    // 0x140d40032: adc esi, -1
    *(bytes<0>*)<sym> = t590;

    // 0x140d40035: sub esi, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x140d40042: cmp r9, rdx
    *(bytes<0>*)<sym> = t592;

    // 0x140d40048: adc r9d, 0
    *(bytes<0>*)<sym> = t593;

    // 0x140d4004c: shr r9d, 0x17
    *(bytes<0>*)<sym> = t594;

    // 0x140d40050: and r9d, 1
    *(bytes<0>*)<sym> = t595;

    // 0x140d40058: cmp r11, rax
    *(bytes<0>*)<sym> = t596;

    // 0x140d4005b: adc r8d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x140d4005e: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = t598;
    *(uint8_t*)0x7fff001fec4e = t599;
    *(uint8_t*)0x7fff001fec4d = t600;
    *(uint8_t*)0x7fff001fec4c = t601;
    *(uint8_t*)0x7fff001fec4b = t602;
    *(uint8_t*)0x7fff001fec4a = t603;
    *(uint8_t*)0x7fff001fec49 = t604;
    *(uint64_t*)0x7fff001fec48 = v4497;

    // 0x140d40068: shr edi, 0x17
    *(bytes<0>*)<sym> = t605;

    // 0x140d4006b: and edi, 1
    *(bytes<0>*)<sym> = t606;

    // 0x140d4016d: movzx eax, dil
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x140d40171: imul r14d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x140d40178: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t610;
    *(uint8_t*)0x7fff001fec5e = t611;
    *(uint8_t*)0x7fff001fec5d = t612;
    *(uint8_t*)0x7fff001fec5c = t613;
    *(uint8_t*)0x7fff001fec5b = t614;
    *(uint8_t*)0x7fff001fec5a = t615;
    *(uint8_t*)0x7fff001fec59 = t616;
    *(uint64_t*)0x7fff001fec58 = v4855;

    // 0x140d40183: add eax, r14d
    *(bytes<0>*)<sym> = t617;

    // 0x140d40186: add eax, 0x344e
    *(bytes<0>*)<sym> = t618;

    // 0x140d40192: mov word ptr [r15 + rsi], ax
    *(uint8_t*)0x7fff001fed01 = t619;
    *(uint16_t*)0x7fff001fed00 = t620;

    // 0x140d401cf: add r10d, 0x10004
    *(bytes<0>*)<sym> = t621;

    // 0x140d401d6: imul r10d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x140d401da: add r10d, -2
    *(bytes<0>*)<sym> = t623;

    // 0x140d401de: mov word ptr [rcx + rsi], r10w
    *(uint8_t*)0x7fff001fed01 = t624;
    *(uint16_t*)0x7fff001fed00 = t625;

    // 0x140d4027a: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fed07 = t626;
    *(uint8_t*)0x7fff001fed06 = t627;
    *(uint8_t*)0x7fff001fed05 = t628;
    *(uint8_t*)0x7fff001fed04 = t629;
    *(uint8_t*)0x7fff001fed03 = t630;
    *(uint8_t*)0x7fff001fed02 = t631;
    *(uint8_t*)0x7fff001fed01 = t632;
    *(uint64_t*)0x7fff001fed00 = v5123;

    // 0x140d40298: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x39;
    *(uint8_t*)0x7fff001fec66 = 0x3;
    *(uint8_t*)0x7fff001fec65 = 0xde;
    *(uint8_t*)0x7fff001fec64 = 0x6f;
    *(uint8_t*)0x7fff001fec63 = 0xa9;
    *(uint8_t*)0x7fff001fec62 = 0x58;
    *(uint8_t*)0x7fff001fec61 = 0x96;
    *(uint64_t*)0x7fff001fec60 = v5155;

    // 0x140d40331: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x55;
    *(uint8_t*)0x7fff001fec86 = 0xf3;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0x92;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0x50;
    *(uint8_t*)0x7fff001fec81 = 0x89;
    *(uint64_t*)0x7fff001fec80 = v5330;

    // 0x140d40360: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed07 = t633;
    *(uint8_t*)0x7fff001fed06 = t634;
    *(uint8_t*)0x7fff001fed05 = t635;
    *(uint8_t*)0x7fff001fed04 = t636;
    *(uint8_t*)0x7fff001fed03 = t637;
    *(uint8_t*)0x7fff001fed02 = t638;
    *(uint8_t*)0x7fff001fed01 = t639;
    *(uint64_t*)0x7fff001fed00 = v5372;

    // 0x140d40399: mov dword ptr [rdx + r11], eax
    *(uint32_t*)0x7fff001fed00 = 0x16a8bca8;

    // 0x140d403e3: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5041;

    // 0x140d40422: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed07 = t640;
    *(uint8_t*)0x7fff001fed06 = t641;
    *(uint8_t*)0x7fff001fed05 = t642;
    *(uint8_t*)0x7fff001fed04 = t643;
    *(uint8_t*)0x7fff001fed03 = t644;
    *(uint8_t*)0x7fff001fed02 = t645;
    *(uint8_t*)0x7fff001fed01 = t646;
    *(uint64_t*)0x7fff001fed00 = v5607;

    // 0x140d4049c: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x47;
    *(uint8_t*)0x7fff001fec76 = 0x3;
    *(uint8_t*)0x7fff001fec75 = 0xd6;
    *(uint8_t*)0x7fff001fec74 = 0x8f;
    *(uint8_t*)0x7fff001fec73 = 0xe8;
    *(uint8_t*)0x7fff001fec72 = 0x98;
    *(uint8_t*)0x7fff001fec71 = 0x85;
    *(uint64_t*)0x7fff001fec70 = v5749;

    // 0x140d404ac: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint64_t*)0x7fff001fec78 = v5770;

    // 0x140d4051b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xcf;
    *(uint8_t*)0x7fff001fec96 = 0x54;
    *(uint8_t*)0x7fff001fec95 = 0x4b;
    *(uint8_t*)0x7fff001fec94 = 0xb4;
    *(uint8_t*)0x7fff001fec93 = 0x5d;
    *(uint8_t*)0x7fff001fec92 = 0x92;
    *(uint8_t*)0x7fff001fec91 = 0x75;
    *(uint64_t*)0x7fff001fec90 = v5875;

    // 0x140d40596: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff04f = t647;
    *(uint8_t*)0x7fff001ff04e = t648;
    *(uint8_t*)0x7fff001ff04d = t649;
    *(uint8_t*)0x7fff001ff04c = t650;
    *(uint8_t*)0x7fff001ff04b = t651;
    *(uint8_t*)0x7fff001ff04a = t652;
    *(uint8_t*)0x7fff001ff049 = t653;
    *(uint64_t*)0x7fff001ff048 = v6014;

    // 0x140d4062f: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0xa1;
    *(uint8_t*)0x7fff001fec8e = 0xf;
    *(uint8_t*)0x7fff001fec8d = 0x1e;
    *(uint8_t*)0x7fff001fec8c = 0xdf;
    *(uint8_t*)0x7fff001fec8b = 0x97;
    *(uint8_t*)0x7fff001fec8a = 0x96;
    *(uint8_t*)0x7fff001fec89 = 0x49;
    *(uint64_t*)0x7fff001fec88 = v6194;

    // 0x140d40677: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001ff027 = t654;
    *(uint8_t*)0x7fff001ff026 = t655;
    *(uint8_t*)0x7fff001ff025 = t656;
    *(uint8_t*)0x7fff001ff024 = t657;
    *(uint8_t*)0x7fff001ff023 = t658;
    *(uint8_t*)0x7fff001ff022 = t659;
    *(uint8_t*)0x7fff001ff021 = t660;
    *(uint64_t*)0x7fff001ff020 = v6282;

    // 0x140d406c1: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x140d4070a: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x21;
    *(uint32_t*)0x7fff001ff040 = 0x21;

    // 0x140d40750: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x140d40796: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x7;
    *(uint32_t*)0x7fff001ff030 = 0x7;

    // 0x140d407dc: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x80;
    *(uint32_t*)0x7fff001ff028 = 0x80;

    // 0x140d40859: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6797;

    // 0x140d40898: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6861;

    // 0x140d408d7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6925;

    // 0x140d40916: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6989;

    // 0x140d40958: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7055;

    // 0x140d409de: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7192;

    // 0x140d40a96: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x1;
    *(uint8_t*)0x7fff001fecc6 = 0x20;
    *(uint8_t*)0x7fff001fecc5 = 0xb8;
    *(uint8_t*)0x7fff001fecc4 = 0xb2;
    *(uint8_t*)0x7fff001fecc3 = 0x10;
    *(uint8_t*)0x7fff001fecc2 = 0xe2;
    *(uint8_t*)0x7fff001fecc1 = 0x5a;
    *(uint64_t*)0x7fff001fecc0 = v7400;

    // 0x140d40aaa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x70;
    *(uint8_t*)0x7fff001fedd6 = 0x9b;
    *(uint8_t*)0x7fff001fedd5 = 0x26;
    *(uint8_t*)0x7fff001fedd4 = 0x98;
    *(uint8_t*)0x7fff001fedd3 = 0xea;
    *(uint8_t*)0x7fff001fedd2 = 0xe8;
    *(uint8_t*)0x7fff001fedd1 = 0xcf;
    *(uint64_t*)0x7fff001fedd0 = v7420;

    // 0x140d40ab7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v7441;

    // 0x140d40b42: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7623;

    // 0x140d40b66: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = v1039;
    *(uint8_t*)0x7fff001fecb6 = v1037;
    *(uint8_t*)0x7fff001fecb5 = v1035;
    *(uint8_t*)0x7fff001fecb4 = v1033;
    *(uint8_t*)0x7fff001fecb3 = v1031;
    *(uint8_t*)0x7fff001fecb2 = v1029;
    *(uint8_t*)0x7fff001fecb1 = v1027;
    *(uint64_t*)0x7fff001fecb0 = v7345;

    // 0x140d40ccc: cmp r10, rcx
    *(bytes<0>*)<sym> = t661;

    // 0x140d40cfe: and eax, edi
    *(bytes<0>*)<sym> = t662;

    // 0x140d40d00: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t663;
    *(uint8_t*)0x7fff001feda6 = t664;
    *(uint8_t*)0x7fff001feda5 = t665;
    *(uint8_t*)0x7fff001feda4 = t666;
    *(uint8_t*)0x7fff001feda3 = t667;
    *(uint8_t*)0x7fff001feda2 = t668;
    *(uint8_t*)0x7fff001feda1 = t669;
    *(uint64_t*)0x7fff001feda0 = v8142;

    // 0x140d40dcf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8385;

    // 0x140d40e28: movups xmmword ptr [rcx + rbx], xmm1
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint8_t*)0x7fff001fed07 = 0x70;
    *(uint8_t*)0x7fff001fed06 = 0x9b;
    *(uint8_t*)0x7fff001fed05 = 0x26;
    *(uint8_t*)0x7fff001fed04 = 0x98;
    *(uint8_t*)0x7fff001fed03 = 0xea;
    *(uint8_t*)0x7fff001fed02 = 0xe8;
    *(uint8_t*)0x7fff001fed01 = 0xcf;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffff709b2698eae8cfa8;

    // 0x140d40e32: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8502;

    // 0x140d40e40: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t670;
    *(uint8_t*)0x7fff001fecd6 = t671;
    *(uint8_t*)0x7fff001fecd5 = t672;
    *(uint8_t*)0x7fff001fecd4 = t673;
    *(uint8_t*)0x7fff001fecd3 = t674;
    *(uint8_t*)0x7fff001fecd2 = t675;
    *(uint8_t*)0x7fff001fecd1 = t676;
    *(uint64_t*)0x7fff001fecd0 = v8531;

    // 0x140d40ed3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xe5;
    *(uint8_t*)0x7fff001fece6 = 0xc0;
    *(uint8_t*)0x7fff001fece5 = 0xaa;
    *(uint8_t*)0x7fff001fece4 = 0xcb;
    *(uint8_t*)0x7fff001fece3 = 0xf8;
    *(uint8_t*)0x7fff001fece2 = 0x3;
    *(uint8_t*)0x7fff001fece1 = 0x84;
    *(uint64_t*)0x7fff001fece0 = v8702;

    // 0x140d40f19: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v8784;

    // 0x140d40f20: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x36;
    *(uint8_t*)0x7fff001fecfe = 0xc5;
    *(uint8_t*)0x7fff001fecfd = 0x2e;
    *(uint8_t*)0x7fff001fecfc = 0x7c;
    *(uint8_t*)0x7fff001fecfb = 0x9d;
    *(uint8_t*)0x7fff001fecfa = 0x2a;
    *(uint8_t*)0x7fff001fecf9 = 0xe6;
    *(uint64_t*)0x7fff001fecf8 = v5882;

    // 0x140d40f47: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8844;

    // 0x140d40f9a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x4c;
    *(uint8_t*)0x7fff001fecee = 0xf4;
    *(uint8_t*)0x7fff001feced = 0x34;
    *(uint8_t*)0x7fff001fecec = 0x35;
    *(uint8_t*)0x7fff001feceb = 0x2b;
    *(uint8_t*)0x7fff001fecea = 0x82;
    *(uint8_t*)0x7fff001fece9 = 0xe;
    *(uint64_t*)0x7fff001fece8 = v8946;

    // 0x140d40fd2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9010;

    // 0x140d40fe0: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x61;
    *(uint8_t*)0x7fff001fecde = 0x9b;
    *(uint8_t*)0x7fff001fecdd = 0xcd;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x26;
    *(uint8_t*)0x7fff001fecda = 0x4f;
    *(uint8_t*)0x7fff001fecd9 = 0x35;
    *(uint64_t*)0x7fff001fecd8 = v9039;

    // 0x140d41059: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9192;

    // 0x140d4108a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9269;

    // 0x140d4109c: mov eax, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x140d4109f: and eax, 0xf847914
    *(bytes<0>*)<sym> = t678;

    // 0x140d410a4: add eax, eax
    *(bytes<0>*)<sym> = t679;

    // 0x140d410ab: lea r8d, [r15 + rsi]
    *(bytes<0>*)<sym> = t680;

    // 0x140d410b5: and r8d, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x140d410b8: neg eax
    *(bytes<0>*)<sym> = t682;

    // 0x140d410ba: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t683;

    // 0x140d410be: add edx, 0x1f847914
    *(bytes<0>*)<sym> = t684;

    // 0x140d410c4: and edx, r9d
    *(bytes<0>*)<sym> = t685;

    // 0x140d410d0: cmp r8d, esi
    *(bytes<0>*)<sym> = t686;

    // 0x140d410d8: cmp edx, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x140d410f0: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v7741;

    // 0x140d410f4: mov r8d, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x140d410f7: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t688;

    // 0x140d410fb: and r8d, 1
    *(bytes<0>*)<sym> = t689;

    // 0x140d410ff: lea ebx, [r8 + r14*2]
    *(bytes<0>*)<sym> = t690;

    // 0x140d41103: add r14d, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x140d41106: and ebx, 0x1e8f6f3f
    *(bytes<0>*)<sym> = t692;

    // 0x140d41112: lea r13d, [r14 + r8]
    *(bytes<0>*)<sym> = t693;

    // 0x140d41119: and r11d, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x140d4111c: sub r13d, esi
    *(bytes<0>*)<sym> = t695;

    // 0x140d4111f: sub r13d, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x140d41122: and r9d, r13d
    *(bytes<0>*)<sym> = t697;

    // 0x140d41133: lea eax, [r12 + r12]
    *(bytes<0>*)<sym> = t698;

    // 0x140d41137: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t699;

    // 0x140d41141: cmp r11d, r8d
    *(bytes<0>*)<sym> = t700;

    // 0x140d41147: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t701;

    // 0x140d41157: cmp r9d, r11d
    *(bytes<0>*)<sym> = t702;

    // 0x140d4115d: add ebx, esi
    *(bytes<0>*)<sym> = t703;

    // 0x140d4115f: neg ebx
    *(bytes<0>*)<sym> = t704;

    // 0x140d41161: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t705;

    // 0x140d41170: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t706;
    *(uint8_t*)0x7fff001fedae = t707;
    *(uint8_t*)0x7fff001fedad = t708;
    *(uint8_t*)0x7fff001fedac = t709;
    *(uint8_t*)0x7fff001fedab = t710;
    *(uint8_t*)0x7fff001fedaa = t711;
    *(uint8_t*)0x7fff001feda9 = t712;
    *(uint64_t*)0x7fff001feda8 = v9539;

    // 0x140d41177: lea eax, [rdi + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x140d41187: movzx eax, cl
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x140d411bb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9737;

    // 0x140d411f1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9775;

    // 0x140d41236: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9897;

    // 0x140d41281: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10001;

    // 0x140d412ac: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t716;
    *(uint8_t*)0x7fff001fedce = t717;
    *(uint8_t*)0x7fff001fedcd = t718;
    *(uint8_t*)0x7fff001fedcc = t719;
    *(uint8_t*)0x7fff001fedcb = t720;
    *(uint8_t*)0x7fff001fedca = t721;
    *(uint8_t*)0x7fff001fedc9 = t722;
    *(uint64_t*)0x7fff001fedc8 = v10043;

    // 0x140d412b7: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v10043;

    // 0x140d412bb: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t723;
    *(uint8_t*)0x7fff001fee4e = t724;
    *(uint8_t*)0x7fff001fee4d = t725;
    *(uint8_t*)0x7fff001fee4c = t726;
    *(uint8_t*)0x7fff001fee4b = t727;
    *(uint8_t*)0x7fff001fee4a = t728;
    *(uint8_t*)0x7fff001fee49 = t729;
    *(uint64_t*)0x7fff001fee48 = v9858;

    // 0x140d412c0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v9956;

    // 0x140d412d3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10109;

    // 0x140d412d7: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9985;

    // 0x140d412e8: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10144;

    // 0x140d4138a: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t737;
    *(uint8_t*)0x7fff001fee96 = t738;
    *(uint8_t*)0x7fff001fee95 = t739;
    *(uint8_t*)0x7fff001fee94 = t740;
    *(uint8_t*)0x7fff001fee93 = t741;
    *(uint8_t*)0x7fff001fee92 = t742;
    *(uint8_t*)0x7fff001fee91 = t743;
    *(uint64_t*)0x7fff001fee90 = v10362;

    // 0x140d413c5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t744;
    *(uint8_t*)0x7fff001fedbe = t745;
    *(uint8_t*)0x7fff001fedbd = t746;
    *(uint8_t*)0x7fff001fedbc = t747;
    *(uint8_t*)0x7fff001fedbb = t748;
    *(uint8_t*)0x7fff001fedba = t749;
    *(uint8_t*)0x7fff001fedb9 = t750;
    *(uint64_t*)0x7fff001fedb8 = v10449;

    // 0x140d41464: mov eax, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t559;

    // 0x140d41480: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10668;

    // 0x140d414b0: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t751;
    *(uint8_t*)0x7fff001feece = t752;
    *(uint8_t*)0x7fff001feecd = t753;
    *(uint8_t*)0x7fff001feecc = t754;
    *(uint8_t*)0x7fff001feecb = t755;
    *(uint8_t*)0x7fff001feeca = t756;
    *(uint8_t*)0x7fff001feec9 = t757;
    *(uint64_t*)0x7fff001feec8 = v10760;

    // 0x140d414c4: mov qword ptr [r12 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v10789;

    // 0x140d414cc: mov qword ptr [r12 + 0xe0], r14
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10797;

    // 0x140d4154b: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v10951;

    // 0x140d41599: imul eax, dword ptr [rbp - 0x30], 0x4718bea3
    *(bytes<0>*)<sym> = t758;

    // 0x140d41626: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11199;

    // 0x140d4164c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t759;
    *(uint8_t*)0x7fff001fef46 = t760;
    *(uint8_t*)0x7fff001fef45 = t761;
    *(uint8_t*)0x7fff001fef44 = t762;
    *(uint8_t*)0x7fff001fef43 = t763;
    *(uint8_t*)0x7fff001fef42 = t764;
    *(uint8_t*)0x7fff001fef41 = t765;
    *(uint64_t*)0x7fff001fef40 = v11244;

    // 0x140d41670: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t766;
    *(uint8_t*)0x7fff001fef66 = t767;
    *(uint8_t*)0x7fff001fef65 = t768;
    *(uint8_t*)0x7fff001fef64 = t769;
    *(uint8_t*)0x7fff001fef63 = t770;
    *(uint8_t*)0x7fff001fef62 = t771;
    *(uint8_t*)0x7fff001fef61 = t772;
    *(uint64_t*)0x7fff001fef60 = v11281;

    // 0x140d4168c: movzx eax, byte ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t773;

    // 0x140d416cd: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t774;
    *(uint8_t*)0x7fff001fef96 = t775;
    *(uint8_t*)0x7fff001fef95 = t776;
    *(uint8_t*)0x7fff001fef94 = t777;
    *(uint8_t*)0x7fff001fef93 = t778;
    *(uint8_t*)0x7fff001fef92 = t779;
    *(uint8_t*)0x7fff001fef91 = t780;
    *(uint64_t*)0x7fff001fef90 = v11392;

    // 0x140d416ed: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t781;
    *(uint8_t*)0x7fff001fef9e = t782;
    *(uint8_t*)0x7fff001fef9d = t783;
    *(uint8_t*)0x7fff001fef9c = t784;
    *(uint8_t*)0x7fff001fef9b = t785;
    *(uint8_t*)0x7fff001fef9a = t786;
    *(uint8_t*)0x7fff001fef99 = t787;
    *(uint64_t*)0x7fff001fef98 = v11427;

    // 0x140d4172c: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11488;

    // 0x140d41734: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11480;

    // 0x140d417b3: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x10;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11632;

    // 0x140d4180e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t788;
    *(uint8_t*)0x7fff001fefde = t789;
    *(uint8_t*)0x7fff001fefdd = t790;
    *(uint8_t*)0x7fff001fefdc = t791;
    *(uint8_t*)0x7fff001fefdb = t792;
    *(uint8_t*)0x7fff001fefda = t793;
    *(uint8_t*)0x7fff001fefd9 = t794;
    *(uint64_t*)0x7fff001fefd8 = v11723;

    // 0x140d41830: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x32;
    *(uint8_t*)0x7fff001fefe6 = 0x73;
    *(uint8_t*)0x7fff001fefe5 = 0x10;
    *(uint8_t*)0x7fff001fefe4 = 0xa4;
    *(uint8_t*)0x7fff001fefe3 = 0x9e;
    *(uint8_t*)0x7fff001fefe2 = 0x28;
    *(uint8_t*)0x7fff001fefe1 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v11753;

    // 0x140d4186b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x70;
    *(uint64_t*)0x7fff001fefe8 = v11808;

    // 0x14047c8a0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14047c8a5;

    // 0x14047c8ad: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14047c8b1;

    // 0x1114: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
