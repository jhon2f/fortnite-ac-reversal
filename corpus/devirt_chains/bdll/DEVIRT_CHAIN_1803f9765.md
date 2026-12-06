# Devirtualized pseudocode — chain bdll_1803f9765

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9765` |
| seed | `0xb64d901c8c0bfe80` |
| insns_emulated | `1397` |
| expected_insns | `7184` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803d8ffc)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d8ffc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1231 |
| raw mem_writes | 1354 |
| stmts after lifting | 2579 |
| constant-only writes before fold | 1421 |
| constant-only writes after fold  | 1421 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 724 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x27bbd14134900ca2
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fee38
   rip = 0x1803d8ffc
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2831)
    t2 = (v3288 ^ v3286)
    t3 = (v3290 * v3286)
    t4 = (v3301 >> 0x3c)
    t5 = (v3327 >> 0x2a)
    t6 = zext<?>(v3338)
    t7 = (v3331 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
    t8 = (v3341 ^ v3297)
    t9 = (v3357 ^ v3355)
   t10 = (v3359 * v3355)
   t11 = (v3370 >> 0x3c)
   t12 = (v3379 >> 0x2a)
   t13 = zext<?>(v3390)
   t14 = (v3383 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t15 = (v3348 * v3286)
   t16 = (v3393 ^ v3366)
   t17 = (v3404 * v3355)
   t18 = (v3411 ^ v3400)
   t19 = (v3424 ^ v3422)
   t20 = (v3426 * v3422)
   t21 = (v3437 >> 0x3c)
   t22 = (v3446 >> 0x2a)
   t23 = zext<?>(v3461)
   t24 = (v3454 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t25 = (v3471 ^ v3415)
   t26 = (v3464 ^ v3433)
   t27 = (v3480 * v3422)
   t28 = (v3487 ^ v3400)
   t29 = (v3500 ^ v3498)
   t30 = (v3502 * v3498)
   t31 = (v3513 >> 0x3c)
   t32 = (v3522 >> 0x2a)
   t33 = zext<?>(v3533)
   t34 = (v3526 >> (zext<64>(extract<7:0>(v3515)) & 0x3f))
   t35 = (v3543 ^ v3491)
   t36 = (v3545 | v3473)
   t37 = (v3536 ^ v3509)
   t38 = (v3559 * v3498)
   t39 = (v3566 ^ v3400)
   t40 = (v3577 ^ v3570)
   t41 = (v3579 | v3552)
   t42 = concat(0x0, ((v3626 == 0) ? 0x1 : 0x0))
   t43 = (v3653 >> 0x3a)
   t44 = (v3675 >> 0x1d)
   t45 = zext<?>(v3699)
   t46 = zext<?>(v3702)
   t47 = zext<?>(v3720)
   t48 = concat(0x0, ((v3726 == 0) ? 0x1 : 0x0))
   t49 = zext<?>(v3737)
   t50 = zext<?>(v3742)
   t51 = zext<?>(v3751)
   t52 = zext<?>(v3770)
   t53 = zext<?>(v3779)
   t54 = zext<?>(v3797)
   t55 = zext<?>(v3806)
   t56 = zext<?>(v3815)
   t57 = concat(0x1fffff, ((v3828 == 0) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v3721), ((v3828 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, (((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, ((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)))
   t61 = concat(0x0, (((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)))
   t62 = zext<?>(v3864)
   t63 = concat(extract<63:8>(v3865), ((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858)))
   t64 = concat(extract<63:8>(v3865), -(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))))
   t65 = concat(extract<63:8>(v3865), (-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20))
   t66 = concat(extract<63:8>(v3865), ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5))
   t67 = (v3897 >> 0x3f)
   t68 = zext<?>(v3906)
   t69 = concat(extract<63:8>(v3907), (extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)))
   t70 = concat(extract<63:8>(v3907), ((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)))
   t71 = concat(extract<63:8>(v3907), (((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1))
   t72 = concat(extract<63:8>(v3907), ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0)))
   t73 = concat(0xc14b8f, (0x32 ^ ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0))))
   t74 = concat(0xc14b8f, ((0x32 ^ ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3899)))
   t75 = concat(0xc14b8f, (((0x32 ^ ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3899)) ^ ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0))))
   t76 = zext<?>(v3974)
   t77 = (v3613 * v3975)
   t78 = (v4050 - v3988)
   t79 = (v3988 + v3592)
   t80 = (v4080 - v4066)
   t81 = (v4087 - v4074)
   t82 = (v4103 + v4095)
   t83 = (v4066 + v4040)
   t84 = (v4113 + v4074)
   t85 = (v4340 ^ v4325)
   t86 = (v4342 * v4325)
   t87 = (v4353 >> 0x3c)
   t88 = (v4362 >> 0x2a)
   t89 = zext<?>(v4375)
   t90 = (v4368 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t91 = (v4378 ^ v4349)
   t92 = (v4385 * v4325)
   t93 = (v4398 ^ v4396)
   t94 = (v4400 * v4396)
   t95 = (v4411 >> 0x3c)
   t96 = (v4420 >> 0x2a)
   t97 = zext<?>(v4431)
   t98 = (v4424 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t99 = (v4434 ^ v4407)
  t100 = (v4441 * v4396)
  t101 = (v4448 ^ v4392)
  t102 = (v4459 ^ v4452)
  t103 = (v4470 ^ v4468)
  t104 = (v4472 * v4468)
  t105 = (v4483 >> 0x3c)
  t106 = (v4492 >> 0x2a)
  t107 = zext<?>(v4503)
  t108 = (v4496 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
  t109 = (v4506 ^ v4479)
  t110 = (v4513 * v4468)
  t111 = (v4520 ^ v4392)
  t112 = (v4531 ^ v4524)
  t113 = (v4542 ^ v4540)
  t114 = (v4544 * v4540)
  t115 = (v4555 >> 0x3c)
  t116 = (v4564 >> 0x2a)
  t117 = zext<?>(v4575)
  t118 = (v4568 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
  t119 = (v4533 | v4461)
  t120 = (v4578 ^ v4551)
  t121 = (v4592 * v4540)
  t122 = (v4599 ^ v4392)
  t123 = (v4610 ^ v4603)
  t124 = (v4612 | v4585)
  t125 = concat(extract<63:8>(v4629), ((v4634 == 0) ? 0x1 : 0x0))
  t126 = zext<?>(v4651)
  t127 = zext<?>(v4662)
  t128 = zext<?>(v4678)
  t129 = zext<?>(v4687)
  t130 = zext<?>(v4696)
  t131 = concat(0x0, ((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708)))
  t132 = concat(0x0, -(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))))
  t133 = concat(0x0, (-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20))
  t134 = concat(0x0, ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5))
  t135 = zext<?>(v4744)
  t136 = zext<?>(v4749)
  t137 = zext<?>(v4778)
  t138 = zext<?>(v4798)
  t139 = zext<?>(v4806)
  t140 = concat(extract<63:8>(v4822), (extract<7:0>(v4822) + zext<?>(v4816)))
  t141 = concat(extract<63:8>(v4822), ((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20))
  t142 = concat(extract<63:8>(v4822), (((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5))
  t143 = zext<?>(v4850)
  t144 = concat(extract<63:8>(v4851), ((((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)))
  t145 = concat(extract<63:8>(v4851), (((((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)))
  t146 = concat(extract<63:8>(v4851), ((((((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ 0x1))
  t147 = concat(extract<63:8>(v4851), (((((((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ 0x1) & ((v4634 == 0) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v4629), 0x32)
  t149 = concat(extract<63:8>(v4629), (0x32 ^ (((((((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ 0x1) & ((v4634 == 0) ? 0x1 : 0x0))))
  t150 = concat(extract<63:8>(v4629), ((0x32 ^ (((((((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v4708))) & 0x20) >> 0x5)) ^ 0x1) & ((v4634 == 0) ? 0x1 : 0x0))) & (((extract<7:0>(v4822) + zext<?>(v4816)) & 0x20) >> 0x5)))
  t151 = zext<?>(v4920)
  t152 = (v4921 * v4621)
  t153 = (v4923 + v4318)
  t154 = (v4956 - v4927)
  t155 = (v4948 + v4958)
  t156 = (v5000 - v4927)
  t157 = (v5010 + v4976)
  t158 = (v4927 + v5028)
  t159 = (v5018 - v5028)
  t160 = (v5048 + v5040)
  t161 = concat(extract<63:8>(v5032), 0x0)
  t162 = (v5316 * v4908)
  t163 = (v5324 * v5363)
  t164 = (v5369 + v5365)
  t165 = (v5365 - v5383)
  t166 = (v5636 + v5628)
  t167 = (v5964 + v5628)
  t168 = (v6000 + v5992)
  t169 = (v6057 + v6049)
  t170 = (v5628 + v6513)
  t171 = (v6565 + v6557)
  t172 = (v6575 + v2792)
  t173 = (v6577 + v5379)
  t174 = (v6611 + v6609)
  t175 = (v7098 ^ v7094)
  t176 = (v7100 * v7094)
  t177 = (v7111 >> 0x3c)
  t178 = (v7120 >> 0x2a)
  t179 = zext<?>(v7133)
  t180 = (v7126 >> (zext<64>(extract<7:0>(v7113)) & 0x3f))
  t181 = (v7136 ^ v7107)
  t182 = (v7157 * v7094)
  t183 = (v7170 ^ v7168)
  t184 = (v7172 * v7168)
  t185 = (v7183 >> 0x3c)
  t186 = (v7192 >> 0x2a)
  t187 = zext<?>(v7203)
  t188 = (v7196 >> (zext<64>(extract<7:0>(v7185)) & 0x3f))
  t189 = (v7206 ^ v7179)
  t190 = (v7213 * v7168)
  t191 = (v7164 ^ v7220)
  t192 = (v7231 ^ v7224)
  t193 = (v7242 ^ v7240)
  t194 = (v7244 * v7240)
  t195 = (v7255 >> 0x3c)
  t196 = (v7264 >> 0x2a)
  t197 = zext<?>(v7275)
  t198 = (v7268 >> (zext<64>(extract<7:0>(v7257)) & 0x3f))
  t199 = (v7278 ^ v7251)
  t200 = (v7285 * v7240)
  t201 = (v7292 ^ v7220)
  t202 = (v7303 ^ v7296)
  t203 = (v7305 | v7233)
  t204 = (v7321 ^ v7319)
  t205 = (v7323 * v7319)
  t206 = (v7334 >> 0x3c)
  t207 = (v7343 >> 0x2a)
  t208 = zext<?>(v7354)
  t209 = (v7347 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t210 = (v7357 ^ v7330)
  t211 = (v7364 * v7319)
  t212 = (v7371 ^ v7220)
  t213 = (v7382 ^ v7375)
  t214 = (v7384 | v7312)
  t215 = concat(0x0, ((v7404 == 0) ? 0x1 : 0x0))
  t216 = zext<?>(v7411)
  t217 = zext<?>(v7414)
  t218 = (v7485 | v7467)
  t219 = (v7545 * v7494)
  t220 = -(v7547)
  t221 = zext<?>(v7607)
  t222 = zext<?>(v7610)
  t223 = zext<?>(v7636)
  t224 = zext<?>(v7641)
  t225 = zext<?>(v7650)
  t226 = zext<?>(v7658)
  t227 = zext<?>(v7667)
  t228 = zext<?>(v7676)
  t229 = zext<?>(v7685)
  t230 = (v7693 >> 0x1d)
  t231 = (v7702 >> 0x1c)
  t232 = zext<?>(v7713)
  t233 = concat(0x0, ((v7730 == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7772)
  t236 = zext<?>(v7783)
  t237 = zext<?>(v7788)
  t238 = zext<?>(v7797)
  t239 = (v7798 << 0x1d)
  t240 = (v7686 | v7808)
  t241 = zext<?>(v7824)
  t242 = zext<?>(v7832)
  t243 = (v7704 >> 0x3a)
  t244 = (v7840 >> 0x39)
  t245 = concat(extract<63:8>(v7849), (extract<7:0>(v7849) & 0x1a))
  t246 = concat(extract<63:8>(v7773), ((v7868 == 1) ? 0x1 : 0x0))
  t247 = concat(0x0, (((v7730 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0)))
  t248 = concat(0x655b4, ((v7881 == 1) ? 0x1 : 0x0))
  t249 = concat(0x655b4, (((v7881 == 1) ? 0x1 : 0x0) | (((v7730 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0))))
  t250 = concat(0x0, (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v7906)
  t252 = zext<?>(v7915)
  t253 = concat(extract<63:8>(v7916), ((v7929 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)) | (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, ((((((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)) | (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7849) & 0x1a)))
  t257 = concat(0x655b4, ((((v7881 == 1) ? 0x1 : 0x0) | (((v7730 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7842)))
  t258 = concat(0x655b4, (((((v7881 == 1) ? 0x1 : 0x0) | (((v7730 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7842)) - ((((((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)) | (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7849) & 0x1a))))
  t259 = concat(0x655b4, ((((((v7881 == 1) ? 0x1 : 0x0) | (((v7730 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7842)) - ((((((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)) | (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7849) & 0x1a))) + 0xd))
  t260 = zext<?>(v7979)
  t261 = (v7980 << 0x3a)
  t262 = (v7815 & v7989)
  t263 = (v7991 | v7982)
  t264 = (v8005 - v7998)
  t265 = (v8015 | v7465)
  t266 = (v8007 * v8017)
  t267 = (v8024 + v7998)
  t268 = -(v8028)
  t269 = zext<?>(v8193)
  t270 = zext<?>(v8198)
  t271 = concat(0x0, ((v8215 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v8225)
  t273 = (v8234 << 0x1d)
  t274 = (v8199 | v8236)
  t275 = concat(extract<63:8>(v7849), ((v8255 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((v8215 == 1) ? 0x1 : 0x0) & ((v8255 == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((v8215 == 1) ? 0x1 : 0x0) & ((v8255 == 1) ? 0x1 : 0x0)) + v3672))
  t278 = zext<?>(v8275)
  t279 = (v8276 << 0x3a)
  t280 = (v8243 & v7989)
  t281 = (v8285 | v8278)
  t282 = (v8299 << 0x1d)
  t283 = (v8308 | v8301)
  t284 = (v8310 & v7989)
  t285 = zext<?>(v8325)
  t286 = (v8326 << 0x3a)
  t287 = (v8317 | v8328)
  t288 = (v8335 - v8292)
  t289 = (v8342 * v7415)
  t290 = (v8350 + v8292)
  t291 = (v8362 - v8354)
  t292 = (v8364 * v8017)
  t293 = (v8572 - v8354)
  t294 = (v8602 - v8372)
  t295 = (v8354 + v8372)
  t296 = (v8636 - v8354)
  t297 = (v8686 - v8372)
  t298 = (v8847 * v7487)
  t299 = (v8870 ^ v3014)
  t300 = (v8885 - v8855)
  t301 = -(v8945)
  t302 = (v8988 * v9012)
  t303 = (v8996 - v9014)
  t304 = (v9004 - v9014)
  t305 = (v9014 + v8969)
  t306 = (v9026 - v9044)
  t307 = (v9034 + v9044)
  t308 = (v9064 + v9056)
  t309 = (v9088 | v8831)
  t310 = (v9095 | v9042)
  t311 = (v9109 - v8292)
  t312 = (v9102 * v9111)
  t313 = (v9119 + v8292)
  t314 = (v9439 * v9012)
  t315 = (v9445 + v9441)
  t316 = (v9598 * v9012)
  t317 = (v9610 - v9455)
  t318 = (v9620 + v9612)
  t319 = (v9642 + v9634)
  t320 = (v9664 + v9656)
  t321 = (v9688 + v9686)
  t322 = (v9606 + v9417)
  t323 = (v9702 + v9455)
  t324 = (v9750 + v9742)
  t325 = (v9752 + v6647)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2247)
  t383 = extract<55:48>(v2247)
  t384 = extract<47:40>(v2247)
  t385 = extract<39:32>(v2247)
  t386 = extract<31:24>(v2247)
  t387 = extract<23:16>(v2247)
  t388 = extract<15:8>(v2247)
  t389 = extract<63:56>(v2058)
  t390 = extract<55:48>(v2058)
  t391 = extract<47:40>(v2058)
  t392 = extract<39:32>(v2058)
  t393 = extract<31:24>(v2058)
  t394 = extract<23:16>(v2058)
  t395 = extract<15:8>(v2058)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = extract<63:56>(v2805)
  t411 = extract<55:48>(v2805)
  t412 = extract<47:40>(v2805)
  t413 = extract<39:32>(v2805)
  t414 = extract<31:24>(v2805)
  t415 = extract<23:16>(v2805)
  t416 = extract<15:8>(v2805)
  t417 = extract<63:56>(v2818)
  t418 = extract<55:48>(v2818)
  t419 = extract<47:40>(v2818)
  t420 = extract<39:32>(v2818)
  t421 = extract<31:24>(v2818)
  t422 = extract<23:16>(v2818)
  t423 = extract<15:8>(v2818)
  t424 = extract<63:56>(v2962)
  t425 = extract<55:48>(v2962)
  t426 = extract<47:40>(v2962)
  t427 = extract<39:32>(v2962)
  t428 = extract<31:24>(v2962)
  t429 = extract<23:16>(v2962)
  t430 = extract<15:8>(v2962)
  t431 = extract<63:56>(v2975)
  t432 = extract<55:48>(v2975)
  t433 = extract<47:40>(v2975)
  t434 = extract<39:32>(v2975)
  t435 = extract<31:24>(v2975)
  t436 = extract<23:16>(v2975)
  t437 = extract<15:8>(v2975)
  t438 = extract<63:56>(v2988)
  t439 = extract<55:48>(v2988)
  t440 = extract<47:40>(v2988)
  t441 = extract<39:32>(v2988)
  t442 = extract<31:24>(v2988)
  t443 = extract<23:16>(v2988)
  t444 = extract<15:8>(v2988)
  t445 = extract<63:56>(v3001)
  t446 = extract<55:48>(v3001)
  t447 = extract<47:40>(v3001)
  t448 = extract<39:32>(v3001)
  t449 = extract<31:24>(v3001)
  t450 = extract<23:16>(v3001)
  t451 = extract<15:8>(v3001)
  t452 = extract<63:56>(v3014)
  t453 = extract<55:48>(v3014)
  t454 = extract<47:40>(v3014)
  t455 = extract<39:32>(v3014)
  t456 = extract<31:24>(v3014)
  t457 = extract<23:16>(v3014)
  t458 = extract<15:8>(v3014)
  t459 = extract<31:0>(v3303)
  t460 = extract<31:0>(v3372)
  t461 = extract<31:0>(v3439)
  t462 = extract<31:0>(v3515)
  t463 = extract<63:56>(v3655)
  t464 = extract<55:48>(v3655)
  t465 = extract<47:40>(v3655)
  t466 = extract<39:32>(v3655)
  t467 = extract<31:24>(v3655)
  t468 = extract<23:16>(v3655)
  t469 = extract<15:8>(v3655)
  t470 = extract<63:56>(v3677)
  t471 = extract<55:48>(v3677)
  t472 = extract<47:40>(v3677)
  t473 = extract<39:32>(v3677)
  t474 = extract<31:24>(v3677)
  t475 = extract<23:16>(v3677)
  t476 = extract<15:8>(v3677)
  t477 = extract<31:0>(v3040)
  t478 = -(v3699)
  t479 = (v3702 & 0x1fffffff)
  t480 = extract<31:24>(v3720)
  t481 = extract<23:16>(v3720)
  t482 = extract<15:8>(v3720)
  t483 = extract<31:0>((v3684 + v3735))
  t484 = -(v3737)
  t485 = (v3742 & 0x1fffffff)
  t486 = extract<31:24>(v3751)
  t487 = extract<23:16>(v3751)
  t488 = extract<15:8>(v3751)
  t489 = (0x10 - extract<31:0>(v3697))
  t490 = (v3770 & 0x1fffffff)
  t491 = (v3779 - v3720)
  t492 = (v3737 - zext<?>(v3789))
  t493 = -(v3797)
  t494 = (v3806 & 0x1fffffff)
  t495 = (v3815 - v3751)
  t496 = extract<31:0>(v3848)
  t497 = extract<31:0>(v3899)
  t498 = (((0x32 ^ ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3899)) ^ ((((extract<7:0>(v3899) & ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ ((-(((((((v3726 == 0) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) | ((v3828 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3662)) - zext<?>(v3858))) & 0x20) >> 0x5)) ^ 0x1) & ((v3626 == 0) ? 0x1 : 0x0)))
  t499 = zext<?>(v3973)
  t500 = extract<63:56>(v3975)
  t501 = extract<55:48>(v3975)
  t502 = extract<47:40>(v3975)
  t503 = extract<39:32>(v3975)
  t504 = extract<31:24>(v3974)
  t505 = extract<23:16>(v3974)
  t506 = extract<15:8>(v3974)
  t507 = extract<31:0>(v4355)
  t508 = extract<31:0>(v4413)
  t509 = extract<31:0>(v4485)
  t510 = extract<31:0>(v4557)
  t511 = extract<63:56>(v4338)
  t512 = extract<55:48>(v4338)
  t513 = extract<47:40>(v4338)
  t514 = extract<39:32>(v4338)
  t515 = extract<31:24>(v4338)
  t516 = extract<23:16>(v4338)
  t517 = extract<15:8>(v4338)
  t518 = (0xfff - extract<31:0>(v4338))
  t519 = (v4651 & 0x1fffffff)
  t520 = (v4662 - v3720)
  t521 = (v3737 - zext<?>(v4672))
  t522 = -(v4678)
  t523 = (v4687 & 0x1fffffff)
  t524 = (v4696 - v3751)
  t525 = extract<31:0>((0x1 + v4338))
  t526 = (v4744 & 0x1fffffff)
  t527 = extract<63:56>(v4750)
  t528 = extract<55:48>(v4750)
  t529 = extract<47:40>(v4750)
  t530 = extract<39:32>(v4750)
  t531 = extract<31:24>(v4749)
  t532 = extract<23:16>(v4749)
  t533 = extract<15:8>(v4749)
  t534 = (v4749 - 0x1)
  t535 = (extract<31:0>(v4776) + zext<?>(v4770))
  t536 = extract<63:56>(v4779)
  t537 = extract<55:48>(v4779)
  t538 = extract<47:40>(v4779)
  t539 = extract<39:32>(v4779)
  t540 = extract<31:24>(v4778)
  t541 = extract<23:16>(v4778)
  t542 = extract<15:8>(v4778)
  t543 = (v4744 | v4778)
  t544 = (v4798 & 0x1fffffff)
  t545 = (v4806 - 0x1)
  t546 = (extract<7:0>(v4822) + zext<?>(v4816))
  t547 = extract<31:0>(v4843)
  t548 = zext<?>(v4919)
  t549 = extract<63:56>(v5326)
  t550 = extract<55:48>(v5326)
  t551 = extract<47:40>(v5326)
  t552 = extract<39:32>(v5326)
  t553 = extract<31:24>(v5326)
  t554 = extract<23:16>(v5326)
  t555 = extract<15:8>(v5326)
  t556 = extract<63:56>(v5379)
  t557 = extract<55:48>(v5379)
  t558 = extract<47:40>(v5379)
  t559 = extract<39:32>(v5379)
  t560 = extract<31:24>(v5379)
  t561 = extract<23:16>(v5379)
  t562 = extract<15:8>(v5379)
  t563 = extract<63:56>(v6647)
  t564 = extract<55:48>(v6647)
  t565 = extract<47:40>(v6647)
  t566 = extract<39:32>(v6647)
  t567 = extract<31:24>(v6647)
  t568 = extract<23:16>(v6647)
  t569 = extract<15:8>(v6647)
  t570 = extract<7:0>(v6979)
  t571 = extract<31:0>(v7113)
  t572 = extract<31:0>(v7185)
  t573 = extract<31:0>(v7257)
  t574 = extract<31:0>(v7336)
  t575 = zext<?>(v7410)
  t576 = (extract<31:0>(v7408) & v7411)
  t577 = extract<63:56>(v7415)
  t578 = extract<55:48>(v7415)
  t579 = extract<47:40>(v7415)
  t580 = extract<39:32>(v7415)
  t581 = extract<31:24>(v7414)
  t582 = extract<23:16>(v7414)
  t583 = extract<15:8>(v7414)
  t584 = extract<63:56>(v7487)
  t585 = extract<55:48>(v7487)
  t586 = extract<47:40>(v7487)
  t587 = extract<39:32>(v7487)
  t588 = extract<31:24>(v7487)
  t589 = extract<23:16>(v7487)
  t590 = extract<15:8>(v7487)
  t591 = extract<31:0>(v7605)
  t592 = (v7607 & 0x4ac52a)
  t593 = extract<31:0>((v7611 * 0x2))
  t594 = (extract<31:0>(v7096) + 0x104ac52a)
  t595 = (v7641 & 0x1fffffff)
  t596 = -(v7636)
  t597 = (v7658 + extract<31:0>(v7605))
  t598 = (v7667 + 0x104ac52a)
  t599 = (v7676 & 0x1fffffff)
  t600 = (extract<31:0>(v7706) & 0xcab69eb)
  t601 = (v7650 - 0x104ac52a)
  t602 = (v7685 - v7650)
  t603 = (extract<31:0>(v7695) + extract<31:0>(v7736))
  t604 = extract<31:0>((v7773 + v7781))
  t605 = (v7783 - v7713)
  t606 = (v7788 - extract<31:0>(v7753))
  t607 = (v7783 & 0x1fffffff)
  t608 = (v7797 & 0x1fffffff)
  t609 = (v7772 & 0x1fffffff)
  t610 = (v7824 - 0x655b4f5)
  t611 = (v7832 - v7824)
  t612 = (v7713 + extract<31:0>(v7753))
  t613 = -(v7906)
  t614 = (v7915 & 0x1fffffff)
  t615 = ((((((v7881 == 1) ? 0x1 : 0x0) | (((v7730 == 1) ? 0x1 : 0x0) & ((v7868 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7842)) - ((((((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)) | (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7849) & 0x1a))) + 0xd)
  t616 = zext<?>(v7978)
  t617 = extract<31:0>((0x28 + v8191))
  t618 = (v8193 & 0x1fffffff)
  t619 = (v8198 - 0x28)
  t620 = (extract<31:0>(v8223) + extract<31:0>(v8221))
  t621 = (v8225 & 0x1fffffff)
  t622 = ((((v8215 == 1) ? 0x1 : 0x0) & ((v8255 == 1) ? 0x1 : 0x0)) + v3672)
  t623 = zext<?>(v8274)
  t624 = zext<?>(v8324)
  t625 = extract<63:56>(v8504)
  t626 = extract<55:48>(v8504)
  t627 = extract<47:40>(v8504)
  t628 = extract<39:32>(v8504)
  t629 = extract<31:24>(v8504)
  t630 = extract<23:16>(v8504)
  t631 = extract<15:8>(v8504)
  t632 = extract<63:56>(v7597)
  t633 = extract<55:48>(v7597)
  t634 = extract<47:40>(v7597)
  t635 = extract<39:32>(v7597)
  t636 = extract<31:24>(v7597)
  t637 = extract<23:16>(v7597)
  t638 = extract<15:8>(v7597)
  t639 = extract<63:56>(v8183)
  t640 = extract<55:48>(v8183)
  t641 = extract<47:40>(v8183)
  t642 = extract<39:32>(v8183)
  t643 = extract<31:24>(v8183)
  t644 = extract<23:16>(v8183)
  t645 = extract<15:8>(v8183)
  t646 = extract<63:56>(v8802)
  t647 = extract<55:48>(v8802)
  t648 = extract<47:40>(v8802)
  t649 = extract<39:32>(v8802)
  t650 = extract<31:24>(v8802)
  t651 = extract<23:16>(v8802)
  t652 = extract<15:8>(v8802)
  t653 = extract<63:56>(v8913)
  t654 = extract<55:48>(v8913)
  t655 = extract<47:40>(v8913)
  t656 = extract<39:32>(v8913)
  t657 = extract<31:24>(v8913)
  t658 = extract<23:16>(v8913)
  t659 = extract<15:8>(v8913)
  t660 = extract<63:56>(v8787)
  t661 = extract<55:48>(v8787)
  t662 = extract<47:40>(v8787)
  t663 = extract<39:32>(v8787)
  t664 = extract<31:24>(v8787)
  t665 = extract<23:16>(v8787)
  t666 = extract<15:8>(v8787)
  t667 = extract<63:56>(v8959)
  t668 = extract<55:48>(v8959)
  t669 = extract<47:40>(v8959)
  t670 = extract<39:32>(v8959)
  t671 = extract<31:24>(v8959)
  t672 = extract<23:16>(v8959)
  t673 = extract<15:8>(v8959)
  t674 = extract<63:56>(v9080)
  t675 = extract<55:48>(v9080)
  t676 = extract<47:40>(v9080)
  t677 = extract<39:32>(v9080)
  t678 = extract<31:24>(v9080)
  t679 = extract<23:16>(v9080)
  t680 = extract<15:8>(v9080)
  t681 = extract<63:56>(v9131)
  t682 = extract<55:48>(v9131)
  t683 = extract<47:40>(v9131)
  t684 = extract<39:32>(v9131)
  t685 = extract<31:24>(v9131)
  t686 = extract<23:16>(v9131)
  t687 = extract<15:8>(v9131)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e0ee3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b1b1b0: mov rbp, rsp
    rbp = v2770;

    // 0x180b1b1ba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b1b1c5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b1b1ce: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b1b1e4: sub rcx, rbx
    rcx = t1;

    // 0x180b1b1e7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180b1b20f: mov rax, rsi
    rax = v2841;

    // 0x180b1b215: mov r9, rdx
    r9 = v2876;

    // 0x180b1b218: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180b1b231: mov r11, rax
    r11 = v2874;

    // 0x180b1b234: mov rax, rdx
    rax = v2880;

    // 0x180b1b23d: mov r8, rax
    r8 = v2906;

    // 0x180b1b251: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b1b261: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b1b26d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b1b27c: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b1b28b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b1b29a: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180b1b2a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180b1b2b8: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180b1b2f0: mov rcx, rax
    rcx = v3068;

    // 0x180b1b2fd: mov rdi, rax
    rdi = v3068;

    // 0x180b1b321: add rsi, rcx
    rsi = v3150;

    // 0x180b1b370: add r8, rcx
    r8 = v3270;

    // 0x180b1b37d: mov r10, r13
    r10 = v3040;

    // 0x180b1b380: xor r10, r9
    r10 = t2;

    // 0x180b1b383: imul r10, r9
    r10 = t3;

    // 0x180b1b387: mov rdx, r10
    rdx = v3297;

    // 0x180b1b38a: shr rdx, 0x3c
    rdx = t4;

    // 0x180b1b395: mov rdi, r10
    rdi = v3297;

    // 0x180b1b39a: shr rdi, cl
    rdi = t5;

    // 0x180b1b39d: mov ecx, edx
    rcx = t6;

    // 0x180b1b39f: shr rdi, cl
    rdi = t7;

    // 0x180b1b3a2: xor rdi, r10
    rdi = t8;

    // 0x180b1b3af: mov rbx, r13
    rbx = v3040;

    // 0x180b1b3b2: xor rbx, r11
    rbx = t9;

    // 0x180b1b3b5: imul rbx, r11
    rbx = t10;

    // 0x180b1b3b9: mov rdx, rbx
    rdx = v3366;

    // 0x180b1b3bc: shr rdx, 0x3c
    rdx = t11;

    // 0x180b1b3c0: mov r10, rbx
    r10 = v3366;

    // 0x180b1b3c5: shr r10, cl
    r10 = t12;

    // 0x180b1b3c8: mov ecx, edx
    rcx = t13;

    // 0x180b1b3ca: shr r10, cl
    r10 = t14;

    // 0x180b1b3cd: imul rdi, r9
    rdi = t15;

    // 0x180b1b3d1: xor r10, rbx
    r10 = t16;

    // 0x180b1b3d4: imul r10, r11
    r10 = t17;

    // 0x180b1b3d8: xor r10, rdi
    r10 = t18;

    // 0x180b1b3e5: mov r14, r13
    r14 = v3040;

    // 0x180b1b3e8: xor r14, rbx
    r14 = t19;

    // 0x180b1b3eb: imul r14, rbx
    r14 = t20;

    // 0x180b1b3ef: mov rdx, r14
    rdx = v3433;

    // 0x180b1b3f2: shr rdx, 0x3c
    rdx = t21;

    // 0x180b1b3f6: mov r9, r14
    r9 = v3433;

    // 0x180b1b3fe: shr r9, cl
    r9 = t22;

    // 0x180b1b401: mov ecx, edx
    rcx = t23;

    // 0x180b1b403: shr r9, cl
    r9 = t24;

    // 0x180b1b410: xor r11, r10
    r11 = t25;

    // 0x180b1b413: xor r9, r14
    r9 = t26;

    // 0x180b1b416: imul r9, rbx
    r9 = t27;

    // 0x180b1b41a: xor r9, rdi
    r9 = t28;

    // 0x180b1b427: mov rbx, r13
    rbx = v3040;

    // 0x180b1b42a: xor rbx, r10
    rbx = t29;

    // 0x180b1b42d: imul rbx, r10
    rbx = t30;

    // 0x180b1b431: mov rdx, rbx
    rdx = v3509;

    // 0x180b1b434: shr rdx, 0x3c
    rdx = t31;

    // 0x180b1b438: mov r14, rbx
    r14 = v3509;

    // 0x180b1b43d: shr r14, cl
    r14 = t32;

    // 0x180b1b440: mov ecx, edx
    rcx = t33;

    // 0x180b1b442: shr r14, cl
    r14 = t34;

    // 0x180b1b44f: xor r15, r9
    r15 = t35;

    // 0x180b1b452: or r15, r11
    r15 = t36;

    // 0x180b1b455: xor r14, rbx
    r14 = t37;

    // 0x180b1b458: imul r14, r10
    r14 = t38;

    // 0x180b1b45c: xor r14, rdi
    r14 = t39;

    // 0x180b1b469: xor r9, r14
    r9 = t40;

    // 0x180b1b49b: or r9, r15
    r9 = t41;

    // 0x180b1b4b1: setne sil
    rsi = t42;

    // 0x180b1b4b5: mov rax, r13
    rax = v3040;

    // 0x180b1b4b8: shr rax, 0x3a
    rax = t43;

    // 0x180b1b4bc: mov rdi, rax
    rdi = v3655;

    // 0x180b1b4c6: mov rax, r13
    rax = v3040;

    // 0x180b1b4c9: shr rax, 0x1d
    rax = t44;

    // 0x180b1b4cd: mov r8, rax
    r8 = v3677;

    // 0x180b1b4d7: mov rax, r13
    rax = v3040;

    // 0x180b1b4da: mov r14d, r13d
    r14 = t45;

    // 0x180b1b4dd: neg r14d
    r14 = t46;

    // 0x180b1b4e9: and r14d, r11d
    r14 = t47;

    // 0x180b1b4f0: setne r10b
    r10 = t48;

    // 0x180b1b4f4: lea r15d, [r8 + r10]
    r15 = t49;

    // 0x180b1b4f8: mov r8d, r15d
    r8 = t49;

    // 0x180b1b4fb: neg r8d
    r8 = t50;

    // 0x180b1b4fe: and r8d, r11d
    r8 = t51;

    // 0x180b1b501: mov r13d, r8d
    r13 = t51;

    // 0x180b1b50e: sub r8d, eax
    r8 = t52;

    // 0x180b1b511: and r8d, r11d
    r8 = t53;

    // 0x180b1b517: mov r8d, r15d
    r8 = t49;

    // 0x180b1b51a: sbb r8d, 0
    r8 = t54;

    // 0x180b1b51e: neg r8d
    r8 = t55;

    // 0x180b1b521: and r8d, r11d
    r8 = t56;

    // 0x180b1b527: setne r11b
    r11 = t57;

    // 0x180b1b52b: sete r14b
    r14 = t58;

    // 0x180b1b52f: and r10b, r14b
    r10 = t59;

    // 0x180b1b532: or r10b, r11b
    r10 = t60;

    // 0x180b1b535: add r10b, dil
    r10 = t61;

    // 0x180b1b53b: mov r8d, r10d
    r8 = t62;

    // 0x180b1b53e: sbb r8b, 0
    r8 = t63;

    // 0x180b1b542: neg r8b
    r8 = t64;

    // 0x180b1b545: and r8b, 0x20
    r8 = t65;

    // 0x180b1b549: shr r8b, 5
    r8 = t66;

    // 0x180b1b54d: mov r11, rax
    r11 = v3697;

    // 0x180b1b550: shr r11, 0x3f
    r11 = t67;

    // 0x180b1b554: mov r14d, r11d
    r14 = t68;

    // 0x180b1b557: and r14b, r8b
    r14 = t69;

    // 0x180b1b55a: xor r14b, r8b
    r14 = t70;

    // 0x180b1b55d: xor r14b, 1
    r14 = t71;

    // 0x180b1b561: and r14b, sil
    r14 = t72;

    // 0x180b1b564: mov r13, qword ptr [rbp - 0x10]
    r13 = v2902;

    // 0x180b1b573: xor sil, r14b
    rsi = t73;

    // 0x180b1b576: and sil, r11b
    rsi = t74;

    // 0x180b1b579: xor sil, r14b
    rsi = t75;

    // 0x180b1b57c: movzx esi, sil
    rsi = t76;

    // 0x180b1b584: imul rcx, rsi
    rcx = t77;

    // 0x180b1b5a8: mov r11, r13
    r11 = v3937;

    // 0x180b1b5b6: mov r13, r9
    r13 = v3628;

    // 0x180b1b5b9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2880;

    // 0x180b1b5c3: sub rdx, rcx
    rdx = t78;

    // 0x180b1b5c6: add rcx, rbx
    rcx = t79;

    // 0x180b1b5c9: imul rdx, rdi
    rdx = v4058;

    // 0x180b1b5da: sub rsi, rcx
    rsi = t80;

    // 0x180b1b5dd: sub rsi, rdx
    rsi = t81;

    // 0x180b1b5ea: add rbx, rsi
    rbx = t82;

    // 0x180b1b5ed: add rcx, r8
    rcx = t83;

    // 0x180b1b5f0: add rcx, rdx
    rcx = t84;

    // 0x180b1b5f8: add rcx, rbx
    rcx = v4121;

    // 0x180b1b61a: mov r8, rcx
    r8 = v4143;

    // 0x180b1b61d: mov r9, rcx
    r9 = v4143;

    // 0x180b1b650: mov rdx, r9
    rdx = v4167;

    // 0x180b1b68b: mov r11, rax
    r11 = v3697;

    // 0x180b1b68e: mov r12, rax
    r12 = v3697;

    // 0x180b1b691: xor r12, r14
    r12 = t85;

    // 0x180b1b694: imul r12, r14
    r12 = t86;

    // 0x180b1b698: mov rdx, r12
    rdx = v4349;

    // 0x180b1b69b: shr rdx, 0x3c
    rdx = t87;

    // 0x180b1b69f: mov rbx, r12
    rbx = v4349;

    // 0x180b1b6a9: shr rbx, cl
    rbx = t88;

    // 0x180b1b6ac: mov ecx, edx
    rcx = t89;

    // 0x180b1b6ae: shr rbx, cl
    rbx = t90;

    // 0x180b1b6b1: xor rbx, r12
    rbx = t91;

    // 0x180b1b6b4: imul rbx, r14
    rbx = t92;

    // 0x180b1b6c2: mov rdx, rax
    rdx = v3697;

    // 0x180b1b6c5: xor rdx, r14
    rdx = t93;

    // 0x180b1b6c8: imul rdx, r14
    rdx = t94;

    // 0x180b1b6cc: mov rax, rdx
    rax = v4407;

    // 0x180b1b6cf: shr rax, 0x3c
    rax = t95;

    // 0x180b1b6d3: mov r12, rdx
    r12 = v4407;

    // 0x180b1b6d9: shr r12, cl
    r12 = t96;

    // 0x180b1b6dc: mov ecx, eax
    rcx = t97;

    // 0x180b1b6de: shr r12, cl
    r12 = t98;

    // 0x180b1b6e1: xor r12, rdx
    r12 = t99;

    // 0x180b1b6e4: imul r12, r14
    r12 = t100;

    // 0x180b1b6e8: xor r12, rbx
    r12 = t101;

    // 0x180b1b6f5: xor r14, r12
    r14 = t102;

    // 0x180b1b702: mov rdx, r11
    rdx = v4338;

    // 0x180b1b705: xor rdx, rdi
    rdx = t103;

    // 0x180b1b708: imul rdx, rdi
    rdx = t104;

    // 0x180b1b70c: mov rax, rdx
    rax = v4479;

    // 0x180b1b70f: shr rax, 0x3c
    rax = t105;

    // 0x180b1b713: mov r12, rdx
    r12 = v4479;

    // 0x180b1b719: shr r12, cl
    r12 = t106;

    // 0x180b1b71c: mov ecx, eax
    rcx = t107;

    // 0x180b1b71e: shr r12, cl
    r12 = t108;

    // 0x180b1b721: xor r12, rdx
    r12 = t109;

    // 0x180b1b724: imul r12, rdi
    r12 = t110;

    // 0x180b1b728: xor r12, rbx
    r12 = t111;

    // 0x180b1b735: xor rax, r12
    rax = t112;

    // 0x180b1b742: mov rdx, r11
    rdx = v4338;

    // 0x180b1b745: xor rdx, r9
    rdx = t113;

    // 0x180b1b748: imul rdx, r9
    rdx = t114;

    // 0x180b1b74c: mov rdi, rdx
    rdi = v4551;

    // 0x180b1b74f: shr rdi, 0x3c
    rdi = t115;

    // 0x180b1b753: mov r12, rdx
    r12 = v4551;

    // 0x180b1b759: shr r12, cl
    r12 = t116;

    // 0x180b1b75c: mov ecx, edi
    rcx = t117;

    // 0x180b1b75e: shr r12, cl
    r12 = t118;

    // 0x180b1b761: or rax, r14
    rax = t119;

    // 0x180b1b764: xor r12, rdx
    r12 = t120;

    // 0x180b1b767: imul r12, r9
    r12 = t121;

    // 0x180b1b76b: xor r12, rbx
    r12 = t122;

    // 0x180b1b778: xor rcx, r12
    rcx = t123;

    // 0x180b1b785: or rcx, rax
    rcx = t124;

    // 0x180b1b788: setne cl
    rcx = t125;

    // 0x180b1b797: sub eax, r11d
    rax = t126;

    // 0x180b1b79f: and eax, edx
    rax = t127;

    // 0x180b1b7a4: sbb r15d, 0
    r15 = t128;

    // 0x180b1b7a8: neg r15d
    r15 = t129;

    // 0x180b1b7ab: and r15d, edx
    r15 = t130;

    // 0x180b1b7b8: sbb r10b, 0
    r10 = t131;

    // 0x180b1b7bc: neg r10b
    r10 = t132;

    // 0x180b1b7bf: and r10b, 0x20
    r10 = t133;

    // 0x180b1b7c3: shr r10b, 5
    r10 = t134;

    // 0x180b1b7c7: lea eax, [r11 + 1]
    rax = t135;

    // 0x180b1b7cb: mov edx, eax
    rdx = t135;

    // 0x180b1b7cd: and edx, r8d
    rdx = t136;

    // 0x180b1b7da: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3677;

    // 0x180b1b7e1: adc edx, 0
    rdx = t137;

    // 0x180b1b7eb: or eax, edx
    rax = t138;

    // 0x180b1b7ed: and eax, r8d
    rax = t139;

    // 0x180b1b7f3: mov rax, qword ptr [rbp - 0xc0]
    rax = v3655;

    // 0x180b1b7fa: adc al, 0
    rax = t140;

    // 0x180b1b7ff: and al, 0x20
    rax = t141;

    // 0x180b1b801: shr al, 5
    rax = t142;

    // 0x180b1b804: mov edx, eax
    rdx = t143;

    // 0x180b1b806: and dl, r10b
    rdx = t144;

    // 0x180b1b809: xor dl, r10b
    rdx = t145;

    // 0x180b1b80c: xor dl, 1
    rdx = t146;

    // 0x180b1b80f: and dl, cl
    rdx = t147;

    // 0x180b1b811: mov cl, byte ptr [rbp - 8]
    rcx = t148;

    // 0x180b1b814: xor cl, dl
    rcx = t149;

    // 0x180b1b816: and cl, al
    rcx = t150;

    // 0x180b1b81d: mov r11, qword ptr [rbp - 0x70]
    r11 = v3975;

    // 0x180b1b821: mov eax, r11d
    rax = t76;

    // 0x180b1b826: movzx ecx, al
    rcx = t151;

    // 0x180b1b829: imul rcx, rdi
    rcx = t152;

    // 0x180b1b82d: add rcx, rsi
    rcx = t153;

    // 0x180b1b83a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2902;

    // 0x180b1b84e: mov rax, qword ptr [rbp - 0xe0]
    rax = v2945;

    // 0x180b1b855: sub rax, rcx
    rax = t154;

    // 0x180b1b858: add rdx, rax
    rdx = t155;

    // 0x180b1b878: mov rax, qword ptr [rbp - 0x20]
    rax = v2880;

    // 0x180b1b87f: sub rax, rcx
    rax = t156;

    // 0x180b1b882: add rax, rsi
    rax = t157;

    // 0x180b1b885: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4025;

    // 0x180b1b88c: imul rdx, r12
    rdx = v4966;

    // 0x180b1b890: add rcx, rdx
    rcx = t158;

    // 0x180b1b893: sub rax, rdx
    rax = t159;

    // 0x180b1b8a0: add rdx, rax
    rdx = t160;

    // 0x180b1b8a3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2878;

    // 0x180b1b8bc: mov cl, byte ptr [rbp - 0x58]
    rcx = t161;

    // 0x180b1b8bf: or cl, sil
    rcx = t161;

    // 0x180b1b8c9: add rdi, rax
    rdi = v5002;

    // 0x180b1b8da: mov r13, r8
    r13 = v4937;

    // 0x180b1b905: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4143;

    // 0x180b1b909: mov rax, rdi
    rax = v5171;

    // 0x180b1b91c: mov rdx, r9
    rdx = v5064;

    // 0x180b1b91f: sub rdx, rdi
    rdx = v5192;

    // 0x180b1b922: mov r8, r9
    r8 = v5064;

    // 0x180b1b925: mov r10, r9
    r10 = v5064;

    // 0x180b1b92c: mov r9, rdi
    r9 = v5171;

    // 0x180b1b953: or r8, rdx
    r8 = v5233;

    // 0x180b1b96f: mov rdi, r11
    rdi = v4908;

    // 0x180b1b972: imul rax, r11
    rax = t162;

    // 0x180b1b97a: mov rdx, r13
    rdx = v5112;

    // 0x180b1b993: imul rdi, rcx
    rdi = t163;

    // 0x180b1b9a1: add rcx, rdi
    rcx = t164;

    // 0x180b1b9a4: imul rcx, rax
    rcx = v5371;

    // 0x180b1b9a8: mov r13, rcx
    r13 = v5379;

    // 0x180b1b9b6: mov rbx, r10
    rbx = v5204;

    // 0x180b1b9ed: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3027;

    // 0x180b1b9f4: mov r10, r9
    r10 = v5467;

    // 0x180b1b9f7: xor r10, r8
    r10 = v5465;

    // 0x180b1b9fe: mov rsi, r10
    rsi = v5478;

    // 0x180b1ba0b: mov r11, r10
    r11 = v5478;

    // 0x180b1ba25: mov r15, r9
    r15 = v5467;

    // 0x180b1ba28: xor r15, r14
    r15 = v5533;

    // 0x180b1ba2f: mov rsi, r15
    rsi = v5544;

    // 0x180b1ba36: mov r10, r15
    r10 = v5544;

    // 0x180b1ba68: sub rdi, r13
    rdi = t165;

    // 0x180b1ba75: add rsi, rdi
    rsi = t166;

    // 0x180b1ba78: mov rax, r12
    rax = v5026;

    // 0x180b1ba85: mov r13, rsi
    r13 = v5666;

    // 0x180b1ba9e: mov r8, rsi
    r8 = v5696;

    // 0x180b1bab2: mov r14, r9
    r14 = v5467;

    // 0x180b1bab5: xor r14, r11
    r14 = v5711;

    // 0x180b1babc: mov rsi, r14
    rsi = v5722;

    // 0x180b1bac3: mov r15, r14
    r15 = v5722;

    // 0x180b1baff: mov r14, r9
    r14 = v5467;

    // 0x180b1bb02: xor r14, r11
    r14 = v5801;

    // 0x180b1bb09: mov rsi, r14
    rsi = v5812;

    // 0x180b1bb10: mov r15, r14
    r15 = v5812;

    // 0x180b1bb56: mov r15, r9
    r15 = v5467;

    // 0x180b1bb59: xor r15, r11
    r15 = v5909;

    // 0x180b1bb60: mov rsi, r15
    rsi = v5920;

    // 0x180b1bb67: mov r12, r15
    r12 = v5920;

    // 0x180b1bb71: shr r12, cl
    r12 = v5937;

    // 0x180b1bb7e: add r12, rdi
    r12 = t167;

    // 0x180b1bb81: mov rcx, r13
    rcx = v5670;

    // 0x180b1bb8b: sub r12, r13
    r12 = v5971;

    // 0x180b1bb98: add r13, r12
    r13 = t168;

    // 0x180b1bbb4: mov rcx, rdi
    rcx = v5628;

    // 0x180b1bbb7: sub rcx, rax
    rcx = v6047;

    // 0x180b1bbc4: add rax, rcx
    rax = t169;

    // 0x180b1bbc7: mov r11, rax
    r11 = v6059;

    // 0x180b1bbd4: mov rsi, r9
    rsi = v5467;

    // 0x180b1bbd7: xor rsi, r12
    rsi = v6069;

    // 0x180b1bbde: mov rax, rsi
    rax = v6080;

    // 0x180b1bbe5: mov r10, qword ptr [rbp - 0x10]
    r10 = v2902;

    // 0x180b1bbf2: mov r14, rsi
    r14 = v6080;

    // 0x180b1bc0c: mov r15, r9
    r15 = v5467;

    // 0x180b1bc0f: xor r15, rax
    r15 = v6139;

    // 0x180b1bc16: mov r8, r15
    r8 = v6150;

    // 0x180b1bc1d: mov rsi, r15
    rsi = v6150;

    // 0x180b1bc39: mov r10, qword ptr [rbp - 0x30]
    r10 = v2878;

    // 0x180b1bc78: mov r11, r9
    r11 = v5467;

    // 0x180b1bc7b: mov r8, r9
    r8 = v5467;

    // 0x180b1bc7e: xor r8, rax
    r8 = v6274;

    // 0x180b1bc85: mov rsi, r8
    rsi = v6287;

    // 0x180b1bc8c: mov r9, r8
    r9 = v6287;

    // 0x180b1bcc2: mov r8, r11
    r8 = v6276;

    // 0x180b1bcc5: xor r8, rax
    r8 = v6354;

    // 0x180b1bccc: mov rsi, r8
    rsi = v6365;

    // 0x180b1bcd3: mov r9, r8
    r9 = v6365;

    // 0x180b1bd18: xor r11, rax
    r11 = v6460;

    // 0x180b1bd1f: mov rsi, r11
    rsi = v6469;

    // 0x180b1bd26: mov r9, r11
    r9 = v6469;

    // 0x180b1bd44: add rdi, r9
    rdi = t170;

    // 0x180b1bd47: sub rdi, qword ptr [rbp - 0xf8]
    rdi = v6531;

    // 0x180b1bd4e: sub rdi, r13
    rdi = v6539;

    // 0x180b1bd51: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6222;

    // 0x180b1bd58: sub rdi, rdx
    rdi = v6547;

    // 0x180b1bd65: add rax, rdi
    rax = t171;

    // 0x180b1bd68: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5326;

    // 0x180b1bd6c: add rcx, qword ptr [rbp - 0xe8]
    rcx = t172;

    // 0x180b1bd73: add rcx, qword ptr [rbp - 0x48]
    rcx = t173;

    // 0x180b1bd77: add rcx, qword ptr [rbp - 0x100]
    rcx = v6585;

    // 0x180b1bd7e: add rcx, rdx
    rcx = v6593;

    // 0x180b1bd81: mov rdx, rcx
    rdx = v6601;

    // 0x180b1bd8e: add rcx, rdx
    rcx = t174;

    // 0x180b1bd9c: mov r15, rdx
    r15 = v6623;

    // 0x180b1bda3: add rcx, rax
    rcx = v6613;

    // 0x180b1bdaa: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5204;

    // 0x180b1bdd4: mov r9, rsi
    r9 = v6666;

    // 0x180b1bdf3: mov r8, rdi
    r8 = v6770;

    // 0x180b1bdfa: or rax, r8
    rax = v6780;

    // 0x180b1be36: or rax, rdx
    rax = v6873;

    // 0x180b1be39: mov r8, qword ptr [rbp - 0x68]
    r8 = v4143;

    // 0x180b1be55: mov r13, r8
    r13 = v6896;

    // 0x180b1be73: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2818;

    // 0x180b1be7a: mov r9, qword ptr [rbp - 0x78]
    r9 = v5091;

    // 0x180b1be86: mov r8, rsi
    r8 = v6989;

    // 0x180b1be8d: or rdi, r8
    rdi = v6999;

    // 0x180b1be90: mov r8, qword ptr [rbp - 0x38]
    r8 = v4180;

    // 0x180b1be9d: mov r9, r8
    r9 = v7015;

    // 0x180b1becb: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3014;

    // 0x180b1bed2: mov r10, rbx
    r10 = v7096;

    // 0x180b1bed5: xor r10, r9
    r10 = t175;

    // 0x180b1bed8: imul r10, r9
    r10 = t176;

    // 0x180b1bedc: mov rdx, r10
    rdx = v7107;

    // 0x180b1bedf: shr rdx, 0x3c
    rdx = t177;

    // 0x180b1bee3: mov r8, r10
    r8 = v7107;

    // 0x180b1beed: shr r8, cl
    r8 = t178;

    // 0x180b1bef0: mov ecx, edx
    rcx = t179;

    // 0x180b1bef2: shr r8, cl
    r8 = t180;

    // 0x180b1bef8: or rdi, rsi
    rdi = v7087;

    // 0x180b1befb: xor r8, r10
    r8 = t181;

    // 0x180b1befe: imul r8, r9
    r8 = t182;

    // 0x180b1bf0c: mov r10, rbx
    r10 = v7096;

    // 0x180b1bf0f: xor r10, r9
    r10 = t183;

    // 0x180b1bf12: imul r10, r9
    r10 = t184;

    // 0x180b1bf16: mov rdx, r10
    rdx = v7179;

    // 0x180b1bf19: shr rdx, 0x3c
    rdx = t185;

    // 0x180b1bf1d: mov rsi, r10
    rsi = v7179;

    // 0x180b1bf23: shr rsi, cl
    rsi = t186;

    // 0x180b1bf26: mov ecx, edx
    rcx = t187;

    // 0x180b1bf28: shr rsi, cl
    rsi = t188;

    // 0x180b1bf2b: xor rsi, r10
    rsi = t189;

    // 0x180b1bf2e: imul rsi, r9
    rsi = t190;

    // 0x180b1bf32: xor r8, rsi
    r8 = t191;

    // 0x180b1bf3f: xor r9, r8
    r9 = t192;

    // 0x180b1bf4c: mov r10, rbx
    r10 = v7096;

    // 0x180b1bf4f: xor r10, r8
    r10 = t193;

    // 0x180b1bf52: imul r10, r8
    r10 = t194;

    // 0x180b1bf56: mov rdx, r10
    rdx = v7251;

    // 0x180b1bf59: shr rdx, 0x3c
    rdx = t195;

    // 0x180b1bf5d: mov r11, r10
    r11 = v7251;

    // 0x180b1bf63: shr r11, cl
    r11 = t196;

    // 0x180b1bf66: mov ecx, edx
    rcx = t197;

    // 0x180b1bf68: shr r11, cl
    r11 = t198;

    // 0x180b1bf6b: xor r11, r10
    r11 = t199;

    // 0x180b1bf6e: imul r11, r8
    r11 = t200;

    // 0x180b1bf72: xor r11, rsi
    r11 = t201;

    // 0x180b1bf7f: xor r8, r11
    r8 = t202;

    // 0x180b1bf82: or r8, r9
    r8 = t203;

    // 0x180b1bf8f: mov r10, rbx
    r10 = v7096;

    // 0x180b1bf92: xor r10, r9
    r10 = t204;

    // 0x180b1bf95: imul r10, r9
    r10 = t205;

    // 0x180b1bf99: mov rdx, r10
    rdx = v7330;

    // 0x180b1bf9c: shr rdx, 0x3c
    rdx = t206;

    // 0x180b1bfa0: mov r11, r10
    r11 = v7330;

    // 0x180b1bfa6: shr r11, cl
    r11 = t207;

    // 0x180b1bfa9: mov ecx, edx
    rcx = t208;

    // 0x180b1bfab: shr r11, cl
    r11 = t209;

    // 0x180b1bfae: xor r11, r10
    r11 = t210;

    // 0x180b1bfb1: imul r11, r9
    r11 = t211;

    // 0x180b1bfb5: xor r11, rsi
    r11 = t212;

    // 0x180b1bfc2: xor rcx, r11
    rcx = t213;

    // 0x180b1bfc5: sub rdi, rax
    rdi = v7150;

    // 0x180b1bfc8: or rcx, r8
    rcx = t214;

    // 0x180b1bfd0: setne dl
    rdx = t215;

    // 0x180b1bfd3: movzx ecx, byte ptr [rbp - 0x80]
    rcx = t216;

    // 0x180b1bfd7: and edx, ecx
    rdx = t217;

    // 0x180b1bfe1: add rdi, rax
    rdi = v6889;

    // 0x180b1bfe4: mov rax, qword ptr [rbp - 0x58]
    rax = v5648;

    // 0x180b1bfe8: or rax, qword ptr [rbp - 0x60]
    rax = v6012;

    // 0x180b1bff0: mov r8, qword ptr [rbp - 0x98]
    r8 = v5345;

    // 0x180b1bff7: or rax, r8
    rax = v7465;

    // 0x180b1bffe: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3975;

    // 0x180b1c002: or rcx, rax
    rcx = t218;

    // 0x180b1c005: mov rsi, rcx
    rsi = v7487;

    // 0x180b1c00c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x180b1c010: sub rdx, rdi
    rdx = v7507;

    // 0x180b1c013: mov rax, qword ptr [rbp - 0x10]
    rax = v2902;

    // 0x180b1c01f: mov rax, r13
    rax = v6934;

    // 0x180b1c025: mov rcx, rdx
    rcx = v7509;

    // 0x180b1c028: imul rcx, rsi
    rcx = t219;

    // 0x180b1c02c: sub rax, rdi
    rax = v7538;

    // 0x180b1c02f: add rdi, rcx
    rdi = v7547;

    // 0x180b1c032: sub rax, rcx
    rax = t220;

    // 0x180b1c035: or r15, qword ptr [rbp - 0x50]
    r15 = v6209;

    // 0x180b1c041: add rax, rdi
    rax = v7559;

    // 0x180b1c044: mov r9, rbx
    r9 = v7096;

    // 0x180b1c047: mov ecx, r9d
    rcx = t221;

    // 0x180b1c04a: and ecx, 0x4ac52a
    rcx = t222;

    // 0x180b1c05c: lea ecx, [rsi + rcx*2]
    rcx = t223;

    // 0x180b1c064: add ebx, esi
    rbx = t224;

    // 0x180b1c066: and ebx, r14d
    rbx = t225;

    // 0x180b1c069: neg ecx
    rcx = t226;

    // 0x180b1c06b: add ecx, r9d
    rcx = t227;

    // 0x180b1c06e: add ecx, 0x104ac52a
    rcx = t228;

    // 0x180b1c074: and ecx, r14d
    rcx = t229;

    // 0x180b1c077: mov r14, r9
    r14 = v7605;

    // 0x180b1c07a: shr r14, 0x1d
    r14 = t230;

    // 0x180b1c07e: mov r10, r9
    r10 = v7605;

    // 0x180b1c081: mov r12, r9
    r12 = v7605;

    // 0x180b1c084: shr r10, 0x1c
    r10 = t231;

    // 0x180b1c088: and r10d, 0xcab69eb
    r10 = t232;

    // 0x180b1c094: setb r11b
    r11 = t233;

    // 0x180b1c09d: seta r9b
    r9 = t234;

    // 0x180b1c0a1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5294;

    // 0x180b1c0ac: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5139;

    // 0x180b1c0b7: add r14d, r11d
    r14 = t235;

    // 0x180b1c0bf: lea ebx, [r14 + rsi]
    rbx = t236;

    // 0x180b1c0c3: mov r15d, ebx
    r15 = t236;

    // 0x180b1c0c6: sub ebx, r10d
    rbx = t237;

    // 0x180b1c0c9: sub ebx, r9d
    rbx = t238;

    // 0x180b1c0cc: mov r13d, ebx
    r13 = t238;

    // 0x180b1c0cf: shl rbx, 0x1d
    rbx = t239;

    // 0x180b1c0d3: or rcx, rbx
    rcx = t240;

    // 0x180b1c0db: and r15d, edx
    r15 = t241;

    // 0x180b1c0de: and r13d, edx
    r13 = t242;

    // 0x180b1c0e1: mov rbx, r12
    rbx = v7704;

    // 0x180b1c0e4: shr r12, 0x3a
    r12 = t243;

    // 0x180b1c0e8: shr rbx, 0x39
    rbx = t244;

    // 0x180b1c0ec: and bl, 0x1a
    rbx = t245;

    // 0x180b1c0f6: sete r14b
    r14 = t246;

    // 0x180b1c0fa: and r11b, r14b
    r11 = t247;

    // 0x180b1c100: setb sil
    rsi = t248;

    // 0x180b1c104: or sil, r11b
    rsi = t249;

    // 0x180b1c10a: seta r11b
    r11 = t250;

    // 0x180b1c10e: add r10d, r9d
    r10 = t251;

    // 0x180b1c111: neg r10d
    r10 = t252;

    // 0x180b1c11b: sete r10b
    r10 = t253;

    // 0x180b1c11f: and r9b, r10b
    r9 = t254;

    // 0x180b1c122: or r9b, r11b
    r9 = t255;

    // 0x180b1c125: or r9b, bl
    r9 = t256;

    // 0x180b1c128: add sil, r12b
    rsi = t257;

    // 0x180b1c12b: sub sil, r9b
    rsi = t258;

    // 0x180b1c12e: add sil, 0xd
    rsi = t259;

    // 0x180b1c132: movzx esi, sil
    rsi = t260;

    // 0x180b1c136: shl rsi, 0x3a
    rsi = t261;

    // 0x180b1c144: and rcx, r12
    rcx = t262;

    // 0x180b1c147: or rcx, rsi
    rcx = t263;

    // 0x180b1c14a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2962;

    // 0x180b1c151: sub rdx, rcx
    rdx = t264;

    // 0x180b1c154: mov r9, qword ptr [rbp - 0x70]
    r9 = v3975;

    // 0x180b1c158: or r9, r8
    r9 = t265;

    // 0x180b1c15b: imul rdx, r9
    rdx = t266;

    // 0x180b1c15f: add rdx, rcx
    rdx = t267;

    // 0x180b1c162: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5215;

    // 0x180b1c175: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2902;

    // 0x180b1c17f: mov r15, qword ptr [rbp - 0x108]
    r15 = v5457;

    // 0x180b1c186: mov r10, r15
    r10 = v8088;

    // 0x180b1c18d: mov r8, qword ptr [rbp - 0x118]
    r8 = v5431;

    // 0x180b1c194: or r10, r8
    r10 = v8099;

    // 0x180b1c197: mov r11, r10
    r11 = v8101;

    // 0x180b1c1a1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4143;

    // 0x180b1c1b2: sub rcx, rdx
    rcx = t268;

    // 0x180b1c1b5: add rcx, rsi
    rcx = v8135;

    // 0x180b1c1b8: sub r11, rdx
    r11 = t268;

    // 0x180b1c1c0: add rdx, r11
    rdx = v8028;

    // 0x180b1c1c3: sub rcx, r11
    rcx = v8143;

    // 0x180b1c1cb: add rcx, rdx
    rcx = v8163;

    // 0x180b1c1ce: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4338;

    // 0x180b1c1d5: lea r14d, [rdx + 0x28]
    r14 = t269;

    // 0x180b1c1de: and r14d, edx
    r14 = t270;

    // 0x180b1c1e7: setb sil
    rsi = t271;

    // 0x180b1c1eb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3677;

    // 0x180b1c1f2: add edx, esi
    rdx = t272;

    // 0x180b1c1f4: mov r11, rdx
    r11 = v8226;

    // 0x180b1c1f7: shl r11, 0x1d
    r11 = t273;

    // 0x180b1c1fb: or r14, r11
    r14 = t274;

    // 0x180b1c204: sete bl
    rbx = t275;

    // 0x180b1c207: and sil, bl
    rsi = t276;

    // 0x180b1c20a: add sil, byte ptr [rbp - 0xc0]
    rsi = t277;

    // 0x180b1c211: movzx esi, sil
    rsi = t278;

    // 0x180b1c215: shl rsi, 0x3a
    rsi = t279;

    // 0x180b1c219: and r14, r12
    r14 = t280;

    // 0x180b1c21c: or r14, rsi
    r14 = t281;

    // 0x180b1c21f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4779;

    // 0x180b1c226: shl rsi, 0x1d
    rsi = t282;

    // 0x180b1c22a: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4750;

    // 0x180b1c231: or rdi, rsi
    rdi = t283;

    // 0x180b1c234: and rdi, r12
    rdi = t284;

    // 0x180b1c237: movzx esi, byte ptr [rbp - 2]
    rsi = t285;

    // 0x180b1c23b: shl rsi, 0x3a
    rsi = t286;

    // 0x180b1c23f: or rdi, rsi
    rdi = t287;

    // 0x180b1c242: sub rdi, r14
    rdi = t288;

    // 0x180b1c245: imul rdi, qword ptr [rbp - 0x28]
    rdi = t289;

    // 0x180b1c24a: add rdi, r14
    rdi = t290;

    // 0x180b1c24d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2975;

    // 0x180b1c254: sub rdx, rdi
    rdx = t291;

    // 0x180b1c257: imul rdx, r9
    rdx = t292;

    // 0x180b1c25b: mov rsi, r8
    rsi = v8099;

    // 0x180b1c261: mov r8, r15
    r8 = v8088;

    // 0x180b1c268: or r8, rsi
    r8 = v8378;

    // 0x180b1c272: mov rsi, r11
    rsi = v8401;

    // 0x180b1c283: lea r9, [rbx + r8]
    r9 = v8422;

    // 0x180b1c28a: mov r15, r9
    r15 = v8429;

    // 0x180b1c28d: sub r9, r8
    r9 = v8429;

    // 0x180b1c290: mov r12, rbx
    r12 = v8422;

    // 0x180b1c2bd: mov rbx, qword ptr [rbp - 0x158]
    rbx = v2673;

    // 0x180b1c2c4: mov r13, qword ptr [rbp - 0x18]
    r13 = v6647;

    // 0x180b1c2ed: sub r9, rdi
    r9 = t293;

    // 0x180b1c2f0: sub r9, rdx
    r9 = t294;

    // 0x180b1c2f3: add r9, rsi
    r9 = v8610;

    // 0x180b1c2fb: mov r11, qword ptr [rbp - 0x170]
    r11 = v3068;

    // 0x180b1c313: lea r8, [rdi + rdx]
    r8 = t295;

    // 0x180b1c317: add r8, r9
    r8 = v8643;

    // 0x180b1c31e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3107;

    // 0x180b1c328: sub rax, rdi
    rax = t296;

    // 0x180b1c32f: add rax, rcx
    rax = v8671;

    // 0x180b1c332: sub rax, rdx
    rax = t297;

    // 0x180b1c335: sub rax, r9
    rax = v8694;

    // 0x180b1c33f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2902;

    // 0x180b1c34b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5204;

    // 0x180b1c355: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3001;

    // 0x180b1c35c: mov r15, qword ptr [rbp - 0x68]
    r15 = v4143;

    // 0x180b1c360: sub rsi, r15
    rsi = v8747;

    // 0x180b1c36a: or rdi, qword ptr [rbp - 0x48]
    rdi = v8761;

    // 0x180b1c36e: imul rdi, rsi
    rdi = v8751;

    // 0x180b1c372: mov r12, qword ptr [rbp - 0x40]
    r12 = v7575;

    // 0x180b1c37a: mov rsi, r15
    rsi = v8749;

    // 0x180b1c37d: add rdi, r15
    rdi = v8775;

    // 0x180b1c383: add rax, r8
    rax = v8645;

    // 0x180b1c38d: mov rax, r9
    rax = v8740;

    // 0x180b1c390: sub rsi, r9
    rsi = v8795;

    // 0x180b1c393: mov r9, qword ptr [rbp - 0x28]
    r9 = v7415;

    // 0x180b1c39b: add rsi, rax
    rsi = v8821;

    // 0x180b1c39e: mov r8, qword ptr [rbp - 0x188]
    r8 = v2988;

    // 0x180b1c3a5: sub r8, rsi
    r8 = v8845;

    // 0x180b1c3a8: imul r8, qword ptr [rbp - 0x78]
    r8 = t298;

    // 0x180b1c3c7: xor rcx, qword ptr [rbp - 0xb8]
    rcx = t299;

    // 0x180b1c3ce: sub rcx, rsi
    rcx = v8878;

    // 0x180b1c3d1: add rsi, r8
    rsi = v8855;

    // 0x180b1c3d4: sub rcx, r8
    rcx = t300;

    // 0x180b1c3db: add rcx, rsi
    rcx = v8893;

    // 0x180b1c3ec: mov r8, r11
    r8 = v8630;

    // 0x180b1c3ef: mov rax, qword ptr [rbp - 0xd8]
    rax = v2818;

    // 0x180b1c3f6: sub r8, rax
    r8 = t301;

    // 0x180b1c3fd: add r8, rax
    r8 = v8945;

    // 0x180b1c41a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3027;

    // 0x180b1c421: add rsi, rcx
    rsi = v8978;

    // 0x180b1c427: add rcx, qword ptr [rbp - 0x20]
    rcx = v8978;

    // 0x180b1c42b: mov r13, qword ptr [rbp - 0x70]
    r13 = v3975;

    // 0x180b1c42f: imul rsi, r13
    rsi = t302;

    // 0x180b1c433: sub r10, rsi
    r10 = t303;

    // 0x180b1c436: sub rcx, rsi
    rcx = t304;

    // 0x180b1c439: add rsi, rax
    rsi = t305;

    // 0x180b1c43c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7467;

    // 0x180b1c440: imul r10, rdi
    r10 = v9018;

    // 0x180b1c444: sub rcx, r10
    rcx = t306;

    // 0x180b1c447: add rsi, r10
    rsi = t307;

    // 0x180b1c454: add rax, rsi
    rax = t308;

    // 0x180b1c457: mov rsi, r12
    rsi = v8779;

    // 0x180b1c45e: add rax, rcx
    rax = v9066;

    // 0x180b1c461: or rsi, r13
    rsi = v9012;

    // 0x180b1c464: or rsi, r9
    rsi = t309;

    // 0x180b1c467: or rsi, rdi
    rsi = t310;

    // 0x180b1c46a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4338;

    // 0x180b1c471: sub rcx, r14
    rcx = t311;

    // 0x180b1c474: imul rsi, rcx
    rsi = t312;

    // 0x180b1c478: add rsi, r14
    rsi = t313;

    // 0x180b1c47b: mov r15, rsi
    r15 = v9123;

    // 0x180b1c48b: mov r11, qword ptr [rbp - 0x190]
    r11 = v3055;

    // 0x180b1c492: sub rsi, r11
    rsi = v9135;

    // 0x180b1c49f: mov r10, qword ptr [rbp - 0x198]
    r10 = v3042;

    // 0x180b1c4a6: sbb rdi, r10
    rdi = v9152;

    // 0x180b1c4ca: mov r14, qword ptr [rbp - 0x30]
    r14 = v2878;

    // 0x180b1c4df: mov r8, qword ptr [rbp - 0x140]
    r8 = v5696;

    // 0x180b1c4f0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5345;

    // 0x180b1c4fa: mov r12, qword ptr [rbp - 0x58]
    r12 = v5648;

    // 0x180b1c509: mov r8, rcx
    r8 = v9253;

    // 0x180b1c50c: add r8, r11
    r8 = v9142;

    // 0x180b1c50f: mov r9, rsi
    r9 = v9249;

    // 0x180b1c52b: mov r14, qword ptr [rbp - 0x128]
    r14 = v6261;

    // 0x180b1c53d: sub rax, r11
    rax = v9322;

    // 0x180b1c540: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180b1c54a: sbb rdi, r10
    rdi = v9334;

    // 0x180b1c54d: sub rax, rcx
    rax = v9324;

    // 0x180b1c550: sbb rdi, rsi
    rdi = v9336;

    // 0x180b1c55b: add rax, r8
    rax = v9259;

    // 0x180b1c576: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2945;

    // 0x180b1c57d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2792;

    // 0x180b1c59e: imul r10, r13
    r10 = t314;

    // 0x180b1c5ac: add rcx, r10
    rcx = t315;

    // 0x180b1c5af: imul rcx, rdx
    rcx = v9447;

    // 0x180b1c5b3: imul rdx, rax
    rdx = v9431;

    // 0x180b1c5db: sub rdi, rax
    rdi = v9481;

    // 0x180b1c5eb: add rax, rdx
    rax = v9459;

    // 0x180b1c5fb: mov r14, qword ptr [rbp - 0x48]
    r14 = v6623;

    // 0x180b1c603: add rdx, r8
    rdx = v9537;

    // 0x180b1c637: imul r8, r13
    r8 = t316;

    // 0x180b1c63b: mov rdi, r10
    rdi = v9441;

    // 0x180b1c63e: sub rdi, rcx
    rdi = t317;

    // 0x180b1c64b: add rax, rdi
    rax = t318;

    // 0x180b1c652: sub rdi, rax
    rdi = v9612;

    // 0x180b1c65f: add rdx, rdi
    rdx = t319;

    // 0x180b1c662: imul rdx, qword ptr [rbp - 0x60]
    rdx = 0x0;

    // 0x180b1c667: sub rdi, rdx
    rdi = v9634;

    // 0x180b1c674: add rsi, rdi
    rsi = t320;

    // 0x180b1c677: imul rsi, qword ptr [rbp - 0x50]
    rsi = 0x0;

    // 0x180b1c67c: sub rdi, rsi
    rdi = v9656;

    // 0x180b1c67f: mov r10, rdi
    r10 = v9678;

    // 0x180b1c68c: add rdi, r10
    rdi = t321;

    // 0x180b1c68f: imul rdi, r14
    rdi = 0x0;

    // 0x180b1c693: add r8, r9
    r8 = t322;

    // 0x180b1c696: add r8, rcx
    r8 = t323;

    // 0x180b1c699: add r8, rax
    r8 = v9710;

    // 0x180b1c69c: add r8, rdx
    r8 = v9718;

    // 0x180b1c69f: add r8, rsi
    r8 = v9726;

    // 0x180b1c6a2: add r8, rdi
    r8 = v9734;

    // 0x180b1c6af: add rax, r8
    rax = t324;

    // 0x180b1c6b2: add rax, qword ptr [rbp - 0x18]
    rax = t325;

    // 0x180b1c6b6: mov r12, rbx
    r12 = v8502;

    // 0x180b1c6c0: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803d8fec: mov rbp, qword ptr [r12 + 0x198]
    rbp = v9551;

    // 0x1803d8ff4: mov rax, qword ptr [r12 + 0x170]
    rax = v9080;

    // 0x1803f976d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9772;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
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
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001feebf = t347;
    *(uint8_t*)0x7fff001feebe = t348;
    *(uint8_t*)0x7fff001feebd = t349;
    *(uint8_t*)0x7fff001feebc = t350;
    *(uint8_t*)0x7fff001feebb = t351;
    *(uint8_t*)0x7fff001feeba = t352;
    *(uint8_t*)0x7fff001feeb9 = t353;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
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
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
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
    *(uint8_t*)0x7fff001feeff = t368;
    *(uint8_t*)0x7fff001feefe = t369;
    *(uint8_t*)0x7fff001feefd = t370;
    *(uint8_t*)0x7fff001feefc = t371;
    *(uint8_t*)0x7fff001feefb = t372;
    *(uint8_t*)0x7fff001feefa = t373;
    *(uint8_t*)0x7fff001feef9 = t374;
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
    *(uint8_t*)0x7fff001fef0f = t375;
    *(uint8_t*)0x7fff001fef0e = t376;
    *(uint8_t*)0x7fff001fef0d = t377;
    *(uint8_t*)0x7fff001fef0c = t378;
    *(uint8_t*)0x7fff001fef0b = t379;
    *(uint8_t*)0x7fff001fef0a = t380;
    *(uint8_t*)0x7fff001fef09 = t381;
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
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef7f = t396;
    *(uint8_t*)0x7fff001fef7e = t397;
    *(uint8_t*)0x7fff001fef7d = t398;
    *(uint8_t*)0x7fff001fef7c = t399;
    *(uint8_t*)0x7fff001fef7b = t400;
    *(uint8_t*)0x7fff001fef7a = t401;
    *(uint8_t*)0x7fff001fef79 = t402;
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
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803f977c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e0ef4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e0f05: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b1b1af: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b1b1be: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe4;
    *(uint8_t*)0x7fff001fed4e = 0x30;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0x57;
    *(uint8_t*)0x7fff001fed4b = 0x8d;
    *(uint8_t*)0x7fff001fed4a = 0xf2;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180b1b1ca: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t410;
    *(uint8_t*)0x7fff001fedf6 = t411;
    *(uint8_t*)0x7fff001fedf5 = t412;
    *(uint8_t*)0x7fff001fedf4 = t413;
    *(uint8_t*)0x7fff001fedf3 = t414;
    *(uint8_t*)0x7fff001fedf2 = t415;
    *(uint8_t*)0x7fff001fedf1 = t416;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180b1b1d6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x180b1b1f9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfec31df9d93ca987;

    // 0x180b1b1fc: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180b1b20c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfec31df9d93ca988;

    // 0x180b1b220: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x180b1b240: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x180b1b256: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2945;

    // 0x180b1b266: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t424;
    *(uint8_t*)0x7fff001fecd6 = t425;
    *(uint8_t*)0x7fff001fecd5 = t426;
    *(uint8_t*)0x7fff001fecd4 = t427;
    *(uint8_t*)0x7fff001fecd3 = t428;
    *(uint8_t*)0x7fff001fecd2 = t429;
    *(uint8_t*)0x7fff001fecd1 = t430;
    *(uint64_t*)0x7fff001fecd0 = v2962;

    // 0x180b1b275: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t431;
    *(uint8_t*)0x7fff001fecce = t432;
    *(uint8_t*)0x7fff001feccd = t433;
    *(uint8_t*)0x7fff001feccc = t434;
    *(uint8_t*)0x7fff001feccb = t435;
    *(uint8_t*)0x7fff001fecca = t436;
    *(uint8_t*)0x7fff001fecc9 = t437;
    *(uint64_t*)0x7fff001fecc8 = v2975;

    // 0x180b1b284: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t438;
    *(uint8_t*)0x7fff001fecae = t439;
    *(uint8_t*)0x7fff001fecad = t440;
    *(uint8_t*)0x7fff001fecac = t441;
    *(uint8_t*)0x7fff001fecab = t442;
    *(uint8_t*)0x7fff001fecaa = t443;
    *(uint8_t*)0x7fff001feca9 = t444;
    *(uint64_t*)0x7fff001feca8 = v2988;

    // 0x180b1b293: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t445;
    *(uint8_t*)0x7fff001fecb6 = t446;
    *(uint8_t*)0x7fff001fecb5 = t447;
    *(uint8_t*)0x7fff001fecb4 = t448;
    *(uint8_t*)0x7fff001fecb3 = t449;
    *(uint8_t*)0x7fff001fecb2 = t450;
    *(uint8_t*)0x7fff001fecb1 = t451;
    *(uint64_t*)0x7fff001fecb0 = v3001;

    // 0x180b1b2a2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t452;
    *(uint8_t*)0x7fff001fed7e = t453;
    *(uint8_t*)0x7fff001fed7d = t454;
    *(uint8_t*)0x7fff001fed7c = t455;
    *(uint8_t*)0x7fff001fed7b = t456;
    *(uint8_t*)0x7fff001fed7a = t457;
    *(uint8_t*)0x7fff001fed79 = t458;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x180b1b2b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3027;

    // 0x180b1b2c8: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3042;

    // 0x180b1b2d7: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3055;

    // 0x180b1b300: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3068;

    // 0x180b1b30b: cmp rsi, rcx
    *(bytes<0>*)<sym> = v3087;

    // 0x180b1b310: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3107;

    // 0x180b1b328: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2878;

    // 0x180b1b330: mov qword ptr [rsi + rbx], rcx
    *(uint64_t*)0x7fff001fec80 = v3166;

    // 0x180b1b341: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0xa7;
    *(uint8_t*)0x7fff001fee26 = 0x51;
    *(uint8_t*)0x7fff001fee25 = 0xde;
    *(uint8_t*)0x7fff001fee24 = 0x3a;
    *(uint8_t*)0x7fff001fee23 = 0xc1;
    *(uint8_t*)0x7fff001fee22 = 0x4b;
    *(uint8_t*)0x7fff001fee21 = 0x8f;
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x180b1b360: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1b39d: mov ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x180b1b3c8: mov ecx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x180b1b401: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x180b1b440: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180b1b4ab: movdqu xmmword ptr [r8 + r9], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x180b1b4bf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t463;
    *(uint8_t*)0x7fff001fed76 = t464;
    *(uint8_t*)0x7fff001fed75 = t465;
    *(uint8_t*)0x7fff001fed74 = t466;
    *(uint8_t*)0x7fff001fed73 = t467;
    *(uint8_t*)0x7fff001fed72 = t468;
    *(uint8_t*)0x7fff001fed71 = t469;
    *(uint64_t*)0x7fff001fed70 = v3655;

    // 0x180b1b4d0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t470;
    *(uint8_t*)0x7fff001fed6e = t471;
    *(uint8_t*)0x7fff001fed6d = t472;
    *(uint8_t*)0x7fff001fed6c = t473;
    *(uint8_t*)0x7fff001fed6b = t474;
    *(uint8_t*)0x7fff001fed6a = t475;
    *(uint8_t*)0x7fff001fed69 = t476;
    *(uint64_t*)0x7fff001fed68 = v3677;

    // 0x180b1b4da: mov r14d, r13d
    *(bytes<0>*)<sym> = t477;

    // 0x180b1b4dd: neg r14d
    *(bytes<0>*)<sym> = t478;

    // 0x180b1b4e9: and r14d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x180b1b4ec: mov dword ptr [rbp - 0x50], r14d
    *(uint8_t*)0x7fff001fede3 = t480;
    *(uint8_t*)0x7fff001fede2 = t481;
    *(uint8_t*)0x7fff001fede1 = t482;
    *(uint32_t*)0x7fff001fede0 = v3720;

    // 0x180b1b4f4: lea r15d, [r8 + r10]
    *(bytes<0>*)<sym> = t483;

    // 0x180b1b4fb: neg r8d
    *(bytes<0>*)<sym> = t484;

    // 0x180b1b4fe: and r8d, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x180b1b504: mov dword ptr [rbp - 0x18], r8d
    *(uint8_t*)0x7fff001fee1b = t486;
    *(uint8_t*)0x7fff001fee1a = t487;
    *(uint8_t*)0x7fff001fee19 = t488;
    *(uint32_t*)0x7fff001fee18 = v3751;

    // 0x180b1b50e: sub r8d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x180b1b511: and r8d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x180b1b514: cmp r8d, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x180b1b51a: sbb r8d, 0
    *(bytes<0>*)<sym> = t492;

    // 0x180b1b51e: neg r8d
    *(bytes<0>*)<sym> = t493;

    // 0x180b1b521: and r8d, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x180b1b524: test r13d, r13d
    *(bytes<0>*)<sym> = v3751;

    // 0x180b1b538: cmp r8d, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x180b1b53b: mov r8d, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x180b1b554: mov r14d, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x180b1b57c: movzx esi, sil
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x180b1b580: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t500;
    *(uint8_t*)0x7fff001fedc6 = t501;
    *(uint8_t*)0x7fff001fedc5 = t502;
    *(uint8_t*)0x7fff001fedc4 = t503;
    *(uint8_t*)0x7fff001fedc3 = t504;
    *(uint8_t*)0x7fff001fedc2 = t505;
    *(uint8_t*)0x7fff001fedc1 = t506;
    *(uint64_t*)0x7fff001fedc0 = v3975;

    // 0x180b1b592: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x6b2d0475dd9ac33;

    // 0x180b1b5a5: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x6b2d0475dd9ac34;

    // 0x180b1b5af: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4025;

    // 0x180b1b620: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4143;

    // 0x180b1b62b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4180;

    // 0x180b1b633: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x180b1b657: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x180b1b684: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180b1b6ac: mov ecx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x180b1b6dc: mov ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x180b1b71c: mov ecx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x180b1b75c: mov ecx, edi
    *(bytes<0>*)<sym> = t510;

    // 0x180b1b790: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t511;
    *(uint8_t*)0x7fff001fed66 = t512;
    *(uint8_t*)0x7fff001fed65 = t513;
    *(uint8_t*)0x7fff001fed64 = t514;
    *(uint8_t*)0x7fff001fed63 = t515;
    *(uint8_t*)0x7fff001fed62 = t516;
    *(uint8_t*)0x7fff001fed61 = t517;
    *(uint64_t*)0x7fff001fed60 = v4338;

    // 0x180b1b797: sub eax, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x180b1b79f: and eax, edx
    *(bytes<0>*)<sym> = t519;

    // 0x180b1b7a1: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t520;

    // 0x180b1b7a4: sbb r15d, 0
    *(bytes<0>*)<sym> = t521;

    // 0x180b1b7a8: neg r15d
    *(bytes<0>*)<sym> = t522;

    // 0x180b1b7ab: and r15d, edx
    *(bytes<0>*)<sym> = t523;

    // 0x180b1b7b4: cmp r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t524;

    // 0x180b1b7c7: lea eax, [r11 + 1]
    *(bytes<0>*)<sym> = t525;

    // 0x180b1b7cd: and edx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x180b1b7d0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t527;
    *(uint8_t*)0x7fff001fece6 = t528;
    *(uint8_t*)0x7fff001fece5 = t529;
    *(uint8_t*)0x7fff001fece4 = t530;
    *(uint8_t*)0x7fff001fece3 = t531;
    *(uint8_t*)0x7fff001fece2 = t532;
    *(uint8_t*)0x7fff001fece1 = t533;
    *(uint64_t*)0x7fff001fece0 = v4750;

    // 0x180b1b7d7: cmp edx, 1
    *(bytes<0>*)<sym> = t534;

    // 0x180b1b7e1: adc edx, 0
    *(bytes<0>*)<sym> = t535;

    // 0x180b1b7e4: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t536;
    *(uint8_t*)0x7fff001fecee = t537;
    *(uint8_t*)0x7fff001feced = t538;
    *(uint8_t*)0x7fff001fecec = t539;
    *(uint8_t*)0x7fff001feceb = t540;
    *(uint8_t*)0x7fff001fecea = t541;
    *(uint8_t*)0x7fff001fece9 = t542;
    *(uint64_t*)0x7fff001fece8 = v4779;

    // 0x180b1b7eb: or eax, edx
    *(bytes<0>*)<sym> = t543;

    // 0x180b1b7ed: and eax, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x180b1b7f0: cmp eax, 1
    *(bytes<0>*)<sym> = t545;

    // 0x180b1b7fc: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2e = t546;

    // 0x180b1b804: mov edx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x180b1b826: movzx ecx, al
    *(bytes<0>*)<sym> = t548;

    // 0x180b1b8cc: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5091;

    // 0x180b1b8f5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5139;

    // 0x180b1b933: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5215;

    // 0x180b1b93d: cmp rdx, rax
    *(bytes<0>*)<sym> = v5233;

    // 0x180b1b944: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b1b959: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5294;

    // 0x180b1b976: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t549;
    *(uint8_t*)0x7fff001fee1e = t550;
    *(uint8_t*)0x7fff001fee1d = t551;
    *(uint8_t*)0x7fff001fee1c = t552;
    *(uint8_t*)0x7fff001fee1b = t553;
    *(uint8_t*)0x7fff001fee1a = t554;
    *(uint8_t*)0x7fff001fee19 = t555;
    *(uint64_t*)0x7fff001fee18 = v5326;

    // 0x180b1b982: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5345;

    // 0x180b1b9ab: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v5379;

    // 0x180b1b9af: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5204;

    // 0x180b1b9c1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5416;

    // 0x180b1b9d5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5431;

    // 0x180b1b9dc: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1ba4e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5457;

    // 0x180b1ba5d: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180b1ba7d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5648;

    // 0x180b1ba97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc8f699762e9be5e4;

    // 0x180b1baa1: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5696;

    // 0x180b1bae6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x92470dc79e68e0d5;

    // 0x180b1baef: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180b1bb3e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6901b7af0de13e87;

    // 0x180b1bb46: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180b1bb84: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5670;

    // 0x180b1bba1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6012;

    // 0x180b1bbad: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6034;

    // 0x180b1bc43: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6209;

    // 0x180b1bc4b: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6222;

    // 0x180b1bc61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf793fe8845eb4415;

    // 0x180b1bc67: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6261;

    // 0x180b1bcad: cmp r9, rax
    *(bytes<0>*)<sym> = 0x31340bbe9a414d59;

    // 0x180b1bcb4: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b1bcff: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb78598dc76049f62;

    // 0x180b1bd08: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180b1bd3d: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x53;
    *(uint8_t*)0x7fff001fecfe = 0xca;
    *(uint8_t*)0x7fff001fecfd = 0x75;
    *(uint8_t*)0x7fff001fecfc = 0xfc;
    *(uint8_t*)0x7fff001fecfb = 0xbf;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x10;
    *(uint64_t*)0x7fff001fecf8 = v6513;

    // 0x180b1bd9f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6623;

    // 0x180b1bda6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x180b1bde2: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b1bdea: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b1be05: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1be1b: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1be5d: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1be64: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b1be7e: mov byte ptr [rsi + r9], r8b
    *(uint8_t*)0x7fff001ff037 = t570;
    *(uint8_t*)0x7fff001ff037 = t570;

    // 0x180b1bea7: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1bef0: mov ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x180b1bf26: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x180b1bf66: mov ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x180b1bfa9: mov ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x180b1bfd3: movzx ecx, byte ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t575;

    // 0x180b1bfd7: and edx, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x180b1bfd9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t577;
    *(uint8_t*)0x7fff001fee0e = t578;
    *(uint8_t*)0x7fff001fee0d = t579;
    *(uint8_t*)0x7fff001fee0c = t580;
    *(uint8_t*)0x7fff001fee0b = t581;
    *(uint8_t*)0x7fff001fee0a = t582;
    *(uint8_t*)0x7fff001fee09 = t583;
    *(uint64_t*)0x7fff001fee08 = v7415;

    // 0x180b1bfec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7447;

    // 0x180b1bffa: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7467;

    // 0x180b1c008: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t584;
    *(uint8_t*)0x7fff001fedbe = t585;
    *(uint8_t*)0x7fff001fedbd = t586;
    *(uint8_t*)0x7fff001fedbc = t587;
    *(uint8_t*)0x7fff001fedbb = t588;
    *(uint8_t*)0x7fff001fedba = t589;
    *(uint8_t*)0x7fff001fedb9 = t590;
    *(uint64_t*)0x7fff001fedb8 = v7487;

    // 0x180b1c039: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7575;

    // 0x180b1c047: mov ecx, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x180b1c04a: and ecx, 0x4ac52a
    *(bytes<0>*)<sym> = t592;

    // 0x180b1c054: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x32;

    // 0x180b1c05c: lea ecx, [rsi + rcx*2]
    *(bytes<0>*)<sym> = t593;

    // 0x180b1c064: add ebx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x180b1c066: and ebx, r14d
    *(bytes<0>*)<sym> = t595;

    // 0x180b1c069: neg ecx
    *(bytes<0>*)<sym> = t596;

    // 0x180b1c06b: add ecx, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x180b1c06e: add ecx, 0x104ac52a
    *(bytes<0>*)<sym> = t598;

    // 0x180b1c074: and ecx, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x180b1c088: and r10d, 0xcab69eb
    *(bytes<0>*)<sym> = t600;

    // 0x180b1c092: cmp ebx, esi
    *(bytes<0>*)<sym> = t601;

    // 0x180b1c09b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x180b1c0b3: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7755;

    // 0x180b1c0b7: add r14d, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x180b1c0bf: lea ebx, [r14 + rsi]
    *(bytes<0>*)<sym> = t604;

    // 0x180b1c0c6: sub ebx, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x180b1c0c9: sub ebx, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x180b1c0db: and r15d, edx
    *(bytes<0>*)<sym> = t607;

    // 0x180b1c0de: and r13d, edx
    *(bytes<0>*)<sym> = t608;

    // 0x180b1c0ef: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t609;

    // 0x180b1c0fd: cmp r15d, esi
    *(bytes<0>*)<sym> = t610;

    // 0x180b1c107: cmp r13d, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x180b1c10e: add r10d, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x180b1c111: neg r10d
    *(bytes<0>*)<sym> = t613;

    // 0x180b1c114: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t614;

    // 0x180b1c132: movzx esi, sil
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x180b1c1d5: lea r14d, [rdx + 0x28]
    *(bytes<0>*)<sym> = t617;

    // 0x180b1c1de: and r14d, edx
    *(bytes<0>*)<sym> = t618;

    // 0x180b1c1e3: cmp r14d, 0x28
    *(bytes<0>*)<sym> = t619;

    // 0x180b1c1f2: add edx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x180b1c1fe: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t621;

    // 0x180b1c211: movzx esi, sil
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x180b1c237: movzx esi, byte ptr [rbp - 2]
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t624;

    // 0x180b1c2a9: cmp r11, r13
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b1c2ba: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b1c2c8: mov qword ptr [rbx], r13
    *(uint8_t*)0x7fff001fee47 = t625;
    *(uint8_t*)0x7fff001fee46 = t626;
    *(uint8_t*)0x7fff001fee45 = t627;
    *(uint8_t*)0x7fff001fee44 = t628;
    *(uint8_t*)0x7fff001fee43 = t629;
    *(uint8_t*)0x7fff001fee42 = t630;
    *(uint8_t*)0x7fff001fee41 = t631;
    *(uint64_t*)0x7fff001fee40 = v8504;

    // 0x180b1c2cb: mov qword ptr [rbx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t632;
    *(uint8_t*)0x7fff001fee7e = t633;
    *(uint8_t*)0x7fff001fee7d = t634;
    *(uint8_t*)0x7fff001fee7c = t635;
    *(uint8_t*)0x7fff001fee7b = t636;
    *(uint8_t*)0x7fff001fee7a = t637;
    *(uint8_t*)0x7fff001fee79 = t638;
    *(uint64_t*)0x7fff001fee78 = v7597;

    // 0x180b1c2cf: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t639;
    *(uint8_t*)0x7fff001feebe = t640;
    *(uint8_t*)0x7fff001feebd = t641;
    *(uint8_t*)0x7fff001feebc = t642;
    *(uint8_t*)0x7fff001feebb = t643;
    *(uint8_t*)0x7fff001feeba = t644;
    *(uint8_t*)0x7fff001feeb9 = t645;
    *(uint64_t*)0x7fff001feeb8 = v8183;

    // 0x180b1c2db: cmp r15, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1c2e4: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1c31a: cmp rax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1c386: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t646;
    *(uint8_t*)0x7fff001feec6 = t647;
    *(uint8_t*)0x7fff001feec5 = t648;
    *(uint8_t*)0x7fff001feec4 = t649;
    *(uint8_t*)0x7fff001feec3 = t650;
    *(uint8_t*)0x7fff001feec2 = t651;
    *(uint8_t*)0x7fff001feec1 = t652;
    *(uint64_t*)0x7fff001feec0 = v8802;

    // 0x180b1c3de: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t653;
    *(uint8_t*)0x7fff001fef0e = t654;
    *(uint8_t*)0x7fff001fef0d = t655;
    *(uint8_t*)0x7fff001fef0c = t656;
    *(uint8_t*)0x7fff001fef0b = t657;
    *(uint8_t*)0x7fff001fef0a = t658;
    *(uint8_t*)0x7fff001fef09 = t659;
    *(uint64_t*)0x7fff001fef08 = v8913;

    // 0x180b1c3e5: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t660;
    *(uint8_t*)0x7fff001fef36 = t661;
    *(uint8_t*)0x7fff001fef35 = t662;
    *(uint8_t*)0x7fff001fef34 = t663;
    *(uint8_t*)0x7fff001fef33 = t664;
    *(uint8_t*)0x7fff001fef32 = t665;
    *(uint8_t*)0x7fff001fef31 = t666;
    *(uint64_t*)0x7fff001fef30 = v8787;

    // 0x180b1c4a9: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t667;
    *(uint8_t*)0x7fff001fef66 = t668;
    *(uint8_t*)0x7fff001fef65 = t669;
    *(uint8_t*)0x7fff001fef64 = t670;
    *(uint8_t*)0x7fff001fef63 = t671;
    *(uint8_t*)0x7fff001fef62 = t672;
    *(uint8_t*)0x7fff001fef61 = t673;
    *(uint64_t*)0x7fff001fef60 = v8959;

    // 0x180b1c515: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t674;
    *(uint8_t*)0x7fff001fefb6 = t675;
    *(uint8_t*)0x7fff001fefb5 = t676;
    *(uint8_t*)0x7fff001fefb4 = t677;
    *(uint8_t*)0x7fff001fefb3 = t678;
    *(uint8_t*)0x7fff001fefb2 = t679;
    *(uint8_t*)0x7fff001fefb1 = t680;
    *(uint64_t*)0x7fff001fefb0 = v9080;

    // 0x180b1c561: mov qword ptr [rbx + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t681;
    *(uint8_t*)0x7fff001fefbe = t682;
    *(uint8_t*)0x7fff001fefbd = t683;
    *(uint8_t*)0x7fff001fefbc = t684;
    *(uint8_t*)0x7fff001fefbb = t685;
    *(uint8_t*)0x7fff001fefba = t686;
    *(uint8_t*)0x7fff001fefb9 = t687;
    *(uint64_t*)0x7fff001fefb8 = v9131;

    // 0x180b1c568: mov qword ptr [rbx + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9368;

    // 0x180b1c56f: mov qword ptr [rbx + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9376;

    // 0x180b1c606: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0xc9;
    *(uint64_t*)0x7fff001fefd8 = v9551;

    // 0x180b1c617: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x7f;
    *(uint8_t*)0x7fff001fefe6 = 0x5;
    *(uint8_t*)0x7fff001fefe5 = 0xb;
    *(uint8_t*)0x7fff001fefe4 = 0x25;
    *(uint8_t*)0x7fff001fefe3 = 0x7f;
    *(uint8_t*)0x7fff001fefe2 = 0x53;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint64_t*)0x7fff001fefe0 = v9570;

    // 0x180b1c61e: mov qword ptr [rbx + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0xcf;
    *(uint8_t*)0x7fff001fefee = 0xaf;
    *(uint8_t*)0x7fff001fefed = 0xb7;
    *(uint8_t*)0x7fff001fefec = 0x80;
    *(uint8_t*)0x7fff001fefeb = 0xf2;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0xab;
    *(uint64_t*)0x7fff001fefe8 = v9465;
```
