# Devirtualized pseudocode — chain driver_1403cf5a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cf5a8` |
| seed | `0x99ec4f1a6558ebbb` |
| insns_emulated | `4000` |
| expected_insns | `1577` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe7667b2c577beb5a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1490 |
| raw mem_writes | 6305 |
| stmts after lifting | 3217 |
| constant-only writes before fold | 1509 |
| constant-only writes after fold  | 1509 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 828 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xa809c92c4e91020a
   rcx = 0x4e5d38558b658b4c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe7667b2c577beb5c
```

## CSE common sub-expressions

```
    t1 = (v2936 - v2792)
    t2 = (v2957 - v2918)
    t3 = (v2967 + v2959)
    t4 = (v2918 + v2792)
    t5 = (v3068 + v2999)
    t6 = zext<?>(v3398)
    t7 = zext<?>(v3401)
    t8 = zext<?>(v3409)
    t9 = zext<?>(v3418)
   t10 = zext<?>(v3423)
   t11 = zext<?>(v3431)
   t12 = zext<?>(v3440)
   t13 = zext<?>(v3449)
   t14 = zext<?>(v3458)
   t15 = (v3466 >> 0x16)
   t16 = (v3475 >> 0x15)
   t17 = zext<?>(v3486)
   t18 = concat(0x0, ((v3503 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, (((~(v3520) & ~(v3524)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3528)
   t21 = zext<?>(v3539)
   t22 = zext<?>(v3546)
   t23 = zext<?>(v3554)
   t24 = zext<?>(v3563)
   t25 = zext<?>(v3572)
   t26 = (v3564 << 0x16)
   t27 = (v3459 | v3580)
   t28 = (v3605 >> 0x2c)
   t29 = (v3477 >> 0x2b)
   t30 = zext<?>(v3621)
   t31 = concat(0x0, ((v3638 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((v3658 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3662)
   t34 = zext<?>(v3670)
   t35 = concat(0x0, (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3883)
   t37 = zext<?>(v3891)
   t38 = concat(0x0, ((v3912 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3916)
   t40 = zext<?>(v3924)
   t41 = zext<?>(v3932)
   t42 = zext<?>(v3941)
   t43 = zext<?>(v3950)
   t44 = (v3959 & v3587)
   t45 = zext<?>(v3968)
   t46 = (v3969 << 0x2c)
   t47 = (v3961 | v3977)
   t48 = (v2938 - v3997)
   t49 = (v4012 + v4004)
   t50 = (v3997 + v2792)
   t51 = (v4026 + v4022)
   t52 = zext<?>(v4081)
   t53 = zext<?>(v4086)
   t54 = zext<?>(v4095)
   t55 = zext<?>(v4104)
   t56 = zext<?>(v4112)
   t57 = zext<?>(v4115)
   t58 = concat(extract<63:8>(v4123), (extract<7:0>(v4115) & extract<7:0>(v4104)))
   t59 = concat(extract<63:8>(v4123), ((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104)))
   t60 = zext<?>(v4139)
   t61 = (v4155 ^ v4153)
   t62 = (v4157 * v4153)
   t63 = (v4168 >> 0x3c)
   t64 = (v4192 >> 0x12)
   t65 = zext<?>(v4203)
   t66 = (v4196 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t67 = (v4206 ^ v4164)
   t68 = (v4213 * v4153)
   t69 = (v4226 ^ v4224)
   t70 = (v4228 * v4224)
   t71 = (v4239 >> 0x3c)
   t72 = (v4248 >> 0x12)
   t73 = zext<?>(v4259)
   t74 = (v4252 >> (zext<64>(extract<7:0>(v4241)) & 0x3f))
   t75 = (v4262 ^ v4235)
   t76 = (v4269 * v4224)
   t77 = (v4276 ^ v4220)
   t78 = (v4287 ^ v4280)
   t79 = (v4298 ^ v4296)
   t80 = (v4300 * v4296)
   t81 = (v4311 >> 0x3c)
   t82 = (v4320 >> 0x12)
   t83 = zext<?>(v4335)
   t84 = (v4328 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t85 = (v4338 ^ v4307)
   t86 = (v4345 * v4296)
   t87 = (v4352 ^ v4220)
   t88 = (v4363 ^ v4356)
   t89 = (v4365 | v4289)
   t90 = (v4140 ^ v4379)
   t91 = (v4381 * v4379)
   t92 = (v4392 >> 0x3c)
   t93 = (v4401 >> 0x12)
   t94 = zext<?>(v4412)
   t95 = (v4405 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t96 = (v4415 ^ v4388)
   t97 = (v4422 * v4379)
   t98 = (v4429 ^ v4220)
   t99 = (v4440 ^ v4433)
  t100 = -(v3991)
  t101 = zext<?>(v4530)
  t102 = zext<?>(v4533)
  t103 = zext<?>(v4542)
  t104 = (v4442 | v4372)
  t105 = concat(extract<63:8>(v4123), ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104))))
  t106 = concat(extract<63:8>(v4551), ((v4556 == 0) ? 0x1 : 0x0))
  t107 = concat(extract<63:8>(v4551), (((v4556 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104)))))
  t108 = concat(extract<63:8>(v4116), (extract<7:0>(v4115) & (((v4556 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104))))))
  t109 = concat(extract<63:8>(v4116), ((extract<7:0>(v4115) & (((v4556 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104))))) ^ (((v4556 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104))))))
  t110 = zext<?>(v4584)
  t111 = zext<?>(v4594)
  t112 = zext<?>(v4599)
  t113 = zext<?>(v4602)
  t114 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4614, v4615)
  t115 = zext<?>(v4716)
  t116 = zext<?>(v4719)
  t117 = zext<?>(v4734)
  t118 = zext<?>(v4737)
  t119 = (v4745 >> 0x18)
  t120 = zext<?>(v4767)
  t121 = zext<?>(v4781)
  t122 = concat(0x0, ((v4805 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v4813)
  t124 = (v4822 << 0x18)
  t125 = (v4824 | v4738)
  t126 = (v4838 >> 0x30)
  t127 = concat(0x0, ((v4872 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v4876)
  t129 = zext<?>(v4884)
  t130 = (v4885 << 0x30)
  t131 = (v4831 & v4900)
  t132 = (v4902 | v4893)
  t133 = (v4639 - v4909)
  t134 = zext<?>(v5398)
  t135 = zext<?>(v5401)
  t136 = (v5417 >> 0x30)
  t137 = (v5426 >> 0x18)
  t138 = zext<?>(v5435)
  t139 = zext<?>(v5438)
  t140 = zext<?>(v5456)
  t141 = concat(0x0, ((v5462 == 0) ? 0x1 : 0x0))
  t142 = zext<?>(v5466)
  t143 = zext<?>(v5477)
  t144 = zext<?>(v5500)
  t145 = concat(0x0, ((v5506 == 0) ? 0x1 : 0x0))
  t146 = concat(0x0, ((v5506 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5512)
  t148 = zext<?>(v5520)
  t149 = zext<?>(v5528)
  t150 = zext<?>(v5537)
  t151 = concat(0x0, (((~(v5554) & ~(v5558)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5585)
  t153 = zext<?>(v5596)
  t154 = zext<?>(v5607)
  t155 = concat(0x0, (((~(v5624) & ~(v5628)) == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, ((v5644 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5648)
  t158 = zext<?>(v5656)
  t159 = zext<?>(v5664)
  t160 = zext<?>(v5673)
  t161 = (v5597 << 0x18)
  t162 = (v5682 | v5538)
  t163 = zext<?>(v5697)
  t164 = (v5674 << 0x30)
  t165 = (v5689 & v5707)
  t166 = (v5709 | v5700)
  t167 = zext<?>(v5723)
  t168 = (v5325 >> 0x3f)
  t169 = (v5740 ^ v5738)
  t170 = (v5742 * v5738)
  t171 = (v5753 >> 0x3c)
  t172 = (v5781 >> 0x1e)
  t173 = zext<?>(v5792)
  t174 = (v5785 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
  t175 = zext<?>(v5802)
  t176 = concat(extract<63:8>(v5803), (extract<7:0>(v5731) & extract<7:0>(v5723)))
  t177 = concat(extract<63:8>(v5803), ((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723)))
  t178 = (v5795 ^ v5749)
  t179 = (v5819 * v5738)
  t180 = (v5832 ^ v5830)
  t181 = (v5834 * v5830)
  t182 = (v5845 >> 0x3c)
  t183 = (v5854 >> 0x1e)
  t184 = zext<?>(v5865)
  t185 = (v5858 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
  t186 = (v5868 ^ v5841)
  t187 = (v5875 * v5830)
  t188 = (v5882 ^ v5826)
  t189 = (v5893 ^ v5886)
  t190 = (v5904 ^ v5902)
  t191 = (v5906 * v5902)
  t192 = (v5917 >> 0x3c)
  t193 = (v5926 >> 0x1e)
  t194 = zext<?>(v5941)
  t195 = (v5934 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t196 = (v5944 ^ v5913)
  t197 = (v5951 * v5902)
  t198 = (v5958 ^ v5826)
  t199 = (v5969 ^ v5962)
  t200 = (v5971 | v5895)
  t201 = (v5716 ^ v5985)
  t202 = (v5987 * v5985)
  t203 = (v5998 >> 0x3c)
  t204 = (v6007 >> 0x1e)
  t205 = zext<?>(v6018)
  t206 = (v6011 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t207 = (v6021 ^ v5994)
  t208 = (v6028 * v5985)
  t209 = (v6035 ^ v5826)
  t210 = (v6046 ^ v6039)
  t211 = (v6048 | v5978)
  t212 = concat(extract<63:8>(v5803), ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723))))
  t213 = concat(extract<63:8>(v5978), ((v6060 == 0) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v5978), (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723)))))
  t215 = concat(extract<63:8>(v5731), (extract<7:0>(v5731) & (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723))))))
  t216 = concat(extract<63:8>(v5731), ((extract<7:0>(v5731) & (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723))))) ^ (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723))))))
  t217 = zext<?>(v6088)
  t218 = zext<?>(v6091)
  t219 = zext<?>(v6096)
  t220 = concat(extract<63:8>(v5962), 0xd2)
  t221 = zext<?>(v6600)
  t222 = zext<?>(v6656)
  t223 = zext<?>(v6728)
  t224 = zext<?>(v6878)
  t225 = zext<?>(v6967)
  t226 = (v7054 ^ v7050)
  t227 = (v7056 * v7050)
  t228 = (v7067 >> 0x3c)
  t229 = (v7076 >> 0x1e)
  t230 = zext<?>(v7089)
  t231 = (v7082 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
  t232 = (v7092 ^ v7063)
  t233 = (v7111 * v7050)
  t234 = (v7122 ^ v7124)
  t235 = (v7126 * v7124)
  t236 = (v7137 >> 0x3c)
  t237 = (v7146 >> 0x1e)
  t238 = zext<?>(v7157)
  t239 = (v7150 >> (zext<64>(extract<7:0>(v7139)) & 0x3f))
  t240 = (v7160 ^ v7133)
  t241 = (v7167 * v7124)
  t242 = (v7118 ^ v7174)
  t243 = (v7240 ^ v7233)
  t244 = (v7253 ^ v7255)
  t245 = (v7257 * v7255)
  t246 = (v7268 >> 0x3c)
  t247 = (v7277 >> 0x1e)
  t248 = zext<?>(v7288)
  t249 = (v7281 >> (zext<64>(extract<7:0>(v7270)) & 0x3f))
  t250 = (v7291 ^ v7264)
  t251 = (v7298 * v7255)
  t252 = (v7305 ^ v7174)
  t253 = (v7316 ^ v7309)
  t254 = (v7318 | v7242)
  t255 = concat(extract<63:8>(v7309), ((v7334 == 1) ? 0x1 : 0x0))
  t256 = (v7338 ^ v7340)
  t257 = (v7342 * v7340)
  t258 = (v7353 >> 0x3c)
  t259 = (v7362 >> 0x1e)
  t260 = zext<?>(v7373)
  t261 = (v7366 >> (zext<64>(extract<7:0>(v7355)) & 0x3f))
  t262 = concat(extract<63:8>(v7309), 0x0)
  t263 = (v7376 ^ v7349)
  t264 = (v7390 * v7340)
  t265 = (v7397 ^ v7174)
  t266 = concat(0x0, ((v7423 == 1) ? 0x1 : 0x0))
  t267 = (v7433 ^ v7435)
  t268 = (v7437 * v7435)
  t269 = (v7448 >> 0x3c)
  t270 = (v7457 >> 0x1e)
  t271 = zext<?>(v7468)
  t272 = (v7461 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t273 = (v7471 ^ v7444)
  t274 = (v7498 * v7435)
  t275 = (v7505 ^ v7174)
  t276 = (v7571 + v7563)
  t277 = (v7585 ^ v7581)
  t278 = (v7587 * v7581)
  t279 = (v7598 >> 0x3c)
  t280 = (v7626 >> 0x36)
  t281 = zext<?>(v7637)
  t282 = (v7630 >> (zext<64>(extract<7:0>(v7600)) & 0x3f))
  t283 = (v7640 ^ v7594)
  t284 = (v7656 ^ v7654)
  t285 = (v7660 * v7654)
  t286 = (v7671 >> 0x3c)
  t287 = (v7680 >> 0x36)
  t288 = zext<?>(v7691)
  t289 = (v7684 >> (zext<64>(extract<7:0>(v7673)) & 0x3f))
  t290 = (v7647 * v7581)
  t291 = (v7694 ^ v7667)
  t292 = (v7705 * v7654)
  t293 = (v7712 ^ v7701)
  t294 = concat(0x0, ((v7790 == 1) ? 0x1 : 0x0))
  t295 = (v7836 ^ v7834)
  t296 = (v7840 * v7834)
  t297 = (v7851 >> 0x3c)
  t298 = (v7860 >> 0x36)
  t299 = zext<?>(v7871)
  t300 = (v7864 >> (zext<64>(extract<7:0>(v7853)) & 0x3f))
  t301 = (v7874 ^ v7847)
  t302 = (v7894 * v7834)
  t303 = (v7901 ^ v7701)
  t304 = concat(0xb6ecb1d77274aa, ((v7920 == 1) ? 0x1 : 0x0))
  t305 = (v7930 ^ v7928)
  t306 = (v7932 * v7928)
  t307 = (v7943 >> 0x3c)
  t308 = (v7952 >> 0x36)
  t309 = zext<?>(v7963)
  t310 = (v7956 >> (zext<64>(extract<7:0>(v7945)) & 0x3f))
  t311 = (v7966 ^ v7939)
  t312 = (v7973 * v7928)
  t313 = zext<?>(v7984)
  t314 = concat(extract<63:8>(v7985), (((v7790 == 1) ? 0x1 : 0x0) & ((v7920 == 1) ? 0x1 : 0x0)))
  t315 = concat(extract<63:8>(v7985), 0x0)
  t316 = (v7980 ^ v7701)
  t317 = concat(0x0, ((v8023 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v8027)
  t319 = (v8039 ^ v8037)
  t320 = (v8041 * v8037)
  t321 = (v8052 >> 0x3c)
  t322 = (v8061 >> 0x36)
  t323 = zext<?>(v8072)
  t324 = (v8065 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
  t325 = (v8075 ^ v8048)
  t326 = (v8082 * v8037)
  t327 = (v8089 ^ v7701)
  t328 = (v8145 + v8137)
  t329 = (v8234 + v2792)
  t330 = (v8249 + v8241)
  t331 = (v8251 + v8259)
  t332 = (v8269 + v8259)
  t333 = (v8281 + v8259)
  t334 = (v3862 + v4483)
  t335 = (v8369 + v8359)
  t336 = zext<?>(v8479)
  t337 = zext<?>(v8488)
  t338 = zext<?>(v8497)
  t339 = zext<?>(v8502)
  t340 = zext<?>(v8505)
  t341 = concat(extract<63:8>(v7985), 0x20)
  t342 = (v8543 - v8506)
  t343 = (v8506 + v8553)
  t344 = zext<?>(v8567)
  t345 = zext<?>(v8578)
  t346 = zext<?>(v8596)
  t347 = (v8597 << 0x18)
  t348 = (v8579 | v8607)
  t349 = zext<?>(v8621)
  t350 = concat(extract<63:16>(v8637), (extract<15:0>(v8637) + zext<?>(v8631)))
  t351 = zext<?>(v8665)
  t352 = (v8666 << 0x30)
  t353 = (v8614 & v8675)
  t354 = (v8677 | v8668)
  t355 = (v8691 * v8684)
  t356 = (v8684 - v8557)
  t357 = (v8693 - v8557)
  t358 = (v8545 - v8735)
  t359 = zext<?>(v8796)
  t360 = (v8799 * v8797)
  t361 = (v8797 - v8805)
  t362 = (v8801 - v8805)
  t363 = concat(extract<63:8>(v8849), 0x1)
  t364 = zext<?>(v8913)
  t365 = (v8918 * v8920)
  t366 = (v8943 * v8941)
  t367 = (v8945 + v8922)
  t368 = (v8937 * v8916)
  t369 = concat(0x500b01ce31fd50, ((v7323 == 0) ? 0x1 : 0x0))
  t370 = concat(0x500b01ce31fd50, (((v7323 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0)))
  t371 = concat(extract<63:8>(v8914), 0x1)
  t372 = zext<?>(v8972)
  t373 = concat(extract<63:8>(v8973), (0x1 | ((v7247 == 0) ? 0x1 : 0x0)))
  t374 = concat(extract<63:8>(v8973), ((0x1 | ((v7247 == 0) ? 0x1 : 0x0)) | (((v7323 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0))))
  t375 = concat(extract<63:8>(v7985), 0x21)
  t376 = concat(extract<63:8>(v8973), (((0x1 | ((v7247 == 0) ? 0x1 : 0x0)) | (((v7323 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0))) & 0x21))
  t377 = zext<?>(v9008)
  t378 = (v9029 * v9011)
  t379 = (v9033 + v9037)
  t380 = (v9093 * v8920)
  t381 = (v9095 + v8957)
  t382 = (v9079 + v9099)
  t383 = (v9089 + v9099)
  t384 = (v9135 + v9127)
  t385 = (v8941 * v8920)
  t386 = (v9149 + v9145)
  t387 = (v9372 - v9374)
  t388 = (v9376 * v9011)
  t389 = (v9384 + v9374)
  t390 = zext<?>(v9407)
  t391 = (v9410 * v9408)
  t392 = (v9408 - v9416)
  t393 = (v9412 - v9416)
  t394 = (v9488 - v8920)
  t395 = (v9490 * v9011)
  t396 = (v9498 + v8920)
  t397 = zext<?>(v9563)
  t398 = concat(extract<63:8>(v9564), (((v8023 == 1) ? 0x1 : 0x0) & ((v7920 == 1) ? 0x1 : 0x0)))
  t399 = concat(extract<63:8>(v9564), 0x0)
  t400 = concat(0x0, ((v7247 == 0) ? 0x1 : 0x0))
  t401 = concat(0x0, (((v7247 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0)))
  t402 = concat(0x0, (0x1 | ((v7323 == 0) ? 0x1 : 0x0)))
  t403 = concat(0x0, ((0x1 | ((v7323 == 0) ? 0x1 : 0x0)) | (((v7247 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0))))
  t404 = concat(0x0, (((0x1 | ((v7323 == 0) ? 0x1 : 0x0)) | (((v7247 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0))) & 0x21))
  t405 = zext<?>(v9631)
  t406 = (v9634 * v9545)
  t407 = (v9645 + v5052)
  t408 = (v5071 + zext<?>(v9651))
  t409 = (v9724 - v9716)
  t410 = (v9726 + v9734)
  t411 = (v9767 - v9748)
  t412 = (v9769 + v9734)
  t413 = zext<?>(v9796)
  t414 = zext<?>(v9799)
  t415 = zext<?>(v9807)
  t416 = zext<?>(v9816)
  t417 = zext<?>(v9821)
  t418 = zext<?>(v9829)
  t419 = zext<?>(v9838)
  t420 = zext<?>(v9841)
  t421 = zext<?>(v9850)
  t422 = (v9860 >> 0x18)
  t423 = (v9869 >> 0x17)
  t424 = zext<?>(v9878)
  t425 = concat(0x0, ((v9895 == 1) ? 0x1 : 0x0))
  t426 = concat(0x0, (((~(v9912) & ~(v9916)) == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v9920)
  t428 = zext<?>(v9923)
  t429 = zext<?>(v9934)
  t430 = zext<?>(v9942)
  t431 = zext<?>(v9951)
  t432 = zext<?>(v9960)
  t433 = (v9952 << 0x18)
  t434 = (v9851 | v9968)
  t435 = zext<?>(v9982)
  t436 = (v9998 >> 0x30)
  t437 = (v9794 >> 0x2f)
  t438 = zext<?>(v10014)
  t439 = concat(0x0, ((v10031 == 1) ? 0x1 : 0x0))
  t440 = concat(0x0, ((v10051 == 1) ? 0x1 : 0x0))
  t441 = zext<?>(v10055)
  t442 = zext<?>(v10063)
  t443 = zext<?>(v10071)
  t444 = zext<?>(v10080)
  t445 = concat(0x0, ((v10101 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v10105)
  t447 = concat(0x0, (((~(v10122) & ~(v10126)) == 1) ? 0x1 : 0x0))
  t448 = zext<?>(v10284)
  t449 = zext<?>(v10292)
  t450 = zext<?>(v10301)
  t451 = zext<?>(v10310)
  t452 = (v9975 & v10319)
  t453 = zext<?>(v10328)
  t454 = (v10329 << 0x30)
  t455 = (v10321 | v10337)
  t456 = (v10359 * v10344)
  t457 = (v10351 + v10344)
  t458 = (v10361 + v10351)
  t459 = (v10351 + v9769)
  t460 = (v10365 - v10383)
  t461 = (v10367 - v10383)
  t462 = (v10610 - v10620)
  t463 = (v10630 + v10622)
  t464 = (v10622 + v8093)
  t465 = (v10660 + v10652)
  t466 = (v10674 + v10505)
  t467 = (v10694 + v10692)
  t468 = zext<?>(v10969)
  t469 = (v11044 * v11042)
  t470 = (v11050 >> 0x20)
  t471 = (v11059 >> 0x3c)
  t472 = (v11052 >> (zext<64>(extract<7:0>(v11061)) & 0x3f))
  t473 = (v11068 ^ v11046)
  t474 = (v11075 * v11042)
  t475 = (v11082 ^ v11040)
  t476 = (v11093 * v11086)
  t477 = (v11099 ^ v11040)
  t478 = (v11101 ^ v11095)
  t479 = (v11115 * v11086)
  t480 = (v11121 ^ v11117)
  t481 = (v11130 * v11086)
  t482 = (v11136 - v11132)
  t483 = extract<63:56>(v2048)
  t484 = extract<55:48>(v2048)
  t485 = extract<47:40>(v2048)
  t486 = extract<39:32>(v2048)
  t487 = extract<31:24>(v2048)
  t488 = extract<23:16>(v2048)
  t489 = extract<15:8>(v2048)
  t490 = extract<63:56>(v2050)
  t491 = extract<55:48>(v2050)
  t492 = extract<47:40>(v2050)
  t493 = extract<39:32>(v2050)
  t494 = extract<31:24>(v2050)
  t495 = extract<23:16>(v2050)
  t496 = extract<15:8>(v2050)
  t497 = extract<63:56>(v2054)
  t498 = extract<55:48>(v2054)
  t499 = extract<47:40>(v2054)
  t500 = extract<39:32>(v2054)
  t501 = extract<31:24>(v2054)
  t502 = extract<23:16>(v2054)
  t503 = extract<15:8>(v2054)
  t504 = extract<63:56>(v2058)
  t505 = extract<55:48>(v2058)
  t506 = extract<47:40>(v2058)
  t507 = extract<39:32>(v2058)
  t508 = extract<31:24>(v2058)
  t509 = extract<23:16>(v2058)
  t510 = extract<15:8>(v2058)
  t511 = extract<63:56>(v2056)
  t512 = extract<55:48>(v2056)
  t513 = extract<47:40>(v2056)
  t514 = extract<39:32>(v2056)
  t515 = extract<31:24>(v2056)
  t516 = extract<23:16>(v2056)
  t517 = extract<15:8>(v2056)
  t518 = extract<63:56>(v2051)
  t519 = extract<55:48>(v2051)
  t520 = extract<47:40>(v2051)
  t521 = extract<39:32>(v2051)
  t522 = extract<31:24>(v2051)
  t523 = extract<23:16>(v2051)
  t524 = extract<15:8>(v2051)
  t525 = extract<63:56>(v2053)
  t526 = extract<55:48>(v2053)
  t527 = extract<47:40>(v2053)
  t528 = extract<39:32>(v2053)
  t529 = extract<31:24>(v2053)
  t530 = extract<23:16>(v2053)
  t531 = extract<15:8>(v2053)
  t532 = extract<63:56>(v2055)
  t533 = extract<55:48>(v2055)
  t534 = extract<47:40>(v2055)
  t535 = extract<39:32>(v2055)
  t536 = extract<31:24>(v2055)
  t537 = extract<23:16>(v2055)
  t538 = extract<15:8>(v2055)
  t539 = extract<63:56>(v2057)
  t540 = extract<55:48>(v2057)
  t541 = extract<47:40>(v2057)
  t542 = extract<39:32>(v2057)
  t543 = extract<31:24>(v2057)
  t544 = extract<23:16>(v2057)
  t545 = extract<15:8>(v2057)
  t546 = extract<63:56>(v2403)
  t547 = extract<55:48>(v2403)
  t548 = extract<47:40>(v2403)
  t549 = extract<39:32>(v2403)
  t550 = extract<31:24>(v2403)
  t551 = extract<23:16>(v2403)
  t552 = extract<15:8>(v2403)
  t553 = extract<63:56>(v2059)
  t554 = extract<55:48>(v2059)
  t555 = extract<47:40>(v2059)
  t556 = extract<39:32>(v2059)
  t557 = extract<31:24>(v2059)
  t558 = extract<23:16>(v2059)
  t559 = extract<15:8>(v2059)
  t560 = extract<63:56>(v2049)
  t561 = extract<55:48>(v2049)
  t562 = extract<47:40>(v2049)
  t563 = extract<39:32>(v2049)
  t564 = extract<31:24>(v2049)
  t565 = extract<23:16>(v2049)
  t566 = extract<15:8>(v2049)
  t567 = extract<63:56>(v2792)
  t568 = extract<55:48>(v2792)
  t569 = extract<47:40>(v2792)
  t570 = extract<39:32>(v2792)
  t571 = extract<31:24>(v2792)
  t572 = extract<23:16>(v2792)
  t573 = extract<15:8>(v2792)
  t574 = extract<31:0>(v3394)
  t575 = (v3398 & 0x1a1d7)
  t576 = (v3401 + v3401)
  t577 = extract<31:0>((v3394 + v3396))
  t578 = (v3418 & 0x3fffff)
  t579 = -(v3409)
  t580 = (v3431 + extract<31:0>(v3394))
  t581 = (v3440 + 0x1a1d7)
  t582 = (v3449 & 0x3fffff)
  t583 = (extract<31:0>(v3479) & 0x212508)
  t584 = (v3423 - 0x1a1d7)
  t585 = (v3458 - v3423)
  t586 = (extract<31:0>(v3468) + extract<31:0>(v3509))
  t587 = extract<31:0>((v3529 + v3537))
  t588 = (v3539 & 0x3fffff)
  t589 = (v3539 - v3486)
  t590 = (v3554 - extract<31:0>(v3526))
  t591 = (0x3fffff & v3563)
  t592 = extract<63:56>(v3477)
  t593 = extract<55:48>(v3477)
  t594 = extract<47:40>(v3477)
  t595 = extract<39:32>(v3477)
  t596 = extract<31:24>(v3477)
  t597 = extract<23:16>(v3477)
  t598 = extract<15:8>(v3477)
  t599 = (extract<31:0>(v3614) & 0x3b409)
  t600 = (v3546 - 0x309284)
  t601 = (v3528 & 0x3fffff)
  t602 = (extract<31:0>(v3660) & extract<31:0>(v3509))
  t603 = (v3662 | extract<31:0>(v3644))
  t604 = (v3572 - v3546)
  t605 = extract<63:56>(v3706)
  t606 = extract<55:48>(v3706)
  t607 = extract<47:40>(v3706)
  t608 = extract<39:32>(v3706)
  t609 = extract<31:24>(v3706)
  t610 = extract<23:16>(v3706)
  t611 = extract<15:8>(v3706)
  t612 = extract<63:56>(v3719)
  t613 = extract<55:48>(v3719)
  t614 = extract<47:40>(v3719)
  t615 = extract<39:32>(v3719)
  t616 = extract<31:24>(v3719)
  t617 = extract<23:16>(v3719)
  t618 = extract<15:8>(v3719)
  t619 = extract<63:56>(v3758)
  t620 = extract<55:48>(v3758)
  t621 = extract<47:40>(v3758)
  t622 = extract<39:32>(v3758)
  t623 = extract<31:24>(v3758)
  t624 = extract<23:16>(v3758)
  t625 = extract<15:8>(v3758)
  t626 = extract<63:56>(v3784)
  t627 = extract<55:48>(v3784)
  t628 = extract<47:40>(v3784)
  t629 = extract<39:32>(v3784)
  t630 = extract<31:24>(v3784)
  t631 = extract<23:16>(v3784)
  t632 = extract<15:8>(v3784)
  t633 = extract<63:56>(v3799)
  t634 = extract<55:48>(v3799)
  t635 = extract<47:40>(v3799)
  t636 = extract<39:32>(v3799)
  t637 = extract<31:24>(v3799)
  t638 = extract<23:16>(v3799)
  t639 = extract<15:8>(v3799)
  t640 = extract<63:56>(v3838)
  t641 = extract<55:48>(v3838)
  t642 = extract<47:40>(v3838)
  t643 = extract<39:32>(v3838)
  t644 = extract<31:24>(v3838)
  t645 = extract<23:16>(v3838)
  t646 = extract<15:8>(v3838)
  t647 = extract<63:56>(v3862)
  t648 = extract<55:48>(v3862)
  t649 = extract<47:40>(v3862)
  t650 = extract<39:32>(v3862)
  t651 = extract<31:24>(v3862)
  t652 = extract<23:16>(v3862)
  t653 = extract<15:8>(v3862)
  t654 = (v3486 | extract<31:0>(v3526))
  t655 = -(v3883)
  t656 = (v3891 & 0x3fffff)
  t657 = (extract<31:0>(v3914) & extract<31:0>(v3526))
  t658 = (v3916 | extract<31:0>(v3881))
  t659 = (v3924 + v3621)
  t660 = (v3670 + extract<31:0>(v3607))
  t661 = (v3941 - v3932)
  t662 = (v3950 + 0x1da04)
  t663 = (0x821468ad * extract<31:0>(v3797))
  t664 = (v4081 + 0xdcbbf78)
  t665 = (v4086 + 0x7423e892)
  t666 = (v4095 >> 0x1f)
  t667 = extract<31:0>(v3797)
  t668 = (v4112 >> 0x1f)
  t669 = extract<63:56>(v3797)
  t670 = extract<55:48>(v3797)
  t671 = extract<47:40>(v3797)
  t672 = extract<39:32>(v3797)
  t673 = extract<31:24>(v3797)
  t674 = extract<23:16>(v3797)
  t675 = extract<15:8>(v3797)
  t676 = extract<31:0>(v4170)
  t677 = extract<31:0>(v4241)
  t678 = extract<31:0>(v4313)
  t679 = extract<31:0>(v4394)
  t680 = extract<63:56>(v3991)
  t681 = extract<55:48>(v3991)
  t682 = extract<47:40>(v3991)
  t683 = extract<39:32>(v3991)
  t684 = extract<31:24>(v3991)
  t685 = extract<23:16>(v3991)
  t686 = extract<15:8>(v3991)
  t687 = extract<63:56>(v4483)
  t688 = extract<55:48>(v4483)
  t689 = extract<47:40>(v4483)
  t690 = extract<39:32>(v4483)
  t691 = extract<31:24>(v4483)
  t692 = extract<23:16>(v4483)
  t693 = extract<15:8>(v4483)
  t694 = extract<63:56>((v3862 + v4483))
  t695 = extract<55:48>((v3862 + v4483))
  t696 = extract<47:40>((v3862 + v4483))
  t697 = extract<39:32>((v3862 + v4483))
  t698 = extract<31:24>((v3862 + v4483))
  t699 = extract<23:16>((v3862 + v4483))
  t700 = extract<15:8>((v3862 + v4483))
  t701 = (v4530 - 0x9e2bb582)
  t702 = (v4533 + 0x1d14)
  t703 = ((extract<7:0>(v4115) & (((v4556 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104))))) ^ (((v4556 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4115) & extract<7:0>(v4104)) ^ extract<7:0>(v4104)))))
  t704 = zext<?>(v4583)
  t705 = extract<31:24>(v4584)
  t706 = extract<23:16>(v4584)
  t707 = extract<15:8>(v4584)
  t708 = (v4542 * v4584)
  t709 = extract<31:0>((v4523 + v4595))
  t710 = (v4599 + 0xffffe2ec)
  t711 = extract<15:8>(v4602)
  t712 = extract<15:0>(v4602)
  t713 = extract<31:0>(v4712)
  t714 = (v4716 & 0xffffff)
  t715 = extract<31:24>(v4719)
  t716 = extract<23:16>(v4719)
  t717 = extract<15:8>(v4719)
  t718 = extract<7:0>(v4719)
  t719 = extract<31:0>((0x18 + v4712))
  t720 = (v4734 & 0xffffff)
  t721 = extract<31:0>(v4760)
  t722 = extract<63:56>(v4760)
  t723 = extract<55:48>(v4760)
  t724 = extract<47:40>(v4760)
  t725 = extract<39:32>(v4760)
  t726 = extract<31:24>(v4760)
  t727 = extract<23:16>(v4760)
  t728 = extract<15:8>(v4760)
  t729 = (v4767 & 0xffffff)
  t730 = extract<31:24>(v4781)
  t731 = extract<23:16>(v4781)
  t732 = extract<15:8>(v4781)
  t733 = extract<7:0>(v4781)
  t734 = (v4737 - 0x18)
  t735 = (extract<31:0>(v4760) + extract<31:0>(v4811))
  t736 = extract<63:56>(v4840)
  t737 = extract<55:48>(v4840)
  t738 = extract<47:40>(v4840)
  t739 = extract<39:32>(v4840)
  t740 = extract<31:24>(v4840)
  t741 = extract<23:16>(v4840)
  t742 = extract<15:8>(v4840)
  t743 = (v4813 & 0xffffff)
  t744 = (extract<31:0>(v4874) & extract<31:0>(v4811))
  t745 = (v4876 + extract<31:0>(v4847))
  t746 = extract<31:0>(v5325)
  t747 = (v5398 - 0xffffffe0)
  t748 = extract<31:24>(v5401)
  t749 = extract<23:16>(v5401)
  t750 = extract<15:8>(v5401)
  t751 = -(v5435)
  t752 = (v5438 & 0xffffff)
  t753 = (extract<31:0>(v5428) + extract<31:0>(v5464))
  t754 = -(v5466)
  t755 = (v5477 & 0xffffff)
  t756 = (extract<31:0>(v5510) & extract<31:0>(v5464))
  t757 = (v5512 | extract<31:0>(v5508))
  t758 = (0x3fffffe0 - extract<31:0>(v5325))
  t759 = (v5528 & 0xffffff)
  t760 = (v5456 - v5537)
  t761 = (0xff + extract<31:0>(v5560))
  t762 = (v5585 - v5466)
  t763 = (v5596 & 0xffffff)
  t764 = (v5500 - v5607)
  t765 = (extract<31:0>(v5646) & extract<31:0>(v5560))
  t766 = (v5648 | extract<31:0>(v5630))
  t767 = (v5520 + extract<31:0>(v5419))
  t768 = (v5656 - v5664)
  t769 = extract<15:0>(v5673)
  t770 = zext<?>(v5696)
  t771 = (v5697 >> 0xf)
  t772 = extract<31:0>(v5755)
  t773 = extract<31:0>(v5731)
  t774 = extract<31:0>(v5847)
  t775 = extract<31:0>(v5919)
  t776 = extract<31:0>(v6000)
  t777 = ((extract<7:0>(v5731) & (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723))))) ^ (((v6060 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5731) & extract<7:0>(v5723)) ^ extract<7:0>(v5723)))))
  t778 = zext<?>(v6087)
  t779 = (v6088 * v5401)
  t780 = (v6091 + 0xffffffe0)
  t781 = extract<31:24>(v6096)
  t782 = extract<23:16>(v6096)
  t783 = extract<15:8>(v6096)
  t784 = extract<31:0>(v6598)
  t785 = extract<31:0>(v7069)
  t786 = extract<31:0>(v7139)
  t787 = ((v7247 == 0) ? 0x1 : 0x0)
  t788 = extract<31:0>(v7270)
  t789 = extract<31:0>(v7355)
  t790 = (v7401 - v7408)
  t791 = ((v7423 == 0) ? 0x1 : 0x0)
  t792 = extract<31:0>(v7450)
  t793 = extract<63:56>(v7509)
  t794 = extract<55:48>(v7509)
  t795 = extract<47:40>(v7509)
  t796 = extract<39:32>(v7509)
  t797 = extract<31:24>(v7509)
  t798 = extract<23:16>(v7509)
  t799 = extract<15:8>(v7509)
  t800 = extract<31:0>(v7600)
  t801 = extract<31:0>(v7673)
  t802 = (v7768 - v7775)
  t803 = extract<31:0>(v7853)
  t804 = (v7905 - v7912)
  t805 = ((v7920 == 1) ? 0x1 : 0x0)
  t806 = extract<31:0>(v7945)
  t807 = extract<31:0>(v7821)
  t808 = (v8001 - v8008)
  t809 = extract<31:0>(v8025)
  t810 = ((v8023 == 1) ? 0x1 : 0x0)
  t811 = extract<31:0>(v8054)
  t812 = extract<63:56>(v8093)
  t813 = extract<55:48>(v8093)
  t814 = extract<47:40>(v8093)
  t815 = extract<39:32>(v8093)
  t816 = extract<31:24>(v8093)
  t817 = extract<23:16>(v8093)
  t818 = extract<15:8>(v8093)
  t819 = extract<63:56>(v8456)
  t820 = extract<55:48>(v8456)
  t821 = extract<47:40>(v8456)
  t822 = extract<39:32>(v8456)
  t823 = extract<31:24>(v8456)
  t824 = extract<23:16>(v8456)
  t825 = extract<15:8>(v8456)
  t826 = (extract<31:0>(v8475) - 0xdcbbf78)
  t827 = (v8479 + 0x8bdc176e)
  t828 = (v8488 * v4584)
  t829 = extract<31:0>((v8477 + v8498))
  t830 = (v8502 + 0x7423e892)
  t831 = (extract<31:0>(v8565) + 0x20)
  t832 = (v8567 & 0xffffff)
  t833 = (v8578 - v4719)
  t834 = (extract<31:0>(v8594) + zext<?>(v8588))
  t835 = (v8596 & 0xffffff)
  t836 = (v8621 - v4781)
  t837 = (extract<15:0>(v8637) + zext<?>(v8631))
  t838 = zext<?>(v8664)
  t839 = extract<63:56>(v8777)
  t840 = extract<55:48>(v8777)
  t841 = extract<47:40>(v8777)
  t842 = extract<39:32>(v8777)
  t843 = extract<31:24>(v8777)
  t844 = extract<23:16>(v8777)
  t845 = extract<15:8>(v8777)
  t846 = extract<31:0>(v3838)
  t847 = extract<63:56>(v8869)
  t848 = extract<55:48>(v8869)
  t849 = extract<47:40>(v8869)
  t850 = extract<39:32>(v8869)
  t851 = extract<31:24>(v8869)
  t852 = extract<23:16>(v8869)
  t853 = extract<15:8>(v8869)
  t854 = extract<31:0>(v8906)
  t855 = extract<31:0>(v8970)
  t856 = (((0x1 | ((v7247 == 0) ? 0x1 : 0x0)) | (((v7323 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0))) & 0x21)
  t857 = zext<?>(v9007)
  t858 = extract<63:56>(v9039)
  t859 = extract<55:48>(v9039)
  t860 = extract<47:40>(v9039)
  t861 = extract<39:32>(v9039)
  t862 = extract<31:24>(v9039)
  t863 = extract<23:16>(v9039)
  t864 = extract<15:8>(v9039)
  t865 = extract<63:56>(v9197)
  t866 = extract<55:48>(v9197)
  t867 = extract<47:40>(v9197)
  t868 = extract<39:32>(v9197)
  t869 = extract<31:24>(v9197)
  t870 = extract<23:16>(v9197)
  t871 = extract<15:8>(v9197)
  t872 = extract<63:56>(v9388)
  t873 = extract<55:48>(v9388)
  t874 = extract<47:40>(v9388)
  t875 = extract<39:32>(v9388)
  t876 = extract<31:24>(v9388)
  t877 = extract<23:16>(v9388)
  t878 = extract<15:8>(v9388)
  t879 = extract<31:0>(v3706)
  t880 = extract<63:56>(v9502)
  t881 = extract<55:48>(v9502)
  t882 = extract<47:40>(v9502)
  t883 = extract<39:32>(v9502)
  t884 = extract<31:24>(v9502)
  t885 = extract<23:16>(v9502)
  t886 = extract<15:8>(v9502)
  t887 = (((0x1 | ((v7323 == 0) ? 0x1 : 0x0)) | (((v7247 == 0) ? 0x1 : 0x0) | ((v7423 == 0) ? 0x1 : 0x0))) & 0x21)
  t888 = zext<?>(v9630)
  t889 = extract<63:56>(v9657)
  t890 = extract<55:48>(v9657)
  t891 = extract<47:40>(v9657)
  t892 = extract<39:32>(v9657)
  t893 = extract<31:24>(v9657)
  t894 = extract<23:16>(v9657)
  t895 = extract<15:8>(v9657)
  t896 = extract<63:56>(v9769)
  t897 = extract<55:48>(v9769)
  t898 = extract<47:40>(v9769)
  t899 = extract<39:32>(v9769)
  t900 = extract<31:24>(v9769)
  t901 = extract<23:16>(v9769)
  t902 = extract<15:8>(v9769)
  t903 = extract<31:0>(v9794)
  t904 = (v9796 & 0x2cef3e)
  t905 = (v9799 + v9799)
  t906 = extract<31:0>((0xffffffffffacef3e + v9794))
  t907 = (v9816 & 0xffffff)
  t908 = -(v9807)
  t909 = extract<31:0>((v9794 + v9830))
  t910 = (v9838 + 0xffacef3e)
  t911 = (v9841 & 0xffffff)
  t912 = (extract<31:0>(v9871) & 0xffc4a745)
  t913 = (v9821 - 0xacef3e)
  t914 = (v9850 - v9821)
  t915 = extract<31:0>((v9901 + v9862))
  t916 = (v9920 + 0xffe253a2)
  t917 = (v9923 & 0xffffff)
  t918 = (v9923 - v9878)
  t919 = (v9942 - extract<31:0>(v9918))
  t920 = (0xffffff & v9951)
  t921 = (extract<31:0>(v9862) + extract<31:0>(v9901))
  t922 = extract<31:24>(v9982)
  t923 = extract<23:16>(v9982)
  t924 = extract<15:8>(v9982)
  t925 = extract<7:0>(v9982)
  t926 = (extract<31:0>(v10007) & 0xe33)
  t927 = (v9934 - 0xe253a2)
  t928 = (v9982 & 0xffffff)
  t929 = (extract<31:0>(v10053) & extract<31:0>(v9901))
  t930 = (v10055 | extract<31:0>(v10037))
  t931 = (v9878 + extract<31:0>(v9918))
  t932 = -(v10071)
  t933 = (v10080 & 0xffffff)
  t934 = (extract<31:0>(v10103) & extract<31:0>(v9918))
  t935 = (v9960 - v9934)
  t936 = extract<63:56>(v10143)
  t937 = extract<55:48>(v10143)
  t938 = extract<47:40>(v10143)
  t939 = extract<39:32>(v10143)
  t940 = extract<31:24>(v10143)
  t941 = extract<23:16>(v10143)
  t942 = extract<15:8>(v10143)
  t943 = extract<63:56>(v10156)
  t944 = extract<55:48>(v10156)
  t945 = extract<47:40>(v10156)
  t946 = extract<39:32>(v10156)
  t947 = extract<31:24>(v10156)
  t948 = extract<23:16>(v10156)
  t949 = extract<15:8>(v10156)
  t950 = extract<63:56>(v10169)
  t951 = extract<55:48>(v10169)
  t952 = extract<47:40>(v10169)
  t953 = extract<39:32>(v10169)
  t954 = extract<31:24>(v10169)
  t955 = extract<23:16>(v10169)
  t956 = extract<15:8>(v10169)
  t957 = extract<63:56>(v10182)
  t958 = extract<55:48>(v10182)
  t959 = extract<47:40>(v10182)
  t960 = extract<39:32>(v10182)
  t961 = extract<31:24>(v10182)
  t962 = extract<23:16>(v10182)
  t963 = extract<15:8>(v10182)
  t964 = extract<63:56>(v10195)
  t965 = extract<55:48>(v10195)
  t966 = extract<47:40>(v10195)
  t967 = extract<39:32>(v10195)
  t968 = extract<31:24>(v10195)
  t969 = extract<23:16>(v10195)
  t970 = extract<15:8>(v10195)
  t971 = extract<63:56>(v10221)
  t972 = extract<55:48>(v10221)
  t973 = extract<47:40>(v10221)
  t974 = extract<39:32>(v10221)
  t975 = extract<31:24>(v10221)
  t976 = extract<23:16>(v10221)
  t977 = extract<15:8>(v10221)
  t978 = extract<63:56>(v9478)
  t979 = extract<55:48>(v9478)
  t980 = extract<47:40>(v9478)
  t981 = extract<39:32>(v9478)
  t982 = extract<31:24>(v9478)
  t983 = extract<23:16>(v9478)
  t984 = extract<15:8>(v9478)
  t985 = extract<63:56>(v10245)
  t986 = extract<55:48>(v10245)
  t987 = extract<47:40>(v10245)
  t988 = extract<39:32>(v10245)
  t989 = extract<31:24>(v10245)
  t990 = extract<23:16>(v10245)
  t991 = extract<15:8>(v10245)
  t992 = extract<63:56>(v10258)
  t993 = extract<55:48>(v10258)
  t994 = extract<47:40>(v10258)
  t995 = extract<39:32>(v10258)
  t996 = extract<31:24>(v10258)
  t997 = extract<23:16>(v10258)
  t998 = extract<15:8>(v10258)
  t999 = extract<63:56>(v9649)
  t1000 = extract<55:48>(v9649)
  t1001 = extract<47:40>(v9649)
  t1002 = extract<39:32>(v9649)
  t1003 = extract<31:24>(v9649)
  t1004 = extract<23:16>(v9649)
  t1005 = extract<15:8>(v9649)
  t1006 = (extract<31:0>(v10282) | v10105)
  t1007 = (v10284 + v10014)
  t1008 = (v10063 + extract<31:0>(v10000))
  t1009 = (v10301 - v10292)
  t1010 = (v10310 + 0x719)
  t1011 = extract<63:56>(v10704)
  t1012 = extract<55:48>(v10704)
  t1013 = extract<47:40>(v10704)
  t1014 = extract<39:32>(v10704)
  t1015 = extract<31:24>(v10704)
  t1016 = extract<23:16>(v10704)
  t1017 = extract<15:8>(v10704)
  t1018 = concat(v10261, v10262, v10263, v10264, v10265, v10266, v10267, v10268, v10272, v10273, v10274, v10275, v10276, v10277, v10278, v10279)
  t1019 = extract<63:56>(v10935)
  t1020 = extract<55:48>(v10935)
  t1021 = extract<47:40>(v10935)
  t1022 = extract<39:32>(v10935)
  t1023 = extract<31:24>(v10935)
  t1024 = extract<23:16>(v10935)
  t1025 = extract<15:8>(v10935)
  t1026 = extract<63:56>(v10967)
  t1027 = extract<55:48>(v10967)
  t1028 = extract<47:40>(v10967)
  t1029 = extract<39:32>(v10967)
  t1030 = extract<31:24>(v10967)
  t1031 = extract<23:16>(v10967)
  t1032 = extract<15:8>(v10967)
  t1033 = extract<63:56>(v10965)
  t1034 = extract<55:48>(v10965)
  t1035 = extract<47:40>(v10965)
  t1036 = extract<39:32>(v10965)
  t1037 = extract<31:24>(v10965)
  t1038 = extract<23:16>(v10965)
  t1039 = extract<15:8>(v10965)
  t1040 = extract<7:0>(v11132)
  t1041 = (0x2 * extract<7:0>(v11132))
  t1042 = (0x3 * extract<7:0>(v11132))
  t1043 = (0x4 * extract<7:0>(v11132))
  t1044 = (0x5 * extract<7:0>(v11132))
  t1045 = (0x6 * extract<7:0>(v11132))
  t1046 = (0x7 * extract<7:0>(v11132))
  t1047 = (0x8 * extract<7:0>(v11132))
  t1048 = (0x9 * extract<7:0>(v11132))
  t1049 = (0xa * extract<7:0>(v11132))
  t1050 = (0xb * extract<7:0>(v11132))
  t1051 = (0xc * extract<7:0>(v11132))
  t1052 = (0xd * extract<7:0>(v11132))
  t1053 = (0xe * extract<7:0>(v11132))
  t1054 = (0xf * extract<7:0>(v11132))
  t1055 = (0x10 * extract<7:0>(v11132))
  t1056 = (0x11 * extract<7:0>(v11132))
  t1057 = (0x12 * extract<7:0>(v11132))
  t1058 = (0x13 * extract<7:0>(v11132))
  t1059 = (0x14 * extract<7:0>(v11132))
  t1060 = (0x15 * extract<7:0>(v11132))
  t1061 = (0x16 * extract<7:0>(v11132))
  t1062 = (0x17 * extract<7:0>(v11132))
  t1063 = (0x18 * extract<7:0>(v11132))
  t1064 = (0x19 * extract<7:0>(v11132))
  t1065 = (0x1a * extract<7:0>(v11132))
  t1066 = (0x1b * extract<7:0>(v11132))
  t1067 = (0x1c * extract<7:0>(v11132))
  t1068 = (0x1d * extract<7:0>(v11132))
  t1069 = (0x1e * extract<7:0>(v11132))
  t1070 = (0x1f * extract<7:0>(v11132))
  t1071 = (0x20 * extract<7:0>(v11132))
  t1072 = (0x21 * extract<7:0>(v11132))
  t1073 = (0x22 * extract<7:0>(v11132))
  t1074 = (0x23 * extract<7:0>(v11132))
  t1075 = (0x24 * extract<7:0>(v11132))
  t1076 = (0x25 * extract<7:0>(v11132))
  t1077 = (0x26 * extract<7:0>(v11132))
  t1078 = (0x27 * extract<7:0>(v11132))
  t1079 = (0x28 * extract<7:0>(v11132))
  t1080 = (0x29 * extract<7:0>(v11132))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14188ae29: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142515da7: mov rbp, rsp
    rbp = v2770;

    // 0x142515db1: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142515db9: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142515e43: sub r9, rsi
    r9 = t1;

    // 0x142515e4d: mov rcx, r9
    rcx = v2938;

    // 0x142515e50: sub rcx, r10
    rcx = t2;

    // 0x142515e5d: add rax, rcx
    rax = t3;

    // 0x142515e6c: imul rax, rcx
    rax = v2969;

    // 0x142515e88: mov r8, rdx
    r8 = v3020;

    // 0x142515e8b: mov r11, rdx
    r11 = v3020;

    // 0x142515e95: mov rdx, r8
    rdx = v3035;

    // 0x142515e9c: mov r15, r8
    r15 = v3035;

    // 0x142515ea9: add r10, rsi
    r10 = t4;

    // 0x142515eac: add r10, rax
    r10 = t5;

    // 0x142515ec0: mov r8, r11
    r8 = v3026;

    // 0x142515eca: mov rdx, r8
    rdx = v3106;

    // 0x142515ed1: mov rax, r8
    rax = v3106;

    // 0x142515eef: mov r14, r11
    r14 = v3026;

    // 0x142515efd: mov rdx, r11
    rdx = v3172;

    // 0x142515f04: mov rdi, r11
    rdi = v3172;

    // 0x142515f23: mov rbx, r14
    rbx = v3152;

    // 0x142515f2d: mov rdx, rbx
    rdx = v3229;

    // 0x142515f34: mov r14, rbx
    r14 = v3229;

    // 0x142515f6b: mov rsi, rdx
    rsi = v3326;

    // 0x142515fa8: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142515fb5: mov eax, esi
    rax = t6;

    // 0x142515fb7: and eax, edx
    rax = t7;

    // 0x142515fb9: add eax, eax
    rax = t8;

    // 0x142515fbb: lea ebx, [rsi + rdx]
    rbx = t9;

    // 0x142515fc3: and ebx, edi
    rbx = t10;

    // 0x142515fc5: neg eax
    rax = t11;

    // 0x142515fc7: add eax, esi
    rax = t12;

    // 0x142515fc9: add eax, 0x1a1d7
    rax = t13;

    // 0x142515fce: and eax, edi
    rax = t14;

    // 0x142515fd0: mov r14, rsi
    r14 = v3394;

    // 0x142515fd3: shr r14, 0x16
    r14 = t15;

    // 0x142515fd7: mov rcx, rsi
    rcx = v3394;

    // 0x142515fda: mov r11, rsi
    r11 = v3394;

    // 0x142515fdd: shr rcx, 0x15
    rcx = t16;

    // 0x142515fe1: and ecx, 0x212508
    rcx = t17;

    // 0x142515fec: setb r15b
    r15 = t18;

    // 0x142515ff4: seta dl
    rdx = t19;

    // 0x142515ff7: add r14d, r15d
    r14 = t20;

    // 0x142515fff: lea r8d, [r14 + rbx]
    r8 = t21;

    // 0x142516003: mov rsi, r12
    rsi = v2673;

    // 0x142516006: mov r12d, r8d
    r12 = t21;

    // 0x142516009: and r12d, edi
    r12 = t22;

    // 0x14251600c: sub r8d, ecx
    r8 = t23;

    // 0x14251600f: sub r8d, edx
    r8 = t24;

    // 0x142516012: and edi, r8d
    rdi = t25;

    // 0x142516015: shl r8, 0x16
    r8 = t26;

    // 0x142516019: or rax, r8
    rax = t27;

    // 0x142516023: mov r8, r11
    r8 = v3477;

    // 0x142516026: shr r8, 0x2c
    r8 = t28;

    // 0x14251602a: shr r11, 0x2b
    r11 = t29;

    // 0x14251602e: and r11d, 0x3b409
    r11 = t30;

    // 0x14251603b: setb r13b
    r13 = t31;

    // 0x142516048: sete bl
    rbx = t32;

    // 0x14251604b: and ebx, r15d
    rbx = t33;

    // 0x14251604e: or ebx, r13d
    rbx = t34;

    // 0x142516057: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x142516061: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x142516069: mov r12, qword ptr [rsi + 0x50]
    r12 = v2054;

    // 0x142516074: mov rdi, qword ptr [rsi + 0xa8]
    rdi = v2315;

    // 0x14251607f: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x14251608d: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v2051;

    // 0x14251609b: mov rdi, qword ptr [rsi + 0xf0]
    rdi = v2406;

    // 0x1425160a6: mov rdi, qword ptr [rsi + 0xf8]
    rdi = v2053;

    // 0x1425160b4: mov r15, qword ptr [rsi + 0x120]
    r15 = v2057;

    // 0x1425160bb: mov rdi, qword ptr [rsi + 0x150]
    rdi = v2403;

    // 0x1425160e5: mov rdi, qword ptr [rsi + 0x170]
    rdi = v2049;

    // 0x1425160fa: mov rsi, qword ptr [rsi + 8]
    rsi = v2048;

    // 0x142516110: seta r14b
    r14 = t35;

    // 0x142516114: or ecx, edx
    rcx = t36;

    // 0x142516116: neg ecx
    rcx = t37;

    // 0x142516120: sete dil
    rdi = t38;

    // 0x142516124: and edi, edx
    rdi = t39;

    // 0x142516126: or edi, r14d
    rdi = t40;

    // 0x142516129: add edi, r11d
    rdi = t41;

    // 0x14251612c: add ebx, r8d
    rbx = t42;

    // 0x14251612f: sub ebx, edi
    rbx = t43;

    // 0x14251613b: and rcx, rax
    rcx = t44;

    // 0x14251613e: add ebx, 0x1da04
    rbx = t45;

    // 0x142516144: shl rbx, 0x2c
    rbx = t46;

    // 0x142516148: or rcx, rbx
    rcx = t47;

    // 0x14251614b: mov r12, rcx
    r12 = v3984;

    // 0x142516158: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x14251615f: sub r9, r13
    r9 = t48;

    // 0x14251616c: add rcx, r9
    rcx = t49;

    // 0x14251616f: imul rcx, qword ptr [rbp - 0x80]
    rcx = v4014;

    // 0x142516174: add r13, qword ptr [rbp - 0x88]
    r13 = t50;

    // 0x14251617b: add r13, rcx
    r13 = t51;

    // 0x14251618f: mov rax, rsi
    rax = v3995;

    // 0x14251619e: imul ecx, r15d
    rcx = t52;

    // 0x1425161a2: add ecx, edx
    rcx = t53;

    // 0x1425161a4: add ecx, 0x7423e892
    rcx = t54;

    // 0x1425161aa: shr ecx, 0x1f
    rcx = t55;

    // 0x1425161ad: mov ebx, r15d
    rbx = t56;

    // 0x1425161b0: shr ebx, 0x1f
    rbx = t57;

    // 0x1425161b3: mov r8d, ebx
    r8 = t57;

    // 0x1425161b6: and r8b, cl
    r8 = t58;

    // 0x1425161b9: xor r8b, cl
    r8 = t59;

    // 0x1425161bc: mov r9d, r15d
    r9 = t60;

    // 0x1425161d0: mov r10, r9
    r10 = v4140;

    // 0x1425161d3: xor r10, rdx
    r10 = t61;

    // 0x1425161d6: imul r10, rdx
    r10 = t62;

    // 0x1425161da: mov rsi, r10
    rsi = v4164;

    // 0x1425161dd: shr rsi, 0x3c
    rsi = t63;

    // 0x1425161e5: mov rdi, r10
    rdi = v4164;

    // 0x1425161ea: shr rdi, cl
    rdi = t64;

    // 0x1425161ed: mov ecx, esi
    rcx = t65;

    // 0x1425161ef: shr rdi, cl
    rdi = t66;

    // 0x1425161f2: xor rdi, r10
    rdi = t67;

    // 0x1425161f5: imul rdi, rdx
    rdi = t68;

    // 0x142516203: mov r10, r9
    r10 = v4140;

    // 0x142516206: xor r10, rdx
    r10 = t69;

    // 0x142516209: imul r10, rdx
    r10 = t70;

    // 0x14251620d: mov rsi, r10
    rsi = v4235;

    // 0x142516210: shr rsi, 0x3c
    rsi = t71;

    // 0x142516214: mov r11, r10
    r11 = v4235;

    // 0x142516219: shr r11, cl
    r11 = t72;

    // 0x14251621c: mov ecx, esi
    rcx = t73;

    // 0x14251621e: shr r11, cl
    r11 = t74;

    // 0x142516221: xor r11, r10
    r11 = t75;

    // 0x142516224: imul r11, rdx
    r11 = t76;

    // 0x142516228: xor r11, rdi
    r11 = t77;

    // 0x142516235: xor r10, r11
    r10 = t78;

    // 0x142516242: mov r11, r9
    r11 = v4140;

    // 0x142516245: xor r11, rdx
    r11 = t79;

    // 0x142516248: imul r11, rdx
    r11 = t80;

    // 0x14251624c: mov rsi, r11
    rsi = v4307;

    // 0x14251624f: shr rsi, 0x3c
    rsi = t81;

    // 0x142516253: mov r14, r11
    r14 = v4307;

    // 0x14251625b: shr r14, cl
    r14 = t82;

    // 0x14251625e: mov ecx, esi
    rcx = t83;

    // 0x142516260: shr r14, cl
    r14 = t84;

    // 0x142516263: xor r14, r11
    r14 = t85;

    // 0x142516266: imul r14, rdx
    r14 = t86;

    // 0x14251626a: xor r14, rdi
    r14 = t87;

    // 0x142516277: xor rdx, r14
    rdx = t88;

    // 0x14251627a: or rdx, r10
    rdx = t89;

    // 0x142516287: xor r9, r10
    r9 = t90;

    // 0x14251628a: imul r9, r10
    r9 = t91;

    // 0x14251628e: mov rsi, r9
    rsi = v4388;

    // 0x142516291: shr rsi, 0x3c
    rsi = t92;

    // 0x142516295: mov r11, r9
    r11 = v4388;

    // 0x14251629a: shr r11, cl
    r11 = t93;

    // 0x14251629d: mov ecx, esi
    rcx = t94;

    // 0x14251629f: shr r11, cl
    r11 = t95;

    // 0x1425162a2: xor r11, r9
    r11 = t96;

    // 0x1425162a5: imul r11, r10
    r11 = t97;

    // 0x1425162a9: xor r11, rdi
    r11 = t98;

    // 0x1425162b6: xor rcx, r11
    rcx = t99;

    // 0x1425162b9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3376;

    // 0x1425162e0: sub rsi, r12
    rsi = t100;

    // 0x1425162ee: mov r9, qword ptr [rbp - 0x28]
    r9 = v2794;

    // 0x1425162fb: mov edi, r15d
    rdi = t101;

    // 0x1425162fe: sub edi, esi
    rdi = t102;

    // 0x142516300: add edi, 0x1d14
    rdi = t103;

    // 0x142516306: or rcx, rdx
    rcx = t104;

    // 0x142516309: not r8b
    r8 = t105;

    // 0x14251630c: setne cl
    rcx = t106;

    // 0x14251630f: and cl, r8b
    rcx = t107;

    // 0x142516312: and bl, cl
    rbx = t108;

    // 0x142516314: xor bl, cl
    rbx = t109;

    // 0x142516316: movzx ecx, bl
    rcx = t110;

    // 0x14251631f: imul edi, ecx
    rdi = t111;

    // 0x142516322: lea ecx, [rsi + rdi]
    rcx = t112;

    // 0x142516325: add ecx, 0xffffe2ec
    rcx = t113;

    // 0x142516347: mov rbx, r9
    rbx = v4519;

    // 0x142516354: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3732;

    // 0x142516358: mov r13, rdi
    r13 = v4631;

    // 0x142516369: mov rcx, r13
    rcx = v4641;

    // 0x14251639b: imul rdx, r11
    rdx = v4661;

    // 0x1425163a2: mov r9, rsi
    r9 = v4673;

    // 0x1425163b2: mov rdx, qword ptr [rcx + rax]
    rdx = t114;

    // 0x1425163bb: mov ecx, edx
    rcx = t115;

    // 0x1425163bd: and ecx, eax
    rcx = t116;

    // 0x1425163c5: lea ecx, [rdx + 0x18]
    rcx = t117;

    // 0x1425163c8: and ecx, eax
    rcx = t118;

    // 0x1425163ca: mov rsi, rdx
    rsi = v4712;

    // 0x1425163cd: mov rdi, rdx
    rdi = v4712;

    // 0x1425163d7: shr rsi, 0x18
    rsi = t119;

    // 0x1425163db: mov edx, esi
    rdx = t120;

    // 0x1425163e4: and edx, eax
    rdx = t121;

    // 0x1425163f1: setb dl
    rdx = t122;

    // 0x1425163f4: add esi, edx
    rsi = t123;

    // 0x1425163f6: mov rax, rsi
    rax = v4814;

    // 0x1425163f9: shl rax, 0x18
    rax = t124;

    // 0x1425163fd: or rax, rcx
    rax = t125;

    // 0x142516400: mov rcx, rdi
    rcx = v4747;

    // 0x142516403: shr rcx, 0x30
    rcx = t126;

    // 0x142516407: mov rdi, rcx
    rdi = v4840;

    // 0x142516419: sete cl
    rcx = t127;

    // 0x14251641c: and ecx, edx
    rcx = t128;

    // 0x14251641e: add ecx, edi
    rcx = t129;

    // 0x142516420: shl rcx, 0x30
    rcx = t130;

    // 0x14251642e: and rax, rdx
    rax = t131;

    // 0x142516431: or rax, rcx
    rax = t132;

    // 0x142516441: mov rdx, r13
    rdx = v4641;

    // 0x142516461: sub r8, rax
    r8 = t133;

    // 0x142516464: imul r8, r11
    r8 = v4955;

    // 0x142516468: imul rsi, r11
    rsi = v4937;

    // 0x1425164c4: mov rcx, r13
    rcx = v4641;

    // 0x1425164d7: imul rdx, r11
    rdx = v5111;

    // 0x142516557: mov r10, qword ptr [r8 + rax]
    r10 = t114;

    // 0x142516583: mov eax, r10d
    rax = t134;

    // 0x142516586: sub eax, r15d
    rax = t135;

    // 0x14251658c: mov r9, r10
    r9 = v5325;

    // 0x14251658f: shr r9, 0x30
    r9 = t136;

    // 0x142516593: mov r11, r10
    r11 = v5325;

    // 0x142516596: shr r11, 0x18
    r11 = t137;

    // 0x14251659a: mov r8d, r10d
    r8 = t138;

    // 0x14251659d: neg r8d
    r8 = t139;

    // 0x1425165a7: and r8d, edi
    r8 = t140;

    // 0x1425165aa: setne dl
    rdx = t141;

    // 0x1425165ad: add r11d, edx
    r11 = t142;

    // 0x1425165b0: mov esi, r11d
    rsi = t142;

    // 0x1425165b3: neg esi
    rsi = t143;

    // 0x1425165ba: and esi, edi
    rsi = t144;

    // 0x1425165bc: setne al
    rax = t145;

    // 0x1425165bf: sete r12b
    r12 = t146;

    // 0x1425165c3: and r12d, edx
    r12 = t147;

    // 0x1425165c6: or r12d, eax
    r12 = t148;

    // 0x1425165c9: sub ecx, r10d
    rcx = t149;

    // 0x1425165cc: and ecx, edi
    rcx = t150;

    // 0x1425165d3: seta dl
    rdx = t151;

    // 0x1425165e3: add ebx, edx
    rbx = t152;

    // 0x1425165e5: mov r8d, ebx
    r8 = t152;

    // 0x1425165e8: sub r8d, r11d
    r8 = t153;

    // 0x1425165eb: mov eax, r8d
    rax = t153;

    // 0x1425165ee: and eax, edi
    rax = t154;

    // 0x1425165f5: seta r11b
    r11 = t155;

    // 0x1425165fd: sete al
    rax = t156;

    // 0x142516600: and eax, edx
    rax = t157;

    // 0x142516602: or eax, r11d
    rax = t158;

    // 0x142516605: add r12d, r9d
    r12 = t159;

    // 0x142516608: sub eax, r12d
    rax = t160;

    // 0x14251660b: shl r8, 0x18
    r8 = t161;

    // 0x14251660f: or r8, rcx
    r8 = t162;

    // 0x142516612: movzx edx, ax
    rdx = t163;

    // 0x142516615: shl rax, 0x30
    rax = t164;

    // 0x142516623: and r8, rcx
    r8 = t165;

    // 0x142516626: or r8, rax
    r8 = t166;

    // 0x142516629: shr edx, 0xf
    rdx = t167;

    // 0x14251662c: shr r10, 0x3f
    r10 = t168;

    // 0x14251663a: mov r11, r8
    r11 = v5716;

    // 0x14251663d: xor r11, rax
    r11 = t169;

    // 0x142516640: imul r11, rax
    r11 = t170;

    // 0x142516644: mov rsi, r11
    rsi = v5749;

    // 0x142516647: shr rsi, 0x3c
    rsi = t171;

    // 0x14251664b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2794;

    // 0x14251665a: mov rbx, r11
    rbx = v5749;

    // 0x14251665f: shr rbx, cl
    rbx = t172;

    // 0x142516662: mov ecx, esi
    rcx = t173;

    // 0x142516664: shr rbx, cl
    rbx = t174;

    // 0x142516667: mov r12d, r10d
    r12 = t175;

    // 0x14251666a: and r12b, dl
    r12 = t176;

    // 0x14251666d: xor r12b, dl
    r12 = t177;

    // 0x142516670: xor rbx, r11
    rbx = t178;

    // 0x142516673: imul rbx, rax
    rbx = t179;

    // 0x142516681: mov rdx, r8
    rdx = v5716;

    // 0x142516684: xor rdx, rax
    rdx = t180;

    // 0x142516687: imul rdx, rax
    rdx = t181;

    // 0x14251668b: mov rsi, rdx
    rsi = v5841;

    // 0x14251668e: shr rsi, 0x3c
    rsi = t182;

    // 0x142516692: mov r11, rdx
    r11 = v5841;

    // 0x142516697: shr r11, cl
    r11 = t183;

    // 0x14251669a: mov ecx, esi
    rcx = t184;

    // 0x14251669c: shr r11, cl
    r11 = t185;

    // 0x14251669f: xor r11, rdx
    r11 = t186;

    // 0x1425166a2: imul r11, rax
    r11 = t187;

    // 0x1425166a6: xor r11, rbx
    r11 = t188;

    // 0x1425166b3: xor rdx, r11
    rdx = t189;

    // 0x1425166c0: mov r11, r8
    r11 = v5716;

    // 0x1425166c3: xor r11, rax
    r11 = t190;

    // 0x1425166c6: imul r11, rax
    r11 = t191;

    // 0x1425166ca: mov rsi, r11
    rsi = v5913;

    // 0x1425166cd: shr rsi, 0x3c
    rsi = t192;

    // 0x1425166d1: mov r14, r11
    r14 = v5913;

    // 0x1425166dd: shr r14, cl
    r14 = t193;

    // 0x1425166e0: mov ecx, esi
    rcx = t194;

    // 0x1425166e2: shr r14, cl
    r14 = t195;

    // 0x1425166e5: xor r14, r11
    r14 = t196;

    // 0x1425166e8: imul r14, rax
    r14 = t197;

    // 0x1425166ec: xor r14, rbx
    r14 = t198;

    // 0x1425166f9: xor rax, r14
    rax = t199;

    // 0x1425166fc: or rax, rdx
    rax = t200;

    // 0x142516709: xor r8, rdx
    r8 = t201;

    // 0x14251670c: imul r8, rdx
    r8 = t202;

    // 0x142516710: mov rsi, r8
    rsi = v5994;

    // 0x142516713: shr rsi, 0x3c
    rsi = t203;

    // 0x142516717: mov r11, r8
    r11 = v5994;

    // 0x14251671c: shr r11, cl
    r11 = t204;

    // 0x14251671f: mov ecx, esi
    rcx = t205;

    // 0x142516721: shr r11, cl
    r11 = t206;

    // 0x142516724: xor r11, r8
    r11 = t207;

    // 0x142516727: imul r11, rdx
    r11 = t208;

    // 0x14251672b: xor r11, rbx
    r11 = t209;

    // 0x142516738: xor rcx, r11
    rcx = t210;

    // 0x14251673b: or rcx, rax
    rcx = t211;

    // 0x14251673e: not r12b
    r12 = t212;

    // 0x142516741: setne al
    rax = t213;

    // 0x142516744: and al, r12b
    rax = t214;

    // 0x142516747: and r10b, al
    r10 = t215;

    // 0x14251674a: xor r10b, al
    r10 = t216;

    // 0x14251674d: movzx eax, r10b
    rax = t217;

    // 0x142516751: imul eax, dword ptr [rbp - 0x60]
    rax = t218;

    // 0x142516755: add eax, r15d
    rax = t219;

    // 0x14251677b: imul rax, qword ptr [rbp - 0x68]
    rax = v6131;

    // 0x142516780: mov r12, qword ptr [rbp - 0x108]
    r12 = v4700;

    // 0x1425167c8: mov r13, r9
    r13 = v5762;

    // 0x1425167db: mov r15, qword ptr [rbp - 0x40]
    r15 = v2813;

    // 0x1425167e3: add rdx, rax
    rdx = v6193;

    // 0x142516800: mov r8, qword ptr [rbp - 0x20]
    r8 = v3732;

    // 0x142516818: mov r9, qword ptr [rbp - 0x18]
    r9 = v2903;

    // 0x14251682a: sub rdi, rcx
    rdi = v6294;

    // 0x142516840: add rdx, rcx
    rdx = v6328;

    // 0x14251684b: add rdx, rax
    rdx = v6336;

    // 0x142516893: sub rsi, rdx
    rsi = v6416;

    // 0x1425168aa: add rcx, rdx
    rcx = v6442;

    // 0x1425168ba: mov r10, rdx
    r10 = v6460;

    // 0x1425168cb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3026;

    // 0x1425168d6: mov rsi, rcx
    rsi = v6485;

    // 0x1425168dd: mov rdi, rcx
    rdi = v6485;

    // 0x1425168e0: mov r8, rcx
    r8 = v6485;

    // 0x1425168ee: add r10, rax
    r10 = v6468;

    // 0x142516903: mov rbx, rdi
    rbx = v6550;

    // 0x142516917: mov r9, qword ptr [rbp - 0x58]
    r9 = v3771;

    // 0x14251691b: mov rsi, r9
    rsi = v6572;

    // 0x14251691e: xor rsi, rdx
    rsi = v6570;

    // 0x142516925: mov rax, rsi
    rax = v6583;

    // 0x14251692c: mov rdi, rsi
    rdi = v6583;

    // 0x14251692f: mov r14b, byte ptr [rbp - 1]
    r14 = t220;

    // 0x142516933: mov ecx, r14d
    rcx = t221;

    // 0x14251694f: mov r8, r9
    r8 = v6572;

    // 0x142516952: xor r8, rdx
    r8 = v6630;

    // 0x142516959: mov rax, r8
    rax = v6641;

    // 0x142516960: mov rsi, r8
    rsi = v6641;

    // 0x142516963: mov ecx, r14d
    rcx = t222;

    // 0x14251696b: shr rsi, cl
    rsi = v6659;

    // 0x14251698f: mov r8, r9
    r8 = v6572;

    // 0x142516992: xor r8, rdi
    r8 = v6702;

    // 0x142516999: mov rax, r8
    rax = v6713;

    // 0x1425169a0: mov r10, r8
    r10 = v6713;

    // 0x1425169a3: mov ecx, r14d
    rcx = t223;

    // 0x1425169f1: sub rdi, r8
    rdi = v6816;

    // 0x142516a0f: mov r11, r9
    r11 = v6572;

    // 0x142516a12: xor r11, r10
    r11 = v6852;

    // 0x142516a19: mov rax, r11
    rax = v6863;

    // 0x142516a20: mov rbx, r11
    rbx = v6863;

    // 0x142516a23: mov ecx, r14d
    rcx = t224;

    // 0x142516a4d: mov r15, rcx
    r15 = v6939;

    // 0x142516a5a: xor r9, r10
    r9 = v6943;

    // 0x142516a61: mov rax, r9
    rax = v6952;

    // 0x142516a68: mov rbx, r9
    rbx = v6952;

    // 0x142516a6b: mov ecx, r14d
    rcx = t225;

    // 0x142516a8a: add rdi, r8
    rdi = v6803;

    // 0x142516a8d: sub rbx, rdi
    rbx = v7017;

    // 0x142516aa7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3706;

    // 0x142516aab: mov r10, rsi
    r10 = v7052;

    // 0x142516aae: xor r10, rdx
    r10 = t226;

    // 0x142516ab1: imul r10, rdx
    r10 = t227;

    // 0x142516ab5: mov rax, r10
    rax = v7063;

    // 0x142516ab8: shr rax, 0x3c
    rax = t228;

    // 0x142516abc: mov r8, r10
    r8 = v7063;

    // 0x142516ac9: shr r8, cl
    r8 = t229;

    // 0x142516acc: mov ecx, eax
    rcx = t230;

    // 0x142516ace: shr r8, cl
    r8 = t231;

    // 0x142516ad5: add r11, rdi
    r11 = v7024;

    // 0x142516ad8: xor r8, r10
    r8 = t232;

    // 0x142516adb: imul r8, rdx
    r8 = t233;

    // 0x142516adf: mov rdi, rsi
    rdi = v7052;

    // 0x142516aec: xor rdi, r10
    rdi = t234;

    // 0x142516aef: imul rdi, r10
    rdi = t235;

    // 0x142516af3: mov rax, rdi
    rax = v7133;

    // 0x142516af6: shr rax, 0x3c
    rax = t236;

    // 0x142516afa: mov rdx, rdi
    rdx = v7133;

    // 0x142516b00: shr rdx, cl
    rdx = t237;

    // 0x142516b03: mov ecx, eax
    rcx = t238;

    // 0x142516b05: shr rdx, cl
    rdx = t239;

    // 0x142516b08: xor rdx, rdi
    rdx = t240;

    // 0x142516b0b: imul rdx, r10
    rdx = t241;

    // 0x142516b1a: mov r14, r13
    r14 = v6209;

    // 0x142516b1d: mov r15, qword ptr [rbp - 0x18]
    r15 = v2903;

    // 0x142516b2e: sub rcx, r11
    rcx = v7204;

    // 0x142516b3f: mov r12, rcx
    r12 = v7227;

    // 0x142516b42: xor r8, rdx
    r8 = t242;

    // 0x142516b4f: xor rdi, r8
    rdi = t243;

    // 0x142516b56: mov r8, rsi
    r8 = v7052;

    // 0x142516b63: xor r8, r10
    r8 = t244;

    // 0x142516b66: imul r8, r10
    r8 = t245;

    // 0x142516b6a: mov rax, r8
    rax = v7264;

    // 0x142516b6d: shr rax, 0x3c
    rax = t246;

    // 0x142516b71: mov rbx, r8
    rbx = v7264;

    // 0x142516b77: shr rbx, cl
    rbx = t247;

    // 0x142516b7a: mov ecx, eax
    rcx = t248;

    // 0x142516b7c: shr rbx, cl
    rbx = t249;

    // 0x142516b7f: xor rbx, r8
    rbx = t250;

    // 0x142516b82: imul rbx, r10
    rbx = t251;

    // 0x142516b86: xor rbx, rdx
    rbx = t252;

    // 0x142516b93: xor rax, rbx
    rax = t253;

    // 0x142516b9a: or rax, rdi
    rax = t254;

    // 0x142516b9d: sete bl
    rbx = t255;

    // 0x142516ba0: mov rdi, rsi
    rdi = v7052;

    // 0x142516bad: xor rdi, r8
    rdi = t256;

    // 0x142516bb0: imul rdi, r8
    rdi = t257;

    // 0x142516bb4: mov rax, rdi
    rax = v7349;

    // 0x142516bb7: shr rax, 0x3c
    rax = t258;

    // 0x142516bbb: mov r10, rdi
    r10 = v7349;

    // 0x142516bc1: shr r10, cl
    r10 = t259;

    // 0x142516bc4: mov ecx, eax
    rcx = t260;

    // 0x142516bc6: shr r10, cl
    r10 = t261;

    // 0x142516bc9: and bl, r15b
    rbx = t262;

    // 0x142516bcc: xor r10, rdi
    r10 = t263;

    // 0x142516bcf: imul r10, r8
    r10 = t264;

    // 0x142516bd3: xor r10, rdx
    r10 = t265;

    // 0x142516be5: sete cl
    rcx = t266;

    // 0x142516be8: mov r10, rcx
    r10 = v7425;

    // 0x142516bef: mov rdi, rsi
    rdi = v7052;

    // 0x142516bfc: xor rdi, r8
    rdi = t267;

    // 0x142516bff: imul rdi, r8
    rdi = t268;

    // 0x142516c03: mov rax, rdi
    rax = v7444;

    // 0x142516c06: shr rax, 0x3c
    rax = t269;

    // 0x142516c0a: mov rsi, rdi
    rsi = v7444;

    // 0x142516c10: shr rsi, cl
    rsi = t270;

    // 0x142516c13: mov ecx, eax
    rcx = t271;

    // 0x142516c15: shr rsi, cl
    rsi = t272;

    // 0x142516c22: xor rsi, rdi
    rsi = t273;

    // 0x142516c25: imul rsi, r8
    rsi = t274;

    // 0x142516c29: xor rsi, rdx
    rsi = t275;

    // 0x142516c33: mov rax, rsi
    rax = v7509;

    // 0x142516c36: sub rax, r11
    rax = v7527;

    // 0x142516c39: mov r8, r11
    r8 = v7103;

    // 0x142516c43: mov r15, r12
    r15 = v7231;

    // 0x142516c4d: sub rax, r12
    rax = v7529;

    // 0x142516c5a: add r13, rax
    r13 = t276;

    // 0x142516c67: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3758;

    // 0x142516c6e: mov r9, rsi
    r9 = v7583;

    // 0x142516c71: xor r9, r11
    r9 = t277;

    // 0x142516c74: imul r9, r11
    r9 = t278;

    // 0x142516c78: mov rdx, r9
    rdx = v7594;

    // 0x142516c7b: shr rdx, 0x3c
    rdx = t279;

    // 0x142516c7f: mov rdi, r14
    rdi = v7193;

    // 0x142516c88: mov r10, r9
    r10 = v7594;

    // 0x142516c8d: shr r10, cl
    r10 = t280;

    // 0x142516c90: mov ecx, edx
    rcx = t281;

    // 0x142516c92: shr r10, cl
    r10 = t282;

    // 0x142516c95: xor r10, r9
    r10 = t283;

    // 0x142516ca2: mov rbx, rsi
    rbx = v7583;

    // 0x142516ca5: mov r12, rsi
    r12 = v7583;

    // 0x142516ca8: xor rbx, r9
    rbx = t284;

    // 0x142516cab: imul rbx, r9
    rbx = t285;

    // 0x142516caf: mov rdx, rbx
    rdx = v7667;

    // 0x142516cb2: shr rdx, 0x3c
    rdx = t286;

    // 0x142516cb6: mov r14, rbx
    r14 = v7667;

    // 0x142516cbb: shr r14, cl
    r14 = t287;

    // 0x142516cbe: mov ecx, edx
    rcx = t288;

    // 0x142516cc0: shr r14, cl
    r14 = t289;

    // 0x142516cc3: imul r10, r11
    r10 = t290;

    // 0x142516cc7: xor r14, rbx
    r14 = t291;

    // 0x142516cca: imul r14, r9
    r14 = t292;

    // 0x142516cd3: mov r11, qword ptr [rbp - 0x90]
    r11 = v2857;

    // 0x142516ce4: add rdi, r8
    rdi = v7537;

    // 0x142516cf1: sub r9, rdi
    r9 = v7741;

    // 0x142516cff: xor r14, r10
    r14 = t293;

    // 0x142516d22: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5004;

    // 0x142516d26: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4967;

    // 0x142516d31: sete r15b
    r15 = t294;

    // 0x142516d46: mov rdx, r12
    rdx = v7658;

    // 0x142516d49: mov r8, r12
    r8 = v7658;

    // 0x142516d4c: xor rdx, rsi
    rdx = t295;

    // 0x142516d4f: imul rdx, rsi
    rdx = t296;

    // 0x142516d53: mov rbx, rdx
    rbx = v7847;

    // 0x142516d56: shr rbx, 0x3c
    rbx = t297;

    // 0x142516d5a: mov r14, rdx
    r14 = v7847;

    // 0x142516d5f: shr r14, cl
    r14 = t298;

    // 0x142516d62: mov ecx, ebx
    rcx = t299;

    // 0x142516d64: shr r14, cl
    r14 = t300;

    // 0x142516d71: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5131;

    // 0x142516d78: mov r12d, dword ptr [rbp - 0xa8]
    r12 = t219;

    // 0x142516d83: xor r14, rdx
    r14 = t301;

    // 0x142516d86: imul r14, rsi
    r14 = t302;

    // 0x142516d8a: xor r14, r10
    r14 = t303;

    // 0x142516d9a: sete sil
    rsi = t304;

    // 0x142516dac: mov rbx, r8
    rbx = v7838;

    // 0x142516daf: xor rbx, r12
    rbx = t305;

    // 0x142516db2: imul rbx, r12
    rbx = t306;

    // 0x142516db6: mov rdx, rbx
    rdx = v7939;

    // 0x142516db9: shr rdx, 0x3c
    rdx = t307;

    // 0x142516dbd: mov r14, rbx
    r14 = v7939;

    // 0x142516dc2: shr r14, cl
    r14 = t308;

    // 0x142516dc5: mov ecx, edx
    rcx = t309;

    // 0x142516dc7: shr r14, cl
    r14 = t310;

    // 0x142516dca: xor r14, rbx
    r14 = t311;

    // 0x142516dcd: imul r14, r12
    r14 = t312;

    // 0x142516dd1: mov r12d, r15d
    r12 = t313;

    // 0x142516dd4: and r12b, sil
    r12 = t314;

    // 0x142516dd7: and r12b, r11b
    r12 = t315;

    // 0x142516dda: xor r14, r10
    r14 = t316;

    // 0x142516dec: sete dl
    rdx = t317;

    // 0x142516def: mov ebx, edx
    rbx = t318;

    // 0x142516e01: mov r14, r8
    r14 = v7838;

    // 0x142516e04: xor r14, rsi
    r14 = t319;

    // 0x142516e07: imul r14, rsi
    r14 = t320;

    // 0x142516e0b: mov rdx, r14
    rdx = v8048;

    // 0x142516e0e: shr rdx, 0x3c
    rdx = t321;

    // 0x142516e12: mov r8, r14
    r8 = v8048;

    // 0x142516e17: shr r8, cl
    r8 = t322;

    // 0x142516e1a: mov ecx, edx
    rcx = t323;

    // 0x142516e1c: shr r8, cl
    r8 = t324;

    // 0x142516e1f: xor r8, r14
    r8 = t325;

    // 0x142516e22: imul r8, rsi
    r8 = t326;

    // 0x142516e26: xor r8, r10
    r8 = t327;

    // 0x142516e30: mov rax, r8
    rax = v8093;

    // 0x142516e33: sub rax, qword ptr [rbp - 0x140]
    rax = v8111;

    // 0x142516e3a: sub rax, qword ptr [rbp - 0x148]
    rax = v8113;

    // 0x142516e41: sub rax, r13
    rax = v8121;

    // 0x142516e44: sub rax, r9
    rax = v8129;

    // 0x142516e51: add rcx, rax
    rcx = t328;

    // 0x142516e54: add rdi, qword ptr [rbp - 0x130]
    rdi = v3693;

    // 0x142516e5b: add rdi, r9
    rdi = v8155;

    // 0x142516e75: mov r11, rdx
    r11 = v8183;

    // 0x142516e7f: add rax, rcx
    rax = v8173;

    // 0x142516ea9: add rcx, qword ptr [rbp - 0x88]
    rcx = t329;

    // 0x142516eba: add rax, rcx
    rax = t330;

    // 0x142516ebd: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4483;

    // 0x142516ec4: add rax, rdx
    rax = t331;

    // 0x142516ec7: mov r10, qword ptr [rbp - 0x70]
    r10 = v5004;

    // 0x142516ecb: add r10, rdx
    r10 = t332;

    // 0x142516edd: add rcx, rdx
    rcx = t333;

    // 0x142516ee0: mov r15, qword ptr [rbp - 0x48]
    r15 = v6826;

    // 0x142516ee8: mov rsi, qword ptr [rbp - 0x78]
    rsi = t334;

    // 0x142516eec: sub rsi, rax
    rsi = v8299;

    // 0x142516eef: mov rdx, rsi
    rdx = v8301;

    // 0x142516ef2: mov rdi, rsi
    rdi = v8301;

    // 0x142516ef5: mov r9, qword ptr [rbp - 0x40]
    r9 = v6988;

    // 0x142516efd: mov rsi, r10
    rsi = v8271;

    // 0x142516f00: sub rsi, rax
    rsi = v8319;

    // 0x142516f03: sub rsi, rdx
    rsi = v8321;

    // 0x142516f06: mov rbx, qword ptr [rbp - 0x100]
    rbx = v7214;

    // 0x142516f11: sub rcx, rax
    rcx = v8285;

    // 0x142516f14: sub rcx, rdx
    rcx = v8343;

    // 0x142516f17: sub rcx, rsi
    rcx = v8351;

    // 0x142516f1a: mov r10, rsi
    r10 = v8339;

    // 0x142516f27: add rsi, rcx
    rsi = t335;

    // 0x142516f2a: add r10, rdx
    r10 = v8315;

    // 0x142516f2d: add r14, qword ptr [rbp - 0xc8]
    r14 = v3991;

    // 0x142516f34: add r14, rax
    r14 = v8387;

    // 0x142516f37: sub rdi, r10
    rdi = v8311;

    // 0x142516f3a: add r14, r10
    r14 = v8395;

    // 0x142516f3d: mov r13, qword ptr [rbp - 0x30]
    r13 = v7480;

    // 0x142516f45: sub rdi, rsi
    rdi = v8403;

    // 0x142516f48: add r14, rsi
    r14 = v8411;

    // 0x142516f4b: mov rax, r11
    rax = v8194;

    // 0x142516f4e: or rax, qword ptr [rbp - 0x18]
    rax = v7751;

    // 0x142516f56: mov r10, rax
    r10 = v8443;

    // 0x142516f59: add r14, rdi
    r14 = v8433;

    // 0x142516f63: mov rax, qword ptr [rbp - 0x120]
    rax = v3797;

    // 0x142516f6a: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4044;

    // 0x142516f71: sub eax, ecx
    rax = t336;

    // 0x142516f73: add eax, 0x8bdc176e
    rax = t337;

    // 0x142516f78: imul eax, dword ptr [rbp - 0xf8]
    rax = t338;

    // 0x142516f7f: lea r8d, [rcx + rax]
    r8 = t339;

    // 0x142516f83: add r8d, 0x7423e892
    r8 = t340;

    // 0x142516f8d: mov r12b, byte ptr [rbp - 0x38]
    r12 = t341;

    // 0x142516f9a: or rcx, r9
    rcx = v8527;

    // 0x142516f9d: mov r11, r9
    r11 = v8313;

    // 0x142516fa0: mov r14, qword ptr [rbp - 0x50]
    r14 = v3706;

    // 0x142516fa4: sub r14, r8
    r14 = t342;

    // 0x142516fa7: imul rcx, r14
    rcx = v8545;

    // 0x142516fab: add r8, rcx
    r8 = t343;

    // 0x142516fae: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4712;

    // 0x142516fb5: add edx, 0x20
    rdx = t344;

    // 0x142516fbe: and edx, r9d
    rdx = t345;

    // 0x142516fc7: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4760;

    // 0x142516fce: adc edi, 0
    rdi = t346;

    // 0x142516fd1: mov esi, edi
    rsi = t346;

    // 0x142516fd3: shl rdi, 0x18
    rdi = t347;

    // 0x142516fd7: or rdx, rdi
    rdx = t348;

    // 0x142516fda: and esi, r9d
    rsi = t349;

    // 0x142516fe3: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4840;

    // 0x142516fea: adc di, 0
    rdi = t350;

    // 0x142516ff8: mov r9, qword ptr [rbp - 0x158]
    r9 = v6153;

    // 0x142516fff: mov rax, qword ptr [rbp - 0x60]
    rax = v6774;

    // 0x142517007: movzx esi, di
    rsi = t351;

    // 0x14251700a: shl rsi, 0x30
    rsi = t352;

    // 0x142517018: and rdx, rdi
    rdx = t353;

    // 0x14251701b: or rdx, rsi
    rdx = t354;

    // 0x142517028: imul rsi, rdx
    rsi = t355;

    // 0x14251702c: sub rdx, r8
    rdx = t356;

    // 0x14251702f: mov rdi, rbx
    rdi = v8337;

    // 0x142517036: sub rsi, r8
    rsi = t357;

    // 0x142517039: add r8, rdx
    r8 = v8557;

    // 0x14251703c: sub rsi, rdx
    rsi = v8711;

    // 0x14251703f: add rdx, rcx
    rdx = v8553;

    // 0x142517042: sub r14, rdx
    r14 = t358;

    // 0x142517049: add r8, rsi
    r8 = v8719;

    // 0x14251704c: sub r14, rsi
    r14 = v8743;

    // 0x14251704f: mov rbx, r10
    rbx = v8454;

    // 0x142517056: add r14, r8
    r14 = v8755;

    // 0x14251705d: mov eax, dword ptr [rbp - 0x98]
    rax = t359;

    // 0x14251706d: imul rsi, rax
    rsi = t360;

    // 0x142517071: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3719;

    // 0x142517078: sub rax, rcx
    rax = t361;

    // 0x14251707f: mov r14, rdi
    r14 = v8705;

    // 0x142517082: sub rsi, rcx
    rsi = t362;

    // 0x142517085: sub rsi, rax
    rsi = v8821;

    // 0x14251708c: add rsi, rax
    rsi = v8815;

    // 0x14251708f: add rcx, rsi
    rcx = v8805;

    // 0x142517099: add rsi, rcx
    rsi = v8849;

    // 0x1425170a6: mov cl, byte ptr [rbp - 5]
    rcx = t363;

    // 0x1425170a9: or cl, byte ptr [rbp - 0xd0]
    rcx = t363;

    // 0x1425170af: or cl, al
    rcx = t363;

    // 0x1425170b1: mov edx, ecx
    rdx = t364;

    // 0x1425170c1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3758;

    // 0x1425170c8: imul rcx, r15
    rcx = t365;

    // 0x1425170cf: or rsi, r11
    rsi = v8926;

    // 0x1425170d2: mov rdi, rsi
    rdi = v8928;

    // 0x1425170d5: imul rdi, r15
    rdi = v8920;

    // 0x1425170e3: mov r9, rdi
    r9 = v8937;

    // 0x1425170e6: imul r9, r11
    r9 = t366;

    // 0x1425170ea: add r9, rcx
    r9 = t367;

    // 0x1425170ed: imul rdi, rax
    rdi = t368;

    // 0x1425170f1: mov al, byte ptr [rbp - 0x68]
    rax = t369;

    // 0x1425170f4: or al, byte ptr [rbp - 1]
    rax = t370;

    // 0x1425170f7: mov dl, byte ptr [rbp - 0xc]
    rdx = t371;

    // 0x1425170fa: mov ecx, edx
    rcx = t372;

    // 0x1425170fc: or cl, byte ptr [rbp - 2]
    rcx = t373;

    // 0x1425170ff: or cl, al
    rcx = t374;

    // 0x142517101: or r12b, dl
    r12 = t375;

    // 0x142517108: and cl, r12b
    rcx = t376;

    // 0x14251710b: movzx r10d, cl
    r10 = t377;

    // 0x14251710f: or r10, rbx
    r10 = v9009;

    // 0x14251711f: mov r8, qword ptr [rbp - 0x20]
    r8 = v3732;

    // 0x142517127: imul rax, r10
    rax = t378;

    // 0x14251712b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4700;

    // 0x142517132: add rax, rcx
    rax = t379;

    // 0x142517146: mov r12, qword ptr [rbp - 0x28]
    r12 = v2794;

    // 0x14251716f: imul rcx, r15
    rcx = t380;

    // 0x142517173: add rcx, rdi
    rcx = t381;

    // 0x142517176: add rdx, rcx
    rdx = t382;

    // 0x142517179: add rax, rcx
    rax = t383;

    // 0x142517180: sub rax, rdx
    rax = v9115;

    // 0x14251718d: add rcx, rax
    rcx = t384;

    // 0x142517190: imul r11, r15
    r11 = t385;

    // 0x142517194: sub rdi, rdx
    rdi = v8957;

    // 0x142517197: add rdi, r11
    rdi = t386;

    // 0x14251719a: add rdx, r9
    rdx = v8949;

    // 0x1425171a1: sub rdi, rcx
    rdi = v9157;

    // 0x1425171a4: add rdx, rcx
    rdx = v9165;

    // 0x1425171ab: add rdx, rdi
    rdx = v9185;

    // 0x1425171c0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3771;

    // 0x1425171d6: mov rax, rsi
    rax = v9226;

    // 0x1425171dd: add rax, r8
    rax = v9222;

    // 0x1425171ec: add rdi, qword ptr [rbp - 0x60]
    rdi = v6774;

    // 0x1425171f0: add rdi, rsi
    rdi = v9256;

    // 0x1425171f7: add rax, rdi
    rax = v9272;

    // 0x1425171fa: sub rsi, rdi
    rsi = v9246;

    // 0x14251720f: add rdi, rsi
    rdi = v9284;

    // 0x142517212: add rdx, rsi
    rdx = v9284;

    // 0x142517219: add rax, rdi
    rax = v9318;

    // 0x14251721c: sub rdx, rdi
    rdx = v9310;

    // 0x14251722a: add rdx, rax
    rdx = v9322;

    // 0x142517231: mov rax, qword ptr [rbp - 0xd8]
    rax = v3784;

    // 0x142517238: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4712;

    // 0x14251723f: sub rax, rcx
    rax = t387;

    // 0x142517242: imul rax, r10
    rax = t388;

    // 0x142517246: add rax, rcx
    rax = t389;

    // 0x142517250: mov eax, dword ptr [rbp - 0x50]
    rax = t390;

    // 0x14251725d: imul rdi, rax
    rdi = t391;

    // 0x142517261: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3797;

    // 0x142517268: sub rax, rcx
    rax = t392;

    // 0x14251726f: sub rdi, rcx
    rdi = t393;

    // 0x142517272: sub rdi, rax
    rdi = v9430;

    // 0x142517279: add rdi, rax
    rdi = v9426;

    // 0x14251727c: add rcx, rdi
    rcx = v9416;

    // 0x142517286: add rdi, rcx
    rdi = v9458;

    // 0x142517289: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3799;

    // 0x142517290: mov rax, r8
    rax = v9486;

    // 0x142517293: sub rax, r15
    rax = t394;

    // 0x142517296: imul rax, r10
    rax = t395;

    // 0x14251729a: add rax, r15
    rax = t396;

    // 0x1425172a1: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3825;

    // 0x1425172b9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3812;

    // 0x1425172d3: mov r9, rdx
    r9 = v9553;

    // 0x1425172d6: mov ecx, dword ptr [rbp - 0xec]
    rcx = t397;

    // 0x1425172dc: and cl, byte ptr [rbp - 3]
    rcx = t398;

    // 0x1425172df: and cl, byte ptr [rbp - 0x90]
    rcx = t399;

    // 0x1425172e8: mov rsi, qword ptr [rbp - 0x150]
    rsi = v7821;

    // 0x1425172f1: mov dl, byte ptr [rbp - 2]
    rdx = t400;

    // 0x1425172f4: or dl, byte ptr [rbp - 1]
    rdx = t401;

    // 0x1425172fa: or cl, byte ptr [rbp - 0x68]
    rcx = t402;

    // 0x1425172fd: or cl, dl
    rcx = t403;

    // 0x1425172ff: and cl, byte ptr [rbp - 0x38]
    rcx = t404;

    // 0x142517302: or rsi, qword ptr [rbp - 0x18]
    rsi = v7751;

    // 0x142517306: movzx r13d, cl
    r13 = t405;

    // 0x14251730a: or r13, rsi
    r13 = v9632;

    // 0x142517311: imul r13, rax
    r13 = t406;

    // 0x142517315: add r13, qword ptr [rbp - 0x80]
    r13 = t407;

    // 0x142517319: adc r9, qword ptr [rbp - 0x128]
    r9 = t408;

    // 0x142517331: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6348;

    // 0x142517338: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6520;

    // 0x142517365: add rcx, rax
    rcx = v9695;

    // 0x142517368: mov rax, r8
    rax = v9486;

    // 0x14251736b: sub rax, rcx
    rax = t409;

    // 0x142517378: add rax, r9
    rax = t410;

    // 0x142517380: add rax, rcx
    rax = v9716;

    // 0x14251738a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3838;

    // 0x142517391: sub rcx, rax
    rcx = t411;

    // 0x14251739b: lea r14, [rcx + r9]
    r14 = t412;

    // 0x1425173a4: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3477;

    // 0x1425173ab: mov eax, r8d
    rax = t413;

    // 0x1425173ae: and eax, 0x2cef3e
    rax = t414;

    // 0x1425173b3: add eax, eax
    rax = t415;

    // 0x1425173b5: lea esi, [r8 - 0x5310c2]
    rsi = t416;

    // 0x1425173c1: and esi, ecx
    rsi = t417;

    // 0x1425173c3: neg eax
    rax = t418;

    // 0x1425173c5: lea r15d, [r8 + rax]
    r15 = t419;

    // 0x1425173c9: add r15d, 0xffacef3e
    r15 = t420;

    // 0x1425173d0: and r15d, ecx
    r15 = t421;

    // 0x1425173d9: mov rax, r8
    rax = v9794;

    // 0x1425173dc: shr rax, 0x18
    rax = t422;

    // 0x1425173e0: mov r11, r8
    r11 = v9794;

    // 0x1425173e3: shr r11, 0x17
    r11 = t423;

    // 0x1425173e7: and r11d, 0xffc4a745
    r11 = t424;

    // 0x1425173f6: setb dl
    rdx = t425;

    // 0x1425173fe: seta bl
    rbx = t426;

    // 0x142517401: lea r10d, [rdx + rax]
    r10 = t427;

    // 0x142517405: add r10d, 0xffe253a2
    r10 = t428;

    // 0x14251740c: mov esi, r10d
    rsi = t428;

    // 0x14251740f: and esi, r12d
    rsi = t429;

    // 0x142517412: sub r10d, r11d
    r10 = t430;

    // 0x142517415: sub r10d, ebx
    r10 = t431;

    // 0x142517418: and r12d, r10d
    r12 = t432;

    // 0x14251741b: shl r10, 0x18
    r10 = t433;

    // 0x14251741f: or r15, r10
    r15 = t434;

    // 0x142517422: add eax, edx
    rax = t435;

    // 0x142517427: mov r10, r8
    r10 = v9794;

    // 0x14251742a: shr r10, 0x30
    r10 = t436;

    // 0x14251742e: shr r8, 0x2f
    r8 = t437;

    // 0x142517432: and r8d, 0xe33
    r8 = t438;

    // 0x142517441: setb cl
    rcx = t439;

    // 0x14251744d: sete al
    rax = t440;

    // 0x142517450: and eax, edx
    rax = t441;

    // 0x142517452: or eax, ecx
    rax = t442;

    // 0x142517454: add r11d, ebx
    r11 = t443;

    // 0x142517457: neg r11d
    r11 = t444;

    // 0x142517463: sete cl
    rcx = t445;

    // 0x142517466: and ecx, ebx
    rcx = t446;

    // 0x14251746d: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v3542;

    // 0x142517474: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8207;

    // 0x14251747f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8456;

    // 0x14251748b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8777;

    // 0x142517494: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8869;

    // 0x14251749d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9039;

    // 0x1425174ac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9197;

    // 0x1425174b8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9353;

    // 0x1425174c4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9388;

    // 0x1425174db: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9502;

    // 0x1425174e7: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9657;

    // 0x1425174fe: seta dl
    rdx = t447;

    // 0x142517501: or edx, ecx
    rdx = t448;

    // 0x142517503: add edx, r8d
    rdx = t449;

    // 0x142517506: add eax, r10d
    rax = t450;

    // 0x142517509: sub eax, edx
    rax = t451;

    // 0x142517515: and r15, rcx
    r15 = t452;

    // 0x142517518: add eax, 0x719
    rax = t453;

    // 0x14251751d: shl rax, 0x30
    rax = t454;

    // 0x142517521: or r15, rax
    r15 = t455;

    // 0x142517524: sub r9, r14
    r9 = v9734;

    // 0x142517531: imul rax, r15
    rax = t456;

    // 0x142517535: lea rcx, [r9 + r15]
    rcx = t457;

    // 0x142517539: add rax, r9
    rax = t458;

    // 0x14251753c: add r9, qword ptr [rbp - 0x98]
    r9 = t459;

    // 0x142517543: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9748;

    // 0x14251754a: sub rcx, rdx
    rcx = t460;

    // 0x14251754d: sub rax, rdx
    rax = t461;

    // 0x142517550: add r14, rdx
    r14 = v10383;

    // 0x142517553: mov r15, qword ptr [rbp - 0x100]
    r15 = v7214;

    // 0x14251755e: sub rax, rcx
    rax = v10393;

    // 0x142517561: sub r9, rcx
    r9 = v10375;

    // 0x142517564: add r14, rcx
    r14 = v10401;

    // 0x142517567: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7480;

    // 0x14251756f: sub r9, rax
    r9 = v10423;

    // 0x142517572: add r14, rax
    r14 = v10431;

    // 0x142517582: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8771;

    // 0x14251758d: add rax, r9
    rax = v10463;

    // 0x1425175a6: mov r8, qword ptr [rbp - 0x130]
    r8 = v3693;

    // 0x1425175ad: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6550;

    // 0x1425175c8: mov r9, rsi
    r9 = v10439;

    // 0x1425175ce: mov rsi, rdx
    rsi = v10509;

    // 0x1425175d1: sub rax, rcx
    rax = v10533;

    // 0x1425175e1: add rcx, rsi
    rcx = v10541;

    // 0x1425175f5: add rax, rdx
    rax = v10571;

    // 0x14251760a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3376;

    // 0x142517615: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3745;

    // 0x14251761c: add rax, rcx
    rax = v10610;

    // 0x14251761f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7509;

    // 0x142517626: sub rcx, r10
    rcx = t462;

    // 0x142517633: add rdx, rcx
    rdx = t463;

    // 0x14251763b: add rcx, qword ptr [rbp - 0xb8]
    rcx = t464;

    // 0x142517642: sub rcx, rdx
    rcx = v10644;

    // 0x14251764f: add rsi, rcx
    rsi = t465;

    // 0x14251765a: mov rcx, r10
    rcx = v10620;

    // 0x14251765d: add rcx, r8
    rcx = t466;

    // 0x142517660: add rcx, rdx
    rcx = v10676;

    // 0x142517663: mov rdx, rcx
    rdx = v10684;

    // 0x142517670: add rcx, rdx
    rcx = t467;

    // 0x142517673: add rcx, rsi
    rcx = v10696;

    // 0x142517696: add rdx, rcx
    rdx = v10729;

    // 0x14251769e: sub rcx, rdx
    rcx = v10725;

    // 0x1425176ab: add rsi, rcx
    rsi = v10751;

    // 0x1425176b3: sub rcx, rsi
    rcx = v10743;

    // 0x1425176c0: add rdi, rcx
    rdi = v10773;

    // 0x1425176c7: sub rcx, rdi
    rcx = v10765;

    // 0x1425176d4: add r8, rcx
    r8 = v10795;

    // 0x1425176db: sub rcx, r8
    rcx = v10787;

    // 0x1425176e8: add r9, rcx
    r9 = v10817;

    // 0x1425176ef: add rax, rdx
    rax = v10612;

    // 0x1425176f2: add rax, rsi
    rax = v10831;

    // 0x1425176f5: add rax, rdi
    rax = v10839;

    // 0x1425176f8: add rax, r8
    rax = v10847;

    // 0x1425176fb: add rax, r9
    rax = v10855;

    // 0x142517715: pop rbp
    rbp = v2057;

    // 0x1404309e2: mov rsp, r12
    rsp = v10128;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10143;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10156;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10169;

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
    r9 = v10195;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10208;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10221;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9478;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10245;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t468;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10477;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10972;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10915;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10915;

    // 0x1401b0898: imul rdx, rax
    rdx = t469;

    // 0x1401b089c: mov rbx, rdx
    rbx = v11046;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t470;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v11046;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t471;

    // 0x1401b08aa: shr rbx, cl
    rbx = t472;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t473;

    // 0x1401b08b0: imul rbx, rax
    rbx = t474;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t475;

    // 0x1401b08c1: imul rax, rbx
    rax = t476;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t477;

    // 0x1401b08d2: xor rcx, rax
    rcx = t478;

    // 0x1401b08df: imul rax, rbx
    rax = t479;

    // 0x1401b08ed: xor r8, rax
    r8 = t480;

    // 0x1401b08fa: imul rax, rbx
    rax = t481;

    // 0x1401b0905: sub r9, rax
    r9 = t482;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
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
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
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
    *(uint8_t*)0x7fff001fee97 = t497;
    *(uint8_t*)0x7fff001fee96 = t498;
    *(uint8_t*)0x7fff001fee95 = t499;
    *(uint8_t*)0x7fff001fee94 = t500;
    *(uint8_t*)0x7fff001fee93 = t501;
    *(uint8_t*)0x7fff001fee92 = t502;
    *(uint8_t*)0x7fff001fee91 = t503;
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
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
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
    *(uint8_t*)0x7fff001fef2f = t518;
    *(uint8_t*)0x7fff001fef2e = t519;
    *(uint8_t*)0x7fff001fef2d = t520;
    *(uint8_t*)0x7fff001fef2c = t521;
    *(uint8_t*)0x7fff001fef2b = t522;
    *(uint8_t*)0x7fff001fef2a = t523;
    *(uint8_t*)0x7fff001fef29 = t524;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t525;
    *(uint8_t*)0x7fff001fef3e = t526;
    *(uint8_t*)0x7fff001fef3d = t527;
    *(uint8_t*)0x7fff001fef3c = t528;
    *(uint8_t*)0x7fff001fef3b = t529;
    *(uint8_t*)0x7fff001fef3a = t530;
    *(uint8_t*)0x7fff001fef39 = t531;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t532;
    *(uint8_t*)0x7fff001fef46 = t533;
    *(uint8_t*)0x7fff001fef45 = t534;
    *(uint8_t*)0x7fff001fef44 = t535;
    *(uint8_t*)0x7fff001fef43 = t536;
    *(uint8_t*)0x7fff001fef42 = t537;
    *(uint8_t*)0x7fff001fef41 = t538;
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
    *(uint8_t*)0x7fff001fef67 = t539;
    *(uint8_t*)0x7fff001fef66 = t540;
    *(uint8_t*)0x7fff001fef65 = t541;
    *(uint8_t*)0x7fff001fef64 = t542;
    *(uint8_t*)0x7fff001fef63 = t543;
    *(uint8_t*)0x7fff001fef62 = t544;
    *(uint8_t*)0x7fff001fef61 = t545;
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
    *(uint8_t*)0x7fff001fef97 = t546;
    *(uint8_t*)0x7fff001fef96 = t547;
    *(uint8_t*)0x7fff001fef95 = t548;
    *(uint8_t*)0x7fff001fef94 = t549;
    *(uint8_t*)0x7fff001fef93 = t550;
    *(uint8_t*)0x7fff001fef92 = t551;
    *(uint8_t*)0x7fff001fef91 = t552;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t553;
    *(uint8_t*)0x7fff001fef9e = t554;
    *(uint8_t*)0x7fff001fef9d = t555;
    *(uint8_t*)0x7fff001fef9c = t556;
    *(uint8_t*)0x7fff001fef9b = t557;
    *(uint8_t*)0x7fff001fef9a = t558;
    *(uint8_t*)0x7fff001fef99 = t559;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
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

    // 0x1403cf5bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14188ae3a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14188ae4b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142515da6: push rbp
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142515dcd: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfa26e72b53361ec6;

    // 0x142515dd3: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2813;

    // 0x142515de1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdbbf72d45560d13f;

    // 0x142515df4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd140ce025f6a187c;

    // 0x142515dfa: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2857;

    // 0x142515e0b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfa26e72b53361ec5;

    // 0x142515e11: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x142515e20: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdbbf72d45560d140;

    // 0x142515e27: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x142515e38: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x89;
    *(uint8_t*)0x7fff001fee0e = 0x16;
    *(uint8_t*)0x7fff001fee0d = 0x26;
    *(uint8_t*)0x7fff001fee0c = 0x84;
    *(uint8_t*)0x7fff001fee0b = 0x61;
    *(uint8_t*)0x7fff001fee0a = 0xd4;
    *(uint8_t*)0x7fff001fee09 = 0x1;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x142515e46: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t567;
    *(uint8_t*)0x7fff001fedae = t568;
    *(uint8_t*)0x7fff001fedad = t569;
    *(uint8_t*)0x7fff001fedac = t570;
    *(uint8_t*)0x7fff001fedab = t571;
    *(uint8_t*)0x7fff001fedaa = t572;
    *(uint8_t*)0x7fff001feda9 = t573;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142515e68: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2986;

    // 0x142515ef2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v3026;

    // 0x142515f4c: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3091;

    // 0x142515f65: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9505d0d68142a489;

    // 0x142515f82: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x142515f93: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x142515fa1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3376;

    // 0x142515fb5: mov eax, esi
    *(bytes<0>*)<sym> = t574;

    // 0x142515fb7: and eax, edx
    *(bytes<0>*)<sym> = t575;

    // 0x142515fb9: add eax, eax
    *(bytes<0>*)<sym> = t576;

    // 0x142515fbb: lea ebx, [rsi + rdx]
    *(bytes<0>*)<sym> = t577;

    // 0x142515fc3: and ebx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x142515fc5: neg eax
    *(bytes<0>*)<sym> = t579;

    // 0x142515fc7: add eax, esi
    *(bytes<0>*)<sym> = t580;

    // 0x142515fc9: add eax, 0x1a1d7
    *(bytes<0>*)<sym> = t581;

    // 0x142515fce: and eax, edi
    *(bytes<0>*)<sym> = t582;

    // 0x142515fe1: and ecx, 0x212508
    *(bytes<0>*)<sym> = t583;

    // 0x142515fea: cmp ebx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x142515ff2: cmp eax, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x142515ff7: add r14d, r15d
    *(bytes<0>*)<sym> = t586;

    // 0x142515fff: lea r8d, [r14 + rbx]
    *(bytes<0>*)<sym> = t587;

    // 0x142516009: and r12d, edi
    *(bytes<0>*)<sym> = t588;

    // 0x14251600c: sub r8d, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x14251600f: sub r8d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x142516012: and edi, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x14251601c: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = t592;
    *(uint8_t*)0x7fff001fec7e = t593;
    *(uint8_t*)0x7fff001fec7d = t594;
    *(uint8_t*)0x7fff001fec7c = t595;
    *(uint8_t*)0x7fff001fec7b = t596;
    *(uint8_t*)0x7fff001fec7a = t597;
    *(uint8_t*)0x7fff001fec79 = t598;
    *(uint64_t*)0x7fff001fec78 = v3477;

    // 0x14251602e: and r11d, 0x3b409
    *(bytes<0>*)<sym> = t599;

    // 0x142516038: cmp r12d, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x142516041: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t601;

    // 0x14251604b: and ebx, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x14251604e: or ebx, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x142516054: cmp edi, r12d
    *(bytes<0>*)<sym> = t604;

    // 0x14251605a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xaf;
    *(uint8_t*)0x7fff001fed06 = 0xe6;
    *(uint8_t*)0x7fff001fed05 = 0xf0;
    *(uint8_t*)0x7fff001fed04 = 0x80;
    *(uint8_t*)0x7fff001fed03 = 0x90;
    *(uint8_t*)0x7fff001fed02 = 0xdd;
    *(uint8_t*)0x7fff001fed01 = 0x8b;
    *(uint64_t*)0x7fff001fed00 = v3693;

    // 0x142516065: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t605;
    *(uint8_t*)0x7fff001fede6 = t606;
    *(uint8_t*)0x7fff001fede5 = t607;
    *(uint8_t*)0x7fff001fede4 = t608;
    *(uint8_t*)0x7fff001fede3 = t609;
    *(uint8_t*)0x7fff001fede2 = t610;
    *(uint8_t*)0x7fff001fede1 = t611;
    *(uint64_t*)0x7fff001fede0 = v3706;

    // 0x14251606d: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = t612;
    *(uint8_t*)0x7fff001fec8e = t613;
    *(uint8_t*)0x7fff001fec8d = t614;
    *(uint8_t*)0x7fff001fec8c = t615;
    *(uint8_t*)0x7fff001fec8b = t616;
    *(uint8_t*)0x7fff001fec8a = t617;
    *(uint8_t*)0x7fff001fec89 = t618;
    *(uint64_t*)0x7fff001fec88 = v3719;

    // 0x14251607b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3732;

    // 0x142516086: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3745;

    // 0x142516094: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t619;
    *(uint8_t*)0x7fff001fed1e = t620;
    *(uint8_t*)0x7fff001fed1d = t621;
    *(uint8_t*)0x7fff001fed1c = t622;
    *(uint8_t*)0x7fff001fed1b = t623;
    *(uint8_t*)0x7fff001fed1a = t624;
    *(uint8_t*)0x7fff001fed19 = t625;
    *(uint64_t*)0x7fff001fed18 = v3758;

    // 0x1425160a2: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3771;

    // 0x1425160ad: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t626;
    *(uint8_t*)0x7fff001fed5e = t627;
    *(uint8_t*)0x7fff001fed5d = t628;
    *(uint8_t*)0x7fff001fed5c = t629;
    *(uint8_t*)0x7fff001fed5b = t630;
    *(uint8_t*)0x7fff001fed5a = t631;
    *(uint8_t*)0x7fff001fed59 = t632;
    *(uint64_t*)0x7fff001fed58 = v3784;

    // 0x1425160c2: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t633;
    *(uint8_t*)0x7fff001fed56 = t634;
    *(uint8_t*)0x7fff001fed55 = t635;
    *(uint8_t*)0x7fff001fed54 = t636;
    *(uint8_t*)0x7fff001fed53 = t637;
    *(uint8_t*)0x7fff001fed52 = t638;
    *(uint8_t*)0x7fff001fed51 = t639;
    *(uint64_t*)0x7fff001fed50 = v3799;

    // 0x1425160d0: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3812;

    // 0x1425160de: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3825;

    // 0x1425160ec: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t640;
    *(uint8_t*)0x7fff001fed9e = t641;
    *(uint8_t*)0x7fff001fed9d = t642;
    *(uint8_t*)0x7fff001fed9c = t643;
    *(uint8_t*)0x7fff001fed9b = t644;
    *(uint8_t*)0x7fff001fed9a = t645;
    *(uint8_t*)0x7fff001fed99 = t646;
    *(uint64_t*)0x7fff001fed98 = v3838;

    // 0x1425160f3: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v3542;

    // 0x1425160fe: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v3862;

    // 0x142516114: or ecx, edx
    *(bytes<0>*)<sym> = t654;

    // 0x142516116: neg ecx
    *(bytes<0>*)<sym> = t655;

    // 0x14251611a: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t656;

    // 0x142516124: and edi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x142516126: or edi, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x142516129: add edi, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x14251612c: add ebx, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x14251612f: sub ebx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x14251613e: add ebx, 0x1da04
    *(bytes<0>*)<sym> = t662;

    // 0x142516186: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xd;
    *(uint8_t*)0x7fff001fec9a = 0xcb;
    *(uint8_t*)0x7fff001fec99 = 0xbf;
    *(uint64_t*)0x7fff001fec98 = v4044;

    // 0x14251619e: imul ecx, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x1425161a2: add ecx, edx
    *(bytes<0>*)<sym> = t664;

    // 0x1425161a4: add ecx, 0x7423e892
    *(bytes<0>*)<sym> = t665;

    // 0x1425161aa: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t666;

    // 0x1425161ad: mov ebx, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x1425161b0: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t668;

    // 0x1425161bc: mov r9d, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x1425161bf: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t669;
    *(uint8_t*)0x7fff001fed16 = t670;
    *(uint8_t*)0x7fff001fed15 = t671;
    *(uint8_t*)0x7fff001fed14 = t672;
    *(uint8_t*)0x7fff001fed13 = t673;
    *(uint8_t*)0x7fff001fed12 = t674;
    *(uint8_t*)0x7fff001fed11 = t675;
    *(uint64_t*)0x7fff001fed10 = v3797;

    // 0x1425161ed: mov ecx, esi
    *(bytes<0>*)<sym> = t676;

    // 0x14251621c: mov ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x14251625e: mov ecx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x14251629d: mov ecx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1425162c0: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t680;
    *(uint8_t*)0x7fff001fed6e = t681;
    *(uint8_t*)0x7fff001fed6d = t682;
    *(uint8_t*)0x7fff001fed6c = t683;
    *(uint8_t*)0x7fff001fed6b = t684;
    *(uint8_t*)0x7fff001fed6a = t685;
    *(uint8_t*)0x7fff001fed69 = t686;
    *(uint64_t*)0x7fff001fed68 = v3991;

    // 0x1425162cb: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4462;

    // 0x1425162e3: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t687;
    *(uint8_t*)0x7fff001fecb6 = t688;
    *(uint8_t*)0x7fff001fecb5 = t689;
    *(uint8_t*)0x7fff001fecb4 = t690;
    *(uint8_t*)0x7fff001fecb3 = t691;
    *(uint8_t*)0x7fff001fecb2 = t692;
    *(uint8_t*)0x7fff001fecb1 = t693;
    *(uint64_t*)0x7fff001fecb0 = v4483;

    // 0x1425162ea: add qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t694;
    *(uint8_t*)0x7fff001fedbe = t695;
    *(uint8_t*)0x7fff001fedbd = t696;
    *(uint8_t*)0x7fff001fedbc = t697;
    *(uint8_t*)0x7fff001fedbb = t698;
    *(uint8_t*)0x7fff001fedba = t699;
    *(uint8_t*)0x7fff001fedb9 = t700;
    *(uint64_t*)0x7fff001fedb8 = t334;

    // 0x1425162fb: mov edi, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x1425162fe: sub edi, esi
    *(bytes<0>*)<sym> = t701;

    // 0x142516300: add edi, 0x1d14
    *(bytes<0>*)<sym> = t702;

    // 0x142516316: movzx ecx, bl
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x142516319: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = t705;
    *(uint8_t*)0x7fff001fed3a = t706;
    *(uint8_t*)0x7fff001fed39 = t707;
    *(uint8_t*)0x7fff001fed38 = v4583;
    *(uint32_t*)0x7fff001fed38 = v4584;

    // 0x14251631f: imul edi, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x142516322: lea ecx, [rsi + rdi]
    *(bytes<0>*)<sym> = t709;

    // 0x142516325: add ecx, 0xffffe2ec
    *(bytes<0>*)<sym> = t710;

    // 0x142516335: mov word ptr [rdx + r13], cx
    *(uint8_t*)0x7fff001fec61 = t711;
    *(uint16_t*)0x7fff001fec60 = t712;

    // 0x1425163bb: mov ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x1425163bd: and ecx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x1425163bf: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = t715;
    *(uint8_t*)0x7fff001fed42 = t716;
    *(uint8_t*)0x7fff001fed41 = t717;
    *(uint8_t*)0x7fff001fed40 = t718;
    *(uint32_t*)0x7fff001fed40 = v4719;

    // 0x1425163c5: lea ecx, [rdx + 0x18]
    *(bytes<0>*)<sym> = t719;

    // 0x1425163c8: and ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1425163d0: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = v4614;
    *(uint64_t*)0x7fff001fed20 = v4712;

    // 0x1425163db: mov edx, esi
    *(bytes<0>*)<sym> = t721;

    // 0x1425163dd: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t722;
    *(uint8_t*)0x7fff001feca6 = t723;
    *(uint8_t*)0x7fff001feca5 = t724;
    *(uint8_t*)0x7fff001feca4 = t725;
    *(uint8_t*)0x7fff001feca3 = t726;
    *(uint8_t*)0x7fff001feca2 = t727;
    *(uint8_t*)0x7fff001feca1 = t728;
    *(uint64_t*)0x7fff001feca0 = v4760;

    // 0x1425163e4: and edx, eax
    *(bytes<0>*)<sym> = t729;

    // 0x1425163e6: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3f = t730;
    *(uint8_t*)0x7fff001fed3e = t731;
    *(uint8_t*)0x7fff001fed3d = t732;
    *(uint8_t*)0x7fff001fed3c = t733;
    *(uint32_t*)0x7fff001fed3c = v4781;

    // 0x1425163ee: cmp ecx, 0x18
    *(bytes<0>*)<sym> = t734;

    // 0x1425163f4: add esi, edx
    *(bytes<0>*)<sym> = t735;

    // 0x14251640a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t736;
    *(uint8_t*)0x7fff001fecae = t737;
    *(uint8_t*)0x7fff001fecad = t738;
    *(uint8_t*)0x7fff001fecac = t739;
    *(uint8_t*)0x7fff001fecab = t740;
    *(uint8_t*)0x7fff001fecaa = t741;
    *(uint8_t*)0x7fff001feca9 = t742;
    *(uint64_t*)0x7fff001feca8 = v4840;

    // 0x142516413: test esi, 0xffffff
    *(bytes<0>*)<sym> = t743;

    // 0x14251641c: and ecx, edx
    *(bytes<0>*)<sym> = t744;

    // 0x14251641e: add ecx, edi
    *(bytes<0>*)<sym> = t745;

    // 0x14251646c: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4686;

    // 0x142516470: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4967;

    // 0x142516477: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xc1;
    *(uint8_t*)0x7fff001fed2e = 0x50;
    *(uint8_t*)0x7fff001fed2d = 0x8f;
    *(uint8_t*)0x7fff001fed2c = 0xec;
    *(uint8_t*)0x7fff001fed2b = 0xa5;
    *(uint8_t*)0x7fff001fed2a = 0x8f;
    *(uint8_t*)0x7fff001fed29 = 0x90;
    *(uint64_t*)0x7fff001fed28 = v4700;

    // 0x142516481: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5004;

    // 0x142516492: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x87;
    *(uint8_t*)0x7fff001fec96 = 0x28;
    *(uint8_t*)0x7fff001fec95 = 0x6c;
    *(uint8_t*)0x7fff001fec94 = 0x6b;
    *(uint8_t*)0x7fff001fec93 = 0xe9;
    *(uint8_t*)0x7fff001fec92 = 0xa6;
    *(uint8_t*)0x7fff001fec91 = 0x7d;
    *(uint64_t*)0x7fff001fec90 = v5025;

    // 0x1425164a8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xcd;
    *(uint8_t*)0x7fff001fedb6 = 0xd7;
    *(uint8_t*)0x7fff001fedb5 = 0xbf;
    *(uint8_t*)0x7fff001fedb4 = 0x68;
    *(uint8_t*)0x7fff001fedb3 = 0xd1;
    *(uint8_t*)0x7fff001fedb2 = 0xa5;
    *(uint8_t*)0x7fff001fedb1 = 0x2e;
    *(uint64_t*)0x7fff001fedb0 = v5052;

    // 0x1425164b0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5071;

    // 0x1425164e1: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5131;

    // 0x142516514: cmp dx, di
    *(bytes<0>*)<sym> = 0xfc20;

    // 0x142516537: cmp bx, dx
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x142516550: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x142516583: mov eax, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x142516586: sub eax, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x142516589: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t748;
    *(uint8_t*)0x7fff001fedd2 = t749;
    *(uint8_t*)0x7fff001fedd1 = t750;
    *(uint32_t*)0x7fff001fedd0 = v5401;

    // 0x14251659a: mov r8d, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x14251659d: neg r8d
    *(bytes<0>*)<sym> = t751;

    // 0x1425165a7: and r8d, edi
    *(bytes<0>*)<sym> = t752;

    // 0x1425165ad: add r11d, edx
    *(bytes<0>*)<sym> = t753;

    // 0x1425165b3: neg esi
    *(bytes<0>*)<sym> = t754;

    // 0x1425165ba: and esi, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1425165c3: and r12d, edx
    *(bytes<0>*)<sym> = t756;

    // 0x1425165c6: or r12d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x1425165c9: sub ecx, r10d
    *(bytes<0>*)<sym> = t758;

    // 0x1425165cc: and ecx, edi
    *(bytes<0>*)<sym> = t759;

    // 0x1425165d0: cmp r8d, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x1425165e3: add ebx, edx
    *(bytes<0>*)<sym> = t761;

    // 0x1425165e8: sub r8d, r11d
    *(bytes<0>*)<sym> = t762;

    // 0x1425165ee: and eax, edi
    *(bytes<0>*)<sym> = t763;

    // 0x1425165f3: cmp esi, eax
    *(bytes<0>*)<sym> = t764;

    // 0x1425165fb: test ebx, ebx
    *(bytes<0>*)<sym> = v5585;

    // 0x142516600: and eax, edx
    *(bytes<0>*)<sym> = t765;

    // 0x142516602: or eax, r11d
    *(bytes<0>*)<sym> = t766;

    // 0x142516605: add r12d, r9d
    *(bytes<0>*)<sym> = t767;

    // 0x142516608: sub eax, r12d
    *(bytes<0>*)<sym> = t768;

    // 0x142516612: movzx edx, ax
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x142516629: shr edx, 0xf
    *(bytes<0>*)<sym> = t771;

    // 0x142516662: mov ecx, esi
    *(bytes<0>*)<sym> = t772;

    // 0x142516667: mov r12d, r10d
    *(bytes<0>*)<sym> = t773;

    // 0x14251669a: mov ecx, esi
    *(bytes<0>*)<sym> = t774;

    // 0x1425166e0: mov ecx, esi
    *(bytes<0>*)<sym> = t775;

    // 0x14251671f: mov ecx, esi
    *(bytes<0>*)<sym> = t776;

    // 0x14251674d: movzx eax, r10b
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x142516751: imul eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t779;

    // 0x142516755: add eax, r15d
    *(bytes<0>*)<sym> = t780;

    // 0x142516758: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t781;
    *(uint8_t*)0x7fff001fed8a = t782;
    *(uint8_t*)0x7fff001fed89 = t783;
    *(uint32_t*)0x7fff001fed88 = v6096;

    // 0x14251678d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x8a;
    *(uint8_t*)0x7fff001fecde = 0xaf;
    *(uint8_t*)0x7fff001fecdd = 0x4f;
    *(uint8_t*)0x7fff001fecdc = 0xd;
    *(uint8_t*)0x7fff001fecdb = 0x4;
    *(uint8_t*)0x7fff001fecda = 0xd8;
    *(uint8_t*)0x7fff001fecd9 = 0x1f;
    *(uint64_t*)0x7fff001fecd8 = v6153;

    // 0x14251684e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x64;
    *(uint8_t*)0x7fff001fecce = 0x33;
    *(uint8_t*)0x7fff001feccd = 0x7a;
    *(uint8_t*)0x7fff001feccc = 0xb6;
    *(uint8_t*)0x7fff001feccb = 0x59;
    *(uint8_t*)0x7fff001fecca = 0xd9;
    *(uint8_t*)0x7fff001fecc9 = 0x3a;
    *(uint64_t*)0x7fff001fecc8 = v6348;

    // 0x1425168f1: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x1b;
    *(uint8_t*)0x7fff001fecd1 = 0x8;
    *(uint64_t*)0x7fff001fecd0 = v6520;

    // 0x142516906: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x65;
    *(uint8_t*)0x7fff001fecc6 = 0xb2;
    *(uint8_t*)0x7fff001fecc5 = 0xc1;
    *(uint8_t*)0x7fff001fecc4 = 0x5;
    *(uint8_t*)0x7fff001fecc3 = 0x9a;
    *(uint8_t*)0x7fff001fecc2 = 0x87;
    *(uint8_t*)0x7fff001fecc1 = 0x7c;
    *(uint64_t*)0x7fff001fecc0 = v6550;

    // 0x142516933: mov ecx, r14d
    *(bytes<0>*)<sym> = t784;

    // 0x142516963: mov ecx, r14d
    *(bytes<0>*)<sym> = t784;

    // 0x1425169a3: mov ecx, r14d
    *(bytes<0>*)<sym> = t784;

    // 0x1425169c8: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xa3;
    *(uint8_t*)0x7fff001fedd6 = 0x37;
    *(uint8_t*)0x7fff001fedd5 = 0xcf;
    *(uint8_t*)0x7fff001fedd4 = 0x43;
    *(uint8_t*)0x7fff001fedd3 = 0xb6;
    *(uint8_t*)0x7fff001fedd2 = 0x30;
    *(uint8_t*)0x7fff001fedd1 = 0xa1;
    *(uint64_t*)0x7fff001fedd0 = v6774;

    // 0x1425169f7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6826;

    // 0x142516a23: mov ecx, r14d
    *(bytes<0>*)<sym> = t784;

    // 0x142516a47: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x69bcd04fcaa62538;

    // 0x142516a6b: mov ecx, r14d
    *(bytes<0>*)<sym> = t784;

    // 0x142516a7c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6988;

    // 0x142516acc: mov ecx, eax
    *(bytes<0>*)<sym> = t785;

    // 0x142516b03: mov ecx, eax
    *(bytes<0>*)<sym> = t786;

    // 0x142516b34: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7214;

    // 0x142516b52: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t787;
    *(uint8_t*)0x7fff001fee2e = t787;

    // 0x142516b7a: mov ecx, eax
    *(bytes<0>*)<sym> = t788;

    // 0x142516bc4: mov ecx, eax
    *(bytes<0>*)<sym> = t789;

    // 0x142516be2: cmp r10, rax
    *(bytes<0>*)<sym> = t790;

    // 0x142516beb: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t791;
    *(uint8_t*)0x7fff001fee2f = t791;

    // 0x142516c13: mov ecx, eax
    *(bytes<0>*)<sym> = t792;

    // 0x142516c1e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7480;

    // 0x142516c2c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t793;
    *(uint8_t*)0x7fff001fed76 = t794;
    *(uint8_t*)0x7fff001fed75 = t795;
    *(uint8_t*)0x7fff001fed74 = t796;
    *(uint8_t*)0x7fff001fed73 = t797;
    *(uint8_t*)0x7fff001fed72 = t798;
    *(uint8_t*)0x7fff001fed71 = t799;
    *(uint64_t*)0x7fff001fed70 = v7509;

    // 0x142516c3c: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7103;

    // 0x142516c46: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7231;

    // 0x142516c90: mov ecx, edx
    *(bytes<0>*)<sym> = t800;

    // 0x142516cbe: mov ecx, edx
    *(bytes<0>*)<sym> = t801;

    // 0x142516cf7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7751;

    // 0x142516d0f: cmp r14, rcx
    *(bytes<0>*)<sym> = t802;

    // 0x142516d2d: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffffcdd7bf68d1a52efa;

    // 0x142516d35: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7821;

    // 0x142516d62: mov ecx, ebx
    *(bytes<0>*)<sym> = t803;

    // 0x142516d7f: mov dword ptr [rcx + rbx], r12d
    *(uint8_t*)0x7fff001fec63 = t781;
    *(uint8_t*)0x7fff001fec62 = t782;
    *(uint8_t*)0x7fff001fec61 = t783;
    *(uint32_t*)0x7fff001fec60 = v6096;

    // 0x142516d97: cmp r14, rcx
    *(bytes<0>*)<sym> = t804;

    // 0x142516d9e: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = t805;
    *(uint8_t*)0x7fff001fee2d = t805;

    // 0x142516dc5: mov ecx, edx
    *(bytes<0>*)<sym> = t806;

    // 0x142516dd1: mov r12d, r15d
    *(bytes<0>*)<sym> = t807;

    // 0x142516de9: cmp r14, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x142516def: mov ebx, edx
    *(bytes<0>*)<sym> = t809;

    // 0x142516df1: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t810;
    *(uint32_t*)0x7fff001fed44 = t809;

    // 0x142516e1a: mov ecx, edx
    *(bytes<0>*)<sym> = t811;

    // 0x142516e29: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t812;
    *(uint8_t*)0x7fff001fed7e = t813;
    *(uint8_t*)0x7fff001fed7d = t814;
    *(uint8_t*)0x7fff001fed7c = t815;
    *(uint8_t*)0x7fff001fed7b = t816;
    *(uint8_t*)0x7fff001fed7a = t817;
    *(uint8_t*)0x7fff001fed79 = t818;
    *(uint64_t*)0x7fff001fed78 = v8093;

    // 0x142516e78: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8183;

    // 0x142516e82: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0x6;
    *(uint8_t*)0x7fff001fed8d = 0x6f;
    *(uint8_t*)0x7fff001fed8c = 0x44;
    *(uint8_t*)0x7fff001fed8b = 0xa3;
    *(uint8_t*)0x7fff001fed8a = 0xab;
    *(uint8_t*)0x7fff001fed89 = 0xdf;
    *(uint64_t*)0x7fff001fed88 = v8207;

    // 0x142516f5c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t819;
    *(uint8_t*)0x7fff001fedae = t820;
    *(uint8_t*)0x7fff001fedad = t821;
    *(uint8_t*)0x7fff001fedac = t822;
    *(uint8_t*)0x7fff001fedab = t823;
    *(uint8_t*)0x7fff001fedaa = t824;
    *(uint8_t*)0x7fff001feda9 = t825;
    *(uint64_t*)0x7fff001feda8 = v8456;

    // 0x142516f71: sub eax, ecx
    *(bytes<0>*)<sym> = t826;

    // 0x142516f73: add eax, 0x8bdc176e
    *(bytes<0>*)<sym> = t827;

    // 0x142516f78: imul eax, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t828;

    // 0x142516f7f: lea r8d, [rcx + rax]
    *(bytes<0>*)<sym> = t829;

    // 0x142516f83: add r8d, 0x7423e892
    *(bytes<0>*)<sym> = t830;

    // 0x142516fb5: add edx, 0x20
    *(bytes<0>*)<sym> = t831;

    // 0x142516fbe: and edx, r9d
    *(bytes<0>*)<sym> = t832;

    // 0x142516fc1: cmp edx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t833;

    // 0x142516fce: adc edi, 0
    *(bytes<0>*)<sym> = t834;

    // 0x142516fda: and esi, r9d
    *(bytes<0>*)<sym> = t835;

    // 0x142516fdd: cmp esi, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t836;

    // 0x142517003: mov qword ptr [rsi + r9], rax
    *(uint8_t*)0x7fff001fec67 = 0xa3;
    *(uint8_t*)0x7fff001fec66 = 0x37;
    *(uint8_t*)0x7fff001fec65 = 0xcf;
    *(uint8_t*)0x7fff001fec64 = 0x43;
    *(uint8_t*)0x7fff001fec63 = 0xb6;
    *(uint8_t*)0x7fff001fec62 = 0x30;
    *(uint8_t*)0x7fff001fec61 = 0xa1;
    *(uint64_t*)0x7fff001fec60 = v8651;

    // 0x142517007: movzx esi, di
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x142517059: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t839;
    *(uint8_t*)0x7fff001fedbe = t840;
    *(uint8_t*)0x7fff001fedbd = t841;
    *(uint8_t*)0x7fff001fedbc = t842;
    *(uint8_t*)0x7fff001fedbb = t843;
    *(uint8_t*)0x7fff001fedba = t844;
    *(uint8_t*)0x7fff001fedb9 = t845;
    *(uint64_t*)0x7fff001fedb8 = v8777;

    // 0x14251705d: mov eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t846;

    // 0x14251709c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t847;
    *(uint8_t*)0x7fff001fedc6 = t848;
    *(uint8_t*)0x7fff001fedc5 = t849;
    *(uint8_t*)0x7fff001fedc4 = t850;
    *(uint8_t*)0x7fff001fedc3 = t851;
    *(uint8_t*)0x7fff001fedc2 = t852;
    *(uint8_t*)0x7fff001fedc1 = t853;
    *(uint64_t*)0x7fff001fedc0 = v8869;

    // 0x1425170b1: mov edx, ecx
    *(bytes<0>*)<sym> = t854;

    // 0x1425170fa: mov ecx, edx
    *(bytes<0>*)<sym> = t855;

    // 0x14251710b: movzx r10d, cl
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x142517135: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t858;
    *(uint8_t*)0x7fff001fed66 = t859;
    *(uint8_t*)0x7fff001fed65 = t860;
    *(uint8_t*)0x7fff001fed64 = t861;
    *(uint8_t*)0x7fff001fed63 = t862;
    *(uint8_t*)0x7fff001fed62 = t863;
    *(uint8_t*)0x7fff001fed61 = t864;
    *(uint64_t*)0x7fff001fed60 = v9039;

    // 0x1425171ae: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t865;
    *(uint8_t*)0x7fff001fee16 = t866;
    *(uint8_t*)0x7fff001fee15 = t867;
    *(uint8_t*)0x7fff001fee14 = t868;
    *(uint8_t*)0x7fff001fee13 = t869;
    *(uint8_t*)0x7fff001fee12 = t870;
    *(uint8_t*)0x7fff001fee11 = t871;
    *(uint64_t*)0x7fff001fee10 = v9197;

    // 0x14251721f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8771;

    // 0x14251722d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9353;

    // 0x142517249: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t872;
    *(uint8_t*)0x7fff001fed5e = t873;
    *(uint8_t*)0x7fff001fed5d = t874;
    *(uint8_t*)0x7fff001fed5c = t875;
    *(uint8_t*)0x7fff001fed5b = t876;
    *(uint8_t*)0x7fff001fed5a = t877;
    *(uint8_t*)0x7fff001fed59 = t878;
    *(uint64_t*)0x7fff001fed58 = v9388;

    // 0x142517250: mov eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t879;

    // 0x14251729d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t880;
    *(uint8_t*)0x7fff001fede6 = t881;
    *(uint8_t*)0x7fff001fede5 = t882;
    *(uint8_t*)0x7fff001fede4 = t883;
    *(uint8_t*)0x7fff001fede3 = t884;
    *(uint8_t*)0x7fff001fede2 = t885;
    *(uint8_t*)0x7fff001fede1 = t886;
    *(uint64_t*)0x7fff001fede0 = v9502;

    // 0x1425172d6: mov ecx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t809;

    // 0x142517306: movzx r13d, cl
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x142517320: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t889;
    *(uint8_t*)0x7fff001fed4e = t890;
    *(uint8_t*)0x7fff001fed4d = t891;
    *(uint8_t*)0x7fff001fed4c = t892;
    *(uint8_t*)0x7fff001fed4b = t893;
    *(uint8_t*)0x7fff001fed4a = t894;
    *(uint8_t*)0x7fff001fed49 = t895;
    *(uint64_t*)0x7fff001fed48 = v9657;

    // 0x14251733f: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9680;

    // 0x142517383: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x89;
    *(uint8_t*)0x7fff001fed56 = 0x61;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0x7b;
    *(uint8_t*)0x7fff001fed53 = 0x29;
    *(uint8_t*)0x7fff001fed52 = 0x34;
    *(uint8_t*)0x7fff001fed51 = 0x91;
    *(uint64_t*)0x7fff001fed50 = v9748;

    // 0x142517394: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t896;
    *(uint8_t*)0x7fff001fed9e = t897;
    *(uint8_t*)0x7fff001fed9d = t898;
    *(uint8_t*)0x7fff001fed9c = t899;
    *(uint8_t*)0x7fff001fed9b = t900;
    *(uint8_t*)0x7fff001fed9a = t901;
    *(uint8_t*)0x7fff001fed99 = t902;
    *(uint64_t*)0x7fff001fed98 = v9769;

    // 0x1425173ab: mov eax, r8d
    *(bytes<0>*)<sym> = t903;

    // 0x1425173ae: and eax, 0x2cef3e
    *(bytes<0>*)<sym> = t904;

    // 0x1425173b3: add eax, eax
    *(bytes<0>*)<sym> = t905;

    // 0x1425173b5: lea esi, [r8 - 0x5310c2]
    *(bytes<0>*)<sym> = t906;

    // 0x1425173c1: and esi, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x1425173c3: neg eax
    *(bytes<0>*)<sym> = t908;

    // 0x1425173c5: lea r15d, [r8 + rax]
    *(bytes<0>*)<sym> = t909;

    // 0x1425173c9: add r15d, 0xffacef3e
    *(bytes<0>*)<sym> = t910;

    // 0x1425173d0: and r15d, ecx
    *(bytes<0>*)<sym> = t911;

    // 0x1425173e7: and r11d, 0xffc4a745
    *(bytes<0>*)<sym> = t912;

    // 0x1425173f0: cmp esi, 0xacef3e
    *(bytes<0>*)<sym> = t913;

    // 0x1425173fb: cmp r15d, esi
    *(bytes<0>*)<sym> = t914;

    // 0x142517401: lea r10d, [rdx + rax]
    *(bytes<0>*)<sym> = t915;

    // 0x142517405: add r10d, 0xffe253a2
    *(bytes<0>*)<sym> = t916;

    // 0x14251740f: and esi, r12d
    *(bytes<0>*)<sym> = t917;

    // 0x142517412: sub r10d, r11d
    *(bytes<0>*)<sym> = t918;

    // 0x142517415: sub r10d, ebx
    *(bytes<0>*)<sym> = t919;

    // 0x142517418: and r12d, r10d
    *(bytes<0>*)<sym> = t920;

    // 0x142517422: add eax, edx
    *(bytes<0>*)<sym> = t921;

    // 0x142517424: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = t922;
    *(uint8_t*)0x7fff001fee26 = t923;
    *(uint8_t*)0x7fff001fee25 = t924;
    *(uint8_t*)0x7fff001fee24 = t925;
    *(uint32_t*)0x7fff001fee24 = v9982;

    // 0x142517432: and r8d, 0xe33
    *(bytes<0>*)<sym> = t926;

    // 0x14251743b: cmp esi, 0xe253a2
    *(bytes<0>*)<sym> = t927;

    // 0x142517446: test dword ptr [rbp - 0xc], 0xffffff
    *(bytes<0>*)<sym> = t928;

    // 0x142517450: and eax, edx
    *(bytes<0>*)<sym> = t929;

    // 0x142517452: or eax, ecx
    *(bytes<0>*)<sym> = t930;

    // 0x142517454: add r11d, ebx
    *(bytes<0>*)<sym> = t931;

    // 0x142517457: neg r11d
    *(bytes<0>*)<sym> = t932;

    // 0x14251745c: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t933;

    // 0x142517466: and ecx, ebx
    *(bytes<0>*)<sym> = t934;

    // 0x14251746a: cmp r12d, esi
    *(bytes<0>*)<sym> = t935;

    // 0x14251747b: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xf;
    *(uint8_t*)0x7fff001fee46 = 0x6;
    *(uint8_t*)0x7fff001fee45 = 0x6f;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0xa3;
    *(uint8_t*)0x7fff001fee42 = 0xab;
    *(uint8_t*)0x7fff001fee41 = 0xdf;
    *(uint64_t*)0x7fff001fee40 = v10130;

    // 0x142517486: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t936;
    *(uint8_t*)0x7fff001fee4e = t937;
    *(uint8_t*)0x7fff001fee4d = t938;
    *(uint8_t*)0x7fff001fee4c = t939;
    *(uint8_t*)0x7fff001fee4b = t940;
    *(uint8_t*)0x7fff001fee4a = t941;
    *(uint8_t*)0x7fff001fee49 = t942;
    *(uint64_t*)0x7fff001fee48 = v10143;

    // 0x14251748f: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t943;
    *(uint8_t*)0x7fff001fee76 = t944;
    *(uint8_t*)0x7fff001fee75 = t945;
    *(uint8_t*)0x7fff001fee74 = t946;
    *(uint8_t*)0x7fff001fee73 = t947;
    *(uint8_t*)0x7fff001fee72 = t948;
    *(uint8_t*)0x7fff001fee71 = t949;
    *(uint64_t*)0x7fff001fee70 = v10156;

    // 0x142517498: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t950;
    *(uint8_t*)0x7fff001fee96 = t951;
    *(uint8_t*)0x7fff001fee95 = t952;
    *(uint8_t*)0x7fff001fee94 = t953;
    *(uint8_t*)0x7fff001fee93 = t954;
    *(uint8_t*)0x7fff001fee92 = t955;
    *(uint8_t*)0x7fff001fee91 = t956;
    *(uint64_t*)0x7fff001fee90 = v10169;

    // 0x1425174a4: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t957;
    *(uint8_t*)0x7fff001feeee = t958;
    *(uint8_t*)0x7fff001feeed = t959;
    *(uint8_t*)0x7fff001feeec = t960;
    *(uint8_t*)0x7fff001feeeb = t961;
    *(uint8_t*)0x7fff001feeea = t962;
    *(uint8_t*)0x7fff001feee9 = t963;
    *(uint64_t*)0x7fff001feee8 = v10182;

    // 0x1425174b0: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t964;
    *(uint8_t*)0x7fff001fef2e = t965;
    *(uint8_t*)0x7fff001fef2d = t966;
    *(uint8_t*)0x7fff001fef2c = t967;
    *(uint8_t*)0x7fff001fef2b = t968;
    *(uint8_t*)0x7fff001fef2a = t969;
    *(uint8_t*)0x7fff001fef29 = t970;
    *(uint64_t*)0x7fff001fef28 = v10195;

    // 0x1425174bc: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10208;

    // 0x1425174cb: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t971;
    *(uint8_t*)0x7fff001fef3e = t972;
    *(uint8_t*)0x7fff001fef3d = t973;
    *(uint8_t*)0x7fff001fef3c = t974;
    *(uint8_t*)0x7fff001fef3b = t975;
    *(uint8_t*)0x7fff001fef3a = t976;
    *(uint8_t*)0x7fff001fef39 = t977;
    *(uint64_t*)0x7fff001fef38 = v10221;

    // 0x1425174d3: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t978;
    *(uint8_t*)0x7fff001fef66 = t979;
    *(uint8_t*)0x7fff001fef65 = t980;
    *(uint8_t*)0x7fff001fef64 = t981;
    *(uint8_t*)0x7fff001fef63 = t982;
    *(uint8_t*)0x7fff001fef62 = t983;
    *(uint8_t*)0x7fff001fef61 = t984;
    *(uint64_t*)0x7fff001fef60 = v9478;

    // 0x1425174df: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t985;
    *(uint8_t*)0x7fff001fef96 = t986;
    *(uint8_t*)0x7fff001fef95 = t987;
    *(uint8_t*)0x7fff001fef94 = t988;
    *(uint8_t*)0x7fff001fef93 = t989;
    *(uint8_t*)0x7fff001fef92 = t990;
    *(uint8_t*)0x7fff001fef91 = t991;
    *(uint64_t*)0x7fff001fef90 = v10245;

    // 0x1425174ee: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t992;
    *(uint8_t*)0x7fff001fefae = t993;
    *(uint8_t*)0x7fff001fefad = t994;
    *(uint8_t*)0x7fff001fefac = t995;
    *(uint8_t*)0x7fff001fefab = t996;
    *(uint8_t*)0x7fff001fefaa = t997;
    *(uint8_t*)0x7fff001fefa9 = t998;
    *(uint64_t*)0x7fff001fefa8 = v10258;

    // 0x1425174f6: mov qword ptr [r12 + 0x160], r13
    *(uint8_t*)0x7fff001fefa7 = t999;
    *(uint8_t*)0x7fff001fefa6 = t1000;
    *(uint8_t*)0x7fff001fefa5 = t1001;
    *(uint8_t*)0x7fff001fefa4 = t1002;
    *(uint8_t*)0x7fff001fefa3 = t1003;
    *(uint8_t*)0x7fff001fefa2 = t1004;
    *(uint8_t*)0x7fff001fefa1 = t1005;
    *(uint64_t*)0x7fff001fefa0 = v9649;

    // 0x142517501: or edx, ecx
    *(bytes<0>*)<sym> = t1006;

    // 0x142517503: add edx, r8d
    *(bytes<0>*)<sym> = t1007;

    // 0x142517506: add eax, r10d
    *(bytes<0>*)<sym> = t1008;

    // 0x142517509: sub eax, edx
    *(bytes<0>*)<sym> = t1009;

    // 0x142517518: add eax, 0x719
    *(bytes<0>*)<sym> = t1010;

    // 0x142517590: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10477;

    // 0x1425175f8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0x62;
    *(uint8_t*)0x7fff001fefdd = 0xdf;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0x51;
    *(uint8_t*)0x7fff001fefda = 0xa8;
    *(uint8_t*)0x7fff001fefd9 = 0xfa;
    *(uint64_t*)0x7fff001fefd8 = v10583;

    // 0x142517676: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1011;
    *(uint8_t*)0x7fff001fefe6 = t1012;
    *(uint8_t*)0x7fff001fefe5 = t1013;
    *(uint8_t*)0x7fff001fefe4 = t1014;
    *(uint8_t*)0x7fff001fefe3 = t1015;
    *(uint8_t*)0x7fff001fefe2 = t1016;
    *(uint8_t*)0x7fff001fefe1 = t1017;
    *(uint64_t*)0x7fff001fefe0 = v10704;

    // 0x1404309e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1404309ea;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1018;

    // 0x1404309f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1404309f6;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1019;
    *(uint8_t*)0x7fff001feff6 = t1020;
    *(uint8_t*)0x7fff001feff5 = t1021;
    *(uint8_t*)0x7fff001feff4 = t1022;
    *(uint8_t*)0x7fff001feff3 = t1023;
    *(uint8_t*)0x7fff001feff2 = t1024;
    *(uint8_t*)0x7fff001feff1 = t1025;
    *(uint64_t*)0x7fff001feff0 = v10935;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1026;
    *(uint8_t*)0x7fff001fefee = t1027;
    *(uint8_t*)0x7fff001fefed = t1028;
    *(uint8_t*)0x7fff001fefec = t1029;
    *(uint8_t*)0x7fff001fefeb = t1030;
    *(uint8_t*)0x7fff001fefea = t1031;
    *(uint8_t*)0x7fff001fefe9 = t1032;
    *(uint64_t*)0x7fff001fefe8 = v10967;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1033;
    *(uint8_t*)0x7fff001fefe6 = t1034;
    *(uint8_t*)0x7fff001fefe5 = t1035;
    *(uint8_t*)0x7fff001fefe4 = t1036;
    *(uint8_t*)0x7fff001fefe3 = t1037;
    *(uint8_t*)0x7fff001fefe2 = t1038;
    *(uint8_t*)0x7fff001fefe1 = t1039;
    *(uint64_t*)0x7fff001fefe0 = v10965;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xe7667b2c577bd928: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1040;
    *(uint8_t*)0xa809c92c4e91020a = t1040;

    // 0xe7667b2c577bd92a: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1041;
    *(uint8_t*)0xa809c92c4e91020a = t1041;

    // 0xe7667b2c577bd92c: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1042;
    *(uint8_t*)0xa809c92c4e91020a = t1042;

    // 0xe7667b2c577bd92e: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1043;
    *(uint8_t*)0xa809c92c4e91020a = t1043;

    // 0xe7667b2c577bd930: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1044;
    *(uint8_t*)0xa809c92c4e91020a = t1044;

    // 0xe7667b2c577bd932: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1045;
    *(uint8_t*)0xa809c92c4e91020a = t1045;

    // 0xe7667b2c577bd934: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1046;
    *(uint8_t*)0xa809c92c4e91020a = t1046;

    // 0xe7667b2c577bd936: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1047;
    *(uint8_t*)0xa809c92c4e91020a = t1047;

    // 0xe7667b2c577bd938: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1048;
    *(uint8_t*)0xa809c92c4e91020a = t1048;

    // 0xe7667b2c577bd93a: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1049;
    *(uint8_t*)0xa809c92c4e91020a = t1049;

    // 0xe7667b2c577bd93c: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1050;
    *(uint8_t*)0xa809c92c4e91020a = t1050;

    // 0xe7667b2c577bd93e: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1051;
    *(uint8_t*)0xa809c92c4e91020a = t1051;

    // 0xe7667b2c577bd940: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1052;
    *(uint8_t*)0xa809c92c4e91020a = t1052;

    // 0xe7667b2c577bd942: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1053;
    *(uint8_t*)0xa809c92c4e91020a = t1053;

    // 0xe7667b2c577bd944: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1054;
    *(uint8_t*)0xa809c92c4e91020a = t1054;

    // 0xe7667b2c577bd946: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1055;
    *(uint8_t*)0xa809c92c4e91020a = t1055;

    // 0xe7667b2c577bd948: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1056;
    *(uint8_t*)0xa809c92c4e91020a = t1056;

    // 0xe7667b2c577bd94a: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1057;
    *(uint8_t*)0xa809c92c4e91020a = t1057;

    // 0xe7667b2c577bd94c: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1058;
    *(uint8_t*)0xa809c92c4e91020a = t1058;

    // 0xe7667b2c577bd94e: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1059;
    *(uint8_t*)0xa809c92c4e91020a = t1059;

    // 0xe7667b2c577bd950: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1060;
    *(uint8_t*)0xa809c92c4e91020a = t1060;

    // 0xe7667b2c577bd952: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1061;
    *(uint8_t*)0xa809c92c4e91020a = t1061;

    // 0xe7667b2c577bd954: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1062;
    *(uint8_t*)0xa809c92c4e91020a = t1062;

    // 0xe7667b2c577bd956: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1063;
    *(uint8_t*)0xa809c92c4e91020a = t1063;

    // 0xe7667b2c577bd958: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1064;
    *(uint8_t*)0xa809c92c4e91020a = t1064;

    // 0xe7667b2c577bd95a: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1065;
    *(uint8_t*)0xa809c92c4e91020a = t1065;

    // 0xe7667b2c577bd95c: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1066;
    *(uint8_t*)0xa809c92c4e91020a = t1066;

    // 0xe7667b2c577bd95e: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1067;
    *(uint8_t*)0xa809c92c4e91020a = t1067;

    // 0xe7667b2c577bd960: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1068;
    *(uint8_t*)0xa809c92c4e91020a = t1068;

    // 0xe7667b2c577bd962: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1069;
    *(uint8_t*)0xa809c92c4e91020a = t1069;

    // 0xe7667b2c577bd964: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1070;
    *(uint8_t*)0xa809c92c4e91020a = t1070;

    // 0xe7667b2c577bd966: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1071;
    *(uint8_t*)0xa809c92c4e91020a = t1071;

    // 0xe7667b2c577bd968: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1072;
    *(uint8_t*)0xa809c92c4e91020a = t1072;

    // 0xe7667b2c577bd96a: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1073;
    *(uint8_t*)0xa809c92c4e91020a = t1073;

    // 0xe7667b2c577bd96c: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1074;
    *(uint8_t*)0xa809c92c4e91020a = t1074;

    // 0xe7667b2c577bd96e: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1075;
    *(uint8_t*)0xa809c92c4e91020a = t1075;

    // 0xe7667b2c577bd970: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1076;
    *(uint8_t*)0xa809c92c4e91020a = t1076;

    // 0xe7667b2c577bd972: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1077;
    *(uint8_t*)0xa809c92c4e91020a = t1077;

    // 0xe7667b2c577bd974: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1078;
    *(uint8_t*)0xa809c92c4e91020a = t1078;

    // 0xe7667b2c577bd976: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1079;
    *(uint8_t*)0xa809c92c4e91020a = t1079;

    // 0xe7667b2c577bd978: add byte ptr [rax], al
    *(uint8_t*)0xa809c92c4e91020a = t1080;
    *(uint8_t*)0xa809c92c4e91020a = t1080;
```
