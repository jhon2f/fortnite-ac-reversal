# Devirtualized pseudocode — chain bdll_1803fa12e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fa12e` |
| seed | `0x425b8cbaedac450e` |
| insns_emulated | `4000` |
| expected_insns | `1739` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x89c42310d31981bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1641 |
| raw mem_writes | 5983 |
| stmts after lifting | 3394 |
| constant-only writes before fold | 2034 |
| constant-only writes after fold  | 2034 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1290 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.82 |

## Final register state (meta.final_regs)

```
   rax = 0x36c0c486711b3e8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x89c42310d31981c1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2822)
    t2 = zext<?>(v2825)
    t3 = zext<?>(v2833)
    t4 = zext<?>(v2836)
    t5 = (v2844 >> 0x1c)
    t6 = zext<?>(v2853)
    t7 = zext<?>(v2856)
    t8 = zext<?>(v2872)
    t9 = zext<?>(v2875)
   t10 = zext<?>(v2888)
   t11 = (v2876 << 0x1c)
   t12 = (v2837 | v2896)
   t13 = (v2910 >> 0x38)
   t14 = zext<?>(v2927)
   t15 = concat(extract<63:8>(v2928), (extract<7:0>(v2912) + zext<?>(v2921)))
   t16 = zext<?>(v2939)
   t17 = (v2940 << 0x38)
   t18 = (v2903 & v2949)
   t19 = (v2951 | v2942)
   t20 = (v2988 - v2958)
   t21 = (v3186 - v3136)
   t22 = (v3196 - v3179)
   t23 = (v3206 + v3198)
   t24 = (v3179 + v3136)
   t25 = (v3220 + v3216)
   t26 = (v3245 - v2818)
   t27 = zext<?>(v3274)
   t28 = zext<?>(v3279)
   t29 = concat(0x0, ((v3296 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3304)
   t31 = (v3313 << 0x1c)
   t32 = (v3280 | v3315)
   t33 = concat(extract<63:8>(v3305), ((v3334 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v3296 == 1) ? 0x1 : 0x0) & ((v3334 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((v3296 == 1) ? 0x1 : 0x0) & ((v3334 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2912)))
   t36 = (v3322 & v3353)
   t37 = zext<?>(v3363)
   t38 = (v3364 << 0x38)
   t39 = (v3355 | v3366)
   t40 = (v3380 - v3373)
   t41 = (v3405 - v3398)
   t42 = (v3415 + v3407)
   t43 = (v3398 + v3136)
   t44 = (v3429 + v3425)
   t45 = (v3475 - v3468)
   t46 = (v3485 + v3477)
   t47 = (v3468 + v3136)
   t48 = (v3499 + v3495)
   t49 = (v3545 - v3538)
   t50 = (v3555 + v3547)
   t51 = (v3565 + v3136)
   t52 = (v3567 + v3538)
   t53 = (v3188 - v3619)
   t54 = (v3634 + v3626)
   t55 = (v3619 + v3136)
   t56 = (v3644 + v3663)
   t57 = (v7545 ^ v7541)
   t58 = (v7547 * v7541)
   t59 = (v7558 >> 0x3c)
   t60 = (v7567 >> 0x6)
   t61 = zext<?>(v7580)
   t62 = (v7573 >> (zext<64>(extract<7:0>(v7560)) & 0x3f))
   t63 = (v7583 ^ v7554)
   t64 = (v7599 ^ v7597)
   t65 = (v7603 * v7597)
   t66 = (v7614 >> 0x3c)
   t67 = (v7623 >> 0x6)
   t68 = zext<?>(v7634)
   t69 = (v7627 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
   t70 = (v7590 * v7541)
   t71 = (v7650 ^ v7648)
   t72 = (v7652 * v7648)
   t73 = (v7663 >> 0x3c)
   t74 = (v7672 >> 0x6)
   t75 = zext<?>(v7683)
   t76 = (v7676 >> (zext<64>(extract<7:0>(v7665)) & 0x3f))
   t77 = (v7637 ^ v7610)
   t78 = (v7693 * v7597)
   t79 = (v7686 ^ v7659)
   t80 = (v7704 * v7648)
   t81 = (v7711 ^ v7644)
   t82 = (v7724 ^ v7722)
   t83 = (v7726 * v7722)
   t84 = (v7737 >> 0x3c)
   t85 = (v7746 >> 0x6)
   t86 = zext<?>(v7757)
   t87 = (v7750 >> (zext<64>(extract<7:0>(v7739)) & 0x3f))
   t88 = (v7767 ^ v7715)
   t89 = (v7760 ^ v7733)
   t90 = (v7776 * v7722)
   t91 = (v7783 ^ v7644)
   t92 = (v7794 ^ v7787)
   t93 = (v7818 & v7820)
   t94 = (v7700 ^ v7644)
   t95 = (v7858 + v7840)
   t96 = (v7796 | v7769)
   t97 = concat(0x0, ((v7880 == 1) ? 0x1 : 0x0))
   t98 = (v7886 ^ v7884)
   t99 = (v7888 * v7884)
  t100 = (v7899 >> 0x3c)
  t101 = (v7908 >> 0x6)
  t102 = zext<?>(v7919)
  t103 = (v7912 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
  t104 = (v7922 ^ v7895)
  t105 = (v7929 * v7884)
  t106 = (v7936 ^ v7644)
  t107 = concat(0x0, ((v7962 == 1) ? 0x1 : 0x0))
  t108 = (v7970 ^ v7968)
  t109 = (v7972 * v7968)
  t110 = (v7983 >> 0x3c)
  t111 = (v8011 >> 0x20)
  t112 = zext<?>(v8022)
  t113 = (v8015 >> (zext<64>(extract<7:0>(v7985)) & 0x3f))
  t114 = zext<?>(v8032)
  t115 = (v8053 ^ v8051)
  t116 = (v8055 * v8051)
  t117 = (v8066 >> 0x3c)
  t118 = (v8075 >> 0x20)
  t119 = zext<?>(v8086)
  t120 = (v8079 >> (zext<64>(extract<7:0>(v8068)) & 0x3f))
  t121 = (v8025 ^ v7979)
  t122 = (v8096 * v7968)
  t123 = (v8089 ^ v8062)
  t124 = (v8107 * v8051)
  t125 = (v7860 * v8033)
  t126 = (v8133 - v8118)
  t127 = (v8103 ^ v8114)
  t128 = concat(0x0, ((v8182 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v8186)
  t130 = (v8198 ^ v8196)
  t131 = (v8200 * v8196)
  t132 = (v8211 >> 0x3c)
  t133 = (v8220 >> 0x20)
  t134 = zext<?>(v8231)
  t135 = (v8224 >> (zext<64>(extract<7:0>(v8213)) & 0x3f))
  t136 = (v8234 ^ v8207)
  t137 = (v8241 * v8196)
  t138 = (v8248 ^ v8114)
  t139 = concat(extract<63:8>(v8062), ((v8267 == 1) ? 0x1 : 0x0))
  t140 = (v8277 ^ v8275)
  t141 = (v8279 * v8275)
  t142 = (v8290 >> 0x3c)
  t143 = (v8299 >> 0x20)
  t144 = zext<?>(v8310)
  t145 = (v8303 >> (zext<64>(extract<7:0>(v8292)) & 0x3f))
  t146 = (v8313 ^ v8286)
  t147 = (v8320 * v8275)
  t148 = concat(extract<63:8>(v8331), (((v8182 == 1) ? 0x1 : 0x0) & ((v8267 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v8331), ((((v8182 == 1) ? 0x1 : 0x0) & ((v8267 == 1) ? 0x1 : 0x0)) & 0x1))
  t150 = (v8327 ^ v8114)
  t151 = concat(0x0, ((v8369 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v8373)
  t153 = (v8385 ^ v8383)
  t154 = (v8387 * v8383)
  t155 = (v8398 >> 0x3c)
  t156 = (v8407 >> 0x20)
  t157 = zext<?>(v8418)
  t158 = (v8411 >> (zext<64>(extract<7:0>(v8400)) & 0x3f))
  t159 = (v8421 ^ v8394)
  t160 = (v8428 * v8383)
  t161 = (v8435 ^ v8114)
  t162 = (v8156 + v8118)
  t163 = (v8465 - v8457)
  t164 = (v8475 + v8467)
  t165 = zext<?>(v8486)
  t166 = zext<?>(v8489)
  t167 = (v8477 * v8497)
  t168 = (v8558 + v8457)
  t169 = (v8636 - v8562)
  t170 = concat(extract<63:8>(v8374), 0x1)
  t171 = concat(extract<63:8>(v8187), 0x1)
  t172 = zext<?>(v8840)
  t173 = concat(extract<63:8>(v8841), 0x1)
  t174 = concat(extract<63:8>(v8841), 0x0)
  t175 = (v8960 - v8562)
  t176 = (v8562 + v2792)
  t177 = (v8994 + v8986)
  t178 = (v9051 - v7822)
  t179 = (v9061 | v8143)
  t180 = (v9088 * v9053)
  t181 = zext<?>(v9101)
  t182 = concat(extract<63:8>(v9102), (extract<7:0>(v9099) & extract<7:0>(v9049)))
  t183 = zext<?>(v9111)
  t184 = concat(extract<63:8>(v9112), (extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))))
  t185 = zext<?>(v9124)
  t186 = concat(extract<63:8>(v9125), (extract<7:0>(v9099) & 0x7))
  t187 = concat(extract<63:8>(v9114), (extract<7:0>((v9099 + v9049)) & 0x7))
  t188 = zext<?>(v9141)
  t189 = zext<?>(v9146)
  t190 = concat(extract<63:8>(v9154), (extract<7:0>(v9146) & 0x7))
  t191 = zext<?>(v9163)
  t192 = zext<?>(v9166)
  t193 = zext<?>(v9174)
  t194 = concat(extract<63:8>(v9147), (extract<7:0>(v9146) & extract<7:0>(v9166)))
  t195 = concat(0xba231d37f39e95, (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v9112), ((extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))) & 0x7))
  t197 = concat(0xae902e50a6420b, (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0))
  t198 = concat(extract<63:8>(v9175), (extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v9219)
  t200 = concat(extract<63:8>(v9175), ((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))))
  t201 = concat(extract<63:8>(v9175), (((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)))
  t202 = zext<?>(v9238)
  t203 = concat(extract<63:8>(v9175), ((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) << 0x3))
  t204 = concat(extract<63:8>(v9175), (((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))) & 0x7)))
  t205 = concat(extract<63:8>(v9220), ((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) & 0x7))
  t206 = concat(extract<63:8>(v9239), ((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) & 0x7))
  t207 = zext<?>(v9269)
  t208 = zext<?>(v9272)
  t209 = zext<?>(v9280)
  t210 = concat(extract<63:8>(v9288), (extract<7:0>(v9280) & extract<7:0>(v9272)))
  t211 = concat(extract<63:8>(v9154), (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0))
  t212 = concat(extract<63:8>(v9167), (extract<7:0>(v9166) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v9167), ((v9320 == 1) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v9167), (((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v9167), ((((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) | (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0)))
  t216 = concat(extract<63:8>(v9239), (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v9147), ((extract<7:0>(v9146) & extract<7:0>(v9166)) + (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v9147), -(((extract<7:0>(v9146) & extract<7:0>(v9166)) + (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0))))
  t219 = concat(extract<63:8>(v9147), ((v9375 == 1) ? 0x1 : 0x0))
  t220 = concat(extract<63:8>(v9281), (extract<7:0>(v9280) + extract<7:0>(v9272)))
  t221 = concat(extract<63:8>(v9147), (((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v9147), ((((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) | (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0)))
  t223 = concat(extract<63:8>(v9147), (((((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) | (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9280) & extract<7:0>(v9272))))
  t224 = concat(extract<63:8>(v9281), ((extract<7:0>(v9280) + extract<7:0>(v9272)) + ((((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) | (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0))))
  t225 = concat(extract<63:8>(v9281), (((extract<7:0>(v9280) + extract<7:0>(v9272)) + ((((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) | (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0))) - (((((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) | (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9280) & extract<7:0>(v9272)))))
  t226 = concat(extract<63:8>(v9281), ((((extract<7:0>(v9280) + extract<7:0>(v9272)) + ((((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) | (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0))) - (((((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) | (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9280) & extract<7:0>(v9272)))) << 0x6))
  t227 = concat(extract<63:8>(v9175), ((((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))) & 0x7)) & 0x3f))
  t228 = concat(extract<63:8>(v9175), (((((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))) & 0x7)) & 0x3f) | ((((extract<7:0>(v9280) + extract<7:0>(v9272)) + ((((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) | (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0))) - (((((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) | (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9280) & extract<7:0>(v9272)))) << 0x6)))
  t229 = (v9446 & 0xffffffffffffff00)
  t230 = zext<?>(v9456)
  t231 = (v9457 | v9448)
  t232 = (v9466 * v9459)
  t233 = (v9468 - v9472)
  t234 = (v9474 - v9095)
  t235 = (v9472 + v9095)
  t236 = (v9529 >> 0x3a)
  t237 = (v9538 - v9531)
  t238 = (v9559 | v8033)
  t239 = (v9561 * v9540)
  t240 = (v9531 + v9579)
  t241 = concat(extract<63:8>(v9049), 0x1)
  t242 = -(v9583)
  t243 = (v10066 - v9579)
  t244 = (v10160 * v10162)
  t245 = (v10162 - v10168)
  t246 = (v10180 * v10170)
  t247 = (v10152 ^ v10168)
  t248 = (v10168 + v10182)
  t249 = (v10186 - v10193)
  t250 = (v10182 + v10205)
  t251 = (v10170 - v10209)
  t252 = (v10244 ^ v10168)
  t253 = (v10253 - v10193)
  t254 = (v10255 - v10205)
  t255 = (v10164 - v10193)
  t256 = (v10271 - v10205)
  t257 = (v10205 + v10193)
  t258 = (v10217 * v10295)
  t259 = (v10263 - v10297)
  t260 = (v10279 - v10297)
  t261 = (v10287 + v10297)
  t262 = (v10178 * v10382)
  t263 = (v10402 - v10394)
  t264 = (v10368 + v10404)
  t265 = (v10394 + v10420)
  t266 = (v10420 + v10390)
  t267 = (v10382 - v10432)
  t268 = (v10440 * v10295)
  t269 = (v10448 + v10424)
  t270 = (v10559 - v10452)
  t271 = (v10611 - v10452)
  t272 = (v10643 * v10376)
  t273 = (v10645 - v10452)
  t274 = (v10769 - v10737)
  t275 = (v10779 * v10771)
  t276 = (v10785 - v10781)
  t277 = (v10816 - v10801)
  t278 = (v10771 - v10844)
  t279 = (v10844 + v10737)
  t280 = (v10907 - v10246)
  t281 = concat(extract<63:8>(v10349), 0x0)
  t282 = concat(extract<63:8>(v10349), 0x1)
  t283 = (v11054 + v10246)
  t284 = zext<?>(v11159)
  t285 = concat(extract<63:8>(v11160), (((v8369 == 1) ? 0x1 : 0x0) & ((v8267 == 1) ? 0x1 : 0x0)))
  t286 = concat(extract<63:8>(v11160), ((((v8369 == 1) ? 0x1 : 0x0) & ((v8267 == 1) ? 0x1 : 0x0)) & 0x1))
  t287 = zext<?>(v11177)
  t288 = zext<?>(v11180)
  t289 = zext<?>(v11183)
  t290 = zext<?>(v11191)
  t291 = (v11463 + v11461)
  t292 = (v11473 - v11465)
  t293 = (v11475 * v11483)
  t294 = (v11485 + v11465)
  t295 = (v11497 - v11489)
  t296 = (v11507 + v11489)
  t297 = (v11567 - v11569)
  t298 = (v11569 + v11461)
  t299 = (v11589 + v11587)
  t300 = (v11622 * v11624)
  t301 = (v11630 * v11624)
  t302 = (v11636 + v11632)
  t303 = (v11632 - v11646)
  t304 = (v11658 + v11650)
  t305 = (v11660 * v11483)
  t306 = (v11650 - v11668)
  t307 = (v11680 + v11672)
  t308 = (v11702 + v11694)
  t309 = (v11626 + v3017)
  t310 = (v11716 + v11646)
  t311 = (v11724 + v11668)
  t312 = (v11748 + v10937)
  t313 = (v11764 + v11756)
  t314 = (v11950 * v11948)
  t315 = (v11956 >> 0x20)
  t316 = (v11965 >> 0x3c)
  t317 = (v11958 >> (zext<64>(extract<7:0>(v11967)) & 0x3f))
  t318 = (v11974 ^ v11952)
  t319 = (v11983 * v11948)
  t320 = (v11990 ^ v11946)
  t321 = (v12001 * v11994)
  t322 = -(v12003)
  t323 = (v12019 * v11994)
  t324 = -(v12021)
  t325 = (v12037 * v11994)
  t326 = -(v12039)
  t327 = (v12055 * v11994)
  t328 = (v12061 ^ v11946)
  t329 = (v12063 ^ v12057)
  t330 = (v12077 * v11994)
  t331 = (v12083 - v12079)
  t332 = extract<63:56>(v2059)
  t333 = extract<55:48>(v2059)
  t334 = extract<47:40>(v2059)
  t335 = extract<39:32>(v2059)
  t336 = extract<31:24>(v2059)
  t337 = extract<23:16>(v2059)
  t338 = extract<15:8>(v2059)
  t339 = extract<63:56>(v2050)
  t340 = extract<55:48>(v2050)
  t341 = extract<47:40>(v2050)
  t342 = extract<39:32>(v2050)
  t343 = extract<31:24>(v2050)
  t344 = extract<23:16>(v2050)
  t345 = extract<15:8>(v2050)
  t346 = extract<63:56>(v2056)
  t347 = extract<55:48>(v2056)
  t348 = extract<47:40>(v2056)
  t349 = extract<39:32>(v2056)
  t350 = extract<31:24>(v2056)
  t351 = extract<23:16>(v2056)
  t352 = extract<15:8>(v2056)
  t353 = extract<63:56>(v2048)
  t354 = extract<55:48>(v2048)
  t355 = extract<47:40>(v2048)
  t356 = extract<39:32>(v2048)
  t357 = extract<31:24>(v2048)
  t358 = extract<23:16>(v2048)
  t359 = extract<15:8>(v2048)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v2055)
  t368 = extract<55:48>(v2055)
  t369 = extract<47:40>(v2055)
  t370 = extract<39:32>(v2055)
  t371 = extract<31:24>(v2055)
  t372 = extract<23:16>(v2055)
  t373 = extract<15:8>(v2055)
  t374 = extract<63:56>(v2054)
  t375 = extract<55:48>(v2054)
  t376 = extract<47:40>(v2054)
  t377 = extract<39:32>(v2054)
  t378 = extract<31:24>(v2054)
  t379 = extract<23:16>(v2054)
  t380 = extract<15:8>(v2054)
  t381 = extract<63:56>(v2051)
  t382 = extract<55:48>(v2051)
  t383 = extract<47:40>(v2051)
  t384 = extract<39:32>(v2051)
  t385 = extract<31:24>(v2051)
  t386 = extract<23:16>(v2051)
  t387 = extract<15:8>(v2051)
  t388 = extract<63:56>(v2247)
  t389 = extract<55:48>(v2247)
  t390 = extract<47:40>(v2247)
  t391 = extract<39:32>(v2247)
  t392 = extract<31:24>(v2247)
  t393 = extract<23:16>(v2247)
  t394 = extract<15:8>(v2247)
  t395 = extract<63:56>(v2058)
  t396 = extract<55:48>(v2058)
  t397 = extract<47:40>(v2058)
  t398 = extract<39:32>(v2058)
  t399 = extract<31:24>(v2058)
  t400 = extract<23:16>(v2058)
  t401 = extract<15:8>(v2058)
  t402 = extract<63:56>(v2053)
  t403 = extract<55:48>(v2053)
  t404 = extract<47:40>(v2053)
  t405 = extract<39:32>(v2053)
  t406 = extract<31:24>(v2053)
  t407 = extract<23:16>(v2053)
  t408 = extract<15:8>(v2053)
  t409 = extract<63:56>(v2057)
  t410 = extract<55:48>(v2057)
  t411 = extract<47:40>(v2057)
  t412 = extract<39:32>(v2057)
  t413 = extract<31:24>(v2057)
  t414 = extract<23:16>(v2057)
  t415 = extract<15:8>(v2057)
  t416 = extract<63:56>(v2805)
  t417 = extract<55:48>(v2805)
  t418 = extract<47:40>(v2805)
  t419 = extract<39:32>(v2805)
  t420 = extract<31:24>(v2805)
  t421 = extract<23:16>(v2805)
  t422 = extract<15:8>(v2805)
  t423 = extract<31:0>(v2818)
  t424 = (v2822 & 0xfffffff)
  t425 = extract<31:0>((0x20 + v2818))
  t426 = (v2833 & 0xfffffff)
  t427 = extract<31:0>(v2846)
  t428 = (v2853 & 0xfffffff)
  t429 = (v2836 - v2825)
  t430 = (v2872 + zext<?>(v2866))
  t431 = (v2875 & 0xfffffff)
  t432 = (v2888 - v2856)
  t433 = extract<31:0>(v2912)
  t434 = (extract<7:0>(v2912) + zext<?>(v2921))
  t435 = zext<?>(v2938)
  t436 = extract<63:56>(v3004)
  t437 = extract<55:48>(v3004)
  t438 = extract<47:40>(v3004)
  t439 = extract<39:32>(v3004)
  t440 = extract<31:24>(v3004)
  t441 = extract<23:16>(v3004)
  t442 = extract<15:8>(v3004)
  t443 = extract<63:56>(v3030)
  t444 = extract<55:48>(v3030)
  t445 = extract<47:40>(v3030)
  t446 = extract<39:32>(v3030)
  t447 = extract<31:24>(v3030)
  t448 = extract<23:16>(v3030)
  t449 = extract<15:8>(v3030)
  t450 = extract<63:56>(v3043)
  t451 = extract<55:48>(v3043)
  t452 = extract<47:40>(v3043)
  t453 = extract<39:32>(v3043)
  t454 = extract<31:24>(v3043)
  t455 = extract<23:16>(v3043)
  t456 = extract<15:8>(v3043)
  t457 = extract<63:56>(v3069)
  t458 = extract<55:48>(v3069)
  t459 = extract<47:40>(v3069)
  t460 = extract<39:32>(v3069)
  t461 = extract<31:24>(v3069)
  t462 = extract<23:16>(v3069)
  t463 = extract<15:8>(v3069)
  t464 = extract<63:56>(v3084)
  t465 = extract<55:48>(v3084)
  t466 = extract<47:40>(v3084)
  t467 = extract<39:32>(v3084)
  t468 = extract<31:24>(v3084)
  t469 = extract<23:16>(v3084)
  t470 = extract<15:8>(v3084)
  t471 = extract<63:56>(v2818)
  t472 = extract<55:48>(v2818)
  t473 = extract<47:40>(v2818)
  t474 = extract<39:32>(v2818)
  t475 = extract<31:24>(v2818)
  t476 = extract<23:16>(v2818)
  t477 = extract<15:8>(v2818)
  t478 = extract<31:0>((0x10 + v2818))
  t479 = (v3274 & 0xfffffff)
  t480 = (v3279 - 0x10)
  t481 = (extract<31:0>(v2846) + extract<31:0>(v3302))
  t482 = (v3304 & 0xfffffff)
  t483 = ((((v3296 == 1) ? 0x1 : 0x0) & ((v3334 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2912))
  t484 = zext<?>(v3362)
  t485 = extract<63:56>(v3575)
  t486 = extract<55:48>(v3575)
  t487 = extract<47:40>(v3575)
  t488 = extract<39:32>(v3575)
  t489 = extract<31:24>(v3575)
  t490 = extract<23:16>(v3575)
  t491 = extract<15:8>(v3575)
  t492 = extract<31:0>(v7560)
  t493 = extract<31:0>(v7616)
  t494 = extract<31:0>(v7665)
  t495 = extract<31:0>(v7739)
  t496 = extract<63:56>(v7822)
  t497 = extract<55:48>(v7822)
  t498 = extract<47:40>(v7822)
  t499 = extract<39:32>(v7822)
  t500 = extract<31:24>(v7822)
  t501 = extract<23:16>(v7822)
  t502 = extract<15:8>(v7822)
  t503 = extract<63:56>(v7840)
  t504 = extract<55:48>(v7840)
  t505 = extract<47:40>(v7840)
  t506 = extract<39:32>(v7840)
  t507 = extract<31:24>(v7840)
  t508 = extract<23:16>(v7840)
  t509 = extract<15:8>(v7840)
  t510 = extract<31:0>(v7901)
  t511 = (v7940 - v7947)
  t512 = extract<31:0>(v7985)
  t513 = (extract<31:0>(v7966) & extract<31:0>(v7882))
  t514 = extract<63:56>(v8033)
  t515 = extract<55:48>(v8033)
  t516 = extract<47:40>(v8033)
  t517 = extract<39:32>(v8033)
  t518 = extract<31:24>(v8032)
  t519 = extract<23:16>(v8032)
  t520 = extract<15:8>(v8032)
  t521 = extract<31:0>(v8068)
  t522 = (v8160 - v8167)
  t523 = extract<31:0>(v8184)
  t524 = ((v8182 == 1) ? 0x1 : 0x0)
  t525 = extract<31:0>(v8213)
  t526 = (v8252 - v8259)
  t527 = extract<31:0>(v8292)
  t528 = (v8347 - v8354)
  t529 = extract<31:0>(v8371)
  t530 = ((v8369 == 1) ? 0x1 : 0x0)
  t531 = extract<31:0>(v8400)
  t532 = extract<63:56>(v8439)
  t533 = extract<55:48>(v8439)
  t534 = extract<47:40>(v8439)
  t535 = extract<39:32>(v8439)
  t536 = extract<31:24>(v8439)
  t537 = extract<23:16>(v8439)
  t538 = extract<15:8>(v8439)
  t539 = ((((v8182 == 1) ? 0x1 : 0x0) & ((v8267 == 1) ? 0x1 : 0x0)) & 0x1)
  t540 = zext<?>(v8485)
  t541 = (v8486 & v8373)
  t542 = extract<63:56>(v8490)
  t543 = extract<55:48>(v8490)
  t544 = extract<47:40>(v8490)
  t545 = extract<39:32>(v8490)
  t546 = extract<31:24>(v8489)
  t547 = extract<23:16>(v8489)
  t548 = extract<15:8>(v8489)
  t549 = extract<31:0>(v8774)
  t550 = extract<63:56>(v9030)
  t551 = extract<55:48>(v9030)
  t552 = extract<47:40>(v9030)
  t553 = extract<39:32>(v9030)
  t554 = extract<31:24>(v9030)
  t555 = extract<23:16>(v9030)
  t556 = extract<15:8>(v9030)
  t557 = extract<63:56>(v9063)
  t558 = extract<55:48>(v9063)
  t559 = extract<47:40>(v9063)
  t560 = extract<39:32>(v9063)
  t561 = extract<31:24>(v9063)
  t562 = extract<23:16>(v9063)
  t563 = extract<15:8>(v9063)
  t564 = extract<31:0>(v9099)
  t565 = extract<31:0>((v9099 + v9049))
  t566 = (v9141 >> 0x3)
  t567 = extract<31:0>(v9049)
  t568 = (v9163 >> 0x3)
  t569 = extract<31:0>((v9147 + v9167))
  t570 = ((extract<7:0>(v9099) & 0x7) - (extract<7:0>((v9099 + v9049)) & 0x7))
  t571 = (((extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))) & 0x7) - (extract<7:0>((v9099 + v9049)) & 0x7))
  t572 = extract<31:0>(v9211)
  t573 = extract<31:0>(v9230)
  t574 = (v9269 >> 0x6)
  t575 = (extract<31:0>(v9144) >> 0x6)
  t576 = ((extract<7:0>(v9146) & 0x7) - ((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) & 0x7))
  t577 = ((extract<7:0>(v9166) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) & 0x7)
  t578 = (((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) & 0x7))
  t579 = (-(((extract<7:0>(v9146) & extract<7:0>(v9166)) + (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0))) & 0x7)
  t580 = (((((((extract<7:0>((v9147 + v9167)) + (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v9146) & extract<7:0>(v9166))) - (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v9099 + v9049)) - (extract<7:0>(v9099) & extract<7:0>(v9049))) & 0x7)) & 0x3f) | ((((extract<7:0>(v9280) + extract<7:0>(v9272)) + ((((v9320 == 1) ? 0x1 : 0x0) & (((~(v9186) & ~(v9190)) == 1) ? 0x1 : 0x0)) | (((~(v9299) & ~(v9303)) == 1) ? 0x1 : 0x0))) - (((((v9375 == 1) ? 0x1 : 0x0) & (((~(v9203) & ~(v9207)) == 1) ? 0x1 : 0x0)) | (((~(v9340) & ~(v9344)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9280) & extract<7:0>(v9272)))) << 0x6))
  t581 = zext<?>(v9455)
  t582 = extract<63:56>(v9540)
  t583 = extract<55:48>(v9540)
  t584 = extract<47:40>(v9540)
  t585 = extract<39:32>(v9540)
  t586 = extract<31:24>(v9540)
  t587 = extract<23:16>(v9540)
  t588 = extract<15:8>(v9540)
  t589 = extract<63:56>(v9561)
  t590 = extract<55:48>(v9561)
  t591 = extract<47:40>(v9561)
  t592 = extract<39:32>(v9561)
  t593 = extract<31:24>(v9561)
  t594 = extract<23:16>(v9561)
  t595 = extract<15:8>(v9561)
  t596 = extract<63:56>(v10120)
  t597 = extract<55:48>(v10120)
  t598 = extract<47:40>(v10120)
  t599 = extract<39:32>(v10120)
  t600 = extract<31:24>(v10120)
  t601 = extract<23:16>(v10120)
  t602 = extract<15:8>(v10120)
  t603 = extract<63:56>(v10544)
  t604 = extract<55:48>(v10544)
  t605 = extract<47:40>(v10544)
  t606 = extract<39:32>(v10544)
  t607 = extract<31:24>(v10544)
  t608 = extract<23:16>(v10544)
  t609 = extract<15:8>(v10544)
  t610 = extract<63:56>(v10937)
  t611 = extract<55:48>(v10937)
  t612 = extract<47:40>(v10937)
  t613 = extract<39:32>(v10937)
  t614 = extract<31:24>(v10937)
  t615 = extract<23:16>(v10937)
  t616 = extract<15:8>(v10937)
  t617 = extract<63:56>(v9502)
  t618 = extract<55:48>(v9502)
  t619 = extract<47:40>(v9502)
  t620 = extract<39:32>(v9502)
  t621 = extract<31:24>(v9502)
  t622 = extract<23:16>(v9502)
  t623 = extract<15:8>(v9502)
  t624 = extract<63:56>(v10961)
  t625 = extract<55:48>(v10961)
  t626 = extract<47:40>(v10961)
  t627 = extract<39:32>(v10961)
  t628 = extract<31:24>(v10961)
  t629 = extract<23:16>(v10961)
  t630 = extract<15:8>(v10961)
  t631 = extract<63:56>(v10349)
  t632 = extract<55:48>(v10349)
  t633 = extract<47:40>(v10349)
  t634 = extract<39:32>(v10349)
  t635 = extract<31:24>(v10349)
  t636 = extract<23:16>(v10349)
  t637 = extract<15:8>(v10349)
  t638 = extract<63:56>(v10715)
  t639 = extract<55:48>(v10715)
  t640 = extract<47:40>(v10715)
  t641 = extract<39:32>(v10715)
  t642 = extract<31:24>(v10715)
  t643 = extract<23:16>(v10715)
  t644 = extract<15:8>(v10715)
  t645 = extract<63:56>(v10890)
  t646 = extract<55:48>(v10890)
  t647 = extract<47:40>(v10890)
  t648 = extract<39:32>(v10890)
  t649 = extract<31:24>(v10890)
  t650 = extract<23:16>(v10890)
  t651 = extract<15:8>(v10890)
  t652 = extract<63:56>(v11058)
  t653 = extract<55:48>(v11058)
  t654 = extract<47:40>(v11058)
  t655 = extract<39:32>(v11058)
  t656 = extract<31:24>(v11058)
  t657 = extract<23:16>(v11058)
  t658 = extract<15:8>(v11058)
  t659 = ((((v8369 == 1) ? 0x1 : 0x0) & ((v8267 == 1) ? 0x1 : 0x0)) & 0x1)
  t660 = zext<?>(v11176)
  t661 = (v11180 & v11177)
  t662 = (v11183 | 0x1)
  t663 = extract<63:56>(v11521)
  t664 = extract<55:48>(v11521)
  t665 = extract<47:40>(v11521)
  t666 = extract<39:32>(v11521)
  t667 = extract<31:24>(v11521)
  t668 = extract<23:16>(v11521)
  t669 = extract<15:8>(v11521)
  t670 = extract<63:56>(v11603)
  t671 = extract<55:48>(v11603)
  t672 = extract<47:40>(v11603)
  t673 = extract<39:32>(v11603)
  t674 = extract<31:24>(v11603)
  t675 = extract<23:16>(v11603)
  t676 = extract<15:8>(v11603)
  t677 = extract<63:56>(v11822)
  t678 = extract<55:48>(v11822)
  t679 = extract<47:40>(v11822)
  t680 = extract<39:32>(v11822)
  t681 = extract<31:24>(v11822)
  t682 = extract<23:16>(v11822)
  t683 = extract<15:8>(v11822)
  t684 = extract<63:56>(v11826)
  t685 = extract<55:48>(v11826)
  t686 = extract<47:40>(v11826)
  t687 = extract<39:32>(v11826)
  t688 = extract<31:24>(v11826)
  t689 = extract<23:16>(v11826)
  t690 = extract<15:8>(v11826)
  t691 = extract<63:56>(v11842)
  t692 = extract<55:48>(v11842)
  t693 = extract<47:40>(v11842)
  t694 = extract<39:32>(v11842)
  t695 = extract<31:24>(v11842)
  t696 = extract<23:16>(v11842)
  t697 = extract<15:8>(v11842)
  t698 = extract<63:56>(v11800)
  t699 = extract<55:48>(v11800)
  t700 = extract<47:40>(v11800)
  t701 = extract<39:32>(v11800)
  t702 = extract<31:24>(v11800)
  t703 = extract<23:16>(v11800)
  t704 = extract<15:8>(v11800)
  t705 = extract<63:56>(v11834)
  t706 = extract<55:48>(v11834)
  t707 = extract<47:40>(v11834)
  t708 = extract<39:32>(v11834)
  t709 = extract<31:24>(v11834)
  t710 = extract<23:16>(v11834)
  t711 = extract<15:8>(v11834)
  t712 = extract<7:0>(v12079)
  t713 = (0x2 * extract<7:0>(v12079))
  t714 = (0x3 * extract<7:0>(v12079))
  t715 = (0x4 * extract<7:0>(v12079))
  t716 = (0x5 * extract<7:0>(v12079))
  t717 = (0x6 * extract<7:0>(v12079))
  t718 = (0x7 * extract<7:0>(v12079))
  t719 = (0x8 * extract<7:0>(v12079))
  t720 = (0x9 * extract<7:0>(v12079))
  t721 = (0xa * extract<7:0>(v12079))
  t722 = (0xb * extract<7:0>(v12079))
  t723 = (0xc * extract<7:0>(v12079))
  t724 = (0xd * extract<7:0>(v12079))
  t725 = (0xe * extract<7:0>(v12079))
  t726 = (0xf * extract<7:0>(v12079))
  t727 = (0x10 * extract<7:0>(v12079))
  t728 = (0x11 * extract<7:0>(v12079))
  t729 = (0x12 * extract<7:0>(v12079))
  t730 = (0x13 * extract<7:0>(v12079))
  t731 = (0x14 * extract<7:0>(v12079))
  t732 = (0x15 * extract<7:0>(v12079))
  t733 = (0x16 * extract<7:0>(v12079))
  t734 = (0x17 * extract<7:0>(v12079))
  t735 = (0x18 * extract<7:0>(v12079))
  t736 = (0x19 * extract<7:0>(v12079))
  t737 = (0x1a * extract<7:0>(v12079))
  t738 = (0x1b * extract<7:0>(v12079))
  t739 = (0x1c * extract<7:0>(v12079))
  t740 = (0x1d * extract<7:0>(v12079))
  t741 = (0x1e * extract<7:0>(v12079))
  t742 = (0x1f * extract<7:0>(v12079))
  t743 = (0x20 * extract<7:0>(v12079))
  t744 = (0x21 * extract<7:0>(v12079))
  t745 = (0x22 * extract<7:0>(v12079))
  t746 = (0x23 * extract<7:0>(v12079))
  t747 = (0x24 * extract<7:0>(v12079))
  t748 = (0x25 * extract<7:0>(v12079))
  t749 = (0x26 * extract<7:0>(v12079))
  t750 = (0x27 * extract<7:0>(v12079))
  t751 = (0x28 * extract<7:0>(v12079))
  t752 = (0x29 * extract<7:0>(v12079))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811344c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18105024f: mov rbp, rsp
    rbp = v2770;

    // 0x181050259: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181050264: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181050270: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18105027e: mov eax, edi
    rax = t1;

    // 0x181050280: and eax, r8d
    rax = t2;

    // 0x181050283: lea edx, [rdi + 0x20]
    rdx = t3;

    // 0x181050286: and edx, r8d
    rdx = t4;

    // 0x181050289: mov rsi, rdi
    rsi = v2818;

    // 0x18105028c: shr rsi, 0x1c
    rsi = t5;

    // 0x181050290: mov ecx, esi
    rcx = t6;

    // 0x181050292: and ecx, r8d
    rcx = t7;

    // 0x181050297: mov eax, esi
    rax = t8;

    // 0x181050299: adc eax, 0
    rax = t9;

    // 0x1810502a5: mov ebx, eax
    rbx = t9;

    // 0x1810502a7: and ebx, r8d
    rbx = t10;

    // 0x1810502aa: shl rax, 0x1c
    rax = t11;

    // 0x1810502ae: or rdx, rax
    rdx = t12;

    // 0x1810502b1: mov r8, rdi
    r8 = v2818;

    // 0x1810502b4: shr r8, 0x38
    r8 = t13;

    // 0x1810502ba: mov eax, r8d
    rax = t14;

    // 0x1810502bd: adc al, 0
    rax = t15;

    // 0x1810502bf: movzx eax, al
    rax = t16;

    // 0x1810502c2: shl rax, 0x38
    rax = t17;

    // 0x1810502d0: and rdx, rcx
    rdx = t18;

    // 0x1810502d3: or rdx, rax
    rdx = t19;

    // 0x1810502d6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1810502f7: mov r10, r9
    r10 = v2986;

    // 0x1810502fa: sub r10, rdx
    r10 = t20;

    // 0x1810502fd: imul r10, rcx
    r10 = v2990;

    // 0x181050301: mov r13, rcx
    r13 = v2984;

    // 0x181050304: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18105030d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181050319: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181050325: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181050334: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181050340: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181050357: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181050384: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181050393: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1810503d1: mov rdx, r9
    rdx = v2986;

    // 0x1810503d4: sub rdx, rcx
    rdx = t21;

    // 0x1810503d7: mov r11, rdx
    r11 = v3188;

    // 0x1810503da: sub r11, r10
    r11 = t22;

    // 0x1810503e7: add rbx, r11
    rbx = t23;

    // 0x1810503ea: imul rbx, r13
    rbx = v3208;

    // 0x1810503ee: add r10, rcx
    r10 = t24;

    // 0x1810503f1: add r10, rbx
    r10 = t25;

    // 0x181050402: mov r10, r9
    r10 = v2986;

    // 0x181050405: mov r15, r9
    r15 = v2986;

    // 0x18105040f: sub r10, rdi
    r10 = t26;

    // 0x181050412: imul r10, r13
    r10 = v3260;

    // 0x18105041c: lea r10d, [rdi + 0x10]
    r10 = t27;

    // 0x181050425: and r10d, edi
    r10 = t28;

    // 0x18105042e: setb bl
    rbx = t29;

    // 0x181050431: add esi, ebx
    rsi = t30;

    // 0x181050433: mov r11, rsi
    r11 = v3305;

    // 0x181050436: shl r11, 0x1c
    r11 = t31;

    // 0x18105043a: or r10, r11
    r10 = t32;

    // 0x181050443: sete sil
    rsi = t33;

    // 0x181050447: and bl, sil
    rbx = t34;

    // 0x18105044a: add bl, r8b
    rbx = t35;

    // 0x181050457: and r10, rsi
    r10 = t36;

    // 0x18105045a: movzx esi, bl
    rsi = t37;

    // 0x18105045d: shl rsi, 0x38
    rsi = t38;

    // 0x181050461: or r10, rsi
    r10 = t39;

    // 0x181050464: mov rsi, r9
    rsi = v2986;

    // 0x181050467: sub rsi, r10
    rsi = t40;

    // 0x18105046a: imul rsi, r13
    rsi = v3382;

    // 0x181050481: mov r8, rdx
    r8 = v3188;

    // 0x181050484: sub r8, rsi
    r8 = t41;

    // 0x181050491: add r9, r8
    r9 = t42;

    // 0x181050494: imul r9, r13
    r9 = v3417;

    // 0x181050498: add rsi, rcx
    rsi = t43;

    // 0x18105049b: add rsi, r9
    rsi = t44;

    // 0x1810504bb: mov r8, rdx
    r8 = v3188;

    // 0x1810504be: sub r8, rsi
    r8 = t45;

    // 0x1810504cb: add r9, r8
    r9 = t46;

    // 0x1810504ce: imul r9, r13
    r9 = v3487;

    // 0x1810504d2: add rsi, rcx
    rsi = t47;

    // 0x1810504d5: add rsi, r9
    rsi = t48;

    // 0x1810504f5: mov r8, rdx
    r8 = v3188;

    // 0x1810504f8: sub r8, rsi
    r8 = t49;

    // 0x181050505: add r9, r8
    r9 = t50;

    // 0x181050512: add rdi, rcx
    rdi = t51;

    // 0x181050515: add rdi, rsi
    rdi = t52;

    // 0x18105051f: imul r9, r13
    r9 = v3557;

    // 0x181050535: sub rdx, rsi
    rdx = t53;

    // 0x181050542: add r8, rdx
    r8 = t54;

    // 0x181050545: add rsi, rcx
    rsi = t55;

    // 0x18105054f: imul r8, r13
    r8 = v3636;

    // 0x181050553: add rsi, r8
    rsi = t56;

    // 0x181050571: mov rdx, r15
    rdx = v3247;

    // 0x181050574: mov r10, qword ptr [rbp - 0x18]
    r10 = v3056;

    // 0x18105057b: mov rsi, rdx
    rsi = v3709;

    // 0x18105057e: mov r9, rdx
    r9 = v3709;

    // 0x181050595: imul rdx, r13
    rdx = v3742;

    // 0x1810505f5: add rcx, rsi
    rcx = v3857;

    // 0x181050613: mov rax, r9
    rax = v3719;

    // 0x181050633: mov rcx, r14
    rcx = v2965;

    // 0x18105064c: mov r10, rax
    r10 = v3945;

    // 0x18105065c: mov r14, rdi
    r14 = v3879;

    // 0x18105065f: xor r14, rbx
    r14 = v3974;

    // 0x181050666: mov rax, r14
    rax = v3985;

    // 0x181050677: mov r11, r14
    r11 = v3985;

    // 0x1810506a2: mov r12, rdi
    r12 = v3879;

    // 0x1810506a5: xor r12, r15
    r12 = v4045;

    // 0x1810506ac: mov rax, r12
    rax = v4067;

    // 0x1810506b3: mov r10, r12
    r10 = v4067;

    // 0x1810506c0: xor r11, r14
    r11 = v3985;

    // 0x1810506c7: xor r10, r12
    r10 = v4067;

    // 0x1810506db: mov r14, rdi
    r14 = v3879;

    // 0x1810506de: xor r14, rbx
    r14 = v4129;

    // 0x1810506e5: mov rax, r14
    rax = v4140;

    // 0x1810506ec: mov r15, r14
    r15 = v4140;

    // 0x18105070a: xor r15, r14
    r15 = v4140;

    // 0x18105072e: mov r14, rdi
    r14 = v3879;

    // 0x181050731: xor r14, rbx
    r14 = v4220;

    // 0x181050738: mov rax, r14
    rax = v4231;

    // 0x18105073f: mov r15, r14
    r15 = v4231;

    // 0x18105074c: xor r15, r14
    r15 = v4231;

    // 0x181050763: mov r12, qword ptr [rbp - 0x90]
    r12 = v3002;

    // 0x18105076a: imul r13, r12
    r13 = v3902;

    // 0x181050774: mov rcx, rdi
    rcx = v3879;

    // 0x18105077b: mov r10, rdi
    r10 = v3879;

    // 0x181050785: mov rsi, rdi
    rsi = v3879;

    // 0x1810507f1: mov rcx, rsi
    rcx = v4326;

    // 0x181050805: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2965;

    // 0x18105083b: imul r9, rax
    r9 = v4037;

    // 0x181050851: add rdx, rcx
    rdx = v4661;

    // 0x18105086c: mov rdx, r15
    rdx = v4683;

    // 0x18105086f: xor rdx, r8
    rdx = v4685;

    // 0x181050876: mov rax, rdx
    rax = v4696;

    // 0x181050885: mov rsi, rdx
    rsi = v4696;

    // 0x18105089f: mov r10, r15
    r10 = v4683;

    // 0x1810508a2: xor r10, r9
    r10 = v4753;

    // 0x1810508a9: mov rax, r10
    rax = v4764;

    // 0x1810508b0: mov rdx, r10
    rdx = v4764;

    // 0x1810508d5: mov r11, r15
    r11 = v4683;

    // 0x1810508d8: xor r11, r10
    r11 = v4819;

    // 0x1810508df: mov rax, r11
    rax = v4830;

    // 0x1810508e6: mov r8, r11
    r8 = v4830;

    // 0x1810508f6: shr r8, cl
    r8 = v4851;

    // 0x18105091a: mov r10, r15
    r10 = v4683;

    // 0x18105091d: xor r10, rsi
    r10 = v4894;

    // 0x181050924: mov rax, r10
    rax = v4905;

    // 0x18105092b: mov r11, r10
    r11 = v4905;

    // 0x181050969: mov rsi, rdi
    rsi = v4562;

    // 0x181050980: mov r13, qword ptr [rbp - 0x20]
    r13 = v3945;

    // 0x181050987: mov r11, rdi
    r11 = v5005;

    // 0x181050997: mov rdx, r15
    rdx = v4683;

    // 0x1810509a6: mov rsi, r15
    rsi = v4683;

    // 0x181050a15: mov rdx, r15
    rdx = v4683;

    // 0x181050a3a: mov rcx, r13
    rcx = v5015;

    // 0x181050a3d: imul rcx, rax
    rcx = v5313;

    // 0x181050a45: mov rax, qword ptr [rbp - 0x60]
    rax = v3709;

    // 0x181050a4f: imul rax, r12
    rax = v5340;

    // 0x181050a78: mov rdx, r15
    rdx = v4683;

    // 0x181050a9b: mov rsi, rdx
    rsi = v5444;

    // 0x181050aa5: mov rsi, r15
    rsi = v4683;

    // 0x181050aef: mov rax, qword ptr [rbp - 0x100]
    rax = v4326;

    // 0x181050afc: mov rsi, rax
    rsi = v5564;

    // 0x181050aff: mov rcx, rax
    rcx = v5564;

    // 0x181050b40: mov rax, rcx
    rax = v5577;

    // 0x181050bc6: mov rax, rdx
    rax = v5597;

    // 0x181050c48: mov rax, qword ptr [rbp - 0x50]
    rax = v5755;

    // 0x181050c67: mov rax, qword ptr [rbp - 0x10]
    rax = v5597;

    // 0x181050cf4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6051;

    // 0x181050d09: mov r11, rdx
    r11 = v6485;

    // 0x181050d4e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5615;

    // 0x181050d58: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5675;

    // 0x181050d62: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5637;

    // 0x181050d6c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5606;

    // 0x181050d8f: mov r9, qword ptr [rbp - 0x108]
    r9 = v5735;

    // 0x181050d9d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5755;

    // 0x181050da4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5597;

    // 0x181050e3d: or r13, r8
    r13 = v6967;

    // 0x181050e51: or rdi, r11
    rdi = v6990;

    // 0x181050e68: mov r10, rdi
    r10 = v6997;

    // 0x181050e6b: xor r10, r9
    r10 = v7027;

    // 0x181050e72: mov rax, r10
    rax = v7038;

    // 0x181050e79: mov r8, r10
    r8 = v7038;

    // 0x181050e97: mov r14, rdi
    r14 = v6997;

    // 0x181050e9a: xor r14, r11
    r14 = v7080;

    // 0x181050ea1: mov rax, r14
    rax = v7091;

    // 0x181050ea8: mov rdx, r14
    rdx = v7091;

    // 0x181050eb6: xor r8, r10
    r8 = v7038;

    // 0x181050ebd: xor rdx, r14
    rdx = v7091;

    // 0x181050ed1: mov r14, rdi
    r14 = v6997;

    // 0x181050ed4: xor r14, r11
    r14 = v7153;

    // 0x181050edb: mov rax, r14
    rax = v7164;

    // 0x181050ee2: mov r9, r14
    r9 = v7164;

    // 0x181050efd: xor r9, r14
    r9 = v7164;

    // 0x181050f11: xor rdi, r8
    rdi = v7224;

    // 0x181050f18: mov rax, rdi
    rax = v7233;

    // 0x181050f1f: mov r11, rdi
    r11 = v7233;

    // 0x181050f3d: xor r11, rdi
    r11 = v7233;

    // 0x181050f6d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4628;

    // 0x181050f7e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5005;

    // 0x181050f85: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3056;

    // 0x181050f93: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5315;

    // 0x181050f9a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5348;

    // 0x181050fa4: mov r12, rcx
    r12 = v7411;

    // 0x181050fbf: mov rax, rdi
    rax = v7391;

    // 0x181050fd6: mov r15, qword ptr [rbp - 0x68]
    r15 = v2965;

    // 0x181050fdd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3709;

    // 0x181050ff4: imul rax, qword ptr [rbp - 0x90]
    rax = v7502;

    // 0x181051010: mov r8, qword ptr [rbp - 0x118]
    r8 = v2818;

    // 0x181051017: mov rdx, r8
    rdx = v7543;

    // 0x18105101a: xor rdx, r9
    rdx = t57;

    // 0x18105101d: imul rdx, r9
    rdx = t58;

    // 0x181051021: mov rax, rdx
    rax = v7554;

    // 0x181051024: shr rax, 0x3c
    rax = t59;

    // 0x181051028: mov rsi, rdx
    rsi = v7554;

    // 0x181051035: shr rsi, cl
    rsi = t60;

    // 0x181051038: mov ecx, eax
    rcx = t61;

    // 0x18105103a: shr rsi, cl
    rsi = t62;

    // 0x18105103d: xor rsi, rdx
    rsi = t63;

    // 0x18105104a: mov rdi, r8
    rdi = v7543;

    // 0x18105104d: mov r10, r8
    r10 = v7543;

    // 0x181051050: xor rdi, rdx
    rdi = t64;

    // 0x181051053: imul rdi, rdx
    rdi = t65;

    // 0x181051057: mov rax, rdi
    rax = v7610;

    // 0x18105105a: shr rax, 0x3c
    rax = t66;

    // 0x18105105e: mov r8, rdi
    r8 = v7610;

    // 0x181051064: shr r8, cl
    r8 = t67;

    // 0x181051067: mov ecx, eax
    rcx = t68;

    // 0x181051069: shr r8, cl
    r8 = t69;

    // 0x18105106c: imul rsi, r9
    rsi = t70;

    // 0x18105107a: mov rbx, r10
    rbx = v7601;

    // 0x18105107d: xor rbx, r11
    rbx = t71;

    // 0x181051080: imul rbx, r11
    rbx = t72;

    // 0x181051084: mov rax, rbx
    rax = v7659;

    // 0x181051087: shr rax, 0x3c
    rax = t73;

    // 0x18105108b: mov r9, rbx
    r9 = v7659;

    // 0x181051091: shr r9, cl
    r9 = t74;

    // 0x181051094: mov ecx, eax
    rcx = t75;

    // 0x181051096: shr r9, cl
    r9 = t76;

    // 0x181051099: xor r8, rdi
    r8 = t77;

    // 0x18105109c: imul r8, rdx
    r8 = t78;

    // 0x1810510a0: xor r9, rbx
    r9 = t79;

    // 0x1810510a3: imul r9, r11
    r9 = t80;

    // 0x1810510a7: xor r9, rsi
    r9 = t81;

    // 0x1810510b4: mov rdi, r10
    rdi = v7601;

    // 0x1810510b7: xor rdi, rdx
    rdi = t82;

    // 0x1810510ba: imul rdi, rdx
    rdi = t83;

    // 0x1810510be: mov rax, rdi
    rax = v7733;

    // 0x1810510c1: shr rax, 0x3c
    rax = t84;

    // 0x1810510c5: mov r11, rdi
    r11 = v7733;

    // 0x1810510cb: shr r11, cl
    r11 = t85;

    // 0x1810510ce: mov ecx, eax
    rcx = t86;

    // 0x1810510d0: shr r11, cl
    r11 = t87;

    // 0x1810510dd: xor rax, r9
    rax = t88;

    // 0x1810510e0: xor r11, rdi
    r11 = t89;

    // 0x1810510e3: imul r11, rdx
    r11 = t90;

    // 0x1810510e7: xor r11, rsi
    r11 = t91;

    // 0x1810510f4: xor rcx, r11
    rcx = t92;

    // 0x181051106: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3575;

    // 0x18105110d: mov r13, qword ptr [rbp - 0x128]
    r13 = v2805;

    // 0x181051114: and rdx, r13
    rdx = t93;

    // 0x18105111b: xor r8, rsi
    r8 = t94;

    // 0x18105112f: add rdx, r8
    rdx = t95;

    // 0x181051134: or rcx, rax
    rcx = t96;

    // 0x181051137: sete dil
    rdi = t97;

    // 0x181051145: mov r11, r10
    r11 = v7601;

    // 0x181051148: xor r11, r9
    r11 = t98;

    // 0x18105114b: imul r11, r9
    r11 = t99;

    // 0x18105114f: mov rax, r11
    rax = v7895;

    // 0x181051152: shr rax, 0x3c
    rax = t100;

    // 0x181051156: mov rbx, r11
    rbx = v7895;

    // 0x18105115c: shr rbx, cl
    rbx = t101;

    // 0x18105115f: mov ecx, eax
    rcx = t102;

    // 0x181051161: shr rbx, cl
    rbx = t103;

    // 0x181051164: xor rbx, r11
    rbx = t104;

    // 0x181051167: imul rbx, r9
    rbx = t105;

    // 0x18105116b: xor rbx, rsi
    rbx = t106;

    // 0x18105117d: sete cl
    rcx = t107;

    // 0x181051180: mov r8, rcx
    r8 = v7964;

    // 0x18105118d: mov r14, r13
    r14 = v7820;

    // 0x181051190: xor r14, rbx
    r14 = t108;

    // 0x181051193: imul r14, rbx
    r14 = t109;

    // 0x181051197: mov rsi, r14
    rsi = v7979;

    // 0x18105119a: shr rsi, 0x3c
    rsi = t110;

    // 0x18105119e: mov r10, r15
    r10 = v7481;

    // 0x1810511a8: mov r11, r14
    r11 = v7979;

    // 0x1810511ad: shr r11, cl
    r11 = t111;

    // 0x1810511b0: mov ecx, esi
    rcx = t112;

    // 0x1810511b2: shr r11, cl
    r11 = t113;

    // 0x1810511b5: and r8d, edi
    r8 = t114;

    // 0x1810511c6: mov r12, r13
    r12 = v7820;

    // 0x1810511c9: xor r12, rdi
    r12 = t115;

    // 0x1810511cc: imul r12, rdi
    r12 = t116;

    // 0x1810511d0: mov rsi, r12
    rsi = v8062;

    // 0x1810511d3: shr rsi, 0x3c
    rsi = t117;

    // 0x1810511d7: mov r9, r12
    r9 = v8062;

    // 0x1810511dc: shr r9, cl
    r9 = t118;

    // 0x1810511df: mov ecx, esi
    rcx = t119;

    // 0x1810511e1: shr r9, cl
    r9 = t120;

    // 0x1810511e4: xor r11, r14
    r11 = t121;

    // 0x1810511e7: imul r11, rbx
    r11 = t122;

    // 0x1810511eb: xor r9, r12
    r9 = t123;

    // 0x1810511ee: imul r9, rdi
    r9 = t124;

    // 0x1810511f2: imul rdx, r8
    rdx = t125;

    // 0x1810511f6: mov r8, qword ptr [rbp - 0x90]
    r8 = v3002;

    // 0x18105120d: sub rdi, rdx
    rdi = t126;

    // 0x181051217: imul rdi, rcx
    rdi = v8135;

    // 0x18105121b: xor r11, r9
    r11 = t127;

    // 0x18105122d: sete sil
    rsi = t128;

    // 0x181051231: mov r15d, esi
    r15 = t129;

    // 0x181051241: mov rbx, r13
    rbx = v7820;

    // 0x181051244: xor rbx, r11
    rbx = t130;

    // 0x181051247: imul rbx, r11
    rbx = t131;

    // 0x18105124b: mov rsi, rbx
    rsi = v8207;

    // 0x18105124e: shr rsi, 0x3c
    rsi = t132;

    // 0x181051252: mov r14, rbx
    r14 = v8207;

    // 0x181051257: shr r14, cl
    r14 = t133;

    // 0x18105125a: mov ecx, esi
    rcx = t134;

    // 0x18105125c: shr r14, cl
    r14 = t135;

    // 0x18105125f: xor r14, rbx
    r14 = t136;

    // 0x181051262: imul r14, r11
    r14 = t137;

    // 0x181051266: xor r14, r9
    r14 = t138;

    // 0x181051276: sete r12b
    r12 = t139;

    // 0x18105128b: mov rbx, r13
    rbx = v7820;

    // 0x18105128e: xor rbx, r11
    rbx = t140;

    // 0x181051291: imul rbx, r11
    rbx = t141;

    // 0x181051295: mov rsi, rbx
    rsi = v8286;

    // 0x181051298: shr rsi, 0x3c
    rsi = t142;

    // 0x18105129c: mov r14, rbx
    r14 = v8286;

    // 0x1810512a1: shr r14, cl
    r14 = t143;

    // 0x1810512a4: mov ecx, esi
    rcx = t144;

    // 0x1810512a6: shr r14, cl
    r14 = t145;

    // 0x1810512a9: xor r14, rbx
    r14 = t146;

    // 0x1810512ac: imul r14, r11
    r14 = t147;

    // 0x1810512b0: mov ebx, r15d
    rbx = t129;

    // 0x1810512b3: and bl, r12b
    rbx = t148;

    // 0x1810512b6: and bl, r8b
    rbx = t149;

    // 0x1810512b9: xor r14, r9
    r14 = t150;

    // 0x1810512cb: sete sil
    rsi = t151;

    // 0x1810512cf: mov r14d, esi
    r14 = t152;

    // 0x1810512df: mov r12, r13
    r12 = v7820;

    // 0x1810512e2: xor r12, r11
    r12 = t153;

    // 0x1810512e5: imul r12, r11
    r12 = t154;

    // 0x1810512e9: mov rsi, r12
    rsi = v8394;

    // 0x1810512ec: shr rsi, 0x3c
    rsi = t155;

    // 0x1810512f0: mov r8, r12
    r8 = v8394;

    // 0x1810512f5: shr r8, cl
    r8 = t156;

    // 0x1810512f8: mov ecx, esi
    rcx = t157;

    // 0x1810512fa: shr r8, cl
    r8 = t158;

    // 0x1810512fd: xor r8, r12
    r8 = t159;

    // 0x181051300: imul r8, r11
    r8 = t160;

    // 0x181051304: xor r8, r9
    r8 = t161;

    // 0x18105130e: add rdi, rdx
    rdi = t162;

    // 0x181051311: mov rax, r8
    rax = v8439;

    // 0x181051314: sub rax, rdi
    rax = t163;

    // 0x181051321: add rdx, rax
    rdx = t164;

    // 0x181051324: movzx eax, bl
    rax = t165;

    // 0x181051327: and eax, r14d
    rax = t166;

    // 0x18105132a: mov rbx, rax
    rbx = v8490;

    // 0x18105133b: mov r8, qword ptr [rbp - 0x100]
    r8 = v4326;

    // 0x181051342: mov r11, r8
    r11 = v8512;

    // 0x181051345: xor r11, rsi
    r11 = v8510;

    // 0x18105134c: mov rax, r11
    rax = v8523;

    // 0x181051353: mov r9, r11
    r9 = v8523;

    // 0x181051365: imul rdx, rbx
    rdx = t167;

    // 0x181051369: add rdx, rdi
    rdx = t168;

    // 0x18105136c: xor r9, r11
    r9 = v8523;

    // 0x18105137d: mov r11, r8
    r11 = v8512;

    // 0x181051380: xor r11, rsi
    r11 = v8581;

    // 0x181051387: mov rax, r11
    rax = v8592;

    // 0x18105138e: mov rdi, r11
    rdi = v8592;

    // 0x18105139c: xor rdi, r11
    rdi = v8592;

    // 0x1810513ad: sub rsi, rdx
    rsi = t169;

    // 0x1810513b0: mov rax, qword ptr [rbp - 0x68]
    rax = v2965;

    // 0x1810513b6: mov r13, qword ptr [rbp - 0x98]
    r13 = v3785;

    // 0x1810513d7: setne r14b
    r14 = t170;

    // 0x1810513e9: mov r11, r8
    r11 = v8512;

    // 0x1810513ec: xor r11, r9
    r11 = v8692;

    // 0x1810513f3: mov rax, r11
    rax = v8703;

    // 0x1810513fa: mov r12, r11
    r12 = v8703;

    // 0x181051408: xor r12, r11
    r12 = v8703;

    // 0x181051426: setne r15b
    r15 = t171;

    // 0x181051438: xor r8, r9
    r8 = v8780;

    // 0x18105143f: mov rax, r8
    rax = v8789;

    // 0x181051446: mov r12, r8
    r12 = v8789;

    // 0x181051454: xor r12, r8
    r12 = v8789;

    // 0x18105145e: mov eax, r15d
    rax = t172;

    // 0x181051461: or al, r14b
    rax = t173;

    // 0x18105147e: or al, cl
    rax = t173;

    // 0x181051480: and al, r13b
    rax = t174;

    // 0x181051497: mov rax, r8
    rax = v8901;

    // 0x18105149a: mov r9, r8
    r9 = v8901;

    // 0x1810514a1: or rax, rcx
    rax = v8908;

    // 0x1810514a4: mov r10, rcx
    r10 = v8908;

    // 0x1810514bd: sub rcx, rdx
    rcx = t175;

    // 0x1810514c0: sub rcx, rsi
    rcx = v8962;

    // 0x1810514c3: add rdx, qword ptr [rbp - 0x148]
    rdx = t176;

    // 0x1810514ca: add rdx, rsi
    rdx = v8978;

    // 0x1810514d7: add rsi, rdx
    rsi = t177;

    // 0x1810514da: mov rax, qword ptr [rbp - 0xf8]
    rax = v4628;

    // 0x1810514ef: add rsi, rcx
    rsi = v8996;

    // 0x1810514f9: mov r8, qword ptr [rbp - 0x128]
    r8 = v2805;

    // 0x181051500: mov rax, r8
    rax = v9049;

    // 0x181051503: sub rax, qword ptr [rbp - 0x50]
    rax = t178;

    // 0x181051507: mov r11, qword ptr [rbp - 0x58]
    r11 = v8490;

    // 0x18105150b: or r11, qword ptr [rbp - 0x18]
    r11 = t179;

    // 0x181051516: or r11, r10
    r11 = v9063;

    // 0x181051519: or r11, r9
    r11 = v9081;

    // 0x18105151c: imul r11, rax
    r11 = t180;

    // 0x181051520: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2818;

    // 0x181051527: mov eax, ecx
    rax = t181;

    // 0x181051529: and al, r8b
    rax = t182;

    // 0x18105152c: lea r10d, [rcx + r8]
    r10 = t183;

    // 0x181051530: mov ebx, r10d
    rbx = t183;

    // 0x181051533: sub r10b, al
    r10 = t184;

    // 0x181051536: mov eax, ecx
    rax = t185;

    // 0x181051538: and al, 7
    rax = t186;

    // 0x18105153a: and bl, 7
    rbx = t187;

    // 0x18105153d: mov edx, ecx
    rdx = t188;

    // 0x18105153f: mov r14, rcx
    r14 = v9099;

    // 0x181051542: shr edx, 3
    rdx = t189;

    // 0x181051545: mov r9d, edx
    r9 = t189;

    // 0x181051548: and r9b, 7
    r9 = t190;

    // 0x18105154c: mov esi, r8d
    rsi = t191;

    // 0x18105154f: shr esi, 3
    rsi = t192;

    // 0x181051552: lea ecx, [rdx + rsi]
    rcx = t193;

    // 0x181051555: and dl, sil
    rdx = t194;

    // 0x18105155a: seta r12b
    r12 = t195;

    // 0x18105155e: and r10b, 7
    r10 = t196;

    // 0x181051565: seta dil
    rdi = t197;

    // 0x181051569: add cl, r12b
    rcx = t198;

    // 0x18105156c: mov r13d, ecx
    r13 = t199;

    // 0x18105156f: sub cl, dl
    rcx = t200;

    // 0x181051571: sub cl, dil
    rcx = t201;

    // 0x181051574: mov eax, ecx
    rax = t202;

    // 0x181051576: shl cl, 3
    rcx = t203;

    // 0x181051579: or cl, r10b
    rcx = t204;

    // 0x18105157c: and r13b, 7
    r13 = t205;

    // 0x181051580: and al, 7
    rax = t206;

    // 0x181051582: mov r10d, r8d
    r10 = t207;

    // 0x181051585: shr r10d, 6
    r10 = t208;

    // 0x181051589: shr r14d, 6
    r14 = t209;

    // 0x18105158d: mov ebx, r14d
    rbx = t209;

    // 0x181051590: and bl, r10b
    rbx = t210;

    // 0x181051596: seta r9b
    r9 = t211;

    // 0x18105159a: add sil, r12b
    rsi = t212;

    // 0x1810515a1: sete sil
    rsi = t213;

    // 0x1810515a5: and sil, r12b
    rsi = t214;

    // 0x1810515a8: or sil, r9b
    rsi = t215;

    // 0x1810515ae: seta al
    rax = t216;

    // 0x1810515b1: mov r9, qword ptr [rbp - 0x20]
    r9 = v7460;

    // 0x1810515b5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7803;

    // 0x1810515c0: add dl, dil
    rdx = t217;

    // 0x1810515c3: neg dl
    rdx = t218;

    // 0x1810515c8: sete dl
    rdx = t219;

    // 0x1810515cb: add r14b, r10b
    r14 = t220;

    // 0x1810515ce: and dl, dil
    rdx = t221;

    // 0x1810515d1: or dl, al
    rdx = t222;

    // 0x1810515d3: add dl, bl
    rdx = t223;

    // 0x1810515d5: add r14b, sil
    r14 = t224;

    // 0x1810515d8: sub r14b, dl
    r14 = t225;

    // 0x1810515db: shl r14b, 6
    r14 = t226;

    // 0x1810515df: and cl, 0x3f
    rcx = t227;

    // 0x1810515e2: or cl, r14b
    rcx = t228;

    // 0x1810515e5: mov rdx, r8
    rdx = v9049;

    // 0x1810515e8: and rdx, 0xffffffffffffff00
    rdx = t229;

    // 0x1810515ef: movzx eax, cl
    rax = t230;

    // 0x1810515f2: or rax, rdx
    rax = t231;

    // 0x1810515ff: imul r15, rax
    r15 = t232;

    // 0x181051603: mov rax, qword ptr [rbp - 0x50]
    rax = v7822;

    // 0x181051607: sub r15, rax
    r15 = t233;

    // 0x18105160a: sub r15, r11
    r15 = t234;

    // 0x18105160d: add rax, r11
    rax = t235;

    // 0x181051615: add r15, rax
    r15 = v9490;

    // 0x181051618: mov r10, qword ptr [rbp - 0x68]
    r10 = v2965;

    // 0x181051625: mov r9, qword ptr [rbp - 0x130]
    r9 = v3575;

    // 0x18105162c: shr r9, cl
    r9 = t236;

    // 0x18105162f: mov rax, qword ptr [rbp - 0x70]
    rax = v3004;

    // 0x181051633: sub rax, r9
    rax = t237;

    // 0x18105163a: mov r14, qword ptr [rbp - 0x88]
    r14 = v9063;

    // 0x181051641: or r14, qword ptr [rbp - 0x60]
    r14 = t238;

    // 0x181051649: imul r14, rax
    r14 = t239;

    // 0x18105164d: add r9, r14
    r9 = t240;

    // 0x18105168a: mov r11, rdi
    r11 = v9682;

    // 0x181051691: or rcx, r11
    rcx = v9692;

    // 0x1810516a1: sete r8b
    r8 = t241;

    // 0x1810516d7: sub rcx, r9
    rcx = t242;

    // 0x1810516da: add rcx, rsi
    rcx = v9808;

    // 0x1810516e2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4683;

    // 0x181051716: mov rdi, rdx
    rdi = v9921;

    // 0x18105171d: or rsi, rdi
    rsi = v9931;

    // 0x181051720: mov rax, qword ptr [rbp - 0x170]
    rax = v5407;

    // 0x181051753: sub rsi, r9
    rsi = t242;

    // 0x181051756: add rsi, rdx
    rsi = v10050;

    // 0x181051759: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9540;

    // 0x18105175d: sub rdx, r14
    rdx = t243;

    // 0x181051760: lea rax, [r9 + rcx]
    rax = v9583;

    // 0x181051764: sub rsi, rcx
    rsi = v10058;

    // 0x181051767: sub rdx, rcx
    rdx = v10068;

    // 0x18105176f: add rax, rsi
    rax = v10076;

    // 0x181051772: sub rdx, rsi
    rdx = v10086;

    // 0x181051775: mov r12, qword ptr [rbp - 0x48]
    r12 = v9013;

    // 0x18105177d: add rdx, rax
    rdx = v10098;

    // 0x18105178e: mov r9, r10
    r9 = v9510;

    // 0x1810517ab: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3030;

    // 0x1810517b2: imul rcx, rdx
    rcx = t244;

    // 0x1810517b6: mov r14, qword ptr [rbp - 0x138]
    r14 = v3084;

    // 0x1810517bd: sub rdx, r14
    rdx = t245;

    // 0x1810517c0: mov r10, qword ptr [rbp - 0x60]
    r10 = v8033;

    // 0x1810517c4: mov rsi, r10
    rsi = v10178;

    // 0x1810517c7: imul rsi, rdx
    rsi = t246;

    // 0x1810517cb: xor rax, r14
    rax = t247;

    // 0x1810517ce: lea rdi, [r14 + rsi]
    rdi = t248;

    // 0x1810517d2: sub rax, rdi
    rax = t249;

    // 0x1810517d5: mov r11, qword ptr [rbp - 0x18]
    r11 = v8143;

    // 0x1810517d9: imul rax, r11
    rax = v10195;

    // 0x1810517dd: add rsi, rax
    rsi = t250;

    // 0x1810517e0: sub rdx, rsi
    rdx = t251;

    // 0x1810517fd: mov rbx, rsi
    rbx = v10236;

    // 0x181051800: xor rbx, r14
    rbx = t252;

    // 0x181051803: mov r8, rbx
    r8 = v10246;

    // 0x181051806: sub r8, rdi
    r8 = t253;

    // 0x181051809: sub r8, rax
    r8 = t254;

    // 0x18105180c: sub rcx, rdi
    rcx = t255;

    // 0x18105180f: sub rcx, rax
    rcx = t256;

    // 0x181051812: add rax, rdi
    rax = t257;

    // 0x181051815: mov r14, qword ptr [rbp - 0x58]
    r14 = v8490;

    // 0x181051819: imul rdx, r14
    rdx = t258;

    // 0x18105181d: sub r8, rdx
    r8 = t259;

    // 0x181051820: sub rcx, rdx
    rcx = t260;

    // 0x181051823: add rax, rdx
    rax = t261;

    // 0x18105182b: sub rcx, r8
    rcx = v10309;

    // 0x18105182e: add rax, r8
    rax = v10317;

    // 0x181051835: add rax, rcx
    rax = v10337;

    // 0x181051852: mov r9, qword ptr [rbp - 0x190]
    r9 = v3043;

    // 0x181051859: mov rcx, r9
    rcx = v10376;

    // 0x18105185c: mov r12, qword ptr [rbp - 0x100]
    r12 = v4326;

    // 0x181051863: sub rcx, r12
    rcx = v10378;

    // 0x181051866: imul r10, rcx
    r10 = t262;

    // 0x18105186a: add r12, r10
    r12 = v10390;

    // 0x18105186d: mov r8, qword ptr [rbp - 0x140]
    r8 = v3017;

    // 0x181051874: sub r8, r12
    r8 = t263;

    // 0x181051877: add rdx, r8
    rdx = t264;

    // 0x18105187a: imul rdx, r11
    rdx = v10412;

    // 0x18105187e: add r12, rdx
    r12 = t265;

    // 0x181051881: add rdx, r10
    rdx = t266;

    // 0x181051884: sub rcx, rdx
    rcx = t267;

    // 0x181051887: imul rcx, r14
    rcx = t268;

    // 0x18105188b: add rcx, r12
    rcx = t269;

    // 0x18105188e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6715;

    // 0x181051895: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6763;

    // 0x1810518b0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6854;

    // 0x1810518c0: or r12, rdi
    r12 = v10476;

    // 0x1810518da: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7522;

    // 0x1810518e1: mov r10, qword ptr [rbp - 0x50]
    r10 = v7822;

    // 0x1810518fd: sub r12, rcx
    r12 = t270;

    // 0x181051900: add r12, rdx
    r12 = v10575;

    // 0x181051903: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6914;

    // 0x18105190e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6820;

    // 0x181051915: or rdx, rdi
    rdx = v10600;

    // 0x18105192d: sub rdi, rcx
    rdi = t271;

    // 0x181051930: add rdi, rdx
    rdi = v10627;

    // 0x18105193d: imul rdx, r9
    rdx = t272;

    // 0x181051941: mov r14, qword ptr [rbp - 0x78]
    r14 = v8908;

    // 0x181051949: sub rdx, rcx
    rdx = t273;

    // 0x18105194c: add rcx, r12
    rcx = v10452;

    // 0x18105194f: sub rdi, r12
    rdi = v10635;

    // 0x181051952: sub rdx, r12
    rdx = v10655;

    // 0x181051955: mov r11, qword ptr [rbp - 0x80]
    r11 = v8901;

    // 0x18105195d: add rcx, rdi
    rcx = v10663;

    // 0x181051960: sub rdx, rdi
    rdx = v10679;

    // 0x181051963: mov r10, qword ptr [rbp - 0x48]
    r10 = v9013;

    // 0x18105196b: add rdx, rcx
    rdx = v10693;

    // 0x18105196e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7431;

    // 0x181051975: sub r9, r13
    r9 = v10723;

    // 0x181051978: imul r9, qword ptr [rbp - 0x178]
    r9 = v10725;

    // 0x181051980: add r9, r13
    r9 = v10733;

    // 0x181051983: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2965;

    // 0x181051990: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3069;

    // 0x181051997: sub rdi, r9
    rdi = t274;

    // 0x18105199a: mov r8, qword ptr [rbp - 0x20]
    r8 = v9561;

    // 0x18105199e: imul r8, rdi
    r8 = t275;

    // 0x1810519a5: sub r13, r8
    r13 = t276;

    // 0x1810519a8: mov r12, r8
    r12 = v10781;

    // 0x1810519ab: mov r8, qword ptr [rbp - 0x120]
    r8 = v4683;

    // 0x1810519bc: sub r8, r12
    r8 = t277;

    // 0x1810519bf: sub r8, r13
    r8 = v10824;

    // 0x1810519c6: add r13, r12
    r13 = v10801;

    // 0x1810519c9: sub rdi, r13
    rdi = t278;

    // 0x1810519cc: add r13, r9
    r13 = t279;

    // 0x1810519cf: sub rdi, r8
    rdi = v10852;

    // 0x1810519d2: add r13, r8
    r13 = v10860;

    // 0x1810519d5: mov r8, r10
    r8 = v10709;

    // 0x1810519dc: add r13, rdi
    r13 = v10876;

    // 0x1810519df: mov r9, qword ptr [rbp - 0x158]
    r9 = v8852;

    // 0x1810519ed: mov r10, qword ptr [rbp - 0x138]
    r10 = v3084;

    // 0x1810519f4: sub r10, rbx
    r10 = t280;

    // 0x181051a08: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x181051a0f: mov r14, qword ptr [rbp - 0x150]
    r14 = v9030;

    // 0x181051a1f: mov r9, qword ptr [rbp - 0x70]
    r9 = v10120;

    // 0x181051a3d: sete al
    rax = t281;

    // 0x181051a40: or al, cl
    rax = t282;

    // 0x181051a59: or rax, r8
    rax = v11038;

    // 0x181051a5c: mov r15, r8
    r15 = v10884;

    // 0x181051a5f: imul rax, r10
    rax = v10909;

    // 0x181051a63: add rax, rbx
    rax = t283;

    // 0x181051a78: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3110;

    // 0x181051a7f: sub rdx, r8
    rdx = v11081;

    // 0x181051a87: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3097;

    // 0x181051a8e: sbb rdi, r9
    rdi = v11093;

    // 0x181051a9a: mov rax, qword ptr [rbp - 0x98]
    rax = v3785;

    // 0x181051aa1: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4628;

    // 0x181051aaf: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3002;

    // 0x181051abb: mov r11, qword ptr [rbp - 0x68]
    r11 = v2965;

    // 0x181051ac2: mov eax, dword ptr [rbp - 0x2c]
    rax = t284;

    // 0x181051ac5: and al, byte ptr [rbp - 0xa0]
    rax = t285;

    // 0x181051acb: and al, cl
    rax = t286;

    // 0x181051acd: movzx eax, al
    rax = t287;

    // 0x181051ad0: mov ecx, dword ptr [rbp - 0x30]
    rcx = t288;

    // 0x181051ad3: and ecx, eax
    rcx = t289;

    // 0x181051ad5: or ecx, r11d
    rcx = t290;

    // 0x181051ad8: or r10d, ecx
    r10 = t290;

    // 0x181051ae1: or ecx, r10d
    rcx = t290;

    // 0x181051ae4: mov rax, rcx
    rax = v11215;

    // 0x181051aee: add rdx, rdi
    rdx = v11229;

    // 0x181051af1: add rax, r8
    rax = v11079;

    // 0x181051b07: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3123;

    // 0x181051b0e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3164;

    // 0x181051b15: sub rdx, rax
    rdx = v11279;

    // 0x181051b18: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9063;

    // 0x181051b23: sub rsi, rax
    rsi = v10236;

    // 0x181051b26: add rax, rdi
    rax = v11293;

    // 0x181051b29: sub rsi, rdi
    rsi = v11297;

    // 0x181051b2c: sub rdx, rdi
    rdx = v11283;

    // 0x181051b2f: mov r10, qword ptr [rbp - 0x10]
    r10 = v8925;

    // 0x181051b37: add rax, rsi
    rax = v11331;

    // 0x181051b3a: sub rdx, rsi
    rdx = v11321;

    // 0x181051b41: add rdx, rax
    rdx = v11335;

    // 0x181051b44: mov r8, rdx
    r8 = v11355;

    // 0x181051b51: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3151;

    // 0x181051b58: sub rdx, rsi
    rdx = v11369;

    // 0x181051b60: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3138;

    // 0x181051b67: sbb rax, rdi
    rax = v11381;

    // 0x181051b6e: mov r9, rax
    r9 = v11391;

    // 0x181051b71: mov rax, rcx
    rax = v11215;

    // 0x181051b77: add rdx, r9
    rdx = v11395;

    // 0x181051b7a: add rax, rsi
    rax = v11367;

    // 0x181051b98: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2792;

    // 0x181051b9f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7840;

    // 0x181051ba6: add rcx, rsi
    rcx = t291;

    // 0x181051bb3: sub rax, rcx
    rax = t292;

    // 0x181051bb6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8490;

    // 0x181051bba: imul rax, rdi
    rax = t293;

    // 0x181051bbe: add rax, rcx
    rax = t294;

    // 0x181051bcb: sub rcx, rax
    rcx = t295;

    // 0x181051bd8: add rdx, rax
    rdx = t296;

    // 0x181051bdf: add rdx, rcx
    rdx = v11509;

    // 0x181051c02: add rcx, rax
    rcx = v11546;

    // 0x181051c17: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8439;

    // 0x181051c1e: sub rax, rcx
    rax = t297;

    // 0x181051c21: add rcx, rsi
    rcx = t298;

    // 0x181051c24: mov rdx, rcx
    rdx = v11579;

    // 0x181051c31: add rcx, rdx
    rcx = t299;

    // 0x181051c38: add rcx, rax
    rcx = v11591;

    // 0x181051c4d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8033;

    // 0x181051c51: imul rax, rcx
    rax = t300;

    // 0x181051c5f: imul rdx, rcx
    rdx = t301;

    // 0x181051c6d: add rcx, rdx
    rcx = t302;

    // 0x181051c70: imul rcx, qword ptr [rbp - 0x18]
    rcx = v11638;

    // 0x181051c75: sub rdx, rcx
    rdx = t303;

    // 0x181051c82: add rsi, rdx
    rsi = t304;

    // 0x181051c85: imul rsi, rdi
    rsi = t305;

    // 0x181051c89: sub rdx, rsi
    rdx = t306;

    // 0x181051c96: add rdi, rdx
    rdi = t307;

    // 0x181051c9d: sub rdx, rdi
    rdx = v11672;

    // 0x181051caa: add r8, rdx
    r8 = t308;

    // 0x181051cb1: add rax, qword ptr [rbp - 0x140]
    rax = t309;

    // 0x181051cb8: add rax, rcx
    rax = t310;

    // 0x181051cbb: add rax, rsi
    rax = t311;

    // 0x181051cbe: add rax, rdi
    rax = v11732;

    // 0x181051cc1: add rax, r8
    rax = v11740;

    // 0x181051cc4: add rax, r14
    rax = t312;

    // 0x181051cd1: add rcx, rax
    rcx = t313;

    // 0x181051cdb: pop rbp
    rbp = v2057;

    // 0x1803fbb2e: mov rsp, r12
    rsp = v10935;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9502;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10961;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10349;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10715;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10890;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11058;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11363;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v11814;

    // 0x180198803: mov r8, rcx
    r8 = v11814;

    // 0x180198806: imul r8, rax
    r8 = t314;

    // 0x18019880a: mov r14, r8
    r14 = v11952;

    // 0x18019880d: shr r14, 0x20
    r14 = t315;

    // 0x180198811: mov rcx, r8
    rcx = v11952;

    // 0x180198814: shr rcx, 0x3c
    rcx = t316;

    // 0x180198818: shr r14, cl
    r14 = t317;

    // 0x18019881b: mov rsi, rdx
    rsi = v11816;

    // 0x18019881e: xor r14, r8
    r14 = t318;

    // 0x180198821: imul r14, rax
    r14 = t319;

    // 0x180198825: xor r14, rdi
    r14 = t320;

    // 0x180198832: imul rax, r14
    rax = t321;

    // 0x18019883d: neg rax
    rax = t322;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t323;

    // 0x180198859: neg rax
    rax = t324;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t325;

    // 0x180198875: neg rax
    rax = t326;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t327;

    // 0x180198894: xor r8, rdi
    r8 = t328;

    // 0x180198897: xor r8, rax
    r8 = t329;

    // 0x1801988a4: imul rax, r14
    rax = t330;

    // 0x1801988af: sub r9, rax
    r9 = t331;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t332;
    *(uint8_t*)0x7fff001fee4e = t333;
    *(uint8_t*)0x7fff001fee4d = t334;
    *(uint8_t*)0x7fff001fee4c = t335;
    *(uint8_t*)0x7fff001fee4b = t336;
    *(uint8_t*)0x7fff001fee4a = t337;
    *(uint8_t*)0x7fff001fee49 = t338;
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
    *(uint8_t*)0x7fff001fee7f = t339;
    *(uint8_t*)0x7fff001fee7e = t340;
    *(uint8_t*)0x7fff001fee7d = t341;
    *(uint8_t*)0x7fff001fee7c = t342;
    *(uint8_t*)0x7fff001fee7b = t343;
    *(uint8_t*)0x7fff001fee7a = t344;
    *(uint8_t*)0x7fff001fee79 = t345;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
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
    *(uint8_t*)0x7fff001feebf = t353;
    *(uint8_t*)0x7fff001feebe = t354;
    *(uint8_t*)0x7fff001feebd = t355;
    *(uint8_t*)0x7fff001feebc = t356;
    *(uint8_t*)0x7fff001feebb = t357;
    *(uint8_t*)0x7fff001feeba = t358;
    *(uint8_t*)0x7fff001feeb9 = t359;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t360;
    *(uint8_t*)0x7fff001feec6 = t361;
    *(uint8_t*)0x7fff001feec5 = t362;
    *(uint8_t*)0x7fff001feec4 = t363;
    *(uint8_t*)0x7fff001feec3 = t364;
    *(uint8_t*)0x7fff001feec2 = t365;
    *(uint8_t*)0x7fff001feec1 = t366;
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
    *(uint8_t*)0x7fff001feee7 = t367;
    *(uint8_t*)0x7fff001feee6 = t368;
    *(uint8_t*)0x7fff001feee5 = t369;
    *(uint8_t*)0x7fff001feee4 = t370;
    *(uint8_t*)0x7fff001feee3 = t371;
    *(uint8_t*)0x7fff001feee2 = t372;
    *(uint8_t*)0x7fff001feee1 = t373;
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
    *(uint8_t*)0x7fff001feeff = t374;
    *(uint8_t*)0x7fff001feefe = t375;
    *(uint8_t*)0x7fff001feefd = t376;
    *(uint8_t*)0x7fff001feefc = t377;
    *(uint8_t*)0x7fff001feefb = t378;
    *(uint8_t*)0x7fff001feefa = t379;
    *(uint8_t*)0x7fff001feef9 = t380;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t381;
    *(uint8_t*)0x7fff001fef0e = t382;
    *(uint8_t*)0x7fff001fef0d = t383;
    *(uint8_t*)0x7fff001fef0c = t384;
    *(uint8_t*)0x7fff001fef0b = t385;
    *(uint8_t*)0x7fff001fef0a = t386;
    *(uint8_t*)0x7fff001fef09 = t387;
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
    *(uint8_t*)0x7fff001fef37 = t388;
    *(uint8_t*)0x7fff001fef36 = t389;
    *(uint8_t*)0x7fff001fef35 = t390;
    *(uint8_t*)0x7fff001fef34 = t391;
    *(uint8_t*)0x7fff001fef33 = t392;
    *(uint8_t*)0x7fff001fef32 = t393;
    *(uint8_t*)0x7fff001fef31 = t394;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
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
    *(uint8_t*)0x7fff001fef7f = t402;
    *(uint8_t*)0x7fff001fef7e = t403;
    *(uint8_t*)0x7fff001fef7d = t404;
    *(uint8_t*)0x7fff001fef7c = t405;
    *(uint8_t*)0x7fff001fef7b = t406;
    *(uint8_t*)0x7fff001fef7a = t407;
    *(uint8_t*)0x7fff001fef79 = t408;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t409;
    *(uint8_t*)0x7fff001fefbe = t410;
    *(uint8_t*)0x7fff001fefbd = t411;
    *(uint8_t*)0x7fff001fefbc = t412;
    *(uint8_t*)0x7fff001fefbb = t413;
    *(uint8_t*)0x7fff001fefba = t414;
    *(uint8_t*)0x7fff001fefb9 = t415;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fa145: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811344da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811344eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18105024e: push rbp
    *(uint8_t*)0x7fff001fee37 = t409;
    *(uint8_t*)0x7fff001fee36 = t410;
    *(uint8_t*)0x7fff001fee35 = t411;
    *(uint8_t*)0x7fff001fee34 = t412;
    *(uint8_t*)0x7fff001fee33 = t413;
    *(uint8_t*)0x7fff001fee32 = t414;
    *(uint8_t*)0x7fff001fee31 = t415;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18105025d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xb1;
    *(uint8_t*)0x7fff001fecee = 0xd6;
    *(uint8_t*)0x7fff001feced = 0x82;
    *(uint8_t*)0x7fff001fecec = 0x60;
    *(uint8_t*)0x7fff001feceb = 0xad;
    *(uint8_t*)0x7fff001fecea = 0x3e;
    *(uint8_t*)0x7fff001fece9 = 0x31;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x181050269: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t416;
    *(uint8_t*)0x7fff001fed0e = t417;
    *(uint8_t*)0x7fff001fed0d = t418;
    *(uint8_t*)0x7fff001fed0c = t419;
    *(uint8_t*)0x7fff001fed0b = t420;
    *(uint8_t*)0x7fff001fed0a = t421;
    *(uint8_t*)0x7fff001fed09 = t422;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x18105027e: mov eax, edi
    *(bytes<0>*)<sym> = t423;

    // 0x181050280: and eax, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x181050283: lea edx, [rdi + 0x20]
    *(bytes<0>*)<sym> = t425;

    // 0x181050286: and edx, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x181050290: mov ecx, esi
    *(bytes<0>*)<sym> = t427;

    // 0x181050292: and ecx, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x181050295: cmp edx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x181050297: mov eax, esi
    *(bytes<0>*)<sym> = t427;

    // 0x181050299: adc eax, 0
    *(bytes<0>*)<sym> = t430;

    // 0x1810502a7: and ebx, r8d
    *(bytes<0>*)<sym> = t431;

    // 0x1810502b8: cmp ebx, ecx
    *(bytes<0>*)<sym> = t432;

    // 0x1810502ba: mov eax, r8d
    *(bytes<0>*)<sym> = t433;

    // 0x1810502bf: movzx eax, al
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x1810502ea: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2df1ff7e1387c3da;

    // 0x181050309: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t436;
    *(uint8_t*)0x7fff001fedc6 = t437;
    *(uint8_t*)0x7fff001fedc5 = t438;
    *(uint8_t*)0x7fff001fedc4 = t439;
    *(uint8_t*)0x7fff001fedc3 = t440;
    *(uint8_t*)0x7fff001fedc2 = t441;
    *(uint8_t*)0x7fff001fedc1 = t442;
    *(uint64_t*)0x7fff001fedc0 = v3004;

    // 0x181050312: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v3017;

    // 0x18105031e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t443;
    *(uint8_t*)0x7fff001fecae = t444;
    *(uint8_t*)0x7fff001fecad = t445;
    *(uint8_t*)0x7fff001fecac = t446;
    *(uint8_t*)0x7fff001fecab = t447;
    *(uint8_t*)0x7fff001fecaa = t448;
    *(uint8_t*)0x7fff001feca9 = t449;
    *(uint64_t*)0x7fff001feca8 = v3030;

    // 0x18105032d: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t450;
    *(uint8_t*)0x7fff001feca6 = t451;
    *(uint8_t*)0x7fff001feca5 = t452;
    *(uint8_t*)0x7fff001feca4 = t453;
    *(uint8_t*)0x7fff001feca3 = t454;
    *(uint8_t*)0x7fff001feca2 = t455;
    *(uint8_t*)0x7fff001feca1 = t456;
    *(uint64_t*)0x7fff001feca0 = v3043;

    // 0x18105033c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3056;

    // 0x181050348: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t457;
    *(uint8_t*)0x7fff001fec9e = t458;
    *(uint8_t*)0x7fff001fec9d = t459;
    *(uint8_t*)0x7fff001fec9c = t460;
    *(uint8_t*)0x7fff001fec9b = t461;
    *(uint8_t*)0x7fff001fec9a = t462;
    *(uint8_t*)0x7fff001fec99 = t463;
    *(uint64_t*)0x7fff001fec98 = v3069;

    // 0x18105035f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t464;
    *(uint8_t*)0x7fff001fecfe = t465;
    *(uint8_t*)0x7fff001fecfd = t466;
    *(uint8_t*)0x7fff001fecfc = t467;
    *(uint8_t*)0x7fff001fecfb = t468;
    *(uint8_t*)0x7fff001fecfa = t469;
    *(uint8_t*)0x7fff001fecf9 = t470;
    *(uint64_t*)0x7fff001fecf8 = v3084;

    // 0x18105036e: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3097;

    // 0x18105037d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3110;

    // 0x18105038c: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3123;

    // 0x1810503a3: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3138;

    // 0x1810503b2: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3151;

    // 0x1810503bd: mov qword ptr [rbp - 0x1b0], r15
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3164;

    // 0x1810503fe: mov dword ptr [r11 + r10], r15d
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x181050408: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t471;
    *(uint8_t*)0x7fff001fed1e = t472;
    *(uint8_t*)0x7fff001fed1d = t473;
    *(uint8_t*)0x7fff001fed1c = t474;
    *(uint8_t*)0x7fff001fed1b = t475;
    *(uint8_t*)0x7fff001fed1a = t476;
    *(uint8_t*)0x7fff001fed19 = t477;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x18105041c: lea r10d, [rdi + 0x10]
    *(bytes<0>*)<sym> = t478;

    // 0x181050425: and r10d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x18105042a: cmp r10d, 0x10
    *(bytes<0>*)<sym> = t480;

    // 0x181050431: add esi, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x18105043d: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t482;

    // 0x18105045a: movzx esi, bl
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x181050518: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t485;
    *(uint8_t*)0x7fff001fed06 = t486;
    *(uint8_t*)0x7fff001fed05 = t487;
    *(uint8_t*)0x7fff001fed04 = t488;
    *(uint8_t*)0x7fff001fed03 = t489;
    *(uint8_t*)0x7fff001fed02 = t490;
    *(uint8_t*)0x7fff001fed01 = t491;
    *(uint64_t*)0x7fff001fed00 = v3575;

    // 0x181050548: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3002;

    // 0x181050560: movups xmmword ptr [rcx + rsi], xmm2
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x181050581: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3709;

    // 0x1810505a3: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xfff29fb9571c9f7f;

    // 0x1810505a6: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1810505b7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xfff29fb9571c9f80;

    // 0x1810505be: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3785;

    // 0x181050636: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0xd9;
    *(uint8_t*)0x7fff001fedcd = 0x79;
    *(uint8_t*)0x7fff001fedcc = 0x9c;
    *(uint8_t*)0x7fff001fedcb = 0x9c;
    *(uint8_t*)0x7fff001fedca = 0x7b;
    *(uint8_t*)0x7fff001fedc9 = 0xb3;
    *(uint64_t*)0x7fff001fedc8 = v2965;

    // 0x181050641: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3932;

    // 0x181050648: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3945;

    // 0x18105069b: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1810507ad: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4326;

    // 0x1810507b7: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1810507ca: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810507de: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050814: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x4e;

    // 0x181050834: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4628;

    // 0x18105096f: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4985;

    // 0x18105098a: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5005;

    // 0x1810509b5: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810509c7: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810509ef: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810509fd: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050a33: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5300;

    // 0x181050a41: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5315;

    // 0x181050a53: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5348;

    // 0x181050a61: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x181050a7b: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4683;

    // 0x181050a86: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5407;

    // 0x181050a8f: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050ab0: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050abc: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050ae2: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5544;

    // 0x181050b22: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5615;

    // 0x181050b33: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v5637;

    // 0x181050b47: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5675;

    // 0x181050b60: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5735;

    // 0x181050b6c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5755;

    // 0x181050b8f: mov dword ptr [rbp - 0xa8], edi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181050b95: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5606;

    // 0x181050ba1: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181050bad: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x181050bc0: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181050bc9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5597;

    // 0x181050be6: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181050c01: mov dword ptr [rbp - 0x24], r14d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x181050c19: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050c20: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6051;

    // 0x181050c33: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050c86: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050c93: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050ca8: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050cf1: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050cfe: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050d04: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050d40: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffe;

    // 0x181050d48: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050d88: cmp dword ptr [rbp - 0x3c], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050dae: cmp esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050dbd: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050dc6: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6763;

    // 0x181050dcd: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6715;

    // 0x181050ddc: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x181050de8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6820;

    // 0x181050dfb: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6854;

    // 0x181050e05: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x181050e17: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x181050e1a: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x2;

    // 0x181050e22: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6914;

    // 0x181050e2c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181050e36: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x181050fb8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xba;
    *(uint8_t*)0x7fff001fed7e = 0x9f;
    *(uint8_t*)0x7fff001fed7d = 0xf3;
    *(uint8_t*)0x7fff001fed7c = 0x8e;
    *(uint8_t*)0x7fff001fed7b = 0x84;
    *(uint8_t*)0x7fff001fed7a = 0x2c;
    *(uint8_t*)0x7fff001fed79 = 0x51;
    *(uint64_t*)0x7fff001fed78 = v7431;

    // 0x181050fc8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7460;

    // 0x181050fff: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x5b;
    *(uint8_t*)0x7fff001fed8e = 0xbb;
    *(uint8_t*)0x7fff001fed8d = 0x24;
    *(uint8_t*)0x7fff001fed8c = 0x51;
    *(uint8_t*)0x7fff001fed8b = 0x1a;
    *(uint8_t*)0x7fff001fed8a = 0xef;
    *(uint8_t*)0x7fff001fed89 = 0x3a;
    *(uint64_t*)0x7fff001fed88 = v7522;

    // 0x181051038: mov ecx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x181051067: mov ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x181051094: mov ecx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1810510ce: mov ecx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x1810510ff: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7803;

    // 0x181051117: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v7822;

    // 0x18105111e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t503;
    *(uint8_t*)0x7fff001fed76 = t504;
    *(uint8_t*)0x7fff001fed75 = t505;
    *(uint8_t*)0x7fff001fed74 = t506;
    *(uint8_t*)0x7fff001fed73 = t507;
    *(uint8_t*)0x7fff001fed72 = t508;
    *(uint8_t*)0x7fff001fed71 = t509;
    *(uint64_t*)0x7fff001fed70 = v7840;

    // 0x18105115f: mov ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x18105117a: cmp rbx, rax
    *(bytes<0>*)<sym> = t511;

    // 0x1810511b0: mov ecx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x1810511b5: and r8d, edi
    *(bytes<0>*)<sym> = t513;

    // 0x1810511b8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t514;
    *(uint8_t*)0x7fff001fedd6 = t515;
    *(uint8_t*)0x7fff001fedd5 = t516;
    *(uint8_t*)0x7fff001fedd4 = t517;
    *(uint8_t*)0x7fff001fedd3 = t518;
    *(uint8_t*)0x7fff001fedd2 = t519;
    *(uint8_t*)0x7fff001fedd1 = t520;
    *(uint64_t*)0x7fff001fedd0 = v8033;

    // 0x1810511df: mov ecx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x181051213: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8143;

    // 0x18105122a: cmp r11, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x181051231: mov r15d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x181051234: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t524;
    *(uint32_t*)0x7fff001fee00 = t523;

    // 0x18105125a: mov ecx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x181051273: cmp r14, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x1810512a4: mov ecx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x1810512c8: cmp r14, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x1810512cf: mov r14d, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1810512d2: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t530;
    *(uint32_t*)0x7fff001fee04 = t529;

    // 0x1810512f8: mov ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x181051307: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t532;
    *(uint8_t*)0x7fff001fed86 = t533;
    *(uint8_t*)0x7fff001fed85 = t534;
    *(uint8_t*)0x7fff001fed84 = t535;
    *(uint8_t*)0x7fff001fed83 = t536;
    *(uint8_t*)0x7fff001fed82 = t537;
    *(uint8_t*)0x7fff001fed81 = t538;
    *(uint64_t*)0x7fff001fed80 = v8439;

    // 0x181051324: movzx eax, bl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x181051327: and eax, r14d
    *(bytes<0>*)<sym> = t541;

    // 0x18105132d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t542;
    *(uint8_t*)0x7fff001fedde = t543;
    *(uint8_t*)0x7fff001feddd = t544;
    *(uint8_t*)0x7fff001feddc = t545;
    *(uint8_t*)0x7fff001feddb = t546;
    *(uint8_t*)0x7fff001fedda = t547;
    *(uint8_t*)0x7fff001fedd9 = t548;
    *(uint64_t*)0x7fff001fedd8 = v8490;

    // 0x1810513d0: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x7b;
    *(uint8_t*)0x7fff001fecce = 0x41;
    *(uint8_t*)0x7fff001feccd = 0x7;
    *(uint8_t*)0x7fff001feccc = 0xd8;
    *(uint8_t*)0x7fff001feccb = 0x93;
    *(uint8_t*)0x7fff001fecca = 0xa9;
    *(uint8_t*)0x7fff001fecc9 = 0xd8;
    *(uint64_t*)0x7fff001fecc8 = v8668;

    // 0x1810513db: mov byte ptr [rbp - 0x24], r14b
    *(uint8_t*)0x7fff001fee0c = 0x1;

    // 0x18105141f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x52;
    *(uint8_t*)0x7fff001fecd6 = 0xa9;
    *(uint8_t*)0x7fff001fecd5 = 0x28;
    *(uint8_t*)0x7fff001fecd4 = 0x47;
    *(uint8_t*)0x7fff001fecd3 = 0x2;
    *(uint8_t*)0x7fff001fecd2 = 0x4f;
    *(uint8_t*)0x7fff001fecd1 = 0xb1;
    *(uint64_t*)0x7fff001fecd0 = v8756;

    // 0x18105142a: mov byte ptr [rbp - 0x28], r15b
    *(uint8_t*)0x7fff001fee08 = 0x1;

    // 0x18105145e: mov eax, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x181051471: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x71;
    *(uint8_t*)0x7fff001fecde = 0xa3;
    *(uint8_t*)0x7fff001fecdd = 0xea;
    *(uint8_t*)0x7fff001fecdc = 0xdb;
    *(uint8_t*)0x7fff001fecdb = 0xe5;
    *(uint8_t*)0x7fff001fecda = 0xa8;
    *(uint8_t*)0x7fff001fecd9 = 0x31;
    *(uint64_t*)0x7fff001fecd8 = v8852;

    // 0x18105147b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x181051487: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x18105149d: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8901;

    // 0x1810514a7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8908;

    // 0x1810514ab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8925;

    // 0x1810514e7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9013;

    // 0x1810514f2: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t550;
    *(uint8_t*)0x7fff001fece6 = t551;
    *(uint8_t*)0x7fff001fece5 = t552;
    *(uint8_t*)0x7fff001fece4 = t553;
    *(uint8_t*)0x7fff001fece3 = t554;
    *(uint8_t*)0x7fff001fece2 = t555;
    *(uint8_t*)0x7fff001fece1 = t556;
    *(uint64_t*)0x7fff001fece0 = v9030;

    // 0x18105150f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t557;
    *(uint8_t*)0x7fff001fedae = t558;
    *(uint8_t*)0x7fff001fedad = t559;
    *(uint8_t*)0x7fff001fedac = t560;
    *(uint8_t*)0x7fff001fedab = t561;
    *(uint8_t*)0x7fff001fedaa = t562;
    *(uint8_t*)0x7fff001feda9 = t563;
    *(uint64_t*)0x7fff001feda8 = v9063;

    // 0x181051527: mov eax, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x18105152c: lea r10d, [rcx + r8]
    *(bytes<0>*)<sym> = t565;

    // 0x181051536: mov eax, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x18105153d: mov edx, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x181051542: shr edx, 3
    *(bytes<0>*)<sym> = t566;

    // 0x18105154c: mov esi, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x18105154f: shr esi, 3
    *(bytes<0>*)<sym> = t568;

    // 0x181051552: lea ecx, [rdx + rsi]
    *(bytes<0>*)<sym> = t569;

    // 0x181051558: cmp al, bl
    *(bytes<0>*)<sym> = t570;

    // 0x181051562: cmp r10b, bl
    *(bytes<0>*)<sym> = t571;

    // 0x18105156c: mov r13d, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x181051574: mov eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x181051582: mov r10d, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x181051585: shr r10d, 6
    *(bytes<0>*)<sym> = t574;

    // 0x181051589: shr r14d, 6
    *(bytes<0>*)<sym> = t575;

    // 0x181051593: cmp r9b, r13b
    *(bytes<0>*)<sym> = t576;

    // 0x18105159d: test sil, 7
    *(bytes<0>*)<sym> = t577;

    // 0x1810515ab: cmp al, r13b
    *(bytes<0>*)<sym> = t578;

    // 0x1810515c5: test dl, 7
    *(bytes<0>*)<sym> = t579;

    // 0x1810515ef: movzx eax, cl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x181051636: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t582;
    *(uint8_t*)0x7fff001fedc6 = t583;
    *(uint8_t*)0x7fff001fedc5 = t584;
    *(uint8_t*)0x7fff001fedc4 = t585;
    *(uint8_t*)0x7fff001fedc3 = t586;
    *(uint8_t*)0x7fff001fedc2 = t587;
    *(uint8_t*)0x7fff001fedc1 = t588;
    *(uint64_t*)0x7fff001fedc0 = v9540;

    // 0x181051645: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t589;
    *(uint8_t*)0x7fff001fee16 = t590;
    *(uint8_t*)0x7fff001fee15 = t591;
    *(uint8_t*)0x7fff001fee14 = t592;
    *(uint8_t*)0x7fff001fee13 = t593;
    *(uint8_t*)0x7fff001fee12 = t594;
    *(uint8_t*)0x7fff001fee11 = t595;
    *(uint64_t*)0x7fff001fee10 = v9561;

    // 0x181051679: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181051681: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810516ab: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810516ff: cmp dword ptr [rbp - 0x110], edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18105170b: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18105172e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181051744: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181051780: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t596;
    *(uint8_t*)0x7fff001fedc6 = t597;
    *(uint8_t*)0x7fff001fedc5 = t598;
    *(uint8_t*)0x7fff001fedc4 = t599;
    *(uint8_t*)0x7fff001fedc3 = t600;
    *(uint8_t*)0x7fff001fedc2 = t601;
    *(uint8_t*)0x7fff001fedc1 = t602;
    *(uint64_t*)0x7fff001fedc0 = v10120;

    // 0x1810518ac: cmp r12d, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = 0x29;

    // 0x1810518c3: cmp edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810518e5: mov qword ptr [rdx + r8], r10
    *(uint8_t*)0x7fff001fec57 = t603;
    *(uint8_t*)0x7fff001fec56 = t604;
    *(uint8_t*)0x7fff001fec55 = t605;
    *(uint8_t*)0x7fff001fec54 = t606;
    *(uint8_t*)0x7fff001fec53 = t607;
    *(uint8_t*)0x7fff001fec52 = t608;
    *(uint8_t*)0x7fff001fec51 = t609;
    *(uint64_t*)0x7fff001fec50 = v10544;

    // 0x181051a16: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v10937;

    // 0x181051a1a: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v9502;

    // 0x181051a23: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t624;
    *(uint8_t*)0x7fff001fee7e = t625;
    *(uint8_t*)0x7fff001fee7d = t626;
    *(uint8_t*)0x7fff001fee7c = t627;
    *(uint8_t*)0x7fff001fee7b = t628;
    *(uint8_t*)0x7fff001fee7a = t629;
    *(uint8_t*)0x7fff001fee79 = t630;
    *(uint64_t*)0x7fff001fee78 = v10961;

    // 0x181051a28: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v10349;

    // 0x181051a2d: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v10715;

    // 0x181051a35: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t645;
    *(uint8_t*)0x7fff001fef0e = t646;
    *(uint8_t*)0x7fff001fef0d = t647;
    *(uint8_t*)0x7fff001fef0c = t648;
    *(uint8_t*)0x7fff001fef0b = t649;
    *(uint8_t*)0x7fff001fef0a = t650;
    *(uint8_t*)0x7fff001fef09 = t651;
    *(uint64_t*)0x7fff001fef08 = v10890;

    // 0x181051a66: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t652;
    *(uint8_t*)0x7fff001fef7e = t653;
    *(uint8_t*)0x7fff001fef7d = t654;
    *(uint8_t*)0x7fff001fef7c = t655;
    *(uint8_t*)0x7fff001fef7b = t656;
    *(uint8_t*)0x7fff001fef7a = t657;
    *(uint8_t*)0x7fff001fef79 = t658;
    *(uint64_t*)0x7fff001fef78 = v11058;

    // 0x181051ac2: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t529;

    // 0x181051acd: movzx eax, al
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x181051ad0: mov ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t523;

    // 0x181051ad3: and ecx, eax
    *(bytes<0>*)<sym> = t661;

    // 0x181051ad5: or ecx, r11d
    *(bytes<0>*)<sym> = t662;

    // 0x181051af7: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v11249;

    // 0x181051aff: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11241;

    // 0x181051b80: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11363;

    // 0x181051b88: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v11420;

    // 0x181051b90: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11412;

    // 0x181051be2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t663;
    *(uint8_t*)0x7fff001fefde = t664;
    *(uint8_t*)0x7fff001fefdd = t665;
    *(uint8_t*)0x7fff001fefdc = t666;
    *(uint8_t*)0x7fff001fefdb = t667;
    *(uint8_t*)0x7fff001fefda = t668;
    *(uint8_t*)0x7fff001fefd9 = t669;
    *(uint64_t*)0x7fff001fefd8 = v11521;

    // 0x181051c05: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11548;

    // 0x181051c3b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v11603;

    // 0x1803fbb31: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1803fbb36;

    // 0x1803fbb3e: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x1803fbb43;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t677;
    *(uint8_t*)0x7fff001feff6 = t678;
    *(uint8_t*)0x7fff001feff5 = t679;
    *(uint8_t*)0x7fff001feff4 = t680;
    *(uint8_t*)0x7fff001feff3 = t681;
    *(uint8_t*)0x7fff001feff2 = t682;
    *(uint8_t*)0x7fff001feff1 = t683;
    *(uint64_t*)0x7fff001feff0 = v11822;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t684;
    *(uint8_t*)0x7fff001fefee = t685;
    *(uint8_t*)0x7fff001fefed = t686;
    *(uint8_t*)0x7fff001fefec = t687;
    *(uint8_t*)0x7fff001fefeb = t688;
    *(uint8_t*)0x7fff001fefea = t689;
    *(uint8_t*)0x7fff001fefe9 = t690;
    *(uint64_t*)0x7fff001fefe8 = v11826;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t691;
    *(uint8_t*)0x7fff001fefe6 = t692;
    *(uint8_t*)0x7fff001fefe5 = t693;
    *(uint8_t*)0x7fff001fefe4 = t694;
    *(uint8_t*)0x7fff001fefe3 = t695;
    *(uint8_t*)0x7fff001fefe2 = t696;
    *(uint8_t*)0x7fff001fefe1 = t697;
    *(uint64_t*)0x7fff001fefe0 = v11842;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t698;
    *(uint8_t*)0x7fff001fefde = t699;
    *(uint8_t*)0x7fff001fefdd = t700;
    *(uint8_t*)0x7fff001fefdc = t701;
    *(uint8_t*)0x7fff001fefdb = t702;
    *(uint8_t*)0x7fff001fefda = t703;
    *(uint8_t*)0x7fff001fefd9 = t704;
    *(uint64_t*)0x7fff001fefd8 = v11800;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t705;
    *(uint8_t*)0x7fff001fefd6 = t706;
    *(uint8_t*)0x7fff001fefd5 = t707;
    *(uint8_t*)0x7fff001fefd4 = t708;
    *(uint8_t*)0x7fff001fefd3 = t709;
    *(uint8_t*)0x7fff001fefd2 = t710;
    *(uint8_t*)0x7fff001fefd1 = t711;
    *(uint64_t*)0x7fff001fefd0 = v11834;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x89c42310d31970e9: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t712;
    *(uint8_t*)0x36c0c486711b3e8 = t712;

    // 0x89c42310d31970eb: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t713;
    *(uint8_t*)0x36c0c486711b3e8 = t713;

    // 0x89c42310d31970ed: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t714;
    *(uint8_t*)0x36c0c486711b3e8 = t714;

    // 0x89c42310d31970ef: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t715;
    *(uint8_t*)0x36c0c486711b3e8 = t715;

    // 0x89c42310d31970f1: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t716;
    *(uint8_t*)0x36c0c486711b3e8 = t716;

    // 0x89c42310d31970f3: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t717;
    *(uint8_t*)0x36c0c486711b3e8 = t717;

    // 0x89c42310d31970f5: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t718;
    *(uint8_t*)0x36c0c486711b3e8 = t718;

    // 0x89c42310d31970f7: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t719;
    *(uint8_t*)0x36c0c486711b3e8 = t719;

    // 0x89c42310d31970f9: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t720;
    *(uint8_t*)0x36c0c486711b3e8 = t720;

    // 0x89c42310d31970fb: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t721;
    *(uint8_t*)0x36c0c486711b3e8 = t721;

    // 0x89c42310d31970fd: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t722;
    *(uint8_t*)0x36c0c486711b3e8 = t722;

    // 0x89c42310d31970ff: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t723;
    *(uint8_t*)0x36c0c486711b3e8 = t723;

    // 0x89c42310d3197101: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t724;
    *(uint8_t*)0x36c0c486711b3e8 = t724;

    // 0x89c42310d3197103: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t725;
    *(uint8_t*)0x36c0c486711b3e8 = t725;

    // 0x89c42310d3197105: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t726;
    *(uint8_t*)0x36c0c486711b3e8 = t726;

    // 0x89c42310d3197107: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t727;
    *(uint8_t*)0x36c0c486711b3e8 = t727;

    // 0x89c42310d3197109: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t728;
    *(uint8_t*)0x36c0c486711b3e8 = t728;

    // 0x89c42310d319710b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t729;
    *(uint8_t*)0x36c0c486711b3e8 = t729;

    // 0x89c42310d319710d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t730;
    *(uint8_t*)0x36c0c486711b3e8 = t730;

    // 0x89c42310d319710f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t731;
    *(uint8_t*)0x36c0c486711b3e8 = t731;

    // 0x89c42310d3197111: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t732;
    *(uint8_t*)0x36c0c486711b3e8 = t732;

    // 0x89c42310d3197113: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t733;
    *(uint8_t*)0x36c0c486711b3e8 = t733;

    // 0x89c42310d3197115: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t734;
    *(uint8_t*)0x36c0c486711b3e8 = t734;

    // 0x89c42310d3197117: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t735;
    *(uint8_t*)0x36c0c486711b3e8 = t735;

    // 0x89c42310d3197119: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t736;
    *(uint8_t*)0x36c0c486711b3e8 = t736;

    // 0x89c42310d319711b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t737;
    *(uint8_t*)0x36c0c486711b3e8 = t737;

    // 0x89c42310d319711d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t738;
    *(uint8_t*)0x36c0c486711b3e8 = t738;

    // 0x89c42310d319711f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t739;
    *(uint8_t*)0x36c0c486711b3e8 = t739;

    // 0x89c42310d3197121: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t740;
    *(uint8_t*)0x36c0c486711b3e8 = t740;

    // 0x89c42310d3197123: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t741;
    *(uint8_t*)0x36c0c486711b3e8 = t741;

    // 0x89c42310d3197125: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t742;
    *(uint8_t*)0x36c0c486711b3e8 = t742;

    // 0x89c42310d3197127: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t743;
    *(uint8_t*)0x36c0c486711b3e8 = t743;

    // 0x89c42310d3197129: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t744;
    *(uint8_t*)0x36c0c486711b3e8 = t744;

    // 0x89c42310d319712b: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t745;
    *(uint8_t*)0x36c0c486711b3e8 = t745;

    // 0x89c42310d319712d: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t746;
    *(uint8_t*)0x36c0c486711b3e8 = t746;

    // 0x89c42310d319712f: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t747;
    *(uint8_t*)0x36c0c486711b3e8 = t747;

    // 0x89c42310d3197131: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t748;
    *(uint8_t*)0x36c0c486711b3e8 = t748;

    // 0x89c42310d3197133: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t749;
    *(uint8_t*)0x36c0c486711b3e8 = t749;

    // 0x89c42310d3197135: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t750;
    *(uint8_t*)0x36c0c486711b3e8 = t750;

    // 0x89c42310d3197137: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t751;
    *(uint8_t*)0x36c0c486711b3e8 = t751;

    // 0x89c42310d3197139: add byte ptr [rax], al
    *(uint8_t*)0x36c0c486711b3e8 = t752;
    *(uint8_t*)0x36c0c486711b3e8 = t752;
```
