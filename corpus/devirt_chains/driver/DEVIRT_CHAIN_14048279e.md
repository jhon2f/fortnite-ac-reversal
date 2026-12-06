# Devirtualized pseudocode — chain driver_14048279e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048279e` |
| seed | `0x20106e31c7cc8cd5` |
| insns_emulated | `4000` |
| expected_insns | `1446` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5fd7ba41c06d59a5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1361 |
| raw mem_writes | 6452 |
| stmts after lifting | 2965 |
| constant-only writes before fold | 1648 |
| constant-only writes after fold  | 1648 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 895 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x5fd7ba41c06d466b
   rcx = 0xb81a9e0eda4aed6
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5fd7ba41c06d59a7
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3058)
    t2 = (v3098 + v3156)
    t3 = zext<?>(v4035)
    t4 = zext<?>(v4040)
    t5 = zext<?>(v4048)
    t6 = zext<?>(v4051)
    t7 = zext<?>(v4069)
    t8 = zext<?>(v4091)
    t9 = zext<?>(v4122)
   t10 = zext<?>(v4135)
   t11 = zext<?>(v4154)
   t12 = zext<?>(v4163)
   t13 = (v4183 >> 0x3e)
   t14 = (v4223 >> 0x1f)
   t15 = zext<?>(v4232)
   t16 = zext<?>(v4235)
   t17 = zext<?>(v4243)
   t18 = zext<?>(v4295)
   t19 = zext<?>(v4348)
   t20 = zext<?>(v4353)
   t21 = concat(extract<63:8>(v4236), 0x0)
   t22 = concat(extract<63:8>(v4236), 0x1)
   t23 = zext<?>(v4526)
   t24 = zext<?>(v4539)
   t25 = concat(0x0, (((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4564)
   t27 = zext<?>(v4567)
   t28 = zext<?>(v4576)
   t29 = zext<?>(v4587)
   t30 = concat(extract<63:8>(v4588), (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))
   t31 = concat(0x7fffff, ((v4610 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, extract<7:0>(v4652))
   t35 = concat(0x0, (extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))))
   t36 = concat(0x0, ((extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))) - 0x1))
   t37 = zext<?>(v4680)
   t38 = zext<?>(v4691)
   t39 = concat(0x0, ((v4708 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4716)
   t41 = concat(extract<63:8>(v4717), ((v4724 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, (((v4708 == 1) ? 0x1 : 0x0) & ((v4724 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, ((((v4708 == 1) ? 0x1 : 0x0) & ((v4724 == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))) - 0x1)))
   t44 = concat(0x0, (((((v4708 == 1) ? 0x1 : 0x0) & ((v4724 == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))) - 0x1)) & 0x2))
   t45 = concat(0x0, ((((((v4708 == 1) ? 0x1 : 0x0) & ((v4724 == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))) - 0x1)) & 0x2) >> 0x1))
   t46 = concat(0x0, (((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v4788 == 0) ? 0x1 : 0x0))
   t48 = zext<?>(v4792)
   t49 = zext<?>(v4801)
   t50 = zext<?>(v4804)
   t51 = zext<?>(v4813)
   t52 = zext<?>(v4836)
   t53 = concat(extract<63:8>(v4837), (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v4805), ((v4859 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, ((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, (((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)) | (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0)))
   t57 = concat(extract<63:8>(v4805), ((v4882 == 0) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v4837), ((v4882 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, (((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, ((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)))
   t61 = concat(0x0, (((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4921)
   t63 = zext<?>(v4951)
   t64 = concat(extract<63:8>(v4952), (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0))
   t65 = concat(extract<63:8>(v4922), ((v4974 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, (((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652)))
   t67 = concat(0x0, -((((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652))))
   t68 = concat(0x0, (-((((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652))) + (((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)) | (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0))))
   t69 = concat(0x0, ((((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0) & ((v4974 == 1) ? 0x1 : 0x0)))
   t70 = concat(0x0, (((((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0) & ((v4974 == 1) ? 0x1 : 0x0)) | (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0)))
   t71 = concat(0x0, ((-((((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652))) + (((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)) | (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0))) + (((((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0) & ((v4974 == 1) ? 0x1 : 0x0)) | (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0))))
   t72 = zext<?>(v5045)
   t73 = concat(extract<63:8>(v5046), (((-((((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652))) + (((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)) | (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0))) + (((((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0) & ((v4974 == 1) ? 0x1 : 0x0)) | (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0))) & 0x2))
   t74 = concat(extract<63:8>(v5046), ((((-((((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652))) + (((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)) | (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0))) + (((((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0) & ((v4974 == 1) ? 0x1 : 0x0)) | (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1))
   t75 = zext<?>(v5062)
   t76 = concat(extract<63:8>(v5063), (((((-((((((v4788 == 0) ? 0x1 : 0x0) & ((v4882 == 1) ? 0x1 : 0x0)) | ((v4882 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4652))) + (((((~(v4768) & ~(v4772)) == 1) ? 0x1 : 0x0) & ((v4859 == 1) ? 0x1 : 0x0)) | (((~(v4846) & ~(v4850)) == 1) ? 0x1 : 0x0))) + (((((~(v4913) & ~(v4917)) == 1) ? 0x1 : 0x0) & ((v4974 == 1) ? 0x1 : 0x0)) | (((~(v4961) & ~(v4965)) == 1) ? 0x1 : 0x0))) & 0x2) >> 0x1) & ((((((v4708 == 1) ? 0x1 : 0x0) & ((v4724 == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))) - 0x1)) & 0x2) >> 0x1)))
   t77 = (v4577 << 0x1f)
   t78 = (v4540 | v5079)
   t79 = zext<?>(v5094)
   t80 = (v5095 << 0x3e)
   t81 = (v5086 & v5104)
   t82 = (v5106 | v5097)
   t83 = (v5122 ^ v5120)
   t84 = (v5124 * v5120)
   t85 = (v5135 >> 0x3c)
   t86 = (v5144 >> 0x20)
   t87 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t88 = (v5153 ^ v5131)
   t89 = (v5169 ^ v5167)
   t90 = (v5171 * v5167)
   t91 = (v5182 >> 0x3c)
   t92 = (v5191 >> 0x20)
   t93 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
   t94 = (v5160 * v5120)
   t95 = (v5200 ^ v5178)
   t96 = (v5211 * v5167)
   t97 = (v5207 ^ v5218)
   t98 = (v5231 ^ v5229)
   t99 = (v5233 * v5229)
  t100 = (v5244 >> 0x3c)
  t101 = (v5253 >> 0x20)
  t102 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
  t103 = (v5269 ^ v5222)
  t104 = (v5262 ^ v5240)
  t105 = (v5278 * v5229)
  t106 = (v5285 ^ v5218)
  t107 = (v5296 ^ v5289)
  t108 = (v5298 | v5271)
  t109 = (v5113 ^ v5312)
  t110 = (v5314 * v5312)
  t111 = (v5325 >> 0x3c)
  t112 = (v5334 >> 0x20)
  t113 = (v5336 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
  t114 = (v5343 ^ v5321)
  t115 = (v5350 * v5312)
  t116 = (v5357 ^ v5218)
  t117 = (v5368 ^ v5361)
  t118 = (v5370 | v5305)
  t119 = concat(extract<63:8>(v5377), ((v5382 == 0) ? 0x1 : 0x0))
  t120 = zext<?>(v5410)
  t121 = zext<?>(v5415)
  t122 = zext<?>(v5435)
  t123 = zext<?>(v5444)
  t124 = zext<?>(v5466)
  t125 = zext<?>(v5475)
  t126 = zext<?>(v5547)
  t127 = zext<?>(v5552)
  t128 = zext<?>(v5701)
  t129 = (v5665 * v5702)
  t130 = (v5691 + v5720)
  t131 = concat(extract<63:8>(v6849), 0x0)
  t132 = zext<?>(v7534)
  t133 = zext<?>(v7537)
  t134 = zext<?>(v7545)
  t135 = zext<?>(v7554)
  t136 = zext<?>(v7559)
  t137 = zext<?>(v7567)
  t138 = zext<?>(v7576)
  t139 = zext<?>(v7579)
  t140 = zext<?>(v7588)
  t141 = (v7598 >> 0x1f)
  t142 = (v7607 >> 0x1e)
  t143 = zext<?>(v7618)
  t144 = concat(0x0, ((v7635 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7660)
  t147 = zext<?>(v7671)
  t148 = zext<?>(v7676)
  t149 = zext<?>(v7685)
  t150 = (v7686 << 0x1f)
  t151 = (v7589 | v7696)
  t152 = zext<?>(v7710)
  t153 = zext<?>(v7718)
  t154 = (v7609 >> 0x3e)
  t155 = concat(0x8fb23, ((v7735 == 1) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v7661), ((v7748 == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((v7635 == 1) ? 0x1 : 0x0) & ((v7748 == 1) ? 0x1 : 0x0)))
  t158 = concat(0x0, ((((v7635 == 1) ? 0x1 : 0x0) & ((v7748 == 1) ? 0x1 : 0x0)) | ((v7735 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v7711), (((~(v7768) & ~(v7772)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7793)
  t161 = concat(extract<63:8>(v7794), ((v7799 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((((v7635 == 1) ? 0x1 : 0x0) & ((v7748 == 1) ? 0x1 : 0x0)) | ((v7735 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7726)))
  t163 = concat(0x0, ((((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0) & ((v7799 == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, (((((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0) & ((v7799 == 1) ? 0x1 : 0x0)) | (((~(v7768) & ~(v7772)) == 1) ? 0x1 : 0x0)))
  t165 = concat(0x0, ((((((v7635 == 1) ? 0x1 : 0x0) & ((v7748 == 1) ? 0x1 : 0x0)) | ((v7735 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7726)) - (((((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0) & ((v7799 == 1) ? 0x1 : 0x0)) | (((~(v7768) & ~(v7772)) == 1) ? 0x1 : 0x0))))
  t166 = concat(0x0, (((((((v7635 == 1) ? 0x1 : 0x0) & ((v7748 == 1) ? 0x1 : 0x0)) | ((v7735 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7726)) - (((((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0) & ((v7799 == 1) ? 0x1 : 0x0)) | (((~(v7768) & ~(v7772)) == 1) ? 0x1 : 0x0))) + 0x2))
  t167 = zext<?>(v7842)
  t168 = (v7843 << 0x3e)
  t169 = (v7703 & v7852)
  t170 = (v7854 | v7845)
  t171 = (v7890 * v7892)
  t172 = (v7892 - v7861)
  t173 = (v7894 - v7912)
  t174 = (v7975 >> 0xa)
  t175 = (v7977 - v7912)
  t176 = (v8679 - v8621)
  t177 = (v8693 - v8621)
  t178 = zext<?>(v8773)
  t179 = zext<?>(v8778)
  t180 = zext<?>(v8786)
  t181 = zext<?>(v8791)
  t182 = concat(extract<63:8>(v8779), 0x1)
  t183 = zext<?>(v8845)
  t184 = zext<?>(v8850)
  t185 = zext<?>(v8858)
  t186 = zext<?>(v8866)
  t187 = (v8874 >> 0x1f)
  t188 = zext<?>(v8883)
  t189 = zext<?>(v8886)
  t190 = (v8896 >> 0x1f)
  t191 = zext<?>(v8905)
  t192 = zext<?>(v8908)
  t193 = concat(0x0, (((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v8950)
  t196 = zext<?>(v8961)
  t197 = zext<?>(v8969)
  t198 = zext<?>(v8978)
  t199 = zext<?>(v8987)
  t200 = (v8979 << 0x1f)
  t201 = (v8867 | v8995)
  t202 = (v9009 >> 0x3e)
  t203 = (v7952 >> 0x3e)
  t204 = zext<?>(v9025)
  t205 = concat(extract<63:8>(v9026), (extract<7:0>(v9018) | extract<7:0>(v9011)))
  t206 = concat(extract<63:8>(v8887), (((~(v9037) & ~(v9041)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v9045)
  t208 = concat(extract<63:8>(v9046), ((v9059 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, ((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)) | (((~(v9037) & ~(v9041)) == 1) ? 0x1 : 0x0)))
  t211 = concat(extract<63:8>(v9046), (((~(v9079) & ~(v9083)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v9087)
  t213 = zext<?>(v9096)
  t214 = concat(extract<63:8>(v8962), ((v9110 == 1) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v9018), (extract<7:0>(v9018) + extract<7:0>(v9011)))
  t216 = concat(extract<63:8>(v9018), ((extract<7:0>(v9018) + extract<7:0>(v9011)) + (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)) | (((~(v9037) & ~(v9041)) == 1) ? 0x1 : 0x0))))
  t217 = concat(0x0, ((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9110 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9110 == 1) ? 0x1 : 0x0)) | (((~(v9079) & ~(v9083)) == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, ((((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9110 == 1) ? 0x1 : 0x0)) | (((~(v9079) & ~(v9083)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9018) | extract<7:0>(v9011))))
  t220 = concat(extract<63:8>(v9018), (((extract<7:0>(v9018) + extract<7:0>(v9011)) + (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)) | (((~(v9037) & ~(v9041)) == 1) ? 0x1 : 0x0))) - ((((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9110 == 1) ? 0x1 : 0x0)) | (((~(v9079) & ~(v9083)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9018) | extract<7:0>(v9011)))))
  t221 = -(v3019)
  t222 = (v9002 & v9174)
  t223 = (v9166 + v9176)
  t224 = zext<?>(v9192)
  t225 = (v9193 << 0x3e)
  t226 = (v9183 + v9195)
  t227 = (v9226 + v9224)
  t228 = (v9230 & v9228)
  t229 = (v9226 >> 0x29)
  t230 = zext<?>(v9254)
  t231 = (v9255 << 0x29)
  t232 = (v9263 | v9232)
  t233 = (v9279 * v9277)
  t234 = (v9378 << 0x1f)
  t235 = (v9387 | v9380)
  t236 = (v9389 & v9174)
  t237 = (v9405 + v9403)
  t238 = zext<?>(v9415)
  t239 = (v9416 << 0x3e)
  t240 = (v9418 - v9371)
  t241 = (v9407 + v9425)
  t242 = (v9441 * v9433)
  t243 = (v9559 + v9443)
  t244 = (v9598 - v9600)
  t245 = (v9762 + v9600)
  t246 = (v9787 + v9785)
  t247 = (v9845 + v9600)
  t248 = (v10451 * v10449)
  t249 = (v10457 >> 0x20)
  t250 = (v10466 >> 0x3c)
  t251 = (v10459 >> (zext<64>(extract<7:0>(v10468)) & 0x3f))
  t252 = (v10475 ^ v10453)
  t253 = (v10482 * v10449)
  t254 = (v10489 ^ v10445)
  t255 = (v10513 * v10493)
  t256 = (v10519 ^ v10445)
  t257 = (v10521 ^ v10515)
  t258 = (v10493 * v10447)
  t259 = (v10539 - v10535)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2805)
  t345 = extract<55:48>(v2805)
  t346 = extract<47:40>(v2805)
  t347 = extract<39:32>(v2805)
  t348 = extract<31:24>(v2805)
  t349 = extract<23:16>(v2805)
  t350 = extract<15:8>(v2805)
  t351 = extract<63:56>(v2818)
  t352 = extract<55:48>(v2818)
  t353 = extract<47:40>(v2818)
  t354 = extract<39:32>(v2818)
  t355 = extract<31:24>(v2818)
  t356 = extract<23:16>(v2818)
  t357 = extract<15:8>(v2818)
  t358 = extract<63:56>(v2993)
  t359 = extract<55:48>(v2993)
  t360 = extract<47:40>(v2993)
  t361 = extract<39:32>(v2993)
  t362 = extract<31:24>(v2993)
  t363 = extract<23:16>(v2993)
  t364 = extract<15:8>(v2993)
  t365 = extract<63:56>(v3006)
  t366 = extract<55:48>(v3006)
  t367 = extract<47:40>(v3006)
  t368 = extract<39:32>(v3006)
  t369 = extract<31:24>(v3006)
  t370 = extract<23:16>(v3006)
  t371 = extract<15:8>(v3006)
  t372 = extract<63:56>(v3019)
  t373 = extract<55:48>(v3019)
  t374 = extract<47:40>(v3019)
  t375 = extract<39:32>(v3019)
  t376 = extract<31:24>(v3019)
  t377 = extract<23:16>(v3019)
  t378 = extract<15:8>(v3019)
  t379 = extract<63:56>(v3045)
  t380 = extract<55:48>(v3045)
  t381 = extract<47:40>(v3045)
  t382 = extract<39:32>(v3045)
  t383 = extract<31:24>(v3045)
  t384 = extract<23:16>(v3045)
  t385 = extract<15:8>(v3045)
  t386 = extract<31:0>(v2057)
  t387 = extract<63:56>(v3059)
  t388 = extract<55:48>(v3059)
  t389 = extract<47:40>(v3059)
  t390 = extract<39:32>(v3059)
  t391 = extract<63:56>(v3072)
  t392 = extract<55:48>(v3072)
  t393 = extract<47:40>(v3072)
  t394 = extract<39:32>(v3072)
  t395 = extract<31:24>(v3072)
  t396 = extract<23:16>(v3072)
  t397 = extract<15:8>(v3072)
  t398 = extract<63:56>(v3085)
  t399 = extract<55:48>(v3085)
  t400 = extract<47:40>(v3085)
  t401 = extract<39:32>(v3085)
  t402 = extract<31:24>(v3085)
  t403 = extract<23:16>(v3085)
  t404 = extract<15:8>(v3085)
  t405 = extract<63:56>(v3175)
  t406 = extract<55:48>(v3175)
  t407 = extract<47:40>(v3175)
  t408 = extract<39:32>(v3175)
  t409 = extract<31:24>(v3175)
  t410 = extract<23:16>(v3175)
  t411 = extract<15:8>(v3175)
  t412 = extract<31:0>(v4033)
  t413 = (v4035 & 0x7fffffff)
  t414 = -(v4048)
  t415 = extract<31:24>(v4051)
  t416 = extract<23:16>(v4051)
  t417 = extract<15:8>(v4051)
  t418 = -(extract<31:0>(v4033))
  t419 = extract<63:56>(v4070)
  t420 = extract<55:48>(v4070)
  t421 = extract<47:40>(v4070)
  t422 = extract<39:32>(v4070)
  t423 = extract<31:24>(v4069)
  t424 = extract<23:16>(v4069)
  t425 = extract<15:8>(v4069)
  t426 = (v4069 & 0x7fffffff)
  t427 = extract<31:24>(v4091)
  t428 = extract<23:16>(v4091)
  t429 = extract<15:8>(v4091)
  t430 = (v4069 + 0x2)
  t431 = (v4122 & 0x7fffffff)
  t432 = extract<63:56>(v4136)
  t433 = extract<55:48>(v4136)
  t434 = extract<47:40>(v4136)
  t435 = extract<39:32>(v4136)
  t436 = extract<31:24>(v4135)
  t437 = extract<23:16>(v4135)
  t438 = extract<15:8>(v4135)
  t439 = (v4122 - 0xaa33dd5)
  t440 = (v4154 + 0x5837)
  t441 = extract<63:56>(v4164)
  t442 = extract<55:48>(v4164)
  t443 = extract<47:40>(v4164)
  t444 = extract<39:32>(v4164)
  t445 = extract<31:24>(v4163)
  t446 = extract<23:16>(v4163)
  t447 = extract<15:8>(v4163)
  t448 = extract<63:56>(v4185)
  t449 = extract<55:48>(v4185)
  t450 = extract<47:40>(v4185)
  t451 = extract<39:32>(v4185)
  t452 = extract<31:24>(v4185)
  t453 = extract<23:16>(v4185)
  t454 = extract<15:8>(v4185)
  t455 = extract<31:0>(v4225)
  t456 = (v4232 & 0x7fffffff)
  t457 = (v4243 & 0x7fffffff)
  t458 = (v4348 & 0x7fffffff)
  t459 = (v4243 - 0x2)
  t460 = (v4526 & 0x7fffffff)
  t461 = (v4295 - v4539)
  t462 = extract<31:0>(v4562)
  t463 = (v4564 - 0x1)
  t464 = (v4348 + v4567)
  t465 = (v4576 & 0x7fffffff)
  t466 = (v4353 - v4587)
  t467 = (v4567 & 0x7fffffff)
  t468 = (v4526 + 0xfffc)
  t469 = (v4680 & 0x7fffffff)
  t470 = (v4691 - 0xfffc)
  t471 = extract<31:0>((v4714 + v4577))
  t472 = (v4716 & 0x7fffffff)
  t473 = -(v4091)
  t474 = (v4051 & 0x7fffffff)
  t475 = (extract<31:0>(v4225) + extract<31:0>(v4790))
  t476 = extract<31:0>(v4774)
  t477 = (v4801 - v4792)
  t478 = -(v4792)
  t479 = (v4804 & 0x7fffffff)
  t480 = -(v4836)
  t481 = (v4813 & 0x7fffffff)
  t482 = (0x2 - v4135)
  t483 = (v4804 + extract<31:0>(v4919))
  t484 = extract<63:56>(v4930)
  t485 = extract<55:48>(v4930)
  t486 = extract<47:40>(v4930)
  t487 = extract<39:32>(v4930)
  t488 = extract<31:24>(v4921)
  t489 = extract<23:16>(v4921)
  t490 = extract<15:8>(v4921)
  t491 = (v4921 & 0x7fffffff)
  t492 = -(v4951)
  t493 = extract<31:0>(v5026)
  t494 = extract<31:0>(v5055)
  t495 = ((extract<7:0>(v4652) + (((((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0) & ((v4610 == 1) ? 0x1 : 0x0)) | (((~(v4597) & ~(v4601)) == 1) ? 0x1 : 0x0))) - 0x1)
  t496 = zext<?>(v5093)
  t497 = zext<?>(v5409)
  t498 = (v4163 * v5410)
  t499 = extract<63:56>(v5411)
  t500 = extract<55:48>(v5411)
  t501 = extract<47:40>(v5411)
  t502 = extract<39:32>(v5411)
  t503 = extract<31:24>(v5410)
  t504 = extract<23:16>(v5410)
  t505 = extract<15:8>(v5410)
  t506 = (0xaa33dd5 + v5415)
  t507 = (v5435 + 0xffffa7c9)
  t508 = extract<15:8>(v5444)
  t509 = extract<15:0>(v5444)
  t510 = (0x2 + v4069)
  t511 = (v5466 + 0xf0004)
  t512 = (v5475 * v5410)
  t513 = (v5547 + 0xfffffffe)
  t514 = extract<15:8>(v5552)
  t515 = extract<15:0>(v5552)
  t516 = (v3058 >> 0x1f)
  t517 = extract<63:56>(v5702)
  t518 = extract<55:48>(v5702)
  t519 = extract<47:40>(v5702)
  t520 = extract<39:32>(v5702)
  t521 = extract<31:24>(v5701)
  t522 = extract<23:16>(v5701)
  t523 = extract<15:8>(v5701)
  t524 = extract<31:0>(v7532)
  t525 = (v7534 & 0x34f220fe)
  t526 = (v7537 + v7537)
  t527 = extract<31:0>((v7532 + v7530))
  t528 = (v7554 & 0x7fffffff)
  t529 = -(v7545)
  t530 = extract<31:0>((v7532 + v7568))
  t531 = (v7576 + 0x34f220fe)
  t532 = (v7579 & 0x7fffffff)
  t533 = (extract<31:0>(v7611) & 0x11f64654)
  t534 = (v7559 - 0x34f220fe)
  t535 = (v7588 - v7559)
  t536 = (extract<31:0>(v7600) + extract<31:0>(v7641))
  t537 = extract<31:0>((v7661 + v7669))
  t538 = (v7671 - v7618)
  t539 = (v7676 - extract<31:0>(v7658))
  t540 = (v7671 & 0x7fffffff)
  t541 = (v7685 & 0x7fffffff)
  t542 = (v7710 - 0x8fb232a)
  t543 = (v7660 & 0x7fffffff)
  t544 = (v7718 - v7710)
  t545 = extract<63:56>(v7774)
  t546 = extract<55:48>(v7774)
  t547 = extract<47:40>(v7774)
  t548 = extract<39:32>(v7774)
  t549 = extract<31:24>(v7774)
  t550 = extract<23:16>(v7774)
  t551 = extract<15:8>(v7774)
  t552 = (v7618 | extract<31:0>(v7658))
  t553 = (((((((v7635 == 1) ? 0x1 : 0x0) & ((v7748 == 1) ? 0x1 : 0x0)) | ((v7735 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7726)) - (((((~(v7652) & ~(v7656)) == 1) ? 0x1 : 0x0) & ((v7799 == 1) ? 0x1 : 0x0)) | (((~(v7768) & ~(v7772)) == 1) ? 0x1 : 0x0))) + 0x2)
  t554 = zext<?>(v7841)
  t555 = extract<63:56>(v8050)
  t556 = extract<55:48>(v8050)
  t557 = extract<47:40>(v8050)
  t558 = extract<39:32>(v8050)
  t559 = extract<31:24>(v8050)
  t560 = extract<23:16>(v8050)
  t561 = extract<15:8>(v8050)
  t562 = extract<63:56>(v8550)
  t563 = extract<55:48>(v8550)
  t564 = extract<47:40>(v8550)
  t565 = extract<39:32>(v8550)
  t566 = extract<31:24>(v8550)
  t567 = extract<23:16>(v8550)
  t568 = extract<15:8>(v8550)
  t569 = extract<31:0>(v7952)
  t570 = (v8773 | extract<31:0>(v8776))
  t571 = extract<31:0>((v7952 + v8776))
  t572 = (v8786 - v8778)
  t573 = extract<31:0>(v8776)
  t574 = (v8845 & 0x7fffffff)
  t575 = (v8786 & 0x7fffffff)
  t576 = (v8791 & 0x7fffffff)
  t577 = extract<31:0>(v8876)
  t578 = (v8883 & 0x7fffffff)
  t579 = extract<31:0>((v8898 + v8876))
  t580 = (extract<31:0>(v8876) | extract<31:0>(v8898))
  t581 = (v8850 - v8858)
  t582 = (v8866 - v8858)
  t583 = (v8905 + extract<31:0>(v8931))
  t584 = (v8950 & 0x7fffffff)
  t585 = (v8950 - v8908)
  t586 = (v8969 - extract<31:0>(v8948))
  t587 = (0x7fffffff & v8978)
  t588 = extract<31:0>(v9018)
  t589 = (v8886 - v8961)
  t590 = (extract<31:0>(v8898) + extract<31:0>(v8931))
  t591 = (v9045 & 0x7fffffff)
  t592 = (v8987 - v8961)
  t593 = (v8908 + extract<31:0>(v8948))
  t594 = -(v9087)
  t595 = (v9096 & 0x7fffffff)
  t596 = (((extract<7:0>(v9018) + extract<7:0>(v9011)) + (((((~(v8925) & ~(v8929)) == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)) | (((~(v9037) & ~(v9041)) == 1) ? 0x1 : 0x0))) - ((((((~(v8942) & ~(v8946)) == 1) ? 0x1 : 0x0) & ((v9110 == 1) ? 0x1 : 0x0)) | (((~(v9079) & ~(v9083)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9018) | extract<7:0>(v9011))))
  t597 = zext<?>(v9191)
  t598 = (v9232 - v9224)
  t599 = ((extract<31:0>(v9239) + 0xffffffff) + zext<?>(v9248))
  t600 = zext<?>(v5042)
  t601 = extract<63:56>(v9658)
  t602 = extract<55:48>(v9658)
  t603 = extract<47:40>(v9658)
  t604 = extract<39:32>(v9658)
  t605 = extract<31:24>(v9658)
  t606 = extract<23:16>(v9658)
  t607 = extract<15:8>(v9658)
  t608 = extract<63:56>(v9216)
  t609 = extract<55:48>(v9216)
  t610 = extract<47:40>(v9216)
  t611 = extract<39:32>(v9216)
  t612 = extract<31:24>(v9216)
  t613 = extract<23:16>(v9216)
  t614 = extract<15:8>(v9216)
  t615 = extract<63:56>(v9766)
  t616 = extract<55:48>(v9766)
  t617 = extract<47:40>(v9766)
  t618 = extract<39:32>(v9766)
  t619 = extract<31:24>(v9766)
  t620 = extract<23:16>(v9766)
  t621 = extract<15:8>(v9766)
  t622 = extract<63:56>(v10321)
  t623 = extract<55:48>(v10321)
  t624 = extract<47:40>(v10321)
  t625 = extract<39:32>(v10321)
  t626 = extract<31:24>(v10321)
  t627 = extract<23:16>(v10321)
  t628 = extract<15:8>(v10321)
  t629 = extract<63:56>(v10329)
  t630 = extract<55:48>(v10329)
  t631 = extract<47:40>(v10329)
  t632 = extract<39:32>(v10329)
  t633 = extract<31:24>(v10329)
  t634 = extract<23:16>(v10329)
  t635 = extract<15:8>(v10329)
  t636 = extract<63:56>(v10359)
  t637 = extract<55:48>(v10359)
  t638 = extract<47:40>(v10359)
  t639 = extract<39:32>(v10359)
  t640 = extract<31:24>(v10359)
  t641 = extract<23:16>(v10359)
  t642 = extract<15:8>(v10359)
  t643 = extract<7:0>(v10541)
  t644 = (0x2 * extract<7:0>(v10541))
  t645 = (0x3 * extract<7:0>(v10541))
  t646 = (0x4 * extract<7:0>(v10541))
  t647 = (0x5 * extract<7:0>(v10541))
  t648 = (0x6 * extract<7:0>(v10541))
  t649 = (0x7 * extract<7:0>(v10541))
  t650 = (0x8 * extract<7:0>(v10541))
  t651 = (0x9 * extract<7:0>(v10541))
  t652 = (0xa * extract<7:0>(v10541))
  t653 = (0xb * extract<7:0>(v10541))
  t654 = (0xc * extract<7:0>(v10541))
  t655 = (0xd * extract<7:0>(v10541))
  t656 = (0xe * extract<7:0>(v10541))
  t657 = (0xf * extract<7:0>(v10541))
  t658 = (0x10 * extract<7:0>(v10541))
  t659 = (0x11 * extract<7:0>(v10541))
  t660 = (0x12 * extract<7:0>(v10541))
  t661 = (0x13 * extract<7:0>(v10541))
  t662 = (0x14 * extract<7:0>(v10541))
  t663 = (0x15 * extract<7:0>(v10541))
  t664 = (0x16 * extract<7:0>(v10541))
  t665 = (0x17 * extract<7:0>(v10541))
  t666 = (0x18 * extract<7:0>(v10541))
  t667 = (0x19 * extract<7:0>(v10541))
  t668 = (0x1a * extract<7:0>(v10541))
  t669 = (0x1b * extract<7:0>(v10541))
  t670 = (0x1c * extract<7:0>(v10541))
  t671 = (0x1d * extract<7:0>(v10541))
  t672 = (0x1e * extract<7:0>(v10541))
  t673 = (0x1f * extract<7:0>(v10541))
  t674 = (0x20 * extract<7:0>(v10541))
  t675 = (0x21 * extract<7:0>(v10541))
  t676 = (0x22 * extract<7:0>(v10541))
  t677 = (0x23 * extract<7:0>(v10541))
  t678 = (0x24 * extract<7:0>(v10541))
  t679 = (0x25 * extract<7:0>(v10541))
  t680 = (0x26 * extract<7:0>(v10541))
  t681 = (0x27 * extract<7:0>(v10541))
  t682 = (0x28 * extract<7:0>(v10541))
  t683 = (0x29 * extract<7:0>(v10541))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019f293: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cc7ae7: mov rbp, rsp
    rbp = v2770;

    // 0x140cc7af1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cc7afc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140cc7b08: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140cc7b14: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140cc7b1c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140cc7b2b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140cc7b64: mov r8, rdi
    r8 = v2888;

    // 0x140cc7b6f: mov rcx, rdi
    rcx = v2903;

    // 0x140cc7b8c: add rax, rdx
    rax = v2937;

    // 0x140cc7bb8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140cc7bc4: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140cc7bd3: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140cc7be2: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140cc7bf1: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140cc7c00: mov ecx, dword ptr [r12 + 0x120]
    rcx = t1;

    // 0x140cc7c0c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140cc7c1b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140cc7c2a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140cc7c50: mov rbx, r9
    rbx = v2831;

    // 0x140cc7c72: add rsi, rax
    rsi = t2;

    // 0x140cc7c9f: mov r8, rcx
    r8 = v3225;

    // 0x140cc7cca: mov r11, r13
    r11 = v3233;

    // 0x140cc7cee: or rdx, rax
    rdx = v3257;

    // 0x140cc7cf3: mov rax, r13
    rax = v3233;

    // 0x140cc7d17: or rdx, rax
    rdx = v3390;

    // 0x140cc7d2e: mov r11, r10
    r11 = v2846;

    // 0x140cc7d45: mov r10, rcx
    r10 = v3447;

    // 0x140cc7d4f: mov rax, rdx
    rax = v3397;

    // 0x140cc7d52: mov r9, rdi
    r9 = v2903;

    // 0x140cc7d5c: mov r15, r8
    r15 = v3227;

    // 0x140cc7d71: mov rdx, rcx
    rdx = v3497;

    // 0x140cc7d74: mov r8, rcx
    r8 = v3497;

    // 0x140cc7d77: xor rdx, rax
    rdx = v3499;

    // 0x140cc7d7e: mov rcx, rdx
    rcx = v3512;

    // 0x140cc7d85: mov rbx, rdx
    rbx = v3512;

    // 0x140cc7d99: mov rdi, r8
    rdi = v3503;

    // 0x140cc7d9c: mov r14, r8
    r14 = v3503;

    // 0x140cc7d9f: xor rdi, rsi
    rdi = v3541;

    // 0x140cc7da6: mov rcx, rdi
    rcx = v3554;

    // 0x140cc7dad: mov r8, rdi
    r8 = v3554;

    // 0x140cc7ddf: mov r8, r14
    r8 = v3545;

    // 0x140cc7de2: mov rsi, r14
    rsi = v3545;

    // 0x140cc7de5: xor rsi, rax
    rsi = v3621;

    // 0x140cc7dec: mov rcx, rsi
    rcx = v3634;

    // 0x140cc7df3: mov rdi, rsi
    rdi = v3634;

    // 0x140cc7e22: mov rax, rsi
    rax = v3701;

    // 0x140cc7e28: mov r9, rax
    r9 = v3705;

    // 0x140cc7e2f: mov r14, r10
    r14 = v3455;

    // 0x140cc7e37: or rcx, rdx
    rcx = v3614;

    // 0x140cc7e47: mov rsi, r8
    rsi = v3623;

    // 0x140cc7e4a: xor rsi, rdx
    rsi = v3752;

    // 0x140cc7e51: mov rcx, rsi
    rcx = v3763;

    // 0x140cc7e58: mov rdi, rsi
    rdi = v3763;

    // 0x140cc7e7e: mov r10, rdx
    r10 = v3827;

    // 0x140cc7e92: mov rdi, r8
    rdi = v3623;

    // 0x140cc7e95: xor rdi, rsi
    rdi = v3831;

    // 0x140cc7e9c: mov rcx, rdi
    rcx = v3853;

    // 0x140cc7ea3: mov rdx, rdi
    rdx = v3853;

    // 0x140cc7ec5: mov rsi, r8
    rsi = v3623;

    // 0x140cc7ec8: xor rsi, rax
    rsi = v3911;

    // 0x140cc7ecf: mov rcx, rsi
    rcx = v3922;

    // 0x140cc7ed6: mov rdi, rsi
    rdi = v3922;

    // 0x140cc7f04: imul r14, r10
    r14 = v3728;

    // 0x140cc7f24: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2993;

    // 0x140cc7f2b: mov eax, r9d
    rax = t3;

    // 0x140cc7f33: and eax, edx
    rax = t4;

    // 0x140cc7f35: mov esi, r9d
    rsi = t5;

    // 0x140cc7f38: neg esi
    rsi = t6;

    // 0x140cc7f43: sub esi, r9d
    rsi = t7;

    // 0x140cc7f4d: mov edi, esi
    rdi = t7;

    // 0x140cc7f4f: and edi, edx
    rdi = t8;

    // 0x140cc7f5e: add esi, ecx
    rsi = t9;

    // 0x140cc7f60: mov rdi, rcx
    rdi = v3980;

    // 0x140cc7f63: mov ecx, esi
    rcx = t9;

    // 0x140cc7f65: and ecx, edx
    rcx = t10;

    // 0x140cc7f6e: sub esi, r11d
    rsi = t11;

    // 0x140cc7f71: add esi, 0x5837
    rsi = t12;

    // 0x140cc7f7e: mov rcx, r9
    rcx = v4033;

    // 0x140cc7f81: shr rcx, 0x3e
    rcx = t13;

    // 0x140cc7f89: mov rcx, rdi
    rcx = v4131;

    // 0x140cc7f94: mov r14, r9
    r14 = v4033;

    // 0x140cc7f97: shr r14, 0x1f
    r14 = t14;

    // 0x140cc7f9b: mov ecx, r14d
    rcx = t15;

    // 0x140cc7f9e: and ecx, edx
    rcx = t16;

    // 0x140cc7fa0: mov ebx, r9d
    rbx = t17;

    // 0x140cc7fa7: sub ebx, r13d
    rbx = t17;

    // 0x140cc7fba: mov r11d, ebx
    r11 = t17;

    // 0x140cc7fc3: and r11d, r9d
    r11 = t18;

    // 0x140cc7fcf: mov rax, qword ptr [rbp - 0x30]
    rax = v3266;

    // 0x140cc7fdd: lea r13d, [r8 + r14]
    r13 = t19;

    // 0x140cc7fe1: mov r10d, r13d
    r10 = t19;

    // 0x140cc7fe4: and r10d, r9d
    r10 = t20;

    // 0x140cc7fea: seta cl
    rcx = t21;

    // 0x140cc8006: sete cl
    rcx = t22;

    // 0x140cc800d: mov rcx, rdi
    rcx = v4131;

    // 0x140cc8010: mov r15, rdi
    r15 = v4131;

    // 0x140cc8026: mov r9, rdi
    r9 = v4131;

    // 0x140cc8055: sub ebx, r9d
    rbx = t23;

    // 0x140cc8058: mov r8d, ebx
    r8 = t23;

    // 0x140cc8061: and r8d, r9d
    r8 = t24;

    // 0x140cc8069: seta al
    rax = t25;

    // 0x140cc806c: mov r11d, eax
    r11 = t26;

    // 0x140cc806f: sub r11d, edi
    r11 = t27;

    // 0x140cc8072: add r13d, r11d
    r13 = t28;

    // 0x140cc8075: mov edi, r13d
    rdi = t28;

    // 0x140cc8078: and edi, r9d
    rdi = t29;

    // 0x140cc807e: seta dil
    rdi = t30;

    // 0x140cc8089: sete r9b
    r9 = t31;

    // 0x140cc8095: and al, r9b
    rax = t32;

    // 0x140cc8098: or al, dil
    rax = t33;

    // 0x140cc809b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4185;

    // 0x140cc809f: add sil, r10b
    rsi = t34;

    // 0x140cc80a2: add sil, al
    rsi = t35;

    // 0x140cc80a5: sub sil, dl
    rsi = t36;

    // 0x140cc80ad: add ebx, ecx
    rbx = t37;

    // 0x140cc80b4: and ebx, eax
    rbx = t38;

    // 0x140cc80ba: setb al
    rax = t39;

    // 0x140cc80bd: lea ecx, [rax + r13]
    rcx = t40;

    // 0x140cc80c7: sete cl
    rcx = t41;

    // 0x140cc80ca: and al, cl
    rax = t42;

    // 0x140cc80cc: add al, sil
    rax = t43;

    // 0x140cc80cf: and al, 2
    rax = t44;

    // 0x140cc80d1: shr al, 1
    rax = t45;

    // 0x140cc80d5: mov edx, dword ptr [rbp - 0x80]
    rdx = t8;

    // 0x140cc80de: seta cl
    rcx = t46;

    // 0x140cc80ed: setne dil
    rdi = t47;

    // 0x140cc80f1: add r14d, edi
    r14 = t48;

    // 0x140cc80f4: mov edx, ecx
    rdx = t49;

    // 0x140cc80f6: sub edx, r14d
    rdx = t50;

    // 0x140cc80f9: neg r14d
    r14 = t51;

    // 0x140cc80fc: mov r9, qword ptr [rbp - 0x30]
    r9 = v3266;

    // 0x140cc8100: add r9d, edx
    r9 = t50;

    // 0x140cc8103: mov ebx, r9d
    rbx = t50;

    // 0x140cc810c: and ebx, r11d
    rbx = t52;

    // 0x140cc8112: seta bl
    rbx = t53;

    // 0x140cc811b: sete dl
    rdx = t54;

    // 0x140cc811e: and cl, dl
    rcx = t55;

    // 0x140cc8120: or cl, bl
    rcx = t56;

    // 0x140cc8129: setne dl
    rdx = t57;

    // 0x140cc812c: sete bl
    rbx = t58;

    // 0x140cc812f: and dil, bl
    rdi = t59;

    // 0x140cc8132: or dil, dl
    rdi = t60;

    // 0x140cc8143: seta dl
    rdx = t61;

    // 0x140cc8146: add r9d, edx
    r9 = t62;

    // 0x140cc8149: add r15d, r9d
    r15 = t62;

    // 0x140cc8153: mov ebx, r15d
    rbx = t62;

    // 0x140cc8156: and ebx, r11d
    rbx = t63;

    // 0x140cc815c: seta bl
    rbx = t64;

    // 0x140cc8166: sete r9b
    r9 = t65;

    // 0x140cc816a: add dil, r10b
    rdi = t66;

    // 0x140cc816d: mov r10, qword ptr [rbp - 0x60]
    r10 = v3345;

    // 0x140cc8171: sub r10b, dil
    r10 = t67;

    // 0x140cc8174: add r10b, cl
    r10 = t68;

    // 0x140cc8177: add r10b, byte ptr [rbp - 0x28]
    r10 = t68;

    // 0x140cc817b: and dl, r9b
    rdx = t69;

    // 0x140cc817e: or dl, bl
    rdx = t70;

    // 0x140cc8180: add r10b, dl
    r10 = t71;

    // 0x140cc8187: mov edi, r10d
    rdi = t72;

    // 0x140cc818a: and dil, 2
    rdi = t73;

    // 0x140cc818e: shr dil, 1
    rdi = t74;

    // 0x140cc8191: mov ebx, edi
    rbx = t75;

    // 0x140cc8193: and bl, al
    rbx = t76;

    // 0x140cc8197: shl r13, 0x1f
    r13 = t77;

    // 0x140cc819b: or r8, r13
    r8 = t78;

    // 0x140cc819e: movzx eax, sil
    rax = t79;

    // 0x140cc81a2: shl rax, 0x3e
    rax = t80;

    // 0x140cc81b0: and r8, rcx
    r8 = t81;

    // 0x140cc81b3: or r8, rax
    r8 = t82;

    // 0x140cc81c0: mov rax, r8
    rax = v5113;

    // 0x140cc81c3: xor rax, rdx
    rax = t83;

    // 0x140cc81c6: imul rax, rdx
    rax = t84;

    // 0x140cc81ca: mov rcx, rax
    rcx = v5131;

    // 0x140cc81cd: shr rcx, 0x3c
    rcx = t85;

    // 0x140cc81d1: mov rsi, rax
    rsi = v5131;

    // 0x140cc81d4: shr rsi, 0x20
    rsi = t86;

    // 0x140cc81d8: shr rsi, cl
    rsi = t87;

    // 0x140cc81db: xor rsi, rax
    rsi = t88;

    // 0x140cc81e8: mov r10, r8
    r10 = v5113;

    // 0x140cc81eb: xor r10, r9
    r10 = t89;

    // 0x140cc81ee: imul r10, r9
    r10 = t90;

    // 0x140cc81f2: mov rcx, r10
    rcx = v5178;

    // 0x140cc81f5: shr rcx, 0x3c
    rcx = t91;

    // 0x140cc81f9: mov rax, r10
    rax = v5178;

    // 0x140cc81fc: shr rax, 0x20
    rax = t92;

    // 0x140cc8200: shr rax, cl
    rax = t93;

    // 0x140cc8203: imul rsi, rdx
    rsi = t94;

    // 0x140cc8207: xor rax, r10
    rax = t95;

    // 0x140cc820a: imul rax, r9
    rax = t96;

    // 0x140cc820e: xor rsi, rax
    rsi = t97;

    // 0x140cc821b: mov r9, r8
    r9 = v5113;

    // 0x140cc821e: xor r9, rdx
    r9 = t98;

    // 0x140cc8221: imul r9, rdx
    r9 = t99;

    // 0x140cc8225: mov rcx, r9
    rcx = v5240;

    // 0x140cc8228: shr rcx, 0x3c
    rcx = t100;

    // 0x140cc822c: mov r10, r9
    r10 = v5240;

    // 0x140cc822f: shr r10, 0x20
    r10 = t101;

    // 0x140cc8233: shr r10, cl
    r10 = t102;

    // 0x140cc8240: xor rcx, rsi
    rcx = t103;

    // 0x140cc8243: xor r10, r9
    r10 = t104;

    // 0x140cc8246: imul r10, rdx
    r10 = t105;

    // 0x140cc824a: xor r10, rax
    r10 = t106;

    // 0x140cc8257: xor rdx, r10
    rdx = t107;

    // 0x140cc825a: or rdx, rcx
    rdx = t108;

    // 0x140cc8267: xor r8, rsi
    r8 = t109;

    // 0x140cc826a: imul r8, rsi
    r8 = t110;

    // 0x140cc826e: mov rcx, r8
    rcx = v5321;

    // 0x140cc8271: shr rcx, 0x3c
    rcx = t111;

    // 0x140cc8275: mov r9, r8
    r9 = v5321;

    // 0x140cc8278: shr r9, 0x20
    r9 = t112;

    // 0x140cc827c: shr r9, cl
    r9 = t113;

    // 0x140cc827f: xor r9, r8
    r9 = t114;

    // 0x140cc8282: imul r9, rsi
    r9 = t115;

    // 0x140cc8286: xor r9, rax
    r9 = t116;

    // 0x140cc8293: xor rax, r9
    rax = t117;

    // 0x140cc8296: or rax, rdx
    rax = t118;

    // 0x140cc829b: setne al
    rax = t119;

    // 0x140cc82a6: movzx eax, dil
    rax = t120;

    // 0x140cc82aa: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4164;

    // 0x140cc82b1: imul ecx, eax
    rcx = t121;

    // 0x140cc82b4: mov r8, rax
    r8 = v5411;

    // 0x140cc82be: mov rax, qword ptr [rbp - 0xa0]
    rax = v4015;

    // 0x140cc82c5: add eax, ecx
    rax = t122;

    // 0x140cc82c7: add eax, 0xffffa7c9
    rax = t123;

    // 0x140cc82d0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4000;

    // 0x140cc82db: mov rax, qword ptr [rbp - 0xb8]
    rax = v4070;

    // 0x140cc82e2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4131;

    // 0x140cc82e9: add ecx, eax
    rcx = t124;

    // 0x140cc82eb: add ecx, 0xf0004
    rcx = t125;

    // 0x140cc82fb: mov r15, qword ptr [rbp - 0x18]
    r15 = v2846;

    // 0x140cc8302: mov r11, qword ptr [rbp - 0x38]
    r11 = v2831;

    // 0x140cc8306: mov rax, r11
    rax = v5495;

    // 0x140cc8323: mov r12, qword ptr [rbp - 0x40]
    r12 = v3882;

    // 0x140cc8327: imul rsi, r12
    rsi = v5519;

    // 0x140cc832b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3705;

    // 0x140cc8337: imul ecx, r8d
    rcx = t126;

    // 0x140cc833b: add ecx, -2
    rcx = t127;

    // 0x140cc836c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2833;

    // 0x140cc8373: mov rcx, rdi
    rcx = v5602;

    // 0x140cc8376: mov rsi, r10
    rsi = v5499;

    // 0x140cc8399: mov r8, r11
    r8 = v5495;

    // 0x140cc83a2: mov r11, rsi
    r11 = v5653;

    // 0x140cc83c5: mov r8, qword ptr [rbp - 0x10]
    r8 = v3059;

    // 0x140cc83c9: shr r8d, 0x1f
    r8 = t128;

    // 0x140cc83d1: imul rsi, r8
    rsi = t129;

    // 0x140cc83d5: add rdx, rsi
    rdx = t130;

    // 0x140cc83d8: mov rsi, rdx
    rsi = v5724;

    // 0x140cc8405: mov r11, r15
    r11 = v5486;

    // 0x140cc8418: mov rcx, r12
    rcx = v5527;

    // 0x140cc841b: mov r12, r14
    r12 = v5585;

    // 0x140cc841e: imul r12, rcx
    r12 = v5792;

    // 0x140cc8425: mov r15, r10
    r15 = v5626;

    // 0x140cc8428: imul r15, rcx
    r15 = v5806;

    // 0x140cc8434: imul rax, rcx
    rax = v5782;

    // 0x140cc843b: mov r10, rax
    r10 = v5828;

    // 0x140cc843e: mov rax, r13
    rax = v5533;

    // 0x140cc8441: sub rax, rsi
    rax = v5838;

    // 0x140cc8444: mov rbx, rsi
    rbx = v5820;

    // 0x140cc8447: imul r9, rcx
    r9 = v5753;

    // 0x140cc8479: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3032;

    // 0x140cc8480: mov rsi, r13
    rsi = v5902;

    // 0x140cc8483: xor rsi, rax
    rsi = v5900;

    // 0x140cc848a: mov rcx, rsi
    rcx = v5913;

    // 0x140cc8491: mov rdx, rsi
    rdx = v5913;

    // 0x140cc84a8: mov rdi, r13
    rdi = v5902;

    // 0x140cc84ab: xor rdi, rsi
    rdi = v5949;

    // 0x140cc84b2: mov rcx, rdi
    rcx = v5960;

    // 0x140cc84b9: mov r11, rdi
    r11 = v5960;

    // 0x140cc84c0: shr r11, cl
    r11 = v5975;

    // 0x140cc84d8: mov rsi, r13
    rsi = v5902;

    // 0x140cc84db: xor rsi, rax
    rsi = v6004;

    // 0x140cc84e2: mov rcx, rsi
    rcx = v6015;

    // 0x140cc84e9: mov rdi, rsi
    rdi = v6015;

    // 0x140cc8514: mov rdi, r13
    rdi = v5902;

    // 0x140cc8517: xor rdi, rax
    rdi = v6071;

    // 0x140cc851e: mov rcx, rdi
    rcx = v6082;

    // 0x140cc8525: mov r8, rdi
    r8 = v6082;

    // 0x140cc8546: mov r14, qword ptr [rbp - 0x50]
    r14 = v3227;

    // 0x140cc8564: add rbx, rax
    rbx = v6170;

    // 0x140cc85ab: mov r8, r13
    r8 = v5902;

    // 0x140cc85ae: xor r8, rsi
    r8 = v6265;

    // 0x140cc85b5: mov rcx, r8
    rcx = v6276;

    // 0x140cc85bc: mov r9, r8
    r9 = v6276;

    // 0x140cc85e7: mov rbx, rcx
    rbx = v6337;

    // 0x140cc85fb: mov rsi, r13
    rsi = v5902;

    // 0x140cc85fe: xor rsi, rdx
    rsi = v6357;

    // 0x140cc8605: mov rcx, rsi
    rcx = v6368;

    // 0x140cc860c: mov rdi, rsi
    rdi = v6368;

    // 0x140cc8620: mov r9, r13
    r9 = v5902;

    // 0x140cc8623: xor r9, r8
    r9 = v6397;

    // 0x140cc862a: mov rcx, r9
    rcx = v6408;

    // 0x140cc8631: mov r10, r9
    r10 = v6408;

    // 0x140cc8659: mov r9, rcx
    r9 = v6468;

    // 0x140cc866d: mov rsi, r13
    rsi = v5902;

    // 0x140cc8670: xor rsi, rdx
    rsi = v6488;

    // 0x140cc8677: mov rcx, rsi
    rcx = v6499;

    // 0x140cc867e: mov r8, rsi
    r8 = v6499;

    // 0x140cc869f: mov rsi, rcx
    rsi = v6548;

    // 0x140cc86ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2846;

    // 0x140cc86bb: mov r12, qword ptr [rbp - 0x20]
    r12 = v2888;

    // 0x140cc86d0: mov r8, rbx
    r8 = v6609;

    // 0x140cc86d3: sub r8, rax
    r8 = v6611;

    // 0x140cc86da: mov rcx, r9
    rcx = v6475;

    // 0x140cc86ed: mov r9, r13
    r9 = v5902;

    // 0x140cc86f0: xor r9, rsi
    r9 = v6636;

    // 0x140cc86f7: mov rcx, r9
    rcx = v6647;

    // 0x140cc86fe: mov r10, r9
    r10 = v6647;

    // 0x140cc872e: mov r10, rcx
    r10 = v6728;

    // 0x140cc873b: mov r9, r13
    r9 = v5902;

    // 0x140cc873e: xor r9, rsi
    r9 = v6732;

    // 0x140cc8745: mov rcx, r9
    rcx = v6743;

    // 0x140cc874c: mov r15, r9
    r15 = v6743;

    // 0x140cc8771: add r8, rax
    r8 = v6568;

    // 0x140cc8774: mov rax, r15
    rax = v6803;

    // 0x140cc8777: sub rax, r8
    rax = v6829;

    // 0x140cc8787: mov rax, qword ptr [rbp - 0x10]
    rax = v5702;

    // 0x140cc878b: and al, r12b
    rax = t131;

    // 0x140cc8792: add r15, r8
    r15 = v6821;

    // 0x140cc87a6: sub rdi, r15
    rdi = v6883;

    // 0x140cc87be: mov r10, qword ptr [rbp - 0x78]
    r10 = v3233;

    // 0x140cc87c2: mov rdx, r10
    rdx = v6907;

    // 0x140cc87c5: xor rdx, rax
    rdx = v6905;

    // 0x140cc87cc: mov rcx, rdx
    rcx = v6918;

    // 0x140cc87d3: mov r9, rdx
    r9 = v6918;

    // 0x140cc87dd: sub rbx, r15
    rbx = v6609;

    // 0x140cc87e0: sub rbx, rdi
    rbx = v6947;

    // 0x140cc87f4: mov rdx, r10
    rdx = v6907;

    // 0x140cc87f7: xor rdx, rax
    rdx = v6974;

    // 0x140cc87fe: mov rcx, rdx
    rcx = v6985;

    // 0x140cc8805: mov rsi, rdx
    rsi = v6985;

    // 0x140cc8830: mov rsi, r10
    rsi = v6907;

    // 0x140cc8833: xor rsi, rdx
    rsi = v7041;

    // 0x140cc883a: mov rcx, rsi
    rcx = v7052;

    // 0x140cc8841: mov r8, rsi
    r8 = v7052;

    // 0x140cc8862: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2846;

    // 0x140cc8866: mov r11, r14
    r11 = v6138;

    // 0x140cc8887: mov rsi, r10
    rsi = v6907;

    // 0x140cc888a: xor rsi, rdx
    rsi = v7145;

    // 0x140cc8891: mov rcx, rsi
    rcx = v7156;

    // 0x140cc8898: mov r8, rsi
    r8 = v7156;

    // 0x140cc88d6: mov rdx, r10
    rdx = v6907;

    // 0x140cc88d9: xor rdx, rax
    rdx = v7233;

    // 0x140cc88e0: mov rcx, rdx
    rcx = v7244;

    // 0x140cc88e7: mov rsi, rdx
    rsi = v7244;

    // 0x140cc88ff: mov rcx, rsi
    rcx = v7284;

    // 0x140cc8902: sub rcx, r15
    rcx = v7302;

    // 0x140cc8905: sub rcx, rdi
    rcx = v7304;

    // 0x140cc8908: sub rcx, rbx
    rcx = v7312;

    // 0x140cc8922: mov r8, qword ptr [rbp - 0x148]
    r8 = v3623;

    // 0x140cc8929: xor r8, rdx
    r8 = v7338;

    // 0x140cc8930: mov rcx, r8
    rcx = v7349;

    // 0x140cc8937: mov rsi, r8
    rsi = v7349;

    // 0x140cc8941: mov r9, qword ptr [rbp - 0x40]
    r9 = v3882;

    // 0x140cc895e: sub rsi, r15
    rsi = v7398;

    // 0x140cc8961: sub rsi, rdi
    rsi = v7420;

    // 0x140cc8964: sub rsi, rbx
    rsi = v7428;

    // 0x140cc8967: sub rsi, rax
    rsi = v7436;

    // 0x140cc8977: add r15, qword ptr [rbp - 0x120]
    r15 = v2792;

    // 0x140cc897e: add r15, rdi
    r15 = v7462;

    // 0x140cc8981: add r15, rbx
    r15 = v7470;

    // 0x140cc8984: add r15, rax
    r15 = v7478;

    // 0x140cc898b: mov r11, r9
    r11 = v7380;

    // 0x140cc8992: add r15, rcx
    r15 = v7486;

    // 0x140cc899e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3006;

    // 0x140cc89a5: mov ecx, r8d
    rcx = t132;

    // 0x140cc89a8: and ecx, eax
    rcx = t133;

    // 0x140cc89aa: add ecx, ecx
    rcx = t134;

    // 0x140cc89ac: lea edi, [r8 + rax]
    rdi = t135;

    // 0x140cc89b5: and edi, edx
    rdi = t136;

    // 0x140cc89b7: neg ecx
    rcx = t137;

    // 0x140cc89b9: lea r9d, [r8 + rcx]
    r9 = t138;

    // 0x140cc89bd: add r9d, 0x34f220fe
    r9 = t139;

    // 0x140cc89c4: and r9d, edx
    r9 = t140;

    // 0x140cc89cd: mov rsi, r8
    rsi = v7532;

    // 0x140cc89d0: shr rsi, 0x1f
    rsi = t141;

    // 0x140cc89d4: mov rdx, r8
    rdx = v7532;

    // 0x140cc89d7: mov r14, r8
    r14 = v7532;

    // 0x140cc89da: shr rdx, 0x1e
    rdx = t142;

    // 0x140cc89de: and edx, 0x11f64654
    rdx = t143;

    // 0x140cc89e8: setb cl
    rcx = t144;

    // 0x140cc89f0: seta al
    rax = t145;

    // 0x140cc89f3: add esi, ecx
    rsi = t146;

    // 0x140cc89fa: lea r8d, [rsi + rdi]
    r8 = t147;

    // 0x140cc89fe: mov ebx, r8d
    rbx = t147;

    // 0x140cc8a01: sub r8d, edx
    r8 = t148;

    // 0x140cc8a04: sub r8d, eax
    r8 = t149;

    // 0x140cc8a07: mov r10d, r8d
    r10 = t149;

    // 0x140cc8a0a: shl r8, 0x1f
    r8 = t150;

    // 0x140cc8a0e: or r9, r8
    r9 = t151;

    // 0x140cc8a11: and ebx, r15d
    rbx = t152;

    // 0x140cc8a14: and r10d, r15d
    r10 = t153;

    // 0x140cc8a17: shr r14, 0x3e
    r14 = t154;

    // 0x140cc8a1d: setb dil
    rdi = t155;

    // 0x140cc8a27: sete sil
    rsi = t156;

    // 0x140cc8a2b: and cl, sil
    rcx = t157;

    // 0x140cc8a2e: or cl, dil
    rcx = t158;

    // 0x140cc8a34: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2993;

    // 0x140cc8a3f: mov r8, qword ptr [rbp - 0x128]
    r8 = v6140;

    // 0x140cc8a4a: seta bl
    rbx = t159;

    // 0x140cc8a4d: or edx, eax
    rdx = t160;

    // 0x140cc8a4f: sete dl
    rdx = t161;

    // 0x140cc8a52: add cl, r14b
    rcx = t162;

    // 0x140cc8a55: and al, dl
    rax = t163;

    // 0x140cc8a57: or al, bl
    rax = t164;

    // 0x140cc8a59: sub cl, al
    rcx = t165;

    // 0x140cc8a5b: add cl, 2
    rcx = t166;

    // 0x140cc8a5e: movzx eax, cl
    rax = t167;

    // 0x140cc8a61: shl rax, 0x3e
    rax = t168;

    // 0x140cc8a6f: and r9, r10
    r9 = t169;

    // 0x140cc8a72: or r9, rax
    r9 = t170;

    // 0x140cc8a75: mov rax, qword ptr [rbp - 0x28]
    rax = v6774;

    // 0x140cc8a79: or rax, qword ptr [rbp - 0x30]
    rax = v6591;

    // 0x140cc8a7d: mov rsi, rax
    rsi = v7870;

    // 0x140cc8a8e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2805;

    // 0x140cc8a95: imul rax, rdx
    rax = t171;

    // 0x140cc8a99: sub rdx, r9
    rdx = t172;

    // 0x140cc8a9c: mov rcx, rdx
    rcx = v7898;

    // 0x140cc8aa3: add r9, rcx
    r9 = v7861;

    // 0x140cc8aa6: sub rax, r9
    rax = t173;

    // 0x140cc8aa9: mov rsi, rax
    rsi = v7920;

    // 0x140cc8ab1: add rcx, rsi
    rcx = v7930;

    // 0x140cc8ab4: sub rdx, rcx
    rdx = v7898;

    // 0x140cc8ab7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6155;

    // 0x140cc8abe: mov r15, qword ptr [rcx + rdi]
    r15 = v7774;

    // 0x140cc8ac7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2846;

    // 0x140cc8ad1: mov rdi, r15
    rdi = v7952;

    // 0x140cc8ad4: shr rdi, cl
    rdi = t174;

    // 0x140cc8adb: sub rax, rcx
    rax = v7920;

    // 0x140cc8ade: add rcx, r9
    rcx = v7912;

    // 0x140cc8ae1: sub rdi, r9
    rdi = t175;

    // 0x140cc8ae4: sub rdi, rsi
    rdi = v8002;

    // 0x140cc8ae7: sub rdi, rdx
    rdi = v8010;

    // 0x140cc8aee: add rcx, rax
    rcx = v7994;

    // 0x140cc8af1: sub rdi, rax
    rdi = v8018;

    // 0x140cc8af8: add rdi, rcx
    rdi = v8030;

    // 0x140cc8b07: mov r10, r13
    r10 = v5902;

    // 0x140cc8b0a: mov rsi, r13
    rsi = v5902;

    // 0x140cc8b10: mov rax, r13
    rax = v5902;

    // 0x140cc8b21: mov rdi, r12
    rdi = v8098;

    // 0x140cc8b2f: add rdi, r11
    rdi = v8111;

    // 0x140cc8b39: mov r8, rdx
    r8 = v8123;

    // 0x140cc8b40: add r8, rdi
    r8 = v8115;

    // 0x140cc8bb9: mov rdx, rcx
    rdx = v8153;

    // 0x140cc8c36: mov rax, qword ptr [rbp - 0x140]
    rax = v6172;

    // 0x140cc8c3d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6191;

    // 0x140cc8c44: mov rax, qword ptr [rcx + rax]
    rax = v7774;

    // 0x140cc8c52: mov rax, qword ptr [rbp - 0x80]
    rax = v5881;

    // 0x140cc8c56: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6206;

    // 0x140cc8c7e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7119;

    // 0x140cc8c82: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6870;

    // 0x140cc8c86: or rcx, rsi
    rcx = v8630;

    // 0x140cc8c90: mov rax, qword ptr [rbp - 0x20]
    rax = v7870;

    // 0x140cc8c94: or rax, rcx
    rax = v8632;

    // 0x140cc8c97: mov r8, qword ptr [rbp - 0x48]
    r8 = v7226;

    // 0x140cc8c9b: or rax, r8
    rax = v8659;

    // 0x140cc8ca2: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2818;

    // 0x140cc8ca9: sub rdx, r14
    rdx = t176;

    // 0x140cc8cb0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3072;

    // 0x140cc8cb7: sub rcx, r14
    rcx = t177;

    // 0x140cc8cba: lea rax, [rdx + r14]
    rax = v8621;

    // 0x140cc8cbe: sub rcx, rdx
    rcx = v8695;

    // 0x140cc8cc1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7380;

    // 0x140cc8cc9: add rcx, rax
    rcx = v8703;

    // 0x140cc8cd3: mov rax, qword ptr [rbp - 0xe0]
    rax = v3447;

    // 0x140cc8cda: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2980;

    // 0x140cc8ce8: add rax, rcx
    rax = v8740;

    // 0x140cc8cf2: mov eax, r15d
    rax = t178;

    // 0x140cc8cf5: mov r12, qword ptr [rbp - 0x110]
    r12 = v3085;

    // 0x140cc8cfc: or eax, r12d
    rax = t179;

    // 0x140cc8cff: lea r11d, [r15 + r12]
    r11 = t180;

    // 0x140cc8d03: mov edi, r11d
    rdi = t180;

    // 0x140cc8d06: sub r11d, eax
    r11 = t181;

    // 0x140cc8d09: mov al, byte ptr [rbp - 1]
    rax = t182;

    // 0x140cc8d0c: or al, byte ptr [rbp - 0x58]
    rax = t182;

    // 0x140cc8d19: mov rax, qword ptr [rbp - 0x118]
    rax = v3019;

    // 0x140cc8d32: add r14, rax
    r14 = v8825;

    // 0x140cc8d35: mov eax, r12d
    rax = t183;

    // 0x140cc8d3d: and eax, ecx
    rax = t184;

    // 0x140cc8d3f: and edi, ecx
    rdi = t185;

    // 0x140cc8d41: and r11d, ecx
    r11 = t186;

    // 0x140cc8d44: mov r9, r12
    r9 = v8776;

    // 0x140cc8d47: shr r9, 0x1f
    r9 = t187;

    // 0x140cc8d4b: mov r10d, r9d
    r10 = t188;

    // 0x140cc8d4e: and r10d, ecx
    r10 = t189;

    // 0x140cc8d57: mov rdx, r15
    rdx = v7952;

    // 0x140cc8d5a: shr rdx, 0x1f
    rdx = t190;

    // 0x140cc8d5e: lea ebx, [rdx + r9]
    rbx = t191;

    // 0x140cc8d62: or r9d, edx
    r9 = t192;

    // 0x140cc8d69: seta cl
    rcx = t193;

    // 0x140cc8d71: seta al
    rax = t194;

    // 0x140cc8d74: add ebx, ecx
    rbx = t195;

    // 0x140cc8d76: mov esi, ebx
    rsi = t195;

    // 0x140cc8d78: and esi, r8d
    rsi = t196;

    // 0x140cc8d7b: sub ebx, r9d
    rbx = t197;

    // 0x140cc8d7e: sub ebx, eax
    rbx = t198;

    // 0x140cc8d80: and r8d, ebx
    r8 = t199;

    // 0x140cc8d83: shl rbx, 0x1f
    rbx = t200;

    // 0x140cc8d87: or r11, rbx
    r11 = t201;

    // 0x140cc8d8a: mov rdi, r12
    rdi = v8776;

    // 0x140cc8d8d: shr rdi, 0x3e
    rdi = t202;

    // 0x140cc8d91: shr r15, 0x3e
    r15 = t203;

    // 0x140cc8d95: mov ebx, r15d
    rbx = t204;

    // 0x140cc8d98: or bl, dil
    rbx = t205;

    // 0x140cc8d9e: seta r10b
    r10 = t206;

    // 0x140cc8da2: add edx, ecx
    rdx = t207;

    // 0x140cc8daa: sete dl
    rdx = t208;

    // 0x140cc8dad: and cl, dl
    rcx = t209;

    // 0x140cc8daf: or cl, r10b
    rcx = t210;

    // 0x140cc8db5: seta dl
    rdx = t211;

    // 0x140cc8db8: add r9d, eax
    r9 = t212;

    // 0x140cc8dbb: neg r9d
    r9 = t213;

    // 0x140cc8dc5: sete sil
    rsi = t214;

    // 0x140cc8dc9: add r15b, dil
    r15 = t215;

    // 0x140cc8dcc: add r15b, cl
    r15 = t216;

    // 0x140cc8dcf: and al, sil
    rax = t217;

    // 0x140cc8dd2: or al, dl
    rax = t218;

    // 0x140cc8dd4: add al, bl
    rax = t219;

    // 0x140cc8dd6: sub r15b, al
    r15 = t220;

    // 0x140cc8de7: sub r9, qword ptr [rbp - 0x118]
    r9 = t221;

    // 0x140cc8df8: and r11, rdi
    r11 = t222;

    // 0x140cc8dfb: add r9, r11
    r9 = t223;

    // 0x140cc8dfe: movzx eax, r15b
    rax = t224;

    // 0x140cc8e02: shl rax, 0x3e
    rax = t225;

    // 0x140cc8e06: add r9, rax
    r9 = t226;

    // 0x140cc8e09: mov r13, qword ptr [rbp - 0x40]
    r13 = v7380;

    // 0x140cc8e11: add r9, r14
    r9 = v8837;

    // 0x140cc8e1e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2993;

    // 0x140cc8e25: lea rcx, [rsi + rax]
    rcx = t227;

    // 0x140cc8e33: and rdx, rcx
    rdx = t228;

    // 0x140cc8e36: shr rsi, 0x29
    rsi = t229;

    // 0x140cc8e3d: adc esi, -1
    rsi = t230;

    // 0x140cc8e40: shl rsi, 0x29
    rsi = t231;

    // 0x140cc8e44: or rsi, rdx
    rsi = t232;

    // 0x140cc8e51: mov rcx, rsi
    rcx = v9270;

    // 0x140cc8e54: imul rcx, rax
    rcx = t233;

    // 0x140cc8e58: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3032;

    // 0x140cc8e5f: sub rcx, r8
    rcx = v9281;

    // 0x140cc8e6b: sub rsi, r11
    rsi = v9270;

    // 0x140cc8e73: add r11, rsi
    r11 = v9309;

    // 0x140cc8e76: add rsi, rcx
    rsi = v9295;

    // 0x140cc8e79: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3397;

    // 0x140cc8e84: mov rcx, rsi
    rcx = v9321;

    // 0x140cc8e8a: mov rax, rcx
    rax = v9337;

    // 0x140cc8e8d: sub rcx, r8
    rcx = v9337;

    // 0x140cc8e9e: sub r8, rsi
    r8 = v9357;

    // 0x140cc8eaf: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4930;

    // 0x140cc8eb6: shl r10, 0x1f
    r10 = t234;

    // 0x140cc8eba: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4136;

    // 0x140cc8ec1: or rsi, r10
    rsi = t235;

    // 0x140cc8ec4: and rsi, rdi
    rsi = t236;

    // 0x140cc8ec7: mov rdi, rsi
    rdi = v9396;

    // 0x140cc8ed4: add rsi, rdi
    rsi = t237;

    // 0x140cc8ed7: movzx edi, byte ptr [rbp - 0x60]
    rdi = t238;

    // 0x140cc8edb: shl rdi, 0x3e
    rdi = t239;

    // 0x140cc8edf: sub rdi, rdx
    rdi = t240;

    // 0x140cc8ee2: add rsi, rdi
    rsi = t241;

    // 0x140cc8ee5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5411;

    // 0x140cc8eec: imul rdi, rsi
    rdi = t242;

    // 0x140cc8ef0: mov rsi, rbx
    rsi = v9331;

    // 0x140cc8ef3: add rsi, rcx
    rsi = v9447;

    // 0x140cc8ef6: add rdx, rcx
    rdx = v9371;

    // 0x140cc8ef9: mov r12, qword ptr [rbp - 0x10]
    r12 = v6870;

    // 0x140cc8f01: add r11, rax
    r11 = v9467;

    // 0x140cc8f04: sub rsi, rax
    rsi = v9449;

    // 0x140cc8f07: mov rcx, r8
    rcx = v9361;

    // 0x140cc8f0a: sub rcx, rax
    rcx = v9487;

    // 0x140cc8f0d: sub rdx, rax
    rdx = v9457;

    // 0x140cc8f10: mov r15, qword ptr [rbp - 0x38]
    r15 = v7119;

    // 0x140cc8f18: add r11, rsi
    r11 = v9507;

    // 0x140cc8f1b: sub rcx, rsi
    rcx = v9489;

    // 0x140cc8f1e: sub rdx, rsi
    rdx = v9497;

    // 0x140cc8f21: mov r8, qword ptr [rbp - 0x48]
    r8 = v7226;

    // 0x140cc8f29: add r11, rcx
    r11 = v9537;

    // 0x140cc8f2c: sub rdx, rcx
    rdx = v9527;

    // 0x140cc8f3c: add rcx, rdi
    rcx = t243;

    // 0x140cc8f3f: mov r10, r13
    r10 = v9210;

    // 0x140cc8f46: add rcx, r11
    rcx = v9541;

    // 0x140cc8f49: mov rax, qword ptr [rbp - 0x88]
    rax = v6710;

    // 0x140cc8f57: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3045;

    // 0x140cc8f5e: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8550;

    // 0x140cc8f65: sub rsi, r11
    rsi = t244;

    // 0x140cc8f81: mov rax, qword ptr [rbp - 0x50]
    rax = v7511;

    // 0x140cc8f91: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2673;

    // 0x140cc8f9b: mov rax, qword ptr [rbp - 0xd8]
    rax = v8050;

    // 0x140cc8fa6: mov rax, qword ptr [rbp - 0xf0]
    rax = v8719;

    // 0x140cc8fb1: mov rax, qword ptr [rbp - 0xe0]
    rax = v8754;

    // 0x140cc8fca: mov rax, rdi
    rax = v9645;

    // 0x140cc8fd7: or rcx, qword ptr [rbp - 0xc8]
    rcx = v9737;

    // 0x140cc8fde: or rcx, r8
    rcx = v9739;

    // 0x140cc8fe1: mov r13, r8
    r13 = v9535;

    // 0x140cc8fe4: or rcx, r10
    rcx = v9746;

    // 0x140cc8fe7: imul rcx, rsi
    rcx = v9602;

    // 0x140cc8feb: add rcx, r11
    rcx = t245;

    // 0x140cc8ff5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3156;

    // 0x140cc8ffc: mov r8, qword ptr [rbp - 0x110]
    r8 = v3085;

    // 0x140cc9003: add r8, rsi
    r8 = t246;

    // 0x140cc9006: mov rcx, r10
    rcx = v9575;

    // 0x140cc9009: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8661;

    // 0x140cc900d: or rcx, rdi
    rcx = v9799;

    // 0x140cc9025: add rcx, rdx
    rcx = v9814;

    // 0x140cc9037: mov rcx, rsi
    rcx = v9785;

    // 0x140cc903a: add rcx, r11
    rcx = t247;

    // 0x140cc903d: sub rcx, rdi
    rcx = v9847;

    // 0x140cc9040: add rdi, rdx
    rdi = v9814;

    // 0x140cc9047: add rdi, rcx
    rdi = v9863;

    // 0x140cc905b: mov rsi, rcx
    rsi = v9894;

    // 0x140cc905e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6221;

    // 0x140cc9068: mov r8, qword ptr [rbp - 0x30]
    r8 = v6591;

    // 0x140cc9070: add rsi, rdx
    rsi = v9898;

    // 0x140cc9073: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6803;

    // 0x140cc908a: mov r11, qword ptr [rbp - 0x28]
    r11 = v6774;

    // 0x140cc9092: add rdx, rsi
    rdx = v9914;

    // 0x140cc90a9: sub rcx, rsi
    rcx = v9970;

    // 0x140cc90b0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7284;

    // 0x140cc90b7: sub rdi, rsi
    rdi = v9992;

    // 0x140cc90ba: sub rdi, rcx
    rdi = v10000;

    // 0x140cc90bd: mov r9, rdi
    r9 = v10008;

    // 0x140cc90d4: add rdx, rsi
    rdx = v10028;

    // 0x140cc90d7: add rdx, rcx
    rdx = v10036;

    // 0x140cc90eb: add rcx, rdi
    rcx = v10054;

    // 0x140cc90f5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6337;

    // 0x140cc90fc: mov rcx, r9
    rcx = v10085;

    // 0x140cc910d: lea rdx, [r9 + r14]
    rdx = v9628;

    // 0x140cc9115: sub r9, rdx
    r9 = v10091;

    // 0x140cc9122: add rdi, r9
    rdi = v10109;

    // 0x140cc9133: sub r9, rdi
    r9 = v10101;

    // 0x140cc9136: lea r8, [r9 + rsi]
    r8 = v10123;

    // 0x140cc913e: sub r9, r8
    r9 = v10125;

    // 0x140cc9141: add r14, r9
    r14 = v9628;

    // 0x140cc914c: sub r9, r14
    r9 = v10139;

    // 0x140cc914f: add rsi, r9
    rsi = v10123;

    // 0x140cc9156: sub r9, rsi
    r9 = v10163;

    // 0x140cc9159: mov r11, r9
    r11 = v10183;

    // 0x140cc9166: add r9, r11
    r9 = v10193;

    // 0x140cc916d: add rcx, qword ptr [rbp - 0x100]
    rcx = v2833;

    // 0x140cc9174: add rcx, rdx
    rcx = v10207;

    // 0x140cc9177: add rcx, rdi
    rcx = v10215;

    // 0x140cc917a: add rcx, r8
    rcx = v10223;

    // 0x140cc917d: add rcx, r14
    rcx = v10231;

    // 0x140cc9180: add rcx, rsi
    rcx = v10239;

    // 0x140cc9183: add rcx, r9
    rcx = v10247;

    // 0x140cc9197: mov r12, rax
    r12 = v9719;

    // 0x140cc91a1: pop rbp
    rbp = v2057;

    // 0x1403d2a4e: mov rsp, r12
    rsp = v10281;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9658;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9671;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9684;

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
    r9 = v9216;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9581;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9766;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9822;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9875;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v10365;

    // 0x14001603c: mov rax, rcx
    rax = v10309;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v10309;

    // 0x140016056: imul r10, r9
    r10 = t248;

    // 0x14001605a: mov rbx, r10
    rbx = v10453;

    // 0x14001605d: shr rbx, 0x20
    rbx = t249;

    // 0x140016061: mov rcx, r10
    rcx = v10453;

    // 0x140016064: shr rcx, 0x3c
    rcx = t250;

    // 0x140016068: shr rbx, cl
    rbx = t251;

    // 0x14001606b: xor rbx, r10
    rbx = t252;

    // 0x14001606e: imul rbx, r9
    rbx = t253;

    // 0x140016072: xor rbx, rax
    rbx = t254;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t255;

    // 0x140016099: xor rdi, rax
    rdi = t256;

    // 0x14001609c: xor rdi, rcx
    rdi = t257;

    // 0x14001609f: imul rbx, rdx
    rbx = t258;

    // 0x1400160aa: sub rax, rbx
    rax = t259;

    // 0x1400160ad: mov rcx, rdi
    rcx = v10528;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x1404827b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019f2a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019f2b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cc7ae6: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cc7af5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x1e;
    *(uint8_t*)0x7fff001fed16 = 0x19;
    *(uint8_t*)0x7fff001fed15 = 0x83;
    *(uint8_t*)0x7fff001fed14 = 0x31;
    *(uint8_t*)0x7fff001fed13 = 0x1e;
    *(uint8_t*)0x7fff001fed12 = 0xcf;
    *(uint8_t*)0x7fff001fed11 = 0xd3;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140cc7b01: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t344;
    *(uint8_t*)0x7fff001fed5e = t345;
    *(uint8_t*)0x7fff001fed5d = t346;
    *(uint8_t*)0x7fff001fed5c = t347;
    *(uint8_t*)0x7fff001fed5b = t348;
    *(uint8_t*)0x7fff001fed5a = t349;
    *(uint8_t*)0x7fff001fed59 = t350;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x140cc7b0d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t351;
    *(uint8_t*)0x7fff001fecd6 = t352;
    *(uint8_t*)0x7fff001fecd5 = t353;
    *(uint8_t*)0x7fff001fecd4 = t354;
    *(uint8_t*)0x7fff001fecd3 = t355;
    *(uint8_t*)0x7fff001fecd2 = t356;
    *(uint8_t*)0x7fff001fecd1 = t357;
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x140cc7b24: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2833;

    // 0x140cc7b4a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa44378902096a9b;

    // 0x140cc7b4d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140cc7b5d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa44378902096a9c;

    // 0x140cc7b67: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2888;

    // 0x140cc7bb1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v2980;

    // 0x140cc7bbd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t358;
    *(uint8_t*)0x7fff001fed4e = t359;
    *(uint8_t*)0x7fff001fed4d = t360;
    *(uint8_t*)0x7fff001fed4c = t361;
    *(uint8_t*)0x7fff001fed4b = t362;
    *(uint8_t*)0x7fff001fed4a = t363;
    *(uint8_t*)0x7fff001fed49 = t364;
    *(uint64_t*)0x7fff001fed48 = v2993;

    // 0x140cc7bcc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t365;
    *(uint8_t*)0x7fff001fed6e = t366;
    *(uint8_t*)0x7fff001fed6d = t367;
    *(uint8_t*)0x7fff001fed6c = t368;
    *(uint8_t*)0x7fff001fed6b = t369;
    *(uint8_t*)0x7fff001fed6a = t370;
    *(uint8_t*)0x7fff001fed69 = t371;
    *(uint64_t*)0x7fff001fed68 = v3006;

    // 0x140cc7bdb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t372;
    *(uint8_t*)0x7fff001fed1e = t373;
    *(uint8_t*)0x7fff001fed1d = t374;
    *(uint8_t*)0x7fff001fed1c = t375;
    *(uint8_t*)0x7fff001fed1b = t376;
    *(uint8_t*)0x7fff001fed1a = t377;
    *(uint8_t*)0x7fff001fed19 = t378;
    *(uint64_t*)0x7fff001fed18 = v3019;

    // 0x140cc7bea: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3032;

    // 0x140cc7bf9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t379;
    *(uint8_t*)0x7fff001fecc6 = t380;
    *(uint8_t*)0x7fff001fecc5 = t381;
    *(uint8_t*)0x7fff001fecc4 = t382;
    *(uint8_t*)0x7fff001fecc3 = t383;
    *(uint8_t*)0x7fff001fecc2 = t384;
    *(uint8_t*)0x7fff001fecc1 = t385;
    *(uint64_t*)0x7fff001fecc0 = v3045;

    // 0x140cc7c00: mov ecx, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t386;

    // 0x140cc7c08: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v3059;

    // 0x140cc7c14: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t391;
    *(uint8_t*)0x7fff001fed46 = t392;
    *(uint8_t*)0x7fff001fed45 = t393;
    *(uint8_t*)0x7fff001fed44 = t394;
    *(uint8_t*)0x7fff001fed43 = t395;
    *(uint8_t*)0x7fff001fed42 = t396;
    *(uint8_t*)0x7fff001fed41 = t397;
    *(uint64_t*)0x7fff001fed40 = v3072;

    // 0x140cc7c23: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v3085;

    // 0x140cc7c3c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v2972;

    // 0x140cc7c53: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x140cc7c57: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xe5;
    *(uint8_t*)0x7fff001fecb6 = 0xb1;
    *(uint8_t*)0x7fff001fecb5 = 0x6c;
    *(uint8_t*)0x7fff001fecb4 = 0xe5;
    *(uint8_t*)0x7fff001fecb3 = 0x8d;
    *(uint8_t*)0x7fff001fecb2 = 0x9a;
    *(uint8_t*)0x7fff001fecb1 = 0xc3;
    *(uint64_t*)0x7fff001fecb0 = v3122;

    // 0x140cc7c6b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x80;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xe0;
    *(uint8_t*)0x7fff001fecb9 = 0xf;
    *(uint64_t*)0x7fff001fecb8 = v3156;

    // 0x140cc7c75: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t405;
    *(uint8_t*)0x7fff001fecae = t406;
    *(uint8_t*)0x7fff001fecad = t407;
    *(uint8_t*)0x7fff001fecac = t408;
    *(uint8_t*)0x7fff001fecab = t409;
    *(uint8_t*)0x7fff001fecaa = t410;
    *(uint8_t*)0x7fff001feca9 = t411;
    *(uint64_t*)0x7fff001feca8 = v3175;

    // 0x140cc7c86: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdf1be8d6996ef98d;

    // 0x140cc7c89: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140cc7c99: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdf1be8d6996ef98e;

    // 0x140cc7cbe: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140cc7cd1: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3266;

    // 0x140cc7cdd: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140cc7ce0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x140cc7cfa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3345;

    // 0x140cc7cfe: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc7d1a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3397;

    // 0x140cc7d31: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x140cc7d48: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3447;

    // 0x140cc7d5f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3227;

    // 0x140cc7e07: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3590;

    // 0x140cc7e2b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xfe;
    *(uint64_t*)0x7fff001fedd8 = v3705;

    // 0x140cc7e78: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc7e8b: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3623;

    // 0x140cc7eb0: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3882;

    // 0x140cc7f0f: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4000;

    // 0x140cc7f1d: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4015;

    // 0x140cc7f2b: mov eax, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x140cc7f33: and eax, edx
    *(bytes<0>*)<sym> = t413;

    // 0x140cc7f35: mov esi, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x140cc7f38: neg esi
    *(bytes<0>*)<sym> = t414;

    // 0x140cc7f3a: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint32_t*)0x7fff001feda8 = v4051;

    // 0x140cc7f43: sub esi, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x140cc7f46: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v4070;

    // 0x140cc7f4f: and edi, edx
    *(bytes<0>*)<sym> = t426;

    // 0x140cc7f51: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = t427;
    *(uint8_t*)0x7fff001fedb2 = t428;
    *(uint8_t*)0x7fff001fedb1 = t429;
    *(uint32_t*)0x7fff001fedb0 = v4091;

    // 0x140cc7f58: mov dword ptr [rbp - 0xc0], edi
    *(uint32_t*)0x7fff001fed70 = 0x2;

    // 0x140cc7f5e: add esi, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x140cc7f65: and ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x140cc7f67: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t432;
    *(uint8_t*)0x7fff001fed2e = t433;
    *(uint8_t*)0x7fff001fed2d = t434;
    *(uint8_t*)0x7fff001fed2c = t435;
    *(uint8_t*)0x7fff001fed2b = t436;
    *(uint8_t*)0x7fff001fed2a = t437;
    *(uint8_t*)0x7fff001fed29 = t438;
    *(uint64_t*)0x7fff001fed28 = v4136;

    // 0x140cc7f6e: sub esi, r11d
    *(bytes<0>*)<sym> = t439;

    // 0x140cc7f71: add esi, 0x5837
    *(bytes<0>*)<sym> = t440;

    // 0x140cc7f77: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t441;
    *(uint8_t*)0x7fff001fed9e = t442;
    *(uint8_t*)0x7fff001fed9d = t443;
    *(uint8_t*)0x7fff001fed9c = t444;
    *(uint8_t*)0x7fff001fed9b = t445;
    *(uint8_t*)0x7fff001fed9a = t446;
    *(uint8_t*)0x7fff001fed99 = t447;
    *(uint64_t*)0x7fff001fed98 = v4164;

    // 0x140cc7f85: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t448;
    *(uint8_t*)0x7fff001fedc6 = t449;
    *(uint8_t*)0x7fff001fedc5 = t450;
    *(uint8_t*)0x7fff001fedc4 = t451;
    *(uint8_t*)0x7fff001fedc3 = t452;
    *(uint8_t*)0x7fff001fedc2 = t453;
    *(uint8_t*)0x7fff001fedc1 = t454;
    *(uint64_t*)0x7fff001fedc0 = v4185;

    // 0x140cc7f90: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4205;

    // 0x140cc7f9b: mov ecx, r14d
    *(bytes<0>*)<sym> = t455;

    // 0x140cc7f9e: and ecx, edx
    *(bytes<0>*)<sym> = t456;

    // 0x140cc7fa0: mov ebx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x140cc7fa3: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3233;

    // 0x140cc7fb1: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc7fc3: and r11d, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x140cc7fc8: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc7fdd: lea r13d, [r8 + r14]
    *(bytes<0>*)<sym> = t455;

    // 0x140cc7fe4: and r10d, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x140cc7fe7: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc7fed: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc7ffe: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc8017: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x140cc8029: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4131;

    // 0x140cc8034: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7ffffffe;

    // 0x140cc8044: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x140cc8055: sub ebx, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x140cc8061: and r8d, r9d
    *(bytes<0>*)<sym> = t460;

    // 0x140cc8066: cmp r11d, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x140cc806c: mov r11d, eax
    *(bytes<0>*)<sym> = t462;

    // 0x140cc806f: sub r11d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x140cc8072: add r13d, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x140cc8078: and edi, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x140cc807b: cmp r10d, edi
    *(bytes<0>*)<sym> = t466;

    // 0x140cc8082: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t467;

    // 0x140cc80ad: add ebx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x140cc80b4: and ebx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x140cc80b8: cmp ebx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x140cc80bd: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t471;

    // 0x140cc80c1: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t472;

    // 0x140cc80d8: cmp dword ptr [rbp - 0xd0], edx
    *(bytes<0>*)<sym> = t473;

    // 0x140cc80e3: test dword ptr [rbp - 0x88], 0x7fffffff
    *(bytes<0>*)<sym> = t474;

    // 0x140cc80f1: add r14d, edi
    *(bytes<0>*)<sym> = t475;

    // 0x140cc80f4: mov edx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140cc80f6: sub edx, r14d
    *(bytes<0>*)<sym> = t477;

    // 0x140cc80f9: neg r14d
    *(bytes<0>*)<sym> = t478;

    // 0x140cc810c: and ebx, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x140cc810f: cmp dword ptr [rbp - 0x48], ebx
    *(bytes<0>*)<sym> = t480;

    // 0x140cc8115: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t479;

    // 0x140cc8122: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t481;

    // 0x140cc813d: cmp ebx, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t482;

    // 0x140cc8146: add r9d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x140cc814c: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t484;
    *(uint8_t*)0x7fff001fed66 = t485;
    *(uint8_t*)0x7fff001fed65 = t486;
    *(uint8_t*)0x7fff001fed64 = t487;
    *(uint8_t*)0x7fff001fed63 = t488;
    *(uint8_t*)0x7fff001fed62 = t489;
    *(uint8_t*)0x7fff001fed61 = t490;
    *(uint64_t*)0x7fff001fed60 = v4930;

    // 0x140cc8156: and ebx, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x140cc8159: cmp r12d, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x140cc815f: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t491;

    // 0x140cc8183: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5026;

    // 0x140cc8187: mov edi, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x140cc8191: mov ebx, edi
    *(bytes<0>*)<sym> = t494;

    // 0x140cc819e: movzx eax, sil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x140cc82a6: movzx eax, dil
    *(bytes<0>*)<sym> = t497;

    // 0x140cc82b1: imul ecx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x140cc82b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t499;
    *(uint8_t*)0x7fff001fed76 = t500;
    *(uint8_t*)0x7fff001fed75 = t501;
    *(uint8_t*)0x7fff001fed74 = t502;
    *(uint8_t*)0x7fff001fed73 = t503;
    *(uint8_t*)0x7fff001fed72 = t504;
    *(uint8_t*)0x7fff001fed71 = t505;
    *(uint64_t*)0x7fff001fed70 = v5411;

    // 0x140cc82c5: add eax, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x140cc82c7: add eax, 0xffffa7c9
    *(bytes<0>*)<sym> = t507;

    // 0x140cc82d7: mov word ptr [rcx + rbx], ax
    *(uint8_t*)0x7fff001fedc9 = t508;
    *(uint16_t*)0x7fff001fedc8 = t509;

    // 0x140cc82e9: add ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x140cc82eb: add ecx, 0xf0004
    *(bytes<0>*)<sym> = t511;

    // 0x140cc8337: imul ecx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x140cc833b: add ecx, -2
    *(bytes<0>*)<sym> = t513;

    // 0x140cc833e: mov word ptr [rsi + rbx], cx
    *(uint8_t*)0x7fff001fedc9 = t514;
    *(uint16_t*)0x7fff001fedc8 = t515;

    // 0x140cc83c9: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t516;

    // 0x140cc83cd: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t517;
    *(uint8_t*)0x7fff001fee26 = t518;
    *(uint8_t*)0x7fff001fee25 = t519;
    *(uint8_t*)0x7fff001fee24 = t520;
    *(uint8_t*)0x7fff001fee23 = t521;
    *(uint8_t*)0x7fff001fee22 = t522;
    *(uint8_t*)0x7fff001fee21 = t523;
    *(uint64_t*)0x7fff001fee20 = v5702;

    // 0x140cc846b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xd8;
    *(uint8_t*)0x7fff001fedb6 = 0x11;
    *(uint8_t*)0x7fff001fedb5 = 0x12;
    *(uint8_t*)0x7fff001fedb4 = 0xda;
    *(uint8_t*)0x7fff001fedb3 = 0xcf;
    *(uint8_t*)0x7fff001fedb2 = 0x65;
    *(uint8_t*)0x7fff001fedb1 = 0xa4;
    *(uint64_t*)0x7fff001fedb0 = v5881;

    // 0x140cc854e: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6140;

    // 0x140cc8559: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6155;

    // 0x140cc8567: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xed;
    *(uint64_t*)0x7fff001fecf0 = v6172;

    // 0x140cc8572: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6191;

    // 0x140cc857d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6206;

    // 0x140cc8584: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xd1;
    *(uint8_t*)0x7fff001fed7e = 0x59;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0x8d;
    *(uint8_t*)0x7fff001fed7a = 0xda;
    *(uint8_t*)0x7fff001fed79 = 0xac;
    *(uint64_t*)0x7fff001fed78 = v6221;

    // 0x140cc85da: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbd3c8d09d2134f14;

    // 0x140cc85ea: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6337;

    // 0x140cc865c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x25;
    *(uint8_t*)0x7fff001fed9e = 0xe2;
    *(uint8_t*)0x7fff001fed9d = 0x63;
    *(uint8_t*)0x7fff001fed9c = 0x8;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0xf9;
    *(uint8_t*)0x7fff001fed99 = 0xdc;
    *(uint64_t*)0x7fff001fed98 = v6468;

    // 0x140cc86a2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x3d;
    *(uint8_t*)0x7fff001feda6 = 0x4b;
    *(uint8_t*)0x7fff001feda5 = 0x3;
    *(uint8_t*)0x7fff001feda4 = 0xf7;
    *(uint8_t*)0x7fff001feda3 = 0xe5;
    *(uint8_t*)0x7fff001feda2 = 0x56;
    *(uint8_t*)0x7fff001feda1 = 0xde;
    *(uint64_t*)0x7fff001feda0 = v6548;

    // 0x140cc86c2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6591;

    // 0x140cc8724: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x8a;
    *(uint8_t*)0x7fff001fedae = 0x6;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0x94;
    *(uint8_t*)0x7fff001fedab = 0x54;
    *(uint8_t*)0x7fff001fedaa = 0xc7;
    *(uint8_t*)0x7fff001feda9 = 0x79;
    *(uint64_t*)0x7fff001feda8 = v6710;

    // 0x140cc875c: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6774;

    // 0x140cc876a: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x9a;
    *(uint8_t*)0x7fff001fed96 = 0x14;
    *(uint8_t*)0x7fff001fed95 = 0x28;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0xb7;
    *(uint8_t*)0x7fff001fed92 = 0x49;
    *(uint8_t*)0x7fff001fed91 = 0x45;
    *(uint64_t*)0x7fff001fed90 = v6803;

    // 0x140cc8798: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6870;

    // 0x140cc886f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7119;

    // 0x140cc88b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2b5df78f7dd34848;

    // 0x140cc88fb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xf8;
    *(uint8_t*)0x7fff001fedbe = 0xb5;
    *(uint8_t*)0x7fff001fedbd = 0x4e;
    *(uint8_t*)0x7fff001fedbc = 0x7e;
    *(uint8_t*)0x7fff001fedbb = 0x61;
    *(uint8_t*)0x7fff001fedba = 0x8f;
    *(uint8_t*)0x7fff001fedb9 = 0xaf;
    *(uint64_t*)0x7fff001fedb8 = v7284;

    // 0x140cc895a: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7226;

    // 0x140cc898e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7380;

    // 0x140cc8995: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x1e;
    *(uint8_t*)0x7fff001fede6 = 0x19;
    *(uint8_t*)0x7fff001fede5 = 0x83;
    *(uint8_t*)0x7fff001fede4 = 0x31;
    *(uint8_t*)0x7fff001fede3 = 0x1e;
    *(uint8_t*)0x7fff001fede2 = 0xcf;
    *(uint8_t*)0x7fff001fede1 = 0xd3;
    *(uint64_t*)0x7fff001fede0 = v7511;

    // 0x140cc89a5: mov ecx, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x140cc89a8: and ecx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x140cc89aa: add ecx, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x140cc89ac: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t527;

    // 0x140cc89b5: and edi, edx
    *(bytes<0>*)<sym> = t528;

    // 0x140cc89b7: neg ecx
    *(bytes<0>*)<sym> = t529;

    // 0x140cc89b9: lea r9d, [r8 + rcx]
    *(bytes<0>*)<sym> = t530;

    // 0x140cc89bd: add r9d, 0x34f220fe
    *(bytes<0>*)<sym> = t531;

    // 0x140cc89c4: and r9d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x140cc89de: and edx, 0x11f64654
    *(bytes<0>*)<sym> = t533;

    // 0x140cc89e6: cmp edi, eax
    *(bytes<0>*)<sym> = t534;

    // 0x140cc89ed: cmp r9d, edi
    *(bytes<0>*)<sym> = t535;

    // 0x140cc89f3: add esi, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x140cc89fa: lea r8d, [rsi + rdi]
    *(bytes<0>*)<sym> = t537;

    // 0x140cc8a01: sub r8d, edx
    *(bytes<0>*)<sym> = t538;

    // 0x140cc8a04: sub r8d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x140cc8a11: and ebx, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x140cc8a14: and r10d, r15d
    *(bytes<0>*)<sym> = t541;

    // 0x140cc8a1b: cmp ebx, edi
    *(bytes<0>*)<sym> = t542;

    // 0x140cc8a21: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t543;

    // 0x140cc8a31: cmp r10d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x140cc8a46: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001fedcf = t545;
    *(uint8_t*)0x7fff001fedce = t546;
    *(uint8_t*)0x7fff001fedcd = t547;
    *(uint8_t*)0x7fff001fedcc = t548;
    *(uint8_t*)0x7fff001fedcb = t549;
    *(uint8_t*)0x7fff001fedca = t550;
    *(uint8_t*)0x7fff001fedc9 = t551;
    *(uint64_t*)0x7fff001fedc8 = v7774;

    // 0x140cc8a4d: or edx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x140cc8a5e: movzx eax, cl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x140cc8a80: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7870;

    // 0x140cc8afb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t555;
    *(uint8_t*)0x7fff001fed5e = t556;
    *(uint8_t*)0x7fff001fed5d = t557;
    *(uint8_t*)0x7fff001fed5c = t558;
    *(uint8_t*)0x7fff001fed5b = t559;
    *(uint8_t*)0x7fff001fed5a = t560;
    *(uint8_t*)0x7fff001fed59 = t561;
    *(uint64_t*)0x7fff001fed58 = v8050;

    // 0x140cc8b8a: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc8bc3: cmp r11, rdi
    *(bytes<0>*)<sym> = v8111;

    // 0x140cc8bca: cmp rcx, rdi
    *(bytes<0>*)<sym> = v8153;

    // 0x140cc8bef: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x72efe44c;

    // 0x140cc8c18: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc8c22: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc8c34: cmp esi, eax
    *(bytes<0>*)<sym> = 0x62c2896b;

    // 0x140cc8c48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t562;
    *(uint8_t*)0x7fff001fed86 = t563;
    *(uint8_t*)0x7fff001fed85 = t564;
    *(uint8_t*)0x7fff001fed84 = t565;
    *(uint8_t*)0x7fff001fed83 = t566;
    *(uint8_t*)0x7fff001fed82 = t567;
    *(uint8_t*)0x7fff001fed81 = t568;
    *(uint64_t*)0x7fff001fed80 = v8550;

    // 0x140cc8c5e: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fedcf = 0xd8;
    *(uint8_t*)0x7fff001fedce = 0x11;
    *(uint8_t*)0x7fff001fedcd = 0x12;
    *(uint8_t*)0x7fff001fedcc = 0xda;
    *(uint8_t*)0x7fff001fedcb = 0xcf;
    *(uint8_t*)0x7fff001fedca = 0x65;
    *(uint8_t*)0x7fff001fedc9 = 0xa4;
    *(uint64_t*)0x7fff001fedc8 = v8571;

    // 0x140cc8c89: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8632;

    // 0x140cc8c9e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8661;

    // 0x140cc8ccc: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x71;
    *(uint8_t*)0x7fff001fed46 = 0x61;
    *(uint8_t*)0x7fff001fed45 = 0x44;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0xf2;
    *(uint8_t*)0x7fff001fed42 = 0xef;
    *(uint8_t*)0x7fff001fed41 = 0xe4;
    *(uint64_t*)0x7fff001fed40 = v8719;

    // 0x140cc8ceb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v8754;

    // 0x140cc8cf2: mov eax, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x140cc8cfc: or eax, r12d
    *(bytes<0>*)<sym> = t570;

    // 0x140cc8cff: lea r11d, [r15 + r12]
    *(bytes<0>*)<sym> = t571;

    // 0x140cc8d06: sub r11d, eax
    *(bytes<0>*)<sym> = t572;

    // 0x140cc8d35: mov eax, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x140cc8d3d: and eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x140cc8d3f: and edi, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x140cc8d41: and r11d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140cc8d4b: mov r10d, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x140cc8d4e: and r10d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x140cc8d5e: lea ebx, [rdx + r9]
    *(bytes<0>*)<sym> = t579;

    // 0x140cc8d62: or r9d, edx
    *(bytes<0>*)<sym> = t580;

    // 0x140cc8d67: cmp eax, edi
    *(bytes<0>*)<sym> = t581;

    // 0x140cc8d6e: cmp r11d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x140cc8d74: add ebx, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x140cc8d78: and esi, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x140cc8d7b: sub ebx, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x140cc8d7e: sub ebx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x140cc8d80: and r8d, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x140cc8d95: mov ebx, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x140cc8d9b: cmp r10d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x140cc8da2: add edx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x140cc8da4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t591;

    // 0x140cc8db2: cmp r8d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x140cc8db8: add r9d, eax
    *(bytes<0>*)<sym> = t593;

    // 0x140cc8dbb: neg r9d
    *(bytes<0>*)<sym> = t594;

    // 0x140cc8dbe: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t595;

    // 0x140cc8dfe: movzx eax, r15b
    *(bytes<0>*)<sym> = t596;
    *(bytes<0>*)<sym> = t597;

    // 0x140cc8e3a: cmp rdx, rax
    *(bytes<0>*)<sym> = t598;

    // 0x140cc8e3d: adc esi, -1
    *(bytes<0>*)<sym> = t599;

    // 0x140cc8ed7: movzx edi, byte ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t600;

    // 0x140cc8f8d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x24;
    *(uint8_t*)0x7fff001fee1e = 0xf2;
    *(uint8_t*)0x7fff001fee1d = 0x2;
    *(uint8_t*)0x7fff001fee1c = 0xd0;
    *(uint8_t*)0x7fff001fee1b = 0xbe;
    *(uint8_t*)0x7fff001fee1a = 0x61;
    *(uint8_t*)0x7fff001fee19 = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v9632;

    // 0x140cc8f98: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0x2;
    *(uint8_t*)0x7fff001fee44 = 0xd0;
    *(uint8_t*)0x7fff001fee43 = 0xbe;
    *(uint8_t*)0x7fff001fee42 = 0x61;
    *(uint8_t*)0x7fff001fee41 = 0xf1;
    *(uint64_t*)0x7fff001fee40 = v9632;

    // 0x140cc8fa2: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t601;
    *(uint8_t*)0x7fff001fee4e = t602;
    *(uint8_t*)0x7fff001fee4d = t603;
    *(uint8_t*)0x7fff001fee4c = t604;
    *(uint8_t*)0x7fff001fee4b = t605;
    *(uint8_t*)0x7fff001fee4a = t606;
    *(uint8_t*)0x7fff001fee49 = t607;
    *(uint64_t*)0x7fff001fee48 = v9658;

    // 0x140cc8fad: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v9671;

    // 0x140cc8fb8: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9684;

    // 0x140cc8fbc: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v9216;

    // 0x140cc8fc3: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9581;

    // 0x140cc8fee: mov qword ptr [rdi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t615;
    *(uint8_t*)0x7fff001fef46 = t616;
    *(uint8_t*)0x7fff001fef45 = t617;
    *(uint8_t*)0x7fff001fef44 = t618;
    *(uint8_t*)0x7fff001fef43 = t619;
    *(uint8_t*)0x7fff001fef42 = t620;
    *(uint8_t*)0x7fff001fef41 = t621;
    *(uint64_t*)0x7fff001fef40 = v9766;

    // 0x140cc9028: mov qword ptr [rax + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x7f;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x1f;
    *(uint8_t*)0x7fff001fef99 = 0xf0;
    *(uint64_t*)0x7fff001fef98 = v9822;

    // 0x140cc904a: mov qword ptr [rax + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v9875;

    // 0x140cc90ee: mov qword ptr [rax + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10066;

    // 0x1403d2a51: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2a56;

    // 0x1403d2a5e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2a62;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t622;
    *(uint8_t*)0x7fff001feff6 = t623;
    *(uint8_t*)0x7fff001feff5 = t624;
    *(uint8_t*)0x7fff001feff4 = t625;
    *(uint8_t*)0x7fff001feff3 = t626;
    *(uint8_t*)0x7fff001feff2 = t627;
    *(uint8_t*)0x7fff001feff1 = t628;
    *(uint64_t*)0x7fff001feff0 = v10321;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t629;
    *(uint8_t*)0x7fff001fefee = t630;
    *(uint8_t*)0x7fff001fefed = t631;
    *(uint8_t*)0x7fff001fefec = t632;
    *(uint8_t*)0x7fff001fefeb = t633;
    *(uint8_t*)0x7fff001fefea = t634;
    *(uint8_t*)0x7fff001fefe9 = t635;
    *(uint64_t*)0x7fff001fefe8 = v10329;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint64_t*)0x7fff001fefe0 = v10361;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t636;
    *(uint8_t*)0x7fff001fefde = t637;
    *(uint8_t*)0x7fff001fefdd = t638;
    *(uint8_t*)0x7fff001fefdc = t639;
    *(uint8_t*)0x7fff001fefdb = t640;
    *(uint8_t*)0x7fff001fefda = t641;
    *(uint8_t*)0x7fff001fefd9 = t642;
    *(uint64_t*)0x7fff001fefd8 = v10359;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff02f = 0x71;
    *(uint8_t*)0x7fff001ff02e = 0x61;
    *(uint8_t*)0x7fff001ff02d = 0x44;
    *(uint8_t*)0x7fff001ff02c = 0xb5;
    *(uint8_t*)0x7fff001ff02b = 0xf2;
    *(uint8_t*)0x7fff001ff02a = 0xef;
    *(uint8_t*)0x7fff001ff029 = 0xe4;
    *(uint64_t*)0x7fff001ff028 = v10315;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x5fd7ba41c06d466b: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t643;
    *(uint8_t*)0x5fd7ba41c06d466b = t643;

    // 0x5fd7ba41c06d466d: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t644;
    *(uint8_t*)0x5fd7ba41c06d466b = t644;

    // 0x5fd7ba41c06d466f: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t645;
    *(uint8_t*)0x5fd7ba41c06d466b = t645;

    // 0x5fd7ba41c06d4671: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t646;
    *(uint8_t*)0x5fd7ba41c06d466b = t646;

    // 0x5fd7ba41c06d4673: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t647;
    *(uint8_t*)0x5fd7ba41c06d466b = t647;

    // 0x5fd7ba41c06d4675: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t648;
    *(uint8_t*)0x5fd7ba41c06d466b = t648;

    // 0x5fd7ba41c06d4677: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t649;
    *(uint8_t*)0x5fd7ba41c06d466b = t649;

    // 0x5fd7ba41c06d4679: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t650;
    *(uint8_t*)0x5fd7ba41c06d466b = t650;

    // 0x5fd7ba41c06d467b: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t651;
    *(uint8_t*)0x5fd7ba41c06d466b = t651;

    // 0x5fd7ba41c06d467d: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t652;
    *(uint8_t*)0x5fd7ba41c06d466b = t652;

    // 0x5fd7ba41c06d467f: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t653;
    *(uint8_t*)0x5fd7ba41c06d466b = t653;

    // 0x5fd7ba41c06d4681: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t654;
    *(uint8_t*)0x5fd7ba41c06d466b = t654;

    // 0x5fd7ba41c06d4683: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t655;
    *(uint8_t*)0x5fd7ba41c06d466b = t655;

    // 0x5fd7ba41c06d4685: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t656;
    *(uint8_t*)0x5fd7ba41c06d466b = t656;

    // 0x5fd7ba41c06d4687: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t657;
    *(uint8_t*)0x5fd7ba41c06d466b = t657;

    // 0x5fd7ba41c06d4689: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t658;
    *(uint8_t*)0x5fd7ba41c06d466b = t658;

    // 0x5fd7ba41c06d468b: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t659;
    *(uint8_t*)0x5fd7ba41c06d466b = t659;

    // 0x5fd7ba41c06d468d: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t660;
    *(uint8_t*)0x5fd7ba41c06d466b = t660;

    // 0x5fd7ba41c06d468f: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t661;
    *(uint8_t*)0x5fd7ba41c06d466b = t661;

    // 0x5fd7ba41c06d4691: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t662;
    *(uint8_t*)0x5fd7ba41c06d466b = t662;

    // 0x5fd7ba41c06d4693: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t663;
    *(uint8_t*)0x5fd7ba41c06d466b = t663;

    // 0x5fd7ba41c06d4695: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t664;
    *(uint8_t*)0x5fd7ba41c06d466b = t664;

    // 0x5fd7ba41c06d4697: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t665;
    *(uint8_t*)0x5fd7ba41c06d466b = t665;

    // 0x5fd7ba41c06d4699: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t666;
    *(uint8_t*)0x5fd7ba41c06d466b = t666;

    // 0x5fd7ba41c06d469b: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t667;
    *(uint8_t*)0x5fd7ba41c06d466b = t667;

    // 0x5fd7ba41c06d469d: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t668;
    *(uint8_t*)0x5fd7ba41c06d466b = t668;

    // 0x5fd7ba41c06d469f: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t669;
    *(uint8_t*)0x5fd7ba41c06d466b = t669;

    // 0x5fd7ba41c06d46a1: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t670;
    *(uint8_t*)0x5fd7ba41c06d466b = t670;

    // 0x5fd7ba41c06d46a3: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t671;
    *(uint8_t*)0x5fd7ba41c06d466b = t671;

    // 0x5fd7ba41c06d46a5: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t672;
    *(uint8_t*)0x5fd7ba41c06d466b = t672;

    // 0x5fd7ba41c06d46a7: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t673;
    *(uint8_t*)0x5fd7ba41c06d466b = t673;

    // 0x5fd7ba41c06d46a9: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t674;
    *(uint8_t*)0x5fd7ba41c06d466b = t674;

    // 0x5fd7ba41c06d46ab: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t675;
    *(uint8_t*)0x5fd7ba41c06d466b = t675;

    // 0x5fd7ba41c06d46ad: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t676;
    *(uint8_t*)0x5fd7ba41c06d466b = t676;

    // 0x5fd7ba41c06d46af: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t677;
    *(uint8_t*)0x5fd7ba41c06d466b = t677;

    // 0x5fd7ba41c06d46b1: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t678;
    *(uint8_t*)0x5fd7ba41c06d466b = t678;

    // 0x5fd7ba41c06d46b3: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t679;
    *(uint8_t*)0x5fd7ba41c06d466b = t679;

    // 0x5fd7ba41c06d46b5: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t680;
    *(uint8_t*)0x5fd7ba41c06d466b = t680;

    // 0x5fd7ba41c06d46b7: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t681;
    *(uint8_t*)0x5fd7ba41c06d466b = t681;

    // 0x5fd7ba41c06d46b9: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t682;
    *(uint8_t*)0x5fd7ba41c06d466b = t682;

    // 0x5fd7ba41c06d46bb: add byte ptr [rax], al
    *(uint8_t*)0x5fd7ba41c06d466b = t683;
    *(uint8_t*)0x5fd7ba41c06d466b = t683;
```
