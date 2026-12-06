# Devirtualized pseudocode — chain driver_14046111d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046111d` |
| seed | `0xdda9df49ec2ba06c` |
| insns_emulated | `4000` |
| expected_insns | `1590` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1258` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1477 |
| raw mem_writes | 6121 |
| stmts after lifting | 2982 |
| constant-only writes before fold | 1445 |
| constant-only writes after fold  | 1445 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 844 |
| CSE duplicate RHS avoided | 95 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xc5
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x125a
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2792)
    t2 = (v2850 - v2841)
    t3 = (v2877 * v2794)
    t4 = zext<?>(v2883)
    t5 = (v2888 ^ v2886)
    t6 = (v2892 * v2886)
    t7 = (v2903 >> 0x3c)
    t8 = (v2912 >> 0x20)
    t9 = (v2914 >> (zext<64>(extract<7:0>(v2905)) & 0x3f))
   t10 = (v2928 + v2869)
   t11 = (v2921 ^ v2899)
   t12 = (v2938 * v2886)
   t13 = (v2951 ^ v2949)
   t14 = (v2953 * v2949)
   t15 = (v2964 >> 0x3c)
   t16 = (v2973 >> 0x20)
   t17 = (v2975 >> (zext<64>(extract<7:0>(v2966)) & 0x3f))
   t18 = (v2982 ^ v2960)
   t19 = (v2989 * v2949)
   t20 = (v2945 ^ v2996)
   t21 = (v3009 ^ v3007)
   t22 = (v3024 * v3007)
   t23 = (v3035 >> 0x3c)
   t24 = (v3044 >> 0x20)
   t25 = (v3046 >> (zext<64>(extract<7:0>(v3037)) & 0x3f))
   t26 = (v3060 ^ v3000)
   t27 = (v3053 ^ v3031)
   t28 = (v3069 * v3007)
   t29 = (v3076 ^ v2996)
   t30 = (v3087 ^ v3080)
   t31 = (v3089 | v3062)
   t32 = (v3105 ^ v3103)
   t33 = (v3107 * v3103)
   t34 = (v3118 >> 0x3c)
   t35 = (v3127 >> 0x20)
   t36 = (v3129 >> (zext<64>(extract<7:0>(v3120)) & 0x3f))
   t37 = (v3136 ^ v3114)
   t38 = (v3143 * v3103)
   t39 = (v3150 ^ v2996)
   t40 = (v3161 ^ v3154)
   t41 = (v3172 - v3170)
   t42 = (v3163 | v3096)
   t43 = concat(extract<63:8>(v3195), ((v3200 == 0) ? 0x1 : 0x0))
   t44 = zext<?>(v3204)
   t45 = zext<?>(v3207)
   t46 = zext<?>(v3215)
   t47 = zext<?>(v3218)
   t48 = zext<?>(v3230)
   t49 = zext<?>(v3238)
   t50 = zext<?>(v3241)
   t51 = zext<?>(v3249)
   t52 = zext<?>(v3263)
   t53 = concat(extract<63:16>(v3219), (extract<15:0>(v3218) + zext<?>(v3273)))
   t54 = zext<?>(v3287)
   t55 = zext<?>(v3296)
   t56 = concat(extract<63:8>(v3208), ((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)))
   t57 = concat(extract<63:8>(v3208), (((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20))
   t58 = concat(extract<63:8>(v3208), ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5))
   t59 = zext<?>(v3334)
   t60 = zext<?>(v3337)
   t61 = concat(extract<63:8>(v3345), (extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)))
   t62 = concat(extract<63:8>(v3345), ((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)))
   t63 = concat(extract<63:8>(v3345), (((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)))
   t64 = concat(extract<63:8>(v3345), ((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1))
   t65 = concat(extract<63:8>(v3345), (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0)))
   t66 = concat(extract<63:8>(v3382), (extract<7:0>(v3337) ^ (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0))))
   t67 = concat(extract<63:8>(v3382), ((extract<7:0>(v3337) ^ (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3337)))
   t68 = concat(extract<63:8>(v3382), (((extract<7:0>(v3337) ^ (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3337)) ^ (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0))))
   t69 = zext<?>(v3406)
   t70 = (v2930 * v3407)
   t71 = (v3420 + v2841)
   t72 = (v3432 + v3182)
   t73 = (v3434 + v3424)
   t74 = (v3553 - v2792)
   t75 = (v3566 - v3482)
   t76 = (v3593 + v3585)
   t77 = (v3424 - v3482)
   t78 = (v3607 - v3603)
   t79 = (v3623 + v3615)
   t80 = (v3482 + v2792)
   t81 = (v3633 + v3603)
   t82 = zext<?>(v3674)
   t83 = zext<?>(v3679)
   t84 = zext<?>(v3687)
   t85 = zext<?>(v3705)
   t86 = zext<?>(v3718)
   t87 = zext<?>(v3726)
   t88 = zext<?>(v3734)
   t89 = zext<?>(v3742)
   t90 = zext<?>(v3745)
   t91 = zext<?>(v3753)
   t92 = zext<?>(v3763)
   t93 = concat(extract<63:16>(v3764), (extract<15:0>(v3763) + zext<?>(v3773)))
   t94 = concat(extract<63:16>(v3754), ((extract<15:0>(v3753) + extract<15:0>(v3745)) + zext<?>(v3789)))
   t95 = zext<?>(v3803)
   t96 = zext<?>(v3812)
   t97 = zext<?>(v3820)
   t98 = concat(extract<63:8>(v3345), 0x1)
   t99 = concat(extract<63:8>(v3345), 0x5)
  t100 = zext<?>(v4030)
  t101 = concat(extract<63:8>(v4031), 0x4)
  t102 = concat(extract<63:8>(v4031), 0x9)
  t103 = zext<?>(v4049)
  t104 = concat(extract<63:8>(v4031), 0x48)
  t105 = concat(extract<63:8>(v4031), 0x4a)
  t106 = concat(extract<63:8>(v4050), 0x1)
  t107 = concat(extract<63:8>(v4050), 0x0)
  t108 = concat(extract<63:8>(v4031), 0xa)
  t109 = zext<?>(v5544)
  t110 = (v5599 - v5582)
  t111 = (v5615 + v5607)
  t112 = (v5582 + v3174)
  t113 = (v5658 + v5650)
  t114 = (v5617 * v5668)
  t115 = (v5660 + v5670)
  t116 = (v5693 - v5691)
  t117 = (v5695 - v5684)
  t118 = (v5713 + v5711)
  t119 = (v5732 - v5725)
  t120 = (v5742 + v5734)
  t121 = (v5756 - v5752)
  t122 = (v5772 + v5764)
  t123 = (v5744 * v5668)
  t124 = (v5774 + v5784)
  t125 = (v5684 + v5691)
  t126 = (v5796 + v5752)
  t127 = zext<?>(v5832)
  t128 = (v5843 & v5841)
  t129 = zext<?>(v5869)
  t130 = (v5870 << 0x23)
  t131 = (v5878 | v5845)
  t132 = (v5892 - v5885)
  t133 = (v5885 - v5830)
  t134 = (v5894 * v5782)
  t135 = (v5910 + v5902)
  t136 = zext<?>(v5924)
  t137 = concat(extract<63:8>(v5925), (extract<7:0>(v5922) | 0x3))
  t138 = zext<?>(v5934)
  t139 = concat(extract<63:8>(v5935), (extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)))
  t140 = zext<?>(v5951)
  t141 = concat(extract<63:8>(v5952), (extract<7:0>(v5922) & 0x7))
  t142 = concat(extract<63:8>(v5937), (extract<7:0>((0x3 + v5922)) & 0x7))
  t143 = zext<?>(v5968)
  t144 = concat(extract<63:8>(v5969), ((extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)) & 0x7))
  t145 = concat(extract<63:8>(v5935), ((extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)) << 0x3))
  t146 = concat(extract<63:8>(v5952), (((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v5952), ((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) - zext<?>(v5997)))
  t148 = concat(extract<63:8>(v5952), (((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) - zext<?>(v5997)) << 0x6))
  t149 = concat(extract<63:8>(v5935), (((extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)) << 0x3) & 0x38))
  t150 = concat(extract<63:8>(v5935), ((((extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)) << 0x3) & 0x38) | (((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) - zext<?>(v5997)) << 0x6)))
  t151 = zext<?>(v6032)
  t152 = concat(extract<63:8>(v6040), (extract<7:0>(v6032) & v5575))
  t153 = zext<?>(v6049)
  t154 = zext<?>(v6054)
  t155 = concat(extract<63:8>(v6050), (extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))))
  t156 = concat(extract<63:8>(v6065), (extract<7:0>(v6032) & 0x7))
  t157 = concat(extract<63:8>(v6052), (extract<7:0>((v6033 + v5833)) & 0x7))
  t158 = concat(extract<63:8>(v6081), (v5575 >> 0x3))
  t159 = zext<?>(v6092)
  t160 = concat(extract<63:8>(v6100), (extract<7:0>(v6092) & 0x7))
  t161 = concat(extract<63:8>(v6093), (extract<7:0>(v6092) + (v5575 >> 0x3)))
  t162 = zext<?>(v6117)
  t163 = concat(extract<63:8>(v6118), ((extract<7:0>(v6032) & v5575) >> 0x2))
  t164 = concat(extract<63:8>(v6065), (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v6050), ((extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))) & 0x7))
  t166 = concat(extract<63:8>(v6052), (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v6093), ((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)))
  t168 = zext<?>(v6162)
  t169 = concat(extract<63:8>(v6093), (((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)))
  t170 = concat(extract<63:8>(v6093), ((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)))
  t171 = zext<?>(v6181)
  t172 = concat(extract<63:8>(v6093), (((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) << 0x3))
  t173 = concat(extract<63:8>(v6093), ((((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))) & 0x7)))
  t174 = concat(extract<63:8>(v6163), (((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) & 0x7))
  t175 = concat(extract<63:8>(v6182), (((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) & 0x7))
  t176 = concat(extract<63:8>(v6212), (v5575 >> 0x6))
  t177 = concat(extract<63:8>(v6033), (extract<7:0>(v6032) >> 0x6))
  t178 = concat(extract<63:8>(v6040), ((extract<7:0>(v6032) & v5575) >> 0x5))
  t179 = concat(extract<63:8>(v6100), (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v6081), ((v5575 >> 0x3) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v6081), ((v6258 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v6081), (((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v6081), ((((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) | (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0)))
  t184 = concat(extract<63:8>(v6100), (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6118), (((extract<7:0>(v6032) & v5575) >> 0x2) + (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v6118), -((((extract<7:0>(v6032) & v5575) >> 0x2) + (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0))))
  t187 = concat(extract<63:8>(v6118), ((v6307 == 1) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v6118), (((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)))
  t189 = concat(extract<63:8>(v6118), ((((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) | (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v6118), (((((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) | (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6032) & v5575) >> 0x5)))
  t191 = concat(extract<63:8>(v6033), ((extract<7:0>(v6032) >> 0x6) + (v5575 >> 0x6)))
  t192 = concat(extract<63:8>(v6033), (((extract<7:0>(v6032) >> 0x6) + (v5575 >> 0x6)) + ((((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) | (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0))))
  t193 = concat(extract<63:8>(v6033), ((((extract<7:0>(v6032) >> 0x6) + (v5575 >> 0x6)) + ((((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) | (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0))) - (((((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) | (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6032) & v5575) >> 0x5))))
  t194 = concat(extract<63:8>(v6033), (((((extract<7:0>(v6032) >> 0x6) + (v5575 >> 0x6)) + ((((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) | (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0))) - (((((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) | (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6032) & v5575) >> 0x5))) << 0x6))
  t195 = concat(extract<63:8>(v6093), (((((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))) & 0x7)) & 0x3f))
  t196 = concat(extract<63:8>(v6093), ((((((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))) & 0x7)) & 0x3f) | (((((extract<7:0>(v6032) >> 0x6) + (v5575 >> 0x6)) + ((((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) | (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0))) - (((((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) | (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6032) & v5575) >> 0x5))) << 0x6)))
  t197 = zext<?>(v6386)
  t198 = zext<?>(v6391)
  t199 = zext<?>(v6399)
  t200 = zext<?>(v6408)
  t201 = zext<?>(v6424)
  t202 = zext<?>(v6435)
  t203 = zext<?>(v6443)
  t204 = zext<?>(v6464)
  t205 = concat(0x0, (((~(v6481) & ~(v6485)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6489)
  t207 = zext<?>(v6500)
  t208 = concat(extract<63:16>(v6490), (extract<15:0>(v6489) - zext<?>(v6510)))
  t209 = zext<?>(v6524)
  t210 = zext<?>(v6527)
  t211 = zext<?>(v6535)
  t212 = zext<?>(v6543)
  t213 = zext<?>(v6553)
  t214 = concat(extract<63:8>(v6387), ((v6566 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((((~(v6481) & ~(v6485)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)))
  t216 = concat(0x0, (((((~(v6481) & ~(v6485)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6553)))
  t217 = concat(0x0, ((((((~(v6481) & ~(v6485)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6553)) - zext<?>(v6587)))
  t218 = zext<?>(v6602)
  t219 = zext<?>(v6605)
  t220 = zext<?>(v6615)
  t221 = zext<?>(v6663)
  t222 = (v6842 + v6963)
  t223 = (v6842 + v3566)
  t224 = (v6963 - v6977)
  t225 = (v6994 + v6992)
  t226 = (v6967 - v7004)
  t227 = (v7004 + v6833)
  t228 = (v6996 * v3407)
  t229 = (v7032 - v7016)
  t230 = (v7034 + v7028)
  t231 = (v7042 - v7024)
  t232 = (v7058 + v7050)
  t233 = (v7016 + v2792)
  t234 = (v7068 + v7024)
  t235 = (v6977 + v3174)
  t236 = (v7185 + v7177)
  t237 = (v7187 + v7028)
  t238 = zext<?>(v7215)
  t239 = zext<?>(v7222)
  t240 = zext<?>(v7243)
  t241 = concat(extract<63:16>(v7244), (extract<15:0>(v7243) + zext<?>(v7253)))
  t242 = zext<?>(v7267)
  t243 = zext<?>(v7275)
  t244 = zext<?>(v7283)
  t245 = zext<?>(v7291)
  t246 = zext<?>(v7301)
  t247 = concat(extract<63:8>(v7302), (extract<7:0>(v7301) + zext<?>(v7311)))
  t248 = zext<?>(v7327)
  t249 = zext<?>(v7336)
  t250 = zext<?>(v7339)
  t251 = zext<?>(v7347)
  t252 = (v7370 ^ v7366)
  t253 = (v7372 * v7366)
  t254 = (v7383 >> 0x3c)
  t255 = (v7392 >> 0x20)
  t256 = (v7394 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t257 = (v7410 ^ v7408)
  t258 = (v7412 * v7408)
  t259 = (v7423 >> 0x3c)
  t260 = (v7432 >> 0x20)
  t261 = (v7434 >> (zext<64>(extract<7:0>(v7425)) & 0x3f))
  t262 = (v7401 ^ v7379)
  t263 = (v7448 * v7366)
  t264 = (v7441 ^ v7419)
  t265 = (v7459 * v7408)
  t266 = (v7472 ^ v7470)
  t267 = (v7474 * v7470)
  t268 = (v7485 >> 0x3c)
  t269 = (v7494 >> 0x20)
  t270 = (v7496 >> (zext<64>(extract<7:0>(v7487)) & 0x3f))
  t271 = (v7503 ^ v7481)
  t272 = (v7510 * v7470)
  t273 = (v7517 ^ v7466)
  t274 = (v7530 ^ v7528)
  t275 = (v7534 * v7528)
  t276 = (v7545 >> 0x3c)
  t277 = (v7554 >> 0x20)
  t278 = (v7556 >> (zext<64>(extract<7:0>(v7547)) & 0x3f))
  t279 = (v7570 ^ v7521)
  t280 = (v7563 ^ v7541)
  t281 = (v7579 * v7528)
  t282 = (v7586 ^ v7466)
  t283 = (v7597 ^ v7590)
  t284 = (v7455 ^ v7466)
  t285 = (v7624 + v7606)
  t286 = (v7599 | v7572)
  t287 = concat(0x0, ((v7646 == 1) ? 0x1 : 0x0))
  t288 = (v7663 ^ v7661)
  t289 = (v7665 * v7661)
  t290 = (v7676 >> 0x3c)
  t291 = (v7685 >> 0x20)
  t292 = (v7687 >> (zext<64>(extract<7:0>(v7678)) & 0x3f))
  t293 = (v7694 ^ v7672)
  t294 = (v7714 * v7661)
  t295 = (v7721 ^ v7466)
  t296 = (v7732 ^ v7725)
  t297 = concat(0x0, ((v7746 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v7799)
  t299 = (v7626 * v7800)
  t300 = (v7851 - v7847)
  t301 = (v7861 + v7853)
  t302 = (v7871 + v7847)
  t303 = (v8000 - v7875)
  t304 = (v8356 - v7875)
  t305 = (v8358 - v8027)
  t306 = (v8427 + v8377)
  t307 = (v8527 + v7875)
  t308 = (v8542 - v8540)
  t309 = (v8774 ^ v8770)
  t310 = (v8776 * v8770)
  t311 = (v8787 >> 0x3c)
  t312 = (v8796 >> 0x20)
  t313 = (v8798 >> (zext<64>(extract<7:0>(v8789)) & 0x3f))
  t314 = (v8814 ^ v8812)
  t315 = (v8816 * v8812)
  t316 = (v8827 >> 0x3c)
  t317 = (v8836 >> 0x20)
  t318 = (v8838 >> (zext<64>(extract<7:0>(v8829)) & 0x3f))
  t319 = (v8805 ^ v8783)
  t320 = (v8852 * v8770)
  t321 = (v8845 ^ v8823)
  t322 = (v8863 * v8812)
  t323 = (v8870 ^ v8859)
  t324 = (v8881 ^ v8874)
  t325 = (v8892 ^ v8890)
  t326 = (v8894 * v8890)
  t327 = (v8905 >> 0x3c)
  t328 = (v8914 >> 0x20)
  t329 = (v8916 >> (zext<64>(extract<7:0>(v8907)) & 0x3f))
  t330 = (v8923 ^ v8901)
  t331 = (v8930 * v8890)
  t332 = (v8937 ^ v8859)
  t333 = (v8948 ^ v8941)
  t334 = (v8950 | v8883)
  t335 = (v8772 ^ v8964)
  t336 = (v8966 * v8964)
  t337 = (v8977 >> 0x3c)
  t338 = (v8986 >> 0x20)
  t339 = (v8988 >> (zext<64>(extract<7:0>(v8979)) & 0x3f))
  t340 = (v8995 ^ v8973)
  t341 = (v9002 * v8964)
  t342 = (v9009 ^ v8859)
  t343 = (v9020 ^ v9013)
  t344 = (v9022 | v8957)
  t345 = concat(0x0, ((v9041 == 0) ? 0x1 : 0x0))
  t346 = (v9053 * v7100)
  t347 = (v9059 * v9067)
  t348 = (v9055 - v9069)
  t349 = (v9220 - v7875)
  t350 = (v9222 - v8027)
  t351 = (v9254 + v9246)
  t352 = concat(extract<63:8>(v9264), 0x0)
  t353 = (v9293 - v9285)
  t354 = (v7875 + v3828)
  t355 = (v9303 + v8527)
  t356 = (v9335 + v9327)
  t357 = (v9383 - v9390)
  t358 = (v9400 + v9392)
  t359 = (v9390 + v9410)
  t360 = (v9422 - v9414)
  t361 = (v9474 * v9476)
  t362 = (v9482 * v9476)
  t363 = (v9624 + v7606)
  t364 = (v9626 * v9067)
  t365 = (v9638 - v9634)
  t366 = (v9648 + v9640)
  t367 = (v9634 + v9658)
  t368 = (v8349 - v9673)
  t369 = (v9683 + v9675)
  t370 = (v9718 - v9710)
  t371 = (v9213 - v9745)
  t372 = (v9761 + v9753)
  t373 = -(v9745)
  t374 = (v9802 + v9794)
  t375 = -(v9966)
  t376 = (v10025 - v10023)
  t377 = (v10035 + v10023)
  t378 = (v10045 - v10039)
  t379 = (v10075 * v10043)
  t380 = (v10077 - v10067)
  t381 = -(v10067)
  t382 = (v10131 * v10133)
  t383 = (v10161 * v2794)
  t384 = (v10163 + v10169)
  t385 = (v10177 * v9067)
  t386 = (v10185 * v10133)
  t387 = (v10197 * v10195)
  t388 = (v10199 + v10135)
  t389 = (v10191 * v10211)
  t390 = (v10226 * v10133)
  t391 = (v10219 + v10228)
  t392 = (v10240 + v10232)
  t393 = (v10250 * v10133)
  t394 = (v10133 * v10195)
  t395 = (v10252 + v10213)
  t396 = (v10213 - v10270)
  t397 = (v10242 + v10274)
  t398 = (v10256 + v10274)
  t399 = (v10290 - v10307)
  t400 = (v10270 + v10203)
  t401 = (v10323 + v10307)
  t402 = (v10347 * v7100)
  t403 = (v10349 + v9069)
  t404 = (v10367 - v10363)
  t405 = (v10369 - v10377)
  t406 = (v10391 + v10389)
  t407 = (v10353 + v10363)
  t408 = (v10411 - v10409)
  t409 = (v10401 + v10377)
  t410 = (v10413 - v10377)
  t411 = (v10624 * v7348)
  t412 = (v10169 - v10187)
  t413 = (v10638 + v10630)
  t414 = (v10630 - v10650)
  t415 = (v10664 * v10666)
  t416 = (v10666 + v10654)
  t417 = (v10654 - v10680)
  t418 = (v10668 + v10684)
  t419 = (v10626 + v10684)
  t420 = (v10684 + v2879)
  t421 = (v10187 + v10143)
  t422 = (v10716 + v10662)
  t423 = (v10724 + v10680)
  t424 = (v10792 + v10784)
  t425 = (v9634 + v3828)
  t426 = (v10814 + v9658)
  t427 = (v10854 + v10846)
  t428 = (v10879 | v7641)
  t429 = concat(0x0, ((v10886 == 0) ? 0x1 : 0x0))
  t430 = (v10997 | v10648)
  t431 = (v11006 * v10999)
  t432 = (v11008 + v3880)
  t433 = (v11020 * v10999)
  t434 = (v11026 + v11022)
  t435 = (v11022 - v11036)
  t436 = (v11048 + v11040)
  t437 = (v11070 + v11062)
  t438 = (v11092 + v11084)
  t439 = (v11036 + v11012)
  t440 = (v11138 + v11130)
  t441 = (v11140 + v10890)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2054)
  t457 = extract<55:48>(v2054)
  t458 = extract<47:40>(v2054)
  t459 = extract<39:32>(v2054)
  t460 = extract<31:24>(v2054)
  t461 = extract<23:16>(v2054)
  t462 = extract<15:8>(v2054)
  t463 = extract<63:56>(v2058)
  t464 = extract<55:48>(v2058)
  t465 = extract<47:40>(v2058)
  t466 = extract<39:32>(v2058)
  t467 = extract<31:24>(v2058)
  t468 = extract<23:16>(v2058)
  t469 = extract<15:8>(v2058)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2053)
  t485 = extract<55:48>(v2053)
  t486 = extract<47:40>(v2053)
  t487 = extract<39:32>(v2053)
  t488 = extract<31:24>(v2053)
  t489 = extract<23:16>(v2053)
  t490 = extract<15:8>(v2053)
  t491 = extract<63:56>(v2055)
  t492 = extract<55:48>(v2055)
  t493 = extract<47:40>(v2055)
  t494 = extract<39:32>(v2055)
  t495 = extract<31:24>(v2055)
  t496 = extract<23:16>(v2055)
  t497 = extract<15:8>(v2055)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<63:56>(v2403)
  t506 = extract<55:48>(v2403)
  t507 = extract<47:40>(v2403)
  t508 = extract<39:32>(v2403)
  t509 = extract<31:24>(v2403)
  t510 = extract<23:16>(v2403)
  t511 = extract<15:8>(v2403)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v2794)
  t527 = extract<55:48>(v2794)
  t528 = extract<47:40>(v2794)
  t529 = extract<39:32>(v2794)
  t530 = extract<31:24>(v2794)
  t531 = extract<23:16>(v2794)
  t532 = extract<15:8>(v2794)
  t533 = extract<63:56>(v2850)
  t534 = extract<55:48>(v2850)
  t535 = extract<47:40>(v2850)
  t536 = extract<39:32>(v2850)
  t537 = extract<31:24>(v2850)
  t538 = extract<23:16>(v2850)
  t539 = extract<15:8>(v2850)
  t540 = extract<31:0>(v2879)
  t541 = extract<63:56>(v2890)
  t542 = extract<55:48>(v2890)
  t543 = extract<47:40>(v2890)
  t544 = extract<39:32>(v2890)
  t545 = extract<31:24>(v2879)
  t546 = extract<23:16>(v2879)
  t547 = extract<15:8>(v2879)
  t548 = extract<63:56>(v3174)
  t549 = extract<55:48>(v3174)
  t550 = extract<47:40>(v3174)
  t551 = extract<39:32>(v3174)
  t552 = extract<31:24>(v3174)
  t553 = extract<23:16>(v3174)
  t554 = extract<15:8>(v3174)
  t555 = (v3204 >> 0x1a)
  t556 = (v3215 >> 0xd)
  t557 = (v3218 & 0x1fff)
  t558 = (v3238 & 0x1fff)
  t559 = extract<31:0>((0x1 + v2879))
  t560 = extract<63:56>(v2879)
  t561 = extract<55:48>(v2879)
  t562 = extract<47:40>(v2879)
  t563 = extract<39:32>(v2879)
  t564 = (v3249 & 0x1fff)
  t565 = (extract<15:0>(v3263) - extract<15:0>(v3241))
  t566 = (extract<31:0>(v3279) + 0x1ffc)
  t567 = (v3287 & 0x1fff)
  t568 = (extract<15:0>(v3296) - extract<15:0>(v3230))
  t569 = (v3334 >> 0x1f)
  t570 = (((extract<7:0>(v3337) ^ (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3337)) ^ (((((extract<7:0>(v3337) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) & extract<7:0>(v3337)) ^ ((((extract<7:0>(v3207) + 0xff) + zext<?>(v3306)) & 0x20) >> 0x5)) ^ 0x1) & ((v3200 == 0) ? 0x1 : 0x0)))
  t571 = zext<?>(v3405)
  t572 = extract<63:56>(v3407)
  t573 = extract<55:48>(v3407)
  t574 = extract<47:40>(v3407)
  t575 = extract<39:32>(v3407)
  t576 = extract<31:24>(v3406)
  t577 = extract<23:16>(v3406)
  t578 = extract<15:8>(v3406)
  t579 = extract<63:56>(v2792)
  t580 = extract<55:48>(v2792)
  t581 = extract<47:40>(v2792)
  t582 = extract<39:32>(v2792)
  t583 = extract<31:24>(v2792)
  t584 = extract<23:16>(v2792)
  t585 = extract<15:8>(v2792)
  t586 = extract<63:56>(v3566)
  t587 = extract<55:48>(v3566)
  t588 = extract<47:40>(v3566)
  t589 = extract<39:32>(v3566)
  t590 = extract<31:24>(v3566)
  t591 = extract<23:16>(v3566)
  t592 = extract<15:8>(v3566)
  t593 = extract<63:56>(v3653)
  t594 = extract<55:48>(v3653)
  t595 = extract<47:40>(v3653)
  t596 = extract<39:32>(v3653)
  t597 = extract<31:24>(v3653)
  t598 = extract<23:16>(v3653)
  t599 = extract<15:8>(v3653)
  t600 = extract<31:0>(v2403)
  t601 = (v3674 & extract<31:0>(v3672))
  t602 = extract<31:0>((v3675 + v3672))
  t603 = extract<63:56>(v3672)
  t604 = extract<55:48>(v3672)
  t605 = extract<47:40>(v3672)
  t606 = extract<39:32>(v3672)
  t607 = extract<31:24>(v3672)
  t608 = extract<23:16>(v3672)
  t609 = extract<15:8>(v3672)
  t610 = (v3687 - v3679)
  t611 = (v3674 & 0x1fffff)
  t612 = (v3687 & 0x1fffff)
  t613 = (v3705 & 0x1fffff)
  t614 = extract<31:0>(v3690)
  t615 = (v3742 >> 0x15)
  t616 = (v3674 >> 0x15)
  t617 = (v3753 & v3745)
  t618 = (v3726 - v3734)
  t619 = (v3726 - v3718)
  t620 = (extract<31:0>(v3795) - extract<31:0>(v3779))
  t621 = (v3803 << 0x15)
  t622 = (v3812 | v3734)
  t623 = extract<63:56>(v3841)
  t624 = extract<55:48>(v3841)
  t625 = extract<47:40>(v3841)
  t626 = extract<39:32>(v3841)
  t627 = extract<31:24>(v3841)
  t628 = extract<23:16>(v3841)
  t629 = extract<15:8>(v3841)
  t630 = extract<63:56>(v3854)
  t631 = extract<55:48>(v3854)
  t632 = extract<47:40>(v3854)
  t633 = extract<39:32>(v3854)
  t634 = extract<31:24>(v3854)
  t635 = extract<23:16>(v3854)
  t636 = extract<15:8>(v3854)
  t637 = extract<63:56>(v3893)
  t638 = extract<55:48>(v3893)
  t639 = extract<47:40>(v3893)
  t640 = extract<39:32>(v3893)
  t641 = extract<31:24>(v3893)
  t642 = extract<23:16>(v3893)
  t643 = extract<15:8>(v3893)
  t644 = extract<63:56>(v3945)
  t645 = extract<55:48>(v3945)
  t646 = extract<47:40>(v3945)
  t647 = extract<39:32>(v3945)
  t648 = extract<31:24>(v3945)
  t649 = extract<23:16>(v3945)
  t650 = extract<15:8>(v3945)
  t651 = extract<31:0>(v4023)
  t652 = extract<31:0>(v4041)
  t653 = (0x56e4823f - v3820)
  t654 = extract<31:24>(v3820)
  t655 = extract<23:16>(v3820)
  t656 = extract<15:8>(v3820)
  t657 = extract<7:0>(v3820)
  t658 = zext<?>(v5575)
  t659 = (v5845 - v5839)
  t660 = zext<?>(v5863)
  t661 = extract<31:0>(v5922)
  t662 = extract<31:0>((0x3 + v5922))
  t663 = extract<31:0>(v5939)
  t664 = ((extract<7:0>(v5922) & 0x7) - (extract<7:0>((0x3 + v5922)) & 0x7))
  t665 = ((extract<7:0>((0x3 + v5922)) & 0x7) - ((extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)) & 0x7))
  t666 = (0x56e4823f >> (zext<32>(((((extract<7:0>((0x3 + v5922)) - (extract<7:0>(v5922) | 0x3)) << 0x3) & 0x38) | (((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) - zext<?>(v5997)) << 0x6))) & 0x1f))
  t667 = extract<31:0>((v6033 + v5833))
  t668 = extract<31:0>((v6042 + v6042))
  t669 = (v6032 >> 0x3)
  t670 = extract<31:0>(v6042)
  t671 = ((extract<7:0>(v6032) & 0x7) - (extract<7:0>((v6033 + v5833)) & 0x7))
  t672 = (((extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))) & 0x7) - (extract<7:0>((v6033 + v5833)) & 0x7))
  t673 = extract<31:0>(v6154)
  t674 = extract<31:0>(v6173)
  t675 = ((extract<7:0>(v6092) & 0x7) - (((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) & 0x7))
  t676 = (((v5575 >> 0x3) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) & 0x7)
  t677 = ((((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) & 0x7) - (((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) & 0x7))
  t678 = (-((((extract<7:0>(v6032) & v5575) >> 0x2) + (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0))) & 0x7)
  t679 = ((((((((extract<7:0>(v6092) + (v5575 >> 0x3)) + (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6032) & v5575) >> 0x2)) - (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6033 + v5833)) - extract<7:0>((v6042 + v6042))) & 0x7)) & 0x3f) | (((((extract<7:0>(v6032) >> 0x6) + (v5575 >> 0x6)) + ((((v6258 == 1) ? 0x1 : 0x0) & (((~(v6129) & ~(v6133)) == 1) ? 0x1 : 0x0)) | (((~(v6237) & ~(v6241)) == 1) ? 0x1 : 0x0))) - (((((v6307 == 1) ? 0x1 : 0x0) & (((~(v6146) & ~(v6150)) == 1) ? 0x1 : 0x0)) | (((~(v6278) & ~(v6282)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6032) & v5575) >> 0x5))) << 0x6))
  t680 = concat(v5572, v5573, v5574, v6381)
  t681 = (v6386 & v5832)
  t682 = (v6391 + v6391)
  t683 = extract<31:0>((v6387 + v5833))
  t684 = extract<63:56>(v5833)
  t685 = extract<55:48>(v5833)
  t686 = extract<47:40>(v5833)
  t687 = extract<39:32>(v5833)
  t688 = extract<31:24>(v5832)
  t689 = extract<23:16>(v5832)
  t690 = extract<15:8>(v5832)
  t691 = (v6408 - v6399)
  t692 = (v6408 & 0x1fff)
  t693 = (v6424 & 0x1fff)
  t694 = extract<63:56>(v6387)
  t695 = extract<55:48>(v6387)
  t696 = extract<47:40>(v6387)
  t697 = extract<39:32>(v6387)
  t698 = (v6386 >> 0xd)
  t699 = (extract<15:0>(v5832) - extract<15:0>(v6435))
  t700 = (v6464 + extract<31:0>(v6487))
  t701 = (v6489 & 0x1fff)
  t702 = (extract<15:0>(v6435) - extract<15:0>(v6443))
  t703 = extract<31:0>(v6516)
  t704 = (extract<31:0>(v6516) << 0xd)
  t705 = (v6527 | v6443)
  t706 = (v6524 & 0x1fff)
  t707 = (v6386 >> 0x1a)
  t708 = (extract<15:0>(v6500) - extract<15:0>(v6543))
  t709 = ((((((~(v6481) & ~(v6485)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6553)) - zext<?>(v6587))
  t710 = zext<?>(v6601)
  t711 = (v6602 << 0x1a)
  t712 = (v6535 & 0x3ffffff)
  t713 = (v6615 | v6605)
  t714 = extract<31:24>(v6663)
  t715 = extract<23:16>(v6663)
  t716 = extract<15:8>(v6663)
  t717 = extract<7:0>(v6663)
  t718 = extract<31:0>((0x1 + v7100))
  t719 = (v7215 & 0x1fff)
  t720 = extract<63:56>(v7100)
  t721 = extract<55:48>(v7100)
  t722 = extract<47:40>(v7100)
  t723 = extract<39:32>(v7100)
  t724 = (v6663 >> 0xd)
  t725 = (extract<15:0>(v7222) - 0x1)
  t726 = (v7215 | extract<31:0>(v7259))
  t727 = (extract<31:0>(v7259) << 0xd)
  t728 = (v7275 | v7222)
  t729 = (v7267 & 0x1fff)
  t730 = (v6663 >> 0x1a)
  t731 = (extract<15:0>(v7291) - 0x1)
  t732 = (v7283 & 0x3ffffff)
  t733 = (extract<7:0>(v7301) + zext<?>(v7311))
  t734 = zext<?>(v7335)
  t735 = (v7336 << 0x1a)
  t736 = (v7327 | v7339)
  t737 = extract<63:56>(v7348)
  t738 = extract<55:48>(v7348)
  t739 = extract<47:40>(v7348)
  t740 = extract<39:32>(v7348)
  t741 = extract<31:24>(v7347)
  t742 = extract<23:16>(v7347)
  t743 = extract<15:8>(v7347)
  t744 = extract<63:56>(v7606)
  t745 = extract<55:48>(v7606)
  t746 = extract<47:40>(v7606)
  t747 = extract<39:32>(v7606)
  t748 = extract<31:24>(v7606)
  t749 = extract<23:16>(v7606)
  t750 = extract<15:8>(v7606)
  t751 = extract<63:56>(v7641)
  t752 = extract<55:48>(v7641)
  t753 = extract<47:40>(v7641)
  t754 = extract<39:32>(v7641)
  t755 = extract<31:24>(v7641)
  t756 = extract<23:16>(v7641)
  t757 = extract<15:8>(v7641)
  t758 = extract<63:56>(v7741)
  t759 = extract<55:48>(v7741)
  t760 = extract<47:40>(v7741)
  t761 = extract<39:32>(v7741)
  t762 = extract<31:24>(v7741)
  t763 = extract<23:16>(v7741)
  t764 = extract<15:8>(v7741)
  t765 = (extract<31:0>(v7759) & extract<31:0>(v7659))
  t766 = extract<63:56>(v7800)
  t767 = extract<55:48>(v7800)
  t768 = extract<47:40>(v7800)
  t769 = extract<39:32>(v7800)
  t770 = extract<31:24>(v7799)
  t771 = extract<23:16>(v7799)
  t772 = extract<15:8>(v7799)
  t773 = extract<7:0>(v7347)
  t774 = extract<63:56>(v8027)
  t775 = extract<55:48>(v8027)
  t776 = extract<47:40>(v8027)
  t777 = extract<39:32>(v8027)
  t778 = extract<31:24>(v8027)
  t779 = extract<23:16>(v8027)
  t780 = extract<15:8>(v8027)
  t781 = extract<63:56>(v8527)
  t782 = extract<55:48>(v8527)
  t783 = extract<47:40>(v8527)
  t784 = extract<39:32>(v8527)
  t785 = extract<31:24>(v8527)
  t786 = extract<23:16>(v8527)
  t787 = extract<15:8>(v8527)
  t788 = extract<63:56>(v9069)
  t789 = extract<55:48>(v9069)
  t790 = extract<47:40>(v9069)
  t791 = extract<39:32>(v9069)
  t792 = extract<31:24>(v9069)
  t793 = extract<23:16>(v9069)
  t794 = extract<15:8>(v9069)
  t795 = extract<63:56>(v9098)
  t796 = extract<55:48>(v9098)
  t797 = extract<47:40>(v9098)
  t798 = extract<39:32>(v9098)
  t799 = extract<31:24>(v9098)
  t800 = extract<23:16>(v9098)
  t801 = extract<15:8>(v9098)
  t802 = extract<63:56>(v9117)
  t803 = extract<55:48>(v9117)
  t804 = extract<47:40>(v9117)
  t805 = extract<39:32>(v9117)
  t806 = extract<31:24>(v9117)
  t807 = extract<23:16>(v9117)
  t808 = extract<15:8>(v9117)
  t809 = extract<63:56>(v9138)
  t810 = extract<55:48>(v9138)
  t811 = extract<47:40>(v9138)
  t812 = extract<39:32>(v9138)
  t813 = extract<31:24>(v9138)
  t814 = extract<23:16>(v9138)
  t815 = extract<15:8>(v9138)
  t816 = extract<63:56>(v9362)
  t817 = extract<55:48>(v9362)
  t818 = extract<47:40>(v9362)
  t819 = extract<39:32>(v9362)
  t820 = extract<31:24>(v9362)
  t821 = extract<23:16>(v9362)
  t822 = extract<15:8>(v9362)
  t823 = extract<63:56>(v9436)
  t824 = extract<55:48>(v9436)
  t825 = extract<47:40>(v9436)
  t826 = extract<39:32>(v9436)
  t827 = extract<31:24>(v9436)
  t828 = extract<23:16>(v9436)
  t829 = extract<15:8>(v9436)
  t830 = extract<63:56>(v9455)
  t831 = extract<55:48>(v9455)
  t832 = extract<47:40>(v9455)
  t833 = extract<39:32>(v9455)
  t834 = extract<31:24>(v9455)
  t835 = extract<23:16>(v9455)
  t836 = extract<15:8>(v9455)
  t837 = extract<63:56>(v9658)
  t838 = extract<55:48>(v9658)
  t839 = extract<47:40>(v9658)
  t840 = extract<39:32>(v9658)
  t841 = extract<31:24>(v9658)
  t842 = extract<23:16>(v9658)
  t843 = extract<15:8>(v9658)
  t844 = extract<63:56>(v10004)
  t845 = extract<55:48>(v10004)
  t846 = extract<47:40>(v10004)
  t847 = extract<39:32>(v10004)
  t848 = extract<31:24>(v10004)
  t849 = extract<23:16>(v10004)
  t850 = extract<15:8>(v10004)
  t851 = extract<63:56>(v10465)
  t852 = extract<55:48>(v10465)
  t853 = extract<47:40>(v10465)
  t854 = extract<39:32>(v10465)
  t855 = extract<31:24>(v10465)
  t856 = extract<23:16>(v10465)
  t857 = extract<15:8>(v10465)
  t858 = extract<63:56>(v10890)
  t859 = extract<55:48>(v10890)
  t860 = extract<47:40>(v10890)
  t861 = extract<39:32>(v10890)
  t862 = extract<31:24>(v10890)
  t863 = extract<23:16>(v10890)
  t864 = extract<15:8>(v10890)
  t865 = extract<63:56>(v10903)
  t866 = extract<55:48>(v10903)
  t867 = extract<47:40>(v10903)
  t868 = extract<39:32>(v10903)
  t869 = extract<31:24>(v10903)
  t870 = extract<23:16>(v10903)
  t871 = extract<15:8>(v10903)
  t872 = extract<63:56>(v10121)
  t873 = extract<55:48>(v10121)
  t874 = extract<47:40>(v10121)
  t875 = extract<39:32>(v10121)
  t876 = extract<31:24>(v10121)
  t877 = extract<23:16>(v10121)
  t878 = extract<15:8>(v10121)
  t879 = extract<63:56>(v10339)
  t880 = extract<55:48>(v10339)
  t881 = extract<47:40>(v10339)
  t882 = extract<39:32>(v10339)
  t883 = extract<31:24>(v10339)
  t884 = extract<23:16>(v10339)
  t885 = extract<15:8>(v10339)
  t886 = extract<63:56>(v10938)
  t887 = extract<55:48>(v10938)
  t888 = extract<47:40>(v10938)
  t889 = extract<39:32>(v10938)
  t890 = extract<31:24>(v10938)
  t891 = extract<23:16>(v10938)
  t892 = extract<15:8>(v10938)
  t893 = extract<63:56>(v10806)
  t894 = extract<55:48>(v10806)
  t895 = extract<47:40>(v10806)
  t896 = extract<39:32>(v10806)
  t897 = extract<31:24>(v10806)
  t898 = extract<23:16>(v10806)
  t899 = extract<15:8>(v10806)
  t900 = extract<63:56>(v10864)
  t901 = extract<55:48>(v10864)
  t902 = extract<47:40>(v10864)
  t903 = extract<39:32>(v10864)
  t904 = extract<31:24>(v10864)
  t905 = extract<23:16>(v10864)
  t906 = extract<15:8>(v10864)
  t907 = extract<7:0>(v11214)
  t908 = (0x2 * extract<7:0>(v11214))
  t909 = (0x3 * extract<7:0>(v11214))
  t910 = (0x4 * extract<7:0>(v11214))
  t911 = (0x5 * extract<7:0>(v11214))
  t912 = (0x6 * extract<7:0>(v11214))
  t913 = (0x7 * extract<7:0>(v11214))
  t914 = (0x8 * extract<7:0>(v11214))
  t915 = (0x9 * extract<7:0>(v11214))
  t916 = (0xa * extract<7:0>(v11214))
  t917 = (0xb * extract<7:0>(v11214))
  t918 = (0xc * extract<7:0>(v11214))
  t919 = (0xd * extract<7:0>(v11214))
  t920 = (0xe * extract<7:0>(v11214))
  t921 = (0xf * extract<7:0>(v11214))
  t922 = (0x10 * extract<7:0>(v11214))
  t923 = (0x11 * extract<7:0>(v11214))
  t924 = (0x12 * extract<7:0>(v11214))
  t925 = (0x13 * extract<7:0>(v11214))
  t926 = (0x14 * extract<7:0>(v11214))
  t927 = (0x15 * extract<7:0>(v11214))
  t928 = (0x16 * extract<7:0>(v11214))
  t929 = (0x17 * extract<7:0>(v11214))
  t930 = (0x18 * extract<7:0>(v11214))
  t931 = (0x19 * extract<7:0>(v11214))
  t932 = (0x1a * extract<7:0>(v11214))
  t933 = (0x1b * extract<7:0>(v11214))
  t934 = (0x1c * extract<7:0>(v11214))
  t935 = (0x1d * extract<7:0>(v11214))
  t936 = (0x1e * extract<7:0>(v11214))
  t937 = (0x1f * extract<7:0>(v11214))
  t938 = (0x20 * extract<7:0>(v11214))
  t939 = (0x21 * extract<7:0>(v11214))
  t940 = (0x22 * extract<7:0>(v11214))
  t941 = (0x23 * extract<7:0>(v11214))
  t942 = (0x24 * extract<7:0>(v11214))
  t943 = (0x25 * extract<7:0>(v11214))
  t944 = (0x26 * extract<7:0>(v11214))
  t945 = (0x27 * extract<7:0>(v11214))
  t946 = (0x28 * extract<7:0>(v11214))
  t947 = (0x29 * extract<7:0>(v11214))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa0915: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14093dccd: mov rbp, rsp
    rbp = v2770;

    // 0x14093dcd7: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x14093dcdf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14093dcee: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14093dd20: sub rdx, r15
    rdx = t1;

    // 0x14093dd27: sub rdx, rsi
    rdx = t2;

    // 0x14093dd34: imul r11, rcx
    r11 = t3;

    // 0x14093dd38: mov eax, r11d
    rax = t4;

    // 0x14093dd45: mov r9, rax
    r9 = v2884;

    // 0x14093dd48: mov r10, rax
    r10 = v2884;

    // 0x14093dd4b: xor r9, r8
    r9 = t5;

    // 0x14093dd4e: imul r9, r8
    r9 = t6;

    // 0x14093dd52: mov rcx, r9
    rcx = v2899;

    // 0x14093dd55: shr rcx, 0x3c
    rcx = t7;

    // 0x14093dd59: mov rdi, r9
    rdi = v2899;

    // 0x14093dd5c: shr rdi, 0x20
    rdi = t8;

    // 0x14093dd60: shr rdi, cl
    rdi = t9;

    // 0x14093dd6d: add rax, rdx
    rax = t10;

    // 0x14093dd70: xor rdi, r9
    rdi = t11;

    // 0x14093dd73: imul rdi, r8
    rdi = t12;

    // 0x14093dd81: mov r9, r10
    r9 = v2890;

    // 0x14093dd84: xor r9, r8
    r9 = t13;

    // 0x14093dd87: imul r9, r8
    r9 = t14;

    // 0x14093dd8b: mov rcx, r9
    rcx = v2960;

    // 0x14093dd8e: shr rcx, 0x3c
    rcx = t15;

    // 0x14093dd92: mov rdx, r9
    rdx = v2960;

    // 0x14093dd95: shr rdx, 0x20
    rdx = t16;

    // 0x14093dd99: shr rdx, cl
    rdx = t17;

    // 0x14093dd9c: xor rdx, r9
    rdx = t18;

    // 0x14093dd9f: imul rdx, r8
    rdx = t19;

    // 0x14093dda3: xor rdi, rdx
    rdi = t20;

    // 0x14093ddb0: mov r9, r10
    r9 = v2890;

    // 0x14093ddb3: mov rbx, r10
    rbx = v2890;

    // 0x14093ddba: xor r9, r8
    r9 = t21;

    // 0x14093ddbd: imul r9, r8
    r9 = t22;

    // 0x14093ddc1: mov rcx, r9
    rcx = v3031;

    // 0x14093ddc4: shr rcx, 0x3c
    rcx = t23;

    // 0x14093ddc8: mov r10, r9
    r10 = v3031;

    // 0x14093ddcb: shr r10, 0x20
    r10 = t24;

    // 0x14093ddcf: shr r10, cl
    r10 = t25;

    // 0x14093dddc: xor rcx, rdi
    rcx = t26;

    // 0x14093dddf: xor r10, r9
    r10 = t27;

    // 0x14093dde2: imul r10, r8
    r10 = t28;

    // 0x14093dde6: xor r10, rdx
    r10 = t29;

    // 0x14093ddf3: xor rdi, r10
    rdi = t30;

    // 0x14093ddf6: or rdi, rcx
    rdi = t31;

    // 0x14093de03: mov r9, rbx
    r9 = v3011;

    // 0x14093de06: xor r9, r8
    r9 = t32;

    // 0x14093de09: imul r9, r8
    r9 = t33;

    // 0x14093de0d: mov rcx, r9
    rcx = v3114;

    // 0x14093de10: shr rcx, 0x3c
    rcx = t34;

    // 0x14093de14: mov r10, r9
    r10 = v3114;

    // 0x14093de17: shr r10, 0x20
    r10 = t35;

    // 0x14093de1b: shr r10, cl
    r10 = t36;

    // 0x14093de1e: xor r10, r9
    r10 = t37;

    // 0x14093de21: imul r10, r8
    r10 = t38;

    // 0x14093de25: xor r10, rdx
    r10 = t39;

    // 0x14093de32: xor rcx, r10
    rcx = t40;

    // 0x14093de39: mov rdx, r15
    rdx = v2792;

    // 0x14093de3c: sub rdx, r8
    rdx = t41;

    // 0x14093de3f: mov r10, rdx
    r10 = v3174;

    // 0x14093de46: or rcx, rdi
    rcx = t42;

    // 0x14093de49: setne cl
    rcx = t43;

    // 0x14093de4c: mov edx, r11d
    rdx = t44;

    // 0x14093de4f: shr edx, 0x1a
    rdx = t45;

    // 0x14093de52: mov edi, r11d
    rdi = t46;

    // 0x14093de55: shr edi, 0xd
    rdi = t47;

    // 0x14093de5e: mov ebx, edi
    rbx = t47;

    // 0x14093de60: and ebx, r13d
    rbx = t48;

    // 0x14093de63: mov r8d, r11d
    r8 = t49;

    // 0x14093de66: and r8d, r13d
    r8 = t50;

    // 0x14093de69: lea r9d, [r11 + 1]
    r9 = t51;

    // 0x14093de74: and r9d, r13d
    r9 = t52;

    // 0x14093de7b: adc di, 0
    rdi = t53;

    // 0x14093de7f: add edi, 0x1ffc
    rdi = t54;

    // 0x14093de85: and edi, r13d
    rdi = t55;

    // 0x14093de8b: adc dl, 0xff
    rdx = t56;

    // 0x14093de8e: and dl, 0x20
    rdx = t57;

    // 0x14093de91: shr dl, 5
    rdx = t58;

    // 0x14093de94: mov edi, r11d
    rdi = t59;

    // 0x14093de97: shr edi, 0x1f
    rdi = t60;

    // 0x14093de9a: mov ebx, edi
    rbx = t60;

    // 0x14093de9c: xor bl, dl
    rbx = t61;

    // 0x14093de9e: and bl, dil
    rbx = t62;

    // 0x14093dea1: xor bl, dl
    rbx = t63;

    // 0x14093dea3: xor bl, 1
    rbx = t64;

    // 0x14093dea6: and bl, cl
    rbx = t65;

    // 0x14093dea8: mov ecx, edi
    rcx = t60;

    // 0x14093deaa: xor cl, bl
    rcx = t66;

    // 0x14093deac: and cl, dil
    rcx = t67;

    // 0x14093deaf: xor cl, bl
    rcx = t68;

    // 0x14093deb1: movzx ecx, cl
    rcx = t69;

    // 0x14093deb8: imul rax, rcx
    rax = t70;

    // 0x14093debc: add rax, rsi
    rax = t71;

    // 0x14093dec9: add rcx, r10
    rcx = t72;

    // 0x14093decc: add rcx, rax
    rcx = t73;

    // 0x14093decf: mov rdi, qword ptr [rbp - 8]
    rdi = v2826;

    // 0x14093ded7: mov r8, rcx
    r8 = v3452;

    // 0x14093df1d: mov rsi, rdx
    rsi = v3536;

    // 0x14093df28: mov rcx, r9
    rcx = v3551;

    // 0x14093df2f: sub rcx, r15
    rcx = t74;

    // 0x14093df36: sub rcx, r10
    rcx = t75;

    // 0x14093df43: add rdx, rcx
    rdx = t76;

    // 0x14093df46: imul rdx, rsi
    rdx = v3595;

    // 0x14093df4a: sub rax, r10
    rax = t77;

    // 0x14093df4d: sub rax, rdx
    rax = t78;

    // 0x14093df5a: add rcx, rax
    rcx = t79;

    // 0x14093df5d: add r10, r15
    r10 = t80;

    // 0x14093df60: add r10, rdx
    r10 = t81;

    // 0x14093df67: add r10, rcx
    r10 = v3641;

    // 0x14093df6e: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14093df73: mov r11d, dword ptr [r12 + 0x150]
    r11 = t82;

    // 0x14093df7b: mov ecx, r11d
    rcx = t82;

    // 0x14093df7e: and ecx, edx
    rcx = t83;

    // 0x14093df80: lea eax, [r11 + rdx]
    rax = t84;

    // 0x14093df84: mov rdi, rdx
    rdi = v3672;

    // 0x14093df8e: mov edx, eax
    rdx = t84;

    // 0x14093df90: sub eax, ecx
    rax = t85;

    // 0x14093df97: mov esi, r11d
    rsi = t82;

    // 0x14093df9a: and esi, ecx
    rsi = t86;

    // 0x14093df9c: and edx, ecx
    rdx = t87;

    // 0x14093df9e: and eax, ecx
    rax = t88;

    // 0x14093dfa0: mov ecx, edi
    rcx = t89;

    // 0x14093dfa2: shr ecx, 0x15
    rcx = t90;

    // 0x14093dfa5: shr r11d, 0x15
    r11 = t91;

    // 0x14093dfa9: mov edi, r11d
    rdi = t91;

    // 0x14093dfac: and edi, ecx
    rdi = t92;

    // 0x14093dfb0: adc di, 0
    rdi = t93;

    // 0x14093dfb6: adc r11w, cx
    r11 = t94;

    // 0x14093dfba: sub r11d, edi
    r11 = t95;

    // 0x14093dfbd: shl r11d, 0x15
    r11 = t96;

    // 0x14093dfc1: or r11d, eax
    r11 = t97;

    // 0x14093dfc4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14093dfcf: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14093dfd8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14093dfe4: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14093dff0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14093dfff: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14093e00e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14093e038: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14093e05e: setne bl
    rbx = t98;

    // 0x14093e064: adc bl, 0
    rbx = t98;

    // 0x14093e06c: or bl, 4
    rbx = t99;

    // 0x14093e06f: mov ecx, ebx
    rcx = t100;

    // 0x14093e071: sub cl, al
    rcx = t101;

    // 0x14093e073: add cl, 5
    rcx = t102;

    // 0x14093e076: mov esi, ecx
    rsi = t103;

    // 0x14093e078: shl cl, 3
    rcx = t104;

    // 0x14093e07b: or cl, dl
    rcx = t105;

    // 0x14093e07d: and sil, 7
    rsi = t106;

    // 0x14093e089: sete sil
    rsi = t107;

    // 0x14093e08d: and sil, al
    rsi = t107;

    // 0x14093e090: or sil, dl
    rsi = t107;

    // 0x14093e096: sbb sil, 0
    rsi = t107;

    // 0x14093e09a: neg sil
    rsi = t107;

    // 0x14093e09d: shl sil, 6
    rsi = t107;

    // 0x14093e0a1: and cl, 0x3f
    rcx = t108;

    // 0x14093e0a4: or cl, sil
    rcx = t108;

    // 0x14093e18a: add rdx, rax
    rdx = v4518;

    // 0x14093e1d0: mov rbx, rdx
    rbx = v4535;

    // 0x14093e3f1: sub ecx, r11d
    rcx = t109;

    // 0x14093e3f4: mov rbx, qword ptr [rbp - 8]
    rbx = v2826;

    // 0x14093e3fb: add ecx, r11d
    rcx = t97;

    // 0x14093e408: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3653;

    // 0x14093e419: mov r8, qword ptr [rbp - 0x80]
    r8 = v2807;

    // 0x14093e42a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3906;

    // 0x14093e432: mov r9, qword ptr [rbp - 0x30]
    r9 = v2850;

    // 0x14093e436: add rcx, r9
    rcx = v5597;

    // 0x14093e439: sub rcx, rdx
    rcx = t110;

    // 0x14093e446: add rsi, rcx
    rsi = t111;

    // 0x14093e45b: add rdx, qword ptr [rbp - 0x18]
    rdx = t112;

    // 0x14093e45f: add rdx, rcx
    rdx = v5642;

    // 0x14093e46c: add rcx, rdx
    rcx = t113;

    // 0x14093e46f: mov r11, qword ptr [rbp - 0x20]
    r11 = v3407;

    // 0x14093e473: imul rsi, r11
    rsi = t114;

    // 0x14093e477: add rcx, rsi
    rcx = t115;

    // 0x14093e487: mov r10, qword ptr [rbp - 0x50]
    r10 = v2792;

    // 0x14093e48b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3854;

    // 0x14093e48f: sub rsi, r10
    rsi = t116;

    // 0x14093e492: sub rsi, rdx
    rsi = t117;

    // 0x14093e495: mov rdi, rsi
    rdi = v5703;

    // 0x14093e4a2: add rsi, rdi
    rsi = t118;

    // 0x14093e4b2: mov r8, r9
    r8 = v5597;

    // 0x14093e4b5: sub r8, rdi
    r8 = t119;

    // 0x14093e4c2: add r9, r8
    r9 = t120;

    // 0x14093e4c5: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5715;

    // 0x14093e4cd: sub rdi, rsi
    rdi = t121;

    // 0x14093e4da: add r8, rdi
    r8 = t122;

    // 0x14093e4dd: mov rdi, r11
    rdi = v5668;

    // 0x14093e4e0: imul r9, r11
    r9 = t123;

    // 0x14093e4e4: add r8, r9
    r8 = t124;

    // 0x14093e4e7: add rdx, r10
    rdx = t125;

    // 0x14093e4ea: add rdx, rsi
    rdx = t126;

    // 0x14093e4f1: add rdx, r8
    rdx = v5804;

    // 0x14093e4f8: mov r11, rbx
    r11 = v5553;

    // 0x14093e4ff: movzx r14d, byte ptr [rcx + rsi]
    r14 = t127;

    // 0x14093e512: mov r9, qword ptr [rbp - 0x38]
    r9 = v2890;

    // 0x14093e516: lea rcx, [r9 + r13]
    rcx = v5839;

    // 0x14093e524: and rdx, rcx
    rdx = t128;

    // 0x14093e527: mov rcx, r13
    rcx = v5837;

    // 0x14093e531: adc ecx, 0
    rcx = t129;

    // 0x14093e534: shl rcx, 0x23
    rcx = t130;

    // 0x14093e538: or rcx, rdx
    rcx = t131;

    // 0x14093e542: sub r15, rcx
    r15 = t132;

    // 0x14093e545: sub rcx, rsi
    rcx = t133;

    // 0x14093e548: imul r15, rdi
    r15 = t134;

    // 0x14093e54c: add r15, rcx
    r15 = t135;

    // 0x14093e54f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2879;

    // 0x14093e556: mov edx, esi
    rdx = t136;

    // 0x14093e558: or dl, 3
    rdx = t137;

    // 0x14093e55b: lea ecx, [rsi + 3]
    rcx = t138;

    // 0x14093e55e: mov ebx, ecx
    rbx = t138;

    // 0x14093e560: sub cl, dl
    rcx = t139;

    // 0x14093e566: mov edx, esi
    rdx = t140;

    // 0x14093e568: and dl, 7
    rdx = t141;

    // 0x14093e56b: and bl, 7
    rbx = t142;

    // 0x14093e56e: mov esi, ecx
    rsi = t143;

    // 0x14093e570: and sil, 7
    rsi = t144;

    // 0x14093e574: shl cl, 3
    rcx = t145;

    // 0x14093e579: seta dl
    rdx = t146;

    // 0x14093e57f: sbb dl, 0
    rdx = t147;

    // 0x14093e582: shl dl, 6
    rdx = t148;

    // 0x14093e585: and cl, 0x38
    rcx = t149;

    // 0x14093e588: or cl, dl
    rcx = t150;

    // 0x14093e58a: shr eax, cl
    rax = t151;

    // 0x14093e58c: mov ecx, eax
    rcx = t151;

    // 0x14093e58e: and cl, r14b
    rcx = t152;

    // 0x14093e591: lea r8d, [rax + r14]
    r8 = t153;

    // 0x14093e595: mov edi, r8d
    rdi = t153;

    // 0x14093e598: lea edx, [rcx + rcx]
    rdx = t154;

    // 0x14093e59b: sub r8b, dl
    r8 = t155;

    // 0x14093e59e: mov r10d, eax
    r10 = t151;

    // 0x14093e5a1: and r10b, 7
    r10 = t156;

    // 0x14093e5a5: and dil, 7
    rdi = t157;

    // 0x14093e5a9: mov esi, r14d
    rsi = t127;

    // 0x14093e5ac: shr sil, 3
    rsi = t158;

    // 0x14093e5b0: mov edx, eax
    rdx = t151;

    // 0x14093e5b2: shr edx, 3
    rdx = t159;

    // 0x14093e5b5: mov r9d, edx
    r9 = t159;

    // 0x14093e5b8: and r9b, 7
    r9 = t160;

    // 0x14093e5bc: add dl, sil
    rdx = t161;

    // 0x14093e5bf: mov ebx, ecx
    rbx = t162;

    // 0x14093e5c1: shr bl, 2
    rbx = t163;

    // 0x14093e5c7: seta r10b
    r10 = t164;

    // 0x14093e5cb: and r8b, 7
    r8 = t165;

    // 0x14093e5d2: seta dil
    rdi = t166;

    // 0x14093e5d6: add dl, r10b
    rdx = t167;

    // 0x14093e5d9: mov r11d, edx
    r11 = t168;

    // 0x14093e5dc: sub dl, bl
    rdx = t169;

    // 0x14093e5de: sub dl, dil
    rdx = t170;

    // 0x14093e5e1: mov r12d, edx
    r12 = t171;

    // 0x14093e5e4: shl dl, 3
    rdx = t172;

    // 0x14093e5e7: or dl, r8b
    rdx = t173;

    // 0x14093e5ea: and r11b, 7
    r11 = t174;

    // 0x14093e5ee: and r12b, 7
    r12 = t175;

    // 0x14093e5f2: mov r8d, r14d
    r8 = t127;

    // 0x14093e5f5: shr r8b, 6
    r8 = t176;

    // 0x14093e5f9: shr al, 6
    rax = t177;

    // 0x14093e5fc: shr cl, 5
    rcx = t178;

    // 0x14093e602: seta r9b
    r9 = t179;

    // 0x14093e606: add sil, r10b
    rsi = t180;

    // 0x14093e60d: sete sil
    rsi = t181;

    // 0x14093e611: and sil, r10b
    rsi = t182;

    // 0x14093e614: or sil, r9b
    rsi = t183;

    // 0x14093e61a: seta r9b
    r9 = t184;

    // 0x14093e61e: add bl, dil
    rbx = t185;

    // 0x14093e621: neg bl
    rbx = t186;

    // 0x14093e626: sete bl
    rbx = t187;

    // 0x14093e629: and bl, dil
    rbx = t188;

    // 0x14093e62c: or bl, r9b
    rbx = t189;

    // 0x14093e62f: add bl, cl
    rbx = t190;

    // 0x14093e631: add al, r8b
    rax = t191;

    // 0x14093e634: add al, sil
    rax = t192;

    // 0x14093e637: sub al, bl
    rax = t193;

    // 0x14093e639: shl al, 6
    rax = t194;

    // 0x14093e63c: and dl, 0x3f
    rdx = t195;

    // 0x14093e63f: or dl, al
    rdx = t196;

    // 0x14093e649: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3452;

    // 0x14093e650: mov r8d, dword ptr [r15 + r12]
    r8 = t197;

    // 0x14093e654: mov ecx, r8d
    rcx = t197;

    // 0x14093e657: and ecx, r14d
    rcx = t198;

    // 0x14093e65a: add ecx, ecx
    rcx = t199;

    // 0x14093e65c: lea edx, [r8 + r14]
    rdx = t200;

    // 0x14093e664: mov edi, edx
    rdi = t200;

    // 0x14093e666: sub edx, ecx
    rdx = t201;

    // 0x14093e66d: and edi, eax
    rdi = t202;

    // 0x14093e66f: and edx, eax
    rdx = t203;

    // 0x14093e671: mov esi, r8d
    rsi = t197;

    // 0x14093e67b: shr esi, 0xd
    rsi = t204;

    // 0x14093e684: seta cl
    rcx = t205;

    // 0x14093e687: add esi, ecx
    rsi = t206;

    // 0x14093e689: mov ebx, esi
    rbx = t206;

    // 0x14093e68b: and ebx, eax
    rbx = t207;

    // 0x14093e690: sbb si, 0
    rsi = t208;

    // 0x14093e694: mov edi, esi
    rdi = t209;

    // 0x14093e696: shl esi, 0xd
    rsi = t210;

    // 0x14093e699: or esi, edx
    rsi = t211;

    // 0x14093e69b: and edi, eax
    rdi = t212;

    // 0x14093e69d: mov edx, r8d
    rdx = t197;

    // 0x14093e6a0: shr edx, 0x1a
    rdx = t213;

    // 0x14093e6a5: sete r8b
    r8 = t214;

    // 0x14093e6a9: and cl, r8b
    rcx = t215;

    // 0x14093e6ac: add cl, dl
    rcx = t216;

    // 0x14093e6b1: sbb cl, 0
    rcx = t217;

    // 0x14093e6b4: movzx edi, cl
    rdi = t218;

    // 0x14093e6b7: shl edi, 0x1a
    rdi = t219;

    // 0x14093e6bf: and esi, eax
    rsi = t220;

    // 0x14093e6cb: mov r9, r13
    r9 = v5837;

    // 0x14093e6ce: xor r9, r8
    r9 = v6623;

    // 0x14093e6d5: mov rcx, r9
    rcx = v6634;

    // 0x14093e6dc: mov rdx, r9
    rdx = v6634;

    // 0x14093e6e6: or esi, edi
    rsi = t221;

    // 0x14093e6f9: mov r8, r13
    r8 = v5837;

    // 0x14093e6fc: xor r8, rdi
    r8 = v6682;

    // 0x14093e703: mov rcx, r8
    rcx = v6693;

    // 0x14093e70a: mov r9, r8
    r9 = v6693;

    // 0x14093e735: mov r9, r13
    r9 = v5837;

    // 0x14093e738: mov rax, r13
    rax = v5837;

    // 0x14093e742: xor r9, rdi
    r9 = v6749;

    // 0x14093e749: mov rcx, r9
    rcx = v6773;

    // 0x14093e750: mov r10, r9
    r10 = v6773;

    // 0x14093e77b: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x14093e791: or rcx, r8
    rcx = v6742;

    // 0x14093e7a1: mov r9, rax
    r9 = v6753;

    // 0x14093e7a4: xor r9, r8
    r9 = v6866;

    // 0x14093e7ab: mov rcx, r9
    rcx = v6877;

    // 0x14093e7b2: mov r11, r9
    r11 = v6877;

    // 0x14093e7e5: mov r8, qword ptr [rbp - 0x30]
    r8 = v2850;

    // 0x14093e7e9: lea rsi, [rdi + r8]
    rsi = t222;

    // 0x14093e7ed: add rdi, qword ptr [rbp - 0x78]
    rdi = t223;

    // 0x14093e7fe: sub r8, rcx
    r8 = t224;

    // 0x14093e801: mov r9, r8
    r9 = v6984;

    // 0x14093e80e: add r8, r9
    r8 = t225;

    // 0x14093e811: imul rsi, rax
    rsi = v6965;

    // 0x14093e815: sub rdi, rsi
    rdi = t226;

    // 0x14093e818: add rsi, r10
    rsi = t227;

    // 0x14093e81b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7008;

    // 0x14093e820: imul r8, qword ptr [rbp - 0x20]
    r8 = t228;

    // 0x14093e825: mov r9, rcx
    r9 = v6977;

    // 0x14093e828: sub r9, rsi
    r9 = t229;

    // 0x14093e82b: add r9, r8
    r9 = t230;

    // 0x14093e82e: sub r9, rdi
    r9 = t231;

    // 0x14093e83b: add r10, r9
    r10 = t232;

    // 0x14093e83e: add rsi, qword ptr [rbp - 0x50]
    rsi = t233;

    // 0x14093e842: add rsi, rdi
    rsi = t234;

    // 0x14093e845: mov r15, qword ptr [rbp - 8]
    r15 = v2826;

    // 0x14093e84d: add rsi, r10
    rsi = v7076;

    // 0x14093e85a: mov eax, dword ptr [rdi + rsi]
    rax = t221;

    // 0x14093e86a: mov r14, qword ptr [rbp - 0x70]
    r14 = v3867;

    // 0x14093e88a: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3506;

    // 0x14093e891: or r9, r15
    r9 = v7084;

    // 0x14093e8ac: add rcx, qword ptr [rbp - 0x18]
    rcx = t235;

    // 0x14093e8ba: add r12, rcx
    r12 = t236;

    // 0x14093e8bd: add r12, r8
    r12 = t237;

    // 0x14093e8c7: lea ecx, [rax + 1]
    rcx = t238;

    // 0x14093e8ca: mov ebx, ecx
    rbx = t238;

    // 0x14093e8d1: and ebx, edi
    rbx = t239;

    // 0x14093e8d3: mov r8d, eax
    r8 = t221;

    // 0x14093e8da: shr r8d, 0xd
    r8 = t240;

    // 0x14093e8e2: adc r8w, 0
    r8 = t241;

    // 0x14093e8e7: or ecx, r8d
    rcx = t242;

    // 0x14093e8ea: shl r8d, 0xd
    r8 = t243;

    // 0x14093e8ee: or r8d, ebx
    r8 = t244;

    // 0x14093e8f1: and ecx, edi
    rcx = t245;

    // 0x14093e8f3: mov ebx, eax
    rbx = t221;

    // 0x14093e8f5: shr ebx, 0x1a
    rbx = t246;

    // 0x14093e8fc: adc bl, 0
    rbx = t247;

    // 0x14093e904: and r8d, eax
    r8 = t248;

    // 0x14093e907: movzx ecx, bl
    rcx = t249;

    // 0x14093e90a: shl ecx, 0x1a
    rcx = t250;

    // 0x14093e90d: or r8d, ecx
    r8 = t251;

    // 0x14093e91e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3672;

    // 0x14093e925: mov r10, rax
    r10 = v7368;

    // 0x14093e928: xor r10, r9
    r10 = t252;

    // 0x14093e92b: imul r10, r9
    r10 = t253;

    // 0x14093e92f: mov rcx, r10
    rcx = v7379;

    // 0x14093e932: shr rcx, 0x3c
    rcx = t254;

    // 0x14093e936: mov rdi, r10
    rdi = v7379;

    // 0x14093e939: shr rdi, 0x20
    rdi = t255;

    // 0x14093e93d: shr rdi, cl
    rdi = t256;

    // 0x14093e94a: mov rbx, rax
    rbx = v7368;

    // 0x14093e94d: xor rbx, r11
    rbx = t257;

    // 0x14093e950: imul rbx, r11
    rbx = t258;

    // 0x14093e954: mov rcx, rbx
    rcx = v7419;

    // 0x14093e957: shr rcx, 0x3c
    rcx = t259;

    // 0x14093e95b: mov r8, rbx
    r8 = v7419;

    // 0x14093e95e: shr r8, 0x20
    r8 = t260;

    // 0x14093e962: shr r8, cl
    r8 = t261;

    // 0x14093e965: xor rdi, r10
    rdi = t262;

    // 0x14093e968: imul rdi, r9
    rdi = t263;

    // 0x14093e96c: xor r8, rbx
    r8 = t264;

    // 0x14093e96f: imul r8, r11
    r8 = t265;

    // 0x14093e97d: mov r11, rax
    r11 = v7368;

    // 0x14093e980: xor r11, r10
    r11 = t266;

    // 0x14093e983: imul r11, r10
    r11 = t267;

    // 0x14093e987: mov rcx, r11
    rcx = v7481;

    // 0x14093e98a: shr rcx, 0x3c
    rcx = t268;

    // 0x14093e98e: mov r9, r11
    r9 = v7481;

    // 0x14093e991: shr r9, 0x20
    r9 = t269;

    // 0x14093e995: shr r9, cl
    r9 = t270;

    // 0x14093e998: xor r9, r11
    r9 = t271;

    // 0x14093e99b: imul r9, r10
    r9 = t272;

    // 0x14093e99f: xor r9, r8
    r9 = t273;

    // 0x14093e9ac: mov r11, rax
    r11 = v7368;

    // 0x14093e9af: mov r15, rax
    r15 = v7368;

    // 0x14093e9b2: xor r11, r10
    r11 = t274;

    // 0x14093e9b5: imul r11, r10
    r11 = t275;

    // 0x14093e9b9: mov rcx, r11
    rcx = v7541;

    // 0x14093e9bc: shr rcx, 0x3c
    rcx = t276;

    // 0x14093e9c0: mov rbx, r11
    rbx = v7541;

    // 0x14093e9c3: shr rbx, 0x20
    rbx = t277;

    // 0x14093e9c7: shr rbx, cl
    rbx = t278;

    // 0x14093e9d4: xor rcx, r9
    rcx = t279;

    // 0x14093e9d7: xor rbx, r11
    rbx = t280;

    // 0x14093e9da: imul rbx, r10
    rbx = t281;

    // 0x14093e9de: xor rbx, r8
    rbx = t282;

    // 0x14093e9eb: xor rax, rbx
    rax = t283;

    // 0x14093e9ee: xor rdi, r8
    rdi = t284;

    // 0x14093ea02: add r9, rdi
    r9 = t285;

    // 0x14093ea07: or rax, rcx
    rax = t286;

    // 0x14093ea11: sete bl
    rbx = t287;

    // 0x14093ea1e: mov r11, r15
    r11 = v7532;

    // 0x14093ea21: xor r11, r10
    r11 = t288;

    // 0x14093ea24: imul r11, r10
    r11 = t289;

    // 0x14093ea28: mov rcx, r11
    rcx = v7672;

    // 0x14093ea2b: shr rcx, 0x3c
    rcx = t290;

    // 0x14093ea2f: mov r15, r11
    r15 = v7672;

    // 0x14093ea32: shr r15, 0x20
    r15 = t291;

    // 0x14093ea36: shr r15, cl
    r15 = t292;

    // 0x14093ea39: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5837;

    // 0x14093ea44: xor r15, r11
    r15 = t293;

    // 0x14093ea47: imul r15, r10
    r15 = t294;

    // 0x14093ea4b: xor r15, r8
    r15 = t295;

    // 0x14093ea5b: xor rax, r15
    rax = t296;

    // 0x14093ea65: sete r8b
    r8 = t297;

    // 0x14093ea73: xor rdi, rsi
    rdi = v7761;

    // 0x14093ea7a: mov rcx, rdi
    rcx = v7770;

    // 0x14093ea81: mov rax, rdi
    rax = v7770;

    // 0x14093ea8b: and r8d, ebx
    r8 = t298;

    // 0x14093eaa6: imul r9, r8
    r9 = t299;

    // 0x14093eaaa: mov rcx, rax
    rcx = v7829;

    // 0x14093eaad: sub rcx, r9
    rcx = t300;

    // 0x14093eaba: add rsi, rcx
    rsi = t301;

    // 0x14093eabd: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7863;

    // 0x14093eac2: add rsi, r9
    rsi = t302;

    // 0x14093eacf: mov rax, qword ptr [rbp - 0x60]
    rax = v3906;

    // 0x14093ead3: mov r9, rax
    r9 = v7885;

    // 0x14093ead6: xor r9, r8
    r9 = v7883;

    // 0x14093eadd: mov rcx, r9
    rcx = v7896;

    // 0x14093eae4: mov rdx, r9
    rdx = v7896;

    // 0x14093eaf8: mov r11, rax
    r11 = v7885;

    // 0x14093eafb: mov r15, rax
    r15 = v7885;

    // 0x14093eafe: xor r11, r10
    r11 = v7925;

    // 0x14093eb05: mov rcx, r11
    rcx = v7938;

    // 0x14093eb0c: mov rbx, r11
    rbx = v7938;

    // 0x14093eb24: mov rax, qword ptr [rbp - 0x10]
    rax = v3536;

    // 0x14093eb37: sub rdi, rsi
    rdi = t303;

    // 0x14093eb41: imul rdi, rcx
    rdi = v8002;

    // 0x14093eb45: mov r14, rdi
    r14 = v8023;

    // 0x14093eb6e: mov r10, r15
    r10 = v7929;

    // 0x14093eb71: xor r10, r9
    r10 = v8065;

    // 0x14093eb78: mov rcx, r10
    rcx = v8076;

    // 0x14093eb7f: mov r11, r10
    r11 = v8076;

    // 0x14093ebbd: mov r9, r15
    r9 = v7929;

    // 0x14093ebc0: xor r9, r8
    r9 = v8161;

    // 0x14093ebc7: mov rcx, r9
    rcx = v8172;

    // 0x14093ebce: mov r10, r9
    r10 = v8172;

    // 0x14093ebd8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7348;

    // 0x14093ec19: mov r8, r15
    r8 = v7929;

    // 0x14093ec1c: xor r8, rdi
    r8 = v8276;

    // 0x14093ec23: mov rcx, r8
    rcx = v8287;

    // 0x14093ec2a: mov r15, r8
    r15 = v8287;

    // 0x14093ec39: mov r11, rax
    r11 = v8318;

    // 0x14093ec4a: mov rdi, r15
    rdi = v8349;

    // 0x14093ec4d: sub rdi, rsi
    rdi = t304;

    // 0x14093ec57: sub rdi, r14
    rdi = t305;

    // 0x14093ec64: mov rax, qword ptr [rbp - 0x28]
    rax = v5627;

    // 0x14093ec68: mov r10, rax
    r10 = v8387;

    // 0x14093ec6b: xor r10, r9
    r10 = v8385;

    // 0x14093ec72: mov rcx, r10
    rcx = v8398;

    // 0x14093ec79: mov r8, r10
    r8 = v8398;

    // 0x14093ec8d: add rdx, rdi
    rdx = t306;

    // 0x14093eca1: mov r9, rax
    r9 = v8387;

    // 0x14093eca4: mov r12, rax
    r12 = v8387;

    // 0x14093eca7: xor r9, rdi
    r9 = v8448;

    // 0x14093ecae: mov rcx, r9
    rcx = v8461;

    // 0x14093ecb5: mov r10, r9
    r10 = v8461;

    // 0x14093ecd4: mov rax, qword ptr [rbp - 8]
    rax = v2826;

    // 0x14093ecda: lea rdi, [r14 + rdx]
    rdi = v8027;

    // 0x14093ece2: lea r14, [rdi + rsi]
    r14 = t307;

    // 0x14093ecf0: sub r9, r14
    r9 = t308;

    // 0x14093ed1d: mov r10, r12
    r10 = v8452;

    // 0x14093ed20: xor r10, rdi
    r10 = v8595;

    // 0x14093ed27: mov rcx, r10
    rcx = v8606;

    // 0x14093ed2e: mov r11, r10
    r11 = v8606;

    // 0x14093ed62: mov r11, r12
    r11 = v8452;

    // 0x14093ed65: xor r11, rdi
    r11 = v8679;

    // 0x14093ed6c: mov rcx, r11
    rcx = v8690;

    // 0x14093ed73: mov r12, r11
    r12 = v8690;

    // 0x14093eda9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6387;

    // 0x14093edb0: mov rbx, rdx
    rbx = v8772;

    // 0x14093edb3: xor rbx, r11
    rbx = t309;

    // 0x14093edb6: imul rbx, r11
    rbx = t310;

    // 0x14093edba: mov rcx, rbx
    rcx = v8783;

    // 0x14093edbd: shr rcx, 0x3c
    rcx = t311;

    // 0x14093edc1: mov r10, rbx
    r10 = v8783;

    // 0x14093edc4: shr r10, 0x20
    r10 = t312;

    // 0x14093edc8: shr r10, cl
    r10 = t313;

    // 0x14093edd5: mov rax, rdx
    rax = v8772;

    // 0x14093edd8: xor rax, r12
    rax = t314;

    // 0x14093eddb: imul rax, r12
    rax = t315;

    // 0x14093eddf: mov rcx, rax
    rcx = v8823;

    // 0x14093ede2: shr rcx, 0x3c
    rcx = t316;

    // 0x14093ede6: mov r13, rax
    r13 = v8823;

    // 0x14093ede9: shr r13, 0x20
    r13 = t317;

    // 0x14093eded: shr r13, cl
    r13 = t318;

    // 0x14093edf0: xor r10, rbx
    r10 = t319;

    // 0x14093edf3: imul r10, r11
    r10 = t320;

    // 0x14093edf7: xor r13, rax
    r13 = t321;

    // 0x14093edfa: imul r13, r12
    r13 = t322;

    // 0x14093edfe: xor r13, r10
    r13 = t323;

    // 0x14093ee0b: xor rax, r13
    rax = t324;

    // 0x14093ee18: mov rbx, rdx
    rbx = v8772;

    // 0x14093ee1b: xor rbx, r11
    rbx = t325;

    // 0x14093ee1e: imul rbx, r11
    rbx = t326;

    // 0x14093ee22: mov rcx, rbx
    rcx = v8901;

    // 0x14093ee25: shr rcx, 0x3c
    rcx = t327;

    // 0x14093ee29: mov r12, rbx
    r12 = v8901;

    // 0x14093ee2c: shr r12, 0x20
    r12 = t328;

    // 0x14093ee30: shr r12, cl
    r12 = t329;

    // 0x14093ee33: xor r12, rbx
    r12 = t330;

    // 0x14093ee36: imul r12, r11
    r12 = t331;

    // 0x14093ee3a: xor r12, r10
    r12 = t332;

    // 0x14093ee47: xor r11, r12
    r11 = t333;

    // 0x14093ee4a: or r11, rax
    r11 = t334;

    // 0x14093ee57: xor rdx, rax
    rdx = t335;

    // 0x14093ee5a: imul rdx, rax
    rdx = t336;

    // 0x14093ee5e: mov rcx, rdx
    rcx = v8973;

    // 0x14093ee61: shr rcx, 0x3c
    rcx = t337;

    // 0x14093ee65: mov rbx, rdx
    rbx = v8973;

    // 0x14093ee68: shr rbx, 0x20
    rbx = t338;

    // 0x14093ee6c: shr rbx, cl
    rbx = t339;

    // 0x14093ee6f: xor rbx, rdx
    rbx = t340;

    // 0x14093ee72: imul rbx, rax
    rbx = t341;

    // 0x14093ee76: xor rbx, r10
    rbx = t342;

    // 0x14093ee83: xor rax, rbx
    rax = t343;

    // 0x14093ee89: or rax, r11
    rax = t344;

    // 0x14093ee8c: setne r13b
    r13 = t345;

    // 0x14093ee9a: mov rax, qword ptr [rbp - 0x60]
    rax = v3906;

    // 0x14093eeac: imul rcx, qword ptr [rbp - 0x50]
    rcx = t346;

    // 0x14093eeb1: add rdx, rcx
    rdx = v9055;

    // 0x14093eeb4: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7800;

    // 0x14093eebb: imul rdx, rbx
    rdx = t347;

    // 0x14093eed4: sub rcx, rdx
    rcx = t348;

    // 0x14093eed7: add r10, rcx
    r10 = v9090;

    // 0x14093eee1: add rax, rcx
    rax = v9090;

    // 0x14093eee8: mov r10, qword ptr [rbp - 0x28]
    r10 = v5627;

    // 0x14093eeec: add rcx, r10
    rcx = v9090;

    // 0x14093eefd: xor r10, r11
    r10 = v9157;

    // 0x14093ef04: mov rcx, r10
    rcx = v9166;

    // 0x14093ef0b: mov rax, r10
    rax = v9166;

    // 0x14093ef22: mov rcx, rax
    rcx = v9213;

    // 0x14093ef25: sub rcx, rsi
    rcx = t349;

    // 0x14093ef28: sub rcx, qword ptr [rbp - 0x88]
    rcx = t350;

    // 0x14093ef2f: sub rcx, qword ptr [rbp - 0x90]
    rcx = v9230;

    // 0x14093ef36: sub rcx, r9
    rcx = v9238;

    // 0x14093ef43: add rdx, rcx
    rdx = t351;

    // 0x14093ef46: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3407;

    // 0x14093ef4a: and dil, byte ptr [rbp - 8]
    rdi = t352;

    // 0x14093ef52: add r14, r9
    r14 = v8540;

    // 0x14093ef55: add r14, rdx
    r14 = v9277;

    // 0x14093ef62: sub rcx, r14
    rcx = t353;

    // 0x14093ef65: add rsi, qword ptr [rbp - 0xd8]
    rsi = t354;

    // 0x14093ef6c: add rsi, qword ptr [rbp - 0x40]
    rsi = t355;

    // 0x14093ef70: add rsi, r9
    rsi = v9311;

    // 0x14093ef73: add rsi, rdx
    rsi = v9319;

    // 0x14093ef80: add rdx, rsi
    rdx = t356;

    // 0x14093ef8f: add rdx, rcx
    rdx = v9337;

    // 0x14093efa4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3841;

    // 0x14093efa8: sub rcx, rsi
    rcx = t357;

    // 0x14093efb5: add rdx, rcx
    rdx = t358;

    // 0x14093efb8: imul rdx, qword ptr [rbp - 0x18]
    rdx = v9402;

    // 0x14093efbd: add rsi, rdx
    rsi = t359;

    // 0x14093efca: sub rcx, rsi
    rcx = t360;

    // 0x14093efd2: add rsi, rcx
    rsi = v9414;

    // 0x14093efd9: add rcx, rdx
    rcx = v9410;

    // 0x14093efea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5833;

    // 0x14093efee: imul r8, rcx
    r8 = t361;

    // 0x14093effc: imul r14, rcx
    r14 = t362;

    // 0x14093f000: mov rdx, rbx
    rdx = v9067;

    // 0x14093f003: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3932;

    // 0x14093f02e: add rdi, rcx
    rdi = v9515;

    // 0x14093f031: mov r11, qword ptr [rbp - 0x38]
    r11 = v6945;

    // 0x14093f03d: sub rcx, rdi
    rcx = v9515;

    // 0x14093f052: add rdx, rcx
    rdx = v9544;

    // 0x14093f055: add r8, rdx
    r8 = v9478;

    // 0x14093f058: add r14, rdx
    r14 = v9484;

    // 0x14093f05f: add rdi, rcx
    rdi = v9544;

    // 0x14093f070: add r12, rcx
    r12 = v9544;

    // 0x14093f081: add r10, rcx
    r10 = v9544;

    // 0x14093f08e: add r9, qword ptr [rbp - 0xa8]
    r9 = t363;

    // 0x14093f095: imul r9, rbx
    r9 = t364;

    // 0x14093f099: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7829;

    // 0x14093f0a0: sub rcx, r9
    rcx = t365;

    // 0x14093f0ad: add rdx, rcx
    rdx = t366;

    // 0x14093f0b0: imul rdx, r11
    rdx = v9650;

    // 0x14093f0bb: lea rcx, [r9 + rdx]
    rcx = t367;

    // 0x14093f0bf: sub r15, rcx
    r15 = t368;

    // 0x14093f0cc: add rsi, r15
    rsi = t369;

    // 0x14093f0cf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8318;

    // 0x14093f0de: add rcx, rsi
    rcx = v9673;

    // 0x14093f0eb: sub r11, rcx
    r11 = t370;

    // 0x14093f0ee: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8552;

    // 0x14093f0fd: add rcx, r11
    rcx = v9710;

    // 0x14093f100: sub rax, rcx
    rax = t371;

    // 0x14093f10d: add r11, rax
    r11 = t372;

    // 0x14093f11b: neg rcx
    rcx = t373;

    // 0x14093f11e: sub rcx, r11
    rcx = v9786;

    // 0x14093f12b: add rax, rcx
    rax = t374;

    // 0x14093f12e: mov r15, rax
    r15 = v9804;

    // 0x14093f131: mov rax, qword ptr [rbp - 0x18]
    rax = v8010;

    // 0x14093f139: sub r12, rdi
    r12 = v9602;

    // 0x14093f140: mov r11, rdx
    r11 = v9693;

    // 0x14093f143: sub r8, rdi
    r8 = v9568;

    // 0x14093f14d: sub r8, r12
    r8 = v9834;

    // 0x14093f150: mov rcx, rsi
    rcx = v9728;

    // 0x14093f15e: sub r14, rdi
    r14 = v9576;

    // 0x14093f161: sub r14, r12
    r14 = v9878;

    // 0x14093f164: sub r14, r8
    r14 = v9886;

    // 0x14093f16b: sub r10, rdi
    r10 = v9616;

    // 0x14093f16e: sub r10, r12
    r10 = v9906;

    // 0x14093f171: sub r10, r8
    r10 = v9914;

    // 0x14093f174: sub r10, r14
    r10 = v9922;

    // 0x14093f177: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9345;

    // 0x14093f18a: or rdx, r13
    rdx = v9195;

    // 0x14093f18d: mov rsi, qword ptr [rbp - 8]
    rsi = v9455;

    // 0x14093f191: neg rsi
    rsi = t375;

    // 0x14093f194: mov r15, rdx
    r15 = v9959;

    // 0x14093f197: mov rdi, rdx
    rdi = v9959;

    // 0x14093f19e: or r15, rcx
    r15 = v9861;

    // 0x14093f1a1: mov r8, rcx
    r8 = v9861;

    // 0x14093f1a8: add rsi, qword ptr [rbp - 0x58]
    rsi = v9436;

    // 0x14093f1b0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3672;

    // 0x14093f1b7: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7158;

    // 0x14093f1be: sub rdx, rcx
    rdx = t376;

    // 0x14093f1c1: imul rdx, rax
    rdx = v10027;

    // 0x14093f1c5: lea rax, [rdx + rcx]
    rax = t377;

    // 0x14093f1c9: mov rsi, rdx
    rsi = v10035;

    // 0x14093f1cc: mov rdx, rcx
    rdx = v10023;

    // 0x14093f1d9: sub rcx, rax
    rcx = t378;

    // 0x14093f1e0: add rax, rcx
    rax = v10039;

    // 0x14093f1e3: add rcx, rsi
    rcx = v10041;

    // 0x14093f1f0: imul r11, rdx
    r11 = t379;

    // 0x14093f1f4: sub r11, rcx
    r11 = t380;

    // 0x14093f1f7: neg rcx
    rcx = t381;

    // 0x14093f1fe: add rax, rcx
    rax = v10059;

    // 0x14093f201: sub r11, rcx
    r11 = v10081;

    // 0x14093f208: add r11, rax
    r11 = v10101;

    // 0x14093f219: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3893;

    // 0x14093f220: imul rdi, rcx
    rdi = t382;

    // 0x14093f22e: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x14093f243: imul r8, qword ptr [rbp - 0xe8]
    r8 = t383;

    // 0x14093f258: add r8, rdx
    r8 = t384;

    // 0x14093f25b: mov rax, rbx
    rax = v9067;

    // 0x14093f25e: imul r8, rbx
    r8 = t385;

    // 0x14093f262: imul rax, rcx
    rax = t386;

    // 0x14093f270: mov rsi, rax
    rsi = v10191;

    // 0x14093f273: imul rsi, rbx
    rsi = t387;

    // 0x14093f277: add rsi, rdi
    rsi = t388;

    // 0x14093f284: imul rax, rdi
    rax = t389;

    // 0x14093f299: imul r13, rcx
    r13 = t390;

    // 0x14093f29d: add rdi, r13
    rdi = t391;

    // 0x14093f2aa: add r13, rdi
    r13 = t392;

    // 0x14093f2b7: imul rdi, rcx
    rdi = t393;

    // 0x14093f2bb: imul rcx, rbx
    rcx = t394;

    // 0x14093f2bf: add rdi, rax
    rdi = t395;

    // 0x14093f2c2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6945;

    // 0x14093f2c6: imul rdi, rbx
    rdi = v10260;

    // 0x14093f2ca: sub rax, rdi
    rax = t396;

    // 0x14093f2cd: add r13, rax
    r13 = t397;

    // 0x14093f2d0: add rcx, rax
    rcx = t398;

    // 0x14093f2d3: mov rax, qword ptr [rbp - 0x10]
    rax = v8318;

    // 0x14093f2d7: or rax, qword ptr [rbp - 0x18]
    rax = v8010;

    // 0x14093f2db: imul r13, rax
    r13 = v10282;

    // 0x14093f2df: sub rcx, r13
    rcx = t399;

    // 0x14093f2e6: add rdi, rsi
    rdi = t400;

    // 0x14093f2e9: add rdi, r13
    rdi = t401;

    // 0x14093f2ec: add rdi, rcx
    rdi = v10331;

    // 0x14093f2f9: imul rsi, qword ptr [rbp - 0x50]
    rsi = t402;

    // 0x14093f2fe: add rsi, qword ptr [rbp - 0x98]
    rsi = t403;

    // 0x14093f305: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9098;

    // 0x14093f30c: imul rcx, rbx
    rcx = v10361;

    // 0x14093f310: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9117;

    // 0x14093f314: sub rbx, rcx
    rbx = t404;

    // 0x14093f317: imul rax, rbx
    rax = v10369;

    // 0x14093f31b: sub rbx, rax
    rbx = t405;

    // 0x14093f31e: mov r15, rbx
    r15 = v10381;

    // 0x14093f32b: add rbx, r15
    rbx = t406;

    // 0x14093f32e: add rsi, rcx
    rsi = t407;

    // 0x14093f331: mov r15, rcx
    r15 = v10363;

    // 0x14093f334: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9138;

    // 0x14093f338: sub rcx, r15
    rcx = t408;

    // 0x14093f33b: add rsi, rax
    rsi = t409;

    // 0x14093f33e: sub rcx, rax
    rcx = t410;

    // 0x14093f341: mov r15, qword ptr [rbp - 0x70]
    r15 = v8552;

    // 0x14093f349: add rsi, rbx
    rsi = v10421;

    // 0x14093f34c: sub rcx, rbx
    rcx = v10429;

    // 0x14093f34f: mov r13, qword ptr [rbp - 0x40]
    r13 = v9959;

    // 0x14093f357: add rcx, rsi
    rcx = v10443;

    // 0x14093f35e: mov rax, qword ptr [rbp - 0x120]
    rax = v8139;

    // 0x14093f365: or rax, qword ptr [rbp - 0xe0]
    rax = v10484;

    // 0x14093f373: or rax, qword ptr [rbp - 0x118]
    rax = v10493;

    // 0x14093f37a: or rax, r15
    rax = v10500;

    // 0x14093f37d: mov rcx, r15
    rcx = v10437;

    // 0x14093f380: or rax, r13
    rax = v10507;

    // 0x14093f38d: imul rsi, rax
    rsi = v10523;

    // 0x14093f3c7: add rbx, rsi
    rbx = v10545;

    // 0x14093f3ca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9529;

    // 0x14093f3ce: add rsi, rbx
    rsi = v10555;

    // 0x14093f3d1: add rsi, qword ptr [rbp - 0xf0]
    rsi = v9816;

    // 0x14093f3d8: add rsi, r12
    rsi = v9828;

    // 0x14093f3db: add rsi, qword ptr [rbp - 0xf8]
    rsi = v9863;

    // 0x14093f3e2: add rsi, r14
    rsi = v9902;

    // 0x14093f3e5: add rsi, r10
    rsi = v9940;

    // 0x14093f3f6: imul rsi, qword ptr [rbp - 0x78]
    rsi = t411;

    // 0x14093f3fb: sub rdx, r8
    rdx = t412;

    // 0x14093f3fe: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2794;

    // 0x14093f405: add r10, rdx
    r10 = t413;

    // 0x14093f408: mov r15, qword ptr [rbp - 0x38]
    r15 = v6945;

    // 0x14093f40c: imul r10, r15
    r10 = v10640;

    // 0x14093f410: sub rdx, r10
    rdx = t414;

    // 0x14093f413: mov r14, r10
    r14 = v10650;

    // 0x14093f420: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3945;

    // 0x14093f427: imul r10, rbx
    r10 = t415;

    // 0x14093f42b: add rbx, rdx
    rbx = t416;

    // 0x14093f42e: imul rbx, qword ptr [rbp - 0x18]
    rbx = v10672;

    // 0x14093f433: sub rdx, rbx
    rdx = t417;

    // 0x14093f436: add r10, rdx
    r10 = t418;

    // 0x14093f439: add rsi, rdx
    rsi = t419;

    // 0x14093f43c: add rdx, qword ptr [rbp - 0xc8]
    rdx = t420;

    // 0x14093f443: add r8, qword ptr [rbp - 0x58]
    r8 = t421;

    // 0x14093f447: add r8, r14
    r8 = t422;

    // 0x14093f44a: add r8, rbx
    r8 = t423;

    // 0x14093f44d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8318;

    // 0x14093f455: sub rsi, r10
    rsi = v10700;

    // 0x14093f458: sub rdx, r10
    rdx = v10708;

    // 0x14093f45b: add r8, r10
    r8 = v10732;

    // 0x14093f462: mov r14, rcx
    r14 = v10514;

    // 0x14093f465: sub rdx, rsi
    rdx = v10754;

    // 0x14093f468: add r8, rsi
    r8 = v10762;

    // 0x14093f475: add r10, r8
    r10 = t424;

    // 0x14093f47c: add r10, rdx
    r10 = v10794;

    // 0x14093f47f: add r9, qword ptr [rbp - 0xd8]
    r9 = t425;

    // 0x14093f486: add r9, qword ptr [rbp - 0xa8]
    r9 = t426;

    // 0x14093f48d: add r9, qword ptr [rbp - 0xa0]
    r9 = v10822;

    // 0x14093f494: add r9, qword ptr [rbp - 0x90]
    r9 = v10830;

    // 0x14093f49b: add r9, qword ptr [rbp - 0x88]
    r9 = v10838;

    // 0x14093f4ac: add rcx, r9
    rcx = t427;

    // 0x14093f4af: add rcx, qword ptr [rbp - 0x100]
    rcx = v10856;

    // 0x14093f4b8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7741;

    // 0x14093f4bf: or rsi, qword ptr [rbp - 0xb8]
    rsi = t428;

    // 0x14093f4c6: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x14093f4cd: mov r9, qword ptr [rbp - 0x28]
    r9 = v9362;

    // 0x14093f4d5: mov rsi, qword ptr [rbp - 8]
    rsi = v10004;

    // 0x14093f4eb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10465;

    // 0x14093f4ff: mov rax, qword ptr [rbp - 0x20]
    rax = v10605;

    // 0x14093f51b: setne dl
    rdx = t429;

    // 0x14093f51e: or rdx, r15
    rdx = t430;

    // 0x14093f52b: imul rcx, rdx
    rcx = t431;

    // 0x14093f52f: add rcx, qword ptr [rbp - 0x158]
    rcx = t432;

    // 0x14093f540: imul rsi, rdx
    rsi = t433;

    // 0x14093f54e: add rax, rsi
    rax = t434;

    // 0x14093f551: imul rax, qword ptr [rbp - 0x18]
    rax = v11028;

    // 0x14093f556: sub rsi, rax
    rsi = t435;

    // 0x14093f563: add rdx, rsi
    rdx = t436;

    // 0x14093f56a: sub rsi, rdx
    rsi = v11040;

    // 0x14093f577: add rdi, rsi
    rdi = t437;

    // 0x14093f57e: sub rsi, rdi
    rsi = v11062;

    // 0x14093f58b: add r8, rsi
    r8 = t438;

    // 0x14093f592: add rax, rcx
    rax = t439;

    // 0x14093f595: add rax, rdx
    rax = v11106;

    // 0x14093f598: add rax, rdi
    rax = v11114;

    // 0x14093f59b: add rax, r8
    rax = v11122;

    // 0x14093f5a8: add rcx, rax
    rcx = t440;

    // 0x14093f5ab: add rcx, r9
    rcx = t441;

    // 0x14093f5b5: pop rbp
    rbp = v2057;

    // 0x1403dd85c: mov rsp, r12
    rsp = v10888;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10903;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10121;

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
    r9 = v10339;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10938;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10539;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10962;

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
    rdx = v10806;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dd86c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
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
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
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
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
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
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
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
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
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
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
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
    *(uint8_t*)0x7fff001fef67 = t498;
    *(uint8_t*)0x7fff001fef66 = t499;
    *(uint8_t*)0x7fff001fef65 = t500;
    *(uint8_t*)0x7fff001fef64 = t501;
    *(uint8_t*)0x7fff001fef63 = t502;
    *(uint8_t*)0x7fff001fef62 = t503;
    *(uint8_t*)0x7fff001fef61 = t504;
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
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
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
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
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

    // 0x140461134: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa0926: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa0937: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14093dccc: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14093dce7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t526;
    *(uint8_t*)0x7fff001fed4e = t527;
    *(uint8_t*)0x7fff001fed4d = t528;
    *(uint8_t*)0x7fff001fed4c = t529;
    *(uint8_t*)0x7fff001fed4b = t530;
    *(uint8_t*)0x7fff001fed4a = t531;
    *(uint8_t*)0x7fff001fed49 = t532;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x14093dd02: cmp r14, rax
    *(bytes<0>*)<sym> = 0xebe7a47f3faa2a4c;

    // 0x14093dd08: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2826;

    // 0x14093dd23: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v2850;

    // 0x14093dd38: mov eax, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14093ddb6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v2890;

    // 0x14093de42: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t548;
    *(uint8_t*)0x7fff001fee1e = t549;
    *(uint8_t*)0x7fff001fee1d = t550;
    *(uint8_t*)0x7fff001fee1c = t551;
    *(uint8_t*)0x7fff001fee1b = t552;
    *(uint8_t*)0x7fff001fee1a = t553;
    *(uint8_t*)0x7fff001fee19 = t554;
    *(uint64_t*)0x7fff001fee18 = v3174;

    // 0x14093de4c: mov edx, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14093de4f: shr edx, 0x1a
    *(bytes<0>*)<sym> = t555;

    // 0x14093de52: mov edi, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14093de55: shr edi, 0xd
    *(bytes<0>*)<sym> = t556;

    // 0x14093de60: and ebx, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x14093de63: mov r8d, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14093de66: and r8d, r13d
    *(bytes<0>*)<sym> = t558;

    // 0x14093de69: lea r9d, [r11 + 1]
    *(bytes<0>*)<sym> = t559;

    // 0x14093de6d: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t560;
    *(uint8_t*)0x7fff001fed6e = t561;
    *(uint8_t*)0x7fff001fed6d = t562;
    *(uint8_t*)0x7fff001fed6c = t563;
    *(uint8_t*)0x7fff001fed6b = t545;
    *(uint8_t*)0x7fff001fed6a = t546;
    *(uint8_t*)0x7fff001fed69 = t547;
    *(uint64_t*)0x7fff001fed68 = v2879;

    // 0x14093de74: and r9d, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x14093de77: cmp r9w, r8w
    *(bytes<0>*)<sym> = t565;

    // 0x14093de7f: add edi, 0x1ffc
    *(bytes<0>*)<sym> = t566;

    // 0x14093de85: and edi, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x14093de88: cmp di, bx
    *(bytes<0>*)<sym> = t568;

    // 0x14093de94: mov edi, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x14093de97: shr edi, 0x1f
    *(bytes<0>*)<sym> = t569;

    // 0x14093deb1: movzx ecx, cl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14093deb4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t572;
    *(uint8_t*)0x7fff001fee16 = t573;
    *(uint8_t*)0x7fff001fee15 = t574;
    *(uint8_t*)0x7fff001fee14 = t575;
    *(uint8_t*)0x7fff001fee13 = t576;
    *(uint8_t*)0x7fff001fee12 = t577;
    *(uint8_t*)0x7fff001fee11 = t578;
    *(uint64_t*)0x7fff001fee10 = v3407;

    // 0x14093deda: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3452;

    // 0x14093deeb: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xab;
    *(uint8_t*)0x7fff001fedb6 = 0x42;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0x38;
    *(uint8_t*)0x7fff001fedb3 = 0x8c;
    *(uint8_t*)0x7fff001fedb2 = 0x1a;
    *(uint8_t*)0x7fff001fedb1 = 0x75;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14093defe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x17abd3c41062fd31;

    // 0x14093df04: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3506;

    // 0x14093df17: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x17abd3c41062fd32;

    // 0x14093df20: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3536;

    // 0x14093df2b: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t579;
    *(uint8_t*)0x7fff001fede6 = t580;
    *(uint8_t*)0x7fff001fede5 = t581;
    *(uint8_t*)0x7fff001fede4 = t582;
    *(uint8_t*)0x7fff001fede3 = t583;
    *(uint8_t*)0x7fff001fede2 = t584;
    *(uint8_t*)0x7fff001fede1 = t585;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14093df32: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v3566;

    // 0x14093df6a: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t593;
    *(uint8_t*)0x7fff001fee0e = t594;
    *(uint8_t*)0x7fff001fee0d = t595;
    *(uint8_t*)0x7fff001fee0c = t596;
    *(uint8_t*)0x7fff001fee0b = t597;
    *(uint8_t*)0x7fff001fee0a = t598;
    *(uint8_t*)0x7fff001fee09 = t599;
    *(uint64_t*)0x7fff001fee08 = v3653;

    // 0x14093df73: mov r11d, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t600;

    // 0x14093df7e: and ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x14093df80: lea eax, [r11 + rdx]
    *(bytes<0>*)<sym> = t602;

    // 0x14093df87: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t603;
    *(uint8_t*)0x7fff001fed76 = t604;
    *(uint8_t*)0x7fff001fed75 = t605;
    *(uint8_t*)0x7fff001fed74 = t606;
    *(uint8_t*)0x7fff001fed73 = t607;
    *(uint8_t*)0x7fff001fed72 = t608;
    *(uint8_t*)0x7fff001fed71 = t609;
    *(uint64_t*)0x7fff001fed70 = v3672;

    // 0x14093df90: sub eax, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x14093df9a: and esi, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x14093df9c: and edx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x14093df9e: and eax, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x14093dfa0: mov ecx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x14093dfa2: shr ecx, 0x15
    *(bytes<0>*)<sym> = t615;

    // 0x14093dfa5: shr r11d, 0x15
    *(bytes<0>*)<sym> = t616;

    // 0x14093dfac: and edi, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x14093dfae: cmp edx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x14093dfb4: cmp edx, esi
    *(bytes<0>*)<sym> = t619;

    // 0x14093dfba: sub r11d, edi
    *(bytes<0>*)<sym> = t620;

    // 0x14093dfbd: shl r11d, 0x15
    *(bytes<0>*)<sym> = t621;

    // 0x14093dfc1: or r11d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x14093dfc8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x89;
    *(uint8_t*)0x7fff001fed5e = 0x65;
    *(uint8_t*)0x7fff001fed5d = 0x51;
    *(uint8_t*)0x7fff001fed5c = 0x4e;
    *(uint8_t*)0x7fff001fed5b = 0x82;
    *(uint8_t*)0x7fff001fed5a = 0xa4;
    *(uint8_t*)0x7fff001fed59 = 0xa5;
    *(uint64_t*)0x7fff001fed58 = v3828;

    // 0x14093dfd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t623;
    *(uint8_t*)0x7fff001fedde = t624;
    *(uint8_t*)0x7fff001feddd = t625;
    *(uint8_t*)0x7fff001feddc = t626;
    *(uint8_t*)0x7fff001feddb = t627;
    *(uint8_t*)0x7fff001fedda = t628;
    *(uint8_t*)0x7fff001fedd9 = t629;
    *(uint64_t*)0x7fff001fedd8 = v3841;

    // 0x14093dfe0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t630;
    *(uint8_t*)0x7fff001fedee = t631;
    *(uint8_t*)0x7fff001feded = t632;
    *(uint8_t*)0x7fff001fedec = t633;
    *(uint8_t*)0x7fff001fedeb = t634;
    *(uint8_t*)0x7fff001fedea = t635;
    *(uint8_t*)0x7fff001fede9 = t636;
    *(uint64_t*)0x7fff001fede8 = v3854;

    // 0x14093dfec: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3867;

    // 0x14093dff8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3880;

    // 0x14093e007: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t637;
    *(uint8_t*)0x7fff001fecfe = t638;
    *(uint8_t*)0x7fff001fecfd = t639;
    *(uint8_t*)0x7fff001fecfc = t640;
    *(uint8_t*)0x7fff001fecfb = t641;
    *(uint8_t*)0x7fff001fecfa = t642;
    *(uint8_t*)0x7fff001fecf9 = t643;
    *(uint64_t*)0x7fff001fecf8 = v3893;

    // 0x14093e016: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3906;

    // 0x14093e022: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3919;

    // 0x14093e031: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3932;

    // 0x14093e040: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t644;
    *(uint8_t*)0x7fff001fece6 = t645;
    *(uint8_t*)0x7fff001fece5 = t646;
    *(uint8_t*)0x7fff001fece4 = t647;
    *(uint8_t*)0x7fff001fece3 = t648;
    *(uint8_t*)0x7fff001fece2 = t649;
    *(uint8_t*)0x7fff001fece1 = t650;
    *(uint64_t*)0x7fff001fece0 = v3945;

    // 0x14093e05c: cmp al, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14093e061: cmp dl, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e067: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x14093e06f: mov ecx, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x14093e076: mov esi, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x14093e081: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14093e087: cmp al, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x14093e093: cmp bl, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x14093e0b7: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x14093e0e8: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e0f2: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e11e: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e127: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e136: cmp dx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e143: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e1af: cmp r9w, ax
    *(bytes<0>*)<sym> = 0xffd;

    // 0x14093e1d7: cmp ax, r10w
    *(bytes<0>*)<sym> = 0xebe;

    // 0x14093e1ee: cmp r9w, di
    *(bytes<0>*)<sym> = 0x284;

    // 0x14093e212: test r10w, r10w
    *(bytes<0>*)<sym> = 0x1f;

    // 0x14093e22b: cmp ax, r12w
    *(bytes<0>*)<sym> = 0xffe1;

    // 0x14093e26b: cmp ax, di
    *(bytes<0>*)<sym> = 0x508;

    // 0x14093e27a: cmp di, r12w
    *(bytes<0>*)<sym> = 0xffc3;

    // 0x14093e282: test cx, cx
    *(bytes<0>*)<sym> = 0x3d;

    // 0x14093e2b2: cmp dx, di
    *(bytes<0>*)<sym> = 0x1000;

    // 0x14093e2e0: cmp di, ax
    *(bytes<0>*)<sym> = 0x7;

    // 0x14093e2eb: cmp di, r14w
    *(bytes<0>*)<sym> = 0x2;

    // 0x14093e2fe: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e305: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e368: cmp si, ax
    *(bytes<0>*)<sym> = 0xfe89;

    // 0x14093e383: cmp ax, bx
    *(bytes<0>*)<sym> = 0xa9a;

    // 0x14093e3da: cmp si, di
    *(bytes<0>*)<sym> = 0x124;

    // 0x14093e3f1: sub ecx, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x14093e40c: mov dword ptr [rdx + rsi], ecx
    *(uint8_t*)0x7fff001fedcb = t654;
    *(uint8_t*)0x7fff001fedca = t655;
    *(uint8_t*)0x7fff001fedc9 = t656;
    *(uint8_t*)0x7fff001fedc8 = t657;
    *(uint32_t*)0x7fff001fedc8 = v3820;

    // 0x14093e457: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5627;

    // 0x14093e4ff: movzx r14d, byte ptr [rcx + rsi]
    *(bytes<0>*)<sym> = t658;

    // 0x14093e52e: cmp rdx, r9
    *(bytes<0>*)<sym> = t659;

    // 0x14093e531: adc ecx, 0
    *(bytes<0>*)<sym> = t660;

    // 0x14093e556: mov edx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x14093e55b: lea ecx, [rsi + 3]
    *(bytes<0>*)<sym> = t662;

    // 0x14093e566: mov edx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x14093e56e: mov esi, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x14093e577: cmp dl, bl
    *(bytes<0>*)<sym> = t664;

    // 0x14093e57c: cmp bl, sil
    *(bytes<0>*)<sym> = t665;

    // 0x14093e58a: shr eax, cl
    *(bytes<0>*)<sym> = t666;

    // 0x14093e591: lea r8d, [rax + r14]
    *(bytes<0>*)<sym> = t667;

    // 0x14093e598: lea edx, [rcx + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x14093e5b2: shr edx, 3
    *(bytes<0>*)<sym> = t669;

    // 0x14093e5bf: mov ebx, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x14093e5c4: cmp r10b, dil
    *(bytes<0>*)<sym> = t671;

    // 0x14093e5cf: cmp r8b, dil
    *(bytes<0>*)<sym> = t672;

    // 0x14093e5d9: mov r11d, edx
    *(bytes<0>*)<sym> = t673;

    // 0x14093e5e1: mov r12d, edx
    *(bytes<0>*)<sym> = t674;

    // 0x14093e5ff: cmp r9b, r11b
    *(bytes<0>*)<sym> = t675;

    // 0x14093e609: test sil, 7
    *(bytes<0>*)<sym> = t676;

    // 0x14093e617: cmp r12b, r11b
    *(bytes<0>*)<sym> = t677;

    // 0x14093e623: test bl, 7
    *(bytes<0>*)<sym> = t678;

    // 0x14093e645: mov byte ptr [r15 + r12], dl
    *(uint8_t*)0x7fff001fedc8 = t679;
    *(uint8_t*)0x7fff001fedc8 = t679;

    // 0x14093e650: mov r8d, dword ptr [r15 + r12]
    *(bytes<0>*)<sym> = t680;

    // 0x14093e657: and ecx, r14d
    *(bytes<0>*)<sym> = t681;

    // 0x14093e65a: add ecx, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x14093e65c: lea edx, [r8 + r14]
    *(bytes<0>*)<sym> = t683;

    // 0x14093e660: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t684;
    *(uint8_t*)0x7fff001fedee = t685;
    *(uint8_t*)0x7fff001feded = t686;
    *(uint8_t*)0x7fff001fedec = t687;
    *(uint8_t*)0x7fff001fedeb = t688;
    *(uint8_t*)0x7fff001fedea = t689;
    *(uint8_t*)0x7fff001fede9 = t690;
    *(uint64_t*)0x7fff001fede8 = v5833;

    // 0x14093e666: sub edx, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x14093e66d: and edi, eax
    *(bytes<0>*)<sym> = t692;

    // 0x14093e66f: and edx, eax
    *(bytes<0>*)<sym> = t693;

    // 0x14093e674: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t694;
    *(uint8_t*)0x7fff001fed9e = t695;
    *(uint8_t*)0x7fff001fed9d = t696;
    *(uint8_t*)0x7fff001fed9c = t697;
    *(uint8_t*)0x7fff001fed9b = v5572;
    *(uint8_t*)0x7fff001fed9a = v5573;
    *(uint8_t*)0x7fff001fed99 = v5574;
    *(uint64_t*)0x7fff001fed98 = v6387;

    // 0x14093e67b: shr esi, 0xd
    *(bytes<0>*)<sym> = t698;

    // 0x14093e680: cmp r14w, di
    *(bytes<0>*)<sym> = t699;

    // 0x14093e687: add esi, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x14093e68b: and ebx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x14093e68d: cmp di, dx
    *(bytes<0>*)<sym> = t702;

    // 0x14093e694: mov edi, esi
    *(bytes<0>*)<sym> = t703;

    // 0x14093e696: shl esi, 0xd
    *(bytes<0>*)<sym> = t704;

    // 0x14093e699: or esi, edx
    *(bytes<0>*)<sym> = t705;

    // 0x14093e69b: and edi, eax
    *(bytes<0>*)<sym> = t706;

    // 0x14093e6a0: shr edx, 0x1a
    *(bytes<0>*)<sym> = t707;

    // 0x14093e6a3: test ebx, ebx
    *(bytes<0>*)<sym> = v6500;

    // 0x14093e6ae: cmp bx, di
    *(bytes<0>*)<sym> = t708;

    // 0x14093e6b4: movzx edi, cl
    *(bytes<0>*)<sym> = t709;
    *(bytes<0>*)<sym> = t710;

    // 0x14093e6b7: shl edi, 0x1a
    *(bytes<0>*)<sym> = t711;

    // 0x14093e6bf: and esi, eax
    *(bytes<0>*)<sym> = t712;

    // 0x14093e6e6: or esi, edi
    *(bytes<0>*)<sym> = t713;

    // 0x14093e73b: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5837;

    // 0x14093e7bc: mov dword ptr [r15 + r12], esi
    *(uint8_t*)0x7fff001fedcb = t714;
    *(uint8_t*)0x7fff001fedca = t715;
    *(uint8_t*)0x7fff001fedc9 = t716;
    *(uint8_t*)0x7fff001fedc8 = t717;
    *(uint32_t*)0x7fff001fedc8 = v6663;

    // 0x14093e7d4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093e7e1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6945;

    // 0x14093e8a5: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7158;

    // 0x14093e8c7: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t718;

    // 0x14093e8d1: and ebx, edi
    *(bytes<0>*)<sym> = t719;

    // 0x14093e8d6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t720;
    *(uint8_t*)0x7fff001fede6 = t721;
    *(uint8_t*)0x7fff001fede5 = t722;
    *(uint8_t*)0x7fff001fede4 = t723;
    *(uint8_t*)0x7fff001fede3 = t714;
    *(uint8_t*)0x7fff001fede2 = t715;
    *(uint8_t*)0x7fff001fede1 = t716;
    *(uint64_t*)0x7fff001fede0 = v7100;

    // 0x14093e8da: shr r8d, 0xd
    *(bytes<0>*)<sym> = t724;

    // 0x14093e8de: cmp bx, 1
    *(bytes<0>*)<sym> = t725;

    // 0x14093e8e7: or ecx, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x14093e8ea: shl r8d, 0xd
    *(bytes<0>*)<sym> = t727;

    // 0x14093e8ee: or r8d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x14093e8f1: and ecx, edi
    *(bytes<0>*)<sym> = t729;

    // 0x14093e8f5: shr ebx, 0x1a
    *(bytes<0>*)<sym> = t730;

    // 0x14093e8f8: cmp cx, 1
    *(bytes<0>*)<sym> = t731;

    // 0x14093e904: and r8d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x14093e907: movzx ecx, bl
    *(bytes<0>*)<sym> = t733;
    *(bytes<0>*)<sym> = t734;

    // 0x14093e90a: shl ecx, 0x1a
    *(bytes<0>*)<sym> = t735;

    // 0x14093e90d: or r8d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x14093e910: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t737;
    *(uint8_t*)0x7fff001fedbe = t738;
    *(uint8_t*)0x7fff001fedbd = t739;
    *(uint8_t*)0x7fff001fedbc = t740;
    *(uint8_t*)0x7fff001fedbb = t741;
    *(uint8_t*)0x7fff001fedba = t742;
    *(uint8_t*)0x7fff001fedb9 = t743;
    *(uint64_t*)0x7fff001fedb8 = v7348;

    // 0x14093e9f1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t744;
    *(uint8_t*)0x7fff001fed8e = t745;
    *(uint8_t*)0x7fff001fed8d = t746;
    *(uint8_t*)0x7fff001fed8c = t747;
    *(uint8_t*)0x7fff001fed8b = t748;
    *(uint8_t*)0x7fff001fed8a = t749;
    *(uint8_t*)0x7fff001fed89 = t750;
    *(uint64_t*)0x7fff001fed88 = v7606;

    // 0x14093ea0a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t751;
    *(uint8_t*)0x7fff001fed7e = t752;
    *(uint8_t*)0x7fff001fed7d = t753;
    *(uint8_t*)0x7fff001fed7c = t754;
    *(uint8_t*)0x7fff001fed7b = t755;
    *(uint8_t*)0x7fff001fed7a = t756;
    *(uint8_t*)0x7fff001fed79 = t757;
    *(uint64_t*)0x7fff001fed78 = v7641;

    // 0x14093ea40: mov qword ptr [rsi + r14], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7701;

    // 0x14093ea5e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t758;
    *(uint8_t*)0x7fff001fed0e = t759;
    *(uint8_t*)0x7fff001fed0d = t760;
    *(uint8_t*)0x7fff001fed0c = t761;
    *(uint8_t*)0x7fff001fed0b = t762;
    *(uint8_t*)0x7fff001fed0a = t763;
    *(uint8_t*)0x7fff001fed09 = t764;
    *(uint64_t*)0x7fff001fed08 = v7741;

    // 0x14093ea8b: and r8d, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x14093ea8e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t766;
    *(uint8_t*)0x7fff001fed26 = t767;
    *(uint8_t*)0x7fff001fed25 = t768;
    *(uint8_t*)0x7fff001fed24 = t769;
    *(uint8_t*)0x7fff001fed23 = t770;
    *(uint8_t*)0x7fff001fed22 = t771;
    *(uint8_t*)0x7fff001fed21 = t772;
    *(uint64_t*)0x7fff001fed20 = v7800;

    // 0x14093ea9f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7829;

    // 0x14093eb3d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8010;

    // 0x14093eb5d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8052;

    // 0x14093eba6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8139;

    // 0x14093ebe0: mov dword ptr [r12 + rdi], ecx
    *(uint8_t*)0x7fff001fedcb = t741;
    *(uint8_t*)0x7fff001fedca = t742;
    *(uint8_t*)0x7fff001fedc9 = t743;
    *(uint8_t*)0x7fff001fedc8 = t773;
    *(uint32_t*)0x7fff001fedc8 = v7347;

    // 0x14093ebfe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38a3b56c96d0fee4;

    // 0x14093ec05: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8261;

    // 0x14093ec3c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8318;

    // 0x14093ec50: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t774;
    *(uint8_t*)0x7fff001fedae = t775;
    *(uint8_t*)0x7fff001fedad = t776;
    *(uint8_t*)0x7fff001fedac = t777;
    *(uint8_t*)0x7fff001fedab = t778;
    *(uint8_t*)0x7fff001fedaa = t779;
    *(uint8_t*)0x7fff001feda9 = t780;
    *(uint64_t*)0x7fff001feda8 = v8027;

    // 0x14093ecca: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v8501;

    // 0x14093ecde: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t781;
    *(uint8_t*)0x7fff001fedf6 = t782;
    *(uint8_t*)0x7fff001fedf5 = t783;
    *(uint8_t*)0x7fff001fedf4 = t784;
    *(uint8_t*)0x7fff001fedf3 = t785;
    *(uint8_t*)0x7fff001fedf2 = t786;
    *(uint8_t*)0x7fff001fedf1 = t787;
    *(uint64_t*)0x7fff001fedf0 = v8527;

    // 0x14093ecf6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8552;

    // 0x14093ed0d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5df4c784c8285366;

    // 0x14093ed51: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe24f30452fa04e33;

    // 0x14093ed93: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xff9868432e26b3ac;

    // 0x14093eebf: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t788;
    *(uint8_t*)0x7fff001fed9e = t789;
    *(uint8_t*)0x7fff001fed9d = t790;
    *(uint8_t*)0x7fff001fed9c = t791;
    *(uint8_t*)0x7fff001fed9b = t792;
    *(uint8_t*)0x7fff001fed9a = t793;
    *(uint8_t*)0x7fff001fed99 = t794;
    *(uint64_t*)0x7fff001fed98 = v9069;

    // 0x14093eeda: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t795;
    *(uint8_t*)0x7fff001fed2e = t796;
    *(uint8_t*)0x7fff001fed2d = t797;
    *(uint8_t*)0x7fff001fed2c = t798;
    *(uint8_t*)0x7fff001fed2b = t799;
    *(uint8_t*)0x7fff001fed2a = t800;
    *(uint8_t*)0x7fff001fed29 = t801;
    *(uint64_t*)0x7fff001fed28 = v9098;

    // 0x14093eee4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t802;
    *(uint8_t*)0x7fff001fedd6 = t803;
    *(uint8_t*)0x7fff001fedd5 = t804;
    *(uint8_t*)0x7fff001fedd4 = t805;
    *(uint8_t*)0x7fff001fedd3 = t806;
    *(uint8_t*)0x7fff001fedd2 = t807;
    *(uint8_t*)0x7fff001fedd1 = t808;
    *(uint64_t*)0x7fff001fedd0 = v9117;

    // 0x14093eeef: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t809;
    *(uint8_t*)0x7fff001fee06 = t810;
    *(uint8_t*)0x7fff001fee05 = t811;
    *(uint8_t*)0x7fff001fee04 = t812;
    *(uint8_t*)0x7fff001fee03 = t813;
    *(uint8_t*)0x7fff001fee02 = t814;
    *(uint8_t*)0x7fff001fee01 = t815;
    *(uint64_t*)0x7fff001fee00 = v9138;

    // 0x14093ef87: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9345;

    // 0x14093ef92: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t816;
    *(uint8_t*)0x7fff001fee0e = t817;
    *(uint8_t*)0x7fff001fee0d = t818;
    *(uint8_t*)0x7fff001fee0c = t819;
    *(uint8_t*)0x7fff001fee0b = t820;
    *(uint8_t*)0x7fff001fee0a = t821;
    *(uint8_t*)0x7fff001fee09 = t822;
    *(uint64_t*)0x7fff001fee08 = v9362;

    // 0x14093efd5: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t823;
    *(uint8_t*)0x7fff001fedde = t824;
    *(uint8_t*)0x7fff001feddd = t825;
    *(uint8_t*)0x7fff001feddc = t826;
    *(uint8_t*)0x7fff001feddb = t827;
    *(uint8_t*)0x7fff001fedda = t828;
    *(uint8_t*)0x7fff001fedd9 = t829;
    *(uint64_t*)0x7fff001fedd8 = v9436;

    // 0x14093efdc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t830;
    *(uint8_t*)0x7fff001fee2e = t831;
    *(uint8_t*)0x7fff001fee2d = t832;
    *(uint8_t*)0x7fff001fee2c = t833;
    *(uint8_t*)0x7fff001fee2b = t834;
    *(uint8_t*)0x7fff001fee2a = t835;
    *(uint8_t*)0x7fff001fee29 = t836;
    *(uint64_t*)0x7fff001fee28 = v9455;

    // 0x14093f00e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9492;

    // 0x14093f039: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9529;

    // 0x14093f0b4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t837;
    *(uint8_t*)0x7fff001fed8e = t838;
    *(uint8_t*)0x7fff001fed8d = t839;
    *(uint8_t*)0x7fff001fed8c = t840;
    *(uint8_t*)0x7fff001fed8b = t841;
    *(uint8_t*)0x7fff001fed8a = t842;
    *(uint8_t*)0x7fff001fed89 = t843;
    *(uint64_t*)0x7fff001fed88 = v9658;

    // 0x14093f0d7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9695;

    // 0x14093f0f6: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9730;

    // 0x14093f114: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9771;

    // 0x14093f146: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9816;

    // 0x14093f157: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9863;

    // 0x14093f183: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9944;

    // 0x14093f19a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9959;

    // 0x14093f1ac: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t844;
    *(uint8_t*)0x7fff001fee2e = t845;
    *(uint8_t*)0x7fff001fee2d = t846;
    *(uint8_t*)0x7fff001fee2c = t847;
    *(uint8_t*)0x7fff001fee2b = t848;
    *(uint8_t*)0x7fff001fee2a = t849;
    *(uint8_t*)0x7fff001fee29 = t850;
    *(uint64_t*)0x7fff001fee28 = v10004;

    // 0x14093f235: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x2;
    *(uint8_t*)0x7fff001fedde = 0xaa;
    *(uint8_t*)0x7fff001feddd = 0x7d;
    *(uint8_t*)0x7fff001feddc = 0x78;
    *(uint8_t*)0x7fff001feddb = 0x1e;
    *(uint8_t*)0x7fff001fedda = 0x59;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v10143;

    // 0x14093f35a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t851;
    *(uint8_t*)0x7fff001fee06 = t852;
    *(uint8_t*)0x7fff001fee05 = t853;
    *(uint8_t*)0x7fff001fee04 = t854;
    *(uint8_t*)0x7fff001fee03 = t855;
    *(uint8_t*)0x7fff001fee02 = t856;
    *(uint8_t*)0x7fff001fee01 = t857;
    *(uint64_t*)0x7fff001fee00 = v10465;

    // 0x14093f3e8: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10605;

    // 0x14093f4d1: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
    *(uint64_t*)0x7fff001fee40 = v10890;

    // 0x14093f4d9: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t865;
    *(uint8_t*)0x7fff001fee4e = t866;
    *(uint8_t*)0x7fff001fee4d = t867;
    *(uint8_t*)0x7fff001fee4c = t868;
    *(uint8_t*)0x7fff001fee4b = t869;
    *(uint8_t*)0x7fff001fee4a = t870;
    *(uint8_t*)0x7fff001fee49 = t871;
    *(uint64_t*)0x7fff001fee48 = v10903;

    // 0x14093f4de: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t872;
    *(uint8_t*)0x7fff001fee76 = t873;
    *(uint8_t*)0x7fff001fee75 = t874;
    *(uint8_t*)0x7fff001fee74 = t875;
    *(uint8_t*)0x7fff001fee73 = t876;
    *(uint8_t*)0x7fff001fee72 = t877;
    *(uint8_t*)0x7fff001fee71 = t878;
    *(uint64_t*)0x7fff001fee70 = v10121;

    // 0x14093f4e3: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t879;
    *(uint8_t*)0x7fff001fef2e = t880;
    *(uint8_t*)0x7fff001fef2d = t881;
    *(uint8_t*)0x7fff001fef2c = t882;
    *(uint8_t*)0x7fff001fef2b = t883;
    *(uint8_t*)0x7fff001fef2a = t884;
    *(uint8_t*)0x7fff001fef29 = t885;
    *(uint64_t*)0x7fff001fef28 = v10339;

    // 0x14093f4ef: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t886;
    *(uint8_t*)0x7fff001fef36 = t887;
    *(uint8_t*)0x7fff001fef35 = t888;
    *(uint8_t*)0x7fff001fef34 = t889;
    *(uint8_t*)0x7fff001fef33 = t890;
    *(uint8_t*)0x7fff001fef32 = t891;
    *(uint8_t*)0x7fff001fef31 = t892;
    *(uint64_t*)0x7fff001fef30 = v10938;

    // 0x14093f4f7: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10539;

    // 0x14093f503: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10962;

    // 0x14093f50b: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t893;
    *(uint8_t*)0x7fff001fefb6 = t894;
    *(uint8_t*)0x7fff001fefb5 = t895;
    *(uint8_t*)0x7fff001fefb4 = t896;
    *(uint8_t*)0x7fff001fefb3 = t897;
    *(uint8_t*)0x7fff001fefb2 = t898;
    *(uint8_t*)0x7fff001fefb1 = t899;
    *(uint64_t*)0x7fff001fefb0 = v10806;

    // 0x14093f513: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t900;
    *(uint8_t*)0x7fff001fefde = t901;
    *(uint8_t*)0x7fff001fefdd = t902;
    *(uint8_t*)0x7fff001fefdc = t903;
    *(uint8_t*)0x7fff001fefdb = t904;
    *(uint8_t*)0x7fff001fefda = t905;
    *(uint8_t*)0x7fff001fefd9 = t906;
    *(uint64_t*)0x7fff001fefd8 = v10864;

    // 0x1403dd85f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403dd864;

    // 0x1403dd86c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403dd870;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;
```
