# Devirtualized pseudocode — chain driver_14041e573

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e573` |
| seed | `0xd7c5a4d02f666c95` |
| insns_emulated | `3897` |
| expected_insns | `1238` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42188ec147513619` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1172 |
| raw mem_writes | 6354 |
| stmts after lifting | 2412 |
| constant-only writes before fold | 1211 |
| constant-only writes after fold  | 1211 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x42188ec1475121cf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x42188ec1475121cf
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x42188ec14751361b
```

## CSE common sub-expressions

```
    t1 = (v2950 ^ v2948)
    t2 = (v2954 * v2948)
    t3 = (v2965 >> 0x3c)
    t4 = (v2974 >> 0x20)
    t5 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
    t6 = (v2983 ^ v2961)
    t7 = (v2998 * v2948)
    t8 = (v3011 ^ v3009)
    t9 = (v3015 * v3009)
   t10 = (v3026 >> 0x3c)
   t11 = (v3035 >> 0x20)
   t12 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
   t13 = (v3044 ^ v3022)
   t14 = (v3051 * v3009)
   t15 = (v3058 ^ v3005)
   t16 = (v3071 ^ v3062)
   t17 = (v3082 ^ v3080)
   t18 = (v3095 * v3080)
   t19 = (v3106 >> 0x3c)
   t20 = (v3115 >> 0x20)
   t21 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t22 = (v3124 ^ v3102)
   t23 = (v3131 * v3080)
   t24 = (v3138 ^ v3069)
   t25 = (v3160 ^ v3142)
   t26 = (v3162 | v3073)
   t27 = concat(0x0, ((v3181 == 1) ? 0x1 : 0x0))
   t28 = (v3187 ^ v3185)
   t29 = (v3189 * v3185)
   t30 = (v3200 >> 0x3c)
   t31 = (v3209 >> 0x20)
   t32 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t33 = (v3218 ^ v3196)
   t34 = (v3225 * v3185)
   t35 = (v3232 ^ v3069)
   t36 = concat(0x0, ((v3251 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3257)
   t38 = (v3276 * v3258)
   t39 = (v3278 + v2390)
   t40 = (v5162 * v5164)
   t41 = (v5166 + v5170)
   t42 = (v5195 ^ v5193)
   t43 = (v5197 * v5193)
   t44 = (v5208 >> 0x3c)
   t45 = (v5217 >> 0x20)
   t46 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t47 = (v5226 ^ v5204)
   t48 = (v5248 * v5193)
   t49 = (v5255 ^ v3069)
   t50 = (v5266 + v5259)
   t51 = (v5276 * v3751)
   t52 = (v5284 ^ v5282)
   t53 = (v5286 * v5282)
   t54 = (v5297 >> 0x3c)
   t55 = (v5306 >> 0x20)
   t56 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t57 = (v5324 ^ v5322)
   t58 = (v5326 * v5322)
   t59 = (v5337 >> 0x3c)
   t60 = (v5346 >> 0x20)
   t61 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
   t62 = (v5315 ^ v5293)
   t63 = (v5362 * v5282)
   t64 = (v5355 ^ v5333)
   t65 = (v5373 * v5322)
   t66 = (v5369 ^ v5380)
   t67 = (v5391 ^ v5384)
   t68 = (v5402 ^ v5400)
   t69 = (v5404 * v5400)
   t70 = (v5415 >> 0x3c)
   t71 = (v5424 >> 0x20)
   t72 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
   t73 = (v5433 ^ v5411)
   t74 = (v5440 * v5400)
   t75 = (v5451 * v5164)
   t76 = (v5268 * v3258)
   t77 = (v5447 ^ v5380)
   t78 = (v5479 ^ v5472)
   t79 = concat(0x0, ((v5493 == 1) ? 0x1 : 0x0))
   t80 = (v5278 ^ v5508)
   t81 = (v5510 * v5508)
   t82 = (v5521 >> 0x3c)
   t83 = (v5530 >> 0x20)
   t84 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
   t85 = (v5539 ^ v5517)
   t86 = (v5546 * v5508)
   t87 = (v5553 ^ v5380)
   t88 = (v5564 ^ v5557)
   t89 = (v5566 | v5393)
   t90 = (v5488 | v5573)
   t91 = concat(extract<63:8>(v5573), ((v5596 == 0) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v5573), (((v5596 == 0) ? 0x1 : 0x0) & 0x1))
   t93 = (v5609 - v5468)
   t94 = zext<?>(v5620)
   t95 = (v5611 * v5621)
   t96 = (v5638 * v3790)
   t97 = (v5646 ^ v5644)
   t98 = (v5648 * v5644)
   t99 = (v5659 >> 0x3c)
  t100 = (v5668 >> 0x20)
  t101 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
  t102 = (v5634 + v5468)
  t103 = (v5677 ^ v5655)
  t104 = (v5692 * v5644)
  t105 = (v5703 ^ v5705)
  t106 = (v5707 * v5705)
  t107 = (v5718 >> 0x3c)
  t108 = (v5727 >> 0x20)
  t109 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
  t110 = (v5736 ^ v5714)
  t111 = (v5743 * v5705)
  t112 = (v5699 ^ v5750)
  t113 = (v5761 ^ v5754)
  t114 = (v5770 ^ v5772)
  t115 = (v5774 * v5772)
  t116 = (v5785 >> 0x3c)
  t117 = (v5794 >> 0x20)
  t118 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
  t119 = (v5803 ^ v5781)
  t120 = (v5810 * v5772)
  t121 = (v5817 ^ v5750)
  t122 = (v5828 ^ v5830)
  t123 = (v5832 * v5830)
  t124 = (v5843 >> 0x3c)
  t125 = (v5852 >> 0x20)
  t126 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
  t127 = (v5868 ^ v5821)
  t128 = (v5870 | v5763)
  t129 = (v5861 ^ v5839)
  t130 = (v5884 * v5830)
  t131 = (v5891 ^ v5750)
  t132 = (v5902 ^ v5895)
  t133 = (v5911 - v5684)
  t134 = (v5904 | v5877)
  t135 = concat(extract<63:8>(v5877), ((v5926 == 0) ? 0x1 : 0x0))
  t136 = (v5930 >> 0x3e)
  t137 = zext<?>(v5939)
  t138 = zext<?>(v5944)
  t139 = zext<?>(v5952)
  t140 = zext<?>(v5955)
  t141 = concat(0x0, (((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0))
  t142 = (v5980 >> 0x1f)
  t143 = zext<?>(v5989)
  t144 = zext<?>(v5992)
  t145 = zext<?>(v6000)
  t146 = zext<?>(v6003)
  t147 = zext<?>(v6011)
  t148 = concat(extract<63:8>(v5993), (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, ((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)))
  t150 = zext<?>(v6053)
  t151 = concat(extract<63:8>(v5932), (extract<7:0>(v5932) + 0x3))
  t152 = concat(0x0, (((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)))
  t153 = concat(0x0, ((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2))
  t154 = concat(0x0, (((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1))
  t155 = zext<?>(v6088)
  t156 = concat(0x0, ((v6116 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6124)
  t158 = concat(0x7fffff, ((v6138 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v6149)
  t161 = zext<?>(v6171)
  t162 = concat(extract<63:8>(v6172), ((v6179 == 0) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v6172), (((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))))
  t164 = concat(extract<63:8>(v6172), ((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)))
  t165 = concat(extract<63:8>(v6172), (((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2))
  t166 = concat(extract<63:8>(v6172), ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1))
  t167 = zext<?>(v6216)
  t168 = concat(extract<63:8>(v6217), ((((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)))
  t169 = concat(extract<63:8>(v6217), (((((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) & ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)))
  t170 = concat(extract<63:8>(v6217), ((((((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) & ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)))
  t171 = concat(extract<63:8>(v6217), (((((((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) & ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ 0x1))
  t172 = concat(extract<63:8>(v6217), ((((((((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) & ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ 0x1) & ((v5926 == 0) ? 0x1 : 0x0)))
  t173 = zext<?>(v6254)
  t174 = concat(extract<63:8>(v6255), (((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) & ((((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5972) & ~(v5976)) == 1) ? 0x1 : 0x0) | (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5932) + 0x3)) & 0x2) >> 0x1)) ^ 0x1) & ((v5926 == 0) ? 0x1 : 0x0))))
  t175 = zext<?>(v6321)
  t176 = zext<?>(v6324)
  t177 = (v5913 * v6332)
  t178 = (v5684 + v6568)
  t179 = (v6611 - v6596)
  t180 = -(v6596)
  t181 = (v6733 - v5684)
  t182 = (v6735 - v6598)
  t183 = (v6743 - v6629)
  t184 = (v6759 + v6751)
  t185 = (v6621 - v6773)
  t186 = (v6825 + v6775)
  t187 = (v7179 - v5684)
  t188 = (v7181 - v7189)
  t189 = (v7191 - v6629)
  t190 = (v7207 - v7004)
  t191 = (v7223 + v7215)
  t192 = (v5684 + v3725)
  t193 = (v7233 + v7189)
  t194 = (v7241 + v6773)
  t195 = (v7249 + v7004)
  t196 = (v7257 + v7271)
  t197 = zext<?>(v7307)
  t198 = zext<?>(v7312)
  t199 = zext<?>(v7321)
  t200 = zext<?>(v7331)
  t201 = concat(extract<63:8>(v7308), (extract<7:0>(v3844) >> 0x2))
  t202 = zext<?>(v7352)
  t203 = concat(extract<63:8>(v7308), ((extract<7:0>(v3844) >> 0x2) + zext<?>(v7362)))
  t204 = zext<?>(v7377)
  t205 = zext<?>(v7380)
  t206 = zext<?>(v7388)
  t207 = zext<?>(v7397)
  t208 = zext<?>(v7411)
  t209 = zext<?>(v7420)
  t210 = zext<?>(v7428)
  t211 = concat(extract<63:16>(v7429), (extract<15:0>(v7428) + zext<?>(v7438)))
  t212 = zext<?>(v7452)
  t213 = zext<?>(v7460)
  t214 = (v7468 * v7461)
  t215 = (v7474 * v7461)
  t216 = (v7470 - v7480)
  t217 = (v7482 * v5621)
  t218 = (v7480 + v7490)
  t219 = (v7476 - v7494)
  t220 = (v7502 * v7512)
  t221 = (v7490 + v7514)
  t222 = -(v7551)
  t223 = (v7571 - v7510)
  t224 = (v7510 + v7514)
  t225 = (v7573 - v7514)
  t226 = (v7581 + v7567)
  t227 = (v7583 - v7567)
  t228 = (v7647 * v7649)
  t229 = concat(0x0, ((v7668 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7674)
  t231 = (v7695 | v7512)
  t232 = (v7702 * v7649)
  t233 = (v7715 * v7713)
  t234 = (v7717 + v7651)
  t235 = (v7709 * v7645)
  t236 = (v7733 * v7649)
  t237 = (v7649 * v7713)
  t238 = (v7735 + v7767)
  t239 = (v7775 + v7729)
  t240 = (v7739 + v7729)
  t241 = (v7721 + v7799)
  t242 = (v7811 - v7799)
  t243 = (v7832 + v7803)
  t244 = (v7975 << 0x1f)
  t245 = (v7984 | v7977)
  t246 = zext<?>(v7994)
  t247 = (v7995 << 0x3e)
  t248 = (v7986 & v8004)
  t249 = (v8006 | v7997)
  t250 = (v8020 * v8013)
  t251 = (v8028 * v8026)
  t252 = (v8022 - v8034)
  t253 = (v8036 * v8044)
  t254 = (v7767 - v8034)
  t255 = (v8046 + v8034)
  t256 = (v8030 - v8058)
  t257 = (v8060 * v8068)
  t258 = (v8058 + v8070)
  t259 = (v8050 - v8046)
  t260 = (v8082 - v8070)
  t261 = (v8070 + v8046)
  t262 = (v8074 + v8108)
  t263 = (v8098 + v8108)
  t264 = -(v8120)
  t265 = (v8136 + v8112)
  t266 = (v8175 * v8044)
  t267 = (v8183 + v8173)
  t268 = -(v8187)
  t269 = (v8199 * v8068)
  t270 = (v8183 + v8201)
  t271 = (v8161 - v8205)
  t272 = (v8213 - v8189)
  t273 = (v8229 - v8205)
  t274 = (v8239 - v8205)
  t275 = (v8201 + v8249)
  t276 = (v8221 - v8249)
  t277 = (v8241 - v8249)
  t278 = (v8187 + v8253)
  t279 = (v8285 - v8253)
  t280 = (v8301 + v8327)
  t281 = (v8317 - v8327)
  t282 = (v8372 - v7911)
  t283 = (v8382 + v8374)
  t284 = (v8427 * v8429)
  t285 = (v8435 * v8429)
  t286 = (v8458 | v7675)
  t287 = (v8472 | v8068)
  t288 = (v8481 * v8441)
  t289 = (v8488 + v8431)
  t290 = zext<?>(v8513)
  t291 = zext<?>(v8518)
  t292 = (v8526 >> 0x1f)
  t293 = concat(0x0, ((v8546 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8554)
  t295 = (v8563 << 0x1f)
  t296 = (v8519 | v8565)
  t297 = (v8528 >> 0x3e)
  t298 = concat(extract<63:8>(v8555), ((v8591 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, (((v8546 == 1) ? 0x1 : 0x0) & ((v8591 == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, ((((v8546 == 1) ? 0x1 : 0x0) & ((v8591 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8579)))
  t301 = (v8572 & v8610)
  t302 = zext<?>(v8620)
  t303 = (v8621 << 0x3e)
  t304 = (v8612 | v8623)
  t305 = (v8637 * v8630)
  t306 = (v8643 * v8630)
  t307 = (v8639 + v8651)
  t308 = (v8659 * v8667)
  t309 = (v8645 + v8651)
  t310 = (v8673 - v8669)
  t311 = (v8681 * v8068)
  t312 = (v7920 + v8669)
  t313 = (v8701 - v8693)
  t314 = (v8703 - v8689)
  t315 = (v8721 + v8719)
  t316 = (v8651 + v3829)
  t317 = (v8735 - v8669)
  t318 = (v8743 - v8689)
  t319 = (v8751 - v8731)
  t320 = (v8693 + v8689)
  t321 = (v8771 + v8731)
  t322 = (v8787 + v8779)
  t323 = (v8789 + v8767)
  t324 = (v8826 * v8068)
  t325 = (v8818 + v8828)
  t326 = (v8828 + v7161)
  t327 = (v8860 + v8852)
  t328 = (v8870 * v8068)
  t329 = (v8872 + v3725)
  t330 = (v8892 + v8884)
  t331 = (v8925 * v3258)
  t332 = (v8931 + v8927)
  t333 = (v8933 * v8667)
  t334 = (v8927 - v8941)
  t335 = (v8953 + v8945)
  t336 = (v8955 + 0x511d2)
  t337 = (v8963 * v8068)
  t338 = (v8945 - v8971)
  t339 = (v8983 + v8975)
  t340 = (v8975 - v8993)
  t341 = (v9005 + v8997)
  t342 = (v9027 + v9019)
  t343 = (v9019 - v9037)
  t344 = (v9049 + v9041)
  t345 = (v8941 + v3282)
  t346 = (v9063 + v8971)
  t347 = (v9071 + v8993)
  t348 = (v9087 + v9037)
  t349 = (v9111 + v9103)
  t350 = (v9113 + v7281)
  t351 = extract<63:56>(v2048)
  t352 = extract<55:48>(v2048)
  t353 = extract<47:40>(v2048)
  t354 = extract<39:32>(v2048)
  t355 = extract<31:24>(v2048)
  t356 = extract<23:16>(v2048)
  t357 = extract<15:8>(v2048)
  t358 = extract<63:56>(v2050)
  t359 = extract<55:48>(v2050)
  t360 = extract<47:40>(v2050)
  t361 = extract<39:32>(v2050)
  t362 = extract<31:24>(v2050)
  t363 = extract<23:16>(v2050)
  t364 = extract<15:8>(v2050)
  t365 = extract<63:56>(v2054)
  t366 = extract<55:48>(v2054)
  t367 = extract<47:40>(v2054)
  t368 = extract<39:32>(v2054)
  t369 = extract<31:24>(v2054)
  t370 = extract<23:16>(v2054)
  t371 = extract<15:8>(v2054)
  t372 = extract<63:56>(v2058)
  t373 = extract<55:48>(v2058)
  t374 = extract<47:40>(v2058)
  t375 = extract<39:32>(v2058)
  t376 = extract<31:24>(v2058)
  t377 = extract<23:16>(v2058)
  t378 = extract<15:8>(v2058)
  t379 = extract<63:56>(v2056)
  t380 = extract<55:48>(v2056)
  t381 = extract<47:40>(v2056)
  t382 = extract<39:32>(v2056)
  t383 = extract<31:24>(v2056)
  t384 = extract<23:16>(v2056)
  t385 = extract<15:8>(v2056)
  t386 = extract<63:56>(v2051)
  t387 = extract<55:48>(v2051)
  t388 = extract<47:40>(v2051)
  t389 = extract<39:32>(v2051)
  t390 = extract<31:24>(v2051)
  t391 = extract<23:16>(v2051)
  t392 = extract<15:8>(v2051)
  t393 = extract<63:56>(v2053)
  t394 = extract<55:48>(v2053)
  t395 = extract<47:40>(v2053)
  t396 = extract<39:32>(v2053)
  t397 = extract<31:24>(v2053)
  t398 = extract<23:16>(v2053)
  t399 = extract<15:8>(v2053)
  t400 = extract<63:56>(v2055)
  t401 = extract<55:48>(v2055)
  t402 = extract<47:40>(v2055)
  t403 = extract<39:32>(v2055)
  t404 = extract<31:24>(v2055)
  t405 = extract<23:16>(v2055)
  t406 = extract<15:8>(v2055)
  t407 = extract<63:56>(v2057)
  t408 = extract<55:48>(v2057)
  t409 = extract<47:40>(v2057)
  t410 = extract<39:32>(v2057)
  t411 = extract<31:24>(v2057)
  t412 = extract<23:16>(v2057)
  t413 = extract<15:8>(v2057)
  t414 = extract<63:56>(v2403)
  t415 = extract<55:48>(v2403)
  t416 = extract<47:40>(v2403)
  t417 = extract<39:32>(v2403)
  t418 = extract<31:24>(v2403)
  t419 = extract<23:16>(v2403)
  t420 = extract<15:8>(v2403)
  t421 = extract<63:56>(v2059)
  t422 = extract<55:48>(v2059)
  t423 = extract<47:40>(v2059)
  t424 = extract<39:32>(v2059)
  t425 = extract<31:24>(v2059)
  t426 = extract<23:16>(v2059)
  t427 = extract<15:8>(v2059)
  t428 = extract<63:56>(v2049)
  t429 = extract<55:48>(v2049)
  t430 = extract<47:40>(v2049)
  t431 = extract<39:32>(v2049)
  t432 = extract<31:24>(v2049)
  t433 = extract<23:16>(v2049)
  t434 = extract<15:8>(v2049)
  t435 = extract<63:56>(v3013)
  t436 = extract<55:48>(v3013)
  t437 = extract<47:40>(v3013)
  t438 = extract<39:32>(v3013)
  t439 = extract<31:24>(v3013)
  t440 = extract<23:16>(v3013)
  t441 = extract<15:8>(v3013)
  t442 = extract<63:56>(v3069)
  t443 = extract<55:48>(v3069)
  t444 = extract<47:40>(v3069)
  t445 = extract<39:32>(v3069)
  t446 = extract<31:24>(v3069)
  t447 = extract<23:16>(v3069)
  t448 = extract<15:8>(v3069)
  t449 = (v3236 - v3243)
  t450 = (extract<31:0>(v3255) & extract<31:0>(v3183))
  t451 = extract<63:56>(v3258)
  t452 = extract<55:48>(v3258)
  t453 = extract<47:40>(v3258)
  t454 = extract<39:32>(v3258)
  t455 = extract<31:24>(v3257)
  t456 = extract<23:16>(v3257)
  t457 = extract<15:8>(v3257)
  t458 = extract<63:56>(v3282)
  t459 = extract<55:48>(v3282)
  t460 = extract<47:40>(v3282)
  t461 = extract<39:32>(v3282)
  t462 = extract<31:24>(v3282)
  t463 = extract<23:16>(v3282)
  t464 = extract<15:8>(v3282)
  t465 = extract<63:56>(v3738)
  t466 = extract<55:48>(v3738)
  t467 = extract<47:40>(v3738)
  t468 = extract<39:32>(v3738)
  t469 = extract<31:24>(v3738)
  t470 = extract<23:16>(v3738)
  t471 = extract<15:8>(v3738)
  t472 = extract<63:56>(v3751)
  t473 = extract<55:48>(v3751)
  t474 = extract<47:40>(v3751)
  t475 = extract<39:32>(v3751)
  t476 = extract<31:24>(v3751)
  t477 = extract<23:16>(v3751)
  t478 = extract<15:8>(v3751)
  t479 = extract<63:56>(v3777)
  t480 = extract<55:48>(v3777)
  t481 = extract<47:40>(v3777)
  t482 = extract<39:32>(v3777)
  t483 = extract<31:24>(v3777)
  t484 = extract<23:16>(v3777)
  t485 = extract<15:8>(v3777)
  t486 = extract<63:56>(v3790)
  t487 = extract<55:48>(v3790)
  t488 = extract<47:40>(v3790)
  t489 = extract<39:32>(v3790)
  t490 = extract<31:24>(v3790)
  t491 = extract<23:16>(v3790)
  t492 = extract<15:8>(v3790)
  t493 = extract<63:56>(v3803)
  t494 = extract<55:48>(v3803)
  t495 = extract<47:40>(v3803)
  t496 = extract<39:32>(v3803)
  t497 = extract<31:24>(v3803)
  t498 = extract<23:16>(v3803)
  t499 = extract<15:8>(v3803)
  t500 = extract<63:56>(v3829)
  t501 = extract<55:48>(v3829)
  t502 = extract<47:40>(v3829)
  t503 = extract<39:32>(v3829)
  t504 = extract<31:24>(v3829)
  t505 = extract<23:16>(v3829)
  t506 = extract<15:8>(v3829)
  t507 = extract<63:56>(v3844)
  t508 = extract<55:48>(v3844)
  t509 = extract<47:40>(v3844)
  t510 = extract<39:32>(v3844)
  t511 = extract<31:24>(v3844)
  t512 = extract<23:16>(v3844)
  t513 = extract<15:8>(v3844)
  t514 = extract<63:56>(v5233)
  t515 = extract<55:48>(v5233)
  t516 = extract<47:40>(v5233)
  t517 = extract<39:32>(v5233)
  t518 = extract<31:24>(v5233)
  t519 = extract<23:16>(v5233)
  t520 = extract<15:8>(v5233)
  t521 = extract<63:56>(v5453)
  t522 = extract<55:48>(v5453)
  t523 = extract<47:40>(v5453)
  t524 = extract<39:32>(v5453)
  t525 = extract<31:24>(v5453)
  t526 = extract<23:16>(v5453)
  t527 = extract<15:8>(v5453)
  t528 = extract<63:56>(v5573)
  t529 = extract<55:48>(v5573)
  t530 = extract<47:40>(v5573)
  t531 = extract<39:32>(v5573)
  t532 = extract<31:24>(v5573)
  t533 = extract<23:16>(v5573)
  t534 = extract<15:8>(v5573)
  t535 = (((v5596 == 0) ? 0x1 : 0x0) & 0x1)
  t536 = zext<?>(v5619)
  t537 = extract<63:56>(v5621)
  t538 = extract<55:48>(v5621)
  t539 = extract<47:40>(v5621)
  t540 = extract<39:32>(v5621)
  t541 = extract<31:24>(v5620)
  t542 = extract<23:16>(v5620)
  t543 = extract<15:8>(v5620)
  t544 = extract<31:0>(v5640)
  t545 = (v5939 & 0x7fffffff)
  t546 = extract<31:0>((0x7ffffffd + v5640))
  t547 = (v5952 & 0x7fffffff)
  t548 = (v5944 - v5955)
  t549 = extract<31:0>(v5982)
  t550 = (v5989 & 0x7fffffff)
  t551 = extract<31:0>((v5982 + v5978))
  t552 = (v6000 - 0x1)
  t553 = (v6003 & 0x7fffffff)
  t554 = (v5992 - v6011)
  t555 = extract<31:0>((v5640 + v6051))
  t556 = (v6053 & 0x7fffffff)
  t557 = extract<63:56>(v6089)
  t558 = extract<55:48>(v6089)
  t559 = extract<47:40>(v6089)
  t560 = extract<39:32>(v6089)
  t561 = extract<31:24>(v6088)
  t562 = extract<23:16>(v6088)
  t563 = extract<15:8>(v6088)
  t564 = (v6088 - 0x7ffffffe)
  t565 = (extract<31:0>(v5982) + extract<31:0>(v6122))
  t566 = (v6124 & 0x7fffffff)
  t567 = (v6124 + 0x7fffffff)
  t568 = extract<63:56>(v6150)
  t569 = extract<55:48>(v6150)
  t570 = extract<47:40>(v6150)
  t571 = extract<39:32>(v6150)
  t572 = extract<31:24>(v6149)
  t573 = extract<23:16>(v6149)
  t574 = extract<15:8>(v6149)
  t575 = ~(v6149)
  t576 = (v6171 & 0x7fffffff)
  t577 = ((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3))
  t578 = extract<31:0>(v6079)
  t579 = extract<31:0>(v6209)
  t580 = zext<?>(v6320)
  t581 = (v6321 & 0x1)
  t582 = extract<63:56>(v6325)
  t583 = extract<55:48>(v6325)
  t584 = extract<47:40>(v6325)
  t585 = extract<39:32>(v6325)
  t586 = extract<31:24>(v6324)
  t587 = extract<23:16>(v6324)
  t588 = extract<15:8>(v6324)
  t589 = extract<63:56>(v6568)
  t590 = extract<55:48>(v6568)
  t591 = extract<47:40>(v6568)
  t592 = extract<39:32>(v6568)
  t593 = extract<31:24>(v6568)
  t594 = extract<23:16>(v6568)
  t595 = extract<15:8>(v6568)
  t596 = extract<63:56>(v7281)
  t597 = extract<55:48>(v7281)
  t598 = extract<47:40>(v7281)
  t599 = extract<39:32>(v7281)
  t600 = extract<31:24>(v7281)
  t601 = extract<23:16>(v7281)
  t602 = extract<15:8>(v7281)
  t603 = extract<15:0>(v3844)
  t604 = zext<?>(v7306)
  t605 = (extract<31:0>(v7310) * 0xaffdd6c7)
  t606 = (v7312 & 0xfffff)
  t607 = (v7307 >> 0x8)
  t608 = (extract<31:0>(v7341) & 0x3ff)
  t609 = (extract<15:0>(v7352) - extract<15:0>(v7331))
  t610 = ((extract<7:0>(v3844) >> 0x2) + zext<?>(v7362))
  t611 = zext<?>(v7376)
  t612 = (v7377 << 0xa)
  t613 = (v7380 | v7352)
  t614 = extract<15:0>(v7388)
  t615 = zext<?>(v7396)
  t616 = extract<63:56>(v7398)
  t617 = extract<55:48>(v7398)
  t618 = extract<47:40>(v7398)
  t619 = extract<39:32>(v7398)
  t620 = extract<31:24>(v7397)
  t621 = extract<23:16>(v7397)
  t622 = extract<15:8>(v7388)
  t623 = (v7397 + v7312)
  t624 = (v7411 & 0xfffff)
  t625 = (v7312 >> 0x14)
  t626 = (v7420 - v7321)
  t627 = (extract<31:0>(v7444) << 0x14)
  t628 = (v7452 | v7420)
  t629 = extract<63:56>(v7289)
  t630 = extract<55:48>(v7289)
  t631 = extract<47:40>(v7289)
  t632 = extract<39:32>(v7289)
  t633 = extract<31:24>(v7289)
  t634 = extract<23:16>(v7289)
  t635 = extract<15:8>(v7289)
  t636 = extract<63:56>(v7611)
  t637 = extract<55:48>(v7611)
  t638 = extract<47:40>(v7611)
  t639 = extract<39:32>(v7611)
  t640 = extract<31:24>(v7611)
  t641 = extract<23:16>(v7611)
  t642 = extract<15:8>(v7611)
  t643 = (extract<31:0>(v7672) & extract<31:0>(v7670))
  t644 = extract<63:56>(v7675)
  t645 = extract<55:48>(v7675)
  t646 = extract<47:40>(v7675)
  t647 = extract<39:32>(v7675)
  t648 = extract<31:24>(v7674)
  t649 = extract<23:16>(v7674)
  t650 = extract<15:8>(v7674)
  t651 = extract<63:56>(v7849)
  t652 = extract<55:48>(v7849)
  t653 = extract<47:40>(v7849)
  t654 = extract<39:32>(v7849)
  t655 = extract<31:24>(v7849)
  t656 = extract<23:16>(v7849)
  t657 = extract<15:8>(v7849)
  t658 = zext<?>(v7993)
  t659 = extract<63:56>(v8140)
  t660 = extract<55:48>(v8140)
  t661 = extract<47:40>(v8140)
  t662 = extract<39:32>(v8140)
  t663 = extract<31:24>(v8140)
  t664 = extract<23:16>(v8140)
  t665 = extract<15:8>(v8140)
  t666 = extract<63:56>(v8353)
  t667 = extract<55:48>(v8353)
  t668 = extract<47:40>(v8353)
  t669 = extract<39:32>(v8353)
  t670 = extract<31:24>(v8353)
  t671 = extract<23:16>(v8353)
  t672 = extract<15:8>(v8353)
  t673 = extract<63:56>(v8492)
  t674 = extract<55:48>(v8492)
  t675 = extract<47:40>(v8492)
  t676 = extract<39:32>(v8492)
  t677 = extract<31:24>(v8492)
  t678 = extract<23:16>(v8492)
  t679 = extract<15:8>(v8492)
  t680 = extract<31:0>((0x2 + v8511))
  t681 = (v8513 & 0x7fffffff)
  t682 = (v8518 - 0x2)
  t683 = (extract<31:0>(v8530) + extract<31:0>(v8552))
  t684 = (v8554 & 0x7fffffff)
  t685 = ((((v8546 == 1) ? 0x1 : 0x0) & ((v8591 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8579))
  t686 = zext<?>(v8619)
  t687 = extract<63:56>(v8797)
  t688 = extract<55:48>(v8797)
  t689 = extract<47:40>(v8797)
  t690 = extract<39:32>(v8797)
  t691 = extract<31:24>(v8797)
  t692 = extract<23:16>(v8797)
  t693 = extract<15:8>(v8797)
  t694 = extract<63:56>(v8906)
  t695 = extract<55:48>(v8906)
  t696 = extract<47:40>(v8906)
  t697 = extract<39:32>(v8906)
  t698 = extract<31:24>(v8906)
  t699 = extract<23:16>(v8906)
  t700 = extract<15:8>(v8906)
  t701 = extract<7:0>(v9189)
  t702 = (0x2 * extract<7:0>(v9189))
  t703 = (0x3 * extract<7:0>(v9189))
  t704 = (0x4 * extract<7:0>(v9189))
  t705 = (0x5 * extract<7:0>(v9189))
  t706 = (0x6 * extract<7:0>(v9189))
  t707 = (0x7 * extract<7:0>(v9189))
  t708 = (0x8 * extract<7:0>(v9189))
  t709 = (0x9 * extract<7:0>(v9189))
  t710 = (0xa * extract<7:0>(v9189))
  t711 = (0xb * extract<7:0>(v9189))
  t712 = (0xc * extract<7:0>(v9189))
  t713 = (0xd * extract<7:0>(v9189))
  t714 = (0xe * extract<7:0>(v9189))
  t715 = (0xf * extract<7:0>(v9189))
  t716 = (0x10 * extract<7:0>(v9189))
  t717 = (0x11 * extract<7:0>(v9189))
  t718 = (0x12 * extract<7:0>(v9189))
  t719 = (0x13 * extract<7:0>(v9189))
  t720 = (0x14 * extract<7:0>(v9189))
  t721 = (0x15 * extract<7:0>(v9189))
  t722 = (0x16 * extract<7:0>(v9189))
  t723 = (0x17 * extract<7:0>(v9189))
  t724 = (0x18 * extract<7:0>(v9189))
  t725 = (0x19 * extract<7:0>(v9189))
  t726 = (0x1a * extract<7:0>(v9189))
  t727 = (0x1b * extract<7:0>(v9189))
  t728 = (0x1c * extract<7:0>(v9189))
  t729 = (0x1d * extract<7:0>(v9189))
  t730 = (0x1e * extract<7:0>(v9189))
  t731 = (0x1f * extract<7:0>(v9189))
  t732 = (0x20 * extract<7:0>(v9189))
  t733 = (0x21 * extract<7:0>(v9189))
  t734 = (0x22 * extract<7:0>(v9189))
  t735 = (0x23 * extract<7:0>(v9189))
  t736 = (0x24 * extract<7:0>(v9189))
  t737 = (0x25 * extract<7:0>(v9189))
  t738 = (0x26 * extract<7:0>(v9189))
  t739 = (0x27 * extract<7:0>(v9189))
  t740 = (0x28 * extract<7:0>(v9189))
  t741 = (0x29 * extract<7:0>(v9189))
  t742 = (0x2a * extract<7:0>(v9189))
  t743 = (0x2b * extract<7:0>(v9189))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016f7e9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f81947: mov rbp, rsp
    rbp = v2770;

    // 0x140f81951: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140f81959: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140f81978: mov rcx, rdx
    rcx = v2807;

    // 0x140f819c3: mov r14, r8
    r14 = v2885;

    // 0x140f819ca: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140f819e5: mov rbx, rdi
    rbx = v2866;

    // 0x140f819ef: imul rdi, rsi
    rdi = v2827;

    // 0x140f81a00: mov r8, r10
    r8 = v2900;

    // 0x140f81a03: mov r15, r10
    r15 = v2900;

    // 0x140f81a06: xor r8, rsi
    r8 = t1;

    // 0x140f81a09: imul r8, rsi
    r8 = t2;

    // 0x140f81a0d: mov rcx, r8
    rcx = v2961;

    // 0x140f81a10: shr rcx, 0x3c
    rcx = t3;

    // 0x140f81a14: mov r10, r8
    r10 = v2961;

    // 0x140f81a17: shr r10, 0x20
    r10 = t4;

    // 0x140f81a1b: shr r10, cl
    r10 = t5;

    // 0x140f81a21: xor r10, r8
    r10 = t6;

    // 0x140f81a24: imul r10, rsi
    r10 = t7;

    // 0x140f81a32: mov rdi, r15
    rdi = v2952;

    // 0x140f81a35: mov r13, r15
    r13 = v2952;

    // 0x140f81a38: xor rdi, rsi
    rdi = t8;

    // 0x140f81a3b: imul rdi, rsi
    rdi = t9;

    // 0x140f81a3f: mov rcx, rdi
    rcx = v3022;

    // 0x140f81a42: shr rcx, 0x3c
    rcx = t10;

    // 0x140f81a46: mov r8, rdi
    r8 = v3022;

    // 0x140f81a49: shr r8, 0x20
    r8 = t11;

    // 0x140f81a4d: shr r8, cl
    r8 = t12;

    // 0x140f81a50: xor r8, rdi
    r8 = t13;

    // 0x140f81a53: imul r8, rsi
    r8 = t14;

    // 0x140f81a57: xor r8, r10
    r8 = t15;

    // 0x140f81a5a: mov r15, r10
    r15 = v3005;

    // 0x140f81a67: xor rdi, r8
    rdi = t16;

    // 0x140f81a74: mov r8, r13
    r8 = v3013;

    // 0x140f81a7b: xor r8, rsi
    r8 = t17;

    // 0x140f81a7e: imul r8, rsi
    r8 = t18;

    // 0x140f81a82: mov rcx, r8
    rcx = v3102;

    // 0x140f81a85: shr rcx, 0x3c
    rcx = t19;

    // 0x140f81a89: mov r10, r8
    r10 = v3102;

    // 0x140f81a8c: shr r10, 0x20
    r10 = t20;

    // 0x140f81a90: shr r10, cl
    r10 = t21;

    // 0x140f81a93: xor r10, r8
    r10 = t22;

    // 0x140f81a96: imul r10, rsi
    r10 = t23;

    // 0x140f81a9a: xor r10, r15
    r10 = t24;

    // 0x140f81aab: xor rcx, r10
    rcx = t25;

    // 0x140f81ab0: or rcx, rdi
    rcx = t26;

    // 0x140f81ab3: sete sil
    rsi = t27;

    // 0x140f81ac1: mov r8, r13
    r8 = v3013;

    // 0x140f81ac4: xor r8, rdi
    r8 = t28;

    // 0x140f81ac7: imul r8, rdi
    r8 = t29;

    // 0x140f81acb: mov rcx, r8
    rcx = v3196;

    // 0x140f81ace: shr rcx, 0x3c
    rcx = t30;

    // 0x140f81ad2: mov r10, r8
    r10 = v3196;

    // 0x140f81ad5: shr r10, 0x20
    r10 = t31;

    // 0x140f81ad9: shr r10, cl
    r10 = t32;

    // 0x140f81adc: xor r10, r8
    r10 = t33;

    // 0x140f81adf: imul r10, rdi
    r10 = t34;

    // 0x140f81ae3: xor r10, r15
    r10 = t35;

    // 0x140f81af8: sete dil
    rdi = t36;

    // 0x140f81afc: and edi, esi
    rdi = t37;

    // 0x140f81b0f: imul rcx, rdi
    rcx = t38;

    // 0x140f81b13: add rcx, qword ptr [r12 + 0xc0]
    rcx = t39;

    // 0x140f81b74: imul rsi, rdi
    rsi = v3391;

    // 0x140f81b98: imul rdx, r14
    rdx = v3430;

    // 0x140f81bc2: mov r10, rsi
    r10 = v3485;

    // 0x140f81bc5: imul rdi, rbx
    rdi = v3469;

    // 0x140f81bc9: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140f81bd1: mov rsi, r8
    rsi = v3499;

    // 0x140f81be2: mov rax, rsi
    rax = v3503;

    // 0x140f81be8: mov rcx, rax
    rcx = v3514;

    // 0x140f81c10: mov r13, r8
    r13 = v3499;

    // 0x140f81c22: add rax, rcx
    rax = v3519;

    // 0x140f81c52: mov r8, rax
    r8 = v3595;

    // 0x140f81c59: mov rcx, rax
    rcx = v3595;

    // 0x140f81c76: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140f81c81: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140f81c8a: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140f81c9f: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140f81cab: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140f81cba: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140f81cd8: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140f81cf1: mov r14, qword ptr [rbp - 0x10]
    r14 = v3013;

    // 0x140f81d20: mov r10, rax
    r10 = v3595;

    // 0x140f81d94: mov r14, r13
    r14 = v3578;

    // 0x140f81d9a: mov r11, r13
    r11 = v3578;

    // 0x140f81dab: mov rcx, r9
    rcx = v4156;

    // 0x140f81db9: mov rax, rsi
    rax = v4169;

    // 0x140f81dc7: add rax, r10
    rax = v4182;

    // 0x140f81dca: mov r8, rax
    r8 = v4186;

    // 0x140f81dcd: add rax, rcx
    rax = v4162;

    // 0x140f81dda: mov rbx, rax
    rbx = v4196;

    // 0x140f81de0: add rbx, rbx
    rbx = v4208;

    // 0x140f81de3: lea rcx, [rax + rdx]
    rcx = v4204;

    // 0x140f81de7: mov rdi, rcx
    rdi = v4223;

    // 0x140f81dea: sub rcx, rbx
    rcx = v4223;

    // 0x140f81e0a: mov r15, rax
    r15 = v4196;

    // 0x140f81e29: mov r14, r13
    r14 = v3578;

    // 0x140f81e52: mov r11, r15
    r11 = v4262;

    // 0x140f81e97: mov rdx, r11
    rdx = v4503;

    // 0x140f81ea6: mov r14, r13
    r14 = v3578;

    // 0x140f81ead: mov rcx, r13
    rcx = v3578;

    // 0x140f81ec1: mov rax, rsi
    rax = v4561;

    // 0x140f81eda: mov r11, r10
    r11 = v4589;

    // 0x140f81ee1: add r11, rdi
    r11 = v4574;

    // 0x140f81ee4: mov r15, r11
    r15 = v4602;

    // 0x140f81ee7: add r11, rax
    r11 = v4567;

    // 0x140f81eea: mov r13, rdx
    r13 = v4510;

    // 0x140f81ef8: imul r13, qword ptr [rbp - 0x18]
    r13 = v4622;

    // 0x140f81f38: mov r9, rdx
    r9 = v4654;

    // 0x140f81f7e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3578;

    // 0x140f81f8b: mov rax, rdi
    rax = v4848;

    // 0x140f81fa2: mov rsi, rdx
    rsi = v4654;

    // 0x140f81fd3: mov rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x140f8201e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4111;

    // 0x140f8202c: mov rax, rcx
    rax = v5113;

    // 0x140f82032: imul rax, qword ptr [rbp - 0x40]
    rax = v5134;

    // 0x140f82047: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3829;

    // 0x140f8204e: imul rdx, r14
    rdx = t40;

    // 0x140f82059: add rdx, rcx
    rdx = t41;

    // 0x140f8205c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3327;

    // 0x140f82063: mov r15, qword ptr [rbp - 0x18]
    r15 = v2885;

    // 0x140f82067: or rcx, r15
    rcx = v5182;

    // 0x140f8206a: mov r9, rcx
    r9 = v5184;

    // 0x140f82077: mov r8, qword ptr [rbp - 0x10]
    r8 = v3013;

    // 0x140f8207b: xor r8, rsi
    r8 = t42;

    // 0x140f8207e: imul r8, rsi
    r8 = t43;

    // 0x140f82082: mov rcx, r8
    rcx = v5204;

    // 0x140f82085: shr rcx, 0x3c
    rcx = t44;

    // 0x140f82089: mov rdi, r8
    rdi = v5204;

    // 0x140f8208c: shr rdi, 0x20
    rdi = t45;

    // 0x140f82090: shr rdi, cl
    rdi = t46;

    // 0x140f82093: imul r9, rdx
    r9 = v5172;

    // 0x140f8209b: xor rdi, r8
    rdi = t47;

    // 0x140f8209e: imul rdi, rsi
    rdi = t48;

    // 0x140f820a2: xor rdi, qword ptr [rbp - 0x28]
    rdi = t49;

    // 0x140f820b0: add rsi, rdi
    rsi = t50;

    // 0x140f820bd: imul rdx, qword ptr [rbp - 0x48]
    rdx = t51;

    // 0x140f820cc: mov r10, rdx
    r10 = v5278;

    // 0x140f820cf: xor r10, r8
    r10 = t52;

    // 0x140f820d2: imul r10, r8
    r10 = t53;

    // 0x140f820d6: mov rcx, r10
    rcx = v5293;

    // 0x140f820d9: shr rcx, 0x3c
    rcx = t54;

    // 0x140f820dd: mov r9, r10
    r9 = v5293;

    // 0x140f820e0: shr r9, 0x20
    r9 = t55;

    // 0x140f820e4: shr r9, cl
    r9 = t56;

    // 0x140f820f1: mov rbx, rdx
    rbx = v5278;

    // 0x140f820f4: xor rbx, r11
    rbx = t57;

    // 0x140f820f7: imul rbx, r11
    rbx = t58;

    // 0x140f820fb: mov rcx, rbx
    rcx = v5333;

    // 0x140f820fe: shr rcx, 0x3c
    rcx = t59;

    // 0x140f82102: mov rdi, rbx
    rdi = v5333;

    // 0x140f82105: shr rdi, 0x20
    rdi = t60;

    // 0x140f82109: shr rdi, cl
    rdi = t61;

    // 0x140f8210c: xor r9, r10
    r9 = t62;

    // 0x140f8210f: imul r9, r8
    r9 = t63;

    // 0x140f82113: xor rdi, rbx
    rdi = t64;

    // 0x140f82116: imul rdi, r11
    rdi = t65;

    // 0x140f8211a: xor r9, rdi
    r9 = t66;

    // 0x140f82127: xor r8, r9
    r8 = t67;

    // 0x140f82134: mov r10, rdx
    r10 = v5278;

    // 0x140f82137: xor r10, r9
    r10 = t68;

    // 0x140f8213a: imul r10, r9
    r10 = t69;

    // 0x140f8213e: mov rcx, r10
    rcx = v5411;

    // 0x140f82141: shr rcx, 0x3c
    rcx = t70;

    // 0x140f82145: mov r11, r10
    r11 = v5411;

    // 0x140f82148: shr r11, 0x20
    r11 = t71;

    // 0x140f8214c: shr r11, cl
    r11 = t72;

    // 0x140f8214f: xor r11, r10
    r11 = t73;

    // 0x140f82152: imul r11, r9
    r11 = t74;

    // 0x140f82160: imul rcx, r14
    rcx = t75;

    // 0x140f8216b: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t76;

    // 0x140f82173: xor r11, rdi
    r11 = t77;

    // 0x140f82182: xor r9, r11
    r9 = t78;

    // 0x140f82185: sete cl
    rcx = t79;

    // 0x140f82196: xor rdx, r10
    rdx = t80;

    // 0x140f82199: imul rdx, r10
    rdx = t81;

    // 0x140f8219d: mov rcx, rdx
    rcx = v5517;

    // 0x140f821a0: shr rcx, 0x3c
    rcx = t82;

    // 0x140f821a4: mov r11, rdx
    r11 = v5517;

    // 0x140f821a7: shr r11, 0x20
    r11 = t83;

    // 0x140f821ab: shr r11, cl
    r11 = t84;

    // 0x140f821ae: xor r11, rdx
    r11 = t85;

    // 0x140f821b1: imul r11, r10
    r11 = t86;

    // 0x140f821b5: xor r11, rdi
    r11 = t87;

    // 0x140f821c2: xor rcx, r11
    rcx = t88;

    // 0x140f821c5: or rcx, r8
    rcx = t89;

    // 0x140f821cf: or r9, rcx
    r9 = t90;

    // 0x140f821d2: setne cl
    rcx = t91;

    // 0x140f821d5: mov r9, qword ptr [rbp - 0x30]
    r9 = v3368;

    // 0x140f821d9: and cl, r9b
    rcx = t92;

    // 0x140f821e6: sub r14, rsi
    r14 = t93;

    // 0x140f821e9: movzx ecx, cl
    rcx = t94;

    // 0x140f821f0: imul r14, rcx
    r14 = t95;

    // 0x140f821fe: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t96;

    // 0x140f82210: mov r10, rdx
    r10 = v5640;

    // 0x140f82213: xor r10, rdi
    r10 = t97;

    // 0x140f82216: imul r10, rdi
    r10 = t98;

    // 0x140f8221a: mov rcx, r10
    rcx = v5655;

    // 0x140f8221d: shr rcx, 0x3c
    rcx = t99;

    // 0x140f82221: mov r8, r10
    r8 = v5655;

    // 0x140f82224: shr r8, 0x20
    r8 = t100;

    // 0x140f82228: shr r8, cl
    r8 = t101;

    // 0x140f8222b: add r14, rsi
    r14 = t102;

    // 0x140f8222e: xor r8, r10
    r8 = t103;

    // 0x140f82231: imul r8, rdi
    r8 = t104;

    // 0x140f82235: mov rdi, rdx
    rdi = v5640;

    // 0x140f82242: xor rdi, r10
    rdi = t105;

    // 0x140f82245: imul rdi, r10
    rdi = t106;

    // 0x140f82249: mov rcx, rdi
    rcx = v5714;

    // 0x140f8224c: shr rcx, 0x3c
    rcx = t107;

    // 0x140f82250: mov rsi, rdi
    rsi = v5714;

    // 0x140f82253: shr rsi, 0x20
    rsi = t108;

    // 0x140f82257: shr rsi, cl
    rsi = t109;

    // 0x140f8225a: xor rsi, rdi
    rsi = t110;

    // 0x140f8225d: imul rsi, r10
    rsi = t111;

    // 0x140f82261: xor r8, rsi
    r8 = t112;

    // 0x140f8226e: xor rdi, r8
    rdi = t113;

    // 0x140f82271: mov r10, rdx
    r10 = v5640;

    // 0x140f8227e: xor r10, r11
    r10 = t114;

    // 0x140f82281: imul r10, r11
    r10 = t115;

    // 0x140f82285: mov rcx, r10
    rcx = v5781;

    // 0x140f82288: shr rcx, 0x3c
    rcx = t116;

    // 0x140f8228c: mov r8, r10
    r8 = v5781;

    // 0x140f8228f: shr r8, 0x20
    r8 = t117;

    // 0x140f82293: shr r8, cl
    r8 = t118;

    // 0x140f82296: xor r8, r10
    r8 = t119;

    // 0x140f82299: imul r8, r11
    r8 = t120;

    // 0x140f8229d: xor r8, rsi
    r8 = t121;

    // 0x140f822a0: mov r10, rdx
    r10 = v5640;

    // 0x140f822ad: xor r10, r11
    r10 = t122;

    // 0x140f822b0: imul r10, r11
    r10 = t123;

    // 0x140f822b4: mov rcx, r10
    rcx = v5839;

    // 0x140f822b7: shr rcx, 0x3c
    rcx = t124;

    // 0x140f822bb: mov rbx, r10
    rbx = v5839;

    // 0x140f822be: shr rbx, 0x20
    rbx = t125;

    // 0x140f822c2: shr rbx, cl
    rbx = t126;

    // 0x140f822cf: xor rcx, r8
    rcx = t127;

    // 0x140f822d2: or rcx, rdi
    rcx = t128;

    // 0x140f822d5: xor rbx, r10
    rbx = t129;

    // 0x140f822d8: imul rbx, r11
    rbx = t130;

    // 0x140f822dc: xor rbx, rsi
    rbx = t131;

    // 0x140f822e9: xor rsi, rbx
    rsi = t132;

    // 0x140f822f6: sub rbx, r14
    rbx = t133;

    // 0x140f822f9: or rsi, rcx
    rsi = t134;

    // 0x140f822fc: setne cl
    rcx = t135;

    // 0x140f822ff: mov rsi, rdx
    rsi = v5640;

    // 0x140f82302: shr rsi, 0x3e
    rsi = t136;

    // 0x140f82306: mov r8d, edx
    r8 = t137;

    // 0x140f8230f: and r8d, r12d
    r8 = t138;

    // 0x140f82312: lea r10d, [rdx + 0x7ffffffd]
    r10 = t139;

    // 0x140f82319: and r10d, r12d
    r10 = t140;

    // 0x140f82321: seta dil
    rdi = t141;

    // 0x140f82325: mov r8, rdx
    r8 = v5640;

    // 0x140f82328: shr r8, 0x1f
    r8 = t142;

    // 0x140f8232c: mov r10d, r8d
    r10 = t143;

    // 0x140f8232f: and r10d, r12d
    r10 = t144;

    // 0x140f82332: lea r11d, [r8 + rdi]
    r11 = t145;

    // 0x140f82336: dec r11d
    r11 = t146;

    // 0x140f82339: and r11d, r12d
    r11 = t147;

    // 0x140f8233f: seta r10b
    r10 = t148;

    // 0x140f8234d: mov r12, qword ptr [rbp - 0x38]
    r12 = v3521;

    // 0x140f82355: or dil, r10b
    rdi = t149;

    // 0x140f8235d: lea r11d, [rdx + rax]
    r11 = t150;

    // 0x140f82361: add sil, 3
    rsi = t151;

    // 0x140f82365: add dil, sil
    rdi = t152;

    // 0x140f82368: and dil, 2
    rdi = t153;

    // 0x140f8236c: shr dil, 1
    rdi = t154;

    // 0x140f82375: and r11d, r10d
    r11 = t155;

    // 0x140f82384: setb dl
    rdx = t156;

    // 0x140f82387: add r8d, edx
    r8 = t157;

    // 0x140f82391: sete al
    rax = t158;

    // 0x140f82394: and dl, al
    rdx = t159;

    // 0x140f82396: add r8d, r10d
    r8 = t160;

    // 0x140f823a0: mov eax, r8d
    rax = t160;

    // 0x140f823a3: not eax
    rax = t161;

    // 0x140f823aa: setne al
    rax = t162;

    // 0x140f823ad: or al, dl
    rax = t163;

    // 0x140f823af: add al, sil
    rax = t164;

    // 0x140f823b5: and al, 2
    rax = t165;

    // 0x140f823b7: shr al, 1
    rax = t166;

    // 0x140f823b9: mov esi, edi
    rsi = t167;

    // 0x140f823bb: xor sil, al
    rsi = t168;

    // 0x140f823be: and sil, al
    rsi = t169;

    // 0x140f823c1: xor sil, dil
    rsi = t170;

    // 0x140f823c4: xor sil, 1
    rsi = t171;

    // 0x140f823c8: and sil, cl
    rsi = t172;

    // 0x140f823cb: mov edx, eax
    rdx = t173;

    // 0x140f823cd: xor dl, sil
    rdx = t174;

    // 0x140f823df: mov r8, qword ptr [rbp - 0x90]
    r8 = v3764;

    // 0x140f823e6: mov rdi, r8
    rdi = v6280;

    // 0x140f823f0: mov rcx, rdi
    rcx = v6291;

    // 0x140f823f7: mov rax, rdi
    rax = v6291;

    // 0x140f82401: movzx ecx, dl
    rcx = t175;

    // 0x140f82404: and ecx, r9d
    rcx = t176;

    // 0x140f82407: mov r10, rcx
    r10 = v6325;

    // 0x140f8241f: mov rdi, r8
    rdi = v6280;

    // 0x140f82429: mov rcx, rdi
    rcx = v6367;

    // 0x140f82430: mov rdx, rdi
    rdx = v6367;

    // 0x140f8244e: mov rdi, r8
    rdi = v6280;

    // 0x140f82451: mov r9, r8
    r9 = v6280;

    // 0x140f8245b: mov rcx, rdi
    rcx = v6427;

    // 0x140f82462: mov r8, rdi
    r8 = v6427;

    // 0x140f8249d: mov rdi, r9
    rdi = v6418;

    // 0x140f824a0: mov r11, r9
    r11 = v6418;

    // 0x140f824aa: mov rcx, rdi
    rcx = v6512;

    // 0x140f824b1: mov r8, rdi
    r8 = v6512;

    // 0x140f824d2: imul rbx, r10
    rbx = t177;

    // 0x140f824d6: mov r9, qword ptr [rbp - 0x78]
    r9 = v2794;

    // 0x140f824dd: mov r8, r15
    r8 = v5182;

    // 0x140f824e7: lea rdi, [r14 + rbx]
    rdi = t178;

    // 0x140f824eb: mov rax, rbx
    rax = v6568;

    // 0x140f824fc: sub rbx, rdi
    rbx = t179;

    // 0x140f824ff: neg rdi
    rdi = t180;

    // 0x140f82502: imul rbx, r10
    rbx = v6613;

    // 0x140f82514: mov r10, rcx
    r10 = v6644;

    // 0x140f82525: mov r8, r11
    r8 = v6503;

    // 0x140f8252f: mov rcx, r8
    rcx = v6675;

    // 0x140f82536: mov r11, r8
    r11 = v6675;

    // 0x140f82551: mov rcx, r11
    rcx = v6715;

    // 0x140f82554: sub rcx, r14
    rcx = t181;

    // 0x140f82557: sub rcx, rax
    rcx = t182;

    // 0x140f8255a: sub rcx, rbx
    rcx = t183;

    // 0x140f82567: add rsi, rcx
    rsi = t184;

    // 0x140f8256e: lea rdx, [rbx + rsi]
    rdx = v6629;

    // 0x140f82572: sub rdi, rdx
    rdi = t185;

    // 0x140f8257f: mov rax, qword ptr [rbp - 0x70]
    rax = v3578;

    // 0x140f82583: mov r15, rax
    r15 = v6785;

    // 0x140f82586: xor r15, r11
    r15 = v6783;

    // 0x140f8258d: mov rcx, r15
    rcx = v6796;

    // 0x140f82594: mov r8, r15
    r8 = v6796;

    // 0x140f825a8: add r12, rdi
    r12 = t186;

    // 0x140f825bc: mov r15, rax
    r15 = v6785;

    // 0x140f825bf: xor r15, r11
    r15 = v6846;

    // 0x140f825c6: mov rcx, r15
    rcx = v6857;

    // 0x140f825cd: mov rdi, r15
    rdi = v6857;

    // 0x140f825eb: mov r15, rax
    r15 = v6785;

    // 0x140f825ee: xor r15, r11
    r15 = v6904;

    // 0x140f825f5: mov rcx, r15
    rcx = v6915;

    // 0x140f825fc: mov r13, r15
    r13 = v6915;

    // 0x140f8262d: mov r10, qword ptr [rbp - 0x40]
    r10 = v2866;

    // 0x140f8263c: imul r12, r9
    r12 = v6827;

    // 0x140f82651: mov r11, rax
    r11 = v6785;

    // 0x140f82654: xor r11, r8
    r11 = v7017;

    // 0x140f8265b: mov rcx, r11
    rcx = v7028;

    // 0x140f82662: mov r13, r11
    r13 = v7028;

    // 0x140f8268d: mov r10, r8
    r10 = v7099;

    // 0x140f8269a: xor rax, r13
    rax = v7103;

    // 0x140f826a1: mov rcx, rax
    rcx = v7112;

    // 0x140f826a8: mov r9, rax
    r9 = v7112;

    // 0x140f826c7: mov rcx, r9
    rcx = v7161;

    // 0x140f826ca: sub rcx, r14
    rcx = t187;

    // 0x140f826cd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6568;

    // 0x140f826d1: sub rcx, rdi
    rcx = t188;

    // 0x140f826d4: sub rcx, rbx
    rcx = t189;

    // 0x140f826d7: sub rcx, rsi
    rcx = v7199;

    // 0x140f826da: sub rcx, r12
    rcx = t190;

    // 0x140f826e7: add rax, rcx
    rax = t191;

    // 0x140f826ea: add r14, qword ptr [rbp - 0xb0]
    r14 = t192;

    // 0x140f826f1: add r14, rdi
    r14 = t193;

    // 0x140f826f4: add r14, rdx
    r14 = t194;

    // 0x140f826f7: add r14, r12
    r14 = t195;

    // 0x140f826fe: mov r11, r10
    r11 = v7143;

    // 0x140f8270b: add r14, rcx
    r14 = t196;

    // 0x140f8270e: add r14, rax
    r14 = v7273;

    // 0x140f82711: mov r10, r14
    r10 = v7281;

    // 0x140f82718: mov rax, qword ptr [rbp - 0x98]
    rax = v5453;

    // 0x140f8271f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5233;

    // 0x140f82723: movzx esi, word ptr [rcx + rax]
    rsi = t197;

    // 0x140f82727: mov r8, qword ptr [rbp - 0x60]
    r8 = v3738;

    // 0x140f8272b: imul eax, r8d, 0xaffdd6c7
    rax = t198;

    // 0x140f82737: mov ecx, eax
    rcx = t198;

    // 0x140f82739: and ecx, edx
    rcx = t199;

    // 0x140f8273b: mov edi, esi
    rdi = t197;

    // 0x140f8273d: shr edi, 8
    rdi = t200;

    // 0x140f82740: mov ebx, esi
    rbx = t197;

    // 0x140f82746: shr sil, 2
    rsi = t201;

    // 0x140f8274a: and ebx, 0x3ff
    rbx = t202;

    // 0x140f82753: adc sil, 0
    rsi = t203;

    // 0x140f82757: movzx esi, sil
    rsi = t204;

    // 0x140f8275b: shl esi, 0xa
    rsi = t205;

    // 0x140f8275e: or esi, ebx
    rsi = t206;

    // 0x140f82760: movzx esi, si
    rsi = t207;

    // 0x140f82767: add esi, eax
    rsi = t208;

    // 0x140f82769: and esi, edx
    rsi = t209;

    // 0x140f8276b: shr eax, 0x14
    rax = t210;

    // 0x140f82770: adc ax, 0
    rax = t211;

    // 0x140f82774: shl eax, 0x14
    rax = t212;

    // 0x140f82777: or eax, esi
    rax = t213;

    // 0x140f82783: imul rcx, rax
    rcx = t214;

    // 0x140f82791: imul rdx, rax
    rdx = t215;

    // 0x140f82795: mov rax, qword ptr [rbp - 0x68]
    rax = v3777;

    // 0x140f82799: sub rcx, rax
    rcx = t216;

    // 0x140f8279c: imul rcx, qword ptr [rbp - 0x20]
    rcx = t217;

    // 0x140f827a1: add rax, rcx
    rax = t218;

    // 0x140f827a4: sub rdx, rax
    rdx = t219;

    // 0x140f827a7: mov rdi, rax
    rdi = v7494;

    // 0x140f827aa: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6325;

    // 0x140f827ae: imul rdx, rbx
    rdx = t220;

    // 0x140f827b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6644;

    // 0x140f827b6: or rsi, qword ptr [rbp - 0x10]
    rsi = v6578;

    // 0x140f827ba: mov rax, rsi
    rax = v7520;

    // 0x140f827bd: mov r14, rsi
    r14 = v7520;

    // 0x140f827c4: mov r13, qword ptr [rbp - 0x30]
    r13 = v6991;

    // 0x140f827cb: add rcx, rdx
    rcx = t221;

    // 0x140f827ce: neg rcx
    rcx = t222;

    // 0x140f827d1: imul rcx, rax
    rcx = v7559;

    // 0x140f827d5: mov rsi, r8
    rsi = v7310;

    // 0x140f827d8: sub rsi, rdi
    rsi = t223;

    // 0x140f827db: lea rax, [rdi + rdx]
    rax = t224;

    // 0x140f827df: sub rsi, rdx
    rsi = t225;

    // 0x140f827e2: add rax, rcx
    rax = t226;

    // 0x140f827e5: sub rsi, rcx
    rsi = t227;

    // 0x140f827ec: add rsi, rax
    rsi = v7591;

    // 0x140f827ef: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140f827ff: mov r10, r12
    r10 = v7619;

    // 0x140f82810: mov r15, qword ptr [rbp - 0x48]
    r15 = v3751;

    // 0x140f82814: imul rdi, r15
    rdi = t228;

    // 0x140f82822: sete cl
    rcx = t229;

    // 0x140f82825: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5495;

    // 0x140f82829: and esi, ecx
    rsi = t230;

    // 0x140f8282f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3327;

    // 0x140f82836: or rdx, rsi
    rdx = v7675;

    // 0x140f82839: or rdx, rbx
    rdx = t231;

    // 0x140f8283c: imul rdx, r15
    rdx = t232;

    // 0x140f8284a: mov rcx, rdx
    rcx = v7709;

    // 0x140f8284d: imul rcx, rsi
    rcx = t233;

    // 0x140f82851: add rcx, rdi
    rcx = t234;

    // 0x140f82854: imul rdx, rax
    rdx = t235;

    // 0x140f8285c: imul r8, r15
    r8 = t236;

    // 0x140f82860: imul r15, rsi
    r15 = t237;

    // 0x140f8286e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x140f82886: add r8, rax
    r8 = t238;

    // 0x140f82889: add r8, rdx
    r8 = t239;

    // 0x140f8288c: add r15, rdx
    r15 = t240;

    // 0x140f8288f: imul r8, r14
    r8 = v7783;

    // 0x140f82893: add rcx, r8
    rcx = t241;

    // 0x140f82896: mov rdx, r15
    rdx = v7791;

    // 0x140f82899: sub rdx, r8
    rdx = t242;

    // 0x140f8289c: mov rdi, r11
    rdi = v7269;

    // 0x140f8289f: mov r14, r11
    r14 = v7269;

    // 0x140f828a2: or rdi, r13
    rdi = v7542;

    // 0x140f828a5: imul rdx, rdi
    rdx = v7813;

    // 0x140f828a9: mov r9, rdi
    r9 = v7825;

    // 0x140f828b0: add rdx, rcx
    rdx = t243;

    // 0x140f828c5: mov r8, rsi
    r8 = v7745;

    // 0x140f828c8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3764;

    // 0x140f82915: or r15, r11
    r15 = v7269;

    // 0x140f8291c: add rdx, rsi
    rdx = v7901;

    // 0x140f82923: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6150;

    // 0x140f8292a: shl rcx, 0x1f
    rcx = t244;

    // 0x140f8292e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6089;

    // 0x140f82935: or rsi, rcx
    rsi = t245;

    // 0x140f82938: movzx edx, byte ptr [rbp - 1]
    rdx = t246;

    // 0x140f8293c: shl rdx, 0x3e
    rdx = t247;

    // 0x140f8294a: and rsi, rcx
    rsi = t248;

    // 0x140f8294d: or rsi, rdx
    rsi = t249;

    // 0x140f8295a: imul rdx, rsi
    rdx = t250;

    // 0x140f8295e: mov rcx, rsi
    rcx = v8013;

    // 0x140f8296b: imul rsi, rcx
    rsi = t251;

    // 0x140f8296f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3790;

    // 0x140f82976: sub rdx, rcx
    rdx = t252;

    // 0x140f82979: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5621;

    // 0x140f8297d: imul rdx, rdi
    rdx = t253;

    // 0x140f82981: sub rax, rcx
    rax = t254;

    // 0x140f82984: lea r8, [rdx + rcx]
    r8 = t255;

    // 0x140f82988: sub rsi, r8
    rsi = t256;

    // 0x140f8298b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6325;

    // 0x140f8298f: imul rsi, rbx
    rsi = t257;

    // 0x140f82993: add r8, rsi
    r8 = t258;

    // 0x140f82996: sub rax, rdx
    rax = t259;

    // 0x140f82999: sub rax, rsi
    rax = t260;

    // 0x140f8299c: add rsi, rdx
    rsi = t261;

    // 0x140f8299f: mov r11, qword ptr [rbp - 0x68]
    r11 = v7520;

    // 0x140f829a3: imul rax, r11
    rax = v8090;

    // 0x140f829a7: add r8, rax
    r8 = t262;

    // 0x140f829aa: add rsi, rax
    rsi = t263;

    // 0x140f829ad: neg rsi
    rsi = t264;

    // 0x140f829b0: imul rsi, r9
    rsi = v8128;

    // 0x140f829b4: add rsi, r8
    rsi = t265;

    // 0x140f829da: mov r9, qword ptr [rbp - 0x70]
    r9 = v3578;

    // 0x140f829e2: mov r8, qword ptr [rbp - 0x80]
    r8 = v4111;

    // 0x140f829e9: imul rdx, rdi
    rdx = t266;

    // 0x140f829ed: lea rsi, [rdx + r8]
    rsi = t267;

    // 0x140f829f1: mov rdi, r8
    rdi = v8173;

    // 0x140f829f4: sub r9, rsi
    r9 = t268;

    // 0x140f829f7: mov r8, r9
    r8 = v8191;

    // 0x140f829fa: imul r8, rbx
    r8 = t269;

    // 0x140f829fe: add rdx, r8
    rdx = t270;

    // 0x140f82a01: sub rax, rdx
    rax = t271;

    // 0x140f82a04: sub rax, rdi
    rax = t272;

    // 0x140f82a07: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4622;

    // 0x140f82a0e: sub rdi, rdx
    rdi = t273;

    // 0x140f82a11: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5113;

    // 0x140f82a18: sub rcx, rdx
    rcx = t274;

    // 0x140f82a1b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8231;

    // 0x140f82a20: add r8, rdi
    r8 = t275;

    // 0x140f82a23: sub rax, rdi
    rax = t276;

    // 0x140f82a26: sub rcx, rdi
    rcx = t277;

    // 0x140f82a29: add rsi, r8
    rsi = t278;

    // 0x140f82a2c: mov rdx, r9
    rdx = v8191;

    // 0x140f82a2f: sub rdx, r8
    rdx = t279;

    // 0x140f82a32: mov r8, qword ptr [rbp - 0x18]
    r8 = v6644;

    // 0x140f82a3a: add rsi, rax
    rsi = v8277;

    // 0x140f82a3d: sub rcx, rax
    rcx = v8269;

    // 0x140f82a40: sub rdx, rax
    rdx = v8287;

    // 0x140f82a43: mov r9, qword ptr [rbp - 0x30]
    r9 = v6991;

    // 0x140f82a47: imul rcx, r9
    rcx = v8309;

    // 0x140f82a4b: add rsi, rcx
    rsi = t280;

    // 0x140f82a4e: sub rdx, rcx
    rdx = t281;

    // 0x140f82a51: mov rdi, r14
    rdi = v7823;

    // 0x140f82a58: add rdx, rsi
    rdx = v8331;

    // 0x140f82a62: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3803;

    // 0x140f82a69: sub rcx, r12
    rcx = t282;

    // 0x140f82a76: add rax, rcx
    rax = t283;

    // 0x140f82a8a: add rdx, rax
    rdx = v8398;

    // 0x140f82a94: mov r14, r10
    r14 = v7643;

    // 0x140f82aa1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7398;

    // 0x140f82aa5: imul rax, rdx
    rax = t284;

    // 0x140f82ab3: imul rcx, rdx
    rcx = t285;

    // 0x140f82ab7: add rcx, qword ptr [rbp - 0x108]
    rcx = v8437;

    // 0x140f82abe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3327;

    // 0x140f82ac5: or rdx, r11
    rdx = v8106;

    // 0x140f82acb: or rdx, qword ptr [rbp - 0x28]
    rdx = t286;

    // 0x140f82acf: or rdx, rdi
    rdx = v8465;

    // 0x140f82ad2: mov r10, rdi
    r10 = v8347;

    // 0x140f82ad5: or rdx, rbx
    rdx = t287;

    // 0x140f82ad8: imul rdx, rcx
    rdx = t288;

    // 0x140f82adc: add rdx, rax
    rdx = t289;

    // 0x140f82ae6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5453;

    // 0x140f82aed: lea eax, [rcx + 2]
    rax = t290;

    // 0x140f82af5: and eax, edx
    rax = t291;

    // 0x140f82af7: mov rdx, rcx
    rdx = v8511;

    // 0x140f82afa: mov rdi, rcx
    rdi = v8511;

    // 0x140f82afd: shr rdx, 0x1f
    rdx = t292;

    // 0x140f82b06: setb cl
    rcx = t293;

    // 0x140f82b09: add edx, ecx
    rdx = t294;

    // 0x140f82b0b: mov rsi, rdx
    rsi = v8555;

    // 0x140f82b0e: shl rsi, 0x1f
    rsi = t295;

    // 0x140f82b12: or rax, rsi
    rax = t296;

    // 0x140f82b15: shr rdi, 0x3e
    rdi = t297;

    // 0x140f82b1f: sete dl
    rdx = t298;

    // 0x140f82b22: and cl, dl
    rcx = t299;

    // 0x140f82b24: add cl, dil
    rcx = t300;

    // 0x140f82b31: and rax, rdx
    rax = t301;

    // 0x140f82b34: movzx ecx, cl
    rcx = t302;

    // 0x140f82b37: shl rcx, 0x3e
    rcx = t303;

    // 0x140f82b3b: or rax, rcx
    rax = t304;

    // 0x140f82b48: imul rcx, rax
    rcx = t305;

    // 0x140f82b56: imul rdx, rax
    rdx = t306;

    // 0x140f82b67: add rcx, rax
    rcx = t307;

    // 0x140f82b6a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5621;

    // 0x140f82b6e: imul rcx, r15
    rcx = t308;

    // 0x140f82b72: add rdx, rax
    rdx = t309;

    // 0x140f82b75: sub rdx, rcx
    rdx = t310;

    // 0x140f82b78: imul rdx, rbx
    rdx = t311;

    // 0x140f82b7c: add r13, rcx
    r13 = t312;

    // 0x140f82b7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7747;

    // 0x140f82b83: sub rsi, r13
    rsi = t313;

    // 0x140f82b86: sub rsi, rdx
    rsi = t314;

    // 0x140f82b89: mov rdi, rsi
    rdi = v8711;

    // 0x140f82b96: add rsi, rdi
    rsi = t315;

    // 0x140f82b99: imul rsi, r11
    rsi = v8723;

    // 0x140f82b9d: add rax, qword ptr [rbp - 0xa0]
    rax = t316;

    // 0x140f82ba4: sub rax, rcx
    rax = t317;

    // 0x140f82ba7: sub rax, rdx
    rax = t318;

    // 0x140f82baa: sub rax, rsi
    rax = t319;

    // 0x140f82bad: imul rax, qword ptr [rbp - 0x60]
    rax = v8759;

    // 0x140f82bb2: add r13, rdx
    r13 = t320;

    // 0x140f82bb5: add r13, rsi
    r13 = t321;

    // 0x140f82bc2: add rcx, r13
    rcx = t322;

    // 0x140f82bc5: add rcx, rax
    rcx = t323;

    // 0x140f82bea: imul rcx, rbx
    rcx = t324;

    // 0x140f82bee: add rax, rcx
    rax = t325;

    // 0x140f82bf1: add rcx, qword ptr [rbp - 0x40]
    rcx = t326;

    // 0x140f82bf9: sub rcx, rax
    rcx = v8840;

    // 0x140f82c06: add rdx, rcx
    rdx = t327;

    // 0x140f82c13: imul rcx, rbx
    rcx = t328;

    // 0x140f82c17: add rcx, qword ptr [rbp - 0xb0]
    rcx = t329;

    // 0x140f82c1e: add rcx, rax
    rcx = v8876;

    // 0x140f82c2b: add rax, rcx
    rax = t330;

    // 0x140f82c32: add rax, rdx
    rax = v8894;

    // 0x140f82c46: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t331;

    // 0x140f82c58: add rax, rcx
    rax = t332;

    // 0x140f82c5b: imul rax, r15
    rax = t333;

    // 0x140f82c5f: sub rcx, rax
    rcx = t334;

    // 0x140f82c6c: add rdx, rcx
    rdx = t335;

    // 0x140f82c6f: add rdx, 0x511d2
    rdx = t336;

    // 0x140f82c76: imul rdx, rbx
    rdx = t337;

    // 0x140f82c7a: sub rcx, rdx
    rcx = t338;

    // 0x140f82c87: add rsi, rcx
    rsi = t339;

    // 0x140f82c8a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8985;

    // 0x140f82c8f: sub rcx, rsi
    rcx = t340;

    // 0x140f82c9c: add rdi, rcx
    rdi = t341;

    // 0x140f82ca3: sub rcx, rdi
    rcx = v8997;

    // 0x140f82cb0: add r8, rcx
    r8 = t342;

    // 0x140f82cb3: imul r8, r9
    r8 = v9029;

    // 0x140f82cb7: sub rcx, r8
    rcx = t343;

    // 0x140f82cc4: add r9, rcx
    r9 = t344;

    // 0x140f82ccb: add rax, qword ptr [rbp - 0x110]
    rax = t345;

    // 0x140f82cd2: add rax, rdx
    rax = t346;

    // 0x140f82cd5: add rax, rsi
    rax = t347;

    // 0x140f82cd8: add rax, rdi
    rax = v9079;

    // 0x140f82cdb: add rax, r8
    rax = t348;

    // 0x140f82cde: add rax, r9
    rax = v9095;

    // 0x140f82ceb: add rcx, rax
    rcx = t349;

    // 0x140f82cee: add rcx, qword ptr [rbp - 0x50]
    rcx = t350;

    // 0x140f82cf2: mov r12, r14
    r12 = v8425;

    // 0x140f82cfc: pop rbp
    rbp = v2057;

    // 0x14044f86d: mov rsp, r12
    rsp = v9129;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7611;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7849;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7956;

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
    r9 = v8140;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8353;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8406;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8492;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8797;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044f87d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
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
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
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
    *(uint8_t*)0x7fff001fee97 = t365;
    *(uint8_t*)0x7fff001fee96 = t366;
    *(uint8_t*)0x7fff001fee95 = t367;
    *(uint8_t*)0x7fff001fee94 = t368;
    *(uint8_t*)0x7fff001fee93 = t369;
    *(uint8_t*)0x7fff001fee92 = t370;
    *(uint8_t*)0x7fff001fee91 = t371;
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
    *(uint8_t*)0x7fff001feecf = t372;
    *(uint8_t*)0x7fff001feece = t373;
    *(uint8_t*)0x7fff001feecd = t374;
    *(uint8_t*)0x7fff001feecc = t375;
    *(uint8_t*)0x7fff001feecb = t376;
    *(uint8_t*)0x7fff001feeca = t377;
    *(uint8_t*)0x7fff001feec9 = t378;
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
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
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
    *(uint8_t*)0x7fff001fef2f = t386;
    *(uint8_t*)0x7fff001fef2e = t387;
    *(uint8_t*)0x7fff001fef2d = t388;
    *(uint8_t*)0x7fff001fef2c = t389;
    *(uint8_t*)0x7fff001fef2b = t390;
    *(uint8_t*)0x7fff001fef2a = t391;
    *(uint8_t*)0x7fff001fef29 = t392;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t393;
    *(uint8_t*)0x7fff001fef3e = t394;
    *(uint8_t*)0x7fff001fef3d = t395;
    *(uint8_t*)0x7fff001fef3c = t396;
    *(uint8_t*)0x7fff001fef3b = t397;
    *(uint8_t*)0x7fff001fef3a = t398;
    *(uint8_t*)0x7fff001fef39 = t399;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t400;
    *(uint8_t*)0x7fff001fef46 = t401;
    *(uint8_t*)0x7fff001fef45 = t402;
    *(uint8_t*)0x7fff001fef44 = t403;
    *(uint8_t*)0x7fff001fef43 = t404;
    *(uint8_t*)0x7fff001fef42 = t405;
    *(uint8_t*)0x7fff001fef41 = t406;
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
    *(uint8_t*)0x7fff001fef67 = t407;
    *(uint8_t*)0x7fff001fef66 = t408;
    *(uint8_t*)0x7fff001fef65 = t409;
    *(uint8_t*)0x7fff001fef64 = t410;
    *(uint8_t*)0x7fff001fef63 = t411;
    *(uint8_t*)0x7fff001fef62 = t412;
    *(uint8_t*)0x7fff001fef61 = t413;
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
    *(uint8_t*)0x7fff001fef97 = t414;
    *(uint8_t*)0x7fff001fef96 = t415;
    *(uint8_t*)0x7fff001fef95 = t416;
    *(uint8_t*)0x7fff001fef94 = t417;
    *(uint8_t*)0x7fff001fef93 = t418;
    *(uint8_t*)0x7fff001fef92 = t419;
    *(uint8_t*)0x7fff001fef91 = t420;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t421;
    *(uint8_t*)0x7fff001fef9e = t422;
    *(uint8_t*)0x7fff001fef9d = t423;
    *(uint8_t*)0x7fff001fef9c = t424;
    *(uint8_t*)0x7fff001fef9b = t425;
    *(uint8_t*)0x7fff001fef9a = t426;
    *(uint8_t*)0x7fff001fef99 = t427;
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
    *(uint8_t*)0x7fff001fefb7 = t428;
    *(uint8_t*)0x7fff001fefb6 = t429;
    *(uint8_t*)0x7fff001fefb5 = t430;
    *(uint8_t*)0x7fff001fefb4 = t431;
    *(uint8_t*)0x7fff001fefb3 = t432;
    *(uint8_t*)0x7fff001fefb2 = t433;
    *(uint8_t*)0x7fff001fefb1 = t434;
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

    // 0x14041e58a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016f7fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016f80b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f81946: push rbp
    *(uint8_t*)0x7fff001fee37 = t407;
    *(uint8_t*)0x7fff001fee36 = t408;
    *(uint8_t*)0x7fff001fee35 = t409;
    *(uint8_t*)0x7fff001fee34 = t410;
    *(uint8_t*)0x7fff001fee33 = t411;
    *(uint8_t*)0x7fff001fee32 = t412;
    *(uint8_t*)0x7fff001fee31 = t413;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f81995: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2ca78a9582e16a4b;

    // 0x140f81998: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140f819a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2ca78a9582e16a4c;

    // 0x140f819bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6374527f5c2d53a0;

    // 0x140f819c6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x140f819dc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6374527f5c2d539f;

    // 0x140f819e8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x140f81a77: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x140f81a9d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t442;
    *(uint8_t*)0x7fff001fee0e = t443;
    *(uint8_t*)0x7fff001fee0d = t444;
    *(uint8_t*)0x7fff001fee0c = t445;
    *(uint8_t*)0x7fff001fee0b = t446;
    *(uint8_t*)0x7fff001fee0a = t447;
    *(uint8_t*)0x7fff001fee09 = t448;
    *(uint64_t*)0x7fff001fee08 = v3069;

    // 0x140f81af0: cmp r10, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x140f81afc: and edi, esi
    *(bytes<0>*)<sym> = t450;

    // 0x140f81afe: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t451;
    *(uint8_t*)0x7fff001fed7e = t452;
    *(uint8_t*)0x7fff001fed7d = t453;
    *(uint8_t*)0x7fff001fed7c = t454;
    *(uint8_t*)0x7fff001fed7b = t455;
    *(uint8_t*)0x7fff001fed7a = t456;
    *(uint8_t*)0x7fff001fed79 = t457;
    *(uint64_t*)0x7fff001fed78 = v3258;

    // 0x140f81b1b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t458;
    *(uint8_t*)0x7fff001fed26 = t459;
    *(uint8_t*)0x7fff001fed25 = t460;
    *(uint8_t*)0x7fff001fed24 = t461;
    *(uint8_t*)0x7fff001fed23 = t462;
    *(uint8_t*)0x7fff001fed22 = t463;
    *(uint8_t*)0x7fff001fed21 = t464;
    *(uint64_t*)0x7fff001fed20 = v3282;

    // 0x140f81b3b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6b389a945e995d45;

    // 0x140f81b42: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3327;

    // 0x140f81b55: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6b389a945e995d46;

    // 0x140f81b58: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x98;
    *(uint8_t*)0x7fff001fedbe = 0xae;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0x7d;
    *(uint8_t*)0x7fff001fedbb = 0x58;
    *(uint8_t*)0x7fff001fedba = 0x67;
    *(uint8_t*)0x7fff001fedb9 = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x140f81b60: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3368;

    // 0x140f81bee: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3521;

    // 0x140f81c68: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81c6f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81c7a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0x49;
    *(uint8_t*)0x7fff001fed85 = 0x37;
    *(uint8_t*)0x7fff001fed84 = 0xb2;
    *(uint8_t*)0x7fff001fed83 = 0xc0;
    *(uint8_t*)0x7fff001fed82 = 0xe1;
    *(uint8_t*)0x7fff001fed81 = 0xd;
    *(uint64_t*)0x7fff001fed80 = v3725;

    // 0x140f81c86: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t465;
    *(uint8_t*)0x7fff001fedd6 = t466;
    *(uint8_t*)0x7fff001fedd5 = t467;
    *(uint8_t*)0x7fff001fedd4 = t468;
    *(uint8_t*)0x7fff001fedd3 = t469;
    *(uint8_t*)0x7fff001fedd2 = t470;
    *(uint8_t*)0x7fff001fedd1 = t471;
    *(uint64_t*)0x7fff001fedd0 = v3738;

    // 0x140f81c8f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v3751;

    // 0x140f81c98: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3764;

    // 0x140f81ca7: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v3777;

    // 0x140f81cb3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t486;
    *(uint8_t*)0x7fff001fed8e = t487;
    *(uint8_t*)0x7fff001fed8d = t488;
    *(uint8_t*)0x7fff001fed8c = t489;
    *(uint8_t*)0x7fff001fed8b = t490;
    *(uint8_t*)0x7fff001fed8a = t491;
    *(uint8_t*)0x7fff001fed89 = t492;
    *(uint64_t*)0x7fff001fed88 = v3790;

    // 0x140f81cc2: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t493;
    *(uint8_t*)0x7fff001fed36 = t494;
    *(uint8_t*)0x7fff001fed35 = t495;
    *(uint8_t*)0x7fff001fed34 = t496;
    *(uint8_t*)0x7fff001fed33 = t497;
    *(uint8_t*)0x7fff001fed32 = t498;
    *(uint8_t*)0x7fff001fed31 = t499;
    *(uint64_t*)0x7fff001fed30 = v3803;

    // 0x140f81cd1: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3816;

    // 0x140f81ce0: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t500;
    *(uint8_t*)0x7fff001fed96 = t501;
    *(uint8_t*)0x7fff001fed95 = t502;
    *(uint8_t*)0x7fff001fed94 = t503;
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint64_t*)0x7fff001fed90 = v3829;

    // 0x140f81cf5: mov qword ptr [rdi + r9], r14
    *(uint8_t*)0x7fff001fed1f = t507;
    *(uint8_t*)0x7fff001fed1e = t508;
    *(uint8_t*)0x7fff001fed1d = t509;
    *(uint8_t*)0x7fff001fed1c = t510;
    *(uint8_t*)0x7fff001fed1b = t511;
    *(uint8_t*)0x7fff001fed1a = t512;
    *(uint8_t*)0x7fff001fed19 = t513;
    *(uint64_t*)0x7fff001fed18 = v3844;

    // 0x140f81d36: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81d46: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81d55: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81d62: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81d8b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xeb;
    *(uint8_t*)0x7fff001fedb6 = 0x88;
    *(uint8_t*)0x7fff001fedb5 = 0x4b;
    *(uint8_t*)0x7fff001fedb4 = 0x3e;
    *(uint8_t*)0x7fff001fedb3 = 0xae;
    *(uint8_t*)0x7fff001fedb2 = 0x53;
    *(uint8_t*)0x7fff001fedb1 = 0x54;
    *(uint64_t*)0x7fff001fedb0 = v4111;

    // 0x140f81e12: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81e18: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140f81e5c: cmp r10, r8
    *(bytes<0>*)<sym> = v4182;

    // 0x140f81e68: cmp r8, r15
    *(bytes<0>*)<sym> = v4253;

    // 0x140f81e80: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81e9a: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x13;
    *(uint8_t*)0x7fff001fed46 = 0xd7;
    *(uint8_t*)0x7fff001fed45 = 0x55;
    *(uint8_t*)0x7fff001fed44 = 0x1e;
    *(uint8_t*)0x7fff001fed43 = 0x38;
    *(uint8_t*)0x7fff001fed42 = 0xd2;
    *(uint8_t*)0x7fff001fed41 = 0x42;
    *(uint64_t*)0x7fff001fed40 = v4503;

    // 0x140f81ea9: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3578;

    // 0x140f81ecf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4574;

    // 0x140f81ef1: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x28;
    *(uint8_t*)0x7fff001fed3e = 0x4f;
    *(uint8_t*)0x7fff001fed3d = 0x9;
    *(uint8_t*)0x7fff001fed3c = 0xdf;
    *(uint8_t*)0x7fff001fed3b = 0x8a;
    *(uint8_t*)0x7fff001fed3a = 0x7e;
    *(uint8_t*)0x7fff001fed39 = 0xed;
    *(uint64_t*)0x7fff001fed38 = v4622;

    // 0x140f81f52: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81f58: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x75121cf;

    // 0x140f81fab: cmp qword ptr [rbp - 0x20], r15
    *(bytes<0>*)<sym> = v4574;

    // 0x140f81fb7: cmp r15, rdx
    *(bytes<0>*)<sym> = v4647;

    // 0x140f81fec: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f81ffc: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x188ec14;

    // 0x140f82025: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x56;
    *(uint8_t*)0x7fff001fed4e = 0x90;
    *(uint8_t*)0x7fff001fed4d = 0x43;
    *(uint8_t*)0x7fff001fed4c = 0x82;
    *(uint8_t*)0x7fff001fed4b = 0x98;
    *(uint8_t*)0x7fff001fed4a = 0xfd;
    *(uint8_t*)0x7fff001fed49 = 0xcc;
    *(uint64_t*)0x7fff001fed48 = v5113;

    // 0x140f82097: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t514;
    *(uint8_t*)0x7fff001fedde = t515;
    *(uint8_t*)0x7fff001feddd = t516;
    *(uint8_t*)0x7fff001feddc = t517;
    *(uint8_t*)0x7fff001feddb = t518;
    *(uint8_t*)0x7fff001fedda = t519;
    *(uint8_t*)0x7fff001fedd9 = t520;
    *(uint64_t*)0x7fff001fedd8 = v5233;

    // 0x140f82164: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t521;
    *(uint8_t*)0x7fff001fed9e = t522;
    *(uint8_t*)0x7fff001fed9d = t523;
    *(uint8_t*)0x7fff001fed9c = t524;
    *(uint8_t*)0x7fff001fed9b = t525;
    *(uint8_t*)0x7fff001fed9a = t526;
    *(uint8_t*)0x7fff001fed99 = t527;
    *(uint64_t*)0x7fff001fed98 = v5453;

    // 0x140f82188: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5495;

    // 0x140f821c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t528;
    *(uint8_t*)0x7fff001fed76 = t529;
    *(uint8_t*)0x7fff001fed75 = t530;
    *(uint8_t*)0x7fff001fed74 = t531;
    *(uint8_t*)0x7fff001fed73 = t532;
    *(uint8_t*)0x7fff001fed72 = t533;
    *(uint8_t*)0x7fff001fed71 = t534;
    *(uint64_t*)0x7fff001fed70 = v5573;

    // 0x140f821e9: movzx ecx, cl
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x140f821ec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v5621;

    // 0x140f82306: mov r8d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x140f8230f: and r8d, r12d
    *(bytes<0>*)<sym> = t545;

    // 0x140f82312: lea r10d, [rdx + 0x7ffffffd]
    *(bytes<0>*)<sym> = t546;

    // 0x140f82319: and r10d, r12d
    *(bytes<0>*)<sym> = t547;

    // 0x140f8231e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x140f8232c: mov r10d, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x140f8232f: and r10d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x140f82332: lea r11d, [r8 + rdi]
    *(bytes<0>*)<sym> = t551;

    // 0x140f82336: dec r11d
    *(bytes<0>*)<sym> = t552;

    // 0x140f82339: and r11d, r12d
    *(bytes<0>*)<sym> = t553;

    // 0x140f8233c: cmp r10d, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x140f82351: mov qword ptr [r11 + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x42;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0x8e;
    *(uint8_t*)0x7fff001ff00c = 0xc1;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x51;
    *(uint8_t*)0x7fff001ff009 = 0x21;
    *(uint64_t*)0x7fff001ff008 = v5154;

    // 0x140f8235d: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t555;

    // 0x140f82375: and r11d, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x140f82378: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t557;
    *(uint8_t*)0x7fff001fed5e = t558;
    *(uint8_t*)0x7fff001fed5d = t559;
    *(uint8_t*)0x7fff001fed5c = t560;
    *(uint8_t*)0x7fff001fed5b = t561;
    *(uint8_t*)0x7fff001fed5a = t562;
    *(uint8_t*)0x7fff001fed59 = t563;
    *(uint64_t*)0x7fff001fed58 = v6089;

    // 0x140f82381: cmp r11d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x140f82387: add r8d, edx
    *(bytes<0>*)<sym> = t565;

    // 0x140f8238a: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t566;

    // 0x140f82396: add r8d, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x140f82399: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t568;
    *(uint8_t*)0x7fff001fed6e = t569;
    *(uint8_t*)0x7fff001fed6d = t570;
    *(uint8_t*)0x7fff001fed6c = t571;
    *(uint8_t*)0x7fff001fed6b = t572;
    *(uint8_t*)0x7fff001fed6a = t573;
    *(uint8_t*)0x7fff001fed69 = t574;
    *(uint64_t*)0x7fff001fed68 = v6150;

    // 0x140f823a3: not eax
    *(bytes<0>*)<sym> = t575;

    // 0x140f823a5: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t576;

    // 0x140f823b2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t577;
    *(uint8_t*)0x7fff001fee2f = t577;

    // 0x140f823b9: mov esi, edi
    *(bytes<0>*)<sym> = t578;

    // 0x140f823cb: mov edx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x140f82401: movzx ecx, dl
    *(bytes<0>*)<sym> = t580;

    // 0x140f82404: and ecx, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x140f8240a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t582;
    *(uint8_t*)0x7fff001fedfe = t583;
    *(uint8_t*)0x7fff001fedfd = t584;
    *(uint8_t*)0x7fff001fedfc = t585;
    *(uint8_t*)0x7fff001fedfb = t586;
    *(uint8_t*)0x7fff001fedfa = t587;
    *(uint8_t*)0x7fff001fedf9 = t588;
    *(uint64_t*)0x7fff001fedf8 = v6325;

    // 0x140f824e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6578;

    // 0x140f824ee: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t589;
    *(uint8_t*)0x7fff001fede6 = t590;
    *(uint8_t*)0x7fff001fede5 = t591;
    *(uint8_t*)0x7fff001fede4 = t592;
    *(uint8_t*)0x7fff001fede3 = t593;
    *(uint8_t*)0x7fff001fede2 = t594;
    *(uint8_t*)0x7fff001fede1 = t595;
    *(uint64_t*)0x7fff001fede0 = v6568;

    // 0x140f82517: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6644;

    // 0x140f8254a: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x6;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0xc1;
    *(uint8_t*)0x7fff001fed64 = 0x5d;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x34;
    *(uint8_t*)0x7fff001fed61 = 0x8c;
    *(uint64_t*)0x7fff001fed60 = v6715;

    // 0x140f82638: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6991;

    // 0x140f82686: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd2e005a087173b1;

    // 0x140f826c3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x4a;
    *(uint8_t*)0x7fff001fedf6 = 0x52;
    *(uint8_t*)0x7fff001fedf5 = 0x98;
    *(uint8_t*)0x7fff001fedf4 = 0xf3;
    *(uint8_t*)0x7fff001fedf3 = 0x4;
    *(uint8_t*)0x7fff001fedf2 = 0x92;
    *(uint8_t*)0x7fff001fedf1 = 0xcf;
    *(uint64_t*)0x7fff001fedf0 = v7161;

    // 0x140f82714: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t596;
    *(uint8_t*)0x7fff001fede6 = t597;
    *(uint8_t*)0x7fff001fede5 = t598;
    *(uint8_t*)0x7fff001fede4 = t599;
    *(uint8_t*)0x7fff001fede3 = t600;
    *(uint8_t*)0x7fff001fede2 = t601;
    *(uint8_t*)0x7fff001fede1 = t602;
    *(uint64_t*)0x7fff001fede0 = v7281;

    // 0x140f82723: movzx esi, word ptr [rcx + rax]
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x140f8272b: imul eax, r8d, 0xaffdd6c7
    *(bytes<0>*)<sym> = t605;

    // 0x140f82739: and ecx, edx
    *(bytes<0>*)<sym> = t606;

    // 0x140f8273d: shr edi, 8
    *(bytes<0>*)<sym> = t607;

    // 0x140f8274a: and ebx, 0x3ff
    *(bytes<0>*)<sym> = t608;

    // 0x140f82750: cmp bx, di
    *(bytes<0>*)<sym> = t609;

    // 0x140f82757: movzx esi, sil
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x140f8275b: shl esi, 0xa
    *(bytes<0>*)<sym> = t612;

    // 0x140f8275e: or esi, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140f82760: movzx esi, si
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x140f82763: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t616;
    *(uint8_t*)0x7fff001fedde = t617;
    *(uint8_t*)0x7fff001feddd = t618;
    *(uint8_t*)0x7fff001feddc = t619;
    *(uint8_t*)0x7fff001feddb = t620;
    *(uint8_t*)0x7fff001fedda = t621;
    *(uint8_t*)0x7fff001fedd9 = t622;
    *(uint64_t*)0x7fff001fedd8 = v7398;

    // 0x140f82767: add esi, eax
    *(bytes<0>*)<sym> = t623;

    // 0x140f82769: and esi, edx
    *(bytes<0>*)<sym> = t624;

    // 0x140f8276b: shr eax, 0x14
    *(bytes<0>*)<sym> = t625;

    // 0x140f8276e: cmp esi, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x140f82774: shl eax, 0x14
    *(bytes<0>*)<sym> = t627;

    // 0x140f82777: or eax, esi
    *(bytes<0>*)<sym> = t628;

    // 0x140f827c0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7520;

    // 0x140f827f6: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t629;
    *(uint8_t*)0x7fff001fee46 = t630;
    *(uint8_t*)0x7fff001fee45 = t631;
    *(uint8_t*)0x7fff001fee44 = t632;
    *(uint8_t*)0x7fff001fee43 = t633;
    *(uint8_t*)0x7fff001fee42 = t634;
    *(uint8_t*)0x7fff001fee41 = t635;
    *(uint64_t*)0x7fff001fee40 = v7289;

    // 0x140f827fa: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v7611;

    // 0x140f8281a: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v5573;

    // 0x140f82829: and esi, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x140f8282b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t644;
    *(uint8_t*)0x7fff001fee0e = t645;
    *(uint8_t*)0x7fff001fee0d = t646;
    *(uint8_t*)0x7fff001fee0c = t647;
    *(uint8_t*)0x7fff001fee0b = t648;
    *(uint8_t*)0x7fff001fee0a = t649;
    *(uint8_t*)0x7fff001fee09 = t650;
    *(uint64_t*)0x7fff001fee08 = v7675;

    // 0x140f82875: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x9b;
    *(uint8_t*)0x7fff001fedee = 0x7d;
    *(uint8_t*)0x7fff001feded = 0x1a;
    *(uint8_t*)0x7fff001fedec = 0x85;
    *(uint8_t*)0x7fff001fedeb = 0x6c;
    *(uint8_t*)0x7fff001fedea = 0x50;
    *(uint8_t*)0x7fff001fede9 = 0x9d;
    *(uint64_t*)0x7fff001fede8 = v7747;

    // 0x140f828ac: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7825;

    // 0x140f828b3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
    *(uint64_t*)0x7fff001fee70 = v7849;

    // 0x140f8291f: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x42;
    *(uint8_t*)0x7fff001fee8e = 0x18;
    *(uint8_t*)0x7fff001fee8d = 0x8e;
    *(uint8_t*)0x7fff001fee8c = 0xc1;
    *(uint8_t*)0x7fff001fee8b = 0x47;
    *(uint8_t*)0x7fff001fee8a = 0x51;
    *(uint8_t*)0x7fff001fee89 = 0x21;
    *(uint64_t*)0x7fff001fee88 = v7956;

    // 0x140f82938: movzx edx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t658;

    // 0x140f829b7: mov qword ptr [r10 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t659;
    *(uint8_t*)0x7fff001fef2e = t660;
    *(uint8_t*)0x7fff001fef2d = t661;
    *(uint8_t*)0x7fff001fef2c = t662;
    *(uint8_t*)0x7fff001fef2b = t663;
    *(uint8_t*)0x7fff001fef2a = t664;
    *(uint8_t*)0x7fff001fef29 = t665;
    *(uint64_t*)0x7fff001fef28 = v8140;

    // 0x140f82a5b: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t666;
    *(uint8_t*)0x7fff001fef36 = t667;
    *(uint8_t*)0x7fff001fef35 = t668;
    *(uint8_t*)0x7fff001fef34 = t669;
    *(uint8_t*)0x7fff001fef33 = t670;
    *(uint8_t*)0x7fff001fef32 = t671;
    *(uint8_t*)0x7fff001fef31 = t672;
    *(uint64_t*)0x7fff001fef30 = v8353;

    // 0x140f82a8d: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x20;
    *(uint8_t*)0x7fff001fef46 = 0xfa;
    *(uint8_t*)0x7fff001fef45 = 0xaf;
    *(uint8_t*)0x7fff001fef44 = 0x2f;
    *(uint8_t*)0x7fff001fef43 = 0xfc;
    *(uint8_t*)0x7fff001fef42 = 0xf5;
    *(uint8_t*)0x7fff001fef41 = 0x83;
    *(uint64_t*)0x7fff001fef40 = v8406;

    // 0x140f82adf: mov qword ptr [r14 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = t673;
    *(uint8_t*)0x7fff001fef6e = t674;
    *(uint8_t*)0x7fff001fef6d = t675;
    *(uint8_t*)0x7fff001fef6c = t676;
    *(uint8_t*)0x7fff001fef6b = t677;
    *(uint8_t*)0x7fff001fef6a = t678;
    *(uint8_t*)0x7fff001fef69 = t679;
    *(uint64_t*)0x7fff001fef68 = v8492;

    // 0x140f82aed: lea eax, [rcx + 2]
    *(bytes<0>*)<sym> = t680;

    // 0x140f82af5: and eax, edx
    *(bytes<0>*)<sym> = t681;

    // 0x140f82b03: cmp eax, 2
    *(bytes<0>*)<sym> = t682;

    // 0x140f82b09: add edx, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x140f82b19: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t684;

    // 0x140f82b34: movzx ecx, cl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x140f82bc8: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t687;
    *(uint8_t*)0x7fff001fefb6 = t688;
    *(uint8_t*)0x7fff001fefb5 = t689;
    *(uint8_t*)0x7fff001fefb4 = t690;
    *(uint8_t*)0x7fff001fefb3 = t691;
    *(uint8_t*)0x7fff001fefb2 = t692;
    *(uint8_t*)0x7fff001fefb1 = t693;
    *(uint64_t*)0x7fff001fefb0 = v8797;

    // 0x140f82c35: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t694;
    *(uint8_t*)0x7fff001fefde = t695;
    *(uint8_t*)0x7fff001fefdd = t696;
    *(uint8_t*)0x7fff001fefdc = t697;
    *(uint8_t*)0x7fff001fefdb = t698;
    *(uint8_t*)0x7fff001fefda = t699;
    *(uint8_t*)0x7fff001fefd9 = t700;
    *(uint64_t*)0x7fff001fefd8 = v8906;

    // 0x14044f870: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14044f875;

    // 0x14044f87d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14044f881;

    // 0x42188ec1475121cf: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t701;
    *(uint8_t*)0x42188ec1475121cf = t701;

    // 0x42188ec1475121d1: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t702;
    *(uint8_t*)0x42188ec1475121cf = t702;

    // 0x42188ec1475121d3: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t703;
    *(uint8_t*)0x42188ec1475121cf = t703;

    // 0x42188ec1475121d5: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t704;
    *(uint8_t*)0x42188ec1475121cf = t704;

    // 0x42188ec1475121d7: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t705;
    *(uint8_t*)0x42188ec1475121cf = t705;

    // 0x42188ec1475121d9: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t706;
    *(uint8_t*)0x42188ec1475121cf = t706;

    // 0x42188ec1475121db: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t707;
    *(uint8_t*)0x42188ec1475121cf = t707;

    // 0x42188ec1475121dd: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t708;
    *(uint8_t*)0x42188ec1475121cf = t708;

    // 0x42188ec1475121df: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t709;
    *(uint8_t*)0x42188ec1475121cf = t709;

    // 0x42188ec1475121e1: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t710;
    *(uint8_t*)0x42188ec1475121cf = t710;

    // 0x42188ec1475121e3: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t711;
    *(uint8_t*)0x42188ec1475121cf = t711;

    // 0x42188ec1475121e5: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t712;
    *(uint8_t*)0x42188ec1475121cf = t712;

    // 0x42188ec1475121e7: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t713;
    *(uint8_t*)0x42188ec1475121cf = t713;

    // 0x42188ec1475121e9: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t714;
    *(uint8_t*)0x42188ec1475121cf = t714;

    // 0x42188ec1475121eb: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t715;
    *(uint8_t*)0x42188ec1475121cf = t715;

    // 0x42188ec1475121ed: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t716;
    *(uint8_t*)0x42188ec1475121cf = t716;

    // 0x42188ec1475121ef: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t717;
    *(uint8_t*)0x42188ec1475121cf = t717;

    // 0x42188ec1475121f1: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t718;
    *(uint8_t*)0x42188ec1475121cf = t718;

    // 0x42188ec1475121f3: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t719;
    *(uint8_t*)0x42188ec1475121cf = t719;

    // 0x42188ec1475121f5: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t720;
    *(uint8_t*)0x42188ec1475121cf = t720;

    // 0x42188ec1475121f7: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t721;
    *(uint8_t*)0x42188ec1475121cf = t721;

    // 0x42188ec1475121f9: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t722;
    *(uint8_t*)0x42188ec1475121cf = t722;

    // 0x42188ec1475121fb: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t723;
    *(uint8_t*)0x42188ec1475121cf = t723;

    // 0x42188ec1475121fd: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t724;
    *(uint8_t*)0x42188ec1475121cf = t724;

    // 0x42188ec1475121ff: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t725;
    *(uint8_t*)0x42188ec1475121cf = t725;

    // 0x42188ec147512201: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t726;
    *(uint8_t*)0x42188ec1475121cf = t726;

    // 0x42188ec147512203: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t727;
    *(uint8_t*)0x42188ec1475121cf = t727;

    // 0x42188ec147512205: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t728;
    *(uint8_t*)0x42188ec1475121cf = t728;

    // 0x42188ec147512207: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t729;
    *(uint8_t*)0x42188ec1475121cf = t729;

    // 0x42188ec147512209: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t730;
    *(uint8_t*)0x42188ec1475121cf = t730;

    // 0x42188ec14751220b: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t731;
    *(uint8_t*)0x42188ec1475121cf = t731;

    // 0x42188ec14751220d: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t732;
    *(uint8_t*)0x42188ec1475121cf = t732;

    // 0x42188ec14751220f: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t733;
    *(uint8_t*)0x42188ec1475121cf = t733;

    // 0x42188ec147512211: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t734;
    *(uint8_t*)0x42188ec1475121cf = t734;

    // 0x42188ec147512213: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t735;
    *(uint8_t*)0x42188ec1475121cf = t735;

    // 0x42188ec147512215: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t736;
    *(uint8_t*)0x42188ec1475121cf = t736;

    // 0x42188ec147512217: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t737;
    *(uint8_t*)0x42188ec1475121cf = t737;

    // 0x42188ec147512219: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t738;
    *(uint8_t*)0x42188ec1475121cf = t738;

    // 0x42188ec14751221b: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t739;
    *(uint8_t*)0x42188ec1475121cf = t739;

    // 0x42188ec14751221d: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t740;
    *(uint8_t*)0x42188ec1475121cf = t740;

    // 0x42188ec14751221f: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t741;
    *(uint8_t*)0x42188ec1475121cf = t741;

    // 0x42188ec147512221: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t742;
    *(uint8_t*)0x42188ec1475121cf = t742;

    // 0x42188ec147512223: add byte ptr [rax], al
    *(uint8_t*)0x42188ec1475121cf = t743;
    *(uint8_t*)0x42188ec1475121cf = t743;
```
