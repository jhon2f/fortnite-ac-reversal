# Devirtualized pseudocode — chain driver_1403d9b73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9b73` |
| seed | `0xa72c34f42b27626d` |
| insns_emulated | `4000` |
| expected_insns | `2035` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xede` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1857 |
| raw mem_writes | 5639 |
| stmts after lifting | 7496 |
| constant-only writes before fold | 5672 |
| constant-only writes after fold  | 5672 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 4992 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.25 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xee0
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2792)
    t2 = (v2828 - v2826)
    t3 = zext<?>(v3485)
    t4 = (v3483 >> 0x6)
    t5 = (v4059 & v3842)
    t6 = (0x8 + v4057)
    t7 = (v4070 & v4061)
    t8 = (v4057 >> 0x23)
    t9 = zext<?>(v4105)
   t10 = zext<?>(v4108)
   t11 = (v4109 << 0x23)
   t12 = (v4072 - v4124)
   t13 = (v4126 + v4117)
   t14 = (v4214 * v3230)
   t15 = zext<?>(v4220)
   t16 = zext<?>(v4238)
   t17 = (v4273 >> 0x1a)
   t18 = zext<?>(v4349)
   t19 = zext<?>(v4359)
   t20 = (v4376 >> 0x1b)
   t21 = zext<?>(v4385)
   t22 = concat(0x0, (((~(v4404) & ~(v4408)) == 1) ? 0x1 : 0x0))
   t23 = (v4216 >> 0x35)
   t24 = zext<?>(v4465)
   t25 = zext<?>(v4476)
   t26 = zext<?>(v4513)
   t27 = (v4492 << 0x1b)
   t28 = (v4440 >> 0x36)
   t29 = concat(0x0, (((~(v4558) & ~(v4562)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4566)
   t31 = concat(0x0, ((v4587 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4591)
   t33 = zext<?>(v4599)
   t34 = zext<?>(v4680)
   t35 = zext<?>(v4689)
   t36 = (v4360 + v4528)
   t37 = (v4698 << 0x36)
   t38 = (v4717 & v4726)
   t39 = (v4728 | v4719)
   t40 = (v4748 * v3139)
   t41 = (v4750 >> 0x22)
   t42 = (v4773 & v4810)
   t43 = (v4794 >> 0x23)
   t44 = zext<?>(v4848)
   t45 = (v4775 & v4810)
   t46 = (v4872 << 0x23)
   t47 = (v4880 | v4857)
   t48 = zext<?>(v4894)
   t49 = (v4887 >> 0x6)
   t50 = (v4899 * v4906)
   t51 = (v4908 << 0x6)
   t52 = (v4919 * v4906)
   t53 = (v4895 * v4925)
   t54 = (v4927 << 0x6)
   t55 = (v4933 + v4921)
   t56 = (v4940 + v4912)
   t57 = (v4956 >> 0x3c)
   t58 = zext<?>(v4965)
   t59 = concat(extract<63:8>(v4966), (extract<7:0>(v4958) & 0x7))
   t60 = (v4975 >> 0x3f)
   t61 = concat(extract<63:8>(v4958), (extract<7:0>(v4958) - 0x1))
   t62 = concat(extract<63:8>(v4958), ((extract<7:0>(v4958) - 0x1) & 0x7))
   t63 = concat(0x0, ((v5004 == 0) ? 0x1 : 0x0))
   t64 = concat(extract<63:8>(v4977), (extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)))
   t65 = concat(extract<63:8>(v4958), (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5026)
   t67 = concat(extract<63:8>(v5027), ((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)))
   t68 = zext<?>(v5037)
   t69 = concat(extract<63:8>(v5027), (((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) << 0x3))
   t70 = concat(extract<63:8>(v5027), ((((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4958) & 0x7)))
   t71 = concat(extract<63:8>(v5038), (((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) & 0x7))
   t72 = zext<?>(v5061)
   t73 = concat(extract<63:8>(v5062), (extract<7:0>((0xffffffffffffffff + v5008)) & 0x7))
   t74 = concat(extract<63:8>(v4600), ((v5077 == 0) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v4977), ((v5086 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v4977), (((v5086 == 1) ? 0x1 : 0x0) & ((v5004 == 0) ? 0x1 : 0x0)))
   t77 = concat(extract<63:8>(v4977), ((((v5086 == 1) ? 0x1 : 0x0) & ((v5004 == 0) ? 0x1 : 0x0)) | ((v5077 == 0) ? 0x1 : 0x0)))
   t78 = concat(extract<63:8>(v5062), (((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v5062), ((((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0) | (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v4977), (((((v5086 == 1) ? 0x1 : 0x0) & ((v5004 == 0) ? 0x1 : 0x0)) | ((v5077 == 0) ? 0x1 : 0x0)) - ((((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0) | (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))))
   t81 = concat(extract<63:8>(v4977), ((((((v5086 == 1) ? 0x1 : 0x0) & ((v5004 == 0) ? 0x1 : 0x0)) | ((v5077 == 0) ? 0x1 : 0x0)) - ((((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0) | (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))) << 0x6))
   t82 = concat(extract<63:8>(v5027), (((((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4958) & 0x7)) & 0x3f))
   t83 = concat(extract<63:8>(v5027), ((((((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4958) & 0x7)) & 0x3f) | ((((((v5086 == 1) ? 0x1 : 0x0) & ((v5004 == 0) ? 0x1 : 0x0)) | ((v5077 == 0) ? 0x1 : 0x0)) - ((((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0) | (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))) << 0x6)))
   t84 = concat(extract<63:8>(v4600), 0x16)
   t85 = zext<?>(v5154)
   t86 = (v5150 >> 0x16)
   t87 = zext<?>(v5164)
   t88 = (v5157 >> (zext<64>(((((((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4958) & 0x7)) & 0x3f) | ((((((v5086 == 1) ? 0x1 : 0x0) & ((v5004 == 0) ? 0x1 : 0x0)) | ((v5077 == 0) ? 0x1 : 0x0)) - ((((~(v5106) & ~(v5110)) == 1) ? 0x1 : 0x0) | (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))) << 0x6))) & 0x3f))
   t89 = (v5174 & v4948)
   t90 = (v5176 + v5176)
   t91 = (v5167 + v4948)
   t92 = (v5191 - v5183)
   t93 = (v4948 >> 0x22)
   t94 = (v5167 >> 0x22)
   t95 = zext<?>(v5223)
   t96 = (v5212 & v4810)
   t97 = (v5193 & v4810)
   t98 = (v5203 >> 0x23)
   t99 = (v5214 >> 0x23)
  t100 = zext<?>(v5267)
  t101 = (v5195 & v4810)
  t102 = zext<?>(v5291)
  t103 = (v5292 << 0x23)
  t104 = (v5300 | v5276)
  t105 = zext<?>(v5314)
  t106 = (v5317 * v4906)
  t107 = (v5307 >> 0x6)
  t108 = (v5336 * v4906)
  t109 = (v5343 << 0x6)
  t110 = (v5319 - v4735)
  t111 = (v5315 * v4925)
  t112 = (v5373 << 0x6)
  t113 = (v5365 + v5377)
  t114 = (v5395 + v5347)
  t115 = (0x10 + v5440)
  t116 = (v5442 & v4810)
  t117 = zext<?>(v5461)
  t118 = (v5462 << 0x23)
  t119 = (v5444 - v5477)
  t120 = (v5479 + v5470)
  t121 = (v5596 * v3152)
  t122 = (v5607 & v5603)
  t123 = (v5609 + v5609)
  t124 = (v5549 + v5603)
  t125 = (v5624 - v5616)
  t126 = (v5549 >> 0x22)
  t127 = (v5603 >> 0x22)
  t128 = zext<?>(v5656)
  t129 = (v5645 & v5668)
  t130 = (v5626 & v5668)
  t131 = (v5636 >> 0x23)
  t132 = (v5647 >> 0x23)
  t133 = zext<?>(v5706)
  t134 = (v5628 & v5668)
  t135 = zext<?>(v5730)
  t136 = (v5731 << 0x23)
  t137 = (v5739 | v5715)
  t138 = zext<?>(v5753)
  t139 = (v5754 * v4925)
  t140 = (v5758 << 0x6)
  t141 = (v5756 * v5771)
  t142 = (v5764 + v5773)
  t143 = (v5746 >> 0x6)
  t144 = (v5785 * v5771)
  t145 = (v5792 << 0x6)
  t146 = (v5796 + v5777)
  t147 = (v5811 >> 0x3c)
  t148 = zext<?>(v5820)
  t149 = concat(extract<63:8>(v5821), (extract<7:0>(v5813) & 0x7))
  t150 = (v5830 >> 0x3f)
  t151 = concat(extract<63:8>(v5813), (extract<7:0>(v5813) - 0x1))
  t152 = concat(extract<63:8>(v5813), ((extract<7:0>(v5813) - 0x1) & 0x7))
  t153 = concat(extract<63:8>(v5677), ((v5859 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5832), (extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v5813), (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5881)
  t157 = concat(extract<63:8>(v5882), ((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)))
  t158 = zext<?>(v5892)
  t159 = concat(extract<63:8>(v5882), (((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) << 0x3))
  t160 = concat(extract<63:8>(v5882), ((((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v5813) & 0x7)))
  t161 = concat(extract<63:8>(v5893), (((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) & 0x7))
  t162 = concat(extract<63:8>(v5821), ((v5921 == 1) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v5821), (((v5921 == 1) ? 0x1 : 0x0) & ((v5859 == 0) ? 0x1 : 0x0)))
  t164 = concat(extract<63:8>(v5832), ((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - 0x1))
  t165 = concat(extract<63:8>(v5832), (((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - 0x1) & 0x7))
  t166 = concat(extract<63:8>(v5677), ((v5952 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v5677), (((v5952 == 0) ? 0x1 : 0x0) | (((v5921 == 1) ? 0x1 : 0x0) & ((v5859 == 0) ? 0x1 : 0x0))))
  t168 = concat(extract<63:8>(v5832), (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v5832), ((((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)))
  t170 = concat(extract<63:8>(v5677), ((((v5952 == 0) ? 0x1 : 0x0) | (((v5921 == 1) ? 0x1 : 0x0) & ((v5859 == 0) ? 0x1 : 0x0))) - ((((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))))
  t171 = concat(extract<63:8>(v5677), (((((v5952 == 0) ? 0x1 : 0x0) | (((v5921 == 1) ? 0x1 : 0x0) & ((v5859 == 0) ? 0x1 : 0x0))) - ((((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))) << 0x6))
  t172 = concat(extract<63:8>(v5882), (((((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v5813) & 0x7)) & 0x3f))
  t173 = concat(extract<63:8>(v5882), ((((((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v5813) & 0x7)) & 0x3f) | (((((v5952 == 0) ? 0x1 : 0x0) | (((v5921 == 1) ? 0x1 : 0x0) & ((v5859 == 0) ? 0x1 : 0x0))) - ((((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t174 = zext<?>(v6011)
  t175 = (v6009 >> 0x16)
  t176 = zext<?>(v6021)
  t177 = (v6014 >> (zext<64>(((((((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v5813) & 0x7)) & 0x3f) | (((((v5952 == 0) ? 0x1 : 0x0) | (((v5921 == 1) ? 0x1 : 0x0) & ((v5859 == 0) ? 0x1 : 0x0))) - ((((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0) | (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0))) << 0x6))) & 0x3f))
  t178 = (v6031 & v5803)
  t179 = (v6033 + v6033)
  t180 = (v6024 + v5803)
  t181 = (v6048 - v6040)
  t182 = (v5803 >> 0x22)
  t183 = (v6024 >> 0x22)
  t184 = zext<?>(v6080)
  t185 = (v6069 & v6088)
  t186 = (v6050 & v6088)
  t187 = (v6060 >> 0x23)
  t188 = (v6071 >> 0x23)
  t189 = zext<?>(v6126)
  t190 = (v6052 & v6088)
  t191 = zext<?>(v6150)
  t192 = (v6151 << 0x23)
  t193 = (v6159 | v6135)
  t194 = zext<?>(v6194)
  t195 = (v6195 * v4925)
  t196 = (v6199 << 0x6)
  t197 = (v6166 >> 0x6)
  t198 = (v6197 * v5771)
  t199 = (v6227 * v5771)
  t200 = (v6286 << 0x6)
  t201 = (v6310 - v4735)
  t202 = (v6323 + v6212)
  t203 = (v6331 + v6292)
  t204 = (0x18 + v6365)
  t205 = (v6367 & v6088)
  t206 = zext<?>(v6386)
  t207 = (v6387 << 0x23)
  t208 = (v6369 - v6245)
  t209 = (v6415 + v6408)
  t210 = (v6439 + v6431)
  t211 = zext<?>(v7363)
  t212 = zext<?>(v7814)
  t213 = (v7804 << 0x1b)
  t214 = (v7829 | v7822)
  t215 = (v7831 & v7963)
  t216 = (v7955 << 0x36)
  t217 = (v7965 | v7972)
  t218 = (v7988 ^ v7986)
  t219 = (v7990 * v7986)
  t220 = (v8001 >> 0x3c)
  t221 = (v8010 >> 0x20)
  t222 = (v8012 >> (zext<64>(extract<7:0>(v8003)) & 0x3f))
  t223 = (v8019 ^ v7997)
  t224 = (v8026 * v7986)
  t225 = (v8039 ^ v8037)
  t226 = (v8041 * v8037)
  t227 = (v8052 >> 0x3c)
  t228 = (v8061 >> 0x20)
  t229 = (v8063 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
  t230 = (v8070 ^ v8048)
  t231 = (v8077 * v8037)
  t232 = (v8033 ^ v8084)
  t233 = concat(0x0, ((v8110 == 1) ? 0x1 : 0x0))
  t234 = (v8131 ^ v8118)
  t235 = (v8133 * v8118)
  t236 = (v8144 >> 0x3c)
  t237 = (v8153 >> 0x20)
  t238 = (v8155 >> (zext<64>(extract<7:0>(v8146)) & 0x3f))
  t239 = (v8162 ^ v8140)
  t240 = (v8169 * v8118)
  t241 = zext<?>(v8180)
  t242 = (v8176 ^ v8084)
  t243 = concat(0x0, ((v8221 == 1) ? 0x1 : 0x0))
  t244 = (v8231 ^ v8229)
  t245 = (v8233 * v8229)
  t246 = (v8244 >> 0x3c)
  t247 = (v8253 >> 0x20)
  t248 = (v8255 >> (zext<64>(extract<7:0>(v8246)) & 0x3f))
  t249 = (v8262 ^ v8240)
  t250 = (v8269 * v8229)
  t251 = (v8276 ^ v8084)
  t252 = concat(0x0, ((v8295 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v8305)
  t254 = zext<?>(v8313)
  t255 = (v8356 * v8321)
  t256 = (v8348 + v8358)
  t257 = (v8607 * v3230)
  t258 = (v8614 >> 0x22)
  t259 = (v8637 & v8715)
  t260 = (v8656 >> 0x23)
  t261 = zext<?>(v8755)
  t262 = (v8639 & v8715)
  t263 = (v8779 << 0x23)
  t264 = (v8787 | v8764)
  t265 = zext<?>(v8801)
  t266 = (v8802 * v8806)
  t267 = (v8808 << 0x6)
  t268 = (v8794 >> 0x6)
  t269 = (v8804 * v8828)
  t270 = (v8814 + v8830)
  t271 = (v8821 * v8828)
  t272 = (v8842 << 0x6)
  t273 = (v8848 + v8834)
  t274 = (v8863 >> 0x3c)
  t275 = (v8872 >> 0x3f)
  t276 = concat(extract<63:8>(v8874), (extract<7:0>(v8874) << 0x3))
  t277 = concat(extract<63:8>(v8865), (extract<7:0>(v8865) & 0x7))
  t278 = concat(extract<63:8>(v8865), ((extract<7:0>(v8865) & 0x7) | (extract<7:0>(v8874) << 0x3)))
  t279 = concat(extract<63:8>(v8874), 0x16)
  t280 = (v8902 >> 0x16)
  t281 = zext<?>(v8913)
  t282 = (v8906 >> (zext<64>(((extract<7:0>(v8865) & 0x7) | (extract<7:0>(v8874) << 0x3))) & 0x3f))
  t283 = (v8923 & v8855)
  t284 = (v8925 + v8925)
  t285 = (v8916 + v8855)
  t286 = (v8940 - v8932)
  t287 = (v8855 >> 0x22)
  t288 = (v8916 >> 0x22)
  t289 = zext<?>(v8972)
  t290 = (v8952 & v8715)
  t291 = (v8942 & v8715)
  t292 = (v8954 >> 0x23)
  t293 = (v8963 >> 0x23)
  t294 = zext<?>(v9016)
  t295 = (v8944 & v8715)
  t296 = zext<?>(v9040)
  t297 = (v9041 << 0x23)
  t298 = (v9049 | v9025)
  t299 = zext<?>(v9063)
  t300 = (v8806 * v9064)
  t301 = (v9066 << 0x6)
  t302 = (v9056 >> 0x6)
  t303 = (v9070 * v8828)
  t304 = (v9092 * v8828)
  t305 = (v9118 + v9074)
  t306 = (v9114 << 0x6)
  t307 = (v9126 + v9134)
  t308 = (v9590 ^ v9588)
  t309 = (v9592 * v9588)
  t310 = (v9603 >> 0x3c)
  t311 = (v9612 >> 0x20)
  t312 = (v9614 >> (zext<64>(extract<7:0>(v9605)) & 0x3f))
  t313 = (v9621 ^ v9599)
  t314 = (v9628 * v9588)
  t315 = (v9635 ^ v8084)
  t316 = (v9671 ^ v9667)
  t317 = (v9673 * v9667)
  t318 = (v9684 >> 0x3c)
  t319 = (v9693 >> 0x20)
  t320 = (v9695 >> (zext<64>(extract<7:0>(v9686)) & 0x3f))
  t321 = (v9709 + v9659)
  t322 = (v9702 ^ v9680)
  t323 = (v9719 * v9667)
  t324 = (v9732 ^ v9730)
  t325 = (v9734 * v9730)
  t326 = (v9745 >> 0x3c)
  t327 = (v9754 >> 0x20)
  t328 = (v9756 >> (zext<64>(extract<7:0>(v9747)) & 0x3f))
  t329 = (v9763 ^ v9741)
  t330 = (v9770 * v9730)
  t331 = (v9777 ^ v9726)
  t332 = (v9790 ^ v9788)
  t333 = (v9792 * v9788)
  t334 = (v9803 >> 0x3c)
  t335 = (v9812 >> 0x20)
  t336 = (v9814 >> (zext<64>(extract<7:0>(v9805)) & 0x3f))
  t337 = (v9828 ^ v9781)
  t338 = (v9821 ^ v9799)
  t339 = (v9850 * v9788)
  t340 = (v9857 ^ v9726)
  t341 = (v9870 ^ v9868)
  t342 = (v9874 * v9868)
  t343 = (v9885 >> 0x3c)
  t344 = (v9894 >> 0x20)
  t345 = (v9896 >> (zext<64>(extract<7:0>(v9887)) & 0x3f))
  t346 = (v9910 ^ v9861)
  t347 = (v9903 ^ v9881)
  t348 = (v9932 * v9868)
  t349 = (v9939 ^ v9726)
  t350 = (v9950 ^ v9943)
  t351 = (v9996 | v9837)
  t352 = (v9998 | v9952)
  t353 = concat(0x0, ((v10010 == 1) ? 0x1 : 0x0))
  t354 = (v10036 ^ v10034)
  t355 = (v10038 * v10034)
  t356 = (v10049 >> 0x3c)
  t357 = (v10058 >> 0x20)
  t358 = (v10060 >> (zext<64>(extract<7:0>(v10051)) & 0x3f))
  t359 = (v10067 ^ v10045)
  t360 = (v10074 * v10034)
  t361 = (v10081 ^ v9726)
  t362 = (v10167 + v10119)
  t363 = (v11174 * v11170)
  t364 = (v11191 - v11172)
  t365 = -(v11223)
  t366 = (v11253 + v11243)
  t367 = (v11387 - v11394)
  t368 = (v11404 + v11396)
  t369 = (v11406 + v11414)
  t370 = (v11430 * v11394)
  t371 = (v11450 - v11477)
  t372 = (v11487 + v11479)
  t373 = (v11497 * v11499)
  t374 = (v11513 + 0x20)
  t375 = (v11515 & v11523)
  t376 = zext<?>(v11560)
  t377 = (v11561 << 0x23)
  t378 = (v11569 | v11525)
  t379 = (v11585 * v11583)
  t380 = (v11587 - v11477)
  t381 = (v11664 | v9912)
  t382 = concat(extract<63:8>(v11477), 0x1)
  t383 = (v11666 | v9830)
  t384 = concat(extract<63:8>(v11332), ((v11705 == 0) ? 0x1 : 0x0))
  t385 = concat(extract<63:8>(v11332), (((v11705 == 0) ? 0x1 : 0x0) | 0x1))
  t386 = concat(extract<63:8>(v11332), ((((v11705 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d))
  t387 = concat(0x0, ((v8295 == 0) ? 0x1 : 0x0))
  t388 = concat(0x0, (((v8295 == 0) ? 0x1 : 0x0) | ((v8110 == 0) ? 0x1 : 0x0)))
  t389 = concat(0x0, ((((v11705 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d))
  t390 = zext<?>(v11804)
  t391 = (v11827 * v11807)
  t392 = (v11831 + v11760)
  t393 = (v11973 + v6271)
  t394 = (v11975 + v6292)
  t395 = (v12081 * v12083)
  t396 = (v12083 - v12089)
  t397 = (v12085 - v12116)
  t398 = (v12225 * v11991)
  t399 = -(v12213)
  t400 = (v12246 + v12240)
  t401 = (v12262 + v5319)
  t402 = (v12264 + v5347)
  t403 = (v12293 + v9099)
  t404 = (v12295 + v9134)
  t405 = (v12347 * v12303)
  t406 = (v12373 - v12371)
  t407 = (v12383 + v12375)
  t408 = (v12422 * v12280)
  t409 = (v12424 - v3139)
  t410 = (v12440 * v12227)
  t411 = (v12442 - v3152)
  t412 = (v12462 - v12397)
  t413 = (v12542 * v12522)
  t414 = (v12627 * v12617)
  t415 = (v12886 * v12884)
  t416 = (v12892 * v12894)
  t417 = (v12896 - v12884)
  t418 = (v12979 * v11991)
  t419 = (v12987 * v12985)
  t420 = (v12981 - v12985)
  t421 = (v13121 * v11807)
  t422 = (v13127 + v13123)
  t423 = (v13129 * v3178)
  t424 = (v13259 * v12894)
  t425 = (v13261 + v3204)
  t426 = (v13277 * v12894)
  t427 = (v13279 + v13273)
  t428 = (v13302 * v13304)
  t429 = (v13334 * v12303)
  t430 = (v13336 - v13340)
  t431 = (v13403 - v13395)
  t432 = (v13395 + v3046)
  t433 = (v13421 + v13413)
  t434 = extract<63:56>(v2048)
  t435 = extract<55:48>(v2048)
  t436 = extract<47:40>(v2048)
  t437 = extract<39:32>(v2048)
  t438 = extract<31:24>(v2048)
  t439 = extract<23:16>(v2048)
  t440 = extract<15:8>(v2048)
  t441 = extract<63:56>(v2050)
  t442 = extract<55:48>(v2050)
  t443 = extract<47:40>(v2050)
  t444 = extract<39:32>(v2050)
  t445 = extract<31:24>(v2050)
  t446 = extract<23:16>(v2050)
  t447 = extract<15:8>(v2050)
  t448 = extract<63:56>(v2054)
  t449 = extract<55:48>(v2054)
  t450 = extract<47:40>(v2054)
  t451 = extract<39:32>(v2054)
  t452 = extract<31:24>(v2054)
  t453 = extract<23:16>(v2054)
  t454 = extract<15:8>(v2054)
  t455 = extract<63:56>(v2058)
  t456 = extract<55:48>(v2058)
  t457 = extract<47:40>(v2058)
  t458 = extract<39:32>(v2058)
  t459 = extract<31:24>(v2058)
  t460 = extract<23:16>(v2058)
  t461 = extract<15:8>(v2058)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2053)
  t477 = extract<55:48>(v2053)
  t478 = extract<47:40>(v2053)
  t479 = extract<39:32>(v2053)
  t480 = extract<31:24>(v2053)
  t481 = extract<23:16>(v2053)
  t482 = extract<15:8>(v2053)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2057)
  t491 = extract<55:48>(v2057)
  t492 = extract<47:40>(v2057)
  t493 = extract<39:32>(v2057)
  t494 = extract<31:24>(v2057)
  t495 = extract<23:16>(v2057)
  t496 = extract<15:8>(v2057)
  t497 = extract<63:56>(v2403)
  t498 = extract<55:48>(v2403)
  t499 = extract<47:40>(v2403)
  t500 = extract<39:32>(v2403)
  t501 = extract<31:24>(v2403)
  t502 = extract<23:16>(v2403)
  t503 = extract<15:8>(v2403)
  t504 = extract<63:56>(v2059)
  t505 = extract<55:48>(v2059)
  t506 = extract<47:40>(v2059)
  t507 = extract<39:32>(v2059)
  t508 = extract<31:24>(v2059)
  t509 = extract<23:16>(v2059)
  t510 = extract<15:8>(v2059)
  t511 = extract<63:56>(v2049)
  t512 = extract<55:48>(v2049)
  t513 = extract<47:40>(v2049)
  t514 = extract<39:32>(v2049)
  t515 = extract<31:24>(v2049)
  t516 = extract<23:16>(v2049)
  t517 = extract<15:8>(v2049)
  t518 = extract<63:56>(v2792)
  t519 = extract<55:48>(v2792)
  t520 = extract<47:40>(v2792)
  t521 = extract<39:32>(v2792)
  t522 = extract<31:24>(v2792)
  t523 = extract<23:16>(v2792)
  t524 = extract<15:8>(v2792)
  t525 = extract<63:56>(v2811)
  t526 = extract<55:48>(v2811)
  t527 = extract<47:40>(v2811)
  t528 = extract<39:32>(v2811)
  t529 = extract<31:24>(v2811)
  t530 = extract<23:16>(v2811)
  t531 = extract<15:8>(v2811)
  t532 = extract<63:56>(v3059)
  t533 = extract<55:48>(v3059)
  t534 = extract<47:40>(v3059)
  t535 = extract<39:32>(v3059)
  t536 = extract<31:24>(v3059)
  t537 = extract<23:16>(v3059)
  t538 = extract<15:8>(v3059)
  t539 = extract<63:56>(v3085)
  t540 = extract<55:48>(v3085)
  t541 = extract<47:40>(v3085)
  t542 = extract<39:32>(v3085)
  t543 = extract<31:24>(v3085)
  t544 = extract<23:16>(v3085)
  t545 = extract<15:8>(v3085)
  t546 = extract<63:56>(v3098)
  t547 = extract<55:48>(v3098)
  t548 = extract<47:40>(v3098)
  t549 = extract<39:32>(v3098)
  t550 = extract<31:24>(v3098)
  t551 = extract<23:16>(v3098)
  t552 = extract<15:8>(v3098)
  t553 = extract<63:56>(v3124)
  t554 = extract<55:48>(v3124)
  t555 = extract<47:40>(v3124)
  t556 = extract<39:32>(v3124)
  t557 = extract<31:24>(v3124)
  t558 = extract<23:16>(v3124)
  t559 = extract<15:8>(v3124)
  t560 = extract<63:56>(v3139)
  t561 = extract<55:48>(v3139)
  t562 = extract<47:40>(v3139)
  t563 = extract<39:32>(v3139)
  t564 = extract<31:24>(v3139)
  t565 = extract<23:16>(v3139)
  t566 = extract<15:8>(v3139)
  t567 = extract<63:56>(v3152)
  t568 = extract<55:48>(v3152)
  t569 = extract<47:40>(v3152)
  t570 = extract<39:32>(v3152)
  t571 = extract<31:24>(v3152)
  t572 = extract<23:16>(v3152)
  t573 = extract<15:8>(v3152)
  t574 = extract<63:56>(v3178)
  t575 = extract<55:48>(v3178)
  t576 = extract<47:40>(v3178)
  t577 = extract<39:32>(v3178)
  t578 = extract<31:24>(v3178)
  t579 = extract<23:16>(v3178)
  t580 = extract<15:8>(v3178)
  t581 = extract<63:56>(v3204)
  t582 = extract<55:48>(v3204)
  t583 = extract<47:40>(v3204)
  t584 = extract<39:32>(v3204)
  t585 = extract<31:24>(v3204)
  t586 = extract<23:16>(v3204)
  t587 = extract<15:8>(v3204)
  t588 = extract<63:56>(v3217)
  t589 = extract<55:48>(v3217)
  t590 = extract<47:40>(v3217)
  t591 = extract<39:32>(v3217)
  t592 = extract<31:24>(v3217)
  t593 = extract<23:16>(v3217)
  t594 = extract<15:8>(v3217)
  t595 = extract<63:56>(v3230)
  t596 = extract<55:48>(v3230)
  t597 = extract<47:40>(v3230)
  t598 = extract<39:32>(v3230)
  t599 = extract<31:24>(v3230)
  t600 = extract<23:16>(v3230)
  t601 = extract<15:8>(v3230)
  t602 = extract<31:0>(v3483)
  t603 = extract<63:56>(v3499)
  t604 = extract<55:48>(v3499)
  t605 = extract<47:40>(v3499)
  t606 = extract<39:32>(v3499)
  t607 = extract<31:24>(v3499)
  t608 = extract<23:16>(v3499)
  t609 = extract<15:8>(v3499)
  t610 = extract<63:56>(v3486)
  t611 = extract<55:48>(v3486)
  t612 = extract<47:40>(v3486)
  t613 = extract<39:32>(v3486)
  t614 = extract<31:24>(v3483)
  t615 = extract<23:16>(v3483)
  t616 = extract<15:8>(v3483)
  t617 = extract<63:56>(v4079)
  t618 = extract<55:48>(v4079)
  t619 = extract<47:40>(v4079)
  t620 = extract<39:32>(v4079)
  t621 = extract<31:24>(v4079)
  t622 = extract<23:16>(v4079)
  t623 = extract<15:8>(v4079)
  t624 = (v4072 - v4063)
  t625 = extract<31:0>(v4079)
  t626 = (v4105 + zext<?>(v4099))
  t627 = extract<31:0>(v4216)
  t628 = extract<63:56>(v4243)
  t629 = extract<55:48>(v4243)
  t630 = extract<47:40>(v4243)
  t631 = extract<39:32>(v4243)
  t632 = extract<31:24>(v4216)
  t633 = extract<23:16>(v4216)
  t634 = extract<15:8>(v4216)
  t635 = (v4238 & 0x7ffffff)
  t636 = extract<31:0>(v4378)
  t637 = -(v4349)
  t638 = extract<63:56>(v4360)
  t639 = extract<55:48>(v4360)
  t640 = extract<47:40>(v4360)
  t641 = extract<39:32>(v4360)
  t642 = extract<31:24>(v4359)
  t643 = extract<23:16>(v4359)
  t644 = extract<15:8>(v4359)
  t645 = (v4385 + extract<31:0>(v4410))
  t646 = (v4465 & 0x7ffffff)
  t647 = extract<63:56>(v4492)
  t648 = extract<55:48>(v4492)
  t649 = extract<47:40>(v4492)
  t650 = extract<39:32>(v4492)
  t651 = extract<31:24>(v4465)
  t652 = extract<23:16>(v4465)
  t653 = extract<15:8>(v4465)
  t654 = extract<31:24>(v4513)
  t655 = extract<23:16>(v4513)
  t656 = extract<15:8>(v4513)
  t657 = extract<7:0>(v4513)
  t658 = -(v4476)
  t659 = (extract<31:0>(v4378) + extract<31:0>(v4410))
  t660 = (v4566 & 0x7ffffff)
  t661 = (extract<31:0>(v4589) & extract<31:0>(v4410))
  t662 = (v4591 | extract<31:0>(v4564))
  t663 = extract<31:0>(v4678)
  t664 = (v4680 + v4599)
  t665 = extract<63:56>(v4698)
  t666 = extract<55:48>(v4698)
  t667 = extract<47:40>(v4698)
  t668 = extract<39:32>(v4698)
  t669 = extract<31:24>(v4689)
  t670 = extract<23:16>(v4689)
  t671 = extract<15:8>(v4689)
  t672 = (extract<31:0>(v4833) + zext<?>(v4842))
  t673 = extract<31:0>(v4887)
  t674 = extract<31:0>(v4958)
  t675 = (((extract<7:0>(v4958) - 0x1) & 0x7) - 0x7)
  t676 = ((extract<7:0>(v4958) & 0x7) - ((extract<7:0>(v4958) - 0x1) & 0x7))
  t677 = extract<31:0>(v5008)
  t678 = extract<31:0>(v5029)
  t679 = extract<31:0>((0xffffffffffffffff + v5008))
  t680 = ((extract<7:0>((0xffffffffffffffff + v5008)) & 0x7) - 0x7)
  t681 = (extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0))
  t682 = ((((extract<7:0>(v4977) + ((v5004 == 0) ? 0x1 : 0x0)) - (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0)) & 0x7) - (extract<7:0>((0xffffffffffffffff + v5008)) & 0x7))
  t683 = extract<31:0>(v5152)
  t684 = extract<31:0>(v5143)
  t685 = (extract<31:0>(v5205) & extract<31:0>(v5216))
  t686 = (v5238 - v5231)
  t687 = ((extract<31:0>(v5252) + extract<31:0>(v5245)) + zext<?>(v5261))
  t688 = (v5238 - v5276)
  t689 = (v5267 - (v5223 + zext<?>(v5285)))
  t690 = extract<31:0>(v5307)
  t691 = extract<63:56>(v5319)
  t692 = extract<55:48>(v5319)
  t693 = extract<47:40>(v5319)
  t694 = extract<39:32>(v5319)
  t695 = extract<31:24>(v5319)
  t696 = extract<23:16>(v5319)
  t697 = extract<15:8>(v5319)
  t698 = extract<63:56>(v5347)
  t699 = extract<55:48>(v5347)
  t700 = extract<47:40>(v5347)
  t701 = extract<39:32>(v5347)
  t702 = extract<31:24>(v5347)
  t703 = extract<23:16>(v5347)
  t704 = extract<15:8>(v5347)
  t705 = extract<63:56>(v5377)
  t706 = extract<55:48>(v5377)
  t707 = extract<47:40>(v5377)
  t708 = extract<39:32>(v5377)
  t709 = extract<31:24>(v5377)
  t710 = extract<23:16>(v5377)
  t711 = extract<15:8>(v5377)
  t712 = extract<63:56>(v5417)
  t713 = extract<55:48>(v5417)
  t714 = extract<47:40>(v5417)
  t715 = extract<39:32>(v5417)
  t716 = extract<31:24>(v5417)
  t717 = extract<23:16>(v5417)
  t718 = extract<15:8>(v5417)
  t719 = (v5444 - 0x10)
  t720 = (extract<31:0>(v5459) + zext<?>(v5453))
  t721 = (extract<31:0>(v5649) & extract<31:0>(v5638))
  t722 = (v5677 - v5670)
  t723 = ((extract<31:0>(v5691) + extract<31:0>(v5684)) + zext<?>(v5700))
  t724 = (v5677 - v5715)
  t725 = (v5706 - (v5656 + zext<?>(v5724)))
  t726 = extract<31:0>(v5746)
  t727 = extract<31:0>(v5813)
  t728 = (((extract<7:0>(v5813) - 0x1) & 0x7) - 0x7)
  t729 = ((extract<7:0>(v5813) & 0x7) - ((extract<7:0>(v5813) - 0x1) & 0x7))
  t730 = extract<31:0>(v5863)
  t731 = extract<31:0>(v5884)
  t732 = (extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0))
  t733 = ((((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - 0x1) & 0x7) - 0x7)
  t734 = ((((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - (((~(v5873) & ~(v5877)) == 1) ? 0x1 : 0x0)) & 0x7) - (((extract<7:0>(v5832) + ((v5859 == 0) ? 0x1 : 0x0)) - 0x1) & 0x7))
  t735 = extract<31:0>(v6002)
  t736 = (extract<31:0>(v6062) & extract<31:0>(v6073))
  t737 = (v6097 - v6090)
  t738 = ((extract<31:0>(v6111) + extract<31:0>(v6104)) + zext<?>(v6120))
  t739 = (v6097 - v6135)
  t740 = (v6126 - (v6080 + zext<?>(v6144)))
  t741 = extract<31:0>(v6166)
  t742 = extract<63:56>(v6205)
  t743 = extract<55:48>(v6205)
  t744 = extract<47:40>(v6205)
  t745 = extract<39:32>(v6205)
  t746 = extract<31:24>(v6205)
  t747 = extract<23:16>(v6205)
  t748 = extract<15:8>(v6205)
  t749 = extract<63:56>(v6271)
  t750 = extract<55:48>(v6271)
  t751 = extract<47:40>(v6271)
  t752 = extract<39:32>(v6271)
  t753 = extract<31:24>(v6271)
  t754 = extract<23:16>(v6271)
  t755 = extract<15:8>(v6271)
  t756 = extract<63:56>(v6292)
  t757 = extract<55:48>(v6292)
  t758 = extract<47:40>(v6292)
  t759 = extract<39:32>(v6292)
  t760 = extract<31:24>(v6292)
  t761 = extract<23:16>(v6292)
  t762 = extract<15:8>(v6292)
  t763 = extract<63:56>(v4735)
  t764 = extract<55:48>(v4735)
  t765 = extract<47:40>(v4735)
  t766 = extract<39:32>(v4735)
  t767 = extract<31:24>(v4735)
  t768 = extract<23:16>(v4735)
  t769 = extract<15:8>(v4735)
  t770 = (v6369 - 0x18)
  t771 = (extract<31:0>(v6384) + zext<?>(v6378))
  t772 = extract<63:56>(v6353)
  t773 = extract<55:48>(v6353)
  t774 = extract<47:40>(v6353)
  t775 = extract<39:32>(v6353)
  t776 = extract<31:24>(v6353)
  t777 = extract<23:16>(v6353)
  t778 = extract<15:8>(v6353)
  t779 = extract<63:56>(v7364)
  t780 = extract<55:48>(v7364)
  t781 = extract<47:40>(v7364)
  t782 = extract<39:32>(v7364)
  t783 = extract<31:24>(v7363)
  t784 = extract<23:16>(v7363)
  t785 = extract<15:8>(v7363)
  t786 = (0x7ffffff & v4465)
  t787 = (v8088 - v8095)
  t788 = ((v8110 == 0) ? 0x1 : 0x0)
  t789 = extract<63:56>(v7979)
  t790 = extract<55:48>(v7979)
  t791 = extract<47:40>(v7979)
  t792 = extract<39:32>(v7979)
  t793 = extract<31:24>(v7979)
  t794 = extract<23:16>(v7979)
  t795 = extract<15:8>(v7979)
  t796 = (extract<31:0>(v8112) & 0x80434c00)
  t797 = extract<63:56>(v8084)
  t798 = extract<55:48>(v8084)
  t799 = extract<47:40>(v8084)
  t800 = extract<39:32>(v8084)
  t801 = extract<31:24>(v8084)
  t802 = extract<23:16>(v8084)
  t803 = extract<15:8>(v8084)
  t804 = (v8188 - v8206)
  t805 = (v8280 - v8287)
  t806 = (extract<31:0>(v8299) & extract<31:0>(v8223))
  t807 = (v8305 & v8180)
  t808 = extract<63:56>(v8314)
  t809 = extract<55:48>(v8314)
  t810 = extract<47:40>(v8314)
  t811 = extract<39:32>(v8314)
  t812 = extract<31:24>(v8313)
  t813 = extract<23:16>(v8313)
  t814 = extract<15:8>(v8313)
  t815 = (extract<31:0>(v8740) + zext<?>(v8749))
  t816 = extract<31:0>(v8794)
  t817 = extract<31:0>(v8895)
  t818 = (extract<31:0>(v8956) & extract<31:0>(v8965))
  t819 = (v8987 - v8980)
  t820 = ((extract<31:0>(v9001) + extract<31:0>(v8994)) + zext<?>(v9010))
  t821 = (v8987 - v9025)
  t822 = (v9016 - (v8972 + zext<?>(v9034)))
  t823 = extract<31:0>(v9056)
  t824 = extract<63:56>(v9074)
  t825 = extract<55:48>(v9074)
  t826 = extract<47:40>(v9074)
  t827 = extract<39:32>(v9074)
  t828 = extract<31:24>(v9074)
  t829 = extract<23:16>(v9074)
  t830 = extract<15:8>(v9074)
  t831 = extract<63:56>(v9099)
  t832 = extract<55:48>(v9099)
  t833 = extract<47:40>(v9099)
  t834 = extract<39:32>(v9099)
  t835 = extract<31:24>(v9099)
  t836 = extract<23:16>(v9099)
  t837 = extract<15:8>(v9099)
  t838 = extract<63:56>(v9134)
  t839 = extract<55:48>(v9134)
  t840 = extract<47:40>(v9134)
  t841 = extract<39:32>(v9134)
  t842 = extract<31:24>(v9134)
  t843 = extract<23:16>(v9134)
  t844 = extract<15:8>(v9134)
  t845 = extract<63:56>(v9639)
  t846 = extract<55:48>(v9639)
  t847 = extract<47:40>(v9639)
  t848 = extract<39:32>(v9639)
  t849 = extract<31:24>(v9639)
  t850 = extract<23:16>(v9639)
  t851 = extract<15:8>(v9639)
  t852 = extract<63:56>(v9830)
  t853 = extract<55:48>(v9830)
  t854 = extract<47:40>(v9830)
  t855 = extract<39:32>(v9830)
  t856 = extract<31:24>(v9830)
  t857 = extract<23:16>(v9830)
  t858 = extract<15:8>(v9830)
  t859 = extract<63:56>(v9912)
  t860 = extract<55:48>(v9912)
  t861 = extract<47:40>(v9912)
  t862 = extract<39:32>(v9912)
  t863 = extract<31:24>(v9912)
  t864 = extract<23:16>(v9912)
  t865 = extract<15:8>(v9912)
  t866 = extract<63:56>(v9952)
  t867 = extract<55:48>(v9952)
  t868 = extract<47:40>(v9952)
  t869 = extract<39:32>(v9952)
  t870 = extract<31:24>(v9952)
  t871 = extract<23:16>(v9952)
  t872 = extract<15:8>(v9952)
  t873 = extract<63:56>(v10085)
  t874 = extract<55:48>(v10085)
  t875 = extract<47:40>(v10085)
  t876 = extract<39:32>(v10085)
  t877 = extract<31:24>(v10085)
  t878 = extract<23:16>(v10085)
  t879 = extract<15:8>(v10085)
  t880 = (v11525 - 0x20)
  t881 = (extract<31:0>(v11558) + zext<?>(v11552))
  t882 = extract<63:56>(v11332)
  t883 = extract<55:48>(v11332)
  t884 = extract<47:40>(v11332)
  t885 = extract<39:32>(v11332)
  t886 = extract<31:24>(v11332)
  t887 = extract<23:16>(v11332)
  t888 = extract<15:8>(v11332)
  t889 = extract<63:56>(v11656)
  t890 = extract<55:48>(v11656)
  t891 = extract<47:40>(v11656)
  t892 = extract<39:32>(v11656)
  t893 = extract<31:24>(v11656)
  t894 = extract<23:16>(v11656)
  t895 = extract<15:8>(v11656)
  t896 = ((((v11705 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d)
  t897 = zext<?>(v11803)
  t898 = extract<63:56>(v11807)
  t899 = extract<55:48>(v11807)
  t900 = extract<47:40>(v11807)
  t901 = extract<39:32>(v11807)
  t902 = extract<31:24>(v11804)
  t903 = extract<23:16>(v11804)
  t904 = extract<15:8>(v11804)
  t905 = extract<63:56>(v11835)
  t906 = extract<55:48>(v11835)
  t907 = extract<47:40>(v11835)
  t908 = extract<39:32>(v11835)
  t909 = extract<31:24>(v11835)
  t910 = extract<23:16>(v11835)
  t911 = extract<15:8>(v11835)
  t912 = extract<63:56>(v11954)
  t913 = extract<55:48>(v11954)
  t914 = extract<47:40>(v11954)
  t915 = extract<39:32>(v11954)
  t916 = extract<31:24>(v11954)
  t917 = extract<23:16>(v11954)
  t918 = extract<15:8>(v11954)
  t919 = extract<63:56>(v12116)
  t920 = extract<55:48>(v12116)
  t921 = extract<47:40>(v12116)
  t922 = extract<39:32>(v12116)
  t923 = extract<31:24>(v12116)
  t924 = extract<23:16>(v12116)
  t925 = extract<15:8>(v12116)
  t926 = extract<63:56>(v11991)
  t927 = extract<55:48>(v11991)
  t928 = extract<47:40>(v11991)
  t929 = extract<39:32>(v11991)
  t930 = extract<31:24>(v11991)
  t931 = extract<23:16>(v11991)
  t932 = extract<15:8>(v11991)
  t933 = extract<63:56>(v12272)
  t934 = extract<55:48>(v12272)
  t935 = extract<47:40>(v12272)
  t936 = extract<39:32>(v12272)
  t937 = extract<31:24>(v12272)
  t938 = extract<23:16>(v12272)
  t939 = extract<15:8>(v12272)
  t940 = extract<63:56>(v12303)
  t941 = extract<55:48>(v12303)
  t942 = extract<47:40>(v12303)
  t943 = extract<39:32>(v12303)
  t944 = extract<31:24>(v12303)
  t945 = extract<23:16>(v12303)
  t946 = extract<15:8>(v12303)
  t947 = extract<63:56>(v12397)
  t948 = extract<55:48>(v12397)
  t949 = extract<47:40>(v12397)
  t950 = extract<39:32>(v12397)
  t951 = extract<31:24>(v12397)
  t952 = extract<23:16>(v12397)
  t953 = extract<15:8>(v12397)
  t954 = extract<63:56>(v12590)
  t955 = extract<55:48>(v12590)
  t956 = extract<47:40>(v12590)
  t957 = extract<39:32>(v12590)
  t958 = extract<31:24>(v12590)
  t959 = extract<23:16>(v12590)
  t960 = extract<15:8>(v12590)
  t961 = extract<63:56>(v12681)
  t962 = extract<55:48>(v12681)
  t963 = extract<47:40>(v12681)
  t964 = extract<39:32>(v12681)
  t965 = extract<31:24>(v12681)
  t966 = extract<23:16>(v12681)
  t967 = extract<15:8>(v12681)
  t968 = extract<63:56>(v12960)
  t969 = extract<55:48>(v12960)
  t970 = extract<47:40>(v12960)
  t971 = extract<39:32>(v12960)
  t972 = extract<31:24>(v12960)
  t973 = extract<23:16>(v12960)
  t974 = extract<15:8>(v12960)
  t975 = extract<63:56>(v13049)
  t976 = extract<55:48>(v13049)
  t977 = extract<47:40>(v13049)
  t978 = extract<39:32>(v13049)
  t979 = extract<31:24>(v13049)
  t980 = extract<23:16>(v13049)
  t981 = extract<15:8>(v13049)
  t982 = extract<63:56>(v13137)
  t983 = extract<55:48>(v13137)
  t984 = extract<47:40>(v13137)
  t985 = extract<39:32>(v13137)
  t986 = extract<31:24>(v13137)
  t987 = extract<23:16>(v13137)
  t988 = extract<15:8>(v13137)
  t989 = extract<63:56>(v13283)
  t990 = extract<55:48>(v13283)
  t991 = extract<47:40>(v13283)
  t992 = extract<39:32>(v13283)
  t993 = extract<31:24>(v13283)
  t994 = extract<23:16>(v13283)
  t995 = extract<15:8>(v13283)
  t996 = extract<63:56>(v13376)
  t997 = extract<55:48>(v13376)
  t998 = extract<47:40>(v13376)
  t999 = extract<39:32>(v13376)
  t1000 = extract<31:24>(v13376)
  t1001 = extract<23:16>(v13376)
  t1002 = extract<15:8>(v13376)
  t1003 = extract<63:56>(v13435)
  t1004 = extract<55:48>(v13435)
  t1005 = extract<47:40>(v13435)
  t1006 = extract<39:32>(v13435)
  t1007 = extract<31:24>(v13435)
  t1008 = extract<23:16>(v13435)
  t1009 = extract<15:8>(v13435)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424adf69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427df353: mov rbp, rsp
    rbp = v2770;

    // 0x1427df35d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1427df369: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427df37f: imul rdx, rcx
    rdx = t1;

    // 0x1427df38e: mov rcx, rdx
    rcx = v2811;

    // 0x1427df391: sub rcx, r10
    rcx = t2;

    // 0x1427df3c1: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1427df401: mov rax, rdx
    rax = v2887;

    // 0x1427df43c: sub rdx, rdi
    rdx = v3020;

    // 0x1427df44c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427df457: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1427df46f: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1427df47b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1427df48a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427df499: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1427df4a8: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1427df4b0: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1427df4bf: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1427df4dd: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1427df4fb: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1427df50a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1427df516: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1427df525: mov r8, r10
    r8 = v2826;

    // 0x1427df53e: mov r10, rdx
    r10 = v3245;

    // 0x1427df544: add r10, r10
    r10 = v3257;

    // 0x1427df54b: mov r11, r9
    r11 = v3272;

    // 0x1427df54e: sub r9, r10
    r9 = v3272;

    // 0x1427df551: mov rbx, rdx
    rbx = v3245;

    // 0x1427df554: mov r14, rdx
    r14 = v3245;

    // 0x1427df55b: mov r10, rcx
    r10 = v3251;

    // 0x1427df564: add rdi, r8
    rdi = v3243;

    // 0x1427df5c4: or r10, r9
    r10 = v3414;

    // 0x1427df5c7: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x1427df5dc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3217;

    // 0x1427df5e0: mov r8d, esi
    r8 = t3;

    // 0x1427df5ea: shr rsi, cl
    rsi = t4;

    // 0x1427df5f1: mov r11, r9
    r11 = v3474;

    // 0x1427df5ff: add r9, r11
    r9 = v3530;

    // 0x1427df602: add r9, r10
    r9 = v3492;

    // 0x1427df605: mov r10, r9
    r10 = v3542;

    // 0x1427df613: mov rcx, r9
    rcx = v3542;

    // 0x1427df675: mov r15, rax
    r15 = v3451;

    // 0x1427df681: mov r10, r9
    r10 = v3542;

    // 0x1427df68c: mov r11, r10
    r11 = v3779;

    // 0x1427df692: add r11, r11
    r11 = v3788;

    // 0x1427df699: mov rbx, rcx
    rbx = v3803;

    // 0x1427df69c: sub rcx, r11
    rcx = v3803;

    // 0x1427df69f: mov r11, r9
    r11 = v3542;

    // 0x1427df6a6: mov r14, r10
    r14 = v3779;

    // 0x1427df6a9: mov rax, r10
    rax = v3779;

    // 0x1427df6de: or rax, rcx
    rax = v3888;

    // 0x1427df6ea: mov rsi, r9
    rsi = v3925;

    // 0x1427df6fc: add rdx, rsi
    rdx = v3949;

    // 0x1427df71c: add rdx, r9
    rdx = v3998;

    // 0x1427df71f: add rdx, rax
    rdx = v3976;

    // 0x1427df726: add rdx, r12
    rdx = v3358;

    // 0x1427df729: mov rax, qword ptr [rbp - 0x10]
    rax = v3319;

    // 0x1427df731: mov rax, qword ptr [rbp - 0x60]
    rax = v2811;

    // 0x1427df735: mov rdx, rax
    rdx = v4057;

    // 0x1427df738: mov rcx, r10
    rcx = v3842;

    // 0x1427df73b: and rdx, r10
    rdx = t5;

    // 0x1427df73e: lea r10, [rax + 8]
    r10 = t6;

    // 0x1427df742: and r10, rcx
    r10 = t7;

    // 0x1427df745: shr rax, 0x23
    rax = t8;

    // 0x1427df753: mov edx, eax
    rdx = t9;

    // 0x1427df755: adc edx, 0
    rdx = t10;

    // 0x1427df758: shl rdx, 0x23
    rdx = t11;

    // 0x1427df763: sub r10, rsi
    r10 = t12;

    // 0x1427df766: add r10, rdx
    r10 = t13;

    // 0x1427df776: mov rax, qword ptr [rbp - 8]
    rax = v2961;

    // 0x1427df79f: sub rdi, r8
    rdi = v4184;

    // 0x1427df7a2: mov rdx, r8
    rdx = v4171;

    // 0x1427df7b2: mov r14, rax
    r14 = v4204;

    // 0x1427df7bf: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t14;

    // 0x1427df7c7: mov ebx, edi
    rbx = t15;

    // 0x1427df7ce: lea eax, [rdi + r12]
    rax = t16;

    // 0x1427df7d2: mov r15d, eax
    r15 = t16;

    // 0x1427df7d5: sub eax, ebx
    rax = t16;

    // 0x1427df7d7: mov rcx, rax
    rcx = v4243;

    // 0x1427df7de: mov r9, r12
    r9 = v3358;

    // 0x1427df7e5: mov r8, rdi
    r8 = v4216;

    // 0x1427df7e8: shr r8, 0x1a
    r8 = t17;

    // 0x1427df7f7: add rdx, rsi
    rdx = v4124;

    // 0x1427df816: and r15d, eax
    r15 = t18;

    // 0x1427df819: mov edx, ecx
    rdx = t16;

    // 0x1427df81b: and edx, eax
    rdx = t19;

    // 0x1427df81d: mov r14, r12
    r14 = v3358;

    // 0x1427df824: mov r11, rdi
    r11 = v4216;

    // 0x1427df827: shr r11, 0x1b
    r11 = t20;

    // 0x1427df82b: lea ecx, [r11 + r14]
    rcx = t21;

    // 0x1427df838: seta r9b
    r9 = t22;

    // 0x1427df848: mov rsi, rdi
    rsi = v4216;

    // 0x1427df84b: shr rdi, 0x35
    rdi = t23;

    // 0x1427df84f: mov r15, r12
    r15 = v3358;

    // 0x1427df859: add ecx, r9d
    rcx = t24;

    // 0x1427df85c: mov r13d, ecx
    r13 = t24;

    // 0x1427df85f: and r13d, eax
    r13 = t25;

    // 0x1427df862: sub ecx, r8d
    rcx = t24;

    // 0x1427df865: sub ecx, ebx
    rcx = t24;

    // 0x1427df86b: mov r12d, ecx
    r12 = t24;

    // 0x1427df86e: and r12d, eax
    r12 = t26;

    // 0x1427df875: shl rcx, 0x1b
    rcx = t27;

    // 0x1427df87d: shr rsi, 0x36
    rsi = t28;

    // 0x1427df886: seta al
    rax = t29;

    // 0x1427df889: add r11d, r9d
    r11 = t30;

    // 0x1427df896: sete r14b
    r14 = t31;

    // 0x1427df89a: and r14d, r9d
    r14 = t32;

    // 0x1427df89d: or r14d, eax
    r14 = t33;

    // 0x1427df8c5: mov rax, rsi
    rax = v4542;

    // 0x1427df8c8: add eax, r15d
    rax = t34;

    // 0x1427df8cb: add eax, r14d
    rax = t35;

    // 0x1427df8ce: sub eax, r9d
    rax = t35;

    // 0x1427df8d8: lea r13, [rdx + rcx]
    r13 = t36;

    // 0x1427df8dc: shl rax, 0x36
    rax = t37;

    // 0x1427df8ea: and r13, rcx
    r13 = t38;

    // 0x1427df8ed: or r13, rax
    r13 = t39;

    // 0x1427df8f7: mov r9, qword ptr [r10 + rax]
    r9 = v4036;

    // 0x1427df909: imul rcx, qword ptr [rbp - 0x148]
    rcx = t40;

    // 0x1427df911: mov rax, r9
    rax = v4744;

    // 0x1427df917: add rax, rax
    rax = v4756;

    // 0x1427df91a: lea rdi, [r9 + rcx]
    rdi = v4750;

    // 0x1427df91e: mov r11, rdi
    r11 = v4771;

    // 0x1427df921: sub rdi, rax
    rdi = v4771;

    // 0x1427df924: mov rax, r9
    rax = v4744;

    // 0x1427df927: mov rbx, r9
    rbx = v4744;

    // 0x1427df92e: mov r8, rcx
    r8 = v4750;

    // 0x1427df931: shr rcx, 0x22
    rcx = t41;

    // 0x1427df945: and r11, r12
    r11 = t42;

    // 0x1427df94c: shr r8, 0x23
    r8 = t43;

    // 0x1427df953: adc r8d, ebx
    r8 = t44;

    // 0x1427df956: and rdi, r12
    rdi = t45;

    // 0x1427df95c: sbb r8d, ecx
    r8 = t44;

    // 0x1427df95f: shl r8, 0x23
    r8 = t46;

    // 0x1427df963: or r8, rdi
    r8 = t47;

    // 0x1427df966: mov edi, r8d
    rdi = t48;

    // 0x1427df96c: shr r8, cl
    r8 = t49;

    // 0x1427df96f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3486;

    // 0x1427df973: imul r8, rdx
    r8 = t50;

    // 0x1427df977: shl r8, cl
    r8 = t51;

    // 0x1427df97a: mov rax, rdi
    rax = v4895;

    // 0x1427df97d: imul rax, rdx
    rax = t52;

    // 0x1427df981: mov r15, qword ptr [rbp - 0x20]
    r15 = v3499;

    // 0x1427df985: imul rdi, r15
    rdi = t53;

    // 0x1427df98b: shl rdi, cl
    rdi = t54;

    // 0x1427df98e: add rdi, rax
    rdi = t55;

    // 0x1427df991: add rdi, r8
    rdi = t56;

    // 0x1427df994: mov rax, rdi
    rax = v4948;

    // 0x1427df997: shr rax, 0x3c
    rax = t57;

    // 0x1427df99b: mov r8d, eax
    r8 = t58;

    // 0x1427df99e: and r8b, 7
    r8 = t59;

    // 0x1427df9a2: mov rcx, rdi
    rcx = v4948;

    // 0x1427df9a5: shr rcx, 0x3f
    rcx = t60;

    // 0x1427df9a9: dec al
    rax = t61;

    // 0x1427df9ab: and al, 7
    rax = t62;

    // 0x1427df9af: setne r9b
    r9 = t63;

    // 0x1427df9b3: add cl, r9b
    rcx = t64;

    // 0x1427df9b9: seta al
    rax = t65;

    // 0x1427df9bc: mov ebx, ecx
    rbx = t66;

    // 0x1427df9be: sub bl, al
    rbx = t67;

    // 0x1427df9c0: mov r11d, ebx
    r11 = t68;

    // 0x1427df9c3: shl bl, 3
    rbx = t69;

    // 0x1427df9c6: or bl, r8b
    rbx = t70;

    // 0x1427df9c9: and r11b, 7
    r11 = t71;

    // 0x1427df9cd: lea r8d, [rcx - 1]
    r8 = t72;

    // 0x1427df9d1: and r8b, 7
    r8 = t73;

    // 0x1427df9d9: setne r14b
    r14 = t74;

    // 0x1427df9df: sete cl
    rcx = t75;

    // 0x1427df9e2: and cl, r9b
    rcx = t76;

    // 0x1427df9e5: or cl, r14b
    rcx = t77;

    // 0x1427df9eb: seta r8b
    r8 = t78;

    // 0x1427df9ef: or r8b, al
    r8 = t79;

    // 0x1427df9f2: sub cl, r8b
    rcx = t80;

    // 0x1427df9f5: shl cl, 6
    rcx = t81;

    // 0x1427df9f8: and bl, 0x3f
    rbx = t82;

    // 0x1427df9fb: or bl, cl
    rbx = t83;

    // 0x1427df9fd: mov r8, rdi
    r8 = v4948;

    // 0x1427dfa00: mov r14b, byte ptr [rbp - 0x50]
    r14 = t84;

    // 0x1427dfa04: mov ecx, r14d
    rcx = t85;

    // 0x1427dfa07: shr r8, cl
    r8 = t86;

    // 0x1427dfa0a: mov ecx, ebx
    rcx = t87;

    // 0x1427dfa0c: shr r8, cl
    r8 = t88;

    // 0x1427dfa0f: mov rax, r8
    rax = v5167;

    // 0x1427dfa12: and rax, rdi
    rax = t89;

    // 0x1427dfa15: add rax, rax
    rax = t90;

    // 0x1427dfa18: lea rcx, [r8 + rdi]
    rcx = t91;

    // 0x1427dfa1c: mov r9, rcx
    r9 = v5191;

    // 0x1427dfa1f: sub rcx, rax
    rcx = t92;

    // 0x1427dfa22: mov rax, rdi
    rax = v4948;

    // 0x1427dfa25: shr rdi, 0x22
    rdi = t93;

    // 0x1427dfa29: mov r11, r8
    r11 = v5167;

    // 0x1427dfa2c: mov rbx, r8
    rbx = v5167;

    // 0x1427dfa2f: shr r8, 0x22
    r8 = t94;

    // 0x1427dfa33: and edi, r8d
    rdi = t95;

    // 0x1427dfa36: and r11, r12
    r11 = t96;

    // 0x1427dfa39: and r9, r12
    r9 = t97;

    // 0x1427dfa3c: shr rax, 0x23
    rax = t98;

    // 0x1427dfa40: shr rbx, 0x23
    rbx = t99;

    // 0x1427dfa47: adc ebx, eax
    rbx = t100;

    // 0x1427dfa49: and rcx, r12
    rcx = t101;

    // 0x1427dfa4f: sbb ebx, edi
    rbx = t102;

    // 0x1427dfa51: shl rbx, 0x23
    rbx = t103;

    // 0x1427dfa55: or rbx, rcx
    rbx = t104;

    // 0x1427dfa58: mov edi, ebx
    rdi = t105;

    // 0x1427dfa5a: mov rax, rdi
    rax = v5315;

    // 0x1427dfa5d: imul rax, rdx
    rax = t106;

    // 0x1427dfa6a: shr rbx, cl
    rbx = t107;

    // 0x1427dfa6d: imul rbx, rdx
    rbx = t108;

    // 0x1427dfa71: shl rbx, cl
    rbx = t109;

    // 0x1427dfa7b: sub rax, r13
    rax = t110;

    // 0x1427dfa7e: imul rdi, r15
    rdi = t111;

    // 0x1427dfa82: shl rdi, cl
    rdi = t112;

    // 0x1427dfa8c: add rax, rdi
    rax = t113;

    // 0x1427dfa8f: add rax, rbx
    rax = t114;

    // 0x1427dfa92: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2885;

    // 0x1427dfa9a: add rax, r13
    rax = v4735;

    // 0x1427dfa9d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4304;

    // 0x1427dfaa4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4323;

    // 0x1427dfaaf: mov rax, qword ptr [rbp - 0x60]
    rax = v2811;

    // 0x1427dfab3: lea rcx, [rax + 0x10]
    rcx = t115;

    // 0x1427dfab7: and rcx, r12
    rcx = t116;

    // 0x1427dfabe: mov rax, qword ptr [rbp - 0x88]
    rax = v4079;

    // 0x1427dfac5: adc eax, 0
    rax = t117;

    // 0x1427dfac8: shl rax, 0x23
    rax = t118;

    // 0x1427dfad3: sub rcx, rdi
    rcx = t119;

    // 0x1427dfad6: add rcx, rax
    rcx = t120;

    // 0x1427dfae3: mov r9, qword ptr [rbp - 0x18]
    r9 = v2805;

    // 0x1427dfaea: mov r11, qword ptr [rbp - 8]
    r11 = v2961;

    // 0x1427dfb12: mov rax, rdi
    rax = v5477;

    // 0x1427dfb15: mov rdi, qword ptr [rcx + rdi]
    rdi = v5417;

    // 0x1427dfb19: mov r12, qword ptr [rbp - 0x40]
    r12 = v2946;

    // 0x1427dfb21: add rax, rdx
    rax = v5547;

    // 0x1427dfb28: sub r8, rdx
    r8 = v5535;

    // 0x1427dfb45: imul rcx, qword ptr [rbp - 0x150]
    rcx = t121;

    // 0x1427dfb4d: mov rdx, rdi
    rdx = v5549;

    // 0x1427dfb50: and rdx, rcx
    rdx = t122;

    // 0x1427dfb53: add rdx, rdx
    rdx = t123;

    // 0x1427dfb56: lea r8, [rdi + rcx]
    r8 = t124;

    // 0x1427dfb5a: mov r9, r8
    r9 = v5624;

    // 0x1427dfb5d: sub r8, rdx
    r8 = t125;

    // 0x1427dfb60: mov r10, rdi
    r10 = v5549;

    // 0x1427dfb63: shr rdi, 0x22
    rdi = t126;

    // 0x1427dfb67: mov r11, rcx
    r11 = v5603;

    // 0x1427dfb6a: mov rdx, rcx
    rdx = v5603;

    // 0x1427dfb6d: shr rcx, 0x22
    rcx = t127;

    // 0x1427dfb71: and ecx, edi
    rcx = t128;

    // 0x1427dfb81: and r11, rdi
    r11 = t129;

    // 0x1427dfb84: and r9, rdi
    r9 = t130;

    // 0x1427dfb87: shr r10, 0x23
    r10 = t131;

    // 0x1427dfb8b: shr rdx, 0x23
    rdx = t132;

    // 0x1427dfb92: adc edx, r10d
    rdx = t133;

    // 0x1427dfb95: and r8, rdi
    r8 = t134;

    // 0x1427dfb9b: sbb edx, ecx
    rdx = t135;

    // 0x1427dfb9d: shl rdx, 0x23
    rdx = t136;

    // 0x1427dfba1: or rdx, r8
    rdx = t137;

    // 0x1427dfba4: mov edi, edx
    rdi = t138;

    // 0x1427dfba6: mov r8, rdi
    r8 = v5754;

    // 0x1427dfba9: imul rdi, r15
    rdi = t139;

    // 0x1427dfbaf: shl rdi, cl
    rdi = t140;

    // 0x1427dfbb2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3486;

    // 0x1427dfbb6: imul r8, rsi
    r8 = t141;

    // 0x1427dfbba: add rdi, r8
    rdi = t142;

    // 0x1427dfbbd: shr rdx, cl
    rdx = t143;

    // 0x1427dfbc0: imul rdx, rsi
    rdx = t144;

    // 0x1427dfbc4: shl rdx, cl
    rdx = t145;

    // 0x1427dfbc7: add rdx, rdi
    rdx = t146;

    // 0x1427dfbca: mov rdi, rdx
    rdi = v5803;

    // 0x1427dfbcd: shr rdi, 0x3c
    rdi = t147;

    // 0x1427dfbd1: mov r8d, edi
    r8 = t148;

    // 0x1427dfbd4: and r8b, 7
    r8 = t149;

    // 0x1427dfbd8: mov rcx, rdx
    rcx = v5803;

    // 0x1427dfbdb: shr rcx, 0x3f
    rcx = t150;

    // 0x1427dfbdf: dec dil
    rdi = t151;

    // 0x1427dfbe2: and dil, 7
    rdi = t152;

    // 0x1427dfbea: setne r9b
    r9 = t153;

    // 0x1427dfbee: add cl, r9b
    rcx = t154;

    // 0x1427dfbf4: seta dil
    rdi = t155;

    // 0x1427dfbf8: mov ebx, ecx
    rbx = t156;

    // 0x1427dfbfa: sub bl, dil
    rbx = t157;

    // 0x1427dfbfd: mov r10d, ebx
    r10 = t158;

    // 0x1427dfc00: shl bl, 3
    rbx = t159;

    // 0x1427dfc03: or bl, r8b
    rbx = t160;

    // 0x1427dfc06: and r10b, 7
    r10 = t161;

    // 0x1427dfc0c: sete r8b
    r8 = t162;

    // 0x1427dfc10: and r8b, r9b
    r8 = t163;

    // 0x1427dfc13: dec cl
    rcx = t164;

    // 0x1427dfc15: and cl, 7
    rcx = t165;

    // 0x1427dfc1b: setne r9b
    r9 = t166;

    // 0x1427dfc1f: or r9b, r8b
    r9 = t167;

    // 0x1427dfc25: seta cl
    rcx = t168;

    // 0x1427dfc28: or cl, dil
    rcx = t169;

    // 0x1427dfc2b: sub r9b, cl
    r9 = t170;

    // 0x1427dfc2e: shl r9b, 6
    r9 = t171;

    // 0x1427dfc32: and bl, 0x3f
    rbx = t172;

    // 0x1427dfc35: or bl, r9b
    rbx = t173;

    // 0x1427dfc38: mov rdi, rdx
    rdi = v5803;

    // 0x1427dfc3b: mov ecx, r14d
    rcx = t174;

    // 0x1427dfc3e: shr rdi, cl
    rdi = t175;

    // 0x1427dfc41: mov ecx, ebx
    rcx = t176;

    // 0x1427dfc43: shr rdi, cl
    rdi = t177;

    // 0x1427dfc46: mov r8, rdi
    r8 = v6024;

    // 0x1427dfc49: and r8, rdx
    r8 = t178;

    // 0x1427dfc4c: add r8, r8
    r8 = t179;

    // 0x1427dfc4f: lea rcx, [rdi + rdx]
    rcx = t180;

    // 0x1427dfc53: mov r9, rcx
    r9 = v6048;

    // 0x1427dfc56: sub rcx, r8
    rcx = t181;

    // 0x1427dfc59: mov r8, rdx
    r8 = v5803;

    // 0x1427dfc5c: shr rdx, 0x22
    rdx = t182;

    // 0x1427dfc60: mov r10, rdi
    r10 = v6024;

    // 0x1427dfc63: mov r11, rdi
    r11 = v6024;

    // 0x1427dfc66: shr rdi, 0x22
    rdi = t183;

    // 0x1427dfc6a: and edx, edi
    rdx = t184;

    // 0x1427dfc76: and r10, rbx
    r10 = t185;

    // 0x1427dfc79: and r9, rbx
    r9 = t186;

    // 0x1427dfc7c: shr r8, 0x23
    r8 = t187;

    // 0x1427dfc80: shr r11, 0x23
    r11 = t188;

    // 0x1427dfc87: adc r11d, r8d
    r11 = t189;

    // 0x1427dfc8a: and rcx, rbx
    rcx = t190;

    // 0x1427dfc90: sbb r11d, edx
    r11 = t191;

    // 0x1427dfc93: shl r11, 0x23
    r11 = t192;

    // 0x1427dfc97: or r11, rcx
    r11 = t193;

    // 0x1427dfca4: mov r14, qword ptr [rbp - 0x18]
    r14 = v2805;

    // 0x1427dfcb8: mov edi, r11d
    rdi = t194;

    // 0x1427dfcbb: mov r8, rdi
    r8 = v6195;

    // 0x1427dfcbe: imul rdi, r15
    rdi = t195;

    // 0x1427dfcc5: shl rdi, cl
    rdi = t196;

    // 0x1427dfcc8: mov r9, rdi
    r9 = v6205;

    // 0x1427dfcd5: shr r11, cl
    r11 = t197;

    // 0x1427dfce5: mov r10, qword ptr [rbp - 0x80]
    r10 = v2887;

    // 0x1427dfcec: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3111;

    // 0x1427dfcf9: imul r8, rsi
    r8 = t198;

    // 0x1427dfd04: imul r11, rsi
    r11 = t199;

    // 0x1427dfd0b: shl r11, cl
    r11 = t200;

    // 0x1427dfd15: mov rcx, r8
    rcx = v6271;

    // 0x1427dfd1f: sub rcx, r13
    rcx = t201;

    // 0x1427dfd22: add rcx, r9
    rcx = t202;

    // 0x1427dfd25: add rcx, r11
    rcx = t203;

    // 0x1427dfd28: mov r11, qword ptr [rbp - 0x30]
    r11 = v2885;

    // 0x1427dfd30: add rcx, r13
    rcx = v4735;

    // 0x1427dfd37: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2811;

    // 0x1427dfd3b: lea r8, [rsi + 0x18]
    r8 = t204;

    // 0x1427dfd3f: and r8, rbx
    r8 = t205;

    // 0x1427dfd46: mov r9, qword ptr [rbp - 0x88]
    r9 = v4079;

    // 0x1427dfd4d: adc r9d, 0
    r9 = t206;

    // 0x1427dfd51: mov rsi, qword ptr [rbp - 8]
    rsi = v5557;

    // 0x1427dfd59: shl r9, 0x23
    r9 = t207;

    // 0x1427dfd5d: sub r8, rdi
    r8 = t208;

    // 0x1427dfd60: add r8, r9
    r8 = t209;

    // 0x1427dfd63: sub r8, rdx
    r8 = v6423;

    // 0x1427dfd70: add rax, r8
    rax = t210;

    // 0x1427dfd73: add rdx, rdi
    rdx = v6245;

    // 0x1427dfd7a: add rdx, rax
    rdx = v6449;

    // 0x1427dfe05: mov rsi, r15
    rsi = v6573;

    // 0x1427dfe0b: mov r13, rdx
    r13 = v6471;

    // 0x1427dfe11: mov rbx, r13
    rbx = v6590;

    // 0x1427dfe18: mov r9, rsi
    r9 = v6581;

    // 0x1427dfe1b: mov r14, r15
    r14 = v6573;

    // 0x1427dfe25: mov rcx, r13
    rcx = v6590;

    // 0x1427dfe33: mov r10, rcx
    r10 = v6623;

    // 0x1427dfe3a: add r10, rbx
    r10 = v6599;

    // 0x1427dfe3d: mov rsi, rdx
    rsi = v6471;

    // 0x1427dfe40: mov r11, rdx
    r11 = v6471;

    // 0x1427dfe51: mov r8, rsi
    r8 = v6677;

    // 0x1427dfe58: mov rdx, r9
    rdx = v6603;

    // 0x1427dfe5f: mov r9, r8
    r9 = v6686;

    // 0x1427dfe66: add r9, r10
    r9 = v6647;

    // 0x1427dfe76: mov r12, r9
    r12 = v6712;

    // 0x1427dfeb5: add r13, r11
    r13 = v6762;

    // 0x1427dfeb8: add r13, rsi
    r13 = v6751;

    // 0x1427dfebb: add r13, r8
    r13 = v6766;

    // 0x1427dfebe: add r13, rcx
    r13 = v6795;

    // 0x1427dfee0: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x1427dfeec: mov r8, r13
    r8 = v6859;

    // 0x1427dfef3: or r8, r12
    r8 = v6731;

    // 0x1427dff15: mov rax, r12
    rax = v6731;

    // 0x1427dff24: mov r9, rax
    r9 = v7020;

    // 0x1427dff34: mov r11, r8
    r11 = v6968;

    // 0x1427dff48: mov rcx, r8
    rcx = v6968;

    // 0x1427dff8c: or r10, rsi
    r10 = v7200;

    // 0x1427dff8f: mov r14, r10
    r14 = v7207;

    // 0x1427dffa1: mov r15, r14
    r15 = v7218;

    // 0x1427dffa4: mov rax, qword ptr [rbp - 8]
    rax = v6603;

    // 0x1427dffac: mov rdi, r10
    rdi = v7232;

    // 0x1427dffb3: mov rax, rdi
    rax = v7249;

    // 0x1427dffba: mov rdx, r14
    rdx = v7218;

    // 0x1427dffbd: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6614;

    // 0x1427dffc8: mov rsi, rdx
    rsi = v7266;

    // 0x1427dffcf: add rsi, r15
    rsi = v7243;

    // 0x1427dffd2: mov r9, rsi
    r9 = v7279;

    // 0x1427dffd5: add rsi, rax
    rsi = v7255;

    // 0x1427e0004: mov rax, qword ptr [rbp - 0x10]
    rax = v4243;

    // 0x1427e0008: sub eax, esi
    rax = t16;

    // 0x1427e000c: and eax, ecx
    rax = t211;

    // 0x1427e002e: mov rax, qword ptr [rbp - 0x100]
    rax = v6773;

    // 0x1427e0039: mov rcx, rbx
    rcx = v7264;

    // 0x1427e004e: mov rax, r12
    rax = v7338;

    // 0x1427e0069: mov rcx, r8
    rcx = v6968;

    // 0x1427e009c: mov r10, qword ptr [rbp - 0x68]
    r10 = v7086;

    // 0x1427e00fd: mov rdi, qword ptr [rbp - 8]
    rdi = v6603;

    // 0x1427e0120: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4492;

    // 0x1427e0124: add ecx, edx
    rcx = t24;

    // 0x1427e012c: and r10d, ecx
    r10 = t212;

    // 0x1427e012f: shl rcx, 0x1b
    rcx = t213;

    // 0x1427e0133: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7364;

    // 0x1427e0137: or rbx, rcx
    rbx = t214;

    // 0x1427e0170: add ecx, dword ptr [rbp - 0xa0]
    rcx = t35;

    // 0x1427e0176: sub ecx, esi
    rcx = t35;

    // 0x1427e0182: and rbx, rax
    rbx = t215;

    // 0x1427e0185: shl rcx, 0x36
    rcx = t216;

    // 0x1427e0189: or rbx, rcx
    rbx = t217;

    // 0x1427e0196: mov rsi, rbx
    rsi = v7979;

    // 0x1427e0199: xor rsi, rax
    rsi = t218;

    // 0x1427e019c: imul rsi, rax
    rsi = t219;

    // 0x1427e01a0: mov rcx, rsi
    rcx = v7997;

    // 0x1427e01a3: shr rcx, 0x3c
    rcx = t220;

    // 0x1427e01a7: mov rdx, rsi
    rdx = v7997;

    // 0x1427e01aa: shr rdx, 0x20
    rdx = t221;

    // 0x1427e01ae: shr rdx, cl
    rdx = t222;

    // 0x1427e01b1: xor rdx, rsi
    rdx = t223;

    // 0x1427e01b4: imul rdx, rax
    rdx = t224;

    // 0x1427e01c2: mov rsi, rbx
    rsi = v7979;

    // 0x1427e01c5: xor rsi, rax
    rsi = t225;

    // 0x1427e01c8: imul rsi, rax
    rsi = t226;

    // 0x1427e01cc: mov rcx, rsi
    rcx = v8048;

    // 0x1427e01cf: shr rcx, 0x3c
    rcx = t227;

    // 0x1427e01d3: mov rdi, rsi
    rdi = v8048;

    // 0x1427e01d6: shr rdi, 0x20
    rdi = t228;

    // 0x1427e01da: shr rdi, cl
    rdi = t229;

    // 0x1427e01dd: xor rdi, rsi
    rdi = t230;

    // 0x1427e01e0: imul rdi, rax
    rdi = t231;

    // 0x1427e01e4: xor rdx, rdi
    rdx = t232;

    // 0x1427e01f6: sete al
    rax = t233;

    // 0x1427e020b: mov rsi, rbx
    rsi = v7979;

    // 0x1427e020e: xor rsi, rdx
    rsi = t234;

    // 0x1427e0211: imul rsi, rdx
    rsi = t235;

    // 0x1427e0215: mov rcx, rsi
    rcx = v8140;

    // 0x1427e0218: shr rcx, 0x3c
    rcx = t236;

    // 0x1427e021c: mov r8, rsi
    r8 = v8140;

    // 0x1427e021f: shr r8, 0x20
    r8 = t237;

    // 0x1427e0223: shr r8, cl
    r8 = t238;

    // 0x1427e0226: xor r8, rsi
    r8 = t239;

    // 0x1427e0229: imul r8, rdx
    r8 = t240;

    // 0x1427e022d: and eax, dword ptr [rbp - 0xa8]
    rax = t241;

    // 0x1427e0233: xor r8, rdi
    r8 = t242;

    // 0x1427e0249: sete dl
    rdx = t243;

    // 0x1427e025a: mov r8, rbx
    r8 = v7979;

    // 0x1427e025d: xor r8, rsi
    r8 = t244;

    // 0x1427e0260: imul r8, rsi
    r8 = t245;

    // 0x1427e0264: mov rcx, r8
    rcx = v8240;

    // 0x1427e0267: shr rcx, 0x3c
    rcx = t246;

    // 0x1427e026b: mov r9, r8
    r9 = v8240;

    // 0x1427e026e: shr r9, 0x20
    r9 = t247;

    // 0x1427e0272: shr r9, cl
    r9 = t248;

    // 0x1427e0275: xor r9, r8
    r9 = t249;

    // 0x1427e0278: imul r9, rsi
    r9 = t250;

    // 0x1427e027c: xor r9, rdi
    r9 = t251;

    // 0x1427e0291: sete cl
    rcx = t252;

    // 0x1427e029b: and ecx, edx
    rcx = t253;

    // 0x1427e029d: and ecx, eax
    rcx = t254;

    // 0x1427e029f: mov rdx, rcx
    rdx = v8314;

    // 0x1427e02a6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6534;

    // 0x1427e02aa: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6475;

    // 0x1427e02c1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6513;

    // 0x1427e02c8: imul rcx, rdx
    rcx = t255;

    // 0x1427e02cc: add rax, rcx
    rax = t256;

    // 0x1427e02cf: mov r11, qword ptr [rbp - 0x40]
    r11 = v2946;

    // 0x1427e02e1: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x1427e02eb: sub rcx, rax
    rcx = v8387;

    // 0x1427e02fb: mov rcx, rsi
    rcx = v8334;

    // 0x1427e0302: add rcx, rax
    rcx = v8415;

    // 0x1427e030a: add rcx, rdx
    rcx = v8423;

    // 0x1427e0311: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6471;

    // 0x1427e0320: mov rdx, rax
    rdx = v8456;

    // 0x1427e0323: or rdx, rcx
    rdx = v8458;

    // 0x1427e0329: add rdx, rax
    rdx = v8469;

    // 0x1427e0333: add rax, rcx
    rax = v8458;

    // 0x1427e0356: or rax, rsi
    rax = v8543;

    // 0x1427e036d: sub rcx, rax
    rcx = v8566;

    // 0x1427e0370: mov r10, rax
    r10 = v8550;

    // 0x1427e0394: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t257;

    // 0x1427e039c: mov rdx, r13
    rdx = v8454;

    // 0x1427e03a2: add rdx, rdx
    rdx = v8620;

    // 0x1427e03a5: lea rsi, [rcx + r13]
    rsi = v8614;

    // 0x1427e03a9: mov r9, rsi
    r9 = v8635;

    // 0x1427e03ac: sub rsi, rdx
    rsi = v8635;

    // 0x1427e03af: mov rdx, r13
    rdx = v8454;

    // 0x1427e03b6: mov r8, rcx
    r8 = v8614;

    // 0x1427e03b9: shr rcx, 0x22
    rcx = t258;

    // 0x1427e03bf: mov rdx, r10
    rdx = v8582;

    // 0x1427e03cd: sub rdx, rax
    rdx = v8674;

    // 0x1427e03d0: add rax, r10
    rax = v8582;

    // 0x1427e03d3: mov r10, r13
    r10 = v8454;

    // 0x1427e03e3: and r9, rbx
    r9 = t259;

    // 0x1427e03e6: mov r11, r13
    r11 = v8454;

    // 0x1427e03ed: shr r8, 0x23
    r8 = t260;

    // 0x1427e03f4: adc r8d, r11d
    r8 = t261;

    // 0x1427e03f7: and rsi, rbx
    rsi = t262;

    // 0x1427e03fd: sbb r8d, ecx
    r8 = t261;

    // 0x1427e0400: shl r8, 0x23
    r8 = t263;

    // 0x1427e0404: or r8, rsi
    r8 = t264;

    // 0x1427e0407: mov esi, r8d
    rsi = t265;

    // 0x1427e040a: mov r9, rsi
    r9 = v8802;

    // 0x1427e040d: mov r15, qword ptr [rbp - 0x20]
    r15 = v3499;

    // 0x1427e0411: imul rsi, r15
    rsi = t266;

    // 0x1427e0418: shl rsi, cl
    rsi = t267;

    // 0x1427e041b: shr r8, cl
    r8 = t268;

    // 0x1427e041e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3486;

    // 0x1427e0422: imul r9, r10
    r9 = t269;

    // 0x1427e0426: add rsi, r9
    rsi = t270;

    // 0x1427e0429: imul r8, r10
    r8 = t271;

    // 0x1427e042f: shl r8, cl
    r8 = t272;

    // 0x1427e0432: add r8, rsi
    r8 = t273;

    // 0x1427e0435: mov rsi, r8
    rsi = v8855;

    // 0x1427e0438: shr rsi, 0x3c
    rsi = t274;

    // 0x1427e043c: mov rcx, r8
    rcx = v8855;

    // 0x1427e043f: shr rcx, 0x3f
    rcx = t275;

    // 0x1427e0443: shl cl, 3
    rcx = t276;

    // 0x1427e0446: and sil, 7
    rsi = t277;

    // 0x1427e044a: or sil, cl
    rsi = t278;

    // 0x1427e044d: mov r9, r8
    r9 = v8855;

    // 0x1427e0450: mov cl, byte ptr [rbp - 0x50]
    rcx = t279;

    // 0x1427e0453: shr r9, cl
    r9 = t280;

    // 0x1427e0456: mov ecx, esi
    rcx = t281;

    // 0x1427e0458: shr r9, cl
    r9 = t282;

    // 0x1427e045b: mov rsi, r9
    rsi = v8916;

    // 0x1427e045e: and rsi, r8
    rsi = t283;

    // 0x1427e0461: add rsi, rsi
    rsi = t284;

    // 0x1427e0464: lea rcx, [r9 + r8]
    rcx = t285;

    // 0x1427e0468: mov r11, rcx
    r11 = v8940;

    // 0x1427e046b: sub rcx, rsi
    rcx = t286;

    // 0x1427e046e: mov rsi, r8
    rsi = v8855;

    // 0x1427e0471: mov r14, r8
    r14 = v8855;

    // 0x1427e0474: shr r8, 0x22
    r8 = t287;

    // 0x1427e0478: mov r12, r9
    r12 = v8916;

    // 0x1427e047b: shr r9, 0x22
    r9 = t288;

    // 0x1427e047f: and r8d, r9d
    r8 = t289;

    // 0x1427e0482: and rsi, rbx
    rsi = t290;

    // 0x1427e0485: and r11, rbx
    r11 = t291;

    // 0x1427e0488: shr r14, 0x23
    r14 = t292;

    // 0x1427e048c: shr r12, 0x23
    r12 = t293;

    // 0x1427e0493: adc r12d, r14d
    r12 = t294;

    // 0x1427e0496: and rcx, rbx
    rcx = t295;

    // 0x1427e049c: sbb r12d, r8d
    r12 = t296;

    // 0x1427e049f: shl r12, 0x23
    r12 = t297;

    // 0x1427e04a3: or r12, rcx
    r12 = t298;

    // 0x1427e04a6: mov ecx, r12d
    rcx = t299;

    // 0x1427e04a9: imul r15, rcx
    r15 = t300;

    // 0x1427e04ad: mov r8, rcx
    r8 = v9064;

    // 0x1427e04b2: shl r15, cl
    r15 = t301;

    // 0x1427e04b9: shr r12, cl
    r12 = t302;

    // 0x1427e04bc: imul r8, r10
    r8 = t303;

    // 0x1427e04c4: imul r12, r10
    r12 = t304;

    // 0x1427e04c8: add rdx, r8
    rdx = v9099;

    // 0x1427e04cb: add rdx, r15
    rdx = t305;

    // 0x1427e04ce: shl r12, cl
    r12 = t306;

    // 0x1427e04d8: add rdx, r12
    rdx = t307;

    // 0x1427e04e0: add rdx, rax
    rdx = v8705;

    // 0x1427e04ed: mov r8, r13
    r8 = v8454;

    // 0x1427e04f0: xor r8, rax
    r8 = v9172;

    // 0x1427e04f7: mov rcx, r8
    rcx = v9183;

    // 0x1427e04fe: mov rsi, r8
    rsi = v9183;

    // 0x1427e0512: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8435;

    // 0x1427e052b: mov r8, r13
    r8 = v8454;

    // 0x1427e052e: xor r8, rax
    r8 = v9238;

    // 0x1427e0535: mov rcx, r8
    rcx = v9249;

    // 0x1427e053c: mov rdx, r8
    rdx = v9249;

    // 0x1427e0567: mov r9, r13
    r9 = v8454;

    // 0x1427e056a: xor r9, r8
    r9 = v9306;

    // 0x1427e0571: mov rcx, r9
    rcx = v9317;

    // 0x1427e0578: mov rsi, r9
    rsi = v9317;

    // 0x1427e0596: mov r9, r13
    r9 = v8454;

    // 0x1427e0599: xor r9, r8
    r9 = v9364;

    // 0x1427e05a0: mov rcx, r9
    rcx = v9375;

    // 0x1427e05a7: mov r11, r9
    r11 = v9375;

    // 0x1427e05e8: xor r13, r8
    r13 = v9456;

    // 0x1427e05ef: mov rcx, r13
    rcx = v9465;

    // 0x1427e05f6: mov r9, r13
    r9 = v9465;

    // 0x1427e0622: mov r12, qword ptr [rbp - 0x18]
    r12 = v2805;

    // 0x1427e0629: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2946;

    // 0x1427e063d: sub r10, rdx
    r10 = v9566;

    // 0x1427e0644: add r10, rdx
    r10 = v9538;

    // 0x1427e0651: mov rax, qword ptr [rbp - 0x10]
    rax = v7979;

    // 0x1427e0655: xor rax, rdx
    rax = t308;

    // 0x1427e0658: imul rax, rdx
    rax = t309;

    // 0x1427e065c: mov rcx, rax
    rcx = v9599;

    // 0x1427e065f: shr rcx, 0x3c
    rcx = t310;

    // 0x1427e0663: mov rsi, rax
    rsi = v9599;

    // 0x1427e0666: shr rsi, 0x20
    rsi = t311;

    // 0x1427e066a: shr rsi, cl
    rsi = t312;

    // 0x1427e066d: xor rsi, rax
    rsi = t313;

    // 0x1427e0670: imul rsi, rdx
    rsi = t314;

    // 0x1427e0674: xor rsi, qword ptr [rbp - 0x68]
    rsi = t315;

    // 0x1427e067c: mov rdx, rsi
    rdx = v9639;

    // 0x1427e067f: sub rdx, r10
    rdx = v9657;

    // 0x1427e068c: mov rax, qword ptr [rbp - 0xb0]
    rax = v3085;

    // 0x1427e0693: mov r8, rax
    r8 = v9669;

    // 0x1427e0696: xor r8, rdi
    r8 = t316;

    // 0x1427e0699: imul r8, rdi
    r8 = t317;

    // 0x1427e069d: mov rcx, r8
    rcx = v9680;

    // 0x1427e06a0: shr rcx, 0x3c
    rcx = t318;

    // 0x1427e06a4: mov rsi, r8
    rsi = v9680;

    // 0x1427e06a7: shr rsi, 0x20
    rsi = t319;

    // 0x1427e06ab: shr rsi, cl
    rsi = t320;

    // 0x1427e06b8: add r13, rdx
    r13 = t321;

    // 0x1427e06bb: xor rsi, r8
    rsi = t322;

    // 0x1427e06be: imul rsi, rdi
    rsi = t323;

    // 0x1427e06cc: mov r8, rax
    r8 = v9669;

    // 0x1427e06cf: xor r8, rdx
    r8 = t324;

    // 0x1427e06d2: imul r8, rdx
    r8 = t325;

    // 0x1427e06d6: mov rcx, r8
    rcx = v9741;

    // 0x1427e06d9: shr rcx, 0x3c
    rcx = t326;

    // 0x1427e06dd: mov rdi, r8
    rdi = v9741;

    // 0x1427e06e0: shr rdi, 0x20
    rdi = t327;

    // 0x1427e06e4: shr rdi, cl
    rdi = t328;

    // 0x1427e06e7: xor rdi, r8
    rdi = t329;

    // 0x1427e06ea: imul rdi, rdx
    rdi = t330;

    // 0x1427e06ee: xor rdi, rsi
    rdi = t331;

    // 0x1427e06fb: mov r9, rax
    r9 = v9669;

    // 0x1427e06fe: xor r9, r8
    r9 = t332;

    // 0x1427e0701: imul r9, r8
    r9 = t333;

    // 0x1427e0705: mov rcx, r9
    rcx = v9799;

    // 0x1427e0708: shr rcx, 0x3c
    rcx = t334;

    // 0x1427e070c: mov rdx, r9
    rdx = v9799;

    // 0x1427e070f: shr rdx, 0x20
    rdx = t335;

    // 0x1427e0713: shr rdx, cl
    rdx = t336;

    // 0x1427e0720: xor rcx, rdi
    rcx = t337;

    // 0x1427e0723: mov r14, rcx
    r14 = v9830;

    // 0x1427e072d: xor rdx, r9
    rdx = t338;

    // 0x1427e0730: imul rdx, r8
    rdx = t339;

    // 0x1427e0734: xor rdx, rsi
    rdx = t340;

    // 0x1427e0741: mov r8, rax
    r8 = v9669;

    // 0x1427e0744: mov r11, rax
    r11 = v9669;

    // 0x1427e0747: xor r8, rdi
    r8 = t341;

    // 0x1427e074a: imul r8, rdi
    r8 = t342;

    // 0x1427e074e: mov rcx, r8
    rcx = v9881;

    // 0x1427e0751: shr rcx, 0x3c
    rcx = t343;

    // 0x1427e0755: mov r9, r8
    r9 = v9881;

    // 0x1427e0758: shr r9, 0x20
    r9 = t344;

    // 0x1427e075c: shr r9, cl
    r9 = t345;

    // 0x1427e0769: xor rax, rdx
    rax = t346;

    // 0x1427e076c: mov r15, rax
    r15 = v9912;

    // 0x1427e0776: xor r9, r8
    r9 = t347;

    // 0x1427e0779: imul r9, rdi
    r9 = t348;

    // 0x1427e077d: xor r9, rsi
    r9 = t349;

    // 0x1427e078a: xor rdx, r9
    rdx = t350;

    // 0x1427e0794: mov rax, rbx
    rax = v9546;

    // 0x1427e0797: mov rcx, qword ptr [rbp - 8]
    rcx = v8314;

    // 0x1427e07a5: mov rcx, r15
    rcx = v9919;

    // 0x1427e07a8: or rcx, r14
    rcx = t351;

    // 0x1427e07ab: or rcx, rdx
    rcx = t352;

    // 0x1427e07b3: sete bl
    rbx = t353;

    // 0x1427e07c6: mov r8, r11
    r8 = v9872;

    // 0x1427e07c9: xor r8, rdi
    r8 = t354;

    // 0x1427e07cc: imul r8, rdi
    r8 = t355;

    // 0x1427e07d0: mov rcx, r8
    rcx = v10045;

    // 0x1427e07d3: shr rcx, 0x3c
    rcx = t356;

    // 0x1427e07d7: mov rax, r8
    rax = v10045;

    // 0x1427e07da: shr rax, 0x20
    rax = t357;

    // 0x1427e07de: shr rax, cl
    rax = t358;

    // 0x1427e07e1: xor rax, r8
    rax = t359;

    // 0x1427e07e4: imul rax, rdi
    rax = t360;

    // 0x1427e07e8: xor rax, rsi
    rax = t361;

    // 0x1427e07eb: mov rsi, rax
    rsi = v10085;

    // 0x1427e0807: sub rsi, r10
    rsi = v10092;

    // 0x1427e080a: sub rsi, r13
    rsi = v10111;

    // 0x1427e0817: mov r14, rdx
    r14 = v10107;

    // 0x1427e081a: xor r14, r8
    r14 = v10127;

    // 0x1427e0821: mov rcx, r14
    rcx = v10138;

    // 0x1427e0828: mov r9, r14
    r9 = v10138;

    // 0x1427e083c: add rdi, rsi
    rdi = t362;

    // 0x1427e0850: mov r14, rdx
    r14 = v10107;

    // 0x1427e0853: xor r14, r8
    r14 = v10188;

    // 0x1427e085a: mov rcx, r14
    rcx = v10199;

    // 0x1427e0861: mov rsi, r14
    rsi = v10199;

    // 0x1427e088c: mov r15, rdx
    r15 = v10107;

    // 0x1427e088f: xor r15, r14
    r15 = v10255;

    // 0x1427e0896: mov rcx, r15
    rcx = v10266;

    // 0x1427e089d: mov r9, r15
    r9 = v10266;

    // 0x1427e08bb: mov rax, rdx
    rax = v10107;

    // 0x1427e08be: xor rax, r14
    rax = v10313;

    // 0x1427e08c5: mov rcx, rax
    rcx = v10324;

    // 0x1427e08cc: mov r15, rax
    r15 = v10324;

    // 0x1427e0901: mov r11, qword ptr [rbp - 0x30]
    r11 = v2885;

    // 0x1427e090f: add r12, r10
    r12 = v9580;

    // 0x1427e091c: sub rbx, r12
    rbx = v10421;

    // 0x1427e093f: mov r8, rdx
    r8 = v10107;

    // 0x1427e0942: xor r8, rax
    r8 = v10464;

    // 0x1427e0949: mov rcx, r8
    rcx = v10475;

    // 0x1427e0950: mov r9, r8
    r9 = v10475;

    // 0x1427e0964: sub r9, r10
    r9 = v10515;

    // 0x1427e0967: sub r9, r13
    r9 = v10522;

    // 0x1427e096a: sub r9, rdi
    r9 = v10530;

    // 0x1427e096d: sub r9, rbx
    r9 = v10538;

    // 0x1427e0988: mov rcx, rdx
    rcx = v10107;

    // 0x1427e098f: mov rsi, rdx
    rsi = v10107;

    // 0x1427e09a9: lea r8, [rdx + rdi]
    r8 = v10606;

    // 0x1427e09ba: add rax, rdx
    rax = v10617;

    // 0x1427e0a04: mov r13, rdx
    r13 = v10107;

    // 0x1427e0a07: xor r13, r9
    r13 = v10743;

    // 0x1427e0a0e: mov rcx, r13
    rcx = v10754;

    // 0x1427e0a15: mov r14, r13
    r14 = v10754;

    // 0x1427e0a29: mov r8, rdx
    r8 = v10107;

    // 0x1427e0a2c: xor r8, r10
    r8 = v10783;

    // 0x1427e0a33: mov rcx, r8
    rcx = v10794;

    // 0x1427e0a3a: mov rax, r8
    rax = v10794;

    // 0x1427e0a6c: mov r10, rdx
    r10 = v10107;

    // 0x1427e0a73: xor r10, r8
    r10 = v10861;

    // 0x1427e0a7a: mov rcx, r10
    rcx = v10883;

    // 0x1427e0a81: mov r13, r10
    r13 = v10883;

    // 0x1427e0aac: xor rdx, r8
    rdx = v10939;

    // 0x1427e0ab3: mov rcx, rdx
    rcx = v10948;

    // 0x1427e0aba: mov r13, rdx
    r13 = v10948;

    // 0x1427e0afa: mov rdx, rbx
    rdx = v10444;

    // 0x1427e0afd: add rdx, r12
    rdx = v10413;

    // 0x1427e0b00: add rdx, r15
    rdx = v10582;

    // 0x1427e0b0d: sub rax, rdx
    rax = v11084;

    // 0x1427e0b14: mov rbx, rcx
    rbx = v11059;

    // 0x1427e0b17: add rdx, qword ptr [rbp - 0x180]
    rdx = v3046;

    // 0x1427e0b2b: add rdx, rax
    rdx = v11110;

    // 0x1427e0b3c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2805;

    // 0x1427e0b4d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2887;

    // 0x1427e0b57: mov r11, rcx
    r11 = v11160;

    // 0x1427e0b64: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3059;

    // 0x1427e0b6b: mov rax, rdi
    rax = v11172;

    // 0x1427e0b6e: imul rax, rcx
    rax = t363;

    // 0x1427e0b79: mov rsi, r11
    rsi = v11168;

    // 0x1427e0b7c: sub rsi, rdi
    rsi = t364;

    // 0x1427e0b7f: mov r15, qword ptr [rbp - 0x28]
    r15 = v9548;

    // 0x1427e0b87: sub rax, rsi
    rax = v11176;

    // 0x1427e0b8a: mov r9, qword ptr [rbp - 8]
    r9 = v9974;

    // 0x1427e0b92: lea rdx, [rsi + rdi]
    rdx = v11172;

    // 0x1427e0b96: mov r8, rdi
    r8 = v11172;

    // 0x1427e0b99: add rsi, rax
    rsi = v11217;

    // 0x1427e0b9f: mov rdi, rsi
    rdi = v11233;

    // 0x1427e0ba2: sub rdi, r8
    rdi = t365;

    // 0x1427e0bb2: add r8, rdi
    r8 = t366;

    // 0x1427e0bb5: add rax, rdx
    rax = v11221;

    // 0x1427e0bb8: mov r13, qword ptr [rbp - 0x58]
    r13 = v10016;

    // 0x1427e0bc0: sub rsi, r8
    rsi = v11233;

    // 0x1427e0bc3: add rax, r8
    rax = v11269;

    // 0x1427e0bc6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10564;

    // 0x1427e0bca: or rcx, qword ptr [rbp - 0x40]
    rcx = v10431;

    // 0x1427e0bce: mov r12, rbx
    r12 = v11098;

    // 0x1427e0bd1: or r12, rcx
    r12 = v11301;

    // 0x1427e0bdc: add rax, rsi
    rax = v11291;

    // 0x1427e0c08: mov rdi, r11
    rdi = v11168;

    // 0x1427e0c1a: mov r11, qword ptr [rbp - 0x118]
    r11 = v2792;

    // 0x1427e0c21: sub rdx, r11
    rdx = t367;

    // 0x1427e0c2e: add r14, rdx
    r14 = t368;

    // 0x1427e0c35: add r14, rsi
    r14 = t369;

    // 0x1427e0c46: imul rsi, r11
    rsi = t370;

    // 0x1427e0c4a: sub rsi, r14
    rsi = v11432;

    // 0x1427e0c5f: mov r15, rdi
    r15 = v11378;

    // 0x1427e0c69: lea rdi, [r14 + r11]
    rdi = v11394;

    // 0x1427e0c6d: add r14, rsi
    r14 = v11444;

    // 0x1427e0c70: lea r9, [r14 + r11]
    r9 = v11394;

    // 0x1427e0c74: sub rdx, r9
    rdx = t371;

    // 0x1427e0c81: add r8, rdx
    r8 = t372;

    // 0x1427e0c84: mov rdx, r11
    rdx = v11394;

    // 0x1427e0c91: imul rdx, r11
    rdx = t373;

    // 0x1427e0c95: sub rdx, r14
    rdx = v11501;

    // 0x1427e0c98: mov r14, qword ptr [rbp - 0x60]
    r14 = v2811;

    // 0x1427e0c9c: add r14, 0x20
    r14 = t374;

    // 0x1427e0caa: and r14, r11
    r14 = t375;

    // 0x1427e0cb1: sub rdx, r8
    rdx = v11505;

    // 0x1427e0cb8: mov r11, rdx
    r11 = v11544;

    // 0x1427e0cbf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4079;

    // 0x1427e0cc6: adc edx, 0
    rdx = t376;

    // 0x1427e0cc9: shl rdx, 0x23
    rdx = t377;

    // 0x1427e0ccd: or rdx, r14
    rdx = t378;

    // 0x1427e0cd0: mov r14, rdx
    r14 = v11576;

    // 0x1427e0cdd: imul rdx, r14
    rdx = t379;

    // 0x1427e0ce1: sub rdx, r9
    rdx = t380;

    // 0x1427e0ce4: add rsi, rdi
    rsi = v11467;

    // 0x1427e0ce7: sub rdx, r8
    rdx = v11591;

    // 0x1427e0cea: add rsi, r8
    rsi = v11599;

    // 0x1427e0ced: sub rdx, r11
    rdx = v11607;

    // 0x1427e0cf0: add rsi, r11
    rsi = v11615;

    // 0x1427e0cf3: mov r11, rbx
    r11 = v11098;

    // 0x1427e0d01: add rsi, rdx
    rsi = v11631;

    // 0x1427e0d04: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9952;

    // 0x1427e0d0b: or rcx, qword ptr [rbp - 0xd8]
    rcx = t381;

    // 0x1427e0d1f: mov r9b, byte ptr [rbp - 0x120]
    r9 = t382;

    // 0x1427e0d29: or rcx, qword ptr [rbp - 0xe0]
    rcx = t383;

    // 0x1427e0d30: mov r8, qword ptr [rbp - 0x170]
    r8 = v2673;

    // 0x1427e0d37: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11118;

    // 0x1427e0d46: setne al
    rax = t384;

    // 0x1427e0d49: or al, r9b
    rax = t385;

    // 0x1427e0d4c: and al, dl
    rax = t386;

    // 0x1427e0d4e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6554;

    // 0x1427e0d5f: mov bl, byte ptr [rbp - 0x100]
    rbx = t387;

    // 0x1427e0d65: or bl, byte ptr [rbp - 0x44]
    rbx = t388;

    // 0x1427e0d6a: and bl, al
    rbx = t389;

    // 0x1427e0d6c: movzx ecx, bl
    rcx = t390;

    // 0x1427e0d6f: or rcx, r12
    rcx = v11805;

    // 0x1427e0d88: imul rax, rcx
    rax = t391;

    // 0x1427e0d8c: add rax, rsi
    rax = t392;

    // 0x1427e0d93: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2855;

    // 0x1427e0d9a: or rcx, rdi
    rcx = v11854;

    // 0x1427e0d9d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3998;

    // 0x1427e0da4: add rdx, qword ptr [rbp - 0x1c0]
    rdx = v3949;

    // 0x1427e0dab: add rdx, qword ptr [rbp - 0x1b8]
    rdx = v3976;

    // 0x1427e0dc7: add rax, qword ptr [rbp - 0xb0]
    rax = v3085;

    // 0x1427e0dce: mov rdi, r11
    rdi = v11639;

    // 0x1427e0dd1: or rdi, qword ptr [rbp - 0x10]
    rdi = v10564;

    // 0x1427e0ddc: or rcx, rdi
    rcx = v11856;

    // 0x1427e0de6: imul rax, rcx
    rax = v11898;

    // 0x1427e0df8: add rcx, rax
    rcx = v11944;

    // 0x1427e0dff: mov rax, qword ptr [rbp - 0x98]
    rax = v6205;

    // 0x1427e0e06: add rax, qword ptr [rbp - 0x198]
    rax = t393;

    // 0x1427e0e0d: add rax, qword ptr [rbp - 0x190]
    rax = t394;

    // 0x1427e0e14: mov rsi, rax
    rsi = v11983;

    // 0x1427e0e17: sub r15, qword ptr [rbp - 0xa0]
    r15 = v11454;

    // 0x1427e0e1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9548;

    // 0x1427e0e2d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8674;

    // 0x1427e0e31: sub rcx, r15
    rcx = v12018;

    // 0x1427e0e42: mov rax, qword ptr [rbp - 0x90]
    rax = v6941;

    // 0x1427e0e4d: add rax, rcx
    rax = v12020;

    // 0x1427e0e50: mov r12, qword ptr [rbp - 8]
    r12 = v9974;

    // 0x1427e0e5f: or r12, r13
    r12 = v11277;

    // 0x1427e0e62: mov rdi, r13
    rdi = v11277;

    // 0x1427e0e6f: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v4735;

    // 0x1427e0e76: imul r8, r9
    r8 = t395;

    // 0x1427e0e7a: mov rax, qword ptr [rbp - 0xc0]
    rax = v3230;

    // 0x1427e0e81: sub r9, rax
    r9 = t396;

    // 0x1427e0e84: mov rcx, rdx
    rcx = v12001;

    // 0x1427e0e92: lea rdx, [r9 + rax]
    rdx = v12089;

    // 0x1427e0e9a: sub r8, rdx
    r8 = t397;

    // 0x1427e0eca: add rdx, rax
    rdx = v12177;

    // 0x1427e0ed1: mov r15, rdx
    r15 = v12187;

    // 0x1427e0edb: or r12, rcx
    r12 = v12099;

    // 0x1427e0ede: mov r13, r12
    r13 = v12204;

    // 0x1427e0ee1: mov rax, qword ptr [rbp - 0x178]
    rax = v3124;

    // 0x1427e0f04: mov r14, rsi
    r14 = v11991;

    // 0x1427e0f0e: imul rdx, rsi
    rdx = t398;

    // 0x1427e0f12: mov rsi, r8
    rsi = v12221;

    // 0x1427e0f15: sub rsi, rax
    rsi = t399;

    // 0x1427e0f18: add rsi, rdx
    rsi = t400;

    // 0x1427e0f1b: mov rax, qword ptr [rbp - 0x128]
    rax = v5377;

    // 0x1427e0f22: add rax, qword ptr [rbp - 0x1b0]
    rax = t401;

    // 0x1427e0f29: add rax, qword ptr [rbp - 0x1a8]
    rax = t402;

    // 0x1427e0f30: mov r10, rax
    r10 = v12272;

    // 0x1427e0f3a: mov rax, qword ptr [rbp - 0x20]
    rax = v9074;

    // 0x1427e0f3e: add rax, qword ptr [rbp - 0x50]
    rax = t403;

    // 0x1427e0f42: add rax, qword ptr [rbp - 0xf8]
    rax = t404;

    // 0x1427e0f4d: mov rdx, r12
    rdx = v12204;

    // 0x1427e0f50: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3165;

    // 0x1427e0f7a: imul rdx, rax
    rdx = t405;

    // 0x1427e0f7e: mov rbx, r11
    rbx = v12343;

    // 0x1427e0f81: sub rbx, rcx
    rbx = v12353;

    // 0x1427e0f84: add rbx, rdx
    rbx = v12349;

    // 0x1427e0f87: mov rax, qword ptr [rbp - 0x38]
    rax = v9639;

    // 0x1427e0f8b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10085;

    // 0x1427e0f92: sub rcx, rax
    rcx = t406;

    // 0x1427e0f9f: add rdx, rcx
    rdx = t407;

    // 0x1427e0fa6: add rdx, rax
    rdx = v12371;

    // 0x1427e0fad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10431;

    // 0x1427e0fbf: imul r9, r10
    r9 = t408;

    // 0x1427e0fc3: sub r9, qword ptr [rbp - 0x148]
    r9 = t409;

    // 0x1427e0fd8: imul r10, r14
    r10 = t410;

    // 0x1427e0fdc: sub r10, qword ptr [rbp - 0x150]
    r10 = t411;

    // 0x1427e0ff5: sub r14, rdx
    r14 = t412;

    // 0x1427e0ffc: mov rax, qword ptr [rbp - 0x18]
    rax = v12162;

    // 0x1427e1000: sub rax, r15
    rax = v12476;

    // 0x1427e1011: add rcx, rax
    rcx = v12497;

    // 0x1427e101c: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3098;

    // 0x1427e1035: add rdx, rax
    rdx = v12522;

    // 0x1427e1042: imul rcx, rax
    rcx = t413;

    // 0x1427e1054: add rcx, rax
    rcx = v12544;

    // 0x1427e1057: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10564;

    // 0x1427e105f: add rdx, rcx
    rdx = v12534;

    // 0x1427e1062: sub rax, rcx
    rax = v12550;

    // 0x1427e1065: mov r15, qword ptr [rbp - 0xc8]
    r15 = v11098;

    // 0x1427e1070: add rax, rdx
    rax = v12568;

    // 0x1427e1073: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2673;

    // 0x1427e108f: mov r13, qword ptr [rbp - 0x178]
    r13 = v3124;

    // 0x1427e1096: add rax, r13
    rax = v12617;

    // 0x1427e10a3: imul rcx, r13
    rcx = t414;

    // 0x1427e10a7: sub r8, rsi
    r8 = v12221;

    // 0x1427e10aa: add rsi, rax
    rsi = v12619;

    // 0x1427e10ad: add rcx, r8
    rcx = v12629;

    // 0x1427e10b4: sub r8, rcx
    r8 = v12633;

    // 0x1427e10b7: add rsi, rcx
    rsi = v12641;

    // 0x1427e10be: add rsi, r8
    rsi = v12669;

    // 0x1427e10c8: mov rdi, rdx
    rdi = v12598;

    // 0x1427e10cb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8550;

    // 0x1427e10d2: add rcx, qword ptr [rbp - 0xb8]
    rcx = v12003;

    // 0x1427e10d9: mov rax, qword ptr [rbp - 0x110]
    rax = v11378;

    // 0x1427e10ee: mov r13, qword ptr [rbp - 0x78]
    r13 = v12020;

    // 0x1427e10f2: add rax, r13
    rax = v12716;

    // 0x1427e10f5: mov r8, qword ptr [rbp - 0x90]
    r8 = v12057;

    // 0x1427e10fc: sub rax, r8
    rax = v12722;

    // 0x1427e1104: mov rsi, rax
    rsi = v12740;

    // 0x1427e1107: mov rax, qword ptr [rbp - 0xe8]
    rax = v10655;

    // 0x1427e1119: mov rdx, rax
    rdx = v12755;

    // 0x1427e112a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10107;

    // 0x1427e112e: add rdx, r13
    rdx = v12720;

    // 0x1427e1131: add rax, r13
    rax = v12767;

    // 0x1427e1134: add rcx, r8
    rcx = v12730;

    // 0x1427e1137: sub rdx, r8
    rdx = v12773;

    // 0x1427e113a: sub rax, r8
    rax = v12781;

    // 0x1427e113d: add rcx, rsi
    rcx = v12744;

    // 0x1427e1140: sub rdx, rsi
    rdx = v12797;

    // 0x1427e1143: sub rax, rsi
    rax = v12805;

    // 0x1427e1146: mov r13, qword ptr [rbp - 0x80]
    r13 = v11301;

    // 0x1427e114e: add rcx, rdx
    rcx = v12839;

    // 0x1427e1151: sub rax, rdx
    rax = v12829;

    // 0x1427e1154: mov rsi, r15
    rsi = v12584;

    // 0x1427e115b: add rax, rcx
    rax = v12843;

    // 0x1427e1165: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3139;

    // 0x1427e1176: imul rdx, rcx
    rdx = t415;

    // 0x1427e1184: mov r15, qword ptr [rbp - 0x128]
    r15 = v12272;

    // 0x1427e118b: imul rax, r15
    rax = t416;

    // 0x1427e118f: sub rax, rcx
    rax = t417;

    // 0x1427e1192: add rcx, r9
    rcx = v12884;

    // 0x1427e1195: sub rdx, r9
    rdx = v12888;

    // 0x1427e1198: sub rax, r9
    rax = v12900;

    // 0x1427e119b: mov r8, qword ptr [rbp - 0x10]
    r8 = v10564;

    // 0x1427e11a3: add rcx, rdx
    rcx = v12908;

    // 0x1427e11a6: sub rax, rdx
    rax = v12924;

    // 0x1427e11a9: mov r9, rsi
    r9 = v12859;

    // 0x1427e11b0: add rax, rcx
    rax = v12938;

    // 0x1427e11c4: imul rax, qword ptr [rbp - 0x98]
    rax = t418;

    // 0x1427e11cc: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3152;

    // 0x1427e11dd: imul rdx, rcx
    rdx = t419;

    // 0x1427e11e1: sub rax, rcx
    rax = t420;

    // 0x1427e11e4: add rcx, r10
    rcx = v12985;

    // 0x1427e11e7: sub rdx, r10
    rdx = v12989;

    // 0x1427e11ea: sub rax, r10
    rax = v12993;

    // 0x1427e11f1: add rcx, rdx
    rcx = v13001;

    // 0x1427e11f4: sub rax, rdx
    rax = v13017;

    // 0x1427e11fb: add rax, rcx
    rax = v13029;

    // 0x1427e1217: add rax, qword ptr [rbp - 0x140]
    rax = v3165;

    // 0x1427e121e: add rax, rbx
    rax = v12458;

    // 0x1427e1221: sub r11, rbx
    r11 = v12343;

    // 0x1427e122c: add r11, rax
    r11 = v13082;

    // 0x1427e1240: imul rax, qword ptr [rbp - 0x60]
    rax = t421;

    // 0x1427e124f: add rcx, rax
    rcx = t422;

    // 0x1427e1252: imul rcx, qword ptr [rbp - 0x1d8]
    rcx = t423;

    // 0x1427e1261: mov r11, rdi
    r11 = v12700;

    // 0x1427e1264: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3191;

    // 0x1427e129d: add rax, rsi
    rax = v13154;

    // 0x1427e12ae: add rdi, rcx
    rdi = v13168;

    // 0x1427e12b5: add rax, rdi
    rax = v13200;

    // 0x1427e12b8: add rdi, rsi
    rdi = v13154;

    // 0x1427e12bb: sub rcx, rdi
    rcx = v13168;

    // 0x1427e12be: add rcx, rdx
    rcx = v13174;

    // 0x1427e12c5: add rcx, rax
    rcx = v13204;

    // 0x1427e12d9: imul rax, r15
    rax = t424;

    // 0x1427e12dd: add rax, qword ptr [rbp - 0x1e0]
    rax = t425;

    // 0x1427e12e4: imul rax, qword ptr [rbp - 0x138]
    rax = v13265;

    // 0x1427e12f6: imul rcx, r15
    rcx = t426;

    // 0x1427e12fa: add rcx, rax
    rcx = t427;

    // 0x1427e1304: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3230;

    // 0x1427e1315: imul rcx, rax
    rcx = t428;

    // 0x1427e1319: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12137;

    // 0x1427e1320: mov rax, qword ptr [rbp - 0xb0]
    rax = v12101;

    // 0x1427e1327: add rax, rdx
    rax = v13310;

    // 0x1427e132a: sub rcx, rax
    rcx = v13306;

    // 0x1427e133b: imul rax, qword ptr [rbp - 0x20]
    rax = t429;

    // 0x1427e1340: add rcx, qword ptr [rbp - 8]
    rcx = v12116;

    // 0x1427e1344: sub rax, rcx
    rax = t430;

    // 0x1427e1347: sub rax, rdx
    rax = v13348;

    // 0x1427e134a: add rcx, rdx
    rcx = v13340;

    // 0x1427e1351: add rcx, rax
    rcx = v13364;

    // 0x1427e135b: add r14, qword ptr [rbp - 0x50]
    r14 = v12397;

    // 0x1427e1369: sub rax, r14
    rax = t431;

    // 0x1427e136c: add r14, qword ptr [rbp - 0x180]
    r14 = t432;

    // 0x1427e137d: add rcx, r14
    rcx = t433;

    // 0x1427e1384: add rcx, rax
    rcx = v13423;

    // 0x1427e139d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12478;

    // 0x1427e13a1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12507;

    // 0x1427e13a5: sub rcx, rdi
    rcx = v13460;

    // 0x1427e13a8: mov rdx, r8
    rdx = v12932;

    // 0x1427e13af: sub rcx, rdx
    rcx = v13464;

    // 0x1427e13bc: add rcx, rsi
    rcx = v13486;

    // 0x1427e13ca: add rax, qword ptr [rbp - 0x158]
    rax = v3111;

    // 0x1427e13d1: add rax, qword ptr [rbp - 0x120]
    rax = v13508;

    // 0x1427e13d8: add rax, rdi
    rax = v13516;

    // 0x1427e13db: add rax, rdx
    rax = v13524;

    // 0x1427e13de: add rax, rcx
    rax = v13532;

    // 0x1427e13f2: mov r12, r11
    r12 = v13152;

    // 0x1427e13fc: pop rbp
    rbp = v2057;

    // 0x1404596c8: mov rsp, r12
    rsp = v13566;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11332;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11656;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11835;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11954;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12590;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12681;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12865;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12960;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13049;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13102;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13137;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13240;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13283;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13376;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404596d8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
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
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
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
    *(uint8_t*)0x7fff001fee97 = t448;
    *(uint8_t*)0x7fff001fee96 = t449;
    *(uint8_t*)0x7fff001fee95 = t450;
    *(uint8_t*)0x7fff001fee94 = t451;
    *(uint8_t*)0x7fff001fee93 = t452;
    *(uint8_t*)0x7fff001fee92 = t453;
    *(uint8_t*)0x7fff001fee91 = t454;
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
    *(uint8_t*)0x7fff001feecf = t455;
    *(uint8_t*)0x7fff001feece = t456;
    *(uint8_t*)0x7fff001feecd = t457;
    *(uint8_t*)0x7fff001feecc = t458;
    *(uint8_t*)0x7fff001feecb = t459;
    *(uint8_t*)0x7fff001feeca = t460;
    *(uint8_t*)0x7fff001feec9 = t461;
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
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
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
    *(uint8_t*)0x7fff001fef2f = t469;
    *(uint8_t*)0x7fff001fef2e = t470;
    *(uint8_t*)0x7fff001fef2d = t471;
    *(uint8_t*)0x7fff001fef2c = t472;
    *(uint8_t*)0x7fff001fef2b = t473;
    *(uint8_t*)0x7fff001fef2a = t474;
    *(uint8_t*)0x7fff001fef29 = t475;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t476;
    *(uint8_t*)0x7fff001fef3e = t477;
    *(uint8_t*)0x7fff001fef3d = t478;
    *(uint8_t*)0x7fff001fef3c = t479;
    *(uint8_t*)0x7fff001fef3b = t480;
    *(uint8_t*)0x7fff001fef3a = t481;
    *(uint8_t*)0x7fff001fef39 = t482;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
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
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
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
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t504;
    *(uint8_t*)0x7fff001fef9e = t505;
    *(uint8_t*)0x7fff001fef9d = t506;
    *(uint8_t*)0x7fff001fef9c = t507;
    *(uint8_t*)0x7fff001fef9b = t508;
    *(uint8_t*)0x7fff001fef9a = t509;
    *(uint8_t*)0x7fff001fef99 = t510;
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
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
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

    // 0x1403d9b8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424adf7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424adf8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427df352: push rbp
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427df362: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t518;
    *(uint8_t*)0x7fff001fed1e = t519;
    *(uint8_t*)0x7fff001fed1d = t520;
    *(uint8_t*)0x7fff001fed1c = t521;
    *(uint8_t*)0x7fff001fed1b = t522;
    *(uint8_t*)0x7fff001fed1a = t523;
    *(uint8_t*)0x7fff001fed19 = t524;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x1427df383: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t525;
    *(uint8_t*)0x7fff001fedd6 = t526;
    *(uint8_t*)0x7fff001fedd5 = t527;
    *(uint8_t*)0x7fff001fedd4 = t528;
    *(uint8_t*)0x7fff001fedd3 = t529;
    *(uint8_t*)0x7fff001fedd2 = t530;
    *(uint8_t*)0x7fff001fedd1 = t531;
    *(uint64_t*)0x7fff001fedd0 = v2811;

    // 0x1427df3a0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4c6881e2ce5afab;

    // 0x1427df3a6: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v2855;

    // 0x1427df3ba: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4c6881e2ce5afac;

    // 0x1427df3c9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2887;

    // 0x1427df3db: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcd4820663c5eaa1f;

    // 0x1427df3f2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcd4820663c5eaa20;

    // 0x1427df3f5: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1427df3fd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2946;

    // 0x1427df417: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2961;

    // 0x1427df450: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x13;
    *(uint8_t*)0x7fff001fecb6 = 0x54;
    *(uint8_t*)0x7fff001fecb5 = 0x8f;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x9d;
    *(uint8_t*)0x7fff001fecb2 = 0x3;
    *(uint8_t*)0x7fff001fecb1 = 0x8c;
    *(uint64_t*)0x7fff001fecb0 = v3046;

    // 0x1427df45c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t532;
    *(uint8_t*)0x7fff001fed26 = t533;
    *(uint8_t*)0x7fff001fed25 = t534;
    *(uint8_t*)0x7fff001fed24 = t535;
    *(uint8_t*)0x7fff001fed23 = t536;
    *(uint8_t*)0x7fff001fed22 = t537;
    *(uint8_t*)0x7fff001fed21 = t538;
    *(uint64_t*)0x7fff001fed20 = v3059;

    // 0x1427df468: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3072;

    // 0x1427df474: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t539;
    *(uint8_t*)0x7fff001fed86 = t540;
    *(uint8_t*)0x7fff001fed85 = t541;
    *(uint8_t*)0x7fff001fed84 = t542;
    *(uint8_t*)0x7fff001fed83 = t543;
    *(uint8_t*)0x7fff001fed82 = t544;
    *(uint8_t*)0x7fff001fed81 = t545;
    *(uint64_t*)0x7fff001fed80 = v3085;

    // 0x1427df483: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t546;
    *(uint8_t*)0x7fff001fec6e = t547;
    *(uint8_t*)0x7fff001fec6d = t548;
    *(uint8_t*)0x7fff001fec6c = t549;
    *(uint8_t*)0x7fff001fec6b = t550;
    *(uint8_t*)0x7fff001fec6a = t551;
    *(uint8_t*)0x7fff001fec69 = t552;
    *(uint64_t*)0x7fff001fec68 = v3098;

    // 0x1427df492: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3111;

    // 0x1427df4a1: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t553;
    *(uint8_t*)0x7fff001fecbe = t554;
    *(uint8_t*)0x7fff001fecbd = t555;
    *(uint8_t*)0x7fff001fecbc = t556;
    *(uint8_t*)0x7fff001fecbb = t557;
    *(uint8_t*)0x7fff001fecba = t558;
    *(uint8_t*)0x7fff001fecb9 = t559;
    *(uint64_t*)0x7fff001fecb8 = v3124;

    // 0x1427df4b8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t560;
    *(uint8_t*)0x7fff001fecee = t561;
    *(uint8_t*)0x7fff001feced = t562;
    *(uint8_t*)0x7fff001fecec = t563;
    *(uint8_t*)0x7fff001feceb = t564;
    *(uint8_t*)0x7fff001fecea = t565;
    *(uint8_t*)0x7fff001fece9 = t566;
    *(uint64_t*)0x7fff001fece8 = v3139;

    // 0x1427df4c7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t567;
    *(uint8_t*)0x7fff001fece6 = t568;
    *(uint8_t*)0x7fff001fece5 = t569;
    *(uint8_t*)0x7fff001fece4 = t570;
    *(uint8_t*)0x7fff001fece3 = t571;
    *(uint8_t*)0x7fff001fece2 = t572;
    *(uint8_t*)0x7fff001fece1 = t573;
    *(uint64_t*)0x7fff001fece0 = v3152;

    // 0x1427df4d6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3165;

    // 0x1427df4e5: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t574;
    *(uint8_t*)0x7fff001fec5e = t575;
    *(uint8_t*)0x7fff001fec5d = t576;
    *(uint8_t*)0x7fff001fec5c = t577;
    *(uint8_t*)0x7fff001fec5b = t578;
    *(uint8_t*)0x7fff001fec5a = t579;
    *(uint8_t*)0x7fff001fec59 = t580;
    *(uint64_t*)0x7fff001fec58 = v3178;

    // 0x1427df4f4: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3191;

    // 0x1427df503: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t581;
    *(uint8_t*)0x7fff001fec56 = t582;
    *(uint8_t*)0x7fff001fec55 = t583;
    *(uint8_t*)0x7fff001fec54 = t584;
    *(uint8_t*)0x7fff001fec53 = t585;
    *(uint8_t*)0x7fff001fec52 = t586;
    *(uint8_t*)0x7fff001fec51 = t587;
    *(uint64_t*)0x7fff001fec50 = v3204;

    // 0x1427df512: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t588;
    *(uint8_t*)0x7fff001fee16 = t589;
    *(uint8_t*)0x7fff001fee15 = t590;
    *(uint8_t*)0x7fff001fee14 = t591;
    *(uint8_t*)0x7fff001fee13 = t592;
    *(uint8_t*)0x7fff001fee12 = t593;
    *(uint8_t*)0x7fff001fee11 = t594;
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x1427df51e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t595;
    *(uint8_t*)0x7fff001fed76 = t596;
    *(uint8_t*)0x7fff001fed75 = t597;
    *(uint8_t*)0x7fff001fed74 = t598;
    *(uint8_t*)0x7fff001fed73 = t599;
    *(uint8_t*)0x7fff001fed72 = t600;
    *(uint8_t*)0x7fff001fed71 = t601;
    *(uint64_t*)0x7fff001fed70 = v3230;

    // 0x1427df56b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3319;

    // 0x1427df56f: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1427df580: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v3137;

    // 0x1427df5b1: cmp r11, rbx
    *(bytes<0>*)<sym> = v3377;

    // 0x1427df5ba: cmp r11, r9
    *(bytes<0>*)<sym> = v3377;

    // 0x1427df5e0: mov r8d, esi
    *(bytes<0>*)<sym> = t602;

    // 0x1427df5ed: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t603;
    *(uint8_t*)0x7fff001fee16 = t604;
    *(uint8_t*)0x7fff001fee15 = t605;
    *(uint8_t*)0x7fff001fee14 = t606;
    *(uint8_t*)0x7fff001fee13 = t607;
    *(uint8_t*)0x7fff001fee12 = t608;
    *(uint8_t*)0x7fff001fee11 = t609;
    *(uint64_t*)0x7fff001fee10 = v3499;

    // 0x1427df621: cmp r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df62c: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1427df645: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df653: cmp cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df65d: cmp r15b, cl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1427df6cb: cmp rbx, r14
    *(bytes<0>*)<sym> = v3851;

    // 0x1427df6d4: cmp rbx, rcx
    *(bytes<0>*)<sym> = v3851;

    // 0x1427df6ed: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t610;
    *(uint8_t*)0x7fff001fedde = t611;
    *(uint8_t*)0x7fff001feddd = t612;
    *(uint8_t*)0x7fff001feddc = t613;
    *(uint8_t*)0x7fff001feddb = t614;
    *(uint8_t*)0x7fff001fedda = t615;
    *(uint8_t*)0x7fff001fedd9 = t616;
    *(uint64_t*)0x7fff001fedd8 = v3486;

    // 0x1427df6f5: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3949;

    // 0x1427df706: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3976;

    // 0x1427df715: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3998;

    // 0x1427df72d: mov qword ptr [rax + rdi], rdx
    *(uint64_t*)0x7fff001fecd0 = v4036;

    // 0x1427df749: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t617;
    *(uint8_t*)0x7fff001fedae = t618;
    *(uint8_t*)0x7fff001fedad = t619;
    *(uint8_t*)0x7fff001fedac = t620;
    *(uint8_t*)0x7fff001fedab = t621;
    *(uint8_t*)0x7fff001fedaa = t622;
    *(uint8_t*)0x7fff001feda9 = t623;
    *(uint64_t*)0x7fff001feda8 = v4079;

    // 0x1427df750: cmp r10, rdx
    *(bytes<0>*)<sym> = t624;

    // 0x1427df753: mov edx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x1427df755: adc edx, 0
    *(bytes<0>*)<sym> = t626;

    // 0x1427df7c7: mov ebx, edi
    *(bytes<0>*)<sym> = t627;

    // 0x1427df7ce: lea eax, [rdi + r12]
    *(bytes<0>*)<sym> = t627;

    // 0x1427df7da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v4243;

    // 0x1427df7ef: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2885;

    // 0x1427df7fa: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4304;

    // 0x1427df805: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4323;

    // 0x1427df816: and r15d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1427df81b: and edx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1427df82b: lea ecx, [r11 + r14]
    *(bytes<0>*)<sym> = t636;

    // 0x1427df835: cmp ebx, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x1427df83e: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df841: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t638;
    *(uint8_t*)0x7fff001fedc6 = t639;
    *(uint8_t*)0x7fff001fedc5 = t640;
    *(uint8_t*)0x7fff001fedc4 = t641;
    *(uint8_t*)0x7fff001fedc3 = t642;
    *(uint8_t*)0x7fff001fedc2 = t643;
    *(uint8_t*)0x7fff001fedc1 = t644;
    *(uint64_t*)0x7fff001fedc0 = v4360;

    // 0x1427df859: add ecx, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x1427df85f: and r13d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x1427df867: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v4492;

    // 0x1427df86e: and r12d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x1427df871: mov dword ptr [rbp - 0x44], r12d
    *(uint8_t*)0x7fff001fedef = t654;
    *(uint8_t*)0x7fff001fedee = t655;
    *(uint8_t*)0x7fff001feded = t656;
    *(uint8_t*)0x7fff001fedec = t657;
    *(uint32_t*)0x7fff001fedec = v4513;

    // 0x1427df883: cmp r14d, r13d
    *(bytes<0>*)<sym> = t658;

    // 0x1427df889: add r11d, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x1427df88f: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t660;

    // 0x1427df89a: and r14d, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x1427df89d: or r14d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x1427df8a2: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df8b1: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df8c8: add eax, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x1427df8cb: add eax, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x1427df8d1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t665;
    *(uint8_t*)0x7fff001fed96 = t666;
    *(uint8_t*)0x7fff001fed95 = t667;
    *(uint8_t*)0x7fff001fed94 = t668;
    *(uint8_t*)0x7fff001fed93 = t669;
    *(uint8_t*)0x7fff001fed92 = t670;
    *(uint8_t*)0x7fff001fed91 = t671;
    *(uint64_t*)0x7fff001fed90 = v4698;

    // 0x1427df950: cmp r11, rax
    *(bytes<0>*)<sym> = v4819;

    // 0x1427df953: adc r8d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x1427df959: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427df966: mov edi, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x1427df99b: mov r8d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1427df9ad: cmp al, 7
    *(bytes<0>*)<sym> = t675;

    // 0x1427df9b6: cmp r8b, al
    *(bytes<0>*)<sym> = t676;

    // 0x1427df9bc: mov ebx, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x1427df9c0: mov r11d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x1427df9cd: lea r8d, [rcx - 1]
    *(bytes<0>*)<sym> = t679;

    // 0x1427df9d5: cmp r8b, 7
    *(bytes<0>*)<sym> = t680;

    // 0x1427df9dd: test cl, cl
    *(bytes<0>*)<sym> = t681;

    // 0x1427df9e8: cmp r11b, r8b
    *(bytes<0>*)<sym> = t682;

    // 0x1427dfa04: mov ecx, r14d
    *(bytes<0>*)<sym> = t683;

    // 0x1427dfa0a: mov ecx, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x1427dfa33: and edi, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x1427dfa44: cmp r9, r11
    *(bytes<0>*)<sym> = t686;

    // 0x1427dfa47: adc ebx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x1427dfa4c: cmp r9, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x1427dfa4f: sbb ebx, edi
    *(bytes<0>*)<sym> = t689;

    // 0x1427dfa58: mov edi, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x1427dfa61: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t691;
    *(uint8_t*)0x7fff001fec86 = t692;
    *(uint8_t*)0x7fff001fec85 = t693;
    *(uint8_t*)0x7fff001fec84 = t694;
    *(uint8_t*)0x7fff001fec83 = t695;
    *(uint8_t*)0x7fff001fec82 = t696;
    *(uint8_t*)0x7fff001fec81 = t697;
    *(uint64_t*)0x7fff001fec80 = v5319;

    // 0x1427dfa74: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t698;
    *(uint8_t*)0x7fff001fec8e = t699;
    *(uint8_t*)0x7fff001fec8d = t700;
    *(uint8_t*)0x7fff001fec8c = t701;
    *(uint8_t*)0x7fff001fec8b = t702;
    *(uint8_t*)0x7fff001fec8a = t703;
    *(uint8_t*)0x7fff001fec89 = t704;
    *(uint64_t*)0x7fff001fec88 = v5347;

    // 0x1427dfa85: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t705;
    *(uint8_t*)0x7fff001fed0e = t706;
    *(uint8_t*)0x7fff001fed0d = t707;
    *(uint8_t*)0x7fff001fed0c = t708;
    *(uint8_t*)0x7fff001fed0b = t709;
    *(uint8_t*)0x7fff001fed0a = t710;
    *(uint8_t*)0x7fff001fed09 = t711;
    *(uint64_t*)0x7fff001fed08 = v5377;

    // 0x1427dfaab: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecd7 = t712;
    *(uint8_t*)0x7fff001fecd6 = t713;
    *(uint8_t*)0x7fff001fecd5 = t714;
    *(uint8_t*)0x7fff001fecd4 = t715;
    *(uint8_t*)0x7fff001fecd3 = t716;
    *(uint8_t*)0x7fff001fecd2 = t717;
    *(uint8_t*)0x7fff001fecd1 = t718;
    *(uint64_t*)0x7fff001fecd0 = v5417;

    // 0x1427dfaba: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t719;

    // 0x1427dfac5: adc eax, 0
    *(bytes<0>*)<sym> = t720;

    // 0x1427dfb24: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5557;

    // 0x1427dfb71: and ecx, edi
    *(bytes<0>*)<sym> = t721;

    // 0x1427dfb8f: cmp r9, r11
    *(bytes<0>*)<sym> = t722;

    // 0x1427dfb92: adc edx, r10d
    *(bytes<0>*)<sym> = t723;

    // 0x1427dfb98: cmp r9, r8
    *(bytes<0>*)<sym> = t724;

    // 0x1427dfb9b: sbb edx, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x1427dfba4: mov edi, edx
    *(bytes<0>*)<sym> = t726;

    // 0x1427dfbd1: mov r8d, edi
    *(bytes<0>*)<sym> = t727;

    // 0x1427dfbe6: cmp dil, 7
    *(bytes<0>*)<sym> = t728;

    // 0x1427dfbf1: cmp r8b, dil
    *(bytes<0>*)<sym> = t729;

    // 0x1427dfbf8: mov ebx, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x1427dfbfd: mov r10d, ebx
    *(bytes<0>*)<sym> = t731;

    // 0x1427dfc0a: test cl, cl
    *(bytes<0>*)<sym> = t732;

    // 0x1427dfc18: cmp cl, 7
    *(bytes<0>*)<sym> = t733;

    // 0x1427dfc22: cmp r10b, cl
    *(bytes<0>*)<sym> = t734;

    // 0x1427dfc3b: mov ecx, r14d
    *(bytes<0>*)<sym> = t683;

    // 0x1427dfc41: mov ecx, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x1427dfc6a: and edx, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1427dfc84: cmp r9, r10
    *(bytes<0>*)<sym> = t737;

    // 0x1427dfc87: adc r11d, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x1427dfc8d: cmp r9, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x1427dfc90: sbb r11d, edx
    *(bytes<0>*)<sym> = t740;

    // 0x1427dfcb8: mov edi, r11d
    *(bytes<0>*)<sym> = t741;

    // 0x1427dfccb: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t742;
    *(uint8_t*)0x7fff001fed9e = t743;
    *(uint8_t*)0x7fff001fed9d = t744;
    *(uint8_t*)0x7fff001fed9c = t745;
    *(uint8_t*)0x7fff001fed9b = t746;
    *(uint8_t*)0x7fff001fed9a = t747;
    *(uint8_t*)0x7fff001fed99 = t748;
    *(uint64_t*)0x7fff001fed98 = v6205;

    // 0x1427dfcfd: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t749;
    *(uint8_t*)0x7fff001fec9e = t750;
    *(uint8_t*)0x7fff001fec9d = t751;
    *(uint8_t*)0x7fff001fec9c = t752;
    *(uint8_t*)0x7fff001fec9b = t753;
    *(uint8_t*)0x7fff001fec9a = t754;
    *(uint8_t*)0x7fff001fec99 = t755;
    *(uint64_t*)0x7fff001fec98 = v6271;

    // 0x1427dfd0e: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t756;
    *(uint8_t*)0x7fff001feca6 = t757;
    *(uint8_t*)0x7fff001feca5 = t758;
    *(uint8_t*)0x7fff001feca4 = t759;
    *(uint8_t*)0x7fff001feca3 = t760;
    *(uint8_t*)0x7fff001feca2 = t761;
    *(uint8_t*)0x7fff001feca1 = t762;
    *(uint64_t*)0x7fff001feca0 = v6292;

    // 0x1427dfd18: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t763;
    *(uint8_t*)0x7fff001fec96 = t764;
    *(uint8_t*)0x7fff001fec95 = t765;
    *(uint8_t*)0x7fff001fec94 = t766;
    *(uint8_t*)0x7fff001fec93 = t767;
    *(uint8_t*)0x7fff001fec92 = t768;
    *(uint8_t*)0x7fff001fec91 = t769;
    *(uint64_t*)0x7fff001fec90 = v4735;

    // 0x1427dfd42: cmp r8, 0x18
    *(bytes<0>*)<sym> = t770;

    // 0x1427dfd4d: adc r9d, 0
    *(bytes<0>*)<sym> = t771;

    // 0x1427dfd55: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fecd7 = t772;
    *(uint8_t*)0x7fff001fecd6 = t773;
    *(uint8_t*)0x7fff001fecd5 = t774;
    *(uint8_t*)0x7fff001fecd4 = t775;
    *(uint8_t*)0x7fff001fecd3 = t776;
    *(uint8_t*)0x7fff001fecd2 = t777;
    *(uint8_t*)0x7fff001fecd1 = t778;
    *(uint64_t*)0x7fff001fecd0 = v6353;

    // 0x1427dfd98: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6475;

    // 0x1427dfdb9: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6513;

    // 0x1427dfdcd: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6534;

    // 0x1427dfde3: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6554;

    // 0x1427dfe2c: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v6614;

    // 0x1427dfe43: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v6471;

    // 0x1427dfe5b: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6603;

    // 0x1427dfe9c: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6773;

    // 0x1427dfeae: cmp rbx, r10
    *(bytes<0>*)<sym> = v6599;

    // 0x1427dfec1: cmp r12, r10
    *(bytes<0>*)<sym> = v6731;

    // 0x1427dfef6: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v6941;

    // 0x1427dff4f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7086;

    // 0x1427dff5a: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7106;

    // 0x1427dff63: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427dff68: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1427dff70: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427dff76: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1427dffe0: mov dword ptr [rbp - 0x168], r12d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1427dffe9: mov dword ptr [rbp - 0x164], ecx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1427e000c: and eax, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1427e000e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t779;
    *(uint8_t*)0x7fff001fee26 = t780;
    *(uint8_t*)0x7fff001fee25 = t781;
    *(uint8_t*)0x7fff001fee24 = t782;
    *(uint8_t*)0x7fff001fee23 = t783;
    *(uint8_t*)0x7fff001fee22 = t784;
    *(uint8_t*)0x7fff001fee21 = t785;
    *(uint64_t*)0x7fff001fee20 = v7364;

    // 0x1427e0014: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e001d: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1427e0025: cmp dword ptr [rbp - 0x70], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e002b: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1427e0057: cmp r15, r9
    *(bytes<0>*)<sym> = v7243;

    // 0x1427e005d: cmp r12, r9
    *(bytes<0>*)<sym> = v7338;

    // 0x1427e0091: cmp dword ptr [rbp - 0x188], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e00ac: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e00c0: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e00d7: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e012c: and r10d, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x1427e0141: cmp dword ptr [rbp - 0x44], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e014b: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e015d: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e01f3: cmp rdx, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x1427e01f9: setne byte ptr [rbp - 0x44]
    *(uint8_t*)0x7fff001fedec = t788;
    *(uint8_t*)0x7fff001fedec = t788;

    // 0x1427e0207: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t789;
    *(uint8_t*)0x7fff001fee26 = t790;
    *(uint8_t*)0x7fff001fee25 = t791;
    *(uint8_t*)0x7fff001fee24 = t792;
    *(uint8_t*)0x7fff001fee23 = t793;
    *(uint8_t*)0x7fff001fee22 = t794;
    *(uint8_t*)0x7fff001fee21 = t795;
    *(uint64_t*)0x7fff001fee20 = v7979;

    // 0x1427e022d: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t796;

    // 0x1427e0236: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t797;
    *(uint8_t*)0x7fff001fedce = t798;
    *(uint8_t*)0x7fff001fedcd = t799;
    *(uint8_t*)0x7fff001fedcc = t800;
    *(uint8_t*)0x7fff001fedcb = t801;
    *(uint8_t*)0x7fff001fedca = t802;
    *(uint8_t*)0x7fff001fedc9 = t803;
    *(uint64_t*)0x7fff001fedc8 = v8084;

    // 0x1427e0246: cmp r8, rcx
    *(bytes<0>*)<sym> = t804;

    // 0x1427e0289: cmp r9, rcx
    *(bytes<0>*)<sym> = t805;

    // 0x1427e029b: and ecx, edx
    *(bytes<0>*)<sym> = t806;

    // 0x1427e029d: and ecx, eax
    *(bytes<0>*)<sym> = t807;

    // 0x1427e02a2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t808;
    *(uint8_t*)0x7fff001fee2e = t809;
    *(uint8_t*)0x7fff001fee2d = t810;
    *(uint8_t*)0x7fff001fee2c = t811;
    *(uint8_t*)0x7fff001fee2b = t812;
    *(uint8_t*)0x7fff001fee2a = t813;
    *(uint8_t*)0x7fff001fee29 = t814;
    *(uint64_t*)0x7fff001fee28 = v8314;

    // 0x1427e030d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8435;

    // 0x1427e0338: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e033f: cmp rax, rdx
    *(bytes<0>*)<sym> = v8493;

    // 0x1427e0373: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8550;

    // 0x1427e03c5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8674;

    // 0x1427e03f1: cmp r9, r10
    *(bytes<0>*)<sym> = v8724;

    // 0x1427e03f4: adc r8d, r11d
    *(bytes<0>*)<sym> = t815;

    // 0x1427e03fa: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e0407: mov esi, r8d
    *(bytes<0>*)<sym> = t816;

    // 0x1427e0456: mov ecx, esi
    *(bytes<0>*)<sym> = t817;

    // 0x1427e047f: and r8d, r9d
    *(bytes<0>*)<sym> = t818;

    // 0x1427e0490: cmp r11, rsi
    *(bytes<0>*)<sym> = t819;

    // 0x1427e0493: adc r12d, r14d
    *(bytes<0>*)<sym> = t820;

    // 0x1427e0499: cmp r11, rcx
    *(bytes<0>*)<sym> = t821;

    // 0x1427e049c: sbb r12d, r8d
    *(bytes<0>*)<sym> = t822;

    // 0x1427e04a6: mov ecx, r12d
    *(bytes<0>*)<sym> = t823;

    // 0x1427e04b5: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t824;
    *(uint8_t*)0x7fff001fee16 = t825;
    *(uint8_t*)0x7fff001fee15 = t826;
    *(uint8_t*)0x7fff001fee14 = t827;
    *(uint8_t*)0x7fff001fee13 = t828;
    *(uint8_t*)0x7fff001fee12 = t829;
    *(uint8_t*)0x7fff001fee11 = t830;
    *(uint64_t*)0x7fff001fee10 = v9074;

    // 0x1427e04c0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t831;
    *(uint8_t*)0x7fff001fede6 = t832;
    *(uint8_t*)0x7fff001fede5 = t833;
    *(uint8_t*)0x7fff001fede4 = t834;
    *(uint8_t*)0x7fff001fede3 = t835;
    *(uint8_t*)0x7fff001fede2 = t836;
    *(uint8_t*)0x7fff001fede1 = t837;
    *(uint64_t*)0x7fff001fede0 = v9099;

    // 0x1427e04d1: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t838;
    *(uint8_t*)0x7fff001fed3e = t839;
    *(uint8_t*)0x7fff001fed3d = t840;
    *(uint8_t*)0x7fff001fed3c = t841;
    *(uint8_t*)0x7fff001fed3b = t842;
    *(uint8_t*)0x7fff001fed3a = t843;
    *(uint8_t*)0x7fff001fed39 = t844;
    *(uint64_t*)0x7fff001fed38 = v9134;

    // 0x1427e0516: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v9164;

    // 0x1427e0616: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xda752f5a9caaa530;

    // 0x1427e062f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9548;

    // 0x1427e0678: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t845;
    *(uint8_t*)0x7fff001fedfe = t846;
    *(uint8_t*)0x7fff001fedfd = t847;
    *(uint8_t*)0x7fff001fedfc = t848;
    *(uint8_t*)0x7fff001fedfb = t849;
    *(uint8_t*)0x7fff001fedfa = t850;
    *(uint8_t*)0x7fff001fedf9 = t851;
    *(uint64_t*)0x7fff001fedf8 = v9639;

    // 0x1427e0726: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t852;
    *(uint8_t*)0x7fff001fed56 = t853;
    *(uint8_t*)0x7fff001fed55 = t854;
    *(uint8_t*)0x7fff001fed54 = t855;
    *(uint8_t*)0x7fff001fed53 = t856;
    *(uint8_t*)0x7fff001fed52 = t857;
    *(uint8_t*)0x7fff001fed51 = t858;
    *(uint64_t*)0x7fff001fed50 = v9830;

    // 0x1427e076f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t859;
    *(uint8_t*)0x7fff001fed5e = t860;
    *(uint8_t*)0x7fff001fed5d = t861;
    *(uint8_t*)0x7fff001fed5c = t862;
    *(uint8_t*)0x7fff001fed5b = t863;
    *(uint8_t*)0x7fff001fed5a = t864;
    *(uint8_t*)0x7fff001fed59 = t865;
    *(uint64_t*)0x7fff001fed58 = v9912;

    // 0x1427e078d: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t866;
    *(uint8_t*)0x7fff001fed66 = t867;
    *(uint8_t*)0x7fff001fed65 = t868;
    *(uint8_t*)0x7fff001fed64 = t869;
    *(uint8_t*)0x7fff001fed63 = t870;
    *(uint8_t*)0x7fff001fed62 = t871;
    *(uint8_t*)0x7fff001fed61 = t872;
    *(uint64_t*)0x7fff001fed60 = v9952;

    // 0x1427e079d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9974;

    // 0x1427e07b8: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10016;

    // 0x1427e07ee: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t873;
    *(uint8_t*)0x7fff001fed46 = t874;
    *(uint8_t*)0x7fff001fed45 = t875;
    *(uint8_t*)0x7fff001fed44 = t876;
    *(uint8_t*)0x7fff001fed43 = t877;
    *(uint8_t*)0x7fff001fed42 = t878;
    *(uint8_t*)0x7fff001fed41 = t879;
    *(uint64_t*)0x7fff001fed40 = v10085;

    // 0x1427e0923: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10431;

    // 0x1427e0980: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10564;

    // 0x1427e09c0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x7;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v10627;

    // 0x1427e09c7: cmp rax, rsi
    *(bytes<0>*)<sym> = v10627;

    // 0x1427e09d1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x1f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v10655;

    // 0x1427e09d8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427e0a6f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10107;

    // 0x1427e0b2e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x1a;
    *(uint8_t*)0x7fff001fee06 = 0x33;
    *(uint8_t*)0x7fff001fee05 = 0xac;
    *(uint8_t*)0x7fff001fee04 = 0x85;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0x67;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint64_t*)0x7fff001fee00 = v11118;

    // 0x1427e0bd4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11301;

    // 0x1427e0c62: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0xb;
    *(uint8_t*)0x7fff001fed21 = 0x30;
    *(uint64_t*)0x7fff001fed20 = v11378;

    // 0x1427e0cbb: cmp r14, 0x20
    *(bytes<0>*)<sym> = t880;

    // 0x1427e0cc6: adc edx, 0
    *(bytes<0>*)<sym> = t881;

    // 0x1427e0cf6: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11098;

    // 0x1427e0d3b: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0xac;
    *(uint8_t*)0x7fff001fee44 = 0x85;
    *(uint8_t*)0x7fff001fee43 = 0x17;
    *(uint8_t*)0x7fff001fee42 = 0x67;
    *(uint8_t*)0x7fff001fee41 = 0x6;
    *(uint64_t*)0x7fff001fee40 = v11709;

    // 0x1427e0d3e: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t882;
    *(uint8_t*)0x7fff001fee4e = t883;
    *(uint8_t*)0x7fff001fee4d = t884;
    *(uint8_t*)0x7fff001fee4c = t885;
    *(uint8_t*)0x7fff001fee4b = t886;
    *(uint8_t*)0x7fff001fee4a = t887;
    *(uint8_t*)0x7fff001fee49 = t888;
    *(uint64_t*)0x7fff001fee48 = v11332;

    // 0x1427e0d42: mov qword ptr [r8 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t889;
    *(uint8_t*)0x7fff001fee76 = t890;
    *(uint8_t*)0x7fff001fee75 = t891;
    *(uint8_t*)0x7fff001fee74 = t892;
    *(uint8_t*)0x7fff001fee73 = t893;
    *(uint8_t*)0x7fff001fee72 = t894;
    *(uint8_t*)0x7fff001fee71 = t895;
    *(uint64_t*)0x7fff001fee70 = v11656;

    // 0x1427e0d6c: movzx ecx, bl
    *(bytes<0>*)<sym> = t896;
    *(bytes<0>*)<sym> = t897;

    // 0x1427e0d72: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t898;
    *(uint8_t*)0x7fff001fedd6 = t899;
    *(uint8_t*)0x7fff001fedd5 = t900;
    *(uint8_t*)0x7fff001fedd4 = t901;
    *(uint8_t*)0x7fff001fedd3 = t902;
    *(uint8_t*)0x7fff001fedd2 = t903;
    *(uint8_t*)0x7fff001fedd1 = t904;
    *(uint64_t*)0x7fff001fedd0 = v11807;

    // 0x1427e0d8f: mov qword ptr [r8 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t905;
    *(uint8_t*)0x7fff001fee8e = t906;
    *(uint8_t*)0x7fff001fee8d = t907;
    *(uint8_t*)0x7fff001fee8c = t908;
    *(uint8_t*)0x7fff001fee8b = t909;
    *(uint8_t*)0x7fff001fee8a = t910;
    *(uint8_t*)0x7fff001fee89 = t911;
    *(uint64_t*)0x7fff001fee88 = v11835;

    // 0x1427e0dc0: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11873;

    // 0x1427e0dd5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11908;

    // 0x1427e0ddf: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11926;

    // 0x1427e0dfb: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t912;
    *(uint8_t*)0x7fff001fee96 = t913;
    *(uint8_t*)0x7fff001fee95 = t914;
    *(uint8_t*)0x7fff001fee94 = t915;
    *(uint8_t*)0x7fff001fee93 = t916;
    *(uint8_t*)0x7fff001fee92 = t917;
    *(uint8_t*)0x7fff001fee91 = t918;
    *(uint64_t*)0x7fff001fee90 = v11954;

    // 0x1427e0e26: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12003;

    // 0x1427e0e34: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12020;

    // 0x1427e0e58: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12057;

    // 0x1427e0e8b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12101;

    // 0x1427e0e96: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t919;
    *(uint8_t*)0x7fff001fee2e = t920;
    *(uint8_t*)0x7fff001fee2d = t921;
    *(uint8_t*)0x7fff001fee2c = t922;
    *(uint8_t*)0x7fff001fee2b = t923;
    *(uint8_t*)0x7fff001fee2a = t924;
    *(uint8_t*)0x7fff001fee29 = t925;
    *(uint64_t*)0x7fff001fee28 = v12116;

    // 0x1427e0ea1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12137;

    // 0x1427e0ebc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12162;

    // 0x1427e0ed4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12187;

    // 0x1427e0f07: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t926;
    *(uint8_t*)0x7fff001fed9e = t927;
    *(uint8_t*)0x7fff001fed9d = t928;
    *(uint8_t*)0x7fff001fed9c = t929;
    *(uint8_t*)0x7fff001fed9b = t930;
    *(uint8_t*)0x7fff001fed9a = t931;
    *(uint8_t*)0x7fff001fed99 = t932;
    *(uint64_t*)0x7fff001fed98 = v11991;

    // 0x1427e0f33: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t933;
    *(uint8_t*)0x7fff001fed0e = t934;
    *(uint8_t*)0x7fff001fed0d = t935;
    *(uint8_t*)0x7fff001fed0c = t936;
    *(uint8_t*)0x7fff001fed0b = t937;
    *(uint8_t*)0x7fff001fed0a = t938;
    *(uint8_t*)0x7fff001fed09 = t939;
    *(uint64_t*)0x7fff001fed08 = v12272;

    // 0x1427e0f49: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t940;
    *(uint8_t*)0x7fff001fee16 = t941;
    *(uint8_t*)0x7fff001fee15 = t942;
    *(uint8_t*)0x7fff001fee14 = t943;
    *(uint8_t*)0x7fff001fee13 = t944;
    *(uint8_t*)0x7fff001fee12 = t945;
    *(uint8_t*)0x7fff001fee11 = t946;
    *(uint64_t*)0x7fff001fee10 = v12303;

    // 0x1427e0f5b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12326;

    // 0x1427e0fa9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t947;
    *(uint8_t*)0x7fff001fede6 = t948;
    *(uint8_t*)0x7fff001fede5 = t949;
    *(uint8_t*)0x7fff001fede4 = t950;
    *(uint8_t*)0x7fff001fede3 = t951;
    *(uint8_t*)0x7fff001fede2 = t952;
    *(uint8_t*)0x7fff001fede1 = t953;
    *(uint64_t*)0x7fff001fede0 = v12397;

    // 0x1427e1003: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12478;

    // 0x1427e1018: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12507;

    // 0x1427e107a: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t954;
    *(uint8_t*)0x7fff001feece = t955;
    *(uint8_t*)0x7fff001feecd = t956;
    *(uint8_t*)0x7fff001feecc = t957;
    *(uint8_t*)0x7fff001feecb = t958;
    *(uint8_t*)0x7fff001feeca = t959;
    *(uint8_t*)0x7fff001feec9 = t960;
    *(uint64_t*)0x7fff001feec8 = v12590;

    // 0x1427e10c1: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t961;
    *(uint8_t*)0x7fff001fef2e = t962;
    *(uint8_t*)0x7fff001fef2d = t963;
    *(uint8_t*)0x7fff001fef2c = t964;
    *(uint8_t*)0x7fff001fef2b = t965;
    *(uint8_t*)0x7fff001fef2a = t966;
    *(uint8_t*)0x7fff001fef29 = t967;
    *(uint64_t*)0x7fff001fef28 = v12681;

    // 0x1427e115e: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12865;

    // 0x1427e11b3: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t968;
    *(uint8_t*)0x7fff001fef3e = t969;
    *(uint8_t*)0x7fff001fef3d = t970;
    *(uint8_t*)0x7fff001fef3c = t971;
    *(uint8_t*)0x7fff001fef3b = t972;
    *(uint8_t*)0x7fff001fef3a = t973;
    *(uint8_t*)0x7fff001fef39 = t974;
    *(uint64_t*)0x7fff001fef38 = v12960;

    // 0x1427e11fe: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t975;
    *(uint8_t*)0x7fff001fef46 = t976;
    *(uint8_t*)0x7fff001fef45 = t977;
    *(uint8_t*)0x7fff001fef44 = t978;
    *(uint8_t*)0x7fff001fef43 = t979;
    *(uint8_t*)0x7fff001fef42 = t980;
    *(uint8_t*)0x7fff001fef41 = t981;
    *(uint64_t*)0x7fff001fef40 = v13049;

    // 0x1427e122f: mov qword ptr [rdi + 0x108], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13102;

    // 0x1427e125a: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t982;
    *(uint8_t*)0x7fff001fef66 = t983;
    *(uint8_t*)0x7fff001fef65 = t984;
    *(uint8_t*)0x7fff001fef64 = t985;
    *(uint8_t*)0x7fff001fef63 = t986;
    *(uint8_t*)0x7fff001fef62 = t987;
    *(uint8_t*)0x7fff001fef61 = t988;
    *(uint64_t*)0x7fff001fef60 = v13137;

    // 0x1427e12c8: mov qword ptr [r11 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13240;

    // 0x1427e12fd: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t989;
    *(uint8_t*)0x7fff001fef96 = t990;
    *(uint8_t*)0x7fff001fef95 = t991;
    *(uint8_t*)0x7fff001fef94 = t992;
    *(uint8_t*)0x7fff001fef93 = t993;
    *(uint8_t*)0x7fff001fef92 = t994;
    *(uint8_t*)0x7fff001fef91 = t995;
    *(uint64_t*)0x7fff001fef90 = v13283;

    // 0x1427e1354: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t996;
    *(uint8_t*)0x7fff001fefb6 = t997;
    *(uint8_t*)0x7fff001fefb5 = t998;
    *(uint8_t*)0x7fff001fefb4 = t999;
    *(uint8_t*)0x7fff001fefb3 = t1000;
    *(uint8_t*)0x7fff001fefb2 = t1001;
    *(uint8_t*)0x7fff001fefb1 = t1002;
    *(uint64_t*)0x7fff001fefb0 = v13376;

    // 0x1427e1387: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1003;
    *(uint8_t*)0x7fff001fefde = t1004;
    *(uint8_t*)0x7fff001fefdd = t1005;
    *(uint8_t*)0x7fff001fefdc = t1006;
    *(uint8_t*)0x7fff001fefdb = t1007;
    *(uint8_t*)0x7fff001fefda = t1008;
    *(uint8_t*)0x7fff001fefd9 = t1009;
    *(uint64_t*)0x7fff001fefd8 = v13435;

    // 0x1404596cb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1404596d0;

    // 0x1404596d8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1404596dc;

    // 0xede: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
