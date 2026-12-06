# Devirtualized pseudocode — chain bdll_1803964cc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803964cc` |
| seed | `0xcefb3ec4af62569` |
| insns_emulated | `3333` |
| expected_insns | `901` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed3948720` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 912 |
| raw mem_writes | 5825 |
| stmts after lifting | 2207 |
| constant-only writes before fold | 1049 |
| constant-only writes after fold  | 1049 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed3948722
```

## CSE common sub-expressions

```
    t1 = (v2794 ^ v2792)
    t2 = (v2796 * v2792)
    t3 = (v2807 >> 0x3c)
    t4 = (v2816 >> 0x20)
    t5 = (v2818 >> (zext<64>(extract<7:0>(v2809)) & 0x3f))
    t6 = (v2825 ^ v2803)
    t7 = (v2834 * v2792)
    t8 = (v2847 ^ v2845)
    t9 = (v2849 * v2845)
   t10 = (v2860 >> 0x3c)
   t11 = (v2869 >> 0x20)
   t12 = (v2871 >> (zext<64>(extract<7:0>(v2862)) & 0x3f))
   t13 = (v2878 ^ v2856)
   t14 = (v2885 * v2845)
   t15 = (v2892 ^ v2841)
   t16 = (v2903 + v2896)
   t17 = (v2915 ^ v2913)
   t18 = (v2917 * v2913)
   t19 = (v2928 >> 0x3c)
   t20 = (v2937 >> 0x20)
   t21 = (v2939 >> (zext<64>(extract<7:0>(v2930)) & 0x3f))
   t22 = (v2946 ^ v2924)
   t23 = (v2953 * v2913)
   t24 = (v2960 ^ v2841)
   t25 = (v2975 ^ v2973)
   t26 = (v2977 * v2973)
   t27 = (v2988 >> 0x3c)
   t28 = (v2997 >> 0x20)
   t29 = (v2999 >> (zext<64>(extract<7:0>(v2990)) & 0x3f))
   t30 = (v2971 ^ v2964)
   t31 = (v3006 ^ v2984)
   t32 = (v3020 * v2973)
   t33 = (v3027 ^ v2841)
   t34 = (v3038 ^ v3031)
   t35 = (v3040 | v3013)
   t36 = concat(0x0, ((v3059 == 1) ? 0x1 : 0x0))
   t37 = (v2790 ^ v3063)
   t38 = (v3065 * v3063)
   t39 = (v3076 >> 0x3c)
   t40 = (v3085 >> 0x20)
   t41 = (v3087 >> (zext<64>(extract<7:0>(v3078)) & 0x3f))
   t42 = (v3094 ^ v3072)
   t43 = (v3103 * v3063)
   t44 = (v3110 ^ v2841)
   t45 = concat(0x0, ((v3129 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3135)
   t47 = (v2905 * v3136)
   t48 = (v3212 ^ v3210)
   t49 = (v3214 * v3210)
   t50 = (v3225 >> 0x3c)
   t51 = (v3234 >> 0x20)
   t52 = (v3236 >> (zext<64>(extract<7:0>(v3227)) & 0x3f))
   t53 = (v3208 - v3154)
   t54 = (v3243 ^ v3221)
   t55 = (v3262 * v3210)
   t56 = (v3275 ^ v3273)
   t57 = (v3277 * v3273)
   t58 = (v3288 >> 0x3c)
   t59 = (v3297 >> 0x20)
   t60 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t61 = (v3306 ^ v3284)
   t62 = (v3313 * v3273)
   t63 = (v3269 ^ v3320)
   t64 = (v3333 ^ v3331)
   t65 = (v3335 * v3331)
   t66 = (v3346 >> 0x3c)
   t67 = (v3355 >> 0x20)
   t68 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t69 = (v3364 ^ v3324)
   t70 = (v3366 ^ v3342)
   t71 = (v3380 * v3331)
   t72 = (v3387 ^ v3320)
   t73 = (v3398 ^ v3391)
   t74 = (v3400 | v3373)
   t75 = concat(extract<63:8>(v3324), ((v3412 == 1) ? 0x1 : 0x0))
   t76 = (v3418 ^ v3416)
   t77 = (v3431 * v3416)
   t78 = (v3442 >> 0x3c)
   t79 = (v3451 >> 0x20)
   t80 = (v3453 >> (zext<64>(extract<7:0>(v3444)) & 0x3f))
   t81 = (v3460 ^ v3438)
   t82 = (v3476 * v3416)
   t83 = (v3483 ^ v3320)
   t84 = concat(0x0, ((v3502 == 1) ? 0x1 : 0x0))
   t85 = (v3532 ^ v3530)
   t86 = (v3534 * v3530)
   t87 = (v3545 >> 0x3c)
   t88 = (v3554 >> 0x20)
   t89 = (v3556 >> (zext<64>(extract<7:0>(v3547)) & 0x3f))
   t90 = (v3563 ^ v3541)
   t91 = (v3570 * v3530)
   t92 = (v3577 ^ v3320)
   t93 = (v3607 - v3599)
   t94 = (v3617 + v3609)
   t95 = (v3667 ^ v3665)
   t96 = (v3669 * v3665)
   t97 = (v3680 >> 0x3c)
   t98 = (v3689 >> 0x20)
   t99 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
  t100 = (v3707 ^ v3705)
  t101 = (v3709 * v3705)
  t102 = (v3720 >> 0x3c)
  t103 = (v3729 >> 0x20)
  t104 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
  t105 = (v3698 ^ v3676)
  t106 = (v3745 * v3665)
  t107 = (v3738 ^ v3716)
  t108 = (v3756 * v3705)
  t109 = (v3752 ^ v3763)
  t110 = (v3774 ^ v3767)
  t111 = (v3785 ^ v3783)
  t112 = (v3787 * v3783)
  t113 = (v3798 >> 0x3c)
  t114 = (v3807 >> 0x20)
  t115 = (v3809 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
  t116 = (v3816 ^ v3794)
  t117 = (v3823 * v3783)
  t118 = (v3830 ^ v3763)
  t119 = (v3841 ^ v3834)
  t120 = (v3843 | v3776)
  t121 = (v3467 ^ v3857)
  t122 = (v3859 * v3857)
  t123 = (v3870 >> 0x3c)
  t124 = (v3879 >> 0x20)
  t125 = (v3881 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
  t126 = (v3888 ^ v3866)
  t127 = (v3895 * v3857)
  t128 = (v3935 ^ v3763)
  t129 = (v3959 ^ v3952)
  t130 = (v3968 - v3657)
  t131 = (v4017 - v4004)
  t132 = (v3961 | v3850)
  t133 = concat(extract<63:8>(v4019), ((v4043 == 0) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v4019), 0x0)
  t135 = (v4075 * v4062)
  t136 = (v4081 >> 0x1e)
  t137 = zext<?>(v4090)
  t138 = zext<?>(v4097)
  t139 = concat(0x0, ((v4114 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4122)
  t141 = concat(extract<63:8>(v4098), ((v4130 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v4134)
  t143 = concat(extract<63:8>(v4135), (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)))
  t144 = zext<?>(v4155)
  t145 = zext<?>(v4182)
  t146 = concat(0x0, ((v4201 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v4209)
  t148 = zext<?>(v4212)
  t149 = zext<?>(v4220)
  t150 = zext<?>(v4229)
  t151 = concat(extract<63:8>(v4098), ((v4243 == 0) ? 0x1 : 0x0))
  t152 = concat(extract<63:8>(v2832), ((v4252 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v4256)
  t154 = concat(extract<63:8>(v4257), (((v4201 == 1) ? 0x1 : 0x0) & ((v4252 == 1) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v4257), ((((v4201 == 1) ? 0x1 : 0x0) & ((v4252 == 1) ? 0x1 : 0x0)) | ((v4243 == 0) ? 0x1 : 0x0)))
  t156 = zext<?>(v4284)
  t157 = zext<?>(v4287)
  t158 = zext<?>(v4303)
  t159 = concat(0x0, ((v4309 == 0) ? 0x1 : 0x0))
  t160 = zext<?>(v4313)
  t161 = zext<?>(v4322)
  t162 = zext<?>(v4331)
  t163 = concat(extract<63:8>(v4257), ((v4337 == 0) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v4077), ((v4337 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v4343)
  t166 = zext<?>(v4351)
  t167 = zext<?>(v4360)
  t168 = zext<?>(v4363)
  t169 = zext<?>(v4371)
  t170 = concat(extract<63:8>(v4372), (((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v4372), ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0)))
  t172 = concat(0x0, (((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v4405)
  t174 = concat(0x0, (((~(v4433) & ~(v4437)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v4441)
  t176 = zext<?>(v4450)
  t177 = zext<?>(v4453)
  t178 = zext<?>(v4462)
  t179 = zext<?>(v4471)
  t180 = zext<?>(v4482)
  t181 = concat(extract<63:8>(v4483), (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v4500)
  t183 = zext<?>(v4520)
  t184 = zext<?>(v4528)
  t185 = concat(extract<63:8>(v4529), ((v4536 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v4483), (((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, ((((~(v4433) & ~(v4437)) == 1) ? 0x1 : 0x0) | (((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v4257), (((((v4201 == 1) ? 0x1 : 0x0) & ((v4252 == 1) ? 0x1 : 0x0)) | ((v4243 == 0) ? 0x1 : 0x0)) - ((((~(v4433) & ~(v4437)) == 1) ? 0x1 : 0x0) | (((~(v4556) & ~(v4560)) == 1) ? 0x1 : 0x0))))
  t191 = zext<?>(v4594)
  t192 = concat(extract<63:8>(v4595), (extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))))
  t193 = concat(extract<63:8>(v4595), ((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))))
  t194 = (v4615 >> 0x3c)
  t195 = concat(extract<63:8>(v4617), (extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))))
  t196 = (v4472 << 0x1e)
  t197 = (v4645 | v4364)
  t198 = (v4659 & v4652)
  t199 = zext<?>(v4669)
  t200 = (v4670 << 0x3c)
  t201 = (v4661 | v4672)
  t202 = (v4688 ^ v4686)
  t203 = (v4690 * v4686)
  t204 = (v4701 >> 0x3c)
  t205 = (v4710 >> 0x20)
  t206 = (v4712 >> (zext<64>(extract<7:0>(v4703)) & 0x3f))
  t207 = (v4728 ^ v4726)
  t208 = (v4730 * v4726)
  t209 = (v4741 >> 0x3c)
  t210 = (v4750 >> 0x20)
  t211 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
  t212 = (v4719 ^ v4697)
  t213 = (v4766 * v4686)
  t214 = (v4759 ^ v4737)
  t215 = (v4777 * v4726)
  t216 = (v4784 ^ v4773)
  t217 = (v4795 ^ v4788)
  t218 = (v4806 ^ v4804)
  t219 = (v4808 * v4804)
  t220 = (v4819 >> 0x3c)
  t221 = (v4828 >> 0x20)
  t222 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
  t223 = (v4837 ^ v4815)
  t224 = (v4844 * v4804)
  t225 = (v4851 ^ v4773)
  t226 = (v4862 ^ v4855)
  t227 = (v4864 | v4797)
  t228 = (v4679 ^ v4878)
  t229 = (v4880 * v4878)
  t230 = (v4891 >> 0x3c)
  t231 = (v4900 >> 0x20)
  t232 = (v4902 >> (zext<64>(extract<7:0>(v4893)) & 0x3f))
  t233 = (v4909 ^ v4887)
  t234 = (v4916 * v4878)
  t235 = (v4923 ^ v4773)
  t236 = (v4934 ^ v4927)
  t237 = zext<?>(v4943)
  t238 = concat(extract<63:8>(v4944), (((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8))
  t239 = concat(extract<63:8>(v4944), ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))
  t240 = (v4960 >> 0x3f)
  t241 = zext<?>(v4969)
  t242 = concat(extract<63:8>(v4970), ((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8))
  t243 = concat(extract<63:8>(v4970), (((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))
  t244 = concat(extract<63:8>(v4962), (extract<7:0>(v4962) ^ (((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t245 = zext<?>(v4993)
  t246 = concat(extract<63:8>(v4994), ((((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t247 = concat(extract<63:8>(v4994), (((((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v4962) ^ (((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))))
  t248 = concat(extract<63:8>(v4994), ((((((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v4962) ^ (((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t249 = (v4936 | v4871)
  t250 = concat(extract<63:8>(v4994), ~(((((((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v4962) ^ (((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))))
  t251 = concat(extract<63:8>(v5017), ((v5022 == 0) ? 0x1 : 0x0))
  t252 = concat(extract<63:8>(v5017), (((v5022 == 0) ? 0x1 : 0x0) & ~(((((((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)) & (extract<7:0>(v4962) ^ (((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))))
  t253 = zext<?>(v5057)
  t254 = (v5427 - v5419)
  t255 = (v5808 - v5915)
  t256 = (v5953 + v5945)
  t257 = (v5915 + v5828)
  t258 = (v5995 + v5987)
  t259 = (v6028 << 0x1e)
  t260 = (v6037 | v6030)
  t261 = concat(extract<63:8>(v4617), ((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) + v4589))
  t262 = (v6056 & v6039)
  t263 = zext<?>(v6066)
  t264 = (v6067 << 0x3c)
  t265 = (v6058 | v6069)
  t266 = (v6221 * v3136)
  t267 = (v6227 + v6223)
  t268 = (v6260 + v6252)
  t269 = (v6287 + v6295)
  t270 = (v6324 + v6316)
  t271 = (v6349 + v6295)
  t272 = (v6365 - v6367)
  t273 = (v6408 * v6410)
  t274 = (v6410 - v6416)
  t275 = (v6438 - v6430)
  t276 = (v6463 * v6083)
  t277 = (v6412 - v6430)
  t278 = concat(extract<63:8>(v6749), 0x68)
  t279 = concat(extract<63:8>(v6749), 0x69)
  t280 = concat(0x0, ((v4043 == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, (((v4043 == 1) ? 0x1 : 0x0) | 0x1))
  t282 = concat(extract<63:8>(v6844), ~(v5056))
  t283 = concat(extract<63:8>(v6844), (~(v5056) | (((v4043 == 1) ? 0x1 : 0x0) | 0x1)))
  t284 = concat(0x0, (0x69 & (~(v5056) | (((v4043 == 1) ? 0x1 : 0x0) | 0x1))))
  t285 = zext<?>(v6863)
  t286 = zext<?>(v6866)
  t287 = (v6881 * v6874)
  t288 = (v6887 + v6883)
  t289 = (v6889 * v2832)
  t290 = (v6912 * v6874)
  t291 = (v6918 + v6914)
  t292 = (v6920 * v2247)
  t293 = (v6943 * v6874)
  t294 = (v6949 + v6945)
  t295 = (v6951 * v6662)
  t296 = (v7023 * v6076)
  t297 = (v7155 + v3581)
  t298 = (v7232 * v3136)
  t299 = (v7234 + v7185)
  t300 = (v7278 + v6649)
  t301 = (v7294 + v7286)
  t302 = (v7530 * v7528)
  t303 = (v7536 >> 0x20)
  t304 = (v7545 >> 0x3c)
  t305 = (v7538 >> (zext<64>(extract<7:0>(v7547)) & 0x3f))
  t306 = (v7554 ^ v7532)
  t307 = (v7565 * v7528)
  t308 = (v7574 ^ v7512)
  t309 = (v7572 * v7578)
  t310 = (v7563 ^ v7512)
  t311 = (v7608 ^ v7604)
  t312 = (v7561 * v7578)
  t313 = (v7520 ^ v7512)
  t314 = (v7626 ^ v7622)
  t315 = (v7518 * v7578)
  t316 = (v7640 ^ v7516)
  t317 = (v7526 * v7578)
  t318 = -(v7651)
  t319 = (v7667 * v7578)
  t320 = -(v7669)
  t321 = (v7685 * v7578)
  t322 = -(v7687)
  t323 = (v7524 * v7578)
  t324 = -(v7703)
  t325 = (v7522 * v7578)
  t326 = (v7723 - v7719)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2048)
  t349 = extract<55:48>(v2048)
  t350 = extract<47:40>(v2048)
  t351 = extract<39:32>(v2048)
  t352 = extract<31:24>(v2048)
  t353 = extract<23:16>(v2048)
  t354 = extract<15:8>(v2048)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2051)
  t377 = extract<55:48>(v2051)
  t378 = extract<47:40>(v2051)
  t379 = extract<39:32>(v2051)
  t380 = extract<31:24>(v2051)
  t381 = extract<23:16>(v2051)
  t382 = extract<15:8>(v2051)
  t383 = extract<63:56>(v2247)
  t384 = extract<55:48>(v2247)
  t385 = extract<47:40>(v2247)
  t386 = extract<39:32>(v2247)
  t387 = extract<31:24>(v2247)
  t388 = extract<23:16>(v2247)
  t389 = extract<15:8>(v2247)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2057)
  t405 = extract<55:48>(v2057)
  t406 = extract<47:40>(v2057)
  t407 = extract<39:32>(v2057)
  t408 = extract<31:24>(v2057)
  t409 = extract<23:16>(v2057)
  t410 = extract<15:8>(v2057)
  t411 = (v3114 - v3121)
  t412 = (extract<31:0>(v3133) & extract<31:0>(v3061))
  t413 = extract<63:56>(v3136)
  t414 = extract<55:48>(v3136)
  t415 = extract<47:40>(v3136)
  t416 = extract<39:32>(v3136)
  t417 = extract<31:24>(v3135)
  t418 = extract<23:16>(v3135)
  t419 = extract<15:8>(v3135)
  t420 = extract<63:56>(v2832)
  t421 = extract<55:48>(v2832)
  t422 = extract<47:40>(v2832)
  t423 = extract<39:32>(v2832)
  t424 = extract<31:24>(v2832)
  t425 = extract<23:16>(v2832)
  t426 = extract<15:8>(v2832)
  t427 = (v3487 - v3494)
  t428 = extract<63:56>(v3581)
  t429 = extract<55:48>(v3581)
  t430 = extract<47:40>(v3581)
  t431 = extract<39:32>(v3581)
  t432 = extract<31:24>(v3581)
  t433 = extract<23:16>(v3581)
  t434 = extract<15:8>(v3581)
  t435 = extract<63:56>(v3657)
  t436 = extract<55:48>(v3657)
  t437 = extract<47:40>(v3657)
  t438 = extract<39:32>(v3657)
  t439 = extract<31:24>(v3657)
  t440 = extract<23:16>(v3657)
  t441 = extract<15:8>(v3657)
  t442 = extract<63:56>(v4004)
  t443 = extract<55:48>(v4004)
  t444 = extract<47:40>(v4004)
  t445 = extract<39:32>(v4004)
  t446 = extract<31:24>(v4004)
  t447 = extract<23:16>(v4004)
  t448 = extract<15:8>(v4004)
  t449 = extract<63:56>(v4019)
  t450 = extract<55:48>(v4019)
  t451 = extract<47:40>(v4019)
  t452 = extract<39:32>(v4019)
  t453 = extract<31:24>(v4019)
  t454 = extract<23:16>(v4019)
  t455 = extract<15:8>(v4019)
  t456 = ((v4043 == 1) ? 0x1 : 0x0)
  t457 = extract<63:56>(v4062)
  t458 = extract<55:48>(v4062)
  t459 = extract<47:40>(v4062)
  t460 = extract<39:32>(v4062)
  t461 = extract<31:24>(v4062)
  t462 = extract<23:16>(v4062)
  t463 = extract<15:8>(v4062)
  t464 = extract<31:0>((0x3f + v4077))
  t465 = (v4090 & 0x3fffffff)
  t466 = (v4097 - 0x3f)
  t467 = extract<31:0>((v4120 + v4083))
  t468 = (v4122 & 0x3fffffff)
  t469 = extract<31:0>(v4120)
  t470 = extract<63:56>(v4135)
  t471 = extract<55:48>(v4135)
  t472 = extract<47:40>(v4135)
  t473 = extract<39:32>(v4135)
  t474 = extract<31:0>((v4077 + v4093))
  t475 = extract<63:56>(v4077)
  t476 = extract<55:48>(v4077)
  t477 = extract<47:40>(v4077)
  t478 = extract<39:32>(v4077)
  t479 = extract<31:24>(v4077)
  t480 = extract<23:16>(v4077)
  t481 = extract<15:8>(v4077)
  t482 = (v4155 & 0x3fffffff)
  t483 = (v4182 - 0x3fffffc0)
  t484 = extract<31:0>((v4207 + v4123))
  t485 = (v4209 - 0x1)
  t486 = (v4122 + extract<31:0>(v4207))
  t487 = (v4212 & 0x3fffffff)
  t488 = (v4229 - 0x3fffffff)
  t489 = (v4220 & 0x3fffffff)
  t490 = extract<31:0>(v4207)
  t491 = extract<63:56>(v4257)
  t492 = extract<55:48>(v4257)
  t493 = extract<47:40>(v4257)
  t494 = extract<39:32>(v4257)
  t495 = extract<31:0>(v4077)
  t496 = -(v4284)
  t497 = (v4287 & 0x3fffffff)
  t498 = (extract<31:0>(v4083) + extract<31:0>(v4311))
  t499 = -(v4313)
  t500 = (v4322 & 0x3fffffff)
  t501 = (v4090 | 0x3fffffc0)
  t502 = (v4155 - v4343)
  t503 = ~(v4343)
  t504 = (v4360 & 0xff)
  t505 = extract<31:0>(v4311)
  t506 = (v4303 - v4363)
  t507 = (v4351 & 0x3fffffff)
  t508 = extract<63:56>(v4406)
  t509 = extract<55:48>(v4406)
  t510 = extract<47:40>(v4406)
  t511 = extract<39:32>(v4406)
  t512 = extract<31:24>(v4405)
  t513 = extract<23:16>(v4405)
  t514 = extract<15:8>(v4405)
  t515 = (v4405 - v4182)
  t516 = (extract<31:0>(v4120) + extract<31:0>(v4207))
  t517 = extract<31:0>(v4403)
  t518 = (v4450 - extract<31:0>(v4439))
  t519 = (v4441 + v4453)
  t520 = (v4462 - extract<31:0>(v4311))
  t521 = (v4471 & 0x3fffffff)
  t522 = (v4331 - v4482)
  t523 = (v4220 - extract<31:0>(v4439))
  t524 = extract<63:56>(v4501)
  t525 = extract<55:48>(v4501)
  t526 = extract<47:40>(v4501)
  t527 = extract<39:32>(v4501)
  t528 = extract<31:24>(v4500)
  t529 = extract<23:16>(v4500)
  t530 = extract<15:8>(v4500)
  t531 = (0x3fffffff & v4500)
  t532 = extract<31:0>((v4501 + v4403))
  t533 = (v4528 & 0x3fffffff)
  t534 = (v4520 - v4229)
  t535 = extract<31:0>((v4573 + v4592))
  t536 = extract<63:56>(v4617)
  t537 = extract<55:48>(v4617)
  t538 = extract<47:40>(v4617)
  t539 = extract<39:32>(v4617)
  t540 = extract<31:24>(v4617)
  t541 = extract<23:16>(v4617)
  t542 = extract<15:8>(v4617)
  t543 = ((extract<7:0>((v4573 + v4592)) - ((((v4309 == 0) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) | ((v4337 == 0) ? 0x1 : 0x0))) + (((((~(v4397) & ~(v4401)) == 1) ? 0x1 : 0x0) & ((v4536 == 1) ? 0x1 : 0x0)) | (((~(v4492) & ~(v4496)) == 1) ? 0x1 : 0x0)))
  t544 = zext<?>(v4668)
  t545 = extract<31:0>(v4605)
  t546 = extract<31:0>(v4632)
  t547 = extract<31:0>(v4979)
  t548 = zext<?>(v5056)
  t549 = extract<31:24>(v5057)
  t550 = extract<23:16>(v5057)
  t551 = extract<15:8>(v5057)
  t552 = extract<63:56>(v6009)
  t553 = extract<55:48>(v6009)
  t554 = extract<47:40>(v6009)
  t555 = extract<39:32>(v6009)
  t556 = extract<31:24>(v6009)
  t557 = extract<23:16>(v6009)
  t558 = extract<15:8>(v6009)
  t559 = ((extract<7:0>(v4617) + (((v4114 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0))) + v4589)
  t560 = zext<?>(v6065)
  t561 = extract<63:56>(v6076)
  t562 = extract<55:48>(v6076)
  t563 = extract<47:40>(v6076)
  t564 = extract<39:32>(v6076)
  t565 = extract<31:24>(v6076)
  t566 = extract<23:16>(v6076)
  t567 = extract<15:8>(v6076)
  t568 = extract<63:56>(v6367)
  t569 = extract<55:48>(v6367)
  t570 = extract<47:40>(v6367)
  t571 = extract<39:32>(v6367)
  t572 = extract<31:24>(v6367)
  t573 = extract<23:16>(v6367)
  t574 = extract<15:8>(v6367)
  t575 = extract<63:56>(v6382)
  t576 = extract<55:48>(v6382)
  t577 = extract<47:40>(v6382)
  t578 = extract<39:32>(v6382)
  t579 = extract<31:24>(v6382)
  t580 = extract<23:16>(v6382)
  t581 = extract<15:8>(v6382)
  t582 = extract<63:56>(v6649)
  t583 = extract<55:48>(v6649)
  t584 = extract<47:40>(v6649)
  t585 = extract<39:32>(v6649)
  t586 = extract<31:24>(v6649)
  t587 = extract<23:16>(v6649)
  t588 = extract<15:8>(v6649)
  t589 = extract<63:56>(v6664)
  t590 = extract<55:48>(v6664)
  t591 = extract<47:40>(v6664)
  t592 = extract<39:32>(v6664)
  t593 = extract<31:24>(v6664)
  t594 = extract<23:16>(v6664)
  t595 = extract<15:8>(v6664)
  t596 = extract<63:56>(v6749)
  t597 = extract<55:48>(v6749)
  t598 = extract<47:40>(v6749)
  t599 = extract<39:32>(v6749)
  t600 = extract<31:24>(v6749)
  t601 = extract<23:16>(v6749)
  t602 = extract<15:8>(v6749)
  t603 = (0x69 & (~(v5056) | (((v4043 == 1) ? 0x1 : 0x0) | 0x1)))
  t604 = zext<?>(v6862)
  t605 = (v6863 & 0x1)
  t606 = extract<63:56>(v6897)
  t607 = extract<55:48>(v6897)
  t608 = extract<47:40>(v6897)
  t609 = extract<39:32>(v6897)
  t610 = extract<31:24>(v6897)
  t611 = extract<23:16>(v6897)
  t612 = extract<15:8>(v6897)
  t613 = extract<63:56>(v6928)
  t614 = extract<55:48>(v6928)
  t615 = extract<47:40>(v6928)
  t616 = extract<39:32>(v6928)
  t617 = extract<31:24>(v6928)
  t618 = extract<23:16>(v6928)
  t619 = extract<15:8>(v6928)
  t620 = extract<63:56>(v6959)
  t621 = extract<55:48>(v6959)
  t622 = extract<47:40>(v6959)
  t623 = extract<39:32>(v6959)
  t624 = extract<31:24>(v6959)
  t625 = extract<23:16>(v6959)
  t626 = extract<15:8>(v6959)
  t627 = extract<63:56>(v7352)
  t628 = extract<55:48>(v7352)
  t629 = extract<47:40>(v7352)
  t630 = extract<39:32>(v7352)
  t631 = extract<31:24>(v7352)
  t632 = extract<23:16>(v7352)
  t633 = extract<15:8>(v7352)
  t634 = extract<63:56>(v7356)
  t635 = extract<55:48>(v7356)
  t636 = extract<47:40>(v7356)
  t637 = extract<39:32>(v7356)
  t638 = extract<31:24>(v7356)
  t639 = extract<23:16>(v7356)
  t640 = extract<15:8>(v7356)
  t641 = extract<63:56>(v7376)
  t642 = extract<55:48>(v7376)
  t643 = extract<47:40>(v7376)
  t644 = extract<39:32>(v7376)
  t645 = extract<31:24>(v7376)
  t646 = extract<23:16>(v7376)
  t647 = extract<15:8>(v7376)
  t648 = extract<63:56>(v7372)
  t649 = extract<55:48>(v7372)
  t650 = extract<47:40>(v7372)
  t651 = extract<39:32>(v7372)
  t652 = extract<31:24>(v7372)
  t653 = extract<23:16>(v7372)
  t654 = extract<15:8>(v7372)
  t655 = extract<63:56>(v7330)
  t656 = extract<55:48>(v7330)
  t657 = extract<47:40>(v7330)
  t658 = extract<39:32>(v7330)
  t659 = extract<31:24>(v7330)
  t660 = extract<23:16>(v7330)
  t661 = extract<15:8>(v7330)
  t662 = extract<63:56>(v7386)
  t663 = extract<55:48>(v7386)
  t664 = extract<47:40>(v7386)
  t665 = extract<39:32>(v7386)
  t666 = extract<31:24>(v7386)
  t667 = extract<23:16>(v7386)
  t668 = extract<15:8>(v7386)
  t669 = extract<63:56>(v7364)
  t670 = extract<55:48>(v7364)
  t671 = extract<47:40>(v7364)
  t672 = extract<39:32>(v7364)
  t673 = extract<31:24>(v7364)
  t674 = extract<23:16>(v7364)
  t675 = extract<15:8>(v7364)
  t676 = extract<63:56>(v7514)
  t677 = extract<55:48>(v7514)
  t678 = extract<47:40>(v7514)
  t679 = extract<39:32>(v7514)
  t680 = extract<31:24>(v7514)
  t681 = extract<23:16>(v7514)
  t682 = extract<15:8>(v7514)
  t683 = extract<7:0>(v7725)
  t684 = (0x2 * extract<7:0>(v7725))
  t685 = (0x3 * extract<7:0>(v7725))
  t686 = (0x4 * extract<7:0>(v7725))
  t687 = (0x5 * extract<7:0>(v7725))
  t688 = (0x6 * extract<7:0>(v7725))
  t689 = (0x7 * extract<7:0>(v7725))
  t690 = (0x8 * extract<7:0>(v7725))
  t691 = (0x9 * extract<7:0>(v7725))
  t692 = (0xa * extract<7:0>(v7725))
  t693 = (0xb * extract<7:0>(v7725))
  t694 = (0xc * extract<7:0>(v7725))
  t695 = (0xd * extract<7:0>(v7725))
  t696 = (0xe * extract<7:0>(v7725))
  t697 = (0xf * extract<7:0>(v7725))
  t698 = (0x10 * extract<7:0>(v7725))
  t699 = (0x11 * extract<7:0>(v7725))
  t700 = (0x12 * extract<7:0>(v7725))
  t701 = (0x13 * extract<7:0>(v7725))
  t702 = (0x14 * extract<7:0>(v7725))
  t703 = (0x15 * extract<7:0>(v7725))
  t704 = (0x16 * extract<7:0>(v7725))
  t705 = (0x17 * extract<7:0>(v7725))
  t706 = (0x18 * extract<7:0>(v7725))
  t707 = (0x19 * extract<7:0>(v7725))
  t708 = (0x1a * extract<7:0>(v7725))
  t709 = (0x1b * extract<7:0>(v7725))
  t710 = (0x1c * extract<7:0>(v7725))
  t711 = (0x1d * extract<7:0>(v7725))
  t712 = (0x1e * extract<7:0>(v7725))
  t713 = (0x1f * extract<7:0>(v7725))
  t714 = (0x20 * extract<7:0>(v7725))
  t715 = (0x21 * extract<7:0>(v7725))
  t716 = (0x22 * extract<7:0>(v7725))
  t717 = (0x23 * extract<7:0>(v7725))
  t718 = (0x24 * extract<7:0>(v7725))
  t719 = (0x25 * extract<7:0>(v7725))
  t720 = (0x26 * extract<7:0>(v7725))
  t721 = (0x27 * extract<7:0>(v7725))
  t722 = (0x28 * extract<7:0>(v7725))
  t723 = (0x29 * extract<7:0>(v7725))
  t724 = (0x2a * extract<7:0>(v7725))
  t725 = (0x2b * extract<7:0>(v7725))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016f8d9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ec3fc5: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180ec3fd7: mov rdi, rdx
    rdi = v2790;

    // 0x180ec3fda: xor rdi, rax
    rdi = t1;

    // 0x180ec3fdd: imul rdi, rax
    rdi = t2;

    // 0x180ec3fe1: mov rcx, rdi
    rcx = v2803;

    // 0x180ec3fe4: shr rcx, 0x3c
    rcx = t3;

    // 0x180ec3fe8: mov rsi, rdi
    rsi = v2803;

    // 0x180ec3feb: shr rsi, 0x20
    rsi = t4;

    // 0x180ec3fef: shr rsi, cl
    rsi = t5;

    // 0x180ec3ff2: mov r14, qword ptr [r12 + 0xc8]
    r14 = v2051;

    // 0x180ec3ffa: xor rsi, rdi
    rsi = t6;

    // 0x180ec3ffd: imul rsi, rax
    rsi = t7;

    // 0x180ec400b: mov rdi, rdx
    rdi = v2790;

    // 0x180ec400e: xor rdi, rax
    rdi = t8;

    // 0x180ec4011: imul rdi, rax
    rdi = t9;

    // 0x180ec4015: mov rcx, rdi
    rcx = v2856;

    // 0x180ec4018: shr rcx, 0x3c
    rcx = t10;

    // 0x180ec401c: mov r8, rdi
    r8 = v2856;

    // 0x180ec401f: shr r8, 0x20
    r8 = t11;

    // 0x180ec4023: shr r8, cl
    r8 = t12;

    // 0x180ec4026: xor r8, rdi
    r8 = t13;

    // 0x180ec4029: imul r8, rax
    r8 = t14;

    // 0x180ec402d: xor r8, rsi
    r8 = t15;

    // 0x180ec403a: add rax, r8
    rax = t16;

    // 0x180ec4047: mov r8, rdx
    r8 = v2790;

    // 0x180ec404a: xor r8, rdi
    r8 = t17;

    // 0x180ec404d: imul r8, rdi
    r8 = t18;

    // 0x180ec4051: mov rcx, r8
    rcx = v2924;

    // 0x180ec4054: shr rcx, 0x3c
    rcx = t19;

    // 0x180ec4058: mov r9, r8
    r9 = v2924;

    // 0x180ec405b: shr r9, 0x20
    r9 = t20;

    // 0x180ec405f: shr r9, cl
    r9 = t21;

    // 0x180ec4062: xor r9, r8
    r9 = t22;

    // 0x180ec4065: imul r9, rdi
    r9 = t23;

    // 0x180ec4069: xor r9, rsi
    r9 = t24;

    // 0x180ec4080: mov r10, rdx
    r10 = v2790;

    // 0x180ec4083: xor r10, rdi
    r10 = t25;

    // 0x180ec4086: imul r10, rdi
    r10 = t26;

    // 0x180ec408a: mov rcx, r10
    rcx = v2984;

    // 0x180ec408d: shr rcx, 0x3c
    rcx = t27;

    // 0x180ec4091: mov r11, r10
    r11 = v2984;

    // 0x180ec4094: shr r11, 0x20
    r11 = t28;

    // 0x180ec4098: shr r11, cl
    r11 = t29;

    // 0x180ec409b: xor r8, r9
    r8 = t30;

    // 0x180ec409e: xor r11, r10
    r11 = t31;

    // 0x180ec40a1: imul r11, rdi
    r11 = t32;

    // 0x180ec40a5: xor r11, rsi
    r11 = t33;

    // 0x180ec40b2: xor rcx, r11
    rcx = t34;

    // 0x180ec40b7: or rcx, r8
    rcx = t35;

    // 0x180ec40ba: sete dil
    rdi = t36;

    // 0x180ec40c8: xor rdx, r8
    rdx = t37;

    // 0x180ec40cb: imul rdx, r8
    rdx = t38;

    // 0x180ec40cf: mov rcx, rdx
    rcx = v3072;

    // 0x180ec40d2: shr rcx, 0x3c
    rcx = t39;

    // 0x180ec40d6: mov r9, rdx
    r9 = v3072;

    // 0x180ec40d9: shr r9, 0x20
    r9 = t40;

    // 0x180ec40dd: shr r9, cl
    r9 = t41;

    // 0x180ec40e0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ec40e8: xor r9, rdx
    r9 = t42;

    // 0x180ec40eb: imul r9, r8
    r9 = t43;

    // 0x180ec40ef: xor r9, rsi
    r9 = t44;

    // 0x180ec4104: sete cl
    rcx = t45;

    // 0x180ec4107: and ecx, edi
    rcx = t46;

    // 0x180ec4111: imul rax, rcx
    rax = t47;

    // 0x180ec4135: mov r9, rcx
    r9 = v3188;

    // 0x180ec4151: mov r8, r14
    r8 = v2832;

    // 0x180ec4154: xor r8, rdi
    r8 = t48;

    // 0x180ec4157: imul r8, rdi
    r8 = t49;

    // 0x180ec415b: mov rcx, r8
    rcx = v3221;

    // 0x180ec415e: shr rcx, 0x3c
    rcx = t50;

    // 0x180ec4162: mov rdx, r8
    rdx = v3221;

    // 0x180ec4165: shr rdx, 0x20
    rdx = t51;

    // 0x180ec4169: shr rdx, cl
    rdx = t52;

    // 0x180ec416c: sub rsi, rax
    rsi = t53;

    // 0x180ec4173: xor rdx, r8
    rdx = t54;

    // 0x180ec4176: imul rdx, rdi
    rdx = t55;

    // 0x180ec4184: mov r9, r14
    r9 = v2832;

    // 0x180ec4187: xor r9, rdi
    r9 = t56;

    // 0x180ec418a: imul r9, rdi
    r9 = t57;

    // 0x180ec418e: mov rcx, r9
    rcx = v3284;

    // 0x180ec4191: shr rcx, 0x3c
    rcx = t58;

    // 0x180ec4195: mov r8, r9
    r8 = v3284;

    // 0x180ec4198: shr r8, 0x20
    r8 = t59;

    // 0x180ec419c: shr r8, cl
    r8 = t60;

    // 0x180ec419f: xor r8, r9
    r8 = t61;

    // 0x180ec41a2: imul r8, rdi
    r8 = t62;

    // 0x180ec41a6: xor rdx, r8
    rdx = t63;

    // 0x180ec41b3: mov r9, r14
    r9 = v2832;

    // 0x180ec41b6: xor r9, rdi
    r9 = t64;

    // 0x180ec41b9: imul r9, rdi
    r9 = t65;

    // 0x180ec41bd: mov rcx, r9
    rcx = v3342;

    // 0x180ec41c0: shr rcx, 0x3c
    rcx = t66;

    // 0x180ec41c4: mov r10, r9
    r10 = v3342;

    // 0x180ec41c7: shr r10, 0x20
    r10 = t67;

    // 0x180ec41d5: shr r10, cl
    r10 = t68;

    // 0x180ec41d8: xor r11, rdx
    r11 = t69;

    // 0x180ec41db: xor r10, r9
    r10 = t70;

    // 0x180ec41de: imul r10, rdi
    r10 = t71;

    // 0x180ec41e2: xor r10, r8
    r10 = t72;

    // 0x180ec41ef: xor rcx, r10
    rcx = t73;

    // 0x180ec41f2: or rcx, r11
    rcx = t74;

    // 0x180ec41f5: sete dl
    rdx = t75;

    // 0x180ec4202: mov r10, r14
    r10 = v2832;

    // 0x180ec420d: xor r10, r9
    r10 = t76;

    // 0x180ec4210: imul r10, r9
    r10 = t77;

    // 0x180ec4214: mov rcx, r10
    rcx = v3438;

    // 0x180ec4217: shr rcx, 0x3c
    rcx = t78;

    // 0x180ec421b: mov r11, r10
    r11 = v3438;

    // 0x180ec421e: shr r11, 0x20
    r11 = t79;

    // 0x180ec4222: shr r11, cl
    r11 = t80;

    // 0x180ec4225: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x180ec422f: xor r11, r10
    r11 = t81;

    // 0x180ec4232: imul r11, r9
    r11 = t82;

    // 0x180ec4236: xor r11, r8
    r11 = t83;

    // 0x180ec424b: sete dl
    rdx = t84;

    // 0x180ec4253: mov r10, rdx
    r10 = v3510;

    // 0x180ec4268: mov r9, r14
    r9 = v2832;

    // 0x180ec426b: xor r9, rdx
    r9 = t85;

    // 0x180ec426e: imul r9, rdx
    r9 = t86;

    // 0x180ec4272: mov rcx, r9
    rcx = v3541;

    // 0x180ec4275: shr rcx, 0x3c
    rcx = t87;

    // 0x180ec4279: mov r11, r9
    r11 = v3541;

    // 0x180ec427c: shr r11, 0x20
    r11 = t88;

    // 0x180ec4280: shr r11, cl
    r11 = t89;

    // 0x180ec4283: xor r11, r9
    r11 = t90;

    // 0x180ec4286: imul r11, rdx
    r11 = t91;

    // 0x180ec428a: xor r11, r8
    r11 = t92;

    // 0x180ec4295: add rsi, rax
    rsi = v3154;

    // 0x180ec4298: mov rax, r11
    rax = v3581;

    // 0x180ec429b: sub rax, rsi
    rax = t93;

    // 0x180ec42a8: add r11, rax
    r11 = t94;

    // 0x180ec42d1: add r11, rsi
    r11 = v3599;

    // 0x180ec42de: mov r8, rdi
    r8 = v3467;

    // 0x180ec42e1: xor r8, rsi
    r8 = t95;

    // 0x180ec42e4: imul r8, rsi
    r8 = t96;

    // 0x180ec42e8: mov rcx, r8
    rcx = v3676;

    // 0x180ec42eb: shr rcx, 0x3c
    rcx = t97;

    // 0x180ec42ef: mov rdx, r8
    rdx = v3676;

    // 0x180ec42f2: shr rdx, 0x20
    rdx = t98;

    // 0x180ec42f6: shr rdx, cl
    rdx = t99;

    // 0x180ec4303: mov r10, rdi
    r10 = v3467;

    // 0x180ec4306: xor r10, r9
    r10 = t100;

    // 0x180ec4309: imul r10, r9
    r10 = t101;

    // 0x180ec430d: mov rcx, r10
    rcx = v3716;

    // 0x180ec4310: shr rcx, 0x3c
    rcx = t102;

    // 0x180ec4314: mov rax, r10
    rax = v3716;

    // 0x180ec4317: shr rax, 0x20
    rax = t103;

    // 0x180ec431b: shr rax, cl
    rax = t104;

    // 0x180ec431e: xor rdx, r8
    rdx = t105;

    // 0x180ec4321: imul rdx, rsi
    rdx = t106;

    // 0x180ec4325: xor rax, r10
    rax = t107;

    // 0x180ec4328: imul rax, r9
    rax = t108;

    // 0x180ec432c: xor rdx, rax
    rdx = t109;

    // 0x180ec4339: xor rsi, rdx
    rsi = t110;

    // 0x180ec4346: mov r8, rdi
    r8 = v3467;

    // 0x180ec4349: xor r8, rdx
    r8 = t111;

    // 0x180ec434c: imul r8, rdx
    r8 = t112;

    // 0x180ec4350: mov rcx, r8
    rcx = v3794;

    // 0x180ec4353: shr rcx, 0x3c
    rcx = t113;

    // 0x180ec4357: mov r9, r8
    r9 = v3794;

    // 0x180ec435a: shr r9, 0x20
    r9 = t114;

    // 0x180ec435e: shr r9, cl
    r9 = t115;

    // 0x180ec4361: xor r9, r8
    r9 = t116;

    // 0x180ec4364: imul r9, rdx
    r9 = t117;

    // 0x180ec4368: xor r9, rax
    r9 = t118;

    // 0x180ec4375: xor rdx, r9
    rdx = t119;

    // 0x180ec4378: or rdx, rsi
    rdx = t120;

    // 0x180ec4385: xor rdi, rsi
    rdi = t121;

    // 0x180ec4388: imul rdi, rsi
    rdi = t122;

    // 0x180ec438c: mov rcx, rdi
    rcx = v3866;

    // 0x180ec438f: shr rcx, 0x3c
    rcx = t123;

    // 0x180ec4393: mov r8, rdi
    r8 = v3866;

    // 0x180ec4396: shr r8, 0x20
    r8 = t124;

    // 0x180ec439a: shr r8, cl
    r8 = t125;

    // 0x180ec439d: xor r8, rdi
    r8 = t126;

    // 0x180ec43b4: imul r8, rsi
    r8 = t127;

    // 0x180ec43c0: xor r8, rax
    r8 = t128;

    // 0x180ec43cd: xor rcx, r8
    rcx = t129;

    // 0x180ec43df: sub rax, r11
    rax = t130;

    // 0x180ec43eb: lea rsi, [r11 + rax]
    rsi = v3657;

    // 0x180ec43fe: sub rax, rsi
    rax = t131;

    // 0x180ec4406: or rcx, rdx
    rcx = t132;

    // 0x180ec4409: setne al
    rax = t133;

    // 0x180ec4411: and al, bl
    rax = t134;

    // 0x180ec4417: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ec442e: imul rax, rcx
    rax = t135;

    // 0x180ec4432: mov r10, rax
    r10 = v4077;

    // 0x180ec4435: shr r10, 0x1e
    r10 = t136;

    // 0x180ec4439: lea r8d, [rax + 0x3f]
    r8 = t137;

    // 0x180ec4443: mov edx, r8d
    rdx = t137;

    // 0x180ec4446: and edx, r9d
    rdx = t138;

    // 0x180ec444e: setb cl
    rcx = t139;

    // 0x180ec4451: lea esi, [rcx + r10]
    rsi = t140;

    // 0x180ec445b: sete dl
    rdx = t141;

    // 0x180ec445e: mov edi, ecx
    rdi = t142;

    // 0x180ec4460: and dil, dl
    rdi = t143;

    // 0x180ec4468: lea edi, [rax + r9]
    rdi = t144;

    // 0x180ec4479: mov r12d, edi
    r12 = t144;

    // 0x180ec447c: and r12d, r9d
    r12 = t145;

    // 0x180ec448a: setb r15b
    r15 = t146;

    // 0x180ec448e: lea r11d, [r15 + rsi]
    r11 = t147;

    // 0x180ec4492: dec r11d
    r11 = t148;

    // 0x180ec4495: add esi, r15d
    rsi = t149;

    // 0x180ec4498: and r11d, r9d
    r11 = t150;

    // 0x180ec449e: setne dl
    rdx = t151;

    // 0x180ec44a7: sete r14b
    r14 = t152;

    // 0x180ec44ab: mov ebp, r15d
    rbp = t153;

    // 0x180ec44ae: and bpl, r14b
    rbp = t154;

    // 0x180ec44b1: or bpl, dl
    rbp = t155;

    // 0x180ec44b9: mov r14d, eax
    r14 = t156;

    // 0x180ec44bc: neg r14d
    r14 = t157;

    // 0x180ec44c1: and r14d, r9d
    r14 = t158;

    // 0x180ec44c4: setne dl
    rdx = t159;

    // 0x180ec44c7: add r10d, edx
    r10 = t160;

    // 0x180ec44ca: neg r10d
    r10 = t161;

    // 0x180ec44cd: and r10d, r9d
    r10 = t162;

    // 0x180ec44d0: setne bpl
    rbp = t163;

    // 0x180ec44d4: sete al
    rax = t164;

    // 0x180ec44d7: or r8d, ebx
    r8 = t165;

    // 0x180ec44da: sub edi, r8d
    rdi = t166;

    // 0x180ec44dd: not r8d
    r8 = t167;

    // 0x180ec44e0: and r8d, r13d
    r8 = t168;

    // 0x180ec44e3: mov r13d, edx
    r13 = t169;

    // 0x180ec44e6: and r13b, al
    r13 = t170;

    // 0x180ec44e9: or r13b, bpl
    r13 = t171;

    // 0x180ec44f1: seta bpl
    rbp = t172;

    // 0x180ec44f5: and edi, r9d
    rdi = t173;

    // 0x180ec4502: seta bl
    rbx = t174;

    // 0x180ec4505: add ecx, r15d
    rcx = t175;

    // 0x180ec4508: mov eax, ebp
    rax = t176;

    // 0x180ec450a: sub eax, ebx
    rax = t177;

    // 0x180ec450c: add ecx, eax
    rcx = t178;

    // 0x180ec450e: sub ecx, edx
    rcx = t179;

    // 0x180ec4510: mov eax, ecx
    rax = t179;

    // 0x180ec4512: and eax, r9d
    rax = t180;

    // 0x180ec4518: seta al
    rax = t181;

    // 0x180ec451b: sub esi, ebx
    rsi = t182;

    // 0x180ec4522: and r9d, esi
    r9 = t183;

    // 0x180ec4525: lea edx, [rsi + rbp]
    rdx = t184;

    // 0x180ec452e: sete dl
    rdx = t185;

    // 0x180ec4531: and bpl, dl
    rbp = t186;

    // 0x180ec4534: or bpl, al
    rbp = t187;

    // 0x180ec453a: seta al
    rax = t188;

    // 0x180ec453d: or bl, al
    rbx = t189;

    // 0x180ec453f: mov rax, qword ptr [rsp + 8]
    rax = v4266;

    // 0x180ec4544: sub al, bl
    rax = t190;

    // 0x180ec454b: mov rdi, qword ptr [rsp + 0x40]
    rdi = v4137;

    // 0x180ec4550: lea edx, [rax + rdi]
    rdx = t191;

    // 0x180ec4553: sub dl, r13b
    rdx = t192;

    // 0x180ec4556: add dl, bpl
    rdx = t193;

    // 0x180ec4559: mov rsi, qword ptr [rsp + 0x28]
    rsi = v4077;

    // 0x180ec455e: mov rax, rsi
    rax = v4613;

    // 0x180ec4561: shr rax, 0x3c
    rax = t194;

    // 0x180ec4565: add al, dil
    rax = t195;

    // 0x180ec4568: mov r14, rax
    r14 = v4624;

    // 0x180ec4570: shl rcx, 0x1e
    rcx = t196;

    // 0x180ec4574: or rcx, r8
    rcx = t197;

    // 0x180ec4581: and rdi, rcx
    rdi = t198;

    // 0x180ec4584: movzx eax, dl
    rax = t199;

    // 0x180ec4587: shl rax, 0x3c
    rax = t200;

    // 0x180ec458b: or rdi, rax
    rdi = t201;

    // 0x180ec4598: mov rax, rdi
    rax = v4679;

    // 0x180ec459b: xor rax, r9
    rax = t202;

    // 0x180ec459e: imul rax, r9
    rax = t203;

    // 0x180ec45a2: mov rcx, rax
    rcx = v4697;

    // 0x180ec45a5: shr rcx, 0x3c
    rcx = t204;

    // 0x180ec45a9: mov r8, rax
    r8 = v4697;

    // 0x180ec45ac: shr r8, 0x20
    r8 = t205;

    // 0x180ec45b0: shr r8, cl
    r8 = t206;

    // 0x180ec45bd: mov r11, rdi
    r11 = v4679;

    // 0x180ec45c0: xor r11, r10
    r11 = t207;

    // 0x180ec45c3: imul r11, r10
    r11 = t208;

    // 0x180ec45c7: mov rcx, r11
    rcx = v4737;

    // 0x180ec45ca: shr rcx, 0x3c
    rcx = t209;

    // 0x180ec45ce: mov rbx, r11
    rbx = v4737;

    // 0x180ec45d1: shr rbx, 0x20
    rbx = t210;

    // 0x180ec45d5: shr rbx, cl
    rbx = t211;

    // 0x180ec45d8: xor r8, rax
    r8 = t212;

    // 0x180ec45db: imul r8, r9
    r8 = t213;

    // 0x180ec45df: xor rbx, r11
    rbx = t214;

    // 0x180ec45e2: imul rbx, r10
    rbx = t215;

    // 0x180ec45e6: xor rbx, r8
    rbx = t216;

    // 0x180ec45f3: xor rax, rbx
    rax = t217;

    // 0x180ec4600: mov r10, rdi
    r10 = v4679;

    // 0x180ec4603: xor r10, r9
    r10 = t218;

    // 0x180ec4606: imul r10, r9
    r10 = t219;

    // 0x180ec460a: mov rcx, r10
    rcx = v4815;

    // 0x180ec460d: shr rcx, 0x3c
    rcx = t220;

    // 0x180ec4611: mov r11, r10
    r11 = v4815;

    // 0x180ec4614: shr r11, 0x20
    r11 = t221;

    // 0x180ec4618: shr r11, cl
    r11 = t222;

    // 0x180ec461b: xor r11, r10
    r11 = t223;

    // 0x180ec461e: imul r11, r9
    r11 = t224;

    // 0x180ec4622: xor r11, r8
    r11 = t225;

    // 0x180ec462f: xor r9, r11
    r9 = t226;

    // 0x180ec4632: or r9, rax
    r9 = t227;

    // 0x180ec463f: xor rdi, rax
    rdi = t228;

    // 0x180ec4642: imul rdi, rax
    rdi = t229;

    // 0x180ec4646: mov rcx, rdi
    rcx = v4887;

    // 0x180ec4649: shr rcx, 0x3c
    rcx = t230;

    // 0x180ec464d: mov r10, rdi
    r10 = v4887;

    // 0x180ec4650: shr r10, 0x20
    r10 = t231;

    // 0x180ec4654: shr r10, cl
    r10 = t232;

    // 0x180ec4657: xor r10, rdi
    r10 = t233;

    // 0x180ec465a: imul r10, rax
    r10 = t234;

    // 0x180ec465e: xor r10, r8
    r10 = t235;

    // 0x180ec466b: xor rax, r10
    rax = t236;

    // 0x180ec466e: mov ecx, edx
    rcx = t237;

    // 0x180ec4670: and cl, 8
    rcx = t238;

    // 0x180ec4673: shr cl, 3
    rcx = t239;

    // 0x180ec4676: mov rdx, rsi
    rdx = v4613;

    // 0x180ec4679: shr rdx, 0x3f
    rdx = t240;

    // 0x180ec467d: mov ebx, r14d
    rbx = t241;

    // 0x180ec4680: and bl, 8
    rbx = t242;

    // 0x180ec4683: shr bl, 3
    rbx = t243;

    // 0x180ec4686: xor dl, bl
    rdx = t244;

    // 0x180ec4688: mov edi, ebx
    rdi = t245;

    // 0x180ec468a: xor dil, cl
    rdi = t246;

    // 0x180ec468d: and dil, dl
    rdi = t247;

    // 0x180ec4690: xor dil, cl
    rdi = t248;

    // 0x180ec4693: or rax, r9
    rax = t249;

    // 0x180ec4696: not dil
    rdi = t250;

    // 0x180ec4699: setne al
    rax = t251;

    // 0x180ec469c: and al, dil
    rax = t252;

    // 0x180ec46a5: movzx ecx, bl
    rcx = t253;

    // 0x180ec46bb: mov r11, qword ptr [rsp + 0x18]
    r11 = v4019;

    // 0x180ec46d5: mov r14, qword ptr [rsp + 0x38]
    r14 = v3101;

    // 0x180ec46e1: mov r13, qword ptr [rsp + 0xc8]
    r13 = v2673;

    // 0x180ec46e9: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2411;

    // 0x180ec46fa: mov rdx, rcx
    rdx = v5127;

    // 0x180ec46fd: mov r10, rcx
    r10 = v5127;

    // 0x180ec4700: xor rdx, rax
    rdx = v5129;

    // 0x180ec4707: mov rcx, rdx
    rcx = v5142;

    // 0x180ec470e: mov rdi, rdx
    rdi = v5142;

    // 0x180ec4725: mov r9, r10
    r9 = v5133;

    // 0x180ec4728: xor r9, r8
    r9 = v5178;

    // 0x180ec472f: mov rcx, r9
    rcx = v5189;

    // 0x180ec4736: mov rdx, r9
    rdx = v5189;

    // 0x180ec4758: mov r8, r10
    r8 = v5133;

    // 0x180ec475b: xor r8, rax
    r8 = v5240;

    // 0x180ec4762: mov rcx, r8
    rcx = v5251;

    // 0x180ec4769: mov r9, r8
    r9 = v5251;

    // 0x180ec47a4: mov r8, r10
    r8 = v5133;

    // 0x180ec47ac: xor r8, rdi
    r8 = v5323;

    // 0x180ec47b3: mov rcx, r8
    rcx = v5345;

    // 0x180ec47ba: mov r9, r8
    r9 = v5345;

    // 0x180ec47e3: mov rax, qword ptr [rsp + 0x10]
    rax = v4004;

    // 0x180ec47e8: add rax, r11
    rax = v5417;

    // 0x180ec47f5: sub r15, rax
    r15 = t254;

    // 0x180ec4806: mov r9, rax
    r9 = v5437;

    // 0x180ec4809: xor r9, r8
    r9 = v5439;

    // 0x180ec4810: mov rcx, r9
    rcx = v5450;

    // 0x180ec4817: mov rdi, r9
    rdi = v5450;

    // 0x180ec481e: shr rdi, cl
    rdi = v5465;

    // 0x180ec482b: mov r11, rax
    r11 = v5437;

    // 0x180ec482e: xor r11, r10
    r11 = v5479;

    // 0x180ec4835: mov rcx, r11
    rcx = v5490;

    // 0x180ec483c: mov rbx, r11
    rbx = v5490;

    // 0x180ec486e: mov r10, rax
    r10 = v5437;

    // 0x180ec4871: xor r10, r9
    r10 = v5557;

    // 0x180ec4878: mov rcx, r10
    rcx = v5568;

    // 0x180ec487f: mov r11, r10
    r11 = v5568;

    // 0x180ec48ab: or rcx, r8
    rcx = v5550;

    // 0x180ec48bb: mov r9, rax
    r9 = v5437;

    // 0x180ec48be: xor r9, r8
    r9 = v5655;

    // 0x180ec48c5: mov rcx, r9
    rcx = v5666;

    // 0x180ec48cc: mov r10, r9
    r10 = v5666;

    // 0x180ec48ff: xor rax, r9
    rax = v5739;

    // 0x180ec4906: mov rcx, rax
    rcx = v5748;

    // 0x180ec490d: mov r8, rax
    r8 = v5748;

    // 0x180ec493c: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x180ec4940: mov rax, rcx
    rax = v5824;

    // 0x180ec4943: mov rbx, rcx
    rbx = v5824;

    // 0x180ec4966: mov r12, qword ptr [rsp + 0x58]
    r12 = v3939;

    // 0x180ec496f: sub rax, rcx
    rax = v5841;

    // 0x180ec4972: mov rbp, rcx
    rbp = v5872;

    // 0x180ec498d: mov rsi, qword ptr [rsp + 0x60]
    rsi = v3657;

    // 0x180ec4992: sub r8, rsi
    r8 = t255;

    // 0x180ec4995: mov r9, qword ptr [rsp + 0x68]
    r9 = v3989;

    // 0x180ec499a: sub r8, r9
    r8 = v5917;

    // 0x180ec499d: mov r11, qword ptr [rsp + 0x18]
    r11 = v5089;

    // 0x180ec49a2: sub r8, r11
    r8 = v5927;

    // 0x180ec49a5: sub r8, r15
    r8 = v5937;

    // 0x180ec49b2: add rcx, r8
    rcx = t256;

    // 0x180ec49b5: add rsi, rbx
    rsi = t257;

    // 0x180ec49b8: add rsi, r9
    rsi = v5963;

    // 0x180ec49bb: add rsi, r11
    rsi = v5971;

    // 0x180ec49be: add rsi, r15
    rsi = v5979;

    // 0x180ec49cb: add r8, rsi
    r8 = t258;

    // 0x180ec49d2: add r8, rcx
    r8 = v5997;

    // 0x180ec49dd: mov rdx, qword ptr [rsp + 0x48]
    rdx = v4501;

    // 0x180ec49e2: shl rdx, 0x1e
    rdx = t259;

    // 0x180ec49e6: mov rcx, qword ptr [rsp + 0x50]
    rcx = v4406;

    // 0x180ec49eb: or rcx, rdx
    rcx = t260;

    // 0x180ec49ee: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4624;

    // 0x180ec49f3: add dl, byte ptr [rsp + 8]
    rdx = t261;

    // 0x180ec4a01: and rsi, rcx
    rsi = t262;

    // 0x180ec4a04: movzx ecx, dl
    rcx = t263;

    // 0x180ec4a07: shl rcx, 0x3c
    rcx = t264;

    // 0x180ec4a0b: or rsi, rcx
    rsi = t265;

    // 0x180ec4a0e: mov r11, rsi
    r11 = v6076;

    // 0x180ec4a23: mov rdx, qword ptr [rsp + 0xd0]
    rdx = v5069;

    // 0x180ec4a37: sub rcx, rbp
    rcx = v6122;

    // 0x180ec4a3a: sub rcx, rdi
    rcx = v6130;

    // 0x180ec4a4a: mov r8, qword ptr [rsp + 0x10]
    r8 = v5624;

    // 0x180ec4a58: sub rax, rdi
    rax = v5907;

    // 0x180ec4a5b: sub rax, rsi
    rax = v6173;

    // 0x180ec4a70: mov rsi, qword ptr [rsp + 0x80]
    rsi = v3510;

    // 0x180ec4a78: mov r15, qword ptr [rsp + 0x78]
    r15 = v3188;

    // 0x180ec4a7d: or rsi, r15
    rsi = v6212;

    // 0x180ec4a8a: imul r9, qword ptr [rsp + 0x88]
    r9 = t266;

    // 0x180ec4a9d: add rax, r9
    rax = t267;

    // 0x180ec4aa9: sub r9, rax
    r9 = v6223;

    // 0x180ec4ab6: add rax, r9
    rax = t268;

    // 0x180ec4ab9: mov r10, r12
    r10 = v5870;

    // 0x180ec4ac5: sub r9, rax
    r9 = v6252;

    // 0x180ec4ad2: lea rdi, [r9 + rax]
    rdi = t269;

    // 0x180ec4adf: mov rbp, rdx
    rbp = v6105;

    // 0x180ec4ae2: sub r9, rdi
    r9 = v6287;

    // 0x180ec4aef: add rdx, r9
    rdx = t270;

    // 0x180ec4afb: sub r9, rdx
    r9 = v6316;

    // 0x180ec4afe: add r9, rax
    r9 = t271;

    // 0x180ec4b01: mov rdx, qword ptr [r13 + 0x78]
    rdx = v2048;

    // 0x180ec4b05: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x180ec4b14: mov r12, r13
    r12 = v5125;

    // 0x180ec4b17: sub rdx, rax
    rdx = t272;

    // 0x180ec4b22: or r15, r10
    r15 = v6270;

    // 0x180ec4b2f: mov rcx, qword ptr [rsp + 0x70]
    rcx = v4062;

    // 0x180ec4b34: imul rdx, rcx
    rdx = t273;

    // 0x180ec4b38: mov r8, qword ptr [r13 + 0x138]
    r8 = v2053;

    // 0x180ec4b3f: sub rcx, r8
    rcx = t274;

    // 0x180ec4b46: add r8, rsi
    r8 = v6416;

    // 0x180ec4b49: mov rax, qword ptr [rsp + 0x28]
    rax = v4077;

    // 0x180ec4b4e: sub rax, r8
    rax = t275;

    // 0x180ec4b64: imul rbx, r11
    rbx = t276;

    // 0x180ec4b74: sub rbx, rax
    rbx = v6465;

    // 0x180ec4b77: mov rdi, r10
    rdi = v6270;

    // 0x180ec4b7e: mov rax, qword ptr [rsp + 0x20]
    rax = v5133;

    // 0x180ec4ba8: add r10, r14
    r10 = v6521;

    // 0x180ec4baf: mov r13, rbp
    r13 = v6314;

    // 0x180ec4bb2: sub r14, r10
    r14 = v6521;

    // 0x180ec4bc3: add rdi, r14
    rdi = v6539;

    // 0x180ec4bc6: mov rax, qword ptr [rsp + 0x10]
    rax = v5624;

    // 0x180ec4bcf: sub rdi, r14
    rdi = v6553;

    // 0x180ec4bd2: mov r11, qword ptr [rsp + 0xa0]
    r11 = v5779;

    // 0x180ec4bde: mov rbp, qword ptr [rsp + 8]
    rbp = v6191;

    // 0x180ec4bf0: or r11, rax
    r11 = v6561;

    // 0x180ec4bf3: mov rax, r15
    rax = v6401;

    // 0x180ec4bf6: or rax, qword ptr [rsp + 0x80]
    rax = v3510;

    // 0x180ec4bfe: or rax, r11
    rax = v6602;

    // 0x180ec4c01: or rax, r13
    rax = v6537;

    // 0x180ec4c0d: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x180ec4c17: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6009;

    // 0x180ec4c23: mov rbp, qword ptr [rsp + 0x98]
    rbp = v6367;

    // 0x180ec4c2b: add rax, rbp
    rax = v6662;

    // 0x180ec4c33: mov rax, qword ptr [rsp + 0x28]
    rax = v6448;

    // 0x180ec4c38: add rsi, rax
    rsi = v6683;

    // 0x180ec4c3b: sub rcx, rsi
    rcx = v6418;

    // 0x180ec4c3e: sub rdx, r8
    rdx = t277;

    // 0x180ec4c41: sub rdx, rax
    rdx = v6701;

    // 0x180ec4c44: add rax, r8
    rax = v6430;

    // 0x180ec4c4b: sub rcx, rdx
    rcx = v6693;

    // 0x180ec4c4e: add rax, rdx
    rax = v6717;

    // 0x180ec4c55: add rax, rcx
    rax = v6737;

    // 0x180ec4c64: mov al, byte ptr [rsp + 6]
    rax = t278;

    // 0x180ec4c68: or al, dl
    rax = t279;

    // 0x180ec4c72: or rcx, r11
    rcx = v6783;

    // 0x180ec4c75: or rcx, r13
    rcx = v6790;

    // 0x180ec4c82: imul rsi, rcx
    rsi = v6804;

    // 0x180ec4ca4: mov cl, byte ptr [rsp + 5]
    rcx = t280;

    // 0x180ec4ca8: or cl, dl
    rcx = t281;

    // 0x180ec4caa: mov edx, dword ptr [rsp + 0x40]
    rdx = t253;

    // 0x180ec4cae: not dl
    rdx = t282;

    // 0x180ec4cb0: or dl, cl
    rdx = t283;

    // 0x180ec4cb2: and al, dl
    rax = t284;

    // 0x180ec4cb4: movzx eax, al
    rax = t285;

    // 0x180ec4cb7: and eax, 1
    rax = t286;

    // 0x180ec4cba: or rax, r11
    rax = v6867;

    // 0x180ec4cc7: imul rcx, rax
    rcx = t287;

    // 0x180ec4cd5: add rsi, rcx
    rsi = t288;

    // 0x180ec4cd8: imul rsi, qword ptr [rsp + 0xd8]
    rsi = t289;

    // 0x180ec4cf3: imul rcx, rax
    rcx = t290;

    // 0x180ec4d01: add rsi, rcx
    rsi = t291;

    // 0x180ec4d04: imul rsi, qword ptr [r12 + 0xf0]
    rsi = t292;

    // 0x180ec4d1f: imul rcx, rax
    rcx = t293;

    // 0x180ec4d2d: add rax, rcx
    rax = t294;

    // 0x180ec4d30: imul rax, rbp
    rax = t295;

    // 0x180ec4d4c: add rax, qword ptr [rsp + 0x20]
    rax = v5133;

    // 0x180ec4d51: add rax, r10
    rax = v6533;

    // 0x180ec4d54: add rax, r14
    rax = v6563;

    // 0x180ec4d57: add rdi, rax
    rdi = v6996;

    // 0x180ec4d6c: imul rax, qword ptr [rsp + 0x30]
    rax = t296;

    // 0x180ec4d72: mov rcx, qword ptr [rsp + 0x78]
    rcx = v6469;

    // 0x180ec4d77: sub rax, rcx
    rax = v7025;

    // 0x180ec4d7a: sub rax, rbx
    rax = v7031;

    // 0x180ec4d81: add rax, rbx
    rax = v6492;

    // 0x180ec4d84: add rcx, rax
    rcx = v7051;

    // 0x180ec4d8e: add rax, rcx
    rax = v7059;

    // 0x180ec4d99: mov rax, qword ptr [rsp + 0xb0]
    rax = v5872;

    // 0x180ec4da1: add rax, qword ptr [rsp + 0xb8]
    rax = v5817;

    // 0x180ec4da9: add rax, qword ptr [rsp + 0x18]
    rax = v7100;

    // 0x180ec4dae: add rax, qword ptr [rsp + 0x68]
    rax = v7108;

    // 0x180ec4db3: mov rcx, rax
    rcx = v7116;

    // 0x180ec4dc3: add rax, qword ptr [rsp + 8]
    rax = v7128;

    // 0x180ec4dda: add rax, qword ptr [rsp + 0xe0]
    rax = t297;

    // 0x180ec4df2: sub rcx, rax
    rcx = v7169;

    // 0x180ec4dfb: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v5824;

    // 0x180ec4e03: mov rsi, qword ptr [rsp + 0x58]
    rsi = v6636;

    // 0x180ec4e0b: add rdx, rax
    rdx = v7187;

    // 0x180ec4e1b: add rax, rcx
    rax = v7205;

    // 0x180ec4e30: imul rax, qword ptr [rsp + 0x88]
    rax = t298;

    // 0x180ec4e39: add rax, rsi
    rax = t299;

    // 0x180ec4e3c: add rax, qword ptr [rsp + 0x60]
    rax = v7238;

    // 0x180ec4e41: add rax, qword ptr [rsp + 0x50]
    rax = v7246;

    // 0x180ec4e46: add rax, qword ptr [rsp + 0x48]
    rax = v7254;

    // 0x180ec4e4b: add rax, qword ptr [rsp + 0x38]
    rax = v7262;

    // 0x180ec4e50: add rax, r9
    rax = v7270;

    // 0x180ec4e53: add rax, r15
    rax = t300;

    // 0x180ec4e60: add rcx, rax
    rcx = t301;

    // 0x180ec4e6a: pop rbp
    rbp = v2057;

    // 0x1803d3142: mov rsp, r12
    rsp = v6380;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6664;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6749;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6820;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6897;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6928;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6959;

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
    rax = v7004;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7079;

    // 0x180185c29: mov r15, rdx
    r15 = v7346;

    // 0x180185c2c: mov r8, rcx
    r8 = v7344;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7512;

    // 0x180185c78: imul rax, rdx
    rax = t302;

    // 0x180185c7c: mov rbp, rax
    rbp = v7532;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t303;

    // 0x180185c83: mov rcx, rax
    rcx = v7532;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t304;

    // 0x180185c8a: shr rbp, cl
    rbp = t305;

    // 0x180185ca1: xor rbp, rax
    rbp = t306;

    // 0x180185cae: imul rbp, rdx
    rbp = t307;

    // 0x180185cb2: xor rbp, r15
    rbp = t308;

    // 0x180185e2a: imul rax, rbp
    rax = t309;

    // 0x180185e2e: xor r14, r15
    r14 = t310;

    // 0x180185e31: xor r14, rax
    r14 = t311;

    // 0x180185e34: imul rsi, rbp
    rsi = t312;

    // 0x180185e38: xor rbx, r15
    rbx = t313;

    // 0x180185e3b: xor rbx, rsi
    rbx = t314;

    // 0x180185e3e: imul rdi, rbp
    rdi = t315;

    // 0x180185e42: xor rdi, r10
    rdi = t316;

    // 0x180185e45: imul r12, rbp
    r12 = t317;

    // 0x180185e50: neg r12
    r12 = t318;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t319;

    // 0x180185e6c: neg rax
    rax = t320;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t321;

    // 0x180185e88: neg rax
    rax = t322;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t323;

    // 0x180185e9a: neg r13
    r13 = t324;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t325;

    // 0x180185eac: sub rax, r9
    rax = t326;

    // 0x180185eaf: mov r8, r14
    r8 = v7615;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee7f = t334;
    *(uint8_t*)0x7fff001fee7e = t335;
    *(uint8_t*)0x7fff001fee7d = t336;
    *(uint8_t*)0x7fff001fee7c = t337;
    *(uint8_t*)0x7fff001fee7b = t338;
    *(uint8_t*)0x7fff001fee7a = t339;
    *(uint8_t*)0x7fff001fee79 = t340;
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
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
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
    *(uint8_t*)0x7fff001feebf = t348;
    *(uint8_t*)0x7fff001feebe = t349;
    *(uint8_t*)0x7fff001feebd = t350;
    *(uint8_t*)0x7fff001feebc = t351;
    *(uint8_t*)0x7fff001feebb = t352;
    *(uint8_t*)0x7fff001feeba = t353;
    *(uint8_t*)0x7fff001feeb9 = t354;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t355;
    *(uint8_t*)0x7fff001feec6 = t356;
    *(uint8_t*)0x7fff001feec5 = t357;
    *(uint8_t*)0x7fff001feec4 = t358;
    *(uint8_t*)0x7fff001feec3 = t359;
    *(uint8_t*)0x7fff001feec2 = t360;
    *(uint8_t*)0x7fff001feec1 = t361;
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
    *(uint8_t*)0x7fff001feee7 = t362;
    *(uint8_t*)0x7fff001feee6 = t363;
    *(uint8_t*)0x7fff001feee5 = t364;
    *(uint8_t*)0x7fff001feee4 = t365;
    *(uint8_t*)0x7fff001feee3 = t366;
    *(uint8_t*)0x7fff001feee2 = t367;
    *(uint8_t*)0x7fff001feee1 = t368;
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
    *(uint8_t*)0x7fff001feeff = t369;
    *(uint8_t*)0x7fff001feefe = t370;
    *(uint8_t*)0x7fff001feefd = t371;
    *(uint8_t*)0x7fff001feefc = t372;
    *(uint8_t*)0x7fff001feefb = t373;
    *(uint8_t*)0x7fff001feefa = t374;
    *(uint8_t*)0x7fff001feef9 = t375;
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
    *(uint8_t*)0x7fff001fef0f = t376;
    *(uint8_t*)0x7fff001fef0e = t377;
    *(uint8_t*)0x7fff001fef0d = t378;
    *(uint8_t*)0x7fff001fef0c = t379;
    *(uint8_t*)0x7fff001fef0b = t380;
    *(uint8_t*)0x7fff001fef0a = t381;
    *(uint8_t*)0x7fff001fef09 = t382;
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
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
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
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t397;
    *(uint8_t*)0x7fff001fef7e = t398;
    *(uint8_t*)0x7fff001fef7d = t399;
    *(uint8_t*)0x7fff001fef7c = t400;
    *(uint8_t*)0x7fff001fef7b = t401;
    *(uint8_t*)0x7fff001fef7a = t402;
    *(uint8_t*)0x7fff001fef79 = t403;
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
    *(uint8_t*)0x7fff001fefbf = t404;
    *(uint8_t*)0x7fff001fefbe = t405;
    *(uint8_t*)0x7fff001fefbd = t406;
    *(uint8_t*)0x7fff001fefbc = t407;
    *(uint8_t*)0x7fff001fefbb = t408;
    *(uint8_t*)0x7fff001fefba = t409;
    *(uint8_t*)0x7fff001fefb9 = t410;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803964e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016f8ea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016f8fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ec3fbd: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ec40fc: cmp r9, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x180ec4107: and ecx, edi
    *(bytes<0>*)<sym> = t412;

    // 0x180ec4109: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fedd7 = t413;
    *(uint8_t*)0x7fff001fedd6 = t414;
    *(uint8_t*)0x7fff001fedd5 = t415;
    *(uint8_t*)0x7fff001fedd4 = t416;
    *(uint8_t*)0x7fff001fedd3 = t417;
    *(uint8_t*)0x7fff001fedd2 = t418;
    *(uint8_t*)0x7fff001fedd1 = t419;
    *(uint64_t*)0x7fff001fedd0 = v3136;

    // 0x180ec4121: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd0b6b5805cdac5a8;

    // 0x180ec4138: mov qword ptr [rsp + 0x78], rcx
    *(uint64_t*)0x7fff001fedc0 = v3188;

    // 0x180ec4205: mov qword ptr [rsp + 0xd8], r14
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
    *(uint64_t*)0x7fff001fee20 = v2832;

    // 0x180ec4243: cmp r11, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x180ec4256: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3510;

    // 0x180ec428d: mov qword ptr [rsp + 0xe0], r11
    *(uint8_t*)0x7fff001fee2f = t428;
    *(uint8_t*)0x7fff001fee2e = t429;
    *(uint8_t*)0x7fff001fee2d = t430;
    *(uint8_t*)0x7fff001fee2c = t431;
    *(uint8_t*)0x7fff001fee2b = t432;
    *(uint8_t*)0x7fff001fee2a = t433;
    *(uint8_t*)0x7fff001fee29 = t434;
    *(uint64_t*)0x7fff001fee28 = v3581;

    // 0x180ec42b9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc28e4e11d9186d53;

    // 0x180ec42bc: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed4f = 0x1;

    // 0x180ec42cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc28e4e11d9186d54;

    // 0x180ec43a0: mov qword ptr [rsp + 0x38], r15
    *(uint64_t*)0x7fff001fed80 = v3101;

    // 0x180ec43ab: mov byte ptr [rsp + 6], cl
    *(uint8_t*)0x7fff001fed4e = 0x68;

    // 0x180ec43bb: mov qword ptr [rsp + 0x58], rsi
    *(uint64_t*)0x7fff001feda0 = v3939;

    // 0x180ec43da: mov qword ptr [rsp + 0x60], r11
    *(uint8_t*)0x7fff001fedaf = t435;
    *(uint8_t*)0x7fff001fedae = t436;
    *(uint8_t*)0x7fff001fedad = t437;
    *(uint8_t*)0x7fff001fedac = t438;
    *(uint8_t*)0x7fff001fedab = t439;
    *(uint8_t*)0x7fff001fedaa = t440;
    *(uint8_t*)0x7fff001feda9 = t441;
    *(uint64_t*)0x7fff001feda8 = v3657;

    // 0x180ec43e6: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fedb0 = v3989;

    // 0x180ec43ef: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fed5f = t442;
    *(uint8_t*)0x7fff001fed5e = t443;
    *(uint8_t*)0x7fff001fed5d = t444;
    *(uint8_t*)0x7fff001fed5c = t445;
    *(uint8_t*)0x7fff001fed5b = t446;
    *(uint8_t*)0x7fff001fed5a = t447;
    *(uint8_t*)0x7fff001fed59 = t448;
    *(uint64_t*)0x7fff001fed58 = v4004;

    // 0x180ec4401: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v4019;

    // 0x180ec440c: sete byte ptr [rsp + 5]
    *(uint8_t*)0x7fff001fed4d = t456;
    *(uint8_t*)0x7fff001fed4d = t456;

    // 0x180ec441f: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fedbf = t457;
    *(uint8_t*)0x7fff001fedbe = t458;
    *(uint8_t*)0x7fff001fedbd = t459;
    *(uint8_t*)0x7fff001fedbc = t460;
    *(uint8_t*)0x7fff001fedbb = t461;
    *(uint8_t*)0x7fff001fedba = t462;
    *(uint8_t*)0x7fff001fedb9 = t463;
    *(uint64_t*)0x7fff001fedb8 = v4062;

    // 0x180ec4439: lea r8d, [rax + 0x3f]
    *(bytes<0>*)<sym> = t464;

    // 0x180ec4446: and edx, r9d
    *(bytes<0>*)<sym> = t465;

    // 0x180ec444b: cmp edx, 0x3f
    *(bytes<0>*)<sym> = t466;

    // 0x180ec4451: lea esi, [rcx + r10]
    *(bytes<0>*)<sym> = t467;

    // 0x180ec4455: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t468;

    // 0x180ec445e: mov edi, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x180ec4463: mov qword ptr [rsp + 0x40], rdi
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint64_t*)0x7fff001fed88 = v4137;

    // 0x180ec4468: lea edi, [rax + r9]
    *(bytes<0>*)<sym> = t474;

    // 0x180ec446c: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed77 = t475;
    *(uint8_t*)0x7fff001fed76 = t476;
    *(uint8_t*)0x7fff001fed75 = t477;
    *(uint8_t*)0x7fff001fed74 = t478;
    *(uint8_t*)0x7fff001fed73 = t479;
    *(uint8_t*)0x7fff001fed72 = t480;
    *(uint8_t*)0x7fff001fed71 = t481;
    *(uint64_t*)0x7fff001fed70 = v4077;

    // 0x180ec4471: mov qword ptr [rsp + 0xc8], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x180ec447c: and r12d, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x180ec4487: cmp r12d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x180ec448e: lea r11d, [r15 + rsi]
    *(bytes<0>*)<sym> = t484;

    // 0x180ec4492: dec r11d
    *(bytes<0>*)<sym> = t485;

    // 0x180ec4495: add esi, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x180ec4498: and r11d, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x180ec449b: cmp r11d, r9d
    *(bytes<0>*)<sym> = t488;

    // 0x180ec44a1: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t489;

    // 0x180ec44ab: mov ebp, r15d
    *(bytes<0>*)<sym> = t490;

    // 0x180ec44b4: mov qword ptr [rsp + 8], rbp
    *(uint8_t*)0x7fff001fed57 = t491;
    *(uint8_t*)0x7fff001fed56 = t492;
    *(uint8_t*)0x7fff001fed55 = t493;
    *(uint8_t*)0x7fff001fed54 = t494;
    *(uint64_t*)0x7fff001fed50 = v4266;

    // 0x180ec44b9: mov r14d, eax
    *(bytes<0>*)<sym> = t495;

    // 0x180ec44bc: neg r14d
    *(bytes<0>*)<sym> = t496;

    // 0x180ec44c1: and r14d, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x180ec44c7: add r10d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x180ec44ca: neg r10d
    *(bytes<0>*)<sym> = t499;

    // 0x180ec44cd: and r10d, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x180ec44d7: or r8d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x180ec44da: sub edi, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x180ec44dd: not r8d
    *(bytes<0>*)<sym> = t503;

    // 0x180ec44e0: and r8d, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x180ec44e3: mov r13d, edx
    *(bytes<0>*)<sym> = t505;

    // 0x180ec44ee: cmp r14d, r8d
    *(bytes<0>*)<sym> = t506;

    // 0x180ec44f5: and edi, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x180ec44f8: mov qword ptr [rsp + 0x50], rdi
    *(uint8_t*)0x7fff001fed9f = t508;
    *(uint8_t*)0x7fff001fed9e = t509;
    *(uint8_t*)0x7fff001fed9d = t510;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint8_t*)0x7fff001fed9b = t512;
    *(uint8_t*)0x7fff001fed9a = t513;
    *(uint8_t*)0x7fff001fed99 = t514;
    *(uint64_t*)0x7fff001fed98 = v4406;

    // 0x180ec44ff: cmp edi, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x180ec4505: add ecx, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x180ec4508: mov eax, ebp
    *(bytes<0>*)<sym> = t517;

    // 0x180ec450a: sub eax, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x180ec450c: add ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x180ec450e: sub ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x180ec4512: and eax, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x180ec4515: cmp r10d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x180ec451b: sub esi, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x180ec451d: mov qword ptr [rsp + 0x48], rsi
    *(uint8_t*)0x7fff001fed97 = t524;
    *(uint8_t*)0x7fff001fed96 = t525;
    *(uint8_t*)0x7fff001fed95 = t526;
    *(uint8_t*)0x7fff001fed94 = t527;
    *(uint8_t*)0x7fff001fed93 = t528;
    *(uint8_t*)0x7fff001fed92 = t529;
    *(uint8_t*)0x7fff001fed91 = t530;
    *(uint64_t*)0x7fff001fed90 = v4501;

    // 0x180ec4522: and r9d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x180ec4525: lea edx, [rsi + rbp]
    *(bytes<0>*)<sym> = t532;

    // 0x180ec4528: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t533;

    // 0x180ec4537: cmp r9d, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x180ec4546: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed57 = t491;
    *(uint8_t*)0x7fff001fed56 = t492;
    *(uint8_t*)0x7fff001fed55 = t493;
    *(uint8_t*)0x7fff001fed54 = t494;
    *(uint64_t*)0x7fff001fed50 = v4573;

    // 0x180ec4550: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x180ec456b: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fed7f = t536;
    *(uint8_t*)0x7fff001fed7e = t537;
    *(uint8_t*)0x7fff001fed7d = t538;
    *(uint8_t*)0x7fff001fed7c = t539;
    *(uint8_t*)0x7fff001fed7b = t540;
    *(uint8_t*)0x7fff001fed7a = t541;
    *(uint8_t*)0x7fff001fed79 = t542;
    *(uint64_t*)0x7fff001fed78 = v4624;

    // 0x180ec4584: movzx eax, dl
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x180ec466e: mov ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x180ec467d: mov ebx, r14d
    *(bytes<0>*)<sym> = t546;

    // 0x180ec4688: mov edi, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x180ec46a5: movzx ecx, bl
    *(bytes<0>*)<sym> = t548;

    // 0x180ec46a8: mov dword ptr [rsp + 0x40], ecx
    *(uint8_t*)0x7fff001fed8b = t549;
    *(uint8_t*)0x7fff001fed8a = t550;
    *(uint8_t*)0x7fff001fed89 = t551;
    *(uint32_t*)0x7fff001fed88 = v5057;

    // 0x180ec46b3: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5069;

    // 0x180ec46c4: mov qword ptr [rsp + 0x18], r11
    *(uint64_t*)0x7fff001fed60 = v5089;

    // 0x180ec46da: cmp r14, rax
    *(bytes<0>*)<sym> = 0x84eea75f0ba09370;

    // 0x180ec47a7: mov qword ptr [rsp + 0x20], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5133;

    // 0x180ec48a2: mov qword ptr [rsp + 0x10], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5624;

    // 0x180ec48ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ec491d: mov qword ptr [rsp + 0xa0], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5779;

    // 0x180ec4946: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fee0f = 0x81;
    *(uint8_t*)0x7fff001fee0e = 0xd9;
    *(uint8_t*)0x7fff001fee0d = 0xee;
    *(uint8_t*)0x7fff001fee0c = 0x31;
    *(uint8_t*)0x7fff001fee0b = 0x5e;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0x3a;
    *(uint64_t*)0x7fff001fee08 = v5824;

    // 0x180ec4951: mov qword ptr [rsp + 0xb8], r10
    *(uint8_t*)0x7fff001fee07 = 0xbf;
    *(uint8_t*)0x7fff001fee06 = 0xa5;
    *(uint8_t*)0x7fff001fee05 = 0x8b;
    *(uint8_t*)0x7fff001fee04 = 0xd3;
    *(uint8_t*)0x7fff001fee03 = 0xb2;
    *(uint8_t*)0x7fff001fee02 = 0xb5;
    *(uint8_t*)0x7fff001fee01 = 0x31;
    *(uint64_t*)0x7fff001fee00 = v5817;

    // 0x180ec4975: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5872;

    // 0x180ec49d5: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v6009;

    // 0x180ec4a04: movzx ecx, dl
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x180ec4a11: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed7f = t561;
    *(uint8_t*)0x7fff001fed7e = t562;
    *(uint8_t*)0x7fff001fed7d = t563;
    *(uint8_t*)0x7fff001fed7c = t564;
    *(uint8_t*)0x7fff001fed7b = t565;
    *(uint8_t*)0x7fff001fed7a = t566;
    *(uint8_t*)0x7fff001fed79 = t567;
    *(uint64_t*)0x7fff001fed78 = v6076;

    // 0x180ec4a2f: mov qword ptr [rsp + 0x18], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6107;

    // 0x180ec4a53: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6158;

    // 0x180ec4a6b: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed50 = v6191;

    // 0x180ec4aa4: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6237;

    // 0x180ec4ac0: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6272;

    // 0x180ec4ada: mov qword ptr [rsp + 0x48], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6299;

    // 0x180ec4af6: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6334;

    // 0x180ec4b0c: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fede7 = t568;
    *(uint8_t*)0x7fff001fede6 = t569;
    *(uint8_t*)0x7fff001fede5 = t570;
    *(uint8_t*)0x7fff001fede4 = t571;
    *(uint8_t*)0x7fff001fede3 = t572;
    *(uint8_t*)0x7fff001fede2 = t573;
    *(uint8_t*)0x7fff001fede1 = t574;
    *(uint64_t*)0x7fff001fede0 = v6367;

    // 0x180ec4b1a: mov qword ptr [rsp + 0x90], rdx
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t579;
    *(uint8_t*)0x7fff001fedda = t580;
    *(uint8_t*)0x7fff001fedd9 = t581;
    *(uint64_t*)0x7fff001fedd8 = v6382;

    // 0x180ec4b55: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6448;

    // 0x180ec4b6f: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6469;

    // 0x180ec4b87: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6498;

    // 0x180ec4be7: mov qword ptr [rsp + 8], rbp
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6583;

    // 0x180ec4c12: mov qword ptr [rsp + 0x58], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v6636;

    // 0x180ec4c1f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v6649;

    // 0x180ec4c2e: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t589;
    *(uint8_t*)0x7fff001feebe = t590;
    *(uint8_t*)0x7fff001feebd = t591;
    *(uint8_t*)0x7fff001feebc = t592;
    *(uint8_t*)0x7fff001feebb = t593;
    *(uint8_t*)0x7fff001feeba = t594;
    *(uint8_t*)0x7fff001feeb9 = t595;
    *(uint64_t*)0x7fff001feeb8 = v6664;

    // 0x180ec4c58: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t596;
    *(uint8_t*)0x7fff001feec6 = t597;
    *(uint8_t*)0x7fff001feec5 = t598;
    *(uint8_t*)0x7fff001feec4 = t599;
    *(uint8_t*)0x7fff001feec3 = t600;
    *(uint8_t*)0x7fff001feec2 = t601;
    *(uint8_t*)0x7fff001feec1 = t602;
    *(uint64_t*)0x7fff001feec0 = v6749;

    // 0x180ec4c9c: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6820;

    // 0x180ec4cb4: movzx eax, al
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x180ec4cb7: and eax, 1
    *(bytes<0>*)<sym> = t605;

    // 0x180ec4ce1: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t606;
    *(uint8_t*)0x7fff001fef0e = t607;
    *(uint8_t*)0x7fff001fef0d = t608;
    *(uint8_t*)0x7fff001fef0c = t609;
    *(uint8_t*)0x7fff001fef0b = t610;
    *(uint8_t*)0x7fff001fef0a = t611;
    *(uint8_t*)0x7fff001fef09 = t612;
    *(uint64_t*)0x7fff001fef08 = v6897;

    // 0x180ec4d0d: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t613;
    *(uint8_t*)0x7fff001fef36 = t614;
    *(uint8_t*)0x7fff001fef35 = t615;
    *(uint8_t*)0x7fff001fef34 = t616;
    *(uint8_t*)0x7fff001fef33 = t617;
    *(uint8_t*)0x7fff001fef32 = t618;
    *(uint8_t*)0x7fff001fef31 = t619;
    *(uint64_t*)0x7fff001fef30 = v6928;

    // 0x180ec4d34: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t620;
    *(uint8_t*)0x7fff001fef66 = t621;
    *(uint8_t*)0x7fff001fef65 = t622;
    *(uint8_t*)0x7fff001fef64 = t623;
    *(uint8_t*)0x7fff001fef63 = t624;
    *(uint8_t*)0x7fff001fef62 = t625;
    *(uint8_t*)0x7fff001fef61 = t626;
    *(uint64_t*)0x7fff001fef60 = v6959;

    // 0x180ec4d5a: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7004;

    // 0x180ec4d91: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7079;

    // 0x180ec4dc8: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7136;

    // 0x180ec4e1e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7213;

    // 0x1803d3145: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1803d314a;

    // 0x1803d3152: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1803d3157;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t627;
    *(uint8_t*)0x7fff001feff6 = t628;
    *(uint8_t*)0x7fff001feff5 = t629;
    *(uint8_t*)0x7fff001feff4 = t630;
    *(uint8_t*)0x7fff001feff3 = t631;
    *(uint8_t*)0x7fff001feff2 = t632;
    *(uint8_t*)0x7fff001feff1 = t633;
    *(uint64_t*)0x7fff001feff0 = v7352;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t634;
    *(uint8_t*)0x7fff001fefee = t635;
    *(uint8_t*)0x7fff001fefed = t636;
    *(uint8_t*)0x7fff001fefec = t637;
    *(uint8_t*)0x7fff001fefeb = t638;
    *(uint8_t*)0x7fff001fefea = t639;
    *(uint8_t*)0x7fff001fefe9 = t640;
    *(uint64_t*)0x7fff001fefe8 = v7356;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t641;
    *(uint8_t*)0x7fff001fefe6 = t642;
    *(uint8_t*)0x7fff001fefe5 = t643;
    *(uint8_t*)0x7fff001fefe4 = t644;
    *(uint8_t*)0x7fff001fefe3 = t645;
    *(uint8_t*)0x7fff001fefe2 = t646;
    *(uint8_t*)0x7fff001fefe1 = t647;
    *(uint64_t*)0x7fff001fefe0 = v7376;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7366;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t648;
    *(uint8_t*)0x7fff001fefd6 = t649;
    *(uint8_t*)0x7fff001fefd5 = t650;
    *(uint8_t*)0x7fff001fefd4 = t651;
    *(uint8_t*)0x7fff001fefd3 = t652;
    *(uint8_t*)0x7fff001fefd2 = t653;
    *(uint8_t*)0x7fff001fefd1 = t654;
    *(uint64_t*)0x7fff001fefd0 = v7372;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t655;
    *(uint8_t*)0x7fff001fefce = t656;
    *(uint8_t*)0x7fff001fefcd = t657;
    *(uint8_t*)0x7fff001fefcc = t658;
    *(uint8_t*)0x7fff001fefcb = t659;
    *(uint8_t*)0x7fff001fefca = t660;
    *(uint8_t*)0x7fff001fefc9 = t661;
    *(uint64_t*)0x7fff001fefc8 = v7330;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t662;
    *(uint8_t*)0x7fff001fefc6 = t663;
    *(uint8_t*)0x7fff001fefc5 = t664;
    *(uint8_t*)0x7fff001fefc4 = t665;
    *(uint8_t*)0x7fff001fefc3 = t666;
    *(uint8_t*)0x7fff001fefc2 = t667;
    *(uint8_t*)0x7fff001fefc1 = t668;
    *(uint64_t*)0x7fff001fefc0 = v7386;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t669;
    *(uint8_t*)0x7fff001fefbe = t670;
    *(uint8_t*)0x7fff001fefbd = t671;
    *(uint8_t*)0x7fff001fefbc = t672;
    *(uint8_t*)0x7fff001fefbb = t673;
    *(uint8_t*)0x7fff001fefba = t674;
    *(uint8_t*)0x7fff001fefb9 = t675;
    *(uint64_t*)0x7fff001fefb8 = v7364;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7514;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t676;
    *(uint8_t*)0x7fff001fef9e = t677;
    *(uint8_t*)0x7fff001fef9d = t678;
    *(uint8_t*)0x7fff001fef9c = t679;
    *(uint8_t*)0x7fff001fef9b = t680;
    *(uint8_t*)0x7fff001fef9a = t681;
    *(uint8_t*)0x7fff001fef99 = t682;
    *(uint64_t*)0x7fff001fef98 = v7514;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t683;
    *(uint8_t*)0xa7a9e26ed394751e = t683;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t684;
    *(uint8_t*)0xa7a9e26ed394751e = t684;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t685;
    *(uint8_t*)0xa7a9e26ed394751e = t685;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t686;
    *(uint8_t*)0xa7a9e26ed394751e = t686;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t687;
    *(uint8_t*)0xa7a9e26ed394751e = t687;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t688;
    *(uint8_t*)0xa7a9e26ed394751e = t688;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t689;
    *(uint8_t*)0xa7a9e26ed394751e = t689;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t690;
    *(uint8_t*)0xa7a9e26ed394751e = t690;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t691;
    *(uint8_t*)0xa7a9e26ed394751e = t691;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t692;
    *(uint8_t*)0xa7a9e26ed394751e = t692;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t693;
    *(uint8_t*)0xa7a9e26ed394751e = t693;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t694;
    *(uint8_t*)0xa7a9e26ed394751e = t694;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t695;
    *(uint8_t*)0xa7a9e26ed394751e = t695;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t696;
    *(uint8_t*)0xa7a9e26ed394751e = t696;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t697;
    *(uint8_t*)0xa7a9e26ed394751e = t697;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t698;
    *(uint8_t*)0xa7a9e26ed394751e = t698;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t699;
    *(uint8_t*)0xa7a9e26ed394751e = t699;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t700;
    *(uint8_t*)0xa7a9e26ed394751e = t700;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t701;
    *(uint8_t*)0xa7a9e26ed394751e = t701;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t702;
    *(uint8_t*)0xa7a9e26ed394751e = t702;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t703;
    *(uint8_t*)0xa7a9e26ed394751e = t703;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t704;
    *(uint8_t*)0xa7a9e26ed394751e = t704;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t705;
    *(uint8_t*)0xa7a9e26ed394751e = t705;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t706;
    *(uint8_t*)0xa7a9e26ed394751e = t706;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t707;
    *(uint8_t*)0xa7a9e26ed394751e = t707;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t708;
    *(uint8_t*)0xa7a9e26ed394751e = t708;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t709;
    *(uint8_t*)0xa7a9e26ed394751e = t709;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t710;
    *(uint8_t*)0xa7a9e26ed394751e = t710;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t711;
    *(uint8_t*)0xa7a9e26ed394751e = t711;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t712;
    *(uint8_t*)0xa7a9e26ed394751e = t712;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t713;
    *(uint8_t*)0xa7a9e26ed394751e = t713;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t714;
    *(uint8_t*)0xa7a9e26ed394751e = t714;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t715;
    *(uint8_t*)0xa7a9e26ed394751e = t715;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t716;
    *(uint8_t*)0xa7a9e26ed394751e = t716;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t717;
    *(uint8_t*)0xa7a9e26ed394751e = t717;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t718;
    *(uint8_t*)0xa7a9e26ed394751e = t718;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t719;
    *(uint8_t*)0xa7a9e26ed394751e = t719;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t720;
    *(uint8_t*)0xa7a9e26ed394751e = t720;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t721;
    *(uint8_t*)0xa7a9e26ed394751e = t721;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t722;
    *(uint8_t*)0xa7a9e26ed394751e = t722;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t723;
    *(uint8_t*)0xa7a9e26ed394751e = t723;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t724;
    *(uint8_t*)0xa7a9e26ed394751e = t724;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t725;
    *(uint8_t*)0xa7a9e26ed394751e = t725;
```
