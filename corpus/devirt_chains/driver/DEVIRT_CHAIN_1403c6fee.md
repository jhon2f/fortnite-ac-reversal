# Devirtualized pseudocode — chain driver_1403c6fee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6fee` |
| seed | `0x831cc3a06077f27c` |
| insns_emulated | `4000` |
| expected_insns | `1119` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cf0f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 6760 |
| stmts after lifting | 7849 |
| constant-only writes before fold | 6727 |
| constant-only writes after fold  | 6727 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6184 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cf0fa
```

## CSE common sub-expressions

```
    t1 = (v2954 + v2403)
    t2 = zext<?>(v3982)
    t3 = zext<?>(v4004)
    t4 = zext<?>(v4009)
    t5 = zext<?>(v4023)
    t6 = concat(extract<63:16>(v4024), (extract<15:0>(v4023) + zext<?>(v4033)))
    t7 = zext<?>(v4047)
    t8 = zext<?>(v4050)
    t9 = zext<?>(v4058)
   t10 = (v4251 * v3023)
   t11 = (v4257 >> 0x3a)
   t12 = zext<?>(v4279)
   t13 = zext<?>(v4288)
   t14 = zext<?>(v4296)
   t15 = zext<?>(v4299)
   t16 = zext<?>(v4308)
   t17 = concat(0x0, (((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0))
   t18 = (v4333 >> 0x1d)
   t19 = zext<?>(v4342)
   t20 = concat(extract<63:8>(v4266), ((v4356 == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0)))
   t22 = zext<?>(v4367)
   t23 = zext<?>(v4375)
   t24 = concat(0x0, ((v4395 == 0) ? 0x1 : 0x0))
   t25 = zext<?>(v4399)
   t26 = zext<?>(v4408)
   t27 = zext<?>(v4419)
   t28 = zext<?>(v4427)
   t29 = zext<?>(v4436)
   t30 = zext<?>(v4445)
   t31 = concat(extract<63:8>(v4446), (((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:8>(v4446), ((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))))
   t33 = concat(extract<63:8>(v4446), (((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)))
   t34 = concat(extract<63:8>(v4420), ((v4483 == 0) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v4483 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, (((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0)))
   t38 = concat(extract<63:8>(v4446), ((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))))
   t39 = (v4409 << 0x1d)
   t40 = (v4309 | v4511)
   t41 = (v4518 & v4525)
   t42 = zext<?>(v4535)
   t43 = (v4536 << 0x3a)
   t44 = (v4527 | v4538)
   t45 = (v4554 ^ v4552)
   t46 = (v4556 * v4552)
   t47 = (v4567 >> 0x3c)
   t48 = (v4576 >> 0x20)
   t49 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t50 = (v4585 ^ v4563)
   t51 = (v4592 * v4552)
   t52 = (v4605 ^ v4603)
   t53 = (v4607 * v4603)
   t54 = (v4618 >> 0x3c)
   t55 = (v4627 >> 0x20)
   t56 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t57 = (v4636 ^ v4614)
   t58 = (v4643 * v4603)
   t59 = (v4650 ^ v4599)
   t60 = (v4661 ^ v4654)
   t61 = (v4672 ^ v4670)
   t62 = (v4674 * v4670)
   t63 = (v4685 >> 0x3c)
   t64 = (v4694 >> 0x20)
   t65 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t66 = (v4703 ^ v4681)
   t67 = (v4710 * v4670)
   t68 = (v4717 ^ v4599)
   t69 = (v4728 ^ v4721)
   t70 = (v4545 ^ v4737)
   t71 = (v4739 * v4737)
   t72 = (v4750 >> 0x3c)
   t73 = (v4759 >> 0x20)
   t74 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t75 = (v4730 | v4663)
   t76 = (v4768 ^ v4746)
   t77 = (v4782 * v4737)
   t78 = (v4789 ^ v4599)
   t79 = (v4800 ^ v4793)
   t80 = concat(extract<63:8>(v4446), (((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20))
   t81 = concat(extract<63:8>(v4446), ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))
   t82 = (v4253 >> 0x3f)
   t83 = zext<?>(v4830)
   t84 = concat(extract<63:8>(v4831), (extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)))
   t85 = concat(extract<63:8>(v4831), ((extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)) & extract<7:0>(v4823)))
   t86 = concat(extract<63:8>(v4831), (((extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)) & extract<7:0>(v4823)) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)))
   t87 = (v4802 | v4775)
   t88 = concat(extract<63:8>(v4831), ~((((extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)) & extract<7:0>(v4823)) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))))
   t89 = concat(extract<63:8>(v4861), ((v4859 == 0) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v4861), (((v4859 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)) & extract<7:0>(v4823)) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)))))
   t91 = zext<?>(v4883)
   t92 = concat(extract<63:8>(v4884), (extract<7:0>(v4823) ^ (((v4859 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)) & extract<7:0>(v4823)) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))))))
   t93 = concat(extract<63:8>(v4884), ((extract<7:0>(v4823) ^ (((v4859 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4823) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5)) & extract<7:0>(v4823)) ^ ((((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0))) & 0x20) >> 0x5))))) & extract<7:0>(v4823)))
   t94 = zext<?>(v4938)
   t95 = (v4237 * v4939)
   t96 = (v4922 + v4952)
   t97 = (v5162 - v5160)
   t98 = (v5172 + v5164)
   t99 = (v5201 ^ v5197)
  t100 = (v5203 * v5197)
  t101 = (v5214 >> 0x3c)
  t102 = (v5223 >> 0x20)
  t103 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t104 = (v5195 + v5160)
  t105 = (v5232 ^ v5210)
  t106 = (v5258 * v5197)
  t107 = (v5271 ^ v5269)
  t108 = (v5273 * v5269)
  t109 = (v5284 >> 0x3c)
  t110 = (v5293 >> 0x20)
  t111 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t112 = (v5302 ^ v5280)
  t113 = (v5320 ^ v5318)
  t114 = (v5322 * v5318)
  t115 = (v5333 >> 0x3c)
  t116 = (v5342 >> 0x20)
  t117 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
  t118 = (v5316 * v5269)
  t119 = (v5351 ^ v5329)
  t120 = (v5362 * v5318)
  t121 = (v5369 ^ v5265)
  t122 = (v5382 ^ v5380)
  t123 = (v5384 * v5380)
  t124 = (v5395 >> 0x3c)
  t125 = (v5404 >> 0x20)
  t126 = (v5406 >> (zext<64>(extract<7:0>(v5397)) & 0x3f))
  t127 = (v5420 ^ v5373)
  t128 = (v5413 ^ v5391)
  t129 = (v5429 * v5380)
  t130 = (v5436 ^ v5265)
  t131 = (v5447 ^ v5440)
  t132 = (v5480 ^ v5265)
  t133 = (v5500 + v5482)
  t134 = (v5449 | v5422)
  t135 = concat(0x0, ((v5522 == 1) ? 0x1 : 0x0))
  t136 = (v5528 ^ v5526)
  t137 = (v5530 * v5526)
  t138 = (v5541 >> 0x3c)
  t139 = (v5550 >> 0x20)
  t140 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t141 = (v5559 ^ v5537)
  t142 = (v5566 * v5526)
  t143 = (v5573 ^ v5265)
  t144 = concat(0x0, ((v5599 == 1) ? 0x1 : 0x0))
  t145 = (v5607 ^ v5605)
  t146 = (v5609 * v5605)
  t147 = (v5620 >> 0x3c)
  t148 = (v5629 >> 0x20)
  t149 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t150 = zext<?>(v5645)
  t151 = (v5638 ^ v5616)
  t152 = (v5664 * v5605)
  t153 = (v5677 ^ v5675)
  t154 = (v5679 * v5675)
  t155 = (v5690 >> 0x3c)
  t156 = (v5699 >> 0x20)
  t157 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t158 = (v5708 ^ v5686)
  t159 = (v5715 * v5675)
  t160 = (v5502 * v5646)
  t161 = (v5750 - v5726)
  t162 = (v5722 ^ v5671)
  t163 = (v5771 ^ v5764)
  t164 = concat(0x0, ((v5785 == 0) ? 0x1 : 0x0))
  t165 = (v5802 ^ v5800)
  t166 = (v5804 * v5800)
  t167 = (v5815 >> 0x3c)
  t168 = (v5824 >> 0x20)
  t169 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t170 = (v5833 ^ v5811)
  t171 = (v5840 * v5800)
  t172 = (v5847 ^ v5671)
  t173 = (v5858 ^ v5851)
  t174 = concat(0x0, ((v5872 == 0) ? 0x1 : 0x0))
  t175 = (v5889 ^ v5887)
  t176 = (v5891 * v5887)
  t177 = (v5902 >> 0x3c)
  t178 = (v5911 >> 0x20)
  t179 = (v5913 >> (zext<64>(extract<7:0>(v5904)) & 0x3f))
  t180 = (v5920 ^ v5898)
  t181 = (v5927 * v5887)
  t182 = (v5934 ^ v5671)
  t183 = (v5945 ^ v5938)
  t184 = concat(0x0, ((v5959 == 0) ? 0x1 : 0x0))
  t185 = (v5867 | v5780)
  t186 = (v5974 | v5954)
  t187 = concat(0x0, ((v5993 == 1) ? 0x1 : 0x0))
  t188 = (v6005 ^ v6003)
  t189 = (v6007 * v6003)
  t190 = (v6018 >> 0x3c)
  t191 = (v6027 >> 0x20)
  t192 = (v6029 >> (zext<64>(extract<7:0>(v6020)) & 0x3f))
  t193 = (v6036 ^ v6014)
  t194 = (v6076 * v6003)
  t195 = (v6083 ^ v5671)
  t196 = (v6113 - v6105)
  t197 = (v6123 + v6115)
  t198 = (v6149 ^ v6145)
  t199 = (v6151 * v6145)
  t200 = (v6162 >> 0x3c)
  t201 = (v6171 >> 0x20)
  t202 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
  t203 = (v6189 ^ v6187)
  t204 = (v6191 * v6187)
  t205 = (v6202 >> 0x3c)
  t206 = (v6211 >> 0x20)
  t207 = (v6213 >> (zext<64>(extract<7:0>(v6204)) & 0x3f))
  t208 = (v6180 ^ v6158)
  t209 = (v6227 * v6145)
  t210 = (v6220 ^ v6198)
  t211 = (v6238 * v6187)
  t212 = (v6234 ^ v6245)
  t213 = (v6256 ^ v6249)
  t214 = (v6267 ^ v6265)
  t215 = (v6269 * v6265)
  t216 = (v6280 >> 0x3c)
  t217 = (v6289 >> 0x20)
  t218 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
  t219 = (v6298 ^ v6276)
  t220 = (v6305 * v6265)
  t221 = (v6312 ^ v6245)
  t222 = (v6323 ^ v6316)
  t223 = (v6334 ^ v6332)
  t224 = (v6336 * v6332)
  t225 = (v6347 >> 0x3c)
  t226 = (v6356 >> 0x20)
  t227 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t228 = (v6325 | v6258)
  t229 = (v6365 ^ v6343)
  t230 = (v6379 * v6332)
  t231 = (v6386 ^ v6245)
  t232 = (v6397 ^ v6390)
  t233 = (v6417 - v6137)
  t234 = (v6399 | v6372)
  t235 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
  t236 = (v6477 ^ v6475)
  t237 = (v6479 * v6475)
  t238 = (v6490 >> 0x3c)
  t239 = (v6499 >> 0x20)
  t240 = (v6501 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
  t241 = (v6508 ^ v6486)
  t242 = (v6515 * v6475)
  t243 = (v6522 ^ v6245)
  t244 = (v6544 - v6137)
  t245 = (v6562 + v6554)
  t246 = (v6599 - v6591)
  t247 = (v6621 - v6613)
  t248 = concat(extract<63:8>(v6631), 0x0)
  t249 = (v6137 + v2792)
  t250 = zext<?>(v6749)
  t251 = zext<?>(v6754)
  t252 = zext<?>(v6764)
  t253 = zext<?>(v6767)
  t254 = zext<?>(v6775)
  t255 = zext<?>(v6784)
  t256 = zext<?>(v6793)
  t257 = zext<?>(v6801)
  t258 = zext<?>(v6810)
  t259 = zext<?>(v6813)
  t260 = zext<?>(v6822)
  t261 = (v6830 >> 0x1a)
  t262 = zext<?>(v6839)
  t263 = zext<?>(v6842)
  t264 = (v6850 >> 0x19)
  t265 = zext<?>(v6859)
  t266 = concat(0x0, (((~(v6876) & ~(v6880)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6892)
  t268 = zext<?>(v6903)
  t269 = zext<?>(v6912)
  t270 = (v6913 << 0x1a)
  t271 = (v6823 | v6923)
  t272 = zext<?>(v6937)
  t273 = zext<?>(v6945)
  t274 = (v6953 >> 0x34)
  t275 = (v6147 >> 0x33)
  t276 = zext<?>(v6969)
  t277 = concat(0x0, (((~(v6986) & ~(v6990)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v7001)
  t279 = concat(0x0, ((v7007 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v7011)
  t281 = zext<?>(v7019)
  t282 = zext<?>(v7027)
  t283 = concat(extract<63:16>(v6955), (extract<15:0>(v6955) + zext<?>(v7037)))
  t284 = zext<?>(v7062)
  t285 = (v6930 & v7071)
  t286 = zext<?>(v7080)
  t287 = (v7081 << 0x34)
  t288 = (v7073 | v7089)
  t289 = (v7103 * v7096)
  t290 = (v7119 * v7121)
  t291 = (v7135 * v7121)
  t292 = (v7337 + v6689)
  t293 = (v7339 + 0x70b90)
  t294 = (v7477 | v7479)
  t295 = (v7490 | v7481)
  t296 = concat(0x0, (((v5785 == 0) ? 0x1 : 0x0) | ((v5959 == 0) ? 0x1 : 0x0)))
  t297 = (v7492 | v7506)
  t298 = concat(0x0, (((v5872 == 0) ? 0x1 : 0x0) | 0x1))
  t299 = concat(0x0, ((((v5872 == 0) ? 0x1 : 0x0) | 0x1) | (((v5785 == 0) ? 0x1 : 0x0) | ((v5959 == 0) ? 0x1 : 0x0))))
  t300 = concat(0x0, (((((v5872 == 0) ? 0x1 : 0x0) | 0x1) | (((v5785 == 0) ? 0x1 : 0x0) | ((v5959 == 0) ? 0x1 : 0x0))) & 0x91))
  t301 = (v7545 - v5482)
  t302 = (v7555 + v7547)
  t303 = zext<?>(v7582)
  t304 = (v7612 * v5646)
  t305 = (v7618 + v7614)
  t306 = (v7632 + v7640)
  t307 = (v7685 * v7659)
  t308 = (v7659 * v7719)
  t309 = (v7860 * v7862)
  t310 = (v7862 * v7812)
  t311 = (v7944 * v7935)
  t312 = (v7950 + v7946)
  t313 = (v7952 * v3049)
  t314 = (v8041 * v8043)
  t315 = (v8049 * v8045)
  t316 = (v8055 * v8045)
  t317 = (v8051 + v8039)
  t318 = (v8057 - v8039)
  t319 = (v8069 + v3088)
  t320 = (v8204 - v8196)
  t321 = (v8220 - v8196)
  t322 = (v8240 + v8238)
  t323 = (v8272 - v8264)
  t324 = (v8294 - v8286)
  t325 = (v8286 + v2792)
  t326 = (v8312 + v8304)
  t327 = (v8345 * v8043)
  t328 = (v8361 + v8353)
  t329 = (v8383 + v8375)
  t330 = (v8405 + v8397)
  t331 = (v8419 + v8427)
  t332 = (v8347 + v3010)
  t333 = (v8497 + v8489)
  t334 = (v8499 + v7347)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2403)
  t399 = extract<55:48>(v2403)
  t400 = extract<47:40>(v2403)
  t401 = extract<39:32>(v2403)
  t402 = extract<31:24>(v2403)
  t403 = extract<23:16>(v2403)
  t404 = extract<15:8>(v2403)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v2805)
  t420 = extract<55:48>(v2805)
  t421 = extract<47:40>(v2805)
  t422 = extract<39:32>(v2805)
  t423 = extract<31:24>(v2805)
  t424 = extract<23:16>(v2805)
  t425 = extract<15:8>(v2805)
  t426 = extract<63:56>(v2818)
  t427 = extract<55:48>(v2818)
  t428 = extract<47:40>(v2818)
  t429 = extract<39:32>(v2818)
  t430 = extract<31:24>(v2818)
  t431 = extract<23:16>(v2818)
  t432 = extract<15:8>(v2818)
  t433 = extract<63:56>(v2844)
  t434 = extract<55:48>(v2844)
  t435 = extract<47:40>(v2844)
  t436 = extract<39:32>(v2844)
  t437 = extract<31:24>(v2844)
  t438 = extract<23:16>(v2844)
  t439 = extract<15:8>(v2844)
  t440 = extract<63:56>(v2974)
  t441 = extract<55:48>(v2974)
  t442 = extract<47:40>(v2974)
  t443 = extract<39:32>(v2974)
  t444 = extract<31:24>(v2974)
  t445 = extract<23:16>(v2974)
  t446 = extract<15:8>(v2974)
  t447 = extract<63:56>(v2997)
  t448 = extract<55:48>(v2997)
  t449 = extract<47:40>(v2997)
  t450 = extract<39:32>(v2997)
  t451 = extract<31:24>(v2997)
  t452 = extract<23:16>(v2997)
  t453 = extract<15:8>(v2997)
  t454 = extract<63:56>(v3023)
  t455 = extract<55:48>(v3023)
  t456 = extract<47:40>(v3023)
  t457 = extract<39:32>(v3023)
  t458 = extract<31:24>(v3023)
  t459 = extract<23:16>(v3023)
  t460 = extract<15:8>(v3023)
  t461 = extract<63:56>(v3049)
  t462 = extract<55:48>(v3049)
  t463 = extract<47:40>(v3049)
  t464 = extract<39:32>(v3049)
  t465 = extract<31:24>(v3049)
  t466 = extract<23:16>(v3049)
  t467 = extract<15:8>(v3049)
  t468 = extract<63:56>(v3075)
  t469 = extract<55:48>(v3075)
  t470 = extract<47:40>(v3075)
  t471 = extract<39:32>(v3075)
  t472 = extract<31:24>(v3075)
  t473 = extract<23:16>(v3075)
  t474 = extract<15:8>(v3075)
  t475 = extract<63:56>(v3088)
  t476 = extract<55:48>(v3088)
  t477 = extract<47:40>(v3088)
  t478 = extract<39:32>(v3088)
  t479 = extract<31:24>(v3088)
  t480 = extract<23:16>(v3088)
  t481 = extract<15:8>(v3088)
  t482 = concat(v1079, v1077, v1075, v1073)
  t483 = extract<63:56>(v3983)
  t484 = extract<55:48>(v3983)
  t485 = extract<47:40>(v3983)
  t486 = extract<39:32>(v3983)
  t487 = extract<31:0>((0x1 + v3983))
  t488 = (v4004 & 0xfffff)
  t489 = (v3982 >> 0x14)
  t490 = (v4009 - 0x1)
  t491 = extract<31:0>(v4039)
  t492 = (v4047 << 0x14)
  t493 = (v4050 | v4009)
  t494 = extract<63:56>(v4059)
  t495 = extract<55:48>(v4059)
  t496 = extract<47:40>(v4059)
  t497 = extract<39:32>(v4059)
  t498 = extract<31:24>(v4058)
  t499 = extract<23:16>(v4058)
  t500 = extract<15:8>(v4058)
  t501 = -(v4058)
  t502 = (v4279 & 0x1fffffff)
  t503 = extract<31:0>(v4253)
  t504 = (v4296 - v4058)
  t505 = (v4299 & 0x1fffffff)
  t506 = (v4288 - v4308)
  t507 = (extract<31:0>(v4335) + extract<31:0>(v4331))
  t508 = (v4342 & 0x1fffffff)
  t509 = (extract<31:0>(v4039) >> 0x9)
  t510 = (v4367 & 0x7)
  t511 = (v4342 - v4375)
  t512 = (v4399 - extract<31:0>(v4397))
  t513 = (v4408 & 0x1fffffff)
  t514 = (v4375 + extract<31:0>(v4397))
  t515 = -(v4427)
  t516 = (0x1fffffff & v4436)
  t517 = (v4445 - v4419)
  t518 = ((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) | ((((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0) & ((v4356 == 1) ? 0x1 : 0x0))) + extract<7:0>(v4259)) - ((((v4395 == 0) ? 0x1 : 0x0) & ((v4483 == 1) ? 0x1 : 0x0)) | ((v4483 == 0) ? 0x1 : 0x0)))
  t519 = zext<?>(v4534)
  t520 = extract<31:0>(v4823)
  t521 = extract<7:0>(v4058)
  t522 = zext<?>(v4937)
  t523 = extract<63:56>(v4939)
  t524 = extract<55:48>(v4939)
  t525 = extract<47:40>(v4939)
  t526 = extract<39:32>(v4939)
  t527 = extract<31:24>(v4938)
  t528 = extract<23:16>(v4938)
  t529 = extract<15:8>(v4938)
  t530 = extract<63:56>(v5239)
  t531 = extract<55:48>(v5239)
  t532 = extract<47:40>(v5239)
  t533 = extract<39:32>(v5239)
  t534 = extract<31:24>(v5239)
  t535 = extract<23:16>(v5239)
  t536 = extract<15:8>(v5239)
  t537 = extract<63:56>(v5482)
  t538 = extract<55:48>(v5482)
  t539 = extract<47:40>(v5482)
  t540 = extract<39:32>(v5482)
  t541 = extract<31:24>(v5482)
  t542 = extract<23:16>(v5482)
  t543 = extract<15:8>(v5482)
  t544 = (v5577 - v5584)
  t545 = (extract<31:0>(v5603) & extract<31:0>(v5524))
  t546 = extract<63:56>(v5646)
  t547 = extract<55:48>(v5646)
  t548 = extract<47:40>(v5646)
  t549 = extract<39:32>(v5646)
  t550 = extract<31:24>(v5645)
  t551 = extract<23:16>(v5645)
  t552 = extract<15:8>(v5645)
  t553 = extract<63:56>(v6087)
  t554 = extract<55:48>(v6087)
  t555 = extract<47:40>(v6087)
  t556 = extract<39:32>(v6087)
  t557 = extract<31:24>(v6087)
  t558 = extract<23:16>(v6087)
  t559 = extract<15:8>(v6087)
  t560 = extract<63:56>(v6526)
  t561 = extract<55:48>(v6526)
  t562 = extract<47:40>(v6526)
  t563 = extract<39:32>(v6526)
  t564 = extract<31:24>(v6526)
  t565 = extract<23:16>(v6526)
  t566 = extract<15:8>(v6526)
  t567 = extract<31:0>(v6147)
  t568 = (v6749 & 0x3ffffff)
  t569 = (v6764 & 0x38e596)
  t570 = (v6767 + v6767)
  t571 = (0x38e596 + extract<31:0>(v6147))
  t572 = (v6784 & 0x3ffffff)
  t573 = -(v6775)
  t574 = extract<31:0>((v6147 + v6802))
  t575 = (v6810 + 0x38e596)
  t576 = (v6813 & 0x3ffffff)
  t577 = extract<31:0>(v6832)
  t578 = (v6839 & 0x3ffffff)
  t579 = (extract<31:0>(v6852) & 0x710dce)
  t580 = (v6822 - v6793)
  t581 = (v6793 - v6754)
  t582 = ((extract<31:0>(v6832) + 0x3886e7) + zext<?>(v6886))
  t583 = (v6892 - v6859)
  t584 = (v6903 - extract<31:0>(v6882))
  t585 = (v6912 & 0x3ffffff)
  t586 = (v6892 & 0x3ffffff)
  t587 = (extract<31:0>(v6962) & 0x850)
  t588 = (v6937 - v6945)
  t589 = (v6859 | extract<31:0>(v6882))
  t590 = (extract<31:0>(v7009) & extract<31:0>(v6882))
  t591 = (v7011 | extract<31:0>(v6992))
  t592 = (v7019 | v6969)
  t593 = (v6945 - v6842)
  t594 = (extract<31:0>(v7043) - v7027)
  t595 = (v7062 + 0xc28)
  t596 = extract<63:56>(v7347)
  t597 = extract<55:48>(v7347)
  t598 = extract<47:40>(v7347)
  t599 = extract<39:32>(v7347)
  t600 = extract<31:24>(v7347)
  t601 = extract<23:16>(v7347)
  t602 = extract<15:8>(v7347)
  t603 = extract<63:56>(v7460)
  t604 = extract<55:48>(v7460)
  t605 = extract<47:40>(v7460)
  t606 = extract<39:32>(v7460)
  t607 = extract<31:24>(v7460)
  t608 = extract<23:16>(v7460)
  t609 = extract<15:8>(v7460)
  t610 = (((((v5872 == 0) ? 0x1 : 0x0) | 0x1) | (((v5785 == 0) ? 0x1 : 0x0) | ((v5959 == 0) ? 0x1 : 0x0))) & 0x91)
  t611 = zext<?>(v7581)
  t612 = extract<63:56>(v7791)
  t613 = extract<55:48>(v7791)
  t614 = extract<47:40>(v7791)
  t615 = extract<39:32>(v7791)
  t616 = extract<31:24>(v7791)
  t617 = extract<23:16>(v7791)
  t618 = extract<15:8>(v7791)
  t619 = extract<63:56>(v7960)
  t620 = extract<55:48>(v7960)
  t621 = extract<47:40>(v7960)
  t622 = extract<39:32>(v7960)
  t623 = extract<31:24>(v7960)
  t624 = extract<23:16>(v7960)
  t625 = extract<15:8>(v7960)
  t626 = extract<63:56>(v8024)
  t627 = extract<55:48>(v8024)
  t628 = extract<47:40>(v8024)
  t629 = extract<39:32>(v8024)
  t630 = extract<31:24>(v8024)
  t631 = extract<23:16>(v8024)
  t632 = extract<15:8>(v8024)
  t633 = extract<63:56>(v8177)
  t634 = extract<55:48>(v8177)
  t635 = extract<47:40>(v8177)
  t636 = extract<39:32>(v8177)
  t637 = extract<31:24>(v8177)
  t638 = extract<23:16>(v8177)
  t639 = extract<15:8>(v8177)
  t640 = extract<63:56>(v8326)
  t641 = extract<55:48>(v8326)
  t642 = extract<47:40>(v8326)
  t643 = extract<39:32>(v8326)
  t644 = extract<31:24>(v8326)
  t645 = extract<23:16>(v8326)
  t646 = extract<15:8>(v8326)
  t647 = extract<63:56>(v8563)
  t648 = extract<55:48>(v8563)
  t649 = extract<47:40>(v8563)
  t650 = extract<39:32>(v8563)
  t651 = extract<31:24>(v8563)
  t652 = extract<23:16>(v8563)
  t653 = extract<15:8>(v8563)
  t654 = extract<63:56>(v8595)
  t655 = extract<55:48>(v8595)
  t656 = extract<47:40>(v8595)
  t657 = extract<39:32>(v8595)
  t658 = extract<31:24>(v8595)
  t659 = extract<23:16>(v8595)
  t660 = extract<15:8>(v8595)
  t661 = extract<63:56>(v8593)
  t662 = extract<55:48>(v8593)
  t663 = extract<47:40>(v8593)
  t664 = extract<39:32>(v8593)
  t665 = extract<31:24>(v8593)
  t666 = extract<23:16>(v8593)
  t667 = extract<15:8>(v8593)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14229427c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140eed0a9: mov rbp, rsp
    rbp = v2770;

    // 0x140eed0b3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140eed0bb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140eed0c7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140eed0d9: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140eed0e2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140eed0ee: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140eed108: mov r8, rcx
    r8 = v2889;

    // 0x140eed147: mov rdx, rdi
    rdx = v2870;

    // 0x140eed14e: add rax, qword ptr [r12 + 0x150]
    rax = t1;

    // 0x140eed15e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140eed16d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140eed179: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140eed185: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140eed194: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140eed1b2: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140eed1c1: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140eed2b3: mov rdx, qword ptr [rbp - 8]
    rdx = v2915;

    // 0x140eed2c7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2889;

    // 0x140eed2f4: mov r10, r11
    r10 = v3438;

    // 0x140eed2fb: mov r13, rcx
    r13 = v3442;

    // 0x140eed35d: add r9, rax
    r9 = v3630;

    // 0x140eed364: mov r15, rdx
    r15 = v3432;

    // 0x140eed38f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2831;

    // 0x140eed39d: mov rax, rdx
    rax = v3727;

    // 0x140eed3af: mov r8, rax
    r8 = v3766;

    // 0x140eed3e0: or rcx, r8
    rcx = v3837;

    // 0x140eed3ef: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2870;

    // 0x140eed42c: mov rax, rsi
    rax = v3383;

    // 0x140eed42f: mov r9, rsi
    r9 = v3383;

    // 0x140eed439: mov r11, rdx
    r11 = v3900;

    // 0x140eed440: mov r10, qword ptr [rbp - 0x30]
    r10 = v2857;

    // 0x140eed44b: add rcx, rax
    rcx = v3844;

    // 0x140eed44e: sub rdx, rax
    rdx = v3954;

    // 0x140eed455: mov ecx, dword ptr [rdx + rcx]
    rcx = t2;

    // 0x140eed463: lea eax, [rcx + 1]
    rax = t3;

    // 0x140eed46b: and eax, edx
    rax = t4;

    // 0x140eed471: mov esi, ecx
    rsi = t2;

    // 0x140eed473: shr esi, 0x14
    rsi = t5;

    // 0x140eed479: adc si, 0
    rsi = t6;

    // 0x140eed47d: mov ecx, esi
    rcx = t7;

    // 0x140eed47f: shl ecx, 0x14
    rcx = t8;

    // 0x140eed482: or ecx, eax
    rcx = t9;

    // 0x140eed4e2: add r15, rax
    r15 = v4068;

    // 0x140eed4e5: mov r11, r9
    r11 = v3923;

    // 0x140eed4e8: mov rdx, r10
    rdx = v3950;

    // 0x140eed4ee: mov rax, r11
    rax = v4178;

    // 0x140eed532: imul r8, qword ptr [rbp - 0x70]
    r8 = t10;

    // 0x140eed537: mov r9, r8
    r9 = v4253;

    // 0x140eed53a: shr r9, 0x3a
    r9 = t11;

    // 0x140eed53e: mov rax, rcx
    rax = v4059;

    // 0x140eed545: neg ecx
    rcx = t12;

    // 0x140eed547: and ecx, r14d
    rcx = t13;

    // 0x140eed54a: mov edi, r8d
    rdi = t14;

    // 0x140eed54d: sub edi, eax
    rdi = t15;

    // 0x140eed54f: and edi, r14d
    rdi = t16;

    // 0x140eed556: seta dl
    rdx = t17;

    // 0x140eed559: mov r13, r8
    r13 = v4253;

    // 0x140eed55c: shr r13, 0x1d
    r13 = t18;

    // 0x140eed560: add r13d, edx
    r13 = t19;

    // 0x140eed56a: sete al
    rax = t20;

    // 0x140eed56d: and dl, al
    rdx = t21;

    // 0x140eed56f: shr esi, 9
    rsi = t22;

    // 0x140eed572: and esi, 7
    rsi = t23;

    // 0x140eed579: setne al
    rax = t24;

    // 0x140eed57c: sub r13d, esi
    r13 = t25;

    // 0x140eed57f: sub r13d, eax
    r13 = t26;

    // 0x140eed582: mov ecx, r13d
    rcx = t26;

    // 0x140eed585: and ecx, r14d
    rcx = t27;

    // 0x140eed588: add esi, eax
    rsi = t28;

    // 0x140eed58a: neg esi
    rsi = t29;

    // 0x140eed58c: and r14d, esi
    r14 = t30;

    // 0x140eed592: seta r14b
    r14 = t31;

    // 0x140eed596: or r14b, dl
    r14 = t32;

    // 0x140eed599: add r14b, r9b
    r14 = t33;

    // 0x140eed59e: setne cl
    rcx = t34;

    // 0x140eed5a1: sete dl
    rdx = t35;

    // 0x140eed5a4: and al, dl
    rax = t36;

    // 0x140eed5a6: or al, cl
    rax = t37;

    // 0x140eed5a8: sub r14b, al
    r14 = t38;

    // 0x140eed5ab: shl r13, 0x1d
    r13 = t39;

    // 0x140eed5af: or rdi, r13
    rdi = t40;

    // 0x140eed5bc: and rdi, rax
    rdi = t41;

    // 0x140eed5bf: movzx eax, r14b
    rax = t42;

    // 0x140eed5c3: shl rax, 0x3a
    rax = t43;

    // 0x140eed5c7: or rdi, rax
    rdi = t44;

    // 0x140eed5d4: mov rdx, rdi
    rdx = v4545;

    // 0x140eed5d7: xor rdx, rax
    rdx = t45;

    // 0x140eed5da: imul rdx, rax
    rdx = t46;

    // 0x140eed5de: mov rcx, rdx
    rcx = v4563;

    // 0x140eed5e1: shr rcx, 0x3c
    rcx = t47;

    // 0x140eed5e5: mov r13, rdx
    r13 = v4563;

    // 0x140eed5e8: shr r13, 0x20
    r13 = t48;

    // 0x140eed5ec: shr r13, cl
    r13 = t49;

    // 0x140eed5ef: xor r13, rdx
    r13 = t50;

    // 0x140eed5f2: imul r13, rax
    r13 = t51;

    // 0x140eed600: mov rdx, rdi
    rdx = v4545;

    // 0x140eed603: xor rdx, rax
    rdx = t52;

    // 0x140eed606: imul rdx, rax
    rdx = t53;

    // 0x140eed60a: mov rcx, rdx
    rcx = v4614;

    // 0x140eed60d: shr rcx, 0x3c
    rcx = t54;

    // 0x140eed611: mov r9, rdx
    r9 = v4614;

    // 0x140eed614: shr r9, 0x20
    r9 = t55;

    // 0x140eed618: shr r9, cl
    r9 = t56;

    // 0x140eed61b: xor r9, rdx
    r9 = t57;

    // 0x140eed61e: imul r9, rax
    r9 = t58;

    // 0x140eed622: xor r9, r13
    r9 = t59;

    // 0x140eed62f: xor rsi, r9
    rsi = t60;

    // 0x140eed63c: mov rdx, rdi
    rdx = v4545;

    // 0x140eed63f: xor rdx, rax
    rdx = t61;

    // 0x140eed642: imul rdx, rax
    rdx = t62;

    // 0x140eed646: mov rcx, rdx
    rcx = v4681;

    // 0x140eed649: shr rcx, 0x3c
    rcx = t63;

    // 0x140eed64d: mov r9, rdx
    r9 = v4681;

    // 0x140eed650: shr r9, 0x20
    r9 = t64;

    // 0x140eed654: shr r9, cl
    r9 = t65;

    // 0x140eed657: xor r9, rdx
    r9 = t66;

    // 0x140eed65a: imul r9, rax
    r9 = t67;

    // 0x140eed65e: xor r9, r13
    r9 = t68;

    // 0x140eed66b: xor rdx, r9
    rdx = t69;

    // 0x140eed678: xor rdi, rax
    rdi = t70;

    // 0x140eed67b: imul rdi, rax
    rdi = t71;

    // 0x140eed67f: mov rcx, rdi
    rcx = v4746;

    // 0x140eed682: shr rcx, 0x3c
    rcx = t72;

    // 0x140eed686: mov r9, rdi
    r9 = v4746;

    // 0x140eed689: shr r9, 0x20
    r9 = t73;

    // 0x140eed68d: shr r9, cl
    r9 = t74;

    // 0x140eed690: or rdx, rsi
    rdx = t75;

    // 0x140eed693: xor r9, rdi
    r9 = t76;

    // 0x140eed696: imul r9, rax
    r9 = t77;

    // 0x140eed69a: xor r9, r13
    r9 = t78;

    // 0x140eed6a7: xor rax, r9
    rax = t79;

    // 0x140eed6aa: and r14b, 0x20
    r14 = t80;

    // 0x140eed6ae: shr r14b, 5
    r14 = t81;

    // 0x140eed6b2: shr r8, 0x3f
    r8 = t82;

    // 0x140eed6b6: mov ecx, r8d
    rcx = t83;

    // 0x140eed6b9: xor cl, r14b
    rcx = t84;

    // 0x140eed6bc: and cl, r8b
    rcx = t85;

    // 0x140eed6bf: xor cl, r14b
    rcx = t86;

    // 0x140eed6c2: or rax, rdx
    rax = t87;

    // 0x140eed6c5: mov rax, qword ptr [rbp - 0x48]
    rax = v4059;

    // 0x140eed6d4: not cl
    rcx = t88;

    // 0x140eed6d6: setne al
    rax = t89;

    // 0x140eed6d9: and al, cl
    rax = t90;

    // 0x140eed6db: mov ecx, r8d
    rcx = t91;

    // 0x140eed6de: xor cl, al
    rcx = t92;

    // 0x140eed6e0: and cl, r8b
    rcx = t93;

    // 0x140eed6e3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3394;

    // 0x140eed6ea: sub rdx, r10
    rdx = v4902;

    // 0x140eed6ed: mov rsi, rdx
    rsi = v4910;

    // 0x140eed6ff: movzx eax, cl
    rax = t94;

    // 0x140eed709: imul r12, rax
    r12 = t95;

    // 0x140eed70d: add rdx, r12
    rdx = t96;

    // 0x140eed710: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2857;

    // 0x140eed717: add r15, r10
    r15 = v4966;

    // 0x140eed71a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2889;

    // 0x140eed722: add r15, rdx
    r15 = v4974;

    // 0x140eed72f: mov r14, qword ptr [rbp - 0x38]
    r14 = v2870;

    // 0x140eed753: mov r12, qword ptr [rbp - 0x20]
    r12 = v3900;

    // 0x140eed75e: sub r11, rdx
    r11 = v5040;

    // 0x140eed771: add rax, rdx
    rax = v5066;

    // 0x140eed779: add rax, rcx
    rax = v5074;

    // 0x140eed7bb: add rdx, rsi
    rdx = v5140;

    // 0x140eed7be: mov r9, qword ptr [rbp - 0x40]
    r9 = v2974;

    // 0x140eed7c2: mov rsi, r13
    rsi = v4863;

    // 0x140eed7c5: sub rsi, r9
    rsi = t97;

    // 0x140eed7d2: add rcx, rsi
    rcx = t98;

    // 0x140eed7d5: mov rsi, qword ptr [rbp - 8]
    rsi = v4123;

    // 0x140eed7d9: or rsi, rdi
    rsi = v5182;

    // 0x140eed7dc: imul rsi, rcx
    rsi = v5174;

    // 0x140eed7e0: mov r10, rsi
    r10 = v5191;

    // 0x140eed7ed: mov r13, qword ptr [rbp - 0x50]
    r13 = v2844;

    // 0x140eed7f1: mov r8, r13
    r8 = v5199;

    // 0x140eed7f4: xor r8, rdi
    r8 = t99;

    // 0x140eed7f7: imul r8, rdi
    r8 = t100;

    // 0x140eed7fb: mov rcx, r8
    rcx = v5210;

    // 0x140eed7fe: shr rcx, 0x3c
    rcx = t101;

    // 0x140eed802: mov rsi, r8
    rsi = v5210;

    // 0x140eed805: shr rsi, 0x20
    rsi = t102;

    // 0x140eed809: shr rsi, cl
    rsi = t103;

    // 0x140eed80c: add r10, r9
    r10 = t104;

    // 0x140eed816: xor rsi, r8
    rsi = t105;

    // 0x140eed819: imul rsi, rdi
    rsi = t106;

    // 0x140eed827: mov r8, r13
    r8 = v5199;

    // 0x140eed82a: xor r8, rdi
    r8 = t107;

    // 0x140eed82d: imul r8, rdi
    r8 = t108;

    // 0x140eed831: mov rcx, r8
    rcx = v5280;

    // 0x140eed834: shr rcx, 0x3c
    rcx = t109;

    // 0x140eed838: mov r9, r8
    r9 = v5280;

    // 0x140eed83b: shr r9, 0x20
    r9 = t110;

    // 0x140eed83f: shr r9, cl
    r9 = t111;

    // 0x140eed842: xor r9, r8
    r9 = t112;

    // 0x140eed845: mov r11, r9
    r11 = v5309;

    // 0x140eed852: mov r10, r13
    r10 = v5199;

    // 0x140eed855: xor r10, r9
    r10 = t113;

    // 0x140eed858: imul r10, r9
    r10 = t114;

    // 0x140eed85c: mov rcx, r10
    rcx = v5329;

    // 0x140eed85f: shr rcx, 0x3c
    rcx = t115;

    // 0x140eed863: mov r8, r10
    r8 = v5329;

    // 0x140eed866: shr r8, 0x20
    r8 = t116;

    // 0x140eed86a: shr r8, cl
    r8 = t117;

    // 0x140eed86d: imul r11, rdi
    r11 = t118;

    // 0x140eed871: xor r8, r10
    r8 = t119;

    // 0x140eed874: imul r8, r9
    r8 = t120;

    // 0x140eed878: xor r8, rsi
    r8 = t121;

    // 0x140eed885: mov r9, r13
    r9 = v5199;

    // 0x140eed888: xor r9, rdi
    r9 = t122;

    // 0x140eed88b: imul r9, rdi
    r9 = t123;

    // 0x140eed88f: mov rcx, r9
    rcx = v5391;

    // 0x140eed892: shr rcx, 0x3c
    rcx = t124;

    // 0x140eed896: mov r10, r9
    r10 = v5391;

    // 0x140eed899: shr r10, 0x20
    r10 = t125;

    // 0x140eed89d: shr r10, cl
    r10 = t126;

    // 0x140eed8aa: xor rcx, r8
    rcx = t127;

    // 0x140eed8ad: xor r10, r9
    r10 = t128;

    // 0x140eed8b0: imul r10, rdi
    r10 = t129;

    // 0x140eed8b4: xor r10, rsi
    r10 = t130;

    // 0x140eed8c1: xor rdi, r10
    rdi = t131;

    // 0x140eed8d6: mov r8, r11
    r8 = v5358;

    // 0x140eed8d9: xor r8, rsi
    r8 = t132;

    // 0x140eed8ea: add r11, r8
    r11 = t133;

    // 0x140eed8ef: or rdi, rcx
    rdi = t134;

    // 0x140eed8f2: sete bl
    rbx = t135;

    // 0x140eed8ff: mov r8, r13
    r8 = v5199;

    // 0x140eed902: xor r8, rdi
    r8 = t136;

    // 0x140eed905: imul r8, rdi
    r8 = t137;

    // 0x140eed909: mov rcx, r8
    rcx = v5537;

    // 0x140eed90c: shr rcx, 0x3c
    rcx = t138;

    // 0x140eed910: mov r9, r8
    r9 = v5537;

    // 0x140eed913: shr r9, 0x20
    r9 = t139;

    // 0x140eed917: shr r9, cl
    r9 = t140;

    // 0x140eed91a: xor r9, r8
    r9 = t141;

    // 0x140eed91d: imul r9, rdi
    r9 = t142;

    // 0x140eed921: xor r9, rsi
    r9 = t143;

    // 0x140eed933: sete sil
    rsi = t144;

    // 0x140eed937: mov r9, rsi
    r9 = v5601;

    // 0x140eed944: mov r8, r13
    r8 = v5199;

    // 0x140eed947: xor r8, rsi
    r8 = t145;

    // 0x140eed94a: imul r8, rsi
    r8 = t146;

    // 0x140eed94e: mov rcx, r8
    rcx = v5616;

    // 0x140eed951: shr rcx, 0x3c
    rcx = t147;

    // 0x140eed955: mov rdi, r8
    rdi = v5616;

    // 0x140eed958: shr rdi, 0x20
    rdi = t148;

    // 0x140eed95c: shr rdi, cl
    rdi = t149;

    // 0x140eed95f: and r9d, ebx
    r9 = t150;

    // 0x140eed966: xor rdi, r8
    rdi = t151;

    // 0x140eed969: imul rdi, rsi
    rdi = t152;

    // 0x140eed977: mov r8, r13
    r8 = v5199;

    // 0x140eed97a: xor r8, rsi
    r8 = t153;

    // 0x140eed97d: imul r8, rsi
    r8 = t154;

    // 0x140eed981: mov rcx, r8
    rcx = v5686;

    // 0x140eed984: shr rcx, 0x3c
    rcx = t155;

    // 0x140eed988: mov r10, r8
    r10 = v5686;

    // 0x140eed98b: shr r10, 0x20
    r10 = t156;

    // 0x140eed98f: shr r10, cl
    r10 = t157;

    // 0x140eed992: xor r10, r8
    r10 = t158;

    // 0x140eed995: imul r10, rsi
    r10 = t159;

    // 0x140eed999: imul r11, r9
    r11 = t160;

    // 0x140eed9b1: sub r9, r11
    r9 = t161;

    // 0x140eed9b8: xor r10, rdi
    r10 = t162;

    // 0x140eed9c7: xor rsi, r10
    rsi = t163;

    // 0x140eed9ca: setne cl
    rcx = t164;

    // 0x140eed9de: mov r10, r13
    r10 = v5199;

    // 0x140eed9e1: xor r10, r8
    r10 = t165;

    // 0x140eed9e4: imul r10, r8
    r10 = t166;

    // 0x140eed9e8: mov rcx, r10
    rcx = v5811;

    // 0x140eed9eb: shr rcx, 0x3c
    rcx = t167;

    // 0x140eed9ef: mov rbx, r10
    rbx = v5811;

    // 0x140eed9f2: shr rbx, 0x20
    rbx = t168;

    // 0x140eed9f6: shr rbx, cl
    rbx = t169;

    // 0x140eed9f9: xor rbx, r10
    rbx = t170;

    // 0x140eed9fc: imul rbx, r8
    rbx = t171;

    // 0x140eeda00: xor rbx, rdi
    rbx = t172;

    // 0x140eeda0f: xor r8, rbx
    r8 = t173;

    // 0x140eeda12: setne cl
    rcx = t174;

    // 0x140eeda26: mov rbx, r13
    rbx = v5199;

    // 0x140eeda29: xor rbx, r10
    rbx = t175;

    // 0x140eeda2c: imul rbx, r10
    rbx = t176;

    // 0x140eeda30: mov rcx, rbx
    rcx = v5898;

    // 0x140eeda33: shr rcx, 0x3c
    rcx = t177;

    // 0x140eeda37: mov r12, rbx
    r12 = v5898;

    // 0x140eeda3a: shr r12, 0x20
    r12 = t178;

    // 0x140eeda3e: shr r12, cl
    r12 = t179;

    // 0x140eeda41: xor r12, rbx
    r12 = t180;

    // 0x140eeda44: imul r12, r10
    r12 = t181;

    // 0x140eeda48: xor r12, rdi
    r12 = t182;

    // 0x140eeda58: xor rcx, r12
    rcx = t183;

    // 0x140eeda5b: setne r10b
    r10 = t184;

    // 0x140eeda66: or r8, rsi
    r8 = t185;

    // 0x140eeda6b: or r8, rcx
    r8 = t186;

    // 0x140eeda7c: sete sil
    rsi = t187;

    // 0x140eeda80: mov r10, rsi
    r10 = v5999;

    // 0x140eeda8d: mov r8, r13
    r8 = v5199;

    // 0x140eeda90: xor r8, rsi
    r8 = t188;

    // 0x140eeda93: imul r8, rsi
    r8 = t189;

    // 0x140eeda97: mov rcx, r8
    rcx = v6014;

    // 0x140eeda9a: shr rcx, 0x3c
    rcx = t190;

    // 0x140eeda9e: mov r15, r8
    r15 = v6014;

    // 0x140eedaa1: shr r15, 0x20
    r15 = t191;

    // 0x140eedaa5: shr r15, cl
    r15 = t192;

    // 0x140eedab6: mov rcx, r10
    rcx = v6001;

    // 0x140eedac3: xor r15, r8
    r15 = t193;

    // 0x140eedac6: imul r15, rsi
    r15 = t194;

    // 0x140eedaca: xor r15, rdi
    r15 = t195;

    // 0x140eedad4: add r9, r11
    r9 = v5726;

    // 0x140eedad7: mov rax, r15
    rax = v6087;

    // 0x140eedada: sub rax, r9
    rax = t196;

    // 0x140eedae7: add r10, rax
    r10 = t197;

    // 0x140eedaee: add r10, r9
    r10 = v6105;

    // 0x140eedafb: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2997;

    // 0x140eedb02: mov rsi, r8
    rsi = v6147;

    // 0x140eedb05: xor rsi, rax
    rsi = t198;

    // 0x140eedb08: imul rsi, rax
    rsi = t199;

    // 0x140eedb0c: mov rcx, rsi
    rcx = v6158;

    // 0x140eedb0f: shr rcx, 0x3c
    rcx = t200;

    // 0x140eedb13: mov rdx, rsi
    rdx = v6158;

    // 0x140eedb16: shr rdx, 0x20
    rdx = t201;

    // 0x140eedb1a: shr rdx, cl
    rdx = t202;

    // 0x140eedb27: mov r11, r8
    r11 = v6147;

    // 0x140eedb2a: xor r11, r9
    r11 = t203;

    // 0x140eedb2d: imul r11, r9
    r11 = t204;

    // 0x140eedb31: mov rcx, r11
    rcx = v6198;

    // 0x140eedb34: shr rcx, 0x3c
    rcx = t205;

    // 0x140eedb38: mov rdi, r11
    rdi = v6198;

    // 0x140eedb3b: shr rdi, 0x20
    rdi = t206;

    // 0x140eedb3f: shr rdi, cl
    rdi = t207;

    // 0x140eedb42: xor rdx, rsi
    rdx = t208;

    // 0x140eedb45: imul rdx, rax
    rdx = t209;

    // 0x140eedb49: xor rdi, r11
    rdi = t210;

    // 0x140eedb4c: imul rdi, r9
    rdi = t211;

    // 0x140eedb50: xor rdx, rdi
    rdx = t212;

    // 0x140eedb5d: xor rax, rdx
    rax = t213;

    // 0x140eedb6a: mov rsi, r8
    rsi = v6147;

    // 0x140eedb6d: xor rsi, rdx
    rsi = t214;

    // 0x140eedb70: imul rsi, rdx
    rsi = t215;

    // 0x140eedb74: mov rcx, rsi
    rcx = v6276;

    // 0x140eedb77: shr rcx, 0x3c
    rcx = t216;

    // 0x140eedb7b: mov r9, rsi
    r9 = v6276;

    // 0x140eedb7e: shr r9, 0x20
    r9 = t217;

    // 0x140eedb82: shr r9, cl
    r9 = t218;

    // 0x140eedb85: xor r9, rsi
    r9 = t219;

    // 0x140eedb88: imul r9, rdx
    r9 = t220;

    // 0x140eedb8c: xor r9, rdi
    r9 = t221;

    // 0x140eedb99: xor rdx, r9
    rdx = t222;

    // 0x140eedba6: mov r9, r8
    r9 = v6147;

    // 0x140eedba9: xor r9, rsi
    r9 = t223;

    // 0x140eedbac: imul r9, rsi
    r9 = t224;

    // 0x140eedbb0: mov rcx, r9
    rcx = v6343;

    // 0x140eedbb3: shr rcx, 0x3c
    rcx = t225;

    // 0x140eedbb7: mov r11, r9
    r11 = v6343;

    // 0x140eedbba: shr r11, 0x20
    r11 = t226;

    // 0x140eedbbe: shr r11, cl
    r11 = t227;

    // 0x140eedbc1: or rdx, rax
    rdx = t228;

    // 0x140eedbc4: xor r11, r9
    r11 = t229;

    // 0x140eedbc7: imul r11, rsi
    r11 = t230;

    // 0x140eedbcb: xor r11, rdi
    r11 = t231;

    // 0x140eedbd8: xor rax, r11
    rax = t232;

    // 0x140eedbdb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4153;

    // 0x140eedbee: sub r12, r10
    r12 = t233;

    // 0x140eedbfc: or rax, rdx
    rax = t234;

    // 0x140eedc04: sete al
    rax = t235;

    // 0x140eedc09: mov r9, rax
    r9 = v6455;

    // 0x140eedc1a: mov rdx, r8
    rdx = v6147;

    // 0x140eedc1d: xor rdx, rax
    rdx = t236;

    // 0x140eedc20: imul rdx, rax
    rdx = t237;

    // 0x140eedc24: mov rcx, rdx
    rcx = v6486;

    // 0x140eedc27: shr rcx, 0x3c
    rcx = t238;

    // 0x140eedc2b: mov rsi, rdx
    rsi = v6486;

    // 0x140eedc2e: shr rsi, 0x20
    rsi = t239;

    // 0x140eedc32: shr rsi, cl
    rsi = t240;

    // 0x140eedc35: xor rsi, rdx
    rsi = t241;

    // 0x140eedc38: imul rsi, rax
    rsi = t242;

    // 0x140eedc3c: xor rsi, rdi
    rsi = t243;

    // 0x140eedc43: mov rcx, rsi
    rcx = v6526;

    // 0x140eedc46: sub rcx, r10
    rcx = t244;

    // 0x140eedc49: sub rcx, r12
    rcx = v6546;

    // 0x140eedc56: add rax, rcx
    rax = t245;

    // 0x140eedc60: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2889;

    // 0x140eedc6b: lea rcx, [r10 + r12]
    rcx = v6137;

    // 0x140eedc6f: add rcx, rax
    rcx = v6589;

    // 0x140eedc7c: sub rdx, rcx
    rdx = t246;

    // 0x140eedc83: add rcx, rdx
    rcx = v6591;

    // 0x140eedc90: sub rsi, rcx
    rsi = t247;

    // 0x140eedc93: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4939;

    // 0x140eedc9a: and cl, dil
    rcx = t248;

    // 0x140eedc9d: add r10, qword ptr [rbp - 0x80]
    r10 = t249;

    // 0x140eedca1: add r10, r12
    r10 = v6640;

    // 0x140eedca4: add r10, rax
    r10 = v6648;

    // 0x140eedca7: add r10, rdx
    r10 = v6656;

    // 0x140eedcb5: add r10, rsi
    r10 = v6664;

    // 0x140eedcb8: mov rax, rbx
    rax = v5997;

    // 0x140eedce7: add r15, rbx
    r15 = v5997;

    // 0x140eedcea: sub r12, rbx
    r12 = v6711;

    // 0x140eedced: mov esi, r8d
    rsi = t250;

    // 0x140eedcf5: and esi, edx
    rsi = t251;

    // 0x140eedcfc: mov ecx, r8d
    rcx = t252;

    // 0x140eedcff: and ecx, eax
    rcx = t253;

    // 0x140eedd01: add ecx, ecx
    rcx = t254;

    // 0x140eedd03: add eax, r8d
    rax = t255;

    // 0x140eedd06: and eax, edx
    rax = t256;

    // 0x140eedd08: neg ecx
    rcx = t257;

    // 0x140eedd0a: lea edi, [r8 + rcx]
    rdi = t258;

    // 0x140eedd0e: add edi, 0x38e596
    rdi = t259;

    // 0x140eedd14: and edi, edx
    rdi = t260;

    // 0x140eedd16: mov r13, r8
    r13 = v6147;

    // 0x140eedd19: shr r13, 0x1a
    r13 = t261;

    // 0x140eedd1d: mov r9d, r13d
    r9 = t262;

    // 0x140eedd20: and r9d, edx
    r9 = t263;

    // 0x140eedd23: mov rcx, r8
    rcx = v6147;

    // 0x140eedd26: shr rcx, 0x19
    rcx = t264;

    // 0x140eedd2a: and ecx, 0x710dce
    rcx = t265;

    // 0x140eedd34: seta bl
    rbx = t266;

    // 0x140eedd39: adc r13d, 0x3886e7
    r13 = t267;

    // 0x140eedd40: mov eax, r13d
    rax = t267;

    // 0x140eedd43: sub eax, ecx
    rax = t268;

    // 0x140eedd45: sub eax, ebx
    rax = t269;

    // 0x140eedd47: mov esi, eax
    rsi = t269;

    // 0x140eedd49: shl rax, 0x1a
    rax = t270;

    // 0x140eedd4d: or rdi, rax
    rdi = t271;

    // 0x140eedd50: and esi, edx
    rsi = t272;

    // 0x140eedd52: and r13d, edx
    r13 = t273;

    // 0x140eedd55: mov rax, r8
    rax = v6147;

    // 0x140eedd58: shr rax, 0x34
    rax = t274;

    // 0x140eedd5c: shr r8, 0x33
    r8 = t275;

    // 0x140eedd60: and r8d, 0x850
    r8 = t276;

    // 0x140eedd6c: seta dl
    rdx = t277;

    // 0x140eedd71: or ecx, ebx
    rcx = t278;

    // 0x140eedd73: sete sil
    rsi = t279;

    // 0x140eedd77: and esi, ebx
    rsi = t280;

    // 0x140eedd79: or esi, edx
    rsi = t281;

    // 0x140eedd7b: or esi, r8d
    rsi = t282;

    // 0x140eedd81: adc ax, 0
    rax = t283;

    // 0x140eedd8f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5239;

    // 0x140eedd9d: sub eax, esi
    rax = t284;

    // 0x140eedda9: and rdi, rcx
    rdi = t285;

    // 0x140eeddac: add eax, 0xc28
    rax = t286;

    // 0x140eeddb1: shl rax, 0x34
    rax = t287;

    // 0x140eeddb5: or rdi, rax
    rdi = t288;

    // 0x140eeddc2: imul rcx, rdi
    rcx = t289;

    // 0x140eeddc6: lea rsi, [r12 + rdi]
    rsi = v7096;

    // 0x140eeddca: add rcx, r12
    rcx = v7105;

    // 0x140eeddd7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2805;

    // 0x140eeddde: imul rax, rdi
    rax = t290;

    // 0x140eedde2: add rax, r12
    rax = v7123;

    // 0x140eeddef: imul rdx, rdi
    rdx = t291;

    // 0x140eeddf3: add rdi, r12
    rdi = v7121;

    // 0x140eeddf6: add rdx, r12
    rdx = v7137;

    // 0x140eeddf9: mov r8, qword ptr [rbp - 0x40]
    r8 = v5732;

    // 0x140eede01: add r15, rsi
    r15 = v7159;

    // 0x140eede04: sub rcx, rsi
    rcx = v7111;

    // 0x140eede07: sub rax, rsi
    rax = v7127;

    // 0x140eede0a: sub rdi, rsi
    rdi = v7141;

    // 0x140eede0d: sub rdx, rsi
    rdx = v7149;

    // 0x140eede10: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6058;

    // 0x140eede1b: add r15, rcx
    r15 = v7205;

    // 0x140eede1e: sub rax, rcx
    rax = v7179;

    // 0x140eede21: sub rdi, rcx
    rdi = v7187;

    // 0x140eede24: sub rdx, rcx
    rdx = v7195;

    // 0x140eede27: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6427;

    // 0x140eede2f: add r15, rax
    r15 = v7243;

    // 0x140eede32: sub rdi, rax
    rdi = v7225;

    // 0x140eede35: sub rdx, rax
    rdx = v7233;

    // 0x140eede38: mov rax, rdi
    rax = v7255;

    // 0x140eede3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6455;

    // 0x140eede43: add r15, rax
    r15 = v7275;

    // 0x140eede46: sub rdx, rax
    rdx = v7263;

    // 0x140eede49: sub rdi, rax
    rdi = v7255;

    // 0x140eede50: add r15, rdx
    r15 = v7303;

    // 0x140eede53: sub rdi, rdx
    rdi = v7295;

    // 0x140eede56: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6672;

    // 0x140eede5e: add rdi, r15
    rdi = v7307;

    // 0x140eede6b: add rax, r10
    rax = t292;

    // 0x140eede6e: add rax, 0x70b90
    rax = t293;

    // 0x140eede78: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140eede8e: mov r9, qword ptr [rbp - 8]
    r9 = v4123;

    // 0x140eede92: or r9, r14
    r9 = v7401;

    // 0x140eede95: or r9, rax
    r9 = v7403;

    // 0x140eede98: or r9, rcx
    r9 = v7410;

    // 0x140eede9b: mov r15, rcx
    r15 = v7273;

    // 0x140eede9e: or r9, rdx
    r9 = v7417;

    // 0x140eedeaf: imul rax, r9
    rax = v7444;

    // 0x140eedec0: imul rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x140eedeca: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5787;

    // 0x140eeded1: mov rax, rcx
    rax = v7475;

    // 0x140eeded4: mov r9, qword ptr [rbp - 0x98]
    r9 = v5961;

    // 0x140eededb: or rax, r9
    rax = t294;

    // 0x140eedede: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5874;

    // 0x140eedee5: mov r12, rdx
    r12 = v7488;

    // 0x140eedee8: or r12, rax
    r12 = t295;

    // 0x140eedeeb: or cl, r9b
    rcx = t296;

    // 0x140eedeee: mov rax, qword ptr [rbp - 0xd8]
    rax = v3870;

    // 0x140eedef5: or r12, rax
    r12 = t297;

    // 0x140eedefb: or dl, al
    rdx = t298;

    // 0x140eedefd: mov rax, rdx
    rax = v7522;

    // 0x140eedf00: or al, cl
    rax = t299;

    // 0x140eedf02: and al, dil
    rax = t300;

    // 0x140eedf05: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6087;

    // 0x140eedf0c: sub rcx, qword ptr [rbp - 0x30]
    rcx = t301;

    // 0x140eedf1a: add r11, rcx
    r11 = t302;

    // 0x140eedf1d: mov rdi, r15
    rdi = v7424;

    // 0x140eedf20: or rdi, rbx
    rdi = v7241;

    // 0x140eedf23: or r12, rdi
    r12 = v7508;

    // 0x140eedf26: movzx r10d, al
    r10 = t303;

    // 0x140eedf2a: or r10, r14
    r10 = v7583;

    // 0x140eedf2d: or r10, rdi
    r10 = v7585;

    // 0x140eedf30: mov rcx, rsi
    rcx = v7203;

    // 0x140eedf33: or rdi, rsi
    rdi = v7203;

    // 0x140eedf44: imul rsi, qword ptr [rbp - 0x18]
    rsi = t304;

    // 0x140eedf53: add r13, rsi
    r13 = t305;

    // 0x140eedf5a: sub rsi, r13
    rsi = v7614;

    // 0x140eedf67: lea rax, [rsi + rdx]
    rax = t306;

    // 0x140eedf73: mov r9, qword ptr [rbp - 0x70]
    r9 = v3023;

    // 0x140eedf97: add rdx, r9
    rdx = v7659;

    // 0x140eedfa4: imul rcx, r9
    rcx = t307;

    // 0x140eedfa8: add rcx, r8
    rcx = v7687;

    // 0x140eedfaf: add rdx, rcx
    rdx = v7677;

    // 0x140eedfb2: sub r8, rcx
    r8 = v7673;

    // 0x140eedfbf: imul r9, rcx
    r9 = t308;

    // 0x140eedfc3: mov rcx, r8
    rcx = v7711;

    // 0x140eedfca: add rdx, rcx
    rdx = v7703;

    // 0x140eedfcd: add r9, r8
    r9 = v7721;

    // 0x140eedfd0: sub r9, rcx
    r9 = v7739;

    // 0x140eedfd3: sub r8, rcx
    r8 = v7711;

    // 0x140eedfd6: mov r15, r14
    r15 = v6587;

    // 0x140eedfdd: add rdx, r9
    rdx = v7731;

    // 0x140eedfe0: sub r8, r9
    r8 = v7755;

    // 0x140eedfe3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6672;

    // 0x140eedfeb: add r8, rdx
    r8 = v7769;

    // 0x140eedfee: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x140eee003: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3036;

    // 0x140eee00a: mov rdx, rbx
    rdx = v7814;

    // 0x140eee027: add r9, rdx
    r9 = v7818;

    // 0x140eee036: add rdx, rbx
    rdx = v7842;

    // 0x140eee043: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4059;

    // 0x140eee047: imul r8, rbx
    r8 = t309;

    // 0x140eee04b: imul rbx, r14
    rbx = t310;

    // 0x140eee04f: add r8, rdx
    r8 = v7864;

    // 0x140eee052: add rbx, rdx
    rbx = v7868;

    // 0x140eee059: mov r14, r15
    r14 = v7763;

    // 0x140eee05c: add r9, r8
    r9 = v7888;

    // 0x140eee05f: sub rbx, r8
    rbx = v7880;

    // 0x140eee066: add rbx, r9
    rbx = v7894;

    // 0x140eee069: mov r15, rax
    r15 = v7799;

    // 0x140eee073: or r10, rcx
    r10 = v7592;

    // 0x140eee076: mov rbx, rcx
    rbx = v7785;

    // 0x140eee083: imul rcx, r10
    rcx = t311;

    // 0x140eee091: add rax, rcx
    rax = t312;

    // 0x140eee094: imul rax, qword ptr [rbp - 0xf8]
    rax = t313;

    // 0x140eee0ad: mov rdx, qword ptr [rbp - 8]
    rdx = v7426;

    // 0x140eee0b1: imul rax, rdx
    rax = v7975;

    // 0x140eee0db: imul rax, rdx
    rax = v8008;

    // 0x140eee0ec: imul rcx, qword ptr [rbp - 0x108]
    rcx = v3075;

    // 0x140eee0fb: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3983;

    // 0x140eee102: mov rax, r8
    rax = v8039;

    // 0x140eee105: mov r9, qword ptr [rbp - 0x18]
    r9 = v5646;

    // 0x140eee109: imul rax, r9
    rax = t314;

    // 0x140eee117: imul rcx, rax
    rcx = t315;

    // 0x140eee125: imul rdx, rax
    rdx = t316;

    // 0x140eee129: add rcx, r8
    rcx = t317;

    // 0x140eee12c: sub rdx, r8
    rdx = t318;

    // 0x140eee12f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5997;

    // 0x140eee136: add r8, rdx
    r8 = v8069;

    // 0x140eee139: mov rax, r8
    rax = v8079;

    // 0x140eee141: add rdx, qword ptr [rbp - 0x110]
    rdx = t319;

    // 0x140eee148: add rcx, rax
    rcx = v8061;

    // 0x140eee14b: sub rdx, rax
    rdx = v8093;

    // 0x140eee14e: sub r8, rax
    r8 = v8079;

    // 0x140eee155: add rcx, rdi
    rcx = v8101;

    // 0x140eee158: sub r8, rdi
    r8 = v8117;

    // 0x140eee15b: sub rdx, rdi
    rdx = v8109;

    // 0x140eee162: add rcx, r8
    rcx = v8129;

    // 0x140eee165: sub rdx, r8
    rdx = v8145;

    // 0x140eee16c: add rdx, rcx
    rdx = v8157;

    // 0x140eee176: add r11, qword ptr [rbp - 0x30]
    r11 = v5482;

    // 0x140eee184: sub rax, r11
    rax = t320;

    // 0x140eee187: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6427;

    // 0x140eee18f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6526;

    // 0x140eee193: sub rcx, r11
    rcx = t321;

    // 0x140eee196: sub rcx, rax
    rcx = v8222;

    // 0x140eee199: mov rdx, rcx
    rdx = v8230;

    // 0x140eee1a6: add rcx, rdx
    rcx = t322;

    // 0x140eee1a9: add rax, r11
    rax = v8196;

    // 0x140eee1ac: mov r11, qword ptr [rbp - 0x28]
    r11 = v6455;

    // 0x140eee1b4: add rax, rcx
    rax = v8250;

    // 0x140eee1c1: sub rcx, rax
    rcx = t323;

    // 0x140eee1c8: add rcx, rax
    rcx = v8264;

    // 0x140eee1d5: sub rax, rcx
    rax = t324;

    // 0x140eee1d8: add rcx, qword ptr [rbp - 0x80]
    rcx = t325;

    // 0x140eee1e6: add rdx, rcx
    rdx = t326;

    // 0x140eee1ed: add rdx, rax
    rdx = v8314;

    // 0x140eee201: imul rax, r9
    rax = t327;

    // 0x140eee205: mov r9, qword ptr [rbp - 0x58]
    r9 = v7644;

    // 0x140eee209: sub rsi, r9
    rsi = v7632;

    // 0x140eee216: add rcx, rsi
    rcx = t328;

    // 0x140eee21d: sub rsi, rcx
    rsi = v8353;

    // 0x140eee22a: add rdx, rsi
    rdx = t329;

    // 0x140eee231: sub rsi, rdx
    rsi = v8375;

    // 0x140eee23e: add rdi, rsi
    rdi = t330;

    // 0x140eee245: sub rsi, rdi
    rsi = v8397;

    // 0x140eee252: add rsi, r8
    rsi = t331;

    // 0x140eee259: add rax, qword ptr [rbp - 0x78]
    rax = t332;

    // 0x140eee25d: add rax, r13
    rax = v8441;

    // 0x140eee260: add rax, r9
    rax = v8449;

    // 0x140eee263: add rax, rcx
    rax = v8457;

    // 0x140eee266: add rax, rdx
    rax = v8465;

    // 0x140eee269: add rax, rdi
    rax = v8473;

    // 0x140eee26c: add rax, rsi
    rax = v8481;

    // 0x140eee279: add rcx, rax
    rcx = t333;

    // 0x140eee27c: add rcx, qword ptr [rbp - 0x38]
    rcx = t334;

    // 0x140eee280: mov r12, r15
    r12 = v7922;

    // 0x140eee28a: pop rbp
    rbp = v2057;

    // 0x14044b93b: mov rsp, r12
    rsp = v8515;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7329;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7460;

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
    r9 = v7791;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7914;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7960;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7993;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8024;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8177;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8599;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8543;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8543;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8673;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8673;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v8695;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v8709;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v8726;

    // 0x1401b08d2: xor rcx, rax
    rcx = v8728;

    // 0x1401b08ed: xor r8, rax
    r8 = v8748;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v8763;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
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
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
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
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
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
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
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
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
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
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t377;
    *(uint8_t*)0x7fff001fef3e = t378;
    *(uint8_t*)0x7fff001fef3d = t379;
    *(uint8_t*)0x7fff001fef3c = t380;
    *(uint8_t*)0x7fff001fef3b = t381;
    *(uint8_t*)0x7fff001fef3a = t382;
    *(uint8_t*)0x7fff001fef39 = t383;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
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
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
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

    // 0x1403c7005: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14229428d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14229429e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140eed0a8: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140eed0b7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x5a;
    *(uint8_t*)0x7fff001fedb6 = 0xe;
    *(uint8_t*)0x7fff001fedb5 = 0x51;
    *(uint8_t*)0x7fff001fedb4 = 0x7a;
    *(uint8_t*)0x7fff001fedb3 = 0x79;
    *(uint8_t*)0x7fff001fedb2 = 0xb0;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140eed0c0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t419;
    *(uint8_t*)0x7fff001fed56 = t420;
    *(uint8_t*)0x7fff001fed55 = t421;
    *(uint8_t*)0x7fff001fed54 = t422;
    *(uint8_t*)0x7fff001fed53 = t423;
    *(uint8_t*)0x7fff001fed52 = t424;
    *(uint8_t*)0x7fff001fed51 = t425;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x140eed0cc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t426;
    *(uint8_t*)0x7fff001fedde = t427;
    *(uint8_t*)0x7fff001feddd = t428;
    *(uint8_t*)0x7fff001feddc = t429;
    *(uint8_t*)0x7fff001feddb = t430;
    *(uint8_t*)0x7fff001fedda = t431;
    *(uint8_t*)0x7fff001fedd9 = t432;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x140eed0d5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x140eed0de: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t433;
    *(uint8_t*)0x7fff001fede6 = t434;
    *(uint8_t*)0x7fff001fede5 = t435;
    *(uint8_t*)0x7fff001fede4 = t436;
    *(uint8_t*)0x7fff001fede3 = t437;
    *(uint8_t*)0x7fff001fede2 = t438;
    *(uint8_t*)0x7fff001fede1 = t439;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x140eed0ea: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x140eed102: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1b04cfca3c6a2c52;

    // 0x140eed10b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x140eed126: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2915;

    // 0x140eed14a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x140eed156: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t440;
    *(uint8_t*)0x7fff001fedf6 = t441;
    *(uint8_t*)0x7fff001fedf5 = t442;
    *(uint8_t*)0x7fff001fedf4 = t443;
    *(uint8_t*)0x7fff001fedf3 = t444;
    *(uint8_t*)0x7fff001fedf2 = t445;
    *(uint8_t*)0x7fff001fedf1 = t446;
    *(uint64_t*)0x7fff001fedf0 = v2974;

    // 0x140eed166: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t447;
    *(uint8_t*)0x7fff001fed66 = t448;
    *(uint8_t*)0x7fff001fed65 = t449;
    *(uint8_t*)0x7fff001fed64 = t450;
    *(uint8_t*)0x7fff001fed63 = t451;
    *(uint8_t*)0x7fff001fed62 = t452;
    *(uint8_t*)0x7fff001fed61 = t453;
    *(uint64_t*)0x7fff001fed60 = v2997;

    // 0x140eed175: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3010;

    // 0x140eed181: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t454;
    *(uint8_t*)0x7fff001fedc6 = t455;
    *(uint8_t*)0x7fff001fedc5 = t456;
    *(uint8_t*)0x7fff001fedc4 = t457;
    *(uint8_t*)0x7fff001fedc3 = t458;
    *(uint8_t*)0x7fff001fedc2 = t459;
    *(uint8_t*)0x7fff001fedc1 = t460;
    *(uint64_t*)0x7fff001fedc0 = v3023;

    // 0x140eed18d: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3036;

    // 0x140eed19c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v3049;

    // 0x140eed1ab: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3062;

    // 0x140eed1ba: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t468;
    *(uint8_t*)0x7fff001fed2e = t469;
    *(uint8_t*)0x7fff001fed2d = t470;
    *(uint8_t*)0x7fff001fed2c = t471;
    *(uint8_t*)0x7fff001fed2b = t472;
    *(uint8_t*)0x7fff001fed2a = t473;
    *(uint8_t*)0x7fff001fed29 = t474;
    *(uint64_t*)0x7fff001fed28 = v3075;

    // 0x140eed1c9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t475;
    *(uint8_t*)0x7fff001fed26 = t476;
    *(uint8_t*)0x7fff001fed25 = t477;
    *(uint8_t*)0x7fff001fed24 = t478;
    *(uint8_t*)0x7fff001fed23 = t479;
    *(uint8_t*)0x7fff001fed22 = t480;
    *(uint8_t*)0x7fff001fed21 = t481;
    *(uint64_t*)0x7fff001fed20 = v3088;

    // 0x140eed264: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eed270: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eed27d: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x2ae31;

    // 0x140eed2af: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3394;

    // 0x140eed30a: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xf93d51cf;

    // 0x140eed32e: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x140eed334: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x2;

    // 0x140eed377: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xe9;

    // 0x140eed37e: cmp r8b, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x140eed3a6: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x140eed3c0: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x140eed3f3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf985ced6b4295257;

    // 0x140eed3f9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3870;

    // 0x140eed40c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf985ced6b4295258;

    // 0x140eed43c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3900;

    // 0x140eed455: mov ecx, dword ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t482;

    // 0x140eed458: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t483;
    *(uint8_t*)0x7fff001fed4e = t484;
    *(uint8_t*)0x7fff001fed4d = t485;
    *(uint8_t*)0x7fff001fed4c = t486;
    *(uint8_t*)0x7fff001fed4b = v1079;
    *(uint8_t*)0x7fff001fed4a = v1077;
    *(uint8_t*)0x7fff001fed49 = v1075;
    *(uint64_t*)0x7fff001fed48 = v3983;

    // 0x140eed463: lea eax, [rcx + 1]
    *(bytes<0>*)<sym> = t487;

    // 0x140eed46b: and eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x140eed473: shr esi, 0x14
    *(bytes<0>*)<sym> = t489;

    // 0x140eed476: cmp eax, 1
    *(bytes<0>*)<sym> = t490;

    // 0x140eed47d: mov ecx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x140eed47f: shl ecx, 0x14
    *(bytes<0>*)<sym> = t492;

    // 0x140eed482: or ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140eed4bf: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x56cd397d88f285dd;

    // 0x140eed4c6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4123;

    // 0x140eed4d7: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x56cd397d88f285de;

    // 0x140eed4de: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4153;

    // 0x140eed50f: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140eed541: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v4059;

    // 0x140eed545: neg ecx
    *(bytes<0>*)<sym> = t501;

    // 0x140eed547: and ecx, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x140eed54a: mov edi, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x140eed54d: sub edi, eax
    *(bytes<0>*)<sym> = t504;

    // 0x140eed54f: and edi, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x140eed554: cmp ecx, edi
    *(bytes<0>*)<sym> = t506;

    // 0x140eed560: add r13d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x140eed563: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t508;

    // 0x140eed56f: shr esi, 9
    *(bytes<0>*)<sym> = t509;

    // 0x140eed572: and esi, 7
    *(bytes<0>*)<sym> = t510;

    // 0x140eed577: test ecx, ecx
    *(bytes<0>*)<sym> = v4288;

    // 0x140eed57c: sub r13d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x140eed57f: sub r13d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x140eed585: and ecx, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x140eed588: add esi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x140eed58a: neg esi
    *(bytes<0>*)<sym> = t515;

    // 0x140eed58c: and r14d, esi
    *(bytes<0>*)<sym> = t516;

    // 0x140eed58f: cmp r14d, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x140eed59c: test esi, esi
    *(bytes<0>*)<sym> = v4436;

    // 0x140eed5bf: movzx eax, r14b
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x140eed6b6: mov ecx, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x140eed6d0: mov dword ptr [rbx + r13], eax
    *(uint8_t*)0x7fff001fedab = t498;
    *(uint8_t*)0x7fff001fedaa = t499;
    *(uint8_t*)0x7fff001feda9 = t500;
    *(uint8_t*)0x7fff001feda8 = t521;
    *(uint32_t*)0x7fff001feda8 = v4058;

    // 0x140eed6db: mov ecx, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x140eed6ff: movzx eax, cl
    *(bytes<0>*)<sym> = t522;

    // 0x140eed702: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t523;
    *(uint8_t*)0x7fff001fed96 = t524;
    *(uint8_t*)0x7fff001fed95 = t525;
    *(uint8_t*)0x7fff001fed94 = t526;
    *(uint8_t*)0x7fff001fed93 = t527;
    *(uint8_t*)0x7fff001fed92 = t528;
    *(uint8_t*)0x7fff001fed91 = t529;
    *(uint64_t*)0x7fff001fed90 = v4939;

    // 0x140eed80f: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t530;
    *(uint8_t*)0x7fff001fed86 = t531;
    *(uint8_t*)0x7fff001fed85 = t532;
    *(uint8_t*)0x7fff001fed84 = t533;
    *(uint8_t*)0x7fff001fed83 = t534;
    *(uint8_t*)0x7fff001fed82 = t535;
    *(uint8_t*)0x7fff001fed81 = t536;
    *(uint64_t*)0x7fff001fed80 = v5239;

    // 0x140eed8d3: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0xaa;
    *(uint8_t*)0x7fff001fedd6 = 0xd3;
    *(uint8_t*)0x7fff001fedd5 = 0xec;
    *(uint8_t*)0x7fff001fedd4 = 0x74;
    *(uint32_t*)0x7fff001fedd4 = 0xaad3ec74;

    // 0x140eed8dc: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t537;
    *(uint8_t*)0x7fff001fee06 = t538;
    *(uint8_t*)0x7fff001fee05 = t539;
    *(uint8_t*)0x7fff001fee04 = t540;
    *(uint8_t*)0x7fff001fee03 = t541;
    *(uint8_t*)0x7fff001fee02 = t542;
    *(uint8_t*)0x7fff001fee01 = t543;
    *(uint64_t*)0x7fff001fee00 = v5482;

    // 0x140eed930: cmp r9, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x140eed95f: and r9d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x140eed962: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t546;
    *(uint8_t*)0x7fff001fee1e = t547;
    *(uint8_t*)0x7fff001fee1d = t548;
    *(uint8_t*)0x7fff001fee1c = t549;
    *(uint8_t*)0x7fff001fee1b = t550;
    *(uint8_t*)0x7fff001fee1a = t551;
    *(uint8_t*)0x7fff001fee19 = t552;
    *(uint64_t*)0x7fff001fee18 = v5646;

    // 0x140eed9a3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5732;

    // 0x140eed9cd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5787;

    // 0x140eeda15: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5874;

    // 0x140eeda5f: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5961;

    // 0x140eedab2: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5152;

    // 0x140eedabc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6058;

    // 0x140eedacd: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t553;
    *(uint8_t*)0x7fff001fed6e = t554;
    *(uint8_t*)0x7fff001fed6d = t555;
    *(uint8_t*)0x7fff001fed6c = t556;
    *(uint8_t*)0x7fff001fed6b = t557;
    *(uint8_t*)0x7fff001fed6a = t558;
    *(uint8_t*)0x7fff001fed69 = t559;
    *(uint64_t*)0x7fff001fed68 = v6087;

    // 0x140eedbf4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6427;

    // 0x140eedc0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6455;

    // 0x140eedc3f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t560;
    *(uint8_t*)0x7fff001fede6 = t561;
    *(uint8_t*)0x7fff001fede5 = t562;
    *(uint8_t*)0x7fff001fede4 = t563;
    *(uint8_t*)0x7fff001fede3 = t564;
    *(uint8_t*)0x7fff001fede2 = t565;
    *(uint8_t*)0x7fff001fede1 = t566;
    *(uint64_t*)0x7fff001fede0 = v6526;

    // 0x140eedcad: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6672;

    // 0x140eedce0: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5997;

    // 0x140eedced: mov esi, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x140eedcf5: and esi, edx
    *(bytes<0>*)<sym> = t568;

    // 0x140eedcfc: mov ecx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x140eedcff: and ecx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x140eedd01: add ecx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140eedd03: add eax, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x140eedd06: and eax, edx
    *(bytes<0>*)<sym> = t572;

    // 0x140eedd08: neg ecx
    *(bytes<0>*)<sym> = t573;

    // 0x140eedd0a: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t574;

    // 0x140eedd0e: add edi, 0x38e596
    *(bytes<0>*)<sym> = t575;

    // 0x140eedd14: and edi, edx
    *(bytes<0>*)<sym> = t576;

    // 0x140eedd1d: mov r9d, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x140eedd20: and r9d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x140eedd2a: and ecx, 0x710dce
    *(bytes<0>*)<sym> = t579;

    // 0x140eedd32: cmp edi, eax
    *(bytes<0>*)<sym> = t580;

    // 0x140eedd37: cmp eax, esi
    *(bytes<0>*)<sym> = t581;

    // 0x140eedd39: adc r13d, 0x3886e7
    *(bytes<0>*)<sym> = t582;

    // 0x140eedd43: sub eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x140eedd45: sub eax, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x140eedd50: and esi, edx
    *(bytes<0>*)<sym> = t585;

    // 0x140eedd52: and r13d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x140eedd60: and r8d, 0x850
    *(bytes<0>*)<sym> = t587;

    // 0x140eedd69: cmp esi, r13d
    *(bytes<0>*)<sym> = t588;

    // 0x140eedd71: or ecx, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x140eedd77: and esi, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140eedd79: or esi, edx
    *(bytes<0>*)<sym> = t591;

    // 0x140eedd7b: or esi, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x140eedd7e: cmp r13d, r9d
    *(bytes<0>*)<sym> = t593;

    // 0x140eedd99: mov word ptr [rcx + rdx], bx
    *(uint8_t*)0x7fff001feda9 = 0xec;
    *(uint8_t*)0x7fff001feda8 = 0x74;
    *(uint16_t*)0x7fff001feda8 = 0xec74;

    // 0x140eedd9d: sub eax, esi
    *(bytes<0>*)<sym> = t594;

    // 0x140eeddac: add eax, 0xc28
    *(bytes<0>*)<sym> = t595;

    // 0x140eede74: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v7347;

    // 0x140eede7c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t596;
    *(uint8_t*)0x7fff001fee46 = t597;
    *(uint8_t*)0x7fff001fee45 = t598;
    *(uint8_t*)0x7fff001fee44 = t599;
    *(uint8_t*)0x7fff001fee43 = t600;
    *(uint8_t*)0x7fff001fee42 = t601;
    *(uint8_t*)0x7fff001fee41 = t602;
    *(uint64_t*)0x7fff001fee40 = v7347;

    // 0x140eede80: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7329;

    // 0x140eedea1: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7426;

    // 0x140eedec5: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t603;
    *(uint8_t*)0x7fff001fee76 = t604;
    *(uint8_t*)0x7fff001fee75 = t605;
    *(uint8_t*)0x7fff001fee74 = t606;
    *(uint8_t*)0x7fff001fee73 = t607;
    *(uint8_t*)0x7fff001fee72 = t608;
    *(uint8_t*)0x7fff001fee71 = t609;
    *(uint64_t*)0x7fff001fee70 = v7460;

    // 0x140eedf26: movzx r10d, al
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x140eedf6f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7644;

    // 0x140eedff2: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t612;
    *(uint8_t*)0x7fff001fef2e = t613;
    *(uint8_t*)0x7fff001fef2d = t614;
    *(uint8_t*)0x7fff001fef2c = t615;
    *(uint8_t*)0x7fff001fef2b = t616;
    *(uint8_t*)0x7fff001fef2a = t617;
    *(uint8_t*)0x7fff001fef29 = t618;
    *(uint64_t*)0x7fff001fef28 = v7791;

    // 0x140eee06c: mov qword ptr [rax + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7914;

    // 0x140eee09c: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t619;
    *(uint8_t*)0x7fff001fef46 = t620;
    *(uint8_t*)0x7fff001fef45 = t621;
    *(uint8_t*)0x7fff001fef44 = t622;
    *(uint8_t*)0x7fff001fef43 = t623;
    *(uint8_t*)0x7fff001fef42 = t624;
    *(uint8_t*)0x7fff001fef41 = t625;
    *(uint64_t*)0x7fff001fef40 = v7960;

    // 0x140eee0ca: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7993;

    // 0x140eee0f4: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t626;
    *(uint8_t*)0x7fff001fef9e = t627;
    *(uint8_t*)0x7fff001fef9d = t628;
    *(uint8_t*)0x7fff001fef9c = t629;
    *(uint8_t*)0x7fff001fef9b = t630;
    *(uint8_t*)0x7fff001fef9a = t631;
    *(uint8_t*)0x7fff001fef99 = t632;
    *(uint64_t*)0x7fff001fef98 = v8024;

    // 0x140eee16f: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v8177;

    // 0x140eee1f0: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v8326;

    // 0x14044b93e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14044b943;

    // 0x14044b94b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14044b94f;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t647;
    *(uint8_t*)0x7fff001feff6 = t648;
    *(uint8_t*)0x7fff001feff5 = t649;
    *(uint8_t*)0x7fff001feff4 = t650;
    *(uint8_t*)0x7fff001feff3 = t651;
    *(uint8_t*)0x7fff001feff2 = t652;
    *(uint8_t*)0x7fff001feff1 = t653;
    *(uint64_t*)0x7fff001feff0 = v8563;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t654;
    *(uint8_t*)0x7fff001fefee = t655;
    *(uint8_t*)0x7fff001fefed = t656;
    *(uint8_t*)0x7fff001fefec = t657;
    *(uint8_t*)0x7fff001fefeb = t658;
    *(uint8_t*)0x7fff001fefea = t659;
    *(uint8_t*)0x7fff001fefe9 = t660;
    *(uint64_t*)0x7fff001fefe8 = v8595;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v8593;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cf0f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
