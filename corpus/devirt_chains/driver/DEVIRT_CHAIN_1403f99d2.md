# Devirtualized pseudocode — chain driver_1403f99d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f99d2` |
| seed | `0x36ae5d34a7765cb7` |
| insns_emulated | `4000` |
| expected_insns | `1472` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7017c0ab0ad76c5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1365 |
| raw mem_writes | 6336 |
| stmts after lifting | 7701 |
| constant-only writes before fold | 6640 |
| constant-only writes after fold  | 6640 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 5910 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x7017c0ab0ad7591a
   rcx = 0x0
   rdx = 0x140312370
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7017c0ab0ad76c60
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
   t53 = (v6445 - v5810)
   t54 = (v6477 + v6469)
   t55 = (v7287 - v7248)
   t56 = (v7311 - v7301)
   t57 = (v7289 - v7325)
   t58 = (v7301 + v7321)
   t59 = (v7369 - v7321)
   t60 = zext<?>(v7564)
   t61 = zext<?>(v7567)
   t62 = zext<?>(v7575)
   t63 = zext<?>(v7586)
   t64 = zext<?>(v7591)
   t65 = zext<?>(v7599)
   t66 = zext<?>(v7608)
   t67 = zext<?>(v7611)
   t68 = zext<?>(v7620)
   t69 = (v7628 >> 0x15)
   t70 = concat(0x0, ((v7646 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v7656)
   t72 = zext<?>(v7659)
   t73 = zext<?>(v7667)
   t74 = zext<?>(v7675)
   t75 = zext<?>(v7678)
   t76 = concat(0x0, (((~(v7695) & ~(v7699)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v7703)
   t78 = zext<?>(v7706)
   t79 = zext<?>(v7724)
   t80 = zext<?>(v7729)
   t81 = zext<?>(v7738)
   t82 = (v7739 << 0x15)
   t83 = (v7621 | v7751)
   t84 = zext<?>(v7765)
   t85 = zext<?>(v7773)
   t86 = (v7781 >> 0x2a)
   t87 = concat(0x0, ((v7802 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v7806)
   t89 = zext<?>(v7809)
   t90 = concat(0x0, ((v7826 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v7834)
   t92 = zext<?>(v7846)
   t93 = zext<?>(v7856)
   t94 = zext<?>(v7864)
   t95 = zext<?>(v7867)
   t96 = zext<?>(v7875)
   t97 = zext<?>(v7883)
   t98 = zext<?>(v7898)
   t99 = zext<?>(v7907)
  t100 = zext<?>(v7923)
  t101 = zext<?>(v7932)
  t102 = concat(0x0, ((v7953 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7957)
  t104 = zext<?>(v7960)
  t105 = concat(0x0, (((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7987)
  t107 = zext<?>(v7996)
  t108 = zext<?>(v8004)
  t109 = zext<?>(v8012)
  t110 = zext<?>(v8020)
  t111 = zext<?>(v8023)
  t112 = zext<?>(v8033)
  t113 = zext<?>(v8038)
  t114 = zext<?>(v8047)
  t115 = (v8048 << 0x2a)
  t116 = (v7758 & v8065)
  t117 = (v8067 | v8058)
  t118 = (v7539 >> 0x3f)
  t119 = zext<?>(v8090)
  t120 = zext<?>(v8093)
  t121 = zext<?>(v8101)
  t122 = concat(extract<63:8>(v8102), (extract<7:0>(v8081) ^ extract<7:0>(v8093)))
  t123 = concat(extract<63:8>(v8081), (extract<7:0>(v8081) & extract<7:0>(v8093)))
  t124 = concat(extract<63:8>(v8081), ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093))))
  t125 = zext<?>(v8127)
  t126 = zext<?>(v8137)
  t127 = zext<?>(v8145)
  t128 = zext<?>(v8153)
  t129 = concat(extract<63:8>(v7988), (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v8173)
  t131 = concat(extract<63:8>(v8174), (extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))))
  t132 = concat(extract<63:8>(v8174), ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0)))
  t133 = concat(0x1fcc, ((v8199 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((v7802 == 1) ? 0x1 : 0x0) & v7719))
  t135 = zext<?>(v8214)
  t136 = concat(extract<63:8>(v8215), (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719)))
  t137 = concat(0x0, ((v8229 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))))
  t139 = concat(0x0, ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v7908), (((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v7908), ((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))))
  t142 = concat(extract<63:8>(v7908), (((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))) ^ ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0))))
  t143 = concat(extract<63:8>(v8138), (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (((v7953 == 1) ? 0x1 : 0x0) & v7920))
  t145 = concat(0x0, ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920)))
  t146 = zext<?>(v8295)
  t147 = zext<?>(v8304)
  t148 = concat(extract<63:8>(v8305), ((v8318 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v8305), (((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))))
  t150 = ((extract<0:0>((v8074 >> 0x3f)) == 0) ? v8074 : (v8074 & (v8074 - 0x8000000000000000)))
  t151 = concat(extract<63:8>(v8305), ((((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))) | (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0)))
  t152 = concat(extract<63:8>(v8305), (((((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))) | (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0)) ^ (((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))) ^ ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0)))))
  t153 = zext<?>(v8367)
  t154 = (v8368 << 0x3f)
  t155 = (v8344 + v8370)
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
  t271 = zext<?>(v10046)
  t272 = (v10051 - v10087)
  t273 = (v10374 + v10366)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2986)
  t359 = extract<55:48>(v2986)
  t360 = extract<47:40>(v2986)
  t361 = extract<39:32>(v2986)
  t362 = extract<31:24>(v2986)
  t363 = extract<23:16>(v2986)
  t364 = extract<15:8>(v2986)
  t365 = extract<63:56>(v2999)
  t366 = extract<55:48>(v2999)
  t367 = extract<47:40>(v2999)
  t368 = extract<39:32>(v2999)
  t369 = extract<31:24>(v2999)
  t370 = extract<23:16>(v2999)
  t371 = extract<15:8>(v2999)
  t372 = extract<63:56>(v3012)
  t373 = extract<55:48>(v3012)
  t374 = extract<47:40>(v3012)
  t375 = extract<39:32>(v3012)
  t376 = extract<31:24>(v3012)
  t377 = extract<23:16>(v3012)
  t378 = extract<15:8>(v3012)
  t379 = extract<63:56>(v3038)
  t380 = extract<55:48>(v3038)
  t381 = extract<47:40>(v3038)
  t382 = extract<39:32>(v3038)
  t383 = extract<31:24>(v3038)
  t384 = extract<23:16>(v3038)
  t385 = extract<15:8>(v3038)
  t386 = extract<63:56>(v3051)
  t387 = extract<55:48>(v3051)
  t388 = extract<47:40>(v3051)
  t389 = extract<39:32>(v3051)
  t390 = extract<31:24>(v3051)
  t391 = extract<23:16>(v3051)
  t392 = extract<15:8>(v3051)
  t393 = extract<63:56>(v3064)
  t394 = extract<55:48>(v3064)
  t395 = extract<47:40>(v3064)
  t396 = extract<39:32>(v3064)
  t397 = extract<31:24>(v3064)
  t398 = extract<23:16>(v3064)
  t399 = extract<15:8>(v3064)
  t400 = (v6333 - v6340)
  t401 = extract<63:56>(v7439)
  t402 = extract<55:48>(v7439)
  t403 = extract<47:40>(v7439)
  t404 = extract<39:32>(v7439)
  t405 = extract<31:24>(v7439)
  t406 = extract<23:16>(v7439)
  t407 = extract<15:8>(v7439)
  t408 = extract<31:0>(v7539)
  t409 = (v7564 & 0xb8634)
  t410 = (v7567 + v7567)
  t411 = extract<31:0>((v7539 + v7584))
  t412 = (v7586 & 0x1fffff)
  t413 = -(v7575)
  t414 = extract<31:0>((v7539 + v7600))
  t415 = (v7608 + 0x1b8634)
  t416 = (v7611 & 0x1fffff)
  t417 = (v7591 - 0x1b8634)
  t418 = (v7656 >> 0x14)
  t419 = (v7659 & 0x1)
  t420 = extract<31:0>((v7668 + (v7630 * 0x2)))
  t421 = (v7675 & 0xb935d)
  t422 = (v7620 - v7591)
  t423 = extract<31:0>(v7701)
  t424 = extract<31:0>((v7654 + v7630))
  t425 = extract<31:0>((v7707 + v7722))
  t426 = (v7724 - v7678)
  t427 = (v7729 - v7703)
  t428 = (v7724 & 0x1fffff)
  t429 = (v7738 & 0x1fffff)
  t430 = (v7706 & 0x1fffff)
  t431 = extract<31:0>(v7804)
  t432 = (v7806 & extract<31:0>(v7709))
  t433 = (v7765 - 0x15c9ae)
  t434 = extract<31:0>(v7832)
  t435 = ((v7826 == 1) ? 0x1 : 0x0)
  t436 = (extract<31:0>(v7844) << 0x9)
  t437 = (v7846 & 0x1ffffe00)
  t438 = extract<31:0>((v7783 + v7857))
  t439 = (v7856 & extract<31:0>(v7783))
  t440 = (v7809 | v7834)
  t441 = (v7846 & 0x1ffe00)
  t442 = extract<31:24>(v7883)
  t443 = extract<23:16>(v7883)
  t444 = extract<15:8>(v7883)
  t445 = extract<7:0>(v7883)
  t446 = (v7875 + v7864)
  t447 = (v7898 - v7867)
  t448 = (v7678 + v7703)
  t449 = -(v7923)
  t450 = (v7932 & 0x1fffff)
  t451 = extract<31:0>(v7955)
  t452 = (v7957 & v7703)
  t453 = (v7773 - v7765)
  t454 = (v7864 - v7867)
  t455 = (v7960 | extract<31:0>(v7983))
  t456 = (extract<31:0>(v7630) >> 0x14)
  t457 = (v8004 & 0x1)
  t458 = extract<31:0>((v8013 + (v7988 * 0x2)))
  t459 = (v8020 & 0x1f994b)
  t460 = extract<31:0>((v7908 + v8031))
  t461 = (v8033 - v7996)
  t462 = (v8038 - v8023)
  t463 = extract<31:0>(v8088)
  t464 = (v8090 >> 0xc)
  t465 = extract<31:0>(v8081)
  t466 = (v7864 & 0x1fffff)
  t467 = (v7987 & 0x1fffff)
  t468 = (v8033 & 0x1fffff)
  t469 = (v8047 & 0x1fffff)
  t470 = (v7883 - v8127)
  t471 = (v8137 >> 0x14)
  t472 = (v8145 - 0x1fcca5)
  t473 = (v7907 & 0x1fffff)
  t474 = (v8137 - v8127)
  t475 = (v8153 - v8145)
  t476 = (v8023 + v7996)
  t477 = -(v8295)
  t478 = (v8304 & 0x1fffff)
  t479 = (((((v8318 == 1) ? 0x1 : 0x0) & ((((~(v7977) & ~(v7981)) == 1) ? 0x1 : 0x0) | (((v7953 == 1) ? 0x1 : 0x0) & v7920))) | (((~(v8273) & ~(v8277)) == 1) ? 0x1 : 0x0)) ^ (((((~(v8249) & ~(v8253)) == 1) ? 0x1 : 0x0) ^ ((extract<7:0>(v8173) ^ ((extract<7:0>(v8081) & extract<7:0>(v8093)) ^ (extract<7:0>(v8081) ^ extract<7:0>(v8093)))) ^ (((~(v8163) & ~(v8167)) == 1) ? 0x1 : 0x0))) ^ ((((v8229 == 1) ? 0x1 : 0x0) & (((v7826 == 1) ? 0x1 : 0x0) | (((v7802 == 1) ? 0x1 : 0x0) & v7719))) | ((v8199 == 1) ? 0x1 : 0x0))))
  t480 = zext<?>(v8366)
  t481 = extract<31:0>(v8441)
  t482 = (v8443 & 0x3ff)
  t483 = (v8446 << 0x6)
  t484 = (v8462 << 0x6)
  t485 = (v8465 & 0xf0000)
  t486 = (v8475 | v8454)
  t487 = extract<31:0>(v8495)
  t488 = (v8502 & 0x3ff)
  t489 = (v8505 << 0x6)
  t490 = (v8521 << 0x6)
  t491 = (v8524 & 0xf0000)
  t492 = (v8532 | v8513)
  t493 = extract<31:0>(v8493)
  t494 = (v8548 >> 0xe)
  t495 = (v8553 & 0x3f)
  t496 = (v8561 | v8540)
  t497 = (v8483 - v8454)
  t498 = (v8569 + zext<?>(v8579))
  t499 = (v8585 << 0x14)
  t500 = (v8596 | v8483)
  t501 = extract<31:0>((v8605 + v8614))
  t502 = (v8604 & extract<31:0>(v8614))
  t503 = (v8616 - v8619)
  t504 = (v8585 & 0xfffff)
  t505 = (v8604 & 0x1fffc0)
  t506 = (v8616 & 0x1fffff)
  t507 = (v8631 & 0x1fffff)
  t508 = (v8650 - v8660)
  t509 = extract<31:0>(v8715)
  t510 = (v8722 << 0x6)
  t511 = (v8725 & 0xf0000)
  t512 = (v8642 >> 0x1)
  t513 = (0x3ff & extract<31:0>(v8715))
  t514 = (v8751 << 0x6)
  t515 = (v8733 | v8759)
  t516 = (extract<31:0>(v8495) >> 0xe)
  t517 = (v8775 & 0x3f)
  t518 = (v8783 | v8767)
  t519 = (v8513 - v8540)
  t520 = (v8642 - v8540)
  t521 = ((extract<31:0>(v8814) + v8791) + zext<?>(v8818))
  t522 = (0xfffff & v8824)
  t523 = (v8824 << 0x13)
  t524 = (v8841 | v8743)
  t525 = (v8849 & 0x1fffff)
  t526 = extract<31:0>((v8869 + v8678))
  t527 = extract<31:0>((v8872 + v8850))
  t528 = (v8874 & 0x1fffff)
  t529 = (v8668 - v8660)
  t530 = extract<31:0>(v8902)
  t531 = (v8849 & extract<31:0>(v8678))
  t532 = (v8911 + extract<31:0>(v8902))
  t533 = (v8874 - v8919)
  t534 = (v8928 & 0x1fffff)
  t535 = (v8871 & 0x1fffff)
  t536 = extract<31:0>(v8986)
  t537 = (extract<31:0>(v8986) & extract<31:0>(v8869))
  t538 = (v8861 - v8879)
  t539 = (extract<31:0>(v8715) >> 0xe)
  t540 = (v9020 & 0x3f)
  t541 = (extract<31:0>(v9038) << 0x6)
  t542 = (v9045 | v9028)
  t543 = (v8995 | extract<31:0>(v9018))
  t544 = (v9061 + extract<31:0>(v8965))
  t545 = (v8833 >> 0x2)
  t546 = (v8759 - v8767)
  t547 = (v8833 - v8767)
  t548 = ((extract<31:0>(v9103) + v9053) + zext<?>(v9107))
  t549 = (v9113 << 0x12)
  t550 = (v9124 | v9080)
  t551 = extract<31:0>((v9070 + v9133))
  t552 = (v9132 & extract<31:0>(v8965))
  t553 = (v9132 & 0x1fffff)
  t554 = (v9142 & 0x1fffff)
  t555 = (v8955 - v8879)
  t556 = (v8919 & 0x1fffff)
  t557 = extract<31:0>(v9223)
  t558 = (v9225 & extract<31:0>(v8902))
  t559 = (v9228 | extract<31:0>(v9207))
  t560 = (v9236 + v9145)
  t561 = (v9142 - v9244)
  t562 = (v9113 >> 0x3)
  t563 = extract<31:0>(v9289)
  t564 = (v9253 & 0x1fffff)
  t565 = (v9155 - v9165)
  t566 = (v9069 & 0x1fffff)
  t567 = (v9328 - v9165)
  t568 = (v9244 & 0x1fffff)
  t569 = (((((v9439 == 1) ? 0x1 : 0x0) & ((((~(v9184) & ~(v9188)) == 1) ? 0x1 : 0x0) | (((v9221 == 1) ? 0x1 : 0x0) & v8908))) | (((~(v9412) & ~(v9416)) == 1) ? 0x1 : 0x0)) ^ (((((v9385 == 1) ? 0x1 : 0x0) & ((((~(v9012) & ~(v9016)) == 1) ? 0x1 : 0x0) | (((v8984 == 1) ? 0x1 : 0x0) & v8710))) | (((~(v9338) & ~(v9342)) == 1) ? 0x1 : 0x0)) ^ ((extract<7:0>(v9289) & extract<7:0>(v9296)) ^ (extract<7:0>(v9289) ^ extract<7:0>(v9296)))))
  t570 = zext<?>(v9464)
  t571 = extract<63:56>(v9886)
  t572 = extract<55:48>(v9886)
  t573 = extract<47:40>(v9886)
  t574 = extract<39:32>(v9886)
  t575 = extract<31:24>(v9886)
  t576 = extract<23:16>(v9886)
  t577 = extract<15:8>(v9886)
  t578 = extract<63:56>(v9500)
  t579 = extract<55:48>(v9500)
  t580 = extract<47:40>(v9500)
  t581 = extract<39:32>(v9500)
  t582 = extract<31:24>(v9500)
  t583 = extract<23:16>(v9500)
  t584 = extract<15:8>(v9500)
  t585 = extract<31:0>(v10044)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14258332b: mov rax, qword ptr [r12]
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

    // 0x141347879: imul rdx, r14
    rdx = v2926;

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

    // 0x14134791c: imul rdx, r14
    rdx = v3125;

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

    // 0x141347a97: imul rsi, r14
    rsi = v3593;

    // 0x141347aa5: mov rax, rcx
    rax = v3601;

    // 0x141347aa8: mov r12, rcx
    r12 = v3601;

    // 0x141347ac5: mov r11, rax
    r11 = v3648;

    // 0x141347ad5: imul rax, r14
    rax = v3677;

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

    // 0x141347b87: imul rax, r14
    rax = v3867;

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

    // 0x141347c19: imul rax, r14
    rax = v4045;

    // 0x141347c7f: add rsi, rdi
    rsi = v4140;

    // 0x141347c9a: mov rax, r10
    rax = v3583;

    // 0x141347cb3: mov rsi, r9
    rsi = v3706;

    // 0x141347cc4: add r8, rcx
    r8 = v4240;

    // 0x141347ce1: mov r9, r15
    r9 = v2807;

    // 0x141347cf4: mov r15, qword ptr [rbp - 0x38]
    r15 = v2895;

    // 0x141347cf8: imul rcx, r15
    rcx = v4286;

    // 0x141347d09: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3025;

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

    // 0x141347e2c: imul r10, r15
    r10 = v4690;

    // 0x141347e5a: mov r9, qword ptr [rbp - 8]
    r9 = v3706;

    // 0x141347e65: add r10, rax
    r10 = v4763;

    // 0x141347e72: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4274;

    // 0x141347e79: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2899;

    // 0x141347e7d: mov rcx, rbx
    rcx = v4790;

    // 0x141347e90: imul rdx, r15
    rdx = v4804;

    // 0x141347ec1: add r8, rsi
    r8 = v4867;

    // 0x141347ed5: mov rdx, rbx
    rdx = v4790;

    // 0x141347ef8: imul rcx, r15
    rcx = v4919;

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

    // 0x1413481e6: imul r10, rax
    r10 = v5791;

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

    // 0x1413482b9: lea r9, [r10 + rdi]
    r9 = v5810;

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
    r13 = t53;

    // 0x1413483f8: sub r13, rdi
    r13 = v6453;

    // 0x1413483fb: sub r13, rbx
    r13 = v6461;

    // 0x141348408: add rcx, r13
    rcx = t54;

    // 0x14134840b: mov rax, qword ptr [rbp - 0xb0]
    rax = v2961;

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
    rdx = t55;

    // 0x1413485de: add rax, rsi
    rax = v7248;

    // 0x1413485e1: mov rcx, rsi
    rcx = v7297;

    // 0x1413485e4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3012;

    // 0x1413485eb: sub rsi, rax
    rsi = t56;

    // 0x1413485ee: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7313;

    // 0x1413485f3: add rcx, rsi
    rcx = v7321;

    // 0x1413485f6: sub rdx, rcx
    rdx = t57;

    // 0x1413485f9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4274;

    // 0x141348605: mov r8, r11
    r8 = v7149;

    // 0x14134860e: add rax, rsi
    rax = t58;

    // 0x141348611: sub r8, rsi
    r8 = t59;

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
    rax = v7393;

    // 0x141348675: mov r8, qword ptr [rbp - 0x50]
    r8 = v2999;

    // 0x141348679: add rcx, r8
    rcx = v7539;

    // 0x141348684: mov ecx, r8d
    rcx = t60;

    // 0x141348687: and ecx, 0xb8634
    rcx = t61;

    // 0x14134868d: add ecx, ecx
    rcx = t62;

    // 0x141348694: lea eax, [r8 + rdx]
    rax = t63;

    // 0x14134869d: and eax, ebx
    rax = t64;

    // 0x14134869f: neg ecx
    rcx = t65;

    // 0x1413486a1: lea r14d, [r8 + rcx]
    r14 = t66;

    // 0x1413486a5: add r14d, 0x1b8634
    r14 = t67;

    // 0x1413486ac: and r14d, ebx
    r14 = t68;

    // 0x1413486af: mov rcx, r8
    rcx = v7539;

    // 0x1413486b2: shr rcx, 0x15
    rcx = t69;

    // 0x1413486ba: setb sil
    rsi = t70;

    // 0x1413486be: mov rdi, rsi
    rdi = v7652;

    // 0x1413486c1: mov edx, r8d
    rdx = t71;

    // 0x1413486c4: shr edx, 0x14
    rdx = t72;

    // 0x1413486c7: and edx, 1
    rdx = t73;

    // 0x1413486ca: lea esi, [rdx + rcx*2]
    rsi = t74;

    // 0x1413486cd: and esi, 0xb935d
    rsi = t75;

    // 0x1413486d8: seta dl
    rdx = t76;

    // 0x1413486db: mov r9d, edx
    r9 = t77;

    // 0x1413486de: lea edx, [rdi + rcx]
    rdx = t78;

    // 0x1413486e1: mov r12, rdi
    r12 = v7654;

    // 0x1413486ed: lea edi, [rdx + rax]
    rdi = t79;

    // 0x1413486f0: mov r15d, edi
    r15 = t79;

    // 0x1413486f3: sub edi, esi
    rdi = t80;

    // 0x1413486f5: sub edi, r9d
    rdi = t81;

    // 0x1413486f8: mov r10d, r9d
    r10 = t77;

    // 0x1413486fb: mov r11d, edi
    r11 = t81;

    // 0x1413486fe: shl rdi, 0x15
    rdi = t82;

    // 0x141348702: or r14, rdi
    r14 = t83;

    // 0x141348705: and r15d, ebx
    r15 = t84;

    // 0x141348708: and r11d, ebx
    r11 = t85;

    // 0x14134870b: mov r9, r8
    r9 = v7539;

    // 0x14134870e: shr r9, 0x2a
    r9 = t86;

    // 0x14134871b: sete r13b
    r13 = t87;

    // 0x14134871f: mov edx, r13d
    rdx = t88;

    // 0x141348722: and edx, r12d
    rdx = t89;

    // 0x14134872a: setb dil
    rdi = t90;

    // 0x14134872e: mov ebx, edi
    rbx = t91;

    // 0x141348736: mov rax, qword ptr [rbp - 0xd8]
    rax = v3064;

    // 0x14134873d: shl eax, 9
    rax = t92;

    // 0x141348740: mov r12d, eax
    r12 = t92;

    // 0x141348743: and eax, 0x1ffffe00
    rax = t93;

    // 0x141348748: lea edi, [r9 + rax]
    rdi = t94;

    // 0x14134874c: and eax, r9d
    rax = t95;

    // 0x14134874f: or edx, ebx
    rdx = t96;

    // 0x141348751: and r12d, 0x1ffe00
    r12 = t97;

    // 0x14134875f: add edx, edi
    rdx = t98;

    // 0x141348761: sub edx, eax
    rdx = t99;

    // 0x141348767: add esi, r10d
    rsi = t100;

    // 0x14134876a: neg esi
    rsi = t101;

    // 0x141348775: sete r9b
    r9 = t102;

    // 0x141348779: mov ebx, r9d
    rbx = t103;

    // 0x14134877c: and ebx, r10d
    rbx = t104;

    // 0x141348785: seta r10b
    r10 = t105;

    // 0x141348789: mov r15d, edi
    r15 = t94;

    // 0x14134878c: sub edi, eax
    rdi = t106;

    // 0x14134878e: or ebx, r10d
    rbx = t107;

    // 0x141348791: shr ecx, 0x14
    rcx = t108;

    // 0x141348794: and ecx, 1
    rcx = t109;

    // 0x141348797: lea ecx, [rcx + rdi*2]
    rcx = t110;

    // 0x14134879a: and ecx, 0x1f994b
    rcx = t111;

    // 0x1413487a5: lea r11d, [rdx + rax]
    r11 = t112;

    // 0x1413487a9: mov esi, r11d
    rsi = t112;

    // 0x1413487ac: sub r11d, ebx
    r11 = t113;

    // 0x1413487af: sub r11d, ecx
    r11 = t114;

    // 0x1413487b2: mov r12d, r11d
    r12 = t114;

    // 0x1413487b5: shl r11, 0x2a
    r11 = t115;

    // 0x1413487c3: and r14, rax
    r14 = t116;

    // 0x1413487c6: or r14, r11
    r14 = t117;

    // 0x1413487c9: shr r8, 0x3f
    r8 = t118;

    // 0x1413487cd: mov rax, qword ptr [rbp - 0xd8]
    rax = v3064;

    // 0x1413487d4: mov r11d, eax
    r11 = t119;

    // 0x1413487d7: shr r11d, 0xc
    r11 = t120;

    // 0x1413487db: mov eax, r8d
    rax = t121;

    // 0x1413487de: xor al, r11b
    rax = t122;

    // 0x1413487e1: and r8b, r11b
    r8 = t123;

    // 0x1413487e4: xor r8b, al
    r8 = t124;

    // 0x1413487ed: and r15d, r11d
    r15 = t125;

    // 0x1413487f0: mov eax, edi
    rax = t106;

    // 0x1413487f2: and eax, r11d
    rax = t126;

    // 0x1413487f5: and esi, r11d
    rsi = t127;

    // 0x1413487f8: and r12d, r11d
    r12 = t128;

    // 0x141348802: seta dil
    rdi = t129;

    // 0x141348806: mov r11d, eax
    r11 = t126;

    // 0x141348809: shr r11d, 0x14
    r11 = t130;

    // 0x14134880d: xor r11b, r8b
    r11 = t131;

    // 0x141348810: xor r11b, dil
    r11 = t132;

    // 0x14134881a: setb dil
    rdi = t133;

    // 0x14134881e: and r13b, byte ptr [rbp - 0x30]
    r13 = t134;

    // 0x141348822: mov r8d, dword ptr [rbp - 0xe0]
    r8 = t135;

    // 0x141348829: or r8b, r13b
    r8 = t136;

    // 0x141348832: sete r13b
    r13 = t137;

    // 0x141348836: and r13b, r8b
    r13 = t138;

    // 0x141348839: or r13b, dil
    r13 = t139;

    // 0x14134883f: seta dl
    rdx = t140;

    // 0x141348842: xor dl, r11b
    rdx = t141;

    // 0x141348845: xor dl, r13b
    rdx = t142;

    // 0x14134884b: seta al
    rax = t143;

    // 0x14134884e: and r9b, byte ptr [rbp - 0x28]
    r9 = t144;

    // 0x141348852: or r10b, r9b
    r10 = t145;

    // 0x141348855: add ecx, ebx
    rcx = t146;

    // 0x141348857: neg ecx
    rcx = t147;

    // 0x14134885f: sete cl
    rcx = t148;

    // 0x141348862: and cl, r10b
    rcx = t149;

    // 0x141348865: btr r14, 0x3f
    r14 = t150;

    // 0x14134886a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7493;

    // 0x14134886e: mov rdi, qword ptr [rbp - 8]
    rdi = v7549;

    // 0x141348872: sub rsi, rdi
    rsi = v8332;

    // 0x141348875: add rsi, r14
    rsi = v8330;

    // 0x141348878: or cl, al
    rcx = t151;

    // 0x14134887a: xor cl, dl
    rcx = t152;

    // 0x14134887c: movzx eax, cl
    rax = t153;

    // 0x14134887f: shl rax, 0x3f
    rax = t154;

    // 0x141348883: add rsi, rax
    rsi = t155;

    // 0x14134889d: mov rax, rdi
    rax = v8334;

    // 0x1413488a0: add rax, rcx
    rax = v8387;

    // 0x1413488a3: add rax, rsi
    rax = v8406;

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
    r14 = v9508;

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
    rdi = v9953;

    // 0x141348c6b: add rdi, rax
    rdi = v9951;

    // 0x141348c7f: add rdi, rax
    rdi = v9994;

    // 0x141348c82: mov r15, qword ptr [rbp - 0x10]
    r15 = v7417;

    // 0x141348c8a: mov r13, qword ptr [rbp - 0x30]
    r13 = v8387;

    // 0x141348c8e: add r14, r13
    r14 = v10015;

    // 0x141348c91: add r14, rdi
    r14 = v10011;

    // 0x141348c9c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3051;

    // 0x141348ca3: mov eax, edi
    rax = t271;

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

    // 0x141348cc4: imul r9, qword ptr [rbp - 0x120]
    r9 = v10075;

    // 0x141348ccc: add rcx, r9
    rcx = v10083;

    // 0x141348ccf: sub rax, rcx
    rax = t272;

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

    // 0x141348d0e: add rdx, rax
    rdx = v10146;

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

    // 0x141348d21: imul rax, r10
    rax = v10210;

    // 0x141348d28: mov r8, rax
    r8 = v10214;

    // 0x141348d2b: mov rax, rsi
    rax = v10194;

    // 0x141348d34: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5953;

    // 0x141348d3c: add rdx, rax
    rdx = v10218;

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
    rsi = t273;

    // 0x141348dae: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9194;

    // 0x141348db5: add rdx, r13
    rdx = v10366;

    // 0x141348db8: sub rdx, rsi
    rdx = v10390;

    // 0x141348dbb: mov r8, rsi
    r8 = v10384;

    // 0x141348dbe: mov rsi, r15
    rsi = v10009;

    // 0x141348dc5: or rsi, rbx
    rsi = v10246;

    // 0x141348dcc: add rsi, rax
    rsi = v10327;

    // 0x141348dd7: add r8, rcx
    r8 = v10356;

    // 0x141348de7: add rax, rdx
    rax = v10454;

    // 0x141348e38: mov rsi, rbx
    rsi = v10246;

    // 0x141348e3b: or rsi, r10
    rsi = v10212;

    // 0x141348e48: imul rax, rsi
    rax = v10560;

    // 0x141348e68: imul rsi, rdx
    rsi = v10580;

    // 0x141348e6c: sub rax, rcx
    rax = v10562;

    // 0x141348e7a: add rsi, rcx
    rsi = v10606;

    // 0x141348e7d: add rsi, rax
    rsi = v10614;

    // 0x141348e97: pop rbp
    rbp = v2057;

    // 0x1403d5b67: mov rsp, r12
    rsp = v9871;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9886;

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
    rsi = v9500;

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
    rax = v10282;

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
    rdi = v10425;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10462;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d5b77: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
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
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x1403f99e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14258333c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14258334d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413477c5: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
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
    *(bytes<0>*)<sym> = 0x920efef11bdddb7;

    // 0x141347846: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x920efef11bdddb8;

    // 0x14134785a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2899;

    // 0x141347864: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141347872: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x141347885: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t358;
    *(uint8_t*)0x7fff001fedae = t359;
    *(uint8_t*)0x7fff001fedad = t360;
    *(uint8_t*)0x7fff001fedac = t361;
    *(uint8_t*)0x7fff001fedab = t362;
    *(uint8_t*)0x7fff001fedaa = t363;
    *(uint8_t*)0x7fff001feda9 = t364;
    *(uint64_t*)0x7fff001feda8 = v2986;

    // 0x141347891: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t365;
    *(uint8_t*)0x7fff001fede6 = t366;
    *(uint8_t*)0x7fff001fede5 = t367;
    *(uint8_t*)0x7fff001fede4 = t368;
    *(uint8_t*)0x7fff001fede3 = t369;
    *(uint8_t*)0x7fff001fede2 = t370;
    *(uint8_t*)0x7fff001fede1 = t371;
    *(uint64_t*)0x7fff001fede0 = v2999;

    // 0x14134789d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t372;
    *(uint8_t*)0x7fff001fed6e = t373;
    *(uint8_t*)0x7fff001fed6d = t374;
    *(uint8_t*)0x7fff001fed6c = t375;
    *(uint8_t*)0x7fff001fed6b = t376;
    *(uint8_t*)0x7fff001fed6a = t377;
    *(uint8_t*)0x7fff001fed69 = t378;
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
    *(uint8_t*)0x7fff001fedb7 = t379;
    *(uint8_t*)0x7fff001fedb6 = t380;
    *(uint8_t*)0x7fff001fedb5 = t381;
    *(uint8_t*)0x7fff001fedb4 = t382;
    *(uint8_t*)0x7fff001fedb3 = t383;
    *(uint8_t*)0x7fff001fedb2 = t384;
    *(uint8_t*)0x7fff001fedb1 = t385;
    *(uint64_t*)0x7fff001fedb0 = v3038;

    // 0x1413478c7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t386;
    *(uint8_t*)0x7fff001fed4e = t387;
    *(uint8_t*)0x7fff001fed4d = t388;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint64_t*)0x7fff001fed48 = v3051;

    // 0x1413478d6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t393;
    *(uint8_t*)0x7fff001fed5e = t394;
    *(uint8_t*)0x7fff001fed5d = t395;
    *(uint8_t*)0x7fff001fed5c = t396;
    *(uint8_t*)0x7fff001fed5b = t397;
    *(uint8_t*)0x7fff001fed5a = t398;
    *(uint8_t*)0x7fff001fed59 = t399;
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
    *(bytes<0>*)<sym> = 0xf881302cdc677a30;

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
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v3817;

    // 0x141347b8b: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2895;

    // 0x141347bf4: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3984;

    // 0x141347c05: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x141347c89: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf0;
    *(uint64_t*)0x7fff001ff028 = v4152;

    // 0x141347cb6: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3706;

    // 0x141347d5c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0xd1;
    *(uint8_t*)0x7fff001feded = 0xda;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0x67;
    *(uint8_t*)0x7fff001fedea = 0x2;
    *(uint8_t*)0x7fff001fede9 = 0x74;
    *(uint64_t*)0x7fff001fede8 = v4274;

    // 0x141347da7: mov dword ptr [rdx + r8], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x4;
    *(uint32_t*)0x7fff001ff020 = 0x4;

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
    *(uint8_t*)0x7fff001fed37 = 0x18;
    *(uint8_t*)0x7fff001fed36 = 0x7d;
    *(uint8_t*)0x7fff001fed35 = 0xbd;
    *(uint8_t*)0x7fff001fed34 = 0x1d;
    *(uint8_t*)0x7fff001fed33 = 0x71;
    *(uint8_t*)0x7fff001fed32 = 0x5c;
    *(uint8_t*)0x7fff001fed31 = 0x3b;
    *(uint64_t*)0x7fff001fed30 = v4738;

    // 0x141347ec4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4879;

    // 0x141347f1f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4996;

    // 0x141347f68: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x46;
    *(uint8_t*)0x7fff001fed8e = 0x32;
    *(uint8_t*)0x7fff001fed8d = 0x92;
    *(uint8_t*)0x7fff001fed8c = 0x1d;
    *(uint8_t*)0x7fff001fed8b = 0xef;
    *(uint8_t*)0x7fff001fed8a = 0x68;
    *(uint8_t*)0x7fff001fed89 = 0x5b;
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
    *(uint8_t*)0x7fff001ff00f = 0x70;
    *(uint8_t*)0x7fff001ff00e = 0x17;
    *(uint8_t*)0x7fff001ff00d = 0xc0;
    *(uint8_t*)0x7fff001ff00c = 0xab;
    *(uint8_t*)0x7fff001ff00b = 0xa;
    *(uint8_t*)0x7fff001ff00a = 0xd7;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v4771;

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
    *(bytes<0>*)<sym> = t400;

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
    *(uint8_t*)0x7fff001feda7 = 0x9;
    *(uint8_t*)0x7fff001feda6 = 0x7e;
    *(uint8_t*)0x7fff001feda5 = 0x93;
    *(uint8_t*)0x7fff001feda4 = 0x34;
    *(uint8_t*)0x7fff001feda3 = 0x2e;
    *(uint8_t*)0x7fff001feda2 = 0x1e;
    *(uint8_t*)0x7fff001feda1 = 0xbc;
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
    *(uint8_t*)0x7fff001fed9f = t401;
    *(uint8_t*)0x7fff001fed9e = t402;
    *(uint8_t*)0x7fff001fed9d = t403;
    *(uint8_t*)0x7fff001fed9c = t404;
    *(uint8_t*)0x7fff001fed9b = t405;
    *(uint8_t*)0x7fff001fed9a = t406;
    *(uint8_t*)0x7fff001fed99 = t407;
    *(uint64_t*)0x7fff001fed98 = v7439;

    // 0x141348653: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7473;

    // 0x141348664: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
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
    *(uint64_t*)0x7fff001fee28 = v7549;

    // 0x141348684: mov ecx, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x141348687: and ecx, 0xb8634
    *(bytes<0>*)<sym> = t409;

    // 0x14134868d: add ecx, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x141348694: lea eax, [r8 + rdx]
    *(bytes<0>*)<sym> = t411;

    // 0x14134869d: and eax, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x14134869f: neg ecx
    *(bytes<0>*)<sym> = t413;

    // 0x1413486a1: lea r14d, [r8 + rcx]
    *(bytes<0>*)<sym> = t414;

    // 0x1413486a5: add r14d, 0x1b8634
    *(bytes<0>*)<sym> = t415;

    // 0x1413486ac: and r14d, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x1413486b8: cmp eax, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1413486c1: mov edx, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x1413486c4: shr edx, 0x14
    *(bytes<0>*)<sym> = t418;

    // 0x1413486c7: and edx, 1
    *(bytes<0>*)<sym> = t419;

    // 0x1413486ca: lea esi, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t420;

    // 0x1413486cd: and esi, 0xb935d
    *(bytes<0>*)<sym> = t421;

    // 0x1413486d5: cmp r14d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x1413486db: mov r9d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1413486de: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t424;

    // 0x1413486e4: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7654;

    // 0x1413486ed: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t425;

    // 0x1413486f3: sub edi, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1413486f5: sub edi, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x141348705: and r15d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x141348708: and r11d, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x141348715: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t430;

    // 0x14134871f: mov edx, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x141348722: and edx, r12d
    *(bytes<0>*)<sym> = t432;

    // 0x141348727: cmp r15d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x14134872e: mov ebx, edi
    *(bytes<0>*)<sym> = t434;

    // 0x141348730: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t435;
    *(uint32_t*)0x7fff001fed50 = t434;

    // 0x14134873d: shl eax, 9
    *(bytes<0>*)<sym> = t436;

    // 0x141348743: and eax, 0x1ffffe00
    *(bytes<0>*)<sym> = t437;

    // 0x141348748: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t438;

    // 0x14134874c: and eax, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x14134874f: or edx, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x141348751: and r12d, 0x1ffe00
    *(bytes<0>*)<sym> = t441;

    // 0x141348758: mov dword ptr [rbp - 0xdc], r12d
    *(uint8_t*)0x7fff001fed57 = t442;
    *(uint8_t*)0x7fff001fed56 = t443;
    *(uint8_t*)0x7fff001fed55 = t444;
    *(uint8_t*)0x7fff001fed54 = t445;
    *(uint32_t*)0x7fff001fed54 = v7883;

    // 0x14134875f: add edx, edi
    *(bytes<0>*)<sym> = t446;

    // 0x141348761: sub edx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x141348763: mov dword ptr [rbp - 0x28], r10d
    *(uint32_t*)0x7fff001fee08 = v7703;

    // 0x141348767: add esi, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x14134876a: neg esi
    *(bytes<0>*)<sym> = t449;

    // 0x14134876f: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t450;

    // 0x141348779: mov ebx, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x14134877c: and ebx, r10d
    *(bytes<0>*)<sym> = t452;

    // 0x141348782: cmp r11d, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x14134878c: sub edi, eax
    *(bytes<0>*)<sym> = t454;

    // 0x14134878e: or ebx, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x141348791: shr ecx, 0x14
    *(bytes<0>*)<sym> = t456;

    // 0x141348794: and ecx, 1
    *(bytes<0>*)<sym> = t457;

    // 0x141348797: lea ecx, [rcx + rdi*2]
    *(bytes<0>*)<sym> = t458;

    // 0x14134879a: and ecx, 0x1f994b
    *(bytes<0>*)<sym> = t459;

    // 0x1413487a5: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x1413487ac: sub r11d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x1413487af: sub r11d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1413487d4: mov r11d, eax
    *(bytes<0>*)<sym> = t463;

    // 0x1413487d7: shr r11d, 0xc
    *(bytes<0>*)<sym> = t464;

    // 0x1413487db: mov eax, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1413487ed: and r15d, r11d
    *(bytes<0>*)<sym> = t466;

    // 0x1413487f2: and eax, r11d
    *(bytes<0>*)<sym> = t467;

    // 0x1413487f5: and esi, r11d
    *(bytes<0>*)<sym> = t468;

    // 0x1413487f8: and r12d, r11d
    *(bytes<0>*)<sym> = t469;

    // 0x1413487fb: cmp dword ptr [rbp - 0xdc], r15d
    *(bytes<0>*)<sym> = t470;

    // 0x141348809: shr r11d, 0x14
    *(bytes<0>*)<sym> = t471;

    // 0x141348818: cmp esi, edi
    *(bytes<0>*)<sym> = t472;

    // 0x141348822: mov r8d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t434;

    // 0x14134882c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t473;

    // 0x14134883c: cmp eax, r15d
    *(bytes<0>*)<sym> = t474;

    // 0x141348848: cmp r12d, esi
    *(bytes<0>*)<sym> = t475;

    // 0x141348855: add ecx, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x141348857: neg ecx
    *(bytes<0>*)<sym> = t477;

    // 0x141348859: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t478;

    // 0x14134887c: movzx eax, cl
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x141348894: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8387;

    // 0x1413488a6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8420;

    // 0x1413488b4: mov ebx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1413488b6: and ebx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1413488b9: shl ebx, 6
    *(bytes<0>*)<sym> = t483;

    // 0x1413488bc: mov eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1413488be: shl eax, 6
    *(bytes<0>*)<sym> = t484;

    // 0x1413488c6: and eax, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1413488c8: or eax, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x1413488d4: mov ecx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1413488d6: and ecx, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x1413488d9: shl ecx, 6
    *(bytes<0>*)<sym> = t489;

    // 0x1413488dc: mov edi, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1413488de: shl edi, 6
    *(bytes<0>*)<sym> = t490;

    // 0x1413488e1: and edi, edx
    *(bytes<0>*)<sym> = t491;

    // 0x1413488e3: or edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1413488e5: mov r8d, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x1413488eb: shr r8d, 0xe
    *(bytes<0>*)<sym> = t494;

    // 0x1413488ef: and r8d, 0x3f
    *(bytes<0>*)<sym> = t495;

    // 0x1413488f3: or r8d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1413488f6: cmp eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1413488f8: adc r8d, 0
    *(bytes<0>*)<sym> = t498;

    // 0x1413488ff: shl r8d, 0x14
    *(bytes<0>*)<sym> = t499;

    // 0x141348903: or r8d, eax
    *(bytes<0>*)<sym> = t500;

    // 0x141348910: lea r13d, [r8 + r9]
    *(bytes<0>*)<sym> = t501;

    // 0x141348914: and r8d, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x14134891d: sub r13d, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x141348926: and r10d, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x141348929: and eax, 0x1fffc0
    *(bytes<0>*)<sym> = t505;

    // 0x141348933: and r9d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x141348936: and r13d, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x141348942: cmp eax, r9d
    *(bytes<0>*)<sym> = t508;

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
    *(bytes<0>*)<sym> = t509;

    // 0x141348955: shl ebx, 6
    *(bytes<0>*)<sym> = t510;

    // 0x141348958: and ebx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x14134895d: shr r14d, 1
    *(bytes<0>*)<sym> = t512;

    // 0x141348960: and r11d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x141348963: shl r11d, 6
    *(bytes<0>*)<sym> = t514;

    // 0x141348967: or ebx, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x14134896a: shr esi, 0xe
    *(bytes<0>*)<sym> = t516;

    // 0x14134896d: and esi, 0x3f
    *(bytes<0>*)<sym> = t517;

    // 0x141348970: or esi, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x141348974: cmp ecx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x141348979: cmp r10d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x14134897c: adc edx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x14134897e: and r15d, edx
    *(bytes<0>*)<sym> = t522;

    // 0x141348981: shl edx, 0x13
    *(bytes<0>*)<sym> = t523;

    // 0x141348984: or edx, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x141348990: and r12d, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x141348997: lea edi, [rsi + r8]
    *(bytes<0>*)<sym> = t526;

    // 0x14134899b: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t527;

    // 0x1413489a1: and r10d, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x1413489a7: cmp r13d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x1413489ae: mov dword ptr [rbp - 0x50], r14d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t530;

    // 0x1413489b2: and edx, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x1413489b5: add edx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x1413489b8: sub ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1413489c9: and r14d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1413489da: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t535;

    // 0x1413489e4: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t536;

    // 0x1413489e8: and r8d, esi
    *(bytes<0>*)<sym> = t537;

    // 0x1413489ed: cmp r12d, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x1413489f4: shr eax, 0xe
    *(bytes<0>*)<sym> = t539;

    // 0x1413489f7: and eax, 0x3f
    *(bytes<0>*)<sym> = t540;

    // 0x141348a02: shl r12d, 6
    *(bytes<0>*)<sym> = t541;

    // 0x141348a06: or r12d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x141348a09: or r8d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x141348a0c: add r8d, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x141348a12: shr eax, 2
    *(bytes<0>*)<sym> = t545;

    // 0x141348a18: cmp r11d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141348a1f: cmp r15d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x141348a22: adc r9d, r12d
    *(bytes<0>*)<sym> = t548;

    // 0x141348a28: shl r11d, 0x12
    *(bytes<0>*)<sym> = t549;

    // 0x141348a2c: or r11d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x141348a32: lea r12d, [r8 + r11]
    *(bytes<0>*)<sym> = t551;

    // 0x141348a36: and r11d, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x141348a3e: and r15d, eax
    *(bytes<0>*)<sym> = t553;

    // 0x141348a44: and ebx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x141348a4d: cmp r14d, r10d
    *(bytes<0>*)<sym> = t555;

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
    *(bytes<0>*)<sym> = t556;

    // 0x141348a7a: mov edx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x141348a7c: and edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t558;

    // 0x141348a7f: or edx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141348a81: add edx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x141348a84: sub r12d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141348aa9: shr r9d, 3
    *(bytes<0>*)<sym> = t562;

    // 0x141348aad: mov r11d, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x141348ab9: and r10d, esi
    *(bytes<0>*)<sym> = t564;

    // 0x141348abc: cmp r15d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141348ad8: mov qword ptr [r12 + r11], r15
    *(uint8_t*)0x7fff001fed47 = 0x46;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0x92;
    *(uint8_t*)0x7fff001fed44 = 0x1d;
    *(uint8_t*)0x7fff001fed43 = 0xef;
    *(uint8_t*)0x7fff001fed42 = 0x68;
    *(uint8_t*)0x7fff001fed41 = 0x5b;
    *(uint64_t*)0x7fff001fed40 = v9348;

    // 0x141348adc: mov esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t536;

    // 0x141348ae6: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t566;

    // 0x141348afa: cmp r10d, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x141348b05: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t568;

    // 0x141348b15: movzx eax, cl
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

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
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0x7e;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x34;
    *(uint8_t*)0x7fff001fee43 = 0x2e;
    *(uint8_t*)0x7fff001fee42 = 0x1e;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v9873;

    // 0x141348c39: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v9886;

    // 0x141348c42: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9899;

    // 0x141348c47: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t578;
    *(uint8_t*)0x7fff001feece = t579;
    *(uint8_t*)0x7fff001feecd = t580;
    *(uint8_t*)0x7fff001feecc = t581;
    *(uint8_t*)0x7fff001feecb = t582;
    *(uint8_t*)0x7fff001feeca = t583;
    *(uint8_t*)0x7fff001feec9 = t584;
    *(uint64_t*)0x7fff001feec8 = v9500;

    // 0x141348c56: test edx, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x141348c94: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v10025;

    // 0x141348ca3: mov eax, edi
    *(bytes<0>*)<sym> = t585;

    // 0x141348d56: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x70;
    *(uint8_t*)0x7fff001fef36 = 0x17;
    *(uint8_t*)0x7fff001fef35 = 0xc0;
    *(uint8_t*)0x7fff001fef34 = 0xab;
    *(uint8_t*)0x7fff001fef33 = 0xa;
    *(uint8_t*)0x7fff001fef32 = 0xd7;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v10282;

    // 0x141348dcf: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10425;

    // 0x141348dea: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x23;
    *(uint64_t*)0x7fff001fefb0 = v10462;

    // 0x141348df2: mov qword ptr [r12 + 0x198], r13
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10388;

    // 0x141348e14: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x38;
    *(uint8_t*)0x7fff001fefe6 = 0x82;
    *(uint8_t*)0x7fff001fefe5 = 0x43;
    *(uint8_t*)0x7fff001fefe4 = 0x1a;
    *(uint8_t*)0x7fff001fefe3 = 0x8f;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0x45;
    *(uint64_t*)0x7fff001fefe0 = v10503;

    // 0x141348e30: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0xa;
    *(uint64_t*)0x7fff001fefe8 = v10532;

    // 0x1403d5b6a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d5b6f;

    // 0x1403d5b77: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1403d5b7b;

    // 0x7017c0ab0ad76c5e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = 0x8e;
```
