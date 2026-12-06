# Devirtualized pseudocode — chain driver_1403fbe6f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fbe6f` |
| seed | `0x41ced0d86cbb3ba4` |
| insns_emulated | `3814` |
| expected_insns | `1138` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0e46053e639478b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1096 |
| raw mem_writes | 6482 |
| stmts after lifting | 2518 |
| constant-only writes before fold | 1247 |
| constant-only writes after fold  | 1247 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0xc0e46053e6393375
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc0e46053e639478d
```

## CSE common sub-expressions

```
    t1 = (v2861 & v2859)
    t2 = (v2870 * v2844)
    t3 = (v2876 & v2859)
    t4 = (v2872 + v2831)
    t5 = (v2896 & v2859)
    t6 = (v2831 >> 0x26)
    t7 = (v2912 >> 0x26)
    t8 = zext<?>(v2929)
    t9 = (v2930 << 0x26)
   t10 = (v2951 | v2898)
   t11 = (v3086 - v2958)
   t12 = concat(extract<63:8>(v2403), 0x1)
   t13 = concat(extract<63:8>(v2403), 0x0)
   t14 = (v3441 + v2057)
   t15 = -(v3563)
   t16 = (v3565 & v3573)
   t17 = -(v3550)
   t18 = (v3584 & v3573)
   t19 = zext<?>(v3630)
   t20 = zext<?>(v3639)
   t21 = (v3640 << 0x26)
   t22 = (v3648 | v3599)
   t23 = (v4039 ^ v4037)
   t24 = (v4043 * v4037)
   t25 = (v4054 >> 0x3c)
   t26 = (v4063 >> 0x20)
   t27 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t28 = (v4081 ^ v4079)
   t29 = (v4083 * v4079)
   t30 = (v4094 >> 0x3c)
   t31 = (v4103 >> 0x20)
   t32 = (v4105 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t33 = (v4072 ^ v4050)
   t34 = (v4119 * v4037)
   t35 = (v4112 ^ v4090)
   t36 = (v4130 * v4079)
   t37 = (v4126 ^ v4137)
   t38 = (v4148 ^ v4141)
   t39 = (v4170 ^ v4157)
   t40 = (v4172 * v4157)
   t41 = (v4183 >> 0x3c)
   t42 = (v4192 >> 0x20)
   t43 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t44 = (v4201 ^ v4179)
   t45 = (v4208 * v4157)
   t46 = (v4215 ^ v4137)
   t47 = (v4237 ^ v4219)
   t48 = (v4248 ^ v4246)
   t49 = (v4250 * v4246)
   t50 = (v4261 >> 0x3c)
   t51 = (v4270 >> 0x20)
   t52 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t53 = (v4239 | v4150)
   t54 = (v4279 ^ v4257)
   t55 = (v4293 * v4246)
   t56 = (v4300 ^ v4137)
   t57 = (v4311 ^ v4304)
   t58 = (v4313 | v4286)
   t59 = concat(0x0, ((v4349 == 1) ? 0x1 : 0x0))
   t60 = (v4699 ^ v4686)
   t61 = (v4701 * v4686)
   t62 = (v4712 >> 0x3c)
   t63 = (v4721 >> 0x20)
   t64 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t65 = (v4730 ^ v4708)
   t66 = (v4759 * v4686)
   t67 = (v4772 ^ v4770)
   t68 = (v4774 * v4770)
   t69 = (v4785 >> 0x3c)
   t70 = (v4794 >> 0x20)
   t71 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t72 = (v4803 ^ v4781)
   t73 = (v4810 * v4770)
   t74 = zext<?>(v4821)
   t75 = zext<?>(v4824)
   t76 = (v4817 ^ v4766)
   t77 = (v4839 ^ v4832)
   t78 = (v4848 + v4841)
   t79 = (v4858 & v4860)
   t80 = (v4850 >> 0x13)
   t81 = (v4877 & v4860)
   t82 = zext<?>(v4922)
   t83 = zext<?>(v4943)
   t84 = zext<?>(v4952)
   t85 = zext<?>(v4989)
   t86 = zext<?>(v4998)
   t87 = concat(0x0, (extract<15:0>(v4998) + zext<?>(v5015)))
   t88 = zext<?>(v5031)
   t89 = zext<?>(v5039)
   t90 = zext<?>(v5047)
   t91 = concat(extract<63:8>(v5077), (extract<7:0>(v4824) ^ 0xc6))
   t92 = concat(extract<63:8>(v5077), ((extract<7:0>(v4824) ^ 0xc6) + 0xd2))
   t93 = concat(extract<63:8>(v4825), (extract<7:0>(v4824) ^ 0x56))
   t94 = concat(extract<63:8>(v4825), ((extract<7:0>(v4824) ^ 0x56) + 0x7c))
   t95 = zext<?>(v5111)
   t96 = concat(extract<63:8>(v5112), (extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)))
   t97 = zext<?>(v5129)
   t98 = zext<?>(v5132)
   t99 = concat(extract<63:8>(v5112), ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) | ((extract<7:0>(v4824) ^ 0x56) + 0x7c)))
  t100 = concat(extract<63:8>(v5133), (extract<7:0>((v5121 + v5101)) - ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) | ((extract<7:0>(v4824) ^ 0x56) + 0x7c))))
  t101 = zext<?>(v5152)
  t102 = concat(extract<63:8>(v5153), (((extract<7:0>(v4824) ^ 0x56) + 0x7c) & 0x7))
  t103 = concat(extract<63:8>(v5119), (extract<7:0>(v5111) & 0x7))
  t104 = concat(extract<63:8>(v5130), ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) & 0x7))
  t105 = concat(extract<63:8>(v5142), (extract<7:0>((v5121 + v5101)) & 0x7))
  t106 = zext<?>(v5183)
  t107 = concat(extract<63:8>(v5184), (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x3))
  t108 = zext<?>(v5193)
  t109 = concat(extract<63:8>(v5194), (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3))
  t110 = zext<?>(v5203)
  t111 = concat(extract<63:8>(v5204), ((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) & 0x7))
  t112 = zext<?>(v5213)
  t113 = concat(extract<63:8>(v5119), (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v5184), ((((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x3) + (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)))
  t116 = zext<?>(v5253)
  t117 = zext<?>(v5256)
  t118 = concat(extract<63:8>(v5257), (extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))))
  t119 = zext<?>(v5267)
  t120 = concat(extract<63:8>(v5268), ((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) & 0x7))
  t121 = zext<?>(v5277)
  t122 = concat(extract<63:8>(v5280), (extract<7:0>((v5245 + v5214)) & 0x7))
  t123 = concat(extract<63:8>(v5194), ((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))))
  t124 = concat(extract<63:8>(v5133), ((extract<7:0>((v5121 + v5101)) - ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) | ((extract<7:0>(v4824) ^ 0x56) + 0x7c))) & 0x7))
  t125 = concat(0x1fff, (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v5194), (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)))
  t127 = concat(extract<63:8>(v5257), ((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) - (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))))
  t128 = zext<?>(v5333)
  t129 = concat(extract<63:8>(v5257), (((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) - (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))) << 0x3))
  t130 = concat(extract<63:8>(v5257), ((((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) - (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))) << 0x3) | ((extract<7:0>((v5121 + v5101)) - ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) | ((extract<7:0>(v4824) ^ 0x56) + 0x7c))) & 0x7)))
  t131 = concat(extract<63:8>(v5334), (((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) - (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))) & 0x7))
  t132 = concat(extract<63:8>(v4825), (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6))
  t133 = concat(extract<63:8>(v5077), (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6))
  t134 = concat(extract<63:8>(v5280), (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
  t135 = concat(extract<63:8>(v5184), ((v5386 == 1) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v5184), (((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v5184), ((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v5280), (((~(v5406) & ~(v5410)) == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v5278), (extract<7:0>((v5245 + v5214)) + (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v5133), ((v5427 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v5133), (((v5427 == 1) ? 0x1 : 0x0) & (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v5133), ((((v5427 == 1) ? 0x1 : 0x0) & (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)) | (((~(v5406) & ~(v5410)) == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v5184), (((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)))
  t144 = zext<?>(v5453)
  t145 = concat(extract<63:8>(v5454), ((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) | (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)))
  t146 = concat(extract<63:8>(v5268), (((~(v5465) & ~(v5469)) == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v5194), ((v5478 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5184), ((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) + (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)))
  t149 = concat(extract<63:8>(v5280), 0x0)
  t150 = concat(extract<63:8>(v5280), v4572)
  t151 = (v5564 - v5566)
  t152 = (v5576 + v5568)
  t153 = concat(extract<63:8>(v5194), (((v5478 == 1) ? 0x1 : 0x0) & (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v5194), ((((v5478 == 1) ? 0x1 : 0x0) & (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)) | (((~(v5465) & ~(v5469)) == 1) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v5194), (((((v5478 == 1) ? 0x1 : 0x0) & (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)) | (((~(v5465) & ~(v5469)) == 1) ? 0x1 : 0x0)) + ((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) | (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6))))
  t156 = concat(extract<63:8>(v5184), (((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) + (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)) + ((((v5427 == 1) ? 0x1 : 0x0) & (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)) | (((~(v5406) & ~(v5410)) == 1) ? 0x1 : 0x0))))
  t157 = concat(extract<63:8>(v5184), ((((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) + (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)) + ((((v5427 == 1) ? 0x1 : 0x0) & (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)) | (((~(v5406) & ~(v5410)) == 1) ? 0x1 : 0x0))) - (((((v5478 == 1) ? 0x1 : 0x0) & (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)) | (((~(v5465) & ~(v5469)) == 1) ? 0x1 : 0x0)) + ((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) | (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)))))
  t158 = concat(extract<63:8>(v5184), (((((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) + (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)) + ((((v5427 == 1) ? 0x1 : 0x0) & (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)) | (((~(v5406) & ~(v5410)) == 1) ? 0x1 : 0x0))) - (((((v5478 == 1) ? 0x1 : 0x0) & (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)) | (((~(v5465) & ~(v5469)) == 1) ? 0x1 : 0x0)) + ((((((v5386 == 1) ? 0x1 : 0x0) & (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) | (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x6)) | (((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x6)))) << 0x6))
  t159 = concat(extract<63:8>(v5257), (((((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) - (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))) << 0x3) | ((extract<7:0>((v5121 + v5101)) - ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) | ((extract<7:0>(v4824) ^ 0x56) + 0x7c))) & 0x7)) & 0x3f))
  t160 = zext<?>(v5704)
  t161 = (v5729 ^ v5725)
  t162 = (v5731 * v5725)
  t163 = (v5742 >> 0x3c)
  t164 = (v5751 >> 0x20)
  t165 = (v5753 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
  t166 = (v5760 ^ v5738)
  t167 = (v5820 * v5725)
  t168 = (v5833 ^ v5831)
  t169 = (v5835 * v5831)
  t170 = (v5846 >> 0x3c)
  t171 = (v5855 >> 0x20)
  t172 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
  t173 = (v5873 ^ v5871)
  t174 = (v5875 * v5871)
  t175 = (v5886 >> 0x3c)
  t176 = (v5895 >> 0x20)
  t177 = (v5897 >> (zext<64>(extract<7:0>(v5888)) & 0x3f))
  t178 = (v5864 ^ v5842)
  t179 = (v5911 * v5831)
  t180 = (v5904 ^ v5882)
  t181 = (v5922 * v5871)
  t182 = (v5929 ^ v5918)
  t183 = (v5940 ^ v5933)
  t184 = (v5951 ^ v5949)
  t185 = (v5953 * v5949)
  t186 = (v5964 >> 0x3c)
  t187 = (v5973 >> 0x20)
  t188 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
  t189 = (v5982 ^ v5960)
  t190 = (v5989 * v5949)
  t191 = (v5996 ^ v5918)
  t192 = (v6007 ^ v6000)
  t193 = (v6016 * v5712)
  t194 = (v5827 ^ v5918)
  t195 = (v6074 + v6056)
  t196 = (v6009 | v5942)
  t197 = concat(0x0, ((v6096 == 1) ? 0x1 : 0x0))
  t198 = (v6102 ^ v6100)
  t199 = (v6104 * v6100)
  t200 = (v6115 >> 0x3c)
  t201 = (v6124 >> 0x20)
  t202 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
  t203 = (v6133 ^ v6111)
  t204 = (v6140 * v6100)
  t205 = (v6147 ^ v5918)
  t206 = concat(0x0, ((v6166 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6172)
  t208 = (v6197 ^ v6193)
  t209 = (v6199 * v6193)
  t210 = (v6210 >> 0x3c)
  t211 = (v6219 >> 0x20)
  t212 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t213 = (v6228 ^ v6206)
  t214 = (v6244 ^ v6242)
  t215 = (v6246 * v6242)
  t216 = (v6257 >> 0x3c)
  t217 = (v6266 >> 0x20)
  t218 = (v6268 >> (zext<64>(extract<7:0>(v6259)) & 0x3f))
  t219 = (v6235 * v6193)
  t220 = (v6275 ^ v6253)
  t221 = (v6286 * v6242)
  t222 = (v6076 * v6180)
  t223 = (v6293 ^ v6282)
  t224 = (v6319 - v6297)
  t225 = (v6331 ^ v6329)
  t226 = (v6333 * v6329)
  t227 = (v6344 >> 0x3c)
  t228 = (v6353 >> 0x20)
  t229 = (v6355 >> (zext<64>(extract<7:0>(v6346)) & 0x3f))
  t230 = (v6369 + v6321)
  t231 = (v6362 ^ v6340)
  t232 = (v6379 * v6329)
  t233 = (v6386 ^ v6282)
  t234 = (v6397 ^ v6390)
  t235 = concat(0x0, ((v6411 == 0) ? 0x1 : 0x0))
  t236 = (v6428 ^ v6426)
  t237 = (v6430 * v6426)
  t238 = (v6441 >> 0x3c)
  t239 = (v6450 >> 0x20)
  t240 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
  t241 = (v6459 ^ v6437)
  t242 = (v6466 * v6426)
  t243 = (v6473 ^ v6282)
  t244 = (v6484 ^ v6477)
  t245 = concat(0x0, ((v6498 == 0) ? 0x1 : 0x0))
  t246 = (v6493 | v6406)
  t247 = concat(0x0, ((v6525 == 1) ? 0x1 : 0x0))
  t248 = (v6529 ^ v6531)
  t249 = (v6533 * v6531)
  t250 = (v6544 >> 0x3c)
  t251 = (v6553 >> 0x20)
  t252 = (v6557 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
  t253 = (v6564 ^ v6555)
  t254 = (v6622 * v6531)
  t255 = (v6629 ^ v6282)
  t256 = concat(0x0, ((v6655 == 0) ? 0x1 : 0x0))
  t257 = concat(0x0, ((v6655 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6663)
  t259 = (v6371 * v6664)
  t260 = (v6682 + v6297)
  t261 = (v6729 - v6686)
  t262 = (v6843 - v6686)
  t263 = (v6845 - v6739)
  t264 = (v6861 + v6853)
  t265 = (v6686 + v6571)
  t266 = (v6877 + v6879)
  t267 = (v6879 + v6686)
  t268 = (v6897 - v6889)
  t269 = (v6909 ^ v6907)
  t270 = (v6911 * v6907)
  t271 = (v6922 >> 0x3c)
  t272 = (v6931 >> 0x20)
  t273 = (v6933 >> (zext<64>(extract<7:0>(v6924)) & 0x3f))
  t274 = (v6940 ^ v6918)
  t275 = (v6947 * v6907)
  t276 = (v6954 ^ v4137)
  t277 = (v6993 - v6686)
  t278 = (v6995 - v6739)
  t279 = (v7027 + v7019)
  t280 = (v7088 - v6686)
  t281 = (v7106 - v6739)
  t282 = (v7166 + v7158)
  t283 = (v7254 - v6584)
  t284 = (v7364 + v7357)
  t285 = (v7386 * v6584)
  t286 = (v7388 - v7382)
  t287 = concat(extract<63:8>(v7382), 0x6d)
  t288 = concat(extract<63:8>(v7382), 0x92)
  t289 = (v6584 + v7404)
  t290 = -(v7404)
  t291 = (v7569 * v7577)
  t292 = (v7557 + v7579)
  t293 = (v7563 - v7579)
  t294 = (v7599 * v5048)
  t295 = (v7601 + v7591)
  t296 = (v7621 * v7637)
  t297 = (v7583 + v7639)
  t298 = (v7629 - v7639)
  t299 = (v7659 + v7643)
  t300 = (v7682 * v5705)
  t301 = (v6657 | v6500)
  t302 = (v7695 | v7614)
  t303 = (v7688 | v7697)
  t304 = (v7704 * v6022)
  t305 = (v7711 + v7684)
  t306 = (0x1 + v7834)
  t307 = (v7836 & v7838)
  t308 = zext<?>(v7857)
  t309 = (v7858 << 0x26)
  t310 = (v7866 | v7840)
  t311 = (v7880 * v7873)
  t312 = (v7888 * v7886)
  t313 = (v7896 + v6056)
  t314 = (v7912 + v6301)
  t315 = (v7834 + v7890)
  t316 = (v7904 * v7577)
  t317 = (v7936 - v7932)
  t318 = (v7938 * v7637)
  t319 = (v7950 * v7637)
  t320 = (v7956 * v7637)
  t321 = (v7914 * v7637)
  t322 = (v7966 * v7577)
  t323 = (v7972 + v7968)
  t324 = (v7974 * v7637)
  t325 = (v7637 | v7577)
  t326 = (v7986 * v7930)
  t327 = (v7890 + v2844)
  t328 = (v7882 + v7993)
  t329 = (v7997 - v7993)
  t330 = (v8021 + v8005)
  t331 = (v7946 + v7932)
  t332 = (v8052 - v8044)
  t333 = (v8076 - v8068)
  t334 = (v8086 + v8078)
  t335 = -(v8102)
  t336 = (v8120 + v8112)
  t337 = (v8138 + v8130)
  t338 = (v8183 + v7958)
  t339 = (v8175 + v8197)
  t340 = (v8225 + v8217)
  t341 = (v8251 + v8243)
  t342 = (v8284 - v7962)
  t343 = (v8294 + v8286)
  t344 = (v8316 + v6958)
  t345 = (v8326 * v7577)
  t346 = (v8328 + v8332)
  t347 = (v8332 - v8308)
  t348 = (v8318 + v8342)
  t349 = (v8364 + v8308)
  t350 = (v8374 - v8366)
  t351 = (v8308 + v8362)
  t352 = (v8400 + v8392)
  t353 = (v7968 - v7982)
  t354 = (v8470 + v8462)
  t355 = (v8462 - v8480)
  t356 = (v8492 + v8484)
  t357 = (v8514 + v8506)
  t358 = (v8536 + v8528)
  t359 = (v8558 + v8550)
  t360 = (v8334 + v7982)
  t361 = (v8572 + v8480)
  t362 = (v8620 + v8612)
  t363 = (v8622 + v7180)
  t364 = (v8816 * v8814)
  t365 = (v8822 >> 0x20)
  t366 = (v8831 >> 0x3c)
  t367 = (v8824 >> (zext<64>(extract<7:0>(v8833)) & 0x3f))
  t368 = (v8840 ^ v8818)
  t369 = (v8847 * v8814)
  t370 = (v8854 ^ v8812)
  t371 = (v8865 * v8858)
  t372 = -(v8867)
  t373 = (v8883 * v8858)
  t374 = -(v8885)
  t375 = (v8901 * v8858)
  t376 = (v8907 ^ v8812)
  t377 = (v8909 ^ v8903)
  t378 = (v8941 * v8858)
  t379 = (v8947 - v8943)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2831)
  t465 = extract<55:48>(v2831)
  t466 = extract<47:40>(v2831)
  t467 = extract<39:32>(v2831)
  t468 = extract<31:24>(v2831)
  t469 = extract<23:16>(v2831)
  t470 = extract<15:8>(v2831)
  t471 = extract<63:56>(v2844)
  t472 = extract<55:48>(v2844)
  t473 = extract<47:40>(v2844)
  t474 = extract<39:32>(v2844)
  t475 = extract<31:24>(v2844)
  t476 = extract<23:16>(v2844)
  t477 = extract<15:8>(v2844)
  t478 = extract<63:56>(v2878)
  t479 = extract<55:48>(v2878)
  t480 = extract<47:40>(v2878)
  t481 = extract<39:32>(v2878)
  t482 = extract<31:24>(v2878)
  t483 = extract<23:16>(v2878)
  t484 = extract<15:8>(v2878)
  t485 = (v2898 - v2863)
  t486 = ((extract<31:0>(v2905) + extract<31:0>(v2914)) + zext<?>(v2923))
  t487 = extract<63:56>(v2914)
  t488 = extract<55:48>(v2914)
  t489 = extract<47:40>(v2914)
  t490 = extract<39:32>(v2914)
  t491 = extract<31:24>(v2914)
  t492 = extract<23:16>(v2914)
  t493 = extract<15:8>(v2914)
  t494 = extract<63:56>(v2958)
  t495 = extract<55:48>(v2958)
  t496 = extract<47:40>(v2958)
  t497 = extract<39:32>(v2958)
  t498 = extract<31:24>(v2958)
  t499 = extract<23:16>(v2958)
  t500 = extract<15:8>(v2958)
  t501 = extract<63:56>(v3096)
  t502 = extract<55:48>(v3096)
  t503 = extract<47:40>(v3096)
  t504 = extract<39:32>(v3096)
  t505 = extract<31:24>(v3096)
  t506 = extract<23:16>(v3096)
  t507 = extract<15:8>(v3096)
  t508 = extract<63:56>(v3469)
  t509 = extract<55:48>(v3469)
  t510 = extract<47:40>(v3469)
  t511 = extract<39:32>(v3469)
  t512 = extract<31:24>(v3469)
  t513 = extract<23:16>(v3469)
  t514 = extract<15:8>(v3469)
  t515 = extract<63:56>(v2872)
  t516 = extract<55:48>(v2872)
  t517 = extract<47:40>(v2872)
  t518 = extract<39:32>(v2872)
  t519 = extract<31:24>(v2872)
  t520 = extract<23:16>(v2872)
  t521 = extract<15:8>(v2872)
  t522 = (v3575 - 0x1)
  t523 = (0xffffffff + zext<?>(v3624))
  t524 = (v3630 - extract<31:0>(v2938))
  t525 = extract<63:56>(v4041)
  t526 = extract<55:48>(v4041)
  t527 = extract<47:40>(v4041)
  t528 = extract<39:32>(v4041)
  t529 = extract<31:24>(v4041)
  t530 = extract<23:16>(v4041)
  t531 = extract<15:8>(v4041)
  t532 = extract<63:56>(v4137)
  t533 = extract<55:48>(v4137)
  t534 = extract<47:40>(v4137)
  t535 = extract<39:32>(v4137)
  t536 = extract<31:24>(v4137)
  t537 = extract<23:16>(v4137)
  t538 = extract<15:8>(v4137)
  t539 = extract<63:56>(v3662)
  t540 = extract<55:48>(v3662)
  t541 = extract<47:40>(v3662)
  t542 = extract<39:32>(v3662)
  t543 = extract<31:24>(v3662)
  t544 = extract<23:16>(v3662)
  t545 = extract<15:8>(v3662)
  t546 = extract<31:0>(v4817)
  t547 = (v4821 ^ extract<31:0>(v4766))
  t548 = (v4824 ^ 0xd53bab69)
  t549 = (v4922 + 0x32c45f9b)
  t550 = (v4943 & 0x1fffff)
  t551 = (v4989 >> 0x15)
  t552 = (0x7ff & extract<31:0>(v5021))
  t553 = (extract<31:0>(v5021) << 0x15)
  t554 = (v5039 | v4952)
  t555 = extract<63:56>(v5048)
  t556 = extract<55:48>(v5048)
  t557 = extract<47:40>(v5048)
  t558 = extract<39:32>(v5048)
  t559 = extract<31:24>(v5047)
  t560 = extract<23:16>(v5047)
  t561 = extract<15:8>(v5047)
  t562 = (v5031 >> 0x7)
  t563 = extract<31:0>(v5121)
  t564 = extract<31:0>((v5121 + v5101))
  t565 = extract<31:0>(v5101)
  t566 = extract<31:0>(v5086)
  t567 = extract<31:0>(v5196)
  t568 = (v5031 >> 0xa)
  t569 = ((extract<7:0>(v5111) & 0x7) - ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) & 0x7))
  t570 = ((((extract<7:0>(v4824) ^ 0x56) + 0x7c) & 0x7) - (extract<7:0>((v5121 + v5101)) & 0x7))
  t571 = extract<31:0>((v5245 + v5196))
  t572 = extract<31:0>((v5243 + v5214))
  t573 = extract<31:0>(v5259)
  t574 = extract<31:0>((v5245 + v5214))
  t575 = (((extract<7:0>((v5121 + v5101)) - ((extract<7:0>(v5111) + ((extract<7:0>(v4824) ^ 0xc6) + 0xd2)) | ((extract<7:0>(v4824) ^ 0x56) + 0x7c))) & 0x7) - (extract<7:0>((v5121 + v5101)) & 0x7))
  t576 = extract<31:0>(v5325)
  t577 = (extract<7:0>(v5213) - (extract<7:0>((v5245 + v5214)) & 0x7))
  t578 = (((((extract<7:0>(v4824) ^ 0xc6) + 0xd2) >> 0x3) + (((~(v5223) & ~(v5227)) == 1) ? 0x1 : 0x0)) & 0x7)
  t579 = (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) & 0x7) - ((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) & 0x7))
  t580 = ((extract<7:0>((v5245 + v5214)) + (((~(v5237) & ~(v5241)) == 1) ? 0x1 : 0x0)) & 0x7)
  t581 = extract<31:0>(v5445)
  t582 = ((((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) - (((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0))) & 0x7) - ((extract<7:0>((v5243 + v5214)) + extract<7:0>((v5245 + v5196))) & 0x7))
  t583 = ((((((extract<7:0>(v4824) ^ 0x56) + 0x7c) >> 0x3) | extract<7:0>((v5245 + v5214))) + (((~(v5305) & ~(v5309)) == 1) ? 0x1 : 0x0)) & 0x7)
  t584 = extract<63:56>(v5705)
  t585 = extract<55:48>(v5705)
  t586 = extract<47:40>(v5705)
  t587 = extract<39:32>(v5705)
  t588 = extract<31:24>(v5704)
  t589 = extract<23:16>(v5704)
  t590 = extract<15:8>(v5704)
  t591 = extract<63:56>(v6022)
  t592 = extract<55:48>(v6022)
  t593 = extract<47:40>(v6022)
  t594 = extract<39:32>(v6022)
  t595 = extract<31:24>(v6022)
  t596 = extract<23:16>(v6022)
  t597 = extract<15:8>(v6022)
  t598 = extract<63:56>(v6041)
  t599 = extract<55:48>(v6041)
  t600 = extract<47:40>(v6041)
  t601 = extract<39:32>(v6041)
  t602 = extract<31:24>(v6041)
  t603 = extract<23:16>(v6041)
  t604 = extract<15:8>(v6041)
  t605 = extract<63:56>(v6056)
  t606 = extract<55:48>(v6056)
  t607 = extract<47:40>(v6056)
  t608 = extract<39:32>(v6056)
  t609 = extract<31:24>(v6056)
  t610 = extract<23:16>(v6056)
  t611 = extract<15:8>(v6056)
  t612 = (v6151 - v6158)
  t613 = (extract<31:0>(v6170) & extract<31:0>(v6098))
  t614 = extract<63:56>(v6173)
  t615 = extract<55:48>(v6173)
  t616 = extract<47:40>(v6173)
  t617 = extract<39:32>(v6173)
  t618 = extract<31:24>(v6172)
  t619 = extract<23:16>(v6172)
  t620 = extract<15:8>(v6172)
  t621 = extract<63:56>(v6301)
  t622 = extract<55:48>(v6301)
  t623 = extract<47:40>(v6301)
  t624 = extract<39:32>(v6301)
  t625 = extract<31:24>(v6301)
  t626 = extract<23:16>(v6301)
  t627 = extract<15:8>(v6301)
  t628 = extract<63:56>(v6586)
  t629 = extract<55:48>(v6586)
  t630 = extract<47:40>(v6586)
  t631 = extract<39:32>(v6586)
  t632 = extract<31:24>(v6586)
  t633 = extract<23:16>(v6586)
  t634 = extract<15:8>(v6586)
  t635 = (v6633 - v6640)
  t636 = (extract<31:0>(v6661) & extract<31:0>(v6527))
  t637 = extract<63:56>(v6664)
  t638 = extract<55:48>(v6664)
  t639 = extract<47:40>(v6664)
  t640 = extract<39:32>(v6664)
  t641 = extract<31:24>(v6663)
  t642 = extract<23:16>(v6663)
  t643 = extract<15:8>(v6663)
  t644 = extract<63:56>(v6958)
  t645 = extract<55:48>(v6958)
  t646 = extract<47:40>(v6958)
  t647 = extract<39:32>(v6958)
  t648 = extract<31:24>(v6958)
  t649 = extract<23:16>(v6958)
  t650 = extract<15:8>(v6958)
  t651 = extract<63:56>(v7180)
  t652 = extract<55:48>(v7180)
  t653 = extract<47:40>(v7180)
  t654 = extract<39:32>(v7180)
  t655 = extract<31:24>(v7180)
  t656 = extract<23:16>(v7180)
  t657 = extract<15:8>(v7180)
  t658 = extract<63:56>(v7486)
  t659 = extract<55:48>(v7486)
  t660 = extract<47:40>(v7486)
  t661 = extract<39:32>(v7486)
  t662 = extract<31:24>(v7486)
  t663 = extract<23:16>(v7486)
  t664 = extract<15:8>(v7486)
  t665 = extract<63:56>(v7663)
  t666 = extract<55:48>(v7663)
  t667 = extract<47:40>(v7663)
  t668 = extract<39:32>(v7663)
  t669 = extract<31:24>(v7663)
  t670 = extract<23:16>(v7663)
  t671 = extract<15:8>(v7663)
  t672 = extract<63:56>(v7715)
  t673 = extract<55:48>(v7715)
  t674 = extract<47:40>(v7715)
  t675 = extract<39:32>(v7715)
  t676 = extract<31:24>(v7715)
  t677 = extract<23:16>(v7715)
  t678 = extract<15:8>(v7715)
  t679 = extract<63:56>(v7821)
  t680 = extract<55:48>(v7821)
  t681 = extract<47:40>(v7821)
  t682 = extract<39:32>(v7821)
  t683 = extract<31:24>(v7821)
  t684 = extract<23:16>(v7821)
  t685 = extract<15:8>(v7821)
  t686 = (v7840 - v2878)
  t687 = (extract<31:0>(v7855) + zext<?>(v7849))
  t688 = extract<63:56>(v8025)
  t689 = extract<55:48>(v8025)
  t690 = extract<47:40>(v8025)
  t691 = extract<39:32>(v8025)
  t692 = extract<31:24>(v8025)
  t693 = extract<23:16>(v8025)
  t694 = extract<15:8>(v8025)
  t695 = extract<63:56>(v8154)
  t696 = extract<55:48>(v8154)
  t697 = extract<47:40>(v8154)
  t698 = extract<39:32>(v8154)
  t699 = extract<31:24>(v8154)
  t700 = extract<23:16>(v8154)
  t701 = extract<15:8>(v8154)
  t702 = extract<63:56>(v8265)
  t703 = extract<55:48>(v8265)
  t704 = extract<47:40>(v8265)
  t705 = extract<39:32>(v8265)
  t706 = extract<31:24>(v8265)
  t707 = extract<23:16>(v8265)
  t708 = extract<15:8>(v8265)
  t709 = extract<63:56>(v8414)
  t710 = extract<55:48>(v8414)
  t711 = extract<47:40>(v8414)
  t712 = extract<39:32>(v8414)
  t713 = extract<31:24>(v8414)
  t714 = extract<23:16>(v8414)
  t715 = extract<15:8>(v8414)
  t716 = extract<63:56>(v8702)
  t717 = extract<55:48>(v8702)
  t718 = extract<47:40>(v8702)
  t719 = extract<39:32>(v8702)
  t720 = extract<31:24>(v8702)
  t721 = extract<23:16>(v8702)
  t722 = extract<15:8>(v8702)
  t723 = extract<63:56>(v8686)
  t724 = extract<55:48>(v8686)
  t725 = extract<47:40>(v8686)
  t726 = extract<39:32>(v8686)
  t727 = extract<31:24>(v8686)
  t728 = extract<23:16>(v8686)
  t729 = extract<15:8>(v8686)
  t730 = extract<63:56>(v8718)
  t731 = extract<55:48>(v8718)
  t732 = extract<47:40>(v8718)
  t733 = extract<39:32>(v8718)
  t734 = extract<31:24>(v8718)
  t735 = extract<23:16>(v8718)
  t736 = extract<15:8>(v8718)
  t737 = extract<63:56>(v8716)
  t738 = extract<55:48>(v8716)
  t739 = extract<47:40>(v8716)
  t740 = extract<39:32>(v8716)
  t741 = extract<31:24>(v8716)
  t742 = extract<23:16>(v8716)
  t743 = extract<15:8>(v8716)
  t744 = extract<7:0>(v8949)
  t745 = (0x2 * extract<7:0>(v8949))
  t746 = (0x3 * extract<7:0>(v8949))
  t747 = (0x4 * extract<7:0>(v8949))
  t748 = (0x5 * extract<7:0>(v8949))
  t749 = (0x6 * extract<7:0>(v8949))
  t750 = (0x7 * extract<7:0>(v8949))
  t751 = (0x8 * extract<7:0>(v8949))
  t752 = (0x9 * extract<7:0>(v8949))
  t753 = (0xa * extract<7:0>(v8949))
  t754 = (0xb * extract<7:0>(v8949))
  t755 = (0xc * extract<7:0>(v8949))
  t756 = (0xd * extract<7:0>(v8949))
  t757 = (0xe * extract<7:0>(v8949))
  t758 = (0xf * extract<7:0>(v8949))
  t759 = (0x10 * extract<7:0>(v8949))
  t760 = (0x11 * extract<7:0>(v8949))
  t761 = (0x12 * extract<7:0>(v8949))
  t762 = (0x13 * extract<7:0>(v8949))
  t763 = (0x14 * extract<7:0>(v8949))
  t764 = (0x15 * extract<7:0>(v8949))
  t765 = (0x16 * extract<7:0>(v8949))
  t766 = (0x17 * extract<7:0>(v8949))
  t767 = (0x18 * extract<7:0>(v8949))
  t768 = (0x19 * extract<7:0>(v8949))
  t769 = (0x1a * extract<7:0>(v8949))
  t770 = (0x1b * extract<7:0>(v8949))
  t771 = (0x1c * extract<7:0>(v8949))
  t772 = (0x1d * extract<7:0>(v8949))
  t773 = (0x1e * extract<7:0>(v8949))
  t774 = (0x1f * extract<7:0>(v8949))
  t775 = (0x20 * extract<7:0>(v8949))
  t776 = (0x21 * extract<7:0>(v8949))
  t777 = (0x22 * extract<7:0>(v8949))
  t778 = (0x23 * extract<7:0>(v8949))
  t779 = (0x24 * extract<7:0>(v8949))
  t780 = (0x25 * extract<7:0>(v8949))
  t781 = (0x26 * extract<7:0>(v8949))
  t782 = (0x27 * extract<7:0>(v8949))
  t783 = (0x28 * extract<7:0>(v8949))
  t784 = (0x29 * extract<7:0>(v8949))
  t785 = (0x2a * extract<7:0>(v8949))
  t786 = (0x2b * extract<7:0>(v8949))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c0e9f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c31206: mov rbp, rsp
    rbp = v2796;

    // 0x140c31210: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140c3121f: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140c3122b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c3123a: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x140c3124c: mov rax, r8
    rax = v2831;

    // 0x140c3124f: and rax, rsi
    rax = t1;

    // 0x140c3125c: imul r14, rcx
    r14 = t2;

    // 0x140c31260: mov rcx, r14
    rcx = v2872;

    // 0x140c31263: and rcx, rsi
    rcx = t3;

    // 0x140c3126d: lea rcx, [r14 + r8]
    rcx = t4;

    // 0x140c31271: and rcx, rsi
    rcx = t5;

    // 0x140c31274: shr r8, 0x26
    r8 = t6;

    // 0x140c31278: mov rsi, r14
    rsi = v2872;

    // 0x140c3127b: shr rsi, 0x26
    rsi = t7;

    // 0x140c31282: adc r8d, esi
    r8 = t8;

    // 0x140c31285: mov r15, rsi
    r15 = v2914;

    // 0x140c3128f: shl r8, 0x26
    r8 = t9;

    // 0x140c31293: or r8, rcx
    r8 = t10;

    // 0x140c312c0: mov rdx, rcx
    rdx = v3007;

    // 0x140c312e1: mov rsi, r13
    rsi = v3024;

    // 0x140c31304: add rax, rcx
    rax = v3070;

    // 0x140c3130e: sub rcx, r8
    rcx = t11;

    // 0x140c31311: imul rcx, rdx
    rcx = v3088;

    // 0x140c3131c: mov rsi, rax
    rsi = v3078;

    // 0x140c31344: mov rdx, rsi
    rdx = v3155;

    // 0x140c3135e: setne bl
    rbx = t12;

    // 0x140c313a9: sete bl
    rbx = t13;

    // 0x140c313ac: and bl, sil
    rbx = t13;

    // 0x140c313fd: add rcx, qword ptr [r12 + 0x120]
    rcx = t14;

    // 0x140c31416: mov rdx, r11
    rdx = v2857;

    // 0x140c3144d: mov r11, r14
    r11 = v2872;

    // 0x140c31457: mov rax, r14
    rax = v2872;

    // 0x140c3145a: neg rax
    rax = t15;

    // 0x140c31467: and rax, r14
    rax = t16;

    // 0x140c3146a: mov rcx, rsi
    rcx = v3546;

    // 0x140c3146d: sub rcx, r11
    rcx = t17;

    // 0x140c31474: and rcx, r14
    rcx = t18;

    // 0x140c31481: adc esi, -1
    rsi = t19;

    // 0x140c31484: sub esi, r15d
    rsi = t20;

    // 0x140c31487: shl rsi, 0x26
    rsi = t21;

    // 0x140c3148b: or rsi, rcx
    rsi = t22;

    // 0x140c3148e: mov r14, rsi
    r14 = v3655;

    // 0x140c314a0: mov rdi, rax
    rdi = v3664;

    // 0x140c314a3: mov r9, rax
    r9 = v3664;

    // 0x140c314ad: mov rcx, rdi
    rcx = v3679;

    // 0x140c314b4: mov rax, rdi
    rax = v3679;

    // 0x140c314cb: mov r8, r9
    r8 = v3670;

    // 0x140c314d5: mov rcx, r8
    rcx = v3726;

    // 0x140c314dc: mov r10, r8
    r10 = v3726;

    // 0x140c31523: mov rsi, r9
    rsi = v3670;

    // 0x140c3152d: mov rcx, rsi
    rcx = v3839;

    // 0x140c31534: mov rdi, rsi
    rdi = v3839;

    // 0x140c31573: mov rsi, r9
    rsi = v3670;

    // 0x140c3157d: mov rcx, rsi
    rcx = v3948;

    // 0x140c31584: mov rdi, rsi
    rdi = v3948;

    // 0x140c315b5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140c315c4: mov rdi, rcx
    rdi = v4035;

    // 0x140c315c7: mov r10, rcx
    r10 = v4035;

    // 0x140c315ca: xor rdi, rax
    rdi = t23;

    // 0x140c315cd: imul rdi, rax
    rdi = t24;

    // 0x140c315d1: mov rcx, rdi
    rcx = v4050;

    // 0x140c315d4: shr rcx, 0x3c
    rcx = t25;

    // 0x140c315d8: mov rsi, rdi
    rsi = v4050;

    // 0x140c315db: shr rsi, 0x20
    rsi = t26;

    // 0x140c315df: shr rsi, cl
    rsi = t27;

    // 0x140c315ec: mov r9, r10
    r9 = v4041;

    // 0x140c315ef: xor r9, r8
    r9 = t28;

    // 0x140c315f2: imul r9, r8
    r9 = t29;

    // 0x140c315f6: mov rcx, r9
    rcx = v4090;

    // 0x140c315f9: shr rcx, 0x3c
    rcx = t30;

    // 0x140c315fd: mov r11, r9
    r11 = v4090;

    // 0x140c31600: shr r11, 0x20
    r11 = t31;

    // 0x140c31604: shr r11, cl
    r11 = t32;

    // 0x140c31607: xor rsi, rdi
    rsi = t33;

    // 0x140c3160a: imul rsi, rax
    rsi = t34;

    // 0x140c3160e: xor r11, r9
    r11 = t35;

    // 0x140c31611: imul r11, r8
    r11 = t36;

    // 0x140c31615: xor rsi, r11
    rsi = t37;

    // 0x140c31622: xor rax, rsi
    rax = t38;

    // 0x140c31636: mov rdi, r10
    rdi = v4041;

    // 0x140c31639: xor rdi, rsi
    rdi = t39;

    // 0x140c3163c: imul rdi, rsi
    rdi = t40;

    // 0x140c31640: mov rcx, rdi
    rcx = v4179;

    // 0x140c31643: shr rcx, 0x3c
    rcx = t41;

    // 0x140c31647: mov r8, rdi
    r8 = v4179;

    // 0x140c3164a: shr r8, 0x20
    r8 = t42;

    // 0x140c3164e: shr r8, cl
    r8 = t43;

    // 0x140c31651: xor r8, rdi
    r8 = t44;

    // 0x140c31654: imul r8, rsi
    r8 = t45;

    // 0x140c31658: xor r8, r11
    r8 = t46;

    // 0x140c3166c: xor rsi, r8
    rsi = t47;

    // 0x140c31679: mov rdi, r10
    rdi = v4041;

    // 0x140c3167c: xor rdi, r9
    rdi = t48;

    // 0x140c3167f: imul rdi, r9
    rdi = t49;

    // 0x140c31683: mov rcx, rdi
    rcx = v4257;

    // 0x140c31686: shr rcx, 0x3c
    rcx = t50;

    // 0x140c3168a: mov r8, rdi
    r8 = v4257;

    // 0x140c3168d: shr r8, 0x20
    r8 = t51;

    // 0x140c31691: shr r8, cl
    r8 = t52;

    // 0x140c31694: or rsi, rax
    rsi = t53;

    // 0x140c31697: xor r8, rdi
    r8 = t54;

    // 0x140c3169a: imul r8, r9
    r8 = t55;

    // 0x140c3169e: xor r8, r11
    r8 = t56;

    // 0x140c316ab: xor rax, r8
    rax = t57;

    // 0x140c316bd: or rax, rsi
    rax = t58;

    // 0x140c316c0: sete cl
    rcx = t59;

    // 0x140c316c3: mov r10, rcx
    r10 = v4351;

    // 0x140c316c6: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x140c316d8: mov rsi, rcx
    rsi = v4355;

    // 0x140c316db: mov rdx, rcx
    rdx = v4355;

    // 0x140c316e5: mov rcx, rsi
    rcx = v4370;

    // 0x140c316ec: mov r11, rsi
    r11 = v4370;

    // 0x140c31700: mov r8, rdx
    r8 = v4361;

    // 0x140c3170a: mov rcx, r8
    rcx = v4410;

    // 0x140c31711: mov r9, r8
    r9 = v4410;

    // 0x140c31718: shr r9, cl
    r9 = v4425;

    // 0x140c3174a: mov rdi, rdx
    rdi = v4361;

    // 0x140c31754: mov rcx, rdi
    rcx = v4499;

    // 0x140c3175b: mov r8, rdi
    r8 = v4499;

    // 0x140c317a4: mov rdi, rdx
    rdi = v4361;

    // 0x140c317ae: mov rcx, rdi
    rcx = v4613;

    // 0x140c317b5: mov r8, rdi
    r8 = v4613;

    // 0x140c317ec: mov rdi, r14
    rdi = v3662;

    // 0x140c317ef: xor rdi, rsi
    rdi = t60;

    // 0x140c317f2: imul rdi, rsi
    rdi = t61;

    // 0x140c317f6: mov rcx, rdi
    rcx = v4708;

    // 0x140c317f9: shr rcx, 0x3c
    rcx = t62;

    // 0x140c317fd: mov r8, rdi
    r8 = v4708;

    // 0x140c31800: shr r8, 0x20
    r8 = t63;

    // 0x140c31804: shr r8, cl
    r8 = t64;

    // 0x140c3180c: mov r11, rdx
    r11 = v4739;

    // 0x140c31816: xor r8, rdi
    r8 = t65;

    // 0x140c31819: imul r8, rsi
    r8 = t66;

    // 0x140c31827: mov rsi, r14
    rsi = v3662;

    // 0x140c3182a: xor rsi, rax
    rsi = t67;

    // 0x140c3182d: imul rsi, rax
    rsi = t68;

    // 0x140c31831: mov rcx, rsi
    rcx = v4781;

    // 0x140c31834: shr rcx, 0x3c
    rcx = t69;

    // 0x140c31838: mov r9, rsi
    r9 = v4781;

    // 0x140c3183b: shr r9, 0x20
    r9 = t70;

    // 0x140c3183f: shr r9, cl
    r9 = t71;

    // 0x140c31842: xor r9, rsi
    r9 = t72;

    // 0x140c31845: imul r9, rax
    r9 = t73;

    // 0x140c31849: mov edi, r9d
    rdi = t74;

    // 0x140c3184c: xor edi, r8d
    rdi = t75;

    // 0x140c3184f: xor r9, r8
    r9 = t76;

    // 0x140c3185c: xor rax, r9
    rax = t77;

    // 0x140c31869: add rsi, rax
    rsi = t78;

    // 0x140c3186c: mov rax, rsi
    rax = v4850;

    // 0x140c31874: and rax, rcx
    rax = t79;

    // 0x140c31880: shr rsi, 0x13
    rsi = t80;

    // 0x140c31884: and rsi, rcx
    rsi = t81;

    // 0x140c31891: add rsi, r13
    rsi = v4873;

    // 0x140c31898: add rsi, rax
    rsi = v4869;

    // 0x140c3189b: mov eax, edi
    rax = t75;

    // 0x140c3189d: xor eax, 0xd53bab69
    rax = t82;

    // 0x140c318ad: lea edx, [rsi + rax]
    rdx = t82;

    // 0x140c318b0: add edx, 0x32c45f9b
    rdx = t83;

    // 0x140c318b6: and edx, r8d
    rdx = t84;

    // 0x140c318b9: or r11, r10
    r11 = v4575;

    // 0x140c318c9: add eax, 0x32c45f9b
    rax = t85;

    // 0x140c318ce: shr eax, 0x15
    rax = t86;

    // 0x140c318d7: adc si, ax
    rsi = t87;

    // 0x140c318e0: and r14d, esi
    r14 = t88;

    // 0x140c318e3: shl esi, 0x15
    rsi = t89;

    // 0x140c318e6: or esi, edx
    rsi = t90;

    // 0x140c318f3: mov r12d, edi
    r12 = t75;

    // 0x140c318f6: xor r12b, 0xc6
    r12 = t91;

    // 0x140c318fa: add r12b, 0xd2
    r12 = t92;

    // 0x140c318fe: xor dil, 0x56
    rdi = t93;

    // 0x140c31902: add dil, 0x7c
    rdi = t94;

    // 0x140c31906: mov edx, r14d
    rdx = t88;

    // 0x140c31909: shr edx, 7
    rdx = t95;

    // 0x140c3190c: mov eax, edx
    rax = t95;

    // 0x140c3190e: add dl, r12b
    rdx = t96;

    // 0x140c31911: mov ecx, edx
    rcx = t97;

    // 0x140c31913: lea r11d, [rdx + rdi]
    r11 = t98;

    // 0x140c31917: or dl, dil
    rdx = t99;

    // 0x140c3191a: mov r13d, r11d
    r13 = t98;

    // 0x140c3191d: sub r11b, dl
    r11 = t100;

    // 0x140c31920: mov ebx, edi
    rbx = t101;

    // 0x140c31922: and bl, 7
    rbx = t102;

    // 0x140c31925: and al, 7
    rax = t103;

    // 0x140c31927: and cl, 7
    rcx = t104;

    // 0x140c3192a: and r13b, 7
    r13 = t105;

    // 0x140c3192e: mov esi, r12d
    rsi = t106;

    // 0x140c31931: shr sil, 3
    rsi = t107;

    // 0x140c31935: mov edx, edi
    rdx = t108;

    // 0x140c31937: shr dl, 3
    rdx = t109;

    // 0x140c3193a: mov r15d, edx
    r15 = t110;

    // 0x140c3193d: and r15b, 7
    r15 = t111;

    // 0x140c31941: shr r14d, 0xa
    r14 = t112;

    // 0x140c31947: seta al
    rax = t113;

    // 0x140c31950: seta r10b
    r10 = t114;

    // 0x140c31954: add sil, al
    rsi = t115;

    // 0x140c31957: lea eax, [rsi + rdx]
    rax = t116;

    // 0x140c3195a: lea ecx, [r10 + r14]
    rcx = t117;

    // 0x140c3195e: add cl, al
    rcx = t118;

    // 0x140c31960: mov r9d, ecx
    r9 = t119;

    // 0x140c31963: and r9b, 7
    r9 = t120;

    // 0x140c31967: lea eax, [rsi + r14]
    rax = t121;

    // 0x140c3196b: mov ebx, eax
    rbx = t121;

    // 0x140c3196d: and bl, 7
    rbx = t122;

    // 0x140c31970: or dl, al
    rdx = t123;

    // 0x140c31972: and r11b, 7
    r11 = t124;

    // 0x140c31979: seta r8b
    r8 = t125;

    // 0x140c31981: add dl, r8b
    rdx = t126;

    // 0x140c31984: sub cl, dl
    rcx = t127;

    // 0x140c31986: mov r8d, ecx
    r8 = t128;

    // 0x140c31989: shl cl, 3
    rcx = t129;

    // 0x140c3198c: or cl, r11b
    rcx = t130;

    // 0x140c3198f: and r8b, 7
    r8 = t131;

    // 0x140c31993: shr dil, 6
    rdi = t132;

    // 0x140c31997: shr r12b, 6
    r12 = t133;

    // 0x140c3199e: seta bl
    rbx = t134;

    // 0x140c319a5: sete sil
    rsi = t135;

    // 0x140c319a9: and sil, byte ptr [rbp - 0x38]
    rsi = t136;

    // 0x140c319ad: or sil, bl
    rsi = t137;

    // 0x140c319b3: seta bl
    rbx = t138;

    // 0x140c319b6: add al, r10b
    rax = t139;

    // 0x140c319bb: sete r11b
    r11 = t140;

    // 0x140c319bf: and r11b, r10b
    r11 = t141;

    // 0x140c319c2: or r11b, bl
    r11 = t142;

    // 0x140c319c5: add sil, r12b
    rsi = t143;

    // 0x140c319c8: mov r12d, esi
    r12 = t144;

    // 0x140c319cb: or r12b, dil
    r12 = t145;

    // 0x140c319d1: seta r9b
    r9 = t146;

    // 0x140c319d8: sete dl
    rdx = t147;

    // 0x140c319db: add sil, dil
    rsi = t148;

    // 0x140c319de: mov rax, qword ptr [rbp - 0x68]
    rax = v3804;

    // 0x140c319e6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3924;

    // 0x140c319f5: or rdi, rax
    rdi = v5501;

    // 0x140c319f8: or rdi, qword ptr [rbp - 0xc0]
    rdi = v5521;

    // 0x140c31a09: imul rax, rdi
    rax = v5535;

    // 0x140c31a1a: mov r14, rdi
    r14 = v5543;

    // 0x140c31a1d: mov bl, byte ptr [rbp - 0x10]
    rbx = t149;

    // 0x140c31a20: or bl, byte ptr [rbp - 0x50]
    rbx = t150;

    // 0x140c31a2a: mov rax, r8
    rax = v5562;

    // 0x140c31a2d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3469;

    // 0x140c31a31: sub rax, rdi
    rax = t151;

    // 0x140c31a3e: add r13, rax
    r13 = t152;

    // 0x140c31a48: add r13, rdi
    r13 = v5566;

    // 0x140c31a4b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3510;

    // 0x140c31a66: add r10, rdi
    r10 = v5600;

    // 0x140c31a6d: and dl, byte ptr [rbp - 0x40]
    rdx = t153;

    // 0x140c31a70: or dl, r9b
    rdx = t154;

    // 0x140c31a73: add dl, r12b
    rdx = t155;

    // 0x140c31a76: add sil, r11b
    rsi = t156;

    // 0x140c31a79: sub sil, dl
    rsi = t157;

    // 0x140c31a7c: shl sil, 6
    rsi = t158;

    // 0x140c31a80: and cl, 0x3f
    rcx = t159;

    // 0x140c31a86: mov rax, qword ptr [rbp - 0x28]
    rax = v5048;

    // 0x140c31a8a: shr eax, cl
    rax = t160;

    // 0x140c31a8c: mov rbx, rax
    rbx = v5705;

    // 0x140c31a9d: mov r11, qword ptr [rbp - 0x78]
    r11 = v2831;

    // 0x140c31aa1: mov rdx, r11
    rdx = v5727;

    // 0x140c31aa4: xor rdx, rax
    rdx = t161;

    // 0x140c31aa7: imul rdx, rax
    rdx = t162;

    // 0x140c31aab: mov rcx, rdx
    rcx = v5738;

    // 0x140c31aae: shr rcx, 0x3c
    rcx = t163;

    // 0x140c31ab2: mov rdi, rdx
    rdi = v5738;

    // 0x140c31ab5: shr rdi, 0x20
    rdi = t164;

    // 0x140c31ab9: shr rdi, cl
    rdi = t165;

    // 0x140c31aca: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x140c31ad1: mov rsi, qword ptr [r15 + 0xc0]
    rsi = v2390;

    // 0x140c31af3: xor rdi, rdx
    rdi = t166;

    // 0x140c31af6: imul rdi, rax
    rdi = t167;

    // 0x140c31b04: mov rsi, r11
    rsi = v5727;

    // 0x140c31b07: xor rsi, rdx
    rsi = t168;

    // 0x140c31b0a: imul rsi, rdx
    rsi = t169;

    // 0x140c31b0e: mov rcx, rsi
    rcx = v5842;

    // 0x140c31b11: shr rcx, 0x3c
    rcx = t170;

    // 0x140c31b15: mov rax, rsi
    rax = v5842;

    // 0x140c31b18: shr rax, 0x20
    rax = t171;

    // 0x140c31b1c: shr rax, cl
    rax = t172;

    // 0x140c31b29: mov r9, r11
    r9 = v5727;

    // 0x140c31b2c: xor r9, r8
    r9 = t173;

    // 0x140c31b2f: imul r9, r8
    r9 = t174;

    // 0x140c31b33: mov rcx, r9
    rcx = v5882;

    // 0x140c31b36: shr rcx, 0x3c
    rcx = t175;

    // 0x140c31b3a: mov r10, r9
    r10 = v5882;

    // 0x140c31b3d: shr r10, 0x20
    r10 = t176;

    // 0x140c31b41: shr r10, cl
    r10 = t177;

    // 0x140c31b44: xor rax, rsi
    rax = t178;

    // 0x140c31b47: imul rax, rdx
    rax = t179;

    // 0x140c31b4b: xor r10, r9
    r10 = t180;

    // 0x140c31b4e: imul r10, r8
    r10 = t181;

    // 0x140c31b52: xor r10, rax
    r10 = t182;

    // 0x140c31b5f: xor rsi, r10
    rsi = t183;

    // 0x140c31b6c: mov r8, r11
    r8 = v5727;

    // 0x140c31b6f: xor r8, rdx
    r8 = t184;

    // 0x140c31b72: imul r8, rdx
    r8 = t185;

    // 0x140c31b76: mov rcx, r8
    rcx = v5960;

    // 0x140c31b79: shr rcx, 0x3c
    rcx = t186;

    // 0x140c31b7d: mov r9, r8
    r9 = v5960;

    // 0x140c31b80: shr r9, 0x20
    r9 = t187;

    // 0x140c31b84: shr r9, cl
    r9 = t188;

    // 0x140c31b87: xor r9, r8
    r9 = t189;

    // 0x140c31b8a: imul r9, rdx
    r9 = t190;

    // 0x140c31b8e: xor r9, rax
    r9 = t191;

    // 0x140c31b9b: xor rcx, r9
    rcx = t192;

    // 0x140c31ba8: imul rdx, rbx
    rdx = t193;

    // 0x140c31bac: add rdx, qword ptr [r15 + 0x108]
    rdx = v6018;

    // 0x140c31bb7: imul r14, qword ptr [r15 + 0x150]
    r14 = v2403;

    // 0x140c31bc3: xor rdi, rax
    rdi = t194;

    // 0x140c31bd4: add rdx, rdi
    rdx = t195;

    // 0x140c31bd9: or rcx, rsi
    rcx = t196;

    // 0x140c31bdc: sete bl
    rbx = t197;

    // 0x140c31be9: mov r9, r11
    r9 = v5727;

    // 0x140c31bec: xor r9, rsi
    r9 = t198;

    // 0x140c31bef: imul r9, rsi
    r9 = t199;

    // 0x140c31bf3: mov rcx, r9
    rcx = v6111;

    // 0x140c31bf6: shr rcx, 0x3c
    rcx = t200;

    // 0x140c31bfa: mov r8, r9
    r8 = v6111;

    // 0x140c31bfd: shr r8, 0x20
    r8 = t201;

    // 0x140c31c01: shr r8, cl
    r8 = t202;

    // 0x140c31c04: xor r8, r9
    r8 = t203;

    // 0x140c31c07: imul r8, rsi
    r8 = t204;

    // 0x140c31c0b: xor r8, rax
    r8 = t205;

    // 0x140c31c20: sete al
    rax = t206;

    // 0x140c31c23: and eax, ebx
    rax = t207;

    // 0x140c31c25: mov r10, rax
    r10 = v6173;

    // 0x140c31c39: mov r14, qword ptr [rbp - 0x30]
    r14 = v3662;

    // 0x140c31c3d: mov r8, r14
    r8 = v6195;

    // 0x140c31c40: xor r8, rsi
    r8 = t208;

    // 0x140c31c43: imul r8, rsi
    r8 = t209;

    // 0x140c31c47: mov rcx, r8
    rcx = v6206;

    // 0x140c31c4a: shr rcx, 0x3c
    rcx = t210;

    // 0x140c31c4e: mov rax, r8
    rax = v6206;

    // 0x140c31c51: shr rax, 0x20
    rax = t211;

    // 0x140c31c55: shr rax, cl
    rax = t212;

    // 0x140c31c58: xor rax, r8
    rax = t213;

    // 0x140c31c65: mov r9, r14
    r9 = v6195;

    // 0x140c31c68: xor r9, r8
    r9 = t214;

    // 0x140c31c6b: imul r9, r8
    r9 = t215;

    // 0x140c31c6f: mov rcx, r9
    rcx = v6253;

    // 0x140c31c72: shr rcx, 0x3c
    rcx = t216;

    // 0x140c31c76: mov rdi, r9
    rdi = v6253;

    // 0x140c31c79: shr rdi, 0x20
    rdi = t217;

    // 0x140c31c7d: shr rdi, cl
    rdi = t218;

    // 0x140c31c80: imul rax, rsi
    rax = t219;

    // 0x140c31c84: xor rdi, r9
    rdi = t220;

    // 0x140c31c87: imul rdi, r8
    rdi = t221;

    // 0x140c31c8b: imul rdx, r10
    rdx = t222;

    // 0x140c31c8f: xor rdi, rax
    rdi = t223;

    // 0x140c31c96: mov rsi, rdi
    rsi = v6301;

    // 0x140c31c99: sub rsi, rdx
    rsi = t224;

    // 0x140c31ca6: mov r10, r14
    r10 = v6195;

    // 0x140c31ca9: xor r10, r8
    r10 = t225;

    // 0x140c31cac: imul r10, r8
    r10 = t226;

    // 0x140c31cb0: mov rcx, r10
    rcx = v6340;

    // 0x140c31cb3: shr rcx, 0x3c
    rcx = t227;

    // 0x140c31cb7: mov r11, r10
    r11 = v6340;

    // 0x140c31cba: shr r11, 0x20
    r11 = t228;

    // 0x140c31cbe: shr r11, cl
    r11 = t229;

    // 0x140c31ccb: add rbx, rsi
    rbx = t230;

    // 0x140c31cce: xor r11, r10
    r11 = t231;

    // 0x140c31cd1: imul r11, r8
    r11 = t232;

    // 0x140c31cd5: xor r11, rax
    r11 = t233;

    // 0x140c31ce4: xor r8, r11
    r8 = t234;

    // 0x140c31ce7: setne cl
    rcx = t235;

    // 0x140c31cfb: mov r10, r14
    r10 = v6195;

    // 0x140c31cfe: xor r10, rsi
    r10 = t236;

    // 0x140c31d01: imul r10, rsi
    r10 = t237;

    // 0x140c31d05: mov rcx, r10
    rcx = v6437;

    // 0x140c31d08: shr rcx, 0x3c
    rcx = t238;

    // 0x140c31d0c: mov r11, r10
    r11 = v6437;

    // 0x140c31d0f: shr r11, 0x20
    r11 = t239;

    // 0x140c31d13: shr r11, cl
    r11 = t240;

    // 0x140c31d16: xor r11, r10
    r11 = t241;

    // 0x140c31d19: imul r11, rsi
    r11 = t242;

    // 0x140c31d1d: xor r11, rax
    r11 = t243;

    // 0x140c31d2c: xor rcx, r11
    rcx = t244;

    // 0x140c31d2f: setne sil
    rsi = t245;

    // 0x140c31d3c: or rcx, r8
    rcx = t246;

    // 0x140c31d3f: sete sil
    rsi = t247;

    // 0x140c31d43: mov r9, r14
    r9 = v6195;

    // 0x140c31d50: xor r9, rdi
    r9 = t248;

    // 0x140c31d53: imul r9, rdi
    r9 = t249;

    // 0x140c31d57: mov rcx, r9
    rcx = v6540;

    // 0x140c31d5a: shr rcx, 0x3c
    rcx = t250;

    // 0x140c31d5e: mov r8, r9
    r8 = v6540;

    // 0x140c31d61: mov r11, r9
    r11 = v6540;

    // 0x140c31d64: shr r8, 0x20
    r8 = t251;

    // 0x140c31d68: shr r8, cl
    r8 = t252;

    // 0x140c31d6b: mov r14, qword ptr [r15]
    r14 = v2710;

    // 0x140c31d72: mov r12, qword ptr [r15 + 8]
    r12 = v2048;

    // 0x140c31d76: mov r9, qword ptr [r15 + 0x50]
    r9 = v2054;

    // 0x140c31d81: mov r9, qword ptr [r15 + 0x198]
    r9 = v2729;

    // 0x140c31d8c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2958;

    // 0x140c31d93: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3096;

    // 0x140c31da5: xor r8, r11
    r8 = t253;

    // 0x140c31da8: imul r8, rdi
    r8 = t254;

    // 0x140c31dac: xor r8, rax
    r8 = t255;

    // 0x140c31dbf: setne r15b
    r15 = t256;

    // 0x140c31dc8: sete al
    rax = t257;

    // 0x140c31dcb: and eax, esi
    rax = t258;

    // 0x140c31dd1: imul rbx, rax
    rbx = t259;

    // 0x140c31dd5: add rbx, rdx
    rbx = t260;

    // 0x140c31dd8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3906;

    // 0x140c31de3: mov rax, qword ptr [rbp - 0x18]
    rax = v2857;

    // 0x140c31dea: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3007;

    // 0x140c31dfe: sub r10, rbx
    r10 = t261;

    // 0x140c31e01: imul r10, rax
    r10 = v6731;

    // 0x140c31e20: mov rdi, rsi
    rdi = v6761;

    // 0x140c31e2d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3670;

    // 0x140c31e3b: mov rcx, rsi
    rcx = v6776;

    // 0x140c31e42: mov r8, rsi
    r8 = v6776;

    // 0x140c31e4c: mov rcx, rdi
    rcx = v6763;

    // 0x140c31e66: mov rax, r8
    rax = v6825;

    // 0x140c31e69: sub rax, rbx
    rax = t262;

    // 0x140c31e6c: sub rax, r10
    rax = t263;

    // 0x140c31e79: add r8, rax
    r8 = t264;

    // 0x140c31e80: mov r13, rcx
    r13 = v6807;

    // 0x140c31e83: lea r9, [rbx + r14]
    r9 = t265;

    // 0x140c31e87: lea rax, [r10 + r8]
    rax = v6739;

    // 0x140c31e8b: add r9, rax
    r9 = t266;

    // 0x140c31e8e: add rax, rbx
    rax = t267;

    // 0x140c31e9b: sub rdi, rax
    rdi = t268;

    // 0x140c31ea8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4041;

    // 0x140c31eaf: xor rdx, rax
    rdx = t269;

    // 0x140c31eb2: imul rdx, rax
    rdx = t270;

    // 0x140c31eb6: mov rcx, rdx
    rcx = v6918;

    // 0x140c31eb9: shr rcx, 0x3c
    rcx = t271;

    // 0x140c31ebd: mov rsi, rdx
    rsi = v6918;

    // 0x140c31ec0: shr rsi, 0x20
    rsi = t272;

    // 0x140c31ec4: shr rsi, cl
    rsi = t273;

    // 0x140c31ec7: xor rsi, rdx
    rsi = t274;

    // 0x140c31eca: imul rsi, rax
    rsi = t275;

    // 0x140c31ece: xor rsi, qword ptr [rbp - 0x110]
    rsi = t276;

    // 0x140c31ee8: mov rcx, rsi
    rcx = v6958;

    // 0x140c31eeb: sub rcx, rbx
    rcx = t277;

    // 0x140c31eee: sub rcx, r10
    rcx = t278;

    // 0x140c31ef1: sub rcx, r8
    rcx = v7003;

    // 0x140c31ef4: sub rcx, rdi
    rcx = v7011;

    // 0x140c31f01: add rsi, rcx
    rsi = t279;

    // 0x140c31f0e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4361;

    // 0x140c31f1c: mov rcx, rdx
    rcx = v7048;

    // 0x140c31f23: mov rax, rdx
    rax = v7048;

    // 0x140c31f42: sub rax, rbx
    rax = t280;

    // 0x140c31f45: sub rax, r10
    rax = t281;

    // 0x140c31f48: sub rax, r8
    rax = v7114;

    // 0x140c31f4b: add r9, rdi
    r9 = v6881;

    // 0x140c31f4e: sub rax, rdi
    rax = v7122;

    // 0x140c31f59: add r9, rsi
    r9 = v7130;

    // 0x140c31f5c: sub rax, rsi
    rax = v7138;

    // 0x140c31f69: add rcx, rax
    rcx = t282;

    // 0x140c31f74: add rcx, r9
    rcx = v7150;

    // 0x140c31f88: mov rsi, r11
    rsi = v6759;

    // 0x140c31f8e: add rsi, rsi
    rsi = v7203;

    // 0x140c31f91: add rax, r11
    rax = v7199;

    // 0x140c31f94: mov rdx, rax
    rdx = v7218;

    // 0x140c31f97: sub rax, rsi
    rax = v7218;

    // 0x140c31fa4: mov rdi, r11
    rdi = v6759;

    // 0x140c31fb0: mov rsi, r11
    rsi = v6759;

    // 0x140c31fdd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5624;

    // 0x140c31fe1: mov r8, qword ptr [rbp - 0x38]
    r8 = v5801;

    // 0x140c31ff5: sub rax, r12
    rax = t283;

    // 0x140c31ff8: add rax, rsi
    rax = t284;

    // 0x140c31ffb: mov r10, qword ptr [rbp - 0x18]
    r10 = v6711;

    // 0x140c31fff: imul rax, r10
    rax = v7372;

    // 0x140c3200d: imul rdx, r12
    rdx = t285;

    // 0x140c32011: sub rdx, rax
    rdx = t286;

    // 0x140c32018: add rdx, rax
    rdx = v7382;

    // 0x140c3201b: mov al, byte ptr [rbp - 0x80]
    rax = t287;

    // 0x140c3201e: not al
    rax = t288;

    // 0x140c32026: or rax, qword ptr [rbp - 0x68]
    rax = v5508;

    // 0x140c3202a: add r12, rdx
    r12 = t289;

    // 0x140c3202d: or rax, r13
    rax = v6875;

    // 0x140c32037: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4960;

    // 0x140c3203e: or rax, rsi
    rax = v7458;

    // 0x140c32041: or rsi, qword ptr [rbp - 0x20]
    rsi = v6976;

    // 0x140c32045: neg rdx
    rdx = t290;

    // 0x140c3204c: add rdx, r12
    rdx = v7432;

    // 0x140c3204f: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x140c3205d: mov r9, qword ptr [rbp - 0x150]
    r9 = v2818;

    // 0x140c32064: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6586;

    // 0x140c3206b: sub rcx, r9
    rcx = v7520;

    // 0x140c32072: add rax, r9
    rax = v7518;

    // 0x140c32083: mov rax, qword ptr [rbp - 0x130]
    rax = v3369;

    // 0x140c3209c: mov rax, qword ptr [rbp - 0xe0]
    rax = v3024;

    // 0x140c320a3: add rax, rdi
    rax = v7563;

    // 0x140c320a6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6173;

    // 0x140c320ad: imul rax, rcx
    rax = t291;

    // 0x140c320b1: add rdx, rax
    rdx = t292;

    // 0x140c320b4: sub rdi, rax
    rdi = t293;

    // 0x140c320c1: imul r8, qword ptr [rbp - 0x28]
    r8 = t294;

    // 0x140c320c6: mov rax, r10
    rax = v7380;

    // 0x140c320c9: or rax, r13
    rax = v7605;

    // 0x140c320cc: or rax, rsi
    rax = v7607;

    // 0x140c320cf: add r8, rdi
    r8 = t295;

    // 0x140c320d2: add rdi, r9
    rdi = v7591;

    // 0x140c320d5: mov r11, qword ptr [rbp - 0x30]
    r11 = v6664;

    // 0x140c320d9: imul r8, r11
    r8 = t296;

    // 0x140c320dd: add rdx, r8
    rdx = t297;

    // 0x140c320e0: sub rdi, r8
    rdi = t298;

    // 0x140c320e3: imul rdi, rax
    rdi = v7651;

    // 0x140c320e7: add rdi, rdx
    rdi = t299;

    // 0x140c320fb: imul rdx, qword ptr [rbp - 0x40]
    rdx = t300;

    // 0x140c32100: or r15, qword ptr [rbp - 0xf0]
    r15 = t301;

    // 0x140c32107: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6413;

    // 0x140c3210e: or rsi, rax
    rsi = t302;

    // 0x140c32111: or r15, rsi
    r15 = t303;

    // 0x140c32114: imul r15, qword ptr [rbp - 0x50]
    r15 = t304;

    // 0x140c32119: add r15, rdx
    r15 = t305;

    // 0x140c32123: mov rdx, rcx
    rdx = v7577;

    // 0x140c32126: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3529;

    // 0x140c3213f: add rsi, rdi
    rsi = v7736;

    // 0x140c32142: mov r8, rsi
    r8 = v7748;

    // 0x140c32161: add rsi, rdi
    rsi = v7766;

    // 0x140c32168: add r8, rsi
    r8 = v7778;

    // 0x140c3216b: sub rdi, rsi
    rdi = v7766;

    // 0x140c32172: add rdi, r8
    rdi = v7782;

    // 0x140c3217c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6041;

    // 0x140c32187: mov r8, qword ptr [rbp - 0x148]
    r8 = v2872;

    // 0x140c3218e: lea rdx, [r8 + 1]
    rdx = t306;

    // 0x140c3219c: and rdx, rsi
    rdx = t307;

    // 0x140c321a6: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2914;

    // 0x140c321ad: adc esi, 0
    rsi = t308;

    // 0x140c321b0: shl rsi, 0x26
    rsi = t309;

    // 0x140c321b4: or rsi, rdx
    rsi = t310;

    // 0x140c321c1: imul rdx, rsi
    rdx = t311;

    // 0x140c321c5: mov rdi, rsi
    rdi = v7873;

    // 0x140c321d2: imul rsi, rdi
    rsi = t312;

    // 0x140c321e4: add rdi, qword ptr [rbp - 0x70]
    rdi = t313;

    // 0x140c321f2: add r12, qword ptr [rbp - 0x60]
    r12 = t314;

    // 0x140c321f6: add r8, rsi
    r8 = t315;

    // 0x140c321f9: mov r15, r8
    r15 = v7922;

    // 0x140c321fc: imul rdi, rcx
    rdi = t316;

    // 0x140c3220a: sub r9, rdi
    r9 = t317;

    // 0x140c3220d: imul r9, r11
    r9 = t318;

    // 0x140c3221b: imul r8, r11
    r8 = t319;

    // 0x140c32229: imul r13, r11
    r13 = t320;

    // 0x140c3222d: imul r12, r11
    r12 = t321;

    // 0x140c3223b: imul rbx, rcx
    rbx = t322;

    // 0x140c32249: add r10, rbx
    r10 = t323;

    // 0x140c3224c: imul r10, r11
    r10 = t324;

    // 0x140c32250: or r11, rcx
    r11 = t325;

    // 0x140c32253: imul r11, r15
    r11 = t326;

    // 0x140c32257: add rsi, qword ptr [rbp - 0x160]
    rsi = t327;

    // 0x140c3225e: add rdx, r11
    rdx = t328;

    // 0x140c32261: sub rsi, r11
    rsi = t329;

    // 0x140c32264: imul rsi, rax
    rsi = v8013;

    // 0x140c32268: add rsi, rdx
    rsi = t330;

    // 0x140c32272: add r9, rdi
    r9 = t331;

    // 0x140c3227f: sub rax, r9
    rax = t332;

    // 0x140c32282: mov r15, qword ptr [rbp - 0x88]
    r15 = v6875;

    // 0x140c3228d: add rax, r9
    rax = v8044;

    // 0x140c32290: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6599;

    // 0x140c32294: sub rsi, rax
    rsi = t333;

    // 0x140c322a1: add rdx, rsi
    rdx = t334;

    // 0x140c322a4: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4575;

    // 0x140c322af: mov rsi, rax
    rsi = v8068;

    // 0x140c322b2: neg rsi
    rsi = t335;

    // 0x140c322b5: sub rsi, rdx
    rsi = v8104;

    // 0x140c322c2: add rdi, rsi
    rdi = t336;

    // 0x140c322c5: add rdx, rax
    rdx = v8068;

    // 0x140c322d2: add rax, rdx
    rax = t337;

    // 0x140c322d5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4739;

    // 0x140c322e0: add rax, rdi
    rax = v8140;

    // 0x140c32305: add rdx, r13
    rdx = t338;

    // 0x140c3230c: sub r13, rdx
    r13 = v7958;

    // 0x140c3230f: add rax, r13
    rax = t339;

    // 0x140c32316: sub r13, rax
    r13 = v8197;

    // 0x140c32323: add rsi, r13
    rsi = t340;

    // 0x140c32326: add rdx, r8
    rdx = v7952;

    // 0x140c32329: add rdx, rax
    rdx = v8235;

    // 0x140c32336: add rax, rdx
    rax = t341;

    // 0x140c3233d: add rax, rsi
    rax = v8253;

    // 0x140c32347: mov rax, qword ptr [rbp - 0xb0]
    rax = v6825;

    // 0x140c3234e: sub rax, r12
    rax = t342;

    // 0x140c3235b: add rdx, rax
    rdx = t343;

    // 0x140c32362: add rdx, r12
    rdx = v7962;

    // 0x140c3236f: add rsi, qword ptr [rbp - 0xa0]
    rsi = t344;

    // 0x140c32380: imul rax, rcx
    rax = t345;

    // 0x140c32384: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5778;

    // 0x140c3238b: add rax, rdi
    rax = t346;

    // 0x140c3238e: sub rdi, rdx
    rdi = t347;

    // 0x140c32391: add rsi, rdi
    rsi = t348;

    // 0x140c32398: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6571;

    // 0x140c3239c: lea rdi, [rsi + rcx]
    rdi = v8362;

    // 0x140c323a0: add rdi, rdx
    rdi = t349;

    // 0x140c323ad: sub r8, rdi
    r8 = t350;

    // 0x140c323b0: add rdx, rcx
    rdx = t351;

    // 0x140c323b3: add rdx, rsi
    rdx = v8384;

    // 0x140c323c0: add rsi, rdx
    rsi = t352;

    // 0x140c323c7: add rsi, r8
    rsi = v8402;

    // 0x140c323ec: sub rbx, r10
    rbx = t353;

    // 0x140c323f9: add rdx, rbx
    rdx = t354;

    // 0x140c323fc: imul rdx, qword ptr [rbp - 0x18]
    rdx = v8472;

    // 0x140c32401: sub rbx, rdx
    rbx = t355;

    // 0x140c3240e: add rsi, rbx
    rsi = t356;

    // 0x140c32415: sub rbx, rsi
    rbx = v8484;

    // 0x140c32422: add rdi, rbx
    rdi = t357;

    // 0x140c3242a: sub rbx, rdi
    rbx = v8506;

    // 0x140c32437: add r8, rbx
    r8 = t358;

    // 0x140c3243e: sub rbx, r8
    rbx = v8528;

    // 0x140c3244b: add r9, rbx
    r9 = t359;

    // 0x140c32452: add rax, r10
    rax = t360;

    // 0x140c32455: add rax, rdx
    rax = t361;

    // 0x140c32458: add rax, rsi
    rax = v8580;

    // 0x140c3245b: add rax, rdi
    rax = v8588;

    // 0x140c3245e: add rax, r8
    rax = v8596;

    // 0x140c32461: add rax, r9
    rax = v8604;

    // 0x140c3246e: add rdx, rax
    rdx = t362;

    // 0x140c32471: add rdx, qword ptr [rbp - 0x90]
    rdx = t363;

    // 0x140c32478: mov r12, r14
    r12 = v7494;

    // 0x140c32482: pop rbp
    rbp = v2057;

    // 0x1404642c0: mov rsp, r12
    rsp = v8638;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7486;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7534;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7663;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7715;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7802;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7821;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8025;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b8fb8: mov rax, rcx
    rax = v8666;

    // 0x1401b8fc5: mov r8, rcx
    r8 = v8666;

    // 0x1401b8fc8: imul r8, rdx
    r8 = t364;

    // 0x1401b8fcc: mov r14, r8
    r14 = v8818;

    // 0x1401b8fcf: shr r14, 0x20
    r14 = t365;

    // 0x1401b8fd3: mov rcx, r8
    rcx = v8818;

    // 0x1401b8fd6: shr rcx, 0x3c
    rcx = t366;

    // 0x1401b8fda: shr r14, cl
    r14 = t367;

    // 0x1401b8fdd: xor r14, r8
    r14 = t368;

    // 0x1401b8fe0: imul r14, rdx
    r14 = t369;

    // 0x1401b8fe4: xor r14, rax
    r14 = t370;

    // 0x1401b8ff1: imul rcx, r14
    rcx = t371;

    // 0x1401b8ffc: neg rcx
    rcx = t372;

    // 0x1401b900d: imul rdx, r14
    rdx = t373;

    // 0x1401b9018: neg rdx
    rdx = t374;

    // 0x1401b901b: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x1401b9029: imul r8, r14
    r8 = t375;

    // 0x1401b9037: xor rsi, rax
    rsi = t376;

    // 0x1401b903a: xor rsi, r8
    rsi = t377;

    // 0x1401b903d: movabs rdi, 0xffffffffffff
    rdi = 0xffffffffffff;

    // 0x1401b9047: mov r9, rcx
    r9 = v8881;

    // 0x1401b904a: and r9, rdi
    r9 = 0x0;

    // 0x1401b904d: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401b905b: imul r15, r14
    r15 = t378;

    // 0x1401b9066: sub rax, r15
    rax = t379;

    // 0x1401b9069: mov r8, rsi
    r8 = v8916;

    // 0x1401b906c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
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
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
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
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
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
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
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
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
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
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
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
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403fbe86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c0eb0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c0ebe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400c0ed0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400c0ee5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140c31205: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c31218: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x140c31227: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t464;
    *(uint8_t*)0x7fff001fedbe = t465;
    *(uint8_t*)0x7fff001fedbd = t466;
    *(uint8_t*)0x7fff001fedbc = t467;
    *(uint8_t*)0x7fff001fedbb = t468;
    *(uint8_t*)0x7fff001fedba = t469;
    *(uint8_t*)0x7fff001fedb9 = t470;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x140c31233: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t471;
    *(uint8_t*)0x7fff001fecd6 = t472;
    *(uint8_t*)0x7fff001fecd5 = t473;
    *(uint8_t*)0x7fff001fecd4 = t474;
    *(uint8_t*)0x7fff001fecd3 = t475;
    *(uint8_t*)0x7fff001fecd2 = t476;
    *(uint8_t*)0x7fff001fecd1 = t477;
    *(uint64_t*)0x7fff001fecd0 = v2844;

    // 0x140c31266: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t478;
    *(uint8_t*)0x7fff001fecde = t479;
    *(uint8_t*)0x7fff001fecdd = t480;
    *(uint8_t*)0x7fff001fecdc = t481;
    *(uint8_t*)0x7fff001fecdb = t482;
    *(uint8_t*)0x7fff001fecda = t483;
    *(uint8_t*)0x7fff001fecd9 = t484;
    *(uint64_t*)0x7fff001fecd8 = v2878;

    // 0x140c3127f: cmp rcx, rax
    *(bytes<0>*)<sym> = t485;

    // 0x140c31282: adc r8d, esi
    *(bytes<0>*)<sym> = t486;

    // 0x140c31288: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t487;
    *(uint8_t*)0x7fff001fecf6 = t488;
    *(uint8_t*)0x7fff001fecf5 = t489;
    *(uint8_t*)0x7fff001fecf4 = t490;
    *(uint8_t*)0x7fff001fecf3 = t491;
    *(uint8_t*)0x7fff001fecf2 = t492;
    *(uint8_t*)0x7fff001fecf1 = t493;
    *(uint64_t*)0x7fff001fecf0 = v2914;

    // 0x140c31296: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t494;
    *(uint8_t*)0x7fff001fed86 = t495;
    *(uint8_t*)0x7fff001fed85 = t496;
    *(uint8_t*)0x7fff001fed84 = t497;
    *(uint8_t*)0x7fff001fed83 = t498;
    *(uint8_t*)0x7fff001fed82 = t499;
    *(uint8_t*)0x7fff001fed81 = t500;
    *(uint64_t*)0x7fff001fed80 = v2958;

    // 0x140c312a7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9aaa84cb8eb871b;

    // 0x140c312ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9aaa84cb8eb871c;

    // 0x140c312c3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3007;

    // 0x140c312d5: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x140c312e7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3043;

    // 0x140c31315: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t501;
    *(uint8_t*)0x7fff001fed8e = t502;
    *(uint8_t*)0x7fff001fed8d = t503;
    *(uint8_t*)0x7fff001fed8c = t504;
    *(uint8_t*)0x7fff001fed8b = t505;
    *(uint8_t*)0x7fff001fed8a = t506;
    *(uint8_t*)0x7fff001fed89 = t507;
    *(uint64_t*)0x7fff001fed88 = v3096;

    // 0x140c31331: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c3135b: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140c31365: cmp r8b, 5
    *(bytes<0>*)<sym> = 0xff;

    // 0x140c3136c: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140c31390: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x3;

    // 0x140c31398: test dil, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x140c313a5: cmp sil, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x140c313af: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140c313bb: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xf0;
    *(uint8_t*)0x7fff001fed02 = 0x9d;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3369;

    // 0x140c313d6: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0xf09;

    // 0x140c313f5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd05d9ee7a5aad3da;

    // 0x140c31405: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t508;
    *(uint8_t*)0x7fff001fedc6 = t509;
    *(uint8_t*)0x7fff001fedc5 = t510;
    *(uint8_t*)0x7fff001fedc4 = t511;
    *(uint8_t*)0x7fff001fedc3 = t512;
    *(uint8_t*)0x7fff001fedc2 = t513;
    *(uint8_t*)0x7fff001fedc1 = t514;
    *(uint64_t*)0x7fff001fedc0 = v3469;

    // 0x140c31419: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x140c31425: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3510;

    // 0x140c31434: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3529;

    // 0x140c31450: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t515;
    *(uint8_t*)0x7fff001fecee = t516;
    *(uint8_t*)0x7fff001feced = t517;
    *(uint8_t*)0x7fff001fecec = t518;
    *(uint8_t*)0x7fff001feceb = t519;
    *(uint8_t*)0x7fff001fecea = t520;
    *(uint8_t*)0x7fff001fece9 = t521;
    *(uint64_t*)0x7fff001fece8 = v2872;

    // 0x140c31477: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c3147d: cmp rax, 1
    *(bytes<0>*)<sym> = t522;

    // 0x140c31481: adc esi, -1
    *(bytes<0>*)<sym> = t523;

    // 0x140c31484: sub esi, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x140c31503: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3786;

    // 0x140c3150e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3804;

    // 0x140c3151c: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3670;

    // 0x140c31548: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xed;
    *(uint8_t*)0x7fff001fed0e = 0x6e;
    *(uint8_t*)0x7fff001fed0d = 0x5e;
    *(uint8_t*)0x7fff001fed0c = 0xe8;
    *(uint8_t*)0x7fff001fed0b = 0xbb;
    *(uint8_t*)0x7fff001fed0a = 0xd5;
    *(uint8_t*)0x7fff001fed09 = 0x6f;
    *(uint64_t*)0x7fff001fed08 = v3766;

    // 0x140c3155e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x15;
    *(uint8_t*)0x7fff001fedb6 = 0x82;
    *(uint8_t*)0x7fff001fedb5 = 0x84;
    *(uint8_t*)0x7fff001fedb4 = 0x14;
    *(uint8_t*)0x7fff001fedb3 = 0x89;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v3906;

    // 0x140c31565: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3924;

    // 0x140c315a7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x54;
    *(uint8_t*)0x7fff001fed16 = 0xcd;
    *(uint8_t*)0x7fff001fed15 = 0x1e;
    *(uint8_t*)0x7fff001fed14 = 0xd3;
    *(uint8_t*)0x7fff001fed13 = 0xdd;
    *(uint8_t*)0x7fff001fed12 = 0x4e;
    *(uint8_t*)0x7fff001fed11 = 0x77;
    *(uint64_t*)0x7fff001fed10 = v4004;

    // 0x140c315b1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4022;

    // 0x140c3162f: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t525;
    *(uint8_t*)0x7fff001fed1e = t526;
    *(uint8_t*)0x7fff001fed1d = t527;
    *(uint8_t*)0x7fff001fed1c = t528;
    *(uint8_t*)0x7fff001fed1b = t529;
    *(uint8_t*)0x7fff001fed1a = t530;
    *(uint8_t*)0x7fff001fed19 = t531;
    *(uint64_t*)0x7fff001fed18 = v4041;

    // 0x140c3165b: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t532;
    *(uint8_t*)0x7fff001fed26 = t533;
    *(uint8_t*)0x7fff001fed25 = t534;
    *(uint8_t*)0x7fff001fed24 = t535;
    *(uint8_t*)0x7fff001fed23 = t536;
    *(uint8_t*)0x7fff001fed22 = t537;
    *(uint8_t*)0x7fff001fed21 = t538;
    *(uint64_t*)0x7fff001fed20 = v4137;

    // 0x140c316b8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140c31743: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x15;
    *(uint8_t*)0x7fff001fed5e = 0xde;
    *(uint8_t*)0x7fff001fed5d = 0x5;
    *(uint8_t*)0x7fff001fed5c = 0x15;
    *(uint8_t*)0x7fff001fed5b = 0xca;
    *(uint8_t*)0x7fff001fed5a = 0xf7;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v4361;

    // 0x140c3176c: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x86;
    *(uint8_t*)0x7fff001fed2e = 0x48;
    *(uint8_t*)0x7fff001fed2d = 0x2b;
    *(uint8_t*)0x7fff001fed2c = 0xdc;
    *(uint8_t*)0x7fff001fed2b = 0x99;
    *(uint8_t*)0x7fff001fed2a = 0x2f;
    *(uint8_t*)0x7fff001fed29 = 0x16;
    *(uint64_t*)0x7fff001fed28 = v4446;

    // 0x140c31786: mov dword ptr [rbp - 0x50], r15d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140c3178d: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4575;

    // 0x140c317d8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7d13dd8c885f002;

    // 0x140c317e8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v3662;

    // 0x140c3180f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4739;

    // 0x140c31849: mov edi, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140c3184c: xor edi, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x140c3189d: xor eax, 0xd53bab69
    *(bytes<0>*)<sym> = t548;

    // 0x140c318b0: add edx, 0x32c45f9b
    *(bytes<0>*)<sym> = t549;

    // 0x140c318b6: and edx, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x140c318bc: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4960;

    // 0x140c318c9: add eax, 0x32c45f9b
    *(bytes<0>*)<sym> = t549;

    // 0x140c318ce: shr eax, 0x15
    *(bytes<0>*)<sym> = t551;

    // 0x140c318d5: cmp edx, ecx
    *(bytes<0>*)<sym> = v4952;

    // 0x140c318e0: and r14d, esi
    *(bytes<0>*)<sym> = t552;

    // 0x140c318e3: shl esi, 0x15
    *(bytes<0>*)<sym> = t553;

    // 0x140c318e6: or esi, edx
    *(bytes<0>*)<sym> = t554;

    // 0x140c318e8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t555;
    *(uint8_t*)0x7fff001fee0e = t556;
    *(uint8_t*)0x7fff001fee0d = t557;
    *(uint8_t*)0x7fff001fee0c = t558;
    *(uint8_t*)0x7fff001fee0b = t559;
    *(uint8_t*)0x7fff001fee0a = t560;
    *(uint8_t*)0x7fff001fee09 = t561;
    *(uint64_t*)0x7fff001fee08 = v5048;

    // 0x140c318ec: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140c31909: shr edx, 7
    *(bytes<0>*)<sym> = t562;

    // 0x140c31911: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x140c31913: lea r11d, [rdx + rdi]
    *(bytes<0>*)<sym> = t564;

    // 0x140c31920: mov ebx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x140c3192e: mov esi, r12d
    *(bytes<0>*)<sym> = t566;

    // 0x140c31935: mov edx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x140c3193a: mov r15d, edx
    *(bytes<0>*)<sym> = t567;

    // 0x140c31941: shr r14d, 0xa
    *(bytes<0>*)<sym> = t568;

    // 0x140c31945: cmp al, cl
    *(bytes<0>*)<sym> = t569;

    // 0x140c3194d: cmp bl, r13b
    *(bytes<0>*)<sym> = t570;

    // 0x140c31957: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t571;

    // 0x140c3195a: lea ecx, [r10 + r14]
    *(bytes<0>*)<sym> = t572;

    // 0x140c31960: mov r9d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x140c31967: lea eax, [rsi + r14]
    *(bytes<0>*)<sym> = t574;

    // 0x140c31976: cmp r11b, r13b
    *(bytes<0>*)<sym> = t575;

    // 0x140c31986: mov r8d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140c3199b: cmp r14b, bl
    *(bytes<0>*)<sym> = t577;

    // 0x140c319a1: test sil, 7
    *(bytes<0>*)<sym> = t578;

    // 0x140c319b0: cmp r15b, r9b
    *(bytes<0>*)<sym> = t579;

    // 0x140c319b9: test al, 7
    *(bytes<0>*)<sym> = t580;

    // 0x140c319c8: mov r12d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x140c319ce: cmp r8b, r9b
    *(bytes<0>*)<sym> = t582;

    // 0x140c319d5: test dl, 7
    *(bytes<0>*)<sym> = t583;

    // 0x140c319f1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5508;

    // 0x140c31a69: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xe0;
    *(uint8_t*)0x7fff001fedee = 0xf8;
    *(uint8_t*)0x7fff001feded = 0xcf;
    *(uint8_t*)0x7fff001fedec = 0x4d;
    *(uint8_t*)0x7fff001fedeb = 0x39;
    *(uint8_t*)0x7fff001fedea = 0x4a;
    *(uint8_t*)0x7fff001fede9 = 0x8a;
    *(uint64_t*)0x7fff001fede8 = v5624;

    // 0x140c31a8f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t584;
    *(uint8_t*)0x7fff001fedf6 = t585;
    *(uint8_t*)0x7fff001fedf5 = t586;
    *(uint8_t*)0x7fff001fedf4 = t587;
    *(uint8_t*)0x7fff001fedf3 = t588;
    *(uint8_t*)0x7fff001fedf2 = t589;
    *(uint8_t*)0x7fff001fedf1 = t590;
    *(uint64_t*)0x7fff001fedf0 = v5705;

    // 0x140c31ad8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v5778;

    // 0x140c31aef: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x8f;
    *(uint64_t*)0x7fff001fedf8 = v5801;

    // 0x140c31bb3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t591;
    *(uint8_t*)0x7fff001fede6 = t592;
    *(uint8_t*)0x7fff001fede5 = t593;
    *(uint8_t*)0x7fff001fede4 = t594;
    *(uint8_t*)0x7fff001fede3 = t595;
    *(uint8_t*)0x7fff001fede2 = t596;
    *(uint8_t*)0x7fff001fede1 = t597;
    *(uint64_t*)0x7fff001fede0 = v6022;

    // 0x140c31bbf: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t598;
    *(uint8_t*)0x7fff001fedde = t599;
    *(uint8_t*)0x7fff001feddd = t600;
    *(uint8_t*)0x7fff001feddc = t601;
    *(uint8_t*)0x7fff001feddb = t602;
    *(uint8_t*)0x7fff001fedda = t603;
    *(uint8_t*)0x7fff001fedd9 = t604;
    *(uint64_t*)0x7fff001fedd8 = v6041;

    // 0x140c31bc6: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t605;
    *(uint8_t*)0x7fff001fedc6 = t606;
    *(uint8_t*)0x7fff001fedc5 = t607;
    *(uint8_t*)0x7fff001fedc4 = t608;
    *(uint8_t*)0x7fff001fedc3 = t609;
    *(uint8_t*)0x7fff001fedc2 = t610;
    *(uint8_t*)0x7fff001fedc1 = t611;
    *(uint64_t*)0x7fff001fedc0 = v6056;

    // 0x140c31c18: cmp r8, rax
    *(bytes<0>*)<sym> = t612;

    // 0x140c31c23: and eax, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140c31c28: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t614;
    *(uint8_t*)0x7fff001fed3e = t615;
    *(uint8_t*)0x7fff001fed3d = t616;
    *(uint8_t*)0x7fff001fed3c = t617;
    *(uint8_t*)0x7fff001fed3b = t618;
    *(uint8_t*)0x7fff001fed3a = t619;
    *(uint8_t*)0x7fff001fed39 = t620;
    *(uint64_t*)0x7fff001fed38 = v6173;

    // 0x140c31c92: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t621;
    *(uint8_t*)0x7fff001fedd6 = t622;
    *(uint8_t*)0x7fff001fedd5 = t623;
    *(uint8_t*)0x7fff001fedd4 = t624;
    *(uint8_t*)0x7fff001fedd3 = t625;
    *(uint8_t*)0x7fff001fedd2 = t626;
    *(uint8_t*)0x7fff001fedd1 = t627;
    *(uint64_t*)0x7fff001fedd0 = v6301;

    // 0x140c31cea: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6413;

    // 0x140c31d33: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6500;

    // 0x140c31d6e: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x55;
    *(uint8_t*)0x7fff001fee26 = 0x64;
    *(uint8_t*)0x7fff001fee25 = 0x2c;
    *(uint8_t*)0x7fff001fee24 = 0x7c;
    *(uint8_t*)0x7fff001fee23 = 0x17;
    *(uint8_t*)0x7fff001fee22 = 0x41;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v6571;

    // 0x140c31d7a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t628;
    *(uint8_t*)0x7fff001fed4e = t629;
    *(uint8_t*)0x7fff001fed4d = t630;
    *(uint8_t*)0x7fff001fed4c = t631;
    *(uint8_t*)0x7fff001fed4b = t632;
    *(uint8_t*)0x7fff001fed4a = t633;
    *(uint8_t*)0x7fff001fed49 = t634;
    *(uint64_t*)0x7fff001fed48 = v6586;

    // 0x140c31d88: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0x4e;
    *(uint8_t*)0x7fff001fedbd = 0x94;
    *(uint8_t*)0x7fff001fedbc = 0xe8;
    *(uint8_t*)0x7fff001fedbb = 0x3a;
    *(uint8_t*)0x7fff001fedba = 0x8d;
    *(uint8_t*)0x7fff001fedb9 = 0x5d;
    *(uint64_t*)0x7fff001fedb8 = v6599;

    // 0x140c31da1: mov byte ptr [r9 + rcx], r10b
    *(uint8_t*)0x7fff001fecc8 = 0x9;

    // 0x140c31dbc: cmp r8, rax
    *(bytes<0>*)<sym> = t635;

    // 0x140c31dcb: and eax, esi
    *(bytes<0>*)<sym> = t636;

    // 0x140c31dcd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t637;
    *(uint8_t*)0x7fff001fee06 = t638;
    *(uint8_t*)0x7fff001fee05 = t639;
    *(uint8_t*)0x7fff001fee04 = t640;
    *(uint8_t*)0x7fff001fee03 = t641;
    *(uint8_t*)0x7fff001fee02 = t642;
    *(uint8_t*)0x7fff001fee01 = t643;
    *(uint64_t*)0x7fff001fee00 = v6664;

    // 0x140c31df0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6711;

    // 0x140c31e5f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0x18;
    *(uint8_t*)0x7fff001fed85 = 0xce;
    *(uint8_t*)0x7fff001fed84 = 0x33;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0x24;
    *(uint8_t*)0x7fff001fed81 = 0xce;
    *(uint64_t*)0x7fff001fed80 = v6825;

    // 0x140c31ed5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t644;
    *(uint8_t*)0x7fff001fed96 = t645;
    *(uint8_t*)0x7fff001fed95 = t646;
    *(uint8_t*)0x7fff001fed94 = t647;
    *(uint8_t*)0x7fff001fed93 = t648;
    *(uint8_t*)0x7fff001fed92 = t649;
    *(uint8_t*)0x7fff001fed91 = t650;
    *(uint64_t*)0x7fff001fed90 = v6958;

    // 0x140c31ee0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6976;

    // 0x140c31f3b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x96;
    *(uint8_t*)0x7fff001fed8e = 0x43;
    *(uint8_t*)0x7fff001fed8d = 0x68;
    *(uint8_t*)0x7fff001fed8c = 0x5f;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0x7f;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v7088;

    // 0x140c31f77: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t651;
    *(uint8_t*)0x7fff001feda6 = t652;
    *(uint8_t*)0x7fff001feda5 = t653;
    *(uint8_t*)0x7fff001feda4 = t654;
    *(uint8_t*)0x7fff001feda3 = t655;
    *(uint8_t*)0x7fff001feda2 = t656;
    *(uint8_t*)0x7fff001feda1 = t657;
    *(uint64_t*)0x7fff001feda0 = v7180;

    // 0x140c31fc4: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c31fcd: cmp rdx, rdi
    *(bytes<0>*)<sym> = v7247;

    // 0x140c31fe5: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v7328;

    // 0x140c32030: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6875;

    // 0x140c32056: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t651;
    *(uint8_t*)0x7fff001fee46 = t652;
    *(uint8_t*)0x7fff001fee45 = t653;
    *(uint8_t*)0x7fff001fee44 = t654;
    *(uint8_t*)0x7fff001fee43 = t655;
    *(uint8_t*)0x7fff001fee42 = t656;
    *(uint8_t*)0x7fff001fee41 = t657;
    *(uint64_t*)0x7fff001fee40 = v7180;

    // 0x140c32059: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v7486;

    // 0x140c32075: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7534;

    // 0x140c320ea: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v7663;

    // 0x140c3211c: mov qword ptr [r14 + 0x108], r15
    *(uint8_t*)0x7fff001fef4f = t672;
    *(uint8_t*)0x7fff001fef4e = t673;
    *(uint8_t*)0x7fff001fef4d = t674;
    *(uint8_t*)0x7fff001fef4c = t675;
    *(uint8_t*)0x7fff001fef4b = t676;
    *(uint8_t*)0x7fff001fef4a = t677;
    *(uint8_t*)0x7fff001fef49 = t678;
    *(uint64_t*)0x7fff001fef48 = v7715;

    // 0x140c32175: mov qword ptr [r14 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7802;

    // 0x140c32180: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t679;
    *(uint8_t*)0x7fff001fef96 = t680;
    *(uint8_t*)0x7fff001fef95 = t681;
    *(uint8_t*)0x7fff001fef94 = t682;
    *(uint8_t*)0x7fff001fef93 = t683;
    *(uint8_t*)0x7fff001fef92 = t684;
    *(uint8_t*)0x7fff001fef91 = t685;
    *(uint64_t*)0x7fff001fef90 = v7821;

    // 0x140c3219f: cmp rdx, qword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t686;

    // 0x140c321ad: adc esi, 0
    *(bytes<0>*)<sym> = t687;

    // 0x140c3226b: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t688;
    *(uint8_t*)0x7fff001fefb6 = t689;
    *(uint8_t*)0x7fff001fefb5 = t690;
    *(uint8_t*)0x7fff001fefb4 = t691;
    *(uint8_t*)0x7fff001fefb3 = t692;
    *(uint8_t*)0x7fff001fefb2 = t693;
    *(uint8_t*)0x7fff001fefb1 = t694;
    *(uint64_t*)0x7fff001fefb0 = v8025;

    // 0x140c322e3: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint64_t*)0x7fff001fefd8 = v8154;

    // 0x140c32340: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t702;
    *(uint8_t*)0x7fff001fefe6 = t703;
    *(uint8_t*)0x7fff001fefe5 = t704;
    *(uint8_t*)0x7fff001fefe4 = t705;
    *(uint8_t*)0x7fff001fefe3 = t706;
    *(uint8_t*)0x7fff001fefe2 = t707;
    *(uint8_t*)0x7fff001fefe1 = t708;
    *(uint64_t*)0x7fff001fefe0 = v8265;

    // 0x140c323ca: mov qword ptr [r14 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t709;
    *(uint8_t*)0x7fff001fefee = t710;
    *(uint8_t*)0x7fff001fefed = t711;
    *(uint8_t*)0x7fff001fefec = t712;
    *(uint8_t*)0x7fff001fefeb = t713;
    *(uint8_t*)0x7fff001fefea = t714;
    *(uint8_t*)0x7fff001fefe9 = t715;
    *(uint64_t*)0x7fff001fefe8 = v8414;

    // 0x140c323e5: mov qword ptr [r14 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8443;

    // 0x1404642c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1404642c8;

    // 0x1404642d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1404642d4;

    // 0x1401b8fad: push r15
    *(uint8_t*)0x7fff001feff7 = t716;
    *(uint8_t*)0x7fff001feff6 = t717;
    *(uint8_t*)0x7fff001feff5 = t718;
    *(uint8_t*)0x7fff001feff4 = t719;
    *(uint8_t*)0x7fff001feff3 = t720;
    *(uint8_t*)0x7fff001feff2 = t721;
    *(uint8_t*)0x7fff001feff1 = t722;
    *(uint64_t*)0x7fff001feff0 = v8702;

    // 0x1401b8faf: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8678;

    // 0x1401b8fb1: push rsi
    *(uint8_t*)0x7fff001fefe7 = t723;
    *(uint8_t*)0x7fff001fefe6 = t724;
    *(uint8_t*)0x7fff001fefe5 = t725;
    *(uint8_t*)0x7fff001fefe4 = t726;
    *(uint8_t*)0x7fff001fefe3 = t727;
    *(uint8_t*)0x7fff001fefe2 = t728;
    *(uint8_t*)0x7fff001fefe1 = t729;
    *(uint64_t*)0x7fff001fefe0 = v8686;

    // 0x1401b8fb2: push rdi
    *(uint8_t*)0x7fff001fefdf = t730;
    *(uint8_t*)0x7fff001fefde = t731;
    *(uint8_t*)0x7fff001fefdd = t732;
    *(uint8_t*)0x7fff001fefdc = t733;
    *(uint8_t*)0x7fff001fefdb = t734;
    *(uint8_t*)0x7fff001fefda = t735;
    *(uint8_t*)0x7fff001fefd9 = t736;
    *(uint64_t*)0x7fff001fefd8 = v8718;

    // 0x1401b8fb3: push rbx
    *(uint8_t*)0x7fff001fefd7 = t737;
    *(uint8_t*)0x7fff001fefd6 = t738;
    *(uint8_t*)0x7fff001fefd5 = t739;
    *(uint8_t*)0x7fff001fefd4 = t740;
    *(uint8_t*)0x7fff001fefd3 = t741;
    *(uint8_t*)0x7fff001fefd2 = t742;
    *(uint8_t*)0x7fff001fefd1 = t743;
    *(uint64_t*)0x7fff001fefd0 = v8716;

    // 0x1401b906c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0x90;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b906e;

    // 0xc0e46053e6393375: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t744;
    *(uint8_t*)0xc0e46053e6393375 = t744;

    // 0xc0e46053e6393377: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t745;
    *(uint8_t*)0xc0e46053e6393375 = t745;

    // 0xc0e46053e6393379: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t746;
    *(uint8_t*)0xc0e46053e6393375 = t746;

    // 0xc0e46053e639337b: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t747;
    *(uint8_t*)0xc0e46053e6393375 = t747;

    // 0xc0e46053e639337d: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t748;
    *(uint8_t*)0xc0e46053e6393375 = t748;

    // 0xc0e46053e639337f: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t749;
    *(uint8_t*)0xc0e46053e6393375 = t749;

    // 0xc0e46053e6393381: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t750;
    *(uint8_t*)0xc0e46053e6393375 = t750;

    // 0xc0e46053e6393383: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t751;
    *(uint8_t*)0xc0e46053e6393375 = t751;

    // 0xc0e46053e6393385: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t752;
    *(uint8_t*)0xc0e46053e6393375 = t752;

    // 0xc0e46053e6393387: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t753;
    *(uint8_t*)0xc0e46053e6393375 = t753;

    // 0xc0e46053e6393389: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t754;
    *(uint8_t*)0xc0e46053e6393375 = t754;

    // 0xc0e46053e639338b: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t755;
    *(uint8_t*)0xc0e46053e6393375 = t755;

    // 0xc0e46053e639338d: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t756;
    *(uint8_t*)0xc0e46053e6393375 = t756;

    // 0xc0e46053e639338f: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t757;
    *(uint8_t*)0xc0e46053e6393375 = t757;

    // 0xc0e46053e6393391: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t758;
    *(uint8_t*)0xc0e46053e6393375 = t758;

    // 0xc0e46053e6393393: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t759;
    *(uint8_t*)0xc0e46053e6393375 = t759;

    // 0xc0e46053e6393395: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t760;
    *(uint8_t*)0xc0e46053e6393375 = t760;

    // 0xc0e46053e6393397: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t761;
    *(uint8_t*)0xc0e46053e6393375 = t761;

    // 0xc0e46053e6393399: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t762;
    *(uint8_t*)0xc0e46053e6393375 = t762;

    // 0xc0e46053e639339b: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t763;
    *(uint8_t*)0xc0e46053e6393375 = t763;

    // 0xc0e46053e639339d: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t764;
    *(uint8_t*)0xc0e46053e6393375 = t764;

    // 0xc0e46053e639339f: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t765;
    *(uint8_t*)0xc0e46053e6393375 = t765;

    // 0xc0e46053e63933a1: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t766;
    *(uint8_t*)0xc0e46053e6393375 = t766;

    // 0xc0e46053e63933a3: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t767;
    *(uint8_t*)0xc0e46053e6393375 = t767;

    // 0xc0e46053e63933a5: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t768;
    *(uint8_t*)0xc0e46053e6393375 = t768;

    // 0xc0e46053e63933a7: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t769;
    *(uint8_t*)0xc0e46053e6393375 = t769;

    // 0xc0e46053e63933a9: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t770;
    *(uint8_t*)0xc0e46053e6393375 = t770;

    // 0xc0e46053e63933ab: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t771;
    *(uint8_t*)0xc0e46053e6393375 = t771;

    // 0xc0e46053e63933ad: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t772;
    *(uint8_t*)0xc0e46053e6393375 = t772;

    // 0xc0e46053e63933af: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t773;
    *(uint8_t*)0xc0e46053e6393375 = t773;

    // 0xc0e46053e63933b1: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t774;
    *(uint8_t*)0xc0e46053e6393375 = t774;

    // 0xc0e46053e63933b3: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t775;
    *(uint8_t*)0xc0e46053e6393375 = t775;

    // 0xc0e46053e63933b5: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t776;
    *(uint8_t*)0xc0e46053e6393375 = t776;

    // 0xc0e46053e63933b7: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t777;
    *(uint8_t*)0xc0e46053e6393375 = t777;

    // 0xc0e46053e63933b9: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t778;
    *(uint8_t*)0xc0e46053e6393375 = t778;

    // 0xc0e46053e63933bb: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t779;
    *(uint8_t*)0xc0e46053e6393375 = t779;

    // 0xc0e46053e63933bd: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t780;
    *(uint8_t*)0xc0e46053e6393375 = t780;

    // 0xc0e46053e63933bf: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t781;
    *(uint8_t*)0xc0e46053e6393375 = t781;

    // 0xc0e46053e63933c1: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t782;
    *(uint8_t*)0xc0e46053e6393375 = t782;

    // 0xc0e46053e63933c3: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t783;
    *(uint8_t*)0xc0e46053e6393375 = t783;

    // 0xc0e46053e63933c5: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t784;
    *(uint8_t*)0xc0e46053e6393375 = t784;

    // 0xc0e46053e63933c7: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t785;
    *(uint8_t*)0xc0e46053e6393375 = t785;

    // 0xc0e46053e63933c9: add byte ptr [rax], al
    *(uint8_t*)0xc0e46053e6393375 = t786;
    *(uint8_t*)0xc0e46053e6393375 = t786;
```
