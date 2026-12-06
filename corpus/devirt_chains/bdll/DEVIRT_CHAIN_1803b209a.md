# Devirtualized pseudocode — chain bdll_1803b209a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b209a` |
| seed | `0x698d74889c9d634f` |
| insns_emulated | `10000` |
| expected_insns | `2248` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a873f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3329 |
| raw mem_writes | 15740 |
| stmts after lifting | 19069 |
| constant-only writes before fold | 16955 |
| constant-only writes after fold  | 16955 |
| byte-stores coalesced | 311 |
| stmts killed by DCE | 16048 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a8741
```

## CSE common sub-expressions

```
    t1 = (v3365 * v3352)
    t2 = zext<?>(v3371)
    t3 = (v3376 ^ v3374)
    t4 = (v3378 * v3374)
    t5 = (v3406 >> 0xe)
    t6 = (v3427 >> 0x20)
    t7 = zext<?>(v3436)
    t8 = (v3429 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
    t9 = (v3448 ^ v3446)
   t10 = (v3450 * v3446)
   t11 = (v3461 >> 0xe)
   t12 = (v3439 ^ v3385)
   t13 = (v3472 * v3374)
   t14 = (v3483 >> 0x20)
   t15 = zext<?>(v3492)
   t16 = (v3485 >> (zext<64>(extract<7:0>(v3465)) & 0x3f))
   t17 = (v3495 ^ v3457)
   t18 = (v3502 * v3446)
   t19 = (v3479 ^ v3509)
   t20 = (v3522 ^ v3520)
   t21 = (v3524 * v3520)
   t22 = (v3535 >> 0xe)
   t23 = (v3552 ^ v3513)
   t24 = (v3561 >> 0x20)
   t25 = zext<?>(v3570)
   t26 = (v3563 >> (zext<64>(extract<7:0>(v3545)) & 0x3f))
   t27 = (v3573 ^ v3531)
   t28 = (v3580 * v3520)
   t29 = (v3587 ^ v3509)
   t30 = (v3372 ^ v3598)
   t31 = (v3600 * v3598)
   t32 = (v3611 >> 0xe)
   t33 = (v3622 ^ v3591)
   t34 = (v3624 | v3554)
   t35 = (v3638 >> 0x20)
   t36 = zext<?>(v3647)
   t37 = (v3640 >> (zext<64>(extract<7:0>(v3615)) & 0x3f))
   t38 = (v3650 ^ v3607)
   t39 = (v3657 * v3598)
   t40 = (v3664 ^ v3509)
   t41 = (v3675 ^ v3668)
   t42 = (v3799 + v3778)
   t43 = (v3677 | v3631)
   t44 = concat(extract<63:8>(v3845), ((v3850 == 0) ? 0x1 : 0x0))
   t45 = zext<?>(v3854)
   t46 = zext<?>(v3857)
   t47 = zext<?>(v3876)
   t48 = zext<?>(v3879)
   t49 = zext<?>(v3891)
   t50 = zext<?>(v3899)
   t51 = zext<?>(v3902)
   t52 = zext<?>(v3910)
   t53 = zext<?>(v3924)
   t54 = concat(extract<63:16>(v3880), (extract<15:0>(v3879) + zext<?>(v3934)))
   t55 = zext<?>(v3948)
   t56 = zext<?>(v3957)
   t57 = concat(extract<63:8>(v3858), ((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)))
   t58 = concat(extract<63:8>(v3858), (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))
   t59 = zext<?>(v4000)
   t60 = zext<?>(v4003)
   t61 = concat(extract<63:8>(v4011), (extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)))
   t62 = concat(extract<63:8>(v4011), ((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)))
   t63 = concat(extract<63:8>(v4011), (((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)))
   t64 = concat(extract<63:8>(v4011), ~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))))
   t65 = concat(extract<63:8>(v4011), (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0)))
   t66 = concat(extract<63:8>(v4043), (extract<7:0>(v4003) ^ (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0))))
   t67 = concat(extract<63:8>(v4043), ((extract<7:0>(v4003) ^ (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4003)))
   t68 = concat(extract<63:8>(v4043), (((extract<7:0>(v4003) ^ (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4003)) ^ (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0))))
   t69 = zext<?>(v4085)
   t70 = (v3419 * v4086)
   t71 = (v4069 + v4099)
   t72 = concat(extract<63:8>(v4004), 0x1)
   t73 = concat(extract<63:8>(v4004), 0x0)
   t74 = (v6608 * v6626)
   t75 = (v6628 + v6618)
   t76 = zext<?>(v6661)
   t77 = zext<?>(v6664)
   t78 = zext<?>(v6694)
   t79 = zext<?>(v6697)
   t80 = concat(0x0, (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6722)
   t82 = (v6731 << 0x1d)
   t83 = (v6665 | v6741)
   t84 = zext<?>(v6755)
   t85 = concat(0x0, (((~(v6774) & ~(v6778)) == 1) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v6756), ((v6787 == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, ((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) & ((v6787 == 1) ? 0x1 : 0x0)))
   t88 = concat(0x0, (((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) & ((v6787 == 1) ? 0x1 : 0x0)) | (((~(v6774) & ~(v6778)) == 1) ? 0x1 : 0x0)))
   t89 = zext<?>(v6814)
   t90 = (v6815 << 0x3a)
   t91 = (v6748 & v6824)
   t92 = (v6826 | v6817)
   t93 = (v6604 - v6833)
   t94 = (v6833 - v6848)
   t95 = (v6840 * v6626)
   t96 = (v6858 + v6850)
   t97 = zext<?>(v6870)
   t98 = concat(extract<63:8>(v6871), (extract<7:0>(v6659) | 0x3))
   t99 = concat(extract<63:8>(v6659), (extract<7:0>(v6659) + 0x3))
  t100 = zext<?>(v6888)
  t101 = concat(extract<63:8>(v6659), ((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)))
  t102 = concat(extract<63:8>(v6889), ((extract<7:0>(v6659) + 0x3) & 0x7))
  t103 = zext<?>(v6932)
  t104 = concat(extract<63:8>(v6933), (((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)) & 0x7))
  t105 = concat(extract<63:8>(v6659), (((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)) << 0x3))
  t106 = concat(0x7fff001fed, ((v6951 == 1) ? 0x1 : 0x0))
  t107 = concat(0x7fff001fed, (((v6951 == 1) ? 0x1 : 0x0) - zext<?>(v6961)))
  t108 = concat(0x7fff001fed, ((((v6951 == 1) ? 0x1 : 0x0) - zext<?>(v6961)) << 0x6))
  t109 = concat(extract<63:8>(v6659), ((((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)) << 0x3) & 0x38))
  t110 = concat(extract<63:8>(v6659), (((((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)) << 0x3) & 0x38) | ((((v6951 == 1) ? 0x1 : 0x0) - zext<?>(v6961)) << 0x6)))
  t111 = zext<?>(v6996)
  t112 = zext<?>(v6999)
  t113 = concat(extract<63:8>(v7007), (extract<7:0>(v6999) & 0xa9))
  t114 = zext<?>(v7016)
  t115 = concat(extract<63:8>(v7017), extract<7:0>((v7009 + v7009)))
  t116 = zext<?>(v7027)
  t117 = concat(extract<63:8>(v7028), (extract<7:0>((v7000 + v6908)) - extract<7:0>((v7009 + v7009))))
  t118 = concat(extract<63:8>(v7030), (extract<7:0>((v7000 + v6908)) & 0x7))
  t119 = zext<?>(v7058)
  t120 = zext<?>(v7066)
  t121 = zext<?>(v7076)
  t122 = concat(extract<63:8>(v7077), ((extract<7:0>(v6999) & 0xa9) >> 0x2))
  t123 = concat(0x1fffff, (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v7028), ((extract<7:0>((v7000 + v6908)) - extract<7:0>((v7009 + v7009))) & 0x7))
  t125 = concat(0x0, (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v7067), (extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)))
  t127 = zext<?>(v7121)
  t128 = concat(extract<63:8>(v7067), ((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)))
  t129 = concat(extract<63:8>(v7067), (((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)))
  t130 = zext<?>(v7140)
  t131 = concat(extract<63:8>(v7067), ((((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) << 0x3))
  t132 = concat(extract<63:8>(v7067), (((((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7000 + v6908)) - extract<7:0>((v7009 + v7009))) & 0x7)))
  t133 = concat(extract<63:8>(v7122), ((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) & 0x7))
  t134 = concat(extract<63:8>(v7141), ((((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) & 0x7))
  t135 = concat(extract<63:8>(v7000), (extract<7:0>(v6999) >> 0x6))
  t136 = concat(extract<63:8>(v7007), ((extract<7:0>(v6999) & 0xa9) >> 0x5))
  t137 = concat(0x0, (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v7059), (extract<7:0>(v7058) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v7059), ((v7217 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v7059), (((v7217 == 1) ? 0x1 : 0x0) & (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v7059), ((((v7217 == 1) ? 0x1 : 0x0) & (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) | (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v7077), (((extract<7:0>(v6999) & 0xa9) >> 0x2) + (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v7077), -((((extract<7:0>(v6999) & 0xa9) >> 0x2) + (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0))))
  t145 = concat(extract<63:8>(v7077), ((v7266 == 1) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v7077), (((v7266 == 1) ? 0x1 : 0x0) & (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v7077), ((((v7266 == 1) ? 0x1 : 0x0) & (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) | (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v7077), (((((v7266 == 1) ? 0x1 : 0x0) & (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) | (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6999) & 0xa9) >> 0x5)))
  t149 = concat(extract<63:8>(v7000), ((extract<7:0>(v6999) >> 0x6) + 0x2))
  t150 = concat(extract<63:8>(v7000), (((extract<7:0>(v6999) >> 0x6) + 0x2) + ((((v7217 == 1) ? 0x1 : 0x0) & (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) | (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))))
  t151 = concat(extract<63:8>(v7000), ((((extract<7:0>(v6999) >> 0x6) + 0x2) + ((((v7217 == 1) ? 0x1 : 0x0) & (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) | (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))) - (((((v7266 == 1) ? 0x1 : 0x0) & (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) | (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6999) & 0xa9) >> 0x5))))
  t152 = concat(extract<63:8>(v7000), (((((extract<7:0>(v6999) >> 0x6) + 0x2) + ((((v7217 == 1) ? 0x1 : 0x0) & (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) | (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))) - (((((v7266 == 1) ? 0x1 : 0x0) & (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) | (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6999) & 0xa9) >> 0x5))) << 0x6))
  t153 = concat(extract<63:8>(v7067), ((((((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7000 + v6908)) - extract<7:0>((v7009 + v7009))) & 0x7)) & 0x3f))
  t154 = concat(extract<63:8>(v7067), (((((((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7000 + v6908)) - extract<7:0>((v7009 + v7009))) & 0x7)) & 0x3f) | (((((extract<7:0>(v6999) >> 0x6) + 0x2) + ((((v7217 == 1) ? 0x1 : 0x0) & (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) | (((~(v7196) & ~(v7200)) == 1) ? 0x1 : 0x0))) - (((((v7266 == 1) ? 0x1 : 0x0) & (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) | (((~(v7237) & ~(v7241)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6999) & 0xa9) >> 0x5))) << 0x6)))
  t155 = zext<?>(v7343)
  t156 = zext<?>(v7346)
  t157 = zext<?>(v7349)
  t158 = zext<?>(v7359)
  t159 = zext<?>(v7364)
  t160 = zext<?>(v7377)
  t161 = zext<?>(v7385)
  t162 = zext<?>(v7393)
  t163 = zext<?>(v7403)
  t164 = zext<?>(v7413)
  t165 = concat(extract<63:16>(v7404), (extract<15:0>(v7403) + zext<?>(v7425)))
  t166 = zext<?>(v7439)
  t167 = zext<?>(v7442)
  t168 = concat(extract<63:16>(v7404), ((extract<15:0>(v7403) + zext<?>(v7425)) - zext<?>(v7452)))
  t169 = zext<?>(v7466)
  t170 = zext<?>(v7469)
  t171 = zext<?>(v7477)
  t172 = zext<?>(v7485)
  t173 = zext<?>(v7493)
  t174 = concat(extract<63:8>(v7394), (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:16>(v7394), (zext<16>((((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) * 0x71))
  t176 = concat(extract<63:8>(v7511), ((extract<7:0>((zext<16>((((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) * 0x71)) + extract<7:0>(v7493)) + zext<?>(v7517)))
  t177 = zext<?>(v7532)
  t178 = zext<?>(v7535)
  t179 = zext<?>(v7545)
  t180 = zext<?>(v7553)
  t181 = (v7591 * v4086)
  t182 = (v7609 + v7617)
  t183 = zext<?>(v7637)
  t184 = zext<?>(v7645)
  t185 = zext<?>(v7648)
  t186 = zext<?>(v7671)
  t187 = zext<?>(v7688)
  t188 = concat(extract<63:16>(v7672), (extract<15:0>(v7671) + zext<?>(v7698)))
  t189 = zext<?>(v7712)
  t190 = zext<?>(v7715)
  t191 = zext<?>(v7723)
  t192 = zext<?>(v7731)
  t193 = zext<?>(v7741)
  t194 = concat(extract<63:8>(v7764), (extract<7:0>(v7741) + zext<?>(v7758)))
  t195 = zext<?>(v7775)
  t196 = zext<?>(v7778)
  t197 = zext<?>(v7786)
  t198 = zext<?>(v7794)
  t199 = concat(0x33b91c3e085, (0x1 | v4096))
  t200 = zext<?>(v8173)
  t201 = (v8174 * v7899)
  t202 = (v8192 + v8176)
  t203 = concat(extract<63:8>(v9327), 0x0)
  t204 = (v10150 - v10124)
  t205 = (v10152 - v10130)
  t206 = (v10184 + v10182)
  t207 = (v10305 * v7795)
  t208 = zext<?>(v10514)
  t209 = zext<?>(v10517)
  t210 = zext<?>(v10545)
  t211 = concat(0x0, (((~(v10582) & ~(v10586)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v10592)
  t213 = zext<?>(v10601)
  t214 = zext<?>(v10612)
  t215 = zext<?>(v10620)
  t216 = zext<?>(v10628)
  t217 = concat(0x0, (0xe7 + v7753))
  t218 = concat(extract<63:8>(v10546), (((~(v10653) & ~(v10657)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x94072602e0badd, ((v10683 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, ((((~(v10582) & ~(v10586)) == 1) ? 0x1 : 0x0) & ((v10683 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, (((((~(v10582) & ~(v10586)) == 1) ? 0x1 : 0x0) & ((v10683 == 1) ? 0x1 : 0x0)) | (((~(v10653) & ~(v10657)) == 1) ? 0x1 : 0x0)))
  t222 = concat(0x0, ((((((~(v10582) & ~(v10586)) == 1) ? 0x1 : 0x0) & ((v10683 == 1) ? 0x1 : 0x0)) | (((~(v10653) & ~(v10657)) == 1) ? 0x1 : 0x0)) + (0xe7 + v7753)))
  t223 = zext<?>(v10711)
  t224 = zext<?>(v10720)
  t225 = zext<?>(v10723)
  t226 = zext<?>(v10731)
  t227 = (v10739 * v10732)
  t228 = (v10745 * v10732)
  t229 = (v10751 * v10753)
  t230 = (v10759 * v10753)
  t231 = (v10765 * v10753)
  t232 = (v10972 * v10974)
  t233 = (v10974 - v10980)
  t234 = (v10976 - v10980)
  t235 = (v11906 * v11880)
  t236 = (v11880 * v11892)
  t237 = (v16928 - v16880)
  t238 = (v17164 + v16930)
  t239 = (v17210 + v17202)
  t240 = (v20002 * v20004)
  t241 = (v20004 - v19976)
  t242 = (v20006 - v20024)
  t243 = zext<?>(v20070)
  t244 = zext<?>(v20073)
  t245 = zext<?>(v20090)
  t246 = zext<?>(v20195)
  t247 = zext<?>(v20200)
  t248 = zext<?>(v20208)
  t249 = zext<?>(v20217)
  t250 = zext<?>(v20220)
  t251 = zext<?>(v20229)
  t252 = (v20237 >> 0x19)
  t253 = (v20246 >> 0x18)
  t254 = zext<?>(v20255)
  t255 = concat(0x0, ((v20272 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((~(v20289) & ~(v20293)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v20297)
  t258 = zext<?>(v20308)
  t259 = zext<?>(v20313)
  t260 = zext<?>(v20321)
  t261 = zext<?>(v20330)
  t262 = zext<?>(v20339)
  t263 = (v20331 << 0x19)
  t264 = (v20230 | v20347)
  t265 = (v20361 >> 0x32)
  t266 = (v20068 >> 0x31)
  t267 = zext<?>(v20377)
  t268 = concat(0x0, ((v20394 == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, ((v20414 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v20418)
  t271 = zext<?>(v20426)
  t272 = zext<?>(v20434)
  t273 = zext<?>(v20442)
  t274 = concat(0x0, ((v20463 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v20467)
  t276 = concat(0x0, (((~(v20484) & ~(v20488)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v20492)
  t278 = zext<?>(v20500)
  t279 = zext<?>(v20509)
  t280 = zext<?>(v20518)
  t281 = (v20527 & v20354)
  t282 = (v20529 - v20040)
  t283 = zext<?>(v20552)
  t284 = (v20553 << 0x32)
  t285 = (v20544 + v20561)
  t286 = (v20730 - v20708)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2051)
  t337 = extract<55:48>(v2051)
  t338 = extract<47:40>(v2051)
  t339 = extract<39:32>(v2051)
  t340 = extract<31:24>(v2051)
  t341 = extract<23:16>(v2051)
  t342 = extract<15:8>(v2051)
  t343 = extract<63:56>(v2247)
  t344 = extract<55:48>(v2247)
  t345 = extract<47:40>(v2247)
  t346 = extract<39:32>(v2247)
  t347 = extract<31:24>(v2247)
  t348 = extract<23:16>(v2247)
  t349 = extract<15:8>(v2247)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v3352)
  t372 = extract<55:48>(v3352)
  t373 = extract<47:40>(v3352)
  t374 = extract<39:32>(v3352)
  t375 = extract<31:24>(v3352)
  t376 = extract<23:16>(v3352)
  t377 = extract<15:8>(v3352)
  t378 = extract<31:0>(v3367)
  t379 = extract<31:0>(v3410)
  t380 = extract<31:0>(v3465)
  t381 = extract<31:0>(v3545)
  t382 = extract<31:0>(v3615)
  t383 = extract<63:56>(v3801)
  t384 = extract<55:48>(v3801)
  t385 = extract<47:40>(v3801)
  t386 = extract<39:32>(v3801)
  t387 = extract<31:24>(v3801)
  t388 = extract<23:16>(v3801)
  t389 = extract<15:8>(v3801)
  t390 = (v3854 >> 0x18)
  t391 = (v3876 >> 0xc)
  t392 = (v3879 & 0xfff)
  t393 = (v3899 & 0xfff)
  t394 = extract<31:0>((0x1 + v3367))
  t395 = extract<63:56>(v3367)
  t396 = extract<55:48>(v3367)
  t397 = extract<47:40>(v3367)
  t398 = extract<39:32>(v3367)
  t399 = extract<31:24>(v3367)
  t400 = extract<23:16>(v3367)
  t401 = extract<15:8>(v3367)
  t402 = (v3910 & 0xfff)
  t403 = (extract<15:0>(v3924) - extract<15:0>(v3902))
  t404 = (extract<31:0>(v3940) + 0xff8)
  t405 = (v3948 & 0xfff)
  t406 = (extract<15:0>(v3957) - extract<15:0>(v3891))
  t407 = (v4000 >> 0x1f)
  t408 = (((extract<7:0>(v4003) ^ (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0))) & extract<7:0>(v4003)) ^ (~((((extract<7:0>(v4003) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7)) & extract<7:0>(v4003)) ^ (((extract<7:0>(v3857) + 0x71) + zext<?>(v3979)) >> 0x7))) & ((v3850 == 0) ? 0x1 : 0x0)))
  t409 = zext<?>(v4084)
  t410 = extract<63:56>(v4086)
  t411 = extract<55:48>(v4086)
  t412 = extract<47:40>(v4086)
  t413 = extract<39:32>(v4086)
  t414 = extract<31:24>(v4085)
  t415 = extract<23:16>(v4085)
  t416 = extract<15:8>(v4085)
  t417 = extract<63:56>(v4124)
  t418 = extract<55:48>(v4124)
  t419 = extract<47:40>(v4124)
  t420 = extract<39:32>(v4124)
  t421 = extract<31:24>(v4124)
  t422 = extract<23:16>(v4124)
  t423 = extract<15:8>(v4124)
  t424 = extract<63:56>(v4137)
  t425 = extract<55:48>(v4137)
  t426 = extract<47:40>(v4137)
  t427 = extract<39:32>(v4137)
  t428 = extract<31:24>(v4137)
  t429 = extract<23:16>(v4137)
  t430 = extract<15:8>(v4137)
  t431 = extract<63:56>(v4163)
  t432 = extract<55:48>(v4163)
  t433 = extract<47:40>(v4163)
  t434 = extract<39:32>(v4163)
  t435 = extract<31:24>(v4163)
  t436 = extract<23:16>(v4163)
  t437 = extract<15:8>(v4163)
  t438 = extract<63:56>(v4176)
  t439 = extract<55:48>(v4176)
  t440 = extract<47:40>(v4176)
  t441 = extract<39:32>(v4176)
  t442 = extract<31:24>(v4176)
  t443 = extract<23:16>(v4176)
  t444 = extract<15:8>(v4176)
  t445 = extract<31:0>(v6659)
  t446 = (v6661 & 0x1fffffff)
  t447 = (v6694 >> 0x1d)
  t448 = -(v6664)
  t449 = (v6697 + extract<31:0>(v6720))
  t450 = (v6722 & 0x1fffffff)
  t451 = -(v6755)
  t452 = (((((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0) & ((v6787 == 1) ? 0x1 : 0x0)) | (((~(v6774) & ~(v6778)) == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v6813)
  t454 = extract<31:0>(v6880)
  t455 = extract<31:0>(v6891)
  t456 = (((extract<7:0>(v6659) + 0x3) & 0x7) - 0x3)
  t457 = (((extract<7:0>(v6659) + 0x3) & 0x7) - (((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)) & 0x7))
  t458 = extract<31:0>(v6989)
  t459 = (0x84234a9 >> (zext<32>((((((extract<7:0>(v6659) + 0x3) - (extract<7:0>(v6659) | 0x3)) << 0x3) & 0x38) | ((((v6951 == 1) ? 0x1 : 0x0) - zext<?>(v6961)) << 0x6))) & 0x1f))
  t460 = extract<31:0>((v7009 + v7009))
  t461 = extract<31:0>((v7000 + v6908))
  t462 = (v6999 >> 0x3)
  t463 = extract<31:0>((v7059 + v7049))
  t464 = extract<31:0>(v7009)
  t465 = (0x1 - (extract<7:0>((v7000 + v6908)) & 0x7))
  t466 = (((extract<7:0>((v7000 + v6908)) - extract<7:0>((v7009 + v7009))) & 0x7) - (extract<7:0>((v7000 + v6908)) & 0x7))
  t467 = extract<31:0>(v7113)
  t468 = extract<31:0>(v7132)
  t469 = (0x5 - ((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) & 0x7))
  t470 = ((extract<7:0>(v7058) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) & 0x7)
  t471 = (((((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) - ((extract<7:0>(v6999) & 0xa9) >> 0x2)) - (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v7059 + v7049)) + (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0)) & 0x7))
  t472 = (-((((extract<7:0>(v6999) & 0xa9) >> 0x2) + (((~(v7105) & ~(v7109)) == 1) ? 0x1 : 0x0))) & 0x7)
  t473 = concat(v6902, v6903, v6904, v7338)
  t474 = extract<31:0>((v7344 + v6908))
  t475 = (0xa9 & v7343)
  t476 = extract<31:0>((v7350 * 0x2))
  t477 = (v7346 - v7359)
  t478 = (v7343 & 0xfff)
  t479 = (v7346 & 0xfff)
  t480 = (v7364 & 0xfff)
  t481 = (v7343 >> 0xc)
  t482 = (v7403 & 0xfff)
  t483 = (extract<15:0>(v7385) - extract<15:0>(v7377))
  t484 = extract<31:0>(v7431)
  t485 = (v7439 & 0xfff)
  t486 = (extract<15:0>(v7385) - extract<15:0>(v7393))
  t487 = extract<31:0>(v7458)
  t488 = (extract<31:0>(v7458) << 0xc)
  t489 = (v7469 | v7393)
  t490 = (v7466 & 0xfff)
  t491 = (v7343 >> 0x18)
  t492 = (extract<15:0>(v7485) - extract<15:0>(v7442))
  t493 = (extract<15:0>(v7442) - extract<15:0>(v7413))
  t494 = ((extract<7:0>((zext<16>((((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) * 0x71)) + extract<7:0>(v7493)) + zext<?>(v7517))
  t495 = zext<?>(v7531)
  t496 = (v7532 << 0x18)
  t497 = (v7477 & 0xffffff)
  t498 = (v7545 | v7535)
  t499 = extract<31:24>(v7553)
  t500 = extract<23:16>(v7553)
  t501 = extract<15:8>(v7553)
  t502 = (v7553 & 0xfff)
  t503 = extract<31:0>((0x1 + v7633))
  t504 = (v7645 & 0xfff)
  t505 = extract<63:56>(v7633)
  t506 = extract<55:48>(v7633)
  t507 = extract<47:40>(v7633)
  t508 = extract<39:32>(v7633)
  t509 = (v7553 >> 0xc)
  t510 = extract<31:24>(v7671)
  t511 = extract<23:16>(v7671)
  t512 = extract<15:8>(v7671)
  t513 = (v7671 & 0xfff)
  t514 = (extract<15:0>(v7648) - extract<15:0>(v7637))
  t515 = extract<31:0>(v7704)
  t516 = (extract<31:0>(v7704) << 0xc)
  t517 = (v7715 | v7648)
  t518 = (v7712 & 0xfff)
  t519 = (v7553 >> 0x18)
  t520 = extract<31:24>(v7741)
  t521 = extract<23:16>(v7741)
  t522 = extract<15:8>(v7741)
  t523 = extract<7:0>(v7741)
  t524 = (extract<15:0>(v7731) - extract<15:0>(v7688))
  t525 = (extract<7:0>(v7741) + zext<?>(v7758))
  t526 = zext<?>(v7774)
  t527 = (v7775 << 0x18)
  t528 = (v7723 & 0xffffff)
  t529 = (v7786 | v7778)
  t530 = extract<63:56>(v7795)
  t531 = extract<55:48>(v7795)
  t532 = extract<47:40>(v7795)
  t533 = extract<39:32>(v7795)
  t534 = extract<31:24>(v7794)
  t535 = extract<23:16>(v7794)
  t536 = extract<15:8>(v7794)
  t537 = (0x1 | v4096)
  t538 = zext<?>(v8172)
  t539 = extract<31:0>((v10505 + v10512))
  t540 = (v10514 + 0x739e1ce0)
  t541 = (v10517 & 0xfff)
  t542 = (0xcb7 - extract<15:0>(v10545))
  t543 = (v7671 + extract<31:0>(v10588))
  t544 = (0xe7864 + v10592)
  t545 = (0xfff & v10601)
  t546 = (v10601 << 0xc)
  t547 = (v10620 | v10545)
  t548 = (0x864 - extract<15:0>(v10612))
  t549 = (v10592 & 0xfff)
  t550 = (v10628 & 0xffffff)
  t551 = ((((((~(v10582) & ~(v10586)) == 1) ? 0x1 : 0x0) & ((v10683 == 1) ? 0x1 : 0x0)) | (((~(v10653) & ~(v10657)) == 1) ? 0x1 : 0x0)) + (0xe7 + v7753))
  t552 = zext<?>(v10719)
  t553 = (v10720 << 0x18)
  t554 = (v10711 | v10723)
  t555 = extract<63:56>(v11072)
  t556 = extract<55:48>(v11072)
  t557 = extract<47:40>(v11072)
  t558 = extract<39:32>(v11072)
  t559 = extract<31:24>(v11072)
  t560 = extract<23:16>(v11072)
  t561 = extract<15:8>(v11072)
  t562 = extract<63:56>(v11997)
  t563 = extract<55:48>(v11997)
  t564 = extract<47:40>(v11997)
  t565 = extract<39:32>(v11997)
  t566 = extract<31:24>(v11997)
  t567 = extract<23:16>(v11997)
  t568 = extract<15:8>(v11997)
  t569 = extract<63:56>(v13395)
  t570 = extract<55:48>(v13395)
  t571 = extract<47:40>(v13395)
  t572 = extract<39:32>(v13395)
  t573 = extract<31:24>(v13395)
  t574 = extract<23:16>(v13395)
  t575 = extract<15:8>(v13395)
  t576 = extract<63:56>(v13445)
  t577 = extract<55:48>(v13445)
  t578 = extract<47:40>(v13445)
  t579 = extract<39:32>(v13445)
  t580 = extract<31:24>(v13445)
  t581 = extract<23:16>(v13445)
  t582 = extract<15:8>(v13445)
  t583 = extract<63:56>(v14262)
  t584 = extract<55:48>(v14262)
  t585 = extract<47:40>(v14262)
  t586 = extract<39:32>(v14262)
  t587 = extract<31:24>(v14262)
  t588 = extract<23:16>(v14262)
  t589 = extract<15:8>(v14262)
  t590 = extract<63:56>(v14266)
  t591 = extract<55:48>(v14266)
  t592 = extract<47:40>(v14266)
  t593 = extract<39:32>(v14266)
  t594 = extract<31:24>(v14266)
  t595 = extract<23:16>(v14266)
  t596 = extract<15:8>(v14266)
  t597 = extract<63:56>(v14282)
  t598 = extract<55:48>(v14282)
  t599 = extract<47:40>(v14282)
  t600 = extract<39:32>(v14282)
  t601 = extract<31:24>(v14282)
  t602 = extract<23:16>(v14282)
  t603 = extract<15:8>(v14282)
  t604 = extract<63:56>(v14274)
  t605 = extract<55:48>(v14274)
  t606 = extract<47:40>(v14274)
  t607 = extract<39:32>(v14274)
  t608 = extract<31:24>(v14274)
  t609 = extract<23:16>(v14274)
  t610 = extract<15:8>(v14274)
  t611 = extract<63:56>(v14615)
  t612 = extract<55:48>(v14615)
  t613 = extract<47:40>(v14615)
  t614 = extract<39:32>(v14615)
  t615 = extract<31:24>(v14615)
  t616 = extract<23:16>(v14615)
  t617 = extract<15:8>(v14615)
  t618 = extract<63:56>(v14560)
  t619 = extract<55:48>(v14560)
  t620 = extract<47:40>(v14560)
  t621 = extract<39:32>(v14560)
  t622 = extract<31:24>(v14560)
  t623 = extract<23:16>(v14560)
  t624 = extract<15:8>(v14560)
  t625 = extract<63:56>(v14630)
  t626 = extract<55:48>(v14630)
  t627 = extract<47:40>(v14630)
  t628 = extract<39:32>(v14630)
  t629 = extract<31:24>(v14630)
  t630 = extract<23:16>(v14630)
  t631 = extract<15:8>(v14630)
  t632 = extract<63:56>(v14627)
  t633 = extract<55:48>(v14627)
  t634 = extract<47:40>(v14627)
  t635 = extract<39:32>(v14627)
  t636 = extract<31:24>(v14627)
  t637 = extract<23:16>(v14627)
  t638 = extract<15:8>(v14627)
  t639 = extract<63:56>(v14822)
  t640 = extract<55:48>(v14822)
  t641 = extract<47:40>(v14822)
  t642 = extract<39:32>(v14822)
  t643 = extract<31:24>(v14822)
  t644 = extract<23:16>(v14822)
  t645 = extract<15:8>(v14822)
  t646 = extract<63:56>(v14621)
  t647 = extract<55:48>(v14621)
  t648 = extract<47:40>(v14621)
  t649 = extract<39:32>(v14621)
  t650 = extract<31:24>(v14621)
  t651 = extract<23:16>(v14621)
  t652 = extract<15:8>(v14621)
  t653 = extract<63:56>(v14286)
  t654 = extract<55:48>(v14286)
  t655 = extract<47:40>(v14286)
  t656 = extract<39:32>(v14286)
  t657 = extract<31:24>(v14286)
  t658 = extract<23:16>(v14286)
  t659 = extract<15:8>(v14286)
  t660 = extract<63:56>(v14296)
  t661 = extract<55:48>(v14296)
  t662 = extract<47:40>(v14296)
  t663 = extract<39:32>(v14296)
  t664 = extract<31:24>(v14296)
  t665 = extract<23:16>(v14296)
  t666 = extract<15:8>(v14296)
  t667 = extract<63:56>(v16123)
  t668 = extract<55:48>(v16123)
  t669 = extract<47:40>(v16123)
  t670 = extract<39:32>(v16123)
  t671 = extract<31:24>(v16123)
  t672 = extract<23:16>(v16123)
  t673 = extract<15:8>(v16123)
  t674 = extract<63:56>(v16136)
  t675 = extract<55:48>(v16136)
  t676 = extract<47:40>(v16136)
  t677 = extract<39:32>(v16136)
  t678 = extract<31:24>(v16136)
  t679 = extract<23:16>(v16136)
  t680 = extract<15:8>(v16136)
  t681 = extract<63:56>(v16162)
  t682 = extract<55:48>(v16162)
  t683 = extract<47:40>(v16162)
  t684 = extract<39:32>(v16162)
  t685 = extract<31:24>(v16162)
  t686 = extract<23:16>(v16162)
  t687 = extract<15:8>(v16162)
  t688 = extract<63:56>(v16175)
  t689 = extract<55:48>(v16175)
  t690 = extract<47:40>(v16175)
  t691 = extract<39:32>(v16175)
  t692 = extract<31:24>(v16175)
  t693 = extract<23:16>(v16175)
  t694 = extract<15:8>(v16175)
  t695 = extract<63:56>(v16188)
  t696 = extract<55:48>(v16188)
  t697 = extract<47:40>(v16188)
  t698 = extract<39:32>(v16188)
  t699 = extract<31:24>(v16188)
  t700 = extract<23:16>(v16188)
  t701 = extract<15:8>(v16188)
  t702 = extract<63:56>(v17212)
  t703 = extract<55:48>(v17212)
  t704 = extract<47:40>(v17212)
  t705 = extract<39:32>(v17212)
  t706 = extract<31:24>(v17212)
  t707 = extract<23:16>(v17212)
  t708 = extract<15:8>(v17212)
  t709 = extract<31:0>(v20068)
  t710 = (v20070 & 0xb30ae)
  t711 = extract<31:0>((v20074 * 0x2))
  t712 = extract<31:0>((v20068 + v20066))
  t713 = (v20195 & 0x1ffffff)
  t714 = -(v20090)
  t715 = extract<31:0>((v20068 + v20209))
  t716 = (v20217 + 0xb30ae)
  t717 = (v20220 & 0x1ffffff)
  t718 = (extract<31:0>(v20248) & 0x1b82f6c)
  t719 = (v20200 - 0xb30ae)
  t720 = (v20229 - v20200)
  t721 = (extract<31:0>(v20239) + extract<31:0>(v20278))
  t722 = extract<31:0>((v20298 + v20306))
  t723 = (v20308 & 0x1ffffff)
  t724 = (v20308 - v20255)
  t725 = (v20321 - extract<31:0>(v20295))
  t726 = (0x1ffffff & v20330)
  t727 = (extract<31:0>(v20370) & 0x181d)
  t728 = (v20313 - 0x1dc17b6)
  t729 = (v20297 & 0x1ffffff)
  t730 = (extract<31:0>(v20416) & extract<31:0>(v20278))
  t731 = (v20418 | extract<31:0>(v20400))
  t732 = (v20255 | extract<31:0>(v20295))
  t733 = -(v20434)
  t734 = (v20442 & 0x1ffffff)
  t735 = (extract<31:0>(v20465) & extract<31:0>(v20295))
  t736 = (v20339 - v20313)
  t737 = (extract<31:0>(v20490) | v20467)
  t738 = (v20492 + v20377)
  t739 = (v20426 + extract<31:0>(v20363))
  t740 = (v20509 - v20500)
  t741 = (v20518 + 0xc0e)
  t742 = extract<63:56>(v20979)
  t743 = extract<55:48>(v20979)
  t744 = extract<47:40>(v20979)
  t745 = extract<39:32>(v20979)
  t746 = extract<31:24>(v20979)
  t747 = extract<23:16>(v20979)
  t748 = extract<15:8>(v20979)
  t749 = extract<63:56>(v21608)
  t750 = extract<55:48>(v21608)
  t751 = extract<47:40>(v21608)
  t752 = extract<39:32>(v21608)
  t753 = extract<31:24>(v21608)
  t754 = extract<23:16>(v21608)
  t755 = extract<15:8>(v21608)
  t756 = extract<63:56>(v21612)
  t757 = extract<55:48>(v21612)
  t758 = extract<47:40>(v21612)
  t759 = extract<39:32>(v21612)
  t760 = extract<31:24>(v21612)
  t761 = extract<23:16>(v21612)
  t762 = extract<15:8>(v21612)
  t763 = extract<63:56>(v21628)
  t764 = extract<55:48>(v21628)
  t765 = extract<47:40>(v21628)
  t766 = extract<39:32>(v21628)
  t767 = extract<31:24>(v21628)
  t768 = extract<23:16>(v21628)
  t769 = extract<15:8>(v21628)
  t770 = extract<63:56>(v21642)
  t771 = extract<55:48>(v21642)
  t772 = extract<47:40>(v21642)
  t773 = extract<39:32>(v21642)
  t774 = extract<31:24>(v21642)
  t775 = extract<23:16>(v21642)
  t776 = extract<15:8>(v21642)
  t777 = extract<63:56>(v21620)
  t778 = extract<55:48>(v21620)
  t779 = extract<47:40>(v21620)
  t780 = extract<39:32>(v21620)
  t781 = extract<31:24>(v21620)
  t782 = extract<23:16>(v21620)
  t783 = extract<15:8>(v21620)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c9981f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815f207a: mov rbp, rsp
    rbp = v2770;

    // 0x1815f208b: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1815f2093: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1815f209b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1815f20b5: mov r15, rdx
    r15 = v2826;

    // 0x1815f20d6: mov rdi, r11
    rdi = v2805;

    // 0x1815f20d9: xor rdi, rsi
    rdi = v2860;

    // 0x1815f20e0: mov rax, rdi
    rax = v2871;

    // 0x1815f20e8: mov rcx, r8
    rcx = v2803;

    // 0x1815f20eb: mov r12, r8
    r12 = v2803;

    // 0x1815f20f5: mov r14, rcx
    r14 = v2901;

    // 0x1815f20fc: mov rdx, rdi
    rdx = v2871;

    // 0x1815f2115: mov r9, rax
    r9 = v2942;

    // 0x1815f2126: mov r10, r11
    r10 = v2805;

    // 0x1815f2129: xor r10, r8
    r10 = v2962;

    // 0x1815f2130: mov rax, r10
    rax = v2973;

    // 0x1815f2149: mov r14, r9
    r14 = v2992;

    // 0x1815f214c: mov r9, r10
    r9 = v2973;

    // 0x1815f2170: mov rdi, r11
    rdi = v2805;

    // 0x1815f2173: xor rdi, rsi
    rdi = v3038;

    // 0x1815f217a: mov rax, rdi
    rax = v3060;

    // 0x1815f218f: mov r8, rdi
    r8 = v3060;

    // 0x1815f21de: mov r8, r11
    r8 = v2805;

    // 0x1815f21e1: xor r8, rdi
    r8 = v3186;

    // 0x1815f21e8: mov rax, r8
    rax = v3197;

    // 0x1815f21f0: mov r9, r8
    r9 = v3197;

    // 0x1815f222b: mov rcx, r13
    rcx = v2807;

    // 0x1815f2263: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x1815f226a: mov rax, qword ptr [rax + 0x38]
    rax = v2050;

    // 0x1815f227f: imul rsi, rax
    rsi = t1;

    // 0x1815f2283: mov r8d, esi
    r8 = t2;

    // 0x1815f2290: mov r11, r8
    r11 = v3372;

    // 0x1815f2293: xor r11, r9
    r11 = t3;

    // 0x1815f2296: imul r11, r9
    r11 = t4;

    // 0x1815f22a5: mov rax, r11
    rax = v3385;

    // 0x1815f22ab: shr rax, cl
    rax = t5;

    // 0x1815f22bb: mov r10, r11
    r10 = v3385;

    // 0x1815f22be: shr r10, 0x20
    r10 = t6;

    // 0x1815f22c2: mov ecx, eax
    rcx = t7;

    // 0x1815f22c4: shr r10, cl
    r10 = t8;

    // 0x1815f22d1: mov r14, r8
    r14 = v3372;

    // 0x1815f22d4: xor r14, rbx
    r14 = t9;

    // 0x1815f22d7: imul r14, rbx
    r14 = t10;

    // 0x1815f22db: mov rax, r14
    rax = v3457;

    // 0x1815f22e1: shr rax, cl
    rax = t11;

    // 0x1815f22e4: xor r10, r11
    r10 = t12;

    // 0x1815f22e7: imul r10, r9
    r10 = t13;

    // 0x1815f22eb: mov r9, r14
    r9 = v3457;

    // 0x1815f22ee: shr r9, 0x20
    r9 = t14;

    // 0x1815f22f2: mov ecx, eax
    rcx = t15;

    // 0x1815f22f4: shr r9, cl
    r9 = t16;

    // 0x1815f22f7: xor r9, r14
    r9 = t17;

    // 0x1815f22fa: imul r9, rbx
    r9 = t18;

    // 0x1815f22fe: xor r10, r9
    r10 = t19;

    // 0x1815f230b: mov r14, r8
    r14 = v3372;

    // 0x1815f230e: xor r14, rdx
    r14 = t20;

    // 0x1815f2311: imul r14, rdx
    r14 = t21;

    // 0x1815f2315: mov rax, r14
    rax = v3531;

    // 0x1815f2322: shr rax, cl
    rax = t22;

    // 0x1815f232f: xor r11, r10
    r11 = t23;

    // 0x1815f2332: mov r15, r14
    r15 = v3531;

    // 0x1815f2335: shr r15, 0x20
    r15 = t24;

    // 0x1815f2339: mov ecx, eax
    rcx = t25;

    // 0x1815f233b: shr r15, cl
    r15 = t26;

    // 0x1815f233e: xor r15, r14
    r15 = t27;

    // 0x1815f2341: imul r15, rdx
    r15 = t28;

    // 0x1815f2345: xor r15, r9
    r15 = t29;

    // 0x1815f2352: xor r8, rdx
    r8 = t30;

    // 0x1815f2355: imul r8, rdx
    r8 = t31;

    // 0x1815f2359: mov rax, r8
    rax = v3607;

    // 0x1815f235e: shr rax, cl
    rax = t32;

    // 0x1815f236b: xor r10, r15
    r10 = t33;

    // 0x1815f236e: or r10, r11
    r10 = t34;

    // 0x1815f2371: mov r11, r8
    r11 = v3607;

    // 0x1815f2374: shr r11, 0x20
    r11 = t35;

    // 0x1815f2378: mov ecx, eax
    rcx = t36;

    // 0x1815f237a: shr r11, cl
    r11 = t37;

    // 0x1815f237d: xor r11, r8
    r11 = t38;

    // 0x1815f2380: imul r11, rdx
    r11 = t39;

    // 0x1815f2384: xor r11, r9
    r11 = t40;

    // 0x1815f2391: xor rax, r11
    rax = t41;

    // 0x1815f239e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3282;

    // 0x1815f23ce: mov r11, qword ptr [rbp - 0x80]
    r11 = v3262;

    // 0x1815f23d2: mov r9, r11
    r9 = v3753;

    // 0x1815f23f8: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x1815f23ff: mov rdx, qword ptr [r15 + 0x80]
    rdx = v2049;

    // 0x1815f2406: add rdx, rcx
    rdx = t42;

    // 0x1815f241e: add rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1815f2429: or rax, r10
    rax = t43;

    // 0x1815f242c: setne al
    rax = t44;

    // 0x1815f242f: mov ecx, esi
    rcx = t45;

    // 0x1815f2431: shr ecx, 0x18
    rcx = t46;

    // 0x1815f2437: mov r11, r8
    r11 = v3686;

    // 0x1815f243d: mov ebx, esi
    rbx = t47;

    // 0x1815f243f: shr ebx, 0xc
    rbx = t48;

    // 0x1815f2448: mov r8d, ebx
    r8 = t48;

    // 0x1815f244b: and r8d, r14d
    r8 = t49;

    // 0x1815f244e: mov r9d, esi
    r9 = t50;

    // 0x1815f2451: and r9d, r14d
    r9 = t51;

    // 0x1815f2454: lea r10d, [rsi + 1]
    r10 = t52;

    // 0x1815f245f: and r10d, r14d
    r10 = t53;

    // 0x1815f2466: adc bx, 0
    rbx = t54;

    // 0x1815f246a: add ebx, 0xff8
    rbx = t55;

    // 0x1815f2470: and ebx, r14d
    rbx = t56;

    // 0x1815f247d: adc cl, dl
    rcx = t57;

    // 0x1815f247f: shr cl, 7
    rcx = t58;

    // 0x1815f2482: mov ebx, esi
    rbx = t59;

    // 0x1815f2484: shr ebx, 0x1f
    rbx = t60;

    // 0x1815f2487: mov r8d, ebx
    r8 = t60;

    // 0x1815f248a: xor r8b, cl
    r8 = t61;

    // 0x1815f248d: and r8b, bl
    r8 = t62;

    // 0x1815f2490: xor r8b, cl
    r8 = t63;

    // 0x1815f2493: not r8b
    r8 = t64;

    // 0x1815f2496: and r8b, al
    r8 = t65;

    // 0x1815f2499: mov eax, ebx
    rax = t60;

    // 0x1815f249b: xor al, r8b
    rax = t66;

    // 0x1815f249e: and al, bl
    rax = t67;

    // 0x1815f24b1: xor al, r8b
    rax = t68;

    // 0x1815f24b4: movzx eax, al
    rax = t69;

    // 0x1815f24bb: imul r12, rax
    r12 = t70;

    // 0x1815f24bf: add rcx, r12
    rcx = t71;

    // 0x1815f24c2: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x1815f24cc: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x1815f24d7: mov rax, qword ptr [r15 + 0x78]
    rax = v2048;

    // 0x1815f24f0: mov rax, qword ptr [r15 + 0xc8]
    rax = v2051;

    // 0x1815f24fe: mov rax, qword ptr [r15 + 0x120]
    rax = v2058;

    // 0x1815f2521: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3155;

    // 0x1815f255f: seta bl
    rbx = t72;

    // 0x1815f2594: seta bl
    rbx = t73;

    // 0x1815f2597: or bl, al
    rbx = t73;

    // 0x1815f25bc: mov rax, rdx
    rax = v4452;

    // 0x1815f25c6: mov rdi, rax
    rdi = v4497;

    // 0x1815f25f4: mov r13, r9
    r13 = v4234;

    // 0x1815f2603: mov r15, rdi
    r15 = v4508;

    // 0x1815f27b1: mov rax, qword ptr [rbp - 0x68]
    rax = v4479;

    // 0x1815f28d7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4479;

    // 0x1815f2a69: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2803;

    // 0x1815f2a70: mov r10, rsi
    r10 = v6298;

    // 0x1815f2a85: mov rsi, rcx
    rsi = v6313;

    // 0x1815f2a88: mov r14, rcx
    r14 = v6313;

    // 0x1815f2a8f: mov rcx, r10
    rcx = v6317;

    // 0x1815f2a92: mov r15, r10
    r15 = v6317;

    // 0x1815f2a9f: mov r10, rcx
    r10 = v6371;

    // 0x1815f2acc: mov r9, r8
    r9 = v6453;

    // 0x1815f2ad6: mov r9, r14
    r9 = v6347;

    // 0x1815f2add: mov r11, r15
    r11 = v6358;

    // 0x1815f2b2b: or rdx, rcx
    rdx = v6590;

    // 0x1815f2b35: mov r12, r13
    r12 = v6604;

    // 0x1815f2b45: mov r15, qword ptr [rbp - 0x10]
    r15 = v4086;

    // 0x1815f2b49: imul r12, r15
    r12 = t74;

    // 0x1815f2b4d: add r12, rdx
    r12 = t75;

    // 0x1815f2b50: mov r14, qword ptr [rbp - 8]
    r14 = v2826;

    // 0x1815f2b58: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4206;

    // 0x1815f2b67: mov r10, qword ptr [rbp - 0x98]
    r10 = v3367;

    // 0x1815f2b6e: lea edx, [rsi + r10]
    rdx = t76;

    // 0x1815f2b72: and edx, r9d
    rdx = t77;

    // 0x1815f2b75: mov r8, rsi
    r8 = v6646;

    // 0x1815f2b78: mov rcx, rsi
    rcx = v6646;

    // 0x1815f2b8b: mov r9d, r10d
    r9 = t78;

    // 0x1815f2b8e: shr r9d, 0x1d
    r9 = t79;

    // 0x1815f2b96: seta sil
    rsi = t80;

    // 0x1815f2b9a: add r9d, esi
    r9 = t81;

    // 0x1815f2b9d: add r8d, r9d
    r8 = t81;

    // 0x1815f2ba0: mov edi, r8d
    rdi = t81;

    // 0x1815f2ba3: shl r8, 0x1d
    r8 = t82;

    // 0x1815f2ba7: or rdx, r8
    rdx = t83;

    // 0x1815f2baa: and edi, r11d
    rdi = t84;

    // 0x1815f2bad: mov r8, rcx
    r8 = v6674;

    // 0x1815f2bb6: seta bl
    rbx = t85;

    // 0x1815f2bbc: sete dil
    rdi = t86;

    // 0x1815f2bc0: and sil, dil
    rsi = t87;

    // 0x1815f2bc3: or sil, bl
    rsi = t88;

    // 0x1815f2bc6: add sil, r8b
    rsi = t88;

    // 0x1815f2bc9: movzx esi, sil
    rsi = t89;

    // 0x1815f2bcd: shl rsi, 0x3a
    rsi = t90;

    // 0x1815f2bdb: and rdx, rcx
    rdx = t91;

    // 0x1815f2bde: or rdx, rsi
    rdx = t92;

    // 0x1815f2be1: sub r13, rdx
    r13 = t93;

    // 0x1815f2beb: sub rdx, rdi
    rdx = t94;

    // 0x1815f2bee: imul r13, r15
    r13 = t95;

    // 0x1815f2bf2: add r13, rdx
    r13 = t96;

    // 0x1815f2bf5: mov edx, r10d
    rdx = t97;

    // 0x1815f2bf8: or dl, 3
    rdx = t98;

    // 0x1815f2bfb: add r10b, 3
    r10 = t99;

    // 0x1815f2bff: mov esi, r10d
    rsi = t100;

    // 0x1815f2c02: sub r10b, dl
    r10 = t101;

    // 0x1815f2c05: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4219;

    // 0x1815f2c11: mov r12, rdi
    r12 = v6848;

    // 0x1815f2c1d: and sil, 7
    rsi = t102;

    // 0x1815f2c21: mov r8d, r10d
    r8 = t103;

    // 0x1815f2c24: and r8b, 7
    r8 = t104;

    // 0x1815f2c28: shl r10b, 3
    r10 = t105;

    // 0x1815f2c30: setb dil
    rdi = t106;

    // 0x1815f2c37: sbb dil, 0
    rdi = t107;

    // 0x1815f2c3b: shl dil, 6
    rdi = t108;

    // 0x1815f2c3f: and r10b, 0x38
    r10 = t109;

    // 0x1815f2c43: or r10b, dil
    r10 = t110;

    // 0x1815f2c46: mov ecx, r10d
    rcx = t111;

    // 0x1815f2c49: shr eax, cl
    rax = t112;

    // 0x1815f2c4b: mov ecx, eax
    rcx = t112;

    // 0x1815f2c4d: and cl, dl
    rcx = t113;

    // 0x1815f2c4f: lea esi, [rcx + rcx]
    rsi = t114;

    // 0x1815f2c52: add sil, byte ptr [rbp - 0x40]
    rsi = t115;

    // 0x1815f2c56: lea r10d, [rax + rdx]
    r10 = t116;

    // 0x1815f2c5a: mov r14d, r10d
    r14 = t116;

    // 0x1815f2c5d: sub r10b, sil
    r10 = t117;

    // 0x1815f2c60: and r14b, 7
    r14 = t118;

    // 0x1815f2c6b: mov r8d, eax
    r8 = t112;

    // 0x1815f2c6e: shr r8d, 3
    r8 = t119;

    // 0x1815f2c72: lea esi, [r8 + r9]
    rsi = t120;

    // 0x1815f2c7a: mov edi, ecx
    rdi = t121;

    // 0x1815f2c7c: shr dil, 2
    rdi = t122;

    // 0x1815f2c83: seta r11b
    r11 = t123;

    // 0x1815f2c87: and r10b, 7
    r10 = t124;

    // 0x1815f2c8e: seta bl
    rbx = t125;

    // 0x1815f2c91: add sil, r11b
    rsi = t126;

    // 0x1815f2c94: mov r14d, esi
    r14 = t127;

    // 0x1815f2c97: sub sil, dil
    rsi = t128;

    // 0x1815f2c9a: sub sil, bl
    rsi = t129;

    // 0x1815f2c9d: mov r15d, esi
    r15 = t130;

    // 0x1815f2ca0: shl sil, 3
    rsi = t131;

    // 0x1815f2ca4: or sil, r10b
    rsi = t132;

    // 0x1815f2ca7: and r14b, 7
    r14 = t133;

    // 0x1815f2cab: and r15b, 7
    r15 = t134;

    // 0x1815f2cb6: shr al, 6
    rax = t135;

    // 0x1815f2cb9: shr cl, 5
    rcx = t136;

    // 0x1815f2cbf: seta r9b
    r9 = t137;

    // 0x1815f2cc3: add r8b, r11b
    r8 = t138;

    // 0x1815f2cca: sete r8b
    r8 = t139;

    // 0x1815f2cce: and r8b, r11b
    r8 = t140;

    // 0x1815f2cd1: or r8b, r9b
    r8 = t141;

    // 0x1815f2cd7: seta r9b
    r9 = t142;

    // 0x1815f2cdb: add dil, bl
    rdi = t143;

    // 0x1815f2cde: neg dil
    rdi = t144;

    // 0x1815f2ce5: sete dil
    rdi = t145;

    // 0x1815f2ce9: and dil, bl
    rdi = t146;

    // 0x1815f2cec: or dil, r9b
    rdi = t147;

    // 0x1815f2cef: add dil, cl
    rdi = t148;

    // 0x1815f2cf2: add al, r10b
    rax = t149;

    // 0x1815f2cf5: add al, r8b
    rax = t150;

    // 0x1815f2cf8: sub al, dil
    rax = t151;

    // 0x1815f2cfb: shl al, 6
    rax = t152;

    // 0x1815f2cfe: and sil, 0x3f
    rsi = t153;

    // 0x1815f2d02: or sil, al
    rsi = t154;

    // 0x1815f2d0a: mov r9, qword ptr [rbp - 0x38]
    r9 = v4219;

    // 0x1815f2d0e: mov ecx, dword ptr [r9 + r12]
    rcx = t155;

    // 0x1815f2d12: lea eax, [rcx + rdx]
    rax = t156;

    // 0x1815f2d15: and edx, ecx
    rdx = t157;

    // 0x1815f2d17: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4479;

    // 0x1815f2d1b: lea edx, [rsi + rdx*2]
    rdx = t158;

    // 0x1815f2d1e: mov edi, eax
    rdi = t156;

    // 0x1815f2d20: sub eax, edx
    rax = t159;

    // 0x1815f2d22: mov ebx, ecx
    rbx = t155;

    // 0x1815f2d2a: and ebx, r8d
    rbx = t160;

    // 0x1815f2d2d: and edi, r8d
    rdi = t161;

    // 0x1815f2d30: and eax, r8d
    rax = t162;

    // 0x1815f2d33: mov edx, ecx
    rdx = t155;

    // 0x1815f2d35: shr edx, 0xc
    rdx = t163;

    // 0x1815f2d38: mov esi, edx
    rsi = t163;

    // 0x1815f2d3a: and esi, r8d
    rsi = t164;

    // 0x1815f2d46: adc dx, 0
    rdx = t165;

    // 0x1815f2d4a: mov ebx, edx
    rbx = t166;

    // 0x1815f2d4c: and ebx, r10d
    rbx = t167;

    // 0x1815f2d52: sbb dx, 0
    rdx = t168;

    // 0x1815f2d56: mov edi, edx
    rdi = t169;

    // 0x1815f2d58: shl edx, 0xc
    rdx = t170;

    // 0x1815f2d5b: or edx, eax
    rdx = t171;

    // 0x1815f2d5d: and edi, r10d
    rdi = t172;

    // 0x1815f2d60: shr ecx, 0x18
    rcx = t173;

    // 0x1815f2d66: seta al
    rax = t174;

    // 0x1815f2d69: mul byte ptr [rbp - 0x20]
    rax = t175;

    // 0x1815f2d6f: adc al, cl
    rax = t176;

    // 0x1815f2d71: movzx eax, al
    rax = t177;

    // 0x1815f2d74: shl eax, 0x18
    rax = t178;

    // 0x1815f2d7c: and edx, ebx
    rdx = t179;

    // 0x1815f2d7e: or edx, eax
    rdx = t180;

    // 0x1815f2d92: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3323;

    // 0x1815f2d99: mov rcx, r8
    rcx = v7577;

    // 0x1815f2dbd: imul rdx, qword ptr [rbp - 0x10]
    rdx = t181;

    // 0x1815f2dc2: add rdi, rdx
    rdi = t182;

    // 0x1815f2dca: mov esi, dword ptr [rdi + r12]
    rsi = t180;

    // 0x1815f2dce: mov eax, esi
    rax = t180;

    // 0x1815f2dd0: and eax, r10d
    rax = t183;

    // 0x1815f2dd3: lea ecx, [rsi + 1]
    rcx = t184;

    // 0x1815f2dd6: and ecx, r10d
    rcx = t185;

    // 0x1815f2dd9: mov edx, esi
    rdx = t180;

    // 0x1815f2ddb: mov r9, rsi
    r9 = v7633;

    // 0x1815f2de5: shr edx, 0xc
    rdx = t186;

    // 0x1815f2dee: mov esi, edx
    rsi = t186;

    // 0x1815f2df0: and esi, r10d
    rsi = t187;

    // 0x1815f2df6: adc dx, 0
    rdx = t188;

    // 0x1815f2dfa: mov eax, edx
    rax = t189;

    // 0x1815f2dfc: shl edx, 0xc
    rdx = t190;

    // 0x1815f2dff: or edx, ecx
    rdx = t191;

    // 0x1815f2e01: and eax, r10d
    rax = t192;

    // 0x1815f2e04: mov ecx, r9d
    rcx = t180;

    // 0x1815f2e07: shr ecx, 0x18
    rcx = t193;

    // 0x1815f2e13: mov eax, ecx
    rax = t193;

    // 0x1815f2e15: adc al, 0
    rax = t194;

    // 0x1815f2e17: movzx eax, al
    rax = t195;

    // 0x1815f2e1a: shl eax, 0x18
    rax = t196;

    // 0x1815f2e1d: and edx, ebx
    rdx = t197;

    // 0x1815f2e1f: or edx, eax
    rdx = t198;

    // 0x1815f2e25: mov r10, qword ptr [rbp - 0x28]
    r10 = v6317;

    // 0x1815f2e29: mov r11, r10
    r11 = v7813;

    // 0x1815f2e36: xor r11, r13
    r11 = v7817;

    // 0x1815f2e3d: mov rax, r11
    rax = v7826;

    // 0x1815f2e4e: mov r15, r8
    r15 = v7843;

    // 0x1815f2e51: mov r9, r11
    r9 = v7826;

    // 0x1815f2e5d: mov r14, r10
    r14 = v7813;

    // 0x1815f2e6a: xor r14, rbx
    r14 = v7873;

    // 0x1815f2e71: mov rax, r14
    rax = v7882;

    // 0x1815f2e87: mov rsi, r14
    rsi = v7882;

    // 0x1815f2e93: xor r9, r11
    r9 = v7826;

    // 0x1815f2e9d: mov rdx, r10
    rdx = v7813;

    // 0x1815f2ea0: mov r11, r10
    r11 = v7813;

    // 0x1815f2ead: xor r11, r14
    r11 = v7947;

    // 0x1815f2eb4: mov rax, r11
    rax = v7956;

    // 0x1815f2ec4: mov rbx, r11
    rbx = v7956;

    // 0x1815f2edd: xor rbx, r11
    rbx = v7956;

    // 0x1815f2eee: mov r13, qword ptr [rbp - 0x30]
    r13 = v3282;

    // 0x1815f2f0e: mov rbx, rdx
    rbx = v7943;

    // 0x1815f2f1b: xor rbx, r14
    rbx = v8069;

    // 0x1815f2f22: mov rax, rbx
    rax = v8078;

    // 0x1815f2f2b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7795;

    // 0x1815f2f3a: mov r15, rbx
    r15 = v8078;

    // 0x1815f2f66: or al, byte ptr [rbp - 0x10]
    rax = t199;

    // 0x1815f2f69: movzx eax, al
    rax = t200;

    // 0x1815f2f6c: imul rax, r8
    rax = t201;

    // 0x1815f2f70: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2942;

    // 0x1815f2f84: add rcx, rax
    rcx = t202;

    // 0x1815f2f87: mov rbx, qword ptr [rbp - 8]
    rbx = v2826;

    // 0x1815f2f8f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2803;

    // 0x1815f2f96: add r9, rcx
    r9 = v8216;

    // 0x1815f2fce: mov r11, rax
    r11 = v8275;

    // 0x1815f2fdb: mov r10, qword ptr [rbp - 0x70]
    r10 = v2805;

    // 0x1815f2fdf: xor r10, r9
    r10 = v8285;

    // 0x1815f2fe6: mov rax, r10
    rax = v8296;

    // 0x1815f2ff2: add r11, r8
    r11 = v8283;

    // 0x1815f2ffc: mov r11, r10
    r11 = v8296;

    // 0x1815f302c: mov rcx, rbx
    rcx = v8208;

    // 0x1815f303e: sub r14, r8
    r14 = v8402;

    // 0x1815f3054: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6317;

    // 0x1815f3062: xor rdi, r9
    rdi = v8447;

    // 0x1815f3069: mov rax, rdi
    rax = v8456;

    // 0x1815f3079: mov r13, qword ptr [rbp - 0x20]
    r13 = v8054;

    // 0x1815f3080: mov rdx, rdi
    rdx = v8456;

    // 0x1815f308c: xor rdx, rdi
    rdx = v8456;

    // 0x1815f3096: add r14, r8
    r14 = v8387;

    // 0x1815f30a3: mov r11, r15
    r11 = v8234;

    // 0x1815f30a6: mov r9, r15
    r9 = v8234;

    // 0x1815f30a9: xor r9, r8
    r9 = v8528;

    // 0x1815f30b0: mov rax, r9
    rax = v8541;

    // 0x1815f30b9: mov r10, rdx
    r10 = v8513;

    // 0x1815f30c3: sub r10, r14
    r10 = v8556;

    // 0x1815f30c6: mov rdi, r9
    rdi = v8541;

    // 0x1815f30df: mov r15, rax
    r15 = v8597;

    // 0x1815f30e2: xor rdi, r9
    rdi = v8541;

    // 0x1815f30ef: mov r10, r11
    r10 = v8530;

    // 0x1815f30f2: xor r10, r9
    r10 = v8614;

    // 0x1815f30f9: mov rax, r10
    rax = v8625;

    // 0x1815f3106: mov r8, r10
    r8 = v8625;

    // 0x1815f3112: xor r8, r10
    r8 = v8625;

    // 0x1815f3140: mov r9, r11
    r9 = v8530;

    // 0x1815f3143: xor r9, r8
    r9 = v8714;

    // 0x1815f314a: mov rax, r9
    rax = v8725;

    // 0x1815f3153: mov r10, r9
    r10 = v8725;

    // 0x1815f3187: mov r10, r11
    r10 = v8530;

    // 0x1815f318a: mov rsi, r11
    rsi = v8530;

    // 0x1815f3194: xor r10, r9
    r10 = v8795;

    // 0x1815f319b: mov rax, r10
    rax = v8819;

    // 0x1815f31a4: mov r11, r10
    r11 = v8819;

    // 0x1815f31cc: mov r11, rcx
    r11 = v8887;

    // 0x1815f31d9: mov r10, rsi
    r10 = v8799;

    // 0x1815f31dc: xor r10, r9
    r10 = v8891;

    // 0x1815f31e3: mov rax, r10
    rax = v8902;

    // 0x1815f31f2: mov r8, r10
    r8 = v8902;

    // 0x1815f3201: mov rsi, r11
    rsi = v8949;

    // 0x1815f3208: xor r8, r10
    r8 = v8902;

    // 0x1815f3212: mov rax, r8
    rax = v8980;

    // 0x1815f321c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3282;

    // 0x1815f3229: mov r8, rdx
    r8 = v8513;

    // 0x1815f3236: sub r8, r14
    r8 = v9019;

    // 0x1815f3246: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4234;

    // 0x1815f324d: mov r11, rdx
    r11 = v9052;

    // 0x1815f3250: xor r11, r10
    r11 = v9050;

    // 0x1815f3257: mov rax, r11
    rax = v9063;

    // 0x1815f3267: sub r8, r15
    r8 = v9042;

    // 0x1815f326a: mov r9, r11
    r9 = v9063;

    // 0x1815f3292: sub rbx, rdi
    rbx = v9142;

    // 0x1815f329f: mov rax, rdx
    rax = v9052;

    // 0x1815f32a2: xor rax, r13
    rax = v9158;

    // 0x1815f32a9: mov r15, rax
    r15 = v9169;

    // 0x1815f32bf: add rcx, rbx
    rcx = v9186;

    // 0x1815f32c2: mov r12, rcx
    r12 = v9188;

    // 0x1815f32c8: mov r11, rax
    r11 = v9169;

    // 0x1815f32ea: mov rbx, rdx
    rbx = v9052;

    // 0x1815f32ed: mov r13, rdx
    r13 = v9052;

    // 0x1815f32f0: xor rbx, r10
    rbx = v9238;

    // 0x1815f32f7: mov rax, rbx
    rax = v9251;

    // 0x1815f3302: mov r15, rbx
    r15 = v9251;

    // 0x1815f331b: xor r15, rbx
    r15 = v9251;

    // 0x1815f3332: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4086;

    // 0x1815f3336: mov r8, qword ptr [rbp - 8]
    r8 = v2826;

    // 0x1815f333a: and dl, r8b
    rdx = t203;

    // 0x1815f335f: mov r11, r13
    r11 = v9242;

    // 0x1815f3362: xor r11, r10
    r11 = v9375;

    // 0x1815f3369: mov rax, r11
    rax = v9386;

    // 0x1815f3374: mov r15, r11
    r15 = v9386;

    // 0x1815f3380: xor r15, r11
    r15 = v9386;

    // 0x1815f339c: mov rdx, rcx
    rdx = v9461;

    // 0x1815f33a9: mov r11, r13
    r11 = v9242;

    // 0x1815f33ac: xor r11, r10
    r11 = v9465;

    // 0x1815f33b3: mov rax, r11
    rax = v9476;

    // 0x1815f33c3: mov rsi, rdx
    rsi = v9495;

    // 0x1815f33ca: mov rdx, r11
    rdx = v9476;

    // 0x1815f33d6: xor rdx, r11
    rdx = v9476;

    // 0x1815f33e7: mov r10, rdx
    r10 = v9544;

    // 0x1815f33ea: sub r10, qword ptr [rbp - 0x48]
    r10 = v9562;

    // 0x1815f33ee: sub r10, rdi
    r10 = v9564;

    // 0x1815f33f1: sub r10, r12
    r10 = v9572;

    // 0x1815f33fe: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4206;

    // 0x1815f3402: mov rbx, rdx
    rbx = v9590;

    // 0x1815f3405: xor rbx, r11
    rbx = v9588;

    // 0x1815f340c: mov rax, rbx
    rax = v9601;

    // 0x1815f3422: mov r10, rbx
    r10 = v9601;

    // 0x1815f3438: mov r13, rdx
    r13 = v9590;

    // 0x1815f343b: xor r13, r15
    r13 = v9644;

    // 0x1815f3442: mov rax, r13
    rax = v9655;

    // 0x1815f344b: xor r10, rbx
    r10 = v9601;

    // 0x1815f3452: mov r11, r13
    r11 = v9655;

    // 0x1815f345e: xor r11, r13
    r11 = v9655;

    // 0x1815f3486: mov r15, rdx
    r15 = v9590;

    // 0x1815f3489: mov rsi, rdx
    rsi = v9590;

    // 0x1815f348c: xor r15, r11
    r15 = v9733;

    // 0x1815f3493: mov rax, r15
    rax = v9746;

    // 0x1815f349c: mov r13, r15
    r13 = v9746;

    // 0x1815f34cd: mov rax, rdx
    rax = v9590;

    // 0x1815f34d0: xor rax, r15
    rax = v9809;

    // 0x1815f34d7: mov rdx, rax
    rdx = v9820;

    // 0x1815f34e0: mov r13, rax
    r13 = v9820;

    // 0x1815f34ec: xor r13, rax
    r13 = v9820;

    // 0x1815f3508: mov r13, rcx
    r13 = v9888;

    // 0x1815f350b: mov r12, qword ptr [rbp - 0x10]
    r12 = v9338;

    // 0x1815f351e: xor rsi, rbx
    rsi = v9903;

    // 0x1815f3525: mov rax, rsi
    rax = v9912;

    // 0x1815f3531: mov r11, rsi
    r11 = v9912;

    // 0x1815f3554: mov rax, r11
    rax = v9972;

    // 0x1815f3557: sub rax, qword ptr [rbp - 0x48]
    rax = v9990;

    // 0x1815f355b: sub rax, rdi
    rax = v9992;

    // 0x1815f355e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9351;

    // 0x1815f3565: sub rax, rdx
    rax = v10000;

    // 0x1815f3568: sub rax, r9
    rax = v10010;

    // 0x1815f3578: add r14, qword ptr [rbp - 0x110]
    r14 = v4111;

    // 0x1815f357f: add r14, qword ptr [rbp - 0x120]
    r14 = v10036;

    // 0x1815f3586: add r14, rdi
    r14 = v10044;

    // 0x1815f3589: add r14, rdx
    r14 = v10052;

    // 0x1815f358c: add r14, r9
    r14 = v10060;

    // 0x1815f358f: mov rdi, r13
    rdi = v9954;

    // 0x1815f35a7: add r14, rcx
    r14 = v10095;

    // 0x1815f35b8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2803;

    // 0x1815f35c0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3688;

    // 0x1815f35d7: mov rax, qword ptr [rbp - 0x160]
    rax = v4124;

    // 0x1815f35de: sub rax, rdx
    rax = t204;

    // 0x1815f35e1: sub rax, rcx
    rax = t205;

    // 0x1815f35e4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3262;

    // 0x1815f35ec: sub rax, rsi
    rax = v10160;

    // 0x1815f35ef: mov rcx, rax
    rcx = v10174;

    // 0x1815f35fc: add rax, rcx
    rax = t206;

    // 0x1815f35ff: mov r13, qword ptr [rbp - 0x20]
    r13 = v8477;

    // 0x1815f3603: mov rcx, r13
    rcx = v10194;

    // 0x1815f3606: mov r11, qword ptr [rbp - 0x40]
    r11 = v8412;

    // 0x1815f360a: or rcx, r11
    rcx = v10198;

    // 0x1815f3611: or rcx, rdi
    rcx = v10076;

    // 0x1815f3614: or rcx, r12
    rcx = v9892;

    // 0x1815f3617: or rcx, qword ptr [rbp - 8]
    rcx = v9495;

    // 0x1815f361b: or rcx, qword ptr [rbp - 0x58]
    rcx = v8949;

    // 0x1815f3623: mov rax, qword ptr [rbp - 0xc0]
    rax = v3716;

    // 0x1815f362a: add rsi, rax
    rsi = v10250;

    // 0x1815f362d: add rsi, rcx
    rsi = v10252;

    // 0x1815f3637: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3282;

    // 0x1815f3644: mov rcx, rax
    rcx = v10296;

    // 0x1815f3651: imul r8, qword ptr [rbp - 0x38]
    r8 = t207;

    // 0x1815f3656: mov rax, rdx
    rax = v10168;

    // 0x1815f3679: add rdx, rcx
    rdx = v10303;

    // 0x1815f367c: sub rdi, rcx
    rdi = v10325;

    // 0x1815f367f: add r8, rdi
    r8 = v10307;

    // 0x1815f3682: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6317;

    // 0x1815f3686: mov r10, rbx
    r10 = v10353;

    // 0x1815f3693: xor r10, r9
    r10 = v10357;

    // 0x1815f369a: mov rax, r10
    rax = v10366;

    // 0x1815f36aa: mov r11, r10
    r11 = v10366;

    // 0x1815f36c0: xor rbx, r14
    rbx = v10405;

    // 0x1815f36c7: mov rax, rbx
    rax = v10414;

    // 0x1815f36cf: add rdx, r8
    rdx = v10383;

    // 0x1815f36d2: sub rdi, r8
    rdi = v10337;

    // 0x1815f36d5: mov r8, rbx
    r8 = v10414;

    // 0x1815f36eb: mov rax, r14
    rax = v10405;

    // 0x1815f3700: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7633;

    // 0x1815f3707: lea r8d, [rax + rcx]
    r8 = t208;

    // 0x1815f370b: add r8d, 0x739e1ce0
    r8 = t209;

    // 0x1815f3722: and r8d, ebx
    r8 = t210;

    // 0x1815f373c: seta bl
    rbx = t211;

    // 0x1815f373f: mov r9d, dword ptr [rbp - 0xf8]
    r9 = t186;

    // 0x1815f3746: add r9d, ebx
    r9 = t212;

    // 0x1815f3749: add ecx, r9d
    rcx = t213;

    // 0x1815f374c: mov r14d, r9d
    r14 = t212;

    // 0x1815f374f: and r11d, ecx
    r11 = t214;

    // 0x1815f3752: shl ecx, 0xc
    rcx = t215;

    // 0x1815f3755: or ecx, r8d
    rcx = t216;

    // 0x1815f375b: add al, byte ptr [rbp - 0xf4]
    rax = t217;

    // 0x1815f3765: seta r8b
    r8 = t218;

    // 0x1815f3773: mov r10, qword ptr [rbp - 0x130]
    r10 = v8311;

    // 0x1815f377a: mov r15, qword ptr [rbp - 0x128]
    r15 = v8530;

    // 0x1815f378c: sete r9b
    r9 = t219;

    // 0x1815f3790: and bl, r9b
    rbx = t220;

    // 0x1815f3793: or bl, r8b
    rbx = t221;

    // 0x1815f3796: add bl, al
    rbx = t222;

    // 0x1815f379d: and ecx, eax
    rcx = t223;

    // 0x1815f379f: movzx eax, bl
    rax = t224;

    // 0x1815f37a2: shl eax, 0x18
    rax = t225;

    // 0x1815f37a5: or ecx, eax
    rcx = t226;

    // 0x1815f37b1: imul rax, rcx
    rax = t227;

    // 0x1815f37bf: imul r8, rcx
    r8 = t228;

    // 0x1815f37cd: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3352;

    // 0x1815f37d4: imul rcx, r10
    rcx = t229;

    // 0x1815f37e2: imul r9, r10
    r9 = t230;

    // 0x1815f37f0: imul rbx, r10
    rbx = t231;

    // 0x1815f37f4: add rax, rdi
    rax = v10741;

    // 0x1815f37f7: add r8, rdi
    r8 = v10747;

    // 0x1815f37fa: add rcx, rdi
    rcx = v10755;

    // 0x1815f37fd: add r9, rdi
    r9 = v10761;

    // 0x1815f3800: add rbx, rdi
    rbx = v10767;

    // 0x1815f3803: mov r11, r13
    r11 = v10194;

    // 0x1815f380a: add rdx, rax
    rdx = v10813;

    // 0x1815f380d: sub r8, rax
    r8 = v10779;

    // 0x1815f3810: sub rcx, rax
    rcx = v10787;

    // 0x1815f3813: sub r9, rax
    r9 = v10795;

    // 0x1815f3816: sub rbx, rax
    rbx = v10803;

    // 0x1815f3819: mov r12, qword ptr [rbp - 0x58]
    r12 = v8949;

    // 0x1815f3821: add rdx, r8
    rdx = v10859;

    // 0x1815f3824: sub rcx, r8
    rcx = v10833;

    // 0x1815f3827: sub r9, r8
    r9 = v10841;

    // 0x1815f382a: sub rbx, r8
    rbx = v10849;

    // 0x1815f382d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9338;

    // 0x1815f3835: add rdx, rcx
    rdx = v10897;

    // 0x1815f3838: sub r9, rcx
    r9 = v10879;

    // 0x1815f383b: sub rbx, rcx
    rbx = v10887;

    // 0x1815f383e: mov r8, qword ptr [rbp - 8]
    r8 = v9495;

    // 0x1815f3846: add rdx, r9
    rdx = v10927;

    // 0x1815f3849: sub rbx, r9
    rbx = v10917;

    // 0x1815f384c: mov r10, qword ptr [rbp - 0x50]
    r10 = v9954;

    // 0x1815f3854: add rbx, rdx
    rbx = v10931;

    // 0x1815f3865: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4137;

    // 0x1815f386c: imul rax, rdx
    rax = t232;

    // 0x1815f3870: mov r9, qword ptr [rbp - 0x88]
    r9 = v4176;

    // 0x1815f3877: sub rdx, r9
    rdx = t233;

    // 0x1815f387a: mov rcx, rdi
    rcx = v10895;

    // 0x1815f387d: mov rbx, rdi
    rbx = v10895;

    // 0x1815f3880: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10200;

    // 0x1815f3884: or rcx, rdi
    rcx = v10994;

    // 0x1815f3887: or rcx, r12
    rcx = v10857;

    // 0x1815f388e: sub rax, r9
    rax = t234;

    // 0x1815f3891: sub rax, rcx
    rax = v11014;

    // 0x1815f3894: sub rdx, rcx
    rdx = v10982;

    // 0x1815f3897: add rcx, r9
    rcx = v10980;

    // 0x1815f389a: mov r9, r8
    r9 = v10925;

    // 0x1815f38a1: add rcx, rax
    rcx = v11038;

    // 0x1815f38a4: sub rdx, rax
    rdx = v11030;

    // 0x1815f38ab: add rdx, rcx
    rdx = v11052;

    // 0x1815f38c7: add rax, qword ptr [rbp - 0xc8]
    rax = v3735;

    // 0x1815f38ce: mov rcx, rdi
    rcx = v10994;

    // 0x1815f38d1: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3801;

    // 0x1815f38dc: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3778;

    // 0x1815f38e3: mov r14, r15
    r14 = v10665;

    // 0x1815f38e6: add r15, r8
    r15 = v11113;

    // 0x1815f38e9: sub r15, rcx
    r15 = v11117;

    // 0x1815f38f0: sub rdi, rcx
    rdi = v11107;

    // 0x1815f38f3: sub rdi, r15
    rdi = v11137;

    // 0x1815f38f6: add rax, rcx
    rax = v11097;

    // 0x1815f38f9: mov rdx, r8
    rdx = v11113;

    // 0x1815f38fc: add rdx, qword ptr [rbp - 0x60]
    rdx = v11161;

    // 0x1815f3900: sub rdx, rcx
    rdx = v11163;

    // 0x1815f3907: mov rcx, r10
    rcx = v10947;

    // 0x1815f390a: mov r13, r10
    r13 = v10947;

    // 0x1815f390d: or rcx, r9
    rcx = v11046;

    // 0x1815f3910: mov r10, r9
    r10 = v11046;

    // 0x1815f3913: sub rdx, rdi
    rdx = v11171;

    // 0x1815f3916: sub rdx, r15
    rdx = v11196;

    // 0x1815f391d: add r15, rax
    r15 = v11153;

    // 0x1815f3920: add r15, rdi
    r15 = v11216;

    // 0x1815f3923: add r15, rdx
    r15 = v11224;

    // 0x1815f392d: mov rcx, r11
    rcx = v10811;

    // 0x1815f3930: mov r9, qword ptr [rbp - 0x170]
    r9 = v4150;

    // 0x1815f3957: add rcx, r9
    rcx = v11253;

    // 0x1815f397a: add r8, rdx
    r8 = v11261;

    // 0x1815f397d: mov r9, r12
    r9 = v10857;

    // 0x1815f3980: mov r15, r12
    r15 = v10857;

    // 0x1815f3987: sub rdx, r9
    rdx = v11261;

    // 0x1815f398a: add rax, rdx
    rax = v11311;

    // 0x1815f398d: add rdi, rdx
    rdi = v11311;

    // 0x1815f3994: sub r8, r9
    r8 = v11295;

    // 0x1815f3997: sub r8, rax
    r8 = v11339;

    // 0x1815f399a: add r9, rcx
    r9 = v11271;

    // 0x1815f399d: sub rdi, rax
    rdi = v11327;

    // 0x1815f39a0: add r9, rax
    r9 = v11335;

    // 0x1815f39a7: sub r8, rdi
    r8 = v11347;

    // 0x1815f39b4: mov r10, r14
    r10 = v11115;

    // 0x1815f39b7: xor r10, rbx
    r10 = v11391;

    // 0x1815f39be: mov rax, r10
    rax = v11402;

    // 0x1815f39c6: add r9, rdi
    r9 = v11379;

    // 0x1815f39c9: mov r11, r9
    r11 = v11417;

    // 0x1815f39d0: mov r9, r10
    r9 = v11402;

    // 0x1815f39e6: mov rcx, r14
    rcx = v11115;

    // 0x1815f39e9: xor rcx, r12
    rcx = v11449;

    // 0x1815f39f0: mov rax, rcx
    rax = v11460;

    // 0x1815f39f3: mov rdx, rcx
    rdx = v11460;

    // 0x1815f39fd: add r11, r8
    r11 = v11427;

    // 0x1815f3a0a: mov r13, rdx
    r13 = v11466;

    // 0x1815f3a16: xor r13, rdx
    r13 = v11466;

    // 0x1815f3a24: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x1815f3a28: mov r10, qword ptr [rbp - 0x188]
    r10 = v4163;

    // 0x1815f3a2f: sub r10, r8
    r10 = v11547;

    // 0x1815f3a32: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10200;

    // 0x1815f3a47: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4206;

    // 0x1815f3a4b: mov rbx, rdx
    rbx = v11572;

    // 0x1815f3a4e: xor rbx, r12
    rbx = v11449;

    // 0x1815f3a55: mov rax, rbx
    rax = v11583;

    // 0x1815f3a6b: add r8, rsi
    r8 = v11559;

    // 0x1815f3a78: sub r14, r8
    r14 = v11612;

    // 0x1815f3a7e: mov r11, rbx
    r11 = v11583;

    // 0x1815f3a98: xor rdx, r9
    rdx = v11652;

    // 0x1815f3a9f: mov rax, rdx
    rax = v11661;

    // 0x1815f3aa7: add rsi, r13
    rsi = v11648;

    // 0x1815f3aaa: sub r10, rsi
    r10 = v11549;

    // 0x1815f3aad: mov rsi, rdx
    rsi = v11661;

    // 0x1815f3ab9: xor r11, rbx
    r11 = v11583;

    // 0x1815f3ad7: mov r11, qword ptr [rbp - 0x10]
    r11 = v9338;

    // 0x1815f3aed: sub rax, r8
    rax = v11756;

    // 0x1815f3af0: sub rax, r10
    rax = v11760;

    // 0x1815f3af3: sub rax, r13
    rax = v11768;

    // 0x1815f3b14: sub rsi, r10
    rsi = v11800;

    // 0x1815f3b17: sub rsi, r13
    rsi = v11808;

    // 0x1815f3b1a: add r13, r8
    r13 = v11604;

    // 0x1815f3b1d: add r13, r10
    r13 = v11750;

    // 0x1815f3b20: mov r9, qword ptr [rbp - 8]
    r9 = v9495;

    // 0x1815f3b28: sub rsi, rcx
    rsi = v11816;

    // 0x1815f3b2b: add r13, rcx
    r13 = v11842;

    // 0x1815f3b2e: mov r8, qword ptr [rbp - 0x50]
    r8 = v9954;

    // 0x1815f3b36: add r13, rsi
    r13 = v11864;

    // 0x1815f3b39: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8477;

    // 0x1815f3b3d: mov rax, rdi
    rax = v11876;

    // 0x1815f3b40: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4176;

    // 0x1815f3b67: add rax, rsi
    rax = v11880;

    // 0x1815f3b74: imul r14, rsi
    r14 = t235;

    // 0x1815f3b78: imul rsi, rdx
    rsi = t236;

    // 0x1815f3b7c: add r14, rcx
    r14 = v11908;

    // 0x1815f3b7f: add rsi, rcx
    rsi = v11912;

    // 0x1815f3b82: mov r10, r15
    r10 = v11305;

    // 0x1815f3b85: mov rcx, r15
    rcx = v11305;

    // 0x1815f3b8c: sub rsi, rcx
    rsi = v11924;

    // 0x1815f3b8f: mov rdx, r11
    rdx = v11748;

    // 0x1815f3b92: or rdx, r9
    rdx = v11840;

    // 0x1815f3b99: add rax, rcx
    rax = v11898;

    // 0x1815f3b9c: sub r14, rcx
    r14 = v11916;

    // 0x1815f3b9f: add rax, rdx
    rax = v11961;

    // 0x1815f3ba2: sub r14, rdx
    r14 = v11969;

    // 0x1815f3ba9: add r14, rax
    r14 = v11977;

    // 0x1815f3bb0: mov rax, qword ptr [rbp - 0x28]
    rax = v6317;

    // 0x1815f3bc2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6371;

    // 0x1815f3bd2: or rcx, rdx
    rcx = v12029;

    // 0x1815f3bda: mov rax, qword ptr [rbp - 0x158]
    rax = v6488;

    // 0x1815f3bf7: or rcx, rax
    rcx = v12111;

    // 0x1815f3c04: imul rax, rcx
    rax = v12125;

    // 0x1815f3c16: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x1815f3c1a: sub rax, rsi
    rax = v12127;

    // 0x1815f3c1d: mov r15, qword ptr [rbp - 0x40]
    r15 = v8412;

    // 0x1815f3c25: sub rdx, rsi
    rdx = v12133;

    // 0x1815f3c28: sub rdx, rax
    rdx = v12156;

    // 0x1815f3c38: mov rdx, rcx
    rdx = v12174;

    // 0x1815f3c3f: add rax, rdx
    rax = v12184;

    // 0x1815f3c42: sub rcx, rdx
    rcx = v12174;

    // 0x1815f3c61: add rsi, rax
    rsi = v12188;

    // 0x1815f3c64: sub rdi, rax
    rdi = v12206;

    // 0x1815f3c67: sub rdx, rax
    rdx = v12212;

    // 0x1815f3c6a: mov rax, r10
    rax = v11932;

    // 0x1815f3c71: sub rcx, rax
    rcx = v12196;

    // 0x1815f3c78: sub rdx, rax
    rdx = v12232;

    // 0x1815f3c7b: add rax, rcx
    rax = v12254;

    // 0x1815f3c7e: sub rdx, rcx
    rdx = v12258;

    // 0x1815f3c81: add rsi, rax
    rsi = v12266;

    // 0x1815f3c84: mov rcx, rdi
    rcx = v12224;

    // 0x1815f3c87: sub rcx, rax
    rcx = v12290;

    // 0x1815f3c8e: add rsi, rdx
    rsi = v12300;

    // 0x1815f3c91: sub rcx, rdx
    rcx = v12292;

    // 0x1815f3c98: add rcx, rsi
    rcx = v12304;

    // 0x1815f3c9f: mov rax, qword ptr [rbp - 0x80]
    rax = v3262;

    // 0x1815f3ca3: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4189;

    // 0x1815f3cce: add rdx, rcx
    rdx = v12345;

    // 0x1815f3cd1: mov r12, rdx
    r12 = v12374;

    // 0x1815f3cd4: sub r11, rcx
    r11 = v12359;

    // 0x1815f3cd7: mov rax, qword ptr [rbp - 0xe8]
    rax = v4234;

    // 0x1815f3cef: mov r10, qword ptr [rbp - 0x198]
    r10 = v4521;

    // 0x1815f3cfe: mov rbx, rdx
    rbx = v12425;

    // 0x1815f3d08: mov r9, qword ptr [rbp - 0x190]
    r9 = v4508;

    // 0x1815f3d3f: mov r8, rdi
    r8 = v12540;

    // 0x1815f3d46: or r10, r8
    r10 = v12550;

    // 0x1815f3d6f: mov rcx, r10
    rcx = v12557;

    // 0x1815f3d75: or rcx, rax
    rcx = v12642;

    // 0x1815f3d86: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10487;

    // 0x1815f3d96: mov rax, qword ptr [rbp - 0xe0]
    rax = v4238;

    // 0x1815f3db6: add rdi, r11
    rdi = v12384;

    // 0x1815f3dc1: add r12, rdi
    r12 = v12744;

    // 0x1815f3dc8: sub r11, rdi
    r11 = v12384;

    // 0x1815f3e8b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4234;

    // 0x1815f3e9d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4479;

    // 0x1815f3ed6: mov r11, qword ptr [rbp - 0x88]
    r11 = v12425;

    // 0x1815f3eec: mov r9, r8
    r9 = v13288;

    // 0x1815f3ef3: or rax, r9
    rax = v13298;

    // 0x1815f3f0a: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1815f3f11: mov r11, qword ptr [rbp - 0x48]
    r11 = v10103;

    // 0x1815f3f19: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10260;

    // 0x1815f3f25: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10953;

    // 0x1815f3f2e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v11072;

    // 0x1815f3f3a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v11232;

    // 0x1815f3f49: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11479;

    // 0x1815f3f60: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11997;

    // 0x1815f3f6c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12324;

    // 0x1815f3f9d: or rax, rcx
    rax = v13516;

    // 0x1815f3fbc: mov rax, qword ptr [rbp - 0xe0]
    rax = v12778;

    // 0x1815f3fc3: add rcx, rax
    rcx = v13542;

    // 0x1815f3fc6: add rdi, rax
    rdi = v13542;

    // 0x1815f3fc9: mov r8, qword ptr [rbp - 0x30]
    r8 = v12359;

    // 0x1815f3fcd: sub r8, qword ptr [rbp - 0x78]
    r8 = v13560;

    // 0x1815f3fdb: mov r9, qword ptr [rbp - 0x108]
    r9 = v4189;

    // 0x1815f4002: add rax, r8
    rax = v13562;

    // 0x1815f4005: add rdx, r8
    rdx = v13562;

    // 0x1815f4008: add rsi, r8
    rsi = v13562;

    // 0x1815f400b: mov r8, qword ptr [rbp - 0x20]
    r8 = v8477;

    // 0x1815f4013: mov r9, qword ptr [rbp - 0x18]
    r9 = v12759;

    // 0x1815f4017: add r9, rcx
    r9 = v13616;

    // 0x1815f401a: sub rdi, rcx
    rdi = v13552;

    // 0x1815f401d: sub rax, rcx
    rax = v13590;

    // 0x1815f4020: sub rdx, rcx
    rdx = v13598;

    // 0x1815f4023: sub rsi, rcx
    rsi = v13606;

    // 0x1815f4026: mov r14, qword ptr [rbp - 0x58]
    r14 = v8949;

    // 0x1815f402e: add r9, rdi
    r9 = v13664;

    // 0x1815f4031: sub rax, rdi
    rax = v13638;

    // 0x1815f4034: sub rdx, rdi
    rdx = v13646;

    // 0x1815f4037: sub rsi, rdi
    rsi = v13654;

    // 0x1815f403a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9338;

    // 0x1815f4042: add r9, rax
    r9 = v13702;

    // 0x1815f4045: sub rdx, rax
    rdx = v13684;

    // 0x1815f4048: sub rsi, rax
    rsi = v13692;

    // 0x1815f404b: mov r15, qword ptr [rbp - 8]
    r15 = v9495;

    // 0x1815f4053: add r9, rdx
    r9 = v13732;

    // 0x1815f4056: sub rsi, rdx
    rsi = v13722;

    // 0x1815f4059: mov r13, qword ptr [rbp - 0x50]
    r13 = v9954;

    // 0x1815f4061: add rsi, r9
    rsi = v13736;

    // 0x1815f4076: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8359;

    // 0x1815f4080: mov r10, qword ptr [rbp - 0x40]
    r10 = v8412;

    // 0x1815f4088: add rax, rcx
    rax = v13779;

    // 0x1815f408b: mov rdx, qword ptr [rbp - 0x150]
    rdx = v8513;

    // 0x1815f40a6: add rcx, rax
    rcx = v13795;

    // 0x1815f40a9: mov rax, qword ptr [rbp - 0x98]
    rax = v9019;

    // 0x1815f40cb: lea rax, [rcx + rsi]
    rax = v13827;

    // 0x1815f40e0: mov rdi, qword ptr [rbp - 0x148]
    rdi = v9544;

    // 0x1815f40ea: sub rdi, rsi
    rdi = v13885;

    // 0x1815f40ed: sub rdi, rdx
    rdi = v13893;

    // 0x1815f40f0: mov r9, rdi
    r9 = v13901;

    // 0x1815f4100: mov r9, qword ptr [rbp - 0x140]
    r9 = v9972;

    // 0x1815f410a: sub r9, rsi
    r9 = v13923;

    // 0x1815f4111: sub r9, rdx
    r9 = v13931;

    // 0x1815f4114: sub r9, rdi
    r9 = v13943;

    // 0x1815f412b: add rax, rdx
    rax = v13969;

    // 0x1815f412e: add rax, rdi
    rax = v13977;

    // 0x1815f4142: add rdx, rcx
    rdx = v13995;

    // 0x1815f4166: add rax, rcx
    rax = v14032;

    // 0x1815f4173: sub rcx, rax
    rcx = v14028;

    // 0x1815f4180: lea rsi, [rcx + rdx]
    rsi = v14062;

    // 0x1815f4188: sub rcx, rsi
    rcx = v14054;

    // 0x1815f4195: lea r8, [rcx + rdi]
    r8 = v14078;

    // 0x1815f419d: sub rcx, r8
    rcx = v14070;

    // 0x1815f41a0: add rdx, rcx
    rdx = v14062;

    // 0x1815f41a7: sub rcx, rdx
    rcx = v14086;

    // 0x1815f41b4: add r9, rcx
    r9 = v14114;

    // 0x1815f41bb: sub rcx, r9
    rcx = v14106;

    // 0x1815f41be: add rcx, rdi
    rcx = v14078;

    // 0x1815f41c5: add rax, qword ptr [rbp - 0x1a0]
    rax = v3826;

    // 0x1815f41cc: add rax, rsi
    rax = v14148;

    // 0x1815f41cf: add rax, r8
    rax = v14156;

    // 0x1815f41d2: add rax, rdx
    rax = v14164;

    // 0x1815f41d5: add rax, r9
    rax = v14172;

    // 0x1815f41d8: add rax, rcx
    rax = v14180;

    // 0x1815f41f2: pop rbp
    rbp = v2057;

    // 0x1803d18fd: mov rsp, r12
    rsp = v13354;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13369;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13382;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13395;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13408;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13421;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11868;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13445;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13458;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13758;

    // 0x1800117ed: mov rsi, r9
    rsi = v14268;

    // 0x1800117f0: mov rbx, r8
    rbx = v14246;

    // 0x1800117f3: mov rdi, rcx
    rdi = v14254;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v10665;

    // 0x18001181c: mov r15, rax
    r15 = v14404;

    // 0x180011823: mov r8, r15
    r8 = v14414;

    // 0x18001182a: mov rcx, r15
    rcx = v14414;

    // 0x180011848: xor r8, r15
    r8 = v14436;

    // 0x18001184f: xor r8, rax
    r8 = v14454;

    // 0x180011856: or rbx, rdx
    rbx = v14256;

    // 0x180011871: xor r11, rdx
    r11 = v14485;

    // 0x180011881: xor rcx, r10
    rcx = v14406;

    // 0x18001188f: mov r8, rsi
    r8 = v14398;

    // 0x180011898: mov rcx, rbx
    rcx = v14472;

    // 0x18001189b: mov rdx, rdi
    rdx = v14402;

    // 0x180291f30: mov rax, rcx
    rax = v14558;

    // 0x180011976: pop rbx
    rbx = v14274;

    // 0x180011977: pop rdi
    rdi = v14240;

    // 0x180011978: pop rsi
    rsi = v14282;

    // 0x180011979: pop r12
    r12 = v14276;

    // 0x18001197b: pop r14
    r14 = v14266;

    // 0x18001197d: pop r15
    r15 = v14262;

    // 0x180390143: pop rax
    rax = v14574;

    // 0x18039025e: pop rbx
    rbx = v14615;

    // 0x18039025f: pop rax
    rax = v14698;

    // 0x1803901b4: pop rax
    rax = v14825;

    // 0x1815dea4e: mov rax, qword ptr [r12]
    rax = v15252;

    // 0x180559b7f: mov rbp, rsp
    rbp = v15345;

    // 0x180559b89: mov r11, qword ptr [r12 + 0x198]
    r11 = v15306;

    // 0x180559c26: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v14973;

    // 0x180559c40: mov rcx, rdx
    rcx = v15544;

    // 0x180559c46: sub rcx, rdi
    rcx = v15576;

    // 0x180559c56: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14986;

    // 0x180559c74: mov r10, rsi
    r10 = v15623;

    // 0x180559c8f: mov rdx, r10
    rdx = v15636;

    // 0x180559c98: add rax, rdi
    rax = v15615;

    // 0x180559c9b: mov rdi, r10
    rdi = v15636;

    // 0x180559cb1: mov rbx, rsi
    rbx = v15623;

    // 0x180559cbb: mov rdx, rbx
    rdx = v15705;

    // 0x180559cc8: add rax, r8
    rax = v15668;

    // 0x180559ccb: mov r8, rbx
    r8 = v15705;

    // 0x180559ceb: mov r10, rsi
    r10 = v15623;

    // 0x180559cf5: mov rdx, r10
    rdx = v15779;

    // 0x180559d09: mov r11, r10
    r11 = v15779;

    // 0x180559d22: xor r11, r10
    r11 = v15779;

    // 0x180559d43: mov rbx, qword ptr [rbp - 0x48]
    rbx = v15367;

    // 0x180559d88: mov rdx, rsi
    rdx = v15944;

    // 0x180559d91: mov r11, rsi
    r11 = v15944;

    // 0x180559d9d: xor r11, rsi
    r11 = v15944;

    // 0x180559dea: mov rdx, qword ptr [r12]
    rdx = v15285;

    // 0x180559df5: mov rdx, qword ptr [r12 + 8]
    rdx = v14618;

    // 0x180559e01: mov rdx, qword ptr [r12 + 0x38]
    rdx = v14551;

    // 0x180559e0d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v14809;

    // 0x180559e19: mov rdx, qword ptr [r12 + 0x78]
    rdx = v14558;

    // 0x180559e25: mov rdx, qword ptr [r12 + 0x80]
    rdx = v14560;

    // 0x180559e34: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v14627;

    // 0x180559e43: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v14590;

    // 0x180559e52: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v14822;

    // 0x180559e61: mov rdx, qword ptr [r12 + 0x120]
    rdx = v14621;

    // 0x180559e70: mov rdx, qword ptr [r12 + 0x138]
    rdx = v14286;

    // 0x180559eca: mov r9, qword ptr [rbp - 0x28]
    r9 = v15544;

    // 0x180559ed1: sub r15, rcx
    r15 = v16270;

    // 0x180559ed8: add r10, rcx
    r10 = v16286;

    // 0x180559edb: mov rax, qword ptr [rbp - 0xd8]
    rax = v15486;

    // 0x180559ee2: or rax, r8
    rax = v16302;

    // 0x180559ee9: imul r15, rax
    r15 = v16278;

    // 0x180559f08: mov r11, rax
    r11 = v16336;

    // 0x180559f12: mov rdx, r11
    rdx = v16349;

    // 0x180559f1f: mov r10, r11
    r10 = v16349;

    // 0x180559f3c: mov r12, rax
    r12 = v16336;

    // 0x180559f46: mov rdx, r12
    rdx = v16406;

    // 0x180559f56: mov rdi, r12
    rdi = v16406;

    // 0x180559f62: xor rdi, r12
    rdi = v16406;

    // 0x180559f76: mov r15, rax
    r15 = v16336;

    // 0x180559f80: mov rdx, r15
    rdx = v16479;

    // 0x180559f96: mov r10, r15
    r10 = v16479;

    // 0x180559fa2: xor r10, r15
    r10 = v16479;

    // 0x180559ff5: mov rdx, rax
    rdx = v16603;

    // 0x180559ffe: mov r12, rax
    r12 = v16603;

    // 0x18055a00a: xor r12, rax
    r12 = v16603;

    // 0x18055a036: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15879;

    // 0x18055a042: mov rdx, rcx
    rdx = v16685;

    // 0x18055a048: sub r10, rax
    r10 = v16702;

    // 0x18055a04b: mov r14, qword ptr [rbp - 0x38]
    r14 = v15540;

    // 0x18055a052: add r15, rax
    r15 = v16720;

    // 0x18055a055: mov r11, qword ptr [rbp - 0x20]
    r11 = v16304;

    // 0x18055a059: imul r10, r11
    r10 = v16710;

    // 0x18055a06e: mov r15, rbx
    r15 = v15868;

    // 0x18055a081: mov rbx, rdi
    rbx = v16692;

    // 0x18055a088: mov rdi, rdx
    rdi = v16700;

    // 0x18055a092: sub rax, rcx
    rax = v16792;

    // 0x18055a098: add rsi, rcx
    rsi = v16808;

    // 0x18055a09b: imul rax, r11
    rax = v16800;

    // 0x18055a0b3: mov rcx, rbx
    rcx = v16782;

    // 0x18055a0c6: mov rcx, r14
    rcx = v16718;

    // 0x18055a0c9: mov r10, r14
    r10 = v16718;

    // 0x18055a0ea: mov r14, rdi
    r14 = v16786;

    // 0x18055a0ed: add r11, rdx
    r11 = v16900;

    // 0x18055a0f0: mov r9, qword ptr [rbp - 0x18]
    r9 = v15527;

    // 0x18055a0f8: mov rax, qword ptr [rbp - 0xe0]
    rax = v16175;

    // 0x18055a0ff: sub rax, rsi
    rax = t237;

    // 0x18055a102: mov rdi, rax
    rdi = v16930;

    // 0x18055a105: sub rdi, r11
    rdi = v16938;

    // 0x18055a108: add r11, rsi
    r11 = v16880;

    // 0x18055a10f: mov r11, rsi
    r11 = v16880;

    // 0x18055a14b: mov r12, qword ptr [rbp - 0x98]
    r12 = v16201;

    // 0x18055a152: sub rdi, r12
    rdi = v16995;

    // 0x18055a155: mov r13, qword ptr [rbp - 8]
    r13 = v16214;

    // 0x18055a159: sbb rdx, r13
    rdx = v17016;

    // 0x18055a164: add rdi, r12
    rdi = v17035;

    // 0x18055a185: mov rsi, rbx
    rsi = v16782;

    // 0x18055a1a8: mov rsi, r14
    rsi = v16912;

    // 0x18055a1af: add rcx, rdi
    rcx = v17140;

    // 0x18055a1bf: add rdx, rax
    rdx = t238;

    // 0x18055a1c6: add r11, rcx
    r11 = v16967;

    // 0x18055a1d0: sub rdx, rcx
    rdx = v17171;

    // 0x18055a1dd: add rax, rdx
    rax = t239;

    // 0x18055a1ee: mov r14, r15
    r14 = v16763;

    // 0x18055a222: mov r13, r8
    r13 = v16056;

    // 0x18055a22c: add rcx, rdx
    rcx = v17271;

    // 0x18055a258: mov rdi, rsi
    rdi = v17148;

    // 0x18055a25f: mov r8, qword ptr [rbp - 0x28]
    r8 = v15544;

    // 0x18055a266: sub rax, rcx
    rax = v17355;

    // 0x18055a269: mov r11, r10
    r11 = v16878;

    // 0x18055a26f: add rdx, rcx
    rdx = v17373;

    // 0x18055a272: mov r15, qword ptr [rbp - 0x20]
    r15 = v16304;

    // 0x18055a276: imul rax, r15
    rax = v17363;

    // 0x18055a28e: mov rcx, r14
    rcx = v17233;

    // 0x18055a2ae: mov r10, qword ptr [rbp - 0x58]
    r10 = v16255;

    // 0x18055a2b2: mov r12, r10
    r12 = v17445;

    // 0x18055a2b5: xor r12, r9
    r12 = v17443;

    // 0x18055a2c4: mov rsi, r12
    rsi = v17456;

    // 0x18055a2d3: mov rdi, r12
    rdi = v17456;

    // 0x18055a2df: sub r14, rbx
    r14 = v17488;

    // 0x18055a2e2: mov r8, rbx
    r8 = v17496;

    // 0x18055a2e5: imul r14, r15
    r14 = v17518;

    // 0x18055a2fa: mov rsi, r10
    rsi = v17445;

    // 0x18055a2fd: mov rbx, r10
    rbx = v17445;

    // 0x18055a300: xor rsi, r15
    rsi = v17543;

    // 0x18055a307: mov r14, rsi
    r14 = v17556;

    // 0x18055a31f: mov r10, rcx
    r10 = v17581;

    // 0x18055a326: mov rax, rsi
    rax = v17556;

    // 0x18055a347: mov r14, rbx
    r14 = v17547;

    // 0x18055a34a: mov r11, rbx
    r11 = v17547;

    // 0x18055a34d: xor r14, r9
    r14 = v17638;

    // 0x18055a354: mov rsi, r14
    rsi = v17651;

    // 0x18055a363: mov r12, r14
    r12 = v17651;

    // 0x18055a389: mov r14, r11
    r14 = v17642;

    // 0x18055a38c: xor r14, rdi
    r14 = v17712;

    // 0x18055a393: mov rsi, r14
    rsi = v17723;

    // 0x18055a3a2: mov r9, r14
    r9 = v17723;

    // 0x18055a3ab: shr r9, cl
    r9 = v17751;

    // 0x18055a3d2: mov rdi, qword ptr [rbp - 8]
    rdi = v17212;

    // 0x18055a3de: mov r15, qword ptr [rbp - 0x48]
    r15 = v15367;

    // 0x18055a3f7: add r8, r10
    r8 = v17589;

    // 0x18055a411: mov r14, r11
    r14 = v17642;

    // 0x18055a414: xor r14, r9
    r14 = v17881;

    // 0x18055a41b: mov rsi, r14
    rsi = v17892;

    // 0x18055a423: mov rdx, r14
    rdx = v17892;

    // 0x18055a457: mov r8, qword ptr [rbp - 0xd0]
    r8 = v15602;

    // 0x18055a45e: mov r12, r8
    r12 = v17964;

    // 0x18055a471: mov rsi, r12
    rsi = v17975;

    // 0x18055a479: mov rax, r12
    rax = v17975;

    // 0x18055a48f: mov r9, r8
    r9 = v17964;

    // 0x18055a492: mov r13, r8
    r13 = v17964;

    // 0x18055a49c: mov r8, r9
    r8 = v18038;

    // 0x18055a4ae: mov rsi, r9
    rsi = v18038;

    // 0x18055a4c2: xor rsi, r9
    rsi = v18038;

    // 0x18055a4d0: mov r11, qword ptr [rbp - 0x50]
    r11 = v15425;

    // 0x18055a4e5: sub rdi, rbx
    rdi = v18137;

    // 0x18055a512: mov r10, r13
    r10 = v18029;

    // 0x18055a51c: mov rsi, r10
    rsi = v18198;

    // 0x18055a524: mov r14, r10
    r14 = v18198;

    // 0x18055a530: xor r14, r10
    r14 = v18198;

    // 0x18055a565: mov r10, r13
    r10 = v18029;

    // 0x18055a56f: mov rsi, r10
    rsi = v18298;

    // 0x18055a577: mov r14, r10
    r14 = v18298;

    // 0x18055a58d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16742;

    // 0x18055a595: xor r14, r10
    r14 = v18298;

    // 0x18055a5c0: mov r10, rsi
    r10 = v18416;

    // 0x18055a5cd: mov r9, r13
    r9 = v18029;

    // 0x18055a5d7: mov rsi, r9
    rsi = v18431;

    // 0x18055a5e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16828;

    // 0x18055a5f1: mov rdx, r9
    rdx = v18431;

    // 0x18055a616: add rdi, rbx
    rdi = v18111;

    // 0x18055a619: mov rax, rdx
    rax = v18518;

    // 0x18055a61c: sub rax, rdi
    rax = v18544;

    // 0x18055a630: add r8, rdi
    r8 = v18536;

    // 0x18055a633: mov rax, qword ptr [rbp - 0x18]
    rax = v15527;

    // 0x18055a637: mov rbx, qword ptr [rbp - 0x30]
    rbx = v17148;

    // 0x18055a643: mov r12, r15
    r12 = v17820;

    // 0x18055a653: sub r15, r8
    r15 = v18609;

    // 0x18055a66b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v16071;

    // 0x18055a672: mov r13, rdi
    r13 = v18638;

    // 0x18055a685: mov rsi, r13
    rsi = v18649;

    // 0x18055a69b: sub r10, r11
    r10 = v18683;

    // 0x18055a69e: mov r9, r13
    r9 = v18649;

    // 0x18055a6ae: add r11, r10
    r11 = v18711;

    // 0x18055a6bb: mov r14, rdi
    r14 = v18638;

    // 0x18055a6c5: mov rsi, r14
    rsi = v18734;

    // 0x18055a6d7: sub rax, r11
    rax = v18749;

    // 0x18055a6da: xor r9, r13
    r9 = v18649;

    // 0x18055a6dd: mov r13, r14
    r13 = v18734;

    // 0x18055a6f7: xor r13, r14
    r13 = v18734;

    // 0x18055a708: mov rbx, rdi
    rbx = v18638;

    // 0x18055a712: mov rsi, rbx
    rsi = v18812;

    // 0x18055a71d: mov r14, rbx
    r14 = v18812;

    // 0x18055a736: xor r14, rbx
    r14 = v18812;

    // 0x18055a750: mov r12, qword ptr [rbp - 0xc8]
    r12 = v16056;

    // 0x18055a78a: mov rbx, rdi
    rbx = v18638;

    // 0x18055a794: mov rsi, rbx
    rsi = v18942;

    // 0x18055a79c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v16948;

    // 0x18055a7a0: mov r14, qword ptr [rbp - 0x68]
    r14 = v16969;

    // 0x18055a7a9: mov r14, rbx
    r14 = v18942;

    // 0x18055a7b5: xor r14, rbx
    r14 = v18942;

    // 0x18055a7d5: mov r14, rsi
    r14 = v19040;

    // 0x18055a7e2: mov rbx, rdi
    rbx = v18638;

    // 0x18055a7ec: mov rsi, rbx
    rsi = v19055;

    // 0x18055a7f4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v17183;

    // 0x18055a7fb: mov rdx, qword ptr [rbp - 8]
    rdx = v17805;

    // 0x18055a7ff: mov r12, qword ptr [rbp - 0x110]
    r12 = v17296;

    // 0x18055a80a: mov rdx, rbx
    rdx = v19055;

    // 0x18055a820: mov rsi, qword ptr [rbp - 0x108]
    rsi = v17395;

    // 0x18055a833: mov rsi, qword ptr [rbp - 0x100]
    rsi = v17528;

    // 0x18055a83a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17846;

    // 0x18055a841: xor rdx, rbx
    rdx = v19055;

    // 0x18055a84f: mov rcx, rdx
    rcx = v19142;

    // 0x18055a852: sub rcx, r8
    rcx = v19160;

    // 0x18055a855: sub rcx, r15
    rcx = v19162;

    // 0x18055a858: sub rcx, r10
    rcx = v19170;

    // 0x18055a85b: sub rcx, rax
    rcx = v19178;

    // 0x18055a872: add r8, qword ptr [rbp - 0xe8]
    r8 = v16058;

    // 0x18055a879: add r8, r15
    r8 = v19213;

    // 0x18055a87c: add r8, r10
    r8 = v19221;

    // 0x18055a87f: add r8, rax
    r8 = v19229;

    // 0x18055a893: add rax, rdx
    rax = v19247;

    // 0x18055a89a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v15395;

    // 0x18055a8a1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18619;

    // 0x18055a8a5: or rcx, rdi
    rcx = v19278;

    // 0x18055a8af: or rcx, qword ptr [rbp - 0x60]
    rcx = v19289;

    // 0x18055a8ba: mov rax, r14
    rax = v19206;

    // 0x18055a8bd: mov r12, r14
    r12 = v19206;

    // 0x18055a8c4: mov r14, qword ptr [rbp - 0x18]
    r14 = v18899;

    // 0x18055a8c8: or rax, r14
    rax = v19325;

    // 0x18055a8cf: or rcx, rax
    rcx = v19303;

    // 0x18055a8d2: mov r8, qword ptr [rbp - 0x30]
    r8 = v18580;

    // 0x18055a8d6: or rcx, r8
    rcx = v19345;

    // 0x18055a8ea: imul rax, rcx
    rax = v19372;

    // 0x18055a8ff: mov r11, qword ptr [rbp - 0x28]
    r11 = v18119;

    // 0x18055a903: mov rax, r11
    rax = v19399;

    // 0x18055a906: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16255;

    // 0x18055a92a: add rax, rdx
    rax = v19403;

    // 0x18055a92d: sub rcx, rdx
    rcx = v19411;

    // 0x18055a930: mov r9, qword ptr [rbp - 0x90]
    r9 = v16084;

    // 0x18055a93b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v18489;

    // 0x18055a93f: mov rsi, rbx
    rsi = v19441;

    // 0x18055a946: mov r10, qword ptr [rbp - 0x88]
    r10 = v16188;

    // 0x18055a94d: add r10, rcx
    r10 = v19449;

    // 0x18055a950: sub r10, rsi
    r10 = v19451;

    // 0x18055a95b: add rax, rdi
    rax = v19471;

    // 0x18055a95e: sub rdx, rdi
    rdx = v19439;

    // 0x18055a961: mov rdi, r8
    rdi = v19352;

    // 0x18055a964: or rdi, r14
    rdi = v19325;

    // 0x18055a972: add r13, rcx
    r13 = v19429;

    // 0x18055a975: sub r13, rsi
    r13 = v19513;

    // 0x18055a978: sub r13, r10
    r13 = v19521;

    // 0x18055a97b: add rax, rdx
    rax = v19498;

    // 0x18055a97e: sub r13, rdx
    r13 = v19529;

    // 0x18055a985: add r13, rax
    r13 = v19537;

    // 0x18055a996: mov r14, qword ptr [rbp - 0x48]
    r14 = v15367;

    // 0x18055a99d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15540;

    // 0x18055a9c0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v16110;

    // 0x18055a9cb: add r8, rsi
    r8 = v19580;

    // 0x18055a9d8: mov rdx, rax
    rdx = v19621;

    // 0x18055a9e8: mov r12, rbx
    r12 = v19441;

    // 0x18055aa15: mov r9, qword ptr [rbp - 0x70]
    r9 = v17581;

    // 0x18055aa23: add rcx, r15
    rcx = v19589;

    // 0x18055aa2f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18619;

    // 0x18055aa37: mov rax, qword ptr [rbp - 0x38]
    rax = v15540;

    // 0x18055aa3e: sub rdx, r9
    rdx = v19760;

    // 0x18055aa41: sub rdx, r11
    rdx = v19768;

    // 0x18055aa44: mov rbx, qword ptr [rbp - 0x30]
    rbx = v18580;

    // 0x18055aa5c: sub rcx, r9
    rcx = v19799;

    // 0x18055aa5f: sub rcx, r11
    rcx = v19807;

    // 0x18055aa62: sub rcx, rdx
    rcx = v19815;

    // 0x18055aa88: sub rcx, r9
    rcx = v19847;

    // 0x18055aa8b: sub rcx, r11
    rcx = v19859;

    // 0x18055aa8e: sub rcx, rdx
    rcx = v19867;

    // 0x18055aa91: sub rcx, r10
    rcx = v19875;

    // 0x18055aaa1: add rsi, r15
    rsi = v19589;

    // 0x18055aaa4: add rsi, r11
    rsi = v19901;

    // 0x18055aaa7: add rsi, r9
    rsi = v19909;

    // 0x18055aaaa: add rsi, rdx
    rsi = v19917;

    // 0x18055aaad: add rsi, r10
    rsi = v19925;

    // 0x18055aacb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v16071;

    // 0x18055aad2: mov rdx, rsi
    rdx = v19972;

    // 0x18055aad8: add rax, r8
    rax = v19943;

    // 0x18055aaec: mov r11, qword ptr [rbp - 0xa8]
    r11 = v16123;

    // 0x18055aaf3: imul r15, r11
    r15 = t240;

    // 0x18055aaf7: sub r11, rdx
    r11 = t241;

    // 0x18055aafa: mov rax, r11
    rax = v20010;

    // 0x18055ab02: add rdx, rax
    rdx = v19976;

    // 0x18055ab05: sub r15, rdx
    r15 = t242;

    // 0x18055ab08: mov r9, rdx
    r9 = v20024;

    // 0x18055ab0f: add rax, r15
    rax = v20042;

    // 0x18055ab12: sub r11, rax
    r11 = v20010;

    // 0x18055ab1f: mov r8, qword ptr [rbp - 0x130]
    r8 = v16136;

    // 0x18055ab26: mov edx, r8d
    rdx = t243;

    // 0x18055ab29: and edx, eax
    rdx = t244;

    // 0x18055ab31: lea ecx, [rcx + rdx*2]
    rcx = t245;

    // 0x18055ab34: mov rdx, qword ptr [rbp - 8]
    rdx = v19380;

    // 0x18055ab38: imul rdx, rsi
    rdx = v19972;

    // 0x18055ab47: sub r13, r15
    r13 = v20121;

    // 0x18055ab4e: lea rdx, [r9 + r15]
    rdx = v20040;

    // 0x18055ab52: add rdx, r13
    rdx = v20141;

    // 0x18055ab55: sub r11, r13
    r11 = v20054;

    // 0x18055ab58: mov rsi, r11
    rsi = v20151;

    // 0x18055ab66: add rdx, rsi
    rdx = v20143;

    // 0x18055ab70: lea edi, [r8 + rax]
    rdi = t246;

    // 0x18055ab7a: and edi, r14d
    rdi = t247;

    // 0x18055ab7d: neg ecx
    rcx = t248;

    // 0x18055ab7f: lea r12d, [r8 + rcx]
    r12 = t249;

    // 0x18055ab83: add r12d, 0xb30ae
    r12 = t250;

    // 0x18055ab8a: and r12d, r14d
    r12 = t251;

    // 0x18055ab8d: mov rsi, r8
    rsi = v20068;

    // 0x18055ab90: shr rsi, 0x19
    rsi = t252;

    // 0x18055ab94: mov rcx, r8
    rcx = v20068;

    // 0x18055ab97: shr rcx, 0x18
    rcx = t253;

    // 0x18055ab9b: and ecx, 0x1b82f6c
    rcx = t254;

    // 0x18055aba6: setb r9b
    r9 = t255;

    // 0x18055abaf: seta bl
    rbx = t256;

    // 0x18055abb2: add esi, r9d
    rsi = t257;

    // 0x18055abba: lea r10d, [rsi + rax]
    r10 = t258;

    // 0x18055abbe: mov edi, r10d
    rdi = t258;

    // 0x18055abc1: and edi, r14d
    rdi = t259;

    // 0x18055abc4: sub r10d, ecx
    r10 = t260;

    // 0x18055abc7: sub r10d, ebx
    r10 = t261;

    // 0x18055abca: and r14d, r10d
    r14 = t262;

    // 0x18055abcd: shl r10, 0x19
    r10 = t263;

    // 0x18055abd1: or r12, r10
    r12 = t264;

    // 0x18055abd4: mov r10, r8
    r10 = v20068;

    // 0x18055abd7: shr r10, 0x32
    r10 = t265;

    // 0x18055abdb: shr r8, 0x31
    r8 = t266;

    // 0x18055abdf: and r8d, 0x181d
    r8 = t267;

    // 0x18055abea: setb dl
    rdx = t268;

    // 0x18055abf5: sete al
    rax = t269;

    // 0x18055abf8: and eax, r9d
    rax = t270;

    // 0x18055abfb: or eax, edx
    rax = t271;

    // 0x18055abfd: or ecx, ebx
    rcx = t272;

    // 0x18055abff: neg ecx
    rcx = t273;

    // 0x18055ac09: sete dl
    rdx = t274;

    // 0x18055ac0c: and edx, ebx
    rdx = t275;

    // 0x18055ac13: seta cl
    rcx = t276;

    // 0x18055ac16: or ecx, edx
    rcx = t277;

    // 0x18055ac18: add ecx, r8d
    rcx = t278;

    // 0x18055ac1b: add eax, r10d
    rax = t279;

    // 0x18055ac1e: sub eax, ecx
    rax = t280;

    // 0x18055ac2a: and rcx, r12
    rcx = t281;

    // 0x18055ac2d: sub rcx, qword ptr [rbp - 0x70]
    rcx = t282;

    // 0x18055ac31: sub rcx, r15
    rcx = v20536;

    // 0x18055ac34: add eax, 0xc0e
    rax = t283;

    // 0x18055ac39: shl rax, 0x32
    rax = t284;

    // 0x18055ac3d: add rcx, rax
    rcx = t285;

    // 0x18055ac40: sub rcx, r13
    rcx = v20568;

    // 0x18055ac43: mov rax, qword ptr [rbp - 0x88]
    rax = v20161;

    // 0x18055ac4a: sub rcx, rax
    rcx = v20576;

    // 0x18055ac4d: sub r11, rax
    r11 = v20151;

    // 0x18055ac55: mov rax, qword ptr [rbp - 0xa8]
    rax = v20176;

    // 0x18055ac5c: add rax, rcx
    rax = v20606;

    // 0x18055ac5f: sub r11, rcx
    r11 = v20594;

    // 0x18055ac67: add r11, rax
    r11 = v20608;

    // 0x18055ac74: imul rax, qword ptr [rbp - 0xb8]
    rax = v20636;

    // 0x18055ac89: imul rdi, qword ptr [rbp - 0x38]
    rdi = v15540;

    // 0x18055aca9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16071;

    // 0x18055acbd: mov rcx, qword ptr [rbp - 0x160]
    rcx = v16149;

    // 0x18055accb: mov r8, rcx
    r8 = v20692;

    // 0x18055acce: mov r15, qword ptr [rbp - 0x28]
    r15 = v18119;

    // 0x18055acd6: add r9, r8
    r9 = v20677;

    // 0x18055acdc: mov r13, qword ptr [rbp - 0x50]
    r13 = v18489;

    // 0x18055ace4: mov r10, qword ptr [rbp - 0x168]
    r10 = v16162;

    // 0x18055aceb: sub r10, r9
    r10 = t286;

    // 0x18055acee: add r9, rsi
    r9 = v20708;

    // 0x18055acf1: sub r10, rsi
    r10 = v20732;

    // 0x18055acf4: add rsi, r8
    rsi = v20704;

    // 0x18055acf7: sub rcx, rsi
    rcx = v20692;

    // 0x18055acfa: mov rsi, r10
    rsi = v20748;

    // 0x18055acfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v18619;

    // 0x18055ad05: add r9, rsi
    r9 = v20740;

    // 0x18055ad08: sub rcx, rsi
    rcx = v20764;

    // 0x18055ad0b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v19327;

    // 0x18055ad0f: mov rax, rsi
    rax = v20796;

    // 0x18055ad12: or rax, qword ptr [rbp - 0x30]
    rax = v18580;

    // 0x18055ad1a: add rcx, r9
    rcx = v20780;

    // 0x18055ad1f: mov r8, qword ptr [rbp - 0x148]
    r8 = v16656;

    // 0x18055ad33: mov r9, qword ptr [rbp - 0x170]
    r9 = v16004;

    // 0x18055ad41: mov r12, qword ptr [rbp - 0x158]
    r12 = v15248;

    // 0x18055ad48: mov r9, qword ptr [rbp - 0x40]
    r9 = v19259;

    // 0x18055ad50: mov r9, qword ptr [rbp - 8]
    r9 = v20095;

    // 0x18055ad59: mov r9, qword ptr [rbp - 0x58]
    r9 = v19557;

    // 0x18055ad62: mov r9, qword ptr [rbp - 0xa0]
    r9 = v19983;

    // 0x18055ad8d: or rsi, qword ptr [rbp - 0xd8]
    rsi = v15486;

    // 0x18055ada1: imul rcx, rsi
    rcx = v20963;

    // 0x18055adb2: imul rdi, qword ptr [rbp - 0xe0]
    rdi = v16175;

    // 0x18055adcc: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v15602;

    // 0x18055ade7: mov rcx, rdi
    rcx = v21012;

    // 0x18055adee: add rdx, rcx
    rdx = v20658;

    // 0x18055adf7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v19674;

    // 0x18055ae05: sub rsi, r8
    rsi = v21052;

    // 0x18055ae19: sub rdi, rcx
    rdi = v21012;

    // 0x18055ae1c: sub rdi, r8
    rdi = v21086;

    // 0x18055ae1f: sub rdi, rdx
    rdi = v21094;

    // 0x18055ae26: add rcx, r14
    rcx = v20667;

    // 0x18055ae29: add rcx, r8
    rcx = v21114;

    // 0x18055ae2c: add rcx, rdx
    rcx = v21122;

    // 0x18055ae2f: add rcx, rdi
    rcx = v21130;

    // 0x18055ae32: mov rsi, qword ptr [rbp - 0x180]
    rsi = v16240;

    // 0x18055ae39: mov r8, qword ptr [rbp - 0x138]
    r8 = v16995;

    // 0x18055ae40: sub r8, rsi
    r8 = v21148;

    // 0x18055ae43: mov rdx, qword ptr [rbp - 0x188]
    rdx = v16227;

    // 0x18055ae4a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v17016;

    // 0x18055ae51: sbb rdi, rdx
    rdi = v21160;

    // 0x18055ae5c: mov rax, qword ptr [rbp - 0xc8]
    rax = v16056;

    // 0x18055ae66: mov r11, qword ptr [rbp - 0x10]
    r11 = v19206;

    // 0x18055ae71: mov rcx, r8
    rcx = v21150;

    // 0x18055ae78: add rcx, rsi
    rcx = v21146;

    // 0x18055aeaa: sub rcx, rax
    rcx = v21261;

    // 0x18055aead: mov rbx, qword ptr [rbp - 0x30]
    rbx = v18580;

    // 0x18055aeb5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v19142;

    // 0x18055aeb9: sub rdx, rax
    rdx = v21277;

    // 0x18055aebc: sub rdx, rcx
    rdx = v21279;

    // 0x18055aebf: mov rsi, rdx
    rsi = v21287;

    // 0x18055aecf: add rax, qword ptr [rbp - 0xe8]
    rax = v16058;

    // 0x18055aed6: add rax, rcx
    rax = v21307;

    // 0x18055aeea: add rcx, rdx
    rcx = v21325;

    // 0x18055aeff: mov rax, qword ptr [rbp - 0x98]
    rax = v18053;

    // 0x18055af0a: add rdx, qword ptr [rbp - 0x190]
    rdx = v16097;

    // 0x18055af29: lea rax, [rcx + rsi]
    rax = v21378;

    // 0x18055af31: sub rcx, rax
    rcx = v21374;

    // 0x18055af3e: add rdi, rcx
    rdi = v21394;

    // 0x18055af45: sub rcx, rdi
    rcx = v21386;

    // 0x18055af52: add r8, rcx
    r8 = v21416;

    // 0x18055af59: sub rcx, r8
    rcx = v21408;

    // 0x18055af66: add r9, rcx
    r9 = v21438;

    // 0x18055af6d: sub rcx, r9
    rcx = v21430;

    // 0x18055af7a: add r10, rcx
    r10 = v21460;

    // 0x18055af82: sub rcx, r10
    rcx = v21452;

    // 0x18055af85: add rcx, rsi
    rcx = v21378;

    // 0x18055af8c: add rax, rdx
    rax = v21364;

    // 0x18055af8f: add rax, rdi
    rax = v21494;

    // 0x18055af92: add rax, r8
    rax = v21502;

    // 0x18055af95: add rax, r9
    rax = v21510;

    // 0x18055af98: add rax, r10
    rax = v21518;

    // 0x18055af9b: add rax, rcx
    rax = v21526;

    // 0x18055afb6: pop rbp
    rbp = v14296;

    // 0x1803fd9d1: mov rsp, r12
    rsp = v20853;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v20868;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20881;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20894;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20628;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14487;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14630;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14627;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20811;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14822;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14624;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20979;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14286;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21138;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14296;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14576;

    // 0x18012540a: mov rdi, r8
    rdi = v21592;

    // 0x18012540d: mov rsi, rcx
    rsi = v21600;

    // 0x18012541a: mov r10, r8
    r10 = v21592;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v21752;

    // 0x180125428: mov rcx, r10
    rcx = v21752;

    // 0x180125432: mov r8, rdx
    r8 = v21602;

    // 0x180125435: xor rbx, r10
    rbx = v21774;

    // 0x18012543c: xor rbx, rdi
    rbx = v21790;

    // 0x180125443: or r8, r9
    r8 = 0x7fff001ff170;

    // 0x18012545e: xor rcx, rdi
    rcx = v21821;

    // 0x180125461: xor rcx, rax
    rcx = v21823;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v21843;

    // 0x18012547c: mov rdx, rsi
    rdx = v21746;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t294;
    *(uint8_t*)0x7fff001fee7e = t295;
    *(uint8_t*)0x7fff001fee7d = t296;
    *(uint8_t*)0x7fff001fee7c = t297;
    *(uint8_t*)0x7fff001fee7b = t298;
    *(uint8_t*)0x7fff001fee7a = t299;
    *(uint8_t*)0x7fff001fee79 = t300;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t308;
    *(uint8_t*)0x7fff001feebe = t309;
    *(uint8_t*)0x7fff001feebd = t310;
    *(uint8_t*)0x7fff001feebc = t311;
    *(uint8_t*)0x7fff001feebb = t312;
    *(uint8_t*)0x7fff001feeba = t313;
    *(uint8_t*)0x7fff001feeb9 = t314;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t315;
    *(uint8_t*)0x7fff001feec6 = t316;
    *(uint8_t*)0x7fff001feec5 = t317;
    *(uint8_t*)0x7fff001feec4 = t318;
    *(uint8_t*)0x7fff001feec3 = t319;
    *(uint8_t*)0x7fff001feec2 = t320;
    *(uint8_t*)0x7fff001feec1 = t321;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t322;
    *(uint8_t*)0x7fff001feee6 = t323;
    *(uint8_t*)0x7fff001feee5 = t324;
    *(uint8_t*)0x7fff001feee4 = t325;
    *(uint8_t*)0x7fff001feee3 = t326;
    *(uint8_t*)0x7fff001feee2 = t327;
    *(uint8_t*)0x7fff001feee1 = t328;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t329;
    *(uint8_t*)0x7fff001feefe = t330;
    *(uint8_t*)0x7fff001feefd = t331;
    *(uint8_t*)0x7fff001feefc = t332;
    *(uint8_t*)0x7fff001feefb = t333;
    *(uint8_t*)0x7fff001feefa = t334;
    *(uint8_t*)0x7fff001feef9 = t335;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t336;
    *(uint8_t*)0x7fff001fef0e = t337;
    *(uint8_t*)0x7fff001fef0d = t338;
    *(uint8_t*)0x7fff001fef0c = t339;
    *(uint8_t*)0x7fff001fef0b = t340;
    *(uint8_t*)0x7fff001fef0a = t341;
    *(uint8_t*)0x7fff001fef09 = t342;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t343;
    *(uint8_t*)0x7fff001fef36 = t344;
    *(uint8_t*)0x7fff001fef35 = t345;
    *(uint8_t*)0x7fff001fef34 = t346;
    *(uint8_t*)0x7fff001fef33 = t347;
    *(uint8_t*)0x7fff001fef32 = t348;
    *(uint8_t*)0x7fff001fef31 = t349;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t350;
    *(uint8_t*)0x7fff001fef66 = t351;
    *(uint8_t*)0x7fff001fef65 = t352;
    *(uint8_t*)0x7fff001fef64 = t353;
    *(uint8_t*)0x7fff001fef63 = t354;
    *(uint8_t*)0x7fff001fef62 = t355;
    *(uint8_t*)0x7fff001fef61 = t356;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t357;
    *(uint8_t*)0x7fff001fef7e = t358;
    *(uint8_t*)0x7fff001fef7d = t359;
    *(uint8_t*)0x7fff001fef7c = t360;
    *(uint8_t*)0x7fff001fef7b = t361;
    *(uint8_t*)0x7fff001fef7a = t362;
    *(uint8_t*)0x7fff001fef79 = t363;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t364;
    *(uint8_t*)0x7fff001fefbe = t365;
    *(uint8_t*)0x7fff001fefbd = t366;
    *(uint8_t*)0x7fff001fefbc = t367;
    *(uint8_t*)0x7fff001fefbb = t368;
    *(uint8_t*)0x7fff001fefba = t369;
    *(uint8_t*)0x7fff001fefb9 = t370;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803b20b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c99830: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c99841: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815f2079: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815f2084: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1815f20af: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe213c34f2ad1b6b2;

    // 0x1815f20b8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2826;

    // 0x1815f20ee: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2803;

    // 0x1815f20f8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2901;

    // 0x1815f2118: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x1815f216c: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1815f21b2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3027;

    // 0x1815f21c7: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3155;

    // 0x1815f2210: cmp r9, rax
    *(bytes<0>*)<sym> = 0x93c5f1c5b584eb5;

    // 0x1815f221d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3262;

    // 0x1815f224b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3282;

    // 0x1815f2259: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3323;

    // 0x1815f226e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t371;
    *(uint8_t*)0x7fff001fed5e = t372;
    *(uint8_t*)0x7fff001fed5d = t373;
    *(uint8_t*)0x7fff001fed5c = t374;
    *(uint8_t*)0x7fff001fed5b = t375;
    *(uint8_t*)0x7fff001fed5a = t376;
    *(uint8_t*)0x7fff001fed59 = t377;
    *(uint64_t*)0x7fff001fed58 = v3352;

    // 0x1815f2283: mov r8d, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1815f22c2: mov ecx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1815f22f2: mov ecx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x1815f2339: mov ecx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1815f2378: mov ecx, eax
    *(bytes<0>*)<sym> = t382;

    // 0x1815f23a5: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3688;

    // 0x1815f23bd: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3716;

    // 0x1815f23c7: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v3735;

    // 0x1815f23d9: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v3757;

    // 0x1815f23f1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3778;

    // 0x1815f2409: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t383;
    *(uint8_t*)0x7fff001fecb6 = t384;
    *(uint8_t*)0x7fff001fecb5 = t385;
    *(uint8_t*)0x7fff001fecb4 = t386;
    *(uint8_t*)0x7fff001fecb3 = t387;
    *(uint8_t*)0x7fff001fecb2 = t388;
    *(uint8_t*)0x7fff001fecb1 = t389;
    *(uint64_t*)0x7fff001fecb0 = v3801;

    // 0x1815f2422: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3826;

    // 0x1815f242f: mov ecx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1815f2431: shr ecx, 0x18
    *(bytes<0>*)<sym> = t390;

    // 0x1815f243d: mov ebx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1815f243f: shr ebx, 0xc
    *(bytes<0>*)<sym> = t391;

    // 0x1815f244b: and r8d, r14d
    *(bytes<0>*)<sym> = t392;

    // 0x1815f244e: mov r9d, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1815f2451: and r9d, r14d
    *(bytes<0>*)<sym> = t393;

    // 0x1815f2454: lea r10d, [rsi + 1]
    *(bytes<0>*)<sym> = t394;

    // 0x1815f2458: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t395;
    *(uint8_t*)0x7fff001fed9e = t396;
    *(uint8_t*)0x7fff001fed9d = t397;
    *(uint8_t*)0x7fff001fed9c = t398;
    *(uint8_t*)0x7fff001fed9b = t399;
    *(uint8_t*)0x7fff001fed9a = t400;
    *(uint8_t*)0x7fff001fed99 = t401;
    *(uint64_t*)0x7fff001fed98 = v3367;

    // 0x1815f245f: and r10d, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x1815f2462: cmp r10w, r9w
    *(bytes<0>*)<sym> = t403;

    // 0x1815f246a: add ebx, 0xff8
    *(bytes<0>*)<sym> = t404;

    // 0x1815f2470: and ebx, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x1815f2479: cmp bx, r8w
    *(bytes<0>*)<sym> = t406;

    // 0x1815f2482: mov ebx, esi
    *(bytes<0>*)<sym> = t378;

    // 0x1815f2484: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t407;

    // 0x1815f24b4: movzx eax, al
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x1815f24b7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v4086;

    // 0x1815f24c5: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4111;

    // 0x1815f24d0: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t417;
    *(uint8_t*)0x7fff001fecd6 = t418;
    *(uint8_t*)0x7fff001fecd5 = t419;
    *(uint8_t*)0x7fff001fecd4 = t420;
    *(uint8_t*)0x7fff001fecd3 = t421;
    *(uint8_t*)0x7fff001fecd2 = t422;
    *(uint8_t*)0x7fff001fecd1 = t423;
    *(uint64_t*)0x7fff001fecd0 = v4124;

    // 0x1815f24db: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t424;
    *(uint8_t*)0x7fff001fecce = t425;
    *(uint8_t*)0x7fff001feccd = t426;
    *(uint8_t*)0x7fff001feccc = t427;
    *(uint8_t*)0x7fff001feccb = t428;
    *(uint8_t*)0x7fff001fecca = t429;
    *(uint8_t*)0x7fff001fecc9 = t430;
    *(uint64_t*)0x7fff001fecc8 = v4137;

    // 0x1815f24e9: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v4150;

    // 0x1815f24f7: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t431;
    *(uint8_t*)0x7fff001fecae = t432;
    *(uint8_t*)0x7fff001fecad = t433;
    *(uint8_t*)0x7fff001fecac = t434;
    *(uint8_t*)0x7fff001fecab = t435;
    *(uint8_t*)0x7fff001fecaa = t436;
    *(uint8_t*)0x7fff001feca9 = t437;
    *(uint64_t*)0x7fff001feca8 = v4163;

    // 0x1815f2505: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t438;
    *(uint8_t*)0x7fff001fedae = t439;
    *(uint8_t*)0x7fff001fedad = t440;
    *(uint8_t*)0x7fff001fedac = t441;
    *(uint8_t*)0x7fff001fedab = t442;
    *(uint8_t*)0x7fff001fedaa = t443;
    *(uint8_t*)0x7fff001feda9 = t444;
    *(uint64_t*)0x7fff001feda8 = v4176;

    // 0x1815f2513: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4189;

    // 0x1815f2529: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4206;

    // 0x1815f2532: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4219;

    // 0x1815f2540: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4238;

    // 0x1815f254f: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1815f2555: cmp al, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f255d: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815f2578: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815f2580: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815f2589: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x1815f2591: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1815f25b8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4479;

    // 0x1815f25cc: mov dword ptr [rbp - 0xfc], r10d
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1815f25d8: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v4521;

    // 0x1815f25f7: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v4234;

    // 0x1815f2606: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v4508;

    // 0x1815f261f: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2629: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f265f: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2669: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2678: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2683: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2719: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2740: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f274a: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2792: cmp dword ptr [rbp - 0x28], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f279e: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f27e8: cmp r11w, ax
    *(bytes<0>*)<sym> = 0xa7;

    // 0x1815f2801: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffff207;

    // 0x1815f2827: cmp si, r15w
    *(bytes<0>*)<sym> = 0xfdf9;

    // 0x1815f2835: cmp cx, ax
    *(bytes<0>*)<sym> = 0xc00;

    // 0x1815f2876: test r8w, r8w
    *(bytes<0>*)<sym> = 0x9;

    // 0x1815f2880: cmp cx, r15w
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x1815f28f2: cmp ax, si
    *(bytes<0>*)<sym> = 0xf2a1;

    // 0x1815f290e: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f2924: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffff26b;

    // 0x1815f292b: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f29b5: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0xf7a7;

    // 0x1815f29ec: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x1868000;

    // 0x1815f29f6: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xf7bb4000;

    // 0x1815f2a14: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0xf910;

    // 0x1815f2a95: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6317;

    // 0x1815f2aa2: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6371;

    // 0x1815f2aae: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x1815f2ac2: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1815f2ae4: mov qword ptr [rbp - 0x158], r11
    *(uint64_t*)0x7fff001fecd8 = v6488;

    // 0x1815f2aee: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xfffc0008;

    // 0x1815f2af4: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x1815f2b03: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x1815f2b6e: lea edx, [rsi + r10]
    *(bytes<0>*)<sym> = t445;

    // 0x1815f2b72: and edx, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x1815f2b8b: mov r9d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x1815f2b8e: shr r9d, 0x1d
    *(bytes<0>*)<sym> = t447;

    // 0x1815f2b94: cmp edi, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1815f2b9a: add r9d, esi
    *(bytes<0>*)<sym> = t449;

    // 0x1815f2baa: and edi, r11d
    *(bytes<0>*)<sym> = t450;

    // 0x1815f2bb4: cmp ebx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1815f2bb9: test r9d, r9d
    *(bytes<0>*)<sym> = v6722;

    // 0x1815f2bc9: movzx esi, sil
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x1815f2bf5: mov edx, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x1815f2bff: mov esi, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x1815f2c21: mov r8d, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x1815f2c2c: cmp sil, 3
    *(bytes<0>*)<sym> = t456;

    // 0x1815f2c34: cmp sil, r8b
    *(bytes<0>*)<sym> = t457;

    // 0x1815f2c46: mov ecx, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x1815f2c49: shr eax, cl
    *(bytes<0>*)<sym> = t459;

    // 0x1815f2c4f: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t460;

    // 0x1815f2c56: lea r10d, [rax + rdx]
    *(bytes<0>*)<sym> = t461;

    // 0x1815f2c6e: shr r8d, 3
    *(bytes<0>*)<sym> = t462;

    // 0x1815f2c72: lea esi, [r8 + r9]
    *(bytes<0>*)<sym> = t463;

    // 0x1815f2c7a: mov edi, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1815f2c80: cmp bl, r14b
    *(bytes<0>*)<sym> = t465;

    // 0x1815f2c8b: cmp r10b, r14b
    *(bytes<0>*)<sym> = t466;

    // 0x1815f2c94: mov r14d, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1815f2c9d: mov r15d, esi
    *(bytes<0>*)<sym> = t468;

    // 0x1815f2cbc: cmp r9b, r14b
    *(bytes<0>*)<sym> = t469;

    // 0x1815f2cc6: test r8b, 7
    *(bytes<0>*)<sym> = t470;

    // 0x1815f2cd4: cmp r15b, r14b
    *(bytes<0>*)<sym> = t471;

    // 0x1815f2ce1: test dil, 7
    *(bytes<0>*)<sym> = t472;

    // 0x1815f2d0e: mov ecx, dword ptr [r9 + r12]
    *(bytes<0>*)<sym> = t473;

    // 0x1815f2d12: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t474;

    // 0x1815f2d15: and edx, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1815f2d1b: lea edx, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t476;

    // 0x1815f2d20: sub eax, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1815f2d2a: and ebx, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1815f2d2d: and edi, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1815f2d30: and eax, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1815f2d35: shr edx, 0xc
    *(bytes<0>*)<sym> = t481;

    // 0x1815f2d3a: and esi, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x1815f2d43: cmp di, bx
    *(bytes<0>*)<sym> = t483;

    // 0x1815f2d4a: mov ebx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x1815f2d4c: and ebx, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x1815f2d4f: cmp di, ax
    *(bytes<0>*)<sym> = t486;

    // 0x1815f2d56: mov edi, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1815f2d58: shl edx, 0xc
    *(bytes<0>*)<sym> = t488;

    // 0x1815f2d5b: or edx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1815f2d5d: and edi, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x1815f2d60: shr ecx, 0x18
    *(bytes<0>*)<sym> = t491;

    // 0x1815f2d63: cmp di, bx
    *(bytes<0>*)<sym> = t492;

    // 0x1815f2d6c: cmp bx, si
    *(bytes<0>*)<sym> = t493;

    // 0x1815f2d71: movzx eax, al
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1815f2d74: shl eax, 0x18
    *(bytes<0>*)<sym> = t496;

    // 0x1815f2d7c: and edx, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1815f2d7e: or edx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x1815f2d80: mov dword ptr [r9 + r12], edx
    *(uint8_t*)0x7fff001feda3 = t499;
    *(uint8_t*)0x7fff001feda2 = t500;
    *(uint8_t*)0x7fff001feda1 = t501;
    *(uint32_t*)0x7fff001feda0 = v7553;

    // 0x1815f2dd0: and eax, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x1815f2dd3: lea ecx, [rsi + 1]
    *(bytes<0>*)<sym> = t503;

    // 0x1815f2dd6: and ecx, r10d
    *(bytes<0>*)<sym> = t504;

    // 0x1815f2dde: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t505;
    *(uint8_t*)0x7fff001fecfe = t506;
    *(uint8_t*)0x7fff001fecfd = t507;
    *(uint8_t*)0x7fff001fecfc = t508;
    *(uint8_t*)0x7fff001fecfb = t499;
    *(uint8_t*)0x7fff001fecfa = t500;
    *(uint8_t*)0x7fff001fecf9 = t501;
    *(uint64_t*)0x7fff001fecf8 = v7633;

    // 0x1815f2de5: shr edx, 0xc
    *(bytes<0>*)<sym> = t509;

    // 0x1815f2de8: mov dword ptr [rbp - 0xf8], edx
    *(uint8_t*)0x7fff001fed3b = t510;
    *(uint8_t*)0x7fff001fed3a = t511;
    *(uint8_t*)0x7fff001fed39 = t512;
    *(uint32_t*)0x7fff001fed38 = v7671;

    // 0x1815f2df0: and esi, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x1815f2df3: cmp cx, ax
    *(bytes<0>*)<sym> = t514;

    // 0x1815f2dfa: mov eax, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1815f2dfc: shl edx, 0xc
    *(bytes<0>*)<sym> = t516;

    // 0x1815f2dff: or edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1815f2e01: and eax, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1815f2e07: shr ecx, 0x18
    *(bytes<0>*)<sym> = t519;

    // 0x1815f2e0a: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = t520;
    *(uint8_t*)0x7fff001fed3e = t521;
    *(uint8_t*)0x7fff001fed3d = t522;
    *(uint8_t*)0x7fff001fed3c = t523;
    *(uint32_t*)0x7fff001fed3c = v7741;

    // 0x1815f2e10: cmp ax, si
    *(bytes<0>*)<sym> = t524;

    // 0x1815f2e17: movzx eax, al
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x1815f2e1a: shl eax, 0x18
    *(bytes<0>*)<sym> = t527;

    // 0x1815f2e1d: and edx, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x1815f2e1f: or edx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x1815f2e21: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v7795;

    // 0x1815f2f0a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8054;

    // 0x1815f2f36: mov dword ptr [rdi + r12], ecx
    *(uint8_t*)0x7fff001feda3 = t534;
    *(uint8_t*)0x7fff001feda2 = t535;
    *(uint8_t*)0x7fff001feda1 = t536;
    *(uint32_t*)0x7fff001feda0 = v7794;

    // 0x1815f2f69: movzx eax, al
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x1815f2ff5: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v8311;

    // 0x1815f3013: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v8359;

    // 0x1815f3044: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8412;

    // 0x1815f304c: test rdi, rdi
    *(bytes<0>*)<sym> = v8149;

    // 0x1815f30bc: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v8513;

    // 0x1815f311d: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8477;

    // 0x1815f3130: cmp r8, rax
    *(bytes<0>*)<sym> = 0x47dd5a9c2494c8a1;

    // 0x1815f3176: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4485d165302f9ee7;

    // 0x1815f318d: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v8530;

    // 0x1815f31c6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9d6f74a866a90841;

    // 0x1815f3204: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8949;

    // 0x1815f3215: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v8980;

    // 0x1815f322f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v9019;

    // 0x1815f3260: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v8673;

    // 0x1815f328b: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v9129;

    // 0x1815f3340: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9338;

    // 0x1815f3348: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v9351;

    // 0x1815f3396: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbc514a538efa432a;

    // 0x1815f33c6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9495;

    // 0x1815f33e0: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v9544;

    // 0x1815f3476: cmp r11, rax
    *(bytes<0>*)<sym> = 0x913e5472117761c6;

    // 0x1815f34bc: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd474177e6257232a;

    // 0x1815f3502: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc66cfc99b9cb44eb;

    // 0x1815f354d: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v9972;

    // 0x1815f3592: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v9954;

    // 0x1815f35aa: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v10103;

    // 0x1815f360d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10200;

    // 0x1815f3630: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10260;

    // 0x1815f36f4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed73 = 0x72;
    *(uint8_t*)0x7fff001fed72 = 0x19;
    *(uint8_t*)0x7fff001fed71 = 0x90;
    *(uint64_t*)0x7fff001fed70 = v10487;

    // 0x1815f3707: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t539;

    // 0x1815f370b: add r8d, 0x739e1ce0
    *(bytes<0>*)<sym> = t540;

    // 0x1815f3722: and r8d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1815f3738: cmp r9w, r8w
    *(bytes<0>*)<sym> = t542;

    // 0x1815f3746: add r9d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x1815f3749: add ecx, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x1815f374f: and r11d, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x1815f3752: shl ecx, 0xc
    *(bytes<0>*)<sym> = t546;

    // 0x1815f3755: or ecx, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x1815f3761: cmp r10w, r11w
    *(bytes<0>*)<sym> = t548;

    // 0x1815f3781: mov qword ptr [r9 + r10], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v10665;

    // 0x1815f3785: test r14d, 0xfff
    *(bytes<0>*)<sym> = t549;

    // 0x1815f379d: and ecx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x1815f379f: movzx eax, bl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x1815f37a2: shl eax, 0x18
    *(bytes<0>*)<sym> = t553;

    // 0x1815f37a5: or ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1815f3857: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v10953;

    // 0x1815f38ae: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t555;
    *(uint8_t*)0x7fff001fed5e = t556;
    *(uint8_t*)0x7fff001fed5d = t557;
    *(uint8_t*)0x7fff001fed5c = t558;
    *(uint8_t*)0x7fff001fed5b = t559;
    *(uint8_t*)0x7fff001fed5a = t560;
    *(uint8_t*)0x7fff001fed59 = t561;
    *(uint64_t*)0x7fff001fed58 = v11072;

    // 0x1815f3926: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v11232;

    // 0x1815f3a00: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v11479;

    // 0x1815f3bac: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v11997;

    // 0x1815f3bbf: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3bd7: cmp eax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3c9b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12324;

    // 0x1815f3cca: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v12359;

    // 0x1815f3d01: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v12425;

    // 0x1815f3d1a: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1815f3d26: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3d2d: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3d49: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3d57: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3dbd: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v12744;

    // 0x1815f3dc4: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v12759;

    // 0x1815f3dcb: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v12778;

    // 0x1815f3dff: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x5;

    // 0x1815f3e06: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3e24: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815f3e44: cmp r11b, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1815f3e4e: test al, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1815f3e59: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3e64: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1815f3e6a: test r10b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1815f3eca: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3ed1: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3ef6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3f07: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815f3f15: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v13356;

    // 0x1815f3f20: mov qword ptr [r12 + 8], rdi
    *(uint64_t*)0x7fff001fee48 = v13369;

    // 0x1815f3f29: mov qword ptr [r12 + 0x38], rdi
    *(uint64_t*)0x7fff001fee78 = v13382;

    // 0x1815f3f35: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t569;
    *(uint8_t*)0x7fff001feebe = t570;
    *(uint8_t*)0x7fff001feebd = t571;
    *(uint8_t*)0x7fff001feebc = t572;
    *(uint8_t*)0x7fff001feebb = t573;
    *(uint8_t*)0x7fff001feeba = t574;
    *(uint8_t*)0x7fff001feeb9 = t575;
    *(uint64_t*)0x7fff001feeb8 = v13395;

    // 0x1815f3f41: mov qword ptr [r12 + 0x80], rdi
    *(uint64_t*)0x7fff001feec0 = v13408;

    // 0x1815f3f50: mov qword ptr [r12 + 0x88], rdi
    *(uint64_t*)0x7fff001feec8 = v13421;

    // 0x1815f3f58: mov qword ptr [r12 + 0xc8], r13
    *(uint64_t*)0x7fff001fef08 = v11868;

    // 0x1815f3f64: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t576;
    *(uint8_t*)0x7fff001fef66 = t577;
    *(uint8_t*)0x7fff001fef65 = t578;
    *(uint8_t*)0x7fff001fef64 = t579;
    *(uint8_t*)0x7fff001fef63 = t580;
    *(uint8_t*)0x7fff001fef62 = t581;
    *(uint8_t*)0x7fff001fef61 = t582;
    *(uint64_t*)0x7fff001fef60 = v13445;

    // 0x1815f3f70: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v13458;

    // 0x1815f4064: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v13758;

    // 0x1815f4145: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14007;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v14262;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v14266;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v14276;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v14282;

    // 0x1800117e7: push rdi
    *(uint64_t*)0x7fff001fefd0 = v14240;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t604;
    *(uint8_t*)0x7fff001fefce = t605;
    *(uint8_t*)0x7fff001fefcd = t606;
    *(uint8_t*)0x7fff001fefcc = t607;
    *(uint8_t*)0x7fff001fefcb = t608;
    *(uint8_t*)0x7fff001fefca = t609;
    *(uint8_t*)0x7fff001fefc9 = t610;
    *(uint64_t*)0x7fff001fefc8 = v14274;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x2e48bbe28f5e03db;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v14398;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff18f = 0xf5;
    *(uint8_t*)0x7fff001ff18e = 0xfc;
    *(uint8_t*)0x7fff001ff18d = 0xf7;
    *(uint8_t*)0x7fff001ff18c = 0x3d;
    *(uint8_t*)0x7fff001ff18b = 0xcf;
    *(uint8_t*)0x7fff001ff18a = 0x12;
    *(uint8_t*)0x7fff001ff189 = 0xff;
    *(uint64_t*)0x7fff001ff188 = v14518;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint16_t*)0x7fff001ff170 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fee48 = v14618;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14574;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14684;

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
    *(uint64_t*)0x7fff001fee78 = v14551;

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
    *(uint64_t*)0x7fff001fee28 = v14698;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v14615;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v14809;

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
    *(uint64_t*)0x7fff001feeb8 = v14558;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t618;
    *(uint8_t*)0x7fff001feec6 = t619;
    *(uint8_t*)0x7fff001feec5 = t620;
    *(uint8_t*)0x7fff001feec4 = t621;
    *(uint8_t*)0x7fff001feec3 = t622;
    *(uint8_t*)0x7fff001feec2 = t623;
    *(uint8_t*)0x7fff001feec1 = t624;
    *(uint64_t*)0x7fff001feec0 = v14560;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v14487;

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
    *(uint8_t*)0x7fff001feee7 = t625;
    *(uint8_t*)0x7fff001feee6 = t626;
    *(uint8_t*)0x7fff001feee5 = t627;
    *(uint8_t*)0x7fff001feee4 = t628;
    *(uint8_t*)0x7fff001feee3 = t629;
    *(uint8_t*)0x7fff001feee2 = t630;
    *(uint8_t*)0x7fff001feee1 = t631;
    *(uint64_t*)0x7fff001feee0 = v14630;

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
    *(uint8_t*)0x7fff001feeff = t632;
    *(uint8_t*)0x7fff001feefe = t633;
    *(uint8_t*)0x7fff001feefd = t634;
    *(uint8_t*)0x7fff001feefc = t635;
    *(uint8_t*)0x7fff001feefb = t636;
    *(uint8_t*)0x7fff001feefa = t637;
    *(uint8_t*)0x7fff001feef9 = t638;
    *(uint64_t*)0x7fff001feef8 = v14627;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v14825;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v14973;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v14590;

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
    *(uint8_t*)0x7fff001fef37 = t639;
    *(uint8_t*)0x7fff001fef36 = t640;
    *(uint8_t*)0x7fff001fef35 = t641;
    *(uint8_t*)0x7fff001fef34 = t642;
    *(uint8_t*)0x7fff001fef33 = t643;
    *(uint8_t*)0x7fff001fef32 = t644;
    *(uint8_t*)0x7fff001fef31 = t645;
    *(uint64_t*)0x7fff001fef30 = v14822;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14624;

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
    *(uint8_t*)0x7fff001fef67 = t646;
    *(uint8_t*)0x7fff001fef66 = t647;
    *(uint8_t*)0x7fff001fef65 = t648;
    *(uint8_t*)0x7fff001fef64 = t649;
    *(uint8_t*)0x7fff001fef63 = t650;
    *(uint8_t*)0x7fff001fef62 = t651;
    *(uint8_t*)0x7fff001fef61 = t652;
    *(uint64_t*)0x7fff001fef60 = v14621;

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
    *(uint8_t*)0x7fff001fef7f = t653;
    *(uint8_t*)0x7fff001fef7e = t654;
    *(uint8_t*)0x7fff001fef7d = t655;
    *(uint8_t*)0x7fff001fef7c = t656;
    *(uint8_t*)0x7fff001fef7b = t657;
    *(uint8_t*)0x7fff001fef7a = t658;
    *(uint8_t*)0x7fff001fef79 = t659;
    *(uint64_t*)0x7fff001fef78 = v14286;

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
    *(uint64_t*)0x7fff001fefb0 = v14986;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t660;
    *(uint8_t*)0x7fff001fefbe = t661;
    *(uint8_t*)0x7fff001fefbd = t662;
    *(uint8_t*)0x7fff001fefbc = t663;
    *(uint8_t*)0x7fff001fefbb = t664;
    *(uint8_t*)0x7fff001fefba = t665;
    *(uint8_t*)0x7fff001fefb9 = t666;
    *(uint64_t*)0x7fff001fefb8 = v14296;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14576;

    // 0x1803d1929: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15252;

    // 0x1815dea5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15285;

    // 0x1815dea70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15306;

    // 0x180559b7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t660;
    *(uint8_t*)0x7fff001fee36 = t661;
    *(uint8_t*)0x7fff001fee35 = t662;
    *(uint8_t*)0x7fff001fee34 = t663;
    *(uint8_t*)0x7fff001fee33 = t664;
    *(uint8_t*)0x7fff001fee32 = t665;
    *(uint8_t*)0x7fff001fee31 = t666;
    *(uint64_t*)0x7fff001fee30 = v14296;

    // 0x180559baa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe06c9ce0c0e22b01;

    // 0x180559bb1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v15395;

    // 0x180559bc4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe06c9ce0c0e22b02;

    // 0x180559bcb: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v15425;

    // 0x180559bfc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa5ba80e3e6bf85e7;

    // 0x180559c03: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15486;

    // 0x180559c17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa5ba80e3e6bf85e8;

    // 0x180559c1a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0x6b;
    *(uint8_t*)0x7fff001feded = 0xf8;
    *(uint8_t*)0x7fff001fedec = 0x6c;
    *(uint8_t*)0x7fff001fedeb = 0x37;
    *(uint8_t*)0x7fff001fedea = 0x70;
    *(uint8_t*)0x7fff001fede9 = 0x41;
    *(uint64_t*)0x7fff001fede8 = v15367;

    // 0x180559c22: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v15527;

    // 0x180559c38: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15544;

    // 0x180559c3c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v15540;

    // 0x180559c5e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf1;
    *(uint64_t*)0x7fff001fed60 = v15602;

    // 0x180559cfb: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x7d599a74;

    // 0x180559d55: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v15879;

    // 0x180559d6c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xc7;
    *(uint8_t*)0x7fff001fecbe = 0x76;
    *(uint8_t*)0x7fff001fecbd = 0x11;
    *(uint8_t*)0x7fff001fecbc = 0x57;
    *(uint8_t*)0x7fff001fecbb = 0xdd;
    *(uint8_t*)0x7fff001fecba = 0xef;
    *(uint8_t*)0x7fff001fecb9 = 0xfd;
    *(uint64_t*)0x7fff001fecb8 = v15915;

    // 0x180559db7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0x73;
    *(uint8_t*)0x7fff001fecc5 = 0x10;
    *(uint8_t*)0x7fff001fecc4 = 0xf1;
    *(uint8_t*)0x7fff001fecc3 = 0x72;
    *(uint8_t*)0x7fff001fecc2 = 0x44;
    *(uint8_t*)0x7fff001fecc1 = 0xbb;
    *(uint64_t*)0x7fff001fecc0 = v16004;

    // 0x180559dda: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x7c8b196756c117d6;

    // 0x180559dee: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x92;
    *(uint8_t*)0x7fff001fed4d = 0xdc;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0xf8;
    *(uint8_t*)0x7fff001fed4a = 0x91;
    *(uint8_t*)0x7fff001fed49 = 0xaf;
    *(uint64_t*)0x7fff001fed48 = v16058;

    // 0x180559dfa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf1;
    *(uint64_t*)0x7fff001fed80 = v16071;

    // 0x180559e06: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v16084;

    // 0x180559e12: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v16097;

    // 0x180559e1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v16110;

    // 0x180559e2d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t667;
    *(uint8_t*)0x7fff001fed8e = t668;
    *(uint8_t*)0x7fff001fed8d = t669;
    *(uint8_t*)0x7fff001fed8c = t670;
    *(uint8_t*)0x7fff001fed8b = t671;
    *(uint8_t*)0x7fff001fed8a = t672;
    *(uint8_t*)0x7fff001fed89 = t673;
    *(uint64_t*)0x7fff001fed88 = v16123;

    // 0x180559e3c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t674;
    *(uint8_t*)0x7fff001fed06 = t675;
    *(uint8_t*)0x7fff001fed05 = t676;
    *(uint8_t*)0x7fff001fed04 = t677;
    *(uint8_t*)0x7fff001fed03 = t678;
    *(uint8_t*)0x7fff001fed02 = t679;
    *(uint8_t*)0x7fff001fed01 = t680;
    *(uint64_t*)0x7fff001fed00 = v16136;

    // 0x180559e4b: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x80;
    *(uint8_t*)0x7fff001fecd2 = 0x29;
    *(uint8_t*)0x7fff001fecd1 = 0x1f;
    *(uint64_t*)0x7fff001fecd0 = v16149;

    // 0x180559e5a: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t681;
    *(uint8_t*)0x7fff001fecce = t682;
    *(uint8_t*)0x7fff001feccd = t683;
    *(uint8_t*)0x7fff001feccc = t684;
    *(uint8_t*)0x7fff001feccb = t685;
    *(uint8_t*)0x7fff001fecca = t686;
    *(uint8_t*)0x7fff001fecc9 = t687;
    *(uint64_t*)0x7fff001fecc8 = v16162;

    // 0x180559e69: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t688;
    *(uint8_t*)0x7fff001fed56 = t689;
    *(uint8_t*)0x7fff001fed55 = t690;
    *(uint8_t*)0x7fff001fed54 = t691;
    *(uint8_t*)0x7fff001fed53 = t692;
    *(uint8_t*)0x7fff001fed52 = t693;
    *(uint8_t*)0x7fff001fed51 = t694;
    *(uint64_t*)0x7fff001fed50 = v16175;

    // 0x180559e78: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t695;
    *(uint8_t*)0x7fff001fedae = t696;
    *(uint8_t*)0x7fff001fedad = t697;
    *(uint8_t*)0x7fff001fedac = t698;
    *(uint8_t*)0x7fff001fedab = t699;
    *(uint8_t*)0x7fff001fedaa = t700;
    *(uint8_t*)0x7fff001feda9 = t701;
    *(uint64_t*)0x7fff001feda8 = v16188;

    // 0x180559e87: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v16201;

    // 0x180559e96: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16214;

    // 0x180559ea2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16227;

    // 0x180559eb1: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v16240;

    // 0x180559ec6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16255;

    // 0x180559ee5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16304;

    // 0x180559f35: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v15248;

    // 0x180559fd9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xfe;
    *(uint8_t*)0x7fff001fece6 = 0xbb;
    *(uint8_t*)0x7fff001fece5 = 0xdd;
    *(uint8_t*)0x7fff001fece4 = 0x8f;
    *(uint8_t*)0x7fff001fece3 = 0xb9;
    *(uint8_t*)0x7fff001fece2 = 0xd0;
    *(uint8_t*)0x7fff001fece1 = 0x6d;
    *(uint64_t*)0x7fff001fece0 = v16574;

    // 0x18055a021: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x45;
    *(uint8_t*)0x7fff001fecee = 0xb4;
    *(uint8_t*)0x7fff001feced = 0xc1;
    *(uint8_t*)0x7fff001fecec = 0x80;
    *(uint8_t*)0x7fff001feceb = 0xf3;
    *(uint8_t*)0x7fff001fecea = 0x1d;
    *(uint8_t*)0x7fff001fece9 = 0x42;
    *(uint64_t*)0x7fff001fece8 = v16656;

    // 0x18055a060: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v16742;

    // 0x18055a0a2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v16828;

    // 0x18055a10b: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v16948;

    // 0x18055a116: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v16969;

    // 0x18055a134: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xc3;
    *(uint8_t*)0x7fff001fecfe = 0xa4;
    *(uint8_t*)0x7fff001fecfd = 0x4e;
    *(uint8_t*)0x7fff001fecfc = 0xd;
    *(uint8_t*)0x7fff001fecfb = 0x2b;
    *(uint8_t*)0x7fff001fecfa = 0x1;
    *(uint8_t*)0x7fff001fecf9 = 0x63;
    *(uint64_t*)0x7fff001fecf8 = v16995;

    // 0x18055a144: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17016;

    // 0x18055a167: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17063;

    // 0x18055a171: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17082;

    // 0x18055a1c9: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xec;
    *(uint64_t*)0x7fff001fed08 = v17183;

    // 0x18055a1e0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t702;
    *(uint8_t*)0x7fff001fee2e = t703;
    *(uint8_t*)0x7fff001fee2d = t704;
    *(uint8_t*)0x7fff001fee2c = t705;
    *(uint8_t*)0x7fff001fee2b = t706;
    *(uint8_t*)0x7fff001fee2a = t707;
    *(uint8_t*)0x7fff001fee29 = t708;
    *(uint64_t*)0x7fff001fee28 = v17212;

    // 0x18055a225: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16056;

    // 0x18055a22f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x77;
    *(uint8_t*)0x7fff001fed26 = 0x34;
    *(uint8_t*)0x7fff001fed25 = 0xeb;
    *(uint8_t*)0x7fff001fed24 = 0xd7;
    *(uint8_t*)0x7fff001fed23 = 0x85;
    *(uint8_t*)0x7fff001fed22 = 0x35;
    *(uint8_t*)0x7fff001fed21 = 0x66;
    *(uint64_t*)0x7fff001fed20 = v17296;

    // 0x18055a25b: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v17148;

    // 0x18055a27d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x82;
    *(uint8_t*)0x7fff001fed2e = 0xcb;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0xa8;
    *(uint8_t*)0x7fff001fed2b = 0xfe;
    *(uint8_t*)0x7fff001fed2a = 0x7d;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v17395;

    // 0x18055a2e9: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x76;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0x98;
    *(uint8_t*)0x7fff001fed34 = 0x3b;
    *(uint8_t*)0x7fff001fed33 = 0x82;
    *(uint8_t*)0x7fff001fed32 = 0xa9;
    *(uint8_t*)0x7fff001fed31 = 0x96;
    *(uint64_t*)0x7fff001fed30 = v17528;

    // 0x18055a322: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v17581;

    // 0x18055a3da: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v17805;

    // 0x18055a3f1: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x85;
    *(uint8_t*)0x7fff001fed76 = 0x55;
    *(uint8_t*)0x7fff001fed75 = 0x61;
    *(uint8_t*)0x7fff001fed74 = 0xa8;
    *(uint32_t*)0x7fff001fed74 = 0x855561a8;

    // 0x18055a3fa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v17846;

    // 0x18055a446: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1a32fa78a9fad98c;

    // 0x18055a4a7: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18053;

    // 0x18055a4d7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18119;

    // 0x18055a501: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v18174;

    // 0x18055a54d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18265;

    // 0x18055a5b1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1dce20123407061d;

    // 0x18055a5b8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18403;

    // 0x18055a604: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18489;

    // 0x18055a612: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0xc2;
    *(uint8_t*)0x7fff001fedb5 = 0x3a;
    *(uint8_t*)0x7fff001fedb4 = 0xbd;
    *(uint8_t*)0x7fff001fedb3 = 0x66;
    *(uint8_t*)0x7fff001fedb2 = 0x79;
    *(uint8_t*)0x7fff001fedb1 = 0x7;
    *(uint64_t*)0x7fff001fedb0 = v18518;

    // 0x18055a63d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18580;

    // 0x18055a659: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18619;

    // 0x18055a75e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18899;

    // 0x18055a7a4: movups xmmword ptr [r14 + rcx], xmm1
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x18055a7ce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3c70cb5f7e76110c;

    // 0x18055a806: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x7fff001fec97 = 0x77;
    *(uint8_t*)0x7fff001fec96 = 0x34;
    *(uint8_t*)0x7fff001fec95 = 0xeb;
    *(uint8_t*)0x7fff001fec94 = 0xd7;
    *(uint64_t*)0x7fff001fec90 = v19074;

    // 0x18055a83e: mov dword ptr [rsi + rdi], ecx
    *(uint8_t*)0x7fff001fec93 = 0x7d;
    *(uint8_t*)0x7fff001fec92 = 0x59;
    *(uint8_t*)0x7fff001fec91 = 0x9a;
    *(uint32_t*)0x7fff001fec90 = 0x7d599a74;

    // 0x18055a84b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xab;
    *(uint8_t*)0x7fff001fedbe = 0x39;
    *(uint8_t*)0x7fff001fedbd = 0x4f;
    *(uint8_t*)0x7fff001fedbc = 0xd5;
    *(uint8_t*)0x7fff001fedbb = 0xd9;
    *(uint8_t*)0x7fff001fedba = 0x9d;
    *(uint8_t*)0x7fff001fedb9 = 0x6d;
    *(uint64_t*)0x7fff001fedb8 = v19142;

    // 0x18055a896: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xcf;
    *(uint8_t*)0x7fff001fedf6 = 0xd5;
    *(uint8_t*)0x7fff001fedf5 = 0x68;
    *(uint8_t*)0x7fff001fedf4 = 0x9f;
    *(uint8_t*)0x7fff001fedf3 = 0x4e;
    *(uint8_t*)0x7fff001fedf2 = 0x69;
    *(uint8_t*)0x7fff001fedf1 = 0x3f;
    *(uint64_t*)0x7fff001fedf0 = v19259;

    // 0x18055a8c0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19206;

    // 0x18055a8cb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19327;

    // 0x18055a8d9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19354;

    // 0x18055a8fb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v19380;

    // 0x18055a988: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v19557;

    // 0x18055aa01: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0x64;
    *(uint8_t*)0x7fff001feda5 = 0x2b;
    *(uint8_t*)0x7fff001feda4 = 0x3d;
    *(uint8_t*)0x7fff001feda3 = 0x19;
    *(uint8_t*)0x7fff001feda2 = 0x50;
    *(uint8_t*)0x7fff001feda1 = 0x4d;
    *(uint64_t*)0x7fff001feda0 = v19674;

    // 0x18055aadb: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v19983;

    // 0x18055ab26: mov edx, r8d
    *(bytes<0>*)<sym> = t709;

    // 0x18055ab29: and edx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x18055ab31: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t711;

    // 0x18055ab3c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf1;
    *(uint64_t*)0x7fff001fee28 = v20095;

    // 0x18055ab40: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20040;

    // 0x18055ab5f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20161;

    // 0x18055ab69: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20176;

    // 0x18055ab70: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t712;

    // 0x18055ab7a: and edi, r14d
    *(bytes<0>*)<sym> = t713;

    // 0x18055ab7d: neg ecx
    *(bytes<0>*)<sym> = t714;

    // 0x18055ab7f: lea r12d, [r8 + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x18055ab83: add r12d, 0xb30ae
    *(bytes<0>*)<sym> = t716;

    // 0x18055ab8a: and r12d, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x18055ab9b: and ecx, 0x1b82f6c
    *(bytes<0>*)<sym> = t718;

    // 0x18055aba4: cmp edi, eax
    *(bytes<0>*)<sym> = t719;

    // 0x18055abac: cmp r12d, edi
    *(bytes<0>*)<sym> = t720;

    // 0x18055abb2: add esi, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x18055abba: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t722;

    // 0x18055abc1: and edi, r14d
    *(bytes<0>*)<sym> = t723;

    // 0x18055abc4: sub r10d, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x18055abc7: sub r10d, ebx
    *(bytes<0>*)<sym> = t725;

    // 0x18055abca: and r14d, r10d
    *(bytes<0>*)<sym> = t726;

    // 0x18055abdf: and r8d, 0x181d
    *(bytes<0>*)<sym> = t727;

    // 0x18055abe8: cmp edi, eax
    *(bytes<0>*)<sym> = t728;

    // 0x18055abef: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t729;

    // 0x18055abf8: and eax, r9d
    *(bytes<0>*)<sym> = t730;

    // 0x18055abfb: or eax, edx
    *(bytes<0>*)<sym> = t731;

    // 0x18055abfd: or ecx, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x18055abff: neg ecx
    *(bytes<0>*)<sym> = t733;

    // 0x18055ac03: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t734;

    // 0x18055ac0c: and edx, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x18055ac10: cmp r14d, edi
    *(bytes<0>*)<sym> = t736;

    // 0x18055ac16: or ecx, edx
    *(bytes<0>*)<sym> = t737;

    // 0x18055ac18: add ecx, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x18055ac1b: add eax, r10d
    *(bytes<0>*)<sym> = t739;

    // 0x18055ac1e: sub eax, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x18055ac34: add eax, 0xc0e
    *(bytes<0>*)<sym> = t741;

    // 0x18055ad4c: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0xd5;
    *(uint8_t*)0x7fff001fee45 = 0x68;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x4e;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x3f;
    *(uint64_t*)0x7fff001fee40 = v20855;

    // 0x18055ad54: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf1;
    *(uint64_t*)0x7fff001fee48 = v20868;

    // 0x18055ad5d: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v20881;

    // 0x18055ad69: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v20894;

    // 0x18055ad6e: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v20628;

    // 0x18055ad76: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v20652;

    // 0x18055ad7e: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x7f;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf1;
    *(uint64_t*)0x7fff001fef08 = v20811;

    // 0x18055adba: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v20979;

    // 0x18055ae54: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v21138;

    // 0x18055ae7e: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v21217;

    // 0x18055ae86: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21209;

    // 0x18055aeed: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v21337;

    // 0x1803fd9d4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x1803fd9d9;

    // 0x1803fd9e1: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x1803fd9e6;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t749;
    *(uint8_t*)0x7fff001feff6 = t750;
    *(uint8_t*)0x7fff001feff5 = t751;
    *(uint8_t*)0x7fff001feff4 = t752;
    *(uint8_t*)0x7fff001feff3 = t753;
    *(uint8_t*)0x7fff001feff2 = t754;
    *(uint8_t*)0x7fff001feff1 = t755;
    *(uint64_t*)0x7fff001feff0 = v21608;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t756;
    *(uint8_t*)0x7fff001fefee = t757;
    *(uint8_t*)0x7fff001fefed = t758;
    *(uint8_t*)0x7fff001fefec = t759;
    *(uint8_t*)0x7fff001fefeb = t760;
    *(uint8_t*)0x7fff001fefea = t761;
    *(uint8_t*)0x7fff001fefe9 = t762;
    *(uint64_t*)0x7fff001fefe8 = v21612;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v21628;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint64_t*)0x7fff001fefd8 = v21586;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t770;
    *(uint8_t*)0x7fff001fefd6 = t771;
    *(uint8_t*)0x7fff001fefd5 = t772;
    *(uint8_t*)0x7fff001fefd4 = t773;
    *(uint8_t*)0x7fff001fefd3 = t774;
    *(uint8_t*)0x7fff001fefd2 = t775;
    *(uint8_t*)0x7fff001fefd1 = t776;
    *(uint64_t*)0x7fff001fefd0 = v21642;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t777;
    *(uint8_t*)0x7fff001fefce = t778;
    *(uint8_t*)0x7fff001fefcd = t779;
    *(uint8_t*)0x7fff001fefcc = t780;
    *(uint8_t*)0x7fff001fefcb = t781;
    *(uint8_t*)0x7fff001fefca = t782;
    *(uint8_t*)0x7fff001fefc9 = t783;
    *(uint64_t*)0x7fff001fefc8 = v21620;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a873f: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
