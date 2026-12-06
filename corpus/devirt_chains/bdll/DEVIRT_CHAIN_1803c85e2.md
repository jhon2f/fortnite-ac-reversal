# Devirtualized pseudocode — chain bdll_1803c85e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c85e2` |
| seed | `0x290ee40ce100bff4` |
| insns_emulated | `4000` |
| expected_insns | `9314` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x57c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2951 |
| raw mem_writes | 4123 |
| stmts after lifting | 7074 |
| constant-only writes before fold | 4861 |
| constant-only writes after fold  | 4861 |
| byte-stores coalesced | 280 |
| stmts killed by DCE | 3901 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x57e
```

## CSE common sub-expressions

```
    t1 = (v3198 + v3473)
    t2 = (v3713 * v2990)
    t3 = zext<?>(v3719)
    t4 = zext<?>(v3722)
    t5 = zext<?>(v3730)
    t6 = zext<?>(v3735)
    t7 = (v3765 >> 0x1b)
    t8 = zext<?>(v3774)
    t9 = zext<?>(v3777)
   t10 = concat(0x0, (((~(v3794) & ~(v3798)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3802)
   t12 = zext<?>(v3811)
   t13 = (v3812 << 0x1b)
   t14 = (v3736 | v3816)
   t15 = zext<?>(v3830)
   t16 = (v3858 >> 0x36)
   t17 = zext<?>(v3867)
   t18 = concat(0x0, (((~(v3885) & ~(v3889)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3905 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3909)
   t21 = zext<?>(v3917)
   t22 = zext<?>(v3925)
   t23 = (v3926 << 0x36)
   t24 = (v3823 & v3941)
   t25 = (v3943 | v3934)
   t26 = concat(extract<63:8>(v3934), 0x1)
   t27 = (v3979 - v3950)
   t28 = zext<?>(v4101)
   t29 = zext<?>(v4112)
   t30 = concat(0x0, (((~(v4149) & ~(v4153)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4157)
   t32 = zext<?>(v4166)
   t33 = (v4167 << 0x1b)
   t34 = (v4113 | v4177)
   t35 = zext<?>(v4200)
   t36 = zext<?>(v4209)
   t37 = concat(0x0, (((~(v4226) & ~(v4230)) == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((v4246 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4250)
   t40 = zext<?>(v4258)
   t41 = zext<?>(v4266)
   t42 = (v4267 << 0x36)
   t43 = (v4184 & v4282)
   t44 = (v4284 | v4275)
   t45 = zext<?>(v4325)
   t46 = zext<?>(v4332)
   t47 = zext<?>(v4340)
   t48 = zext<?>(v4343)
   t49 = zext<?>(v4348)
   t50 = zext<?>(v4372)
   t51 = zext<?>(v4380)
   t52 = zext<?>(v4388)
   t53 = (v4396 - v4291)
   t54 = zext<?>(v4417)
   t55 = zext<?>(v4425)
   t56 = concat(extract<63:16>(v4426), (extract<15:0>(v4425) + zext<?>(v4435)))
   t57 = concat(extract<63:16>(v4418), ((extract<15:0>(v4417) + 0x117e) + zext<?>(v4451)))
   t58 = zext<?>(v4465)
   t59 = zext<?>(v4474)
   t60 = zext<?>(v4482)
   t61 = (v4532 * v2990)
   t62 = (v4540 ^ v4538)
   t63 = (v4544 * v4538)
   t64 = (v4555 >> 0x3c)
   t65 = (v4564 >> 0x20)
   t66 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t67 = (v4573 ^ v4551)
   t68 = (v4590 * v4538)
   t69 = (v4603 ^ v4601)
   t70 = (v4605 * v4601)
   t71 = (v4616 >> 0x3c)
   t72 = (v4625 >> 0x20)
   t73 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t74 = (v4634 ^ v4612)
   t75 = (v4641 * v4601)
   t76 = (v4648 ^ v4597)
   t77 = (v4668 ^ v4661)
   t78 = concat(extract<63:8>(v4389), ((v4675 == 1) ? 0x1 : 0x0))
   t79 = (v4696 ^ v4694)
   t80 = (v4709 * v4694)
   t81 = (v4720 >> 0x3c)
   t82 = (v4729 >> 0x20)
   t83 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
   t84 = (v4738 ^ v4716)
   t85 = (v4752 * v4694)
   t86 = (v4759 ^ v4597)
   t87 = (v4781 ^ v4774)
   t88 = concat(extract<63:8>(v4483), ((v4788 == 1) ? 0x1 : 0x0))
   t89 = (v4809 ^ v4807)
   t90 = (v4811 * v4807)
   t91 = (v4822 >> 0x3c)
   t92 = (v4831 >> 0x20)
   t93 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t94 = (v4840 ^ v4818)
   t95 = (v4847 * v4807)
   t96 = zext<?>(v4858)
   t97 = concat(extract<63:8>(v4859), (((v4788 == 1) ? 0x1 : 0x0) & ((v4675 == 1) ? 0x1 : 0x0)))
   t98 = (v4854 ^ v4597)
   t99 = (v4875 ^ v4868)
  t100 = concat(0x0, ((v4882 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4907)
  t102 = zext<?>(v4910)
  t103 = (v4582 * v4911)
  t104 = (v4947 + v4929)
  t105 = (v5933 * v5984)
  t106 = (v5970 + v5986)
  t107 = (v5990 - v5980)
  t108 = (v6089 * v3003)
  t109 = (v6091 - v6106)
  t110 = (v6108 - v6082)
  t111 = (v6124 + v6116)
  t112 = (v4929 + v6183)
  t113 = concat(v3201, v3202, v3203, v3204, v4746, v4747, v4748, v4749)
  t114 = zext<?>(v6254)
  t115 = zext<?>(v6259)
  t116 = zext<?>(v6267)
  t117 = zext<?>(v6270)
  t118 = (v6278 >> 0x1b)
  t119 = zext<?>(v6298)
  t120 = zext<?>(v6301)
  t121 = zext<?>(v6317)
  t122 = (v6318 << 0x1b)
  t123 = (v6271 | v6328)
  t124 = zext<?>(v6342)
  t125 = (v6350 >> 0x36)
  t126 = concat(extract<63:16>(v6352), (extract<15:0>(v6352) + zext<?>(v6361)))
  t127 = zext<?>(v6376)
  t128 = (v6377 << 0x36)
  t129 = (v6335 & v6386)
  t130 = (v6388 - v6179)
  t131 = (v6397 + v6379)
  t132 = (v6405 * v5984)
  t133 = (v6419 - v6413)
  t134 = (v6413 + v6395)
  t135 = zext<?>(v6441)
  t136 = (v6183 + v5986)
  t137 = zext<?>(v6540)
  t138 = zext<?>(v6543)
  t139 = zext<?>(v6551)
  t140 = zext<?>(v6554)
  t141 = (v6562 >> 0x1b)
  t142 = zext<?>(v6582)
  t143 = zext<?>(v6585)
  t144 = zext<?>(v6601)
  t145 = zext<?>(v6610)
  t146 = (v6602 << 0x1b)
  t147 = (v6555 | v6618)
  t148 = (v6632 >> 0x36)
  t149 = concat(extract<63:16>(v6634), (extract<15:0>(v6634) + zext<?>(v6643)))
  t150 = (v6625 & v6657)
  t151 = zext<?>(v6667)
  t152 = (v6668 << 0x36)
  t153 = (v6659 - v6677)
  t154 = (v6679 + v6670)
  t155 = (v6687 * v5984)
  t156 = (v6695 - v6536)
  t157 = concat(extract<63:8>(v6760), (v4749 & 0x2))
  t158 = concat(extract<63:8>(v6760), ((v4749 & 0x2) + (v4749 & 0x2)))
  t159 = concat(0x0, ((v4749 & 0x2) + (v4749 & 0x2)))
  t160 = zext<?>(v6793)
  t161 = zext<?>(v6796)
  t162 = concat(extract<63:8>(v6797), (extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))))
  t163 = concat(extract<63:8>(v6824), (v4749 & 0x7))
  t164 = concat(extract<63:8>(v6799), (extract<7:0>((0x2 + v6442)) & 0x7))
  t165 = concat(extract<63:8>(v6840), (v4749 >> 0x3))
  t166 = zext<?>(v6849)
  t167 = concat(extract<63:8>(v6850), ((v4749 >> 0x3) & 0x7))
  t168 = concat(extract<63:8>(v6859), (v4749 >> 0x2))
  t169 = concat(extract<63:8>(v6859), ((v4749 >> 0x2) & 0x6))
  t170 = concat(extract<63:8>(v6824), (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v6797), ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7))
  t172 = concat(extract<63:8>(v6618), (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v6840), ((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)))
  t174 = concat(extract<63:8>(v6840), (((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7))
  t175 = zext<?>(v6918)
  t176 = concat(extract<63:8>(v6919), ((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)))
  t177 = concat(extract<63:8>(v6919), (((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)))
  t178 = zext<?>(v6937)
  t179 = concat(extract<63:8>(v6919), ((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3))
  t180 = concat(extract<63:8>(v6919), (((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7)))
  t181 = concat(extract<63:8>(v6938), ((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) & 0x7))
  t182 = concat(extract<63:8>(v6961), (v4749 >> 0x6))
  t183 = concat(extract<63:8>(v6840), ((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) & 0x7))
  t184 = concat(extract<63:8>(v6850), (((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6850), ((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v6938), (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v6859), (((v4749 >> 0x2) & 0x6) | (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v6859), -((((v4749 >> 0x2) & 0x6) | (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0))))
  t189 = concat(extract<63:8>(v6859), ((v7024 == 1) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v6859), (((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)))
  t191 = concat(extract<63:8>(v6859), ((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v6850), (((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)))
  t193 = concat(extract<63:8>(v6850), ((((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)) - (((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)) + zext<?>(v7050))))
  t194 = concat(extract<63:8>(v6850), (((((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)) - (((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)) + zext<?>(v7050))) << 0x6))
  t195 = concat(extract<63:8>(v6919), ((((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7)) & 0x3f))
  t196 = concat(extract<63:8>(v6919), (((((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7)) & 0x3f) | (((((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)) - (((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)) + zext<?>(v7050))) << 0x6)))
  t197 = concat(extract<63:8>(v6919), ((((((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7)) & 0x3f) | (((((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)) - (((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)) + zext<?>(v7050))) << 0x6)) - v5688))
  t198 = concat(extract<63:8>(v6919), (((((((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7)) & 0x3f) | (((((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)) - (((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)) + zext<?>(v7050))) << 0x6)) - v5688) + 0x9d))
  t199 = zext<?>(v7101)
  t200 = concat(extract<63:16>(v7102), 0x0)
  t201 = concat(extract<63:8>(v7104), v5703)
  t202 = (v7863 ^ v7861)
  t203 = (v7865 * v7861)
  t204 = (v7876 >> 0x3c)
  t205 = (v7885 >> 0x20)
  t206 = (v7887 >> (zext<64>(extract<7:0>(v7878)) & 0x3f))
  t207 = (v7894 ^ v7872)
  t208 = (v7913 * v7861)
  t209 = (v7920 ^ v4597)
  t210 = (v7924 - v7965)
  t211 = (v8028 + v7967)
  t212 = (v8505 ^ v8501)
  t213 = (v8507 * v8501)
  t214 = (v8518 >> 0x3c)
  t215 = (v8527 >> 0x20)
  t216 = (v8529 >> (zext<64>(extract<7:0>(v8520)) & 0x3f))
  t217 = (v8545 ^ v8543)
  t218 = (v8547 * v8543)
  t219 = (v8558 >> 0x3c)
  t220 = (v8567 >> 0x20)
  t221 = (v8569 >> (zext<64>(extract<7:0>(v8560)) & 0x3f))
  t222 = (v8536 ^ v8514)
  t223 = (v8583 * v8501)
  t224 = (v8576 ^ v8554)
  t225 = (v8594 * v8543)
  t226 = (v8601 ^ v8590)
  t227 = (v8656 ^ v8654)
  t228 = (v8658 * v8654)
  t229 = (v8669 >> 0x3c)
  t230 = (v8678 >> 0x20)
  t231 = (v8680 >> (zext<64>(extract<7:0>(v8671)) & 0x3f))
  t232 = (v8687 ^ v8665)
  t233 = (v8704 * v8654)
  t234 = (v8711 ^ v8590)
  t235 = concat(extract<63:8>(v8715), ((v8730 == 1) ? 0x1 : 0x0))
  t236 = (v8740 ^ v8738)
  t237 = (v8742 * v8738)
  t238 = (v8753 >> 0x3c)
  t239 = (v8762 >> 0x20)
  t240 = (v8764 >> (zext<64>(extract<7:0>(v8755)) & 0x3f))
  t241 = (v8771 ^ v8749)
  t242 = (v8793 * v8738)
  t243 = (v8800 ^ v8590)
  t244 = concat(0x0, ((v8819 == 1) ? 0x1 : 0x0))
  t245 = (v8503 ^ v8823)
  t246 = (v8825 * v8823)
  t247 = (v8836 >> 0x3c)
  t248 = (v8845 >> 0x20)
  t249 = (v8847 >> (zext<64>(extract<7:0>(v8838)) & 0x3f))
  t250 = (v8854 ^ v8832)
  t251 = (v8861 * v8823)
  t252 = (v8868 ^ v8590)
  t253 = (v8890 - v7965)
  t254 = (v8924 + v8916)
  t255 = zext<?>(v8966)
  t256 = concat(extract<63:8>(v8872), ((v8648 == 1) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v8967), (((v8730 == 1) ? 0x1 : 0x0) & ((v8648 == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v8967), ((((v8730 == 1) ? 0x1 : 0x0) & ((v8648 == 1) ? 0x1 : 0x0)) & ((v8819 == 1) ? 0x1 : 0x0)))
  t259 = zext<?>(v8986)
  t260 = (v9032 - v9034)
  t261 = zext<?>(v9115)
  t262 = zext<?>(v9120)
  t263 = zext<?>(v9129)
  t264 = (v9149 + v9147)
  t265 = (v9157 * v9130)
  t266 = (v9147 - v9153)
  t267 = (v9159 + v9163)
  t268 = (v9193 - v9185)
  t269 = (v9203 + v9195)
  t270 = (v9213 * v9149)
  t271 = (v9130 + v9163)
  t272 = (v9215 + v9163)
  t273 = (v9301 + v9293)
  t274 = concat(0x0, (((v8819 == 1) ? 0x1 : 0x0) & ((v8648 == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, ((((v8819 == 1) ? 0x1 : 0x0) & ((v8648 == 1) ? 0x1 : 0x0)) & ((v8730 == 1) ? 0x1 : 0x0)))
  t276 = zext<?>(v9375)
  t277 = zext<?>(v9380)
  t278 = (v9512 + v9508)
  t279 = (v9514 + v9516)
  t280 = (v9514 - v9520)
  t281 = (v9532 + v9524)
  t282 = (v9508 - v9520)
  t283 = (v9516 + v9542)
  t284 = (v9560 + v4542)
  t285 = (v9567 + v9542)
  t286 = (v9550 + v9587)
  t287 = (v9619 + v9611)
  t288 = (v9629 * v9512)
  t289 = (v9631 + v9550)
  t290 = (v9520 + v9645)
  t291 = (v9711 + v9703)
  t292 = (v9733 * v9735)
  t293 = (v9745 + v9763)
  t294 = (v9735 - v9767)
  t295 = (v9775 + v9741)
  t296 = (v9791 - v9763)
  t297 = (v9879 + v9871)
  t298 = (v9903 - v9905)
  t299 = (v9927 | v4783)
  t300 = (v9938 - v9940)
  t301 = (v9929 | v4670)
  t302 = concat(0x0, ((v9955 == 0) ? 0x1 : 0x0))
  t303 = (v10085 * v9936)
  t304 = concat(0x0, (((v9955 == 0) ? 0x1 : 0x0) | 0x1))
  t305 = zext<?>(v10099)
  t306 = (v9942 * v10104)
  t307 = (v10087 - v9940)
  t308 = (v10117 - v10113)
  t309 = (v10113 + v9940)
  t310 = (v10168 - v10166)
  t311 = (v10104 * v3481)
  t312 = (v10240 - v10236)
  t313 = (v10236 + v3453)
  t314 = (v10258 + v10250)
  t315 = (v10365 - v10363)
  t316 = (v10536 & 0xffffffffffffff00)
  t317 = zext<?>(v10570)
  t318 = (v10561 + v10571)
  t319 = (v10711 - v10141)
  t320 = zext<?>(v10813)
  t321 = concat(extract<63:8>(v10814), (((v4882 == 1) ? 0x1 : 0x0) & ((v4675 == 1) ? 0x1 : 0x0)))
  t322 = concat(extract<63:8>(v10814), ((((v4882 == 1) ? 0x1 : 0x0) & ((v4675 == 1) ? 0x1 : 0x0)) & ((v4788 == 1) ? 0x1 : 0x0)))
  t323 = zext<?>(v10831)
  t324 = (v10912 ^ v10908)
  t325 = (v10914 * v10908)
  t326 = (v10925 >> 0x3c)
  t327 = (v10934 >> 0x20)
  t328 = (v10936 >> (zext<64>(extract<7:0>(v10927)) & 0x3f))
  t329 = zext<?>(v10972)
  t330 = zext<?>(v10980)
  t331 = (v10987 ^ v10985)
  t332 = (v10989 * v10985)
  t333 = (v11000 >> 0x3c)
  t334 = (v11009 >> 0x20)
  t335 = (v11011 >> (zext<64>(extract<7:0>(v11002)) & 0x3f))
  t336 = zext<?>(v11025)
  t337 = zext<?>(v11033)
  t338 = zext<?>(v11038)
  t339 = zext<?>(v11048)
  t340 = zext<?>(v11056)
  t341 = zext<?>(v11065)
  t342 = zext<?>(v11070)
  t343 = zext<?>(v11078)
  t344 = zext<?>(v11087)
  t345 = -(v11088)
  t346 = (v11112 * v11103)
  t347 = (v11120 + v11088)
  t348 = (v11205 - v11173)
  t349 = (v11217 - v11215)
  t350 = (v11233 + v11225)
  t351 = (v11322 + v8872)
  t352 = (v11641 + v11690)
  t353 = (v11703 - v11598)
  t354 = (v12811 + v12803)
  t355 = (v12803 + v10379)
  t356 = concat(extract<63:8>(v12766), 0x0)
  t357 = zext<?>(v13057)
  t358 = concat(extract<63:8>(v13058), 0x0)
  t359 = (v14352 - v14348)
  t360 = (v14348 + v12783)
  t361 = (v14372 + v14370)
  t362 = (v14409 * v14411)
  t363 = (v14411 * v14450)
  t364 = (v14466 + v11690)
  t365 = (v15619 + v15668)
  t366 = (v15681 - v15576)
  t367 = (v15689 - v15645)
  t368 = (v15719 + v15705)
  t369 = (v16789 + v16781)
  t370 = (v16781 + v10379)
  t371 = concat(extract<63:8>(v16744), 0x0)
  t372 = zext<?>(v17035)
  t373 = concat(extract<63:8>(v17036), 0x0)
  t374 = (v18352 + v18362)
  t375 = (v18387 * v18389)
  t376 = (v18430 * v18424)
  t377 = (v18432 + v18391)
  t378 = (v18389 * v18428)
  t379 = (v18444 + v15668)
  t380 = (v18424 * v18456)
  t381 = (v18458 + v18448)
  t382 = (v18470 + v18436)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2048)
  t405 = extract<55:48>(v2048)
  t406 = extract<47:40>(v2048)
  t407 = extract<39:32>(v2048)
  t408 = extract<31:24>(v2048)
  t409 = extract<23:16>(v2048)
  t410 = extract<15:8>(v2048)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2054)
  t426 = extract<55:48>(v2054)
  t427 = extract<47:40>(v2054)
  t428 = extract<39:32>(v2054)
  t429 = extract<31:24>(v2054)
  t430 = extract<23:16>(v2054)
  t431 = extract<15:8>(v2054)
  t432 = extract<63:56>(v2051)
  t433 = extract<55:48>(v2051)
  t434 = extract<47:40>(v2051)
  t435 = extract<39:32>(v2051)
  t436 = extract<31:24>(v2051)
  t437 = extract<23:16>(v2051)
  t438 = extract<15:8>(v2051)
  t439 = extract<63:56>(v2247)
  t440 = extract<55:48>(v2247)
  t441 = extract<47:40>(v2247)
  t442 = extract<39:32>(v2247)
  t443 = extract<31:24>(v2247)
  t444 = extract<23:16>(v2247)
  t445 = extract<15:8>(v2247)
  t446 = extract<63:56>(v2058)
  t447 = extract<55:48>(v2058)
  t448 = extract<47:40>(v2058)
  t449 = extract<39:32>(v2058)
  t450 = extract<31:24>(v2058)
  t451 = extract<23:16>(v2058)
  t452 = extract<15:8>(v2058)
  t453 = extract<63:56>(v2053)
  t454 = extract<55:48>(v2053)
  t455 = extract<47:40>(v2053)
  t456 = extract<39:32>(v2053)
  t457 = extract<31:24>(v2053)
  t458 = extract<23:16>(v2053)
  t459 = extract<15:8>(v2053)
  t460 = extract<63:56>(v2057)
  t461 = extract<55:48>(v2057)
  t462 = extract<47:40>(v2057)
  t463 = extract<39:32>(v2057)
  t464 = extract<31:24>(v2057)
  t465 = extract<23:16>(v2057)
  t466 = extract<15:8>(v2057)
  t467 = extract<63:56>(v2805)
  t468 = extract<55:48>(v2805)
  t469 = extract<47:40>(v2805)
  t470 = extract<39:32>(v2805)
  t471 = extract<31:24>(v2805)
  t472 = extract<23:16>(v2805)
  t473 = extract<15:8>(v2805)
  t474 = extract<63:56>(v2818)
  t475 = extract<55:48>(v2818)
  t476 = extract<47:40>(v2818)
  t477 = extract<39:32>(v2818)
  t478 = extract<31:24>(v2818)
  t479 = extract<23:16>(v2818)
  t480 = extract<15:8>(v2818)
  t481 = extract<63:56>(v2990)
  t482 = extract<55:48>(v2990)
  t483 = extract<47:40>(v2990)
  t484 = extract<39:32>(v2990)
  t485 = extract<31:24>(v2990)
  t486 = extract<23:16>(v2990)
  t487 = extract<15:8>(v2990)
  t488 = extract<63:56>(v3003)
  t489 = extract<55:48>(v3003)
  t490 = extract<47:40>(v3003)
  t491 = extract<39:32>(v3003)
  t492 = extract<31:24>(v3003)
  t493 = extract<23:16>(v3003)
  t494 = extract<15:8>(v3003)
  t495 = extract<63:56>(v3016)
  t496 = extract<55:48>(v3016)
  t497 = extract<47:40>(v3016)
  t498 = extract<39:32>(v3016)
  t499 = extract<31:24>(v3016)
  t500 = extract<23:16>(v3016)
  t501 = extract<15:8>(v3016)
  t502 = extract<63:56>(v3029)
  t503 = extract<55:48>(v3029)
  t504 = extract<47:40>(v3029)
  t505 = extract<39:32>(v3029)
  t506 = extract<31:24>(v3029)
  t507 = extract<23:16>(v3029)
  t508 = extract<15:8>(v3029)
  t509 = extract<63:56>(v3042)
  t510 = extract<55:48>(v3042)
  t511 = extract<47:40>(v3042)
  t512 = extract<39:32>(v3042)
  t513 = extract<31:24>(v3042)
  t514 = extract<23:16>(v3042)
  t515 = extract<15:8>(v3042)
  t516 = extract<63:56>(v3094)
  t517 = extract<55:48>(v3094)
  t518 = extract<47:40>(v3094)
  t519 = extract<39:32>(v3094)
  t520 = extract<31:24>(v3094)
  t521 = extract<23:16>(v3094)
  t522 = extract<15:8>(v3094)
  t523 = extract<63:56>(v3146)
  t524 = extract<55:48>(v3146)
  t525 = extract<47:40>(v3146)
  t526 = extract<39:32>(v3146)
  t527 = extract<31:24>(v3146)
  t528 = extract<23:16>(v3146)
  t529 = extract<15:8>(v3146)
  t530 = extract<63:56>(v3481)
  t531 = extract<55:48>(v3481)
  t532 = extract<47:40>(v3481)
  t533 = extract<39:32>(v3481)
  t534 = extract<31:24>(v3481)
  t535 = extract<23:16>(v3481)
  t536 = extract<15:8>(v3481)
  t537 = extract<31:0>(v3715)
  t538 = (v3719 & 0x7fffffc)
  t539 = extract<31:0>((v3711 + v3715))
  t540 = (v3730 & 0x7ffffff)
  t541 = extract<31:0>(v3767)
  t542 = (v3774 & 0x7ffffff)
  t543 = (v3722 - v3735)
  t544 = (0x5ae40d51 + extract<31:0>(v3800))
  t545 = extract<31:0>((v3803 + v3767))
  t546 = (v3811 & 0x7ffffff)
  t547 = (0xcb + extract<31:0>(v3860))
  t548 = (v3777 - v3830)
  t549 = (v3802 & 0x7ffffff)
  t550 = (extract<31:0>(v3907) & extract<31:0>(v3800))
  t551 = (v3909 | extract<31:0>(v3891))
  t552 = (v3917 + v3867)
  t553 = (extract<31:0>(v3715) + 0x8bf355ba)
  t554 = (v4101 & 0x7ffffff)
  t555 = (v3722 - v4112)
  t556 = (0x5ae40d51 + extract<31:0>(v4155))
  t557 = (extract<31:0>(v3767) + v4157)
  t558 = (v4166 & 0x7ffffff)
  t559 = (v3777 - v4209)
  t560 = (v4157 & 0x7ffffff)
  t561 = (extract<31:0>(v4248) & extract<31:0>(v4155))
  t562 = (v4250 | extract<31:0>(v4232))
  t563 = (v4258 + v4200)
  t564 = (extract<31:0>(v2818) * 0x9f81280f)
  t565 = (0x8bf355ba & v4325)
  t566 = extract<31:0>((v4333 * 0x2))
  t567 = extract<31:0>((v4006 + v4326))
  t568 = (v4343 - v4340)
  t569 = extract<63:56>(v4326)
  t570 = extract<55:48>(v4326)
  t571 = extract<47:40>(v4326)
  t572 = extract<39:32>(v4326)
  t573 = extract<31:24>(v4325)
  t574 = extract<23:16>(v4325)
  t575 = extract<15:8>(v4325)
  t576 = (v4325 & 0x7ffff)
  t577 = (v4343 & 0x7ffff)
  t578 = (v4348 & 0x7ffff)
  t579 = (v4325 >> 0x13)
  t580 = (v4332 >> 0x12)
  t581 = (v4380 - v4388)
  t582 = (v4380 - v4372)
  t583 = (extract<31:0>(v4457) - extract<31:0>(v4441))
  t584 = (v4465 << 0x13)
  t585 = (v4474 | v4388)
  t586 = extract<63:56>(v4670)
  t587 = extract<55:48>(v4670)
  t588 = extract<47:40>(v4670)
  t589 = extract<39:32>(v4670)
  t590 = extract<31:24>(v4670)
  t591 = extract<23:16>(v4670)
  t592 = extract<15:8>(v4670)
  t593 = ((v4675 == 1) ? 0x1 : 0x0)
  t594 = extract<63:56>(v4542)
  t595 = extract<55:48>(v4542)
  t596 = extract<47:40>(v4542)
  t597 = extract<39:32>(v4542)
  t598 = extract<31:24>(v4542)
  t599 = extract<23:16>(v4542)
  t600 = extract<15:8>(v4542)
  t601 = extract<31:24>(v4482)
  t602 = extract<23:16>(v4482)
  t603 = extract<15:8>(v4482)
  t604 = extract<63:56>(v4597)
  t605 = extract<55:48>(v4597)
  t606 = extract<47:40>(v4597)
  t607 = extract<39:32>(v4597)
  t608 = extract<31:24>(v4597)
  t609 = extract<23:16>(v4597)
  t610 = extract<15:8>(v4597)
  t611 = extract<63:56>(v4783)
  t612 = extract<55:48>(v4783)
  t613 = extract<47:40>(v4783)
  t614 = extract<39:32>(v4783)
  t615 = extract<31:24>(v4783)
  t616 = extract<23:16>(v4783)
  t617 = extract<15:8>(v4783)
  t618 = ((v4788 == 1) ? 0x1 : 0x0)
  t619 = extract<31:0>(v4801)
  t620 = extract<63:56>(v4877)
  t621 = extract<55:48>(v4877)
  t622 = extract<47:40>(v4877)
  t623 = extract<39:32>(v4877)
  t624 = extract<31:24>(v4877)
  t625 = extract<23:16>(v4877)
  t626 = extract<15:8>(v4877)
  t627 = ((v4882 == 1) ? 0x1 : 0x0)
  t628 = extract<31:0>(v4897)
  t629 = (((v4788 == 1) ? 0x1 : 0x0) & ((v4675 == 1) ? 0x1 : 0x0))
  t630 = zext<?>(v4906)
  t631 = (v4907 & extract<31:0>(v4897))
  t632 = extract<63:56>(v4911)
  t633 = extract<55:48>(v4911)
  t634 = extract<47:40>(v4911)
  t635 = extract<39:32>(v4911)
  t636 = extract<31:24>(v4910)
  t637 = extract<23:16>(v4910)
  t638 = extract<15:8>(v4910)
  t639 = extract<63:56>(v6091)
  t640 = extract<55:48>(v6091)
  t641 = extract<47:40>(v6091)
  t642 = extract<39:32>(v6091)
  t643 = extract<31:24>(v6091)
  t644 = extract<23:16>(v6091)
  t645 = extract<15:8>(v6091)
  t646 = extract<31:0>(v6252)
  t647 = (v6254 & 0x7ffffff)
  t648 = extract<31:0>((0x10 + v6252))
  t649 = (v6267 & 0x7ffffff)
  t650 = extract<31:0>(v6291)
  t651 = (v6298 & 0x7ffffff)
  t652 = (v6270 - v6259)
  t653 = (extract<31:0>(v6291) + zext<?>(v6311))
  t654 = (v6317 & 0x7ffffff)
  t655 = (v6342 - v6301)
  t656 = (extract<15:0>(v6352) + zext<?>(v6361))
  t657 = zext<?>(v6375)
  t658 = zext<?>(v4749)
  t659 = extract<31:0>(v6505)
  t660 = (v6540 & 0x7ffffff)
  t661 = extract<31:0>((0x10 + v6505))
  t662 = (v6551 & 0x7ffffff)
  t663 = extract<31:0>(v6575)
  t664 = (v6582 & 0x7ffffff)
  t665 = (v6554 - v6543)
  t666 = (extract<31:0>(v6575) + zext<?>(v6595))
  t667 = (0x7ffffff & v6601)
  t668 = (v6610 - v6585)
  t669 = (extract<15:0>(v6634) + zext<?>(v6643))
  t670 = zext<?>(v6666)
  t671 = extract<31:0>(v6786)
  t672 = extract<31:0>((0x2 + v6442))
  t673 = extract<31:0>(v6842)
  t674 = ((v4749 & 0x7) - (extract<7:0>((0x2 + v6442)) & 0x7))
  t675 = (((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7) - (extract<7:0>((0x2 + v6442)) & 0x7))
  t676 = extract<31:0>(v6910)
  t677 = extract<31:0>(v6929)
  t678 = (((v4749 >> 0x3) & 0x7) - ((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) & 0x7))
  t679 = (((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) & 0x7) - ((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) & 0x7))
  t680 = (-((((v4749 >> 0x2) & 0x6) | (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0))) & 0x7)
  t681 = extract<31:0>(v7093)
  t682 = (v8633 - v8640)
  t683 = ((v8648 == 1) ? 0x1 : 0x0)
  t684 = (v8715 - v8722)
  t685 = ((v8730 == 1) ? 0x1 : 0x0)
  t686 = (v8804 - v8811)
  t687 = extract<63:56>(v8872)
  t688 = extract<55:48>(v8872)
  t689 = extract<47:40>(v8872)
  t690 = extract<39:32>(v8872)
  t691 = extract<31:24>(v8872)
  t692 = extract<23:16>(v8872)
  t693 = extract<15:8>(v8872)
  t694 = extract<31:0>(v8732)
  t695 = ((((v8730 == 1) ? 0x1 : 0x0) & ((v8648 == 1) ? 0x1 : 0x0)) & ((v8819 == 1) ? 0x1 : 0x0))
  t696 = zext<?>(v8985)
  t697 = extract<63:56>(v9068)
  t698 = extract<55:48>(v9068)
  t699 = extract<47:40>(v9068)
  t700 = extract<39:32>(v9068)
  t701 = extract<31:24>(v9068)
  t702 = extract<23:16>(v9068)
  t703 = extract<15:8>(v9068)
  t704 = (0x90f8e30f * v4325)
  t705 = (0xbedfcdbf + v9115)
  t706 = (v9120 + 0x6b767a79)
  t707 = extract<63:56>(v9315)
  t708 = extract<55:48>(v9315)
  t709 = extract<47:40>(v9315)
  t710 = extract<39:32>(v9315)
  t711 = extract<31:24>(v9315)
  t712 = extract<23:16>(v9315)
  t713 = extract<15:8>(v9315)
  t714 = ((((v8819 == 1) ? 0x1 : 0x0) & ((v8648 == 1) ? 0x1 : 0x0)) & ((v8730 == 1) ? 0x1 : 0x0))
  t715 = zext<?>(v9374)
  t716 = (v9375 | 0x229f107b)
  t717 = extract<63:56>(v9976)
  t718 = extract<55:48>(v9976)
  t719 = extract<47:40>(v9976)
  t720 = extract<39:32>(v9976)
  t721 = extract<31:24>(v9976)
  t722 = extract<23:16>(v9976)
  t723 = extract<15:8>(v9976)
  t724 = extract<63:56>(v9989)
  t725 = extract<55:48>(v9989)
  t726 = extract<47:40>(v9989)
  t727 = extract<39:32>(v9989)
  t728 = extract<31:24>(v9989)
  t729 = extract<23:16>(v9989)
  t730 = extract<15:8>(v9989)
  t731 = extract<63:56>(v9725)
  t732 = extract<55:48>(v9725)
  t733 = extract<47:40>(v9725)
  t734 = extract<39:32>(v9725)
  t735 = extract<31:24>(v9725)
  t736 = extract<23:16>(v9725)
  t737 = extract<15:8>(v9725)
  t738 = extract<63:56>(v9895)
  t739 = extract<55:48>(v9895)
  t740 = extract<47:40>(v9895)
  t741 = extract<39:32>(v9895)
  t742 = extract<31:24>(v9895)
  t743 = extract<23:16>(v9895)
  t744 = extract<15:8>(v9895)
  t745 = extract<63:56>(v9919)
  t746 = extract<55:48>(v9919)
  t747 = extract<47:40>(v9919)
  t748 = extract<39:32>(v9919)
  t749 = extract<31:24>(v9919)
  t750 = extract<23:16>(v9919)
  t751 = extract<15:8>(v9919)
  t752 = (((v9955 == 0) ? 0x1 : 0x0) | 0x1)
  t753 = zext<?>(v10098)
  t754 = extract<63:56>(v10147)
  t755 = extract<55:48>(v10147)
  t756 = extract<47:40>(v10147)
  t757 = extract<39:32>(v10147)
  t758 = extract<31:24>(v10147)
  t759 = extract<23:16>(v10147)
  t760 = extract<15:8>(v10147)
  t761 = extract<63:56>(v10182)
  t762 = extract<55:48>(v10182)
  t763 = extract<47:40>(v10182)
  t764 = extract<39:32>(v10182)
  t765 = extract<31:24>(v10182)
  t766 = extract<23:16>(v10182)
  t767 = extract<15:8>(v10182)
  t768 = extract<63:56>(v10272)
  t769 = extract<55:48>(v10272)
  t770 = extract<47:40>(v10272)
  t771 = extract<39:32>(v10272)
  t772 = extract<31:24>(v10272)
  t773 = extract<23:16>(v10272)
  t774 = extract<15:8>(v10272)
  t775 = extract<63:56>(v10379)
  t776 = extract<55:48>(v10379)
  t777 = extract<47:40>(v10379)
  t778 = extract<39:32>(v10379)
  t779 = extract<31:24>(v10379)
  t780 = extract<23:16>(v10379)
  t781 = extract<15:8>(v10379)
  t782 = (((((((((v4749 >> 0x3) + (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + 0x7) - ((v4749 >> 0x2) & 0x6)) - (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((0x2 + v6442)) - ((v4749 & 0x2) + (v4749 & 0x2))) & 0x7)) & 0x3f) | (((((((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0) | (((~(v6877) & ~(v6881)) == 1) ? 0x1 : 0x0)) + (v4749 >> 0x6)) - (((((v7024 == 1) ? 0x1 : 0x0) & (((~(v6894) & ~(v6898)) == 1) ? 0x1 : 0x0)) | (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0)) + zext<?>(v7050))) << 0x6))
  t783 = zext<?>(v10569)
  t784 = extract<63:56>(v10725)
  t785 = extract<55:48>(v10725)
  t786 = extract<47:40>(v10725)
  t787 = extract<39:32>(v10725)
  t788 = extract<31:24>(v10725)
  t789 = extract<23:16>(v10725)
  t790 = extract<15:8>(v10725)
  t791 = ((((v4882 == 1) ? 0x1 : 0x0) & ((v4675 == 1) ? 0x1 : 0x0)) & ((v4788 == 1) ? 0x1 : 0x0))
  t792 = zext<?>(v10830)
  t793 = (extract<31:0>(v10921) ^ extract<31:0>(v10943))
  t794 = (0xe39b6e93 * v10972)
  t795 = (extract<31:0>(v10996) ^ extract<31:0>(v11018))
  t796 = (0x6b68938d * v11025)
  t797 = (v11033 ^ v10980)
  t798 = (v11038 ^ 0x14bb5e1a)
  t799 = (v11048 + 0xf7d00062)
  t800 = (v11056 * v4325)
  t801 = (v11038 ^ 0x1f91bb20)
  t802 = (v11065 + v11070)
  t803 = (v11078 + 0x302402a1)
  t804 = extract<63:56>(v11124)
  t805 = extract<55:48>(v11124)
  t806 = extract<47:40>(v11124)
  t807 = extract<39:32>(v11124)
  t808 = extract<31:24>(v11124)
  t809 = extract<23:16>(v11124)
  t810 = extract<15:8>(v11124)
  t811 = extract<63:56>(v11565)
  t812 = extract<55:48>(v11565)
  t813 = extract<47:40>(v11565)
  t814 = extract<39:32>(v11565)
  t815 = extract<31:24>(v11565)
  t816 = extract<23:16>(v11565)
  t817 = extract<15:8>(v11565)
  t818 = extract<63:56>(v11690)
  t819 = extract<55:48>(v11690)
  t820 = extract<47:40>(v11690)
  t821 = extract<39:32>(v11690)
  t822 = extract<31:24>(v11690)
  t823 = extract<23:16>(v11690)
  t824 = extract<15:8>(v11690)
  t825 = extract<63:56>(v12766)
  t826 = extract<55:48>(v12766)
  t827 = extract<47:40>(v12766)
  t828 = extract<39:32>(v12766)
  t829 = extract<31:24>(v12766)
  t830 = extract<23:16>(v12766)
  t831 = extract<15:8>(v12766)
  t832 = extract<63:56>(v12813)
  t833 = extract<55:48>(v12813)
  t834 = extract<47:40>(v12813)
  t835 = extract<39:32>(v12813)
  t836 = extract<31:24>(v12813)
  t837 = extract<23:16>(v12813)
  t838 = extract<15:8>(v12813)
  t839 = extract<63:56>(v12832)
  t840 = extract<55:48>(v12832)
  t841 = extract<47:40>(v12832)
  t842 = extract<39:32>(v12832)
  t843 = extract<31:24>(v12832)
  t844 = extract<23:16>(v12832)
  t845 = extract<15:8>(v12832)
  t846 = extract<31:0>(v12993)
  t847 = extract<63:56>(v13821)
  t848 = extract<55:48>(v13821)
  t849 = extract<47:40>(v13821)
  t850 = extract<39:32>(v13821)
  t851 = extract<31:24>(v13821)
  t852 = extract<23:16>(v13821)
  t853 = extract<15:8>(v13821)
  t854 = extract<63:56>(v13834)
  t855 = extract<55:48>(v13834)
  t856 = extract<47:40>(v13834)
  t857 = extract<39:32>(v13834)
  t858 = extract<31:24>(v13834)
  t859 = extract<23:16>(v13834)
  t860 = extract<15:8>(v13834)
  t861 = extract<63:56>(v14331)
  t862 = extract<55:48>(v14331)
  t863 = extract<47:40>(v14331)
  t864 = extract<39:32>(v14331)
  t865 = extract<31:24>(v14331)
  t866 = extract<23:16>(v14331)
  t867 = extract<15:8>(v14331)
  t868 = extract<63:56>(v14388)
  t869 = extract<55:48>(v14388)
  t870 = extract<47:40>(v14388)
  t871 = extract<39:32>(v14388)
  t872 = extract<31:24>(v14388)
  t873 = extract<23:16>(v14388)
  t874 = extract<15:8>(v14388)
  t875 = extract<63:56>(v14496)
  t876 = extract<55:48>(v14496)
  t877 = extract<47:40>(v14496)
  t878 = extract<39:32>(v14496)
  t879 = extract<31:24>(v14496)
  t880 = extract<23:16>(v14496)
  t881 = extract<15:8>(v14496)
  t882 = extract<63:56>(v15543)
  t883 = extract<55:48>(v15543)
  t884 = extract<47:40>(v15543)
  t885 = extract<39:32>(v15543)
  t886 = extract<31:24>(v15543)
  t887 = extract<23:16>(v15543)
  t888 = extract<15:8>(v15543)
  t889 = extract<63:56>(v15668)
  t890 = extract<55:48>(v15668)
  t891 = extract<47:40>(v15668)
  t892 = extract<39:32>(v15668)
  t893 = extract<31:24>(v15668)
  t894 = extract<23:16>(v15668)
  t895 = extract<15:8>(v15668)
  t896 = extract<63:56>(v15727)
  t897 = extract<55:48>(v15727)
  t898 = extract<47:40>(v15727)
  t899 = extract<39:32>(v15727)
  t900 = extract<31:24>(v15727)
  t901 = extract<23:16>(v15727)
  t902 = extract<15:8>(v15727)
  t903 = extract<63:56>(v16744)
  t904 = extract<55:48>(v16744)
  t905 = extract<47:40>(v16744)
  t906 = extract<39:32>(v16744)
  t907 = extract<31:24>(v16744)
  t908 = extract<23:16>(v16744)
  t909 = extract<15:8>(v16744)
  t910 = extract<63:56>(v16791)
  t911 = extract<55:48>(v16791)
  t912 = extract<47:40>(v16791)
  t913 = extract<39:32>(v16791)
  t914 = extract<31:24>(v16791)
  t915 = extract<23:16>(v16791)
  t916 = extract<15:8>(v16791)
  t917 = extract<63:56>(v16810)
  t918 = extract<55:48>(v16810)
  t919 = extract<47:40>(v16810)
  t920 = extract<39:32>(v16810)
  t921 = extract<31:24>(v16810)
  t922 = extract<23:16>(v16810)
  t923 = extract<15:8>(v16810)
  t924 = extract<31:0>(v16971)
  t925 = extract<63:56>(v17799)
  t926 = extract<55:48>(v17799)
  t927 = extract<47:40>(v17799)
  t928 = extract<39:32>(v17799)
  t929 = extract<31:24>(v17799)
  t930 = extract<23:16>(v17799)
  t931 = extract<15:8>(v17799)
  t932 = extract<63:56>(v18309)
  t933 = extract<55:48>(v18309)
  t934 = extract<47:40>(v18309)
  t935 = extract<39:32>(v18309)
  t936 = extract<31:24>(v18309)
  t937 = extract<23:16>(v18309)
  t938 = extract<15:8>(v18309)
  t939 = extract<63:56>(v18366)
  t940 = extract<55:48>(v18366)
  t941 = extract<47:40>(v18366)
  t942 = extract<39:32>(v18366)
  t943 = extract<31:24>(v18366)
  t944 = extract<23:16>(v18366)
  t945 = extract<15:8>(v18366)
  t946 = extract<63:56>(v18474)
  t947 = extract<55:48>(v18474)
  t948 = extract<47:40>(v18474)
  t949 = extract<39:32>(v18474)
  t950 = extract<31:24>(v18474)
  t951 = extract<23:16>(v18474)
  t952 = extract<15:8>(v18474)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e8d97: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180900441: mov rbp, rsp
    rbp = v2770;

    // 0x18090044b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180900456: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180900462: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18090046b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180900474: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180900480: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180900510: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x18090051c: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18090052b: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18090053a: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180900549: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180900585: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1809005b2: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1809005c1: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1809005fd: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x18090073a: add r10, r9
    r10 = t1;

    // 0x180900744: mov rbx, r9
    rbx = v3473;

    // 0x18090077c: mov r11, r10
    r11 = v3549;

    // 0x1809007b8: sub r9, r10
    r9 = v3615;

    // 0x1809007c8: mov rcx, qword ptr [rcx + r15]
    rcx = v2926;

    // 0x1809007d3: mov rcx, qword ptr [rdx + r15]
    rcx = v2926;

    // 0x1809007de: mov rcx, qword ptr [rsi + r15]
    rcx = v2926;

    // 0x1809007f4: add r10, r15
    r10 = v2887;

    // 0x1809007fb: mov r8, qword ptr [r11 + r10]
    r8 = v2926;

    // 0x180900809: imul rdx, r14
    rdx = t2;

    // 0x18090080d: mov r10d, edx
    r10 = t3;

    // 0x180900810: and r10d, 0x7fffffc
    r10 = t4;

    // 0x180900817: lea ecx, [r8 + rdx]
    rcx = t5;

    // 0x180900820: and ecx, esi
    rcx = t6;

    // 0x180900822: mov r14, r8
    r14 = v3711;

    // 0x180900825: mov r13, r8
    r13 = v3711;

    // 0x180900833: mov r9, rdx
    r9 = v3715;

    // 0x180900836: shr r9, 0x1b
    r9 = t7;

    // 0x18090083a: mov r8d, r9d
    r8 = t8;

    // 0x18090083d: and r8d, esi
    r8 = t9;

    // 0x180900846: seta r15b
    r15 = t10;

    // 0x18090084a: add r14d, r15d
    r14 = t11;

    // 0x18090084d: lea r11d, [r14 + r9]
    r11 = t12;

    // 0x180900851: mov ebx, r11d
    rbx = t12;

    // 0x180900854: shl r11, 0x1b
    r11 = t13;

    // 0x180900858: or rcx, r11
    rcx = t14;

    // 0x18090085b: and ebx, esi
    rbx = t15;

    // 0x180900864: mov r12, r13
    r12 = v3745;

    // 0x18090086b: mov r11, rdx
    r11 = v3715;

    // 0x18090086e: shr r11, 0x36
    r11 = t16;

    // 0x180900872: add r12d, r11d
    r12 = t17;

    // 0x18090087b: seta r13b
    r13 = t18;

    // 0x180900888: sete bl
    rbx = t19;

    // 0x18090088b: and ebx, r15d
    rbx = t20;

    // 0x18090088e: or ebx, r13d
    rbx = t21;

    // 0x180900891: add ebx, r12d
    rbx = t22;

    // 0x180900894: shl rbx, 0x36
    rbx = t23;

    // 0x1809008a2: and rcx, rsi
    rcx = t24;

    // 0x1809008a5: or rcx, rbx
    rcx = t25;

    // 0x1809008a8: mov bl, byte ptr [rbp - 1]
    rbx = t26;

    // 0x1809008af: or bl, dil
    rbx = t26;

    // 0x1809008b9: mov r14, r13
    r14 = v3977;

    // 0x1809008bc: sub r14, rcx
    r14 = t27;

    // 0x1809008c2: imul r14, rsi
    r14 = v3981;

    // 0x1809008db: mov r12, qword ptr [rbp - 0x30]
    r12 = v2857;

    // 0x18090090e: sub rbx, r14
    rbx = v4061;

    // 0x18090091e: add r14, r13
    r14 = v3977;

    // 0x180900925: mov rdi, qword ptr [r15 + r14]
    rdi = v2926;

    // 0x180900929: add edx, edi
    rdx = t28;

    // 0x180900930: and edx, eax
    rdx = t29;

    // 0x180900932: mov r15, rdi
    r15 = v4099;

    // 0x180900946: seta r14b
    r14 = t30;

    // 0x18090094a: add r15d, r14d
    r15 = t31;

    // 0x18090094d: add r9d, r15d
    r9 = t32;

    // 0x180900950: mov ebx, r9d
    rbx = t32;

    // 0x180900953: shl r9, 0x1b
    r9 = t33;

    // 0x180900957: or rdx, r9
    rdx = t34;

    // 0x18090095a: mov r9, rdi
    r9 = v4099;

    // 0x180900961: add r9d, r11d
    r9 = t35;

    // 0x180900964: and ebx, eax
    rbx = t36;

    // 0x18090096c: seta r10b
    r10 = t37;

    // 0x18090097a: sete r8b
    r8 = t38;

    // 0x18090097e: and r8d, r14d
    r8 = t39;

    // 0x180900981: or r8d, r10d
    r8 = t40;

    // 0x180900984: add r8d, r9d
    r8 = t41;

    // 0x180900987: shl r8, 0x36
    r8 = t42;

    // 0x180900995: and rdx, rax
    rdx = t43;

    // 0x180900998: or rdx, r8
    rdx = t44;

    // 0x1809009ae: imul r14d, dword ptr [rbp - 0x58], 0x9f81280f
    r14 = t45;

    // 0x1809009b9: and r8d, r14d
    r8 = t46;

    // 0x1809009bc: lea ebx, [r9 + r8*2]
    rbx = t47;

    // 0x1809009c0: lea r10d, [rcx + r14]
    r10 = t48;

    // 0x1809009c4: mov r11d, r10d
    r11 = t48;

    // 0x1809009c7: sub r10d, ebx
    r10 = t49;

    // 0x1809009cf: mov r15d, r14d
    r15 = t45;

    // 0x1809009d9: and r15d, ebx
    r15 = t50;

    // 0x1809009dc: and r11d, ebx
    r11 = t51;

    // 0x1809009df: and r10d, ebx
    r10 = t52;

    // 0x1809009e2: mov r9, r13
    r9 = v3977;

    // 0x1809009e5: sub r9, rdx
    r9 = t53;

    // 0x1809009e8: imul r9, rsi
    r9 = v4398;

    // 0x1809009ef: shr r14d, 0x13
    r14 = t54;

    // 0x1809009f3: shr r8d, 0x12
    r8 = t55;

    // 0x1809009fa: adc r8w, 0
    r8 = t56;

    // 0x180900a02: adc r14w, cx
    r14 = t57;

    // 0x180900a06: sub r14d, r8d
    r14 = t58;

    // 0x180900a09: shl r14d, 0x13
    r14 = t59;

    // 0x180900a0d: or r14d, r10d
    r14 = t60;

    // 0x180900a1a: mov rsi, r12
    rsi = v4010;

    // 0x180900a27: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x180900a3f: imul rcx, qword ptr [rbp - 0x110]
    rcx = t61;

    // 0x180900a51: mov r15, rcx
    r15 = v4534;

    // 0x180900a54: mov rdi, rcx
    rdi = v4534;

    // 0x180900a57: xor r15, rbx
    r15 = t62;

    // 0x180900a5a: imul r15, rbx
    r15 = t63;

    // 0x180900a5e: mov rcx, r15
    rcx = v4551;

    // 0x180900a61: shr rcx, 0x3c
    rcx = t64;

    // 0x180900a65: mov rax, r15
    rax = v4551;

    // 0x180900a68: shr rax, 0x20
    rax = t65;

    // 0x180900a6c: shr rax, cl
    rax = t66;

    // 0x180900a7c: xor rax, r15
    rax = t67;

    // 0x180900a7f: imul rax, rbx
    rax = t68;

    // 0x180900a8d: mov rbx, rdi
    rbx = v4542;

    // 0x180900a90: xor rbx, r8
    rbx = t69;

    // 0x180900a93: imul rbx, r8
    rbx = t70;

    // 0x180900a97: mov rcx, rbx
    rcx = v4612;

    // 0x180900a9a: shr rcx, 0x3c
    rcx = t71;

    // 0x180900a9e: mov r15, rbx
    r15 = v4612;

    // 0x180900aa1: shr r15, 0x20
    r15 = t72;

    // 0x180900aa5: shr r15, cl
    r15 = t73;

    // 0x180900aa8: xor r15, rbx
    r15 = t74;

    // 0x180900aab: imul r15, r8
    r15 = t75;

    // 0x180900abc: xor r15, rax
    r15 = t76;

    // 0x180900ac9: xor rcx, r15
    rcx = t77;

    // 0x180900ad3: sete r10b
    r10 = t78;

    // 0x180900ae5: mov r15, rdi
    r15 = v4542;

    // 0x180900aef: xor r15, rbx
    r15 = t79;

    // 0x180900af2: imul r15, rbx
    r15 = t80;

    // 0x180900af6: mov rcx, r15
    rcx = v4716;

    // 0x180900af9: shr rcx, 0x3c
    rcx = t81;

    // 0x180900afd: mov r12, r15
    r12 = v4716;

    // 0x180900b00: shr r12, 0x20
    r12 = t82;

    // 0x180900b04: shr r12, cl
    r12 = t83;

    // 0x180900b0b: xor r12, r15
    r12 = t84;

    // 0x180900b0e: imul r12, rbx
    r12 = t85;

    // 0x180900b16: xor r12, rax
    r12 = t86;

    // 0x180900b23: xor rcx, r12
    rcx = t87;

    // 0x180900b2d: sete r14b
    r14 = t88;

    // 0x180900b3f: mov r9, rdi
    r9 = v4542;

    // 0x180900b42: xor r9, rdx
    r9 = t89;

    // 0x180900b45: imul r9, rdx
    r9 = t90;

    // 0x180900b49: mov rcx, r9
    rcx = v4818;

    // 0x180900b4c: shr rcx, 0x3c
    rcx = t91;

    // 0x180900b50: mov rbx, r9
    rbx = v4818;

    // 0x180900b53: shr rbx, 0x20
    rbx = t92;

    // 0x180900b57: shr rbx, cl
    rbx = t93;

    // 0x180900b5a: xor rbx, r9
    rbx = t94;

    // 0x180900b5d: imul rbx, rdx
    rbx = t95;

    // 0x180900b61: mov ecx, r14d
    rcx = t96;

    // 0x180900b64: and cl, r10b
    rcx = t97;

    // 0x180900b67: xor rbx, rax
    rbx = t98;

    // 0x180900b74: xor rdx, rbx
    rdx = t99;

    // 0x180900b83: sete dl
    rdx = t100;

    // 0x180900b8c: movzx eax, cl
    rax = t101;

    // 0x180900b8f: and eax, edx
    rax = t102;

    // 0x180900b95: imul r11, rax
    r11 = t103;

    // 0x180900ba3: mov rax, qword ptr [rbp - 0x70]
    rax = v2831;

    // 0x180900bb1: add rdx, r11
    rdx = t104;

    // 0x180900bb4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3549;

    // 0x180900bc9: sub rcx, rdx
    rcx = v4979;

    // 0x180900bcf: add r8, rdx
    r8 = v4995;

    // 0x180900bd7: add r8, rcx
    r8 = v5003;

    // 0x180900bf8: mov r10, rsi
    r10 = v4492;

    // 0x180900c15: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3133;

    // 0x180900c1c: mov rbx, rdx
    rbx = v5074;

    // 0x180900c1f: xor rbx, r9
    rbx = v5072;

    // 0x180900c26: mov rcx, rbx
    rcx = v5085;

    // 0x180900c2d: mov rax, rbx
    rax = v5085;

    // 0x180900c41: mov r12, rdx
    r12 = v5074;

    // 0x180900c44: xor r12, r15
    r12 = v5114;

    // 0x180900c4b: mov rcx, r12
    rcx = v5125;

    // 0x180900c52: mov r13, r12
    r13 = v5125;

    // 0x180900c84: mov rbx, rdx
    rbx = v5074;

    // 0x180900c87: xor rbx, r9
    rbx = v5192;

    // 0x180900c8e: mov rcx, rbx
    rcx = v5203;

    // 0x180900c95: mov r12, rbx
    r12 = v5203;

    // 0x180900c9c: shr r12, cl
    r12 = v5218;

    // 0x180900ca9: mov rsi, rax
    rsi = v5161;

    // 0x180900cca: mov rbx, rdx
    rbx = v5074;

    // 0x180900cd5: add rbx, rdx
    rbx = v5074;

    // 0x180900cd8: mov r12, rdx
    r12 = v5074;

    // 0x180900cde: or rcx, r15
    rcx = v5185;

    // 0x180900cef: xor r12, r15
    r12 = v5310;

    // 0x180900cf6: mov rcx, r12
    rcx = v5319;

    // 0x180900cfd: mov r13, r12
    r13 = v5319;

    // 0x180900d37: imul r14, rax
    r14 = v5064;

    // 0x180900d3b: mov rbx, rax
    rbx = v5393;

    // 0x180900d45: mov rcx, rsi
    rcx = v5406;

    // 0x180900d48: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x180900d4f: mov r8, rcx
    r8 = v5412;

    // 0x180900d52: mov r15, rcx
    r15 = v5412;

    // 0x180900d55: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5025;

    // 0x180900d6c: mov r12, rdi
    r12 = v4963;

    // 0x180900de3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4505;

    // 0x180900df7: mov r8, rbx
    r8 = v5404;

    // 0x180900dfa: imul r9, rbx
    r9 = v5608;

    // 0x180900dfe: mov rcx, rsi
    rcx = v5406;

    // 0x180900e0b: mov rbx, rcx
    rbx = v5626;

    // 0x180900e0e: mov r14, rcx
    r14 = v5626;

    // 0x180900e1b: mov rdi, r12
    rdi = v5452;

    // 0x180900e58: imul rbx, r8
    rbx = v5729;

    // 0x180900ea6: imul r12, r8
    r12 = v5811;

    // 0x180900eae: mov rcx, r15
    rcx = v5422;

    // 0x180900eb8: mov r14, r15
    r14 = v5422;

    // 0x180900ece: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x180900edc: add rbx, r13
    rbx = v5885;

    // 0x180900ef8: mov r15, r10
    r15 = v5052;

    // 0x180900f1b: mov rbx, rsi
    rbx = v5624;

    // 0x180900f31: mov r12, r8
    r12 = v5616;

    // 0x180900f34: imul r12, rbx
    r12 = v5970;

    // 0x180900f38: mov r8, qword ptr [rbp - 0x18]
    r8 = v4911;

    // 0x180900f3c: imul r13, r8
    r13 = t105;

    // 0x180900f40: add rbx, r13
    rbx = t106;

    // 0x180900f43: sub rbx, r12
    rbx = t107;

    // 0x180900f50: sub rcx, rbx
    rcx = v6018;

    // 0x180900f5c: add r9, rbx
    r9 = v6050;

    // 0x180900f5f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2876;

    // 0x180900f67: add r9, rcx
    r9 = v6058;

    // 0x180900f81: imul rbx, qword ptr [rbp - 0x120]
    rbx = t108;

    // 0x180900f90: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2831;

    // 0x180900f94: sub rbx, rdx
    rbx = t109;

    // 0x180900f97: sub rbx, rcx
    rbx = t110;

    // 0x180900fa4: add r14, rbx
    r14 = t111;

    // 0x180900fbb: add rbx, r14
    rbx = v6144;

    // 0x180900fcc: mov r9, rsi
    r9 = v5624;

    // 0x180900fcf: mov r10, rsi
    r10 = v5624;

    // 0x180900fdc: add r11, r9
    r11 = t112;

    // 0x180900ff0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2889;

    // 0x180900ffa: sub rcx, r11
    rcx = v6214;

    // 0x18090100a: add r11, rsi
    r11 = v6181;

    // 0x180901011: mov rax, qword ptr [rbx + r11]
    rax = t113;

    // 0x180901015: mov ecx, eax
    rcx = t114;

    // 0x18090101c: and ecx, edx
    rcx = t115;

    // 0x18090101e: lea r11d, [rax + 0x10]
    r11 = t116;

    // 0x180901022: and r11d, edx
    r11 = t117;

    // 0x180901025: mov rbx, rax
    rbx = v6252;

    // 0x18090102f: shr rbx, 0x1b
    rbx = t118;

    // 0x180901033: mov r14d, ebx
    r14 = t119;

    // 0x180901036: and r14d, edx
    r14 = t120;

    // 0x18090103c: adc ebx, 0
    rbx = t121;

    // 0x18090103f: mov ecx, ebx
    rcx = t121;

    // 0x180901041: shl rbx, 0x1b
    rbx = t122;

    // 0x180901045: or r11, rbx
    r11 = t123;

    // 0x180901048: and ecx, edx
    rcx = t124;

    // 0x18090104a: mov rbx, rax
    rbx = v6252;

    // 0x18090104d: shr rbx, 0x36
    rbx = t125;

    // 0x180901054: adc bx, 0
    rbx = t126;

    // 0x180901058: movzx ecx, bx
    rcx = t127;

    // 0x18090105b: shl rcx, 0x36
    rcx = t128;

    // 0x180901069: and r11, rax
    r11 = t129;

    // 0x18090106c: mov rax, r10
    rax = v6179;

    // 0x18090106f: sub r11, r10
    r11 = t130;

    // 0x180901072: add r11, rcx
    r11 = t131;

    // 0x180901075: imul r11, r8
    r11 = t132;

    // 0x180901079: mov r10, qword ptr [rbp - 0x60]
    r10 = v5626;

    // 0x18090107d: mov rcx, r10
    rcx = v6417;

    // 0x180901080: sub rcx, r11
    rcx = t133;

    // 0x180901083: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v6421;

    // 0x18090108b: add r11, rax
    r11 = t134;

    // 0x18090108e: movzx r14d, byte ptr [rcx + r11]
    r14 = t135;

    // 0x180901093: add r9, r13
    r9 = t136;

    // 0x1809010a6: mov r13, qword ptr [rbp - 0x68]
    r13 = v3549;

    // 0x1809010ae: add rsi, r9
    rsi = v6181;

    // 0x1809010b1: sub rcx, r9
    rcx = v6461;

    // 0x1809010c5: mov r11, qword ptr [rdi + rsi]
    r11 = t113;

    // 0x1809010e7: mov r15, qword ptr [rbp - 0x38]
    r15 = v5616;

    // 0x1809010eb: imul rax, r15
    rax = v6526;

    // 0x1809010ef: mov ecx, r11d
    rcx = t137;

    // 0x1809010f2: and ecx, edx
    rcx = t138;

    // 0x1809010f4: lea edi, [r11 + 0x10]
    rdi = t139;

    // 0x1809010f8: and edi, edx
    rdi = t140;

    // 0x1809010fa: mov r9, r11
    r9 = v6505;

    // 0x180901104: shr r9, 0x1b
    r9 = t141;

    // 0x180901108: mov ebx, r9d
    rbx = t142;

    // 0x18090110b: and ebx, edx
    rbx = t143;

    // 0x18090110f: adc r9d, 0
    r9 = t144;

    // 0x180901113: and edx, r9d
    rdx = t145;

    // 0x180901116: shl r9, 0x1b
    r9 = t146;

    // 0x18090111a: or rdi, r9
    rdi = t147;

    // 0x18090111d: mov rcx, r11
    rcx = v6505;

    // 0x180901120: shr rcx, 0x36
    rcx = t148;

    // 0x180901126: adc cx, 0
    rcx = t149;

    // 0x180901134: and rdi, rdx
    rdi = t150;

    // 0x180901137: movzx ecx, cx
    rcx = t151;

    // 0x18090113a: shl rcx, 0x36
    rcx = t152;

    // 0x180901145: sub rdi, rsi
    rdi = t153;

    // 0x180901148: add rdi, rcx
    rdi = t154;

    // 0x18090114b: imul rdi, r8
    rdi = t155;

    // 0x18090114f: sub rdi, rax
    rdi = t156;

    // 0x180901152: mov rcx, r10
    rcx = v6417;

    // 0x18090115b: mov r8, rsi
    r8 = v6677;

    // 0x180901162: add rax, rdi
    rax = v6717;

    // 0x18090116c: sub rcx, rdi
    rcx = v6709;

    // 0x18090116f: mov rdx, rcx
    rdx = v6750;

    // 0x180901172: mov eax, r14d
    rax = t135;

    // 0x180901175: and al, 2
    rax = t157;

    // 0x180901177: add al, al
    rax = t158;

    // 0x18090117f: or cl, al
    rcx = t159;

    // 0x180901181: mov eax, ecx
    rax = t160;

    // 0x180901183: lea edi, [r14 + 2]
    rdi = t161;

    // 0x180901187: mov ecx, edi
    rcx = t161;

    // 0x180901189: sub dil, al
    rdi = t162;

    // 0x180901194: mov ebx, r14d
    rbx = t135;

    // 0x180901197: and bl, 7
    rbx = t163;

    // 0x18090119a: and cl, 7
    rcx = t164;

    // 0x18090119d: mov r11d, r14d
    r11 = t135;

    // 0x1809011a0: shr r11b, 3
    r11 = t165;

    // 0x1809011a4: mov edx, r11d
    rdx = t166;

    // 0x1809011a7: and dl, 7
    rdx = t167;

    // 0x1809011aa: mov eax, r14d
    rax = t135;

    // 0x1809011ad: shr al, 2
    rax = t168;

    // 0x1809011b0: and al, 6
    rax = t169;

    // 0x1809011b4: seta bl
    rbx = t170;

    // 0x1809011b7: and dil, 7
    rdi = t171;

    // 0x1809011be: seta r9b
    r9 = t172;

    // 0x1809011c2: add r11b, bl
    r11 = t173;

    // 0x1809011c5: add r11b, 7
    r11 = t174;

    // 0x1809011c9: mov esi, r11d
    rsi = t175;

    // 0x1809011cc: sub sil, al
    rsi = t176;

    // 0x1809011cf: sub sil, r9b
    rsi = t177;

    // 0x1809011d2: mov ecx, esi
    rcx = t178;

    // 0x1809011d4: shl sil, 3
    rsi = t179;

    // 0x1809011d8: or sil, dil
    rsi = t180;

    // 0x1809011db: and cl, 7
    rcx = t181;

    // 0x1809011de: mov edi, r14d
    rdi = t135;

    // 0x1809011e1: shr dil, 6
    rdi = t182;

    // 0x1809011e5: and r11b, 7
    r11 = t183;

    // 0x1809011ec: seta dl
    rdx = t184;

    // 0x1809011ef: or dl, bl
    rdx = t185;

    // 0x1809011f4: seta cl
    rcx = t186;

    // 0x1809011f7: or al, r9b
    rax = t187;

    // 0x1809011fa: neg al
    rax = t188;

    // 0x1809011fe: sete al
    rax = t189;

    // 0x180901201: and al, r9b
    rax = t190;

    // 0x180901204: or al, cl
    rax = t191;

    // 0x180901206: add dl, dil
    rdx = t192;

    // 0x18090120e: sbb dl, al
    rdx = t193;

    // 0x180901210: shl dl, 6
    rdx = t194;

    // 0x180901213: and sil, 0x3f
    rsi = t195;

    // 0x180901217: or sil, dl
    rsi = t196;

    // 0x180901221: sub sil, byte ptr [rbp - 0x98]
    rsi = t197;

    // 0x180901228: add sil, 0x9d
    rsi = t198;

    // 0x18090122c: mov eax, esi
    rax = t199;

    // 0x18090122e: mul r13b
    rax = t200;

    // 0x180901231: add al, byte ptr [rbp - 0xa0]
    rax = t201;

    // 0x180901244: mov r10, qword ptr [rbp - 0x30]
    r10 = v2857;

    // 0x180901268: imul rcx, r15
    rcx = v7150;

    // 0x18090126c: mov rax, qword ptr [rbp - 0x90]
    rax = v5422;

    // 0x180901279: mov rdx, rax
    rdx = v7172;

    // 0x180901289: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2844;

    // 0x180901297: mov r12, r13
    r12 = v6469;

    // 0x18090129a: add r9, rax
    r9 = v7202;

    // 0x1809012c5: imul rcx, r15
    rcx = v7262;

    // 0x1809012e4: mov r13, r10
    r13 = v7122;

    // 0x1809012f8: imul rcx, r15
    rcx = v7314;

    // 0x180901306: mov r11, qword ptr [rbp - 0x60]
    r11 = v5626;

    // 0x180901317: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3133;

    // 0x18090131e: mov rdx, rsi
    rdx = v7357;

    // 0x180901321: xor rdx, rax
    rdx = v7355;

    // 0x180901328: mov rcx, rdx
    rcx = v7368;

    // 0x18090132f: mov rdi, rdx
    rdi = v7368;

    // 0x18090133c: mov r8, rdi
    r8 = v7397;

    // 0x180901349: mov rdi, rsi
    rdi = v7357;

    // 0x18090134c: mov rbx, rsi
    rbx = v7357;

    // 0x18090134f: xor rdi, rdx
    rdi = v7406;

    // 0x180901356: mov rcx, rdi
    rcx = v7419;

    // 0x18090135d: mov rsi, rdi
    rsi = v7419;

    // 0x180901372: mov r10, r8
    r10 = v7452;

    // 0x18090138d: mov rdi, rbx
    rdi = v7410;

    // 0x180901390: xor rdi, rdx
    rdi = v7483;

    // 0x180901397: mov rcx, rdi
    rcx = v7494;

    // 0x18090139e: mov rax, rdi
    rax = v7494;

    // 0x1809013bc: mov rdi, rbx
    rdi = v7410;

    // 0x1809013bf: xor rdi, rdx
    rdi = v7541;

    // 0x1809013c6: mov rcx, rdi
    rcx = v7552;

    // 0x1809013cd: mov r8, rdi
    r8 = v7552;

    // 0x180901406: mov r14, r13
    r14 = v7302;

    // 0x180901428: imul rdx, r15
    rdx = v7660;

    // 0x18090143f: mov r8, rbx
    r8 = v7410;

    // 0x180901442: xor r8, rdi
    r8 = v7688;

    // 0x180901449: mov rcx, r8
    rcx = v7699;

    // 0x180901450: mov r10, r8
    r10 = v7699;

    // 0x180901477: mov r11, rdi
    r11 = v7763;

    // 0x180901484: mov r8, rbx
    r8 = v7410;

    // 0x180901487: xor r8, rdi
    r8 = v7767;

    // 0x18090148e: mov rcx, r8
    rcx = v7778;

    // 0x180901495: mov r10, r8
    r10 = v7778;

    // 0x1809014ca: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4542;

    // 0x1809014d1: xor r8, rdi
    r8 = t202;

    // 0x1809014d4: imul r8, rdi
    r8 = t203;

    // 0x1809014d8: mov rcx, r8
    rcx = v7872;

    // 0x1809014db: shr rcx, 0x3c
    rcx = t204;

    // 0x1809014df: mov rax, r8
    rax = v7872;

    // 0x1809014e2: shr rax, 0x20
    rax = t205;

    // 0x1809014e6: shr rax, cl
    rax = t206;

    // 0x1809014ed: add r13, rdx
    r13 = v7668;

    // 0x1809014f0: xor rax, r8
    rax = t207;

    // 0x1809014f3: imul rax, rdi
    rax = t208;

    // 0x1809014f7: xor rax, qword ptr [rbp - 0x50]
    rax = t209;

    // 0x180901516: lea r14, [r8 + r13]
    r14 = v7905;

    // 0x18090151a: sub rax, r14
    rax = t210;

    // 0x18090152e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4099;

    // 0x180901535: mov r11, rsi
    r11 = v7988;

    // 0x18090153f: mov rcx, r11
    rcx = v7999;

    // 0x180901546: mov rdx, r11
    rdx = v7999;

    // 0x18090155a: add rdi, rax
    rdi = t211;

    // 0x18090156e: mov r11, rsi
    r11 = v7988;

    // 0x180901578: mov rcx, r11
    rcx = v8060;

    // 0x18090157f: mov rax, r11
    rax = v8060;

    // 0x180901590: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4911;

    // 0x1809015c2: mov r10, rsi
    r10 = v7988;

    // 0x1809015c5: mov r15, rsi
    r15 = v7988;

    // 0x1809015cf: mov rcx, r10
    rcx = v8160;

    // 0x1809015d6: mov r11, r10
    r11 = v8160;

    // 0x1809015fc: mov rsi, rdx
    rsi = v8224;

    // 0x180901610: mov r10, r15
    r10 = v8151;

    // 0x18090161a: mov rcx, r10
    rcx = v8250;

    // 0x180901621: mov r11, r10
    r11 = v8250;

    // 0x180901662: mov r11, r15
    r11 = v8151;

    // 0x18090166c: mov rcx, r11
    rcx = v8352;

    // 0x180901673: mov rsi, r11
    rsi = v8352;

    // 0x18090168e: mov rax, rsi
    rax = v8392;

    // 0x18090169b: sub rax, rdi
    rax = v8412;

    // 0x1809016b8: add r8, rdi
    r8 = v8120;

    // 0x1809016bb: lea rax, [r8 + r13]
    rax = v7905;

    // 0x1809016bf: add rax, r10
    rax = v8481;

    // 0x1809016d9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3016;

    // 0x1809016e0: mov rbx, rdi
    rbx = v8503;

    // 0x1809016e3: xor rbx, r11
    rbx = t212;

    // 0x1809016e6: imul rbx, r11
    rbx = t213;

    // 0x1809016ea: mov rcx, rbx
    rcx = v8514;

    // 0x1809016ed: shr rcx, 0x3c
    rcx = t214;

    // 0x1809016f1: mov rdx, rbx
    rdx = v8514;

    // 0x1809016f4: shr rdx, 0x20
    rdx = t215;

    // 0x1809016f8: shr rdx, cl
    rdx = t216;

    // 0x180901705: mov rax, rdi
    rax = v8503;

    // 0x180901708: xor rax, r15
    rax = t217;

    // 0x18090170b: imul rax, r15
    rax = t218;

    // 0x18090170f: mov rcx, rax
    rcx = v8554;

    // 0x180901712: shr rcx, 0x3c
    rcx = t219;

    // 0x180901716: mov r12, rax
    r12 = v8554;

    // 0x180901719: shr r12, 0x20
    r12 = t220;

    // 0x18090171d: shr r12, cl
    r12 = t221;

    // 0x180901720: xor rdx, rbx
    rdx = t222;

    // 0x180901723: imul rdx, r11
    rdx = t223;

    // 0x180901727: xor r12, rax
    r12 = t224;

    // 0x18090172a: imul r12, r15
    r12 = t225;

    // 0x18090172e: mov rax, qword ptr [rbp - 0x30]
    rax = v2857;

    // 0x180901732: mov r11, qword ptr [rbp - 0x28]
    r11 = v2876;

    // 0x180901744: xor r12, rdx
    r12 = t226;

    // 0x180901762: mov rbx, rdi
    rbx = v8503;

    // 0x180901765: xor rbx, rax
    rbx = t227;

    // 0x180901768: imul rbx, rax
    rbx = t228;

    // 0x18090176c: mov rcx, rbx
    rcx = v8665;

    // 0x18090176f: shr rcx, 0x3c
    rcx = t229;

    // 0x180901773: mov r15, rbx
    r15 = v8665;

    // 0x180901776: shr r15, 0x20
    r15 = t230;

    // 0x18090177a: shr r15, cl
    r15 = t231;

    // 0x18090177d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6731;

    // 0x180901784: mov r12, qword ptr [rbp - 0x80]
    r12 = v6809;

    // 0x180901790: xor r15, rbx
    r15 = t232;

    // 0x180901793: imul r15, rax
    r15 = t233;

    // 0x180901797: xor r15, rdx
    r15 = t234;

    // 0x1809017a7: sete r15b
    r15 = t235;

    // 0x1809017b9: mov rbx, rdi
    rbx = v8503;

    // 0x1809017bc: xor rbx, rax
    rbx = t236;

    // 0x1809017bf: imul rbx, rax
    rbx = t237;

    // 0x1809017c3: mov rcx, rbx
    rcx = v8749;

    // 0x1809017c6: shr rcx, 0x3c
    rcx = t238;

    // 0x1809017ca: mov r12, rbx
    r12 = v8749;

    // 0x1809017cd: shr r12, 0x20
    r12 = t239;

    // 0x1809017d1: shr r12, cl
    r12 = t240;

    // 0x1809017de: mov r14, qword ptr [rbp - 0x168]
    r14 = v7274;

    // 0x1809017e9: xor r12, rbx
    r12 = t241;

    // 0x1809017ec: imul r12, rax
    r12 = t242;

    // 0x1809017f0: xor r12, rdx
    r12 = t243;

    // 0x180901800: sete r14b
    r14 = t244;

    // 0x18090180e: xor rdi, rax
    rdi = t245;

    // 0x180901811: imul rdi, rax
    rdi = t246;

    // 0x180901815: mov rcx, rdi
    rcx = v8832;

    // 0x180901818: shr rcx, 0x3c
    rcx = t247;

    // 0x18090181c: mov rbx, rdi
    rbx = v8832;

    // 0x18090181f: shr rbx, 0x20
    rbx = t248;

    // 0x180901823: shr rbx, cl
    rbx = t249;

    // 0x180901826: xor rbx, rdi
    rbx = t250;

    // 0x180901829: imul rbx, rax
    rbx = t251;

    // 0x18090182d: xor rbx, rdx
    rbx = t252;

    // 0x180901837: mov rax, rbx
    rax = v8872;

    // 0x18090183a: sub rax, qword ptr [rbp - 0x160]
    rax = t253;

    // 0x180901841: sub rax, qword ptr [rbp - 0x158]
    rax = v8892;

    // 0x180901848: sub rax, r10
    rax = v8900;

    // 0x18090184b: sub rax, rsi
    rax = v8908;

    // 0x180901858: add rcx, rax
    rcx = t254;

    // 0x180901862: add r13, r8
    r13 = v8934;

    // 0x180901865: add r13, r10
    r13 = v8942;

    // 0x180901868: add r13, rsi
    r13 = v8950;

    // 0x18090186b: mov eax, r15d
    rax = t255;

    // 0x18090186e: mov bl, byte ptr [rbp - 2]
    rbx = t256;

    // 0x180901871: and al, bl
    rax = t257;

    // 0x180901873: and al, r14b
    rax = t258;

    // 0x180901876: movzx eax, al
    rax = t259;

    // 0x180901880: mov rdx, rax
    rdx = v8989;

    // 0x180901887: add r13, rcx
    r13 = v8958;

    // 0x18090188e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3667;

    // 0x180901895: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2805;

    // 0x18090189c: sub rax, rcx
    rax = t260;

    // 0x18090189f: mov r13, qword ptr [rbp - 0x10]
    r13 = v8616;

    // 0x1809018a3: or r13, rdx
    r13 = v9000;

    // 0x1809018ae: add rax, rcx
    rax = v9034;

    // 0x1809018b8: mov r11, qword ptr [rbp - 0x30]
    r11 = v2857;

    // 0x1809018d3: imul ecx, dword ptr [rbp - 0x118]
    rcx = t261;

    // 0x1809018da: add eax, ecx
    rax = t262;

    // 0x1809018dc: add eax, 0x6b767a79
    rax = t263;

    // 0x1809018e1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7807;

    // 0x1809018e5: or rdx, qword ptr [rbp - 0x38]
    rdx = v5616;

    // 0x1809018f3: mov r10, qword ptr [rbp - 0x58]
    r10 = v2818;

    // 0x1809018f7: lea rcx, [r10 + rdi]
    rcx = t264;

    // 0x1809018fb: imul rcx, rdx
    rcx = v9151;

    // 0x180901909: imul r9, rax
    r9 = t265;

    // 0x18090190d: sub rdi, rcx
    rdi = t266;

    // 0x180901910: add r9, rdi
    r9 = t267;

    // 0x180901913: mov r15, qword ptr [rbp - 0x48]
    r15 = v7933;

    // 0x18090191b: add rcx, r9
    rcx = v9153;

    // 0x18090191e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3453;

    // 0x180901925: sub rsi, rcx
    rsi = t268;

    // 0x180901932: add r8, rsi
    r8 = t269;

    // 0x18090193f: imul rsi, r10
    rsi = t270;

    // 0x180901943: add rax, rdi
    rax = t271;

    // 0x180901946: add rsi, rdi
    rsi = t272;

    // 0x180901949: sub rax, r9
    rax = v9219;

    // 0x18090194c: sub rsi, r9
    rsi = v9227;

    // 0x18090194f: mov r12, qword ptr [rbp - 0x18]
    r12 = v8102;

    // 0x180901957: sub rax, r8
    rax = v9235;

    // 0x18090195a: sub rsi, r8
    rsi = v9243;

    // 0x18090195d: add r8, rcx
    r8 = v9185;

    // 0x180901965: sub rsi, rax
    rsi = v9265;

    // 0x180901968: add r8, rax
    r8 = v9273;

    // 0x180901975: add rax, r8
    rax = t273;

    // 0x18090197c: add rax, rsi
    rax = v9303;

    // 0x18090198d: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v2951;

    // 0x180901994: sub rsi, rcx
    rsi = v9336;

    // 0x18090199c: mov rax, qword ptr [rbp - 0xc8]
    rax = v2934;

    // 0x1809019a3: sbb rdi, rax
    rdi = v9348;

    // 0x1809019a6: and r14b, bl
    r14 = t274;

    // 0x1809019a9: and r14b, byte ptr [rbp - 3]
    r14 = t275;

    // 0x1809019ad: movzx r10d, r14b
    r10 = t276;

    // 0x1809019b1: mov r14, r11
    r14 = v9087;

    // 0x1809019b4: or r10d, r14d
    r10 = t277;

    // 0x1809019c3: add rsi, rcx
    rsi = v9338;

    // 0x1809019d4: mov rax, qword ptr [rbp - 0x170]
    rax = v7326;

    // 0x1809019db: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7617;

    // 0x1809019f2: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v2977;

    // 0x1809019f9: sub r13, rsi
    r13 = v9456;

    // 0x180901a01: mov rax, qword ptr [rbp - 0x1d8]
    rax = v2964;

    // 0x180901a08: sbb rcx, rax
    rcx = v9468;

    // 0x180901a13: add r13, rsi
    r13 = v9458;

    // 0x180901a23: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x180901a2b: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2990;

    // 0x180901a32: lea rsi, [rdi + rbx]
    rsi = t278;

    // 0x180901a40: lea r9, [rsi + r8]
    r9 = t279;

    // 0x180901a44: imul r9, rdx
    r9 = v9518;

    // 0x180901a48: sub rsi, r9
    rsi = t280;

    // 0x180901a55: add rdx, rsi
    rdx = t281;

    // 0x180901a58: sub rbx, r9
    rbx = t282;

    // 0x180901a5b: add r8, rbx
    r8 = t283;

    // 0x180901a6b: add rsi, qword ptr [rbp - 0xe0]
    rsi = t284;

    // 0x180901a72: add rsi, rbx
    rsi = t285;

    // 0x180901a79: mov rax, qword ptr [rbp - 0x130]
    rax = v3055;

    // 0x180901a80: lea r14, [r8 + rax]
    r14 = t286;

    // 0x180901a84: sub r14, rdx
    r14 = v9589;

    // 0x180901a8b: sub rsi, rdx
    rsi = v9575;

    // 0x180901a8e: sub rsi, r14
    rsi = v9603;

    // 0x180901a9b: add rbx, rsi
    rbx = t287;

    // 0x180901aa8: imul r12, rdi
    r12 = t288;

    // 0x180901aac: add r12, r8
    r12 = t289;

    // 0x180901abd: add r9, rsi
    r9 = t290;

    // 0x180901ac0: sub r12, rdx
    r12 = v9635;

    // 0x180901ac3: add r9, rdx
    r9 = v9649;

    // 0x180901ac6: sub r12, r14
    r12 = v9657;

    // 0x180901ac9: add r9, r14
    r9 = v9665;

    // 0x180901acc: mov r14, qword ptr [rbp - 0x50]
    r14 = v8451;

    // 0x180901ad4: sub r12, rbx
    r12 = v9673;

    // 0x180901ad7: add r9, rbx
    r9 = v9681;

    // 0x180901ae4: add r8, r9
    r8 = t291;

    // 0x180901aec: add r8, r12
    r8 = v9713;

    // 0x180901af9: mov rax, qword ptr [rbp - 0x120]
    rax = v3003;

    // 0x180901b00: imul rdx, rax
    rdx = t292;

    // 0x180901b0e: mov r9, rsi
    r9 = v9741;

    // 0x180901b11: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7226;

    // 0x180901b1b: add rdx, r9
    rdx = v9737;

    // 0x180901b1e: imul rdx, qword ptr [rbp - 0x38]
    rdx = v9755;

    // 0x180901b23: add rdi, rdx
    rdi = t293;

    // 0x180901b26: sub rax, rdi
    rax = t294;

    // 0x180901b29: add rax, rsi
    rax = t295;

    // 0x180901b2c: add r9, qword ptr [rbp - 0x178]
    r9 = v6091;

    // 0x180901b33: sub r9, rdx
    r9 = t296;

    // 0x180901b36: mov r11, qword ptr [rbp - 0x20]
    r11 = v7807;

    // 0x180901b3a: or r11, r15
    r11 = v9179;

    // 0x180901b3d: mov rsi, r11
    rsi = v9809;

    // 0x180901b44: mov rbx, r14
    rbx = v9689;

    // 0x180901b47: mov r15, r14
    r15 = v9689;

    // 0x180901b4a: or rbx, qword ptr [rbp - 0x18]
    rbx = v8102;

    // 0x180901b4e: sub r9, rsi
    r9 = v9799;

    // 0x180901b55: mov rdx, rax
    rdx = v9783;

    // 0x180901b58: sub rdx, rsi
    rdx = v9845;

    // 0x180901b5b: add rsi, rdi
    rsi = v9767;

    // 0x180901b5e: sub rdx, r9
    rdx = v9847;

    // 0x180901b61: add rsi, r9
    rsi = v9855;

    // 0x180901b6e: add rax, rsi
    rax = t297;

    // 0x180901b71: mov r14, qword ptr [rbp - 0x10]
    r14 = v9046;

    // 0x180901b79: add rax, rdx
    rax = v9881;

    // 0x180901b7c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6252;

    // 0x180901b83: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3016;

    // 0x180901b8a: sub rsi, rdx
    rsi = t298;

    // 0x180901b91: add rsi, rdx
    rsi = v9905;

    // 0x180901b94: mov rbx, qword ptr [rbp - 0x180]
    rbx = v4877;

    // 0x180901b9b: or rbx, qword ptr [rbp - 0x190]
    rbx = t299;

    // 0x180901ba2: mov rdx, qword ptr [rbp - 0x200]
    rdx = v3029;

    // 0x180901ba9: mov r9, rdx
    r9 = v9936;

    // 0x180901bac: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v3146;

    // 0x180901bb3: sub r9, rdi
    r9 = t300;

    // 0x180901bb6: or rbx, qword ptr [rbp - 0x198]
    rbx = t301;

    // 0x180901bc7: mov r12, qword ptr [rbp - 0x78]
    r12 = v9013;

    // 0x180901bd3: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2673;

    // 0x180901bde: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v9068;

    // 0x180901bea: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9315;

    // 0x180901bf3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v9422;

    // 0x180901bff: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9403;

    // 0x180901c27: setne cl
    rcx = t302;

    // 0x180901c34: imul rsi, rdx
    rsi = t303;

    // 0x180901c38: or cl, byte ptr [rbp - 1]
    rcx = t304;

    // 0x180901c3b: movzx ebx, cl
    rbx = t305;

    // 0x180901c3e: mov rcx, rbx
    rcx = v10100;

    // 0x180901c41: or rcx, r15
    rcx = v10102;

    // 0x180901c44: mov r13, r15
    r13 = v9824;

    // 0x180901c47: imul r9, rcx
    r9 = t306;

    // 0x180901c4b: sub rsi, rdi
    rsi = t307;

    // 0x180901c4e: sub rsi, r9
    rsi = t308;

    // 0x180901c51: add r9, rdi
    r9 = t309;

    // 0x180901c54: mov rax, rdi
    rax = v9940;

    // 0x180901c5b: add rsi, r9
    rsi = v10133;

    // 0x180901c66: mov rsi, qword ptr [rbp - 0x210]
    rsi = v3042;

    // 0x180901c6d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3641;

    // 0x180901c74: sub rdx, rsi
    rdx = t310;

    // 0x180901c7b: add rdx, rsi
    rdx = v10166;

    // 0x180901c86: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3055;

    // 0x180901c8d: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3711;

    // 0x180901c9b: add rdx, rsi
    rdx = v10201;

    // 0x180901ca6: imul rcx, qword ptr [rbp - 0x1f0]
    rcx = t311;

    // 0x180901cae: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v3680;

    // 0x180901cb5: sub rdx, rcx
    rdx = t312;

    // 0x180901cb8: add rcx, qword ptr [rbp - 0x128]
    rcx = t313;

    // 0x180901cc9: add rsi, rcx
    rsi = t314;

    // 0x180901cd0: add rsi, rdx
    rsi = v10260;

    // 0x180901cdd: mov r9, qword ptr [rbp - 0x218]
    r9 = v3081;

    // 0x180901ce4: sub rcx, r9
    rcx = v10282;

    // 0x180901cec: mov r8, qword ptr [rbp - 0x220]
    r8 = v3068;

    // 0x180901cf3: sbb rdi, r8
    rdi = v10294;

    // 0x180901cfe: add rcx, r9
    rcx = v10284;

    // 0x180901d1c: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3094;

    // 0x180901d23: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4099;

    // 0x180901d2a: sub rdx, rcx
    rdx = t315;

    // 0x180901d31: add rdx, rcx
    rdx = v10363;

    // 0x180901d3e: mov r8, qword ptr [rbp - 0x230]
    r8 = v3120;

    // 0x180901d45: sub rcx, r8
    rcx = v10389;

    // 0x180901d4d: mov rdi, qword ptr [rbp - 0x238]
    rdi = v3107;

    // 0x180901d54: sbb rsi, rdi
    rsi = v10401;

    // 0x180901d67: add rcx, r8
    rcx = v10391;

    // 0x180901d87: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2844;

    // 0x180901da7: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3133;

    // 0x180901dc0: add rcx, r8
    rcx = v10494;

    // 0x180901dc3: imul rcx, qword ptr [rbp - 0x38]
    rcx = v10496;

    // 0x180901dcb: add rsi, r15
    rsi = v10492;

    // 0x180901dd5: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6252;

    // 0x180901ddc: and rdx, 0xffffffffffffff00
    rdx = t316;

    // 0x180901de6: sub r8, r11
    r8 = v10545;

    // 0x180901de9: add rdx, r8
    rdx = v10538;

    // 0x180901dec: movzx r9d, byte ptr [rbp - 0xb0]
    r9 = t317;

    // 0x180901df4: add rdx, r9
    rdx = t318;

    // 0x180901df7: mov r9, rdx
    r9 = v10573;

    // 0x180901e0b: add rdx, r8
    rdx = v10553;

    // 0x180901e11: sub rsi, r11
    rsi = v10524;

    // 0x180901e14: add rcx, r11
    rcx = v10604;

    // 0x180901e17: mov rdi, r9
    rdi = v10581;

    // 0x180901e1f: sub rdx, rdi
    rdx = v10596;

    // 0x180901e22: sub rsi, rdi
    rsi = v10612;

    // 0x180901e25: add rcx, rdi
    rcx = v10620;

    // 0x180901e2c: sub rsi, rdx
    rsi = v10642;

    // 0x180901e2f: add rcx, rdx
    rcx = v10650;

    // 0x180901e43: add rdx, rsi
    rdx = v10688;

    // 0x180901e4e: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3654;

    // 0x180901e55: sub rcx, rax
    rcx = t319;

    // 0x180901e5c: add rcx, rax
    rcx = v10141;

    // 0x180901e67: mov rax, qword ptr [rbp - 0x240]
    rax = v3172;

    // 0x180901e7f: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3159;

    // 0x180901ea5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3549;

    // 0x180901eaf: mov r8, qword ptr [rbp - 0x98]
    r8 = v8224;

    // 0x180901eb9: mov eax, dword ptr [rbp - 0xec]
    rax = t320;

    // 0x180901ebf: and al, byte ptr [rbp - 4]
    rax = t321;

    // 0x180901ec2: and al, byte ptr [rbp - 5]
    rax = t322;

    // 0x180901ec5: movzx edx, al
    rdx = t323;

    // 0x180901eca: mov r15, qword ptr [rbp - 0x48]
    r15 = v7933;

    // 0x180901ece: or r10, r15
    r10 = v10841;

    // 0x180901ed1: mov r11, qword ptr [rbp - 0x20]
    r11 = v7807;

    // 0x180901ed5: or r10, r11
    r10 = v10850;

    // 0x180901ed8: or r10, rdx
    r10 = v10834;

    // 0x180901edb: or r10, r8
    r10 = v10806;

    // 0x180901ee2: mov rax, r10
    rax = v10866;

    // 0x180901ee8: add rdx, rsi
    rdx = v10873;

    // 0x180901eeb: add rax, qword ptr [rbp - 0x1a0]
    rax = v5524;

    // 0x180901f03: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4542;

    // 0x180901f0a: mov rdi, r9
    rdi = v10910;

    // 0x180901f0d: xor rdi, rsi
    rdi = t324;

    // 0x180901f10: imul rdi, rsi
    rdi = t325;

    // 0x180901f14: mov rcx, rdi
    rcx = v10921;

    // 0x180901f17: shr rcx, 0x3c
    rcx = t326;

    // 0x180901f1b: mov r8, rdi
    r8 = v10921;

    // 0x180901f1e: shr r8, 0x20
    r8 = t327;

    // 0x180901f22: shr r8, cl
    r8 = t328;

    // 0x180901f35: xor edi, r8d
    rdi = t329;

    // 0x180901f38: imul esi, edi
    rsi = t330;

    // 0x180901f45: mov rdi, r9
    rdi = v10910;

    // 0x180901f48: xor rdi, rax
    rdi = t331;

    // 0x180901f4b: imul rdi, rax
    rdi = t332;

    // 0x180901f4f: mov rcx, rdi
    rcx = v10996;

    // 0x180901f52: shr rcx, 0x3c
    rcx = t333;

    // 0x180901f56: mov rdx, rdi
    rdx = v10996;

    // 0x180901f59: shr rdx, 0x20
    rdx = t334;

    // 0x180901f5d: shr rdx, cl
    rdx = t335;

    // 0x180901f60: xor edi, edx
    rdi = t336;

    // 0x180901f62: imul eax, edi
    rax = t337;

    // 0x180901f65: xor eax, esi
    rax = t338;

    // 0x180901f67: mov ecx, eax
    rcx = t338;

    // 0x180901f69: xor eax, 0x14bb5e1a
    rax = t339;

    // 0x180901f6e: add eax, 0xf7d00062
    rax = t340;

    // 0x180901f73: imul eax, dword ptr [rbp - 0x118]
    rax = t341;

    // 0x180901f7a: xor ecx, 0x1f91bb20
    rcx = t342;

    // 0x180901f80: add eax, ecx
    rax = t343;

    // 0x180901f82: add eax, 0x302402a1
    rax = t344;

    // 0x180901f87: or rbx, r14
    rbx = v10100;

    // 0x180901f8a: or rbx, r13
    rbx = v11096;

    // 0x180901f8d: mov rcx, qword ptr [rbp - 0x250]
    rcx = v3185;

    // 0x180901f94: sub rcx, rax
    rcx = t345;

    // 0x180901f97: imul rcx, rbx
    rcx = t346;

    // 0x180901f9b: add rcx, rax
    rcx = t347;

    // 0x180901fb7: mov r8, qword ptr [rbp - 0x38]
    r8 = v5616;

    // 0x180901fbb: imul rcx, r8
    rcx = v11145;

    // 0x180901fd0: add rax, rcx
    rax = v11155;

    // 0x180901fd3: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8392;

    // 0x180901fee: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6505;

    // 0x180901ff5: sub rdi, rax
    rdi = t348;

    // 0x180901ff8: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2792;

    // 0x180901fff: sub rdi, rcx
    rdi = v11207;

    // 0x180902002: sub rdi, rsi
    rdi = t349;

    // 0x18090200f: add rdx, rdi
    rdx = t350;

    // 0x180902015: add rax, rcx
    rax = v11243;

    // 0x180902029: add rcx, rdx
    rcx = v11261;

    // 0x180902061: add rax, qword ptr [rbp - 0x88]
    rax = t351;

    // 0x18090206d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2831;

    // 0x180902081: add rcx, rax
    rcx = v11348;

    // 0x180902096: imul rax, r8
    rax = v11375;

    // 0x1809020a4: imul rdx, r8
    rdx = v11381;

    // 0x1809020b9: sub rdx, rcx
    rdx = v11383;

    // 0x1809020cd: sub rdx, rsi
    rdx = v11401;

    // 0x1809020d0: mov r9, rsi
    r9 = v11419;

    // 0x1809020e5: sub rdx, rsi
    rdx = v11423;

    // 0x1809020f9: sub rdx, rdi
    rdx = v11447;

    // 0x180902110: add rax, rcx
    rax = v11491;

    // 0x180902113: add rax, r9
    rax = v11499;

    // 0x180902116: add rax, rsi
    rax = v11507;

    // 0x180902119: add rax, rdi
    rax = v11515;

    // 0x18090211c: add rax, r8
    rax = v11523;

    // 0x180902137: pop rbp
    rbp = v2057;

    // 0x18058744e: mov rbp, rsp
    rbp = v11570;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v11273;

    // 0x180587484: mov rsi, rcx
    rsi = v11622;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v10182;

    // 0x1805874d4: add rcx, rsi
    rcx = t352;

    // 0x1805874d7: sub rcx, r10
    rcx = t353;

    // 0x1805874da: sub rcx, rdx
    rcx = v11711;

    // 0x1805874e1: mov r14, r8
    r14 = v11688;

    // 0x1805874e7: add r10, rdx
    r10 = v11733;

    // 0x1805874ea: add r10, rcx
    r10 = v11741;

    // 0x180587521: mov rdi, r9
    rdi = v11592;

    // 0x18058752b: mov rcx, rdi
    rcx = v11819;

    // 0x180587532: mov rdx, rdi
    rdx = v11819;

    // 0x180587546: mov r10, r9
    r10 = v11592;

    // 0x180587549: mov r11, r9
    r11 = v11592;

    // 0x180587553: mov rcx, r10
    rcx = v11861;

    // 0x18058755a: mov r13, r10
    r13 = v11861;

    // 0x180587598: mov rsi, r9
    rsi = v11592;

    // 0x1805875a2: mov rcx, rsi
    rcx = v11957;

    // 0x1805875a9: mov rdi, rsi
    rdi = v11957;

    // 0x1805875dc: mov rsi, r11
    rsi = v11852;

    // 0x1805875e6: mov rcx, rsi
    rcx = v12031;

    // 0x1805875ed: mov rdi, rsi
    rdi = v12031;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v10692;

    // 0x180587628: mov rdi, rbx
    rdi = v12088;

    // 0x18058762b: xor rdi, rdx
    rdi = v12096;

    // 0x180587632: mov rcx, rdi
    rcx = v12107;

    // 0x180587639: mov rsi, rdi
    rsi = v12107;

    // 0x180587654: mov rdi, rbx
    rdi = v12088;

    // 0x180587657: xor rdi, rdx
    rdi = v12147;

    // 0x18058765e: mov rcx, rdi
    rcx = v12158;

    // 0x180587665: mov r11, rdi
    r11 = v12158;

    // 0x1805876b7: mov rdi, rbx
    rdi = v12088;

    // 0x1805876ba: xor rdi, rsi
    rdi = v12277;

    // 0x1805876c1: mov rcx, rdi
    rcx = v12288;

    // 0x1805876c8: mov r8, rdi
    r8 = v12288;

    // 0x1805876f3: mov r9, rsi
    r9 = v12363;

    // 0x180587707: mov rdi, rbx
    rdi = v12088;

    // 0x18058770a: xor rdi, rsi
    rdi = v12378;

    // 0x180587711: mov rcx, rdi
    rcx = v12389;

    // 0x180587718: mov r8, rdi
    r8 = v12389;

    // 0x180587772: or rax, rcx
    rax = v12524;

    // 0x18058777c: or rsi, r10
    rsi = v12517;

    // 0x180587786: or rax, rsi
    rax = v12555;

    // 0x180587793: imul rcx, rax
    rcx = v12580;

    // 0x1805877a4: mov r11, rax
    r11 = v12588;

    // 0x1805877c2: mov rsi, rax
    rsi = v12607;

    // 0x1805877c5: mov r10, rax
    r10 = v12607;

    // 0x1805877c8: xor rsi, rdx
    rsi = v12611;

    // 0x1805877cf: mov rcx, rsi
    rcx = v12624;

    // 0x1805877d6: mov rax, rsi
    rax = v12624;

    // 0x1805877dd: shr rax, cl
    rax = v12639;

    // 0x1805877ea: mov r8, r10
    r8 = v12615;

    // 0x1805877ed: xor r8, rdi
    r8 = v12653;

    // 0x1805877f4: mov rcx, r8
    rcx = v12664;

    // 0x1805877fb: mov r9, r8
    r9 = v12664;

    // 0x180587802: shr r9, cl
    r9 = v12679;

    // 0x18058781d: mov rsi, r10
    rsi = v12615;

    // 0x180587820: xor rsi, rdx
    rsi = v12715;

    // 0x180587827: mov rcx, rsi
    rcx = v12726;

    // 0x18058782e: mov rdi, rsi
    rdi = v12726;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = v9989;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v9725;

    // 0x180587872: add rdx, rcx
    rdx = t354;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t355;

    // 0x18058788b: mov rcx, r9
    rcx = v12711;

    // 0x1805878ce: mov rdi, r10
    rdi = v12615;

    // 0x1805878d1: xor rdi, rsi
    rdi = v12914;

    // 0x1805878d8: mov rcx, rdi
    rcx = v12936;

    // 0x1805878df: mov r8, rdi
    r8 = v12936;

    // 0x180587900: sete r11b
    r11 = t356;

    // 0x180587912: mov rdi, r10
    rdi = v12615;

    // 0x180587915: xor rdi, rsi
    rdi = v12999;

    // 0x18058791c: mov rcx, rdi
    rcx = v13010;

    // 0x180587923: mov r8, rdi
    r8 = v13010;

    // 0x180587937: mov esi, r11d
    rsi = t357;

    // 0x18058793a: and sil, dl
    rsi = t358;

    // 0x18058795e: mov r8, rbx
    r8 = v12088;

    // 0x180587961: xor r8, rdi
    r8 = v13095;

    // 0x180587968: mov rcx, r8
    rcx = v13106;

    // 0x18058796f: mov rax, r8
    rax = v13106;

    // 0x18058798a: mov r8, rbx
    r8 = v12088;

    // 0x18058798d: xor r8, rdi
    r8 = v13146;

    // 0x180587994: mov rcx, r8
    rcx = v13157;

    // 0x18058799b: mov r11, r8
    r11 = v13157;

    // 0x1805879dd: mov rdi, rbx
    rdi = v12088;

    // 0x1805879e0: xor rdi, rsi
    rdi = v13244;

    // 0x1805879e7: mov rcx, rdi
    rcx = v13255;

    // 0x1805879ee: mov r8, rdi
    r8 = v13255;

    // 0x180587a21: mov rdi, rbx
    rdi = v12088;

    // 0x180587a24: xor rdi, rsi
    rdi = v13318;

    // 0x180587a2b: mov rcx, rdi
    rcx = v13329;

    // 0x180587a32: mov r8, rdi
    r8 = v13329;

    // 0x180587a6d: mov r8, r11
    r8 = v13401;

    // 0x180587a70: xor r8, rdi
    r8 = v13403;

    // 0x180587a77: mov rcx, r8
    rcx = v13414;

    // 0x180587a7e: mov rax, r8
    rax = v13414;

    // 0x180587a99: mov r8, r11
    r8 = v13401;

    // 0x180587a9c: xor r8, rdi
    r8 = v13454;

    // 0x180587aa3: mov rcx, r8
    rcx = v13465;

    // 0x180587aaa: mov r15, r8
    r15 = v13465;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11622;

    // 0x180587ad6: sub r14, r9
    r14 = v13534;

    // 0x180587aff: mov rdi, r11
    rdi = v13401;

    // 0x180587b02: xor rdi, rsi
    rdi = v13571;

    // 0x180587b09: mov rcx, rdi
    rcx = v13582;

    // 0x180587b10: mov r8, rdi
    r8 = v13582;

    // 0x180587b44: mov rdi, r11
    rdi = v13401;

    // 0x180587b47: xor rdi, r8
    rdi = v13655;

    // 0x180587b4e: mov rcx, rdi
    rcx = v13666;

    // 0x180587b55: mov r10, r12
    r10 = v9963;

    // 0x180587b58: mov r12, rdi
    r12 = v13666;

    // 0x180587b97: xor r11, rsi
    r11 = v13759;

    // 0x180587b9e: mov rcx, r11
    rcx = v13768;

    // 0x180587ba5: mov rdi, r11
    rdi = v13768;

    // 0x180587bac: shr rdi, cl
    rdi = v13783;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v9961;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v9895;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v10725;

    // 0x180587bd9: mov rcx, qword ptr [r10 + 0x188]
    rcx = v10900;

    // 0x180587be7: mov rcx, qword ptr [r10 + 0x180]
    rcx = v10892;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11749;

    // 0x180587c1f: add r14, r9
    r14 = v13217;

    // 0x180587c22: mov rax, rdi
    rax = v13901;

    // 0x180587c25: sub rax, r14
    rax = v13927;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v11592;

    // 0x180587c59: mov rcx, r8
    rcx = v13982;

    // 0x180587c60: mov rax, r8
    rax = v13982;

    // 0x180587c6a: add rdi, r14
    rdi = v13919;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11594;

    // 0x180587c8f: sub r10, rdi
    r10 = v14059;

    // 0x180587c96: sub rax, rdi
    rax = v14030;

    // 0x180587c99: sub rax, r10
    rax = v14073;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13516;

    // 0x180587ca0: mov r13, rdx
    r13 = v14089;

    // 0x180587cb1: mov r15, r13
    r15 = v14093;

    // 0x180587cc6: mov r8, rbx
    r8 = v12088;

    // 0x180587cde: xor rbx, rsi
    rbx = v14128;

    // 0x180587ce5: mov rcx, rbx
    rcx = v14137;

    // 0x180587cec: mov r14, rbx
    r14 = v14137;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v12216;

    // 0x180587d21: add rax, rdi
    rax = v14011;

    // 0x180587d24: mov rsi, r14
    rsi = v14187;

    // 0x180587d27: sub rsi, rdi
    rsi = v14221;

    // 0x180587d2a: sub rsi, r10
    rsi = v14223;

    // 0x180587d2d: sub rsi, rcx
    rsi = v14231;

    // 0x180587d3a: sub rcx, rax
    rcx = v14247;

    // 0x180587d3d: add rax, r12
    rax = v13808;

    // 0x180587d45: add rax, rcx
    rax = v14257;

    // 0x180587d48: sub rsi, rcx
    rsi = v14239;

    // 0x180587d5d: add rdi, rax
    rdi = v14269;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13679;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v12766;

    // 0x180587d76: mov rdi, rcx
    rdi = v14318;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v12813;

    // 0x180587d80: imul rax, qword ptr [rbp - 0xf8]
    rax = v14346;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v12832;

    // 0x180587d8f: sub rsi, rax
    rsi = t359;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = t360;

    // 0x180587d99: mov rcx, rax
    rcx = v14362;

    // 0x180587da6: add rax, rcx
    rax = t361;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v12537;

    // 0x180587db4: add rax, rsi
    rax = v14374;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13821;

    // 0x180587dd0: imul rdi, rcx
    rdi = t362;

    // 0x180587dd4: mov rax, rbx
    rax = v14205;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v14046;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13949;

    // 0x180587ddf: mov rbx, rsi
    rbx = v14426;

    // 0x180587de2: or rbx, rdx
    rbx = v14089;

    // 0x180587de5: mov r10, rbx
    r10 = v14430;

    // 0x180587de8: or r10, rax
    r10 = v14419;

    // 0x180587e02: add rdx, rdi
    rdx = v14413;

    // 0x180587e05: imul rcx, r12
    rcx = t363;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t364;

    // 0x180587e1e: add r10, rcx
    r10 = v14470;

    // 0x180587e25: add r10, rdx
    r10 = v14458;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v13679;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = v12615;

    // 0x180587e49: add r9, r13
    r9 = v14527;

    // 0x180587e50: add r15, r9
    r15 = v14539;

    // 0x180587e53: sub r13, r9
    r13 = v14527;

    // 0x180587e56: add r8, r13
    r8 = v14551;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13877;

    // 0x180587e60: add r11, rdx
    r11 = v14567;

    // 0x180587e63: add r11, r13
    r11 = v14551;

    // 0x180587e6a: add r15, r8
    r15 = v14585;

    // 0x180587e6d: sub r11, r8
    r11 = v14577;

    // 0x180587e74: add r11, r15
    r11 = v14589;

    // 0x180587e7f: or rax, r14
    rax = v14382;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v13199;

    // 0x180587e89: or rax, r14
    rax = v14635;

    // 0x180587e8c: or rax, rbx
    rax = v14430;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13834;

    // 0x180587e96: sub rcx, rdx
    rcx = v14651;

    // 0x180587e9d: add rax, rdx
    rax = v14567;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v13860;

    // 0x180587eb9: mov rax, r12
    rax = v14686;

    // 0x180587ebf: mov rcx, rax
    rcx = v14690;

    // 0x180587ecc: mov rax, r12
    rax = v14686;

    // 0x180587ed3: add rdx, rax
    rdx = v14701;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v13847;

    // 0x180587ee1: add r11, rdx
    r11 = v14705;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v11622;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11594;

    // 0x180587f32: mov rsi, rax
    rsi = v14849;

    // 0x180587f3c: mov r10, rax
    r10 = v14862;

    // 0x180587f3f: mov rdi, rdx
    rdi = v14863;

    // 0x180587f42: add rdi, rsi
    rdi = v14858;

    // 0x180587f4f: mov rsi, rdi
    rsi = v14871;

    // 0x180587f59: mov r9, rax
    r9 = v14887;

    // 0x180587f5c: mov r8, rdx
    r8 = v14888;

    // 0x180587f6d: add r8, rax
    r8 = v14898;

    // 0x180587f70: add r8, rsi
    r8 = v14883;

    // 0x180587f73: add r9, rcx
    r9 = v14695;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v11731;

    // 0x180587f86: mov rcx, rbx
    rcx = v14819;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v12363;

    // 0x180587fb3: mov rax, r12
    rax = v14686;

    // 0x180587fb9: mov rcx, rax
    rcx = v14989;

    // 0x180587fbc: add rdx, rsi
    rdx = v14981;

    // 0x180587fbf: mov rax, r15
    rax = v14713;

    // 0x180587fc6: add rax, rdx
    rax = v14996;

    // 0x180587fc9: mov rsi, rax
    rsi = v15010;

    // 0x180587fde: mov rax, r10
    rax = v14867;

    // 0x180587fe4: add rdx, r13
    rdx = v15026;

    // 0x180587fe7: add rdx, rdi
    rdx = v15022;

    // 0x180587fea: add rax, rcx
    rax = v14994;

    // 0x180587ff8: add rax, r9
    rax = v14918;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v13679;

    // 0x180588023: mov r8, r14
    r8 = v14635;

    // 0x180588034: sub rcx, rax
    rcx = v15133;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13516;

    // 0x18058803f: add rcx, rax
    rcx = v15129;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v13808;

    // 0x180588049: lea rdx, [rcx + r14]
    rdx = v15157;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v13949;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v11592;

    // 0x180588082: add r8, r9
    r8 = v15189;

    // 0x180588085: sub r9, rcx
    r9 = v15189;

    // 0x180588088: sub r9, rax
    r9 = v15199;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v14187;

    // 0x18058809f: sub r11, rcx
    r11 = v15225;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v14046;

    // 0x1805880aa: sub r11, rax
    r11 = v15227;

    // 0x1805880ad: sub r11, r10
    r11 = v15241;

    // 0x1805880bd: add rax, rdx
    rax = v15159;

    // 0x1805880c0: add rax, r10
    rax = v15267;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v12497;

    // 0x1805880d8: add rdx, rcx
    rdx = v15285;

    // 0x180588109: add rax, rdi
    rax = v15347;

    // 0x180588110: sub rdi, rax
    rdi = v15179;

    // 0x18058811d: add rcx, rdi
    rcx = v15369;

    // 0x180588124: sub rdi, rcx
    rdi = v15361;

    // 0x180588131: add rdx, rdi
    rdx = v15391;

    // 0x180588138: sub rdi, rdx
    rdi = v15383;

    // 0x180588145: add r9, rdi
    r9 = v15413;

    // 0x18058814d: sub rdi, r9
    rdi = v15405;

    // 0x18058815a: add r10, rdi
    r10 = v15435;

    // 0x180588162: sub rdi, r10
    rdi = v15427;

    // 0x180588165: add rdi, rsi
    rdi = v15183;

    // 0x18058816c: add r8, rax
    r8 = v15191;

    // 0x18058816f: add r8, rcx
    r8 = v15469;

    // 0x180588172: add r8, rdx
    r8 = v15477;

    // 0x180588175: add r8, r9
    r8 = v15485;

    // 0x180588178: add r8, r10
    r8 = v15493;

    // 0x18058817b: add r8, rdi
    r8 = v15501;

    // 0x180588196: pop rbp
    rbp = v11565;

    // 0x18058744e: mov rbp, rsp
    rbp = v15548;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v15299;

    // 0x180587484: mov rsi, rcx
    rsi = v15600;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805874ad: imul rdx, rsi
    rdx = v15637;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v10182;

    // 0x1805874d4: add rcx, rsi
    rcx = t365;

    // 0x1805874d7: sub rcx, r10
    rcx = t366;

    // 0x1805874da: sub rcx, rdx
    rcx = t367;

    // 0x1805874dd: imul rcx, r8
    rcx = v15697;

    // 0x1805874e1: mov r14, r8
    r14 = v15666;

    // 0x1805874ea: add r10, rcx
    r10 = t368;

    // 0x180587521: mov rdi, r9
    rdi = v15570;

    // 0x18058752b: mov rcx, rdi
    rcx = v15797;

    // 0x180587532: mov rdx, rdi
    rdx = v15797;

    // 0x180587546: mov r10, r9
    r10 = v15570;

    // 0x180587549: mov r11, r9
    r11 = v15570;

    // 0x180587553: mov rcx, r10
    rcx = v15839;

    // 0x18058755a: mov r13, r10
    r13 = v15839;

    // 0x180587598: mov rsi, r9
    rsi = v15570;

    // 0x1805875a2: mov rcx, rsi
    rcx = v15935;

    // 0x1805875a9: mov rdi, rsi
    rdi = v15935;

    // 0x1805875dc: mov rsi, r11
    rsi = v15830;

    // 0x1805875e6: mov rcx, rsi
    rcx = v16009;

    // 0x1805875ed: mov rdi, rsi
    rdi = v16009;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v14609;

    // 0x180587628: mov rdi, rbx
    rdi = v16066;

    // 0x18058762b: xor rdi, rdx
    rdi = v16074;

    // 0x180587632: mov rcx, rdi
    rcx = v16085;

    // 0x180587639: mov rsi, rdi
    rsi = v16085;

    // 0x180587654: mov rdi, rbx
    rdi = v16066;

    // 0x180587657: xor rdi, rdx
    rdi = v16125;

    // 0x18058765e: mov rcx, rdi
    rcx = v16136;

    // 0x180587665: mov r11, rdi
    r11 = v16136;

    // 0x1805876b7: mov rdi, rbx
    rdi = v16066;

    // 0x1805876ba: xor rdi, rsi
    rdi = v16255;

    // 0x1805876c1: mov rcx, rdi
    rcx = v16266;

    // 0x1805876c8: mov r8, rdi
    r8 = v16266;

    // 0x1805876f3: mov r9, rsi
    r9 = v16341;

    // 0x180587707: mov rdi, rbx
    rdi = v16066;

    // 0x18058770a: xor rdi, rsi
    rdi = v16356;

    // 0x180587711: mov rcx, rdi
    rcx = v16367;

    // 0x180587718: mov r8, rdi
    r8 = v16367;

    // 0x180587772: or rax, rcx
    rax = v16502;

    // 0x18058777c: or rsi, r10
    rsi = v16194;

    // 0x180587786: or rax, rsi
    rax = v16515;

    // 0x180587793: imul rcx, rax
    rcx = v16558;

    // 0x1805877a4: mov r11, rax
    r11 = v16566;

    // 0x1805877c2: mov rsi, rax
    rsi = v16585;

    // 0x1805877c5: mov r10, rax
    r10 = v16585;

    // 0x1805877c8: xor rsi, rdx
    rsi = v16589;

    // 0x1805877cf: mov rcx, rsi
    rcx = v16602;

    // 0x1805877d6: mov rax, rsi
    rax = v16602;

    // 0x1805877dd: shr rax, cl
    rax = v16617;

    // 0x1805877ea: mov r8, r10
    r8 = v16593;

    // 0x1805877ed: xor r8, rdi
    r8 = v16631;

    // 0x1805877f4: mov rcx, r8
    rcx = v16642;

    // 0x1805877fb: mov r9, r8
    r9 = v16642;

    // 0x180587802: shr r9, cl
    r9 = v16657;

    // 0x18058781d: mov rsi, r10
    rsi = v16593;

    // 0x180587820: xor rsi, rdx
    rsi = v16693;

    // 0x180587827: mov rcx, rsi
    rcx = v16704;

    // 0x18058782e: mov rdi, rsi
    rdi = v16704;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = v14331;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v14388;

    // 0x180587872: add rdx, rcx
    rdx = t369;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t370;

    // 0x18058788b: mov rcx, r9
    rcx = v16689;

    // 0x1805878ce: mov rdi, r10
    rdi = v16593;

    // 0x1805878d1: xor rdi, rsi
    rdi = v16892;

    // 0x1805878d8: mov rcx, rdi
    rcx = v16914;

    // 0x1805878df: mov r8, rdi
    r8 = v16914;

    // 0x180587900: sete r11b
    r11 = t371;

    // 0x180587912: mov rdi, r10
    rdi = v16593;

    // 0x180587915: xor rdi, rsi
    rdi = v16977;

    // 0x18058791c: mov rcx, rdi
    rcx = v16988;

    // 0x180587923: mov r8, rdi
    r8 = v16988;

    // 0x180587937: mov esi, r11d
    rsi = t372;

    // 0x18058793a: and sil, dl
    rsi = t373;

    // 0x18058795e: mov r8, rbx
    r8 = v16066;

    // 0x180587961: xor r8, rdi
    r8 = v17073;

    // 0x180587968: mov rcx, r8
    rcx = v17084;

    // 0x18058796f: mov rax, r8
    rax = v17084;

    // 0x18058798a: mov r8, rbx
    r8 = v16066;

    // 0x18058798d: xor r8, rdi
    r8 = v17124;

    // 0x180587994: mov rcx, r8
    rcx = v17135;

    // 0x18058799b: mov r11, r8
    r11 = v17135;

    // 0x1805879dd: mov rdi, rbx
    rdi = v16066;

    // 0x1805879e0: xor rdi, rsi
    rdi = v17222;

    // 0x1805879e7: mov rcx, rdi
    rcx = v17233;

    // 0x1805879ee: mov r8, rdi
    r8 = v17233;

    // 0x180587a21: mov rdi, rbx
    rdi = v16066;

    // 0x180587a24: xor rdi, rsi
    rdi = v17296;

    // 0x180587a2b: mov rcx, rdi
    rcx = v17307;

    // 0x180587a32: mov r8, rdi
    r8 = v17307;

    // 0x180587a6d: mov r8, r11
    r8 = v17379;

    // 0x180587a70: xor r8, rdi
    r8 = v17381;

    // 0x180587a77: mov rcx, r8
    rcx = v17392;

    // 0x180587a7e: mov rax, r8
    rax = v17392;

    // 0x180587a99: mov r8, r11
    r8 = v17379;

    // 0x180587a9c: xor r8, rdi
    r8 = v17432;

    // 0x180587aa3: mov rcx, r8
    rcx = v17443;

    // 0x180587aaa: mov r15, r8
    r15 = v17443;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15600;

    // 0x180587ad6: sub r14, r9
    r14 = v17512;

    // 0x180587ad9: imul r14, rcx
    r14 = v17514;

    // 0x180587aff: mov rdi, r11
    rdi = v17379;

    // 0x180587b02: xor rdi, rsi
    rdi = v17549;

    // 0x180587b09: mov rcx, rdi
    rcx = v17560;

    // 0x180587b10: mov r8, rdi
    r8 = v17560;

    // 0x180587b44: mov rdi, r11
    rdi = v17379;

    // 0x180587b47: xor rdi, r8
    rdi = v17633;

    // 0x180587b4e: mov rcx, rdi
    rcx = v17644;

    // 0x180587b55: mov r10, r12
    r10 = v15093;

    // 0x180587b58: mov r12, rdi
    r12 = v17644;

    // 0x180587b97: xor r11, rsi
    r11 = v17737;

    // 0x180587b9e: mov rcx, r11
    rcx = v17746;

    // 0x180587ba5: mov rdi, r11
    rdi = v17746;

    // 0x180587bac: shr rdi, cl
    rdi = v17761;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v14299;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v14496;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v14665;

    // 0x180587bd9: mov rcx, qword ptr [r10 + 0x188]
    rcx = v15085;

    // 0x180587be7: mov rcx, qword ptr [r10 + 0x180]
    rcx = v15077;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15727;

    // 0x180587c1f: add r14, r9
    r14 = v17522;

    // 0x180587c22: mov rax, rdi
    rax = v17879;

    // 0x180587c40: imul rdi, rax
    rdi = v17917;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v15570;

    // 0x180587c59: mov rcx, r8
    rcx = v17960;

    // 0x180587c60: mov rax, r8
    rax = v17960;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15572;

    // 0x180587c92: imul r10, rcx
    r10 = v18039;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17494;

    // 0x180587ca0: mov r13, rdx
    r13 = v18067;

    // 0x180587cb1: mov r15, r13
    r15 = v18071;

    // 0x180587cc6: mov r8, rbx
    r8 = v16066;

    // 0x180587cde: xor rbx, rsi
    rbx = v18106;

    // 0x180587ce5: mov rcx, rbx
    rcx = v18115;

    // 0x180587cec: mov r14, rbx
    r14 = v18115;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v16194;

    // 0x180587d1d: lea rax, [r10 + rcx]
    rax = v18047;

    // 0x180587d24: mov rsi, r14
    rsi = v18165;

    // 0x180587d2d: sub rsi, rcx
    rsi = v18209;

    // 0x180587d40: imul rcx, qword ptr [rbp - 0x20]
    rcx = v18227;

    // 0x180587d5d: add rdi, rax
    rdi = v18247;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17657;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v16744;

    // 0x180587d76: mov rdi, rcx
    rdi = v18296;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v16791;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v16810;

    // 0x180587d8f: sub rsi, rax
    rsi = v18330;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = v16761;

    // 0x180587d99: mov rcx, rax
    rcx = v18340;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v16515;

    // 0x180587db0: imul rsi, r14
    rsi = v18332;

    // 0x180587db4: add rax, rsi
    rax = t374;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v17799;

    // 0x180587dd0: imul rdi, rcx
    rdi = t375;

    // 0x180587dd4: mov rax, rbx
    rax = v18183;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v18024;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17927;

    // 0x180587ddf: mov rbx, rsi
    rbx = v18404;

    // 0x180587de5: mov r10, rbx
    r10 = v18408;

    // 0x180587de8: or r10, rax
    r10 = v18415;

    // 0x180587deb: imul r10, rcx
    r10 = v18389;

    // 0x180587dfe: imul rdx, r10
    rdx = t376;

    // 0x180587e02: add rdx, rdi
    rdx = t377;

    // 0x180587e05: imul rcx, r12
    rcx = t378;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t379;

    // 0x180587e1a: imul r10, rdi
    r10 = t380;

    // 0x180587e1e: add r10, rcx
    r10 = t381;

    // 0x180587e21: imul r10, r14
    r10 = v18462;

    // 0x180587e25: add r10, rdx
    r10 = t382;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v17657;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = v16593;

    // 0x180587e49: add r9, r13
    r9 = v18505;

    // 0x180587e50: add r15, r9
    r15 = v18517;

    // 0x180587e53: sub r13, r9
    r13 = v18505;

    // 0x180587e56: add r8, r13
    r8 = v18529;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v17855;

    // 0x180587e60: add r11, rdx
    r11 = v18545;

    // 0x180587e63: add r11, r13
    r11 = v18529;

    // 0x180587e6a: add r15, r8
    r15 = v18563;

    // 0x180587e6d: sub r11, r8
    r11 = v18555;

    // 0x180587e74: add r11, r15
    r11 = v18567;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v17177;

    // 0x180587e89: or rax, r14
    rax = v18606;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v17812;

    // 0x180587e96: sub rcx, rdx
    rcx = v18629;

    // 0x180587e9d: add rax, rdx
    rax = v18545;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v17838;

    // 0x180587eb9: mov rax, r12
    rax = v18664;

    // 0x180587ebf: mov rcx, rax
    rcx = v18668;

    // 0x180587ecc: mov rax, r12
    rax = v18664;

    // 0x180587ed3: add rdx, rax
    rdx = v18679;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v17825;

    // 0x180587ee1: add r11, rdx
    r11 = v18683;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v15600;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v15572;

    // 0x180587f32: mov rsi, rax
    rsi = v18827;

    // 0x180587f3c: mov r10, rax
    r10 = v18840;

    // 0x180587f3f: mov rdi, rdx
    rdi = v18841;

    // 0x180587f42: add rdi, rsi
    rdi = v18836;

    // 0x180587f4f: mov rsi, rdi
    rsi = v18849;

    // 0x180587f59: mov r9, rax
    r9 = v18865;

    // 0x180587f5c: mov r8, rdx
    r8 = v18866;

    // 0x180587f6d: add r8, rax
    r8 = v18876;

    // 0x180587f70: add r8, rsi
    r8 = v18861;

    // 0x180587f73: add r9, rcx
    r9 = v18673;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v15709;

    // 0x180587f86: mov rcx, rbx
    rcx = v18797;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v16341;

    // 0x180587fb3: mov rax, r12
    rax = v18664;

    // 0x180587fb9: mov rcx, rax
    rcx = v18967;

    // 0x180587fbc: add rdx, rsi
    rdx = v18959;

    // 0x180587fbf: mov rax, r15
    rax = v18691;

    // 0x180587fc6: add rax, rdx
    rax = v18974;

    // 0x180587fc9: mov rsi, rax
    rsi = v18988;

    // 0x180587fde: mov rax, r10
    rax = v18845;

    // 0x180587fe4: add rdx, r13
    rdx = v19004;

    // 0x180587fe7: add rdx, rdi
    rdx = v19000;

    // 0x180587fea: add rax, rcx
    rax = v18972;

    // 0x180587ff8: add rax, r9
    rax = v18896;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v17657;

    // 0x180588023: mov r8, r14
    r8 = v18613;

    // 0x180588034: sub rcx, rax
    rcx = v19111;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v17494;

    // 0x18058803b: imul rcx, rbx
    rcx = v19113;

    // 0x18058803f: add rcx, rax
    rcx = v19123;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v17786;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v17927;

    // 0x18058805e: imul rax, r15
    rax = v19141;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v15570;

    // 0x180588082: add r8, r9
    r8 = v19167;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v18165;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v18024;

    // 0x1805880a6: imul r10, r9
    r10 = v19195;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v16475;

    // 0x1805880d8: add rdx, rcx
    rdx = v19263;

    // 0x180588109: add rax, rdi
    rax = v19325;

    // 0x18058810c: imul rax, rbx
    rax = v19327;

    // 0x180588120: imul rcx, r15
    rcx = v19349;

    // 0x180588134: imul rdx, r9
    rdx = v19371;

    // 0x18058814d: sub rdi, r9
    rdi = v19383;

    // 0x18058815d: imul r10, qword ptr [rbp - 0x20]
    r10 = v19415;

    // 0x180588175: add r8, r9
    r8 = v19463;

    // 0x18058817b: add r8, rdi
    r8 = v19479;

    // 0x180588196: pop rbp
    rbp = v15543;

    // 0x1803ce142: mov rsp, r12
    rsp = v19071;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9976;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18309;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18366;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18474;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9919;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10147;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10182;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10217;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10272;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10379;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18587;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v18643;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11124;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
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
    *(uint8_t*)0x7fff001fee7f = t390;
    *(uint8_t*)0x7fff001fee7e = t391;
    *(uint8_t*)0x7fff001fee7d = t392;
    *(uint8_t*)0x7fff001fee7c = t393;
    *(uint8_t*)0x7fff001fee7b = t394;
    *(uint8_t*)0x7fff001fee7a = t395;
    *(uint8_t*)0x7fff001fee79 = t396;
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
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t404;
    *(uint8_t*)0x7fff001feebe = t405;
    *(uint8_t*)0x7fff001feebd = t406;
    *(uint8_t*)0x7fff001feebc = t407;
    *(uint8_t*)0x7fff001feebb = t408;
    *(uint8_t*)0x7fff001feeba = t409;
    *(uint8_t*)0x7fff001feeb9 = t410;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t411;
    *(uint8_t*)0x7fff001feec6 = t412;
    *(uint8_t*)0x7fff001feec5 = t413;
    *(uint8_t*)0x7fff001feec4 = t414;
    *(uint8_t*)0x7fff001feec3 = t415;
    *(uint8_t*)0x7fff001feec2 = t416;
    *(uint8_t*)0x7fff001feec1 = t417;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t418;
    *(uint8_t*)0x7fff001feee6 = t419;
    *(uint8_t*)0x7fff001feee5 = t420;
    *(uint8_t*)0x7fff001feee4 = t421;
    *(uint8_t*)0x7fff001feee3 = t422;
    *(uint8_t*)0x7fff001feee2 = t423;
    *(uint8_t*)0x7fff001feee1 = t424;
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
    *(uint8_t*)0x7fff001feeff = t425;
    *(uint8_t*)0x7fff001feefe = t426;
    *(uint8_t*)0x7fff001feefd = t427;
    *(uint8_t*)0x7fff001feefc = t428;
    *(uint8_t*)0x7fff001feefb = t429;
    *(uint8_t*)0x7fff001feefa = t430;
    *(uint8_t*)0x7fff001feef9 = t431;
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
    *(uint8_t*)0x7fff001fef0f = t432;
    *(uint8_t*)0x7fff001fef0e = t433;
    *(uint8_t*)0x7fff001fef0d = t434;
    *(uint8_t*)0x7fff001fef0c = t435;
    *(uint8_t*)0x7fff001fef0b = t436;
    *(uint8_t*)0x7fff001fef0a = t437;
    *(uint8_t*)0x7fff001fef09 = t438;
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
    *(uint8_t*)0x7fff001fef37 = t439;
    *(uint8_t*)0x7fff001fef36 = t440;
    *(uint8_t*)0x7fff001fef35 = t441;
    *(uint8_t*)0x7fff001fef34 = t442;
    *(uint8_t*)0x7fff001fef33 = t443;
    *(uint8_t*)0x7fff001fef32 = t444;
    *(uint8_t*)0x7fff001fef31 = t445;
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
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t453;
    *(uint8_t*)0x7fff001fef7e = t454;
    *(uint8_t*)0x7fff001fef7d = t455;
    *(uint8_t*)0x7fff001fef7c = t456;
    *(uint8_t*)0x7fff001fef7b = t457;
    *(uint8_t*)0x7fff001fef7a = t458;
    *(uint8_t*)0x7fff001fef79 = t459;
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
    *(uint8_t*)0x7fff001fefbf = t460;
    *(uint8_t*)0x7fff001fefbe = t461;
    *(uint8_t*)0x7fff001fefbd = t462;
    *(uint8_t*)0x7fff001fefbc = t463;
    *(uint8_t*)0x7fff001fefbb = t464;
    *(uint8_t*)0x7fff001fefba = t465;
    *(uint8_t*)0x7fff001fefb9 = t466;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c85f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e8da8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e8db9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180900440: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18090044f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x7f;
    *(uint8_t*)0x7fff001fecfe = 0xd5;
    *(uint8_t*)0x7fff001fecfd = 0xc2;
    *(uint8_t*)0x7fff001fecfc = 0x93;
    *(uint8_t*)0x7fff001fecfb = 0xbe;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0xc6;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x18090045b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t467;
    *(uint8_t*)0x7fff001fec86 = t468;
    *(uint8_t*)0x7fff001fec85 = t469;
    *(uint8_t*)0x7fff001fec84 = t470;
    *(uint8_t*)0x7fff001fec83 = t471;
    *(uint8_t*)0x7fff001fec82 = t472;
    *(uint8_t*)0x7fff001fec81 = t473;
    *(uint64_t*)0x7fff001fec80 = v2805;

    // 0x180900467: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t474;
    *(uint8_t*)0x7fff001fedde = t475;
    *(uint8_t*)0x7fff001feddd = t476;
    *(uint8_t*)0x7fff001feddc = t477;
    *(uint8_t*)0x7fff001feddb = t478;
    *(uint8_t*)0x7fff001fedda = t479;
    *(uint8_t*)0x7fff001fedd9 = t480;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180900470: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x18090047c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x180900494: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x61320af1da476f6c;

    // 0x1809004e1: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v2934;

    // 0x1809004f1: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2951;

    // 0x1809004fd: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2964;

    // 0x180900509: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2977;

    // 0x180900515: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t481;
    *(uint8_t*)0x7fff001fed26 = t482;
    *(uint8_t*)0x7fff001fed25 = t483;
    *(uint8_t*)0x7fff001fed24 = t484;
    *(uint8_t*)0x7fff001fed23 = t485;
    *(uint8_t*)0x7fff001fed22 = t486;
    *(uint8_t*)0x7fff001fed21 = t487;
    *(uint64_t*)0x7fff001fed20 = v2990;

    // 0x180900524: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t488;
    *(uint8_t*)0x7fff001fed16 = t489;
    *(uint8_t*)0x7fff001fed15 = t490;
    *(uint8_t*)0x7fff001fed14 = t491;
    *(uint8_t*)0x7fff001fed13 = t492;
    *(uint8_t*)0x7fff001fed12 = t493;
    *(uint8_t*)0x7fff001fed11 = t494;
    *(uint64_t*)0x7fff001fed10 = v3003;

    // 0x180900533: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t495;
    *(uint8_t*)0x7fff001fed2e = t496;
    *(uint8_t*)0x7fff001fed2d = t497;
    *(uint8_t*)0x7fff001fed2c = t498;
    *(uint8_t*)0x7fff001fed2b = t499;
    *(uint8_t*)0x7fff001fed2a = t500;
    *(uint8_t*)0x7fff001fed29 = t501;
    *(uint64_t*)0x7fff001fed28 = v3016;

    // 0x180900542: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t502;
    *(uint8_t*)0x7fff001fec36 = t503;
    *(uint8_t*)0x7fff001fec35 = t504;
    *(uint8_t*)0x7fff001fec34 = t505;
    *(uint8_t*)0x7fff001fec33 = t506;
    *(uint8_t*)0x7fff001fec32 = t507;
    *(uint8_t*)0x7fff001fec31 = t508;
    *(uint64_t*)0x7fff001fec30 = v3029;

    // 0x180900551: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t509;
    *(uint8_t*)0x7fff001fec26 = t510;
    *(uint8_t*)0x7fff001fec25 = t511;
    *(uint8_t*)0x7fff001fec24 = t512;
    *(uint8_t*)0x7fff001fec23 = t513;
    *(uint8_t*)0x7fff001fec22 = t514;
    *(uint8_t*)0x7fff001fec21 = t515;
    *(uint64_t*)0x7fff001fec20 = v3042;

    // 0x180900560: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3055;

    // 0x18090056f: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3068;

    // 0x18090057e: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3081;

    // 0x18090058d: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t516;
    *(uint8_t*)0x7fff001fec0e = t517;
    *(uint8_t*)0x7fff001fec0d = t518;
    *(uint8_t*)0x7fff001fec0c = t519;
    *(uint8_t*)0x7fff001fec0b = t520;
    *(uint8_t*)0x7fff001fec0a = t521;
    *(uint8_t*)0x7fff001fec09 = t522;
    *(uint64_t*)0x7fff001fec08 = v3094;

    // 0x18090059c: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3107;

    // 0x1809005ab: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3120;

    // 0x1809005ba: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3133;

    // 0x1809005c9: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t523;
    *(uint8_t*)0x7fff001fec3e = t524;
    *(uint8_t*)0x7fff001fec3d = t525;
    *(uint8_t*)0x7fff001fec3c = t526;
    *(uint8_t*)0x7fff001fec3b = t527;
    *(uint8_t*)0x7fff001fec3a = t528;
    *(uint8_t*)0x7fff001fec39 = t529;
    *(uint64_t*)0x7fff001fec38 = v3146;

    // 0x1809005d8: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3159;

    // 0x1809005e7: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3172;

    // 0x1809005f6: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3185;

    // 0x180900605: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001fece7 = 0x32;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0x20;
    *(uint8_t*)0x7fff001fece4 = 0x6a;
    *(uint64_t*)0x7fff001fece0 = v2926;

    // 0x180900726: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x68;
    *(uint8_t*)0x7fff001fed0e = 0x1f;
    *(uint8_t*)0x7fff001fed0d = 0x2b;
    *(uint8_t*)0x7fff001fed0c = 0x3c;
    *(uint8_t*)0x7fff001fed0b = 0x8c;
    *(uint8_t*)0x7fff001fed0a = 0xe1;
    *(uint8_t*)0x7fff001fed09 = 0x6c;
    *(uint64_t*)0x7fff001fed08 = v3453;

    // 0x18090073d: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = t530;
    *(uint8_t*)0x7fff001fec46 = t531;
    *(uint8_t*)0x7fff001fec45 = t532;
    *(uint8_t*)0x7fff001fec44 = t533;
    *(uint8_t*)0x7fff001fec43 = t534;
    *(uint8_t*)0x7fff001fec42 = t535;
    *(uint8_t*)0x7fff001fec41 = t536;
    *(uint64_t*)0x7fff001fec40 = v3481;

    // 0x180900761: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe4b195a811d4f02f;

    // 0x180900775: cmp r13, r9
    *(bytes<0>*)<sym> = 0xe4b195a811d4f030;

    // 0x18090077f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3549;

    // 0x180900790: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x1809007cc: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x32;
    *(uint8_t*)0x7fff001fec56 = 0xd7;
    *(uint8_t*)0x7fff001fec55 = 0x20;
    *(uint8_t*)0x7fff001fec54 = 0x6a;
    *(uint8_t*)0x7fff001fec53 = 0x8b;
    *(uint8_t*)0x7fff001fec52 = 0xf3;
    *(uint8_t*)0x7fff001fec51 = 0x55;
    *(uint64_t*)0x7fff001fec50 = v3641;

    // 0x1809007d7: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x32;
    *(uint8_t*)0x7fff001fec2e = 0xd7;
    *(uint8_t*)0x7fff001fec2d = 0x20;
    *(uint8_t*)0x7fff001fec2c = 0x6a;
    *(uint8_t*)0x7fff001fec2b = 0x8b;
    *(uint8_t*)0x7fff001fec2a = 0xf3;
    *(uint8_t*)0x7fff001fec29 = 0x55;
    *(uint64_t*)0x7fff001fec28 = v3654;

    // 0x1809007e2: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3667;

    // 0x1809007ed: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x1b;
    *(uint8_t*)0x7fff001fec4d = 0x4b;
    *(uint8_t*)0x7fff001fec4c = 0x8a;
    *(uint8_t*)0x7fff001fec4b = 0xa1;
    *(uint8_t*)0x7fff001fec4a = 0xd;
    *(uint8_t*)0x7fff001fec49 = 0x30;
    *(uint64_t*)0x7fff001fec48 = v3680;

    // 0x18090080d: mov r10d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x180900810: and r10d, 0x7fffffc
    *(bytes<0>*)<sym> = t538;

    // 0x180900817: lea ecx, [r8 + rdx]
    *(bytes<0>*)<sym> = t539;

    // 0x180900820: and ecx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x180900828: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x32;
    *(uint8_t*)0x7fff001fec6e = 0xd7;
    *(uint8_t*)0x7fff001fec6d = 0x20;
    *(uint8_t*)0x7fff001fec6c = 0x6a;
    *(uint8_t*)0x7fff001fec6b = 0x8b;
    *(uint8_t*)0x7fff001fec6a = 0xf3;
    *(uint8_t*)0x7fff001fec69 = 0x55;
    *(uint64_t*)0x7fff001fec68 = v3711;

    // 0x18090083a: mov r8d, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x18090083d: and r8d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x180900843: cmp r10d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x18090084a: add r14d, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x18090084d: lea r11d, [r14 + r9]
    *(bytes<0>*)<sym> = t545;

    // 0x18090085b: and ebx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x18090085d: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x180900872: add r12d, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x180900878: cmp r8d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x180900881: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t549;

    // 0x18090088b: and ebx, r15d
    *(bytes<0>*)<sym> = t550;

    // 0x18090088e: or ebx, r13d
    *(bytes<0>*)<sym> = t551;

    // 0x180900891: add ebx, r12d
    *(bytes<0>*)<sym> = t552;

    // 0x1809008ab: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2876;

    // 0x1809008c6: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3989;

    // 0x1809008e2: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2889;

    // 0x180900929: add edx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x180900930: and edx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x180900935: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4099;

    // 0x180900943: cmp r10d, edx
    *(bytes<0>*)<sym> = t555;

    // 0x18090094a: add r15d, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x18090094d: add r9d, r15d
    *(bytes<0>*)<sym> = t557;

    // 0x180900961: add r9d, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x180900964: and ebx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x180900969: cmp r8d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x180900973: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t560;

    // 0x18090097e: and r8d, r14d
    *(bytes<0>*)<sym> = t561;

    // 0x180900981: or r8d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x180900984: add r8d, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x1809009a4: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x7a;

    // 0x1809009ae: imul r14d, dword ptr [rbp - 0x58], 0x9f81280f
    *(bytes<0>*)<sym> = t564;

    // 0x1809009b9: and r8d, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x1809009bc: lea ebx, [r9 + r8*2]
    *(bytes<0>*)<sym> = t566;

    // 0x1809009c0: lea r10d, [rcx + r14]
    *(bytes<0>*)<sym> = t567;

    // 0x1809009c7: sub r10d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1809009d2: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t569;
    *(uint8_t*)0x7fff001fed1e = t570;
    *(uint8_t*)0x7fff001fed1d = t571;
    *(uint8_t*)0x7fff001fed1c = t572;
    *(uint8_t*)0x7fff001fed1b = t573;
    *(uint8_t*)0x7fff001fed1a = t574;
    *(uint8_t*)0x7fff001fed19 = t575;
    *(uint64_t*)0x7fff001fed18 = v4326;

    // 0x1809009d9: and r15d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x1809009dc: and r11d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1809009df: and r10d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x1809009ef: shr r14d, 0x13
    *(bytes<0>*)<sym> = t579;

    // 0x1809009f3: shr r8d, 0x12
    *(bytes<0>*)<sym> = t580;

    // 0x1809009f7: cmp r11d, r10d
    *(bytes<0>*)<sym> = t581;

    // 0x1809009ff: cmp r11d, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x180900a06: sub r14d, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x180900a09: shl r14d, 0x13
    *(bytes<0>*)<sym> = t584;

    // 0x180900a0d: or r14d, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x180900a2e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4505;

    // 0x180900acc: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t586;
    *(uint8_t*)0x7fff001fec9e = t587;
    *(uint8_t*)0x7fff001fec9d = t588;
    *(uint8_t*)0x7fff001fec9c = t589;
    *(uint8_t*)0x7fff001fec9b = t590;
    *(uint8_t*)0x7fff001fec9a = t591;
    *(uint8_t*)0x7fff001fec99 = t592;
    *(uint64_t*)0x7fff001fec98 = v4670;

    // 0x180900ad7: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t593;
    *(uint8_t*)0x7fff001fee2c = t593;

    // 0x180900ae8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t594;
    *(uint8_t*)0x7fff001fed56 = t595;
    *(uint8_t*)0x7fff001fed55 = t596;
    *(uint8_t*)0x7fff001fed54 = t597;
    *(uint8_t*)0x7fff001fed53 = t598;
    *(uint8_t*)0x7fff001fed52 = t599;
    *(uint8_t*)0x7fff001fed51 = t600;
    *(uint64_t*)0x7fff001fed50 = v4542;

    // 0x180900b07: mov dword ptr [r9 + rdx], r14d
    *(uint8_t*)0x7fff001fece3 = t601;
    *(uint8_t*)0x7fff001fece2 = t602;
    *(uint8_t*)0x7fff001fece1 = t603;
    *(uint32_t*)0x7fff001fece0 = v4482;

    // 0x180900b12: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t604;
    *(uint8_t*)0x7fff001fede6 = t605;
    *(uint8_t*)0x7fff001fede5 = t606;
    *(uint8_t*)0x7fff001fede4 = t607;
    *(uint8_t*)0x7fff001fede3 = t608;
    *(uint8_t*)0x7fff001fede2 = t609;
    *(uint8_t*)0x7fff001fede1 = t610;
    *(uint64_t*)0x7fff001fede0 = v4597;

    // 0x180900b26: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t611;
    *(uint8_t*)0x7fff001feca6 = t612;
    *(uint8_t*)0x7fff001feca5 = t613;
    *(uint8_t*)0x7fff001feca4 = t614;
    *(uint8_t*)0x7fff001feca3 = t615;
    *(uint8_t*)0x7fff001feca2 = t616;
    *(uint8_t*)0x7fff001feca1 = t617;
    *(uint64_t*)0x7fff001feca0 = v4783;

    // 0x180900b31: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = t618;
    *(uint8_t*)0x7fff001fee2b = t618;

    // 0x180900b61: mov ecx, r14d
    *(bytes<0>*)<sym> = t619;

    // 0x180900b77: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t620;
    *(uint8_t*)0x7fff001fecb6 = t621;
    *(uint8_t*)0x7fff001fecb5 = t622;
    *(uint8_t*)0x7fff001fecb4 = t623;
    *(uint8_t*)0x7fff001fecb3 = t624;
    *(uint8_t*)0x7fff001fecb2 = t625;
    *(uint8_t*)0x7fff001fecb1 = t626;
    *(uint64_t*)0x7fff001fecb0 = v4877;

    // 0x180900b86: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed44 = t627;
    *(uint32_t*)0x7fff001fed44 = t628;

    // 0x180900b8c: movzx eax, cl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x180900b8f: and eax, edx
    *(bytes<0>*)<sym> = t631;

    // 0x180900b91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t632;
    *(uint8_t*)0x7fff001fee1e = t633;
    *(uint8_t*)0x7fff001fee1d = t634;
    *(uint8_t*)0x7fff001fee1c = t635;
    *(uint8_t*)0x7fff001fee1b = t636;
    *(uint8_t*)0x7fff001fee1a = t637;
    *(uint8_t*)0x7fff001fee19 = t638;
    *(uint64_t*)0x7fff001fee18 = v4911;

    // 0x180900be7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5025;

    // 0x180900cac: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5161;

    // 0x180900d11: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x18031fdb7 = 0x0;
    *(uint8_t*)0x18031fdb6 = 0x0;
    *(uint8_t*)0x18031fdb5 = 0x0;
    *(uint8_t*)0x18031fdb4 = 0x0;
    *(uint8_t*)0x18031fdb3 = 0x0;
    *(uint8_t*)0x18031fdb2 = 0x0;
    *(uint8_t*)0x18031fdb1 = 0x0;
    *(uint64_t*)0x18031fdb0 = v5284;

    // 0x180900d29: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180900d83: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5468;

    // 0x180900d9a: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xf3;
    *(uint8_t*)0x7fff001fecae = 0x46;
    *(uint8_t*)0x7fff001fecad = 0x47;
    *(uint8_t*)0x7fff001fecac = 0x49;
    *(uint8_t*)0x7fff001fecab = 0xd;
    *(uint8_t*)0x7fff001fecaa = 0xe3;
    *(uint8_t*)0x7fff001feca9 = 0x9e;
    *(uint64_t*)0x7fff001feca8 = v5497;

    // 0x180900db0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5524;

    // 0x180900dbb: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5543;

    // 0x180900dd0: movdqu xmmword ptr [r9 + r14], xmm4
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint8_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint128_t*)0x7fff001ff1d0 = 0x0;

    // 0x180900e11: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5626;

    // 0x180900e27: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5673;

    // 0x180900e31: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x229f1100;

    // 0x180900e37: mov byte ptr [rbx + r9], al
    *(uint8_t*)0x7fff001ff1e2 = 0x0;

    // 0x180900e77: mov word ptr [r14 + rbx], r9w
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint16_t*)0x7fff001ff1e0 = 0x0;

    // 0x180900eaa: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5616;

    // 0x180900eb1: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5422;

    // 0x180900ee9: mov word ptr [r14 + rbx], r9w
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint16_t*)0x7fff001ff05c = 0x0;

    // 0x180900f89: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t639;
    *(uint8_t*)0x7fff001fecbe = t640;
    *(uint8_t*)0x7fff001fecbd = t641;
    *(uint8_t*)0x7fff001fecbc = t642;
    *(uint8_t*)0x7fff001fecbb = t643;
    *(uint8_t*)0x7fff001fecba = t644;
    *(uint8_t*)0x7fff001fecb9 = t645;
    *(uint64_t*)0x7fff001fecb8 = v6091;

    // 0x180900fc8: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x80;
    *(uint8_t*)0x7fff001febd2 = 0x2f;
    *(uint8_t*)0x7fff001febd1 = 0x19;
    *(uint64_t*)0x7fff001febd0 = v6156;

    // 0x180901015: mov ecx, eax
    *(bytes<0>*)<sym> = t646;

    // 0x18090101c: and ecx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x18090101e: lea r11d, [rax + 0x10]
    *(bytes<0>*)<sym> = t648;

    // 0x180901022: and r11d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x180901028: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = v3201;
    *(uint8_t*)0x7fff001fed36 = v3202;
    *(uint8_t*)0x7fff001fed35 = v3203;
    *(uint8_t*)0x7fff001fed34 = v3204;
    *(uint8_t*)0x7fff001fed33 = v4746;
    *(uint8_t*)0x7fff001fed32 = v4747;
    *(uint8_t*)0x7fff001fed31 = v4748;
    *(uint64_t*)0x7fff001fed30 = v6252;

    // 0x180901033: mov r14d, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x180901036: and r14d, edx
    *(bytes<0>*)<sym> = t651;

    // 0x180901039: cmp r11d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x18090103c: adc ebx, 0
    *(bytes<0>*)<sym> = t653;

    // 0x180901048: and ecx, edx
    *(bytes<0>*)<sym> = t654;

    // 0x180901051: cmp ecx, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x180901058: movzx ecx, bx
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x18090108e: movzx r14d, byte ptr [rcx + r11]
    *(bytes<0>*)<sym> = t658;

    // 0x1809010ef: mov ecx, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x1809010f2: and ecx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1809010f4: lea edi, [r11 + 0x10]
    *(bytes<0>*)<sym> = t661;

    // 0x1809010f8: and edi, edx
    *(bytes<0>*)<sym> = t662;

    // 0x1809010fd: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = v3201;
    *(uint8_t*)0x7fff001fed76 = v3202;
    *(uint8_t*)0x7fff001fed75 = v3203;
    *(uint8_t*)0x7fff001fed74 = v3204;
    *(uint8_t*)0x7fff001fed73 = v4746;
    *(uint8_t*)0x7fff001fed72 = v4747;
    *(uint8_t*)0x7fff001fed71 = v4748;
    *(uint64_t*)0x7fff001fed70 = v6505;

    // 0x180901108: mov ebx, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x18090110b: and ebx, edx
    *(bytes<0>*)<sym> = t664;

    // 0x18090110d: cmp edi, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x18090110f: adc r9d, 0
    *(bytes<0>*)<sym> = t666;

    // 0x180901113: and edx, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x180901124: cmp edx, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x180901137: movzx ecx, cx
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x180901165: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6731;

    // 0x180901181: mov eax, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x180901183: lea edi, [r14 + 2]
    *(bytes<0>*)<sym> = t672;

    // 0x180901190: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6809;

    // 0x1809011a4: mov edx, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x1809011b2: cmp bl, cl
    *(bytes<0>*)<sym> = t674;

    // 0x1809011bb: cmp dil, cl
    *(bytes<0>*)<sym> = t675;

    // 0x1809011c9: mov esi, r11d
    *(bytes<0>*)<sym> = t676;

    // 0x1809011d2: mov ecx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1809011e9: cmp dl, r11b
    *(bytes<0>*)<sym> = t678;

    // 0x1809011f1: cmp cl, r11b
    *(bytes<0>*)<sym> = t679;

    // 0x1809011fc: test al, 7
    *(bytes<0>*)<sym> = t680;

    // 0x18090122c: mov eax, esi
    *(bytes<0>*)<sym> = t681;

    // 0x1809012aa: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7226;

    // 0x1809012d0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7274;

    // 0x1809012ff: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v7326;

    // 0x180901375: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v7452;

    // 0x1809013ff: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7617;

    // 0x180901415: mov dword ptr [rbp - 0xe4], edx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180901470: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x375f61396fa07c4b;

    // 0x1809014a2: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7807;

    // 0x180901501: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7933;

    // 0x18090151d: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x17;
    *(uint8_t*)0x7fff001fecd6 = 0x28;
    *(uint8_t*)0x7fff001fecd5 = 0x4d;
    *(uint8_t*)0x7fff001fecd4 = 0x53;
    *(uint8_t*)0x7fff001fecd3 = 0x64;
    *(uint8_t*)0x7fff001fecd2 = 0xf2;
    *(uint8_t*)0x7fff001fecd1 = 0x9e;
    *(uint64_t*)0x7fff001fecd0 = v7965;

    // 0x180901597: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8102;

    // 0x1809015ac: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3165f4966e7f7f5d;

    // 0x1809015f6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d53946445c97273;

    // 0x1809015ff: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8224;

    // 0x180901649: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe1feacab9027ee4c;

    // 0x180901652: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180901687: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v8392;

    // 0x180901694: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8120;

    // 0x1809016b0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8451;

    // 0x18090173c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8616;

    // 0x180901751: cmp r12, rax
    *(bytes<0>*)<sym> = t682;

    // 0x180901754: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t683;
    *(uint8_t*)0x7fff001fee2e = t683;

    // 0x18090178c: mov byte ptr [r12 + rcx], r14b
    *(uint8_t*)0x7fff001ff05e = 0x0;

    // 0x1809017a4: cmp r15, rax
    *(bytes<0>*)<sym> = t684;

    // 0x1809017ab: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t685;
    *(uint8_t*)0x7fff001fee2d = t685;

    // 0x1809017e5: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v8780;

    // 0x1809017fd: cmp r12, rax
    *(bytes<0>*)<sym> = t686;

    // 0x180901830: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t687;
    *(uint8_t*)0x7fff001fedae = t688;
    *(uint8_t*)0x7fff001fedad = t689;
    *(uint8_t*)0x7fff001fedac = t690;
    *(uint8_t*)0x7fff001fedab = t691;
    *(uint8_t*)0x7fff001fedaa = t692;
    *(uint8_t*)0x7fff001feda9 = t693;
    *(uint64_t*)0x7fff001feda8 = v8872;

    // 0x18090186b: mov eax, r15d
    *(bytes<0>*)<sym> = t694;

    // 0x180901876: movzx eax, al
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x180901883: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8989;

    // 0x18090188a: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v9013;

    // 0x1809018aa: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9046;

    // 0x1809018b1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t697;
    *(uint8_t*)0x7fff001fed5e = t698;
    *(uint8_t*)0x7fff001fed5d = t699;
    *(uint8_t*)0x7fff001fed5c = t700;
    *(uint8_t*)0x7fff001fed5b = t701;
    *(uint8_t*)0x7fff001fed5a = t702;
    *(uint8_t*)0x7fff001fed59 = t703;
    *(uint64_t*)0x7fff001fed58 = v9068;

    // 0x1809018d3: imul ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t704;

    // 0x1809018da: add eax, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x1809018dc: add eax, 0x6b767a79
    *(bytes<0>*)<sym> = t706;

    // 0x18090197f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t707;
    *(uint8_t*)0x7fff001fedde = t708;
    *(uint8_t*)0x7fff001feddd = t709;
    *(uint8_t*)0x7fff001feddc = t710;
    *(uint8_t*)0x7fff001feddb = t711;
    *(uint8_t*)0x7fff001fedda = t712;
    *(uint8_t*)0x7fff001fedd9 = t713;
    *(uint64_t*)0x7fff001fedd8 = v9315;

    // 0x1809019ad: movzx r10d, r14b
    *(bytes<0>*)<sym> = t714;
    *(bytes<0>*)<sym> = t715;

    // 0x1809019b4: or r10d, r14d
    *(bytes<0>*)<sym> = t716;

    // 0x1809019c6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9403;

    // 0x1809019cd: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v9422;

    // 0x1809019e5: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x180901bda: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v9961;

    // 0x180901be5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t717;
    *(uint8_t*)0x7fff001fee4e = t718;
    *(uint8_t*)0x7fff001fee4d = t719;
    *(uint8_t*)0x7fff001fee4c = t720;
    *(uint8_t*)0x7fff001fee4b = t721;
    *(uint8_t*)0x7fff001fee4a = t722;
    *(uint8_t*)0x7fff001fee49 = t723;
    *(uint64_t*)0x7fff001fee48 = v9976;

    // 0x180901bee: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t724;
    *(uint8_t*)0x7fff001fee7e = t725;
    *(uint8_t*)0x7fff001fee7d = t726;
    *(uint8_t*)0x7fff001fee7c = t727;
    *(uint8_t*)0x7fff001fee7b = t728;
    *(uint8_t*)0x7fff001fee7a = t729;
    *(uint8_t*)0x7fff001fee79 = t730;
    *(uint64_t*)0x7fff001fee78 = v9989;

    // 0x180901bfa: mov qword ptr [r12 + 0x60], rbx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v10002;

    // 0x180901c03: mov qword ptr [r12 + 0x58], rbx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v10015;

    // 0x180901c08: mov qword ptr [r12 + 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9496;

    // 0x180901c0d: mov qword ptr [r12 + 0x68], r13
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9488;

    // 0x180901c12: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t731;
    *(uint8_t*)0x7fff001feebe = t732;
    *(uint8_t*)0x7fff001feebd = t733;
    *(uint8_t*)0x7fff001feebc = t734;
    *(uint8_t*)0x7fff001feebb = t735;
    *(uint8_t*)0x7fff001feeba = t736;
    *(uint8_t*)0x7fff001feeb9 = t737;
    *(uint64_t*)0x7fff001feeb8 = v9725;

    // 0x180901c17: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t738;
    *(uint8_t*)0x7fff001feec6 = t739;
    *(uint8_t*)0x7fff001feec5 = t740;
    *(uint8_t*)0x7fff001feec4 = t741;
    *(uint8_t*)0x7fff001feec3 = t742;
    *(uint8_t*)0x7fff001feec2 = t743;
    *(uint8_t*)0x7fff001feec1 = t744;
    *(uint64_t*)0x7fff001feec0 = v9895;

    // 0x180901c1f: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t745;
    *(uint8_t*)0x7fff001feefe = t746;
    *(uint8_t*)0x7fff001feefd = t747;
    *(uint8_t*)0x7fff001feefc = t748;
    *(uint8_t*)0x7fff001feefb = t749;
    *(uint8_t*)0x7fff001feefa = t750;
    *(uint8_t*)0x7fff001feef9 = t751;
    *(uint64_t*)0x7fff001feef8 = v9919;

    // 0x180901c3b: movzx ebx, cl
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x180901c5e: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t754;
    *(uint8_t*)0x7fff001fef0e = t755;
    *(uint8_t*)0x7fff001fef0d = t756;
    *(uint8_t*)0x7fff001fef0c = t757;
    *(uint8_t*)0x7fff001fef0b = t758;
    *(uint8_t*)0x7fff001fef0a = t759;
    *(uint8_t*)0x7fff001fef09 = t760;
    *(uint64_t*)0x7fff001fef08 = v10147;

    // 0x180901c7e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t761;
    *(uint8_t*)0x7fff001fef36 = t762;
    *(uint8_t*)0x7fff001fef35 = t763;
    *(uint8_t*)0x7fff001fef34 = t764;
    *(uint8_t*)0x7fff001fef33 = t765;
    *(uint8_t*)0x7fff001fef32 = t766;
    *(uint8_t*)0x7fff001fef31 = t767;
    *(uint64_t*)0x7fff001fef30 = v10182;

    // 0x180901c9e: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10217;

    // 0x180901d04: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t768;
    *(uint8_t*)0x7fff001fef66 = t769;
    *(uint8_t*)0x7fff001fef65 = t770;
    *(uint8_t*)0x7fff001fef64 = t771;
    *(uint8_t*)0x7fff001fef63 = t772;
    *(uint8_t*)0x7fff001fef62 = t773;
    *(uint8_t*)0x7fff001fef61 = t774;
    *(uint64_t*)0x7fff001fef60 = v10272;

    // 0x180901d0c: mov qword ptr [r12 + 0x130], rdi
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v10322;

    // 0x180901d14: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10314;

    // 0x180901d57: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t775;
    *(uint8_t*)0x7fff001fef7e = t776;
    *(uint8_t*)0x7fff001fef7d = t777;
    *(uint8_t*)0x7fff001fef7c = t778;
    *(uint8_t*)0x7fff001fef7b = t779;
    *(uint8_t*)0x7fff001fef7a = t780;
    *(uint8_t*)0x7fff001fef79 = t781;
    *(uint64_t*)0x7fff001fef78 = v10379;

    // 0x180901d6d: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10440;

    // 0x180901d75: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10432;

    // 0x180901dec: movzx r9d, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t782;
    *(bytes<0>*)<sym> = t783;

    // 0x180901e46: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v10692;

    // 0x180901e5f: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t784;
    *(uint8_t*)0x7fff001fefbe = t785;
    *(uint8_t*)0x7fff001fefbd = t786;
    *(uint8_t*)0x7fff001fefbc = t787;
    *(uint8_t*)0x7fff001fefbb = t788;
    *(uint8_t*)0x7fff001fefba = t789;
    *(uint8_t*)0x7fff001fefb9 = t790;
    *(uint64_t*)0x7fff001fefb8 = v10725;

    // 0x180901eb9: mov eax, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t628;

    // 0x180901ec5: movzx edx, al
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x180901f25: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10900;

    // 0x180901f2d: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10892;

    // 0x180901f35: xor edi, r8d
    *(bytes<0>*)<sym> = t793;

    // 0x180901f38: imul esi, edi
    *(bytes<0>*)<sym> = t794;

    // 0x180901f60: xor edi, edx
    *(bytes<0>*)<sym> = t795;

    // 0x180901f62: imul eax, edi
    *(bytes<0>*)<sym> = t796;

    // 0x180901f65: xor eax, esi
    *(bytes<0>*)<sym> = t797;

    // 0x180901f69: xor eax, 0x14bb5e1a
    *(bytes<0>*)<sym> = t798;

    // 0x180901f6e: add eax, 0xf7d00062
    *(bytes<0>*)<sym> = t799;

    // 0x180901f73: imul eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t800;

    // 0x180901f7a: xor ecx, 0x1f91bb20
    *(bytes<0>*)<sym> = t801;

    // 0x180901f80: add eax, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x180901f82: add eax, 0x302402a1
    *(bytes<0>*)<sym> = t803;

    // 0x180901f9e: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t804;
    *(uint8_t*)0x7fff001fefd6 = t805;
    *(uint8_t*)0x7fff001fefd5 = t806;
    *(uint8_t*)0x7fff001fefd4 = t807;
    *(uint8_t*)0x7fff001fefd3 = t808;
    *(uint8_t*)0x7fff001fefd2 = t809;
    *(uint8_t*)0x7fff001fefd1 = t810;
    *(uint64_t*)0x7fff001fefd0 = v11124;

    // 0x18090202c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11273;

    // 0x18090204f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11303;

    // 0x180902084: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x98;
    *(uint64_t*)0x7fff001fefe8 = v11356;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t811;
    *(uint8_t*)0x7fff001fee36 = t812;
    *(uint8_t*)0x7fff001fee35 = t813;
    *(uint8_t*)0x7fff001fee34 = t814;
    *(uint8_t*)0x7fff001fee33 = t815;
    *(uint8_t*)0x7fff001fee32 = t816;
    *(uint8_t*)0x7fff001fee31 = t817;
    *(uint64_t*)0x7fff001fee30 = v11565;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeecfe31cd160d882;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11622;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x91996590c1da341c;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t818;
    *(uint8_t*)0x7fff001fed16 = t819;
    *(uint8_t*)0x7fff001fed15 = t820;
    *(uint8_t*)0x7fff001fed14 = t821;
    *(uint8_t*)0x7fff001fed13 = t822;
    *(uint8_t*)0x7fff001fed12 = t823;
    *(uint8_t*)0x7fff001fed11 = t824;
    *(uint64_t*)0x7fff001fed10 = v11690;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v11749;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9a7354729a215243;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9a7354729a215244;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v11592;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v12216;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v11731;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa4c45c2fc1c329b8;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v12194;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7f4004dc456891;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v12363;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xd52b7afd14f15491;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v11594;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v12497;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12524;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v12537;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v12555;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t825;
    *(uint8_t*)0x7fff001fed4e = t826;
    *(uint8_t*)0x7fff001fed4d = t827;
    *(uint8_t*)0x7fff001fed4c = t828;
    *(uint8_t*)0x7fff001fed4b = t829;
    *(uint8_t*)0x7fff001fed4a = t830;
    *(uint8_t*)0x7fff001fed49 = t831;
    *(uint64_t*)0x7fff001fed48 = v12766;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v12783;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t832;
    *(uint8_t*)0x7fff001fed66 = t833;
    *(uint8_t*)0x7fff001fed65 = t834;
    *(uint8_t*)0x7fff001fed64 = t835;
    *(uint8_t*)0x7fff001fed63 = t836;
    *(uint8_t*)0x7fff001fed62 = t837;
    *(uint8_t*)0x7fff001fed61 = t838;
    *(uint64_t*)0x7fff001fed60 = v12813;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t839;
    *(uint8_t*)0x7fff001fed5e = t840;
    *(uint8_t*)0x7fff001fed5d = t841;
    *(uint8_t*)0x7fff001fed5c = t842;
    *(uint8_t*)0x7fff001fed5b = t843;
    *(uint8_t*)0x7fff001fed5a = t844;
    *(uint8_t*)0x7fff001fed59 = t845;
    *(uint64_t*)0x7fff001fed58 = v12832;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v12853;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe61a8d8e7f08184;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v12615;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa54ad652d21eb08e;

    // 0x180587937: mov esi, r11d
    *(bytes<0>*)<sym> = t846;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa67abdb337bb1780;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v13199;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x284249bdfbf0eff9;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f9707fadaf7d51c;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = 0x57408ba2d3eb915a;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v13516;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v13679;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v13808;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t847;
    *(uint8_t*)0x7fff001fedae = t848;
    *(uint8_t*)0x7fff001fedad = t849;
    *(uint8_t*)0x7fff001fedac = t850;
    *(uint8_t*)0x7fff001fedab = t851;
    *(uint8_t*)0x7fff001fedaa = t852;
    *(uint8_t*)0x7fff001feda9 = t853;
    *(uint64_t*)0x7fff001feda8 = v13821;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t854;
    *(uint8_t*)0x7fff001fed96 = t855;
    *(uint8_t*)0x7fff001fed95 = t856;
    *(uint8_t*)0x7fff001fed94 = t857;
    *(uint8_t*)0x7fff001fed93 = t858;
    *(uint8_t*)0x7fff001fed92 = t859;
    *(uint8_t*)0x7fff001fed91 = t860;
    *(uint64_t*)0x7fff001fed90 = v13834;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v13847;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v13860;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v13877;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v13901;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13949;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14046;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v14187;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14299;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v14299;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t861;
    *(uint8_t*)0x7fff001fee7e = t862;
    *(uint8_t*)0x7fff001fee7d = t863;
    *(uint8_t*)0x7fff001fee7c = t864;
    *(uint8_t*)0x7fff001fee7b = t865;
    *(uint8_t*)0x7fff001fee7a = t866;
    *(uint8_t*)0x7fff001fee79 = t867;
    *(uint64_t*)0x7fff001fee78 = v14331;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t868;
    *(uint8_t*)0x7fff001feebe = t869;
    *(uint8_t*)0x7fff001feebd = t870;
    *(uint8_t*)0x7fff001feebc = t871;
    *(uint8_t*)0x7fff001feebb = t872;
    *(uint8_t*)0x7fff001feeba = t873;
    *(uint8_t*)0x7fff001feeb9 = t874;
    *(uint64_t*)0x7fff001feeb8 = v14388;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t875;
    *(uint8_t*)0x7fff001feec6 = t876;
    *(uint8_t*)0x7fff001feec5 = t877;
    *(uint8_t*)0x7fff001feec4 = t878;
    *(uint8_t*)0x7fff001feec3 = t879;
    *(uint8_t*)0x7fff001feec2 = t880;
    *(uint8_t*)0x7fff001feec1 = t881;
    *(uint64_t*)0x7fff001feec0 = v14496;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v14609;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v14665;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v15077;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v15085;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15299;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15328;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t882;
    *(uint8_t*)0x7fff001fee36 = t883;
    *(uint8_t*)0x7fff001fee35 = t884;
    *(uint8_t*)0x7fff001fee34 = t885;
    *(uint8_t*)0x7fff001fee33 = t886;
    *(uint8_t*)0x7fff001fee32 = t887;
    *(uint8_t*)0x7fff001fee31 = t888;
    *(uint64_t*)0x7fff001fee30 = v15543;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7018a75f6c6b15ca;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15600;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x12e229d35ce47164;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t889;
    *(uint8_t*)0x7fff001fed16 = t890;
    *(uint8_t*)0x7fff001fed15 = t891;
    *(uint8_t*)0x7fff001fed14 = t892;
    *(uint8_t*)0x7fff001fed13 = t893;
    *(uint8_t*)0x7fff001fed12 = t894;
    *(uint8_t*)0x7fff001fed11 = t895;
    *(uint64_t*)0x7fff001fed10 = v15668;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t896;
    *(uint8_t*)0x7fff001fee1e = t897;
    *(uint8_t*)0x7fff001fee1d = t898;
    *(uint8_t*)0x7fff001fee1c = t899;
    *(uint8_t*)0x7fff001fee1b = t900;
    *(uint8_t*)0x7fff001fee1a = t901;
    *(uint8_t*)0x7fff001fee19 = t902;
    *(uint64_t*)0x7fff001fee18 = v15727;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1bbc18b5352b8f8b;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1bbc18b5352b8f8c;

    // 0x180587514: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587586: mov byte ptr [rbp - 9], r8b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v15570;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x18058761a: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16194;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15709;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa4c45c2fc1c329b8;

    // 0x1805876aa: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v16172;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7f4004dc456891;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16341;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xd52b7afd14f15491;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xbf;
    *(uint8_t*)0x7fff001fedc6 = 0xc0;
    *(uint8_t*)0x7fff001fedc5 = 0xdc;
    *(uint8_t*)0x7fff001fedc4 = 0x75;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x27;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v15572;

    // 0x180587754: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16475;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16502;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16515;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16533;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t903;
    *(uint8_t*)0x7fff001fed4e = t904;
    *(uint8_t*)0x7fff001fed4d = t905;
    *(uint8_t*)0x7fff001fed4c = t906;
    *(uint8_t*)0x7fff001fed4b = t907;
    *(uint8_t*)0x7fff001fed4a = t908;
    *(uint8_t*)0x7fff001fed49 = t909;
    *(uint64_t*)0x7fff001fed48 = v16744;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x14;
    *(uint8_t*)0x7fff001fed54 = 0xf4;
    *(uint8_t*)0x7fff001fed53 = 0x89;
    *(uint8_t*)0x7fff001fed52 = 0x62;
    *(uint8_t*)0x7fff001fed51 = 0x85;
    *(uint64_t*)0x7fff001fed50 = v16761;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t910;
    *(uint8_t*)0x7fff001fed66 = t911;
    *(uint8_t*)0x7fff001fed65 = t912;
    *(uint8_t*)0x7fff001fed64 = t913;
    *(uint8_t*)0x7fff001fed63 = t914;
    *(uint8_t*)0x7fff001fed62 = t915;
    *(uint8_t*)0x7fff001fed61 = t916;
    *(uint64_t*)0x7fff001fed60 = v16791;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t917;
    *(uint8_t*)0x7fff001fed5e = t918;
    *(uint8_t*)0x7fff001fed5d = t919;
    *(uint8_t*)0x7fff001fed5c = t920;
    *(uint8_t*)0x7fff001fed5b = t921;
    *(uint8_t*)0x7fff001fed5a = t922;
    *(uint8_t*)0x7fff001fed59 = t923;
    *(uint64_t*)0x7fff001fed58 = v16810;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0x62;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x87;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v16831;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe61a8d8e7f08184;

    // 0x1805878ba: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16593;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa54ad652d21eb08e;

    // 0x180587904: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180587937: mov esi, r11d
    *(bytes<0>*)<sym> = t924;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa67abdb337bb1780;

    // 0x180587951: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17177;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x284249bdfbf0eff9;

    // 0x1805879d0: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f9707fadaf7d51c;

    // 0x180587a13: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = 0x57408ba2d3eb915a;

    // 0x180587a5c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17494;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587af1: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b37: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b8a: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v17657;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0x8a;
    *(uint8_t*)0x7fff001feda2 = 0xad;
    *(uint8_t*)0x7fff001feda1 = 0xb3;
    *(uint64_t*)0x7fff001feda0 = v17786;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t925;
    *(uint8_t*)0x7fff001fedae = t926;
    *(uint8_t*)0x7fff001fedad = t927;
    *(uint8_t*)0x7fff001fedac = t928;
    *(uint8_t*)0x7fff001fedab = t929;
    *(uint8_t*)0x7fff001fedaa = t930;
    *(uint8_t*)0x7fff001feda9 = t931;
    *(uint64_t*)0x7fff001feda8 = v17799;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17812;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17825;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17838;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17855;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x3e;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0x79;
    *(uint8_t*)0x7fff001fed43 = 0xdf;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0x48;
    *(uint64_t*)0x7fff001fed40 = v17879;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17927;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18024;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0xd5;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x79;
    *(uint8_t*)0x7fff001fed7b = 0x91;
    *(uint8_t*)0x7fff001fed7a = 0x75;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v18165;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0xfc;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0x43;
    *(uint8_t*)0x7fff001fee0b = 0xcb;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v18277;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0xfc;
    *(uint8_t*)0x7fff001fee45 = 0x1a;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xcb;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v18277;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t932;
    *(uint8_t*)0x7fff001fee7e = t933;
    *(uint8_t*)0x7fff001fee7d = t934;
    *(uint8_t*)0x7fff001fee7c = t935;
    *(uint8_t*)0x7fff001fee7b = t936;
    *(uint8_t*)0x7fff001fee7a = t937;
    *(uint8_t*)0x7fff001fee79 = t938;
    *(uint64_t*)0x7fff001fee78 = v18309;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t939;
    *(uint8_t*)0x7fff001feebe = t940;
    *(uint8_t*)0x7fff001feebd = t941;
    *(uint8_t*)0x7fff001feebc = t942;
    *(uint8_t*)0x7fff001feebb = t943;
    *(uint8_t*)0x7fff001feeba = t944;
    *(uint8_t*)0x7fff001feeb9 = t945;
    *(uint64_t*)0x7fff001feeb8 = v18366;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t946;
    *(uint8_t*)0x7fff001feec6 = t947;
    *(uint8_t*)0x7fff001feec5 = t948;
    *(uint8_t*)0x7fff001feec4 = t949;
    *(uint8_t*)0x7fff001feec3 = t950;
    *(uint8_t*)0x7fff001feec2 = t951;
    *(uint8_t*)0x7fff001feec1 = t952;
    *(uint64_t*)0x7fff001feec0 = v18474;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18587;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v18643;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v19055;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v19063;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v19277;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x96;
    *(uint8_t*)0x7fff001fefe6 = 0x55;
    *(uint8_t*)0x7fff001fefe5 = 0x9f;
    *(uint8_t*)0x7fff001fefe4 = 0x22;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0x68;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v19306;

    // 0x1803ce145: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce14a;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce158;

    // 0x57c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
