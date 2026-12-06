# Devirtualized pseudocode — chain bdll_1803a85a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a85a7` |
| seed | `0x778f08b48b4a507b` |
| insns_emulated | `4187` |
| expected_insns | `769` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42d739e94c26fd09` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1725 |
| raw mem_writes | 6803 |
| stmts after lifting | 4106 |
| constant-only writes before fold | 2168 |
| constant-only writes after fold  | 2168 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 1637 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x147b018df2d3b29c
   rcx = 0x3f9383a5dca96691
   rdx = 0x4
   r12 = 0x0
   r13 = 0x321f26008c9f9817
   rsp = 0x7fff001fef48
   rip = 0x42d739e94c26fd0b
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v2798 - v2943)
    t3 = (v2958 + v2950)
    t4 = (v2943 + v2792)
    t5 = (v3152 & v3150)
    t6 = (0x8 + v3012)
    t7 = (v3161 & v3150)
    t8 = (v3170 >> 0x2a)
    t9 = zext<?>(v3187)
   t10 = (v3188 << 0x2a)
   t11 = (v3196 | v3163)
   t12 = (v3212 - v3203)
   t13 = (v3615 ^ v3613)
   t14 = (v3617 * v3613)
   t15 = (v3628 >> 0x3c)
   t16 = (v3637 >> 0x20)
   t17 = (v3639 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t18 = (v3646 ^ v3624)
   t19 = (v3660 * v3613)
   t20 = (v3673 ^ v3671)
   t21 = (v3675 * v3671)
   t22 = (v3686 >> 0x3c)
   t23 = (v3695 >> 0x20)
   t24 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t25 = (v3704 ^ v3682)
   t26 = (v3720 ^ v3718)
   t27 = (v3722 * v3718)
   t28 = (v3733 >> 0x3c)
   t29 = (v3742 >> 0x20)
   t30 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t31 = (v3711 * v3671)
   t32 = (v3751 ^ v3729)
   t33 = (v3762 * v3718)
   t34 = (v3769 ^ v3758)
   t35 = (v3782 ^ v3780)
   t36 = (v3784 * v3780)
   t37 = (v3795 >> 0x3c)
   t38 = (v3804 >> 0x20)
   t39 = (v3806 >> (zext<64>(extract<7:0>(v3797)) & 0x3f))
   t40 = (v3820 ^ v3773)
   t41 = (v3813 ^ v3791)
   t42 = (v3829 * v3780)
   t43 = (v3836 ^ v3758)
   t44 = (v3847 ^ v3840)
   t45 = (v3667 ^ v3758)
   t46 = (v3905 + v3887)
   t47 = (v3849 | v3822)
   t48 = concat(0x0, ((v3927 == 1) ? 0x1 : 0x0))
   t49 = (v3933 ^ v3931)
   t50 = (v3935 * v3931)
   t51 = (v3946 >> 0x3c)
   t52 = (v3966 >> 0x20)
   t53 = (v3968 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t54 = (v3975 ^ v3942)
   t55 = (v3995 * v3931)
   t56 = (v4002 ^ v3758)
   t57 = concat(0x0, ((v4028 == 1) ? 0x1 : 0x0))
   t58 = (v4036 ^ v4034)
   t59 = (v4038 * v4034)
   t60 = (v4049 >> 0x3c)
   t61 = (v4058 >> 0x20)
   t62 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t63 = zext<?>(v4074)
   t64 = (v4067 ^ v4045)
   t65 = (v4093 * v4034)
   t66 = (v4106 ^ v4104)
   t67 = (v4108 * v4104)
   t68 = (v4119 >> 0x3c)
   t69 = (v4128 >> 0x20)
   t70 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t71 = (v4137 ^ v4115)
   t72 = (v4144 * v4104)
   t73 = (v4100 ^ v4151)
   t74 = (v4162 ^ v4155)
   t75 = (v4173 ^ v4171)
   t76 = (v4175 * v4171)
   t77 = (v4186 >> 0x3c)
   t78 = (v4195 >> 0x20)
   t79 = (v4197 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t80 = (v4204 ^ v4182)
   t81 = (v4211 * v4171)
   t82 = (v4218 ^ v4151)
   t83 = (v4231 ^ v4229)
   t84 = (v4233 * v4229)
   t85 = (v4244 >> 0x3c)
   t86 = (v4253 >> 0x20)
   t87 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
   t88 = (v4269 ^ v4222)
   t89 = (v4271 | v4164)
   t90 = (v4262 ^ v4240)
   t91 = (v4285 * v4229)
   t92 = (v4292 ^ v4151)
   t93 = (v4303 ^ v4296)
   t94 = (v3907 * v4075)
   t95 = (v4329 - v4312)
   t96 = (v4305 | v4278)
   t97 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
   t98 = (v4361 ^ v4359)
   t99 = (v4363 * v4359)
  t100 = (v4374 >> 0x3c)
  t101 = (v4383 >> 0x20)
  t102 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
  t103 = zext<?>(v4399)
  t104 = (v4392 ^ v4370)
  t105 = (v4418 * v4359)
  t106 = (v4425 ^ v4151)
  t107 = (v4339 + v4312)
  t108 = (v4455 - v4447)
  t109 = (v4465 + v4457)
  t110 = (v4467 * v4400)
  t111 = (v4475 + v4447)
  t112 = (v4685 - v4479)
  t113 = (v4880 - v4479)
  t114 = (v4916 ^ v4914)
  t115 = (v4918 * v4914)
  t116 = (v4929 >> 0x3c)
  t117 = (v4938 >> 0x20)
  t118 = (v4940 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
  t119 = (v4954 + v4906)
  t120 = (v4947 ^ v4925)
  t121 = (v4964 * v4914)
  t122 = (v4977 ^ v4975)
  t123 = (v4979 * v4975)
  t124 = (v4990 >> 0x3c)
  t125 = (v4999 >> 0x20)
  t126 = (v5001 >> (zext<64>(extract<7:0>(v4992)) & 0x3f))
  t127 = (v5008 ^ v4986)
  t128 = (v5015 * v4975)
  t129 = (v5022 ^ v4971)
  t130 = (v5033 ^ v5026)
  t131 = (v5044 ^ v5042)
  t132 = (v5046 * v5042)
  t133 = (v5057 >> 0x3c)
  t134 = (v5066 >> 0x20)
  t135 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
  t136 = (v5075 ^ v5053)
  t137 = (v5082 * v5042)
  t138 = (v5089 ^ v4971)
  t139 = (v5102 ^ v5100)
  t140 = (v5104 * v5100)
  t141 = (v5115 >> 0x3c)
  t142 = (v5124 >> 0x20)
  t143 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t144 = (v5140 ^ v5093)
  t145 = (v5142 | v5035)
  t146 = (v5133 ^ v5111)
  t147 = (v5156 * v5100)
  t148 = (v5163 ^ v4971)
  t149 = (v5174 ^ v5167)
  t150 = (v5208 - v5200)
  t151 = (v5176 | v5149)
  t152 = concat(0x0, ((v5247 == 1) ? 0x1 : 0x0))
  t153 = (v5260 ^ v5258)
  t154 = (v5262 * v5258)
  t155 = (v5273 >> 0x3c)
  t156 = (v5282 >> 0x20)
  t157 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t158 = (v5291 ^ v5269)
  t159 = (v5298 * v5258)
  t160 = (v5305 ^ v4971)
  t161 = (v5309 - v4479)
  t162 = (v5348 + v5340)
  t163 = (v5200 + v2968)
  t164 = (v5374 + v5366)
  t165 = (v3012 - v5407)
  t166 = (v5423 * v5407)
  t167 = (v5425 - v5419)
  t168 = (v5429 * v5437)
  t169 = (v5439 + v5419)
  t170 = (v5451 * v4075)
  t171 = (v5457 + v5453)
  t172 = (v5453 - v5467)
  t173 = (v5490 + v5482)
  t174 = (v5492 * v5437)
  t175 = (v5482 - v5500)
  t176 = (v5523 + v5515)
  t177 = (v5558 + v5550)
  t178 = (v5593 + v5585)
  t179 = (v5628 + v5620)
  t180 = (v5407 + v5443)
  t181 = -(v5443)
  t182 = -(v5824)
  t183 = (v5853 * v5824)
  t184 = (v5855 - v5849)
  t185 = (v5859 * v5742)
  t186 = (v5867 + v5849)
  t187 = (v5873 + v5824)
  t188 = -(v5873)
  t189 = (v5891 - v5824)
  t190 = (v5911 + v5893)
  t191 = (v5903 ^ v3096)
  t192 = (v5921 + v5893)
  t193 = -(v6007)
  t194 = (v6023 * v6007)
  t195 = (v6025 - v6019)
  t196 = (v6031 * v5871)
  t197 = (v6039 + v6019)
  t198 = (v6090 - v6043)
  t199 = (v6043 + v6029)
  t200 = -(v6043)
  t201 = (v6096 - v6029)
  t202 = (v6178 ^ v3096)
  t203 = (v6193 - v6186)
  t204 = (v5753 * v6195)
  t205 = (v6203 + v6186)
  t206 = (v6186 - v6215)
  t207 = (v6229 * v6215)
  t208 = (v6231 - v6225)
  t209 = (v6235 * v6243)
  t210 = (v6245 + v6225)
  t211 = (v6215 + v6249)
  t212 = -(v6249)
  t213 = (v6417 + v3887)
  t214 = (v6419 * v6427)
  t215 = (v6433 - v6429)
  t216 = (v6443 + v6435)
  t217 = (v6445 * v6243)
  t218 = (v6453 + v6429)
  t219 = (v6465 - v6457)
  t220 = (v6479 - v6457)
  t221 = (v6499 + v6497)
  t222 = (v6457 + v2968)
  t223 = (v6529 + v6521)
  t224 = (v6558 * v6427)
  t225 = (v6560 + v6325)
  t226 = (v6564 + v5467)
  t227 = (v6572 + v5500)
  t228 = (v6620 + v6612)
  t229 = (v6622 + v5388)
  t230 = (v6856 * v6854)
  t231 = (v6862 >> 0x20)
  t232 = (v6871 >> 0x3c)
  t233 = (v6864 >> (zext<64>(extract<7:0>(v6873)) & 0x3f))
  t234 = (v8217 & v8215)
  t235 = (0x8 + v8213)
  t236 = (v8215 & v8226)
  t237 = (v8235 >> 0x28)
  t238 = zext<?>(v8252)
  t239 = (v8253 << 0x28)
  t240 = (v8228 + v8270)
  t241 = (v8278 + v8261)
  t242 = (v8286 - v7662)
  t243 = (v8294 - v8188)
  t244 = (v8363 - v8310)
  t245 = (v8379 + v8310)
  t246 = zext<?>(v8510)
  t247 = zext<?>(v8513)
  t248 = zext<?>(v8521)
  t249 = zext<?>(v8526)
  t250 = (v8534 >> 0x15)
  t251 = zext<?>(v8543)
  t252 = zext<?>(v8546)
  t253 = zext<?>(v8562)
  t254 = (v8563 << 0x15)
  t255 = (v8527 | v8573)
  t256 = zext<?>(v8587)
  t257 = (v8595 >> 0x2a)
  t258 = zext<?>(v8604)
  t259 = zext<?>(v8607)
  t260 = zext<?>(v8623)
  t261 = (v8624 << 0x2a)
  t262 = (v8580 & v8641)
  t263 = (v8643 | v8634)
  t264 = zext<?>(v8657)
  t265 = (v8665 >> 0x3f)
  t266 = concat(0x3ffffffff, (((~(v8676) & ~(v8680)) == 1) ? 0x1 : 0x0))
  t267 = concat(0x3ffffffff, ((((~(v8676) & ~(v8680)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8667)))
  t268 = zext<?>(v8692)
  t269 = (v8693 << 0x3f)
  t270 = ((extract<0:0>((v8650 >> 0x3f)) == 0) ? v8650 : (v8650 & (v8650 - 0x8000000000000000)))
  t271 = (v8703 | v8695)
  t272 = (v8716 & v8712)
  t273 = (v8226 & v8712)
  t274 = (v8213 >> 0x25)
  t275 = zext<?>(v8747)
  t276 = (v8748 << 0x25)
  t277 = (v8756 | v8725)
  t278 = (v8763 - v8705)
  t279 = (v8780 + v8705)
  t280 = (v8811 - v8784)
  t281 = (v8803 + v8813)
  t282 = zext<?>(v8837)
  t283 = zext<?>(v8840)
  t284 = zext<?>(v8848)
  t285 = (v8856 >> 0x1e)
  t286 = zext<?>(v8876)
  t287 = zext<?>(v8879)
  t288 = zext<?>(v8895)
  t289 = zext<?>(v8904)
  t290 = (v8896 << 0x1e)
  t291 = (v8849 | v8912)
  t292 = (v8926 >> 0x3c)
  t293 = concat(extract<63:8>(v8928), (extract<7:0>(v8928) + zext<?>(v8937)))
  t294 = (v9087 & v8919)
  t295 = zext<?>(v9097)
  t296 = (v9098 << 0x3c)
  t297 = (v9089 - v8784)
  t298 = (v9107 + v9100)
  t299 = (v8784 + v8831)
  t300 = (v9115 - v8831)
  t301 = zext<?>(v9311)
  t302 = zext<?>(v9320)
  t303 = zext<?>(v9323)
  t304 = zext<?>(v9334)
  t305 = zext<?>(v9342)
  t306 = (v9372 >> 0x15)
  t307 = concat(0x0, (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0))
  t308 = concat(0x0, ((v9421 == 0) ? 0x1 : 0x0))
  t309 = zext<?>(v9425)
  t310 = zext<?>(v9436)
  t311 = zext<?>(v9445)
  t312 = (v9446 << 0x15)
  t313 = (v9343 | v9456)
  t314 = zext<?>(v9470)
  t315 = (v9309 >> 0x2a)
  t316 = zext<?>(v9494)
  t317 = zext<?>(v9503)
  t318 = zext<?>(v9512)
  t319 = concat(0x0, (((~(v9529) & ~(v9533)) == 1) ? 0x1 : 0x0))
  t320 = concat(0x0, ((v9549 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v9564)
  t322 = zext<?>(v9567)
  t323 = zext<?>(v9575)
  t324 = concat(0x0, ((v9602 == 0) ? 0x1 : 0x0))
  t325 = concat(0x0, ((v9602 == 1) ? 0x1 : 0x0))
  t326 = (v9463 & v9616)
  t327 = zext<?>(v9625)
  t328 = zext<?>(v9628)
  t329 = zext<?>(v9636)
  t330 = zext<?>(v9646)
  t331 = zext<?>(v9655)
  t332 = (v9656 << 0x2a)
  t333 = (v9618 | v9666)
  t334 = (v9689 >> 0x3f)
  t335 = zext<?>(v9698)
  t336 = zext<?>(v9706)
  t337 = zext<?>(v9717)
  t338 = zext<?>(v9725)
  t339 = zext<?>(v9734)
  t340 = concat(0x1fff, (((~(v9744) & ~(v9748)) == 1) ? 0x1 : 0x0))
  t341 = concat(0x0, (((v9549 == 1) ? 0x1 : 0x0) & (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0)))
  t342 = concat(0x0, ((((~(v9529) & ~(v9533)) == 1) ? 0x1 : 0x0) | (((v9549 == 1) ? 0x1 : 0x0) & (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0))))
  t343 = concat(extract<63:8>(v9752), ((v9775 == 1) ? 0x1 : 0x0))
  t344 = concat(extract<63:8>(v9752), (((v9775 == 1) ? 0x1 : 0x0) & ((((~(v9529) & ~(v9533)) == 1) ? 0x1 : 0x0) | (((v9549 == 1) ? 0x1 : 0x0) & (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0)))))
  t345 = concat(0x0, (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0)))
  t346 = concat(0x0, (((v9602 == 0) ? 0x1 : 0x0) | (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0))))
  t347 = concat(extract<63:8>(v9752), ((((v9775 == 1) ? 0x1 : 0x0) & ((((~(v9529) & ~(v9533)) == 1) ? 0x1 : 0x0) | (((v9549 == 1) ? 0x1 : 0x0) & (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0)))) | (((~(v9744) & ~(v9748)) == 1) ? 0x1 : 0x0)))
  t348 = concat(extract<63:8>(v9735), ((v9812 == 0) ? 0x1 : 0x0))
  t349 = concat(0x1fff, ((v9812 == 1) ? 0x1 : 0x0))
  t350 = concat(0x1fff, (((v9812 == 1) ? 0x1 : 0x0) & (((v9602 == 0) ? 0x1 : 0x0) | (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0)))))
  t351 = concat(0x1fff, ((((v9812 == 1) ? 0x1 : 0x0) & (((v9602 == 0) ? 0x1 : 0x0) | (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0)))) | ((v9812 == 0) ? 0x1 : 0x0)))
  t352 = concat(0x1fff, (((((v9812 == 1) ? 0x1 : 0x0) & (((v9602 == 0) ? 0x1 : 0x0) | (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0)))) | ((v9812 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v9691)))
  t353 = concat(0x1fff, ((((((v9812 == 1) ? 0x1 : 0x0) & (((v9602 == 0) ? 0x1 : 0x0) | (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0)))) | ((v9812 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v9691)) ^ ((((v9775 == 1) ? 0x1 : 0x0) & ((((~(v9529) & ~(v9533)) == 1) ? 0x1 : 0x0) | (((v9549 == 1) ? 0x1 : 0x0) & (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0)))) | (((~(v9744) & ~(v9748)) == 1) ? 0x1 : 0x0))))
  t354 = zext<?>(v9847)
  t355 = (v9848 << 0x3f)
  t356 = ((extract<0:0>((v9673 >> 0x3f)) == 0) ? v9673 : (v9673 & (v9673 - 0x8000000000000000)))
  t357 = (v9858 | v9850)
  t358 = (v9867 - v9860)
  t359 = -(v9860)
  t360 = (v9885 - v9879)
  t361 = (v9929 - v9860)
  t362 = (v9936 - v9923)
  t363 = (v9923 + v9860)
  t364 = (v9952 + v9962)
  t365 = (v9944 - v9962)
  t366 = (v9982 + v9974)
  t367 = (v11449 - v11447)
  t368 = (v11469 - v11447)
  t369 = (v11492 + v11484)
  t370 = (v11516 - v11508)
  t371 = -(v11725)
  t372 = (v11739 + v11447)
  t373 = (v11975 - v11977)
  t374 = (v11987 + v11977)
  t375 = (v11999 - v11991)
  t376 = (v12015 - v11991)
  t377 = (v12001 - v12037)
  t378 = (v12037 + v11991)
  t379 = (v12055 - v11991)
  t380 = (v12057 + v11783)
  t381 = (v12073 - v12033)
  t382 = (v12109 + v12101)
  t383 = (v12155 - v12157)
  t384 = (v12173 - v12157)
  t385 = (v12157 + v12195)
  t386 = (v12159 - v12195)
  t387 = -(v12231)
  t388 = -(v12279)
  t389 = (v12293 - v12289)
  t390 = (v12279 + v12289)
  t391 = (v12281 - v12289)
  t392 = (v12314 + v12303)
  t393 = (v12322 - v12303)
  t394 = (v12682 * v12680)
  t395 = (v12688 >> 0x20)
  t396 = (v12697 >> 0x3c)
  t397 = (v12690 >> (zext<64>(extract<7:0>(v12699)) & 0x3f))
  t398 = (v12684 ^ v12706)
  t399 = (v12746 * v12680)
  t400 = (v12753 ^ v12520)
  t401 = (v12808 * v12757)
  t402 = (v12825 ^ v12810)
  t403 = zext<?>(v12836)
  t404 = (v12846 * v12757)
  t405 = (v12852 ^ v12848)
  t406 = (((v12880 | v12884) == 1) ? v12798 : v12870)
  t407 = (((~(v12901) & ~(v12905)) == 1) ? v12854 : v12897)
  t408 = (v12909 * v12757)
  t409 = (v12915 ^ v12520)
  t410 = (v12928 ^ v12911)
  t411 = (v12942 * v12757)
  t412 = (v12948 - v12944)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2050)
  t421 = extract<55:48>(v2050)
  t422 = extract<47:40>(v2050)
  t423 = extract<39:32>(v2050)
  t424 = extract<31:24>(v2050)
  t425 = extract<23:16>(v2050)
  t426 = extract<15:8>(v2050)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2048)
  t435 = extract<55:48>(v2048)
  t436 = extract<47:40>(v2048)
  t437 = extract<39:32>(v2048)
  t438 = extract<31:24>(v2048)
  t439 = extract<23:16>(v2048)
  t440 = extract<15:8>(v2048)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2054)
  t456 = extract<55:48>(v2054)
  t457 = extract<47:40>(v2054)
  t458 = extract<39:32>(v2054)
  t459 = extract<31:24>(v2054)
  t460 = extract<23:16>(v2054)
  t461 = extract<15:8>(v2054)
  t462 = extract<63:56>(v2051)
  t463 = extract<55:48>(v2051)
  t464 = extract<47:40>(v2051)
  t465 = extract<39:32>(v2051)
  t466 = extract<31:24>(v2051)
  t467 = extract<23:16>(v2051)
  t468 = extract<15:8>(v2051)
  t469 = extract<63:56>(v2247)
  t470 = extract<55:48>(v2247)
  t471 = extract<47:40>(v2247)
  t472 = extract<39:32>(v2247)
  t473 = extract<31:24>(v2247)
  t474 = extract<23:16>(v2247)
  t475 = extract<15:8>(v2247)
  t476 = extract<63:56>(v2058)
  t477 = extract<55:48>(v2058)
  t478 = extract<47:40>(v2058)
  t479 = extract<39:32>(v2058)
  t480 = extract<31:24>(v2058)
  t481 = extract<23:16>(v2058)
  t482 = extract<15:8>(v2058)
  t483 = extract<63:56>(v2053)
  t484 = extract<55:48>(v2053)
  t485 = extract<47:40>(v2053)
  t486 = extract<39:32>(v2053)
  t487 = extract<31:24>(v2053)
  t488 = extract<23:16>(v2053)
  t489 = extract<15:8>(v2053)
  t490 = extract<63:56>(v2057)
  t491 = extract<55:48>(v2057)
  t492 = extract<47:40>(v2057)
  t493 = extract<39:32>(v2057)
  t494 = extract<31:24>(v2057)
  t495 = extract<23:16>(v2057)
  t496 = extract<15:8>(v2057)
  t497 = extract<63:56>(v2792)
  t498 = extract<55:48>(v2792)
  t499 = extract<47:40>(v2792)
  t500 = extract<39:32>(v2792)
  t501 = extract<31:24>(v2792)
  t502 = extract<23:16>(v2792)
  t503 = extract<15:8>(v2792)
  t504 = extract<63:56>(v3014)
  t505 = extract<55:48>(v3014)
  t506 = extract<47:40>(v3014)
  t507 = extract<39:32>(v3014)
  t508 = extract<31:24>(v3014)
  t509 = extract<23:16>(v3014)
  t510 = extract<15:8>(v3014)
  t511 = extract<63:56>(v3040)
  t512 = extract<55:48>(v3040)
  t513 = extract<47:40>(v3040)
  t514 = extract<39:32>(v3040)
  t515 = extract<31:24>(v3040)
  t516 = extract<23:16>(v3040)
  t517 = extract<15:8>(v3040)
  t518 = extract<63:56>(v3053)
  t519 = extract<55:48>(v3053)
  t520 = extract<47:40>(v3053)
  t521 = extract<39:32>(v3053)
  t522 = extract<31:24>(v3053)
  t523 = extract<23:16>(v3053)
  t524 = extract<15:8>(v3053)
  t525 = extract<63:56>(v3066)
  t526 = extract<55:48>(v3066)
  t527 = extract<47:40>(v3066)
  t528 = extract<39:32>(v3066)
  t529 = extract<31:24>(v3066)
  t530 = extract<23:16>(v3066)
  t531 = extract<15:8>(v3066)
  t532 = extract<63:56>(v3083)
  t533 = extract<55:48>(v3083)
  t534 = extract<47:40>(v3083)
  t535 = extract<39:32>(v3083)
  t536 = extract<31:24>(v3083)
  t537 = extract<23:16>(v3083)
  t538 = extract<15:8>(v3083)
  t539 = extract<63:56>(v3096)
  t540 = extract<55:48>(v3096)
  t541 = extract<47:40>(v3096)
  t542 = extract<39:32>(v3096)
  t543 = extract<31:24>(v3096)
  t544 = extract<23:16>(v3096)
  t545 = extract<15:8>(v3096)
  t546 = (v3163 - v3154)
  t547 = (extract<31:0>(v3172) + zext<?>(v3181))
  t548 = extract<63:56>(v3887)
  t549 = extract<55:48>(v3887)
  t550 = extract<47:40>(v3887)
  t551 = extract<39:32>(v3887)
  t552 = extract<31:24>(v3887)
  t553 = extract<23:16>(v3887)
  t554 = extract<15:8>(v3887)
  t555 = (v4006 - v4013)
  t556 = (extract<31:0>(v4032) & extract<31:0>(v3929))
  t557 = extract<63:56>(v4075)
  t558 = extract<55:48>(v4075)
  t559 = extract<47:40>(v4075)
  t560 = extract<39:32>(v4075)
  t561 = extract<31:24>(v4074)
  t562 = extract<23:16>(v4074)
  t563 = extract<15:8>(v4074)
  t564 = (extract<31:0>(v4357) & 0x1)
  t565 = extract<63:56>(v4400)
  t566 = extract<55:48>(v4400)
  t567 = extract<47:40>(v4400)
  t568 = extract<39:32>(v4400)
  t569 = extract<31:24>(v4399)
  t570 = extract<23:16>(v4399)
  t571 = extract<15:8>(v4399)
  t572 = extract<63:56>(v4429)
  t573 = extract<55:48>(v4429)
  t574 = extract<47:40>(v4429)
  t575 = extract<39:32>(v4429)
  t576 = extract<31:24>(v4429)
  t577 = extract<23:16>(v4429)
  t578 = extract<15:8>(v4429)
  t579 = extract<63:56>(v5388)
  t580 = extract<55:48>(v5388)
  t581 = extract<47:40>(v5388)
  t582 = extract<39:32>(v5388)
  t583 = extract<31:24>(v5388)
  t584 = extract<23:16>(v5388)
  t585 = extract<15:8>(v5388)
  t586 = extract<63:56>(v5467)
  t587 = extract<55:48>(v5467)
  t588 = extract<47:40>(v5467)
  t589 = extract<39:32>(v5467)
  t590 = extract<31:24>(v5467)
  t591 = extract<23:16>(v5467)
  t592 = extract<15:8>(v5467)
  t593 = extract<63:56>(v5500)
  t594 = extract<55:48>(v5500)
  t595 = extract<47:40>(v5500)
  t596 = extract<39:32>(v5500)
  t597 = extract<31:24>(v5500)
  t598 = extract<23:16>(v5500)
  t599 = extract<15:8>(v5500)
  t600 = extract<63:56>(v5800)
  t601 = extract<55:48>(v5800)
  t602 = extract<47:40>(v5800)
  t603 = extract<39:32>(v5800)
  t604 = extract<31:24>(v5800)
  t605 = extract<23:16>(v5800)
  t606 = extract<15:8>(v5800)
  t607 = extract<63:56>(v5790)
  t608 = extract<55:48>(v5790)
  t609 = extract<47:40>(v5790)
  t610 = extract<39:32>(v5790)
  t611 = extract<31:24>(v5790)
  t612 = extract<23:16>(v5790)
  t613 = extract<15:8>(v5790)
  t614 = extract<63:56>(v5988)
  t615 = extract<55:48>(v5988)
  t616 = extract<47:40>(v5988)
  t617 = extract<39:32>(v5988)
  t618 = extract<31:24>(v5988)
  t619 = extract<23:16>(v5988)
  t620 = extract<15:8>(v5988)
  t621 = extract<63:56>(v6146)
  t622 = extract<55:48>(v6146)
  t623 = extract<47:40>(v6146)
  t624 = extract<39:32>(v6146)
  t625 = extract<31:24>(v6146)
  t626 = extract<23:16>(v6146)
  t627 = extract<15:8>(v6146)
  t628 = extract<63:56>(v6092)
  t629 = extract<55:48>(v6092)
  t630 = extract<47:40>(v6092)
  t631 = extract<39:32>(v6092)
  t632 = extract<31:24>(v6092)
  t633 = extract<23:16>(v6092)
  t634 = extract<15:8>(v6092)
  t635 = extract<63:56>(v6277)
  t636 = extract<55:48>(v6277)
  t637 = extract<47:40>(v6277)
  t638 = extract<39:32>(v6277)
  t639 = extract<31:24>(v6277)
  t640 = extract<23:16>(v6277)
  t641 = extract<15:8>(v6277)
  t642 = extract<63:56>(v6207)
  t643 = extract<55:48>(v6207)
  t644 = extract<47:40>(v6207)
  t645 = extract<39:32>(v6207)
  t646 = extract<31:24>(v6207)
  t647 = extract<23:16>(v6207)
  t648 = extract<15:8>(v6207)
  t649 = extract<63:56>(v6539)
  t650 = extract<55:48>(v6539)
  t651 = extract<47:40>(v6539)
  t652 = extract<39:32>(v6539)
  t653 = extract<31:24>(v6539)
  t654 = extract<23:16>(v6539)
  t655 = extract<15:8>(v6539)
  t656 = extract<63:56>(v6686)
  t657 = extract<55:48>(v6686)
  t658 = extract<47:40>(v6686)
  t659 = extract<39:32>(v6686)
  t660 = extract<31:24>(v6686)
  t661 = extract<23:16>(v6686)
  t662 = extract<15:8>(v6686)
  t663 = extract<63:56>(v6690)
  t664 = extract<55:48>(v6690)
  t665 = extract<47:40>(v6690)
  t666 = extract<39:32>(v6690)
  t667 = extract<31:24>(v6690)
  t668 = extract<23:16>(v6690)
  t669 = extract<15:8>(v6690)
  t670 = extract<63:56>(v6710)
  t671 = extract<55:48>(v6710)
  t672 = extract<47:40>(v6710)
  t673 = extract<39:32>(v6710)
  t674 = extract<31:24>(v6710)
  t675 = extract<23:16>(v6710)
  t676 = extract<15:8>(v6710)
  t677 = extract<63:56>(v6706)
  t678 = extract<55:48>(v6706)
  t679 = extract<47:40>(v6706)
  t680 = extract<39:32>(v6706)
  t681 = extract<31:24>(v6706)
  t682 = extract<23:16>(v6706)
  t683 = extract<15:8>(v6706)
  t684 = extract<63:56>(v6664)
  t685 = extract<55:48>(v6664)
  t686 = extract<47:40>(v6664)
  t687 = extract<39:32>(v6664)
  t688 = extract<31:24>(v6664)
  t689 = extract<23:16>(v6664)
  t690 = extract<15:8>(v6664)
  t691 = extract<63:56>(v6720)
  t692 = extract<55:48>(v6720)
  t693 = extract<47:40>(v6720)
  t694 = extract<39:32>(v6720)
  t695 = extract<31:24>(v6720)
  t696 = extract<23:16>(v6720)
  t697 = extract<15:8>(v6720)
  t698 = extract<63:56>(v6698)
  t699 = extract<55:48>(v6698)
  t700 = extract<47:40>(v6698)
  t701 = extract<39:32>(v6698)
  t702 = extract<31:24>(v6698)
  t703 = extract<23:16>(v6698)
  t704 = extract<15:8>(v6698)
  t705 = extract<63:56>(v6910)
  t706 = extract<55:48>(v6910)
  t707 = extract<47:40>(v6910)
  t708 = extract<39:32>(v6910)
  t709 = extract<31:24>(v6910)
  t710 = extract<23:16>(v6910)
  t711 = extract<15:8>(v6910)
  t712 = extract<63:56>(v6880)
  t713 = extract<55:48>(v6880)
  t714 = extract<47:40>(v6880)
  t715 = extract<39:32>(v6880)
  t716 = extract<31:24>(v6880)
  t717 = extract<23:16>(v6880)
  t718 = extract<15:8>(v6880)
  t719 = extract<63:56>(v6904)
  t720 = extract<55:48>(v6904)
  t721 = extract<47:40>(v6904)
  t722 = extract<39:32>(v6904)
  t723 = extract<31:24>(v6904)
  t724 = extract<23:16>(v6904)
  t725 = extract<15:8>(v6904)
  t726 = extract<63:56>(v6873)
  t727 = extract<55:48>(v6873)
  t728 = extract<47:40>(v6873)
  t729 = extract<39:32>(v6873)
  t730 = extract<31:24>(v6873)
  t731 = extract<23:16>(v6873)
  t732 = extract<15:8>(v6873)
  t733 = extract<63:56>(v6925)
  t734 = extract<55:48>(v6925)
  t735 = extract<47:40>(v6925)
  t736 = extract<39:32>(v6925)
  t737 = extract<31:24>(v6925)
  t738 = extract<23:16>(v6925)
  t739 = extract<15:8>(v6925)
  t740 = extract<63:56>(v6922)
  t741 = extract<55:48>(v6922)
  t742 = extract<47:40>(v6922)
  t743 = extract<39:32>(v6922)
  t744 = extract<31:24>(v6922)
  t745 = extract<23:16>(v6922)
  t746 = extract<15:8>(v6922)
  t747 = extract<63:56>(v6692)
  t748 = extract<55:48>(v6692)
  t749 = extract<47:40>(v6692)
  t750 = extract<39:32>(v6692)
  t751 = extract<31:24>(v6692)
  t752 = extract<23:16>(v6692)
  t753 = extract<15:8>(v6692)
  t754 = extract<63:56>(v7117)
  t755 = extract<55:48>(v7117)
  t756 = extract<47:40>(v7117)
  t757 = extract<39:32>(v7117)
  t758 = extract<31:24>(v7117)
  t759 = extract<23:16>(v7117)
  t760 = extract<15:8>(v7117)
  t761 = extract<63:56>(v6913)
  t762 = extract<55:48>(v6913)
  t763 = extract<47:40>(v6913)
  t764 = extract<39:32>(v6913)
  t765 = extract<31:24>(v6913)
  t766 = extract<23:16>(v6913)
  t767 = extract<15:8>(v6913)
  t768 = extract<63:56>(v6919)
  t769 = extract<55:48>(v6919)
  t770 = extract<47:40>(v6919)
  t771 = extract<39:32>(v6919)
  t772 = extract<31:24>(v6919)
  t773 = extract<23:16>(v6919)
  t774 = extract<15:8>(v6919)
  t775 = extract<63:56>(v6907)
  t776 = extract<55:48>(v6907)
  t777 = extract<47:40>(v6907)
  t778 = extract<39:32>(v6907)
  t779 = extract<31:24>(v6907)
  t780 = extract<23:16>(v6907)
  t781 = extract<15:8>(v6907)
  t782 = (v8228 - v8219)
  t783 = (extract<31:0>(v8237) + zext<?>(v8246))
  t784 = extract<31:0>(v8213)
  t785 = (v8510 & 0x1fffff)
  t786 = extract<31:0>((0x8 + v8213))
  t787 = (v8521 & 0x1fffff)
  t788 = extract<31:0>(v8536)
  t789 = (v8543 & 0x1fffff)
  t790 = (v8526 - v8513)
  t791 = (extract<31:0>(v8536) + zext<?>(v8556))
  t792 = (v8562 & 0x1fffff)
  t793 = extract<31:0>(v8597)
  t794 = (v8604 & 0x1fffff)
  t795 = (v8587 - v8546)
  t796 = (extract<31:0>(v8597) + zext<?>(v8617))
  t797 = (v8623 & 0x1fffff)
  t798 = (v8607 - v8657)
  t799 = ((((~(v8676) & ~(v8680)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8667))
  t800 = zext<?>(v8691)
  t801 = (v8725 - v8718)
  t802 = (extract<31:0>(v8732) + zext<?>(v8741))
  t803 = extract<31:0>(v8714)
  t804 = (v8837 & 0x3fffffff)
  t805 = (v8521 & 0x3fffffff)
  t806 = extract<63:56>(v8714)
  t807 = extract<55:48>(v8714)
  t808 = extract<47:40>(v8714)
  t809 = extract<39:32>(v8714)
  t810 = extract<31:24>(v8714)
  t811 = extract<23:16>(v8714)
  t812 = extract<15:8>(v8714)
  t813 = extract<31:0>(v8869)
  t814 = (v8876 & 0x3fffffff)
  t815 = (v8848 - v8840)
  t816 = (extract<31:0>(v8869) + zext<?>(v8889))
  t817 = (0x3fffffff & v8895)
  t818 = (v8904 - v8879)
  t819 = extract<63:56>(v8956)
  t820 = extract<55:48>(v8956)
  t821 = extract<47:40>(v8956)
  t822 = extract<39:32>(v8956)
  t823 = extract<31:24>(v8956)
  t824 = extract<23:16>(v8956)
  t825 = extract<15:8>(v8956)
  t826 = extract<63:56>(v8969)
  t827 = extract<55:48>(v8969)
  t828 = extract<47:40>(v8969)
  t829 = extract<39:32>(v8969)
  t830 = extract<31:24>(v8969)
  t831 = extract<23:16>(v8969)
  t832 = extract<15:8>(v8969)
  t833 = extract<63:56>(v8995)
  t834 = extract<55:48>(v8995)
  t835 = extract<47:40>(v8995)
  t836 = extract<39:32>(v8995)
  t837 = extract<31:24>(v8995)
  t838 = extract<23:16>(v8995)
  t839 = extract<15:8>(v8995)
  t840 = extract<63:56>(v9008)
  t841 = extract<55:48>(v9008)
  t842 = extract<47:40>(v9008)
  t843 = extract<39:32>(v9008)
  t844 = extract<31:24>(v9008)
  t845 = extract<23:16>(v9008)
  t846 = extract<15:8>(v9008)
  t847 = extract<63:56>(v9021)
  t848 = extract<55:48>(v9021)
  t849 = extract<47:40>(v9021)
  t850 = extract<39:32>(v9021)
  t851 = extract<31:24>(v9021)
  t852 = extract<23:16>(v9021)
  t853 = extract<15:8>(v9021)
  t854 = extract<63:56>(v9047)
  t855 = extract<55:48>(v9047)
  t856 = extract<47:40>(v9047)
  t857 = extract<39:32>(v9047)
  t858 = extract<31:24>(v9047)
  t859 = extract<23:16>(v9047)
  t860 = extract<15:8>(v9047)
  t861 = (extract<7:0>(v8928) + zext<?>(v8937))
  t862 = zext<?>(v9096)
  t863 = extract<63:56>(v9123)
  t864 = extract<55:48>(v9123)
  t865 = extract<47:40>(v9123)
  t866 = extract<39:32>(v9123)
  t867 = extract<31:24>(v9123)
  t868 = extract<23:16>(v9123)
  t869 = extract<15:8>(v9123)
  t870 = -(extract<31:0>(v9309))
  t871 = extract<31:0>(v9309)
  t872 = -(v9320)
  t873 = (v9323 & 0x1fffff)
  t874 = (v9311 & 0x1fffff)
  t875 = extract<63:56>(v9064)
  t876 = extract<55:48>(v9064)
  t877 = extract<47:40>(v9064)
  t878 = extract<39:32>(v9064)
  t879 = extract<31:24>(v9064)
  t880 = extract<23:16>(v9064)
  t881 = extract<15:8>(v9064)
  t882 = (v9334 - v9342)
  t883 = extract<31:0>(v9407)
  t884 = (v9425 - extract<31:0>(v9385))
  t885 = (v9436 - extract<31:0>(v9423))
  t886 = (v9445 & 0x1fffff)
  t887 = (extract<31:0>(v9385) + extract<31:0>(v9423))
  t888 = -(v9494)
  t889 = (v9503 & 0x1fffff)
  t890 = (v9512 - v9470)
  t891 = (v9425 & 0x1fffff)
  t892 = extract<31:0>(v9551)
  t893 = (v9564 & extract<31:0>(v9407))
  t894 = (v9567 | extract<31:0>(v9535))
  t895 = extract<31:0>(v9606)
  t896 = (v9625 & extract<31:0>(v9423))
  t897 = (v9628 | extract<31:0>(v9604))
  t898 = (v9575 - extract<31:0>(v9487))
  t899 = (v9646 - v9636)
  t900 = extract<31:0>(v9691)
  t901 = (v9636 + extract<31:0>(v9487))
  t902 = (v9655 & 0x1fffff)
  t903 = -(v9706)
  t904 = (v9725 & 0x1fffff)
  t905 = (v9734 - v9717)
  t906 = (v9575 & 0x1fffff)
  t907 = ((((((v9812 == 1) ? 0x1 : 0x0) & (((v9602 == 0) ? 0x1 : 0x0) | (((v9602 == 1) ? 0x1 : 0x0) & ((v9421 == 0) ? 0x1 : 0x0)))) | ((v9812 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v9691)) ^ ((((v9775 == 1) ? 0x1 : 0x0) & ((((~(v9529) & ~(v9533)) == 1) ? 0x1 : 0x0) | (((v9549 == 1) ? 0x1 : 0x0) & (((~(v9401) & ~(v9405)) == 1) ? 0x1 : 0x0)))) | (((~(v9744) & ~(v9748)) == 1) ? 0x1 : 0x0)))
  t908 = zext<?>(v9846)
  t909 = extract<63:56>(v9885)
  t910 = extract<55:48>(v9885)
  t911 = extract<47:40>(v9885)
  t912 = extract<39:32>(v9885)
  t913 = extract<31:24>(v9885)
  t914 = extract<23:16>(v9885)
  t915 = extract<15:8>(v9885)
  t916 = extract<63:56>(v9860)
  t917 = extract<55:48>(v9860)
  t918 = extract<47:40>(v9860)
  t919 = extract<39:32>(v9860)
  t920 = extract<31:24>(v9860)
  t921 = extract<23:16>(v9860)
  t922 = extract<15:8>(v9860)
  t923 = extract<63:56>(v10038)
  t924 = extract<55:48>(v10038)
  t925 = extract<47:40>(v10038)
  t926 = extract<39:32>(v10038)
  t927 = extract<31:24>(v10038)
  t928 = extract<23:16>(v10038)
  t929 = extract<15:8>(v10038)
  t930 = extract<63:56>(v11747)
  t931 = extract<55:48>(v11747)
  t932 = extract<47:40>(v11747)
  t933 = extract<39:32>(v11747)
  t934 = extract<31:24>(v11747)
  t935 = extract<23:16>(v11747)
  t936 = extract<15:8>(v11747)
  t937 = extract<63:56>(v12123)
  t938 = extract<55:48>(v12123)
  t939 = extract<47:40>(v12123)
  t940 = extract<39:32>(v12123)
  t941 = extract<31:24>(v12123)
  t942 = extract<23:16>(v12123)
  t943 = extract<15:8>(v12123)
  t944 = extract<63:56>(v11872)
  t945 = extract<55:48>(v11872)
  t946 = extract<47:40>(v11872)
  t947 = extract<39:32>(v11872)
  t948 = extract<31:24>(v11872)
  t949 = extract<23:16>(v11872)
  t950 = extract<15:8>(v11872)
  t951 = extract<63:56>(v12251)
  t952 = extract<55:48>(v12251)
  t953 = extract<47:40>(v12251)
  t954 = extract<39:32>(v12251)
  t955 = extract<31:24>(v12251)
  t956 = extract<23:16>(v12251)
  t957 = extract<15:8>(v12251)
  t958 = extract<63:56>(v12350)
  t959 = extract<55:48>(v12350)
  t960 = extract<47:40>(v12350)
  t961 = extract<39:32>(v12350)
  t962 = extract<31:24>(v12350)
  t963 = extract<23:16>(v12350)
  t964 = extract<15:8>(v12350)
  t965 = extract<63:56>(v12514)
  t966 = extract<55:48>(v12514)
  t967 = extract<47:40>(v12514)
  t968 = extract<39:32>(v12514)
  t969 = extract<31:24>(v12514)
  t970 = extract<23:16>(v12514)
  t971 = extract<15:8>(v12514)
  t972 = extract<63:56>(v12518)
  t973 = extract<55:48>(v12518)
  t974 = extract<47:40>(v12518)
  t975 = extract<39:32>(v12518)
  t976 = extract<31:24>(v12518)
  t977 = extract<23:16>(v12518)
  t978 = extract<15:8>(v12518)
  t979 = extract<63:56>(v12538)
  t980 = extract<55:48>(v12538)
  t981 = extract<47:40>(v12538)
  t982 = extract<39:32>(v12538)
  t983 = extract<31:24>(v12538)
  t984 = extract<23:16>(v12538)
  t985 = extract<15:8>(v12538)
  t986 = extract<63:56>(v12534)
  t987 = extract<55:48>(v12534)
  t988 = extract<47:40>(v12534)
  t989 = extract<39:32>(v12534)
  t990 = extract<31:24>(v12534)
  t991 = extract<23:16>(v12534)
  t992 = extract<15:8>(v12534)
  t993 = extract<63:56>(v12492)
  t994 = extract<55:48>(v12492)
  t995 = extract<47:40>(v12492)
  t996 = extract<39:32>(v12492)
  t997 = extract<31:24>(v12492)
  t998 = extract<23:16>(v12492)
  t999 = extract<15:8>(v12492)
  t1000 = extract<63:56>(v12548)
  t1001 = extract<55:48>(v12548)
  t1002 = extract<47:40>(v12548)
  t1003 = extract<39:32>(v12548)
  t1004 = extract<31:24>(v12548)
  t1005 = extract<23:16>(v12548)
  t1006 = extract<15:8>(v12548)
  t1007 = extract<63:56>(v12526)
  t1008 = extract<55:48>(v12526)
  t1009 = extract<47:40>(v12526)
  t1010 = extract<39:32>(v12526)
  t1011 = extract<31:24>(v12526)
  t1012 = extract<23:16>(v12526)
  t1013 = extract<15:8>(v12526)
  t1014 = extract<63:56>(v12676)
  t1015 = extract<55:48>(v12676)
  t1016 = extract<47:40>(v12676)
  t1017 = extract<39:32>(v12676)
  t1018 = extract<31:24>(v12676)
  t1019 = extract<23:16>(v12676)
  t1020 = extract<15:8>(v12676)
  t1021 = extract<63:56>(v12721)
  t1022 = extract<55:48>(v12721)
  t1023 = extract<47:40>(v12721)
  t1024 = extract<39:32>(v12721)
  t1025 = extract<31:24>(v12721)
  t1026 = extract<23:16>(v12721)
  t1027 = extract<15:8>(v12721)
  t1028 = extract<31:0>(v12827)
  t1029 = -(v12798)
  t1030 = extract<63:56>(v12798)
  t1031 = extract<55:48>(v12798)
  t1032 = extract<47:40>(v12798)
  t1033 = extract<39:32>(v12798)
  t1034 = extract<31:24>(v12798)
  t1035 = extract<23:16>(v12798)
  t1036 = extract<15:8>(v12798)
  t1037 = -(v12863)
  t1038 = extract<63:56>(v12520)
  t1039 = extract<55:48>(v12520)
  t1040 = extract<47:40>(v12520)
  t1041 = extract<39:32>(v12520)
  t1042 = extract<31:24>(v12520)
  t1043 = extract<23:16>(v12520)
  t1044 = extract<15:8>(v12520)
  t1045 = extract<7:0>(v12944)
  t1046 = (0x2 * extract<7:0>(v12944))
  t1047 = (0x3 * extract<7:0>(v12944))
  t1048 = (0x4 * extract<7:0>(v12944))
  t1049 = (0x5 * extract<7:0>(v12944))
  t1050 = (0x6 * extract<7:0>(v12944))
  t1051 = (0x7 * extract<7:0>(v12944))
  t1052 = (0x8 * extract<7:0>(v12944))
  t1053 = (0x9 * extract<7:0>(v12944))
  t1054 = (0xa * extract<7:0>(v12944))
  t1055 = (0xb * extract<7:0>(v12944))
  t1056 = (0xc * extract<7:0>(v12944))
  t1057 = (0xd * extract<7:0>(v12944))
  t1058 = (0xe * extract<7:0>(v12944))
  t1059 = (0xf * extract<7:0>(v12944))
  t1060 = (0x10 * extract<7:0>(v12944))
  t1061 = (0x11 * extract<7:0>(v12944))
  t1062 = (0x12 * extract<7:0>(v12944))
  t1063 = (0x13 * extract<7:0>(v12944))
  t1064 = (0x14 * extract<7:0>(v12944))
  t1065 = (0x15 * extract<7:0>(v12944))
  t1066 = (0x16 * extract<7:0>(v12944))
  t1067 = (0x17 * extract<7:0>(v12944))
  t1068 = (0x18 * extract<7:0>(v12944))
  t1069 = (0x19 * extract<7:0>(v12944))
  t1070 = (0x1a * extract<7:0>(v12944))
  t1071 = (0x1b * extract<7:0>(v12944))
  t1072 = (0x1c * extract<7:0>(v12944))
  t1073 = (0x1d * extract<7:0>(v12944))
  t1074 = (0x1e * extract<7:0>(v12944))
  t1075 = (0x1f * extract<7:0>(v12944))
  t1076 = (0x20 * extract<7:0>(v12944))
  t1077 = (0x21 * extract<7:0>(v12944))
  t1078 = (0x22 * extract<7:0>(v12944))
  t1079 = (0x23 * extract<7:0>(v12944))
  t1080 = (0x24 * extract<7:0>(v12944))
  t1081 = (0x25 * extract<7:0>(v12944))
  t1082 = (0x26 * extract<7:0>(v12944))
  t1083 = (0x27 * extract<7:0>(v12944))
  t1084 = (0x28 * extract<7:0>(v12944))
  t1085 = (0x29 * extract<7:0>(v12944))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800569ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f1fb6b: mov rbp, rsp
    rbp = v2770;

    // 0x180f1fb75: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x180f1fb7d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180f1fb89: sub rax, r11
    rax = t1;

    // 0x180f1fbb9: mov rdx, rsi
    rdx = v2853;

    // 0x180f1fbf3: or r10, rdx
    r10 = v2855;

    // 0x180f1fbf6: mov rsi, r10
    rsi = v2928;

    // 0x180f1fc0a: sub rax, r8
    rax = t2;

    // 0x180f1fc17: add r9, rax
    r9 = t3;

    // 0x180f1fc1a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f1fc2d: add r8, r11
    r8 = t4;

    // 0x180f1fc30: add r8, r9
    r8 = v2996;

    // 0x180f1fc33: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180f1fc38: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f1fc44: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x180f1fc50: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f1fc5c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f1fc6b: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180f1fc7a: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x180f1fc82: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180f1fc8a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180f1fc99: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180f1fca5: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180f1fcd5: mov rsi, r14
    rsi = v3012;

    // 0x180f1fcd8: and rsi, r8
    rsi = t5;

    // 0x180f1fcdb: lea r11, [r14 + 8]
    r11 = t6;

    // 0x180f1fcdf: and r11, r8
    r11 = t7;

    // 0x180f1fce2: mov rbx, r14
    rbx = v3012;

    // 0x180f1fce5: shr rbx, 0x2a
    rbx = t8;

    // 0x180f1fcec: adc ebx, 0
    rbx = t9;

    // 0x180f1fcef: shl rbx, 0x2a
    rbx = t10;

    // 0x180f1fcf3: or rbx, r11
    rbx = t11;

    // 0x180f1fcfa: mov rsi, rdx
    rsi = v3210;

    // 0x180f1fcfd: sub rsi, rbx
    rsi = t12;

    // 0x180f1fd2c: mov rbx, rcx
    rbx = v2794;

    // 0x180f1fd33: mov rcx, r11
    rcx = v3267;

    // 0x180f1fd39: mov r10, rdx
    r10 = v3210;

    // 0x180f1fd4c: or rdi, rcx
    rdi = v2823;

    // 0x180f1fd4f: mov rax, rcx
    rax = v3269;

    // 0x180f1fd56: imul r11, rdi
    r11 = v3291;

    // 0x180f1fdbc: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3409;

    // 0x180f1fdd1: mov r10, qword ptr [rbp - 8]
    r10 = v2853;

    // 0x180f1fdd9: add r9, rsi
    r9 = v3434;

    // 0x180f1fddc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3137;

    // 0x180f1fde0: mov rcx, rdi
    rcx = v3470;

    // 0x180f1fde6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3122;

    // 0x180f1fdea: mov rsi, rdx
    rsi = v3481;

    // 0x180f1fdf3: mov r11, rdi
    r11 = v3470;

    // 0x180f1fdf6: sub r11, rdx
    r11 = v3500;

    // 0x180f1fe13: mov r8, rdx
    r8 = v3481;

    // 0x180f1fe38: mov r8, r14
    r8 = v3012;

    // 0x180f1fe3b: xor r8, rsi
    r8 = t13;

    // 0x180f1fe3e: imul r8, rsi
    r8 = t14;

    // 0x180f1fe42: mov rcx, r8
    rcx = v3624;

    // 0x180f1fe45: shr rcx, 0x3c
    rcx = t15;

    // 0x180f1fe49: mov rdx, r8
    rdx = v3624;

    // 0x180f1fe4c: shr rdx, 0x20
    rdx = t16;

    // 0x180f1fe50: shr rdx, cl
    rdx = t17;

    // 0x180f1fe53: or rdi, r11
    rdi = v3510;

    // 0x180f1fe56: xor rdx, r8
    rdx = t18;

    // 0x180f1fe59: imul rdx, rsi
    rdx = t19;

    // 0x180f1fe67: mov r8, r14
    r8 = v3012;

    // 0x180f1fe6a: xor r8, rsi
    r8 = t20;

    // 0x180f1fe6d: imul r8, rsi
    r8 = t21;

    // 0x180f1fe71: mov rcx, r8
    rcx = v3682;

    // 0x180f1fe74: shr rcx, 0x3c
    rcx = t22;

    // 0x180f1fe78: mov r11, r8
    r11 = v3682;

    // 0x180f1fe7b: shr r11, 0x20
    r11 = t23;

    // 0x180f1fe7f: shr r11, cl
    r11 = t24;

    // 0x180f1fe82: xor r11, r8
    r11 = t25;

    // 0x180f1fe8f: mov r15, r14
    r15 = v3012;

    // 0x180f1fe92: xor r15, rbx
    r15 = t26;

    // 0x180f1fe95: imul r15, rbx
    r15 = t27;

    // 0x180f1fe99: mov rcx, r15
    rcx = v3729;

    // 0x180f1fe9c: shr rcx, 0x3c
    rcx = t28;

    // 0x180f1fea0: mov r8, r15
    r8 = v3729;

    // 0x180f1fea3: shr r8, 0x20
    r8 = t29;

    // 0x180f1fea7: shr r8, cl
    r8 = t30;

    // 0x180f1feaa: imul r11, rsi
    r11 = t31;

    // 0x180f1feae: xor r8, r15
    r8 = t32;

    // 0x180f1feb1: imul r8, rbx
    r8 = t33;

    // 0x180f1feb5: xor r8, r11
    r8 = t34;

    // 0x180f1fec2: mov rbx, r14
    rbx = v3012;

    // 0x180f1fec5: xor rbx, rsi
    rbx = t35;

    // 0x180f1fec8: imul rbx, rsi
    rbx = t36;

    // 0x180f1fecc: mov rcx, rbx
    rcx = v3791;

    // 0x180f1fecf: shr rcx, 0x3c
    rcx = t37;

    // 0x180f1fed3: mov r15, rbx
    r15 = v3791;

    // 0x180f1fed6: shr r15, 0x20
    r15 = t38;

    // 0x180f1feda: shr r15, cl
    r15 = t39;

    // 0x180f1fee7: xor rcx, r8
    rcx = t40;

    // 0x180f1feea: xor r15, rbx
    r15 = t41;

    // 0x180f1feed: imul r15, rsi
    r15 = t42;

    // 0x180f1fef1: xor r15, r11
    r15 = t43;

    // 0x180f1fefe: xor rsi, r15
    rsi = t44;

    // 0x180f1ff05: sub r13, rdi
    r13 = v3079;

    // 0x180f1ff0c: add r13, rdi
    r13 = v3653;

    // 0x180f1ff0f: xor rdx, r11
    rdx = t45;

    // 0x180f1ff23: add r8, rdx
    r8 = t46;

    // 0x180f1ff28: or rsi, rcx
    rsi = t47;

    // 0x180f1ff2b: sete bl
    rbx = t48;

    // 0x180f1ff38: mov r15, r14
    r15 = v3012;

    // 0x180f1ff3b: xor r15, rsi
    r15 = t49;

    // 0x180f1ff3e: imul r15, rsi
    r15 = t50;

    // 0x180f1ff42: mov rcx, r15
    rcx = v3942;

    // 0x180f1ff45: shr rcx, 0x3c
    rcx = t51;

    // 0x180f1ff50: mov r12, r15
    r12 = v3942;

    // 0x180f1ff53: shr r12, 0x20
    r12 = t52;

    // 0x180f1ff57: shr r12, cl
    r12 = t53;

    // 0x180f1ff5a: mov rax, qword ptr [rbp - 0x20]
    rax = v3519;

    // 0x180f1ff62: xor r12, r15
    r12 = t54;

    // 0x180f1ff65: imul r12, rsi
    r12 = t55;

    // 0x180f1ff69: xor r12, r11
    r12 = t56;

    // 0x180f1ff7b: sete cl
    rcx = t57;

    // 0x180f1ff7e: mov rdx, rcx
    rdx = v4030;

    // 0x180f1ff8b: mov r9, r14
    r9 = v3012;

    // 0x180f1ff8e: xor r9, rax
    r9 = t58;

    // 0x180f1ff91: imul r9, rax
    r9 = t59;

    // 0x180f1ff95: mov rcx, r9
    rcx = v4045;

    // 0x180f1ff98: shr rcx, 0x3c
    rcx = t60;

    // 0x180f1ff9c: mov rsi, r9
    rsi = v4045;

    // 0x180f1ff9f: shr rsi, 0x20
    rsi = t61;

    // 0x180f1ffa3: shr rsi, cl
    rsi = t62;

    // 0x180f1ffa6: and edx, ebx
    rdx = t63;

    // 0x180f1ffac: xor rsi, r9
    rsi = t64;

    // 0x180f1ffaf: imul rsi, rax
    rsi = t65;

    // 0x180f1ffbd: mov r10, r14
    r10 = v3012;

    // 0x180f1ffc0: xor r10, r9
    r10 = t66;

    // 0x180f1ffc3: imul r10, r9
    r10 = t67;

    // 0x180f1ffc7: mov rcx, r10
    rcx = v4115;

    // 0x180f1ffca: shr rcx, 0x3c
    rcx = t68;

    // 0x180f1ffce: mov rax, r10
    rax = v4115;

    // 0x180f1ffd1: shr rax, 0x20
    rax = t69;

    // 0x180f1ffd5: shr rax, cl
    rax = t70;

    // 0x180f1ffd8: xor rax, r10
    rax = t71;

    // 0x180f1ffdb: imul rax, r9
    rax = t72;

    // 0x180f1ffdf: xor rsi, rax
    rsi = t73;

    // 0x180f1ffec: xor r9, rsi
    r9 = t74;

    // 0x180f1fff9: mov r11, r14
    r11 = v3012;

    // 0x180f1fffc: xor r11, r10
    r11 = t75;

    // 0x180f1ffff: imul r11, r10
    r11 = t76;

    // 0x180f20003: mov rcx, r11
    rcx = v4182;

    // 0x180f20006: shr rcx, 0x3c
    rcx = t77;

    // 0x180f2000a: mov rsi, r11
    rsi = v4182;

    // 0x180f2000d: shr rsi, 0x20
    rsi = t78;

    // 0x180f20011: shr rsi, cl
    rsi = t79;

    // 0x180f20014: xor rsi, r11
    rsi = t80;

    // 0x180f20017: imul rsi, r10
    rsi = t81;

    // 0x180f2001b: xor rsi, rax
    rsi = t82;

    // 0x180f20028: mov r11, r14
    r11 = v3012;

    // 0x180f2002b: xor r11, r10
    r11 = t83;

    // 0x180f2002e: imul r11, r10
    r11 = t84;

    // 0x180f20032: mov rcx, r11
    rcx = v4240;

    // 0x180f20035: shr rcx, 0x3c
    rcx = t85;

    // 0x180f20039: mov rbx, r11
    rbx = v4240;

    // 0x180f2003c: shr rbx, 0x20
    rbx = t86;

    // 0x180f20040: shr rbx, cl
    rbx = t87;

    // 0x180f2004d: xor rcx, rsi
    rcx = t88;

    // 0x180f20050: or rcx, r9
    rcx = t89;

    // 0x180f20053: xor rbx, r11
    rbx = t90;

    // 0x180f20056: imul rbx, r10
    rbx = t91;

    // 0x180f2005a: xor rbx, rax
    rbx = t92;

    // 0x180f20067: xor rsi, rbx
    rsi = t93;

    // 0x180f2006a: imul r8, rdx
    r8 = t94;

    // 0x180f2006e: mov r13, qword ptr [rbp - 0x18]
    r13 = v3265;

    // 0x180f20075: mov r11, qword ptr [rbp - 0x10]
    r11 = v2885;

    // 0x180f20086: sub r9, r8
    r9 = t95;

    // 0x180f20089: imul r9, r12
    r9 = v4331;

    // 0x180f2008f: or rsi, rcx
    rsi = t96;

    // 0x180f20092: sete dl
    rdx = t97;

    // 0x180f2009f: mov r10, r14
    r10 = v3012;

    // 0x180f200a2: xor r10, rsi
    r10 = t98;

    // 0x180f200a5: imul r10, rsi
    r10 = t99;

    // 0x180f200a9: mov rcx, r10
    rcx = v4370;

    // 0x180f200ac: shr rcx, 0x3c
    rcx = t100;

    // 0x180f200b0: mov rdi, r10
    rdi = v4370;

    // 0x180f200b3: shr rdi, 0x20
    rdi = t101;

    // 0x180f200b7: shr rdi, cl
    rdi = t102;

    // 0x180f200ba: and edx, r11d
    rdx = t103;

    // 0x180f200c1: xor rdi, r10
    rdi = t104;

    // 0x180f200c4: imul rdi, rsi
    rdi = t105;

    // 0x180f200c8: xor rdi, rax
    rdi = t106;

    // 0x180f200d2: add r9, r8
    r9 = t107;

    // 0x180f200d5: mov rcx, rdi
    rcx = v4429;

    // 0x180f200d8: sub rcx, r9
    rcx = t108;

    // 0x180f200e5: add rax, rcx
    rax = t109;

    // 0x180f200e8: imul rax, rdx
    rax = t110;

    // 0x180f200ec: add rax, r9
    rax = t111;

    // 0x180f200f9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3109;

    // 0x180f200fd: mov r8, rdi
    r8 = v4489;

    // 0x180f20100: xor r8, rsi
    r8 = v4487;

    // 0x180f20107: mov rcx, r8
    rcx = v4500;

    // 0x180f2010e: mov rdx, r8
    rdx = v4500;

    // 0x180f20125: mov r10, rdi
    r10 = v4489;

    // 0x180f20128: xor r10, r9
    r10 = v4536;

    // 0x180f2012f: mov rcx, r10
    rcx = v4547;

    // 0x180f20136: mov r8, r10
    r8 = v4547;

    // 0x180f20158: mov r9, rdi
    r9 = v4489;

    // 0x180f2015b: xor r9, rsi
    r9 = v4598;

    // 0x180f20162: mov rcx, r9
    rcx = v4609;

    // 0x180f20169: mov r10, r9
    r10 = v4609;

    // 0x180f2019a: mov r10, qword ptr [rbp - 8]
    r10 = v2853;

    // 0x180f201ab: sub rdx, rax
    rdx = t112;

    // 0x180f201d0: mov r10, rdi
    r10 = v4489;

    // 0x180f201d3: xor rdi, rsi
    rdi = v4728;

    // 0x180f201da: mov rcx, rdi
    rcx = v4739;

    // 0x180f201e1: mov r9, rdi
    r9 = v4739;

    // 0x180f20208: mov r11, rsi
    r11 = v4803;

    // 0x180f20215: mov rdi, r10
    rdi = v4730;

    // 0x180f20218: xor rdi, rsi
    rdi = v4807;

    // 0x180f2021f: mov rcx, rdi
    rcx = v4818;

    // 0x180f20226: mov r9, rdi
    r9 = v4818;

    // 0x180f20236: mov r15, r11
    r15 = v4849;

    // 0x180f20251: sub r9, rax
    r9 = t113;

    // 0x180f20254: sub r9, rdx
    r9 = v4898;

    // 0x180f20261: mov r10, r14
    r10 = v3012;

    // 0x180f20264: xor r10, rsi
    r10 = t114;

    // 0x180f20267: imul r10, rsi
    r10 = t115;

    // 0x180f2026b: mov rcx, r10
    rcx = v4925;

    // 0x180f2026e: shr rcx, 0x3c
    rcx = t116;

    // 0x180f20272: mov r8, r10
    r8 = v4925;

    // 0x180f20275: shr r8, 0x20
    r8 = t117;

    // 0x180f20279: shr r8, cl
    r8 = t118;

    // 0x180f20286: add rdi, r9
    rdi = t119;

    // 0x180f20289: xor r8, r10
    r8 = t120;

    // 0x180f2028c: imul r8, rsi
    r8 = t121;

    // 0x180f2029a: mov r9, r14
    r9 = v3012;

    // 0x180f2029d: xor r9, rsi
    r9 = t122;

    // 0x180f202a0: imul r9, rsi
    r9 = t123;

    // 0x180f202a4: mov rcx, r9
    rcx = v4986;

    // 0x180f202a7: shr rcx, 0x3c
    rcx = t124;

    // 0x180f202ab: mov r10, r9
    r10 = v4986;

    // 0x180f202ae: shr r10, 0x20
    r10 = t125;

    // 0x180f202b2: shr r10, cl
    r10 = t126;

    // 0x180f202b5: xor r10, r9
    r10 = t127;

    // 0x180f202b8: imul r10, rsi
    r10 = t128;

    // 0x180f202bc: xor r10, r8
    r10 = t129;

    // 0x180f202c9: xor r9, r10
    r9 = t130;

    // 0x180f202d6: mov r11, r14
    r11 = v3012;

    // 0x180f202d9: xor r11, r10
    r11 = t131;

    // 0x180f202dc: imul r11, r10
    r11 = t132;

    // 0x180f202e0: mov rcx, r11
    rcx = v5053;

    // 0x180f202e3: shr rcx, 0x3c
    rcx = t133;

    // 0x180f202e7: mov rsi, r11
    rsi = v5053;

    // 0x180f202ea: shr rsi, 0x20
    rsi = t134;

    // 0x180f202ee: shr rsi, cl
    rsi = t135;

    // 0x180f202f1: xor rsi, r11
    rsi = t136;

    // 0x180f202f4: imul rsi, r10
    rsi = t137;

    // 0x180f202f8: xor rsi, r8
    rsi = t138;

    // 0x180f20305: mov r11, r14
    r11 = v3012;

    // 0x180f20308: xor r11, r10
    r11 = t139;

    // 0x180f2030b: imul r11, r10
    r11 = t140;

    // 0x180f2030f: mov rcx, r11
    rcx = v5111;

    // 0x180f20312: shr rcx, 0x3c
    rcx = t141;

    // 0x180f20316: mov rbx, r11
    rbx = v5111;

    // 0x180f20319: shr rbx, 0x20
    rbx = t142;

    // 0x180f2031d: shr rbx, cl
    rbx = t143;

    // 0x180f2032a: xor rcx, rsi
    rcx = t144;

    // 0x180f2032d: or rcx, r9
    rcx = t145;

    // 0x180f20330: xor rbx, r11
    rbx = t146;

    // 0x180f20333: imul rbx, r10
    rbx = t147;

    // 0x180f20337: xor rbx, r8
    rbx = t148;

    // 0x180f20344: xor rsi, rbx
    rsi = t149;

    // 0x180f2034b: mov r15, qword ptr [rbp - 0x30]
    r15 = v3269;

    // 0x180f20359: add r9, rax
    r9 = v4479;

    // 0x180f20366: sub r10, r9
    r10 = t150;

    // 0x180f20378: or rsi, rcx
    rsi = t151;

    // 0x180f2037b: sete r11b
    r11 = t152;

    // 0x180f2038c: mov rbx, r14
    rbx = v3012;

    // 0x180f2038f: xor rbx, rsi
    rbx = t153;

    // 0x180f20392: imul rbx, rsi
    rbx = t154;

    // 0x180f20396: mov rcx, rbx
    rcx = v5269;

    // 0x180f20399: shr rcx, 0x3c
    rcx = t155;

    // 0x180f2039d: mov r15, rbx
    r15 = v5269;

    // 0x180f203a0: shr r15, 0x20
    r15 = t156;

    // 0x180f203a4: shr r15, cl
    r15 = t157;

    // 0x180f203a7: xor r15, rbx
    r15 = t158;

    // 0x180f203aa: imul r15, rsi
    r15 = t159;

    // 0x180f203ae: xor r15, r8
    r15 = t160;

    // 0x180f203b1: sub r15, rax
    r15 = t161;

    // 0x180f203b4: sub r15, rdx
    r15 = v5316;

    // 0x180f203b7: sub r15, rdi
    r15 = v5324;

    // 0x180f203ba: sub r15, r10
    r15 = v5332;

    // 0x180f203c7: add rax, r15
    rax = t162;

    // 0x180f203ca: add r9, qword ptr [rbp - 0x58]
    r9 = t163;

    // 0x180f203ce: add r9, r10
    r9 = v5358;

    // 0x180f203db: add rcx, r9
    rcx = t164;

    // 0x180f203e2: add rcx, rax
    rcx = v5376;

    // 0x180f203e9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3014;

    // 0x180f203f0: sub r14, rcx
    r14 = t165;

    // 0x180f203f3: mov rbx, r12
    rbx = v4322;

    // 0x180f203f6: imul r14, r12
    r14 = v5409;

    // 0x180f20404: imul rsi, rcx
    rsi = t166;

    // 0x180f20408: sub rsi, r14
    rsi = t167;

    // 0x180f2040b: mov r12, qword ptr [rbp - 0x10]
    r12 = v4400;

    // 0x180f2040f: imul rsi, r12
    rsi = t168;

    // 0x180f20413: add rsi, r14
    rsi = t169;

    // 0x180f20420: imul rax, qword ptr [rbp - 0x20]
    rax = t170;

    // 0x180f2042f: add r8, rax
    r8 = t171;

    // 0x180f20432: imul r8, rbx
    r8 = v5459;

    // 0x180f2043a: sub rax, r8
    rax = t172;

    // 0x180f20447: add r8, rax
    r8 = t173;

    // 0x180f2044a: imul r8, r12
    r8 = t174;

    // 0x180f20455: sub rax, r8
    rax = t175;

    // 0x180f20462: add rdi, rax
    rdi = t176;

    // 0x180f20465: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4695;

    // 0x180f20477: sub rax, rdi
    rax = v5515;

    // 0x180f20484: add rdi, rax
    rdi = t177;

    // 0x180f20487: mov r13, qword ptr [rbp - 0x98]
    r13 = v4849;

    // 0x180f20496: sub rax, rdi
    rax = v5550;

    // 0x180f204a3: add r8, rax
    r8 = t178;

    // 0x180f204a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5218;

    // 0x180f204b2: sub rax, r8
    rax = v5585;

    // 0x180f204bf: add r8, rax
    r8 = t179;

    // 0x180f204ca: or r11, rdi
    r11 = v5603;

    // 0x180f204d7: mov rax, qword ptr [rbp - 0x18]
    rax = v3265;

    // 0x180f204f9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2823;

    // 0x180f20500: or r15, r8
    r15 = v5702;

    // 0x180f20503: or r8, qword ptr [rbp - 0xe8]
    r8 = v2915;

    // 0x180f2050a: add rcx, rsi
    rcx = t180;

    // 0x180f2050d: mov rdi, r11
    rdi = v5653;

    // 0x180f20510: or rdi, r14
    rdi = v5533;

    // 0x180f20513: or r8, r12
    r8 = v5437;

    // 0x180f20516: mov rdx, r12
    rdx = v5437;

    // 0x180f20519: mov r9, r8
    r9 = v5735;

    // 0x180f2051c: or r9, r13
    r9 = v5744;

    // 0x180f2051f: or r9, rdi
    r9 = v5746;

    // 0x180f20522: or rdi, r13
    rdi = v5568;

    // 0x180f20529: neg rsi
    rsi = t181;

    // 0x180f20530: add rsi, rcx
    rsi = v5718;

    // 0x180f20533: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180f2053a: mov rax, qword ptr [rbp - 8]
    rax = v5388;

    // 0x180f20547: mov rax, qword ptr [rbp - 0xe0]
    rax = v3040;

    // 0x180f2054e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3226;

    // 0x180f20555: sub rcx, rax
    rcx = t182;

    // 0x180f20558: mov rdi, rbx
    rdi = v5417;

    // 0x180f2055f: imul rcx, rbx
    rcx = v5828;

    // 0x180f2056d: imul rsi, rax
    rsi = t183;

    // 0x180f20571: sub rsi, rcx
    rsi = t184;

    // 0x180f20574: imul rsi, rdx
    rsi = t185;

    // 0x180f20578: mov rbx, rdx
    rbx = v5742;

    // 0x180f2057b: add rsi, rcx
    rsi = t186;

    // 0x180f2057e: lea rdx, [rsi + rax]
    rdx = t187;

    // 0x180f20582: neg rsi
    rsi = t188;

    // 0x180f20585: mov rcx, rsi
    rcx = v5883;

    // 0x180f20588: sub rcx, rax
    rcx = t189;

    // 0x180f205a2: add r10, rcx
    r10 = t190;

    // 0x180f205a5: xor rax, qword ptr [rbp - 0x50]
    rax = t191;

    // 0x180f205a9: add rax, rcx
    rax = t192;

    // 0x180f205b0: add rdx, r10
    rdx = v5881;

    // 0x180f205b3: sub rsi, r10
    rsi = v5883;

    // 0x180f205b6: sub rax, r10
    rax = v5928;

    // 0x180f205bd: add rdx, rsi
    rdx = v5940;

    // 0x180f205c0: sub rax, rsi
    rax = v5956;

    // 0x180f205c7: add rax, rdx
    rax = v5968;

    // 0x180f205cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3053;

    // 0x180f205d6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3122;

    // 0x180f205da: sub rdx, rcx
    rdx = t193;

    // 0x180f205dd: imul rdx, rdi
    rdx = v6011;

    // 0x180f205eb: imul rax, rcx
    rax = t194;

    // 0x180f205ef: mov rdi, rcx
    rdi = v6007;

    // 0x180f205f2: sub rax, rdx
    rax = t195;

    // 0x180f205f5: imul rax, rbx
    rax = t196;

    // 0x180f205f9: add rax, rdx
    rax = t197;

    // 0x180f205fc: or r15, r13
    r15 = v5704;

    // 0x180f205ff: or r15, r11
    r15 = v6051;

    // 0x180f2060c: imul rcx, r15
    rcx = v6065;

    // 0x180f2061d: mov rcx, r13
    rcx = v5568;

    // 0x180f20620: or rcx, r14
    rcx = v5533;

    // 0x180f20623: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3066;

    // 0x180f2062a: imul rdx, rsi
    rdx = v6090;

    // 0x180f2062e: sub rsi, rax
    rsi = t198;

    // 0x180f20631: lea r10, [rax + rdi]
    r10 = t199;

    // 0x180f20635: neg rax
    rax = t200;

    // 0x180f2063c: sub rsi, rdi
    rsi = t201;

    // 0x180f2063f: add r10, rax
    r10 = v6104;

    // 0x180f20642: sub rsi, rax
    rsi = v6118;

    // 0x180f20649: add rsi, r10
    rsi = v6126;

    // 0x180f2066a: xor rax, qword ptr [rbp - 0x50]
    rax = t202;

    // 0x180f2066e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2792;

    // 0x180f20675: sub rcx, rax
    rcx = t203;

    // 0x180f20678: imul r9, rcx
    r9 = t204;

    // 0x180f2067c: add r9, rax
    r9 = t205;

    // 0x180f2067f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3083;

    // 0x180f20686: sub rax, rdx
    rax = t206;

    // 0x180f20689: imul rax, qword ptr [rbp - 0x68]
    rax = v6217;

    // 0x180f20698: imul rcx, rdx
    rcx = t207;

    // 0x180f2069c: sub rcx, rax
    rcx = t208;

    // 0x180f2069f: mov r10, qword ptr [rbp - 0x10]
    r10 = v4400;

    // 0x180f206a3: imul rcx, r10
    rcx = t209;

    // 0x180f206a7: add rcx, rax
    rcx = t210;

    // 0x180f206aa: add rdx, rcx
    rdx = t211;

    // 0x180f206ad: neg rcx
    rcx = t212;

    // 0x180f206b5: add rcx, rdx
    rcx = v6257;

    // 0x180f206c8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3109;

    // 0x180f206cc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3653;

    // 0x180f206d0: sub rdx, rdi
    rdx = v6307;

    // 0x180f206e1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3027;

    // 0x180f206ec: sub rax, rdi
    rax = v6327;

    // 0x180f206ef: sub rax, r8
    rax = v6331;

    // 0x180f20703: sub rdx, r8
    rdx = v6311;

    // 0x180f2070a: add rax, rcx
    rax = v6367;

    // 0x180f2070d: sub rdx, rcx
    rdx = v6359;

    // 0x180f20710: or r11, r13
    r11 = v5568;

    // 0x180f20717: add rdx, rax
    rdx = v6371;

    // 0x180f2072c: add rax, qword ptr [rbp - 0xc8]
    rax = t213;

    // 0x180f20733: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4075;

    // 0x180f20737: imul rax, rdi
    rax = t214;

    // 0x180f2073b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4429;

    // 0x180f20742: sub rdx, rax
    rdx = t215;

    // 0x180f2074f: add rcx, rdx
    rcx = t216;

    // 0x180f20752: imul rcx, r10
    rcx = t217;

    // 0x180f20756: add rcx, rax
    rcx = t218;

    // 0x180f20763: sub rax, rcx
    rax = t219;

    // 0x180f2076a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4880;

    // 0x180f20771: sub rdx, rcx
    rdx = t220;

    // 0x180f20774: sub rdx, rax
    rdx = v6481;

    // 0x180f20777: mov r8, rdx
    r8 = v6489;

    // 0x180f20784: add rdx, r8
    rdx = t221;

    // 0x180f2078b: add rcx, qword ptr [rbp - 0x58]
    rcx = t222;

    // 0x180f2078f: add rcx, rax
    rcx = v6513;

    // 0x180f2079c: add rax, rcx
    rax = t223;

    // 0x180f2079f: add rax, rdx
    rax = v6531;

    // 0x180f207b4: imul rax, rdi
    rax = t224;

    // 0x180f207b8: add rax, rsi
    rax = t225;

    // 0x180f207bb: add rax, qword ptr [rbp - 0x30]
    rax = t226;

    // 0x180f207bf: add rax, qword ptr [rbp - 0x90]
    rax = t227;

    // 0x180f207c6: add rax, qword ptr [rbp - 0x88]
    rax = v6580;

    // 0x180f207cd: add rax, qword ptr [rbp - 0x80]
    rax = v6588;

    // 0x180f207d1: add rax, qword ptr [rbp - 0x78]
    rax = v6596;

    // 0x180f207d5: add rax, qword ptr [rbp - 0x70]
    rax = v6604;

    // 0x180f207e3: add rcx, rax
    rcx = t228;

    // 0x180f207e6: add rcx, qword ptr [rbp - 8]
    rcx = t229;

    // 0x180f207f1: pop rbp
    rbp = v2057;

    // 0x1803deb81: mov rsp, r12
    rsp = v5798;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5790;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5988;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6146;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6092;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6277;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6207;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6398;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180019c50: mov r15, r8
    r15 = v6670;

    // 0x180019c53: mov rbp, rdx
    rbp = v6680;

    // 0x180019c56: mov rsi, rcx
    rsi = v6678;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3879;

    // 0x180019c6b: mov rdi, r9
    rdi = v6692;

    // 0x180019c6e: imul rdi, rdx
    rdi = t230;

    // 0x180019c72: mov r8, rdi
    r8 = v6858;

    // 0x180019c75: shr r8, 0x20
    r8 = t231;

    // 0x180019c79: mov rcx, rdi
    rcx = v6858;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t232;

    // 0x180019c80: shr r8, cl
    r8 = t233;

    // 0x180019e8d: pop rbx
    rbx = v6698;

    // 0x180019e8e: pop rbp
    rbp = v6720;

    // 0x180019e8f: pop rdi
    rdi = v6664;

    // 0x180019e90: pop rsi
    rsi = v6706;

    // 0x180019e91: pop r12
    r12 = v6700;

    // 0x180019e93: pop r13
    r13 = v6710;

    // 0x180019e95: pop r14
    r14 = v6690;

    // 0x180019e97: pop r15
    r15 = v6686;

    // 0x180390143: pop rax
    rax = v6718;

    // 0x18039025e: pop rbx
    rbx = v6904;

    // 0x18039025f: pop rax
    rax = v6993;

    // 0x1803901b4: pop rax
    rax = v7120;

    // 0x180c59a40: mov rax, qword ptr [r12]
    rax = v7547;

    // 0x181672887: mov rbp, rsp
    rbp = v7640;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v7268;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v7281;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v7601;

    // 0x1816728b6: mov rdx, rax
    rdx = v7670;

    // 0x1816728cc: mov rbx, rdi
    rbx = v7696;

    // 0x1816728e9: mov r8, rdi
    r8 = v7728;

    // 0x1816728f6: mov rax, rsi
    rax = v7734;

    // 0x181672909: imul rdi, r8
    rdi = v7754;

    // 0x18167290d: mov r15, r8
    r15 = v7730;

    // 0x181672921: mov r8, r9
    r8 = v7664;

    // 0x181672924: xor r8, rax
    r8 = v7787;

    // 0x18167292b: mov rcx, r8
    rcx = v7798;

    // 0x181672932: mov r11, r8
    r11 = v7798;

    // 0x181672954: mov rdi, r9
    rdi = v7664;

    // 0x181672957: xor rdi, rax
    rdi = v7857;

    // 0x18167295e: mov rcx, rdi
    rcx = v7868;

    // 0x181672965: mov r8, rdi
    r8 = v7868;

    // 0x181672990: mov r8, r9
    r8 = v7664;

    // 0x181672993: mov r13, r9
    r13 = v7664;

    // 0x18167299a: xor r8, rax
    r8 = v7924;

    // 0x1816729a1: mov rcx, r8
    rcx = v7948;

    // 0x1816729a8: mov r9, r8
    r9 = v7948;

    // 0x1816729df: mov r8, r13
    r8 = v7928;

    // 0x1816729e2: xor r8, rdi
    r8 = v8031;

    // 0x1816729e9: mov rcx, r8
    rcx = v8042;

    // 0x1816729f0: mov r9, r8
    r9 = v8042;

    // 0x181672a1b: mov rdi, rcx
    rdi = v8103;

    // 0x181672a2c: mov rdx, r14
    rdx = v7666;

    // 0x181672a59: mov rcx, rdi
    rcx = v8110;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v7104;

    // 0x181672a6c: imul rax, r15
    rax = v8153;

    // 0x181672a83: mov r13, rdi
    r13 = v8209;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v6910;

    // 0x181672a95: mov r8, r15
    r8 = v8213;

    // 0x181672a98: and r8, rcx
    r8 = t234;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t235;

    // 0x181672a9f: and rcx, rdi
    rcx = t236;

    // 0x181672aa2: mov r9, r15
    r9 = v8213;

    // 0x181672aa5: shr r9, 0x28
    r9 = t237;

    // 0x181672aac: adc r9d, 0
    r9 = t238;

    // 0x181672ab0: shl r9, 0x28
    r9 = t239;

    // 0x181672ac1: add rcx, r8
    rcx = t240;

    // 0x181672ac4: add rcx, r9
    rcx = t241;

    // 0x181672ac7: sub rcx, r10
    rcx = t242;

    // 0x181672aca: sub rcx, rax
    rcx = t243;

    // 0x181672acd: imul rcx, r13
    rcx = v8302;

    // 0x181672af9: sub r8, rcx
    r8 = t244;

    // 0x181672afc: add r11, rcx
    r11 = t245;

    // 0x181672b03: add r11, r8
    r11 = v8395;

    // 0x181672b27: mov rcx, rbx
    rcx = v7698;

    // 0x181672b2a: or rcx, r13
    rcx = v8211;

    // 0x181672b2d: imul r14, rcx
    r14 = v8445;

    // 0x181672b3e: mov r13, r10
    r13 = v7662;

    // 0x181672b55: mov esi, r15d
    rsi = t246;

    // 0x181672b58: and esi, r8d
    rsi = t247;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t248;

    // 0x181672b5f: mov ecx, eax
    rcx = t248;

    // 0x181672b61: and ecx, r8d
    rcx = t249;

    // 0x181672b64: mov r9, r15
    r9 = v8213;

    // 0x181672b67: shr r9, 0x15
    r9 = t250;

    // 0x181672b6b: mov ebx, r9d
    rbx = t251;

    // 0x181672b6e: and ebx, r8d
    rbx = t252;

    // 0x181672b73: adc r9d, 0
    r9 = t253;

    // 0x181672b77: mov esi, r9d
    rsi = t253;

    // 0x181672b7a: shl r9, 0x15
    r9 = t254;

    // 0x181672b7e: or rcx, r9
    rcx = t255;

    // 0x181672b81: and esi, r8d
    rsi = t256;

    // 0x181672b84: mov r9, r15
    r9 = v8213;

    // 0x181672b87: shr r9, 0x2a
    r9 = t257;

    // 0x181672b8b: mov r10d, r9d
    r10 = t258;

    // 0x181672b8e: and r10d, r8d
    r10 = t259;

    // 0x181672b93: adc r9d, 0
    r9 = t260;

    // 0x181672b97: mov esi, r9d
    rsi = t260;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t261;

    // 0x181672ba8: and rcx, rbx
    rcx = t262;

    // 0x181672bab: or rcx, r9
    rcx = t263;

    // 0x181672bae: and esi, r8d
    rsi = t264;

    // 0x181672bb1: mov r9, r15
    r9 = v8213;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t265;

    // 0x181672bbb: seta bl
    rbx = t266;

    // 0x181672bbe: xor bl, r9b
    rbx = t267;

    // 0x181672bc1: movzx esi, bl
    rsi = t268;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t269;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t270;

    // 0x181672bcd: or rcx, rsi
    rcx = t271;

    // 0x181672bda: mov r10, r15
    r10 = v8213;

    // 0x181672bdd: mov r9, r15
    r9 = v8213;

    // 0x181672be0: and r9, rsi
    r9 = t272;

    // 0x181672be3: and rdi, rsi
    rdi = t273;

    // 0x181672be6: shr r15, 0x25
    r15 = t274;

    // 0x181672bed: adc r15d, 0
    r15 = t275;

    // 0x181672bf1: shl r15, 0x25
    r15 = t276;

    // 0x181672bf5: or r15, rdi
    r15 = t277;

    // 0x181672bf8: sub r15, rcx
    r15 = t278;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v7730;

    // 0x181672bff: imul r15, r8
    r15 = v8770;

    // 0x181672c03: add r15, rcx
    r15 = t279;

    // 0x181672c20: mov rsi, r13
    rsi = v8476;

    // 0x181672c23: sub rsi, r15
    rsi = t280;

    // 0x181672c26: add rcx, rsi
    rcx = t281;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v8211;

    // 0x181672c2d: imul rcx, r13
    rcx = v8821;

    // 0x181672c36: mov edi, r10d
    rdi = t282;

    // 0x181672c39: and edi, esi
    rdi = t283;

    // 0x181672c3b: and eax, esi
    rax = t284;

    // 0x181672c3d: mov r9, r10
    r9 = v8714;

    // 0x181672c44: shr r9, 0x1e
    r9 = t285;

    // 0x181672c48: mov ebx, r9d
    rbx = t286;

    // 0x181672c4b: and ebx, esi
    rbx = t287;

    // 0x181672c4f: adc r9d, 0
    r9 = t288;

    // 0x181672c53: and esi, r9d
    rsi = t289;

    // 0x181672c56: shl r9, 0x1e
    r9 = t290;

    // 0x181672c5a: or rax, r9
    rax = t291;

    // 0x181672c5d: mov rdi, r10
    rdi = v8714;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t292;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v7580;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v6880;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v6873;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6854;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v6925;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v6692;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v7117;

    // 0x181672cc2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v6916;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v6919;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7827;

    // 0x181672ceb: mov rsi, qword ptr [rsi + rdx]
    rsi = v3053;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8489;

    // 0x181672d08: adc dil, 0
    rdi = t293;

    // 0x181672d16: and r11, rax
    r11 = t294;

    // 0x181672d19: movzx eax, dil
    rax = t295;

    // 0x181672d1d: shl rax, 0x3c
    rax = t296;

    // 0x181672d21: sub r11, r15
    r11 = t297;

    // 0x181672d24: add r11, rax
    r11 = t298;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = t299;

    // 0x181672d2f: sub r11, rcx
    r11 = t300;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v8125;

    // 0x181672d60: imul rdi, r8
    rdi = v9174;

    // 0x181672d84: imul rcx, r13
    rcx = v9213;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v8342;

    // 0x181672db7: add rdi, rdx
    rdi = v9268;

    // 0x181672dc2: mov rax, r9
    rax = v9068;

    // 0x181672dc8: mov r14, rsi
    r14 = v9064;

    // 0x181672dcb: sub r8d, r14d
    r8 = t301;

    // 0x181672dce: mov ecx, r14d
    rcx = t302;

    // 0x181672dd1: neg ecx
    rcx = t303;

    // 0x181672dd8: and ecx, edx
    rcx = t304;

    // 0x181672dda: and r8d, edx
    r8 = t305;

    // 0x181672de2: mov rdx, r9
    rdx = v9068;

    // 0x181672ded: mov rax, rsi
    rax = v9064;

    // 0x181672df4: shr rax, 0x15
    rax = t306;

    // 0x181672dfe: seta r13b
    r13 = t307;

    // 0x181672e07: setne r15b
    r15 = t308;

    // 0x181672e0b: add edx, r13d
    rdx = t309;

    // 0x181672e0e: mov ecx, edx
    rcx = t309;

    // 0x181672e10: sub ecx, eax
    rcx = t310;

    // 0x181672e12: sub ecx, r15d
    rcx = t311;

    // 0x181672e15: mov esi, ecx
    rsi = t311;

    // 0x181672e17: shl rcx, 0x15
    rcx = t312;

    // 0x181672e1b: or r8, rcx
    r8 = t313;

    // 0x181672e1e: and esi, ebx
    rsi = t314;

    // 0x181672e20: mov rcx, r9
    rcx = v9068;

    // 0x181672e27: shr r14, 0x2a
    r14 = t315;

    // 0x181672e2b: add eax, r15d
    rax = t316;

    // 0x181672e2e: neg eax
    rax = t317;

    // 0x181672e30: and eax, ebx
    rax = t318;

    // 0x181672e37: seta r9b
    r9 = t319;

    // 0x181672e43: sete dil
    rdi = t320;

    // 0x181672e4b: mov r12d, edi
    r12 = t321;

    // 0x181672e4e: and r12d, r13d
    r12 = t322;

    // 0x181672e51: or r12d, r9d
    r12 = t323;

    // 0x181672e5b: setne r10b
    r10 = t324;

    // 0x181672e5f: sete bl
    rbx = t325;

    // 0x181672e62: add r12d, ecx
    r12 = t323;

    // 0x181672e6f: and r8, rax
    r8 = t326;

    // 0x181672e72: mov eax, ebx
    rax = t327;

    // 0x181672e74: and eax, r15d
    rax = t328;

    // 0x181672e77: or eax, r10d
    rax = t329;

    // 0x181672e7a: mov ecx, r12d
    rcx = t323;

    // 0x181672e7d: sub ecx, r14d
    rcx = t330;

    // 0x181672e80: sub ecx, eax
    rcx = t331;

    // 0x181672e82: mov edx, ecx
    rdx = t331;

    // 0x181672e84: shl rcx, 0x2a
    rcx = t332;

    // 0x181672e88: or r8, rcx
    r8 = t333;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9068;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9064;

    // 0x181672e97: shr rsi, 0x3f
    rsi = t334;

    // 0x181672e9b: xor esi, ecx
    rsi = t335;

    // 0x181672e9d: add eax, r14d
    rax = t336;

    // 0x181672ea5: and edx, ecx
    rdx = t337;

    // 0x181672ea7: neg eax
    rax = t338;

    // 0x181672ea9: and eax, ecx
    rax = t339;

    // 0x181672ead: seta cl
    rcx = t340;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9123;

    // 0x181672eb8: and dil, r13b
    rdi = t341;

    // 0x181672ebb: or r9b, dil
    r9 = t342;

    // 0x181672ec5: sete dl
    rdx = t343;

    // 0x181672ec8: and dl, r9b
    rdx = t344;

    // 0x181672ecb: and bl, r15b
    rbx = t345;

    // 0x181672ece: or r10b, bl
    r10 = t346;

    // 0x181672ed1: or dl, cl
    rdx = t347;

    // 0x181672ed5: setne al
    rax = t348;

    // 0x181672ed8: sete cl
    rcx = t349;

    // 0x181672edb: and cl, r10b
    rcx = t350;

    // 0x181672ede: or cl, al
    rcx = t351;

    // 0x181672ee0: xor cl, sil
    rcx = t352;

    // 0x181672ee3: xor cl, dl
    rcx = t353;

    // 0x181672ee5: movzx eax, cl
    rax = t354;

    // 0x181672ee8: shl rax, 0x3f
    rax = t355;

    // 0x181672eec: btr r8, 0x3f
    r8 = t356;

    // 0x181672ef1: or r8, rax
    r8 = t357;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9047;

    // 0x181672ef8: sub rcx, r8
    rcx = t358;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v7730;

    // 0x181672eff: imul rcx, r15
    rcx = v9869;

    // 0x181672f03: mov rax, r11
    rax = v9754;

    // 0x181672f06: sub rax, r8
    rax = t359;

    // 0x181672f11: sub rax, rcx
    rax = t360;

    // 0x181672f14: mov rdx, rcx
    rdx = v9879;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v8125;

    // 0x181672f28: sub rcx, r8
    rcx = t361;

    // 0x181672f2b: sub rcx, rdx
    rcx = t362;

    // 0x181672f2e: add rdx, r8
    rdx = t363;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v8211;

    // 0x181672f35: imul rax, r12
    rax = v9915;

    // 0x181672f39: add rdx, rax
    rdx = t364;

    // 0x181672f3c: sub rcx, rax
    rcx = t365;

    // 0x181672f49: add r8, rcx
    r8 = t366;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v7664;

    // 0x181672f5a: mov rsi, r14
    rsi = v9994;

    // 0x181672f5d: xor rsi, rax
    rsi = v9992;

    // 0x181672f64: mov rcx, rsi
    rcx = v10005;

    // 0x181672f6b: mov rdi, rsi
    rdi = v10005;

    // 0x181672f7a: add r8, rdx
    r8 = v9966;

    // 0x181672f9f: mov rdx, r14
    rdx = v9994;

    // 0x181672fa2: xor rdx, rdi
    rdx = v10074;

    // 0x181672fa9: mov rcx, rdx
    rcx = v10085;

    // 0x181672fb0: mov rsi, rdx
    rsi = v10085;

    // 0x181672fc7: mov r10, r14
    r10 = v9994;

    // 0x181672fca: xor r10, r9
    r10 = v10121;

    // 0x181672fd1: mov rcx, r10
    rcx = v10132;

    // 0x181672fd8: mov rdx, r10
    rdx = v10132;

    // 0x181672ffa: mov r9, r14
    r9 = v9994;

    // 0x181672ffd: xor r9, rdi
    r9 = v10183;

    // 0x181673004: mov rcx, r9
    rcx = v10194;

    // 0x18167300b: mov r10, r9
    r10 = v10194;

    // 0x18167304e: sub rsi, rax
    rsi = v10272;

    // 0x181673059: imul rsi, r9
    rsi = v10274;

    // 0x18167306d: mov r9, r14
    r9 = v9994;

    // 0x181673070: xor r9, rdi
    r9 = v10308;

    // 0x181673077: mov rcx, r9
    rcx = v10319;

    // 0x18167307e: mov r10, r9
    r10 = v10319;

    // 0x1816730a8: mov r15, rdi
    r15 = v10390;

    // 0x1816730b5: mov r9, r14
    r9 = v9994;

    // 0x1816730b8: xor r9, rdi
    r9 = v10394;

    // 0x1816730bf: mov rcx, r9
    rcx = v10405;

    // 0x1816730c6: mov r10, r9
    r10 = v10405;

    // 0x1816730e4: add rsi, rax
    rsi = v10295;

    // 0x1816730fb: add rdi, rsi
    rdi = v10472;

    // 0x181673108: mov rsi, r11
    rsi = v9754;

    // 0x18167310b: xor rsi, rdx
    rsi = v10510;

    // 0x181673112: mov rcx, rsi
    rcx = v10521;

    // 0x181673119: mov rax, rsi
    rax = v10521;

    // 0x181673130: mov r10, r11
    r10 = v9754;

    // 0x181673133: xor r10, r9
    r10 = v10557;

    // 0x18167313a: mov rcx, r10
    rcx = v10568;

    // 0x181673141: mov rsi, r10
    rsi = v10568;

    // 0x181673163: mov r9, r11
    r9 = v9754;

    // 0x181673166: xor r9, rdx
    r9 = v10619;

    // 0x18167316d: mov rcx, r9
    rcx = v10630;

    // 0x181673174: mov r10, r9
    r10 = v10630;

    // 0x1816731a2: mov r10, r12
    r10 = v9960;

    // 0x1816731c2: imul r15, rsi
    r15 = v10708;

    // 0x1816731d6: mov rbx, r11
    rbx = v9754;

    // 0x1816731e0: mov r9, r11
    r9 = v9754;

    // 0x1816731e3: xor r9, rsi
    r9 = v10742;

    // 0x1816731ea: mov rcx, r9
    rcx = v10766;

    // 0x1816731f1: mov r11, r9
    r11 = v10766;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v9282;

    // 0x181673241: mov rsi, rbx
    rsi = v10744;

    // 0x181673244: xor rsi, rdx
    rsi = v10858;

    // 0x18167324b: mov rcx, rsi
    rcx = v10869;

    // 0x181673252: mov r8, rsi
    r8 = v10869;

    // 0x18167326a: mov rax, r8
    rax = v10909;

    // 0x18167328a: mov rsi, r14
    rsi = v9994;

    // 0x18167328d: xor rsi, rax
    rsi = v10955;

    // 0x181673294: mov rcx, rsi
    rcx = v10966;

    // 0x18167329b: mov r9, rsi
    r9 = v10966;

    // 0x1816732b2: mov rbx, r14
    rbx = v9994;

    // 0x1816732b5: xor rbx, r11
    rbx = v11002;

    // 0x1816732bc: mov rcx, rbx
    rcx = v11013;

    // 0x1816732c3: mov rsi, rbx
    rsi = v11013;

    // 0x1816732e5: mov r11, r14
    r11 = v9994;

    // 0x1816732e8: xor r11, rax
    r11 = v11064;

    // 0x1816732ef: mov rcx, r11
    rcx = v11075;

    // 0x1816732f6: mov rbx, r11
    rbx = v11075;

    // 0x181673328: mov r8, r13
    r8 = v9927;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v8342;

    // 0x181673335: lea rsi, [r15 + rdx]
    rsi = v10729;

    // 0x181673367: mov r10, r14
    r10 = v9994;

    // 0x18167336a: mov r13, r14
    r13 = v9994;

    // 0x18167336d: xor r13, r11
    r13 = v11210;

    // 0x181673374: mov rcx, r13
    rcx = v11223;

    // 0x18167337b: mov r14, r13
    r14 = v11223;

    // 0x1816733b3: mov rbx, r10
    rbx = v11212;

    // 0x1816733b6: xor rbx, r11
    rbx = v11298;

    // 0x1816733bd: mov rcx, rbx
    rcx = v11309;

    // 0x1816733c4: mov r14, rbx
    r14 = v11309;

    // 0x1816733de: sub r14, rdx
    r14 = v11364;

    // 0x1816733e1: sub r14, rax
    r14 = v11372;

    // 0x1816733f8: add rsi, rax
    rsi = v11398;

    // 0x18167340c: add rbx, rcx
    rbx = v11416;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v8714;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8956;

    // 0x18167341e: sub rdi, r11
    rdi = t367;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v10436;

    // 0x181673425: mov rax, r14
    rax = v11459;

    // 0x181673439: sub rcx, r11
    rcx = t368;

    // 0x18167343c: sub rcx, rax
    rcx = v11476;

    // 0x181673449: add rdx, rcx
    rdx = t369;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10716;

    // 0x181673453: imul rdx, r9
    rdx = v11494;

    // 0x181673457: add rdx, rax
    rdx = v11504;

    // 0x18167345a: mov rcx, rdi
    rcx = v11451;

    // 0x18167345d: sub rcx, rdx
    rcx = t370;

    // 0x181673464: add rcx, rdx
    rcx = v11508;

    // 0x181673480: add r8, rdi
    r8 = v11544;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10282;

    // 0x181673487: imul r8, rsi
    r8 = v11546;

    // 0x1816734a3: sub rdi, rax
    rdi = v11560;

    // 0x1816734b3: imul rax, r9
    rax = v11603;

    // 0x1816734cb: mov r10, r12
    r10 = v10851;

    // 0x1816734d6: sub rdi, rax
    rdi = v11626;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v11177;

    // 0x1816734ee: sub rdi, r15
    rdi = v11661;

    // 0x181673509: or r13, rax
    r13 = v11679;

    // 0x18167350c: mov rax, rcx
    rax = v11530;

    // 0x18167350f: neg rax
    rax = t371;

    // 0x181673516: add rax, rcx
    rax = v11530;

    // 0x181673519: add rax, r11
    rax = t372;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7543;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v8125;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v7696;

    // 0x181673547: or rdi, r9
    rdi = v11502;

    // 0x18167354a: mov r12, r14
    r12 = v11459;

    // 0x18167354d: or rdi, r14
    rdi = v11808;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v8995;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v9068;

    // 0x18167355b: sub rax, r14
    rax = v11824;

    // 0x18167355e: or rdi, r13
    rdi = v11817;

    // 0x181673561: or rdi, r10
    rdi = v11836;

    // 0x181673564: imul rdi, rax
    rdi = v11828;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v8969;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9754;

    // 0x181673576: sub rax, rcx
    rax = v11854;

    // 0x181673579: mov rbx, r12
    rbx = v11815;

    // 0x181673580: add rdi, r14
    rdi = v11850;

    // 0x181673583: sub r14, rcx
    r14 = v11826;

    // 0x181673586: sub r14, rbx
    r14 = v11880;

    // 0x18167358d: add r14, rbx
    r14 = v11868;

    // 0x181673590: add rcx, r14
    rcx = v11900;

    // 0x181673593: sub rax, r14
    rax = v11858;

    // 0x18167359a: add rcx, rax
    rcx = v11924;

    // 0x18167359d: add rax, r14
    rax = v11900;

    // 0x1816735a7: add rax, rcx
    rax = v11928;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8489;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v9064;

    // 0x1816735b9: sub rcx, rax
    rcx = t373;

    // 0x1816735bc: imul rcx, rsi
    rcx = v11979;

    // 0x1816735c0: add rcx, rax
    rcx = t374;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8982;

    // 0x1816735ca: sub rdx, rcx
    rdx = t375;

    // 0x1816735cd: mov rbx, r12
    rbx = v11815;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8714;

    // 0x1816735d8: sub rsi, rcx
    rsi = t376;

    // 0x1816735db: sub rsi, rbx
    rsi = v12017;

    // 0x1816735de: imul rsi, r9
    rsi = v12025;

    // 0x1816735e2: lea r14, [rbx + rsi]
    r14 = v12033;

    // 0x1816735e6: sub rdx, r14
    rdx = t377;

    // 0x1816735e9: add r14, rcx
    r14 = t378;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v7662;

    // 0x1816735f0: sub rax, rcx
    rax = t379;

    // 0x1816735f3: add rax, r11
    rax = t380;

    // 0x1816735f6: sub rax, rbx
    rax = v12065;

    // 0x1816735f9: sub rax, rsi
    rax = t381;

    // 0x181673600: add r14, rdx
    r14 = v12047;

    // 0x181673603: sub rax, rdx
    rax = v12081;

    // 0x181673610: add r11, rax
    r11 = t382;

    // 0x181673617: add r11, r14
    r11 = v12093;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7543;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v9008;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9021;

    // 0x18167363a: sub rax, rcx
    rax = t383;

    // 0x18167363d: mov rdi, r12
    rdi = v11815;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v9034;

    // 0x18167364b: sub rsi, rcx
    rsi = t384;

    // 0x18167364e: sub rsi, rdi
    rsi = v12175;

    // 0x181673651: imul rsi, r9
    rsi = v12183;

    // 0x181673655: add rsi, rdi
    rsi = v12191;

    // 0x181673658: add rcx, rsi
    rcx = t385;

    // 0x18167365b: sub rax, rsi
    rax = t386;

    // 0x181673662: add rcx, rax
    rcx = v12203;

    // 0x181673665: add rax, rsi
    rax = v12195;

    // 0x181673668: neg rax
    rax = t387;

    // 0x18167366f: add rax, rcx
    rax = v12223;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v10282;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7664;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v9860;

    // 0x181673685: sub rdi, rax
    rdi = t388;

    // 0x181673688: imul r12, rdi
    r12 = v12281;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9885;

    // 0x181673690: sub rcx, r12
    rcx = t389;

    // 0x181673693: imul rcx, r9
    rcx = v12295;

    // 0x181673697: or r13, r10
    r13 = v11644;

    // 0x18167369a: add rax, r12
    rax = t390;

    // 0x18167369d: sub rdi, r12
    rdi = t391;

    // 0x1816736a0: add rax, rcx
    rax = t392;

    // 0x1816736a3: sub rdi, rcx
    rdi = t393;

    // 0x1816736aa: add rdi, rax
    rdi = v12330;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v12398;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v12414;

    // 0x1816736e3: add r8, r15
    r8 = v12422;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v12430;

    // 0x181673701: mov r12, rdx
    r12 = v12131;

    // 0x18167370b: pop rbp
    rbp = v6907;

    // 0x1803e4ea0: mov rsp, r12
    rsp = v12464;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6910;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11747;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11956;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12123;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6682;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11872;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6922;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12251;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7117;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6916;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6913;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6919;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12350;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6907;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6724;

    // 0x18006d4e4: mov r14, r8
    r14 = v12498;

    // 0x18006d4e7: mov r12, rdx
    r12 = v12508;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v12506;

    // 0x18006d4f7: mov rdi, r9
    rdi = v12520;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t394;

    // 0x18006d4fe: mov r8, rdi
    r8 = v12684;

    // 0x18006d501: shr r8, 0x20
    r8 = t395;

    // 0x18006d505: mov rcx, rdi
    rcx = v12684;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t396;

    // 0x18006d50c: shr r8, cl
    r8 = t397;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v10038;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v12725;

    // 0x18006d52d: sub rcx, r15
    rcx = v12727;

    // 0x18006d539: xor rdi, r8
    rdi = t398;

    // 0x18006d53c: imul rdi, rdx
    rdi = t399;

    // 0x18006d540: xor rdi, r9
    rdi = t400;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v12723;

    // 0x18006d54f: sub rcx, r12
    rcx = v12777;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v12674;

    // 0x18006d55b: sub rax, r12
    rax = v12725;

    // 0x18006d568: imul rcx, rdi
    rcx = t401;

    // 0x18006d57b: xor r13, rcx
    r13 = t402;

    // 0x18006d57e: mov rbp, rax
    rbp = v12800;

    // 0x18006d581: mov ecx, r13d
    rcx = t403;

    // 0x18006d591: imul rcx, rdi
    rcx = t404;

    // 0x18006d59f: xor rdx, rcx
    rdx = t405;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v12854;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v12861;

    // 0x18006d5a8: add rbp, rax
    rbp = v12800;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t406;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t407;

    // 0x18006d5c8: imul rax, rdi
    rax = t408;

    // 0x18006d5db: xor rcx, r9
    rcx = t409;

    // 0x18006d5de: xor rcx, rax
    rcx = t410;

    // 0x18006d5eb: imul rax, rdi
    rax = t411;

    // 0x18006d5f6: sub r8, rax
    r8 = t412;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v12907;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t420;
    *(uint8_t*)0x7fff001fee7e = t421;
    *(uint8_t*)0x7fff001fee7d = t422;
    *(uint8_t*)0x7fff001fee7c = t423;
    *(uint8_t*)0x7fff001fee7b = t424;
    *(uint8_t*)0x7fff001fee7a = t425;
    *(uint8_t*)0x7fff001fee79 = t426;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t434;
    *(uint8_t*)0x7fff001feebe = t435;
    *(uint8_t*)0x7fff001feebd = t436;
    *(uint8_t*)0x7fff001feebc = t437;
    *(uint8_t*)0x7fff001feebb = t438;
    *(uint8_t*)0x7fff001feeba = t439;
    *(uint8_t*)0x7fff001feeb9 = t440;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t441;
    *(uint8_t*)0x7fff001feec6 = t442;
    *(uint8_t*)0x7fff001feec5 = t443;
    *(uint8_t*)0x7fff001feec4 = t444;
    *(uint8_t*)0x7fff001feec3 = t445;
    *(uint8_t*)0x7fff001feec2 = t446;
    *(uint8_t*)0x7fff001feec1 = t447;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t448;
    *(uint8_t*)0x7fff001feee6 = t449;
    *(uint8_t*)0x7fff001feee5 = t450;
    *(uint8_t*)0x7fff001feee4 = t451;
    *(uint8_t*)0x7fff001feee3 = t452;
    *(uint8_t*)0x7fff001feee2 = t453;
    *(uint8_t*)0x7fff001feee1 = t454;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t455;
    *(uint8_t*)0x7fff001feefe = t456;
    *(uint8_t*)0x7fff001feefd = t457;
    *(uint8_t*)0x7fff001feefc = t458;
    *(uint8_t*)0x7fff001feefb = t459;
    *(uint8_t*)0x7fff001feefa = t460;
    *(uint8_t*)0x7fff001feef9 = t461;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t462;
    *(uint8_t*)0x7fff001fef0e = t463;
    *(uint8_t*)0x7fff001fef0d = t464;
    *(uint8_t*)0x7fff001fef0c = t465;
    *(uint8_t*)0x7fff001fef0b = t466;
    *(uint8_t*)0x7fff001fef0a = t467;
    *(uint8_t*)0x7fff001fef09 = t468;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t469;
    *(uint8_t*)0x7fff001fef36 = t470;
    *(uint8_t*)0x7fff001fef35 = t471;
    *(uint8_t*)0x7fff001fef34 = t472;
    *(uint8_t*)0x7fff001fef33 = t473;
    *(uint8_t*)0x7fff001fef32 = t474;
    *(uint8_t*)0x7fff001fef31 = t475;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t476;
    *(uint8_t*)0x7fff001fef66 = t477;
    *(uint8_t*)0x7fff001fef65 = t478;
    *(uint8_t*)0x7fff001fef64 = t479;
    *(uint8_t*)0x7fff001fef63 = t480;
    *(uint8_t*)0x7fff001fef62 = t481;
    *(uint8_t*)0x7fff001fef61 = t482;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t483;
    *(uint8_t*)0x7fff001fef7e = t484;
    *(uint8_t*)0x7fff001fef7d = t485;
    *(uint8_t*)0x7fff001fef7c = t486;
    *(uint8_t*)0x7fff001fef7b = t487;
    *(uint8_t*)0x7fff001fef7a = t488;
    *(uint8_t*)0x7fff001fef79 = t489;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t490;
    *(uint8_t*)0x7fff001fefbe = t491;
    *(uint8_t*)0x7fff001fefbd = t492;
    *(uint8_t*)0x7fff001fefbc = t493;
    *(uint8_t*)0x7fff001fefbb = t494;
    *(uint8_t*)0x7fff001fefba = t495;
    *(uint8_t*)0x7fff001fefb9 = t496;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a85be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180056a00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180056a11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f1fb6a: push rbp
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f1fb98: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfdde5caebfa8bc93;

    // 0x180f1fb9f: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v2823;

    // 0x180f1fbb2: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfdde5caebfa8bc94;

    // 0x180f1fbbc: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2853;

    // 0x180f1fbcd: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x110b697bed6fc57c;

    // 0x180f1fbd4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x180f1fbe5: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x110b697bed6fc57b;

    // 0x180f1fbec: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v2915;

    // 0x180f1fc1e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2968;

    // 0x180f1fc26: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t497;
    *(uint8_t*)0x7fff001fed2e = t498;
    *(uint8_t*)0x7fff001fed2d = t499;
    *(uint8_t*)0x7fff001fed2c = t500;
    *(uint8_t*)0x7fff001fed2b = t501;
    *(uint8_t*)0x7fff001fed2a = t502;
    *(uint8_t*)0x7fff001fed29 = t503;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x180f1fc3d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t504;
    *(uint8_t*)0x7fff001fed7e = t505;
    *(uint8_t*)0x7fff001fed7d = t506;
    *(uint8_t*)0x7fff001fed7c = t507;
    *(uint8_t*)0x7fff001fed7b = t508;
    *(uint8_t*)0x7fff001fed7a = t509;
    *(uint8_t*)0x7fff001fed79 = t510;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x180f1fc49: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3027;

    // 0x180f1fc55: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t511;
    *(uint8_t*)0x7fff001fed56 = t512;
    *(uint8_t*)0x7fff001fed55 = t513;
    *(uint8_t*)0x7fff001fed54 = t514;
    *(uint8_t*)0x7fff001fed53 = t515;
    *(uint8_t*)0x7fff001fed52 = t516;
    *(uint8_t*)0x7fff001fed51 = t517;
    *(uint64_t*)0x7fff001fed50 = v3040;

    // 0x180f1fc64: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t518;
    *(uint8_t*)0x7fff001fed3e = t519;
    *(uint8_t*)0x7fff001fed3d = t520;
    *(uint8_t*)0x7fff001fed3c = t521;
    *(uint8_t*)0x7fff001fed3b = t522;
    *(uint8_t*)0x7fff001fed3a = t523;
    *(uint8_t*)0x7fff001fed39 = t524;
    *(uint64_t*)0x7fff001fed38 = v3053;

    // 0x180f1fc73: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t525;
    *(uint8_t*)0x7fff001fed36 = t526;
    *(uint8_t*)0x7fff001fed35 = t527;
    *(uint8_t*)0x7fff001fed34 = t528;
    *(uint8_t*)0x7fff001fed33 = t529;
    *(uint8_t*)0x7fff001fed32 = t530;
    *(uint8_t*)0x7fff001fed31 = t531;
    *(uint64_t*)0x7fff001fed30 = v3066;

    // 0x180f1fc92: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t532;
    *(uint8_t*)0x7fff001fed26 = t533;
    *(uint8_t*)0x7fff001fed25 = t534;
    *(uint8_t*)0x7fff001fed24 = t535;
    *(uint8_t*)0x7fff001fed23 = t536;
    *(uint8_t*)0x7fff001fed22 = t537;
    *(uint8_t*)0x7fff001fed21 = t538;
    *(uint64_t*)0x7fff001fed20 = v3083;

    // 0x180f1fca1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t539;
    *(uint8_t*)0x7fff001fede6 = t540;
    *(uint8_t*)0x7fff001fede5 = t541;
    *(uint8_t*)0x7fff001fede4 = t542;
    *(uint8_t*)0x7fff001fede3 = t543;
    *(uint8_t*)0x7fff001fede2 = t544;
    *(uint8_t*)0x7fff001fede1 = t545;
    *(uint64_t*)0x7fff001fede0 = v3096;

    // 0x180f1fcad: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3109;

    // 0x180f1fcb5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3122;

    // 0x180f1fcc7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3137;

    // 0x180f1fce9: cmp r11, rsi
    *(bytes<0>*)<sym> = t546;

    // 0x180f1fcec: adc ebx, 0
    *(bytes<0>*)<sym> = t547;

    // 0x180f1fd08: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3226;

    // 0x180f1fd29: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xef2c3561a577824c;

    // 0x180f1fd52: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3269;

    // 0x180f1fd84: mov qword ptr [rsi + r11], r10
    *(uint64_t*)0x7fff001fedd0 = v3350;

    // 0x180f1fd95: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3265;

    // 0x180f1fe04: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3519;

    // 0x180f1fe1a: cmp r11, rcx
    *(bytes<0>*)<sym> = v3510;

    // 0x180f1fe20: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f1ff01: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3653;

    // 0x180f1ff12: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t548;
    *(uint8_t*)0x7fff001fed6e = t549;
    *(uint8_t*)0x7fff001fed6d = t550;
    *(uint8_t*)0x7fff001fed6c = t551;
    *(uint8_t*)0x7fff001fed6b = t552;
    *(uint8_t*)0x7fff001fed6a = t553;
    *(uint8_t*)0x7fff001fed69 = t554;
    *(uint64_t*)0x7fff001fed68 = v3887;

    // 0x180f1ff49: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180f1ff5e: mov qword ptr [r9 + rax], r13
    *(uint64_t*)0x7fff001ff020 = v3879;

    // 0x180f1ff78: cmp r12, rax
    *(bytes<0>*)<sym> = t555;

    // 0x180f1ffa6: and edx, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x180f1ffa8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t557;
    *(uint8_t*)0x7fff001fee16 = t558;
    *(uint8_t*)0x7fff001fee15 = t559;
    *(uint8_t*)0x7fff001fee14 = t560;
    *(uint8_t*)0x7fff001fee13 = t561;
    *(uint8_t*)0x7fff001fee12 = t562;
    *(uint8_t*)0x7fff001fee11 = t563;
    *(uint64_t*)0x7fff001fee10 = v4075;

    // 0x180f200ba: and edx, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x180f200bd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t565;
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee25 = t567;
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee23 = t569;
    *(uint8_t*)0x7fff001fee22 = t570;
    *(uint8_t*)0x7fff001fee21 = t571;
    *(uint64_t*)0x7fff001fee20 = v4400;

    // 0x180f200cb: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t572;
    *(uint8_t*)0x7fff001fed86 = t573;
    *(uint8_t*)0x7fff001fed85 = t574;
    *(uint8_t*)0x7fff001fed84 = t575;
    *(uint8_t*)0x7fff001fed83 = t576;
    *(uint8_t*)0x7fff001fed82 = t577;
    *(uint8_t*)0x7fff001fed81 = t578;
    *(uint64_t*)0x7fff001fed80 = v4429;

    // 0x180f201b2: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4695;

    // 0x180f20201: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xadb5731423039611;

    // 0x180f20239: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4849;

    // 0x180f2024a: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v4880;

    // 0x180f2036d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5218;

    // 0x180f203e5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t579;
    *(uint8_t*)0x7fff001fee2e = t580;
    *(uint8_t*)0x7fff001fee2d = t581;
    *(uint8_t*)0x7fff001fee2c = t582;
    *(uint8_t*)0x7fff001fee2b = t583;
    *(uint8_t*)0x7fff001fee2a = t584;
    *(uint8_t*)0x7fff001fee29 = t585;
    *(uint64_t*)0x7fff001fee28 = v5388;

    // 0x180f20436: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v5467;

    // 0x180f2044e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t593;
    *(uint8_t*)0x7fff001feda6 = t594;
    *(uint8_t*)0x7fff001feda5 = t595;
    *(uint8_t*)0x7fff001feda4 = t596;
    *(uint8_t*)0x7fff001feda3 = t597;
    *(uint8_t*)0x7fff001feda2 = t598;
    *(uint8_t*)0x7fff001feda1 = t599;
    *(uint64_t*)0x7fff001feda0 = v5500;

    // 0x180f20470: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5535;

    // 0x180f20492: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5570;

    // 0x180f204ae: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5605;

    // 0x180f204c6: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5638;

    // 0x180f204eb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5673;

    // 0x180f20525: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5760;

    // 0x180f2053e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v5800;

    // 0x180f20542: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t607;
    *(uint8_t*)0x7fff001fee7e = t608;
    *(uint8_t*)0x7fff001fee7d = t609;
    *(uint8_t*)0x7fff001fee7c = t610;
    *(uint8_t*)0x7fff001fee7b = t611;
    *(uint8_t*)0x7fff001fee7a = t612;
    *(uint8_t*)0x7fff001fee79 = t613;
    *(uint64_t*)0x7fff001fee78 = v5790;

    // 0x180f2055b: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5417;

    // 0x180f205ca: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t614;
    *(uint8_t*)0x7fff001feebe = t615;
    *(uint8_t*)0x7fff001feebd = t616;
    *(uint8_t*)0x7fff001feebc = t617;
    *(uint8_t*)0x7fff001feebb = t618;
    *(uint8_t*)0x7fff001feeba = t619;
    *(uint8_t*)0x7fff001feeb9 = t620;
    *(uint64_t*)0x7fff001feeb8 = v5988;

    // 0x180f2064c: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t621;
    *(uint8_t*)0x7fff001feec6 = t622;
    *(uint8_t*)0x7fff001feec5 = t623;
    *(uint8_t*)0x7fff001feec4 = t624;
    *(uint8_t*)0x7fff001feec3 = t625;
    *(uint8_t*)0x7fff001feec2 = t626;
    *(uint8_t*)0x7fff001feec1 = t627;
    *(uint64_t*)0x7fff001feec0 = v6146;

    // 0x180f20654: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t628;
    *(uint8_t*)0x7fff001feee6 = t629;
    *(uint8_t*)0x7fff001feee5 = t630;
    *(uint8_t*)0x7fff001feee4 = t631;
    *(uint8_t*)0x7fff001feee3 = t632;
    *(uint8_t*)0x7fff001feee2 = t633;
    *(uint8_t*)0x7fff001feee1 = t634;
    *(uint64_t*)0x7fff001feee0 = v6092;

    // 0x180f206b8: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t635;
    *(uint8_t*)0x7fff001fef0e = t636;
    *(uint8_t*)0x7fff001fef0d = t637;
    *(uint8_t*)0x7fff001fef0c = t638;
    *(uint8_t*)0x7fff001fef0b = t639;
    *(uint8_t*)0x7fff001fef0a = t640;
    *(uint8_t*)0x7fff001fef09 = t641;
    *(uint64_t*)0x7fff001fef08 = v6277;

    // 0x180f206c0: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t642;
    *(uint8_t*)0x7fff001fef36 = t643;
    *(uint8_t*)0x7fff001fef35 = t644;
    *(uint8_t*)0x7fff001fef34 = t645;
    *(uint8_t*)0x7fff001fef33 = t646;
    *(uint8_t*)0x7fff001fef32 = t647;
    *(uint8_t*)0x7fff001fef31 = t648;
    *(uint64_t*)0x7fff001fef30 = v6207;

    // 0x180f2071a: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6398;

    // 0x180f207a2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t649;
    *(uint8_t*)0x7fff001fefde = t650;
    *(uint8_t*)0x7fff001fefdd = t651;
    *(uint8_t*)0x7fff001fefdc = t652;
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint64_t*)0x7fff001fefd8 = v6539;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t656;
    *(uint8_t*)0x7fff001feff6 = t657;
    *(uint8_t*)0x7fff001feff5 = t658;
    *(uint8_t*)0x7fff001feff4 = t659;
    *(uint8_t*)0x7fff001feff3 = t660;
    *(uint8_t*)0x7fff001feff2 = t661;
    *(uint8_t*)0x7fff001feff1 = t662;
    *(uint64_t*)0x7fff001feff0 = v6686;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t663;
    *(uint8_t*)0x7fff001fefee = t664;
    *(uint8_t*)0x7fff001fefed = t665;
    *(uint8_t*)0x7fff001fefec = t666;
    *(uint8_t*)0x7fff001fefeb = t667;
    *(uint8_t*)0x7fff001fefea = t668;
    *(uint8_t*)0x7fff001fefe9 = t669;
    *(uint64_t*)0x7fff001fefe8 = v6690;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t670;
    *(uint8_t*)0x7fff001fefe6 = t671;
    *(uint8_t*)0x7fff001fefe5 = t672;
    *(uint8_t*)0x7fff001fefe4 = t673;
    *(uint8_t*)0x7fff001fefe3 = t674;
    *(uint8_t*)0x7fff001fefe2 = t675;
    *(uint8_t*)0x7fff001fefe1 = t676;
    *(uint64_t*)0x7fff001fefe0 = v6710;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v6700;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t677;
    *(uint8_t*)0x7fff001fefd6 = t678;
    *(uint8_t*)0x7fff001fefd5 = t679;
    *(uint8_t*)0x7fff001fefd4 = t680;
    *(uint8_t*)0x7fff001fefd3 = t681;
    *(uint8_t*)0x7fff001fefd2 = t682;
    *(uint8_t*)0x7fff001fefd1 = t683;
    *(uint64_t*)0x7fff001fefd0 = v6706;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t684;
    *(uint8_t*)0x7fff001fefce = t685;
    *(uint8_t*)0x7fff001fefcd = t686;
    *(uint8_t*)0x7fff001fefcc = t687;
    *(uint8_t*)0x7fff001fefcb = t688;
    *(uint8_t*)0x7fff001fefca = t689;
    *(uint8_t*)0x7fff001fefc9 = t690;
    *(uint64_t*)0x7fff001fefc8 = v6664;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t691;
    *(uint8_t*)0x7fff001fefc6 = t692;
    *(uint8_t*)0x7fff001fefc5 = t693;
    *(uint8_t*)0x7fff001fefc4 = t694;
    *(uint8_t*)0x7fff001fefc3 = t695;
    *(uint8_t*)0x7fff001fefc2 = t696;
    *(uint8_t*)0x7fff001fefc1 = t697;
    *(uint64_t*)0x7fff001fefc0 = v6720;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t698;
    *(uint8_t*)0x7fff001fefbe = t699;
    *(uint8_t*)0x7fff001fefbd = t700;
    *(uint8_t*)0x7fff001fefbc = t701;
    *(uint8_t*)0x7fff001fefbb = t702;
    *(uint8_t*)0x7fff001fefba = t703;
    *(uint8_t*)0x7fff001fefb9 = t704;
    *(uint64_t*)0x7fff001fefb8 = v6698;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t705;
    *(uint8_t*)0x7fff001fee4e = t706;
    *(uint8_t*)0x7fff001fee4d = t707;
    *(uint8_t*)0x7fff001fee4c = t708;
    *(uint8_t*)0x7fff001fee4b = t709;
    *(uint8_t*)0x7fff001fee4a = t710;
    *(uint8_t*)0x7fff001fee49 = t711;
    *(uint64_t*)0x7fff001fee48 = v6910;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6718;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6979;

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
    *(uint8_t*)0x7fff001fee7f = t712;
    *(uint8_t*)0x7fff001fee7e = t713;
    *(uint8_t*)0x7fff001fee7d = t714;
    *(uint8_t*)0x7fff001fee7c = t715;
    *(uint8_t*)0x7fff001fee7b = t716;
    *(uint8_t*)0x7fff001fee7a = t717;
    *(uint8_t*)0x7fff001fee79 = t718;
    *(uint64_t*)0x7fff001fee78 = v6880;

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
    *(uint64_t*)0x7fff001fee28 = v6993;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t719;
    *(uint8_t*)0x7fff001fee26 = t720;
    *(uint8_t*)0x7fff001fee25 = t721;
    *(uint8_t*)0x7fff001fee24 = t722;
    *(uint8_t*)0x7fff001fee23 = t723;
    *(uint8_t*)0x7fff001fee22 = t724;
    *(uint8_t*)0x7fff001fee21 = t725;
    *(uint64_t*)0x7fff001fee20 = v6904;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7104;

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
    *(uint8_t*)0x7fff001feebf = t726;
    *(uint8_t*)0x7fff001feebe = t727;
    *(uint8_t*)0x7fff001feebd = t728;
    *(uint8_t*)0x7fff001feebc = t729;
    *(uint8_t*)0x7fff001feebb = t730;
    *(uint8_t*)0x7fff001feeba = t731;
    *(uint8_t*)0x7fff001feeb9 = t732;
    *(uint64_t*)0x7fff001feeb8 = v6873;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6854;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6682;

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
    *(uint8_t*)0x7fff001feee7 = t733;
    *(uint8_t*)0x7fff001feee6 = t734;
    *(uint8_t*)0x7fff001feee5 = t735;
    *(uint8_t*)0x7fff001feee4 = t736;
    *(uint8_t*)0x7fff001feee3 = t737;
    *(uint8_t*)0x7fff001feee2 = t738;
    *(uint8_t*)0x7fff001feee1 = t739;
    *(uint64_t*)0x7fff001feee0 = v6925;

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
    *(uint8_t*)0x7fff001feeff = t740;
    *(uint8_t*)0x7fff001feefe = t741;
    *(uint8_t*)0x7fff001feefd = t742;
    *(uint8_t*)0x7fff001feefc = t743;
    *(uint8_t*)0x7fff001feefb = t744;
    *(uint8_t*)0x7fff001feefa = t745;
    *(uint8_t*)0x7fff001feef9 = t746;
    *(uint64_t*)0x7fff001feef8 = v6922;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7120;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7268;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t747;
    *(uint8_t*)0x7fff001fef0e = t748;
    *(uint8_t*)0x7fff001fef0d = t749;
    *(uint8_t*)0x7fff001fef0c = t750;
    *(uint8_t*)0x7fff001fef0b = t751;
    *(uint8_t*)0x7fff001fef0a = t752;
    *(uint8_t*)0x7fff001fef09 = t753;
    *(uint64_t*)0x7fff001fef08 = v6692;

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
    *(uint8_t*)0x7fff001fef37 = t754;
    *(uint8_t*)0x7fff001fef36 = t755;
    *(uint8_t*)0x7fff001fef35 = t756;
    *(uint8_t*)0x7fff001fef34 = t757;
    *(uint8_t*)0x7fff001fef33 = t758;
    *(uint8_t*)0x7fff001fef32 = t759;
    *(uint8_t*)0x7fff001fef31 = t760;
    *(uint64_t*)0x7fff001fef30 = v7117;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6916;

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
    *(uint8_t*)0x7fff001fef67 = t761;
    *(uint8_t*)0x7fff001fef66 = t762;
    *(uint8_t*)0x7fff001fef65 = t763;
    *(uint8_t*)0x7fff001fef64 = t764;
    *(uint8_t*)0x7fff001fef63 = t765;
    *(uint8_t*)0x7fff001fef62 = t766;
    *(uint8_t*)0x7fff001fef61 = t767;
    *(uint64_t*)0x7fff001fef60 = v6913;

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
    *(uint8_t*)0x7fff001fef7f = t768;
    *(uint8_t*)0x7fff001fef7e = t769;
    *(uint8_t*)0x7fff001fef7d = t770;
    *(uint8_t*)0x7fff001fef7c = t771;
    *(uint8_t*)0x7fff001fef7b = t772;
    *(uint8_t*)0x7fff001fef7a = t773;
    *(uint8_t*)0x7fff001fef79 = t774;
    *(uint64_t*)0x7fff001fef78 = v6919;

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
    *(uint64_t*)0x7fff001fefb0 = v7281;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t775;
    *(uint8_t*)0x7fff001fefbe = t776;
    *(uint8_t*)0x7fff001fefbd = t777;
    *(uint8_t*)0x7fff001fefbc = t778;
    *(uint8_t*)0x7fff001fefbb = t779;
    *(uint8_t*)0x7fff001fefba = t780;
    *(uint8_t*)0x7fff001fefb9 = t781;
    *(uint64_t*)0x7fff001fefb8 = v6907;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6724;

    // 0x1803debad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7547;

    // 0x180c59a51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7580;

    // 0x180c59a62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7601;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t775;
    *(uint8_t*)0x7fff001fee36 = t776;
    *(uint8_t*)0x7fff001fee35 = t777;
    *(uint8_t*)0x7fff001fee34 = t778;
    *(uint8_t*)0x7fff001fee33 = t779;
    *(uint8_t*)0x7fff001fee32 = t780;
    *(uint8_t*)0x7fff001fee31 = t781;
    *(uint64_t*)0x7fff001fee30 = v6907;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x49c6c5bcf40c68b5;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7696;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x49c6c5bcf40c68b6;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7730;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7827;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7664;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7853;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8103;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v8169;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31188edb9318067e;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t782;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t783;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v8211;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xf5c29be2cca27b96;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v8342;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xb0;
    *(uint8_t*)0x7fff001fedde = 0x8e;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0xbd;
    *(uint8_t*)0x7fff001feddb = 0x1;
    *(uint8_t*)0x7fff001fedda = 0x6e;
    *(uint8_t*)0x7fff001fedd9 = 0xaf;
    *(uint64_t*)0x7fff001fedd8 = v8125;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7662;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xbf;
    *(uint8_t*)0x7fff001feda6 = 0xdd;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0x8b;
    *(uint8_t*)0x7fff001feda3 = 0x94;
    *(uint8_t*)0x7fff001feda2 = 0xd7;
    *(uint8_t*)0x7fff001feda1 = 0x8e;
    *(uint64_t*)0x7fff001feda0 = v8489;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t784;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t785;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t786;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t787;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t788;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t789;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t790;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t791;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t792;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t793;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t796;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t798;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t799;
    *(bytes<0>*)<sym> = t800;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t801;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t802;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t803;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t804;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t805;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t806;
    *(uint8_t*)0x7fff001fedce = t807;
    *(uint8_t*)0x7fff001fedcd = t808;
    *(uint8_t*)0x7fff001fedcc = t809;
    *(uint8_t*)0x7fff001fedcb = t810;
    *(uint8_t*)0x7fff001fedca = t811;
    *(uint8_t*)0x7fff001fedc9 = t812;
    *(uint64_t*)0x7fff001fedc8 = v8714;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t813;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t814;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t815;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t816;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t817;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t818;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xb9;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0x54;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v8943;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t819;
    *(uint8_t*)0x7fff001fedf6 = t820;
    *(uint8_t*)0x7fff001fedf5 = t821;
    *(uint8_t*)0x7fff001fedf4 = t822;
    *(uint8_t*)0x7fff001fedf3 = t823;
    *(uint8_t*)0x7fff001fedf2 = t824;
    *(uint8_t*)0x7fff001fedf1 = t825;
    *(uint64_t*)0x7fff001fedf0 = v8956;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t826;
    *(uint8_t*)0x7fff001fed76 = t827;
    *(uint8_t*)0x7fff001fed75 = t828;
    *(uint8_t*)0x7fff001fed74 = t829;
    *(uint8_t*)0x7fff001fed73 = t830;
    *(uint8_t*)0x7fff001fed72 = t831;
    *(uint8_t*)0x7fff001fed71 = t832;
    *(uint64_t*)0x7fff001fed70 = v8969;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0xd0;
    *(uint8_t*)0x7fff001fed6d = 0x49;
    *(uint8_t*)0x7fff001fed6c = 0xbb;
    *(uint8_t*)0x7fff001fed6b = 0x13;
    *(uint8_t*)0x7fff001fed6a = 0x31;
    *(uint8_t*)0x7fff001fed69 = 0x11;
    *(uint64_t*)0x7fff001fed68 = v8982;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t833;
    *(uint8_t*)0x7fff001fed7e = t834;
    *(uint8_t*)0x7fff001fed7d = t835;
    *(uint8_t*)0x7fff001fed7c = t836;
    *(uint8_t*)0x7fff001fed7b = t837;
    *(uint8_t*)0x7fff001fed7a = t838;
    *(uint8_t*)0x7fff001fed79 = t839;
    *(uint64_t*)0x7fff001fed78 = v8995;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t840;
    *(uint8_t*)0x7fff001fed5e = t841;
    *(uint8_t*)0x7fff001fed5d = t842;
    *(uint8_t*)0x7fff001fed5c = t843;
    *(uint8_t*)0x7fff001fed5b = t844;
    *(uint8_t*)0x7fff001fed5a = t845;
    *(uint8_t*)0x7fff001fed59 = t846;
    *(uint64_t*)0x7fff001fed58 = v9008;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t847;
    *(uint8_t*)0x7fff001fed66 = t848;
    *(uint8_t*)0x7fff001fed65 = t849;
    *(uint8_t*)0x7fff001fed64 = t850;
    *(uint8_t*)0x7fff001fed63 = t851;
    *(uint8_t*)0x7fff001fed62 = t852;
    *(uint8_t*)0x7fff001fed61 = t853;
    *(uint64_t*)0x7fff001fed60 = v9021;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v9034;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t854;
    *(uint8_t*)0x7fff001fede6 = t855;
    *(uint8_t*)0x7fff001fede5 = t856;
    *(uint8_t*)0x7fff001fede4 = t857;
    *(uint8_t*)0x7fff001fede3 = t858;
    *(uint8_t*)0x7fff001fede2 = t859;
    *(uint8_t*)0x7fff001fede1 = t860;
    *(uint64_t*)0x7fff001fede0 = v9047;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t861;
    *(bytes<0>*)<sym> = t862;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t863;
    *(uint8_t*)0x7fff001fedee = t864;
    *(uint8_t*)0x7fff001feded = t865;
    *(uint8_t*)0x7fff001fedec = t866;
    *(uint8_t*)0x7fff001fedeb = t867;
    *(uint8_t*)0x7fff001fedea = t868;
    *(uint8_t*)0x7fff001fede9 = t869;
    *(uint64_t*)0x7fff001fede8 = v9123;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9282;

    // 0x181672dcb: sub r8d, r14d
    *(bytes<0>*)<sym> = t870;

    // 0x181672dce: mov ecx, r14d
    *(bytes<0>*)<sym> = t871;

    // 0x181672dd1: neg ecx
    *(bytes<0>*)<sym> = t872;

    // 0x181672dd8: and ecx, edx
    *(bytes<0>*)<sym> = t873;

    // 0x181672dda: and r8d, edx
    *(bytes<0>*)<sym> = t874;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9068;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t875;
    *(uint8_t*)0x7fff001fee0e = t876;
    *(uint8_t*)0x7fff001fee0d = t877;
    *(uint8_t*)0x7fff001fee0c = t878;
    *(uint8_t*)0x7fff001fee0b = t879;
    *(uint8_t*)0x7fff001fee0a = t880;
    *(uint8_t*)0x7fff001fee09 = t881;
    *(uint64_t*)0x7fff001fee08 = v9064;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = t882;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = v9334;

    // 0x181672e0b: add edx, r13d
    *(bytes<0>*)<sym> = t883;

    // 0x181672e10: sub ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x181672e12: sub ecx, r15d
    *(bytes<0>*)<sym> = t885;

    // 0x181672e1e: and esi, ebx
    *(bytes<0>*)<sym> = t886;

    // 0x181672e2b: add eax, r15d
    *(bytes<0>*)<sym> = t887;

    // 0x181672e2e: neg eax
    *(bytes<0>*)<sym> = t888;

    // 0x181672e30: and eax, ebx
    *(bytes<0>*)<sym> = t889;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = t890;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t891;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v7543;

    // 0x181672e4b: mov r12d, edi
    *(bytes<0>*)<sym> = t892;

    // 0x181672e4e: and r12d, r13d
    *(bytes<0>*)<sym> = t893;

    // 0x181672e51: or r12d, r9d
    *(bytes<0>*)<sym> = t894;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = v9512;

    // 0x181672e72: mov eax, ebx
    *(bytes<0>*)<sym> = t895;

    // 0x181672e74: and eax, r15d
    *(bytes<0>*)<sym> = t896;

    // 0x181672e77: or eax, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x181672e7d: sub ecx, r14d
    *(bytes<0>*)<sym> = t898;

    // 0x181672e80: sub ecx, eax
    *(bytes<0>*)<sym> = t899;

    // 0x181672e9b: xor esi, ecx
    *(bytes<0>*)<sym> = t900;

    // 0x181672e9d: add eax, r14d
    *(bytes<0>*)<sym> = t901;

    // 0x181672ea5: and edx, ecx
    *(bytes<0>*)<sym> = t902;

    // 0x181672ea7: neg eax
    *(bytes<0>*)<sym> = t903;

    // 0x181672ea9: and eax, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = t905;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t906;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = v9734;

    // 0x181672ee5: movzx eax, cl
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t909;
    *(uint8_t*)0x7fff001fede6 = t910;
    *(uint8_t*)0x7fff001fede5 = t911;
    *(uint8_t*)0x7fff001fede4 = t912;
    *(uint8_t*)0x7fff001fede3 = t913;
    *(uint8_t*)0x7fff001fede2 = t914;
    *(uint8_t*)0x7fff001fede1 = t915;
    *(uint64_t*)0x7fff001fede0 = v9885;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t916;
    *(uint8_t*)0x7fff001fedee = t917;
    *(uint8_t*)0x7fff001feded = t918;
    *(uint8_t*)0x7fff001fedec = t919;
    *(uint8_t*)0x7fff001fedeb = t920;
    *(uint8_t*)0x7fff001fedea = t921;
    *(uint8_t*)0x7fff001fede9 = t922;
    *(uint64_t*)0x7fff001fede8 = v9860;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10282;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10436;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10716;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9754;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff027 = t923;
    *(uint8_t*)0x7fff001ff026 = t924;
    *(uint8_t*)0x7fff001ff025 = t925;
    *(uint8_t*)0x7fff001ff024 = t926;
    *(uint8_t*)0x7fff001ff023 = t927;
    *(uint8_t*)0x7fff001ff022 = t928;
    *(uint8_t*)0x7fff001ff021 = t929;
    *(uint64_t*)0x7fff001ff020 = v10038;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x78;
    *(uint8_t*)0x7fff001fee1e = 0xd3;
    *(uint8_t*)0x7fff001fee1d = 0x38;
    *(uint8_t*)0x7fff001fee1c = 0x7d;
    *(uint8_t*)0x7fff001fee1b = 0x11;
    *(uint8_t*)0x7fff001fee1a = 0x8d;
    *(uint8_t*)0x7fff001fee19 = 0x27;
    *(uint64_t*)0x7fff001fee18 = v10909;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11177;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x76;
    *(uint8_t*)0x7fff001fed9d = 0x4b;
    *(uint8_t*)0x7fff001fed9c = 0x56;
    *(uint8_t*)0x7fff001fed9b = 0x13;
    *(uint8_t*)0x7fff001fed9a = 0xbf;
    *(uint8_t*)0x7fff001fed99 = 0x7d;
    *(uint64_t*)0x7fff001fed98 = v11428;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11578;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xaa;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x3a;
    *(uint8_t*)0x7fff001fee02 = 0xb9;
    *(uint8_t*)0x7fff001fee01 = 0x6d;
    *(uint64_t*)0x7fff001fee00 = v11611;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11646;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11703;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x1;
    *(uint8_t*)0x7fff001fee46 = 0x76;
    *(uint8_t*)0x7fff001fee45 = 0x4b;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0xbf;
    *(uint8_t*)0x7fff001fee41 = 0x7d;
    *(uint64_t*)0x7fff001fee40 = v11428;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t930;
    *(uint8_t*)0x7fff001fee7e = t931;
    *(uint8_t*)0x7fff001fee7d = t932;
    *(uint8_t*)0x7fff001fee7c = t933;
    *(uint8_t*)0x7fff001fee7b = t934;
    *(uint8_t*)0x7fff001fee7a = t935;
    *(uint8_t*)0x7fff001fee79 = t936;
    *(uint64_t*)0x7fff001fee78 = v11747;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v11956;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t937;
    *(uint8_t*)0x7fff001feec6 = t938;
    *(uint8_t*)0x7fff001feec5 = t939;
    *(uint8_t*)0x7fff001feec4 = t940;
    *(uint8_t*)0x7fff001feec3 = t941;
    *(uint8_t*)0x7fff001feec2 = t942;
    *(uint8_t*)0x7fff001feec1 = t943;
    *(uint64_t*)0x7fff001feec0 = v12123;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t944;
    *(uint8_t*)0x7fff001feee6 = t945;
    *(uint8_t*)0x7fff001feee5 = t946;
    *(uint8_t*)0x7fff001feee4 = t947;
    *(uint8_t*)0x7fff001feee3 = t948;
    *(uint8_t*)0x7fff001feee2 = t949;
    *(uint8_t*)0x7fff001feee1 = t950;
    *(uint64_t*)0x7fff001feee0 = v11872;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t951;
    *(uint8_t*)0x7fff001fef0e = t952;
    *(uint8_t*)0x7fff001fef0d = t953;
    *(uint8_t*)0x7fff001fef0c = t954;
    *(uint8_t*)0x7fff001fef0b = t955;
    *(uint8_t*)0x7fff001fef0a = t956;
    *(uint8_t*)0x7fff001fef09 = t957;
    *(uint64_t*)0x7fff001fef08 = v12251;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t958;
    *(uint8_t*)0x7fff001fefb6 = t959;
    *(uint8_t*)0x7fff001fefb5 = t960;
    *(uint8_t*)0x7fff001fefb4 = t961;
    *(uint8_t*)0x7fff001fefb3 = t962;
    *(uint8_t*)0x7fff001fefb2 = t963;
    *(uint8_t*)0x7fff001fefb1 = t964;
    *(uint64_t*)0x7fff001fefb0 = v12350;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v12379;

    // 0x1803e4ea3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4ea8;

    // 0x1803e4eb0: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4eb5;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t965;
    *(uint8_t*)0x7fff001feff6 = t966;
    *(uint8_t*)0x7fff001feff5 = t967;
    *(uint8_t*)0x7fff001feff4 = t968;
    *(uint8_t*)0x7fff001feff3 = t969;
    *(uint8_t*)0x7fff001feff2 = t970;
    *(uint8_t*)0x7fff001feff1 = t971;
    *(uint64_t*)0x7fff001feff0 = v12514;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t972;
    *(uint8_t*)0x7fff001fefee = t973;
    *(uint8_t*)0x7fff001fefed = t974;
    *(uint8_t*)0x7fff001fefec = t975;
    *(uint8_t*)0x7fff001fefeb = t976;
    *(uint8_t*)0x7fff001fefea = t977;
    *(uint8_t*)0x7fff001fefe9 = t978;
    *(uint64_t*)0x7fff001fefe8 = v12518;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t979;
    *(uint8_t*)0x7fff001fefe6 = t980;
    *(uint8_t*)0x7fff001fefe5 = t981;
    *(uint8_t*)0x7fff001fefe4 = t982;
    *(uint8_t*)0x7fff001fefe3 = t983;
    *(uint8_t*)0x7fff001fefe2 = t984;
    *(uint8_t*)0x7fff001fefe1 = t985;
    *(uint64_t*)0x7fff001fefe0 = v12538;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12528;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t986;
    *(uint8_t*)0x7fff001fefd6 = t987;
    *(uint8_t*)0x7fff001fefd5 = t988;
    *(uint8_t*)0x7fff001fefd4 = t989;
    *(uint8_t*)0x7fff001fefd3 = t990;
    *(uint8_t*)0x7fff001fefd2 = t991;
    *(uint8_t*)0x7fff001fefd1 = t992;
    *(uint64_t*)0x7fff001fefd0 = v12534;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t993;
    *(uint8_t*)0x7fff001fefce = t994;
    *(uint8_t*)0x7fff001fefcd = t995;
    *(uint8_t*)0x7fff001fefcc = t996;
    *(uint8_t*)0x7fff001fefcb = t997;
    *(uint8_t*)0x7fff001fefca = t998;
    *(uint8_t*)0x7fff001fefc9 = t999;
    *(uint64_t*)0x7fff001fefc8 = v12492;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1000;
    *(uint8_t*)0x7fff001fefc6 = t1001;
    *(uint8_t*)0x7fff001fefc5 = t1002;
    *(uint8_t*)0x7fff001fefc4 = t1003;
    *(uint8_t*)0x7fff001fefc3 = t1004;
    *(uint8_t*)0x7fff001fefc2 = t1005;
    *(uint8_t*)0x7fff001fefc1 = t1006;
    *(uint64_t*)0x7fff001fefc0 = v12548;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t1007;
    *(uint8_t*)0x7fff001fefbe = t1008;
    *(uint8_t*)0x7fff001fefbd = t1009;
    *(uint8_t*)0x7fff001fefbc = t1010;
    *(uint8_t*)0x7fff001fefbb = t1011;
    *(uint8_t*)0x7fff001fefba = t1012;
    *(uint8_t*)0x7fff001fefb9 = t1013;
    *(uint64_t*)0x7fff001fefb8 = v12526;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v12674;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v12674;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t1014;
    *(uint8_t*)0x7fff001fefb6 = t1015;
    *(uint8_t*)0x7fff001fefb5 = t1016;
    *(uint8_t*)0x7fff001fefb4 = t1017;
    *(uint8_t*)0x7fff001fefb3 = t1018;
    *(uint8_t*)0x7fff001fefb2 = t1019;
    *(uint8_t*)0x7fff001fefb1 = t1020;
    *(uint64_t*)0x7fff001fefb0 = v12676;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12779;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t1021;
    *(uint8_t*)0x7fff001fef86 = t1022;
    *(uint8_t*)0x7fff001fef85 = t1023;
    *(uint8_t*)0x7fff001fef84 = t1024;
    *(uint8_t*)0x7fff001fef83 = t1025;
    *(uint8_t*)0x7fff001fef82 = t1026;
    *(uint8_t*)0x7fff001fef81 = t1027;
    *(uint64_t*)0x7fff001fef80 = v12721;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t1028;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t1029;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t1030;
    *(uint8_t*)0x7fff001fefae = t1031;
    *(uint8_t*)0x7fff001fefad = t1032;
    *(uint8_t*)0x7fff001fefac = t1033;
    *(uint8_t*)0x7fff001fefab = t1034;
    *(uint8_t*)0x7fff001fefaa = t1035;
    *(uint8_t*)0x7fff001fefa9 = t1036;
    *(uint64_t*)0x7fff001fefa8 = v12798;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t1037;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t1038;
    *(uint8_t*)0x7fff001fefa6 = t1039;
    *(uint8_t*)0x7fff001fefa5 = t1040;
    *(uint8_t*)0x7fff001fefa4 = t1041;
    *(uint8_t*)0x7fff001fefa3 = t1042;
    *(uint8_t*)0x7fff001fefa2 = t1043;
    *(uint8_t*)0x7fff001fefa1 = t1044;
    *(uint64_t*)0x7fff001fefa0 = v12520;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x42d739e94c26eb73: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1045;
    *(uint8_t*)0x147b018df2d3b29c = t1045;

    // 0x42d739e94c26eb75: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1046;
    *(uint8_t*)0x147b018df2d3b29c = t1046;

    // 0x42d739e94c26eb77: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1047;
    *(uint8_t*)0x147b018df2d3b29c = t1047;

    // 0x42d739e94c26eb79: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1048;
    *(uint8_t*)0x147b018df2d3b29c = t1048;

    // 0x42d739e94c26eb7b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1049;
    *(uint8_t*)0x147b018df2d3b29c = t1049;

    // 0x42d739e94c26eb7d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1050;
    *(uint8_t*)0x147b018df2d3b29c = t1050;

    // 0x42d739e94c26eb7f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1051;
    *(uint8_t*)0x147b018df2d3b29c = t1051;

    // 0x42d739e94c26eb81: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1052;
    *(uint8_t*)0x147b018df2d3b29c = t1052;

    // 0x42d739e94c26eb83: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1053;
    *(uint8_t*)0x147b018df2d3b29c = t1053;

    // 0x42d739e94c26eb85: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1054;
    *(uint8_t*)0x147b018df2d3b29c = t1054;

    // 0x42d739e94c26eb87: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1055;
    *(uint8_t*)0x147b018df2d3b29c = t1055;

    // 0x42d739e94c26eb89: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1056;
    *(uint8_t*)0x147b018df2d3b29c = t1056;

    // 0x42d739e94c26eb8b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1057;
    *(uint8_t*)0x147b018df2d3b29c = t1057;

    // 0x42d739e94c26eb8d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1058;
    *(uint8_t*)0x147b018df2d3b29c = t1058;

    // 0x42d739e94c26eb8f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1059;
    *(uint8_t*)0x147b018df2d3b29c = t1059;

    // 0x42d739e94c26eb91: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1060;
    *(uint8_t*)0x147b018df2d3b29c = t1060;

    // 0x42d739e94c26eb93: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1061;
    *(uint8_t*)0x147b018df2d3b29c = t1061;

    // 0x42d739e94c26eb95: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1062;
    *(uint8_t*)0x147b018df2d3b29c = t1062;

    // 0x42d739e94c26eb97: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1063;
    *(uint8_t*)0x147b018df2d3b29c = t1063;

    // 0x42d739e94c26eb99: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1064;
    *(uint8_t*)0x147b018df2d3b29c = t1064;

    // 0x42d739e94c26eb9b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1065;
    *(uint8_t*)0x147b018df2d3b29c = t1065;

    // 0x42d739e94c26eb9d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1066;
    *(uint8_t*)0x147b018df2d3b29c = t1066;

    // 0x42d739e94c26eb9f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1067;
    *(uint8_t*)0x147b018df2d3b29c = t1067;

    // 0x42d739e94c26eba1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1068;
    *(uint8_t*)0x147b018df2d3b29c = t1068;

    // 0x42d739e94c26eba3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1069;
    *(uint8_t*)0x147b018df2d3b29c = t1069;

    // 0x42d739e94c26eba5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1070;
    *(uint8_t*)0x147b018df2d3b29c = t1070;

    // 0x42d739e94c26eba7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1071;
    *(uint8_t*)0x147b018df2d3b29c = t1071;

    // 0x42d739e94c26eba9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1072;
    *(uint8_t*)0x147b018df2d3b29c = t1072;

    // 0x42d739e94c26ebab: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1073;
    *(uint8_t*)0x147b018df2d3b29c = t1073;

    // 0x42d739e94c26ebad: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1074;
    *(uint8_t*)0x147b018df2d3b29c = t1074;

    // 0x42d739e94c26ebaf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1075;
    *(uint8_t*)0x147b018df2d3b29c = t1075;

    // 0x42d739e94c26ebb1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1076;
    *(uint8_t*)0x147b018df2d3b29c = t1076;

    // 0x42d739e94c26ebb3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1077;
    *(uint8_t*)0x147b018df2d3b29c = t1077;

    // 0x42d739e94c26ebb5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1078;
    *(uint8_t*)0x147b018df2d3b29c = t1078;

    // 0x42d739e94c26ebb7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1079;
    *(uint8_t*)0x147b018df2d3b29c = t1079;

    // 0x42d739e94c26ebb9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1080;
    *(uint8_t*)0x147b018df2d3b29c = t1080;

    // 0x42d739e94c26ebbb: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1081;
    *(uint8_t*)0x147b018df2d3b29c = t1081;

    // 0x42d739e94c26ebbd: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1082;
    *(uint8_t*)0x147b018df2d3b29c = t1082;

    // 0x42d739e94c26ebbf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1083;
    *(uint8_t*)0x147b018df2d3b29c = t1083;

    // 0x42d739e94c26ebc1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1084;
    *(uint8_t*)0x147b018df2d3b29c = t1084;

    // 0x42d739e94c26ebc3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t1085;
    *(uint8_t*)0x147b018df2d3b29c = t1085;
```
