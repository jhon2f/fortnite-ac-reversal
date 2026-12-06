# Devirtualized pseudocode — chain bdll_1803c4b36

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4b36` |
| seed | `0xa83e458f89ee8966` |
| insns_emulated | `3946` |
| expected_insns | `1254` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b225a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1194 |
| raw mem_writes | 6773 |
| stmts after lifting | 2879 |
| constant-only writes before fold | 1524 |
| constant-only writes after fold  | 1524 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 898 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b225c
```

## CSE common sub-expressions

```
    t1 = (v3055 - v2863)
    t2 = (v3190 + v3163)
    t3 = (v3205 + v3197)
    t4 = (v3251 + v3163)
    t5 = (v3266 + v3258)
    t6 = (v3312 + v3163)
    t7 = (v3327 + v3319)
    t8 = (v3666 >> 0x1f)
    t9 = (v3668 & v3626)
   t10 = (v3659 * v3684)
   t11 = (v3053 >> 0x3e)
   t12 = (v3630 * v3705)
   t13 = (v3727 + v3699)
   t14 = (v3703 & v3682)
   t15 = (v3725 * v3684)
   t16 = (v3746 >> 0x1f)
   t17 = (v3761 * v3739)
   t18 = (v3768 + v3752)
   t19 = (v3772 + v3731)
   t20 = (v3697 * v3739)
   t21 = (v3799 >> 0x1f)
   t22 = (v3805 + v3780)
   t23 = (v3723 * v3739)
   t24 = (v3803 << 0x1f)
   t25 = (v3824 + v3820)
   t26 = (v3750 << 0x1f)
   t27 = (v3839 + v3831)
   t28 = (v3854 & v3856)
   t29 = (v3865 & v3856)
   t30 = zext<?>(v3874)
   t31 = zext<?>(v3877)
   t32 = zext<?>(v3888)
   t33 = (v3896 >> 0x3c)
   t34 = concat(0x0, (((~(v3925) & ~(v3929)) == 1) ? 0x1 : 0x0))
   t35 = ((v3931 + v3812) + zext<?>(v3935))
   t36 = zext<?>(v3949)
   t37 = concat(extract<63:8>(v3898), (extract<7:0>(v3898) | extract<7:0>((v3941 * 0x4))))
   t38 = concat(extract<63:8>(v3898), ((extract<7:0>(v3898) | extract<7:0>((v3941 * 0x4))) & 0xf))
   t39 = zext<?>(v3966)
   t40 = concat(extract<63:8>(v3967), (extract<7:0>((0xffffffffffffffff + v3959)) & 0x1f))
   t41 = concat(extract<63:8>(v3950), ((v3982 == 0) ? 0x1 : 0x0))
   t42 = concat(extract<63:8>(v3950), (((v3982 == 0) ? 0x1 : 0x0) - zext<?>(v3988)))
   t43 = concat(extract<63:8>(v3950), ((((v3982 == 0) ? 0x1 : 0x0) - zext<?>(v3988)) << 0x5))
   t44 = concat(extract<63:8>(v3950), (((((v3982 == 0) ? 0x1 : 0x0) - zext<?>(v3988)) << 0x5) | ((extract<7:0>(v3898) | extract<7:0>((v3941 * 0x4))) & 0xf)))
   t45 = (v4033 << 0x3e)
   t46 = (v4046 | v3867)
   t47 = (v4053 >> 0x26)
   t48 = zext<?>(v4078)
   t49 = (v4071 >> (zext<64>((((((v3982 == 0) ? 0x1 : 0x0) - zext<?>(v3988)) << 0x5) | ((extract<7:0>(v3898) | extract<7:0>((v3941 * 0x4))) & 0xf))) & 0x3f))
   t50 = zext<?>(v4088)
   t51 = zext<?>(v4091)
   t52 = zext<?>(v4106)
   t53 = zext<?>(v4109)
   t54 = zext<?>(v4118)
   t55 = (v4126 >> 0x1d)
   t56 = concat(0x0, ((v4158 == 0) ? 0x1 : 0x0))
   t57 = zext<?>(v4162)
   t58 = zext<?>(v4167)
   t59 = zext<?>(v4176)
   t60 = (v4184 >> 0x1d)
   t61 = zext<?>(v4193)
   t62 = zext<?>(v4196)
   t63 = concat(0x0, (((~(v4220) & ~(v4224)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4228)
   t65 = zext<?>(v4233)
   t66 = (v4234 << 0x1d)
   t67 = (v4119 | v4244)
   t68 = zext<?>(v4258)
   t69 = concat(extract<63:8>(v4244), ((v4271 == 0) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v4163), ((v4271 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((v4158 == 0) ? 0x1 : 0x0) & ((v4271 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, ((((v4158 == 0) ? 0x1 : 0x0) & ((v4271 == 1) ? 0x1 : 0x0)) | ((v4271 == 0) ? 0x1 : 0x0)))
   t73 = (v4291 >> 0x3a)
   t74 = zext<?>(v4300)
   t75 = concat(extract<63:8>(v4301), (extract<7:0>(v3941) << 0x4))
   t76 = concat(extract<63:8>(v4293), (extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)))
   t77 = (v4317 >> 0x3a)
   t78 = concat(extract<63:8>(v4319), (((~(v4341) & ~(v4345)) == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v4259), ((v4354 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((((v4158 == 0) ? 0x1 : 0x0) & ((v4271 == 1) ? 0x1 : 0x0)) | ((v4271 == 0) ? 0x1 : 0x0)) + (extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4))))
   t81 = zext<?>(v4366)
   t82 = concat(extract<63:8>(v4367), (extract<7:0>(v4326) - (((((v4158 == 0) ? 0x1 : 0x0) & ((v4271 == 1) ? 0x1 : 0x0)) | ((v4271 == 0) ? 0x1 : 0x0)) + (extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)))))
   t83 = concat(0x0, ((((~(v4220) & ~(v4224)) == 1) ? 0x1 : 0x0) & ((v4354 == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, (((((~(v4220) & ~(v4224)) == 1) ? 0x1 : 0x0) & ((v4354 == 1) ? 0x1 : 0x0)) | (((~(v4341) & ~(v4345)) == 1) ? 0x1 : 0x0)))
   t85 = concat(extract<63:8>(v4367), ((extract<7:0>(v4326) - (((((v4158 == 0) ? 0x1 : 0x0) & ((v4271 == 1) ? 0x1 : 0x0)) | ((v4271 == 0) ? 0x1 : 0x0)) + (extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)))) + (((((~(v4220) & ~(v4224)) == 1) ? 0x1 : 0x0) & ((v4354 == 1) ? 0x1 : 0x0)) | (((~(v4341) & ~(v4345)) == 1) ? 0x1 : 0x0))))
   t86 = zext<?>(v4400)
   t87 = (v4401 << 0x3a)
   t88 = (v4251 & v4410)
   t89 = (v4412 | v4403)
   t90 = (v4428 ^ v4426)
   t91 = (v4430 * v4426)
   t92 = (v4441 >> 0x3c)
   t93 = (v4450 >> 0x20)
   t94 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t95 = (v4459 ^ v4437)
   t96 = (v4477 ^ v4475)
   t97 = (v4479 * v4475)
   t98 = (v4490 >> 0x3c)
   t99 = (v4499 >> 0x20)
  t100 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
  t101 = (v4473 * v4426)
  t102 = (v4508 ^ v4486)
  t103 = (v4519 * v4475)
  t104 = (v4526 ^ v4515)
  t105 = (v4537 ^ v4530)
  t106 = concat(0x0, ((v4551 == 0) ? 0x1 : 0x0))
  t107 = (v4568 ^ v4566)
  t108 = (v4581 * v4566)
  t109 = (v4592 >> 0x3c)
  t110 = (v4601 >> 0x20)
  t111 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
  t112 = (v4610 ^ v4588)
  t113 = (v4617 * v4566)
  t114 = (v4624 ^ v4515)
  t115 = (v4646 ^ v4628)
  t116 = concat(0x0, ((v4660 == 0) ? 0x1 : 0x0))
  t117 = (v4655 | v4546)
  t118 = concat(0x0, ((v4687 == 1) ? 0x1 : 0x0))
  t119 = (v4419 ^ v4691)
  t120 = (v4693 * v4691)
  t121 = (v4704 >> 0x3c)
  t122 = (v4713 >> 0x20)
  t123 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
  t124 = (v4722 ^ v4700)
  t125 = (v4729 * v4691)
  t126 = (v4736 ^ v4515)
  t127 = concat(0x0, ((v4762 == 0) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v4762 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v4781)
  t130 = (v4811 * v4782)
  t131 = (v4803 + v4813)
  t132 = (v4873 * v4817)
  t133 = (v4891 + v4899)
  t134 = (v4943 ^ v3098)
  t135 = (v4924 & v4955)
  t136 = (v5001 * v4903)
  t137 = (v5019 + v5027)
  t138 = (v4955 >> 0x2)
  t139 = (v5145 * v5031)
  t140 = (v5194 + v5202)
  t141 = zext<?>(v5214)
  t142 = zext<?>(v5217)
  t143 = zext<?>(v5225)
  t144 = zext<?>(v5234)
  t145 = zext<?>(v5239)
  t146 = (v3846 >> 0x1c)
  t147 = (v5255 >> 0x1c)
  t148 = zext<?>(v5264)
  t149 = zext<?>(v5300)
  t150 = zext<?>(v5308)
  t151 = zext<?>(v5320)
  t152 = concat(0x0, (((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, (((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5363)
  t155 = zext<?>(v5374)
  t156 = zext<?>(v5382)
  t157 = zext<?>(v5391)
  t158 = zext<?>(v5400)
  t159 = (v5392 << 0x1d)
  t160 = (v5309 | v5408)
  t161 = (v5422 >> 0x39)
  t162 = concat(extract<63:8>(v5431), (extract<7:0>(v5431) << 0x5))
  t163 = concat(extract<63:8>(v5424), (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5)))
  t164 = (v4081 >> 0x39)
  t165 = concat(extract<63:8>(v5447), (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5))))
  t166 = concat(0x0, (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5473)
  t168 = concat(extract<63:8>(v5474), ((v5487 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, ((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v5375), (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5515)
  t173 = zext<?>(v5524)
  t174 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, (((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5)))))
  t178 = concat(extract<63:8>(v4293), ((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336))
  t179 = concat(extract<63:8>(v4293), (((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336) + (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))))
  t180 = concat(extract<63:8>(v4293), ((((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336) + (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))) - ((((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5))))))
  t181 = (v5415 & v5588)
  t182 = zext<?>(v5598)
  t183 = (v5599 << 0x3a)
  t184 = (v5590 | v5601)
  t185 = (v5615 & v5617)
  t186 = (v5608 >> 0x1f)
  t187 = (v5626 & v5617)
  t188 = zext<?>(v5642)
  t189 = (v5619 * v5649)
  t190 = (v5647 * v5655)
  t191 = (v5661 << 0x1f)
  t192 = (v5663 + v5651)
  t193 = zext<?>(v5678)
  t194 = (v5633 * v5649)
  t195 = (v5689 << 0x1f)
  t196 = (v5691 + v5670)
  t197 = (v5670 & v5706)
  t198 = (v5698 & v5706)
  t199 = concat(extract<63:8>(v4293), (((((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336) + (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))) - ((((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5))))) & 0x30))
  t200 = concat(extract<63:8>(v4293), ((((((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336) + (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))) - ((((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5))))) & 0x30) >> 0x4))
  t201 = zext<?>(v5737)
  t202 = zext<?>(v5740)
  t203 = (v5685 >> 0x1f)
  t204 = (v5657 >> 0x1f)
  t205 = concat(0x0, (((~(v5768) & ~(v5772)) == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((~(v5785) & ~(v5789)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v5795)
  t208 = zext<?>(v5804)
  t209 = zext<?>(v5813)
  t210 = zext<?>(v5822)
  t211 = zext<?>(v5831)
  t212 = zext<?>(v5840)
  t213 = (v5715 - v5291)
  t214 = (v5857 + v5849)
  t215 = (v5841 << 0x3e)
  t216 = (v5859 + v5867)
  t217 = concat(extract<63:8>(v5832), 0x0)
  t218 = (v6779 ^ v6777)
  t219 = (v6781 * v6777)
  t220 = (v6792 >> 0x3c)
  t221 = (v6801 >> 0x20)
  t222 = (v6803 >> (zext<64>(extract<7:0>(v6794)) & 0x3f))
  t223 = (v6810 ^ v6788)
  t224 = (v6817 * v6777)
  t225 = (v6824 ^ v4515)
  t226 = (v6963 + v6913)
  t227 = (v7470 - v7468)
  t228 = (v7494 - v7486)
  t229 = (v7460 + v7496)
  t230 = (v7579 ^ v7575)
  t231 = (v7581 * v7575)
  t232 = (v7592 >> 0x3c)
  t233 = (v7601 >> 0x20)
  t234 = (v7603 >> (zext<64>(extract<7:0>(v7594)) & 0x3f))
  t235 = (v7610 ^ v7588)
  t236 = (v7642 * v7575)
  t237 = (v7577 ^ v7653)
  t238 = (v7655 * v7653)
  t239 = (v7666 >> 0x3c)
  t240 = (v7675 >> 0x20)
  t241 = (v7677 >> (zext<64>(extract<7:0>(v7668)) & 0x3f))
  t242 = (v7684 ^ v7662)
  t243 = (v7691 * v7653)
  t244 = (v7698 ^ v7649)
  t245 = (v7709 ^ v7702)
  t246 = (v7729 * v7711)
  t247 = (v7731 - v7629)
  t248 = (v7743 + v7735)
  t249 = (v7755 ^ v7702)
  t250 = (v7775 * v7757)
  t251 = (v7777 - v3059)
  t252 = (v7789 + v7781)
  t253 = (v7932 | v7925)
  t254 = (v7941 | v4764)
  t255 = (v7943 | v7934)
  t256 = (v7959 * v7957)
  t257 = (v7965 + v7961)
  t258 = (v8028 + v6828)
  t259 = (v8502 ^ v8510)
  t260 = (v8519 - v8512)
  t261 = (v8545 + v8512)
  t262 = (v8568 ^ v8510)
  t263 = (v8577 - v8570)
  t264 = (v8593 - v8570)
  t265 = (v8615 + v8613)
  t266 = (v8711 - v8709)
  t267 = (v8733 + v8731)
  t268 = (v8831 - v8829)
  t269 = (v8861 + v8859)
  t270 = (v8894 - v8896)
  t271 = (v8906 + v8898)
  t272 = (v8918 + v8928)
  t273 = (v9000 - v8603)
  t274 = (v9035 - v7863)
  t275 = (v9045 + v9037)
  t276 = (v9055 + v8181)
  t277 = (v9472 * v9470)
  t278 = (v9478 >> 0x20)
  t279 = (v9487 >> 0x3c)
  t280 = (v9480 >> (zext<64>(extract<7:0>(v9489)) & 0x3f))
  t281 = (v9496 ^ v9474)
  t282 = (v9505 * v9470)
  t283 = (v9512 ^ v9468)
  t284 = (v9523 * v9516)
  t285 = -(v9525)
  t286 = (v9541 * v9516)
  t287 = -(v9543)
  t288 = (v9559 * v9516)
  t289 = -(v9561)
  t290 = (v9577 * v9516)
  t291 = (v9583 ^ v9468)
  t292 = (v9585 ^ v9579)
  t293 = (v9599 * v9516)
  t294 = (v9605 - v9601)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2247)
  t352 = extract<55:48>(v2247)
  t353 = extract<47:40>(v2247)
  t354 = extract<39:32>(v2247)
  t355 = extract<31:24>(v2247)
  t356 = extract<23:16>(v2247)
  t357 = extract<15:8>(v2247)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2805)
  t380 = extract<55:48>(v2805)
  t381 = extract<47:40>(v2805)
  t382 = extract<39:32>(v2805)
  t383 = extract<31:24>(v2805)
  t384 = extract<23:16>(v2805)
  t385 = extract<15:8>(v2805)
  t386 = extract<63:56>(v2818)
  t387 = extract<55:48>(v2818)
  t388 = extract<47:40>(v2818)
  t389 = extract<39:32>(v2818)
  t390 = extract<31:24>(v2818)
  t391 = extract<23:16>(v2818)
  t392 = extract<15:8>(v2818)
  t393 = extract<63:56>(v2989)
  t394 = extract<55:48>(v2989)
  t395 = extract<47:40>(v2989)
  t396 = extract<39:32>(v2989)
  t397 = extract<31:24>(v2989)
  t398 = extract<23:16>(v2989)
  t399 = extract<15:8>(v2989)
  t400 = extract<63:56>(v3027)
  t401 = extract<55:48>(v3027)
  t402 = extract<47:40>(v3027)
  t403 = extract<39:32>(v3027)
  t404 = extract<31:24>(v3027)
  t405 = extract<23:16>(v3027)
  t406 = extract<15:8>(v3027)
  t407 = extract<63:56>(v3059)
  t408 = extract<55:48>(v3059)
  t409 = extract<47:40>(v3059)
  t410 = extract<39:32>(v3059)
  t411 = extract<31:24>(v3059)
  t412 = extract<23:16>(v3059)
  t413 = extract<15:8>(v3059)
  t414 = extract<63:56>(v3072)
  t415 = extract<55:48>(v3072)
  t416 = extract<47:40>(v3072)
  t417 = extract<39:32>(v3072)
  t418 = extract<31:24>(v3072)
  t419 = extract<23:16>(v3072)
  t420 = extract<15:8>(v3072)
  t421 = extract<63:56>(v3098)
  t422 = extract<55:48>(v3098)
  t423 = extract<47:40>(v3098)
  t424 = extract<39:32>(v3098)
  t425 = extract<31:24>(v3098)
  t426 = extract<23:16>(v3098)
  t427 = extract<15:8>(v3098)
  t428 = extract<63:56>(v3111)
  t429 = extract<55:48>(v3111)
  t430 = extract<47:40>(v3111)
  t431 = extract<39:32>(v3111)
  t432 = extract<31:24>(v3111)
  t433 = extract<23:16>(v3111)
  t434 = extract<15:8>(v3111)
  t435 = extract<63:56>(v3675)
  t436 = extract<55:48>(v3675)
  t437 = extract<47:40>(v3675)
  t438 = extract<39:32>(v3675)
  t439 = extract<31:24>(v3675)
  t440 = extract<23:16>(v3675)
  t441 = extract<15:8>(v3675)
  t442 = extract<63:56>(v3705)
  t443 = extract<55:48>(v3705)
  t444 = extract<47:40>(v3705)
  t445 = extract<39:32>(v3705)
  t446 = extract<31:24>(v3705)
  t447 = extract<23:16>(v3705)
  t448 = extract<15:8>(v3705)
  t449 = extract<63:56>(v3739)
  t450 = extract<55:48>(v3739)
  t451 = extract<47:40>(v3739)
  t452 = extract<39:32>(v3739)
  t453 = extract<31:24>(v3739)
  t454 = extract<23:16>(v3739)
  t455 = extract<15:8>(v3739)
  t456 = extract<31:0>(v3846)
  t457 = -(v3874)
  t458 = (v3877 & 0x1fffffff)
  t459 = (v3820 - v3858)
  t460 = (v3867 - v3858)
  t461 = extract<31:0>((v3941 * 0x4))
  t462 = extract<31:0>((0xffffffffffffffff + v3959))
  t463 = ((extract<7:0>((0xffffffffffffffff + v3959)) & 0x1f) - 0x1f)
  t464 = ((extract<7:0>((0xffffffffffffffff + v3959)) & 0x1f) - ((extract<7:0>(v3898) | extract<7:0>((v3941 * 0x4))) & 0xf))
  t465 = extract<63:56>(v3941)
  t466 = extract<55:48>(v3941)
  t467 = extract<47:40>(v3941)
  t468 = extract<39:32>(v3941)
  t469 = extract<31:24>(v3941)
  t470 = extract<23:16>(v3941)
  t471 = extract<15:8>(v3941)
  t472 = extract<63:56>(v3867)
  t473 = extract<55:48>(v3867)
  t474 = extract<47:40>(v3867)
  t475 = extract<39:32>(v3867)
  t476 = extract<31:24>(v3867)
  t477 = extract<23:16>(v3867)
  t478 = extract<15:8>(v3867)
  t479 = extract<31:0>(v4009)
  t480 = extract<31:0>(v4081)
  t481 = (v4088 & 0x1fffffff)
  t482 = extract<31:24>(v4091)
  t483 = extract<23:16>(v4091)
  t484 = extract<15:8>(v4091)
  t485 = (v4106 - extract<31:0>(v3846))
  t486 = (v4109 & 0x1fffffff)
  t487 = extract<63:56>(v4128)
  t488 = extract<55:48>(v4128)
  t489 = extract<47:40>(v4128)
  t490 = extract<39:32>(v4128)
  t491 = extract<31:24>(v4128)
  t492 = extract<23:16>(v4128)
  t493 = extract<15:8>(v4128)
  t494 = extract<31:0>((v4160 + v4128))
  t495 = -(v4162)
  t496 = (v4167 & 0x1fffffff)
  t497 = extract<31:0>(v4186)
  t498 = (v4193 & 0x1fffffff)
  t499 = extract<31:24>(v4196)
  t500 = extract<23:16>(v4196)
  t501 = extract<15:8>(v4196)
  t502 = (v3888 - v4118)
  t503 = extract<31:0>((v4186 + v4226))
  t504 = (v4228 - v4162)
  t505 = (v4233 & 0x1fffffff)
  t506 = extract<31:0>(v3941)
  t507 = extract<63:56>(v4319)
  t508 = extract<55:48>(v4319)
  t509 = extract<47:40>(v4319)
  t510 = extract<39:32>(v4319)
  t511 = extract<31:24>(v4319)
  t512 = extract<23:16>(v4319)
  t513 = extract<15:8>(v4319)
  t514 = (v4176 - v4258)
  t515 = (v4228 & 0x1fffffff)
  t516 = extract<31:0>(v4326)
  t517 = ((extract<7:0>(v4326) - (((((v4158 == 0) ? 0x1 : 0x0) & ((v4271 == 1) ? 0x1 : 0x0)) | ((v4271 == 0) ? 0x1 : 0x0)) + (extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)))) + (((((~(v4220) & ~(v4224)) == 1) ? 0x1 : 0x0) & ((v4354 == 1) ? 0x1 : 0x0)) | (((~(v4341) & ~(v4345)) == 1) ? 0x1 : 0x0)))
  t518 = zext<?>(v4399)
  t519 = extract<63:56>(v4419)
  t520 = extract<55:48>(v4419)
  t521 = extract<47:40>(v4419)
  t522 = extract<39:32>(v4419)
  t523 = extract<31:24>(v4419)
  t524 = extract<23:16>(v4419)
  t525 = extract<15:8>(v4419)
  t526 = extract<63:56>(v4515)
  t527 = extract<55:48>(v4515)
  t528 = extract<47:40>(v4515)
  t529 = extract<39:32>(v4515)
  t530 = extract<31:24>(v4515)
  t531 = extract<23:16>(v4515)
  t532 = extract<15:8>(v4515)
  t533 = (v4740 - v4747)
  t534 = (extract<31:0>(v4779) & extract<31:0>(v4689))
  t535 = extract<63:56>(v4833)
  t536 = extract<55:48>(v4833)
  t537 = extract<47:40>(v4833)
  t538 = extract<39:32>(v4833)
  t539 = extract<31:24>(v4833)
  t540 = extract<23:16>(v4833)
  t541 = extract<15:8>(v4833)
  t542 = extract<63:56>(v4962)
  t543 = extract<55:48>(v4962)
  t544 = extract<47:40>(v4962)
  t545 = extract<39:32>(v4962)
  t546 = extract<31:24>(v4962)
  t547 = extract<23:16>(v4962)
  t548 = extract<15:8>(v4962)
  t549 = extract<63:56>(v4903)
  t550 = extract<55:48>(v4903)
  t551 = extract<47:40>(v4903)
  t552 = extract<39:32>(v4903)
  t553 = extract<31:24>(v4781)
  t554 = extract<23:16>(v4781)
  t555 = extract<15:8>(v4781)
  t556 = extract<63:56>(v5075)
  t557 = extract<55:48>(v5075)
  t558 = extract<47:40>(v5075)
  t559 = extract<39:32>(v5075)
  t560 = extract<31:24>(v5075)
  t561 = extract<23:16>(v5075)
  t562 = extract<15:8>(v5075)
  t563 = (v5214 & extract<31:0>(v3846))
  t564 = (v5217 + v5217)
  t565 = extract<31:0>((v4081 + v3846))
  t566 = (v5234 - v5225)
  t567 = (extract<31:0>(v5257) & extract<31:0>(v5248))
  t568 = (v5234 & 0x1fffffff)
  t569 = (v5239 & 0x1fffffff)
  t570 = (extract<31:0>(v4186) + extract<31:0>(v5318))
  t571 = (v4091 - v5300)
  t572 = (v5308 - v5300)
  t573 = (v5320 + extract<31:0>(v5344))
  t574 = (v5363 & 0x1fffffff)
  t575 = (v5363 - v5264)
  t576 = (v5382 - extract<31:0>(v5361))
  t577 = (0x1fffffff & v5391)
  t578 = (v4196 - v5374)
  t579 = (extract<31:0>(v5471) + extract<31:0>(v5344))
  t580 = (v5473 & 0x1fffffff)
  t581 = (v5400 - v5374)
  t582 = (v5264 + extract<31:0>(v5361))
  t583 = -(v5515)
  t584 = (v5524 & 0x1fffffff)
  t585 = ((((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336) + (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))) - ((((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5)))))
  t586 = zext<?>(v5597)
  t587 = (extract<31:0>(v5640) * extract<31:0>(v5619))
  t588 = (extract<31:0>(v5655) * extract<31:0>(v5633))
  t589 = ((((((extract<7:0>(v4293) | (extract<7:0>(v3941) << 0x4)) + v4336) + (((((~(v5338) & ~(v5342)) == 1) ? 0x1 : 0x0) & ((v5487 == 1) ? 0x1 : 0x0)) | (((~(v5463) & ~(v5467)) == 1) ? 0x1 : 0x0))) - ((((((~(v5355) & ~(v5359)) == 1) ? 0x1 : 0x0) & ((v5538 == 1) ? 0x1 : 0x0)) | (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5447) & (extract<7:0>(v5424) | (extract<7:0>(v5431) << 0x5))))) & 0x30) >> 0x4)
  t590 = zext<?>(v5736)
  t591 = (extract<31:0>(v5649) * v5737)
  t592 = (v5651 - v5708)
  t593 = (v5708 - v5715)
  t594 = (v5740 + v5642)
  t595 = (v5795 + v5678)
  t596 = (extract<31:0>(v5745) + v5804)
  t597 = (extract<31:0>(v5752) + v5813)
  t598 = (extract<31:0>(v5774) + v5822)
  t599 = (extract<31:0>(v5791) + v5831)
  t600 = extract<63:56>(v6828)
  t601 = extract<55:48>(v6828)
  t602 = extract<47:40>(v6828)
  t603 = extract<39:32>(v6828)
  t604 = extract<31:24>(v6828)
  t605 = extract<23:16>(v6828)
  t606 = extract<15:8>(v6828)
  t607 = extract<63:56>(v7621)
  t608 = extract<55:48>(v7621)
  t609 = extract<47:40>(v7621)
  t610 = extract<39:32>(v7621)
  t611 = extract<31:24>(v7621)
  t612 = extract<23:16>(v7621)
  t613 = extract<15:8>(v7621)
  t614 = extract<63:56>(v7711)
  t615 = extract<55:48>(v7711)
  t616 = extract<47:40>(v7711)
  t617 = extract<39:32>(v7711)
  t618 = extract<31:24>(v7711)
  t619 = extract<23:16>(v7711)
  t620 = extract<15:8>(v7711)
  t621 = extract<63:56>(v7757)
  t622 = extract<55:48>(v7757)
  t623 = extract<47:40>(v7757)
  t624 = extract<39:32>(v7757)
  t625 = extract<31:24>(v7757)
  t626 = extract<23:16>(v7757)
  t627 = extract<15:8>(v7757)
  t628 = extract<63:56>(v8485)
  t629 = extract<55:48>(v8485)
  t630 = extract<47:40>(v8485)
  t631 = extract<39:32>(v8485)
  t632 = extract<31:24>(v8485)
  t633 = extract<23:16>(v8485)
  t634 = extract<15:8>(v8485)
  t635 = extract<63:56>(v8549)
  t636 = extract<55:48>(v8549)
  t637 = extract<47:40>(v8549)
  t638 = extract<39:32>(v8549)
  t639 = extract<31:24>(v8549)
  t640 = extract<23:16>(v8549)
  t641 = extract<15:8>(v8549)
  t642 = extract<63:56>(v8690)
  t643 = extract<55:48>(v8690)
  t644 = extract<47:40>(v8690)
  t645 = extract<39:32>(v8690)
  t646 = extract<31:24>(v8690)
  t647 = extract<23:16>(v8690)
  t648 = extract<15:8>(v8690)
  t649 = extract<63:56>(v8757)
  t650 = extract<55:48>(v8757)
  t651 = extract<47:40>(v8757)
  t652 = extract<39:32>(v8757)
  t653 = extract<31:24>(v8757)
  t654 = extract<23:16>(v8757)
  t655 = extract<15:8>(v8757)
  t656 = extract<63:56>(v8875)
  t657 = extract<55:48>(v8875)
  t658 = extract<47:40>(v8875)
  t659 = extract<39:32>(v8875)
  t660 = extract<31:24>(v8875)
  t661 = extract<23:16>(v8875)
  t662 = extract<15:8>(v8875)
  t663 = extract<63:56>(v8932)
  t664 = extract<55:48>(v8932)
  t665 = extract<47:40>(v8932)
  t666 = extract<39:32>(v8932)
  t667 = extract<31:24>(v8932)
  t668 = extract<23:16>(v8932)
  t669 = extract<15:8>(v8932)
  t670 = extract<63:56>(v9016)
  t671 = extract<55:48>(v9016)
  t672 = extract<47:40>(v9016)
  t673 = extract<39:32>(v9016)
  t674 = extract<31:24>(v9016)
  t675 = extract<23:16>(v9016)
  t676 = extract<15:8>(v9016)
  t677 = extract<63:56>(v9059)
  t678 = extract<55:48>(v9059)
  t679 = extract<47:40>(v9059)
  t680 = extract<39:32>(v9059)
  t681 = extract<31:24>(v9059)
  t682 = extract<23:16>(v9059)
  t683 = extract<15:8>(v9059)
  t684 = extract<63:56>(v9344)
  t685 = extract<55:48>(v9344)
  t686 = extract<47:40>(v9344)
  t687 = extract<39:32>(v9344)
  t688 = extract<31:24>(v9344)
  t689 = extract<23:16>(v9344)
  t690 = extract<15:8>(v9344)
  t691 = extract<63:56>(v9348)
  t692 = extract<55:48>(v9348)
  t693 = extract<47:40>(v9348)
  t694 = extract<39:32>(v9348)
  t695 = extract<31:24>(v9348)
  t696 = extract<23:16>(v9348)
  t697 = extract<15:8>(v9348)
  t698 = extract<63:56>(v9364)
  t699 = extract<55:48>(v9364)
  t700 = extract<47:40>(v9364)
  t701 = extract<39:32>(v9364)
  t702 = extract<31:24>(v9364)
  t703 = extract<23:16>(v9364)
  t704 = extract<15:8>(v9364)
  t705 = extract<63:56>(v9322)
  t706 = extract<55:48>(v9322)
  t707 = extract<47:40>(v9322)
  t708 = extract<39:32>(v9322)
  t709 = extract<31:24>(v9322)
  t710 = extract<23:16>(v9322)
  t711 = extract<15:8>(v9322)
  t712 = extract<63:56>(v9356)
  t713 = extract<55:48>(v9356)
  t714 = extract<47:40>(v9356)
  t715 = extract<39:32>(v9356)
  t716 = extract<31:24>(v9356)
  t717 = extract<23:16>(v9356)
  t718 = extract<15:8>(v9356)
  t719 = extract<7:0>(v9601)
  t720 = (0x2 * extract<7:0>(v9601))
  t721 = (0x3 * extract<7:0>(v9601))
  t722 = (0x4 * extract<7:0>(v9601))
  t723 = (0x5 * extract<7:0>(v9601))
  t724 = (0x6 * extract<7:0>(v9601))
  t725 = (0x7 * extract<7:0>(v9601))
  t726 = (0x8 * extract<7:0>(v9601))
  t727 = (0x9 * extract<7:0>(v9601))
  t728 = (0xa * extract<7:0>(v9601))
  t729 = (0xb * extract<7:0>(v9601))
  t730 = (0xc * extract<7:0>(v9601))
  t731 = (0xd * extract<7:0>(v9601))
  t732 = (0xe * extract<7:0>(v9601))
  t733 = (0xf * extract<7:0>(v9601))
  t734 = (0x10 * extract<7:0>(v9601))
  t735 = (0x11 * extract<7:0>(v9601))
  t736 = (0x12 * extract<7:0>(v9601))
  t737 = (0x13 * extract<7:0>(v9601))
  t738 = (0x14 * extract<7:0>(v9601))
  t739 = (0x15 * extract<7:0>(v9601))
  t740 = (0x16 * extract<7:0>(v9601))
  t741 = (0x17 * extract<7:0>(v9601))
  t742 = (0x18 * extract<7:0>(v9601))
  t743 = (0x19 * extract<7:0>(v9601))
  t744 = (0x1a * extract<7:0>(v9601))
  t745 = (0x1b * extract<7:0>(v9601))
  t746 = (0x1c * extract<7:0>(v9601))
  t747 = (0x1d * extract<7:0>(v9601))
  t748 = (0x1e * extract<7:0>(v9601))
  t749 = (0x1f * extract<7:0>(v9601))
  t750 = (0x20 * extract<7:0>(v9601))
  t751 = (0x21 * extract<7:0>(v9601))
  t752 = (0x22 * extract<7:0>(v9601))
  t753 = (0x23 * extract<7:0>(v9601))
  t754 = (0x24 * extract<7:0>(v9601))
  t755 = (0x25 * extract<7:0>(v9601))
  t756 = (0x26 * extract<7:0>(v9601))
  t757 = (0x27 * extract<7:0>(v9601))
  t758 = (0x28 * extract<7:0>(v9601))
  t759 = (0x29 * extract<7:0>(v9601))
  t760 = (0x2a * extract<7:0>(v9601))
  t761 = (0x2b * extract<7:0>(v9601))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180cfb9e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18168d332: mov rbp, rsp
    rbp = v2770;

    // 0x18168d33c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18168d347: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18168d353: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18168d35f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18168d364: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18168d38a: mov rcx, r10
    rcx = v2863;

    // 0x18168d3f8: imul rcx, rdx
    rcx = v2877;

    // 0x18168d3fc: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18168d41a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18168d438: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x18168d440: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18168d448: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18168d450: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18168d45f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18168d47d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18168d48c: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18168d49b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18168d4cf: sub rax, r10
    rax = t1;

    // 0x18168d4d2: mov rcx, r11
    rcx = v2932;

    // 0x18168d4ea: add rcx, rax
    rcx = t2;

    // 0x18168d4f7: add rdx, rcx
    rdx = t3;

    // 0x18168d529: add rcx, rax
    rcx = t4;

    // 0x18168d536: add rdx, rcx
    rdx = t5;

    // 0x18168d568: add rcx, rax
    rcx = t6;

    // 0x18168d575: add rax, rcx
    rax = t7;

    // 0x18168d5a1: mov rcx, r9
    rcx = v3057;

    // 0x18168d5b7: mov rdx, rcx
    rdx = v3384;

    // 0x18168d5ec: mov rax, qword ptr [rcx + r10]
    rax = v3348;

    // 0x18168d634: mov r13, r8
    r13 = v2833;

    // 0x18168d661: mov rax, qword ptr [rcx + r10]
    rax = v3463;

    // 0x18168d66a: mov rcx, rax
    rcx = v3624;

    // 0x18168d670: mov rdx, rax
    rdx = v3624;

    // 0x18168d673: mov rsi, rax
    rsi = v3624;

    // 0x18168d681: mov rax, rbx
    rax = v3053;

    // 0x18168d684: shr rax, 0x1f
    rax = t8;

    // 0x18168d688: and rax, rdi
    rax = t9;

    // 0x18168d691: mov r10, rax
    r10 = v3675;

    // 0x18168d69b: mov rax, rdx
    rax = v3659;

    // 0x18168d69e: imul rdx, r10
    rdx = t10;

    // 0x18168d6a2: mov r9, rbx
    r9 = v3053;

    // 0x18168d6a5: shr rbx, 0x3e
    rbx = t11;

    // 0x18168d6ad: mov r8, rcx
    r8 = v3630;

    // 0x18168d6b0: mov rdi, rcx
    rdi = v3630;

    // 0x18168d6b3: imul rcx, rbx
    rcx = t12;

    // 0x18168d6b7: add rcx, rdx
    rcx = t13;

    // 0x18168d6ba: and r9, r11
    r9 = t14;

    // 0x18168d6bd: imul rdi, r10
    rdi = t15;

    // 0x18168d6c1: mov r14, rdi
    r14 = v3746;

    // 0x18168d6c4: shr rdi, 0x1f
    rdi = t16;

    // 0x18168d6c8: mov rdx, rsi
    rdx = v3639;

    // 0x18168d6cf: imul rdx, r9
    rdx = t17;

    // 0x18168d6d3: add rdx, rdi
    rdx = t18;

    // 0x18168d6d6: add rdx, rcx
    rdx = t19;

    // 0x18168d6dd: imul rax, r9
    rax = t20;

    // 0x18168d6e1: mov rcx, rax
    rcx = v3799;

    // 0x18168d6e4: shr rax, 0x1f
    rax = t21;

    // 0x18168d6e8: add rax, rdx
    rax = t22;

    // 0x18168d6eb: imul r8, r9
    r8 = t23;

    // 0x18168d6ef: shl rcx, 0x1f
    rcx = t24;

    // 0x18168d6f3: add rcx, r8
    rcx = t25;

    // 0x18168d6f6: shl r14, 0x1f
    r14 = t26;

    // 0x18168d6fa: add r14, rcx
    r14 = t27;

    // 0x18168d6fd: mov r9, rcx
    r9 = v3831;

    // 0x18168d70a: and r9, rcx
    r9 = t28;

    // 0x18168d70d: mov rdi, r14
    rdi = v3846;

    // 0x18168d710: and rdi, rcx
    rdi = t29;

    // 0x18168d713: mov edx, r14d
    rdx = t30;

    // 0x18168d716: neg edx
    rdx = t31;

    // 0x18168d71e: and edx, r15d
    rdx = t32;

    // 0x18168d721: mov rcx, rdi
    rcx = v3867;

    // 0x18168d724: shr rcx, 0x3c
    rcx = t33;

    // 0x18168d734: seta bl
    rbx = t34;

    // 0x18168d73a: adc rbx, rax
    rbx = t35;

    // 0x18168d73d: lea eax, [rbx*4]
    rax = t36;

    // 0x18168d744: or cl, al
    rcx = t37;

    // 0x18168d746: and cl, 0xf
    rcx = t38;

    // 0x18168d749: lea r8d, [rcx - 1]
    r8 = t39;

    // 0x18168d74d: and r8b, 0x1f
    r8 = t40;

    // 0x18168d755: setne al
    rax = t41;

    // 0x18168d75b: sbb al, 0
    rax = t42;

    // 0x18168d75d: shl al, 5
    rax = t43;

    // 0x18168d760: or al, cl
    rax = t44;

    // 0x18168d76b: mov r12, rbx
    r12 = v3941;

    // 0x18168d775: shl r12, 0x3e
    r12 = t45;

    // 0x18168d779: or r12, rdi
    r12 = t46;

    // 0x18168d780: shr r12, cl
    r12 = t47;

    // 0x18168d783: mov ecx, eax
    rcx = t48;

    // 0x18168d785: shr r12, cl
    r12 = t49;

    // 0x18168d788: mov eax, r12d
    rax = t50;

    // 0x18168d78b: and eax, r15d
    rax = t51;

    // 0x18168d791: mov r10d, r12d
    r10 = t52;

    // 0x18168d794: sub r10d, r14d
    r10 = t53;

    // 0x18168d797: and r10d, r15d
    r10 = t54;

    // 0x18168d79a: mov rax, r14
    rax = v3846;

    // 0x18168d79d: shr rax, 0x1d
    rax = t55;

    // 0x18168d7ac: setne cl
    rcx = t56;

    // 0x18168d7af: lea r11d, [rcx + rax]
    r11 = t57;

    // 0x18168d7b3: mov r8d, r11d
    r8 = t57;

    // 0x18168d7b6: neg r8d
    r8 = t58;

    // 0x18168d7b9: and r8d, r15d
    r8 = t59;

    // 0x18168d7bc: mov r9, r12
    r9 = v4081;

    // 0x18168d7bf: shr r9, 0x1d
    r9 = t60;

    // 0x18168d7c3: mov eax, r9d
    rax = t61;

    // 0x18168d7c6: and eax, r15d
    rax = t62;

    // 0x18168d7d2: seta r13b
    r13 = t63;

    // 0x18168d7d6: lea esi, [r9 + r13]
    rsi = t64;

    // 0x18168d7da: mov eax, esi
    rax = t64;

    // 0x18168d7dc: sub eax, r11d
    rax = t65;

    // 0x18168d7df: mov edx, eax
    rdx = t65;

    // 0x18168d7e1: shl rax, 0x1d
    rax = t66;

    // 0x18168d7e5: or r10, rax
    r10 = t67;

    // 0x18168d7e8: and edx, r15d
    rdx = t68;

    // 0x18168d7ee: setne al
    rax = t69;

    // 0x18168d7f1: sete r11b
    r11 = t70;

    // 0x18168d7f5: and cl, r11b
    rcx = t71;

    // 0x18168d7f8: or cl, al
    rcx = t72;

    // 0x18168d7fa: mov r11, rdi
    r11 = v3867;

    // 0x18168d7fd: shr r11, 0x3a
    r11 = t73;

    // 0x18168d801: mov eax, ebx
    rax = t74;

    // 0x18168d803: shl al, 4
    rax = t75;

    // 0x18168d806: or r11b, al
    r11 = t76;

    // 0x18168d809: mov rax, r12
    rax = v4081;

    // 0x18168d80c: shr rax, 0x3a
    rax = t77;

    // 0x18168d810: mov rdi, rax
    rdi = v4319;

    // 0x18168d81d: seta al
    rax = t78;

    // 0x18168d826: sete dl
    rdx = t79;

    // 0x18168d829: add cl, r11b
    rcx = t80;

    // 0x18168d82c: mov esi, edi
    rsi = t81;

    // 0x18168d82e: sub sil, cl
    rsi = t82;

    // 0x18168d831: and r13b, dl
    r13 = t83;

    // 0x18168d834: or r13b, al
    r13 = t84;

    // 0x18168d837: add sil, r13b
    rsi = t85;

    // 0x18168d83a: movzx eax, sil
    rax = t86;

    // 0x18168d83e: shl rax, 0x3a
    rax = t87;

    // 0x18168d84c: and r10, rcx
    r10 = t88;

    // 0x18168d84f: or r10, rax
    r10 = t89;

    // 0x18168d85c: mov rdx, r10
    rdx = v4419;

    // 0x18168d85f: xor rdx, rax
    rdx = t90;

    // 0x18168d862: imul rdx, rax
    rdx = t91;

    // 0x18168d866: mov rcx, rdx
    rcx = v4437;

    // 0x18168d869: shr rcx, 0x3c
    rcx = t92;

    // 0x18168d86d: mov rsi, rdx
    rsi = v4437;

    // 0x18168d870: shr rsi, 0x20
    rsi = t93;

    // 0x18168d874: shr rsi, cl
    rsi = t94;

    // 0x18168d877: xor rsi, rdx
    rsi = t95;

    // 0x18168d87a: mov r13, rsi
    r13 = v4466;

    // 0x18168d887: mov rsi, r10
    rsi = v4419;

    // 0x18168d88a: xor rsi, rdx
    rsi = t96;

    // 0x18168d88d: imul rsi, rdx
    rsi = t97;

    // 0x18168d891: mov rcx, rsi
    rcx = v4486;

    // 0x18168d894: shr rcx, 0x3c
    rcx = t98;

    // 0x18168d898: mov r8, rsi
    r8 = v4486;

    // 0x18168d89b: shr r8, 0x20
    r8 = t99;

    // 0x18168d89f: shr r8, cl
    r8 = t100;

    // 0x18168d8a2: imul r13, rax
    r13 = t101;

    // 0x18168d8a6: xor r8, rsi
    r8 = t102;

    // 0x18168d8a9: imul r8, rdx
    r8 = t103;

    // 0x18168d8ad: xor r8, r13
    r8 = t104;

    // 0x18168d8bc: xor rdx, r8
    rdx = t105;

    // 0x18168d8bf: setne al
    rax = t106;

    // 0x18168d8d3: mov rsi, r10
    rsi = v4419;

    // 0x18168d8da: xor rsi, rax
    rsi = t107;

    // 0x18168d8dd: imul rsi, rax
    rsi = t108;

    // 0x18168d8e1: mov rcx, rsi
    rcx = v4588;

    // 0x18168d8e4: shr rcx, 0x3c
    rcx = t109;

    // 0x18168d8e8: mov r8, rsi
    r8 = v4588;

    // 0x18168d8eb: shr r8, 0x20
    r8 = t110;

    // 0x18168d8ef: shr r8, cl
    r8 = t111;

    // 0x18168d8f2: xor r8, rsi
    r8 = t112;

    // 0x18168d8f5: imul r8, rax
    r8 = t113;

    // 0x18168d8f9: xor r8, r13
    r8 = t114;

    // 0x18168d90c: xor rcx, r8
    rcx = t115;

    // 0x18168d90f: setne al
    rax = t116;

    // 0x18168d91b: or rcx, rdx
    rcx = t117;

    // 0x18168d91e: sete al
    rax = t118;

    // 0x18168d92b: xor r10, rdx
    r10 = t119;

    // 0x18168d92e: imul r10, rdx
    r10 = t120;

    // 0x18168d932: mov rcx, r10
    rcx = v4700;

    // 0x18168d935: shr rcx, 0x3c
    rcx = t121;

    // 0x18168d939: mov r8, r10
    r8 = v4700;

    // 0x18168d93c: shr r8, 0x20
    r8 = t122;

    // 0x18168d940: shr r8, cl
    r8 = t123;

    // 0x18168d943: xor r8, r10
    r8 = t124;

    // 0x18168d946: imul r8, rdx
    r8 = t125;

    // 0x18168d94a: xor r8, r13
    r8 = t126;

    // 0x18168d95c: setne dl
    rdx = t127;

    // 0x18168d96b: sete cl
    rcx = t128;

    // 0x18168d96e: and ecx, eax
    rcx = t129;

    // 0x18168d970: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3384;

    // 0x18168d974: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3539;

    // 0x18168d988: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3601;

    // 0x18168d98c: imul rdx, rcx
    rdx = t130;

    // 0x18168d990: mov rsi, rcx
    rsi = v4782;

    // 0x18168d993: add rax, rdx
    rax = t131;

    // 0x18168d996: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2932;

    // 0x18168d9a1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3111;

    // 0x18168d9bd: mov r15, qword ptr [rbp - 8]
    r15 = v2833;

    // 0x18168d9c4: mov r13, qword ptr [rbp - 0x20]
    r13 = v3572;

    // 0x18168d9c8: mov rcx, r13
    rcx = v4859;

    // 0x18168d9eb: imul rdx, rsi
    rdx = t132;

    // 0x18168d9ef: mov r10, rsi
    r10 = v4817;

    // 0x18168d9f2: add rcx, rdx
    rcx = t133;

    // 0x18168da2d: xor rax, qword ptr [rbp - 0xf8]
    rax = t134;

    // 0x18168da34: and rdx, rax
    rdx = t135;

    // 0x18168da48: mov rdx, r13
    rdx = v4859;

    // 0x18168da6b: imul rsi, r10
    rsi = t136;

    // 0x18168da6f: mov r13, r10
    r13 = v4903;

    // 0x18168da79: add rdx, rsi
    rdx = t137;

    // 0x18168da80: mov rbx, r8
    rbx = v4827;

    // 0x18168da8c: shr rax, cl
    rax = t138;

    // 0x18168dac5: mov r10, r15
    r10 = v4850;

    // 0x18168dac8: mov r8, qword ptr [rbp - 0x20]
    r8 = v3572;

    // 0x18168dae4: add rsi, rcx
    rsi = v5082;

    // 0x18168daeb: sub rax, rcx
    rax = v5153;

    // 0x18168dafb: imul rdx, r13
    rdx = t139;

    // 0x18168daff: add rcx, rdx
    rcx = t140;

    // 0x18168db02: mov eax, r12d
    rax = t141;

    // 0x18168db05: and eax, r14d
    rax = t142;

    // 0x18168db08: add eax, eax
    rax = t143;

    // 0x18168db0a: lea r15d, [r12 + r14]
    r15 = t144;

    // 0x18168db0e: mov r8d, r15d
    r8 = t144;

    // 0x18168db11: sub r15d, eax
    r15 = t145;

    // 0x18168db14: shr r14, 0x1c
    r14 = t146;

    // 0x18168db18: mov r13, r12
    r13 = v4081;

    // 0x18168db1b: shr r13, 0x1c
    r13 = t147;

    // 0x18168db1f: and r13d, r14d
    r13 = t148;

    // 0x18168db26: mov r14, rbx
    r14 = v5056;

    // 0x18168db3f: and r8d, eax
    r8 = t149;

    // 0x18168db42: and r15d, eax
    r15 = t150;

    // 0x18168db4a: mov r10, qword ptr [rbp - 0x90]
    r10 = v4128;

    // 0x18168db51: add r9d, r10d
    r9 = t151;

    // 0x18168db5a: seta dl
    rdx = t152;

    // 0x18168db62: seta sil
    rsi = t153;

    // 0x18168db66: add r9d, edx
    r9 = t154;

    // 0x18168db69: mov eax, r9d
    rax = t154;

    // 0x18168db6c: and eax, edi
    rax = t155;

    // 0x18168db6e: sub r9d, r13d
    r9 = t156;

    // 0x18168db71: sub r9d, esi
    r9 = t157;

    // 0x18168db74: and edi, r9d
    rdi = t158;

    // 0x18168db77: shl r9, 0x1d
    r9 = t159;

    // 0x18168db7b: or r15, r9
    r15 = t160;

    // 0x18168db7e: mov r8, qword ptr [rbp - 0x80]
    r8 = v3867;

    // 0x18168db82: shr r8, 0x39
    r8 = t161;

    // 0x18168db86: mov r9, qword ptr [rbp - 0x88]
    r9 = v3941;

    // 0x18168db8d: shl r9b, 5
    r9 = t162;

    // 0x18168db91: or r8b, r9b
    r8 = t163;

    // 0x18168db94: shr r12, 0x39
    r12 = t164;

    // 0x18168db98: and r12b, r8b
    r12 = t165;

    // 0x18168db9e: seta bl
    rbx = t166;

    // 0x18168dba1: mov r8, r10
    r8 = v5318;

    // 0x18168dba4: add r8d, edx
    r8 = t167;

    // 0x18168dbae: sete r8b
    r8 = t168;

    // 0x18168dbb2: and dl, r8b
    rdx = t169;

    // 0x18168dbb5: or dl, bl
    rdx = t170;

    // 0x18168dbb9: seta al
    rax = t171;

    // 0x18168dbbc: add r13d, esi
    r13 = t172;

    // 0x18168dbbf: neg r13d
    r13 = t173;

    // 0x18168dbc9: sete bl
    rbx = t174;

    // 0x18168dbcc: and sil, bl
    rsi = t175;

    // 0x18168dbcf: or sil, al
    rsi = t176;

    // 0x18168dbd2: add sil, r12b
    rsi = t177;

    // 0x18168dbd5: add r11b, byte ptr [rbp - 0x98]
    r11 = t178;

    // 0x18168dbdc: add r11b, dl
    r11 = t179;

    // 0x18168dbdf: sub r11b, sil
    r11 = t180;

    // 0x18168dbec: and r15, rax
    r15 = t181;

    // 0x18168dbef: movzx eax, r11b
    rax = t182;

    // 0x18168dbf3: shl rax, 0x3a
    rax = t183;

    // 0x18168dbf7: or r15, rax
    r15 = t184;

    // 0x18168dbfa: mov rax, r15
    rax = v5608;

    // 0x18168dc02: and rax, rdx
    rax = t185;

    // 0x18168dc05: shr r15, 0x1f
    r15 = t186;

    // 0x18168dc09: and r15, rdx
    r15 = t187;

    // 0x18168dc0c: mov r9, qword ptr [rbp - 0x10]
    r9 = v3705;

    // 0x18168dc10: imul r9d, eax
    r9 = t188;

    // 0x18168dc14: mov rdx, rax
    rdx = v5619;

    // 0x18168dc17: mov r10, qword ptr [rbp - 0x48]
    r10 = v3739;

    // 0x18168dc1b: imul rax, r10
    rax = t189;

    // 0x18168dc1f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3675;

    // 0x18168dc26: imul rdx, rsi
    rdx = t190;

    // 0x18168dc2a: mov rdi, rdx
    rdi = v5657;

    // 0x18168dc2d: shl rdi, 0x1f
    rdi = t191;

    // 0x18168dc31: add rdi, rax
    rdi = t192;

    // 0x18168dc34: imul esi, r15d
    rsi = t193;

    // 0x18168dc38: mov r8, rsi
    r8 = v5679;

    // 0x18168dc3b: imul r15, r10
    r15 = t194;

    // 0x18168dc3f: mov rsi, r15
    rsi = v5685;

    // 0x18168dc42: shl rsi, 0x1f
    rsi = t195;

    // 0x18168dc46: add rsi, rdi
    rsi = t196;

    // 0x18168dc53: and rdi, rbx
    rdi = t197;

    // 0x18168dc56: and rsi, rbx
    rsi = t198;

    // 0x18168dc59: and r11b, 0x30
    r11 = t199;

    // 0x18168dc5d: shr r11b, 4
    r11 = t200;

    // 0x18168dc61: movzx ebx, r11b
    rbx = t201;

    // 0x18168dc65: imul r10d, ebx
    r10 = t202;

    // 0x18168dc69: shr r15, 0x1f
    r15 = t203;

    // 0x18168dc6d: shr rdx, 0x1f
    rdx = t204;

    // 0x18168dc76: seta bl
    rbx = t205;

    // 0x18168dc7e: seta al
    rax = t206;

    // 0x18168dc81: mov rdi, r10
    rdi = v5741;

    // 0x18168dc84: add edi, r9d
    rdi = t207;

    // 0x18168dc87: add edi, r8d
    rdi = t208;

    // 0x18168dc8a: add r15d, edi
    r15 = t209;

    // 0x18168dc8d: add edx, r15d
    rdx = t210;

    // 0x18168dc90: add ebx, edx
    rbx = t211;

    // 0x18168dc92: add eax, ebx
    rax = t212;

    // 0x18168dc94: sub rsi, rcx
    rsi = t213;

    // 0x18168dca1: add rdx, rsi
    rdx = t214;

    // 0x18168dca4: shl rax, 0x3e
    rax = t215;

    // 0x18168dca8: add rdx, rax
    rdx = t216;

    // 0x18168dcb8: mov r13, r14
    r13 = v5276;

    // 0x18168dcbf: add rax, rdx
    rax = v5884;

    // 0x18168dcd0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3124;

    // 0x18168dcd4: mov r8, rdx
    r8 = v5919;

    // 0x18168dcd7: xor r8, rax
    r8 = v5917;

    // 0x18168dcde: mov rcx, r8
    rcx = v5930;

    // 0x18168dce5: mov rdi, r8
    rdi = v5930;

    // 0x18168dcf9: mov r10, rdx
    r10 = v5919;

    // 0x18168dcfc: mov rsi, rdx
    rsi = v5919;

    // 0x18168dcff: xor r10, r9
    r10 = v5959;

    // 0x18168dd06: mov rcx, r10
    rcx = v5972;

    // 0x18168dd0d: mov rdx, r10
    rdx = v5972;

    // 0x18168dd3f: mov r8, rsi
    r8 = v5963;

    // 0x18168dd42: xor r8, rdi
    r8 = v6040;

    // 0x18168dd49: mov rcx, r8
    rcx = v6051;

    // 0x18168dd50: mov r9, r8
    r9 = v6051;

    // 0x18168dd7b: mov r9, rsi
    r9 = v5963;

    // 0x18168dd7e: xor r9, rdi
    r9 = v6107;

    // 0x18168dd85: mov rcx, r9
    rcx = v6118;

    // 0x18168dd8c: mov r10, r9
    r10 = v6118;

    // 0x18168ddc0: mov r9, rsi
    r9 = v5963;

    // 0x18168ddc3: xor r9, r8
    r9 = v6190;

    // 0x18168ddca: mov rcx, r9
    rcx = v6201;

    // 0x18168ddd1: mov r10, r9
    r10 = v6201;

    // 0x18168de17: sub r9, rax
    r9 = v6304;

    // 0x18168de2f: mov r8, rsi
    r8 = v5963;

    // 0x18168de32: xor r8, rdx
    r8 = v6326;

    // 0x18168de39: mov rcx, r8
    rcx = v6337;

    // 0x18168de40: mov rdi, r8
    rdi = v6337;

    // 0x18168de4a: add r9, rax
    r9 = v6280;

    // 0x18168de5e: mov r8, rsi
    r8 = v5963;

    // 0x18168de61: xor r8, rax
    r8 = v6385;

    // 0x18168de68: mov rcx, r8
    rcx = v6396;

    // 0x18168de6f: mov rdx, r8
    rdx = v6396;

    // 0x18168de9a: mov rdi, rsi
    rdi = v5963;

    // 0x18168de9d: xor rdi, rax
    rdi = v6452;

    // 0x18168dea4: mov rcx, rdi
    rcx = v6463;

    // 0x18168deab: mov r10, rdi
    r10 = v6463;

    // 0x18168decc: mov r14, qword ptr [rbp - 8]
    r14 = v2833;

    // 0x18168ded3: mov rax, qword ptr [rbp - 0x18]
    rax = v2951;

    // 0x18168dee7: sub r10, r9
    r10 = v6543;

    // 0x18168deee: mov r15, r10
    r15 = v6553;

    // 0x18168def4: sete bl
    rbx = t217;

    // 0x18168df01: mov r8, rsi
    r8 = v5963;

    // 0x18168df04: mov r11, rsi
    r11 = v5963;

    // 0x18168df07: xor r8, rdi
    r8 = v6568;

    // 0x18168df0e: mov rcx, r8
    rcx = v6581;

    // 0x18168df15: mov r10, r8
    r10 = v6581;

    // 0x18168df54: mov r8, r11
    r8 = v6572;

    // 0x18168df57: xor r8, rdi
    r8 = v6669;

    // 0x18168df5e: mov rcx, r8
    rcx = v6680;

    // 0x18168df65: mov rax, r8
    rax = v6680;

    // 0x18168df80: mov rcx, rax
    rcx = v6720;

    // 0x18168df83: sub rcx, r9
    rcx = v6738;

    // 0x18168df8a: sub rcx, r15
    rcx = v6740;

    // 0x18168dfa4: mov r8, qword ptr [rbp - 0x78]
    r8 = v4419;

    // 0x18168dfa8: xor r8, rdi
    r8 = t218;

    // 0x18168dfab: imul r8, rdi
    r8 = t219;

    // 0x18168dfaf: mov rcx, r8
    rcx = v6788;

    // 0x18168dfb2: shr rcx, 0x3c
    rcx = t220;

    // 0x18168dfb6: mov rax, r8
    rax = v6788;

    // 0x18168dfb9: shr rax, 0x20
    rax = t221;

    // 0x18168dfbd: shr rax, cl
    rax = t222;

    // 0x18168dfc0: xor rax, r8
    rax = t223;

    // 0x18168dfc3: imul rax, rdi
    rax = t224;

    // 0x18168dfc7: xor rax, qword ptr [rbp - 0x60]
    rax = t225;

    // 0x18168dfcb: mov rbx, rax
    rbx = v6828;

    // 0x18168dfd9: mov rdx, r13
    rdx = v5892;

    // 0x18168dff4: sub r10, r8
    r10 = v6878;

    // 0x18168e002: add r8, r10
    r8 = v6901;

    // 0x18168e005: sub rbx, r8
    rbx = v6835;

    // 0x18168e012: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3624;

    // 0x18168e016: mov r12, rsi
    r12 = v6923;

    // 0x18168e020: mov rcx, r12
    rcx = v6934;

    // 0x18168e027: mov r14, r12
    r14 = v6934;

    // 0x18168e03b: add r8, rbx
    r8 = t226;

    // 0x18168e04f: mov r15, rsi
    r15 = v6923;

    // 0x18168e059: mov rcx, r15
    rcx = v6995;

    // 0x18168e060: mov r12, r15
    r12 = v6995;

    // 0x18168e071: mov rax, qword ptr [rbp - 0xe0]
    rax = v4903;

    // 0x18168e0a4: mov r12, rsi
    r12 = v6923;

    // 0x18168e0ae: mov rcx, r12
    rcx = v7096;

    // 0x18168e0b5: mov r13, r12
    r13 = v7096;

    // 0x18168e0e9: mov rax, rsi
    rax = v6923;

    // 0x18168e0f3: mov rcx, rax
    rcx = v7180;

    // 0x18168e0fa: mov r13, rax
    r13 = v7180;

    // 0x18168e104: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5165;

    // 0x18168e108: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5272;

    // 0x18168e10c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5898;

    // 0x18168e136: mov rdx, rax
    rdx = v7258;

    // 0x18168e14a: mov rcx, rsi
    rcx = v7276;

    // 0x18168e151: mov r15, rsi
    r15 = v7276;

    // 0x18168e167: sub r15, r9
    r15 = v7323;

    // 0x18168e16a: sub r15, qword ptr [rbp - 0x28]
    r15 = v7330;

    // 0x18168e16e: sub r15, r11
    r15 = v7338;

    // 0x18168e171: sub r15, r10
    r15 = v7346;

    // 0x18168e174: sub r15, r8
    r15 = v7354;

    // 0x18168e184: add r9, qword ptr [rbp - 0xe8]
    r9 = v2792;

    // 0x18168e18b: add r9, qword ptr [rbp - 0x30]
    r9 = v7380;

    // 0x18168e18f: add r9, r10
    r9 = v7388;

    // 0x18168e192: add r9, r8
    r9 = v7396;

    // 0x18168e1a6: mov r15, rdx
    r15 = v7305;

    // 0x18168e1a9: add rcx, rax
    rcx = v7414;

    // 0x18168e1ba: mov r12, qword ptr [rbp - 8]
    r12 = v2833;

    // 0x18168e1ce: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3111;

    // 0x18168e1d5: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3027;

    // 0x18168e1dc: sub rdi, rcx
    rdi = t227;

    // 0x18168e1df: mov rax, qword ptr [rbp - 0x10]
    rax = v6262;

    // 0x18168e1e7: add rcx, rax
    rcx = v7468;

    // 0x18168e1ea: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3057;

    // 0x18168e1f1: sub rdx, rcx
    rdx = t228;

    // 0x18168e1f4: add rsi, rdx
    rsi = t229;

    // 0x18168e1fc: add rax, rsi
    rax = v7512;

    // 0x18168e1ff: sub rdi, rax
    rdi = v7472;

    // 0x18168e202: add rsi, rcx
    rsi = v7486;

    // 0x18168e205: mov rax, rsi
    rax = v7532;

    // 0x18168e208: mov r13, qword ptr [rbp - 0x38]
    r13 = v6888;

    // 0x18168e20c: mov r8, r13
    r8 = v7542;

    // 0x18168e20f: mov r11, qword ptr [rbp - 0x40]
    r11 = v6525;

    // 0x18168e213: or r8, r11
    r8 = v7546;

    // 0x18168e216: mov r14, qword ptr [rbp - 0x18]
    r14 = v6651;

    // 0x18168e21a: or r8, r14
    r8 = v7555;

    // 0x18168e22e: mov r9, qword ptr [rbp - 0x78]
    r9 = v4419;

    // 0x18168e232: mov rsi, r9
    rsi = v7577;

    // 0x18168e235: xor rsi, r10
    rsi = t230;

    // 0x18168e238: imul rsi, r10
    rsi = t231;

    // 0x18168e23c: mov rcx, rsi
    rcx = v7588;

    // 0x18168e23f: shr rcx, 0x3c
    rcx = t232;

    // 0x18168e243: mov rdx, rsi
    rdx = v7588;

    // 0x18168e246: shr rdx, 0x20
    rdx = t233;

    // 0x18168e24a: shr rdx, cl
    rdx = t234;

    // 0x18168e251: add rax, rdi
    rax = v7540;

    // 0x18168e254: mov r8, rax
    r8 = v7621;

    // 0x18168e25e: xor rdx, rsi
    rdx = t235;

    // 0x18168e261: imul rdx, r10
    rdx = t236;

    // 0x18168e26f: xor r9, rsi
    r9 = t237;

    // 0x18168e272: imul r9, rsi
    r9 = t238;

    // 0x18168e276: mov rcx, r9
    rcx = v7662;

    // 0x18168e279: shr rcx, 0x3c
    rcx = t239;

    // 0x18168e27d: mov rax, r9
    rax = v7662;

    // 0x18168e280: shr rax, 0x20
    rax = t240;

    // 0x18168e284: shr rax, cl
    rax = t241;

    // 0x18168e287: xor rax, r9
    rax = t242;

    // 0x18168e28a: imul rax, rsi
    rax = t243;

    // 0x18168e28e: xor rax, rdx
    rax = t244;

    // 0x18168e29b: xor rdx, rax
    rdx = t245;

    // 0x18168e2ac: imul rcx, rdx
    rcx = t246;

    // 0x18168e2b0: sub rcx, r8
    rcx = t247;

    // 0x18168e2bd: add rdx, rcx
    rdx = t248;

    // 0x18168e2c0: mov r8, rdx
    r8 = v7745;

    // 0x18168e2cd: xor rcx, rax
    rcx = t249;

    // 0x18168e2de: imul rax, rcx
    rax = t250;

    // 0x18168e2e2: sub rax, qword ptr [rbp - 0x110]
    rax = t251;

    // 0x18168e2f3: add rbx, rax
    rbx = t252;

    // 0x18168e300: mov rax, r12
    rax = v7449;

    // 0x18168e33c: mov rdi, rcx
    rdi = v7863;

    // 0x18168e34b: mov rax, qword ptr [rbp - 0xd8]
    rax = v2902;

    // 0x18168e352: or rcx, rax
    rcx = v7894;

    // 0x18168e35d: or rax, r15
    rax = v7894;

    // 0x18168e360: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4553;

    // 0x18168e367: or rcx, rax
    rcx = t253;

    // 0x18168e36a: mov rax, qword ptr [rbp - 0xb8]
    rax = v4662;

    // 0x18168e371: or rax, qword ptr [rbp - 0xb0]
    rax = t254;

    // 0x18168e378: or rax, rcx
    rax = t255;

    // 0x18168e37b: mov rcx, rax
    rcx = v7950;

    // 0x18168e388: imul rax, rcx
    rax = t256;

    // 0x18168e396: add rcx, rax
    rcx = t257;

    // 0x18168e399: mov r9, rcx
    r9 = v7967;

    // 0x18168e3a6: mov rdx, r14
    rdx = v7555;

    // 0x18168e3ad: add rax, qword ptr [rbp - 0xe8]
    rax = v2792;

    // 0x18168e3cc: sub rax, rcx
    rax = v7985;

    // 0x18168e3dc: add r10, qword ptr [rbp - 0x60]
    r10 = t258;

    // 0x18168e3e0: mov rax, qword ptr [rbp - 0x20]
    rax = v6286;

    // 0x18168e3e4: mov rcx, rax
    rcx = v8044;

    // 0x18168e3e7: or rcx, r11
    rcx = v7546;

    // 0x18168e3ea: or rcx, r13
    rcx = v7542;

    // 0x18168e3ed: mov r14, qword ptr [rbp - 0x10]
    r14 = v6262;

    // 0x18168e3f1: or rcx, r14
    rcx = v8062;

    // 0x18168e3fc: or r14, rax
    r14 = v8044;

    // 0x18168e41b: mov rax, qword ptr [rbp - 0x70]
    rax = v3124;

    // 0x18168e432: or rcx, r11
    rcx = v8133;

    // 0x18168e43f: add rsi, r14
    rsi = v8147;

    // 0x18168e44a: or rcx, r13
    rcx = v8140;

    // 0x18168e461: mov rdi, rax
    rdi = v8181;

    // 0x18168e464: mov rax, qword ptr [rbp - 0x100]
    rax = v3085;

    // 0x18168e472: mov r11, rdi
    r11 = v8212;

    // 0x18168e47c: sub r14, rsi
    r14 = v8108;

    // 0x18168e489: add rsi, r14
    rsi = v8237;

    // 0x18168e494: sub r14, rsi
    r14 = v8229;

    // 0x18168e4a1: add rdx, r14
    rdx = v8270;

    // 0x18168e4a8: mov rsi, rdx
    rsi = v8280;

    // 0x18168e4b2: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7037;

    // 0x18168e4c4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3040;

    // 0x18168e4eb: add r9, r8
    r9 = v8328;

    // 0x18168e50b: sub rdx, r11
    rdx = v8361;

    // 0x18168e51a: sub r14, rsi
    r14 = v8262;

    // 0x18168e527: add rax, r14
    rax = v8400;

    // 0x18168e532: or rdi, r15
    rdi = v7426;

    // 0x18168e535: mov rax, qword ptr [rbp - 8]
    rax = v7896;

    // 0x18168e539: or rax, rdi
    rax = v8432;

    // 0x18168e54a: imul rsi, rax
    rsi = v8452;

    // 0x18168e55b: mov r15, qword ptr [rbp - 0x120]
    r15 = v2673;

    // 0x18168e562: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7428;

    // 0x18168e569: mov rbx, qword ptr [rbp - 0x140]
    rbx = v2805;

    // 0x18168e570: imul rax, rbx
    rax = v8483;

    // 0x18168e589: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3098;

    // 0x18168e590: xor rax, r10
    rax = t259;

    // 0x18168e593: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2818;

    // 0x18168e59a: sub rsi, rax
    rsi = t260;

    // 0x18168e59d: mov r11, qword ptr [rbp - 0x18]
    r11 = v6651;

    // 0x18168e5a1: or rcx, r11
    rcx = v8172;

    // 0x18168e5a4: or rcx, rdi
    rcx = v8531;

    // 0x18168e5a7: imul rcx, rsi
    rcx = v8521;

    // 0x18168e5ab: add rcx, rax
    rcx = t261;

    // 0x18168e5b2: mov rsi, rbx
    rsi = v8483;

    // 0x18168e5b5: xor rsi, r10
    rsi = t262;

    // 0x18168e5b8: mov rbx, qword ptr [rbp - 0x130]
    rbx = v2989;

    // 0x18168e5bf: sub rbx, rsi
    rbx = t263;

    // 0x18168e5c2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8062;

    // 0x18168e5ca: mov rax, qword ptr [rbp - 0x48]
    rax = v7823;

    // 0x18168e5ce: sub rax, rsi
    rax = t264;

    // 0x18168e5d1: mov r10, rsi
    r10 = v8570;

    // 0x18168e5d4: sub rax, rcx
    rax = v8595;

    // 0x18168e5d7: mov rsi, rax
    rsi = v8605;

    // 0x18168e5e4: add rax, rsi
    rax = t265;

    // 0x18168e5ec: sub rbx, rcx
    rbx = v8579;

    // 0x18168e5ef: add rcx, r10
    rcx = v8603;

    // 0x18168e5f2: add rcx, rax
    rcx = v8637;

    // 0x18168e5f5: sub rbx, rax
    rbx = v8629;

    // 0x18168e5f8: mov rax, qword ptr [rbp - 0x60]
    rax = v8064;

    // 0x18168e5fc: or rax, r11
    rax = v8529;

    // 0x18168e5ff: or rax, rdi
    rax = v8425;

    // 0x18168e602: mov r11, rax
    r11 = v8670;

    // 0x18168e605: or rdi, qword ptr [rbp - 0xd0]
    rdi = v7557;

    // 0x18168e610: add rdi, rcx
    rdi = v8645;

    // 0x18168e617: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7621;

    // 0x18168e61e: mov rax, qword ptr [rbp - 0x78]
    rax = v7711;

    // 0x18168e622: sub rax, rcx
    rax = t266;

    // 0x18168e625: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8299;

    // 0x18168e62c: sub rax, rbx
    rax = v8713;

    // 0x18168e62f: mov rdi, rax
    rdi = v8723;

    // 0x18168e63c: add rax, rdi
    rax = t267;

    // 0x18168e63f: add rbx, rcx
    rbx = v8709;

    // 0x18168e642: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7426;

    // 0x18168e64a: add rbx, rax
    rbx = v8743;

    // 0x18168e662: add rax, qword ptr [rbp - 0x108]
    rax = v3040;

    // 0x18168e669: add rax, r9
    rax = v8340;

    // 0x18168e66c: sub r8, r9
    r8 = v8328;

    // 0x18168e673: add r8, rax
    r8 = v8790;

    // 0x18168e67d: mov rax, qword ptr [rbp - 0x110]
    rax = v3059;

    // 0x18168e684: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7757;

    // 0x18168e688: sub rcx, rax
    rcx = t268;

    // 0x18168e68b: mov r8, qword ptr [rbp - 0x90]
    r8 = v8344;

    // 0x18168e692: add rax, r8
    rax = v8829;

    // 0x18168e695: sub rcx, r8
    rcx = v8833;

    // 0x18168e698: mov r8, rcx
    r8 = v8851;

    // 0x18168e6a5: add rcx, r8
    rcx = t269;

    // 0x18168e6ac: add rcx, rax
    rcx = v8843;

    // 0x18168e6b6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3072;

    // 0x18168e6bd: mov r9, qword ptr [rbp - 0x50]
    r9 = v7843;

    // 0x18168e6c1: sub rcx, r9
    rcx = t270;

    // 0x18168e6ce: add rax, rcx
    rax = t271;

    // 0x18168e6de: mov rsi, qword ptr [rbp - 8]
    rsi = v8434;

    // 0x18168e6e2: imul rax, rsi
    rax = v8908;

    // 0x18168e6e6: add rcx, rax
    rcx = t272;

    // 0x18168e6f0: add rdx, qword ptr [rbp - 0x98]
    rdx = v8212;

    // 0x18168e6f7: mov rax, qword ptr [rbp - 0x100]
    rax = v3085;

    // 0x18168e6fe: add rax, rdx
    rax = v8959;

    // 0x18168e708: add rdx, rax
    rdx = v8961;

    // 0x18168e712: mov rax, qword ptr [rbp - 0xf8]
    rax = v3098;

    // 0x18168e719: sub rax, r10
    rax = t273;

    // 0x18168e71c: mov rcx, r11
    rcx = v8677;

    // 0x18168e723: add rcx, r10
    rcx = v8603;

    // 0x18168e72d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3111;

    // 0x18168e734: sub rcx, qword ptr [rbp - 0x30]
    rcx = t274;

    // 0x18168e742: add rax, rcx
    rax = t275;

    // 0x18168e745: imul rax, rsi
    rax = v9047;

    // 0x18168e749: add rax, qword ptr [rbp - 0xb0]
    rax = t276;

    // 0x18168e757: mov rax, qword ptr [rbp - 0xc0]
    rax = v8114;

    // 0x18168e76f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6651;

    // 0x18168e777: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8003;

    // 0x18168e77e: add rdx, rax
    rdx = v9095;

    // 0x18168e78b: add rax, rdx
    rax = v9109;

    // 0x18168e78e: add rax, qword ptr [rbp - 0x38]
    rax = v9111;

    // 0x18168e7a3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2792;

    // 0x18168e7c2: add rcx, rax
    rcx = v9162;

    // 0x18168e7e0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8410;

    // 0x18168e7e4: sub r14, rcx
    r14 = v8392;

    // 0x18168e7f1: add rax, r14
    rax = v9214;

    // 0x18168e7f8: add r12, qword ptr [rbp - 0x128]
    r12 = v2831;

    // 0x18168e7ff: add r12, qword ptr [rbp - 0x70]
    r12 = v9228;

    // 0x18168e803: add r12, qword ptr [rbp - 0x10]
    r12 = v9236;

    // 0x18168e807: add r12, qword ptr [rbp - 0xb8]
    r12 = v9244;

    // 0x18168e80e: add r12, rcx
    r12 = v9252;

    // 0x18168e811: add r12, rax
    r12 = v9260;

    // 0x18168e825: mov r12, r15
    r12 = v8468;

    // 0x18168e82f: pop rbp
    rbp = v2057;

    // 0x1803a3616: mov rsp, r12
    rsp = v9294;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8485;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8549;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8690;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8757;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8810;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8875;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8932;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8981;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9016;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9059;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9078;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v9336;

    // 0x180198970: mov r8, rcx
    r8 = v9336;

    // 0x180198973: imul r8, rax
    r8 = t277;

    // 0x180198977: mov r14, r8
    r14 = v9474;

    // 0x18019897a: shr r14, 0x20
    r14 = t278;

    // 0x18019897e: mov rcx, r8
    rcx = v9474;

    // 0x180198981: shr rcx, 0x3c
    rcx = t279;

    // 0x180198985: shr r14, cl
    r14 = t280;

    // 0x180198988: mov rsi, rdx
    rsi = v9338;

    // 0x18019898b: xor r14, r8
    r14 = t281;

    // 0x18019898e: imul r14, rax
    r14 = t282;

    // 0x180198992: xor r14, rdi
    r14 = t283;

    // 0x18019899f: imul rax, r14
    rax = t284;

    // 0x1801989aa: neg rax
    rax = t285;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t286;

    // 0x1801989c6: neg rax
    rax = t287;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t288;

    // 0x1801989e2: neg rax
    rax = t289;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t290;

    // 0x180198a01: xor r8, rdi
    r8 = t291;

    // 0x180198a04: xor r8, rax
    r8 = t292;

    // 0x180198a11: imul rax, r14
    rax = t293;

    // 0x180198a1c: sub r9, rax
    r9 = t294;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee7f = t302;
    *(uint8_t*)0x7fff001fee7e = t303;
    *(uint8_t*)0x7fff001fee7d = t304;
    *(uint8_t*)0x7fff001fee7c = t305;
    *(uint8_t*)0x7fff001fee7b = t306;
    *(uint8_t*)0x7fff001fee7a = t307;
    *(uint8_t*)0x7fff001fee79 = t308;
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
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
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
    *(uint8_t*)0x7fff001feebf = t316;
    *(uint8_t*)0x7fff001feebe = t317;
    *(uint8_t*)0x7fff001feebd = t318;
    *(uint8_t*)0x7fff001feebc = t319;
    *(uint8_t*)0x7fff001feebb = t320;
    *(uint8_t*)0x7fff001feeba = t321;
    *(uint8_t*)0x7fff001feeb9 = t322;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t323;
    *(uint8_t*)0x7fff001feec6 = t324;
    *(uint8_t*)0x7fff001feec5 = t325;
    *(uint8_t*)0x7fff001feec4 = t326;
    *(uint8_t*)0x7fff001feec3 = t327;
    *(uint8_t*)0x7fff001feec2 = t328;
    *(uint8_t*)0x7fff001feec1 = t329;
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
    *(uint8_t*)0x7fff001feee7 = t330;
    *(uint8_t*)0x7fff001feee6 = t331;
    *(uint8_t*)0x7fff001feee5 = t332;
    *(uint8_t*)0x7fff001feee4 = t333;
    *(uint8_t*)0x7fff001feee3 = t334;
    *(uint8_t*)0x7fff001feee2 = t335;
    *(uint8_t*)0x7fff001feee1 = t336;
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
    *(uint8_t*)0x7fff001feeff = t337;
    *(uint8_t*)0x7fff001feefe = t338;
    *(uint8_t*)0x7fff001feefd = t339;
    *(uint8_t*)0x7fff001feefc = t340;
    *(uint8_t*)0x7fff001feefb = t341;
    *(uint8_t*)0x7fff001feefa = t342;
    *(uint8_t*)0x7fff001feef9 = t343;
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
    *(uint8_t*)0x7fff001fef0f = t344;
    *(uint8_t*)0x7fff001fef0e = t345;
    *(uint8_t*)0x7fff001fef0d = t346;
    *(uint8_t*)0x7fff001fef0c = t347;
    *(uint8_t*)0x7fff001fef0b = t348;
    *(uint8_t*)0x7fff001fef0a = t349;
    *(uint8_t*)0x7fff001fef09 = t350;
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
    *(uint8_t*)0x7fff001fef37 = t351;
    *(uint8_t*)0x7fff001fef36 = t352;
    *(uint8_t*)0x7fff001fef35 = t353;
    *(uint8_t*)0x7fff001fef34 = t354;
    *(uint8_t*)0x7fff001fef33 = t355;
    *(uint8_t*)0x7fff001fef32 = t356;
    *(uint8_t*)0x7fff001fef31 = t357;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef7f = t365;
    *(uint8_t*)0x7fff001fef7e = t366;
    *(uint8_t*)0x7fff001fef7d = t367;
    *(uint8_t*)0x7fff001fef7c = t368;
    *(uint8_t*)0x7fff001fef7b = t369;
    *(uint8_t*)0x7fff001fef7a = t370;
    *(uint8_t*)0x7fff001fef79 = t371;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t372;
    *(uint8_t*)0x7fff001fefbe = t373;
    *(uint8_t*)0x7fff001fefbd = t374;
    *(uint8_t*)0x7fff001fefbc = t375;
    *(uint8_t*)0x7fff001fefbb = t376;
    *(uint8_t*)0x7fff001fefba = t377;
    *(uint8_t*)0x7fff001fefb9 = t378;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c4b4d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180cfb9f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180cfba03: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18168d331: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18168d340: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xad;
    *(uint8_t*)0x7fff001fed4e = 0xbb;
    *(uint8_t*)0x7fff001fed4d = 0xb6;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x82;
    *(uint8_t*)0x7fff001fed4a = 0x72;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x18168d34c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t379;
    *(uint8_t*)0x7fff001fecf6 = t380;
    *(uint8_t*)0x7fff001fecf5 = t381;
    *(uint8_t*)0x7fff001fecf4 = t382;
    *(uint8_t*)0x7fff001fecf3 = t383;
    *(uint8_t*)0x7fff001fecf2 = t384;
    *(uint8_t*)0x7fff001fecf1 = t385;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x18168d358: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t386;
    *(uint8_t*)0x7fff001fecee = t387;
    *(uint8_t*)0x7fff001feced = t388;
    *(uint8_t*)0x7fff001fecec = t389;
    *(uint8_t*)0x7fff001feceb = t390;
    *(uint8_t*)0x7fff001fecea = t391;
    *(uint8_t*)0x7fff001fece9 = t392;
    *(uint64_t*)0x7fff001fece8 = v2818;

    // 0x18168d37c: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v2831;

    // 0x18168d3a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc45b0fe6aa0c7f65;

    // 0x18168d3b0: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v2902;

    // 0x18168d3c4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc45b0fe6aa0c7f66;

    // 0x18168d3d7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf6ed37cf03e8968c;

    // 0x18168d3de: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2951;

    // 0x18168d3ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf6ed37cf03e8968b;

    // 0x18168d401: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t393;
    *(uint8_t*)0x7fff001fed06 = t394;
    *(uint8_t*)0x7fff001fed05 = t395;
    *(uint8_t*)0x7fff001fed04 = t396;
    *(uint8_t*)0x7fff001fed03 = t397;
    *(uint8_t*)0x7fff001fed02 = t398;
    *(uint8_t*)0x7fff001fed01 = t399;
    *(uint64_t*)0x7fff001fed00 = v2989;

    // 0x18168d422: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t400;
    *(uint8_t*)0x7fff001fed66 = t401;
    *(uint8_t*)0x7fff001fed65 = t402;
    *(uint8_t*)0x7fff001fed64 = t403;
    *(uint8_t*)0x7fff001fed63 = t404;
    *(uint8_t*)0x7fff001fed62 = t405;
    *(uint8_t*)0x7fff001fed61 = t406;
    *(uint64_t*)0x7fff001fed60 = v3027;

    // 0x18168d431: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3040;

    // 0x18168d458: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t407;
    *(uint8_t*)0x7fff001fed26 = t408;
    *(uint8_t*)0x7fff001fed25 = t409;
    *(uint8_t*)0x7fff001fed24 = t410;
    *(uint8_t*)0x7fff001fed23 = t411;
    *(uint8_t*)0x7fff001fed22 = t412;
    *(uint8_t*)0x7fff001fed21 = t413;
    *(uint64_t*)0x7fff001fed20 = v3059;

    // 0x18168d467: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t414;
    *(uint8_t*)0x7fff001fecfe = t415;
    *(uint8_t*)0x7fff001fecfd = t416;
    *(uint8_t*)0x7fff001fecfc = t417;
    *(uint8_t*)0x7fff001fecfb = t418;
    *(uint8_t*)0x7fff001fecfa = t419;
    *(uint8_t*)0x7fff001fecf9 = t420;
    *(uint64_t*)0x7fff001fecf8 = v3072;

    // 0x18168d476: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3085;

    // 0x18168d485: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t421;
    *(uint8_t*)0x7fff001fed3e = t422;
    *(uint8_t*)0x7fff001fed3d = t423;
    *(uint8_t*)0x7fff001fed3c = t424;
    *(uint8_t*)0x7fff001fed3b = t425;
    *(uint8_t*)0x7fff001fed3a = t426;
    *(uint8_t*)0x7fff001fed39 = t427;
    *(uint64_t*)0x7fff001fed38 = v3098;

    // 0x18168d494: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t428;
    *(uint8_t*)0x7fff001fed46 = t429;
    *(uint8_t*)0x7fff001fed45 = t430;
    *(uint8_t*)0x7fff001fed44 = t431;
    *(uint8_t*)0x7fff001fed43 = t432;
    *(uint8_t*)0x7fff001fed42 = t433;
    *(uint8_t*)0x7fff001fed41 = t434;
    *(uint64_t*)0x7fff001fed40 = v3111;

    // 0x18168d4a3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3124;

    // 0x18168d4b1: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fed18 = 0x9078;

    // 0x18168d4d9: mov qword ptr [rcx + r10], rdx
    *(uint64_t*)0x7fff001fed18 = v3155;

    // 0x18168d518: mov qword ptr [rdx + r10], rsi
    *(uint64_t*)0x7fff001fed18 = v3226;

    // 0x18168d557: mov qword ptr [rdx + r10], rsi
    *(uint64_t*)0x7fff001fed18 = v3287;

    // 0x18168d596: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fed18 = v3348;

    // 0x18168d59a: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v3057;

    // 0x18168d5ba: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3384;

    // 0x18168d5f4: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2932;

    // 0x18168d5fb: mov qword ptr [rdx + r10], rax
    *(uint64_t*)0x7fff001fed18 = v3463;

    // 0x18168d60f: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3500;

    // 0x18168d630: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3539;

    // 0x18168d637: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2833;

    // 0x18168d645: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3572;

    // 0x18168d659: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3601;

    // 0x18168d676: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3624;

    // 0x18168d694: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t435;
    *(uint8_t*)0x7fff001fed8e = t436;
    *(uint8_t*)0x7fff001fed8d = t437;
    *(uint8_t*)0x7fff001fed8c = t438;
    *(uint8_t*)0x7fff001fed8b = t439;
    *(uint8_t*)0x7fff001fed8a = t440;
    *(uint8_t*)0x7fff001fed89 = t441;
    *(uint64_t*)0x7fff001fed88 = v3675;

    // 0x18168d6a9: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v3705;

    // 0x18168d6d9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t449;
    *(uint8_t*)0x7fff001fedee = t450;
    *(uint8_t*)0x7fff001feded = t451;
    *(uint8_t*)0x7fff001fedec = t452;
    *(uint8_t*)0x7fff001fedeb = t453;
    *(uint8_t*)0x7fff001fedea = t454;
    *(uint8_t*)0x7fff001fede9 = t455;
    *(uint64_t*)0x7fff001fede8 = v3739;

    // 0x18168d713: mov edx, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x18168d716: neg edx
    *(bytes<0>*)<sym> = t457;

    // 0x18168d71e: and edx, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x18168d728: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x18168d731: cmp r8, r9
    *(bytes<0>*)<sym> = t459;

    // 0x18168d737: cmp rdi, r9
    *(bytes<0>*)<sym> = t460;

    // 0x18168d73d: lea eax, [rbx*4]
    *(bytes<0>*)<sym> = t461;

    // 0x18168d749: lea r8d, [rcx - 1]
    *(bytes<0>*)<sym> = t462;

    // 0x18168d751: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = t463;

    // 0x18168d758: cmp r8b, cl
    *(bytes<0>*)<sym> = t464;

    // 0x18168d76e: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t465;
    *(uint8_t*)0x7fff001fedae = t466;
    *(uint8_t*)0x7fff001fedad = t467;
    *(uint8_t*)0x7fff001fedac = t468;
    *(uint8_t*)0x7fff001fedab = t469;
    *(uint8_t*)0x7fff001fedaa = t470;
    *(uint8_t*)0x7fff001feda9 = t471;
    *(uint64_t*)0x7fff001feda8 = v3941;

    // 0x18168d77c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t472;
    *(uint8_t*)0x7fff001fedb6 = t473;
    *(uint8_t*)0x7fff001fedb5 = t474;
    *(uint8_t*)0x7fff001fedb4 = t475;
    *(uint8_t*)0x7fff001fedb3 = t476;
    *(uint8_t*)0x7fff001fedb2 = t477;
    *(uint8_t*)0x7fff001fedb1 = t478;
    *(uint64_t*)0x7fff001fedb0 = v3867;

    // 0x18168d783: mov ecx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x18168d788: mov eax, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x18168d78b: and eax, r15d
    *(bytes<0>*)<sym> = t481;

    // 0x18168d78e: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint32_t*)0x7fff001fedf8 = v4091;

    // 0x18168d791: mov r10d, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x18168d794: sub r10d, r14d
    *(bytes<0>*)<sym> = t485;

    // 0x18168d797: and r10d, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x18168d7a1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t487;
    *(uint8_t*)0x7fff001feda6 = t488;
    *(uint8_t*)0x7fff001feda5 = t489;
    *(uint8_t*)0x7fff001feda4 = t490;
    *(uint8_t*)0x7fff001feda3 = t491;
    *(uint8_t*)0x7fff001feda2 = t492;
    *(uint8_t*)0x7fff001feda1 = t493;
    *(uint64_t*)0x7fff001feda0 = v4128;

    // 0x18168d7aa: test edx, edx
    *(bytes<0>*)<sym> = v3888;

    // 0x18168d7af: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t494;

    // 0x18168d7b6: neg r8d
    *(bytes<0>*)<sym> = t495;

    // 0x18168d7b9: and r8d, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x18168d7c3: mov eax, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x18168d7c6: and eax, r15d
    *(bytes<0>*)<sym> = t498;

    // 0x18168d7c9: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t499;
    *(uint8_t*)0x7fff001fedf2 = t500;
    *(uint8_t*)0x7fff001fedf1 = t501;
    *(uint32_t*)0x7fff001fedf0 = v4196;

    // 0x18168d7cf: cmp edx, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x18168d7d6: lea esi, [r9 + r13]
    *(bytes<0>*)<sym> = t503;

    // 0x18168d7dc: sub eax, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x18168d7e8: and edx, r15d
    *(bytes<0>*)<sym> = t505;

    // 0x18168d7eb: test r8d, r8d
    *(bytes<0>*)<sym> = v4176;

    // 0x18168d801: mov eax, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x18168d813: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t507;
    *(uint8_t*)0x7fff001fed9e = t508;
    *(uint8_t*)0x7fff001fed9d = t509;
    *(uint8_t*)0x7fff001fed9c = t510;
    *(uint8_t*)0x7fff001fed9b = t511;
    *(uint8_t*)0x7fff001fed9a = t512;
    *(uint8_t*)0x7fff001fed99 = t513;
    *(uint64_t*)0x7fff001fed98 = v4319;

    // 0x18168d81a: cmp r8d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x18168d820: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t515;

    // 0x18168d82c: mov esi, edi
    *(bytes<0>*)<sym> = t516;

    // 0x18168d83a: movzx eax, sil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x18168d8c2: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4553;

    // 0x18168d8d6: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t519;
    *(uint8_t*)0x7fff001fedbe = t520;
    *(uint8_t*)0x7fff001fedbd = t521;
    *(uint8_t*)0x7fff001fedbc = t522;
    *(uint8_t*)0x7fff001fedbb = t523;
    *(uint8_t*)0x7fff001fedba = t524;
    *(uint8_t*)0x7fff001fedb9 = t525;
    *(uint64_t*)0x7fff001fedb8 = v4419;

    // 0x18168d8fc: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t526;
    *(uint8_t*)0x7fff001fedd6 = t527;
    *(uint8_t*)0x7fff001fedd5 = t528;
    *(uint8_t*)0x7fff001fedd4 = t529;
    *(uint8_t*)0x7fff001fedd3 = t530;
    *(uint8_t*)0x7fff001fedd2 = t531;
    *(uint8_t*)0x7fff001fedd1 = t532;
    *(uint64_t*)0x7fff001fedd0 = v4515;

    // 0x18168d912: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4662;

    // 0x18168d959: cmp r8, rcx
    *(bytes<0>*)<sym> = t533;

    // 0x18168d95f: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4764;

    // 0x18168d96e: and ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x18168d9af: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed1f = t535;
    *(uint8_t*)0x7fff001fed1e = t536;
    *(uint8_t*)0x7fff001fed1d = t537;
    *(uint8_t*)0x7fff001fed1c = t538;
    *(uint8_t*)0x7fff001fed1b = t539;
    *(uint8_t*)0x7fff001fed1a = t540;
    *(uint8_t*)0x7fff001fed19 = t541;
    *(uint64_t*)0x7fff001fed18 = v4833;

    // 0x18168da37: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fed1f = t542;
    *(uint8_t*)0x7fff001fed1e = t543;
    *(uint8_t*)0x7fff001fed1d = t544;
    *(uint8_t*)0x7fff001fed1c = t545;
    *(uint8_t*)0x7fff001fed1b = t546;
    *(uint8_t*)0x7fff001fed1a = t547;
    *(uint8_t*)0x7fff001fed19 = t548;
    *(uint64_t*)0x7fff001fed18 = v4962;

    // 0x18168da72: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t549;
    *(uint8_t*)0x7fff001fed56 = t550;
    *(uint8_t*)0x7fff001fed55 = t551;
    *(uint8_t*)0x7fff001fed54 = t552;
    *(uint8_t*)0x7fff001fed53 = t553;
    *(uint8_t*)0x7fff001fed52 = t554;
    *(uint8_t*)0x7fff001fed51 = t555;
    *(uint64_t*)0x7fff001fed50 = v4903;

    // 0x18168da96: mov qword ptr [rdx + rsi], rax
    *(uint8_t*)0x7fff001fed1f = t556;
    *(uint8_t*)0x7fff001fed1e = t557;
    *(uint8_t*)0x7fff001fed1d = t558;
    *(uint8_t*)0x7fff001fed1c = t559;
    *(uint8_t*)0x7fff001fed1b = t560;
    *(uint8_t*)0x7fff001fed1a = t561;
    *(uint8_t*)0x7fff001fed19 = t562;
    *(uint64_t*)0x7fff001fed18 = v5075;

    // 0x18168dae7: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5165;

    // 0x18168db02: mov eax, r12d
    *(bytes<0>*)<sym> = t480;

    // 0x18168db05: and eax, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18168db08: add eax, eax
    *(bytes<0>*)<sym> = t564;

    // 0x18168db0a: lea r15d, [r12 + r14]
    *(bytes<0>*)<sym> = t565;

    // 0x18168db11: sub r15d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x18168db1f: and r13d, r14d
    *(bytes<0>*)<sym> = t567;

    // 0x18168db29: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5272;

    // 0x18168db3f: and r8d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x18168db42: and r15d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x18168db51: add r9d, r10d
    *(bytes<0>*)<sym> = t570;

    // 0x18168db56: cmp dword ptr [rbp - 0x38], r8d
    *(bytes<0>*)<sym> = t571;

    // 0x18168db5f: cmp r15d, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x18168db66: add r9d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x18168db6c: and eax, edi
    *(bytes<0>*)<sym> = t574;

    // 0x18168db6e: sub r9d, r13d
    *(bytes<0>*)<sym> = t575;

    // 0x18168db71: sub r9d, esi
    *(bytes<0>*)<sym> = t576;

    // 0x18168db74: and edi, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x18168db9b: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = t578;

    // 0x18168dba4: add r8d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x18168dba7: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t580;

    // 0x18168dbb7: cmp edi, eax
    *(bytes<0>*)<sym> = t581;

    // 0x18168dbbc: add r13d, esi
    *(bytes<0>*)<sym> = t582;

    // 0x18168dbbf: neg r13d
    *(bytes<0>*)<sym> = t583;

    // 0x18168dbc2: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t584;

    // 0x18168dbef: movzx eax, r11b
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x18168dc10: imul r9d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x18168dc34: imul esi, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x18168dc61: movzx ebx, r11b
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x18168dc65: imul r10d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x18168dc73: cmp rax, rdi
    *(bytes<0>*)<sym> = t592;

    // 0x18168dc7b: cmp rdi, rsi
    *(bytes<0>*)<sym> = t593;

    // 0x18168dc84: add edi, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x18168dc87: add edi, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x18168dc8a: add r15d, edi
    *(bytes<0>*)<sym> = t596;

    // 0x18168dc8d: add edx, r15d
    *(bytes<0>*)<sym> = t597;

    // 0x18168dc90: add ebx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x18168dc92: add eax, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x18168dcc2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5898;

    // 0x18168ddef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbaeed89850dff317;

    // 0x18168ddfc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6262;

    // 0x18168de09: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6286;

    // 0x18168ded9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6525;

    // 0x18168df35: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd35a4465ffe0ea8e;

    // 0x18168df46: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6651;

    // 0x18168df79: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x59;
    *(uint8_t*)0x7fff001fed8e = 0x36;
    *(uint8_t*)0x7fff001fed8d = 0xb6;
    *(uint8_t*)0x7fff001fed8c = 0x3;
    *(uint8_t*)0x7fff001fed8b = 0x88;
    *(uint8_t*)0x7fff001fed8a = 0xd1;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v6720;

    // 0x18168df86: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6557;

    // 0x18168dfce: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t600;
    *(uint8_t*)0x7fff001fedd6 = t601;
    *(uint8_t*)0x7fff001fedd5 = t602;
    *(uint8_t*)0x7fff001fedd4 = t603;
    *(uint8_t*)0x7fff001fedd3 = t604;
    *(uint8_t*)0x7fff001fedd2 = t605;
    *(uint8_t*)0x7fff001fedd1 = t606;
    *(uint64_t*)0x7fff001fedd0 = v6828;

    // 0x18168dfe2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6863;

    // 0x18168dffa: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6888;

    // 0x18168e07a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7037;

    // 0x18168e094: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd81c787a6c2730e6;

    // 0x18168e0d8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb1c906c8ca397cdd;

    // 0x18168e110: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fed1f = 0x18;
    *(uint8_t*)0x7fff001fed1e = 0xf5;
    *(uint8_t*)0x7fff001fed1d = 0xe4;
    *(uint8_t*)0x7fff001fed1c = 0x47;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x90;
    *(uint64_t*)0x7fff001fed18 = v7213;

    // 0x18168e128: cmp r13, rax
    *(bytes<0>*)<sym> = 0x34606913345dc865;

    // 0x18168e1ac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x78;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0xa;
    *(uint8_t*)0x7fff001fedcc = 0x9b;
    *(uint8_t*)0x7fff001fedcb = 0x13;
    *(uint8_t*)0x7fff001fedca = 0x7;
    *(uint8_t*)0x7fff001fedc9 = 0xf;
    *(uint64_t*)0x7fff001fedc8 = v7428;

    // 0x18168e21d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7557;

    // 0x18168e257: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t607;
    *(uint8_t*)0x7fff001fed6e = t608;
    *(uint8_t*)0x7fff001fed6d = t609;
    *(uint8_t*)0x7fff001fed6c = t610;
    *(uint8_t*)0x7fff001fed6b = t611;
    *(uint8_t*)0x7fff001fed6a = t612;
    *(uint8_t*)0x7fff001fed69 = t613;
    *(uint64_t*)0x7fff001fed68 = v7621;

    // 0x18168e29e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t614;
    *(uint8_t*)0x7fff001fedbe = t615;
    *(uint8_t*)0x7fff001fedbd = t616;
    *(uint8_t*)0x7fff001fedbc = t617;
    *(uint8_t*)0x7fff001fedbb = t618;
    *(uint8_t*)0x7fff001fedba = t619;
    *(uint8_t*)0x7fff001fedb9 = t620;
    *(uint64_t*)0x7fff001fedb8 = v7711;

    // 0x18168e2d0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t621;
    *(uint8_t*)0x7fff001fedde = t622;
    *(uint8_t*)0x7fff001feddd = t623;
    *(uint8_t*)0x7fff001feddc = t624;
    *(uint8_t*)0x7fff001feddb = t625;
    *(uint8_t*)0x7fff001fedda = t626;
    *(uint8_t*)0x7fff001fedd9 = t627;
    *(uint64_t*)0x7fff001fedd8 = v7757;

    // 0x18168e306: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x50;
    *(uint8_t*)0x7fff001fed96 = 0xcc;
    *(uint8_t*)0x7fff001fed95 = 0x32;
    *(uint8_t*)0x7fff001fed94 = 0x3b;
    *(uint8_t*)0x7fff001fed93 = 0x42;
    *(uint8_t*)0x7fff001fed92 = 0x9;
    *(uint8_t*)0x7fff001fed91 = 0x6a;
    *(uint64_t*)0x7fff001fed90 = v7803;

    // 0x18168e31a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xe7;
    *(uint8_t*)0x7fff001fedee = 0x49;
    *(uint8_t*)0x7fff001feded = 0xac;
    *(uint8_t*)0x7fff001fedec = 0x75;
    *(uint8_t*)0x7fff001fedeb = 0xec;
    *(uint8_t*)0x7fff001fedea = 0xee;
    *(uint8_t*)0x7fff001fede9 = 0x19;
    *(uint64_t*)0x7fff001fede8 = v7823;

    // 0x18168e32b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xa2;
    *(uint8_t*)0x7fff001fede6 = 0x62;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0x51;
    *(uint8_t*)0x7fff001fede3 = 0xe4;
    *(uint8_t*)0x7fff001fede2 = 0xdd;
    *(uint8_t*)0x7fff001fede1 = 0x5a;
    *(uint64_t*)0x7fff001fede0 = v7843;

    // 0x18168e33f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xda;
    *(uint8_t*)0x7fff001fee06 = 0x57;
    *(uint8_t*)0x7fff001fee05 = 0x3f;
    *(uint8_t*)0x7fff001fee04 = 0x72;
    *(uint8_t*)0x7fff001fee03 = 0x78;
    *(uint8_t*)0x7fff001fee02 = 0xcb;
    *(uint8_t*)0x7fff001fee01 = 0x72;
    *(uint64_t*)0x7fff001fee00 = v7863;

    // 0x18168e355: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7896;

    // 0x18168e359: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7426;

    // 0x18168e3c5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8003;

    // 0x18168e3f4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8064;

    // 0x18168e3f8: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8062;

    // 0x18168e423: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8114;

    // 0x18168e446: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8157;

    // 0x18168e45a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x84;
    *(uint8_t*)0x7fff001fed86 = 0x7b;
    *(uint8_t*)0x7fff001fed85 = 0x1b;
    *(uint8_t*)0x7fff001fed84 = 0xc7;
    *(uint8_t*)0x7fff001fed83 = 0x36;
    *(uint8_t*)0x7fff001fed82 = 0x2d;
    *(uint8_t*)0x7fff001fed81 = 0xf5;
    *(uint64_t*)0x7fff001fed80 = v8181;

    // 0x18168e475: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8212;

    // 0x18168e490: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8247;

    // 0x18168e4ab: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8280;

    // 0x18168e4bd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8299;

    // 0x18168e4f6: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8344;

    // 0x18168e516: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8377;

    // 0x18168e52e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8410;

    // 0x18168e53c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8434;

    // 0x18168e566: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v8470;

    // 0x18168e574: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t628;
    *(uint8_t*)0x7fff001fee4e = t629;
    *(uint8_t*)0x7fff001fee4d = t630;
    *(uint8_t*)0x7fff001fee4c = t631;
    *(uint8_t*)0x7fff001fee4b = t632;
    *(uint8_t*)0x7fff001fee4a = t633;
    *(uint8_t*)0x7fff001fee49 = t634;
    *(uint64_t*)0x7fff001fee48 = v8485;

    // 0x18168e5ae: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t635;
    *(uint8_t*)0x7fff001fee7e = t636;
    *(uint8_t*)0x7fff001fee7d = t637;
    *(uint8_t*)0x7fff001fee7c = t638;
    *(uint8_t*)0x7fff001fee7b = t639;
    *(uint8_t*)0x7fff001fee7a = t640;
    *(uint8_t*)0x7fff001fee79 = t641;
    *(uint64_t*)0x7fff001fee78 = v8549;

    // 0x18168e613: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t642;
    *(uint8_t*)0x7fff001feebe = t643;
    *(uint8_t*)0x7fff001feebd = t644;
    *(uint8_t*)0x7fff001feebc = t645;
    *(uint8_t*)0x7fff001feebb = t646;
    *(uint8_t*)0x7fff001feeba = t647;
    *(uint8_t*)0x7fff001feeb9 = t648;
    *(uint64_t*)0x7fff001feeb8 = v8690;

    // 0x18168e64d: mov qword ptr [r15 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t649;
    *(uint8_t*)0x7fff001feec6 = t650;
    *(uint8_t*)0x7fff001feec5 = t651;
    *(uint8_t*)0x7fff001feec4 = t652;
    *(uint8_t*)0x7fff001feec3 = t653;
    *(uint8_t*)0x7fff001feec2 = t654;
    *(uint8_t*)0x7fff001feec1 = t655;
    *(uint64_t*)0x7fff001feec0 = v8757;

    // 0x18168e676: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8810;

    // 0x18168e6af: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t656;
    *(uint8_t*)0x7fff001fef0e = t657;
    *(uint8_t*)0x7fff001fef0d = t658;
    *(uint8_t*)0x7fff001fef0c = t659;
    *(uint8_t*)0x7fff001fef0b = t660;
    *(uint8_t*)0x7fff001fef0a = t661;
    *(uint8_t*)0x7fff001fef09 = t662;
    *(uint64_t*)0x7fff001fef08 = v8875;

    // 0x18168e6e9: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t663;
    *(uint8_t*)0x7fff001fef36 = t664;
    *(uint8_t*)0x7fff001fef35 = t665;
    *(uint8_t*)0x7fff001fef34 = t666;
    *(uint8_t*)0x7fff001fef33 = t667;
    *(uint8_t*)0x7fff001fef32 = t668;
    *(uint8_t*)0x7fff001fef31 = t669;
    *(uint64_t*)0x7fff001fef30 = v8932;

    // 0x18168e70b: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8981;

    // 0x18168e726: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t670;
    *(uint8_t*)0x7fff001fef66 = t671;
    *(uint8_t*)0x7fff001fef65 = t672;
    *(uint8_t*)0x7fff001fef64 = t673;
    *(uint8_t*)0x7fff001fef63 = t674;
    *(uint8_t*)0x7fff001fef62 = t675;
    *(uint8_t*)0x7fff001fef61 = t676;
    *(uint64_t*)0x7fff001fef60 = v9016;

    // 0x18168e750: mov qword ptr [r15 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t677;
    *(uint8_t*)0x7fff001fef7e = t678;
    *(uint8_t*)0x7fff001fef7d = t679;
    *(uint8_t*)0x7fff001fef7c = t680;
    *(uint8_t*)0x7fff001fef7b = t681;
    *(uint8_t*)0x7fff001fef7a = t682;
    *(uint8_t*)0x7fff001fef79 = t683;
    *(uint64_t*)0x7fff001fef78 = v9059;

    // 0x18168e75e: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9078;

    // 0x18168e792: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9119;

    // 0x18168e7c5: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9164;

    // 0x18168e7d9: mov qword ptr [r15 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9185;

    // 0x1803a3619: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a361e;

    // 0x1803a3626: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a362b;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t684;
    *(uint8_t*)0x7fff001feff6 = t685;
    *(uint8_t*)0x7fff001feff5 = t686;
    *(uint8_t*)0x7fff001feff4 = t687;
    *(uint8_t*)0x7fff001feff3 = t688;
    *(uint8_t*)0x7fff001feff2 = t689;
    *(uint8_t*)0x7fff001feff1 = t690;
    *(uint64_t*)0x7fff001feff0 = v9344;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint8_t*)0x7fff001fefeb = t695;
    *(uint8_t*)0x7fff001fefea = t696;
    *(uint8_t*)0x7fff001fefe9 = t697;
    *(uint64_t*)0x7fff001fefe8 = v9348;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v9364;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v9322;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t712;
    *(uint8_t*)0x7fff001fefd6 = t713;
    *(uint8_t*)0x7fff001fefd5 = t714;
    *(uint8_t*)0x7fff001fefd4 = t715;
    *(uint8_t*)0x7fff001fefd3 = t716;
    *(uint8_t*)0x7fff001fefd2 = t717;
    *(uint8_t*)0x7fff001fefd1 = t718;
    *(uint64_t*)0x7fff001fefd0 = v9356;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;
```
