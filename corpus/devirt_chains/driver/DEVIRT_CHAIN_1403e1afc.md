# Devirtualized pseudocode — chain driver_1403e1afc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1afc` |
| seed | `0xfcd21b97da34d88e` |
| insns_emulated | `3618` |
| expected_insns | `1030` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b302d3dc82c7f23` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 999 |
| raw mem_writes | 6226 |
| stmts after lifting | 2317 |
| constant-only writes before fold | 1075 |
| constant-only writes after fold  | 1075 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x8b302d3dc82c6ba3
   rcx = 0x879b8e2f17ca64f5
   rdx = 0x7bd83e88fbbe3c01
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8b302d3dc82c7f25
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2973)
    t2 = concat(extract<63:8>(v2974), (extract<7:0>(v2818) & 0x7f))
    t3 = zext<?>(v3102)
    t4 = concat(extract<63:8>(v3105), (extract<7:0>(v2818) & 0x7f))
    t5 = zext<?>(v3123)
    t6 = zext<?>(v3126)
    t7 = concat(extract<63:8>(v3134), (extract<7:0>(v3126) & 0x7f))
    t8 = concat(extract<63:8>(v3105), 0x0)
    t9 = zext<?>(v3153)
   t10 = zext<?>(v3156)
   t11 = concat(0x0, extract<7:0>(v3156))
   t12 = zext<?>(v3180)
   t13 = concat(extract<63:8>(v3127), extract<7:0>(v3126))
   t14 = zext<?>(v3199)
   t15 = concat(extract<63:8>(v3200), (extract<7:0>(v3126) & 0x7f))
   t16 = zext<?>(v3209)
   t17 = concat(extract<63:8>(v3103), 0x0)
   t18 = zext<?>(v3270)
   t19 = zext<?>(v3274)
   t20 = zext<?>(v3279)
   t21 = zext<?>(v3287)
   t22 = zext<?>(v3317)
   t23 = zext<?>(v3322)
   t24 = zext<?>(v3330)
   t25 = zext<?>(v3387)
   t26 = (v3392 | v3390)
   t27 = (v3390 + v3388)
   t28 = (v3409 - v3394)
   t29 = (v3423 & v3419)
   t30 = (v3411 + v3421)
   t31 = (v3432 & v3419)
   t32 = (v3421 >> 0x28)
   t33 = concat(0x0, (((~(v3468) & ~(v3472)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3491)
   t35 = zext<?>(v3519)
   t36 = zext<?>(v3531)
   t37 = (v3520 << 0x28)
   t38 = (v3534 | v3445)
   t39 = (v3548 - v3541)
   t40 = zext<?>(v3560)
   t41 = zext<?>(v3570)
   t42 = concat(0x0, ((v3591 == 0) ? 0x1 : 0x0))
   t43 = zext<?>(v3595)
   t44 = concat(extract<63:16>(v3618), -(extract<15:0>(v3595)))
   t45 = concat(0x0, ((v3626 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v3626 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3632)
   t48 = concat(extract<63:8>(v3633), (((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v3633), ((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)))
   t50 = concat(extract<63:8>(v3633), (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0)))
   t51 = zext<?>(v3656)
   t52 = concat(extract<63:8>(v3620), ((v3662 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3666)
   t54 = zext<?>(v3676)
   t55 = concat(extract<63:8>(v3620), (((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))))
   t56 = concat(extract<63:8>(v3620), ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))
   t57 = zext<?>(v3703)
   t58 = zext<?>(v3720)
   t59 = concat(0x0, (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3745)
   t61 = zext<?>(v3748)
   t62 = concat(0x0, ((v3769 == 1) ? 0x1 : 0x0))
   t63 = concat(extract<63:8>(v3200), ((extract<7:0>(v3126) & 0x7f) >> 0x3))
   t64 = concat(extract<63:8>(v3275), (v3273 << 0x4))
   t65 = concat(extract<63:8>(v3275), ((v3273 << 0x4) | ((extract<7:0>(v3126) & 0x7f) >> 0x3)))
   t66 = zext<?>(v3795)
   t67 = zext<?>(v3798)
   t68 = zext<?>(v3815)
   t69 = zext<?>(v3824)
   t70 = zext<?>(v3827)
   t71 = concat(0x0, (((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3852)
   t73 = zext<?>(v3860)
   t74 = concat(0x0, (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0))))
   t76 = concat(extract<63:8>(v3275), ((v3888 == 1) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v3275), (((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))))
   t78 = concat(extract<63:8>(v3275), ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666))))
   t79 = zext<?>(v3907)
   t80 = zext<?>(v3918)
   t81 = concat(0x0, ((v3935 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v3943)
   t83 = zext<?>(v3953)
   t84 = concat(0x0, ((v3959 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3963)
   t86 = zext<?>(v3971)
   t87 = concat(extract<63:16>(v3972), (extract<15:0>(v3971) | extract<15:0>(v3953)))
   t88 = concat(extract<63:8>(v3620), ((v3985 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v3989)
   t90 = zext<?>(v3997)
   t91 = zext<?>(v4005)
   t92 = zext<?>(v4013)
   t93 = zext<?>(v4021)
   t94 = zext<?>(v4030)
   t95 = zext<?>(v4033)
   t96 = zext<?>(v4041)
   t97 = zext<?>(v4049)
   t98 = (v4059 ^ v4057)
   t99 = (v4061 * v4057)
  t100 = (v4072 >> 0x3c)
  t101 = (v4081 >> 0x20)
  t102 = (v4083 >> (zext<64>(extract<7:0>(v4074)) & 0x3f))
  t103 = (v4090 ^ v4068)
  t104 = (v4106 ^ v4104)
  t105 = (v4108 * v4104)
  t106 = (v4119 >> 0x3c)
  t107 = (v4128 >> 0x20)
  t108 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
  t109 = (v4097 * v4057)
  t110 = (v4137 ^ v4115)
  t111 = (v4148 * v4104)
  t112 = (v4155 ^ v4144)
  t113 = (v4168 ^ v4166)
  t114 = (v4170 * v4166)
  t115 = (v4181 >> 0x3c)
  t116 = (v4190 >> 0x20)
  t117 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
  t118 = (v4206 ^ v4159)
  t119 = (v4199 ^ v4177)
  t120 = (v4215 * v4166)
  t121 = (v4222 ^ v4144)
  t122 = (v4233 ^ v4226)
  t123 = (v4235 | v4208)
  t124 = (v4050 ^ v4249)
  t125 = (v4251 * v4249)
  t126 = (v4262 >> 0x3c)
  t127 = (v4271 >> 0x20)
  t128 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
  t129 = (v4280 ^ v4258)
  t130 = (v4287 * v4249)
  t131 = (v4294 ^ v4144)
  t132 = (v4305 ^ v4298)
  t133 = concat(0x0, (((v3935 == 1) ? 0x1 : 0x0) & ((v3985 == 1) ? 0x1 : 0x0)))
  t134 = concat(0x0, ((((v3935 == 1) ? 0x1 : 0x0) & ((v3985 == 1) ? 0x1 : 0x0)) + ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))))
  t135 = concat(0x0, (((((v3935 == 1) ? 0x1 : 0x0) & ((v3985 == 1) ? 0x1 : 0x0)) + ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))) & 0x2))
  t136 = concat(0x0, ((((((v3935 == 1) ? 0x1 : 0x0) & ((v3985 == 1) ? 0x1 : 0x0)) + ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))) & 0x2) >> 0x1))
  t137 = concat(0x0, (((((((v3935 == 1) ? 0x1 : 0x0) & ((v3985 == 1) ? 0x1 : 0x0)) + ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))) & 0x2) >> 0x1) ^ 0x1))
  t138 = (v4307 | v4242)
  t139 = concat(0x0, ((v4362 == 0) ? 0x1 : 0x0))
  t140 = zext<?>(v4367)
  t141 = zext<?>(v4370)
  t142 = (v3550 * v4371)
  t143 = (v4393 - v3541)
  t144 = (v4389 + v3541)
  t145 = (v4395 - v4389)
  t146 = (v4804 ^ v4800)
  t147 = (v4806 * v4800)
  t148 = (v4817 >> 0x3c)
  t149 = (v4826 >> 0x20)
  t150 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
  t151 = (v4835 ^ v4813)
  t152 = (v4861 * v4800)
  t153 = (v4874 ^ v4872)
  t154 = (v4876 * v4872)
  t155 = (v4887 >> 0x3c)
  t156 = (v4896 >> 0x20)
  t157 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
  t158 = (v4905 ^ v4883)
  t159 = (v4912 * v4872)
  t160 = (v4868 ^ v4919)
  t161 = (v4962 + v4953)
  t162 = (v4802 ^ v4978)
  t163 = (v4982 * v4978)
  t164 = (v4993 >> 0x3c)
  t165 = (v5002 >> 0x20)
  t166 = (v5004 >> (zext<64>(extract<7:0>(v4995)) & 0x3f))
  t167 = (v5011 ^ v4989)
  t168 = (v5018 * v4978)
  t169 = (v5025 ^ v4919)
  t170 = (v5036 ^ v5029)
  t171 = (v5047 ^ v5045)
  t172 = (v5049 * v5045)
  t173 = (v5060 >> 0x3c)
  t174 = (v5069 >> 0x20)
  t175 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t176 = (v5078 ^ v5056)
  t177 = (v5085 * v5045)
  t178 = (v5092 ^ v4919)
  t179 = (v5105 ^ v5103)
  t180 = (v5107 * v5103)
  t181 = (v5118 >> 0x3c)
  t182 = (v5127 >> 0x20)
  t183 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
  t184 = (v5143 ^ v5096)
  t185 = (v5145 | v5038)
  t186 = (v5136 ^ v5114)
  t187 = (v5159 * v5103)
  t188 = (v5166 ^ v4919)
  t189 = (v5177 ^ v5170)
  t190 = (v5179 | v5152)
  t191 = concat(0x0, ((v5206 == 1) ? 0x1 : 0x0))
  t192 = (v5231 ^ v5227)
  t193 = (v5233 * v5227)
  t194 = (v5244 >> 0x3c)
  t195 = (v5253 >> 0x20)
  t196 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
  t197 = zext<?>(v5282)
  t198 = (v5262 ^ v5240)
  t199 = (v5303 * v5227)
  t200 = (v5316 ^ v5314)
  t201 = (v5318 * v5314)
  t202 = (v5329 >> 0x3c)
  t203 = (v5338 >> 0x20)
  t204 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
  t205 = (v5347 ^ v5325)
  t206 = (v5354 * v5314)
  t207 = (v5310 ^ v5361)
  t208 = (v5374 ^ v5372)
  t209 = (v5376 * v5372)
  t210 = (v5387 >> 0x3c)
  t211 = (v5396 >> 0x20)
  t212 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
  t213 = (v5412 ^ v5365)
  t214 = (v5405 ^ v5383)
  t215 = (v5421 * v5372)
  t216 = (v5428 ^ v5361)
  t217 = (v5439 ^ v5432)
  t218 = (v4970 * v5290)
  t219 = (v4938 - v5448)
  t220 = (v5482 + v5474)
  t221 = (v5441 | v5414)
  t222 = concat(0x0, ((v5516 == 1) ? 0x1 : 0x0))
  t223 = (v5522 ^ v5520)
  t224 = (v5524 * v5520)
  t225 = (v5535 >> 0x3c)
  t226 = (v5544 >> 0x20)
  t227 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t228 = (v5553 ^ v5531)
  t229 = (v5567 * v5520)
  t230 = (v5574 ^ v5361)
  t231 = concat(0x0, ((v5600 == 1) ? 0x1 : 0x0))
  t232 = (v5608 ^ v5606)
  t233 = (v5610 * v5606)
  t234 = (v5621 >> 0x3c)
  t235 = (v5630 >> 0x20)
  t236 = (v5632 >> (zext<64>(extract<7:0>(v5623)) & 0x3f))
  t237 = (v5639 ^ v5617)
  t238 = (v5666 * v5606)
  t239 = (v5673 ^ v5361)
  t240 = (v5677 + v5492)
  t241 = (v5700 + v5692)
  t242 = (v5779 + v5729)
  t243 = (v5492 + v6121)
  t244 = (v6171 + v6163)
  t245 = (v6181 + v5448)
  t246 = (v6213 + v6205)
  t247 = (v6277 - v6279)
  t248 = (v6281 + v6268)
  t249 = (v6325 * v6327)
  t250 = (v6327 + v6317)
  t251 = (v6329 + v6317)
  t252 = (v6349 | v6351)
  t253 = (v6307 * v6353)
  t254 = (v6333 - v6259)
  t255 = (v6364 - v6360)
  t256 = (v6341 - v6259)
  t257 = (v6380 - v6360)
  t258 = (v6396 + v6360)
  t259 = (v6456 + v6448)
  t260 = (v6513 ^ v3048)
  t261 = (v6521 + v6530)
  t262 = (v6546 * v6548)
  t263 = (v6548 + v6530)
  t264 = (v6550 + v6530)
  t265 = (v6538 * v6353)
  t266 = (v6554 - v6581)
  t267 = (v6562 - v6581)
  t268 = (v6581 + v2954)
  t269 = (v6641 + v6289)
  t270 = (v6643 * v6353)
  t271 = (v6655 * v6279)
  t272 = (v6657 - v6651)
  t273 = (v6683 * v6279)
  t274 = (v6675 + v6279)
  t275 = (v6685 - v6675)
  t276 = -(v6675)
  t277 = (v6763 - v6275)
  t278 = (v6765 - v6754)
  t279 = (v6783 + v6781)
  t280 = (v6793 | v5283)
  t281 = (v6816 * v6785)
  t282 = (v6837 + v6823)
  t283 = (v6864 & v6866)
  t284 = (v6875 << 0x28)
  t285 = (v6868 | v6877)
  t286 = zext<?>(v6895)
  t287 = zext<?>(v6904)
  t288 = zext<?>(v6915)
  t289 = (v6923 * v6925)
  t290 = concat(extract<63:16>(v6964), (extract<15:0>(v3798) + zext<?>(v6956)))
  t291 = zext<?>(v6974)
  t292 = zext<?>(v6977)
  t293 = zext<?>(v6985)
  t294 = concat(0x0, (((~(v7002) & ~(v7006)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v7016)
  t296 = zext<?>(v7024)
  t297 = zext<?>(v7032)
  t298 = (v7033 - v6884)
  t299 = (v7040 * v4371)
  t300 = (v7048 + v6884)
  t301 = -(v7052)
  t302 = (v7072 * v7064)
  t303 = (v7078 - v7052)
  t304 = (v7080 - v7074)
  t305 = (v7064 - v7074)
  t306 = (v7074 + v7052)
  t307 = (v7721 * v6353)
  t308 = (v7729 + v7711)
  t309 = (v7741 * v7743)
  t310 = (v7743 - v7733)
  t311 = (v7745 - v7733)
  t312 = (v7909 * v5283)
  t313 = (v7903 - v7917)
  t314 = (v7929 + v7921)
  t315 = (v7951 + v7943)
  t316 = (v7975 + v7973)
  t317 = (v7989 + v7917)
  t318 = (v8033 + v8031)
  t319 = (v8035 + v7582)
  t320 = (v8217 * v8215)
  t321 = (v8223 >> 0x20)
  t322 = (v8232 >> 0x3c)
  t323 = (v8225 >> (zext<64>(extract<7:0>(v8234)) & 0x3f))
  t324 = (v8241 ^ v8219)
  t325 = (v8248 * v8215)
  t326 = (v8255 ^ v8083)
  t327 = (v8279 * v8259)
  t328 = (v8285 ^ v8083)
  t329 = (v8287 ^ v8281)
  t330 = (v8259 * v8213)
  t331 = (v8305 - v8301)
  t332 = extract<63:56>(v2048)
  t333 = extract<55:48>(v2048)
  t334 = extract<47:40>(v2048)
  t335 = extract<39:32>(v2048)
  t336 = extract<31:24>(v2048)
  t337 = extract<23:16>(v2048)
  t338 = extract<15:8>(v2048)
  t339 = extract<63:56>(v2050)
  t340 = extract<55:48>(v2050)
  t341 = extract<47:40>(v2050)
  t342 = extract<39:32>(v2050)
  t343 = extract<31:24>(v2050)
  t344 = extract<23:16>(v2050)
  t345 = extract<15:8>(v2050)
  t346 = extract<63:56>(v2054)
  t347 = extract<55:48>(v2054)
  t348 = extract<47:40>(v2054)
  t349 = extract<39:32>(v2054)
  t350 = extract<31:24>(v2054)
  t351 = extract<23:16>(v2054)
  t352 = extract<15:8>(v2054)
  t353 = extract<63:56>(v2058)
  t354 = extract<55:48>(v2058)
  t355 = extract<47:40>(v2058)
  t356 = extract<39:32>(v2058)
  t357 = extract<31:24>(v2058)
  t358 = extract<23:16>(v2058)
  t359 = extract<15:8>(v2058)
  t360 = extract<63:56>(v2056)
  t361 = extract<55:48>(v2056)
  t362 = extract<47:40>(v2056)
  t363 = extract<39:32>(v2056)
  t364 = extract<31:24>(v2056)
  t365 = extract<23:16>(v2056)
  t366 = extract<15:8>(v2056)
  t367 = extract<63:56>(v2051)
  t368 = extract<55:48>(v2051)
  t369 = extract<47:40>(v2051)
  t370 = extract<39:32>(v2051)
  t371 = extract<31:24>(v2051)
  t372 = extract<23:16>(v2051)
  t373 = extract<15:8>(v2051)
  t374 = extract<63:56>(v2053)
  t375 = extract<55:48>(v2053)
  t376 = extract<47:40>(v2053)
  t377 = extract<39:32>(v2053)
  t378 = extract<31:24>(v2053)
  t379 = extract<23:16>(v2053)
  t380 = extract<15:8>(v2053)
  t381 = extract<63:56>(v2055)
  t382 = extract<55:48>(v2055)
  t383 = extract<47:40>(v2055)
  t384 = extract<39:32>(v2055)
  t385 = extract<31:24>(v2055)
  t386 = extract<23:16>(v2055)
  t387 = extract<15:8>(v2055)
  t388 = extract<63:56>(v2057)
  t389 = extract<55:48>(v2057)
  t390 = extract<47:40>(v2057)
  t391 = extract<39:32>(v2057)
  t392 = extract<31:24>(v2057)
  t393 = extract<23:16>(v2057)
  t394 = extract<15:8>(v2057)
  t395 = extract<63:56>(v2403)
  t396 = extract<55:48>(v2403)
  t397 = extract<47:40>(v2403)
  t398 = extract<39:32>(v2403)
  t399 = extract<31:24>(v2403)
  t400 = extract<23:16>(v2403)
  t401 = extract<15:8>(v2403)
  t402 = extract<63:56>(v2059)
  t403 = extract<55:48>(v2059)
  t404 = extract<47:40>(v2059)
  t405 = extract<39:32>(v2059)
  t406 = extract<31:24>(v2059)
  t407 = extract<23:16>(v2059)
  t408 = extract<15:8>(v2059)
  t409 = extract<63:56>(v2049)
  t410 = extract<55:48>(v2049)
  t411 = extract<47:40>(v2049)
  t412 = extract<39:32>(v2049)
  t413 = extract<31:24>(v2049)
  t414 = extract<23:16>(v2049)
  t415 = extract<15:8>(v2049)
  t416 = extract<63:56>(v2805)
  t417 = extract<55:48>(v2805)
  t418 = extract<47:40>(v2805)
  t419 = extract<39:32>(v2805)
  t420 = extract<31:24>(v2805)
  t421 = extract<23:16>(v2805)
  t422 = extract<15:8>(v2805)
  t423 = extract<63:56>(v2818)
  t424 = extract<55:48>(v2818)
  t425 = extract<47:40>(v2818)
  t426 = extract<39:32>(v2818)
  t427 = extract<31:24>(v2818)
  t428 = extract<23:16>(v2818)
  t429 = extract<15:8>(v2818)
  t430 = extract<31:0>(v2818)
  t431 = extract<63:56>(v2983)
  t432 = extract<55:48>(v2983)
  t433 = extract<47:40>(v2983)
  t434 = extract<39:32>(v2983)
  t435 = extract<31:24>(v2983)
  t436 = extract<23:16>(v2983)
  t437 = extract<15:8>(v2983)
  t438 = extract<63:56>(v2996)
  t439 = extract<55:48>(v2996)
  t440 = extract<47:40>(v2996)
  t441 = extract<39:32>(v2996)
  t442 = extract<31:24>(v2996)
  t443 = extract<23:16>(v2996)
  t444 = extract<15:8>(v2996)
  t445 = extract<63:56>(v3022)
  t446 = extract<55:48>(v3022)
  t447 = extract<47:40>(v3022)
  t448 = extract<39:32>(v3022)
  t449 = extract<31:24>(v3022)
  t450 = extract<23:16>(v3022)
  t451 = extract<15:8>(v3022)
  t452 = extract<63:56>(v3048)
  t453 = extract<55:48>(v3048)
  t454 = extract<47:40>(v3048)
  t455 = extract<39:32>(v3048)
  t456 = extract<31:24>(v3048)
  t457 = extract<23:16>(v3048)
  t458 = extract<15:8>(v3048)
  t459 = extract<63:56>(v3074)
  t460 = extract<55:48>(v3074)
  t461 = extract<47:40>(v3074)
  t462 = extract<39:32>(v3074)
  t463 = extract<31:24>(v3074)
  t464 = extract<23:16>(v3074)
  t465 = extract<15:8>(v3074)
  t466 = extract<63:56>(v3087)
  t467 = extract<55:48>(v3087)
  t468 = extract<47:40>(v3087)
  t469 = extract<39:32>(v3087)
  t470 = extract<31:24>(v3087)
  t471 = extract<23:16>(v3087)
  t472 = extract<15:8>(v3087)
  t473 = (v3123 >> 0x7)
  t474 = (v3153 >> 0xe)
  t475 = extract<7:0>(v2818)
  t476 = zext<?>(v3179)
  t477 = extract<31:0>(v3191)
  t478 = (v3180 & 0x7f)
  t479 = extract<63:56>(v3210)
  t480 = extract<55:48>(v3210)
  t481 = extract<47:40>(v3210)
  t482 = extract<39:32>(v3210)
  t483 = extract<31:24>(v3209)
  t484 = extract<23:16>(v3209)
  t485 = extract<15:8>(v3209)
  t486 = extract<7:0>(v3126)
  t487 = zext<?>(v3269)
  t488 = extract<7:0>(v3156)
  t489 = zext<?>(v3273)
  t490 = (v3274 << 0xe)
  t491 = (v3270 << 0x7)
  t492 = extract<63:56>(v3288)
  t493 = extract<55:48>(v3288)
  t494 = extract<47:40>(v3288)
  t495 = extract<39:32>(v3288)
  t496 = extract<31:24>(v3287)
  t497 = extract<23:16>(v3287)
  t498 = extract<15:8>(v3287)
  t499 = extract<31:0>((v3288 + v3210))
  t500 = (v3317 & 0x3fff)
  t501 = (v3322 | v3279)
  t502 = extract<31:0>(v2996)
  t503 = extract<63:56>(v3411)
  t504 = extract<55:48>(v3411)
  t505 = extract<47:40>(v3411)
  t506 = extract<39:32>(v3411)
  t507 = extract<31:24>(v3411)
  t508 = extract<23:16>(v3411)
  t509 = extract<15:8>(v3411)
  t510 = (v3388 - v3401)
  t511 = extract<15:8>(v3330)
  t512 = extract<7:0>(v3330)
  t513 = extract<15:0>(v3330)
  t514 = (v3401 - v3411)
  t515 = (extract<31:0>(v3474) - zext<?>(v3485))
  t516 = extract<63:56>(v3492)
  t517 = extract<55:48>(v3492)
  t518 = extract<47:40>(v3492)
  t519 = extract<39:32>(v3492)
  t520 = extract<31:24>(v3491)
  t521 = extract<23:16>(v3491)
  t522 = extract<15:8>(v3491)
  t523 = (v3445 - v3425)
  t524 = ((extract<31:0>(v3452) + v3491) + zext<?>(v3513))
  t525 = zext<?>(v3530)
  t526 = (v3531 >> 0xa)
  t527 = -(v3531)
  t528 = (v3570 & 0x3ff)
  t529 = (v3560 + extract<31:0>(v3593))
  t530 = extract<31:0>(v3593)
  t531 = (extract<31:0>(v3630) & extract<31:0>(v3593))
  t532 = (extract<31:0>(v3628) | v3656)
  t533 = (v3317 - v3531)
  t534 = (v3317 & 0x3ff)
  t535 = extract<31:24>(v3703)
  t536 = extract<23:16>(v3703)
  t537 = extract<15:8>(v3703)
  t538 = extract<7:0>(v3703)
  t539 = (v3676 & 0x3ff)
  t540 = (extract<15:0>(v3703) - extract<15:0>(v3720))
  t541 = extract<31:0>(v3743)
  t542 = (v3745 - v3595)
  t543 = extract<15:0>(v3748)
  t544 = ((v3273 << 0x4) | ((extract<7:0>(v3126) & 0x7f) >> 0x3))
  t545 = zext<?>(v3794)
  t546 = (v3795 & 0x3f)
  t547 = extract<31:24>(v3798)
  t548 = extract<23:16>(v3798)
  t549 = extract<15:8>(v3798)
  t550 = extract<7:0>(v3798)
  t551 = (v3798 + v3748)
  t552 = extract<31:0>(v3771)
  t553 = (v3824 & extract<31:0>(v3743))
  t554 = (extract<15:0>(v3798) - extract<15:0>(v3815))
  t555 = (v3827 | extract<31:0>(v3850))
  t556 = (v3852 - v3666)
  t557 = extract<15:0>(v3860)
  t558 = (v3676 + 0x2)
  t559 = (v3907 & 0x3ff)
  t560 = (extract<15:0>(v3918) - 0x2)
  t561 = extract<31:0>((v3816 + v3941))
  t562 = (v3943 & 0x3ff)
  t563 = (extract<31:0>(v3961) & extract<31:0>(v3941))
  t564 = (v3963 + v3860)
  t565 = (v3815 << 0xa)
  t566 = (v3989 | v3720)
  t567 = (v3860 << 0x14)
  t568 = (v3997 & 0xfffff)
  t569 = (v4013 | v4005)
  t570 = ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))
  t571 = zext<?>(v4029)
  t572 = (v4030 << 0x1e)
  t573 = (v4021 & 0x3fffffff)
  t574 = (v4041 | v4033)
  t575 = (((((((v3935 == 1) ? 0x1 : 0x0) & ((v3985 == 1) ? 0x1 : 0x0)) + ((((v3888 == 1) ? 0x1 : 0x0) & ((((~(v3844) & ~(v3848)) == 1) ? 0x1 : 0x0) | (((v3769 == 1) ? 0x1 : 0x0) & (((~(v3737) & ~(v3741)) == 1) ? 0x1 : 0x0)))) - ((((v3662 == 1) ? 0x1 : 0x0) & (((((v3591 == 0) ? 0x1 : 0x0) & ((v3626 == 1) ? 0x1 : 0x0)) | ((v3626 == 0) ? 0x1 : 0x0)) & ((v3626 == 1) ? 0x1 : 0x0))) | extract<7:0>(v3666)))) & 0x2) >> 0x1) ^ 0x1)
  t576 = zext<?>(v4366)
  t577 = (v4367 & extract<31:0>(v4364))
  t578 = extract<63:56>(v4371)
  t579 = extract<55:48>(v4371)
  t580 = extract<47:40>(v4371)
  t581 = extract<39:32>(v4371)
  t582 = extract<31:24>(v4370)
  t583 = extract<23:16>(v4370)
  t584 = extract<15:8>(v4370)
  t585 = (extract<31:0>(v5225) & 0x1)
  t586 = extract<63:56>(v5283)
  t587 = extract<55:48>(v5283)
  t588 = extract<47:40>(v5283)
  t589 = extract<39:32>(v5283)
  t590 = extract<31:24>(v5282)
  t591 = extract<23:16>(v5282)
  t592 = extract<15:8>(v5282)
  t593 = extract<63:56>(v5448)
  t594 = extract<55:48>(v5448)
  t595 = extract<47:40>(v5448)
  t596 = extract<39:32>(v5448)
  t597 = extract<31:24>(v5448)
  t598 = extract<23:16>(v5448)
  t599 = extract<15:8>(v5448)
  t600 = (v5578 - v5585)
  t601 = extract<63:56>(v6238)
  t602 = extract<55:48>(v6238)
  t603 = extract<47:40>(v6238)
  t604 = extract<39:32>(v6238)
  t605 = extract<31:24>(v6238)
  t606 = extract<23:16>(v6238)
  t607 = extract<15:8>(v6238)
  t608 = extract<63:56>(v6481)
  t609 = extract<55:48>(v6481)
  t610 = extract<47:40>(v6481)
  t611 = extract<39:32>(v6481)
  t612 = extract<31:24>(v6481)
  t613 = extract<23:16>(v6481)
  t614 = extract<15:8>(v6481)
  t615 = extract<63:56>(v6353)
  t616 = extract<55:48>(v6353)
  t617 = extract<47:40>(v6353)
  t618 = extract<39:32>(v6353)
  t619 = extract<31:24>(v6353)
  t620 = extract<23:16>(v6353)
  t621 = extract<15:8>(v6353)
  t622 = extract<63:56>(v6733)
  t623 = extract<55:48>(v6733)
  t624 = extract<47:40>(v6733)
  t625 = extract<39:32>(v6733)
  t626 = extract<31:24>(v6733)
  t627 = extract<23:16>(v6733)
  t628 = extract<15:8>(v6733)
  t629 = extract<63:56>(v6845)
  t630 = extract<55:48>(v6845)
  t631 = extract<47:40>(v6845)
  t632 = extract<39:32>(v6845)
  t633 = extract<31:24>(v6845)
  t634 = extract<23:16>(v6845)
  t635 = extract<15:8>(v6845)
  t636 = (v3209 + v3287)
  t637 = (v6895 + 0x2)
  t638 = (v6904 & 0x3ff)
  t639 = extract<63:56>(v6935)
  t640 = extract<55:48>(v6935)
  t641 = extract<47:40>(v6935)
  t642 = extract<39:32>(v6935)
  t643 = extract<31:24>(v6935)
  t644 = extract<23:16>(v6935)
  t645 = extract<15:8>(v6935)
  t646 = (extract<15:0>(v6915) - extract<15:0>(v3703))
  t647 = extract<31:0>(v6966)
  t648 = (v6974 << 0xa)
  t649 = (v6977 | v6915)
  t650 = (extract<15:0>(v3798) - (extract<15:0>(v3798) + zext<?>(v6956)))
  t651 = (extract<31:0>(v7008) << 0x14)
  t652 = (v6985 & 0x1ffff)
  t653 = (v7024 | v7016)
  t654 = extract<63:56>(v7582)
  t655 = extract<55:48>(v7582)
  t656 = extract<47:40>(v7582)
  t657 = extract<39:32>(v7582)
  t658 = extract<31:24>(v7582)
  t659 = extract<23:16>(v7582)
  t660 = extract<15:8>(v7582)
  t661 = extract<63:56>(v7595)
  t662 = extract<55:48>(v7595)
  t663 = extract<47:40>(v7595)
  t664 = extract<39:32>(v7595)
  t665 = extract<31:24>(v7595)
  t666 = extract<23:16>(v7595)
  t667 = extract<15:8>(v7595)
  t668 = extract<63:56>(v6633)
  t669 = extract<55:48>(v6633)
  t670 = extract<47:40>(v6633)
  t671 = extract<39:32>(v6633)
  t672 = extract<31:24>(v6633)
  t673 = extract<23:16>(v6633)
  t674 = extract<15:8>(v6633)
  t675 = extract<63:56>(v7619)
  t676 = extract<55:48>(v7619)
  t677 = extract<47:40>(v7619)
  t678 = extract<39:32>(v7619)
  t679 = extract<31:24>(v7619)
  t680 = extract<23:16>(v7619)
  t681 = extract<15:8>(v7619)
  t682 = extract<63:56>(v7632)
  t683 = extract<55:48>(v7632)
  t684 = extract<47:40>(v7632)
  t685 = extract<39:32>(v7632)
  t686 = extract<31:24>(v7632)
  t687 = extract<23:16>(v7632)
  t688 = extract<15:8>(v7632)
  t689 = extract<63:56>(v7645)
  t690 = extract<55:48>(v7645)
  t691 = extract<47:40>(v7645)
  t692 = extract<39:32>(v7645)
  t693 = extract<31:24>(v7645)
  t694 = extract<23:16>(v7645)
  t695 = extract<15:8>(v7645)
  t696 = extract<63:56>(v7160)
  t697 = extract<55:48>(v7160)
  t698 = extract<47:40>(v7160)
  t699 = extract<39:32>(v7160)
  t700 = extract<31:24>(v7160)
  t701 = extract<23:16>(v7160)
  t702 = extract<15:8>(v7160)
  t703 = extract<63:56>(v7791)
  t704 = extract<55:48>(v7791)
  t705 = extract<47:40>(v7791)
  t706 = extract<39:32>(v7791)
  t707 = extract<31:24>(v7791)
  t708 = extract<23:16>(v7791)
  t709 = extract<15:8>(v7791)
  t710 = extract<63:56>(v8089)
  t711 = extract<55:48>(v8089)
  t712 = extract<47:40>(v8089)
  t713 = extract<39:32>(v8089)
  t714 = extract<31:24>(v8089)
  t715 = extract<23:16>(v8089)
  t716 = extract<15:8>(v8089)
  t717 = extract<63:56>(v8097)
  t718 = extract<55:48>(v8097)
  t719 = extract<47:40>(v8097)
  t720 = extract<39:32>(v8097)
  t721 = extract<31:24>(v8097)
  t722 = extract<23:16>(v8097)
  t723 = extract<15:8>(v8097)
  t724 = extract<63:56>(v8129)
  t725 = extract<55:48>(v8129)
  t726 = extract<47:40>(v8129)
  t727 = extract<39:32>(v8129)
  t728 = extract<31:24>(v8129)
  t729 = extract<23:16>(v8129)
  t730 = extract<15:8>(v8129)
  t731 = extract<63:56>(v8127)
  t732 = extract<55:48>(v8127)
  t733 = extract<47:40>(v8127)
  t734 = extract<39:32>(v8127)
  t735 = extract<31:24>(v8127)
  t736 = extract<23:16>(v8127)
  t737 = extract<15:8>(v8127)
  t738 = extract<63:56>(v8133)
  t739 = extract<55:48>(v8133)
  t740 = extract<47:40>(v8133)
  t741 = extract<39:32>(v8133)
  t742 = extract<31:24>(v8133)
  t743 = extract<23:16>(v8133)
  t744 = extract<15:8>(v8133)
  t745 = extract<7:0>(v8307)
  t746 = (0x2 * extract<7:0>(v8307))
  t747 = (0x3 * extract<7:0>(v8307))
  t748 = (0x4 * extract<7:0>(v8307))
  t749 = (0x5 * extract<7:0>(v8307))
  t750 = (0x6 * extract<7:0>(v8307))
  t751 = (0x7 * extract<7:0>(v8307))
  t752 = (0x8 * extract<7:0>(v8307))
  t753 = (0x9 * extract<7:0>(v8307))
  t754 = (0xa * extract<7:0>(v8307))
  t755 = (0xb * extract<7:0>(v8307))
  t756 = (0xc * extract<7:0>(v8307))
  t757 = (0xd * extract<7:0>(v8307))
  t758 = (0xe * extract<7:0>(v8307))
  t759 = (0xf * extract<7:0>(v8307))
  t760 = (0x10 * extract<7:0>(v8307))
  t761 = (0x11 * extract<7:0>(v8307))
  t762 = (0x12 * extract<7:0>(v8307))
  t763 = (0x13 * extract<7:0>(v8307))
  t764 = (0x14 * extract<7:0>(v8307))
  t765 = (0x15 * extract<7:0>(v8307))
  t766 = (0x16 * extract<7:0>(v8307))
  t767 = (0x17 * extract<7:0>(v8307))
  t768 = (0x18 * extract<7:0>(v8307))
  t769 = (0x19 * extract<7:0>(v8307))
  t770 = (0x1a * extract<7:0>(v8307))
  t771 = (0x1b * extract<7:0>(v8307))
  t772 = (0x1c * extract<7:0>(v8307))
  t773 = (0x1d * extract<7:0>(v8307))
  t774 = (0x1e * extract<7:0>(v8307))
  t775 = (0x1f * extract<7:0>(v8307))
  t776 = (0x20 * extract<7:0>(v8307))
  t777 = (0x21 * extract<7:0>(v8307))
  t778 = (0x22 * extract<7:0>(v8307))
  t779 = (0x23 * extract<7:0>(v8307))
  t780 = (0x24 * extract<7:0>(v8307))
  t781 = (0x25 * extract<7:0>(v8307))
  t782 = (0x26 * extract<7:0>(v8307))
  t783 = (0x27 * extract<7:0>(v8307))
  t784 = (0x28 * extract<7:0>(v8307))
  t785 = (0x29 * extract<7:0>(v8307))
  t786 = (0x2a * extract<7:0>(v8307))
  t787 = (0x2b * extract<7:0>(v8307))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426a1def: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8eb0e: mov rbp, rsp
    rbp = v2770;

    // 0x140f8eb18: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140f8eb23: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140f8eb2c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140f8eb3b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140f8eb47: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140f8eb9a: imul r15, r13
    r15 = v2927;

    // 0x140f8ebb6: mov ebx, esi
    rbx = t1;

    // 0x140f8ebb8: and bl, 0x7f
    rbx = t2;

    // 0x140f8ebbb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f8ebc7: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140f8ebd0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140f8ebdf: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140f8ebee: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140f8ebfa: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140f8ec15: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140f8ec21: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140f8ec35: lea edi, [rcx + rsi]
    rdi = t3;

    // 0x140f8ec38: mov r8d, edi
    r8 = t3;

    // 0x140f8ec3b: and r8b, 0x7f
    r8 = t4;

    // 0x140f8ec44: mov eax, esi
    rax = t5;

    // 0x140f8ec46: shr eax, 7
    rax = t6;

    // 0x140f8ec49: mov r10d, eax
    r10 = t6;

    // 0x140f8ec4c: and r10b, 0x7f
    r10 = t7;

    // 0x140f8ec53: seta r8b
    r8 = t8;

    // 0x140f8ec57: mov ebx, esi
    rbx = t9;

    // 0x140f8ec59: shr ebx, 0xe
    rbx = t10;

    // 0x140f8ec5f: add cl, bl
    rcx = t11;

    // 0x140f8ec61: movzx esi, dil
    rsi = t12;

    // 0x140f8ec68: add al, dl
    rax = t13;

    // 0x140f8ec6a: mov r14d, eax
    r14 = t14;

    // 0x140f8ec6d: and r14b, 0x7f
    r14 = t15;

    // 0x140f8ec71: and esi, 0x7f
    rsi = t16;

    // 0x140f8ec7e: seta dil
    rdi = t17;

    // 0x140f8ec8e: add dl, cl
    rdx = t11;

    // 0x140f8ec90: movzx ecx, al
    rcx = t18;

    // 0x140f8ec93: movzx ebx, dl
    rbx = t19;

    // 0x140f8ec96: mov eax, ebx
    rax = t19;

    // 0x140f8ec98: shl eax, 0xe
    rax = t20;

    // 0x140f8ec9b: shl ecx, 7
    rcx = t21;

    // 0x140f8ecac: lea r12d, [rcx + rsi]
    r12 = t22;

    // 0x140f8ecb0: mov r11d, r12d
    r11 = t22;

    // 0x140f8ecb3: and r11d, 0x3fff
    r11 = t23;

    // 0x140f8ecba: or r11d, eax
    r11 = t24;

    // 0x140f8eccb: mov rax, qword ptr [rbp - 0x10]
    rax = v2887;

    // 0x140f8ecdf: imul rcx, r13
    rcx = v3359;

    // 0x140f8ecea: mov eax, r9d
    rax = t25;

    // 0x140f8ecf2: mov rdx, rax
    rdx = v3388;

    // 0x140f8ecf5: or rdx, rcx
    rdx = t26;

    // 0x140f8ecf8: add rcx, rax
    rcx = t27;

    // 0x140f8ecfb: mov rdi, rcx
    rdi = v3401;

    // 0x140f8ecfe: sub rdi, rdx
    rdi = t28;

    // 0x140f8ed0b: mov r9, qword ptr [rbp - 0x40]
    r9 = v3048;

    // 0x140f8ed0f: mov rdx, r9
    rdx = v3421;

    // 0x140f8ed12: and rdx, r8
    rdx = t29;

    // 0x140f8ed15: lea r13, [rdi + r9]
    r13 = t30;

    // 0x140f8ed20: and r13, r8
    r13 = t31;

    // 0x140f8ed23: shr r9, 0x28
    r9 = t32;

    // 0x140f8ed2c: seta sil
    rsi = t33;

    // 0x140f8ed30: mov rax, qword ptr [rbp - 0x48]
    rax = v2954;

    // 0x140f8ed3c: sbb esi, 0
    rsi = t34;

    // 0x140f8ed49: adc r9d, esi
    r9 = t35;

    // 0x140f8ed56: movzx esi, word ptr [rax + r10]
    rsi = t36;

    // 0x140f8ed5b: shl r9, 0x28
    r9 = t37;

    // 0x140f8ed5f: or r9, r13
    r9 = t38;

    // 0x140f8ed69: sub r15, r9
    r15 = t39;

    // 0x140f8ed6c: mov r13d, esi
    r13 = t36;

    // 0x140f8ed6f: shr r13d, 0xa
    r13 = t40;

    // 0x140f8ed73: mov ecx, esi
    rcx = t36;

    // 0x140f8ed75: neg ecx
    rcx = t41;

    // 0x140f8ed7f: setne dl
    rdx = t42;

    // 0x140f8ed82: add r13d, edx
    r13 = t43;

    // 0x140f8ed8a: mov r11d, r13d
    r11 = t43;

    // 0x140f8ed8d: neg r11w
    r11 = t44;

    // 0x140f8ed91: setne r10b
    r10 = t45;

    // 0x140f8ed95: sete cl
    rcx = t46;

    // 0x140f8ed98: mov eax, edx
    rax = t47;

    // 0x140f8ed9a: and al, cl
    rax = t48;

    // 0x140f8ed9c: or al, r10b
    rax = t49;

    // 0x140f8ed9f: and al, cl
    rax = t50;

    // 0x140f8eda1: and ecx, edx
    rcx = t51;

    // 0x140f8eda3: sete r11b
    r11 = t52;

    // 0x140f8eda7: or r10d, ecx
    r10 = t53;

    // 0x140f8edaa: mov ecx, r12d
    rcx = t22;

    // 0x140f8edad: sub r12d, esi
    r12 = t54;

    // 0x140f8edb0: and r11b, al
    r11 = t55;

    // 0x140f8edb3: or r11b, r10b
    r11 = t56;

    // 0x140f8edbb: mov eax, ecx
    rax = t22;

    // 0x140f8edbd: and eax, esi
    rax = t57;

    // 0x140f8edc2: mov edx, r12d
    rdx = t54;

    // 0x140f8edc5: and edx, esi
    rdx = t58;

    // 0x140f8edcc: seta cl
    rcx = t59;

    // 0x140f8edcf: mov esi, ecx
    rsi = t60;

    // 0x140f8edd1: sub esi, r13d
    rsi = t61;

    // 0x140f8edd9: sete al
    rax = t62;

    // 0x140f8eddc: shr r14b, 3
    r14 = t63;

    // 0x140f8ede0: shl bl, 4
    rbx = t64;

    // 0x140f8ede3: or bl, r14b
    rbx = t65;

    // 0x140f8ede6: movzx edi, bl
    rdi = t66;

    // 0x140f8ede9: and edi, 0x3f
    rdi = t67;

    // 0x140f8edef: mov r8d, edi
    r8 = t67;

    // 0x140f8edf2: add r8d, esi
    r8 = t68;

    // 0x140f8edf5: mov r13d, eax
    r13 = t69;

    // 0x140f8edf8: and r13d, ecx
    r13 = t70;

    // 0x140f8ee01: seta sil
    rsi = t71;

    // 0x140f8ee05: or r13d, esi
    r13 = t72;

    // 0x140f8ee08: sub r13d, r10d
    r13 = t73;

    // 0x140f8ee0b: and al, cl
    rax = t74;

    // 0x140f8ee0d: or sil, al
    rsi = t75;

    // 0x140f8ee14: sete bl
    rbx = t76;

    // 0x140f8ee17: and bl, sil
    rbx = t77;

    // 0x140f8ee1a: sub bl, r11b
    rbx = t78;

    // 0x140f8ee1d: add r12d, 2
    r12 = t79;

    // 0x140f8ee26: and r12d, esi
    r12 = t80;

    // 0x140f8ee31: setb r10b
    r10 = t81;

    // 0x140f8ee35: lea eax, [r8 + r10]
    rax = t82;

    // 0x140f8ee3b: and eax, esi
    rax = t83;

    // 0x140f8ee3d: sete cl
    rcx = t84;

    // 0x140f8ee40: and ecx, r10d
    rcx = t85;

    // 0x140f8ee43: add ecx, r13d
    rcx = t86;

    // 0x140f8ee46: or cx, ax
    rcx = t87;

    // 0x140f8ee49: sete r11b
    r11 = t88;

    // 0x140f8ee4d: shl r8d, 0xa
    r8 = t89;

    // 0x140f8ee51: or r8d, edx
    r8 = t90;

    // 0x140f8ee54: shl r13d, 0x14
    r13 = t91;

    // 0x140f8ee58: and r8d, 0xfffff
    r8 = t92;

    // 0x140f8ee5f: or r8d, r13d
    r8 = t93;

    // 0x140f8ee62: movzx eax, bl
    rax = t94;

    // 0x140f8ee65: shl eax, 0x1e
    rax = t95;

    // 0x140f8ee68: and r8d, 0x3fffffff
    r8 = t96;

    // 0x140f8ee6f: or r8d, eax
    r8 = t97;

    // 0x140f8ee7c: mov rdx, r8
    rdx = v4050;

    // 0x140f8ee7f: xor rdx, rax
    rdx = t98;

    // 0x140f8ee82: imul rdx, rax
    rdx = t99;

    // 0x140f8ee86: mov rcx, rdx
    rcx = v4068;

    // 0x140f8ee89: shr rcx, 0x3c
    rcx = t100;

    // 0x140f8ee8d: mov r12, rdx
    r12 = v4068;

    // 0x140f8ee90: shr r12, 0x20
    r12 = t101;

    // 0x140f8ee94: shr r12, cl
    r12 = t102;

    // 0x140f8ee97: xor r12, rdx
    r12 = t103;

    // 0x140f8eea4: mov r13, r8
    r13 = v4050;

    // 0x140f8eea7: xor r13, rsi
    r13 = t104;

    // 0x140f8eeaa: imul r13, rsi
    r13 = t105;

    // 0x140f8eeae: mov rcx, r13
    rcx = v4115;

    // 0x140f8eeb1: shr rcx, 0x3c
    rcx = t106;

    // 0x140f8eeb5: mov rdx, r13
    rdx = v4115;

    // 0x140f8eeb8: shr rdx, 0x20
    rdx = t107;

    // 0x140f8eebc: shr rdx, cl
    rdx = t108;

    // 0x140f8eebf: imul r12, rax
    r12 = t109;

    // 0x140f8eec3: xor rdx, r13
    rdx = t110;

    // 0x140f8eec6: imul rdx, rsi
    rdx = t111;

    // 0x140f8eeca: xor rdx, r12
    rdx = t112;

    // 0x140f8eed7: mov rsi, r8
    rsi = v4050;

    // 0x140f8eeda: xor rsi, rax
    rsi = t113;

    // 0x140f8eedd: imul rsi, rax
    rsi = t114;

    // 0x140f8eee1: mov rcx, rsi
    rcx = v4177;

    // 0x140f8eee4: shr rcx, 0x3c
    rcx = t115;

    // 0x140f8eee8: mov r13, rsi
    r13 = v4177;

    // 0x140f8eeeb: shr r13, 0x20
    r13 = t116;

    // 0x140f8eeef: shr r13, cl
    r13 = t117;

    // 0x140f8eefc: xor rcx, rdx
    rcx = t118;

    // 0x140f8eeff: xor r13, rsi
    r13 = t119;

    // 0x140f8ef02: imul r13, rax
    r13 = t120;

    // 0x140f8ef06: xor r13, r12
    r13 = t121;

    // 0x140f8ef13: xor rax, r13
    rax = t122;

    // 0x140f8ef16: or rax, rcx
    rax = t123;

    // 0x140f8ef23: xor r8, rdx
    r8 = t124;

    // 0x140f8ef26: imul r8, rdx
    r8 = t125;

    // 0x140f8ef2a: mov rcx, r8
    rcx = v4258;

    // 0x140f8ef2d: shr rcx, 0x3c
    rcx = t126;

    // 0x140f8ef31: mov rsi, r8
    rsi = v4258;

    // 0x140f8ef34: shr rsi, 0x20
    rsi = t127;

    // 0x140f8ef38: shr rsi, cl
    rsi = t128;

    // 0x140f8ef3b: xor rsi, r8
    rsi = t129;

    // 0x140f8ef3e: imul rsi, rdx
    rsi = t130;

    // 0x140f8ef42: xor rsi, r12
    rsi = t131;

    // 0x140f8ef4f: xor rcx, rsi
    rcx = t132;

    // 0x140f8ef52: and r10b, r11b
    r10 = t133;

    // 0x140f8ef55: add r10b, bl
    r10 = t134;

    // 0x140f8ef58: and r10b, 2
    r10 = t135;

    // 0x140f8ef5c: shr r10b, 1
    r10 = t136;

    // 0x140f8ef5f: xor r10b, 1
    r10 = t137;

    // 0x140f8ef65: or rcx, rax
    rcx = t138;

    // 0x140f8ef68: setne dl
    rdx = t139;

    // 0x140f8ef6b: movzx eax, r10b
    rax = t140;

    // 0x140f8ef6f: and eax, edx
    rax = t141;

    // 0x140f8ef78: imul r15, rax
    r15 = t142;

    // 0x140f8ef83: sub rax, r9
    rax = t143;

    // 0x140f8ef86: lea rcx, [r15 + r9]
    rcx = t144;

    // 0x140f8ef8a: sub rax, r15
    rax = t145;

    // 0x140f8ef8d: mov r15, rax
    r15 = v4405;

    // 0x140f8ef9a: mov r14, qword ptr [rbp - 8]
    r14 = v2844;

    // 0x140f8efa1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2887;

    // 0x140f8efa5: mov rax, rbx
    rax = v4426;

    // 0x140f8efb8: mov r12, qword ptr [rbp - 0x20]
    r12 = v2883;

    // 0x140f8efbc: imul rdx, r12
    rdx = v4440;

    // 0x140f8efc0: mov r9, qword ptr [rbp - 0x28]
    r9 = v2831;

    // 0x140f8eff4: imul r15, r12
    r15 = v4413;

    // 0x140f8f007: imul rax, r12
    rax = v4500;

    // 0x140f8f01f: mov r11, r8
    r11 = v4550;

    // 0x140f8f046: mov rcx, rbx
    rcx = v4426;

    // 0x140f8f049: mov rsi, rbx
    rsi = v4426;

    // 0x140f8f069: add r10, rdx
    r10 = v4638;

    // 0x140f8f0aa: imul rdx, r12
    rdx = v4686;

    // 0x140f8f0be: mov rcx, rax
    rcx = v4726;

    // 0x140f8f0ce: mov r15, r14
    r15 = v4417;

    // 0x140f8f0d9: mov rdx, rcx
    rdx = v4733;

    // 0x140f8f0dc: mov rcx, rsi
    rcx = v4602;

    // 0x140f8f0f8: imul rax, rcx
    rax = v4767;

    // 0x140f8f0ff: mov r14, rdx
    r14 = v4790;

    // 0x140f8f10c: mov r11, qword ptr [rbp - 0x78]
    r11 = v2996;

    // 0x140f8f110: mov r9, r11
    r9 = v4802;

    // 0x140f8f113: xor r9, rdx
    r9 = t146;

    // 0x140f8f116: imul r9, rdx
    r9 = t147;

    // 0x140f8f11a: mov rcx, r9
    rcx = v4813;

    // 0x140f8f11d: shr rcx, 0x3c
    rcx = t148;

    // 0x140f8f121: mov rsi, r9
    rsi = v4813;

    // 0x140f8f124: shr rsi, 0x20
    rsi = t149;

    // 0x140f8f128: shr rsi, cl
    rsi = t150;

    // 0x140f8f135: xor rsi, r9
    rsi = t151;

    // 0x140f8f138: imul rsi, rdx
    rsi = t152;

    // 0x140f8f146: mov rdx, r11
    rdx = v4802;

    // 0x140f8f149: xor rdx, rax
    rdx = t153;

    // 0x140f8f14c: imul rdx, rax
    rdx = t154;

    // 0x140f8f150: mov rcx, rdx
    rcx = v4883;

    // 0x140f8f153: shr rcx, 0x3c
    rcx = t155;

    // 0x140f8f157: mov r9, rdx
    r9 = v4883;

    // 0x140f8f15a: shr r9, 0x20
    r9 = t156;

    // 0x140f8f15e: shr r9, cl
    r9 = t157;

    // 0x140f8f161: xor r9, rdx
    r9 = t158;

    // 0x140f8f164: imul r9, rax
    r9 = t159;

    // 0x140f8f181: imul r8, rdx
    r8 = v4936;

    // 0x140f8f189: xor rsi, r9
    rsi = t160;

    // 0x140f8f199: add rax, rsi
    rax = t161;

    // 0x140f8f1a6: mov r14, r11
    r14 = v4802;

    // 0x140f8f1a9: xor r11, rsi
    r11 = t162;

    // 0x140f8f1ac: imul r11, rsi
    r11 = t163;

    // 0x140f8f1b0: mov rcx, r11
    rcx = v4989;

    // 0x140f8f1b3: shr rcx, 0x3c
    rcx = t164;

    // 0x140f8f1b7: mov r15, r11
    r15 = v4989;

    // 0x140f8f1ba: shr r15, 0x20
    r15 = t165;

    // 0x140f8f1be: shr r15, cl
    r15 = t166;

    // 0x140f8f1c1: xor r15, r11
    r15 = t167;

    // 0x140f8f1c4: imul r15, rsi
    r15 = t168;

    // 0x140f8f1c8: xor r15, r9
    r15 = t169;

    // 0x140f8f1d5: xor rsi, r15
    rsi = t170;

    // 0x140f8f1e2: mov r12, r14
    r12 = v4980;

    // 0x140f8f1e5: xor r12, r15
    r12 = t171;

    // 0x140f8f1e8: imul r12, r15
    r12 = t172;

    // 0x140f8f1ec: mov rcx, r12
    rcx = v5056;

    // 0x140f8f1ef: shr rcx, 0x3c
    rcx = t173;

    // 0x140f8f1f3: mov r11, r12
    r11 = v5056;

    // 0x140f8f1f6: shr r11, 0x20
    r11 = t174;

    // 0x140f8f1fa: shr r11, cl
    r11 = t175;

    // 0x140f8f1fd: xor r11, r12
    r11 = t176;

    // 0x140f8f200: imul r11, r15
    r11 = t177;

    // 0x140f8f204: xor r11, r9
    r11 = t178;

    // 0x140f8f211: mov r12, r14
    r12 = v4980;

    // 0x140f8f214: xor r12, r15
    r12 = t179;

    // 0x140f8f217: imul r12, r15
    r12 = t180;

    // 0x140f8f21b: mov rcx, r12
    rcx = v5114;

    // 0x140f8f21e: shr rcx, 0x3c
    rcx = t181;

    // 0x140f8f222: mov r13, r12
    r13 = v5114;

    // 0x140f8f225: shr r13, 0x20
    r13 = t182;

    // 0x140f8f229: shr r13, cl
    r13 = t183;

    // 0x140f8f236: xor rcx, r11
    rcx = t184;

    // 0x140f8f239: or rcx, rsi
    rcx = t185;

    // 0x140f8f23c: xor r13, r12
    r13 = t186;

    // 0x140f8f23f: imul r13, r15
    r13 = t187;

    // 0x140f8f243: xor r13, r9
    r13 = t188;

    // 0x140f8f250: xor rsi, r13
    rsi = t189;

    // 0x140f8f25d: mov r13, rdx
    r13 = v4925;

    // 0x140f8f260: imul r13, r9
    r13 = v5186;

    // 0x140f8f267: or rsi, rcx
    rsi = t190;

    // 0x140f8f27f: sete r9b
    r9 = t191;

    // 0x140f8f283: mov r11, r9
    r11 = v5223;

    // 0x140f8f290: mov r15, qword ptr [rbp - 0x38]
    r15 = v3074;

    // 0x140f8f294: mov rdi, r15
    rdi = v5229;

    // 0x140f8f297: xor rdi, rsi
    rdi = t192;

    // 0x140f8f29a: imul rdi, rsi
    rdi = t193;

    // 0x140f8f29e: mov rcx, rdi
    rcx = v5240;

    // 0x140f8f2a1: shr rcx, 0x3c
    rcx = t194;

    // 0x140f8f2a5: mov r9, rdi
    r9 = v5240;

    // 0x140f8f2a8: shr r9, 0x20
    r9 = t195;

    // 0x140f8f2ac: shr r9, cl
    r9 = t196;

    // 0x140f8f2bd: and r11d, dword ptr [rbp - 0x20]
    r11 = t197;

    // 0x140f8f2c1: mov rdx, r11
    rdx = v5283;

    // 0x140f8f2c8: xor r9, rdi
    r9 = t198;

    // 0x140f8f2cb: imul r9, rsi
    r9 = t199;

    // 0x140f8f2d9: mov r10, r15
    r10 = v5229;

    // 0x140f8f2dc: xor r10, rsi
    r10 = t200;

    // 0x140f8f2df: imul r10, rsi
    r10 = t201;

    // 0x140f8f2e3: mov rcx, r10
    rcx = v5325;

    // 0x140f8f2e6: shr rcx, 0x3c
    rcx = t202;

    // 0x140f8f2ea: mov rdi, r10
    rdi = v5325;

    // 0x140f8f2ed: shr rdi, 0x20
    rdi = t203;

    // 0x140f8f2f1: shr rdi, cl
    rdi = t204;

    // 0x140f8f2f4: xor rdi, r10
    rdi = t205;

    // 0x140f8f2f7: imul rdi, rsi
    rdi = t206;

    // 0x140f8f2fb: xor r9, rdi
    r9 = t207;

    // 0x140f8f308: mov r10, r15
    r10 = v5229;

    // 0x140f8f30b: xor r10, rsi
    r10 = t208;

    // 0x140f8f30e: imul r10, rsi
    r10 = t209;

    // 0x140f8f312: mov rcx, r10
    rcx = v5383;

    // 0x140f8f315: shr rcx, 0x3c
    rcx = t210;

    // 0x140f8f319: mov r11, r10
    r11 = v5383;

    // 0x140f8f31c: shr r11, 0x20
    r11 = t211;

    // 0x140f8f320: shr r11, cl
    r11 = t212;

    // 0x140f8f32d: xor rcx, r9
    rcx = t213;

    // 0x140f8f330: xor r11, r10
    r11 = t214;

    // 0x140f8f333: imul r11, rsi
    r11 = t215;

    // 0x140f8f337: xor r11, rdi
    r11 = t216;

    // 0x140f8f344: xor rsi, r11
    rsi = t217;

    // 0x140f8f347: imul rax, rdx
    rax = t218;

    // 0x140f8f34f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4582;

    // 0x140f8f358: sub r8, rax
    r8 = t219;

    // 0x140f8f365: add r10, r8
    r10 = t220;

    // 0x140f8f368: mov r14, r8
    r14 = v5474;

    // 0x140f8f376: or rsi, rcx
    rsi = t221;

    // 0x140f8f379: sete bl
    rbx = t222;

    // 0x140f8f386: mov r9, r15
    r9 = v5229;

    // 0x140f8f389: xor r9, rsi
    r9 = t223;

    // 0x140f8f38c: imul r9, rsi
    r9 = t224;

    // 0x140f8f390: mov rcx, r9
    rcx = v5531;

    // 0x140f8f393: shr rcx, 0x3c
    rcx = t225;

    // 0x140f8f397: mov r11, r9
    r11 = v5531;

    // 0x140f8f39a: shr r11, 0x20
    r11 = t226;

    // 0x140f8f39e: shr r11, cl
    r11 = t227;

    // 0x140f8f3a3: xor r11, r9
    r11 = t228;

    // 0x140f8f3a6: imul r11, rsi
    r11 = t229;

    // 0x140f8f3aa: xor r11, rdi
    r11 = t230;

    // 0x140f8f3bc: sete sil
    rsi = t231;

    // 0x140f8f3c0: mov rax, rsi
    rax = v5602;

    // 0x140f8f3cd: mov r8, r15
    r8 = v5229;

    // 0x140f8f3d0: xor r8, rsi
    r8 = t232;

    // 0x140f8f3d3: imul r8, rsi
    r8 = t233;

    // 0x140f8f3d7: mov rcx, r8
    rcx = v5617;

    // 0x140f8f3da: shr rcx, 0x3c
    rcx = t234;

    // 0x140f8f3de: mov r9, r8
    r9 = v5617;

    // 0x140f8f3e1: shr r9, 0x20
    r9 = t235;

    // 0x140f8f3e5: shr r9, cl
    r9 = t236;

    // 0x140f8f3f1: xor r9, r8
    r9 = t237;

    // 0x140f8f3f4: imul r9, rsi
    r9 = t238;

    // 0x140f8f3f8: xor r9, rdi
    r9 = t239;

    // 0x140f8f3fb: add r9, r14
    r9 = t240;

    // 0x140f8f3fe: sub r9, r10
    r9 = v5684;

    // 0x140f8f40b: add r8, r9
    r8 = t241;

    // 0x140f8f41a: mov rdi, r14
    rdi = v5492;

    // 0x140f8f41d: sub rdi, rax
    rdi = v5727;

    // 0x140f8f42a: mov r12, qword ptr [rbp - 0x80]
    r12 = v3035;

    // 0x140f8f42e: mov rbx, r12
    rbx = v5739;

    // 0x140f8f431: xor rbx, r11
    rbx = v5737;

    // 0x140f8f438: mov rcx, rbx
    rcx = v5750;

    // 0x140f8f43f: mov r15, rbx
    r15 = v5750;

    // 0x140f8f453: add r9, rdi
    r9 = t242;

    // 0x140f8f467: mov rbx, r12
    rbx = v5739;

    // 0x140f8f46a: xor rbx, r11
    rbx = v5800;

    // 0x140f8f471: mov rcx, rbx
    rcx = v5811;

    // 0x140f8f478: mov rdi, rbx
    rdi = v5811;

    // 0x140f8f496: mov rbx, r12
    rbx = v5739;

    // 0x140f8f499: mov rdx, r12
    rdx = v5739;

    // 0x140f8f49c: xor rbx, r11
    rbx = v5858;

    // 0x140f8f4a3: mov rcx, rbx
    rcx = v5871;

    // 0x140f8f4aa: mov r12, rbx
    r12 = v5871;

    // 0x140f8f4dd: mov rsi, qword ptr [rbp - 8]
    rsi = v2844;

    // 0x140f8f500: mov r11, rdx
    r11 = v5862;

    // 0x140f8f503: xor r11, rdi
    r11 = v5975;

    // 0x140f8f50a: mov rcx, r11
    rcx = v5986;

    // 0x140f8f511: mov r12, r11
    r12 = v5986;

    // 0x140f8f53a: mov r12, rdi
    r12 = v6057;

    // 0x140f8f547: mov r11, rdx
    r11 = v5862;

    // 0x140f8f54a: xor r11, rdi
    r11 = v6061;

    // 0x140f8f551: mov rcx, r11
    rcx = v6072;

    // 0x140f8f558: mov rdx, r11
    rdx = v6072;

    // 0x140f8f576: add r14, rdx
    r14 = t243;

    // 0x140f8f579: sub r14, r10
    r14 = v6139;

    // 0x140f8f57c: sub r14, r8
    r14 = v6147;

    // 0x140f8f57f: sub r14, r9
    r14 = v6155;

    // 0x140f8f58c: add rcx, r14
    rcx = t244;

    // 0x140f8f596: add r13, qword ptr [rbp - 0x50]
    r13 = t245;

    // 0x140f8f59a: add r13, qword ptr [rbp - 0x18]
    r13 = v6189;

    // 0x140f8f59e: add r13, r9
    r13 = v6197;

    // 0x140f8f5ab: add rax, r13
    rax = t246;

    // 0x140f8f5b9: add rax, rcx
    rax = v6215;

    // 0x140f8f5da: mov r10, qword ptr [rbp - 0x28]
    r10 = v2831;

    // 0x140f8f5de: mov rdx, r10
    rdx = v6275;

    // 0x140f8f5e1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2818;

    // 0x140f8f5e8: sub rdx, r15
    rdx = t247;

    // 0x140f8f5eb: add rdx, rcx
    rdx = t248;

    // 0x140f8f615: mov r8, qword ptr [rbp - 0x30]
    r8 = v2805;

    // 0x140f8f619: imul rdi, r8
    rdi = t249;

    // 0x140f8f61d: add r8, rcx
    r8 = t250;

    // 0x140f8f620: add rdi, rcx
    rdi = t251;

    // 0x140f8f623: mov r11, qword ptr [rbp - 0x10]
    r11 = v5283;

    // 0x140f8f627: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4925;

    // 0x140f8f62b: or r11, rbx
    r11 = t252;

    // 0x140f8f62e: imul rsi, r11
    rsi = t253;

    // 0x140f8f632: sub r8, rax
    r8 = t254;

    // 0x140f8f635: sub r8, rsi
    r8 = t255;

    // 0x140f8f638: sub rdi, rax
    rdi = t256;

    // 0x140f8f63b: sub rdi, rsi
    rdi = t257;

    // 0x140f8f641: add rax, rsi
    rax = t258;

    // 0x140f8f644: mov r13, qword ptr [rbp - 0x38]
    r13 = v5648;

    // 0x140f8f648: mov r9, r13
    r9 = v6412;

    // 0x140f8f64b: mov r14, qword ptr [rbp - 0x68]
    r14 = v5494;

    // 0x140f8f64f: or r9, r14
    r9 = v6416;

    // 0x140f8f65a: sub rdi, r8
    rdi = v6388;

    // 0x140f8f65d: add rax, r8
    rax = v6404;

    // 0x140f8f66a: add rcx, rax
    rcx = t259;

    // 0x140f8f66d: mov rax, r12
    rax = v6103;

    // 0x140f8f670: or rax, qword ptr [rbp - 0x20]
    rax = v5949;

    // 0x140f8f678: mov r12, rax
    r12 = v6468;

    // 0x140f8f67b: add rcx, rdi
    rcx = v6458;

    // 0x140f8f68f: mov rdi, qword ptr [rbp - 8]
    rdi = v2844;

    // 0x140f8f6a3: xor r8, qword ptr [rbp - 0x40]
    r8 = t260;

    // 0x140f8f6a7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2908;

    // 0x140f8f6b1: add r8, rsi
    r8 = t261;

    // 0x140f8f6be: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2983;

    // 0x140f8f6c5: imul rax, rcx
    rax = t262;

    // 0x140f8f6c9: add rcx, rsi
    rcx = t263;

    // 0x140f8f6cc: add rax, rsi
    rax = t264;

    // 0x140f8f6d3: imul r8, r11
    r8 = t265;

    // 0x140f8f6d7: sub rcx, r8
    rcx = t266;

    // 0x140f8f6da: sub rax, r8
    rax = t267;

    // 0x140f8f6dd: add r8, qword ptr [rbp - 0x48]
    r8 = t268;

    // 0x140f8f6e5: sub rax, rcx
    rax = v6593;

    // 0x140f8f6e8: add r8, rcx
    r8 = v6601;

    // 0x140f8f6ef: add r8, rax
    r8 = v6621;

    // 0x140f8f6fc: add rax, rdx
    rax = t269;

    // 0x140f8f6ff: imul rax, r11
    rax = t270;

    // 0x140f8f70d: imul rcx, r15
    rcx = t271;

    // 0x140f8f711: sub rcx, rax
    rcx = t272;

    // 0x140f8f714: mov rsi, r14
    rsi = v6416;

    // 0x140f8f71b: add rcx, rax
    rcx = v6651;

    // 0x140f8f728: imul r9, r15
    r9 = t273;

    // 0x140f8f72c: lea rax, [rcx + r15]
    rax = t274;

    // 0x140f8f730: sub r9, rcx
    r9 = t275;

    // 0x140f8f733: neg rcx
    rcx = t276;

    // 0x140f8f736: mov r14, r13
    r14 = v6412;

    // 0x140f8f73d: add rax, rcx
    rax = v6689;

    // 0x140f8f740: sub r9, rcx
    r9 = v6691;

    // 0x140f8f747: add r9, rax
    r9 = v6713;

    // 0x140f8f75b: mov r15, rdi
    r15 = v6502;

    // 0x140f8f75e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3022;

    // 0x140f8f765: sub rcx, r10
    rcx = t277;

    // 0x140f8f768: sub rcx, rax
    rcx = t278;

    // 0x140f8f76b: mov rdx, rcx
    rdx = v6773;

    // 0x140f8f778: add rcx, rdx
    rcx = t279;

    // 0x140f8f77b: or rbx, rsi
    rbx = v6351;

    // 0x140f8f77e: mov r11, rsi
    r11 = v6669;

    // 0x140f8f781: or rbx, qword ptr [rbp - 0x10]
    rbx = t280;

    // 0x140f8f785: or rbx, r12
    rbx = v6802;

    // 0x140f8f788: or rbx, r13
    rbx = v6809;

    // 0x140f8f78b: imul rbx, rcx
    rbx = t281;

    // 0x140f8f79f: add rcx, rbx
    rcx = t282;

    // 0x140f8f7a6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3411;

    // 0x140f8f7b7: and r9, rax
    r9 = t283;

    // 0x140f8f7ba: mov rax, qword ptr [rbp - 0xd8]
    rax = v3492;

    // 0x140f8f7c1: shl rax, 0x28
    rax = t284;

    // 0x140f8f7c5: or r9, rax
    r9 = t285;

    // 0x140f8f7c8: mov rax, qword ptr [rbp - 0x100]
    rax = v3288;

    // 0x140f8f7cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3210;

    // 0x140f8f7d6: add ecx, eax
    rcx = t286;

    // 0x140f8f7d8: add ecx, 2
    rcx = t287;

    // 0x140f8f7e0: and ecx, eax
    rcx = t288;

    // 0x140f8f7ec: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2996;

    // 0x140f8f7f0: imul rax, rdi
    rax = t289;

    // 0x140f8f7f8: add rax, rdi
    rax = v6925;

    // 0x140f8f803: mov ebx, dword ptr [rbp - 0x5c]
    rbx = t67;

    // 0x140f8f806: mov edx, ebx
    rdx = t67;

    // 0x140f8f808: adc dx, 0
    rdx = t290;

    // 0x140f8f80c: mov eax, edx
    rax = t291;

    // 0x140f8f80e: shl eax, 0xa
    rax = t292;

    // 0x140f8f811: or eax, ecx
    rax = t293;

    // 0x140f8f818: seta sil
    rsi = t294;

    // 0x140f8f826: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4842;

    // 0x140f8f830: shl esi, 0x14
    rsi = t295;

    // 0x140f8f833: and eax, 0x1ffff
    rax = t296;

    // 0x140f8f838: or eax, esi
    rax = t297;

    // 0x140f8f83a: sub rax, r9
    rax = t298;

    // 0x140f8f83d: imul rax, qword ptr [rbp - 0xc8]
    rax = t299;

    // 0x140f8f845: add rax, r9
    rax = t300;

    // 0x140f8f848: mov r9, qword ptr [rbp - 0x80]
    r9 = v3035;

    // 0x140f8f84c: mov rdx, r9
    rdx = v7060;

    // 0x140f8f84f: sub rdx, rax
    rdx = t301;

    // 0x140f8f852: mov r13, qword ptr [rbp - 0x30]
    r13 = v6353;

    // 0x140f8f856: imul r13, rdx
    r13 = t302;

    // 0x140f8f85a: mov rsi, rdi
    rsi = v6925;

    // 0x140f8f85d: sub rsi, rax
    rsi = t303;

    // 0x140f8f860: sub rsi, r13
    rsi = t304;

    // 0x140f8f867: mov rdi, rsi
    rdi = v7096;

    // 0x140f8f86a: mov r10, r14
    r10 = v6707;

    // 0x140f8f86d: mov rsi, r14
    rsi = v6707;

    // 0x140f8f877: or rsi, r12
    rsi = v6479;

    // 0x140f8f87a: sub rdx, r13
    rdx = t305;

    // 0x140f8f87d: sub rdx, rdi
    rdx = v7124;

    // 0x140f8f884: add r13, rax
    r13 = t306;

    // 0x140f8f887: add r13, rdi
    r13 = v7144;

    // 0x140f8f88a: add r13, rdx
    r13 = v7152;

    // 0x140f8f88d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3061;

    // 0x140f8f894: mov rax, rsi
    rax = v7168;

    // 0x140f8f8b5: add rdx, rsi
    rdx = v7182;

    // 0x140f8f8b8: mov rax, r15
    rax = v6761;

    // 0x140f8f8c5: or r14, qword ptr [rbp - 0xc0]
    r14 = v4550;

    // 0x140f8f8cc: or r14, r10
    r14 = v7207;

    // 0x140f8f8cf: or r14, r12
    r14 = v7214;

    // 0x140f8f8d2: imul r14, rdx
    r14 = v7186;

    // 0x140f8f8de: mov r12, r9
    r12 = v7060;

    // 0x140f8f8e1: mov rdi, r9
    rdi = v7060;

    // 0x140f8f8e7: mov rdx, r9
    rdx = v7060;

    // 0x140f8f8f8: mov rax, r11
    rax = v7269;

    // 0x140f8f906: mov r15, rsi
    r15 = v7282;

    // 0x140f8f918: add r15, rcx
    r15 = v7295;

    // 0x140f8f91b: mov r9, r15
    r9 = v7310;

    // 0x140f8f91e: add r15, rax
    r15 = v7275;

    // 0x140f8f929: add rax, rax
    rax = v7330;

    // 0x140f8f931: add rcx, r15
    rcx = v7345;

    // 0x140f8f934: mov r10, rcx
    r10 = v7347;

    // 0x140f8f937: sub rcx, rax
    rcx = v7347;

    // 0x140f8f98d: mov rdx, rax
    rdx = v7374;

    // 0x140f8f9bb: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x140f8f9c2: mov r9, qword ptr [rbp - 0x18]
    r9 = v6238;

    // 0x140f8f9ca: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6481;

    // 0x140f8f9db: mov r8, qword ptr [rbp - 0x40]
    r8 = v6935;

    // 0x140f8f9e4: mov r8, qword ptr [rbp - 0x48]
    r8 = v6733;

    // 0x140f8f9f0: mov r8, qword ptr [rbp - 0x28]
    r8 = v6845;

    // 0x140f8fa1a: mov rax, qword ptr [rbp - 0xb8]
    rax = v5210;

    // 0x140f8fa27: imul rcx, qword ptr [rbp - 0x30]
    rcx = t307;

    // 0x140f8fa2c: add rcx, rax
    rcx = t308;

    // 0x140f8fa39: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3087;

    // 0x140f8fa40: imul rax, rdx
    rax = t309;

    // 0x140f8fa44: sub rdx, rcx
    rdx = t310;

    // 0x140f8fa4c: sub rax, rcx
    rax = t311;

    // 0x140f8fa4f: sub rax, rdx
    rax = v7761;

    // 0x140f8fa52: add rdx, rcx
    rdx = v7733;

    // 0x140f8fa55: mov r10, qword ptr [rbp - 0x98]
    r10 = v6479;

    // 0x140f8fa60: add rdx, rax
    rdx = v7777;

    // 0x140f8fa75: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5949;

    // 0x140f8fa95: add rdx, rcx
    rdx = v7824;

    // 0x140f8faa4: add rax, qword ptr [rbp - 0x90]
    rax = v2792;

    // 0x140f8fab8: add rcx, rdx
    rcx = v7856;

    // 0x140f8fadf: mov rax, qword ptr [rbp - 0x70]
    rax = v4925;

    // 0x140f8fae3: imul rdi, rax
    rdi = v7895;

    // 0x140f8fae7: imul rsi, rax
    rsi = v7887;

    // 0x140f8faf8: imul rax, qword ptr [rbp - 0x10]
    rax = t312;

    // 0x140f8fafd: sub rsi, rax
    rsi = t313;

    // 0x140f8fb0a: add rcx, rsi
    rcx = t314;

    // 0x140f8fb12: sub rsi, rcx
    rsi = v7921;

    // 0x140f8fb1f: add rdx, rsi
    rdx = t315;

    // 0x140f8fb27: sub rsi, rdx
    rsi = v7943;

    // 0x140f8fb2a: mov r8, rsi
    r8 = v7965;

    // 0x140f8fb37: add rsi, r8
    rsi = t316;

    // 0x140f8fb45: add rdi, rax
    rdi = t317;

    // 0x140f8fb48: add rdi, rcx
    rdi = v7997;

    // 0x140f8fb4b: mov rax, rdi
    rax = v8005;

    // 0x140f8fb4e: add rax, rdx
    rax = v8013;

    // 0x140f8fb51: add rax, rsi
    rax = v8015;

    // 0x140f8fb54: mov rcx, rax
    rcx = v8023;

    // 0x140f8fb61: add rax, rcx
    rax = t318;

    // 0x140f8fb64: add rax, r9
    rax = t319;

    // 0x140f8fb6e: pop rbp
    rbp = v2057;

    // 0x140390edf: mov rsp, r12
    rsp = v7580;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6633;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7619;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7632;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7645;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7160;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7232;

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
    rdx = v7791;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026dc3: mov rsi, rcx
    rsi = v8077;

    // 0x140026dd0: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140026dda: mov r10, r8
    r10 = v8083;

    // 0x140026ddd: imul r10, r9
    r10 = t320;

    // 0x140026de1: mov rbx, r10
    rbx = v8219;

    // 0x140026de4: shr rbx, 0x20
    rbx = t321;

    // 0x140026de8: mov rcx, r10
    rcx = v8219;

    // 0x140026deb: shr rcx, 0x3c
    rcx = t322;

    // 0x140026def: shr rbx, cl
    rbx = t323;

    // 0x140026df2: xor rbx, r10
    rbx = t324;

    // 0x140026df5: imul rbx, r9
    rbx = t325;

    // 0x140026df9: xor rbx, r8
    rbx = t326;

    // 0x140026dff: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140026e12: imul rcx, rbx
    rcx = t327;

    // 0x140026e20: xor rdi, r8
    rdi = t328;

    // 0x140026e23: xor rdi, rcx
    rdi = t329;

    // 0x140026e26: imul rbx, rax
    rbx = t330;

    // 0x140026e31: sub rax, rbx
    rax = t331;

    // 0x140026e34: mov rcx, rdi
    rcx = v8294;

    // 0x140026e37: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t332;
    *(uint8_t*)0x7fff001fee4e = t333;
    *(uint8_t*)0x7fff001fee4d = t334;
    *(uint8_t*)0x7fff001fee4c = t335;
    *(uint8_t*)0x7fff001fee4b = t336;
    *(uint8_t*)0x7fff001fee4a = t337;
    *(uint8_t*)0x7fff001fee49 = t338;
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
    *(uint8_t*)0x7fff001fee77 = t339;
    *(uint8_t*)0x7fff001fee76 = t340;
    *(uint8_t*)0x7fff001fee75 = t341;
    *(uint8_t*)0x7fff001fee74 = t342;
    *(uint8_t*)0x7fff001fee73 = t343;
    *(uint8_t*)0x7fff001fee72 = t344;
    *(uint8_t*)0x7fff001fee71 = t345;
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
    *(uint8_t*)0x7fff001fee97 = t346;
    *(uint8_t*)0x7fff001fee96 = t347;
    *(uint8_t*)0x7fff001fee95 = t348;
    *(uint8_t*)0x7fff001fee94 = t349;
    *(uint8_t*)0x7fff001fee93 = t350;
    *(uint8_t*)0x7fff001fee92 = t351;
    *(uint8_t*)0x7fff001fee91 = t352;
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
    *(uint8_t*)0x7fff001feecf = t353;
    *(uint8_t*)0x7fff001feece = t354;
    *(uint8_t*)0x7fff001feecd = t355;
    *(uint8_t*)0x7fff001feecc = t356;
    *(uint8_t*)0x7fff001feecb = t357;
    *(uint8_t*)0x7fff001feeca = t358;
    *(uint8_t*)0x7fff001feec9 = t359;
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
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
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
    *(uint8_t*)0x7fff001fef2f = t367;
    *(uint8_t*)0x7fff001fef2e = t368;
    *(uint8_t*)0x7fff001fef2d = t369;
    *(uint8_t*)0x7fff001fef2c = t370;
    *(uint8_t*)0x7fff001fef2b = t371;
    *(uint8_t*)0x7fff001fef2a = t372;
    *(uint8_t*)0x7fff001fef29 = t373;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t374;
    *(uint8_t*)0x7fff001fef3e = t375;
    *(uint8_t*)0x7fff001fef3d = t376;
    *(uint8_t*)0x7fff001fef3c = t377;
    *(uint8_t*)0x7fff001fef3b = t378;
    *(uint8_t*)0x7fff001fef3a = t379;
    *(uint8_t*)0x7fff001fef39 = t380;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t381;
    *(uint8_t*)0x7fff001fef46 = t382;
    *(uint8_t*)0x7fff001fef45 = t383;
    *(uint8_t*)0x7fff001fef44 = t384;
    *(uint8_t*)0x7fff001fef43 = t385;
    *(uint8_t*)0x7fff001fef42 = t386;
    *(uint8_t*)0x7fff001fef41 = t387;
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
    *(uint8_t*)0x7fff001fef67 = t388;
    *(uint8_t*)0x7fff001fef66 = t389;
    *(uint8_t*)0x7fff001fef65 = t390;
    *(uint8_t*)0x7fff001fef64 = t391;
    *(uint8_t*)0x7fff001fef63 = t392;
    *(uint8_t*)0x7fff001fef62 = t393;
    *(uint8_t*)0x7fff001fef61 = t394;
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
    *(uint8_t*)0x7fff001fef97 = t395;
    *(uint8_t*)0x7fff001fef96 = t396;
    *(uint8_t*)0x7fff001fef95 = t397;
    *(uint8_t*)0x7fff001fef94 = t398;
    *(uint8_t*)0x7fff001fef93 = t399;
    *(uint8_t*)0x7fff001fef92 = t400;
    *(uint8_t*)0x7fff001fef91 = t401;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t402;
    *(uint8_t*)0x7fff001fef9e = t403;
    *(uint8_t*)0x7fff001fef9d = t404;
    *(uint8_t*)0x7fff001fef9c = t405;
    *(uint8_t*)0x7fff001fef9b = t406;
    *(uint8_t*)0x7fff001fef9a = t407;
    *(uint8_t*)0x7fff001fef99 = t408;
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
    *(uint8_t*)0x7fff001fefb7 = t409;
    *(uint8_t*)0x7fff001fefb6 = t410;
    *(uint8_t*)0x7fff001fefb5 = t411;
    *(uint8_t*)0x7fff001fefb4 = t412;
    *(uint8_t*)0x7fff001fefb3 = t413;
    *(uint8_t*)0x7fff001fefb2 = t414;
    *(uint8_t*)0x7fff001fefb1 = t415;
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

    // 0x1403e1b13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426a1e00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426a1e11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f8eb0d: push rbp
    *(uint8_t*)0x7fff001fee37 = t388;
    *(uint8_t*)0x7fff001fee36 = t389;
    *(uint8_t*)0x7fff001fee35 = t390;
    *(uint8_t*)0x7fff001fee34 = t391;
    *(uint8_t*)0x7fff001fee33 = t392;
    *(uint8_t*)0x7fff001fee32 = t393;
    *(uint8_t*)0x7fff001fee31 = t394;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f8eb1c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xbd;
    *(uint8_t*)0x7fff001feda6 = 0x61;
    *(uint8_t*)0x7fff001feda5 = 0x76;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0xdc;
    *(uint8_t*)0x7fff001feda2 = 0x30;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140f8eb28: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t416;
    *(uint8_t*)0x7fff001fee06 = t417;
    *(uint8_t*)0x7fff001fee05 = t418;
    *(uint8_t*)0x7fff001fee04 = t419;
    *(uint8_t*)0x7fff001fee03 = t420;
    *(uint8_t*)0x7fff001fee02 = t421;
    *(uint8_t*)0x7fff001fee01 = t422;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140f8eb34: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t423;
    *(uint8_t*)0x7fff001fed66 = t424;
    *(uint8_t*)0x7fff001fed65 = t425;
    *(uint8_t*)0x7fff001fed64 = t426;
    *(uint8_t*)0x7fff001fed63 = t427;
    *(uint8_t*)0x7fff001fed62 = t428;
    *(uint8_t*)0x7fff001fed61 = t429;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140f8eb43: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x140f8eb4f: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x140f8eb6d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xabb714486cfce6c;

    // 0x140f8eb7e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2887;

    // 0x140f8eb8f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5;
    *(uint8_t*)0x7fff001fed46 = 0x11;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0xed;
    *(uint8_t*)0x7fff001fed42 = 0x4d;
    *(uint8_t*)0x7fff001fed41 = 0x55;
    *(uint64_t*)0x7fff001fed40 = v2908;

    // 0x140f8eb9e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2883;

    // 0x140f8ebb2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2954;

    // 0x140f8ebb6: mov ebx, esi
    *(bytes<0>*)<sym> = t430;

    // 0x140f8ebc0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t431;
    *(uint8_t*)0x7fff001fed4e = t432;
    *(uint8_t*)0x7fff001fed4d = t433;
    *(uint8_t*)0x7fff001fed4c = t434;
    *(uint8_t*)0x7fff001fed4b = t435;
    *(uint8_t*)0x7fff001fed4a = t436;
    *(uint8_t*)0x7fff001fed49 = t437;
    *(uint64_t*)0x7fff001fed48 = v2983;

    // 0x140f8ebcc: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t438;
    *(uint8_t*)0x7fff001fedbe = t439;
    *(uint8_t*)0x7fff001fedbd = t440;
    *(uint8_t*)0x7fff001fedbc = t441;
    *(uint8_t*)0x7fff001fedbb = t442;
    *(uint8_t*)0x7fff001fedba = t443;
    *(uint8_t*)0x7fff001fedb9 = t444;
    *(uint64_t*)0x7fff001fedb8 = v2996;

    // 0x140f8ebd8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3009;

    // 0x140f8ebe7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v3022;

    // 0x140f8ebf6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3035;

    // 0x140f8ec02: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x140f8ec0e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3061;

    // 0x140f8ec1d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v3074;

    // 0x140f8ec29: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t466;
    *(uint8_t*)0x7fff001fed16 = t467;
    *(uint8_t*)0x7fff001fed15 = t468;
    *(uint8_t*)0x7fff001fed14 = t469;
    *(uint8_t*)0x7fff001fed13 = t470;
    *(uint8_t*)0x7fff001fed12 = t471;
    *(uint8_t*)0x7fff001fed11 = t472;
    *(uint64_t*)0x7fff001fed10 = v3087;

    // 0x140f8ec35: lea edi, [rcx + rsi]
    *(bytes<0>*)<sym> = t430;

    // 0x140f8ec44: mov eax, esi
    *(bytes<0>*)<sym> = t430;

    // 0x140f8ec46: shr eax, 7
    *(bytes<0>*)<sym> = t473;

    // 0x140f8ec50: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8ec57: mov ebx, esi
    *(bytes<0>*)<sym> = t430;

    // 0x140f8ec59: shr ebx, 0xe
    *(bytes<0>*)<sym> = t474;

    // 0x140f8ec61: movzx esi, dil
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x140f8ec6a: mov r14d, eax
    *(bytes<0>*)<sym> = t477;

    // 0x140f8ec71: and esi, 0x7f
    *(bytes<0>*)<sym> = t478;

    // 0x140f8ec74: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t479;
    *(uint8_t*)0x7fff001fed3e = t480;
    *(uint8_t*)0x7fff001fed3d = t481;
    *(uint8_t*)0x7fff001fed3c = t482;
    *(uint8_t*)0x7fff001fed3b = t483;
    *(uint8_t*)0x7fff001fed3a = t484;
    *(uint8_t*)0x7fff001fed39 = t485;
    *(uint64_t*)0x7fff001fed38 = v3210;

    // 0x140f8ec7b: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8ec82: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8ec90: movzx ecx, al
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x140f8ec93: movzx ebx, dl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x140f8ec98: shl eax, 0xe
    *(bytes<0>*)<sym> = t490;

    // 0x140f8ec9b: shl ecx, 7
    *(bytes<0>*)<sym> = t491;

    // 0x140f8ec9e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t492;
    *(uint8_t*)0x7fff001fed36 = t493;
    *(uint8_t*)0x7fff001fed35 = t494;
    *(uint8_t*)0x7fff001fed34 = t495;
    *(uint8_t*)0x7fff001fed33 = t496;
    *(uint8_t*)0x7fff001fed32 = t497;
    *(uint8_t*)0x7fff001fed31 = t498;
    *(uint64_t*)0x7fff001fed30 = v3288;

    // 0x140f8eca5: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x140f8ecac: lea r12d, [rcx + rsi]
    *(bytes<0>*)<sym> = t499;

    // 0x140f8ecb3: and r11d, 0x3fff
    *(bytes<0>*)<sym> = t500;

    // 0x140f8ecba: or r11d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x140f8ecea: mov eax, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x140f8ed19: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t503;
    *(uint8_t*)0x7fff001fed56 = t504;
    *(uint8_t*)0x7fff001fed55 = t505;
    *(uint8_t*)0x7fff001fed54 = t506;
    *(uint8_t*)0x7fff001fed53 = t507;
    *(uint8_t*)0x7fff001fed52 = t508;
    *(uint8_t*)0x7fff001fed51 = t509;
    *(uint64_t*)0x7fff001fed50 = v3411;

    // 0x140f8ed29: cmp rax, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x140f8ed34: mov word ptr [r15 + rax], r11w
    *(uint8_t*)0x7fff001fed09 = t511;
    *(uint8_t*)0x7fff001fed08 = t512;
    *(uint16_t*)0x7fff001fed08 = t513;

    // 0x140f8ed39: cmp rcx, rdi
    *(bytes<0>*)<sym> = t514;

    // 0x140f8ed3c: sbb esi, 0
    *(bytes<0>*)<sym> = t515;

    // 0x140f8ed3f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t516;
    *(uint8_t*)0x7fff001fed5e = t517;
    *(uint8_t*)0x7fff001fed5d = t518;
    *(uint8_t*)0x7fff001fed5c = t519;
    *(uint8_t*)0x7fff001fed5b = t520;
    *(uint8_t*)0x7fff001fed5a = t521;
    *(uint8_t*)0x7fff001fed59 = t522;
    *(uint64_t*)0x7fff001fed58 = v3492;

    // 0x140f8ed46: cmp r13, rdx
    *(bytes<0>*)<sym> = t523;

    // 0x140f8ed49: adc r9d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x140f8ed56: movzx esi, word ptr [rax + r10]
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t525;

    // 0x140f8ed6f: shr r13d, 0xa
    *(bytes<0>*)<sym> = t526;

    // 0x140f8ed75: neg ecx
    *(bytes<0>*)<sym> = t527;

    // 0x140f8ed79: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t528;

    // 0x140f8ed82: add r13d, edx
    *(bytes<0>*)<sym> = t529;

    // 0x140f8ed98: mov eax, edx
    *(bytes<0>*)<sym> = t530;

    // 0x140f8eda1: and ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x140f8eda7: or r10d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x140f8edad: sub r12d, esi
    *(bytes<0>*)<sym> = t533;

    // 0x140f8edbd: and eax, esi
    *(bytes<0>*)<sym> = t534;

    // 0x140f8edbf: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t535;
    *(uint8_t*)0x7fff001fedd2 = t536;
    *(uint8_t*)0x7fff001fedd1 = t537;
    *(uint8_t*)0x7fff001fedd0 = t538;
    *(uint32_t*)0x7fff001fedd0 = v3703;

    // 0x140f8edc5: and edx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x140f8edc9: cmp ax, dx
    *(bytes<0>*)<sym> = t540;

    // 0x140f8edcf: mov esi, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x140f8edd1: sub esi, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x140f8edd6: test si, si
    *(bytes<0>*)<sym> = t543;

    // 0x140f8ede6: movzx edi, bl
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x140f8ede9: and edi, 0x3f
    *(bytes<0>*)<sym> = t546;

    // 0x140f8edec: mov dword ptr [rbp - 0x5c], edi
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint32_t*)0x7fff001fedd4 = v3798;

    // 0x140f8edf2: add r8d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x140f8edf5: mov r13d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x140f8edf8: and r13d, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x140f8edfd: cmp di, r8w
    *(bytes<0>*)<sym> = t554;

    // 0x140f8ee05: or r13d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x140f8ee08: sub r13d, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x140f8ee10: test r13w, r13w
    *(bytes<0>*)<sym> = t557;

    // 0x140f8ee1d: add r12d, 2
    *(bytes<0>*)<sym> = t558;

    // 0x140f8ee26: and r12d, esi
    *(bytes<0>*)<sym> = t559;

    // 0x140f8ee2c: cmp r12w, 2
    *(bytes<0>*)<sym> = t560;

    // 0x140f8ee35: lea eax, [r8 + r10]
    *(bytes<0>*)<sym> = t561;

    // 0x140f8ee3b: and eax, esi
    *(bytes<0>*)<sym> = t562;

    // 0x140f8ee40: and ecx, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x140f8ee43: add ecx, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x140f8ee4d: shl r8d, 0xa
    *(bytes<0>*)<sym> = t565;

    // 0x140f8ee51: or r8d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x140f8ee54: shl r13d, 0x14
    *(bytes<0>*)<sym> = t567;

    // 0x140f8ee58: and r8d, 0xfffff
    *(bytes<0>*)<sym> = t568;

    // 0x140f8ee5f: or r8d, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x140f8ee62: movzx eax, bl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x140f8ee65: shl eax, 0x1e
    *(bytes<0>*)<sym> = t572;

    // 0x140f8ee68: and r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t573;

    // 0x140f8ee6f: or r8d, eax
    *(bytes<0>*)<sym> = t574;

    // 0x140f8ef6b: movzx eax, r10b
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x140f8ef6f: and eax, edx
    *(bytes<0>*)<sym> = t577;

    // 0x140f8ef71: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t578;
    *(uint8_t*)0x7fff001fed6e = t579;
    *(uint8_t*)0x7fff001fed6d = t580;
    *(uint8_t*)0x7fff001fed6c = t581;
    *(uint8_t*)0x7fff001fed6b = t582;
    *(uint8_t*)0x7fff001fed6a = t583;
    *(uint8_t*)0x7fff001fed69 = t584;
    *(uint64_t*)0x7fff001fed68 = v4371;

    // 0x140f8f018: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x871c21b18b4b2a2d;

    // 0x140f8f022: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4550;

    // 0x140f8f036: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x871c21b18b4b2a2e;

    // 0x140f8f03d: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4582;

    // 0x140f8f041: mov word ptr [r15 + rcx], dx
    *(uint8_t*)0x7fff001fed09 = 0xf5;
    *(uint8_t*)0x7fff001fed08 = 0x9a;
    *(uint16_t*)0x7fff001fed08 = 0xf59a;

    // 0x140f8f0cb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6fa481efc89bc994;

    // 0x140f8f12e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x1e;
    *(uint8_t*)0x7fff001fed86 = 0x6c;
    *(uint8_t*)0x7fff001fed85 = 0x1c;
    *(uint8_t*)0x7fff001fed84 = 0xd2;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0xb7;
    *(uint8_t*)0x7fff001fed81 = 0xa5;
    *(uint64_t*)0x7fff001fed80 = v4842;

    // 0x140f8f185: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4925;

    // 0x140f8f278: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xf5;
    *(uint64_t*)0x7fff001fed78 = v5210;

    // 0x140f8f2b9: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6d;
    *(uint64_t*)0x7fff001ff008 = v4716;

    // 0x140f8f2bd: and r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t585;

    // 0x140f8f2c4: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t586;
    *(uint8_t*)0x7fff001fee26 = t587;
    *(uint8_t*)0x7fff001fee25 = t588;
    *(uint8_t*)0x7fff001fee24 = t589;
    *(uint8_t*)0x7fff001fee23 = t590;
    *(uint8_t*)0x7fff001fee22 = t591;
    *(uint8_t*)0x7fff001fee21 = t592;
    *(uint64_t*)0x7fff001fee20 = v5283;

    // 0x140f8f34b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t593;
    *(uint8_t*)0x7fff001fede6 = t594;
    *(uint8_t*)0x7fff001fede5 = t595;
    *(uint8_t*)0x7fff001fede4 = t596;
    *(uint8_t*)0x7fff001fede3 = t597;
    *(uint8_t*)0x7fff001fede2 = t598;
    *(uint8_t*)0x7fff001fede1 = t599;
    *(uint64_t*)0x7fff001fede0 = v5448;

    // 0x140f8f36e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5494;

    // 0x140f8f3b9: cmp r11, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x140f8f3ed: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5648;

    // 0x140f8f416: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5714;

    // 0x140f8f4e8: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5949;

    // 0x140f8f533: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6877fec0d583c652;

    // 0x140f8f572: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xa8;
    *(uint8_t*)0x7fff001fedde = 0x6f;
    *(uint8_t*)0x7fff001feddd = 0xa9;
    *(uint8_t*)0x7fff001feddc = 0x4d;
    *(uint8_t*)0x7fff001feddb = 0x5f;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0xa1;
    *(uint64_t*)0x7fff001fedd8 = v6121;

    // 0x140f8f5b2: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6103;

    // 0x140f8f5bc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t601;
    *(uint8_t*)0x7fff001fee1e = t602;
    *(uint8_t*)0x7fff001fee1d = t603;
    *(uint8_t*)0x7fff001fee1c = t604;
    *(uint8_t*)0x7fff001fee1b = t605;
    *(uint8_t*)0x7fff001fee1a = t606;
    *(uint8_t*)0x7fff001fee19 = t607;
    *(uint64_t*)0x7fff001fee18 = v6238;

    // 0x140f8f656: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6418;

    // 0x140f8f67e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t608;
    *(uint8_t*)0x7fff001fed96 = t609;
    *(uint8_t*)0x7fff001fed95 = t610;
    *(uint8_t*)0x7fff001fed94 = t611;
    *(uint8_t*)0x7fff001fed93 = t612;
    *(uint8_t*)0x7fff001fed92 = t613;
    *(uint8_t*)0x7fff001fed91 = t614;
    *(uint64_t*)0x7fff001fed90 = v6481;

    // 0x140f8f6cf: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t615;
    *(uint8_t*)0x7fff001fee06 = t616;
    *(uint8_t*)0x7fff001fee05 = t617;
    *(uint8_t*)0x7fff001fee04 = t618;
    *(uint8_t*)0x7fff001fee03 = t619;
    *(uint8_t*)0x7fff001fee02 = t620;
    *(uint8_t*)0x7fff001fee01 = t621;
    *(uint64_t*)0x7fff001fee00 = v6353;

    // 0x140f8f74a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t622;
    *(uint8_t*)0x7fff001fedee = t623;
    *(uint8_t*)0x7fff001feded = t624;
    *(uint8_t*)0x7fff001fedec = t625;
    *(uint8_t*)0x7fff001fedeb = t626;
    *(uint8_t*)0x7fff001fedea = t627;
    *(uint8_t*)0x7fff001fede9 = t628;
    *(uint64_t*)0x7fff001fede8 = v6733;

    // 0x140f8f7a2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t629;
    *(uint8_t*)0x7fff001fee0e = t630;
    *(uint8_t*)0x7fff001fee0d = t631;
    *(uint8_t*)0x7fff001fee0c = t632;
    *(uint8_t*)0x7fff001fee0b = t633;
    *(uint8_t*)0x7fff001fee0a = t634;
    *(uint8_t*)0x7fff001fee09 = t635;
    *(uint64_t*)0x7fff001fee08 = v6845;

    // 0x140f8f7d6: add ecx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x140f8f7d8: add ecx, 2
    *(bytes<0>*)<sym> = t637;

    // 0x140f8f7e0: and ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x140f8f7fb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t639;
    *(uint8_t*)0x7fff001fedf6 = t640;
    *(uint8_t*)0x7fff001fedf5 = t641;
    *(uint8_t*)0x7fff001fedf4 = t642;
    *(uint8_t*)0x7fff001fedf3 = t643;
    *(uint8_t*)0x7fff001fedf2 = t644;
    *(uint8_t*)0x7fff001fedf1 = t645;
    *(uint64_t*)0x7fff001fedf0 = v6935;

    // 0x140f8f7ff: cmp cx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t646;

    // 0x140f8f80c: mov eax, edx
    *(bytes<0>*)<sym> = t647;

    // 0x140f8f80e: shl eax, 0xa
    *(bytes<0>*)<sym> = t648;

    // 0x140f8f811: or eax, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140f8f815: cmp bx, dx
    *(bytes<0>*)<sym> = t650;

    // 0x140f8f830: shl esi, 0x14
    *(bytes<0>*)<sym> = t651;

    // 0x140f8f833: and eax, 0x1ffff
    *(bytes<0>*)<sym> = t652;

    // 0x140f8f838: or eax, esi
    *(bytes<0>*)<sym> = t653;

    // 0x140f8f870: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6479;

    // 0x140f8f914: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7295;

    // 0x140f8f95f: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8f996: cmp qword ptr [rbp - 8], r9
    *(bytes<0>*)<sym> = v7295;

    // 0x140f8f99e: cmp rax, r9
    *(bytes<0>*)<sym> = v7374;

    // 0x140f8f9b8: cmp r10, r15
    *(bytes<0>*)<sym> = v7390;

    // 0x140f8f9c6: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v7582;

    // 0x140f8f9d1: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v7595;

    // 0x140f8f9d6: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t668;
    *(uint8_t*)0x7fff001fee76 = t669;
    *(uint8_t*)0x7fff001fee75 = t670;
    *(uint8_t*)0x7fff001fee74 = t671;
    *(uint8_t*)0x7fff001fee73 = t672;
    *(uint8_t*)0x7fff001fee72 = t673;
    *(uint8_t*)0x7fff001fee71 = t674;
    *(uint64_t*)0x7fff001fee70 = v6633;

    // 0x140f8f9df: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t675;
    *(uint8_t*)0x7fff001fee96 = t676;
    *(uint8_t*)0x7fff001fee95 = t677;
    *(uint8_t*)0x7fff001fee94 = t678;
    *(uint8_t*)0x7fff001fee93 = t679;
    *(uint8_t*)0x7fff001fee92 = t680;
    *(uint8_t*)0x7fff001fee91 = t681;
    *(uint64_t*)0x7fff001fee90 = v7619;

    // 0x140f8f9e8: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t682;
    *(uint8_t*)0x7fff001feece = t683;
    *(uint8_t*)0x7fff001feecd = t684;
    *(uint8_t*)0x7fff001feecc = t685;
    *(uint8_t*)0x7fff001feecb = t686;
    *(uint8_t*)0x7fff001feeca = t687;
    *(uint8_t*)0x7fff001feec9 = t688;
    *(uint64_t*)0x7fff001feec8 = v7632;

    // 0x140f8f9f4: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t689;
    *(uint8_t*)0x7fff001fef2e = t690;
    *(uint8_t*)0x7fff001fef2d = t691;
    *(uint8_t*)0x7fff001fef2c = t692;
    *(uint8_t*)0x7fff001fef2b = t693;
    *(uint8_t*)0x7fff001fef2a = t694;
    *(uint8_t*)0x7fff001fef29 = t695;
    *(uint64_t*)0x7fff001fef28 = v7645;

    // 0x140f8f9fc: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t696;
    *(uint8_t*)0x7fff001fef36 = t697;
    *(uint8_t*)0x7fff001fef35 = t698;
    *(uint8_t*)0x7fff001fef34 = t699;
    *(uint8_t*)0x7fff001fef33 = t700;
    *(uint8_t*)0x7fff001fef32 = t701;
    *(uint8_t*)0x7fff001fef31 = t702;
    *(uint64_t*)0x7fff001fef30 = v7160;

    // 0x140f8fa04: mov qword ptr [r12 + 0x128], r14
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7232;

    // 0x140f8fa63: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t703;
    *(uint8_t*)0x7fff001fefb6 = t704;
    *(uint8_t*)0x7fff001fefb5 = t705;
    *(uint8_t*)0x7fff001fefb4 = t706;
    *(uint8_t*)0x7fff001fefb3 = t707;
    *(uint8_t*)0x7fff001fefb2 = t708;
    *(uint8_t*)0x7fff001fefb1 = t709;
    *(uint64_t*)0x7fff001fefb0 = v7791;

    // 0x140f8fabb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7864;

    // 0x140390ee2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x140390ee7;

    // 0x140390eef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x140390ef3;

    // 0x140026dba: push r14
    *(uint8_t*)0x7fff001feff7 = t710;
    *(uint8_t*)0x7fff001feff6 = t711;
    *(uint8_t*)0x7fff001feff5 = t712;
    *(uint8_t*)0x7fff001feff4 = t713;
    *(uint8_t*)0x7fff001feff3 = t714;
    *(uint8_t*)0x7fff001feff2 = t715;
    *(uint8_t*)0x7fff001feff1 = t716;
    *(uint64_t*)0x7fff001feff0 = v8089;

    // 0x140026dbc: push rsi
    *(uint8_t*)0x7fff001fefef = t717;
    *(uint8_t*)0x7fff001fefee = t718;
    *(uint8_t*)0x7fff001fefed = t719;
    *(uint8_t*)0x7fff001fefec = t720;
    *(uint8_t*)0x7fff001fefeb = t721;
    *(uint8_t*)0x7fff001fefea = t722;
    *(uint8_t*)0x7fff001fefe9 = t723;
    *(uint64_t*)0x7fff001fefe8 = v8097;

    // 0x140026dbd: push rdi
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v8129;

    // 0x140026dbe: push rbx
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v8127;

    // 0x140026dfc: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0c7 = t738;
    *(uint8_t*)0x7fff001ff0c6 = t739;
    *(uint8_t*)0x7fff001ff0c5 = t740;
    *(uint8_t*)0x7fff001ff0c4 = t741;
    *(uint8_t*)0x7fff001ff0c3 = t742;
    *(uint8_t*)0x7fff001ff0c2 = t743;
    *(uint8_t*)0x7fff001ff0c1 = t744;
    *(uint64_t*)0x7fff001ff0c0 = v8133;

    // 0x140026e37: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x6e;
    *(uint64_t*)0x7fff001fefa8 = 0x140026e39;

    // 0x8b302d3dc82c6ba3: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t745;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t745;

    // 0x8b302d3dc82c6ba5: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t746;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t746;

    // 0x8b302d3dc82c6ba7: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t747;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t747;

    // 0x8b302d3dc82c6ba9: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t748;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t748;

    // 0x8b302d3dc82c6bab: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t749;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t749;

    // 0x8b302d3dc82c6bad: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t750;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t750;

    // 0x8b302d3dc82c6baf: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t751;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t751;

    // 0x8b302d3dc82c6bb1: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t752;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t752;

    // 0x8b302d3dc82c6bb3: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t753;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t753;

    // 0x8b302d3dc82c6bb5: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t754;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t754;

    // 0x8b302d3dc82c6bb7: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t755;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t755;

    // 0x8b302d3dc82c6bb9: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t756;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t756;

    // 0x8b302d3dc82c6bbb: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t757;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t757;

    // 0x8b302d3dc82c6bbd: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t758;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t758;

    // 0x8b302d3dc82c6bbf: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t759;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t759;

    // 0x8b302d3dc82c6bc1: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t760;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t760;

    // 0x8b302d3dc82c6bc3: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t761;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t761;

    // 0x8b302d3dc82c6bc5: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t762;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t762;

    // 0x8b302d3dc82c6bc7: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t763;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t763;

    // 0x8b302d3dc82c6bc9: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t764;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t764;

    // 0x8b302d3dc82c6bcb: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t765;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t765;

    // 0x8b302d3dc82c6bcd: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t766;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t766;

    // 0x8b302d3dc82c6bcf: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t767;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t767;

    // 0x8b302d3dc82c6bd1: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t768;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t768;

    // 0x8b302d3dc82c6bd3: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t769;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t769;

    // 0x8b302d3dc82c6bd5: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t770;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t770;

    // 0x8b302d3dc82c6bd7: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t771;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t771;

    // 0x8b302d3dc82c6bd9: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t772;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t772;

    // 0x8b302d3dc82c6bdb: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t773;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t773;

    // 0x8b302d3dc82c6bdd: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t774;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t774;

    // 0x8b302d3dc82c6bdf: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t775;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t775;

    // 0x8b302d3dc82c6be1: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t776;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t776;

    // 0x8b302d3dc82c6be3: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t777;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t777;

    // 0x8b302d3dc82c6be5: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t778;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t778;

    // 0x8b302d3dc82c6be7: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t779;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t779;

    // 0x8b302d3dc82c6be9: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t780;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t780;

    // 0x8b302d3dc82c6beb: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t781;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t781;

    // 0x8b302d3dc82c6bed: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t782;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t782;

    // 0x8b302d3dc82c6bef: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t783;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t783;

    // 0x8b302d3dc82c6bf1: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t784;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t784;

    // 0x8b302d3dc82c6bf3: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t785;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t785;

    // 0x8b302d3dc82c6bf5: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t786;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t786;

    // 0x8b302d3dc82c6bf7: add byte ptr [rax], al
    *(uint8_t*)0x8b302d3dc82c6ba3 = t787;
    *(uint8_t*)0x8b302d3dc82c6ba3 = t787;
```
