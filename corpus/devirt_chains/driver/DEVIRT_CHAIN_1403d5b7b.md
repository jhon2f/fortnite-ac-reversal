# Devirtualized pseudocode — chain driver_1403d5b7b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5b7b` |
| seed | `0x97e93342e1ebc1a` |
| insns_emulated | `1859` |
| expected_insns | `1798` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140418ce3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1622 |
| raw mem_writes | 1902 |
| stmts after lifting | 3524 |
| constant-only writes before fold | 2147 |
| constant-only writes after fold  | 2147 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1405 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3767 - v3644)
    t2 = (v3769 - v3760)
    t3 = (v3785 + v3777)
    t4 = (v3934 - v3644)
    t5 = (v3936 - v3927)
    t6 = (v3952 + v3944)
    t7 = (v6019 ^ v6015)
    t8 = (v6021 * v6015)
    t9 = (v6032 >> 0x3c)
   t10 = (v6041 >> 0x20)
   t11 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
   t12 = (v6050 ^ v6028)
   t13 = (v6091 * v6015)
   t14 = (v6104 ^ v6102)
   t15 = (v6108 * v6102)
   t16 = (v6119 >> 0x3c)
   t17 = (v6128 >> 0x20)
   t18 = (v6130 >> (zext<64>(extract<7:0>(v6121)) & 0x3f))
   t19 = (v6137 ^ v6115)
   t20 = (v6144 * v6102)
   t21 = (v6098 ^ v6151)
   t22 = (v6164 ^ v6162)
   t23 = (v6166 * v6162)
   t24 = (v6177 >> 0x3c)
   t25 = (v6186 >> 0x20)
   t26 = (v6188 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
   t27 = (v6202 ^ v6155)
   t28 = (v6195 ^ v6173)
   t29 = (v6211 * v6162)
   t30 = (v6218 ^ v6151)
   t31 = (v6229 ^ v6222)
   t32 = (v6231 | v6204)
   t33 = concat(0x0, ((v6271 == 1) ? 0x1 : 0x0))
   t34 = (v6277 ^ v6275)
   t35 = (v6279 * v6275)
   t36 = (v6290 >> 0x3c)
   t37 = (v6299 >> 0x20)
   t38 = (v6301 >> (zext<64>(extract<7:0>(v6292)) & 0x3f))
   t39 = (v6308 ^ v6286)
   t40 = (v6322 * v6275)
   t41 = (v6329 ^ v6151)
   t42 = concat(0x0, ((v6355 == 1) ? 0x1 : 0x0))
   t43 = (v6106 ^ v6359)
   t44 = (v6361 * v6359)
   t45 = (v6372 >> 0x3c)
   t46 = (v6381 >> 0x20)
   t47 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
   t48 = (v6390 ^ v6368)
   t49 = (v6419 * v6359)
   t50 = (v6426 ^ v6151)
   t51 = (v6430 - v5539)
   t52 = (v6437 - v5561)
   t53 = (v6477 + v6469)
   t54 = (v7287 - v7248)
   t55 = (v7311 - v7301)
   t56 = (v7493 + v7539)
   t57 = zext<?>(v7564)
   t58 = zext<?>(v7567)
   t59 = zext<?>(v7575)
   t60 = zext<?>(v7586)
   t61 = zext<?>(v7591)
   t62 = zext<?>(v7599)
   t63 = zext<?>(v7608)
   t64 = zext<?>(v7611)
   t65 = zext<?>(v7620)
   t66 = (v7628 >> 0x15)
   t67 = concat(0x0, ((v7646 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v7656)
   t69 = zext<?>(v7659)
   t70 = zext<?>(v7667)
   t71 = zext<?>(v7675)
   t72 = zext<?>(v7678)
   t73 = concat(0x0, (((~(v7695) & ~(v7699)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v7703)
   t75 = zext<?>(v7706)
   t76 = zext<?>(v7724)
   t77 = zext<?>(v7729)
   t78 = zext<?>(v7738)
   t79 = (v7739 << 0x15)
   t80 = (v7621 | v7751)
   t81 = zext<?>(v7765)
   t82 = zext<?>(v7773)
   t83 = (v7781 >> 0x2a)
   t84 = concat(0x0, ((v7802 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v7806)
   t86 = zext<?>(v7809)
   t87 = concat(0x0, ((v7826 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v7834)
   t89 = zext<?>(v7846)
   t90 = zext<?>(v7856)
   t91 = zext<?>(v7864)
   t92 = zext<?>(v7867)
   t93 = zext<?>(v7875)
   t94 = zext<?>(v7883)
   t95 = zext<?>(v7898)
   t96 = zext<?>(v7907)
   t97 = zext<?>(v7923)
   t98 = zext<?>(v7932)
   t99 = concat(0x0, ((v7953 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7957)
  t101 = zext<?>(v7960)
  t102 = concat(0x0, (((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7987)
  t104 = zext<?>(v7996)
  t105 = zext<?>(v8004)
  t106 = zext<?>(v8012)
  t107 = zext<?>(v8020)
  t108 = zext<?>(v8023)
  t109 = zext<?>(v8033)
  t110 = zext<?>(v8038)
  t111 = zext<?>(v8047)
  t112 = (v8048 << 0x2a)
  t113 = (v7758 & v8065)
  t114 = (v8067 | v8058)
  t115 = (v7539 >> 0x3f)
  t116 = zext<?>(v8090)
  t117 = zext<?>(v8093)
  t118 = zext<?>(v8101)
  t119 = concat(extract<63:8>(v8102), (extract<7:0>(v8081) ^ extract<7:0>(v8093)))
  t120 = concat(extract<63:8>(v8081), (extract<7:0>(v8081) & extract<7:0>(v8093)))
  t121 = concat(extract<63:8>(v8081), ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093))))
  t122 = zext<?>(v8127)
  t123 = zext<?>(v8137)
  t124 = zext<?>(v8145)
  t125 = zext<?>(v8153)
  t126 = concat(extract<63:8>(v7988), (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v8173)
  t128 = concat(extract<63:8>(v8174), (extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))))
  t129 = concat(extract<63:8>(v8174), ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0)))
  t130 = concat(0x1fcc, ((v8199 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v7802 == 1) ? 0x1 : 0x0) & v7719))
  t132 = zext<?>(v8214)
  t133 = concat(extract<63:8>(v8215), (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719)))
  t134 = concat(0x0, ((v8229 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))))
  t136 = concat(0x0, ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v7908), (((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v7908), ((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))))
  t139 = concat(extract<63:8>(v7908), (((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))) ^ ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0))))
  t140 = concat(extract<63:8>(v8138), (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v7953 == 1) ? 0x1 : 0x0) & v7920))
  t142 = concat(0x0, ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920)))
  t143 = zext<?>(v8295)
  t144 = zext<?>(v8304)
  t145 = concat(extract<63:8>(v8305), ((v8318 == 1) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v8305), (((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))))
  t147 = ((extract<0:0>((v8074 >> 0x3f)) == 0) ? v8074 : (v8074 & (v8074 - 0x8000000000000000)))
  t148 = (v8332 - v8334)
  t149 = (v8336 + v8330)
  t150 = concat(extract<63:8>(v8305), ((((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))) | (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0)))
  t151 = concat(extract<63:8>(v8305), (((((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))) | (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0)) ^ (((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))) ^ ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0)))))
  t152 = zext<?>(v8367)
  t153 = (v8368 << 0x3f)
  t154 = (v8344 + v8370)
  t155 = (v8410 + v8387)
  t156 = zext<?>(v8443)
  t157 = zext<?>(v8446)
  t158 = zext<?>(v8454)
  t159 = zext<?>(v8462)
  t160 = zext<?>(v8465)
  t161 = zext<?>(v8475)
  t162 = zext<?>(v8483)
  t163 = (v8491 >> 0x14)
  t164 = zext<?>(v8502)
  t165 = zext<?>(v8505)
  t166 = zext<?>(v8513)
  t167 = zext<?>(v8521)
  t168 = zext<?>(v8524)
  t169 = zext<?>(v8532)
  t170 = zext<?>(v8540)
  t171 = zext<?>(v8548)
  t172 = zext<?>(v8553)
  t173 = zext<?>(v8561)
  t174 = zext<?>(v8569)
  t175 = zext<?>(v8585)
  t176 = zext<?>(v8596)
  t177 = zext<?>(v8604)
  t178 = zext<?>(v8616)
  t179 = zext<?>(v8619)
  t180 = zext<?>(v8631)
  t181 = zext<?>(v8642)
  t182 = zext<?>(v8650)
  t183 = zext<?>(v8660)
  t184 = zext<?>(v8668)
  t185 = (v8676 >> 0x15)
  t186 = concat(0x0, (((~(v8694) & ~(v8698)) == 1) ? 0x1 : 0x0))
  t187 = (v8713 >> 0x28)
  t188 = zext<?>(v8722)
  t189 = zext<?>(v8725)
  t190 = zext<?>(v8733)
  t191 = zext<?>(v8743)
  t192 = zext<?>(v8751)
  t193 = zext<?>(v8759)
  t194 = zext<?>(v8767)
  t195 = zext<?>(v8775)
  t196 = zext<?>(v8783)
  t197 = zext<?>(v8791)
  t198 = concat(0x0, (((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v8824)
  t200 = zext<?>(v8833)
  t201 = zext<?>(v8841)
  t202 = zext<?>(v8849)
  t203 = zext<?>(v8861)
  t204 = zext<?>(v8871)
  t205 = zext<?>(v8874)
  t206 = zext<?>(v8879)
  t207 = concat(0x0, (((~(v8896) & ~(v8900)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8911)
  t209 = zext<?>(v8919)
  t210 = zext<?>(v8928)
  t211 = (v8929 << 0x15)
  t212 = (v8669 | v8939)
  t213 = zext<?>(v8955)
  t214 = (v8963 >> 0x2a)
  t215 = concat(0x0, ((v8984 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v8995)
  t217 = concat(0x0, (((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v9020)
  t219 = zext<?>(v9028)
  t220 = (v9036 >> 0x3c)
  t221 = zext<?>(v9045)
  t222 = zext<?>(v9053)
  t223 = zext<?>(v9061)
  t224 = zext<?>(v9069)
  t225 = zext<?>(v9080)
  t226 = concat(0x0, (((~(v9097) & ~(v9101)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v9113)
  t228 = zext<?>(v9124)
  t229 = zext<?>(v9132)
  t230 = zext<?>(v9142)
  t231 = zext<?>(v9145)
  t232 = zext<?>(v9155)
  t233 = zext<?>(v9165)
  t234 = concat(0x0, (((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, ((v9221 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v9225)
  t237 = zext<?>(v9228)
  t238 = zext<?>(v9236)
  t239 = zext<?>(v9244)
  t240 = zext<?>(v9253)
  t241 = (v9254 << 0x2a)
  t242 = (v8946 & v9271)
  t243 = (v9273 | v9264)
  t244 = (v9287 >> 0x3f)
  t245 = zext<?>(v9296)
  t246 = zext<?>(v9304)
  t247 = concat(extract<63:8>(v9305), (extract<7:0>(v9289) ^ extract<7:0>(v9296)))
  t248 = concat(extract<63:8>(v9289), (extract<7:0>(v9289) & extract<7:0>(v9296)))
  t249 = concat(extract<63:8>(v9289), ((extract<7:0>(v9289) & extract<7:0>(v9296)) ^ (extract<7:0>(v9289) ^ extract<7:0>(v9296))))
  t250 = zext<?>(v9328)
  t251 = concat(extract<63:8>(v9297), (((~(v9338) & ~(v9342)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v9363)
  t253 = concat(extract<63:8>(v9364), (((v8984 == 1) ? 0x1 : 0x0) & v8710))
  t254 = concat(0x0, ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710)))
  t255 = concat(extract<63:8>(v9364), ((v9385 == 1) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v9364), (((v9385 == 1) ? 0x1 : 0x0) & ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710))))
  t257 = concat(extract<63:8>(v9364), ((((v9385 == 1) ? 0x1 : 0x0) & ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710))) | (((~(v9338) & ~(v9342)) == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v9364), (((((v9385 == 1) ? 0x1 : 0x0) & ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710))) | (((~(v9338) & ~(v9342)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v9289) & extract<7:0>(v9296)) ^ (extract<7:0>(v9289) ^ extract<7:0>(v9296)))))
  t259 = concat(extract<63:8>(v9166), (((~(v9412) & ~(v9416)) == 1) ? 0x1 : 0x0))
  t260 = concat(0x0, (((v9221 == 1) ? 0x1 : 0x0) & v8908))
  t261 = concat(0x0, ((((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0) | (((v9221 == 1) ? 0x1 : 0x0) & v8908)))
  t262 = concat(0x0, ((v9439 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((v9439 == 1) ? 0x1 : 0x0) & ((((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0) | (((v9221 == 1) ? 0x1 : 0x0) & v8908))))
  t264 = concat(0x0, ((((v9439 == 1) ? 0x1 : 0x0) & ((((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0) | (((v9221 == 1) ? 0x1 : 0x0) & v8908))) | (((~(v9412) & ~(v9416)) == 1) ? 0x1 : 0x0)))
  t265 = concat(0x0, (((((v9439 == 1) ? 0x1 : 0x0) & ((((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0) | (((v9221 == 1) ? 0x1 : 0x0) & v8908))) | (((~(v9412) & ~(v9416)) == 1) ? 0x1 : 0x0)) ^ (((((v9385 == 1) ? 0x1 : 0x0) & ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710))) | (((~(v9338) & ~(v9342)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v9289) & extract<7:0>(v9296)) ^ (extract<7:0>(v9289) ^ extract<7:0>(v9296))))))
  t266 = zext<?>(v9465)
  t267 = (v9466 << 0x3f)
  t268 = ((extract<0:0>((v9280 >> 0x3f)) == 0) ? v9280 : (v9280 & (v9280 - 0x8000000000000000)))
  t269 = (v9476 - v9478)
  t270 = (v9480 + v9468)
  t271 = (v9508 + v7493)
  t272 = (v9953 - v9518)
  t273 = (v9518 + v10015)
  t274 = zext<?>(v10046)
  t275 = (v10374 + v10366)
  t276 = (v10390 - v10384)
  t277 = (v10406 + v10356)
  t278 = (v10452 + v10444)
  t279 = zext<?>(v10746)
  t280 = zext<?>(v10807)
  t281 = zext<?>(v10898)
  t282 = zext<?>(v10959)
  t283 = zext<?>(v10990)
  t284 = zext<?>(v11021)
  t285 = zext<?>(v11202)
  t286 = zext<?>(v11293)
  t287 = zext<?>(v11354)
  t288 = (v11954 ^ v11952)
  t289 = (v11956 * v11952)
  t290 = (v11967 >> 0x3c)
  t291 = (v11976 >> 0x20)
  t292 = (v11978 >> (zext<64>(extract<7:0>(v11969)) & 0x3f))
  t293 = (v11985 ^ v11963)
  t294 = (v12000 * v11952)
  t295 = (v12013 ^ v12011)
  t296 = (v12015 * v12011)
  t297 = (v12026 >> 0x3c)
  t298 = (v12035 >> 0x20)
  t299 = (v12037 >> (zext<64>(extract<7:0>(v12028)) & 0x3f))
  t300 = (v12044 ^ v12022)
  t301 = (v12051 * v12011)
  t302 = (v12058 ^ v12007)
  t303 = (v12069 ^ v12062)
  t304 = (v12080 ^ v12078)
  t305 = (v12082 * v12078)
  t306 = (v12093 >> 0x3c)
  t307 = (v12102 >> 0x20)
  t308 = (v12104 >> (zext<64>(extract<7:0>(v12095)) & 0x3f))
  t309 = (v12111 ^ v12089)
  t310 = (v12122 * v12078)
  t311 = (v12129 ^ v12007)
  t312 = (v12140 ^ v12133)
  t313 = (v12142 | v12071)
  t314 = concat(extract<63:8>(v12071), ((v12154 == 1) ? 0x1 : 0x0))
  t315 = (v12160 ^ v12158)
  t316 = (v12162 * v12158)
  t317 = (v12173 >> 0x3c)
  t318 = (v12182 >> 0x20)
  t319 = (v12184 >> (zext<64>(extract<7:0>(v12175)) & 0x3f))
  t320 = (v12191 ^ v12169)
  t321 = (v12205 * v12158)
  t322 = (v12212 ^ v12007)
  t323 = concat(0x0, ((v12238 == 1) ? 0x1 : 0x0))
  t324 = (v11939 ^ v12244)
  t325 = (v12246 * v12244)
  t326 = (v12257 >> 0x3c)
  t327 = (v12266 >> 0x20)
  t328 = (v12268 >> (zext<64>(extract<7:0>(v12259)) & 0x3f))
  t329 = (v12275 ^ v12253)
  t330 = (v12289 * v12244)
  t331 = (v12296 ^ v12007)
  t332 = (v12307 + v12300)
  t333 = (v12333 + v12325)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v2986)
  t419 = extract<55:48>(v2986)
  t420 = extract<47:40>(v2986)
  t421 = extract<39:32>(v2986)
  t422 = extract<31:24>(v2986)
  t423 = extract<23:16>(v2986)
  t424 = extract<15:8>(v2986)
  t425 = extract<63:56>(v2999)
  t426 = extract<55:48>(v2999)
  t427 = extract<47:40>(v2999)
  t428 = extract<39:32>(v2999)
  t429 = extract<31:24>(v2999)
  t430 = extract<23:16>(v2999)
  t431 = extract<15:8>(v2999)
  t432 = extract<63:56>(v3012)
  t433 = extract<55:48>(v3012)
  t434 = extract<47:40>(v3012)
  t435 = extract<39:32>(v3012)
  t436 = extract<31:24>(v3012)
  t437 = extract<23:16>(v3012)
  t438 = extract<15:8>(v3012)
  t439 = extract<63:56>(v3038)
  t440 = extract<55:48>(v3038)
  t441 = extract<47:40>(v3038)
  t442 = extract<39:32>(v3038)
  t443 = extract<31:24>(v3038)
  t444 = extract<23:16>(v3038)
  t445 = extract<15:8>(v3038)
  t446 = extract<63:56>(v3051)
  t447 = extract<55:48>(v3051)
  t448 = extract<47:40>(v3051)
  t449 = extract<39:32>(v3051)
  t450 = extract<31:24>(v3051)
  t451 = extract<23:16>(v3051)
  t452 = extract<15:8>(v3051)
  t453 = extract<63:56>(v3064)
  t454 = extract<55:48>(v3064)
  t455 = extract<47:40>(v3064)
  t456 = extract<39:32>(v3064)
  t457 = extract<31:24>(v3064)
  t458 = extract<23:16>(v3064)
  t459 = extract<15:8>(v3064)
  t460 = (v6333 - v6340)
  t461 = extract<63:56>(v7549)
  t462 = extract<55:48>(v7549)
  t463 = extract<47:40>(v7549)
  t464 = extract<39:32>(v7549)
  t465 = extract<31:24>(v7549)
  t466 = extract<23:16>(v7549)
  t467 = extract<15:8>(v7549)
  t468 = extract<31:0>(v7539)
  t469 = (v7564 & 0xb8634)
  t470 = (v7567 + v7567)
  t471 = extract<31:0>((v7539 + v7584))
  t472 = (v7586 & 0x1fffff)
  t473 = -(v7575)
  t474 = extract<31:0>((v7539 + v7600))
  t475 = (v7608 + 0x1b8634)
  t476 = (v7611 & 0x1fffff)
  t477 = (v7591 - 0x1b8634)
  t478 = (v7656 >> 0x14)
  t479 = (v7659 & 0x1)
  t480 = extract<31:0>((v7668 + (v7630 * 0x2)))
  t481 = (v7675 & 0xb935d)
  t482 = (v7620 - v7591)
  t483 = extract<31:0>(v7701)
  t484 = extract<31:0>((v7654 + v7630))
  t485 = extract<31:0>((v7707 + v7722))
  t486 = (v7724 - v7678)
  t487 = (v7729 - v7703)
  t488 = (v7724 & 0x1fffff)
  t489 = (v7738 & 0x1fffff)
  t490 = (v7706 & 0x1fffff)
  t491 = extract<31:0>(v7804)
  t492 = (v7806 & extract<31:0>(v7709))
  t493 = (v7765 - 0x15c9ae)
  t494 = extract<31:0>(v7832)
  t495 = ((v7826 == 1) ? 0x1 : 0x0)
  t496 = (extract<31:0>(v7844) << 0x9)
  t497 = (v7846 & 0x1ffffe00)
  t498 = extract<31:0>((v7783 + v7857))
  t499 = (v7856 & extract<31:0>(v7783))
  t500 = (v7809 | v7834)
  t501 = (v7846 & 0x1ffe00)
  t502 = extract<31:24>(v7883)
  t503 = extract<23:16>(v7883)
  t504 = extract<15:8>(v7883)
  t505 = extract<7:0>(v7883)
  t506 = (v7875 + v7864)
  t507 = (v7898 - v7867)
  t508 = (v7678 + v7703)
  t509 = -(v7923)
  t510 = (v7932 & 0x1fffff)
  t511 = extract<31:0>(v7955)
  t512 = (v7957 & v7703)
  t513 = (v7773 - v7765)
  t514 = (v7864 - v7867)
  t515 = (v7960 | extract<31:0>(v7983))
  t516 = (extract<31:0>(v7630) >> 0x14)
  t517 = (v8004 & 0x1)
  t518 = extract<31:0>((v8013 + (v7988 * 0x2)))
  t519 = (v8020 & 0x1f994b)
  t520 = extract<31:0>((v7908 + v8031))
  t521 = (v8033 - v7996)
  t522 = (v8038 - v8023)
  t523 = extract<31:0>(v8088)
  t524 = (v8090 >> 0xc)
  t525 = extract<31:0>(v8081)
  t526 = (v7864 & 0x1fffff)
  t527 = (v7987 & 0x1fffff)
  t528 = (v8033 & 0x1fffff)
  t529 = (v8047 & 0x1fffff)
  t530 = (v7883 - v8127)
  t531 = (v8137 >> 0x14)
  t532 = (v8145 - 0x1fcca5)
  t533 = (v7907 & 0x1fffff)
  t534 = (v8137 - v8127)
  t535 = (v8153 - v8145)
  t536 = (v8023 + v7996)
  t537 = -(v8295)
  t538 = (v8304 & 0x1fffff)
  t539 = (((((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))) | (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0)) ^ (((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))) ^ ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0))))
  t540 = zext<?>(v8366)
  t541 = extract<63:56>(v8420)
  t542 = extract<55:48>(v8420)
  t543 = extract<47:40>(v8420)
  t544 = extract<39:32>(v8420)
  t545 = extract<31:24>(v8420)
  t546 = extract<23:16>(v8420)
  t547 = extract<15:8>(v8420)
  t548 = extract<31:0>(v8441)
  t549 = (v8443 & 0x3ff)
  t550 = (v8446 << 0x6)
  t551 = (v8462 << 0x6)
  t552 = (v8465 & 0xf0000)
  t553 = (v8475 | v8454)
  t554 = extract<31:0>(v8495)
  t555 = (v8502 & 0x3ff)
  t556 = (v8505 << 0x6)
  t557 = (v8521 << 0x6)
  t558 = (v8524 & 0xf0000)
  t559 = (v8532 | v8513)
  t560 = extract<31:0>(v8493)
  t561 = (v8548 >> 0xe)
  t562 = (v8553 & 0x3f)
  t563 = (v8561 | v8540)
  t564 = (v8483 - v8454)
  t565 = (v8569 + zext<?>(v8579))
  t566 = (v8585 << 0x14)
  t567 = (v8596 | v8483)
  t568 = extract<31:0>((v8605 + v8614))
  t569 = (v8604 & extract<31:0>(v8614))
  t570 = (v8616 - v8619)
  t571 = (v8585 & 0xfffff)
  t572 = (v8604 & 0x1fffc0)
  t573 = (v8616 & 0x1fffff)
  t574 = (v8631 & 0x1fffff)
  t575 = (v8650 - v8660)
  t576 = extract<31:0>(v8715)
  t577 = (v8722 << 0x6)
  t578 = (v8725 & 0xf0000)
  t579 = (v8642 >> 0x1)
  t580 = (0x3ff & extract<31:0>(v8715))
  t581 = (v8751 << 0x6)
  t582 = (v8733 | v8759)
  t583 = (extract<31:0>(v8495) >> 0xe)
  t584 = (v8775 & 0x3f)
  t585 = (v8783 | v8767)
  t586 = (v8513 - v8540)
  t587 = (v8642 - v8540)
  t588 = ((extract<31:0>(v8814) + v8791) + zext<?>(v8818))
  t589 = (0xfffff & v8824)
  t590 = (v8824 << 0x13)
  t591 = (v8841 | v8743)
  t592 = (v8849 & 0x1fffff)
  t593 = extract<31:0>((v8869 + v8678))
  t594 = extract<31:0>((v8872 + v8850))
  t595 = (v8874 & 0x1fffff)
  t596 = (v8668 - v8660)
  t597 = extract<31:0>(v8902)
  t598 = (v8849 & extract<31:0>(v8678))
  t599 = (v8911 + extract<31:0>(v8902))
  t600 = (v8874 - v8919)
  t601 = (v8928 & 0x1fffff)
  t602 = (v8871 & 0x1fffff)
  t603 = extract<31:0>(v8986)
  t604 = (extract<31:0>(v8986) & extract<31:0>(v8869))
  t605 = (v8861 - v8879)
  t606 = (extract<31:0>(v8715) >> 0xe)
  t607 = (v9020 & 0x3f)
  t608 = (extract<31:0>(v9038) << 0x6)
  t609 = (v9045 | v9028)
  t610 = (v8995 | extract<31:0>(v9018))
  t611 = (v9061 + extract<31:0>(v8965))
  t612 = (v8833 >> 0x2)
  t613 = (v8759 - v8767)
  t614 = (v8833 - v8767)
  t615 = ((extract<31:0>(v9103) + v9053) + zext<?>(v9107))
  t616 = (v9113 << 0x12)
  t617 = (v9124 | v9080)
  t618 = extract<31:0>((v9070 + v9133))
  t619 = (v9132 & extract<31:0>(v8965))
  t620 = (v9132 & 0x1fffff)
  t621 = (v9142 & 0x1fffff)
  t622 = (v8955 - v8879)
  t623 = (v8919 & 0x1fffff)
  t624 = extract<31:0>(v9223)
  t625 = (v9225 & extract<31:0>(v8902))
  t626 = (v9228 | extract<31:0>(v9207))
  t627 = (v9236 + v9145)
  t628 = (v9142 - v9244)
  t629 = (v9113 >> 0x3)
  t630 = extract<31:0>(v9289)
  t631 = (v9253 & 0x1fffff)
  t632 = (v9155 - v9165)
  t633 = (v9069 & 0x1fffff)
  t634 = (v9328 - v9165)
  t635 = (v9244 & 0x1fffff)
  t636 = (((((v9439 == 1) ? 0x1 : 0x0) & ((((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0) | (((v9221 == 1) ? 0x1 : 0x0) & v8908))) | (((~(v9412) & ~(v9416)) == 1) ? 0x1 : 0x0)) ^ (((((v9385 == 1) ? 0x1 : 0x0) & ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710))) | (((~(v9338) & ~(v9342)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v9289) & extract<7:0>(v9296)) ^ (extract<7:0>(v9289) ^ extract<7:0>(v9296)))))
  t637 = zext<?>(v9464)
  t638 = extract<63:56>(v9899)
  t639 = extract<55:48>(v9899)
  t640 = extract<47:40>(v9899)
  t641 = extract<39:32>(v9899)
  t642 = extract<31:24>(v9899)
  t643 = extract<23:16>(v9899)
  t644 = extract<15:8>(v9899)
  t645 = extract<63:56>(v9500)
  t646 = extract<55:48>(v9500)
  t647 = extract<47:40>(v9500)
  t648 = extract<39:32>(v9500)
  t649 = extract<31:24>(v9500)
  t650 = extract<23:16>(v9500)
  t651 = extract<15:8>(v9500)
  t652 = extract<63:56>(v10025)
  t653 = extract<55:48>(v10025)
  t654 = extract<47:40>(v10025)
  t655 = extract<39:32>(v10025)
  t656 = extract<31:24>(v10025)
  t657 = extract<23:16>(v10025)
  t658 = extract<15:8>(v10025)
  t659 = extract<31:0>(v10044)
  t660 = extract<63:56>(v10462)
  t661 = extract<55:48>(v10462)
  t662 = extract<47:40>(v10462)
  t663 = extract<39:32>(v10462)
  t664 = extract<31:24>(v10462)
  t665 = extract<23:16>(v10462)
  t666 = extract<15:8>(v10462)
  t667 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10471, v10472, v10473, v10474, v10475, v10476, v10477, v10478)
  t668 = concat(v10434, v10435, v10436, v10437, v10438, v10439, v10440, v10441, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t669 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t670 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t671 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v10291, v10292, v10293, v10294, v10295, v10296, v10297, v10298)
  t672 = concat(v10034, v10035, v10036, v10037, v10038, v10039, v10040, v10041, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t673 = concat(v9913, v9914, v9915, v9916, v9917, v9918, v9919, v9920, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t674 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t675 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9902, v9903, v9904, v9905, v9906, v9907, v9908, v9909)
  t676 = (v12216 - v12223)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413f7cb1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413477c6: mov rbp, rsp
    rbp = v2770;

    // 0x1413477d0: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1413477d8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1413477e7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14134781e: mov r8, rax
    r8 = v2818;

    // 0x14134785e: sub rdx, rsi
    rdx = v2907;

    // 0x14134786b: add rcx, rsi
    rcx = v2934;

    // 0x14134786e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14134787d: add rcx, rdx
    rcx = v2953;

    // 0x141347880: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14134788c: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141347895: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1413478a4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413478b3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1413478bf: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1413478ce: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141347913: sub rdx, rsi
    rdx = v3117;

    // 0x141347919: add rcx, rsi
    rcx = v3133;

    // 0x141347920: add rcx, rdx
    rcx = v3141;

    // 0x141347939: or r13, rdi
    r13 = v3079;

    // 0x141347946: mov rsi, r13
    rsi = v3183;

    // 0x141347949: xor rsi, rdx
    rsi = v3190;

    // 0x141347950: mov rcx, rsi
    rcx = v3201;

    // 0x141347957: mov rax, rsi
    rax = v3201;

    // 0x14134795e: shr rax, cl
    rax = v3216;

    // 0x141347972: mov rsi, r13
    rsi = v3183;

    // 0x141347975: xor rsi, rdx
    rsi = v3241;

    // 0x14134797c: mov rcx, rsi
    rcx = v3252;

    // 0x141347983: mov r8, rsi
    r8 = v3252;

    // 0x1413479d3: mov r9, r13
    r9 = v3183;

    // 0x1413479d6: xor r9, r8
    r9 = v3351;

    // 0x1413479dd: mov rcx, r9
    rcx = v3362;

    // 0x1413479e4: mov r10, r9
    r10 = v3362;

    // 0x1413479eb: shr r10, cl
    r10 = v3377;

    // 0x141347a1c: mov r10, r13
    r10 = v3183;

    // 0x141347a1f: xor r10, r9
    r10 = v3449;

    // 0x141347a26: mov rcx, r10
    rcx = v3460;

    // 0x141347a2d: mov rbx, r10
    rbx = v3460;

    // 0x141347a71: or rcx, qword ptr [rbp - 0xd0]
    rcx = v3548;

    // 0x141347a7c: imul r11, rcx
    r11 = v3311;

    // 0x141347a80: mov r10, qword ptr [rbp - 0x40]
    r10 = v2899;

    // 0x141347a8a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x141347a9b: add rdx, rsi
    rdx = v3611;

    // 0x141347aa5: mov rax, rcx
    rax = v3601;

    // 0x141347aa8: mov r12, rcx
    r12 = v3601;

    // 0x141347ac5: mov r11, rax
    r11 = v3648;

    // 0x141347b11: sub rcx, rax
    rcx = v3732;

    // 0x141347b2e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3012;

    // 0x141347b35: sub rsi, r12
    rsi = t1;

    // 0x141347b38: sub rsi, rcx
    rsi = t2;

    // 0x141347b45: add rdi, rsi
    rdi = t3;

    // 0x141347b5c: add rsi, rdi
    rsi = v3805;

    // 0x141347b5f: add rax, r8
    rax = v3646;

    // 0x141347b9f: sub rcx, rax
    rcx = v3899;

    // 0x141347bbc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3051;

    // 0x141347bc3: sub rsi, r12
    rsi = t4;

    // 0x141347bc6: sub rsi, rcx
    rsi = t5;

    // 0x141347bd3: add rdi, rsi
    rdi = t6;

    // 0x141347bea: add rsi, rdi
    rsi = v3972;

    // 0x141347bed: add rax, r8
    rax = v3646;

    // 0x141347c2e: sub rdx, rax
    rdx = v4066;

    // 0x141347c7f: add rsi, rdi
    rsi = v4140;

    // 0x141347c82: add rax, r8
    rax = v3646;

    // 0x141347c9a: mov rax, r10
    rax = v3583;

    // 0x141347cb3: mov rsi, r9
    rsi = v3706;

    // 0x141347cbd: imul rcx, rax
    rcx = v4204;

    // 0x141347ce1: mov r9, r15
    r9 = v2807;

    // 0x141347cf4: mov r15, qword ptr [rbp - 0x38]
    r15 = v2895;

    // 0x141347d09: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3025;

    // 0x141347d19: sub rax, rcx
    rax = v4327;

    // 0x141347d2c: add r14, rcx
    r14 = v4353;

    // 0x141347d33: add r14, rdx
    r14 = v4361;

    // 0x141347d36: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2794;

    // 0x141347d3d: mov rsi, rdi
    rsi = v4381;

    // 0x141347d4e: mov rax, rsi
    rax = v4385;

    // 0x141347d54: mov r10, rax
    r10 = v4396;

    // 0x141347d59: mov rax, r9
    rax = v4274;

    // 0x141347d95: mov rdi, rdx
    rdi = v4462;

    // 0x141347d98: add rax, r10
    rax = v4401;

    // 0x141347db5: mov rsi, rax
    rsi = v4468;

    // 0x141347dbb: add rsi, rsi
    rsi = v4497;

    // 0x141347dbe: add rcx, rax
    rcx = v4493;

    // 0x141347dc1: mov rdx, rcx
    rdx = v4512;

    // 0x141347dc4: sub rcx, rsi
    rcx = v4512;

    // 0x141347dca: mov rsi, rax
    rsi = v4468;

    // 0x141347de0: mov r10, rax
    r10 = v4468;

    // 0x141347e36: sub rbx, r10
    rbx = v4710;

    // 0x141347e5a: mov r9, qword ptr [rbp - 8]
    r9 = v3706;

    // 0x141347e62: add r10, rcx
    r10 = v4738;

    // 0x141347e65: add r10, rax
    r10 = v4759;

    // 0x141347e72: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4274;

    // 0x141347e79: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2899;

    // 0x141347e7d: mov rcx, rbx
    rcx = v4790;

    // 0x141347ea7: sub rcx, rdx
    rcx = v4833;

    // 0x141347eba: add r8, rdx
    r8 = v4859;

    // 0x141347ec1: add r8, rsi
    r8 = v4867;

    // 0x141347ed5: mov rdx, rbx
    rdx = v4790;

    // 0x141347eff: sub rdx, rcx
    rdx = v4948;

    // 0x141347f12: add rax, rcx
    rax = v4974;

    // 0x141347f19: mov r12, r9
    r12 = v4757;

    // 0x141347f1c: add rax, rsi
    rax = v4982;

    // 0x141347f44: mov r11, rax
    r11 = v5034;

    // 0x141347f79: xor r13, rdi
    r13 = v5082;

    // 0x141347f80: mov rcx, r13
    rcx = v5091;

    // 0x141347f87: mov rsi, r13
    rsi = v5091;

    // 0x141347f8e: shr rsi, cl
    rsi = v5106;

    // 0x141347f9e: mov rax, qword ptr [rbp - 0x10]
    rax = v3079;

    // 0x141347fa2: mov r9, rax
    r9 = v5129;

    // 0x141347fa5: xor r9, r8
    r9 = v5127;

    // 0x141347fac: mov rcx, r9
    rcx = v5140;

    // 0x141347fb3: mov rdx, r9
    rdx = v5140;

    // 0x141347fd6: mov r9, rax
    r9 = v5129;

    // 0x141347fd9: xor r9, r8
    r9 = v5191;

    // 0x141347fe0: mov rcx, r9
    rcx = v5202;

    // 0x141347fe7: mov rdi, r9
    rdi = v5202;

    // 0x141347fee: shr rdi, cl
    rdi = v5217;

    // 0x141348008: mov r9, rax
    r9 = v5129;

    // 0x14134800b: xor r9, r8
    r9 = v5257;

    // 0x141348012: mov rcx, r9
    rcx = v5268;

    // 0x141348019: mov rbx, r9
    rbx = v5268;

    // 0x141348051: mov r9, rax
    r9 = v5129;

    // 0x141348054: xor r9, rdi
    r9 = v5334;

    // 0x14134805b: mov rcx, r9
    rcx = v5345;

    // 0x141348062: mov rbx, r9
    rbx = v5345;

    // 0x1413480a1: mov r9, rax
    r9 = v5129;

    // 0x1413480a4: xor r9, r8
    r9 = v5432;

    // 0x1413480ab: mov rcx, r9
    rcx = v5443;

    // 0x1413480b2: mov rbx, r9
    rbx = v5443;

    // 0x1413480b9: shr rbx, cl
    rbx = v5458;

    // 0x1413480f3: add r15, rsi
    r15 = v5173;

    // 0x141348103: imul rax, qword ptr [rbp - 0x78]
    rax = v5549;

    // 0x141348108: mov rbx, rax
    rbx = v5557;

    // 0x141348115: mov rax, qword ptr [rbp - 0xb8]
    rax = v2794;

    // 0x14134811c: mov rdx, rax
    rdx = v5565;

    // 0x14134811f: xor rdx, r8
    rdx = v5563;

    // 0x141348126: mov rcx, rdx
    rcx = v5576;

    // 0x14134812d: mov rsi, rdx
    rsi = v5576;

    // 0x141348144: mov r10, rax
    r10 = v5565;

    // 0x141348147: xor r10, r9
    r10 = v5612;

    // 0x14134814e: mov rcx, r10
    rcx = v5623;

    // 0x141348155: mov rdx, r10
    rdx = v5623;

    // 0x141348177: mov r9, rax
    r9 = v5565;

    // 0x14134817a: mov r11, rax
    r11 = v5565;

    // 0x14134817d: xor r9, r8
    r9 = v5674;

    // 0x141348184: mov rcx, r9
    rcx = v5687;

    // 0x14134818b: mov r10, r9
    r10 = v5687;

    // 0x1413481b9: mov rax, qword ptr [rbp - 0x48]
    rax = v4274;

    // 0x1413481bd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2895;

    // 0x1413481cb: mov r13, rbx
    r13 = v5561;

    // 0x1413481fa: mov r14, r11
    r14 = v5678;

    // 0x1413481fd: mov r8, r11
    r8 = v5678;

    // 0x141348200: xor r8, rsi
    r8 = v5823;

    // 0x141348207: mov rcx, r8
    rcx = v5836;

    // 0x14134820e: mov r11, r8
    r11 = v5836;

    // 0x14134821f: mov rsi, rdi
    rsi = v5754;

    // 0x141348248: mov r11, r14
    r11 = v5825;

    // 0x14134824b: xor r11, r8
    r11 = v5913;

    // 0x141348252: mov rcx, r11
    rcx = v5924;

    // 0x141348259: mov rsi, r11
    rsi = v5924;

    // 0x141348265: mov r9, rax
    r9 = v5953;

    // 0x14134827c: sub rsi, r10
    rsi = v5999;

    // 0x141348289: mov rax, qword ptr [rbp - 0x80]
    rax = v3038;

    // 0x14134828d: mov r11, rax
    r11 = v6017;

    // 0x141348290: xor r11, r8
    r11 = t7;

    // 0x141348293: imul r11, r8
    r11 = t8;

    // 0x141348297: mov rcx, r11
    rcx = v6028;

    // 0x14134829a: shr rcx, 0x3c
    rcx = t9;

    // 0x14134829e: mov r14, r11
    r14 = v6028;

    // 0x1413482a1: shr r14, 0x20
    r14 = t10;

    // 0x1413482a5: shr r14, cl
    r14 = t11;

    // 0x1413482c7: sub rbx, r9
    rbx = v6073;

    // 0x1413482cd: xor r14, r11
    r14 = t12;

    // 0x1413482d0: imul r14, r8
    r14 = t13;

    // 0x1413482de: mov r12, rax
    r12 = v6017;

    // 0x1413482e1: mov rsi, rax
    rsi = v6017;

    // 0x1413482e4: xor r12, r11
    r12 = t14;

    // 0x1413482e7: imul r12, r11
    r12 = t15;

    // 0x1413482eb: mov rcx, r12
    rcx = v6115;

    // 0x1413482ee: shr rcx, 0x3c
    rcx = t16;

    // 0x1413482f2: mov r8, r12
    r8 = v6115;

    // 0x1413482f5: shr r8, 0x20
    r8 = t17;

    // 0x1413482f9: shr r8, cl
    r8 = t18;

    // 0x1413482fc: xor r8, r12
    r8 = t19;

    // 0x1413482ff: imul r8, r11
    r8 = t20;

    // 0x141348303: xor r14, r8
    r14 = t21;

    // 0x141348310: mov r12, rax
    r12 = v6017;

    // 0x141348313: xor r12, r11
    r12 = t22;

    // 0x141348316: imul r12, r11
    r12 = t23;

    // 0x14134831a: mov rcx, r12
    rcx = v6173;

    // 0x14134831d: shr rcx, 0x3c
    rcx = t24;

    // 0x141348321: mov r13, r12
    r13 = v6173;

    // 0x141348324: shr r13, 0x20
    r13 = t25;

    // 0x141348328: shr r13, cl
    r13 = t26;

    // 0x141348335: xor rcx, r14
    rcx = t27;

    // 0x141348338: xor r13, r12
    r13 = t28;

    // 0x14134833b: imul r13, r11
    r13 = t29;

    // 0x14134833f: xor r13, r8
    r13 = t30;

    // 0x14134834c: xor r11, r13
    r11 = t31;

    // 0x14134834f: mov rdx, qword ptr [rbp - 8]
    rdx = v3706;

    // 0x141348366: or r11, rcx
    r11 = t32;

    // 0x141348369: sete r14b
    r14 = t33;

    // 0x141348377: mov r12, rsi
    r12 = v6106;

    // 0x14134837a: xor r12, r11
    r12 = t34;

    // 0x14134837d: imul r12, r11
    r12 = t35;

    // 0x141348381: mov rcx, r12
    rcx = v6286;

    // 0x141348384: shr rcx, 0x3c
    rcx = t36;

    // 0x141348388: mov r13, r12
    r13 = v6286;

    // 0x14134838b: shr r13, 0x20
    r13 = t37;

    // 0x14134838f: shr r13, cl
    r13 = t38;

    // 0x141348395: xor r13, r12
    r13 = t39;

    // 0x141348398: imul r13, r11
    r13 = t40;

    // 0x14134839c: xor r13, r8
    r13 = t41;

    // 0x1413483ae: sete al
    rax = t42;

    // 0x1413483bb: xor rsi, r11
    rsi = t43;

    // 0x1413483be: imul rsi, r11
    rsi = t44;

    // 0x1413483c2: mov rcx, rsi
    rcx = v6368;

    // 0x1413483c5: shr rcx, 0x3c
    rcx = t45;

    // 0x1413483c9: mov r13, rsi
    r13 = v6368;

    // 0x1413483cc: shr r13, 0x20
    r13 = t46;

    // 0x1413483d0: shr r13, cl
    r13 = t47;

    // 0x1413483d7: mov r14, rax
    r14 = v6357;

    // 0x1413483e1: xor r13, rsi
    r13 = t48;

    // 0x1413483e4: imul r13, r11
    r13 = t49;

    // 0x1413483e8: xor r13, r8
    r13 = t50;

    // 0x1413483eb: sub r13, r15
    r13 = t51;

    // 0x1413483ee: sub r13, qword ptr [rbp - 0x90]
    r13 = t52;

    // 0x1413483f5: sub r13, r10
    r13 = v6445;

    // 0x1413483f8: sub r13, rdi
    r13 = v6453;

    // 0x1413483fb: sub r13, rbx
    r13 = v6461;

    // 0x141348408: add rcx, r13
    rcx = t53;

    // 0x14134840b: mov rax, qword ptr [rbp - 0xb0]
    rax = v2961;

    // 0x14134841d: add r9, rax
    r9 = v6489;

    // 0x141348420: add r9, rbx
    r9 = v6508;

    // 0x141348434: add rax, rcx
    rax = v6526;

    // 0x14134843e: mov rax, qword ptr [rbp - 0x10]
    rax = v3079;

    // 0x141348451: mov r15, rax
    r15 = v6557;

    // 0x14134845a: mov rax, qword ptr [rbp - 0x58]
    rax = v3163;

    // 0x1413484cc: mov r9, r15
    r9 = v6718;

    // 0x14134851a: or rcx, r15
    rcx = v6711;

    // 0x14134852c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6826;

    // 0x14134857c: mov r11, qword ptr [rbp - 0x30]
    r11 = v4879;

    // 0x1413485b5: or rax, r8
    rax = v7234;

    // 0x1413485b8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3436;

    // 0x1413485d0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2986;

    // 0x1413485d7: sub rdx, rax
    rdx = t54;

    // 0x1413485de: add rax, rsi
    rax = v7248;

    // 0x1413485e1: mov rcx, rsi
    rcx = v7297;

    // 0x1413485e4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3012;

    // 0x1413485eb: sub rsi, rax
    rsi = t55;

    // 0x1413485f3: add rcx, rsi
    rcx = v7321;

    // 0x1413485f6: sub rdx, rcx
    rdx = v7289;

    // 0x1413485f9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4274;

    // 0x141348605: mov r8, r11
    r8 = v7149;

    // 0x14134860e: add rax, rsi
    rax = v7301;

    // 0x141348611: sub r8, rsi
    r8 = v7369;

    // 0x141348614: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5953;

    // 0x14134861c: add rax, rdx
    rax = v7377;

    // 0x14134861f: sub r8, rdx
    r8 = v7385;

    // 0x141348622: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6401;

    // 0x141348626: or rcx, qword ptr [rbp - 0x38]
    rcx = v6249;

    // 0x141348632: add r8, rax
    r8 = v7399;

    // 0x14134863c: mov rcx, rdi
    rcx = v7341;

    // 0x14134866e: or rax, rsi
    rax = v7514;

    // 0x141348675: mov r8, qword ptr [rbp - 0x50]
    r8 = v2999;

    // 0x141348679: add rcx, r8
    rcx = t56;

    // 0x14134867c: imul rcx, rax
    rcx = v7541;

    // 0x141348684: mov ecx, r8d
    rcx = t57;

    // 0x141348687: and ecx, 0xb8634
    rcx = t58;

    // 0x14134868d: add ecx, ecx
    rcx = t59;

    // 0x141348694: lea eax, [r8 + rdx]
    rax = t60;

    // 0x14134869d: and eax, ebx
    rax = t61;

    // 0x14134869f: neg ecx
    rcx = t62;

    // 0x1413486a1: lea r14d, [r8 + rcx]
    r14 = t63;

    // 0x1413486a5: add r14d, 0x1b8634
    r14 = t64;

    // 0x1413486ac: and r14d, ebx
    r14 = t65;

    // 0x1413486af: mov rcx, r8
    rcx = v7539;

    // 0x1413486b2: shr rcx, 0x15
    rcx = t66;

    // 0x1413486ba: setb sil
    rsi = t67;

    // 0x1413486be: mov rdi, rsi
    rdi = v7652;

    // 0x1413486c1: mov edx, r8d
    rdx = t68;

    // 0x1413486c4: shr edx, 0x14
    rdx = t69;

    // 0x1413486c7: and edx, 1
    rdx = t70;

    // 0x1413486ca: lea esi, [rdx + rcx*2]
    rsi = t71;

    // 0x1413486cd: and esi, 0xb935d
    rsi = t72;

    // 0x1413486d8: seta dl
    rdx = t73;

    // 0x1413486db: mov r9d, edx
    r9 = t74;

    // 0x1413486de: lea edx, [rdi + rcx]
    rdx = t75;

    // 0x1413486e1: mov r12, rdi
    r12 = v7654;

    // 0x1413486ed: lea edi, [rdx + rax]
    rdi = t76;

    // 0x1413486f0: mov r15d, edi
    r15 = t76;

    // 0x1413486f3: sub edi, esi
    rdi = t77;

    // 0x1413486f5: sub edi, r9d
    rdi = t78;

    // 0x1413486f8: mov r10d, r9d
    r10 = t74;

    // 0x1413486fb: mov r11d, edi
    r11 = t78;

    // 0x1413486fe: shl rdi, 0x15
    rdi = t79;

    // 0x141348702: or r14, rdi
    r14 = t80;

    // 0x141348705: and r15d, ebx
    r15 = t81;

    // 0x141348708: and r11d, ebx
    r11 = t82;

    // 0x14134870b: mov r9, r8
    r9 = v7539;

    // 0x14134870e: shr r9, 0x2a
    r9 = t83;

    // 0x14134871b: sete r13b
    r13 = t84;

    // 0x14134871f: mov edx, r13d
    rdx = t85;

    // 0x141348722: and edx, r12d
    rdx = t86;

    // 0x14134872a: setb dil
    rdi = t87;

    // 0x14134872e: mov ebx, edi
    rbx = t88;

    // 0x141348736: mov rax, qword ptr [rbp - 0xd8]
    rax = v3064;

    // 0x14134873d: shl eax, 9
    rax = t89;

    // 0x141348740: mov r12d, eax
    r12 = t89;

    // 0x141348743: and eax, 0x1ffffe00
    rax = t90;

    // 0x141348748: lea edi, [r9 + rax]
    rdi = t91;

    // 0x14134874c: and eax, r9d
    rax = t92;

    // 0x14134874f: or edx, ebx
    rdx = t93;

    // 0x141348751: and r12d, 0x1ffe00
    r12 = t94;

    // 0x14134875f: add edx, edi
    rdx = t95;

    // 0x141348761: sub edx, eax
    rdx = t96;

    // 0x141348767: add esi, r10d
    rsi = t97;

    // 0x14134876a: neg esi
    rsi = t98;

    // 0x141348775: sete r9b
    r9 = t99;

    // 0x141348779: mov ebx, r9d
    rbx = t100;

    // 0x14134877c: and ebx, r10d
    rbx = t101;

    // 0x141348785: seta r10b
    r10 = t102;

    // 0x141348789: mov r15d, edi
    r15 = t91;

    // 0x14134878c: sub edi, eax
    rdi = t103;

    // 0x14134878e: or ebx, r10d
    rbx = t104;

    // 0x141348791: shr ecx, 0x14
    rcx = t105;

    // 0x141348794: and ecx, 1
    rcx = t106;

    // 0x141348797: lea ecx, [rcx + rdi*2]
    rcx = t107;

    // 0x14134879a: and ecx, 0x1f994b
    rcx = t108;

    // 0x1413487a5: lea r11d, [rdx + rax]
    r11 = t109;

    // 0x1413487a9: mov esi, r11d
    rsi = t109;

    // 0x1413487ac: sub r11d, ebx
    r11 = t110;

    // 0x1413487af: sub r11d, ecx
    r11 = t111;

    // 0x1413487b2: mov r12d, r11d
    r12 = t111;

    // 0x1413487b5: shl r11, 0x2a
    r11 = t112;

    // 0x1413487c3: and r14, rax
    r14 = t113;

    // 0x1413487c6: or r14, r11
    r14 = t114;

    // 0x1413487c9: shr r8, 0x3f
    r8 = t115;

    // 0x1413487cd: mov rax, qword ptr [rbp - 0xd8]
    rax = v3064;

    // 0x1413487d4: mov r11d, eax
    r11 = t116;

    // 0x1413487d7: shr r11d, 0xc
    r11 = t117;

    // 0x1413487db: mov eax, r8d
    rax = t118;

    // 0x1413487de: xor al, r11b
    rax = t119;

    // 0x1413487e1: and r8b, r11b
    r8 = t120;

    // 0x1413487e4: xor r8b, al
    r8 = t121;

    // 0x1413487ed: and r15d, r11d
    r15 = t122;

    // 0x1413487f0: mov eax, edi
    rax = t103;

    // 0x1413487f2: and eax, r11d
    rax = t123;

    // 0x1413487f5: and esi, r11d
    rsi = t124;

    // 0x1413487f8: and r12d, r11d
    r12 = t125;

    // 0x141348802: seta dil
    rdi = t126;

    // 0x141348806: mov r11d, eax
    r11 = t123;

    // 0x141348809: shr r11d, 0x14
    r11 = t127;

    // 0x14134880d: xor r11b, r8b
    r11 = t128;

    // 0x141348810: xor r11b, dil
    r11 = t129;

    // 0x14134881a: setb dil
    rdi = t130;

    // 0x14134881e: and r13b, byte ptr [rbp - 0x30]
    r13 = t131;

    // 0x141348822: mov r8d, dword ptr [rbp - 0xe0]
    r8 = t132;

    // 0x141348829: or r8b, r13b
    r8 = t133;

    // 0x141348832: sete r13b
    r13 = t134;

    // 0x141348836: and r13b, r8b
    r13 = t135;

    // 0x141348839: or r13b, dil
    r13 = t136;

    // 0x14134883f: seta dl
    rdx = t137;

    // 0x141348842: xor dl, r11b
    rdx = t138;

    // 0x141348845: xor dl, r13b
    rdx = t139;

    // 0x14134884b: seta al
    rax = t140;

    // 0x14134884e: and r9b, byte ptr [rbp - 0x28]
    r9 = t141;

    // 0x141348852: or r10b, r9b
    r10 = t142;

    // 0x141348855: add ecx, ebx
    rcx = t143;

    // 0x141348857: neg ecx
    rcx = t144;

    // 0x14134885f: sete cl
    rcx = t145;

    // 0x141348862: and cl, r10b
    rcx = t146;

    // 0x141348865: btr r14, 0x3f
    r14 = t147;

    // 0x14134886a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7493;

    // 0x14134886e: mov rdi, qword ptr [rbp - 8]
    rdi = v7549;

    // 0x141348872: sub rsi, rdi
    rsi = t148;

    // 0x141348875: add rsi, r14
    rsi = t149;

    // 0x141348878: or cl, al
    rcx = t150;

    // 0x14134887a: xor cl, dl
    rcx = t151;

    // 0x14134887c: movzx eax, cl
    rax = t152;

    // 0x14134887f: shl rax, 0x3f
    rax = t153;

    // 0x141348883: add rsi, rax
    rsi = t154;

    // 0x14134889d: mov rax, rdi
    rax = v8334;

    // 0x1413488a0: add rax, rcx
    rax = t155;

    // 0x1413488a3: add rax, rsi
    rax = v8412;

    // 0x1413488b0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3038;

    // 0x1413488b4: mov ebx, ecx
    rbx = t156;

    // 0x1413488b6: and ebx, r11d
    rbx = t157;

    // 0x1413488b9: shl ebx, 6
    rbx = t158;

    // 0x1413488bc: mov eax, ecx
    rax = t159;

    // 0x1413488be: shl eax, 6
    rax = t160;

    // 0x1413488c6: and eax, edx
    rax = t161;

    // 0x1413488c8: or eax, ebx
    rax = t162;

    // 0x1413488ca: mov rsi, rcx
    rsi = v8441;

    // 0x1413488cd: mov r9, rcx
    r9 = v8441;

    // 0x1413488d0: shr rsi, 0x14
    rsi = t163;

    // 0x1413488d4: mov ecx, esi
    rcx = t164;

    // 0x1413488d6: and ecx, r11d
    rcx = t165;

    // 0x1413488d9: shl ecx, 6
    rcx = t166;

    // 0x1413488dc: mov edi, esi
    rdi = t167;

    // 0x1413488de: shl edi, 6
    rdi = t168;

    // 0x1413488e1: and edi, edx
    rdi = t169;

    // 0x1413488e3: or edi, ecx
    rdi = t170;

    // 0x1413488e5: mov r8d, r9d
    r8 = t171;

    // 0x1413488e8: mov r14, r9
    r14 = v8493;

    // 0x1413488eb: shr r8d, 0xe
    r8 = t172;

    // 0x1413488ef: and r8d, 0x3f
    r8 = t173;

    // 0x1413488f3: or r8d, edi
    r8 = t174;

    // 0x1413488f8: adc r8d, 0
    r8 = t175;

    // 0x1413488fc: mov r10d, r8d
    r10 = t175;

    // 0x1413488ff: shl r8d, 0x14
    r8 = t176;

    // 0x141348903: or r8d, eax
    r8 = t177;

    // 0x141348906: mov eax, r8d
    rax = t177;

    // 0x141348909: mov r9, qword ptr [rbp - 0x88]
    r9 = v2986;

    // 0x141348910: lea r13d, [r8 + r9]
    r13 = t178;

    // 0x141348914: and r8d, r9d
    r8 = t179;

    // 0x141348917: mov r12, r9
    r12 = v8614;

    // 0x14134891a: mov r9d, r13d
    r9 = t178;

    // 0x14134891d: sub r13d, r8d
    r13 = t180;

    // 0x141348926: and r10d, r15d
    r10 = t181;

    // 0x141348929: and eax, 0x1fffc0
    rax = t182;

    // 0x141348933: and r9d, ebx
    r9 = t183;

    // 0x141348936: and r13d, ebx
    r13 = t184;

    // 0x141348939: mov r8, r12
    r8 = v8627;

    // 0x14134893c: shr r8, 0x15
    r8 = t185;

    // 0x141348945: seta bl
    rbx = t186;

    // 0x14134894c: mov rax, r14
    rax = v8551;

    // 0x14134894f: shr rax, 0x28
    rax = t187;

    // 0x141348953: mov ebx, eax
    rbx = t188;

    // 0x141348955: shl ebx, 6
    rbx = t189;

    // 0x141348958: and ebx, edx
    rbx = t190;

    // 0x14134895a: mov r14d, r10d
    r14 = t181;

    // 0x14134895d: shr r14d, 1
    r14 = t191;

    // 0x141348960: and r11d, eax
    r11 = t192;

    // 0x141348963: shl r11d, 6
    r11 = t193;

    // 0x141348967: or ebx, r11d
    rbx = t194;

    // 0x14134896a: shr esi, 0xe
    rsi = t195;

    // 0x14134896d: and esi, 0x3f
    rsi = t196;

    // 0x141348970: or esi, ebx
    rsi = t197;

    // 0x141348976: seta dl
    rdx = t198;

    // 0x14134897c: adc edx, esi
    rdx = t199;

    // 0x14134897e: and r15d, edx
    r15 = t200;

    // 0x141348981: shl edx, 0x13
    rdx = t201;

    // 0x141348984: or edx, r14d
    rdx = t202;

    // 0x141348987: mov r12d, edx
    r12 = t202;

    // 0x141348990: and r12d, r14d
    r12 = t203;

    // 0x141348993: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8700;

    // 0x141348997: lea edi, [rsi + r8]
    rdi = t204;

    // 0x14134899b: lea ecx, [rdi + rdx]
    rcx = t205;

    // 0x14134899e: mov r10d, ecx
    r10 = t205;

    // 0x1413489a1: and r10d, r14d
    r10 = t206;

    // 0x1413489aa: seta r14b
    r14 = t207;

    // 0x1413489b2: and edx, r8d
    rdx = t208;

    // 0x1413489b5: add edx, r14d
    rdx = t209;

    // 0x1413489b8: sub ecx, edx
    rcx = t210;

    // 0x1413489ba: mov r14d, ecx
    r14 = t210;

    // 0x1413489bd: shl rcx, 0x15
    rcx = t211;

    // 0x1413489c1: or r13, rcx
    r13 = t212;

    // 0x1413489c9: and r14d, ecx
    r14 = t213;

    // 0x1413489cc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2986;

    // 0x1413489d3: shr rcx, 0x2a
    rcx = t214;

    // 0x1413489e0: sete r8b
    r8 = t215;

    // 0x1413489e8: and r8d, esi
    r8 = t216;

    // 0x1413489f0: seta dil
    rdi = t217;

    // 0x1413489f4: shr eax, 0xe
    rax = t218;

    // 0x1413489f7: and eax, 0x3f
    rax = t219;

    // 0x1413489fa: mov r12, qword ptr [rbp - 0x80]
    r12 = v3038;

    // 0x1413489fe: shr r12, 0x3c
    r12 = t220;

    // 0x141348a02: shl r12d, 6
    r12 = t221;

    // 0x141348a06: or r12d, eax
    r12 = t222;

    // 0x141348a09: or r8d, edi
    r8 = t223;

    // 0x141348a0c: add r8d, ecx
    r8 = t224;

    // 0x141348a0f: mov eax, r15d
    rax = t200;

    // 0x141348a12: shr eax, 2
    rax = t225;

    // 0x141348a1b: seta r9b
    r9 = t226;

    // 0x141348a22: adc r9d, r12d
    r9 = t227;

    // 0x141348a25: mov r11d, r9d
    r11 = t227;

    // 0x141348a28: shl r11d, 0x12
    r11 = t228;

    // 0x141348a2c: or r11d, eax
    r11 = t229;

    // 0x141348a2f: mov r15d, r11d
    r15 = t229;

    // 0x141348a32: lea r12d, [r8 + r11]
    r12 = t230;

    // 0x141348a36: and r11d, ecx
    r11 = t231;

    // 0x141348a3e: and r15d, eax
    r15 = t232;

    // 0x141348a41: mov ebx, r12d
    rbx = t230;

    // 0x141348a44: and ebx, eax
    rbx = t233;

    // 0x141348a5a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4996;

    // 0x141348a6c: seta al
    rax = t234;

    // 0x141348a77: sete cl
    rcx = t235;

    // 0x141348a7a: mov edx, ecx
    rdx = t236;

    // 0x141348a7c: and edx, dword ptr [rbp - 0x50]
    rdx = t237;

    // 0x141348a7f: or edx, eax
    rdx = t238;

    // 0x141348a81: add edx, r11d
    rdx = t239;

    // 0x141348a84: sub r12d, edx
    r12 = t240;

    // 0x141348a87: mov r10d, r12d
    r10 = t240;

    // 0x141348a8a: shl r12, 0x2a
    r12 = t241;

    // 0x141348a98: and r13, r11
    r13 = t242;

    // 0x141348a9b: or r13, r12
    r13 = t243;

    // 0x141348a9e: mov r14, qword ptr [rbp - 0x88]
    r14 = v2986;

    // 0x141348aa5: shr r14, 0x3f
    r14 = t244;

    // 0x141348aa9: shr r9d, 3
    r9 = t245;

    // 0x141348aad: mov r11d, r14d
    r11 = t246;

    // 0x141348ab0: xor r11b, r9b
    r11 = t247;

    // 0x141348ab3: and r14b, r9b
    r14 = t248;

    // 0x141348ab6: xor r14b, r11b
    r14 = t249;

    // 0x141348ab9: and r10d, esi
    r10 = t250;

    // 0x141348abf: seta r9b
    r9 = t251;

    // 0x141348aca: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5063;

    // 0x141348ad1: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5401;

    // 0x141348adc: mov esi, dword ptr [rbp - 0x28]
    rsi = t252;

    // 0x141348adf: and sil, byte ptr [rbp - 0x18]
    rsi = t253;

    // 0x141348ae3: or dil, sil
    rdi = t254;

    // 0x141348aed: sete sil
    rsi = t255;

    // 0x141348af1: and sil, dil
    rsi = t256;

    // 0x141348af4: or sil, r9b
    rsi = t257;

    // 0x141348af7: xor sil, r14b
    rsi = t258;

    // 0x141348afd: seta bl
    rbx = t259;

    // 0x141348b00: and cl, byte ptr [rbp - 0x50]
    rcx = t260;

    // 0x141348b03: or al, cl
    rax = t261;

    // 0x141348b0b: sete cl
    rcx = t262;

    // 0x141348b0e: and cl, al
    rcx = t263;

    // 0x141348b10: or cl, bl
    rcx = t264;

    // 0x141348b12: xor cl, sil
    rcx = t265;

    // 0x141348b15: movzx eax, cl
    rax = t266;

    // 0x141348b18: shl rax, 0x3f
    rax = t267;

    // 0x141348b1c: btr r13, 0x3f
    r13 = t268;

    // 0x141348b21: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3012;

    // 0x141348b28: sub r13, rcx
    r13 = t269;

    // 0x141348b2b: add r13, rax
    r13 = t270;

    // 0x141348b33: add r13, rcx
    r13 = v9478;

    // 0x141348b36: mov r14, qword ptr [rbp - 0x80]
    r14 = v3038;

    // 0x141348b3a: add r14, qword ptr [rbp - 0x20]
    r14 = t271;

    // 0x141348b3e: imul r14, qword ptr [rbp - 0x68]
    r14 = v9510;

    // 0x141348b43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7149;

    // 0x141348b50: mov r8, rcx
    r8 = v9522;

    // 0x141348b5a: mov r9, rcx
    r9 = v9522;

    // 0x141348b8b: or rax, rdx
    rax = v9605;

    // 0x141348bfd: or rax, r15
    rax = v9802;

    // 0x141348c20: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x141348c27: mov r11, qword ptr [rbp - 0x90]
    r11 = v6538;

    // 0x141348c32: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7439;

    // 0x141348c3e: mov rdi, qword ptr [rbp - 8]
    rdi = v8420;

    // 0x141348c5f: btr rax, 0x3f
    rax = v9809;

    // 0x141348c64: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7493;

    // 0x141348c68: sub rdi, r14
    rdi = t272;

    // 0x141348c6b: add rdi, rax
    rdi = v9955;

    // 0x141348c7f: add rdi, rax
    rdi = v9963;

    // 0x141348c82: mov r15, qword ptr [rbp - 0x10]
    r15 = v7417;

    // 0x141348c8a: mov r13, qword ptr [rbp - 0x30]
    r13 = v8387;

    // 0x141348c8e: add r14, r13
    r14 = t273;

    // 0x141348c91: add r14, rdi
    r14 = v10017;

    // 0x141348c9c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3051;

    // 0x141348ca3: mov eax, edi
    rax = t274;

    // 0x141348ca5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3710;

    // 0x141348cac: sub rax, rdx
    rax = v10047;

    // 0x141348caf: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5517;

    // 0x141348cb7: add rdx, rcx
    rdx = v10061;

    // 0x141348cba: mov r9, qword ptr [rbp - 0x100]
    r9 = v4738;

    // 0x141348cc1: sub r9, rdx
    r9 = v10073;

    // 0x141348ccc: add rcx, r9
    rcx = v10083;

    // 0x141348ccf: sub rax, rcx
    rax = v10051;

    // 0x141348cda: mov r8, qword ptr [rbp - 0x108]
    r8 = v4662;

    // 0x141348ce1: sub r8, rdx
    r8 = v10107;

    // 0x141348ce4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2794;

    // 0x141348ceb: sub rsi, rdx
    rsi = v10117;

    // 0x141348cf8: mov r14, qword ptr [rbp - 0x48]
    r14 = v4274;

    // 0x141348cff: sub rcx, rdx
    rcx = v10131;

    // 0x141348d02: add rdx, r9
    rdx = v10083;

    // 0x141348d05: sub r8, r9
    r8 = v10109;

    // 0x141348d08: sub rsi, r9
    rsi = v10119;

    // 0x141348d0b: sub rcx, r9
    rcx = v10138;

    // 0x141348d0e: add rdx, rax
    rdx = v10103;

    // 0x141348d11: sub r8, rax
    r8 = v10154;

    // 0x141348d14: sub rsi, rax
    rsi = v10162;

    // 0x141348d17: sub rcx, rax
    rcx = v10170;

    // 0x141348d1a: mov rax, r8
    rax = v10186;

    // 0x141348d1d: mov r10, qword ptr [rbp - 0x78]
    r10 = v5756;

    // 0x141348d25: add rdx, rax
    rdx = v10214;

    // 0x141348d28: mov r8, rax
    r8 = v10214;

    // 0x141348d2b: mov rax, rsi
    rax = v10194;

    // 0x141348d2e: sub rax, r8
    rax = v10228;

    // 0x141348d31: sub rcx, r8
    rcx = v10202;

    // 0x141348d34: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5953;

    // 0x141348d3c: add rdx, rax
    rdx = v10248;

    // 0x141348d3f: sub rcx, rax
    rcx = v10238;

    // 0x141348d53: add rax, rdx
    rax = v10252;

    // 0x141348d5e: mov rdx, r13
    rdx = v10015;

    // 0x141348d61: mov rax, qword ptr [rbp - 0x58]
    rax = v7149;

    // 0x141348d65: sub rdx, rax
    rdx = v10301;

    // 0x141348d6c: mov rcx, rdi
    rcx = v10044;

    // 0x141348d6f: sub rcx, rax
    rcx = v10317;

    // 0x141348d72: add rax, rdx
    rax = v10313;

    // 0x141348d75: sub rcx, rdx
    rcx = v10319;

    // 0x141348d78: mov r9, rcx
    r9 = v10335;

    // 0x141348d88: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3025;

    // 0x141348d9f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3064;

    // 0x141348da6: add rsi, rdx
    rsi = t275;

    // 0x141348da9: imul rsi, qword ptr [rbp - 0x68]
    rsi = v10376;

    // 0x141348dae: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9194;

    // 0x141348db5: add rdx, r13
    rdx = v10366;

    // 0x141348db8: sub rdx, rsi
    rdx = t276;

    // 0x141348dbb: mov r8, rsi
    r8 = v10384;

    // 0x141348dbe: mov rsi, r15
    rsi = v10009;

    // 0x141348dc5: or rsi, rbx
    rsi = v10246;

    // 0x141348dcc: add rsi, rax
    rsi = v10327;

    // 0x141348dd7: add r8, rcx
    r8 = t277;

    // 0x141348de4: add rax, r8
    rax = t278;

    // 0x141348de7: add rax, rdx
    rax = v10454;

    // 0x141348e38: mov rsi, rbx
    rsi = v10246;

    // 0x141348e3b: or rsi, r10
    rsi = v10212;

    // 0x141348e56: add rcx, rax
    rcx = v10566;

    // 0x141348e6c: sub rax, rcx
    rax = v10562;

    // 0x141348e6f: add rax, rdx
    rax = v10580;

    // 0x141348e77: add rsi, rdi
    rsi = v10354;

    // 0x141348e7a: add rsi, rcx
    rsi = v10606;

    // 0x141348e7d: add rsi, rax
    rsi = v10614;

    // 0x141348e97: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10503;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10532;

    // 0x14038d65a: mov rsp, r12
    rsp = v9871;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t279;
    zmm0 = t280;
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;

    // 0x14038d691: mov r12, rsp
    r12 = v11467;

    // 0x1414fd4e6: mov rdi, rax
    rdi = v11559;

    // 0x1414fd4e9: xor rdi, rdx
    rdi = v11561;

    // 0x1414fd4f0: mov rcx, rdi
    rcx = v11572;

    // 0x1414fd4f7: mov rsi, rdi
    rsi = v11572;

    // 0x1414fd50b: mov r9, rax
    r9 = v11559;

    // 0x1414fd50e: xor r9, r8
    r9 = v11601;

    // 0x1414fd515: mov rcx, r9
    rcx = v11612;

    // 0x1414fd51c: mov r10, r9
    r10 = v11612;

    // 0x1414fd54e: mov rdi, rax
    rdi = v11559;

    // 0x1414fd551: xor rdi, rdx
    rdi = v11680;

    // 0x1414fd558: mov rcx, rdi
    rcx = v11691;

    // 0x1414fd55f: mov r9, rdi
    r9 = v11691;

    // 0x1414fd58a: mov r9, rax
    r9 = v11559;

    // 0x1414fd58d: xor r9, rdi
    r9 = v11747;

    // 0x1414fd594: mov rcx, r9
    rcx = v11758;

    // 0x1414fd59b: mov r10, r9
    r10 = v11758;

    // 0x1414fd5a2: shr r10, cl
    r10 = v11773;

    // 0x1414fd5ce: mov r9, rax
    r9 = v11559;

    // 0x1414fd5d1: xor r9, rdi
    r9 = v11830;

    // 0x1414fd5d8: mov rcx, r9
    rcx = v11841;

    // 0x1414fd5df: mov r10, r9
    r10 = v11841;

    // 0x1414fd5e9: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v11520;

    // 0x1414fd626: mov r9, qword ptr [r12 + 0xe8]
    r9 = v10025;

    // 0x1414fd646: mov r14, r9
    r14 = v11939;

    // 0x1414fd649: xor r14, r11
    r14 = t288;

    // 0x1414fd64c: imul r14, r11
    r14 = t289;

    // 0x1414fd650: mov rcx, r14
    rcx = v11963;

    // 0x1414fd653: shr rcx, 0x3c
    rcx = t290;

    // 0x1414fd657: mov r10, r14
    r10 = v11963;

    // 0x1414fd65a: shr r10, 0x20
    r10 = t291;

    // 0x1414fd65e: shr r10, cl
    r10 = t292;

    // 0x1414fd661: sub r8, rdi
    r8 = v11950;

    // 0x1414fd664: xor r10, r14
    r10 = t293;

    // 0x1414fd667: imul r10, r11
    r10 = t294;

    // 0x1414fd675: mov r14, r9
    r14 = v11939;

    // 0x1414fd678: xor r14, r11
    r14 = t295;

    // 0x1414fd67b: imul r14, r11
    r14 = t296;

    // 0x1414fd67f: mov rcx, r14
    rcx = v12022;

    // 0x1414fd682: shr rcx, 0x3c
    rcx = t297;

    // 0x1414fd686: mov r15, r14
    r15 = v12022;

    // 0x1414fd689: shr r15, 0x20
    r15 = t298;

    // 0x1414fd68d: shr r15, cl
    r15 = t299;

    // 0x1414fd690: xor r15, r14
    r15 = t300;

    // 0x1414fd693: imul r15, r11
    r15 = t301;

    // 0x1414fd697: xor r15, r10
    r15 = t302;

    // 0x1414fd6a4: xor r11, r15
    r11 = t303;

    // 0x1414fd6b1: mov r15, r9
    r15 = v11939;

    // 0x1414fd6b4: xor r15, r14
    r15 = t304;

    // 0x1414fd6b7: imul r15, r14
    r15 = t305;

    // 0x1414fd6bb: mov rcx, r15
    rcx = v12089;

    // 0x1414fd6be: shr rcx, 0x3c
    rcx = t306;

    // 0x1414fd6c2: mov r13, r15
    r13 = v12089;

    // 0x1414fd6c5: shr r13, 0x20
    r13 = t307;

    // 0x1414fd6c9: shr r13, cl
    r13 = t308;

    // 0x1414fd6d0: xor r13, r15
    r13 = t309;

    // 0x1414fd6d3: imul r13, r14
    r13 = t310;

    // 0x1414fd6d7: xor r13, r10
    r13 = t311;

    // 0x1414fd6e4: xor rcx, r13
    rcx = t312;

    // 0x1414fd6e7: or rcx, r11
    rcx = t313;

    // 0x1414fd6ea: sete r11b
    r11 = t314;

    // 0x1414fd6f8: mov r15, r9
    r15 = v11939;

    // 0x1414fd6fb: xor r15, r14
    r15 = t315;

    // 0x1414fd6fe: imul r15, r14
    r15 = t316;

    // 0x1414fd702: mov rcx, r15
    rcx = v12169;

    // 0x1414fd705: shr rcx, 0x3c
    rcx = t317;

    // 0x1414fd709: mov r13, r15
    r13 = v12169;

    // 0x1414fd70c: shr r13, 0x20
    r13 = t318;

    // 0x1414fd710: shr r13, cl
    r13 = t319;

    // 0x1414fd716: xor r13, r15
    r13 = t320;

    // 0x1414fd719: imul r13, r14
    r13 = t321;

    // 0x1414fd71d: xor r13, r10
    r13 = t322;

    // 0x1414fd730: sete r11b
    r11 = t323;

    // 0x1414fd742: xor r9, r15
    r9 = t324;

    // 0x1414fd745: imul r9, r15
    r9 = t325;

    // 0x1414fd749: mov rcx, r9
    rcx = v12253;

    // 0x1414fd74c: shr rcx, 0x3c
    rcx = t326;

    // 0x1414fd750: mov rbx, r9
    rbx = v12253;

    // 0x1414fd753: shr rbx, 0x20
    rbx = t327;

    // 0x1414fd757: shr rbx, cl
    rbx = t328;

    // 0x1414fd75d: xor rbx, r9
    rbx = t329;

    // 0x1414fd760: imul rbx, r15
    rbx = t330;

    // 0x1414fd764: xor rbx, r10
    rbx = t331;

    // 0x1414fd771: add r9, rbx
    r9 = t332;

    // 0x1414fd774: sub rbx, rdi
    rbx = v12300;

    // 0x1414fd777: sub rbx, r8
    rbx = v12317;

    // 0x1414fd784: add r10, rbx
    r10 = t333;

    // 0x1414fd787: mov rbx, qword ptr [r12]
    rbx = v11499;

    // 0x1414fd78b: add rdi, rbx
    rdi = v12343;

    // 0x1414fd78e: add rdi, r8
    rdi = v12345;

    // 0x1414fd7a2: add rcx, r10
    rcx = v12363;

    // 0x1414fd7a5: mov rdi, qword ptr [r12 + 0x88]
    rdi = v9500;

    // 0x1414fd7ad: sub rdi, rax
    rdi = v12383;

    // 0x1414fd7b0: or rsi, r11
    rsi = v12282;

    // 0x1414fd7b7: add rdi, rax
    rdi = v11559;

    // 0x1414fd804: add rdx, r9
    rdx = v12480;

    // 0x1414fd81d: add rdx, rax
    rdx = v12412;

    // 0x140418cd3: mov rsp, r12
    rsp = v11476;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = 0x7;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9899;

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
    rsi = v12404;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10025;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10462;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140418ce3: ret
    rsp = 0x7fff001ff090;

    // 0x1403d5b83: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5b88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403d5b92: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413f7cc2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413f7cd3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413477c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413477e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141347821: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x141347832: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf0a2aed1a13b211f;

    // 0x141347846: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf0a2aed1a13b2120;

    // 0x14134785a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2899;

    // 0x141347864: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141347872: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x141347885: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t418;
    *(uint8_t*)0x7fff001fedae = t419;
    *(uint8_t*)0x7fff001fedad = t420;
    *(uint8_t*)0x7fff001fedac = t421;
    *(uint8_t*)0x7fff001fedab = t422;
    *(uint8_t*)0x7fff001fedaa = t423;
    *(uint8_t*)0x7fff001feda9 = t424;
    *(uint64_t*)0x7fff001feda8 = v2986;

    // 0x141347891: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t425;
    *(uint8_t*)0x7fff001fede6 = t426;
    *(uint8_t*)0x7fff001fede5 = t427;
    *(uint8_t*)0x7fff001fede4 = t428;
    *(uint8_t*)0x7fff001fede3 = t429;
    *(uint8_t*)0x7fff001fede2 = t430;
    *(uint8_t*)0x7fff001fede1 = t431;
    *(uint64_t*)0x7fff001fede0 = v2999;

    // 0x14134789d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t432;
    *(uint8_t*)0x7fff001fed6e = t433;
    *(uint8_t*)0x7fff001fed6d = t434;
    *(uint8_t*)0x7fff001fed6c = t435;
    *(uint8_t*)0x7fff001fed6b = t436;
    *(uint8_t*)0x7fff001fed6a = t437;
    *(uint8_t*)0x7fff001fed69 = t438;
    *(uint64_t*)0x7fff001fed68 = v3012;

    // 0x1413478ac: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3025;

    // 0x1413478bb: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t439;
    *(uint8_t*)0x7fff001fedb6 = t440;
    *(uint8_t*)0x7fff001fedb5 = t441;
    *(uint8_t*)0x7fff001fedb4 = t442;
    *(uint8_t*)0x7fff001fedb3 = t443;
    *(uint8_t*)0x7fff001fedb2 = t444;
    *(uint8_t*)0x7fff001fedb1 = t445;
    *(uint64_t*)0x7fff001fedb0 = v3038;

    // 0x1413478c7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t446;
    *(uint8_t*)0x7fff001fed4e = t447;
    *(uint8_t*)0x7fff001fed4d = t448;
    *(uint8_t*)0x7fff001fed4c = t449;
    *(uint8_t*)0x7fff001fed4b = t450;
    *(uint8_t*)0x7fff001fed4a = t451;
    *(uint8_t*)0x7fff001fed49 = t452;
    *(uint64_t*)0x7fff001fed48 = v3051;

    // 0x1413478d6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t453;
    *(uint8_t*)0x7fff001fed5e = t454;
    *(uint8_t*)0x7fff001fed5d = t455;
    *(uint8_t*)0x7fff001fed5c = t456;
    *(uint8_t*)0x7fff001fed5b = t457;
    *(uint8_t*)0x7fff001fed5a = t458;
    *(uint8_t*)0x7fff001fed59 = t459;
    *(uint64_t*)0x7fff001fed58 = v3064;

    // 0x1413478ea: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3079;

    // 0x141347931: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3163;

    // 0x1413479c6: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1413479f8: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3237;

    // 0x141347a0e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3436;

    // 0x141347a55: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141347a6a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3548;

    // 0x141347a78: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3561;

    // 0x141347a9e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141347ae6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe002ef0f6be4bd98;

    // 0x141347afa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3710;

    // 0x141347b66: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed40 = v3817;

    // 0x141347b8b: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2895;

    // 0x141347bf4: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed40 = v3984;

    // 0x141347c05: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x141347c89: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed40 = v4152;

    // 0x141347cb6: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3706;

    // 0x141347d5c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x93;
    *(uint8_t*)0x7fff001fedee = 0x53;
    *(uint8_t*)0x7fff001feded = 0x99;
    *(uint8_t*)0x7fff001fedec = 0x80;
    *(uint8_t*)0x7fff001fedeb = 0xf6;
    *(uint8_t*)0x7fff001fedea = 0x7f;
    *(uint8_t*)0x7fff001fede9 = 0xb8;
    *(uint64_t*)0x7fff001fede8 = v4274;

    // 0x141347da7: mov dword ptr [rdx + r8], ecx
    *(uint32_t*)0x7fff001fed40 = 0x917d446c;

    // 0x141347df7: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141347e00: cmp rdx, r10
    *(bytes<0>*)<sym> = v4571;

    // 0x141347e15: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x70;
    *(uint8_t*)0x7fff001fed2e = 0x17;
    *(uint8_t*)0x7fff001fed2d = 0xc0;
    *(uint8_t*)0x7fff001fed2c = 0xab;
    *(uint8_t*)0x7fff001fed2b = 0xa;
    *(uint8_t*)0x7fff001fed2a = 0xd7;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v4662;

    // 0x141347e53: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4738;

    // 0x141347ec4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4879;

    // 0x141347f1f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4996;

    // 0x141347f68: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x3d;
    *(uint8_t*)0x7fff001fed8e = 0xb0;
    *(uint8_t*)0x7fff001fed8d = 0x51;
    *(uint8_t*)0x7fff001fed8c = 0x1f;
    *(uint8_t*)0x7fff001fed8b = 0x60;
    *(uint8_t*)0x7fff001fed8a = 0x1e;
    *(uint8_t*)0x7fff001fed89 = 0x17;
    *(uint64_t*)0x7fff001fed88 = v5063;

    // 0x141348087: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5401;

    // 0x1413480c6: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v4771;

    // 0x1413480de: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbe95919c9a129761;

    // 0x1413480eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5517;

    // 0x1413481c3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5756;

    // 0x1413481ce: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5561;

    // 0x1413481e2: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0xfe;
    *(uint8_t*)0x7fff001fee0e = 0x9;
    *(uint8_t*)0x7fff001fee0d = 0x10;
    *(uint8_t*)0x7fff001fee0c = 0x8f;
    *(uint64_t*)0x7fff001fee08 = v5774;

    // 0x141348234: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x728051a87988b76f;

    // 0x141348268: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5953;

    // 0x14134835e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6249;

    // 0x1413483ab: cmp r13, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x1413483dd: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6401;

    // 0x141348416: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x3;
    *(uint8_t*)0x7fff001fed86 = 0x12;
    *(uint8_t*)0x7fff001fed85 = 0x46;
    *(uint8_t*)0x7fff001fed84 = 0x50;
    *(uint8_t*)0x7fff001fed83 = 0x8c;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0x47;
    *(uint64_t*)0x7fff001fed80 = v6489;

    // 0x141348437: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xdd;
    *(uint8_t*)0x7fff001feda6 = 0x31;
    *(uint8_t*)0x7fff001feda5 = 0x56;
    *(uint8_t*)0x7fff001feda4 = 0xe;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0x16;
    *(uint8_t*)0x7fff001feda1 = 0x75;
    *(uint64_t*)0x7fff001feda0 = v6538;

    // 0x14134849d: cmp edx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484a6: cmp r11d, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484b0: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484ba: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413484c3: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x1413484c9: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1413484d2: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6826;

    // 0x141348506: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x141348520: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348530: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134853b: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348544: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134855b: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134856c: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348584: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7149;

    // 0x14134858a: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134862a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7417;

    // 0x141348635: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7439;

    // 0x141348653: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7473;

    // 0x141348664: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x27;
    *(uint8_t*)0x7fff001fee16 = 0x7d;
    *(uint8_t*)0x7fff001fee15 = 0xc1;
    *(uint8_t*)0x7fff001fee14 = 0x2;
    *(uint8_t*)0x7fff001fee13 = 0x90;
    *(uint8_t*)0x7fff001fee12 = 0xd2;
    *(uint8_t*)0x7fff001fee11 = 0x4b;
    *(uint64_t*)0x7fff001fee10 = v7493;

    // 0x141348671: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7521;

    // 0x141348680: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t461;
    *(uint8_t*)0x7fff001fee2e = t462;
    *(uint8_t*)0x7fff001fee2d = t463;
    *(uint8_t*)0x7fff001fee2c = t464;
    *(uint8_t*)0x7fff001fee2b = t465;
    *(uint8_t*)0x7fff001fee2a = t466;
    *(uint8_t*)0x7fff001fee29 = t467;
    *(uint64_t*)0x7fff001fee28 = v7549;

    // 0x141348684: mov ecx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x141348687: and ecx, 0xb8634
    *(bytes<0>*)<sym> = t469;

    // 0x14134868d: add ecx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x141348694: lea eax, [r8 + rdx]
    *(bytes<0>*)<sym> = t471;

    // 0x14134869d: and eax, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x14134869f: neg ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1413486a1: lea r14d, [r8 + rcx]
    *(bytes<0>*)<sym> = t474;

    // 0x1413486a5: add r14d, 0x1b8634
    *(bytes<0>*)<sym> = t475;

    // 0x1413486ac: and r14d, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x1413486b8: cmp eax, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1413486c1: mov edx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x1413486c4: shr edx, 0x14
    *(bytes<0>*)<sym> = t478;

    // 0x1413486c7: and edx, 1
    *(bytes<0>*)<sym> = t479;

    // 0x1413486ca: lea esi, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t480;

    // 0x1413486cd: and esi, 0xb935d
    *(bytes<0>*)<sym> = t481;

    // 0x1413486d5: cmp r14d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1413486db: mov r9d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1413486de: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t484;

    // 0x1413486e4: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7654;

    // 0x1413486ed: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t485;

    // 0x1413486f3: sub edi, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1413486f5: sub edi, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x141348705: and r15d, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x141348708: and r11d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x141348715: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t490;

    // 0x14134871f: mov edx, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x141348722: and edx, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x141348727: cmp r15d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x14134872e: mov ebx, edi
    *(bytes<0>*)<sym> = t494;

    // 0x141348730: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t495;
    *(uint32_t*)0x7fff001fed50 = t494;

    // 0x14134873d: shl eax, 9
    *(bytes<0>*)<sym> = t496;

    // 0x141348743: and eax, 0x1ffffe00
    *(bytes<0>*)<sym> = t497;

    // 0x141348748: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t498;

    // 0x14134874c: and eax, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x14134874f: or edx, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x141348751: and r12d, 0x1ffe00
    *(bytes<0>*)<sym> = t501;

    // 0x141348758: mov dword ptr [rbp - 0xdc], r12d
    *(uint8_t*)0x7fff001fed57 = t502;
    *(uint8_t*)0x7fff001fed56 = t503;
    *(uint8_t*)0x7fff001fed55 = t504;
    *(uint8_t*)0x7fff001fed54 = t505;
    *(uint32_t*)0x7fff001fed54 = v7883;

    // 0x14134875f: add edx, edi
    *(bytes<0>*)<sym> = t506;

    // 0x141348761: sub edx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x141348763: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = v7703;

    // 0x141348767: add esi, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x14134876a: neg esi
    *(bytes<0>*)<sym> = t509;

    // 0x14134876f: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t510;

    // 0x141348779: mov ebx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x14134877c: and ebx, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x141348782: cmp r11d, r15d
    *(bytes<0>*)<sym> = t513;

    // 0x14134878c: sub edi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x14134878e: or ebx, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x141348791: shr ecx, 0x14
    *(bytes<0>*)<sym> = t516;

    // 0x141348794: and ecx, 1
    *(bytes<0>*)<sym> = t517;

    // 0x141348797: lea ecx, [rcx + rdi*2]
    *(bytes<0>*)<sym> = t518;

    // 0x14134879a: and ecx, 0x1f994b
    *(bytes<0>*)<sym> = t519;

    // 0x1413487a5: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t520;

    // 0x1413487ac: sub r11d, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1413487af: sub r11d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1413487d4: mov r11d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1413487d7: shr r11d, 0xc
    *(bytes<0>*)<sym> = t524;

    // 0x1413487db: mov eax, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x1413487ed: and r15d, r11d
    *(bytes<0>*)<sym> = t526;

    // 0x1413487f2: and eax, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x1413487f5: and esi, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x1413487f8: and r12d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x1413487fb: cmp dword ptr [rbp - 0xdc], r15d
    *(bytes<0>*)<sym> = t530;

    // 0x141348809: shr r11d, 0x14
    *(bytes<0>*)<sym> = t531;

    // 0x141348818: cmp esi, edi
    *(bytes<0>*)<sym> = t532;

    // 0x141348822: mov r8d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t494;

    // 0x14134882c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t533;

    // 0x14134883c: cmp eax, r15d
    *(bytes<0>*)<sym> = t534;

    // 0x141348848: cmp r12d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x141348855: add ecx, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x141348857: neg ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141348859: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t538;

    // 0x14134887c: movzx eax, cl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x141348894: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xd8;
    *(uint8_t*)0x7fff001fee06 = 0x82;
    *(uint8_t*)0x7fff001fee05 = 0x3e;
    *(uint8_t*)0x7fff001fee04 = 0xfd;
    *(uint8_t*)0x7fff001fee03 = 0x6f;
    *(uint8_t*)0x7fff001fee02 = 0x2d;
    *(uint8_t*)0x7fff001fee01 = 0xb4;
    *(uint64_t*)0x7fff001fee00 = v8387;

    // 0x1413488a6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t541;
    *(uint8_t*)0x7fff001fee2e = t542;
    *(uint8_t*)0x7fff001fee2d = t543;
    *(uint8_t*)0x7fff001fee2c = t544;
    *(uint8_t*)0x7fff001fee2b = t545;
    *(uint8_t*)0x7fff001fee2a = t546;
    *(uint8_t*)0x7fff001fee29 = t547;
    *(uint64_t*)0x7fff001fee28 = v8420;

    // 0x1413488b4: mov ebx, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x1413488b6: and ebx, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x1413488b9: shl ebx, 6
    *(bytes<0>*)<sym> = t550;

    // 0x1413488bc: mov eax, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x1413488be: shl eax, 6
    *(bytes<0>*)<sym> = t551;

    // 0x1413488c6: and eax, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1413488c8: or eax, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x1413488d4: mov ecx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x1413488d6: and ecx, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x1413488d9: shl ecx, 6
    *(bytes<0>*)<sym> = t556;

    // 0x1413488dc: mov edi, esi
    *(bytes<0>*)<sym> = t554;

    // 0x1413488de: shl edi, 6
    *(bytes<0>*)<sym> = t557;

    // 0x1413488e1: and edi, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1413488e3: or edi, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x1413488e5: mov r8d, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x1413488eb: shr r8d, 0xe
    *(bytes<0>*)<sym> = t561;

    // 0x1413488ef: and r8d, 0x3f
    *(bytes<0>*)<sym> = t562;

    // 0x1413488f3: or r8d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1413488f6: cmp eax, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x1413488f8: adc r8d, 0
    *(bytes<0>*)<sym> = t565;

    // 0x1413488ff: shl r8d, 0x14
    *(bytes<0>*)<sym> = t566;

    // 0x141348903: or r8d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x141348910: lea r13d, [r8 + r9]
    *(bytes<0>*)<sym> = t568;

    // 0x141348914: and r8d, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x14134891d: sub r13d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141348926: and r10d, r15d
    *(bytes<0>*)<sym> = t571;

    // 0x141348929: and eax, 0x1fffc0
    *(bytes<0>*)<sym> = t572;

    // 0x141348933: and r9d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x141348936: and r13d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x141348942: cmp eax, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x141348948: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8700;

    // 0x141348953: mov ebx, eax
    *(bytes<0>*)<sym> = t576;

    // 0x141348955: shl ebx, 6
    *(bytes<0>*)<sym> = t577;

    // 0x141348958: and ebx, edx
    *(bytes<0>*)<sym> = t578;

    // 0x14134895d: shr r14d, 1
    *(bytes<0>*)<sym> = t579;

    // 0x141348960: and r11d, eax
    *(bytes<0>*)<sym> = t580;

    // 0x141348963: shl r11d, 6
    *(bytes<0>*)<sym> = t581;

    // 0x141348967: or ebx, r11d
    *(bytes<0>*)<sym> = t582;

    // 0x14134896a: shr esi, 0xe
    *(bytes<0>*)<sym> = t583;

    // 0x14134896d: and esi, 0x3f
    *(bytes<0>*)<sym> = t584;

    // 0x141348970: or esi, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x141348974: cmp ecx, edi
    *(bytes<0>*)<sym> = t586;

    // 0x141348979: cmp r10d, edi
    *(bytes<0>*)<sym> = t587;

    // 0x14134897c: adc edx, esi
    *(bytes<0>*)<sym> = t588;

    // 0x14134897e: and r15d, edx
    *(bytes<0>*)<sym> = t589;

    // 0x141348981: shl edx, 0x13
    *(bytes<0>*)<sym> = t590;

    // 0x141348984: or edx, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x141348990: and r12d, r14d
    *(bytes<0>*)<sym> = t592;

    // 0x141348997: lea edi, [rsi + r8]
    *(bytes<0>*)<sym> = t593;

    // 0x14134899b: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t594;

    // 0x1413489a1: and r10d, r14d
    *(bytes<0>*)<sym> = t595;

    // 0x1413489a7: cmp r13d, r9d
    *(bytes<0>*)<sym> = t596;

    // 0x1413489ae: mov dword ptr [rbp - 0x50], r14d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t597;

    // 0x1413489b2: and edx, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x1413489b5: add edx, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x1413489b8: sub ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x1413489c9: and r14d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1413489da: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t602;

    // 0x1413489e4: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t603;

    // 0x1413489e8: and r8d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x1413489ed: cmp r12d, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x1413489f4: shr eax, 0xe
    *(bytes<0>*)<sym> = t606;

    // 0x1413489f7: and eax, 0x3f
    *(bytes<0>*)<sym> = t607;

    // 0x141348a02: shl r12d, 6
    *(bytes<0>*)<sym> = t608;

    // 0x141348a06: or r12d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141348a09: or r8d, edi
    *(bytes<0>*)<sym> = t610;

    // 0x141348a0c: add r8d, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x141348a12: shr eax, 2
    *(bytes<0>*)<sym> = t612;

    // 0x141348a18: cmp r11d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x141348a1f: cmp r15d, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x141348a22: adc r9d, r12d
    *(bytes<0>*)<sym> = t615;

    // 0x141348a28: shl r11d, 0x12
    *(bytes<0>*)<sym> = t616;

    // 0x141348a2c: or r11d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x141348a32: lea r12d, [r8 + r11]
    *(bytes<0>*)<sym> = t618;

    // 0x141348a36: and r11d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x141348a3e: and r15d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x141348a44: and ebx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141348a4d: cmp r14d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x141348a65: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9194;

    // 0x141348a71: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t623;

    // 0x141348a7a: mov edx, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x141348a7c: and edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t625;

    // 0x141348a7f: or edx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x141348a81: add edx, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x141348a84: sub r12d, edx
    *(bytes<0>*)<sym> = t628;

    // 0x141348aa9: shr r9d, 3
    *(bytes<0>*)<sym> = t629;

    // 0x141348aad: mov r11d, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x141348ab9: and r10d, esi
    *(bytes<0>*)<sym> = t631;

    // 0x141348abc: cmp r15d, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x141348ad8: mov qword ptr [r12 + r11], r15
    *(uint8_t*)0x7fff001fed47 = 0x3d;
    *(uint8_t*)0x7fff001fed46 = 0xb0;
    *(uint8_t*)0x7fff001fed45 = 0x51;
    *(uint8_t*)0x7fff001fed44 = 0x1f;
    *(uint8_t*)0x7fff001fed43 = 0x60;
    *(uint8_t*)0x7fff001fed42 = 0x1e;
    *(uint8_t*)0x7fff001fed41 = 0x17;
    *(uint64_t*)0x7fff001fed40 = v9348;

    // 0x141348adc: mov esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t603;

    // 0x141348ae6: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t633;

    // 0x141348afa: cmp r10d, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x141348b05: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t635;

    // 0x141348b15: movzx eax, cl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x141348b61: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348b6e: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141348b9d: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348bb8: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348bc1: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141348c00: cmp r9d, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348c0e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141348c1d: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x141348c2e: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xdd;
    *(uint8_t*)0x7fff001fee46 = 0x31;
    *(uint8_t*)0x7fff001fee45 = 0x56;
    *(uint8_t*)0x7fff001fee44 = 0xe;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0x16;
    *(uint8_t*)0x7fff001fee41 = 0x75;
    *(uint64_t*)0x7fff001fee40 = v9873;

    // 0x141348c39: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9886;

    // 0x141348c42: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t638;
    *(uint8_t*)0x7fff001fee76 = t639;
    *(uint8_t*)0x7fff001fee75 = t640;
    *(uint8_t*)0x7fff001fee74 = t641;
    *(uint8_t*)0x7fff001fee73 = t642;
    *(uint8_t*)0x7fff001fee72 = t643;
    *(uint8_t*)0x7fff001fee71 = t644;
    *(uint64_t*)0x7fff001fee70 = v9899;

    // 0x141348c47: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v9500;

    // 0x141348c56: test edx, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x141348c94: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v10025;

    // 0x141348ca3: mov eax, edi
    *(bytes<0>*)<sym> = t659;

    // 0x141348d56: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v10282;

    // 0x141348dcf: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v10425;

    // 0x141348dea: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v10462;

    // 0x141348df2: mov qword ptr [r12 + 0x198], r13
    *(uint64_t*)0x7fff001fefd8 = v10388;

    // 0x141348e14: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10503;

    // 0x141348e30: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10532;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10660;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2644;
    *(uint8_t*)0x7fff001ff046 = v2645;
    *(uint8_t*)0x7fff001ff045 = v2646;
    *(uint8_t*)0x7fff001ff044 = v2647;
    *(uint8_t*)0x7fff001ff043 = v2648;
    *(uint8_t*)0x7fff001ff042 = v2649;
    *(uint8_t*)0x7fff001ff041 = v2650;
    *(uint8_t*)0x7fff001ff040 = v2651;
    *(uint8_t*)0x7fff001ff03f = v10471;
    *(uint8_t*)0x7fff001ff03e = v10472;
    *(uint8_t*)0x7fff001ff03d = v10473;
    *(uint8_t*)0x7fff001ff03c = v10474;
    *(uint8_t*)0x7fff001ff03b = v10475;
    *(uint8_t*)0x7fff001ff03a = v10476;
    *(uint8_t*)0x7fff001ff039 = v10477;
    *(uint128_t*)0x7fff001ff038 = v10746;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v10434;
    *(uint8_t*)0x7fff001ff026 = v10435;
    *(uint8_t*)0x7fff001ff025 = v10436;
    *(uint8_t*)0x7fff001ff024 = v10437;
    *(uint8_t*)0x7fff001ff023 = v10438;
    *(uint8_t*)0x7fff001ff022 = v10439;
    *(uint8_t*)0x7fff001ff021 = v10440;
    *(uint8_t*)0x7fff001ff020 = v10441;
    *(uint8_t*)0x7fff001ff01f = v2584;
    *(uint8_t*)0x7fff001ff01e = v2585;
    *(uint8_t*)0x7fff001ff01d = v2586;
    *(uint8_t*)0x7fff001ff01c = v2587;
    *(uint8_t*)0x7fff001ff01b = v2588;
    *(uint8_t*)0x7fff001ff01a = v2589;
    *(uint8_t*)0x7fff001ff019 = v2590;
    *(uint128_t*)0x7fff001ff018 = v10807;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2535;
    *(uint8_t*)0x7fff001feff6 = v2536;
    *(uint8_t*)0x7fff001feff5 = v2537;
    *(uint8_t*)0x7fff001feff4 = v2538;
    *(uint8_t*)0x7fff001feff3 = v2539;
    *(uint8_t*)0x7fff001feff2 = v2540;
    *(uint8_t*)0x7fff001feff1 = v2541;
    *(uint8_t*)0x7fff001feff0 = v2542;
    *(uint8_t*)0x7fff001fefef = v2524;
    *(uint8_t*)0x7fff001fefee = v2525;
    *(uint8_t*)0x7fff001fefed = v2526;
    *(uint8_t*)0x7fff001fefec = v2527;
    *(uint8_t*)0x7fff001fefeb = v2528;
    *(uint8_t*)0x7fff001fefea = v2529;
    *(uint8_t*)0x7fff001fefe9 = v2530;
    *(uint128_t*)0x7fff001fefe8 = v10898;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t670;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2494;
    *(uint8_t*)0x7fff001fefd6 = v2495;
    *(uint8_t*)0x7fff001fefd5 = v2496;
    *(uint8_t*)0x7fff001fefd4 = v2497;
    *(uint8_t*)0x7fff001fefd3 = v2498;
    *(uint8_t*)0x7fff001fefd2 = v2499;
    *(uint8_t*)0x7fff001fefd1 = v2500;
    *(uint8_t*)0x7fff001fefd0 = v2501;
    *(uint8_t*)0x7fff001fefcf = v2483;
    *(uint8_t*)0x7fff001fefce = v2484;
    *(uint8_t*)0x7fff001fefcd = v2485;
    *(uint8_t*)0x7fff001fefcc = v2486;
    *(uint8_t*)0x7fff001fefcb = v2487;
    *(uint8_t*)0x7fff001fefca = v2488;
    *(uint8_t*)0x7fff001fefc9 = v2489;
    *(uint128_t*)0x7fff001fefc8 = v10959;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t671;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2472;
    *(uint8_t*)0x7fff001fefc6 = v2473;
    *(uint8_t*)0x7fff001fefc5 = v2474;
    *(uint8_t*)0x7fff001fefc4 = v2475;
    *(uint8_t*)0x7fff001fefc3 = v2476;
    *(uint8_t*)0x7fff001fefc2 = v2477;
    *(uint8_t*)0x7fff001fefc1 = v2478;
    *(uint8_t*)0x7fff001fefc0 = v2479;
    *(uint8_t*)0x7fff001fefbf = v10291;
    *(uint8_t*)0x7fff001fefbe = v10292;
    *(uint8_t*)0x7fff001fefbd = v10293;
    *(uint8_t*)0x7fff001fefbc = v10294;
    *(uint8_t*)0x7fff001fefbb = v10295;
    *(uint8_t*)0x7fff001fefba = v10296;
    *(uint8_t*)0x7fff001fefb9 = v10297;
    *(uint128_t*)0x7fff001fefb8 = v10990;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v10034;
    *(uint8_t*)0x7fff001fefb6 = v10035;
    *(uint8_t*)0x7fff001fefb5 = v10036;
    *(uint8_t*)0x7fff001fefb4 = v10037;
    *(uint8_t*)0x7fff001fefb3 = v10038;
    *(uint8_t*)0x7fff001fefb2 = v10039;
    *(uint8_t*)0x7fff001fefb1 = v10040;
    *(uint8_t*)0x7fff001fefaf = v2431;
    *(uint8_t*)0x7fff001fefae = v2432;
    *(uint8_t*)0x7fff001fefad = v2433;
    *(uint8_t*)0x7fff001fefac = v2434;
    *(uint8_t*)0x7fff001fefab = v2435;
    *(uint8_t*)0x7fff001fefaa = v2436;
    *(uint8_t*)0x7fff001fefa9 = v2437;
    *(uint128_t*)0x7fff001fefa8 = v11021;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x3d;
    *(uint128_t*)0x7fff001fef88 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v9913;
    *(uint8_t*)0x7fff001fef56 = v9914;
    *(uint8_t*)0x7fff001fef55 = v9915;
    *(uint8_t*)0x7fff001fef54 = v9916;
    *(uint8_t*)0x7fff001fef53 = v9917;
    *(uint8_t*)0x7fff001fef52 = v9918;
    *(uint8_t*)0x7fff001fef51 = v9919;
    *(uint8_t*)0x7fff001fef4f = v2214;
    *(uint8_t*)0x7fff001fef4e = v2215;
    *(uint8_t*)0x7fff001fef4d = v2216;
    *(uint8_t*)0x7fff001fef4c = v2217;
    *(uint8_t*)0x7fff001fef4b = v2218;
    *(uint8_t*)0x7fff001fef4a = v2219;
    *(uint8_t*)0x7fff001fef49 = v2220;
    *(uint128_t*)0x7fff001fef48 = v11202;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t674;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2184;
    *(uint8_t*)0x7fff001fef26 = v2185;
    *(uint8_t*)0x7fff001fef25 = v2186;
    *(uint8_t*)0x7fff001fef24 = v2187;
    *(uint8_t*)0x7fff001fef23 = v2188;
    *(uint8_t*)0x7fff001fef22 = v2189;
    *(uint8_t*)0x7fff001fef21 = v2190;
    *(uint8_t*)0x7fff001fef20 = v2191;
    *(uint8_t*)0x7fff001fef1f = v2165;
    *(uint8_t*)0x7fff001fef1e = v2166;
    *(uint8_t*)0x7fff001fef1d = v2167;
    *(uint8_t*)0x7fff001fef1c = v2168;
    *(uint8_t*)0x7fff001fef1b = v2169;
    *(uint8_t*)0x7fff001fef1a = v2170;
    *(uint8_t*)0x7fff001fef19 = v2171;
    *(uint128_t*)0x7fff001fef18 = v11293;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x60;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x4;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t675;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2143;
    *(uint8_t*)0x7fff001fef06 = v2144;
    *(uint8_t*)0x7fff001fef05 = v2145;
    *(uint8_t*)0x7fff001fef04 = v2146;
    *(uint8_t*)0x7fff001fef03 = v2147;
    *(uint8_t*)0x7fff001fef02 = v2148;
    *(uint8_t*)0x7fff001fef01 = v2149;
    *(uint8_t*)0x7fff001feeff = v9902;
    *(uint8_t*)0x7fff001feefe = v9903;
    *(uint8_t*)0x7fff001feefd = v9904;
    *(uint8_t*)0x7fff001feefc = v9905;
    *(uint8_t*)0x7fff001feefb = v9906;
    *(uint8_t*)0x7fff001feefa = v9907;
    *(uint8_t*)0x7fff001feef9 = v9908;
    *(uint128_t*)0x7fff001feef8 = v11354;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x7dd31560eeb167596;

    // 0x1418b5645: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feec8 = v11499;

    // 0x1418b5656: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff068 = v11520;

    // 0x1414fd607: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x14cbd55fb0d1ca34;

    // 0x1414fd620: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdcb4d4aff65a21bc;

    // 0x1414fd72d: cmp r13, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x1414fd7c2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feecf = 0x89;
    *(uint8_t*)0x7fff001feece = 0x32;
    *(uint8_t*)0x7fff001feecd = 0xf9;
    *(uint8_t*)0x7fff001feecc = 0x55;
    *(uint8_t*)0x7fff001feecb = 0x2;
    *(uint8_t*)0x7fff001feeca = 0x1b;
    *(uint8_t*)0x7fff001feec9 = 0x92;
    *(uint64_t*)0x7fff001feec8 = v12375;

    // 0x1414fd7c6: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v12404;

    // 0x1414fd7e8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff067 = 0x78;
    *(uint8_t*)0x7fff001ff066 = 0xde;
    *(uint8_t*)0x7fff001ff065 = 0x93;
    *(uint8_t*)0x7fff001ff064 = 0xf0;
    *(uint8_t*)0x7fff001ff063 = 0x5e;
    *(uint8_t*)0x7fff001ff062 = 0x29;
    *(uint8_t*)0x7fff001ff061 = 0x82;
    *(uint64_t*)0x7fff001ff060 = v12447;

    // 0x1414fd807: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x1;
    *(uint8_t*)0x7fff001ff06b = 0x40;
    *(uint8_t*)0x7fff001ff06a = 0x3e;
    *(uint8_t*)0x7fff001ff069 = 0x74;
    *(uint64_t*)0x7fff001ff068 = v12488;

    // 0x140418cd6: call 0x14038d18e
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x41;
    *(uint8_t*)0x7fff001feec1 = 0x8c;
    *(uint64_t*)0x7fff001feec0 = 0x140418cdb;
```
