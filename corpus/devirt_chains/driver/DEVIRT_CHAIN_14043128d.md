# Devirtualized pseudocode — chain driver_14043128d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043128d` |
| seed | `0x133b7738a9ec986e` |
| insns_emulated | `3095` |
| expected_insns | `904` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa11b2a9002be9988` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 887 |
| raw mem_writes | 5332 |
| stmts after lifting | 2105 |
| constant-only writes before fold | 979 |
| constant-only writes after fold  | 979 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 460 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.07 |

## Final register state (meta.final_regs)

```
   rax = 0xa11b2a9002be8924
   rcx = 0x731848c098145733
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa11b2a9002be998a
```

## CSE common sub-expressions

```
    t1 = (v2972 + v2964)
    t2 = (v2964 + v2049)
    t3 = concat(extract<63:8>(v2055), 0x0)
    t4 = zext<?>(v3238)
    t5 = concat(extract<63:8>(v3239), 0x0)
    t6 = zext<?>(v3883)
    t7 = zext<?>(v3886)
    t8 = zext<?>(v3903)
    t9 = zext<?>(v3906)
   t10 = zext<?>(v3914)
   t11 = zext<?>(v3917)
   t12 = zext<?>(v3928)
   t13 = zext<?>(v3938)
   t14 = zext<?>(v3947)
   t15 = concat(0x0, (((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, ((v3984 == 0) ? 0x1 : 0x0))
   t17 = zext<?>(v3988)
   t18 = zext<?>(v3997)
   t19 = zext<?>(v4000)
   t20 = zext<?>(v4009)
   t21 = zext<?>(v4018)
   t22 = zext<?>(v4026)
   t23 = zext<?>(v4035)
   t24 = concat(extract<63:8>(v4036), (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))
   t25 = concat(extract<63:8>(v3998), ((v4058 == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, ((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)))
   t27 = concat(0x0, (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0)))
   t28 = concat(extract<63:8>(v4019), ((v4081 == 0) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4036), ((v4081 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, ((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)))
   t32 = concat(0x0, (((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886)))
   t33 = concat(0x0, -((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))))
   t34 = concat(0x0, (-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))))
   t35 = zext<?>(v4125)
   t36 = zext<?>(v4133)
   t37 = zext<?>(v4142)
   t38 = zext<?>(v4145)
   t39 = zext<?>(v4153)
   t40 = zext<?>(v4161)
   t41 = zext<?>(v4169)
   t42 = zext<?>(v4172)
   t43 = (v4189 ^ v4187)
   t44 = (v4191 * v4187)
   t45 = (v4202 >> 0x3c)
   t46 = (v4211 >> 0x20)
   t47 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t48 = (v4220 ^ v4198)
   t49 = (v4236 * v4187)
   t50 = (v4249 ^ v4247)
   t51 = (v4251 * v4247)
   t52 = (v4262 >> 0x3c)
   t53 = (v4271 >> 0x20)
   t54 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t55 = (v4280 ^ v4258)
   t56 = (v4287 * v4247)
   t57 = (v4294 ^ v4243)
   t58 = (v4307 ^ v4305)
   t59 = (v4309 * v4305)
   t60 = (v4320 >> 0x3c)
   t61 = (v4329 >> 0x20)
   t62 = (v4331 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
   t63 = (v4345 ^ v4298)
   t64 = (v4338 ^ v4316)
   t65 = (v4354 * v4305)
   t66 = (v4361 ^ v4243)
   t67 = (v4162 ^ v4372)
   t68 = (v4374 * v4372)
   t69 = (v4385 >> 0x3c)
   t70 = (v4394 >> 0x20)
   t71 = (v4396 >> (zext<64>(extract<7:0>(v4387)) & 0x3f))
   t72 = (v4410 ^ v4365)
   t73 = (v4412 | v4347)
   t74 = (v4403 ^ v4381)
   t75 = (v4426 * v4372)
   t76 = (v4433 ^ v4243)
   t77 = (v4444 ^ v4437)
   t78 = zext<?>(v4453)
   t79 = concat(extract<63:8>(v4454), ((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20))
   t80 = concat(extract<63:8>(v4454), (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5))
   t81 = concat(0x0, (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5))
   t82 = concat(0x0, ((((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5) & extract<7:0>(v4172)))
   t83 = concat(0x0, (((((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5) & extract<7:0>(v4172)) ^ (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5)))
   t84 = (v4446 | v4419)
   t85 = concat(0x0, ~((((((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5) & extract<7:0>(v4172)) ^ (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5))))
   t86 = concat(extract<63:8>(v4493), ((v4498 == 0) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v4493), (((v4498 == 0) ? 0x1 : 0x0) & ~((((((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5) & extract<7:0>(v4172)) ^ (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5)))))
   t88 = concat(0x0, (((v4498 == 0) ? 0x1 : 0x0) & ~((((((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5) & extract<7:0>(v4172)) ^ (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5)))))
   t89 = concat(0x0, ((((v4498 == 0) ? 0x1 : 0x0) & ~((((((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5) & extract<7:0>(v4172)) ^ (((-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0))) & 0x20) >> 0x5)))) & extract<7:0>(v4172)))
   t90 = (v4527 ^ v4525)
   t91 = (v4529 * v4525)
   t92 = (v4540 >> 0x3c)
   t93 = (v4549 >> 0x20)
   t94 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t95 = (v4567 ^ v4565)
   t96 = (v4571 * v4565)
   t97 = (v4582 >> 0x3c)
   t98 = (v4591 >> 0x20)
   t99 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
  t100 = (v4558 ^ v4536)
  t101 = (v4607 * v4525)
  t102 = (v4600 ^ v4578)
  t103 = (v4618 * v4565)
  t104 = (v4625 ^ v4614)
  t105 = (v4636 ^ v4629)
  t106 = (v4647 ^ v4645)
  t107 = (v4649 * v4645)
  t108 = (v4660 >> 0x3c)
  t109 = (v4669 >> 0x20)
  t110 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
  t111 = (v4678 ^ v4656)
  t112 = (v4685 * v4645)
  t113 = (v4692 ^ v4614)
  t114 = (v4703 ^ v4696)
  t115 = zext<?>(v4722)
  t116 = zext<?>(v4734)
  t117 = (v3864 * v4735)
  t118 = (v4783 + v4753)
  t119 = (v4798 - v4785)
  t120 = (v4712 | v4638)
  t121 = concat(0x0, ((v4830 == 1) ? 0x1 : 0x0))
  t122 = (v4847 ^ v4845)
  t123 = (v4849 * v4845)
  t124 = (v4860 >> 0x3c)
  t125 = (v4869 >> 0x20)
  t126 = (v4871 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
  t127 = (v4878 ^ v4856)
  t128 = (v4885 * v4845)
  t129 = concat(0x0, (((v4830 == 1) ? 0x1 : 0x0) & 0x1))
  t130 = (v4892 ^ v4614)
  t131 = (v4910 ^ v4903)
  t132 = concat(0x0, ((v4924 == 1) ? 0x1 : 0x0))
  t133 = (v4943 ^ v4941)
  t134 = (v4945 * v4941)
  t135 = (v4956 >> 0x3c)
  t136 = (v4965 >> 0x20)
  t137 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t138 = zext<?>(v4982)
  t139 = zext<?>(v4985)
  t140 = (v4974 ^ v4952)
  t141 = (v5004 * v4941)
  t142 = (v5011 ^ v4614)
  t143 = (v5015 - v4783)
  t144 = (v5022 - v4753)
  t145 = (v5030 - v4821)
  t146 = (v5048 ^ v5046)
  t147 = (v5050 * v5046)
  t148 = (v5061 >> 0x3c)
  t149 = (v5070 >> 0x20)
  t150 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t151 = (v5086 + v5038)
  t152 = (v5088 * v4986)
  t153 = (v5096 + v4821)
  t154 = (v5100 + v4785)
  t155 = (v5121 - v5113)
  t156 = (v5079 ^ v5057)
  t157 = (v5131 * v5046)
  t158 = (v4569 ^ v5142)
  t159 = (v5146 * v5142)
  t160 = (v5157 >> 0x3c)
  t161 = (v5166 >> 0x20)
  t162 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
  t163 = (v5175 ^ v5153)
  t164 = (v5182 * v5142)
  t165 = (v5138 ^ v5189)
  t166 = (v5202 ^ v5200)
  t167 = (v5204 * v5200)
  t168 = (v5215 >> 0x3c)
  t169 = (v5224 >> 0x20)
  t170 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
  t171 = (v5240 ^ v5193)
  t172 = (v5233 ^ v5211)
  t173 = (v5249 * v5200)
  t174 = (v5256 ^ v5189)
  t175 = (v5267 ^ v5260)
  t176 = (v5269 | v5242)
  t177 = concat(extract<63:8>(v5306), ((v5311 == 1) ? 0x1 : 0x0))
  t178 = (v5317 ^ v5315)
  t179 = (v5319 * v5315)
  t180 = (v5330 >> 0x3c)
  t181 = (v5339 >> 0x20)
  t182 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
  t183 = concat(extract<63:8>(v5306), 0x0)
  t184 = (v5348 ^ v5326)
  t185 = (v5375 * v5315)
  t186 = (v5382 ^ v5189)
  t187 = concat(0x0, ((v5401 == 1) ? 0x1 : 0x0))
  t188 = (v5144 ^ v5416)
  t189 = (v5418 * v5416)
  t190 = (v5429 >> 0x3c)
  t191 = (v5438 >> 0x20)
  t192 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
  t193 = (v5447 ^ v5425)
  t194 = (v5454 * v5416)
  t195 = (v5461 ^ v5189)
  t196 = (v5465 - v3843)
  t197 = (v5472 - v4753)
  t198 = (v5480 - v4821)
  t199 = (v5488 - v5096)
  t200 = (v5512 + v5504)
  t201 = (v4785 + v2792)
  t202 = (v5522 + v5100)
  t203 = (v5546 + v5538)
  t204 = zext<?>(v5594)
  t205 = zext<?>(v5597)
  t206 = zext<?>(v5605)
  t207 = zext<?>(v5614)
  t208 = zext<?>(v5619)
  t209 = zext<?>(v5627)
  t210 = zext<?>(v5636)
  t211 = zext<?>(v5645)
  t212 = zext<?>(v5654)
  t213 = (v5662 >> 0x17)
  t214 = (v5671 >> 0x16)
  t215 = zext<?>(v5682)
  t216 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((~(v5716) & ~(v5720)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v5724)
  t219 = zext<?>(v5735)
  t220 = zext<?>(v5740)
  t221 = zext<?>(v5749)
  t222 = (v5750 << 0x17)
  t223 = (v5655 | v5760)
  t224 = zext<?>(v5774)
  t225 = zext<?>(v5782)
  t226 = (v5673 >> 0x2e)
  t227 = (v5790 >> 0x2d)
  t228 = zext<?>(v5806)
  t229 = concat(0x0, ((v5826 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v5830)
  t231 = concat(0x0, ((v5847 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v5855)
  t233 = concat(0x0, (((~(v5872) & ~(v5876)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v5880)
  t235 = zext<?>(v5888)
  t236 = concat(0x0, ((v5909 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v5913)
  t238 = zext<?>(v5921)
  t239 = zext<?>(v5929)
  t240 = zext<?>(v5938)
  t241 = zext<?>(v5947)
  t242 = zext<?>(v5956)
  t243 = (v5957 << 0x2e)
  t244 = (v5767 & v5972)
  t245 = (v5974 | v5965)
  t246 = (v6008 | v4825)
  t247 = concat(extract<63:8>(v6010), ((v6015 == 0) ? 0x1 : 0x0))
  t248 = concat(extract<63:8>(v6010), (((v6015 == 0) ? 0x1 : 0x0) & 0x36))
  t249 = zext<?>(v6034)
  t250 = (v6044 - v5981)
  t251 = (v6046 * v6037)
  t252 = (v6054 + v5981)
  t253 = (v6554 - v6547)
  t254 = (v6556 * v6058)
  t255 = (v6577 + v6547)
  t256 = (v6619 - v6602)
  t257 = (v6621 * v6564)
  t258 = (v6629 + v6633)
  t259 = (v6670 * v6672)
  t260 = (v6727 | v6688)
  t261 = (v6729 * v6717)
  t262 = (v6742 - v6736)
  t263 = (v6694 | v6775)
  t264 = (v6777 | v6768)
  t265 = (v6768 | v6775)
  t266 = (v6758 * v6791)
  t267 = (v6798 + v6750)
  t268 = concat(extract<63:8>(v6832), (v4721 ^ 0x1))
  t269 = zext<?>(v6842)
  t270 = concat(extract<63:8>(v6845), v6841)
  t271 = concat(extract<63:8>(v6845), (v6841 & 0x36))
  t272 = zext<?>(v6864)
  t273 = zext<?>(v6867)
  t274 = (v6868 | v6791)
  t275 = (v6882 * v6875)
  t276 = (v6888 + v6884)
  t277 = (v6913 | v6843)
  t278 = (v6927 * v6920)
  t279 = (v6933 + v6929)
  t280 = (v6935 * v3040)
  t281 = (v6958 * v6920)
  t282 = (v6964 + v6960)
  t283 = (v6966 * v3053)
  t284 = (v6784 | v6725)
  t285 = (v6998 * v6991)
  t286 = (v7004 + v7000)
  t287 = (v7006 * v3066)
  t288 = (v7029 - v6602)
  t289 = (v7031 * v6058)
  t290 = (v7039 + v6633)
  t291 = (v7088 * v6989)
  t292 = (v7102 - v7096)
  t293 = (v7118 + v7096)
  t294 = (v7134 + v7126)
  t295 = (v7185 * v6989)
  t296 = (v7179 - v7193)
  t297 = (v7205 + v7197)
  t298 = (v7197 - v7215)
  t299 = (v7229 + v7227)
  t300 = (v7231 * v6775)
  t301 = (v7227 - v7239)
  t302 = (v7251 + v7243)
  t303 = (v7273 + v7265)
  t304 = (v7287 + v7193)
  t305 = (v7295 + v7215)
  t306 = (v7303 + v7239)
  t307 = (v7335 + v7327)
  t308 = (v7337 + v5571)
  t309 = (v7523 * v7521)
  t310 = (v7529 >> 0x20)
  t311 = (v7538 >> 0x3c)
  t312 = (v7531 >> (zext<64>(extract<7:0>(v7540)) & 0x3f))
  t313 = (v7547 ^ v7525)
  t314 = (v7554 * v7521)
  t315 = (v7561 ^ v7517)
  t316 = (v7585 * v7565)
  t317 = (v7591 ^ v7517)
  t318 = (v7593 ^ v7587)
  t319 = (v7565 * v7519)
  t320 = (v7611 - v7607)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2056)
  t350 = extract<55:48>(v2056)
  t351 = extract<47:40>(v2056)
  t352 = extract<39:32>(v2056)
  t353 = extract<31:24>(v2056)
  t354 = extract<23:16>(v2056)
  t355 = extract<15:8>(v2056)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2055)
  t371 = extract<55:48>(v2055)
  t372 = extract<47:40>(v2055)
  t373 = extract<39:32>(v2055)
  t374 = extract<31:24>(v2055)
  t375 = extract<23:16>(v2055)
  t376 = extract<15:8>(v2055)
  t377 = extract<63:56>(v2057)
  t378 = extract<55:48>(v2057)
  t379 = extract<47:40>(v2057)
  t380 = extract<39:32>(v2057)
  t381 = extract<31:24>(v2057)
  t382 = extract<23:16>(v2057)
  t383 = extract<15:8>(v2057)
  t384 = extract<63:56>(v2403)
  t385 = extract<55:48>(v2403)
  t386 = extract<47:40>(v2403)
  t387 = extract<39:32>(v2403)
  t388 = extract<31:24>(v2403)
  t389 = extract<23:16>(v2403)
  t390 = extract<15:8>(v2403)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2049)
  t399 = extract<55:48>(v2049)
  t400 = extract<47:40>(v2049)
  t401 = extract<39:32>(v2049)
  t402 = extract<31:24>(v2049)
  t403 = extract<23:16>(v2049)
  t404 = extract<15:8>(v2049)
  t405 = extract<63:56>(v2805)
  t406 = extract<55:48>(v2805)
  t407 = extract<47:40>(v2805)
  t408 = extract<39:32>(v2805)
  t409 = extract<31:24>(v2805)
  t410 = extract<23:16>(v2805)
  t411 = extract<15:8>(v2805)
  t412 = extract<63:56>(v2818)
  t413 = extract<55:48>(v2818)
  t414 = extract<47:40>(v2818)
  t415 = extract<39:32>(v2818)
  t416 = extract<31:24>(v2818)
  t417 = extract<23:16>(v2818)
  t418 = extract<15:8>(v2818)
  t419 = extract<63:56>(v2974)
  t420 = extract<55:48>(v2974)
  t421 = extract<47:40>(v2974)
  t422 = extract<39:32>(v2974)
  t423 = extract<31:24>(v2974)
  t424 = extract<23:16>(v2974)
  t425 = extract<15:8>(v2974)
  t426 = extract<63:56>(v2993)
  t427 = extract<55:48>(v2993)
  t428 = extract<47:40>(v2993)
  t429 = extract<39:32>(v2993)
  t430 = extract<31:24>(v2993)
  t431 = extract<23:16>(v2993)
  t432 = extract<15:8>(v2993)
  t433 = extract<63:56>(v3012)
  t434 = extract<55:48>(v3012)
  t435 = extract<47:40>(v3012)
  t436 = extract<39:32>(v3012)
  t437 = extract<31:24>(v3012)
  t438 = extract<23:16>(v3012)
  t439 = extract<15:8>(v3012)
  t440 = extract<63:56>(v3040)
  t441 = extract<55:48>(v3040)
  t442 = extract<47:40>(v3040)
  t443 = extract<39:32>(v3040)
  t444 = extract<31:24>(v3040)
  t445 = extract<23:16>(v3040)
  t446 = extract<15:8>(v3040)
  t447 = extract<63:56>(v3053)
  t448 = extract<55:48>(v3053)
  t449 = extract<47:40>(v3053)
  t450 = extract<39:32>(v3053)
  t451 = extract<31:24>(v3053)
  t452 = extract<23:16>(v3053)
  t453 = extract<15:8>(v3053)
  t454 = extract<63:56>(v3066)
  t455 = extract<55:48>(v3066)
  t456 = extract<47:40>(v3066)
  t457 = extract<39:32>(v3066)
  t458 = extract<31:24>(v3066)
  t459 = extract<23:16>(v3066)
  t460 = extract<15:8>(v3066)
  t461 = extract<31:0>(v3115)
  t462 = extract<31:0>(v3881)
  t463 = (v3883 >> 0x1a)
  t464 = (v3903 >> 0xd)
  t465 = -(v3914)
  t466 = (v3917 & 0x1fff)
  t467 = -(extract<31:0>(v3881))
  t468 = (v3938 & 0x1fff)
  t469 = (extract<15:0>(v3928) - extract<15:0>(v3947))
  t470 = (v3906 + extract<31:0>(v3986))
  t471 = extract<31:0>(v3970)
  t472 = -(v3988)
  t473 = (v4009 & 0x1fff)
  t474 = (v4000 + extract<31:0>(v3970))
  t475 = (0x1fff & v4026)
  t476 = (extract<15:0>(v4018) - extract<15:0>(v4035))
  t477 = (v3997 & 0x1fff)
  t478 = (v4026 << 0xd)
  t479 = (v4125 | v3947)
  t480 = (-((((((v3984 == 0) ? 0x1 : 0x0) & ((v4081 == 1) ? 0x1 : 0x0)) | ((v4081 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3886))) + (((((~(v3964) & ~(v3968)) == 1) ? 0x1 : 0x0) & ((v4058 == 1) ? 0x1 : 0x0)) | (((~(v4045) & ~(v4049)) == 1) ? 0x1 : 0x0)))
  t481 = zext<?>(v4141)
  t482 = (v4142 << 0x1a)
  t483 = (v4133 & 0x3ffffff)
  t484 = (v4153 | v4145)
  t485 = (v4169 >> 0x1f)
  t486 = extract<31:0>(v4117)
  t487 = zext<?>(v4721)
  t488 = extract<31:24>(v4722)
  t489 = extract<23:16>(v4722)
  t490 = extract<15:8>(v4722)
  t491 = (0x1 & v4722)
  t492 = extract<63:56>(v4735)
  t493 = extract<55:48>(v4735)
  t494 = extract<47:40>(v4735)
  t495 = extract<39:32>(v4735)
  t496 = extract<31:24>(v4734)
  t497 = extract<23:16>(v4734)
  t498 = extract<15:8>(v4734)
  t499 = extract<63:56>(v4753)
  t500 = extract<55:48>(v4753)
  t501 = extract<47:40>(v4753)
  t502 = extract<39:32>(v4753)
  t503 = extract<31:24>(v4753)
  t504 = extract<23:16>(v4753)
  t505 = extract<15:8>(v4753)
  t506 = extract<63:56>(v4825)
  t507 = extract<55:48>(v4825)
  t508 = extract<47:40>(v4825)
  t509 = extract<39:32>(v4825)
  t510 = extract<31:24>(v4825)
  t511 = extract<23:16>(v4825)
  t512 = extract<15:8>(v4825)
  t513 = extract<63:56>(v4919)
  t514 = extract<55:48>(v4919)
  t515 = extract<47:40>(v4919)
  t516 = extract<39:32>(v4919)
  t517 = extract<31:24>(v4919)
  t518 = extract<23:16>(v4919)
  t519 = extract<15:8>(v4919)
  t520 = (((v4830 == 1) ? 0x1 : 0x0) & 0x1)
  t521 = zext<?>(v4981)
  t522 = (extract<31:0>(v4939) & v4982)
  t523 = extract<63:56>(v4986)
  t524 = extract<55:48>(v4986)
  t525 = extract<47:40>(v4986)
  t526 = extract<39:32>(v4986)
  t527 = extract<31:24>(v4985)
  t528 = extract<23:16>(v4985)
  t529 = extract<15:8>(v4985)
  t530 = extract<63:56>(v5100)
  t531 = extract<55:48>(v5100)
  t532 = extract<47:40>(v5100)
  t533 = extract<39:32>(v5100)
  t534 = extract<31:24>(v5100)
  t535 = extract<23:16>(v5100)
  t536 = extract<15:8>(v5100)
  t537 = extract<31:24>(v5355)
  t538 = extract<23:16>(v5355)
  t539 = extract<15:8>(v5355)
  t540 = extract<7:0>(v5355)
  t541 = extract<31:0>(v5355)
  t542 = (v5386 - v5393)
  t543 = extract<63:56>(v5571)
  t544 = extract<55:48>(v5571)
  t545 = extract<47:40>(v5571)
  t546 = extract<39:32>(v5571)
  t547 = extract<31:24>(v5571)
  t548 = extract<23:16>(v5571)
  t549 = extract<15:8>(v5571)
  t550 = extract<31:0>(v5592)
  t551 = (v5594 & 0x2a58a3)
  t552 = (v5597 + v5597)
  t553 = extract<31:0>((v5592 + v5590))
  t554 = (v5614 & 0x7fffff)
  t555 = -(v5605)
  t556 = (v5627 + extract<31:0>(v5592))
  t557 = (v5636 + 0x2a58a3)
  t558 = (v5645 & 0x7fffff)
  t559 = (extract<31:0>(v5675) & 0x784142)
  t560 = (v5619 - 0x2a58a3)
  t561 = (v5654 - v5619)
  t562 = (extract<31:0>(v5664) + extract<31:0>(v5705))
  t563 = extract<31:0>((v5725 + v5733))
  t564 = (v5735 - v5682)
  t565 = (v5740 - extract<31:0>(v5722))
  t566 = (v5735 & 0x7fffff)
  t567 = (v5749 & 0x7fffff)
  t568 = (extract<31:0>(v5799) & 0x2d161)
  t569 = (v5724 & 0x7fffff)
  t570 = (extract<31:0>(v5828) & extract<31:0>(v5705))
  t571 = (v5774 - 0x7c20a1)
  t572 = (extract<31:0>(v5853) | v5830)
  t573 = (v5782 - v5774)
  t574 = (v5682 | extract<31:0>(v5722))
  t575 = -(v5880)
  t576 = (v5888 & 0x7fffff)
  t577 = (extract<31:0>(v5911) & extract<31:0>(v5722))
  t578 = (v5913 | extract<31:0>(v5878))
  t579 = (v5921 + v5806)
  t580 = (v5855 + extract<31:0>(v5792))
  t581 = (v5938 - v5929)
  t582 = (v5947 + 0x168b0)
  t583 = (((v6015 == 0) ? 0x1 : 0x0) & 0x36)
  t584 = zext<?>(v6033)
  t585 = extract<63:56>(v6060)
  t586 = extract<55:48>(v6060)
  t587 = extract<47:40>(v6060)
  t588 = extract<39:32>(v6060)
  t589 = extract<31:24>(v6060)
  t590 = extract<23:16>(v6060)
  t591 = extract<15:8>(v6060)
  t592 = extract<63:56>(v6441)
  t593 = extract<55:48>(v6441)
  t594 = extract<47:40>(v6441)
  t595 = extract<39:32>(v6441)
  t596 = extract<31:24>(v6441)
  t597 = extract<23:16>(v6441)
  t598 = extract<15:8>(v6441)
  t599 = extract<63:56>(v6454)
  t600 = extract<55:48>(v6454)
  t601 = extract<47:40>(v6454)
  t602 = extract<39:32>(v6454)
  t603 = extract<31:24>(v6454)
  t604 = extract<23:16>(v6454)
  t605 = extract<15:8>(v6454)
  t606 = extract<63:56>(v6058)
  t607 = extract<55:48>(v6058)
  t608 = extract<47:40>(v6058)
  t609 = extract<39:32>(v6058)
  t610 = extract<31:24>(v6034)
  t611 = extract<23:16>(v6034)
  t612 = extract<15:8>(v6034)
  t613 = extract<63:56>(v6581)
  t614 = extract<55:48>(v6581)
  t615 = extract<47:40>(v6581)
  t616 = extract<39:32>(v6581)
  t617 = extract<31:24>(v6581)
  t618 = extract<23:16>(v6581)
  t619 = extract<15:8>(v6581)
  t620 = extract<63:56>(v6641)
  t621 = extract<55:48>(v6641)
  t622 = extract<47:40>(v6641)
  t623 = extract<39:32>(v6641)
  t624 = extract<31:24>(v6641)
  t625 = extract<23:16>(v6641)
  t626 = extract<15:8>(v6641)
  t627 = extract<63:56>(v6802)
  t628 = extract<55:48>(v6802)
  t629 = extract<47:40>(v6802)
  t630 = extract<39:32>(v6802)
  t631 = extract<31:24>(v6802)
  t632 = extract<23:16>(v6802)
  t633 = extract<15:8>(v6802)
  t634 = (v4721 ^ 0x1)
  t635 = zext<?>(v6841)
  t636 = (v6841 & 0x36)
  t637 = zext<?>(v6863)
  t638 = (v6864 & 0x1)
  t639 = extract<63:56>(v6943)
  t640 = extract<55:48>(v6943)
  t641 = extract<47:40>(v6943)
  t642 = extract<39:32>(v6943)
  t643 = extract<31:24>(v6943)
  t644 = extract<23:16>(v6943)
  t645 = extract<15:8>(v6943)
  t646 = extract<63:56>(v6974)
  t647 = extract<55:48>(v6974)
  t648 = extract<47:40>(v6974)
  t649 = extract<39:32>(v6974)
  t650 = extract<31:24>(v6974)
  t651 = extract<23:16>(v6974)
  t652 = extract<15:8>(v6974)
  t653 = extract<63:56>(v7014)
  t654 = extract<55:48>(v7014)
  t655 = extract<47:40>(v7014)
  t656 = extract<39:32>(v7014)
  t657 = extract<31:24>(v7014)
  t658 = extract<23:16>(v7014)
  t659 = extract<15:8>(v7014)
  t660 = extract<63:56>(v7043)
  t661 = extract<55:48>(v7043)
  t662 = extract<47:40>(v7043)
  t663 = extract<39:32>(v7043)
  t664 = extract<31:24>(v7043)
  t665 = extract<23:16>(v7043)
  t666 = extract<15:8>(v7043)
  t667 = extract<63:56>(v7150)
  t668 = extract<55:48>(v7150)
  t669 = extract<47:40>(v7150)
  t670 = extract<39:32>(v7150)
  t671 = extract<31:24>(v7150)
  t672 = extract<23:16>(v7150)
  t673 = extract<15:8>(v7150)
  t674 = extract<63:56>(v7393)
  t675 = extract<55:48>(v7393)
  t676 = extract<47:40>(v7393)
  t677 = extract<39:32>(v7393)
  t678 = extract<31:24>(v7393)
  t679 = extract<23:16>(v7393)
  t680 = extract<15:8>(v7393)
  t681 = extract<63:56>(v7401)
  t682 = extract<55:48>(v7401)
  t683 = extract<47:40>(v7401)
  t684 = extract<39:32>(v7401)
  t685 = extract<31:24>(v7401)
  t686 = extract<23:16>(v7401)
  t687 = extract<15:8>(v7401)
  t688 = extract<63:56>(v7433)
  t689 = extract<55:48>(v7433)
  t690 = extract<47:40>(v7433)
  t691 = extract<39:32>(v7433)
  t692 = extract<31:24>(v7433)
  t693 = extract<23:16>(v7433)
  t694 = extract<15:8>(v7433)
  t695 = extract<63:56>(v7431)
  t696 = extract<55:48>(v7431)
  t697 = extract<47:40>(v7431)
  t698 = extract<39:32>(v7431)
  t699 = extract<31:24>(v7431)
  t700 = extract<23:16>(v7431)
  t701 = extract<15:8>(v7431)
  t702 = extract<63:56>(v7387)
  t703 = extract<55:48>(v7387)
  t704 = extract<47:40>(v7387)
  t705 = extract<39:32>(v7387)
  t706 = extract<31:24>(v7387)
  t707 = extract<23:16>(v7387)
  t708 = extract<15:8>(v7387)
  t709 = extract<7:0>(v7613)
  t710 = (0x2 * extract<7:0>(v7613))
  t711 = (0x3 * extract<7:0>(v7613))
  t712 = (0x4 * extract<7:0>(v7613))
  t713 = (0x5 * extract<7:0>(v7613))
  t714 = (0x6 * extract<7:0>(v7613))
  t715 = (0x7 * extract<7:0>(v7613))
  t716 = (0x8 * extract<7:0>(v7613))
  t717 = (0x9 * extract<7:0>(v7613))
  t718 = (0xa * extract<7:0>(v7613))
  t719 = (0xb * extract<7:0>(v7613))
  t720 = (0xc * extract<7:0>(v7613))
  t721 = (0xd * extract<7:0>(v7613))
  t722 = (0xe * extract<7:0>(v7613))
  t723 = (0xf * extract<7:0>(v7613))
  t724 = (0x10 * extract<7:0>(v7613))
  t725 = (0x11 * extract<7:0>(v7613))
  t726 = (0x12 * extract<7:0>(v7613))
  t727 = (0x13 * extract<7:0>(v7613))
  t728 = (0x14 * extract<7:0>(v7613))
  t729 = (0x15 * extract<7:0>(v7613))
  t730 = (0x16 * extract<7:0>(v7613))
  t731 = (0x17 * extract<7:0>(v7613))
  t732 = (0x18 * extract<7:0>(v7613))
  t733 = (0x19 * extract<7:0>(v7613))
  t734 = (0x1a * extract<7:0>(v7613))
  t735 = (0x1b * extract<7:0>(v7613))
  t736 = (0x1c * extract<7:0>(v7613))
  t737 = (0x1d * extract<7:0>(v7613))
  t738 = (0x1e * extract<7:0>(v7613))
  t739 = (0x1f * extract<7:0>(v7613))
  t740 = (0x20 * extract<7:0>(v7613))
  t741 = (0x21 * extract<7:0>(v7613))
  t742 = (0x22 * extract<7:0>(v7613))
  t743 = (0x23 * extract<7:0>(v7613))
  t744 = (0x24 * extract<7:0>(v7613))
  t745 = (0x25 * extract<7:0>(v7613))
  t746 = (0x26 * extract<7:0>(v7613))
  t747 = (0x27 * extract<7:0>(v7613))
  t748 = (0x28 * extract<7:0>(v7613))
  t749 = (0x29 * extract<7:0>(v7613))
  t750 = (0x2a * extract<7:0>(v7613))
  t751 = (0x2b * extract<7:0>(v7613))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b67bfb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd6b36: mov rbp, rsp
    rbp = v2770;

    // 0x140fd6b40: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140fd6b48: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fd6b51: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140fd6b5d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140fd6b65: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140fd6b8c: mov r8, rdx
    r8 = v2861;

    // 0x140fd6ba8: mov rdi, rdx
    rdi = v2893;

    // 0x140fd6bb6: mov rax, rdx
    rax = v2908;

    // 0x140fd6bb9: mov r13, rdx
    r13 = v2908;

    // 0x140fd6bbf: mov rdx, rax
    rdx = v2914;

    // 0x140fd6bd2: imul rsi, rdi
    rsi = v2934;

    // 0x140fd6be9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140fd6bee: add rsi, rdx
    rsi = t1;

    // 0x140fd6bf8: add rdx, qword ptr [r12 + 0x170]
    rdx = t2;

    // 0x140fd6c07: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140fd6c13: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140fd6c22: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140fd6c2a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140fd6c39: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140fd6c45: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140fd6c70: mov rdi, r11
    rdi = v2833;

    // 0x140fd6c83: setb r15b
    r15 = t3;

    // 0x140fd6ca0: mov rdx, rax
    rdx = v2914;

    // 0x140fd6cbc: imul rsi, rdx
    rsi = v3149;

    // 0x140fd6d04: mov eax, r15d
    rax = t4;

    // 0x140fd6d07: or al, sil
    rax = t5;

    // 0x140fd6d0a: mov r15, rsi
    r15 = v3236;

    // 0x140fd6d25: add rcx, rax
    rcx = v3278;

    // 0x140fd6d60: mov r10, rdi
    r10 = v3096;

    // 0x140fd6d67: mov rdx, r9
    rdx = v2831;

    // 0x140fd6d7a: mov r8, rbx
    r8 = v3038;

    // 0x140fd6d7d: mov rdi, rbx
    rdi = v3038;

    // 0x140fd6d80: xor rdi, rsi
    rdi = v3374;

    // 0x140fd6d87: mov rcx, rdi
    rcx = v3387;

    // 0x140fd6d8e: mov rax, rdi
    rax = v3387;

    // 0x140fd6da5: mov r13, rcx
    r13 = v3418;

    // 0x140fd6db9: mov rsi, rbx
    rsi = v3038;

    // 0x140fd6dbc: xor rsi, rdx
    rsi = v3439;

    // 0x140fd6dc3: mov rcx, rsi
    rcx = v3450;

    // 0x140fd6dca: mov r11, rsi
    r11 = v3450;

    // 0x140fd6dde: xor r8, rdi
    r8 = v3479;

    // 0x140fd6de5: mov rcx, r8
    rcx = v3488;

    // 0x140fd6dec: mov r9, r8
    r9 = v3488;

    // 0x140fd6e22: mov rsi, rbx
    rsi = v3038;

    // 0x140fd6e25: xor rsi, rdx
    rsi = v3555;

    // 0x140fd6e2c: mov rcx, rsi
    rcx = v3577;

    // 0x140fd6e33: mov r8, rsi
    r8 = v3577;

    // 0x140fd6e86: mov r8, rbx
    r8 = v3038;

    // 0x140fd6e89: xor r8, rdi
    r8 = v3692;

    // 0x140fd6e90: mov rcx, r8
    rcx = v3703;

    // 0x140fd6e97: mov r9, r8
    r9 = v3703;

    // 0x140fd6ecd: mov r13, qword ptr [rbp - 0x38]
    r13 = v2893;

    // 0x140fd6ee1: sub r15, rdx
    r15 = v3797;

    // 0x140fd6ef9: imul r15, rax
    r15 = v3807;

    // 0x140fd6efd: add r15, rdx
    r15 = v3839;

    // 0x140fd6f18: mov r15, qword ptr [rbp - 0x50]
    r15 = v3066;

    // 0x140fd6f1c: mov esi, r15d
    rsi = t6;

    // 0x140fd6f1f: shr esi, 0x1a
    rsi = t7;

    // 0x140fd6f28: mov edi, r15d
    rdi = t8;

    // 0x140fd6f2b: shr edi, 0xd
    rdi = t9;

    // 0x140fd6f2e: mov r10d, r15d
    r10 = t10;

    // 0x140fd6f31: neg r10d
    r10 = t11;

    // 0x140fd6f3a: and r10d, r9d
    r10 = t12;

    // 0x140fd6f40: sub ecx, r15d
    rcx = t13;

    // 0x140fd6f43: and ecx, r9d
    rcx = t14;

    // 0x140fd6f4d: seta r8b
    r8 = t15;

    // 0x140fd6f56: setne bl
    rbx = t16;

    // 0x140fd6f59: add edi, ebx
    rdi = t17;

    // 0x140fd6f5b: lea r10d, [r8 + rdx]
    r10 = t18;

    // 0x140fd6f5f: sub edx, edi
    rdx = t19;

    // 0x140fd6f61: neg edi
    rdi = t20;

    // 0x140fd6f63: and edi, r9d
    rdi = t21;

    // 0x140fd6f66: add edx, r8d
    rdx = t22;

    // 0x140fd6f69: and r9d, edx
    r9 = t23;

    // 0x140fd6f70: seta r9b
    r9 = t24;

    // 0x140fd6f7b: sete r10b
    r10 = t25;

    // 0x140fd6f7f: and r8b, r10b
    r8 = t26;

    // 0x140fd6f82: or r8b, r9b
    r8 = t27;

    // 0x140fd6f87: setne dil
    rdi = t28;

    // 0x140fd6f8b: sete r9b
    r9 = t29;

    // 0x140fd6f8f: and bl, r9b
    rbx = t30;

    // 0x140fd6f92: or bl, dil
    rbx = t31;

    // 0x140fd6f95: add bl, sil
    rbx = t32;

    // 0x140fd6f98: sub r11b, bl
    r11 = t33;

    // 0x140fd6f9b: add r11b, r8b
    r11 = t34;

    // 0x140fd6f9e: shl edx, 0xd
    rdx = t35;

    // 0x140fd6fa1: or edx, ecx
    rdx = t36;

    // 0x140fd6fa3: movzx ecx, r11b
    rcx = t37;

    // 0x140fd6fa7: shl ecx, 0x1a
    rcx = t38;

    // 0x140fd6faa: and edx, 0x3ffffff
    rdx = t39;

    // 0x140fd6fb0: or edx, ecx
    rdx = t40;

    // 0x140fd6fb2: mov ebx, r15d
    rbx = t41;

    // 0x140fd6fb5: shr ebx, 0x1f
    rbx = t42;

    // 0x140fd6fc6: mov r9, rdx
    r9 = v4162;

    // 0x140fd6fc9: xor r9, r8
    r9 = t43;

    // 0x140fd6fcc: imul r9, r8
    r9 = t44;

    // 0x140fd6fd0: mov rcx, r9
    rcx = v4198;

    // 0x140fd6fd3: shr rcx, 0x3c
    rcx = t45;

    // 0x140fd6fd7: mov rdi, r9
    rdi = v4198;

    // 0x140fd6fda: shr rdi, 0x20
    rdi = t46;

    // 0x140fd6fde: shr rdi, cl
    rdi = t47;

    // 0x140fd6fe4: xor esi, ebx
    rsi = t42;

    // 0x140fd6fe6: xor rdi, r9
    rdi = t48;

    // 0x140fd6fe9: imul rdi, r8
    rdi = t49;

    // 0x140fd6ff7: mov r10, rdx
    r10 = v4162;

    // 0x140fd6ffa: xor r10, r8
    r10 = t50;

    // 0x140fd6ffd: imul r10, r8
    r10 = t51;

    // 0x140fd7001: mov rcx, r10
    rcx = v4258;

    // 0x140fd7004: shr rcx, 0x3c
    rcx = t52;

    // 0x140fd7008: mov r9, r10
    r9 = v4258;

    // 0x140fd700b: shr r9, 0x20
    r9 = t53;

    // 0x140fd700f: shr r9, cl
    r9 = t54;

    // 0x140fd7012: xor r9, r10
    r9 = t55;

    // 0x140fd7015: imul r9, r8
    r9 = t56;

    // 0x140fd7019: xor r9, rdi
    r9 = t57;

    // 0x140fd7026: mov rbx, rdx
    rbx = v4162;

    // 0x140fd7029: xor rbx, r10
    rbx = t58;

    // 0x140fd702c: imul rbx, r10
    rbx = t59;

    // 0x140fd7030: mov rcx, rbx
    rcx = v4316;

    // 0x140fd7033: shr rcx, 0x3c
    rcx = t60;

    // 0x140fd7037: mov r8, rbx
    r8 = v4316;

    // 0x140fd703a: shr r8, 0x20
    r8 = t61;

    // 0x140fd703e: shr r8, cl
    r8 = t62;

    // 0x140fd704b: xor rax, r9
    rax = t63;

    // 0x140fd704e: xor r8, rbx
    r8 = t64;

    // 0x140fd7051: imul r8, r10
    r8 = t65;

    // 0x140fd7055: xor r8, rdi
    r8 = t66;

    // 0x140fd7062: xor rdx, r9
    rdx = t67;

    // 0x140fd7065: imul rdx, r9
    rdx = t68;

    // 0x140fd7069: mov rcx, rdx
    rcx = v4381;

    // 0x140fd706c: shr rcx, 0x3c
    rcx = t69;

    // 0x140fd7070: mov r10, rdx
    r10 = v4381;

    // 0x140fd7073: shr r10, 0x20
    r10 = t70;

    // 0x140fd7077: shr r10, cl
    r10 = t71;

    // 0x140fd7084: xor rcx, r8
    rcx = t72;

    // 0x140fd7087: or rcx, rax
    rcx = t73;

    // 0x140fd708a: xor r10, rdx
    r10 = t74;

    // 0x140fd708d: imul r10, r9
    r10 = t75;

    // 0x140fd7091: xor r10, rdi
    r10 = t76;

    // 0x140fd709e: xor rax, r10
    rax = t77;

    // 0x140fd70a1: mov edx, r11d
    rdx = t78;

    // 0x140fd70a4: and dl, 0x20
    rdx = t79;

    // 0x140fd70a7: shr dl, 5
    rdx = t80;

    // 0x140fd70ad: xor bl, dl
    rbx = t81;

    // 0x140fd70af: and bl, sil
    rbx = t82;

    // 0x140fd70b2: xor bl, dl
    rbx = t83;

    // 0x140fd70b4: or rax, rcx
    rax = t84;

    // 0x140fd70b7: not bl
    rbx = t85;

    // 0x140fd70b9: setne al
    rax = t86;

    // 0x140fd70bc: and al, bl
    rax = t87;

    // 0x140fd70be: xor r14b, al
    r14 = t88;

    // 0x140fd70c1: and r14b, sil
    r14 = t89;

    // 0x140fd70ce: mov rdi, r15
    rdi = v3881;

    // 0x140fd70d1: xor rdi, rsi
    rdi = t90;

    // 0x140fd70d4: imul rdi, rsi
    rdi = t91;

    // 0x140fd70d8: mov rcx, rdi
    rcx = v4536;

    // 0x140fd70db: shr rcx, 0x3c
    rcx = t92;

    // 0x140fd70df: mov rdx, rdi
    rdx = v4536;

    // 0x140fd70e2: shr rdx, 0x20
    rdx = t93;

    // 0x140fd70e6: shr rdx, cl
    rdx = t94;

    // 0x140fd70f3: mov r9, r15
    r9 = v3881;

    // 0x140fd70f6: mov rbx, r15
    rbx = v3881;

    // 0x140fd70f9: xor r9, r8
    r9 = t95;

    // 0x140fd70fc: imul r9, r8
    r9 = t96;

    // 0x140fd7100: mov rcx, r9
    rcx = v4578;

    // 0x140fd7103: shr rcx, 0x3c
    rcx = t97;

    // 0x140fd7107: mov r10, r9
    r10 = v4578;

    // 0x140fd710a: shr r10, 0x20
    r10 = t98;

    // 0x140fd710e: shr r10, cl
    r10 = t99;

    // 0x140fd7111: xor rdx, rdi
    rdx = t100;

    // 0x140fd7114: imul rdx, rsi
    rdx = t101;

    // 0x140fd7118: xor r10, r9
    r10 = t102;

    // 0x140fd711b: imul r10, r8
    r10 = t103;

    // 0x140fd711f: xor r10, rdx
    r10 = t104;

    // 0x140fd712c: xor rsi, r10
    rsi = t105;

    // 0x140fd7139: mov r8, r15
    r8 = v3881;

    // 0x140fd713c: xor r8, rdi
    r8 = t106;

    // 0x140fd713f: imul r8, rdi
    r8 = t107;

    // 0x140fd7143: mov rcx, r8
    rcx = v4656;

    // 0x140fd7146: shr rcx, 0x3c
    rcx = t108;

    // 0x140fd714a: mov r9, r8
    r9 = v4656;

    // 0x140fd714d: shr r9, 0x20
    r9 = t109;

    // 0x140fd7151: shr r9, cl
    r9 = t110;

    // 0x140fd7154: xor r9, r8
    r9 = t111;

    // 0x140fd7157: imul r9, rdi
    r9 = t112;

    // 0x140fd715b: xor r9, rdx
    r9 = t113;

    // 0x140fd7168: xor rcx, r9
    rcx = t114;

    // 0x140fd716b: mov r8, rcx
    r8 = v4705;

    // 0x140fd7171: movzx ecx, r14b
    rcx = t115;

    // 0x140fd7178: mov rax, r13
    rax = v3786;

    // 0x140fd717b: and eax, ecx
    rax = t116;

    // 0x140fd7181: imul r12, rax
    r12 = t117;

    // 0x140fd7185: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3096;

    // 0x140fd7199: mov r9, qword ptr [rbp - 0x10]
    r9 = v3843;

    // 0x140fd719d: lea r15, [r9 + r12]
    r15 = t118;

    // 0x140fd71b2: sub r13, r15
    r13 = t119;

    // 0x140fd71bf: imul r13, rax
    r13 = v4800;

    // 0x140fd71c3: or r8, rsi
    r8 = t120;

    // 0x140fd71cd: sete al
    rax = t121;

    // 0x140fd71da: mov r8, rbx
    r8 = v4569;

    // 0x140fd71dd: xor r8, rsi
    r8 = t122;

    // 0x140fd71e0: imul r8, rsi
    r8 = t123;

    // 0x140fd71e4: mov rcx, r8
    rcx = v4856;

    // 0x140fd71e7: shr rcx, 0x3c
    rcx = t124;

    // 0x140fd71eb: mov r10, r8
    r10 = v4856;

    // 0x140fd71ee: shr r10, 0x20
    r10 = t125;

    // 0x140fd71f2: shr r10, cl
    r10 = t126;

    // 0x140fd71f5: xor r10, r8
    r10 = t127;

    // 0x140fd71f8: imul r10, rsi
    r10 = t128;

    // 0x140fd71fc: and al, dil
    rax = t129;

    // 0x140fd71ff: xor r10, rdx
    r10 = t130;

    // 0x140fd720e: xor rsi, r10
    rsi = t131;

    // 0x140fd7218: sete cl
    rcx = t132;

    // 0x140fd721b: mov rdi, rcx
    rdi = v4937;

    // 0x140fd7228: mov r10, rbx
    r10 = v4569;

    // 0x140fd722b: xor r10, rsi
    r10 = t133;

    // 0x140fd722e: imul r10, rsi
    r10 = t134;

    // 0x140fd7232: mov rcx, r10
    rcx = v4952;

    // 0x140fd7235: shr rcx, 0x3c
    rcx = t135;

    // 0x140fd7239: mov r8, r10
    r8 = v4952;

    // 0x140fd723c: shr r8, 0x20
    r8 = t136;

    // 0x140fd7240: shr r8, cl
    r8 = t137;

    // 0x140fd7243: movzx eax, al
    rax = t138;

    // 0x140fd7246: and edi, eax
    rdi = t139;

    // 0x140fd724f: xor r8, r10
    r8 = t140;

    // 0x140fd7252: imul r8, rsi
    r8 = t141;

    // 0x140fd7256: xor r8, rdx
    r8 = t142;

    // 0x140fd7259: sub r8, r9
    r8 = t143;

    // 0x140fd725c: sub r8, r12
    r8 = t144;

    // 0x140fd725f: sub r8, r13
    r8 = t145;

    // 0x140fd726c: mov r11, rbx
    r11 = v4569;

    // 0x140fd726f: xor r11, rdx
    r11 = t146;

    // 0x140fd7272: imul r11, rdx
    r11 = t147;

    // 0x140fd7276: mov rcx, r11
    rcx = v5057;

    // 0x140fd7279: shr rcx, 0x3c
    rcx = t148;

    // 0x140fd727d: mov rax, r11
    rax = v5057;

    // 0x140fd7280: shr rax, 0x20
    rax = t149;

    // 0x140fd7284: shr rax, cl
    rax = t150;

    // 0x140fd7291: add r9, r8
    r9 = t151;

    // 0x140fd7294: imul r9, rdi
    r9 = t152;

    // 0x140fd7298: lea rcx, [r9 + r13]
    rcx = t153;

    // 0x140fd72a0: add rcx, r15
    rcx = t154;

    // 0x140fd72ad: sub r10, rcx
    r10 = t155;

    // 0x140fd72b0: xor rax, r11
    rax = t156;

    // 0x140fd72b3: imul rax, rdx
    rax = t157;

    // 0x140fd72c1: mov rdi, rbx
    rdi = v4569;

    // 0x140fd72c4: xor rbx, r11
    rbx = t158;

    // 0x140fd72c7: imul rbx, r11
    rbx = t159;

    // 0x140fd72cb: mov rcx, rbx
    rcx = v5153;

    // 0x140fd72ce: shr rcx, 0x3c
    rcx = t160;

    // 0x140fd72d2: mov rdx, rbx
    rdx = v5153;

    // 0x140fd72d5: shr rdx, 0x20
    rdx = t161;

    // 0x140fd72d9: shr rdx, cl
    rdx = t162;

    // 0x140fd72dc: xor rdx, rbx
    rdx = t163;

    // 0x140fd72df: imul rdx, r11
    rdx = t164;

    // 0x140fd72e3: xor rax, rdx
    rax = t165;

    // 0x140fd72f0: mov rbx, rdi
    rbx = v5144;

    // 0x140fd72f3: xor rbx, r11
    rbx = t166;

    // 0x140fd72f6: imul rbx, r11
    rbx = t167;

    // 0x140fd72fa: mov rcx, rbx
    rcx = v5211;

    // 0x140fd72fd: shr rcx, 0x3c
    rcx = t168;

    // 0x140fd7301: mov r14, rbx
    r14 = v5211;

    // 0x140fd7304: shr r14, 0x20
    r14 = t169;

    // 0x140fd7308: shr r14, cl
    r14 = t170;

    // 0x140fd7315: xor rcx, rax
    rcx = t171;

    // 0x140fd7318: xor r14, rbx
    r14 = t172;

    // 0x140fd731b: imul r14, r11
    r14 = t173;

    // 0x140fd731f: xor r14, rdx
    r14 = t174;

    // 0x140fd732c: xor rax, r14
    rax = t175;

    // 0x140fd732f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3096;

    // 0x140fd7335: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3236;

    // 0x140fd734b: or rax, rcx
    rax = t176;

    // 0x140fd734e: sete al
    rax = t177;

    // 0x140fd735b: mov rbx, rdi
    rbx = v5144;

    // 0x140fd735e: xor rbx, r11
    rbx = t178;

    // 0x140fd7361: imul rbx, r11
    rbx = t179;

    // 0x140fd7365: mov rcx, rbx
    rcx = v5326;

    // 0x140fd7368: shr rcx, 0x3c
    rcx = t180;

    // 0x140fd736c: mov r14, rbx
    r14 = v5326;

    // 0x140fd736f: shr r14, 0x20
    r14 = t181;

    // 0x140fd7373: shr r14, cl
    r14 = t182;

    // 0x140fd7376: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3053;

    // 0x140fd7381: mov r8, qword ptr [rbp - 0x20]
    r8 = v3633;

    // 0x140fd7389: and al, sil
    rax = t183;

    // 0x140fd738c: xor r14, rbx
    r14 = t184;

    // 0x140fd738f: imul r14, r11
    r14 = t185;

    // 0x140fd7393: xor r14, rdx
    r14 = t186;

    // 0x140fd73a9: sete r12b
    r12 = t187;

    // 0x140fd73bd: xor rdi, rax
    rdi = t188;

    // 0x140fd73c0: imul rdi, rax
    rdi = t189;

    // 0x140fd73c4: mov rcx, rdi
    rcx = v5425;

    // 0x140fd73c7: shr rcx, 0x3c
    rcx = t190;

    // 0x140fd73cb: mov rbx, rdi
    rbx = v5425;

    // 0x140fd73ce: shr rbx, 0x20
    rbx = t191;

    // 0x140fd73d2: shr rbx, cl
    rbx = t192;

    // 0x140fd73d5: xor rbx, rdi
    rbx = t193;

    // 0x140fd73d8: imul rbx, rax
    rbx = t194;

    // 0x140fd73dc: xor rbx, rdx
    rbx = t195;

    // 0x140fd73df: sub rbx, qword ptr [rbp - 0x10]
    rbx = t196;

    // 0x140fd73e3: sub rbx, qword ptr [rbp - 0x88]
    rbx = t197;

    // 0x140fd73ea: sub rbx, r13
    rbx = t198;

    // 0x140fd73ed: sub rbx, r9
    rbx = t199;

    // 0x140fd73f0: sub rbx, r10
    rbx = v5496;

    // 0x140fd73fd: add rax, rbx
    rax = t200;

    // 0x140fd7400: add r15, qword ptr [rbp - 0x78]
    r15 = t201;

    // 0x140fd7404: add r15, qword ptr [rbp - 0x80]
    r15 = t202;

    // 0x140fd7408: add r15, r10
    r15 = v5530;

    // 0x140fd7415: add rcx, r15
    rcx = t203;

    // 0x140fd7420: add rcx, rax
    rcx = v5548;

    // 0x140fd742c: mov r8, qword ptr [rbp - 0x68]
    r8 = v3012;

    // 0x140fd7430: mov eax, r8d
    rax = t204;

    // 0x140fd7433: and eax, edx
    rax = t205;

    // 0x140fd7435: add eax, eax
    rax = t206;

    // 0x140fd7437: lea esi, [r8 + rdx]
    rsi = t207;

    // 0x140fd7441: and esi, r10d
    rsi = t208;

    // 0x140fd7444: neg eax
    rax = t209;

    // 0x140fd7446: add eax, r8d
    rax = t210;

    // 0x140fd7449: add eax, 0x2a58a3
    rax = t211;

    // 0x140fd744e: and eax, r10d
    rax = t212;

    // 0x140fd7451: mov rdi, r8
    rdi = v5592;

    // 0x140fd7454: shr rdi, 0x17
    rdi = t213;

    // 0x140fd7458: mov rcx, r8
    rcx = v5592;

    // 0x140fd745b: mov r9, r8
    r9 = v5592;

    // 0x140fd745e: shr rcx, 0x16
    rcx = t214;

    // 0x140fd7462: and ecx, 0x784142
    rcx = t215;

    // 0x140fd746d: setb r8b
    r8 = t216;

    // 0x140fd7475: seta bl
    rbx = t217;

    // 0x140fd7478: add edi, r8d
    rdi = t218;

    // 0x140fd7481: lea esi, [rdi + r11]
    rsi = t219;

    // 0x140fd7485: mov r14d, esi
    r14 = t219;

    // 0x140fd7488: sub esi, ecx
    rsi = t220;

    // 0x140fd748a: sub esi, ebx
    rsi = t221;

    // 0x140fd748c: mov edx, esi
    rdx = t221;

    // 0x140fd748e: shl rsi, 0x17
    rsi = t222;

    // 0x140fd7492: or rax, rsi
    rax = t223;

    // 0x140fd7495: and r14d, r10d
    r14 = t224;

    // 0x140fd7498: and edx, r10d
    rdx = t225;

    // 0x140fd749b: mov r13, r9
    r13 = v5673;

    // 0x140fd749e: shr r9, 0x2e
    r9 = t226;

    // 0x140fd74a2: shr r13, 0x2d
    r13 = t227;

    // 0x140fd74a6: and r13d, 0x2d161
    r13 = t228;

    // 0x140fd74b6: sete r15b
    r15 = t229;

    // 0x140fd74ba: and r15d, r8d
    r15 = t230;

    // 0x140fd74c2: setb sil
    rsi = t231;

    // 0x140fd74c6: or esi, r15d
    rsi = t232;

    // 0x140fd74ce: seta dil
    rdi = t233;

    // 0x140fd74d2: or ecx, ebx
    rcx = t234;

    // 0x140fd74d4: neg ecx
    rcx = t235;

    // 0x140fd74de: sete dl
    rdx = t236;

    // 0x140fd74e1: and edx, ebx
    rdx = t237;

    // 0x140fd74e3: or edx, edi
    rdx = t238;

    // 0x140fd74e5: add edx, r13d
    rdx = t239;

    // 0x140fd74e8: add esi, r9d
    rsi = t240;

    // 0x140fd74eb: sub esi, edx
    rsi = t241;

    // 0x140fd74ed: add esi, 0x168b0
    rsi = t242;

    // 0x140fd74f3: shl rsi, 0x2e
    rsi = t243;

    // 0x140fd7501: and rax, rcx
    rax = t244;

    // 0x140fd7504: or rax, rsi
    rax = t245;

    // 0x140fd7507: mov r14, r12
    r14 = v5409;

    // 0x140fd750a: or r14, qword ptr [rbp - 0x18]
    r14 = v5289;

    // 0x140fd7516: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4919;

    // 0x140fd751d: or rdx, qword ptr [rbp - 0x98]
    rdx = t246;

    // 0x140fd7524: setne dl
    rdx = t247;

    // 0x140fd7527: or dl, bl
    rdx = t247;

    // 0x140fd7529: and dl, cl
    rdx = t248;

    // 0x140fd752b: movzx edx, dl
    rdx = t249;

    // 0x140fd752e: or rdx, r14
    rdx = v6035;

    // 0x140fd7531: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x140fd7535: sub rcx, rax
    rcx = t250;

    // 0x140fd7538: imul rcx, rdx
    rcx = t251;

    // 0x140fd753c: mov r12, rdx
    r12 = v6037;

    // 0x140fd753f: add rcx, rax
    rcx = t252;

    // 0x140fd7546: mov r8, qword ptr [rbp - 0x60]
    r8 = v3038;

    // 0x140fd754a: mov rcx, r8
    rcx = v6079;

    // 0x140fd755b: mov rax, rcx
    rax = v6083;

    // 0x140fd7561: mov rdi, rax
    rdi = v6094;

    // 0x140fd7580: mov rax, rcx
    rax = v6113;

    // 0x140fd7591: add rax, rdi
    rax = v6099;

    // 0x140fd75be: mov rbx, rax
    rbx = v6141;

    // 0x140fd75c5: mov rdx, rax
    rdx = v6141;

    // 0x140fd760c: mov r13, rax
    r13 = v6141;

    // 0x140fd7641: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x140fd7648: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5571;

    // 0x140fd764f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6060;

    // 0x140fd7689: mov rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x140fd7690: sub rax, rcx
    rax = t253;

    // 0x140fd7693: mov rsi, r12
    rsi = v6058;

    // 0x140fd769a: imul rax, r12
    rax = t254;

    // 0x140fd769e: add rax, rcx
    rax = t255;

    // 0x140fd76c4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2974;

    // 0x140fd76cb: sub rdx, r12
    rdx = t256;

    // 0x140fd76ce: imul rdx, rsi
    rdx = t257;

    // 0x140fd76d5: add rdx, rcx
    rdx = t258;

    // 0x140fd76f7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3012;

    // 0x140fd76fb: imul rdi, r8
    rdi = t259;

    // 0x140fd76ff: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3081;

    // 0x140fd7706: sub r8, r11
    r8 = v6672;

    // 0x140fd7709: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3826;

    // 0x140fd770d: mov rsi, rbx
    rsi = v6688;

    // 0x140fd7710: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3764;

    // 0x140fd7717: or rsi, r9
    rsi = v6690;

    // 0x140fd7722: sub rdi, r11
    rdi = v6674;

    // 0x140fd7725: sub rdi, r9
    rdi = v6709;

    // 0x140fd7728: mov rax, qword ptr [rbp - 0x38]
    rax = v4735;

    // 0x140fd772c: mov r10, rax
    r10 = v6725;

    // 0x140fd772f: or r10, rbx
    r10 = t260;

    // 0x140fd7732: imul r10, rdi
    r10 = t261;

    // 0x140fd773a: sub r8, r9
    r8 = v6680;

    // 0x140fd773d: add rdi, r10
    rdi = v6736;

    // 0x140fd7740: sub r8, r10
    r8 = t262;

    // 0x140fd7743: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4808;

    // 0x140fd774a: or r14, r11
    r14 = v6766;

    // 0x140fd774d: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4986;

    // 0x140fd7754: or rsi, r13
    rsi = t263;

    // 0x140fd7757: or rsi, r14
    rsi = t264;

    // 0x140fd775a: or r14, r13
    r14 = t265;

    // 0x140fd775d: imul r8, r14
    r8 = t266;

    // 0x140fd7761: add r8, rdi
    r8 = t267;

    // 0x140fd776b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2861;

    // 0x140fd7779: mov edi, dword ptr [rbp - 0x44]
    rdi = t115;

    // 0x140fd777c: xor dil, 1
    rdi = t268;

    // 0x140fd7780: movzx edi, dil
    rdi = t269;

    // 0x140fd7784: mov ebx, edi
    rbx = t269;

    // 0x140fd7786: or bl, r8b
    rbx = t270;

    // 0x140fd7789: mov r10, r8
    r10 = v6821;

    // 0x140fd778c: and bl, r9b
    rbx = t271;

    // 0x140fd778f: movzx r8d, bl
    r8 = t272;

    // 0x140fd7793: and r8d, 1
    r8 = t273;

    // 0x140fd7797: or r8, r14
    r8 = t274;

    // 0x140fd77a4: imul r9, r8
    r9 = t275;

    // 0x140fd77b2: add r8, r9
    r8 = t276;

    // 0x140fd77c1: or r14, r10
    r14 = v6791;

    // 0x140fd77c4: or r14, rdi
    r14 = t277;

    // 0x140fd77d1: imul rdi, r14
    rdi = t278;

    // 0x140fd77df: add r8, rdi
    r8 = t279;

    // 0x140fd77e2: imul r8, qword ptr [rbp - 0xf8]
    r8 = t280;

    // 0x140fd77fb: imul rdi, r14
    rdi = t281;

    // 0x140fd7809: add r8, rdi
    r8 = t282;

    // 0x140fd780c: imul r8, qword ptr [rbp - 0x70]
    r8 = t283;

    // 0x140fd7818: mov r8, rax
    r8 = v6725;

    // 0x140fd781b: or rsi, rax
    rsi = t284;

    // 0x140fd7828: imul rdi, rsi
    rdi = t285;

    // 0x140fd7836: add rsi, rdi
    rsi = t286;

    // 0x140fd7839: imul rsi, qword ptr [rbp - 0x50]
    rsi = t287;

    // 0x140fd7845: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2993;

    // 0x140fd784c: sub rsi, r12
    rsi = t288;

    // 0x140fd784f: imul rsi, qword ptr [rbp - 0x28]
    rsi = t289;

    // 0x140fd7854: add rsi, rcx
    rsi = t290;

    // 0x140fd7868: sub rax, rdx
    rax = v7062;

    // 0x140fd786b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3826;

    // 0x140fd786f: imul rax, rdi
    rax = v7064;

    // 0x140fd7873: add rax, rdx
    rax = v7074;

    // 0x140fd7883: imul rcx, r8
    rcx = t291;

    // 0x140fd7894: sub rsi, rcx
    rsi = t292;

    // 0x140fd789b: add rax, rcx
    rax = t293;

    // 0x140fd78a8: add rcx, rax
    rcx = t294;

    // 0x140fd78ab: mov r10, qword ptr [rbp - 0x18]
    r10 = v5289;

    // 0x140fd78b3: add rcx, rsi
    rcx = v7136;

    // 0x140fd78c7: mov rsi, rdi
    rsi = v7072;

    // 0x140fd78ca: imul rax, rdi
    rax = v7169;

    // 0x140fd78d8: imul rsi, rcx
    rsi = v7177;

    // 0x140fd78e9: imul rcx, r8
    rcx = t295;

    // 0x140fd78ed: sub rsi, rcx
    rsi = t296;

    // 0x140fd78fa: add rdx, rsi
    rdx = t297;

    // 0x140fd78fd: imul rdx, r11
    rdx = v7207;

    // 0x140fd7901: sub rsi, rdx
    rsi = t298;

    // 0x140fd7904: mov r9, rsi
    r9 = v7219;

    // 0x140fd7911: add rsi, r9
    rsi = t299;

    // 0x140fd7914: imul rsi, r13
    rsi = t300;

    // 0x140fd7918: sub r9, rsi
    r9 = t301;

    // 0x140fd7925: add rdi, r9
    rdi = t302;

    // 0x140fd792c: sub r9, rdi
    r9 = v7243;

    // 0x140fd7939: add r8, r9
    r8 = t303;

    // 0x140fd7948: add rax, rcx
    rax = t304;

    // 0x140fd794b: add rax, rdx
    rax = t305;

    // 0x140fd794e: add rax, rsi
    rax = t306;

    // 0x140fd7951: add rax, rdi
    rax = v7311;

    // 0x140fd7954: add rax, r8
    rax = v7319;

    // 0x140fd7961: add rcx, rax
    rcx = t307;

    // 0x140fd7964: add rcx, qword ptr [rbp - 0x10]
    rcx = t308;

    // 0x140fd7968: mov r12, r15
    r12 = v6439;

    // 0x140fd7972: pop rbp
    rbp = v2057;

    // 0x140453973: mov rsp, r12
    rsp = v7353;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6454;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6581;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6641;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6802;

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
    rax = v6898;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6943;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6974;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7014;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7043;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7437;

    // 0x14001603c: mov rax, rcx
    rax = v7381;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7381;

    // 0x140016056: imul r10, r9
    r10 = t309;

    // 0x14001605a: mov rbx, r10
    rbx = v7525;

    // 0x14001605d: shr rbx, 0x20
    rbx = t310;

    // 0x140016061: mov rcx, r10
    rcx = v7525;

    // 0x140016064: shr rcx, 0x3c
    rcx = t311;

    // 0x140016068: shr rbx, cl
    rbx = t312;

    // 0x14001606b: xor rbx, r10
    rbx = t313;

    // 0x14001606e: imul rbx, r9
    rbx = t314;

    // 0x140016072: xor rbx, rax
    rbx = t315;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t316;

    // 0x140016099: xor rdi, rax
    rdi = t317;

    // 0x14001609c: xor rdi, rcx
    rdi = t318;

    // 0x14001609f: imul rbx, rdx
    rbx = t319;

    // 0x1400160aa: sub rax, rbx
    rax = t320;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7600;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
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
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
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
    *(uint8_t*)0x7fff001feecf = t342;
    *(uint8_t*)0x7fff001feece = t343;
    *(uint8_t*)0x7fff001feecd = t344;
    *(uint8_t*)0x7fff001feecc = t345;
    *(uint8_t*)0x7fff001feecb = t346;
    *(uint8_t*)0x7fff001feeca = t347;
    *(uint8_t*)0x7fff001feec9 = t348;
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
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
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
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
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
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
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
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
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
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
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

    // 0x1404312a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b67c0c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b67c1d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd6b35: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd6b44: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x9f;
    *(uint8_t*)0x7fff001fedbe = 0x14;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0x5b;
    *(uint8_t*)0x7fff001fedbb = 0x31;
    *(uint8_t*)0x7fff001fedba = 0xbd;
    *(uint8_t*)0x7fff001fedb9 = 0x62;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140fd6b4d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t405;
    *(uint8_t*)0x7fff001fedf6 = t406;
    *(uint8_t*)0x7fff001fedf5 = t407;
    *(uint8_t*)0x7fff001fedf4 = t408;
    *(uint8_t*)0x7fff001fedf3 = t409;
    *(uint8_t*)0x7fff001fedf2 = t410;
    *(uint8_t*)0x7fff001fedf1 = t411;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140fd6b56: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t412;
    *(uint8_t*)0x7fff001fed56 = t413;
    *(uint8_t*)0x7fff001fed55 = t414;
    *(uint8_t*)0x7fff001fed54 = t415;
    *(uint8_t*)0x7fff001fed53 = t416;
    *(uint8_t*)0x7fff001fed52 = t417;
    *(uint8_t*)0x7fff001fed51 = t418;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x140fd6b86: cmp r11, rax
    *(bytes<0>*)<sym> = 0x342b96c1948fb32b;

    // 0x140fd6b8f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2861;

    // 0x140fd6ba2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x342b96c1948fb32c;

    // 0x140fd6bab: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2893;

    // 0x140fd6bf1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t419;
    *(uint8_t*)0x7fff001fed5e = t420;
    *(uint8_t*)0x7fff001fed5d = t421;
    *(uint8_t*)0x7fff001fed5c = t422;
    *(uint8_t*)0x7fff001fed5b = t423;
    *(uint8_t*)0x7fff001fed5a = t424;
    *(uint8_t*)0x7fff001fed59 = t425;
    *(uint64_t*)0x7fff001fed58 = v2974;

    // 0x140fd6c00: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t426;
    *(uint8_t*)0x7fff001fed2e = t427;
    *(uint8_t*)0x7fff001fed2d = t428;
    *(uint8_t*)0x7fff001fed2c = t429;
    *(uint8_t*)0x7fff001fed2b = t430;
    *(uint8_t*)0x7fff001fed2a = t431;
    *(uint8_t*)0x7fff001fed29 = t432;
    *(uint64_t*)0x7fff001fed28 = v2993;

    // 0x140fd6c0f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3012;

    // 0x140fd6c1b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3025;

    // 0x140fd6c32: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t440;
    *(uint8_t*)0x7fff001fed3e = t441;
    *(uint8_t*)0x7fff001fed3d = t442;
    *(uint8_t*)0x7fff001fed3c = t443;
    *(uint8_t*)0x7fff001fed3b = t444;
    *(uint8_t*)0x7fff001fed3a = t445;
    *(uint8_t*)0x7fff001fed39 = t446;
    *(uint64_t*)0x7fff001fed38 = v3040;

    // 0x140fd6c41: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t447;
    *(uint8_t*)0x7fff001fedc6 = t448;
    *(uint8_t*)0x7fff001fedc5 = t449;
    *(uint8_t*)0x7fff001fedc4 = t450;
    *(uint8_t*)0x7fff001fedc3 = t451;
    *(uint8_t*)0x7fff001fedc2 = t452;
    *(uint8_t*)0x7fff001fedc1 = t453;
    *(uint64_t*)0x7fff001fedc0 = v3053;

    // 0x140fd6c4d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t454;
    *(uint8_t*)0x7fff001fede6 = t455;
    *(uint8_t*)0x7fff001fede5 = t456;
    *(uint8_t*)0x7fff001fede4 = t457;
    *(uint8_t*)0x7fff001fede3 = t458;
    *(uint8_t*)0x7fff001fede2 = t459;
    *(uint8_t*)0x7fff001fede1 = t460;
    *(uint64_t*)0x7fff001fede0 = v3066;

    // 0x140fd6c5f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3081;

    // 0x140fd6c80: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9d90b991210123f;

    // 0x140fd6c95: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x9d90b9912101240;

    // 0x140fd6cfd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb746bacea197549a;

    // 0x140fd6d04: mov eax, r15d
    *(bytes<0>*)<sym> = t461;

    // 0x140fd6d0d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3236;

    // 0x140fd6d1b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x140fd6d4f: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3313;

    // 0x140fd6d63: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x7e;
    *(uint8_t*)0x7fff001fee06 = 0xa9;
    *(uint8_t*)0x7fff001fee05 = 0x14;
    *(uint8_t*)0x7fff001fee04 = 0x46;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0x19;
    *(uint8_t*)0x7fff001fee01 = 0x34;
    *(uint64_t*)0x7fff001fee00 = v3096;

    // 0x140fd6e1e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3038;

    // 0x140fd6e58: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x140fd6e5f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x36;
    *(uint8_t*)0x7fff001fed66 = 0x7a;
    *(uint8_t*)0x7fff001fed65 = 0x24;
    *(uint8_t*)0x7fff001fed64 = 0xcf;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v3648;

    // 0x140fd6eb5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x24da68efd79dc6b2;

    // 0x140fd6ec2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3764;

    // 0x140fd6eeb: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140fd6ef5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3826;

    // 0x140fd6f00: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3843;

    // 0x140fd6f1c: mov esi, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x140fd6f1f: shr esi, 0x1a
    *(bytes<0>*)<sym> = t463;

    // 0x140fd6f28: mov edi, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x140fd6f2b: shr edi, 0xd
    *(bytes<0>*)<sym> = t464;

    // 0x140fd6f2e: mov r10d, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x140fd6f31: neg r10d
    *(bytes<0>*)<sym> = t465;

    // 0x140fd6f3a: and r10d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x140fd6f40: sub ecx, r15d
    *(bytes<0>*)<sym> = t467;

    // 0x140fd6f43: and ecx, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x140fd6f49: cmp r10w, cx
    *(bytes<0>*)<sym> = t469;

    // 0x140fd6f53: test r10d, r10d
    *(bytes<0>*)<sym> = v3928;

    // 0x140fd6f59: add edi, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x140fd6f5b: lea r10d, [r8 + rdx]
    *(bytes<0>*)<sym> = t471;

    // 0x140fd6f5f: sub edx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x140fd6f61: neg edi
    *(bytes<0>*)<sym> = t472;

    // 0x140fd6f63: and edi, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x140fd6f66: add edx, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x140fd6f69: and r9d, edx
    *(bytes<0>*)<sym> = t475;

    // 0x140fd6f6c: cmp di, r9w
    *(bytes<0>*)<sym> = t476;

    // 0x140fd6f74: test r10d, 0x1fff
    *(bytes<0>*)<sym> = t477;

    // 0x140fd6f85: test edi, edi
    *(bytes<0>*)<sym> = v4018;

    // 0x140fd6f9e: shl edx, 0xd
    *(bytes<0>*)<sym> = t478;

    // 0x140fd6fa1: or edx, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x140fd6fa3: movzx ecx, r11b
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x140fd6fa7: shl ecx, 0x1a
    *(bytes<0>*)<sym> = t482;

    // 0x140fd6faa: and edx, 0x3ffffff
    *(bytes<0>*)<sym> = t483;

    // 0x140fd6fb0: or edx, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x140fd6fb2: mov ebx, r15d
    *(bytes<0>*)<sym> = t462;

    // 0x140fd6fb5: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t485;

    // 0x140fd70a1: mov edx, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x140fd7171: movzx ecx, r14b
    *(bytes<0>*)<sym> = t487;

    // 0x140fd7175: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = t488;
    *(uint8_t*)0x7fff001fedee = t489;
    *(uint8_t*)0x7fff001feded = t490;
    *(uint8_t*)0x7fff001fedec = v4721;
    *(uint32_t*)0x7fff001fedec = v4722;

    // 0x140fd717b: and eax, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x140fd717d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v4735;

    // 0x140fd718d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x36;

    // 0x140fd71a1: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t499;
    *(uint8_t*)0x7fff001fedae = t500;
    *(uint8_t*)0x7fff001fedad = t501;
    *(uint8_t*)0x7fff001fedac = t502;
    *(uint8_t*)0x7fff001fedab = t503;
    *(uint8_t*)0x7fff001fedaa = t504;
    *(uint8_t*)0x7fff001feda9 = t505;
    *(uint64_t*)0x7fff001feda8 = v4753;

    // 0x140fd71b8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4808;

    // 0x140fd71c6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t506;
    *(uint8_t*)0x7fff001fed9e = t507;
    *(uint8_t*)0x7fff001fed9d = t508;
    *(uint8_t*)0x7fff001fed9c = t509;
    *(uint8_t*)0x7fff001fed9b = t510;
    *(uint8_t*)0x7fff001fed9a = t511;
    *(uint8_t*)0x7fff001fed99 = t512;
    *(uint64_t*)0x7fff001fed98 = v4825;

    // 0x140fd7211: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t513;
    *(uint8_t*)0x7fff001feda6 = t514;
    *(uint8_t*)0x7fff001feda5 = t515;
    *(uint8_t*)0x7fff001feda4 = t516;
    *(uint8_t*)0x7fff001feda3 = t517;
    *(uint8_t*)0x7fff001feda2 = t518;
    *(uint8_t*)0x7fff001feda1 = t519;
    *(uint64_t*)0x7fff001feda0 = v4919;

    // 0x140fd7243: movzx eax, al
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x140fd7246: and edi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140fd7248: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t523;
    *(uint8_t*)0x7fff001fed8e = t524;
    *(uint8_t*)0x7fff001fed8d = t525;
    *(uint8_t*)0x7fff001fed8c = t526;
    *(uint8_t*)0x7fff001fed8b = t527;
    *(uint8_t*)0x7fff001fed8a = t528;
    *(uint8_t*)0x7fff001fed89 = t529;
    *(uint64_t*)0x7fff001fed88 = v4986;

    // 0x140fd729c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v5100;

    // 0x140fd7343: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5289;

    // 0x140fd7385: mov dword ptr [r8 + r12], ecx
    *(uint8_t*)0x7fff001fed23 = t537;
    *(uint8_t*)0x7fff001fed22 = t538;
    *(uint8_t*)0x7fff001fed21 = t539;
    *(uint8_t*)0x7fff001fed20 = t540;
    *(uint32_t*)0x7fff001fed20 = t541;

    // 0x140fd73a0: cmp r14, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x140fd741c: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5409;

    // 0x140fd7423: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v5571;

    // 0x140fd7430: mov eax, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x140fd7433: and eax, edx
    *(bytes<0>*)<sym> = t551;

    // 0x140fd7435: add eax, eax
    *(bytes<0>*)<sym> = t552;

    // 0x140fd7437: lea esi, [r8 + rdx]
    *(bytes<0>*)<sym> = t553;

    // 0x140fd7441: and esi, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x140fd7444: neg eax
    *(bytes<0>*)<sym> = t555;

    // 0x140fd7446: add eax, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x140fd7449: add eax, 0x2a58a3
    *(bytes<0>*)<sym> = t557;

    // 0x140fd744e: and eax, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x140fd7462: and ecx, 0x784142
    *(bytes<0>*)<sym> = t559;

    // 0x140fd746b: cmp esi, edx
    *(bytes<0>*)<sym> = t560;

    // 0x140fd7473: cmp eax, esi
    *(bytes<0>*)<sym> = t561;

    // 0x140fd7478: add edi, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x140fd7481: lea esi, [rdi + r11]
    *(bytes<0>*)<sym> = t563;

    // 0x140fd7488: sub esi, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x140fd748a: sub esi, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x140fd7495: and r14d, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x140fd7498: and edx, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x140fd74a6: and r13d, 0x2d161
    *(bytes<0>*)<sym> = t568;

    // 0x140fd74b0: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t569;

    // 0x140fd74ba: and r15d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x140fd74bf: cmp r14d, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x140fd74c6: or esi, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x140fd74cb: cmp edx, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x140fd74d2: or ecx, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x140fd74d4: neg ecx
    *(bytes<0>*)<sym> = t575;

    // 0x140fd74d8: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t576;

    // 0x140fd74e1: and edx, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x140fd74e3: or edx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x140fd74e5: add edx, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x140fd74e8: add esi, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x140fd74eb: sub esi, edx
    *(bytes<0>*)<sym> = t581;

    // 0x140fd74ed: add esi, 0x168b0
    *(bytes<0>*)<sym> = t582;

    // 0x140fd752b: movzx edx, dl
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x140fd7542: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t585;
    *(uint8_t*)0x7fff001fedf6 = t586;
    *(uint8_t*)0x7fff001fedf5 = t587;
    *(uint8_t*)0x7fff001fedf4 = t588;
    *(uint8_t*)0x7fff001fedf3 = t589;
    *(uint8_t*)0x7fff001fedf2 = t590;
    *(uint8_t*)0x7fff001fedf1 = t591;
    *(uint64_t*)0x7fff001fedf0 = v6060;

    // 0x140fd75d5: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd75de: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd7622: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd762c: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd763e: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd764c: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t592;
    *(uint8_t*)0x7fff001fee46 = t593;
    *(uint8_t*)0x7fff001fee45 = t594;
    *(uint8_t*)0x7fff001fee44 = t595;
    *(uint8_t*)0x7fff001fee43 = t596;
    *(uint8_t*)0x7fff001fee42 = t597;
    *(uint8_t*)0x7fff001fee41 = t598;
    *(uint64_t*)0x7fff001fee40 = v6441;

    // 0x140fd7653: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t599;
    *(uint8_t*)0x7fff001fee4e = t600;
    *(uint8_t*)0x7fff001fee4d = t601;
    *(uint8_t*)0x7fff001fee4c = t602;
    *(uint8_t*)0x7fff001fee4b = t603;
    *(uint8_t*)0x7fff001fee4a = t604;
    *(uint8_t*)0x7fff001fee49 = t605;
    *(uint64_t*)0x7fff001fee48 = v6454;

    // 0x140fd7696: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t606;
    *(uint8_t*)0x7fff001fee0e = t607;
    *(uint8_t*)0x7fff001fee0d = t608;
    *(uint8_t*)0x7fff001fee0c = t609;
    *(uint8_t*)0x7fff001fee0b = t610;
    *(uint8_t*)0x7fff001fee0a = t611;
    *(uint8_t*)0x7fff001fee09 = t612;
    *(uint64_t*)0x7fff001fee08 = v6058;

    // 0x140fd76a1: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t613;
    *(uint8_t*)0x7fff001fee76 = t614;
    *(uint8_t*)0x7fff001fee75 = t615;
    *(uint8_t*)0x7fff001fee74 = t616;
    *(uint8_t*)0x7fff001fee73 = t617;
    *(uint8_t*)0x7fff001fee72 = t618;
    *(uint8_t*)0x7fff001fee71 = t619;
    *(uint64_t*)0x7fff001fee70 = v6581;

    // 0x140fd76d8: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t620;
    *(uint8_t*)0x7fff001fee96 = t621;
    *(uint8_t*)0x7fff001fee95 = t622;
    *(uint8_t*)0x7fff001fee94 = t623;
    *(uint8_t*)0x7fff001fee93 = t624;
    *(uint8_t*)0x7fff001fee92 = t625;
    *(uint8_t*)0x7fff001fee91 = t626;
    *(uint64_t*)0x7fff001fee90 = v6641;

    // 0x140fd7764: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t627;
    *(uint8_t*)0x7fff001feece = t628;
    *(uint8_t*)0x7fff001feecd = t629;
    *(uint8_t*)0x7fff001feecc = t630;
    *(uint8_t*)0x7fff001feecb = t631;
    *(uint8_t*)0x7fff001feeca = t632;
    *(uint8_t*)0x7fff001feec9 = t633;
    *(uint64_t*)0x7fff001feec8 = v6802;

    // 0x140fd7780: movzx edi, dil
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x140fd778f: movzx r8d, bl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x140fd7793: and r8d, 1
    *(bytes<0>*)<sym> = t638;

    // 0x140fd77ba: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6898;

    // 0x140fd77ea: mov qword ptr [r15 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t639;
    *(uint8_t*)0x7fff001fef3e = t640;
    *(uint8_t*)0x7fff001fef3d = t641;
    *(uint8_t*)0x7fff001fef3c = t642;
    *(uint8_t*)0x7fff001fef3b = t643;
    *(uint8_t*)0x7fff001fef3a = t644;
    *(uint8_t*)0x7fff001fef39 = t645;
    *(uint64_t*)0x7fff001fef38 = v6943;

    // 0x140fd7811: mov qword ptr [r15 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t646;
    *(uint8_t*)0x7fff001fef66 = t647;
    *(uint8_t*)0x7fff001fef65 = t648;
    *(uint8_t*)0x7fff001fef64 = t649;
    *(uint8_t*)0x7fff001fef63 = t650;
    *(uint8_t*)0x7fff001fef62 = t651;
    *(uint8_t*)0x7fff001fef61 = t652;
    *(uint64_t*)0x7fff001fef60 = v6974;

    // 0x140fd783e: mov qword ptr [r15 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t653;
    *(uint8_t*)0x7fff001fef9e = t654;
    *(uint8_t*)0x7fff001fef9d = t655;
    *(uint8_t*)0x7fff001fef9c = t656;
    *(uint8_t*)0x7fff001fef9b = t657;
    *(uint8_t*)0x7fff001fef9a = t658;
    *(uint8_t*)0x7fff001fef99 = t659;
    *(uint64_t*)0x7fff001fef98 = v7014;

    // 0x140fd7857: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v7043;

    // 0x140fd78b6: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v7150;

    // 0x140453976: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x14045397b;

    // 0x140453983: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x140453987;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t674;
    *(uint8_t*)0x7fff001feff6 = t675;
    *(uint8_t*)0x7fff001feff5 = t676;
    *(uint8_t*)0x7fff001feff4 = t677;
    *(uint8_t*)0x7fff001feff3 = t678;
    *(uint8_t*)0x7fff001feff2 = t679;
    *(uint8_t*)0x7fff001feff1 = t680;
    *(uint64_t*)0x7fff001feff0 = v7393;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t681;
    *(uint8_t*)0x7fff001fefee = t682;
    *(uint8_t*)0x7fff001fefed = t683;
    *(uint8_t*)0x7fff001fefec = t684;
    *(uint8_t*)0x7fff001fefeb = t685;
    *(uint8_t*)0x7fff001fefea = t686;
    *(uint8_t*)0x7fff001fefe9 = t687;
    *(uint64_t*)0x7fff001fefe8 = v7401;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t688;
    *(uint8_t*)0x7fff001fefe6 = t689;
    *(uint8_t*)0x7fff001fefe5 = t690;
    *(uint8_t*)0x7fff001fefe4 = t691;
    *(uint8_t*)0x7fff001fefe3 = t692;
    *(uint8_t*)0x7fff001fefe2 = t693;
    *(uint8_t*)0x7fff001fefe1 = t694;
    *(uint64_t*)0x7fff001fefe0 = v7433;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint64_t*)0x7fff001fefd8 = v7431;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff057 = t702;
    *(uint8_t*)0x7fff001ff056 = t703;
    *(uint8_t*)0x7fff001ff055 = t704;
    *(uint8_t*)0x7fff001ff054 = t705;
    *(uint8_t*)0x7fff001ff053 = t706;
    *(uint8_t*)0x7fff001ff052 = t707;
    *(uint8_t*)0x7fff001ff051 = t708;
    *(uint64_t*)0x7fff001ff050 = v7387;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xa11b2a9002be8924: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t709;
    *(uint8_t*)0xa11b2a9002be8924 = t709;

    // 0xa11b2a9002be8926: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t710;
    *(uint8_t*)0xa11b2a9002be8924 = t710;

    // 0xa11b2a9002be8928: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t711;
    *(uint8_t*)0xa11b2a9002be8924 = t711;

    // 0xa11b2a9002be892a: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t712;
    *(uint8_t*)0xa11b2a9002be8924 = t712;

    // 0xa11b2a9002be892c: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t713;
    *(uint8_t*)0xa11b2a9002be8924 = t713;

    // 0xa11b2a9002be892e: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t714;
    *(uint8_t*)0xa11b2a9002be8924 = t714;

    // 0xa11b2a9002be8930: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t715;
    *(uint8_t*)0xa11b2a9002be8924 = t715;

    // 0xa11b2a9002be8932: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t716;
    *(uint8_t*)0xa11b2a9002be8924 = t716;

    // 0xa11b2a9002be8934: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t717;
    *(uint8_t*)0xa11b2a9002be8924 = t717;

    // 0xa11b2a9002be8936: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t718;
    *(uint8_t*)0xa11b2a9002be8924 = t718;

    // 0xa11b2a9002be8938: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t719;
    *(uint8_t*)0xa11b2a9002be8924 = t719;

    // 0xa11b2a9002be893a: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t720;
    *(uint8_t*)0xa11b2a9002be8924 = t720;

    // 0xa11b2a9002be893c: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t721;
    *(uint8_t*)0xa11b2a9002be8924 = t721;

    // 0xa11b2a9002be893e: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t722;
    *(uint8_t*)0xa11b2a9002be8924 = t722;

    // 0xa11b2a9002be8940: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t723;
    *(uint8_t*)0xa11b2a9002be8924 = t723;

    // 0xa11b2a9002be8942: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t724;
    *(uint8_t*)0xa11b2a9002be8924 = t724;

    // 0xa11b2a9002be8944: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t725;
    *(uint8_t*)0xa11b2a9002be8924 = t725;

    // 0xa11b2a9002be8946: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t726;
    *(uint8_t*)0xa11b2a9002be8924 = t726;

    // 0xa11b2a9002be8948: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t727;
    *(uint8_t*)0xa11b2a9002be8924 = t727;

    // 0xa11b2a9002be894a: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t728;
    *(uint8_t*)0xa11b2a9002be8924 = t728;

    // 0xa11b2a9002be894c: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t729;
    *(uint8_t*)0xa11b2a9002be8924 = t729;

    // 0xa11b2a9002be894e: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t730;
    *(uint8_t*)0xa11b2a9002be8924 = t730;

    // 0xa11b2a9002be8950: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t731;
    *(uint8_t*)0xa11b2a9002be8924 = t731;

    // 0xa11b2a9002be8952: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t732;
    *(uint8_t*)0xa11b2a9002be8924 = t732;

    // 0xa11b2a9002be8954: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t733;
    *(uint8_t*)0xa11b2a9002be8924 = t733;

    // 0xa11b2a9002be8956: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t734;
    *(uint8_t*)0xa11b2a9002be8924 = t734;

    // 0xa11b2a9002be8958: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t735;
    *(uint8_t*)0xa11b2a9002be8924 = t735;

    // 0xa11b2a9002be895a: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t736;
    *(uint8_t*)0xa11b2a9002be8924 = t736;

    // 0xa11b2a9002be895c: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t737;
    *(uint8_t*)0xa11b2a9002be8924 = t737;

    // 0xa11b2a9002be895e: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t738;
    *(uint8_t*)0xa11b2a9002be8924 = t738;

    // 0xa11b2a9002be8960: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t739;
    *(uint8_t*)0xa11b2a9002be8924 = t739;

    // 0xa11b2a9002be8962: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t740;
    *(uint8_t*)0xa11b2a9002be8924 = t740;

    // 0xa11b2a9002be8964: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t741;
    *(uint8_t*)0xa11b2a9002be8924 = t741;

    // 0xa11b2a9002be8966: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t742;
    *(uint8_t*)0xa11b2a9002be8924 = t742;

    // 0xa11b2a9002be8968: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t743;
    *(uint8_t*)0xa11b2a9002be8924 = t743;

    // 0xa11b2a9002be896a: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t744;
    *(uint8_t*)0xa11b2a9002be8924 = t744;

    // 0xa11b2a9002be896c: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t745;
    *(uint8_t*)0xa11b2a9002be8924 = t745;

    // 0xa11b2a9002be896e: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t746;
    *(uint8_t*)0xa11b2a9002be8924 = t746;

    // 0xa11b2a9002be8970: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t747;
    *(uint8_t*)0xa11b2a9002be8924 = t747;

    // 0xa11b2a9002be8972: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t748;
    *(uint8_t*)0xa11b2a9002be8924 = t748;

    // 0xa11b2a9002be8974: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t749;
    *(uint8_t*)0xa11b2a9002be8924 = t749;

    // 0xa11b2a9002be8976: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t750;
    *(uint8_t*)0xa11b2a9002be8924 = t750;

    // 0xa11b2a9002be8978: add byte ptr [rax], al
    *(uint8_t*)0xa11b2a9002be8924 = t751;
    *(uint8_t*)0xa11b2a9002be8924 = t751;
```
