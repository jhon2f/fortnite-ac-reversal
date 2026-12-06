# Devirtualized pseudocode — chain driver_1403e5ea4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e5ea4` |
| seed | `0x65ff13dbb11829ee` |
| insns_emulated | `4000` |
| expected_insns | `1514` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12e64da6d6234300` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1442 |
| raw mem_writes | 6315 |
| stmts after lifting | 3049 |
| constant-only writes before fold | 1775 |
| constant-only writes after fold  | 1775 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 935 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x5fdd28bdcc976354
   rcx = 0x14024761e
   rdx = 0x7fff001fefe8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x12e64da6d6234302
```

## CSE common sub-expressions

```
    t1 = (v5162 ^ v5160)
    t2 = (v5164 * v5160)
    t3 = (v5175 >> 0x3c)
    t4 = (v5184 >> 0x20)
    t5 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
    t6 = (v5193 ^ v5171)
    t7 = (v5208 * v5160)
    t8 = (v5221 ^ v5219)
    t9 = (v5223 * v5219)
   t10 = (v5234 >> 0x3c)
   t11 = (v5243 >> 0x20)
   t12 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t13 = (v5252 ^ v5230)
   t14 = (v5259 * v5219)
   t15 = (v5266 ^ v5215)
   t16 = (v5277 ^ v5270)
   t17 = (v5288 ^ v5286)
   t18 = (v5290 * v5286)
   t19 = (v5301 >> 0x3c)
   t20 = (v5310 >> 0x20)
   t21 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
   t22 = (v5319 ^ v5297)
   t23 = (v5326 * v5286)
   t24 = (v5333 ^ v5215)
   t25 = (v5346 ^ v5344)
   t26 = (v5359 * v5344)
   t27 = (v5370 >> 0x3c)
   t28 = (v5379 >> 0x20)
   t29 = (v5381 >> (zext<64>(extract<7:0>(v5372)) & 0x3f))
   t30 = (v5395 ^ v5337)
   t31 = (v5397 | v5279)
   t32 = (v5388 ^ v5366)
   t33 = (v5411 * v5344)
   t34 = (v5418 ^ v5215)
   t35 = (v5429 ^ v5422)
   t36 = (v5431 | v5404)
   t37 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
   t38 = (v5494 ^ v5492)
   t39 = (v5496 * v5492)
   t40 = (v5507 >> 0x3c)
   t41 = (v5516 >> 0x20)
   t42 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t43 = (v5525 ^ v5503)
   t44 = (v5550 * v5492)
   t45 = (v5557 ^ v5215)
   t46 = (v5597 + v5589)
   t47 = (v5733 & v5731)
   t48 = (v5660 * v5742)
   t49 = (v5755 + v5718)
   t50 = (v5759 & v5731)
   t51 = (v5718 >> 0x22)
   t52 = (v5755 >> 0x22)
   t53 = zext<?>(v5790)
   t54 = (v5791 << 0x22)
   t55 = (v5799 | v5761)
   t56 = (v5815 ^ v5813)
   t57 = (v5819 * v5813)
   t58 = (v5830 >> 0x3c)
   t59 = (v5839 >> 0x20)
   t60 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
   t61 = (v5848 ^ v5826)
   t62 = (v5946 * v5813)
   t63 = (v5959 ^ v5957)
   t64 = (v5963 * v5957)
   t65 = (v5974 >> 0x3c)
   t66 = (v5983 >> 0x20)
   t67 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
   t68 = (v5992 ^ v5970)
   t69 = (v5999 * v5957)
   t70 = (v6006 ^ v5953)
   t71 = (v6019 ^ v6017)
   t72 = (v6021 * v6017)
   t73 = (v6032 >> 0x3c)
   t74 = (v6041 >> 0x20)
   t75 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
   t76 = (v6057 ^ v6010)
   t77 = (v6050 ^ v6028)
   t78 = (v6066 * v6017)
   t79 = (v6073 ^ v5953)
   t80 = (v6084 ^ v6077)
   t81 = (v6086 | v6059)
   t82 = concat(extract<63:8>(v6093), ((v6098 == 1) ? 0x1 : 0x0))
   t83 = (v6104 ^ v6102)
   t84 = (v6117 * v6102)
   t85 = (v6128 >> 0x3c)
   t86 = (v6137 >> 0x20)
   t87 = (v6139 >> (zext<64>(extract<7:0>(v6130)) & 0x3f))
   t88 = (v6146 ^ v6124)
   t89 = (v6164 * v6102)
   t90 = concat(extract<63:8>(v6093), 0x0)
   t91 = (v6171 ^ v5953)
   t92 = concat(0x0, ((v6197 == 1) ? 0x1 : 0x0))
   t93 = (v6227 ^ v6225)
   t94 = (v6229 * v6225)
   t95 = (v6240 >> 0x3c)
   t96 = (v6249 >> 0x20)
   t97 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
   t98 = (v6258 ^ v6236)
   t99 = (v6265 * v6225)
  t100 = (v6272 ^ v5953)
  t101 = (v6328 + v6320)
  t102 = zext<?>(v6863)
  t103 = zext<?>(v6866)
  t104 = zext<?>(v6874)
  t105 = zext<?>(v6883)
  t106 = zext<?>(v6888)
  t107 = zext<?>(v6896)
  t108 = zext<?>(v6905)
  t109 = zext<?>(v6914)
  t110 = zext<?>(v6923)
  t111 = (v6933 >> 0x16)
  t112 = (v6942 >> 0x15)
  t113 = zext<?>(v6953)
  t114 = concat(0x0, ((v6970 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((~(v6987) & ~(v6991)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7012)
  t117 = zext<?>(v7023)
  t118 = zext<?>(v7028)
  t119 = zext<?>(v7036)
  t120 = zext<?>(v7045)
  t121 = zext<?>(v7054)
  t122 = (v7046 << 0x16)
  t123 = (v6924 | v7062)
  t124 = (v7078 >> 0x2c)
  t125 = (v7076 >> 0x2b)
  t126 = zext<?>(v7094)
  t127 = concat(0x0, ((v7111 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v7131 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7135)
  t130 = zext<?>(v7143)
  t131 = concat(0x0, (((~(v7160) & ~(v7164)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7183)
  t133 = zext<?>(v7191)
  t134 = concat(0x0, ((v7212 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7216)
  t136 = zext<?>(v7224)
  t137 = zext<?>(v7232)
  t138 = zext<?>(v7240)
  t139 = zext<?>(v7249)
  t140 = (v7069 & v7258)
  t141 = zext<?>(v7267)
  t142 = (v7268 << 0x2c)
  t143 = (v7260 | v7276)
  t144 = (v7357 - v7283)
  t145 = -(v7375)
  t146 = (v7503 * v7355)
  t147 = (v7505 - v7375)
  t148 = (v7644 * v7646)
  t149 = (v7870 & v7868)
  t150 = (v7879 * v7872)
  t151 = (v7885 * v7872)
  t152 = (v7891 * v7872)
  t153 = (v7881 - v7860)
  t154 = (v7887 - v7860)
  t155 = (v7893 - v7860)
  t156 = (v7990 + v5742)
  t157 = (v8074 * v8076)
  t158 = (v8076 - v4748)
  t159 = (v8078 + v8092)
  t160 = (v8114 + v8122)
  t161 = (v8134 & v8136)
  t162 = (v8138 + v8138)
  t163 = (v8132 + v8136)
  t164 = (v8153 - v8145)
  t165 = (v8136 >> 0x21)
  t166 = (v8132 >> 0x21)
  t167 = zext<?>(v8204)
  t168 = (v8182 & v8225)
  t169 = (v8155 & v8225)
  t170 = (v8195 >> 0x22)
  t171 = (v8184 >> 0x22)
  t172 = zext<?>(v8263)
  t173 = (v8157 & v8225)
  t174 = zext<?>(v8287)
  t175 = (v8288 << 0x22)
  t176 = (v8296 | v8272)
  t177 = (v8310 * v8303)
  t178 = (v8312 + v8092)
  t179 = (v8420 - v8411)
  t180 = (v8422 + v8432)
  t181 = (v8743 * v8418)
  t182 = zext<?>(v8752)
  t183 = (v8747 - v8456)
  t184 = (v8762 + v8770)
  t185 = zext<?>(v8814)
  t186 = zext<?>(v8823)
  t187 = (v8986 ^ v8982)
  t188 = (v8988 * v8982)
  t189 = (v8999 >> 0x3c)
  t190 = (v9008 >> 0x20)
  t191 = (v9010 >> (zext<64>(extract<7:0>(v9001)) & 0x3f))
  t192 = zext<?>(v9024)
  t193 = zext<?>(v9032)
  t194 = (v8984 ^ v9037)
  t195 = (v9039 * v9037)
  t196 = (v9050 >> 0x3c)
  t197 = (v9059 >> 0x20)
  t198 = (v9061 >> (zext<64>(extract<7:0>(v9052)) & 0x3f))
  t199 = zext<?>(v9075)
  t200 = zext<?>(v9083)
  t201 = zext<?>(v9088)
  t202 = concat(extract<63:8>(v9089), (extract<7:0>(v9088) ^ 0x1e))
  t203 = concat(extract<63:8>(v9089), ((extract<7:0>(v9088) ^ 0x1e) + 0x61))
  t204 = zext<?>(v9142)
  t205 = concat(extract<63:8>(v9143), ((extract<7:0>(v9088) ^ 0x1e) + 0x61))
  t206 = zext<?>(v9218)
  t207 = zext<?>(v9227)
  t208 = (v9236 * v9228)
  t209 = zext<?>(v9258)
  t210 = concat(extract<63:8>(v9259), (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6))
  t211 = (v9238 - v9250)
  t212 = (v9276 + v9284)
  t213 = zext<?>(v9298)
  t214 = zext<?>(v9319)
  t215 = zext<?>(v9328)
  t216 = zext<?>(v9344)
  t217 = concat(extract<63:8>(v9345), (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3))
  t218 = concat(extract<63:8>(v9143), (((extract<7:0>(v9088) ^ 0x1e) + 0x61) & 0x7))
  t219 = concat(extract<63:8>(v8824), (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0))
  t220 = concat(extract<63:8>(v9345), ((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)))
  t221 = zext<?>(v9379)
  t222 = concat(extract<63:8>(v9380), ((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)))
  t223 = zext<?>(v9390)
  t224 = concat(extract<63:8>(v9391), (((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) & 0x7))
  t225 = concat(extract<63:8>(v9329), (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v9391), ((v9415 == 1) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v9391), (((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)))
  t228 = concat(extract<63:8>(v9391), ((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)))
  t229 = concat(extract<63:8>(v9391), (((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)))
  t230 = concat(extract<63:8>(v9380), (((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) << 0x3))
  t231 = concat(extract<63:8>(v9380), ((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) << 0x3) | (((extract<7:0>(v9088) ^ 0x1e) + 0x61) & 0x7)))
  t232 = zext<?>(v9455)
  t233 = concat(extract<63:8>(v9391), ((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) << 0x6))
  t234 = concat(extract<63:8>(v9380), (((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) << 0x3) | (((extract<7:0>(v9088) ^ 0x1e) + 0x61) & 0x7)) & 0x3f))
  t235 = concat(extract<63:8>(v9380), ((((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) << 0x3) | (((extract<7:0>(v9088) ^ 0x1e) + 0x61) & 0x7)) & 0x3f) | ((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) << 0x6)))
  t236 = zext<?>(v9480)
  t237 = (v9485 ^ v9483)
  t238 = (v9487 * v9483)
  t239 = (v9498 >> 0x3c)
  t240 = (v9507 >> 0x20)
  t241 = (v9509 >> (zext<64>(extract<7:0>(v9500)) & 0x3f))
  t242 = (v9525 ^ v9523)
  t243 = (v9527 * v9523)
  t244 = (v9538 >> 0x3c)
  t245 = (v9547 >> 0x20)
  t246 = (v9549 >> (zext<64>(extract<7:0>(v9540)) & 0x3f))
  t247 = (v9516 ^ v9494)
  t248 = (v9563 * v9483)
  t249 = (v9556 ^ v9534)
  t250 = (v9574 * v9523)
  t251 = (v9570 ^ v9581)
  t252 = (v9592 ^ v9585)
  t253 = (v9603 ^ v9601)
  t254 = (v9605 * v9601)
  t255 = (v9616 >> 0x3c)
  t256 = (v9625 >> 0x20)
  t257 = (v9627 >> (zext<64>(extract<7:0>(v9618)) & 0x3f))
  t258 = (v9634 ^ v9612)
  t259 = (v9641 * v9601)
  t260 = (v9648 ^ v9581)
  t261 = (v9659 ^ v9652)
  t262 = (v9661 | v9594)
  t263 = (v9481 ^ v9675)
  t264 = (v9677 * v9675)
  t265 = (v9688 >> 0x3c)
  t266 = (v9697 >> 0x20)
  t267 = (v9699 >> (zext<64>(extract<7:0>(v9690)) & 0x3f))
  t268 = (v9706 ^ v9684)
  t269 = (v9713 * v9675)
  t270 = (v9720 ^ v9581)
  t271 = (v9731 ^ v9724)
  t272 = concat(extract<63:8>(v9456), ((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2))
  t273 = concat(extract<63:8>(v9456), (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1))
  t274 = concat(extract<63:8>(v9089), (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7))
  t275 = concat(0x0, (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7))
  t276 = zext<?>(v9768)
  t277 = concat(extract<63:8>(v9769), ((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)))
  t278 = concat(extract<63:8>(v9769), (((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)))
  t279 = concat(extract<63:8>(v9769), ((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)))
  t280 = (v9733 | v9668)
  t281 = concat(extract<63:8>(v9769), ~(((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1))))
  t282 = concat(extract<63:8>(v9792), ((v9797 == 0) ? 0x1 : 0x0))
  t283 = concat(extract<63:8>(v9792), (((v9797 == 0) ? 0x1 : 0x0) & ~(((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)))))
  t284 = concat(extract<63:8>(v9089), ((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((v9797 == 0) ? 0x1 : 0x0) & ~(((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1))))))
  t285 = concat(extract<63:8>(v9089), (((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((v9797 == 0) ? 0x1 : 0x0) & ~(((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1)) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)) ^ (((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) & 0x2) >> 0x1))))) & (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x7)))
  t286 = zext<?>(v9832)
  t287 = zext<?>(v9835)
  t288 = zext<?>(v9842)
  t289 = zext<?>(v9851)
  t290 = (v9868 * v9852)
  t291 = (v9874 * v9852)
  t292 = (v9952 - v3306)
  t293 = (v9962 + v9954)
  t294 = (v10267 + v10243)
  t295 = (v10287 + v10285)
  t296 = (v10410 + v5561)
  t297 = (v10761 * v10759)
  t298 = (v10767 >> 0x20)
  t299 = (v10776 >> 0x3c)
  t300 = (v10769 >> (zext<64>(extract<7:0>(v10778)) & 0x3f))
  t301 = (v10785 ^ v10763)
  t302 = (v10792 * v10759)
  t303 = (v10799 ^ v10757)
  t304 = zext<?>(v10810)
  t305 = zext<?>(v10815)
  t306 = (v10845 * v10803)
  t307 = (v10851 ^ v10757)
  t308 = (v10853 ^ v10847)
  t309 = (v10867 * v10803)
  t310 = (v10873 - v10869)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v5158)
  t396 = extract<55:48>(v5158)
  t397 = extract<47:40>(v5158)
  t398 = extract<39:32>(v5158)
  t399 = extract<31:24>(v5158)
  t400 = extract<23:16>(v5158)
  t401 = extract<15:8>(v5158)
  t402 = extract<63:56>(v5561)
  t403 = extract<55:48>(v5561)
  t404 = extract<47:40>(v5561)
  t405 = extract<39:32>(v5561)
  t406 = extract<31:24>(v5561)
  t407 = extract<23:16>(v5561)
  t408 = extract<15:8>(v5561)
  t409 = extract<63:56>(v5718)
  t410 = extract<55:48>(v5718)
  t411 = extract<47:40>(v5718)
  t412 = extract<39:32>(v5718)
  t413 = extract<31:24>(v5718)
  t414 = extract<23:16>(v5718)
  t415 = extract<15:8>(v5718)
  t416 = extract<63:56>(v5742)
  t417 = extract<55:48>(v5742)
  t418 = extract<47:40>(v5742)
  t419 = extract<39:32>(v5742)
  t420 = extract<31:24>(v5742)
  t421 = extract<23:16>(v5742)
  t422 = extract<15:8>(v5742)
  t423 = (v5761 - v5735)
  t424 = ((extract<31:0>(v5775) + extract<31:0>(v5768)) + zext<?>(v5784))
  t425 = extract<63:56>(v5868)
  t426 = extract<55:48>(v5868)
  t427 = extract<47:40>(v5868)
  t428 = extract<39:32>(v5868)
  t429 = extract<31:24>(v5868)
  t430 = extract<23:16>(v5868)
  t431 = extract<15:8>(v5868)
  t432 = extract<63:56>(v5881)
  t433 = extract<55:48>(v5881)
  t434 = extract<47:40>(v5881)
  t435 = extract<39:32>(v5881)
  t436 = extract<31:24>(v5881)
  t437 = extract<23:16>(v5881)
  t438 = extract<15:8>(v5881)
  t439 = extract<63:56>(v5894)
  t440 = extract<55:48>(v5894)
  t441 = extract<47:40>(v5894)
  t442 = extract<39:32>(v5894)
  t443 = extract<31:24>(v5894)
  t444 = extract<23:16>(v5894)
  t445 = extract<15:8>(v5894)
  t446 = extract<63:56>(v5907)
  t447 = extract<55:48>(v5907)
  t448 = extract<47:40>(v5907)
  t449 = extract<39:32>(v5907)
  t450 = extract<31:24>(v5907)
  t451 = extract<23:16>(v5907)
  t452 = extract<15:8>(v5907)
  t453 = extract<63:56>(v5920)
  t454 = extract<55:48>(v5920)
  t455 = extract<47:40>(v5920)
  t456 = extract<39:32>(v5920)
  t457 = extract<31:24>(v5920)
  t458 = extract<23:16>(v5920)
  t459 = extract<15:8>(v5920)
  t460 = extract<63:56>(v5961)
  t461 = extract<55:48>(v5961)
  t462 = extract<47:40>(v5961)
  t463 = extract<39:32>(v5961)
  t464 = extract<31:24>(v5961)
  t465 = extract<23:16>(v5961)
  t466 = extract<15:8>(v5961)
  t467 = (v6182 - v6189)
  t468 = extract<63:56>(v6276)
  t469 = extract<55:48>(v6276)
  t470 = extract<47:40>(v6276)
  t471 = extract<39:32>(v6276)
  t472 = extract<31:24>(v6276)
  t473 = extract<23:16>(v6276)
  t474 = extract<15:8>(v6276)
  t475 = extract<31:0>(v6861)
  t476 = (v6863 & 0x50482)
  t477 = (v6866 + v6866)
  t478 = extract<31:0>((v6861 + v6859))
  t479 = (v6883 & 0x3fffff)
  t480 = -(v6874)
  t481 = (v6896 + extract<31:0>(v6861))
  t482 = (v6905 + 0x50482)
  t483 = (v6914 & 0x3fffff)
  t484 = (extract<31:0>(v6946) & 0x30a1c4)
  t485 = (v6888 - 0x50482)
  t486 = (v6923 - v6888)
  t487 = (extract<31:0>(v6935) + extract<31:0>(v6976))
  t488 = extract<31:0>((v7013 + v7021))
  t489 = (v7023 & 0x3fffff)
  t490 = (v7023 - v6953)
  t491 = (v7036 - extract<31:0>(v6993))
  t492 = (0x3fffff & v7045)
  t493 = (extract<31:0>(v7087) & 0xc9eb4)
  t494 = (v7028 - 0x1850e2)
  t495 = (v7012 & 0x3fffff)
  t496 = (extract<31:0>(v7133) & extract<31:0>(v6976))
  t497 = (v7135 | extract<31:0>(v7117))
  t498 = (v7054 - v7028)
  t499 = (v6953 | extract<31:0>(v6993))
  t500 = -(v7183)
  t501 = (v7191 & 0x3fffff)
  t502 = (extract<31:0>(v7214) & extract<31:0>(v6993))
  t503 = (v7216 | extract<31:0>(v7166))
  t504 = (v7224 | v7094)
  t505 = (v7143 + extract<31:0>(v7080))
  t506 = (v7240 - v7232)
  t507 = (v7249 + 0xe4f5a)
  t508 = extract<63:56>(v7625)
  t509 = extract<55:48>(v7625)
  t510 = extract<47:40>(v7625)
  t511 = extract<39:32>(v7625)
  t512 = extract<31:24>(v7625)
  t513 = extract<23:16>(v7625)
  t514 = extract<15:8>(v7625)
  t515 = extract<63:56>(v7656)
  t516 = extract<55:48>(v7656)
  t517 = extract<47:40>(v7656)
  t518 = extract<39:32>(v7656)
  t519 = extract<31:24>(v7656)
  t520 = extract<23:16>(v7656)
  t521 = extract<15:8>(v7656)
  t522 = extract<63:56>(v8167)
  t523 = extract<55:48>(v8167)
  t524 = extract<47:40>(v8167)
  t525 = extract<39:32>(v8167)
  t526 = extract<31:24>(v8167)
  t527 = extract<23:16>(v8167)
  t528 = extract<15:8>(v8167)
  t529 = (extract<31:0>(v8197) & extract<31:0>(v8193))
  t530 = (v8234 - v8227)
  t531 = ((extract<31:0>(v8248) + extract<31:0>(v8241)) + zext<?>(v8257))
  t532 = (v8234 - v8272)
  t533 = (v8263 - (v8204 + zext<?>(v8281)))
  t534 = extract<7:0>(v8745)
  t535 = zext<?>(v8751)
  t536 = extract<31:24>(v8752)
  t537 = extract<23:16>(v8752)
  t538 = extract<15:8>(v8752)
  t539 = (v8752 - 0x47ae23bf)
  t540 = (v8814 + 0xe55fb242)
  t541 = (extract<31:0>(v8995) ^ extract<31:0>(v9017))
  t542 = (0xdcd6e589 * v9024)
  t543 = (extract<31:0>(v9046) ^ extract<31:0>(v9068))
  t544 = (0xaa35b8e3 * v9075)
  t545 = (v9083 ^ v9032)
  t546 = extract<31:0>(v9134)
  t547 = (v8823 + 0x47ae23bf)
  t548 = (v9218 + 0x1aa04dbe)
  t549 = (v9088 ^ 0x1beacb7c)
  t550 = extract<63:56>(v9299)
  t551 = extract<55:48>(v9299)
  t552 = extract<47:40>(v9299)
  t553 = extract<39:32>(v9299)
  t554 = extract<31:24>(v9298)
  t555 = extract<23:16>(v9298)
  t556 = extract<15:8>(v9298)
  t557 = (v8752 - v9298)
  t558 = (v9319 + 0x2aab67bf)
  t559 = extract<31:24>(v9328)
  t560 = extract<23:16>(v9328)
  t561 = extract<15:8>(v9328)
  t562 = -((((extract<7:0>(v9088) ^ 0x1e) + 0x61) & 0x7))
  t563 = extract<31:0>(v9371)
  t564 = extract<31:0>(v9382)
  t565 = -((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) & 0x7))
  t566 = (((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) & 0x7)
  t567 = extract<31:0>(v9433)
  t568 = ((((((((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x3) + (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) << 0x3) | (((extract<7:0>(v9088) ^ 0x1e) + 0x61) & 0x7)) & 0x3f) | ((((((v9415 == 1) ? 0x1 : 0x0) & (((~(v9363) & ~(v9367)) == 1) ? 0x1 : 0x0)) | (((~(v9402) & ~(v9406)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v9088) ^ 0x1e) + 0x61) >> 0x6)) << 0x6))
  t569 = zext<?>(v9479)
  t570 = extract<31:0>(v9754)
  t571 = zext<?>(v9831)
  t572 = (v9832 * v9328)
  t573 = (v9835 + v9298)
  t574 = (v9842 + 0xd5549841)
  t575 = extract<63:56>(v10042)
  t576 = extract<55:48>(v10042)
  t577 = extract<47:40>(v10042)
  t578 = extract<39:32>(v10042)
  t579 = extract<31:24>(v10042)
  t580 = extract<23:16>(v10042)
  t581 = extract<15:8>(v10042)
  t582 = extract<63:56>(v10055)
  t583 = extract<55:48>(v10055)
  t584 = extract<47:40>(v10055)
  t585 = extract<39:32>(v10055)
  t586 = extract<31:24>(v10055)
  t587 = extract<23:16>(v10055)
  t588 = extract<15:8>(v10055)
  t589 = extract<63:56>(v10068)
  t590 = extract<55:48>(v10068)
  t591 = extract<47:40>(v10068)
  t592 = extract<39:32>(v10068)
  t593 = extract<31:24>(v10068)
  t594 = extract<23:16>(v10068)
  t595 = extract<15:8>(v10068)
  t596 = (extract<31:0>(v10803) * 0x8849dd3c)
  t597 = (v10810 ^ 0xddad3ffe)
  t598 = extract<31:24>(v10815)
  t599 = extract<23:16>(v10815)
  t600 = extract<15:8>(v10815)
  t601 = extract<7:0>(v10815)
  t602 = extract<7:0>(v10869)
  t603 = (0x2 * extract<7:0>(v10869))
  t604 = (0x3 * extract<7:0>(v10869))
  t605 = (0x4 * extract<7:0>(v10869))
  t606 = (0x5 * extract<7:0>(v10869))
  t607 = (0x6 * extract<7:0>(v10869))
  t608 = (0x7 * extract<7:0>(v10869))
  t609 = (0x8 * extract<7:0>(v10869))
  t610 = (0x9 * extract<7:0>(v10869))
  t611 = (0xa * extract<7:0>(v10869))
  t612 = (0xb * extract<7:0>(v10869))
  t613 = (0xc * extract<7:0>(v10869))
  t614 = (0xd * extract<7:0>(v10869))
  t615 = (0xe * extract<7:0>(v10869))
  t616 = (0xf * extract<7:0>(v10869))
  t617 = (0x10 * extract<7:0>(v10869))
  t618 = (0x11 * extract<7:0>(v10869))
  t619 = (0x12 * extract<7:0>(v10869))
  t620 = (0x13 * extract<7:0>(v10869))
  t621 = (0x14 * extract<7:0>(v10869))
  t622 = (0x15 * extract<7:0>(v10869))
  t623 = (0x16 * extract<7:0>(v10869))
  t624 = (0x17 * extract<7:0>(v10869))
  t625 = (0x18 * extract<7:0>(v10869))
  t626 = (0x19 * extract<7:0>(v10869))
  t627 = (0x1a * extract<7:0>(v10869))
  t628 = (0x1b * extract<7:0>(v10869))
  t629 = (0x1c * extract<7:0>(v10869))
  t630 = (0x1d * extract<7:0>(v10869))
  t631 = (0x1e * extract<7:0>(v10869))
  t632 = (0x1f * extract<7:0>(v10869))
  t633 = (0x20 * extract<7:0>(v10869))
  t634 = (0x21 * extract<7:0>(v10869))
  t635 = (0x22 * extract<7:0>(v10869))
  t636 = (0x23 * extract<7:0>(v10869))
  t637 = (0x24 * extract<7:0>(v10869))
  t638 = (0x25 * extract<7:0>(v10869))
  t639 = (0x26 * extract<7:0>(v10869))
  t640 = (0x27 * extract<7:0>(v10869))
  t641 = (0x28 * extract<7:0>(v10869))
  t642 = (0x29 * extract<7:0>(v10869))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142365ec6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f61f8a: mov rbp, rsp
    rbp = v2770;

    // 0x140f61f9b: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140f61fa3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f61fab: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140f61ff1: add rcx, rdx
    rcx = v2847;

    // 0x140f61ffe: mov r8, rcx
    r8 = v2857;

    // 0x140f62001: mov r11, rcx
    r11 = v2857;

    // 0x140f62004: xor r8, rdi
    r8 = v2865;

    // 0x140f6200b: mov rcx, r8
    rcx = v2878;

    // 0x140f62012: mov rsi, r8
    rsi = v2878;

    // 0x140f62026: mov r10, r11
    r10 = v2869;

    // 0x140f62029: xor r10, r9
    r10 = v2907;

    // 0x140f62030: mov rcx, r10
    rcx = v2918;

    // 0x140f62037: mov rax, r10
    rax = v2918;

    // 0x140f62066: mov r9, rcx
    r9 = v2980;

    // 0x140f6207a: mov rsi, r11
    rsi = v2869;

    // 0x140f6207d: xor rsi, rdi
    rsi = v3000;

    // 0x140f62084: mov rcx, rsi
    rcx = v3011;

    // 0x140f6208b: mov r8, rsi
    r8 = v3011;

    // 0x140f62092: mov r14, rdx
    r14 = v2940;

    // 0x140f62098: mov r10, rbx
    r10 = v2803;

    // 0x140f620ef: mov r8, r11
    r8 = v2869;

    // 0x140f620f2: xor r8, rdi
    r8 = v3147;

    // 0x140f620f9: mov rcx, r8
    rcx = v3158;

    // 0x140f62100: mov r9, r8
    r9 = v3158;

    // 0x140f6212d: mov r9, rcx
    r9 = v3232;

    // 0x140f6219d: mov rcx, r8
    rcx = v3285;

    // 0x140f621c5: mov r10, rcx
    r10 = v3354;

    // 0x140f621d7: mov r8, r11
    r8 = v2869;

    // 0x140f62202: mov r10, r11
    r10 = v2869;

    // 0x140f6224c: mov r9, rax
    r9 = v3589;

    // 0x140f62256: mov rcx, r9
    rcx = v3607;

    // 0x140f6225d: mov rdi, r9
    rdi = v3607;

    // 0x140f62271: mov r11, rax
    r11 = v3589;

    // 0x140f6227b: mov rcx, r11
    rcx = v3647;

    // 0x140f62282: mov rbx, r11
    rbx = v3647;

    // 0x140f622c1: mov r9, rax
    r9 = v3589;

    // 0x140f622cb: mov rcx, r9
    rcx = v3742;

    // 0x140f622d2: mov r10, r9
    r10 = v3742;

    // 0x140f62313: mov rcx, rax
    rcx = v3824;

    // 0x140f6231a: mov r9, rax
    r9 = v3824;

    // 0x140f6235f: or rax, r15
    rax = v3360;

    // 0x140f62362: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3055;

    // 0x140f6236e: mov r9, rax
    r9 = v3935;

    // 0x140f62383: mov r11, rax
    r11 = v3969;

    // 0x140f62386: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x140f6238d: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x140f623ae: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2803;

    // 0x140f623bb: sub rsi, rdi
    rsi = v4015;

    // 0x140f623c1: add r12, rdi
    r12 = v4031;

    // 0x140f623c8: add r12, rsi
    r12 = v4039;

    // 0x140f623e9: mov r12, rbx
    r12 = v3942;

    // 0x140f623f7: sub rsi, rdi
    rsi = v4097;

    // 0x140f623fd: add rax, rdi
    rax = v4113;

    // 0x140f62400: mov r15, r11
    r15 = v3971;

    // 0x140f62407: add rax, rsi
    rax = v4121;

    // 0x140f62433: sub rsi, rdi
    rsi = v4179;

    // 0x140f62439: add rax, rdi
    rax = v4195;

    // 0x140f62440: add rax, rsi
    rax = v4203;

    // 0x140f6249a: sub rsi, rdi
    rsi = v4307;

    // 0x140f624a0: add rax, rdi
    rax = v4323;

    // 0x140f624a7: add rax, rsi
    rax = v4331;

    // 0x140f624cb: sub r8, rdx
    r8 = v4379;

    // 0x140f624ce: add rax, rdx
    rax = v4387;

    // 0x140f624d5: add rax, r8
    rax = v4407;

    // 0x140f624f9: mov rbx, r10
    rbx = v4005;

    // 0x140f62510: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x140f62514: mov rdi, rax
    rdi = v4480;

    // 0x140f62517: xor rdi, rsi
    rdi = v4478;

    // 0x140f6251e: mov rcx, rdi
    rcx = v4491;

    // 0x140f62525: mov rdx, rdi
    rdx = v4491;

    // 0x140f6253c: mov r8, rax
    r8 = v4480;

    // 0x140f6253f: xor r8, rdi
    r8 = v4527;

    // 0x140f62546: mov rcx, r8
    rcx = v4538;

    // 0x140f6254d: mov r10, r8
    r10 = v4538;

    // 0x140f6256c: mov r8, rax
    r8 = v4480;

    // 0x140f6256f: xor r8, rsi
    r8 = v4582;

    // 0x140f62576: mov rcx, r8
    rcx = v4593;

    // 0x140f6257d: mov rdi, r8
    rdi = v4593;

    // 0x140f625b6: sub rsi, rcx
    rsi = v4674;

    // 0x140f625c4: add rcx, qword ptr [rbp - 0x30]
    rcx = v4253;

    // 0x140f6260f: mov r11, r9
    r11 = v3950;

    // 0x140f62619: sub r14, r12
    r14 = v4813;

    // 0x140f62627: add r12, rsi
    r12 = v4769;

    // 0x140f6266b: mov r9, rax
    r9 = v4480;

    // 0x140f6266e: xor r9, rdi
    r9 = v4927;

    // 0x140f62675: mov rcx, r9
    rcx = v4938;

    // 0x140f6267c: mov r10, r9
    r10 = v4938;

    // 0x140f626bd: xor rax, r8
    rax = v5030;

    // 0x140f626c4: mov rcx, rax
    rcx = v5039;

    // 0x140f626cb: mov r10, rax
    r10 = v5039;

    // 0x140f62717: sub r14, rsi
    r14 = v5142;

    // 0x140f6271e: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140f62725: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f62734: mov r9, rax
    r9 = v5158;

    // 0x140f62737: xor r9, rdi
    r9 = t1;

    // 0x140f6273a: imul r9, rdi
    r9 = t2;

    // 0x140f6273e: mov rcx, r9
    rcx = v5171;

    // 0x140f62741: shr rcx, 0x3c
    rcx = t3;

    // 0x140f62745: mov rdx, r9
    rdx = v5171;

    // 0x140f62748: shr rdx, 0x20
    rdx = t4;

    // 0x140f6274c: shr rdx, cl
    rdx = t5;

    // 0x140f6274f: add r14, rsi
    r14 = v5138;

    // 0x140f62752: xor rdx, r9
    rdx = t6;

    // 0x140f62755: imul rdx, rdi
    rdx = t7;

    // 0x140f62763: mov rdi, rax
    rdi = v5158;

    // 0x140f62766: xor rdi, rsi
    rdi = t8;

    // 0x140f62769: imul rdi, rsi
    rdi = t9;

    // 0x140f6276d: mov rcx, rdi
    rcx = v5230;

    // 0x140f62770: shr rcx, 0x3c
    rcx = t10;

    // 0x140f62774: mov r9, rdi
    r9 = v5230;

    // 0x140f62777: shr r9, 0x20
    r9 = t11;

    // 0x140f6277b: shr r9, cl
    r9 = t12;

    // 0x140f6277e: xor r9, rdi
    r9 = t13;

    // 0x140f62781: imul r9, rsi
    r9 = t14;

    // 0x140f62785: xor r9, rdx
    r9 = t15;

    // 0x140f62792: xor rsi, r9
    rsi = t16;

    // 0x140f6279f: mov r10, rax
    r10 = v5158;

    // 0x140f627a2: xor r10, r9
    r10 = t17;

    // 0x140f627a5: imul r10, r9
    r10 = t18;

    // 0x140f627a9: mov rcx, r10
    rcx = v5297;

    // 0x140f627ac: shr rcx, 0x3c
    rcx = t19;

    // 0x140f627b0: mov rdi, r10
    rdi = v5297;

    // 0x140f627b3: shr rdi, 0x20
    rdi = t20;

    // 0x140f627b7: shr rdi, cl
    rdi = t21;

    // 0x140f627ba: xor rdi, r10
    rdi = t22;

    // 0x140f627bd: imul rdi, r9
    rdi = t23;

    // 0x140f627c1: xor rdi, rdx
    rdi = t24;

    // 0x140f627ce: mov r10, rax
    r10 = v5158;

    // 0x140f627d8: xor r10, r9
    r10 = t25;

    // 0x140f627db: imul r10, r9
    r10 = t26;

    // 0x140f627df: mov rcx, r10
    rcx = v5366;

    // 0x140f627e2: shr rcx, 0x3c
    rcx = t27;

    // 0x140f627e6: mov r11, r10
    r11 = v5366;

    // 0x140f627e9: shr r11, 0x20
    r11 = t28;

    // 0x140f627ed: shr r11, cl
    r11 = t29;

    // 0x140f627fa: xor rcx, rdi
    rcx = t30;

    // 0x140f627fd: or rcx, rsi
    rcx = t31;

    // 0x140f62800: xor r11, r10
    r11 = t32;

    // 0x140f62803: imul r11, r9
    r11 = t33;

    // 0x140f62807: xor r11, rdx
    r11 = t34;

    // 0x140f62814: xor rsi, r11
    rsi = t35;

    // 0x140f62827: sub r11, r14
    r11 = v5447;

    // 0x140f62837: or rsi, rcx
    rsi = t36;

    // 0x140f6283a: sete dil
    rdi = t37;

    // 0x140f6283e: mov r8, rdi
    r8 = v5488;

    // 0x140f6284b: mov rdi, rax
    rdi = v5158;

    // 0x140f6284e: xor rdi, rsi
    rdi = t38;

    // 0x140f62851: imul rdi, rsi
    rdi = t39;

    // 0x140f62855: mov rcx, rdi
    rcx = v5503;

    // 0x140f62858: shr rcx, 0x3c
    rcx = t40;

    // 0x140f6285c: mov r9, rdi
    r9 = v5503;

    // 0x140f6285f: shr r9, 0x20
    r9 = t41;

    // 0x140f62863: shr r9, cl
    r9 = t42;

    // 0x140f62870: xor r9, rdi
    r9 = t43;

    // 0x140f62873: imul r9, rsi
    r9 = t44;

    // 0x140f62877: xor r9, rdx
    r9 = t45;

    // 0x140f62881: mov rax, r9
    rax = v5561;

    // 0x140f62884: sub rax, r14
    rax = v5579;

    // 0x140f62887: sub rax, r11
    rax = v5581;

    // 0x140f62894: add rcx, rax
    rcx = t46;

    // 0x140f6289b: mov rdx, rcx
    rdx = v5607;

    // 0x140f628ac: mov rcx, r13
    rcx = v2807;

    // 0x140f628e4: add r8, r14
    r8 = v5200;

    // 0x140f628f1: sub r9, r8
    r9 = v5691;

    // 0x140f628ff: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140f62918: mov rax, rdx
    rax = v5718;

    // 0x140f6291b: and rax, rdi
    rax = t47;

    // 0x140f6291e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140f6292d: imul rsi, rcx
    rsi = t48;

    // 0x140f62931: lea rcx, [rsi + rdx]
    rcx = t49;

    // 0x140f62935: and rcx, rdi
    rcx = t50;

    // 0x140f62938: shr rdx, 0x22
    rdx = t51;

    // 0x140f6293c: shr rsi, 0x22
    rsi = t52;

    // 0x140f62943: adc esi, edx
    rsi = t53;

    // 0x140f62945: shl rsi, 0x22
    rsi = t54;

    // 0x140f62949: or rsi, rcx
    rsi = t55;

    // 0x140f62956: mov r10, rsi
    r10 = v5806;

    // 0x140f62959: mov rdi, rsi
    rdi = v5806;

    // 0x140f6295c: xor r10, rax
    r10 = t56;

    // 0x140f6295f: imul r10, rax
    r10 = t57;

    // 0x140f62963: mov rcx, r10
    rcx = v5826;

    // 0x140f62966: shr rcx, 0x3c
    rcx = t58;

    // 0x140f6296a: mov rsi, r10
    rsi = v5826;

    // 0x140f6296d: shr rsi, 0x20
    rsi = t59;

    // 0x140f62971: shr rsi, cl
    rsi = t60;

    // 0x140f62974: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140f6297f: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140f6298b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140f62997: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140f629a3: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140f629b2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140f629c8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4051;

    // 0x140f629d7: xor rsi, r10
    rsi = t61;

    // 0x140f629da: imul rsi, rax
    rsi = t62;

    // 0x140f629e8: mov rdx, rdi
    rdx = v5817;

    // 0x140f629eb: mov rbx, rdi
    rbx = v5817;

    // 0x140f629ee: xor rdx, r10
    rdx = t63;

    // 0x140f629f1: imul rdx, r10
    rdx = t64;

    // 0x140f629f5: mov rcx, rdx
    rcx = v5970;

    // 0x140f629f8: shr rcx, 0x3c
    rcx = t65;

    // 0x140f629fc: mov rax, rdx
    rax = v5970;

    // 0x140f629ff: shr rax, 0x20
    rax = t66;

    // 0x140f62a03: shr rax, cl
    rax = t67;

    // 0x140f62a06: xor rax, rdx
    rax = t68;

    // 0x140f62a09: imul rax, r10
    rax = t69;

    // 0x140f62a0d: xor rax, rsi
    rax = t70;

    // 0x140f62a1a: mov rdx, rbx
    rdx = v5961;

    // 0x140f62a1d: xor rdx, rdi
    rdx = t71;

    // 0x140f62a20: imul rdx, rdi
    rdx = t72;

    // 0x140f62a24: mov rcx, rdx
    rcx = v6028;

    // 0x140f62a27: shr rcx, 0x3c
    rcx = t73;

    // 0x140f62a2b: mov r10, rdx
    r10 = v6028;

    // 0x140f62a2e: shr r10, 0x20
    r10 = t74;

    // 0x140f62a32: shr r10, cl
    r10 = t75;

    // 0x140f62a3f: xor rcx, rax
    rcx = t76;

    // 0x140f62a42: xor r10, rdx
    r10 = t77;

    // 0x140f62a45: imul r10, rdi
    r10 = t78;

    // 0x140f62a49: xor r10, rsi
    r10 = t79;

    // 0x140f62a56: xor rax, r10
    rax = t80;

    // 0x140f62a59: or rax, rcx
    rax = t81;

    // 0x140f62a5c: sete al
    rax = t82;

    // 0x140f62a69: mov rdi, rbx
    rdi = v5961;

    // 0x140f62a73: xor rdi, rdx
    rdi = t83;

    // 0x140f62a76: imul rdi, rdx
    rdi = t84;

    // 0x140f62a7a: mov rcx, rdi
    rcx = v6124;

    // 0x140f62a7d: shr rcx, 0x3c
    rcx = t85;

    // 0x140f62a81: mov r10, rdi
    r10 = v6124;

    // 0x140f62a84: shr r10, 0x20
    r10 = t86;

    // 0x140f62a88: shr r10, cl
    r10 = t87;

    // 0x140f62a95: mov r15, qword ptr [rbp - 0x38]
    r15 = v4135;

    // 0x140f62a9d: xor r10, rdi
    r10 = t88;

    // 0x140f62aa0: imul r10, rdx
    r10 = t89;

    // 0x140f62aa4: and al, r13b
    rax = t90;

    // 0x140f62aa7: xor r10, rsi
    r10 = t91;

    // 0x140f62abc: sete cl
    rcx = t92;

    // 0x140f62ac4: mov r13, rcx
    r13 = v6205;

    // 0x140f62ad5: mov rdx, rbx
    rdx = v5961;

    // 0x140f62ad8: xor rdx, rax
    rdx = t93;

    // 0x140f62adb: imul rdx, rax
    rdx = t94;

    // 0x140f62adf: mov rcx, rdx
    rcx = v6236;

    // 0x140f62ae2: shr rcx, 0x3c
    rcx = t95;

    // 0x140f62ae6: mov rdi, rdx
    rdi = v6236;

    // 0x140f62ae9: shr rdi, 0x20
    rdi = t96;

    // 0x140f62aed: shr rdi, cl
    rdi = t97;

    // 0x140f62af0: xor rdi, rdx
    rdi = t98;

    // 0x140f62af3: imul rdi, rax
    rdi = t99;

    // 0x140f62af7: xor rdi, rsi
    rdi = t100;

    // 0x140f62b01: mov rax, rdi
    rax = v6276;

    // 0x140f62b04: sub rax, r14
    rax = v6294;

    // 0x140f62b07: sub rax, r11
    rax = v6296;

    // 0x140f62b0a: sub rax, qword ptr [rbp - 0x28]
    rax = v6304;

    // 0x140f62b0e: sub rax, r9
    rax = v6312;

    // 0x140f62b1b: add r15, rax
    r15 = t101;

    // 0x140f62b37: mov rdx, rax
    rdx = v6340;

    // 0x140f62b3a: mov r10, rax
    r10 = v6340;

    // 0x140f62b3d: xor rdx, r12
    rdx = v6344;

    // 0x140f62b44: mov rcx, rdx
    rcx = v6357;

    // 0x140f62b4b: mov rax, rdx
    rax = v6357;

    // 0x140f62b5f: mov rdi, r10
    rdi = v6348;

    // 0x140f62b62: mov rbx, r10
    rbx = v6348;

    // 0x140f62b65: xor rdi, rsi
    rdi = v6386;

    // 0x140f62b6c: mov rcx, rdi
    rcx = v6399;

    // 0x140f62b73: mov r10, rdi
    r10 = v6399;

    // 0x140f62ba5: mov rdi, rbx
    rdi = v6390;

    // 0x140f62ba8: xor rdi, rsi
    rdi = v6466;

    // 0x140f62baf: mov rcx, rdi
    rcx = v6477;

    // 0x140f62bb6: mov r10, rdi
    r10 = v6477;

    // 0x140f62bec: mov rsi, rbx
    rsi = v6390;

    // 0x140f62bf3: xor rsi, rdx
    rsi = v6546;

    // 0x140f62bfa: mov rcx, rsi
    rcx = v6568;

    // 0x140f62c01: mov rdi, rsi
    rdi = v6568;

    // 0x140f62c15: mov r10, qword ptr [rbp - 0x30]
    r10 = v4253;

    // 0x140f62c19: mov r13, qword ptr [rbp - 0x68]
    r13 = v4215;

    // 0x140f62c21: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4684;

    // 0x140f62c28: mov r13, qword ptr [rbp - 0x80]
    r13 = v4699;

    // 0x140f62c59: mov rdi, rdx
    rdi = v6670;

    // 0x140f62c66: mov rsi, rbx
    rsi = v6390;

    // 0x140f62c69: xor rsi, rdx
    rsi = v6679;

    // 0x140f62c70: mov rcx, rsi
    rcx = v6690;

    // 0x140f62c77: mov r10, rsi
    r10 = v6690;

    // 0x140f62c7e: shr r10, cl
    r10 = v6705;

    // 0x140f62c92: mov rax, r10
    rax = v6730;

    // 0x140f62c95: sub rax, r14
    rax = v6748;

    // 0x140f62c98: sub rax, r11
    rax = v6750;

    // 0x140f62c9b: sub rax, qword ptr [rbp - 0x28]
    rax = v6758;

    // 0x140f62c9f: sub rax, r9
    rax = v6766;

    // 0x140f62ca2: sub rax, r15
    rax = v6774;

    // 0x140f62cb2: add r8, qword ptr [rbp - 0xe8]
    r8 = v5855;

    // 0x140f62cb9: add r8, r9
    r8 = v6800;

    // 0x140f62cbc: add r8, r15
    r8 = v6808;

    // 0x140f62cd0: mov r13, rdi
    r13 = v6677;

    // 0x140f62cd3: add rax, rcx
    rax = v6826;

    // 0x140f62cdf: mov r8, qword ptr [rbp - 0x50]
    r8 = v5894;

    // 0x140f62ce3: mov eax, r8d
    rax = t102;

    // 0x140f62ce6: and eax, edx
    rax = t103;

    // 0x140f62ce8: add eax, eax
    rax = t104;

    // 0x140f62cea: lea esi, [r8 + rdx]
    rsi = t105;

    // 0x140f62cf3: and esi, ecx
    rsi = t106;

    // 0x140f62cf5: neg eax
    rax = t107;

    // 0x140f62cf7: add eax, r8d
    rax = t108;

    // 0x140f62cfa: add eax, 0x50482
    rax = t109;

    // 0x140f62cff: and eax, ecx
    rax = t110;

    // 0x140f62d07: mov rdi, r8
    rdi = v6861;

    // 0x140f62d0a: shr rdi, 0x16
    rdi = t111;

    // 0x140f62d0e: mov rcx, r8
    rcx = v6861;

    // 0x140f62d11: mov r10, r8
    r10 = v6861;

    // 0x140f62d14: shr rcx, 0x15
    rcx = t112;

    // 0x140f62d18: and ecx, 0x30a1c4
    rcx = t113;

    // 0x140f62d23: setb r8b
    r8 = t114;

    // 0x140f62d2b: seta dl
    rdx = t115;

    // 0x140f62d38: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4769;

    // 0x140f62d3c: mov r9, qword ptr [rbp - 0x120]
    r9 = v4343;

    // 0x140f62d47: add edi, r8d
    rdi = t116;

    // 0x140f62d4f: lea r9d, [rdi + rsi]
    r9 = t117;

    // 0x140f62d53: mov r12d, r9d
    r12 = t117;

    // 0x140f62d56: and r12d, r14d
    r12 = t118;

    // 0x140f62d59: sub r9d, ecx
    r9 = t119;

    // 0x140f62d5c: sub r9d, edx
    r9 = t120;

    // 0x140f62d5f: and r14d, r9d
    r14 = t121;

    // 0x140f62d62: shl r9, 0x16
    r9 = t122;

    // 0x140f62d66: or rax, r9
    rax = t123;

    // 0x140f62d69: mov r15, r10
    r15 = v6944;

    // 0x140f62d6c: mov r9, r10
    r9 = v6944;

    // 0x140f62d6f: shr r9, 0x2c
    r9 = t124;

    // 0x140f62d73: shr r15, 0x2b
    r15 = t125;

    // 0x140f62d77: and r15d, 0xc9eb4
    r15 = t126;

    // 0x140f62d84: setb r10b
    r10 = t127;

    // 0x140f62d91: sete r11b
    r11 = t128;

    // 0x140f62d95: and r11d, r8d
    r11 = t129;

    // 0x140f62d98: or r11d, r10d
    r11 = t130;

    // 0x140f62da0: seta sil
    rsi = t131;

    // 0x140f62da4: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4829;

    // 0x140f62dab: mov r8, qword ptr [rbp - 0x10]
    r8 = v4844;

    // 0x140f62db3: or ecx, edx
    rcx = t132;

    // 0x140f62db5: neg ecx
    rcx = t133;

    // 0x140f62dbf: sete dil
    rdi = t134;

    // 0x140f62dc3: and edi, edx
    rdi = t135;

    // 0x140f62dc5: or edi, esi
    rdi = t136;

    // 0x140f62dc7: or edi, r15d
    rdi = t137;

    // 0x140f62dca: add r11d, r9d
    r11 = t138;

    // 0x140f62dcd: sub r11d, edi
    r11 = t139;

    // 0x140f62dda: and rax, rcx
    rax = t140;

    // 0x140f62ddd: add r11d, 0xe4f5a
    r11 = t141;

    // 0x140f62de4: shl r11, 0x2c
    r11 = t142;

    // 0x140f62de8: or rax, r11
    rax = t143;

    // 0x140f62deb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3232;

    // 0x140f62df8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3902;

    // 0x140f62e0e: mov r8, rdx
    r8 = v7292;

    // 0x140f62e16: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5868;

    // 0x140f62e1d: mov rcx, r11
    rcx = v7355;

    // 0x140f62e20: sub rcx, rax
    rcx = t144;

    // 0x140f62e23: mov rdx, rcx
    rdx = v7359;

    // 0x140f62e26: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5120;

    // 0x140f62e31: add rax, rdx
    rax = v7283;

    // 0x140f62e45: mov r10, qword ptr [rbp - 0x148]
    r10 = v4419;

    // 0x140f62e4c: mov rbx, qword ptr [rbp - 0x140]
    rbx = v4459;

    // 0x140f62e69: mov r8, qword ptr [rbp - 0x90]
    r8 = v2869;

    // 0x140f62e7b: or rsi, r8
    rsi = v7449;

    // 0x140f62e8c: sub rdi, rax
    rdi = t145;

    // 0x140f62e8f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3950;

    // 0x140f62e97: add rdx, rdi
    rdx = v7481;

    // 0x140f62e9a: mov r9, rdi
    r9 = v7481;

    // 0x140f62e9d: sub rcx, rdx
    rcx = v7359;

    // 0x140f62eaa: imul rdx, r11
    rdx = t146;

    // 0x140f62eae: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5532;

    // 0x140f62eb5: mov r14, r8
    r14 = v7509;

    // 0x140f62eb8: mov r11, qword ptr [rbp - 0x48]
    r11 = v5457;

    // 0x140f62ebc: or r14, r11
    r14 = v7513;

    // 0x140f62ec7: sub rdx, rax
    rdx = t147;

    // 0x140f62eca: sub rdx, rcx
    rdx = v7537;

    // 0x140f62ecd: sub rdx, rdi
    rdx = v7545;

    // 0x140f62ed0: add r9, rax
    r9 = v7375;

    // 0x140f62ed3: add r9, rcx
    r9 = v7561;

    // 0x140f62ed6: mov r10, qword ptr [rbp - 0x38]
    r10 = v6205;

    // 0x140f62eda: mov rcx, r10
    rcx = v7577;

    // 0x140f62ee1: or rcx, r13
    rcx = v6838;

    // 0x140f62ee4: mov rax, rcx
    rax = v7592;

    // 0x140f62eee: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5701;

    // 0x140f62ef2: or rax, rbx
    rax = v7612;

    // 0x140f62ef9: add r9, rdx
    r9 = v7569;

    // 0x140f62f0d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5158;

    // 0x140f62f14: imul rdx, r9
    rdx = t148;

    // 0x140f62f1c: add rdx, r9
    rdx = v7646;

    // 0x140f62f26: mov rax, qword ptr [rbp - 0x128]
    rax = v5103;

    // 0x140f62f34: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5001;

    // 0x140f62f3e: mov rax, r11
    rax = v7513;

    // 0x140f62f41: or rax, rbx
    rax = v7612;

    // 0x140f62f44: or rax, rcx
    rax = v7592;

    // 0x140f62f4b: or rdx, r8
    rdx = v7686;

    // 0x140f62f4e: mov r12, r8
    r12 = v7509;

    // 0x140f62f51: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3360;

    // 0x140f62f58: or rdx, r9
    rdx = v7720;

    // 0x140f62f5b: or rdx, rax
    rdx = v7731;

    // 0x140f62f5e: mov r11, qword ptr [rbp - 0x170]
    r11 = v3917;

    // 0x140f62f65: or rdx, r11
    rdx = v7738;

    // 0x140f62f72: imul rax, rdx
    rax = v7754;

    // 0x140f62fa5: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3285;

    // 0x140f62fbb: or rax, rdi
    rax = v7818;

    // 0x140f62fbe: or r14, r15
    r14 = v7369;

    // 0x140f62fc1: or r14, rsi
    r14 = v7479;

    // 0x140f62fc4: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x140f62fcf: add r8, rax
    r8 = v7825;

    // 0x140f62fd8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5920;

    // 0x140f62fdc: and rsi, r14
    rsi = t149;

    // 0x140f62fe9: imul rdx, rsi
    rdx = t150;

    // 0x140f62ff7: imul rdi, rsi
    rdi = t151;

    // 0x140f63005: imul rcx, rsi
    rcx = t152;

    // 0x140f63009: sub rdx, r8
    rdx = t153;

    // 0x140f63010: sub rdi, r8
    rdi = t154;

    // 0x140f63013: sub rcx, r8
    rcx = t155;

    // 0x140f63016: lea rsi, [r8 + rdx]
    rsi = v7860;

    // 0x140f6301a: sub rdi, rdx
    rdi = v7909;

    // 0x140f6301d: sub rcx, rdx
    rcx = v7917;

    // 0x140f63024: add rsi, rdi
    rsi = v7925;

    // 0x140f63027: sub rcx, rdi
    rcx = v7935;

    // 0x140f6302e: add rcx, rsi
    rcx = v7947;

    // 0x140f63035: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2803;

    // 0x140f6303c: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4274;

    // 0x140f63046: add rdx, qword ptr [rbp - 0x108]
    rdx = t156;

    // 0x140f6304d: mov r8, rdx
    r8 = v7998;

    // 0x140f63050: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7702;

    // 0x140f63054: or rcx, r12
    rcx = v7727;

    // 0x140f6305b: mov rdx, r9
    rdx = v7729;

    // 0x140f6305e: or rdx, r15
    rdx = v7369;

    // 0x140f63061: or rdx, rcx
    rdx = v8010;

    // 0x140f63064: or rdx, r11
    rdx = v7745;

    // 0x140f6306b: add rdx, qword ptr [rbp - 0x30]
    rdx = v4253;

    // 0x140f63080: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5907;

    // 0x140f63087: imul rax, rcx
    rax = t157;

    // 0x140f6308b: sub rcx, qword ptr [rbp - 0x168]
    rcx = t158;

    // 0x140f63092: mov r11, qword ptr [rbp - 0x160]
    r11 = v4729;

    // 0x140f6309c: add rax, r11
    rax = t159;

    // 0x140f630a3: mov r12, r15
    r12 = v7369;

    // 0x140f630a6: sub rcx, rax
    rcx = v8082;

    // 0x140f630b3: add rcx, rdx
    rcx = t160;

    // 0x140f630b6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5894;

    // 0x140f630ba: mov rdx, rbx
    rdx = v8132;

    // 0x140f630bd: mov r10, qword ptr [rbp - 0x110]
    r10 = v5881;

    // 0x140f630c4: and rdx, r10
    rdx = t161;

    // 0x140f630c7: add rdx, rdx
    rdx = t162;

    // 0x140f630ca: lea rdi, [rbx + r10]
    rdi = t163;

    // 0x140f630ce: mov r9, rdi
    r9 = v8153;

    // 0x140f630d1: sub rdi, rdx
    rdi = t164;

    // 0x140f630d4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7762;

    // 0x140f630d8: imul rdx, rbx
    rdx = v8132;

    // 0x140f630e0: mov rsi, r10
    rsi = v8136;

    // 0x140f630e3: mov r8, r10
    r8 = v8136;

    // 0x140f630e6: shr r10, 0x21
    r10 = t165;

    // 0x140f630ea: mov rdx, r10
    rdx = v8186;

    // 0x140f630ed: mov r10, rbx
    r10 = v8132;

    // 0x140f630f0: shr rbx, 0x21
    rbx = t166;

    // 0x140f630f4: and ebx, edx
    rbx = t167;

    // 0x140f630f6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3950;

    // 0x140f630fa: or rdx, qword ptr [rbp - 0x28]
    rdx = v7515;

    // 0x140f6310c: and rsi, r13
    rsi = t168;

    // 0x140f6310f: and r9, r13
    r9 = t169;

    // 0x140f63112: shr r10, 0x22
    r10 = t170;

    // 0x140f63116: shr r8, 0x22
    r8 = t171;

    // 0x140f6311d: adc r8d, r10d
    r8 = t172;

    // 0x140f63120: and rdi, r13
    rdi = t173;

    // 0x140f63126: sbb r8d, ebx
    r8 = t174;

    // 0x140f63129: shl r8, 0x22
    r8 = t175;

    // 0x140f6312d: or r8, rdi
    r8 = t176;

    // 0x140f6313a: imul rsi, r8
    rsi = t177;

    // 0x140f6313e: add rsi, r11
    rsi = t178;

    // 0x140f63141: sub rsi, rax
    rsi = v8316;

    // 0x140f63144: sub rsi, rdx
    rsi = v8324;

    // 0x140f6314c: sub rcx, rdx
    rcx = v8124;

    // 0x140f6314f: sub rcx, rsi
    rcx = v8344;

    // 0x140f6315a: add rax, qword ptr [rbp - 0x20]
    rax = v4769;

    // 0x140f6315e: add rax, rdx
    rax = v8364;

    // 0x140f63161: add rax, rsi
    rax = v8372;

    // 0x140f63164: add rax, rcx
    rax = v8380;

    // 0x140f63175: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2807;

    // 0x140f6317f: mov r15, qword ptr [rbp - 0x60]
    r15 = v5920;

    // 0x140f63183: mov rdi, r15
    rdi = v8418;

    // 0x140f63186: sub rdi, rax
    rdi = t179;

    // 0x140f63189: mov rcx, rax
    rcx = v8411;

    // 0x140f63196: add rdi, rax
    rdi = t180;

    // 0x140f63199: mov rsi, r12
    rsi = v8112;

    // 0x140f631a0: add rcx, rsi
    rcx = v8430;

    // 0x140f631a3: mov r12, rcx
    r12 = v8448;

    // 0x140f631aa: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6390;

    // 0x140f631bb: mov r9, r14
    r9 = v8471;

    // 0x140f631be: xor r9, r8
    r9 = v8478;

    // 0x140f631c5: mov rcx, r9
    rcx = v8489;

    // 0x140f631cc: mov rdx, r9
    rdx = v8489;

    // 0x140f631d6: sub rdi, rsi
    rdi = v8434;

    // 0x140f631ea: mov r8, r14
    r8 = v8471;

    // 0x140f631ed: xor r8, rsi
    r8 = v8537;

    // 0x140f631f4: mov rcx, r8
    rcx = v8548;

    // 0x140f631fb: mov r9, r8
    r9 = v8548;

    // 0x140f63226: mov r9, r14
    r9 = v8471;

    // 0x140f63229: xor r9, rsi
    r9 = v8604;

    // 0x140f63230: mov rcx, r9
    rcx = v8615;

    // 0x140f63237: mov r10, r9
    r10 = v8615;

    // 0x140f63262: xor r14, r9
    r14 = v8671;

    // 0x140f63269: mov rcx, r14
    rcx = v8680;

    // 0x140f63270: mov r10, r14
    r10 = v8680;

    // 0x140f6329e: mov rcx, r15
    rcx = v8418;

    // 0x140f632a1: imul r13, r15
    r13 = t181;

    // 0x140f632a5: movzx r8d, cl
    r8 = t182;

    // 0x140f632ad: sub r13, r12
    r13 = t183;

    // 0x140f632ba: add r13, rcx
    r13 = t184;

    // 0x140f632c2: sub rdi, r13
    rdi = v8518;

    // 0x140f632d5: sub r8d, r11d
    r8 = t185;

    // 0x140f632d8: add r8d, 0xe55fb242
    r8 = t186;

    // 0x140f632e6: mov rcx, rbx
    rcx = v8469;

    // 0x140f632f8: mov rsi, rbx
    rsi = v8469;

    // 0x140f63342: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5961;

    // 0x140f63349: mov rax, rsi
    rax = v8984;

    // 0x140f6334c: xor rax, rdx
    rax = t187;

    // 0x140f6334f: imul rax, rdx
    rax = t188;

    // 0x140f63353: mov rcx, rax
    rcx = v8995;

    // 0x140f63356: shr rcx, 0x3c
    rcx = t189;

    // 0x140f6335a: mov r10, rax
    r10 = v8995;

    // 0x140f6335d: shr r10, 0x20
    r10 = t190;

    // 0x140f63361: shr r10, cl
    r10 = t191;

    // 0x140f63364: xor eax, r10d
    rax = t192;

    // 0x140f63367: imul edx, eax
    rdx = t193;

    // 0x140f63374: xor rsi, r9
    rsi = t194;

    // 0x140f63377: imul rsi, r9
    rsi = t195;

    // 0x140f6337b: mov rcx, rsi
    rcx = v9046;

    // 0x140f6337e: shr rcx, 0x3c
    rcx = t196;

    // 0x140f63382: mov r10, rsi
    r10 = v9046;

    // 0x140f63385: shr r10, 0x20
    r10 = t197;

    // 0x140f63389: shr r10, cl
    r10 = t198;

    // 0x140f6338c: xor esi, r10d
    rsi = t199;

    // 0x140f6338f: imul r9d, esi
    r9 = t200;

    // 0x140f63393: xor r9d, edx
    r9 = t201;

    // 0x140f633a7: mov esi, r9d
    rsi = t201;

    // 0x140f633aa: xor r9b, 0x1e
    r9 = t202;

    // 0x140f633ae: add r9b, 0x61
    r9 = t203;

    // 0x140f633b2: mov ecx, r9d
    rcx = t204;

    // 0x140f633b5: mov rax, qword ptr [rbp - 0x58]
    rax = v6390;

    // 0x140f633b9: sub cl, al
    rcx = t205;

    // 0x140f633de: imul edx, r8d
    rdx = t186;

    // 0x140f633e2: mov rax, qword ptr [rbp - 0x60]
    rax = v8796;

    // 0x140f633e6: add edx, eax
    rdx = t206;

    // 0x140f633e8: add edx, 0x1aa04dbe
    rdx = t207;

    // 0x140f633f8: imul r14, rdx
    r14 = t208;

    // 0x140f633fc: add r13, qword ptr [rbp - 0x20]
    r13 = v8448;

    // 0x140f63400: add r13, rdi
    r13 = v9242;

    // 0x140f63403: mov edx, r9d
    rdx = t209;

    // 0x140f63406: shr dl, 6
    rdx = t210;

    // 0x140f63409: sub dl, bl
    rdx = t210;

    // 0x140f6340b: sub r14, r13
    r14 = t211;

    // 0x140f63418: add r14, rax
    r14 = t212;

    // 0x140f63420: xor esi, 0x1beacb7c
    rsi = t213;

    // 0x140f6342a: mov eax, dword ptr [rbp - 0x18]
    rax = t182;

    // 0x140f6342d: sub eax, esi
    rax = t214;

    // 0x140f6342f: add eax, 0x2aab67bf
    rax = t215;

    // 0x140f63437: mov edi, r9d
    rdi = t216;

    // 0x140f6343a: shr dil, 3
    rdi = t217;

    // 0x140f6343e: and cl, 7
    rcx = t218;

    // 0x140f63444: seta r8b
    r8 = t219;

    // 0x140f63448: add dil, r8b
    rdi = t220;

    // 0x140f6344b: mov ebx, edi
    rbx = t221;

    // 0x140f6344d: sub bl, r11b
    rbx = t222;

    // 0x140f63450: mov esi, ebx
    rsi = t223;

    // 0x140f63452: and sil, 7
    rsi = t224;

    // 0x140f63459: seta al
    rax = t225;

    // 0x140f63460: sete sil
    rsi = t226;

    // 0x140f63464: and sil, r8b
    rsi = t227;

    // 0x140f63467: or sil, al
    rsi = t228;

    // 0x140f6346a: add sil, dl
    rsi = t229;

    // 0x140f6346d: shl bl, 3
    rbx = t230;

    // 0x140f63470: or bl, cl
    rbx = t231;

    // 0x140f63472: mov edx, esi
    rdx = t232;

    // 0x140f63474: shl sil, 6
    rsi = t233;

    // 0x140f63478: and bl, 0x3f
    rbx = t234;

    // 0x140f6347b: or bl, sil
    rbx = t235;

    // 0x140f6347e: movzx esi, bl
    rsi = t236;

    // 0x140f6348b: mov r11, rsi
    r11 = v9481;

    // 0x140f6348e: xor r11, rax
    r11 = t237;

    // 0x140f63491: imul r11, rax
    r11 = t238;

    // 0x140f63495: mov rcx, r11
    rcx = v9494;

    // 0x140f63498: shr rcx, 0x3c
    rcx = t239;

    // 0x140f6349c: mov r8, r11
    r8 = v9494;

    // 0x140f6349f: shr r8, 0x20
    r8 = t240;

    // 0x140f634a3: shr r8, cl
    r8 = t241;

    // 0x140f634b0: mov r15, rsi
    r15 = v9481;

    // 0x140f634b3: xor r15, rbx
    r15 = t242;

    // 0x140f634b6: imul r15, rbx
    r15 = t243;

    // 0x140f634ba: mov rcx, r15
    rcx = v9534;

    // 0x140f634bd: shr rcx, 0x3c
    rcx = t244;

    // 0x140f634c1: mov rdi, r15
    rdi = v9534;

    // 0x140f634c4: shr rdi, 0x20
    rdi = t245;

    // 0x140f634c8: shr rdi, cl
    rdi = t246;

    // 0x140f634cb: xor r8, r11
    r8 = t247;

    // 0x140f634ce: imul r8, rax
    r8 = t248;

    // 0x140f634d2: xor rdi, r15
    rdi = t249;

    // 0x140f634d5: imul rdi, rbx
    rdi = t250;

    // 0x140f634d9: xor r8, rdi
    r8 = t251;

    // 0x140f634e6: xor rax, r8
    rax = t252;

    // 0x140f634f3: mov r11, rsi
    r11 = v9481;

    // 0x140f634f6: xor r11, r8
    r11 = t253;

    // 0x140f634f9: imul r11, r8
    r11 = t254;

    // 0x140f634fd: mov rcx, r11
    rcx = v9612;

    // 0x140f63500: shr rcx, 0x3c
    rcx = t255;

    // 0x140f63504: mov rbx, r11
    rbx = v9612;

    // 0x140f63507: shr rbx, 0x20
    rbx = t256;

    // 0x140f6350b: shr rbx, cl
    rbx = t257;

    // 0x140f6350e: xor rbx, r11
    rbx = t258;

    // 0x140f63511: imul rbx, r8
    rbx = t259;

    // 0x140f63515: xor rbx, rdi
    rbx = t260;

    // 0x140f63522: xor r8, rbx
    r8 = t261;

    // 0x140f63525: or r8, rax
    r8 = t262;

    // 0x140f63532: xor rsi, rax
    rsi = t263;

    // 0x140f63535: imul rsi, rax
    rsi = t264;

    // 0x140f63539: mov rcx, rsi
    rcx = v9684;

    // 0x140f6353c: shr rcx, 0x3c
    rcx = t265;

    // 0x140f63540: mov r11, rsi
    r11 = v9684;

    // 0x140f63543: shr r11, 0x20
    r11 = t266;

    // 0x140f63547: shr r11, cl
    r11 = t267;

    // 0x140f6354a: xor r11, rsi
    r11 = t268;

    // 0x140f6354d: imul r11, rax
    r11 = t269;

    // 0x140f63551: xor r11, rdi
    r11 = t270;

    // 0x140f6355e: xor rcx, r11
    rcx = t271;

    // 0x140f63561: and dl, 2
    rdx = t272;

    // 0x140f63564: shr dl, 1
    rdx = t273;

    // 0x140f63566: shr r9b, 7
    r9 = t274;

    // 0x140f6356a: xor r10b, r9b
    r10 = t275;

    // 0x140f6356d: mov ebx, r9d
    rbx = t276;

    // 0x140f63570: xor bl, dl
    rbx = t277;

    // 0x140f63572: and bl, r10b
    rbx = t278;

    // 0x140f63575: xor bl, dl
    rbx = t279;

    // 0x140f63577: or rcx, r8
    rcx = t280;

    // 0x140f6357a: not bl
    rbx = t281;

    // 0x140f6357c: setne cl
    rcx = t282;

    // 0x140f6357f: and cl, bl
    rcx = t283;

    // 0x140f63581: xor r9b, cl
    r9 = t284;

    // 0x140f63584: and r9b, r10b
    r9 = t285;

    // 0x140f6358a: movzx eax, r9b
    rax = t286;

    // 0x140f6358e: imul eax, dword ptr [rbp - 0x18]
    rax = t287;

    // 0x140f63592: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9299;

    // 0x140f63596: add eax, ecx
    rax = t288;

    // 0x140f63598: add eax, 0xd5549841
    rax = t289;

    // 0x140f6359d: add r14, r13
    r14 = v9250;

    // 0x140f635aa: imul rdx, rax
    rdx = t290;

    // 0x140f635b8: imul rsi, rax
    rsi = t291;

    // 0x140f635c9: add rdx, rax
    rdx = v9870;

    // 0x140f635cc: add rsi, rax
    rsi = v9876;

    // 0x140f635cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v6205;

    // 0x140f635d7: sub rsi, rdx
    rsi = v9898;

    // 0x140f635da: add rdx, r14
    rdx = v9860;

    // 0x140f635ea: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6838;

    // 0x140f635f2: add rcx, rsi
    rcx = v9940;

    // 0x140f635f5: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5718;

    // 0x140f635fc: sub rdx, qword ptr [rbp - 0x1a8]
    rdx = t292;

    // 0x140f6360d: add rax, rdx
    rax = t293;

    // 0x140f63610: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3214;

    // 0x140f6362a: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3882;

    // 0x140f63647: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140f6364e: mov r9, qword ptr [rbp - 0x68]
    r9 = v6840;

    // 0x140f63656: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7625;

    // 0x140f63662: mov r9, qword ptr [rbp - 0x98]
    r9 = v7656;

    // 0x140f6366e: mov r9, qword ptr [rbp - 0x10]
    r9 = v8167;

    // 0x140f6367a: mov r9, qword ptr [rbp - 0x40]
    r9 = v7967;

    // 0x140f63686: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8055;

    // 0x140f63695: mov r9, qword ptr [rbp - 0x30]
    r9 = v8388;

    // 0x140f636af: or rsi, qword ptr [rbp - 0x48]
    rsi = v8010;

    // 0x140f636b7: add rsi, qword ptr [rbp - 0x1b8]
    rsi = v3326;

    // 0x140f636ee: mov r9, qword ptr [rbp - 0x188]
    r9 = v4863;

    // 0x140f636f8: mov r15, qword ptr [rbp - 0x70]
    r15 = v3950;

    // 0x140f63700: lea rdx, [r9 + rcx]
    rdx = v10191;

    // 0x140f63707: mov rsi, rdx
    rsi = v10209;

    // 0x140f6370a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5855;

    // 0x140f63717: mov r14, qword ptr [rbp - 0x28]
    r14 = v7515;

    // 0x140f6371f: sub rdx, rax
    rdx = v10209;

    // 0x140f6372f: mov r13, qword ptr [rbp - 0x78]
    r13 = v5701;

    // 0x140f63737: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6276;

    // 0x140f6373e: add rdi, rdx
    rdi = t294;

    // 0x140f63741: sub rdi, rsi
    rdi = v10269;

    // 0x140f63744: mov r11, rdi
    r11 = v10277;

    // 0x140f63751: add rdi, r11
    rdi = t295;

    // 0x140f6375f: sub rdx, rsi
    rdx = v10297;

    // 0x140f63762: sub rdx, rdi
    rdx = v10309;

    // 0x140f63772: mov rdx, r9
    rdx = v10191;

    // 0x140f63778: add rdx, rcx
    rdx = v10337;

    // 0x140f6377b: add rdx, rax
    rdx = v10345;

    // 0x140f6377e: add rdx, rsi
    rdx = v10353;

    // 0x140f63781: add rdx, rdi
    rdx = v10361;

    // 0x140f63795: add rax, r8
    rax = v10379;

    // 0x140f637aa: add rax, qword ptr [rbp - 0x180]
    rax = t296;

    // 0x140f637b9: mov rdx, r10
    rdx = v10219;

    // 0x140f637bc: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2803;

    // 0x140f637d3: add rcx, rax
    rcx = v10438;

    // 0x140f637ef: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5120;

    // 0x140f63804: lea rax, [r9 + r11]
    rax = v10481;

    // 0x140f6380c: sub r9, rax
    r9 = v10477;

    // 0x140f63819: add rdx, r9
    rdx = v10497;

    // 0x140f6382e: sub r9, rdx
    r9 = v10489;

    // 0x140f63831: add rdi, r9
    rdi = v10511;

    // 0x140f63838: sub r9, rdi
    r9 = v10517;

    // 0x140f63845: add r8, r9
    r8 = v10545;

    // 0x140f6384d: sub r9, r8
    r9 = v10537;

    // 0x140f63850: add r9, r11
    r9 = v10481;

    // 0x140f63857: add rcx, rsi
    rcx = v10426;

    // 0x140f6385a: add rcx, rax
    rcx = v10579;

    // 0x140f6385d: add rcx, rdx
    rcx = v10587;

    // 0x140f63860: add rcx, rdi
    rcx = v10595;

    // 0x140f63863: add rcx, r8
    rcx = v10603;

    // 0x140f63866: add rcx, r9
    rcx = v10611;

    // 0x140f63881: pop rbp
    rbp = v2057;

    // 0x14041578b: mov rsp, r12
    rsp = v10027;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10042;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10055;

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
    rsi = v10068;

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
    rax = v10081;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10094;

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
    rbx = v10107;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9944;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10151;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400a3f5e: mov rax, rcx
    rax = v10671;

    // 0x1400a3f6b: mov r8, rcx
    r8 = v10671;

    // 0x1400a3f6e: imul r8, rdx
    r8 = t297;

    // 0x1400a3f72: mov r9, r8
    r9 = v10763;

    // 0x1400a3f75: shr r9, 0x20
    r9 = t298;

    // 0x1400a3f79: mov rcx, r8
    rcx = v10763;

    // 0x1400a3f7c: shr rcx, 0x3c
    rcx = t299;

    // 0x1400a3f80: shr r9, cl
    r9 = t300;

    // 0x1400a3f83: xor r9, r8
    r9 = t301;

    // 0x1400a3f86: imul r9, rdx
    r9 = t302;

    // 0x1400a3f8a: xor r9, rax
    r9 = t303;

    // 0x1400a3f8d: imul ecx, r9d, 0x8849dd3c
    rcx = t304;

    // 0x1400a3f94: xor ecx, 0xddad3ffe
    rcx = t305;

    // 0x1400a3f9a: lea rdx, [rsp + 0x28]
    rdx = 0x7fff001fefe8;

    // 0x1400a3fb6: imul rcx, r9
    rcx = t306;

    // 0x1400a3fc4: xor r8, rax
    r8 = t307;

    // 0x1400a3fc7: xor r8, rcx
    r8 = t308;

    // 0x1400a3fd4: imul rax, r9
    rax = t309;

    // 0x1400a3fdf: sub r10, rax
    r10 = t310;

    // 0x1400a3fe2: lea rcx, [rip + 0x1a3635]
    rcx = 0x14024761e;

    // 0x1400a3fe9: lea r9, [rip + 0x23d890]
    r9 = 0x1402e1880;

    // 0x1400a3ff0: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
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
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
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
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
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
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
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
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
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

    // 0x1403e5ebb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142365ed7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142365ee8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f61f89: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f61f94: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140f61fca: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140f62069: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0xd9;
    *(uint8_t*)0x7fff001fec76 = 0x41;
    *(uint8_t*)0x7fff001fec75 = 0x48;
    *(uint8_t*)0x7fff001fec74 = 0x11;
    *(uint8_t*)0x7fff001fec73 = 0x13;
    *(uint8_t*)0x7fff001fec72 = 0xd2;
    *(uint8_t*)0x7fff001fec71 = 0x6a;
    *(uint64_t*)0x7fff001fec70 = v2980;

    // 0x140f6209b: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2803;

    // 0x140f620a5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3055;

    // 0x140f620cd: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x3;
    *(uint8_t*)0x7fff001fec6e = 0x6b;
    *(uint8_t*)0x7fff001fec6d = 0x3b;
    *(uint8_t*)0x7fff001fec6c = 0x72;
    *(uint8_t*)0x7fff001fec6b = 0xeb;
    *(uint8_t*)0x7fff001fec6a = 0xbc;
    *(uint8_t*)0x7fff001fec69 = 0x53;
    *(uint64_t*)0x7fff001fec68 = v3104;

    // 0x140f620df: mov dword ptr [rbp - 0xa0], edi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140f62123: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xe6;
    *(uint8_t*)0x7fff001fec86 = 0x73;
    *(uint8_t*)0x7fff001fec85 = 0x6e;
    *(uint8_t*)0x7fff001fec84 = 0x26;
    *(uint8_t*)0x7fff001fec83 = 0xe5;
    *(uint8_t*)0x7fff001fec82 = 0x41;
    *(uint8_t*)0x7fff001fec81 = 0xcf;
    *(uint64_t*)0x7fff001fec80 = v3214;

    // 0x140f62130: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3232;

    // 0x140f6216e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x15;
    *(uint8_t*)0x7fff001fed81 = 0x1;
    *(uint64_t*)0x7fff001fed80 = v3285;

    // 0x140f62182: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x60;
    *(uint8_t*)0x7fff001fec8e = 0xee;
    *(uint8_t*)0x7fff001fec8d = 0xe2;
    *(uint8_t*)0x7fff001fec8c = 0x61;
    *(uint8_t*)0x7fff001fec8b = 0xf;
    *(uint8_t*)0x7fff001fec8a = 0xc3;
    *(uint8_t*)0x7fff001fec89 = 0xc8;
    *(uint64_t*)0x7fff001fec88 = v3306;

    // 0x140f62196: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0xaa;
    *(uint8_t*)0x7fff001fec7e = 0x14;
    *(uint8_t*)0x7fff001fec7d = 0xc0;
    *(uint8_t*)0x7fff001fec7c = 0x96;
    *(uint8_t*)0x7fff001fec7b = 0x23;
    *(uint8_t*)0x7fff001fec7a = 0x95;
    *(uint8_t*)0x7fff001fec79 = 0x5;
    *(uint64_t*)0x7fff001fec78 = v3326;

    // 0x140f621ad: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v3360;

    // 0x140f621da: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v2869;

    // 0x140f621e7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f62211: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f6221a: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f622aa: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xf4;
    *(uint8_t*)0x7fff001fec96 = 0xeb;
    *(uint8_t*)0x7fff001fec95 = 0xe;
    *(uint8_t*)0x7fff001fec94 = 0x6a;
    *(uint8_t*)0x7fff001fec93 = 0xb1;
    *(uint8_t*)0x7fff001fec92 = 0x42;
    *(uint8_t*)0x7fff001fec91 = 0x8c;
    *(uint64_t*)0x7fff001fec90 = v3707;

    // 0x140f622b4: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140f622f3: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xb7;
    *(uint8_t*)0x7fff001fec9e = 0x9c;
    *(uint8_t*)0x7fff001fec9d = 0xe1;
    *(uint8_t*)0x7fff001fec9c = 0x4d;
    *(uint8_t*)0x7fff001fec9b = 0x81;
    *(uint8_t*)0x7fff001fec9a = 0xf0;
    *(uint8_t*)0x7fff001fec99 = 0xe6;
    *(uint64_t*)0x7fff001fec98 = v3791;

    // 0x140f622fe: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140f62340: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xea;
    *(uint8_t*)0x7fff001feca6 = 0x18;
    *(uint8_t*)0x7fff001feca5 = 0xe5;
    *(uint8_t*)0x7fff001feca4 = 0x54;
    *(uint8_t*)0x7fff001feca3 = 0x61;
    *(uint8_t*)0x7fff001feca2 = 0x1c;
    *(uint8_t*)0x7fff001feca1 = 0x7;
    *(uint64_t*)0x7fff001feca0 = v3882;

    // 0x140f6234f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3902;

    // 0x140f62358: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3917;

    // 0x140f6237d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe68897e25df860d8;

    // 0x140f623cb: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4051;

    // 0x140f6240a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4135;

    // 0x140f62443: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4215;

    // 0x140f62464: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4253;

    // 0x140f624aa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x7a;
    *(uint8_t*)0x7fff001fed16 = 0x45;
    *(uint8_t*)0x7fff001fed15 = 0xa;
    *(uint8_t*)0x7fff001fed14 = 0x18;
    *(uint8_t*)0x7fff001fed13 = 0x13;
    *(uint8_t*)0x7fff001fed12 = 0x4b;
    *(uint8_t*)0x7fff001fed11 = 0x35;
    *(uint64_t*)0x7fff001fed10 = v4343;

    // 0x140f624d8: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x44;
    *(uint8_t*)0x7fff001fecee = 0xe;
    *(uint8_t*)0x7fff001feced = 0x9b;
    *(uint8_t*)0x7fff001fecec = 0x9b;
    *(uint8_t*)0x7fff001feceb = 0xa7;
    *(uint8_t*)0x7fff001fecea = 0xfd;
    *(uint8_t*)0x7fff001fece9 = 0xe7;
    *(uint64_t*)0x7fff001fece8 = v4419;

    // 0x140f624ff: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0xa;
    *(uint8_t*)0x7fff001fecf1 = 0x3f;
    *(uint64_t*)0x7fff001fecf0 = v4459;

    // 0x140f6259d: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140f625a3: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x7d;
    *(uint64_t*)0x7fff001fecd8 = v4274;

    // 0x140f625bd: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4684;

    // 0x140f625c8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4699;

    // 0x140f625e6: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xcd;
    *(uint8_t*)0x7fff001fecd1 = 0x7d;
    *(uint64_t*)0x7fff001fecd0 = v4729;

    // 0x140f625f0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x12;
    *(uint8_t*)0x7fff001fecce = 0x99;
    *(uint8_t*)0x7fff001feccd = 0xc2;
    *(uint8_t*)0x7fff001feccc = 0xaf;
    *(uint8_t*)0x7fff001feccb = 0xc8;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xca;
    *(uint64_t*)0x7fff001fecc8 = v4748;

    // 0x140f62604: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4769;

    // 0x140f62612: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3950;

    // 0x140f62620: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4829;

    // 0x140f6262a: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4844;

    // 0x140f62631: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0xe0;
    *(uint8_t*)0x7fff001fecae = 0x3f;
    *(uint8_t*)0x7fff001fecad = 0xdd;
    *(uint8_t*)0x7fff001fecac = 0x70;
    *(uint8_t*)0x7fff001fecab = 0xe1;
    *(uint8_t*)0x7fff001fecaa = 0xf3;
    *(uint8_t*)0x7fff001feca9 = 0xcc;
    *(uint64_t*)0x7fff001feca8 = v4863;

    // 0x140f6265a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4914;

    // 0x140f626a3: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5001;

    // 0x140f626eb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe32346120ecb0a38;

    // 0x140f626f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5103;

    // 0x140f62702: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5120;

    // 0x140f627d1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t395;
    *(uint8_t*)0x7fff001fed3e = t396;
    *(uint8_t*)0x7fff001fed3d = t397;
    *(uint8_t*)0x7fff001fed3c = t398;
    *(uint8_t*)0x7fff001fed3b = t399;
    *(uint8_t*)0x7fff001fed3a = t400;
    *(uint8_t*)0x7fff001fed39 = t401;
    *(uint64_t*)0x7fff001fed38 = v5158;

    // 0x140f6282d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5457;

    // 0x140f62869: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5532;

    // 0x140f6287a: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t402;
    *(uint8_t*)0x7fff001fecb6 = t403;
    *(uint8_t*)0x7fff001fecb5 = t404;
    *(uint8_t*)0x7fff001fecb4 = t405;
    *(uint8_t*)0x7fff001fecb3 = t406;
    *(uint8_t*)0x7fff001fecb2 = t407;
    *(uint8_t*)0x7fff001fecb1 = t408;
    *(uint64_t*)0x7fff001fecb0 = v5561;

    // 0x140f6289e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5607;

    // 0x140f628af: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x5d;
    *(uint8_t*)0x7fff001fed76 = 0x23;
    *(uint8_t*)0x7fff001fed75 = 0xe2;
    *(uint8_t*)0x7fff001fed74 = 0x2f;
    *(uint8_t*)0x7fff001fed73 = 0x8a;
    *(uint8_t*)0x7fff001fed72 = 0xc6;
    *(uint8_t*)0x7fff001fed71 = 0x2a;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x140f628b6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9e968cd3368d7908;

    // 0x140f628dc: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f628f7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5701;

    // 0x140f62907: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t409;
    *(uint8_t*)0x7fff001fecbe = t410;
    *(uint8_t*)0x7fff001fecbd = t411;
    *(uint8_t*)0x7fff001fecbc = t412;
    *(uint8_t*)0x7fff001fecbb = t413;
    *(uint8_t*)0x7fff001fecba = t414;
    *(uint8_t*)0x7fff001fecb9 = t415;
    *(uint64_t*)0x7fff001fecb8 = v5718;

    // 0x140f62926: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t416;
    *(uint8_t*)0x7fff001fed2e = t417;
    *(uint8_t*)0x7fff001fed2d = t418;
    *(uint8_t*)0x7fff001fed2c = t419;
    *(uint8_t*)0x7fff001fed2b = t420;
    *(uint8_t*)0x7fff001fed2a = t421;
    *(uint8_t*)0x7fff001fed29 = t422;
    *(uint64_t*)0x7fff001fed28 = v5742;

    // 0x140f62940: cmp rcx, rax
    *(bytes<0>*)<sym> = t423;

    // 0x140f62943: adc esi, edx
    *(bytes<0>*)<sym> = t424;

    // 0x140f62978: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xce;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0x90;
    *(uint8_t*)0x7fff001fed4c = 0xce;
    *(uint8_t*)0x7fff001fed4b = 0x37;
    *(uint8_t*)0x7fff001fed4a = 0x5e;
    *(uint8_t*)0x7fff001fed49 = 0xc9;
    *(uint64_t*)0x7fff001fed48 = v5855;

    // 0x140f62984: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t425;
    *(uint8_t*)0x7fff001fed46 = t426;
    *(uint8_t*)0x7fff001fed45 = t427;
    *(uint8_t*)0x7fff001fed44 = t428;
    *(uint8_t*)0x7fff001fed43 = t429;
    *(uint8_t*)0x7fff001fed42 = t430;
    *(uint8_t*)0x7fff001fed41 = t431;
    *(uint64_t*)0x7fff001fed40 = v5868;

    // 0x140f62990: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t432;
    *(uint8_t*)0x7fff001fed26 = t433;
    *(uint8_t*)0x7fff001fed25 = t434;
    *(uint8_t*)0x7fff001fed24 = t435;
    *(uint8_t*)0x7fff001fed23 = t436;
    *(uint8_t*)0x7fff001fed22 = t437;
    *(uint8_t*)0x7fff001fed21 = t438;
    *(uint64_t*)0x7fff001fed20 = v5881;

    // 0x140f6299f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t439;
    *(uint8_t*)0x7fff001fede6 = t440;
    *(uint8_t*)0x7fff001fede5 = t441;
    *(uint8_t*)0x7fff001fede4 = t442;
    *(uint8_t*)0x7fff001fede3 = t443;
    *(uint8_t*)0x7fff001fede2 = t444;
    *(uint8_t*)0x7fff001fede1 = t445;
    *(uint64_t*)0x7fff001fede0 = v5894;

    // 0x140f629ab: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t446;
    *(uint8_t*)0x7fff001fed36 = t447;
    *(uint8_t*)0x7fff001fed35 = t448;
    *(uint8_t*)0x7fff001fed34 = t449;
    *(uint8_t*)0x7fff001fed33 = t450;
    *(uint8_t*)0x7fff001fed32 = t451;
    *(uint8_t*)0x7fff001fed31 = t452;
    *(uint64_t*)0x7fff001fed30 = v5907;

    // 0x140f629ba: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v5920;

    // 0x140f629d3: mov dword ptr [rcx + rdx], r12d
    *(uint8_t*)0x14032bffb = 0x0;
    *(uint8_t*)0x14032bffa = 0x0;
    *(uint8_t*)0x14032bff9 = 0x0;
    *(uint8_t*)0x14032bff8 = 0x0;
    *(uint32_t*)0x14032bff8 = 0x0;

    // 0x140f62a6c: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t460;
    *(uint8_t*)0x7fff001fece6 = t461;
    *(uint8_t*)0x7fff001fece5 = t462;
    *(uint8_t*)0x7fff001fece4 = t463;
    *(uint8_t*)0x7fff001fece3 = t464;
    *(uint8_t*)0x7fff001fece2 = t465;
    *(uint8_t*)0x7fff001fece1 = t466;
    *(uint64_t*)0x7fff001fece0 = v5961;

    // 0x140f62a99: mov dword ptr [rcx + r15], r12d
    *(uint8_t*)0x14032bfff = 0x0;
    *(uint8_t*)0x14032bffe = 0x0;
    *(uint8_t*)0x14032bffd = 0x0;
    *(uint8_t*)0x14032bffc = 0x0;
    *(uint32_t*)0x14032bffc = 0x0;

    // 0x140f62ab4: cmp r10, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x140f62ac7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6205;

    // 0x140f62afa: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t468;
    *(uint8_t*)0x7fff001fed8e = t469;
    *(uint8_t*)0x7fff001fed8d = t470;
    *(uint8_t*)0x7fff001fed8c = t471;
    *(uint8_t*)0x7fff001fed8b = t472;
    *(uint8_t*)0x7fff001fed8a = t473;
    *(uint8_t*)0x7fff001fed89 = t474;
    *(uint64_t*)0x7fff001fed88 = v6276;

    // 0x140f62bef: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6390;

    // 0x140f62c1d: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x14032bff7 = 0x0;
    *(uint8_t*)0x14032bff6 = 0x0;
    *(uint8_t*)0x14032bff5 = 0x0;
    *(uint8_t*)0x14032bff4 = 0x1;
    *(uint8_t*)0x14032bff3 = 0x40;
    *(uint8_t*)0x14032bff2 = 0x32;
    *(uint8_t*)0x14032bff1 = 0xbf;
    *(uint64_t*)0x14032bff0 = v6599;

    // 0x140f62c2c: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x14032bfef = 0x0;
    *(uint8_t*)0x14032bfee = 0x0;
    *(uint8_t*)0x14032bfed = 0x0;
    *(uint8_t*)0x14032bfec = 0x1;
    *(uint8_t*)0x14032bfeb = 0x40;
    *(uint8_t*)0x14032bfea = 0x32;
    *(uint8_t*)0x14032bfe9 = 0xbf;
    *(uint64_t*)0x14032bfe8 = v6599;

    // 0x140f62c48: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x80029f8e30315499;

    // 0x140f62c8b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x75;
    *(uint8_t*)0x7fff001fedae = 0xef;
    *(uint8_t*)0x7fff001fedad = 0xe4;
    *(uint8_t*)0x7fff001fedac = 0xef;
    *(uint8_t*)0x7fff001fedab = 0x6b;
    *(uint8_t*)0x7fff001fedaa = 0xf1;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v6730;

    // 0x140f62cd6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x60;
    *(uint8_t*)0x7fff001fedce = 0xfa;
    *(uint8_t*)0x7fff001fedcd = 0xb2;
    *(uint8_t*)0x7fff001fedcc = 0x14;
    *(uint8_t*)0x7fff001fedcb = 0x1c;
    *(uint8_t*)0x7fff001fedca = 0x58;
    *(uint8_t*)0x7fff001fedc9 = 0x63;
    *(uint64_t*)0x7fff001fedc8 = v6840;

    // 0x140f62ce3: mov eax, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x140f62ce6: and eax, edx
    *(bytes<0>*)<sym> = t476;

    // 0x140f62ce8: add eax, eax
    *(bytes<0>*)<sym> = t477;

    // 0x140f62cea: lea esi, [r8 + rdx]
    *(bytes<0>*)<sym> = t478;

    // 0x140f62cf3: and esi, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x140f62cf5: neg eax
    *(bytes<0>*)<sym> = t480;

    // 0x140f62cf7: add eax, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x140f62cfa: add eax, 0x50482
    *(bytes<0>*)<sym> = t482;

    // 0x140f62cff: and eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x140f62d18: and ecx, 0x30a1c4
    *(bytes<0>*)<sym> = t484;

    // 0x140f62d21: cmp esi, edx
    *(bytes<0>*)<sym> = t485;

    // 0x140f62d29: cmp eax, esi
    *(bytes<0>*)<sym> = t486;

    // 0x140f62d43: mov qword ptr [rsi + r9], rbx
    *(uint8_t*)0x14032c00f = 0x0;
    *(uint8_t*)0x14032c00e = 0x0;
    *(uint8_t*)0x14032c00d = 0x0;
    *(uint8_t*)0x14032c00c = 0x1;
    *(uint8_t*)0x14032c00b = 0x40;
    *(uint8_t*)0x14032c00a = 0x32;
    *(uint8_t*)0x14032c009 = 0xc0;
    *(uint64_t*)0x14032c008 = v6997;

    // 0x140f62d47: add edi, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x140f62d4f: lea r9d, [rdi + rsi]
    *(bytes<0>*)<sym> = t488;

    // 0x140f62d56: and r12d, r14d
    *(bytes<0>*)<sym> = t489;

    // 0x140f62d59: sub r9d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x140f62d5c: sub r9d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x140f62d5f: and r14d, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x140f62d77: and r15d, 0xc9eb4
    *(bytes<0>*)<sym> = t493;

    // 0x140f62d81: cmp r12d, esi
    *(bytes<0>*)<sym> = t494;

    // 0x140f62d8b: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t495;

    // 0x140f62d95: and r11d, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x140f62d98: or r11d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x140f62d9d: cmp r14d, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x140f62daf: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x14032c007 = 0x0;
    *(uint8_t*)0x14032c006 = 0x0;
    *(uint8_t*)0x14032c005 = 0x0;
    *(uint8_t*)0x14032c004 = 0x1;
    *(uint8_t*)0x14032c003 = 0x40;
    *(uint8_t*)0x14032c002 = 0x32;
    *(uint8_t*)0x14032c001 = 0xc0;
    *(uint64_t*)0x14032c000 = v6997;

    // 0x140f62db3: or ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x140f62db5: neg ecx
    *(bytes<0>*)<sym> = t500;

    // 0x140f62db9: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t501;

    // 0x140f62dc3: and edi, edx
    *(bytes<0>*)<sym> = t502;

    // 0x140f62dc5: or edi, esi
    *(bytes<0>*)<sym> = t503;

    // 0x140f62dc7: or edi, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x140f62dca: add r11d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x140f62dcd: sub r11d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x140f62ddd: add r11d, 0xe4f5a
    *(bytes<0>*)<sym> = t507;

    // 0x140f62e04: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7308;

    // 0x140f62e34: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f62e53: mov qword ptr [r9 + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0x3f;
    *(uint64_t*)0x7fff001ff008 = v7397;

    // 0x140f62e57: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f62ec3: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7515;

    // 0x140f62edd: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6838;

    // 0x140f62ee7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7592;

    // 0x140f62efc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t508;
    *(uint8_t*)0x7fff001fed96 = t509;
    *(uint8_t*)0x7fff001fed95 = t510;
    *(uint8_t*)0x7fff001fed94 = t511;
    *(uint8_t*)0x7fff001fed93 = t512;
    *(uint8_t*)0x7fff001fed92 = t513;
    *(uint8_t*)0x7fff001fed91 = t514;
    *(uint64_t*)0x7fff001fed90 = v7625;

    // 0x140f62f1f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t515;
    *(uint8_t*)0x7fff001fed9e = t516;
    *(uint8_t*)0x7fff001fed9d = t517;
    *(uint8_t*)0x7fff001fed9c = t518;
    *(uint8_t*)0x7fff001fed9b = t519;
    *(uint8_t*)0x7fff001fed9a = t520;
    *(uint8_t*)0x7fff001fed99 = t521;
    *(uint64_t*)0x7fff001fed98 = v7656;

    // 0x140f62f47: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7702;

    // 0x140f62f83: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7762;

    // 0x140f63031: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xaa;
    *(uint8_t*)0x7fff001fedf6 = 0x14;
    *(uint8_t*)0x7fff001fedf5 = 0xc0;
    *(uint8_t*)0x7fff001fedf4 = 0x97;
    *(uint8_t*)0x7fff001fedf3 = 0x63;
    *(uint8_t*)0x7fff001fedf2 = 0x80;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v7967;

    // 0x140f63057: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8010;

    // 0x140f6306f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0xbf;
    *(uint64_t*)0x7fff001fed60 = v8055;

    // 0x140f630dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v8167;

    // 0x140f630f4: and ebx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x140f6311a: cmp r9, rsi
    *(bytes<0>*)<sym> = t530;

    // 0x140f6311d: adc r8d, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x140f63123: cmp r9, rdi
    *(bytes<0>*)<sym> = t532;

    // 0x140f63126: sbb r8d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x140f63167: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x32;
    *(uint8_t*)0x7fff001fee01 = 0xc0;
    *(uint64_t*)0x7fff001fee00 = v8388;

    // 0x140f631a6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8448;

    // 0x140f632a5: movzx r8d, cl
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x140f632a9: mov dword ptr [rbp - 0x18], r8d
    *(uint8_t*)0x7fff001fee1b = t536;
    *(uint8_t*)0x7fff001fee1a = t537;
    *(uint8_t*)0x7fff001fee19 = t538;
    *(uint32_t*)0x7fff001fee18 = v8752;

    // 0x140f632d1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x47;
    *(uint8_t*)0x7fff001fedd2 = 0xae;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v8796;

    // 0x140f632d5: sub r8d, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x140f632d8: add r8d, 0xe55fb242
    *(bytes<0>*)<sym> = t540;

    // 0x140f63324: cmp al, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f63332: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f63364: xor eax, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x140f63367: imul edx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x140f6338c: xor esi, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x140f6338f: imul r9d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x140f63393: xor r9d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x140f633b2: mov ecx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140f633e6: add edx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x140f633e8: add edx, 0x1aa04dbe
    *(bytes<0>*)<sym> = t548;

    // 0x140f63403: mov edx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140f63420: xor esi, 0x1beacb7c
    *(bytes<0>*)<sym> = t549;

    // 0x140f63426: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t550;
    *(uint8_t*)0x7fff001fee16 = t551;
    *(uint8_t*)0x7fff001fee15 = t552;
    *(uint8_t*)0x7fff001fee14 = t553;
    *(uint8_t*)0x7fff001fee13 = t554;
    *(uint8_t*)0x7fff001fee12 = t555;
    *(uint8_t*)0x7fff001fee11 = t556;
    *(uint64_t*)0x7fff001fee10 = v9299;

    // 0x140f6342d: sub eax, esi
    *(bytes<0>*)<sym> = t557;

    // 0x140f6342f: add eax, 0x2aab67bf
    *(bytes<0>*)<sym> = t558;

    // 0x140f63434: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t559;
    *(uint8_t*)0x7fff001fee1a = t560;
    *(uint8_t*)0x7fff001fee19 = t561;
    *(uint32_t*)0x7fff001fee18 = v9328;

    // 0x140f63437: mov edi, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140f63441: cmp r15b, cl
    *(bytes<0>*)<sym> = t562;

    // 0x140f6344b: mov ebx, edi
    *(bytes<0>*)<sym> = t563;

    // 0x140f63450: mov esi, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x140f63456: cmp r12b, sil
    *(bytes<0>*)<sym> = t565;

    // 0x140f6345c: test dil, 7
    *(bytes<0>*)<sym> = t566;

    // 0x140f63472: mov edx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x140f6347e: movzx esi, bl
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x140f6356d: mov ebx, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x140f6358a: movzx eax, r9b
    *(bytes<0>*)<sym> = t571;

    // 0x140f6358e: imul eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t572;

    // 0x140f63596: add eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x140f63598: add eax, 0xd5549841
    *(bytes<0>*)<sym> = t574;

    // 0x140f63652: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x60;
    *(uint8_t*)0x7fff001fee46 = 0xfa;
    *(uint8_t*)0x7fff001fee45 = 0xb2;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0x58;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v10029;

    // 0x140f6365d: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v10042;

    // 0x140f63669: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v10055;

    // 0x140f63672: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t589;
    *(uint8_t*)0x7fff001feece = t590;
    *(uint8_t*)0x7fff001feecd = t591;
    *(uint8_t*)0x7fff001feecc = t592;
    *(uint8_t*)0x7fff001feecb = t593;
    *(uint8_t*)0x7fff001feeca = t594;
    *(uint8_t*)0x7fff001feec9 = t595;
    *(uint64_t*)0x7fff001feec8 = v10068;

    // 0x140f6367e: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xaa;
    *(uint8_t*)0x7fff001fef36 = 0x14;
    *(uint8_t*)0x7fff001fef35 = 0xc0;
    *(uint8_t*)0x7fff001fef34 = 0x97;
    *(uint8_t*)0x7fff001fef33 = 0x63;
    *(uint8_t*)0x7fff001fef32 = 0x80;
    *(uint8_t*)0x7fff001fef31 = 0x4;
    *(uint64_t*)0x7fff001fef30 = v10081;

    // 0x140f6368d: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x1;
    *(uint8_t*)0x7fff001fef43 = 0x40;
    *(uint8_t*)0x7fff001fef42 = 0x32;
    *(uint8_t*)0x7fff001fef41 = 0xbf;
    *(uint64_t*)0x7fff001fef40 = v10094;

    // 0x140f63699: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x40;
    *(uint8_t*)0x7fff001fef92 = 0x32;
    *(uint8_t*)0x7fff001fef91 = 0xc0;
    *(uint64_t*)0x7fff001fef90 = v10107;

    // 0x140f636a1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9944;

    // 0x140f636be: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xaa;
    *(uint8_t*)0x7fff001fefb6 = 0x14;
    *(uint8_t*)0x7fff001fefb5 = 0xc0;
    *(uint8_t*)0x7fff001fefb4 = 0x96;
    *(uint8_t*)0x7fff001fefb3 = 0x23;
    *(uint8_t*)0x7fff001fefb2 = 0x95;
    *(uint8_t*)0x7fff001fefb1 = 0x5;
    *(uint64_t*)0x7fff001fefb0 = v10151;

    // 0x140f63798: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x83;
    *(uint8_t*)0x7fff001fefde = 0x32;
    *(uint8_t*)0x7fff001fefdd = 0xb3;
    *(uint8_t*)0x7fff001fefdc = 0x98;
    *(uint8_t*)0x7fff001fefdb = 0xf2;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0xe5;
    *(uint64_t*)0x7fff001fefd8 = v10391;

    // 0x140f637d6: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xee;
    *(uint64_t*)0x7fff001fefe0 = v10446;

    // 0x14041578e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x140415793;

    // 0x14041579b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x14041579f;

    // 0x1400a3f8d: imul ecx, r9d, 0x8849dd3c
    *(bytes<0>*)<sym> = t596;

    // 0x1400a3f94: xor ecx, 0xddad3ffe
    *(bytes<0>*)<sym> = t597;

    // 0x1400a3f9f: mov dword ptr [rdx], ecx
    *(uint8_t*)0x7fff001fefeb = t598;
    *(uint8_t*)0x7fff001fefea = t599;
    *(uint8_t*)0x7fff001fefe9 = t600;
    *(uint8_t*)0x7fff001fefe8 = t601;
    *(uint32_t*)0x7fff001fefe8 = v10815;

    // 0x1400a3fa8: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0xf;
    *(uint8_t*)0x7fff001feff1 = 0x10;
    *(uint64_t*)0x7fff001feff0 = v10832;

    // 0x1400a3ff0: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xa;
    *(uint8_t*)0x7fff001fefb9 = 0x3f;
    *(uint64_t*)0x7fff001fefb8 = 0x1400a3ff3;

    // 0x12e64da6d623304e: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t602;
    *(uint8_t*)0x5fdd28bdcc976354 = t602;

    // 0x12e64da6d6233050: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t603;
    *(uint8_t*)0x5fdd28bdcc976354 = t603;

    // 0x12e64da6d6233052: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t604;
    *(uint8_t*)0x5fdd28bdcc976354 = t604;

    // 0x12e64da6d6233054: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t605;
    *(uint8_t*)0x5fdd28bdcc976354 = t605;

    // 0x12e64da6d6233056: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t606;
    *(uint8_t*)0x5fdd28bdcc976354 = t606;

    // 0x12e64da6d6233058: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t607;
    *(uint8_t*)0x5fdd28bdcc976354 = t607;

    // 0x12e64da6d623305a: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t608;
    *(uint8_t*)0x5fdd28bdcc976354 = t608;

    // 0x12e64da6d623305c: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t609;
    *(uint8_t*)0x5fdd28bdcc976354 = t609;

    // 0x12e64da6d623305e: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t610;
    *(uint8_t*)0x5fdd28bdcc976354 = t610;

    // 0x12e64da6d6233060: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t611;
    *(uint8_t*)0x5fdd28bdcc976354 = t611;

    // 0x12e64da6d6233062: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t612;
    *(uint8_t*)0x5fdd28bdcc976354 = t612;

    // 0x12e64da6d6233064: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t613;
    *(uint8_t*)0x5fdd28bdcc976354 = t613;

    // 0x12e64da6d6233066: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t614;
    *(uint8_t*)0x5fdd28bdcc976354 = t614;

    // 0x12e64da6d6233068: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t615;
    *(uint8_t*)0x5fdd28bdcc976354 = t615;

    // 0x12e64da6d623306a: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t616;
    *(uint8_t*)0x5fdd28bdcc976354 = t616;

    // 0x12e64da6d623306c: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t617;
    *(uint8_t*)0x5fdd28bdcc976354 = t617;

    // 0x12e64da6d623306e: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t618;
    *(uint8_t*)0x5fdd28bdcc976354 = t618;

    // 0x12e64da6d6233070: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t619;
    *(uint8_t*)0x5fdd28bdcc976354 = t619;

    // 0x12e64da6d6233072: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t620;
    *(uint8_t*)0x5fdd28bdcc976354 = t620;

    // 0x12e64da6d6233074: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t621;
    *(uint8_t*)0x5fdd28bdcc976354 = t621;

    // 0x12e64da6d6233076: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t622;
    *(uint8_t*)0x5fdd28bdcc976354 = t622;

    // 0x12e64da6d6233078: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t623;
    *(uint8_t*)0x5fdd28bdcc976354 = t623;

    // 0x12e64da6d623307a: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t624;
    *(uint8_t*)0x5fdd28bdcc976354 = t624;

    // 0x12e64da6d623307c: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t625;
    *(uint8_t*)0x5fdd28bdcc976354 = t625;

    // 0x12e64da6d623307e: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t626;
    *(uint8_t*)0x5fdd28bdcc976354 = t626;

    // 0x12e64da6d6233080: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t627;
    *(uint8_t*)0x5fdd28bdcc976354 = t627;

    // 0x12e64da6d6233082: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t628;
    *(uint8_t*)0x5fdd28bdcc976354 = t628;

    // 0x12e64da6d6233084: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t629;
    *(uint8_t*)0x5fdd28bdcc976354 = t629;

    // 0x12e64da6d6233086: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t630;
    *(uint8_t*)0x5fdd28bdcc976354 = t630;

    // 0x12e64da6d6233088: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t631;
    *(uint8_t*)0x5fdd28bdcc976354 = t631;

    // 0x12e64da6d623308a: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t632;
    *(uint8_t*)0x5fdd28bdcc976354 = t632;

    // 0x12e64da6d623308c: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t633;
    *(uint8_t*)0x5fdd28bdcc976354 = t633;

    // 0x12e64da6d623308e: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t634;
    *(uint8_t*)0x5fdd28bdcc976354 = t634;

    // 0x12e64da6d6233090: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t635;
    *(uint8_t*)0x5fdd28bdcc976354 = t635;

    // 0x12e64da6d6233092: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t636;
    *(uint8_t*)0x5fdd28bdcc976354 = t636;

    // 0x12e64da6d6233094: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t637;
    *(uint8_t*)0x5fdd28bdcc976354 = t637;

    // 0x12e64da6d6233096: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t638;
    *(uint8_t*)0x5fdd28bdcc976354 = t638;

    // 0x12e64da6d6233098: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t639;
    *(uint8_t*)0x5fdd28bdcc976354 = t639;

    // 0x12e64da6d623309a: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t640;
    *(uint8_t*)0x5fdd28bdcc976354 = t640;

    // 0x12e64da6d623309c: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t641;
    *(uint8_t*)0x5fdd28bdcc976354 = t641;

    // 0x12e64da6d623309e: add byte ptr [rax], al
    *(uint8_t*)0x5fdd28bdcc976354 = t642;
    *(uint8_t*)0x5fdd28bdcc976354 = t642;
```
