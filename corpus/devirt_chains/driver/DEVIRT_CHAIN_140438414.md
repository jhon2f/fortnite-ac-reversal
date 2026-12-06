# Devirtualized pseudocode — chain driver_140438414

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438414` |
| seed | `0xc6e0f56daa62abd` |
| insns_emulated | `4000` |
| expected_insns | `1238` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb884b3eae536a0e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1172 |
| raw mem_writes | 6557 |
| stmts after lifting | 7725 |
| constant-only writes before fold | 6687 |
| constant-only writes after fold  | 6687 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 6111 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0xeb884b3eae5354f6
   rcx = 0x0
   rdx = 0xc0000001
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb884b3eae536a10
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
   t92 = concat(extract<63:8>(v5573), 0x0)
   t93 = (v5609 - v5468)
   t94 = (v5636 * v3790)
   t95 = (v5644 ^ v5642)
   t96 = (v5646 * v5642)
   t97 = (v5657 >> 0x3c)
   t98 = (v5666 >> 0x20)
   t99 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
  t100 = (v5675 ^ v5653)
  t101 = (v5690 * v5642)
  t102 = (v5701 ^ v5703)
  t103 = (v5705 * v5703)
  t104 = (v5716 >> 0x3c)
  t105 = (v5725 >> 0x20)
  t106 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t107 = (v5734 ^ v5712)
  t108 = (v5741 * v5703)
  t109 = (v5697 ^ v5748)
  t110 = (v5759 ^ v5752)
  t111 = (v5768 ^ v5770)
  t112 = (v5772 * v5770)
  t113 = (v5783 >> 0x3c)
  t114 = (v5792 >> 0x20)
  t115 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t116 = (v5801 ^ v5779)
  t117 = (v5808 * v5770)
  t118 = (v5815 ^ v5748)
  t119 = (v5826 ^ v5828)
  t120 = (v5830 * v5828)
  t121 = (v5841 >> 0x3c)
  t122 = (v5850 >> 0x20)
  t123 = (v5852 >> (zext<64>(extract<7:0>(v5843)) & 0x3f))
  t124 = (v5866 ^ v5819)
  t125 = (v5868 | v5761)
  t126 = (v5859 ^ v5837)
  t127 = (v5882 * v5828)
  t128 = (v5889 ^ v5748)
  t129 = (v5900 ^ v5893)
  t130 = (v5909 - v5682)
  t131 = (v5902 | v5875)
  t132 = concat(extract<63:8>(v5875), ((v5924 == 0) ? 0x1 : 0x0))
  t133 = (v5928 >> 0x3e)
  t134 = zext<?>(v5937)
  t135 = zext<?>(v5942)
  t136 = zext<?>(v5950)
  t137 = zext<?>(v5953)
  t138 = concat(0x0, (((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0))
  t139 = (v5978 >> 0x1f)
  t140 = zext<?>(v5987)
  t141 = zext<?>(v5990)
  t142 = zext<?>(v5998)
  t143 = zext<?>(v6001)
  t144 = zext<?>(v6009)
  t145 = concat(extract<63:8>(v5991), (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)))
  t147 = zext<?>(v6051)
  t148 = concat(extract<63:8>(v5930), (extract<7:0>(v5930) + 0x3))
  t149 = concat(0x0, (((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)))
  t150 = concat(0x0, ((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2))
  t151 = concat(0x0, (((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1))
  t152 = zext<?>(v6086)
  t153 = concat(0x0, ((v6114 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6122)
  t155 = concat(0x7fffff, ((v6136 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0)))
  t157 = zext<?>(v6147)
  t158 = zext<?>(v6169)
  t159 = concat(extract<63:8>(v6170), ((v6177 == 0) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v6170), (((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))))
  t161 = concat(extract<63:8>(v6170), ((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)))
  t162 = concat(extract<63:8>(v6170), (((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2))
  t163 = concat(extract<63:8>(v6170), ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1))
  t164 = zext<?>(v6214)
  t165 = concat(extract<63:8>(v6215), ((((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)))
  t166 = concat(extract<63:8>(v6215), (((((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) & ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)))
  t167 = concat(extract<63:8>(v6215), ((((((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) & ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)))
  t168 = concat(extract<63:8>(v6215), (((((((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) & ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ 0x1))
  t169 = concat(extract<63:8>(v6215), ((((((((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) & ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ 0x1) & ((v5924 == 0) ? 0x1 : 0x0)))
  t170 = zext<?>(v6252)
  t171 = concat(extract<63:8>(v6253), (((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1) ^ ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) & ((((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ (((((((~(v5970) & ~(v5974)) == 1) ? 0x1 : 0x0) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5930) + 0x3)) & 0x2) >> 0x1)) ^ 0x1) & ((v5924 == 0) ? 0x1 : 0x0))))
  t172 = zext<?>(v6319)
  t173 = (v6608 - v6593)
  t174 = -(v6593)
  t175 = (v6730 - v5682)
  t176 = (v6756 + v6748)
  t177 = (v6822 + v6772)
  t178 = (v7176 - v5682)
  t179 = (v7220 + v7212)
  t180 = (v5682 + v3725)
  t181 = (v7254 + v7268)
  t182 = zext<?>(v7304)
  t183 = zext<?>(v7309)
  t184 = zext<?>(v7318)
  t185 = zext<?>(v7328)
  t186 = concat(extract<63:8>(v7305), (extract<7:0>(v3844) >> 0x2))
  t187 = zext<?>(v7349)
  t188 = concat(extract<63:8>(v7305), ((extract<7:0>(v3844) >> 0x2) + zext<?>(v7359)))
  t189 = zext<?>(v7374)
  t190 = zext<?>(v7377)
  t191 = zext<?>(v7385)
  t192 = zext<?>(v7394)
  t193 = zext<?>(v7408)
  t194 = zext<?>(v7417)
  t195 = zext<?>(v7425)
  t196 = concat(extract<63:16>(v7426), (extract<15:0>(v7425) + zext<?>(v7435)))
  t197 = zext<?>(v7449)
  t198 = zext<?>(v7457)
  t199 = (v7465 * v7458)
  t200 = (v7471 * v7458)
  t201 = (v7467 - v7477)
  t202 = (v7473 - v7491)
  t203 = (v7568 - v7507)
  t204 = (v7644 * v7646)
  t205 = concat(0x0, ((v7665 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v7671)
  t207 = (v7690 | v7672)
  t208 = (v7699 * v7646)
  t209 = (v7712 * v7710)
  t210 = (v7714 + v7648)
  t211 = (v7706 * v7642)
  t212 = (v7730 * v7646)
  t213 = (v7646 * v7710)
  t214 = (v7732 + v7764)
  t215 = (v7772 + v7726)
  t216 = (v7736 + v7726)
  t217 = (v7972 << 0x1f)
  t218 = (v7981 | v7974)
  t219 = zext<?>(v7991)
  t220 = (v7992 << 0x3e)
  t221 = (v7983 & v8001)
  t222 = (v8003 | v7994)
  t223 = (v8017 * v8010)
  t224 = (v8025 * v8023)
  t225 = (v8019 - v8031)
  t226 = (v7764 - v8031)
  t227 = (v8027 - v8055)
  t228 = (v8369 - v7908)
  t229 = (v8379 + v8371)
  t230 = (v8395 + v8389)
  t231 = (v8424 * v8426)
  t232 = (v8432 * v8426)
  t233 = (v8455 | v7672)
  t234 = (v8478 * v8438)
  t235 = (v8485 + v8428)
  t236 = zext<?>(v8510)
  t237 = zext<?>(v8515)
  t238 = (v8523 >> 0x1f)
  t239 = concat(0x0, ((v8543 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v8551)
  t241 = (v8560 << 0x1f)
  t242 = (v8516 | v8562)
  t243 = (v8525 >> 0x3e)
  t244 = concat(extract<63:8>(v8552), ((v8588 == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, (((v8543 == 1) ? 0x1 : 0x0) & ((v8588 == 1) ? 0x1 : 0x0)))
  t246 = concat(0x0, ((((v8543 == 1) ? 0x1 : 0x0) & ((v8588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8576)))
  t247 = (v8569 & v8607)
  t248 = zext<?>(v8617)
  t249 = (v8618 << 0x3e)
  t250 = (v8609 | v8620)
  t251 = (v8634 * v8627)
  t252 = (v8640 * v8627)
  t253 = (v8636 + v8648)
  t254 = (v8642 + v8648)
  t255 = (v8648 + v3829)
  t256 = (v8922 * v3258)
  t257 = (v8928 + v8924)
  t258 = (v8950 + v8942)
  t259 = (v8952 + 0x511d2)
  t260 = (v8980 + v8972)
  t261 = (v9002 + v8994)
  t262 = (v9024 + v9016)
  t263 = (v9046 + v9038)
  t264 = (v9108 + v9100)
  t265 = (v9110 + v7278)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v3013)
  t351 = extract<55:48>(v3013)
  t352 = extract<47:40>(v3013)
  t353 = extract<39:32>(v3013)
  t354 = extract<31:24>(v3013)
  t355 = extract<23:16>(v3013)
  t356 = extract<15:8>(v3013)
  t357 = extract<63:56>(v3069)
  t358 = extract<55:48>(v3069)
  t359 = extract<47:40>(v3069)
  t360 = extract<39:32>(v3069)
  t361 = extract<31:24>(v3069)
  t362 = extract<23:16>(v3069)
  t363 = extract<15:8>(v3069)
  t364 = (v3236 - v3243)
  t365 = (extract<31:0>(v3255) & extract<31:0>(v3183))
  t366 = extract<63:56>(v3258)
  t367 = extract<55:48>(v3258)
  t368 = extract<47:40>(v3258)
  t369 = extract<39:32>(v3258)
  t370 = extract<31:24>(v3257)
  t371 = extract<23:16>(v3257)
  t372 = extract<15:8>(v3257)
  t373 = extract<63:56>(v3282)
  t374 = extract<55:48>(v3282)
  t375 = extract<47:40>(v3282)
  t376 = extract<39:32>(v3282)
  t377 = extract<31:24>(v3282)
  t378 = extract<23:16>(v3282)
  t379 = extract<15:8>(v3282)
  t380 = extract<63:56>(v3738)
  t381 = extract<55:48>(v3738)
  t382 = extract<47:40>(v3738)
  t383 = extract<39:32>(v3738)
  t384 = extract<31:24>(v3738)
  t385 = extract<23:16>(v3738)
  t386 = extract<15:8>(v3738)
  t387 = extract<63:56>(v3751)
  t388 = extract<55:48>(v3751)
  t389 = extract<47:40>(v3751)
  t390 = extract<39:32>(v3751)
  t391 = extract<31:24>(v3751)
  t392 = extract<23:16>(v3751)
  t393 = extract<15:8>(v3751)
  t394 = extract<63:56>(v3777)
  t395 = extract<55:48>(v3777)
  t396 = extract<47:40>(v3777)
  t397 = extract<39:32>(v3777)
  t398 = extract<31:24>(v3777)
  t399 = extract<23:16>(v3777)
  t400 = extract<15:8>(v3777)
  t401 = extract<63:56>(v3790)
  t402 = extract<55:48>(v3790)
  t403 = extract<47:40>(v3790)
  t404 = extract<39:32>(v3790)
  t405 = extract<31:24>(v3790)
  t406 = extract<23:16>(v3790)
  t407 = extract<15:8>(v3790)
  t408 = extract<63:56>(v3803)
  t409 = extract<55:48>(v3803)
  t410 = extract<47:40>(v3803)
  t411 = extract<39:32>(v3803)
  t412 = extract<31:24>(v3803)
  t413 = extract<23:16>(v3803)
  t414 = extract<15:8>(v3803)
  t415 = extract<63:56>(v3829)
  t416 = extract<55:48>(v3829)
  t417 = extract<47:40>(v3829)
  t418 = extract<39:32>(v3829)
  t419 = extract<31:24>(v3829)
  t420 = extract<23:16>(v3829)
  t421 = extract<15:8>(v3829)
  t422 = extract<63:56>(v3844)
  t423 = extract<55:48>(v3844)
  t424 = extract<47:40>(v3844)
  t425 = extract<39:32>(v3844)
  t426 = extract<31:24>(v3844)
  t427 = extract<23:16>(v3844)
  t428 = extract<15:8>(v3844)
  t429 = extract<63:56>(v5233)
  t430 = extract<55:48>(v5233)
  t431 = extract<47:40>(v5233)
  t432 = extract<39:32>(v5233)
  t433 = extract<31:24>(v5233)
  t434 = extract<23:16>(v5233)
  t435 = extract<15:8>(v5233)
  t436 = extract<63:56>(v5453)
  t437 = extract<55:48>(v5453)
  t438 = extract<47:40>(v5453)
  t439 = extract<39:32>(v5453)
  t440 = extract<31:24>(v5453)
  t441 = extract<23:16>(v5453)
  t442 = extract<15:8>(v5453)
  t443 = extract<63:56>(v5573)
  t444 = extract<55:48>(v5573)
  t445 = extract<47:40>(v5573)
  t446 = extract<39:32>(v5573)
  t447 = extract<31:24>(v5573)
  t448 = extract<23:16>(v5573)
  t449 = extract<15:8>(v5573)
  t450 = extract<31:0>(v5638)
  t451 = (v5937 & 0x7fffffff)
  t452 = extract<31:0>((0x7ffffffd + v5638))
  t453 = (v5950 & 0x7fffffff)
  t454 = (v5942 - v5953)
  t455 = extract<31:0>(v5980)
  t456 = (v5987 & 0x7fffffff)
  t457 = extract<31:0>((v5980 + v5976))
  t458 = (v5998 - 0x1)
  t459 = (v6001 & 0x7fffffff)
  t460 = (v5990 - v6009)
  t461 = extract<31:0>((v5638 + v6049))
  t462 = (v6051 & 0x7fffffff)
  t463 = extract<63:56>(v6087)
  t464 = extract<55:48>(v6087)
  t465 = extract<47:40>(v6087)
  t466 = extract<39:32>(v6087)
  t467 = extract<31:24>(v6086)
  t468 = extract<23:16>(v6086)
  t469 = extract<15:8>(v6086)
  t470 = (v6086 - 0x7ffffffe)
  t471 = (extract<31:0>(v5980) + extract<31:0>(v6120))
  t472 = (v6122 & 0x7fffffff)
  t473 = (v6122 + 0x7fffffff)
  t474 = extract<63:56>(v6148)
  t475 = extract<55:48>(v6148)
  t476 = extract<47:40>(v6148)
  t477 = extract<39:32>(v6148)
  t478 = extract<31:24>(v6147)
  t479 = extract<23:16>(v6147)
  t480 = extract<15:8>(v6147)
  t481 = ~(v6147)
  t482 = (v6169 & 0x7fffffff)
  t483 = ((((v6177 == 0) ? 0x1 : 0x0) | (((v6114 == 1) ? 0x1 : 0x0) & ((v6136 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v5930) + 0x3))
  t484 = extract<31:0>(v6077)
  t485 = extract<31:0>(v6207)
  t486 = zext<?>(v6318)
  t487 = extract<63:56>(v7278)
  t488 = extract<55:48>(v7278)
  t489 = extract<47:40>(v7278)
  t490 = extract<39:32>(v7278)
  t491 = extract<31:24>(v7278)
  t492 = extract<23:16>(v7278)
  t493 = extract<15:8>(v7278)
  t494 = extract<15:0>(v3844)
  t495 = zext<?>(v7303)
  t496 = (extract<31:0>(v7307) * 0xaffdd6c7)
  t497 = (v7309 & 0xfffff)
  t498 = (v7304 >> 0x8)
  t499 = (extract<31:0>(v7338) & 0x3ff)
  t500 = (extract<15:0>(v7349) - extract<15:0>(v7328))
  t501 = ((extract<7:0>(v3844) >> 0x2) + zext<?>(v7359))
  t502 = zext<?>(v7373)
  t503 = (v7374 << 0xa)
  t504 = (v7377 | v7349)
  t505 = extract<15:0>(v7385)
  t506 = zext<?>(v7393)
  t507 = extract<63:56>(v7395)
  t508 = extract<55:48>(v7395)
  t509 = extract<47:40>(v7395)
  t510 = extract<39:32>(v7395)
  t511 = extract<31:24>(v7394)
  t512 = extract<23:16>(v7394)
  t513 = extract<15:8>(v7385)
  t514 = (v7394 + v7309)
  t515 = (v7408 & 0xfffff)
  t516 = (v7309 >> 0x14)
  t517 = (v7417 - v7318)
  t518 = (extract<31:0>(v7441) << 0x14)
  t519 = (v7449 | v7417)
  t520 = extract<63:56>(v7286)
  t521 = extract<55:48>(v7286)
  t522 = extract<47:40>(v7286)
  t523 = extract<39:32>(v7286)
  t524 = extract<31:24>(v7286)
  t525 = extract<23:16>(v7286)
  t526 = extract<15:8>(v7286)
  t527 = extract<63:56>(v7608)
  t528 = extract<55:48>(v7608)
  t529 = extract<47:40>(v7608)
  t530 = extract<39:32>(v7608)
  t531 = extract<31:24>(v7608)
  t532 = extract<23:16>(v7608)
  t533 = extract<15:8>(v7608)
  t534 = (extract<31:0>(v7669) & extract<31:0>(v7667))
  t535 = extract<63:56>(v7672)
  t536 = extract<55:48>(v7672)
  t537 = extract<47:40>(v7672)
  t538 = extract<39:32>(v7672)
  t539 = extract<31:24>(v7671)
  t540 = extract<23:16>(v7671)
  t541 = extract<15:8>(v7671)
  t542 = extract<63:56>(v7846)
  t543 = extract<55:48>(v7846)
  t544 = extract<47:40>(v7846)
  t545 = extract<39:32>(v7846)
  t546 = extract<31:24>(v7846)
  t547 = extract<23:16>(v7846)
  t548 = extract<15:8>(v7846)
  t549 = zext<?>(v7990)
  t550 = extract<63:56>(v8137)
  t551 = extract<55:48>(v8137)
  t552 = extract<47:40>(v8137)
  t553 = extract<39:32>(v8137)
  t554 = extract<31:24>(v8137)
  t555 = extract<23:16>(v8137)
  t556 = extract<15:8>(v8137)
  t557 = extract<63:56>(v8403)
  t558 = extract<55:48>(v8403)
  t559 = extract<47:40>(v8403)
  t560 = extract<39:32>(v8403)
  t561 = extract<31:24>(v8403)
  t562 = extract<23:16>(v8403)
  t563 = extract<15:8>(v8403)
  t564 = extract<63:56>(v8489)
  t565 = extract<55:48>(v8489)
  t566 = extract<47:40>(v8489)
  t567 = extract<39:32>(v8489)
  t568 = extract<31:24>(v8489)
  t569 = extract<23:16>(v8489)
  t570 = extract<15:8>(v8489)
  t571 = extract<31:0>((0x2 + v8508))
  t572 = (v8510 & 0x7fffffff)
  t573 = (v8515 - 0x2)
  t574 = (extract<31:0>(v8527) + extract<31:0>(v8549))
  t575 = (v8551 & 0x7fffffff)
  t576 = ((((v8543 == 1) ? 0x1 : 0x0) & ((v8588 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8576))
  t577 = zext<?>(v8616)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a58bc: mov rax, qword ptr [r12]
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

    // 0x140f81b78: add rsi, rcx
    rsi = v3303;

    // 0x140f81bac: sub rcx, rdx
    rcx = v3451;

    // 0x140f81bbf: add rsi, rdx
    rsi = v3477;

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

    // 0x140f8202f: sub rax, r13
    rax = v5132;

    // 0x140f82037: add rax, r13
    rax = v4641;

    // 0x140f8203a: add rax, rdx
    rax = v5111;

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
    rcx = v5180;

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

    // 0x140f821fe: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t94;

    // 0x140f82210: mov r10, rdx
    r10 = v5638;

    // 0x140f82213: xor r10, rdi
    r10 = t95;

    // 0x140f82216: imul r10, rdi
    r10 = t96;

    // 0x140f8221a: mov rcx, r10
    rcx = v5653;

    // 0x140f8221d: shr rcx, 0x3c
    rcx = t97;

    // 0x140f82221: mov r8, r10
    r8 = v5653;

    // 0x140f82224: shr r8, 0x20
    r8 = t98;

    // 0x140f82228: shr r8, cl
    r8 = t99;

    // 0x140f8222b: add r14, rsi
    r14 = v5468;

    // 0x140f8222e: xor r8, r10
    r8 = t100;

    // 0x140f82231: imul r8, rdi
    r8 = t101;

    // 0x140f82235: mov rdi, rdx
    rdi = v5638;

    // 0x140f82242: xor rdi, r10
    rdi = t102;

    // 0x140f82245: imul rdi, r10
    rdi = t103;

    // 0x140f82249: mov rcx, rdi
    rcx = v5712;

    // 0x140f8224c: shr rcx, 0x3c
    rcx = t104;

    // 0x140f82250: mov rsi, rdi
    rsi = v5712;

    // 0x140f82253: shr rsi, 0x20
    rsi = t105;

    // 0x140f82257: shr rsi, cl
    rsi = t106;

    // 0x140f8225a: xor rsi, rdi
    rsi = t107;

    // 0x140f8225d: imul rsi, r10
    rsi = t108;

    // 0x140f82261: xor r8, rsi
    r8 = t109;

    // 0x140f8226e: xor rdi, r8
    rdi = t110;

    // 0x140f82271: mov r10, rdx
    r10 = v5638;

    // 0x140f8227e: xor r10, r11
    r10 = t111;

    // 0x140f82281: imul r10, r11
    r10 = t112;

    // 0x140f82285: mov rcx, r10
    rcx = v5779;

    // 0x140f82288: shr rcx, 0x3c
    rcx = t113;

    // 0x140f8228c: mov r8, r10
    r8 = v5779;

    // 0x140f8228f: shr r8, 0x20
    r8 = t114;

    // 0x140f82293: shr r8, cl
    r8 = t115;

    // 0x140f82296: xor r8, r10
    r8 = t116;

    // 0x140f82299: imul r8, r11
    r8 = t117;

    // 0x140f8229d: xor r8, rsi
    r8 = t118;

    // 0x140f822a0: mov r10, rdx
    r10 = v5638;

    // 0x140f822ad: xor r10, r11
    r10 = t119;

    // 0x140f822b0: imul r10, r11
    r10 = t120;

    // 0x140f822b4: mov rcx, r10
    rcx = v5837;

    // 0x140f822b7: shr rcx, 0x3c
    rcx = t121;

    // 0x140f822bb: mov rbx, r10
    rbx = v5837;

    // 0x140f822be: shr rbx, 0x20
    rbx = t122;

    // 0x140f822c2: shr rbx, cl
    rbx = t123;

    // 0x140f822cf: xor rcx, r8
    rcx = t124;

    // 0x140f822d2: or rcx, rdi
    rcx = t125;

    // 0x140f822d5: xor rbx, r10
    rbx = t126;

    // 0x140f822d8: imul rbx, r11
    rbx = t127;

    // 0x140f822dc: xor rbx, rsi
    rbx = t128;

    // 0x140f822e9: xor rsi, rbx
    rsi = t129;

    // 0x140f822f6: sub rbx, r14
    rbx = t130;

    // 0x140f822f9: or rsi, rcx
    rsi = t131;

    // 0x140f822fc: setne cl
    rcx = t132;

    // 0x140f822ff: mov rsi, rdx
    rsi = v5638;

    // 0x140f82302: shr rsi, 0x3e
    rsi = t133;

    // 0x140f82306: mov r8d, edx
    r8 = t134;

    // 0x140f8230f: and r8d, r12d
    r8 = t135;

    // 0x140f82312: lea r10d, [rdx + 0x7ffffffd]
    r10 = t136;

    // 0x140f82319: and r10d, r12d
    r10 = t137;

    // 0x140f82321: seta dil
    rdi = t138;

    // 0x140f82325: mov r8, rdx
    r8 = v5638;

    // 0x140f82328: shr r8, 0x1f
    r8 = t139;

    // 0x140f8232c: mov r10d, r8d
    r10 = t140;

    // 0x140f8232f: and r10d, r12d
    r10 = t141;

    // 0x140f82332: lea r11d, [r8 + rdi]
    r11 = t142;

    // 0x140f82336: dec r11d
    r11 = t143;

    // 0x140f82339: and r11d, r12d
    r11 = t144;

    // 0x140f8233f: seta r10b
    r10 = t145;

    // 0x140f8234d: mov r12, qword ptr [rbp - 0x38]
    r12 = v3521;

    // 0x140f82355: or dil, r10b
    rdi = t146;

    // 0x140f8235d: lea r11d, [rdx + rax]
    r11 = t147;

    // 0x140f82361: add sil, 3
    rsi = t148;

    // 0x140f82365: add dil, sil
    rdi = t149;

    // 0x140f82368: and dil, 2
    rdi = t150;

    // 0x140f8236c: shr dil, 1
    rdi = t151;

    // 0x140f82375: and r11d, r10d
    r11 = t152;

    // 0x140f82384: setb dl
    rdx = t153;

    // 0x140f82387: add r8d, edx
    r8 = t154;

    // 0x140f82391: sete al
    rax = t155;

    // 0x140f82394: and dl, al
    rdx = t156;

    // 0x140f82396: add r8d, r10d
    r8 = t157;

    // 0x140f823a0: mov eax, r8d
    rax = t157;

    // 0x140f823a3: not eax
    rax = t158;

    // 0x140f823aa: setne al
    rax = t159;

    // 0x140f823ad: or al, dl
    rax = t160;

    // 0x140f823af: add al, sil
    rax = t161;

    // 0x140f823b5: and al, 2
    rax = t162;

    // 0x140f823b7: shr al, 1
    rax = t163;

    // 0x140f823b9: mov esi, edi
    rsi = t164;

    // 0x140f823bb: xor sil, al
    rsi = t165;

    // 0x140f823be: and sil, al
    rsi = t166;

    // 0x140f823c1: xor sil, dil
    rsi = t167;

    // 0x140f823c4: xor sil, 1
    rsi = t168;

    // 0x140f823c8: and sil, cl
    rsi = t169;

    // 0x140f823cb: mov edx, eax
    rdx = t170;

    // 0x140f823cd: xor dl, sil
    rdx = t171;

    // 0x140f823df: mov r8, qword ptr [rbp - 0x90]
    r8 = v3764;

    // 0x140f823e6: mov rdi, r8
    rdi = v6278;

    // 0x140f823f0: mov rcx, rdi
    rcx = v6289;

    // 0x140f823f7: mov rax, rdi
    rax = v6289;

    // 0x140f82401: movzx ecx, dl
    rcx = t172;

    // 0x140f82407: mov r10, rcx
    r10 = v6322;

    // 0x140f8241f: mov rdi, r8
    rdi = v6278;

    // 0x140f82429: mov rcx, rdi
    rcx = v6364;

    // 0x140f82430: mov rdx, rdi
    rdx = v6364;

    // 0x140f8244e: mov rdi, r8
    rdi = v6278;

    // 0x140f82451: mov r9, r8
    r9 = v6278;

    // 0x140f8245b: mov rcx, rdi
    rcx = v6424;

    // 0x140f82462: mov r8, rdi
    r8 = v6424;

    // 0x140f8249d: mov rdi, r9
    rdi = v6415;

    // 0x140f824a0: mov r11, r9
    r11 = v6415;

    // 0x140f824aa: mov rcx, rdi
    rcx = v6509;

    // 0x140f824b1: mov r8, rdi
    r8 = v6509;

    // 0x140f824d6: mov r9, qword ptr [rbp - 0x78]
    r9 = v2794;

    // 0x140f824dd: mov r8, r15
    r8 = v5182;

    // 0x140f824e7: lea rdi, [r14 + rbx]
    rdi = v5682;

    // 0x140f824eb: mov rax, rbx
    rax = v6565;

    // 0x140f824fc: sub rbx, rdi
    rbx = t173;

    // 0x140f824ff: neg rdi
    rdi = t174;

    // 0x140f82514: mov r10, rcx
    r10 = v6641;

    // 0x140f82525: mov r8, r11
    r8 = v6500;

    // 0x140f8252f: mov rcx, r8
    rcx = v6672;

    // 0x140f82536: mov r11, r8
    r11 = v6672;

    // 0x140f82551: mov rcx, r11
    rcx = v6712;

    // 0x140f82554: sub rcx, r14
    rcx = t175;

    // 0x140f82557: sub rcx, rax
    rcx = v6732;

    // 0x140f8255a: sub rcx, rbx
    rcx = v6740;

    // 0x140f82567: add rsi, rcx
    rsi = t176;

    // 0x140f82572: sub rdi, rdx
    rdi = v6618;

    // 0x140f8257f: mov rax, qword ptr [rbp - 0x70]
    rax = v3578;

    // 0x140f82583: mov r15, rax
    r15 = v6782;

    // 0x140f82586: xor r15, r11
    r15 = v6780;

    // 0x140f8258d: mov rcx, r15
    rcx = v6793;

    // 0x140f82594: mov r8, r15
    r8 = v6793;

    // 0x140f825a8: add r12, rdi
    r12 = t177;

    // 0x140f825bc: mov r15, rax
    r15 = v6782;

    // 0x140f825bf: xor r15, r11
    r15 = v6843;

    // 0x140f825c6: mov rcx, r15
    rcx = v6854;

    // 0x140f825cd: mov rdi, r15
    rdi = v6854;

    // 0x140f825eb: mov r15, rax
    r15 = v6782;

    // 0x140f825ee: xor r15, r11
    r15 = v6901;

    // 0x140f825f5: mov rcx, r15
    rcx = v6912;

    // 0x140f825fc: mov r13, r15
    r13 = v6912;

    // 0x140f8262d: mov r10, qword ptr [rbp - 0x40]
    r10 = v2866;

    // 0x140f82651: mov r11, rax
    r11 = v6782;

    // 0x140f82654: xor r11, r8
    r11 = v7014;

    // 0x140f8265b: mov rcx, r11
    rcx = v7025;

    // 0x140f82662: mov r13, r11
    r13 = v7025;

    // 0x140f8268d: mov r10, r8
    r10 = v7096;

    // 0x140f8269a: xor rax, r13
    rax = v7100;

    // 0x140f826a1: mov rcx, rax
    rcx = v7109;

    // 0x140f826a8: mov r9, rax
    r9 = v7109;

    // 0x140f826c7: mov rcx, r9
    rcx = v7158;

    // 0x140f826ca: sub rcx, r14
    rcx = t178;

    // 0x140f826cd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6565;

    // 0x140f826d1: sub rcx, rdi
    rcx = v7178;

    // 0x140f826d4: sub rcx, rbx
    rcx = v7188;

    // 0x140f826d7: sub rcx, rsi
    rcx = v7196;

    // 0x140f826da: sub rcx, r12
    rcx = v7204;

    // 0x140f826e7: add rax, rcx
    rax = t179;

    // 0x140f826ea: add r14, qword ptr [rbp - 0xb0]
    r14 = t180;

    // 0x140f826f1: add r14, rdi
    r14 = v7230;

    // 0x140f826f4: add r14, rdx
    r14 = v7238;

    // 0x140f826f7: add r14, r12
    r14 = v7246;

    // 0x140f826fe: mov r11, r10
    r11 = v7140;

    // 0x140f8270b: add r14, rcx
    r14 = t181;

    // 0x140f8270e: add r14, rax
    r14 = v7270;

    // 0x140f82711: mov r10, r14
    r10 = v7278;

    // 0x140f82718: mov rax, qword ptr [rbp - 0x98]
    rax = v5453;

    // 0x140f8271f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5233;

    // 0x140f82723: movzx esi, word ptr [rcx + rax]
    rsi = t182;

    // 0x140f82727: mov r8, qword ptr [rbp - 0x60]
    r8 = v3738;

    // 0x140f8272b: imul eax, r8d, 0xaffdd6c7
    rax = t183;

    // 0x140f82737: mov ecx, eax
    rcx = t183;

    // 0x140f82739: and ecx, edx
    rcx = t184;

    // 0x140f8273b: mov edi, esi
    rdi = t182;

    // 0x140f8273d: shr edi, 8
    rdi = t185;

    // 0x140f82740: mov ebx, esi
    rbx = t182;

    // 0x140f82746: shr sil, 2
    rsi = t186;

    // 0x140f8274a: and ebx, 0x3ff
    rbx = t187;

    // 0x140f82753: adc sil, 0
    rsi = t188;

    // 0x140f82757: movzx esi, sil
    rsi = t189;

    // 0x140f8275b: shl esi, 0xa
    rsi = t190;

    // 0x140f8275e: or esi, ebx
    rsi = t191;

    // 0x140f82760: movzx esi, si
    rsi = t192;

    // 0x140f82767: add esi, eax
    rsi = t193;

    // 0x140f82769: and esi, edx
    rsi = t194;

    // 0x140f8276b: shr eax, 0x14
    rax = t195;

    // 0x140f82770: adc ax, 0
    rax = t196;

    // 0x140f82774: shl eax, 0x14
    rax = t197;

    // 0x140f82777: or eax, esi
    rax = t198;

    // 0x140f82783: imul rcx, rax
    rcx = t199;

    // 0x140f82791: imul rdx, rax
    rdx = t200;

    // 0x140f82795: mov rax, qword ptr [rbp - 0x68]
    rax = v3777;

    // 0x140f82799: sub rcx, rax
    rcx = t201;

    // 0x140f827a1: add rax, rcx
    rax = v7477;

    // 0x140f827a4: sub rdx, rax
    rdx = t202;

    // 0x140f827a7: mov rdi, rax
    rdi = v7491;

    // 0x140f827aa: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6322;

    // 0x140f827b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6641;

    // 0x140f827b6: or rsi, qword ptr [rbp - 0x10]
    rsi = v6575;

    // 0x140f827ba: mov rax, rsi
    rax = v7517;

    // 0x140f827bd: mov r14, rsi
    r14 = v7517;

    // 0x140f827c4: mov r13, qword ptr [rbp - 0x30]
    r13 = v6988;

    // 0x140f827c8: or rax, r13
    rax = v7539;

    // 0x140f827cb: add rcx, rdx
    rcx = v7511;

    // 0x140f827d5: mov rsi, r8
    rsi = v7307;

    // 0x140f827d8: sub rsi, rdi
    rsi = t203;

    // 0x140f827db: lea rax, [rdi + rdx]
    rax = v7507;

    // 0x140f827df: sub rsi, rdx
    rsi = v7570;

    // 0x140f827e2: add rax, rcx
    rax = v7578;

    // 0x140f827e5: sub rsi, rcx
    rsi = v7580;

    // 0x140f827ec: add rsi, rax
    rsi = v7588;

    // 0x140f827ef: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140f827ff: mov r10, r12
    r10 = v7616;

    // 0x140f82810: mov r15, qword ptr [rbp - 0x48]
    r15 = v3751;

    // 0x140f82814: imul rdi, r15
    rdi = t204;

    // 0x140f82822: sete cl
    rcx = t205;

    // 0x140f82825: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5495;

    // 0x140f82829: and esi, ecx
    rsi = t206;

    // 0x140f8282f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3327;

    // 0x140f82836: or rdx, rsi
    rdx = t207;

    // 0x140f82839: or rdx, rbx
    rdx = v7692;

    // 0x140f8283c: imul rdx, r15
    rdx = t208;

    // 0x140f8284a: mov rcx, rdx
    rcx = v7706;

    // 0x140f8284d: imul rcx, rsi
    rcx = t209;

    // 0x140f82851: add rcx, rdi
    rcx = t210;

    // 0x140f82854: imul rdx, rax
    rdx = t211;

    // 0x140f8285c: imul r8, r15
    r8 = t212;

    // 0x140f82860: imul r15, rsi
    r15 = t213;

    // 0x140f8286e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x140f82886: add r8, rax
    r8 = t214;

    // 0x140f82889: add r8, rdx
    r8 = t215;

    // 0x140f8288c: add r15, rdx
    r15 = t216;

    // 0x140f82893: add rcx, r8
    rcx = v7718;

    // 0x140f82896: mov rdx, r15
    rdx = v7788;

    // 0x140f82899: sub rdx, r8
    rdx = v7808;

    // 0x140f8289c: mov rdi, r11
    rdi = v7266;

    // 0x140f8289f: mov r14, r11
    r14 = v7266;

    // 0x140f828a2: or rdi, r13
    rdi = v7539;

    // 0x140f828a9: mov r9, rdi
    r9 = v7822;

    // 0x140f828b0: add rdx, rcx
    rdx = v7800;

    // 0x140f828c5: mov r8, rsi
    r8 = v7742;

    // 0x140f828c8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3764;

    // 0x140f82915: or r15, r11
    r15 = v7935;

    // 0x140f82918: imul rsi, r15
    rsi = v7888;

    // 0x140f82923: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6148;

    // 0x140f8292a: shl rcx, 0x1f
    rcx = t217;

    // 0x140f8292e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6087;

    // 0x140f82935: or rsi, rcx
    rsi = t218;

    // 0x140f82938: movzx edx, byte ptr [rbp - 1]
    rdx = t219;

    // 0x140f8293c: shl rdx, 0x3e
    rdx = t220;

    // 0x140f8294a: and rsi, rcx
    rsi = t221;

    // 0x140f8294d: or rsi, rdx
    rsi = t222;

    // 0x140f8295a: imul rdx, rsi
    rdx = t223;

    // 0x140f8295e: mov rcx, rsi
    rcx = v8010;

    // 0x140f8296b: imul rsi, rcx
    rsi = t224;

    // 0x140f8296f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3790;

    // 0x140f82976: sub rdx, rcx
    rdx = t225;

    // 0x140f82979: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5619;

    // 0x140f82981: sub rax, rcx
    rax = t226;

    // 0x140f82984: lea r8, [rdx + rcx]
    r8 = v8031;

    // 0x140f82988: sub rsi, r8
    rsi = t227;

    // 0x140f8298b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6322;

    // 0x140f82993: add r8, rsi
    r8 = v8055;

    // 0x140f82996: sub rax, rdx
    rax = v8047;

    // 0x140f82999: sub rax, rsi
    rax = v8079;

    // 0x140f8299c: add rsi, rdx
    rsi = v8043;

    // 0x140f8299f: mov r11, qword ptr [rbp - 0x68]
    r11 = v7517;

    // 0x140f829a7: add r8, rax
    r8 = v8071;

    // 0x140f829aa: add rsi, rax
    rsi = v8105;

    // 0x140f829b4: add rsi, r8
    rsi = v8109;

    // 0x140f829da: mov r9, qword ptr [rbp - 0x70]
    r9 = v3578;

    // 0x140f829e2: mov r8, qword ptr [rbp - 0x80]
    r8 = v4111;

    // 0x140f829ed: lea rsi, [rdx + r8]
    rsi = v8170;

    // 0x140f829f1: mov rdi, r8
    rdi = v8170;

    // 0x140f829f7: mov r8, r9
    r8 = v8188;

    // 0x140f829fe: add rdx, r8
    rdx = v8198;

    // 0x140f82a01: sub rax, rdx
    rax = v8158;

    // 0x140f82a07: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4622;

    // 0x140f82a0e: sub rdi, rdx
    rdi = v8226;

    // 0x140f82a11: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5113;

    // 0x140f82a18: sub rcx, rdx
    rcx = v8236;

    // 0x140f82a20: add r8, rdi
    r8 = v8246;

    // 0x140f82a23: sub rax, rdi
    rax = v8218;

    // 0x140f82a26: sub rcx, rdi
    rcx = v8238;

    // 0x140f82a29: add rsi, r8
    rsi = v8184;

    // 0x140f82a2c: mov rdx, r9
    rdx = v8188;

    // 0x140f82a2f: sub rdx, r8
    rdx = v8282;

    // 0x140f82a32: mov r8, qword ptr [rbp - 0x18]
    r8 = v6641;

    // 0x140f82a3a: add rsi, rax
    rsi = v8274;

    // 0x140f82a3d: sub rcx, rax
    rcx = v8266;

    // 0x140f82a40: sub rdx, rax
    rdx = v8284;

    // 0x140f82a43: mov r9, qword ptr [rbp - 0x30]
    r9 = v6988;

    // 0x140f82a4b: add rsi, rcx
    rsi = v8298;

    // 0x140f82a4e: sub rdx, rcx
    rdx = v8314;

    // 0x140f82a51: mov rdi, r14
    rdi = v7820;

    // 0x140f82a58: add rdx, rsi
    rdx = v8328;

    // 0x140f82a62: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3803;

    // 0x140f82a69: sub rcx, r12
    rcx = t228;

    // 0x140f82a76: add rax, rcx
    rax = t229;

    // 0x140f82a79: imul rax, r15
    rax = v8381;

    // 0x140f82a8a: add rdx, rax
    rdx = t230;

    // 0x140f82a94: mov r14, r10
    r14 = v7640;

    // 0x140f82aa1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7395;

    // 0x140f82aa5: imul rax, rdx
    rax = t231;

    // 0x140f82ab3: imul rcx, rdx
    rcx = t232;

    // 0x140f82ab7: add rcx, qword ptr [rbp - 0x108]
    rcx = v8434;

    // 0x140f82abe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3327;

    // 0x140f82ac5: or rdx, r11
    rdx = v8446;

    // 0x140f82ac8: or rdx, r9
    rdx = v8448;

    // 0x140f82acb: or rdx, qword ptr [rbp - 0x28]
    rdx = t233;

    // 0x140f82acf: or rdx, rdi
    rdx = v8462;

    // 0x140f82ad2: mov r10, rdi
    r10 = v8344;

    // 0x140f82ad5: or rdx, rbx
    rdx = v8469;

    // 0x140f82ad8: imul rdx, rcx
    rdx = t234;

    // 0x140f82adc: add rdx, rax
    rdx = t235;

    // 0x140f82ae6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5453;

    // 0x140f82aed: lea eax, [rcx + 2]
    rax = t236;

    // 0x140f82af5: and eax, edx
    rax = t237;

    // 0x140f82af7: mov rdx, rcx
    rdx = v8508;

    // 0x140f82afa: mov rdi, rcx
    rdi = v8508;

    // 0x140f82afd: shr rdx, 0x1f
    rdx = t238;

    // 0x140f82b06: setb cl
    rcx = t239;

    // 0x140f82b09: add edx, ecx
    rdx = t240;

    // 0x140f82b0b: mov rsi, rdx
    rsi = v8552;

    // 0x140f82b0e: shl rsi, 0x1f
    rsi = t241;

    // 0x140f82b12: or rax, rsi
    rax = t242;

    // 0x140f82b15: shr rdi, 0x3e
    rdi = t243;

    // 0x140f82b1f: sete dl
    rdx = t244;

    // 0x140f82b22: and cl, dl
    rcx = t245;

    // 0x140f82b24: add cl, dil
    rcx = t246;

    // 0x140f82b31: and rax, rdx
    rax = t247;

    // 0x140f82b34: movzx ecx, cl
    rcx = t248;

    // 0x140f82b37: shl rcx, 0x3e
    rcx = t249;

    // 0x140f82b3b: or rax, rcx
    rax = t250;

    // 0x140f82b48: imul rcx, rax
    rcx = t251;

    // 0x140f82b56: imul rdx, rax
    rdx = t252;

    // 0x140f82b67: add rcx, rax
    rcx = t253;

    // 0x140f82b6a: mov r15, qword ptr [rbp - 0x20]
    r15 = v5619;

    // 0x140f82b72: add rdx, rax
    rdx = t254;

    // 0x140f82b75: sub rdx, rcx
    rdx = v8670;

    // 0x140f82b7c: add r13, rcx
    r13 = v7917;

    // 0x140f82b7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7744;

    // 0x140f82b86: sub rsi, rdx
    rsi = v8700;

    // 0x140f82b89: mov rdi, rsi
    rdi = v8708;

    // 0x140f82b9d: add rax, qword ptr [rbp - 0xa0]
    rax = t255;

    // 0x140f82ba4: sub rax, rcx
    rax = v8732;

    // 0x140f82ba7: sub rax, rdx
    rax = v8740;

    // 0x140f82baa: sub rax, rsi
    rax = v8748;

    // 0x140f82bb2: add r13, rdx
    r13 = v8690;

    // 0x140f82bb5: add r13, rsi
    r13 = v8768;

    // 0x140f82bc5: add rcx, rax
    rcx = v8786;

    // 0x140f82bee: add rax, rcx
    rax = v8815;

    // 0x140f82bf1: add rcx, qword ptr [rbp - 0x40]
    rcx = v7158;

    // 0x140f82bf9: sub rcx, rax
    rcx = v8837;

    // 0x140f82c17: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3725;

    // 0x140f82c1e: add rcx, rax
    rcx = v8873;

    // 0x140f82c32: add rax, rdx
    rax = v8891;

    // 0x140f82c46: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t256;

    // 0x140f82c58: add rax, rcx
    rax = t257;

    // 0x140f82c5f: sub rcx, rax
    rcx = v8924;

    // 0x140f82c6c: add rdx, rcx
    rdx = t258;

    // 0x140f82c6f: add rdx, 0x511d2
    rdx = t259;

    // 0x140f82c7a: sub rcx, rdx
    rcx = v8942;

    // 0x140f82c87: add rsi, rcx
    rsi = t260;

    // 0x140f82c8f: sub rcx, rsi
    rcx = v8972;

    // 0x140f82c9c: add rdi, rcx
    rdi = t261;

    // 0x140f82ca3: sub rcx, rdi
    rcx = v8994;

    // 0x140f82cb0: add r8, rcx
    r8 = t262;

    // 0x140f82cb7: sub rcx, r8
    rcx = v9016;

    // 0x140f82cc4: add r9, rcx
    r9 = t263;

    // 0x140f82ccb: add rax, qword ptr [rbp - 0x110]
    rax = v3282;

    // 0x140f82cd2: add rax, rdx
    rax = v9060;

    // 0x140f82cd5: add rax, rsi
    rax = v9068;

    // 0x140f82cd8: add rax, rdi
    rax = v9076;

    // 0x140f82cdb: add rax, r8
    rax = v9084;

    // 0x140f82cde: add rax, r9
    rax = v9092;

    // 0x140f82ceb: add rcx, rax
    rcx = t264;

    // 0x140f82cee: add rcx, qword ptr [rbp - 0x50]
    rcx = t265;

    // 0x140f82cf2: mov r12, r14
    r12 = v8422;

    // 0x140f82cfc: pop rbp
    rbp = v2057;

    // 0x14038e736: mov rsp, r12
    rsp = v9126;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7608;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7846;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7953;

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
    r9 = v8137;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8350;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8403;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8489;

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
    rdx = v8794;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038e746: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x14043842b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a58cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a58de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f81946: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f81995: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6d9a43a93efb039;

    // 0x140f81998: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140f819a8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6d9a43a93efb03a;

    // 0x140f819bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdda66c246d3b998e;

    // 0x140f819c6: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x140f819dc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdda66c246d3b998d;

    // 0x140f819e8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x140f81a77: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x140f81a9d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t357;
    *(uint8_t*)0x7fff001fee0e = t358;
    *(uint8_t*)0x7fff001fee0d = t359;
    *(uint8_t*)0x7fff001fee0c = t360;
    *(uint8_t*)0x7fff001fee0b = t361;
    *(uint8_t*)0x7fff001fee0a = t362;
    *(uint8_t*)0x7fff001fee09 = t363;
    *(uint64_t*)0x7fff001fee08 = v3069;

    // 0x140f81af0: cmp r10, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x140f81afc: and edi, esi
    *(bytes<0>*)<sym> = t365;

    // 0x140f81afe: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint8_t*)0x7fff001fed7b = t370;
    *(uint8_t*)0x7fff001fed7a = t371;
    *(uint8_t*)0x7fff001fed79 = t372;
    *(uint64_t*)0x7fff001fed78 = v3258;

    // 0x140f81b1b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t373;
    *(uint8_t*)0x7fff001fed26 = t374;
    *(uint8_t*)0x7fff001fed25 = t375;
    *(uint8_t*)0x7fff001fed24 = t376;
    *(uint8_t*)0x7fff001fed23 = t377;
    *(uint8_t*)0x7fff001fed22 = t378;
    *(uint8_t*)0x7fff001fed21 = t379;
    *(uint64_t*)0x7fff001fed20 = v3282;

    // 0x140f81b3b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xe56ab4396fa7a333;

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
    *(bytes<0>*)<sym> = 0xe56ab4396fa7a334;

    // 0x140f81b58: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x12;
    *(uint8_t*)0x7fff001fedbe = 0xe0;
    *(uint8_t*)0x7fff001fedbd = 0xa7;
    *(uint8_t*)0x7fff001fedbc = 0x22;
    *(uint8_t*)0x7fff001fedbb = 0x69;
    *(uint8_t*)0x7fff001fedba = 0x75;
    *(uint8_t*)0x7fff001fedb9 = 0x47;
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
    *(uint8_t*)0x7fff001fedd7 = t380;
    *(uint8_t*)0x7fff001fedd6 = t381;
    *(uint8_t*)0x7fff001fedd5 = t382;
    *(uint8_t*)0x7fff001fedd4 = t383;
    *(uint8_t*)0x7fff001fedd3 = t384;
    *(uint8_t*)0x7fff001fedd2 = t385;
    *(uint8_t*)0x7fff001fedd1 = t386;
    *(uint64_t*)0x7fff001fedd0 = v3738;

    // 0x140f81c8f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t387;
    *(uint8_t*)0x7fff001fedee = t388;
    *(uint8_t*)0x7fff001feded = t389;
    *(uint8_t*)0x7fff001fedec = t390;
    *(uint8_t*)0x7fff001fedeb = t391;
    *(uint8_t*)0x7fff001fedea = t392;
    *(uint8_t*)0x7fff001fede9 = t393;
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
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v3777;

    // 0x140f81cb3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t401;
    *(uint8_t*)0x7fff001fed8e = t402;
    *(uint8_t*)0x7fff001fed8d = t403;
    *(uint8_t*)0x7fff001fed8c = t404;
    *(uint8_t*)0x7fff001fed8b = t405;
    *(uint8_t*)0x7fff001fed8a = t406;
    *(uint8_t*)0x7fff001fed89 = t407;
    *(uint64_t*)0x7fff001fed88 = v3790;

    // 0x140f81cc2: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t408;
    *(uint8_t*)0x7fff001fed36 = t409;
    *(uint8_t*)0x7fff001fed35 = t410;
    *(uint8_t*)0x7fff001fed34 = t411;
    *(uint8_t*)0x7fff001fed33 = t412;
    *(uint8_t*)0x7fff001fed32 = t413;
    *(uint8_t*)0x7fff001fed31 = t414;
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
    *(uint8_t*)0x7fff001fed97 = t415;
    *(uint8_t*)0x7fff001fed96 = t416;
    *(uint8_t*)0x7fff001fed95 = t417;
    *(uint8_t*)0x7fff001fed94 = t418;
    *(uint8_t*)0x7fff001fed93 = t419;
    *(uint8_t*)0x7fff001fed92 = t420;
    *(uint8_t*)0x7fff001fed91 = t421;
    *(uint64_t*)0x7fff001fed90 = v3829;

    // 0x140f81cf5: mov qword ptr [rdi + r9], r14
    *(uint8_t*)0x7fff001fed1f = t422;
    *(uint8_t*)0x7fff001fed1e = t423;
    *(uint8_t*)0x7fff001fed1d = t424;
    *(uint8_t*)0x7fff001fed1c = t425;
    *(uint8_t*)0x7fff001fed1b = t426;
    *(uint8_t*)0x7fff001fed1a = t427;
    *(uint8_t*)0x7fff001fed19 = t428;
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
    *(uint8_t*)0x7fff001feddf = t429;
    *(uint8_t*)0x7fff001fedde = t430;
    *(uint8_t*)0x7fff001feddd = t431;
    *(uint8_t*)0x7fff001feddc = t432;
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint64_t*)0x7fff001fedd8 = v5233;

    // 0x140f82164: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t436;
    *(uint8_t*)0x7fff001fed9e = t437;
    *(uint8_t*)0x7fff001fed9d = t438;
    *(uint8_t*)0x7fff001fed9c = t439;
    *(uint8_t*)0x7fff001fed9b = t440;
    *(uint8_t*)0x7fff001fed9a = t441;
    *(uint8_t*)0x7fff001fed99 = t442;
    *(uint64_t*)0x7fff001fed98 = v5453;

    // 0x140f82188: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5495;

    // 0x140f821c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v5573;

    // 0x140f821ec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5619;

    // 0x140f82306: mov r8d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x140f8230f: and r8d, r12d
    *(bytes<0>*)<sym> = t451;

    // 0x140f82312: lea r10d, [rdx + 0x7ffffffd]
    *(bytes<0>*)<sym> = t452;

    // 0x140f82319: and r10d, r12d
    *(bytes<0>*)<sym> = t453;

    // 0x140f8231e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x140f8232c: mov r10d, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x140f8232f: and r10d, r12d
    *(bytes<0>*)<sym> = t456;

    // 0x140f82332: lea r11d, [r8 + rdi]
    *(bytes<0>*)<sym> = t457;

    // 0x140f82336: dec r11d
    *(bytes<0>*)<sym> = t458;

    // 0x140f82339: and r11d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x140f8233c: cmp r10d, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x140f82351: mov qword ptr [r11 + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x88;
    *(uint8_t*)0x7fff001ff00d = 0x4b;
    *(uint8_t*)0x7fff001ff00c = 0x3e;
    *(uint8_t*)0x7fff001ff00b = 0xae;
    *(uint8_t*)0x7fff001ff00a = 0x53;
    *(uint8_t*)0x7fff001ff009 = 0x54;
    *(uint64_t*)0x7fff001ff008 = v5154;

    // 0x140f8235d: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t461;

    // 0x140f82375: and r11d, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x140f82378: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t463;
    *(uint8_t*)0x7fff001fed5e = t464;
    *(uint8_t*)0x7fff001fed5d = t465;
    *(uint8_t*)0x7fff001fed5c = t466;
    *(uint8_t*)0x7fff001fed5b = t467;
    *(uint8_t*)0x7fff001fed5a = t468;
    *(uint8_t*)0x7fff001fed59 = t469;
    *(uint64_t*)0x7fff001fed58 = v6087;

    // 0x140f82381: cmp r11d, eax
    *(bytes<0>*)<sym> = t470;

    // 0x140f82387: add r8d, edx
    *(bytes<0>*)<sym> = t471;

    // 0x140f8238a: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t472;

    // 0x140f82396: add r8d, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x140f82399: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t474;
    *(uint8_t*)0x7fff001fed6e = t475;
    *(uint8_t*)0x7fff001fed6d = t476;
    *(uint8_t*)0x7fff001fed6c = t477;
    *(uint8_t*)0x7fff001fed6b = t478;
    *(uint8_t*)0x7fff001fed6a = t479;
    *(uint8_t*)0x7fff001fed69 = t480;
    *(uint64_t*)0x7fff001fed68 = v6148;

    // 0x140f823a3: not eax
    *(bytes<0>*)<sym> = t481;

    // 0x140f823a5: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t482;

    // 0x140f823b2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t483;
    *(uint8_t*)0x7fff001fee2f = t483;

    // 0x140f823b9: mov esi, edi
    *(bytes<0>*)<sym> = t484;

    // 0x140f823cb: mov edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x140f82401: movzx ecx, dl
    *(bytes<0>*)<sym> = t486;

    // 0x140f8240a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6322;

    // 0x140f824e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6575;

    // 0x140f824ee: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6565;

    // 0x140f82517: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6641;

    // 0x140f8254a: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x6;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0xc1;
    *(uint8_t*)0x7fff001fed64 = 0x5d;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x34;
    *(uint8_t*)0x7fff001fed61 = 0x8c;
    *(uint64_t*)0x7fff001fed60 = v6712;

    // 0x140f82638: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6988;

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
    *(uint64_t*)0x7fff001fedf0 = v7158;

    // 0x140f82714: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v7278;

    // 0x140f82723: movzx esi, word ptr [rcx + rax]
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x140f8272b: imul eax, r8d, 0xaffdd6c7
    *(bytes<0>*)<sym> = t496;

    // 0x140f82739: and ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x140f8273d: shr edi, 8
    *(bytes<0>*)<sym> = t498;

    // 0x140f8274a: and ebx, 0x3ff
    *(bytes<0>*)<sym> = t499;

    // 0x140f82750: cmp bx, di
    *(bytes<0>*)<sym> = t500;

    // 0x140f82757: movzx esi, sil
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x140f8275b: shl esi, 0xa
    *(bytes<0>*)<sym> = t503;

    // 0x140f8275e: or esi, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x140f82760: movzx esi, si
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x140f82763: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t507;
    *(uint8_t*)0x7fff001fedde = t508;
    *(uint8_t*)0x7fff001feddd = t509;
    *(uint8_t*)0x7fff001feddc = t510;
    *(uint8_t*)0x7fff001feddb = t511;
    *(uint8_t*)0x7fff001fedda = t512;
    *(uint8_t*)0x7fff001fedd9 = t513;
    *(uint64_t*)0x7fff001fedd8 = v7395;

    // 0x140f82767: add esi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x140f82769: and esi, edx
    *(bytes<0>*)<sym> = t515;

    // 0x140f8276b: shr eax, 0x14
    *(bytes<0>*)<sym> = t516;

    // 0x140f8276e: cmp esi, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x140f82774: shl eax, 0x14
    *(bytes<0>*)<sym> = t518;

    // 0x140f82777: or eax, esi
    *(bytes<0>*)<sym> = t519;

    // 0x140f827c0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7517;

    // 0x140f827f6: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t520;
    *(uint8_t*)0x7fff001fee46 = t521;
    *(uint8_t*)0x7fff001fee45 = t522;
    *(uint8_t*)0x7fff001fee44 = t523;
    *(uint8_t*)0x7fff001fee43 = t524;
    *(uint8_t*)0x7fff001fee42 = t525;
    *(uint8_t*)0x7fff001fee41 = t526;
    *(uint64_t*)0x7fff001fee40 = v7286;

    // 0x140f827fa: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t527;
    *(uint8_t*)0x7fff001fee4e = t528;
    *(uint8_t*)0x7fff001fee4d = t529;
    *(uint8_t*)0x7fff001fee4c = t530;
    *(uint8_t*)0x7fff001fee4b = t531;
    *(uint8_t*)0x7fff001fee4a = t532;
    *(uint8_t*)0x7fff001fee49 = t533;
    *(uint64_t*)0x7fff001fee48 = v7608;

    // 0x140f8281a: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v5573;

    // 0x140f82829: and esi, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x140f8282b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t535;
    *(uint8_t*)0x7fff001fee0e = t536;
    *(uint8_t*)0x7fff001fee0d = t537;
    *(uint8_t*)0x7fff001fee0c = t538;
    *(uint8_t*)0x7fff001fee0b = t539;
    *(uint8_t*)0x7fff001fee0a = t540;
    *(uint8_t*)0x7fff001fee09 = t541;
    *(uint64_t*)0x7fff001fee08 = v7672;

    // 0x140f82875: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x11;
    *(uint8_t*)0x7fff001fedee = 0x33;
    *(uint8_t*)0x7fff001feded = 0x30;
    *(uint8_t*)0x7fff001fedec = 0xda;
    *(uint8_t*)0x7fff001fedeb = 0x5d;
    *(uint8_t*)0x7fff001fedea = 0x42;
    *(uint8_t*)0x7fff001fede9 = 0xdb;
    *(uint64_t*)0x7fff001fede8 = v7744;

    // 0x140f828ac: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7822;

    // 0x140f828b3: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t542;
    *(uint8_t*)0x7fff001fee76 = t543;
    *(uint8_t*)0x7fff001fee75 = t544;
    *(uint8_t*)0x7fff001fee74 = t545;
    *(uint8_t*)0x7fff001fee73 = t546;
    *(uint8_t*)0x7fff001fee72 = t547;
    *(uint8_t*)0x7fff001fee71 = t548;
    *(uint64_t*)0x7fff001fee70 = v7846;

    // 0x140f8291f: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7953;

    // 0x140f82938: movzx edx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t549;

    // 0x140f829b7: mov qword ptr [r10 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v8137;

    // 0x140f82a5b: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x88;
    *(uint8_t*)0x7fff001fef35 = 0x4b;
    *(uint8_t*)0x7fff001fef34 = 0x3e;
    *(uint8_t*)0x7fff001fef33 = 0xae;
    *(uint8_t*)0x7fff001fef32 = 0x53;
    *(uint8_t*)0x7fff001fef31 = 0x54;
    *(uint64_t*)0x7fff001fef30 = v8350;

    // 0x140f82a8d: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t557;
    *(uint8_t*)0x7fff001fef46 = t558;
    *(uint8_t*)0x7fff001fef45 = t559;
    *(uint8_t*)0x7fff001fef44 = t560;
    *(uint8_t*)0x7fff001fef43 = t561;
    *(uint8_t*)0x7fff001fef42 = t562;
    *(uint8_t*)0x7fff001fef41 = t563;
    *(uint64_t*)0x7fff001fef40 = v8403;

    // 0x140f82adf: mov qword ptr [r14 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = t564;
    *(uint8_t*)0x7fff001fef6e = t565;
    *(uint8_t*)0x7fff001fef6d = t566;
    *(uint8_t*)0x7fff001fef6c = t567;
    *(uint8_t*)0x7fff001fef6b = t568;
    *(uint8_t*)0x7fff001fef6a = t569;
    *(uint8_t*)0x7fff001fef69 = t570;
    *(uint64_t*)0x7fff001fef68 = v8489;

    // 0x140f82aed: lea eax, [rcx + 2]
    *(bytes<0>*)<sym> = t571;

    // 0x140f82af5: and eax, edx
    *(bytes<0>*)<sym> = t572;

    // 0x140f82b03: cmp eax, 2
    *(bytes<0>*)<sym> = t573;

    // 0x140f82b09: add edx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x140f82b19: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t575;

    // 0x140f82b34: movzx ecx, cl
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x140f82bc8: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xc0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8794;

    // 0x140f82c35: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0x73;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0xa5;
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x6e;
    *(uint8_t*)0x7fff001fefd9 = 0xdf;
    *(uint64_t*)0x7fff001fefd8 = v8903;

    // 0x14038e739: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x14038e73e;

    // 0x14038e746: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x14038e74a;

    // 0xeb884b3eae536a0e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = 0x7e;
```
