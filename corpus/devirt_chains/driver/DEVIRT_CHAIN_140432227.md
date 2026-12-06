# Devirtualized pseudocode — chain driver_140432227

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432227` |
| seed | `0xf70ea76ec950fe06` |
| insns_emulated | `3823` |
| expected_insns | `1238` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25600` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1172 |
| raw mem_writes | 6195 |
| stmts after lifting | 2402 |
| constant-only writes before fold | 1239 |
| constant-only writes after fold  | 1239 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25602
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
  t190 = (v7223 + v7215)
  t191 = (v5684 + v3725)
  t192 = (v7233 + v7189)
  t193 = (v7241 + v6773)
  t194 = (v7257 + v7271)
  t195 = zext<?>(v7310)
  t196 = zext<?>(v7319)
  t197 = zext<?>(v7409)
  t198 = zext<?>(v7417)
  t199 = concat(extract<63:16>(v7418), extract<15:0>(v7417))
  t200 = zext<?>(v7441)
  t201 = zext<?>(v7449)
  t202 = (v7457 * v7450)
  t203 = (v7463 * v7450)
  t204 = (v7459 - v7469)
  t205 = (v7471 * v5621)
  t206 = (v7469 + v7479)
  t207 = (v7465 - v7483)
  t208 = (v7491 * v7501)
  t209 = (v7479 + v7503)
  t210 = -(v7540)
  t211 = (v7560 - v7499)
  t212 = (v7499 + v7503)
  t213 = (v7562 - v7503)
  t214 = (v7570 + v7556)
  t215 = (v7572 - v7556)
  t216 = (v7636 * v7638)
  t217 = concat(0x0, ((v7657 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7663)
  t219 = (v7684 | v7501)
  t220 = (v7691 * v7638)
  t221 = (v7704 * v7702)
  t222 = (v7706 + v7640)
  t223 = (v7698 * v7634)
  t224 = (v7722 * v7638)
  t225 = (v7638 * v7702)
  t226 = (v7764 + v7718)
  t227 = (v7728 + v7718)
  t228 = (v7710 + v7788)
  t229 = (v7800 - v7788)
  t230 = (v7964 << 0x1f)
  t231 = (v7973 | v7966)
  t232 = zext<?>(v7983)
  t233 = (v7984 << 0x3e)
  t234 = (v7975 & v7993)
  t235 = (v7995 | v7986)
  t236 = (v8009 * v8002)
  t237 = (v8017 * v8015)
  t238 = (v8011 - v8023)
  t239 = (v8025 * v8033)
  t240 = -(v8023)
  t241 = (v8035 + v8023)
  t242 = (v8019 - v8047)
  t243 = (v8049 * v8057)
  t244 = (v8047 + v8059)
  t245 = (v8039 - v8035)
  t246 = (v8071 - v8059)
  t247 = (v8059 + v8035)
  t248 = (v8063 + v8097)
  t249 = (v8087 + v8097)
  t250 = -(v8109)
  t251 = (v8164 * v8033)
  t252 = (v8172 + v8162)
  t253 = -(v8176)
  t254 = (v8188 * v8057)
  t255 = (v8172 + v8190)
  t256 = (v8150 - v8194)
  t257 = (v8202 - v8178)
  t258 = (v8218 - v8194)
  t259 = (v8228 - v8194)
  t260 = (v8190 + v8238)
  t261 = (v8210 - v8238)
  t262 = (v8230 - v8238)
  t263 = (v8176 + v8242)
  t264 = (v8274 - v8242)
  t265 = (v8361 - v7900)
  t266 = (v8371 + v8363)
  t267 = (v8387 + v8381)
  t268 = (v8447 | v7664)
  t269 = (v8461 | v8057)
  t270 = zext<?>(v8502)
  t271 = zext<?>(v8507)
  t272 = (v8515 >> 0x1f)
  t273 = concat(0x0, ((v8535 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8543)
  t275 = (v8552 << 0x1f)
  t276 = (v8508 | v8554)
  t277 = (v8517 >> 0x3e)
  t278 = concat(extract<63:8>(v8544), ((v8580 == 1) ? 0x1 : 0x0))
  t279 = concat(0x0, (((v8535 == 1) ? 0x1 : 0x0) & ((v8580 == 1) ? 0x1 : 0x0)))
  t280 = concat(0x0, ((((v8535 == 1) ? 0x1 : 0x0) & ((v8580 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8568)))
  t281 = (v8561 & v8599)
  t282 = zext<?>(v8609)
  t283 = (v8610 << 0x3e)
  t284 = (v8601 | v8612)
  t285 = (v8626 * v8619)
  t286 = (v8632 * v8619)
  t287 = (v8628 + v8640)
  t288 = (v8648 * v8656)
  t289 = (v8634 + v8640)
  t290 = (v8662 - v8658)
  t291 = (v8670 * v8057)
  t292 = (v7909 + v8658)
  t293 = (v8690 - v8682)
  t294 = (v8692 - v8678)
  t295 = (v8710 + v8708)
  t296 = (v8640 + v3829)
  t297 = (v8724 - v8658)
  t298 = (v8732 - v8678)
  t299 = (v8740 - v8720)
  t300 = (v8682 + v8678)
  t301 = (v8760 + v8720)
  t302 = (v8776 + v8768)
  t303 = (v8815 * v8057)
  t304 = (v8807 + v8817)
  t305 = (v8817 + v7161)
  t306 = (v8849 + v8841)
  t307 = (v8859 * v8057)
  t308 = (v8861 + v3725)
  t309 = (v8881 + v8873)
  t310 = (v8914 * v3258)
  t311 = (v8920 + v8916)
  t312 = (v8922 * v8656)
  t313 = (v8916 - v8930)
  t314 = (v8942 + v8934)
  t315 = (v8944 + 0x511d2)
  t316 = (v8952 * v8057)
  t317 = (v8934 - v8960)
  t318 = (v8972 + v8964)
  t319 = (v8964 - v8982)
  t320 = (v8994 + v8986)
  t321 = (v9016 + v9008)
  t322 = (v9038 + v9030)
  t323 = (v8930 + v3282)
  t324 = (v9052 + v8960)
  t325 = (v9060 + v8982)
  t326 = (v9100 + v9092)
  t327 = (v9102 + v7281)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2056)
  t357 = extract<55:48>(v2056)
  t358 = extract<47:40>(v2056)
  t359 = extract<39:32>(v2056)
  t360 = extract<31:24>(v2056)
  t361 = extract<23:16>(v2056)
  t362 = extract<15:8>(v2056)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2055)
  t378 = extract<55:48>(v2055)
  t379 = extract<47:40>(v2055)
  t380 = extract<39:32>(v2055)
  t381 = extract<31:24>(v2055)
  t382 = extract<23:16>(v2055)
  t383 = extract<15:8>(v2055)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = extract<63:56>(v2403)
  t392 = extract<55:48>(v2403)
  t393 = extract<47:40>(v2403)
  t394 = extract<39:32>(v2403)
  t395 = extract<31:24>(v2403)
  t396 = extract<23:16>(v2403)
  t397 = extract<15:8>(v2403)
  t398 = extract<63:56>(v2059)
  t399 = extract<55:48>(v2059)
  t400 = extract<47:40>(v2059)
  t401 = extract<39:32>(v2059)
  t402 = extract<31:24>(v2059)
  t403 = extract<23:16>(v2059)
  t404 = extract<15:8>(v2059)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v3013)
  t413 = extract<55:48>(v3013)
  t414 = extract<47:40>(v3013)
  t415 = extract<39:32>(v3013)
  t416 = extract<31:24>(v3013)
  t417 = extract<23:16>(v3013)
  t418 = extract<15:8>(v3013)
  t419 = extract<63:56>(v3069)
  t420 = extract<55:48>(v3069)
  t421 = extract<47:40>(v3069)
  t422 = extract<39:32>(v3069)
  t423 = extract<31:24>(v3069)
  t424 = extract<23:16>(v3069)
  t425 = extract<15:8>(v3069)
  t426 = (v3236 - v3243)
  t427 = (extract<31:0>(v3255) & extract<31:0>(v3183))
  t428 = extract<63:56>(v3258)
  t429 = extract<55:48>(v3258)
  t430 = extract<47:40>(v3258)
  t431 = extract<39:32>(v3258)
  t432 = extract<31:24>(v3257)
  t433 = extract<23:16>(v3257)
  t434 = extract<15:8>(v3257)
  t435 = extract<63:56>(v3282)
  t436 = extract<55:48>(v3282)
  t437 = extract<47:40>(v3282)
  t438 = extract<39:32>(v3282)
  t439 = extract<31:24>(v3282)
  t440 = extract<23:16>(v3282)
  t441 = extract<15:8>(v3282)
  t442 = extract<63:56>(v3738)
  t443 = extract<55:48>(v3738)
  t444 = extract<47:40>(v3738)
  t445 = extract<39:32>(v3738)
  t446 = extract<31:24>(v3738)
  t447 = extract<23:16>(v3738)
  t448 = extract<15:8>(v3738)
  t449 = extract<63:56>(v3751)
  t450 = extract<55:48>(v3751)
  t451 = extract<47:40>(v3751)
  t452 = extract<39:32>(v3751)
  t453 = extract<31:24>(v3751)
  t454 = extract<23:16>(v3751)
  t455 = extract<15:8>(v3751)
  t456 = extract<63:56>(v3777)
  t457 = extract<55:48>(v3777)
  t458 = extract<47:40>(v3777)
  t459 = extract<39:32>(v3777)
  t460 = extract<31:24>(v3777)
  t461 = extract<23:16>(v3777)
  t462 = extract<15:8>(v3777)
  t463 = extract<63:56>(v3790)
  t464 = extract<55:48>(v3790)
  t465 = extract<47:40>(v3790)
  t466 = extract<39:32>(v3790)
  t467 = extract<31:24>(v3790)
  t468 = extract<23:16>(v3790)
  t469 = extract<15:8>(v3790)
  t470 = extract<63:56>(v3803)
  t471 = extract<55:48>(v3803)
  t472 = extract<47:40>(v3803)
  t473 = extract<39:32>(v3803)
  t474 = extract<31:24>(v3803)
  t475 = extract<23:16>(v3803)
  t476 = extract<15:8>(v3803)
  t477 = extract<63:56>(v3829)
  t478 = extract<55:48>(v3829)
  t479 = extract<47:40>(v3829)
  t480 = extract<39:32>(v3829)
  t481 = extract<31:24>(v3829)
  t482 = extract<23:16>(v3829)
  t483 = extract<15:8>(v3829)
  t484 = extract<63:56>(v3844)
  t485 = extract<55:48>(v3844)
  t486 = extract<47:40>(v3844)
  t487 = extract<39:32>(v3844)
  t488 = extract<31:24>(v3844)
  t489 = extract<23:16>(v3844)
  t490 = extract<15:8>(v3844)
  t491 = extract<63:56>(v5233)
  t492 = extract<55:48>(v5233)
  t493 = extract<47:40>(v5233)
  t494 = extract<39:32>(v5233)
  t495 = extract<31:24>(v5233)
  t496 = extract<23:16>(v5233)
  t497 = extract<15:8>(v5233)
  t498 = extract<63:56>(v5453)
  t499 = extract<55:48>(v5453)
  t500 = extract<47:40>(v5453)
  t501 = extract<39:32>(v5453)
  t502 = extract<31:24>(v5453)
  t503 = extract<23:16>(v5453)
  t504 = extract<15:8>(v5453)
  t505 = extract<63:56>(v5573)
  t506 = extract<55:48>(v5573)
  t507 = extract<47:40>(v5573)
  t508 = extract<39:32>(v5573)
  t509 = extract<31:24>(v5573)
  t510 = extract<23:16>(v5573)
  t511 = extract<15:8>(v5573)
  t512 = (((v5596 == 0) ? 0x1 : 0x0) & 0x1)
  t513 = zext<?>(v5619)
  t514 = extract<63:56>(v5621)
  t515 = extract<55:48>(v5621)
  t516 = extract<47:40>(v5621)
  t517 = extract<39:32>(v5621)
  t518 = extract<31:24>(v5620)
  t519 = extract<23:16>(v5620)
  t520 = extract<15:8>(v5620)
  t521 = extract<31:0>(v5640)
  t522 = (v5939 & 0x7fffffff)
  t523 = extract<31:0>((0x7ffffffd + v5640))
  t524 = (v5952 & 0x7fffffff)
  t525 = (v5944 - v5955)
  t526 = extract<31:0>(v5982)
  t527 = (v5989 & 0x7fffffff)
  t528 = extract<31:0>((v5982 + v5978))
  t529 = (v6000 - 0x1)
  t530 = (v6003 & 0x7fffffff)
  t531 = (v5992 - v6011)
  t532 = extract<31:0>((v5640 + v6051))
  t533 = (v6053 & 0x7fffffff)
  t534 = extract<63:56>(v6089)
  t535 = extract<55:48>(v6089)
  t536 = extract<47:40>(v6089)
  t537 = extract<39:32>(v6089)
  t538 = extract<31:24>(v6088)
  t539 = extract<23:16>(v6088)
  t540 = extract<15:8>(v6088)
  t541 = (v6088 - 0x7ffffffe)
  t542 = (extract<31:0>(v5982) + extract<31:0>(v6122))
  t543 = (v6124 & 0x7fffffff)
  t544 = (v6124 + 0x7fffffff)
  t545 = extract<63:56>(v6150)
  t546 = extract<55:48>(v6150)
  t547 = extract<47:40>(v6150)
  t548 = extract<39:32>(v6150)
  t549 = extract<31:24>(v6149)
  t550 = extract<23:16>(v6149)
  t551 = extract<15:8>(v6149)
  t552 = ~(v6149)
  t553 = (v6171 & 0x7fffffff)
  t554 = ((((v6179 == 0) ? 0x1 : 0x0) | (((v6116 == 1) ? 0x1 : 0x0) & ((v6138 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5932) + 0x3))
  t555 = extract<31:0>(v6079)
  t556 = extract<31:0>(v6209)
  t557 = zext<?>(v6320)
  t558 = (v6321 & 0x1)
  t559 = extract<63:56>(v6325)
  t560 = extract<55:48>(v6325)
  t561 = extract<47:40>(v6325)
  t562 = extract<39:32>(v6325)
  t563 = extract<31:24>(v6324)
  t564 = extract<23:16>(v6324)
  t565 = extract<15:8>(v6324)
  t566 = extract<63:56>(v6568)
  t567 = extract<55:48>(v6568)
  t568 = extract<47:40>(v6568)
  t569 = extract<39:32>(v6568)
  t570 = extract<31:24>(v6568)
  t571 = extract<23:16>(v6568)
  t572 = extract<15:8>(v6568)
  t573 = extract<63:56>(v7281)
  t574 = extract<55:48>(v7281)
  t575 = extract<47:40>(v7281)
  t576 = extract<39:32>(v7281)
  t577 = extract<31:24>(v7281)
  t578 = extract<23:16>(v7281)
  t579 = extract<15:8>(v7281)
  t580 = (extract<31:0>(v7308) * 0xaffdd6c7)
  t581 = (v7310 & 0xfffff)
  t582 = (v7310 >> 0x14)
  t583 = (extract<31:0>(v7433) << 0x14)
  t584 = (v7441 | v7409)
  t585 = extract<63:56>(v7289)
  t586 = extract<55:48>(v7289)
  t587 = extract<47:40>(v7289)
  t588 = extract<39:32>(v7289)
  t589 = extract<31:24>(v7289)
  t590 = extract<23:16>(v7289)
  t591 = extract<15:8>(v7289)
  t592 = extract<63:56>(v7600)
  t593 = extract<55:48>(v7600)
  t594 = extract<47:40>(v7600)
  t595 = extract<39:32>(v7600)
  t596 = extract<31:24>(v7600)
  t597 = extract<23:16>(v7600)
  t598 = extract<15:8>(v7600)
  t599 = (extract<31:0>(v7661) & extract<31:0>(v7659))
  t600 = extract<63:56>(v7664)
  t601 = extract<55:48>(v7664)
  t602 = extract<47:40>(v7664)
  t603 = extract<39:32>(v7664)
  t604 = extract<31:24>(v7663)
  t605 = extract<23:16>(v7663)
  t606 = extract<15:8>(v7663)
  t607 = extract<63:56>(v7838)
  t608 = extract<55:48>(v7838)
  t609 = extract<47:40>(v7838)
  t610 = extract<39:32>(v7838)
  t611 = extract<31:24>(v7838)
  t612 = extract<23:16>(v7838)
  t613 = extract<15:8>(v7838)
  t614 = zext<?>(v7982)
  t615 = extract<63:56>(v8129)
  t616 = extract<55:48>(v8129)
  t617 = extract<47:40>(v8129)
  t618 = extract<39:32>(v8129)
  t619 = extract<31:24>(v8129)
  t620 = extract<23:16>(v8129)
  t621 = extract<15:8>(v8129)
  t622 = extract<63:56>(v8342)
  t623 = extract<55:48>(v8342)
  t624 = extract<47:40>(v8342)
  t625 = extract<39:32>(v8342)
  t626 = extract<31:24>(v8342)
  t627 = extract<23:16>(v8342)
  t628 = extract<15:8>(v8342)
  t629 = extract<63:56>(v8395)
  t630 = extract<55:48>(v8395)
  t631 = extract<47:40>(v8395)
  t632 = extract<39:32>(v8395)
  t633 = extract<31:24>(v8395)
  t634 = extract<23:16>(v8395)
  t635 = extract<15:8>(v8395)
  t636 = extract<31:0>((0x2 + v8500))
  t637 = (v8502 & 0x7fffffff)
  t638 = (v8507 - 0x2)
  t639 = (extract<31:0>(v8519) + extract<31:0>(v8541))
  t640 = (v8543 & 0x7fffffff)
  t641 = ((((v8535 == 1) ? 0x1 : 0x0) & ((v8580 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8568))
  t642 = zext<?>(v8608)
  t643 = extract<63:56>(v8786)
  t644 = extract<55:48>(v8786)
  t645 = extract<47:40>(v8786)
  t646 = extract<39:32>(v8786)
  t647 = extract<31:24>(v8786)
  t648 = extract<23:16>(v8786)
  t649 = extract<15:8>(v8786)
  t650 = extract<63:56>(v8895)
  t651 = extract<55:48>(v8895)
  t652 = extract<47:40>(v8895)
  t653 = extract<39:32>(v8895)
  t654 = extract<31:24>(v8895)
  t655 = extract<23:16>(v8895)
  t656 = extract<15:8>(v8895)
  t657 = extract<7:0>(v9178)
  t658 = (0x2 * extract<7:0>(v9178))
  t659 = (0x3 * extract<7:0>(v9178))
  t660 = (0x4 * extract<7:0>(v9178))
  t661 = (0x5 * extract<7:0>(v9178))
  t662 = (0x6 * extract<7:0>(v9178))
  t663 = (0x7 * extract<7:0>(v9178))
  t664 = (0x8 * extract<7:0>(v9178))
  t665 = (0x9 * extract<7:0>(v9178))
  t666 = (0xa * extract<7:0>(v9178))
  t667 = (0xb * extract<7:0>(v9178))
  t668 = (0xc * extract<7:0>(v9178))
  t669 = (0xd * extract<7:0>(v9178))
  t670 = (0xe * extract<7:0>(v9178))
  t671 = (0xf * extract<7:0>(v9178))
  t672 = (0x10 * extract<7:0>(v9178))
  t673 = (0x11 * extract<7:0>(v9178))
  t674 = (0x12 * extract<7:0>(v9178))
  t675 = (0x13 * extract<7:0>(v9178))
  t676 = (0x14 * extract<7:0>(v9178))
  t677 = (0x15 * extract<7:0>(v9178))
  t678 = (0x16 * extract<7:0>(v9178))
  t679 = (0x17 * extract<7:0>(v9178))
  t680 = (0x18 * extract<7:0>(v9178))
  t681 = (0x19 * extract<7:0>(v9178))
  t682 = (0x1a * extract<7:0>(v9178))
  t683 = (0x1b * extract<7:0>(v9178))
  t684 = (0x1c * extract<7:0>(v9178))
  t685 = (0x1d * extract<7:0>(v9178))
  t686 = (0x1e * extract<7:0>(v9178))
  t687 = (0x1f * extract<7:0>(v9178))
  t688 = (0x20 * extract<7:0>(v9178))
  t689 = (0x21 * extract<7:0>(v9178))
  t690 = (0x22 * extract<7:0>(v9178))
  t691 = (0x23 * extract<7:0>(v9178))
  t692 = (0x24 * extract<7:0>(v9178))
  t693 = (0x25 * extract<7:0>(v9178))
  t694 = (0x26 * extract<7:0>(v9178))
  t695 = (0x27 * extract<7:0>(v9178))
  t696 = (0x28 * extract<7:0>(v9178))
  t697 = (0x29 * extract<7:0>(v9178))
  t698 = (0x2a * extract<7:0>(v9178))
  t699 = (0x2b * extract<7:0>(v9178))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f8bf23: mov rax, qword ptr [r12]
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

    // 0x140f81a1e: add r9, rdi
    r9 = v2940;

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

    // 0x140f81bc9: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140f81bd1: mov rsi, r8
    rsi = v3499;

    // 0x140f81be2: mov rax, rsi
    rax = v3503;

    // 0x140f81be8: mov rcx, rax
    rcx = v3514;

    // 0x140f81beb: add r10, rdi
    r10 = v3493;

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

    // 0x140f82037: add rax, r13
    rax = v4641;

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
    rcx = v7207;

    // 0x140f826e7: add rax, rcx
    rax = t190;

    // 0x140f826ea: add r14, qword ptr [rbp - 0xb0]
    r14 = t191;

    // 0x140f826f1: add r14, rdi
    r14 = t192;

    // 0x140f826f4: add r14, rdx
    r14 = t193;

    // 0x140f826f7: add r14, r12
    r14 = v7249;

    // 0x140f826fe: mov r11, r10
    r11 = v7143;

    // 0x140f8270b: add r14, rcx
    r14 = t194;

    // 0x140f8270e: add r14, rax
    r14 = v7273;

    // 0x140f82711: mov r10, r14
    r10 = v7281;

    // 0x140f82718: mov rax, qword ptr [rbp - 0x98]
    rax = v5453;

    // 0x140f8271f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5233;

    // 0x140f82727: mov r8, qword ptr [rbp - 0x60]
    r8 = v3738;

    // 0x140f8272b: imul eax, r8d, 0xaffdd6c7
    rax = t195;

    // 0x140f82737: mov ecx, eax
    rcx = t195;

    // 0x140f82739: and ecx, edx
    rcx = t196;

    // 0x140f82767: add esi, eax
    rsi = t195;

    // 0x140f82769: and esi, edx
    rsi = t197;

    // 0x140f8276b: shr eax, 0x14
    rax = t198;

    // 0x140f82770: adc ax, 0
    rax = t199;

    // 0x140f82774: shl eax, 0x14
    rax = t200;

    // 0x140f82777: or eax, esi
    rax = t201;

    // 0x140f82783: imul rcx, rax
    rcx = t202;

    // 0x140f82791: imul rdx, rax
    rdx = t203;

    // 0x140f82795: mov rax, qword ptr [rbp - 0x68]
    rax = v3777;

    // 0x140f82799: sub rcx, rax
    rcx = t204;

    // 0x140f8279c: imul rcx, qword ptr [rbp - 0x20]
    rcx = t205;

    // 0x140f827a1: add rax, rcx
    rax = t206;

    // 0x140f827a4: sub rdx, rax
    rdx = t207;

    // 0x140f827a7: mov rdi, rax
    rdi = v7483;

    // 0x140f827aa: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6325;

    // 0x140f827ae: imul rdx, rbx
    rdx = t208;

    // 0x140f827b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6644;

    // 0x140f827b6: or rsi, qword ptr [rbp - 0x10]
    rsi = v6578;

    // 0x140f827ba: mov rax, rsi
    rax = v7509;

    // 0x140f827bd: mov r14, rsi
    r14 = v7509;

    // 0x140f827c4: mov r13, qword ptr [rbp - 0x30]
    r13 = v6991;

    // 0x140f827c8: or rax, r13
    rax = v7516;

    // 0x140f827cb: add rcx, rdx
    rcx = t209;

    // 0x140f827ce: neg rcx
    rcx = t210;

    // 0x140f827d1: imul rcx, rax
    rcx = v7548;

    // 0x140f827d5: mov rsi, r8
    rsi = v7308;

    // 0x140f827d8: sub rsi, rdi
    rsi = t211;

    // 0x140f827db: lea rax, [rdi + rdx]
    rax = t212;

    // 0x140f827df: sub rsi, rdx
    rsi = t213;

    // 0x140f827e2: add rax, rcx
    rax = t214;

    // 0x140f827e5: sub rsi, rcx
    rsi = t215;

    // 0x140f827ec: add rsi, rax
    rsi = v7580;

    // 0x140f827ef: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140f827ff: mov r10, r12
    r10 = v7608;

    // 0x140f82810: mov r15, qword ptr [rbp - 0x48]
    r15 = v3751;

    // 0x140f82814: imul rdi, r15
    rdi = t216;

    // 0x140f82822: sete cl
    rcx = t217;

    // 0x140f82825: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5495;

    // 0x140f82829: and esi, ecx
    rsi = t218;

    // 0x140f8282f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3327;

    // 0x140f82836: or rdx, rsi
    rdx = v7664;

    // 0x140f82839: or rdx, rbx
    rdx = t219;

    // 0x140f8283c: imul rdx, r15
    rdx = t220;

    // 0x140f8284a: mov rcx, rdx
    rcx = v7698;

    // 0x140f8284d: imul rcx, rsi
    rcx = t221;

    // 0x140f82851: add rcx, rdi
    rcx = t222;

    // 0x140f82854: imul rdx, rax
    rdx = t223;

    // 0x140f8285c: imul r8, r15
    r8 = t224;

    // 0x140f82860: imul r15, rsi
    r15 = t225;

    // 0x140f8286e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x140f82886: add r8, rax
    r8 = v7724;

    // 0x140f82889: add r8, rdx
    r8 = t226;

    // 0x140f8288c: add r15, rdx
    r15 = t227;

    // 0x140f8288f: imul r8, r14
    r8 = v7772;

    // 0x140f82893: add rcx, r8
    rcx = t228;

    // 0x140f82896: mov rdx, r15
    rdx = v7780;

    // 0x140f82899: sub rdx, r8
    rdx = t229;

    // 0x140f8289c: mov rdi, r11
    rdi = v7269;

    // 0x140f8289f: mov r14, r11
    r14 = v7269;

    // 0x140f828a2: or rdi, r13
    rdi = v7531;

    // 0x140f828a9: mov r9, rdi
    r9 = v7814;

    // 0x140f828b0: add rdx, rcx
    rdx = v7792;

    // 0x140f828c5: mov r8, rsi
    r8 = v7734;

    // 0x140f828c8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3764;

    // 0x140f82915: or r15, r11
    r15 = v7927;

    // 0x140f82918: imul rsi, r15
    rsi = v7880;

    // 0x140f82923: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6150;

    // 0x140f8292a: shl rcx, 0x1f
    rcx = t230;

    // 0x140f8292e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6089;

    // 0x140f82935: or rsi, rcx
    rsi = t231;

    // 0x140f82938: movzx edx, byte ptr [rbp - 1]
    rdx = t232;

    // 0x140f8293c: shl rdx, 0x3e
    rdx = t233;

    // 0x140f8294a: and rsi, rcx
    rsi = t234;

    // 0x140f8294d: or rsi, rdx
    rsi = t235;

    // 0x140f8295a: imul rdx, rsi
    rdx = t236;

    // 0x140f8295e: mov rcx, rsi
    rcx = v8002;

    // 0x140f8296b: imul rsi, rcx
    rsi = t237;

    // 0x140f8296f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3790;

    // 0x140f82976: sub rdx, rcx
    rdx = t238;

    // 0x140f82979: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5621;

    // 0x140f8297d: imul rdx, rdi
    rdx = t239;

    // 0x140f82981: sub rax, rcx
    rax = t240;

    // 0x140f82984: lea r8, [rdx + rcx]
    r8 = t241;

    // 0x140f82988: sub rsi, r8
    rsi = t242;

    // 0x140f8298b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6325;

    // 0x140f8298f: imul rsi, rbx
    rsi = t243;

    // 0x140f82993: add r8, rsi
    r8 = t244;

    // 0x140f82996: sub rax, rdx
    rax = t245;

    // 0x140f82999: sub rax, rsi
    rax = t246;

    // 0x140f8299c: add rsi, rdx
    rsi = t247;

    // 0x140f8299f: mov r11, qword ptr [rbp - 0x68]
    r11 = v7509;

    // 0x140f829a3: imul rax, r11
    rax = v8079;

    // 0x140f829a7: add r8, rax
    r8 = t248;

    // 0x140f829aa: add rsi, rax
    rsi = t249;

    // 0x140f829ad: neg rsi
    rsi = t250;

    // 0x140f829b4: add rsi, r8
    rsi = v8101;

    // 0x140f829da: mov r9, qword ptr [rbp - 0x70]
    r9 = v3578;

    // 0x140f829e2: mov r8, qword ptr [rbp - 0x80]
    r8 = v4111;

    // 0x140f829e9: imul rdx, rdi
    rdx = t251;

    // 0x140f829ed: lea rsi, [rdx + r8]
    rsi = t252;

    // 0x140f829f1: mov rdi, r8
    rdi = v8162;

    // 0x140f829f4: sub r9, rsi
    r9 = t253;

    // 0x140f829f7: mov r8, r9
    r8 = v8180;

    // 0x140f829fa: imul r8, rbx
    r8 = t254;

    // 0x140f829fe: add rdx, r8
    rdx = t255;

    // 0x140f82a01: sub rax, rdx
    rax = t256;

    // 0x140f82a04: sub rax, rdi
    rax = t257;

    // 0x140f82a07: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4622;

    // 0x140f82a0e: sub rdi, rdx
    rdi = t258;

    // 0x140f82a11: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5113;

    // 0x140f82a18: sub rcx, rdx
    rcx = t259;

    // 0x140f82a1b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8220;

    // 0x140f82a20: add r8, rdi
    r8 = t260;

    // 0x140f82a23: sub rax, rdi
    rax = t261;

    // 0x140f82a26: sub rcx, rdi
    rcx = t262;

    // 0x140f82a29: add rsi, r8
    rsi = t263;

    // 0x140f82a2c: mov rdx, r9
    rdx = v8180;

    // 0x140f82a2f: sub rdx, r8
    rdx = t264;

    // 0x140f82a32: mov r8, qword ptr [rbp - 0x18]
    r8 = v6644;

    // 0x140f82a3a: add rsi, rax
    rsi = v8266;

    // 0x140f82a3d: sub rcx, rax
    rcx = v8258;

    // 0x140f82a40: sub rdx, rax
    rdx = v8276;

    // 0x140f82a43: mov r9, qword ptr [rbp - 0x30]
    r9 = v6991;

    // 0x140f82a4b: add rsi, rcx
    rsi = v8290;

    // 0x140f82a4e: sub rdx, rcx
    rdx = v8306;

    // 0x140f82a51: mov rdi, r14
    rdi = v7812;

    // 0x140f82a58: add rdx, rsi
    rdx = v8320;

    // 0x140f82a62: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3803;

    // 0x140f82a69: sub rcx, r12
    rcx = t265;

    // 0x140f82a76: add rax, rcx
    rax = t266;

    // 0x140f82a79: imul rax, r15
    rax = v8373;

    // 0x140f82a8a: add rdx, rax
    rdx = t267;

    // 0x140f82a94: mov r14, r10
    r14 = v7632;

    // 0x140f82aa1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7388;

    // 0x140f82ab7: add rcx, qword ptr [rbp - 0x108]
    rcx = v3816;

    // 0x140f82abe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3327;

    // 0x140f82ac5: or rdx, r11
    rdx = v8095;

    // 0x140f82ac8: or rdx, r9
    rdx = v8440;

    // 0x140f82acb: or rdx, qword ptr [rbp - 0x28]
    rdx = t268;

    // 0x140f82acf: or rdx, rdi
    rdx = v8454;

    // 0x140f82ad2: mov r10, rdi
    r10 = v8336;

    // 0x140f82ad5: or rdx, rbx
    rdx = t269;

    // 0x140f82adc: add rdx, rax
    rdx = v8420;

    // 0x140f82ae6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5453;

    // 0x140f82aed: lea eax, [rcx + 2]
    rax = t270;

    // 0x140f82af5: and eax, edx
    rax = t271;

    // 0x140f82af7: mov rdx, rcx
    rdx = v8500;

    // 0x140f82afa: mov rdi, rcx
    rdi = v8500;

    // 0x140f82afd: shr rdx, 0x1f
    rdx = t272;

    // 0x140f82b06: setb cl
    rcx = t273;

    // 0x140f82b09: add edx, ecx
    rdx = t274;

    // 0x140f82b0b: mov rsi, rdx
    rsi = v8544;

    // 0x140f82b0e: shl rsi, 0x1f
    rsi = t275;

    // 0x140f82b12: or rax, rsi
    rax = t276;

    // 0x140f82b15: shr rdi, 0x3e
    rdi = t277;

    // 0x140f82b1f: sete dl
    rdx = t278;

    // 0x140f82b22: and cl, dl
    rcx = t279;

    // 0x140f82b24: add cl, dil
    rcx = t280;

    // 0x140f82b31: and rax, rdx
    rax = t281;

    // 0x140f82b34: movzx ecx, cl
    rcx = t282;

    // 0x140f82b37: shl rcx, 0x3e
    rcx = t283;

    // 0x140f82b3b: or rax, rcx
    rax = t284;

    // 0x140f82b48: imul rcx, rax
    rcx = t285;

    // 0x140f82b56: imul rdx, rax
    rdx = t286;

    // 0x140f82b67: add rcx, rax
    rcx = t287;

    // 0x140f82b6a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5621;

    // 0x140f82b6e: imul rcx, r15
    rcx = t288;

    // 0x140f82b72: add rdx, rax
    rdx = t289;

    // 0x140f82b75: sub rdx, rcx
    rdx = t290;

    // 0x140f82b78: imul rdx, rbx
    rdx = t291;

    // 0x140f82b7c: add r13, rcx
    r13 = t292;

    // 0x140f82b7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7736;

    // 0x140f82b83: sub rsi, r13
    rsi = t293;

    // 0x140f82b86: sub rsi, rdx
    rsi = t294;

    // 0x140f82b89: mov rdi, rsi
    rdi = v8700;

    // 0x140f82b96: add rsi, rdi
    rsi = t295;

    // 0x140f82b99: imul rsi, r11
    rsi = v8712;

    // 0x140f82b9d: add rax, qword ptr [rbp - 0xa0]
    rax = t296;

    // 0x140f82ba4: sub rax, rcx
    rax = t297;

    // 0x140f82ba7: sub rax, rdx
    rax = t298;

    // 0x140f82baa: sub rax, rsi
    rax = t299;

    // 0x140f82bb2: add r13, rdx
    r13 = t300;

    // 0x140f82bb5: add r13, rsi
    r13 = t301;

    // 0x140f82bc2: add rcx, r13
    rcx = t302;

    // 0x140f82bc5: add rcx, rax
    rcx = v8778;

    // 0x140f82bea: imul rcx, rbx
    rcx = t303;

    // 0x140f82bee: add rax, rcx
    rax = t304;

    // 0x140f82bf1: add rcx, qword ptr [rbp - 0x40]
    rcx = t305;

    // 0x140f82bf9: sub rcx, rax
    rcx = v8829;

    // 0x140f82c06: add rdx, rcx
    rdx = t306;

    // 0x140f82c13: imul rcx, rbx
    rcx = t307;

    // 0x140f82c17: add rcx, qword ptr [rbp - 0xb0]
    rcx = t308;

    // 0x140f82c1e: add rcx, rax
    rcx = v8865;

    // 0x140f82c2b: add rax, rcx
    rax = t309;

    // 0x140f82c32: add rax, rdx
    rax = v8883;

    // 0x140f82c46: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t310;

    // 0x140f82c58: add rax, rcx
    rax = t311;

    // 0x140f82c5b: imul rax, r15
    rax = t312;

    // 0x140f82c5f: sub rcx, rax
    rcx = t313;

    // 0x140f82c6c: add rdx, rcx
    rdx = t314;

    // 0x140f82c6f: add rdx, 0x511d2
    rdx = t315;

    // 0x140f82c76: imul rdx, rbx
    rdx = t316;

    // 0x140f82c7a: sub rcx, rdx
    rcx = t317;

    // 0x140f82c87: add rsi, rcx
    rsi = t318;

    // 0x140f82c8a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8974;

    // 0x140f82c8f: sub rcx, rsi
    rcx = t319;

    // 0x140f82c9c: add rdi, rcx
    rdi = t320;

    // 0x140f82ca3: sub rcx, rdi
    rcx = v8986;

    // 0x140f82cb0: add r8, rcx
    r8 = t321;

    // 0x140f82cb7: sub rcx, r8
    rcx = v9008;

    // 0x140f82cc4: add r9, rcx
    r9 = t322;

    // 0x140f82ccb: add rax, qword ptr [rbp - 0x110]
    rax = t323;

    // 0x140f82cd2: add rax, rdx
    rax = t324;

    // 0x140f82cd5: add rax, rsi
    rax = t325;

    // 0x140f82cd8: add rax, rdi
    rax = v9068;

    // 0x140f82cdb: add rax, r8
    rax = v9076;

    // 0x140f82cde: add rax, r9
    rax = v9084;

    // 0x140f82ceb: add rcx, rax
    rcx = t326;

    // 0x140f82cee: add rcx, qword ptr [rbp - 0x50]
    rcx = t327;

    // 0x140f82cf2: mov r12, r14
    r12 = v8414;

    // 0x140f82cfc: pop rbp
    rbp = v2057;

    // 0x140469443: mov rsp, r12
    rsp = v9118;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7600;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7838;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7945;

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
    r9 = v8129;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8342;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8395;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8481;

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
    rdx = v8786;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140469453: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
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
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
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
    *(uint8_t*)0x7fff001feecf = t349;
    *(uint8_t*)0x7fff001feece = t350;
    *(uint8_t*)0x7fff001feecd = t351;
    *(uint8_t*)0x7fff001feecc = t352;
    *(uint8_t*)0x7fff001feecb = t353;
    *(uint8_t*)0x7fff001feeca = t354;
    *(uint8_t*)0x7fff001feec9 = t355;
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
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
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
    *(uint8_t*)0x7fff001fef2f = t363;
    *(uint8_t*)0x7fff001fef2e = t364;
    *(uint8_t*)0x7fff001fef2d = t365;
    *(uint8_t*)0x7fff001fef2c = t366;
    *(uint8_t*)0x7fff001fef2b = t367;
    *(uint8_t*)0x7fff001fef2a = t368;
    *(uint8_t*)0x7fff001fef29 = t369;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t370;
    *(uint8_t*)0x7fff001fef3e = t371;
    *(uint8_t*)0x7fff001fef3d = t372;
    *(uint8_t*)0x7fff001fef3c = t373;
    *(uint8_t*)0x7fff001fef3b = t374;
    *(uint8_t*)0x7fff001fef3a = t375;
    *(uint8_t*)0x7fff001fef39 = t376;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef97 = t391;
    *(uint8_t*)0x7fff001fef96 = t392;
    *(uint8_t*)0x7fff001fef95 = t393;
    *(uint8_t*)0x7fff001fef94 = t394;
    *(uint8_t*)0x7fff001fef93 = t395;
    *(uint8_t*)0x7fff001fef92 = t396;
    *(uint8_t*)0x7fff001fef91 = t397;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t398;
    *(uint8_t*)0x7fff001fef9e = t399;
    *(uint8_t*)0x7fff001fef9d = t400;
    *(uint8_t*)0x7fff001fef9c = t401;
    *(uint8_t*)0x7fff001fef9b = t402;
    *(uint8_t*)0x7fff001fef9a = t403;
    *(uint8_t*)0x7fff001fef99 = t404;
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
    *(uint8_t*)0x7fff001fefb7 = t405;
    *(uint8_t*)0x7fff001fefb6 = t406;
    *(uint8_t*)0x7fff001fefb5 = t407;
    *(uint8_t*)0x7fff001fefb4 = t408;
    *(uint8_t*)0x7fff001fefb3 = t409;
    *(uint8_t*)0x7fff001fefb2 = t410;
    *(uint8_t*)0x7fff001fefb1 = t411;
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

    // 0x14043223e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f8bf34: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f8bf45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f81946: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f81995: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfd8a577420613801;

    // 0x140f81998: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140f819a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfd8a577420613802;

    // 0x140f819bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x34571f5df9ad2156;

    // 0x140f819c6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x140f819dc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x34571f5df9ad2155;

    // 0x140f819e8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x140f81a77: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x140f81a9d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v3069;

    // 0x140f81af0: cmp r10, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x140f81afc: and edi, esi
    *(bytes<0>*)<sym> = t427;

    // 0x140f81afe: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t428;
    *(uint8_t*)0x7fff001fed7e = t429;
    *(uint8_t*)0x7fff001fed7d = t430;
    *(uint8_t*)0x7fff001fed7c = t431;
    *(uint8_t*)0x7fff001fed7b = t432;
    *(uint8_t*)0x7fff001fed7a = t433;
    *(uint8_t*)0x7fff001fed79 = t434;
    *(uint64_t*)0x7fff001fed78 = v3258;

    // 0x140f81b1b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t435;
    *(uint8_t*)0x7fff001fed26 = t436;
    *(uint8_t*)0x7fff001fed25 = t437;
    *(uint8_t*)0x7fff001fed24 = t438;
    *(uint8_t*)0x7fff001fed23 = t439;
    *(uint8_t*)0x7fff001fed22 = t440;
    *(uint8_t*)0x7fff001fed21 = t441;
    *(uint64_t*)0x7fff001fed20 = v3282;

    // 0x140f81b3b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x3c1b6772fc192afb;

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
    *(bytes<0>*)<sym> = 0x3c1b6772fc192afc;

    // 0x140f81b58: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x69;
    *(uint8_t*)0x7fff001fedbe = 0x91;
    *(uint8_t*)0x7fff001fedbd = 0x5a;
    *(uint8_t*)0x7fff001fedbc = 0x5b;
    *(uint8_t*)0x7fff001fedbb = 0xf5;
    *(uint8_t*)0x7fff001fedba = 0xe6;
    *(uint8_t*)0x7fff001fedb9 = 0xcf;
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
    *(uint8_t*)0x7fff001fedd7 = t442;
    *(uint8_t*)0x7fff001fedd6 = t443;
    *(uint8_t*)0x7fff001fedd5 = t444;
    *(uint8_t*)0x7fff001fedd4 = t445;
    *(uint8_t*)0x7fff001fedd3 = t446;
    *(uint8_t*)0x7fff001fedd2 = t447;
    *(uint8_t*)0x7fff001fedd1 = t448;
    *(uint64_t*)0x7fff001fedd0 = v3738;

    // 0x140f81c8f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t449;
    *(uint8_t*)0x7fff001fedee = t450;
    *(uint8_t*)0x7fff001feded = t451;
    *(uint8_t*)0x7fff001fedec = t452;
    *(uint8_t*)0x7fff001fedeb = t453;
    *(uint8_t*)0x7fff001fedea = t454;
    *(uint8_t*)0x7fff001fede9 = t455;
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
    *(uint8_t*)0x7fff001fedcf = t456;
    *(uint8_t*)0x7fff001fedce = t457;
    *(uint8_t*)0x7fff001fedcd = t458;
    *(uint8_t*)0x7fff001fedcc = t459;
    *(uint8_t*)0x7fff001fedcb = t460;
    *(uint8_t*)0x7fff001fedca = t461;
    *(uint8_t*)0x7fff001fedc9 = t462;
    *(uint64_t*)0x7fff001fedc8 = v3777;

    // 0x140f81cb3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t463;
    *(uint8_t*)0x7fff001fed8e = t464;
    *(uint8_t*)0x7fff001fed8d = t465;
    *(uint8_t*)0x7fff001fed8c = t466;
    *(uint8_t*)0x7fff001fed8b = t467;
    *(uint8_t*)0x7fff001fed8a = t468;
    *(uint8_t*)0x7fff001fed89 = t469;
    *(uint64_t*)0x7fff001fed88 = v3790;

    // 0x140f81cc2: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t470;
    *(uint8_t*)0x7fff001fed36 = t471;
    *(uint8_t*)0x7fff001fed35 = t472;
    *(uint8_t*)0x7fff001fed34 = t473;
    *(uint8_t*)0x7fff001fed33 = t474;
    *(uint8_t*)0x7fff001fed32 = t475;
    *(uint8_t*)0x7fff001fed31 = t476;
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
    *(uint8_t*)0x7fff001fed97 = t477;
    *(uint8_t*)0x7fff001fed96 = t478;
    *(uint8_t*)0x7fff001fed95 = t479;
    *(uint8_t*)0x7fff001fed94 = t480;
    *(uint8_t*)0x7fff001fed93 = t481;
    *(uint8_t*)0x7fff001fed92 = t482;
    *(uint8_t*)0x7fff001fed91 = t483;
    *(uint64_t*)0x7fff001fed90 = v3829;

    // 0x140f81cf5: mov qword ptr [rdi + r9], r14
    *(uint8_t*)0x7fff001ff027 = t484;
    *(uint8_t*)0x7fff001ff026 = t485;
    *(uint8_t*)0x7fff001ff025 = t486;
    *(uint8_t*)0x7fff001ff024 = t487;
    *(uint8_t*)0x7fff001ff023 = t488;
    *(uint8_t*)0x7fff001ff022 = t489;
    *(uint8_t*)0x7fff001ff021 = t490;
    *(uint64_t*)0x7fff001ff020 = v3844;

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
    *(uint8_t*)0x7fff001feddf = t491;
    *(uint8_t*)0x7fff001fedde = t492;
    *(uint8_t*)0x7fff001feddd = t493;
    *(uint8_t*)0x7fff001feddc = t494;
    *(uint8_t*)0x7fff001feddb = t495;
    *(uint8_t*)0x7fff001fedda = t496;
    *(uint8_t*)0x7fff001fedd9 = t497;
    *(uint64_t*)0x7fff001fedd8 = v5233;

    // 0x140f82164: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t498;
    *(uint8_t*)0x7fff001fed9e = t499;
    *(uint8_t*)0x7fff001fed9d = t500;
    *(uint8_t*)0x7fff001fed9c = t501;
    *(uint8_t*)0x7fff001fed9b = t502;
    *(uint8_t*)0x7fff001fed9a = t503;
    *(uint8_t*)0x7fff001fed99 = t504;
    *(uint64_t*)0x7fff001fed98 = v5453;

    // 0x140f82188: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5495;

    // 0x140f821c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t505;
    *(uint8_t*)0x7fff001fed76 = t506;
    *(uint8_t*)0x7fff001fed75 = t507;
    *(uint8_t*)0x7fff001fed74 = t508;
    *(uint8_t*)0x7fff001fed73 = t509;
    *(uint8_t*)0x7fff001fed72 = t510;
    *(uint8_t*)0x7fff001fed71 = t511;
    *(uint64_t*)0x7fff001fed70 = v5573;

    // 0x140f821e9: movzx ecx, cl
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x140f821ec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t514;
    *(uint8_t*)0x7fff001fee16 = t515;
    *(uint8_t*)0x7fff001fee15 = t516;
    *(uint8_t*)0x7fff001fee14 = t517;
    *(uint8_t*)0x7fff001fee13 = t518;
    *(uint8_t*)0x7fff001fee12 = t519;
    *(uint8_t*)0x7fff001fee11 = t520;
    *(uint64_t*)0x7fff001fee10 = v5621;

    // 0x140f82306: mov r8d, edx
    *(bytes<0>*)<sym> = t521;

    // 0x140f8230f: and r8d, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x140f82312: lea r10d, [rdx + 0x7ffffffd]
    *(bytes<0>*)<sym> = t523;

    // 0x140f82319: and r10d, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x140f8231e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x140f8232c: mov r10d, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x140f8232f: and r10d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x140f82332: lea r11d, [r8 + rdi]
    *(bytes<0>*)<sym> = t528;

    // 0x140f82336: dec r11d
    *(bytes<0>*)<sym> = t529;

    // 0x140f82339: and r11d, r12d
    *(bytes<0>*)<sym> = t530;

    // 0x140f8233c: cmp r10d, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x140f82351: mov qword ptr [r11 + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v5154;

    // 0x140f8235d: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t532;

    // 0x140f82375: and r11d, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x140f82378: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t534;
    *(uint8_t*)0x7fff001fed5e = t535;
    *(uint8_t*)0x7fff001fed5d = t536;
    *(uint8_t*)0x7fff001fed5c = t537;
    *(uint8_t*)0x7fff001fed5b = t538;
    *(uint8_t*)0x7fff001fed5a = t539;
    *(uint8_t*)0x7fff001fed59 = t540;
    *(uint64_t*)0x7fff001fed58 = v6089;

    // 0x140f82381: cmp r11d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140f82387: add r8d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x140f8238a: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t543;

    // 0x140f82396: add r8d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x140f82399: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t545;
    *(uint8_t*)0x7fff001fed6e = t546;
    *(uint8_t*)0x7fff001fed6d = t547;
    *(uint8_t*)0x7fff001fed6c = t548;
    *(uint8_t*)0x7fff001fed6b = t549;
    *(uint8_t*)0x7fff001fed6a = t550;
    *(uint8_t*)0x7fff001fed69 = t551;
    *(uint64_t*)0x7fff001fed68 = v6150;

    // 0x140f823a3: not eax
    *(bytes<0>*)<sym> = t552;

    // 0x140f823a5: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t553;

    // 0x140f823b2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t554;
    *(uint8_t*)0x7fff001fee2f = t554;

    // 0x140f823b9: mov esi, edi
    *(bytes<0>*)<sym> = t555;

    // 0x140f823cb: mov edx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x140f82401: movzx ecx, dl
    *(bytes<0>*)<sym> = t557;

    // 0x140f82404: and ecx, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x140f8240a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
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
    *(uint8_t*)0x7fff001fede7 = t566;
    *(uint8_t*)0x7fff001fede6 = t567;
    *(uint8_t*)0x7fff001fede5 = t568;
    *(uint8_t*)0x7fff001fede4 = t569;
    *(uint8_t*)0x7fff001fede3 = t570;
    *(uint8_t*)0x7fff001fede2 = t571;
    *(uint8_t*)0x7fff001fede1 = t572;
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
    *(uint8_t*)0x7fff001fede7 = t573;
    *(uint8_t*)0x7fff001fede6 = t574;
    *(uint8_t*)0x7fff001fede5 = t575;
    *(uint8_t*)0x7fff001fede4 = t576;
    *(uint8_t*)0x7fff001fede3 = t577;
    *(uint8_t*)0x7fff001fede2 = t578;
    *(uint8_t*)0x7fff001fede1 = t579;
    *(uint64_t*)0x7fff001fede0 = v7281;

    // 0x140f8272b: imul eax, r8d, 0xaffdd6c7
    *(bytes<0>*)<sym> = t580;

    // 0x140f82739: and ecx, edx
    *(bytes<0>*)<sym> = t581;

    // 0x140f82750: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82763: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7388;

    // 0x140f82769: and esi, edx
    *(bytes<0>*)<sym> = t581;

    // 0x140f8276b: shr eax, 0x14
    *(bytes<0>*)<sym> = t582;

    // 0x140f8276e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f82774: shl eax, 0x14
    *(bytes<0>*)<sym> = t583;

    // 0x140f82777: or eax, esi
    *(bytes<0>*)<sym> = t584;

    // 0x140f827c0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7509;

    // 0x140f827f6: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v7289;

    // 0x140f827fa: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t592;
    *(uint8_t*)0x7fff001fee4e = t593;
    *(uint8_t*)0x7fff001fee4d = t594;
    *(uint8_t*)0x7fff001fee4c = t595;
    *(uint8_t*)0x7fff001fee4b = t596;
    *(uint8_t*)0x7fff001fee4a = t597;
    *(uint8_t*)0x7fff001fee49 = t598;
    *(uint64_t*)0x7fff001fee48 = v7600;

    // 0x140f8281a: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v5573;

    // 0x140f82829: and esi, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x140f8282b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t600;
    *(uint8_t*)0x7fff001fee0e = t601;
    *(uint8_t*)0x7fff001fee0d = t602;
    *(uint8_t*)0x7fff001fee0c = t603;
    *(uint8_t*)0x7fff001fee0b = t604;
    *(uint8_t*)0x7fff001fee0a = t605;
    *(uint8_t*)0x7fff001fee09 = t606;
    *(uint64_t*)0x7fff001fee08 = v7664;

    // 0x140f82875: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x6a;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0xcd;
    *(uint8_t*)0x7fff001fedec = 0xa3;
    *(uint8_t*)0x7fff001fedeb = 0xc1;
    *(uint8_t*)0x7fff001fedea = 0xd1;
    *(uint8_t*)0x7fff001fede9 = 0x53;
    *(uint64_t*)0x7fff001fede8 = v7736;

    // 0x140f828ac: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7814;

    // 0x140f828b3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v7838;

    // 0x140f8291f: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7945;

    // 0x140f82938: movzx edx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t614;

    // 0x140f829b7: mov qword ptr [r10 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t615;
    *(uint8_t*)0x7fff001fef2e = t616;
    *(uint8_t*)0x7fff001fef2d = t617;
    *(uint8_t*)0x7fff001fef2c = t618;
    *(uint8_t*)0x7fff001fef2b = t619;
    *(uint8_t*)0x7fff001fef2a = t620;
    *(uint8_t*)0x7fff001fef29 = t621;
    *(uint64_t*)0x7fff001fef28 = v8129;

    // 0x140f82a5b: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
    *(uint64_t*)0x7fff001fef30 = v8342;

    // 0x140f82a8d: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t629;
    *(uint8_t*)0x7fff001fef46 = t630;
    *(uint8_t*)0x7fff001fef45 = t631;
    *(uint8_t*)0x7fff001fef44 = t632;
    *(uint8_t*)0x7fff001fef43 = t633;
    *(uint8_t*)0x7fff001fef42 = t634;
    *(uint8_t*)0x7fff001fef41 = t635;
    *(uint64_t*)0x7fff001fef40 = v8395;

    // 0x140f82adf: mov qword ptr [r14 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8481;

    // 0x140f82aed: lea eax, [rcx + 2]
    *(bytes<0>*)<sym> = t636;

    // 0x140f82af5: and eax, edx
    *(bytes<0>*)<sym> = t637;

    // 0x140f82b03: cmp eax, 2
    *(bytes<0>*)<sym> = t638;

    // 0x140f82b09: add edx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x140f82b19: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t640;

    // 0x140f82b34: movzx ecx, cl
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x140f82bc8: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v8786;

    // 0x140f82c35: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v8895;

    // 0x140469446: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x14046944b;

    // 0x140469453: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x140469457;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t657;
    *(uint8_t*)0x13d7551e38d2424a = t657;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t658;
    *(uint8_t*)0x13d7551e38d2424a = t658;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t659;
    *(uint8_t*)0x13d7551e38d2424a = t659;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t660;
    *(uint8_t*)0x13d7551e38d2424a = t660;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t661;
    *(uint8_t*)0x13d7551e38d2424a = t661;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t662;
    *(uint8_t*)0x13d7551e38d2424a = t662;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t663;
    *(uint8_t*)0x13d7551e38d2424a = t663;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t664;
    *(uint8_t*)0x13d7551e38d2424a = t664;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t665;
    *(uint8_t*)0x13d7551e38d2424a = t665;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t666;
    *(uint8_t*)0x13d7551e38d2424a = t666;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t667;
    *(uint8_t*)0x13d7551e38d2424a = t667;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t668;
    *(uint8_t*)0x13d7551e38d2424a = t668;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t669;
    *(uint8_t*)0x13d7551e38d2424a = t669;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t670;
    *(uint8_t*)0x13d7551e38d2424a = t670;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t671;
    *(uint8_t*)0x13d7551e38d2424a = t671;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t672;
    *(uint8_t*)0x13d7551e38d2424a = t672;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t673;
    *(uint8_t*)0x13d7551e38d2424a = t673;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t674;
    *(uint8_t*)0x13d7551e38d2424a = t674;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t675;
    *(uint8_t*)0x13d7551e38d2424a = t675;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t676;
    *(uint8_t*)0x13d7551e38d2424a = t676;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t677;
    *(uint8_t*)0x13d7551e38d2424a = t677;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t678;
    *(uint8_t*)0x13d7551e38d2424a = t678;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t679;
    *(uint8_t*)0x13d7551e38d2424a = t679;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t680;
    *(uint8_t*)0x13d7551e38d2424a = t680;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t681;
    *(uint8_t*)0x13d7551e38d2424a = t681;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t682;
    *(uint8_t*)0x13d7551e38d2424a = t682;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t683;
    *(uint8_t*)0x13d7551e38d2424a = t683;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t684;
    *(uint8_t*)0x13d7551e38d2424a = t684;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t685;
    *(uint8_t*)0x13d7551e38d2424a = t685;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t686;
    *(uint8_t*)0x13d7551e38d2424a = t686;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t687;
    *(uint8_t*)0x13d7551e38d2424a = t687;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t688;
    *(uint8_t*)0x13d7551e38d2424a = t688;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t689;
    *(uint8_t*)0x13d7551e38d2424a = t689;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t690;
    *(uint8_t*)0x13d7551e38d2424a = t690;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t691;
    *(uint8_t*)0x13d7551e38d2424a = t691;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t692;
    *(uint8_t*)0x13d7551e38d2424a = t692;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t693;
    *(uint8_t*)0x13d7551e38d2424a = t693;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t694;
    *(uint8_t*)0x13d7551e38d2424a = t694;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t695;
    *(uint8_t*)0x13d7551e38d2424a = t695;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t696;
    *(uint8_t*)0x13d7551e38d2424a = t696;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t697;
    *(uint8_t*)0x13d7551e38d2424a = t697;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t698;
    *(uint8_t*)0x13d7551e38d2424a = t698;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t699;
    *(uint8_t*)0x13d7551e38d2424a = t699;
```
