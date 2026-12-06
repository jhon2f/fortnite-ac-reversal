# Devirtualized pseudocode — chain bdll_1803e4c6e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4c6e` |
| seed | `0x4c449533e1228ddd` |
| insns_emulated | `1248` |
| expected_insns | `1156` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1100 |
| raw mem_writes | 1427 |
| stmts after lifting | 2527 |
| constant-only writes before fold | 1218 |
| constant-only writes after fold  | 1218 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2814)
    t3 = (v2822 >> 0x1d)
    t4 = concat(0x0, ((v2853 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2861)
    t6 = (v2870 << 0x1d)
    t7 = (v2815 | v2872)
    t8 = (v2886 >> 0x3a)
    t9 = concat(extract<63:8>(v2862), ((v2900 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2853 == 1) ? 0x1 : 0x0) & ((v2900 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2853 == 1) ? 0x1 : 0x0) & ((v2900 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2888)))
   t12 = zext<?>(v2920)
   t13 = (v2921 << 0x3a)
   t14 = (v2879 & v2930)
   t15 = (v2932 | v2923)
   t16 = (v3058 - v2939)
   t17 = zext<?>(v3260)
   t18 = zext<?>(v3263)
   t19 = zext<?>(v3271)
   t20 = zext<?>(v3274)
   t21 = zext<?>(v3292)
   t22 = zext<?>(v3303)
   t23 = zext<?>(v3353)
   t24 = zext<?>(v3356)
   t25 = zext<?>(v3365)
   t26 = zext<?>(v3368)
   t27 = zext<?>(v3379)
   t28 = zext<?>(v3411)
   t29 = zext<?>(v3414)
   t30 = zext<?>(v3422)
   t31 = zext<?>(v3430)
   t32 = zext<?>(v3438)
   t33 = (v3446 >> 0x1d)
   t34 = zext<?>(v3455)
   t35 = zext<?>(v3471)
   t36 = zext<?>(v3479)
   t37 = zext<?>(v3488)
   t38 = concat(0x0, (((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, (((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3530)
   t41 = zext<?>(v3539)
   t42 = zext<?>(v3550)
   t43 = zext<?>(v3568)
   t44 = zext<?>(v3577)
   t45 = zext<?>(v3585)
   t46 = zext<?>(v3588)
   t47 = concat(0x0, (((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3615)
   t49 = zext<?>(v3624)
   t50 = (v3625 << 0x1d)
   t51 = (v3439 | v3635)
   t52 = zext<?>(v3660)
   t53 = zext<?>(v3668)
   t54 = (v3676 >> 0x3a)
   t55 = zext<?>(v3698)
   t56 = zext<?>(v3701)
   t57 = zext<?>(v3709)
   t58 = concat(extract<63:8>(v3472), (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, (((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3678)))
   t61 = concat(extract<63:8>(v3472), (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0) | (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0)))
   t63 = concat(0x0, ((((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3678)) - ((((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0) | (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0))))
   t64 = zext<?>(v3767)
   t65 = concat(extract<63:8>(v3768), (extract<7:0>((v3759 + v3759)) & 0x36))
   t66 = zext<?>(v3777)
   t67 = zext<?>(v3786)
   t68 = concat(0x0, ((v3800 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0)))
   t70 = concat(0x0, (((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0) | ((((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0))))
   t72 = concat(0x0, (((((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0) | ((((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v3759 + v3759)) & 0x36)))
   t73 = concat(0x0, (((((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3678)) - ((((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0) | (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0))) + zext<?>(v3837)))
   t74 = concat(0x0, ((((((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3678)) - ((((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0) | (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0))) + zext<?>(v3837)) - (((((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0) | ((((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v3759 + v3759)) & 0x36))))
   t75 = concat(0x0, (((((((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3678)) - ((((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0) | (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0))) + zext<?>(v3837)) - (((((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0) | ((((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v3759 + v3759)) & 0x36))) + 0x3b))
   t76 = zext<?>(v3868)
   t77 = (v3869 << 0x3a)
   t78 = (v3642 & v3878)
   t79 = (v3880 | v3871)
   t80 = (v3909 * v3152)
   t81 = zext<?>(v3915)
   t82 = zext<?>(v3918)
   t83 = zext<?>(v3928)
   t84 = zext<?>(v3931)
   t85 = zext<?>(v3947)
   t86 = zext<?>(v3958)
   t87 = zext<?>(v3966)
   t88 = (v3969 >> 0x1c)
   t89 = (v3978 >> 0x1c)
   t90 = zext<?>(v3987)
   t91 = (v3894 & v3995)
   t92 = zext<?>(v4015)
   t93 = zext<?>(v4018)
   t94 = zext<?>(v4026)
   t95 = zext<?>(v4034)
   t96 = zext<?>(v4043)
   t97 = zext<?>(v4046)
   t98 = zext<?>(v4055)
   t99 = zext<?>(v4060)
  t100 = zext<?>(v4068)
  t101 = zext<?>(v4076)
  t102 = (v4084 >> 0x1d)
  t103 = zext<?>(v4093)
  t104 = zext<?>(v4096)
  t105 = zext<?>(v4104)
  t106 = concat(0x0, (((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4130)
  t108 = zext<?>(v4141)
  t109 = zext<?>(v4149)
  t110 = concat(0x0, (((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v4175)
  t112 = zext<?>(v4186)
  t113 = zext<?>(v4211)
  t114 = zext<?>(v4220)
  t115 = zext<?>(v4228)
  t116 = zext<?>(v4231)
  t117 = concat(0x0, (((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v4258)
  t119 = zext<?>(v4267)
  t120 = (v4268 << 0x1d)
  t121 = (v4077 | v4278)
  t122 = (v4292 >> 0x3a)
  t123 = concat(extract<63:8>(v4294), (extract<7:0>(v4294) + v3693))
  t124 = (v4309 >> 0x39)
  t125 = (v3911 >> 0x39)
  t126 = zext<?>(v4325)
  t127 = concat(extract<63:8>(v4294), ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325)))
  t128 = zext<?>(v4341)
  t129 = zext<?>(v4349)
  t130 = zext<?>(v4367)
  t131 = concat(extract<63:8>(v4318), (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v4368), ((v4377 == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, ((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)))
  t134 = concat(0x0, (((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)))
  t135 = concat(0x0, ((((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325))))
  t136 = concat(extract<63:8>(v4368), (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v4415)
  t138 = zext<?>(v4424)
  t139 = concat(extract<63:8>(v4142), ((v4438 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)))
  t141 = concat(0x0, (((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) | (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, (((((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325))) - (((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) | (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0))))
  t143 = zext<?>(v4464)
  t144 = concat(extract<63:8>(v4465), (extract<7:0>((v4456 * 0x2)) & 0xe))
  t145 = concat(extract<63:8>(v4142), (((~(v4476) & ~(v4480)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v4484)
  t147 = zext<?>(v4493)
  t148 = concat(extract<63:8>(v4494), ((v4507 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, ((((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0) & ((v4507 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, (((((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0) & ((v4507 == 1) ? 0x1 : 0x0)) | (((~(v4476) & ~(v4480)) == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0) & ((v4507 == 1) ? 0x1 : 0x0)) | (((~(v4476) & ~(v4480)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v4456 * 0x2)) & 0xe)))
  t152 = concat(0x0, ((((((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325))) - (((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) | (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0))) + zext<?>(v4534)))
  t153 = concat(0x0, (((((((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325))) - (((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) | (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0))) + zext<?>(v4534)) - ((((((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0) & ((v4507 == 1) ? 0x1 : 0x0)) | (((~(v4476) & ~(v4480)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v4456 * 0x2)) & 0xe))))
  t154 = concat(0x0, ((((((((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325))) - (((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) | (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0))) + zext<?>(v4534)) - ((((((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0) & ((v4507 == 1) ? 0x1 : 0x0)) | (((~(v4476) & ~(v4480)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v4456 * 0x2)) & 0xe))) + 0x27))
  t155 = zext<?>(v4565)
  t156 = (v4566 << 0x3a)
  t157 = (v4575 & v4577)
  t158 = (v4579 | v4568)
  t159 = (v4593 & v4586)
  t160 = (v4595 * v3997)
  t161 = (v4586 >> 0x26)
  t162 = zext<?>(v4617)
  t163 = (v4622 >> 0x26)
  t164 = zext<?>(v4631)
  t165 = zext<?>(v4636)
  t166 = (v4637 << 0x26)
  t167 = (v4645 + v4606)
  t168 = zext<?>(v4842)
  t169 = (v4652 >> 0x38)
  t170 = -(v5007)
  t171 = (v5040 + v5007)
  t172 = (v5250 + v5578)
  t173 = (v5715 ^ v5711)
  t174 = (v5717 * v5711)
  t175 = (v5728 >> 0x3c)
  t176 = (v5737 >> 0x20)
  t177 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t178 = (v5746 ^ v5724)
  t179 = (v5773 * v5711)
  t180 = (v5786 ^ v5784)
  t181 = (v5790 * v5784)
  t182 = (v5801 >> 0x3c)
  t183 = (v5810 >> 0x20)
  t184 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
  t185 = (v5819 ^ v5797)
  t186 = (v5826 * v5784)
  t187 = (v5833 ^ v5780)
  t188 = (v5844 ^ v5837)
  t189 = (v5713 ^ v5853)
  t190 = (v5855 * v5853)
  t191 = (v5866 >> 0x3c)
  t192 = (v5875 >> 0x20)
  t193 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
  t194 = (v5884 ^ v5862)
  t195 = (v5891 * v5853)
  t196 = (v5898 ^ v5780)
  t197 = (v5911 ^ v5909)
  t198 = (v5915 * v5909)
  t199 = (v5926 >> 0x3c)
  t200 = (v5935 >> 0x20)
  t201 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
  t202 = (v5951 ^ v5902)
  t203 = (v5953 | v5846)
  t204 = (v5944 ^ v5922)
  t205 = (v5967 * v5909)
  t206 = (v5974 ^ v5780)
  t207 = (v5985 ^ v5978)
  t208 = (v5987 | v5960)
  t209 = concat(0x0, ((v6044 == 1) ? 0x1 : 0x0))
  t210 = (v6052 ^ v6050)
  t211 = (v6054 * v6050)
  t212 = (v6065 >> 0x3c)
  t213 = (v6074 >> 0x20)
  t214 = (v6076 >> (zext<64>(extract<7:0>(v6067)) & 0x3f))
  t215 = (v6083 ^ v6061)
  t216 = (v6108 * v6050)
  t217 = (v6115 ^ v5780)
  t218 = (v6155 + v6147)
  t219 = (v6165 * v3139)
  t220 = (v6173 ^ v6171)
  t221 = (v6175 * v6171)
  t222 = (v6186 >> 0x3c)
  t223 = (v6195 >> 0x20)
  t224 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
  t225 = (v6204 ^ v6182)
  t226 = (v6223 * v6171)
  t227 = (v6236 ^ v6234)
  t228 = (v6238 * v6234)
  t229 = (v6249 >> 0x3c)
  t230 = (v6258 >> 0x20)
  t231 = (v6260 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
  t232 = (v6267 ^ v6245)
  t233 = (v6274 * v6234)
  t234 = (v6281 ^ v6230)
  t235 = (v6294 ^ v6292)
  t236 = (v6296 * v6292)
  t237 = (v6307 >> 0x3c)
  t238 = (v6316 >> 0x20)
  t239 = (v6318 >> (zext<64>(extract<7:0>(v6309)) & 0x3f))
  t240 = (v6332 ^ v6285)
  t241 = (v6325 ^ v6303)
  t242 = (v6341 * v6292)
  t243 = (v6348 ^ v6230)
  t244 = (v6359 ^ v6352)
  t245 = (v6361 | v6334)
  t246 = (v6377 ^ v6375)
  t247 = (v6379 * v6375)
  t248 = (v6390 >> 0x3c)
  t249 = (v6399 >> 0x20)
  t250 = (v6401 >> (zext<64>(extract<7:0>(v6392)) & 0x3f))
  t251 = (v6408 ^ v6386)
  t252 = (v6415 * v6375)
  t253 = (v6422 ^ v6230)
  t254 = (v6433 ^ v6426)
  t255 = (v6435 | v6368)
  t256 = concat(0x0, ((v6492 == 1) ? 0x1 : 0x0))
  t257 = (v6167 ^ v6498)
  t258 = (v6500 * v6498)
  t259 = (v6511 >> 0x3c)
  t260 = (v6520 >> 0x20)
  t261 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t262 = (v6529 ^ v6507)
  t263 = (v6554 * v6498)
  t264 = (v6561 ^ v6230)
  t265 = (v6643 + v6593)
  t266 = (v7392 - v7374)
  t267 = (v7394 - v7365)
  t268 = (v7410 + v7402)
  t269 = (v7479 + v7384)
  t270 = (v7502 - v7504)
  t271 = (v7539 ^ v7547)
  t272 = (v7578 * v7580)
  t273 = (v7580 - v7520)
  t274 = (v7600 * v7602)
  t275 = (v7627 - v7629)
  t276 = (v7639 + v7641)
  t277 = (v7674 - v7670)
  t278 = (v7704 - v7670)
  t279 = (v7672 - v7801)
  t280 = (v7838 + v7801)
  t281 = (v7861 - v7520)
  t282 = (v7582 - v7520)
  t283 = (v7917 * v7900)
  t284 = (v7888 - v7520)
  t285 = (v8025 + v8033)
  t286 = (v8177 * v8171)
  t287 = (v8197 - v8310)
  t288 = (v8318 + v8251)
  t289 = (v8370 * v3180)
  t290 = (v8372 + v8376)
  t291 = (v8376 + v3087)
  t292 = (v7937 - v8527)
  t293 = (v8535 + v8543)
  t294 = (v8695 + v8693)
  t295 = (v8705 - v8697)
  t296 = (v8721 + v8715)
  t297 = (v8778 + v6565)
  t298 = (v9033 * v9031)
  t299 = (v9039 >> 0x20)
  t300 = (v9048 >> 0x3c)
  t301 = (v9041 >> (zext<64>(extract<7:0>(v9050)) & 0x3f))
  t302 = (v9057 ^ v9035)
  t303 = (v9064 * v9031)
  t304 = (v9071 ^ v9029)
  t305 = (v9082 * v9075)
  t306 = (v9088 ^ v9084)
  t307 = (v9075 * v9105)
  t308 = (v9111 ^ v9107)
  t309 = extract<63:0>(bvudiv(0x0, zext<?>(v8919)))
  t310 = extract<63:0>(bvurem(0x0, zext<?>(v8919)))
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2048)
  t333 = extract<55:48>(v2048)
  t334 = extract<47:40>(v2048)
  t335 = extract<39:32>(v2048)
  t336 = extract<31:24>(v2048)
  t337 = extract<23:16>(v2048)
  t338 = extract<15:8>(v2048)
  t339 = extract<63:56>(v2049)
  t340 = extract<55:48>(v2049)
  t341 = extract<47:40>(v2049)
  t342 = extract<39:32>(v2049)
  t343 = extract<31:24>(v2049)
  t344 = extract<23:16>(v2049)
  t345 = extract<15:8>(v2049)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2054)
  t354 = extract<55:48>(v2054)
  t355 = extract<47:40>(v2054)
  t356 = extract<39:32>(v2054)
  t357 = extract<31:24>(v2054)
  t358 = extract<23:16>(v2054)
  t359 = extract<15:8>(v2054)
  t360 = extract<63:56>(v2051)
  t361 = extract<55:48>(v2051)
  t362 = extract<47:40>(v2051)
  t363 = extract<39:32>(v2051)
  t364 = extract<31:24>(v2051)
  t365 = extract<23:16>(v2051)
  t366 = extract<15:8>(v2051)
  t367 = extract<63:56>(v2247)
  t368 = extract<55:48>(v2247)
  t369 = extract<47:40>(v2247)
  t370 = extract<39:32>(v2247)
  t371 = extract<31:24>(v2247)
  t372 = extract<23:16>(v2247)
  t373 = extract<15:8>(v2247)
  t374 = extract<63:56>(v2058)
  t375 = extract<55:48>(v2058)
  t376 = extract<47:40>(v2058)
  t377 = extract<39:32>(v2058)
  t378 = extract<31:24>(v2058)
  t379 = extract<23:16>(v2058)
  t380 = extract<15:8>(v2058)
  t381 = extract<63:56>(v2053)
  t382 = extract<55:48>(v2053)
  t383 = extract<47:40>(v2053)
  t384 = extract<39:32>(v2053)
  t385 = extract<31:24>(v2053)
  t386 = extract<23:16>(v2053)
  t387 = extract<15:8>(v2053)
  t388 = extract<63:56>(v2057)
  t389 = extract<55:48>(v2057)
  t390 = extract<47:40>(v2057)
  t391 = extract<39:32>(v2057)
  t392 = extract<31:24>(v2057)
  t393 = extract<23:16>(v2057)
  t394 = extract<15:8>(v2057)
  t395 = extract<31:0>((0x18 + v2805))
  t396 = (v2809 & 0x1fffffff)
  t397 = extract<63:56>(v2805)
  t398 = extract<55:48>(v2805)
  t399 = extract<47:40>(v2805)
  t400 = extract<39:32>(v2805)
  t401 = extract<31:24>(v2805)
  t402 = extract<23:16>(v2805)
  t403 = extract<15:8>(v2805)
  t404 = (v2814 - 0x18)
  t405 = (extract<31:0>(v2837) + extract<31:0>(v2859))
  t406 = (v2861 & 0x1fffffff)
  t407 = ((((v2853 == 1) ? 0x1 : 0x0) & ((v2900 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2888))
  t408 = zext<?>(v2919)
  t409 = extract<63:56>(v3087)
  t410 = extract<55:48>(v3087)
  t411 = extract<47:40>(v3087)
  t412 = extract<39:32>(v3087)
  t413 = extract<31:24>(v3087)
  t414 = extract<23:16>(v3087)
  t415 = extract<15:8>(v3087)
  t416 = extract<63:56>(v3100)
  t417 = extract<55:48>(v3100)
  t418 = extract<47:40>(v3100)
  t419 = extract<39:32>(v3100)
  t420 = extract<31:24>(v3100)
  t421 = extract<23:16>(v3100)
  t422 = extract<15:8>(v3100)
  t423 = extract<63:56>(v3126)
  t424 = extract<55:48>(v3126)
  t425 = extract<47:40>(v3126)
  t426 = extract<39:32>(v3126)
  t427 = extract<31:24>(v3126)
  t428 = extract<23:16>(v3126)
  t429 = extract<15:8>(v3126)
  t430 = extract<63:56>(v3139)
  t431 = extract<55:48>(v3139)
  t432 = extract<47:40>(v3139)
  t433 = extract<39:32>(v3139)
  t434 = extract<31:24>(v3139)
  t435 = extract<23:16>(v3139)
  t436 = extract<15:8>(v3139)
  t437 = extract<63:56>(v3152)
  t438 = extract<55:48>(v3152)
  t439 = extract<47:40>(v3152)
  t440 = extract<39:32>(v3152)
  t441 = extract<31:24>(v3152)
  t442 = extract<23:16>(v3152)
  t443 = extract<15:8>(v3152)
  t444 = extract<63:56>(v3180)
  t445 = extract<55:48>(v3180)
  t446 = extract<47:40>(v3180)
  t447 = extract<39:32>(v3180)
  t448 = extract<31:24>(v3180)
  t449 = extract<23:16>(v3180)
  t450 = extract<15:8>(v3180)
  t451 = extract<63:56>(v3193)
  t452 = extract<55:48>(v3193)
  t453 = extract<47:40>(v3193)
  t454 = extract<39:32>(v3193)
  t455 = extract<31:24>(v3193)
  t456 = extract<23:16>(v3193)
  t457 = extract<15:8>(v3193)
  t458 = extract<63:56>(v3206)
  t459 = extract<55:48>(v3206)
  t460 = extract<47:40>(v3206)
  t461 = extract<39:32>(v3206)
  t462 = extract<31:24>(v3206)
  t463 = extract<23:16>(v3206)
  t464 = extract<15:8>(v3206)
  t465 = extract<63:56>(v3232)
  t466 = extract<55:48>(v3232)
  t467 = extract<47:40>(v3232)
  t468 = extract<39:32>(v3232)
  t469 = extract<31:24>(v3232)
  t470 = extract<23:16>(v3232)
  t471 = extract<15:8>(v3232)
  t472 = extract<31:0>(v3165)
  t473 = (v3260 | 0x1ffffffe)
  t474 = (v3271 - v3263)
  t475 = (v3274 + 0x1ffffffe)
  t476 = (v3292 & 0xe799261)
  t477 = extract<31:0>((v3304 * 0x2))
  t478 = -(v3263)
  t479 = extract<31:0>((v3357 + v3165))
  t480 = (v3365 + 0x1e79925f)
  t481 = (v3368 - v3353)
  t482 = (v3411 & 0x1fffffff)
  t483 = (v3292 & 0x1fffffff)
  t484 = (v3368 & 0x1fffffff)
  t485 = (v3379 & 0x1fffffff)
  t486 = extract<31:0>(v3448)
  t487 = extract<63:56>(v3448)
  t488 = extract<55:48>(v3448)
  t489 = extract<47:40>(v3448)
  t490 = extract<39:32>(v3448)
  t491 = extract<31:24>(v3448)
  t492 = extract<23:16>(v3448)
  t493 = extract<15:8>(v3448)
  t494 = (v3455 & 0x1fffffff)
  t495 = (0x1ffffffe + extract<31:0>(v3165))
  t496 = (v3479 & 0x1fffffff)
  t497 = (v3414 - v3488)
  t498 = (v3422 - v3488)
  t499 = (extract<31:0>(v3458) + extract<31:0>(v3511))
  t500 = (v3530 - extract<31:0>(v3528))
  t501 = (v3539 & 0x1fffffff)
  t502 = (v3430 - v3422)
  t503 = ((v3539 + 0x8b54ca3) + zext<?>(v3560))
  t504 = (v3422 >> 0x1c)
  t505 = extract<31:0>((v3578 + (v3540 * 0x2)))
  t506 = (v3585 & 0x116a9947)
  t507 = (v3438 - v3430)
  t508 = (v3568 - v3588)
  t509 = (v3615 - extract<31:0>(v3611))
  t510 = extract<63:56>(v3642)
  t511 = extract<55:48>(v3642)
  t512 = extract<47:40>(v3642)
  t513 = extract<39:32>(v3642)
  t514 = extract<31:24>(v3642)
  t515 = extract<23:16>(v3642)
  t516 = extract<15:8>(v3642)
  t517 = (v3568 & 0x1fffffff)
  t518 = (v3624 & 0x1fffffff)
  t519 = extract<63:56>(v3678)
  t520 = extract<55:48>(v3678)
  t521 = extract<47:40>(v3678)
  t522 = extract<39:32>(v3678)
  t523 = extract<31:24>(v3678)
  t524 = extract<23:16>(v3678)
  t525 = extract<15:8>(v3678)
  t526 = extract<31:0>((v3511 + v3696))
  t527 = (v3698 - 0x1)
  t528 = (v3701 & 0x1fffffff)
  t529 = (v3471 - v3709)
  t530 = (v3550 - v3709)
  t531 = extract<31:0>((v3759 + v3759))
  t532 = (v3588 + extract<31:0>(v3611))
  t533 = -(v3777)
  t534 = (v3786 & 0x1fffffff)
  t535 = (v3668 - v3660)
  t536 = (v3660 - v3550)
  t537 = (((((((((~(v3505) & ~(v3509)) == 1) ? 0x1 : 0x0) | (((~(v3719) & ~(v3723)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3678)) - ((((~(v3522) & ~(v3526)) == 1) ? 0x1 : 0x0) | (((~(v3744) & ~(v3748)) == 1) ? 0x1 : 0x0))) + zext<?>(v3837)) - (((((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0) | ((((~(v3605) & ~(v3609)) == 1) ? 0x1 : 0x0) & ((v3800 == 1) ? 0x1 : 0x0))) | (extract<7:0>((v3759 + v3759)) & 0x36))) + 0x3b)
  t538 = zext<?>(v3867)
  t539 = extract<63:56>(v3887)
  t540 = extract<55:48>(v3887)
  t541 = extract<47:40>(v3887)
  t542 = extract<39:32>(v3887)
  t543 = extract<31:24>(v3887)
  t544 = extract<23:16>(v3887)
  t545 = extract<15:8>(v3887)
  t546 = extract<31:0>(v3911)
  t547 = (v3915 & extract<31:0>(v3165))
  t548 = extract<31:0>((v3919 * 0x2))
  t549 = extract<31:0>((v3911 + v3165))
  t550 = extract<63:56>(v3165)
  t551 = extract<55:48>(v3165)
  t552 = extract<47:40>(v3165)
  t553 = extract<39:32>(v3165)
  t554 = extract<31:24>(v3165)
  t555 = extract<23:16>(v3165)
  t556 = extract<15:8>(v3165)
  t557 = (v3931 - v3928)
  t558 = (v3947 & 0xe34c603)
  t559 = extract<31:0>((v3959 * 0x2))
  t560 = (extract<31:0>(v3971) & extract<31:0>(v3980))
  t561 = extract<63:56>(v3997)
  t562 = extract<55:48>(v3997)
  t563 = extract<47:40>(v3997)
  t564 = extract<39:32>(v3997)
  t565 = extract<31:24>(v3997)
  t566 = extract<23:16>(v3997)
  t567 = extract<15:8>(v3997)
  t568 = (v4015 & 0x1fffffff)
  t569 = (v3931 & 0x1fffffff)
  t570 = -(v3966)
  t571 = extract<31:0>((v3948 + v4035))
  t572 = (v4043 + 0x1e34c603)
  t573 = extract<31:0>((0x1e34c603 + v3948))
  t574 = (v3947 & 0x1fffffff)
  t575 = (v4055 & 0x1fffffff)
  t576 = (v4046 & 0x1fffffff)
  t577 = extract<31:0>(v4086)
  t578 = (v4093 & 0x1fffffff)
  t579 = (extract<31:0>(v4086) + extract<31:0>(v3696))
  t580 = (v4018 - v4026)
  t581 = (v4104 + extract<31:0>(v4128))
  t582 = (v4130 & 0x1fffffff)
  t583 = (v4130 - v3987)
  t584 = (v4060 - v4026)
  t585 = (v4149 - extract<31:0>(v4173))
  t586 = (v4175 & 0x1fffffff)
  t587 = extract<31:24>(v4186)
  t588 = extract<23:16>(v4186)
  t589 = extract<15:8>(v4186)
  t590 = (v4068 - v4060)
  t591 = ((v4175 + 0x7dfb839) + zext<?>(v4203))
  t592 = (v4060 >> 0x1c)
  t593 = extract<31:0>((v4221 + (v4176 * 0x2)))
  t594 = (v4228 & 0xfbf7073)
  t595 = (v4076 - v4068)
  t596 = (v4211 - v4231)
  t597 = (v4258 - extract<31:0>(v4254))
  t598 = (extract<31:0>(v4311) & extract<31:0>(v4318))
  t599 = (v4211 & 0x1fffffff)
  t600 = (v4267 & 0x1fffffff)
  t601 = (v4096 - v4141)
  t602 = extract<31:0>((v4128 + v4365))
  t603 = (v4367 & 0x1fffffff)
  t604 = (v4186 - v4141)
  t605 = (v3987 + extract<31:0>(v4173))
  t606 = -(v4415)
  t607 = (v4424 & 0x1fffffff)
  t608 = extract<31:0>((v4456 * 0x2))
  t609 = (v4349 - v4341)
  t610 = (v4231 + extract<31:0>(v4254))
  t611 = -(v4484)
  t612 = (v4493 & 0x1fffffff)
  t613 = (v4341 - v4186)
  t614 = ((((((((((~(v4122) & ~(v4126)) == 1) ? 0x1 : 0x0) & ((v4377 == 1) ? 0x1 : 0x0)) | (((~(v4359) & ~(v4363)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4294) + v3693) - extract<7:0>(v4325))) - (((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4438 == 1) ? 0x1 : 0x0)) | (((~(v4407) & ~(v4411)) == 1) ? 0x1 : 0x0))) + zext<?>(v4534)) - ((((((~(v4248) & ~(v4252)) == 1) ? 0x1 : 0x0) & ((v4507 == 1) ? 0x1 : 0x0)) | (((~(v4476) & ~(v4480)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v4456 * 0x2)) & 0xe))) + 0x27)
  t615 = zext<?>(v4564)
  t616 = (extract<31:0>(v4615) * extract<31:0>(v4608))
  t617 = (extract<31:0>(v4285) * extract<31:0>(v4624))
  t618 = (v4631 + v4617)
  t619 = extract<31:0>(v4652)
  t620 = extract<63:56>(v4843)
  t621 = extract<55:48>(v4843)
  t622 = extract<47:40>(v4843)
  t623 = extract<39:32>(v4843)
  t624 = extract<31:24>(v4652)
  t625 = extract<23:16>(v4652)
  t626 = extract<15:8>(v4652)
  t627 = extract<63:56>(v5044)
  t628 = extract<55:48>(v5044)
  t629 = extract<47:40>(v5044)
  t630 = extract<39:32>(v5044)
  t631 = extract<31:24>(v5044)
  t632 = extract<23:16>(v5044)
  t633 = extract<15:8>(v5044)
  t634 = extract<63:56>(v5597)
  t635 = extract<55:48>(v5597)
  t636 = extract<47:40>(v5597)
  t637 = extract<39:32>(v5597)
  t638 = extract<31:24>(v5597)
  t639 = extract<23:16>(v5597)
  t640 = extract<15:8>(v5597)
  t641 = extract<63:56>(v6119)
  t642 = extract<55:48>(v6119)
  t643 = extract<47:40>(v6119)
  t644 = extract<39:32>(v6119)
  t645 = extract<31:24>(v6119)
  t646 = extract<23:16>(v6119)
  t647 = extract<15:8>(v6119)
  t648 = extract<63:56>(v6565)
  t649 = extract<55:48>(v6565)
  t650 = extract<47:40>(v6565)
  t651 = extract<39:32>(v6565)
  t652 = extract<31:24>(v6565)
  t653 = extract<23:16>(v6565)
  t654 = extract<15:8>(v6565)
  t655 = extract<63:56>(v6949)
  t656 = extract<55:48>(v6949)
  t657 = extract<47:40>(v6949)
  t658 = extract<39:32>(v6949)
  t659 = extract<63:56>(v6964)
  t660 = extract<55:48>(v6964)
  t661 = extract<47:40>(v6964)
  t662 = extract<39:32>(v6964)
  t663 = extract<63:56>(v7483)
  t664 = extract<55:48>(v7483)
  t665 = extract<47:40>(v7483)
  t666 = extract<39:32>(v7483)
  t667 = extract<31:24>(v7483)
  t668 = extract<23:16>(v7483)
  t669 = extract<15:8>(v7483)
  t670 = extract<63:56>(v7758)
  t671 = extract<55:48>(v7758)
  t672 = extract<47:40>(v7758)
  t673 = extract<39:32>(v7758)
  t674 = extract<31:24>(v7758)
  t675 = extract<23:16>(v7758)
  t676 = extract<15:8>(v7758)
  t677 = extract<63:56>(v7842)
  t678 = extract<55:48>(v7842)
  t679 = extract<47:40>(v7842)
  t680 = extract<39:32>(v7842)
  t681 = extract<31:24>(v7842)
  t682 = extract<23:16>(v7842)
  t683 = extract<15:8>(v7842)
  t684 = extract<63:56>(v8049)
  t685 = extract<55:48>(v8049)
  t686 = extract<47:40>(v8049)
  t687 = extract<39:32>(v8049)
  t688 = extract<31:24>(v8049)
  t689 = extract<23:16>(v8049)
  t690 = extract<15:8>(v8049)
  t691 = extract<63:56>(v8338)
  t692 = extract<55:48>(v8338)
  t693 = extract<47:40>(v8338)
  t694 = extract<39:32>(v8338)
  t695 = extract<31:24>(v8338)
  t696 = extract<23:16>(v8338)
  t697 = extract<15:8>(v8338)
  t698 = extract<63:56>(v8357)
  t699 = extract<55:48>(v8357)
  t700 = extract<47:40>(v8357)
  t701 = extract<39:32>(v8357)
  t702 = extract<31:24>(v8357)
  t703 = extract<23:16>(v8357)
  t704 = extract<15:8>(v8357)
  t705 = extract<63:56>(v8557)
  t706 = extract<55:48>(v8557)
  t707 = extract<47:40>(v8557)
  t708 = extract<39:32>(v8557)
  t709 = extract<31:24>(v8557)
  t710 = extract<23:16>(v8557)
  t711 = extract<15:8>(v8557)
  t712 = extract<63:56>(v8592)
  t713 = extract<55:48>(v8592)
  t714 = extract<47:40>(v8592)
  t715 = extract<39:32>(v8592)
  t716 = extract<31:24>(v8592)
  t717 = extract<23:16>(v8592)
  t718 = extract<15:8>(v8592)
  t719 = extract<63:56>(v8680)
  t720 = extract<55:48>(v8680)
  t721 = extract<47:40>(v8680)
  t722 = extract<39:32>(v8680)
  t723 = extract<31:24>(v8680)
  t724 = extract<23:16>(v8680)
  t725 = extract<15:8>(v8680)
  t726 = extract<63:56>(v8731)
  t727 = extract<55:48>(v8731)
  t728 = extract<47:40>(v8731)
  t729 = extract<39:32>(v8731)
  t730 = extract<31:24>(v8731)
  t731 = extract<23:16>(v8731)
  t732 = extract<15:8>(v8731)
  t733 = extract<63:56>(v8786)
  t734 = extract<55:48>(v8786)
  t735 = extract<47:40>(v8786)
  t736 = extract<39:32>(v8786)
  t737 = extract<31:24>(v8786)
  t738 = extract<23:16>(v8786)
  t739 = extract<15:8>(v8786)
  t740 = extract<63:56>(v8955)
  t741 = extract<55:48>(v8955)
  t742 = extract<47:40>(v8955)
  t743 = extract<39:32>(v8955)
  t744 = extract<31:24>(v8955)
  t745 = extract<23:16>(v8955)
  t746 = extract<15:8>(v8955)
  t747 = extract<63:56>(v8913)
  t748 = extract<55:48>(v8913)
  t749 = extract<47:40>(v8913)
  t750 = extract<39:32>(v8913)
  t751 = extract<31:24>(v8913)
  t752 = extract<23:16>(v8913)
  t753 = extract<15:8>(v8913)
  t754 = extract<63:56>(v8947)
  t755 = extract<55:48>(v8947)
  t756 = extract<47:40>(v8947)
  t757 = extract<39:32>(v8947)
  t758 = extract<31:24>(v8947)
  t759 = extract<23:16>(v8947)
  t760 = extract<15:8>(v8947)
  t761 = (v8941 & v9090)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181617442: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812f1ee0: mov rbp, rsp
    rbp = v2770;

    // 0x1812f1eea: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812f1ef5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1812f1efd: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1812f1f05: lea eax, [rdx + 0x18]
    rax = t1;

    // 0x1812f1f0e: and eax, r14d
    rax = t2;

    // 0x1812f1f11: mov rcx, rdx
    rcx = v2805;

    // 0x1812f1f14: mov rdi, rdx
    rdi = v2805;

    // 0x1812f1f1e: shr rcx, 0x1d
    rcx = t3;

    // 0x1812f1f27: setb dl
    rdx = t4;

    // 0x1812f1f2a: add ecx, edx
    rcx = t5;

    // 0x1812f1f2c: mov rsi, rcx
    rsi = v2862;

    // 0x1812f1f2f: shl rsi, 0x1d
    rsi = t6;

    // 0x1812f1f33: or rax, rsi
    rax = t7;

    // 0x1812f1f36: mov rsi, rdi
    rsi = v2824;

    // 0x1812f1f39: shr rsi, 0x3a
    rsi = t8;

    // 0x1812f1f43: sete cl
    rcx = t9;

    // 0x1812f1f46: and dl, cl
    rdx = t10;

    // 0x1812f1f48: add dl, sil
    rdx = t11;

    // 0x1812f1f4b: movzx ecx, dl
    rcx = t12;

    // 0x1812f1f4e: shl rcx, 0x3a
    rcx = t13;

    // 0x1812f1f5c: and rax, rdx
    rax = t14;

    // 0x1812f1f5f: or rax, rcx
    rax = t15;

    // 0x1812f1f74: mov rsi, rdx
    rsi = v2963;

    // 0x1812f1fae: or rdx, rsi
    rdx = v3036;

    // 0x1812f1fb8: mov rcx, rsi
    rcx = v3056;

    // 0x1812f1fbb: mov rdi, rsi
    rdi = v3056;

    // 0x1812f1fbe: sub rcx, rax
    rcx = t16;

    // 0x1812f1fc1: imul rcx, rdx
    rcx = v3062;

    // 0x1812f1fc5: mov r15, rdx
    r15 = v3049;

    // 0x1812f1fcc: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1812f1fd8: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1812f1fe4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1812f1ff0: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1812f1ffc: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1812f2008: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812f2017: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x1812f201f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1812f202b: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1812f203a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1812f2049: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1812f2058: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1812f2064: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1812f2083: mov eax, r13d
    rax = t17;

    // 0x1812f2086: or eax, ecx
    rax = t18;

    // 0x1812f2088: mov edx, r13d
    rdx = t19;

    // 0x1812f208b: sub edx, eax
    rdx = t20;

    // 0x1812f2093: add edx, ecx
    rdx = t21;

    // 0x1812f2095: mov r8d, edx
    r8 = t21;

    // 0x1812f2098: and edx, 0xe799261
    rdx = t22;

    // 0x1812f20b3: lea edx, [rsi + rdx*2]
    rdx = t23;

    // 0x1812f20b6: neg eax
    rax = t24;

    // 0x1812f20b8: lea r9d, [rax + r13]
    r9 = t25;

    // 0x1812f20bc: add r9d, 0x1e79925f
    r9 = t26;

    // 0x1812f20c3: mov r11d, r9d
    r11 = t26;

    // 0x1812f20c6: sub r9d, edx
    r9 = t27;

    // 0x1812f20c9: sub rdi, r10
    rdi = v3060;

    // 0x1812f20cc: imul rdi, r15
    rdi = v3388;

    // 0x1812f20d4: mov esi, r13d
    rsi = t28;

    // 0x1812f20d7: and esi, r14d
    rsi = t29;

    // 0x1812f20da: and r8d, r14d
    r8 = t30;

    // 0x1812f20dd: and r11d, r14d
    r11 = t31;

    // 0x1812f20e0: and r9d, r14d
    r9 = t32;

    // 0x1812f20e3: mov rax, r13
    rax = v3165;

    // 0x1812f20e6: shr rax, 0x1d
    rax = t33;

    // 0x1812f20ea: mov edx, eax
    rdx = t34;

    // 0x1812f20ec: mov rdi, rax
    rdi = v3448;

    // 0x1812f20f3: and edx, r14d
    rdx = t35;

    // 0x1812f20f6: add ecx, r13d
    rcx = t36;

    // 0x1812f20f9: and ecx, r14d
    rcx = t37;

    // 0x1812f2100: seta al
    rax = t38;

    // 0x1812f2108: seta sil
    rsi = t39;

    // 0x1812f210c: add edi, eax
    rdi = t40;

    // 0x1812f210e: sub edi, esi
    rdi = t41;

    // 0x1812f2110: mov r12d, edi
    r12 = t41;

    // 0x1812f2113: and r12d, r14d
    r12 = t42;

    // 0x1812f2119: mov r15d, edi
    r15 = t41;

    // 0x1812f211c: adc r15d, 0x8b54ca3
    r15 = t43;

    // 0x1812f2123: shr r8d, 0x1c
    r8 = t44;

    // 0x1812f2127: lea r10d, [r8 + rdi*2]
    r10 = t45;

    // 0x1812f212b: and r10d, 0x116a9947
    r10 = t46;

    // 0x1812f2137: seta bl
    rbx = t47;

    // 0x1812f213a: mov r8d, r15d
    r8 = t43;

    // 0x1812f213d: sub r15d, r10d
    r15 = t48;

    // 0x1812f2140: sub r15d, ebx
    r15 = t49;

    // 0x1812f2143: mov r11d, r15d
    r11 = t49;

    // 0x1812f2146: shl r15, 0x1d
    r15 = t50;

    // 0x1812f214a: or r9, r15
    r9 = t51;

    // 0x1812f2151: and r8d, r14d
    r8 = t52;

    // 0x1812f2154: and r11d, r14d
    r11 = t53;

    // 0x1812f2157: mov rcx, r13
    rcx = v3165;

    // 0x1812f215a: shr rcx, 0x3a
    rcx = t54;

    // 0x1812f2162: mov r15, qword ptr [rbp - 0x10]
    r15 = v3448;

    // 0x1812f2166: lea edi, [rax + r15]
    rdi = t55;

    // 0x1812f216a: dec edi
    rdi = t56;

    // 0x1812f216c: and edi, r14d
    rdi = t57;

    // 0x1812f2171: seta dl
    rdx = t58;

    // 0x1812f2174: or al, dl
    rax = t59;

    // 0x1812f2176: add al, cl
    rax = t60;

    // 0x1812f217b: seta dl
    rdx = t61;

    // 0x1812f217e: or sil, dl
    rsi = t62;

    // 0x1812f2181: sub al, sil
    rax = t63;

    // 0x1812f2184: lea edx, [rax + rax]
    rdx = t64;

    // 0x1812f2187: and dl, 0x36
    rdx = t65;

    // 0x1812f218a: add r10d, ebx
    r10 = t66;

    // 0x1812f218d: neg r10d
    r10 = t67;

    // 0x1812f2197: sete sil
    rsi = t68;

    // 0x1812f219b: and bl, sil
    rbx = t69;

    // 0x1812f21a1: seta sil
    rsi = t70;

    // 0x1812f21a5: or sil, bl
    rsi = t71;

    // 0x1812f21a8: or sil, dl
    rsi = t72;

    // 0x1812f21ae: adc al, 0
    rax = t73;

    // 0x1812f21b0: sub al, sil
    rax = t74;

    // 0x1812f21b3: add al, 0x3b
    rax = t75;

    // 0x1812f21b5: movzx eax, al
    rax = t76;

    // 0x1812f21b8: shl rax, 0x3a
    rax = t77;

    // 0x1812f21c6: and r9, rdx
    r9 = t78;

    // 0x1812f21c9: or r9, rax
    r9 = t79;

    // 0x1812f21cc: mov rsi, r9
    rsi = v3887;

    // 0x1812f21e1: imul r9, qword ptr [rbp - 0xa8]
    r9 = t80;

    // 0x1812f21e9: mov eax, r9d
    rax = t81;

    // 0x1812f21ec: and eax, r13d
    rax = t82;

    // 0x1812f21ef: mov r8, qword ptr [rbp - 0x18]
    r8 = v3335;

    // 0x1812f21f3: lea edx, [r8 + rax*2]
    rdx = t83;

    // 0x1812f21f7: lea ecx, [r9 + r13]
    rcx = t84;

    // 0x1812f21ff: mov eax, ecx
    rax = t84;

    // 0x1812f2201: sub ecx, edx
    rcx = t85;

    // 0x1812f2203: mov edx, ecx
    rdx = t85;

    // 0x1812f2205: and edx, 0xe34c603
    rdx = t86;

    // 0x1812f220b: lea edx, [r8 + rdx*2]
    rdx = t87;

    // 0x1812f220f: mov rdi, r13
    rdi = v3165;

    // 0x1812f2212: shr rdi, 0x1c
    rdi = t88;

    // 0x1812f2216: mov r8, r9
    r8 = v3911;

    // 0x1812f2219: shr r8, 0x1c
    r8 = t89;

    // 0x1812f221d: and edi, r8d
    rdi = t90;

    // 0x1812f222a: and rsi, r8
    rsi = t91;

    // 0x1812f2231: mov ebx, r9d
    rbx = t92;

    // 0x1812f2234: and ebx, r14d
    rbx = t93;

    // 0x1812f2237: and eax, r14d
    rax = t94;

    // 0x1812f223a: neg edx
    rdx = t95;

    // 0x1812f223c: lea r11d, [rcx + rdx]
    r11 = t96;

    // 0x1812f2240: add r11d, 0x1e34c603
    r11 = t97;

    // 0x1812f2247: lea r8d, [rcx + 0x1e34c603]
    r8 = t98;

    // 0x1812f224e: mov edx, ecx
    rdx = t85;

    // 0x1812f2250: and edx, r14d
    rdx = t99;

    // 0x1812f2253: and r8d, r14d
    r8 = t100;

    // 0x1812f2256: and r11d, r14d
    r11 = t101;

    // 0x1812f2259: mov r10, r9
    r10 = v3911;

    // 0x1812f225c: shr r10, 0x1d
    r10 = t102;

    // 0x1812f2260: mov r12d, r10d
    r12 = t103;

    // 0x1812f2263: and r12d, r14d
    r12 = t104;

    // 0x1812f2266: add r10d, r15d
    r10 = t105;

    // 0x1812f226e: seta r13b
    r13 = t106;

    // 0x1812f2272: add r10d, r13d
    r10 = t107;

    // 0x1812f2275: mov ebx, r10d
    rbx = t107;

    // 0x1812f2278: and ebx, r14d
    rbx = t108;

    // 0x1812f227b: sub r10d, edi
    r10 = t109;

    // 0x1812f2282: seta sil
    rsi = t110;

    // 0x1812f2286: sub r10d, esi
    r10 = t111;

    // 0x1812f2289: mov eax, r10d
    rax = t111;

    // 0x1812f228c: and eax, r14d
    rax = t112;

    // 0x1812f2295: mov r15d, r10d
    r15 = t111;

    // 0x1812f2298: adc r15d, 0x7dfb839
    r15 = t113;

    // 0x1812f229f: shr edx, 0x1c
    rdx = t114;

    // 0x1812f22a2: lea edx, [rdx + r10*2]
    rdx = t115;

    // 0x1812f22a6: and edx, 0xfbf7073
    rdx = t116;

    // 0x1812f22b1: seta cl
    rcx = t117;

    // 0x1812f22b4: mov r10d, r15d
    r10 = t113;

    // 0x1812f22b7: sub r15d, edx
    r15 = t118;

    // 0x1812f22ba: sub r15d, ecx
    r15 = t119;

    // 0x1812f22bd: mov r8d, r15d
    r8 = t119;

    // 0x1812f22c0: shl r15, 0x1d
    r15 = t120;

    // 0x1812f22c4: or r11, r15
    r11 = t121;

    // 0x1812f22c7: mov r15, r9
    r15 = v3911;

    // 0x1812f22ca: shr r15, 0x3a
    r15 = t122;

    // 0x1812f22ce: add r15b, byte ptr [rbp - 8]
    r15 = t123;

    // 0x1812f22d2: mov rax, qword ptr [rbp - 0x68]
    rax = v3165;

    // 0x1812f22d6: shr rax, 0x39
    rax = t124;

    // 0x1812f22da: shr r9, 0x39
    r9 = t125;

    // 0x1812f22de: and eax, r9d
    rax = t126;

    // 0x1812f22e1: sub r15b, al
    r15 = t127;

    // 0x1812f22e4: and r10d, r14d
    r10 = t128;

    // 0x1812f22e7: and r8d, r14d
    r8 = t129;

    // 0x1812f22ed: mov rax, qword ptr [rbp - 0x10]
    rax = v3448;

    // 0x1812f22f1: lea eax, [r13 + rax]
    rax = t130;

    // 0x1812f22f6: seta r9b
    r9 = t131;

    // 0x1812f22ff: sete al
    rax = t132;

    // 0x1812f2302: and r13b, al
    r13 = t133;

    // 0x1812f2305: or r13b, r9b
    r13 = t134;

    // 0x1812f2308: add r13b, r15b
    r13 = t135;

    // 0x1812f230b: mov r9d, dword ptr [rbp - 0x78]
    r9 = t112;

    // 0x1812f2312: seta al
    rax = t136;

    // 0x1812f2315: add edi, esi
    rdi = t137;

    // 0x1812f2317: neg edi
    rdi = t138;

    // 0x1812f231f: sete bl
    rbx = t139;

    // 0x1812f2322: and sil, bl
    rsi = t140;

    // 0x1812f2325: or sil, al
    rsi = t141;

    // 0x1812f2328: sub r13b, sil
    r13 = t142;

    // 0x1812f232b: lea eax, [r13*2]
    rax = t143;

    // 0x1812f2333: and al, 0xe
    rax = t144;

    // 0x1812f2338: seta bl
    rbx = t145;

    // 0x1812f233b: add edx, ecx
    rdx = t146;

    // 0x1812f233d: neg edx
    rdx = t147;

    // 0x1812f2345: sete dl
    rdx = t148;

    // 0x1812f2348: and cl, dl
    rcx = t149;

    // 0x1812f234a: or cl, bl
    rcx = t150;

    // 0x1812f234c: or cl, al
    rcx = t151;

    // 0x1812f2351: adc r13b, 0
    r13 = t152;

    // 0x1812f2355: sub r13b, cl
    r13 = t153;

    // 0x1812f2358: add r13b, 0x27
    r13 = t154;

    // 0x1812f235c: movzx eax, r13b
    rax = t155;

    // 0x1812f2360: shl rax, 0x3a
    rax = t156;

    // 0x1812f2364: mov rcx, r11
    rcx = v4285;

    // 0x1812f2371: and rcx, rdx
    rcx = t157;

    // 0x1812f2374: or rcx, rax
    rcx = t158;

    // 0x1812f2381: and rax, rcx
    rax = t159;

    // 0x1812f2384: imul rax, qword ptr [rbp - 0x18]
    rax = t160;

    // 0x1812f2389: mov rsi, rax
    rsi = v4602;

    // 0x1812f238c: shr rcx, 0x26
    rcx = t161;

    // 0x1812f2390: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3642;

    // 0x1812f2394: imul edx, ecx
    rdx = t162;

    // 0x1812f2397: mov rax, qword ptr [rbp - 0x70]
    rax = v3887;

    // 0x1812f239b: shr rax, 0x26
    rax = t163;

    // 0x1812f239f: imul r11d, eax
    r11 = t164;

    // 0x1812f23a3: add r11d, edx
    r11 = t165;

    // 0x1812f23a6: shl r11, 0x26
    r11 = t166;

    // 0x1812f23aa: add r11, rsi
    r11 = t167;

    // 0x1812f23b7: mov r12, qword ptr [rbp - 0x80]
    r12 = v2807;

    // 0x1812f23f0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3113;

    // 0x1812f240f: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3245;

    // 0x1812f2422: mov r9, rbx
    r9 = v4748;

    // 0x1812f2425: mov r15, rbx
    r15 = v4748;

    // 0x1812f2440: or r10, r9
    r10 = v4761;

    // 0x1812f2443: mov rdi, r15
    rdi = v4770;

    // 0x1812f244d: mov r9d, r11d
    r9 = t168;

    // 0x1812f2454: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3396;

    // 0x1812f2470: sub r8, rdx
    r8 = v4886;

    // 0x1812f247e: add r8, rdi
    r8 = v4902;

    // 0x1812f2481: add rdx, rcx
    rdx = v4664;

    // 0x1812f2499: sub rcx, r8
    rcx = v4948;

    // 0x1812f24ac: add rdx, r8
    rdx = v4974;

    // 0x1812f24b8: shr r11, cl
    r11 = t169;

    // 0x1812f24c0: add rdx, rdi
    rdx = v4982;

    // 0x1812f24c3: mov r14, qword ptr [rbp - 0x58]
    r14 = v3219;

    // 0x1812f24c7: mov rcx, r14
    rcx = v5026;

    // 0x1812f24ca: sub rcx, r11
    rcx = t170;

    // 0x1812f24cd: mov r9, qword ptr [rbp - 0x38]
    r9 = v3049;

    // 0x1812f24d1: imul rcx, r9
    rcx = v5030;

    // 0x1812f24d5: add rcx, r11
    rcx = t171;

    // 0x1812f250a: add rcx, rdx
    rcx = v5096;

    // 0x1812f252b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3167;

    // 0x1812f2539: mov rcx, r8
    rcx = v5140;

    // 0x1812f254c: imul rdx, r9
    rdx = v5160;

    // 0x1812f2563: mov rcx, r8
    rcx = v5140;

    // 0x1812f2576: imul rdx, r9
    rdx = v5209;

    // 0x1812f258e: mov rbx, qword ptr [rcx + rax]
    rbx = v4843;

    // 0x1812f25af: imul rax, r9
    rax = v5271;

    // 0x1812f25c3: mov rdi, r14
    rdi = v5026;

    // 0x1812f25c6: xor rdi, rax
    rdi = v5299;

    // 0x1812f25cd: mov rcx, rdi
    rcx = v5310;

    // 0x1812f25d4: mov rdx, rdi
    rdx = v5310;

    // 0x1812f25eb: mov r9, r14
    r9 = v5026;

    // 0x1812f25ee: xor r9, r8
    r9 = v5346;

    // 0x1812f25f5: mov rcx, r9
    rcx = v5357;

    // 0x1812f25fc: mov rdi, r9
    rdi = v5357;

    // 0x1812f261e: mov r9, r14
    r9 = v5026;

    // 0x1812f2621: xor r9, r8
    r9 = v5408;

    // 0x1812f2628: mov rcx, r9
    rcx = v5419;

    // 0x1812f262f: mov r10, r9
    r10 = v5419;

    // 0x1812f2667: mov r9, r14
    r9 = v5026;

    // 0x1812f266a: mov rsi, r14
    rsi = v5026;

    // 0x1812f266d: xor r9, rdi
    r9 = v5485;

    // 0x1812f2674: mov rcx, r9
    rcx = v5498;

    // 0x1812f267b: mov r10, r9
    r10 = v5498;

    // 0x1812f2682: shr r10, cl
    r10 = v5513;

    // 0x1812f26a9: mov r14, r12
    r14 = v4662;

    // 0x1812f26c4: add rbx, r9
    rbx = t172;

    // 0x1812f26de: mov r9, rsi
    r9 = v5489;

    // 0x1812f26e1: xor r9, r8
    r9 = v5632;

    // 0x1812f26e8: mov rcx, r9
    rcx = v5643;

    // 0x1812f26ef: mov r10, r9
    r10 = v5643;

    // 0x1812f2715: mov rbx, rdx
    rbx = v5707;

    // 0x1812f2722: mov r10, qword ptr [rbp - 0x90]
    r10 = v3087;

    // 0x1812f2729: mov r9, r10
    r9 = v5713;

    // 0x1812f272c: xor r9, r8
    r9 = t173;

    // 0x1812f272f: imul r9, r8
    r9 = t174;

    // 0x1812f2733: mov rcx, r9
    rcx = v5724;

    // 0x1812f2736: shr rcx, 0x3c
    rcx = t175;

    // 0x1812f273a: mov rdx, r9
    rdx = v5724;

    // 0x1812f273d: shr rdx, 0x20
    rdx = t176;

    // 0x1812f2741: shr rdx, cl
    rdx = t177;

    // 0x1812f2746: mov r15, rbx
    r15 = v5753;

    // 0x1812f274d: xor rdx, r9
    rdx = t178;

    // 0x1812f2750: imul rdx, r8
    rdx = t179;

    // 0x1812f275e: mov r8, r10
    r8 = v5713;

    // 0x1812f2761: mov rbx, r10
    rbx = v5713;

    // 0x1812f2764: xor r8, rdi
    r8 = t180;

    // 0x1812f2767: imul r8, rdi
    r8 = t181;

    // 0x1812f276b: mov rcx, r8
    rcx = v5797;

    // 0x1812f276e: shr rcx, 0x3c
    rcx = t182;

    // 0x1812f2772: mov r9, r8
    r9 = v5797;

    // 0x1812f2775: shr r9, 0x20
    r9 = t183;

    // 0x1812f2779: shr r9, cl
    r9 = t184;

    // 0x1812f277c: xor r9, r8
    r9 = t185;

    // 0x1812f277f: imul r9, rdi
    r9 = t186;

    // 0x1812f2783: xor r9, rdx
    r9 = t187;

    // 0x1812f2790: xor rdi, r9
    rdi = t188;

    // 0x1812f279d: xor r10, r9
    r10 = t189;

    // 0x1812f27a0: imul r10, r9
    r10 = t190;

    // 0x1812f27a4: mov rcx, r10
    rcx = v5862;

    // 0x1812f27a7: shr rcx, 0x3c
    rcx = t191;

    // 0x1812f27ab: mov r8, r10
    r8 = v5862;

    // 0x1812f27ae: shr r8, 0x20
    r8 = t192;

    // 0x1812f27b2: shr r8, cl
    r8 = t193;

    // 0x1812f27b5: xor r8, r10
    r8 = t194;

    // 0x1812f27b8: imul r8, r9
    r8 = t195;

    // 0x1812f27bc: xor r8, rdx
    r8 = t196;

    // 0x1812f27c9: mov r10, rbx
    r10 = v5788;

    // 0x1812f27cc: mov r12, rbx
    r12 = v5788;

    // 0x1812f27cf: xor r10, r9
    r10 = t197;

    // 0x1812f27d2: imul r10, r9
    r10 = t198;

    // 0x1812f27d6: mov rcx, r10
    rcx = v5922;

    // 0x1812f27d9: shr rcx, 0x3c
    rcx = t199;

    // 0x1812f27dd: mov rbx, r10
    rbx = v5922;

    // 0x1812f27e0: shr rbx, 0x20
    rbx = t200;

    // 0x1812f27e4: shr rbx, cl
    rbx = t201;

    // 0x1812f27f1: xor rcx, r8
    rcx = t202;

    // 0x1812f27f4: or rcx, rdi
    rcx = t203;

    // 0x1812f27f7: xor rbx, r10
    rbx = t204;

    // 0x1812f27fa: imul rbx, r9
    rbx = t205;

    // 0x1812f27fe: xor rbx, rdx
    rbx = t206;

    // 0x1812f280b: xor rdi, rbx
    rdi = t207;

    // 0x1812f2829: sub r8, rax
    r8 = v6018;

    // 0x1812f2833: or rdi, rcx
    rdi = t208;

    // 0x1812f2836: sete r9b
    r9 = t209;

    // 0x1812f283a: mov rbx, r9
    rbx = v6046;

    // 0x1812f2847: mov r9, r12
    r9 = v5913;

    // 0x1812f284a: xor r9, rdi
    r9 = t210;

    // 0x1812f284d: imul r9, rdi
    r9 = t211;

    // 0x1812f2851: mov rcx, r9
    rcx = v6061;

    // 0x1812f2854: shr rcx, 0x3c
    rcx = t212;

    // 0x1812f2858: mov r10, r9
    r10 = v6061;

    // 0x1812f285b: shr r10, 0x20
    r10 = t213;

    // 0x1812f285f: shr r10, cl
    r10 = t214;

    // 0x1812f286c: xor r10, r9
    r10 = t215;

    // 0x1812f286f: imul r10, rdi
    r10 = t216;

    // 0x1812f2873: xor r10, rdx
    r10 = t217;

    // 0x1812f287d: add r8, rax
    r8 = v5994;

    // 0x1812f2880: mov rcx, r10
    rcx = v6119;

    // 0x1812f2883: sub rcx, r8
    rcx = v6145;

    // 0x1812f2890: add r13, rcx
    r13 = t218;

    // 0x1812f289d: imul rdi, qword ptr [rbp - 0x30]
    rdi = t219;

    // 0x1812f28ac: mov rsi, rdi
    rsi = v6167;

    // 0x1812f28af: xor rsi, rdx
    rsi = t220;

    // 0x1812f28b2: imul rsi, rdx
    rsi = t221;

    // 0x1812f28b6: mov rcx, rsi
    rcx = v6182;

    // 0x1812f28b9: shr rcx, 0x3c
    rcx = t222;

    // 0x1812f28bd: mov r10, rsi
    r10 = v6182;

    // 0x1812f28c0: shr r10, 0x20
    r10 = t223;

    // 0x1812f28c4: shr r10, cl
    r10 = t224;

    // 0x1812f28cb: add r13, r8
    r13 = v6137;

    // 0x1812f28ce: xor r10, rsi
    r10 = t225;

    // 0x1812f28d1: imul r10, rdx
    r10 = t226;

    // 0x1812f28df: mov r8, rdi
    r8 = v6167;

    // 0x1812f28e2: xor r8, rsi
    r8 = t227;

    // 0x1812f28e5: imul r8, rsi
    r8 = t228;

    // 0x1812f28e9: mov rcx, r8
    rcx = v6245;

    // 0x1812f28ec: shr rcx, 0x3c
    rcx = t229;

    // 0x1812f28f0: mov rdx, r8
    rdx = v6245;

    // 0x1812f28f3: shr rdx, 0x20
    rdx = t230;

    // 0x1812f28f7: shr rdx, cl
    rdx = t231;

    // 0x1812f28fa: xor rdx, r8
    rdx = t232;

    // 0x1812f28fd: imul rdx, rsi
    rdx = t233;

    // 0x1812f2901: xor rdx, r10
    rdx = t234;

    // 0x1812f290e: mov r8, rdi
    r8 = v6167;

    // 0x1812f2911: xor r8, rsi
    r8 = t235;

    // 0x1812f2914: imul r8, rsi
    r8 = t236;

    // 0x1812f2918: mov rcx, r8
    rcx = v6303;

    // 0x1812f291b: shr rcx, 0x3c
    rcx = t237;

    // 0x1812f291f: mov r9, r8
    r9 = v6303;

    // 0x1812f2922: shr r9, 0x20
    r9 = t238;

    // 0x1812f2926: shr r9, cl
    r9 = t239;

    // 0x1812f2933: xor rcx, rdx
    rcx = t240;

    // 0x1812f2936: xor r9, r8
    r9 = t241;

    // 0x1812f2939: imul r9, rsi
    r9 = t242;

    // 0x1812f293d: xor r9, r10
    r9 = t243;

    // 0x1812f294a: xor rsi, r9
    rsi = t244;

    // 0x1812f294d: or rsi, rcx
    rsi = t245;

    // 0x1812f295a: mov r8, rdi
    r8 = v6167;

    // 0x1812f295d: xor r8, rdx
    r8 = t246;

    // 0x1812f2960: imul r8, rdx
    r8 = t247;

    // 0x1812f2964: mov rcx, r8
    rcx = v6386;

    // 0x1812f2967: shr rcx, 0x3c
    rcx = t248;

    // 0x1812f296b: mov r9, r8
    r9 = v6386;

    // 0x1812f296e: shr r9, 0x20
    r9 = t249;

    // 0x1812f2972: shr r9, cl
    r9 = t250;

    // 0x1812f2975: xor r9, r8
    r9 = t251;

    // 0x1812f2978: imul r9, rdx
    r9 = t252;

    // 0x1812f297c: xor r9, r10
    r9 = t253;

    // 0x1812f2989: xor rcx, r9
    rcx = t254;

    // 0x1812f298c: mov rax, qword ptr [rbp - 0x20]
    rax = v2995;

    // 0x1812f299f: sub r12, r13
    r12 = v6453;

    // 0x1812f29b3: or rcx, rsi
    rcx = t255;

    // 0x1812f29b6: sete r8b
    r8 = t256;

    // 0x1812f29ba: mov rdx, r8
    rdx = v6494;

    // 0x1812f29c7: xor rdi, rsi
    rdi = t257;

    // 0x1812f29ca: imul rdi, rsi
    rdi = t258;

    // 0x1812f29ce: mov rcx, rdi
    rcx = v6507;

    // 0x1812f29d1: shr rcx, 0x3c
    rcx = t259;

    // 0x1812f29d5: mov r8, rdi
    r8 = v6507;

    // 0x1812f29d8: shr r8, 0x20
    r8 = t260;

    // 0x1812f29dc: shr r8, cl
    r8 = t261;

    // 0x1812f29e5: xor r8, rdi
    r8 = t262;

    // 0x1812f29e8: imul r8, rsi
    r8 = t263;

    // 0x1812f29ec: xor r8, r10
    r8 = t264;

    // 0x1812f29f6: mov rsi, r8
    rsi = v6565;

    // 0x1812f29f9: sub rsi, r13
    rsi = v6583;

    // 0x1812f29fc: sub rsi, r12
    rsi = v6585;

    // 0x1812f2a09: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3219;

    // 0x1812f2a0d: mov r10, rbx
    r10 = v6603;

    // 0x1812f2a10: xor r10, r8
    r10 = v6601;

    // 0x1812f2a17: mov rcx, r10
    rcx = v6614;

    // 0x1812f2a1e: mov r9, r10
    r9 = v6614;

    // 0x1812f2a32: add rdi, rsi
    rdi = t265;

    // 0x1812f2a46: mov r10, rbx
    r10 = v6603;

    // 0x1812f2a49: xor r10, rsi
    r10 = v6664;

    // 0x1812f2a50: mov rcx, r10
    rcx = v6675;

    // 0x1812f2a57: mov r8, r10
    r8 = v6675;

    // 0x1812f2a82: mov r9, rbx
    r9 = v6603;

    // 0x1812f2a85: mov r15, rbx
    r15 = v6603;

    // 0x1812f2a88: xor r9, rsi
    r9 = v6731;

    // 0x1812f2a8f: mov rcx, r9
    rcx = v6744;

    // 0x1812f2a96: mov rbx, r9
    rbx = v6744;

    // 0x1812f2abe: mov rax, qword ptr [rbp - 0x28]
    rax = v2963;

    // 0x1812f2ac8: add rsi, r13
    rsi = v6215;

    // 0x1812f2ad5: sub r9, rsi
    r9 = v6825;

    // 0x1812f2af6: mov r14, r15
    r14 = v6735;

    // 0x1812f2af9: mov rdx, r15
    rdx = v6735;

    // 0x1812f2afc: xor r14, r10
    r14 = v6861;

    // 0x1812f2b03: mov rcx, r14
    rcx = v6874;

    // 0x1812f2b0a: mov r15, r14
    r15 = v6874;

    // 0x1812f2b3a: mov rax, qword ptr [rbp - 8]
    rax = v5229;

    // 0x1812f2b3e: mov rax, qword ptr [rcx + rax]
    rax = v4843;

    // 0x1812f2b53: mov rax, qword ptr [rcx + r11]
    rax = v4843;

    // 0x1812f2b6c: xor rdx, r11
    rdx = v6979;

    // 0x1812f2b73: mov rcx, rdx
    rcx = v6988;

    // 0x1812f2b7a: mov r15, rdx
    r15 = v6988;

    // 0x1812f2b94: sub r15, r13
    r15 = v7037;

    // 0x1812f2b97: sub r15, r12
    r15 = v7044;

    // 0x1812f2b9a: sub r15, rdi
    r15 = v7052;

    // 0x1812f2b9d: sub r15, r9
    r15 = v7060;

    // 0x1812f2bad: add rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x1812f2bb4: add rsi, r9
    rsi = v7086;

    // 0x1812f2bc8: add rcx, rax
    rcx = v7104;

    // 0x1812f2be8: add rcx, rax
    rcx = v7141;

    // 0x1812f2beb: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6000;

    // 0x1812f2bfd: sub rax, rcx
    rax = v7137;

    // 0x1812f2c0a: add rcx, rax
    rcx = v7176;

    // 0x1812f2c0d: mov rbx, qword ptr [rbp - 0x128]
    rbx = v6090;

    // 0x1812f2c1f: sub rax, rcx
    rax = v7168;

    // 0x1812f2c2c: add rcx, rax
    rcx = v7211;

    // 0x1812f2c2f: mov r9, qword ptr [rbp - 0x120]
    r9 = v6463;

    // 0x1812f2c41: sub rax, rcx
    rax = v7203;

    // 0x1812f2c4e: add rcx, rax
    rcx = v7246;

    // 0x1812f2c51: mov r11, qword ptr [rbp - 0x20]
    r11 = v6536;

    // 0x1812f2c60: sub rax, rcx
    rax = v7238;

    // 0x1812f2c6d: add rdx, rax
    rdx = v7281;

    // 0x1812f2c70: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6835;

    // 0x1812f2c82: sub rax, rdx
    rax = v7273;

    // 0x1812f2c8f: add rdx, rax
    rdx = v7316;

    // 0x1812f2c9d: or r10, rcx
    r10 = v7291;

    // 0x1812f2ca0: mov r14, r10
    r14 = v7341;

    // 0x1812f2cb1: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x1812f2cc2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3167;

    // 0x1812f2ccc: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3232;

    // 0x1812f2cd3: sub rsi, rdx
    rsi = t266;

    // 0x1812f2cd6: sub rsi, rax
    rsi = t267;

    // 0x1812f2ce3: add rax, rsi
    rax = t268;

    // 0x1812f2ce6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3311;

    // 0x1812f2cf1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4688;

    // 0x1812f2cf5: or rdx, rsi
    rdx = v7440;

    // 0x1812f2cf8: or rdx, r9
    rdx = v7442;

    // 0x1812f2cfb: mov r10, r9
    r10 = v7221;

    // 0x1812f2cfe: or rdx, rbx
    rdx = v7449;

    // 0x1812f2d01: or rdx, r14
    rdx = v7458;

    // 0x1812f2d04: or rdx, r11
    rdx = v7465;

    // 0x1812f2d07: imul rdx, rax
    rdx = v7412;

    // 0x1812f2d0b: add rdx, rcx
    rdx = t269;

    // 0x1812f2d12: mov rsi, rcx
    rsi = v7384;

    // 0x1812f2d15: mov rax, qword ptr [rbp - 0x158]
    rax = v3206;

    // 0x1812f2d1c: sub rsi, rax
    rsi = t270;

    // 0x1812f2d1f: mov rcx, rdi
    rcx = v7151;

    // 0x1812f2d26: add rsi, rax
    rsi = v7504;

    // 0x1812f2d43: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2805;

    // 0x1812f2d4a: xor r8, r14
    r8 = t271;

    // 0x1812f2d4d: mov rax, qword ptr [rbp - 0x78]
    rax = v5114;

    // 0x1812f2d51: sub r8, rax
    r8 = v7549;

    // 0x1812f2d58: add r8, rax
    r8 = v7556;

    // 0x1812f2d65: mov r9, qword ptr [rbp - 0x168]
    r9 = v3126;

    // 0x1812f2d6c: imul rdx, r9
    rdx = t272;

    // 0x1812f2d70: sub r9, rsi
    r9 = t273;

    // 0x1812f2d73: mov rdi, rbx
    rdi = v7186;

    // 0x1812f2d84: mov r12, qword ptr [rbp - 0x30]
    r12 = v3139;

    // 0x1812f2d88: imul rbx, r12
    rbx = t274;

    // 0x1812f2d8c: sub r12, r8
    r12 = v7602;

    // 0x1812f2d93: or rdi, rcx
    rdi = v7514;

    // 0x1812f2d96: mov r15, qword ptr [rbp - 0x170]
    r15 = v3100;

    // 0x1812f2d9d: mov rax, qword ptr [rbp - 0x68]
    rax = v3165;

    // 0x1812f2da1: sub r15, rax
    r15 = t275;

    // 0x1812f2da4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3180;

    // 0x1812f2dab: mov r11, qword ptr [rbp - 0x50]
    r11 = v5578;

    // 0x1812f2daf: add rcx, r11
    rcx = t276;

    // 0x1812f2dbe: lea r11, [rdi + rax]
    r11 = v7629;

    // 0x1812f2dc2: mov rcx, rax
    rcx = v7629;

    // 0x1812f2dc5: mov rax, qword ptr [rbp - 0x110]
    rax = v6949;

    // 0x1812f2dcc: sub rax, r11
    rax = t277;

    // 0x1812f2dd3: add rdi, rax
    rdi = v7684;

    // 0x1812f2dd6: sub r15, rdi
    r15 = v7631;

    // 0x1812f2dd9: mov rdi, r14
    rdi = v7547;

    // 0x1812f2ddc: sub rdi, r11
    rdi = t278;

    // 0x1812f2ddf: add r11, rax
    r11 = v7670;

    // 0x1812f2de2: sub rdi, rax
    rdi = v7706;

    // 0x1812f2de5: mov r14, qword ptr [rbp - 0x20]
    r14 = v6536;

    // 0x1812f2ded: add r11, r15
    r11 = v7714;

    // 0x1812f2df0: sub rdi, r15
    rdi = v7722;

    // 0x1812f2df3: mov r15, qword ptr [rbp - 8]
    r15 = v7341;

    // 0x1812f2dfb: add rdi, r11
    rdi = v7736;

    // 0x1812f2dfe: mov r11, qword ptr [rbp - 0x160]
    r11 = v2673;

    // 0x1812f2e05: mov rax, qword ptr [rbp - 0x28]
    rax = v7116;

    // 0x1812f2e10: mov rax, qword ptr [rbp - 0x88]
    rax = v3036;

    // 0x1812f2e17: or rax, qword ptr [rbp - 0x40]
    rax = v7792;

    // 0x1812f2e1b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6964;

    // 0x1812f2e22: sub rcx, rdi
    rcx = t279;

    // 0x1812f2e25: or rax, r15
    rax = v7794;

    // 0x1812f2e28: or rax, r14
    rax = v7811;

    // 0x1812f2e32: mov r15, r14
    r15 = v7730;

    // 0x1812f2e35: imul rcx, rax
    rcx = v7803;

    // 0x1812f2e39: add rcx, rdi
    rcx = t280;

    // 0x1812f2e40: mov rax, rdi
    rax = v7801;

    // 0x1812f2e43: sub rax, rsi
    rax = t281;

    // 0x1812f2e46: sub rdx, rsi
    rdx = t282;

    // 0x1812f2e5a: mov r14, r10
    r14 = v7456;

    // 0x1812f2e5d: mov rdi, r10
    rdi = v7456;

    // 0x1812f2e60: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3193;

    // 0x1812f2e79: imul r10, r13
    r10 = t283;

    // 0x1812f2e8b: add r10, r13
    r10 = v7919;

    // 0x1812f2e8e: add r13, rcx
    r13 = v7888;

    // 0x1812f2e91: sub rcx, rsi
    rcx = t284;

    // 0x1812f2e94: add rsi, r9
    rsi = v7520;

    // 0x1812f2e97: sub rax, r9
    rax = v7863;

    // 0x1812f2e9a: sub rdx, r9
    rdx = v7871;

    // 0x1812f2e9d: sub rcx, r9
    rcx = v7945;

    // 0x1812f2ea4: add rsi, rax
    rsi = v7953;

    // 0x1812f2ea7: sub rdx, rax
    rdx = v7969;

    // 0x1812f2eaa: sub rcx, rax
    rcx = v7977;

    // 0x1812f2eb1: add rsi, rdx
    rsi = v7989;

    // 0x1812f2eb4: sub rcx, rdx
    rcx = v8005;

    // 0x1812f2ec1: add rcx, rax
    rcx = t285;

    // 0x1812f2ec4: mov rdi, qword ptr [rbp - 8]
    rdi = v7341;

    // 0x1812f2ecc: add rcx, rsi
    rcx = v8017;

    // 0x1812f2ed3: add r12, r8
    r12 = v7570;

    // 0x1812f2ee8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4843;

    // 0x1812f2eec: sub rcx, r12
    rcx = v8093;

    // 0x1812f2eef: mov rdx, r14
    rdx = v7896;

    // 0x1812f2ef6: mov r14, rcx
    r14 = v8105;

    // 0x1812f2ef9: sub rbx, r12
    rbx = v7604;

    // 0x1812f2efc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5597;

    // 0x1812f2f00: sub rcx, qword ptr [rbp - 0x30]
    rcx = v8119;

    // 0x1812f2f0c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3887;

    // 0x1812f2f10: sub rcx, qword ptr [rbp - 0x58]
    rcx = v8144;

    // 0x1812f2f1c: mov rcx, rdx
    rcx = v8103;

    // 0x1812f2f1f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3152;

    // 0x1812f2f34: imul rdx, r9
    rdx = t286;

    // 0x1812f2f46: add rdx, rsi
    rdx = v8179;

    // 0x1812f2f49: add rsi, rax
    rsi = v8085;

    // 0x1812f2f4c: sub rax, r12
    rax = v8085;

    // 0x1812f2f53: sub rbx, r14
    rbx = v8111;

    // 0x1812f2f56: sub rax, r14
    rax = v8205;

    // 0x1812f2f5d: add r8, rbx
    r8 = v8231;

    // 0x1812f2f60: sub rax, rbx
    rax = v8223;

    // 0x1812f2f74: add rax, r8
    rax = v8235;

    // 0x1812f2f8c: add rax, r9
    rax = v8171;

    // 0x1812f2f93: add rax, rdx
    rax = v8290;

    // 0x1812f2f96: add rdx, r9
    rdx = v8171;

    // 0x1812f2f99: sub rsi, rdx
    rsi = t287;

    // 0x1812f2f9c: add rsi, rbx
    rsi = t288;

    // 0x1812f2fa3: add rsi, rax
    rsi = v8302;

    // 0x1812f2fad: mov rax, qword ptr [rbp - 0x68]
    rax = v7842;

    // 0x1812f2fc2: imul rax, qword ptr [rbp - 0xc0]
    rax = t289;

    // 0x1812f2fca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5578;

    // 0x1812f2fce: add rax, rdx
    rax = t290;

    // 0x1812f2fd1: add rdx, qword ptr [rbp - 0x90]
    rdx = t291;

    // 0x1812f2fd8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7651;

    // 0x1812f2fdc: sub rax, rsi
    rax = v8378;

    // 0x1812f2fdf: sub rdx, rsi
    rdx = v8386;

    // 0x1812f2fe2: add rsi, qword ptr [rbp - 0x148]
    rsi = v5556;

    // 0x1812f2fe9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8129;

    // 0x1812f2fed: sub rax, rcx
    rax = v8396;

    // 0x1812f2ff0: sub rdx, rcx
    rdx = v8404;

    // 0x1812f2ff3: add rsi, rcx
    rsi = v8412;

    // 0x1812f2ffa: sub rdx, rax
    rdx = v8430;

    // 0x1812f2ffd: add rsi, rax
    rsi = v8438;

    // 0x1812f3011: add rax, rdx
    rax = v8468;

    // 0x1812f302a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3193;

    // 0x1812f3031: add rax, rcx
    rax = v8505;

    // 0x1812f3038: add rax, r10
    rax = v8507;

    // 0x1812f303b: add r10, rcx
    r10 = v8505;

    // 0x1812f303e: sub r13, r10
    r13 = t292;

    // 0x1812f304b: add r13, rcx
    r13 = t293;

    // 0x1812f3052: add r13, rax
    r13 = v8519;

    // 0x1812f305c: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x1812f3063: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3245;

    // 0x1812f306a: sub rax, rcx
    rax = v8576;

    // 0x1812f306d: imul rax, qword ptr [rbp - 0x88]
    rax = v8580;

    // 0x1812f3075: add rax, rcx
    rax = v8588;

    // 0x1812f3089: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3219;

    // 0x1812f3091: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8154;

    // 0x1812f3095: sub rax, rdx
    rax = v8615;

    // 0x1812f309c: add rax, rdx
    rax = v8619;

    // 0x1812f309f: add rcx, rax
    rcx = v8633;

    // 0x1812f30a9: add rax, rcx
    rax = v8641;

    // 0x1812f30b3: mov rax, qword ptr [rbp - 0x10]
    rax = v7483;

    // 0x1812f30be: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2792;

    // 0x1812f30c5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6119;

    // 0x1812f30cc: add rcx, rdx
    rcx = t294;

    // 0x1812f30d9: sub rax, rcx
    rax = t295;

    // 0x1812f30dc: mov rsi, rcx
    rsi = v8697;

    // 0x1812f30ed: add rcx, rsi
    rcx = t296;

    // 0x1812f30f0: add rcx, rax
    rcx = v8723;

    // 0x1812f3129: add rax, qword ptr [rbp - 0x138]
    rax = t297;

    // 0x1812f3146: add rax, qword ptr [rbp - 0x98]
    rax = v3113;

    // 0x1812f314d: add rax, qword ptr [rbp - 0x100]
    rax = v8811;

    // 0x1812f3154: add rax, qword ptr [rbp - 0xf8]
    rax = v8819;

    // 0x1812f315b: add rax, qword ptr [rbp - 0xf0]
    rax = v8827;

    // 0x1812f3162: add rax, qword ptr [rbp - 0xe8]
    rax = v8835;

    // 0x1812f3169: add rax, qword ptr [rbp - 0xe0]
    rax = v8843;

    // 0x1812f3170: add rax, qword ptr [rbp - 0xd8]
    rax = v8851;

    // 0x1812f3188: mov r12, r11
    r12 = v7766;

    // 0x1812f3192: pop rbp
    rbp = v2057;

    // 0x1803d89cb: mov rsp, r12
    rsp = v8885;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7758;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8049;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8265;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8338;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8357;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8480;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8557;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8592;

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
    rax = v8661;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8680;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8929;

    // 0x18014a178: mov rax, rcx
    rax = v8927;

    // 0x18014a185: mov rsi, rcx
    rsi = v8927;

    // 0x18014a188: imul rsi, r11
    rsi = t298;

    // 0x18014a18c: mov rdx, rsi
    rdx = v9035;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t299;

    // 0x18014a193: mov rcx, rsi
    rcx = v9035;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t300;

    // 0x18014a19a: shr rdx, cl
    rdx = t301;

    // 0x18014a19d: xor rdx, rsi
    rdx = t302;

    // 0x18014a1a0: imul rdx, r11
    rdx = t303;

    // 0x18014a1a4: xor rdx, rax
    rdx = t304;

    // 0x18014a1b1: imul rax, rdx
    rax = t305;

    // 0x18014a1bf: xor rcx, rax
    rcx = t306;

    // 0x18014a1d1: imul rdx, rax
    rdx = t307;

    // 0x18014a1df: xor rsi, rdx
    rsi = t308;

    // 0x18014a1e2: mov r11, rcx
    r11 = v9090;

    // 0x18014a1ea: mov rax, r11
    rax = v9120;

    // 0x18014a1f0: div r8
    rax = t309;
    rdx = t310;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee7f = t318;
    *(uint8_t*)0x7fff001fee7e = t319;
    *(uint8_t*)0x7fff001fee7d = t320;
    *(uint8_t*)0x7fff001fee7c = t321;
    *(uint8_t*)0x7fff001fee7b = t322;
    *(uint8_t*)0x7fff001fee7a = t323;
    *(uint8_t*)0x7fff001fee79 = t324;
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
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001feebf = t332;
    *(uint8_t*)0x7fff001feebe = t333;
    *(uint8_t*)0x7fff001feebd = t334;
    *(uint8_t*)0x7fff001feebc = t335;
    *(uint8_t*)0x7fff001feebb = t336;
    *(uint8_t*)0x7fff001feeba = t337;
    *(uint8_t*)0x7fff001feeb9 = t338;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t339;
    *(uint8_t*)0x7fff001feec6 = t340;
    *(uint8_t*)0x7fff001feec5 = t341;
    *(uint8_t*)0x7fff001feec4 = t342;
    *(uint8_t*)0x7fff001feec3 = t343;
    *(uint8_t*)0x7fff001feec2 = t344;
    *(uint8_t*)0x7fff001feec1 = t345;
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
    *(uint8_t*)0x7fff001feee7 = t346;
    *(uint8_t*)0x7fff001feee6 = t347;
    *(uint8_t*)0x7fff001feee5 = t348;
    *(uint8_t*)0x7fff001feee4 = t349;
    *(uint8_t*)0x7fff001feee3 = t350;
    *(uint8_t*)0x7fff001feee2 = t351;
    *(uint8_t*)0x7fff001feee1 = t352;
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
    *(uint8_t*)0x7fff001feeff = t353;
    *(uint8_t*)0x7fff001feefe = t354;
    *(uint8_t*)0x7fff001feefd = t355;
    *(uint8_t*)0x7fff001feefc = t356;
    *(uint8_t*)0x7fff001feefb = t357;
    *(uint8_t*)0x7fff001feefa = t358;
    *(uint8_t*)0x7fff001feef9 = t359;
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
    *(uint8_t*)0x7fff001fef0f = t360;
    *(uint8_t*)0x7fff001fef0e = t361;
    *(uint8_t*)0x7fff001fef0d = t362;
    *(uint8_t*)0x7fff001fef0c = t363;
    *(uint8_t*)0x7fff001fef0b = t364;
    *(uint8_t*)0x7fff001fef0a = t365;
    *(uint8_t*)0x7fff001fef09 = t366;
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
    *(uint8_t*)0x7fff001fef37 = t367;
    *(uint8_t*)0x7fff001fef36 = t368;
    *(uint8_t*)0x7fff001fef35 = t369;
    *(uint8_t*)0x7fff001fef34 = t370;
    *(uint8_t*)0x7fff001fef33 = t371;
    *(uint8_t*)0x7fff001fef32 = t372;
    *(uint8_t*)0x7fff001fef31 = t373;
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
    *(uint8_t*)0x7fff001fef67 = t374;
    *(uint8_t*)0x7fff001fef66 = t375;
    *(uint8_t*)0x7fff001fef65 = t376;
    *(uint8_t*)0x7fff001fef64 = t377;
    *(uint8_t*)0x7fff001fef63 = t378;
    *(uint8_t*)0x7fff001fef62 = t379;
    *(uint8_t*)0x7fff001fef61 = t380;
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
    *(uint8_t*)0x7fff001fef7f = t381;
    *(uint8_t*)0x7fff001fef7e = t382;
    *(uint8_t*)0x7fff001fef7d = t383;
    *(uint8_t*)0x7fff001fef7c = t384;
    *(uint8_t*)0x7fff001fef7b = t385;
    *(uint8_t*)0x7fff001fef7a = t386;
    *(uint8_t*)0x7fff001fef79 = t387;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t388;
    *(uint8_t*)0x7fff001fefbe = t389;
    *(uint8_t*)0x7fff001fefbd = t390;
    *(uint8_t*)0x7fff001fefbc = t391;
    *(uint8_t*)0x7fff001fefbb = t392;
    *(uint8_t*)0x7fff001fefba = t393;
    *(uint8_t*)0x7fff001fefb9 = t394;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e4c85: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181617453: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181617464: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812f1edf: push rbp
    *(uint8_t*)0x7fff001fee37 = t388;
    *(uint8_t*)0x7fff001fee36 = t389;
    *(uint8_t*)0x7fff001fee35 = t390;
    *(uint8_t*)0x7fff001fee34 = t391;
    *(uint8_t*)0x7fff001fee33 = t392;
    *(uint8_t*)0x7fff001fee32 = t393;
    *(uint8_t*)0x7fff001fee31 = t394;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812f1eee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x64;
    *(uint8_t*)0x7fff001fed6e = 0x70;
    *(uint8_t*)0x7fff001fed6d = 0xd0;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0x29;
    *(uint8_t*)0x7fff001fed6a = 0x6;
    *(uint8_t*)0x7fff001fed69 = 0xf5;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1812f1f05: lea eax, [rdx + 0x18]
    *(bytes<0>*)<sym> = t395;

    // 0x1812f1f0e: and eax, r14d
    *(bytes<0>*)<sym> = t396;

    // 0x1812f1f17: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t397;
    *(uint8_t*)0x7fff001fed7e = t398;
    *(uint8_t*)0x7fff001fed7d = t399;
    *(uint8_t*)0x7fff001fed7c = t400;
    *(uint8_t*)0x7fff001fed7b = t401;
    *(uint8_t*)0x7fff001fed7a = t402;
    *(uint8_t*)0x7fff001fed79 = t403;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1812f1f24: cmp eax, 0x18
    *(bytes<0>*)<sym> = t404;

    // 0x1812f1f2a: add ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x1812f1f3d: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t406;

    // 0x1812f1f4b: movzx ecx, dl
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x1812f1f6e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f14a6f8fa80cfcc;

    // 0x1812f1f77: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x1812f1f87: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd6e395239a8f4a72;

    // 0x1812f1f8d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x1812f1f9d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd6e395239a8f4a71;

    // 0x1812f1fa0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x2c;
    *(uint8_t*)0x7fff001fedb6 = 0x79;
    *(uint8_t*)0x7fff001fedb5 = 0x88;
    *(uint8_t*)0x7fff001fedb4 = 0xd4;
    *(uint8_t*)0x7fff001fedb3 = 0xf;
    *(uint8_t*)0x7fff001fedb2 = 0x69;
    *(uint8_t*)0x7fff001fedb1 = 0xa5;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x1812f1fa7: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3036;

    // 0x1812f1fc8: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3049;

    // 0x1812f1fd1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t409;
    *(uint8_t*)0x7fff001feda6 = t410;
    *(uint8_t*)0x7fff001feda5 = t411;
    *(uint8_t*)0x7fff001feda4 = t412;
    *(uint8_t*)0x7fff001feda3 = t413;
    *(uint8_t*)0x7fff001feda2 = t414;
    *(uint8_t*)0x7fff001feda1 = t415;
    *(uint64_t*)0x7fff001feda0 = v3087;

    // 0x1812f1fdd: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t416;
    *(uint8_t*)0x7fff001fecc6 = t417;
    *(uint8_t*)0x7fff001fecc5 = t418;
    *(uint8_t*)0x7fff001fecc4 = t419;
    *(uint8_t*)0x7fff001fecc3 = t420;
    *(uint8_t*)0x7fff001fecc2 = t421;
    *(uint8_t*)0x7fff001fecc1 = t422;
    *(uint64_t*)0x7fff001fecc0 = v3100;

    // 0x1812f1fe9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v3113;

    // 0x1812f1ff5: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t423;
    *(uint8_t*)0x7fff001fecce = t424;
    *(uint8_t*)0x7fff001feccd = t425;
    *(uint8_t*)0x7fff001feccc = t426;
    *(uint8_t*)0x7fff001feccb = t427;
    *(uint8_t*)0x7fff001fecca = t428;
    *(uint8_t*)0x7fff001fecc9 = t429;
    *(uint64_t*)0x7fff001fecc8 = v3126;

    // 0x1812f2004: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v3139;

    // 0x1812f2010: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
    *(uint64_t*)0x7fff001fed88 = v3152;

    // 0x1812f2027: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3167;

    // 0x1812f2033: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t444;
    *(uint8_t*)0x7fff001fed76 = t445;
    *(uint8_t*)0x7fff001fed75 = t446;
    *(uint8_t*)0x7fff001fed74 = t447;
    *(uint8_t*)0x7fff001fed73 = t448;
    *(uint8_t*)0x7fff001fed72 = t449;
    *(uint8_t*)0x7fff001fed71 = t450;
    *(uint64_t*)0x7fff001fed70 = v3180;

    // 0x1812f2042: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t451;
    *(uint8_t*)0x7fff001fed86 = t452;
    *(uint8_t*)0x7fff001fed85 = t453;
    *(uint8_t*)0x7fff001fed84 = t454;
    *(uint8_t*)0x7fff001fed83 = t455;
    *(uint8_t*)0x7fff001fed82 = t456;
    *(uint8_t*)0x7fff001fed81 = t457;
    *(uint64_t*)0x7fff001fed80 = v3193;

    // 0x1812f2051: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t458;
    *(uint8_t*)0x7fff001fecde = t459;
    *(uint8_t*)0x7fff001fecdd = t460;
    *(uint8_t*)0x7fff001fecdc = t461;
    *(uint8_t*)0x7fff001fecdb = t462;
    *(uint8_t*)0x7fff001fecda = t463;
    *(uint8_t*)0x7fff001fecd9 = t464;
    *(uint64_t*)0x7fff001fecd8 = v3206;

    // 0x1812f2060: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3219;

    // 0x1812f206c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t465;
    *(uint8_t*)0x7fff001fece6 = t466;
    *(uint8_t*)0x7fff001fece5 = t467;
    *(uint8_t*)0x7fff001fece4 = t468;
    *(uint8_t*)0x7fff001fece3 = t469;
    *(uint8_t*)0x7fff001fece2 = t470;
    *(uint8_t*)0x7fff001fece1 = t471;
    *(uint64_t*)0x7fff001fece0 = v3232;

    // 0x1812f2077: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3245;

    // 0x1812f2083: mov eax, r13d
    *(bytes<0>*)<sym> = t472;

    // 0x1812f2086: or eax, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1812f2088: mov edx, r13d
    *(bytes<0>*)<sym> = t472;

    // 0x1812f208b: sub edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1812f2093: add edx, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1812f2098: and edx, 0xe799261
    *(bytes<0>*)<sym> = t476;

    // 0x1812f20a1: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3311;

    // 0x1812f20a5: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1812f20af: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3335;

    // 0x1812f20b3: lea edx, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t477;

    // 0x1812f20b6: neg eax
    *(bytes<0>*)<sym> = t478;

    // 0x1812f20b8: lea r9d, [rax + r13]
    *(bytes<0>*)<sym> = t479;

    // 0x1812f20bc: add r9d, 0x1e79925f
    *(bytes<0>*)<sym> = t480;

    // 0x1812f20c6: sub r9d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1812f20d0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3396;

    // 0x1812f20d4: mov esi, r13d
    *(bytes<0>*)<sym> = t472;

    // 0x1812f20d7: and esi, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x1812f20da: and r8d, r14d
    *(bytes<0>*)<sym> = t483;

    // 0x1812f20dd: and r11d, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x1812f20e0: and r9d, r14d
    *(bytes<0>*)<sym> = t485;

    // 0x1812f20ea: mov edx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1812f20ef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v3448;

    // 0x1812f20f3: and edx, r14d
    *(bytes<0>*)<sym> = t494;

    // 0x1812f20f6: add ecx, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x1812f20f9: and ecx, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x1812f20fe: cmp esi, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1812f2105: cmp r8d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1812f210c: add edi, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1812f210e: sub edi, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1812f2113: and r12d, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x1812f2116: cmp r11d, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x1812f211c: adc r15d, 0x8b54ca3
    *(bytes<0>*)<sym> = t503;

    // 0x1812f2123: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t504;

    // 0x1812f2127: lea r10d, [r8 + rdi*2]
    *(bytes<0>*)<sym> = t505;

    // 0x1812f212b: and r10d, 0x116a9947
    *(bytes<0>*)<sym> = t506;

    // 0x1812f2134: cmp r9d, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x1812f213d: sub r15d, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x1812f2140: sub r15d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1812f214d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t510;
    *(uint8_t*)0x7fff001fedee = t511;
    *(uint8_t*)0x7fff001feded = t512;
    *(uint8_t*)0x7fff001fedec = t513;
    *(uint8_t*)0x7fff001fedeb = t514;
    *(uint8_t*)0x7fff001fedea = t515;
    *(uint8_t*)0x7fff001fede9 = t516;
    *(uint64_t*)0x7fff001fede8 = v3642;

    // 0x1812f2151: and r8d, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x1812f2154: and r11d, r14d
    *(bytes<0>*)<sym> = t518;

    // 0x1812f215e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t519;
    *(uint8_t*)0x7fff001fee2e = t520;
    *(uint8_t*)0x7fff001fee2d = t521;
    *(uint8_t*)0x7fff001fee2c = t522;
    *(uint8_t*)0x7fff001fee2b = t523;
    *(uint8_t*)0x7fff001fee2a = t524;
    *(uint8_t*)0x7fff001fee29 = t525;
    *(uint64_t*)0x7fff001fee28 = v3678;

    // 0x1812f2166: lea edi, [rax + r15]
    *(bytes<0>*)<sym> = t526;

    // 0x1812f216a: dec edi
    *(bytes<0>*)<sym> = t527;

    // 0x1812f216c: and edi, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x1812f216f: cmp edx, edi
    *(bytes<0>*)<sym> = t529;

    // 0x1812f2178: cmp r12d, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1812f2184: lea edx, [rax + rax]
    *(bytes<0>*)<sym> = t531;

    // 0x1812f218a: add r10d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x1812f218d: neg r10d
    *(bytes<0>*)<sym> = t533;

    // 0x1812f2190: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t534;

    // 0x1812f219e: cmp r11d, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1812f21ab: cmp r8d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x1812f21b5: movzx eax, al
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x1812f21cf: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t539;
    *(uint8_t*)0x7fff001fedc6 = t540;
    *(uint8_t*)0x7fff001fedc5 = t541;
    *(uint8_t*)0x7fff001fedc4 = t542;
    *(uint8_t*)0x7fff001fedc3 = t543;
    *(uint8_t*)0x7fff001fedc2 = t544;
    *(uint8_t*)0x7fff001fedc1 = t545;
    *(uint64_t*)0x7fff001fedc0 = v3887;

    // 0x1812f21e9: mov eax, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1812f21ec: and eax, r13d
    *(bytes<0>*)<sym> = t547;

    // 0x1812f21f3: lea edx, [r8 + rax*2]
    *(bytes<0>*)<sym> = t548;

    // 0x1812f21f7: lea ecx, [r9 + r13]
    *(bytes<0>*)<sym> = t549;

    // 0x1812f21fb: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t550;
    *(uint8_t*)0x7fff001fedce = t551;
    *(uint8_t*)0x7fff001fedcd = t552;
    *(uint8_t*)0x7fff001fedcc = t553;
    *(uint8_t*)0x7fff001fedcb = t554;
    *(uint8_t*)0x7fff001fedca = t555;
    *(uint8_t*)0x7fff001fedc9 = t556;
    *(uint64_t*)0x7fff001fedc8 = v3165;

    // 0x1812f2201: sub ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x1812f2205: and edx, 0xe34c603
    *(bytes<0>*)<sym> = t558;

    // 0x1812f220b: lea edx, [r8 + rdx*2]
    *(bytes<0>*)<sym> = t559;

    // 0x1812f221d: and edi, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x1812f222d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t561;
    *(uint8_t*)0x7fff001fee1e = t562;
    *(uint8_t*)0x7fff001fee1d = t563;
    *(uint8_t*)0x7fff001fee1c = t564;
    *(uint8_t*)0x7fff001fee1b = t565;
    *(uint8_t*)0x7fff001fee1a = t566;
    *(uint8_t*)0x7fff001fee19 = t567;
    *(uint64_t*)0x7fff001fee18 = v3997;

    // 0x1812f2231: mov ebx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1812f2234: and ebx, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x1812f2237: and eax, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x1812f223a: neg edx
    *(bytes<0>*)<sym> = t570;

    // 0x1812f223c: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t571;

    // 0x1812f2240: add r11d, 0x1e34c603
    *(bytes<0>*)<sym> = t572;

    // 0x1812f2247: lea r8d, [rcx + 0x1e34c603]
    *(bytes<0>*)<sym> = t573;

    // 0x1812f2250: and edx, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1812f2253: and r8d, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x1812f2256: and r11d, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x1812f2260: mov r12d, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1812f2263: and r12d, r14d
    *(bytes<0>*)<sym> = t578;

    // 0x1812f2266: add r10d, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x1812f226c: cmp ebx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1812f2272: add r10d, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x1812f2278: and ebx, r14d
    *(bytes<0>*)<sym> = t582;

    // 0x1812f227b: sub r10d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x1812f2280: cmp edx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1812f2286: sub r10d, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1812f228c: and eax, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x1812f228f: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t587;
    *(uint8_t*)0x7fff001fedba = t588;
    *(uint8_t*)0x7fff001fedb9 = t589;
    *(uint32_t*)0x7fff001fedb8 = v4186;

    // 0x1812f2292: cmp r8d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1812f2298: adc r15d, 0x7dfb839
    *(bytes<0>*)<sym> = t591;

    // 0x1812f229f: shr edx, 0x1c
    *(bytes<0>*)<sym> = t592;

    // 0x1812f22a2: lea edx, [rdx + r10*2]
    *(bytes<0>*)<sym> = t593;

    // 0x1812f22a6: and edx, 0xfbf7073
    *(bytes<0>*)<sym> = t594;

    // 0x1812f22ae: cmp r11d, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x1812f22b7: sub r15d, edx
    *(bytes<0>*)<sym> = t596;

    // 0x1812f22ba: sub r15d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1812f22de: and eax, r9d
    *(bytes<0>*)<sym> = t598;

    // 0x1812f22e4: and r10d, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x1812f22e7: and r8d, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x1812f22ea: cmp r12d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x1812f22f1: lea eax, [r13 + rax]
    *(bytes<0>*)<sym> = t602;

    // 0x1812f22fa: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t603;

    // 0x1812f230f: cmp r9d, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x1812f2315: add edi, esi
    *(bytes<0>*)<sym> = t605;

    // 0x1812f2317: neg edi
    *(bytes<0>*)<sym> = t606;

    // 0x1812f2319: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t607;

    // 0x1812f232b: lea eax, [r13*2]
    *(bytes<0>*)<sym> = t608;

    // 0x1812f2335: cmp r8d, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x1812f233b: add edx, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1812f233d: neg edx
    *(bytes<0>*)<sym> = t611;

    // 0x1812f233f: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t612;

    // 0x1812f234e: cmp r10d, r9d
    *(bytes<0>*)<sym> = t613;

    // 0x1812f235c: movzx eax, r13b
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1812f2394: imul edx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1812f239f: imul r11d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x1812f23a3: add r11d, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1812f23ca: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfad766cd0d887d45;

    // 0x1812f23d1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4688;

    // 0x1812f23e2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfad766cd0d887d46;

    // 0x1812f2432: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1812f244a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f244d: mov r9d, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x1812f2450: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v4843;

    // 0x1812f2458: mov qword ptr [rbx + r15], r9
    *(uint8_t*)0x7fff001fed67 = t620;
    *(uint8_t*)0x7fff001fed66 = t621;
    *(uint8_t*)0x7fff001fed65 = t622;
    *(uint8_t*)0x7fff001fed64 = t623;
    *(uint8_t*)0x7fff001fed63 = t624;
    *(uint8_t*)0x7fff001fed62 = t625;
    *(uint8_t*)0x7fff001fed61 = t626;
    *(uint64_t*)0x7fff001fed60 = v4843;

    // 0x1812f24e2: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x18032099f = t627;
    *(uint8_t*)0x18032099e = t628;
    *(uint8_t*)0x18032099d = t629;
    *(uint8_t*)0x18032099c = t630;
    *(uint8_t*)0x18032099b = t631;
    *(uint8_t*)0x18032099a = t632;
    *(uint8_t*)0x180320999 = t633;
    *(uint64_t*)0x180320998 = v5044;

    // 0x1812f251a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5114;

    // 0x1812f2580: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5229;

    // 0x1812f26ac: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x4;
    *(uint8_t*)0x7fff001fecee = 0x35;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xb8;
    *(uint8_t*)0x7fff001feceb = 0x16;
    *(uint8_t*)0x7fff001fecea = 0x7a;
    *(uint8_t*)0x7fff001fece9 = 0xf9;
    *(uint64_t*)0x7fff001fece8 = v5556;

    // 0x1812f26c0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xfc;
    *(uint8_t*)0x7fff001fede6 = 0xa0;
    *(uint8_t*)0x7fff001fede5 = 0x14;
    *(uint8_t*)0x7fff001fede4 = 0x96;
    *(uint8_t*)0x7fff001fede3 = 0x93;
    *(uint8_t*)0x7fff001fede2 = 0xcf;
    *(uint8_t*)0x7fff001fede1 = 0x61;
    *(uint64_t*)0x7fff001fede0 = v5578;

    // 0x1812f26c7: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t634;
    *(uint8_t*)0x7fff001fedfe = t635;
    *(uint8_t*)0x7fff001fedfd = t636;
    *(uint8_t*)0x7fff001fedfc = t637;
    *(uint8_t*)0x7fff001fedfb = t638;
    *(uint8_t*)0x7fff001fedfa = t639;
    *(uint8_t*)0x7fff001fedf9 = t640;
    *(uint64_t*)0x7fff001fedf8 = v5597;

    // 0x1812f270f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7c783e8d7f175eee;

    // 0x1812f2749: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5753;

    // 0x1812f2818: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6000;

    // 0x1812f2865: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6090;

    // 0x1812f2876: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t641;
    *(uint8_t*)0x7fff001fecf6 = t642;
    *(uint8_t*)0x7fff001fecf5 = t643;
    *(uint8_t*)0x7fff001fecf4 = t644;
    *(uint8_t*)0x7fff001fecf3 = t645;
    *(uint8_t*)0x7fff001fecf2 = t646;
    *(uint8_t*)0x7fff001fecf1 = t647;
    *(uint64_t*)0x7fff001fecf0 = v6119;

    // 0x1812f29a5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6463;

    // 0x1812f29e1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6536;

    // 0x1812f29ef: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t648;
    *(uint8_t*)0x7fff001fecfe = t649;
    *(uint8_t*)0x7fff001fecfd = t650;
    *(uint8_t*)0x7fff001fecfc = t651;
    *(uint8_t*)0x7fff001fecfb = t652;
    *(uint8_t*)0x7fff001fecfa = t653;
    *(uint8_t*)0x7fff001fecf9 = t654;
    *(uint64_t*)0x7fff001fecf8 = v6565;

    // 0x1812f2adb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6835;

    // 0x1812f2b2d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe1d4a95e070df805;

    // 0x1812f2b42: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t655;
    *(uint8_t*)0x7fff001fed26 = t656;
    *(uint8_t*)0x7fff001fed25 = t657;
    *(uint8_t*)0x7fff001fed24 = t658;
    *(uint8_t*)0x7fff001fed23 = t624;
    *(uint8_t*)0x7fff001fed22 = t625;
    *(uint8_t*)0x7fff001fed21 = t626;
    *(uint64_t*)0x7fff001fed20 = v6949;

    // 0x1812f2b57: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t659;
    *(uint8_t*)0x7fff001fed1e = t660;
    *(uint8_t*)0x7fff001fed1d = t661;
    *(uint8_t*)0x7fff001fed1c = t662;
    *(uint8_t*)0x7fff001fed1b = t624;
    *(uint8_t*)0x7fff001fed1a = t625;
    *(uint8_t*)0x7fff001fed19 = t626;
    *(uint64_t*)0x7fff001fed18 = v6964;

    // 0x1812f2bcb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x39;
    *(uint8_t*)0x7fff001fee0e = 0xe8;
    *(uint8_t*)0x7fff001fee0d = 0x12;
    *(uint8_t*)0x7fff001fee0c = 0xfb;
    *(uint8_t*)0x7fff001fee0b = 0xe8;
    *(uint8_t*)0x7fff001fee0a = 0xbd;
    *(uint8_t*)0x7fff001fee09 = 0x60;
    *(uint64_t*)0x7fff001fee08 = v7116;

    // 0x1812f2bf6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7153;

    // 0x1812f2c18: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7188;

    // 0x1812f2c3a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7223;

    // 0x1812f2c59: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7258;

    // 0x1812f2c7b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7293;

    // 0x1812f2c96: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7326;

    // 0x1812f2ca3: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7341;

    // 0x1812f2ced: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7422;

    // 0x1812f2d0e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t663;
    *(uint8_t*)0x7fff001fee26 = t664;
    *(uint8_t*)0x7fff001fee25 = t665;
    *(uint8_t*)0x7fff001fee24 = t666;
    *(uint8_t*)0x7fff001fee23 = t667;
    *(uint8_t*)0x7fff001fee22 = t668;
    *(uint8_t*)0x7fff001fee21 = t669;
    *(uint64_t*)0x7fff001fee20 = v7483;

    // 0x1812f2db6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7651;

    // 0x1812f2e09: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0xe8;
    *(uint8_t*)0x7fff001fee45 = 0x12;
    *(uint8_t*)0x7fff001fee44 = 0xfb;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0x60;
    *(uint64_t*)0x7fff001fee40 = v7768;

    // 0x1812f2e0c: mov qword ptr [r11 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t670;
    *(uint8_t*)0x7fff001fee7e = t671;
    *(uint8_t*)0x7fff001fee7d = t672;
    *(uint8_t*)0x7fff001fee7c = t673;
    *(uint8_t*)0x7fff001fee7b = t674;
    *(uint8_t*)0x7fff001fee7a = t675;
    *(uint8_t*)0x7fff001fee79 = t676;
    *(uint64_t*)0x7fff001fee78 = v7758;

    // 0x1812f2e2b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7818;

    // 0x1812f2e3c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t677;
    *(uint8_t*)0x7fff001fedce = t678;
    *(uint8_t*)0x7fff001fedcd = t679;
    *(uint8_t*)0x7fff001fedcc = t680;
    *(uint8_t*)0x7fff001fedcb = t681;
    *(uint8_t*)0x7fff001fedca = t682;
    *(uint8_t*)0x7fff001fedc9 = t683;
    *(uint64_t*)0x7fff001fedc8 = v7842;

    // 0x1812f2e6b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7902;

    // 0x1812f2ecf: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t684;
    *(uint8_t*)0x7fff001feebe = t685;
    *(uint8_t*)0x7fff001feebd = t686;
    *(uint8_t*)0x7fff001feebc = t687;
    *(uint8_t*)0x7fff001feebb = t688;
    *(uint8_t*)0x7fff001feeba = t689;
    *(uint8_t*)0x7fff001feeb9 = t690;
    *(uint64_t*)0x7fff001feeb8 = v8049;

    // 0x1812f2f08: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8129;

    // 0x1812f2f18: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8154;

    // 0x1812f2f77: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v8265;

    // 0x1812f2fa6: mov qword ptr [r11 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t691;
    *(uint8_t*)0x7fff001feee6 = t692;
    *(uint8_t*)0x7fff001feee5 = t693;
    *(uint8_t*)0x7fff001feee4 = t694;
    *(uint8_t*)0x7fff001feee3 = t695;
    *(uint8_t*)0x7fff001feee2 = t696;
    *(uint8_t*)0x7fff001feee1 = t697;
    *(uint64_t*)0x7fff001feee0 = v8338;

    // 0x1812f2fb1: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t698;
    *(uint8_t*)0x7fff001feefe = t699;
    *(uint8_t*)0x7fff001feefd = t700;
    *(uint8_t*)0x7fff001feefc = t701;
    *(uint8_t*)0x7fff001feefb = t702;
    *(uint8_t*)0x7fff001feefa = t703;
    *(uint8_t*)0x7fff001feef9 = t704;
    *(uint64_t*)0x7fff001feef8 = v8357;

    // 0x1812f3014: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x3;
    *(uint8_t*)0x7fff001fef0e = 0x5f;
    *(uint8_t*)0x7fff001fef0d = 0xeb;
    *(uint8_t*)0x7fff001fef0c = 0x69;
    *(uint8_t*)0x7fff001fef0b = 0x6c;
    *(uint8_t*)0x7fff001fef0a = 0x30;
    *(uint8_t*)0x7fff001fef09 = 0x9e;
    *(uint64_t*)0x7fff001fef08 = v8480;

    // 0x1812f3055: mov qword ptr [r11 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v8557;

    // 0x1812f3078: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t712;
    *(uint8_t*)0x7fff001fef66 = t713;
    *(uint8_t*)0x7fff001fef65 = t714;
    *(uint8_t*)0x7fff001fef64 = t715;
    *(uint8_t*)0x7fff001fef63 = t716;
    *(uint8_t*)0x7fff001fef62 = t717;
    *(uint8_t*)0x7fff001fef61 = t718;
    *(uint64_t*)0x7fff001fef60 = v8592;

    // 0x1812f30ac: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8661;

    // 0x1812f30b7: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t719;
    *(uint8_t*)0x7fff001fefbe = t720;
    *(uint8_t*)0x7fff001fefbd = t721;
    *(uint8_t*)0x7fff001fefbc = t722;
    *(uint8_t*)0x7fff001fefbb = t723;
    *(uint8_t*)0x7fff001fefba = t724;
    *(uint8_t*)0x7fff001fefb9 = t725;
    *(uint64_t*)0x7fff001fefb8 = v8680;

    // 0x1812f30f3: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t726;
    *(uint8_t*)0x7fff001fefde = t727;
    *(uint8_t*)0x7fff001fefdd = t728;
    *(uint8_t*)0x7fff001fefdc = t729;
    *(uint8_t*)0x7fff001fefdb = t730;
    *(uint8_t*)0x7fff001fefda = t731;
    *(uint8_t*)0x7fff001fefd9 = t732;
    *(uint64_t*)0x7fff001fefd8 = v8731;

    // 0x1812f3104: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8750;

    // 0x1812f3115: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8763;

    // 0x1812f3130: mov qword ptr [r11 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t733;
    *(uint8_t*)0x7fff001feff6 = t734;
    *(uint8_t*)0x7fff001feff5 = t735;
    *(uint8_t*)0x7fff001feff4 = t736;
    *(uint8_t*)0x7fff001feff3 = t737;
    *(uint8_t*)0x7fff001feff2 = t738;
    *(uint8_t*)0x7fff001feff1 = t739;
    *(uint64_t*)0x7fff001feff0 = v8786;

    // 0x1803d89ce: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1803d89d3;

    // 0x1803d89db: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1803d89e0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t740;
    *(uint8_t*)0x7fff001feff6 = t741;
    *(uint8_t*)0x7fff001feff5 = t742;
    *(uint8_t*)0x7fff001feff4 = t743;
    *(uint8_t*)0x7fff001feff3 = t744;
    *(uint8_t*)0x7fff001feff2 = t745;
    *(uint8_t*)0x7fff001feff1 = t746;
    *(uint64_t*)0x7fff001feff0 = v8955;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t747;
    *(uint8_t*)0x7fff001fefee = t748;
    *(uint8_t*)0x7fff001fefed = t749;
    *(uint8_t*)0x7fff001fefec = t750;
    *(uint8_t*)0x7fff001fefeb = t751;
    *(uint8_t*)0x7fff001fefea = t752;
    *(uint8_t*)0x7fff001fefe9 = t753;
    *(uint64_t*)0x7fff001fefe8 = v8913;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t754;
    *(uint8_t*)0x7fff001fefe6 = t755;
    *(uint8_t*)0x7fff001fefe5 = t756;
    *(uint8_t*)0x7fff001fefe4 = t757;
    *(uint8_t*)0x7fff001fefe3 = t758;
    *(uint8_t*)0x7fff001fefe2 = t759;
    *(uint8_t*)0x7fff001fefe1 = t760;
    *(uint64_t*)0x7fff001fefe0 = v8947;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8941;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t761;
```
