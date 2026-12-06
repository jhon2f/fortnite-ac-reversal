# Devirtualized pseudocode — chain bdll_1803ea79d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ea79d` |
| seed | `0x323200637000781d` |
| insns_emulated | `3845` |
| expected_insns | `3013` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xed5a1ef8e87d7c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1122 |
| raw mem_writes | 6461 |
| stmts after lifting | 2457 |
| constant-only writes before fold | 1249 |
| constant-only writes after fold  | 1249 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 627 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x7e5a8d69aba36169
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xed5a1ef8e87d7c4
```

## CSE common sub-expressions

```
    t1 = (v2967 - v2883)
    t2 = (v2896 ^ v2058)
    t3 = (v4000 ^ v3996)
    t4 = (v4002 * v3996)
    t5 = (v4013 >> 0x3c)
    t6 = (v4022 >> 0x20)
    t7 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
    t8 = (v4031 ^ v4009)
    t9 = (v4049 ^ v4047)
   t10 = (v4051 * v4047)
   t11 = (v4062 >> 0x3c)
   t12 = (v4071 >> 0x20)
   t13 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t14 = (v4045 * v3996)
   t15 = (v4080 ^ v4058)
   t16 = (v4091 * v4047)
   t17 = (v4104 ^ v4102)
   t18 = (v4106 * v4102)
   t19 = (v4117 >> 0x3c)
   t20 = (v4126 >> 0x20)
   t21 = (v4128 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t22 = (v4135 ^ v4113)
   t23 = (v4142 * v4102)
   t24 = (v4149 ^ v4098)
   t25 = (v4160 ^ v4153)
   t26 = (v4171 ^ v4169)
   t27 = (v4175 * v4169)
   t28 = (v4186 >> 0x3c)
   t29 = (v4195 >> 0x20)
   t30 = (v4197 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t31 = (v4204 ^ v4182)
   t32 = (v4211 * v4169)
   t33 = (v4218 ^ v4098)
   t34 = (v4229 ^ v4222)
   t35 = (v4087 ^ v4098)
   t36 = (v4260 + v4242)
   t37 = (v4231 | v4162)
   t38 = concat(0x0, ((v4282 == 1) ? 0x1 : 0x0))
   t39 = (v4299 ^ v4297)
   t40 = (v4301 * v4297)
   t41 = (v4312 >> 0x3c)
   t42 = (v4321 >> 0x20)
   t43 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t44 = (v4330 ^ v4308)
   t45 = (v4337 * v4297)
   t46 = (v4344 ^ v4098)
   t47 = (v4355 ^ v4348)
   t48 = concat(0x0, ((v4369 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4424)
   t50 = (v4262 * v4425)
   t51 = (v4476 - v4472)
   t52 = (v4486 + v4478)
   t53 = (v4478 - v4498)
   t54 = (v4523 * v3010)
   t55 = (v4529 >> 0x20)
   t56 = (v4540 ^ v4538)
   t57 = (v4542 * v4538)
   t58 = (v4553 >> 0x3c)
   t59 = (v4562 >> 0x20)
   t60 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t61 = (v4578 + v4513)
   t62 = (v4571 ^ v4549)
   t63 = (v4588 * v4538)
   t64 = (v4601 ^ v4599)
   t65 = (v4603 * v4599)
   t66 = (v4614 >> 0x3c)
   t67 = (v4623 >> 0x20)
   t68 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t69 = (v4632 ^ v4610)
   t70 = (v4639 * v4599)
   t71 = (v4595 ^ v4646)
   t72 = (v4659 ^ v4657)
   t73 = (v4661 * v4657)
   t74 = (v4672 >> 0x3c)
   t75 = (v4681 >> 0x20)
   t76 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t77 = (v4697 ^ v4650)
   t78 = (v4690 ^ v4668)
   t79 = (v4706 * v4657)
   t80 = (v4713 ^ v4646)
   t81 = (v4724 ^ v4717)
   t82 = (v4726 | v4699)
   t83 = (v4742 ^ v4740)
   t84 = (v4744 * v4740)
   t85 = (v4755 >> 0x3c)
   t86 = (v4764 >> 0x20)
   t87 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t88 = (v4773 ^ v4751)
   t89 = (v4780 * v4740)
   t90 = (v4787 ^ v4646)
   t91 = (v4798 ^ v4791)
   t92 = (v4800 | v4733)
   t93 = concat(extract<63:8>(v4733), ((v4812 == 0) ? 0x1 : 0x0))
   t94 = (v4816 >> 0x3c)
   t95 = zext<?>(v4827)
   t96 = zext<?>(v4830)
   t97 = concat(0x0, ((v4847 == 1) ? 0x1 : 0x0))
   t98 = (v4859 >> 0x2e)
   t99 = zext<?>(v4881)
  t100 = concat(extract<63:8>(v4882), ((v4895 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v4525), ((v4895 == 0) ? 0x1 : 0x0))
  t102 = concat(0x0, (((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)))
  t104 = concat(0x0, (((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)))
  t105 = concat(0x0, ((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1))
  t106 = concat(0x0, (((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8))
  t107 = concat(0x0, ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3))
  t108 = (v4944 >> 0x3f)
  t109 = zext<?>(v4953)
  t110 = concat(extract<63:8>(v4954), (extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)))
  t111 = concat(extract<63:8>(v4954), ((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)))
  t112 = concat(extract<63:8>(v4954), (((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)))
  t113 = concat(extract<63:8>(v4954), ((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1))
  t114 = concat(extract<63:8>(v4954), (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0)))
  t115 = zext<?>(v4991)
  t116 = concat(extract<63:8>(v4992), (extract<7:0>(v4946) ^ (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0))))
  t117 = concat(extract<63:8>(v4992), ((extract<7:0>(v4946) ^ (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4946)))
  t118 = (v5008 + v4472)
  t119 = concat(extract<63:8>(v4992), (((extract<7:0>(v4946) ^ (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4946)) ^ (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0))))
  t120 = zext<?>(v5026)
  t121 = zext<?>(v5029)
  t122 = (v4580 * v5030)
  t123 = (v5010 + v5048)
  t124 = (v5293 - v5060)
  t125 = (v5500 - v5060)
  t126 = (v5515 - v5303)
  t127 = (v5531 + v5523)
  t128 = (v5617 - v5502)
  t129 = (v5647 - v5303)
  t130 = (v5671 + v5663)
  t131 = (v5663 - v5681)
  t132 = (v6071 + v6063)
  t133 = (v6081 + v2792)
  t134 = (v6083 + v5303)
  t135 = (v6099 + v5681)
  t136 = (v6107 + v6148)
  t137 = (v6179 >> 0x11)
  t138 = (v6188 & v6181)
  t139 = (v6209 * v4425)
  t140 = zext<?>(v6233)
  t141 = zext<?>(v6236)
  t142 = (v6190 | v6237)
  t143 = (v6251 >> 0x33)
  t144 = concat(0x0, (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6277)
  t146 = (v6286 << 0x22)
  t147 = (v6288 | v6244)
  t148 = zext<?>(v6324)
  t149 = zext<?>(v6332)
  t150 = (v6341 & v6295)
  t151 = (v6295 + v6229)
  t152 = (v6350 & v6352)
  t153 = (0x10 + (v6302 + v6295))
  t154 = concat(0x0, (((~(v6370) & ~(v6374)) == 1) ? 0x1 : 0x0))
  t155 = (v6376 & v6352)
  t156 = zext<?>(v6395)
  t157 = (v6396 << 0x23)
  t158 = (v6404 + v6380)
  t159 = -(v6213)
  t160 = (v6411 + v6421)
  t161 = (v6211 - v6213)
  t162 = (v6451 + v6447)
  t163 = (v6437 - v6447)
  t164 = (v6498 | v5030)
  t165 = (v6461 * v6516)
  t166 = (v6534 + v6453)
  t167 = (v6568 - v6561)
  t168 = zext<?>(v6582)
  t169 = (v6583 + v6572)
  t170 = zext<?>(v6587)
  t171 = (v6585 - v6588)
  t172 = (v6570 & v6352)
  t173 = (v6580 & v6352)
  t174 = (v6595 & v6352)
  t175 = (v6642 >> 0x23)
  t176 = zext<?>(v6651)
  t177 = concat(0x0, (((~(v6670) & ~(v6674)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v6687) & ~(v6691)) == 1) ? 0x1 : 0x0))
  t179 = (v6597 & v6352)
  t180 = zext<?>(v6710)
  t181 = zext<?>(v6719)
  t182 = zext<?>(v6736)
  t183 = zext<?>(v6745)
  t184 = (v6746 << 0x23)
  t185 = (v6754 | v6695)
  t186 = (v4531 + 0x1)
  t187 = zext<?>(v6775)
  t188 = zext<?>(v6778)
  t189 = zext<?>(v6786)
  t190 = (v6794 << 0x22)
  t191 = zext<?>(v6803)
  t192 = zext<?>(v6806)
  t193 = (v6807 << 0x20)
  t194 = (v6814 | v6796)
  t195 = (v6828 & v6821)
  t196 = zext<?>(v6837)
  t197 = (v6821 | v6838)
  t198 = zext<?>(v6847)
  t199 = zext<?>(v6855)
  t200 = zext<?>(v6863)
  t201 = (v6840 & v6352)
  t202 = (v6880 - v6761)
  t203 = (v6890 * v6892)
  t204 = (v6761 + v6894)
  t205 = zext<?>(v6906)
  t206 = zext<?>(v6922)
  t207 = (v6923 << 0x23)
  t208 = (v6871 - v6898)
  t209 = (v6938 + v6931)
  t210 = (v6894 + v6954)
  t211 = (v6882 - v6958)
  t212 = (v6974 * v6878)
  t213 = (v6980 * v5030)
  t214 = (v6976 - v6898)
  t215 = (v6986 - v6982)
  t216 = (v6994 - v6954)
  t217 = (v6966 - v6982)
  t218 = (v7018 - v7014)
  t219 = (v7002 - v7014)
  t220 = (v7056 - v6898)
  t221 = (v7058 - v6982)
  t222 = (v7066 - v6954)
  t223 = (v6954 + v6898)
  t224 = (v7082 + v6982)
  t225 = (v7098 - v7014)
  t226 = (v7090 + v7014)
  t227 = (v7048 - v7132)
  t228 = (v7122 + v7132)
  t229 = (v7208 * v7206)
  t230 = (v7210 + v4525)
  t231 = (v7202 * v7222)
  t232 = (v7228 * v7200)
  t233 = (v7234 * v7200)
  t234 = (v7200 * v7206)
  t235 = (v7230 + v7224)
  t236 = (v7236 + v7287)
  t237 = (v7295 + v7224)
  t238 = (v7319 + v7240)
  t239 = (v7256 + v7335)
  t240 = (v7327 - v7335)
  t241 = (v7367 - v7277)
  t242 = (v7369 - v7268)
  t243 = (v7387 + v7385)
  t244 = concat(extract<63:8>(v7335), 0x0)
  t245 = (v7529 * v4425)
  t246 = (v7544 - v7531)
  t247 = (v7560 + v7552)
  t248 = (v7521 - v7531)
  t249 = (v7570 + v7582)
  t250 = (v7572 - v7582)
  t251 = (v7594 * v6516)
  t252 = (v7602 + v7586)
  t253 = (v7650 | v4277)
  t254 = concat(0x0, ((v7657 == 0) ? 0x1 : 0x0))
  t255 = (v7776 + v7774)
  t256 = (v7791 - v7778)
  t257 = (v7766 + v7793)
  t258 = (v7753 | v7580)
  t259 = (v7801 * v7809)
  t260 = (v7820 * v7809)
  t261 = (v7828 * v7809)
  t262 = (v8051 + v7816)
  t263 = (v8063 - v8053)
  t264 = (v8077 + v8065)
  t265 = (v8085 * v8093)
  t266 = (v8099 + v8053)
  t267 = (v8101 + v8095)
  t268 = (v8119 - v8111)
  t269 = (v8129 - v8109)
  t270 = (v8131 - v8095)
  t271 = (v8145 - v8141)
  t272 = (v8161 + v8153)
  t273 = (v7816 + v7778)
  t274 = (v8171 + v8095)
  t275 = (v8121 - v8141)
  t276 = (v8179 + v8141)
  t277 = (v8223 + v8215)
  t278 = (v7822 + v8061)
  t279 = (v8397 + v8399)
  t280 = (v8401 * v8093)
  t281 = (v8399 - v8409)
  t282 = (v8413 + v8421)
  t283 = (v8413 - v8425)
  t284 = (v8437 + v8429)
  t285 = (v8459 + v8451)
  t286 = (v8451 - v8469)
  t287 = (v8473 + v8421)
  t288 = (v8270 + v8409)
  t289 = (v8493 + v8425)
  t290 = (v8509 + v8469)
  t291 = (v8525 + v6158)
  t292 = (v8310 + v8533)
  t293 = (v8541 + 0x37e85)
  t294 = (v8735 * v8733)
  t295 = (v8741 >> 0x20)
  t296 = (v8750 >> 0x3c)
  t297 = (v8743 >> (zext<64>(extract<7:0>(v8752)) & 0x3f))
  t298 = (v8759 ^ v8737)
  t299 = (v8768 * v8733)
  t300 = (v8775 ^ v8731)
  t301 = (v8786 * v8779)
  t302 = -(v8788)
  t303 = (v8804 * v8779)
  t304 = -(v8806)
  t305 = (v8822 * v8779)
  t306 = -(v8824)
  t307 = (v8840 * v8779)
  t308 = (v8846 ^ v8731)
  t309 = (v8848 ^ v8842)
  t310 = (v8862 * v8779)
  t311 = (v8868 - v8864)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2247)
  t369 = extract<55:48>(v2247)
  t370 = extract<47:40>(v2247)
  t371 = extract<39:32>(v2247)
  t372 = extract<31:24>(v2247)
  t373 = extract<23:16>(v2247)
  t374 = extract<15:8>(v2247)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2805)
  t397 = extract<55:48>(v2805)
  t398 = extract<47:40>(v2805)
  t399 = extract<39:32>(v2805)
  t400 = extract<31:24>(v2805)
  t401 = extract<23:16>(v2805)
  t402 = extract<15:8>(v2805)
  t403 = extract<63:56>(v2820)
  t404 = extract<55:48>(v2820)
  t405 = extract<47:40>(v2820)
  t406 = extract<39:32>(v2820)
  t407 = extract<31:24>(v2820)
  t408 = extract<23:16>(v2820)
  t409 = extract<15:8>(v2820)
  t410 = extract<63:56>(v2870)
  t411 = extract<55:48>(v2870)
  t412 = extract<47:40>(v2870)
  t413 = extract<39:32>(v2870)
  t414 = extract<31:24>(v2870)
  t415 = extract<23:16>(v2870)
  t416 = extract<15:8>(v2870)
  t417 = extract<63:56>(v2992)
  t418 = extract<55:48>(v2992)
  t419 = extract<47:40>(v2992)
  t420 = extract<39:32>(v2992)
  t421 = extract<31:24>(v2992)
  t422 = extract<23:16>(v2992)
  t423 = extract<15:8>(v2992)
  t424 = extract<63:56>(v3010)
  t425 = extract<55:48>(v3010)
  t426 = extract<47:40>(v3010)
  t427 = extract<39:32>(v3010)
  t428 = extract<31:24>(v3010)
  t429 = extract<23:16>(v3010)
  t430 = extract<15:8>(v3010)
  t431 = extract<63:56>(v3049)
  t432 = extract<55:48>(v3049)
  t433 = extract<47:40>(v3049)
  t434 = extract<39:32>(v3049)
  t435 = extract<31:24>(v3049)
  t436 = extract<23:16>(v3049)
  t437 = extract<15:8>(v3049)
  t438 = extract<63:56>(v4242)
  t439 = extract<55:48>(v4242)
  t440 = extract<47:40>(v4242)
  t441 = extract<39:32>(v4242)
  t442 = extract<31:24>(v4242)
  t443 = extract<23:16>(v4242)
  t444 = extract<15:8>(v4242)
  t445 = extract<63:56>(v4277)
  t446 = extract<55:48>(v4277)
  t447 = extract<47:40>(v4277)
  t448 = extract<39:32>(v4277)
  t449 = extract<31:24>(v4277)
  t450 = extract<23:16>(v4277)
  t451 = extract<15:8>(v4277)
  t452 = extract<63:56>(v4364)
  t453 = extract<55:48>(v4364)
  t454 = extract<47:40>(v4364)
  t455 = extract<39:32>(v4364)
  t456 = extract<31:24>(v4364)
  t457 = extract<23:16>(v4364)
  t458 = extract<15:8>(v4364)
  t459 = (extract<31:0>(v4382) & extract<31:0>(v4295))
  t460 = extract<63:56>(v4425)
  t461 = extract<55:48>(v4425)
  t462 = extract<47:40>(v4425)
  t463 = extract<39:32>(v4425)
  t464 = extract<31:24>(v4424)
  t465 = extract<23:16>(v4424)
  t466 = extract<15:8>(v4424)
  t467 = extract<63:56>(v4498)
  t468 = extract<55:48>(v4498)
  t469 = extract<47:40>(v4498)
  t470 = extract<39:32>(v4498)
  t471 = extract<31:24>(v4498)
  t472 = extract<23:16>(v4498)
  t473 = extract<15:8>(v4498)
  t474 = extract<31:0>((v4531 + v4825))
  t475 = (v4827 & 0x3fff)
  t476 = (v4830 - 0x3ff9)
  t477 = extract<63:56>(v4525)
  t478 = extract<55:48>(v4525)
  t479 = extract<47:40>(v4525)
  t480 = extract<39:32>(v4525)
  t481 = extract<31:24>(v4525)
  t482 = extract<23:16>(v4525)
  t483 = extract<15:8>(v4525)
  t484 = (extract<31:0>(v4874) + extract<31:0>(v4857))
  t485 = (v4881 & 0x3fff)
  t486 = extract<31:0>(v4946)
  t487 = (((extract<7:0>(v4946) ^ (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4946)) ^ (((((extract<7:0>(v4946) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) & extract<7:0>(v4946)) ^ ((((((((v4847 == 1) ? 0x1 : 0x0) & ((v4895 == 1) ? 0x1 : 0x0)) | ((v4895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v4818)) - 0x1) & 0x8) >> 0x3)) ^ 0x1) & ((v4812 == 0) ? 0x1 : 0x0)))
  t488 = zext<?>(v5025)
  t489 = (v5026 & 0x1)
  t490 = extract<63:56>(v5030)
  t491 = extract<55:48>(v5030)
  t492 = extract<47:40>(v5030)
  t493 = extract<39:32>(v5030)
  t494 = extract<31:24>(v5029)
  t495 = extract<23:16>(v5029)
  t496 = extract<15:8>(v5029)
  t497 = extract<63:56>(v5060)
  t498 = extract<55:48>(v5060)
  t499 = extract<47:40>(v5060)
  t500 = extract<39:32>(v5060)
  t501 = extract<31:24>(v5060)
  t502 = extract<23:16>(v5060)
  t503 = extract<15:8>(v5060)
  t504 = extract<63:56>(v6158)
  t505 = extract<55:48>(v6158)
  t506 = extract<47:40>(v6158)
  t507 = extract<39:32>(v6158)
  t508 = extract<31:24>(v6158)
  t509 = extract<23:16>(v6158)
  t510 = extract<15:8>(v6158)
  t511 = extract<31:0>(v4531)
  t512 = (v6233 << 0xf)
  t513 = (v6237 - v6244)
  t514 = (extract<31:0>(v6275) + extract<31:0>(v6253))
  t515 = (v6277 >> 0x1)
  t516 = (v6324 + 0x1e1197d)
  t517 = (v6343 - v6354)
  t518 = (v6380 - 0x10)
  t519 = ((extract<31:0>(v6378) + v6332) + zext<?>(v6389))
  t520 = extract<63:56>(v6516)
  t521 = extract<55:48>(v6516)
  t522 = extract<47:40>(v6516)
  t523 = extract<39:32>(v6516)
  t524 = extract<31:24>(v6516)
  t525 = extract<23:16>(v6516)
  t526 = extract<15:8>(v6516)
  t527 = extract<63:56>(v6538)
  t528 = extract<55:48>(v6538)
  t529 = extract<47:40>(v6538)
  t530 = extract<39:32>(v6538)
  t531 = extract<31:24>(v6538)
  t532 = extract<23:16>(v6538)
  t533 = extract<15:8>(v6538)
  t534 = extract<31:0>((0x1 + v6177))
  t535 = (extract<31:0>(v6572) & v6582)
  t536 = extract<31:0>(v6644)
  t537 = -(v6614)
  t538 = (v6621 - v6614)
  t539 = (v6628 - v6695)
  t540 = ((extract<31:0>(v6693) + v6651) + zext<?>(v6704))
  t541 = (v6628 - v6621)
  t542 = ((v6719 + extract<31:0>(v6676)) + zext<?>(v6730))
  t543 = (v6736 - v6710)
  t544 = extract<31:0>(v6768)
  t545 = (v6775 & 0x1fffc)
  t546 = (v6778 >> 0x2)
  t547 = (extract<31:0>(v6768) & 0x3)
  t548 = extract<31:0>(v6177)
  t549 = (v6803 >> 0x2)
  t550 = (v6847 & 0x3fff8000)
  t551 = (v6786 | v6855)
  t552 = (v6863 >> 0x1)
  t553 = (v6871 - v6830)
  t554 = (v6906 + zext<?>(v6916))
  t555 = extract<63:56>(v7661)
  t556 = extract<55:48>(v7661)
  t557 = extract<47:40>(v7661)
  t558 = extract<39:32>(v7661)
  t559 = extract<31:24>(v7661)
  t560 = extract<23:16>(v7661)
  t561 = extract<15:8>(v7661)
  t562 = extract<63:56>(v7674)
  t563 = extract<55:48>(v7674)
  t564 = extract<47:40>(v7674)
  t565 = extract<39:32>(v7674)
  t566 = extract<31:24>(v7674)
  t567 = extract<23:16>(v7674)
  t568 = extract<15:8>(v7674)
  t569 = extract<63:56>(v7158)
  t570 = extract<55:48>(v7158)
  t571 = extract<47:40>(v7158)
  t572 = extract<39:32>(v7158)
  t573 = extract<31:24>(v7158)
  t574 = extract<23:16>(v7158)
  t575 = extract<15:8>(v7158)
  t576 = extract<63:56>(v7359)
  t577 = extract<55:48>(v7359)
  t578 = extract<47:40>(v7359)
  t579 = extract<39:32>(v7359)
  t580 = extract<31:24>(v7359)
  t581 = extract<23:16>(v7359)
  t582 = extract<15:8>(v7359)
  t583 = extract<63:56>(v7614)
  t584 = extract<55:48>(v7614)
  t585 = extract<47:40>(v7614)
  t586 = extract<39:32>(v7614)
  t587 = extract<31:24>(v7614)
  t588 = extract<23:16>(v7614)
  t589 = extract<15:8>(v7614)
  t590 = extract<63:56>(v7778)
  t591 = extract<55:48>(v7778)
  t592 = extract<47:40>(v7778)
  t593 = extract<39:32>(v7778)
  t594 = extract<31:24>(v7778)
  t595 = extract<23:16>(v7778)
  t596 = extract<15:8>(v7778)
  t597 = extract<63:56>(v7836)
  t598 = extract<55:48>(v7836)
  t599 = extract<47:40>(v7836)
  t600 = extract<39:32>(v7836)
  t601 = extract<31:24>(v7836)
  t602 = extract<23:16>(v7836)
  t603 = extract<15:8>(v7836)
  t604 = extract<63:56>(v8237)
  t605 = extract<55:48>(v8237)
  t606 = extract<47:40>(v8237)
  t607 = extract<39:32>(v8237)
  t608 = extract<31:24>(v8237)
  t609 = extract<23:16>(v8237)
  t610 = extract<15:8>(v8237)
  t611 = extract<63:56>(v8607)
  t612 = extract<55:48>(v8607)
  t613 = extract<47:40>(v8607)
  t614 = extract<39:32>(v8607)
  t615 = extract<31:24>(v8607)
  t616 = extract<23:16>(v8607)
  t617 = extract<15:8>(v8607)
  t618 = extract<63:56>(v8627)
  t619 = extract<55:48>(v8627)
  t620 = extract<47:40>(v8627)
  t621 = extract<39:32>(v8627)
  t622 = extract<31:24>(v8627)
  t623 = extract<23:16>(v8627)
  t624 = extract<15:8>(v8627)
  t625 = extract<63:56>(v8585)
  t626 = extract<55:48>(v8585)
  t627 = extract<47:40>(v8585)
  t628 = extract<39:32>(v8585)
  t629 = extract<31:24>(v8585)
  t630 = extract<23:16>(v8585)
  t631 = extract<15:8>(v8585)
  t632 = extract<63:56>(v8619)
  t633 = extract<55:48>(v8619)
  t634 = extract<47:40>(v8619)
  t635 = extract<39:32>(v8619)
  t636 = extract<31:24>(v8619)
  t637 = extract<23:16>(v8619)
  t638 = extract<15:8>(v8619)
  t639 = extract<7:0>(v8864)
  t640 = (0x2 * extract<7:0>(v8864))
  t641 = (0x3 * extract<7:0>(v8864))
  t642 = (0x4 * extract<7:0>(v8864))
  t643 = (0x5 * extract<7:0>(v8864))
  t644 = (0x6 * extract<7:0>(v8864))
  t645 = (0x7 * extract<7:0>(v8864))
  t646 = (0x8 * extract<7:0>(v8864))
  t647 = (0x9 * extract<7:0>(v8864))
  t648 = (0xa * extract<7:0>(v8864))
  t649 = (0xb * extract<7:0>(v8864))
  t650 = (0xc * extract<7:0>(v8864))
  t651 = (0xd * extract<7:0>(v8864))
  t652 = (0xe * extract<7:0>(v8864))
  t653 = (0xf * extract<7:0>(v8864))
  t654 = (0x10 * extract<7:0>(v8864))
  t655 = (0x11 * extract<7:0>(v8864))
  t656 = (0x12 * extract<7:0>(v8864))
  t657 = (0x13 * extract<7:0>(v8864))
  t658 = (0x14 * extract<7:0>(v8864))
  t659 = (0x15 * extract<7:0>(v8864))
  t660 = (0x16 * extract<7:0>(v8864))
  t661 = (0x17 * extract<7:0>(v8864))
  t662 = (0x18 * extract<7:0>(v8864))
  t663 = (0x19 * extract<7:0>(v8864))
  t664 = (0x1a * extract<7:0>(v8864))
  t665 = (0x1b * extract<7:0>(v8864))
  t666 = (0x1c * extract<7:0>(v8864))
  t667 = (0x1d * extract<7:0>(v8864))
  t668 = (0x1e * extract<7:0>(v8864))
  t669 = (0x1f * extract<7:0>(v8864))
  t670 = (0x20 * extract<7:0>(v8864))
  t671 = (0x21 * extract<7:0>(v8864))
  t672 = (0x22 * extract<7:0>(v8864))
  t673 = (0x23 * extract<7:0>(v8864))
  t674 = (0x24 * extract<7:0>(v8864))
  t675 = (0x25 * extract<7:0>(v8864))
  t676 = (0x26 * extract<7:0>(v8864))
  t677 = (0x27 * extract<7:0>(v8864))
  t678 = (0x28 * extract<7:0>(v8864))
  t679 = (0x29 * extract<7:0>(v8864))
  t680 = (0x2a * extract<7:0>(v8864))
  t681 = (0x2b * extract<7:0>(v8864))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bda6e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ebf458: mov rbp, rsp
    rbp = v2770;

    // 0x180ebf462: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ebf46a: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ebf473: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180ebf478: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ebf484: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180ebf4b0: mov rax, rdi
    rax = v2866;

    // 0x180ebf4b3: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180ebf4f0: mov r14, rdx
    r14 = v2833;

    // 0x180ebf4f7: mov rdx, rsi
    rdx = v2818;

    // 0x180ebf4fa: mov rbx, rsi
    rbx = v2818;

    // 0x180ebf514: mov rcx, rdi
    rcx = v2870;

    // 0x180ebf517: sub rcx, r11
    rcx = t1;

    // 0x180ebf51a: imul rcx, rax
    rcx = v2969;

    // 0x180ebf522: xor r8, qword ptr [r12 + 0x120]
    r8 = t2;

    // 0x180ebf531: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180ebf54f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180ebf55e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180ebf57c: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180ebf5aa: mov r9, rcx
    r9 = v3088;

    // 0x180ebf5ad: mov r15, rcx
    r15 = v3088;

    // 0x180ebf5b0: xor r9, rdi
    r9 = v3103;

    // 0x180ebf5b7: mov rcx, r9
    rcx = v3116;

    // 0x180ebf5be: mov rdx, r9
    rdx = v3116;

    // 0x180ebf5c8: imul rsi, rax
    rsi = v2959;

    // 0x180ebf5e1: mov rdi, r15
    rdi = v3107;

    // 0x180ebf5e4: xor rdi, rsi
    rdi = v3162;

    // 0x180ebf5eb: mov rcx, rdi
    rcx = v3173;

    // 0x180ebf5f2: mov rax, rdi
    rax = v3173;

    // 0x180ebf610: mov rdi, r15
    rdi = v3107;

    // 0x180ebf613: xor rdi, rsi
    rdi = v3220;

    // 0x180ebf61a: mov rcx, rdi
    rcx = v3231;

    // 0x180ebf621: mov r9, rdi
    r9 = v3231;

    // 0x180ebf628: shr r9, cl
    r9 = v3246;

    // 0x180ebf663: or rsi, rcx
    rsi = v3262;

    // 0x180ebf67a: mov rdi, r15
    rdi = v3107;

    // 0x180ebf681: xor rdi, rsi
    rdi = v3340;

    // 0x180ebf688: mov rcx, rdi
    rcx = v3362;

    // 0x180ebf68f: mov r9, rdi
    r9 = v3362;

    // 0x180ebf6c1: mov r9, rcx
    r9 = v3433;

    // 0x180ebf6dc: mov rdi, rbx
    rdi = v2928;

    // 0x180ebf6f2: lea rdi, [r10 + rsi]
    rdi = v3462;

    // 0x180ebf6f6: mov rcx, r9
    rcx = v3440;

    // 0x180ebf6f9: imul rcx, rdi
    rcx = v3492;

    // 0x180ebf700: add rcx, r15
    rcx = v3496;

    // 0x180ebf718: mov rcx, r13
    rcx = v3077;

    // 0x180ebf71e: mov r9, r8
    r9 = v3149;

    // 0x180ebf727: mov r10, r13
    r10 = v3077;

    // 0x180ebf72a: sub r10, r8
    r10 = v3566;

    // 0x180ebf72d: mov rbx, r13
    rbx = v3077;

    // 0x180ebf74f: or rbx, r10
    rbx = v3592;

    // 0x180ebf75c: mov r11, rbx
    r11 = v3646;

    // 0x180ebf75f: xor r11, r9
    r11 = v3653;

    // 0x180ebf766: mov rcx, r11
    rcx = v3664;

    // 0x180ebf76d: mov r8, r11
    r8 = v3664;

    // 0x180ebf788: mov r12, rbx
    r12 = v3646;

    // 0x180ebf78b: xor r12, r15
    r12 = v3693;

    // 0x180ebf792: mov rcx, r12
    rcx = v3715;

    // 0x180ebf799: mov r10, r12
    r10 = v3715;

    // 0x180ebf7d6: mov r11, rbx
    r11 = v3646;

    // 0x180ebf7d9: xor r11, r9
    r11 = v3795;

    // 0x180ebf7e0: mov rcx, r11
    rcx = v3806;

    // 0x180ebf7e7: mov r15, r11
    r15 = v3806;

    // 0x180ebf81d: mov r15, rbx
    r15 = v3646;

    // 0x180ebf820: xor r15, r11
    r15 = v3875;

    // 0x180ebf827: mov rcx, r15
    rcx = v3886;

    // 0x180ebf82e: mov r12, r15
    r12 = v3886;

    // 0x180ebf86c: imul rdx, rsi
    rdx = v3484;

    // 0x180ebf870: add rdx, rdi
    rdx = v3984;

    // 0x180ebf87d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2805;

    // 0x180ebf881: mov rdi, r15
    rdi = v3998;

    // 0x180ebf884: xor rdi, r8
    rdi = t3;

    // 0x180ebf887: imul rdi, r8
    rdi = t4;

    // 0x180ebf88b: mov rcx, rdi
    rcx = v4009;

    // 0x180ebf88e: shr rcx, 0x3c
    rcx = t5;

    // 0x180ebf892: mov r9, rdi
    r9 = v4009;

    // 0x180ebf895: shr r9, 0x20
    r9 = t6;

    // 0x180ebf899: shr r9, cl
    r9 = t7;

    // 0x180ebf89c: xor r9, rdi
    r9 = t8;

    // 0x180ebf89f: mov r14, r9
    r14 = v4038;

    // 0x180ebf8ac: mov r11, r15
    r11 = v3998;

    // 0x180ebf8af: xor r11, r9
    r11 = t9;

    // 0x180ebf8b2: imul r11, r9
    r11 = t10;

    // 0x180ebf8b6: mov rcx, r11
    rcx = v4058;

    // 0x180ebf8b9: shr rcx, 0x3c
    rcx = t11;

    // 0x180ebf8bd: mov rdi, r11
    rdi = v4058;

    // 0x180ebf8c0: shr rdi, 0x20
    rdi = t12;

    // 0x180ebf8c4: shr rdi, cl
    rdi = t13;

    // 0x180ebf8c7: imul r14, r8
    r14 = t14;

    // 0x180ebf8cb: xor rdi, r11
    rdi = t15;

    // 0x180ebf8ce: imul rdi, r9
    rdi = t16;

    // 0x180ebf8dc: mov r9, r15
    r9 = v3998;

    // 0x180ebf8df: xor r9, r8
    r9 = t17;

    // 0x180ebf8e2: imul r9, r8
    r9 = t18;

    // 0x180ebf8e6: mov rcx, r9
    rcx = v4113;

    // 0x180ebf8e9: shr rcx, 0x3c
    rcx = t19;

    // 0x180ebf8ed: mov r11, r9
    r11 = v4113;

    // 0x180ebf8f0: shr r11, 0x20
    r11 = t20;

    // 0x180ebf8f4: shr r11, cl
    r11 = t21;

    // 0x180ebf8f7: xor r11, r9
    r11 = t22;

    // 0x180ebf8fa: imul r11, r8
    r11 = t23;

    // 0x180ebf8fe: xor r11, rdi
    r11 = t24;

    // 0x180ebf90b: xor r8, r11
    r8 = t25;

    // 0x180ebf918: mov r11, r15
    r11 = v3998;

    // 0x180ebf91b: mov rsi, r15
    rsi = v3998;

    // 0x180ebf91e: xor r11, r9
    r11 = t26;

    // 0x180ebf921: imul r11, r9
    r11 = t27;

    // 0x180ebf925: mov rcx, r11
    rcx = v4182;

    // 0x180ebf928: shr rcx, 0x3c
    rcx = t28;

    // 0x180ebf92c: mov r15, r11
    r15 = v4182;

    // 0x180ebf92f: shr r15, 0x20
    r15 = t29;

    // 0x180ebf933: shr r15, cl
    r15 = t30;

    // 0x180ebf936: xor r15, r11
    r15 = t31;

    // 0x180ebf939: imul r15, r9
    r15 = t32;

    // 0x180ebf93d: xor r15, rdi
    r15 = t33;

    // 0x180ebf94a: xor rcx, r15
    rcx = t34;

    // 0x180ebf94d: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3988;

    // 0x180ebf952: xor r14, rdi
    r14 = t35;

    // 0x180ebf966: add r13, r14
    r13 = t36;

    // 0x180ebf96c: or rcx, r8
    rcx = t37;

    // 0x180ebf976: sete r9b
    r9 = t38;

    // 0x180ebf984: mov r11, rsi
    r11 = v4173;

    // 0x180ebf987: xor r11, r8
    r11 = t39;

    // 0x180ebf98a: imul r11, r8
    r11 = t40;

    // 0x180ebf98e: mov rcx, r11
    rcx = v4308;

    // 0x180ebf991: shr rcx, 0x3c
    rcx = t41;

    // 0x180ebf995: mov r15, r11
    r15 = v4308;

    // 0x180ebf998: shr r15, 0x20
    r15 = t42;

    // 0x180ebf99c: shr r15, cl
    r15 = t43;

    // 0x180ebf99f: xor r15, r11
    r15 = t44;

    // 0x180ebf9a2: imul r15, r8
    r15 = t45;

    // 0x180ebf9a6: xor r15, rdi
    r15 = t46;

    // 0x180ebf9b6: xor rcx, r15
    rcx = t47;

    // 0x180ebf9c0: sete r14b
    r14 = t48;

    // 0x180ebf9ce: mov r8, qword ptr [rbp - 0x40]
    r8 = v3107;

    // 0x180ebf9d2: xor r8, rdi
    r8 = v4384;

    // 0x180ebf9d9: mov rcx, r8
    rcx = v4395;

    // 0x180ebf9e0: mov r11, r8
    r11 = v4395;

    // 0x180ebf9ea: and r14d, r9d
    r14 = t49;

    // 0x180ebfa02: imul r13, r14
    r13 = t50;

    // 0x180ebfa06: mov r8, r11
    r8 = v4454;

    // 0x180ebfa09: sub r8, r13
    r8 = t51;

    // 0x180ebfa16: add rax, r8
    rax = t52;

    // 0x180ebfa19: mov r14, qword ptr [rbp - 0x48]
    r14 = v3433;

    // 0x180ebfa1d: imul rax, r14
    rax = v4488;

    // 0x180ebfa25: sub r8, rax
    r8 = t53;

    // 0x180ebfa36: imul rsi, qword ptr [rbp - 0x90]
    rsi = t54;

    // 0x180ebfa3e: mov r12, rsi
    r12 = v4525;

    // 0x180ebfa41: shr r12, 0x20
    r12 = t55;

    // 0x180ebfa4f: mov r11, r12
    r11 = v4531;

    // 0x180ebfa52: xor r11, r9
    r11 = t56;

    // 0x180ebfa55: imul r11, r9
    r11 = t57;

    // 0x180ebfa59: mov rcx, r11
    rcx = v4549;

    // 0x180ebfa5c: shr rcx, 0x3c
    rcx = t58;

    // 0x180ebfa60: mov rax, r11
    rax = v4549;

    // 0x180ebfa63: shr rax, 0x20
    rax = t59;

    // 0x180ebfa67: shr rax, cl
    rax = t60;

    // 0x180ebfa74: add rdi, r8
    rdi = t61;

    // 0x180ebfa77: xor rax, r11
    rax = t62;

    // 0x180ebfa7a: imul rax, r9
    rax = t63;

    // 0x180ebfa88: mov r9, r12
    r9 = v4531;

    // 0x180ebfa8b: xor r9, r8
    r9 = t64;

    // 0x180ebfa8e: imul r9, r8
    r9 = t65;

    // 0x180ebfa92: mov rcx, r9
    rcx = v4610;

    // 0x180ebfa95: shr rcx, 0x3c
    rcx = t66;

    // 0x180ebfa99: mov r11, r9
    r11 = v4610;

    // 0x180ebfa9c: shr r11, 0x20
    r11 = t67;

    // 0x180ebfaa0: shr r11, cl
    r11 = t68;

    // 0x180ebfaa3: xor r11, r9
    r11 = t69;

    // 0x180ebfaa6: imul r11, r8
    r11 = t70;

    // 0x180ebfaaa: xor rax, r11
    rax = t71;

    // 0x180ebfab7: mov r9, r12
    r9 = v4531;

    // 0x180ebfaba: xor r9, r8
    r9 = t72;

    // 0x180ebfabd: imul r9, r8
    r9 = t73;

    // 0x180ebfac1: mov rcx, r9
    rcx = v4668;

    // 0x180ebfac4: shr rcx, 0x3c
    rcx = t74;

    // 0x180ebfac8: mov r15, r9
    r15 = v4668;

    // 0x180ebfacb: shr r15, 0x20
    r15 = t75;

    // 0x180ebfacf: shr r15, cl
    r15 = t76;

    // 0x180ebfadc: xor rcx, rax
    rcx = t77;

    // 0x180ebfadf: xor r15, r9
    r15 = t78;

    // 0x180ebfae2: imul r15, r8
    r15 = t79;

    // 0x180ebfae6: xor r15, r11
    r15 = t80;

    // 0x180ebfaf3: xor rax, r15
    rax = t81;

    // 0x180ebfaf6: or rax, rcx
    rax = t82;

    // 0x180ebfb03: mov r9, r12
    r9 = v4531;

    // 0x180ebfb06: xor r9, r8
    r9 = t83;

    // 0x180ebfb09: imul r9, r8
    r9 = t84;

    // 0x180ebfb0d: mov rcx, r9
    rcx = v4751;

    // 0x180ebfb10: shr rcx, 0x3c
    rcx = t85;

    // 0x180ebfb14: mov r15, r9
    r15 = v4751;

    // 0x180ebfb17: shr r15, 0x20
    r15 = t86;

    // 0x180ebfb1b: shr r15, cl
    r15 = t87;

    // 0x180ebfb1e: xor r15, r9
    r15 = t88;

    // 0x180ebfb21: imul r15, r8
    r15 = t89;

    // 0x180ebfb25: xor r15, r11
    r15 = t90;

    // 0x180ebfb32: xor rcx, r15
    rcx = t91;

    // 0x180ebfb35: or rcx, rax
    rcx = t92;

    // 0x180ebfb38: setne al
    rax = t93;

    // 0x180ebfb3b: mov r8, rsi
    r8 = v4525;

    // 0x180ebfb3e: shr r8, 0x3c
    r8 = t94;

    // 0x180ebfb48: lea r11d, [r12 + r9]
    r11 = t95;

    // 0x180ebfb4c: and r11d, 0x3fff
    r11 = t96;

    // 0x180ebfb58: mov r9, qword ptr [rbp - 0x18]
    r9 = v3508;

    // 0x180ebfb60: setb cl
    rcx = t97;

    // 0x180ebfb63: mov rdx, rsi
    rdx = v4525;

    // 0x180ebfb66: mov r9, rsi
    r9 = v4525;

    // 0x180ebfb6d: shr rdx, 0x2e
    rdx = t98;

    // 0x180ebfb71: add edx, ecx
    rdx = t99;

    // 0x180ebfb79: sete dl
    rdx = t100;

    // 0x180ebfb7c: setne sil
    rsi = t101;

    // 0x180ebfb80: and cl, dl
    rcx = t102;

    // 0x180ebfb82: or cl, sil
    rcx = t103;

    // 0x180ebfb85: add cl, r8b
    rcx = t104;

    // 0x180ebfb88: dec cl
    rcx = t105;

    // 0x180ebfb8a: and cl, 8
    rcx = t106;

    // 0x180ebfb8d: shr cl, 3
    rcx = t107;

    // 0x180ebfb90: mov rdx, r9
    rdx = v4861;

    // 0x180ebfb93: shr rdx, 0x3f
    rdx = t108;

    // 0x180ebfb97: mov esi, edx
    rsi = t109;

    // 0x180ebfb99: xor sil, cl
    rsi = t110;

    // 0x180ebfb9c: and sil, dl
    rsi = t111;

    // 0x180ebfb9f: xor sil, cl
    rsi = t112;

    // 0x180ebfba2: xor sil, 1
    rsi = t113;

    // 0x180ebfba6: and sil, al
    rsi = t114;

    // 0x180ebfba9: mov eax, edx
    rax = t115;

    // 0x180ebfbab: xor al, sil
    rax = t116;

    // 0x180ebfbae: and al, dl
    rax = t117;

    // 0x180ebfbb0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4498;

    // 0x180ebfbb4: add rcx, r13
    rcx = t118;

    // 0x180ebfbb7: xor al, sil
    rax = t119;

    // 0x180ebfbba: movzx eax, al
    rax = t120;

    // 0x180ebfbbd: and eax, r14d
    rax = t121;

    // 0x180ebfbc4: imul rdi, rax
    rdi = t122;

    // 0x180ebfbc8: add rcx, rdi
    rcx = t123;

    // 0x180ebfbcb: mov r13, rcx
    r13 = v5052;

    // 0x180ebfbd8: mov rdx, r11
    rdx = v4855;

    // 0x180ebfbdb: xor rdx, rax
    rdx = v5062;

    // 0x180ebfbe2: mov rcx, rdx
    rcx = v5073;

    // 0x180ebfbe9: mov rsi, rdx
    rsi = v5073;

    // 0x180ebfbfd: mov r8, r11
    r8 = v4855;

    // 0x180ebfc00: xor r8, rdi
    r8 = v5102;

    // 0x180ebfc07: mov rcx, r8
    rcx = v5113;

    // 0x180ebfc0e: mov r9, r8
    r9 = v5113;

    // 0x180ebfc36: mov r8, rax
    r8 = v5173;

    // 0x180ebfc4a: mov rdx, r11
    rdx = v4855;

    // 0x180ebfc4d: xor rdx, rax
    rdx = v5193;

    // 0x180ebfc54: mov rcx, rdx
    rcx = v5204;

    // 0x180ebfc5b: mov rdi, rdx
    rdi = v5204;

    // 0x180ebfc83: mov rax, qword ptr [rbp - 0x78]
    rax = v2833;

    // 0x180ebfc87: mov r15, qword ptr [rbp - 0x10]
    r15 = v2868;

    // 0x180ebfc9c: sub r14, r13
    r14 = t124;

    // 0x180ebfc9f: imul r14, rax
    r14 = v5295;

    // 0x180ebfca3: mov rax, r8
    rax = v5180;

    // 0x180ebfcb6: mov r8, r11
    r8 = v4855;

    // 0x180ebfcb9: xor r8, rdx
    r8 = v5318;

    // 0x180ebfcc0: mov rcx, r8
    rcx = v5329;

    // 0x180ebfcc7: mov r9, r8
    r9 = v5329;

    // 0x180ebfd01: mov r8, rdx
    r8 = v5411;

    // 0x180ebfd12: mov rdx, r11
    rdx = v4855;

    // 0x180ebfd15: xor rdx, rax
    rdx = v5431;

    // 0x180ebfd1c: mov rcx, rdx
    rcx = v5442;

    // 0x180ebfd23: mov rdi, rdx
    rdi = v5442;

    // 0x180ebfd3e: mov rax, rdi
    rax = v5482;

    // 0x180ebfd41: mov rdi, r13
    rdi = v5060;

    // 0x180ebfd48: sub rax, r13
    rax = t125;

    // 0x180ebfd4b: sub rax, r14
    rax = t126;

    // 0x180ebfd58: add r13, rax
    r13 = t127;

    // 0x180ebfd5b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3966;

    // 0x180ebfd70: xor rbx, rax
    rbx = v5561;

    // 0x180ebfd77: mov rcx, rbx
    rcx = v5570;

    // 0x180ebfd7e: mov rsi, rbx
    rsi = v5570;

    // 0x180ebfd92: mov r10, rsi
    r10 = v5610;

    // 0x180ebfda6: lea rcx, [r11 + rax]
    rcx = v5630;

    // 0x180ebfdbb: sub r10, rdi
    r10 = t128;

    // 0x180ebfdbe: sub r10, r14
    r10 = t129;

    // 0x180ebfdc1: sub r10, r13
    r10 = v5655;

    // 0x180ebfdce: add r9, r10
    r9 = t130;

    // 0x180ebfdd1: imul r9, rdx
    r9 = v5673;

    // 0x180ebfdd5: mov rdx, r11
    rdx = v4855;

    // 0x180ebfde8: mov rbx, r11
    rbx = v4855;

    // 0x180ebfdeb: mov rdi, r11
    rdi = v4855;

    // 0x180ebfe02: xor r11, r8
    r11 = v5744;

    // 0x180ebfe09: mov rcx, r11
    rcx = v5753;

    // 0x180ebfe10: mov rsi, r11
    rsi = v5753;

    // 0x180ebfe31: mov r11, rdi
    r11 = v5726;

    // 0x180ebfe34: xor r11, r8
    r11 = v5807;

    // 0x180ebfe3b: mov rcx, r11
    rcx = v5818;

    // 0x180ebfe42: mov rdx, r11
    rdx = v5818;

    // 0x180ebfe60: mov rax, rdi
    rax = v5726;

    // 0x180ebfe6a: xor rax, r8
    rax = v5865;

    // 0x180ebfe71: mov rcx, rax
    rcx = v5887;

    // 0x180ebfe78: mov r11, rax
    r11 = v5887;

    // 0x180ebfeb3: xor rdi, rsi
    rdi = v5959;

    // 0x180ebfeba: mov rcx, rdi
    rcx = v5968;

    // 0x180ebfec1: mov r11, rdi
    r11 = v5968;

    // 0x180ebfef5: sub r10, r9
    r10 = t131;

    // 0x180ebff02: add rdx, r10
    rdx = t132;

    // 0x180ebff05: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5060;

    // 0x180ebff09: add rsi, qword ptr [rbp - 0x50]
    rsi = t133;

    // 0x180ebff0d: add rsi, r14
    rsi = t134;

    // 0x180ebff10: add rsi, r13
    rsi = v6091;

    // 0x180ebff13: add rsi, r9
    rsi = t135;

    // 0x180ebff1b: mov r15, qword ptr [rbp - 0x28]
    r15 = v5543;

    // 0x180ebff34: add rsi, rax
    rsi = t136;

    // 0x180ebff37: add rsi, rdx
    rsi = v6150;

    // 0x180ebff3e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4525;

    // 0x180ebff42: mov rax, rbx
    rax = v6177;

    // 0x180ebff45: shr rax, 0x11
    rax = t137;

    // 0x180ebff53: and rcx, rax
    rcx = t138;

    // 0x180ebff56: mov rax, qword ptr [rbp - 0x20]
    rax = v2805;

    // 0x180ebff5a: mov r10, qword ptr [rbp - 0x58]
    r10 = v3298;

    // 0x180ebff5e: add rax, r10
    rax = v6197;

    // 0x180ebff61: mov rdx, rax
    rdx = v6201;

    // 0x180ebff64: mov r13, rax
    r13 = v6201;

    // 0x180ebff67: imul rdx, qword ptr [rbp - 0x38]
    rdx = t139;

    // 0x180ebff6c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3107;

    // 0x180ebff70: add rsi, rdx
    rsi = v6213;

    // 0x180ebff85: mov edi, r12d
    rdi = t140;

    // 0x180ebff88: shl edi, 0xf
    rdi = t141;

    // 0x180ebff8b: or rcx, rdi
    rcx = t142;

    // 0x180ebff8e: mov r8, rbx
    r8 = v6177;

    // 0x180ebff91: shr r8, 0x33
    r8 = t143;

    // 0x180ebff9a: seta al
    rax = t144;

    // 0x180ebff9d: add eax, r8d
    rax = t145;

    // 0x180ebffa0: mov rdi, rax
    rdi = v6278;

    // 0x180ebffa3: shl rdi, 0x22
    rdi = t146;

    // 0x180ebffa7: or rdi, rcx
    rdi = t147;

    // 0x180ebffaa: mov r8, r9
    r8 = v6229;

    // 0x180ebffb4: mov rcx, r9
    rcx = v6229;

    // 0x180ebffbb: shr eax, 1
    rax = t148;

    // 0x180ebffbd: add eax, ecx
    rax = t149;

    // 0x180ebffc9: and r11, rdi
    r11 = t150;

    // 0x180ebffcc: lea r14, [rdi + r9]
    r14 = t151;

    // 0x180ebffda: and r14, r9
    r14 = t152;

    // 0x180ebffe2: lea rdi, [r8 + rdi + 0x10]
    rdi = t153;

    // 0x180ebffe7: seta cl
    rcx = t154;

    // 0x180ebffea: and rdi, r9
    rdi = t155;

    // 0x180ebfff1: adc ecx, eax
    rcx = t156;

    // 0x180ebfff3: shl rcx, 0x23
    rcx = t157;

    // 0x180ebfff7: add rcx, rdi
    rcx = t158;

    // 0x180ebfffa: mov rax, r10
    rax = v6199;

    // 0x180ebfffd: sub rax, rdx
    rax = t159;

    // 0x180ec0000: add rcx, rax
    rcx = t160;

    // 0x180ec0003: sub r13, rdx
    r13 = t161;

    // 0x180ec0006: mov r10, qword ptr [rbp - 0x48]
    r10 = v3433;

    // 0x180ec000a: imul rcx, r10
    rcx = v6429;

    // 0x180ec000e: mov rax, rsi
    rax = v6219;

    // 0x180ec0011: add rax, rcx
    rax = t162;

    // 0x180ec0014: sub r13, rcx
    r13 = t163;

    // 0x180ec0017: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6126;

    // 0x180ec001b: or rcx, qword ptr [rbp - 0x18]
    rcx = v5275;

    // 0x180ec0023: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5411;

    // 0x180ec0027: or rdx, r15
    rdx = v6124;

    // 0x180ec0031: or rdx, qword ptr [rbp - 0x68]
    rdx = t164;

    // 0x180ec003c: imul r13, rdx
    r13 = t165;

    // 0x180ec0040: add r13, rax
    r13 = t166;

    // 0x180ec0047: mov rax, rbx
    rax = v6177;

    // 0x180ec004a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3023;

    // 0x180ec0051: or rax, rsi
    rax = v6557;

    // 0x180ec0054: lea r11, [rbx + rsi]
    r11 = v6177;

    // 0x180ec0058: mov rdi, r11
    rdi = v6568;

    // 0x180ec005b: sub r11, rax
    r11 = t167;

    // 0x180ec005e: mov r8, r11
    r8 = v6572;

    // 0x180ec0061: lea ecx, [rbx + 1]
    rcx = t168;

    // 0x180ec0064: lea rax, [rcx + r11]
    rax = t169;

    // 0x180ec0068: and r11d, ecx
    r11 = t170;

    // 0x180ec006b: mov rdx, rax
    rdx = v6585;

    // 0x180ec006e: sub rax, r11
    rax = t171;

    // 0x180ec0071: mov r11, rsi
    r11 = v6559;

    // 0x180ec0077: and rdi, r9
    rdi = t172;

    // 0x180ec007a: and r8, r9
    r8 = t173;

    // 0x180ec007d: and rdx, r9
    rdx = t174;

    // 0x180ec0084: mov r15, rbx
    r15 = v6177;

    // 0x180ec0087: shr r15, 0x23
    r15 = t175;

    // 0x180ec008b: mov r14d, r15d
    r14 = t176;

    // 0x180ec008e: or r14d, esi
    r14 = t176;

    // 0x180ec0096: seta cl
    rcx = t177;

    // 0x180ec009f: seta r11b
    r11 = t178;

    // 0x180ec00a3: and rax, r9
    rax = t179;

    // 0x180ec00a9: adc r11d, r14d
    r11 = t180;

    // 0x180ec00ac: add r15d, esi
    r15 = t181;

    // 0x180ec00b2: adc r15d, ecx
    r15 = t182;

    // 0x180ec00b5: sub r15d, r11d
    r15 = t183;

    // 0x180ec00b8: shl r15, 0x23
    r15 = t184;

    // 0x180ec00bc: or r15, rax
    r15 = t185;

    // 0x180ec00bf: inc r12
    r12 = t186;

    // 0x180ec00c2: mov eax, r12d
    rax = t187;

    // 0x180ec00c5: and eax, 0x1fffc
    rax = t188;

    // 0x180ec00ca: shr eax, 2
    rax = t189;

    // 0x180ec00cd: mov rcx, rax
    rcx = v6787;

    // 0x180ec00d0: shl rcx, 0x22
    rcx = t190;

    // 0x180ec00d4: mov edx, r12d
    rdx = t191;

    // 0x180ec00d7: and r12d, 3
    r12 = t192;

    // 0x180ec00db: shl r12, 0x20
    r12 = t193;

    // 0x180ec00df: or r12, rcx
    r12 = t194;

    // 0x180ec00ec: and rsi, r12
    rsi = t195;

    // 0x180ec00ef: mov ecx, ebx
    rcx = t196;

    // 0x180ec00f1: or r12, rcx
    r12 = t197;

    // 0x180ec00f4: shr edx, 2
    rdx = t198;

    // 0x180ec00f7: and edx, 0x3fff8000
    rdx = t199;

    // 0x180ec00fd: or eax, edx
    rax = t200;

    // 0x180ec00ff: and r12, r9
    r12 = t201;

    // 0x180ec0102: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2820;

    // 0x180ec0109: mov rcx, rdi
    rcx = v6878;

    // 0x180ec010c: sub rcx, r15
    rcx = t202;

    // 0x180ec010f: mov rdx, rcx
    rdx = v6882;

    // 0x180ec0112: mov r11, qword ptr [rbp - 0x38]
    r11 = v4425;

    // 0x180ec0116: imul rdx, r11
    rdx = t203;

    // 0x180ec011a: add r15, rdx
    r15 = t204;

    // 0x180ec011d: shr eax, 1
    rax = t205;

    // 0x180ec0122: adc eax, 0
    rax = t206;

    // 0x180ec0125: shl rax, 0x23
    rax = t207;

    // 0x180ec0129: sub r12, r15
    r12 = t208;

    // 0x180ec012c: add r12, rax
    r12 = t209;

    // 0x180ec012f: imul r12, r10
    r12 = v6946;

    // 0x180ec0133: add rdx, r12
    rdx = t210;

    // 0x180ec0136: sub rcx, rdx
    rcx = t211;

    // 0x180ec0143: imul rax, rdi
    rax = t212;

    // 0x180ec0147: mov rdi, rcx
    rdi = v6966;

    // 0x180ec014a: imul rdi, qword ptr [rbp - 0x68]
    rdi = t213;

    // 0x180ec014f: sub rax, r15
    rax = t214;

    // 0x180ec0152: sub rax, rdi
    rax = t215;

    // 0x180ec0155: sub rax, r12
    rax = t216;

    // 0x180ec0158: mov r8, rax
    r8 = v7002;

    // 0x180ec015b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5275;

    // 0x180ec015f: imul r8, rsi
    r8 = v7010;

    // 0x180ec0163: sub rcx, rdi
    rcx = t217;

    // 0x180ec0166: sub rcx, r8
    rcx = t218;

    // 0x180ec0169: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5411;

    // 0x180ec0171: sub rax, r8
    rax = t219;

    // 0x180ec0174: sub rax, rcx
    rax = v7040;

    // 0x180ec0177: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2992;

    // 0x180ec017e: sub rdx, r15
    rdx = t220;

    // 0x180ec0181: sub rdx, rdi
    rdx = t221;

    // 0x180ec0184: sub rdx, r12
    rdx = t222;

    // 0x180ec0187: add r12, r15
    r12 = t223;

    // 0x180ec018a: add r12, rdi
    r12 = t224;

    // 0x180ec018d: sub rdx, rcx
    rdx = v7074;

    // 0x180ec0190: sub rdx, r8
    rdx = t225;

    // 0x180ec0193: add r12, r8
    r12 = t226;

    // 0x180ec0196: add r12, rcx
    r12 = v7114;

    // 0x180ec0199: mov r9, qword ptr [rbp - 0x28]
    r9 = v5543;

    // 0x180ec019d: imul rdx, r9
    rdx = v7106;

    // 0x180ec01a1: sub rax, rdx
    rax = t227;

    // 0x180ec01a4: add r12, rdx
    r12 = t228;

    // 0x180ec01a7: mov r13, qword ptr [rbp - 0x10]
    r13 = v6126;

    // 0x180ec01af: add r12, rax
    r12 = v7144;

    // 0x180ec01b5: mov rax, qword ptr [rbp - 0x118]
    rax = v3411;

    // 0x180ec01bc: or rax, qword ptr [rbp - 0x120]
    rax = v3320;

    // 0x180ec01ca: mov r14, r10
    r14 = v7184;

    // 0x180ec01cd: or r14, rsi
    r14 = v7012;

    // 0x180ec01d0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3010;

    // 0x180ec01d7: imul r14, rcx
    r14 = v7200;

    // 0x180ec01e5: mov r15, r14
    r15 = v7202;

    // 0x180ec01e8: imul r15, rdi
    r15 = t229;

    // 0x180ec01ec: add r15, qword ptr [rbp - 0x70]
    r15 = t230;

    // 0x180ec01fa: imul r14, rax
    r14 = t231;

    // 0x180ec0208: imul rax, rcx
    rax = t232;

    // 0x180ec0210: imul r8, rcx
    r8 = t233;

    // 0x180ec0214: imul rcx, rdi
    rcx = t234;

    // 0x180ec0218: add rax, r14
    rax = t235;

    // 0x180ec021f: add r15, rax
    r15 = v7214;

    // 0x180ec022c: mov r11, qword ptr [rbp - 0x78]
    r11 = v2833;

    // 0x180ec023d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2818;

    // 0x180ec0247: add r8, rdi
    r8 = t236;

    // 0x180ec024a: add r8, r14
    r8 = t237;

    // 0x180ec024d: sub r8, rax
    r8 = v7303;

    // 0x180ec0250: sub r14, rax
    r14 = v7224;

    // 0x180ec0253: add r14, rcx
    r14 = t238;

    // 0x180ec0256: imul r8, r9
    r8 = v7311;

    // 0x180ec025a: add r15, r8
    r15 = t239;

    // 0x180ec025d: sub r14, r8
    r14 = t240;

    // 0x180ec0264: add r14, r15
    r14 = v7339;

    // 0x180ec0267: mov rax, qword ptr [rbp - 0x140]
    rax = v2870;

    // 0x180ec026e: sub rax, rbx
    rax = t241;

    // 0x180ec0271: sub rax, rdx
    rax = t242;

    // 0x180ec0274: mov rcx, rax
    rcx = v7377;

    // 0x180ec0281: add rax, rcx
    rax = t243;

    // 0x180ec0284: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3855;

    // 0x180ec028b: or rcx, qword ptr [rbp - 0x108]
    rcx = v3775;

    // 0x180ec0292: or rcx, qword ptr [rbp - 0xf8]
    rcx = v3942;

    // 0x180ec029c: mov r8b, byte ptr [rbp - 1]
    r8 = t244;

    // 0x180ec02a6: mov r15, rdx
    r15 = v7424;

    // 0x180ec02a9: or r15, r13
    r15 = v7152;

    // 0x180ec02b0: add r15, rdi
    r15 = v7287;

    // 0x180ec02b3: mov rax, qword ptr [rbp - 0xb8]
    rax = v5387;

    // 0x180ec02cb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5275;

    // 0x180ec02e6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3036;

    // 0x180ec02f5: add rax, rcx
    rax = v7499;

    // 0x180ec02f8: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3049;

    // 0x180ec02ff: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5726;

    // 0x180ec0306: sub rcx, r8
    rcx = v7517;

    // 0x180ec0309: mov rdx, rcx
    rdx = v7521;

    // 0x180ec030c: imul rdx, qword ptr [rbp - 0x38]
    rdx = t245;

    // 0x180ec031e: sub rsi, r8
    rsi = v7537;

    // 0x180ec0321: sub rsi, rdx
    rsi = t246;

    // 0x180ec032e: add rdi, rsi
    rdi = t247;

    // 0x180ec0331: lea rsi, [rdx + r8]
    rsi = v7531;

    // 0x180ec0335: sub rcx, rdx
    rcx = t248;

    // 0x180ec0338: mov r8, qword ptr [rbp - 0x48]
    r8 = v3433;

    // 0x180ec033c: imul rdi, r8
    rdi = v7562;

    // 0x180ec0340: add rsi, rdi
    rsi = t249;

    // 0x180ec0343: sub rcx, rdi
    rcx = t250;

    // 0x180ec0346: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t251;

    // 0x180ec034e: add rcx, rsi
    rcx = t252;

    // 0x180ec0351: mov rdi, rcx
    rdi = v7606;

    // 0x180ec0354: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6498;

    // 0x180ec0358: or rdx, r10
    rdx = v7616;

    // 0x180ec036d: imul rcx, rdx
    rcx = v7627;

    // 0x180ec037a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4364;

    // 0x180ec0381: or rsi, qword ptr [rbp - 0xe8]
    rsi = t253;

    // 0x180ec0388: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2673;

    // 0x180ec038f: mov r9, qword ptr [rbp - 0x30]
    r9 = v6158;

    // 0x180ec0396: mov r9, qword ptr [rbp - 0x20]
    r9 = v6538;

    // 0x180ec03c5: setne dl
    rdx = t254;

    // 0x180ec03e2: mov r11, qword ptr [rbp - 0x110]
    r11 = v4242;

    // 0x180ec03e9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x180ec03ed: lea rsi, [rcx + r11]
    rsi = t255;

    // 0x180ec03f5: mov rcx, rbx
    rcx = v7277;

    // 0x180ec03f8: sub rcx, rsi
    rcx = t256;

    // 0x180ec03fb: add rax, rcx
    rax = t257;

    // 0x180ec03fe: or rdx, r8
    rdx = t258;

    // 0x180ec0401: imul rax, rdx
    rax = t259;

    // 0x180ec040f: imul rcx, rdx
    rcx = t260;

    // 0x180ec0424: imul rsi, rdx
    rsi = t261;

    // 0x180ec042c: mov r9, qword ptr [rbp - 0x160]
    r9 = v3075;

    // 0x180ec0460: mov r10, qword ptr [rbp - 0x158]
    r10 = v3077;

    // 0x180ec046b: mov rsi, r13
    rsi = v7872;

    // 0x180ec046e: sub rsi, r9
    rsi = v7884;

    // 0x180ec0471: add rdx, rsi
    rdx = v7886;

    // 0x180ec0474: mov rdi, rdx
    rdi = v7894;

    // 0x180ec0477: mov r12, qword ptr [rbp - 0x18]
    r12 = v5275;

    // 0x180ec048d: sub r13, rdi
    r13 = v7872;

    // 0x180ec0490: add r13, r8
    r13 = v7912;

    // 0x180ec0493: add rsi, r10
    rsi = v7878;

    // 0x180ec0496: mov r14, qword ptr [rbp - 0x60]
    r14 = v5411;

    // 0x180ec049e: sub rdx, rdi
    rdx = v7894;

    // 0x180ec04a1: sub rdx, r13
    rdx = v7946;

    // 0x180ec04a4: mov r8, r15
    r8 = v7859;

    // 0x180ec04a7: add r8, r9
    r8 = v7851;

    // 0x180ec04aa: sub rsi, rdi
    rsi = v7932;

    // 0x180ec04ad: add r8, rdi
    r8 = v7906;

    // 0x180ec04b0: sub rsi, r13
    rsi = v7972;

    // 0x180ec04b3: add r8, r13
    r8 = v7942;

    // 0x180ec04bb: sub rdx, rsi
    rdx = v7954;

    // 0x180ec04be: add r8, rsi
    r8 = v8004;

    // 0x180ec04c1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6126;

    // 0x180ec04c9: add r8, rdx
    r8 = v8026;

    // 0x180ec04cc: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x180ec04da: mov rdi, r11
    rdi = v7774;

    // 0x180ec04dd: add rdi, rax
    rdi = t262;

    // 0x180ec04e0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2818;

    // 0x180ec04e4: mov rdx, rbx
    rdx = v8061;

    // 0x180ec04e7: sub rdx, rdi
    rdx = t263;

    // 0x180ec04f4: mov r11, qword ptr [rbp - 0x128]
    r11 = v4454;

    // 0x180ec04fe: add rsi, rdx
    rsi = t264;

    // 0x180ec0501: mov r13, qword ptr [rbp - 0x68]
    r13 = v5030;

    // 0x180ec0505: imul rsi, r13
    rsi = t265;

    // 0x180ec0509: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x180ec050d: add rdx, rdi
    rdx = t266;

    // 0x180ec0510: mov r8, rdi
    r8 = v8053;

    // 0x180ec0513: add rdx, rsi
    rdx = t267;

    // 0x180ec0520: sub rdi, rdx
    rdi = t268;

    // 0x180ec0523: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5482;

    // 0x180ec052a: sub r15, r8
    r15 = t269;

    // 0x180ec052d: mov rdx, rdi
    rdx = v8121;

    // 0x180ec0530: imul rdx, r12
    rdx = v8139;

    // 0x180ec0534: sub r15, rsi
    r15 = t270;

    // 0x180ec0537: sub r15, rdx
    r15 = t271;

    // 0x180ec0544: add r8, r15
    r8 = t272;

    // 0x180ec0547: add rax, qword ptr [rbp - 0x20]
    rax = t273;

    // 0x180ec054b: add rax, rsi
    rax = t274;

    // 0x180ec054e: sub rdi, rdx
    rdi = t275;

    // 0x180ec0551: add rax, rdx
    rax = t276;

    // 0x180ec0558: sub rdi, r8
    rdi = v8187;

    // 0x180ec055b: add rax, r8
    rax = v8195;

    // 0x180ec0568: add rdx, rax
    rdx = t277;

    // 0x180ec056f: add rdx, rdi
    rdx = v8225;

    // 0x180ec058b: add rcx, rbx
    rcx = t278;

    // 0x180ec058e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x180ec0592: add r11, rdi
    r11 = v8278;

    // 0x180ec05a5: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8298;

    // 0x180ec05d2: mov r15, r9
    r15 = v8038;

    // 0x180ec05f7: add rsi, rdx
    rsi = v8366;

    // 0x180ec060b: mov r9, qword ptr [rbp - 0x38]
    r9 = v7836;

    // 0x180ec060f: add rdx, r9
    rdx = t279;

    // 0x180ec0612: imul rdx, r13
    rdx = t280;

    // 0x180ec0616: sub r9, rdx
    r9 = t281;

    // 0x180ec0623: lea rdi, [r9 + rsi]
    rdi = t282;

    // 0x180ec0627: imul rdi, r12
    rdi = v8423;

    // 0x180ec062b: sub r9, rdi
    r9 = t283;

    // 0x180ec0638: add r8, r9
    r8 = t284;

    // 0x180ec063f: sub r9, r8
    r9 = v8429;

    // 0x180ec064c: add r11, r9
    r11 = t285;

    // 0x180ec064f: imul r11, qword ptr [rbp - 0x28]
    r11 = v8461;

    // 0x180ec0654: sub r9, r11
    r9 = t286;

    // 0x180ec0657: add r9, rsi
    r9 = t287;

    // 0x180ec065e: add rcx, rdx
    rcx = t288;

    // 0x180ec0661: add rcx, rdi
    rcx = t289;

    // 0x180ec0664: add rcx, r8
    rcx = v8501;

    // 0x180ec0667: add rcx, r11
    rcx = t290;

    // 0x180ec066a: add rcx, r9
    rcx = v8517;

    // 0x180ec066d: add rcx, qword ptr [rbp - 0x30]
    rcx = t291;

    // 0x180ec0671: add rax, rcx
    rax = t292;

    // 0x180ec0674: add rax, 0x37e85
    rax = t293;

    // 0x180ec067a: mov r12, r15
    r12 = v8352;

    // 0x180ec0684: pop rbp
    rbp = v2057;

    // 0x1803e90cc: mov rsp, r12
    rsp = v8557;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7674;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7158;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7359;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7439;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7614;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7635;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8030;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v8599;

    // 0x180198803: mov r8, rcx
    r8 = v8599;

    // 0x180198806: imul r8, rax
    r8 = t294;

    // 0x18019880a: mov r14, r8
    r14 = v8737;

    // 0x18019880d: shr r14, 0x20
    r14 = t295;

    // 0x180198811: mov rcx, r8
    rcx = v8737;

    // 0x180198814: shr rcx, 0x3c
    rcx = t296;

    // 0x180198818: shr r14, cl
    r14 = t297;

    // 0x18019881b: mov rsi, rdx
    rsi = v8601;

    // 0x18019881e: xor r14, r8
    r14 = t298;

    // 0x180198821: imul r14, rax
    r14 = t299;

    // 0x180198825: xor r14, rdi
    r14 = t300;

    // 0x180198832: imul rax, r14
    rax = t301;

    // 0x18019883d: neg rax
    rax = t302;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t303;

    // 0x180198859: neg rax
    rax = t304;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t305;

    // 0x180198875: neg rax
    rax = t306;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t307;

    // 0x180198894: xor r8, rdi
    r8 = t308;

    // 0x180198897: xor r8, rax
    r8 = t309;

    // 0x1801988a4: imul rax, r14
    rax = t310;

    // 0x1801988af: sub r9, rax
    r9 = t311;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee7f = t319;
    *(uint8_t*)0x7fff001fee7e = t320;
    *(uint8_t*)0x7fff001fee7d = t321;
    *(uint8_t*)0x7fff001fee7c = t322;
    *(uint8_t*)0x7fff001fee7b = t323;
    *(uint8_t*)0x7fff001fee7a = t324;
    *(uint8_t*)0x7fff001fee79 = t325;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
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
    *(uint8_t*)0x7fff001feee7 = t347;
    *(uint8_t*)0x7fff001feee6 = t348;
    *(uint8_t*)0x7fff001feee5 = t349;
    *(uint8_t*)0x7fff001feee4 = t350;
    *(uint8_t*)0x7fff001feee3 = t351;
    *(uint8_t*)0x7fff001feee2 = t352;
    *(uint8_t*)0x7fff001feee1 = t353;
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
    *(uint8_t*)0x7fff001feeff = t354;
    *(uint8_t*)0x7fff001feefe = t355;
    *(uint8_t*)0x7fff001feefd = t356;
    *(uint8_t*)0x7fff001feefc = t357;
    *(uint8_t*)0x7fff001feefb = t358;
    *(uint8_t*)0x7fff001feefa = t359;
    *(uint8_t*)0x7fff001feef9 = t360;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t361;
    *(uint8_t*)0x7fff001fef0e = t362;
    *(uint8_t*)0x7fff001fef0d = t363;
    *(uint8_t*)0x7fff001fef0c = t364;
    *(uint8_t*)0x7fff001fef0b = t365;
    *(uint8_t*)0x7fff001fef0a = t366;
    *(uint8_t*)0x7fff001fef09 = t367;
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
    *(uint8_t*)0x7fff001fef37 = t368;
    *(uint8_t*)0x7fff001fef36 = t369;
    *(uint8_t*)0x7fff001fef35 = t370;
    *(uint8_t*)0x7fff001fef34 = t371;
    *(uint8_t*)0x7fff001fef33 = t372;
    *(uint8_t*)0x7fff001fef32 = t373;
    *(uint8_t*)0x7fff001fef31 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef7f = t382;
    *(uint8_t*)0x7fff001fef7e = t383;
    *(uint8_t*)0x7fff001fef7d = t384;
    *(uint8_t*)0x7fff001fef7c = t385;
    *(uint8_t*)0x7fff001fef7b = t386;
    *(uint8_t*)0x7fff001fef7a = t387;
    *(uint8_t*)0x7fff001fef79 = t388;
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
    *(uint8_t*)0x7fff001fefbf = t389;
    *(uint8_t*)0x7fff001fefbe = t390;
    *(uint8_t*)0x7fff001fefbd = t391;
    *(uint8_t*)0x7fff001fefbc = t392;
    *(uint8_t*)0x7fff001fefbb = t393;
    *(uint8_t*)0x7fff001fefba = t394;
    *(uint8_t*)0x7fff001fefb9 = t395;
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

    // 0x1803ea7b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bda6f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bda704: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ebf457: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ebf466: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xc0;
    *(uint8_t*)0x7fff001fede6 = 0x45;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0x25;
    *(uint8_t*)0x7fff001fede3 = 0xa0;
    *(uint8_t*)0x7fff001fede2 = 0xed;
    *(uint8_t*)0x7fff001fede1 = 0xaf;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x180ebf46f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t396;
    *(uint8_t*)0x7fff001fee16 = t397;
    *(uint8_t*)0x7fff001fee15 = t398;
    *(uint8_t*)0x7fff001fee14 = t399;
    *(uint8_t*)0x7fff001fee13 = t400;
    *(uint8_t*)0x7fff001fee12 = t401;
    *(uint8_t*)0x7fff001fee11 = t402;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180ebf47d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t403;
    *(uint8_t*)0x7fff001fed06 = t404;
    *(uint8_t*)0x7fff001fed05 = t405;
    *(uint8_t*)0x7fff001fed04 = t406;
    *(uint8_t*)0x7fff001fed03 = t407;
    *(uint8_t*)0x7fff001fed02 = t408;
    *(uint8_t*)0x7fff001fed01 = t409;
    *(uint64_t*)0x7fff001fed00 = v2820;

    // 0x180ebf496: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x74f48036fb45408b;

    // 0x180ebf499: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180ebf4a9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x74f48036fb45408c;

    // 0x180ebf4bb: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t410;
    *(uint8_t*)0x7fff001fecf6 = t411;
    *(uint8_t*)0x7fff001fecf5 = t412;
    *(uint8_t*)0x7fff001fecf4 = t413;
    *(uint8_t*)0x7fff001fecf3 = t414;
    *(uint8_t*)0x7fff001fecf2 = t415;
    *(uint8_t*)0x7fff001fecf1 = t416;
    *(uint64_t*)0x7fff001fecf0 = v2870;

    // 0x180ebf4f3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xd2;
    *(uint8_t*)0x7fff001fedbe = 0x79;
    *(uint8_t*)0x7fff001fedbd = 0x5d;
    *(uint8_t*)0x7fff001fedbc = 0x32;
    *(uint8_t*)0x7fff001fedbb = 0x4c;
    *(uint8_t*)0x7fff001fedba = 0xe5;
    *(uint8_t*)0x7fff001fedb9 = 0xa1;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x180ebf4fd: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x180ebf51e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x180ebf52a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t417;
    *(uint8_t*)0x7fff001fecfe = t418;
    *(uint8_t*)0x7fff001fecfd = t419;
    *(uint8_t*)0x7fff001fecfc = t420;
    *(uint8_t*)0x7fff001fecfb = t421;
    *(uint8_t*)0x7fff001fecfa = t422;
    *(uint8_t*)0x7fff001fecf9 = t423;
    *(uint64_t*)0x7fff001fecf8 = v2992;

    // 0x180ebf539: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t424;
    *(uint8_t*)0x7fff001feda6 = t425;
    *(uint8_t*)0x7fff001feda5 = t426;
    *(uint8_t*)0x7fff001feda4 = t427;
    *(uint8_t*)0x7fff001feda3 = t428;
    *(uint8_t*)0x7fff001feda2 = t429;
    *(uint8_t*)0x7fff001feda1 = t430;
    *(uint64_t*)0x7fff001feda0 = v3010;

    // 0x180ebf548: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3023;

    // 0x180ebf557: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3036;

    // 0x180ebf566: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t431;
    *(uint8_t*)0x7fff001fece6 = t432;
    *(uint8_t*)0x7fff001fece5 = t433;
    *(uint8_t*)0x7fff001fece4 = t434;
    *(uint8_t*)0x7fff001fece3 = t435;
    *(uint8_t*)0x7fff001fece2 = t436;
    *(uint8_t*)0x7fff001fece1 = t437;
    *(uint64_t*)0x7fff001fece0 = v3049;

    // 0x180ebf575: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3062;

    // 0x180ebf599: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3075;

    // 0x180ebf65d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3298;

    // 0x180ebf666: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3320;

    // 0x180ebf67d: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3107;

    // 0x180ebf6b0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x180ebf6c4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3433;

    // 0x180ebf703: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3508;

    // 0x180ebf711: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3077;

    // 0x180ebf73b: cmp r10, rcx
    *(bytes<0>*)<sym> = v3592;

    // 0x180ebf741: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ebf781: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180ebf7c1: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3775;

    // 0x180ebf808: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3855;

    // 0x180ebf852: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3942;

    // 0x180ebf868: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3966;

    // 0x180ebf955: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t438;
    *(uint8_t*)0x7fff001fed26 = t439;
    *(uint8_t*)0x7fff001fed25 = t440;
    *(uint8_t*)0x7fff001fed24 = t441;
    *(uint8_t*)0x7fff001fed23 = t442;
    *(uint8_t*)0x7fff001fed22 = t443;
    *(uint8_t*)0x7fff001fed21 = t444;
    *(uint64_t*)0x7fff001fed20 = v4242;

    // 0x180ebf96f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t445;
    *(uint8_t*)0x7fff001fed4e = t446;
    *(uint8_t*)0x7fff001fed4d = t447;
    *(uint8_t*)0x7fff001fed4c = t448;
    *(uint8_t*)0x7fff001fed4b = t449;
    *(uint8_t*)0x7fff001fed4a = t450;
    *(uint8_t*)0x7fff001fed49 = t451;
    *(uint64_t*)0x7fff001fed48 = v4277;

    // 0x180ebf9b9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t452;
    *(uint8_t*)0x7fff001fed56 = t453;
    *(uint8_t*)0x7fff001fed55 = t454;
    *(uint8_t*)0x7fff001fed54 = t455;
    *(uint8_t*)0x7fff001fed53 = t456;
    *(uint8_t*)0x7fff001fed52 = t457;
    *(uint8_t*)0x7fff001fed51 = t458;
    *(uint64_t*)0x7fff001fed50 = v4364;

    // 0x180ebf9ea: and r14d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x180ebf9ed: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t460;
    *(uint8_t*)0x7fff001fedfe = t461;
    *(uint8_t*)0x7fff001fedfd = t462;
    *(uint8_t*)0x7fff001fedfc = t463;
    *(uint8_t*)0x7fff001fedfb = t464;
    *(uint8_t*)0x7fff001fedfa = t465;
    *(uint8_t*)0x7fff001fedf9 = t466;
    *(uint64_t*)0x7fff001fedf8 = v4425;

    // 0x180ebf9fb: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xa9;
    *(uint8_t*)0x7fff001fed0e = 0x39;
    *(uint8_t*)0x7fff001fed0d = 0xb9;
    *(uint8_t*)0x7fff001fed0c = 0x6;
    *(uint8_t*)0x7fff001fed0b = 0xa4;
    *(uint8_t*)0x7fff001fed0a = 0xd0;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v4454;

    // 0x180ebfa21: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t467;
    *(uint8_t*)0x7fff001fee06 = t468;
    *(uint8_t*)0x7fff001fee05 = t469;
    *(uint8_t*)0x7fff001fee04 = t470;
    *(uint8_t*)0x7fff001fee03 = t471;
    *(uint8_t*)0x7fff001fee02 = t472;
    *(uint8_t*)0x7fff001fee01 = t473;
    *(uint64_t*)0x7fff001fee00 = v4498;

    // 0x180ebfb48: lea r11d, [r12 + r9]
    *(bytes<0>*)<sym> = t474;

    // 0x180ebfb4c: and r11d, 0x3fff
    *(bytes<0>*)<sym> = t475;

    // 0x180ebfb55: cmp r11d, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x180ebfb69: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t477;
    *(uint8_t*)0x7fff001fedc6 = t478;
    *(uint8_t*)0x7fff001fedc5 = t479;
    *(uint8_t*)0x7fff001fedc4 = t480;
    *(uint8_t*)0x7fff001fedc3 = t481;
    *(uint8_t*)0x7fff001fedc2 = t482;
    *(uint8_t*)0x7fff001fedc1 = t483;
    *(uint64_t*)0x7fff001fedc0 = v4525;

    // 0x180ebfb71: add edx, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x180ebfb73: test edx, 0x3fff
    *(bytes<0>*)<sym> = t485;

    // 0x180ebfb97: mov esi, edx
    *(bytes<0>*)<sym> = t486;

    // 0x180ebfba9: mov eax, edx
    *(bytes<0>*)<sym> = t486;

    // 0x180ebfbba: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x180ebfbbd: and eax, r14d
    *(bytes<0>*)<sym> = t489;

    // 0x180ebfbc0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t494;
    *(uint8_t*)0x7fff001fedca = t495;
    *(uint8_t*)0x7fff001fedc9 = t496;
    *(uint64_t*)0x7fff001fedc8 = v5030;

    // 0x180ebfc39: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xa3;
    *(uint8_t*)0x7fff001fed6e = 0x9f;
    *(uint8_t*)0x7fff001fed6d = 0x88;
    *(uint8_t*)0x7fff001fed6c = 0xb5;
    *(uint8_t*)0x7fff001fed6b = 0x78;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0x1f;
    *(uint64_t*)0x7fff001fed68 = v5173;

    // 0x180ebfc7c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x2c;
    *(uint8_t*)0x7fff001fed76 = 0x82;
    *(uint8_t*)0x7fff001fed75 = 0xd3;
    *(uint8_t*)0x7fff001fed74 = 0x1e;
    *(uint8_t*)0x7fff001fed73 = 0xdf;
    *(uint8_t*)0x7fff001fed72 = 0xec;
    *(uint8_t*)0x7fff001fed71 = 0x18;
    *(uint64_t*)0x7fff001fed70 = v5253;

    // 0x180ebfc8e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5275;

    // 0x180ebfced: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xc5;
    *(uint8_t*)0x7fff001fed7e = 0xa;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0x92;
    *(uint8_t*)0x7fff001fed7b = 0x26;
    *(uint8_t*)0x7fff001fed7a = 0x15;
    *(uint8_t*)0x7fff001fed79 = 0x65;
    *(uint64_t*)0x7fff001fed78 = v5387;

    // 0x180ebfd04: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5411;

    // 0x180ebfd37: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xe5;
    *(uint8_t*)0x7fff001fed66 = 0xd6;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0x3c;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x52;
    *(uint8_t*)0x7fff001fed61 = 0xeb;
    *(uint64_t*)0x7fff001fed60 = v5482;

    // 0x180ebfd44: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t497;
    *(uint8_t*)0x7fff001fee06 = t498;
    *(uint8_t*)0x7fff001fee05 = t499;
    *(uint8_t*)0x7fff001fee04 = t500;
    *(uint8_t*)0x7fff001fee03 = t501;
    *(uint8_t*)0x7fff001fee02 = t502;
    *(uint8_t*)0x7fff001fee01 = t503;
    *(uint64_t*)0x7fff001fee00 = v5060;

    // 0x180ebfd62: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5543;

    // 0x180ebfd95: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xca;
    *(uint8_t*)0x7fff001fed5e = 0x4a;
    *(uint8_t*)0x7fff001fed5d = 0x88;
    *(uint8_t*)0x7fff001fed5c = 0x99;
    *(uint8_t*)0x7fff001fed5b = 0x3c;
    *(uint8_t*)0x7fff001fed5a = 0x3;
    *(uint8_t*)0x7fff001fed59 = 0x55;
    *(uint64_t*)0x7fff001fed58 = v5610;

    // 0x180ebfddc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ebfe63: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5726;

    // 0x180ebff22: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6126;

    // 0x180ebff3a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v6158;

    // 0x180ebff85: mov edi, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x180ebff88: shl edi, 0xf
    *(bytes<0>*)<sym> = t512;

    // 0x180ebff97: cmp rdi, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x180ebff9d: add eax, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x180ebffad: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0x8;
    *(uint8_t*)0x7fff001fed8d = 0xcb;
    *(uint8_t*)0x7fff001fed8c = 0xe9;
    *(uint8_t*)0x7fff001fed8b = 0x36;
    *(uint8_t*)0x7fff001fed8a = 0x30;
    *(uint8_t*)0x7fff001fed89 = 0x4c;
    *(uint64_t*)0x7fff001fed88 = v6229;

    // 0x180ebffbb: shr eax, 1
    *(bytes<0>*)<sym> = t515;

    // 0x180ebffbd: add eax, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x180ebffdf: cmp r11, r14
    *(bytes<0>*)<sym> = t517;

    // 0x180ebffed: cmp rdi, 0x10
    *(bytes<0>*)<sym> = t518;

    // 0x180ebfff1: adc ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x180ec001f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6471;

    // 0x180ec002d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6498;

    // 0x180ec0035: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t520;
    *(uint8_t*)0x7fff001fed96 = t521;
    *(uint8_t*)0x7fff001fed95 = t522;
    *(uint8_t*)0x7fff001fed94 = t523;
    *(uint8_t*)0x7fff001fed93 = t524;
    *(uint8_t*)0x7fff001fed92 = t525;
    *(uint8_t*)0x7fff001fed91 = t526;
    *(uint64_t*)0x7fff001fed90 = v6516;

    // 0x180ec0043: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v6538;

    // 0x180ec0061: lea ecx, [rbx + 1]
    *(bytes<0>*)<sym> = t534;

    // 0x180ec0068: and r11d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x180ec008b: mov r14d, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x180ec0093: cmp r11, rdi
    *(bytes<0>*)<sym> = t537;

    // 0x180ec009c: cmp r8, rdi
    *(bytes<0>*)<sym> = t538;

    // 0x180ec00a6: cmp rdx, rax
    *(bytes<0>*)<sym> = t539;

    // 0x180ec00a9: adc r11d, r14d
    *(bytes<0>*)<sym> = t540;

    // 0x180ec00ac: add r15d, esi
    *(bytes<0>*)<sym> = t536;

    // 0x180ec00af: cmp rdx, r8
    *(bytes<0>*)<sym> = t541;

    // 0x180ec00b2: adc r15d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x180ec00b5: sub r15d, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x180ec00c2: mov eax, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x180ec00c5: and eax, 0x1fffc
    *(bytes<0>*)<sym> = t545;

    // 0x180ec00ca: shr eax, 2
    *(bytes<0>*)<sym> = t546;

    // 0x180ec00d4: mov edx, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x180ec00d7: and r12d, 3
    *(bytes<0>*)<sym> = t547;

    // 0x180ec00ef: mov ecx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x180ec00f4: shr edx, 2
    *(bytes<0>*)<sym> = t549;

    // 0x180ec00f7: and edx, 0x3fff8000
    *(bytes<0>*)<sym> = t550;

    // 0x180ec00fd: or eax, edx
    *(bytes<0>*)<sym> = t551;

    // 0x180ec011d: shr eax, 1
    *(bytes<0>*)<sym> = t552;

    // 0x180ec011f: cmp r12, rsi
    *(bytes<0>*)<sym> = t553;

    // 0x180ec0122: adc eax, 0
    *(bytes<0>*)<sym> = t554;

    // 0x180ec0393: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v7661;

    // 0x180ec039a: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v7674;

    // 0x180ec039e: mov qword ptr [rsi + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t569;
    *(uint8_t*)0x7fff001feebe = t570;
    *(uint8_t*)0x7fff001feebd = t571;
    *(uint8_t*)0x7fff001feebc = t572;
    *(uint8_t*)0x7fff001feebb = t573;
    *(uint8_t*)0x7fff001feeba = t574;
    *(uint8_t*)0x7fff001feeb9 = t575;
    *(uint64_t*)0x7fff001feeb8 = v7158;

    // 0x180ec03a2: mov qword ptr [rsi + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t576;
    *(uint8_t*)0x7fff001feec6 = t577;
    *(uint8_t*)0x7fff001feec5 = t578;
    *(uint8_t*)0x7fff001feec4 = t579;
    *(uint8_t*)0x7fff001feec3 = t580;
    *(uint8_t*)0x7fff001feec2 = t581;
    *(uint8_t*)0x7fff001feec1 = t582;
    *(uint64_t*)0x7fff001feec0 = v7359;

    // 0x180ec03a9: mov qword ptr [rsi + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x34;
    *(uint8_t*)0x7fff001feef9 = 0xe;
    *(uint64_t*)0x7fff001feef8 = v7439;

    // 0x180ec03b0: mov qword ptr [rsi + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7509;

    // 0x180ec03b7: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v7614;

    // 0x180ec03be: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7635;

    // 0x180ec03f1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t590;
    *(uint8_t*)0x7fff001fee16 = t591;
    *(uint8_t*)0x7fff001fee15 = t592;
    *(uint8_t*)0x7fff001fee14 = t593;
    *(uint8_t*)0x7fff001fee13 = t594;
    *(uint8_t*)0x7fff001fee12 = t595;
    *(uint8_t*)0x7fff001fee11 = t596;
    *(uint64_t*)0x7fff001fee10 = v7778;

    // 0x180ec0428: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t597;
    *(uint8_t*)0x7fff001fedfe = t598;
    *(uint8_t*)0x7fff001fedfd = t599;
    *(uint8_t*)0x7fff001fedfc = t600;
    *(uint8_t*)0x7fff001fedfb = t601;
    *(uint8_t*)0x7fff001fedfa = t602;
    *(uint8_t*)0x7fff001fedf9 = t603;
    *(uint64_t*)0x7fff001fedf8 = v7836;

    // 0x180ec04d3: mov qword ptr [r9 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8030;

    // 0x180ec0572: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v8237;

    // 0x180ec05ba: mov qword ptr [r9 + 0x1a0], r11
    *(uint64_t*)0x7fff001fefe0 = v8320;

    // 0x180ec05cb: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8339;

    // 0x180ec05fa: mov qword ptr [r9 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v8378;

    // 0x1803e90cf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x1803e90d4;

    // 0x1803e90dc: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x1803e90e1;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t611;
    *(uint8_t*)0x7fff001feff6 = t612;
    *(uint8_t*)0x7fff001feff5 = t613;
    *(uint8_t*)0x7fff001feff4 = t614;
    *(uint8_t*)0x7fff001feff3 = t615;
    *(uint8_t*)0x7fff001feff2 = t616;
    *(uint8_t*)0x7fff001feff1 = t617;
    *(uint64_t*)0x7fff001feff0 = v8607;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x34;
    *(uint8_t*)0x7fff001fefe9 = 0xe;
    *(uint64_t*)0x7fff001fefe8 = v8611;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t618;
    *(uint8_t*)0x7fff001fefe6 = t619;
    *(uint8_t*)0x7fff001fefe5 = t620;
    *(uint8_t*)0x7fff001fefe4 = t621;
    *(uint8_t*)0x7fff001fefe3 = t622;
    *(uint8_t*)0x7fff001fefe2 = t623;
    *(uint8_t*)0x7fff001fefe1 = t624;
    *(uint64_t*)0x7fff001fefe0 = v8627;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t625;
    *(uint8_t*)0x7fff001fefde = t626;
    *(uint8_t*)0x7fff001fefdd = t627;
    *(uint8_t*)0x7fff001fefdc = t628;
    *(uint8_t*)0x7fff001fefdb = t629;
    *(uint8_t*)0x7fff001fefda = t630;
    *(uint8_t*)0x7fff001fefd9 = t631;
    *(uint64_t*)0x7fff001fefd8 = v8585;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t632;
    *(uint8_t*)0x7fff001fefd6 = t633;
    *(uint8_t*)0x7fff001fefd5 = t634;
    *(uint8_t*)0x7fff001fefd4 = t635;
    *(uint8_t*)0x7fff001fefd3 = t636;
    *(uint8_t*)0x7fff001fefd2 = t637;
    *(uint8_t*)0x7fff001fefd1 = t638;
    *(uint64_t*)0x7fff001fefd0 = v8619;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0xed5a1ef8e87c368: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t639;
    *(uint8_t*)0x7e5a8d69aba36169 = t639;

    // 0xed5a1ef8e87c36a: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t640;
    *(uint8_t*)0x7e5a8d69aba36169 = t640;

    // 0xed5a1ef8e87c36c: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t641;
    *(uint8_t*)0x7e5a8d69aba36169 = t641;

    // 0xed5a1ef8e87c36e: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t642;
    *(uint8_t*)0x7e5a8d69aba36169 = t642;

    // 0xed5a1ef8e87c370: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t643;
    *(uint8_t*)0x7e5a8d69aba36169 = t643;

    // 0xed5a1ef8e87c372: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t644;
    *(uint8_t*)0x7e5a8d69aba36169 = t644;

    // 0xed5a1ef8e87c374: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t645;
    *(uint8_t*)0x7e5a8d69aba36169 = t645;

    // 0xed5a1ef8e87c376: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t646;
    *(uint8_t*)0x7e5a8d69aba36169 = t646;

    // 0xed5a1ef8e87c378: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t647;
    *(uint8_t*)0x7e5a8d69aba36169 = t647;

    // 0xed5a1ef8e87c37a: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t648;
    *(uint8_t*)0x7e5a8d69aba36169 = t648;

    // 0xed5a1ef8e87c37c: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t649;
    *(uint8_t*)0x7e5a8d69aba36169 = t649;

    // 0xed5a1ef8e87c37e: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t650;
    *(uint8_t*)0x7e5a8d69aba36169 = t650;

    // 0xed5a1ef8e87c380: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t651;
    *(uint8_t*)0x7e5a8d69aba36169 = t651;

    // 0xed5a1ef8e87c382: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t652;
    *(uint8_t*)0x7e5a8d69aba36169 = t652;

    // 0xed5a1ef8e87c384: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t653;
    *(uint8_t*)0x7e5a8d69aba36169 = t653;

    // 0xed5a1ef8e87c386: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t654;
    *(uint8_t*)0x7e5a8d69aba36169 = t654;

    // 0xed5a1ef8e87c388: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t655;
    *(uint8_t*)0x7e5a8d69aba36169 = t655;

    // 0xed5a1ef8e87c38a: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t656;
    *(uint8_t*)0x7e5a8d69aba36169 = t656;

    // 0xed5a1ef8e87c38c: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t657;
    *(uint8_t*)0x7e5a8d69aba36169 = t657;

    // 0xed5a1ef8e87c38e: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t658;
    *(uint8_t*)0x7e5a8d69aba36169 = t658;

    // 0xed5a1ef8e87c390: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t659;
    *(uint8_t*)0x7e5a8d69aba36169 = t659;

    // 0xed5a1ef8e87c392: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t660;
    *(uint8_t*)0x7e5a8d69aba36169 = t660;

    // 0xed5a1ef8e87c394: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t661;
    *(uint8_t*)0x7e5a8d69aba36169 = t661;

    // 0xed5a1ef8e87c396: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t662;
    *(uint8_t*)0x7e5a8d69aba36169 = t662;

    // 0xed5a1ef8e87c398: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t663;
    *(uint8_t*)0x7e5a8d69aba36169 = t663;

    // 0xed5a1ef8e87c39a: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t664;
    *(uint8_t*)0x7e5a8d69aba36169 = t664;

    // 0xed5a1ef8e87c39c: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t665;
    *(uint8_t*)0x7e5a8d69aba36169 = t665;

    // 0xed5a1ef8e87c39e: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t666;
    *(uint8_t*)0x7e5a8d69aba36169 = t666;

    // 0xed5a1ef8e87c3a0: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t667;
    *(uint8_t*)0x7e5a8d69aba36169 = t667;

    // 0xed5a1ef8e87c3a2: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t668;
    *(uint8_t*)0x7e5a8d69aba36169 = t668;

    // 0xed5a1ef8e87c3a4: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t669;
    *(uint8_t*)0x7e5a8d69aba36169 = t669;

    // 0xed5a1ef8e87c3a6: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t670;
    *(uint8_t*)0x7e5a8d69aba36169 = t670;

    // 0xed5a1ef8e87c3a8: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t671;
    *(uint8_t*)0x7e5a8d69aba36169 = t671;

    // 0xed5a1ef8e87c3aa: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t672;
    *(uint8_t*)0x7e5a8d69aba36169 = t672;

    // 0xed5a1ef8e87c3ac: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t673;
    *(uint8_t*)0x7e5a8d69aba36169 = t673;

    // 0xed5a1ef8e87c3ae: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t674;
    *(uint8_t*)0x7e5a8d69aba36169 = t674;

    // 0xed5a1ef8e87c3b0: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t675;
    *(uint8_t*)0x7e5a8d69aba36169 = t675;

    // 0xed5a1ef8e87c3b2: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t676;
    *(uint8_t*)0x7e5a8d69aba36169 = t676;

    // 0xed5a1ef8e87c3b4: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t677;
    *(uint8_t*)0x7e5a8d69aba36169 = t677;

    // 0xed5a1ef8e87c3b6: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t678;
    *(uint8_t*)0x7e5a8d69aba36169 = t678;

    // 0xed5a1ef8e87c3b8: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t679;
    *(uint8_t*)0x7e5a8d69aba36169 = t679;

    // 0xed5a1ef8e87c3ba: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t680;
    *(uint8_t*)0x7e5a8d69aba36169 = t680;

    // 0xed5a1ef8e87c3bc: add byte ptr [rax], al
    *(uint8_t*)0x7e5a8d69aba36169 = t681;
    *(uint8_t*)0x7e5a8d69aba36169 = t681;
```
