# Devirtualized pseudocode — chain driver_14046c148

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046c148` |
| seed | `0xb2597d1566546f86` |
| insns_emulated | `4000` |
| expected_insns | `1689` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2575a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1595 |
| raw mem_writes | 6103 |
| stmts after lifting | 3354 |
| constant-only writes before fold | 1636 |
| constant-only writes after fold  | 1636 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 972 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2575c
```

## CSE common sub-expressions

```
    t1 = (v6435 ^ v6431)
    t2 = (v6437 * v6431)
    t3 = (v6448 >> 0x3c)
    t4 = (v6457 >> 0x20)
    t5 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
    t6 = (v6466 ^ v6444)
    t7 = (v6482 ^ v6480)
    t8 = (v6484 * v6480)
    t9 = (v6495 >> 0x3c)
   t10 = (v6504 >> 0x20)
   t11 = (v6506 >> (zext<64>(extract<7:0>(v6497)) & 0x3f))
   t12 = (v6473 * v6431)
   t13 = (v6513 ^ v6491)
   t14 = (v6524 * v6480)
   t15 = (v6520 ^ v6531)
   t16 = (v6544 ^ v6542)
   t17 = (v6548 * v6542)
   t18 = (v6559 >> 0x3c)
   t19 = (v6568 >> 0x20)
   t20 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
   t21 = (v6584 ^ v6535)
   t22 = (v6577 ^ v6555)
   t23 = (v6606 * v6542)
   t24 = (v6613 ^ v6531)
   t25 = (v6624 ^ v6617)
   t26 = (v6648 ^ v6646)
   t27 = (v6652 * v6646)
   t28 = (v6663 >> 0x3c)
   t29 = (v6672 >> 0x20)
   t30 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
   t31 = (v6681 ^ v6659)
   t32 = (v6688 * v6646)
   t33 = (v6695 ^ v6531)
   t34 = (v6706 ^ v6699)
   t35 = (v6817 | v6593)
   t36 = (v6819 | v6715)
   t37 = concat(0x0, ((v6831 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6837)
   t39 = (v6650 ^ v6856)
   t40 = (v6858 * v6856)
   t41 = (v6869 >> 0x3c)
   t42 = (v6878 >> 0x20)
   t43 = (v6880 >> (zext<64>(extract<7:0>(v6871)) & 0x3f))
   t44 = (v6887 ^ v6865)
   t45 = (v6894 * v6856)
   t46 = (v6901 ^ v6531)
   t47 = (v6923 - v6780)
   t48 = (v6925 - v6743)
   t49 = (v6941 - v6813)
   t50 = (v6961 ^ v6957)
   t51 = (v6963 * v6957)
   t52 = (v6974 >> 0x3c)
   t53 = (v6983 >> 0x20)
   t54 = (v6985 >> (zext<64>(extract<7:0>(v6976)) & 0x3f))
   t55 = (v6999 + v6949)
   t56 = (v6992 ^ v6970)
   t57 = (v7009 * v6957)
   t58 = (v7022 ^ v7020)
   t59 = (v7024 * v7020)
   t60 = (v7035 >> 0x3c)
   t61 = (v7044 >> 0x20)
   t62 = (v7046 >> (zext<64>(extract<7:0>(v7037)) & 0x3f))
   t63 = (v7053 ^ v7031)
   t64 = (v7060 * v7020)
   t65 = (v7067 ^ v7016)
   t66 = (v7078 ^ v7071)
   t67 = (v7089 ^ v7087)
   t68 = (v7091 * v7087)
   t69 = (v7102 >> 0x3c)
   t70 = (v7111 >> 0x20)
   t71 = (v7113 >> (zext<64>(extract<7:0>(v7104)) & 0x3f))
   t72 = (v7120 ^ v7098)
   t73 = (v7127 * v7087)
   t74 = (v7134 ^ v7016)
   t75 = (v7145 ^ v7138)
   t76 = (v7001 * v6838)
   t77 = (v6813 + v7156)
   t78 = -(v7188)
   t79 = (v7154 | v7080)
   t80 = concat(extract<63:8>(v7080), ((v7226 == 1) ? 0x1 : 0x0))
   t81 = (v7245 ^ v7241)
   t82 = (v7247 * v7241)
   t83 = (v7258 >> 0x3c)
   t84 = (v7267 >> 0x20)
   t85 = (v7269 >> (zext<64>(extract<7:0>(v7260)) & 0x3f))
   t86 = (v7276 ^ v7254)
   t87 = (v7283 * v7241)
   t88 = concat(extract<63:8>(v7080), (((v7226 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v7290 ^ v7016)
   t90 = (v7308 ^ v7301)
   t91 = concat(0x0, ((v7322 == 1) ? 0x1 : 0x0))
   t92 = (v7339 ^ v7337)
   t93 = (v7341 * v7337)
   t94 = (v7352 >> 0x3c)
   t95 = (v7361 >> 0x20)
   t96 = (v7363 >> (zext<64>(extract<7:0>(v7354)) & 0x3f))
   t97 = zext<?>(v7378)
   t98 = zext<?>(v7381)
   t99 = (v7370 ^ v7348)
  t100 = (v7391 * v7337)
  t101 = (v7398 ^ v7016)
  t102 = (v7402 - v7409)
  t103 = (v7411 - v7419)
  t104 = (v7431 - v7186)
  t105 = (v7439 - v7156)
  t106 = (v7447 - v7217)
  t107 = (v7463 + v7455)
  t108 = (v7564 - v7156)
  t109 = (v7465 * v7389)
  t110 = (v7572 - v7217)
  t111 = (v7597 - v7593)
  t112 = (v7613 + v7605)
  t113 = (v7631 + v7173)
  t114 = (v7639 + v7217)
  t115 = (v7647 + v7593)
  t116 = (v7663 + v7655)
  t117 = (v7665 + v7673)
  t118 = -(v7819)
  t119 = (v7768 - v7866)
  t120 = (v7906 | v6800)
  t121 = (v7908 | v7204)
  t122 = (v7926 | v7580)
  t123 = (v7940 * v7933)
  t124 = (v7890 + v7942)
  t125 = (v7898 - v7942)
  t126 = (v7973 + v7957)
  t127 = (v8034 - v8032)
  t128 = (v8067 | v7933)
  t129 = (v8074 * v8036)
  t130 = zext<?>(v8098)
  t131 = zext<?>(v8103)
  t132 = zext<?>(v8111)
  t133 = zext<?>(v8120)
  t134 = zext<?>(v8127)
  t135 = (v8136 >> 0x14)
  t136 = (v8145 >> 0x14)
  t137 = zext<?>(v8154)
  t138 = zext<?>(v8164)
  t139 = zext<?>(v8167)
  t140 = zext<?>(v8175)
  t141 = zext<?>(v8183)
  t142 = (v8191 >> 0x15)
  t143 = (v8200 >> 0x15)
  t144 = zext<?>(v8209)
  t145 = zext<?>(v8212)
  t146 = zext<?>(v8220)
  t147 = concat(0x0, (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v8255) & ~(v8259)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v8263)
  t150 = zext<?>(v8274)
  t151 = zext<?>(v8283)
  t152 = (v8284 << 0x15)
  t153 = (v8184 | v8294)
  t154 = (v8308 >> 0x29)
  t155 = (v8317 >> 0x29)
  t156 = zext<?>(v8326)
  t157 = zext<?>(v8349)
  t158 = zext<?>(v8357)
  t159 = (v8365 >> 0x2a)
  t160 = (v8385 >> 0x2a)
  t161 = zext<?>(v8394)
  t162 = zext<?>(v8397)
  t163 = zext<?>(v8412)
  t164 = concat(0x0, (((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8438)
  t166 = concat(0x0, ((v8459 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v8463)
  t168 = zext<?>(v8466)
  t169 = zext<?>(v8474)
  t170 = concat(0x0, (((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v8506)
  t172 = zext<?>(v8515)
  t173 = concat(0x0, ((v8536 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v8540)
  t175 = zext<?>(v8543)
  t176 = zext<?>(v8551)
  t177 = zext<?>(v8559)
  t178 = zext<?>(v8570)
  t179 = zext<?>(v8579)
  t180 = (v8580 << 0x2a)
  t181 = (v8301 & v8597)
  t182 = (v8599 | v8590)
  t183 = (v8613 >> 0x3f)
  t184 = (v8624 >> 0x3f)
  t185 = zext<?>(v8633)
  t186 = (v8641 >> 0x3e)
  t187 = (v8096 >> 0x3e)
  t188 = zext<?>(v8657)
  t189 = zext<?>(v8665)
  t190 = zext<?>(v8675)
  t191 = zext<?>(v8683)
  t192 = concat(0x1fff, (((~(v8693) & ~(v8697)) == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, ((((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0) | (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0))))
  t195 = zext<?>(v8715)
  t196 = concat(0x0, ((v8729 == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((v8729 == 1) ? 0x1 : 0x0) & ((((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0) | (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0)))))
  t198 = concat(0x0, ((((v8729 == 1) ? 0x1 : 0x0) & ((((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0) | (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0)))) | (((~(v8693) & ~(v8697)) == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, (((((v8729 == 1) ? 0x1 : 0x0) & ((((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0) | (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0)))) | (((~(v8693) & ~(v8697)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8665)))
  t200 = concat(0x1fff, (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((v8536 == 1) ? 0x1 : 0x0) & v8503))
  t202 = concat(0x0, ((((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0) | (((v8536 == 1) ? 0x1 : 0x0) & v8503)))
  t203 = zext<?>(v8778)
  t204 = zext<?>(v8787)
  t205 = concat(extract<63:8>(v8666), ((v8801 == 1) ? 0x1 : 0x0))
  t206 = concat(extract<63:8>(v8666), (((v8801 == 1) ? 0x1 : 0x0) & ((((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0) | (((v8536 == 1) ? 0x1 : 0x0) & v8503))))
  t207 = concat(extract<63:8>(v8666), ((((v8801 == 1) ? 0x1 : 0x0) & ((((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0) | (((v8536 == 1) ? 0x1 : 0x0) & v8503))) | (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v8666), (((((v8801 == 1) ? 0x1 : 0x0) & ((((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0) | (((v8536 == 1) ? 0x1 : 0x0) & v8503))) | (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0)) ^ (((((v8729 == 1) ? 0x1 : 0x0) & ((((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0) | (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0)))) | (((~(v8693) & ~(v8697)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8665))))
  t209 = zext<?>(v8827)
  t210 = (v8828 << 0x3f)
  t211 = ((extract<0:0>((v8606 >> 0x3f)) == 0) ? v8606 : (v8606 & (v8606 - 0x8000000000000000)))
  t212 = (v8838 | v8830)
  t213 = (v8847 * v8840)
  t214 = (v8840 - v8622)
  t215 = (v8863 - v8865)
  t216 = (v8865 + v8622)
  t217 = (v8885 + v8875)
  t218 = (v8849 - v8853)
  t219 = (v8853 + v8916)
  t220 = (v8855 - v8916)
  t221 = (v8936 | v7389)
  t222 = (v8928 * v8938)
  t223 = (v8956 + v8920)
  t224 = zext<?>(v8985)
  t225 = zext<?>(v8993)
  t226 = zext<?>(v9043)
  t227 = (v9058 >> 0x1c)
  t228 = zext<?>(v9087)
  t229 = zext<?>(v9090)
  t230 = concat(0x0, (((~(v9107) & ~(v9111)) == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, (((~(v9124) & ~(v9128)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v9132)
  t233 = zext<?>(v9143)
  t234 = zext<?>(v9151)
  t235 = zext<?>(v9160)
  t236 = zext<?>(v9169)
  t237 = (v9161 << 0x1c)
  t238 = (v9060 >> 0x38)
  t239 = concat(0x0, extract<7:0>(v9200))
  t240 = concat(0x0, (((~(v9218) & ~(v9222)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v9226)
  t242 = concat(extract<63:8>(v9227), ((v9240 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, ((((~(v9107) & ~(v9111)) == 1) ? 0x1 : 0x0) & ((v9240 == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, (((((~(v9107) & ~(v9111)) == 1) ? 0x1 : 0x0) & ((v9240 == 1) ? 0x1 : 0x0)) | (((~(v9218) & ~(v9222)) == 1) ? 0x1 : 0x0)))
  t245 = concat(extract<63:8>(v9170), (((~(v9260) & ~(v9264)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v9268)
  t247 = zext<?>(v9277)
  t248 = concat(0x0, ((v9291 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (extract<7:0>(v9200) + (((((~(v9107) & ~(v9111)) == 1) ? 0x1 : 0x0) & ((v9240 == 1) ? 0x1 : 0x0)) | (((~(v9218) & ~(v9222)) == 1) ? 0x1 : 0x0))))
  t250 = concat(0x0, ((((~(v9124) & ~(v9128)) == 1) ? 0x1 : 0x0) & ((v9291 == 1) ? 0x1 : 0x0)))
  t251 = concat(0x0, (((((~(v9124) & ~(v9128)) == 1) ? 0x1 : 0x0) & ((v9291 == 1) ? 0x1 : 0x0)) | (((~(v9260) & ~(v9264)) == 1) ? 0x1 : 0x0)))
  t252 = concat(0x0, ((((((~(v9124) & ~(v9128)) == 1) ? 0x1 : 0x0) & ((v9291 == 1) ? 0x1 : 0x0)) | (((~(v9260) & ~(v9264)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9200)))
  t253 = concat(0x0, ((extract<7:0>(v9200) + (((((~(v9107) & ~(v9111)) == 1) ? 0x1 : 0x0) & ((v9240 == 1) ? 0x1 : 0x0)) | (((~(v9218) & ~(v9222)) == 1) ? 0x1 : 0x0))) - ((((((~(v9124) & ~(v9128)) == 1) ? 0x1 : 0x0) & ((v9291 == 1) ? 0x1 : 0x0)) | (((~(v9260) & ~(v9264)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9200))))
  t254 = (v9341 & v9184)
  t255 = zext<?>(v9351)
  t256 = (v9352 << 0x38)
  t257 = (v9343 | v9354)
  t258 = (v9368 - v9361)
  t259 = (v9361 + v9391)
  t260 = zext<?>(v9418)
  t261 = (v9439 >> 0x1e)
  t262 = zext<?>(v9468)
  t263 = zext<?>(v9471)
  t264 = concat(0x0, (((~(v9488) & ~(v9492)) == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, (((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v9513)
  t267 = zext<?>(v9524)
  t268 = zext<?>(v9532)
  t269 = zext<?>(v9541)
  t270 = zext<?>(v9550)
  t271 = (v9542 << 0x1e)
  t272 = (v9581 >> 0x3c)
  t273 = concat(0x0, extract<7:0>(v9583))
  t274 = concat(0x0, (((~(v9601) & ~(v9605)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v9609)
  t276 = concat(extract<63:8>(v9610), ((v9623 == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, ((((~(v9488) & ~(v9492)) == 1) ? 0x1 : 0x0) & ((v9623 == 1) ? 0x1 : 0x0)))
  t278 = concat(0x0, (((((~(v9488) & ~(v9492)) == 1) ? 0x1 : 0x0) & ((v9623 == 1) ? 0x1 : 0x0)) | (((~(v9601) & ~(v9605)) == 1) ? 0x1 : 0x0)))
  t279 = concat(0x0, (((~(v9643) & ~(v9647)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v9651)
  t281 = zext<?>(v9660)
  t282 = concat(extract<63:8>(v9661), ((v9674 == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (extract<7:0>(v9583) + (((((~(v9488) & ~(v9492)) == 1) ? 0x1 : 0x0) & ((v9623 == 1) ? 0x1 : 0x0)) | (((~(v9601) & ~(v9605)) == 1) ? 0x1 : 0x0))))
  t284 = concat(0x0, ((((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0) & ((v9674 == 1) ? 0x1 : 0x0)))
  t285 = concat(0x0, (((((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0) & ((v9674 == 1) ? 0x1 : 0x0)) | (((~(v9643) & ~(v9647)) == 1) ? 0x1 : 0x0)))
  t286 = concat(0x0, ((((((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0) & ((v9674 == 1) ? 0x1 : 0x0)) | (((~(v9643) & ~(v9647)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583)))
  t287 = concat(0x0, ((extract<7:0>(v9583) + (((((~(v9488) & ~(v9492)) == 1) ? 0x1 : 0x0) & ((v9623 == 1) ? 0x1 : 0x0)) | (((~(v9601) & ~(v9605)) == 1) ? 0x1 : 0x0))) - ((((((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0) & ((v9674 == 1) ? 0x1 : 0x0)) | (((~(v9643) & ~(v9647)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583))))
  t288 = (v9565 & v9724)
  t289 = zext<?>(v9734)
  t290 = (v9735 << 0x3c)
  t291 = (v9726 - v9395)
  t292 = (v9755 + v9737)
  t293 = (v9783 - v9775)
  t294 = (v9785 * v7933)
  t295 = (v9808 + v9793)
  t296 = zext<?>(v9829)
  t297 = zext<?>(v9834)
  t298 = zext<?>(v9844)
  t299 = (v9861 >> 0x15)
  t300 = zext<?>(v9870)
  t301 = zext<?>(v9873)
  t302 = zext<?>(v9892)
  t303 = zext<?>(v9895)
  t304 = concat(0x0, (((~(v9931) & ~(v9935)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v9964)
  t306 = (v9965 << 0x15)
  t307 = zext<?>(v9991)
  t308 = zext<?>(v9999)
  t309 = (v10014 >> 0x2a)
  t310 = zext<?>(v10023)
  t311 = zext<?>(v10026)
  t312 = zext<?>(v10041)
  t313 = zext<?>(v10044)
  t314 = concat(0x0, (((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v10160)
  t316 = zext<?>(v10163)
  t317 = zext<?>(v10172)
  t318 = concat(0x0, ((v10193 == 1) ? 0x1 : 0x0))
  t319 = (v9982 & v10197)
  t320 = zext<?>(v10206)
  t321 = zext<?>(v10209)
  t322 = zext<?>(v10217)
  t323 = zext<?>(v10237)
  t324 = zext<?>(v10253)
  t325 = zext<?>(v10262)
  t326 = (v10254 << 0x2a)
  t327 = (v10199 | v10277)
  t328 = (v10311 >> 0x3f)
  t329 = zext<?>(v10320)
  t330 = concat(extract<63:8>(v10321), extract<7:0>(v10313))
  t331 = concat(extract<63:8>(v10330), (extract<7:0>(v10330) ^ extract<7:0>(v10313)))
  t332 = concat(extract<63:8>(v10330), 0x0)
  t333 = concat(0x0, (extract<7:0>(v10330) ^ extract<7:0>(v10313)))
  t334 = concat(extract<63:8>(v10330), (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, (((v10193 == 1) ? 0x1 : 0x0) & v9943))
  t336 = concat(0x0, ((((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0) | (((v10193 == 1) ? 0x1 : 0x0) & v9943)))
  t337 = zext<?>(v10432)
  t338 = zext<?>(v10441)
  t339 = concat(extract<63:8>(v10442), ((v10455 == 1) ? 0x1 : 0x0))
  t340 = concat(extract<63:8>(v10442), (((v10455 == 1) ? 0x1 : 0x0) & ((((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0) | (((v10193 == 1) ? 0x1 : 0x0) & v9943))))
  t341 = ((extract<0:0>((v10466 >> 0x3f)) == 0) ? v10466 : (v10466 & (v10466 - 0x8000000000000000)))
  t342 = (v10469 - v9395)
  t343 = concat(extract<63:8>(v10442), ((((v10455 == 1) ? 0x1 : 0x0) & ((((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0) | (((v10193 == 1) ? 0x1 : 0x0) & v9943))) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0)))
  t344 = concat(extract<63:8>(v10442), (((((v10455 == 1) ? 0x1 : 0x0) & ((((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0) | (((v10193 == 1) ? 0x1 : 0x0) & v9943))) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10330) ^ extract<7:0>(v10313))))
  t345 = zext<?>(v10494)
  t346 = (v10495 << 0x3f)
  t347 = (v10471 + v10497)
  t348 = (v10512 - v9793)
  t349 = (v10530 + v9810)
  t350 = (v10635 | v10637)
  t351 = (v10793 - v10781)
  t352 = (v10771 - v10781)
  t353 = (v10833 | v10528)
  t354 = (v10825 * v10837)
  t355 = (v10844 + v10817)
  t356 = -(v10887)
  t357 = (v10899 | v7221)
  t358 = concat(extract<63:8>(v10901), ((v10906 == 0) ? 0x1 : 0x0))
  t359 = (v10910 | v6586)
  t360 = (v10912 | v6626)
  t361 = concat(0x0, ((v10931 == 0) ? 0x1 : 0x0))
  t362 = concat(0x0, (((v10931 == 0) ? 0x1 : 0x0) & 0x40))
  t363 = concat(0x0, ((((v10931 == 0) ? 0x1 : 0x0) & 0x40) & ((v10906 == 0) ? 0x1 : 0x0)))
  t364 = zext<?>(v11073)
  t365 = (v11090 + v10887)
  t366 = (v11194 * v11202)
  t367 = (v11176 - v11204)
  t368 = (v11216 + v11208)
  t369 = (v11226 + v11204)
  t370 = (v11242 + v11234)
  t371 = (v11244 + v11254)
  t372 = (v11295 + v6905)
  t373 = (v11317 - v11313)
  t374 = (v11333 + v11325)
  t375 = (v11335 * v6838)
  t376 = (v11369 + v11343)
  t377 = (v11464 * v11202)
  t378 = -(v11472)
  t379 = (v11476 - v11486)
  t380 = (v11500 + v11490)
  t381 = (v11502 * v7389)
  t382 = (v11490 - v11510)
  t383 = (v11522 + v11514)
  t384 = (v11552 + v11472)
  t385 = (v11560 + v11498)
  t386 = (v11568 + v11510)
  t387 = (v11576 + v11532)
  t388 = (v11592 + v11584)
  t389 = (v11594 + v10935)
  t390 = (v11776 * v11774)
  t391 = (v11782 >> 0x20)
  t392 = (v11791 >> 0x3c)
  t393 = (v11784 >> (zext<64>(extract<7:0>(v11793)) & 0x3f))
  t394 = (v11800 ^ v11778)
  t395 = (v11809 * v11774)
  t396 = (v11816 ^ v11770)
  t397 = (v11772 << 0x30)
  t398 = (v11827 | v11666)
  t399 = (v11841 * v11820)
  t400 = -(v11843)
  t401 = (v11859 * v11820)
  t402 = (v11865 ^ v11770)
  t403 = (v11867 ^ v11861)
  t404 = (v11881 * v11820)
  t405 = (v11887 - v11883)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<63:56>(v3118)
  t491 = extract<55:48>(v3118)
  t492 = extract<47:40>(v3118)
  t493 = extract<39:32>(v3118)
  t494 = extract<31:24>(v3118)
  t495 = extract<23:16>(v3118)
  t496 = extract<15:8>(v3118)
  t497 = extract<63:56>(v3131)
  t498 = extract<55:48>(v3131)
  t499 = extract<47:40>(v3131)
  t500 = extract<39:32>(v3131)
  t501 = extract<31:24>(v3131)
  t502 = extract<23:16>(v3131)
  t503 = extract<15:8>(v3131)
  t504 = extract<63:56>(v3144)
  t505 = extract<55:48>(v3144)
  t506 = extract<47:40>(v3144)
  t507 = extract<39:32>(v3144)
  t508 = extract<31:24>(v3144)
  t509 = extract<23:16>(v3144)
  t510 = extract<15:8>(v3144)
  t511 = extract<63:56>(v3170)
  t512 = extract<55:48>(v3170)
  t513 = extract<47:40>(v3170)
  t514 = extract<39:32>(v3170)
  t515 = extract<31:24>(v3170)
  t516 = extract<23:16>(v3170)
  t517 = extract<15:8>(v3170)
  t518 = extract<63:56>(v3196)
  t519 = extract<55:48>(v3196)
  t520 = extract<47:40>(v3196)
  t521 = extract<39:32>(v3196)
  t522 = extract<31:24>(v3196)
  t523 = extract<23:16>(v3196)
  t524 = extract<15:8>(v3196)
  t525 = extract<63:56>(v3209)
  t526 = extract<55:48>(v3209)
  t527 = extract<47:40>(v3209)
  t528 = extract<39:32>(v3209)
  t529 = extract<31:24>(v3209)
  t530 = extract<23:16>(v3209)
  t531 = extract<15:8>(v3209)
  t532 = extract<63:56>(v3222)
  t533 = extract<55:48>(v3222)
  t534 = extract<47:40>(v3222)
  t535 = extract<39:32>(v3222)
  t536 = extract<31:24>(v3222)
  t537 = extract<23:16>(v3222)
  t538 = extract<15:8>(v3222)
  t539 = extract<63:56>(v5096)
  t540 = extract<55:48>(v5096)
  t541 = extract<47:40>(v5096)
  t542 = extract<39:32>(v5096)
  t543 = extract<31:24>(v5096)
  t544 = extract<23:16>(v5096)
  t545 = extract<15:8>(v5096)
  t546 = extract<63:56>(v6586)
  t547 = extract<55:48>(v6586)
  t548 = extract<47:40>(v6586)
  t549 = extract<39:32>(v6586)
  t550 = extract<31:24>(v6586)
  t551 = extract<23:16>(v6586)
  t552 = extract<15:8>(v6586)
  t553 = extract<63:56>(v6626)
  t554 = extract<55:48>(v6626)
  t555 = extract<47:40>(v6626)
  t556 = extract<39:32>(v6626)
  t557 = extract<31:24>(v6626)
  t558 = extract<23:16>(v6626)
  t559 = extract<15:8>(v6626)
  t560 = extract<63:56>(v6708)
  t561 = extract<55:48>(v6708)
  t562 = extract<47:40>(v6708)
  t563 = extract<39:32>(v6708)
  t564 = extract<31:24>(v6708)
  t565 = extract<23:16>(v6708)
  t566 = extract<15:8>(v6708)
  t567 = (extract<31:0>(v6835) & 0x1)
  t568 = extract<63:56>(v6838)
  t569 = extract<55:48>(v6838)
  t570 = extract<47:40>(v6838)
  t571 = extract<39:32>(v6838)
  t572 = extract<31:24>(v6837)
  t573 = extract<23:16>(v6837)
  t574 = extract<15:8>(v6837)
  t575 = extract<63:56>(v6905)
  t576 = extract<55:48>(v6905)
  t577 = extract<47:40>(v6905)
  t578 = extract<39:32>(v6905)
  t579 = extract<31:24>(v6905)
  t580 = extract<23:16>(v6905)
  t581 = extract<15:8>(v6905)
  t582 = extract<63:56>(v7173)
  t583 = extract<55:48>(v7173)
  t584 = extract<47:40>(v7173)
  t585 = extract<39:32>(v7173)
  t586 = extract<31:24>(v7173)
  t587 = extract<23:16>(v7173)
  t588 = extract<15:8>(v7173)
  t589 = extract<63:56>(v7221)
  t590 = extract<55:48>(v7221)
  t591 = extract<47:40>(v7221)
  t592 = extract<39:32>(v7221)
  t593 = extract<31:24>(v7221)
  t594 = extract<23:16>(v7221)
  t595 = extract<15:8>(v7221)
  t596 = extract<63:56>(v7317)
  t597 = extract<55:48>(v7317)
  t598 = extract<47:40>(v7317)
  t599 = extract<39:32>(v7317)
  t600 = extract<31:24>(v7317)
  t601 = extract<23:16>(v7317)
  t602 = extract<15:8>(v7317)
  t603 = (((v7226 == 1) ? 0x1 : 0x0) & 0x1)
  t604 = zext<?>(v7377)
  t605 = (extract<31:0>(v7335) & v7378)
  t606 = extract<63:56>(v7389)
  t607 = extract<55:48>(v7389)
  t608 = extract<47:40>(v7389)
  t609 = extract<39:32>(v7389)
  t610 = extract<31:24>(v7381)
  t611 = extract<23:16>(v7381)
  t612 = extract<15:8>(v7381)
  t613 = extract<63:56>(v7690)
  t614 = extract<55:48>(v7690)
  t615 = extract<47:40>(v7690)
  t616 = extract<39:32>(v7690)
  t617 = extract<31:24>(v7690)
  t618 = extract<23:16>(v7690)
  t619 = extract<15:8>(v7690)
  t620 = extract<63:56>(v7908)
  t621 = extract<55:48>(v7908)
  t622 = extract<47:40>(v7908)
  t623 = extract<39:32>(v7908)
  t624 = extract<31:24>(v7908)
  t625 = extract<23:16>(v7908)
  t626 = extract<15:8>(v7908)
  t627 = extract<63:56>(v7933)
  t628 = extract<55:48>(v7933)
  t629 = extract<47:40>(v7933)
  t630 = extract<39:32>(v7933)
  t631 = extract<31:24>(v7933)
  t632 = extract<23:16>(v7933)
  t633 = extract<15:8>(v7933)
  t634 = extract<63:56>(v7977)
  t635 = extract<55:48>(v7977)
  t636 = extract<47:40>(v7977)
  t637 = extract<39:32>(v7977)
  t638 = extract<31:24>(v7977)
  t639 = extract<23:16>(v7977)
  t640 = extract<15:8>(v7977)
  t641 = extract<63:56>(v8081)
  t642 = extract<55:48>(v8081)
  t643 = extract<47:40>(v8081)
  t644 = extract<39:32>(v8081)
  t645 = extract<31:24>(v8081)
  t646 = extract<23:16>(v8081)
  t647 = extract<15:8>(v8081)
  t648 = extract<31:0>(v8096)
  t649 = (v8098 & extract<31:0>(v8101))
  t650 = (v8103 + v8103)
  t651 = extract<31:0>((v8096 + v8032))
  t652 = (v8120 - v8111)
  t653 = (extract<31:0>(v8147) & extract<31:0>(v8138))
  t654 = (v8164 & 0x1fffff)
  t655 = (v8120 & 0x1fffff)
  t656 = (v8127 & 0x1fffff)
  t657 = extract<31:0>(v8202)
  t658 = (v8209 & 0x1fffff)
  t659 = (extract<31:0>(v8202) + extract<31:0>(v8193))
  t660 = (v8167 - v8175)
  t661 = (v8183 - v8175)
  t662 = (v8220 + extract<31:0>(v8244))
  t663 = (v8263 - v8154)
  t664 = (v8274 - extract<31:0>(v8261))
  t665 = (extract<31:0>(v8310) & extract<31:0>(v8319))
  t666 = extract<63:56>(v8327)
  t667 = extract<55:48>(v8327)
  t668 = extract<47:40>(v8327)
  t669 = extract<39:32>(v8327)
  t670 = extract<31:24>(v8326)
  t671 = extract<23:16>(v8326)
  t672 = extract<15:8>(v8326)
  t673 = (v8263 & 0x1fffff)
  t674 = (v8283 & 0x1fffff)
  t675 = extract<63:56>(v8367)
  t676 = extract<55:48>(v8367)
  t677 = extract<47:40>(v8367)
  t678 = extract<39:32>(v8367)
  t679 = extract<31:24>(v8367)
  t680 = extract<23:16>(v8367)
  t681 = extract<15:8>(v8367)
  t682 = extract<31:0>(v8387)
  t683 = (v8394 & 0x1fffff)
  t684 = extract<31:24>(v8397)
  t685 = extract<23:16>(v8397)
  t686 = extract<15:8>(v8397)
  t687 = (extract<31:0>(v8387) + extract<31:0>(v8367))
  t688 = (v8212 - v8349)
  t689 = (extract<31:0>(v8193) + extract<31:0>(v8244))
  t690 = (v8438 & 0x1fffff)
  t691 = extract<31:0>(v8461)
  t692 = (v8463 & extract<31:0>(v8244))
  t693 = (v8466 | extract<31:0>(v8436))
  t694 = (v8357 - v8349)
  t695 = extract<31:0>(v8261)
  t696 = (v8154 + extract<31:0>(v8261))
  t697 = -(v8506)
  t698 = (v8515 & 0x1fffff)
  t699 = extract<31:0>(v8538)
  t700 = (v8540 & extract<31:0>(v8261))
  t701 = (v8543 | extract<31:0>(v8497))
  t702 = (v8412 + v8474)
  t703 = (v8559 - v8326)
  t704 = (v8570 - v8551)
  t705 = (extract<31:0>(v8626) ^ extract<31:0>(v8615))
  t706 = (extract<31:0>(v8643) & extract<31:0>(v8650))
  t707 = (v8657 ^ v8633)
  t708 = (v8559 & 0x1fffff)
  t709 = (v8579 & 0x1fffff)
  t710 = (v8397 - v8675)
  t711 = (v8474 + extract<31:0>(v8367))
  t712 = (v8715 & 0x1fffff)
  t713 = (v8683 - v8675)
  t714 = (v8551 + v8326)
  t715 = -(v8778)
  t716 = (v8787 & 0x1fffff)
  t717 = (((((v8801 == 1) ? 0x1 : 0x0) & ((((~(v8491) & ~(v8495)) == 1) ? 0x1 : 0x0) | (((v8536 == 1) ? 0x1 : 0x0) & v8503))) | (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0)) ^ (((((v8729 == 1) ? 0x1 : 0x0) & ((((~(v8430) & ~(v8434)) == 1) ? 0x1 : 0x0) | (((v8459 == 1) ? 0x1 : 0x0) & (((~(v8238) & ~(v8242)) == 1) ? 0x1 : 0x0)))) | (((~(v8693) & ~(v8697)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8665)))
  t718 = zext<?>(v8826)
  t719 = extract<63:56>(v8889)
  t720 = extract<55:48>(v8889)
  t721 = extract<47:40>(v8889)
  t722 = extract<39:32>(v8889)
  t723 = extract<31:24>(v8889)
  t724 = extract<23:16>(v8889)
  t725 = extract<15:8>(v8889)
  t726 = extract<63:56>(v8938)
  t727 = extract<55:48>(v8938)
  t728 = extract<47:40>(v8938)
  t729 = extract<39:32>(v8938)
  t730 = extract<31:24>(v8938)
  t731 = extract<23:16>(v8938)
  t732 = extract<15:8>(v8938)
  t733 = extract<63:56>(v8960)
  t734 = extract<55:48>(v8960)
  t735 = extract<47:40>(v8960)
  t736 = extract<39:32>(v8960)
  t737 = extract<31:24>(v8960)
  t738 = extract<23:16>(v8960)
  t739 = extract<15:8>(v8960)
  t740 = extract<31:0>(v8983)
  t741 = extract<31:24>(v8983)
  t742 = extract<23:16>(v8983)
  t743 = extract<15:8>(v8983)
  t744 = (v8993 & 0xfffffff)
  t745 = extract<31:0>(v9062)
  t746 = -(v9043)
  t747 = (v9087 + extract<31:0>(v9113))
  t748 = (v9132 & 0xfffffff)
  t749 = (v9132 - v9090)
  t750 = (v9151 - extract<31:0>(v9130))
  t751 = (0xfffffff & v9160)
  t752 = -(v9143)
  t753 = (extract<31:0>(v9062) + extract<31:0>(v9113))
  t754 = (v9226 & 0xfffffff)
  t755 = (v9169 - v9143)
  t756 = (v9090 + extract<31:0>(v9130))
  t757 = -(v9268)
  t758 = (v9277 & 0xfffffff)
  t759 = ((extract<7:0>(v9200) + (((((~(v9107) & ~(v9111)) == 1) ? 0x1 : 0x0) & ((v9240 == 1) ? 0x1 : 0x0)) | (((~(v9218) & ~(v9222)) == 1) ? 0x1 : 0x0))) - ((((((~(v9124) & ~(v9128)) == 1) ? 0x1 : 0x0) & ((v9291 == 1) ? 0x1 : 0x0)) | (((~(v9260) & ~(v9264)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9200)))
  t760 = zext<?>(v9350)
  t761 = extract<63:56>(v9370)
  t762 = extract<55:48>(v9370)
  t763 = extract<47:40>(v9370)
  t764 = extract<39:32>(v9370)
  t765 = extract<31:24>(v9370)
  t766 = extract<23:16>(v9370)
  t767 = extract<15:8>(v9370)
  t768 = (v8993 & 0x3fffffff)
  t769 = extract<31:0>(v9441)
  t770 = -(v9418)
  t771 = (v9468 + extract<31:0>(v9494))
  t772 = (v9513 & 0x3fffffff)
  t773 = (v9513 - v9471)
  t774 = (v9532 - extract<31:0>(v9511))
  t775 = (0x3fffffff & v9541)
  t776 = -(v9524)
  t777 = (extract<31:0>(v9441) + extract<31:0>(v9494))
  t778 = (v9609 & 0x3fffffff)
  t779 = (v9550 - v9524)
  t780 = (v9471 + extract<31:0>(v9511))
  t781 = -(v9651)
  t782 = (v9660 & 0x3fffffff)
  t783 = ((extract<7:0>(v9583) + (((((~(v9488) & ~(v9492)) == 1) ? 0x1 : 0x0) & ((v9623 == 1) ? 0x1 : 0x0)) | (((~(v9601) & ~(v9605)) == 1) ? 0x1 : 0x0))) - ((((((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0) & ((v9674 == 1) ? 0x1 : 0x0)) | (((~(v9643) & ~(v9647)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9583)))
  t784 = zext<?>(v9733)
  t785 = extract<63:56>(v9395)
  t786 = extract<55:48>(v9395)
  t787 = extract<47:40>(v9395)
  t788 = extract<39:32>(v9395)
  t789 = extract<31:24>(v9395)
  t790 = extract<23:16>(v9395)
  t791 = extract<15:8>(v9395)
  t792 = extract<63:56>(v9793)
  t793 = extract<55:48>(v9793)
  t794 = extract<47:40>(v9793)
  t795 = extract<39:32>(v9793)
  t796 = extract<31:24>(v9793)
  t797 = extract<23:16>(v9793)
  t798 = extract<15:8>(v9793)
  t799 = extract<63:56>(v9810)
  t800 = extract<55:48>(v9810)
  t801 = extract<47:40>(v9810)
  t802 = extract<39:32>(v9810)
  t803 = extract<31:24>(v9810)
  t804 = extract<23:16>(v9810)
  t805 = extract<15:8>(v9810)
  t806 = extract<31:0>(v9437)
  t807 = (v9829 & 0x1fffff)
  t808 = (v8993 & 0x1fffff)
  t809 = extract<31:0>(v9863)
  t810 = (v9870 & 0x1fffff)
  t811 = -(v9844)
  t812 = extract<31:0>(v9937)
  t813 = -(extract<31:0>(v9937))
  t814 = (v9892 & 0x1fffff)
  t815 = (v9964 & 0x1fffff)
  t816 = extract<31:0>(v10016)
  t817 = (v10023 & 0x1fffff)
  t818 = extract<31:24>(v10026)
  t819 = extract<23:16>(v10026)
  t820 = extract<15:8>(v10026)
  t821 = (v9999 - v9991)
  t822 = (v9895 + v10160)
  t823 = -(v10163)
  t824 = (v10172 & 0x1fffff)
  t825 = extract<31:0>(v10195)
  t826 = (v10206 & v10160)
  t827 = (v10209 | extract<31:0>(v10141))
  t828 = (v10041 & 0x1fffff)
  t829 = -(v10217)
  t830 = (0x1fffff & v10253)
  t831 = extract<31:24>(v10262)
  t832 = extract<23:16>(v10262)
  t833 = extract<15:8>(v10262)
  t834 = extract<63:56>(v10284)
  t835 = extract<55:48>(v10284)
  t836 = extract<47:40>(v10284)
  t837 = extract<39:32>(v10284)
  t838 = extract<31:24>(v10284)
  t839 = extract<23:16>(v10284)
  t840 = extract<15:8>(v10284)
  t841 = extract<31:0>(v10313)
  t842 = (v10262 - v10237)
  t843 = (v10217 + v10044)
  t844 = -(v10432)
  t845 = (v10441 & 0x1fffff)
  t846 = (((((v10455 == 1) ? 0x1 : 0x0) & ((((~(v10118) & ~(v10122)) == 1) ? 0x1 : 0x0) | (((v10193 == 1) ? 0x1 : 0x0) & v9943))) | (((~(v10410) & ~(v10414)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10330) ^ extract<7:0>(v10313)))
  t847 = zext<?>(v10493)
  t848 = extract<63:56>(v10534)
  t849 = extract<55:48>(v10534)
  t850 = extract<47:40>(v10534)
  t851 = extract<39:32>(v10534)
  t852 = extract<31:24>(v10534)
  t853 = extract<23:16>(v10534)
  t854 = extract<15:8>(v10534)
  t855 = extract<63:56>(v10935)
  t856 = extract<55:48>(v10935)
  t857 = extract<47:40>(v10935)
  t858 = extract<39:32>(v10935)
  t859 = extract<31:24>(v10935)
  t860 = extract<23:16>(v10935)
  t861 = extract<15:8>(v10935)
  t862 = extract<63:56>(v10948)
  t863 = extract<55:48>(v10948)
  t864 = extract<47:40>(v10948)
  t865 = extract<39:32>(v10948)
  t866 = extract<31:24>(v10948)
  t867 = extract<23:16>(v10948)
  t868 = extract<15:8>(v10948)
  t869 = extract<63:56>(v10961)
  t870 = extract<55:48>(v10961)
  t871 = extract<47:40>(v10961)
  t872 = extract<39:32>(v10961)
  t873 = extract<31:24>(v10961)
  t874 = extract<23:16>(v10961)
  t875 = extract<15:8>(v10961)
  t876 = extract<63:56>(v10974)
  t877 = extract<55:48>(v10974)
  t878 = extract<47:40>(v10974)
  t879 = extract<39:32>(v10974)
  t880 = extract<31:24>(v10974)
  t881 = extract<23:16>(v10974)
  t882 = extract<15:8>(v10974)
  t883 = extract<63:56>(v10987)
  t884 = extract<55:48>(v10987)
  t885 = extract<47:40>(v10987)
  t886 = extract<39:32>(v10987)
  t887 = extract<31:24>(v10987)
  t888 = extract<23:16>(v10987)
  t889 = extract<15:8>(v10987)
  t890 = extract<63:56>(v10848)
  t891 = extract<55:48>(v10848)
  t892 = extract<47:40>(v10848)
  t893 = extract<39:32>(v10848)
  t894 = extract<31:24>(v10848)
  t895 = extract<23:16>(v10848)
  t896 = extract<15:8>(v10848)
  t897 = ((((v10931 == 0) ? 0x1 : 0x0) & 0x40) & ((v10906 == 0) ? 0x1 : 0x0))
  t898 = zext<?>(v11072)
  t899 = extract<63:56>(v11094)
  t900 = extract<55:48>(v11094)
  t901 = extract<47:40>(v11094)
  t902 = extract<39:32>(v11094)
  t903 = extract<31:24>(v11094)
  t904 = extract<23:16>(v11094)
  t905 = extract<15:8>(v11094)
  t906 = extract<63:56>(v11258)
  t907 = extract<55:48>(v11258)
  t908 = extract<47:40>(v11258)
  t909 = extract<39:32>(v11258)
  t910 = extract<31:24>(v11258)
  t911 = extract<23:16>(v11258)
  t912 = extract<15:8>(v11258)
  t913 = extract<63:56>(v11377)
  t914 = extract<55:48>(v11377)
  t915 = extract<47:40>(v11377)
  t916 = extract<39:32>(v11377)
  t917 = extract<31:24>(v11377)
  t918 = extract<23:16>(v11377)
  t919 = extract<15:8>(v11377)
  t920 = extract<63:56>(v11648)
  t921 = extract<55:48>(v11648)
  t922 = extract<47:40>(v11648)
  t923 = extract<39:32>(v11648)
  t924 = extract<31:24>(v11648)
  t925 = extract<23:16>(v11648)
  t926 = extract<15:8>(v11648)
  t927 = extract<63:56>(v11656)
  t928 = extract<55:48>(v11656)
  t929 = extract<47:40>(v11656)
  t930 = extract<39:32>(v11656)
  t931 = extract<31:24>(v11656)
  t932 = extract<23:16>(v11656)
  t933 = extract<15:8>(v11656)
  t934 = extract<63:56>(v11688)
  t935 = extract<55:48>(v11688)
  t936 = extract<47:40>(v11688)
  t937 = extract<39:32>(v11688)
  t938 = extract<31:24>(v11688)
  t939 = extract<23:16>(v11688)
  t940 = extract<15:8>(v11688)
  t941 = extract<63:56>(v11686)
  t942 = extract<55:48>(v11686)
  t943 = extract<47:40>(v11686)
  t944 = extract<39:32>(v11686)
  t945 = extract<31:24>(v11686)
  t946 = extract<23:16>(v11686)
  t947 = extract<15:8>(v11686)
  t948 = extract<7:0>(v11834)
  t949 = (0x2 * extract<7:0>(v11834))
  t950 = (0x3 * extract<7:0>(v11834))
  t951 = (0x4 * extract<7:0>(v11834))
  t952 = (0x5 * extract<7:0>(v11834))
  t953 = (0x6 * extract<7:0>(v11834))
  t954 = (0x7 * extract<7:0>(v11834))
  t955 = (0x8 * extract<7:0>(v11834))
  t956 = (0x9 * extract<7:0>(v11834))
  t957 = (0xa * extract<7:0>(v11834))
  t958 = (0xb * extract<7:0>(v11834))
  t959 = (0xc * extract<7:0>(v11834))
  t960 = (0xd * extract<7:0>(v11834))
  t961 = (0xe * extract<7:0>(v11834))
  t962 = (0xf * extract<7:0>(v11834))
  t963 = (0x10 * extract<7:0>(v11834))
  t964 = (0x11 * extract<7:0>(v11834))
  t965 = (0x12 * extract<7:0>(v11834))
  t966 = (0x13 * extract<7:0>(v11834))
  t967 = (0x14 * extract<7:0>(v11834))
  t968 = (0x15 * extract<7:0>(v11834))
  t969 = (0x16 * extract<7:0>(v11834))
  t970 = (0x17 * extract<7:0>(v11834))
  t971 = (0x18 * extract<7:0>(v11834))
  t972 = (0x19 * extract<7:0>(v11834))
  t973 = (0x1a * extract<7:0>(v11834))
  t974 = (0x1b * extract<7:0>(v11834))
  t975 = (0x1c * extract<7:0>(v11834))
  t976 = (0x1d * extract<7:0>(v11834))
  t977 = (0x1e * extract<7:0>(v11834))
  t978 = (0x1f * extract<7:0>(v11834))
  t979 = (0x20 * extract<7:0>(v11834))
  t980 = (0x21 * extract<7:0>(v11834))
  t981 = (0x22 * extract<7:0>(v11834))
  t982 = (0x23 * extract<7:0>(v11834))
  t983 = (0x24 * extract<7:0>(v11834))
  t984 = (0x25 * extract<7:0>(v11834))
  t985 = (0x26 * extract<7:0>(v11834))
  t986 = (0x27 * extract<7:0>(v11834))
  t987 = (0x28 * extract<7:0>(v11834))
  t988 = (0x29 * extract<7:0>(v11834))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14236441e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421d2755: mov rbp, rsp
    rbp = v2770;

    // 0x1421d275f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1421d2767: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1421d27ae: mov r8, r12
    r8 = v2673;

    // 0x1421d27bb: mov r12, rdx
    r12 = v2792;

    // 0x1421d27be: mov rsi, rcx
    rsi = v2867;

    // 0x1421d27d1: imul rdx, rdi
    rdx = v2889;

    // 0x1421d27f9: mov r10, rdi
    r10 = v2932;

    // 0x1421d2820: imul rdi, r10
    rdi = v2974;

    // 0x1421d286a: mov rsi, r11
    rsi = v2794;

    // 0x1421d2878: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x1421d2889: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x1421d2891: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x1421d2899: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x1421d28a7: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x1421d28b2: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v2051;

    // 0x1421d28c0: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2406;

    // 0x1421d28ce: mov rcx, qword ptr [r8 + 0x150]
    rcx = v2403;

    // 0x1421d28dc: mov rcx, qword ptr [r8 + 0x158]
    rcx = v2059;

    // 0x1421d28ea: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x1421d2912: imul rdi, rax
    rdi = v3029;

    // 0x1421d2931: mov rdi, rcx
    rdi = v3294;

    // 0x1421d2940: mov r11, rcx
    r11 = v3294;

    // 0x1421d295b: mov r9, r8
    r9 = v3339;

    // 0x1421d2967: mov r9, r11
    r9 = v3309;

    // 0x1421d29a4: and rdx, rax
    rdx = v3357;

    // 0x1421d29db: mov r8, r11
    r8 = v3309;

    // 0x1421d29de: xor r8, rdi
    r8 = v3484;

    // 0x1421d29e5: mov rcx, r8
    rcx = v3495;

    // 0x1421d29ec: mov rax, r8
    rax = v3495;

    // 0x1421d2a00: mov r15, r11
    r15 = v3309;

    // 0x1421d2a03: xor r15, r9
    r15 = v3524;

    // 0x1421d2a0a: mov rcx, r15
    rcx = v3535;

    // 0x1421d2a11: mov r13, r15
    r13 = v3535;

    // 0x1421d2a2c: mov rbx, rax
    rbx = v3571;

    // 0x1421d2a58: mov r9, r11
    r9 = v3309;

    // 0x1421d2a5b: xor r9, r8
    r9 = v3630;

    // 0x1421d2a62: mov rcx, r9
    rcx = v3652;

    // 0x1421d2a69: mov r15, r9
    r15 = v3652;

    // 0x1421d2a70: shr r15, cl
    r15 = v3667;

    // 0x1421d2aad: mov r9, r11
    r9 = v3309;

    // 0x1421d2ab0: xor r9, r8
    r9 = v3747;

    // 0x1421d2ab7: mov rcx, r9
    rcx = v3758;

    // 0x1421d2abe: mov r15, r9
    r15 = v3758;

    // 0x1421d2b27: sub r13, rsi
    r13 = v3886;

    // 0x1421d2b2a: mov r11, rsi
    r11 = v3878;

    // 0x1421d2b2d: imul r13, qword ptr [rbp - 0x38]
    r13 = v3905;

    // 0x1421d2b3c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2794;

    // 0x1421d2b50: mov r15, r14
    r15 = v3237;

    // 0x1421d2b53: xor r15, r8
    r15 = v3938;

    // 0x1421d2b5a: mov rcx, r15
    rcx = v3949;

    // 0x1421d2b61: mov rax, r15
    rax = v3949;

    // 0x1421d2b89: mov r15, r14
    r15 = v3237;

    // 0x1421d2b8c: xor r15, rsi
    r15 = v3999;

    // 0x1421d2b93: mov rcx, r15
    rcx = v4010;

    // 0x1421d2b9a: mov r8, r15
    r8 = v4010;

    // 0x1421d2bab: add r11, r9
    r11 = v3884;

    // 0x1421d2bb5: mov r9, rax
    r9 = v3995;

    // 0x1421d2bdb: mov rax, r14
    rax = v3237;

    // 0x1421d2bde: xor rax, rsi
    rax = v4107;

    // 0x1421d2be5: mov rcx, rax
    rcx = v4118;

    // 0x1421d2bec: mov r8, rax
    r8 = v4118;

    // 0x1421d2c2d: or rcx, r15
    rcx = v4087;

    // 0x1421d2c3d: mov rsi, r14
    rsi = v3237;

    // 0x1421d2c40: xor rsi, rdx
    rsi = v4234;

    // 0x1421d2c47: mov rcx, rsi
    rcx = v4245;

    // 0x1421d2c4e: mov r8, rsi
    r8 = v4245;

    // 0x1421d2ca9: imul rdi, rcx
    rdi = v3980;

    // 0x1421d2cad: mov r9, qword ptr [rbp - 0x100]
    r9 = v3860;

    // 0x1421d2cbb: imul rdx, qword ptr [rbp - 0x48]
    rdx = v4381;

    // 0x1421d2cea: mov rsi, r14
    rsi = v3237;

    // 0x1421d2ced: xor rsi, rax
    rsi = v4428;

    // 0x1421d2cf4: mov rcx, rsi
    rcx = v4439;

    // 0x1421d2cfb: mov rdi, rsi
    rdi = v4439;

    // 0x1421d2d0f: mov r15, r14
    r15 = v3237;

    // 0x1421d2d12: xor r15, r10
    r15 = v4468;

    // 0x1421d2d19: mov rcx, r15
    rcx = v4479;

    // 0x1421d2d20: mov r11, r15
    r11 = v4479;

    // 0x1421d2d52: mov rdi, r14
    rdi = v3237;

    // 0x1421d2d55: xor rdi, rsi
    rdi = v4546;

    // 0x1421d2d5c: mov rcx, rdi
    rcx = v4557;

    // 0x1421d2d63: mov r10, rdi
    r10 = v4557;

    // 0x1421d2d8b: mov r15, qword ptr [rbp - 0x50]
    r15 = v3886;

    // 0x1421d2d8f: sub r15, rdx
    r15 = v4624;

    // 0x1421d2d92: imul r15, qword ptr [rbp - 0x18]
    r15 = v4626;

    // 0x1421d2d97: lea rbx, [rdx + rbp]
    rbx = v2782;

    // 0x1421d2da7: or rcx, rax
    rcx = v4539;

    // 0x1421d2db8: mov rax, r14
    rax = v3237;

    // 0x1421d2dbb: xor rax, rdi
    rax = v4672;

    // 0x1421d2dc2: mov rcx, rax
    rcx = v4683;

    // 0x1421d2dc9: mov r10, rax
    r10 = v4683;

    // 0x1421d2df4: imul r8, rax
    r8 = v4420;

    // 0x1421d2df8: mov r11, rax
    r11 = v4744;

    // 0x1421d2dfb: sub r8, rdx
    r8 = v4751;

    // 0x1421d2e0b: mov rsi, r14
    rsi = v3237;

    // 0x1421d2e0e: xor rsi, rax
    rsi = v4773;

    // 0x1421d2e15: mov rcx, rsi
    rcx = v4784;

    // 0x1421d2e1c: mov rdx, rsi
    rdx = v4784;

    // 0x1421d2e33: mov r10, r14
    r10 = v3237;

    // 0x1421d2e36: xor r10, rdi
    r10 = v4820;

    // 0x1421d2e3d: mov rcx, r10
    rcx = v4831;

    // 0x1421d2e44: mov rsi, r10
    rsi = v4831;

    // 0x1421d2e66: mov rdi, r14
    rdi = v3237;

    // 0x1421d2e69: xor rdi, rax
    rdi = v4882;

    // 0x1421d2e70: mov rcx, rdi
    rcx = v4893;

    // 0x1421d2e77: mov r10, rdi
    r10 = v4893;

    // 0x1421d2ea5: imul r8, qword ptr [rbp - 0x10]
    r8 = v4765;

    // 0x1421d2ebc: mov rdi, r14
    rdi = v3237;

    // 0x1421d2ebf: xor rdi, rsi
    rdi = v4978;

    // 0x1421d2ec6: mov rcx, rdi
    rcx = v4989;

    // 0x1421d2ecd: mov r10, rdi
    r10 = v4989;

    // 0x1421d2f15: mov rax, r10
    rax = v5073;

    // 0x1421d2f1c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3196;

    // 0x1421d2f23: lea r15, [rax + rcx]
    r15 = v5094;

    // 0x1421d2f2e: mov rcx, rax
    rcx = v5090;

    // 0x1421d2f31: mov rax, rsi
    rax = v5055;

    // 0x1421d2f3f: sub rdi, rax
    rdi = v5124;

    // 0x1421d2f42: mov r10, qword ptr [rbp - 0x110]
    r10 = v4326;

    // 0x1421d2f4d: add rdi, rax
    rdi = v5113;

    // 0x1421d2f57: sub rcx, rdi
    rcx = v5109;

    // 0x1421d2f5a: mov rax, qword ptr [rbp - 0x30]
    rax = v4050;

    // 0x1421d2f5e: add rcx, qword ptr [r13 + rax]
    rcx = v3440;

    // 0x1421d2f7c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2794;

    // 0x1421d2fb0: imul rcx, r10
    rcx = v5224;

    // 0x1421d2fbb: mov r13, qword ptr [rbp - 0x48]
    r13 = v2850;

    // 0x1421d2fbf: imul rax, r13
    rax = v5267;

    // 0x1421d2fe3: mov r15, qword ptr [rbp - 0x50]
    r15 = v3886;

    // 0x1421d2fe7: mov rcx, r15
    rcx = v5316;

    // 0x1421d2fea: sub rcx, rax
    rcx = v5318;

    // 0x1421d2fed: mov r8, r11
    r8 = v4755;

    // 0x1421d2ff4: imul rsi, r11
    rsi = v5308;

    // 0x1421d2ff8: sub rsi, rax
    rsi = v5341;

    // 0x1421d2ffb: add rax, rbp
    rax = v2782;

    // 0x1421d3004: mov r12, qword ptr [rbp - 0x18]
    r12 = v3105;

    // 0x1421d3008: imul rcx, r12
    rcx = v5320;

    // 0x1421d3020: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3157;

    // 0x1421d306c: imul rcx, r10
    rcx = v5444;

    // 0x1421d3070: mov r11, r10
    r11 = v5136;

    // 0x1421d3076: imul rax, r13
    rax = v5489;

    // 0x1421d309a: mov rcx, r15
    rcx = v5316;

    // 0x1421d309d: sub rcx, rax
    rcx = v5536;

    // 0x1421d30a0: imul rsi, r8
    rsi = v5528;

    // 0x1421d30a4: sub rsi, rax
    rsi = v5546;

    // 0x1421d30a7: add rax, rbp
    rax = v2782;

    // 0x1421d30b0: imul rcx, r12
    rcx = v5538;

    // 0x1421d30c1: mov r15, rsi
    r15 = v5597;

    // 0x1421d30ee: imul rsi, r13
    rsi = v5635;

    // 0x1421d30ff: mov r12, rdi
    r12 = v5205;

    // 0x1421d312c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2932;

    // 0x1421d3130: imul rdi, rbx
    rdi = v5676;

    // 0x1421d314f: mov rsi, r14
    rsi = v3237;

    // 0x1421d3152: xor rsi, rax
    rsi = v5735;

    // 0x1421d3159: mov rcx, rsi
    rcx = v5757;

    // 0x1421d3160: mov rdi, rsi
    rdi = v5757;

    // 0x1421d316d: mov r10, rdi
    r10 = v5786;

    // 0x1421d317a: xor r14, rsi
    r14 = v5795;

    // 0x1421d3181: mov rcx, r14
    rcx = v5804;

    // 0x1421d3188: mov r8, r14
    r8 = v5804;

    // 0x1421d31c3: sub r8, rsi
    r8 = v5866;

    // 0x1421d31d3: imul rax, r11
    rax = v5897;

    // 0x1421d31d7: mov r11, rax
    r11 = v5905;

    // 0x1421d31e4: mov rax, qword ptr [rbp - 0x30]
    rax = v5190;

    // 0x1421d31e8: mov r8, rax
    r8 = v5913;

    // 0x1421d31eb: xor r8, rdi
    r8 = v5911;

    // 0x1421d31f2: mov rcx, r8
    rcx = v5924;

    // 0x1421d31f9: mov rdx, r8
    rdx = v5924;

    // 0x1421d3203: add r11, rsi
    r11 = v5909;

    // 0x1421d3217: mov rdi, rax
    rdi = v5913;

    // 0x1421d321a: mov r9, rax
    r9 = v5913;

    // 0x1421d321d: xor rdi, rsi
    rdi = v5972;

    // 0x1421d3224: mov rcx, rdi
    rcx = v5985;

    // 0x1421d322b: mov r8, rdi
    r8 = v5985;

    // 0x1421d324c: mov r10, rax
    r10 = v6034;

    // 0x1421d3260: mov r8, r9
    r8 = v5976;

    // 0x1421d3263: xor r8, rdi
    r8 = v6054;

    // 0x1421d326a: mov rcx, r8
    rcx = v6065;

    // 0x1421d3271: mov rsi, r8
    rsi = v6065;

    // 0x1421d328f: mov r8, r9
    r8 = v5976;

    // 0x1421d3292: xor r8, rdi
    r8 = v6112;

    // 0x1421d3299: mov rcx, r8
    rcx = v6123;

    // 0x1421d32a0: mov r9, r8
    r9 = v6123;

    // 0x1421d32b7: mov rsi, rax
    rsi = v6154;

    // 0x1421d32d8: mov rdi, rax
    rdi = v6194;

    // 0x1421d32e2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5394;

    // 0x1421d32e9: imul rcx, rbx
    rcx = v6214;

    // 0x1421d32f4: imul r15, rbx
    r15 = v5605;

    // 0x1421d3302: mov rdx, r13
    rdx = v5275;

    // 0x1421d330f: mov r13, r11
    r13 = v5953;

    // 0x1421d3315: imul r13, rax
    r13 = v6281;

    // 0x1421d3319: mov rcx, rsi
    rcx = v6161;

    // 0x1421d332c: mov rcx, rdx
    rcx = v6248;

    // 0x1421d334c: mov rax, qword ptr [rbp - 0x80]
    rax = v3309;

    // 0x1421d3350: xor rax, rsi
    rax = v6347;

    // 0x1421d3357: mov rcx, rax
    rcx = v6358;

    // 0x1421d335e: mov r9, rax
    r9 = v6358;

    // 0x1421d3393: mov rax, qword ptr [rbp - 0x78]
    rax = v3118;

    // 0x1421d3397: mov r10, rax
    r10 = v6433;

    // 0x1421d339a: xor r10, r9
    r10 = t1;

    // 0x1421d339d: imul r10, r9
    r10 = t2;

    // 0x1421d33a1: mov rcx, r10
    rcx = v6444;

    // 0x1421d33a4: shr rcx, 0x3c
    rcx = t3;

    // 0x1421d33a8: mov rsi, r10
    rsi = v6444;

    // 0x1421d33ab: shr rsi, 0x20
    rsi = t4;

    // 0x1421d33af: shr rsi, cl
    rsi = t5;

    // 0x1421d33b2: xor rsi, r10
    rsi = t6;

    // 0x1421d33bf: mov rbx, rax
    rbx = v6433;

    // 0x1421d33c2: xor rbx, r11
    rbx = t7;

    // 0x1421d33c5: imul rbx, r11
    rbx = t8;

    // 0x1421d33c9: mov rcx, rbx
    rcx = v6491;

    // 0x1421d33cc: shr rcx, 0x3c
    rcx = t9;

    // 0x1421d33d0: mov r10, rbx
    r10 = v6491;

    // 0x1421d33d3: shr r10, 0x20
    r10 = t10;

    // 0x1421d33d7: shr r10, cl
    r10 = t11;

    // 0x1421d33da: imul rsi, r9
    rsi = t12;

    // 0x1421d33de: xor r10, rbx
    r10 = t13;

    // 0x1421d33e1: imul r10, r11
    r10 = t14;

    // 0x1421d33e5: xor rsi, r10
    rsi = t15;

    // 0x1421d33f2: mov r11, rax
    r11 = v6433;

    // 0x1421d33f5: mov rdi, rax
    rdi = v6433;

    // 0x1421d33f8: xor r11, r9
    r11 = t16;

    // 0x1421d33fb: imul r11, r9
    r11 = t17;

    // 0x1421d33ff: mov rcx, r11
    rcx = v6555;

    // 0x1421d3402: shr rcx, 0x3c
    rcx = t18;

    // 0x1421d3406: mov rbx, r11
    rbx = v6555;

    // 0x1421d3409: shr rbx, 0x20
    rbx = t19;

    // 0x1421d340d: shr rbx, cl
    rbx = t20;

    // 0x1421d341a: xor rax, rsi
    rax = t21;

    // 0x1421d341d: mov r14, rax
    r14 = v6586;

    // 0x1421d3427: xor rbx, r11
    rbx = t22;

    // 0x1421d342a: imul rbx, r9
    rbx = t23;

    // 0x1421d342e: xor rbx, r10
    rbx = t24;

    // 0x1421d343b: xor rax, rbx
    rax = t25;

    // 0x1421d343e: mov r15, rax
    r15 = v6626;

    // 0x1421d3452: mov r9, rdi
    r9 = v6546;

    // 0x1421d3455: mov rbx, rdi
    rbx = v6546;

    // 0x1421d3458: xor r9, rsi
    r9 = t26;

    // 0x1421d345b: imul r9, rsi
    r9 = t27;

    // 0x1421d345f: mov rcx, r9
    rcx = v6659;

    // 0x1421d3462: shr rcx, 0x3c
    rcx = t28;

    // 0x1421d3466: mov r11, r9
    r11 = v6659;

    // 0x1421d3469: shr r11, 0x20
    r11 = t29;

    // 0x1421d346d: shr r11, cl
    r11 = t30;

    // 0x1421d3470: xor r11, r9
    r11 = t31;

    // 0x1421d3473: imul r11, rsi
    r11 = t32;

    // 0x1421d3477: xor r11, r10
    r11 = t33;

    // 0x1421d3484: xor rax, r11
    rax = t34;

    // 0x1421d3487: mov rdi, rax
    rdi = v6708;

    // 0x1421d3495: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2794;

    // 0x1421d3499: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3105;

    // 0x1421d349f: mov r12, r13
    r12 = v6289;

    // 0x1421d34a9: lea rsi, [r8 + r13]
    rsi = v6289;

    // 0x1421d34bb: mov r13, qword ptr [rbp - 0x28]
    r13 = v5953;

    // 0x1421d34cc: sub r11, rsi
    r11 = v6790;

    // 0x1421d34d9: imul r11, rax
    r11 = v6792;

    // 0x1421d34dd: mov rcx, r15
    rcx = v6633;

    // 0x1421d34e0: or rcx, r14
    rcx = t35;

    // 0x1421d34e3: or rcx, rdi
    rcx = t36;

    // 0x1421d34eb: sete al
    rax = t37;

    // 0x1421d34ee: and eax, edx
    rax = t38;

    // 0x1421d34fe: xor rbx, r9
    rbx = t39;

    // 0x1421d3501: imul rbx, r9
    rbx = t40;

    // 0x1421d3505: mov rcx, rbx
    rcx = v6865;

    // 0x1421d3508: shr rcx, 0x3c
    rcx = t41;

    // 0x1421d350c: mov rax, rbx
    rax = v6865;

    // 0x1421d350f: shr rax, 0x20
    rax = t42;

    // 0x1421d3513: shr rax, cl
    rax = t43;

    // 0x1421d3516: xor rax, rbx
    rax = t44;

    // 0x1421d3519: imul rax, r9
    rax = t45;

    // 0x1421d351d: xor rax, r10
    rax = t46;

    // 0x1421d3527: mov r9, rax
    r9 = v6905;

    // 0x1421d352a: sub r9, r13
    r9 = t47;

    // 0x1421d352d: sub r9, r12
    r9 = t48;

    // 0x1421d3530: sub r9, r8
    r9 = v6933;

    // 0x1421d3533: sub r9, r11
    r9 = t49;

    // 0x1421d3540: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3209;

    // 0x1421d3547: mov r12, rdx
    r12 = v6959;

    // 0x1421d354a: xor r12, r15
    r12 = t50;

    // 0x1421d354d: imul r12, r15
    r12 = t51;

    // 0x1421d3551: mov rcx, r12
    rcx = v6970;

    // 0x1421d3554: shr rcx, 0x3c
    rcx = t52;

    // 0x1421d3558: mov r10, r12
    r10 = v6970;

    // 0x1421d355b: shr r10, 0x20
    r10 = t53;

    // 0x1421d355f: shr r10, cl
    r10 = t54;

    // 0x1421d356c: add r14, r9
    r14 = t55;

    // 0x1421d356f: xor r10, r12
    r10 = t56;

    // 0x1421d3572: imul r10, r15
    r10 = t57;

    // 0x1421d3580: mov r15, rdx
    r15 = v6959;

    // 0x1421d3583: xor r15, r9
    r15 = t58;

    // 0x1421d3586: imul r15, r9
    r15 = t59;

    // 0x1421d358a: mov rcx, r15
    rcx = v7031;

    // 0x1421d358d: shr rcx, 0x3c
    rcx = t60;

    // 0x1421d3591: mov r12, r15
    r12 = v7031;

    // 0x1421d3594: shr r12, 0x20
    r12 = t61;

    // 0x1421d3598: shr r12, cl
    r12 = t62;

    // 0x1421d359b: xor r12, r15
    r12 = t63;

    // 0x1421d359e: imul r12, r9
    r12 = t64;

    // 0x1421d35a2: xor r12, r10
    r12 = t65;

    // 0x1421d35af: xor r9, r12
    r9 = t66;

    // 0x1421d35bc: mov r12, rdx
    r12 = v6959;

    // 0x1421d35bf: xor r12, r15
    r12 = t67;

    // 0x1421d35c2: imul r12, r15
    r12 = t68;

    // 0x1421d35c6: mov rcx, r12
    rcx = v7098;

    // 0x1421d35c9: shr rcx, 0x3c
    rcx = t69;

    // 0x1421d35cd: mov r13, r12
    r13 = v7098;

    // 0x1421d35d0: shr r13, 0x20
    r13 = t70;

    // 0x1421d35d4: shr r13, cl
    r13 = t71;

    // 0x1421d35d7: xor r13, r12
    r13 = t72;

    // 0x1421d35da: imul r13, r15
    r13 = t73;

    // 0x1421d35de: xor r13, r10
    r13 = t74;

    // 0x1421d35eb: xor rax, r13
    rax = t75;

    // 0x1421d35ee: mov rdi, rax
    rdi = v7147;

    // 0x1421d35f1: imul r14, qword ptr [rbp - 0x80]
    r14 = t76;

    // 0x1421d35f6: mov rax, qword ptr [rbp - 0x58]
    rax = v2794;

    // 0x1421d35fc: mov r12, qword ptr [rbp - 0x10]
    r12 = v2932;

    // 0x1421d3603: lea rax, [r11 + r14]
    rax = t77;

    // 0x1421d360e: mov rbx, r11
    rbx = v6813;

    // 0x1421d3611: add rsi, rax
    rsi = v7173;

    // 0x1421d3614: neg rsi
    rsi = t78;

    // 0x1421d361e: imul rsi, rax
    rsi = v7196;

    // 0x1421d3622: or rdi, r9
    rdi = t79;

    // 0x1421d362c: sete r9b
    r9 = t80;

    // 0x1421d363a: mov rdi, rdx
    rdi = v6959;

    // 0x1421d363d: mov rax, rdx
    rax = v6959;

    // 0x1421d3640: xor rax, r15
    rax = t81;

    // 0x1421d3643: imul rax, r15
    rax = t82;

    // 0x1421d3647: mov rcx, rax
    rcx = v7254;

    // 0x1421d364a: shr rcx, 0x3c
    rcx = t83;

    // 0x1421d364e: mov r13, rax
    r13 = v7254;

    // 0x1421d3651: shr r13, 0x20
    r13 = t84;

    // 0x1421d3655: shr r13, cl
    r13 = t85;

    // 0x1421d3658: xor r13, rax
    r13 = t86;

    // 0x1421d365b: imul r13, r15
    r13 = t87;

    // 0x1421d365f: and r9b, r12b
    r9 = t88;

    // 0x1421d3662: xor r13, r10
    r13 = t89;

    // 0x1421d3671: xor rcx, r13
    rcx = t90;

    // 0x1421d367b: sete al
    rax = t91;

    // 0x1421d3688: mov r15, rdi
    r15 = v7243;

    // 0x1421d368b: xor r15, rdx
    r15 = t92;

    // 0x1421d368e: imul r15, rdx
    r15 = t93;

    // 0x1421d3692: mov rcx, r15
    rcx = v7348;

    // 0x1421d3695: shr rcx, 0x3c
    rcx = t94;

    // 0x1421d3699: mov r13, r15
    r13 = v7348;

    // 0x1421d369c: shr r13, 0x20
    r13 = t95;

    // 0x1421d36a0: shr r13, cl
    r13 = t96;

    // 0x1421d36a3: movzx ecx, r9b
    rcx = t97;

    // 0x1421d36a7: and eax, ecx
    rax = t98;

    // 0x1421d36a9: mov rdi, rax
    rdi = v7382;

    // 0x1421d36ac: xor r13, r15
    r13 = t99;

    // 0x1421d36af: imul r13, rdx
    r13 = t100;

    // 0x1421d36b3: xor r13, r10
    r13 = t101;

    // 0x1421d36b6: mov r8, qword ptr [rbp - 0x28]
    r8 = v5953;

    // 0x1421d36ba: sub r13, r8
    r13 = t102;

    // 0x1421d36bd: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6289;

    // 0x1421d36c4: sub r13, rdx
    r13 = t103;

    // 0x1421d36c7: mov r11, qword ptr [rbp - 0x140]
    r11 = v6728;

    // 0x1421d36ce: sub r13, r11
    r13 = v7421;

    // 0x1421d36d1: sub r13, rbx
    r13 = t104;

    // 0x1421d36d4: sub r13, r14
    r13 = t105;

    // 0x1421d36d7: sub r13, rsi
    r13 = t106;

    // 0x1421d36e4: add r9, r13
    r9 = t107;

    // 0x1421d36f1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3237;

    // 0x1421d36f8: xor r15, rax
    r15 = v7473;

    // 0x1421d36ff: mov rcx, r15
    rcx = v7484;

    // 0x1421d3706: mov r10, r15
    r10 = v7484;

    // 0x1421d3710: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4755;

    // 0x1421d372b: sub r10, r11
    r10 = v7548;

    // 0x1421d3731: sub r10, r14
    r10 = t108;

    // 0x1421d3734: mov rdx, rdi
    rdx = v7389;

    // 0x1421d373e: imul r9, rdi
    r9 = t109;

    // 0x1421d3742: sub r10, rsi
    r10 = t110;

    // 0x1421d3745: sub r10, r9
    r10 = t111;

    // 0x1421d3752: add rax, r10
    rax = t112;

    // 0x1421d3763: add r8, qword ptr [rbp - 0x138]
    r8 = t113;

    // 0x1421d376a: add r8, rsi
    r8 = t114;

    // 0x1421d376d: add r8, r9
    r8 = t115;

    // 0x1421d377a: add rsi, r8
    rsi = t116;

    // 0x1421d377d: imul rax, rcx
    rax = v7615;

    // 0x1421d3781: mov r14, rcx
    r14 = v7515;

    // 0x1421d3788: add rsi, rax
    rsi = t117;

    // 0x1421d3792: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4205;

    // 0x1421d3796: or rdi, qword ptr [rbp - 0xd8]
    rdi = v4309;

    // 0x1421d379d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2794;

    // 0x1421d37a9: mov r9, qword ptr [rbp - 0x30]
    r9 = v5190;

    // 0x1421d37ad: mov rax, r9
    rax = v7737;

    // 0x1421d37b3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4094;

    // 0x1421d37ba: or rcx, qword ptr [rbp - 0x50]
    rcx = v6250;

    // 0x1421d37be: or rdi, rcx
    rdi = v7750;

    // 0x1421d37c1: mov rbx, rdi
    rbx = v7757;

    // 0x1421d37c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v3118;

    // 0x1421d37c8: sub r8, rax
    r8 = v7766;

    // 0x1421d37cd: mov r10, rsi
    r10 = v7718;

    // 0x1421d37d6: mov rsi, r9
    rsi = v7737;

    // 0x1421d37e0: imul rdi, r8
    rdi = v7768;

    // 0x1421d37e4: add rax, rdi
    rax = v7815;

    // 0x1421d37e7: sub rsi, rax
    rsi = t118;

    // 0x1421d3801: add rdi, rsi
    rdi = v7815;

    // 0x1421d3804: sub r8, rdi
    r8 = t119;

    // 0x1421d3807: sub r9, rax
    r9 = t118;

    // 0x1421d380a: add rax, rsi
    rax = v7819;

    // 0x1421d380d: sub r9, rsi
    r9 = v7882;

    // 0x1421d3810: mov r11, qword ptr [rbp - 0x80]
    r11 = v6838;

    // 0x1421d3814: or r11, qword ptr [rbp - 0xb0]
    r11 = t120;

    // 0x1421d381f: or r11, qword ptr [rbp - 0x18]
    r11 = t121;

    // 0x1421d3823: or r11, rdx
    r11 = t122;

    // 0x1421d3826: mov rcx, r8
    rcx = v7874;

    // 0x1421d3829: imul rcx, r11
    rcx = t123;

    // 0x1421d3831: add rax, rcx
    rax = t124;

    // 0x1421d3834: sub r9, rcx
    r9 = t125;

    // 0x1421d3837: imul r9, r14
    r9 = v7965;

    // 0x1421d383b: add r9, rax
    r9 = t126;

    // 0x1421d3858: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6194;

    // 0x1421d3866: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3144;

    // 0x1421d386d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3131;

    // 0x1421d3871: sub rcx, rsi
    rcx = t127;

    // 0x1421d3884: or rbx, r11
    rbx = t128;

    // 0x1421d3887: imul rbx, rcx
    rbx = t129;

    // 0x1421d388f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3196;

    // 0x1421d3896: mov ecx, r10d
    rcx = t130;

    // 0x1421d3899: mov rax, rsi
    rax = v8032;

    // 0x1421d389c: and ecx, eax
    rcx = t131;

    // 0x1421d389e: add ecx, ecx
    rcx = t132;

    // 0x1421d38a0: lea r11d, [r10 + rsi]
    r11 = t133;

    // 0x1421d38a4: mov rbx, rsi
    rbx = v8032;

    // 0x1421d38a7: mov eax, r11d
    rax = t133;

    // 0x1421d38aa: sub r11d, ecx
    r11 = t134;

    // 0x1421d38ad: mov rcx, rsi
    rcx = v8032;

    // 0x1421d38b0: shr rcx, 0x14
    rcx = t135;

    // 0x1421d38b4: mov r9, r10
    r9 = v8096;

    // 0x1421d38b7: shr r9, 0x14
    r9 = t136;

    // 0x1421d38bb: and r9d, ecx
    r9 = t137;

    // 0x1421d38c3: mov esi, r10d
    rsi = t138;

    // 0x1421d38c6: and esi, edx
    rsi = t139;

    // 0x1421d38c8: and eax, edx
    rax = t140;

    // 0x1421d38ca: and r11d, edx
    r11 = t141;

    // 0x1421d38cd: mov rdi, rbx
    rdi = v8123;

    // 0x1421d38d0: shr rdi, 0x15
    rdi = t142;

    // 0x1421d38d4: mov rcx, r10
    rcx = v8096;

    // 0x1421d38d7: shr rcx, 0x15
    rcx = t143;

    // 0x1421d38db: mov r15d, ecx
    r15 = t144;

    // 0x1421d38de: and r15d, edx
    r15 = t145;

    // 0x1421d38e1: add ecx, edi
    rcx = t146;

    // 0x1421d38e8: seta r8b
    r8 = t147;

    // 0x1421d38f1: seta sil
    rsi = t148;

    // 0x1421d38f5: add ecx, r8d
    rcx = t149;

    // 0x1421d38f8: mov r14d, ecx
    r14 = t149;

    // 0x1421d38fb: sub ecx, r9d
    rcx = t150;

    // 0x1421d38fe: sub ecx, esi
    rcx = t151;

    // 0x1421d3900: mov r13d, ecx
    r13 = t151;

    // 0x1421d3903: shl rcx, 0x15
    rcx = t152;

    // 0x1421d3907: or r11, rcx
    r11 = t153;

    // 0x1421d390a: mov rcx, r10
    rcx = v8096;

    // 0x1421d390d: shr rcx, 0x29
    rcx = t154;

    // 0x1421d3911: mov rax, rbx
    rax = v8123;

    // 0x1421d3914: shr rax, 0x29
    rax = t155;

    // 0x1421d3918: and ecx, eax
    rcx = t156;

    // 0x1421d391a: mov rdx, rcx
    rdx = v8327;

    // 0x1421d3926: and r14d, ecx
    r14 = t157;

    // 0x1421d3929: and r13d, ecx
    r13 = t158;

    // 0x1421d392c: mov r12, rbx
    r12 = v8123;

    // 0x1421d392f: shr r12, 0x2a
    r12 = t159;

    // 0x1421d3937: mov rax, r10
    rax = v8096;

    // 0x1421d393a: shr rax, 0x2a
    rax = t160;

    // 0x1421d393e: mov ebx, eax
    rbx = t161;

    // 0x1421d3940: and ebx, ecx
    rbx = t162;

    // 0x1421d3945: add eax, r12d
    rax = t163;

    // 0x1421d394d: seta bl
    rbx = t164;

    // 0x1421d3950: add edi, r8d
    rdi = t165;

    // 0x1421d395c: sete r15b
    r15 = t166;

    // 0x1421d3960: mov r12d, r15d
    r12 = t167;

    // 0x1421d3963: and r12d, r8d
    r12 = t168;

    // 0x1421d3966: or r12d, ebx
    r12 = t169;

    // 0x1421d396e: seta dil
    rdi = t170;

    // 0x1421d3975: add r9d, esi
    r9 = t171;

    // 0x1421d3978: neg r9d
    r9 = t172;

    // 0x1421d3985: sete r14b
    r14 = t173;

    // 0x1421d3989: mov r9d, r14d
    r9 = t174;

    // 0x1421d398c: and r9d, esi
    r9 = t175;

    // 0x1421d398f: or r9d, edi
    r9 = t176;

    // 0x1421d3992: add eax, r12d
    rax = t177;

    // 0x1421d3995: mov r13d, eax
    r13 = t177;

    // 0x1421d3998: sub eax, edx
    rax = t178;

    // 0x1421d399a: sub eax, r9d
    rax = t179;

    // 0x1421d399d: mov esi, eax
    rsi = t179;

    // 0x1421d399f: shl rax, 0x2a
    rax = t180;

    // 0x1421d39ad: and r11, rcx
    r11 = t181;

    // 0x1421d39b0: or r11, rax
    r11 = t182;

    // 0x1421d39b3: mov rcx, r10
    rcx = v8096;

    // 0x1421d39b6: shr rcx, 0x3f
    rcx = t183;

    // 0x1421d39ba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3144;

    // 0x1421d39c1: mov rax, rdx
    rax = v8622;

    // 0x1421d39c4: shr rax, 0x3f
    rax = t184;

    // 0x1421d39c8: xor eax, ecx
    rax = t185;

    // 0x1421d39ca: mov rcx, rdx
    rcx = v8622;

    // 0x1421d39cd: shr rcx, 0x3e
    rcx = t186;

    // 0x1421d39d1: shr r10, 0x3e
    r10 = t187;

    // 0x1421d39d5: and ecx, r10d
    rcx = t188;

    // 0x1421d39d8: xor ecx, eax
    rcx = t189;

    // 0x1421d39df: and r13d, eax
    r13 = t190;

    // 0x1421d39e2: and esi, eax
    rsi = t191;

    // 0x1421d39e8: seta al
    rax = t192;

    // 0x1421d39eb: and r15b, r8b
    r15 = t193;

    // 0x1421d39ee: or bl, r15b
    rbx = t194;

    // 0x1421d39f1: add r12d, dword ptr [rbp - 0x70]
    r12 = t195;

    // 0x1421d39fc: sete r8b
    r8 = t196;

    // 0x1421d3a00: and r8b, bl
    r8 = t197;

    // 0x1421d3a03: or r8b, al
    r8 = t198;

    // 0x1421d3a06: xor r8b, cl
    r8 = t199;

    // 0x1421d3a0c: seta al
    rax = t200;

    // 0x1421d3a0f: and r14b, byte ptr [rbp - 0x60]
    r14 = t201;

    // 0x1421d3a13: or dil, r14b
    rdi = t202;

    // 0x1421d3a16: add r9d, dword ptr [rbp - 0x20]
    r9 = t203;

    // 0x1421d3a1a: neg r9d
    r9 = t204;

    // 0x1421d3a24: sete cl
    rcx = t205;

    // 0x1421d3a27: and cl, dil
    rcx = t206;

    // 0x1421d3a2a: or cl, al
    rcx = t207;

    // 0x1421d3a2c: xor cl, r8b
    rcx = t208;

    // 0x1421d3a2f: movzx eax, cl
    rax = t209;

    // 0x1421d3a32: shl rax, 0x3f
    rax = t210;

    // 0x1421d3a36: btr r11, 0x3f
    r11 = t211;

    // 0x1421d3a3b: or r11, rax
    r11 = t212;

    // 0x1421d3a48: imul rax, r11
    rax = t213;

    // 0x1421d3a4c: mov rsi, rdx
    rsi = v8622;

    // 0x1421d3a4f: sub r11, rdx
    r11 = t214;

    // 0x1421d3a52: mov rdi, r11
    rdi = v8855;

    // 0x1421d3a55: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8081;

    // 0x1421d3a59: sub rdi, rcx
    rdi = t215;

    // 0x1421d3a5c: add rcx, rdx
    rcx = t216;

    // 0x1421d3a5f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7515;

    // 0x1421d3a63: imul rdi, rdx
    rdi = v8867;

    // 0x1421d3a67: add rdi, rcx
    rdi = t217;

    // 0x1421d3a71: sub rax, rsi
    rax = t218;

    // 0x1421d3a74: imul rax, qword ptr [rbp - 0x18]
    rax = v8908;

    // 0x1421d3a79: add rsi, rax
    rsi = t219;

    // 0x1421d3a7c: sub r11, rax
    r11 = t220;

    // 0x1421d3a7f: mov rax, rdx
    rax = v8883;

    // 0x1421d3a82: or rax, qword ptr [rbp - 0xa8]
    rax = t221;

    // 0x1421d3a8d: imul r11, rax
    r11 = t222;

    // 0x1421d3a91: add r11, rsi
    r11 = t223;

    // 0x1421d3a9b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5190;

    // 0x1421d3aa1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3209;

    // 0x1421d3aa8: or eax, ecx
    rax = t224;

    // 0x1421d3aaa: lea esi, [rdx + rcx]
    rsi = t225;

    // 0x1421d3aad: mov r11, rcx
    r11 = v8983;

    // 0x1421d3ab0: mov ecx, esi
    rcx = t225;

    // 0x1421d3abf: mov r13, rdx
    r13 = v8979;

    // 0x1421d3ac4: mov r10d, esi
    r10 = t225;

    // 0x1421d3ac7: mov r15d, esi
    r15 = t225;

    // 0x1421d3acd: and r10d, eax
    r10 = t226;

    // 0x1421d3ad2: mov r9, r11
    r9 = v8996;

    // 0x1421d3ad5: mov r12, r11
    r12 = v8996;

    // 0x1421d3ad8: shr r9, 0x1c
    r9 = t227;

    // 0x1421d3adc: mov r8, rdx
    r8 = v8979;

    // 0x1421d3ae8: lea r11d, [r8 + r9]
    r11 = t228;

    // 0x1421d3aec: or r8d, r9d
    r8 = t229;

    // 0x1421d3af4: seta sil
    rsi = t230;

    // 0x1421d3afd: seta dil
    rdi = t231;

    // 0x1421d3b01: add r11d, esi
    r11 = t232;

    // 0x1421d3b04: mov r14d, r11d
    r14 = t232;

    // 0x1421d3b07: and r14d, eax
    r14 = t233;

    // 0x1421d3b0a: sub r11d, r8d
    r11 = t234;

    // 0x1421d3b0d: sub r11d, edi
    r11 = t235;

    // 0x1421d3b10: and eax, r11d
    rax = t236;

    // 0x1421d3b13: shl r11, 0x1c
    r11 = t237;

    // 0x1421d3b17: or rcx, r11
    rcx = v9177;

    // 0x1421d3b1a: mov r10, rdx
    r10 = v8979;

    // 0x1421d3b21: shr r12, 0x38
    r12 = t238;

    // 0x1421d3b28: or r11b, r12b
    r11 = t239;

    // 0x1421d3b2e: seta bl
    rbx = t240;

    // 0x1421d3b31: add r9d, esi
    r9 = t241;

    // 0x1421d3b3b: sete r9b
    r9 = t242;

    // 0x1421d3b3f: and sil, r9b
    rsi = t243;

    // 0x1421d3b42: or sil, bl
    rsi = t244;

    // 0x1421d3b48: seta al
    rax = t245;

    // 0x1421d3b4b: add r8d, edi
    r8 = t246;

    // 0x1421d3b4e: neg r8d
    r8 = t247;

    // 0x1421d3b58: sete bl
    rbx = t248;

    // 0x1421d3b5b: add r10b, r12b
    r10 = t239;

    // 0x1421d3b5e: add r10b, sil
    r10 = t249;

    // 0x1421d3b61: and dil, bl
    rdi = t250;

    // 0x1421d3b64: or dil, al
    rdi = t251;

    // 0x1421d3b67: add dil, r11b
    rdi = t252;

    // 0x1421d3b6a: sub r10b, dil
    r10 = t253;

    // 0x1421d3b77: and r12, rcx
    r12 = t254;

    // 0x1421d3b7a: movzx eax, r10b
    rax = t255;

    // 0x1421d3b7e: shl rax, 0x38
    rax = t256;

    // 0x1421d3b82: or r12, rax
    r12 = t257;

    // 0x1421d3b85: mov rax, qword ptr [rbp - 0x90]
    rax = v3170;

    // 0x1421d3b8c: sub rax, r12
    rax = t258;

    // 0x1421d3b96: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7757;

    // 0x1421d3b9a: imul rdx, rax
    rdx = v9370;

    // 0x1421d3b9e: add r12, rdx
    r12 = t259;

    // 0x1421d3ba1: mov r9, r13
    r9 = v9023;

    // 0x1421d3bae: mov r8d, r15d
    r8 = t225;

    // 0x1421d3bb1: and r8d, eax
    r8 = t260;

    // 0x1421d3bb4: mov r15, qword ptr [rbp - 0x10]
    r15 = v9000;

    // 0x1421d3bc1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3209;

    // 0x1421d3bc8: mov rdi, r14
    rdi = v9437;

    // 0x1421d3bcb: shr rdi, 0x1e
    rdi = t261;

    // 0x1421d3bcf: mov rsi, r9
    rsi = v9403;

    // 0x1421d3bd2: mov r11, r9
    r11 = v9403;

    // 0x1421d3bde: lea r9d, [rsi + rdi]
    r9 = t262;

    // 0x1421d3be2: or esi, edi
    rsi = t263;

    // 0x1421d3be9: seta al
    rax = t264;

    // 0x1421d3bf1: seta cl
    rcx = t265;

    // 0x1421d3bf4: add r9d, eax
    r9 = t266;

    // 0x1421d3bf7: mov r10d, r9d
    r10 = t266;

    // 0x1421d3bfa: and r10d, r13d
    r10 = t267;

    // 0x1421d3bfd: sub r9d, esi
    r9 = t268;

    // 0x1421d3c00: sub r9d, ecx
    r9 = t269;

    // 0x1421d3c03: and r13d, r9d
    r13 = t270;

    // 0x1421d3c06: shl r9, 0x1e
    r9 = t271;

    // 0x1421d3c0a: or r15, r9
    r15 = v9558;

    // 0x1421d3c0d: mov r8, r11
    r8 = v9450;

    // 0x1421d3c14: mov r11, r14
    r11 = v9437;

    // 0x1421d3c17: shr r11, 0x3c
    r11 = t272;

    // 0x1421d3c1e: or r9b, r11b
    r9 = t273;

    // 0x1421d3c24: seta bl
    rbx = t274;

    // 0x1421d3c27: add edi, eax
    rdi = t275;

    // 0x1421d3c2f: sete dil
    rdi = t276;

    // 0x1421d3c33: and al, dil
    rax = t277;

    // 0x1421d3c36: or al, bl
    rax = t278;

    // 0x1421d3c3b: seta bl
    rbx = t279;

    // 0x1421d3c3e: add esi, ecx
    rsi = t280;

    // 0x1421d3c40: neg esi
    rsi = t281;

    // 0x1421d3c48: sete sil
    rsi = t282;

    // 0x1421d3c4c: add r8b, r11b
    r8 = t273;

    // 0x1421d3c4f: add r8b, al
    r8 = t283;

    // 0x1421d3c52: and cl, sil
    rcx = t284;

    // 0x1421d3c55: or cl, bl
    rcx = t285;

    // 0x1421d3c57: add cl, r9b
    rcx = t286;

    // 0x1421d3c5a: sub r8b, cl
    r8 = t287;

    // 0x1421d3c67: and r15, rax
    r15 = t288;

    // 0x1421d3c6a: movzx eax, r8b
    rax = t289;

    // 0x1421d3c6e: shl rax, 0x3c
    rax = t290;

    // 0x1421d3c76: sub r15, r12
    r15 = t291;

    // 0x1421d3c79: add r15, rax
    r15 = t292;

    // 0x1421d3c81: add rdx, r15
    rdx = v9391;

    // 0x1421d3c84: mov rax, qword ptr [rbp - 0x90]
    rax = v9370;

    // 0x1421d3c8b: sub rax, rdx
    rax = t293;

    // 0x1421d3c8e: imul rax, qword ptr [rbp - 0x28]
    rax = t294;

    // 0x1421d3c9a: lea rcx, [r12 + r15]
    rcx = v9395;

    // 0x1421d3c9e: add rcx, rax
    rcx = t295;

    // 0x1421d3ca5: mov eax, r14d
    rax = t296;

    // 0x1421d3cad: and eax, edx
    rax = t297;

    // 0x1421d3caf: mov edi, dword ptr [rbp - 0x20]
    rdi = t225;

    // 0x1421d3cb2: and edi, edx
    rdi = t298;

    // 0x1421d3cb4: mov r9, qword ptr [rbp - 0x10]
    r9 = v9000;

    // 0x1421d3cbb: mov rcx, r14
    rcx = v9437;

    // 0x1421d3cbe: shr rcx, 0x15
    rcx = t299;

    // 0x1421d3cc2: mov ebx, ecx
    rbx = t300;

    // 0x1421d3cc4: and ebx, edx
    rbx = t301;

    // 0x1421d3cc6: mov r12, qword ptr [rbp - 0x30]
    r12 = v5190;

    // 0x1421d3cca: mov rsi, r12
    rsi = v9881;

    // 0x1421d3cd1: lea r8d, [rsi + rcx]
    r8 = t302;

    // 0x1421d3cd5: or ecx, esi
    rcx = t303;

    // 0x1421d3ce2: mov rdx, r9
    rdx = v9854;

    // 0x1421d3ce7: seta al
    rax = t304;

    // 0x1421d3ced: add r8d, r13d
    r8 = t302;

    // 0x1421d3cf0: mov edi, r8d
    rdi = t302;

    // 0x1421d3cf6: sub r8d, eax
    r8 = t305;

    // 0x1421d3cf9: mov r9d, r8d
    r9 = t305;

    // 0x1421d3cfc: shl r8, 0x15
    r8 = t306;

    // 0x1421d3d00: or rdx, r8
    rdx = v9975;

    // 0x1421d3d08: and edi, eax
    rdi = t307;

    // 0x1421d3d0a: and r9d, eax
    r9 = t308;

    // 0x1421d3d11: mov r10, r14
    r10 = v9437;

    // 0x1421d3d14: shr r10, 0x2a
    r10 = t309;

    // 0x1421d3d18: mov r8d, r10d
    r8 = t310;

    // 0x1421d3d1b: and r8d, eax
    r8 = t311;

    // 0x1421d3d22: lea eax, [r12 + r10]
    rax = t312;

    // 0x1421d3d26: or r10d, r12d
    r10 = t313;

    // 0x1421d3d51: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5375;

    // 0x1421d3d58: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6216;

    // 0x1421d3d6a: seta r14b
    r14 = t314;

    // 0x1421d3d6e: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5578;

    // 0x1421d3d75: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5716;

    // 0x1421d3d7c: mov r9, qword ptr [rbp - 0x180]
    r9 = v6231;

    // 0x1421d3d87: mov edi, dword ptr [rbp - 0x40]
    rdi = t315;

    // 0x1421d3d8a: add ecx, edi
    rcx = t316;

    // 0x1421d3d8c: neg ecx
    rcx = t317;

    // 0x1421d3d96: sete sil
    rsi = t318;

    // 0x1421d3da4: and rdx, rcx
    rdx = t319;

    // 0x1421d3da7: mov ecx, esi
    rcx = t320;

    // 0x1421d3da9: and ecx, edi
    rcx = t321;

    // 0x1421d3dab: or ecx, r14d
    rcx = t322;

    // 0x1421d3dae: add eax, ebx
    rax = t312;

    // 0x1421d3db0: mov edi, eax
    rdi = t312;

    // 0x1421d3db8: and edi, r9d
    rdi = t323;

    // 0x1421d3dbe: sub eax, ecx
    rax = t324;

    // 0x1421d3dc0: and r9d, eax
    r9 = t325;

    // 0x1421d3dca: shl rax, 0x2a
    rax = t326;

    // 0x1421d3dce: or rdx, rax
    rdx = t327;

    // 0x1421d3dd5: mov rax, qword ptr [rbp - 0x30]
    rax = v5190;

    // 0x1421d3ddd: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3209;

    // 0x1421d3de4: shr r9, 0x3f
    r9 = t328;

    // 0x1421d3de8: mov edx, r9d
    rdx = t329;

    // 0x1421d3deb: xor dl, al
    rdx = t330;

    // 0x1421d3ded: or r9b, al
    r9 = v10313;

    // 0x1421d3df0: xor r9b, dl
    r9 = t331;

    // 0x1421d3df3: mov rdx, r9
    rdx = v10337;

    // 0x1421d3df9: seta r9b
    r9 = t332;

    // 0x1421d3e15: xor al, dl
    rax = t333;

    // 0x1421d3e1d: seta dl
    rdx = t334;

    // 0x1421d3e20: and sil, byte ptr [rbp - 0x40]
    rsi = t335;

    // 0x1421d3e24: or r14b, sil
    r14 = t336;

    // 0x1421d3e27: add ecx, r10d
    rcx = t337;

    // 0x1421d3e2a: neg ecx
    rcx = t338;

    // 0x1421d3e32: sete cl
    rcx = t339;

    // 0x1421d3e35: and cl, r14b
    rcx = t340;

    // 0x1421d3e38: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10284;

    // 0x1421d3e3c: btr rsi, 0x3f
    rsi = t341;

    // 0x1421d3e41: sub rsi, qword ptr [rbp - 0x60]
    rsi = t342;

    // 0x1421d3e45: or cl, dl
    rcx = t343;

    // 0x1421d3e47: xor cl, al
    rcx = t344;

    // 0x1421d3e49: movzx eax, cl
    rax = t345;

    // 0x1421d3e4c: shl rax, 0x3f
    rax = t346;

    // 0x1421d3e50: add rsi, rax
    rsi = t347;

    // 0x1421d3e53: sub rsi, r15
    rsi = v10504;

    // 0x1421d3e56: sub rsi, qword ptr [rbp - 0x90]
    rsi = t348;

    // 0x1421d3e5d: mov r10, qword ptr [rbp - 0x38]
    r10 = v7515;

    // 0x1421d3e61: imul rsi, r10
    rsi = v10520;

    // 0x1421d3e65: add rsi, qword ptr [rbp - 0x68]
    rsi = t349;

    // 0x1421d3e6d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3183;

    // 0x1421d3e74: mov rdx, rcx
    rdx = v10553;

    // 0x1421d3e7e: add rdx, qword ptr [rbp - 0x118]
    rdx = v3237;

    // 0x1421d3e8f: mov rsi, rdx
    rsi = v10564;

    // 0x1421d3e96: add rsi, rcx
    rsi = v10553;

    // 0x1421d3ea7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5055;

    // 0x1421d3eb2: add rcx, rdi
    rcx = v10596;

    // 0x1421d3ebc: sub rax, rdi
    rax = v10615;

    // 0x1421d3ebf: mov r8, rax
    r8 = v10619;

    // 0x1421d3ec2: mov r15, qword ptr [rbp - 0x110]
    r15 = v4326;

    // 0x1421d3ecd: mov r9, qword ptr [rbp - 0x78]
    r9 = v7908;

    // 0x1421d3ed1: mov r11, qword ptr [rbp - 0x50]
    r11 = v6250;

    // 0x1421d3ed5: or r9, r11
    r9 = t350;

    // 0x1421d3ed8: mov r13, qword ptr [rbp - 0x48]
    r13 = v6329;

    // 0x1421d3edc: or r9, r13
    r9 = v10639;

    // 0x1421d3edf: add rdi, r8
    rdi = v10631;

    // 0x1421d3ee2: sub rsi, rdi
    rsi = v10580;

    // 0x1421d3ef7: sub r9, rdi
    r9 = v10677;

    // 0x1421d3efa: add r8, rsi
    r8 = v10671;

    // 0x1421d3efd: sub r9, rsi
    r9 = v10681;

    // 0x1421d3f00: add rcx, r8
    rcx = v10689;

    // 0x1421d3f03: sub rax, r8
    rax = v10619;

    // 0x1421d3f0b: add rcx, r9
    rcx = v10721;

    // 0x1421d3f0e: sub rax, r9
    rax = v10713;

    // 0x1421d3f16: add rax, rcx
    rax = v10725;

    // 0x1421d3f2b: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5142;

    // 0x1421d3f32: add rcx, rdx
    rcx = v10759;

    // 0x1421d3f35: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v5096;

    // 0x1421d3f3c: sub rsi, rdx
    rsi = v10769;

    // 0x1421d3f3f: mov rdx, rsi
    rdx = v10771;

    // 0x1421d3f42: imul rdx, r11
    rdx = v10779;

    // 0x1421d3f46: add rcx, rdx
    rcx = v10781;

    // 0x1421d3f49: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v5171;

    // 0x1421d3f50: sub rdi, rdx
    rdi = t351;

    // 0x1421d3f53: sub rsi, rdx
    rsi = t352;

    // 0x1421d3f56: mov rdx, rdi
    rdx = v10795;

    // 0x1421d3f5d: add rcx, rdx
    rcx = v10785;

    // 0x1421d3f60: sub rsi, rdx
    rsi = v10803;

    // 0x1421d3f63: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7933;

    // 0x1421d3f67: mov r11, r10
    r11 = v10528;

    // 0x1421d3f6a: or rdx, r10
    rdx = t353;

    // 0x1421d3f6d: imul rsi, rdx
    rsi = t354;

    // 0x1421d3f71: add rsi, rcx
    rsi = t355;

    // 0x1421d3f74: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7839;

    // 0x1421d3f8f: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3222;

    // 0x1421d3f96: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10128;

    // 0x1421d3f9d: sub rdi, r10
    rdi = t356;

    // 0x1421d3fa0: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7317;

    // 0x1421d3fa7: or rdx, qword ptr [rbp - 0x178]
    rdx = t357;

    // 0x1421d3fae: setne dl
    rdx = t358;

    // 0x1421d3fb1: mov r9, qword ptr [rbp - 0x188]
    r9 = v6708;

    // 0x1421d3fb8: or r9, qword ptr [rbp - 0x190]
    r9 = t359;

    // 0x1421d3fbf: or dl, bl
    rdx = t358;

    // 0x1421d3fc1: or r9, qword ptr [rbp - 0xe8]
    r9 = t360;

    // 0x1421d3fc8: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v2863;

    // 0x1421d3fcf: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7690;

    // 0x1421d3fda: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7977;

    // 0x1421d3fe6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8889;

    // 0x1421d3ff2: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8960;

    // 0x1421d4001: mov r9, qword ptr [rbp - 0x10]
    r9 = v10534;

    // 0x1421d401d: setne al
    rax = t361;

    // 0x1421d4029: or al, r8b
    rax = t361;

    // 0x1421d402c: and al, cl
    rax = t362;

    // 0x1421d402e: and al, dl
    rax = t363;

    // 0x1421d4037: mov r9, r15
    r9 = v10629;

    // 0x1421d403d: movzx eax, al
    rax = t364;

    // 0x1421d4045: imul rax, rdi
    rax = v10891;

    // 0x1421d4049: add rax, r10
    rax = t365;

    // 0x1421d406c: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3092;

    // 0x1421d4076: mov r8, qword ptr [rbp - 0x108]
    r8 = v5055;

    // 0x1421d408b: sub rax, rdx
    rax = v11140;

    // 0x1421d408e: mov r14, qword ptr [rbp - 0x50]
    r14 = v6250;

    // 0x1421d4092: imul rax, r14
    rax = v11142;

    // 0x1421d4096: add rax, rdx
    rax = v11152;

    // 0x1421d40a6: mov rcx, rax
    rcx = v11156;

    // 0x1421d40ac: mov rsi, rcx
    rsi = v11176;

    // 0x1421d40b5: mov r15, qword ptr [rbp - 0x78]
    r15 = v7908;

    // 0x1421d40b9: imul rdx, r15
    rdx = t366;

    // 0x1421d40bd: sub rcx, rdx
    rcx = t367;

    // 0x1421d40ca: add rsi, rcx
    rsi = t368;

    // 0x1421d40d0: add rax, rdx
    rax = t369;

    // 0x1421d40dd: add rcx, rax
    rcx = t370;

    // 0x1421d40e0: mov r11, qword ptr [rbp - 0x18]
    r11 = v7204;

    // 0x1421d40e4: imul rsi, r11
    rsi = v11218;

    // 0x1421d40e8: add rcx, rsi
    rcx = t371;

    // 0x1421d4101: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2875;

    // 0x1421d4108: add rax, rcx
    rax = v11283;

    // 0x1421d410b: mov r10, qword ptr [rbp - 0x100]
    r10 = v5837;

    // 0x1421d4122: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v11305;

    // 0x1421d412a: add rcx, qword ptr [rbp - 0xf0]
    rcx = t372;

    // 0x1421d4131: sub rcx, rdx
    rcx = t373;

    // 0x1421d413e: add rsi, rcx
    rsi = t374;

    // 0x1421d4141: imul rsi, qword ptr [rbp - 0x80]
    rsi = t375;

    // 0x1421d4146: mov rcx, r10
    rcx = v11293;

    // 0x1421d414f: mov rdx, rcx
    rdx = v11357;

    // 0x1421d415f: add rcx, rsi
    rcx = t376;

    // 0x1421d4182: add rdx, rcx
    rdx = v11402;

    // 0x1421d4185: imul rdx, r9
    rdx = v11404;

    // 0x1421d418c: mov rsi, r14
    rsi = v11150;

    // 0x1421d418f: imul rsi, rcx
    rsi = v11416;

    // 0x1421d4196: mov r10, rsi
    r10 = v11426;

    // 0x1421d41a3: add rsi, rcx
    rsi = v11440;

    // 0x1421d41aa: sub rcx, rsi
    rcx = v11430;

    // 0x1421d41b7: add rdi, rcx
    rdi = v11462;

    // 0x1421d41ba: imul rdi, r15
    rdi = t377;

    // 0x1421d41be: sub rcx, rdi
    rcx = t378;

    // 0x1421d41c1: mov r8, r11
    r8 = v11252;

    // 0x1421d41c4: imul r8, rcx
    r8 = v11476;

    // 0x1421d41c8: sub rcx, r8
    rcx = t379;

    // 0x1421d41cb: mov r11, r8
    r11 = v11486;

    // 0x1421d41d8: add r8, rcx
    r8 = t380;

    // 0x1421d41db: imul r8, qword ptr [rbp - 0xa8]
    r8 = t381;

    // 0x1421d41e3: sub rcx, r8
    rcx = t382;

    // 0x1421d41f0: add r9, rcx
    r9 = t383;

    // 0x1421d41f3: imul r9, qword ptr [rbp - 0x38]
    r9 = v11524;

    // 0x1421d41fe: add rax, rsi
    rax = v11544;

    // 0x1421d4201: add rax, rdi
    rax = t384;

    // 0x1421d4204: add rax, r11
    rax = t385;

    // 0x1421d4207: add rax, r8
    rax = t386;

    // 0x1421d420a: add rax, r9
    rax = t387;

    // 0x1421d4217: add rcx, rax
    rcx = t388;

    // 0x1421d421a: add rcx, rbx
    rcx = t389;

    // 0x1421d4224: pop rbp
    rbp = v2057;

    // 0x140491489: mov rsp, r12
    rsp = v10933;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10948;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10961;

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
    rsi = v10974;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10987;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10745;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10848;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11094;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11642;

    // 0x14014ff7b: mov rax, rcx
    rax = v11636;

    // 0x14014ff88: mov r10, rsi
    r10 = v11770;

    // 0x14014ff8b: imul r10, r8
    r10 = t390;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11778;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t391;

    // 0x14014ff96: mov rcx, r10
    rcx = v11778;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t392;

    // 0x14014ff9d: shr rbx, cl
    rbx = t393;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11692;

    // 0x14014ffa3: xor rbx, r10
    rbx = t394;

    // 0x14014ffa6: imul rbx, r8
    rbx = t395;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t396;

    // 0x14014ffad: shl rax, 0x30
    rax = t397;

    // 0x14014ffb1: or rax, r9
    rax = t398;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t399;

    // 0x14014ffc9: neg rcx
    rcx = t400;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t401;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t402;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t403;

    // 0x14014fff8: imul rdx, rbx
    rdx = t404;

    // 0x140150003: sub r9, rdx
    r9 = t405;

    // 0x140150006: mov rdx, rax
    rdx = v11834;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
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
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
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
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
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

    // 0x14046c15f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14236442f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142364440: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421d2754: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421d2788: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9d13bb43e132c2af;

    // 0x1421d2791: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1421d27a3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9d13bb43e132c2b0;

    // 0x1421d27aa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x1421d27df: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x1aa09746585ea54b;

    // 0x1421d27e2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1421d27f2: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x1aa09746585ea54c;

    // 0x1421d27fc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x1421d2854: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x32cc6f9c9a4c0333;

    // 0x1421d2857: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1421d2867: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x32cc6f9c9a4c0334;

    // 0x1421d286d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xda;
    *(uint8_t*)0x7fff001fedde = 0x87;
    *(uint8_t*)0x7fff001feddd = 0x3e;
    *(uint8_t*)0x7fff001feddc = 0x72;
    *(uint8_t*)0x7fff001feddb = 0xaa;
    *(uint8_t*)0x7fff001fedda = 0x3a;
    *(uint8_t*)0x7fff001fedd9 = 0x6d;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x1421d2871: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v2863;

    // 0x1421d287b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x94;
    *(uint8_t*)0x7fff001fed0e = 0xdf;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0xa0;
    *(uint8_t*)0x7fff001fed0b = 0x65;
    *(uint8_t*)0x7fff001fed0a = 0xc1;
    *(uint8_t*)0x7fff001fed09 = 0xde;
    *(uint64_t*)0x7fff001fed08 = v3092;

    // 0x1421d2885: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3105;

    // 0x1421d288d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v3118;

    // 0x1421d2895: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t497;
    *(uint8_t*)0x7fff001fedc6 = t498;
    *(uint8_t*)0x7fff001fedc5 = t499;
    *(uint8_t*)0x7fff001fedc4 = t500;
    *(uint8_t*)0x7fff001fedc3 = t501;
    *(uint8_t*)0x7fff001fedc2 = t502;
    *(uint8_t*)0x7fff001fedc1 = t503;
    *(uint64_t*)0x7fff001fedc0 = v3131;

    // 0x1421d28a0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t504;
    *(uint8_t*)0x7fff001fed7e = t505;
    *(uint8_t*)0x7fff001fed7d = t506;
    *(uint8_t*)0x7fff001fed7c = t507;
    *(uint8_t*)0x7fff001fed7b = t508;
    *(uint8_t*)0x7fff001fed7a = t509;
    *(uint8_t*)0x7fff001fed79 = t510;
    *(uint64_t*)0x7fff001fed78 = v3144;

    // 0x1421d28ae: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3157;

    // 0x1421d28b9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t511;
    *(uint8_t*)0x7fff001feda6 = t512;
    *(uint8_t*)0x7fff001feda5 = t513;
    *(uint8_t*)0x7fff001feda4 = t514;
    *(uint8_t*)0x7fff001feda3 = t515;
    *(uint8_t*)0x7fff001feda2 = t516;
    *(uint8_t*)0x7fff001feda1 = t517;
    *(uint64_t*)0x7fff001feda0 = v3170;

    // 0x1421d28c7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x1421d28d5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t518;
    *(uint8_t*)0x7fff001fed76 = t519;
    *(uint8_t*)0x7fff001fed75 = t520;
    *(uint8_t*)0x7fff001fed74 = t521;
    *(uint8_t*)0x7fff001fed73 = t522;
    *(uint8_t*)0x7fff001fed72 = t523;
    *(uint8_t*)0x7fff001fed71 = t524;
    *(uint64_t*)0x7fff001fed70 = v3196;

    // 0x1421d28e3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t525;
    *(uint8_t*)0x7fff001fed6e = t526;
    *(uint8_t*)0x7fff001fed6d = t527;
    *(uint8_t*)0x7fff001fed6c = t528;
    *(uint8_t*)0x7fff001fed6b = t529;
    *(uint8_t*)0x7fff001fed6a = t530;
    *(uint8_t*)0x7fff001fed69 = t531;
    *(uint64_t*)0x7fff001fed68 = v3209;

    // 0x1421d28f1: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t532;
    *(uint8_t*)0x7fff001fec6e = t533;
    *(uint8_t*)0x7fff001fec6d = t534;
    *(uint8_t*)0x7fff001fec6c = t535;
    *(uint8_t*)0x7fff001fec6b = t536;
    *(uint8_t*)0x7fff001fec6a = t537;
    *(uint8_t*)0x7fff001fec69 = t538;
    *(uint64_t*)0x7fff001fec68 = v3222;

    // 0x1421d290e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3248;

    // 0x1421d2919: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2875;

    // 0x1421d294b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d296e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d297e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d2a3d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e991c9e7aa26495;

    // 0x1421d2a54: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3309;

    // 0x1421d2a7a: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3593;

    // 0x1421d2a93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x481abfdde89268dc;

    // 0x1421d2ace: mov dword ptr [rbp - 0xa8], r11d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1421d2aeb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46c90cba51072e34;

    // 0x1421d2afc: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1421d2b07: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3860;

    // 0x1421d2b23: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3886;

    // 0x1421d2bae: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4050;

    // 0x1421d2bca: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4094;

    // 0x1421d2c00: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v3440;

    // 0x1421d2c0e: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v4076;

    // 0x1421d2c27: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4205;

    // 0x1421d2c6e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d2c74: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4309;

    // 0x1421d2c85: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4326;

    // 0x1421d2d77: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4526;

    // 0x1421d2de7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d2eed: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4e8ed9d9089c220e;

    // 0x1421d2ef6: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5055;

    // 0x1421d2f04: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5073;

    // 0x1421d2f27: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = t539;
    *(uint8_t*)0x7fff001fec76 = t540;
    *(uint8_t*)0x7fff001fec75 = t541;
    *(uint8_t*)0x7fff001fec74 = t542;
    *(uint8_t*)0x7fff001fec73 = t543;
    *(uint8_t*)0x7fff001fec72 = t544;
    *(uint8_t*)0x7fff001fec71 = t545;
    *(uint64_t*)0x7fff001fec70 = v5096;

    // 0x1421d2f50: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5142;

    // 0x1421d2f63: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xff;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xff;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v5171;

    // 0x1421d2f6e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5190;

    // 0x1421d2ff0: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4755;

    // 0x1421d300f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint64_t*)0x7fff001fed38 = v5375;

    // 0x1421d3019: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5394;

    // 0x1421d30b7: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xec;
    *(uint64_t*)0x7fff001fec90 = v5578;

    // 0x1421d3137: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x14;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v5716;

    // 0x1421d3148: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3237;

    // 0x1421d3199: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x38;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0xdb;
    *(uint8_t*)0x7fff001fed34 = 0x82;
    *(uint8_t*)0x7fff001fed33 = 0x10;
    *(uint8_t*)0x7fff001fed32 = 0x5f;
    *(uint8_t*)0x7fff001fed31 = 0xa9;
    *(uint64_t*)0x7fff001fed30 = v5837;

    // 0x1421d324f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x35;
    *(uint8_t*)0x7fff001fecce = 0x13;
    *(uint8_t*)0x7fff001feccd = 0x10;
    *(uint8_t*)0x7fff001feccc = 0xe1;
    *(uint8_t*)0x7fff001feccb = 0x3a;
    *(uint8_t*)0x7fff001fecca = 0xb3;
    *(uint8_t*)0x7fff001fecc9 = 0x20;
    *(uint64_t*)0x7fff001fecc8 = v6034;

    // 0x1421d32ba: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xa3;
    *(uint8_t*)0x7fff001fecd6 = 0x54;
    *(uint8_t*)0x7fff001fecd5 = 0xbc;
    *(uint8_t*)0x7fff001fecd4 = 0x86;
    *(uint8_t*)0x7fff001fecd3 = 0x65;
    *(uint8_t*)0x7fff001fecd2 = 0xe7;
    *(uint8_t*)0x7fff001fecd1 = 0xbb;
    *(uint64_t*)0x7fff001fecd0 = v6154;

    // 0x1421d32db: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xec;
    *(uint8_t*)0x7fff001fecde = 0x74;
    *(uint8_t*)0x7fff001fecdd = 0xa0;
    *(uint8_t*)0x7fff001fecdc = 0x43;
    *(uint8_t*)0x7fff001fecdb = 0x93;
    *(uint8_t*)0x7fff001fecda = 0xbc;
    *(uint8_t*)0x7fff001fecd9 = 0x9e;
    *(uint64_t*)0x7fff001fecd8 = v6194;

    // 0x1421d32ed: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6216;

    // 0x1421d32f8: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3;
    *(uint64_t*)0x7fff001fecb0 = v6231;

    // 0x1421d3307: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6250;

    // 0x1421d330b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5953;

    // 0x1421d333e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6329;

    // 0x1421d3420: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t546;
    *(uint8_t*)0x7fff001feca6 = t547;
    *(uint8_t*)0x7fff001feca5 = t548;
    *(uint8_t*)0x7fff001feca4 = t549;
    *(uint8_t*)0x7fff001feca3 = t550;
    *(uint8_t*)0x7fff001feca2 = t551;
    *(uint8_t*)0x7fff001feca1 = t552;
    *(uint64_t*)0x7fff001feca0 = v6586;

    // 0x1421d3441: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t553;
    *(uint8_t*)0x7fff001fed4e = t554;
    *(uint8_t*)0x7fff001fed4d = t555;
    *(uint8_t*)0x7fff001fed4c = t556;
    *(uint8_t*)0x7fff001fed4b = t557;
    *(uint8_t*)0x7fff001fed4a = t558;
    *(uint8_t*)0x7fff001fed49 = t559;
    *(uint64_t*)0x7fff001fed48 = v6626;

    // 0x1421d348a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t560;
    *(uint8_t*)0x7fff001fecae = t561;
    *(uint8_t*)0x7fff001fecad = t562;
    *(uint8_t*)0x7fff001fecac = t563;
    *(uint8_t*)0x7fff001fecab = t564;
    *(uint8_t*)0x7fff001fecaa = t565;
    *(uint8_t*)0x7fff001feca9 = t566;
    *(uint64_t*)0x7fff001feca8 = v6708;

    // 0x1421d34a2: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0xa5;
    *(uint8_t*)0x7fff001fecee = 0xa5;
    *(uint8_t*)0x7fff001feced = 0xe4;
    *(uint8_t*)0x7fff001fecec = 0x69;
    *(uint8_t*)0x7fff001feceb = 0x8d;
    *(uint8_t*)0x7fff001fecea = 0xeb;
    *(uint8_t*)0x7fff001fece9 = 0xef;
    *(uint64_t*)0x7fff001fece8 = v6289;

    // 0x1421d34ad: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xa5;
    *(uint8_t*)0x7fff001fece6 = 0xa5;
    *(uint8_t*)0x7fff001fece5 = 0xe4;
    *(uint8_t*)0x7fff001fece4 = 0x69;
    *(uint8_t*)0x7fff001fece3 = 0x8d;
    *(uint8_t*)0x7fff001fece2 = 0xeb;
    *(uint8_t*)0x7fff001fece1 = 0xef;
    *(uint64_t*)0x7fff001fece0 = v6756;

    // 0x1421d34b4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6728;

    // 0x1421d34d2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6800;

    // 0x1421d34ee: and eax, edx
    *(bytes<0>*)<sym> = t567;

    // 0x1421d34f0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t568;
    *(uint8_t*)0x7fff001fedb6 = t569;
    *(uint8_t*)0x7fff001fedb5 = t570;
    *(uint8_t*)0x7fff001fedb4 = t571;
    *(uint8_t*)0x7fff001fedb3 = t572;
    *(uint8_t*)0x7fff001fedb2 = t573;
    *(uint8_t*)0x7fff001fedb1 = t574;
    *(uint64_t*)0x7fff001fedb0 = v6838;

    // 0x1421d3520: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t575;
    *(uint8_t*)0x7fff001fed46 = t576;
    *(uint8_t*)0x7fff001fed45 = t577;
    *(uint8_t*)0x7fff001fed44 = t578;
    *(uint8_t*)0x7fff001fed43 = t579;
    *(uint8_t*)0x7fff001fed42 = t580;
    *(uint8_t*)0x7fff001fed41 = t581;
    *(uint64_t*)0x7fff001fed40 = v6905;

    // 0x1421d3607: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t582;
    *(uint8_t*)0x7fff001fecfe = t583;
    *(uint8_t*)0x7fff001fecfd = t584;
    *(uint8_t*)0x7fff001fecfc = t585;
    *(uint8_t*)0x7fff001fecfb = t586;
    *(uint8_t*)0x7fff001fecfa = t587;
    *(uint8_t*)0x7fff001fecf9 = t588;
    *(uint64_t*)0x7fff001fecf8 = v7173;

    // 0x1421d361a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7204;

    // 0x1421d3625: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t589;
    *(uint8_t*)0x7fff001fecbe = t590;
    *(uint8_t*)0x7fff001fecbd = t591;
    *(uint8_t*)0x7fff001fecbc = t592;
    *(uint8_t*)0x7fff001fecbb = t593;
    *(uint8_t*)0x7fff001fecba = t594;
    *(uint8_t*)0x7fff001fecb9 = t595;
    *(uint64_t*)0x7fff001fecb8 = v7221;

    // 0x1421d3674: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t596;
    *(uint8_t*)0x7fff001fecc6 = t597;
    *(uint8_t*)0x7fff001fecc5 = t598;
    *(uint8_t*)0x7fff001fecc4 = t599;
    *(uint8_t*)0x7fff001fecc3 = t600;
    *(uint8_t*)0x7fff001fecc2 = t601;
    *(uint8_t*)0x7fff001fecc1 = t602;
    *(uint64_t*)0x7fff001fecc0 = v7317;

    // 0x1421d36a3: movzx ecx, r9b
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1421d36a7: and eax, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x1421d3737: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v7389;

    // 0x1421d3784: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7515;

    // 0x1421d378b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t613;
    *(uint8_t*)0x7fff001fed66 = t614;
    *(uint8_t*)0x7fff001fed65 = t615;
    *(uint8_t*)0x7fff001fed64 = t616;
    *(uint8_t*)0x7fff001fed63 = t617;
    *(uint8_t*)0x7fff001fed62 = t618;
    *(uint8_t*)0x7fff001fed61 = t619;
    *(uint64_t*)0x7fff001fed60 = v7690;

    // 0x1421d37dc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7757;

    // 0x1421d37f3: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0xda;
    *(uint8_t*)0x7fff001fed56 = 0x87;
    *(uint8_t*)0x7fff001fed55 = 0x3e;
    *(uint8_t*)0x7fff001fed54 = 0x72;
    *(uint8_t*)0x7fff001fed53 = 0xaa;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x6d;
    *(uint64_t*)0x7fff001fed50 = v7839;

    // 0x1421d381b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t620;
    *(uint8_t*)0x7fff001fedbe = t621;
    *(uint8_t*)0x7fff001fedbd = t622;
    *(uint8_t*)0x7fff001fedbc = t623;
    *(uint8_t*)0x7fff001fedbb = t624;
    *(uint8_t*)0x7fff001fedba = t625;
    *(uint8_t*)0x7fff001fedb9 = t626;
    *(uint64_t*)0x7fff001fedb8 = v7908;

    // 0x1421d382d: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t627;
    *(uint8_t*)0x7fff001fee0e = t628;
    *(uint8_t*)0x7fff001fee0d = t629;
    *(uint8_t*)0x7fff001fee0c = t630;
    *(uint8_t*)0x7fff001fee0b = t631;
    *(uint8_t*)0x7fff001fee0a = t632;
    *(uint8_t*)0x7fff001fee09 = t633;
    *(uint64_t*)0x7fff001fee08 = v7933;

    // 0x1421d383e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t634;
    *(uint8_t*)0x7fff001fed5e = t635;
    *(uint8_t*)0x7fff001fed5d = t636;
    *(uint8_t*)0x7fff001fed5c = t637;
    *(uint8_t*)0x7fff001fed5b = t638;
    *(uint8_t*)0x7fff001fed5a = t639;
    *(uint8_t*)0x7fff001fed59 = t640;
    *(uint64_t*)0x7fff001fed58 = v7977;

    // 0x1421d388b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t641;
    *(uint8_t*)0x7fff001fee26 = t642;
    *(uint8_t*)0x7fff001fee25 = t643;
    *(uint8_t*)0x7fff001fee24 = t644;
    *(uint8_t*)0x7fff001fee23 = t645;
    *(uint8_t*)0x7fff001fee22 = t646;
    *(uint8_t*)0x7fff001fee21 = t647;
    *(uint64_t*)0x7fff001fee20 = v8081;

    // 0x1421d3896: mov ecx, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x1421d389c: and ecx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1421d389e: add ecx, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x1421d38a0: lea r11d, [r10 + rsi]
    *(bytes<0>*)<sym> = t651;

    // 0x1421d38aa: sub r11d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1421d38bb: and r9d, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x1421d38c3: mov esi, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x1421d38c6: and esi, edx
    *(bytes<0>*)<sym> = t654;

    // 0x1421d38c8: and eax, edx
    *(bytes<0>*)<sym> = t655;

    // 0x1421d38ca: and r11d, edx
    *(bytes<0>*)<sym> = t656;

    // 0x1421d38db: mov r15d, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x1421d38de: and r15d, edx
    *(bytes<0>*)<sym> = t658;

    // 0x1421d38e1: add ecx, edi
    *(bytes<0>*)<sym> = t659;

    // 0x1421d38e6: cmp esi, eax
    *(bytes<0>*)<sym> = t660;

    // 0x1421d38ee: cmp r11d, eax
    *(bytes<0>*)<sym> = t661;

    // 0x1421d38f5: add ecx, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x1421d38fb: sub ecx, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x1421d38fe: sub ecx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1421d3918: and ecx, eax
    *(bytes<0>*)<sym> = t665;

    // 0x1421d391d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t666;
    *(uint8_t*)0x7fff001fee16 = t667;
    *(uint8_t*)0x7fff001fee15 = t668;
    *(uint8_t*)0x7fff001fee14 = t669;
    *(uint8_t*)0x7fff001fee13 = t670;
    *(uint8_t*)0x7fff001fee12 = t671;
    *(uint8_t*)0x7fff001fee11 = t672;
    *(uint64_t*)0x7fff001fee10 = v8327;

    // 0x1421d3926: and r14d, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x1421d3929: and r13d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1421d3933: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t675;
    *(uint8_t*)0x7fff001fedc6 = t676;
    *(uint8_t*)0x7fff001fedc5 = t677;
    *(uint8_t*)0x7fff001fedc4 = t678;
    *(uint8_t*)0x7fff001fedc3 = t679;
    *(uint8_t*)0x7fff001fedc2 = t680;
    *(uint8_t*)0x7fff001fedc1 = t681;
    *(uint64_t*)0x7fff001fedc0 = v8367;

    // 0x1421d393e: mov ebx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1421d3940: and ebx, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1421d3942: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = t684;
    *(uint8_t*)0x7fff001fedca = t685;
    *(uint8_t*)0x7fff001fedc9 = t686;
    *(uint32_t*)0x7fff001fedc8 = v8397;

    // 0x1421d3945: add eax, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x1421d394a: cmp r15d, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x1421d3950: add edi, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x1421d3956: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t690;

    // 0x1421d3960: mov r12d, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x1421d3963: and r12d, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x1421d3966: or r12d, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x1421d396b: cmp r13d, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x1421d3972: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = t695;

    // 0x1421d3975: add r9d, esi
    *(bytes<0>*)<sym> = t696;

    // 0x1421d3978: neg r9d
    *(bytes<0>*)<sym> = t697;

    // 0x1421d397e: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t698;

    // 0x1421d3989: mov r9d, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x1421d398c: and r9d, esi
    *(bytes<0>*)<sym> = t700;

    // 0x1421d398f: or r9d, edi
    *(bytes<0>*)<sym> = t701;

    // 0x1421d3992: add eax, r12d
    *(bytes<0>*)<sym> = t702;

    // 0x1421d3998: sub eax, edx
    *(bytes<0>*)<sym> = t703;

    // 0x1421d399a: sub eax, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x1421d39c8: xor eax, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x1421d39d5: and ecx, r10d
    *(bytes<0>*)<sym> = t706;

    // 0x1421d39d8: xor ecx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x1421d39df: and r13d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x1421d39e2: and esi, eax
    *(bytes<0>*)<sym> = t709;

    // 0x1421d39e4: cmp dword ptr [rbp - 0x68], r13d
    *(bytes<0>*)<sym> = t710;

    // 0x1421d39f1: add r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t711;

    // 0x1421d39f5: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t712;

    // 0x1421d3a09: cmp esi, r13d
    *(bytes<0>*)<sym> = t713;

    // 0x1421d3a16: add r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t714;

    // 0x1421d3a1a: neg r9d
    *(bytes<0>*)<sym> = t715;

    // 0x1421d3a1d: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t716;

    // 0x1421d3a2f: movzx eax, cl
    *(bytes<0>*)<sym> = t717;
    *(bytes<0>*)<sym> = t718;

    // 0x1421d3a6a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t719;
    *(uint8_t*)0x7fff001fed76 = t720;
    *(uint8_t*)0x7fff001fed75 = t721;
    *(uint8_t*)0x7fff001fed74 = t722;
    *(uint8_t*)0x7fff001fed73 = t723;
    *(uint8_t*)0x7fff001fed72 = t724;
    *(uint8_t*)0x7fff001fed71 = t725;
    *(uint64_t*)0x7fff001fed70 = v8889;

    // 0x1421d3a89: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t726;
    *(uint8_t*)0x7fff001fedc6 = t727;
    *(uint8_t*)0x7fff001fedc5 = t728;
    *(uint8_t*)0x7fff001fedc4 = t729;
    *(uint8_t*)0x7fff001fedc3 = t730;
    *(uint8_t*)0x7fff001fedc2 = t731;
    *(uint8_t*)0x7fff001fedc1 = t732;
    *(uint64_t*)0x7fff001fedc0 = v8938;

    // 0x1421d3a94: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t733;
    *(uint8_t*)0x7fff001fed7e = t734;
    *(uint8_t*)0x7fff001fed7d = t735;
    *(uint8_t*)0x7fff001fed7c = t736;
    *(uint8_t*)0x7fff001fed7b = t737;
    *(uint8_t*)0x7fff001fed7a = t738;
    *(uint8_t*)0x7fff001fed79 = t739;
    *(uint64_t*)0x7fff001fed78 = v8960;

    // 0x1421d3aa8: or eax, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x1421d3aaa: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x1421d3ab4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9000;

    // 0x1421d3aca: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = t741;
    *(uint8_t*)0x7fff001fee12 = t742;
    *(uint8_t*)0x7fff001fee11 = t743;
    *(uint32_t*)0x7fff001fee10 = v8993;

    // 0x1421d3acd: and r10d, eax
    *(bytes<0>*)<sym> = t744;

    // 0x1421d3ae8: lea r11d, [r8 + r9]
    *(bytes<0>*)<sym> = t745;

    // 0x1421d3aec: or r8d, r9d
    *(bytes<0>*)<sym> = t745;

    // 0x1421d3af1: cmp edi, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x1421d3afa: cmp ecx, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x1421d3b01: add r11d, esi
    *(bytes<0>*)<sym> = t747;

    // 0x1421d3b07: and r14d, eax
    *(bytes<0>*)<sym> = t748;

    // 0x1421d3b0a: sub r11d, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x1421d3b0d: sub r11d, edi
    *(bytes<0>*)<sym> = t750;

    // 0x1421d3b10: and eax, r11d
    *(bytes<0>*)<sym> = t751;

    // 0x1421d3b2b: cmp ebx, r14d
    *(bytes<0>*)<sym> = t752;

    // 0x1421d3b31: add r9d, esi
    *(bytes<0>*)<sym> = t753;

    // 0x1421d3b34: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t754;

    // 0x1421d3b45: cmp eax, r14d
    *(bytes<0>*)<sym> = t755;

    // 0x1421d3b4b: add r8d, edi
    *(bytes<0>*)<sym> = t756;

    // 0x1421d3b4e: neg r8d
    *(bytes<0>*)<sym> = t757;

    // 0x1421d3b51: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t758;

    // 0x1421d3b7a: movzx eax, r10b
    *(bytes<0>*)<sym> = t759;
    *(bytes<0>*)<sym> = t760;

    // 0x1421d3b8f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t761;
    *(uint8_t*)0x7fff001feda6 = t762;
    *(uint8_t*)0x7fff001feda5 = t763;
    *(uint8_t*)0x7fff001feda4 = t764;
    *(uint8_t*)0x7fff001feda3 = t765;
    *(uint8_t*)0x7fff001feda2 = t766;
    *(uint8_t*)0x7fff001feda1 = t767;
    *(uint64_t*)0x7fff001feda0 = v9370;

    // 0x1421d3bb1: and r8d, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1421d3bde: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t769;

    // 0x1421d3be2: or esi, edi
    *(bytes<0>*)<sym> = t769;

    // 0x1421d3be6: cmp ecx, r8d
    *(bytes<0>*)<sym> = t770;

    // 0x1421d3bee: cmp r15d, r8d
    *(bytes<0>*)<sym> = t770;

    // 0x1421d3bf4: add r9d, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1421d3bfa: and r10d, r13d
    *(bytes<0>*)<sym> = t772;

    // 0x1421d3bfd: sub r9d, esi
    *(bytes<0>*)<sym> = t773;

    // 0x1421d3c00: sub r9d, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x1421d3c03: and r13d, r9d
    *(bytes<0>*)<sym> = t775;

    // 0x1421d3c21: cmp ebx, r10d
    *(bytes<0>*)<sym> = t776;

    // 0x1421d3c27: add edi, eax
    *(bytes<0>*)<sym> = t777;

    // 0x1421d3c29: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t778;

    // 0x1421d3c38: cmp r13d, r10d
    *(bytes<0>*)<sym> = t779;

    // 0x1421d3c3e: add esi, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x1421d3c40: neg esi
    *(bytes<0>*)<sym> = t781;

    // 0x1421d3c42: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t782;

    // 0x1421d3c6a: movzx eax, r8b
    *(bytes<0>*)<sym> = t783;
    *(bytes<0>*)<sym> = t784;

    // 0x1421d3c72: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t785;
    *(uint8_t*)0x7fff001fedd6 = t786;
    *(uint8_t*)0x7fff001fedd5 = t787;
    *(uint8_t*)0x7fff001fedd4 = t788;
    *(uint8_t*)0x7fff001fedd3 = t789;
    *(uint8_t*)0x7fff001fedd2 = t790;
    *(uint8_t*)0x7fff001fedd1 = t791;
    *(uint64_t*)0x7fff001fedd0 = v9395;

    // 0x1421d3c93: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t792;
    *(uint8_t*)0x7fff001feda6 = t793;
    *(uint8_t*)0x7fff001feda5 = t794;
    *(uint8_t*)0x7fff001feda4 = t795;
    *(uint8_t*)0x7fff001feda3 = t796;
    *(uint8_t*)0x7fff001feda2 = t797;
    *(uint8_t*)0x7fff001feda1 = t798;
    *(uint64_t*)0x7fff001feda0 = v9793;

    // 0x1421d3ca1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t799;
    *(uint8_t*)0x7fff001fedce = t800;
    *(uint8_t*)0x7fff001fedcd = t801;
    *(uint8_t*)0x7fff001fedcc = t802;
    *(uint8_t*)0x7fff001fedcb = t803;
    *(uint8_t*)0x7fff001fedca = t804;
    *(uint8_t*)0x7fff001fedc9 = t805;
    *(uint64_t*)0x7fff001fedc8 = v9810;

    // 0x1421d3ca5: mov eax, r14d
    *(bytes<0>*)<sym> = t806;

    // 0x1421d3cad: and eax, edx
    *(bytes<0>*)<sym> = t807;

    // 0x1421d3cb2: and edi, edx
    *(bytes<0>*)<sym> = t808;

    // 0x1421d3cc2: mov ebx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x1421d3cc4: and ebx, edx
    *(bytes<0>*)<sym> = t810;

    // 0x1421d3cd1: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t809;

    // 0x1421d3cd5: or ecx, esi
    *(bytes<0>*)<sym> = t809;

    // 0x1421d3cda: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3ce5: cmp edx, edi
    *(bytes<0>*)<sym> = t811;

    // 0x1421d3cea: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t812;

    // 0x1421d3cf6: sub r8d, eax
    *(bytes<0>*)<sym> = t813;

    // 0x1421d3d08: and edi, eax
    *(bytes<0>*)<sym> = t814;

    // 0x1421d3d0a: and r9d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1421d3d18: mov r8d, r10d
    *(bytes<0>*)<sym> = t816;

    // 0x1421d3d1b: and r8d, eax
    *(bytes<0>*)<sym> = t817;

    // 0x1421d3d1e: mov dword ptr [rbp - 0x20], r8d
    *(uint8_t*)0x7fff001fee13 = t818;
    *(uint8_t*)0x7fff001fee12 = t819;
    *(uint8_t*)0x7fff001fee11 = t820;
    *(uint32_t*)0x7fff001fee10 = v10026;

    // 0x1421d3d22: lea eax, [r12 + r10]
    *(bytes<0>*)<sym> = t816;

    // 0x1421d3d26: or r10d, r12d
    *(bytes<0>*)<sym> = t816;

    // 0x1421d3d2c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3d38: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3d4e: cmp r9d, edi
    *(bytes<0>*)<sym> = t821;

    // 0x1421d3d63: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10128;

    // 0x1421d3d83: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10145;

    // 0x1421d3d87: mov edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t812;

    // 0x1421d3d8a: add ecx, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1421d3d8c: neg ecx
    *(bytes<0>*)<sym> = t823;

    // 0x1421d3d90: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t824;

    // 0x1421d3da7: mov ecx, esi
    *(bytes<0>*)<sym> = t825;

    // 0x1421d3da9: and ecx, edi
    *(bytes<0>*)<sym> = t826;

    // 0x1421d3dab: or ecx, r14d
    *(bytes<0>*)<sym> = t827;

    // 0x1421d3db8: and edi, r9d
    *(bytes<0>*)<sym> = t828;

    // 0x1421d3dbe: sub eax, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x1421d3dc0: and r9d, eax
    *(bytes<0>*)<sym> = t830;

    // 0x1421d3dc3: mov dword ptr [rbp - 0xf8], r9d
    *(uint8_t*)0x7fff001fed3b = t831;
    *(uint8_t*)0x7fff001fed3a = t832;
    *(uint8_t*)0x7fff001fed39 = t833;
    *(uint32_t*)0x7fff001fed38 = v10262;

    // 0x1421d3dd1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t834;
    *(uint8_t*)0x7fff001fee26 = t835;
    *(uint8_t*)0x7fff001fee25 = t836;
    *(uint8_t*)0x7fff001fee24 = t837;
    *(uint8_t*)0x7fff001fee23 = t838;
    *(uint8_t*)0x7fff001fee22 = t839;
    *(uint8_t*)0x7fff001fee21 = t840;
    *(uint64_t*)0x7fff001fee20 = v10284;

    // 0x1421d3de8: mov edx, r9d
    *(bytes<0>*)<sym> = t841;

    // 0x1421d3df6: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3e06: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3e17: cmp dword ptr [rbp - 0xf8], edi
    *(bytes<0>*)<sym> = t842;

    // 0x1421d3e27: add ecx, r10d
    *(bytes<0>*)<sym> = t843;

    // 0x1421d3e2a: neg ecx
    *(bytes<0>*)<sym> = t844;

    // 0x1421d3e2c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t845;

    // 0x1421d3e49: movzx eax, cl
    *(bytes<0>*)<sym> = t846;
    *(bytes<0>*)<sym> = t847;

    // 0x1421d3e69: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t848;
    *(uint8_t*)0x7fff001fee26 = t849;
    *(uint8_t*)0x7fff001fee25 = t850;
    *(uint8_t*)0x7fff001fee24 = t851;
    *(uint8_t*)0x7fff001fee23 = t852;
    *(uint8_t*)0x7fff001fee22 = t853;
    *(uint8_t*)0x7fff001fee21 = t854;
    *(uint64_t*)0x7fff001fee20 = v10534;

    // 0x1421d3fd6: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t855;
    *(uint8_t*)0x7fff001fee46 = t856;
    *(uint8_t*)0x7fff001fee45 = t857;
    *(uint8_t*)0x7fff001fee44 = t858;
    *(uint8_t*)0x7fff001fee43 = t859;
    *(uint8_t*)0x7fff001fee42 = t860;
    *(uint8_t*)0x7fff001fee41 = t861;
    *(uint64_t*)0x7fff001fee40 = v10935;

    // 0x1421d3fe1: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t862;
    *(uint8_t*)0x7fff001fee4e = t863;
    *(uint8_t*)0x7fff001fee4d = t864;
    *(uint8_t*)0x7fff001fee4c = t865;
    *(uint8_t*)0x7fff001fee4b = t866;
    *(uint8_t*)0x7fff001fee4a = t867;
    *(uint8_t*)0x7fff001fee49 = t868;
    *(uint64_t*)0x7fff001fee48 = v10948;

    // 0x1421d3fed: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t869;
    *(uint8_t*)0x7fff001fee76 = t870;
    *(uint8_t*)0x7fff001fee75 = t871;
    *(uint8_t*)0x7fff001fee74 = t872;
    *(uint8_t*)0x7fff001fee73 = t873;
    *(uint8_t*)0x7fff001fee72 = t874;
    *(uint8_t*)0x7fff001fee71 = t875;
    *(uint64_t*)0x7fff001fee70 = v10961;

    // 0x1421d3ff9: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t876;
    *(uint8_t*)0x7fff001feece = t877;
    *(uint8_t*)0x7fff001feecd = t878;
    *(uint8_t*)0x7fff001feecc = t879;
    *(uint8_t*)0x7fff001feecb = t880;
    *(uint8_t*)0x7fff001feeca = t881;
    *(uint8_t*)0x7fff001feec9 = t882;
    *(uint64_t*)0x7fff001feec8 = v10974;

    // 0x1421d4005: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t883;
    *(uint8_t*)0x7fff001fef2e = t884;
    *(uint8_t*)0x7fff001fef2d = t885;
    *(uint8_t*)0x7fff001fef2c = t886;
    *(uint8_t*)0x7fff001fef2b = t887;
    *(uint8_t*)0x7fff001fef2a = t888;
    *(uint8_t*)0x7fff001fef29 = t889;
    *(uint64_t*)0x7fff001fef28 = v10987;

    // 0x1421d400d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10745;

    // 0x1421d4015: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t890;
    *(uint8_t*)0x7fff001fef96 = t891;
    *(uint8_t*)0x7fff001fef95 = t892;
    *(uint8_t*)0x7fff001fef94 = t893;
    *(uint8_t*)0x7fff001fef93 = t894;
    *(uint8_t*)0x7fff001fef92 = t895;
    *(uint8_t*)0x7fff001fef91 = t896;
    *(uint64_t*)0x7fff001fef90 = v10848;

    // 0x1421d403d: movzx eax, al
    *(bytes<0>*)<sym> = t897;
    *(bytes<0>*)<sym> = t898;

    // 0x1421d404c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t899;
    *(uint8_t*)0x7fff001fefb6 = t900;
    *(uint8_t*)0x7fff001fefb5 = t901;
    *(uint8_t*)0x7fff001fefb4 = t902;
    *(uint8_t*)0x7fff001fefb3 = t903;
    *(uint8_t*)0x7fff001fefb2 = t904;
    *(uint8_t*)0x7fff001fefb1 = t905;
    *(uint64_t*)0x7fff001fefb0 = v11094;

    // 0x1421d40eb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t906;
    *(uint8_t*)0x7fff001fefde = t907;
    *(uint8_t*)0x7fff001fefdd = t908;
    *(uint8_t*)0x7fff001fefdc = t909;
    *(uint8_t*)0x7fff001fefdb = t910;
    *(uint8_t*)0x7fff001fefda = t911;
    *(uint8_t*)0x7fff001fefd9 = t912;
    *(uint64_t*)0x7fff001fefd8 = v11258;

    // 0x1421d4162: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t913;
    *(uint8_t*)0x7fff001fefe6 = t914;
    *(uint8_t*)0x7fff001fefe5 = t915;
    *(uint8_t*)0x7fff001fefe4 = t916;
    *(uint8_t*)0x7fff001fefe3 = t917;
    *(uint8_t*)0x7fff001fefe2 = t918;
    *(uint8_t*)0x7fff001fefe1 = t919;
    *(uint64_t*)0x7fff001fefe0 = v11377;

    // 0x14049148c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x140491491;

    // 0x140491499: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x14049149d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t920;
    *(uint8_t*)0x7fff001feff6 = t921;
    *(uint8_t*)0x7fff001feff5 = t922;
    *(uint8_t*)0x7fff001feff4 = t923;
    *(uint8_t*)0x7fff001feff3 = t924;
    *(uint8_t*)0x7fff001feff2 = t925;
    *(uint8_t*)0x7fff001feff1 = t926;
    *(uint64_t*)0x7fff001feff0 = v11648;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t927;
    *(uint8_t*)0x7fff001fefee = t928;
    *(uint8_t*)0x7fff001fefed = t929;
    *(uint8_t*)0x7fff001fefec = t930;
    *(uint8_t*)0x7fff001fefeb = t931;
    *(uint8_t*)0x7fff001fefea = t932;
    *(uint8_t*)0x7fff001fefe9 = t933;
    *(uint64_t*)0x7fff001fefe8 = v11656;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t934;
    *(uint8_t*)0x7fff001fefe6 = t935;
    *(uint8_t*)0x7fff001fefe5 = t936;
    *(uint8_t*)0x7fff001fefe4 = t937;
    *(uint8_t*)0x7fff001fefe3 = t938;
    *(uint8_t*)0x7fff001fefe2 = t939;
    *(uint8_t*)0x7fff001fefe1 = t940;
    *(uint64_t*)0x7fff001fefe0 = v11688;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t941;
    *(uint8_t*)0x7fff001fefde = t942;
    *(uint8_t*)0x7fff001fefdd = t943;
    *(uint8_t*)0x7fff001fefdc = t944;
    *(uint8_t*)0x7fff001fefdb = t945;
    *(uint8_t*)0x7fff001fefda = t946;
    *(uint8_t*)0x7fff001fefd9 = t947;
    *(uint64_t*)0x7fff001fefd8 = v11686;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;
```
