# Devirtualized pseudocode — chain driver_1403dea95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dea95` |
| seed | `0xadcff2daae55ab48` |
| insns_emulated | `3784` |
| expected_insns | `1157` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd5ba11c8a10fba6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1098 |
| raw mem_writes | 6479 |
| stmts after lifting | 2593 |
| constant-only writes before fold | 1088 |
| constant-only writes after fold  | 1088 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xb9b6329004fd3490
   rcx = 0x4ea2dc3c0fafbbf4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd5ba11c8a10fba6e
```

## CSE common sub-expressions

```
    t1 = (v2982 & v2980)
    t2 = (v2984 + v2984)
    t3 = (v2980 + v2942)
    t4 = (v2999 - v2991)
    t5 = (v3019 & v3017)
    t6 = (v3007 & v3017)
    t7 = (v3009 & v3017)
    t8 = (v3042 >> 0x27)
    t9 = (v3051 >> 0x26)
   t10 = zext<?>(v3060)
   t11 = concat(0x0, (((~(v3077) & ~(v3081)) == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3085)
   t13 = zext<?>(v3101)
   t14 = zext<?>(v3110)
   t15 = zext<?>(v3119)
   t16 = (v3120 << 0x27)
   t17 = (v3128 | v3035)
   t18 = (v3685 ^ v3683)
   t19 = (v3687 * v3683)
   t20 = (v3698 >> 0x3c)
   t21 = (v3707 >> 0x20)
   t22 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t23 = (v3725 ^ v3723)
   t24 = (v3727 * v3723)
   t25 = (v3738 >> 0x3c)
   t26 = (v3747 >> 0x20)
   t27 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
   t28 = (v3716 ^ v3694)
   t29 = (v3763 * v3683)
   t30 = (v3756 ^ v3734)
   t31 = (v3774 * v3723)
   t32 = (v3781 ^ v3770)
   t33 = (v3792 + v3785)
   t34 = (v3804 ^ v3802)
   t35 = (v3806 * v3802)
   t36 = (v3817 >> 0x3c)
   t37 = (v3826 >> 0x20)
   t38 = (v3828 >> (zext<64>(extract<7:0>(v3819)) & 0x3f))
   t39 = (v3835 ^ v3813)
   t40 = (v3842 * v3802)
   t41 = (v3849 ^ v3770)
   t42 = (v3860 ^ v3853)
   t43 = (v3871 ^ v3869)
   t44 = (v3873 * v3869)
   t45 = (v3884 >> 0x3c)
   t46 = (v3893 >> 0x20)
   t47 = (v3895 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t48 = (v3902 ^ v3880)
   t49 = (v3909 * v3869)
   t50 = (v3916 ^ v3770)
   t51 = (v3927 ^ v3920)
   t52 = (v3929 | v3862)
   t53 = concat(0x0, ((v3963 == 1) ? 0x1 : 0x0))
   t54 = (v2942 ^ v3967)
   t55 = (v3969 * v3967)
   t56 = (v3980 >> 0x3c)
   t57 = (v3989 >> 0x20)
   t58 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t59 = (v3998 ^ v3976)
   t60 = (v4005 * v3967)
   t61 = (v4012 ^ v3770)
   t62 = concat(0x0, ((v4031 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4037)
   t64 = (v3794 * v4038)
   t65 = (v4060 - v4056)
   t66 = (v4291 - v4114)
   t67 = (v4601 - v4114)
   t68 = (v4619 + v4611)
   t69 = (v4712 - v4114)
   t70 = (v4767 - v4704)
   t71 = (v4802 + v4794)
   t72 = (v4816 * v4443)
   t73 = (v4822 >> 0x34)
   t74 = (v4842 >> 0x20)
   t75 = zext<?>(v4866)
   t76 = zext<?>(v4869)
   t77 = zext<?>(v4877)
   t78 = zext<?>(v4880)
   t79 = zext<?>(v4896)
   t80 = concat(extract<63:16>(v4897), (extract<15:0>(v4824) + zext<?>(v4890)))
   t81 = zext<?>(v4907)
   t82 = zext<?>(v4915)
   t83 = zext<?>(v4923)
   t84 = (v4931 >> 0x3f)
   t85 = zext<?>(v4940)
   t86 = concat(extract<63:8>(v4941), (extract<7:0>(v4933) ^ extract<7:0>(v4923)))
   t87 = concat(extract<63:8>(v4941), ((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)))
   t88 = concat(extract<63:8>(v4941), (((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923)))
   t89 = (v4968 ^ v4966)
   t90 = (v4970 * v4966)
   t91 = (v4981 >> 0x3c)
   t92 = (v4990 >> 0x20)
   t93 = (v4992 >> (zext<64>(extract<7:0>(v4983)) & 0x3f))
   t94 = (v5008 ^ v5006)
   t95 = (v5010 * v5006)
   t96 = (v5021 >> 0x3c)
   t97 = (v5030 >> 0x20)
   t98 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t99 = (v4999 ^ v4977)
  t100 = (v5046 * v4966)
  t101 = (v5039 ^ v5017)
  t102 = (v5057 * v5006)
  t103 = (v5064 ^ v5053)
  t104 = (v5075 ^ v5068)
  t105 = (v5097 ^ v5084)
  t106 = (v5099 * v5084)
  t107 = (v5110 >> 0x3c)
  t108 = (v5119 >> 0x20)
  t109 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
  t110 = (v5128 ^ v5106)
  t111 = (v5135 * v5084)
  t112 = (v5142 ^ v5053)
  t113 = (v5153 ^ v5146)
  t114 = (v4857 ^ v5162)
  t115 = (v5164 * v5162)
  t116 = (v5175 >> 0x3c)
  t117 = (v5184 >> 0x20)
  t118 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
  t119 = (v5155 | v5077)
  t120 = (v5193 ^ v5171)
  t121 = (v5207 * v5162)
  t122 = (v5214 ^ v5053)
  t123 = (v5225 ^ v5218)
  t124 = (v5227 | v5200)
  t125 = concat(extract<63:8>(v5234), ((v5239 == 0) ? 0x1 : 0x0))
  t126 = (v5251 + v5243)
  t127 = (v4704 + v4365)
  t128 = (v5285 + v5277)
  t129 = concat(extract<63:8>(v4941), ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923))))
  t130 = concat(extract<63:8>(v5234), (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923)))))
  t131 = zext<?>(v5315)
  t132 = concat(extract<63:8>(v5316), (extract<7:0>(v4957) ^ (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923))))))
  t133 = concat(extract<63:8>(v5316), ((extract<7:0>(v4957) ^ (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923))))) & extract<7:0>(v4957)))
  t134 = concat(extract<63:8>(v5316), (((extract<7:0>(v4957) ^ (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923))))) & extract<7:0>(v4957)) ^ (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923))))))
  t135 = zext<?>(v5340)
  t136 = zext<?>(v5386)
  t137 = zext<?>(v5391)
  t138 = zext<?>(v5399)
  t139 = zext<?>(v5402)
  t140 = zext<?>(v5411)
  t141 = zext<?>(v5418)
  t142 = zext<?>(v5427)
  t143 = zext<?>(v5432)
  t144 = zext<?>(v5440)
  t145 = zext<?>(v5450)
  t146 = (v5497 - v5495)
  t147 = (v5477 * v5499)
  t148 = (v5495 + v5518)
  t149 = zext<?>(v5556)
  t150 = zext<?>(v5559)
  t151 = zext<?>(v5567)
  t152 = zext<?>(v5575)
  t153 = zext<?>(v5583)
  t154 = zext<?>(v5591)
  t155 = zext<?>(v5599)
  t156 = (v5609 >> 0x15)
  t157 = (v5554 >> 0x15)
  t158 = zext<?>(v5625)
  t159 = zext<?>(v5628)
  t160 = zext<?>(v5636)
  t161 = zext<?>(v5639)
  t162 = concat(0x0, (((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5671)
  t164 = zext<?>(v5685)
  t165 = zext<?>(v5696)
  t166 = zext<?>(v5704)
  t167 = zext<?>(v5721)
  t168 = zext<?>(v5724)
  t169 = zext<?>(v5735)
  t170 = concat(0x0, (((~(v5752) & ~(v5756)) == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, (((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5786)
  t173 = zext<?>(v5797)
  t174 = zext<?>(v5805)
  t175 = zext<?>(v5808)
  t176 = zext<?>(v5819)
  t177 = zext<?>(v5834)
  t178 = concat(0x0, (((~(v5851) & ~(v5855)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5866)
  t180 = zext<?>(v5875)
  t181 = (v5876 << 0x15)
  t182 = (v5600 | v5886)
  t183 = zext<?>(v5911)
  t184 = (v5926 >> 0x2a)
  t185 = (v5946 >> 0x2a)
  t186 = zext<?>(v5955)
  t187 = zext<?>(v5958)
  t188 = zext<?>(v5973)
  t189 = zext<?>(v5976)
  t190 = concat(0x0, (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6001)
  t192 = zext<?>(v6004)
  t193 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6029)
  t195 = zext<?>(v6032)
  t196 = zext<?>(v6040)
  t197 = concat(0x0, (((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6065)
  t199 = zext<?>(v6075)
  t200 = zext<?>(v6078)
  t201 = zext<?>(v6087)
  t202 = concat(0x0, ((v6108 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v6112)
  t204 = zext<?>(v6115)
  t205 = zext<?>(v6123)
  t206 = zext<?>(v6131)
  t207 = zext<?>(v6144)
  t208 = zext<?>(v6159)
  t209 = zext<?>(v6168)
  t210 = zext<?>(v6179)
  t211 = zext<?>(v6214)
  t212 = concat(0x0, ((v6221 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6225)
  t214 = zext<?>(v6228)
  t215 = concat(0x0, (((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6266)
  t217 = zext<?>(v6269)
  t218 = zext<?>(v6277)
  t219 = zext<?>(v6288)
  t220 = concat(0x0, (((~(v6312) & ~(v6316)) == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, ((v6336 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6340)
  t223 = zext<?>(v6343)
  t224 = zext<?>(v6358)
  t225 = zext<?>(v6366)
  t226 = (v6367 << 0x2a)
  t227 = (v6386 & v6384)
  t228 = (v6388 | v6377)
  t229 = (v6413 >> 0x3f)
  t230 = zext<?>(v6422)
  t231 = concat(extract<63:8>(v6423), (extract<7:0>(v6415) ^ extract<7:0>(v6425)))
  t232 = concat(extract<63:8>(v6415), (extract<7:0>(v6415) | extract<7:0>(v6425)))
  t233 = concat(extract<63:8>(v6415), ((extract<7:0>(v6415) | extract<7:0>(v6425)) ^ (extract<7:0>(v6415) ^ extract<7:0>(v6425))))
  t234 = zext<?>(v6450)
  t235 = concat(0x1fff, (((~(v6462) & ~(v6466)) == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, (((v6025 == 1) ? 0x1 : 0x0) & v5668))
  t237 = concat(0x0, ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) | (((v6025 == 1) ? 0x1 : 0x0) & v5668)))
  t238 = zext<?>(v6484)
  t239 = concat(extract<63:8>(v6485), ((v6498 == 1) ? 0x1 : 0x0))
  t240 = concat(extract<63:8>(v6485), (((v6498 == 1) ? 0x1 : 0x0) & ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) | (((v6025 == 1) ? 0x1 : 0x0) & v5668))))
  t241 = concat(extract<63:8>(v6485), ((((v6498 == 1) ? 0x1 : 0x0) & ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) | (((v6025 == 1) ? 0x1 : 0x0) & v5668))) | (((~(v6462) & ~(v6466)) == 1) ? 0x1 : 0x0)))
  t242 = concat(extract<63:8>(v6485), (((((v6498 == 1) ? 0x1 : 0x0) & ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) | (((v6025 == 1) ? 0x1 : 0x0) & v5668))) | (((~(v6462) & ~(v6466)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v6415) | extract<7:0>(v6425)) ^ (extract<7:0>(v6415) ^ extract<7:0>(v6425)))))
  t243 = concat(0x1fff, (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((v6108 == 1) ? 0x1 : 0x0) & v5783))
  t245 = zext<?>(v6542)
  t246 = concat(extract<63:8>(v6543), ((((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0) | (((v6108 == 1) ? 0x1 : 0x0) & v5783)))
  t247 = zext<?>(v6552)
  t248 = zext<?>(v6561)
  t249 = concat(extract<63:8>(v6562), ((v6575 == 1) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v6562), (((v6575 == 1) ? 0x1 : 0x0) & ((((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0) | (((v6108 == 1) ? 0x1 : 0x0) & v5783))))
  t251 = concat(0x0, (((v6221 == 1) ? 0x1 : 0x0) & v6211))
  t252 = concat(0x0, ((((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0) | (((v6221 == 1) ? 0x1 : 0x0) & v6211)))
  t253 = concat(extract<63:8>(v6562), ((((v6575 == 1) ? 0x1 : 0x0) & ((((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0) | (((v6108 == 1) ? 0x1 : 0x0) & v5783))) | (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0)))
  t254 = concat(extract<63:8>(v6562), (((((v6575 == 1) ? 0x1 : 0x0) & ((((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0) | (((v6108 == 1) ? 0x1 : 0x0) & v5783))) | (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0)) ^ (((((v6498 == 1) ? 0x1 : 0x0) & ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) | (((v6025 == 1) ? 0x1 : 0x0) & v5668))) | (((~(v6462) & ~(v6466)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v6415) | extract<7:0>(v6425)) ^ (extract<7:0>(v6415) ^ extract<7:0>(v6425))))))
  t255 = concat(0x1fff, ((v6620 == 1) ? 0x1 : 0x0))
  t256 = concat(0x1fff, (((v6620 == 1) ? 0x1 : 0x0) & (((v6254 | v6258) == 1) ? 0x1 : 0x0)))
  t257 = concat(0x1fff, ((((v6620 == 1) ? 0x1 : 0x0) & (((v6254 | v6258) == 1) ? 0x1 : 0x0)) & ((((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0) | (((v6221 == 1) ? 0x1 : 0x0) & v6211))))
  t258 = concat(extract<63:8>(v6485), (((~(v6642) & ~(v6646)) == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((v6336 == 1) ? 0x1 : 0x0) & v5863))
  t260 = concat(0x0, ((((~(v6312) & ~(v6316)) == 1) ? 0x1 : 0x0) | (((v6336 == 1) ? 0x1 : 0x0) & v5863)))
  t261 = concat(extract<63:8>(v6485), ((((~(v6642) & ~(v6646)) == 1) ? 0x1 : 0x0) | ((((v6620 == 1) ? 0x1 : 0x0) & (((v6254 | v6258) == 1) ? 0x1 : 0x0)) & ((((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0) | (((v6221 == 1) ? 0x1 : 0x0) & v6211)))))
  t262 = concat(extract<63:8>(v6485), (((((~(v6642) & ~(v6646)) == 1) ? 0x1 : 0x0) | ((((v6620 == 1) ? 0x1 : 0x0) & (((v6254 | v6258) == 1) ? 0x1 : 0x0)) & ((((~(v6254) & ~(v6258)) == 1) ? 0x1 : 0x0) | (((v6221 == 1) ? 0x1 : 0x0) & v6211)))) ^ (((((v6575 == 1) ? 0x1 : 0x0) & ((((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0) | (((v6108 == 1) ? 0x1 : 0x0) & v5783))) | (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0)) ^ (((((v6498 == 1) ? 0x1 : 0x0) & ((((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0) | (((v6025 == 1) ? 0x1 : 0x0) & v5668))) | (((~(v6462) & ~(v6466)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v6415) | extract<7:0>(v6425)) ^ (extract<7:0>(v6415) ^ extract<7:0>(v6425)))))))
  t263 = concat(0x0, (((((~(v6312) & ~(v6316)) == 1) ? 0x1 : 0x0) | (((v6336 == 1) ? 0x1 : 0x0) & v5863)) & (((v6312 | v6316) == 1) ? 0x1 : 0x0)))
  t264 = concat(0x1fff, ((v6708 == 1) ? 0x1 : 0x0))
  t265 = concat(0x1fff, (((v6708 == 1) ? 0x1 : 0x0) & (((((~(v6312) & ~(v6316)) == 1) ? 0x1 : 0x0) | (((v6336 == 1) ? 0x1 : 0x0) & v5863)) & (((v6312 | v6316) == 1) ? 0x1 : 0x0))))
  t266 = concat(extract<63:8>(v6638), (((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0))
  t267 = concat(extract<63:8>(v6638), ((((~(v6721) & ~(v6725)) == 1) ? 0x1 : 0x0) | (((v6708 == 1) ? 0x1 : 0x0) & (((((~(v6312) & ~(v6316)) == 1) ? 0x1 : 0x0) | (((v6336 == 1) ? 0x1 : 0x0) & v5863)) & (((v6312 | v6316) == 1) ? 0x1 : 0x0)))))
  t268 = zext<?>(v6744)
  t269 = (v6745 << 0x3f)
  t270 = ((extract<0:0>((v6754 >> 0x3f)) == 0) ? v6754 : (v6754 & (v6754 - 0x8000000000000000)))
  t271 = (v6757 - v6759)
  t272 = (v6761 + v6747)
  t273 = zext<?>(v6781)
  t274 = zext<?>(v6805)
  t275 = zext<?>(v6810)
  t276 = zext<?>(v6818)
  t277 = zext<?>(v6823)
  t278 = zext<?>(v6833)
  t279 = zext<?>(v6841)
  t280 = zext<?>(v6851)
  t281 = zext<?>(v6861)
  t282 = (v6871 >> 0x35)
  t283 = zext<?>(v6888)
  t284 = zext<?>(v6897)
  t285 = zext<?>(v6900)
  t286 = zext<?>(v6908)
  t287 = zext<?>(v6918)
  t288 = (v6926 << 0x15)
  t289 = zext<?>(v6935)
  t290 = zext<?>(v6938)
  t291 = (v6939 | v6928)
  t292 = zext<?>(v6953)
  t293 = zext<?>(v6961)
  t294 = zext<?>(v6969)
  t295 = zext<?>(v6979)
  t296 = concat(0x0, (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7006)
  t298 = zext<?>(v7014)
  t299 = zext<?>(v7022)
  t300 = zext<?>(v7038)
  t301 = zext<?>(v7049)
  t302 = zext<?>(v7057)
  t303 = zext<?>(v7065)
  t304 = (v7074 << 0x2a)
  t305 = (v6946 & v7083)
  t306 = (v7085 | v7076)
  t307 = concat(extract<63:8>(v7039), (extract<7:0>(v7038) >> 0x3))
  t308 = concat(extract<63:8>(v6970), ((v7111 == 1) ? 0x1 : 0x0))
  t309 = concat(0x0, ((((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0) & ((v7111 == 1) ? 0x1 : 0x0)))
  t310 = concat(0x0, (((((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0) & ((v7111 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7038) >> 0x3)))
  t311 = zext<?>(v7130)
  t312 = (v7131 << 0x3f)
  t313 = ((extract<0:0>((v7092 >> 0x3f)) == 0) ? v7092 : (v7092 & (v7092 - 0x8000000000000000)))
  t314 = (v7141 - v6795)
  t315 = (v7143 + v7133)
  t316 = (v7159 - v5518)
  t317 = zext<?>(v7324)
  t318 = (v7316 * v7325)
  t319 = -(v7338)
  t320 = (v7344 * v5477)
  t321 = (v7352 + v7338)
  t322 = (v7360 - v7352)
  t323 = (v7412 >> 0x25)
  t324 = zext<?>(v7421)
  t325 = zext<?>(v7424)
  t326 = zext<?>(v7434)
  t327 = zext<?>(v7437)
  t328 = zext<?>(v7445)
  t329 = zext<?>(v7453)
  t330 = zext<?>(v7461)
  t331 = zext<?>(v7471)
  t332 = zext<?>(v7479)
  t333 = zext<?>(v7497)
  t334 = zext<?>(v7500)
  t335 = zext<?>(v7503)
  t336 = -(v7514)
  t337 = zext<?>(v7571)
  t338 = zext<?>(v7579)
  t339 = zext<?>(v7587)
  t340 = concat(0x0, (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v7632)
  t342 = zext<?>(v7643)
  t343 = zext<?>(v7653)
  t344 = zext<?>(v7669)
  t345 = zext<?>(v7680)
  t346 = zext<?>(v7688)
  t347 = zext<?>(v7696)
  t348 = zext<?>(v7699)
  t349 = zext<?>(v7715)
  t350 = (v7716 << 0x15)
  t351 = (v7588 | v7726)
  t352 = zext<?>(v7740)
  t353 = zext<?>(v7766)
  t354 = concat(0x0, (((~(v7783) & ~(v7787)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v7791)
  t356 = concat(0x0, ((v7812 == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v7816)
  t358 = zext<?>(v7819)
  t359 = zext<?>(v7827)
  t360 = zext<?>(v7835)
  t361 = zext<?>(v7846)
  t362 = zext<?>(v7862)
  t363 = (v7733 & v7871)
  t364 = zext<?>(v7880)
  t365 = (v7863 << 0x2a)
  t366 = (v7873 | v7888)
  t367 = concat(0x3ffffffff, (((~(v7911) & ~(v7915)) == 1) ? 0x1 : 0x0))
  t368 = concat(0x7fff001ff0, (((~(v7928) & ~(v7932)) == 1) ? 0x1 : 0x0))
  t369 = concat(0x0, (((v7812 == 1) ? 0x1 : 0x0) & (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0)))
  t370 = concat(0x0, ((((~(v7783) & ~(v7787)) == 1) ? 0x1 : 0x0) | (((v7812 == 1) ? 0x1 : 0x0) & (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0))))
  t371 = concat(extract<63:8>(v7767), ((v8013 == 1) ? 0x1 : 0x0))
  t372 = concat(extract<63:8>(v7767), (((v8013 == 1) ? 0x1 : 0x0) & ((((~(v7783) & ~(v7787)) == 1) ? 0x1 : 0x0) | (((v7812 == 1) ? 0x1 : 0x0) & (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0)))))
  t373 = concat(extract<63:8>(v7767), ((((v8013 == 1) ? 0x1 : 0x0) & ((((~(v7783) & ~(v7787)) == 1) ? 0x1 : 0x0) | (((v7812 == 1) ? 0x1 : 0x0) & (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0)))) | (((~(v7928) & ~(v7932)) == 1) ? 0x1 : 0x0)))
  t374 = concat(extract<63:8>(v7767), (((((v8013 == 1) ? 0x1 : 0x0) & ((((~(v7783) & ~(v7787)) == 1) ? 0x1 : 0x0) | (((v7812 == 1) ? 0x1 : 0x0) & (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0)))) | (((~(v7928) & ~(v7932)) == 1) ? 0x1 : 0x0)) ^ (((~(v7911) & ~(v7915)) == 1) ? 0x1 : 0x0)))
  t375 = zext<?>(v8039)
  t376 = (v8040 << 0x3f)
  t377 = ((extract<0:0>((v7895 >> 0x3f)) == 0) ? v7895 : (v7895 & (v7895 - 0x8000000000000000)))
  t378 = (v8050 - v8052)
  t379 = (v8054 + v8042)
  t380 = (v8136 - v8129)
  t381 = (v8138 + v8146)
  t382 = (v8129 + v8158)
  t383 = -(v8162)
  t384 = (v8172 + v8146)
  t385 = (v8194 - v8162)
  t386 = (v8217 + v8209)
  t387 = (v8227 - v8170)
  t388 = (v8271 + v8263)
  t389 = (v8315 * v7325)
  t390 = (v8346 + v8338)
  t391 = (v8348 - v8323)
  t392 = (v8356 * v5477)
  t393 = (v8338 + v4818)
  t394 = (v8368 - v8323)
  t395 = (v8323 + v8329)
  t396 = (v8376 - v8364)
  t397 = (v8384 + v8364)
  t398 = (v8408 + v8400)
  t399 = (v8745 * v8747)
  t400 = (v8753 * v8747)
  t401 = (v8759 + v8755)
  t402 = (v8781 + v8773)
  t403 = (v8795 + v8803)
  t404 = (v8819 + v8811)
  t405 = (v8833 + v8803)
  t406 = (v8749 + v8492)
  t407 = (v8901 + v8893)
  t408 = (v8903 + v5365)
  t409 = (v9073 * v9071)
  t410 = (v9079 >> 0x20)
  t411 = (v9088 >> 0x3c)
  t412 = (v9081 >> (zext<64>(extract<7:0>(v9090)) & 0x3f))
  t413 = (v9097 ^ v9075)
  t414 = (v9104 * v9071)
  t415 = (v9111 ^ v9069)
  t416 = (v9122 * v9115)
  t417 = (v9128 ^ v9069)
  t418 = (v9130 ^ v9124)
  t419 = (v9144 * v9115)
  t420 = (v9150 ^ v9146)
  t421 = (v9159 * v9115)
  t422 = (v9165 - v9161)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = (extract<31:0>(v3053) & 0x3d2df0)
  t508 = (v3035 - v3028)
  t509 = (extract<31:0>(v3083) | v3060)
  t510 = (v3028 - v3021)
  t511 = (extract<31:0>(v3044) + zext<?>(v3095))
  t512 = (v3101 - v3085)
  t513 = (v3110 + 0x11e96f8)
  t514 = extract<63:56>(v3135)
  t515 = extract<55:48>(v3135)
  t516 = extract<47:40>(v3135)
  t517 = extract<39:32>(v3135)
  t518 = extract<31:24>(v3135)
  t519 = extract<23:16>(v3135)
  t520 = extract<15:8>(v3135)
  t521 = (v4016 - v4023)
  t522 = (extract<31:0>(v4035) & extract<31:0>(v3965))
  t523 = extract<63:56>(v4038)
  t524 = extract<55:48>(v4038)
  t525 = extract<47:40>(v4038)
  t526 = extract<39:32>(v4038)
  t527 = extract<31:24>(v4037)
  t528 = extract<23:16>(v4037)
  t529 = extract<15:8>(v4037)
  t530 = extract<63:56>(v4378)
  t531 = extract<55:48>(v4378)
  t532 = extract<47:40>(v4378)
  t533 = extract<39:32>(v4378)
  t534 = extract<31:24>(v4378)
  t535 = extract<23:16>(v4378)
  t536 = extract<15:8>(v4378)
  t537 = extract<63:56>(v4391)
  t538 = extract<55:48>(v4391)
  t539 = extract<47:40>(v4391)
  t540 = extract<39:32>(v4391)
  t541 = extract<31:24>(v4391)
  t542 = extract<23:16>(v4391)
  t543 = extract<15:8>(v4391)
  t544 = extract<63:56>(v4404)
  t545 = extract<55:48>(v4404)
  t546 = extract<47:40>(v4404)
  t547 = extract<39:32>(v4404)
  t548 = extract<31:24>(v4404)
  t549 = extract<23:16>(v4404)
  t550 = extract<15:8>(v4404)
  t551 = extract<63:56>(v4430)
  t552 = extract<55:48>(v4430)
  t553 = extract<47:40>(v4430)
  t554 = extract<39:32>(v4430)
  t555 = extract<31:24>(v4430)
  t556 = extract<23:16>(v4430)
  t557 = extract<15:8>(v4430)
  t558 = extract<63:56>(v4443)
  t559 = extract<55:48>(v4443)
  t560 = extract<47:40>(v4443)
  t561 = extract<39:32>(v4443)
  t562 = extract<31:24>(v4443)
  t563 = extract<23:16>(v4443)
  t564 = extract<15:8>(v4443)
  t565 = extract<63:56>(v4458)
  t566 = extract<55:48>(v4458)
  t567 = extract<47:40>(v4458)
  t568 = extract<39:32>(v4458)
  t569 = extract<31:24>(v4458)
  t570 = extract<23:16>(v4458)
  t571 = extract<15:8>(v4458)
  t572 = extract<63:56>(v4824)
  t573 = extract<55:48>(v4824)
  t574 = extract<47:40>(v4824)
  t575 = extract<39:32>(v4824)
  t576 = extract<31:24>(v4824)
  t577 = extract<23:16>(v4824)
  t578 = extract<15:8>(v4824)
  t579 = extract<63:56>(v4818)
  t580 = extract<55:48>(v4818)
  t581 = extract<47:40>(v4818)
  t582 = extract<39:32>(v4818)
  t583 = extract<31:24>(v4818)
  t584 = extract<23:16>(v4818)
  t585 = extract<15:8>(v4818)
  t586 = extract<31:0>(v4857)
  t587 = (v4866 & 0xfffff)
  t588 = extract<31:0>((0xffff9 + v4857))
  t589 = (v4877 & 0xfffff)
  t590 = (v4880 - v4869)
  t591 = extract<31:0>(v4824)
  t592 = (extract<31:0>(v4899) - 0x1)
  t593 = (v4907 >> 0xb)
  t594 = (v4915 & 0x1)
  t595 = extract<31:0>(v4933)
  t596 = extract<63:56>(v4857)
  t597 = extract<55:48>(v4857)
  t598 = extract<47:40>(v4857)
  t599 = extract<39:32>(v4857)
  t600 = extract<31:24>(v4857)
  t601 = extract<23:16>(v4857)
  t602 = extract<15:8>(v4857)
  t603 = extract<63:56>(v4957)
  t604 = extract<55:48>(v4957)
  t605 = extract<47:40>(v4957)
  t606 = extract<39:32>(v4957)
  t607 = extract<31:24>(v4957)
  t608 = extract<23:16>(v4957)
  t609 = extract<15:8>(v4957)
  t610 = extract<31:0>(v4957)
  t611 = (((extract<7:0>(v4957) ^ (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923))))) & extract<7:0>(v4957)) ^ (((v5239 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4933) ^ extract<7:0>(v4923)) & extract<7:0>(v4933)) ^ extract<7:0>(v4923)))))
  t612 = zext<?>(v5339)
  t613 = extract<63:56>(v5365)
  t614 = extract<55:48>(v5365)
  t615 = extract<47:40>(v5365)
  t616 = extract<39:32>(v5365)
  t617 = extract<31:24>(v5365)
  t618 = extract<23:16>(v5365)
  t619 = extract<15:8>(v5365)
  t620 = extract<31:0>(v5384)
  t621 = (v5386 | extract<31:0>(v5389))
  t622 = extract<31:0>((v5389 + (v5384 * 0x2)))
  t623 = (v5399 - v5391)
  t624 = extract<31:0>((v5384 + v5389))
  t625 = (v5411 - v5391)
  t626 = extract<31:0>((0x1 + v5384))
  t627 = (v5418 & v5427)
  t628 = (v5402 + 0x1)
  t629 = (v5440 - v5432)
  t630 = extract<63:56>(v5477)
  t631 = extract<55:48>(v5477)
  t632 = extract<47:40>(v5477)
  t633 = extract<39:32>(v5477)
  t634 = extract<63:56>(v5499)
  t635 = extract<55:48>(v5499)
  t636 = extract<47:40>(v5499)
  t637 = extract<39:32>(v5499)
  t638 = extract<31:24>(v5499)
  t639 = extract<23:16>(v5499)
  t640 = extract<15:8>(v5499)
  t641 = extract<63:56>(v5518)
  t642 = extract<55:48>(v5518)
  t643 = extract<47:40>(v5518)
  t644 = extract<39:32>(v5518)
  t645 = extract<31:24>(v5518)
  t646 = extract<23:16>(v5518)
  t647 = extract<15:8>(v5518)
  t648 = extract<63:56>(v5533)
  t649 = extract<55:48>(v5533)
  t650 = extract<47:40>(v5533)
  t651 = extract<39:32>(v5533)
  t652 = extract<31:24>(v5533)
  t653 = extract<23:16>(v5533)
  t654 = extract<15:8>(v5533)
  t655 = extract<31:0>(v5554)
  t656 = (v5556 & 0x1fffff)
  t657 = (v5411 & 0x1fffff)
  t658 = (v5418 & 0x1fffff)
  t659 = (v5427 & 0x1fffff)
  t660 = (v5440 & 0x1fffff)
  t661 = (v5450 & 0x1fffff)
  t662 = extract<31:0>(v5618)
  t663 = (v5625 & 0x1fffff)
  t664 = (v5636 | extract<31:0>(v5611))
  t665 = (v5559 - v5567)
  t666 = (((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0)
  t667 = extract<31:0>(v5662)
  t668 = extract<31:0>((v5618 + v5611))
  t669 = extract<63:56>(v5618)
  t670 = extract<55:48>(v5618)
  t671 = extract<47:40>(v5618)
  t672 = extract<39:32>(v5618)
  t673 = extract<31:24>(v5618)
  t674 = extract<23:16>(v5618)
  t675 = extract<15:8>(v5618)
  t676 = (v5671 + extract<31:0>(v5662))
  t677 = (v5685 & 0x1fffff)
  t678 = (v5685 - v5639)
  t679 = (v5583 - v5559)
  t680 = (v5721 + zext<?>(v5715))
  t681 = (v5724 & 0x7ff)
  t682 = (v5575 - v5591)
  t683 = (v5575 - v5567)
  t684 = (((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0)
  t685 = extract<31:0>(v5777)
  t686 = (v5704 - extract<31:0>(v5777))
  t687 = (v5786 & 0x1fffff)
  t688 = extract<31:0>((v5736 + v5760))
  t689 = (v5805 + v5786)
  t690 = (v5808 & 0x1fffff)
  t691 = extract<31:24>(v5819)
  t692 = extract<23:16>(v5819)
  t693 = extract<15:8>(v5819)
  t694 = extract<7:0>(v5819)
  t695 = (v5786 & v5735)
  t696 = (v5599 - v5591)
  t697 = extract<31:0>(v5857)
  t698 = (v5834 + extract<31:0>(v5857))
  t699 = (v5808 - v5866)
  t700 = extract<63:56>(v5893)
  t701 = extract<55:48>(v5893)
  t702 = extract<47:40>(v5893)
  t703 = extract<39:32>(v5893)
  t704 = extract<31:24>(v5893)
  t705 = extract<23:16>(v5893)
  t706 = extract<15:8>(v5893)
  t707 = (v5875 & 0x1fffff)
  t708 = extract<31:24>(v5911)
  t709 = extract<23:16>(v5911)
  t710 = extract<15:8>(v5911)
  t711 = extract<7:0>(v5911)
  t712 = extract<63:56>(v5928)
  t713 = extract<55:48>(v5928)
  t714 = extract<47:40>(v5928)
  t715 = extract<39:32>(v5928)
  t716 = extract<31:24>(v5928)
  t717 = extract<23:16>(v5928)
  t718 = extract<15:8>(v5928)
  t719 = extract<31:0>(v5948)
  t720 = (v5955 & 0x1fffff)
  t721 = extract<31:24>(v5958)
  t722 = extract<23:16>(v5958)
  t723 = extract<15:8>(v5958)
  t724 = extract<7:0>(v5958)
  t725 = extract<31:0>((v5948 + v5928))
  t726 = (extract<31:0>(v5948) | extract<31:0>(v5928))
  t727 = (v5628 - v5696)
  t728 = (extract<31:0>(v5611) + v6001)
  t729 = (v6004 & 0x1fffff)
  t730 = extract<31:0>(v6027)
  t731 = (v6029 & v6001)
  t732 = (v6032 | extract<31:0>(v5999))
  t733 = (v5797 - v5696)
  t734 = extract<31:0>(v6063)
  t735 = (((~(v6057) & ~(v6061)) == 1) ? 0x1 : 0x0)
  t736 = (v5639 + v6075)
  t737 = -(v6078)
  t738 = (v6087 & 0x1fffff)
  t739 = extract<31:0>(v6110)
  t740 = (v6112 & v6075)
  t741 = (v6115 | v6065)
  t742 = (v5973 + v6040)
  t743 = (v6131 & 0x1fffff)
  t744 = extract<31:24>(v6144)
  t745 = extract<23:16>(v6144)
  t746 = extract<15:8>(v6144)
  t747 = extract<7:0>(v6144)
  t748 = (v6131 - v5976)
  t749 = (v6159 - v6123)
  t750 = (v6168 & 0x1fffff)
  t751 = extract<31:24>(v6179)
  t752 = extract<23:16>(v6179)
  t753 = extract<15:8>(v6179)
  t754 = extract<7:0>(v6179)
  t755 = (v5735 + extract<31:0>(v6201))
  t756 = extract<31:0>(v6223)
  t757 = (v6225 & extract<31:0>(v6201))
  t758 = extract<31:24>(v6228)
  t759 = extract<23:16>(v6228)
  t760 = extract<15:8>(v6228)
  t761 = extract<7:0>(v6228)
  t762 = (v5797 - v5819)
  t763 = (((v6254 | v6258) == 1) ? 0x1 : 0x0)
  t764 = extract<31:0>(v6260)
  t765 = (v6266 | v6228)
  t766 = (v6269 + v6168)
  t767 = (v6277 & 0x1fffff)
  t768 = extract<31:24>(v6288)
  t769 = extract<23:16>(v6288)
  t770 = extract<15:8>(v6288)
  t771 = extract<7:0>(v6288)
  t772 = (v5911 - v5819)
  t773 = (((v6312 | v6316) == 1) ? 0x1 : 0x0)
  t774 = extract<31:0>(v6338)
  t775 = (v6340 & extract<31:0>(v5857))
  t776 = extract<31:24>(v6343)
  t777 = extract<23:16>(v6343)
  t778 = extract<15:8>(v6343)
  t779 = extract<7:0>(v6343)
  t780 = (v6343 | extract<31:0>(v6318))
  t781 = (v6277 - v6358)
  t782 = extract<63:56>(v6395)
  t783 = extract<55:48>(v6395)
  t784 = extract<47:40>(v6395)
  t785 = extract<39:32>(v6395)
  t786 = extract<31:24>(v6395)
  t787 = extract<23:16>(v6395)
  t788 = extract<15:8>(v6395)
  t789 = extract<31:0>(v6415)
  t790 = (v6366 & 0x1fffff)
  t791 = (v5958 - v6144)
  t792 = (v6040 + extract<31:0>(v5928))
  t793 = (v6484 & 0x1fffff)
  t794 = (v6179 - v6144)
  t795 = (v6123 + v5976)
  t796 = -(v6552)
  t797 = (v6561 & 0x1fffff)
  t798 = (v6179 - v6288)
  t799 = (v6450 - v6288)
  t800 = zext<?>(v6743)
  t801 = (extract<31:0>(v6777) & 0x7ff)
  t802 = extract<31:0>(v6803)
  t803 = (v6805 & 0x1fffff)
  t804 = extract<31:0>((0x1 + v6803))
  t805 = (v6818 & 0x1fffff)
  t806 = (v6818 << 0xb)
  t807 = (v6818 >> 0x8)
  t808 = (v6841 & 0xfff)
  t809 = (v6823 >> 0x14)
  t810 = (v6823 - v6810)
  t811 = (extract<31:0>(v6873) + zext<?>(v6882))
  t812 = extract<31:0>((v6862 + (v6889 * 0x2)))
  t813 = (v6897 & 0xfff)
  t814 = (v6833 & 0x1ff800)
  t815 = (v6908 | v6781)
  t816 = extract<31:0>(v6869)
  t817 = (v6935 & 0x1fffff)
  t818 = (v6900 << 0xc)
  t819 = (v6851 | v6953)
  t820 = (v6953 & 0xff000)
  t821 = (v6961 & 0xfffff)
  t822 = (v6781 - v6918)
  t823 = (v6979 >> 0x2)
  t824 = (v6888 >> 0x7)
  t825 = (v7014 & 0xf)
  t826 = (v6979 - v6969)
  t827 = (v7022 + zext<?>(v7032))
  t828 = (v7038 << 0x12)
  t829 = (v7049 | v7006)
  t830 = (v7057 + extract<31:0>(v7002))
  t831 = (v7065 & 0x1fffff)
  t832 = (((((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0) & ((v7111 == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7038) >> 0x3))
  t833 = zext<?>(v7129)
  t834 = extract<63:56>(v7203)
  t835 = extract<55:48>(v7203)
  t836 = extract<47:40>(v7203)
  t837 = extract<39:32>(v7203)
  t838 = extract<31:24>(v7203)
  t839 = extract<23:16>(v7203)
  t840 = extract<15:8>(v7203)
  t841 = extract<31:0>(v4430)
  t842 = extract<63:56>(v7325)
  t843 = extract<55:48>(v7325)
  t844 = extract<47:40>(v7325)
  t845 = extract<39:32>(v7325)
  t846 = extract<31:0>(v7414)
  t847 = (v7421 & 0x7fff)
  t848 = extract<31:0>(v7432)
  t849 = (v7434 << 0xf)
  t850 = (v7424 | v7437)
  t851 = (v7445 & 0xfffff)
  t852 = (extract<31:0>(v7414) << 0x14)
  t853 = (extract<31:0>(v7469) & 0x1f)
  t854 = (v7471 << 0xf)
  t855 = extract<31:0>((v7489 + v7462))
  t856 = extract<31:0>((v7462 + v7489))
  t857 = (v7500 + 0x10)
  t858 = extract<63:56>(v7539)
  t859 = extract<55:48>(v7539)
  t860 = extract<47:40>(v7539)
  t861 = extract<39:32>(v7539)
  t862 = extract<31:24>(v7539)
  t863 = extract<23:16>(v7539)
  t864 = extract<15:8>(v7539)
  t865 = (v7437 & 0xf8000)
  t866 = (v7497 & 0x1fffff)
  t867 = (v7503 & 0x1fffff)
  t868 = -(v7579)
  t869 = extract<31:0>(v7630)
  t870 = (v7453 >> 0x1)
  t871 = (extract<31:0>(v7651) >> 0x5)
  t872 = (v7453 - v7571)
  t873 = (v7653 + zext<?>(v7663))
  t874 = (v7669 << 0x13)
  t875 = (v7680 | v7643)
  t876 = extract<31:0>((v7689 + v7633))
  t877 = (v7696 & 0x1fffff)
  t878 = (v7587 - v7579)
  t879 = ((v7632 + v7688) + zext<?>(v7709))
  t880 = (v7715 & 0x1fffff)
  t881 = (v7669 >> 0x2)
  t882 = -(v7699)
  t883 = (v7688 + extract<31:0>(v7630))
  t884 = (v7791 & 0x1fffff)
  t885 = extract<31:0>(v7814)
  t886 = (v7816 & extract<31:0>(v7630))
  t887 = (v7819 | extract<31:0>(v7789))
  t888 = (v7827 + v7766)
  t889 = (v7835 & 0x1fffff)
  t890 = (v7740 - v7699)
  t891 = (v7835 + zext<?>(v7856))
  t892 = (0x1fffff & v7862)
  t893 = (v7846 - v7880)
  t894 = -(v7846)
  t895 = extract<63:56>(v7942)
  t896 = extract<55:48>(v7942)
  t897 = extract<47:40>(v7942)
  t898 = extract<39:32>(v7942)
  t899 = extract<31:24>(v7942)
  t900 = extract<23:16>(v7942)
  t901 = extract<15:8>(v7942)
  t902 = extract<63:56>(v7955)
  t903 = extract<55:48>(v7955)
  t904 = extract<47:40>(v7955)
  t905 = extract<39:32>(v7955)
  t906 = extract<31:24>(v7955)
  t907 = extract<23:16>(v7955)
  t908 = extract<15:8>(v7955)
  t909 = extract<63:56>(v7404)
  t910 = extract<55:48>(v7404)
  t911 = extract<47:40>(v7404)
  t912 = extract<39:32>(v7404)
  t913 = extract<31:24>(v7404)
  t914 = extract<23:16>(v7404)
  t915 = extract<15:8>(v7404)
  t916 = (((((v8013 == 1) ? 0x1 : 0x0) & ((((~(v7783) & ~(v7787)) == 1) ? 0x1 : 0x0) | (((v7812 == 1) ? 0x1 : 0x0) & (((~(v7624) & ~(v7628)) == 1) ? 0x1 : 0x0)))) | (((~(v7928) & ~(v7932)) == 1) ? 0x1 : 0x0)) ^ (((~(v7911) & ~(v7915)) == 1) ? 0x1 : 0x0))
  t917 = zext<?>(v8038)
  t918 = extract<63:56>(v8106)
  t919 = extract<55:48>(v8106)
  t920 = extract<47:40>(v8106)
  t921 = extract<39:32>(v8106)
  t922 = extract<31:24>(v8106)
  t923 = extract<23:16>(v8106)
  t924 = extract<15:8>(v8106)
  t925 = extract<63:56>(v8285)
  t926 = extract<55:48>(v8285)
  t927 = extract<47:40>(v8285)
  t928 = extract<39:32>(v8285)
  t929 = extract<31:24>(v8285)
  t930 = extract<23:16>(v8285)
  t931 = extract<15:8>(v8285)
  t932 = extract<63:56>(v8424)
  t933 = extract<55:48>(v8424)
  t934 = extract<47:40>(v8424)
  t935 = extract<39:32>(v8424)
  t936 = extract<31:24>(v8424)
  t937 = extract<23:16>(v8424)
  t938 = extract<15:8>(v8424)
  t939 = extract<63:56>(v8965)
  t940 = extract<55:48>(v8965)
  t941 = extract<47:40>(v8965)
  t942 = extract<39:32>(v8965)
  t943 = extract<31:24>(v8965)
  t944 = extract<23:16>(v8965)
  t945 = extract<15:8>(v8965)
  t946 = extract<63:56>(v8997)
  t947 = extract<55:48>(v8997)
  t948 = extract<47:40>(v8997)
  t949 = extract<39:32>(v8997)
  t950 = extract<31:24>(v8997)
  t951 = extract<23:16>(v8997)
  t952 = extract<15:8>(v8997)
  t953 = extract<63:56>(v8995)
  t954 = extract<55:48>(v8995)
  t955 = extract<47:40>(v8995)
  t956 = extract<39:32>(v8995)
  t957 = extract<31:24>(v8995)
  t958 = extract<23:16>(v8995)
  t959 = extract<15:8>(v8995)
  t960 = extract<7:0>(v9161)
  t961 = (0x2 * extract<7:0>(v9161))
  t962 = (0x3 * extract<7:0>(v9161))
  t963 = (0x4 * extract<7:0>(v9161))
  t964 = (0x5 * extract<7:0>(v9161))
  t965 = (0x6 * extract<7:0>(v9161))
  t966 = (0x7 * extract<7:0>(v9161))
  t967 = (0x8 * extract<7:0>(v9161))
  t968 = (0x9 * extract<7:0>(v9161))
  t969 = (0xa * extract<7:0>(v9161))
  t970 = (0xb * extract<7:0>(v9161))
  t971 = (0xc * extract<7:0>(v9161))
  t972 = (0xd * extract<7:0>(v9161))
  t973 = (0xe * extract<7:0>(v9161))
  t974 = (0xf * extract<7:0>(v9161))
  t975 = (0x10 * extract<7:0>(v9161))
  t976 = (0x11 * extract<7:0>(v9161))
  t977 = (0x12 * extract<7:0>(v9161))
  t978 = (0x13 * extract<7:0>(v9161))
  t979 = (0x14 * extract<7:0>(v9161))
  t980 = (0x15 * extract<7:0>(v9161))
  t981 = (0x16 * extract<7:0>(v9161))
  t982 = (0x17 * extract<7:0>(v9161))
  t983 = (0x18 * extract<7:0>(v9161))
  t984 = (0x19 * extract<7:0>(v9161))
  t985 = (0x1a * extract<7:0>(v9161))
  t986 = (0x1b * extract<7:0>(v9161))
  t987 = (0x1c * extract<7:0>(v9161))
  t988 = (0x1d * extract<7:0>(v9161))
  t989 = (0x1e * extract<7:0>(v9161))
  t990 = (0x1f * extract<7:0>(v9161))
  t991 = (0x20 * extract<7:0>(v9161))
  t992 = (0x21 * extract<7:0>(v9161))
  t993 = (0x22 * extract<7:0>(v9161))
  t994 = (0x23 * extract<7:0>(v9161))
  t995 = (0x24 * extract<7:0>(v9161))
  t996 = (0x25 * extract<7:0>(v9161))
  t997 = (0x26 * extract<7:0>(v9161))
  t998 = (0x27 * extract<7:0>(v9161))
  t999 = (0x28 * extract<7:0>(v9161))
  t1000 = (0x29 * extract<7:0>(v9161))
  t1001 = (0x2a * extract<7:0>(v9161))
  t1002 = (0x2b * extract<7:0>(v9161))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401636c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140775caf: mov rbp, rsp
    rbp = v2770;

    // 0x140775cb9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140775cc1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140775cd0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140775d21: mov r11, rdx
    r11 = v2881;

    // 0x140775d31: sub r9, rsi
    r9 = v2895;

    // 0x140775d34: mov rdx, rax
    rdx = v2811;

    // 0x140775d41: add rdx, rsi
    rdx = v2913;

    // 0x140775d44: mov rsi, rdx
    rsi = v2932;

    // 0x140775d47: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140775d53: mov rax, r11
    rax = v2883;

    // 0x140775d5a: add rsi, r9
    rsi = v2940;

    // 0x140775d6b: mov r11, rdx
    r11 = v2942;

    // 0x140775d6e: and r11, r9
    r11 = t1;

    // 0x140775d71: add r11, r11
    r11 = t2;

    // 0x140775d74: add r9, rdx
    r9 = t3;

    // 0x140775d77: mov r10, r9
    r10 = v2999;

    // 0x140775d7a: sub r9, r11
    r9 = t4;

    // 0x140775d87: mov rbx, rdx
    rbx = v2942;

    // 0x140775d8a: and rbx, r11
    rbx = t5;

    // 0x140775d8d: and r10, r11
    r10 = t6;

    // 0x140775d90: and r9, r11
    r9 = t7;

    // 0x140775d93: mov rsi, rdx
    rsi = v2942;

    // 0x140775d96: shr rsi, 0x27
    rsi = t8;

    // 0x140775d9a: mov r11, rdx
    r11 = v2942;

    // 0x140775d9d: shr r11, 0x26
    r11 = t9;

    // 0x140775da1: and r11d, 0x3d2df0
    r11 = t10;

    // 0x140775dae: seta r14b
    r14 = t11;

    // 0x140775db2: or r14d, r11d
    r14 = t12;

    // 0x140775db8: adc esi, 0
    rsi = t13;

    // 0x140775dbb: sub esi, r14d
    rsi = t14;

    // 0x140775dbe: add esi, 0x11e96f8
    rsi = t15;

    // 0x140775dc4: shl rsi, 0x27
    rsi = t16;

    // 0x140775dc8: or rsi, r9
    rsi = t17;

    // 0x140775df3: sub r9, rdi
    r9 = v3180;

    // 0x140775df9: add rsi, rdi
    rsi = v3200;

    // 0x140775e00: add rsi, r9
    rsi = v3208;

    // 0x140775e1e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140775e64: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2794;

    // 0x140775e76: add rdi, rax
    rdi = v3339;

    // 0x140775e91: mov r10, rax
    r10 = v3351;

    // 0x140775e94: xor r10, r8
    r10 = v3355;

    // 0x140775e9b: mov rcx, r10
    rcx = v3366;

    // 0x140775ea2: mov r9, r10
    r9 = v3366;

    // 0x140775eb9: mov rbx, rax
    rbx = v3351;

    // 0x140775ebc: mov rsi, rax
    rsi = v3351;

    // 0x140775ec3: xor rbx, r11
    rbx = v3402;

    // 0x140775eca: mov rcx, rbx
    rcx = v3426;

    // 0x140775ed1: mov r10, rbx
    r10 = v3426;

    // 0x140775ef3: mov r11, rax
    r11 = v3351;

    // 0x140775ef6: xor r11, r8
    r11 = v3477;

    // 0x140775efd: mov rcx, r11
    rcx = v3488;

    // 0x140775f04: mov rbx, r11
    rbx = v3488;

    // 0x140775f32: mov r8, rax
    r8 = v3351;

    // 0x140775f41: or r10, rcx
    r10 = v3519;

    // 0x140775f51: mov r11, rsi
    r11 = v3406;

    // 0x140775f54: xor r11, r10
    r11 = v3581;

    // 0x140775f5b: mov rcx, r11
    rcx = v3592;

    // 0x140775f62: mov r14, r11
    r14 = v3592;

    // 0x140775f91: imul rdi, rax
    rdi = v3341;

    // 0x140775fa2: mov r11, rdx
    r11 = v2942;

    // 0x140775fa5: xor r11, r8
    r11 = t18;

    // 0x140775fa8: imul r11, r8
    r11 = t19;

    // 0x140775fac: mov rcx, r11
    rcx = v3694;

    // 0x140775faf: shr rcx, 0x3c
    rcx = t20;

    // 0x140775fb3: mov r10, r11
    r10 = v3694;

    // 0x140775fb6: shr r10, 0x20
    r10 = t21;

    // 0x140775fba: shr r10, cl
    r10 = t22;

    // 0x140775fc7: mov r14, rdx
    r14 = v2942;

    // 0x140775fca: xor r14, rbx
    r14 = t23;

    // 0x140775fcd: imul r14, rbx
    r14 = t24;

    // 0x140775fd1: mov rcx, r14
    rcx = v3734;

    // 0x140775fd4: shr rcx, 0x3c
    rcx = t25;

    // 0x140775fd8: mov r15, r14
    r15 = v3734;

    // 0x140775fdb: shr r15, 0x20
    r15 = t26;

    // 0x140775fdf: shr r15, cl
    r15 = t27;

    // 0x140775fe2: xor r10, r11
    r10 = t28;

    // 0x140775fe5: imul r10, r8
    r10 = t29;

    // 0x140775fe9: xor r15, r14
    r15 = t30;

    // 0x140775fec: imul r15, rbx
    r15 = t31;

    // 0x140775ff0: xor r15, r10
    r15 = t32;

    // 0x140775ffd: add r8, r15
    r8 = t33;

    // 0x14077600a: mov rbx, rdx
    rbx = v2942;

    // 0x14077600d: xor rbx, r11
    rbx = t34;

    // 0x140776010: imul rbx, r11
    rbx = t35;

    // 0x140776014: mov rcx, rbx
    rcx = v3813;

    // 0x140776017: shr rcx, 0x3c
    rcx = t36;

    // 0x14077601b: mov r14, rbx
    r14 = v3813;

    // 0x14077601e: shr r14, 0x20
    r14 = t37;

    // 0x140776022: shr r14, cl
    r14 = t38;

    // 0x140776025: xor r14, rbx
    r14 = t39;

    // 0x140776028: imul r14, r11
    r14 = t40;

    // 0x14077602c: xor r14, r10
    r14 = t41;

    // 0x140776039: xor r11, r14
    r11 = t42;

    // 0x140776046: mov r14, rdx
    r14 = v2942;

    // 0x140776049: xor r14, rbx
    r14 = t43;

    // 0x14077604c: imul r14, rbx
    r14 = t44;

    // 0x140776050: mov rcx, r14
    rcx = v3880;

    // 0x140776053: shr rcx, 0x3c
    rcx = t45;

    // 0x140776057: mov r15, r14
    r15 = v3880;

    // 0x14077605a: shr r15, 0x20
    r15 = t46;

    // 0x14077605e: shr r15, cl
    r15 = t47;

    // 0x140776061: xor r15, r14
    r15 = t48;

    // 0x140776064: imul r15, rbx
    r15 = t49;

    // 0x140776068: xor r15, r10
    r15 = t50;

    // 0x140776075: xor rcx, r15
    rcx = t51;

    // 0x140776086: or rcx, r11
    rcx = t52;

    // 0x140776089: sete bl
    rbx = t53;

    // 0x140776096: xor rdx, r11
    rdx = t54;

    // 0x140776099: imul rdx, r11
    rdx = t55;

    // 0x14077609d: mov rcx, rdx
    rcx = v3976;

    // 0x1407760a0: shr rcx, 0x3c
    rcx = t56;

    // 0x1407760a4: mov r14, rdx
    r14 = v3976;

    // 0x1407760a7: shr r14, 0x20
    r14 = t57;

    // 0x1407760ab: shr r14, cl
    r14 = t58;

    // 0x1407760ae: xor r14, rdx
    r14 = t59;

    // 0x1407760b1: imul r14, r11
    r14 = t60;

    // 0x1407760b5: xor r14, r10
    r14 = t61;

    // 0x1407760ca: sete al
    rax = t62;

    // 0x1407760cd: and eax, ebx
    rax = t63;

    // 0x1407760d6: imul r8, rax
    r8 = t64;

    // 0x1407760e4: sub r10, r8
    r10 = t65;

    // 0x1407760f6: mov rbx, r13
    rbx = v3333;

    // 0x1407760f9: xor rbx, r11
    rbx = v4074;

    // 0x140776100: mov rcx, rbx
    rcx = v4085;

    // 0x140776107: mov rsi, rbx
    rsi = v4085;

    // 0x140776111: add r10, r8
    r10 = v4056;

    // 0x140776125: mov r11, r13
    r11 = v3333;

    // 0x140776128: xor r11, r8
    r11 = v4133;

    // 0x14077612f: mov rcx, r11
    rcx = v4144;

    // 0x140776136: mov rbx, r11
    rbx = v4144;

    // 0x140776161: mov rbx, r13
    rbx = v3333;

    // 0x140776164: xor rbx, r8
    rbx = v4200;

    // 0x14077616b: mov rcx, rbx
    rcx = v4211;

    // 0x140776172: mov r14, rbx
    r14 = v4211;

    // 0x140776193: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2807;

    // 0x14077619c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2883;

    // 0x1407761b0: sub r8, r10
    r8 = t66;

    // 0x1407761c7: mov r14, r13
    r14 = v3333;

    // 0x1407761ca: xor r14, r11
    r14 = v4314;

    // 0x1407761d1: mov rcx, r14
    rcx = v4325;

    // 0x1407761d8: mov r15, r14
    r15 = v4325;

    // 0x1407761e9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1407761f4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1407761fd: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140776206: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140776221: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140776230: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140776249: mov rax, qword ptr [rbp - 0x20]
    rax = v3135;

    // 0x14077624d: mov r12, qword ptr [rbp - 0x40]
    r12 = v2961;

    // 0x14077627b: mov r11, rcx
    r11 = v4514;

    // 0x14077628c: xor r13, rax
    r13 = v4534;

    // 0x140776293: mov rcx, r13
    rcx = v4543;

    // 0x14077629a: mov rbx, r13
    rbx = v4543;

    // 0x1407762b5: mov rax, rbx
    rax = v4583;

    // 0x1407762b8: sub rax, r10
    rax = t67;

    // 0x1407762bb: sub rax, r8
    rax = v4603;

    // 0x1407762c8: add rsi, rax
    rsi = t68;

    // 0x1407762d5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3351;

    // 0x1407762d9: xor rdx, rax
    rdx = v4629;

    // 0x1407762e0: mov rcx, rdx
    rcx = v4640;

    // 0x1407762e7: mov rbx, rdx
    rbx = v4640;

    // 0x14077630a: add rax, r10
    rax = v4114;

    // 0x14077630d: mov rdx, rbx
    rdx = v4680;

    // 0x140776310: sub rdx, r10
    rdx = t69;

    // 0x140776313: sub rdx, r8
    rdx = v4714;

    // 0x140776316: sub rdx, rsi
    rdx = v4722;

    // 0x140776319: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3653;

    // 0x14077631d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3318;

    // 0x140776334: sub r12, rax
    r12 = t70;

    // 0x140776342: sub rdx, r12
    rdx = v4730;

    // 0x14077634f: add rdi, rdx
    rdi = t71;

    // 0x140776360: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t72;

    // 0x140776368: mov r8, rcx
    r8 = v4818;

    // 0x14077636b: shr r8, 0x34
    r8 = t73;

    // 0x140776376: mov rsi, rcx
    rsi = v4818;

    // 0x140776379: mov r11, rcx
    r11 = v4818;

    // 0x140776380: shr rsi, 0x20
    rsi = t74;

    // 0x14077638a: mov ecx, esi
    rcx = t75;

    // 0x14077638c: and ecx, r10d
    rcx = t76;

    // 0x14077638f: lea ebx, [rsi + 0xffff9]
    rbx = t77;

    // 0x140776395: and ebx, r10d
    rbx = t78;

    // 0x14077639a: mov ecx, r8d
    rcx = t79;

    // 0x14077639d: adc cx, 0
    rcx = t80;

    // 0x1407763a1: dec ecx
    rcx = t81;

    // 0x1407763a3: shr ecx, 0xb
    rcx = t82;

    // 0x1407763a6: and ecx, 1
    rcx = t83;

    // 0x1407763a9: mov r8, r11
    r8 = v4844;

    // 0x1407763ac: shr r8, 0x3f
    r8 = t84;

    // 0x1407763b0: mov ebx, r8d
    rbx = t85;

    // 0x1407763b3: xor bl, cl
    rbx = t86;

    // 0x1407763b5: and bl, r8b
    rbx = t87;

    // 0x1407763b8: mov r13, r8
    r13 = v4933;

    // 0x1407763bb: xor bl, cl
    rbx = t88;

    // 0x1407763c7: mov r10, rsi
    r10 = v4857;

    // 0x1407763ca: xor r10, r9
    r10 = t89;

    // 0x1407763cd: imul r10, r9
    r10 = t90;

    // 0x1407763d1: mov rcx, r10
    rcx = v4977;

    // 0x1407763d4: shr rcx, 0x3c
    rcx = t91;

    // 0x1407763d8: mov r8, r10
    r8 = v4977;

    // 0x1407763db: shr r8, 0x20
    r8 = t92;

    // 0x1407763df: shr r8, cl
    r8 = t93;

    // 0x1407763ec: mov r14, rsi
    r14 = v4857;

    // 0x1407763ef: xor r14, r11
    r14 = t94;

    // 0x1407763f2: imul r14, r11
    r14 = t95;

    // 0x1407763f6: mov rcx, r14
    rcx = v5017;

    // 0x1407763f9: shr rcx, 0x3c
    rcx = t96;

    // 0x1407763fd: mov r15, r14
    r15 = v5017;

    // 0x140776400: shr r15, 0x20
    r15 = t97;

    // 0x140776404: shr r15, cl
    r15 = t98;

    // 0x140776407: xor r8, r10
    r8 = t99;

    // 0x14077640a: imul r8, r9
    r8 = t100;

    // 0x14077640e: xor r15, r14
    r15 = t101;

    // 0x140776411: imul r15, r11
    r15 = t102;

    // 0x140776415: xor r15, r8
    r15 = t103;

    // 0x140776422: xor r9, r15
    r9 = t104;

    // 0x140776436: mov r11, rsi
    r11 = v4857;

    // 0x140776439: xor r11, r10
    r11 = t105;

    // 0x14077643c: imul r11, r10
    r11 = t106;

    // 0x140776440: mov rcx, r11
    rcx = v5106;

    // 0x140776443: shr rcx, 0x3c
    rcx = t107;

    // 0x140776447: mov r14, r11
    r14 = v5106;

    // 0x14077644a: shr r14, 0x20
    r14 = t108;

    // 0x14077644e: shr r14, cl
    r14 = t109;

    // 0x140776451: xor r14, r11
    r14 = t110;

    // 0x140776454: imul r14, r10
    r14 = t111;

    // 0x140776458: xor r14, r8
    r14 = t112;

    // 0x140776465: xor r10, r14
    r10 = t113;

    // 0x140776472: xor rsi, r11
    rsi = t114;

    // 0x140776475: imul rsi, r11
    rsi = t115;

    // 0x140776479: mov rcx, rsi
    rcx = v5171;

    // 0x14077647c: shr rcx, 0x3c
    rcx = t116;

    // 0x140776480: mov r15, rsi
    r15 = v5171;

    // 0x140776483: shr r15, 0x20
    r15 = t117;

    // 0x140776487: shr r15, cl
    r15 = t118;

    // 0x14077648a: or r10, r9
    r10 = t119;

    // 0x14077648d: xor r15, rsi
    r15 = t120;

    // 0x140776490: imul r15, r11
    r15 = t121;

    // 0x140776494: xor r15, r8
    r15 = t122;

    // 0x1407764a1: xor rcx, r15
    rcx = t123;

    // 0x1407764a4: or rcx, r10
    rcx = t124;

    // 0x1407764a7: setne cl
    rcx = t125;

    // 0x1407764aa: sub rdx, rdi
    rdx = v4794;

    // 0x1407764b7: add r8, rdx
    r8 = t126;

    // 0x1407764ba: add rax, qword ptr [rbp - 0xd8]
    rax = t127;

    // 0x1407764c1: add rax, r12
    rax = v5261;

    // 0x1407764c4: add rax, rdi
    rax = v5269;

    // 0x1407764d1: add rdx, rax
    rdx = t128;

    // 0x1407764d4: not bl
    rbx = t129;

    // 0x1407764d6: and cl, bl
    rcx = t130;

    // 0x1407764df: mov eax, r13d
    rax = t131;

    // 0x1407764e2: xor al, cl
    rax = t132;

    // 0x1407764e4: and al, r13b
    rax = t133;

    // 0x1407764e7: xor al, cl
    rax = t134;

    // 0x1407764e9: movzx eax, al
    rax = t135;

    // 0x1407764fa: add rdx, r8
    rdx = v5287;

    // 0x140776504: mov r12, qword ptr [rbp - 0x10]
    r12 = v4818;

    // 0x140776508: mov eax, r12d
    rax = t136;

    // 0x14077650b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4391;

    // 0x14077650f: or eax, esi
    rax = t137;

    // 0x140776511: lea edx, [rsi + r12*2]
    rdx = t138;

    // 0x140776515: sub edx, eax
    rdx = t139;

    // 0x140776517: lea ecx, [r12 + rsi]
    rcx = t140;

    // 0x14077651b: mov r9, rsi
    r9 = v5389;

    // 0x14077651e: mov ebx, ecx
    rbx = t140;

    // 0x140776520: sub ecx, eax
    rcx = t141;

    // 0x140776522: lea eax, [r12 + 1]
    rax = t142;

    // 0x140776527: mov r11d, ecx
    r11 = t141;

    // 0x14077652a: and ecx, eax
    rcx = t143;

    // 0x14077652c: inc edx
    rdx = t144;

    // 0x14077652e: mov r10d, edx
    r10 = t144;

    // 0x140776531: sub edx, ecx
    rdx = t145;

    // 0x140776533: mov r15, rdx
    r15 = v5451;

    // 0x140776536: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4273;

    // 0x14077653a: or rdi, qword ptr [rbp - 0x68]
    rdi = v2820;

    // 0x14077653e: or rdi, qword ptr [rbp - 0xe0]
    rdi = v4038;

    // 0x140776545: or rdi, qword ptr [rbp - 0x40]
    rdi = v5470;

    // 0x140776550: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3135;

    // 0x140776554: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4378;

    // 0x140776558: sub rsi, rcx
    rsi = t146;

    // 0x14077655f: imul rdi, rsi
    rdi = t147;

    // 0x14077656a: add rcx, rdi
    rcx = t148;

    // 0x140776576: mov r14, r12
    r14 = v5384;

    // 0x140776579: mov ecx, r14d
    rcx = t149;

    // 0x14077657c: and ecx, edx
    rcx = t150;

    // 0x14077657e: and ebx, edx
    rbx = t151;

    // 0x140776580: and r11d, edx
    r11 = t152;

    // 0x140776583: and eax, edx
    rax = t153;

    // 0x140776585: and r10d, edx
    r10 = t154;

    // 0x140776588: and r15d, edx
    r15 = t155;

    // 0x140776591: mov rdi, r9
    rdi = v5414;

    // 0x140776594: shr rdi, 0x15
    rdi = t156;

    // 0x140776598: shr r14, 0x15
    r14 = t157;

    // 0x14077659c: mov r8d, r14d
    r8 = t158;

    // 0x14077659f: and r8d, r12d
    r8 = t159;

    // 0x1407765a2: mov esi, r14d
    rsi = t160;

    // 0x1407765a5: or esi, edi
    rsi = t161;

    // 0x1407765ab: seta dl
    rdx = t162;

    // 0x1407765b1: lea r9d, [r14 + rdi]
    r9 = t163;

    // 0x1407765bc: add r9d, edx
    r9 = t164;

    // 0x1407765bf: mov r13d, r9d
    r13 = t164;

    // 0x1407765c2: and r13d, r12d
    r13 = t165;

    // 0x1407765c5: sub r9d, esi
    r9 = t166;

    // 0x1407765ca: mov ecx, r14d
    rcx = t167;

    // 0x1407765cd: adc ecx, 0
    rcx = t168;

    // 0x1407765d5: and ecx, eax
    rcx = t169;

    // 0x1407765dc: seta al
    rax = t170;

    // 0x1407765df: mov r14, rax
    r14 = v5758;

    // 0x1407765e7: seta al
    rax = t171;

    // 0x1407765ed: sub r9d, eax
    r9 = t172;

    // 0x1407765f0: mov eax, r9d
    rax = t172;

    // 0x1407765f3: and eax, r12d
    rax = t173;

    // 0x1407765f6: lea r11d, [rcx + r14]
    r11 = t174;

    // 0x1407765fa: add r11d, r9d
    r11 = t175;

    // 0x1407765fd: mov edx, r11d
    rdx = t175;

    // 0x140776600: and edx, r12d
    rdx = t176;

    // 0x140776606: and r9d, ecx
    r9 = t177;

    // 0x14077660e: seta dl
    rdx = t178;

    // 0x140776614: add r9d, edx
    r9 = t179;

    // 0x140776617: sub r11d, r9d
    r11 = t180;

    // 0x14077661a: mov edx, r11d
    rdx = t180;

    // 0x14077661d: shl r11, 0x15
    r11 = t181;

    // 0x140776621: or r15, r11
    r15 = t182;

    // 0x140776628: and edx, r12d
    rdx = t183;

    // 0x14077662e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4391;

    // 0x140776632: shr rdx, 0x2a
    rdx = t184;

    // 0x14077663d: mov r15, qword ptr [rbp - 0x10]
    r15 = v4818;

    // 0x140776641: shr r15, 0x2a
    r15 = t185;

    // 0x140776645: mov ebx, r15d
    rbx = t186;

    // 0x140776648: and ebx, r12d
    rbx = t187;

    // 0x140776651: lea ebx, [r15 + rdx]
    rbx = t188;

    // 0x140776655: or r15d, edx
    r15 = t189;

    // 0x14077665e: seta r12b
    r12 = t190;

    // 0x140776662: mov edx, dword ptr [rbp - 0x54]
    rdx = t191;

    // 0x140776665: add edi, edx
    rdi = t192;

    // 0x140776670: sete r8b
    r8 = t193;

    // 0x140776674: mov edi, r8d
    rdi = t194;

    // 0x140776677: and edi, edx
    rdi = t195;

    // 0x140776679: or edi, r12d
    rdi = t196;

    // 0x140776681: seta dl
    rdx = t197;

    // 0x140776684: mov r11d, edx
    r11 = t198;

    // 0x14077668d: mov edx, dword ptr [rbp - 0x58]
    rdx = t199;

    // 0x140776690: add esi, edx
    rsi = t200;

    // 0x140776692: neg esi
    rsi = t201;

    // 0x14077669d: sete r10b
    r10 = t202;

    // 0x1407766a1: mov esi, r10d
    rsi = t203;

    // 0x1407766a4: and esi, edx
    rsi = t204;

    // 0x1407766a6: or esi, r11d
    rsi = t205;

    // 0x1407766a9: add ebx, edi
    rbx = t206;

    // 0x1407766ab: mov edx, ebx
    rdx = t206;

    // 0x1407766b3: and edx, r11d
    rdx = t207;

    // 0x1407766bc: sub ebx, r15d
    rbx = t208;

    // 0x1407766bf: sub ebx, esi
    rbx = t209;

    // 0x1407766c1: mov edx, ebx
    rdx = t209;

    // 0x1407766c3: and edx, r11d
    rdx = t210;

    // 0x1407766cf: mov rdx, r14
    rdx = v5760;

    // 0x1407766d9: add ecx, edx
    rcx = t211;

    // 0x1407766db: sete r13b
    r13 = t212;

    // 0x1407766df: mov ecx, r13d
    rcx = t213;

    // 0x1407766e2: and ecx, edx
    rcx = t214;

    // 0x1407766ed: mov edx, dword ptr [rbp - 0x18]
    rdx = t176;

    // 0x1407766f2: seta r14b
    r14 = t215;

    // 0x1407766fa: mov eax, r14d
    rax = t216;

    // 0x1407766fd: or eax, ecx
    rax = t217;

    // 0x1407766ff: add eax, ebx
    rax = t218;

    // 0x140776701: mov ecx, eax
    rcx = t218;

    // 0x140776703: and ecx, r11d
    rcx = t219;

    // 0x140776711: seta bl
    rbx = t220;

    // 0x14077671e: sete r11b
    r11 = t221;

    // 0x140776722: mov r9d, r11d
    r9 = t222;

    // 0x140776725: and r9d, dword ptr [rbp - 0x60]
    r9 = t223;

    // 0x14077672d: or r9d, ebx
    r9 = t224;

    // 0x140776730: sub eax, r9d
    rax = t225;

    // 0x140776733: mov edx, eax
    rdx = t225;

    // 0x140776735: shl rax, 0x2a
    rax = t226;

    // 0x140776743: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5893;

    // 0x140776747: and rcx, r9
    rcx = t227;

    // 0x14077674a: or rcx, rax
    rcx = t228;

    // 0x140776751: mov r9, qword ptr [rbp - 0x30]
    r9 = v4391;

    // 0x140776755: shr r9, 0x3f
    r9 = t229;

    // 0x140776759: mov eax, r9d
    rax = t230;

    // 0x14077675c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4957;

    // 0x140776763: xor al, cl
    rax = t231;

    // 0x140776765: or r9b, cl
    r9 = t232;

    // 0x140776768: xor r9b, al
    r9 = t233;

    // 0x140776770: and edx, eax
    rdx = t234;

    // 0x140776772: mov ecx, dword ptr [rbp - 0x8c]
    rcx = t207;

    // 0x14077677e: seta al
    rax = t235;

    // 0x140776781: and r8b, byte ptr [rbp - 0x54]
    r8 = t236;

    // 0x140776785: or r12b, r8b
    r12 = t237;

    // 0x140776788: add edi, dword ptr [rbp - 0xf8]
    rdi = t238;

    // 0x140776794: sete dil
    rdi = t239;

    // 0x140776798: and dil, r12b
    rdi = t240;

    // 0x14077679b: or dil, al
    rdi = t241;

    // 0x14077679e: xor dil, r9b
    rdi = t242;

    // 0x1407767a1: mov r8d, dword ptr [rbp - 0x90]
    r8 = t210;

    // 0x1407767ab: seta al
    rax = t243;

    // 0x1407767ae: and r10b, byte ptr [rbp - 0x58]
    r10 = t244;

    // 0x1407767b2: mov ecx, dword ptr [rbp - 0x9c]
    rcx = t245;

    // 0x1407767b8: or cl, r10b
    rcx = t246;

    // 0x1407767bb: add esi, r15d
    rsi = t247;

    // 0x1407767be: neg esi
    rsi = t248;

    // 0x1407767c6: sete sil
    rsi = t249;

    // 0x1407767ca: and sil, cl
    rsi = t250;

    // 0x1407767cd: and r13b, byte ptr [rbp - 0xf0]
    r13 = t251;

    // 0x1407767d4: or r14b, r13b
    r14 = t252;

    // 0x1407767d7: or sil, al
    rsi = t253;

    // 0x1407767da: xor sil, dil
    rsi = t254;

    // 0x1407767e4: sete al
    rax = t255;

    // 0x1407767e7: and al, byte ptr [rbp - 1]
    rax = t256;

    // 0x1407767ea: and al, r14b
    rax = t257;

    // 0x1407767ed: mov ecx, dword ptr [rbp - 0x98]
    rcx = t219;

    // 0x1407767f6: seta dil
    rdi = t258;

    // 0x140776804: mov r9, qword ptr [rbp - 0x140]
    r9 = v3220;

    // 0x14077680b: mov r10, qword ptr [rbp - 0x138]
    r10 = v3282;

    // 0x140776816: and r11b, byte ptr [rbp - 0x60]
    r11 = t259;

    // 0x14077681a: or bl, r11b
    rbx = t260;

    // 0x14077681d: or dil, al
    rdi = t261;

    // 0x140776820: xor dil, sil
    rdi = t262;

    // 0x140776823: and bl, byte ptr [rbp - 0x18]
    rbx = t263;

    // 0x14077682a: sete al
    rax = t264;

    // 0x14077682d: and al, bl
    rax = t265;

    // 0x140776831: seta cl
    rcx = t266;

    // 0x140776834: or cl, al
    rcx = t267;

    // 0x140776839: movzx eax, cl
    rax = t268;

    // 0x14077683c: shl rax, 0x3f
    rax = t269;

    // 0x140776840: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6395;

    // 0x140776844: btr rdx, 0x3f
    rdx = t270;

    // 0x140776849: mov r15, qword ptr [rbp - 0x20]
    r15 = v5533;

    // 0x14077684d: sub rdx, r15
    rdx = t271;

    // 0x140776850: add rdx, rax
    rdx = t272;

    // 0x140776853: mov r13, qword ptr [rbp - 0x108]
    r13 = v5618;

    // 0x14077685f: and r13d, eax
    r13 = t273;

    // 0x140776862: mov r11, qword ptr [rbp - 0x38]
    r11 = v4777;

    // 0x14077686a: add r15, rdx
    r15 = v6759;

    // 0x14077686d: mov r14, qword ptr [rbp - 0x118]
    r14 = v4857;

    // 0x140776874: mov ecx, r14d
    rcx = t274;

    // 0x14077687c: and ecx, eax
    rcx = t275;

    // 0x14077687e: lea esi, [r14 + 1]
    rsi = t276;

    // 0x140776882: mov ebx, esi
    rbx = t276;

    // 0x140776884: and ebx, eax
    rbx = t277;

    // 0x140776886: mov edi, esi
    rdi = t276;

    // 0x140776888: shl edi, 0xb
    rdi = t278;

    // 0x14077688b: shr esi, 8
    rsi = t279;

    // 0x140776894: and esi, r8d
    rsi = t280;

    // 0x140776897: mov r9d, ebx
    r9 = t277;

    // 0x14077689a: shr r9d, 0x14
    r9 = t281;

    // 0x14077689e: mov r10, qword ptr [rbp - 0x10]
    r10 = v4818;

    // 0x1407768a2: mov rax, r10
    rax = v6869;

    // 0x1407768a5: shr rax, 0x35
    rax = t282;

    // 0x1407768ab: adc eax, 0
    rax = t283;

    // 0x1407768ae: lea ebx, [r9 + rax*2]
    rbx = t284;

    // 0x1407768b2: and ebx, r8d
    rbx = t285;

    // 0x1407768b5: and edi, 0x1ff800
    rdi = t286;

    // 0x1407768bb: mov r9, r13
    r9 = v6782;

    // 0x1407768be: or edi, r9d
    rdi = t287;

    // 0x1407768c1: mov r8, rdi
    r8 = v6919;

    // 0x1407768c4: shl r8, 0x15
    r8 = t288;

    // 0x1407768c8: mov ecx, r10d
    rcx = t289;

    // 0x1407768cb: and ecx, 0x1fffff
    rcx = t290;

    // 0x1407768d1: or rcx, r8
    rcx = t291;

    // 0x1407768d4: shl ebx, 0xc
    rbx = t292;

    // 0x1407768d7: or esi, ebx
    rsi = t293;

    // 0x1407768d9: and ebx, 0xff000
    rbx = t294;

    // 0x1407768e5: and esi, r13d
    rsi = t295;

    // 0x1407768ee: seta r8b
    r8 = t296;

    // 0x1407768f2: mov edi, esi
    rdi = t295;

    // 0x1407768f4: shr edi, 2
    rdi = t297;

    // 0x1407768f7: shr eax, 7
    rax = t298;

    // 0x1407768fa: and eax, 0xf
    rax = t299;

    // 0x1407768ff: adc eax, 0
    rax = t300;

    // 0x140776902: mov esi, eax
    rsi = t300;

    // 0x140776904: shl esi, 0x12
    rsi = t301;

    // 0x140776907: or esi, edi
    rsi = t302;

    // 0x140776909: add esi, r8d
    rsi = t303;

    // 0x14077690c: mov rdi, rsi
    rdi = v7066;

    // 0x14077690f: shl rdi, 0x2a
    rdi = t304;

    // 0x14077691d: and rcx, r9
    rcx = t305;

    // 0x140776920: or rcx, rdi
    rcx = t306;

    // 0x140776923: shr al, 3
    rax = t307;

    // 0x14077692c: sete bl
    rbx = t308;

    // 0x14077692f: and r8b, bl
    r8 = t309;

    // 0x140776932: xor r8b, al
    r8 = t310;

    // 0x140776935: movzx eax, r8b
    rax = t311;

    // 0x140776939: shl rax, 0x3f
    rax = t312;

    // 0x14077693d: btr rcx, 0x3f
    rcx = t313;

    // 0x140776942: sub rcx, r15
    rcx = t314;

    // 0x140776945: add rcx, rax
    rcx = t315;

    // 0x140776948: mov rax, qword ptr [rbp - 0x48]
    rax = v5499;

    // 0x14077694c: sub rax, qword ptr [rbp - 0x110]
    rax = t316;

    // 0x140776953: sub rax, rdx
    rax = v7161;

    // 0x140776956: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4742;

    // 0x14077695e: add r15, rcx
    r15 = v6795;

    // 0x140776961: sub rax, rcx
    rax = v7169;

    // 0x14077696c: add rax, r15
    rax = v7183;

    // 0x140776973: mov rax, qword ptr [rbp - 0x68]
    rax = v2820;

    // 0x14077697c: or rax, qword ptr [rbp - 0x78]
    rax = v7231;

    // 0x140776980: or rax, qword ptr [rbp - 0x40]
    rax = v7233;

    // 0x140776988: mov r9, r11
    r9 = v6789;

    // 0x14077698b: or rax, r11
    rax = v7240;

    // 0x14077698e: or rax, rdx
    rax = v7260;

    // 0x14077699b: imul rcx, rax
    rcx = v7274;

    // 0x1407769ac: imul rax, qword ptr [rbp - 0x160]
    rax = v2792;

    // 0x1407769d6: mov eax, dword ptr [rbp - 0xd0]
    rax = t317;

    // 0x1407769e0: imul rcx, rax
    rcx = t318;

    // 0x1407769e4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2794;

    // 0x1407769eb: sub rdi, rcx
    rdi = t319;

    // 0x1407769ee: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t320;

    // 0x1407769f6: mov r11, qword ptr [rbp - 0x70]
    r11 = v3351;

    // 0x1407769fa: mov r8, r11
    r8 = v7356;

    // 0x1407769fd: sub r8, rcx
    r8 = t319;

    // 0x140776a00: lea rax, [rdi + rcx]
    rax = t321;

    // 0x140776a04: sub r8, rdi
    r8 = t322;

    // 0x140776a07: mov rcx, rdx
    rcx = v7177;

    // 0x140776a0a: or rcx, r9
    rcx = v7258;

    // 0x140776a11: mov rsi, r9
    rsi = v7258;

    // 0x140776a18: add r8, rax
    r8 = v7368;

    // 0x140776a1b: mov rax, r10
    rax = v6869;

    // 0x140776a1e: shr rax, 0x25
    rax = t323;

    // 0x140776a22: mov ebx, eax
    rbx = t324;

    // 0x140776a24: and ebx, 0x7fff
    rbx = t325;

    // 0x140776a2a: mov r15, qword ptr [rbp - 0x128]
    r15 = v4824;

    // 0x140776a31: mov r10d, r15d
    r10 = t326;

    // 0x140776a34: shl r10d, 0xf
    r10 = t327;

    // 0x140776a38: or ebx, r10d
    rbx = t328;

    // 0x140776a3b: and ebx, r13d
    rbx = t329;

    // 0x140776a3e: shl eax, 0x14
    rax = t330;

    // 0x140776a41: mov rcx, r14
    rcx = v6803;

    // 0x140776a44: and ecx, 0x1f
    rcx = t331;

    // 0x140776a47: shl ecx, 0xf
    rcx = t332;

    // 0x140776a4a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4417;

    // 0x140776a51: add ecx, edx
    rcx = t332;

    // 0x140776a53: lea r14d, [rcx + rax]
    r14 = t333;

    // 0x140776a57: lea r9d, [rax + rcx]
    r9 = t334;

    // 0x140776a5b: add r9d, 0x10
    r9 = t335;

    // 0x140776a5f: mov rax, r11
    rax = v7356;

    // 0x140776a62: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4404;

    // 0x140776a66: sub rax, rcx
    rax = t336;

    // 0x140776a71: add rcx, rax
    rcx = v7514;

    // 0x140776a78: mov rsi, rdx
    rsi = v7487;

    // 0x140776a84: and r10d, 0xf8000
    r10 = t337;

    // 0x140776a8b: and r14d, ecx
    r14 = t338;

    // 0x140776a8e: and r9d, ecx
    r9 = t339;

    // 0x140776a91: mov r13, rdx
    r13 = v7487;

    // 0x140776aa9: seta dil
    rdi = t340;

    // 0x140776aad: add r13d, edi
    r13 = t341;

    // 0x140776ab0: mov ecx, ebx
    rcx = t329;

    // 0x140776ab2: shr ecx, 1
    rcx = t342;

    // 0x140776ab4: mov rdx, r15
    rdx = v7432;

    // 0x140776ab7: shr edx, 5
    rdx = t343;

    // 0x140776abd: adc edx, 0
    rdx = t344;

    // 0x140776ac0: mov eax, edx
    rax = t344;

    // 0x140776ac2: shl eax, 0x13
    rax = t345;

    // 0x140776ac5: or eax, ecx
    rax = t346;

    // 0x140776ac7: lea r15d, [rax + r13]
    r15 = t347;

    // 0x140776acb: and r15d, r12d
    r15 = t348;

    // 0x140776ad1: adc r13d, eax
    r13 = t349;

    // 0x140776ad4: mov ecx, r13d
    rcx = t349;

    // 0x140776ad7: shl r13, 0x15
    r13 = t350;

    // 0x140776adb: or r9, r13
    r9 = t351;

    // 0x140776ade: and ecx, r12d
    rcx = t352;

    // 0x140776ae1: mov r13, rsi
    r13 = v7558;

    // 0x140776aee: shr edx, 2
    rdx = t353;

    // 0x140776af6: seta bl
    rbx = t354;

    // 0x140776af9: add eax, edi
    rax = t355;

    // 0x140776b03: sete r11b
    r11 = t356;

    // 0x140776b07: mov r14d, r11d
    r14 = t357;

    // 0x140776b0a: and r14d, edi
    r14 = t358;

    // 0x140776b0d: or r14d, ebx
    r14 = t359;

    // 0x140776b10: add r14d, edx
    r14 = t360;

    // 0x140776b13: lea eax, [r14 + r13]
    rax = t360;

    // 0x140776b17: and eax, r12d
    rax = t361;

    // 0x140776b1d: adc r13d, r14d
    r13 = t362;

    // 0x140776b2a: and r9, rcx
    r9 = t363;

    // 0x140776b2d: and r12d, r13d
    r12 = t364;

    // 0x140776b30: shl r13, 0x2a
    r13 = t365;

    // 0x140776b34: or r9, r13
    r9 = t366;

    // 0x140776b3e: seta cl
    rcx = t367;

    // 0x140776b41: xor cl, sil
    rcx = t367;

    // 0x140776b4e: mov r10, qword ptr [rbp - 0x158]
    r10 = v3936;

    // 0x140776b59: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x140776b60: mov rax, qword ptr [rbp - 0xa8]
    rax = v5365;

    // 0x140776b6b: mov rax, qword ptr [rbp - 0x48]
    rax = v7203;

    // 0x140776b74: mov rax, qword ptr [rbp - 0x60]
    rax = v7290;

    // 0x140776b80: seta al
    rax = t368;

    // 0x140776b8b: and r11b, dil
    r11 = t369;

    // 0x140776b8e: or bl, r11b
    rbx = t370;

    // 0x140776b94: sete dl
    rdx = t371;

    // 0x140776b97: and dl, bl
    rdx = t372;

    // 0x140776b99: or dl, al
    rdx = t373;

    // 0x140776b9b: xor dl, cl
    rdx = t374;

    // 0x140776b9d: movzx eax, dl
    rax = t375;

    // 0x140776ba0: shl rax, 0x3f
    rax = t376;

    // 0x140776ba4: btr r9, 0x3f
    r9 = t377;

    // 0x140776ba9: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7539;

    // 0x140776bad: sub r9, rcx
    r9 = t378;

    // 0x140776bb0: add r9, rax
    r9 = t379;

    // 0x140776bb3: mov r15, qword ptr [rbp - 0x50]
    r15 = v4742;

    // 0x140776bbb: add rcx, r9
    rcx = v8052;

    // 0x140776bbe: add r9, qword ptr [rbp - 0x70]
    r9 = v7524;

    // 0x140776bc5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5343;

    // 0x140776bd0: add r9, rcx
    r9 = v8076;

    // 0x140776be5: mov r8, qword ptr [rbp - 0x88]
    r8 = v2807;

    // 0x140776bef: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4430;

    // 0x140776bf6: sub rdi, rcx
    rdi = t380;

    // 0x140776c03: add rdi, rax
    rdi = t381;

    // 0x140776c06: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7240;

    // 0x140776c0a: imul rdx, rdi
    rdx = v8148;

    // 0x140776c0e: add rcx, rdx
    rcx = t382;

    // 0x140776c11: mov rsi, rdx
    rsi = v8158;

    // 0x140776c14: sub r10, rcx
    r10 = t383;

    // 0x140776c17: add r10, rax
    r10 = t384;

    // 0x140776c2c: sub rax, rcx
    rax = t385;

    // 0x140776c2f: sub rax, r10
    rax = v8201;

    // 0x140776c3c: add rdx, rax
    rdx = t386;

    // 0x140776c3f: sub rdi, r10
    rdi = v8148;

    // 0x140776c42: sub rdi, rsi
    rdi = t387;

    // 0x140776c45: add r10, rcx
    r10 = v8162;

    // 0x140776c4c: sub rdi, rdx
    rdi = v8235;

    // 0x140776c4f: add r10, rdx
    r10 = v8243;

    // 0x140776c5c: add rax, r10
    rax = t388;

    // 0x140776c63: add rax, rdi
    rax = v8273;

    // 0x140776c88: imul rax, qword ptr [rbp - 0x30]
    rax = t389;

    // 0x140776ca7: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4443;

    // 0x140776cae: add rsi, rdx
    rsi = t390;

    // 0x140776cb1: sub rsi, rax
    rsi = t391;

    // 0x140776cb4: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t392;

    // 0x140776cbc: add rdx, qword ptr [rbp - 0x10]
    rdx = t393;

    // 0x140776cc0: sub rdx, rax
    rdx = t394;

    // 0x140776cc3: add rax, rcx
    rax = t395;

    // 0x140776cc6: sub rdx, rsi
    rdx = t396;

    // 0x140776cc9: add rax, rsi
    rax = t397;

    // 0x140776cd6: add rcx, rax
    rcx = t398;

    // 0x140776cd9: mov r13, qword ptr [rbp - 0x20]
    r13 = v7380;

    // 0x140776ce1: add rcx, rdx
    rcx = v8410;

    // 0x140776cec: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3259;

    // 0x140776cf3: mov rsi, rdi
    rsi = v8443;

    // 0x140776cf6: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4365;

    // 0x140776d1d: mov r9, qword ptr [rbp - 0x78]
    r9 = v4273;

    // 0x140776d25: mov rdx, rdi
    rdx = v8443;

    // 0x140776d28: mov r10, rdi
    r10 = v8443;

    // 0x140776d2b: sub rdx, rcx
    rdx = v8490;

    // 0x140776d52: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4514;

    // 0x140776d5a: sub rdi, rcx
    rdi = v8529;

    // 0x140776d5d: sub rdi, rax
    rdi = v8543;

    // 0x140776d71: mov r8, qword ptr [rbp - 0x148]
    r8 = v4680;

    // 0x140776d7b: sub rdx, rax
    rdx = v8575;

    // 0x140776d7e: sub rdx, rsi
    rdx = v8583;

    // 0x140776d8e: mov rdx, r11
    rdx = v8447;

    // 0x140776d91: add rcx, r11
    rcx = v8447;

    // 0x140776d94: add rcx, rax
    rcx = v8611;

    // 0x140776d97: add rcx, rsi
    rcx = v8619;

    // 0x140776dab: add rax, rdi
    rax = v8637;

    // 0x140776db6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4777;

    // 0x140776dcb: add rcx, rax
    rcx = v8674;

    // 0x140776ddf: add rdx, rax
    rdx = v8700;

    // 0x140776def: add rax, rcx
    rax = v8718;

    // 0x140776e04: mov rax, qword ptr [rbp - 0xe0]
    rax = v4038;

    // 0x140776e0b: imul rcx, rax
    rcx = t399;

    // 0x140776e19: imul rdx, rax
    rdx = t400;

    // 0x140776e27: add rax, rdx
    rax = t401;

    // 0x140776e2f: sub rdx, rax
    rdx = v8755;

    // 0x140776e3c: add rsi, rdx
    rsi = t402;

    // 0x140776e43: sub rdx, rsi
    rdx = v8773;

    // 0x140776e50: lea r8, [rdx + rdi]
    r8 = t403;

    // 0x140776e58: sub rdx, r8
    rdx = v8795;

    // 0x140776e65: add r9, rdx
    r9 = t404;

    // 0x140776e6c: sub rdx, r9
    rdx = v8811;

    // 0x140776e6f: add rdx, rdi
    rdx = t405;

    // 0x140776e76: add rcx, r10
    rcx = t406;

    // 0x140776e79: add rcx, rax
    rcx = v8853;

    // 0x140776e7c: add rcx, rsi
    rcx = v8861;

    // 0x140776e7f: add rcx, r8
    rcx = v8869;

    // 0x140776e82: add rcx, r9
    rcx = v8877;

    // 0x140776e85: add rcx, rdx
    rcx = v8885;

    // 0x140776e92: add rax, rcx
    rax = t407;

    // 0x140776e95: add rax, qword ptr [rbp - 0xa8]
    rax = t408;

    // 0x140776ea3: pop rbp
    rbp = v2057;

    // 0x140473914: mov rsp, r12
    rsp = v7940;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7955;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7404;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8106;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8285;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8424;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9001;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8945;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8945;

    // 0x1401b0898: imul rdx, rax
    rdx = t409;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9075;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t410;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9075;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t411;

    // 0x1401b08aa: shr rbx, cl
    rbx = t412;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t413;

    // 0x1401b08b0: imul rbx, rax
    rbx = t414;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t415;

    // 0x1401b08c1: imul rax, rbx
    rax = t416;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t417;

    // 0x1401b08d2: xor rcx, rax
    rcx = t418;

    // 0x1401b08df: imul rax, rbx
    rax = t419;

    // 0x1401b08ed: xor r8, rax
    r8 = t420;

    // 0x1401b08fa: imul rax, rbx
    rax = t421;

    // 0x1401b0905: sub r9, rax
    r9 = t422;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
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
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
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
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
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
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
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
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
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
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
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
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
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
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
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

    // 0x1403deaac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401636d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401636e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140775cae: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140775cc9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x140775d0b: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2820;

    // 0x140775d1b: cmp r15, r8
    *(bytes<0>*)<sym> = 0xc720ce906963d242;

    // 0x140775d3a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x140775d56: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2883;

    // 0x140775d5d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2961;

    // 0x140775da1: and r11d, 0x3d2df0
    *(bytes<0>*)<sym> = t507;

    // 0x140775dab: cmp r9, r10
    *(bytes<0>*)<sym> = t508;

    // 0x140775db2: or r14d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x140775db5: cmp r10, rbx
    *(bytes<0>*)<sym> = t510;

    // 0x140775db8: adc esi, 0
    *(bytes<0>*)<sym> = t511;

    // 0x140775dbb: sub esi, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x140775dbe: add esi, 0x11e96f8
    *(bytes<0>*)<sym> = t513;

    // 0x140775dcb: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t514;
    *(uint8_t*)0x7fff001fee16 = t515;
    *(uint8_t*)0x7fff001fee15 = t516;
    *(uint8_t*)0x7fff001fee14 = t517;
    *(uint8_t*)0x7fff001fee13 = t518;
    *(uint8_t*)0x7fff001fee12 = t519;
    *(uint8_t*)0x7fff001fee11 = t520;
    *(uint64_t*)0x7fff001fee10 = v3135;

    // 0x140775e03: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x8d;
    *(uint8_t*)0x7fff001fecf6 = 0xcb;
    *(uint8_t*)0x7fff001fecf5 = 0xb5;
    *(uint8_t*)0x7fff001fecf4 = 0xbe;
    *(uint8_t*)0x7fff001fecf3 = 0x7b;
    *(uint8_t*)0x7fff001fecf2 = 0xe8;
    *(uint8_t*)0x7fff001fecf1 = 0xc0;
    *(uint64_t*)0x7fff001fecf0 = v3220;

    // 0x140775e14: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x18;
    *(uint8_t*)0x7fff001fedae = 0x81;
    *(uint8_t*)0x7fff001fedad = 0x68;
    *(uint8_t*)0x7fff001fedac = 0xc4;
    *(uint8_t*)0x7fff001fedab = 0xf7;
    *(uint8_t*)0x7fff001fedaa = 0x63;
    *(uint8_t*)0x7fff001feda9 = 0x5b;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x140775e26: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v3259;

    // 0x140775e3d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x1b;
    *(uint8_t*)0x7fff001fecf9 = 0x8;
    *(uint64_t*)0x7fff001fecf8 = v3282;

    // 0x140775e50: cmp r15, r8
    *(bytes<0>*)<sym> = 0xbc219e20f3fc328c;

    // 0x140775e56: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3318;

    // 0x140775ebf: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3351;

    // 0x140775f80: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140775f8d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3653;

    // 0x14077607d: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3936;

    // 0x1407760c2: cmp r14, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x1407760cd: and eax, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1407760cf: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t523;
    *(uint8_t*)0x7fff001fed56 = t524;
    *(uint8_t*)0x7fff001fed55 = t525;
    *(uint8_t*)0x7fff001fed54 = t526;
    *(uint8_t*)0x7fff001fed53 = t527;
    *(uint8_t*)0x7fff001fed52 = t528;
    *(uint8_t*)0x7fff001fed51 = t529;
    *(uint64_t*)0x7fff001fed50 = v4038;

    // 0x1407761a2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4273;

    // 0x1407761e2: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1407761ed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x9c;
    *(uint8_t*)0x7fff001fed5e = 0x26;
    *(uint8_t*)0x7fff001fed5d = 0xbb;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0x3b;
    *(uint8_t*)0x7fff001fed5a = 0x21;
    *(uint8_t*)0x7fff001fed59 = 0x83;
    *(uint64_t*)0x7fff001fed58 = v4365;

    // 0x1407761f9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t530;
    *(uint8_t*)0x7fff001fedee = t531;
    *(uint8_t*)0x7fff001feded = t532;
    *(uint8_t*)0x7fff001fedec = t533;
    *(uint8_t*)0x7fff001fedeb = t534;
    *(uint8_t*)0x7fff001fedea = t535;
    *(uint8_t*)0x7fff001fede9 = t536;
    *(uint64_t*)0x7fff001fede8 = v4378;

    // 0x140776202: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t537;
    *(uint8_t*)0x7fff001fee06 = t538;
    *(uint8_t*)0x7fff001fee05 = t539;
    *(uint8_t*)0x7fff001fee04 = t540;
    *(uint8_t*)0x7fff001fee03 = t541;
    *(uint8_t*)0x7fff001fee02 = t542;
    *(uint8_t*)0x7fff001fee01 = t543;
    *(uint64_t*)0x7fff001fee00 = v4391;

    // 0x14077620e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t544;
    *(uint8_t*)0x7fff001fedb6 = t545;
    *(uint8_t*)0x7fff001fedb5 = t546;
    *(uint8_t*)0x7fff001fedb4 = t547;
    *(uint8_t*)0x7fff001fedb3 = t548;
    *(uint8_t*)0x7fff001fedb2 = t549;
    *(uint8_t*)0x7fff001fedb1 = t550;
    *(uint64_t*)0x7fff001fedb0 = v4404;

    // 0x14077621a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4417;

    // 0x140776229: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t551;
    *(uint8_t*)0x7fff001fed66 = t552;
    *(uint8_t*)0x7fff001fed65 = t553;
    *(uint8_t*)0x7fff001fed64 = t554;
    *(uint8_t*)0x7fff001fed63 = t555;
    *(uint8_t*)0x7fff001fed62 = t556;
    *(uint8_t*)0x7fff001fed61 = t557;
    *(uint64_t*)0x7fff001fed60 = v4430;

    // 0x140776238: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t558;
    *(uint8_t*)0x7fff001fed6e = t559;
    *(uint8_t*)0x7fff001fed6d = t560;
    *(uint8_t*)0x7fff001fed6c = t561;
    *(uint8_t*)0x7fff001fed6b = t562;
    *(uint8_t*)0x7fff001fed6a = t563;
    *(uint8_t*)0x7fff001fed69 = t564;
    *(uint64_t*)0x7fff001fed68 = v4443;

    // 0x140776251: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff0d7 = t565;
    *(uint8_t*)0x7fff001ff0d6 = t566;
    *(uint8_t*)0x7fff001ff0d5 = t567;
    *(uint8_t*)0x7fff001ff0d4 = t568;
    *(uint8_t*)0x7fff001ff0d3 = t569;
    *(uint8_t*)0x7fff001ff0d2 = t570;
    *(uint8_t*)0x7fff001ff0d1 = t571;
    *(uint64_t*)0x7fff001ff0d0 = v4458;

    // 0x14077626b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x19ddd553b5a6acaa;

    // 0x14077627e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4514;

    // 0x1407762ae: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xb;
    *(uint8_t*)0x7fff001fece6 = 0xbb;
    *(uint8_t*)0x7fff001fece5 = 0x8a;
    *(uint8_t*)0x7fff001fece4 = 0x10;
    *(uint8_t*)0x7fff001fece3 = 0x6b;
    *(uint8_t*)0x7fff001fece2 = 0xc1;
    *(uint8_t*)0x7fff001fece1 = 0x87;
    *(uint64_t*)0x7fff001fece0 = v4583;

    // 0x1407762fb: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x96;
    *(uint8_t*)0x7fff001fecee = 0xee;
    *(uint8_t*)0x7fff001feced = 0x18;
    *(uint8_t*)0x7fff001fecec = 0xb9;
    *(uint8_t*)0x7fff001feceb = 0x44;
    *(uint8_t*)0x7fff001fecea = 0x25;
    *(uint8_t*)0x7fff001fece9 = 0x73;
    *(uint64_t*)0x7fff001fece8 = v4680;

    // 0x140776323: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4742;

    // 0x14077633a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4777;

    // 0x14077636f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t572;
    *(uint8_t*)0x7fff001fed0e = t573;
    *(uint8_t*)0x7fff001fed0d = t574;
    *(uint8_t*)0x7fff001fed0c = t575;
    *(uint8_t*)0x7fff001fed0b = t576;
    *(uint8_t*)0x7fff001fed0a = t577;
    *(uint8_t*)0x7fff001fed09 = t578;
    *(uint64_t*)0x7fff001fed08 = v4824;

    // 0x14077637c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t579;
    *(uint8_t*)0x7fff001fee26 = t580;
    *(uint8_t*)0x7fff001fee25 = t581;
    *(uint8_t*)0x7fff001fee24 = t582;
    *(uint8_t*)0x7fff001fee23 = t583;
    *(uint8_t*)0x7fff001fee22 = t584;
    *(uint8_t*)0x7fff001fee21 = t585;
    *(uint64_t*)0x7fff001fee20 = v4818;

    // 0x14077638a: mov ecx, esi
    *(bytes<0>*)<sym> = t586;

    // 0x14077638c: and ecx, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x14077638f: lea ebx, [rsi + 0xffff9]
    *(bytes<0>*)<sym> = t588;

    // 0x140776395: and ebx, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x140776398: cmp ebx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x14077639a: mov ecx, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x1407763a1: dec ecx
    *(bytes<0>*)<sym> = t592;

    // 0x1407763a3: shr ecx, 0xb
    *(bytes<0>*)<sym> = t593;

    // 0x1407763a6: and ecx, 1
    *(bytes<0>*)<sym> = t594;

    // 0x1407763b0: mov ebx, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x14077642f: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t596;
    *(uint8_t*)0x7fff001fed1e = t597;
    *(uint8_t*)0x7fff001fed1d = t598;
    *(uint8_t*)0x7fff001fed1c = t599;
    *(uint8_t*)0x7fff001fed1b = t600;
    *(uint8_t*)0x7fff001fed1a = t601;
    *(uint8_t*)0x7fff001fed19 = t602;
    *(uint64_t*)0x7fff001fed18 = v4857;

    // 0x1407764d8: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t603;
    *(uint8_t*)0x7fff001fed36 = t604;
    *(uint8_t*)0x7fff001fed35 = t605;
    *(uint8_t*)0x7fff001fed34 = t606;
    *(uint8_t*)0x7fff001fed33 = t607;
    *(uint8_t*)0x7fff001fed32 = t608;
    *(uint8_t*)0x7fff001fed31 = t609;
    *(uint64_t*)0x7fff001fed30 = v4957;

    // 0x1407764df: mov eax, r13d
    *(bytes<0>*)<sym> = t610;

    // 0x1407764e9: movzx eax, al
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x1407764ef: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5343;

    // 0x1407764fd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t613;
    *(uint8_t*)0x7fff001fed8e = t614;
    *(uint8_t*)0x7fff001fed8d = t615;
    *(uint8_t*)0x7fff001fed8c = t616;
    *(uint8_t*)0x7fff001fed8b = t617;
    *(uint8_t*)0x7fff001fed8a = t618;
    *(uint8_t*)0x7fff001fed89 = t619;
    *(uint64_t*)0x7fff001fed88 = v5365;

    // 0x140776508: mov eax, r12d
    *(bytes<0>*)<sym> = t620;

    // 0x14077650f: or eax, esi
    *(bytes<0>*)<sym> = t621;

    // 0x140776511: lea edx, [rsi + r12*2]
    *(bytes<0>*)<sym> = t622;

    // 0x140776515: sub edx, eax
    *(bytes<0>*)<sym> = t623;

    // 0x140776517: lea ecx, [r12 + rsi]
    *(bytes<0>*)<sym> = t624;

    // 0x140776520: sub ecx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x140776522: lea eax, [r12 + 1]
    *(bytes<0>*)<sym> = t626;

    // 0x14077652a: and ecx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x14077652c: inc edx
    *(bytes<0>*)<sym> = t628;

    // 0x140776531: sub edx, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x140776549: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t630;
    *(uint8_t*)0x7fff001fed7e = t631;
    *(uint8_t*)0x7fff001fed7d = t632;
    *(uint8_t*)0x7fff001fed7c = t633;
    *(uint8_t*)0x7fff001fed7b = t527;
    *(uint8_t*)0x7fff001fed7a = t528;
    *(uint8_t*)0x7fff001fed79 = t529;
    *(uint64_t*)0x7fff001fed78 = v5477;

    // 0x14077655b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t634;
    *(uint8_t*)0x7fff001fedee = t635;
    *(uint8_t*)0x7fff001feded = t636;
    *(uint8_t*)0x7fff001fedec = t637;
    *(uint8_t*)0x7fff001fedeb = t638;
    *(uint8_t*)0x7fff001fedea = t639;
    *(uint8_t*)0x7fff001fede9 = t640;
    *(uint64_t*)0x7fff001fede8 = v5499;

    // 0x140776563: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t641;
    *(uint8_t*)0x7fff001fed26 = t642;
    *(uint8_t*)0x7fff001fed25 = t643;
    *(uint8_t*)0x7fff001fed24 = t644;
    *(uint8_t*)0x7fff001fed23 = t645;
    *(uint8_t*)0x7fff001fed22 = t646;
    *(uint8_t*)0x7fff001fed21 = t647;
    *(uint64_t*)0x7fff001fed20 = v5518;

    // 0x14077656d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t648;
    *(uint8_t*)0x7fff001fee16 = t649;
    *(uint8_t*)0x7fff001fee15 = t650;
    *(uint8_t*)0x7fff001fee14 = t651;
    *(uint8_t*)0x7fff001fee13 = t652;
    *(uint8_t*)0x7fff001fee12 = t653;
    *(uint8_t*)0x7fff001fee11 = t654;
    *(uint64_t*)0x7fff001fee10 = v5533;

    // 0x140776579: mov ecx, r14d
    *(bytes<0>*)<sym> = t655;

    // 0x14077657c: and ecx, edx
    *(bytes<0>*)<sym> = t656;

    // 0x14077657e: and ebx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x140776580: and r11d, edx
    *(bytes<0>*)<sym> = t658;

    // 0x140776583: and eax, edx
    *(bytes<0>*)<sym> = t659;

    // 0x140776585: and r10d, edx
    *(bytes<0>*)<sym> = t660;

    // 0x140776588: and r15d, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14077659c: mov r8d, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x14077659f: and r8d, r12d
    *(bytes<0>*)<sym> = t663;

    // 0x1407765a2: mov esi, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x1407765a5: or esi, edi
    *(bytes<0>*)<sym> = t664;

    // 0x1407765a9: cmp ecx, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x1407765ae: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t666;
    *(uint32_t*)0x7fff001feddc = t667;

    // 0x1407765b1: lea r9d, [r14 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x1407765b5: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t669;
    *(uint8_t*)0x7fff001fed2e = t670;
    *(uint8_t*)0x7fff001fed2d = t671;
    *(uint8_t*)0x7fff001fed2c = t672;
    *(uint8_t*)0x7fff001fed2b = t673;
    *(uint8_t*)0x7fff001fed2a = t674;
    *(uint8_t*)0x7fff001fed29 = t675;
    *(uint64_t*)0x7fff001fed28 = v5618;

    // 0x1407765bc: add r9d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x1407765c2: and r13d, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1407765c5: sub r9d, esi
    *(bytes<0>*)<sym> = t678;

    // 0x1407765c8: cmp eax, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x1407765ca: mov ecx, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x1407765cd: adc ecx, 0
    *(bytes<0>*)<sym> = t680;

    // 0x1407765d5: and ecx, eax
    *(bytes<0>*)<sym> = t681;

    // 0x1407765d9: cmp r11d, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x1407765e4: cmp r11d, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x1407765ea: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t684;
    *(uint32_t*)0x7fff001fedd8 = t685;

    // 0x1407765ed: sub r9d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1407765f3: and eax, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x1407765f6: lea r11d, [rcx + r14]
    *(bytes<0>*)<sym> = t688;

    // 0x1407765fa: add r11d, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x140776600: and edx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x140776603: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t691;
    *(uint8_t*)0x7fff001fee1a = t692;
    *(uint8_t*)0x7fff001fee19 = t693;
    *(uint8_t*)0x7fff001fee18 = t694;
    *(uint32_t*)0x7fff001fee18 = v5819;

    // 0x140776606: and r9d, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x14077660b: cmp r15d, r10d
    *(bytes<0>*)<sym> = t696;

    // 0x140776611: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = t697;

    // 0x140776614: add r9d, edx
    *(bytes<0>*)<sym> = t698;

    // 0x140776617: sub r11d, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x140776624: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t700;
    *(uint8_t*)0x7fff001fee0e = t701;
    *(uint8_t*)0x7fff001fee0d = t702;
    *(uint8_t*)0x7fff001fee0c = t703;
    *(uint8_t*)0x7fff001fee0b = t704;
    *(uint8_t*)0x7fff001fee0a = t705;
    *(uint8_t*)0x7fff001fee09 = t706;
    *(uint64_t*)0x7fff001fee08 = v5893;

    // 0x140776628: and edx, r12d
    *(bytes<0>*)<sym> = t707;

    // 0x14077662b: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t708;
    *(uint8_t*)0x7fff001fee1e = t709;
    *(uint8_t*)0x7fff001fee1d = t710;
    *(uint8_t*)0x7fff001fee1c = t711;
    *(uint32_t*)0x7fff001fee1c = v5911;

    // 0x140776636: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t712;
    *(uint8_t*)0x7fff001fed3e = t713;
    *(uint8_t*)0x7fff001fed3d = t714;
    *(uint8_t*)0x7fff001fed3c = t715;
    *(uint8_t*)0x7fff001fed3b = t716;
    *(uint8_t*)0x7fff001fed3a = t717;
    *(uint8_t*)0x7fff001fed39 = t718;
    *(uint64_t*)0x7fff001fed38 = v5928;

    // 0x140776645: mov ebx, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x140776648: and ebx, r12d
    *(bytes<0>*)<sym> = t720;

    // 0x14077664b: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = t721;
    *(uint8_t*)0x7fff001fed92 = t722;
    *(uint8_t*)0x7fff001fed91 = t723;
    *(uint8_t*)0x7fff001fed90 = t724;
    *(uint32_t*)0x7fff001fed90 = v5958;

    // 0x140776651: lea ebx, [r15 + rdx]
    *(bytes<0>*)<sym> = t725;

    // 0x140776655: or r15d, edx
    *(bytes<0>*)<sym> = t726;

    // 0x14077665b: cmp r8d, r13d
    *(bytes<0>*)<sym> = t727;

    // 0x140776662: mov edx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t667;

    // 0x140776665: add edi, edx
    *(bytes<0>*)<sym> = t728;

    // 0x14077666a: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t729;

    // 0x140776674: mov edi, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x140776677: and edi, edx
    *(bytes<0>*)<sym> = t731;

    // 0x140776679: or edi, r12d
    *(bytes<0>*)<sym> = t732;

    // 0x14077667e: cmp eax, r13d
    *(bytes<0>*)<sym> = t733;

    // 0x140776684: mov r11d, edx
    *(bytes<0>*)<sym> = t734;

    // 0x140776687: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t735;
    *(uint32_t*)0x7fff001fed94 = t734;

    // 0x14077668d: mov edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t685;

    // 0x140776690: add esi, edx
    *(bytes<0>*)<sym> = t736;

    // 0x140776692: neg esi
    *(bytes<0>*)<sym> = t737;

    // 0x140776697: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t738;

    // 0x1407766a1: mov esi, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x1407766a4: and esi, edx
    *(bytes<0>*)<sym> = t740;

    // 0x1407766a6: or esi, r11d
    *(bytes<0>*)<sym> = t741;

    // 0x1407766a9: add ebx, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1407766b3: and edx, r11d
    *(bytes<0>*)<sym> = t743;

    // 0x1407766b6: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = t744;
    *(uint8_t*)0x7fff001feda6 = t745;
    *(uint8_t*)0x7fff001feda5 = t746;
    *(uint8_t*)0x7fff001feda4 = t747;
    *(uint32_t*)0x7fff001feda4 = v6144;

    // 0x1407766bc: sub ebx, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x1407766bf: sub ebx, esi
    *(bytes<0>*)<sym> = t749;

    // 0x1407766c3: and edx, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x1407766c6: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = t751;
    *(uint8_t*)0x7fff001feda2 = t752;
    *(uint8_t*)0x7fff001feda1 = t753;
    *(uint8_t*)0x7fff001feda0 = t754;
    *(uint32_t*)0x7fff001feda0 = v6179;

    // 0x1407766d2: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5760;

    // 0x1407766d9: add ecx, edx
    *(bytes<0>*)<sym> = t755;

    // 0x1407766df: mov ecx, r13d
    *(bytes<0>*)<sym> = t756;

    // 0x1407766e2: and ecx, edx
    *(bytes<0>*)<sym> = t757;

    // 0x1407766e4: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = t758;
    *(uint8_t*)0x7fff001fed9e = t759;
    *(uint8_t*)0x7fff001fed9d = t760;
    *(uint8_t*)0x7fff001fed9c = t761;
    *(uint32_t*)0x7fff001fed9c = v6228;

    // 0x1407766f0: cmp eax, edx
    *(bytes<0>*)<sym> = t762;

    // 0x1407766f6: setbe byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t763;
    *(uint8_t*)0x7fff001fee2f = t763;

    // 0x1407766fa: mov eax, r14d
    *(bytes<0>*)<sym> = t764;

    // 0x1407766fd: or eax, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x1407766ff: add eax, ebx
    *(bytes<0>*)<sym> = t766;

    // 0x140776703: and ecx, r11d
    *(bytes<0>*)<sym> = t767;

    // 0x140776706: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t768;
    *(uint8_t*)0x7fff001fed9a = t769;
    *(uint8_t*)0x7fff001fed99 = t770;
    *(uint8_t*)0x7fff001fed98 = t771;
    *(uint32_t*)0x7fff001fed98 = v6288;

    // 0x14077670e: cmp dword ptr [rbp - 0x14], edx
    *(bytes<0>*)<sym> = t772;

    // 0x140776714: setbe byte ptr [rbp - 0x18]
    *(uint8_t*)0x7fff001fee18 = t773;
    *(uint8_t*)0x7fff001fee18 = t773;

    // 0x14077671b: test r9d, r9d
    *(bytes<0>*)<sym> = v5866;

    // 0x140776722: mov r9d, r11d
    *(bytes<0>*)<sym> = t774;

    // 0x140776725: and r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t775;

    // 0x140776729: mov dword ptr [rbp - 0x14], r9d
    *(uint8_t*)0x7fff001fee1f = t776;
    *(uint8_t*)0x7fff001fee1e = t777;
    *(uint8_t*)0x7fff001fee1d = t778;
    *(uint8_t*)0x7fff001fee1c = t779;
    *(uint32_t*)0x7fff001fee1c = v6343;

    // 0x14077672d: or r9d, ebx
    *(bytes<0>*)<sym> = t780;

    // 0x140776730: sub eax, r9d
    *(bytes<0>*)<sym> = t781;

    // 0x14077674d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t782;
    *(uint8_t*)0x7fff001fee0e = t783;
    *(uint8_t*)0x7fff001fee0d = t784;
    *(uint8_t*)0x7fff001fee0c = t785;
    *(uint8_t*)0x7fff001fee0b = t786;
    *(uint8_t*)0x7fff001fee0a = t787;
    *(uint8_t*)0x7fff001fee09 = t788;
    *(uint64_t*)0x7fff001fee08 = v6395;

    // 0x140776759: mov eax, r9d
    *(bytes<0>*)<sym> = t789;

    // 0x140776770: and edx, eax
    *(bytes<0>*)<sym> = t790;

    // 0x140776778: cmp dword ptr [rbp - 0xa0], ecx
    *(bytes<0>*)<sym> = t791;

    // 0x140776788: add edi, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t792;

    // 0x14077678e: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t793;

    // 0x1407767a8: cmp r8d, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x1407767b2: mov ecx, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t734;

    // 0x1407767bb: add esi, r15d
    *(bytes<0>*)<sym> = t795;

    // 0x1407767be: neg esi
    *(bytes<0>*)<sym> = t796;

    // 0x1407767c0: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t797;

    // 0x1407767dd: cmp dword ptr [rbp - 0x94], 0
    *(bytes<0>*)<sym> = v6228;

    // 0x1407767f3: cmp r8d, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x140776812: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6654;

    // 0x140776826: cmp dword ptr [rbp - 0x14], 0
    *(bytes<0>*)<sym> = v6343;

    // 0x14077682f: cmp edx, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x140776839: movzx eax, cl
    *(bytes<0>*)<sym> = t800;

    // 0x14077685f: and r13d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x140776874: mov ecx, r14d
    *(bytes<0>*)<sym> = t802;

    // 0x14077687c: and ecx, eax
    *(bytes<0>*)<sym> = t803;

    // 0x14077687e: lea esi, [r14 + 1]
    *(bytes<0>*)<sym> = t804;

    // 0x140776884: and ebx, eax
    *(bytes<0>*)<sym> = t805;

    // 0x140776888: shl edi, 0xb
    *(bytes<0>*)<sym> = t806;

    // 0x14077688b: shr esi, 8
    *(bytes<0>*)<sym> = t807;

    // 0x140776894: and esi, r8d
    *(bytes<0>*)<sym> = t808;

    // 0x14077689a: shr r9d, 0x14
    *(bytes<0>*)<sym> = t809;

    // 0x1407768a9: cmp ebx, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x1407768ab: adc eax, 0
    *(bytes<0>*)<sym> = t811;

    // 0x1407768ae: lea ebx, [r9 + rax*2]
    *(bytes<0>*)<sym> = t812;

    // 0x1407768b2: and ebx, r8d
    *(bytes<0>*)<sym> = t813;

    // 0x1407768b5: and edi, 0x1ff800
    *(bytes<0>*)<sym> = t814;

    // 0x1407768be: or edi, r9d
    *(bytes<0>*)<sym> = t815;

    // 0x1407768c8: mov ecx, r10d
    *(bytes<0>*)<sym> = t816;

    // 0x1407768cb: and ecx, 0x1fffff
    *(bytes<0>*)<sym> = t817;

    // 0x1407768d4: shl ebx, 0xc
    *(bytes<0>*)<sym> = t818;

    // 0x1407768d7: or esi, ebx
    *(bytes<0>*)<sym> = t819;

    // 0x1407768d9: and ebx, 0xff000
    *(bytes<0>*)<sym> = t820;

    // 0x1407768e5: and esi, r13d
    *(bytes<0>*)<sym> = t821;

    // 0x1407768eb: cmp r9d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1407768f4: shr edi, 2
    *(bytes<0>*)<sym> = t823;

    // 0x1407768f7: shr eax, 7
    *(bytes<0>*)<sym> = t824;

    // 0x1407768fa: and eax, 0xf
    *(bytes<0>*)<sym> = t825;

    // 0x1407768fd: cmp esi, ebx
    *(bytes<0>*)<sym> = t826;

    // 0x1407768ff: adc eax, 0
    *(bytes<0>*)<sym> = t827;

    // 0x140776904: shl esi, 0x12
    *(bytes<0>*)<sym> = t828;

    // 0x140776907: or esi, edi
    *(bytes<0>*)<sym> = t829;

    // 0x140776909: add esi, r8d
    *(bytes<0>*)<sym> = t830;

    // 0x140776926: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t831;

    // 0x140776935: movzx eax, r8b
    *(bytes<0>*)<sym> = t832;
    *(bytes<0>*)<sym> = t833;

    // 0x14077696f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t834;
    *(uint8_t*)0x7fff001fedee = t835;
    *(uint8_t*)0x7fff001feded = t836;
    *(uint8_t*)0x7fff001fedec = t837;
    *(uint8_t*)0x7fff001fedeb = t838;
    *(uint8_t*)0x7fff001fedea = t839;
    *(uint8_t*)0x7fff001fede9 = t840;
    *(uint64_t*)0x7fff001fede8 = v7203;

    // 0x140776984: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7240;

    // 0x1407769b4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7290;

    // 0x1407769d6: mov eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t841;

    // 0x1407769dc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t842;
    *(uint8_t*)0x7fff001fee06 = t843;
    *(uint8_t*)0x7fff001fee05 = t844;
    *(uint8_t*)0x7fff001fee04 = t845;
    *(uint8_t*)0x7fff001fee03 = t555;
    *(uint8_t*)0x7fff001fee02 = t556;
    *(uint8_t*)0x7fff001fee01 = t557;
    *(uint64_t*)0x7fff001fee00 = v7325;

    // 0x140776a0d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7380;

    // 0x140776a22: mov ebx, eax
    *(bytes<0>*)<sym> = t846;

    // 0x140776a24: and ebx, 0x7fff
    *(bytes<0>*)<sym> = t847;

    // 0x140776a31: mov r10d, r15d
    *(bytes<0>*)<sym> = t848;

    // 0x140776a34: shl r10d, 0xf
    *(bytes<0>*)<sym> = t849;

    // 0x140776a38: or ebx, r10d
    *(bytes<0>*)<sym> = t850;

    // 0x140776a3b: and ebx, r13d
    *(bytes<0>*)<sym> = t851;

    // 0x140776a3e: shl eax, 0x14
    *(bytes<0>*)<sym> = t852;

    // 0x140776a44: and ecx, 0x1f
    *(bytes<0>*)<sym> = t853;

    // 0x140776a47: shl ecx, 0xf
    *(bytes<0>*)<sym> = t854;

    // 0x140776a53: lea r14d, [rcx + rax]
    *(bytes<0>*)<sym> = t855;

    // 0x140776a57: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t856;

    // 0x140776a5b: add r9d, 0x10
    *(bytes<0>*)<sym> = t857;

    // 0x140776a6d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7524;

    // 0x140776a74: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t858;
    *(uint8_t*)0x7fff001fedb6 = t859;
    *(uint8_t*)0x7fff001fedb5 = t860;
    *(uint8_t*)0x7fff001fedb4 = t861;
    *(uint8_t*)0x7fff001fedb3 = t862;
    *(uint8_t*)0x7fff001fedb2 = t863;
    *(uint8_t*)0x7fff001fedb1 = t864;
    *(uint64_t*)0x7fff001fedb0 = v7539;

    // 0x140776a84: and r10d, 0xf8000
    *(bytes<0>*)<sym> = t865;

    // 0x140776a8b: and r14d, ecx
    *(bytes<0>*)<sym> = t866;

    // 0x140776a8e: and r9d, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x140776aa6: cmp eax, r14d
    *(bytes<0>*)<sym> = t868;

    // 0x140776aad: add r13d, edi
    *(bytes<0>*)<sym> = t869;

    // 0x140776ab2: shr ecx, 1
    *(bytes<0>*)<sym> = t870;

    // 0x140776ab7: shr edx, 5
    *(bytes<0>*)<sym> = t871;

    // 0x140776aba: cmp ebx, r10d
    *(bytes<0>*)<sym> = t872;

    // 0x140776abd: adc edx, 0
    *(bytes<0>*)<sym> = t873;

    // 0x140776ac2: shl eax, 0x13
    *(bytes<0>*)<sym> = t874;

    // 0x140776ac5: or eax, ecx
    *(bytes<0>*)<sym> = t875;

    // 0x140776ac7: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t876;

    // 0x140776acb: and r15d, r12d
    *(bytes<0>*)<sym> = t877;

    // 0x140776ace: cmp r9d, r14d
    *(bytes<0>*)<sym> = t878;

    // 0x140776ad1: adc r13d, eax
    *(bytes<0>*)<sym> = t879;

    // 0x140776ade: and ecx, r12d
    *(bytes<0>*)<sym> = t880;

    // 0x140776aee: shr edx, 2
    *(bytes<0>*)<sym> = t881;

    // 0x140776af3: cmp r11d, r15d
    *(bytes<0>*)<sym> = t882;

    // 0x140776af9: add eax, edi
    *(bytes<0>*)<sym> = t883;

    // 0x140776afe: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t884;

    // 0x140776b07: mov r14d, r11d
    *(bytes<0>*)<sym> = t885;

    // 0x140776b0a: and r14d, edi
    *(bytes<0>*)<sym> = t886;

    // 0x140776b0d: or r14d, ebx
    *(bytes<0>*)<sym> = t887;

    // 0x140776b10: add r14d, edx
    *(bytes<0>*)<sym> = t888;

    // 0x140776b17: and eax, r12d
    *(bytes<0>*)<sym> = t889;

    // 0x140776b1a: cmp ecx, r15d
    *(bytes<0>*)<sym> = t890;

    // 0x140776b1d: adc r13d, r14d
    *(bytes<0>*)<sym> = t891;

    // 0x140776b2d: and r12d, r13d
    *(bytes<0>*)<sym> = t892;

    // 0x140776b3b: cmp eax, r12d
    *(bytes<0>*)<sym> = t893;

    // 0x140776b44: cmp r10d, eax
    *(bytes<0>*)<sym> = t894;

    // 0x140776b67: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v7942;

    // 0x140776b6f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t902;
    *(uint8_t*)0x7fff001fee4e = t903;
    *(uint8_t*)0x7fff001fee4d = t904;
    *(uint8_t*)0x7fff001fee4c = t905;
    *(uint8_t*)0x7fff001fee4b = t906;
    *(uint8_t*)0x7fff001fee4a = t907;
    *(uint8_t*)0x7fff001fee49 = t908;
    *(uint64_t*)0x7fff001fee48 = v7955;

    // 0x140776b78: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7968;

    // 0x140776b83: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t909;
    *(uint8_t*)0x7fff001fef36 = t910;
    *(uint8_t*)0x7fff001fef35 = t911;
    *(uint8_t*)0x7fff001fef34 = t912;
    *(uint8_t*)0x7fff001fef33 = t913;
    *(uint8_t*)0x7fff001fef32 = t914;
    *(uint8_t*)0x7fff001fef31 = t915;
    *(uint64_t*)0x7fff001fef30 = v7404;

    // 0x140776b91: test r14d, r14d
    *(bytes<0>*)<sym> = v7835;

    // 0x140776b9d: movzx eax, dl
    *(bytes<0>*)<sym> = t916;
    *(bytes<0>*)<sym> = t917;

    // 0x140776bd3: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t918;
    *(uint8_t*)0x7fff001fef3e = t919;
    *(uint8_t*)0x7fff001fef3d = t920;
    *(uint8_t*)0x7fff001fef3c = t921;
    *(uint8_t*)0x7fff001fef3b = t922;
    *(uint8_t*)0x7fff001fef3a = t923;
    *(uint8_t*)0x7fff001fef39 = t924;
    *(uint64_t*)0x7fff001fef38 = v8106;

    // 0x140776c66: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t925;
    *(uint8_t*)0x7fff001fef96 = t926;
    *(uint8_t*)0x7fff001fef95 = t927;
    *(uint8_t*)0x7fff001fef94 = t928;
    *(uint8_t*)0x7fff001fef93 = t929;
    *(uint8_t*)0x7fff001fef92 = t930;
    *(uint8_t*)0x7fff001fef91 = t931;
    *(uint64_t*)0x7fff001fef90 = v8285;

    // 0x140776ce4: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t932;
    *(uint8_t*)0x7fff001fefb6 = t933;
    *(uint8_t*)0x7fff001fefb5 = t934;
    *(uint8_t*)0x7fff001fefb4 = t935;
    *(uint8_t*)0x7fff001fefb3 = t936;
    *(uint8_t*)0x7fff001fefb2 = t937;
    *(uint8_t*)0x7fff001fefb1 = t938;
    *(uint64_t*)0x7fff001fefb0 = v8424;

    // 0x140776dae: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8a;
    *(uint8_t*)0x7fff001fefde = 0x84;
    *(uint8_t*)0x7fff001fefdd = 0x69;
    *(uint8_t*)0x7fff001fefdc = 0xb1;
    *(uint8_t*)0x7fff001fefdb = 0x9b;
    *(uint8_t*)0x7fff001fefda = 0xa6;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v8649;

    // 0x140776df2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8726;

    // 0x140473917: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x14047391c;

    // 0x140473924: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x140473928;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t939;
    *(uint8_t*)0x7fff001feff6 = t940;
    *(uint8_t*)0x7fff001feff5 = t941;
    *(uint8_t*)0x7fff001feff4 = t942;
    *(uint8_t*)0x7fff001feff3 = t943;
    *(uint8_t*)0x7fff001feff2 = t944;
    *(uint8_t*)0x7fff001feff1 = t945;
    *(uint64_t*)0x7fff001feff0 = v8965;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t946;
    *(uint8_t*)0x7fff001fefee = t947;
    *(uint8_t*)0x7fff001fefed = t948;
    *(uint8_t*)0x7fff001fefec = t949;
    *(uint8_t*)0x7fff001fefeb = t950;
    *(uint8_t*)0x7fff001fefea = t951;
    *(uint8_t*)0x7fff001fefe9 = t952;
    *(uint64_t*)0x7fff001fefe8 = v8997;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t953;
    *(uint8_t*)0x7fff001fefe6 = t954;
    *(uint8_t*)0x7fff001fefe5 = t955;
    *(uint8_t*)0x7fff001fefe4 = t956;
    *(uint8_t*)0x7fff001fefe3 = t957;
    *(uint8_t*)0x7fff001fefe2 = t958;
    *(uint8_t*)0x7fff001fefe1 = t959;
    *(uint64_t*)0x7fff001fefe0 = v8995;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xd5ba11c8a10fa6a2: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t960;
    *(uint8_t*)0xb9b6329004fd3490 = t960;

    // 0xd5ba11c8a10fa6a4: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t961;
    *(uint8_t*)0xb9b6329004fd3490 = t961;

    // 0xd5ba11c8a10fa6a6: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t962;
    *(uint8_t*)0xb9b6329004fd3490 = t962;

    // 0xd5ba11c8a10fa6a8: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t963;
    *(uint8_t*)0xb9b6329004fd3490 = t963;

    // 0xd5ba11c8a10fa6aa: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t964;
    *(uint8_t*)0xb9b6329004fd3490 = t964;

    // 0xd5ba11c8a10fa6ac: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t965;
    *(uint8_t*)0xb9b6329004fd3490 = t965;

    // 0xd5ba11c8a10fa6ae: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t966;
    *(uint8_t*)0xb9b6329004fd3490 = t966;

    // 0xd5ba11c8a10fa6b0: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t967;
    *(uint8_t*)0xb9b6329004fd3490 = t967;

    // 0xd5ba11c8a10fa6b2: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t968;
    *(uint8_t*)0xb9b6329004fd3490 = t968;

    // 0xd5ba11c8a10fa6b4: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t969;
    *(uint8_t*)0xb9b6329004fd3490 = t969;

    // 0xd5ba11c8a10fa6b6: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t970;
    *(uint8_t*)0xb9b6329004fd3490 = t970;

    // 0xd5ba11c8a10fa6b8: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t971;
    *(uint8_t*)0xb9b6329004fd3490 = t971;

    // 0xd5ba11c8a10fa6ba: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t972;
    *(uint8_t*)0xb9b6329004fd3490 = t972;

    // 0xd5ba11c8a10fa6bc: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t973;
    *(uint8_t*)0xb9b6329004fd3490 = t973;

    // 0xd5ba11c8a10fa6be: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t974;
    *(uint8_t*)0xb9b6329004fd3490 = t974;

    // 0xd5ba11c8a10fa6c0: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t975;
    *(uint8_t*)0xb9b6329004fd3490 = t975;

    // 0xd5ba11c8a10fa6c2: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t976;
    *(uint8_t*)0xb9b6329004fd3490 = t976;

    // 0xd5ba11c8a10fa6c4: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t977;
    *(uint8_t*)0xb9b6329004fd3490 = t977;

    // 0xd5ba11c8a10fa6c6: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t978;
    *(uint8_t*)0xb9b6329004fd3490 = t978;

    // 0xd5ba11c8a10fa6c8: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t979;
    *(uint8_t*)0xb9b6329004fd3490 = t979;

    // 0xd5ba11c8a10fa6ca: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t980;
    *(uint8_t*)0xb9b6329004fd3490 = t980;

    // 0xd5ba11c8a10fa6cc: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t981;
    *(uint8_t*)0xb9b6329004fd3490 = t981;

    // 0xd5ba11c8a10fa6ce: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t982;
    *(uint8_t*)0xb9b6329004fd3490 = t982;

    // 0xd5ba11c8a10fa6d0: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t983;
    *(uint8_t*)0xb9b6329004fd3490 = t983;

    // 0xd5ba11c8a10fa6d2: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t984;
    *(uint8_t*)0xb9b6329004fd3490 = t984;

    // 0xd5ba11c8a10fa6d4: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t985;
    *(uint8_t*)0xb9b6329004fd3490 = t985;

    // 0xd5ba11c8a10fa6d6: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t986;
    *(uint8_t*)0xb9b6329004fd3490 = t986;

    // 0xd5ba11c8a10fa6d8: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t987;
    *(uint8_t*)0xb9b6329004fd3490 = t987;

    // 0xd5ba11c8a10fa6da: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t988;
    *(uint8_t*)0xb9b6329004fd3490 = t988;

    // 0xd5ba11c8a10fa6dc: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t989;
    *(uint8_t*)0xb9b6329004fd3490 = t989;

    // 0xd5ba11c8a10fa6de: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t990;
    *(uint8_t*)0xb9b6329004fd3490 = t990;

    // 0xd5ba11c8a10fa6e0: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t991;
    *(uint8_t*)0xb9b6329004fd3490 = t991;

    // 0xd5ba11c8a10fa6e2: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t992;
    *(uint8_t*)0xb9b6329004fd3490 = t992;

    // 0xd5ba11c8a10fa6e4: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t993;
    *(uint8_t*)0xb9b6329004fd3490 = t993;

    // 0xd5ba11c8a10fa6e6: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t994;
    *(uint8_t*)0xb9b6329004fd3490 = t994;

    // 0xd5ba11c8a10fa6e8: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t995;
    *(uint8_t*)0xb9b6329004fd3490 = t995;

    // 0xd5ba11c8a10fa6ea: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t996;
    *(uint8_t*)0xb9b6329004fd3490 = t996;

    // 0xd5ba11c8a10fa6ec: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t997;
    *(uint8_t*)0xb9b6329004fd3490 = t997;

    // 0xd5ba11c8a10fa6ee: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t998;
    *(uint8_t*)0xb9b6329004fd3490 = t998;

    // 0xd5ba11c8a10fa6f0: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t999;
    *(uint8_t*)0xb9b6329004fd3490 = t999;

    // 0xd5ba11c8a10fa6f2: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t1000;
    *(uint8_t*)0xb9b6329004fd3490 = t1000;

    // 0xd5ba11c8a10fa6f4: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t1001;
    *(uint8_t*)0xb9b6329004fd3490 = t1001;

    // 0xd5ba11c8a10fa6f6: add byte ptr [rax], al
    *(uint8_t*)0xb9b6329004fd3490 = t1002;
    *(uint8_t*)0xb9b6329004fd3490 = t1002;
```
