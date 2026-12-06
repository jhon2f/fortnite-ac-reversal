# Devirtualized pseudocode — chain bdll_1803cd6f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd6f1` |
| seed | `0xd623f9e0a5b91752` |
| insns_emulated | `4000` |
| expected_insns | `2156` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6946d0553ec3a26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2038 |
| raw mem_writes | 5143 |
| stmts after lifting | 3785 |
| constant-only writes before fold | 2104 |
| constant-only writes after fold  | 2104 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1404 |
| CSE duplicate RHS avoided | 106 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.37 |

## Final register state (meta.final_regs)

```
   rax = 0x4d1082ed796ee194
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6946d0553ec3a28
```

## CSE common sub-expressions

```
    t1 = (v2945 * v2792)
    t2 = zext<?>(v2956)
    t3 = (v2963 ^ v2961)
    t4 = (v2965 * v2961)
    t5 = (v2976 >> 0x3c)
    t6 = (v2985 >> 0x20)
    t7 = (v2987 >> (zext<64>(extract<7:0>(v2978)) & 0x3f))
    t8 = (v2994 ^ v2972)
    t9 = (v3011 * v2961)
   t10 = (v3024 ^ v3022)
   t11 = (v3026 * v3022)
   t12 = (v3037 >> 0x3c)
   t13 = (v3046 >> 0x20)
   t14 = (v3048 >> (zext<64>(extract<7:0>(v3039)) & 0x3f))
   t15 = (v3055 ^ v3033)
   t16 = (v3062 * v3022)
   t17 = (v3069 ^ v3018)
   t18 = (v3080 ^ v3073)
   t19 = (v3091 ^ v3089)
   t20 = (v3093 * v3089)
   t21 = (v3104 >> 0x3c)
   t22 = (v3113 >> 0x20)
   t23 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t24 = (v3122 ^ v3100)
   t25 = (v3129 * v3089)
   t26 = (v3136 ^ v3018)
   t27 = (v3147 ^ v3140)
   t28 = (v2957 ^ v3156)
   t29 = (v3158 * v3156)
   t30 = (v3169 >> 0x3c)
   t31 = (v3178 >> 0x20)
   t32 = (v3180 >> (zext<64>(extract<7:0>(v3171)) & 0x3f))
   t33 = (v3149 | v3082)
   t34 = (v3187 ^ v3165)
   t35 = (v3201 * v3156)
   t36 = (v3208 ^ v3018)
   t37 = (v3219 ^ v3212)
   t38 = (v3221 | v3194)
   t39 = concat(extract<63:8>(v3243), ((v3248 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v3252)
   t41 = zext<?>(v3255)
   t42 = zext<?>(v3263)
   t43 = zext<?>(v3266)
   t44 = zext<?>(v3278)
   t45 = zext<?>(v3286)
   t46 = zext<?>(v3289)
   t47 = zext<?>(v3297)
   t48 = zext<?>(v3311)
   t49 = concat(extract<63:16>(v3267), (extract<15:0>(v3266) + zext<?>(v3321)))
   t50 = zext<?>(v3335)
   t51 = zext<?>(v3344)
   t52 = concat(extract<63:8>(v3256), ((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)))
   t53 = concat(extract<63:8>(v3256), (((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20))
   t54 = concat(extract<63:8>(v3256), ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5))
   t55 = zext<?>(v3382)
   t56 = zext<?>(v3385)
   t57 = concat(extract<63:8>(v3393), (extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)))
   t58 = concat(extract<63:8>(v3393), ((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)))
   t59 = concat(extract<63:8>(v3393), (((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)))
   t60 = concat(extract<63:8>(v3393), ((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1))
   t61 = concat(extract<63:8>(v3393), (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0)))
   t62 = concat(extract<63:8>(v3430), (extract<7:0>(v3385) ^ (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0))))
   t63 = concat(extract<63:8>(v3430), ((extract<7:0>(v3385) ^ (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3385)))
   t64 = concat(extract<63:8>(v3430), (((extract<7:0>(v3385) ^ (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3385)) ^ (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0))))
   t65 = zext<?>(v3472)
   t66 = (v3003 * v3473)
   t67 = (v3456 + v3486)
   t68 = (v5713 * v5721)
   t69 = (v5723 + v5697)
   t70 = zext<?>(v5756)
   t71 = zext<?>(v5759)
   t72 = zext<?>(v5789)
   t73 = zext<?>(v5792)
   t74 = concat(0x0, (((~(v5809) & ~(v5813)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5817)
   t76 = (v5826 << 0x18)
   t77 = (v5760 | v5836)
   t78 = zext<?>(v5850)
   t79 = concat(0x0, (((~(v5876) & ~(v5880)) == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v5896 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5900)
   t82 = zext<?>(v5908)
   t83 = (v5916 << 0x30)
   t84 = (v5843 & v5931)
   t85 = (v5933 | v5924)
   t86 = (v5947 - v5940)
   t87 = (v5940 - v5695)
   t88 = (v5949 * v5721)
   t89 = (v5965 + v5957)
   t90 = zext<?>(v5977)
   t91 = concat(extract<63:8>(v5978), (extract<7:0>(v5754) | 0x3))
   t92 = concat(extract<63:8>(v5754), (extract<7:0>(v5754) + 0x3))
   t93 = zext<?>(v5995)
   t94 = concat(extract<63:8>(v5754), ((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)))
   t95 = concat(extract<63:8>(v5996), ((extract<7:0>(v5754) + 0x3) & 0x7))
   t96 = zext<?>(v6039)
   t97 = concat(extract<63:8>(v6040), (((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)) & 0x7))
   t98 = concat(extract<63:8>(v5754), (((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)) << 0x3))
   t99 = concat(extract<63:8>(v5978), ((v6058 == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v5978), (((v6058 == 1) ? 0x1 : 0x0) - zext<?>(v6068)))
  t101 = concat(extract<63:8>(v5978), ((((v6058 == 1) ? 0x1 : 0x0) - zext<?>(v6068)) << 0x6))
  t102 = concat(extract<63:8>(v5754), ((((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)) << 0x3) & 0x38))
  t103 = concat(extract<63:8>(v5754), (((((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)) << 0x3) & 0x38) | ((((v6058 == 1) ? 0x1 : 0x0) - zext<?>(v6068)) << 0x6)))
  t104 = zext<?>(v6105)
  t105 = concat(extract<63:8>(v6113), (extract<7:0>(v6105) & 0x3c))
  t106 = zext<?>(v6122)
  t107 = zext<?>(v6129)
  t108 = concat(extract<63:8>(v6123), (extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))))
  t109 = concat(extract<63:8>(v6127), (extract<7:0>((v6106 + v6017)) & 0x7))
  t110 = zext<?>(v6169)
  t111 = zext<?>(v6177)
  t112 = zext<?>(v6187)
  t113 = concat(extract<63:8>(v6188), ((extract<7:0>(v6105) & 0x3c) >> 0x2))
  t114 = concat(0x43ea3f, (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v6123), ((extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))) & 0x7))
  t116 = concat(0x0, (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v6178), (extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)))
  t118 = zext<?>(v6232)
  t119 = concat(extract<63:8>(v6178), ((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)))
  t120 = concat(extract<63:8>(v6178), (((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)))
  t121 = zext<?>(v6251)
  t122 = concat(extract<63:8>(v6178), ((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) << 0x3))
  t123 = concat(extract<63:8>(v6178), (((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))) & 0x7)))
  t124 = concat(extract<63:8>(v6233), ((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) & 0x7))
  t125 = concat(extract<63:8>(v6252), ((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) & 0x7))
  t126 = concat(extract<63:8>(v6291), (extract<7:0>(v6105) >> 0x6))
  t127 = concat(extract<63:8>(v6113), ((extract<7:0>(v6105) & 0x3c) >> 0x5))
  t128 = concat(0x0, (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v6170), (extract<7:0>(v6169) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v6170), ((v6330 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v6170), (((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)))
  t132 = concat(extract<63:8>(v6170), ((((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) | (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v6188), (((extract<7:0>(v6105) & 0x3c) >> 0x2) + (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v6188), -((((extract<7:0>(v6105) & 0x3c) >> 0x2) + (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0))))
  t136 = concat(extract<63:8>(v6188), ((v6379 == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v6188), (((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v6188), ((((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v6188), (((((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6105) & 0x3c) >> 0x5)))
  t140 = concat(extract<63:8>(v6291), ((extract<7:0>(v6105) >> 0x6) + ((((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) | (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))))
  t141 = concat(extract<63:8>(v6291), (((extract<7:0>(v6105) >> 0x6) + ((((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) | (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))) - (((((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6105) & 0x3c) >> 0x5))))
  t142 = concat(extract<63:8>(v6291), ((((extract<7:0>(v6105) >> 0x6) + ((((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) | (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))) - (((((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6105) & 0x3c) >> 0x5))) << 0x6))
  t143 = concat(extract<63:8>(v6178), ((((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))) & 0x7)) & 0x3f))
  t144 = concat(extract<63:8>(v6178), (((((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))) & 0x7)) & 0x3f) | ((((extract<7:0>(v6105) >> 0x6) + ((((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) | (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))) - (((((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6105) & 0x3c) >> 0x5))) << 0x6)))
  t145 = zext<?>(v6458)
  t146 = zext<?>(v6463)
  t147 = zext<?>(v6471)
  t148 = zext<?>(v6480)
  t149 = zext<?>(v6496)
  t150 = zext<?>(v6507)
  t151 = zext<?>(v6515)
  t152 = zext<?>(v6527)
  t153 = concat(0x0, (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6552)
  t155 = zext<?>(v6563)
  t156 = concat(extract<63:16>(v6553), (extract<15:0>(v6552) - zext<?>(v6573)))
  t157 = zext<?>(v6587)
  t158 = zext<?>(v6590)
  t159 = zext<?>(v6598)
  t160 = zext<?>(v6606)
  t161 = zext<?>(v6614)
  t162 = concat(extract<63:8>(v6516), ((v6627 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, ((((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, (((((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6614)))
  t165 = concat(0x0, ((((((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6614)) - zext<?>(v6648)))
  t166 = zext<?>(v6663)
  t167 = zext<?>(v6666)
  t168 = zext<?>(v6676)
  t169 = zext<?>(v6684)
  t170 = (v6724 * v6750)
  t171 = (v6742 + v6752)
  t172 = zext<?>(v6772)
  t173 = zext<?>(v6777)
  t174 = zext<?>(v6787)
  t175 = concat(extract<63:16>(v6788), (extract<15:0>(v6787) + zext<?>(v6797)))
  t176 = zext<?>(v6811)
  t177 = zext<?>(v6819)
  t178 = zext<?>(v6827)
  t179 = zext<?>(v6835)
  t180 = zext<?>(v6843)
  t181 = concat(extract<63:8>(v6844), (extract<7:0>(v6843) + zext<?>(v6853)))
  t182 = zext<?>(v6867)
  t183 = zext<?>(v6876)
  t184 = zext<?>(v6879)
  t185 = zext<?>(v6887)
  t186 = (v6935 * v3537)
  t187 = concat(extract<63:8>(v6941), (v3471 | extract<7:0>(v6937)))
  t188 = zext<?>(v6966)
  t189 = zext<?>(v6969)
  t190 = (v6970 * v6927)
  t191 = (v7002 + v6977)
  t192 = zext<?>(v7056)
  t193 = zext<?>(v7061)
  t194 = (v7069 >> 0x18)
  t195 = concat(0x0, ((v7087 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7095)
  t197 = (v7104 << 0x18)
  t198 = (v7062 | v7106)
  t199 = (v7054 >> 0x30)
  t200 = concat(0x0, ((v7139 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v7143)
  t202 = zext<?>(v7151)
  t203 = (v7152 << 0x30)
  t204 = (v7113 & v7167)
  t205 = (v7169 - v7042)
  t206 = (v7176 + v7160)
  t207 = zext<?>(v7229)
  t208 = concat(extract<63:8>(v7230), ~(extract<7:0>(v6952)))
  t209 = concat(extract<63:8>(v7230), (~(extract<7:0>(v6952)) | v3471))
  t210 = zext<?>(v7242)
  t211 = zext<?>(v7245)
  t212 = (v7184 * v7246)
  t213 = (v7221 * v7246)
  t214 = (v7253 + v7046)
  t215 = (v7257 + v7046)
  t216 = concat(0x0, v3471)
  t217 = zext<?>(v9052)
  t218 = concat(extract<63:8>(v9043), 0x0)
  t219 = (v9449 * v9451)
  t220 = (v9453 - v9457)
  t221 = (v9473 * v9451)
  t222 = (v9451 - v9479)
  t223 = (v9509 - v9457)
  t224 = (v9525 * v9457)
  t225 = (v9457 * v9531)
  t226 = zext<?>(v9773)
  t227 = zext<?>(v9781)
  t228 = zext<?>(v9790)
  t229 = zext<?>(v9795)
  t230 = (v9806 >> 0x1c)
  t231 = zext<?>(v9824)
  t232 = zext<?>(v9843)
  t233 = zext<?>(v9851)
  t234 = (v9859 >> 0x1d)
  t235 = zext<?>(v9886)
  t236 = concat(0x0, (((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v9921) & ~(v9925)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v9929)
  t239 = zext<?>(v9940)
  t240 = zext<?>(v9949)
  t241 = (v9950 << 0x1d)
  t242 = (v9852 | v9960)
  t243 = (v9974 >> 0x39)
  t244 = zext<?>(v9992)
  t245 = zext<?>(v10002)
  t246 = zext<?>(v10010)
  t247 = (v10018 >> 0x3a)
  t248 = concat(0xb90e6, (((~(v10036) & ~(v10040)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v10044)
  t250 = concat(extract<63:8>(v10045), ((v10058 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, ((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v10058 == 1) ? 0x1 : 0x0)))
  t252 = concat(0x0, (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v10058 == 1) ? 0x1 : 0x0)) | (((~(v10036) & ~(v10040)) == 1) ? 0x1 : 0x0)))
  t253 = concat(0xb90e6, (((~(v10078) & ~(v10082)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v10086)
  t255 = zext<?>(v10095)
  t256 = concat(extract<63:8>(v10096), ((v10109 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((((~(v9921) & ~(v9925)) == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, (((((~(v9921) & ~(v9925)) == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)) | (((~(v10078) & ~(v10082)) == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, ((((((~(v9921) & ~(v9925)) == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)) | (((~(v10078) & ~(v10082)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9992)))
  t260 = concat(0x0, (0x6 + extract<7:0>(v10020)))
  t261 = concat(0x0, ((0x6 + extract<7:0>(v10020)) + (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v10058 == 1) ? 0x1 : 0x0)) | (((~(v10036) & ~(v10040)) == 1) ? 0x1 : 0x0))))
  t262 = concat(0x0, (((0x6 + extract<7:0>(v10020)) + (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v10058 == 1) ? 0x1 : 0x0)) | (((~(v10036) & ~(v10040)) == 1) ? 0x1 : 0x0))) - ((((((~(v9921) & ~(v9925)) == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)) | (((~(v10078) & ~(v10082)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9992))))
  t263 = zext<?>(v10160)
  t264 = (v10161 << 0x3a)
  t265 = (v9967 & v10170)
  t266 = (v10172 | v10163)
  t267 = zext<?>(v10349)
  t268 = zext<?>(v10357)
  t269 = zext<?>(v10366)
  t270 = zext<?>(v10371)
  t271 = (v10416 - v10186)
  t272 = zext<?>(v10460)
  t273 = zext<?>(v10465)
  t274 = zext<?>(v10489)
  t275 = zext<?>(v10497)
  t276 = (v10505 >> 0x18)
  t277 = zext<?>(v10514)
  t278 = zext<?>(v10517)
  t279 = zext<?>(v10550)
  t280 = (v10559 >> 0x17)
  t281 = zext<?>(v10590)
  t282 = concat(0x0, (((~(v10607) & ~(v10611)) == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((~(v10624) & ~(v10628)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v10632)
  t285 = zext<?>(v10643)
  t286 = zext<?>(v10652)
  t287 = (v10653 << 0x18)
  t288 = (v10498 | v10663)
  t289 = zext<?>(v10677)
  t290 = zext<?>(v10685)
  t291 = (v10693 >> 0x30)
  t292 = (v10722 >> 0x2f)
  t293 = zext<?>(v10749)
  t294 = concat(0x0, (((~(v10766) & ~(v10770)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v10774)
  t296 = concat(0x0, ((v10789 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v10793)
  t298 = zext<?>(v10801)
  t299 = concat(0x0, (((~(v10818) & ~(v10822)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v10826)
  t301 = zext<?>(v10835)
  t302 = concat(0x0, ((v10856 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v10860)
  t304 = zext<?>(v10868)
  t305 = zext<?>(v10876)
  t306 = zext<?>(v10885)
  t307 = zext<?>(v10894)
  t308 = zext<?>(v10903)
  t309 = (v10904 << 0x30)
  t310 = (v10670 & v10919)
  t311 = (v10921 - v10928)
  t312 = (v10930 + v10912)
  t313 = zext<?>(v11137)
  t314 = zext<?>(v11145)
  t315 = zext<?>(v11154)
  t316 = zext<?>(v11165)
  t317 = zext<?>(v11183)
  t318 = zext<?>(v11205)
  t319 = zext<?>(v11213)
  t320 = zext<?>(v11230)
  t321 = concat(0x0, (((~(v11248) & ~(v11252)) == 1) ? 0x1 : 0x0))
  t322 = concat(0x0, (((~(v11265) & ~(v11269)) == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v11273)
  t324 = zext<?>(v11284)
  t325 = zext<?>(v11293)
  t326 = (v11294 << 0x18)
  t327 = (v11214 | v11304)
  t328 = zext<?>(v11327)
  t329 = zext<?>(v11337)
  t330 = zext<?>(v11345)
  t331 = concat(0x0, (((~(v11369) & ~(v11373)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v11377)
  t333 = concat(0x0, ((v11398 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v11402)
  t335 = zext<?>(v11410)
  t336 = concat(0x0, (((~(v11427) & ~(v11431)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v11435)
  t338 = zext<?>(v11444)
  t339 = concat(0x0, ((v11465 == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v11469)
  t341 = zext<?>(v11477)
  t342 = zext<?>(v11485)
  t343 = zext<?>(v11494)
  t344 = zext<?>(v11503)
  t345 = zext<?>(v11512)
  t346 = (v11311 & v11521)
  t347 = (v11523 - v11193)
  t348 = (v11513 << 0x30)
  t349 = (v11530 + v11538)
  t350 = (v11820 - v11797)
  t351 = (v11842 - v11834)
  t352 = zext<?>(v12461)
  t353 = zext<?>(v12469)
  t354 = zext<?>(v12478)
  t355 = zext<?>(v12485)
  t356 = zext<?>(v12496)
  t357 = zext<?>(v12504)
  t358 = zext<?>(v12512)
  t359 = concat(0x0, (((~(v12529) & ~(v12533)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v12537)
  t361 = zext<?>(v12556)
  t362 = (v12565 << 0x18)
  t363 = (v12505 | v12567)
  t364 = concat(0x0, ((v12593 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v12597)
  t366 = concat(extract<63:16>(v12598), (extract<15:0>(v12597) - zext<?>(v12607)))
  t367 = zext<?>(v12648)
  t368 = (v12649 << 0x30)
  t369 = (v12574 & v12377)
  t370 = (v12658 | v12651)
  t371 = (v12672 * v12665)
  t372 = (v12694 * v12665)
  t373 = -(v12865)
  t374 = -(v12879)
  t375 = -(v13379)
  t376 = -(v13401)
  t377 = (v13447 * v13379)
  t378 = (v13453 * v13379)
  t379 = (v14429 * v14427)
  t380 = (v14435 >> 0x20)
  t381 = (v14444 >> 0x3c)
  t382 = (v14437 >> (zext<64>(extract<7:0>(v14446)) & 0x3f))
  t383 = (v14453 ^ v14431)
  t384 = (v14462 * v14427)
  t385 = (v14469 ^ v14425)
  t386 = (v14480 * v14473)
  t387 = -(v14482)
  t388 = (v14498 * v14473)
  t389 = -(v14500)
  t390 = (v14516 * v14473)
  t391 = -(v14518)
  t392 = (v14534 * v14473)
  t393 = (v14540 ^ v14425)
  t394 = (v14542 ^ v14536)
  t395 = (v14556 * v14473)
  t396 = (v14562 - v14558)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2048)
  t419 = extract<55:48>(v2048)
  t420 = extract<47:40>(v2048)
  t421 = extract<39:32>(v2048)
  t422 = extract<31:24>(v2048)
  t423 = extract<23:16>(v2048)
  t424 = extract<15:8>(v2048)
  t425 = extract<63:56>(v2049)
  t426 = extract<55:48>(v2049)
  t427 = extract<47:40>(v2049)
  t428 = extract<39:32>(v2049)
  t429 = extract<31:24>(v2049)
  t430 = extract<23:16>(v2049)
  t431 = extract<15:8>(v2049)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2051)
  t447 = extract<55:48>(v2051)
  t448 = extract<47:40>(v2051)
  t449 = extract<39:32>(v2051)
  t450 = extract<31:24>(v2051)
  t451 = extract<23:16>(v2051)
  t452 = extract<15:8>(v2051)
  t453 = extract<63:56>(v2247)
  t454 = extract<55:48>(v2247)
  t455 = extract<47:40>(v2247)
  t456 = extract<39:32>(v2247)
  t457 = extract<31:24>(v2247)
  t458 = extract<23:16>(v2247)
  t459 = extract<15:8>(v2247)
  t460 = extract<63:56>(v2058)
  t461 = extract<55:48>(v2058)
  t462 = extract<47:40>(v2058)
  t463 = extract<39:32>(v2058)
  t464 = extract<31:24>(v2058)
  t465 = extract<23:16>(v2058)
  t466 = extract<15:8>(v2058)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2057)
  t475 = extract<55:48>(v2057)
  t476 = extract<47:40>(v2057)
  t477 = extract<39:32>(v2057)
  t478 = extract<31:24>(v2057)
  t479 = extract<23:16>(v2057)
  t480 = extract<15:8>(v2057)
  t481 = extract<63:56>(v2792)
  t482 = extract<55:48>(v2792)
  t483 = extract<47:40>(v2792)
  t484 = extract<39:32>(v2792)
  t485 = extract<31:24>(v2792)
  t486 = extract<23:16>(v2792)
  t487 = extract<15:8>(v2792)
  t488 = extract<31:0>(v2952)
  t489 = extract<31:0>(v2959)
  t490 = (v3252 >> 0x1a)
  t491 = (v3263 >> 0xd)
  t492 = (v3266 & 0x1fff)
  t493 = (v3286 & 0x1fff)
  t494 = extract<31:0>((0x1 + v2959))
  t495 = extract<63:56>(v2959)
  t496 = extract<55:48>(v2959)
  t497 = extract<47:40>(v2959)
  t498 = extract<39:32>(v2959)
  t499 = extract<31:24>(v2959)
  t500 = extract<23:16>(v2959)
  t501 = extract<15:8>(v2959)
  t502 = (v3297 & 0x1fff)
  t503 = (extract<15:0>(v3311) - extract<15:0>(v3289))
  t504 = (extract<31:0>(v3327) + 0x1ffc)
  t505 = (v3335 & 0x1fff)
  t506 = (extract<15:0>(v3344) - extract<15:0>(v3278))
  t507 = (v3382 >> 0x1f)
  t508 = (((extract<7:0>(v3385) ^ (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3385)) ^ (((((extract<7:0>(v3385) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) & extract<7:0>(v3385)) ^ ((((extract<7:0>(v3255) + 0xff) + zext<?>(v3354)) & 0x20) >> 0x5)) ^ 0x1) & ((v3248 == 0) ? 0x1 : 0x0)))
  t509 = zext<?>(v3471)
  t510 = extract<63:56>(v3473)
  t511 = extract<55:48>(v3473)
  t512 = extract<47:40>(v3473)
  t513 = extract<39:32>(v3473)
  t514 = extract<31:24>(v3472)
  t515 = extract<23:16>(v3472)
  t516 = extract<15:8>(v3472)
  t517 = extract<63:56>(v3511)
  t518 = extract<55:48>(v3511)
  t519 = extract<47:40>(v3511)
  t520 = extract<39:32>(v3511)
  t521 = extract<31:24>(v3511)
  t522 = extract<23:16>(v3511)
  t523 = extract<15:8>(v3511)
  t524 = extract<63:56>(v3524)
  t525 = extract<55:48>(v3524)
  t526 = extract<47:40>(v3524)
  t527 = extract<39:32>(v3524)
  t528 = extract<31:24>(v3524)
  t529 = extract<23:16>(v3524)
  t530 = extract<15:8>(v3524)
  t531 = extract<63:56>(v3537)
  t532 = extract<55:48>(v3537)
  t533 = extract<47:40>(v3537)
  t534 = extract<39:32>(v3537)
  t535 = extract<31:24>(v3537)
  t536 = extract<23:16>(v3537)
  t537 = extract<15:8>(v3537)
  t538 = extract<63:56>(v3576)
  t539 = extract<55:48>(v3576)
  t540 = extract<47:40>(v3576)
  t541 = extract<39:32>(v3576)
  t542 = extract<31:24>(v3576)
  t543 = extract<23:16>(v3576)
  t544 = extract<15:8>(v3576)
  t545 = extract<63:56>(v3589)
  t546 = extract<55:48>(v3589)
  t547 = extract<47:40>(v3589)
  t548 = extract<39:32>(v3589)
  t549 = extract<31:24>(v3589)
  t550 = extract<23:16>(v3589)
  t551 = extract<15:8>(v3589)
  t552 = extract<63:56>(v3602)
  t553 = extract<55:48>(v3602)
  t554 = extract<47:40>(v3602)
  t555 = extract<39:32>(v3602)
  t556 = extract<31:24>(v3602)
  t557 = extract<23:16>(v3602)
  t558 = extract<15:8>(v3602)
  t559 = extract<31:0>(v5754)
  t560 = (v5756 & 0xffffff)
  t561 = (v5789 >> 0x18)
  t562 = -(v5759)
  t563 = (v5792 + extract<31:0>(v5815))
  t564 = (v5817 & 0xffffff)
  t565 = -(v5850)
  t566 = (extract<31:0>(v5898) & extract<31:0>(v5815))
  t567 = (v5900 | extract<31:0>(v5882))
  t568 = extract<31:0>(v5987)
  t569 = extract<31:0>(v5998)
  t570 = (((extract<7:0>(v5754) + 0x3) & 0x7) - 0x3)
  t571 = (((extract<7:0>(v5754) + 0x3) & 0x7) - (((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)) & 0x7))
  t572 = (0x43ea3f3c >> (zext<32>((((((extract<7:0>(v5754) + 0x3) - (extract<7:0>(v5754) | 0x3)) << 0x3) & 0x38) | ((((v6058 == 1) ? 0x1 : 0x0) - zext<?>(v6068)) << 0x6))) & 0x1f))
  t573 = extract<31:0>((v6106 + v6017))
  t574 = extract<31:0>((v6115 + v6115))
  t575 = extract<63:56>(v6106)
  t576 = extract<55:48>(v6106)
  t577 = extract<47:40>(v6106)
  t578 = extract<39:32>(v6106)
  t579 = extract<31:24>(v6105)
  t580 = extract<23:16>(v6105)
  t581 = extract<15:8>(v6105)
  t582 = (v6105 >> 0x3)
  t583 = extract<31:0>((v6170 + v6149))
  t584 = extract<31:0>(v6115)
  t585 = (0x4 - (extract<7:0>((v6106 + v6017)) & 0x7))
  t586 = (((extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))) & 0x7) - (extract<7:0>((v6106 + v6017)) & 0x7))
  t587 = extract<31:0>(v6224)
  t588 = extract<31:0>(v6243)
  t589 = (0x7 - ((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) & 0x7))
  t590 = ((extract<7:0>(v6169) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) & 0x7)
  t591 = (((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) & 0x7))
  t592 = (-((((extract<7:0>(v6105) & 0x3c) >> 0x2) + (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0))) & 0x7)
  t593 = (((((((extract<7:0>((v6170 + v6149)) + (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6105) & 0x3c) >> 0x2)) - (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6106 + v6017)) - extract<7:0>((v6115 + v6115))) & 0x7)) & 0x3f) | ((((extract<7:0>(v6105) >> 0x6) + ((((v6330 == 1) ? 0x1 : 0x0) & (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0)) | (((~(v6309) & ~(v6313)) == 1) ? 0x1 : 0x0))) - (((((v6379 == 1) ? 0x1 : 0x0) & (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6105) & 0x3c) >> 0x5))) << 0x6))
  t594 = concat(v6011, v6012, v6013, v6453)
  t595 = (v6458 & 0x3c)
  t596 = (v6463 + v6463)
  t597 = extract<31:0>((v6459 + v6125))
  t598 = (v6480 - v6471)
  t599 = (v6480 & 0x1fff)
  t600 = (v6496 & 0x1fff)
  t601 = (v6458 >> 0xd)
  t602 = (0x3c - extract<15:0>(v6507))
  t603 = (v6527 + extract<31:0>(v6550))
  t604 = (v6552 & 0x1fff)
  t605 = (extract<15:0>(v6507) - extract<15:0>(v6515))
  t606 = extract<31:0>(v6579)
  t607 = (extract<31:0>(v6579) << 0xd)
  t608 = (v6590 | v6515)
  t609 = (v6587 & 0x1fff)
  t610 = (v6458 >> 0x1a)
  t611 = (extract<15:0>(v6563) - extract<15:0>(v6606))
  t612 = ((((((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6614)) - zext<?>(v6648))
  t613 = zext<?>(v6662)
  t614 = (v6663 << 0x1a)
  t615 = (v6598 & 0x3ffffff)
  t616 = (v6676 | v6666)
  t617 = extract<31:24>(v6684)
  t618 = extract<23:16>(v6684)
  t619 = extract<15:8>(v6684)
  t620 = extract<7:0>(v6684)
  t621 = extract<31:0>((0x1 + v6770))
  t622 = (v6772 & 0x1fff)
  t623 = (v6684 >> 0xd)
  t624 = (extract<15:0>(v6777) - 0x1)
  t625 = (v6772 | extract<31:0>(v6803))
  t626 = (extract<31:0>(v6803) << 0xd)
  t627 = (v6819 | v6777)
  t628 = (v6811 & 0x1fff)
  t629 = (v6684 >> 0x1a)
  t630 = (extract<15:0>(v6835) - 0x1)
  t631 = (v6827 & 0x3ffffff)
  t632 = (extract<7:0>(v6843) + zext<?>(v6853))
  t633 = zext<?>(v6875)
  t634 = (v6876 << 0x1a)
  t635 = (v6867 | v6879)
  t636 = extract<63:56>(v6888)
  t637 = extract<55:48>(v6888)
  t638 = extract<47:40>(v6888)
  t639 = extract<39:32>(v6888)
  t640 = extract<31:24>(v6887)
  t641 = extract<23:16>(v6887)
  t642 = extract<15:8>(v6887)
  t643 = extract<7:0>(v6887)
  t644 = extract<63:56>(v6937)
  t645 = extract<55:48>(v6937)
  t646 = extract<47:40>(v6937)
  t647 = extract<39:32>(v6937)
  t648 = extract<31:24>(v6937)
  t649 = extract<23:16>(v6937)
  t650 = extract<15:8>(v6937)
  t651 = (v3471 | extract<7:0>(v6937))
  t652 = zext<?>(v6965)
  t653 = (v6966 & 0x1)
  t654 = extract<31:0>((0x4 + v7054))
  t655 = (v7056 & 0xffffff)
  t656 = (v7061 - 0x4)
  t657 = (extract<31:0>(v7071) + extract<31:0>(v7093))
  t658 = (v7095 & 0xffffff)
  t659 = (extract<31:0>(v7141) & extract<31:0>(v7093))
  t660 = (v7143 + extract<31:0>(v7120))
  t661 = extract<31:0>(v6952)
  t662 = (~(extract<7:0>(v6952)) | v3471)
  t663 = zext<?>(v7241)
  t664 = (v7242 & 0x1)
  t665 = extract<63:56>(v9607)
  t666 = extract<55:48>(v9607)
  t667 = extract<47:40>(v9607)
  t668 = extract<39:32>(v9607)
  t669 = extract<31:24>(v9607)
  t670 = extract<23:16>(v9607)
  t671 = extract<15:8>(v9607)
  t672 = (0xd51d4e2 & extract<31:0>(v9771))
  t673 = (v9773 + v9773)
  t674 = extract<31:0>((v9761 + v9771))
  t675 = (v9790 - v9781)
  t676 = (extract<31:0>(v9808) & 0x9721cd20)
  t677 = (v9790 & 0x1fffffff)
  t678 = (v9795 & 0x1fffffff)
  t679 = (0xcb90e690 + extract<31:0>(v9861))
  t680 = (0xd51d4e2 - v9843)
  t681 = (v9851 - v9843)
  t682 = (v9886 + extract<31:0>(v9910))
  t683 = (v9929 - v9824)
  t684 = (v9940 - extract<31:0>(v9927))
  t685 = (extract<31:0>(v9976) & 0xc)
  t686 = (v9929 & 0x1fffffff)
  t687 = (v9949 & 0x1fffffff)
  t688 = (0xb90e690 - v10002)
  t689 = (extract<31:0>(v9861) + extract<31:0>(v9910))
  t690 = (v10044 & 0x1fffffff)
  t691 = (v10010 - v10002)
  t692 = (v9824 + extract<31:0>(v9927))
  t693 = -(v10086)
  t694 = (v10095 & 0x1fffffff)
  t695 = (((0x6 + extract<7:0>(v10020)) + (((((~(v9904) & ~(v9908)) == 1) ? 0x1 : 0x0) & ((v10058 == 1) ? 0x1 : 0x0)) | (((~(v10036) & ~(v10040)) == 1) ? 0x1 : 0x0))) - ((((((~(v9921) & ~(v9925)) == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)) | (((~(v10078) & ~(v10082)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9992)))
  t696 = zext<?>(v10159)
  t697 = (v10349 + v10349)
  t698 = extract<31:0>((v10339 + v9771))
  t699 = (v10366 - v10357)
  t700 = extract<63:56>(v10418)
  t701 = extract<55:48>(v10418)
  t702 = extract<47:40>(v10418)
  t703 = extract<39:32>(v10418)
  t704 = extract<31:24>(v10418)
  t705 = extract<23:16>(v10418)
  t706 = extract<15:8>(v10418)
  t707 = extract<63:56>(v10441)
  t708 = extract<55:48>(v10441)
  t709 = extract<47:40>(v10441)
  t710 = extract<39:32>(v10441)
  t711 = extract<31:24>(v10441)
  t712 = extract<23:16>(v10441)
  t713 = extract<15:8>(v10441)
  t714 = extract<31:0>(v9771)
  t715 = (v10460 & 0xffffff)
  t716 = extract<31:24>(v10465)
  t717 = extract<23:16>(v10465)
  t718 = extract<15:8>(v10465)
  t719 = extract<7:0>(v10465)
  t720 = (v10366 & 0xffffff)
  t721 = (v10371 & 0xffffff)
  t722 = extract<31:0>(v10507)
  t723 = (v10514 & 0xffffff)
  t724 = extract<31:24>(v10517)
  t725 = extract<23:16>(v10517)
  t726 = extract<15:8>(v10517)
  t727 = extract<7:0>(v10517)
  t728 = (0x721cd20d + extract<31:0>(v10507))
  t729 = extract<63:56>(v10563)
  t730 = extract<55:48>(v10563)
  t731 = extract<47:40>(v10563)
  t732 = extract<39:32>(v10563)
  t733 = extract<31:24>(v10563)
  t734 = extract<23:16>(v10563)
  t735 = extract<15:8>(v10563)
  t736 = (0xe439a41a & extract<31:0>(v10563))
  t737 = (0x51d4e2 - v10489)
  t738 = (v10497 - v10489)
  t739 = (v10550 + extract<31:0>(v10613))
  t740 = (v10632 - v10590)
  t741 = (v10643 - extract<31:0>(v10630))
  t742 = (v10632 & 0xffffff)
  t743 = (v10652 & 0xffffff)
  t744 = extract<63:56>(v10695)
  t745 = extract<55:48>(v10695)
  t746 = extract<47:40>(v10695)
  t747 = extract<39:32>(v10695)
  t748 = extract<31:24>(v10695)
  t749 = extract<23:16>(v10695)
  t750 = extract<15:8>(v10695)
  t751 = extract<63:56>(v10724)
  t752 = extract<55:48>(v10724)
  t753 = extract<47:40>(v10724)
  t754 = extract<39:32>(v10724)
  t755 = extract<31:24>(v10724)
  t756 = extract<23:16>(v10724)
  t757 = extract<15:8>(v10724)
  t758 = (0x32e4 & extract<31:0>(v10724))
  t759 = (0x1cd20d - v10677)
  t760 = extract<31:0>((v10613 + v10507))
  t761 = (v10774 & 0xffffff)
  t762 = (extract<31:0>(v10791) & extract<31:0>(v10613))
  t763 = (v10793 | extract<31:0>(v10772))
  t764 = (v10685 - v10677)
  t765 = (v10590 + extract<31:0>(v10630))
  t766 = -(v10826)
  t767 = (v10835 & 0xffffff)
  t768 = (extract<31:0>(v10858) & extract<31:0>(v10630))
  t769 = (v10860 | extract<31:0>(v10824))
  t770 = (v10868 + v10749)
  t771 = (0x1972 + extract<31:0>(v10695))
  t772 = (v10885 + v10801)
  t773 = (v10894 - v10876)
  t774 = (0xd51d4e2 & extract<31:0>(v11135))
  t775 = (extract<31:0>(v11135) + 0xd51d4e2)
  t776 = (v11137 + v11137)
  t777 = (v11145 - v11154)
  t778 = (v11145 & 0xffffff)
  t779 = (v11165 & 0xffffff)
  t780 = (extract<31:0>(v10507) + 0x721cd20d)
  t781 = (v10465 - v11205)
  t782 = (v11213 - v11205)
  t783 = (v11230 + extract<31:0>(v11254))
  t784 = (v11273 - v11183)
  t785 = (v11284 - extract<31:0>(v11271))
  t786 = (v11273 & 0xffffff)
  t787 = (v11293 & 0xffffff)
  t788 = (v10517 - v11337)
  t789 = (0x721cd20d + extract<31:0>(v11254))
  t790 = (v11377 & 0xffffff)
  t791 = (extract<31:0>(v11400) & extract<31:0>(v11254))
  t792 = (v11402 | extract<31:0>(v11375))
  t793 = (v11345 - v11337)
  t794 = (v11183 + extract<31:0>(v11271))
  t795 = -(v11435)
  t796 = (v11444 & 0xffffff)
  t797 = (extract<31:0>(v11467) & extract<31:0>(v11271))
  t798 = (v11469 | extract<31:0>(v11433))
  t799 = (v11477 + v11327)
  t800 = (v11494 + v11410)
  t801 = (v11503 - v11485)
  t802 = extract<63:56>(v11573)
  t803 = extract<55:48>(v11573)
  t804 = extract<47:40>(v11573)
  t805 = extract<39:32>(v11573)
  t806 = extract<31:24>(v11573)
  t807 = extract<23:16>(v11573)
  t808 = extract<15:8>(v11573)
  t809 = (v6105 & 0x3c)
  t810 = (v12461 + v12461)
  t811 = extract<31:0>((v12455 + v12459))
  t812 = (v12478 - v12469)
  t813 = (v12478 & 0xffffff)
  t814 = (v12485 & 0xffffff)
  t815 = (v6105 >> 0x18)
  t816 = (0x3c - v12496)
  t817 = (v12512 + extract<31:0>(v12535))
  t818 = (v12496 - v12504)
  t819 = (v12537 - zext<?>(v12548))
  t820 = (extract<31:0>(v12595) & extract<31:0>(v12535))
  t821 = (v12537 - v12556)
  t822 = extract<63:56>(v12617)
  t823 = extract<55:48>(v12617)
  t824 = extract<47:40>(v12617)
  t825 = extract<39:32>(v12617)
  t826 = (extract<15:0>(v12597) - zext<?>(v12607))
  t827 = zext<?>(v12647)
  t828 = extract<63:56>(v13246)
  t829 = extract<55:48>(v13246)
  t830 = extract<47:40>(v13246)
  t831 = extract<39:32>(v13246)
  t832 = extract<31:24>(v13246)
  t833 = extract<23:16>(v13246)
  t834 = extract<15:8>(v13246)
  t835 = extract<63:56>(v13259)
  t836 = extract<55:48>(v13259)
  t837 = extract<47:40>(v13259)
  t838 = extract<39:32>(v13259)
  t839 = extract<31:24>(v13259)
  t840 = extract<23:16>(v13259)
  t841 = extract<15:8>(v13259)
  t842 = extract<63:56>(v13009)
  t843 = extract<55:48>(v13009)
  t844 = extract<47:40>(v13009)
  t845 = extract<39:32>(v13009)
  t846 = extract<31:24>(v13009)
  t847 = extract<23:16>(v13009)
  t848 = extract<15:8>(v13009)
  t849 = extract<63:56>(v13527)
  t850 = extract<55:48>(v13527)
  t851 = extract<47:40>(v13527)
  t852 = extract<39:32>(v13527)
  t853 = extract<31:24>(v13527)
  t854 = extract<23:16>(v13527)
  t855 = extract<15:8>(v13527)
  t856 = extract<63:56>(v14301)
  t857 = extract<55:48>(v14301)
  t858 = extract<47:40>(v14301)
  t859 = extract<39:32>(v14301)
  t860 = extract<31:24>(v14301)
  t861 = extract<23:16>(v14301)
  t862 = extract<15:8>(v14301)
  t863 = extract<63:56>(v14305)
  t864 = extract<55:48>(v14305)
  t865 = extract<47:40>(v14305)
  t866 = extract<39:32>(v14305)
  t867 = extract<31:24>(v14305)
  t868 = extract<23:16>(v14305)
  t869 = extract<15:8>(v14305)
  t870 = extract<63:56>(v14321)
  t871 = extract<55:48>(v14321)
  t872 = extract<47:40>(v14321)
  t873 = extract<39:32>(v14321)
  t874 = extract<31:24>(v14321)
  t875 = extract<23:16>(v14321)
  t876 = extract<15:8>(v14321)
  t877 = extract<63:56>(v14279)
  t878 = extract<55:48>(v14279)
  t879 = extract<47:40>(v14279)
  t880 = extract<39:32>(v14279)
  t881 = extract<31:24>(v14279)
  t882 = extract<23:16>(v14279)
  t883 = extract<15:8>(v14279)
  t884 = extract<63:56>(v14313)
  t885 = extract<55:48>(v14313)
  t886 = extract<47:40>(v14313)
  t887 = extract<39:32>(v14313)
  t888 = extract<31:24>(v14313)
  t889 = extract<23:16>(v14313)
  t890 = extract<15:8>(v14313)
  t891 = extract<7:0>(v14558)
  t892 = (0x2 * extract<7:0>(v14558))
  t893 = (0x3 * extract<7:0>(v14558))
  t894 = (0x4 * extract<7:0>(v14558))
  t895 = (0x5 * extract<7:0>(v14558))
  t896 = (0x6 * extract<7:0>(v14558))
  t897 = (0x7 * extract<7:0>(v14558))
  t898 = (0x8 * extract<7:0>(v14558))
  t899 = (0x9 * extract<7:0>(v14558))
  t900 = (0xa * extract<7:0>(v14558))
  t901 = (0xb * extract<7:0>(v14558))
  t902 = (0xc * extract<7:0>(v14558))
  t903 = (0xd * extract<7:0>(v14558))
  t904 = (0xe * extract<7:0>(v14558))
  t905 = (0xf * extract<7:0>(v14558))
  t906 = (0x10 * extract<7:0>(v14558))
  t907 = (0x11 * extract<7:0>(v14558))
  t908 = (0x12 * extract<7:0>(v14558))
  t909 = (0x13 * extract<7:0>(v14558))
  t910 = (0x14 * extract<7:0>(v14558))
  t911 = (0x15 * extract<7:0>(v14558))
  t912 = (0x16 * extract<7:0>(v14558))
  t913 = (0x17 * extract<7:0>(v14558))
  t914 = (0x18 * extract<7:0>(v14558))
  t915 = (0x19 * extract<7:0>(v14558))
  t916 = (0x1a * extract<7:0>(v14558))
  t917 = (0x1b * extract<7:0>(v14558))
  t918 = (0x1c * extract<7:0>(v14558))
  t919 = (0x1d * extract<7:0>(v14558))
  t920 = (0x1e * extract<7:0>(v14558))
  t921 = (0x1f * extract<7:0>(v14558))
  t922 = (0x20 * extract<7:0>(v14558))
  t923 = (0x21 * extract<7:0>(v14558))
  t924 = (0x22 * extract<7:0>(v14558))
  t925 = (0x23 * extract<7:0>(v14558))
  t926 = (0x24 * extract<7:0>(v14558))
  t927 = (0x25 * extract<7:0>(v14558))
  t928 = (0x26 * extract<7:0>(v14558))
  t929 = (0x27 * extract<7:0>(v14558))
  t930 = (0x28 * extract<7:0>(v14558))
  t931 = (0x29 * extract<7:0>(v14558))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18136d209: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805085ad: mov rbp, rsp
    rbp = v2770;

    // 0x1805085b7: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x1805085c3: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1805085cf: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18050860a: mov r15, rsi
    r15 = v2805;

    // 0x180508650: imul rcx, rdi
    rcx = t1;

    // 0x180508654: mov edx, ecx
    rdx = t2;

    // 0x180508656: mov r13, rcx
    r13 = v2952;

    // 0x180508663: mov r11, rdx
    r11 = v2957;

    // 0x180508666: xor r11, r10
    r11 = t3;

    // 0x180508669: imul r11, r10
    r11 = t4;

    // 0x18050866d: mov rcx, r11
    rcx = v2972;

    // 0x180508670: shr rcx, 0x3c
    rcx = t5;

    // 0x180508674: mov rdi, r11
    rdi = v2972;

    // 0x180508677: shr rdi, 0x20
    rdi = t6;

    // 0x18050867b: shr rdi, cl
    rdi = t7;

    // 0x18050868b: xor rdi, r11
    rdi = t8;

    // 0x18050868e: imul rdi, r10
    rdi = t9;

    // 0x18050869c: mov r10, rdx
    r10 = v2957;

    // 0x18050869f: xor r10, r9
    r10 = t10;

    // 0x1805086a2: imul r10, r9
    r10 = t11;

    // 0x1805086a6: mov rcx, r10
    rcx = v3033;

    // 0x1805086a9: shr rcx, 0x3c
    rcx = t12;

    // 0x1805086ad: mov r11, r10
    r11 = v3033;

    // 0x1805086b0: shr r11, 0x20
    r11 = t13;

    // 0x1805086b4: shr r11, cl
    r11 = t14;

    // 0x1805086b7: xor r11, r10
    r11 = t15;

    // 0x1805086ba: imul r11, r9
    r11 = t16;

    // 0x1805086be: xor r11, rdi
    r11 = t17;

    // 0x1805086cb: xor r9, r11
    r9 = t18;

    // 0x1805086d8: mov r11, rdx
    r11 = v2957;

    // 0x1805086db: xor r11, r10
    r11 = t19;

    // 0x1805086de: imul r11, r10
    r11 = t20;

    // 0x1805086e2: mov rcx, r11
    rcx = v3100;

    // 0x1805086e5: shr rcx, 0x3c
    rcx = t21;

    // 0x1805086e9: mov rbx, r11
    rbx = v3100;

    // 0x1805086ec: shr rbx, 0x20
    rbx = t22;

    // 0x1805086f0: shr rbx, cl
    rbx = t23;

    // 0x1805086f3: xor rbx, r11
    rbx = t24;

    // 0x1805086f6: imul rbx, r10
    rbx = t25;

    // 0x1805086fa: xor rbx, rdi
    rbx = t26;

    // 0x180508707: xor r10, rbx
    r10 = t27;

    // 0x180508714: xor rdx, r11
    rdx = t28;

    // 0x180508717: imul rdx, r11
    rdx = t29;

    // 0x18050871b: mov rcx, rdx
    rcx = v3165;

    // 0x18050871e: shr rcx, 0x3c
    rcx = t30;

    // 0x180508722: mov rbx, rdx
    rbx = v3165;

    // 0x180508725: shr rbx, 0x20
    rbx = t31;

    // 0x180508729: shr rbx, cl
    rbx = t32;

    // 0x18050872c: or r10, r9
    r10 = t33;

    // 0x18050872f: xor rbx, rdx
    rbx = t34;

    // 0x180508732: imul rbx, r11
    rbx = t35;

    // 0x180508736: xor rbx, rdi
    rbx = t36;

    // 0x180508743: xor rcx, rbx
    rcx = t37;

    // 0x18050874e: or rcx, r10
    rcx = t38;

    // 0x180508751: setne cl
    rcx = t39;

    // 0x180508754: mov edx, r13d
    rdx = t40;

    // 0x180508757: shr edx, 0x1a
    rdx = t41;

    // 0x18050875a: mov edi, r13d
    rdi = t42;

    // 0x18050875d: shr edi, 0xd
    rdi = t43;

    // 0x180508766: mov ebx, edi
    rbx = t43;

    // 0x180508768: and ebx, r11d
    rbx = t44;

    // 0x18050876b: mov r9d, r13d
    r9 = t45;

    // 0x18050876e: and r9d, r11d
    r9 = t46;

    // 0x180508771: lea r10d, [r13 + 1]
    r10 = t47;

    // 0x180508779: and r10d, r11d
    r10 = t48;

    // 0x180508780: adc di, 0
    rdi = t49;

    // 0x180508784: add edi, 0x1ffc
    rdi = t50;

    // 0x18050878a: and edi, r11d
    rdi = t51;

    // 0x180508790: adc dl, 0xff
    rdx = t52;

    // 0x180508793: and dl, 0x20
    rdx = t53;

    // 0x180508796: shr dl, 5
    rdx = t54;

    // 0x180508799: mov edi, r13d
    rdi = t55;

    // 0x18050879c: shr edi, 0x1f
    rdi = t56;

    // 0x18050879f: mov ebx, edi
    rbx = t56;

    // 0x1805087a1: xor bl, dl
    rbx = t57;

    // 0x1805087a3: and bl, dil
    rbx = t58;

    // 0x1805087a6: xor bl, dl
    rbx = t59;

    // 0x1805087a8: xor bl, 1
    rbx = t60;

    // 0x1805087ab: and bl, cl
    rbx = t61;

    // 0x1805087ad: mov ecx, edi
    rcx = t56;

    // 0x1805087af: xor cl, bl
    rcx = t62;

    // 0x1805087b1: and cl, dil
    rcx = t63;

    // 0x1805087c4: xor cl, bl
    rcx = t64;

    // 0x1805087c6: movzx ecx, cl
    rcx = t65;

    // 0x1805087cd: imul rsi, rcx
    rsi = t66;

    // 0x1805087d1: add rdx, rsi
    rdx = t67;

    // 0x1805087d4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805087df: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805087e8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1805087f1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180508809: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180508815: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180508824: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180508833: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180508842: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18050889e: mov rcx, rdx
    rcx = v3734;

    // 0x1805088ac: mov r13, rcx
    r13 = v3741;

    // 0x1805088b6: mov r9, rsi
    r9 = v3671;

    // 0x1805088c0: mov r8, rdx
    r8 = v3743;

    // 0x1805089f3: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3671;

    // 0x180508a01: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3741;

    // 0x180508a0d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3743;

    // 0x180508a25: mov r12, qword ptr [rbp - 0x28]
    r12 = v3865;

    // 0x180508a97: mov rdx, qword ptr [rbp - 8]
    rdx = v4130;

    // 0x180508ce4: mov r10, rdx
    r10 = v5458;

    // 0x180508d72: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3628;

    // 0x180508d9c: add r12, r11
    r12 = v5711;

    // 0x180508d9f: mov r15, qword ptr [rbp - 0x30]
    r15 = v3473;

    // 0x180508da3: imul r12, r15
    r12 = t68;

    // 0x180508da7: add r12, rax
    r12 = t69;

    // 0x180508daa: mov r14, qword ptr [rbp - 0x70]
    r14 = v2837;

    // 0x180508db2: mov rax, qword ptr [rbp - 0x90]
    rax = v3643;

    // 0x180508dc2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2959;

    // 0x180508dc6: lea edx, [rax + rcx]
    rdx = t70;

    // 0x180508dc9: and edx, esi
    rdx = t71;

    // 0x180508dcb: mov r8, rax
    r8 = v5741;

    // 0x180508dce: mov r10, rax
    r10 = v5741;

    // 0x180508de0: mov esi, ecx
    rsi = t72;

    // 0x180508de2: shr esi, 0x18
    rsi = t73;

    // 0x180508de9: seta al
    rax = t74;

    // 0x180508dec: add esi, eax
    rsi = t75;

    // 0x180508dee: add r8d, esi
    r8 = t75;

    // 0x180508df1: mov edi, r8d
    rdi = t75;

    // 0x180508df4: shl r8, 0x18
    r8 = t76;

    // 0x180508df8: or rdx, r8
    rdx = t77;

    // 0x180508dfb: and edi, ebx
    rdi = t78;

    // 0x180508dfd: mov r8, r10
    r8 = v5769;

    // 0x180508e0a: seta r10b
    r10 = t79;

    // 0x180508e12: sete dil
    rdi = t80;

    // 0x180508e16: and edi, eax
    rdi = t81;

    // 0x180508e18: or edi, r10d
    rdi = t82;

    // 0x180508e1b: add edi, r8d
    rdi = t82;

    // 0x180508e1e: shl rdi, 0x30
    rdi = t83;

    // 0x180508e2c: and rdx, rax
    rdx = t84;

    // 0x180508e2f: or rdx, rdi
    rdx = t85;

    // 0x180508e32: mov rax, r11
    rax = v5711;

    // 0x180508e35: sub rax, rdx
    rax = t86;

    // 0x180508e38: sub rdx, r13
    rdx = t87;

    // 0x180508e3b: imul rax, r15
    rax = t88;

    // 0x180508e3f: add rax, rdx
    rax = t89;

    // 0x180508e42: mov edx, ecx
    rdx = t90;

    // 0x180508e44: or dl, 3
    rdx = t91;

    // 0x180508e47: add cl, 3
    rcx = t92;

    // 0x180508e4a: mov edi, ecx
    rdi = t93;

    // 0x180508e4c: sub cl, dl
    rcx = t94;

    // 0x180508e4e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3656;

    // 0x180508e52: mov r11, qword ptr [rbp - 8]
    r11 = v5662;

    // 0x180508e6a: and dil, 7
    rdi = t95;

    // 0x180508e6e: mov ebx, ecx
    rbx = t96;

    // 0x180508e70: and bl, 7
    rbx = t97;

    // 0x180508e73: shl cl, 3
    rcx = t98;

    // 0x180508e7a: setb dl
    rdx = t99;

    // 0x180508e80: sbb dl, 0
    rdx = t100;

    // 0x180508e83: shl dl, 6
    rdx = t101;

    // 0x180508e86: and cl, 0x38
    rcx = t102;

    // 0x180508e89: or cl, dl
    rcx = t103;

    // 0x180508e8b: mov rbx, r11
    rbx = v6008;

    // 0x180508e8e: shr ebx, cl
    rbx = t104;

    // 0x180508e90: mov ecx, ebx
    rcx = t104;

    // 0x180508e92: and cl, r8b
    rcx = t105;

    // 0x180508e95: lea r9d, [rbx + r8]
    r9 = t106;

    // 0x180508e99: mov r13, r8
    r13 = v6017;

    // 0x180508e9c: mov r14d, r9d
    r14 = t106;

    // 0x180508e9f: lea edx, [rcx + rcx]
    rdx = t107;

    // 0x180508ea2: sub r9b, dl
    r9 = t108;

    // 0x180508ea5: and r14b, 7
    r14 = t109;

    // 0x180508eb0: mov r8d, ebx
    r8 = t104;

    // 0x180508eb7: shr r8d, 3
    r8 = t110;

    // 0x180508ebb: lea edx, [r8 + r10]
    rdx = t111;

    // 0x180508ec3: mov edi, ecx
    rdi = t112;

    // 0x180508ec5: shr dil, 2
    rdi = t113;

    // 0x180508ecc: seta r11b
    r11 = t114;

    // 0x180508ed0: and r9b, 7
    r9 = t115;

    // 0x180508ed7: seta sil
    rsi = t116;

    // 0x180508edb: add dl, r11b
    rdx = t117;

    // 0x180508ede: mov r15d, edx
    r15 = t118;

    // 0x180508ee1: sub dl, dil
    rdx = t119;

    // 0x180508ee4: sub dl, sil
    rdx = t120;

    // 0x180508ee7: mov r12d, edx
    r12 = t121;

    // 0x180508eea: shl dl, 3
    rdx = t122;

    // 0x180508eed: or dl, r9b
    rdx = t123;

    // 0x180508ef0: and r15b, 7
    r15 = t124;

    // 0x180508ef4: and r12b, 7
    r12 = t125;

    // 0x180508eff: mov r9d, ebx
    r9 = t104;

    // 0x180508f02: shr r9b, 6
    r9 = t126;

    // 0x180508f06: shr cl, 5
    rcx = t127;

    // 0x180508f0c: seta r10b
    r10 = t128;

    // 0x180508f10: add r8b, r11b
    r8 = t129;

    // 0x180508f17: sete r8b
    r8 = t130;

    // 0x180508f1b: and r8b, r11b
    r8 = t131;

    // 0x180508f1e: or r8b, r10b
    r8 = t132;

    // 0x180508f24: seta r10b
    r10 = t133;

    // 0x180508f28: add dil, sil
    rdi = t134;

    // 0x180508f2b: neg dil
    rdi = t135;

    // 0x180508f32: sete dil
    rdi = t136;

    // 0x180508f36: and dil, sil
    rdi = t137;

    // 0x180508f39: or dil, r10b
    rdi = t138;

    // 0x180508f3c: add dil, cl
    rdi = t139;

    // 0x180508f3f: add r9b, r14b
    r9 = t126;

    // 0x180508f42: add r9b, r8b
    r9 = t140;

    // 0x180508f45: sub r9b, dil
    r9 = t141;

    // 0x180508f48: shl r9b, 6
    r9 = t142;

    // 0x180508f4c: and dl, 0x3f
    rdx = t143;

    // 0x180508f4f: or dl, r9b
    rdx = t144;

    // 0x180508f5d: mov r10, qword ptr [rbp - 0x18]
    r10 = v3656;

    // 0x180508f61: mov eax, dword ptr [r10 + r9]
    rax = t145;

    // 0x180508f65: mov ecx, eax
    rcx = t145;

    // 0x180508f67: and ecx, r13d
    rcx = t146;

    // 0x180508f6a: add ecx, ecx
    rcx = t147;

    // 0x180508f6c: lea esi, [rax + r13]
    rsi = t148;

    // 0x180508f77: mov edi, esi
    rdi = t148;

    // 0x180508f79: sub esi, ecx
    rsi = t149;

    // 0x180508f80: and edi, ecx
    rdi = t150;

    // 0x180508f82: and esi, ecx
    rsi = t151;

    // 0x180508f89: mov ecx, eax
    rcx = t145;

    // 0x180508f8b: shr ecx, 0xd
    rcx = t152;

    // 0x180508f94: seta dl
    rdx = t153;

    // 0x180508f97: add ecx, edx
    rcx = t154;

    // 0x180508f99: mov r8d, ecx
    r8 = t154;

    // 0x180508f9c: and r8d, ebx
    r8 = t155;

    // 0x180508fa2: sbb cx, 0
    rcx = t156;

    // 0x180508fa6: mov edi, ecx
    rdi = t157;

    // 0x180508fa8: shl ecx, 0xd
    rcx = t158;

    // 0x180508fab: or ecx, esi
    rcx = t159;

    // 0x180508fad: and edi, ebx
    rdi = t160;

    // 0x180508faf: shr eax, 0x1a
    rax = t161;

    // 0x180508fb5: sete sil
    rsi = t162;

    // 0x180508fb9: and dl, sil
    rdx = t163;

    // 0x180508fbc: add dl, al
    rdx = t164;

    // 0x180508fc2: sbb dl, 0
    rdx = t165;

    // 0x180508fc5: movzx eax, dl
    rax = t166;

    // 0x180508fc8: shl eax, 0x1a
    rax = t167;

    // 0x180508fd1: and ecx, r14d
    rcx = t168;

    // 0x180508fd4: or ecx, eax
    rcx = t169;

    // 0x180508fe4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2818;

    // 0x180508fee: mov r11, qword ptr [rbp - 0x48]
    r11 = v2916;

    // 0x180508ff2: mov rcx, r11
    rcx = v6710;

    // 0x180509016: mov r10, qword ptr [rbp - 0x30]
    r10 = v3473;

    // 0x18050901a: imul rdx, r10
    rdx = t170;

    // 0x18050901e: add rcx, rdx
    rcx = t171;

    // 0x180509021: mov r15, qword ptr [rbp - 0x70]
    r15 = v2837;

    // 0x180509029: mov edx, dword ptr [rcx + r9]
    rdx = t169;

    // 0x18050902d: lea esi, [rdx + 1]
    rsi = t172;

    // 0x180509030: mov edi, esi
    rdi = t172;

    // 0x180509032: and edi, ebx
    rdi = t173;

    // 0x180509034: mov eax, edx
    rax = t169;

    // 0x180509036: shr eax, 0xd
    rax = t174;

    // 0x18050903d: adc ax, 0
    rax = t175;

    // 0x180509041: or esi, eax
    rsi = t176;

    // 0x180509043: shl eax, 0xd
    rax = t177;

    // 0x180509046: or eax, edi
    rax = t178;

    // 0x180509048: and esi, ebx
    rsi = t179;

    // 0x18050904a: shr edx, 0x1a
    rdx = t180;

    // 0x180509051: adc dl, 0
    rdx = t181;

    // 0x180509054: and eax, r14d
    rax = t182;

    // 0x180509057: movzx edx, dl
    rdx = t183;

    // 0x18050905a: shl edx, 0x1a
    rdx = t184;

    // 0x18050905d: or eax, edx
    rax = t185;

    // 0x18050906a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2841;

    // 0x18050906e: mov rax, r11
    rax = v6710;

    // 0x18050908b: imul rax, qword ptr [rbp - 0x60]
    rax = t186;

    // 0x180509090: mov edx, r10d
    rdx = t65;

    // 0x180509093: mov r14, r10
    r14 = v6750;

    // 0x180509096: or dl, al
    rdx = t187;

    // 0x180509098: mov r11, rax
    r11 = v6937;

    // 0x18050909f: movzx edx, dl
    rdx = t188;

    // 0x1805090a2: and edx, 1
    rdx = t189;

    // 0x1805090a5: imul rdx, rcx
    rdx = t190;

    // 0x1805090b6: mov rax, rsi
    rax = v6913;

    // 0x1805090c9: add rsi, rdx
    rsi = t191;

    // 0x1805090d7: add rcx, rsi
    rcx = v7022;

    // 0x1805090ef: mov rcx, rbx
    rcx = v7042;

    // 0x1805090f5: mov rax, qword ptr [rbp - 0x58]
    rax = v3511;

    // 0x1805090f9: lea r8d, [rax + 4]
    r8 = t192;

    // 0x180509102: and r8d, edx
    r8 = t193;

    // 0x180509105: mov rdx, rax
    rdx = v7054;

    // 0x180509108: shr rdx, 0x18
    rdx = t194;

    // 0x180509112: setb sil
    rsi = t195;

    // 0x180509116: add edx, esi
    rdx = t196;

    // 0x180509118: mov rdi, rdx
    rdi = v7096;

    // 0x18050911b: shl rdi, 0x18
    rdi = t197;

    // 0x18050911f: or r8, rdi
    r8 = t198;

    // 0x180509122: shr rax, 0x30
    rax = t199;

    // 0x18050912e: sete dil
    rdi = t200;

    // 0x180509132: and edi, esi
    rdi = t201;

    // 0x180509134: add edi, eax
    rdi = t202;

    // 0x180509136: shl rdi, 0x30
    rdi = t203;

    // 0x180509144: and r8, rax
    r8 = t204;

    // 0x180509147: sub r8, rbx
    r8 = t205;

    // 0x18050914a: add r8, rdi
    r8 = t206;

    // 0x18050914d: mov rax, qword ptr [rbp - 0x40]
    rax = v3563;

    // 0x180509171: mov edx, r11d
    rdx = t207;

    // 0x180509174: not dl
    rdx = t208;

    // 0x180509176: or dl, r14b
    rdx = t209;

    // 0x180509179: movzx edx, dl
    rdx = t210;

    // 0x18050917c: and edx, 1
    rdx = t211;

    // 0x18050917f: imul r8, rdx
    r8 = t212;

    // 0x180509183: imul rsi, rdx
    rsi = t213;

    // 0x180509187: add r8, rcx
    r8 = t214;

    // 0x18050918a: mov rbx, r8
    rbx = v7261;

    // 0x18050918d: add rsi, rcx
    rsi = t215;

    // 0x180509190: mov r11, rsi
    r11 = v7271;

    // 0x18050919d: mov rdi, r13
    rdi = v7040;

    // 0x1805091a0: xor rdi, rdx
    rdi = v7281;

    // 0x1805091a7: mov rcx, rdi
    rcx = v7292;

    // 0x1805091ae: mov rsi, rdi
    rsi = v7292;

    // 0x1805091c2: mov r9, r13
    r9 = v7040;

    // 0x1805091c5: xor r9, r8
    r9 = v7321;

    // 0x1805091cc: mov rcx, r9
    rcx = v7332;

    // 0x1805091d3: mov r10, r9
    r10 = v7332;

    // 0x1805091da: shr r10, cl
    r10 = v7347;

    // 0x180509205: mov r8, r13
    r8 = v7040;

    // 0x180509208: xor r8, rdi
    r8 = v7400;

    // 0x18050920f: mov rcx, r8
    rcx = v7411;

    // 0x180509216: mov r9, r8
    r9 = v7411;

    // 0x18050921d: shr r9, cl
    r9 = v7426;

    // 0x18050923d: mov r14, r15
    r14 = v6764;

    // 0x180509263: mov r9, r13
    r9 = v7040;

    // 0x180509266: xor r9, rdi
    r9 = v7519;

    // 0x18050926d: mov rcx, r9
    rcx = v7530;

    // 0x180509274: mov r10, r9
    r10 = v7530;

    // 0x1805092a3: or rcx, r8
    rcx = v7499;

    // 0x1805092b4: mov r9, r13
    r9 = v7040;

    // 0x1805092b7: xor r9, r8
    r9 = v7622;

    // 0x1805092be: mov rcx, r9
    rcx = v7633;

    // 0x1805092c5: mov r10, r9
    r10 = v7633;

    // 0x1805092f9: mov rbx, rcx
    rbx = v7714;

    // 0x18050930d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3615;

    // 0x180509314: mov r8, r11
    r8 = v7736;

    // 0x180509317: xor r8, rdi
    r8 = v7734;

    // 0x18050931e: mov rcx, r8
    rcx = v7747;

    // 0x180509325: mov rsi, r8
    rsi = v7747;

    // 0x18050933c: mov r10, r11
    r10 = v7736;

    // 0x18050933f: xor r10, r9
    r10 = v7783;

    // 0x180509346: mov rcx, r10
    rcx = v7794;

    // 0x18050934d: mov r8, r10
    r8 = v7794;

    // 0x18050936f: mov r9, r11
    r9 = v7736;

    // 0x180509372: xor r9, rdi
    r9 = v7845;

    // 0x180509379: mov rcx, r9
    rcx = v7856;

    // 0x180509380: mov r10, r9
    r10 = v7856;

    // 0x1805093ae: imul rdx, rbx
    rdx = v7392;

    // 0x1805093c5: mov r9, r11
    r9 = v7736;

    // 0x1805093c8: xor r9, r8
    r9 = v7941;

    // 0x1805093cf: mov rcx, r9
    rcx = v7952;

    // 0x1805093d6: mov r10, r9
    r10 = v7952;

    // 0x180509401: mov r9, rcx
    r9 = v8013;

    // 0x180509412: mov r8, r11
    r8 = v7736;

    // 0x180509415: xor r8, rdi
    r8 = v8033;

    // 0x18050941c: mov rcx, r8
    rcx = v8044;

    // 0x180509423: mov r10, r8
    r10 = v8044;

    // 0x18050943e: mov rcx, r10
    rcx = v8084;

    // 0x180509455: add rax, rdx
    rax = v7921;

    // 0x180509458: mov r11, rax
    r11 = v8126;

    // 0x180509465: mov r8, r13
    r8 = v7040;

    // 0x180509468: xor r8, rsi
    r8 = v8136;

    // 0x18050946f: mov rcx, r8
    rcx = v8147;

    // 0x180509476: mov rdx, r8
    rdx = v8147;

    // 0x18050948a: mov r10, r13
    r10 = v7040;

    // 0x18050948d: xor r10, r9
    r10 = v8176;

    // 0x180509494: mov rcx, r10
    rcx = v8187;

    // 0x18050949b: mov rdi, r10
    rdi = v8187;

    // 0x1805094cd: mov rax, r13
    rax = v7040;

    // 0x1805094d0: mov rsi, r13
    rsi = v7040;

    // 0x1805094d3: xor rsi, rdx
    rsi = v8254;

    // 0x1805094da: mov rcx, rsi
    rcx = v8267;

    // 0x1805094e1: mov r9, rsi
    r9 = v8267;

    // 0x180509516: mov rsi, r9
    rsi = v8343;

    // 0x180509519: mov r12, r9
    r12 = v8343;

    // 0x180509523: or rcx, r8
    rcx = v8247;

    // 0x180509533: mov r9, r13
    r9 = v7040;

    // 0x18050953a: xor r9, r8
    r9 = v8370;

    // 0x180509541: mov rcx, r9
    rcx = v8392;

    // 0x180509548: mov r10, r9
    r10 = v8392;

    // 0x18050955c: mov rdx, r15
    rdx = v6764;

    // 0x18050957f: mov r13, r8
    r13 = v8464;

    // 0x180509590: mov r10, rax
    r10 = v8256;

    // 0x180509593: xor r10, r8
    r10 = v8484;

    // 0x18050959a: mov rcx, r10
    rcx = v8495;

    // 0x1805095a1: mov r9, r10
    r9 = v8495;

    // 0x1805095b8: mov rax, r11
    rax = v8134;

    // 0x1805095bf: sub r9, rsi
    r9 = v8542;

    // 0x1805095e6: mov rbx, r8
    rbx = v8586;

    // 0x1805095e9: xor rbx, r11
    rbx = v8590;

    // 0x1805095f0: mov rcx, rbx
    rcx = v8601;

    // 0x1805095f7: mov r10, rbx
    r10 = v8601;

    // 0x18050961f: mov rbx, r8
    rbx = v8586;

    // 0x180509622: xor rbx, r11
    rbx = v8651;

    // 0x180509629: mov rcx, rbx
    rcx = v8662;

    // 0x180509630: mov r9, rbx
    r9 = v8662;

    // 0x18050964e: mov r14, r8
    r14 = v8586;

    // 0x180509651: xor r14, rbx
    r14 = v8709;

    // 0x180509658: mov rcx, r14
    rcx = v8720;

    // 0x18050965f: mov r11, r14
    r11 = v8720;

    // 0x18050968a: xor r8, r10
    r8 = v8776;

    // 0x180509691: mov rcx, r8
    rcx = v8785;

    // 0x180509698: mov rbx, r8
    rbx = v8785;

    // 0x1805096dd: lea r11, [r8 + rax]
    r11 = v8550;

    // 0x1805096ff: add r11, r9
    r11 = v8883;

    // 0x180509702: mov r8, r12
    r8 = v8347;

    // 0x180509712: mov rax, qword ptr [rbp - 0x90]
    rax = v3643;

    // 0x180509719: mov r14, rax
    r14 = v8941;

    // 0x18050971c: xor r14, r11
    r14 = v8939;

    // 0x180509723: mov rcx, r14
    rcx = v8952;

    // 0x18050972a: mov r10, r14
    r10 = v8952;

    // 0x18050973e: mov r12, rax
    r12 = v8941;

    // 0x180509741: xor r12, r15
    r12 = v8981;

    // 0x180509748: mov rcx, r12
    rcx = v8992;

    // 0x18050974f: mov r13, r12
    r13 = v8992;

    // 0x180509756: shr r13, cl
    r13 = v9007;

    // 0x180509767: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3473;

    // 0x18050976b: or bl, sil
    rbx = t216;

    // 0x18050976e: movzx ecx, bl
    rcx = t217;

    // 0x180509798: mov r14, rax
    r14 = v8941;

    // 0x18050979b: xor r14, r11
    r14 = v9096;

    // 0x1805097a2: mov rcx, r14
    rcx = v9107;

    // 0x1805097a9: mov r15, r14
    r15 = v9107;

    // 0x1805097d8: mov r15, rax
    r15 = v8941;

    // 0x1805097db: xor r15, r14
    r15 = v9166;

    // 0x1805097e2: mov rcx, r15
    rcx = v9177;

    // 0x1805097e9: mov r12, r15
    r12 = v9177;

    // 0x180509811: and sil, dl
    rsi = t218;

    // 0x180509814: and sil, bl
    rsi = t218;

    // 0x180509817: and sil, r11b
    rsi = t218;

    // 0x180509821: mov r15, r14
    r15 = v9266;

    // 0x18050982e: xor rax, r11
    rax = v9275;

    // 0x180509835: mov rcx, rax
    rcx = v9284;

    // 0x18050983c: mov r14, rax
    r14 = v9284;

    // 0x180509850: mov rax, qword ptr [rbp - 0x78]
    rax = v8134;

    // 0x180509857: sub r14, qword ptr [rbp - 0xa0]
    r14 = v9333;

    // 0x18050985e: sub r14, rdi
    r14 = v9341;

    // 0x180509861: sub r14, r9
    r14 = v9349;

    // 0x180509864: sub r14, r8
    r14 = v9357;

    // 0x18050987b: add rax, qword ptr [rbp - 0xa8]
    rax = v9383;

    // 0x180509882: add rax, r9
    rax = v9391;

    // 0x180509885: add rax, r8
    rax = v9399;

    // 0x180509890: add rax, rcx
    rax = v9407;

    // 0x1805098a1: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6888;

    // 0x1805098a8: imul rsi, rdx
    rsi = t219;

    // 0x1805098ac: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2792;

    // 0x1805098b3: sub rsi, rdi
    rsi = t220;

    // 0x1805098b6: mov r14, qword ptr [rbp - 0x40]
    r14 = v8325;

    // 0x1805098c8: imul rcx, rdx
    rcx = t221;

    // 0x1805098cc: lea rax, [rsi + rdi]
    rax = v9457;

    // 0x1805098d0: sub rdx, rax
    rdx = t222;

    // 0x1805098d8: add rax, rdx
    rax = v9479;

    // 0x1805098db: add rdx, rsi
    rdx = v9469;

    // 0x1805098de: sub rcx, rdx
    rcx = v9475;

    // 0x1805098e1: sub rcx, rdi
    rcx = t223;

    // 0x1805098ee: imul rsi, rdi
    rsi = t224;

    // 0x1805098fc: imul rdi, r8
    rdi = t225;

    // 0x180509900: sub rsi, rdx
    rsi = v9527;

    // 0x180509903: sub rdi, rdx
    rdi = v9533;

    // 0x180509906: mov rdx, rdi
    rdx = v9545;

    // 0x18050990e: add rax, rcx
    rax = v9493;

    // 0x180509911: sub rsi, rcx
    rsi = v9537;

    // 0x180509914: sub rdx, rcx
    rdx = v9553;

    // 0x18050991c: add rax, rsi
    rax = v9559;

    // 0x18050991f: sub rdx, rsi
    rdx = v9575;

    // 0x180509926: add rdx, rax
    rdx = v9587;

    // 0x18050993a: mov r9, qword ptr [rbp - 0x28]
    r9 = v7040;

    // 0x18050993e: mov rsi, r9
    rsi = v9628;

    // 0x180509941: xor rsi, rax
    rsi = v9626;

    // 0x180509948: mov rcx, rsi
    rcx = v9639;

    // 0x18050994f: mov rdx, rsi
    rdx = v9639;

    // 0x180509963: mov r8, r9
    r8 = v9628;

    // 0x180509966: mov r13, r9
    r13 = v9628;

    // 0x180509969: xor r8, rdi
    r8 = v9668;

    // 0x180509970: mov rcx, r8
    rcx = v9681;

    // 0x180509977: mov r9, r8
    r9 = v9681;

    // 0x1805099b5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3602;

    // 0x1805099bc: and ecx, r15d
    rcx = t226;

    // 0x1805099bf: add ecx, ecx
    rcx = t227;

    // 0x1805099c1: lea esi, [rax + r15]
    rsi = t228;

    // 0x1805099c5: mov r8d, esi
    r8 = t228;

    // 0x1805099c8: sub esi, ecx
    rsi = t229;

    // 0x1805099ca: mov r12, rsi
    r12 = v9796;

    // 0x1805099cd: mov rcx, r15
    rcx = v9771;

    // 0x1805099d0: shr rcx, 0x1c
    rcx = t230;

    // 0x1805099d4: mov rdx, rax
    rdx = v9761;

    // 0x1805099db: and ecx, edx
    rcx = t231;

    // 0x1805099e6: and r8d, edx
    r8 = t232;

    // 0x1805099e9: and r12d, edx
    r12 = t233;

    // 0x1805099ec: mov rdi, r15
    rdi = v9771;

    // 0x1805099ef: shr rdi, 0x1d
    rdi = t234;

    // 0x1805099f3: mov r9, rax
    r9 = v9761;

    // 0x1805099ff: add r9d, edi
    r9 = t235;

    // 0x180509a07: seta dl
    rdx = t236;

    // 0x180509a0f: seta sil
    rsi = t237;

    // 0x180509a13: add r9d, edx
    r9 = t238;

    // 0x180509a16: mov r8d, r9d
    r8 = t238;

    // 0x180509a19: sub r9d, ecx
    r9 = t239;

    // 0x180509a1c: sub r9d, esi
    r9 = t240;

    // 0x180509a1f: mov r11d, r9d
    r11 = t240;

    // 0x180509a22: shl r9, 0x1d
    r9 = t241;

    // 0x180509a26: or r12, r9
    r12 = t242;

    // 0x180509a29: mov r10, r15
    r10 = v9771;

    // 0x180509a2c: shr r10, 0x39
    r10 = t243;

    // 0x180509a30: mov r9, rax
    r9 = v9761;

    // 0x180509a37: and r10d, eax
    r10 = t244;

    // 0x180509a3f: and r8d, eax
    r8 = t245;

    // 0x180509a42: and r11d, eax
    r11 = t246;

    // 0x180509a45: mov rax, r15
    rax = v9771;

    // 0x180509a48: shr rax, 0x3a
    rax = t247;

    // 0x180509a53: seta bl
    rbx = t248;

    // 0x180509a56: add edi, edx
    rdi = t249;

    // 0x180509a5e: sete dil
    rdi = t250;

    // 0x180509a62: and dl, dil
    rdx = t251;

    // 0x180509a65: or dl, bl
    rdx = t252;

    // 0x180509a6a: seta bl
    rbx = t253;

    // 0x180509a6d: add ecx, esi
    rcx = t254;

    // 0x180509a6f: neg ecx
    rcx = t255;

    // 0x180509a77: sete cl
    rcx = t256;

    // 0x180509a7a: and sil, cl
    rsi = t257;

    // 0x180509a7d: or sil, bl
    rsi = t258;

    // 0x180509a80: add sil, r10b
    rsi = t259;

    // 0x180509a83: add r9b, al
    r9 = t260;

    // 0x180509a86: add r9b, dl
    r9 = t261;

    // 0x180509a89: sub r9b, sil
    r9 = t262;

    // 0x180509a8c: movzx eax, r9b
    rax = t263;

    // 0x180509a90: shl rax, 0x3a
    rax = t264;

    // 0x180509a9e: and r12, rcx
    r12 = t265;

    // 0x180509aa1: or r12, rax
    r12 = t266;

    // 0x180509aa4: mov r9, r12
    r9 = v10179;

    // 0x180509aa7: mov r8, qword ptr [rbp - 0x38]
    r8 = v7506;

    // 0x180509aab: or r8, qword ptr [rbp - 0xb8]
    r8 = v7593;

    // 0x180509ac0: mov rsi, r13
    rsi = v9672;

    // 0x180509ac3: mov rdx, r13
    rdx = v9672;

    // 0x180509ac6: xor rdx, rdi
    rdx = v10208;

    // 0x180509acd: mov rcx, rdx
    rcx = v10221;

    // 0x180509ad4: mov rax, rdx
    rax = v10221;

    // 0x180509ae8: xor rsi, r10
    rsi = v10250;

    // 0x180509aef: mov rcx, rsi
    rcx = v10259;

    // 0x180509af6: mov r11, rsi
    r11 = v10259;

    // 0x180509b35: and eax, r15d
    rax = t267;

    // 0x180509b38: add eax, eax
    rax = t268;

    // 0x180509b3a: lea r12d, [r11 + r15]
    r12 = t269;

    // 0x180509b3e: mov edi, r12d
    rdi = t269;

    // 0x180509b41: sub r12d, eax
    r12 = t270;

    // 0x180509b44: mov rax, qword ptr [rbp - 0x58]
    rax = v8013;

    // 0x180509b48: or rax, r14
    rax = v9467;

    // 0x180509b52: mov r14, rax
    r14 = v10382;

    // 0x180509b55: or r14, qword ptr [rbp - 0x50]
    r14 = v7697;

    // 0x180509b59: or r14, r8
    r14 = v10190;

    // 0x180509b5c: mov rax, qword ptr [rbp - 0x10]
    rax = v3524;

    // 0x180509b60: sub rax, r9
    rax = t271;

    // 0x180509b6b: add r9, r14
    r9 = v10186;

    // 0x180509b75: mov ecx, r15d
    rcx = t272;

    // 0x180509b7d: and ecx, eax
    rcx = t273;

    // 0x180509b8a: and edi, eax
    rdi = t274;

    // 0x180509b8c: and r12d, eax
    r12 = t275;

    // 0x180509b8f: mov r9, r15
    r9 = v9771;

    // 0x180509b92: shr r9, 0x18
    r9 = t276;

    // 0x180509b96: mov ecx, r9d
    rcx = t277;

    // 0x180509b99: and ecx, eax
    rcx = t278;

    // 0x180509ba1: mov r8, r11
    r8 = v10339;

    // 0x180509bae: add r8d, r9d
    r8 = t279;

    // 0x180509bb1: mov rcx, r15
    rcx = v9771;

    // 0x180509bb4: mov rdx, r15
    rdx = v9771;

    // 0x180509bb7: shr rcx, 0x17
    rcx = t280;

    // 0x180509bc2: mov rsi, r11
    rsi = v10339;

    // 0x180509bc9: and esi, ecx
    rsi = t281;

    // 0x180509bcf: seta cl
    rcx = t282;

    // 0x180509bd7: seta bl
    rbx = t283;

    // 0x180509bda: add r8d, ecx
    r8 = t284;

    // 0x180509bdd: mov edi, r8d
    rdi = t284;

    // 0x180509be0: sub r8d, esi
    r8 = t285;

    // 0x180509be3: sub r8d, ebx
    r8 = t286;

    // 0x180509be6: mov r15d, r8d
    r15 = t286;

    // 0x180509be9: shl r8, 0x18
    r8 = t287;

    // 0x180509bed: or r12, r8
    r12 = t288;

    // 0x180509bf0: and edi, eax
    rdi = t289;

    // 0x180509bf2: and r15d, eax
    r15 = t290;

    // 0x180509bf5: mov rax, rdx
    rax = v10561;

    // 0x180509bf8: shr rax, 0x30
    rax = t291;

    // 0x180509c00: mov r8, r11
    r8 = v10339;

    // 0x180509c07: mov rax, rdx
    rax = v10561;

    // 0x180509c0a: shr rax, 0x2f
    rax = t292;

    // 0x180509c19: and r11d, eax
    r11 = t293;

    // 0x180509c21: seta al
    rax = t294;

    // 0x180509c24: lea edx, [rcx + r9]
    rdx = t295;

    // 0x180509c31: sete r10b
    r10 = t296;

    // 0x180509c35: and r10d, ecx
    r10 = t297;

    // 0x180509c38: or r10d, eax
    r10 = t298;

    // 0x180509c40: seta al
    rax = t299;

    // 0x180509c43: add esi, ebx
    rsi = t300;

    // 0x180509c45: neg esi
    rsi = t301;

    // 0x180509c4f: sete cl
    rcx = t302;

    // 0x180509c52: and ecx, ebx
    rcx = t303;

    // 0x180509c54: or ecx, eax
    rcx = t304;

    // 0x180509c56: add ecx, r11d
    rcx = t305;

    // 0x180509c59: add r8d, dword ptr [rbp - 0x70]
    r8 = t306;

    // 0x180509c5d: add r8d, r10d
    r8 = t307;

    // 0x180509c60: sub r8d, ecx
    r8 = t308;

    // 0x180509c63: shl r8, 0x30
    r8 = t309;

    // 0x180509c71: and r12, r15
    r12 = t310;

    // 0x180509c74: mov r10, qword ptr [rbp - 0x130]
    r10 = v10441;

    // 0x180509c7b: sub r12, r10
    r12 = t311;

    // 0x180509c7e: add r12, r8
    r12 = t312;

    // 0x180509c86: add r14, r12
    r14 = v10946;

    // 0x180509c89: mov r15, qword ptr [rbp - 0x10]
    r15 = v10418;

    // 0x180509c8d: sub r15, r14
    r15 = v10958;

    // 0x180509c90: mov rax, qword ptr [rbp - 0x48]
    rax = v9055;

    // 0x180509c94: or rax, qword ptr [rbp - 0x18]
    rax = v8895;

    // 0x180509c98: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3643;

    // 0x180509c9f: mov rsi, rdi
    rsi = v10977;

    // 0x180509cac: xor rsi, r11
    rsi = v10981;

    // 0x180509cb3: mov rcx, rsi
    rcx = v10990;

    // 0x180509cba: mov rdx, rsi
    rdx = v10990;

    // 0x180509cc8: mov rbx, r15
    rbx = v11019;

    // 0x180509ccf: mov rax, rdi
    rax = v10977;

    // 0x180509cdc: xor rax, r8
    rax = v11038;

    // 0x180509ce3: mov rcx, rax
    rcx = v11047;

    // 0x180509cea: mov rdi, rax
    rdi = v11047;

    // 0x180509d1f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3602;

    // 0x180509d26: and eax, ecx
    rax = t313;

    // 0x180509d28: add ecx, r13d
    rcx = t314;

    // 0x180509d2b: add eax, eax
    rax = t315;

    // 0x180509d2d: mov esi, ecx
    rsi = t314;

    // 0x180509d2f: sub ecx, eax
    rcx = t316;

    // 0x180509d31: mov r8, r13
    r8 = v11125;

    // 0x180509d38: and r8d, dword ptr [rbp - 0x140]
    r8 = t317;

    // 0x180509d3f: lea rdx, [r10 + r12]
    rdx = v10928;

    // 0x180509d43: mov r15, r10
    r15 = v10928;

    // 0x180509d46: add rdx, rbx
    rdx = v11191;

    // 0x180509d4e: and esi, eax
    rsi = t318;

    // 0x180509d50: and ecx, eax
    rcx = t319;

    // 0x180509d52: mov r10, r13
    r10 = v11125;

    // 0x180509d59: add r9d, r10d
    r9 = t320;

    // 0x180509d64: seta dil
    rdi = t321;

    // 0x180509d6d: seta r14b
    r14 = t322;

    // 0x180509d71: add r9d, edi
    r9 = t323;

    // 0x180509d74: mov ebx, r9d
    rbx = t323;

    // 0x180509d77: sub r9d, r8d
    r9 = t324;

    // 0x180509d7a: sub r9d, r14d
    r9 = t325;

    // 0x180509d7d: mov esi, r9d
    rsi = t325;

    // 0x180509d80: shl r9, 0x18
    r9 = t326;

    // 0x180509d84: or rcx, r9
    rcx = t327;

    // 0x180509d87: mov rax, r13
    rax = v11125;

    // 0x180509d8e: and r13d, dword ptr [rbp - 0x138]
    r13 = t328;

    // 0x180509d9b: and ebx, r9d
    rbx = t329;

    // 0x180509d9e: and esi, r9d
    rsi = t330;

    // 0x180509dae: seta r9b
    r9 = t331;

    // 0x180509db2: add r10d, edi
    r10 = t332;

    // 0x180509dbf: sete r11b
    r11 = t333;

    // 0x180509dc3: and r11d, edi
    r11 = t334;

    // 0x180509dc6: or r11d, r9d
    r11 = t335;

    // 0x180509dcd: seta dil
    rdi = t336;

    // 0x180509dd1: add r8d, r14d
    r8 = t337;

    // 0x180509dd4: neg r8d
    r8 = t338;

    // 0x180509de0: sete sil
    rsi = t339;

    // 0x180509de4: and esi, r14d
    rsi = t340;

    // 0x180509de7: or esi, edi
    rsi = t341;

    // 0x180509de9: add esi, r13d
    rsi = t342;

    // 0x180509dec: add eax, dword ptr [rbp - 0x70]
    rax = t343;

    // 0x180509def: add eax, r11d
    rax = t344;

    // 0x180509df2: sub eax, esi
    rax = t345;

    // 0x180509dfe: and rcx, rsi
    rcx = t346;

    // 0x180509e01: sub rcx, r15
    rcx = t347;

    // 0x180509e04: shl rax, 0x30
    rax = t348;

    // 0x180509e08: add rcx, rax
    rcx = t349;

    // 0x180509e0b: sub rcx, r12
    rcx = v11545;

    // 0x180509e0e: sub rcx, qword ptr [rbp - 0x10]
    rcx = v11553;

    // 0x180509e17: add rcx, rdx
    rcx = v11195;

    // 0x180509e3c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2805;

    // 0x180509e53: mov r9, r14
    r9 = v11611;

    // 0x180509e5f: mov r8, rdx
    r8 = v11603;

    // 0x180509e7e: mov r9, r14
    r9 = v11611;

    // 0x180509eba: or rax, rdx
    rax = v11781;

    // 0x180509ebd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7697;

    // 0x180509ec1: or rcx, qword ptr [rbp - 0x58]
    rcx = v8013;

    // 0x180509ec5: or rcx, qword ptr [rbp - 0x38]
    rcx = v10190;

    // 0x180509ec9: mov r13, qword ptr [rbp - 0x60]
    r13 = v3537;

    // 0x180509ecd: sub r13, rax
    r13 = t350;

    // 0x180509ed4: add r13, rax
    r13 = v11797;

    // 0x180509ed7: mov r9, qword ptr [rbp - 0x80]
    r9 = v6937;

    // 0x180509edb: sub r9, r13
    r9 = t351;

    // 0x180509ede: mov r8, r9
    r8 = v11844;

    // 0x180509efa: mov rax, qword ptr [rbp - 0xa8]
    rax = v10310;

    // 0x180509f17: mov r10, r14
    r10 = v11611;

    // 0x180509f23: mov r15, rax
    r15 = v11882;

    // 0x180509f47: mov rcx, r14
    rcx = v11611;

    // 0x180509f88: add rdx, r12
    rdx = v12055;

    // 0x180509fa0: mov rax, qword ptr [rbp - 0xa0]
    rax = v11098;

    // 0x180509fc1: mov r11, r8
    r11 = v11854;

    // 0x180509fc4: sub rdx, r8
    rdx = v12079;

    // 0x180509fd0: sub r9, rsi
    r9 = v11844;

    // 0x180509fd7: lea r15, [rsi + r13]
    r15 = v11834;

    // 0x180509fde: sub r12, r8
    r12 = v12165;

    // 0x180509fe1: sub r12, rdx
    r12 = v12173;

    // 0x180509ff6: add r15, r12
    r15 = v12163;

    // 0x180509ff9: sub r9, r12
    r9 = v12144;

    // 0x18050a001: add r15, r9
    r15 = v12203;

    // 0x18050a011: mov rsi, rax
    rsi = v12120;

    // 0x18050a06d: add r8, rdi
    r8 = v12394;

    // 0x18050a070: sub r8, r11
    r8 = v12401;

    // 0x18050a073: sub r8, rdx
    r8 = v12409;

    // 0x18050a076: sub r8, r12
    r8 = v12417;

    // 0x18050a079: sub r8, r9
    r8 = v12425;

    // 0x18050a07c: mov r9, qword ptr [rbp - 0x30]
    r9 = v9273;

    // 0x18050a084: add r8, r15
    r8 = v12223;

    // 0x18050a087: mov rcx, qword ptr [rbp - 8]
    rcx = v6106;

    // 0x18050a08b: mov edx, ecx
    rdx = t104;

    // 0x18050a08d: mov rsi, qword ptr [rbp - 0x158]
    rsi = v6125;

    // 0x18050a094: and edx, esi
    rdx = t352;

    // 0x18050a096: add edx, edx
    rdx = t353;

    // 0x18050a098: lea eax, [rcx + rsi]
    rax = t354;

    // 0x18050a09b: mov rdi, rsi
    rdi = v12459;

    // 0x18050a09e: mov esi, eax
    rsi = t354;

    // 0x18050a0a0: sub eax, edx
    rax = t355;

    // 0x18050a0a7: and esi, edx
    rsi = t356;

    // 0x18050a0a9: and eax, edx
    rax = t357;

    // 0x18050a0ab: shr ecx, 0x18
    rcx = t358;

    // 0x18050a0b2: seta dl
    rdx = t359;

    // 0x18050a0b5: add ecx, edx
    rcx = t360;

    // 0x18050a0b9: mov esi, ecx
    rsi = t360;

    // 0x18050a0bb: sbb esi, 0
    rsi = t361;

    // 0x18050a0be: mov rdi, rsi
    rdi = v12557;

    // 0x18050a0c1: shl rdi, 0x18
    rdi = t362;

    // 0x18050a0c5: or rax, rdi
    rax = t363;

    // 0x18050a0cc: sete dil
    rdi = t364;

    // 0x18050a0d0: and edi, edx
    rdi = t365;

    // 0x18050a0db: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7451;

    // 0x18050a0e2: mov esi, dword ptr [rdx + rcx]
    rsi = t185;

    // 0x18050a0e9: sbb di, 0
    rdi = t366;

    // 0x18050a0ed: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7466;

    // 0x18050a0f7: movzx esi, di
    rsi = t367;

    // 0x18050a0fa: shl rsi, 0x30
    rsi = t368;

    // 0x18050a0fe: and rax, r10
    rax = t369;

    // 0x18050a101: or rax, rsi
    rax = t370;

    // 0x18050a10e: imul r10, rax
    r10 = t371;

    // 0x18050a112: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3550;

    // 0x18050a116: sub r10, rdx
    r10 = v12674;

    // 0x18050a119: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8325;

    // 0x18050a12b: imul rsi, rax
    rsi = t372;

    // 0x18050a12f: mov rdi, rax
    rdi = v12665;

    // 0x18050a136: sub rdi, rax
    rdi = v12700;

    // 0x18050a139: mov r14, qword ptr [rbp - 0x20]
    r14 = v8464;

    // 0x18050a141: add rax, rdi
    rax = v12714;

    // 0x18050a144: add rdi, r10
    rdi = v12690;

    // 0x18050a147: sub rsi, rdi
    rsi = v12696;

    // 0x18050a14a: sub rsi, rdx
    rsi = v12734;

    // 0x18050a169: sub r10, rdi
    r10 = v12752;

    // 0x18050a16c: sub rdx, rdi
    rdx = v12758;

    // 0x18050a16f: mov r11, qword ptr [rbp - 0x18]
    r11 = v8895;

    // 0x18050a177: add rax, rsi
    rax = v12780;

    // 0x18050a17a: sub r10, rsi
    r10 = v12762;

    // 0x18050a17d: mov rcx, rdx
    rcx = v12770;

    // 0x18050a180: sub rcx, rsi
    rcx = v12800;

    // 0x18050a183: mov r13, qword ptr [rbp - 0x48]
    r13 = v9055;

    // 0x18050a18b: add rax, r10
    rax = v12812;

    // 0x18050a18e: sub rcx, r10
    rcx = v12802;

    // 0x18050a195: add rcx, rax
    rcx = v12816;

    // 0x18050a1a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7040;

    // 0x18050a1aa: mov rsi, rdi
    rsi = v12857;

    // 0x18050a1b1: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3576;

    // 0x18050a1b8: sub rsi, rcx
    rsi = t373;

    // 0x18050a1bf: add rcx, rsi
    rcx = v12865;

    // 0x18050a1c2: sub rdi, rcx
    rdi = t374;

    // 0x18050a1c9: mov r15, qword ptr [rbp - 0x90]
    r15 = v3643;

    // 0x18050a1d4: sub rax, rcx
    rax = t374;

    // 0x18050a1d7: sub r15, rcx
    r15 = t374;

    // 0x18050a1da: lea r10, [rcx + rdi]
    r10 = v12879;

    // 0x18050a1de: add rsi, rdi
    rsi = v12895;

    // 0x18050a1e1: sub rax, rdi
    rax = v12905;

    // 0x18050a1e4: sub r15, rdi
    r15 = v12913;

    // 0x18050a1ee: add r10, rsi
    r10 = v12921;

    // 0x18050a1f1: sub rax, rsi
    rax = v12931;

    // 0x18050a1f4: sub r15, rsi
    r15 = v12939;

    // 0x18050a1fb: mov r11, r13
    r11 = v12810;

    // 0x18050a1fe: add r10, rax
    r10 = v12959;

    // 0x18050a201: sub r15, rax
    r15 = v12975;

    // 0x18050a208: add r15, r10
    r15 = v12989;

    // 0x18050a20b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3741;

    // 0x18050a223: mov r12, qword ptr [rbp - 0x170]
    r12 = v3808;

    // 0x18050a22d: mov r10, qword ptr [rbp - 0x110]
    r10 = v3671;

    // 0x18050a23b: mov r13, qword ptr [rbp - 0x108]
    r13 = v3743;

    // 0x18050a25a: mov rcx, r10
    rcx = v13050;

    // 0x18050a266: mov r10, rbx
    r10 = v13129;

    // 0x18050a26d: or r12, r10
    r12 = v13139;

    // 0x18050a297: mov rax, qword ptr [rbp - 0x78]
    rax = v9430;

    // 0x18050a2a7: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2673;

    // 0x18050a2b1: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9607;

    // 0x18050a2bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11573;

    // 0x18050a2cb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12836;

    // 0x18050a2f1: mov r8, r12
    r8 = v13146;

    // 0x18050a305: or r8, r10
    r8 = v13359;

    // 0x18050a316: mov rax, qword ptr [rbp - 0x178]
    rax = v3589;

    // 0x18050a31d: sub r10, rax
    r10 = t375;

    // 0x18050a320: mov r14, qword ptr [rbp - 0x40]
    r14 = v8325;

    // 0x18050a336: lea rcx, [r10 + rax]
    rcx = v13379;

    // 0x18050a33a: sub r8, rcx
    r8 = t376;

    // 0x18050a342: add rcx, r8
    rcx = v13401;

    // 0x18050a345: add r8, r10
    r8 = v13391;

    // 0x18050a348: sub rsi, r8
    rsi = v13397;

    // 0x18050a34b: sub rsi, rax
    rsi = t375;

    // 0x18050a358: imul r10, rax
    r10 = t377;

    // 0x18050a366: imul rbx, rax
    rbx = t378;

    // 0x18050a36a: sub r10, r8
    r10 = v13449;

    // 0x18050a36d: sub rbx, r8
    rbx = v13455;

    // 0x18050a375: add rcx, rsi
    rcx = v13415;

    // 0x18050a378: sub r10, rsi
    r10 = v13459;

    // 0x18050a37b: sub rbx, rsi
    rbx = v13467;

    // 0x18050a382: add rcx, r10
    rcx = v13479;

    // 0x18050a385: sub rbx, r10
    rbx = v13495;

    // 0x18050a38c: add rbx, rcx
    rbx = v13507;

    // 0x18050a3a0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3615;

    // 0x18050a3c7: mov r12, qword ptr [rbp - 0x28]
    r12 = v7040;

    // 0x18050a3cb: sub r10, r12
    r10 = v13548;

    // 0x18050a3ce: mov rbx, r10
    rbx = v13568;

    // 0x18050a3d6: add r12, rbx
    r12 = v13578;

    // 0x18050a3d9: mov rax, qword ptr [rbp - 0x38]
    rax = v12089;

    // 0x18050a3dd: sub rax, r12
    rax = v13590;

    // 0x18050a3ed: mov r9, rax
    r9 = v13602;

    // 0x18050a3f0: mov rsi, rax
    rsi = v13602;

    // 0x18050a3f7: add rbx, r9
    rbx = v13614;

    // 0x18050a3fa: sub r10, rbx
    r10 = v13568;

    // 0x18050a3fd: mov rdi, qword ptr [rbp - 8]
    rdi = v12617;

    // 0x18050a401: sub rdi, r12
    rdi = v13634;

    // 0x18050a404: add r12, r9
    r12 = v13614;

    // 0x18050a407: sub rdi, r9
    rdi = v13636;

    // 0x18050a40a: sub rsi, r9
    rsi = v13612;

    // 0x18050a417: imul r9, qword ptr [rbp - 0x88]
    r9 = v13668;

    // 0x18050a439: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3628;

    // 0x18050a440: sub r8, rdx
    r8 = v13550;

    // 0x18050a44b: sub rcx, r13
    rcx = v13556;

    // 0x18050a44e: mov rax, qword ptr [rbp - 0x20]
    rax = v8464;

    // 0x18050a456: sub r9, rbx
    r9 = v13670;

    // 0x18050a472: sub r10, rax
    r10 = v13626;

    // 0x18050a475: mov r14, qword ptr [rbp - 0x18]
    r14 = v8895;

    // 0x18050a47d: sub rsi, rax
    rsi = v13660;

    // 0x18050a480: add rax, r10
    rax = v13770;

    // 0x18050a483: sub rsi, r10
    rsi = v13774;

    // 0x18050a486: add r12, rax
    r12 = v13782;

    // 0x18050a489: sub rdi, rax
    rdi = v13652;

    // 0x18050a48c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9055;

    // 0x18050a494: add r12, rsi
    r12 = v13816;

    // 0x18050a497: sub rdi, rsi
    rdi = v13806;

    // 0x18050a49a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9273;

    // 0x18050a4a2: add rdi, r12
    rdi = v13820;

    // 0x18050a4a5: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x18050a4b4: add r8, rcx
    r8 = v13719;

    // 0x18050a4b7: sub r11, r8
    r11 = v13562;

    // 0x18050a4ba: sub r11, rdx
    r11 = v13871;

    // 0x18050a4d9: sub rax, r8
    rax = v13889;

    // 0x18050a4dc: sub rdx, r8
    rdx = v13895;

    // 0x18050a4df: add rcx, r13
    rcx = v13707;

    // 0x18050a4e6: sub rax, r11
    rax = v13899;

    // 0x18050a4e9: sub rdx, r11
    rdx = v13907;

    // 0x18050a4ec: add rcx, r11
    rcx = v13923;

    // 0x18050a4f3: sub rdx, rax
    rdx = v13935;

    // 0x18050a4f6: add rcx, rax
    rcx = v13951;

    // 0x18050a4fd: mov r10, rsi
    r10 = v13836;

    // 0x18050a500: add rcx, rdx
    rcx = v13971;

    // 0x18050a52b: mov rdx, rcx
    rdx = v14010;

    // 0x18050a52e: sub rdx, rax
    rdx = v14012;

    // 0x18050a536: add rdx, rax
    rdx = v14006;

    // 0x18050a543: sub rax, rdx
    rax = v14034;

    // 0x18050a54a: sub rcx, rdx
    rcx = v14010;

    // 0x18050a54d: sub rcx, rax
    rcx = v14048;

    // 0x18050a550: add rdx, qword ptr [rbp - 0x120]
    rdx = v3498;

    // 0x18050a557: add rdx, rax
    rdx = v14064;

    // 0x18050a56b: add rax, rcx
    rax = v14082;

    // 0x18050a576: mov rdx, qword ptr [rbp - 0x68]
    rdx = v13741;

    // 0x18050a57a: sub r9, rdx
    r9 = v13723;

    // 0x18050a58e: sub r9, rax
    r9 = v14115;

    // 0x18050a591: mov rcx, rax
    rcx = v14133;

    // 0x18050a59b: mov rax, qword ptr [rbp - 0x88]
    rax = v7714;

    // 0x18050a5ac: imul rax, rsi
    rax = v14161;

    // 0x18050a5b0: sub r9, r15
    r9 = v14137;

    // 0x18050a5c1: add rax, qword ptr [rbp - 0x10]
    rax = v14187;

    // 0x18050a5c5: add rax, rdx
    rax = v14195;

    // 0x18050a5c8: add rax, rcx
    rax = v14203;

    // 0x18050a5cb: add rax, r15
    rax = v14211;

    // 0x18050a5ce: add rax, r9
    rax = v14219;

    // 0x18050a5e9: pop rbp
    rbp = v2057;

    // 0x1803beb0a: mov rsp, r12
    rsp = v13850;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13246;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13259;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12447;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13283;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13009;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13527;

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
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13842;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13977;

    // 0x180198963: mov rdi, rcx
    rdi = v14293;

    // 0x180198970: mov r8, rcx
    r8 = v14293;

    // 0x180198973: imul r8, rax
    r8 = t379;

    // 0x180198977: mov r14, r8
    r14 = v14431;

    // 0x18019897a: shr r14, 0x20
    r14 = t380;

    // 0x18019897e: mov rcx, r8
    rcx = v14431;

    // 0x180198981: shr rcx, 0x3c
    rcx = t381;

    // 0x180198985: shr r14, cl
    r14 = t382;

    // 0x180198988: mov rsi, rdx
    rsi = v14295;

    // 0x18019898b: xor r14, r8
    r14 = t383;

    // 0x18019898e: imul r14, rax
    r14 = t384;

    // 0x180198992: xor r14, rdi
    r14 = t385;

    // 0x18019899f: imul rax, r14
    rax = t386;

    // 0x1801989aa: neg rax
    rax = t387;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t388;

    // 0x1801989c6: neg rax
    rax = t389;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t390;

    // 0x1801989e2: neg rax
    rax = t391;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t392;

    // 0x180198a01: xor r8, rdi
    r8 = t393;

    // 0x180198a04: xor r8, rax
    r8 = t394;

    // 0x180198a11: imul rax, r14
    rax = t395;

    // 0x180198a1c: sub r9, rax
    r9 = t396;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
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
    *(uint8_t*)0x7fff001fee7f = t404;
    *(uint8_t*)0x7fff001fee7e = t405;
    *(uint8_t*)0x7fff001fee7d = t406;
    *(uint8_t*)0x7fff001fee7c = t407;
    *(uint8_t*)0x7fff001fee7b = t408;
    *(uint8_t*)0x7fff001fee7a = t409;
    *(uint8_t*)0x7fff001fee79 = t410;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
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
    *(uint8_t*)0x7fff001feebf = t418;
    *(uint8_t*)0x7fff001feebe = t419;
    *(uint8_t*)0x7fff001feebd = t420;
    *(uint8_t*)0x7fff001feebc = t421;
    *(uint8_t*)0x7fff001feebb = t422;
    *(uint8_t*)0x7fff001feeba = t423;
    *(uint8_t*)0x7fff001feeb9 = t424;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t425;
    *(uint8_t*)0x7fff001feec6 = t426;
    *(uint8_t*)0x7fff001feec5 = t427;
    *(uint8_t*)0x7fff001feec4 = t428;
    *(uint8_t*)0x7fff001feec3 = t429;
    *(uint8_t*)0x7fff001feec2 = t430;
    *(uint8_t*)0x7fff001feec1 = t431;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t432;
    *(uint8_t*)0x7fff001feee6 = t433;
    *(uint8_t*)0x7fff001feee5 = t434;
    *(uint8_t*)0x7fff001feee4 = t435;
    *(uint8_t*)0x7fff001feee3 = t436;
    *(uint8_t*)0x7fff001feee2 = t437;
    *(uint8_t*)0x7fff001feee1 = t438;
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
    *(uint8_t*)0x7fff001feeff = t439;
    *(uint8_t*)0x7fff001feefe = t440;
    *(uint8_t*)0x7fff001feefd = t441;
    *(uint8_t*)0x7fff001feefc = t442;
    *(uint8_t*)0x7fff001feefb = t443;
    *(uint8_t*)0x7fff001feefa = t444;
    *(uint8_t*)0x7fff001feef9 = t445;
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
    *(uint8_t*)0x7fff001fef0f = t446;
    *(uint8_t*)0x7fff001fef0e = t447;
    *(uint8_t*)0x7fff001fef0d = t448;
    *(uint8_t*)0x7fff001fef0c = t449;
    *(uint8_t*)0x7fff001fef0b = t450;
    *(uint8_t*)0x7fff001fef0a = t451;
    *(uint8_t*)0x7fff001fef09 = t452;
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
    *(uint8_t*)0x7fff001fef37 = t453;
    *(uint8_t*)0x7fff001fef36 = t454;
    *(uint8_t*)0x7fff001fef35 = t455;
    *(uint8_t*)0x7fff001fef34 = t456;
    *(uint8_t*)0x7fff001fef33 = t457;
    *(uint8_t*)0x7fff001fef32 = t458;
    *(uint8_t*)0x7fff001fef31 = t459;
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
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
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
    *(uint8_t*)0x7fff001fef7f = t467;
    *(uint8_t*)0x7fff001fef7e = t468;
    *(uint8_t*)0x7fff001fef7d = t469;
    *(uint8_t*)0x7fff001fef7c = t470;
    *(uint8_t*)0x7fff001fef7b = t471;
    *(uint8_t*)0x7fff001fef7a = t472;
    *(uint8_t*)0x7fff001fef79 = t473;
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
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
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

    // 0x1803cd708: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18136d21a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18136d22b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805085ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805085bc: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t481;
    *(uint8_t*)0x7fff001fed76 = t482;
    *(uint8_t*)0x7fff001fed75 = t483;
    *(uint8_t*)0x7fff001fed74 = t484;
    *(uint8_t*)0x7fff001fed73 = t485;
    *(uint8_t*)0x7fff001fed72 = t486;
    *(uint8_t*)0x7fff001fed71 = t487;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1805085c8: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x1805085e4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc82b7bf8774f542a;

    // 0x1805085f8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x1805085fc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x83;
    *(uint8_t*)0x7fff001fed56 = 0x8;
    *(uint8_t*)0x7fff001fed55 = 0x25;
    *(uint8_t*)0x7fff001fed54 = 0xd3;
    *(uint8_t*)0x7fff001fed53 = 0xe2;
    *(uint8_t*)0x7fff001fed52 = 0x7f;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x180508614: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2874;

    // 0x18050863c: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2916;

    // 0x180508654: mov edx, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x18050874a: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2837;

    // 0x180508754: mov edx, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x180508757: shr edx, 0x1a
    *(bytes<0>*)<sym> = t490;

    // 0x18050875a: mov edi, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x18050875d: shr edi, 0xd
    *(bytes<0>*)<sym> = t491;

    // 0x180508768: and ebx, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x18050876b: mov r9d, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x18050876e: and r9d, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x180508771: lea r10d, [r13 + 1]
    *(bytes<0>*)<sym> = t494;

    // 0x180508775: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t495;
    *(uint8_t*)0x7fff001fedfe = t496;
    *(uint8_t*)0x7fff001fedfd = t497;
    *(uint8_t*)0x7fff001fedfc = t498;
    *(uint8_t*)0x7fff001fedfb = t499;
    *(uint8_t*)0x7fff001fedfa = t500;
    *(uint8_t*)0x7fff001fedf9 = t501;
    *(uint64_t*)0x7fff001fedf8 = v2959;

    // 0x180508779: and r10d, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x18050877c: cmp r10w, r9w
    *(bytes<0>*)<sym> = t503;

    // 0x180508784: add edi, 0x1ffc
    *(bytes<0>*)<sym> = t504;

    // 0x18050878a: and edi, r11d
    *(bytes<0>*)<sym> = t505;

    // 0x18050878d: cmp di, bx
    *(bytes<0>*)<sym> = t506;

    // 0x180508799: mov edi, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x18050879c: shr edi, 0x1f
    *(bytes<0>*)<sym> = t507;

    // 0x1805087c6: movzx ecx, cl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1805087c9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t510;
    *(uint8_t*)0x7fff001fee06 = t511;
    *(uint8_t*)0x7fff001fee05 = t512;
    *(uint8_t*)0x7fff001fee04 = t513;
    *(uint8_t*)0x7fff001fee03 = t514;
    *(uint8_t*)0x7fff001fee02 = t515;
    *(uint8_t*)0x7fff001fee01 = t516;
    *(uint64_t*)0x7fff001fee00 = v3473;

    // 0x1805087d8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x91;
    *(uint8_t*)0x7fff001fed16 = 0xdf;
    *(uint8_t*)0x7fff001fed15 = 0x8d;
    *(uint8_t*)0x7fff001fed14 = 0x5f;
    *(uint8_t*)0x7fff001fed13 = 0xe3;
    *(uint8_t*)0x7fff001fed12 = 0x2d;
    *(uint8_t*)0x7fff001fed11 = 0x26;
    *(uint64_t*)0x7fff001fed10 = v3498;

    // 0x1805087e4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v3511;

    // 0x1805087ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t524;
    *(uint8_t*)0x7fff001fee26 = t525;
    *(uint8_t*)0x7fff001fee25 = t526;
    *(uint8_t*)0x7fff001fee24 = t527;
    *(uint8_t*)0x7fff001fee23 = t528;
    *(uint8_t*)0x7fff001fee22 = t529;
    *(uint8_t*)0x7fff001fee21 = t530;
    *(uint64_t*)0x7fff001fee20 = v3524;

    // 0x1805087f9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t531;
    *(uint8_t*)0x7fff001fedd6 = t532;
    *(uint8_t*)0x7fff001fedd5 = t533;
    *(uint8_t*)0x7fff001fedd4 = t534;
    *(uint8_t*)0x7fff001fedd3 = t535;
    *(uint8_t*)0x7fff001fedd2 = t536;
    *(uint8_t*)0x7fff001fedd1 = t537;
    *(uint64_t*)0x7fff001fedd0 = v3537;

    // 0x180508805: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3550;

    // 0x180508811: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3563;

    // 0x18050881d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t538;
    *(uint8_t*)0x7fff001fecce = t539;
    *(uint8_t*)0x7fff001feccd = t540;
    *(uint8_t*)0x7fff001feccc = t541;
    *(uint8_t*)0x7fff001feccb = t542;
    *(uint8_t*)0x7fff001fecca = t543;
    *(uint8_t*)0x7fff001fecc9 = t544;
    *(uint64_t*)0x7fff001fecc8 = v3576;

    // 0x18050882c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t545;
    *(uint8_t*)0x7fff001fecbe = t546;
    *(uint8_t*)0x7fff001fecbd = t547;
    *(uint8_t*)0x7fff001fecbc = t548;
    *(uint8_t*)0x7fff001fecbb = t549;
    *(uint8_t*)0x7fff001fecba = t550;
    *(uint8_t*)0x7fff001fecb9 = t551;
    *(uint64_t*)0x7fff001fecb8 = v3589;

    // 0x18050883b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t552;
    *(uint8_t*)0x7fff001fed46 = t553;
    *(uint8_t*)0x7fff001fed45 = t554;
    *(uint8_t*)0x7fff001fed44 = t555;
    *(uint8_t*)0x7fff001fed43 = t556;
    *(uint8_t*)0x7fff001fed42 = t557;
    *(uint8_t*)0x7fff001fed41 = t558;
    *(uint64_t*)0x7fff001fed40 = v3602;

    // 0x18050884a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3615;

    // 0x180508859: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3628;

    // 0x18050886b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3643;

    // 0x180508876: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3656;

    // 0x18050888d: cmp cl, dl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1805088a6: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1805088af: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3741;

    // 0x1805088b9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3671;

    // 0x1805088c3: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3743;

    // 0x1805088d0: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3808;

    // 0x1805088e1: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1805088f3: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3865;

    // 0x180508908: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508912: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508962: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180508974: mov dword ptr [rbp - 0x88], r14d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18050897e: mov dword ptr [rbp - 0x80], r13d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1805089a7: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v4130;

    // 0x1805089b4: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805089dd: cmp dword ptr [rbp - 0x50], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805089e4: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508a1d: cmp r12w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508a2c: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508a3e: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508a4b: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508ab6: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508abc: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508ae0: cmp bx, si
    *(bytes<0>*)<sym> = 0xf483;

    // 0x180508af6: cmp ebx, 0x654
    *(bytes<0>*)<sym> = 0xfffff9ac;

    // 0x180508b27: cmp cx, r9w
    *(bytes<0>*)<sym> = 0xe654;

    // 0x180508b6e: cmp di, si
    *(bytes<0>*)<sym> = 0xf950;

    // 0x180508b85: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508b8d: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508bbd: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xf000;

    // 0x180508be8: cmp cx, di
    *(bytes<0>*)<sym> = 0xd;

    // 0x180508bf5: cmp cx, ax
    *(bytes<0>*)<sym> = 0xa;

    // 0x180508c2d: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x56a0d8;

    // 0x180508c36: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x37f;

    // 0x180508c6d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x10d8;

    // 0x180508c96: cmp dword ptr [rbp - 8], r11d
    *(bytes<0>*)<sym> = 0xffc70000;

    // 0x180508ca3: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508cab: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180508cc5: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x1e1000;

    // 0x180508d07: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x1d6d;

    // 0x180508d14: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfffffd6d;

    // 0x180508d48: cmp cx, dx
    *(bytes<0>*)<sym> = 0x751;

    // 0x180508d61: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5662;

    // 0x180508dc6: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x180508dc9: and edx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x180508de0: mov esi, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x180508de2: shr esi, 0x18
    *(bytes<0>*)<sym> = t561;

    // 0x180508de7: cmp edi, edx
    *(bytes<0>*)<sym> = t562;

    // 0x180508dec: add esi, eax
    *(bytes<0>*)<sym> = t563;

    // 0x180508dfb: and edi, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x180508e07: cmp r9d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x180508e10: test esi, esi
    *(bytes<0>*)<sym> = v5817;

    // 0x180508e16: and edi, eax
    *(bytes<0>*)<sym> = t566;

    // 0x180508e18: or edi, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x180508e42: mov edx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x180508e4a: mov edi, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x180508e6e: mov ebx, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x180508e76: cmp dil, 3
    *(bytes<0>*)<sym> = t570;

    // 0x180508e7d: cmp dil, bl
    *(bytes<0>*)<sym> = t571;

    // 0x180508e8e: shr ebx, cl
    *(bytes<0>*)<sym> = t572;

    // 0x180508e95: lea r9d, [rbx + r8]
    *(bytes<0>*)<sym> = t573;

    // 0x180508e9f: lea edx, [rcx + rcx]
    *(bytes<0>*)<sym> = t574;

    // 0x180508eb3: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t575;
    *(uint8_t*)0x7fff001fee2e = t576;
    *(uint8_t*)0x7fff001fee2d = t577;
    *(uint8_t*)0x7fff001fee2c = t578;
    *(uint8_t*)0x7fff001fee2b = t579;
    *(uint8_t*)0x7fff001fee2a = t580;
    *(uint8_t*)0x7fff001fee29 = t581;
    *(uint64_t*)0x7fff001fee28 = v6106;

    // 0x180508eb7: shr r8d, 3
    *(bytes<0>*)<sym> = t582;

    // 0x180508ebb: lea edx, [r8 + r10]
    *(bytes<0>*)<sym> = t583;

    // 0x180508ec3: mov edi, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x180508ec9: cmp sil, r14b
    *(bytes<0>*)<sym> = t585;

    // 0x180508ed4: cmp r9b, r14b
    *(bytes<0>*)<sym> = t586;

    // 0x180508ede: mov r15d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x180508ee7: mov r12d, edx
    *(bytes<0>*)<sym> = t588;

    // 0x180508f09: cmp r10b, r15b
    *(bytes<0>*)<sym> = t589;

    // 0x180508f13: test r8b, 7
    *(bytes<0>*)<sym> = t590;

    // 0x180508f21: cmp r12b, r15b
    *(bytes<0>*)<sym> = t591;

    // 0x180508f2e: test dil, 7
    *(bytes<0>*)<sym> = t592;

    // 0x180508f59: mov byte ptr [rax + r9], dl
    *(uint8_t*)0x7fff001fed98 = t593;
    *(uint8_t*)0x7fff001fed98 = t593;

    // 0x180508f61: mov eax, dword ptr [r10 + r9]
    *(bytes<0>*)<sym> = t594;

    // 0x180508f67: and ecx, r13d
    *(bytes<0>*)<sym> = t595;

    // 0x180508f6a: add ecx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x180508f6c: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t597;

    // 0x180508f70: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6125;

    // 0x180508f79: sub esi, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x180508f80: and edi, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x180508f82: and esi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x180508f8b: shr ecx, 0xd
    *(bytes<0>*)<sym> = t601;

    // 0x180508f90: cmp r13w, di
    *(bytes<0>*)<sym> = t602;

    // 0x180508f97: add ecx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x180508f9c: and r8d, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x180508f9f: cmp di, si
    *(bytes<0>*)<sym> = t605;

    // 0x180508fa6: mov edi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x180508fa8: shl ecx, 0xd
    *(bytes<0>*)<sym> = t607;

    // 0x180508fab: or ecx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x180508fad: and edi, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x180508faf: shr eax, 0x1a
    *(bytes<0>*)<sym> = t610;

    // 0x180508fb2: test r8d, r8d
    *(bytes<0>*)<sym> = v6563;

    // 0x180508fbe: cmp r8w, di
    *(bytes<0>*)<sym> = t611;

    // 0x180508fc5: movzx eax, dl
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x180508fc8: shl eax, 0x1a
    *(bytes<0>*)<sym> = t614;

    // 0x180508fd1: and ecx, r14d
    *(bytes<0>*)<sym> = t615;

    // 0x180508fd4: or ecx, eax
    *(bytes<0>*)<sym> = t616;

    // 0x180508fd6: mov dword ptr [r10 + r9], ecx
    *(uint8_t*)0x7fff001fed9b = t617;
    *(uint8_t*)0x7fff001fed9a = t618;
    *(uint8_t*)0x7fff001fed99 = t619;
    *(uint8_t*)0x7fff001fed98 = t620;
    *(uint32_t*)0x7fff001fed98 = v6684;

    // 0x18050902d: lea esi, [rdx + 1]
    *(bytes<0>*)<sym> = t621;

    // 0x180509032: and edi, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x180509036: shr eax, 0xd
    *(bytes<0>*)<sym> = t623;

    // 0x180509039: cmp di, 1
    *(bytes<0>*)<sym> = t624;

    // 0x180509041: or esi, eax
    *(bytes<0>*)<sym> = t625;

    // 0x180509043: shl eax, 0xd
    *(bytes<0>*)<sym> = t626;

    // 0x180509046: or eax, edi
    *(bytes<0>*)<sym> = t627;

    // 0x180509048: and esi, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x18050904a: shr edx, 0x1a
    *(bytes<0>*)<sym> = t629;

    // 0x18050904d: cmp si, 1
    *(bytes<0>*)<sym> = t630;

    // 0x180509054: and eax, r14d
    *(bytes<0>*)<sym> = t631;

    // 0x180509057: movzx edx, dl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x18050905a: shl edx, 0x1a
    *(bytes<0>*)<sym> = t634;

    // 0x18050905d: or eax, edx
    *(bytes<0>*)<sym> = t635;

    // 0x18050905f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t636;
    *(uint8_t*)0x7fff001fed86 = t637;
    *(uint8_t*)0x7fff001fed85 = t638;
    *(uint8_t*)0x7fff001fed84 = t639;
    *(uint8_t*)0x7fff001fed83 = t640;
    *(uint8_t*)0x7fff001fed82 = t641;
    *(uint8_t*)0x7fff001fed81 = t642;
    *(uint64_t*)0x7fff001fed80 = v6888;

    // 0x180509066: mov dword ptr [rcx + r9], eax
    *(uint8_t*)0x7fff001fed9b = t640;
    *(uint8_t*)0x7fff001fed9a = t641;
    *(uint8_t*)0x7fff001fed99 = t642;
    *(uint8_t*)0x7fff001fed98 = t643;
    *(uint32_t*)0x7fff001fed98 = v6887;

    // 0x18050909b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t644;
    *(uint8_t*)0x7fff001fedb6 = t645;
    *(uint8_t*)0x7fff001fedb5 = t646;
    *(uint8_t*)0x7fff001fedb4 = t647;
    *(uint8_t*)0x7fff001fedb3 = t648;
    *(uint8_t*)0x7fff001fedb2 = t649;
    *(uint8_t*)0x7fff001fedb1 = t650;
    *(uint64_t*)0x7fff001fedb0 = v6937;

    // 0x18050909f: movzx edx, dl
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x1805090a2: and edx, 1
    *(bytes<0>*)<sym> = t653;

    // 0x1805090f9: lea r8d, [rax + 4]
    *(bytes<0>*)<sym> = t654;

    // 0x180509102: and r8d, edx
    *(bytes<0>*)<sym> = t655;

    // 0x18050910e: cmp r8d, 4
    *(bytes<0>*)<sym> = t656;

    // 0x180509116: add edx, esi
    *(bytes<0>*)<sym> = t657;

    // 0x180509128: test edx, 0xffffff
    *(bytes<0>*)<sym> = t658;

    // 0x180509132: and edi, esi
    *(bytes<0>*)<sym> = t659;

    // 0x180509134: add edi, eax
    *(bytes<0>*)<sym> = t660;

    // 0x180509171: mov edx, r11d
    *(bytes<0>*)<sym> = t661;

    // 0x180509179: movzx edx, dl
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x18050917c: and edx, 1
    *(bytes<0>*)<sym> = t664;

    // 0x18050922b: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7451;

    // 0x180509236: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7466;

    // 0x180509255: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7506;

    // 0x18050929a: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7593;

    // 0x1805092e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805092eb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7697;

    // 0x1805092fc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7714;

    // 0x1805093f4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81f11ba460a883b1;

    // 0x180509404: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8013;

    // 0x180509437: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0xd6;
    *(uint8_t*)0x7fff001fecd6 = 0x55;
    *(uint8_t*)0x7fff001fecd5 = 0xb;
    *(uint8_t*)0x7fff001fecd4 = 0x7e;
    *(uint8_t*)0x7fff001fecd3 = 0x85;
    *(uint8_t*)0x7fff001fecd2 = 0xa8;
    *(uint8_t*)0x7fff001fecd1 = 0x6a;
    *(uint64_t*)0x7fff001fecd0 = v8084;

    // 0x180509508: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8325;

    // 0x180509536: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7040;

    // 0x18050956c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180509582: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8464;

    // 0x1805095bb: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v8134;

    // 0x1805095c2: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v8357;

    // 0x1805096d6: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v8870;

    // 0x1805096f1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8895;

    // 0x18050976e: movzx ecx, bl
    *(bytes<0>*)<sym> = t509;

    // 0x180509773: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9055;

    // 0x180509788: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805097c7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050980a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050988c: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9273;

    // 0x180509893: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe1;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0xfe;
    *(uint8_t*)0x7fff001fedba = 0xc4;
    *(uint8_t*)0x7fff001fedb9 = 0xcd;
    *(uint64_t*)0x7fff001fedb8 = v9430;

    // 0x180509929: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t665;
    *(uint8_t*)0x7fff001fed76 = t666;
    *(uint8_t*)0x7fff001fed75 = t667;
    *(uint8_t*)0x7fff001fed74 = t668;
    *(uint8_t*)0x7fff001fed73 = t669;
    *(uint8_t*)0x7fff001fed72 = t670;
    *(uint8_t*)0x7fff001fed71 = t671;
    *(uint64_t*)0x7fff001fed70 = v9607;

    // 0x180509992: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xc1;
    *(uint8_t*)0x7fff001fed86 = 0x78;
    *(uint8_t*)0x7fff001fed85 = 0xd0;
    *(uint8_t*)0x7fff001fed84 = 0xad;
    *(uint8_t*)0x7fff001fed83 = 0xba;
    *(uint8_t*)0x7fff001fed82 = 0x31;
    *(uint8_t*)0x7fff001fed81 = 0xa9;
    *(uint64_t*)0x7fff001fed80 = v9732;

    // 0x1805099bc: and ecx, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x1805099bf: add ecx, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x1805099c1: lea esi, [rax + r15]
    *(bytes<0>*)<sym> = t674;

    // 0x1805099c8: sub esi, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x1805099db: and ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x1805099e6: and r8d, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1805099e9: and r12d, edx
    *(bytes<0>*)<sym> = t678;

    // 0x1805099ff: add r9d, edi
    *(bytes<0>*)<sym> = t679;

    // 0x180509a04: cmp esi, r8d
    *(bytes<0>*)<sym> = t680;

    // 0x180509a0c: cmp r12d, r8d
    *(bytes<0>*)<sym> = t681;

    // 0x180509a13: add r9d, edx
    *(bytes<0>*)<sym> = t682;

    // 0x180509a19: sub r9d, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x180509a1c: sub r9d, esi
    *(bytes<0>*)<sym> = t684;

    // 0x180509a37: and r10d, eax
    *(bytes<0>*)<sym> = t685;

    // 0x180509a3f: and r8d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x180509a42: and r11d, eax
    *(bytes<0>*)<sym> = t687;

    // 0x180509a50: cmp ebx, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x180509a56: add edi, edx
    *(bytes<0>*)<sym> = t689;

    // 0x180509a58: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t690;

    // 0x180509a67: cmp r11d, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x180509a6d: add ecx, esi
    *(bytes<0>*)<sym> = t692;

    // 0x180509a6f: neg ecx
    *(bytes<0>*)<sym> = t693;

    // 0x180509a71: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t694;

    // 0x180509a8c: movzx eax, r9b
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x180509ab2: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v10190;

    // 0x180509b11: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x1;
    *(uint8_t*)0x7fff001fed8e = 0xdd;
    *(uint8_t*)0x7fff001fed8d = 0x29;
    *(uint8_t*)0x7fff001fed8c = 0xd7;
    *(uint8_t*)0x7fff001fed8b = 0x9f;
    *(uint8_t*)0x7fff001fed8a = 0x71;
    *(uint8_t*)0x7fff001fed89 = 0x6f;
    *(uint64_t*)0x7fff001fed88 = v10310;

    // 0x180509b35: and eax, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x180509b38: add eax, eax
    *(bytes<0>*)<sym> = t697;

    // 0x180509b3a: lea r12d, [r11 + r15]
    *(bytes<0>*)<sym> = t698;

    // 0x180509b41: sub r12d, eax
    *(bytes<0>*)<sym> = t699;

    // 0x180509b4b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10382;

    // 0x180509b63: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t700;
    *(uint8_t*)0x7fff001fee26 = t701;
    *(uint8_t*)0x7fff001fee25 = t702;
    *(uint8_t*)0x7fff001fee24 = t703;
    *(uint8_t*)0x7fff001fee23 = t704;
    *(uint8_t*)0x7fff001fee22 = t705;
    *(uint8_t*)0x7fff001fee21 = t706;
    *(uint64_t*)0x7fff001fee20 = v10418;

    // 0x180509b6e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t707;
    *(uint8_t*)0x7fff001fed06 = t708;
    *(uint8_t*)0x7fff001fed05 = t709;
    *(uint8_t*)0x7fff001fed04 = t710;
    *(uint8_t*)0x7fff001fed03 = t711;
    *(uint8_t*)0x7fff001fed02 = t712;
    *(uint8_t*)0x7fff001fed01 = t713;
    *(uint64_t*)0x7fff001fed00 = v10441;

    // 0x180509b75: mov ecx, r15d
    *(bytes<0>*)<sym> = t714;

    // 0x180509b7d: and ecx, eax
    *(bytes<0>*)<sym> = t715;

    // 0x180509b7f: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = t716;
    *(uint8_t*)0x7fff001fed66 = t717;
    *(uint8_t*)0x7fff001fed65 = t718;
    *(uint8_t*)0x7fff001fed64 = t719;
    *(uint32_t*)0x7fff001fed64 = v10465;

    // 0x180509b8a: and edi, eax
    *(bytes<0>*)<sym> = t720;

    // 0x180509b8c: and r12d, eax
    *(bytes<0>*)<sym> = t721;

    // 0x180509b96: mov ecx, r9d
    *(bytes<0>*)<sym> = t722;

    // 0x180509b99: and ecx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x180509b9b: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = t724;
    *(uint8_t*)0x7fff001fed62 = t725;
    *(uint8_t*)0x7fff001fed61 = t726;
    *(uint8_t*)0x7fff001fed60 = t727;
    *(uint32_t*)0x7fff001fed60 = v10517;

    // 0x180509bae: add r8d, r9d
    *(bytes<0>*)<sym> = t728;

    // 0x180509bbb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t729;
    *(uint8_t*)0x7fff001fecf6 = t730;
    *(uint8_t*)0x7fff001fecf5 = t731;
    *(uint8_t*)0x7fff001fecf4 = t732;
    *(uint8_t*)0x7fff001fecf3 = t733;
    *(uint8_t*)0x7fff001fecf2 = t734;
    *(uint8_t*)0x7fff001fecf1 = t735;
    *(uint64_t*)0x7fff001fecf0 = v10563;

    // 0x180509bc9: and esi, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x180509bcd: cmp ebx, edi
    *(bytes<0>*)<sym> = t737;

    // 0x180509bd4: cmp r12d, edi
    *(bytes<0>*)<sym> = t738;

    // 0x180509bda: add r8d, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x180509be0: sub r8d, esi
    *(bytes<0>*)<sym> = t740;

    // 0x180509be3: sub r8d, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x180509bf0: and edi, eax
    *(bytes<0>*)<sym> = t742;

    // 0x180509bf2: and r15d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x180509bfc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t744;
    *(uint8_t*)0x7fff001fedc6 = t745;
    *(uint8_t*)0x7fff001fedc5 = t746;
    *(uint8_t*)0x7fff001fedc4 = t747;
    *(uint8_t*)0x7fff001fedc3 = t748;
    *(uint8_t*)0x7fff001fedc2 = t749;
    *(uint8_t*)0x7fff001fedc1 = t750;
    *(uint64_t*)0x7fff001fedc0 = v10695;

    // 0x180509c0e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t751;
    *(uint8_t*)0x7fff001fecfe = t752;
    *(uint8_t*)0x7fff001fecfd = t753;
    *(uint8_t*)0x7fff001fecfc = t754;
    *(uint8_t*)0x7fff001fecfb = t755;
    *(uint8_t*)0x7fff001fecfa = t756;
    *(uint8_t*)0x7fff001fecf9 = t757;
    *(uint64_t*)0x7fff001fecf8 = v10724;

    // 0x180509c19: and r11d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x180509c1e: cmp r10d, edi
    *(bytes<0>*)<sym> = t759;

    // 0x180509c24: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t760;

    // 0x180509c2b: test edx, 0xffffff
    *(bytes<0>*)<sym> = t761;

    // 0x180509c35: and r10d, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x180509c38: or r10d, eax
    *(bytes<0>*)<sym> = t763;

    // 0x180509c3d: cmp r15d, edi
    *(bytes<0>*)<sym> = t764;

    // 0x180509c43: add esi, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x180509c45: neg esi
    *(bytes<0>*)<sym> = t766;

    // 0x180509c49: test esi, 0xffffff
    *(bytes<0>*)<sym> = t767;

    // 0x180509c52: and ecx, ebx
    *(bytes<0>*)<sym> = t768;

    // 0x180509c54: or ecx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x180509c56: add ecx, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x180509c59: add r8d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t771;

    // 0x180509c5d: add r8d, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x180509c60: sub r8d, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x180509ccb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v11019;

    // 0x180509d05: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x1;
    *(uint8_t*)0x7fff001fed96 = 0xdd;
    *(uint8_t*)0x7fff001fed95 = 0x29;
    *(uint8_t*)0x7fff001fed94 = 0xd7;
    *(uint8_t*)0x7fff001fed93 = 0x9f;
    *(uint8_t*)0x7fff001fed92 = 0x71;
    *(uint8_t*)0x7fff001fed91 = 0x6f;
    *(uint64_t*)0x7fff001fed90 = v11098;

    // 0x180509d26: and eax, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x180509d28: add ecx, r13d
    *(bytes<0>*)<sym> = t775;

    // 0x180509d2b: add eax, eax
    *(bytes<0>*)<sym> = t776;

    // 0x180509d2f: sub ecx, eax
    *(bytes<0>*)<sym> = t777;

    // 0x180509d38: and r8d, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t736;

    // 0x180509d4e: and esi, eax
    *(bytes<0>*)<sym> = t778;

    // 0x180509d50: and ecx, eax
    *(bytes<0>*)<sym> = t779;

    // 0x180509d59: add r9d, r10d
    *(bytes<0>*)<sym> = t780;

    // 0x180509d5e: cmp dword ptr [rbp - 0xcc], esi
    *(bytes<0>*)<sym> = t781;

    // 0x180509d6b: cmp ecx, esi
    *(bytes<0>*)<sym> = t782;

    // 0x180509d71: add r9d, edi
    *(bytes<0>*)<sym> = t783;

    // 0x180509d77: sub r9d, r8d
    *(bytes<0>*)<sym> = t784;

    // 0x180509d7a: sub r9d, r14d
    *(bytes<0>*)<sym> = t785;

    // 0x180509d8e: and r13d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t758;

    // 0x180509d9b: and ebx, r9d
    *(bytes<0>*)<sym> = t786;

    // 0x180509d9e: and esi, r9d
    *(bytes<0>*)<sym> = t787;

    // 0x180509da8: cmp dword ptr [rbp - 0xd0], ebx
    *(bytes<0>*)<sym> = t788;

    // 0x180509db2: add r10d, edi
    *(bytes<0>*)<sym> = t789;

    // 0x180509db8: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t790;

    // 0x180509dc3: and r11d, edi
    *(bytes<0>*)<sym> = t791;

    // 0x180509dc6: or r11d, r9d
    *(bytes<0>*)<sym> = t792;

    // 0x180509dcb: cmp esi, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x180509dd1: add r8d, r14d
    *(bytes<0>*)<sym> = t794;

    // 0x180509dd4: neg r8d
    *(bytes<0>*)<sym> = t795;

    // 0x180509dd9: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t796;

    // 0x180509de4: and esi, r14d
    *(bytes<0>*)<sym> = t797;

    // 0x180509de7: or esi, edi
    *(bytes<0>*)<sym> = t798;

    // 0x180509de9: add esi, r13d
    *(bytes<0>*)<sym> = t799;

    // 0x180509dec: add eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t771;

    // 0x180509def: add eax, r11d
    *(bytes<0>*)<sym> = t800;

    // 0x180509df2: sub eax, esi
    *(bytes<0>*)<sym> = t801;

    // 0x180509e1a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t802;
    *(uint8_t*)0x7fff001fee26 = t803;
    *(uint8_t*)0x7fff001fee25 = t804;
    *(uint8_t*)0x7fff001fee24 = t805;
    *(uint8_t*)0x7fff001fee23 = t806;
    *(uint8_t*)0x7fff001fee22 = t807;
    *(uint8_t*)0x7fff001fee21 = t808;
    *(uint64_t*)0x7fff001fee20 = v11573;

    // 0x180509e68: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1fcdd939;

    // 0x180509e8c: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180509e91: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x180509f2d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xcdd939;

    // 0x180509f56: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180509f60: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x180509f9c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x60;
    *(uint8_t*)0x7fff001fedfe = 0x79;
    *(uint8_t*)0x7fff001fedfd = 0xb8;
    *(uint8_t*)0x7fff001fedfc = 0x3f;
    *(uint8_t*)0x7fff001fedfb = 0xa5;
    *(uint8_t*)0x7fff001fedfa = 0x8;
    *(uint8_t*)0x7fff001fedf9 = 0x4e;
    *(uint64_t*)0x7fff001fedf8 = v12089;

    // 0x180509fd3: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v11834;

    // 0x18050a01b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xcdd939;

    // 0x18050a03e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18050a046: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18050a094: and edx, esi
    *(bytes<0>*)<sym> = t809;

    // 0x18050a096: add edx, edx
    *(bytes<0>*)<sym> = t810;

    // 0x18050a098: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t811;

    // 0x18050a0a0: sub eax, edx
    *(bytes<0>*)<sym> = t812;

    // 0x18050a0a7: and esi, edx
    *(bytes<0>*)<sym> = t813;

    // 0x18050a0a9: and eax, edx
    *(bytes<0>*)<sym> = t814;

    // 0x18050a0ab: shr ecx, 0x18
    *(bytes<0>*)<sym> = t815;

    // 0x18050a0b0: cmp edi, esi
    *(bytes<0>*)<sym> = t816;

    // 0x18050a0b5: add ecx, edx
    *(bytes<0>*)<sym> = t817;

    // 0x18050a0b7: cmp esi, eax
    *(bytes<0>*)<sym> = t818;

    // 0x18050a0bb: sbb esi, 0
    *(bytes<0>*)<sym> = t819;

    // 0x18050a0ca: test ecx, ecx
    *(bytes<0>*)<sym> = v12537;

    // 0x18050a0d0: and edi, edx
    *(bytes<0>*)<sym> = t820;

    // 0x18050a0d2: cmp ecx, esi
    *(bytes<0>*)<sym> = t821;

    // 0x18050a0e5: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t822;
    *(uint8_t*)0x7fff001fee2e = t823;
    *(uint8_t*)0x7fff001fee2d = t824;
    *(uint8_t*)0x7fff001fee2c = t825;
    *(uint8_t*)0x7fff001fee2b = t640;
    *(uint8_t*)0x7fff001fee2a = t641;
    *(uint8_t*)0x7fff001fee29 = t642;
    *(uint64_t*)0x7fff001fee28 = v12617;

    // 0x18050a0f4: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fed9b = t640;
    *(uint8_t*)0x7fff001fed9a = t641;
    *(uint8_t*)0x7fff001fed99 = t642;
    *(uint8_t*)0x7fff001fed98 = t643;
    *(uint32_t*)0x7fff001fed98 = v6887;

    // 0x18050a0f7: movzx esi, di
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x18050a198: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v12836;

    // 0x18050a248: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a24f: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a273: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a28b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18050a2a3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x60;
    *(uint8_t*)0x7fff001fedd6 = 0x70;
    *(uint8_t*)0x7fff001fedd5 = 0x4a;
    *(uint8_t*)0x7fff001fedd4 = 0x8b;
    *(uint8_t*)0x7fff001fedd3 = 0xef;
    *(uint8_t*)0x7fff001fedd2 = 0x5e;
    *(uint8_t*)0x7fff001fedd1 = 0x3c;
    *(uint64_t*)0x7fff001fedd0 = v13220;

    // 0x18050a2ae: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = 0x60;
    *(uint8_t*)0x7fff001fee46 = 0x70;
    *(uint8_t*)0x7fff001fee45 = 0x4a;
    *(uint8_t*)0x7fff001fee44 = 0x8b;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0x5e;
    *(uint8_t*)0x7fff001fee41 = 0x3c;
    *(uint64_t*)0x7fff001fee40 = v13220;

    // 0x18050a2b8: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t828;
    *(uint8_t*)0x7fff001fee7e = t829;
    *(uint8_t*)0x7fff001fee7d = t830;
    *(uint8_t*)0x7fff001fee7c = t831;
    *(uint8_t*)0x7fff001fee7b = t832;
    *(uint8_t*)0x7fff001fee7a = t833;
    *(uint8_t*)0x7fff001fee79 = t834;
    *(uint64_t*)0x7fff001fee78 = v13246;

    // 0x18050a2c0: mov qword ptr [rdx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t835;
    *(uint8_t*)0x7fff001feebe = t836;
    *(uint8_t*)0x7fff001feebd = t837;
    *(uint8_t*)0x7fff001feebc = t838;
    *(uint8_t*)0x7fff001feebb = t839;
    *(uint8_t*)0x7fff001feeba = t840;
    *(uint8_t*)0x7fff001feeb9 = t841;
    *(uint64_t*)0x7fff001feeb8 = v13259;

    // 0x18050a2c4: mov qword ptr [rdx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xdd;
    *(uint64_t*)0x7fff001feec0 = v12447;

    // 0x18050a2cf: mov qword ptr [rdx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13283;

    // 0x18050a2d6: mov qword ptr [rdx + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t842;
    *(uint8_t*)0x7fff001fef0e = t843;
    *(uint8_t*)0x7fff001fef0d = t844;
    *(uint8_t*)0x7fff001fef0c = t845;
    *(uint8_t*)0x7fff001fef0b = t846;
    *(uint8_t*)0x7fff001fef0a = t847;
    *(uint8_t*)0x7fff001fef09 = t848;
    *(uint64_t*)0x7fff001fef08 = v13009;

    // 0x18050a38f: mov qword ptr [rdx + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t849;
    *(uint8_t*)0x7fff001fef36 = t850;
    *(uint8_t*)0x7fff001fef35 = t851;
    *(uint8_t*)0x7fff001fef34 = t852;
    *(uint8_t*)0x7fff001fef33 = t853;
    *(uint8_t*)0x7fff001fef32 = t854;
    *(uint8_t*)0x7fff001fef31 = t855;
    *(uint64_t*)0x7fff001fef30 = v13527;

    // 0x18050a435: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13678;

    // 0x18050a46a: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13741;

    // 0x18050a4ac: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13842;

    // 0x18050a503: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v13977;

    // 0x18050a56e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14094;

    // 0x1803beb0d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1803beb12;

    // 0x1803beb1a: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1803beb1f;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t856;
    *(uint8_t*)0x7fff001feff6 = t857;
    *(uint8_t*)0x7fff001feff5 = t858;
    *(uint8_t*)0x7fff001feff4 = t859;
    *(uint8_t*)0x7fff001feff3 = t860;
    *(uint8_t*)0x7fff001feff2 = t861;
    *(uint8_t*)0x7fff001feff1 = t862;
    *(uint64_t*)0x7fff001feff0 = v14301;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t863;
    *(uint8_t*)0x7fff001fefee = t864;
    *(uint8_t*)0x7fff001fefed = t865;
    *(uint8_t*)0x7fff001fefec = t866;
    *(uint8_t*)0x7fff001fefeb = t867;
    *(uint8_t*)0x7fff001fefea = t868;
    *(uint8_t*)0x7fff001fefe9 = t869;
    *(uint64_t*)0x7fff001fefe8 = v14305;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t870;
    *(uint8_t*)0x7fff001fefe6 = t871;
    *(uint8_t*)0x7fff001fefe5 = t872;
    *(uint8_t*)0x7fff001fefe4 = t873;
    *(uint8_t*)0x7fff001fefe3 = t874;
    *(uint8_t*)0x7fff001fefe2 = t875;
    *(uint8_t*)0x7fff001fefe1 = t876;
    *(uint64_t*)0x7fff001fefe0 = v14321;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t877;
    *(uint8_t*)0x7fff001fefde = t878;
    *(uint8_t*)0x7fff001fefdd = t879;
    *(uint8_t*)0x7fff001fefdc = t880;
    *(uint8_t*)0x7fff001fefdb = t881;
    *(uint8_t*)0x7fff001fefda = t882;
    *(uint8_t*)0x7fff001fefd9 = t883;
    *(uint64_t*)0x7fff001fefd8 = v14279;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t884;
    *(uint8_t*)0x7fff001fefd6 = t885;
    *(uint8_t*)0x7fff001fefd5 = t886;
    *(uint8_t*)0x7fff001fefd4 = t887;
    *(uint8_t*)0x7fff001fefd3 = t888;
    *(uint8_t*)0x7fff001fefd2 = t889;
    *(uint8_t*)0x7fff001fefd1 = t890;
    *(uint64_t*)0x7fff001fefd0 = v14313;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x6946d0553ec2c92: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t891;
    *(uint8_t*)0x4d1082ed796ee194 = t891;

    // 0x6946d0553ec2c94: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t892;
    *(uint8_t*)0x4d1082ed796ee194 = t892;

    // 0x6946d0553ec2c96: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t893;
    *(uint8_t*)0x4d1082ed796ee194 = t893;

    // 0x6946d0553ec2c98: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t894;
    *(uint8_t*)0x4d1082ed796ee194 = t894;

    // 0x6946d0553ec2c9a: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t895;
    *(uint8_t*)0x4d1082ed796ee194 = t895;

    // 0x6946d0553ec2c9c: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t896;
    *(uint8_t*)0x4d1082ed796ee194 = t896;

    // 0x6946d0553ec2c9e: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t897;
    *(uint8_t*)0x4d1082ed796ee194 = t897;

    // 0x6946d0553ec2ca0: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t898;
    *(uint8_t*)0x4d1082ed796ee194 = t898;

    // 0x6946d0553ec2ca2: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t899;
    *(uint8_t*)0x4d1082ed796ee194 = t899;

    // 0x6946d0553ec2ca4: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t900;
    *(uint8_t*)0x4d1082ed796ee194 = t900;

    // 0x6946d0553ec2ca6: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t901;
    *(uint8_t*)0x4d1082ed796ee194 = t901;

    // 0x6946d0553ec2ca8: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t902;
    *(uint8_t*)0x4d1082ed796ee194 = t902;

    // 0x6946d0553ec2caa: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t903;
    *(uint8_t*)0x4d1082ed796ee194 = t903;

    // 0x6946d0553ec2cac: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t904;
    *(uint8_t*)0x4d1082ed796ee194 = t904;

    // 0x6946d0553ec2cae: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t905;
    *(uint8_t*)0x4d1082ed796ee194 = t905;

    // 0x6946d0553ec2cb0: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t906;
    *(uint8_t*)0x4d1082ed796ee194 = t906;

    // 0x6946d0553ec2cb2: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t907;
    *(uint8_t*)0x4d1082ed796ee194 = t907;

    // 0x6946d0553ec2cb4: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t908;
    *(uint8_t*)0x4d1082ed796ee194 = t908;

    // 0x6946d0553ec2cb6: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t909;
    *(uint8_t*)0x4d1082ed796ee194 = t909;

    // 0x6946d0553ec2cb8: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t910;
    *(uint8_t*)0x4d1082ed796ee194 = t910;

    // 0x6946d0553ec2cba: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t911;
    *(uint8_t*)0x4d1082ed796ee194 = t911;

    // 0x6946d0553ec2cbc: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t912;
    *(uint8_t*)0x4d1082ed796ee194 = t912;

    // 0x6946d0553ec2cbe: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t913;
    *(uint8_t*)0x4d1082ed796ee194 = t913;

    // 0x6946d0553ec2cc0: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t914;
    *(uint8_t*)0x4d1082ed796ee194 = t914;

    // 0x6946d0553ec2cc2: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t915;
    *(uint8_t*)0x4d1082ed796ee194 = t915;

    // 0x6946d0553ec2cc4: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t916;
    *(uint8_t*)0x4d1082ed796ee194 = t916;

    // 0x6946d0553ec2cc6: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t917;
    *(uint8_t*)0x4d1082ed796ee194 = t917;

    // 0x6946d0553ec2cc8: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t918;
    *(uint8_t*)0x4d1082ed796ee194 = t918;

    // 0x6946d0553ec2cca: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t919;
    *(uint8_t*)0x4d1082ed796ee194 = t919;

    // 0x6946d0553ec2ccc: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t920;
    *(uint8_t*)0x4d1082ed796ee194 = t920;

    // 0x6946d0553ec2cce: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t921;
    *(uint8_t*)0x4d1082ed796ee194 = t921;

    // 0x6946d0553ec2cd0: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t922;
    *(uint8_t*)0x4d1082ed796ee194 = t922;

    // 0x6946d0553ec2cd2: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t923;
    *(uint8_t*)0x4d1082ed796ee194 = t923;

    // 0x6946d0553ec2cd4: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t924;
    *(uint8_t*)0x4d1082ed796ee194 = t924;

    // 0x6946d0553ec2cd6: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t925;
    *(uint8_t*)0x4d1082ed796ee194 = t925;

    // 0x6946d0553ec2cd8: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t926;
    *(uint8_t*)0x4d1082ed796ee194 = t926;

    // 0x6946d0553ec2cda: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t927;
    *(uint8_t*)0x4d1082ed796ee194 = t927;

    // 0x6946d0553ec2cdc: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t928;
    *(uint8_t*)0x4d1082ed796ee194 = t928;

    // 0x6946d0553ec2cde: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t929;
    *(uint8_t*)0x4d1082ed796ee194 = t929;

    // 0x6946d0553ec2ce0: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t930;
    *(uint8_t*)0x4d1082ed796ee194 = t930;

    // 0x6946d0553ec2ce2: add byte ptr [rax], al
    *(uint8_t*)0x4d1082ed796ee194 = t931;
    *(uint8_t*)0x4d1082ed796ee194 = t931;
```
