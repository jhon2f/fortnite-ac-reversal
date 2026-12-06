# Devirtualized pseudocode — chain driver_1404355d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404355d1` |
| seed | `0x3af7788720920971` |
| insns_emulated | `4000` |
| expected_insns | `2495` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe373e6a875cf5190` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2183 |
| raw mem_writes | 5560 |
| stmts after lifting | 4991 |
| constant-only writes before fold | 2915 |
| constant-only writes after fold  | 2915 |
| byte-stores coalesced | 287 |
| stmts killed by DCE | 1901 |
| CSE duplicate RHS avoided | 155 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.99 |

## Final register state (meta.final_regs)

```
   rax = 0xdba401ba11943b8
   rcx = 0x6d8f5bf07a7df805
   rdx = 0xe373e6a875cf4680
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe373e6a875cf5192
```

## CSE common sub-expressions

```
    t1 = (v2827 - v2838)
    t2 = (v2831 + v2840)
    t3 = (v2856 + v2848)
    t4 = (v2883 + v2840)
    t5 = (v2898 + v2890)
    t6 = (v2942 + v2840)
    t7 = (v2957 + v2949)
    t8 = (v2984 + v2840)
    t9 = (v2999 + v2991)
   t10 = (v3026 + v2840)
   t11 = (v3041 + v3033)
   t12 = (v3253 - v3260)
   t13 = (v3270 + v3262)
   t14 = (v5223 >> 0x2)
   t15 = zext<?>(v5232)
   t16 = (v5233 * v5215)
   t17 = zext<?>(v5263)
   t18 = zext<?>(v5319)
   t19 = zext<?>(v5322)
   t20 = zext<?>(v5359)
   t21 = zext<?>(v5373)
   t22 = zext<?>(v5420)
   t23 = zext<?>(v5425)
   t24 = zext<?>(v5433)
   t25 = zext<?>(v5443)
   t26 = zext<?>(v5455)
   t27 = zext<?>(v5463)
   t28 = zext<?>(v5472)
   t29 = zext<?>(v5475)
   t30 = zext<?>(v5483)
   t31 = concat(extract<63:16>(v5500), (extract<15:0>(v5322) + zext<?>(v5494)))
   t32 = zext<?>(v5518)
   t33 = zext<?>(v5529)
   t34 = zext<?>(v5534)
   t35 = zext<?>(v5544)
   t36 = concat(0x0, (((~(v5572) & ~(v5576)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5588)
   t38 = concat(extract<63:16>(v5500), ((extract<15:0>(v5322) + zext<?>(v5494)) + zext<?>(v5582)))
   t39 = zext<?>(v5599)
   t40 = zext<?>(v5714)
   t41 = zext<?>(v6933)
   t42 = (v7255 >> 0x1d)
   t43 = zext<?>(v7264)
   t44 = concat(extract<63:8>(v7265), extract<7:0>(v7257))
   t45 = concat(extract<63:8>(v7257), 0x0)
   t46 = zext<?>(v7383)
   t47 = concat(extract<63:8>(v7384), extract<7:0>(v7257))
   t48 = zext<?>(v7394)
   t49 = zext<?>(v7432)
   t50 = concat(extract<63:8>(v7433), (extract<7:0>(v7257) & 0x1))
   t51 = concat(extract<63:8>(v7433), (0x2 * (extract<7:0>(v7257) & 0x1)))
   t52 = zext<?>(v7450)
   t53 = concat(extract<63:8>(v7451), (extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))))
   t54 = zext<?>(v7686)
   t55 = concat(extract<63:8>(v7687), 0x0)
   t56 = concat(0x0, extract<7:0>(v7257))
   t57 = concat(0x0, (extract<7:0>(v7257) & 0x7))
   t58 = concat(extract<63:8>(v7395), (extract<7:0>(v7257) & 0x7))
   t59 = zext<?>(v7847)
   t60 = concat(extract<63:8>(v7848), (extract<7:0>(v7257) & 0x7))
   t61 = zext<?>(v7861)
   t62 = concat(extract<63:8>(v7862), (extract<7:0>(v7257) & 0x7))
   t63 = zext<?>(v7875)
   t64 = concat(extract<63:8>(v7876), ((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) & 0x7))
   t65 = concat(extract<63:8>(v7451), ((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1))
   t66 = concat(extract<63:8>(v7451), (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7))
   t67 = concat(extract<63:8>(v7395), 0x0)
   t68 = zext<?>(v8063)
   t69 = concat(extract<63:8>(v7265), (extract<7:0>(v7257) >> 0x2))
   t70 = concat(extract<63:8>(v7265), 0x0)
   t71 = concat(extract<63:8>(v7384), (extract<7:0>(v7257) + 0x1))
   t72 = concat(extract<63:8>(v7384), ((extract<7:0>(v7257) + 0x1) & 0x7))
   t73 = concat(extract<63:8>(v7395), zext<?>(v8282))
   t74 = concat(extract<63:8>(v7395), (zext<?>(v8282) + zext<?>(v8298)))
   t75 = concat(0x0, ((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) & 0x7))
   t76 = concat(0x0, ((v8320 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v7395), ((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)))
   t79 = zext<?>(v8350)
   t80 = concat(extract<63:8>(v8351), (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) & 0x1))
   t81 = zext<?>(v8360)
   t82 = concat(extract<63:8>(v7395), (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) + ((v8320 == 0) ? 0x1 : 0x0)))
   t83 = concat(extract<63:8>(v7395), ((((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) + ((v8320 == 0) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) & 0x1)))
   t84 = concat(extract<63:8>(v8361), (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3))
   t85 = zext<?>(v8386)
   t86 = concat(extract<63:8>(v8389), (extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))
   t87 = concat(extract<63:8>(v8389), ((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)))
   t88 = zext<?>(v8407)
   t89 = concat(extract<63:8>(v8389), (((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) << 0x3))
   t90 = concat(extract<63:8>(v8389), ((((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) << 0x3) | (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7)))
   t91 = zext<?>(v8424)
   t92 = concat(extract<63:8>(v8408), (((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) & 0x7))
   t93 = concat(extract<63:8>(v7395), ~(((((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) + ((v8320 == 0) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) & 0x1))))
   t94 = concat(0x0, ((v8441 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v8387), (extract<7:0>((0x4 + v8371)) & 0x7))
   t97 = concat(extract<63:8>(v8389), ((v8461 == 1) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v8389), (((v8461 == 1) ? 0x1 : 0x0) | (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0))))
   t99 = concat(extract<63:8>(v8361), ((((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3) + (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))
  t100 = concat(extract<63:8>(v8361), -(((((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3) + (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0))))
  t101 = concat(extract<63:8>(v8361), ((v8497 == 1) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v8361), (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, (((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v8524)
  t105 = zext<?>(v8532)
  t106 = zext<?>(v8543)
  t107 = zext<?>(v8554)
  t108 = concat(0x0, ((((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0) | (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0))))
  t109 = concat(extract<63:8>(v8389), ((((v8461 == 1) ? 0x1 : 0x0) | (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0))) - ((((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0) | (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))))
  t110 = concat(extract<63:8>(v8389), (((((v8461 == 1) ? 0x1 : 0x0) | (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0))) - ((((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0) | (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))) << 0x6))
  t111 = concat(extract<63:8>(v8425), (((((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) << 0x3) | (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7)) & 0x3f))
  t112 = concat(extract<63:8>(v8425), ((((((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) << 0x3) | (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7)) & 0x3f) | (((((v8461 == 1) ? 0x1 : 0x0) | (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0))) - ((((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0) | (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))) << 0x6)))
  t113 = zext<?>(v8621)
  t114 = zext<?>(v9673)
  t115 = concat(extract<63:16>(v9663), (extract<15:0>(v5322) + zext<?>(v9678)))
  t116 = zext<?>(v9806)
  t117 = zext<?>(v9851)
  t118 = concat(extract<63:16>(v9807), (extract<15:0>(v5322) + zext<?>(v9678)))
  t119 = zext<?>(v9875)
  t120 = zext<?>(v9884)
  t121 = zext<?>(v9891)
  t122 = zext<?>(v9903)
  t123 = concat(extract<63:16>(v9892), (extract<15:0>(v9891) + zext<?>(v9915)))
  t124 = concat(extract<63:16>(v9941), ((extract<15:0>(v5322) + zext<?>(v9678)) + zext<?>(v9935)))
  t125 = zext<?>(v9951)
  t126 = zext<?>(v9960)
  t127 = zext<?>(v9968)
  t128 = zext<?>(v9978)
  t129 = concat(extract<63:8>(v9923), ((((((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) << 0x3) | (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7)) & 0x3f) | (((((v8461 == 1) ? 0x1 : 0x0) | (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0))) - ((((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0) | (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))) << 0x6)))
  t130 = zext<?>(v9989)
  t131 = zext<?>(v9999)
  t132 = zext<?>(v10002)
  t133 = zext<?>(v10023)
  t134 = zext<?>(v10034)
  t135 = zext<?>(v10045)
  t136 = zext<?>(v10053)
  t137 = zext<?>(v10065)
  t138 = zext<?>(v10073)
  t139 = zext<?>(v10083)
  t140 = zext<?>(v10093)
  t141 = zext<?>(v10101)
  t142 = zext<?>(v10110)
  t143 = zext<?>(v10121)
  t144 = zext<?>(v10131)
  t145 = zext<?>(v10142)
  t146 = concat(extract<63:16>(v10054), (extract<15:0>(v10053) + zext<?>(v10152)))
  t147 = zext<?>(v10174)
  t148 = concat(extract<63:16>(v10143), ((extract<15:0>(v10142) + (extract<15:0>(v5322) + zext<?>(v9678))) + zext<?>(v10168)))
  t149 = zext<?>(v10185)
  t150 = zext<?>(v10194)
  t151 = zext<?>(v10202)
  t152 = zext<?>(v10205)
  t153 = zext<?>(v10213)
  t154 = concat(extract<63:16>(v10206), (extract<15:0>(v10205) + zext<?>(v10223)))
  t155 = concat(extract<63:16>(v10186), (extract<15:0>(v10185) + zext<?>(v10239)))
  t156 = zext<?>(v10253)
  t157 = zext<?>(v10262)
  t158 = zext<?>(v10270)
  t159 = zext<?>(v10278)
  t160 = zext<?>(v10291)
  t161 = zext<?>(v10299)
  t162 = zext<?>(v10307)
  t163 = zext<?>(v10312)
  t164 = zext<?>(v10317)
  t165 = zext<?>(v10328)
  t166 = zext<?>(v10333)
  t167 = zext<?>(v10343)
  t168 = zext<?>(v10351)
  t169 = zext<?>(v10354)
  t170 = concat(extract<63:16>(v10355), (extract<15:0>(v10354) + zext<?>(v10364)))
  t171 = zext<?>(v10380)
  t172 = zext<?>(v10385)
  t173 = zext<?>(v10393)
  t174 = zext<?>(v10401)
  t175 = zext<?>(v10409)
  t176 = zext<?>(v10419)
  t177 = zext<?>(v10427)
  t178 = zext<?>(v10430)
  t179 = zext<?>(v10441)
  t180 = zext<?>(v10449)
  t181 = zext<?>(v10457)
  t182 = zext<?>(v10466)
  t183 = zext<?>(v10475)
  t184 = zext<?>(v10486)
  t185 = zext<?>(v10495)
  t186 = zext<?>(v10505)
  t187 = zext<?>(v10515)
  t188 = concat(extract<63:16>(v10450), (extract<15:0>(v10449) + zext<?>(v10527)))
  t189 = concat(extract<63:16>(v10496), ((extract<15:0>(v10495) + (extract<15:0>(v10354) + zext<?>(v10364))) + zext<?>(v10560)))
  t190 = zext<?>(v10574)
  t191 = zext<?>(v10585)
  t192 = zext<?>(v10593)
  t193 = zext<?>(v10596)
  t194 = zext<?>(v10605)
  t195 = zext<?>(v10613)
  t196 = zext<?>(v10622)
  t197 = zext<?>(v10633)
  t198 = zext<?>(v10642)
  t199 = zext<?>(v10650)
  t200 = zext<?>(v10660)
  t201 = zext<?>(v10668)
  t202 = zext<?>(v10677)
  t203 = zext<?>(v10688)
  t204 = zext<?>(v10697)
  t205 = concat(extract<63:16>(v10623), ((extract<15:0>(v10622) + 0x2a8d) + zext<?>(v10707)))
  t206 = zext<?>(v10721)
  t207 = concat(extract<63:16>(v10623), (((extract<15:0>(v10622) + 0x2a8d) + zext<?>(v10707)) - zext<?>(v10731)))
  t208 = zext<?>(v10745)
  t209 = zext<?>(v10753)
  t210 = zext<?>(v10763)
  t211 = zext<?>(v10771)
  t212 = zext<?>(v10779)
  t213 = zext<?>(v10784)
  t214 = zext<?>(v10789)
  t215 = zext<?>(v10792)
  t216 = zext<?>(v10801)
  t217 = zext<?>(v10812)
  t218 = zext<?>(v10824)
  t219 = concat(extract<63:8>(v10832), (extract<7:0>(v10824) & 0x1))
  t220 = concat(extract<63:8>(v10832), (0x2 * (extract<7:0>(v10824) & 0x1)))
  t221 = zext<?>(v10849)
  t222 = concat(extract<63:8>(v10850), (extract<7:0>((0x1 + v10825)) - (0x2 * (extract<7:0>(v10824) & 0x1))))
  t223 = zext<?>(v10864)
  t224 = concat(extract<63:8>(v10872), (extract<7:0>(v10824) & 0x7))
  t225 = concat(extract<63:8>(v10852), (extract<7:0>((0x1 + v10825)) & 0x7))
  t226 = zext<?>(v10903)
  t227 = concat(extract<63:8>(v10911), (extract<7:0>(v10903) & 0x7))
  t228 = concat(extract<63:8>(v10904), (extract<7:0>(v10903) + zext<?>(v10922)))
  t229 = zext<?>(v10936)
  t230 = concat(extract<63:8>(v10937), ((extract<7:0>(v10903) + zext<?>(v10922)) & 0x7))
  t231 = concat(extract<63:8>(v10850), ((extract<7:0>((0x1 + v10825)) - (0x2 * (extract<7:0>(v10824) & 0x1))) & 0x7))
  t232 = concat(extract<63:8>(v10904), ((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)))
  t233 = zext<?>(v10969)
  t234 = concat(extract<63:8>(v10904), (((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)) << 0x3))
  t235 = concat(extract<63:8>(v10904), ((((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)) << 0x3) | ((extract<7:0>((0x1 + v10825)) - (0x2 * (extract<7:0>(v10824) & 0x1))) & 0x7)))
  t236 = zext<?>(v10986)
  t237 = concat(extract<63:8>(v10970), (((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)) & 0x7))
  t238 = zext<?>(v10998)
  t239 = concat(extract<63:8>(v10999), (extract<7:0>(v10998) + zext<?>(v11008)))
  t240 = concat(extract<63:8>(v10999), ((extract<7:0>(v10998) + zext<?>(v11008)) - zext<?>(v11030)))
  t241 = concat(extract<63:8>(v10999), (((extract<7:0>(v10998) + zext<?>(v11008)) - zext<?>(v11030)) << 0x6))
  t242 = concat(extract<63:8>(v10987), (((((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)) << 0x3) | ((extract<7:0>((0x1 + v10825)) - (0x2 * (extract<7:0>(v10824) & 0x1))) & 0x7)) & 0x3f))
  t243 = concat(extract<63:8>(v10987), ((((((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)) << 0x3) | ((extract<7:0>((0x1 + v10825)) - (0x2 * (extract<7:0>(v10824) & 0x1))) & 0x7)) & 0x3f) | (((extract<7:0>(v10998) + zext<?>(v11008)) - zext<?>(v11030)) << 0x6)))
  t244 = zext<?>(v11133)
  t245 = concat(extract<63:16>(v11134), (extract<15:0>(v11133) + zext<?>(v11143)))
  t246 = zext<?>(v11168)
  t247 = zext<?>(v11173)
  t248 = zext<?>(v11181)
  t249 = zext<?>(v11190)
  t250 = zext<?>(v11200)
  t251 = zext<?>(v11208)
  t252 = zext<?>(v11218)
  t253 = zext<?>(v11227)
  t254 = zext<?>(v11235)
  t255 = zext<?>(v11243)
  t256 = zext<?>(v11251)
  t257 = zext<?>(v11270)
  t258 = concat(extract<63:16>(v11286), (extract<15:0>(v11251) + zext<?>(v11280)))
  t259 = zext<?>(v11296)
  t260 = concat(extract<63:16>(v11286), ((extract<15:0>(v11251) + zext<?>(v11280)) - zext<?>(v11306)))
  t261 = zext<?>(v11320)
  t262 = zext<?>(v11328)
  t263 = (v11984 ^ v11980)
  t264 = (v11986 * v11980)
  t265 = (v11997 >> 0x3c)
  t266 = (v12006 >> 0x20)
  t267 = (v12008 >> (zext<64>(extract<7:0>(v11999)) & 0x3f))
  t268 = (v12015 ^ v11993)
  t269 = (v12032 * v11980)
  t270 = (v12045 ^ v12043)
  t271 = (v12047 * v12043)
  t272 = (v12058 >> 0x3c)
  t273 = (v12067 >> 0x20)
  t274 = (v12069 >> (zext<64>(extract<7:0>(v12060)) & 0x3f))
  t275 = (v12076 ^ v12054)
  t276 = (v12083 * v12043)
  t277 = (v12039 ^ v12090)
  t278 = (v12101 ^ v12094)
  t279 = (v12125 ^ v12123)
  t280 = (v12138 * v12123)
  t281 = (v12149 >> 0x3c)
  t282 = (v12158 >> 0x20)
  t283 = (v12160 >> (zext<64>(extract<7:0>(v12151)) & 0x3f))
  t284 = (v12167 ^ v12145)
  t285 = (v12174 * v12123)
  t286 = (v12181 ^ v12090)
  t287 = (v12196 ^ v12189)
  t288 = concat(0x0, ((v12210 == 1) ? 0x1 : 0x0))
  t289 = (v12227 ^ v12225)
  t290 = (v12229 * v12225)
  t291 = (v12240 >> 0x3c)
  t292 = (v12249 >> 0x20)
  t293 = (v12251 >> (zext<64>(extract<7:0>(v12242)) & 0x3f))
  t294 = (v12258 ^ v12236)
  t295 = (v12294 * v12225)
  t296 = (v12301 ^ v12090)
  t297 = (v12312 ^ v12305)
  t298 = (v12205 | v12110)
  t299 = (v12332 | v12314)
  t300 = concat(0x0, ((v12344 == 0) ? 0x1 : 0x0))
  t301 = (v13126 * v13128)
  t302 = (v13171 - v13163)
  t303 = (v13173 + v13156)
  t304 = (v13198 - v13163)
  t305 = (v13181 - v13208)
  t306 = (v13233 + v13225)
  t307 = (v13148 + v13208)
  t308 = (v13136 - v13243)
  t309 = (v13130 - v13163)
  t310 = (v13163 + v13208)
  t311 = (v13259 - v13208)
  t312 = (v13377 - v13370)
  t313 = (v13379 + v13409)
  t314 = (v13387 + v13413)
  t315 = (v13419 - v13426)
  t316 = (v13447 + v13439)
  t317 = (v13409 - v13413)
  t318 = zext<?>(v13629)
  t319 = (v13787 + v13777)
  t320 = zext<?>(v13791)
  t321 = (v13792 + v13792)
  t322 = (v13789 - v13799)
  t323 = (v13379 + v13457)
  t324 = (v13775 & v13863)
  t325 = (v13785 & v13863)
  t326 = (v13807 & v13863)
  t327 = zext<?>(v14094)
  t328 = (v14102 & v13863)
  t329 = (v14095 + v14095)
  t330 = (v13809 + v14119)
  t331 = (v14121 & v13863)
  t332 = -(v14111)
  t333 = (v13702 & v13863)
  t334 = concat(0x0, (((~(v14273) & ~(v14277)) == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, (((~(v14297) & ~(v14301)) == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, (((~(v14316) & ~(v14320)) == 1) ? 0x1 : 0x0))
  t337 = concat(0x0, (((~(v14333) & ~(v14337)) == 1) ? 0x1 : 0x0))
  t338 = (v14141 + v13809)
  t339 = (v14376 + 0x2e52773c)
  t340 = zext<?>(v14414)
  t341 = zext<?>(v14417)
  t342 = zext<?>(v14436)
  t343 = (v14384 & v14445)
  t344 = zext<?>(v14464)
  t345 = zext<?>(v14539)
  t346 = zext<?>(v14558)
  t347 = zext<?>(v14567)
  t348 = (v14568 << 0x21)
  t349 = (v14576 | v14447)
  t350 = (v14590 * v14583)
  t351 = (v14596 - v13370)
  t352 = (v14606 * v3702)
  t353 = (v14592 + v14624)
  t354 = (v14608 + v14624)
  t355 = (v14688 + v14686)
  t356 = (v14810 >> 0x3a)
  t357 = (v14819 * v14812)
  t358 = (v14825 * v14812)
  t359 = (v14827 + v14808)
  t360 = concat(extract<63:8>(v14812), 0x1)
  t361 = concat(extract<63:8>(v14812), 0x63)
  t362 = (v14864 + v14821)
  t363 = (v14886 - v14888)
  t364 = (v14914 | v12103)
  t365 = zext<?>(v14925)
  t366 = concat(0x0, ((v14921 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v14938)
  t368 = (v14939 | v14900)
  t369 = (v14946 * v14890)
  t370 = (v14953 + v14888)
  t371 = zext<?>(v15016)
  t372 = (v15017 + v15017)
  t373 = (v15032 + v14991)
  t374 = (v15034 - v15024)
  t375 = (v14991 & v15052)
  t376 = (v15042 & v15052)
  t377 = concat(0x0, (((~(v15077) & ~(v15081)) == 1) ? 0x1 : 0x0))
  t378 = (v15044 & v15052)
  t379 = concat(0x0, (((~(v15101) & ~(v15105)) == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v15128)
  t381 = zext<?>(v15145)
  t382 = (v15146 << 0x21)
  t383 = (v15154 | v15085)
  t384 = (v15168 * v15161)
  t385 = (v15174 * v14884)
  t386 = (v15170 - v14957)
  t387 = (v15176 - v14957)
  t388 = (v15747 ^ v15578)
  t389 = (v15773 * v15775)
  t390 = (v15775 - v15766)
  t391 = (v15792 + v15800)
  t392 = (v15800 - v15806)
  t393 = (v15818 - v15766)
  t394 = (v15828 + v15820)
  t395 = (v15806 + v15766)
  t396 = (v15859 - v15851)
  t397 = (v15861 + v15844)
  t398 = (v15869 - v15838)
  t399 = (v15898 + v15877)
  t400 = (v15810 + v15792)
  t401 = (v15908 - v15885)
  t402 = (v16168 * v16170)
  t403 = (v16176 * v16170)
  t404 = zext<?>(v16249)
  t405 = zext<?>(v16259)
  t406 = zext<?>(v16262)
  t407 = zext<?>(v16271)
  t408 = zext<?>(v16279)
  t409 = zext<?>(v16289)
  t410 = zext<?>(v16297)
  t411 = zext<?>(v16305)
  t412 = (v16306 | v16298)
  t413 = (v16315 * v16308)
  t414 = (v15820 - v16321)
  t415 = (v16317 + v16341)
  t416 = (v16357 + v16341)
  t417 = (v15851 + v16321)
  t418 = (v16413 + v16405)
  t419 = (v16811 * v16809)
  t420 = (v16817 >> 0x20)
  t421 = (v16826 >> 0x3c)
  t422 = (v16819 >> (zext<64>(extract<7:0>(v16828)) & 0x3f))
  t423 = (v16835 ^ v16813)
  t424 = (v16842 * v16809)
  t425 = (v16849 ^ v16753)
  t426 = concat(extract<63:8>(v16747), 0x0)
  t427 = (v16864 * v16853)
  t428 = (v16870 ^ v16753)
  t429 = (v16872 ^ v16866)
  t430 = (v16886 * v16853)
  t431 = (v16892 - v16888)
  t432 = extract<63:56>(v2048)
  t433 = extract<55:48>(v2048)
  t434 = extract<47:40>(v2048)
  t435 = extract<39:32>(v2048)
  t436 = extract<31:24>(v2048)
  t437 = extract<23:16>(v2048)
  t438 = extract<15:8>(v2048)
  t439 = extract<63:56>(v2050)
  t440 = extract<55:48>(v2050)
  t441 = extract<47:40>(v2050)
  t442 = extract<39:32>(v2050)
  t443 = extract<31:24>(v2050)
  t444 = extract<23:16>(v2050)
  t445 = extract<15:8>(v2050)
  t446 = extract<63:56>(v2054)
  t447 = extract<55:48>(v2054)
  t448 = extract<47:40>(v2054)
  t449 = extract<39:32>(v2054)
  t450 = extract<31:24>(v2054)
  t451 = extract<23:16>(v2054)
  t452 = extract<15:8>(v2054)
  t453 = extract<63:56>(v2058)
  t454 = extract<55:48>(v2058)
  t455 = extract<47:40>(v2058)
  t456 = extract<39:32>(v2058)
  t457 = extract<31:24>(v2058)
  t458 = extract<23:16>(v2058)
  t459 = extract<15:8>(v2058)
  t460 = extract<63:56>(v2056)
  t461 = extract<55:48>(v2056)
  t462 = extract<47:40>(v2056)
  t463 = extract<39:32>(v2056)
  t464 = extract<31:24>(v2056)
  t465 = extract<23:16>(v2056)
  t466 = extract<15:8>(v2056)
  t467 = extract<63:56>(v2051)
  t468 = extract<55:48>(v2051)
  t469 = extract<47:40>(v2051)
  t470 = extract<39:32>(v2051)
  t471 = extract<31:24>(v2051)
  t472 = extract<23:16>(v2051)
  t473 = extract<15:8>(v2051)
  t474 = extract<63:56>(v2053)
  t475 = extract<55:48>(v2053)
  t476 = extract<47:40>(v2053)
  t477 = extract<39:32>(v2053)
  t478 = extract<31:24>(v2053)
  t479 = extract<23:16>(v2053)
  t480 = extract<15:8>(v2053)
  t481 = extract<63:56>(v2055)
  t482 = extract<55:48>(v2055)
  t483 = extract<47:40>(v2055)
  t484 = extract<39:32>(v2055)
  t485 = extract<31:24>(v2055)
  t486 = extract<23:16>(v2055)
  t487 = extract<15:8>(v2055)
  t488 = extract<63:56>(v2057)
  t489 = extract<55:48>(v2057)
  t490 = extract<47:40>(v2057)
  t491 = extract<39:32>(v2057)
  t492 = extract<31:24>(v2057)
  t493 = extract<23:16>(v2057)
  t494 = extract<15:8>(v2057)
  t495 = extract<63:56>(v2403)
  t496 = extract<55:48>(v2403)
  t497 = extract<47:40>(v2403)
  t498 = extract<39:32>(v2403)
  t499 = extract<31:24>(v2403)
  t500 = extract<23:16>(v2403)
  t501 = extract<15:8>(v2403)
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2049)
  t510 = extract<55:48>(v2049)
  t511 = extract<47:40>(v2049)
  t512 = extract<39:32>(v2049)
  t513 = extract<31:24>(v2049)
  t514 = extract<23:16>(v2049)
  t515 = extract<15:8>(v2049)
  t516 = extract<63:56>(v3284)
  t517 = extract<55:48>(v3284)
  t518 = extract<47:40>(v3284)
  t519 = extract<39:32>(v3284)
  t520 = extract<31:24>(v3284)
  t521 = extract<23:16>(v3284)
  t522 = extract<15:8>(v3284)
  t523 = extract<63:56>(v3689)
  t524 = extract<55:48>(v3689)
  t525 = extract<47:40>(v3689)
  t526 = extract<39:32>(v3689)
  t527 = extract<31:24>(v3689)
  t528 = extract<23:16>(v3689)
  t529 = extract<15:8>(v3689)
  t530 = extract<63:56>(v3702)
  t531 = extract<55:48>(v3702)
  t532 = extract<47:40>(v3702)
  t533 = extract<39:32>(v3702)
  t534 = extract<31:24>(v3702)
  t535 = extract<23:16>(v3702)
  t536 = extract<15:8>(v3702)
  t537 = extract<63:56>(v3728)
  t538 = extract<55:48>(v3728)
  t539 = extract<47:40>(v3728)
  t540 = extract<39:32>(v3728)
  t541 = extract<31:24>(v3728)
  t542 = extract<23:16>(v3728)
  t543 = extract<15:8>(v3728)
  t544 = extract<63:56>(v3754)
  t545 = extract<55:48>(v3754)
  t546 = extract<47:40>(v3754)
  t547 = extract<39:32>(v3754)
  t548 = extract<31:24>(v3754)
  t549 = extract<23:16>(v3754)
  t550 = extract<15:8>(v3754)
  t551 = extract<63:56>(v3780)
  t552 = extract<55:48>(v3780)
  t553 = extract<47:40>(v3780)
  t554 = extract<39:32>(v3780)
  t555 = extract<31:24>(v3780)
  t556 = extract<23:16>(v3780)
  t557 = extract<15:8>(v3780)
  t558 = extract<63:56>(v3793)
  t559 = extract<55:48>(v3793)
  t560 = extract<47:40>(v3793)
  t561 = extract<39:32>(v3793)
  t562 = extract<31:24>(v3793)
  t563 = extract<23:16>(v3793)
  t564 = extract<15:8>(v3793)
  t565 = extract<63:56>(v3806)
  t566 = extract<55:48>(v3806)
  t567 = extract<47:40>(v3806)
  t568 = extract<39:32>(v3806)
  t569 = extract<31:24>(v3806)
  t570 = extract<23:16>(v3806)
  t571 = extract<15:8>(v3806)
  t572 = extract<31:0>(v5225)
  t573 = extract<31:0>(v5235)
  t574 = extract<31:0>(v5266)
  t575 = (v5319 >> 0x12)
  t576 = extract<63:56>(v5323)
  t577 = extract<55:48>(v5323)
  t578 = extract<47:40>(v5323)
  t579 = extract<39:32>(v5323)
  t580 = extract<31:24>(v5322)
  t581 = extract<23:16>(v5322)
  t582 = extract<15:8>(v5322)
  t583 = extract<63:56>(v5266)
  t584 = extract<55:48>(v5266)
  t585 = extract<47:40>(v5266)
  t586 = extract<39:32>(v5266)
  t587 = extract<31:24>(v5266)
  t588 = extract<23:16>(v5266)
  t589 = extract<15:8>(v5266)
  t590 = (v5359 >> 0x11)
  t591 = extract<31:24>(v5373)
  t592 = extract<23:16>(v5373)
  t593 = extract<15:8>(v5373)
  t594 = extract<7:0>(v5373)
  t595 = (v5420 & 0x3ffff)
  t596 = (v5263 & 0x3ffff)
  t597 = (v5263 & 0x679b)
  t598 = (v5455 + v5455)
  t599 = extract<31:0>((v5278 + v5453))
  t600 = (v5472 & 0x3ffff)
  t601 = -(v5463)
  t602 = (v5433 - v5425)
  t603 = extract<31:0>((0x679b + (v5278 + v5484)))
  t604 = extract<31:0>(v5521)
  t605 = (v5529 & 0x1027)
  t606 = (v5518 & 0x3ffff)
  t607 = extract<63:56>(v5545)
  t608 = extract<55:48>(v5545)
  t609 = extract<47:40>(v5545)
  t610 = extract<39:32>(v5545)
  t611 = extract<31:24>(v5544)
  t612 = extract<23:16>(v5544)
  t613 = extract<15:8>(v5544)
  t614 = (v5544 - v5475)
  t615 = (v5475 - 0x679b)
  t616 = extract<31:0>((v5578 + (v5535 * 0x2)))
  t617 = (extract<31:0>(v5591) - v5588)
  t618 = (v5599 << 0x12)
  t619 = extract<63:56>(v5715)
  t620 = extract<55:48>(v5715)
  t621 = extract<47:40>(v5715)
  t622 = extract<39:32>(v5715)
  t623 = extract<31:24>(v5714)
  t624 = extract<23:16>(v5714)
  t625 = extract<15:8>(v5714)
  t626 = extract<31:0>(v6931)
  t627 = extract<31:24>(v6931)
  t628 = extract<23:16>(v6931)
  t629 = extract<15:8>(v6931)
  t630 = extract<63:56>(v6994)
  t631 = extract<55:48>(v6994)
  t632 = extract<47:40>(v6994)
  t633 = extract<39:32>(v6994)
  t634 = extract<31:0>(v7257)
  t635 = extract<31:0>(v7351)
  t636 = extract<31:0>(v7424)
  t637 = extract<31:24>((v6933 & 0x3ffff))
  t638 = extract<23:16>((v6933 & 0x3ffff))
  t639 = extract<15:8>((v6933 & 0x3ffff))
  t640 = (v6933 & 0x3ffff)
  t641 = extract<31:24>(v7686)
  t642 = extract<23:16>(v7686)
  t643 = extract<15:8>(v7686)
  t644 = extract<7:0>(v7686)
  t645 = (extract<7:0>(v7257) & 0x7)
  t646 = extract<31:0>(v7397)
  t647 = extract<31:0>(v7453)
  t648 = ((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) & 0x7)
  t649 = (extract<31:0>(v8057) >> 0x1f)
  t650 = (((extract<7:0>(v7257) + 0x1) & 0x7) - (extract<7:0>(v7257) & 0x7))
  t651 = (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) & 0x7) - 0x7)
  t652 = ((((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7) - ((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) & 0x7))
  t653 = (((extract<7:0>(v7257) + 0x1) & 0x7) - (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7))
  t654 = extract<31:0>(v8342)
  t655 = extract<31:0>((0x4 + v8371))
  t656 = extract<31:0>(v8399)
  t657 = extract<31:0>(v8417)
  t658 = (~(((((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) + ((v8320 == 0) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) & 0x1))) & 0x7)
  t659 = ((extract<7:0>((0x4 + v8371)) & 0x7) - 0x3)
  t660 = (-(((((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3) + (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0))) & 0x7)
  t661 = ((((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) & 0x7) - (extract<7:0>((0x4 + v8371)) & 0x7))
  t662 = (v6933 & 0x773c)
  t663 = (v8524 + v8524)
  t664 = (v6933 + 0x2773c)
  t665 = (v8543 - v8532)
  t666 = extract<31:24>(v8554)
  t667 = extract<23:16>(v8554)
  t668 = extract<15:8>(v8554)
  t669 = extract<7:0>(v8554)
  t670 = (v8543 & 0x3ffff)
  t671 = extract<31:24>(v8621)
  t672 = extract<23:16>(v8621)
  t673 = extract<15:8>(v8621)
  t674 = extract<7:0>(v8621)
  t675 = extract<31:0>(v9684)
  t676 = (v7686 >> 0x11)
  t677 = extract<31:0>(v9867)
  t678 = extract<31:0>((v9852 + (v9876 * 0x2)))
  t679 = (v9884 & 0x1729)
  t680 = (v8554 & 0x3ffff)
  t681 = (v8621 - v9903)
  t682 = (v8621 - 0x2773c)
  t683 = (extract<31:0>(v9943) - extract<31:0>(v9923))
  t684 = (v9951 << 0x12)
  t685 = (v9960 | v9903)
  t686 = (v9968 + 0x2e500000)
  t687 = (v9978 >> (zext<32>(((((((extract<7:0>((0x4 + v8371)) - (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)) - (((zext<?>(v8282) + zext<?>(v8298)) - zext<?>(v8336)) | 0x3)) << 0x3) | (((extract<7:0>(v7257) - (0x2 * (extract<7:0>(v7257) & 0x1))) + 0x1) & 0x7)) & 0x3f) | (((((v8461 == 1) ? 0x1 : 0x0) | (((v8441 == 1) ? 0x1 : 0x0) & ((v8320 == 0) ? 0x1 : 0x0))) - ((((~(v8510) & ~(v8514)) == 1) ? 0x1 : 0x0) | (((v8497 == 1) ? 0x1 : 0x0) & (((~(v8326) & ~(v8330)) == 1) ? 0x1 : 0x0)))) << 0x6))) & 0x1f))
  t688 = extract<31:0>((v9990 + v9997))
  t689 = (v6933 & v9989)
  t690 = extract<63:56>(v9990)
  t691 = extract<55:48>(v9990)
  t692 = extract<47:40>(v9990)
  t693 = extract<39:32>(v9990)
  t694 = extract<31:24>(v9989)
  t695 = extract<23:16>(v9989)
  t696 = extract<15:8>(v9989)
  t697 = (v10002 + v10002)
  t698 = (v9999 - v10023)
  t699 = (v9989 >> 0x11)
  t700 = (v10045 & v9884)
  t701 = (v9989 & 0x3ffff)
  t702 = (v9999 & 0x3ffff)
  t703 = (0x773c & v10034)
  t704 = (v10034 & 0x3ffff)
  t705 = (v10083 + v10083)
  t706 = (0x2773c + v10034)
  t707 = (v10110 & 0x3ffff)
  t708 = -(v10101)
  t709 = (v9989 >> 0x12)
  t710 = (v10073 - v10093)
  t711 = (v10073 - v10065)
  t712 = extract<31:0>((0x2773c + (v10035 + v10132)))
  t713 = (extract<31:0>(v10177) - extract<31:0>(v10158))
  t714 = (v10093 >> 0x11)
  t715 = extract<31:0>((v10195 + (v10186 * 0x2)))
  t716 = (v10202 & 0x1729)
  t717 = (v10174 & 0x3ffff)
  t718 = (v10121 - v10213)
  t719 = (v10121 - 0x2773c)
  t720 = (extract<31:0>(v10245) - extract<31:0>(v10229))
  t721 = (v10253 << 0x12)
  t722 = (v10262 | v10213)
  t723 = (v10270 + 0x2e500000)
  t724 = (v10278 & 0xffff)
  t725 = (v10278 >> 0x10)
  t726 = (v10299 * 0x11850000)
  t727 = (v10291 * 0xe09a1185)
  t728 = (v10312 + v10307)
  t729 = extract<31:0>((v10318 + v10326))
  t730 = (v10328 & 0x3ffff)
  t731 = (v10333 >> 0xc)
  t732 = extract<31:0>((v10344 + v10318))
  t733 = (v10317 >> 0x12)
  t734 = (v10333 - 0xa647)
  t735 = extract<31:0>((v10370 + v10378))
  t736 = (v10380 << 0x6)
  t737 = (v10343 | v10385)
  t738 = (v10393 & v10328)
  t739 = (v10380 & 0x3fff)
  t740 = (v10333 >> 0x11)
  t741 = extract<31:0>((v10420 + (v10370 * 0x2)))
  t742 = (v10427 + 0x551a)
  t743 = (v10409 >> 0xb)
  t744 = (v10441 & v10430)
  t745 = (v10351 + 0xa647)
  t746 = (v10457 + v10385)
  t747 = (v10401 + v10401)
  t748 = (v10466 - v10475)
  t749 = (v10409 >> 0xc)
  t750 = (v10466 & 0x3ffff)
  t751 = (v10486 & 0x3ffff)
  t752 = (v10505 - v10515)
  t753 = extract<63:56>(v10541)
  t754 = extract<55:48>(v10541)
  t755 = extract<47:40>(v10541)
  t756 = extract<39:32>(v10541)
  t757 = extract<31:24>(v10541)
  t758 = extract<23:16>(v10541)
  t759 = extract<15:8>(v10541)
  t760 = (v10505 - v10333)
  t761 = (extract<31:0>(v10566) - extract<31:0>(v10533))
  t762 = (v10486 << 0x7)
  t763 = extract<31:0>((v10575 + v10586))
  t764 = (v10574 + 0x2a8d)
  t765 = (v10596 & v10585)
  t766 = (v10605 + v10605)
  t767 = (v10593 - v10613)
  t768 = (v10622 + 0x2a8d)
  t769 = (v10633 >> 0x9)
  t770 = (v10642 & 0x1f)
  t771 = (v10650 & v10486)
  t772 = (v10650 + v10486)
  t773 = (v10660 + v10660)
  t774 = (v10668 - v10677)
  t775 = (v10668 & 0x3ffff)
  t776 = (v10697 - v10515)
  t777 = (v10688 & 0x3ffff)
  t778 = (v10697 - v10721)
  t779 = (extract<31:0>(v10737) << 0x12)
  t780 = (v10745 | v10721)
  t781 = (0xffff & v10753)
  t782 = (v10753 >> 0x10)
  t783 = (v10771 * 0xbf390000)
  t784 = (v10763 * 0x4809bf39)
  t785 = extract<31:0>((v10785 + v10780))
  t786 = (v10779 + v10784)
  t787 = (v10792 + 0x3afe3)
  t788 = (v10801 & 0x3ffff)
  t789 = (v10812 >> 0x9)
  t790 = extract<31:0>((0x1 + v10825))
  t791 = (v10789 & 0x3ffff)
  t792 = extract<63:56>(v10822)
  t793 = extract<55:48>(v10822)
  t794 = extract<47:40>(v10822)
  t795 = extract<39:32>(v10822)
  t796 = extract<31:24>(v10812)
  t797 = extract<23:16>(v10812)
  t798 = extract<15:8>(v10812)
  t799 = (v10812 >> 0xc)
  t800 = ((extract<7:0>((0x1 + v10825)) & 0x7) - (extract<7:0>(v10824) & 0x7))
  t801 = extract<31:0>(v10928)
  t802 = ((extract<7:0>((0x1 + v10825)) & 0x7) - ((extract<7:0>((0x1 + v10825)) - (0x2 * (extract<7:0>(v10824) & 0x1))) & 0x7))
  t803 = extract<31:0>(v10961)
  t804 = extract<31:0>(v10979)
  t805 = (v10801 >> 0xf)
  t806 = (((extract<7:0>(v10903) + zext<?>(v10922)) & 0x7) - (extract<7:0>(v10903) & 0x7))
  t807 = (((extract<7:0>(v10903) + zext<?>(v10922)) & 0x7) - (((extract<7:0>(v10903) + zext<?>(v10922)) - zext<?>(v10955)) & 0x7))
  t808 = extract<31:24>(v10903)
  t809 = extract<23:16>(v10903)
  t810 = extract<15:8>(v10903)
  t811 = extract<31:0>(v11071)
  t812 = (v10789 >> 0x12)
  t813 = (v10812 - v10864)
  t814 = extract<63:56>(v11134)
  t815 = extract<55:48>(v11134)
  t816 = extract<47:40>(v11134)
  t817 = extract<39:32>(v11134)
  t818 = extract<31:24>(v11133)
  t819 = extract<23:16>(v11133)
  t820 = extract<15:8>((extract<15:0>(v11133) + zext<?>(v11143)))
  t821 = extract<31:0>((0x26d9 + v11149))
  t822 = (v11168 << 0x9)
  t823 = (v10824 + v11173)
  t824 = (v11181 + 0x1)
  t825 = (v10801 >> 0x8)
  t826 = (v11200 & 0x2)
  t827 = (v11190 - v11208)
  t828 = (v10801 << 0x5)
  t829 = (v11168 >> 0x9)
  t830 = (v11235 & 0x1f)
  t831 = (v11243 | v11227)
  t832 = extract<63:56>(v11252)
  t833 = extract<55:48>(v11252)
  t834 = extract<47:40>(v11252)
  t835 = extract<39:32>(v11252)
  t836 = extract<31:24>(v11251)
  t837 = extract<23:16>(v11251)
  t838 = extract<15:8>(v11251)
  t839 = (v11190 & 0x3ffff)
  t840 = (v11270 - 0x1)
  t841 = (v11218 & 0x3ffff)
  t842 = (v11270 - v11296)
  t843 = (extract<31:0>(v11312) << 0x12)
  t844 = (v11320 | v11296)
  t845 = extract<31:24>(v11328)
  t846 = extract<23:16>(v11328)
  t847 = extract<15:8>(v11328)
  t848 = extract<7:0>(v11328)
  t849 = extract<63:56>(v12103)
  t850 = extract<55:48>(v12103)
  t851 = extract<47:40>(v12103)
  t852 = extract<39:32>(v12103)
  t853 = extract<31:24>(v12103)
  t854 = extract<23:16>(v12103)
  t855 = extract<15:8>(v12103)
  t856 = extract<63:56>(v11982)
  t857 = extract<55:48>(v11982)
  t858 = extract<47:40>(v11982)
  t859 = extract<39:32>(v11982)
  t860 = extract<31:24>(v11982)
  t861 = extract<23:16>(v11982)
  t862 = extract<15:8>(v11982)
  t863 = extract<63:56>(v12314)
  t864 = extract<55:48>(v12314)
  t865 = extract<47:40>(v12314)
  t866 = extract<39:32>(v12314)
  t867 = extract<31:24>(v12314)
  t868 = extract<23:16>(v12314)
  t869 = extract<15:8>(v12314)
  t870 = extract<63:56>(v13349)
  t871 = extract<55:48>(v13349)
  t872 = extract<47:40>(v13349)
  t873 = extract<39:32>(v13349)
  t874 = extract<31:24>(v13349)
  t875 = extract<23:16>(v13349)
  t876 = extract<15:8>(v13349)
  t877 = extract<63:56>(v13426)
  t878 = extract<55:48>(v13426)
  t879 = extract<47:40>(v13426)
  t880 = extract<39:32>(v13426)
  t881 = extract<31:24>(v13426)
  t882 = extract<23:16>(v13426)
  t883 = extract<15:8>(v13426)
  t884 = extract<63:56>(v13457)
  t885 = extract<55:48>(v13457)
  t886 = extract<47:40>(v13457)
  t887 = extract<39:32>(v13457)
  t888 = extract<31:24>(v13457)
  t889 = extract<23:16>(v13457)
  t890 = extract<15:8>(v13457)
  t891 = extract<31:0>(v13627)
  t892 = extract<63:56>(v13630)
  t893 = extract<55:48>(v13630)
  t894 = extract<47:40>(v13630)
  t895 = extract<39:32>(v13630)
  t896 = extract<31:24>(v13627)
  t897 = extract<23:16>(v13627)
  t898 = extract<15:8>(v13627)
  t899 = extract<63:56>(v13702)
  t900 = extract<55:48>(v13702)
  t901 = extract<47:40>(v13702)
  t902 = extract<39:32>(v13702)
  t903 = extract<63:56>(v13741)
  t904 = extract<55:48>(v13741)
  t905 = extract<47:40>(v13741)
  t906 = extract<39:32>(v13741)
  t907 = (v13629 & v9989)
  t908 = extract<63:56>(v14002)
  t909 = extract<55:48>(v14002)
  t910 = extract<47:40>(v14002)
  t911 = extract<39:32>(v14002)
  t912 = extract<31:24>(v14002)
  t913 = extract<23:16>(v14002)
  t914 = extract<15:8>(v14002)
  t915 = extract<63:56>((v13702 & v13863))
  t916 = extract<55:48>((v13702 & v13863))
  t917 = extract<47:40>((v13702 & v13863))
  t918 = extract<39:32>((v13702 & v13863))
  t919 = extract<31:24>((v13702 & v13863))
  t920 = extract<23:16>((v13702 & v13863))
  t921 = extract<15:8>((v13702 & v13863))
  t922 = extract<63:56>((v13741 & v13863))
  t923 = extract<55:48>((v13741 & v13863))
  t924 = extract<47:40>((v13741 & v13863))
  t925 = extract<39:32>((v13741 & v13863))
  t926 = extract<31:24>((v13741 & v13863))
  t927 = extract<23:16>((v13741 & v13863))
  t928 = extract<15:8>((v13741 & v13863))
  t929 = (v13741 & v13863)
  t930 = extract<63:56>(v14052)
  t931 = extract<55:48>(v14052)
  t932 = extract<47:40>(v14052)
  t933 = extract<39:32>(v14052)
  t934 = extract<31:24>(v14052)
  t935 = extract<23:16>(v14052)
  t936 = extract<15:8>(v14052)
  t937 = (0x2d818af4 & extract<31:0>(v13809))
  t938 = extract<63:56>(v14123)
  t939 = extract<55:48>(v14123)
  t940 = extract<47:40>(v14123)
  t941 = extract<39:32>(v14123)
  t942 = extract<31:24>(v14123)
  t943 = extract<23:16>(v14123)
  t944 = extract<15:8>(v14123)
  t945 = (v13630 - v14269)
  t946 = extract<31:0>(v14279)
  t947 = ((v13741 & v13863) - v14269)
  t948 = (v14312 - v14070)
  t949 = (v14104 - v14070)
  t950 = extract<31:0>((v14412 + v14410))
  t951 = (v14414 + 0xc09c0000)
  t952 = (v14426 - v14312)
  t953 = (extract<31:0>(v14303) + zext<?>(v14430))
  t954 = (v14454 - v14447)
  t955 = ((v14436 + extract<31:0>(v14345)) + zext<?>(v14458))
  t956 = extract<31:24>(v14417)
  t957 = extract<23:16>(v14417)
  t958 = extract<15:8>(v14417)
  t959 = (extract<31:0>(v14279) + zext<?>(v14533))
  t960 = (v14454 - v14548)
  t961 = ((v14539 + extract<31:0>(v14322)) + zext<?>(v14552))
  t962 = (v14558 - v14464)
  t963 = extract<63:56>(v14704)
  t964 = extract<55:48>(v14704)
  t965 = extract<47:40>(v14704)
  t966 = extract<39:32>(v14704)
  t967 = extract<31:24>(v14704)
  t968 = extract<23:16>(v14704)
  t969 = extract<15:8>(v14704)
  t970 = (extract<31:0>(v14936) & extract<31:0>(v14934))
  t971 = (0xc06d9b53 & v13629)
  t972 = (v15054 - v15061)
  t973 = (v15085 - v15061)
  t974 = (extract<31:0>(v15083) + zext<?>(v15122))
  t975 = (v14989 - v15054)
  t976 = (v15128 - (extract<31:0>(v15107) + zext<?>(v15139)))
  t977 = extract<63:56>(v15640)
  t978 = extract<55:48>(v15640)
  t979 = extract<47:40>(v15640)
  t980 = extract<39:32>(v15640)
  t981 = extract<31:24>(v15640)
  t982 = extract<23:16>(v15640)
  t983 = extract<15:8>(v15640)
  t984 = extract<63:56>(v15653)
  t985 = extract<55:48>(v15653)
  t986 = extract<47:40>(v15653)
  t987 = extract<39:32>(v15653)
  t988 = extract<31:24>(v15653)
  t989 = extract<23:16>(v15653)
  t990 = extract<15:8>(v15653)
  t991 = extract<63:56>(v14868)
  t992 = extract<55:48>(v14868)
  t993 = extract<47:40>(v14868)
  t994 = extract<39:32>(v14868)
  t995 = extract<31:24>(v14868)
  t996 = extract<23:16>(v14868)
  t997 = extract<15:8>(v14868)
  t998 = extract<63:56>(v15222)
  t999 = extract<55:48>(v15222)
  t1000 = extract<47:40>(v15222)
  t1001 = extract<39:32>(v15222)
  t1002 = extract<31:24>(v15222)
  t1003 = extract<23:16>(v15222)
  t1004 = extract<15:8>(v15222)
  t1005 = extract<63:56>(v15580)
  t1006 = extract<55:48>(v15580)
  t1007 = extract<47:40>(v15580)
  t1008 = extract<39:32>(v15580)
  t1009 = extract<31:24>(v15580)
  t1010 = extract<23:16>(v15580)
  t1011 = extract<15:8>(v15580)
  t1012 = extract<63:56>(v15777)
  t1013 = extract<55:48>(v15777)
  t1014 = extract<47:40>(v15777)
  t1015 = extract<39:32>(v15777)
  t1016 = extract<31:24>(v15777)
  t1017 = extract<23:16>(v15777)
  t1018 = extract<15:8>(v15777)
  t1019 = extract<63:56>(v15838)
  t1020 = extract<55:48>(v15838)
  t1021 = extract<47:40>(v15838)
  t1022 = extract<39:32>(v15838)
  t1023 = extract<31:24>(v15838)
  t1024 = extract<23:16>(v15838)
  t1025 = extract<15:8>(v15838)
  t1026 = (v10812 >> 0x11)
  t1027 = extract<31:0>((v16250 + (v16257 * 0x2)))
  t1028 = (v16259 + 0x4db2)
  t1029 = (v16262 & 0x3ff)
  t1030 = (v16271 << 0x8)
  t1031 = (v11251 << 0x12)
  t1032 = (v16289 | v16279)
  t1033 = zext<?>(v11082)
  t1034 = extract<63:56>(v16427)
  t1035 = extract<55:48>(v16427)
  t1036 = extract<47:40>(v16427)
  t1037 = extract<39:32>(v16427)
  t1038 = extract<31:24>(v16427)
  t1039 = extract<23:16>(v16427)
  t1040 = extract<15:8>(v16427)
  t1041 = extract<63:56>(v16717)
  t1042 = extract<55:48>(v16717)
  t1043 = extract<47:40>(v16717)
  t1044 = extract<39:32>(v16717)
  t1045 = extract<31:24>(v16717)
  t1046 = extract<23:16>(v16717)
  t1047 = extract<15:8>(v16717)
  t1048 = extract<63:56>(v16747)
  t1049 = extract<55:48>(v16747)
  t1050 = extract<47:40>(v16747)
  t1051 = extract<39:32>(v16747)
  t1052 = extract<31:24>(v16747)
  t1053 = extract<23:16>(v16747)
  t1054 = extract<15:8>(v16747)
  t1055 = extract<7:0>(v16888)
  t1056 = (0x2 * extract<7:0>(v16888))
  t1057 = (0x3 * extract<7:0>(v16888))
  t1058 = (0x4 * extract<7:0>(v16888))
  t1059 = (0x5 * extract<7:0>(v16888))
  t1060 = (0x6 * extract<7:0>(v16888))
  t1061 = (0x7 * extract<7:0>(v16888))
  t1062 = (0x8 * extract<7:0>(v16888))
  t1063 = (0x9 * extract<7:0>(v16888))
  t1064 = (0xa * extract<7:0>(v16888))
  t1065 = (0xb * extract<7:0>(v16888))
  t1066 = (0xc * extract<7:0>(v16888))
  t1067 = (0xd * extract<7:0>(v16888))
  t1068 = (0xe * extract<7:0>(v16888))
  t1069 = (0xf * extract<7:0>(v16888))
  t1070 = (0x10 * extract<7:0>(v16888))
  t1071 = (0x11 * extract<7:0>(v16888))
  t1072 = (0x12 * extract<7:0>(v16888))
  t1073 = (0x13 * extract<7:0>(v16888))
  t1074 = (0x14 * extract<7:0>(v16888))
  t1075 = (0x15 * extract<7:0>(v16888))
  t1076 = (0x16 * extract<7:0>(v16888))
  t1077 = (0x17 * extract<7:0>(v16888))
  t1078 = (0x18 * extract<7:0>(v16888))
  t1079 = (0x19 * extract<7:0>(v16888))
  t1080 = (0x1a * extract<7:0>(v16888))
  t1081 = (0x1b * extract<7:0>(v16888))
  t1082 = (0x1c * extract<7:0>(v16888))
  t1083 = (0x1d * extract<7:0>(v16888))
  t1084 = (0x1e * extract<7:0>(v16888))
  t1085 = (0x1f * extract<7:0>(v16888))
  t1086 = (0x20 * extract<7:0>(v16888))
  t1087 = (0x21 * extract<7:0>(v16888))
  t1088 = (0x22 * extract<7:0>(v16888))
  t1089 = (0x23 * extract<7:0>(v16888))
  t1090 = (0x24 * extract<7:0>(v16888))
  t1091 = (0x25 * extract<7:0>(v16888))
  t1092 = (0x26 * extract<7:0>(v16888))
  t1093 = (0x27 * extract<7:0>(v16888))
  t1094 = (0x28 * extract<7:0>(v16888))
  t1095 = (0x29 * extract<7:0>(v16888))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414633cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c06811: mov rbp, rsp
    rbp = v2770;

    // 0x140c0681b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140c06848: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140c06861: sub rax, r13
    rax = t1;

    // 0x140c06864: add rcx, rax
    rcx = t2;

    // 0x140c06871: add rsi, rcx
    rsi = t3;

    // 0x140c0688c: add rcx, rax
    rcx = t4;

    // 0x140c06899: add rsi, rcx
    rsi = t5;

    // 0x140c068a4: mov rdx, r9
    rdx = v2825;

    // 0x140c068bf: add rcx, rax
    rcx = t6;

    // 0x140c068cc: add rdx, rcx
    rdx = t7;

    // 0x140c068e4: add rsi, rax
    rsi = t8;

    // 0x140c068f1: add rdx, rsi
    rdx = t9;

    // 0x140c06909: add rsi, rax
    rsi = t10;

    // 0x140c06916: add rax, rsi
    rax = t11;

    // 0x140c06967: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140c06979: mov r10, rdi
    r10 = v3139;

    // 0x140c06993: mov rax, rbx
    rax = v3135;

    // 0x140c069b0: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140c069c9: add rcx, r11
    rcx = v3209;

    // 0x140c069d9: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140c069e1: sub rsi, r10
    rsi = t12;

    // 0x140c069ee: add rax, rsi
    rax = t13;

    // 0x140c069f5: add rax, r10
    rax = v3260;

    // 0x140c06a25: or r14, r9
    r14 = v3083;

    // 0x140c06a39: sub rsi, r10
    rsi = v3367;

    // 0x140c06a3c: imul rsi, r14
    rsi = v3375;

    // 0x140c06a43: add rax, r10
    rax = v3387;

    // 0x140c06a54: mov rax, r13
    rax = v3217;

    // 0x140c06a57: mov r15, rdx
    r15 = v3346;

    // 0x140c06a5d: sub rax, rcx
    rax = v3430;

    // 0x140c06a60: add rcx, rdx
    rcx = v3346;

    // 0x140c06a7f: mov rsi, r13
    rsi = v3217;

    // 0x140c06a8c: mov rcx, r13
    rcx = v3217;

    // 0x140c06ab2: add rdx, r11
    rdx = v3556;

    // 0x140c06ac0: mov r10, r9
    r10 = v2825;

    // 0x140c06ae9: mov rbx, rcx
    rbx = v3513;

    // 0x140c06af7: add rdx, r11
    rdx = v3660;

    // 0x140c06afa: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x140c06b05: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c06b11: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c06b29: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140c06b38: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140c06b47: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c06b65: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x140c06b74: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140c06b83: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x140c06b92: mov rax, qword ptr [rbp - 0xa8]
    rax = v2866;

    // 0x140c06ba4: mov rax, qword ptr [rbp - 0x50]
    rax = v2908;

    // 0x140c06bac: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2925;

    // 0x140c06bb7: mov r8, rdi
    r8 = v3840;

    // 0x140c06bcb: mov rsi, rax
    rsi = v3836;

    // 0x140c06be9: mov r14, r8
    r14 = v3842;

    // 0x140c06cbe: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3217;

    // 0x140c06cd6: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3484;

    // 0x140c06ce0: mov rsi, rbx
    rsi = v3643;

    // 0x140c06cf7: add rax, rdi
    rax = v4294;

    // 0x140c06cfa: mov r9, rax
    r9 = v4302;

    // 0x140c06cfd: mov rdi, r13
    rdi = v4239;

    // 0x140c06d21: mov rax, qword ptr [rbp - 0x48]
    rax = v2967;

    // 0x140c06d34: mov rbx, rcx
    rbx = v4347;

    // 0x140c06d45: mov r14, rcx
    r14 = v4403;

    // 0x140c06d54: mov r11, rcx
    r11 = v4425;

    // 0x140c06d85: mov r15, qword ptr [rbp - 0x38]
    r15 = v2825;

    // 0x140c06e38: add rcx, rdx
    rcx = v4780;

    // 0x140c06e3b: mov r8, rcx
    r8 = v4788;

    // 0x140c06e3e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3009;

    // 0x140c06e49: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3821;

    // 0x140c06e58: mov r14, rdx
    r14 = v4804;

    // 0x140c06f3d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3643;

    // 0x140c06f4f: add rdx, rcx
    rdx = v5184;

    // 0x140c06f52: mov rdi, rdx
    rdi = v5192;

    // 0x140c06f5f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x140c06f73: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3728;

    // 0x140c06f7a: shr rcx, 2
    rcx = t14;

    // 0x140c06f7e: mov ecx, ecx
    rcx = t15;

    // 0x140c06f80: imul rcx, rdx
    rcx = t16;

    // 0x140c06f84: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3051;

    // 0x140c06f9b: lea eax, [r10 + rcx]
    rax = t17;

    // 0x140c06f9f: mov r8, rcx
    r8 = v5235;

    // 0x140c06fa2: mov ecx, eax
    rcx = t17;

    // 0x140c06fa6: sub eax, edx
    rax = t17;

    // 0x140c06fb5: mov rsi, rdx
    rsi = v5299;

    // 0x140c06fbf: mov edx, r8d
    rdx = t18;

    // 0x140c06fc2: shr edx, 0x12
    rdx = t19;

    // 0x140c06fc5: mov r11, rdx
    r11 = v5323;

    // 0x140c06fdb: mov r10d, r8d
    r10 = t20;

    // 0x140c06fe5: shr r10d, 0x11
    r10 = t21;

    // 0x140c06ff3: lea r14d, [rsi + r11]
    r14 = t19;

    // 0x140c06ff7: sub r14d, edx
    r14 = t19;

    // 0x140c07006: mov edx, r8d
    rdx = t22;

    // 0x140c0700e: and edx, esi
    rdx = t23;

    // 0x140c07010: and ecx, esi
    rcx = t24;

    // 0x140c07012: mov edi, eax
    rdi = t17;

    // 0x140c07014: and edi, esi
    rdi = t25;

    // 0x140c07016: mov r8d, eax
    r8 = t17;

    // 0x140c0701f: and r8d, r10d
    r8 = t26;

    // 0x140c07022: add r8d, r8d
    r8 = t27;

    // 0x140c07025: lea r11d, [rax + r10]
    r11 = t28;

    // 0x140c07029: and r11d, esi
    r11 = t29;

    // 0x140c0702c: neg r8d
    r8 = t30;

    // 0x140c07031: mov rdx, r14
    rdx = v5397;

    // 0x140c07034: adc dx, 0
    rdx = t31;

    // 0x140c0703a: lea ecx, [rax + r8 + 0x679b]
    rcx = t32;

    // 0x140c07042: sbb dx, 0
    rdx = t31;

    // 0x140c07046: mov eax, edx
    rax = t33;

    // 0x140c07048: mov rdi, rdx
    rdi = v5521;

    // 0x140c0704b: and eax, 0x1027
    rax = t34;

    // 0x140c07050: mov rdx, rcx
    rdx = v5519;

    // 0x140c07053: and edx, esi
    rdx = t35;

    // 0x140c07061: seta cl
    rcx = t36;

    // 0x140c07067: lea eax, [rcx + rax*2]
    rax = t37;

    // 0x140c0706a: adc di, 0
    rdi = t38;

    // 0x140c0706e: sub edi, eax
    rdi = t39;

    // 0x140c07070: mov r11, rdi
    r11 = v5600;

    // 0x140c0707d: mov rdx, r13
    rdx = v4239;

    // 0x140c07080: xor rdx, rax
    rdx = v5610;

    // 0x140c07087: mov rcx, rdx
    rcx = v5621;

    // 0x140c0708e: mov rsi, rdx
    rsi = v5621;

    // 0x140c070a2: mov r8, r13
    r8 = v4239;

    // 0x140c070a5: mov r14, r13
    r14 = v4239;

    // 0x140c070a8: xor r8, rdi
    r8 = v5650;

    // 0x140c070af: mov rcx, r8
    rcx = v5663;

    // 0x140c070b6: mov r10, r8
    r10 = v5663;

    // 0x140c070ce: shl r11d, 0x12
    r11 = t40;

    // 0x140c070e6: mov r15, qword ptr [rbp - 0x138]
    r15 = v3139;

    // 0x140c070ed: mov r13, r15
    r13 = v5742;

    // 0x140c07126: mov r10, r14
    r10 = v5654;

    // 0x140c07129: mov rax, r14
    rax = v5654;

    // 0x140c0712c: xor r10, rdi
    r10 = v5800;

    // 0x140c07133: mov rcx, r10
    rcx = v5813;

    // 0x140c0713a: mov r11, r10
    r11 = v5813;

    // 0x140c07171: or rcx, r8
    rcx = v5780;

    // 0x140c07182: mov r10, r14
    r10 = v5654;

    // 0x140c07185: xor r10, r8
    r10 = v5916;

    // 0x140c0718c: mov rcx, r10
    rcx = v5927;

    // 0x140c07193: mov r11, r10
    r11 = v5927;

    // 0x140c071d3: imul r13, rcx
    r13 = v5756;

    // 0x140c07228: mov r8, r15
    r8 = v5742;

    // 0x140c07246: add rdi, rdx
    rdi = v6131;

    // 0x140c07249: imul rcx, rsi
    rcx = v6090;

    // 0x140c0724d: mov r14, rsi
    r14 = v6061;

    // 0x140c07267: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3113;

    // 0x140c07276: mov r10, rax
    r10 = v5804;

    // 0x140c0728a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3643;

    // 0x140c072a3: add rdi, r8
    rdi = v6236;

    // 0x140c072a9: sub rdi, rdx
    rdi = v6252;

    // 0x140c072bc: add r13, rdx
    r13 = v6278;

    // 0x140c072bf: mov r11, qword ptr [rbp - 0x38]
    r11 = v2825;

    // 0x140c072c7: add r13, rdi
    r13 = v6286;

    // 0x140c072fb: imul rax, r14
    rax = v6347;

    // 0x140c07333: mov r8, qword ptr [rbp - 0x238]
    r8 = v3741;

    // 0x140c0733a: sub rcx, rdx
    rcx = v6407;

    // 0x140c07350: add rax, rdx
    rax = v6443;

    // 0x140c07364: add rcx, rdi
    rcx = v6461;

    // 0x140c07388: add rax, r15
    rax = v6526;

    // 0x140c07392: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3842;

    // 0x140c0739c: mov r12, qword ptr [rbp - 0x98]
    r12 = v3821;

    // 0x140c073ac: mov r13, r12
    r13 = v6557;

    // 0x140c073bd: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4800;

    // 0x140c073c7: mov r10, qword ptr [rbp - 0x48]
    r10 = v4357;

    // 0x140c073e4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3875;

    // 0x140c07409: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5241;

    // 0x140c07410: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3862;

    // 0x140c0744f: mov rdx, rdi
    rdx = v6717;

    // 0x140c0745e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4347;

    // 0x140c07470: mov r15, qword ptr [rbp - 0x110]
    r15 = v5266;

    // 0x140c07477: lea esi, [rbx + r15]
    rsi = t41;

    // 0x140c0747b: sub esi, ecx
    rsi = t41;

    // 0x140c07496: sub esi, ebx
    rsi = t41;

    // 0x140c074a7: mov rcx, r11
    rcx = v7020;

    // 0x140c074b9: mov r9, r14
    r9 = v7013;

    // 0x140c07522: mov rax, qword ptr [rbp - 0x48]
    rax = v4357;

    // 0x140c0752e: mov rax, r15
    rax = v6931;

    // 0x140c07531: shr rax, 0x1d
    rax = t42;

    // 0x140c07535: lea r8d, [rsi + rax]
    r8 = t43;

    // 0x140c0753c: sub r8b, dil
    r8 = t44;

    // 0x140c0754e: sub r8b, r10b
    r8 = t44;

    // 0x140c0755d: sub r8b, bl
    r8 = t44;

    // 0x140c07560: mov r10, qword ptr [rbp - 0x50]
    r10 = v4347;

    // 0x140c07568: and al, sil
    rax = t45;

    // 0x140c0756b: add al, al
    rax = t45;

    // 0x140c0756d: lea edi, [r8 + r10]
    rdi = t46;

    // 0x140c07571: sub dil, al
    rdi = t47;

    // 0x140c07574: mov r15d, r8d
    r15 = t48;

    // 0x140c07577: sub r8b, al
    r8 = t44;

    // 0x140c07587: sub dil, r10b
    rdi = t47;

    // 0x140c0758a: mov eax, edi
    rax = t49;

    // 0x140c0758c: and al, 1
    rax = t50;

    // 0x140c0758e: add al, al
    rax = t51;

    // 0x140c07590: mov r12d, edi
    r12 = t52;

    // 0x140c07593: sub r12b, al
    r12 = t53;

    // 0x140c07596: mov rax, qword ptr [rbp - 0x138]
    rax = v6534;

    // 0x140c075b4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6593;

    // 0x140c075c4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6672;

    // 0x140c075d4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6787;

    // 0x140c075ea: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6838;

    // 0x140c07600: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6903;

    // 0x140c07616: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6959;

    // 0x140c07620: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6994;

    // 0x140c07627: and ecx, eax
    rcx = t54;

    // 0x140c07651: mov cl, byte ptr [rbp - 0x90]
    rcx = t55;

    // 0x140c07657: and cl, 7
    rcx = t55;

    // 0x140c07685: mov r9b, byte ptr [rbp - 0x88]
    r9 = t56;

    // 0x140c0768c: and r9b, 7
    r9 = t57;

    // 0x140c07697: and r15b, 7
    r15 = t58;

    // 0x140c0769f: mov eax, r8d
    rax = t59;

    // 0x140c076a2: and al, 7
    rax = t60;

    // 0x140c076a7: mov eax, edi
    rax = t61;

    // 0x140c076a9: and al, 7
    rax = t62;

    // 0x140c076ae: mov eax, r12d
    rax = t63;

    // 0x140c076b1: and al, 7
    rax = t64;

    // 0x140c076b6: inc r12b
    r12 = t65;

    // 0x140c076b9: and r12b, 7
    r12 = t66;

    // 0x140c076bd: mov rax, qword ptr [rbp - 0x118]
    rax = v5241;

    // 0x140c076d3: seta r15b
    r15 = t67;

    // 0x140c076da: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3842;

    // 0x140c076f3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3821;

    // 0x140c0770b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3875;

    // 0x140c0771c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4357;

    // 0x140c0772a: mov r10b, byte ptr [rbp - 2]
    r10 = t57;

    // 0x140c07731: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5266;

    // 0x140c0773c: shr ecx, 0x1f
    rcx = t68;

    // 0x140c07746: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4347;

    // 0x140c0774d: shr r8b, 2
    r8 = t69;

    // 0x140c07751: and r8b, cl
    r8 = t70;

    // 0x140c07754: inc dil
    rdi = t71;

    // 0x140c07757: and dil, 7
    rdi = t72;

    // 0x140c0778c: mov bl, byte ptr [rbp - 9]
    rbx = t57;

    // 0x140c07795: mov sil, byte ptr [rbp - 6]
    rsi = t57;

    // 0x140c077aa: adc r15b, 0
    r15 = t67;

    // 0x140c077b0: adc r15b, byte ptr [rbp - 0x170]
    r15 = t67;

    // 0x140c077ba: adc r15b, byte ptr [rbp - 0x58]
    r15 = t73;

    // 0x140c077c1: adc r15b, byte ptr [rbp - 3]
    r15 = t74;

    // 0x140c077c5: mov cl, byte ptr [rbp - 1]
    rcx = t75;

    // 0x140c077cb: setne sil
    rsi = t76;

    // 0x140c077d2: seta cl
    rcx = t77;

    // 0x140c077d8: sbb r15b, al
    r15 = t78;

    // 0x140c077db: mov eax, r15d
    rax = t79;

    // 0x140c077de: and al, 1
    rax = t80;

    // 0x140c077e0: mov edx, r15d
    rdx = t81;

    // 0x140c077e3: add r15b, sil
    r15 = t82;

    // 0x140c077e6: sub r15b, al
    r15 = t83;

    // 0x140c077e9: or dl, 3
    rdx = t84;

    // 0x140c077ec: lea edi, [r15 + 4]
    rdi = t85;

    // 0x140c077f0: mov eax, edi
    rax = t85;

    // 0x140c077f2: sub al, cl
    rax = t86;

    // 0x140c077f4: sub al, dl
    rax = t87;

    // 0x140c077f6: mov r9d, eax
    r9 = t88;

    // 0x140c077f9: shl al, 3
    rax = t89;

    // 0x140c077fc: or al, r12b
    rax = t90;

    // 0x140c077ff: mov r10d, eax
    r10 = t91;

    // 0x140c07802: and r9b, 7
    r9 = t92;

    // 0x140c07806: not r15b
    r15 = t93;

    // 0x140c0780d: sete bl
    rbx = t94;

    // 0x140c07810: and bl, sil
    rbx = t95;

    // 0x140c07813: and dil, 7
    rdi = t96;

    // 0x140c0781b: setb al
    rax = t97;

    // 0x140c0781e: or al, bl
    rax = t98;

    // 0x140c07820: add dl, cl
    rdx = t99;

    // 0x140c07822: neg dl
    rdx = t100;

    // 0x140c07827: sete dl
    rdx = t101;

    // 0x140c0782a: and dl, cl
    rdx = t102;

    // 0x140c0782f: seta cl
    rcx = t103;

    // 0x140c07838: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6994;

    // 0x140c0783f: mov esi, edi
    rsi = t41;

    // 0x140c07841: and esi, r8d
    rsi = t104;

    // 0x140c07844: add esi, esi
    rsi = t105;

    // 0x140c0784c: add edi, r8d
    rdi = t106;

    // 0x140c0784f: mov ebx, edi
    rbx = t106;

    // 0x140c07851: sub edi, esi
    rdi = t107;

    // 0x140c0785f: or cl, dl
    rcx = t108;

    // 0x140c07861: sub al, cl
    rax = t109;

    // 0x140c07863: shl al, 6
    rax = t110;

    // 0x140c07866: and r10b, 0x3f
    r10 = t111;

    // 0x140c0786a: or r10b, al
    r10 = t112;

    // 0x140c07876: and ebx, eax
    rbx = t113;

    // 0x140c0787e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4028;

    // 0x140c078b1: mov rax, qword ptr [rbp - 0x160]
    rax = v4403;

    // 0x140c078ba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5299;

    // 0x140c078ed: mov r14, rax
    r14 = v8771;

    // 0x140c078f2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7494;

    // 0x140c07901: mov rax, qword ptr [rbp - 0x68]
    rax = v7526;

    // 0x140c0794b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7558;

    // 0x140c0798f: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7590;

    // 0x140c079ba: mov rcx, rdx
    rcx = v9059;

    // 0x140c07a13: mov r10, qword ptr [rbp - 0x40]
    r10 = v7622;

    // 0x140c07a20: mov rax, qword ptr [rbp - 0x160]
    rax = v4403;

    // 0x140c07a36: mov rdi, r14
    rdi = v8773;

    // 0x140c07a87: mov rax, r10
    rax = v9202;

    // 0x140c07a8d: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8735;

    // 0x140c07aea: mov rax, qword ptr [rbp - 0x190]
    rax = v4425;

    // 0x140c07af1: mov rdx, qword ptr [rbp - 0x268]
    rdx = v5323;

    // 0x140c07af8: add edx, eax
    rdx = t19;

    // 0x140c07afa: add edx, dword ptr [rbp - 0x178]
    rdx = t19;

    // 0x140c07b00: sub edx, esi
    rdx = t19;

    // 0x140c07b02: add edx, r10d
    rdx = t19;

    // 0x140c07b05: add edx, r8d
    rdx = t19;

    // 0x140c07b08: sub edx, r14d
    rdx = t19;

    // 0x140c07b0e: add edx, ebx
    rdx = t19;

    // 0x140c07b17: sub edx, r10d
    rdx = t19;

    // 0x140c07b1a: sub edx, r9d
    rdx = t19;

    // 0x140c07b1d: sub edx, edi
    rdx = t19;

    // 0x140c07b1f: add edx, ecx
    rdx = t19;

    // 0x140c07b26: sub edx, esi
    rdx = t19;

    // 0x140c07b28: sub edx, r12d
    rdx = t19;

    // 0x140c07b31: add edx, ecx
    rdx = t19;

    // 0x140c07b33: sub edx, r15d
    rdx = t19;

    // 0x140c07b36: sub edx, r11d
    rdx = t19;

    // 0x140c07b39: mov r8, qword ptr [rbp - 0x18]
    r8 = v7666;

    // 0x140c07b3d: mov r15d, dword ptr [rbp - 0x158]
    r15 = t114;

    // 0x140c07b47: adc dx, 0
    rdx = t115;

    // 0x140c07b7a: sub edx, ecx
    rdx = t116;

    // 0x140c07b8f: mov esi, dword ptr [rbp - 0x20c]
    rsi = t54;

    // 0x140c07b95: mov ecx, esi
    rcx = t54;

    // 0x140c07b97: shr ecx, 0x11
    rcx = t117;

    // 0x140c07b9d: sbb dx, r13w
    rdx = t118;

    // 0x140c07ba1: sub edx, eax
    rdx = t119;

    // 0x140c07ba3: lea esi, [rcx + rdx*2]
    rsi = t120;

    // 0x140c07bab: mov ecx, esi
    rcx = t120;

    // 0x140c07bad: and ecx, eax
    rcx = t121;

    // 0x140c07bb4: mov ebx, dword ptr [rbp - 0x1c]
    rbx = t107;

    // 0x140c07bb7: and ebx, edi
    rbx = t122;

    // 0x140c07bb9: mov edi, dword ptr [rbp - 0xec]
    rdi = t113;

    // 0x140c07bc1: mov r8d, ebx
    r8 = t122;

    // 0x140c07bc4: adc cx, 0
    rcx = t123;

    // 0x140c07bcf: mov edi, edx
    rdi = t119;

    // 0x140c07bd1: adc di, 0
    rdi = t124;

    // 0x140c07bd5: sub edi, ecx
    rdi = t125;

    // 0x140c07bd7: shl edi, 0x12
    rdi = t126;

    // 0x140c07bda: or edi, r8d
    rdi = t127;

    // 0x140c07be3: add edi, r11d
    rdi = t128;

    // 0x140c07be6: mov cl, byte ptr [rbp - 0x58]
    rcx = t129;

    // 0x140c07be9: shr edi, cl
    rdi = t130;

    // 0x140c07beb: mov r8, qword ptr [rbp - 0x108]
    r8 = v6994;

    // 0x140c07bf2: lea ecx, [rdi + r8]
    rcx = t131;

    // 0x140c07bf6: and r8d, edi
    r8 = t132;

    // 0x140c07bf9: mov r14, rdi
    r14 = v9990;

    // 0x140c07c00: add r8d, r8d
    r8 = t133;

    // 0x140c07c03: mov edi, ecx
    rdi = t131;

    // 0x140c07c05: sub ecx, r8d
    rcx = t134;

    // 0x140c07c08: mov r8d, r14d
    r8 = t130;

    // 0x140c07c0b: shr r8d, 0x11
    r8 = t135;

    // 0x140c07c0f: and r8d, esi
    r8 = t136;

    // 0x140c07c12: mov r9d, r14d
    r9 = t130;

    // 0x140c07c1a: and r9d, esi
    r9 = t137;

    // 0x140c07c1d: and edi, esi
    rdi = t138;

    // 0x140c07c25: and r13d, ecx
    r13 = t139;

    // 0x140c07c28: mov r10d, ecx
    r10 = t134;

    // 0x140c07c2b: and r10d, esi
    r10 = t140;

    // 0x140c07c2e: add r13d, r13d
    r13 = t141;

    // 0x140c07c31: add ebx, ecx
    rbx = t142;

    // 0x140c07c39: and ebx, esi
    rbx = t143;

    // 0x140c07c41: neg r13d
    r13 = t144;

    // 0x140c07c44: mov esi, r14d
    rsi = t130;

    // 0x140c07c47: shr esi, 0x12
    rsi = t145;

    // 0x140c07c4d: adc r8w, 0
    r8 = t146;

    // 0x140c07c55: lea ecx, [rcx + r13 + 0x2773c]
    rcx = t147;

    // 0x140c07c5d: adc si, dx
    rsi = t148;

    // 0x140c07c60: sub esi, r8d
    rsi = t149;

    // 0x140c07c63: shr r10d, 0x11
    r10 = t150;

    // 0x140c07c67: lea edi, [r10 + rsi*2]
    rdi = t151;

    // 0x140c07c6b: and edi, eax
    rdi = t152;

    // 0x140c07c6d: and ecx, r15d
    rcx = t153;

    // 0x140c07c72: adc di, 0
    rdi = t154;

    // 0x140c07c79: adc si, 0
    rsi = t155;

    // 0x140c07c7d: sub esi, edi
    rsi = t156;

    // 0x140c07c7f: shl esi, 0x12
    rsi = t157;

    // 0x140c07c82: or esi, ecx
    rsi = t158;

    // 0x140c07c84: add esi, r11d
    rsi = t159;

    // 0x140c07c87: mov eax, esi
    rax = t159;

    // 0x140c07c8e: and eax, ecx
    rax = t160;

    // 0x140c07c90: shr esi, 0x10
    rsi = t161;

    // 0x140c07c93: imul edx, esi, 0x11850000
    rdx = t162;

    // 0x140c07c99: imul ecx, eax, 0xe09a1185
    rcx = t163;

    // 0x140c07c9f: add ecx, edx
    rcx = t164;

    // 0x140c07ca7: lea r9d, [rcx + r8]
    r9 = t165;

    // 0x140c07cab: mov esi, r9d
    rsi = t165;

    // 0x140c07cae: and esi, r15d
    rsi = t166;

    // 0x140c07cb1: mov edi, esi
    rdi = t166;

    // 0x140c07cb3: shr edi, 0xc
    rdi = t167;

    // 0x140c07cb6: lea eax, [rdi + rcx]
    rax = t168;

    // 0x140c07cb9: shr ecx, 0x12
    rcx = t169;

    // 0x140c07cbf: adc cx, 0
    rcx = t170;

    // 0x140c07cc8: lea r10d, [rcx + rdx]
    r10 = t171;

    // 0x140c07ccc: mov ebx, r10d
    rbx = t171;

    // 0x140c07ccf: shl r10d, 6
    r10 = t172;

    // 0x140c07cd3: or edi, r10d
    rdi = t173;

    // 0x140c07cd6: and edi, r9d
    rdi = t174;

    // 0x140c07cd9: and ebx, 0x3fff
    rbx = t175;

    // 0x140c07cdf: mov r9d, esi
    r9 = t166;

    // 0x140c07ce2: shr r9d, 0x11
    r9 = t176;

    // 0x140c07ce6: lea r11d, [r9 + rcx*2]
    r11 = t177;

    // 0x140c07cea: add r11d, 0x551a
    r11 = t178;

    // 0x140c07cf1: mov r9d, ebx
    r9 = t175;

    // 0x140c07cf4: shr ebx, 0xb
    rbx = t179;

    // 0x140c07cf7: and ebx, r11d
    rbx = t180;

    // 0x140c07cfa: add eax, r8d
    rax = t181;

    // 0x140c07cfd: add eax, r10d
    rax = t182;

    // 0x140c07d00: add edi, edi
    rdi = t183;

    // 0x140c07d02: mov r8d, eax
    r8 = t182;

    // 0x140c07d05: sub eax, edi
    rax = t184;

    // 0x140c07d07: shr r9d, 0xc
    r9 = t185;

    // 0x140c07d11: and r8d, r10d
    r8 = t186;

    // 0x140c07d14: mov edi, eax
    rdi = t184;

    // 0x140c07d16: and edi, r10d
    rdi = t187;

    // 0x140c07d22: adc bx, 0
    rbx = t188;

    // 0x140c07d26: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3284;

    // 0x140c07d2d: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3446;

    // 0x140c07d34: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3465;

    // 0x140c07d42: adc r9w, cx
    r9 = t189;

    // 0x140c07d46: sub r9d, ebx
    r9 = t190;

    // 0x140c07d49: mov esi, eax
    rsi = t184;

    // 0x140c07d4b: shl esi, 7
    rsi = t191;

    // 0x140c07d4e: lea ecx, [r9 + rsi]
    rcx = t192;

    // 0x140c07d52: add r9d, edx
    r9 = t193;

    // 0x140c07d55: and r9d, esi
    r9 = t194;

    // 0x140c07d58: add r9d, r9d
    r9 = t195;

    // 0x140c07d5b: sub ecx, r9d
    rcx = t196;

    // 0x140c07d5e: mov esi, ecx
    rsi = t196;

    // 0x140c07d60: add esi, edx
    rsi = t197;

    // 0x140c07d62: shr esi, 9
    rsi = t198;

    // 0x140c07d65: and esi, 0x1f
    rsi = t199;

    // 0x140c07d68: mov edx, esi
    rdx = t199;

    // 0x140c07d6a: and edx, eax
    rdx = t200;

    // 0x140c07d6c: add esi, eax
    rsi = t201;

    // 0x140c07d6e: add edx, edx
    rdx = t202;

    // 0x140c07d70: mov eax, esi
    rax = t201;

    // 0x140c07d72: sub esi, edx
    rsi = t203;

    // 0x140c07d74: and eax, r13d
    rax = t204;

    // 0x140c07d79: adc cx, 0x2a8d
    rcx = t205;

    // 0x140c07d7e: and esi, r13d
    rsi = t206;

    // 0x140c07d83: sbb cx, 0
    rcx = t207;

    // 0x140c07d87: shl ecx, 0x12
    rcx = t208;

    // 0x140c07d8a: or ecx, esi
    rcx = t209;

    // 0x140c07d91: and edx, ecx
    rdx = t210;

    // 0x140c07d93: shr ecx, 0x10
    rcx = t211;

    // 0x140c07d96: imul eax, ecx, 0xbf390000
    rax = t212;

    // 0x140c07d9c: imul ecx, edx, 0x4809bf39
    rcx = t213;

    // 0x140c07da2: lea r11d, [rcx + rax]
    r11 = t214;

    // 0x140c07da6: add eax, ecx
    rax = t215;

    // 0x140c07da8: add eax, 0x3afe3
    rax = t216;

    // 0x140c07dad: mov edx, eax
    rdx = t216;

    // 0x140c07daf: and edx, r13d
    rdx = t217;

    // 0x140c07db2: mov ecx, edx
    rcx = t217;

    // 0x140c07db4: mov r8, rdx
    r8 = v10813;

    // 0x140c07db7: shr ecx, 9
    rcx = t218;

    // 0x140c07dba: mov edx, ecx
    rdx = t218;

    // 0x140c07dbc: and dl, 1
    rdx = t219;

    // 0x140c07dbf: add dl, dl
    rdx = t220;

    // 0x140c07dc1: lea esi, [rcx + 1]
    rsi = t221;

    // 0x140c07dc4: mov ebx, esi
    rbx = t221;

    // 0x140c07dc6: sub sil, dl
    rsi = t222;

    // 0x140c07dc9: mov edx, r11d
    rdx = t214;

    // 0x140c07dcc: and edx, r13d
    rdx = t223;

    // 0x140c07dcf: mov edi, ecx
    rdi = t218;

    // 0x140c07dd1: and dil, 7
    rdi = t224;

    // 0x140c07dd5: and bl, 7
    rbx = t225;

    // 0x140c07dd8: mov r9d, r8d
    r9 = t217;

    // 0x140c07ddb: mov r14, r8
    r14 = v10822;

    // 0x140c07de5: shr r9d, 0xc
    r9 = t226;

    // 0x140c07de9: mov r8d, r9d
    r8 = t226;

    // 0x140c07dec: and r8b, 7
    r8 = t227;

    // 0x140c07df3: adc r9b, 0
    r9 = t228;

    // 0x140c07df7: mov edi, r9d
    rdi = t229;

    // 0x140c07dfa: and dil, 7
    rdi = t230;

    // 0x140c07dfe: and sil, 7
    rsi = t231;

    // 0x140c07e05: sbb r9b, 0
    r9 = t232;

    // 0x140c07e09: mov ebx, r9d
    rbx = t233;

    // 0x140c07e0c: shl r9b, 3
    r9 = t234;

    // 0x140c07e10: or r9b, sil
    r9 = t235;

    // 0x140c07e13: mov r15d, r9d
    r15 = t236;

    // 0x140c07e16: and bl, 7
    rbx = t237;

    // 0x140c07e19: mov esi, eax
    rsi = t216;

    // 0x140c07e1b: shr esi, 0xf
    rsi = t238;

    // 0x140c07e21: adc sil, 0
    rsi = t239;

    // 0x140c07e2f: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3403;

    // 0x140c07e36: mov r12, qword ptr [r8 + r9]
    r12 = v10541;

    // 0x140c07e3d: sbb sil, 0
    rsi = t240;

    // 0x140c07e45: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3572;

    // 0x140c07e56: shl sil, 6
    rsi = t241;

    // 0x140c07e5a: and r15b, 0x3f
    r15 = t242;

    // 0x140c07e5e: or r15b, sil
    r15 = t243;

    // 0x140c07e72: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x140c07e79: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3180;

    // 0x140c07e90: mov r15, qword ptr [rbp - 0x38]
    r15 = v2825;

    // 0x140c07e9f: shr r11d, 0x12
    r11 = t244;

    // 0x140c07ea6: adc r11w, 0
    r11 = t245;

    // 0x140c07eb2: lea r8d, [r11 + 0x26d9]
    r8 = t246;

    // 0x140c07eb9: mov edx, r8d
    rdx = t246;

    // 0x140c07ebc: shl edx, 9
    rdx = t247;

    // 0x140c07ebf: add ecx, edx
    rcx = t248;

    // 0x140c07ec1: inc ecx
    rcx = t249;

    // 0x140c07ec3: mov edx, eax
    rdx = t216;

    // 0x140c07ec5: shr edx, 8
    rdx = t250;

    // 0x140c07ec8: and edx, 2
    rdx = t251;

    // 0x140c07ecb: mov esi, ecx
    rsi = t249;

    // 0x140c07ecd: sub esi, edx
    rsi = t252;

    // 0x140c07ecf: shl eax, 5
    rax = t253;

    // 0x140c07ed2: shr r8d, 9
    r8 = t254;

    // 0x140c07ed6: and r8d, 0x1f
    r8 = t255;

    // 0x140c07eda: or r8d, eax
    r8 = t256;

    // 0x140c07ee4: and ecx, r13d
    rcx = t257;

    // 0x140c07eea: mov eax, r8d
    rax = t256;

    // 0x140c07eed: adc ax, 0
    rax = t258;

    // 0x140c07ef1: and esi, r13d
    rsi = t259;

    // 0x140c07ef6: sbb ax, 0
    rax = t260;

    // 0x140c07efa: shl eax, 0x12
    rax = t261;

    // 0x140c07efd: or eax, esi
    rax = t262;

    // 0x140c07f1f: mov rbx, rcx
    rbx = v11362;

    // 0x140c07f2c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3217;

    // 0x140c07f33: mov rdx, r13
    rdx = v11374;

    // 0x140c07f36: xor rdx, rax
    rdx = v11372;

    // 0x140c07f3d: mov rcx, rdx
    rcx = v11385;

    // 0x140c07f44: mov rsi, rdx
    rsi = v11385;

    // 0x140c07f51: mov r8, rsi
    r8 = v11414;

    // 0x140c07f5e: mov rdi, r13
    rdi = v11374;

    // 0x140c07f61: xor rdi, rdx
    rdi = v11423;

    // 0x140c07f68: mov rcx, rdi
    rcx = v11434;

    // 0x140c07f6f: mov rsi, rdi
    rsi = v11434;

    // 0x140c07f76: shr rsi, cl
    rsi = v11449;

    // 0x140c07f84: mov r11, r8
    r11 = v11467;

    // 0x140c07f9f: mov rdi, r13
    rdi = v11374;

    // 0x140c07fa2: xor rdi, rax
    rdi = v11498;

    // 0x140c07fa9: mov rcx, rdi
    rcx = v11509;

    // 0x140c07fb0: mov rdx, rdi
    rdx = v11509;

    // 0x140c07fce: mov rdi, r13
    rdi = v11374;

    // 0x140c07fd1: xor rdi, rax
    rdi = v11556;

    // 0x140c07fd8: mov rcx, rdi
    rcx = v11567;

    // 0x140c07fdf: mov r8, rdi
    r8 = v11567;

    // 0x140c07ff6: mov r14, rcx
    r14 = v11598;

    // 0x140c08017: mov rdi, rax
    rdi = v11638;

    // 0x140c0802c: mov rax, r9
    rax = v11087;

    // 0x140c08050: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v11701;

    // 0x140c08062: mov r11, qword ptr [rbp - 0x198]
    r11 = v6061;

    // 0x140c08080: imul rax, rcx
    rax = v11750;

    // 0x140c08084: mov rcx, r14
    rcx = v11605;

    // 0x140c08097: mov r8, r13
    r8 = v11374;

    // 0x140c0809a: xor r8, rdi
    r8 = v11773;

    // 0x140c080a1: mov rcx, r8
    rcx = v11784;

    // 0x140c080a8: mov r9, r8
    r9 = v11784;

    // 0x140c080b9: mov rcx, r11
    rcx = v11728;

    // 0x140c080db: mov r11, rdi
    r11 = v11867;

    // 0x140c080eb: mov r9, r13
    r9 = v11374;

    // 0x140c080ee: xor r9, r8
    r9 = v11873;

    // 0x140c080f5: mov rcx, r9
    rcx = v11884;

    // 0x140c080fc: mov rbx, r9
    rbx = v11884;

    // 0x140c08103: shr rbx, cl
    rbx = v11899;

    // 0x140c08109: mov r14, r11
    r14 = v11913;

    // 0x140c08124: mov rdx, rbx
    rdx = v11944;

    // 0x140c08134: mov r9, r12
    r9 = v11026;

    // 0x140c08137: mov r8, r12
    r8 = v11026;

    // 0x140c0813a: xor r8, rdi
    r8 = t263;

    // 0x140c0813d: imul r8, rdi
    r8 = t264;

    // 0x140c08141: mov rcx, r8
    rcx = v11993;

    // 0x140c08144: shr rcx, 0x3c
    rcx = t265;

    // 0x140c08148: mov rsi, r8
    rsi = v11993;

    // 0x140c0814b: shr rsi, 0x20
    rsi = t266;

    // 0x140c0814f: shr rsi, cl
    rsi = t267;

    // 0x140c0815f: xor rsi, r8
    rsi = t268;

    // 0x140c08162: imul rsi, rdi
    rsi = t269;

    // 0x140c08170: mov r8, r12
    r8 = v11026;

    // 0x140c08173: xor r8, rdi
    r8 = t270;

    // 0x140c08176: imul r8, rdi
    r8 = t271;

    // 0x140c0817a: mov rcx, r8
    rcx = v12054;

    // 0x140c0817d: shr rcx, 0x3c
    rcx = t272;

    // 0x140c08181: mov rdx, r8
    rdx = v12054;

    // 0x140c08184: shr rdx, 0x20
    rdx = t273;

    // 0x140c08188: shr rdx, cl
    rdx = t274;

    // 0x140c0818b: xor rdx, r8
    rdx = t275;

    // 0x140c0818e: imul rdx, rdi
    rdx = t276;

    // 0x140c08192: xor rsi, rdx
    rsi = t277;

    // 0x140c0819f: xor rcx, rsi
    rcx = t278;

    // 0x140c081a2: mov r12, rcx
    r12 = v12103;

    // 0x140c081b6: mov rdi, r9
    rdi = v11982;

    // 0x140c081c0: xor rdi, rsi
    rdi = t279;

    // 0x140c081c3: imul rdi, rsi
    rdi = t280;

    // 0x140c081c7: mov rcx, rdi
    rcx = v12145;

    // 0x140c081ca: shr rcx, 0x3c
    rcx = t281;

    // 0x140c081ce: mov r8, rdi
    r8 = v12145;

    // 0x140c081d1: shr r8, 0x20
    r8 = t282;

    // 0x140c081d5: shr r8, cl
    r8 = t283;

    // 0x140c081d8: xor r8, rdi
    r8 = t284;

    // 0x140c081db: imul r8, rsi
    r8 = t285;

    // 0x140c081e3: xor r8, rdx
    r8 = t286;

    // 0x140c081f2: xor rsi, r8
    rsi = t287;

    // 0x140c081f5: sete cl
    rcx = t288;

    // 0x140c08209: mov r8, r9
    r8 = v11982;

    // 0x140c0820c: xor r8, rdi
    r8 = t289;

    // 0x140c0820f: imul r8, rdi
    r8 = t290;

    // 0x140c08213: mov rcx, r8
    rcx = v12236;

    // 0x140c08216: shr rcx, 0x3c
    rcx = t291;

    // 0x140c0821a: mov r9, r8
    r9 = v12236;

    // 0x140c0821d: shr r9, 0x20
    r9 = t292;

    // 0x140c08221: shr r9, cl
    r9 = t293;

    // 0x140c08224: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v4163;

    // 0x140c0822b: mov rbx, qword ptr [rbp - 0x130]
    rbx = v4221;

    // 0x140c0823a: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v3895;

    // 0x140c08245: xor r9, r8
    r9 = t294;

    // 0x140c08248: imul r9, rdi
    r9 = t295;

    // 0x140c0824c: xor r9, rdx
    r9 = t296;

    // 0x140c08259: xor rcx, r9
    rcx = t297;

    // 0x140c08263: or rsi, r12
    rsi = t298;

    // 0x140c08266: or rsi, rcx
    rsi = t299;

    // 0x140c0826e: setne cl
    rcx = t300;

    // 0x140c08271: add r11, rax
    r11 = v11962;

    // 0x140c08274: mov rax, qword ptr [rbp - 0x168]
    rax = v3113;

    // 0x140c0829f: lea rdi, [r11 + rsi]
    rdi = v12350;

    // 0x140c082b4: add rdi, r14
    rdi = v12412;

    // 0x140c082c1: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4800;

    // 0x140c082c8: mov r9, r12
    r9 = v12438;

    // 0x140c082cb: xor r9, r8
    r9 = v12436;

    // 0x140c082d2: mov rcx, r9
    rcx = v12449;

    // 0x140c082d9: mov rdx, r9
    rdx = v12449;

    // 0x140c08301: mov r8, r12
    r8 = v12438;

    // 0x140c08304: xor r8, rdi
    r8 = v12499;

    // 0x140c0830b: mov rcx, r8
    rcx = v12510;

    // 0x140c08312: mov r9, r8
    r9 = v12510;

    // 0x140c0833d: mov r9, r12
    r9 = v12438;

    // 0x140c08340: xor r9, r8
    r9 = v12566;

    // 0x140c08347: mov rcx, r9
    rcx = v12577;

    // 0x140c0834e: mov r10, r9
    r10 = v12577;

    // 0x140c08383: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4663;

    // 0x140c0838a: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4724;

    // 0x140c083a6: mov r9, r12
    r9 = v12438;

    // 0x140c083a9: xor r9, r8
    r9 = v12674;

    // 0x140c083b0: mov rcx, r9
    rcx = v12685;

    // 0x140c083b7: mov r10, r9
    r10 = v12685;

    // 0x140c083c1: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4507;

    // 0x140c083f2: mov r8, qword ptr [rbp - 0x118]
    r8 = v5241;

    // 0x140c083fc: mov rax, qword ptr [rbp - 0xa0]
    rax = v3842;

    // 0x140c08405: add rcx, rcx
    rcx = v12786;

    // 0x140c08408: mov r9, qword ptr [rbp - 0x98]
    r9 = v3821;

    // 0x140c0840f: mov r15, r9
    r15 = v12801;

    // 0x140c08412: sub r15, rcx
    r15 = v12803;

    // 0x140c08415: add rax, r8
    rax = v12780;

    // 0x140c0841f: mov rbx, rax
    rbx = v12813;

    // 0x140c08422: sub rbx, rcx
    rbx = v12832;

    // 0x140c08425: mov r8, r12
    r8 = v12438;

    // 0x140c08428: add r8, r15
    r8 = v12805;

    // 0x140c08435: add r15, rax
    r15 = v12813;

    // 0x140c0844a: sub r15, rax
    r15 = v12870;

    // 0x140c08457: mov rax, r12
    rax = v12438;

    // 0x140c08464: xor rax, r12
    rax = v12930;

    // 0x140c0846b: mov rcx, rax
    rcx = v12939;

    // 0x140c08472: mov r10, rax
    r10 = v12939;

    // 0x140c08480: mov r9, qword ptr [rbp - 0x38]
    r9 = v12767;

    // 0x140c0849b: sub r10, rsi
    r10 = v13008;

    // 0x140c0849e: sub r10, r14
    r10 = v13016;

    // 0x140c084a1: sub r10, r13
    r10 = v13024;

    // 0x140c084b8: add r11, rsi
    r11 = v13050;

    // 0x140c084bb: add r11, r14
    r11 = v13058;

    // 0x140c084be: add r11, r13
    r11 = v13066;

    // 0x140c084d6: add rax, rcx
    rax = v13084;

    // 0x140c084ea: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3689;

    // 0x140c084f1: imul r12, rax
    r12 = t301;

    // 0x140c084f5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3217;

    // 0x140c084fc: sub rax, rsi
    rax = v13128;

    // 0x140c084ff: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6008;

    // 0x140c08506: mov rcx, r11
    rcx = v13144;

    // 0x140c08509: imul rcx, rax
    rcx = v13136;

    // 0x140c08517: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x140c0851e: add rsi, rcx
    rsi = v13148;

    // 0x140c08521: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3135;

    // 0x140c08528: sub rdi, rsi
    rdi = t302;

    // 0x140c0852b: add rdi, rdx
    rdi = t303;

    // 0x140c0852e: mov r10, qword ptr [rbp - 0x40]
    r10 = v11913;

    // 0x140c08532: or r10, qword ptr [rbp - 0xd8]
    r10 = v11730;

    // 0x140c08539: mov rdx, qword ptr [rbp - 0x200]
    rdx = v3728;

    // 0x140c08540: sub rdx, rsi
    rdx = t304;

    // 0x140c08543: imul rdx, r10
    rdx = v13200;

    // 0x140c08547: mov r14, r10
    r14 = v13191;

    // 0x140c08551: sub rdi, rdx
    rdi = t305;

    // 0x140c0855e: add r10, rdi
    r10 = t306;

    // 0x140c08561: add rcx, rdx
    rcx = t307;

    // 0x140c08564: sub rax, rcx
    rax = t308;

    // 0x140c08567: sub r12, rsi
    r12 = t309;

    // 0x140c0856a: lea rcx, [rsi + rdx]
    rcx = t310;

    // 0x140c0856e: sub r12, rdx
    r12 = t311;

    // 0x140c08576: add rcx, r10
    rcx = v13267;

    // 0x140c08579: sub rax, r10
    rax = v13251;

    // 0x140c0857c: sub r12, r10
    r12 = v13269;

    // 0x140c0857f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12642;

    // 0x140c08583: or rdx, qword ptr [rbp - 0x28]
    rdx = v12399;

    // 0x140c08592: add rcx, rax
    rcx = v13281;

    // 0x140c08595: sub r12, rax
    r12 = v13297;

    // 0x140c0859c: add r12, rcx
    r12 = v13329;

    // 0x140c085b3: mov r9, qword ptr [rbp - 0x240]
    r9 = v3702;

    // 0x140c085ba: sub r9, rax
    r9 = t312;

    // 0x140c085bd: mov rsi, rax
    rsi = v13370;

    // 0x140c085c7: mov rax, r14
    rax = v13212;

    // 0x140c085d7: lea rcx, [r9 + rdi]
    rcx = t313;

    // 0x140c085db: imul rax, rcx
    rax = v13411;

    // 0x140c085ec: lea rdx, [rsi + rax]
    rdx = t314;

    // 0x140c085f7: sub rcx, rdx
    rcx = t315;

    // 0x140c08604: add r12, rcx
    r12 = t316;

    // 0x140c08607: sub rdi, rax
    rdi = t317;

    // 0x140c0860e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4357;

    // 0x140c08612: mov rax, rcx
    rax = v13476;

    // 0x140c08615: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12813;

    // 0x140c0861c: add rax, rdx
    rax = v13480;

    // 0x140c0861f: add rax, r8
    rax = v12844;

    // 0x140c08622: add r15, r15
    r15 = v12921;

    // 0x140c08625: add r8, rdx
    r8 = v13480;

    // 0x140c08628: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v12878;

    // 0x140c0862f: sub r8, rsi
    r8 = v13506;

    // 0x140c08639: sub r8, r15
    r8 = v13516;

    // 0x140c08643: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3875;

    // 0x140c0864e: sub rax, rsi
    rax = v13490;

    // 0x140c08651: sub rax, r15
    rax = v13565;

    // 0x140c08658: add r8, r8
    r8 = v13554;

    // 0x140c0865b: mov r14, rax
    r14 = v13573;

    // 0x140c0865e: sub rax, r8
    rax = v13573;

    // 0x140c0866a: add rax, rax
    rax = v13612;

    // 0x140c0866d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5266;

    // 0x140c08674: mov edx, edi
    rdx = t318;

    // 0x140c0867a: add rdx, rcx
    rdx = v13630;

    // 0x140c0867d: sub rcx, rsi
    rcx = v13563;

    // 0x140c08680: sub rcx, r8
    rcx = v13651;

    // 0x140c08683: mov r13, rcx
    r13 = v13659;

    // 0x140c08686: sub rcx, rax
    rcx = v13659;

    // 0x140c08689: mov r10, rcx
    r10 = v13669;

    // 0x140c0868e: sub rdx, rsi
    rdx = v13643;

    // 0x140c08691: sub rdx, r8
    rdx = v13686;

    // 0x140c08694: sub rdx, rax
    rdx = v13694;

    // 0x140c08697: add rcx, rcx
    rcx = v13679;

    // 0x140c0869a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4347;

    // 0x140c0869e: lea rax, [rdx + rsi]
    rax = v13702;

    // 0x140c086a2: sub rax, rcx
    rax = v13720;

    // 0x140c086ac: sub rdx, rcx
    rdx = v13702;

    // 0x140c086b8: add rdx, rdx
    rdx = v13760;

    // 0x140c086bb: mov r8, rax
    r8 = v13722;

    // 0x140c086be: sub rax, rdx
    rax = v13722;

    // 0x140c086c1: mov rdx, rax
    rdx = v13777;

    // 0x140c086c4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9990;

    // 0x140c086c8: lea r11, [rcx + rax]
    r11 = t319;

    // 0x140c086cc: and eax, ecx
    rax = t320;

    // 0x140c086ce: add rax, rax
    rax = t321;

    // 0x140c086d1: mov r15, r11
    r15 = v13789;

    // 0x140c086d4: sub r11, rax
    r11 = t322;

    // 0x140c086e3: add r9, qword ptr [rbp - 0x60]
    r9 = t323;

    // 0x140c086e7: sub r9, r12
    r9 = v13832;

    // 0x140c086fd: mov r12, qword ptr [rbp - 0x130]
    r12 = v12834;

    // 0x140c08707: mov rdi, qword ptr [rbp - 0x128]
    rdi = v12870;

    // 0x140c08711: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12902;

    // 0x140c08729: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13535;

    // 0x140c0873e: mov r14, qword ptr [rbp - 0x120]
    r14 = v13593;

    // 0x140c0875c: and r8, rax
    r8 = t324;

    // 0x140c08774: and rdx, rax
    rdx = t325;

    // 0x140c0877e: and r15, rax
    r15 = t326;

    // 0x140c08781: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x140c08791: and ecx, r11d
    rcx = t327;

    // 0x140c08794: mov r9, r11
    r9 = v13809;

    // 0x140c08797: and r9, rax
    r9 = t328;

    // 0x140c0879a: add rcx, rcx
    rcx = t329;

    // 0x140c087a3: lea rdx, [r11 + r8]
    rdx = t330;

    // 0x140c087a7: and rdx, rax
    rdx = t331;

    // 0x140c087b1: neg rcx
    rcx = t332;

    // 0x140c087b6: mov r10, qword ptr [rbp - 0x88]
    r10 = v12813;

    // 0x140c087ee: mov rsi, qword ptr [rbp - 0x180]
    rsi = v13939;

    // 0x140c08806: mov rsi, qword ptr [rbp - 0x110]
    rsi = t333;

    // 0x140c08811: seta dil
    rdi = t334;

    // 0x140c08824: seta dil
    rdi = t335;

    // 0x140c0882b: mov r10, qword ptr [rbp - 0x188]
    r10 = v14052;

    // 0x140c08835: seta r12b
    r12 = t336;

    // 0x140c0883e: mov r9, qword ptr [rbp - 0x2a0]
    r9 = v5067;

    // 0x140c08845: mov r15, qword ptr [rbp - 0x298]
    r15 = v5128;

    // 0x140c08854: seta sil
    rsi = t337;

    // 0x140c0885c: mov r15, qword ptr [rbp - 0x2a8]
    r15 = v4835;

    // 0x140c08875: add rcx, r11
    rcx = t338;

    // 0x140c08878: add rcx, 0x2e52773c
    rcx = t339;

    // 0x140c0887f: mov r11, qword ptr [rbp - 0x128]
    r11 = v13966;

    // 0x140c0888f: mov r8, qword ptr [rbp - 0x288]
    r8 = v5545;

    // 0x140c08896: mov r9, qword ptr [rbp - 0x280]
    r9 = v5715;

    // 0x140c0889d: lea ebx, [r9 + r8]
    rbx = t340;

    // 0x140c088a1: add ebx, 0xc09c0000
    rbx = t341;

    // 0x140c088a7: mov r9, qword ptr [rbp - 0x130]
    r9 = v14002;

    // 0x140c088b1: adc edx, edi
    rdx = t342;

    // 0x140c088bd: and rcx, rdi
    rcx = t343;

    // 0x140c088c0: mov r10, qword ptr [rbp - 0x190]
    r10 = v14123;

    // 0x140c088ca: adc edx, esi
    rdx = t344;

    // 0x140c088cc: mov rsi, qword ptr [rbp - 0x290]
    rsi = v5405;

    // 0x140c088f8: mov rdi, qword ptr [rbp - 0x278]
    rdi = v6300;

    // 0x140c088ff: mov r8, qword ptr [rbp - 0x270]
    r8 = v6473;

    // 0x140c0890e: adc eax, dword ptr [rbp - 0x98]
    rax = t345;

    // 0x140c0891c: adc eax, r12d
    rax = t346;

    // 0x140c0891f: sub eax, edx
    rax = t347;

    // 0x140c08921: shl rax, 0x21
    rax = t348;

    // 0x140c08925: or rax, rcx
    rax = t349;

    // 0x140c08932: imul rcx, rax
    rcx = t350;

    // 0x140c08936: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13457;

    // 0x140c0893a: sub rdx, qword ptr [rbp - 0x1d8]
    rdx = t351;

    // 0x140c0894b: imul rax, qword ptr [rbp - 0x240]
    rax = t352;

    // 0x140c08953: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v13817;

    // 0x140c0895a: sub rdx, rdi
    rdx = v14598;

    // 0x140c0895d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13848;

    // 0x140c08961: sub rdx, rsi
    rdx = v14614;

    // 0x140c08964: add rcx, rdx
    rcx = t353;

    // 0x140c08967: add rax, rdx
    rax = t354;

    // 0x140c0896a: mov rdx, rdi
    rdx = v14612;

    // 0x140c0896d: add rdx, qword ptr [rbp - 0x1e0]
    rdx = v13426;

    // 0x140c08974: add rdx, rsi
    rdx = v14650;

    // 0x140c0897c: sub rax, rcx
    rax = v14640;

    // 0x140c0897f: add rdx, rcx
    rdx = v14658;

    // 0x140c08982: mov rcx, rdx
    rcx = v14678;

    // 0x140c0898f: add rdx, rcx
    rdx = t355;

    // 0x140c08992: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12972;

    // 0x140c0899a: add rdx, rax
    rdx = v14690;

    // 0x140c089a1: mov rax, qword ptr [rbp - 0x2d0]
    rax = v3715;

    // 0x140c089a8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3217;

    // 0x140c089af: sub rax, r9
    rax = v14723;

    // 0x140c089b2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v13307;

    // 0x140c089b9: or rsi, qword ptr [rbp - 0xd8]
    rsi = v11730;

    // 0x140c089c0: or rsi, qword ptr [rbp - 0x40]
    rsi = v14737;

    // 0x140c089d2: or rsi, rcx
    rsi = v14762;

    // 0x140c089d5: mov rdx, rcx
    rdx = v14698;

    // 0x140c089d8: or rsi, qword ptr [rbp - 0x18]
    rsi = v14769;

    // 0x140c089dc: imul rsi, rax
    rsi = v14727;

    // 0x140c089e0: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x140c089ed: mov r8, qword ptr [rbp - 0x200]
    r8 = v3728;

    // 0x140c089f4: mov rax, r8
    rax = v14808;

    // 0x140c089f7: shr rax, cl
    rax = t356;

    // 0x140c08a04: imul rcx, rax
    rcx = t357;

    // 0x140c08a12: imul rdi, rax
    rdi = t358;

    // 0x140c08a16: add rdi, r8
    rdi = t359;

    // 0x140c08a19: mov al, byte ptr [rbp - 0xd]
    rax = t360;

    // 0x140c08a1c: or al, byte ptr [rbp - 0x70]
    rax = t361;

    // 0x140c08a27: or r8, rdx
    r8 = v14850;

    // 0x140c08a2a: imul r8, rdi
    r8 = v14831;

    // 0x140c08a2e: add r8, rcx
    r8 = t362;

    // 0x140c08a31: add rsi, r9
    rsi = v14785;

    // 0x140c08a34: mov r10, qword ptr [rbp - 0x2d8]
    r10 = v3754;

    // 0x140c08a3b: mov rax, r10
    rax = v14884;

    // 0x140c08a3e: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v11982;

    // 0x140c08a45: sub rax, r14
    rax = t363;

    // 0x140c08a48: mov rdi, qword ptr [rbp - 0x2e0]
    rdi = v3083;

    // 0x140c08a4f: or rdi, qword ptr [rbp - 0x28]
    rdi = v14898;

    // 0x140c08a55: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v12314;

    // 0x140c08a5c: or r9, qword ptr [rbp - 0x1a8]
    r9 = t364;

    // 0x140c08a63: mov r9, qword ptr [rbp - 0x138]
    r9 = v7463;

    // 0x140c08a6a: mov ebx, dword ptr [rbp - 0xb0]
    rbx = t365;

    // 0x140c08a78: sete cl
    rcx = t366;

    // 0x140c08a7b: mov r15, qword ptr [rbp - 0x1b8]
    r15 = v12212;

    // 0x140c08a82: and r15d, ecx
    r15 = t367;

    // 0x140c08a85: or r15, rdi
    r15 = t368;

    // 0x140c08a88: imul r15, rax
    r15 = t369;

    // 0x140c08a8c: add r15, r14
    r15 = t370;

    // 0x140c08a8f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5241;

    // 0x140c08a96: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13630;

    // 0x140c08a9a: add rdi, rdx
    rdi = v14967;

    // 0x140c08a9d: mov rax, qword ptr [rbp - 0x2b8]
    rax = v5245;

    // 0x140c08aa4: add rax, rax
    rax = v14977;

    // 0x140c08aa7: mov rcx, rdi
    rcx = v14969;

    // 0x140c08aaa: mov r12, rdi
    r12 = v14969;

    // 0x140c08aad: sub rcx, rax
    rcx = v14987;

    // 0x140c08abf: and edi, ecx
    rdi = t371;

    // 0x140c08ac1: add rdi, rdi
    rdi = t372;

    // 0x140c08ac9: add rax, rcx
    rax = t373;

    // 0x140c08acc: mov r9, rax
    r9 = v15034;

    // 0x140c08acf: sub rax, rdi
    rax = t374;

    // 0x140c08adc: and rcx, r13
    rcx = t375;

    // 0x140c08adf: and r9, r13
    r9 = t376;

    // 0x140c08ae7: seta dil
    rdi = t377;

    // 0x140c08aeb: and rax, r13
    rax = t378;

    // 0x140c08af3: seta bl
    rbx = t379;

    // 0x140c08af6: mov r9, qword ptr [rbp - 0xf8]
    r9 = v11118;

    // 0x140c08afd: mov r14d, dword ptr [rbp - 0x1c]
    r14 = t262;

    // 0x140c08b08: adc edi, 0
    rdi = t380;

    // 0x140c08b0e: sbb edi, ebx
    rdi = t381;

    // 0x140c08b10: shl rdi, 0x21
    rdi = t382;

    // 0x140c08b14: or rdi, rax
    rdi = t383;

    // 0x140c08b21: imul rax, rdi
    rax = t384;

    // 0x140c08b2f: imul rdi, r10
    rdi = t385;

    // 0x140c08b33: sub rax, r15
    rax = t386;

    // 0x140c08b3b: sub rdi, r15
    rdi = t387;

    // 0x140c08b3e: add r15, rax
    r15 = v14957;

    // 0x140c08b41: sub rdi, rax
    rdi = v15192;

    // 0x140c08b44: mov r10, qword ptr [rbp - 0x38]
    r10 = v12972;

    // 0x140c08b4c: add rdi, r15
    rdi = v15200;

    // 0x140c08b4f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3875;

    // 0x140c08b56: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3842;

    // 0x140c08b5d: add rcx, rdx
    rcx = v15232;

    // 0x140c08b60: mov r9, qword ptr [rbp - 0x2e8]
    r9 = v3844;

    // 0x140c08b67: add r9, r9
    r9 = v15242;

    // 0x140c08b6a: mov rax, rcx
    rax = v15234;

    // 0x140c08b6d: mov r15, rcx
    r15 = v15234;

    // 0x140c08b70: sub rax, r9
    rax = v15252;

    // 0x140c08b7d: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3217;

    // 0x140c08b8c: add r9, r14
    r9 = v15266;

    // 0x140c08b8f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x140c08ba1: add rcx, rcx
    rcx = v15301;

    // 0x140c08ba7: add rcx, rax
    rcx = v15256;

    // 0x140c08bd3: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v11658;

    // 0x140c08bfa: or r11, rcx
    r11 = v15373;

    // 0x140c08c0b: mov r10, qword ptr [rbp - 0x2f0]
    r10 = v3767;

    // 0x140c08c12: sub rcx, r10
    rcx = v15458;

    // 0x140c08c28: add r10, rcx
    r10 = v15472;

    // 0x140c08c2b: sub rax, rcx
    rax = v15478;

    // 0x140c08c2e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12972;

    // 0x140c08c36: add rax, r10
    rax = v15482;

    // 0x140c08c39: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v5787;

    // 0x140c08c40: or rcx, qword ptr [rbp - 0x2b0]
    rcx = v5991;

    // 0x140c08c47: mov r10, qword ptr [rbp - 0x2c0]
    r10 = v5887;

    // 0x140c08c4e: or r10, rcx
    r10 = v15514;

    // 0x140c08c51: or r10, qword ptr [rbp - 0xe0]
    r10 = v14744;

    // 0x140c08c58: or r10, rdx
    r10 = v15530;

    // 0x140c08c5b: or r10, qword ptr [rbp - 0x18]
    r10 = v15537;

    // 0x140c08c5f: mov rcx, r10
    rcx = v15544;

    // 0x140c08c6c: imul r10, rcx
    r10 = v15553;

    // 0x140c08c7d: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v11849;

    // 0x140c08c8b: mov r11, qword ptr [rbp - 0x2f8]
    r11 = v3780;

    // 0x140c08c92: imul rcx, r11
    rcx = v15578;

    // 0x140c08ca0: mov r12, qword ptr [rbp - 0x250]
    r12 = v3793;

    // 0x140c08ca7: sub r12, rdx
    r12 = v15597;

    // 0x140c08cb9: mov r10, qword ptr [rbp - 0x248]
    r10 = v2673;

    // 0x140c08cc0: mov rbx, qword ptr [rbp - 0x108]
    rbx = v13107;

    // 0x140c08cca: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v13349;

    // 0x140c08cd5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14704;

    // 0x140c08d12: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x140c08d26: xor rcx, r11
    rcx = t388;

    // 0x140c08d29: mov r11, rcx
    r11 = v15755;

    // 0x140c08d43: mov rcx, qword ptr [rbp - 0x300]
    rcx = v3806;

    // 0x140c08d4a: imul rsi, rcx
    rsi = t389;

    // 0x140c08d55: sub rcx, rax
    rcx = t390;

    // 0x140c08d62: lea r8, [rcx + r9]
    r8 = t391;

    // 0x140c08d66: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6008;

    // 0x140c08d6d: imul r8, rsi
    r8 = v15802;

    // 0x140c08d71: sub r9, r8
    r9 = t392;

    // 0x140c08d74: mov r10, r9
    r10 = v15810;

    // 0x140c08d77: sub r10, rax
    r10 = t393;

    // 0x140c08d7a: mov rbx, r11
    rbx = v15762;

    // 0x140c08d7d: add rbx, r10
    rbx = t394;

    // 0x140c08d80: imul rbx, qword ptr [rbp - 0x1f8]
    rbx = v15830;

    // 0x140c08d95: add r8, rax
    r8 = t395;

    // 0x140c08d98: mov rax, qword ptr [rbp - 0x208]
    rax = v3135;

    // 0x140c08d9f: sub rax, r8
    rax = t396;

    // 0x140c08da2: add rax, r11
    rax = t397;

    // 0x140c08da5: sub rax, rbx
    rax = t398;

    // 0x140c08da8: mov r11, rbx
    r11 = v15838;

    // 0x140c08dbc: add rdx, rax
    rdx = t399;

    // 0x140c08dbf: add r9, rcx
    r9 = t400;

    // 0x140c08dc2: mov rax, qword ptr [rbp - 0x100]
    rax = v11467;

    // 0x140c08dc9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v11944;

    // 0x140c08de0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11913;

    // 0x140c08de8: add rbx, rax
    rbx = v15916;

    // 0x140c08df5: imul r15, rsi
    r15 = v15952;

    // 0x140c08e06: imul rax, qword ptr [rbp - 0xd8]
    rax = v15960;

    // 0x140c08e31: mov rax, qword ptr [rbp - 0x18]
    rax = v12360;

    // 0x140c08e3d: sub r9, r11
    r9 = t401;

    // 0x140c08e40: sub r9, rdx
    r9 = v16047;

    // 0x140c08e43: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12399;

    // 0x140c08e5c: sub r15, rdi
    r15 = v15983;

    // 0x140c08e77: sub r15, rdx
    r15 = v16083;

    // 0x140c08e93: or rdx, rax
    rdx = v16030;

    // 0x140c08e9a: add rdx, qword ptr [rbp - 0xa0]
    rdx = v15584;

    // 0x140c08eab: mov rdi, qword ptr [rbp - 0x250]
    rdi = v3793;

    // 0x140c08eb2: imul rax, rdi
    rax = t402;

    // 0x140c08ec0: imul rcx, rdi
    rcx = t403;

    // 0x140c08ec4: sub rax, rdx
    rax = v16172;

    // 0x140c08ec7: mov r14, qword ptr [rbp - 0x30]
    r14 = v12642;

    // 0x140c08ecf: sub rcx, rdx
    rcx = v16178;

    // 0x140c08ed2: sub rcx, rax
    rcx = v16196;

    // 0x140c08ed5: add rax, rdx
    rax = v16160;

    // 0x140c08ed8: mov r13, qword ptr [rbp - 0x38]
    r13 = v12972;

    // 0x140c08ee0: add rax, rcx
    rax = v16222;

    // 0x140c08ee3: mov r12, qword ptr [rbp - 0x248]
    r12 = v2673;

    // 0x140c08ef2: mov rax, qword ptr [rbp - 0x160]
    rax = v10822;

    // 0x140c08ef9: shr eax, 0x11
    rax = t404;

    // 0x140c08efc: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11149;

    // 0x140c08f03: lea eax, [rax + rcx*2]
    rax = t405;

    // 0x140c08f06: add eax, 0x4db2
    rax = t406;

    // 0x140c08f0b: and eax, 0x3ff
    rax = t407;

    // 0x140c08f10: shl eax, 8
    rax = t408;

    // 0x140c08f13: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11252;

    // 0x140c08f1a: shl ecx, 0x12
    rcx = t409;

    // 0x140c08f1d: or ecx, eax
    rcx = t410;

    // 0x140c08f1f: movzx eax, byte ptr [rbp - 0xb0]
    rax = t411;

    // 0x140c08f26: or rax, rcx
    rax = t412;

    // 0x140c08f33: imul rcx, rax
    rcx = t413;

    // 0x140c08f37: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v15838;

    // 0x140c08f3e: sub r10, rdx
    r10 = t414;

    // 0x140c08f41: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16032;

    // 0x140c08f45: sub r10, rdi
    r10 = v16323;

    // 0x140c08f48: sub r10, r9
    r10 = v16333;

    // 0x140c08f4b: add rcx, r10
    rcx = t415;

    // 0x140c08f4e: mov rax, qword ptr [rbp - 0xa8]
    rax = v15777;

    // 0x140c08f55: add rax, r10
    rax = t416;

    // 0x140c08f58: add r8, rdx
    r8 = t417;

    // 0x140c08f5b: add r8, rdi
    r8 = v16367;

    // 0x140c08f5e: add r8, r9
    r8 = v16375;

    // 0x140c08f65: sub rax, rcx
    rax = v16359;

    // 0x140c08f68: mov rdi, rax
    rdi = v16395;

    // 0x140c08f6b: add r8, rcx
    r8 = v16383;

    // 0x140c08f78: add rax, r8
    rax = t418;

    // 0x140c08f7f: add rax, rdi
    rax = v16415;

    // 0x140c08f8a: add rsi, rbx
    rsi = v15944;

    // 0x140c08f9e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v12990;

    // 0x140c08fa8: sub rcx, rax
    rcx = v16470;

    // 0x140c08fab: mov rdi, rcx
    rdi = v16478;

    // 0x140c08fc2: add rsi, rax
    rsi = v16498;

    // 0x140c08fd6: add rax, rcx
    rax = v16516;

    // 0x140c08feb: imul rax, qword ptr [rbp - 0xb8]
    rax = v16547;

    // 0x140c08ff3: sub r15, r11
    r15 = v16116;

    // 0x140c09007: sub r15, rcx
    r15 = v16553;

    // 0x140c09026: add rax, qword ptr [rbp - 0x50]
    rax = v16605;

    // 0x140c0902a: add rax, qword ptr [rbp - 0x98]
    rax = v16613;

    // 0x140c09031: add rax, r11
    rax = v16621;

    // 0x140c09034: add rax, rcx
    rax = v16629;

    // 0x140c09037: add rax, rdx
    rax = v16637;

    // 0x140c09055: pop rbp
    rbp = v2057;

    // 0x1403fce9c: mov rsp, r12
    rsp = v16234;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15640;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15653;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14876;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14868;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15222;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15276;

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
    r10 = v15504;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15580;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16226;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16427;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v16697;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v16753;

    // 0x140023674: imul r9, r8
    r9 = t419;

    // 0x140023678: mov r10, r9
    r10 = v16813;

    // 0x14002367b: shr r10, 0x20
    r10 = t420;

    // 0x14002367f: mov rcx, r9
    rcx = v16813;

    // 0x140023682: shr rcx, 0x3c
    rcx = t421;

    // 0x140023686: shr r10, cl
    r10 = t422;

    // 0x140023689: xor r10, r9
    r10 = t423;

    // 0x14002368c: imul r10, r8
    r10 = t424;

    // 0x140023690: xor r10, rdx
    r10 = t425;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t426;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t427;

    // 0x1400236b7: xor rcx, rdx
    rcx = t428;

    // 0x1400236ba: xor rcx, rax
    rcx = t429;

    // 0x1400236c7: imul rax, r10
    rax = t430;

    // 0x1400236d2: sub rdx, rax
    rdx = t431;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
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
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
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
    *(uint8_t*)0x7fff001fee97 = t446;
    *(uint8_t*)0x7fff001fee96 = t447;
    *(uint8_t*)0x7fff001fee95 = t448;
    *(uint8_t*)0x7fff001fee94 = t449;
    *(uint8_t*)0x7fff001fee93 = t450;
    *(uint8_t*)0x7fff001fee92 = t451;
    *(uint8_t*)0x7fff001fee91 = t452;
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
    *(uint8_t*)0x7fff001feecf = t453;
    *(uint8_t*)0x7fff001feece = t454;
    *(uint8_t*)0x7fff001feecd = t455;
    *(uint8_t*)0x7fff001feecc = t456;
    *(uint8_t*)0x7fff001feecb = t457;
    *(uint8_t*)0x7fff001feeca = t458;
    *(uint8_t*)0x7fff001feec9 = t459;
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
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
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
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t474;
    *(uint8_t*)0x7fff001fef3e = t475;
    *(uint8_t*)0x7fff001fef3d = t476;
    *(uint8_t*)0x7fff001fef3c = t477;
    *(uint8_t*)0x7fff001fef3b = t478;
    *(uint8_t*)0x7fff001fef3a = t479;
    *(uint8_t*)0x7fff001fef39 = t480;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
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
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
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
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t502;
    *(uint8_t*)0x7fff001fef9e = t503;
    *(uint8_t*)0x7fff001fef9d = t504;
    *(uint8_t*)0x7fff001fef9c = t505;
    *(uint8_t*)0x7fff001fef9b = t506;
    *(uint8_t*)0x7fff001fef9a = t507;
    *(uint8_t*)0x7fff001fef99 = t508;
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
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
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

    // 0x1404355e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414633de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414633ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c06810: push rbp
    *(uint8_t*)0x7fff001fee37 = t488;
    *(uint8_t*)0x7fff001fee36 = t489;
    *(uint8_t*)0x7fff001fee35 = t490;
    *(uint8_t*)0x7fff001fee34 = t491;
    *(uint8_t*)0x7fff001fee33 = t492;
    *(uint8_t*)0x7fff001fee32 = t493;
    *(uint8_t*)0x7fff001fee31 = t494;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c0682d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xace48e87777574f3;

    // 0x140c06830: setb byte ptr [rbp - 0xd]
    *(uint8_t*)0x7fff001fee23 = 0x1;

    // 0x140c06841: cmp r8, rax
    *(bytes<0>*)<sym> = 0xace48e87777574f4;

    // 0x140c06878: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2866;

    // 0x140c068a0: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2908;

    // 0x140c068ab: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2925;

    // 0x140c068d3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2967;

    // 0x140c068f8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3009;

    // 0x140c0691d: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3051;

    // 0x140c06931: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xbb16c5bfa16eddbf;

    // 0x140c06938: mov qword ptr [rbp - 0x2e0], r14
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v3083;

    // 0x140c0694c: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xbb16c5bfa16eddc0;

    // 0x140c06953: mov qword ptr [rbp - 0x168], r15
    *(uint64_t*)0x7fff001fecc8 = v3113;

    // 0x140c0697c: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3139;

    // 0x140c06999: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v3180;

    // 0x140c069c2: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3221;

    // 0x140c069f8: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t516;
    *(uint8_t*)0x7fff001fec86 = t517;
    *(uint8_t*)0x7fff001fec85 = t518;
    *(uint8_t*)0x7fff001fec84 = t519;
    *(uint8_t*)0x7fff001fec83 = t520;
    *(uint8_t*)0x7fff001fec82 = t521;
    *(uint8_t*)0x7fff001fec81 = t522;
    *(uint64_t*)0x7fff001fec80 = v3284;

    // 0x140c06a0c: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x140c06a2f: mov qword ptr [rbp - 0x208], rbx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xf0;
    *(uint64_t*)0x7fff001fec28 = v3135;

    // 0x140c06a49: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v3403;

    // 0x140c06a63: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v3446;

    // 0x140c06a6e: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v3465;

    // 0x140c06a8f: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v3217;

    // 0x140c06a9a: cmp rdx, rsi
    *(bytes<0>*)<sym> = v3493;

    // 0x140c06a9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3484;

    // 0x140c06ab9: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3572;

    // 0x140c06ac3: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2825;

    // 0x140c06ad6: mov dword ptr [rbp - 0x1b8], edx
    *(uint32_t*)0x7fff001fec78 = 0x178be1e5;

    // 0x140c06ae3: cmp rdx, rsi
    *(bytes<0>*)<sym> = v3626;

    // 0x140c06afe: mov qword ptr [rbp - 0x258], r11
    *(uint8_t*)0x7fff001febdf = 0xe3;
    *(uint8_t*)0x7fff001febde = 0xaa;
    *(uint8_t*)0x7fff001febdd = 0x31;
    *(uint8_t*)0x7fff001febdc = 0xc4;
    *(uint8_t*)0x7fff001febdb = 0xaf;
    *(uint8_t*)0x7fff001febda = 0x64;
    *(uint8_t*)0x7fff001febd9 = 0xa7;
    *(uint64_t*)0x7fff001febd8 = v3676;

    // 0x140c06b0a: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t523;
    *(uint8_t*)0x7fff001fec3e = t524;
    *(uint8_t*)0x7fff001fec3d = t525;
    *(uint8_t*)0x7fff001fec3c = t526;
    *(uint8_t*)0x7fff001fec3b = t527;
    *(uint8_t*)0x7fff001fec3a = t528;
    *(uint8_t*)0x7fff001fec39 = t529;
    *(uint64_t*)0x7fff001fec38 = v3689;

    // 0x140c06b16: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t530;
    *(uint8_t*)0x7fff001febf6 = t531;
    *(uint8_t*)0x7fff001febf5 = t532;
    *(uint8_t*)0x7fff001febf4 = t533;
    *(uint8_t*)0x7fff001febf3 = t534;
    *(uint8_t*)0x7fff001febf2 = t535;
    *(uint8_t*)0x7fff001febf1 = t536;
    *(uint64_t*)0x7fff001febf0 = v3702;

    // 0x140c06b22: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x60;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x4;
    *(uint64_t*)0x7fff001feb60 = v3715;

    // 0x140c06b31: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t537;
    *(uint8_t*)0x7fff001fec36 = t538;
    *(uint8_t*)0x7fff001fec35 = t539;
    *(uint8_t*)0x7fff001fec34 = t540;
    *(uint8_t*)0x7fff001fec33 = t541;
    *(uint8_t*)0x7fff001fec32 = t542;
    *(uint8_t*)0x7fff001fec31 = t543;
    *(uint64_t*)0x7fff001fec30 = v3728;

    // 0x140c06b40: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x40;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x3d;
    *(uint64_t*)0x7fff001febf8 = v3741;

    // 0x140c06b4f: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t544;
    *(uint8_t*)0x7fff001feb5e = t545;
    *(uint8_t*)0x7fff001feb5d = t546;
    *(uint8_t*)0x7fff001feb5c = t547;
    *(uint8_t*)0x7fff001feb5b = t548;
    *(uint8_t*)0x7fff001feb5a = t549;
    *(uint8_t*)0x7fff001feb59 = t550;
    *(uint64_t*)0x7fff001feb58 = v3754;

    // 0x140c06b5e: mov qword ptr [rbp - 0x2f0], r11
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v3767;

    // 0x140c06b6d: mov qword ptr [rbp - 0x2f8], r11
    *(uint8_t*)0x7fff001feb3f = t551;
    *(uint8_t*)0x7fff001feb3e = t552;
    *(uint8_t*)0x7fff001feb3d = t553;
    *(uint8_t*)0x7fff001feb3c = t554;
    *(uint8_t*)0x7fff001feb3b = t555;
    *(uint8_t*)0x7fff001feb3a = t556;
    *(uint8_t*)0x7fff001feb39 = t557;
    *(uint64_t*)0x7fff001feb38 = v3780;

    // 0x140c06b7c: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = t558;
    *(uint8_t*)0x7fff001febe6 = t559;
    *(uint8_t*)0x7fff001febe5 = t560;
    *(uint8_t*)0x7fff001febe4 = t561;
    *(uint8_t*)0x7fff001febe3 = t562;
    *(uint8_t*)0x7fff001febe2 = t563;
    *(uint8_t*)0x7fff001febe1 = t564;
    *(uint64_t*)0x7fff001febe0 = v3793;

    // 0x140c06b8b: mov qword ptr [rbp - 0x300], r11
    *(uint8_t*)0x7fff001feb37 = t565;
    *(uint8_t*)0x7fff001feb36 = t566;
    *(uint8_t*)0x7fff001feb35 = t567;
    *(uint8_t*)0x7fff001feb34 = t568;
    *(uint8_t*)0x7fff001feb33 = t569;
    *(uint8_t*)0x7fff001feb32 = t570;
    *(uint8_t*)0x7fff001feb31 = t571;
    *(uint64_t*)0x7fff001feb30 = v3806;

    // 0x140c06b9d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3821;

    // 0x140c06bbc: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v3844;

    // 0x140c06bc7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3862;

    // 0x140c06bda: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v3895;

    // 0x140c06bec: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3842;

    // 0x140c06bfe: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3875;

    // 0x140c06c19: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x7f;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x1f;
    *(uint8_t*)0x7fff001febe9 = 0xee;
    *(uint64_t*)0x7fff001febe8 = v2673;

    // 0x140c06c3f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4028;

    // 0x140c06c4b: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140c06c64: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140c06c6d: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06c75: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06c9b: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v4163;

    // 0x140c06ca2: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06caa: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x2d83d;

    // 0x140c06cb7: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v4221;

    // 0x140c06cdd: cmp rax, r12
    *(bytes<0>*)<sym> = v4245;

    // 0x140c06ce3: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3643;

    // 0x140c06d37: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4347;

    // 0x140c06d48: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4403;

    // 0x140c06d57: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v4425;

    // 0x140c06d61: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4357;

    // 0x140c06d69: mov dword ptr [rbp - 0x230], r8d
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x140c06d75: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x140c06d8d: mov qword ptr [rbp - 0x1e8], r9
    *(uint64_t*)0x7fff001fec48 = v4507;

    // 0x140c06d9a: mov dword ptr [rbp - 0x224], r8d
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x140c06da6: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x140c06dcd: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06dd3: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06dee: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v4663;

    // 0x140c06df7: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06dfe: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x1ae96;

    // 0x140c06e0d: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4724;

    // 0x140c06e25: cmp rcx, r12
    *(bytes<0>*)<sym> = v4746;

    // 0x140c06e64: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v4835;

    // 0x140c06e71: mov dword ptr [rbp - 0x218], ebx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140c06ea1: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v4800;

    // 0x140c06eae: mov dword ptr [rbp - 0x210], esi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140c06eba: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x140c06ec7: mov dword ptr [rbp - 0x21c], r8d
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x140c06edc: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06ee3: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06efb: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1;
    *(uint8_t*)0x7fff001feb91 = 0x7f;
    *(uint64_t*)0x7fff001feb90 = v5067;

    // 0x140c06f05: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c06f0c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x17f86;

    // 0x140c06f1e: mov qword ptr [rbp - 0x298], r14
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v5128;

    // 0x140c06f36: cmp rdx, qword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = v5150;

    // 0x140c06f7e: mov ecx, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x140c06f94: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v5245;

    // 0x140c06f9b: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t573;

    // 0x140c06fa8: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5241;

    // 0x140c06fb8: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5299;

    // 0x140c06fbf: mov edx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x140c06fc2: shr edx, 0x12
    *(bytes<0>*)<sym> = t575;

    // 0x140c06fc8: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = t576;
    *(uint8_t*)0x7fff001febce = t577;
    *(uint8_t*)0x7fff001febcd = t578;
    *(uint8_t*)0x7fff001febcc = t579;
    *(uint8_t*)0x7fff001febcb = t580;
    *(uint8_t*)0x7fff001febca = t581;
    *(uint8_t*)0x7fff001febc9 = t582;
    *(uint64_t*)0x7fff001febc8 = v5323;

    // 0x140c06fd5: mov dword ptr [rbp - 0x220], edx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x140c06fdb: mov r10d, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x140c06fde: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t583;
    *(uint8_t*)0x7fff001fed26 = t584;
    *(uint8_t*)0x7fff001fed25 = t585;
    *(uint8_t*)0x7fff001fed24 = t586;
    *(uint8_t*)0x7fff001fed23 = t587;
    *(uint8_t*)0x7fff001fed22 = t588;
    *(uint8_t*)0x7fff001fed21 = t589;
    *(uint64_t*)0x7fff001fed20 = v5266;

    // 0x140c06fe5: shr r10d, 0x11
    *(bytes<0>*)<sym> = t590;

    // 0x140c06fe9: mov dword ptr [rbp - 0x228], r10d
    *(uint8_t*)0x7fff001fec0b = t591;
    *(uint8_t*)0x7fff001fec0a = t592;
    *(uint8_t*)0x7fff001fec09 = t593;
    *(uint8_t*)0x7fff001fec08 = t594;
    *(uint32_t*)0x7fff001fec08 = v5373;

    // 0x140c06fff: mov qword ptr [rbp - 0x290], rdi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v5405;

    // 0x140c07006: mov edx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x140c0700e: and edx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x140c07010: and ecx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x140c07014: and edi, esi
    *(bytes<0>*)<sym> = t596;

    // 0x140c0701f: and r8d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x140c07022: add r8d, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x140c07025: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t599;

    // 0x140c07029: and r11d, esi
    *(bytes<0>*)<sym> = t600;

    // 0x140c0702c: neg r8d
    *(bytes<0>*)<sym> = t601;

    // 0x140c0702f: cmp ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x140c07038: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0703a: lea ecx, [rax + r8 + 0x679b]
    *(bytes<0>*)<sym> = t603;

    // 0x140c07046: mov eax, edx
    *(bytes<0>*)<sym> = t604;

    // 0x140c0704b: and eax, 0x1027
    *(bytes<0>*)<sym> = t605;

    // 0x140c07053: and edx, esi
    *(bytes<0>*)<sym> = t606;

    // 0x140c07055: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = t607;
    *(uint8_t*)0x7fff001febae = t608;
    *(uint8_t*)0x7fff001febad = t609;
    *(uint8_t*)0x7fff001febac = t610;
    *(uint8_t*)0x7fff001febab = t611;
    *(uint8_t*)0x7fff001febaa = t612;
    *(uint8_t*)0x7fff001feba9 = t613;
    *(uint64_t*)0x7fff001feba8 = v5545;

    // 0x140c0705e: cmp edx, r11d
    *(bytes<0>*)<sym> = t614;

    // 0x140c07064: cmp r11d, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x140c07067: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t616;

    // 0x140c0706e: sub edi, eax
    *(bytes<0>*)<sym> = t617;

    // 0x140c070ce: shl r11d, 0x12
    *(bytes<0>*)<sym> = t618;

    // 0x140c070d2: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001febb7 = t619;
    *(uint8_t*)0x7fff001febb6 = t620;
    *(uint8_t*)0x7fff001febb5 = t621;
    *(uint8_t*)0x7fff001febb4 = t622;
    *(uint8_t*)0x7fff001febb3 = t623;
    *(uint8_t*)0x7fff001febb2 = t624;
    *(uint8_t*)0x7fff001febb1 = t625;
    *(uint64_t*)0x7fff001febb0 = v5715;

    // 0x140c07115: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5787;

    // 0x140c0714e: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5699;

    // 0x140c07168: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5887;

    // 0x140c071b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c071bb: mov qword ptr [rbp - 0x2b0], r8
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v5991;

    // 0x140c071cc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6008;

    // 0x140c071e1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb88d49c2baa577b;

    // 0x140c071e4: setb byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x140c071f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb88d49c2baa577c;

    // 0x140c07250: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6061;

    // 0x140c07286: cmp rdi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c072ca: mov qword ptr [rbp - 0x278], r13
    *(uint8_t*)0x7fff001febbf = 0x9b;
    *(uint8_t*)0x7fff001febbe = 0x61;
    *(uint8_t*)0x7fff001febbd = 0xf9;
    *(uint8_t*)0x7fff001febbc = 0x82;
    *(uint8_t*)0x7fff001febbb = 0xf1;
    *(uint8_t*)0x7fff001febba = 0xa4;
    *(uint8_t*)0x7fff001febb9 = 0xb2;
    *(uint64_t*)0x7fff001febb8 = v6300;

    // 0x140c07367: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint8_t*)0x7fff001febc3 = 0x40;
    *(uint8_t*)0x7fff001febc2 = 0x2;
    *(uint8_t*)0x7fff001febc1 = 0x36;
    *(uint64_t*)0x7fff001febc0 = v6473;

    // 0x140c07375: cmp rax, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0738b: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6534;

    // 0x140c073b9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6593;

    // 0x140c073f3: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6672;

    // 0x140c0742b: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6787;

    // 0x140c07446: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6838;

    // 0x140c07468: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6903;

    // 0x140c07477: lea esi, [rbx + r15]
    *(bytes<0>*)<sym> = t626;

    // 0x140c07487: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6959;

    // 0x140c07490: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = t627;
    *(uint8_t*)0x7fff001fecda = t628;
    *(uint8_t*)0x7fff001fecd9 = t629;
    *(uint32_t*)0x7fff001fecd8 = v6933;

    // 0x140c07498: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t630;
    *(uint8_t*)0x7fff001fed2e = t631;
    *(uint8_t*)0x7fff001fed2d = t632;
    *(uint8_t*)0x7fff001fed2c = t633;
    *(uint8_t*)0x7fff001fed2b = t627;
    *(uint8_t*)0x7fff001fed2a = t628;
    *(uint8_t*)0x7fff001fed29 = t629;
    *(uint64_t*)0x7fff001fed28 = v6994;

    // 0x140c074bc: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7013;

    // 0x140c074cd: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7020;

    // 0x140c074e1: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140c07535: lea r8d, [rsi + rax]
    *(bytes<0>*)<sym> = t634;

    // 0x140c0756d: lea edi, [r8 + r10]
    *(bytes<0>*)<sym> = t635;

    // 0x140c07574: mov r15d, r8d
    *(bytes<0>*)<sym> = t635;

    // 0x140c0758a: mov eax, edi
    *(bytes<0>*)<sym> = t636;

    // 0x140c07590: mov r12d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x140c075a2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7463;

    // 0x140c075ba: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7494;

    // 0x140c075ca: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7526;

    // 0x140c075dd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7558;

    // 0x140c075e4: and dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140c075f3: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7590;

    // 0x140c075fa: and dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140c07606: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7622;

    // 0x140c0760a: and dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = t637;
    *(uint8_t*)0x7fff001fecda = t638;
    *(uint8_t*)0x7fff001fecd9 = t639;
    *(uint32_t*)0x7fff001fecd8 = t640;

    // 0x140c07610: and dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140c0761c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7666;

    // 0x140c07627: and ecx, eax
    *(bytes<0>*)<sym> = t640;

    // 0x140c07629: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = t641;
    *(uint8_t*)0x7fff001fec26 = t642;
    *(uint8_t*)0x7fff001fec25 = t643;
    *(uint8_t*)0x7fff001fec24 = t644;
    *(uint32_t*)0x7fff001fec24 = v7686;

    // 0x140c07632: mov byte ptr [rbp - 0xa], dl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x140c0763a: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140c0764d: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140c07665: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140c0766c: mov byte ptr [rbp - 0xb], r9b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x140c0769b: mov byte ptr [rbp - 9], r15b
    *(uint8_t*)0x7fff001fee27 = t645;
    *(uint8_t*)0x7fff001fee27 = t645;

    // 0x140c0769f: mov eax, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x140c076a4: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t645;
    *(uint8_t*)0x7fff001fee2e = t645;

    // 0x140c076a7: mov eax, edi
    *(bytes<0>*)<sym> = t636;

    // 0x140c076ab: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = t645;
    *(uint8_t*)0x7fff001fee2a = t645;

    // 0x140c076ae: mov eax, r12d
    *(bytes<0>*)<sym> = t647;

    // 0x140c076b3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t648;
    *(uint8_t*)0x7fff001fee2f = t648;

    // 0x140c076cd: cmp byte ptr [rbp - 0x170], dl
    *(bytes<0>*)<sym> = v7059;

    // 0x140c076d7: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07704: cmp byte ptr [rbp - 0x1c], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0772e: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07738: seta byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140c0773c: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t649;

    // 0x140c0775f: cmp r9b, byte ptr [rbp - 5]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07768: cmp byte ptr [rbp - 0x60], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07770: cmp byte ptr [rbp - 0x90], cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0777c: cmp dl, byte ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07786: cmp bl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0778f: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07799: cmp byte ptr [rbp - 0x88], sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c077a3: cmp r9b, byte ptr [rbp - 0x260]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c077ae: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c077b7: cmp bl, r14b
    *(bytes<0>*)<sym> = t645;

    // 0x140c077be: cmp dil, sil
    *(bytes<0>*)<sym> = t650;

    // 0x140c077c8: cmp cl, 7
    *(bytes<0>*)<sym> = t651;

    // 0x140c077cf: cmp r12b, cl
    *(bytes<0>*)<sym> = t652;

    // 0x140c077d5: cmp dil, r12b
    *(bytes<0>*)<sym> = t653;

    // 0x140c077db: mov eax, r15d
    *(bytes<0>*)<sym> = t654;

    // 0x140c077e0: mov edx, r15d
    *(bytes<0>*)<sym> = t654;

    // 0x140c077ec: lea edi, [r15 + 4]
    *(bytes<0>*)<sym> = t655;

    // 0x140c077f6: mov r9d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x140c077ff: mov r10d, eax
    *(bytes<0>*)<sym> = t657;

    // 0x140c07809: test r15b, 7
    *(bytes<0>*)<sym> = t658;

    // 0x140c07817: cmp dil, 3
    *(bytes<0>*)<sym> = t659;

    // 0x140c07824: test dl, 7
    *(bytes<0>*)<sym> = t660;

    // 0x140c0782c: cmp r9b, dil
    *(bytes<0>*)<sym> = t661;

    // 0x140c07841: and esi, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x140c07844: add esi, esi
    *(bytes<0>*)<sym> = t663;

    // 0x140c0784c: add edi, r8d
    *(bytes<0>*)<sym> = t664;

    // 0x140c07851: sub edi, esi
    *(bytes<0>*)<sym> = t665;

    // 0x140c07853: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = t666;
    *(uint8_t*)0x7fff001fee16 = t667;
    *(uint8_t*)0x7fff001fee15 = t668;
    *(uint8_t*)0x7fff001fee14 = t669;
    *(uint32_t*)0x7fff001fee14 = v8554;

    // 0x140c07876: and ebx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140c07878: mov dword ptr [rbp - 0xec], ebx
    *(uint8_t*)0x7fff001fed47 = t671;
    *(uint8_t*)0x7fff001fed46 = t672;
    *(uint8_t*)0x7fff001fed45 = t673;
    *(uint8_t*)0x7fff001fed44 = t674;
    *(uint32_t*)0x7fff001fed44 = v8621;

    // 0x140c0788a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8640;

    // 0x140c07898: cmp dword ptr [rbp - 0xf0], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c078d3: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v8735;

    // 0x140c078e3: cmp dword ptr [rbp - 0x218], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c078f6: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0790c: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07913: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140c0792b: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0793c: cmp dword ptr [rbp - 0x224], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07945: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140c07952: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0795c: mov dword ptr [rbp - 0xf8], r15d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140c07971: mov dword ptr [rbp - 0xf0], r12d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140c0797a: mov dword ptr [rbp - 0xc0], edi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c0799c: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c079a2: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140c079aa: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c079b0: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140c079cc: mov dword ptr [rbp - 0x88], r11d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140c079e4: mov dword ptr [rbp - 0x90], edi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140c07a01: cmp dword ptr [rbp - 0x22c], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07a17: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07a1d: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140c07a39: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8773;

    // 0x140c07a7d: cmp dword ptr [rbp - 0x18], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07a84: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140c07a98: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140c07b3d: mov r15d, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t640;

    // 0x140c07b44: cmp r15d, r8d
    *(bytes<0>*)<sym> = v9673;

    // 0x140c07b7a: sub edx, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x140c07b97: shr ecx, 0x11
    *(bytes<0>*)<sym> = t676;

    // 0x140c07b9a: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c07ba1: sub edx, eax
    *(bytes<0>*)<sym> = t677;

    // 0x140c07ba3: lea esi, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t678;

    // 0x140c07bad: and ecx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x140c07bb7: and ebx, edi
    *(bytes<0>*)<sym> = t680;

    // 0x140c07bbf: cmp edi, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x140c07bcd: cmp edi, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x140c07bd5: sub edi, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x140c07bd7: shl edi, 0x12
    *(bytes<0>*)<sym> = t684;

    // 0x140c07bda: or edi, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x140c07be3: add edi, r11d
    *(bytes<0>*)<sym> = t686;

    // 0x140c07be9: shr edi, cl
    *(bytes<0>*)<sym> = t687;

    // 0x140c07bf2: lea ecx, [rdi + r8]
    *(bytes<0>*)<sym> = t688;

    // 0x140c07bf6: and r8d, edi
    *(bytes<0>*)<sym> = t689;

    // 0x140c07bfc: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t690;
    *(uint8_t*)0x7fff001fedde = t691;
    *(uint8_t*)0x7fff001feddd = t692;
    *(uint8_t*)0x7fff001feddc = t693;
    *(uint8_t*)0x7fff001feddb = t694;
    *(uint8_t*)0x7fff001fedda = t695;
    *(uint8_t*)0x7fff001fedd9 = t696;
    *(uint64_t*)0x7fff001fedd8 = v9990;

    // 0x140c07c00: add r8d, r8d
    *(bytes<0>*)<sym> = t697;

    // 0x140c07c05: sub ecx, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x140c07c0b: shr r8d, 0x11
    *(bytes<0>*)<sym> = t699;

    // 0x140c07c0f: and r8d, esi
    *(bytes<0>*)<sym> = t700;

    // 0x140c07c1a: and r9d, esi
    *(bytes<0>*)<sym> = t701;

    // 0x140c07c1d: and edi, esi
    *(bytes<0>*)<sym> = t702;

    // 0x140c07c25: and r13d, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x140c07c2b: and r10d, esi
    *(bytes<0>*)<sym> = t704;

    // 0x140c07c2e: add r13d, r13d
    *(bytes<0>*)<sym> = t705;

    // 0x140c07c31: add ebx, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x140c07c39: and ebx, esi
    *(bytes<0>*)<sym> = t707;

    // 0x140c07c41: neg r13d
    *(bytes<0>*)<sym> = t708;

    // 0x140c07c47: shr esi, 0x12
    *(bytes<0>*)<sym> = t709;

    // 0x140c07c4a: cmp edi, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x140c07c52: cmp edi, r9d
    *(bytes<0>*)<sym> = t711;

    // 0x140c07c55: lea ecx, [rcx + r13 + 0x2773c]
    *(bytes<0>*)<sym> = t712;

    // 0x140c07c60: sub esi, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x140c07c63: shr r10d, 0x11
    *(bytes<0>*)<sym> = t714;

    // 0x140c07c67: lea edi, [r10 + rsi*2]
    *(bytes<0>*)<sym> = t715;

    // 0x140c07c6b: and edi, eax
    *(bytes<0>*)<sym> = t716;

    // 0x140c07c6d: and ecx, r15d
    *(bytes<0>*)<sym> = t717;

    // 0x140c07c70: cmp ebx, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x140c07c76: cmp ebx, r12d
    *(bytes<0>*)<sym> = t719;

    // 0x140c07c7d: sub esi, edi
    *(bytes<0>*)<sym> = t720;

    // 0x140c07c7f: shl esi, 0x12
    *(bytes<0>*)<sym> = t721;

    // 0x140c07c82: or esi, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x140c07c84: add esi, r11d
    *(bytes<0>*)<sym> = t723;

    // 0x140c07c8e: and eax, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x140c07c90: shr esi, 0x10
    *(bytes<0>*)<sym> = t725;

    // 0x140c07c93: imul edx, esi, 0x11850000
    *(bytes<0>*)<sym> = t726;

    // 0x140c07c99: imul ecx, eax, 0xe09a1185
    *(bytes<0>*)<sym> = t727;

    // 0x140c07c9f: add ecx, edx
    *(bytes<0>*)<sym> = t728;

    // 0x140c07ca7: lea r9d, [rcx + r8]
    *(bytes<0>*)<sym> = t729;

    // 0x140c07cae: and esi, r15d
    *(bytes<0>*)<sym> = t730;

    // 0x140c07cb3: shr edi, 0xc
    *(bytes<0>*)<sym> = t731;

    // 0x140c07cb6: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t732;

    // 0x140c07cb9: shr ecx, 0x12
    *(bytes<0>*)<sym> = t733;

    // 0x140c07cbc: cmp esi, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x140c07cc8: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t735;

    // 0x140c07ccf: shl r10d, 6
    *(bytes<0>*)<sym> = t736;

    // 0x140c07cd3: or edi, r10d
    *(bytes<0>*)<sym> = t737;

    // 0x140c07cd6: and edi, r9d
    *(bytes<0>*)<sym> = t738;

    // 0x140c07cd9: and ebx, 0x3fff
    *(bytes<0>*)<sym> = t739;

    // 0x140c07ce2: shr r9d, 0x11
    *(bytes<0>*)<sym> = t740;

    // 0x140c07ce6: lea r11d, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t741;

    // 0x140c07cea: add r11d, 0x551a
    *(bytes<0>*)<sym> = t742;

    // 0x140c07cf4: shr ebx, 0xb
    *(bytes<0>*)<sym> = t743;

    // 0x140c07cf7: and ebx, r11d
    *(bytes<0>*)<sym> = t744;

    // 0x140c07cfa: add eax, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x140c07cfd: add eax, r10d
    *(bytes<0>*)<sym> = t746;

    // 0x140c07d00: add edi, edi
    *(bytes<0>*)<sym> = t747;

    // 0x140c07d05: sub eax, edi
    *(bytes<0>*)<sym> = t748;

    // 0x140c07d07: shr r9d, 0xc
    *(bytes<0>*)<sym> = t749;

    // 0x140c07d11: and r8d, r10d
    *(bytes<0>*)<sym> = t750;

    // 0x140c07d16: and edi, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x140c07d1f: cmp r8d, edi
    *(bytes<0>*)<sym> = t752;

    // 0x140c07d3b: mov qword ptr [r14 + r11], r10
    *(uint8_t*)0x7fff001fedb7 = t753;
    *(uint8_t*)0x7fff001fedb6 = t754;
    *(uint8_t*)0x7fff001fedb5 = t755;
    *(uint8_t*)0x7fff001fedb4 = t756;
    *(uint8_t*)0x7fff001fedb3 = t757;
    *(uint8_t*)0x7fff001fedb2 = t758;
    *(uint8_t*)0x7fff001fedb1 = t759;
    *(uint64_t*)0x7fff001fedb0 = v10541;

    // 0x140c07d3f: cmp r8d, esi
    *(bytes<0>*)<sym> = t760;

    // 0x140c07d46: sub r9d, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x140c07d4b: shl esi, 7
    *(bytes<0>*)<sym> = t762;

    // 0x140c07d4e: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t763;

    // 0x140c07d52: add r9d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x140c07d55: and r9d, esi
    *(bytes<0>*)<sym> = t765;

    // 0x140c07d58: add r9d, r9d
    *(bytes<0>*)<sym> = t766;

    // 0x140c07d5b: sub ecx, r9d
    *(bytes<0>*)<sym> = t767;

    // 0x140c07d60: add esi, edx
    *(bytes<0>*)<sym> = t768;

    // 0x140c07d62: shr esi, 9
    *(bytes<0>*)<sym> = t769;

    // 0x140c07d65: and esi, 0x1f
    *(bytes<0>*)<sym> = t770;

    // 0x140c07d6a: and edx, eax
    *(bytes<0>*)<sym> = t771;

    // 0x140c07d6c: add esi, eax
    *(bytes<0>*)<sym> = t772;

    // 0x140c07d6e: add edx, edx
    *(bytes<0>*)<sym> = t773;

    // 0x140c07d72: sub esi, edx
    *(bytes<0>*)<sym> = t774;

    // 0x140c07d74: and eax, r13d
    *(bytes<0>*)<sym> = t775;

    // 0x140c07d77: cmp eax, edi
    *(bytes<0>*)<sym> = t776;

    // 0x140c07d7e: and esi, r13d
    *(bytes<0>*)<sym> = t777;

    // 0x140c07d81: cmp eax, esi
    *(bytes<0>*)<sym> = t778;

    // 0x140c07d87: shl ecx, 0x12
    *(bytes<0>*)<sym> = t779;

    // 0x140c07d8a: or ecx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x140c07d91: and edx, ecx
    *(bytes<0>*)<sym> = t781;

    // 0x140c07d93: shr ecx, 0x10
    *(bytes<0>*)<sym> = t782;

    // 0x140c07d96: imul eax, ecx, 0xbf390000
    *(bytes<0>*)<sym> = t783;

    // 0x140c07d9c: imul ecx, edx, 0x4809bf39
    *(bytes<0>*)<sym> = t784;

    // 0x140c07da2: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t785;

    // 0x140c07da6: add eax, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x140c07da8: add eax, 0x3afe3
    *(bytes<0>*)<sym> = t787;

    // 0x140c07daf: and edx, r13d
    *(bytes<0>*)<sym> = t788;

    // 0x140c07db7: shr ecx, 9
    *(bytes<0>*)<sym> = t789;

    // 0x140c07dc1: lea esi, [rcx + 1]
    *(bytes<0>*)<sym> = t790;

    // 0x140c07dcc: and edx, r13d
    *(bytes<0>*)<sym> = t791;

    // 0x140c07dde: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t792;
    *(uint8_t*)0x7fff001fecd6 = t793;
    *(uint8_t*)0x7fff001fecd5 = t794;
    *(uint8_t*)0x7fff001fecd4 = t795;
    *(uint8_t*)0x7fff001fecd3 = t796;
    *(uint8_t*)0x7fff001fecd2 = t797;
    *(uint8_t*)0x7fff001fecd1 = t798;
    *(uint64_t*)0x7fff001fecd0 = v10822;

    // 0x140c07de5: shr r9d, 0xc
    *(bytes<0>*)<sym> = t799;

    // 0x140c07df0: cmp bl, dil
    *(bytes<0>*)<sym> = t800;

    // 0x140c07df7: mov edi, r9d
    *(bytes<0>*)<sym> = t801;

    // 0x140c07e02: cmp bl, sil
    *(bytes<0>*)<sym> = t802;

    // 0x140c07e09: mov ebx, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x140c07e13: mov r15d, r9d
    *(bytes<0>*)<sym> = t804;

    // 0x140c07e1b: shr esi, 0xf
    *(bytes<0>*)<sym> = t805;

    // 0x140c07e1e: cmp dil, r8b
    *(bytes<0>*)<sym> = t806;

    // 0x140c07e3a: cmp dil, bl
    *(bytes<0>*)<sym> = t807;

    // 0x140c07e61: mov dword ptr [rbp - 0xb0], r15d
    *(uint8_t*)0x7fff001fed83 = t808;
    *(uint8_t*)0x7fff001fed82 = t809;
    *(uint8_t*)0x7fff001fed81 = t810;
    *(uint32_t*)0x7fff001fed80 = t811;

    // 0x140c07e98: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11118;

    // 0x140c07e9f: shr r11d, 0x12
    *(bytes<0>*)<sym> = t812;

    // 0x140c07ea3: cmp r14d, edx
    *(bytes<0>*)<sym> = t813;

    // 0x140c07eab: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t814;
    *(uint8_t*)0x7fff001fecde = t815;
    *(uint8_t*)0x7fff001fecdd = t816;
    *(uint8_t*)0x7fff001fecdc = t817;
    *(uint8_t*)0x7fff001fecdb = t818;
    *(uint8_t*)0x7fff001fecda = t819;
    *(uint8_t*)0x7fff001fecd9 = t820;
    *(uint64_t*)0x7fff001fecd8 = v11149;

    // 0x140c07eb2: lea r8d, [r11 + 0x26d9]
    *(bytes<0>*)<sym> = t821;

    // 0x140c07ebc: shl edx, 9
    *(bytes<0>*)<sym> = t822;

    // 0x140c07ebf: add ecx, edx
    *(bytes<0>*)<sym> = t823;

    // 0x140c07ec1: inc ecx
    *(bytes<0>*)<sym> = t824;

    // 0x140c07ec5: shr edx, 8
    *(bytes<0>*)<sym> = t825;

    // 0x140c07ec8: and edx, 2
    *(bytes<0>*)<sym> = t826;

    // 0x140c07ecd: sub esi, edx
    *(bytes<0>*)<sym> = t827;

    // 0x140c07ecf: shl eax, 5
    *(bytes<0>*)<sym> = t828;

    // 0x140c07ed2: shr r8d, 9
    *(bytes<0>*)<sym> = t829;

    // 0x140c07ed6: and r8d, 0x1f
    *(bytes<0>*)<sym> = t830;

    // 0x140c07eda: or r8d, eax
    *(bytes<0>*)<sym> = t831;

    // 0x140c07edd: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t832;
    *(uint8_t*)0x7fff001fece6 = t833;
    *(uint8_t*)0x7fff001fece5 = t834;
    *(uint8_t*)0x7fff001fece4 = t835;
    *(uint8_t*)0x7fff001fece3 = t836;
    *(uint8_t*)0x7fff001fece2 = t837;
    *(uint8_t*)0x7fff001fece1 = t838;
    *(uint64_t*)0x7fff001fece0 = v11252;

    // 0x140c07ee4: and ecx, r13d
    *(bytes<0>*)<sym> = t839;

    // 0x140c07ee7: cmp ecx, 1
    *(bytes<0>*)<sym> = t840;

    // 0x140c07ef1: and esi, r13d
    *(bytes<0>*)<sym> = t841;

    // 0x140c07ef4: cmp ecx, esi
    *(bytes<0>*)<sym> = t842;

    // 0x140c07efa: shl eax, 0x12
    *(bytes<0>*)<sym> = t843;

    // 0x140c07efd: or eax, esi
    *(bytes<0>*)<sym> = t844;

    // 0x140c07eff: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = t845;
    *(uint8_t*)0x7fff001fee16 = t846;
    *(uint8_t*)0x7fff001fee15 = t847;
    *(uint8_t*)0x7fff001fee14 = t848;
    *(uint32_t*)0x7fff001fee14 = v11328;

    // 0x140c07f87: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xe4;
    *(uint8_t*)0x7fff001fed36 = 0xa6;
    *(uint8_t*)0x7fff001fed35 = 0xee;
    *(uint8_t*)0x7fff001fed34 = 0x54;
    *(uint8_t*)0x7fff001fed33 = 0xc4;
    *(uint8_t*)0x7fff001fed32 = 0x91;
    *(uint8_t*)0x7fff001fed31 = 0x52;
    *(uint64_t*)0x7fff001fed30 = v11467;

    // 0x140c07ff9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x38;
    *(uint8_t*)0x7fff001fecee = 0x15;
    *(uint8_t*)0x7fff001feced = 0x43;
    *(uint8_t*)0x7fff001fecec = 0x8c;
    *(uint8_t*)0x7fff001feceb = 0xe4;
    *(uint8_t*)0x7fff001fecea = 0x4d;
    *(uint8_t*)0x7fff001fece9 = 0xbf;
    *(uint64_t*)0x7fff001fece8 = v11598;

    // 0x140c0801a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xfd;
    *(uint8_t*)0x7fff001fecf6 = 0x79;
    *(uint8_t*)0x7fff001fecf5 = 0xcd;
    *(uint8_t*)0x7fff001fecf4 = 0xe2;
    *(uint8_t*)0x7fff001fecf3 = 0xaf;
    *(uint8_t*)0x7fff001fecf2 = 0xa4;
    *(uint8_t*)0x7fff001fecf1 = 0x22;
    *(uint64_t*)0x7fff001fecf0 = v11638;

    // 0x140c08025: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v11658;

    // 0x140c0803d: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0xef;
    *(uint8_t*)0x7fff001fec71 = 0x33;
    *(uint32_t*)0x7fff001fec70 = 0xef336d;

    // 0x140c0806c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11730;

    // 0x140c080d0: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0xba;
    *(uint8_t*)0x7fff001fec66 = 0xc3;
    *(uint8_t*)0x7fff001fec65 = 0xba;
    *(uint8_t*)0x7fff001fec64 = 0xa4;
    *(uint8_t*)0x7fff001fec63 = 0xe;
    *(uint8_t*)0x7fff001fec62 = 0x15;
    *(uint8_t*)0x7fff001fec61 = 0x7c;
    *(uint64_t*)0x7fff001fec60 = v11849;

    // 0x140c0810c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11913;

    // 0x140c0811a: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x97;
    *(uint8_t*)0x7fff001fed76 = 0xab;
    *(uint8_t*)0x7fff001fed75 = 0xa6;
    *(uint8_t*)0x7fff001fed74 = 0x54;
    *(uint8_t*)0x7fff001fed73 = 0x44;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0x2;
    *(uint64_t*)0x7fff001fed70 = v11944;

    // 0x140c081a5: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t849;
    *(uint8_t*)0x7fff001fec8e = t850;
    *(uint8_t*)0x7fff001fec8d = t851;
    *(uint8_t*)0x7fff001fec8c = t852;
    *(uint8_t*)0x7fff001fec8b = t853;
    *(uint8_t*)0x7fff001fec8a = t854;
    *(uint8_t*)0x7fff001fec89 = t855;
    *(uint64_t*)0x7fff001fec88 = v12103;

    // 0x140c081b9: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = t856;
    *(uint8_t*)0x7fff001fec86 = t857;
    *(uint8_t*)0x7fff001fec85 = t858;
    *(uint8_t*)0x7fff001fec84 = t859;
    *(uint8_t*)0x7fff001fec83 = t860;
    *(uint8_t*)0x7fff001fec82 = t861;
    *(uint8_t*)0x7fff001fec81 = t862;
    *(uint64_t*)0x7fff001fec80 = v11982;

    // 0x140c081f8: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12212;

    // 0x140c0825c: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t863;
    *(uint8_t*)0x7fff001fec46 = t864;
    *(uint8_t*)0x7fff001fec45 = t865;
    *(uint8_t*)0x7fff001fec44 = t866;
    *(uint8_t*)0x7fff001fec43 = t867;
    *(uint8_t*)0x7fff001fec42 = t868;
    *(uint8_t*)0x7fff001fec41 = t869;
    *(uint64_t*)0x7fff001fec40 = v12314;

    // 0x140c0827d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12360;

    // 0x140c0829b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12399;

    // 0x140c08378: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12642;

    // 0x140c083e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3da37a85d7cba9c1;

    // 0x140c083ee: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12767;

    // 0x140c08418: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12813;

    // 0x140c0842b: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v12834;

    // 0x140c0843c: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v12878;

    // 0x140c08443: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v12870;

    // 0x140c0844d: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v12902;

    // 0x140c08491: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0xa8;
    *(uint8_t*)0x7fff001fecce = 0x7b;
    *(uint8_t*)0x7fff001feccd = 0x58;
    *(uint8_t*)0x7fff001feccc = 0xce;
    *(uint8_t*)0x7fff001feccb = 0xdb;
    *(uint8_t*)0x7fff001fecca = 0x5f;
    *(uint8_t*)0x7fff001fecc9 = 0x94;
    *(uint64_t*)0x7fff001fecc8 = v12990;

    // 0x140c084d2: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12972;

    // 0x140c084d9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x4a;
    *(uint8_t*)0x7fff001fed2e = 0xf9;
    *(uint8_t*)0x7fff001fed2d = 0x3c;
    *(uint8_t*)0x7fff001fed2c = 0x78;
    *(uint8_t*)0x7fff001fed2b = 0xd5;
    *(uint8_t*)0x7fff001fed2a = 0xc0;
    *(uint8_t*)0x7fff001fed29 = 0x5;
    *(uint64_t*)0x7fff001fed28 = v13107;

    // 0x140c0854a: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13191;

    // 0x140c08587: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v13307;

    // 0x140c0859f: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = t870;
    *(uint8_t*)0x7fff001fec4e = t871;
    *(uint8_t*)0x7fff001fec4d = t872;
    *(uint8_t*)0x7fff001fec4c = t873;
    *(uint8_t*)0x7fff001fec4b = t874;
    *(uint8_t*)0x7fff001fec4a = t875;
    *(uint8_t*)0x7fff001fec49 = t876;
    *(uint64_t*)0x7fff001fec48 = v13349;

    // 0x140c085c0: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x33;
    *(uint8_t*)0x7fff001fec5e = 0x14;
    *(uint8_t*)0x7fff001fec5d = 0xed;
    *(uint8_t*)0x7fff001fec5c = 0x6b;
    *(uint8_t*)0x7fff001fec5b = 0x22;
    *(uint8_t*)0x7fff001fec5a = 0x3b;
    *(uint8_t*)0x7fff001fec59 = 0x84;
    *(uint64_t*)0x7fff001fec58 = v13370;

    // 0x140c085f0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t877;
    *(uint8_t*)0x7fff001fec56 = t878;
    *(uint8_t*)0x7fff001fec55 = t879;
    *(uint8_t*)0x7fff001fec54 = t880;
    *(uint8_t*)0x7fff001fec53 = t881;
    *(uint8_t*)0x7fff001fec52 = t882;
    *(uint8_t*)0x7fff001fec51 = t883;
    *(uint64_t*)0x7fff001fec50 = v13426;

    // 0x140c0860a: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t884;
    *(uint8_t*)0x7fff001fedd6 = t885;
    *(uint8_t*)0x7fff001fedd5 = t886;
    *(uint8_t*)0x7fff001fedd4 = t887;
    *(uint8_t*)0x7fff001fedd3 = t888;
    *(uint8_t*)0x7fff001fedd2 = t889;
    *(uint8_t*)0x7fff001fedd1 = t890;
    *(uint64_t*)0x7fff001fedd0 = v13457;

    // 0x140c08632: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v13516;

    // 0x140c0863c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v13535;

    // 0x140c08661: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v13593;

    // 0x140c08674: mov edx, edi
    *(bytes<0>*)<sym> = t891;

    // 0x140c08676: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t892;
    *(uint8_t*)0x7fff001fedee = t893;
    *(uint8_t*)0x7fff001feded = t894;
    *(uint8_t*)0x7fff001fedec = t895;
    *(uint8_t*)0x7fff001fedeb = t896;
    *(uint8_t*)0x7fff001fedea = t897;
    *(uint8_t*)0x7fff001fede9 = t898;
    *(uint64_t*)0x7fff001fede8 = v13630;

    // 0x140c086a5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t899;
    *(uint8_t*)0x7fff001fed26 = t900;
    *(uint8_t*)0x7fff001fed25 = t901;
    *(uint8_t*)0x7fff001fed24 = t902;
    *(uint8_t*)0x7fff001fed23 = t896;
    *(uint8_t*)0x7fff001fed22 = t897;
    *(uint8_t*)0x7fff001fed21 = t898;
    *(uint64_t*)0x7fff001fed20 = v13702;

    // 0x140c086af: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t903;
    *(uint8_t*)0x7fff001fed6e = t904;
    *(uint8_t*)0x7fff001fed6d = t905;
    *(uint8_t*)0x7fff001fed6c = t906;
    *(uint8_t*)0x7fff001fed6b = t896;
    *(uint8_t*)0x7fff001fed6a = t897;
    *(uint8_t*)0x7fff001fed69 = t898;
    *(uint64_t*)0x7fff001fed68 = v13741;

    // 0x140c086cc: and eax, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x140c086dc: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13817;

    // 0x140c086ef: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13848;

    // 0x140c0871b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13885;

    // 0x140c08722: and qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = 0x0;

    // 0x140c08730: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13921;

    // 0x140c08737: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13939;

    // 0x140c0874b: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13966;

    // 0x140c08755: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13984;

    // 0x140c0875f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t908;
    *(uint8_t*)0x7fff001fed06 = t909;
    *(uint8_t*)0x7fff001fed05 = t910;
    *(uint8_t*)0x7fff001fed04 = t911;
    *(uint8_t*)0x7fff001fed03 = t912;
    *(uint8_t*)0x7fff001fed02 = t913;
    *(uint8_t*)0x7fff001fed01 = t914;
    *(uint64_t*)0x7fff001fed00 = v14002;

    // 0x140c08766: and qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t915;
    *(uint8_t*)0x7fff001fed26 = t916;
    *(uint8_t*)0x7fff001fed25 = t917;
    *(uint8_t*)0x7fff001fed24 = t918;
    *(uint8_t*)0x7fff001fed23 = t919;
    *(uint8_t*)0x7fff001fed22 = t920;
    *(uint8_t*)0x7fff001fed21 = t921;
    *(uint64_t*)0x7fff001fed20 = t333;

    // 0x140c0876d: and qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t922;
    *(uint8_t*)0x7fff001fed6e = t923;
    *(uint8_t*)0x7fff001fed6d = t924;
    *(uint8_t*)0x7fff001fed6c = t925;
    *(uint8_t*)0x7fff001fed6b = t926;
    *(uint8_t*)0x7fff001fed6a = t927;
    *(uint8_t*)0x7fff001fed69 = t928;
    *(uint64_t*)0x7fff001fed68 = t929;

    // 0x140c08777: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t930;
    *(uint8_t*)0x7fff001fecae = t931;
    *(uint8_t*)0x7fff001fecad = t932;
    *(uint8_t*)0x7fff001fecac = t933;
    *(uint8_t*)0x7fff001fecab = t934;
    *(uint8_t*)0x7fff001fecaa = t935;
    *(uint8_t*)0x7fff001feca9 = t936;
    *(uint64_t*)0x7fff001feca8 = v14052;

    // 0x140c08791: and ecx, r11d
    *(bytes<0>*)<sym> = t937;

    // 0x140c087aa: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t938;
    *(uint8_t*)0x7fff001feca6 = t939;
    *(uint8_t*)0x7fff001feca5 = t940;
    *(uint8_t*)0x7fff001feca4 = t941;
    *(uint8_t*)0x7fff001feca3 = t942;
    *(uint8_t*)0x7fff001feca2 = t943;
    *(uint8_t*)0x7fff001feca1 = t944;
    *(uint64_t*)0x7fff001feca0 = v14123;

    // 0x140c087bd: cmp qword ptr [rbp - 0xa0], r10
    *(bytes<0>*)<sym> = v3842;

    // 0x140c087c7: mov dword ptr [rbp - 0x198], eax
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140c087cf: cmp qword ptr [rbp - 0x98], rdi
    *(bytes<0>*)<sym> = v3821;

    // 0x140c087dc: cmp r12, r10
    *(bytes<0>*)<sym> = v13867;

    // 0x140c087e5: cmp rsi, rdi
    *(bytes<0>*)<sym> = v13885;

    // 0x140c087f5: cmp rbx, rsi
    *(bytes<0>*)<sym> = v13921;

    // 0x140c087fe: cmp r14, rsi
    *(bytes<0>*)<sym> = v13959;

    // 0x140c0880d: cmp qword ptr [rbp - 0x48], rsi
    *(bytes<0>*)<sym> = t945;

    // 0x140c08815: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = t946;

    // 0x140c0881d: cmp qword ptr [rbp - 0xc8], rsi
    *(bytes<0>*)<sym> = t947;

    // 0x140c08832: cmp r10, r15
    *(bytes<0>*)<sym> = t948;

    // 0x140c0883b: cmp r9, r15
    *(bytes<0>*)<sym> = t949;

    // 0x140c0886e: cmp r15, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v14358;

    // 0x140c08886: cmp r11, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = v14392;

    // 0x140c0889d: lea ebx, [r9 + r8]
    *(bytes<0>*)<sym> = t950;

    // 0x140c088a1: add ebx, 0xc09c0000
    *(bytes<0>*)<sym> = t951;

    // 0x140c088ae: cmp r9, r10
    *(bytes<0>*)<sym> = t952;

    // 0x140c088b1: adc edx, edi
    *(bytes<0>*)<sym> = t953;

    // 0x140c088c7: cmp r10, rcx
    *(bytes<0>*)<sym> = t954;

    // 0x140c088ca: adc edx, esi
    *(bytes<0>*)<sym> = t955;

    // 0x140c088d3: mov dword ptr [rsi + r14], ebx
    *(uint8_t*)0x7fff001fedb3 = t956;
    *(uint8_t*)0x7fff001fedb2 = t957;
    *(uint8_t*)0x7fff001fedb1 = t958;
    *(uint32_t*)0x7fff001fedb0 = v14417;

    // 0x140c088d7: cmp r15, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = v14358;

    // 0x140c088e4: cmp r11, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v14392;

    // 0x140c08906: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v14518;

    // 0x140c0890a: cmp r9, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = v14426;

    // 0x140c0890e: adc eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t959;

    // 0x140c08919: cmp r10, rsi
    *(bytes<0>*)<sym> = t960;

    // 0x140c0891c: adc eax, r12d
    *(bytes<0>*)<sym> = t961;

    // 0x140c0891f: sub eax, edx
    *(bytes<0>*)<sym> = t962;

    // 0x140c0899d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t963;
    *(uint8_t*)0x7fff001fede6 = t964;
    *(uint8_t*)0x7fff001fede5 = t965;
    *(uint8_t*)0x7fff001fede4 = t966;
    *(uint8_t*)0x7fff001fede3 = t967;
    *(uint8_t*)0x7fff001fede2 = t968;
    *(uint8_t*)0x7fff001fede1 = t969;
    *(uint64_t*)0x7fff001fede0 = v14704;

    // 0x140c089c4: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14744;

    // 0x140c08a6a: mov ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t811;

    // 0x140c08a82: and r15d, ecx
    *(bytes<0>*)<sym> = t970;

    // 0x140c08abf: and edi, ecx
    *(bytes<0>*)<sym> = t971;

    // 0x140c08ae4: cmp rcx, r9
    *(bytes<0>*)<sym> = t972;

    // 0x140c08af0: cmp rax, r9
    *(bytes<0>*)<sym> = t973;

    // 0x140c08b01: mov dword ptr [r9 + r11], r14d
    *(uint8_t*)0x7fff001fedb3 = t845;
    *(uint8_t*)0x7fff001fedb2 = t846;
    *(uint8_t*)0x7fff001fedb1 = t847;
    *(uint32_t*)0x7fff001fedb0 = v11328;

    // 0x140c08b05: cmp r12, rdx
    *(bytes<0>*)<sym> = v14989;

    // 0x140c08b08: adc edi, 0
    *(bytes<0>*)<sym> = t974;

    // 0x140c08b0b: cmp r12, rcx
    *(bytes<0>*)<sym> = t975;

    // 0x140c08b0e: sbb edi, ebx
    *(bytes<0>*)<sym> = t976;

    // 0x140c08bc1: cmp rax, r10
    *(bytes<0>*)<sym> = 0xffffffff921d27c3;

    // 0x140c08bcd: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c08be5: mov dword ptr [r10 + r12], r13d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0x33;
    *(uint32_t*)0x7fff001fedb0 = 0xef336d;

    // 0x140c08be9: cmp r15, rdx
    *(bytes<0>*)<sym> = v15254;

    // 0x140c08bf0: cmp r15, rax
    *(bytes<0>*)<sym> = v15254;

    // 0x140c08c99: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15584;

    // 0x140c08cc7: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = 0x4a;
    *(uint8_t*)0x7fff001fee46 = 0xf9;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0x78;
    *(uint8_t*)0x7fff001fee43 = 0xd5;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0x5;
    *(uint64_t*)0x7fff001fee40 = v15627;

    // 0x140c08cd1: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t977;
    *(uint8_t*)0x7fff001fee4e = t978;
    *(uint8_t*)0x7fff001fee4d = t979;
    *(uint8_t*)0x7fff001fee4c = t980;
    *(uint8_t*)0x7fff001fee4b = t981;
    *(uint8_t*)0x7fff001fee4a = t982;
    *(uint8_t*)0x7fff001fee49 = t983;
    *(uint64_t*)0x7fff001fee48 = v15640;

    // 0x140c08cd9: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t984;
    *(uint8_t*)0x7fff001fee76 = t985;
    *(uint8_t*)0x7fff001fee75 = t986;
    *(uint8_t*)0x7fff001fee74 = t987;
    *(uint8_t*)0x7fff001fee73 = t988;
    *(uint8_t*)0x7fff001fee72 = t989;
    *(uint8_t*)0x7fff001fee71 = t990;
    *(uint64_t*)0x7fff001fee70 = v15653;

    // 0x140c08cdd: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v14876;

    // 0x140c08ce1: mov qword ptr [r10 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t991;
    *(uint8_t*)0x7fff001feece = t992;
    *(uint8_t*)0x7fff001feecd = t993;
    *(uint8_t*)0x7fff001feecc = t994;
    *(uint8_t*)0x7fff001feecb = t995;
    *(uint8_t*)0x7fff001feeca = t996;
    *(uint8_t*)0x7fff001feec9 = t997;
    *(uint64_t*)0x7fff001feec8 = v14868;

    // 0x140c08ce8: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t998;
    *(uint8_t*)0x7fff001fef2e = t999;
    *(uint8_t*)0x7fff001fef2d = t1000;
    *(uint8_t*)0x7fff001fef2c = t1001;
    *(uint8_t*)0x7fff001fef2b = t1002;
    *(uint8_t*)0x7fff001fef2a = t1003;
    *(uint8_t*)0x7fff001fef29 = t1004;
    *(uint64_t*)0x7fff001fef28 = v15222;

    // 0x140c08cef: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15276;

    // 0x140c08cf6: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15504;

    // 0x140c08cfd: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1005;
    *(uint8_t*)0x7fff001fef96 = t1006;
    *(uint8_t*)0x7fff001fef95 = t1007;
    *(uint8_t*)0x7fff001fef94 = t1008;
    *(uint8_t*)0x7fff001fef93 = t1009;
    *(uint8_t*)0x7fff001fef92 = t1010;
    *(uint8_t*)0x7fff001fef91 = t1011;
    *(uint64_t*)0x7fff001fef90 = v15580;

    // 0x140c08d4e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t1012;
    *(uint8_t*)0x7fff001fed8e = t1013;
    *(uint8_t*)0x7fff001fed8d = t1014;
    *(uint8_t*)0x7fff001fed8c = t1015;
    *(uint8_t*)0x7fff001fed8b = t1016;
    *(uint8_t*)0x7fff001fed8a = t1017;
    *(uint8_t*)0x7fff001fed89 = t1018;
    *(uint64_t*)0x7fff001fed88 = v15777;

    // 0x140c08dab: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t1019;
    *(uint8_t*)0x7fff001fed4e = t1020;
    *(uint8_t*)0x7fff001fed4d = t1021;
    *(uint8_t*)0x7fff001fed4c = t1022;
    *(uint8_t*)0x7fff001fed4b = t1023;
    *(uint8_t*)0x7fff001fed4a = t1024;
    *(uint8_t*)0x7fff001fed49 = t1025;
    *(uint64_t*)0x7fff001fed48 = v15838;

    // 0x140c08e0e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x6b;
    *(uint8_t*)0x7fff001fedbe = 0x7c;
    *(uint8_t*)0x7fff001fedbd = 0xd6;
    *(uint8_t*)0x7fff001fedbc = 0x7a;
    *(uint8_t*)0x7fff001fedbb = 0x9f;
    *(uint8_t*)0x7fff001fedba = 0x43;
    *(uint8_t*)0x7fff001fedb9 = 0x52;
    *(uint64_t*)0x7fff001fedb8 = v15968;

    // 0x140c08e26: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16001;

    // 0x140c08e39: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16032;

    // 0x140c08e70: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16101;

    // 0x140c08eea: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16226;

    // 0x140c08ef9: shr eax, 0x11
    *(bytes<0>*)<sym> = t1026;

    // 0x140c08f03: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t1027;

    // 0x140c08f06: add eax, 0x4db2
    *(bytes<0>*)<sym> = t1028;

    // 0x140c08f0b: and eax, 0x3ff
    *(bytes<0>*)<sym> = t1029;

    // 0x140c08f10: shl eax, 8
    *(bytes<0>*)<sym> = t1030;

    // 0x140c08f1a: shl ecx, 0x12
    *(bytes<0>*)<sym> = t1031;

    // 0x140c08f1d: or ecx, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x140c08f1f: movzx eax, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1033;

    // 0x140c08f82: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1034;
    *(uint8_t*)0x7fff001fefb6 = t1035;
    *(uint8_t*)0x7fff001fefb5 = t1036;
    *(uint8_t*)0x7fff001fefb4 = t1037;
    *(uint8_t*)0x7fff001fefb3 = t1038;
    *(uint8_t*)0x7fff001fefb2 = t1039;
    *(uint8_t*)0x7fff001fefb1 = t1040;
    *(uint64_t*)0x7fff001fefb0 = v16427;

    // 0x140c08fd9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x7b;
    *(uint8_t*)0x7fff001fefde = 0x3c;
    *(uint8_t*)0x7fff001fefdd = 0x52;
    *(uint8_t*)0x7fff001fefdc = 0x1a;
    *(uint8_t*)0x7fff001fefdb = 0x5c;
    *(uint8_t*)0x7fff001fefda = 0x16;
    *(uint8_t*)0x7fff001fefd9 = 0xbe;
    *(uint64_t*)0x7fff001fefd8 = v16528;

    // 0x1403fce9f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x1403fcea4;

    // 0x1403fceac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1403fceb0;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1041;
    *(uint8_t*)0x7fff001feff6 = t1042;
    *(uint8_t*)0x7fff001feff5 = t1043;
    *(uint8_t*)0x7fff001feff4 = t1044;
    *(uint8_t*)0x7fff001feff3 = t1045;
    *(uint8_t*)0x7fff001feff2 = t1046;
    *(uint8_t*)0x7fff001feff1 = t1047;
    *(uint64_t*)0x7fff001feff0 = v16717;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t1048;
    *(uint8_t*)0x7fff001fefee = t1049;
    *(uint8_t*)0x7fff001fefed = t1050;
    *(uint8_t*)0x7fff001fefec = t1051;
    *(uint8_t*)0x7fff001fefeb = t1052;
    *(uint8_t*)0x7fff001fefea = t1053;
    *(uint8_t*)0x7fff001fefe9 = t1054;
    *(uint64_t*)0x7fff001fefe8 = v16747;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0xe373e6a875cf4680: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1055;
    *(uint8_t*)0xdba401ba11943b8 = t1055;

    // 0xe373e6a875cf4682: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1056;
    *(uint8_t*)0xdba401ba11943b8 = t1056;

    // 0xe373e6a875cf4684: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1057;
    *(uint8_t*)0xdba401ba11943b8 = t1057;

    // 0xe373e6a875cf4686: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1058;
    *(uint8_t*)0xdba401ba11943b8 = t1058;

    // 0xe373e6a875cf4688: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1059;
    *(uint8_t*)0xdba401ba11943b8 = t1059;

    // 0xe373e6a875cf468a: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1060;
    *(uint8_t*)0xdba401ba11943b8 = t1060;

    // 0xe373e6a875cf468c: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1061;
    *(uint8_t*)0xdba401ba11943b8 = t1061;

    // 0xe373e6a875cf468e: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1062;
    *(uint8_t*)0xdba401ba11943b8 = t1062;

    // 0xe373e6a875cf4690: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1063;
    *(uint8_t*)0xdba401ba11943b8 = t1063;

    // 0xe373e6a875cf4692: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1064;
    *(uint8_t*)0xdba401ba11943b8 = t1064;

    // 0xe373e6a875cf4694: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1065;
    *(uint8_t*)0xdba401ba11943b8 = t1065;

    // 0xe373e6a875cf4696: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1066;
    *(uint8_t*)0xdba401ba11943b8 = t1066;

    // 0xe373e6a875cf4698: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1067;
    *(uint8_t*)0xdba401ba11943b8 = t1067;

    // 0xe373e6a875cf469a: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1068;
    *(uint8_t*)0xdba401ba11943b8 = t1068;

    // 0xe373e6a875cf469c: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1069;
    *(uint8_t*)0xdba401ba11943b8 = t1069;

    // 0xe373e6a875cf469e: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1070;
    *(uint8_t*)0xdba401ba11943b8 = t1070;

    // 0xe373e6a875cf46a0: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1071;
    *(uint8_t*)0xdba401ba11943b8 = t1071;

    // 0xe373e6a875cf46a2: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1072;
    *(uint8_t*)0xdba401ba11943b8 = t1072;

    // 0xe373e6a875cf46a4: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1073;
    *(uint8_t*)0xdba401ba11943b8 = t1073;

    // 0xe373e6a875cf46a6: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1074;
    *(uint8_t*)0xdba401ba11943b8 = t1074;

    // 0xe373e6a875cf46a8: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1075;
    *(uint8_t*)0xdba401ba11943b8 = t1075;

    // 0xe373e6a875cf46aa: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1076;
    *(uint8_t*)0xdba401ba11943b8 = t1076;

    // 0xe373e6a875cf46ac: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1077;
    *(uint8_t*)0xdba401ba11943b8 = t1077;

    // 0xe373e6a875cf46ae: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1078;
    *(uint8_t*)0xdba401ba11943b8 = t1078;

    // 0xe373e6a875cf46b0: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1079;
    *(uint8_t*)0xdba401ba11943b8 = t1079;

    // 0xe373e6a875cf46b2: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1080;
    *(uint8_t*)0xdba401ba11943b8 = t1080;

    // 0xe373e6a875cf46b4: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1081;
    *(uint8_t*)0xdba401ba11943b8 = t1081;

    // 0xe373e6a875cf46b6: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1082;
    *(uint8_t*)0xdba401ba11943b8 = t1082;

    // 0xe373e6a875cf46b8: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1083;
    *(uint8_t*)0xdba401ba11943b8 = t1083;

    // 0xe373e6a875cf46ba: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1084;
    *(uint8_t*)0xdba401ba11943b8 = t1084;

    // 0xe373e6a875cf46bc: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1085;
    *(uint8_t*)0xdba401ba11943b8 = t1085;

    // 0xe373e6a875cf46be: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1086;
    *(uint8_t*)0xdba401ba11943b8 = t1086;

    // 0xe373e6a875cf46c0: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1087;
    *(uint8_t*)0xdba401ba11943b8 = t1087;

    // 0xe373e6a875cf46c2: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1088;
    *(uint8_t*)0xdba401ba11943b8 = t1088;

    // 0xe373e6a875cf46c4: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1089;
    *(uint8_t*)0xdba401ba11943b8 = t1089;

    // 0xe373e6a875cf46c6: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1090;
    *(uint8_t*)0xdba401ba11943b8 = t1090;

    // 0xe373e6a875cf46c8: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1091;
    *(uint8_t*)0xdba401ba11943b8 = t1091;

    // 0xe373e6a875cf46ca: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1092;
    *(uint8_t*)0xdba401ba11943b8 = t1092;

    // 0xe373e6a875cf46cc: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1093;
    *(uint8_t*)0xdba401ba11943b8 = t1093;

    // 0xe373e6a875cf46ce: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1094;
    *(uint8_t*)0xdba401ba11943b8 = t1094;

    // 0xe373e6a875cf46d0: add byte ptr [rax], al
    *(uint8_t*)0xdba401ba11943b8 = t1095;
    *(uint8_t*)0xdba401ba11943b8 = t1095;
```
