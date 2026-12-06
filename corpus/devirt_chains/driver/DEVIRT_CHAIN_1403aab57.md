# Devirtualized pseudocode — chain driver_1403aab57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aab57` |
| seed | `0xd15e69b31f4a8541` |
| insns_emulated | `4000` |
| expected_insns | `1277` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1409e7298` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3345 |
| raw mem_writes | 3869 |
| stmts after lifting | 7213 |
| constant-only writes before fold | 5057 |
| constant-only writes after fold  | 5057 |
| byte-stores coalesced | 413 |
| stmts killed by DCE | 3583 |
| CSE duplicate RHS avoided | 141 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe9a0
   rip = 0x1409e729b
```

## CSE common sub-expressions

```
    t1 = (v4913 ^ v4909)
    t2 = (v4915 * v4909)
    t3 = (v4926 >> 0x3c)
    t4 = (v4935 >> 0x20)
    t5 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
    t6 = (v4953 ^ v4951)
    t7 = (v4957 * v4951)
    t8 = (v4968 >> 0x3c)
    t9 = (v4977 >> 0x20)
   t10 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
   t11 = (v4944 ^ v4922)
   t12 = (v4993 * v4909)
   t13 = (v4986 ^ v4964)
   t14 = (v5004 * v4951)
   t15 = (v5000 ^ v5011)
   t16 = (v5022 + v5015)
   t17 = (v5034 ^ v5032)
   t18 = (v5036 * v5032)
   t19 = (v5047 >> 0x3c)
   t20 = (v5056 >> 0x20)
   t21 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t22 = (v5065 ^ v5043)
   t23 = (v5072 * v5032)
   t24 = (v5079 ^ v5011)
   t25 = (v5090 ^ v5083)
   t26 = (v5101 ^ v5099)
   t27 = (v5103 * v5099)
   t28 = (v5114 >> 0x3c)
   t29 = (v5123 >> 0x20)
   t30 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t31 = (v5132 ^ v5110)
   t32 = (v5139 * v5099)
   t33 = (v5146 ^ v5011)
   t34 = (v5157 ^ v5150)
   t35 = (v5159 | v5092)
   t36 = concat(0x0, ((v5178 == 1) ? 0x1 : 0x0))
   t37 = (v5184 ^ v5182)
   t38 = (v5186 * v5182)
   t39 = (v5197 >> 0x3c)
   t40 = (v5206 >> 0x20)
   t41 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t42 = (v5215 ^ v5193)
   t43 = (v5239 * v5182)
   t44 = (v5246 ^ v5011)
   t45 = concat(0x0, ((v5272 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5345)
   t47 = (v5024 * v5346)
   t48 = (v5397 - v5393)
   t49 = (v5407 + v5399)
   t50 = (v5417 + v5393)
   t51 = (v5542 - v5421)
   t52 = (v5900 - v5898)
   t53 = (v5910 + v5902)
   t54 = (v5993 - v5421)
   t55 = (v6028 + v6020)
   t56 = (v6394 - v6347)
   t57 = (v6987 - v6347)
   t58 = (v7005 + v6997)
   t59 = (v6347 + v3377)
   t60 = (v7031 + v7023)
   t61 = (v7066 - v7068)
   t62 = (v7078 | v5346)
   t63 = (v7087 * v7070)
   t64 = (v7132 + v7102)
   t65 = (v7125 - v7134)
   t66 = (v7171 - v7150)
   t67 = (v7195 - v7150)
   t68 = (v7223 + v7215)
   t69 = (v7243 - v7235)
   t70 = (v7354 * v7356)
   t71 = (v7372 * v7364)
   t72 = (v7378 - v7374)
   t73 = (v7394 - v7374)
   t74 = (v7364 - v7374)
   t75 = (v7734 & v7736)
   t76 = (v7738 + v7738)
   t77 = (v7726 + v7736)
   t78 = (v7753 - v7745)
   t79 = (v7765 >> 0x21)
   t80 = zext<?>(v7783)
   t81 = (v7793 & v7791)
   t82 = (v7755 & v7791)
   t83 = (v7809 >> 0x22)
   t84 = zext<?>(v7833)
   t85 = (v7757 & v7791)
   t86 = zext<?>(v7857)
   t87 = (v7858 << 0x22)
   t88 = (v7866 | v7842)
   t89 = (v7880 * v7873)
   t90 = (v7886 * v7873)
   t91 = (v7888 + v7736)
   t92 = (v7973 | v7975)
   t93 = (v7971 + v7975)
   t94 = (v7984 - v7977)
   t95 = (v7998 & v7996)
   t96 = (v7986 & v7996)
   t97 = (v8014 >> 0x24)
   t98 = zext<?>(v8032)
   t99 = zext<?>(v8048)
  t100 = (v7988 & v7996)
  t101 = zext<?>(v8072)
  t102 = (v8073 << 0x24)
  t103 = (v8057 - v8101)
  t104 = (v8103 + v8094)
  t105 = (v8125 * v8101)
  t106 = (v8412 + v3494)
  t107 = (v8414 + v8408)
  t108 = (v8463 * v8465)
  t109 = (v8493 * v8473)
  t110 = (v8481 - v8500)
  t111 = (v8473 - v8500)
  t112 = (v8590 & 0xffffffffffffff00)
  t113 = (v8599 | v8592)
  t114 = (v8612 & v8608)
  t115 = (v8614 + v8614)
  t116 = (v8608 + v8610)
  t117 = (v8629 - v8621)
  t118 = (v8637 & v8647)
  t119 = (v8639 & v8647)
  t120 = (v8588 - v8601)
  t121 = (v8671 * v8663)
  t122 = (v8601 + v8673)
  t123 = (v8685 - v8677)
  t124 = (v8701 >> 0x24)
  t125 = (v8610 >> 0x23)
  t126 = zext<?>(v8717)
  t127 = (v8727 >> 0x3)
  t128 = concat(0x0, (((~(v8745) & ~(v8749)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v8753)
  t130 = zext<?>(v8769)
  t131 = zext<?>(v8778)
  t132 = zext<?>(v8787)
  t133 = (v8788 << 0x24)
  t134 = (v8796 | v8656)
  t135 = (v8810 * v8803)
  t136 = (v8812 - v8677)
  t137 = (v8803 - v8677)
  t138 = (v8878 - v8870)
  t139 = (v9100 * v9102)
  t140 = (v9108 * v9102)
  t141 = (v9114 + v9110)
  t142 = (v9110 - v9124)
  t143 = (v9136 + v9128)
  t144 = (v9158 + v9150)
  t145 = (v9180 + v9172)
  t146 = (v9202 + v9194)
  t147 = (v9224 + v9216)
  t148 = (v9104 + v3442)
  t149 = (v9238 + v9124)
  t150 = (v9286 + v7045)
  t151 = (v9302 + v9294)
  t152 = (v9592 * v9742)
  t153 = (v9720 + v9744)
  t154 = (v16185 >> 0x2)
  t155 = zext<?>(v16194)
  t156 = (v16177 * v16195)
  t157 = zext<?>(v16218)
  t158 = zext<?>(v16281)
  t159 = zext<?>(v16286)
  t160 = zext<?>(v16294)
  t161 = zext<?>(v16304)
  t162 = zext<?>(v16312)
  t163 = zext<?>(v16321)
  t164 = zext<?>(v16330)
  t165 = zext<?>(v16333)
  t166 = zext<?>(v16342)
  t167 = zext<?>(v16347)
  t168 = zext<?>(v16355)
  t169 = zext<?>(v16363)
  t170 = zext<?>(v16419)
  t171 = zext<?>(v16440)
  t172 = zext<?>(v16462)
  t173 = zext<?>(v16465)
  t174 = zext<?>(v16533)
  t175 = zext<?>(v16559)
  t176 = concat(extract<63:16>(v16575), (extract<15:0>(v16419) + zext<?>(v16569)))
  t177 = zext<?>(v16585)
  t178 = zext<?>(v16593)
  t179 = zext<?>(v16596)
  t180 = concat(0x0, (((~(v16613) & ~(v16617)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v16628)
  t182 = zext<?>(v16639)
  t183 = zext<?>(v16648)
  t184 = zext<?>(v16659)
  t185 = zext<?>(v16667)
  t186 = zext<?>(v16677)
  t187 = zext<?>(v16692)
  t188 = zext<?>(v16733)
  t189 = zext<?>(v16736)
  t190 = zext<?>(v16757)
  t191 = zext<?>(v16788)
  t192 = zext<?>(v16791)
  t193 = zext<?>(v16919)
  t194 = zext<?>(v17031)
  t195 = concat(extract<63:16>(v17056), (extract<15:0>(v16736) + zext<?>(v17050)))
  t196 = zext<?>(v17066)
  t197 = zext<?>(v17074)
  t198 = zext<?>(v17077)
  t199 = zext<?>(v17085)
  t200 = zext<?>(v17088)
  t201 = zext<?>(v17097)
  t202 = concat(0x0, ((v17118 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v17122)
  t204 = zext<?>(v17125)
  t205 = concat(0x0, (((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v17150)
  t207 = zext<?>(v17158)
  t208 = zext<?>(v17169)
  t209 = zext<?>(v17178)
  t210 = zext<?>(v17189)
  t211 = zext<?>(v17199)
  t212 = zext<?>(v17207)
  t213 = zext<?>(v17217)
  t214 = zext<?>(v17232)
  t215 = zext<?>(v17264)
  t216 = zext<?>(v17267)
  t217 = zext<?>(v17302)
  t218 = zext<?>(v17305)
  t219 = concat(extract<63:8>(v17306), 0x0)
  t220 = concat(0x0, (((v17118 == 1) ? 0x1 : 0x0) & v16625))
  t221 = concat(0x0, ((((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0) | (((v17118 == 1) ? 0x1 : 0x0) & v16625)))
  t222 = zext<?>(v17462)
  t223 = zext<?>(v17482)
  t224 = zext<?>(v17490)
  t225 = concat(extract<63:8>(v17388), ((v17504 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v17388), (((v17504 == 1) ? 0x1 : 0x0) & ((((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0) | (((v17118 == 1) ? 0x1 : 0x0) & v16625))))
  t227 = concat(extract<63:8>(v17306), (((~(v17519) & ~(v17523)) == 1) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v17306), ((((~(v17519) & ~(v17523)) == 1) ? 0x1 : 0x0) | (((v17504 == 1) ? 0x1 : 0x0) & ((((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0) | (((v17118 == 1) ? 0x1 : 0x0) & v16625)))))
  t229 = concat(extract<63:8>(v17483), extract<7:0>(v17482))
  t230 = concat(extract<63:8>(v17483), (extract<7:0>(v17482) + ((((~(v17519) & ~(v17523)) == 1) ? 0x1 : 0x0) | (((v17504 == 1) ? 0x1 : 0x0) & ((((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0) | (((v17118 == 1) ? 0x1 : 0x0) & v16625))))))
  t231 = concat(extract<63:8>(v17570), (extract<7:0>(v17267) + zext<?>(v17560)))
  t232 = concat(extract<63:8>(v17570), ((extract<7:0>(v17267) + zext<?>(v17560)) - (extract<7:0>(v17482) + ((((~(v17519) & ~(v17523)) == 1) ? 0x1 : 0x0) | (((v17504 == 1) ? 0x1 : 0x0) & ((((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0) | (((v17118 == 1) ? 0x1 : 0x0) & v16625)))))))
  t233 = zext<?>(v17589)
  t234 = zext<?>(v17592)
  t235 = zext<?>(v17602)
  t236 = zext<?>(v17610)
  t237 = zext<?>(v17734)
  t238 = zext<?>(v18467)
  t239 = zext<?>(v18630)
  t240 = zext<?>(v18669)
  t241 = zext<?>(v18677)
  t242 = zext<?>(v18693)
  t243 = (v18618 >> 0x1c)
  t244 = concat(0x0, (0x40 & extract<7:0>(v18959)))
  t245 = concat(extract<63:8>(v19115), (extract<7:0>(v19115) + 0x40))
  t246 = concat(0x0, (0x2 * (0x40 & extract<7:0>(v18959))))
  t247 = zext<?>(v19163)
  t248 = concat(extract<63:8>(v19115), ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))))
  t249 = zext<?>(v19432)
  t250 = zext<?>(v19453)
  t251 = concat(extract<63:8>(v19164), ((extract<7:0>(v19115) + 0x40) & 0x7))
  t252 = zext<?>(v19670)
  t253 = concat(extract<63:8>(v19671), (((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7))
  t254 = concat(extract<63:8>(v19671), 0x4)
  t255 = concat(extract<63:8>(v19671), (0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))))
  t256 = concat(extract<63:8>(v19671), ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7))
  t257 = zext<?>(v19851)
  t258 = concat(extract<63:8>(v20415), extract<7:0>(v19851))
  t259 = concat(0x0, ((extract<7:0>(v19115) + 0x40) & 0x7))
  t260 = concat(extract<63:8>(v20415), (extract<7:0>(v19851) + zext<?>(v20721)))
  t261 = zext<?>(v20867)
  t262 = concat(extract<63:8>(v20868), (extract<7:0>((0xffffffffffffffff + v20865)) & 0x7))
  t263 = concat(0x0, (((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7))
  t264 = concat(extract<63:8>(v20415), ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)))
  t265 = zext<?>(v20918)
  t266 = zext<?>(v20921)
  t267 = concat(extract<63:8>(v20922), (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912)))
  t268 = concat(0x0, ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7))
  t269 = concat(0x0, ((v20936 == 1) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v20919), ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2))
  t271 = concat(extract<63:8>(v20415), (0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))))
  t272 = concat(extract<63:8>(v20415), ((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)))
  t273 = zext<?>(v20966)
  t274 = concat(extract<63:8>(v20967), ~(((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))))
  t275 = concat(extract<63:8>(v20967), (~(((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7))
  t276 = concat(extract<63:8>(v20415), (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3))
  t277 = concat(0x0, (((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)))
  t278 = concat(0x0, ((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))))
  t279 = concat(0x0, (((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)))
  t280 = zext<?>(v21017)
  t281 = concat(extract<63:8>(v21020), (extract<7:0>((0x1 + v21009)) & 0x7))
  t282 = concat(extract<63:8>(v21018), (extract<7:0>((0x1 + v21009)) | 0x3))
  t283 = concat(0x0, ((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4))
  t284 = zext<?>(v21044)
  t285 = concat(extract<63:8>(v21045), (((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)))
  t286 = zext<?>(v21055)
  t287 = concat(extract<63:8>(v21056), ((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)) & 0x7))
  t288 = concat(extract<63:8>(v21045), ((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)) << 0x3))
  t289 = concat(extract<63:8>(v21045), (((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)) << 0x3) | ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7)))
  t290 = zext<?>(v21079)
  t291 = concat(extract<63:8>(v19115), (((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) ^ 0x3))
  t292 = concat(extract<63:8>(v19115), ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) ^ 0x3) & 0x7))
  t293 = concat(extract<63:8>(v19115), (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) + (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)))
  t295 = concat(0x0, ((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) + (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) & 0x7))
  t296 = concat(extract<63:8>(v21056), (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0))
  t297 = concat(extract<63:8>(v21018), ((extract<7:0>((0x1 + v21009)) | 0x3) + (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)))
  t298 = concat(extract<63:8>(v21018), -(((extract<7:0>((0x1 + v21009)) | 0x3) + (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0))))
  t299 = concat(extract<63:8>(v21018), ((v21154 == 1) ? 0x1 : 0x0))
  t300 = concat(extract<63:8>(v21018), (((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)))
  t301 = concat(extract<63:8>(v21018), ((((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) | (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0)))
  t302 = concat(extract<63:8>(v21018), (((((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) | (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0)) - zext<?>(v21174)))
  t303 = zext<?>(v21194)
  t304 = zext<?>(v21202)
  t305 = zext<?>(v21213)
  t306 = zext<?>(v21224)
  t307 = concat(extract<63:8>(v21018), -((((((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) | (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0)) - zext<?>(v21174))))
  t308 = concat(extract<63:8>(v21018), (-((((((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) | (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0)) - zext<?>(v21174))) << 0x6))
  t309 = concat(extract<63:8>(v21080), ((((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)) << 0x3) | ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7)) & 0x3f))
  t310 = concat(extract<63:8>(v21080), (((((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)) << 0x3) | ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7)) & 0x3f) | (-((((((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) | (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0)) - zext<?>(v21174))) << 0x6)))
  t311 = zext<?>(v21277)
  t312 = zext<?>(v21292)
  t313 = concat(0x0, (((~(v21994) & ~(v21998)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v22272)
  t315 = concat(0x0, (((~(v22277) & ~(v22281)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v22299)
  t317 = zext<?>(v22524)
  t318 = zext<?>(v22609)
  t319 = zext<?>(v22612)
  t320 = zext<?>(v22639)
  t321 = zext<?>(v22681)
  t322 = zext<?>(v22703)
  t323 = concat(0x0, (((~(v22708) & ~(v22712)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v22716)
  t325 = zext<?>(v22816)
  t326 = zext<?>(v22843)
  t327 = zext<?>(v22869)
  t328 = zext<?>(v22872)
  t329 = zext<?>(v22889)
  t330 = zext<?>(v22900)
  t331 = zext<?>(v22932)
  t332 = zext<?>(v22951)
  t333 = zext<?>(v22962)
  t334 = concat(extract<63:16>(v22993), (extract<15:0>(v22951) + zext<?>(v22987)))
  t335 = concat(0x0, (((~(v23025) & ~(v23029)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v23040)
  t337 = zext<?>(v23048)
  t338 = zext<?>(v23058)
  t339 = zext<?>(v23077)
  t340 = zext<?>(v23088)
  t341 = zext<?>(v23097)
  t342 = zext<?>(v23108)
  t343 = zext<?>(v23116)
  t344 = zext<?>(v23153)
  t345 = zext<?>(v23168)
  t346 = zext<?>(v23530)
  t347 = zext<?>(v24396)
  t348 = zext<?>(v24399)
  t349 = concat(0x0, ((v24413 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v24426)
  t351 = zext<?>(v24429)
  t352 = concat(0x0, (((~(v24448) & ~(v24452)) == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v24463)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2050)
  t362 = extract<55:48>(v2050)
  t363 = extract<47:40>(v2050)
  t364 = extract<39:32>(v2050)
  t365 = extract<31:24>(v2050)
  t366 = extract<23:16>(v2050)
  t367 = extract<15:8>(v2050)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2056)
  t383 = extract<55:48>(v2056)
  t384 = extract<47:40>(v2056)
  t385 = extract<39:32>(v2056)
  t386 = extract<31:24>(v2056)
  t387 = extract<23:16>(v2056)
  t388 = extract<15:8>(v2056)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2055)
  t404 = extract<55:48>(v2055)
  t405 = extract<47:40>(v2055)
  t406 = extract<39:32>(v2055)
  t407 = extract<31:24>(v2055)
  t408 = extract<23:16>(v2055)
  t409 = extract<15:8>(v2055)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2403)
  t418 = extract<55:48>(v2403)
  t419 = extract<47:40>(v2403)
  t420 = extract<39:32>(v2403)
  t421 = extract<31:24>(v2403)
  t422 = extract<23:16>(v2403)
  t423 = extract<15:8>(v2403)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<63:56>(v3260)
  t439 = extract<55:48>(v3260)
  t440 = extract<47:40>(v3260)
  t441 = extract<39:32>(v3260)
  t442 = extract<31:24>(v3260)
  t443 = extract<23:16>(v3260)
  t444 = extract<15:8>(v3260)
  t445 = extract<63:56>(v3390)
  t446 = extract<55:48>(v3390)
  t447 = extract<47:40>(v3390)
  t448 = extract<39:32>(v3390)
  t449 = extract<31:24>(v3390)
  t450 = extract<23:16>(v3390)
  t451 = extract<15:8>(v3390)
  t452 = extract<63:56>(v3403)
  t453 = extract<55:48>(v3403)
  t454 = extract<47:40>(v3403)
  t455 = extract<39:32>(v3403)
  t456 = extract<31:24>(v3403)
  t457 = extract<23:16>(v3403)
  t458 = extract<15:8>(v3403)
  t459 = extract<63:56>(v3429)
  t460 = extract<55:48>(v3429)
  t461 = extract<47:40>(v3429)
  t462 = extract<39:32>(v3429)
  t463 = extract<31:24>(v3429)
  t464 = extract<23:16>(v3429)
  t465 = extract<15:8>(v3429)
  t466 = extract<63:56>(v3455)
  t467 = extract<55:48>(v3455)
  t468 = extract<47:40>(v3455)
  t469 = extract<39:32>(v3455)
  t470 = extract<31:24>(v3455)
  t471 = extract<23:16>(v3455)
  t472 = extract<15:8>(v3455)
  t473 = extract<63:56>(v3468)
  t474 = extract<55:48>(v3468)
  t475 = extract<47:40>(v3468)
  t476 = extract<39:32>(v3468)
  t477 = extract<31:24>(v3468)
  t478 = extract<23:16>(v3468)
  t479 = extract<15:8>(v3468)
  t480 = extract<63:56>(v3494)
  t481 = extract<55:48>(v3494)
  t482 = extract<47:40>(v3494)
  t483 = extract<39:32>(v3494)
  t484 = extract<31:24>(v3494)
  t485 = extract<23:16>(v3494)
  t486 = extract<15:8>(v3494)
  t487 = extract<63:56>(v3507)
  t488 = extract<55:48>(v3507)
  t489 = extract<47:40>(v3507)
  t490 = extract<39:32>(v3507)
  t491 = extract<31:24>(v3507)
  t492 = extract<23:16>(v3507)
  t493 = extract<15:8>(v3507)
  t494 = extract<63:56>(v3520)
  t495 = extract<55:48>(v3520)
  t496 = extract<47:40>(v3520)
  t497 = extract<39:32>(v3520)
  t498 = extract<31:24>(v3520)
  t499 = extract<23:16>(v3520)
  t500 = extract<15:8>(v3520)
  t501 = (v5250 - v5257)
  t502 = (extract<31:0>(v5297) & extract<31:0>(v5180))
  t503 = extract<63:56>(v5346)
  t504 = extract<55:48>(v5346)
  t505 = extract<47:40>(v5346)
  t506 = extract<39:32>(v5346)
  t507 = extract<31:24>(v5345)
  t508 = extract<23:16>(v5345)
  t509 = extract<15:8>(v5345)
  t510 = extract<63:56>(v7045)
  t511 = extract<55:48>(v7045)
  t512 = extract<47:40>(v7045)
  t513 = extract<39:32>(v7045)
  t514 = extract<31:24>(v7045)
  t515 = extract<23:16>(v7045)
  t516 = extract<15:8>(v7045)
  t517 = extract<63:56>(v7080)
  t518 = extract<55:48>(v7080)
  t519 = extract<47:40>(v7080)
  t520 = extract<39:32>(v7080)
  t521 = extract<31:24>(v7080)
  t522 = extract<23:16>(v7080)
  t523 = extract<15:8>(v7080)
  t524 = extract<63:56>(v7053)
  t525 = extract<55:48>(v7053)
  t526 = extract<47:40>(v7053)
  t527 = extract<39:32>(v7053)
  t528 = extract<31:24>(v7053)
  t529 = extract<23:16>(v7053)
  t530 = extract<15:8>(v7053)
  t531 = extract<63:56>(v7303)
  t532 = extract<55:48>(v7303)
  t533 = extract<47:40>(v7303)
  t534 = extract<39:32>(v7303)
  t535 = extract<31:24>(v7303)
  t536 = extract<23:16>(v7303)
  t537 = extract<15:8>(v7303)
  t538 = extract<63:56>(v7516)
  t539 = extract<55:48>(v7516)
  t540 = extract<47:40>(v7516)
  t541 = extract<39:32>(v7516)
  t542 = extract<31:24>(v7516)
  t543 = extract<23:16>(v7516)
  t544 = extract<15:8>(v7516)
  t545 = (extract<31:0>(v7767) & 0x267178fa)
  t546 = (v7802 - v7795)
  t547 = ((0x1338bc7d + extract<31:0>(v7811)) + zext<?>(v7827))
  t548 = (v7802 - v7842)
  t549 = (v7833 - (v7783 + zext<?>(v7851)))
  t550 = (0xa7c7364 | extract<31:0>(v8016))
  t551 = (v8007 - v8000)
  t552 = ((0xa7c7364 + extract<31:0>(v8016)) + zext<?>(v8042))
  t553 = (v8007 - v8057)
  t554 = (v8048 - (v8032 + zext<?>(v8066)))
  t555 = extract<63:56>(v7963)
  t556 = extract<55:48>(v7963)
  t557 = extract<47:40>(v7963)
  t558 = extract<39:32>(v7963)
  t559 = extract<31:24>(v7963)
  t560 = extract<23:16>(v7963)
  t561 = extract<15:8>(v7963)
  t562 = extract<63:56>(v8173)
  t563 = extract<55:48>(v8173)
  t564 = extract<47:40>(v8173)
  t565 = extract<39:32>(v8173)
  t566 = extract<31:24>(v8173)
  t567 = extract<23:16>(v8173)
  t568 = extract<15:8>(v8173)
  t569 = extract<63:56>(v8552)
  t570 = extract<55:48>(v8552)
  t571 = extract<47:40>(v8552)
  t572 = extract<39:32>(v8552)
  t573 = extract<31:24>(v8552)
  t574 = extract<23:16>(v8552)
  t575 = extract<15:8>(v8552)
  t576 = (extract<31:0>(v8710) & 0x68d881c)
  t577 = (v8656 - v8649)
  t578 = (extract<31:0>(v8751) | v8717)
  t579 = (v8729 - 0x7fd20993)
  t580 = (extract<31:0>(v8703) + zext<?>(v8763))
  t581 = (v8769 - v8753)
  t582 = (v8778 + 0xb46c40e)
  t583 = extract<63:56>(v8962)
  t584 = extract<55:48>(v8962)
  t585 = extract<47:40>(v8962)
  t586 = extract<39:32>(v8962)
  t587 = extract<31:24>(v8962)
  t588 = extract<23:16>(v8962)
  t589 = extract<15:8>(v8962)
  t590 = extract<63:56>(v9322)
  t591 = extract<55:48>(v9322)
  t592 = extract<47:40>(v9322)
  t593 = extract<39:32>(v9322)
  t594 = extract<31:24>(v9322)
  t595 = extract<23:16>(v9322)
  t596 = extract<15:8>(v9322)
  t597 = extract<63:56>(v9349)
  t598 = extract<55:48>(v9349)
  t599 = extract<47:40>(v9349)
  t600 = extract<39:32>(v9349)
  t601 = extract<31:24>(v9349)
  t602 = extract<23:16>(v9349)
  t603 = extract<15:8>(v9349)
  t604 = extract<63:56>(v9362)
  t605 = extract<55:48>(v9362)
  t606 = extract<47:40>(v9362)
  t607 = extract<39:32>(v9362)
  t608 = extract<31:24>(v9362)
  t609 = extract<23:16>(v9362)
  t610 = extract<15:8>(v9362)
  t611 = extract<63:56>(v9592)
  t612 = extract<55:48>(v9592)
  t613 = extract<47:40>(v9592)
  t614 = extract<39:32>(v9592)
  t615 = extract<31:24>(v9592)
  t616 = extract<23:16>(v9592)
  t617 = extract<15:8>(v9592)
  t618 = extract<63:56>(v9618)
  t619 = extract<55:48>(v9618)
  t620 = extract<47:40>(v9618)
  t621 = extract<39:32>(v9618)
  t622 = extract<31:24>(v9618)
  t623 = extract<23:16>(v9618)
  t624 = extract<15:8>(v9618)
  t625 = extract<63:56>(v9644)
  t626 = extract<55:48>(v9644)
  t627 = extract<47:40>(v9644)
  t628 = extract<39:32>(v9644)
  t629 = extract<31:24>(v9644)
  t630 = extract<23:16>(v9644)
  t631 = extract<15:8>(v9644)
  t632 = extract<63:56>(v9683)
  t633 = extract<55:48>(v9683)
  t634 = extract<47:40>(v9683)
  t635 = extract<39:32>(v9683)
  t636 = extract<31:24>(v9683)
  t637 = extract<23:16>(v9683)
  t638 = extract<15:8>(v9683)
  t639 = extract<63:56>(v9696)
  t640 = extract<55:48>(v9696)
  t641 = extract<47:40>(v9696)
  t642 = extract<39:32>(v9696)
  t643 = extract<31:24>(v9696)
  t644 = extract<23:16>(v9696)
  t645 = extract<15:8>(v9696)
  t646 = extract<63:56>(v9744)
  t647 = extract<55:48>(v9744)
  t648 = extract<47:40>(v9744)
  t649 = extract<39:32>(v9744)
  t650 = extract<31:24>(v9744)
  t651 = extract<23:16>(v9744)
  t652 = extract<15:8>(v9744)
  t653 = extract<63:56>(v9759)
  t654 = extract<55:48>(v9759)
  t655 = extract<47:40>(v9759)
  t656 = extract<39:32>(v9759)
  t657 = extract<31:24>(v9759)
  t658 = extract<23:16>(v9759)
  t659 = extract<15:8>(v9759)
  t660 = extract<31:0>(v16187)
  t661 = extract<31:0>(v16197)
  t662 = (v16281 & 0x3ff)
  t663 = (v16218 & 0x3ff)
  t664 = (v16218 & 0x182)
  t665 = (v16304 + v16304)
  t666 = -(v16312)
  t667 = extract<31:0>((v16225 + v16322))
  t668 = (v16330 + 0x382)
  t669 = extract<31:0>((0x382 + v16225))
  t670 = (v16342 & 0x3ff)
  t671 = (v16333 & 0x3ff)
  t672 = extract<63:56>(v16197)
  t673 = extract<55:48>(v16197)
  t674 = extract<47:40>(v16197)
  t675 = extract<39:32>(v16197)
  t676 = extract<31:24>(v16197)
  t677 = extract<23:16>(v16197)
  t678 = extract<15:8>(v16197)
  t679 = (extract<31:0>(v16197) >> 0xa)
  t680 = extract<63:56>(v16420)
  t681 = extract<55:48>(v16420)
  t682 = extract<47:40>(v16420)
  t683 = extract<39:32>(v16420)
  t684 = extract<31:24>(v16419)
  t685 = extract<23:16>(v16419)
  t686 = extract<15:8>(v16419)
  t687 = (v16419 & 0x3ff)
  t688 = extract<31:0>(v16406)
  t689 = (v16462 >> 0x9)
  t690 = extract<31:24>(v16465)
  t691 = extract<23:16>(v16465)
  t692 = extract<15:8>(v16465)
  t693 = extract<7:0>(v16465)
  t694 = (extract<15:0>(v16355) - extract<15:0>(v16347))
  t695 = (v16347 >> 0x9)
  t696 = extract<31:0>((v16586 + (v16549 * 0x2)))
  t697 = (v16593 & 0x1cf)
  t698 = (extract<15:0>(v16363) - extract<15:0>(v16355))
  t699 = extract<31:0>(v16619)
  t700 = (extract<31:0>(v16577) + 0x2e7)
  t701 = (v16628 - extract<31:0>(v16619))
  t702 = (v16639 - v16596)
  t703 = (v16648 << 0xa)
  t704 = (v16659 | v16363)
  t705 = (v16628 & 0x3ff)
  t706 = extract<31:24>(v16677)
  t707 = extract<23:16>(v16677)
  t708 = extract<15:8>(v16677)
  t709 = (v16648 & 0x3ff)
  t710 = extract<31:24>(v16692)
  t711 = extract<23:16>(v16692)
  t712 = extract<15:8>(v16692)
  t713 = extract<31:0>(v16731)
  t714 = (v16733 >> 0x14)
  t715 = extract<63:56>(v16737)
  t716 = extract<55:48>(v16737)
  t717 = extract<47:40>(v16737)
  t718 = extract<39:32>(v16737)
  t719 = extract<31:24>(v16736)
  t720 = extract<23:16>(v16736)
  t721 = extract<15:8>(v16736)
  t722 = (v16736 & 0x3ff)
  t723 = extract<31:24>(v16757)
  t724 = extract<23:16>(v16757)
  t725 = extract<15:8>(v16757)
  t726 = (v16788 >> 0x13)
  t727 = extract<31:24>(v16791)
  t728 = extract<23:16>(v16791)
  t729 = extract<15:8>(v16791)
  t730 = extract<7:0>(v16791)
  t731 = extract<31:24>(v16919)
  t732 = extract<23:16>(v16919)
  t733 = extract<15:8>(v16919)
  t734 = extract<31:24>(v17031)
  t735 = extract<23:16>(v17031)
  t736 = extract<15:8>(v17031)
  t737 = (extract<15:0>(v16677) - extract<15:0>(v16559))
  t738 = (v16559 >> 0x9)
  t739 = extract<31:0>((v17067 + (v17021 * 0x2)))
  t740 = (v17074 & 0x1ef)
  t741 = (v16596 + v17085)
  t742 = -(v17088)
  t743 = (v17097 & 0x3ff)
  t744 = extract<31:0>(v17120)
  t745 = (v17122 & v17085)
  t746 = (extract<15:0>(v16692) - extract<15:0>(v16677))
  t747 = (v17125 | extract<31:0>(v17148))
  t748 = (extract<31:0>(v17058) + 0x2f7)
  t749 = (v17158 - v17077)
  t750 = (v17169 - v17150)
  t751 = (v17178 << 0x14)
  t752 = (v16667 & 0xfffff)
  t753 = (v17199 | v17189)
  t754 = (v17158 & 0x3ff)
  t755 = extract<31:24>(v17217)
  t756 = extract<23:16>(v17217)
  t757 = extract<15:8>(v17217)
  t758 = (v17178 & 0x3ff)
  t759 = extract<31:0>(v17262)
  t760 = (v17264 >> 0x1e)
  t761 = extract<63:56>(v17268)
  t762 = extract<55:48>(v17268)
  t763 = extract<47:40>(v17268)
  t764 = extract<39:32>(v17268)
  t765 = extract<31:24>(v17267)
  t766 = extract<23:16>(v17267)
  t767 = extract<15:8>(v17267)
  t768 = (v17302 >> 0x1d)
  t769 = extract<31:24>(v17305)
  t770 = extract<23:16>(v17305)
  t771 = extract<15:8>(v17305)
  t772 = extract<7:0>(v17305)
  t773 = (v17150 + v17077)
  t774 = (v17031 >> 0x9)
  t775 = -(v17462)
  t776 = (v17490 & 0x3ff)
  t777 = (extract<15:0>(v17232) - extract<15:0>(v17217))
  t778 = (extract<15:0>(v17217) - extract<15:0>(v17031))
  t779 = ((extract<7:0>(v17267) + zext<?>(v17560)) - (extract<7:0>(v17482) + ((((~(v17519) & ~(v17523)) == 1) ? 0x1 : 0x0) | (((v17504 == 1) ? 0x1 : 0x0) & ((((~(v17142) & ~(v17146)) == 1) ? 0x1 : 0x0) | (((v17118 == 1) ? 0x1 : 0x0) & v16625))))))
  t780 = zext<?>(v17588)
  t781 = (v17589 << 0x1e)
  t782 = (v17207 & 0x3fffffff)
  t783 = (v17602 | v17592)
  t784 = (0x5f69bc6d - v17610)
  t785 = extract<31:24>(v17610)
  t786 = extract<23:16>(v17610)
  t787 = extract<15:8>(v17610)
  t788 = extract<7:0>(v17610)
  t789 = extract<31:0>(v18465)
  t790 = extract<31:0>((v18590 + v18628))
  t791 = extract<31:24>(v18465)
  t792 = extract<23:16>(v18465)
  t793 = extract<15:8>(v18465)
  t794 = extract<7:0>(v18465)
  t795 = extract<63:56>(v18656)
  t796 = extract<55:48>(v18656)
  t797 = extract<47:40>(v18656)
  t798 = extract<39:32>(v18656)
  t799 = (v18467 & 0x9dafc87a)
  t800 = (v18669 + v18669)
  t801 = extract<31:24>((v18590 + v18628))
  t802 = extract<23:16>((v18590 + v18628))
  t803 = extract<15:8>((v18590 + v18628))
  t804 = (v18630 - v18677)
  t805 = extract<63:56>(v18694)
  t806 = extract<55:48>(v18694)
  t807 = extract<47:40>(v18694)
  t808 = extract<39:32>(v18694)
  t809 = extract<31:24>(v18693)
  t810 = extract<23:16>(v18693)
  t811 = extract<15:8>(v18693)
  t812 = extract<31:0>(v19147)
  t813 = extract<31:24>((v18630 & 0x3ff))
  t814 = extract<23:16>((v18630 & 0x3ff))
  t815 = extract<15:8>((v18630 & 0x3ff))
  t816 = (v18630 & 0x3ff)
  t817 = extract<31:24>((v18467 & 0x3ff))
  t818 = extract<23:16>((v18467 & 0x3ff))
  t819 = extract<15:8>((v18467 & 0x3ff))
  t820 = extract<7:0>((v18467 & 0x3ff))
  t821 = (v18467 & 0x3ff)
  t822 = extract<63:56>(v19433)
  t823 = extract<55:48>(v19433)
  t824 = extract<47:40>(v19433)
  t825 = extract<39:32>(v19433)
  t826 = extract<31:24>(v19432)
  t827 = extract<23:16>(v19432)
  t828 = extract<15:8>(v19432)
  t829 = (v18693 & 0x3ff)
  t830 = extract<63:56>(v19454)
  t831 = extract<55:48>(v19454)
  t832 = extract<47:40>(v19454)
  t833 = extract<39:32>(v19454)
  t834 = extract<31:24>(v19453)
  t835 = extract<23:16>(v19453)
  t836 = extract<15:8>(v19453)
  t837 = ((extract<7:0>(v19115) + 0x40) & 0x7)
  t838 = extract<63:56>(v19115)
  t839 = extract<55:48>(v19115)
  t840 = extract<47:40>(v19115)
  t841 = extract<39:32>(v19115)
  t842 = extract<31:24>(v19115)
  t843 = extract<23:16>(v19115)
  t844 = extract<15:8>(v19115)
  t845 = extract<31:0>(v19166)
  t846 = ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7)
  t847 = (extract<31:0>(v19849) >> 0x1f)
  t848 = extract<63:56>(v19852)
  t849 = extract<55:48>(v19852)
  t850 = extract<47:40>(v19852)
  t851 = extract<39:32>(v19852)
  t852 = extract<31:24>(v19851)
  t853 = extract<23:16>(v19851)
  t854 = extract<15:8>(v19851)
  t855 = extract<31:0>((0xffffffffffffffff + v20865))
  t856 = (((extract<7:0>(v19115) + 0x40) & 0x7) - (((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7))
  t857 = ((extract<7:0>((0xffffffffffffffff + v20865)) & 0x7) - (((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7))
  t858 = extract<31:0>(v20884)
  t859 = extract<31:0>(v20902)
  t860 = (((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7) - 0x5)
  t861 = extract<31:0>(v20865)
  t862 = ((extract<7:0>((0xffffffffffffffff + v20865)) & 0x7) - (~(((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7))
  t863 = extract<31:0>((0x1 + v21009))
  t864 = extract<31:0>(v21036)
  t865 = extract<31:0>(v21047)
  t866 = extract<31:0>(v21072)
  t867 = (((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7) - ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) ^ 0x3) & 0x7))
  t868 = (-(((extract<7:0>((0x1 + v21009)) | 0x3) + (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0))) & 0x5)
  t869 = (((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) + (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) & 0x7) - (extract<7:0>((0x1 + v21009)) & 0x7))
  t870 = (v18693 & 0x17c)
  t871 = (v21194 + v21194)
  t872 = (0x37c + v18693)
  t873 = (v21213 - v21202)
  t874 = (((((((((((v20936 == 1) ? 0x1 : 0x0) - zext<?>(v20987)) + (((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888)) + zext<?>(v20912))) - (((0x2 * ((extract<7:0>(v19851) + zext<?>(v20721)) - zext<?>(v20888))) | ((((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959)))) & 0x7) >> 0x2)) & 0x3)) + 0x4) - (extract<7:0>((0x1 + v21009)) | 0x3)) << 0x3) | ((0x4 - ((extract<7:0>(v19115) + 0x40) - (0x2 * (0x40 & extract<7:0>(v18959))))) & 0x7)) & 0x3f) | (-((((((v21154 == 1) ? 0x1 : 0x0) & (((~(v21100) & ~(v21104)) == 1) ? 0x1 : 0x0)) | (((~(v21125) & ~(v21129)) == 1) ? 0x1 : 0x0)) - zext<?>(v21174))) << 0x6))
  t875 = (v21213 & 0x3ff)
  t876 = extract<31:24>(v21277)
  t877 = extract<23:16>(v21277)
  t878 = extract<15:8>(v21277)
  t879 = extract<7:0>(v21277)
  t880 = (v21224 & 0x3ff)
  t881 = extract<31:24>(v21292)
  t882 = extract<23:16>(v21292)
  t883 = extract<15:8>(v21292)
  t884 = -(extract<15:0>((v18467 & 0x3ff)))
  t885 = extract<31:0>(v22000)
  t886 = (0x7a - extract<15:0>(v22272))
  t887 = extract<31:0>(v22283)
  t888 = (0x2bf2 + v16419)
  t889 = (v22524 + v22609)
  t890 = (v22612 + extract<31:0>(v22283))
  t891 = extract<63:56>(v22658)
  t892 = extract<55:48>(v22658)
  t893 = extract<47:40>(v22658)
  t894 = extract<39:32>(v22658)
  t895 = extract<31:24>(v22639)
  t896 = extract<23:16>(v22639)
  t897 = extract<15:8>(v22639)
  t898 = (v22639 & 0x3ff)
  t899 = extract<31:24>(v22681)
  t900 = extract<23:16>(v22681)
  t901 = extract<15:8>(v22681)
  t902 = extract<7:0>(v22681)
  t903 = (extract<15:0>(v19453) - extract<15:0>(v22703))
  t904 = extract<31:0>(v22714)
  t905 = (((~(v22708) & ~(v22712)) == 1) ? 0x1 : 0x0)
  t906 = (v16419 + v22609)
  t907 = (v19432 >> 0x9)
  t908 = extract<31:0>((v22844 + (v22861 * 0x2)))
  t909 = (v22869 & 0x57e4)
  t910 = extract<31:24>(v22872)
  t911 = extract<23:16>(v22872)
  t912 = extract<15:8>(v22872)
  t913 = extract<7:0>(v22872)
  t914 = (v22639 - v22716)
  t915 = (v22816 & 0x3ff)
  t916 = extract<31:24>(v22900)
  t917 = extract<23:16>(v22900)
  t918 = extract<15:8>(v22900)
  t919 = extract<7:0>(v22900)
  t920 = extract<63:56>(v22933)
  t921 = extract<55:48>(v22933)
  t922 = extract<47:40>(v22933)
  t923 = extract<39:32>(v22933)
  t924 = extract<31:24>(v22932)
  t925 = extract<23:16>(v22932)
  t926 = extract<15:8>(v22932)
  t927 = (v22889 - v22872)
  t928 = (v22951 & 0x3ff)
  t929 = extract<63:56>(v22963)
  t930 = extract<55:48>(v22963)
  t931 = extract<47:40>(v22963)
  t932 = extract<39:32>(v22963)
  t933 = extract<31:24>(v22962)
  t934 = extract<23:16>(v22962)
  t935 = extract<15:8>(v22962)
  t936 = (extract<15:0>(v21277) - extract<15:0>(v19453))
  t937 = extract<63:56>(v22952)
  t938 = extract<55:48>(v22952)
  t939 = extract<47:40>(v22952)
  t940 = extract<39:32>(v22952)
  t941 = extract<31:24>(v22951)
  t942 = extract<23:16>(v22951)
  t943 = extract<15:8>(v22951)
  t944 = (extract<15:0>(v21292) - extract<15:0>(v21277))
  t945 = extract<31:0>(v23031)
  t946 = (v19453 >> 0x9)
  t947 = extract<31:0>((v23041 + (v22952 * 0x2)))
  t948 = extract<31:24>((v23041 + (v22952 * 0x2)))
  t949 = extract<23:16>((v23041 + (v22952 * 0x2)))
  t950 = extract<15:8>((v23041 + (v22952 * 0x2)))
  t951 = extract<7:0>((v23041 + (v22952 * 0x2)))
  t952 = (v23048 & 0x17)
  t953 = extract<31:24>(v23058)
  t954 = extract<23:16>(v23058)
  t955 = extract<15:8>(v23058)
  t956 = extract<7:0>(v23058)
  t957 = (extract<31:0>(v23006) + 0x20b)
  t958 = (v23077 - extract<31:0>(v23031))
  t959 = (v23088 - v23058)
  t960 = (v23097 << 0xa)
  t961 = (v23108 | v21292)
  t962 = extract<63:56>(v23117)
  t963 = extract<55:48>(v23117)
  t964 = extract<47:40>(v23117)
  t965 = extract<39:32>(v23117)
  t966 = extract<31:24>(v23116)
  t967 = extract<23:16>(v23116)
  t968 = extract<15:8>(v23116)
  t969 = (v23077 & 0x3ff)
  t970 = extract<31:24>(v23153)
  t971 = extract<23:16>(v23153)
  t972 = extract<15:8>(v23153)
  t973 = extract<7:0>(v23153)
  t974 = (v23097 & 0x3ff)
  t975 = extract<31:24>(v23168)
  t976 = extract<23:16>(v23168)
  t977 = extract<15:8>(v23168)
  t978 = extract<7:0>(v23168)
  t979 = extract<63:56>(v23507)
  t980 = extract<55:48>(v23507)
  t981 = extract<47:40>(v23507)
  t982 = extract<39:32>(v23507)
  t983 = (0x60840ba + v16736)
  t984 = extract<63:56>(v23531)
  t985 = extract<55:48>(v23531)
  t986 = extract<47:40>(v23531)
  t987 = extract<39:32>(v23531)
  t988 = extract<31:24>(v23530)
  t989 = extract<23:16>(v23530)
  t990 = extract<15:8>(v23530)
  t991 = (v16419 + v24396)
  t992 = (v24399 & 0x3ff)
  t993 = ((v24413 == 1) ? 0x1 : 0x0)
  t994 = extract<31:0>(v24417)
  t995 = (v24426 & v24396)
  t996 = -(extract<15:0>(v22900))
  t997 = extract<31:0>(v24454)
  t998 = (v24429 | extract<31:0>(v24454))
  t999 = extract<31:24>(v24463)
  t1000 = extract<23:16>(v24463)
  t1001 = extract<15:8>(v24463)
  t1002 = extract<7:0>(v24463)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419bff14: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140eb7d80: mov rbp, rsp
    rbp = v2770;

    // 0x140eb7d8a: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140eb7d92: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x140eb7d9a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140eb7dda: mov rsi, rdx
    rsi = v2854;

    // 0x140eb7e2e: or rdx, rsi
    rdx = v2916;

    // 0x140eb7e35: imul rcx, rdx
    rcx = v2960;

    // 0x140eb7e4d: mov r8, r15
    r8 = v2794;

    // 0x140eb7e50: xor r8, rsi
    r8 = v3017;

    // 0x140eb7e57: mov rcx, r8
    rcx = v3028;

    // 0x140eb7e5e: mov rdx, r8
    rdx = v3028;

    // 0x140eb7e75: mov r9, r15
    r9 = v2794;

    // 0x140eb7e78: xor r9, r8
    r9 = v3064;

    // 0x140eb7e7f: mov rcx, r9
    rcx = v3075;

    // 0x140eb7e86: mov r10, r9
    r10 = v3075;

    // 0x140eb7ea8: mov r8, r15
    r8 = v2794;

    // 0x140eb7eab: xor r8, rsi
    r8 = v3126;

    // 0x140eb7eb2: mov rcx, r8
    rcx = v3137;

    // 0x140eb7eb9: mov r9, r8
    r9 = v3137;

    // 0x140eb7eda: mov rax, r10
    rax = v3115;

    // 0x140eb7ef8: mov r9, r11
    r9 = v2796;

    // 0x140eb7f19: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140eb7f1e: add rsi, rdx
    rsi = v3258;

    // 0x140eb7f3c: mov r13, rdx
    r13 = v3288;

    // 0x140eb7f51: or r8, rcx
    r8 = v3168;

    // 0x140eb7f65: mov r10, r15
    r10 = v2794;

    // 0x140eb7f68: xor r10, r8
    r10 = v3326;

    // 0x140eb7f6f: mov rcx, r10
    rcx = v3348;

    // 0x140eb7f76: mov r11, r10
    r11 = v3348;

    // 0x140eb7f80: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140eb7f8b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140eb7f94: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140eb7fac: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140eb7fbb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140eb7fca: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140eb7fd9: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140eb7ff7: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140eb8006: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140eb8015: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140eb8056: mov r8, r13
    r8 = v3292;

    // 0x140eb805d: imul rcx, r11
    rcx = v3587;

    // 0x140eb8061: mov r15, qword ptr [rbp - 0x28]
    r15 = v2931;

    // 0x140eb806b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2792;

    // 0x140eb8075: mov r10, qword ptr [rbp - 0x38]
    r10 = v2968;

    // 0x140eb8079: imul rsi, r10
    rsi = v3603;

    // 0x140eb80be: mov rsi, r8
    rsi = v3585;

    // 0x140eb80f2: imul rdi, r11
    rdi = v3723;

    // 0x140eb80fe: mov rcx, r15
    rcx = v3593;

    // 0x140eb8104: sub rcx, rsi
    rcx = v3776;

    // 0x140eb8117: add rax, rsi
    rax = v3802;

    // 0x140eb811f: add rax, rdi
    rax = v3810;

    // 0x140eb8133: sub rcx, qword ptr [rbp - 0x58]
    rcx = v3843;

    // 0x140eb814c: imul rbx, r11
    rbx = v3879;

    // 0x140eb8156: mov rsi, r10
    rsi = v3629;

    // 0x140eb8159: imul r13, r10
    r13 = v3893;

    // 0x140eb816a: mov r10, r9
    r10 = v3217;

    // 0x140eb8177: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3442;

    // 0x140eb8187: imul rdx, r11
    rdx = v3938;

    // 0x140eb818b: mov r8, r11
    r8 = v3578;

    // 0x140eb81a2: imul rcx, rsi
    rcx = v3981;

    // 0x140eb81c3: mov r11, qword ptr [rbp - 0x10]
    r11 = v2792;

    // 0x140eb81c7: mov rcx, r11
    rcx = v4037;

    // 0x140eb81ed: mov rcx, r9
    rcx = v3920;

    // 0x140eb820a: imul rdx, r8
    rdx = v4076;

    // 0x140eb8222: mov rdx, r11
    rdx = v4037;

    // 0x140eb822b: mov r8, qword ptr [rbp - 8]
    r8 = v2886;

    // 0x140eb8237: sub rdx, rsi
    rdx = v4165;

    // 0x140eb8244: mov r9, qword ptr [rbp - 0x58]
    r9 = v2794;

    // 0x140eb8248: mov rdi, r9
    rdi = v4200;

    // 0x140eb824b: xor rdi, rsi
    rdi = v4198;

    // 0x140eb8252: mov rcx, rdi
    rcx = v4211;

    // 0x140eb8259: mov rax, rdi
    rax = v4211;

    // 0x140eb8270: mov r11, rcx
    r11 = v4242;

    // 0x140eb8284: mov rsi, r9
    rsi = v4200;

    // 0x140eb8287: xor rsi, rdx
    rsi = v4263;

    // 0x140eb828e: mov rcx, rsi
    rcx = v4274;

    // 0x140eb8295: mov r15, rsi
    r15 = v4274;

    // 0x140eb82a6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3662;

    // 0x140eb82b0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3860;

    // 0x140eb82b8: mov rcx, r9
    rcx = v4200;

    // 0x140eb82bb: add rdx, r9
    rdx = v4200;

    // 0x140eb82c2: mov r12, qword ptr [rbp - 0x30]
    r12 = v2854;

    // 0x140eb8312: mov rdx, rcx
    rdx = v4330;

    // 0x140eb8315: mov r10, rcx
    r10 = v4330;

    // 0x140eb8318: xor rdx, r11
    rdx = v4440;

    // 0x140eb831f: mov rcx, rdx
    rcx = v4453;

    // 0x140eb8326: mov rax, rdx
    rax = v4453;

    // 0x140eb8365: or rcx, r8
    rcx = v4420;

    // 0x140eb8375: mov rdi, r10
    rdi = v4444;

    // 0x140eb8378: mov r13, r10
    r13 = v4444;

    // 0x140eb837b: xor rdi, rdx
    rdi = v4569;

    // 0x140eb8382: mov rcx, rdi
    rcx = v4582;

    // 0x140eb8389: mov r8, rdi
    r8 = v4582;

    // 0x140eb83c7: imul rdx, r11
    rdx = v4670;

    // 0x140eb83dc: mov r8, qword ptr [rbp - 0x48]
    r8 = v3916;

    // 0x140eb83fd: mov rdi, qword ptr [rbp - 8]
    rdi = v2886;

    // 0x140eb8405: sub rsi, rcx
    rsi = v4732;

    // 0x140eb840c: add r9, rcx
    r9 = v4754;

    // 0x140eb8413: add r9, rsi
    r9 = v4762;

    // 0x140eb8461: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4821;

    // 0x140eb8481: add rax, rsi
    rax = v4878;

    // 0x140eb8495: mov rax, qword ptr [rbp - 0x98]
    rax = v3429;

    // 0x140eb849c: mov r8, rax
    r8 = v4911;

    // 0x140eb849f: xor r8, rsi
    r8 = t1;

    // 0x140eb84a2: imul r8, rsi
    r8 = t2;

    // 0x140eb84a6: mov rcx, r8
    rcx = v4922;

    // 0x140eb84a9: shr rcx, 0x3c
    rcx = t3;

    // 0x140eb84ad: mov rdx, r8
    rdx = v4922;

    // 0x140eb84b0: shr rdx, 0x20
    rdx = t4;

    // 0x140eb84b4: shr rdx, cl
    rdx = t5;

    // 0x140eb84c1: mov r10, rax
    r10 = v4911;

    // 0x140eb84c4: mov rbx, rax
    rbx = v4911;

    // 0x140eb84c7: xor r10, rdi
    r10 = t6;

    // 0x140eb84ca: imul r10, rdi
    r10 = t7;

    // 0x140eb84ce: mov rcx, r10
    rcx = v4964;

    // 0x140eb84d1: shr rcx, 0x3c
    rcx = t8;

    // 0x140eb84d5: mov rax, r10
    rax = v4964;

    // 0x140eb84d8: shr rax, 0x20
    rax = t9;

    // 0x140eb84dc: shr rax, cl
    rax = t10;

    // 0x140eb84df: xor rdx, r8
    rdx = t11;

    // 0x140eb84e2: imul rdx, rsi
    rdx = t12;

    // 0x140eb84e6: xor rax, r10
    rax = t13;

    // 0x140eb84e9: imul rax, rdi
    rax = t14;

    // 0x140eb84ed: xor rdx, rax
    rdx = t15;

    // 0x140eb84fa: add rsi, rdx
    rsi = t16;

    // 0x140eb8507: mov rdi, rbx
    rdi = v4955;

    // 0x140eb850a: xor rdi, rdx
    rdi = t17;

    // 0x140eb850d: imul rdi, rdx
    rdi = t18;

    // 0x140eb8511: mov rcx, rdi
    rcx = v5043;

    // 0x140eb8514: shr rcx, 0x3c
    rcx = t19;

    // 0x140eb8518: mov r8, rdi
    r8 = v5043;

    // 0x140eb851b: shr r8, 0x20
    r8 = t20;

    // 0x140eb851f: shr r8, cl
    r8 = t21;

    // 0x140eb8522: xor r8, rdi
    r8 = t22;

    // 0x140eb8525: imul r8, rdx
    r8 = t23;

    // 0x140eb8529: xor r8, rax
    r8 = t24;

    // 0x140eb8536: xor rdx, r8
    rdx = t25;

    // 0x140eb8543: mov r8, rbx
    r8 = v4955;

    // 0x140eb8546: xor r8, rdi
    r8 = t26;

    // 0x140eb8549: imul r8, rdi
    r8 = t27;

    // 0x140eb854d: mov rcx, r8
    rcx = v5110;

    // 0x140eb8550: shr rcx, 0x3c
    rcx = t28;

    // 0x140eb8554: mov r10, r8
    r10 = v5110;

    // 0x140eb8557: shr r10, 0x20
    r10 = t29;

    // 0x140eb855b: shr r10, cl
    r10 = t30;

    // 0x140eb855e: xor r10, r8
    r10 = t31;

    // 0x140eb8561: imul r10, rdi
    r10 = t32;

    // 0x140eb8565: xor r10, rax
    r10 = t33;

    // 0x140eb8572: xor rcx, r10
    rcx = t34;

    // 0x140eb8578: or rcx, rdx
    rcx = t35;

    // 0x140eb857b: sete r14b
    r14 = t36;

    // 0x140eb8589: mov rdi, rbx
    rdi = v4955;

    // 0x140eb858c: xor rdi, rdx
    rdi = t37;

    // 0x140eb858f: imul rdi, rdx
    rdi = t38;

    // 0x140eb8593: mov rcx, rdi
    rcx = v5193;

    // 0x140eb8596: shr rcx, 0x3c
    rcx = t39;

    // 0x140eb859a: mov r8, rdi
    r8 = v5193;

    // 0x140eb859d: shr r8, 0x20
    r8 = t40;

    // 0x140eb85a1: shr r8, cl
    r8 = t41;

    // 0x140eb85ae: mov r9, qword ptr [rbp - 0x50]
    r9 = v3822;

    // 0x140eb85b2: mov r10, qword ptr [rbp - 0x18]
    r10 = v4332;

    // 0x140eb85ba: xor r8, rdi
    r8 = t42;

    // 0x140eb85bd: imul r8, rdx
    r8 = t43;

    // 0x140eb85c1: xor r8, rax
    r8 = t44;

    // 0x140eb85de: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4009;

    // 0x140eb85e5: mov rax, qword ptr [rax + rcx]
    rax = v4314;

    // 0x140eb85f4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4175;

    // 0x140eb85f8: lea rax, [rcx + rax]
    rax = v5291;

    // 0x140eb85fc: sete r10b
    r10 = t45;

    // 0x140eb860a: mov r12, r13
    r12 = v4573;

    // 0x140eb860d: mov rdi, r13
    rdi = v4573;

    // 0x140eb8610: xor rdi, rdx
    rdi = v5299;

    // 0x140eb8617: mov rcx, rdi
    rcx = v5312;

    // 0x140eb861e: mov r8, rdi
    r8 = v5312;

    // 0x140eb8628: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4353;

    // 0x140eb862c: mov r13, qword ptr [rcx + rax]
    r13 = v4314;

    // 0x140eb8630: and r10d, r14d
    r10 = t46;

    // 0x140eb8648: imul rsi, r10
    rsi = t47;

    // 0x140eb864c: mov rax, r8
    rax = v5375;

    // 0x140eb864f: sub rax, rsi
    rax = t48;

    // 0x140eb865c: add rdx, rax
    rdx = t49;

    // 0x140eb865f: imul rdx, r11
    rdx = v5409;

    // 0x140eb8663: add rdx, rsi
    rdx = t50;

    // 0x140eb8670: mov r9, r13
    r9 = v5343;

    // 0x140eb867a: mov rcx, r9
    rcx = v5440;

    // 0x140eb8681: mov rsi, r9
    rsi = v5440;

    // 0x140eb8695: mov r11, r13
    r11 = v5343;

    // 0x140eb869f: mov rcx, r11
    rcx = v5480;

    // 0x140eb86a6: mov rax, r11
    rax = v5480;

    // 0x140eb86ad: shr rax, cl
    rax = v5495;

    // 0x140eb86be: mov r15, qword ptr [rbp - 8]
    r15 = v2886;

    // 0x140eb86d2: sub r9, rdx
    r9 = t51;

    // 0x140eb8703: mov r10, r13
    r10 = v5343;

    // 0x140eb870d: mov rcx, r10
    rcx = v5616;

    // 0x140eb8714: mov r11, r10
    r11 = v5616;

    // 0x140eb8753: mov r10, r13
    r10 = v5343;

    // 0x140eb875d: mov rcx, r10
    rcx = v5712;

    // 0x140eb8764: mov r11, r10
    r11 = v5712;

    // 0x140eb879c: mov r8, rdi
    r8 = v5803;

    // 0x140eb87a9: mov r10, r13
    r10 = v5343;

    // 0x140eb87b3: mov rcx, r10
    rcx = v5818;

    // 0x140eb87ba: mov r11, r10
    r11 = v5818;

    // 0x140eb87c1: shr r11, cl
    r11 = v5833;

    // 0x140eb87cb: mov rbx, r8
    rbx = v5849;

    // 0x140eb87e3: lea rsi, [rdx + r9]
    rsi = v5421;

    // 0x140eb87e7: mov rcx, r11
    rcx = v5880;

    // 0x140eb87ea: sub rcx, rsi
    rcx = t52;

    // 0x140eb87f7: add r8, rcx
    r8 = t53;

    // 0x140eb87fa: mov r14, qword ptr [rbp - 0x40]
    r14 = v3578;

    // 0x140eb880f: mov rax, r12
    rax = v5301;

    // 0x140eb8812: mov r10, r12
    r10 = v5301;

    // 0x140eb8815: xor r10, rdi
    r10 = v5940;

    // 0x140eb881c: mov rcx, r10
    rcx = v5953;

    // 0x140eb8823: mov r11, r10
    r11 = v5953;

    // 0x140eb8838: sub r11, rdx
    r11 = t54;

    // 0x140eb883b: sub r11, r9
    r11 = v6000;

    // 0x140eb8842: sub r11, r8
    r11 = v6008;

    // 0x140eb884f: add r9, r11
    r9 = t55;

    // 0x140eb885c: mov rbx, r12
    rbx = v5301;

    // 0x140eb885f: xor rbx, rdi
    rbx = v6038;

    // 0x140eb8866: mov rcx, rbx
    rcx = v6049;

    // 0x140eb886d: mov r10, rbx
    r10 = v6049;

    // 0x140eb8874: shr r10, cl
    r10 = v6064;

    // 0x140eb8881: xor r12, r11
    r12 = v6078;

    // 0x140eb8888: mov rcx, r12
    rcx = v6087;

    // 0x140eb888f: mov rdx, r12
    rdx = v6087;

    // 0x140eb8896: shr rdx, cl
    rdx = v6102;

    // 0x140eb88c1: mov r11, rax
    r11 = v5942;

    // 0x140eb88c4: xor r11, r10
    r11 = v6154;

    // 0x140eb88cb: mov rcx, r11
    rcx = v6165;

    // 0x140eb88d2: mov r12, r11
    r12 = v6165;

    // 0x140eb88f3: mov rbx, rcx
    rbx = v6214;

    // 0x140eb8900: mov r11, rax
    r11 = v5942;

    // 0x140eb8903: xor r11, r10
    r11 = v6223;

    // 0x140eb890a: mov rcx, r11
    rcx = v6234;

    // 0x140eb8911: mov r12, r11
    r12 = v6234;

    // 0x140eb891e: mov rdi, rbx
    rdi = v6263;

    // 0x140eb8950: add r8, rsi
    r8 = v5898;

    // 0x140eb8953: add r8, r9
    r8 = v6339;

    // 0x140eb8971: mov r14, qword ptr [rbp - 0x30]
    r14 = v2854;

    // 0x140eb8986: sub r9, r8
    r9 = t56;

    // 0x140eb89a5: mov r15, r13
    r15 = v5343;

    // 0x140eb89b0: mov r11, rcx
    r11 = v6408;

    // 0x140eb89d6: mov r10, r15
    r10 = v6432;

    // 0x140eb8a13: or r12, rax
    r12 = v6591;

    // 0x140eb8a20: mov rdi, r12
    rdi = v6607;

    // 0x140eb8a2a: mov rcx, rdi
    rcx = v6625;

    // 0x140eb8a31: mov rsi, rdi
    rsi = v6625;

    // 0x140eb8a45: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4774;

    // 0x140eb8a49: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4890;

    // 0x140eb8a65: mov rdi, r12
    rdi = v6607;

    // 0x140eb8a6f: mov rcx, rdi
    rcx = v6693;

    // 0x140eb8a76: mov r10, rdi
    r10 = v6693;

    // 0x140eb8a94: mov rdi, r12
    rdi = v6607;

    // 0x140eb8a9e: mov rcx, rdi
    rcx = v6751;

    // 0x140eb8aa5: mov r11, rdi
    r11 = v6751;

    // 0x140eb8ae3: mov rdi, r12
    rdi = v6607;

    // 0x140eb8aed: mov rcx, rdi
    rcx = v6836;

    // 0x140eb8af4: mov r11, rdi
    r11 = v6836;

    // 0x140eb8b05: mov rcx, r14
    rcx = v6374;

    // 0x140eb8b33: mov rcx, r12
    rcx = v6922;

    // 0x140eb8b3a: mov rsi, r12
    rsi = v6922;

    // 0x140eb8b54: mov rax, rsi
    rax = v6969;

    // 0x140eb8b57: sub rax, r8
    rax = t57;

    // 0x140eb8b5a: sub rax, r9
    rax = v6989;

    // 0x140eb8b67: add rcx, rax
    rcx = t58;

    // 0x140eb8b6a: add r8, qword ptr [rbp - 0xd0]
    r8 = t59;

    // 0x140eb8b71: add r8, r9
    r8 = v7015;

    // 0x140eb8b7e: add rax, r8
    rax = t60;

    // 0x140eb8b85: add rax, rcx
    rax = v7033;

    // 0x140eb8b88: mov r15, rax
    r15 = v7045;

    // 0x140eb8b8f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3390;

    // 0x140eb8b93: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3468;

    // 0x140eb8b9a: sub rsi, rdi
    rsi = t61;

    // 0x140eb8b9d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4663;

    // 0x140eb8ba4: or rcx, qword ptr [rbp - 0x18]
    rcx = t62;

    // 0x140eb8ba8: mov rax, rcx
    rax = v7080;

    // 0x140eb8bab: mov r14, rcx
    r14 = v7080;

    // 0x140eb8bb2: imul rax, rsi
    rax = t63;

    // 0x140eb8bb6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3916;

    // 0x140eb8bc0: mov r10, qword ptr [rbp - 0x28]
    r10 = v5278;

    // 0x140eb8bc7: mov rcx, rdi
    rcx = v7068;

    // 0x140eb8bca: add rcx, rax
    rcx = t64;

    // 0x140eb8bcd: sub r10, rcx
    r10 = t65;

    // 0x140eb8bd0: mov r9, rcx
    r9 = v7134;

    // 0x140eb8bd3: mov r12, qword ptr [rbp - 0x50]
    r12 = v5552;

    // 0x140eb8bdb: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5849;

    // 0x140eb8be2: mov r8, r13
    r8 = v7158;

    // 0x140eb8be5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5922;

    // 0x140eb8be9: or r8, rdi
    r8 = v7162;

    // 0x140eb8bec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5343;

    // 0x140eb8bf0: sub rcx, r9
    rcx = t66;

    // 0x140eb8bf3: sub rcx, r10
    rcx = v7173;

    // 0x140eb8c09: sub r8, r9
    r8 = t67;

    // 0x140eb8c0c: sub r8, r10
    r8 = v7199;

    // 0x140eb8c0f: sub r8, rcx
    r8 = v7207;

    // 0x140eb8c1c: add r11, r8
    r11 = t68;

    // 0x140eb8c1f: lea r8, [r9 + r10]
    r8 = v7150;

    // 0x140eb8c23: add r10, rax
    r10 = v7102;

    // 0x140eb8c26: mov rax, rsi
    rax = v7070;

    // 0x140eb8c29: sub rax, r10
    rax = t69;

    // 0x140eb8c2c: add r8, rcx
    r8 = v7233;

    // 0x140eb8c2f: sub rax, rcx
    rax = v7245;

    // 0x140eb8c32: mov r10, qword ptr [rbp - 8]
    r10 = v6376;

    // 0x140eb8c3a: add r8, r11
    r8 = v7253;

    // 0x140eb8c3d: sub rax, r11
    rax = v7261;

    // 0x140eb8c44: add rax, r8
    rax = v7275;

    // 0x140eb8c47: mov rcx, rax
    rcx = v7295;

    // 0x140eb8c4a: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x140eb8c58: mov r15, rax
    r15 = v7305;

    // 0x140eb8c6c: mov r11, rax
    r11 = v7333;

    // 0x140eb8c7d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3403;

    // 0x140eb8c84: imul rax, rcx
    rax = t70;

    // 0x140eb8c88: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3239;

    // 0x140eb8c8f: add rcx, rsi
    rcx = v7356;

    // 0x140eb8c92: mov r8, r14
    r8 = v7089;

    // 0x140eb8c95: imul r8, rcx
    r8 = t71;

    // 0x140eb8c99: mov r9, qword ptr [rbp - 0x90]
    r9 = v3260;

    // 0x140eb8ca0: sub r9, r8
    r9 = t72;

    // 0x140eb8ca7: mov r14, r12
    r14 = v7152;

    // 0x140eb8caa: add rax, rsi
    rax = v7358;

    // 0x140eb8cad: sub rax, r8
    rax = t73;

    // 0x140eb8cb0: sub rax, r9
    rax = v7402;

    // 0x140eb8cb3: sub rcx, r8
    rcx = t74;

    // 0x140eb8cb6: sub rcx, r9
    rcx = v7418;

    // 0x140eb8cb9: add r8, r11
    r8 = v7374;

    // 0x140eb8cbc: add r8, r9
    r8 = v7434;

    // 0x140eb8cc3: mov r9, r13
    r9 = v7158;

    // 0x140eb8cc6: sub rcx, rax
    rcx = v7426;

    // 0x140eb8cc9: add r8, rax
    r8 = v7442;

    // 0x140eb8ccc: mov r12, r10
    r12 = v7269;

    // 0x140eb8ccf: or r12, rdi
    r12 = v7162;

    // 0x140eb8cd2: mov rax, r12
    rax = v7474;

    // 0x140eb8cd9: or rax, rdx
    rax = v6951;

    // 0x140eb8ce7: add r8, rcx
    r8 = v7464;

    // 0x140eb8cfd: or rbx, qword ptr [rbp - 0x138]
    rbx = v2824;

    // 0x140eb8d04: or rbx, rdx
    rbx = v7559;

    // 0x140eb8d11: imul rcx, rbx
    rcx = v7573;

    // 0x140eb8d2c: mov rax, qword ptr [rbp - 0x58]
    rax = v2794;

    // 0x140eb8d30: mov r11, rax
    r11 = v7591;

    // 0x140eb8d33: xor r11, r8
    r11 = v7589;

    // 0x140eb8d3a: mov rcx, r11
    rcx = v7602;

    // 0x140eb8d41: mov r10, r11
    r10 = v7602;

    // 0x140eb8d4b: imul rdx, qword ptr [rbp - 0x130]
    rdx = v3416;

    // 0x140eb8d68: mov r11, rax
    r11 = v7591;

    // 0x140eb8d6b: xor r11, r8
    r11 = v7657;

    // 0x140eb8d72: mov rcx, r11
    rcx = v7668;

    // 0x140eb8d79: mov rsi, r11
    rsi = v7668;

    // 0x140eb8da7: mov rbx, r8
    rbx = v7726;

    // 0x140eb8daa: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3429;

    // 0x140eb8db1: and rbx, rdi
    rbx = t75;

    // 0x140eb8db4: add rbx, rbx
    rbx = t76;

    // 0x140eb8db7: lea r10, [r8 + rdi]
    r10 = t77;

    // 0x140eb8dbb: mov rdx, r10
    rdx = v7753;

    // 0x140eb8dbe: sub r10, rbx
    r10 = t78;

    // 0x140eb8dc1: mov r13, rdi
    r13 = v7736;

    // 0x140eb8dc4: shr r13, 0x21
    r13 = t79;

    // 0x140eb8dc8: mov rbx, r8
    rbx = v7726;

    // 0x140eb8dcf: and r13d, r8d
    r13 = t80;

    // 0x140eb8ddc: mov rcx, rdi
    rcx = v7736;

    // 0x140eb8ddf: and rcx, r8
    rcx = t81;

    // 0x140eb8de2: and rdx, r8
    rdx = t82;

    // 0x140eb8de5: mov rax, rdi
    rax = v7736;

    // 0x140eb8de8: shr rax, 0x22
    rax = t83;

    // 0x140eb8df3: adc ebx, eax
    rbx = t84;

    // 0x140eb8df5: and r10, r8
    r10 = t85;

    // 0x140eb8dfb: sbb ebx, r13d
    rbx = t86;

    // 0x140eb8dfe: shl rbx, 0x22
    rbx = t87;

    // 0x140eb8e02: or rbx, r10
    rbx = t88;

    // 0x140eb8e0f: imul rcx, rbx
    rcx = t89;

    // 0x140eb8e1d: imul r10, rbx
    r10 = t90;

    // 0x140eb8e21: mov rax, qword ptr [rbp - 0x38]
    rax = v4540;

    // 0x140eb8e25: mov r15, r14
    r15 = v7392;

    // 0x140eb8e28: or rax, r14
    rax = v7392;

    // 0x140eb8e2b: or rax, qword ptr [rbp - 0x108]
    rax = v4646;

    // 0x140eb8e32: or rax, qword ptr [rbp - 0x118]
    rax = v4427;

    // 0x140eb8e39: add r10, rdi
    r10 = t91;

    // 0x140eb8e3c: or rax, r12
    rax = v7474;

    // 0x140eb8e3f: or rax, r9
    rax = v7454;

    // 0x140eb8e42: mov r14, qword ptr [rbp - 0x60]
    r14 = v6951;

    // 0x140eb8e46: or rax, r14
    rax = v7939;

    // 0x140eb8e51: add r10, rcx
    r10 = v7882;

    // 0x140eb8e54: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5278;

    // 0x140eb8e58: mov rax, rcx
    rax = v7971;

    // 0x140eb8e5b: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3494;

    // 0x140eb8e62: or rax, rbx
    rax = t92;

    // 0x140eb8e65: lea r13, [rcx + rbx]
    r13 = t93;

    // 0x140eb8e69: mov rdx, r13
    rdx = v7984;

    // 0x140eb8e6c: sub r13, rax
    r13 = t94;

    // 0x140eb8e79: mov rax, rbx
    rax = v7975;

    // 0x140eb8e7c: and rax, rdi
    rax = t95;

    // 0x140eb8e7f: and rdx, rdi
    rdx = t96;

    // 0x140eb8e82: mov r8, rbx
    r8 = v7975;

    // 0x140eb8e85: shr r8, 0x24
    r8 = t97;

    // 0x140eb8e8f: or ebx, r8d
    rbx = t98;

    // 0x140eb8e95: adc ecx, r8d
    rcx = t99;

    // 0x140eb8e98: and r13, rdi
    r13 = t100;

    // 0x140eb8e9e: sbb ecx, ebx
    rcx = t101;

    // 0x140eb8ea0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2673;

    // 0x140eb8eae: shl rcx, 0x24
    rcx = t102;

    // 0x140eb8eb2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3455;

    // 0x140eb8eb9: sub r13, rdx
    r13 = t103;

    // 0x140eb8ebc: add r13, rcx
    r13 = t104;

    // 0x140eb8ebf: mov rbx, r15
    rbx = v7894;

    // 0x140eb8ed0: imul rax, rdx
    rax = t105;

    // 0x140eb8ed4: sub rax, r13
    rax = v8127;

    // 0x140eb8edb: add rax, r13
    rax = v8121;

    // 0x140eb8ede: add rdx, rax
    rdx = v8101;

    // 0x140eb8ee4: mov r15, qword ptr [rbp - 0x90]
    r15 = v7494;

    // 0x140eb8eef: add rax, rdx
    rax = v8151;

    // 0x140eb8ef9: mov r13, r8
    r13 = v8081;

    // 0x140eb8f0a: mov r8, qword ptr [rbp - 0x58]
    r8 = v2794;

    // 0x140eb8f0e: sub rax, r8
    rax = v8196;

    // 0x140eb8f1e: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v8212;

    // 0x140eb8f26: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3662;

    // 0x140eb8f2d: sub r10, r8
    r10 = v8224;

    // 0x140eb8f37: add r10, rdx
    r10 = v8220;

    // 0x140eb8f48: lea rdx, [r10 + r8]
    rdx = v8246;

    // 0x140eb8f53: mov rdi, r9
    rdi = v7454;

    // 0x140eb8f56: add rdx, rax
    rdx = v8260;

    // 0x140eb8f59: add rax, r10
    rax = v8246;

    // 0x140eb8f63: add rax, rdx
    rax = v8276;

    // 0x140eb8f6d: mov rax, qword ptr [rbp - 0x100]
    rax = v5679;

    // 0x140eb8f78: or r12, qword ptr [rbp - 0x160]
    r12 = v2916;

    // 0x140eb8f86: or r12, rax
    r12 = v8339;

    // 0x140eb8f89: or r12, r14
    r12 = v8346;

    // 0x140eb8f96: imul rax, r12
    rax = v8360;

    // 0x140eb8fe9: add rax, qword ptr [rbp - 0xc8]
    rax = t106;

    // 0x140eb8ff0: add rax, rsi
    rax = t107;

    // 0x140eb9005: add rsi, rax
    rsi = v8436;

    // 0x140eb9019: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3507;

    // 0x140eb9020: imul rax, rdx
    rax = t108;

    // 0x140eb9024: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3239;

    // 0x140eb902b: add rdx, rcx
    rdx = v8465;

    // 0x140eb902e: add rax, rcx
    rax = v8467;

    // 0x140eb9031: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7080;

    // 0x140eb9035: mov rsi, rcx
    rsi = v8489;

    // 0x140eb9038: or rsi, rbx
    rsi = v8491;

    // 0x140eb903b: imul rsi, rdx
    rsi = t109;

    // 0x140eb903f: sub rax, rsi
    rax = t110;

    // 0x140eb9046: sub rdx, rsi
    rdx = t111;

    // 0x140eb9049: sub rdx, rax
    rdx = v8516;

    // 0x140eb9050: add rsi, qword ptr [rbp - 0x10]
    rsi = v8500;

    // 0x140eb9054: add rsi, rax
    rsi = v8536;

    // 0x140eb9057: add rsi, rdx
    rsi = v8544;

    // 0x140eb9061: mov rax, qword ptr [rbp - 0x48]
    rax = v3916;

    // 0x140eb9069: mov r8, qword ptr [rbp - 0x158]
    r8 = v3520;

    // 0x140eb9070: mov rdx, r8
    rdx = v8588;

    // 0x140eb9073: and rdx, 0xffffffffffffff00
    rdx = t112;

    // 0x140eb907d: or rax, rdx
    rax = t113;

    // 0x140eb908a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3429;

    // 0x140eb9091: mov rdx, rsi
    rdx = v8610;

    // 0x140eb9094: and rdx, r10
    rdx = t114;

    // 0x140eb9097: add rdx, rdx
    rdx = t115;

    // 0x140eb909a: add r10, rsi
    r10 = t116;

    // 0x140eb909d: mov r11, r10
    r11 = v8629;

    // 0x140eb90a0: sub r10, rdx
    r10 = t117;

    // 0x140eb90ad: and r11, rdx
    r11 = t118;

    // 0x140eb90b0: and r10, rdx
    r10 = t119;

    // 0x140eb90b3: sub r8, rax
    r8 = t120;

    // 0x140eb90b6: mov r15, rcx
    r15 = v8489;

    // 0x140eb90b9: imul r15, r8
    r15 = t121;

    // 0x140eb90bd: add rax, r15
    rax = t122;

    // 0x140eb90c0: mov r12, qword ptr [rbp - 0x20]
    r12 = v5343;

    // 0x140eb90c4: sub r12, rax
    r12 = t123;

    // 0x140eb90c7: mov rdx, r12
    rdx = v8687;

    // 0x140eb90ce: mov rcx, rsi
    rcx = v8610;

    // 0x140eb90d1: shr rcx, 0x24
    rcx = t124;

    // 0x140eb90d5: shr rsi, 0x23
    rsi = t125;

    // 0x140eb90d9: and esi, 0x68d881c
    rsi = t126;

    // 0x140eb90df: mov r9, rsi
    r9 = v8718;

    // 0x140eb90e2: mov rsi, r11
    rsi = v8649;

    // 0x140eb90e5: shr rsi, 3
    rsi = t127;

    // 0x140eb90ee: seta bl
    rbx = t128;

    // 0x140eb90f1: or ebx, r9d
    rbx = t129;

    // 0x140eb90fb: adc ecx, 0
    rcx = t130;

    // 0x140eb90fe: sub ecx, ebx
    rcx = t131;

    // 0x140eb9100: add ecx, 0xb46c40e
    rcx = t132;

    // 0x140eb9106: shl rcx, 0x24
    rcx = t133;

    // 0x140eb910a: or rcx, r10
    rcx = t134;

    // 0x140eb9117: imul r10, rcx
    r10 = t135;

    // 0x140eb911b: sub r10, rax
    r10 = t136;

    // 0x140eb911e: sub r10, rdx
    r10 = v8816;

    // 0x140eb9125: sub rcx, rax
    rcx = t137;

    // 0x140eb912c: add rax, rsi
    rax = v8677;

    // 0x140eb912f: sub r12, rsi
    r12 = v8687;

    // 0x140eb9132: sub rcx, rdx
    rcx = v8836;

    // 0x140eb9135: add rdx, r15
    rdx = v8673;

    // 0x140eb9138: mov rsi, r8
    rsi = v8663;

    // 0x140eb913b: sub rsi, rdx
    rsi = t138;

    // 0x140eb913e: sub rcx, r10
    rcx = v8862;

    // 0x140eb9141: sub rsi, r10
    rsi = v8880;

    // 0x140eb9144: mov r9, qword ptr [rbp - 0x40]
    r9 = v5922;

    // 0x140eb914c: add rax, rcx
    rax = v8846;

    // 0x140eb914f: mov rdx, r12
    rdx = v8854;

    // 0x140eb9152: sub rdx, rcx
    rdx = v8918;

    // 0x140eb9155: sub rsi, rcx
    rsi = v8896;

    // 0x140eb9158: mov r10, qword ptr [rbp - 8]
    r10 = v6376;

    // 0x140eb9160: add rax, rdx
    rax = v8910;

    // 0x140eb9163: sub rsi, rdx
    rsi = v8928;

    // 0x140eb916a: add rsi, rax
    rsi = v8942;

    // 0x140eb9174: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5375;

    // 0x140eb917b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5880;

    // 0x140eb9193: mov rsi, rdi
    rsi = v8274;

    // 0x140eb9196: add rax, rcx
    rax = v8981;

    // 0x140eb91aa: add rcx, rax
    rcx = v9009;

    // 0x140eb91ad: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6969;

    // 0x140eb91d9: add rdx, rax
    rdx = v9069;

    // 0x140eb91ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5346;

    // 0x140eb91f1: imul rax, rcx
    rax = t139;

    // 0x140eb91ff: imul rdx, rcx
    rdx = t140;

    // 0x140eb920d: add rcx, rdx
    rcx = t141;

    // 0x140eb9210: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v9116;

    // 0x140eb9218: sub rdx, rcx
    rdx = t142;

    // 0x140eb9225: add rdi, rdx
    rdi = t143;

    // 0x140eb922d: sub rdx, rdi
    rdx = v9128;

    // 0x140eb923a: add r8, rdx
    r8 = t144;

    // 0x140eb9241: sub rdx, r8
    rdx = v9150;

    // 0x140eb924e: add rsi, rdx
    rsi = t145;

    // 0x140eb9255: sub rdx, rsi
    rdx = v9172;

    // 0x140eb9262: add r9, rdx
    r9 = t146;

    // 0x140eb9269: sub rdx, r9
    rdx = v9194;

    // 0x140eb9276: add r10, rdx
    r10 = t147;

    // 0x140eb927d: add rax, qword ptr [rbp - 0xa8]
    rax = t148;

    // 0x140eb9284: add rax, rcx
    rax = t149;

    // 0x140eb9287: add rax, rdi
    rax = v9246;

    // 0x140eb928a: add rax, r8
    rax = v9254;

    // 0x140eb928d: add rax, rsi
    rax = v9262;

    // 0x140eb9290: add rax, r9
    rax = v9270;

    // 0x140eb9293: add rax, r10
    rax = v9278;

    // 0x140eb9296: add rax, qword ptr [rbp - 0x30]
    rax = t150;

    // 0x140eb92a4: add rcx, rax
    rcx = t151;

    // 0x140eb92a7: mov r12, r13
    r12 = v8192;

    // 0x140eb92b1: pop rbp
    rbp = v2057;

    // 0x1409e485a: mov rbp, rsp
    rbp = v9327;

    // 0x1409e485d: sub rsp, 0x490
    rsp = 0x7fff001fe9a0;

    // 0x1409e4864: mov rax, qword ptr [r12]
    rax = v7053;

    // 0x1409e486f: mov rax, qword ptr [r12 + 0x30]
    rax = v7516;

    // 0x1409e487b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1409e488a: mov rax, qword ptr [r12 + 0x150]
    rax = v8444;

    // 0x1409e48a3: mov rsi, r10
    rsi = v9375;

    // 0x1409e48bb: mov r9, rdx
    r9 = v9414;

    // 0x1409e48c5: mov rdi, rax
    rdi = v9418;

    // 0x1409e48d4: mov rdx, r10
    rdx = v9375;

    // 0x1409e48e7: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9081;

    // 0x1409e492d: mov rsi, r13
    rsi = v9563;

    // 0x1409e4937: mov rdi, qword ptr [r12 + 0x48]
    rdi = v7631;

    // 0x1409e4943: mov r9, qword ptr [r12 + 0x88]
    r9 = v7963;

    // 0x1409e4952: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1409e4961: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v8173;

    // 0x1409e4970: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v8304;

    // 0x1409e497f: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1409e498e: mov rdi, qword ptr [r12 + 0x108]
    rdi = v8376;

    // 0x1409e49ac: mov rdi, qword ptr [r12 + 0x158]
    rdi = v8552;

    // 0x1409e49bb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8962;

    // 0x1409e49d1: mov r10, qword ptr [r12 + 8]
    r10 = v7303;

    // 0x1409e49da: mov rdi, r8
    rdi = v9722;

    // 0x1409e49f1: imul r9, rcx
    r9 = t152;

    // 0x1409e49fc: add r10, r9
    r10 = t153;

    // 0x1409e4a06: mov rdx, r8
    rdx = v9722;

    // 0x1409e4a21: mov r10, r8
    r10 = v9722;

    // 0x1409e4a24: xor r8, rdi
    r8 = v9810;

    // 0x1409e4a2b: mov rcx, r8
    rcx = v9821;

    // 0x1409e4a32: mov r9, r8
    r9 = v9821;

    // 0x1409e4a3c: or rdx, rsi
    rdx = v9735;

    // 0x1409e4a46: mov r8, r9
    r8 = v9864;

    // 0x1409e4a53: mov rdi, r10
    rdi = v9812;

    // 0x1409e4a56: mov r14, r10
    r14 = v9812;

    // 0x1409e4a59: xor rdi, rsi
    rdi = v9870;

    // 0x1409e4a60: mov rcx, rdi
    rcx = v9883;

    // 0x1409e4a67: mov r9, rdi
    r9 = v9883;

    // 0x1409e4a7b: mov r10, r8
    r10 = v9868;

    // 0x1409e4a95: mov rdi, r14
    rdi = v9874;

    // 0x1409e4a98: mov r15, r14
    r15 = v9874;

    // 0x1409e4aa2: xor rdi, rsi
    rdi = v9941;

    // 0x1409e4aa9: mov rcx, rdi
    rcx = v9965;

    // 0x1409e4ab0: mov r9, rdi
    r9 = v9965;

    // 0x1409e4ab7: shr r9, cl
    r9 = v9980;

    // 0x1409e4ac4: mov r14, r10
    r14 = v9930;

    // 0x1409e4ae7: or rcx, r8
    rcx = v9934;

    // 0x1409e4af8: mov r9, r15
    r9 = v9945;

    // 0x1409e4afb: xor r9, r8
    r9 = v10060;

    // 0x1409e4b02: mov rcx, r9
    rcx = v10071;

    // 0x1409e4b09: mov r10, r9
    r10 = v10071;

    // 0x1409e4b3b: imul rsi, rcx
    rsi = v10036;

    // 0x1409e4b3f: mov rcx, r13
    rcx = v9563;

    // 0x1409e4b60: mov r14, rbx
    r14 = v9491;

    // 0x1409e4b85: mov rcx, r13
    rcx = v9563;

    // 0x1409e4ba5: imul rdx, rax
    rdx = v10250;

    // 0x1409e4ba9: mov rdi, rax
    rdi = v10276;

    // 0x1409e4bcd: mov rcx, r13
    rcx = v9563;

    // 0x1409e4be0: imul rdx, rdi
    rdx = v10328;

    // 0x1409e4c05: mov rcx, r13
    rcx = v9563;

    // 0x1409e4c18: imul rdx, rdi
    rdx = v10384;

    // 0x1409e4c3a: mov rcx, r13
    rcx = v9563;

    // 0x1409e4c4d: imul rdx, rdi
    rdx = v10429;

    // 0x1409e4c65: mov rcx, r13
    rcx = v9563;

    // 0x1409e4c78: imul rdx, rdi
    rdx = v10481;

    // 0x1409e4ca0: mov rcx, qword ptr [rbp - 0x230]
    rcx = v9375;

    // 0x1409e4cce: mov rdx, rcx
    rdx = v10579;

    // 0x1409e4d04: sub rdx, rsi
    rdx = v10587;

    // 0x1409e4d07: mov r12, r13
    r12 = v9563;

    // 0x1409e4d0a: add rsi, r13
    rsi = v9563;

    // 0x1409e4d1c: mov rax, r13
    rax = v9563;

    // 0x1409e4d1f: mov r11, qword ptr [rbp - 0x140]
    r11 = v9631;

    // 0x1409e4d29: imul rax, rdi
    rax = v10693;

    // 0x1409e4d47: mov rcx, r11
    rcx = v10691;

    // 0x1409e4d65: mov r8, rcx
    r8 = v10740;

    // 0x1409e4d7e: mov rsi, r11
    rsi = v10691;

    // 0x1409e4dbb: mov rax, r13
    rax = v9563;

    // 0x1409e4dc1: imul rax, rdi
    rax = v10906;

    // 0x1409e4e28: mov r14, qword ptr [rbp - 0x60]
    r14 = v10350;

    // 0x1409e4e35: mov r13, r14
    r13 = v11070;

    // 0x1409e4e45: imul r12, rdi
    r12 = v11108;

    // 0x1409e4e8e: mov r11, rax
    r11 = v11215;

    // 0x1409e4ea1: mov r10, rsi
    r10 = v11237;

    // 0x1409e4fc9: mov r9, rax
    r9 = v11318;

    // 0x1409e4fd3: mov rax, qword ptr [rbp - 0x88]
    rax = v11215;

    // 0x1409e50e0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10350;

    // 0x1409e50f0: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10406;

    // 0x1409e51cc: mov r9, qword ptr [rbp - 0x30]
    r9 = v10441;

    // 0x1409e51df: mov rax, qword ptr [rbp - 0xb0]
    rax = v12154;

    // 0x1409e51e6: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12176;

    // 0x1409e5218: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9631;

    // 0x1409e5231: mov rcx, qword ptr [rbp - 0x178]
    rcx = v10740;

    // 0x1409e523a: mov rdx, rcx
    rdx = v12615;

    // 0x1409e526b: mov r10, rsi
    r10 = v12686;

    // 0x1409e5275: mov rax, rdi
    rax = v12583;

    // 0x1409e52c8: mov rcx, r8
    rcx = v12465;

    // 0x1409e52e4: imul rax, qword ptr [rbp - 0x118]
    rax = v12883;

    // 0x1409e5352: mov r13, rcx
    r13 = v12844;

    // 0x1409e5362: mov r14, rax
    r14 = v13044;

    // 0x1409e53b2: mov r15, rax
    r15 = v13075;

    // 0x1409e5453: mov rax, qword ptr [rbp - 0x30]
    rax = v12844;

    // 0x1409e547a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13152;

    // 0x1409e54a4: mov r10, qword ptr [rbp - 0x140]
    r10 = v9631;

    // 0x1409e54ff: mov rsi, rax
    rsi = v13668;

    // 0x1409e5527: mov rax, qword ptr [rbp - 0x98]
    rax = v13418;

    // 0x1409e553f: mov rax, qword ptr [rbp - 0x30]
    rax = v12844;

    // 0x1409e5635: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12844;

    // 0x1409e5732: mov rax, qword ptr [rbp - 0xf8]
    rax = v14174;

    // 0x1409e5739: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v14152;

    // 0x1409e5761: mov rax, qword ptr [rbp - 0x140]
    rax = v9631;

    // 0x1409e5778: mov rdx, rax
    rdx = v14597;

    // 0x1409e577b: mov rax, qword ptr [rbp - 0x178]
    rax = v10740;

    // 0x1409e5796: mov rax, qword ptr [rbp - 0x180]
    rax = v10823;

    // 0x1409e57ab: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10493;

    // 0x1409e57d0: mov rax, rsi
    rax = v14669;

    // 0x1409e57d5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10294;

    // 0x1409e57df: mov r14, rax
    r14 = v14707;

    // 0x1409e57f0: imul rcx, qword ptr [rbp - 0x118]
    rcx = v14750;

    // 0x1409e5801: mov r13, rdi
    r13 = v14711;

    // 0x1409e58ff: mov r11, r14
    r11 = v14736;

    // 0x1409e590c: mov rdx, rcx
    rdx = v15197;

    // 0x1409e5920: mov r14, r8
    r14 = v15219;

    // 0x1409e5a53: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14736;

    // 0x1409e5a63: mov rax, qword ptr [rbp - 0x38]
    rax = v10294;

    // 0x1409e5b1c: mov rax, qword ptr [rbp - 0xa0]
    rax = v15724;

    // 0x1409e5b23: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v15702;

    // 0x1409e5b47: mov rax, qword ptr [rbp - 0x140]
    rax = v9631;

    // 0x1409e5b5e: mov rax, qword ptr [rbp - 0x178]
    rax = v10740;

    // 0x1409e5b79: mov rax, qword ptr [rbp - 0x180]
    rax = v10823;

    // 0x1409e5b84: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10655;

    // 0x1409e5b8b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10674;

    // 0x1409e5b99: mov rcx, rdx
    rcx = v16088;

    // 0x1409e5bb6: mov rsi, rcx
    rsi = v16156;

    // 0x1409e5bd7: mov rax, qword ptr [rbp - 0xc0]
    rax = v9644;

    // 0x1409e5bde: shr rax, 2
    rax = t154;

    // 0x1409e5be2: mov eax, eax
    rax = t155;

    // 0x1409e5be4: imul r8, rax
    r8 = t156;

    // 0x1409e5bef: lea r11d, [rdi + r8]
    r11 = t157;

    // 0x1409e5bf3: mov r9, rdi
    r9 = v16124;

    // 0x1409e5bf6: mov eax, r11d
    rax = t157;

    // 0x1409e5bf9: sub r11d, ecx
    r11 = t157;

    // 0x1409e5c04: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v10579;

    // 0x1409e5c0b: sub rcx, rsi
    rcx = v16237;

    // 0x1409e5c0e: add rsi, rdx
    rsi = v16146;

    // 0x1409e5c27: mov edx, r8d
    rdx = t158;

    // 0x1409e5c2f: and edx, ecx
    rdx = t159;

    // 0x1409e5c31: and eax, ecx
    rax = t160;

    // 0x1409e5c33: mov ecx, r11d
    rcx = t157;

    // 0x1409e5c36: and ecx, 0x182
    rcx = t161;

    // 0x1409e5c3c: add ecx, ecx
    rcx = t162;

    // 0x1409e5c3e: neg ecx
    rcx = t163;

    // 0x1409e5c40: lea esi, [r11 + rcx]
    rsi = t164;

    // 0x1409e5c44: add esi, 0x382
    rsi = t165;

    // 0x1409e5c4a: lea edi, [r11 + 0x382]
    rdi = t166;

    // 0x1409e5c56: and r11d, ecx
    r11 = t167;

    // 0x1409e5c59: and edi, ecx
    rdi = t168;

    // 0x1409e5c5b: and esi, ecx
    rsi = t169;

    // 0x1409e5c6d: mov r10, rcx
    r10 = v16386;

    // 0x1409e5c77: mov rcx, r8
    rcx = v16197;

    // 0x1409e5c7e: shr r8d, 0xa
    r8 = t170;

    // 0x1409e5c82: mov r15d, r8d
    r15 = t170;

    // 0x1409e5c8c: and r15d, r13d
    r15 = t171;

    // 0x1409e5c9a: mov ebx, ecx
    rbx = t172;

    // 0x1409e5c9c: shr ebx, 9
    rbx = t173;

    // 0x1409e5cb9: lea eax, [r10 + r8]
    rax = t170;

    // 0x1409e5cbd: add eax, ecx
    rax = t170;

    // 0x1409e5cbf: mov edx, eax
    rdx = t170;

    // 0x1409e5cc1: and edx, r13d
    rdx = t174;

    // 0x1409e5cc4: sub eax, r9d
    rax = t170;

    // 0x1409e5cc7: sub eax, ebx
    rax = t170;

    // 0x1409e5cc9: mov r12d, eax
    r12 = t170;

    // 0x1409e5ccc: and r12d, r13d
    r12 = t175;

    // 0x1409e5cd3: mov r8d, eax
    r8 = t170;

    // 0x1409e5cd6: adc r8w, 0
    r8 = t176;

    // 0x1409e5cdb: shr r11d, 9
    r11 = t177;

    // 0x1409e5cdf: lea r14d, [r11 + rax*2]
    r14 = t178;

    // 0x1409e5ce3: and r14d, 0x1cf
    r14 = t179;

    // 0x1409e5cf0: seta r10b
    r10 = t180;

    // 0x1409e5cf8: add r8d, 0x2e7
    r8 = t181;

    // 0x1409e5cff: mov eax, r8d
    rax = t181;

    // 0x1409e5d02: sub r8d, r10d
    r8 = t182;

    // 0x1409e5d05: sub r8d, r14d
    r8 = t183;

    // 0x1409e5d08: mov edi, r8d
    rdi = t183;

    // 0x1409e5d0b: shl r8d, 0xa
    r8 = t184;

    // 0x1409e5d0f: or r8d, esi
    r8 = t185;

    // 0x1409e5d18: and eax, r10d
    rax = t186;

    // 0x1409e5d21: and edi, r10d
    rdi = t187;

    // 0x1409e5d27: mov r13, qword ptr [rbp - 0x18]
    r13 = v16221;

    // 0x1409e5d31: mov rdi, rsi
    rdi = v16711;

    // 0x1409e5d3b: mov rax, qword ptr [rbp - 0x40]
    rax = v16197;

    // 0x1409e5d3f: mov esi, eax
    rsi = t188;

    // 0x1409e5d41: shr esi, 0x14
    rsi = t189;

    // 0x1409e5d44: mov r11d, esi
    r11 = t189;

    // 0x1409e5d4e: and r11d, r10d
    r11 = t190;

    // 0x1409e5d63: mov r10d, eax
    r10 = t191;

    // 0x1409e5d66: shr r10d, 0x13
    r10 = t192;

    // 0x1409e5d87: mov r10, rcx
    r10 = v16502;

    // 0x1409e5d91: mov rcx, qword ptr [rbp - 0x138]
    rcx = v16386;

    // 0x1409e5db1: add esi, edi
    rsi = t189;

    // 0x1409e5db3: add esi, r13d
    rsi = t189;

    // 0x1409e5db6: mov eax, esi
    rax = t189;

    // 0x1409e5dbd: and eax, edi
    rax = t193;

    // 0x1409e5dc5: sub esi, r11d
    rsi = t189;

    // 0x1409e5df8: sub esi, ecx
    rsi = t189;

    // 0x1409e5dfa: mov eax, esi
    rax = t189;

    // 0x1409e5dfc: and eax, edi
    rax = t194;

    // 0x1409e5e04: mov eax, dword ptr [rbp - 0xc0]
    rax = t186;

    // 0x1409e5e0e: mov r9d, esi
    r9 = t189;

    // 0x1409e5e11: adc r9w, 0
    r9 = t195;

    // 0x1409e5e16: shr r12d, 9
    r12 = t196;

    // 0x1409e5e1a: lea r12d, [r12 + rsi*2]
    r12 = t197;

    // 0x1409e5e1e: and r12d, 0x1ef
    r12 = t198;

    // 0x1409e5e25: mov edx, dword ptr [rbp - 0x70]
    rdx = t199;

    // 0x1409e5e28: add r14d, edx
    r14 = t200;

    // 0x1409e5e2b: neg r14d
    r14 = t201;

    // 0x1409e5e38: sete r10b
    r10 = t202;

    // 0x1409e5e3c: mov esi, r10d
    rsi = t203;

    // 0x1409e5e3f: and esi, edx
    rsi = t204;

    // 0x1409e5e47: seta dil
    rdi = t205;

    // 0x1409e5e4b: or esi, edi
    rsi = t206;

    // 0x1409e5e4d: add r9d, 0x2f7
    r9 = t207;

    // 0x1409e5e54: mov edx, r9d
    rdx = t207;

    // 0x1409e5e57: sub r9d, r12d
    r9 = t208;

    // 0x1409e5e5a: sub r9d, esi
    r9 = t209;

    // 0x1409e5e5d: mov r14d, r9d
    r14 = t209;

    // 0x1409e5e60: shl r9d, 0x14
    r9 = t210;

    // 0x1409e5e69: and r8d, ebx
    r8 = t211;

    // 0x1409e5e6c: or r8d, r9d
    r8 = t212;

    // 0x1409e5e74: and edx, eax
    rdx = t213;

    // 0x1409e5e7c: and r14d, eax
    r14 = t214;

    // 0x1409e5e7f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16221;

    // 0x1409e5e8f: mov r9, qword ptr [rbp - 0x40]
    r9 = v16197;

    // 0x1409e5e93: mov eax, r9d
    rax = t215;

    // 0x1409e5e96: shr eax, 0x1e
    rax = t216;

    // 0x1409e5ea8: mov ebx, r9d
    rbx = t217;

    // 0x1409e5eab: shr ebx, 0x1d
    rbx = t218;

    // 0x1409e5eba: mov edx, dword ptr [rbp - 0x1a8]
    rdx = t193;

    // 0x1409e5ec4: seta bl
    rbx = t219;

    // 0x1409e5eef: mov eax, dword ptr [rbp - 0x1f0]
    rax = t194;

    // 0x1409e5ef8: seta bl
    rbx = t219;

    // 0x1409e5f1b: and r10b, byte ptr [rbp - 0x70]
    r10 = t220;

    // 0x1409e5f1f: or dil, r10b
    rdi = t221;

    // 0x1409e5f22: add esi, r12d
    rsi = t222;

    // 0x1409e5f27: mov edx, eax
    rdx = t194;

    // 0x1409e5f29: mov r10d, eax
    r10 = t194;

    // 0x1409e5f2c: shr edx, 9
    rdx = t223;

    // 0x1409e5f2f: neg esi
    rsi = t224;

    // 0x1409e5f37: sete al
    rax = t225;

    // 0x1409e5f3a: and al, dil
    rax = t226;

    // 0x1409e5f3d: mov esi, dword ptr [rbp - 0xe0]
    rsi = t213;

    // 0x1409e5f47: seta bl
    rbx = t227;

    // 0x1409e5f4a: or bl, al
    rbx = t228;

    // 0x1409e5f4c: add dl, r9b
    rdx = t229;

    // 0x1409e5f4f: add dl, cl
    rdx = t229;

    // 0x1409e5f51: add dl, bl
    rdx = t230;

    // 0x1409e5f57: mov rax, qword ptr [rbp - 0x80]
    rax = v17268;

    // 0x1409e5f5b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v17244;

    // 0x1409e5f62: lea eax, [rcx + rax]
    rax = t216;

    // 0x1409e5f65: adc al, r15b
    rax = t231;

    // 0x1409e5f68: sub al, dl
    rax = t232;

    // 0x1409e5f6a: movzx eax, al
    rax = t233;

    // 0x1409e5f6d: shl eax, 0x1e
    rax = t234;

    // 0x1409e5f75: and r8d, ecx
    r8 = t235;

    // 0x1409e5f78: or r8d, eax
    r8 = t236;

    // 0x1409e5f7b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16221;

    // 0x1409e5fa0: add rsi, rcx
    rsi = v17631;

    // 0x1409e5fd6: sub eax, r8d
    rax = t237;

    // 0x1409e5fd9: mov r11, qword ptr [rbp - 0x280]
    r11 = v10223;

    // 0x1409e5fe4: add eax, r8d
    rax = t236;

    // 0x1409e6005: mov r8, qword ptr [rbp - 0x230]
    r8 = v9375;

    // 0x1409e6026: imul rcx, qword ptr [rbp - 0x2a8]
    rcx = v17806;

    // 0x1409e602e: mov r9, qword ptr [rbp - 0x140]
    r9 = v9631;

    // 0x1409e604a: mov r15, qword ptr [rbp - 0x178]
    r15 = v10740;

    // 0x1409e606c: mov rbx, qword ptr [rbp - 0x180]
    rbx = v10823;

    // 0x1409e6086: mov rdx, rax
    rdx = v17798;

    // 0x1409e60b9: mov rsi, qword ptr [rbp - 0x288]
    rsi = v9561;

    // 0x1409e60c4: sub rax, rdx
    rax = v17979;

    // 0x1409e60c7: add r13, rdx
    r13 = v17995;

    // 0x1409e60ce: add r13, rax
    r13 = v18017;

    // 0x1409e60e2: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v9491;

    // 0x1409e6121: add rcx, rdx
    rcx = v18096;

    // 0x1409e6167: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10294;

    // 0x1409e616b: mov r8, qword ptr [rbp - 0x30]
    r8 = v12844;

    // 0x1409e6173: mov r15, qword ptr [rbp - 0x18]
    r15 = v16221;

    // 0x1409e6181: mov r11, qword ptr [rbp - 0x28]
    r11 = v14736;

    // 0x1409e618b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10350;

    // 0x1409e619d: mov r12, rdi
    r12 = v18267;

    // 0x1409e61bc: mov r13, r8
    r13 = v18233;

    // 0x1409e61e9: mov r10, qword ptr [rbp - 0x168]
    r10 = v10406;

    // 0x1409e6205: mov r14, qword ptr [rbp - 0x40]
    r14 = v16197;

    // 0x1409e6209: add eax, r14d
    rax = t238;

    // 0x1409e620c: sub eax, edi
    rax = t238;

    // 0x1409e6227: sub eax, ecx
    rax = t238;

    // 0x1409e6232: mov rsi, r11
    rsi = v18249;

    // 0x1409e6245: sub eax, edx
    rax = t238;

    // 0x1409e6253: mov r11, r14
    r11 = v18465;

    // 0x1409e6258: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v12825;

    // 0x1409e625f: lea r8d, [rax + rdx]
    r8 = t239;

    // 0x1409e6263: sub r8d, ecx
    r8 = t239;

    // 0x1409e6269: sub eax, ecx
    rax = t238;

    // 0x1409e626b: mov ecx, eax
    rcx = t238;

    // 0x1409e6271: and eax, edx
    rax = t240;

    // 0x1409e6273: add eax, eax
    rax = t241;

    // 0x1409e6279: sub r8d, eax
    r8 = t242;

    // 0x1409e62e8: mov rbx, r13
    rbx = v18729;

    // 0x1409e630e: mov rax, qword ptr [rbp - 0x38]
    rax = v10294;

    // 0x1409e631c: shr r11, 0x1c
    r11 = t243;

    // 0x1409e6332: mov r14, rbx
    r14 = v18874;

    // 0x1409e637c: and r9b, r11b
    r9 = t244;

    // 0x1409e637f: sub r11b, r8b
    r11 = v18959;

    // 0x1409e6382: add r11b, r12b
    r11 = t245;

    // 0x1409e6385: sub r11b, sil
    r11 = t245;

    // 0x1409e6388: sub r11b, dl
    r11 = t245;

    // 0x1409e638b: sub r11b, al
    r11 = t245;

    // 0x1409e638e: add r9b, r9b
    r9 = t246;

    // 0x1409e6391: mov r12d, r11d
    r12 = t247;

    // 0x1409e6394: sub r11b, r9b
    r11 = t248;

    // 0x1409e6397: mov rax, qword ptr [rbp - 0x168]
    rax = v10406;

    // 0x1409e63a1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14736;

    // 0x1409e63ae: mov rax, qword ptr [rbp - 0x218]
    rax = v18713;

    // 0x1409e63cb: imul rax, qword ptr [rbp - 0x118]
    rax = v19221;

    // 0x1409e63e5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v18333;

    // 0x1409e63fb: mov rdx, qword ptr [rbp - 0x128]
    rdx = v18372;

    // 0x1409e6411: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v18484;

    // 0x1409e6427: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v18543;

    // 0x1409e643d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v18598;

    // 0x1409e6453: mov rdx, qword ptr [rbp - 0x70]
    rdx = v18656;

    // 0x1409e6457: and edx, eax
    rdx = t249;

    // 0x1409e645d: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v18694;

    // 0x1409e6464: and edx, eax
    rdx = t250;

    // 0x1409e64f4: and r12b, 7
    r12 = t251;

    // 0x1409e651a: mov edx, r11d
    rdx = t252;

    // 0x1409e651d: and dl, 7
    rdx = t253;

    // 0x1409e6526: mov dl, 4
    rdx = t254;

    // 0x1409e6528: sub dl, r11b
    rdx = t255;

    // 0x1409e652b: and dl, 7
    rdx = t256;

    // 0x1409e6531: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16221;

    // 0x1409e6538: mov r15, qword ptr [rbp - 0x28]
    r15 = v19192;

    // 0x1409e6543: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12844;

    // 0x1409e654d: mov r11, rdx
    r11 = v19744;

    // 0x1409e6554: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10294;

    // 0x1409e655b: mov r12, qword ptr [rbp - 0x60]
    r12 = v10350;

    // 0x1409e6563: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v15702;

    // 0x1409e658b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16197;

    // 0x1409e658f: shr edx, 0x1f
    rdx = t257;

    // 0x1409e6652: mov r8, qword ptr [rbp - 0x18]
    r8 = v19716;

    // 0x1409e66c2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v19989;

    // 0x1409e66f8: mov r14, qword ptr [rbp - 0x40]
    r14 = v19852;

    // 0x1409e66fc: add r14b, byte ptr [rbp - 4]
    r14 = t258;

    // 0x1409e6700: add r14b, cl
    r14 = t258;

    // 0x1409e6708: sub r14b, r13b
    r14 = t258;

    // 0x1409e670b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19830;

    // 0x1409e6711: add r14b, cl
    r14 = t258;

    // 0x1409e6729: mov r9, rsi
    r9 = v20309;

    // 0x1409e6755: mov r10, qword ptr [rbp - 0x60]
    r10 = v20385;

    // 0x1409e6762: add r14b, cl
    r14 = t258;

    // 0x1409e6765: sub r14b, r15b
    r14 = t258;

    // 0x1409e6768: add r14b, r9b
    r14 = t258;

    // 0x1409e676b: sub r14b, r11b
    r14 = t258;

    // 0x1409e677a: sub r14b, r12b
    r14 = t258;

    // 0x1409e6780: sub r14b, al
    r14 = t258;

    // 0x1409e6783: add r14b, r13b
    r14 = t258;

    // 0x1409e6786: sub r14b, dil
    r14 = t258;

    // 0x1409e6789: mov r11, qword ptr [rbp - 0x18]
    r11 = v20225;

    // 0x1409e678d: sub r14b, r11b
    r14 = t258;

    // 0x1409e6797: add r14b, r15b
    r14 = t258;

    // 0x1409e679a: sub r14b, r8b
    r14 = t258;

    // 0x1409e679d: sub r14b, r10b
    r14 = t258;

    // 0x1409e67a0: mov r12, r10
    r12 = v20570;

    // 0x1409e67a9: mov r10b, byte ptr [rbp - 0xc4]
    r10 = t259;

    // 0x1409e67b3: adc r14b, 0
    r14 = t260;

    // 0x1409e67dc: sub r14b, al
    r14 = t260;

    // 0x1409e67e8: mov r9, qword ptr [rbp - 0x2d0]
    r9 = v19166;

    // 0x1409e67ef: lea esi, [r9 - 1]
    rsi = t261;

    // 0x1409e67f3: and sil, 7
    rsi = t262;

    // 0x1409e67fa: mov al, byte ptr [rbp - 0xc8]
    rax = t263;

    // 0x1409e6803: sbb r14b, cl
    r14 = t264;

    // 0x1409e6806: sub r14b, dl
    r14 = t264;

    // 0x1409e680c: mov edx, eax
    rdx = t265;

    // 0x1409e680e: mov ecx, r14d
    rcx = t266;

    // 0x1409e6811: adc cl, 0
    rcx = t267;

    // 0x1409e6814: mov dil, byte ptr [rbp - 5]
    rdi = t268;

    // 0x1409e681c: setb al
    rax = t269;

    // 0x1409e681f: shr dl, 2
    rdx = t270;

    // 0x1409e6822: add r14b, r14b
    r14 = t271;

    // 0x1409e6825: or r14b, dl
    r14 = t272;

    // 0x1409e6828: mov edx, r9d
    rdx = t273;

    // 0x1409e682b: not dl
    rdx = t274;

    // 0x1409e682d: and dl, 7
    rdx = t275;

    // 0x1409e6830: and r14b, 3
    r14 = t276;

    // 0x1409e6837: sbb al, 0
    rax = t277;

    // 0x1409e6839: add al, cl
    rax = t278;

    // 0x1409e683b: sub al, r14b
    rax = t279;

    // 0x1409e683e: lea ecx, [rax + 1]
    rcx = t280;

    // 0x1409e6841: mov edx, ecx
    rdx = t280;

    // 0x1409e6843: and dl, 7
    rdx = t281;

    // 0x1409e6846: or cl, 3
    rcx = t282;

    // 0x1409e6849: add al, 4
    rax = t283;

    // 0x1409e684b: mov esi, eax
    rsi = t284;

    // 0x1409e684d: sub sil, cl
    rsi = t285;

    // 0x1409e6850: mov ebx, esi
    rbx = t286;

    // 0x1409e6852: and bl, 7
    rbx = t287;

    // 0x1409e6855: shl sil, 3
    rsi = t288;

    // 0x1409e6859: or sil, dil
    rsi = t289;

    // 0x1409e685c: mov r8d, esi
    r8 = t290;

    // 0x1409e685f: mov rsi, r9
    rsi = v20865;

    // 0x1409e6862: xor sil, 3
    rsi = t291;

    // 0x1409e6866: and sil, 7
    rsi = t292;

    // 0x1409e686d: seta sil
    rsi = t293;

    // 0x1409e6871: add al, sil
    rax = t294;

    // 0x1409e6874: and al, 7
    rax = t295;

    // 0x1409e6878: seta bl
    rbx = t296;

    // 0x1409e687b: add cl, sil
    rcx = t297;

    // 0x1409e687e: neg cl
    rcx = t298;

    // 0x1409e6883: sete cl
    rcx = t299;

    // 0x1409e6886: and cl, sil
    rcx = t300;

    // 0x1409e6889: or cl, bl
    rcx = t301;

    // 0x1409e688d: sbb cl, 0
    rcx = t302;

    // 0x1409e6895: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v18694;

    // 0x1409e689c: mov edx, esi
    rdx = t242;

    // 0x1409e689e: and edx, eax
    rdx = t303;

    // 0x1409e68a0: add edx, edx
    rdx = t304;

    // 0x1409e68a7: add eax, esi
    rax = t305;

    // 0x1409e68a9: mov edi, eax
    rdi = t305;

    // 0x1409e68ab: sub eax, edx
    rax = t306;

    // 0x1409e68ad: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v14937;

    // 0x1409e68ba: neg cl
    rcx = t307;

    // 0x1409e68bc: shl cl, 6
    rcx = t308;

    // 0x1409e68bf: and r8b, 0x3f
    r8 = t309;

    // 0x1409e68c3: or r8b, cl
    r8 = t310;

    // 0x1409e68cf: and edi, ecx
    rdi = t311;

    // 0x1409e68d7: and eax, ecx
    rax = t312;

    // 0x1409e68df: mov rcx, qword ptr [rbp - 0x130]
    rcx = v14876;

    // 0x1409e68ec: mov rdx, qword ptr [rbp - 0x138]
    rdx = v16386;

    // 0x1409e68f7: mov r13, rcx
    r13 = v21309;

    // 0x1409e6901: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v11237;

    // 0x1409e6908: mov r14, qword ptr [rbp - 0x2d8]
    r14 = v13044;

    // 0x1409e691c: mov rcx, qword ptr [rbp - 0x298]
    rcx = v14912;

    // 0x1409e6927: mov r9, rsi
    r9 = v21235;

    // 0x1409e694d: mov rcx, qword ptr [rbp - 0x290]
    rcx = v16420;

    // 0x1409e6954: add ecx, r11d
    rcx = t170;

    // 0x1409e6957: add ecx, eax
    rcx = t170;

    // 0x1409e6964: mov rcx, qword ptr [rbp - 0x120]
    rcx = v19260;

    // 0x1409e6978: mov rdx, rcx
    rdx = v21448;

    // 0x1409e6988: mov rcx, qword ptr [rbp - 0x128]
    rcx = v19292;

    // 0x1409e69de: mov rbx, r8
    rbx = v21606;

    // 0x1409e69e4: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v19324;

    // 0x1409e6a28: mov r8, rbx
    r8 = v21608;

    // 0x1409e6a38: mov rbx, rcx
    rbx = v21717;

    // 0x1409e6a5e: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v19356;

    // 0x1409e6a8b: mov r10, r11
    r10 = v21412;

    // 0x1409e6aaa: mov rax, qword ptr [rbp - 0x30]
    rax = v21653;

    // 0x1409e6ab1: mov r13, rbx
    r13 = v21724;

    // 0x1409e6ae3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19388;

    // 0x1409e6aee: seta dl
    rdx = t313;

    // 0x1409e6b06: mov rdi, r11
    rdi = v21412;

    // 0x1409e6b1e: mov rcx, r9
    rcx = v21782;

    // 0x1409e6b24: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v21458;

    // 0x1409e6b2e: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v21477;

    // 0x1409e6b66: mov rax, qword ptr [rbp - 0x18]
    rax = v21916;

    // 0x1409e6b6a: mov r9, qword ptr [rbp - 0x168]
    r9 = v21818;

    // 0x1409e6ba7: mov edx, dword ptr [rbp - 0x48]
    rdx = t314;

    // 0x1409e6bb1: seta cl
    rcx = t315;

    // 0x1409e6bbc: mov edx, dword ptr [rbp - 0x44]
    rdx = t316;

    // 0x1409e6bd0: mov rdi, rbx
    rdi = v22087;

    // 0x1409e6bdd: mov rcx, qword ptr [rbp - 0x90]
    rcx = v19388;

    // 0x1409e6bf6: mov r8, qword ptr [rbp - 0x30]
    r8 = v21653;

    // 0x1409e6c0a: mov r13, r9
    r13 = v22184;

    // 0x1409e6c16: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v22198;

    // 0x1409e6c1d: mov rax, qword ptr [rbp - 0x38]
    rax = v22024;

    // 0x1409e6c51: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13075;

    // 0x1409e6c58: mov rsi, r10
    rsi = v22077;

    // 0x1409e6c5f: mov r10, rdi
    r10 = v22321;

    // 0x1409e6c62: add edx, dword ptr [rbp - 0x40]
    rdx = t317;

    // 0x1409e6c65: sub edx, dword ptr [rbp - 0xe0]
    rdx = t317;

    // 0x1409e6c6b: add edx, r14d
    rdx = t317;

    // 0x1409e6c6e: mov rax, qword ptr [rbp - 0x120]
    rax = v21705;

    // 0x1409e6c75: sub edx, eax
    rdx = t317;

    // 0x1409e6c77: add edx, r15d
    rdx = t317;

    // 0x1409e6c7a: sub edx, r8d
    rdx = t317;

    // 0x1409e6c7d: mov r15, qword ptr [rbp - 0x198]
    r15 = v21904;

    // 0x1409e6c84: sub edx, r15d
    rdx = t317;

    // 0x1409e6c87: add edx, r11d
    rdx = t317;

    // 0x1409e6c8a: sub edx, r13d
    rdx = t317;

    // 0x1409e6c8d: sub edx, dword ptr [rbp - 0x18]
    rdx = t317;

    // 0x1409e6c90: mov ecx, dword ptr [rbp - 0x1b0]
    rcx = t318;

    // 0x1409e6c96: add edx, ecx
    rdx = t319;

    // 0x1409e6c98: mov r14, qword ptr [rbp - 0x38]
    r14 = v22024;

    // 0x1409e6c9c: sub edx, r14d
    rdx = t319;

    // 0x1409e6c9f: sub edx, ebx
    rdx = t319;

    // 0x1409e6ca1: add edx, dword ptr [rbp - 0x1b8]
    rdx = t320;

    // 0x1409e6cad: sub edx, edi
    rdx = t320;

    // 0x1409e6caf: sub edx, r9d
    rdx = t320;

    // 0x1409e6cb9: mov ebx, edx
    rbx = t320;

    // 0x1409e6cc0: and ebx, edx
    rbx = t321;

    // 0x1409e6cca: mov ebx, dword ptr [rbp - 0x48]
    rbx = t322;

    // 0x1409e6cd4: seta dl
    rdx = t323;

    // 0x1409e6cd7: mov ebx, edx
    rbx = t324;

    // 0x1409e6ce5: add r12d, dword ptr [rbp - 0x40]
    r12 = t170;

    // 0x1409e6ce9: sub r12d, dword ptr [rbp - 0xe0]
    r12 = t170;

    // 0x1409e6cf0: add r12d, dword ptr [rbp - 0x60]
    r12 = t170;

    // 0x1409e6cf4: sub r12d, eax
    r12 = t170;

    // 0x1409e6cf7: add r12d, dword ptr [rbp - 4]
    r12 = t170;

    // 0x1409e6cfb: sub r12d, r8d
    r12 = t170;

    // 0x1409e6cfe: sub r12d, r15d
    r12 = t170;

    // 0x1409e6d01: add r12d, r11d
    r12 = t170;

    // 0x1409e6d04: sub r12d, r13d
    r12 = t170;

    // 0x1409e6d07: sub r12d, dword ptr [rbp - 0x18]
    r12 = t170;

    // 0x1409e6d0b: add r12d, ecx
    r12 = t325;

    // 0x1409e6d0e: sub r12d, r14d
    r12 = t325;

    // 0x1409e6d11: sub r12d, dword ptr [rbp - 0x1e0]
    r12 = t325;

    // 0x1409e6d18: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19433;

    // 0x1409e6d1c: shr ecx, 9
    rcx = t326;

    // 0x1409e6d22: mov edi, r12d
    rdi = t325;

    // 0x1409e6d25: sub r12d, r9d
    r12 = t325;

    // 0x1409e6d28: lea edx, [rcx + r12*2]
    rdx = t327;

    // 0x1409e6d2c: and edx, dword ptr [rbp - 0x1d4]
    rdx = t328;

    // 0x1409e6d38: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v22658;

    // 0x1409e6d3f: sub esi, ebx
    rsi = t329;

    // 0x1409e6d46: and edi, eax
    rdi = t330;

    // 0x1409e6d58: mov ecx, r12d
    rcx = t325;

    // 0x1409e6d5b: and ecx, eax
    rcx = t331;

    // 0x1409e6d64: sub esi, edx
    rsi = t332;

    // 0x1409e6d66: mov ecx, esi
    rcx = t332;

    // 0x1409e6d68: and ecx, eax
    rcx = t333;

    // 0x1409e6d71: mov rax, qword ptr [rbp - 0x218]
    rax = v19454;

    // 0x1409e6d78: mov ebx, dword ptr [rbp - 0xc4]
    rbx = t311;

    // 0x1409e6d81: mov ecx, esi
    rcx = t332;

    // 0x1409e6d8a: adc cx, 0
    rcx = t334;

    // 0x1409e6d90: mov edx, dword ptr [rbp - 0xc8]
    rdx = t312;

    // 0x1409e6d99: seta dil
    rdi = t335;

    // 0x1409e6da3: shr eax, 9
    rax = t336;

    // 0x1409e6da6: lea esi, [rax + rsi*2]
    rsi = t337;

    // 0x1409e6daf: and esi, 0x17
    rsi = t338;

    // 0x1409e6db2: mov ebx, esi
    rbx = t338;

    // 0x1409e6dbf: add ecx, esi
    rcx = t339;

    // 0x1409e6dc1: mov eax, ecx
    rax = t339;

    // 0x1409e6dc3: sub ecx, edi
    rcx = t340;

    // 0x1409e6dc5: sub ecx, ebx
    rcx = t341;

    // 0x1409e6dc7: mov esi, ecx
    rsi = t341;

    // 0x1409e6dc9: shl ecx, 0xa
    rcx = t342;

    // 0x1409e6dcc: or ecx, edx
    rcx = t343;

    // 0x1409e6de3: and eax, ecx
    rax = t344;

    // 0x1409e6deb: and esi, ecx
    rsi = t345;

    // 0x1409e6df9: mov rax, qword ptr [rbp - 0x58]
    rax = v15219;

    // 0x1409e6e0b: mov rcx, qword ptr [rbp - 0x220]
    rcx = v15197;

    // 0x1409e6e12: mov rax, qword ptr [rbp - 0x98]
    rax = v13418;

    // 0x1409e6e21: mov rsi, qword ptr [rbp - 0x368]
    rsi = v11575;

    // 0x1409e6e2c: add ecx, r13d
    rcx = 0x0;

    // 0x1409e6e2f: mov r11, qword ptr [rbp - 0x130]
    r11 = v21309;

    // 0x1409e6e36: mov rdi, qword ptr [rbp - 0x210]
    rdi = v21412;

    // 0x1409e6e56: mov r10, qword ptr [rbp - 0x88]
    r10 = v11215;

    // 0x1409e6e8a: mov r14, qword ptr [rbp - 0x208]
    r14 = v21573;

    // 0x1409e6f00: mov r9, qword ptr [rbp - 0x358]
    r9 = v16737;

    // 0x1409e6f07: add r9d, ecx
    r9 = t189;

    // 0x1409e6f0a: add eax, r9d
    rax = t189;

    // 0x1409e6f0d: add eax, r8d
    rax = t189;

    // 0x1409e6f1a: mov r9, qword ptr [rbp - 0x50]
    r9 = v13668;

    // 0x1409e6f1e: add r9d, eax
    r9 = t346;

    // 0x1409e6f28: mov r11, qword ptr [rbp - 0x2c8]
    r11 = v21757;

    // 0x1409e6f42: mov r9, qword ptr [rbp - 0x138]
    r9 = v16386;

    // 0x1409e6fb3: mov r8, qword ptr [rbp - 0x58]
    r8 = v23187;

    // 0x1409e6fcd: mov r15, rax
    r15 = v23726;

    // 0x1409e6fda: mov r14, rsi
    r14 = v23746;

    // 0x1409e6ff0: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v11237;

    // 0x1409e7016: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v21965;

    // 0x1409e7033: mov r8, qword ptr [rbp - 0x98]
    r8 = v13418;

    // 0x1409e7053: mov rdi, r14
    rdi = v23753;

    // 0x1409e70a6: mov r14, rsi
    r14 = v23835;

    // 0x1409e70d6: mov r8, qword ptr [rbp - 0x298]
    r8 = v14912;

    // 0x1409e7108: mov rsi, qword ptr [rbp - 0x188]
    rsi = v22247;

    // 0x1409e715b: mov rax, qword ptr [rbp - 0x98]
    rax = v13418;

    // 0x1409e7162: mov r9, qword ptr [rbp - 0xb8]
    r9 = v16711;

    // 0x1409e718b: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v23937;

    // 0x1409e7192: mov rdi, r11
    rdi = v24072;

    // 0x1409e71bf: mov r14, rsi
    r14 = v24338;

    // 0x1409e71e0: mov rax, qword ptr [rbp - 0x290]
    rax = v16420;

    // 0x1409e71e7: mov r11d, dword ptr [rbp - 0x1b0]
    r11 = t347;

    // 0x1409e71ee: add eax, r11d
    rax = t348;

    // 0x1409e71fc: sete r8b
    r8 = t349;

    // 0x1409e7207: mov edx, r8d
    rdx = t350;

    // 0x1409e720a: and edx, r11d
    rdx = t351;

    // 0x1409e720f: mov rsi, qword ptr [rbp - 0x190]
    rsi = v22484;

    // 0x1409e721d: seta al
    rax = t352;

    // 0x1409e7226: or edx, eax
    rdx = t353;

    // 0x1409e7237: mov r8d, eax
    r8 = 0x0;

    // 0x1409e724c: sete al
    rax = 0x1;

    // 0x1409e7258: mov rsi, qword ptr [rbp - 0x188]
    rsi = v22247;

    // 0x1409e725f: shr esi, 9
    rsi = 0x0;

    // 0x1409e7262: mov ebx, dword ptr [rbp - 0x90]
    rbx = 0x0;

    // 0x1409e726b: mov r10d, dword ptr [rbp - 0x1d4]
    r10 = 0x0;

    // 0x1409e727c: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v23726;

    // 0x1409e7298: sub r13d, r9d
    r13 = 0x0;

    // 0x1403aab5f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403aab64;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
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
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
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
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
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
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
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
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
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
    *(uint8_t*)0x7fff001fef2f = t389;
    *(uint8_t*)0x7fff001fef2e = t390;
    *(uint8_t*)0x7fff001fef2d = t391;
    *(uint8_t*)0x7fff001fef2c = t392;
    *(uint8_t*)0x7fff001fef2b = t393;
    *(uint8_t*)0x7fff001fef2a = t394;
    *(uint8_t*)0x7fff001fef29 = t395;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t396;
    *(uint8_t*)0x7fff001fef3e = t397;
    *(uint8_t*)0x7fff001fef3d = t398;
    *(uint8_t*)0x7fff001fef3c = t399;
    *(uint8_t*)0x7fff001fef3b = t400;
    *(uint8_t*)0x7fff001fef3a = t401;
    *(uint8_t*)0x7fff001fef39 = t402;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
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
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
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
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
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
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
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

    // 0x1403aab6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419bff25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419bff36: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140eb7d7f: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140eb7dbb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb51d0ffaa7e1b52f;

    // 0x140eb7dc1: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v2824;

    // 0x140eb7dd4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb51d0ffaa7e1b530;

    // 0x140eb7ddd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x140eb7ded: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf83f22cb5a5bdc9e;

    // 0x140eb7df3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x140eb7e03: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf83f22cb5a5bdc9d;

    // 0x140eb7e09: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2916;

    // 0x140eb7e1a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2931;

    // 0x140eb7e31: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x140eb7e3c: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140eb7edd: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3115;

    // 0x140eb7efe: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v3219;

    // 0x140eb7f12: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3239;

    // 0x140eb7f21: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t438;
    *(uint8_t*)0x7fff001feda6 = t439;
    *(uint8_t*)0x7fff001feda5 = t440;
    *(uint8_t*)0x7fff001feda4 = t441;
    *(uint8_t*)0x7fff001feda3 = t442;
    *(uint8_t*)0x7fff001feda2 = t443;
    *(uint8_t*)0x7fff001feda1 = t444;
    *(uint64_t*)0x7fff001feda0 = v3260;

    // 0x140eb7f61: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x140eb7f84: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed63 = 0x4c;
    *(uint8_t*)0x7fff001fed62 = 0x5f;
    *(uint8_t*)0x7fff001fed61 = 0x6e;
    *(uint64_t*)0x7fff001fed60 = v3377;

    // 0x140eb7f90: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v3390;

    // 0x140eb7f99: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t452;
    *(uint8_t*)0x7fff001fed16 = t453;
    *(uint8_t*)0x7fff001fed15 = t454;
    *(uint8_t*)0x7fff001fed14 = t455;
    *(uint8_t*)0x7fff001fed13 = t456;
    *(uint8_t*)0x7fff001fed12 = t457;
    *(uint8_t*)0x7fff001fed11 = t458;
    *(uint64_t*)0x7fff001fed10 = v3403;

    // 0x140eb7fa5: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3416;

    // 0x140eb7fb4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t459;
    *(uint8_t*)0x7fff001fed9e = t460;
    *(uint8_t*)0x7fff001fed9d = t461;
    *(uint8_t*)0x7fff001fed9c = t462;
    *(uint8_t*)0x7fff001fed9b = t463;
    *(uint8_t*)0x7fff001fed9a = t464;
    *(uint8_t*)0x7fff001fed99 = t465;
    *(uint64_t*)0x7fff001fed98 = v3429;

    // 0x140eb7fc3: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3442;

    // 0x140eb7fd2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t466;
    *(uint8_t*)0x7fff001fecf6 = t467;
    *(uint8_t*)0x7fff001fecf5 = t468;
    *(uint8_t*)0x7fff001fecf4 = t469;
    *(uint8_t*)0x7fff001fecf3 = t470;
    *(uint8_t*)0x7fff001fecf2 = t471;
    *(uint8_t*)0x7fff001fecf1 = t472;
    *(uint64_t*)0x7fff001fecf0 = v3455;

    // 0x140eb7fe1: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t473;
    *(uint8_t*)0x7fff001fed26 = t474;
    *(uint8_t*)0x7fff001fed25 = t475;
    *(uint8_t*)0x7fff001fed24 = t476;
    *(uint8_t*)0x7fff001fed23 = t477;
    *(uint8_t*)0x7fff001fed22 = t478;
    *(uint8_t*)0x7fff001fed21 = t479;
    *(uint64_t*)0x7fff001fed20 = v3468;

    // 0x140eb7ff0: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3481;

    // 0x140eb7fff: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t480;
    *(uint8_t*)0x7fff001fed6e = t481;
    *(uint8_t*)0x7fff001fed6d = t482;
    *(uint8_t*)0x7fff001fed6c = t483;
    *(uint8_t*)0x7fff001fed6b = t484;
    *(uint8_t*)0x7fff001fed6a = t485;
    *(uint8_t*)0x7fff001fed69 = t486;
    *(uint64_t*)0x7fff001fed68 = v3494;

    // 0x140eb800e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t487;
    *(uint8_t*)0x7fff001fece6 = t488;
    *(uint8_t*)0x7fff001fece5 = t489;
    *(uint8_t*)0x7fff001fece4 = t490;
    *(uint8_t*)0x7fff001fece3 = t491;
    *(uint8_t*)0x7fff001fece2 = t492;
    *(uint8_t*)0x7fff001fece1 = t493;
    *(uint64_t*)0x7fff001fece0 = v3507;

    // 0x140eb801d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t494;
    *(uint8_t*)0x7fff001fecde = t495;
    *(uint8_t*)0x7fff001fecdd = t496;
    *(uint8_t*)0x7fff001fecdc = t497;
    *(uint8_t*)0x7fff001fecdb = t498;
    *(uint8_t*)0x7fff001fecda = t499;
    *(uint8_t*)0x7fff001fecd9 = t500;
    *(uint64_t*)0x7fff001fecd8 = v3520;

    // 0x140eb802e: mov qword ptr [rcx + rdi], r15
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x140eb8046: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb809d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3662;

    // 0x140eb80c1: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3585;

    // 0x140eb8122: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3822;

    // 0x140eb8144: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3860;

    // 0x140eb818e: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3578;

    // 0x140eb81af: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4009;

    // 0x140eb81f6: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140eb821e: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3916;

    // 0x140eb8233: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4175;

    // 0x140eb82be: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4332;

    // 0x140eb82ca: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4353;

    // 0x140eb8301: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4427;

    // 0x140eb833a: mov qword ptr [rcx + r14], rdi
    *(uint64_t*)0x7fff001fed58 = v4314;

    // 0x140eb833e: mov qword ptr [r13 + rbx], rdi
    *(uint8_t*)0x7fff001fed5f = 0xa7;
    *(uint8_t*)0x7fff001fed5e = 0xc7;
    *(uint8_t*)0x7fff001fed5d = 0x36;
    *(uint8_t*)0x7fff001fed5c = 0x40;
    *(uint64_t*)0x7fff001fed58 = v4314;

    // 0x140eb835f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4540;

    // 0x140eb83a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140eb83af: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4646;

    // 0x140eb83cb: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4663;

    // 0x140eb8416: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4774;

    // 0x140eb8484: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4890;

    // 0x140eb85b6: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint64_t*)0x7fff001ff0db = v5226;

    // 0x140eb85d1: cmp r8, rax
    *(bytes<0>*)<sym> = t501;

    // 0x140eb85e9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5278;

    // 0x140eb8630: and r10d, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x140eb8633: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t503;
    *(uint8_t*)0x7fff001fee1e = t504;
    *(uint8_t*)0x7fff001fee1d = t505;
    *(uint8_t*)0x7fff001fee1c = t506;
    *(uint8_t*)0x7fff001fee1b = t507;
    *(uint8_t*)0x7fff001fee1a = t508;
    *(uint8_t*)0x7fff001fee19 = t509;
    *(uint64_t*)0x7fff001fee18 = v5346;

    // 0x140eb8641: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5375;

    // 0x140eb86d8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5552;

    // 0x140eb86f5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5592;

    // 0x140eb873b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5679;

    // 0x140eb878a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x149e5c35ec070c16;

    // 0x140eb8791: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5790;

    // 0x140eb87ce: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5849;

    // 0x140eb87df: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5880;

    // 0x140eb8801: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v5922;

    // 0x140eb8921: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v6263;

    // 0x140eb8978: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6376;

    // 0x140eb89a8: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v5343;

    // 0x140eb89bf: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xd1f109ce;

    // 0x140eb89e4: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x3071937f;

    // 0x140eb89ea: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x4f8e6c81;

    // 0x140eb8a50: mov qword ptr [rcx + rdx], r10
    *(uint64_t*)0x7fff001fecc8 = v6658;

    // 0x140eb8b19: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa7c520ca356fab0c;

    // 0x140eb8b50: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcb = 0xce;
    *(uint8_t*)0x7fff001fedca = 0xbe;
    *(uint8_t*)0x7fff001fedc9 = 0x30;
    *(uint64_t*)0x7fff001fedc8 = v6969;

    // 0x140eb8b8b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t510;
    *(uint8_t*)0x7fff001fee06 = t511;
    *(uint8_t*)0x7fff001fee05 = t512;
    *(uint8_t*)0x7fff001fee04 = t513;
    *(uint8_t*)0x7fff001fee03 = t514;
    *(uint8_t*)0x7fff001fee02 = t515;
    *(uint8_t*)0x7fff001fee01 = t516;
    *(uint64_t*)0x7fff001fee00 = v7045;

    // 0x140eb8bae: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t517;
    *(uint8_t*)0x7fff001fedb6 = t518;
    *(uint8_t*)0x7fff001fedb5 = t519;
    *(uint8_t*)0x7fff001fedb4 = t520;
    *(uint8_t*)0x7fff001fedb3 = t521;
    *(uint8_t*)0x7fff001fedb2 = t522;
    *(uint8_t*)0x7fff001fedb1 = t523;
    *(uint64_t*)0x7fff001fedb0 = v7080;

    // 0x140eb8c51: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t524;
    *(uint8_t*)0x7fff001fee46 = t525;
    *(uint8_t*)0x7fff001fee45 = t526;
    *(uint8_t*)0x7fff001fee44 = t527;
    *(uint8_t*)0x7fff001fee43 = t528;
    *(uint8_t*)0x7fff001fee42 = t529;
    *(uint8_t*)0x7fff001fee41 = t530;
    *(uint64_t*)0x7fff001fee40 = v7053;

    // 0x140eb8c54: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v7303;

    // 0x140eb8c6f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7333;

    // 0x140eb8cd5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6951;

    // 0x140eb8cdc: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7494;

    // 0x140eb8cea: mov qword ptr [r15 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t538;
    *(uint8_t*)0x7fff001fee76 = t539;
    *(uint8_t*)0x7fff001fee75 = t540;
    *(uint8_t*)0x7fff001fee74 = t541;
    *(uint8_t*)0x7fff001fee73 = t542;
    *(uint8_t*)0x7fff001fee72 = t543;
    *(uint8_t*)0x7fff001fee71 = t544;
    *(uint64_t*)0x7fff001fee70 = v7516;

    // 0x140eb8cf0: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v6263;

    // 0x140eb8d53: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7631;

    // 0x140eb8dcf: and r13d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x140eb8df0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x140eb8df3: adc ebx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x140eb8df8: cmp rdx, r10
    *(bytes<0>*)<sym> = t548;

    // 0x140eb8dfb: sbb ebx, r13d
    *(bytes<0>*)<sym> = t549;

    // 0x140eb8e49: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7941;

    // 0x140eb8e8f: or ebx, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x140eb8e92: cmp rdx, rax
    *(bytes<0>*)<sym> = t551;

    // 0x140eb8e95: adc ecx, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x140eb8e9b: cmp rdx, r13
    *(bytes<0>*)<sym> = t553;

    // 0x140eb8e9e: sbb ecx, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x140eb8ea7: mov qword ptr [r8 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t555;
    *(uint8_t*)0x7fff001feece = t556;
    *(uint8_t*)0x7fff001feecd = t557;
    *(uint8_t*)0x7fff001feecc = t558;
    *(uint8_t*)0x7fff001feecb = t559;
    *(uint8_t*)0x7fff001feeca = t560;
    *(uint8_t*)0x7fff001feec9 = t561;
    *(uint64_t*)0x7fff001feec8 = v7963;

    // 0x140eb8ef2: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t562;
    *(uint8_t*)0x7fff001fef2e = t563;
    *(uint8_t*)0x7fff001fef2d = t564;
    *(uint8_t*)0x7fff001fef2c = t565;
    *(uint8_t*)0x7fff001fef2b = t566;
    *(uint8_t*)0x7fff001fef2a = t567;
    *(uint8_t*)0x7fff001fef29 = t568;
    *(uint64_t*)0x7fff001fef28 = v8173;

    // 0x140eb8f66: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x37;
    *(uint8_t*)0x7fff001fef36 = 0x79;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x93;
    *(uint8_t*)0x7fff001fef32 = 0x6b;
    *(uint8_t*)0x7fff001fef31 = 0x81;
    *(uint64_t*)0x7fff001fef30 = v8304;

    // 0x140eb8faf: mov qword ptr [r13 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8376;

    // 0x140eb9008: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0x5c;
    *(uint8_t*)0x7fff001fef95 = 0xb6;
    *(uint8_t*)0x7fff001fef94 = 0x12;
    *(uint8_t*)0x7fff001fef93 = 0xab;
    *(uint8_t*)0x7fff001fef92 = 0x15;
    *(uint8_t*)0x7fff001fef91 = 0xab;
    *(uint64_t*)0x7fff001fef90 = v8444;

    // 0x140eb905a: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t569;
    *(uint8_t*)0x7fff001fef9e = t570;
    *(uint8_t*)0x7fff001fef9d = t571;
    *(uint8_t*)0x7fff001fef9c = t572;
    *(uint8_t*)0x7fff001fef9b = t573;
    *(uint8_t*)0x7fff001fef9a = t574;
    *(uint8_t*)0x7fff001fef99 = t575;
    *(uint64_t*)0x7fff001fef98 = v8552;

    // 0x140eb90d9: and esi, 0x68d881c
    *(bytes<0>*)<sym> = t576;

    // 0x140eb90eb: cmp r10, r11
    *(bytes<0>*)<sym> = t577;

    // 0x140eb90f1: or ebx, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x140eb90f4: cmp rsi, 0x7fd20993
    *(bytes<0>*)<sym> = t579;

    // 0x140eb90fb: adc ecx, 0
    *(bytes<0>*)<sym> = t580;

    // 0x140eb90fe: sub ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x140eb9100: add ecx, 0xb46c40e
    *(bytes<0>*)<sym> = t582;

    // 0x140eb916d: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t583;
    *(uint8_t*)0x7fff001fefb6 = t584;
    *(uint8_t*)0x7fff001fefb5 = t585;
    *(uint8_t*)0x7fff001fefb4 = t586;
    *(uint8_t*)0x7fff001fefb3 = t587;
    *(uint8_t*)0x7fff001fefb2 = t588;
    *(uint8_t*)0x7fff001fefb1 = t589;
    *(uint64_t*)0x7fff001fefb0 = v8962;

    // 0x140eb91dc: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xc0;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0xe8;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x9a;
    *(uint8_t*)0x7fff001fefd9 = 0x4e;
    *(uint64_t*)0x7fff001fefd8 = v9081;

    // 0x1409e4859: push rbp
    *(uint8_t*)0x7fff001fee37 = t590;
    *(uint8_t*)0x7fff001fee36 = t591;
    *(uint8_t*)0x7fff001fee35 = t592;
    *(uint8_t*)0x7fff001fee34 = t593;
    *(uint8_t*)0x7fff001fee33 = t594;
    *(uint8_t*)0x7fff001fee32 = t595;
    *(uint8_t*)0x7fff001fee31 = t596;
    *(uint64_t*)0x7fff001fee30 = v9322;

    // 0x1409e4868: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = t597;
    *(uint8_t*)0x7fff001feaa6 = t598;
    *(uint8_t*)0x7fff001feaa5 = t599;
    *(uint8_t*)0x7fff001feaa4 = t600;
    *(uint8_t*)0x7fff001feaa3 = t601;
    *(uint8_t*)0x7fff001feaa2 = t602;
    *(uint8_t*)0x7fff001feaa1 = t603;
    *(uint64_t*)0x7fff001feaa0 = v9349;

    // 0x1409e4874: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = t604;
    *(uint8_t*)0x7fff001feaae = t605;
    *(uint8_t*)0x7fff001feaad = t606;
    *(uint8_t*)0x7fff001feaac = t607;
    *(uint8_t*)0x7fff001feaab = t608;
    *(uint8_t*)0x7fff001feaaa = t609;
    *(uint8_t*)0x7fff001feaa9 = t610;
    *(uint64_t*)0x7fff001feaa8 = v9362;

    // 0x1409e4883: mov qword ptr [rbp - 0x230], r10
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xf0;
    *(uint64_t*)0x7fff001fec00 = v9375;

    // 0x1409e4892: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x16;
    *(uint8_t*)0x7fff001fe9ae = 0x5c;
    *(uint8_t*)0x7fff001fe9ad = 0xb6;
    *(uint8_t*)0x7fff001fe9ac = 0x12;
    *(uint8_t*)0x7fff001fe9ab = 0xab;
    *(uint8_t*)0x7fff001fe9aa = 0x15;
    *(uint8_t*)0x7fff001fe9a9 = 0xab;
    *(uint64_t*)0x7fff001fe9a8 = v9388;

    // 0x1409e48be: mov qword ptr [rbp - 0x480], rdx
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v9414;

    // 0x1409e48e4: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xffffffffffffffa5;

    // 0x1409e48f5: cmp rax, r8
    *(bytes<0>*)<sym> = 0x3f001ff05b;

    // 0x1409e490c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xffb30f6b2c296d05;

    // 0x1409e491f: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xffb30f6b2c296d06;

    // 0x1409e493c: mov qword ptr [rbp - 0x440], rdi
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x60;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x4;
    *(uint64_t*)0x7fff001fe9f0 = v9579;

    // 0x1409e494b: mov qword ptr [rbp - 0x450], r9
    *(uint8_t*)0x7fff001fe9e7 = t611;
    *(uint8_t*)0x7fff001fe9e6 = t612;
    *(uint8_t*)0x7fff001fe9e5 = t613;
    *(uint8_t*)0x7fff001fe9e4 = t614;
    *(uint8_t*)0x7fff001fe9e3 = t615;
    *(uint8_t*)0x7fff001fe9e2 = t616;
    *(uint8_t*)0x7fff001fe9e1 = t617;
    *(uint64_t*)0x7fff001fe9e0 = v9592;

    // 0x1409e495a: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x1;
    *(uint8_t*)0x7fff001fea9b = 0x40;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x3d;
    *(uint64_t*)0x7fff001fea98 = v9605;

    // 0x1409e4969: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = t618;
    *(uint8_t*)0x7fff001feb7e = t619;
    *(uint8_t*)0x7fff001feb7d = t620;
    *(uint8_t*)0x7fff001feb7c = t621;
    *(uint8_t*)0x7fff001feb7b = t622;
    *(uint8_t*)0x7fff001feb7a = t623;
    *(uint8_t*)0x7fff001feb79 = t624;
    *(uint64_t*)0x7fff001feb78 = v9618;

    // 0x1409e4978: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x37;
    *(uint8_t*)0x7fff001fecf6 = 0x79;
    *(uint8_t*)0x7fff001fecf5 = 0xaf;
    *(uint8_t*)0x7fff001fecf4 = 0x24;
    *(uint8_t*)0x7fff001fecf3 = 0x93;
    *(uint8_t*)0x7fff001fecf2 = 0x6b;
    *(uint8_t*)0x7fff001fecf1 = 0x81;
    *(uint64_t*)0x7fff001fecf0 = v9631;

    // 0x1409e4987: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t625;
    *(uint8_t*)0x7fff001fed76 = t626;
    *(uint8_t*)0x7fff001fed75 = t627;
    *(uint8_t*)0x7fff001fed74 = t628;
    *(uint8_t*)0x7fff001fed73 = t629;
    *(uint8_t*)0x7fff001fed72 = t630;
    *(uint8_t*)0x7fff001fed71 = t631;
    *(uint64_t*)0x7fff001fed70 = v9644;

    // 0x1409e4996: mov qword ptr [rbp - 0x460], rdi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v9657;

    // 0x1409e49a5: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v9670;

    // 0x1409e49b4: mov qword ptr [rbp - 0x470], rdi
    *(uint8_t*)0x7fff001fe9c7 = t632;
    *(uint8_t*)0x7fff001fe9c6 = t633;
    *(uint8_t*)0x7fff001fe9c5 = t634;
    *(uint8_t*)0x7fff001fe9c4 = t635;
    *(uint8_t*)0x7fff001fe9c3 = t636;
    *(uint8_t*)0x7fff001fe9c2 = t637;
    *(uint8_t*)0x7fff001fe9c1 = t638;
    *(uint64_t*)0x7fff001fe9c0 = v9683;

    // 0x1409e49c3: mov qword ptr [rbp - 0x458], r12
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x7f;
    *(uint8_t*)0x7fff001fe9dc = 0xff;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x1f;
    *(uint8_t*)0x7fff001fe9d9 = 0xee;
    *(uint64_t*)0x7fff001fe9d8 = v9312;

    // 0x1409e49ca: mov qword ptr [rbp - 0x478], rdi
    *(uint8_t*)0x7fff001fe9bf = t639;
    *(uint8_t*)0x7fff001fe9be = t640;
    *(uint8_t*)0x7fff001fe9bd = t641;
    *(uint8_t*)0x7fff001fe9bc = t642;
    *(uint8_t*)0x7fff001fe9bb = t643;
    *(uint8_t*)0x7fff001fe9ba = t644;
    *(uint8_t*)0x7fff001fe9b9 = t645;
    *(uint64_t*)0x7fff001fe9b8 = v9696;

    // 0x1409e49f5: mov qword ptr [rbp - 0x448], r9
    *(uint8_t*)0x7fff001fe9ef = t646;
    *(uint8_t*)0x7fff001fe9ee = t647;
    *(uint8_t*)0x7fff001fe9ed = t648;
    *(uint8_t*)0x7fff001fe9ec = t649;
    *(uint8_t*)0x7fff001fe9eb = t650;
    *(uint8_t*)0x7fff001fe9ea = t651;
    *(uint8_t*)0x7fff001fe9e9 = t652;
    *(uint64_t*)0x7fff001fe9e8 = v9744;

    // 0x1409e49ff: mov qword ptr [rbp - 0x2e8], r10
    *(uint8_t*)0x7fff001feb4f = t653;
    *(uint8_t*)0x7fff001feb4e = t654;
    *(uint8_t*)0x7fff001feb4d = t655;
    *(uint8_t*)0x7fff001feb4c = t656;
    *(uint8_t*)0x7fff001feb4b = t657;
    *(uint8_t*)0x7fff001feb4a = t658;
    *(uint8_t*)0x7fff001feb49 = t659;
    *(uint64_t*)0x7fff001feb48 = v9759;

    // 0x1409e4a0d: cmp rsi, rdi
    *(bytes<0>*)<sym> = v9735;

    // 0x1409e4a9b: mov qword ptr [rbp - 0x378], r14
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v9874;

    // 0x1409e4ac7: mov qword ptr [rbp - 0x438], r10
    *(uint8_t*)0x7fff001fe9ff = 0x60;
    *(uint8_t*)0x7fff001fe9fe = 0x81;
    *(uint8_t*)0x7fff001fe9fd = 0x41;
    *(uint8_t*)0x7fff001fe9fc = 0x24;
    *(uint8_t*)0x7fff001fe9fb = 0x83;
    *(uint8_t*)0x7fff001fe9fa = 0x6e;
    *(uint8_t*)0x7fff001fe9f9 = 0x4a;
    *(uint64_t*)0x7fff001fe9f8 = v9930;

    // 0x1409e4b27: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4b34: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10132;

    // 0x1409e4b4b: mov qword ptr [rbp - 0x288], r11
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v9561;

    // 0x1409e4b73: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xcd2b862a44ed8644;

    // 0x1409e4b7e: mov qword ptr [rbp - 0x468], rcx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v10225;

    // 0x1409e4b9b: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10223;

    // 0x1409e4bbc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10294;

    // 0x1409e4bf4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10350;

    // 0x1409e4c54: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10441;

    // 0x1409e4c7f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x44;
    *(uint8_t*)0x7fff001fedbe = 0x2b;
    *(uint8_t*)0x7fff001fedbd = 0x6;
    *(uint8_t*)0x7fff001fedbc = 0x8;
    *(uint64_t*)0x7fff001fedb8 = v10493;

    // 0x1409e4caa: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x3;
    *(uint64_t*)0x7fff001feac0 = v10541;

    // 0x1409e4cd1: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v10579;

    // 0x1409e4ce5: mov qword ptr [rbp - 0x1f8], rbx
    *(uint8_t*)0x7fff001fec3f = 0xa1;
    *(uint8_t*)0x7fff001fec3e = 0xc0;
    *(uint8_t*)0x7fff001fec3d = 0xa3;
    *(uint8_t*)0x7fff001fec3c = 0xe8;
    *(uint8_t*)0x7fff001fec3b = 0xc;
    *(uint8_t*)0x7fff001fec3a = 0x9a;
    *(uint8_t*)0x7fff001fec39 = 0x4e;
    *(uint64_t*)0x7fff001fec38 = v9491;

    // 0x1409e4cf9: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x60;
    *(uint8_t*)0x7fff001fea16 = 0x20;
    *(uint8_t*)0x7fff001fea15 = 0xd5;
    *(uint8_t*)0x7fff001fea14 = 0x65;
    *(uint8_t*)0x7fff001fea13 = 0x38;
    *(uint8_t*)0x7fff001fea12 = 0xcd;
    *(uint8_t*)0x7fff001fea11 = 0x98;
    *(uint64_t*)0x7fff001fea10 = v10622;

    // 0x1409e4d0d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10655;

    // 0x1409e4d18: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v10674;

    // 0x1409e4d2d: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0xc8;
    *(uint8_t*)0x7fff001fea1e = 0x86;
    *(uint8_t*)0x7fff001fea1d = 0xd0;
    *(uint8_t*)0x7fff001fea1c = 0xda;
    *(uint8_t*)0x7fff001fea1b = 0x6c;
    *(uint8_t*)0x7fff001fea1a = 0xb4;
    *(uint8_t*)0x7fff001fea19 = 0x6a;
    *(uint64_t*)0x7fff001fea18 = v10701;

    // 0x1409e4d58: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1409e4d5d: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x1;
    *(uint8_t*)0x7fff001fecc2 = 0x6b;
    *(uint8_t*)0x7fff001fecc1 = 0x81;
    *(uint8_t*)0x7fff001fecc0 = 0xea;
    *(uint32_t*)0x7fff001fecc0 = 0x16b81ea;

    // 0x1409e4d68: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1b;
    *(uint8_t*)0x7fff001fecbb = 0xbc;
    *(uint8_t*)0x7fff001fecba = 0xd7;
    *(uint8_t*)0x7fff001fecb9 = 0x92;
    *(uint64_t*)0x7fff001fecb8 = v10740;

    // 0x1409e4d85: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4d8a: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0xd7;
    *(uint8_t*)0x7fff001fed21 = 0x92;
    *(uint32_t*)0x7fff001fed20 = 0xd79249;

    // 0x1409e4d92: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0xd;
    *(uint64_t*)0x7fff001fecb0 = v10823;

    // 0x1409e4db4: mov qword ptr [rbp - 0x410], r10
    *(uint8_t*)0x7fff001fea27 = 0x37;
    *(uint8_t*)0x7fff001fea26 = 0x79;
    *(uint8_t*)0x7fff001fea25 = 0xaf;
    *(uint8_t*)0x7fff001fea24 = 0x24;
    *(uint8_t*)0x7fff001fea23 = 0x93;
    *(uint8_t*)0x7fff001fea22 = 0x6b;
    *(uint8_t*)0x7fff001fea21 = 0x81;
    *(uint64_t*)0x7fff001fea20 = v10886;

    // 0x1409e4dc5: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0xc8;
    *(uint8_t*)0x7fff001fea2e = 0x86;
    *(uint8_t*)0x7fff001fea2d = 0xd0;
    *(uint8_t*)0x7fff001fea2c = 0xda;
    *(uint8_t*)0x7fff001fea2b = 0x6c;
    *(uint8_t*)0x7fff001fea2a = 0xb4;
    *(uint8_t*)0x7fff001fea29 = 0x6a;
    *(uint64_t*)0x7fff001fea28 = v10914;

    // 0x1409e4dcc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10282;

    // 0x1409e4de0: mov dword ptr [rbp - 0x348], eax
    *(uint8_t*)0x7fff001feaeb = 0x73;
    *(uint8_t*)0x7fff001feaea = 0x50;
    *(uint8_t*)0x7fff001feae9 = 0xab;
    *(uint8_t*)0x7fff001feae8 = 0x7a;
    *(uint32_t*)0x7fff001feae8 = 0x7350ab7a;

    // 0x1409e4df3: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xc;

    // 0x1409e4e08: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4e1e: mov qword ptr [rbp - 0x400], r10
    *(uint8_t*)0x7fff001fea37 = 0x37;
    *(uint8_t*)0x7fff001fea36 = 0x79;
    *(uint8_t*)0x7fff001fea35 = 0xaf;
    *(uint8_t*)0x7fff001fea34 = 0x24;
    *(uint8_t*)0x7fff001fea33 = 0x93;
    *(uint8_t*)0x7fff001fea32 = 0x6b;
    *(uint8_t*)0x7fff001fea31 = 0x81;
    *(uint64_t*)0x7fff001fea30 = v11050;

    // 0x1409e4e49: mov qword ptr [rbp - 0x3f8], r12
    *(uint8_t*)0x7fff001fea3f = 0xc8;
    *(uint8_t*)0x7fff001fea3e = 0x86;
    *(uint8_t*)0x7fff001fea3d = 0xd0;
    *(uint8_t*)0x7fff001fea3c = 0xda;
    *(uint8_t*)0x7fff001fea3b = 0x6c;
    *(uint8_t*)0x7fff001fea3a = 0xb4;
    *(uint8_t*)0x7fff001fea39 = 0x6a;
    *(uint64_t*)0x7fff001fea38 = v11116;

    // 0x1409e4e91: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11215;

    // 0x1409e4ea4: mov qword ptr [rbp - 0x1e8], rsi
    *(uint64_t*)0x7fff001fec48 = v11237;

    // 0x1409e4ebe: mov dword ptr [rbp - 0x188], r14d
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1409e4eca: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4ed4: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4f04: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4f25: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4f57: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x88;

    // 0x1409e4f5d: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v10406;

    // 0x1409e4f6d: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v11575;

    // 0x1409e4f81: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11611;

    // 0x1409e4f8f: mov dword ptr [rbp - 0x270], r9d
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1409e4fb7: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e4fc2: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1409e4fcc: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11318;

    // 0x1409e4fe0: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5010: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e501b: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5034: cmp word ptr [rbp - 0x28], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5050: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5083: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5098: cmp word ptr [rbp - 0xb0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e50e9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12154;

    // 0x1409e50fc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12176;

    // 0x1409e510a: mov dword ptr [rbp - 0x344], r14d
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x1409e5116: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1409e5122: cmp word ptr [rbp - 4], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5140: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5151: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e516c: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5187: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e519e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e51bb: cmp word ptr [rbp - 0x58], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e51ef: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1409e5215: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0xa7;
    *(uint8_t*)0x7fff001fee16 = 0x72;
    *(uint8_t*)0x7fff001fee15 = 0x22;
    *(uint8_t*)0x7fff001fee14 = 0x56;
    *(uint32_t*)0x7fff001fee14 = 0xa7722256;

    // 0x1409e522b: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x16b81ea;

    // 0x1409e5246: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xd79249;

    // 0x1409e526e: mov qword ptr [rbp - 0x3f0], rsi
    *(uint8_t*)0x7fff001fea47 = 0x37;
    *(uint8_t*)0x7fff001fea46 = 0x79;
    *(uint8_t*)0x7fff001fea45 = 0xaf;
    *(uint8_t*)0x7fff001fea44 = 0x24;
    *(uint8_t*)0x7fff001fea43 = 0x93;
    *(uint8_t*)0x7fff001fea42 = 0x6b;
    *(uint8_t*)0x7fff001fea41 = 0x81;
    *(uint64_t*)0x7fff001fea40 = v12686;

    // 0x1409e5290: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x1e87a;

    // 0x1409e52c1: mov qword ptr [rbp - 0x2a0], rsi
    *(uint64_t*)0x7fff001feb90 = v12825;

    // 0x1409e52ec: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0xc8;
    *(uint8_t*)0x7fff001fea4e = 0x86;
    *(uint8_t*)0x7fff001fea4d = 0xd0;
    *(uint8_t*)0x7fff001fea4c = 0xda;
    *(uint8_t*)0x7fff001fea4b = 0x6c;
    *(uint8_t*)0x7fff001fea4a = 0xb4;
    *(uint8_t*)0x7fff001fea49 = 0x6a;
    *(uint64_t*)0x7fff001fea48 = v12891;

    // 0x1409e5307: mov dword ptr [rbp - 0xa8], r9d
    *(uint32_t*)0x7fff001fed88 = 0x5cc87a;

    // 0x1409e5355: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12844;

    // 0x1409e5365: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint64_t*)0x7fff001feb58 = v13044;

    // 0x1409e537f: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x3;
    *(uint8_t*)0x7fff001febcc = 0xf2;
    *(uint32_t*)0x7fff001febcc = 0x3f2;

    // 0x1409e53a3: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xff86;

    // 0x1409e53aa: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13152;

    // 0x1409e53b5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v13075;

    // 0x1409e53db: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfffffc7a;

    // 0x1409e53e6: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e541b: cmp si, r10w
    *(bytes<0>*)<sym> = 0x3ac;

    // 0x1409e544c: mov dword ptr [rbp - 0xf8], r10d
    *(uint32_t*)0x7fff001fed38 = 0x28b;

    // 0x1409e545a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13418;

    // 0x1409e546d: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0xfc0e;

    // 0x1409e5477: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1409e5484: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x3f2;

    // 0x1409e548f: mov dword ptr [rbp - 0x220], ecx
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1409e54e0: cmp dword ptr [rbp - 0x50], r14d
    *(bytes<0>*)<sym> = 0xffa52000;

    // 0x1409e54ef: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x530000;

    // 0x1409e5502: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13668;

    // 0x1409e5512: mov dword ptr [rbp - 0x2e0], eax
    *(uint8_t*)0x7fff001feb53 = 0xc;
    *(uint8_t*)0x7fff001feb52 = 0x10;
    *(uint8_t*)0x7fff001feb51 = 0x81;
    *(uint8_t*)0x7fff001feb50 = 0x75;
    *(uint32_t*)0x7fff001feb50 = 0xc108175;

    // 0x1409e5521: mov dword ptr [rbp - 0x334], eax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0xba;
    *(uint32_t*)0x7fff001feafc = 0xba;

    // 0x1409e5546: mov dword ptr [rbp - 0x278], eax
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x1409e5558: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3f3;

    // 0x1409e5573: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xfffffff3;

    // 0x1409e558b: cmp word ptr [rbp - 0xf0], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e55a2: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e55ca: cmp word ptr [rbp - 0xf8], r11w
    *(bytes<0>*)<sym> = 0x11f;

    // 0x1409e55e7: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x11f;

    // 0x1409e562f: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = 0x26e;

    // 0x1409e563e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14152;

    // 0x1409e564f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0x82;
    *(uint64_t*)0x7fff001fed38 = v14174;

    // 0x1409e565b: mov dword ptr [rbp - 0x330], eax
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x1409e5667: mov dword ptr [rbp - 0x338], ebx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x3;
    *(uint8_t*)0x7fff001feaf9 = 0x4;
    *(uint8_t*)0x7fff001feaf8 = 0x20;
    *(uint32_t*)0x7fff001feaf8 = 0x30420;

    // 0x1409e5676: cmp word ptr [rbp - 0xa0], bx
    *(bytes<0>*)<sym> = 0xff46;

    // 0x1409e5692: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0xba;

    // 0x1409e56a3: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e56b9: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e56d7: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0xbb;

    // 0x1409e56ee: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xbb;

    // 0x1409e570e: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x2df;

    // 0x1409e571a: cmp word ptr [rbp - 0x130], r9w
    *(bytes<0>*)<sym> = 0xfedf;

    // 0x1409e575e: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0xa6;
    *(uint8_t*)0x7fff001fee26 = 0xea;
    *(uint8_t*)0x7fff001fee25 = 0x2f;
    *(uint8_t*)0x7fff001fee24 = 0xd1;
    *(uint32_t*)0x7fff001fee24 = 0xa6ea2fd1;

    // 0x1409e5772: cmp eax, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x14;

    // 0x1409e5790: cmp ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e57c9: mov qword ptr [rbp - 0x3e0], rdx
    *(uint8_t*)0x7fff001fea57 = 0x37;
    *(uint8_t*)0x7fff001fea56 = 0x79;
    *(uint8_t*)0x7fff001fea55 = 0xaf;
    *(uint8_t*)0x7fff001fea54 = 0x24;
    *(uint8_t*)0x7fff001fea53 = 0x93;
    *(uint8_t*)0x7fff001fea52 = 0x6b;
    *(uint8_t*)0x7fff001fea51 = 0x81;
    *(uint64_t*)0x7fff001fea50 = v14689;

    // 0x1409e57f8: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0xc8;
    *(uint8_t*)0x7fff001fea5e = 0x86;
    *(uint8_t*)0x7fff001fea5d = 0xd0;
    *(uint8_t*)0x7fff001fea5c = 0xda;
    *(uint8_t*)0x7fff001fea5b = 0x6c;
    *(uint8_t*)0x7fff001fea5a = 0xb4;
    *(uint8_t*)0x7fff001fea59 = 0x6a;
    *(uint64_t*)0x7fff001fea58 = v14758;

    // 0x1409e5842: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v14876;

    // 0x1409e584c: mov dword ptr [rbp - 0x1a0], edi
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1409e586c: mov qword ptr [rbp - 0x1c0], r9
    *(uint64_t*)0x7fff001fec70 = v14937;

    // 0x1409e5879: cmp bx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5883: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e588e: mov qword ptr [rbp - 0x298], r10
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v14912;

    // 0x1409e58ae: cmp dx, si
    *(bytes<0>*)<sym> = 0x120;

    // 0x1409e58c3: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e58ef: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x2ef;

    // 0x1409e58f8: mov dword ptr [rbp - 0xa0], r11d
    *(uint32_t*)0x7fff001fed90 = 0x2ef;

    // 0x1409e5902: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v14736;

    // 0x1409e590f: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v15197;

    // 0x1409e5923: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v15219;

    // 0x1409e5930: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x1409e593d: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1409e5950: mov dword ptr [rbp - 0x18], r8d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1409e5956: cmp word ptr [rbp - 0x1a0], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5966: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v14977;

    // 0x1409e5971: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e599f: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e59b5: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e59d9: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x2ef;

    // 0x1409e59f2: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1409e5a05: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5a17: cmp word ptr [rbp - 0xa0], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5a5c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15702;

    // 0x1409e5a6c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15724;

    // 0x1409e5a78: mov dword ptr [rbp - 0x324], edi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x1409e5a83: mov dword ptr [rbp - 0x32c], esi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x1409e5a8f: cmp word ptr [rbp - 0x2ac], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5aab: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5ac0: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5ad8: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5ae8: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5b04: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5b18: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x194;

    // 0x1409e5b44: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x19;
    *(uint8_t*)0x7fff001fee12 = 0x4b;
    *(uint8_t*)0x7fff001fee11 = 0xbd;
    *(uint32_t*)0x7fff001fee10 = 0x194bbd20;

    // 0x1409e5b58: cmp edx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x18;

    // 0x1409e5b73: cmp ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5be2: mov eax, eax
    *(bytes<0>*)<sym> = t660;

    // 0x1409e5bef: lea r11d, [rdi + r8]
    *(bytes<0>*)<sym> = t661;

    // 0x1409e5c11: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x7f;
    *(uint8_t*)0x7fff001fea64 = 0xff;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x1f;
    *(uint8_t*)0x7fff001fea61 = 0xec;
    *(uint64_t*)0x7fff001fea60 = v16247;

    // 0x1409e5c20: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16266;

    // 0x1409e5c27: mov edx, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x1409e5c2f: and edx, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x1409e5c31: and eax, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x1409e5c36: and ecx, 0x182
    *(bytes<0>*)<sym> = t664;

    // 0x1409e5c3c: add ecx, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x1409e5c3e: neg ecx
    *(bytes<0>*)<sym> = t666;

    // 0x1409e5c40: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x1409e5c44: add esi, 0x382
    *(bytes<0>*)<sym> = t668;

    // 0x1409e5c4a: lea edi, [r11 + 0x382]
    *(bytes<0>*)<sym> = t669;

    // 0x1409e5c56: and r11d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x1409e5c59: and edi, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1409e5c5b: and esi, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x1409e5c63: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v16221;

    // 0x1409e5c70: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16386;

    // 0x1409e5c7a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t672;
    *(uint8_t*)0x7fff001fedf6 = t673;
    *(uint8_t*)0x7fff001fedf5 = t674;
    *(uint8_t*)0x7fff001fedf4 = t675;
    *(uint8_t*)0x7fff001fedf3 = t676;
    *(uint8_t*)0x7fff001fedf2 = t677;
    *(uint8_t*)0x7fff001fedf1 = t678;
    *(uint64_t*)0x7fff001fedf0 = v16197;

    // 0x1409e5c7e: shr r8d, 0xa
    *(bytes<0>*)<sym> = t679;

    // 0x1409e5c85: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = t680;
    *(uint8_t*)0x7fff001feba6 = t681;
    *(uint8_t*)0x7fff001feba5 = t682;
    *(uint8_t*)0x7fff001feba4 = t683;
    *(uint8_t*)0x7fff001feba3 = t684;
    *(uint8_t*)0x7fff001feba2 = t685;
    *(uint8_t*)0x7fff001feba1 = t686;
    *(uint64_t*)0x7fff001feba0 = v16420;

    // 0x1409e5c8c: and r15d, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x1409e5c9a: mov ebx, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x1409e5c9c: shr ebx, 9
    *(bytes<0>*)<sym> = t689;

    // 0x1409e5c9f: mov dword ptr [rbp - 0x24c], ebx
    *(uint8_t*)0x7fff001febe7 = t690;
    *(uint8_t*)0x7fff001febe6 = t691;
    *(uint8_t*)0x7fff001febe5 = t692;
    *(uint8_t*)0x7fff001febe4 = t693;
    *(uint32_t*)0x7fff001febe4 = v16465;

    // 0x1409e5caa: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5cb2: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5cc1: and edx, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x1409e5ccc: and r12d, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x1409e5ccf: cmp di, r11w
    *(bytes<0>*)<sym> = t694;

    // 0x1409e5cdb: shr r11d, 9
    *(bytes<0>*)<sym> = t695;

    // 0x1409e5cdf: lea r14d, [r11 + rax*2]
    *(bytes<0>*)<sym> = t696;

    // 0x1409e5ce3: and r14d, 0x1cf
    *(bytes<0>*)<sym> = t697;

    // 0x1409e5ced: cmp si, di
    *(bytes<0>*)<sym> = t698;

    // 0x1409e5cf4: mov dword ptr [rbp - 0x70], r10d
    *(uint32_t*)0x7fff001fedc0 = t699;

    // 0x1409e5cf8: add r8d, 0x2e7
    *(bytes<0>*)<sym> = t700;

    // 0x1409e5d02: sub r8d, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x1409e5d05: sub r8d, r14d
    *(bytes<0>*)<sym> = t702;

    // 0x1409e5d0b: shl r8d, 0xa
    *(bytes<0>*)<sym> = t703;

    // 0x1409e5d0f: or r8d, esi
    *(bytes<0>*)<sym> = t704;

    // 0x1409e5d18: and eax, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x1409e5d1b: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = t706;
    *(uint8_t*)0x7fff001fed72 = t707;
    *(uint8_t*)0x7fff001fed71 = t708;
    *(uint32_t*)0x7fff001fed70 = v16677;

    // 0x1409e5d21: and edi, r10d
    *(bytes<0>*)<sym> = t709;

    // 0x1409e5d24: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = t710;
    *(uint8_t*)0x7fff001fedb2 = t711;
    *(uint8_t*)0x7fff001fedb1 = t712;
    *(uint32_t*)0x7fff001fedb0 = v16692;

    // 0x1409e5d34: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16711;

    // 0x1409e5d3f: mov esi, eax
    *(bytes<0>*)<sym> = t713;

    // 0x1409e5d41: shr esi, 0x14
    *(bytes<0>*)<sym> = t714;

    // 0x1409e5d47: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = t715;
    *(uint8_t*)0x7fff001feade = t716;
    *(uint8_t*)0x7fff001feadd = t717;
    *(uint8_t*)0x7fff001feadc = t718;
    *(uint8_t*)0x7fff001feadb = t719;
    *(uint8_t*)0x7fff001feada = t720;
    *(uint8_t*)0x7fff001fead9 = t721;
    *(uint64_t*)0x7fff001fead8 = v16737;

    // 0x1409e5d4e: and r11d, r10d
    *(bytes<0>*)<sym> = t722;

    // 0x1409e5d51: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = t723;
    *(uint8_t*)0x7fff001fedea = t724;
    *(uint8_t*)0x7fff001fede9 = t725;
    *(uint32_t*)0x7fff001fede8 = v16757;

    // 0x1409e5d63: mov r10d, eax
    *(bytes<0>*)<sym> = t713;

    // 0x1409e5d66: shr r10d, 0x13
    *(bytes<0>*)<sym> = t726;

    // 0x1409e5d6a: mov dword ptr [rbp - 0x258], r10d
    *(uint8_t*)0x7fff001febdb = t727;
    *(uint8_t*)0x7fff001febda = t728;
    *(uint8_t*)0x7fff001febd9 = t729;
    *(uint8_t*)0x7fff001febd8 = t730;
    *(uint32_t*)0x7fff001febd8 = v16791;

    // 0x1409e5d7a: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5d8a: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v16502;

    // 0x1409e5d9e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5dbd: and eax, edi
    *(bytes<0>*)<sym> = t722;

    // 0x1409e5dbf: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = t731;
    *(uint8_t*)0x7fff001fec8a = t732;
    *(uint8_t*)0x7fff001fec89 = t733;
    *(uint32_t*)0x7fff001fec88 = v16919;

    // 0x1409e5dca: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5de6: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5dfc: and eax, edi
    *(bytes<0>*)<sym> = t722;

    // 0x1409e5dfe: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = t734;
    *(uint8_t*)0x7fff001fec42 = t735;
    *(uint8_t*)0x7fff001fec41 = t736;
    *(uint32_t*)0x7fff001fec40 = v17031;

    // 0x1409e5e0a: cmp ax, r12w
    *(bytes<0>*)<sym> = t737;

    // 0x1409e5e16: shr r12d, 9
    *(bytes<0>*)<sym> = t738;

    // 0x1409e5e1a: lea r12d, [r12 + rsi*2]
    *(bytes<0>*)<sym> = t739;

    // 0x1409e5e1e: and r12d, 0x1ef
    *(bytes<0>*)<sym> = t740;

    // 0x1409e5e25: mov edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t699;

    // 0x1409e5e28: add r14d, edx
    *(bytes<0>*)<sym> = t741;

    // 0x1409e5e2b: neg r14d
    *(bytes<0>*)<sym> = t742;

    // 0x1409e5e31: test r14d, 0x3ff
    *(bytes<0>*)<sym> = t743;

    // 0x1409e5e3c: mov esi, r10d
    *(bytes<0>*)<sym> = t744;

    // 0x1409e5e3f: and esi, edx
    *(bytes<0>*)<sym> = t745;

    // 0x1409e5e43: cmp word ptr [rbp - 0x80], ax
    *(bytes<0>*)<sym> = t746;

    // 0x1409e5e4b: or esi, edi
    *(bytes<0>*)<sym> = t747;

    // 0x1409e5e4d: add r9d, 0x2f7
    *(bytes<0>*)<sym> = t748;

    // 0x1409e5e57: sub r9d, r12d
    *(bytes<0>*)<sym> = t749;

    // 0x1409e5e5a: sub r9d, esi
    *(bytes<0>*)<sym> = t750;

    // 0x1409e5e60: shl r9d, 0x14
    *(bytes<0>*)<sym> = t751;

    // 0x1409e5e69: and r8d, ebx
    *(bytes<0>*)<sym> = t752;

    // 0x1409e5e6c: or r8d, r9d
    *(bytes<0>*)<sym> = t753;

    // 0x1409e5e74: and edx, eax
    *(bytes<0>*)<sym> = t754;

    // 0x1409e5e76: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = t755;
    *(uint8_t*)0x7fff001fed52 = t756;
    *(uint8_t*)0x7fff001fed51 = t757;
    *(uint32_t*)0x7fff001fed50 = v17217;

    // 0x1409e5e7c: and r14d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x1409e5e88: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17244;

    // 0x1409e5e93: mov eax, r9d
    *(bytes<0>*)<sym> = t759;

    // 0x1409e5e96: shr eax, 0x1e
    *(bytes<0>*)<sym> = t760;

    // 0x1409e5e99: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t761;
    *(uint8_t*)0x7fff001fedb6 = t762;
    *(uint8_t*)0x7fff001fedb5 = t763;
    *(uint8_t*)0x7fff001fedb4 = t764;
    *(uint8_t*)0x7fff001fedb3 = t765;
    *(uint8_t*)0x7fff001fedb2 = t766;
    *(uint8_t*)0x7fff001fedb1 = t767;
    *(uint64_t*)0x7fff001fedb0 = v17268;

    // 0x1409e5ea2: mov dword ptr [rbp - 0x320], eax
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x1409e5ea8: mov ebx, r9d
    *(bytes<0>*)<sym> = t759;

    // 0x1409e5eab: shr ebx, 0x1d
    *(bytes<0>*)<sym> = t768;

    // 0x1409e5eae: mov dword ptr [rbp - 0x328], ebx
    *(uint8_t*)0x7fff001feb0b = t769;
    *(uint8_t*)0x7fff001feb0a = t770;
    *(uint8_t*)0x7fff001feb09 = t771;
    *(uint8_t*)0x7fff001feb08 = t772;
    *(uint32_t*)0x7fff001feb08 = v17305;

    // 0x1409e5ec0: cmp word ptr [rbp - 0x48], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5ede: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5ef5: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5f10: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5f22: add esi, r12d
    *(bytes<0>*)<sym> = t773;

    // 0x1409e5f2c: shr edx, 9
    *(bytes<0>*)<sym> = t774;

    // 0x1409e5f2f: neg esi
    *(bytes<0>*)<sym> = t775;

    // 0x1409e5f31: test esi, 0x3ff
    *(bytes<0>*)<sym> = t776;

    // 0x1409e5f43: cmp r14w, si
    *(bytes<0>*)<sym> = t777;

    // 0x1409e5f53: cmp si, r10w
    *(bytes<0>*)<sym> = t778;

    // 0x1409e5f6a: movzx eax, al
    *(bytes<0>*)<sym> = t779;
    *(bytes<0>*)<sym> = t780;

    // 0x1409e5f6d: shl eax, 0x1e
    *(bytes<0>*)<sym> = t781;

    // 0x1409e5f75: and r8d, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x1409e5f78: or r8d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x1409e5fb6: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e5fc2: mov qword ptr [rbp - 0x428], rsi
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x17;
    *(uint64_t*)0x7fff001fea08 = v17692;

    // 0x1409e5fd0: mov dword ptr [rbp - 0x34c], eax
    *(uint8_t*)0x7fff001feae7 = 0x5f;
    *(uint8_t*)0x7fff001feae6 = 0x69;
    *(uint8_t*)0x7fff001feae5 = 0xbc;
    *(uint8_t*)0x7fff001feae4 = 0x6d;
    *(uint32_t*)0x7fff001feae4 = 0x5f69bc6d;

    // 0x1409e5fd6: sub eax, r8d
    *(bytes<0>*)<sym> = t784;

    // 0x1409e5fe7: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = t785;
    *(uint8_t*)0x7fff001feaf6 = t786;
    *(uint8_t*)0x7fff001feaf5 = t787;
    *(uint8_t*)0x7fff001feaf4 = t788;
    *(uint32_t*)0x7fff001feaf4 = v17610;

    // 0x1409e600f: mov qword ptr [rbp - 0x430], rcx
    *(uint8_t*)0x7fff001fea07 = 0xff;
    *(uint8_t*)0x7fff001fea06 = 0xff;
    *(uint8_t*)0x7fff001fea05 = 0xff;
    *(uint8_t*)0x7fff001fea04 = 0xff;
    *(uint8_t*)0x7fff001fea03 = 0xff;
    *(uint8_t*)0x7fff001fea02 = 0xff;
    *(uint8_t*)0x7fff001fea01 = 0xf9;
    *(uint64_t*)0x7fff001fea00 = v17777;

    // 0x1409e6047: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1409e6069: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e60a6: mov qword ptr [rbp - 0x3c8], rdi
    *(uint8_t*)0x7fff001fea6f = 0xff;
    *(uint8_t*)0x7fff001fea6e = 0xff;
    *(uint8_t*)0x7fff001fea6d = 0xff;
    *(uint8_t*)0x7fff001fea6c = 0xff;
    *(uint8_t*)0x7fff001fea6b = 0xff;
    *(uint8_t*)0x7fff001fea6a = 0xff;
    *(uint8_t*)0x7fff001fea69 = 0xfc;
    *(uint64_t*)0x7fff001fea68 = v17952;

    // 0x1409e60d1: mov qword ptr [rbp - 0x3c0], r13
    *(uint8_t*)0x7fff001fea77 = 0xd6;
    *(uint8_t*)0x7fff001fea76 = 0xd3;
    *(uint8_t*)0x7fff001fea75 = 0x4;
    *(uint8_t*)0x7fff001fea74 = 0x83;
    *(uint8_t*)0x7fff001fea73 = 0xb8;
    *(uint8_t*)0x7fff001fea72 = 0xf1;
    *(uint8_t*)0x7fff001fea71 = 0xdd;
    *(uint64_t*)0x7fff001fea70 = v18029;

    // 0x1409e6124: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x1;
    *(uint8_t*)0x7fff001fea7b = 0x40;
    *(uint8_t*)0x7fff001fea7a = 0x1b;
    *(uint8_t*)0x7fff001fea79 = 0xd;
    *(uint64_t*)0x7fff001fea78 = v18108;

    // 0x1409e6136: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x24;

    // 0x1409e614a: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6160: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0x37;
    *(uint8_t*)0x7fff001fead6 = 0x79;
    *(uint8_t*)0x7fff001fead5 = 0xaf;
    *(uint8_t*)0x7fff001fead4 = 0x24;
    *(uint8_t*)0x7fff001fead3 = 0x93;
    *(uint8_t*)0x7fff001fead2 = 0x6b;
    *(uint8_t*)0x7fff001fead1 = 0x82;
    *(uint64_t*)0x7fff001fead0 = v18213;

    // 0x1409e61b2: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v18333;

    // 0x1409e61cf: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v18372;

    // 0x1409e6209: add eax, r14d
    *(bytes<0>*)<sym> = t789;

    // 0x1409e6210: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v18484;

    // 0x1409e622b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v18543;

    // 0x1409e6249: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v18598;

    // 0x1409e625f: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t790;

    // 0x1409e6266: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = t791;
    *(uint8_t*)0x7fff001fedee = t792;
    *(uint8_t*)0x7fff001feded = t793;
    *(uint8_t*)0x7fff001fedec = t794;
    *(uint32_t*)0x7fff001fedec = v18467;

    // 0x1409e626d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t795;
    *(uint8_t*)0x7fff001fedc6 = t796;
    *(uint8_t*)0x7fff001fedc5 = t797;
    *(uint8_t*)0x7fff001fedc4 = t798;
    *(uint8_t*)0x7fff001fedc3 = t791;
    *(uint8_t*)0x7fff001fedc2 = t792;
    *(uint8_t*)0x7fff001fedc1 = t793;
    *(uint64_t*)0x7fff001fedc0 = v18656;

    // 0x1409e6271: and eax, edx
    *(bytes<0>*)<sym> = t799;

    // 0x1409e6273: add eax, eax
    *(bytes<0>*)<sym> = t800;

    // 0x1409e6275: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = t801;
    *(uint8_t*)0x7fff001fedea = t802;
    *(uint8_t*)0x7fff001fede9 = t803;
    *(uint32_t*)0x7fff001fede8 = v18630;

    // 0x1409e6279: sub r8d, eax
    *(bytes<0>*)<sym> = t804;

    // 0x1409e627c: mov qword ptr [rbp - 0x2a0], r8
    *(uint8_t*)0x7fff001feb97 = t805;
    *(uint8_t*)0x7fff001feb96 = t806;
    *(uint8_t*)0x7fff001feb95 = t807;
    *(uint8_t*)0x7fff001feb94 = t808;
    *(uint8_t*)0x7fff001feb93 = t809;
    *(uint8_t*)0x7fff001feb92 = t810;
    *(uint8_t*)0x7fff001feb91 = t811;
    *(uint64_t*)0x7fff001feb90 = v18694;

    // 0x1409e62a1: mov qword ptr [rbp - 0x218], r15
    *(uint64_t*)0x7fff001fec18 = v18713;

    // 0x1409e6391: mov r12d, r11d
    *(bytes<0>*)<sym> = t812;

    // 0x1409e63aa: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v19192;

    // 0x1409e63d3: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0xc8;
    *(uint8_t*)0x7fff001fea86 = 0x86;
    *(uint8_t*)0x7fff001fea85 = 0xd0;
    *(uint8_t*)0x7fff001fea84 = 0xda;
    *(uint8_t*)0x7fff001fea83 = 0x6c;
    *(uint8_t*)0x7fff001fea82 = 0xb4;
    *(uint8_t*)0x7fff001fea81 = 0x6a;
    *(uint64_t*)0x7fff001fea80 = v19229;

    // 0x1409e63df: and dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1409e63ee: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v19260;

    // 0x1409e6404: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19292;

    // 0x1409e640b: and dword ptr [rbp - 0x198], eax
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1409e641a: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19324;

    // 0x1409e6430: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v19356;

    // 0x1409e6446: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19388;

    // 0x1409e644d: and dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t813;
    *(uint8_t*)0x7fff001fedea = t814;
    *(uint8_t*)0x7fff001fede9 = t815;
    *(uint32_t*)0x7fff001fede8 = t816;

    // 0x1409e6450: and dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = t817;
    *(uint8_t*)0x7fff001fedee = t818;
    *(uint8_t*)0x7fff001feded = t819;
    *(uint8_t*)0x7fff001fedec = t820;
    *(uint32_t*)0x7fff001fedec = t821;

    // 0x1409e6457: and edx, eax
    *(bytes<0>*)<sym> = t821;

    // 0x1409e6459: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t822;
    *(uint8_t*)0x7fff001fedc6 = t823;
    *(uint8_t*)0x7fff001fedc5 = t824;
    *(uint8_t*)0x7fff001fedc4 = t825;
    *(uint8_t*)0x7fff001fedc3 = t826;
    *(uint8_t*)0x7fff001fedc2 = t827;
    *(uint8_t*)0x7fff001fedc1 = t828;
    *(uint64_t*)0x7fff001fedc0 = v19433;

    // 0x1409e6464: and edx, eax
    *(bytes<0>*)<sym> = t829;

    // 0x1409e6466: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t830;
    *(uint8_t*)0x7fff001fec1e = t831;
    *(uint8_t*)0x7fff001fec1d = t832;
    *(uint8_t*)0x7fff001fec1c = t833;
    *(uint8_t*)0x7fff001fec1b = t834;
    *(uint8_t*)0x7fff001fec1a = t835;
    *(uint8_t*)0x7fff001fec19 = t836;
    *(uint64_t*)0x7fff001fec18 = v19454;

    // 0x1409e64f8: mov byte ptr [rbp - 0xc4], r12b
    *(uint8_t*)0x7fff001fed6c = t837;
    *(uint8_t*)0x7fff001fed6c = t837;

    // 0x1409e6513: mov qword ptr [rbp - 0x2d0], r11
    *(uint8_t*)0x7fff001feb67 = t838;
    *(uint8_t*)0x7fff001feb66 = t839;
    *(uint8_t*)0x7fff001feb65 = t840;
    *(uint8_t*)0x7fff001feb64 = t841;
    *(uint8_t*)0x7fff001feb63 = t842;
    *(uint8_t*)0x7fff001feb62 = t843;
    *(uint8_t*)0x7fff001feb61 = t844;
    *(uint64_t*)0x7fff001feb60 = v19166;

    // 0x1409e651a: mov edx, r11d
    *(bytes<0>*)<sym> = t845;

    // 0x1409e652e: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = t846;
    *(uint8_t*)0x7fff001fee2b = t846;

    // 0x1409e653f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v19716;

    // 0x1409e6550: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v19744;

    // 0x1409e6572: cmp al, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6587: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v19830;

    // 0x1409e658f: shr edx, 0x1f
    *(bytes<0>*)<sym> = t847;

    // 0x1409e6592: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t848;
    *(uint8_t*)0x7fff001fedf6 = t849;
    *(uint8_t*)0x7fff001fedf5 = t850;
    *(uint8_t*)0x7fff001fedf4 = t851;
    *(uint8_t*)0x7fff001fedf3 = t852;
    *(uint8_t*)0x7fff001fedf2 = t853;
    *(uint8_t*)0x7fff001fedf1 = t854;
    *(uint64_t*)0x7fff001fedf0 = v19852;

    // 0x1409e6596: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e659d: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e65a6: cmp byte ptr [rbp - 0x208], sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e65b4: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e65ea: cmp byte ptr [rbp - 0x144], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e65f4: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19989;

    // 0x1409e65ff: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e662b: cmp byte ptr [rbp - 0x148], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e663f: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e668f: cmp byte ptr [rbp - 0x244], dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e669d: cmp byte ptr [rbp - 0x1a8], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e66d8: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v20225;

    // 0x1409e66e9: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20385;

    // 0x1409e66ed: cmp byte ptr [rbp - 0x168], dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e67b0: cmp r10b, bl
    *(bytes<0>*)<sym> = t837;

    // 0x1409e67ef: lea esi, [r9 - 1]
    *(bytes<0>*)<sym> = t855;

    // 0x1409e6800: cmp r10b, al
    *(bytes<0>*)<sym> = t856;

    // 0x1409e6809: cmp sil, al
    *(bytes<0>*)<sym> = t857;

    // 0x1409e680c: mov edx, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1409e680e: mov ecx, r14d
    *(bytes<0>*)<sym> = t859;

    // 0x1409e6818: cmp dil, 5
    *(bytes<0>*)<sym> = t860;

    // 0x1409e6828: mov edx, r9d
    *(bytes<0>*)<sym> = t861;

    // 0x1409e6834: cmp sil, dl
    *(bytes<0>*)<sym> = t862;

    // 0x1409e683e: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t863;

    // 0x1409e684b: mov esi, eax
    *(bytes<0>*)<sym> = t864;

    // 0x1409e6850: mov ebx, esi
    *(bytes<0>*)<sym> = t865;

    // 0x1409e685c: mov r8d, esi
    *(bytes<0>*)<sym> = t866;

    // 0x1409e686a: cmp dil, sil
    *(bytes<0>*)<sym> = t867;

    // 0x1409e6880: test cl, 5
    *(bytes<0>*)<sym> = t868;

    // 0x1409e688b: cmp al, dl
    *(bytes<0>*)<sym> = t869;

    // 0x1409e689e: and edx, eax
    *(bytes<0>*)<sym> = t870;

    // 0x1409e68a0: add edx, edx
    *(bytes<0>*)<sym> = t871;

    // 0x1409e68a7: add eax, esi
    *(bytes<0>*)<sym> = t872;

    // 0x1409e68ab: sub eax, edx
    *(bytes<0>*)<sym> = t873;

    // 0x1409e68c6: mov byte ptr [rbp - 5], r8b
    *(uint8_t*)0x7fff001fee2b = t874;
    *(uint8_t*)0x7fff001fee2b = t874;

    // 0x1409e68cf: and edi, ecx
    *(bytes<0>*)<sym> = t875;

    // 0x1409e68d1: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = t876;
    *(uint8_t*)0x7fff001fed6e = t877;
    *(uint8_t*)0x7fff001fed6d = t878;
    *(uint8_t*)0x7fff001fed6c = t879;
    *(uint32_t*)0x7fff001fed6c = v21277;

    // 0x1409e68d7: and eax, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x1409e68d9: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t881;
    *(uint8_t*)0x7fff001fed6a = t882;
    *(uint8_t*)0x7fff001fed69 = t883;
    *(uint32_t*)0x7fff001fed68 = v21292;

    // 0x1409e68fa: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v21309;

    // 0x1409e6916: mov dword ptr [rbp - 0x190], edx
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1409e692a: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v21235;

    // 0x1409e6942: cmp word ptr [rbp - 0x154], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6959: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t684;
    *(uint8_t*)0x7fff001fedf2 = t685;
    *(uint8_t*)0x7fff001fedf1 = t686;
    *(uint32_t*)0x7fff001fedf0 = v16419;

    // 0x1409e696b: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6975: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e697f: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21477;

    // 0x1409e6995: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e699b: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1409e69cd: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint64_t*)0x7fff001fec28 = v21573;

    // 0x1409e69d7: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e69f1: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e69f8: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1409e69ff: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6a06: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21653;

    // 0x1409e6a0d: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v21458;

    // 0x1409e6a55: mov qword ptr [rbp - 0x2c8], r13
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint64_t*)0x7fff001feb68 = v21757;

    // 0x1409e6a6b: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6a72: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1409e6a7a: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6a81: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21818;

    // 0x1409e6ac1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v21916;

    // 0x1409e6ada: mov qword ptr [rbp - 0x2c0], r12
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21965;

    // 0x1409e6aea: cmp cx, word ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t884;

    // 0x1409e6af1: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = t885;

    // 0x1409e6af9: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6aff: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22024;

    // 0x1409e6b09: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v21412;

    // 0x1409e6b38: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v21545;

    // 0x1409e6b48: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21705;

    // 0x1409e6b59: mov qword ptr [rbp - 0x198], r13
    *(uint64_t*)0x7fff001fec98 = v21904;

    // 0x1409e6b82: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22198;

    // 0x1409e6b9e: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v22247;

    // 0x1409e6ba7: mov edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t816;

    // 0x1409e6baa: cmp word ptr [rbp - 0x260], dx
    *(bytes<0>*)<sym> = t886;

    // 0x1409e6bb4: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = t887;

    // 0x1409e6bbc: mov edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t821;

    // 0x1409e6bbf: cmp word ptr [rbp - 0x70], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6bc6: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1409e6c39: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1409e6c4a: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22484;

    // 0x1409e6c62: add edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t888;

    // 0x1409e6c90: mov ecx, dword ptr [rbp - 0x1b0]
    *(bytes<0>*)<sym> = t885;

    // 0x1409e6c96: add edx, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x1409e6ca1: add edx, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t890;

    // 0x1409e6cb2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t891;
    *(uint8_t*)0x7fff001fed4e = t892;
    *(uint8_t*)0x7fff001fed4d = t893;
    *(uint8_t*)0x7fff001fed4c = t894;
    *(uint8_t*)0x7fff001fed4b = t895;
    *(uint8_t*)0x7fff001fed4a = t896;
    *(uint8_t*)0x7fff001fed49 = t897;
    *(uint64_t*)0x7fff001fed48 = v22658;

    // 0x1409e6cc0: and ebx, edx
    *(bytes<0>*)<sym> = t898;

    // 0x1409e6cc2: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = t899;
    *(uint8_t*)0x7fff001fed66 = t900;
    *(uint8_t*)0x7fff001fed65 = t901;
    *(uint8_t*)0x7fff001fed64 = t902;
    *(uint32_t*)0x7fff001fed64 = v22681;

    // 0x1409e6cca: mov ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t816;

    // 0x1409e6ccd: cmp word ptr [rbp - 0x218], bx
    *(bytes<0>*)<sym> = t903;

    // 0x1409e6cd7: mov ebx, edx
    *(bytes<0>*)<sym> = t904;

    // 0x1409e6cd9: mov dword ptr [rbp - 0x15c], edx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = t905;
    *(uint32_t*)0x7fff001fecd4 = t904;

    // 0x1409e6d0b: add r12d, ecx
    *(bytes<0>*)<sym> = t906;

    // 0x1409e6d1c: shr ecx, 9
    *(bytes<0>*)<sym> = t907;

    // 0x1409e6d28: lea edx, [rcx + r12*2]
    *(bytes<0>*)<sym> = t908;

    // 0x1409e6d2c: and edx, dword ptr [rbp - 0x1d4]
    *(bytes<0>*)<sym> = t909;

    // 0x1409e6d32: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = t910;
    *(uint8_t*)0x7fff001febfa = t911;
    *(uint8_t*)0x7fff001febf9 = t912;
    *(uint8_t*)0x7fff001febf8 = t913;
    *(uint32_t*)0x7fff001febf8 = v22872;

    // 0x1409e6d3f: sub esi, ebx
    *(bytes<0>*)<sym> = t914;

    // 0x1409e6d46: and edi, eax
    *(bytes<0>*)<sym> = t915;

    // 0x1409e6d48: mov dword ptr [rbp - 0x104], edi
    *(uint8_t*)0x7fff001fed2f = t916;
    *(uint8_t*)0x7fff001fed2e = t917;
    *(uint8_t*)0x7fff001fed2d = t918;
    *(uint8_t*)0x7fff001fed2c = t919;
    *(uint32_t*)0x7fff001fed2c = v22900;

    // 0x1409e6d51: mov dword ptr [rbp - 0x234], r9d
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1409e6d5b: and ecx, eax
    *(bytes<0>*)<sym> = t915;

    // 0x1409e6d5d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t920;
    *(uint8_t*)0x7fff001fec9e = t921;
    *(uint8_t*)0x7fff001fec9d = t922;
    *(uint8_t*)0x7fff001fec9c = t923;
    *(uint8_t*)0x7fff001fec9b = t924;
    *(uint8_t*)0x7fff001fec9a = t925;
    *(uint8_t*)0x7fff001fec99 = t926;
    *(uint64_t*)0x7fff001fec98 = v22933;

    // 0x1409e6d64: sub esi, edx
    *(bytes<0>*)<sym> = t927;

    // 0x1409e6d68: and ecx, eax
    *(bytes<0>*)<sym> = t928;

    // 0x1409e6d6a: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = t929;
    *(uint8_t*)0x7fff001fea8e = t930;
    *(uint8_t*)0x7fff001fea8d = t931;
    *(uint8_t*)0x7fff001fea8c = t932;
    *(uint8_t*)0x7fff001fea8b = t933;
    *(uint8_t*)0x7fff001fea8a = t934;
    *(uint8_t*)0x7fff001fea89 = t935;
    *(uint64_t*)0x7fff001fea88 = v22963;

    // 0x1409e6d7e: cmp bx, ax
    *(bytes<0>*)<sym> = t936;

    // 0x1409e6d83: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t937;
    *(uint8_t*)0x7fff001fed4e = t938;
    *(uint8_t*)0x7fff001fed4d = t939;
    *(uint8_t*)0x7fff001fed4c = t940;
    *(uint8_t*)0x7fff001fed4b = t941;
    *(uint8_t*)0x7fff001fed4a = t942;
    *(uint8_t*)0x7fff001fed49 = t943;
    *(uint64_t*)0x7fff001fed48 = v22952;

    // 0x1409e6d96: cmp dx, bx
    *(bytes<0>*)<sym> = t944;

    // 0x1409e6d9d: mov dword ptr [rbp - 0x1e0], edi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = t945;

    // 0x1409e6da3: shr eax, 9
    *(bytes<0>*)<sym> = t946;

    // 0x1409e6da6: lea esi, [rax + rsi*2]
    *(bytes<0>*)<sym> = t947;

    // 0x1409e6da9: mov dword ptr [rbp - 0x260], esi
    *(uint8_t*)0x7fff001febd3 = t948;
    *(uint8_t*)0x7fff001febd2 = t949;
    *(uint8_t*)0x7fff001febd1 = t950;
    *(uint8_t*)0x7fff001febd0 = t951;
    *(uint32_t*)0x7fff001febd0 = v23048;

    // 0x1409e6daf: and esi, 0x17
    *(bytes<0>*)<sym> = t952;

    // 0x1409e6db4: mov dword ptr [rbp - 0x314], esi
    *(uint8_t*)0x7fff001feb1f = t953;
    *(uint8_t*)0x7fff001feb1e = t954;
    *(uint8_t*)0x7fff001feb1d = t955;
    *(uint8_t*)0x7fff001feb1c = t956;
    *(uint32_t*)0x7fff001feb1c = v23058;

    // 0x1409e6dbf: add ecx, esi
    *(bytes<0>*)<sym> = t957;

    // 0x1409e6dc3: sub ecx, edi
    *(bytes<0>*)<sym> = t958;

    // 0x1409e6dc5: sub ecx, ebx
    *(bytes<0>*)<sym> = t959;

    // 0x1409e6dc9: shl ecx, 0xa
    *(bytes<0>*)<sym> = t960;

    // 0x1409e6dcc: or ecx, edx
    *(bytes<0>*)<sym> = t961;

    // 0x1409e6dce: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t962;
    *(uint8_t*)0x7fff001fee1e = t963;
    *(uint8_t*)0x7fff001fee1d = t964;
    *(uint8_t*)0x7fff001fee1c = t965;
    *(uint8_t*)0x7fff001fee1b = t966;
    *(uint8_t*)0x7fff001fee1a = t967;
    *(uint8_t*)0x7fff001fee19 = t968;
    *(uint64_t*)0x7fff001fee18 = v23117;

    // 0x1409e6de3: and eax, ecx
    *(bytes<0>*)<sym> = t969;

    // 0x1409e6de5: mov dword ptr [rbp - 0x30c], eax
    *(uint8_t*)0x7fff001feb27 = t970;
    *(uint8_t*)0x7fff001feb26 = t971;
    *(uint8_t*)0x7fff001feb25 = t972;
    *(uint8_t*)0x7fff001feb24 = t973;
    *(uint32_t*)0x7fff001feb24 = v23153;

    // 0x1409e6deb: and esi, ecx
    *(bytes<0>*)<sym> = t974;

    // 0x1409e6df3: mov dword ptr [rbp - 0x310], esi
    *(uint8_t*)0x7fff001feb23 = t975;
    *(uint8_t*)0x7fff001feb22 = t976;
    *(uint8_t*)0x7fff001feb21 = t977;
    *(uint8_t*)0x7fff001feb20 = t978;
    *(uint32_t*)0x7fff001feb20 = v23168;

    // 0x1409e6e03: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23187;

    // 0x1409e6e45: cmp word ptr [rbp - 0x1a0], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6e50: mov dword ptr [rbp - 0x2d0], ebx
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x1409e6e60: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6e71: mov dword ptr [rbp - 0x244], r8d
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint32_t*)0x7fff001febec = 0x1;

    // 0x1409e6e81: mov dword ptr [rbp - 0x90], r9d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1409e6e98: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6ea0: mov dword ptr [rbp - 0x248], edi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x1409e6ea8: test dword ptr [rbp - 0x158], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6eb5: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1409e6ec8: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6ed0: mov dword ptr [rbp - 0x158], edi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1409e6ed8: test dword ptr [rbp - 0x154], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6ee5: mov dword ptr [rbp - 0x2d8], ebx
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x1;

    // 0x1409e6efa: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1409e6f10: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t979;
    *(uint8_t*)0x7fff001fed06 = t980;
    *(uint8_t*)0x7fff001fed05 = t981;
    *(uint8_t*)0x7fff001fed04 = t982;
    *(uint8_t*)0x7fff001fed03 = t719;
    *(uint8_t*)0x7fff001fed02 = t720;
    *(uint8_t*)0x7fff001fed01 = t721;
    *(uint64_t*)0x7fff001fed00 = v23507;

    // 0x1409e6f1e: add r9d, eax
    *(bytes<0>*)<sym> = t983;

    // 0x1409e6f21: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t984;
    *(uint8_t*)0x7fff001fede6 = t985;
    *(uint8_t*)0x7fff001fede5 = t986;
    *(uint8_t*)0x7fff001fede4 = t987;
    *(uint8_t*)0x7fff001fede3 = t988;
    *(uint8_t*)0x7fff001fede2 = t989;
    *(uint8_t*)0x7fff001fede1 = t990;
    *(uint64_t*)0x7fff001fede0 = v23531;

    // 0x1409e6f2f: cmp r11w, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6f3b: mov dword ptr [rbp - 0xc4], r8d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1409e6f50: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6f61: mov dword ptr [rbp - 0x150], r9d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x1409e6f6e: mov dword ptr [rbp - 0x44], r9d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1409e6f75: test dword ptr [rbp - 0x144], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6f83: mov dword ptr [rbp - 0x254], r8d
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint32_t*)0x7fff001febdc = 0x1;

    // 0x1409e6f96: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e6fa1: mov dword ptr [rbp - 0x144], r8d
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1409e6fd0: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v23726;

    // 0x1409e6fe0: mov dword ptr [rbp - 0x78], r9d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1409e6fec: mov dword ptr [rbp - 0x40], r8d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1409e7000: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e700a: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint32_t*)0x7fff001fecdc = 0x1;

    // 0x1409e701d: cmp si, word ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e7028: mov dword ptr [rbp - 0x318], r8d
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x1409e7040: mov dword ptr [rbp - 0x1d4], ebx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1409e7056: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v23753;

    // 0x1409e706e: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v23937;

    // 0x1409e7078: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1409e7084: mov dword ptr [rbp - 0x2fc], r10d
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x1409e708e: mov dword ptr [rbp - 0x308], r14d
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x1409e7098: mov dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1409e70a2: cmp si, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e70ad: mov dword ptr [rbp - 0x208], r8d
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1409e70b7: test dword ptr [rbp - 0x14c], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e70c5: mov dword ptr [rbp - 0x2c8], r9d
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x1;

    // 0x1409e70e7: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e70f8: mov dword ptr [rbp - 0x250], r15d
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x1;
    *(uint32_t*)0x7fff001febe0 = 0x1;

    // 0x1409e710f: cmp si, word ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e711a: mov dword ptr [rbp - 0x24c], r8d
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x1409e7124: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1409e712d: cmp si, word ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e7138: mov dword ptr [rbp - 0x240], r8d
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1409e7142: test dword ptr [rbp - 0x148], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e7150: mov dword ptr [rbp - 0x31c], r8d
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x1;
    *(uint32_t*)0x7fff001feb14 = 0x1;

    // 0x1409e7195: mov qword ptr [rbp - 0x278], r11
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v24072;

    // 0x1409e71ac: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v24311;

    // 0x1409e71c9: mov dword ptr [rbp - 0x2f4], eax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x1409e71d2: mov dword ptr [rbp - 0x304], r11d
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x1409e71dd: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1409e71e7: mov r11d, dword ptr [rbp - 0x1b0]
    *(bytes<0>*)<sym> = t885;

    // 0x1409e71ee: add eax, r11d
    *(bytes<0>*)<sym> = t991;

    // 0x1409e71f1: test eax, 0x3ff
    *(bytes<0>*)<sym> = t992;

    // 0x1409e7200: mov dword ptr [rbp - 0x14c], r8d
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = t993;
    *(uint32_t*)0x7fff001fece4 = t994;

    // 0x1409e7207: mov edx, r8d
    *(bytes<0>*)<sym> = t994;

    // 0x1409e720a: and edx, r11d
    *(bytes<0>*)<sym> = t995;

    // 0x1409e7216: cmp si, word ptr [rbp - 0x104]
    *(bytes<0>*)<sym> = t996;

    // 0x1409e7220: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = t997;

    // 0x1409e7226: or edx, eax
    *(bytes<0>*)<sym> = t998;

    // 0x1409e7228: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = t999;
    *(uint8_t*)0x7fff001fedce = t1000;
    *(uint8_t*)0x7fff001fedcd = t1001;
    *(uint8_t*)0x7fff001fedcc = t1002;
    *(uint32_t*)0x7fff001fedcc = v24463;

    // 0x1409e722d: cmp si, word ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e723a: mov dword ptr [rbp - 0x2c0], eax
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x1409e7242: test dword ptr [rbp - 0x23c], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409e724f: mov dword ptr [rbp - 0x23c], eax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint32_t*)0x7fff001febf4 = 0x1;
```
