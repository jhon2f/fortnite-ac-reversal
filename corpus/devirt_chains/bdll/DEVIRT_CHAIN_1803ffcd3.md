# Devirtualized pseudocode — chain bdll_1803ffcd3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ffcd3` |
| seed | `0xe071c699f50cc315` |
| insns_emulated | `4000` |
| expected_insns | `3821` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae0cea6c12c9761f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3588 |
| raw mem_writes | 2776 |
| stmts after lifting | 6318 |
| constant-only writes before fold | 4124 |
| constant-only writes after fold  | 4124 |
| byte-stores coalesced | 285 |
| stmts killed by DCE | 3210 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.27 |

## Final register state (meta.final_regs)

```
   rax = 0xae0cea6c12c975a1
   rcx = 0x8dfb0b41af9b2578
   rdx = 0xc17352012139089e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xae0cea6c12c97621
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3399)
    t2 = (v3404 ^ v3402)
    t3 = (v3406 * v3402)
    t4 = (v3432 >> 0x38)
    t5 = (v3451 >> 0x20)
    t6 = zext<?>(v3460)
    t7 = (v3453 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
    t8 = (v3472 ^ v3470)
    t9 = (v3474 * v3470)
   t10 = (v3485 >> 0x38)
   t11 = (v3519 >> 0x20)
   t12 = zext<?>(v3528)
   t13 = (v3521 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t14 = (v3463 ^ v3413)
   t15 = (v3538 * v3402)
   t16 = (v3531 ^ v3481)
   t17 = (v3558 ^ v3556)
   t18 = (v3560 * v3556)
   t19 = (v3571 >> 0x38)
   t20 = (v3549 * v3470)
   t21 = (v3545 ^ v3586)
   t22 = (v3597 >> 0x20)
   t23 = zext<?>(v3606)
   t24 = (v3599 >> (zext<64>(extract<7:0>(v3579)) & 0x3f))
   t25 = (v3616 ^ v3590)
   t26 = (v3609 ^ v3567)
   t27 = (v3625 * v3556)
   t28 = (v3400 ^ v3636)
   t29 = (v3638 * v3636)
   t30 = (v3649 >> 0x38)
   t31 = (v3632 ^ v3586)
   t32 = (v3667 >> 0x20)
   t33 = zext<?>(v3676)
   t34 = (v3669 >> (zext<64>(extract<7:0>(v3653)) & 0x3f))
   t35 = (v3686 ^ v3660)
   t36 = (v3688 | v3618)
   t37 = (v3679 ^ v3645)
   t38 = (v3702 * v3636)
   t39 = (v3709 ^ v3586)
   t40 = (v3720 ^ v3713)
   t41 = (v3722 | v3695)
   t42 = concat(extract<63:8>(v3785), ((v3790 == 0) ? 0x1 : 0x0))
   t43 = zext<?>(v3794)
   t44 = zext<?>(v3797)
   t45 = zext<?>(v3805)
   t46 = zext<?>(v3808)
   t47 = concat(0x0, ((v3828 == 0) ? 0x1 : 0x0))
   t48 = zext<?>(v3843)
   t49 = zext<?>(v3854)
   t50 = zext<?>(v3863)
   t51 = zext<?>(v3874)
   t52 = zext<?>(v3882)
   t53 = concat(0x4ce2ae8d1dd4b2, ((v3895 == 0) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v3660), ((v3895 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, ((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)))
   t57 = concat(0x0, (((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)))
   t58 = concat(0x0, ((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925)))
   t59 = concat(0x0, -(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))))
   t60 = concat(0x0, (-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8))
   t61 = concat(0x0, ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))
   t62 = zext<?>(v3961)
   t63 = zext<?>(v3964)
   t64 = concat(extract<63:8>(v3972), (extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)))
   t65 = concat(extract<63:8>(v3972), ((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)))
   t66 = concat(extract<63:8>(v3972), ~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))))
   t67 = concat(extract<63:8>(v3972), (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0)))
   t68 = concat(0x9875e7, (0x80 ^ (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0))))
   t69 = concat(0x9875e7, ((0x80 ^ (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3964)))
   t70 = concat(0x9875e7, (((0x80 ^ (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3964)) ^ (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0))))
   t71 = zext<?>(v4238)
   t72 = (v4252 * v4239)
   t73 = (v4254 + v3772)
   t74 = concat(extract<63:8>(v3972), 0x1)
   t75 = zext<?>(v4321)
   t76 = concat(extract<63:8>(v4322), 0x1)
   t77 = zext<?>(v4342)
   t78 = concat(extract<63:8>(v4345), (extract<7:0>((0x3 + v4324)) - 0x1))
   t79 = concat(extract<63:8>(v4345), ((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5))
   t80 = zext<?>(v4363)
   t81 = concat(extract<63:8>(v4345), (((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5) << 0x3))
   t82 = concat(extract<63:8>(v4345), ((((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5) << 0x3) | 0x5))
   t83 = concat(extract<63:8>(v4364), (((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5) & 0x7))
   t84 = concat(0x0, ((v4389 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v4322), 0x0)
   t86 = concat(extract<63:8>(v4322), ((v4389 == 1) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v3972), (((~(v4422) & ~(v4426)) == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((~(v4422) & ~(v4426)) == 1) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v4322), (((v4389 == 1) ? 0x1 : 0x0) - (((~(v4422) & ~(v4426)) == 1) ? 0x1 : 0x0)))
   t90 = concat(extract<63:8>(v4322), ((((v4389 == 1) ? 0x1 : 0x0) - (((~(v4422) & ~(v4426)) == 1) ? 0x1 : 0x0)) << 0x6))
   t91 = concat(extract<63:8>(v4345), (((((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5) << 0x3) | 0x5) & 0x3f))
   t92 = concat(extract<63:8>(v4345), ((((((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5) << 0x3) | 0x5) & 0x3f) | ((((v4389 == 1) ? 0x1 : 0x0) - (((~(v4422) & ~(v4426)) == 1) ? 0x1 : 0x0)) << 0x6)))
   t93 = zext<?>(v6576)
   t94 = zext<?>(v6579)
   t95 = zext<?>(v6589)
   t96 = zext<?>(v6592)
   t97 = zext<?>(v6613)
   t98 = zext<?>(v6618)
   t99 = (v6651 << 0x18)
  t100 = (v6655 | v6593)
  t101 = zext<?>(v6669)
  t102 = concat(0x0, (((~(v6695) & ~(v6699)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6781)
  t104 = (v6789 << 0x30)
  t105 = (v6662 & v6804)
  t106 = (v6806 - v6813)
  t107 = (v6815 + v6797)
  t108 = zext<?>(v6831)
  t109 = concat(extract<63:8>(v6832), (extract<7:0>(v6616) | 0x3))
  t110 = zext<?>(v6841)
  t111 = concat(extract<63:8>(v6842), (extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)))
  t112 = (v6823 * v4239)
  t113 = (v6854 + v3764)
  t114 = zext<?>(v6881)
  t115 = concat(extract<63:8>(v6882), (extract<7:0>(v6616) & 0x7))
  t116 = concat(extract<63:8>(v6844), (extract<7:0>((0x3 + v6616)) & 0x7))
  t117 = zext<?>(v6898)
  t118 = concat(extract<63:8>(v6899), ((extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)) & 0x7))
  t119 = concat(extract<63:8>(v6842), ((extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)) << 0x3))
  t120 = concat(extract<63:8>(v6882), (((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v6882), ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) - zext<?>(v6927)))
  t122 = concat(extract<63:8>(v6882), (((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) - zext<?>(v6927)) << 0x6))
  t123 = concat(extract<63:8>(v6842), (((extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)) << 0x3) & 0x38))
  t124 = concat(extract<63:8>(v6842), ((((extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)) << 0x3) & 0x38) | (((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) - zext<?>(v6927)) << 0x6)))
  t125 = zext<?>(v6973)
  t126 = concat(extract<63:8>(v6981), 0x0)
  t127 = concat(extract<63:8>(v7016), extract<7:0>(v6973))
  t128 = concat(extract<63:8>(v7018), (extract<7:0>(v6973) & 0x7))
  t129 = zext<?>(v7046)
  t130 = concat(extract<63:8>(v6616), (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v7016), (extract<7:0>(v6973) & 0x7))
  t132 = concat(extract<63:8>(v7054), (extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)))
  t133 = zext<?>(v7118)
  t134 = zext<?>(v7137)
  t135 = concat(extract<63:8>(v7054), ((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) << 0x3))
  t136 = concat(extract<63:8>(v7054), (((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v6973) & 0x7)))
  t137 = concat(extract<63:8>(v7119), ((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) & 0x7))
  t138 = concat(extract<63:8>(v7138), ((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) & 0x7))
  t139 = concat(extract<63:8>(v6974), (extract<7:0>(v6973) >> 0x6))
  t140 = concat(0x0, (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v7047), (extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v7047), ((v7214 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v7047), (((v7214 == 1) ? 0x1 : 0x0) & (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v7047), ((((v7214 == 1) ? 0x1 : 0x0) & (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)))
  t145 = concat(extract<63:8>(v6974), ((extract<7:0>(v6973) >> 0x6) + ((((v7214 == 1) ? 0x1 : 0x0) & (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))))
  t146 = concat(extract<63:8>(v6974), (((extract<7:0>(v6973) >> 0x6) + ((((v7214 == 1) ? 0x1 : 0x0) & (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))) << 0x6))
  t147 = concat(extract<63:8>(v7054), ((((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v6973) & 0x7)) & 0x3f))
  t148 = concat(extract<63:8>(v7054), (((((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v6973) & 0x7)) & 0x3f) | (((extract<7:0>(v6973) >> 0x6) + ((((v7214 == 1) ? 0x1 : 0x0) & (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t149 = zext<?>(v7351)
  t150 = zext<?>(v7381)
  t151 = zext<?>(v7389)
  t152 = zext<?>(v7401)
  t153 = concat(0x0, (((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7426)
  t155 = zext<?>(v7437)
  t156 = concat(extract<63:16>(v7427), extract<15:0>(v7426))
  t157 = zext<?>(v7461)
  t158 = zext<?>(v7464)
  t159 = zext<?>(v7472)
  t160 = zext<?>(v7480)
  t161 = zext<?>(v7488)
  t162 = concat(extract<63:8>(v7390), ((v7501 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, ((((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, (((((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7488)))
  t165 = concat(0x0, ((((((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7488)) - zext<?>(v7522)))
  t166 = zext<?>(v7537)
  t167 = zext<?>(v7540)
  t168 = zext<?>(v7550)
  t169 = zext<?>(v7558)
  t170 = (v7596 * v7658)
  t171 = (v7650 + v7660)
  t172 = (v7660 + v7698)
  t173 = (v7881 * v7658)
  t174 = (v7889 + v7698)
  t175 = (v8656 * v4239)
  t176 = (v8676 + v8684)
  t177 = (v9405 * v9441)
  t178 = (v9433 + v9443)
  t179 = concat(0x2c0922827bc375, (0x1 | v4237))
  t180 = zext<?>(v10251)
  t181 = (v10254 * v9533)
  t182 = (v10311 + v10261)
  t183 = concat(extract<63:8>(v11029), 0x0)
  t184 = (v11415 * v11389)
  t185 = (v11445 * v11389)
  t186 = -(v11389)
  t187 = (v11535 + v11523)
  t188 = (v11541 + v11523)
  t189 = -(v12157)
  t190 = (v12183 - v12175)
  t191 = -(v12193)
  t192 = (v12592 - v12596)
  t193 = (v12118 - v12610)
  t194 = (v12634 - v12638)
  t195 = (v12648 + v12640)
  t196 = (v12832 - v12638)
  t197 = (v12818 - v12638)
  t198 = (v12898 + v12890)
  t199 = (v12908 - v12638)
  t200 = (v12976 + v12968)
  t201 = (v13077 * v13051)
  t202 = (v13063 * v13051)
  t203 = (v13177 * v13051)
  t204 = -(v13310)
  t205 = (v18963 ^ v18959)
  t206 = (v18965 * v18959)
  t207 = (v18976 >> 0xe)
  t208 = (v18999 >> 0x20)
  t209 = zext<?>(v19008)
  t210 = (v19001 >> (zext<64>(extract<7:0>(v18982)) & 0x3f))
  t211 = (v19020 ^ v19018)
  t212 = (v19022 * v19018)
  t213 = (v19033 >> 0xe)
  t214 = (v19058 >> 0x20)
  t215 = zext<?>(v19067)
  t216 = (v19060 >> (zext<64>(extract<7:0>(v19039)) & 0x3f))
  t217 = (v19011 ^ v18972)
  t218 = (v19077 * v18959)
  t219 = (v19070 ^ v19029)
  t220 = (v19088 * v19018)
  t221 = (v19095 ^ v19084)
  t222 = concat(0x0, ((v19157 == 1) ? 0x1 : 0x0))
  t223 = (v19163 ^ v19161)
  t224 = (v19165 * v19161)
  t225 = (v19176 >> 0xe)
  t226 = (v19187 >> 0x20)
  t227 = zext<?>(v19196)
  t228 = (v19189 >> (zext<64>(extract<7:0>(v19180)) & 0x3f))
  t229 = (v19199 ^ v19172)
  t230 = (v19206 * v19161)
  t231 = (v19213 ^ v19084)
  t232 = concat(0x0, ((v19239 == 1) ? 0x1 : 0x0))
  t233 = (v19245 ^ v19243)
  t234 = (v19247 * v19243)
  t235 = (v19258 >> 0xe)
  t236 = (v19269 >> 0x20)
  t237 = zext<?>(v19278)
  t238 = (v19271 >> (zext<64>(extract<7:0>(v19262)) & 0x3f))
  t239 = (v19281 ^ v19254)
  t240 = (v19288 * v19243)
  t241 = zext<?>(v19299)
  t242 = concat(extract<63:8>(v19300), (((v19157 == 1) ? 0x1 : 0x0) & ((v19239 == 1) ? 0x1 : 0x0)))
  t243 = concat(extract<63:8>(v19300), 0x0)
  t244 = (v19295 ^ v19084)
  t245 = concat(0x0, ((v19338 == 1) ? 0x1 : 0x0))
  t246 = (v19350 ^ v19348)
  t247 = (v19352 * v19348)
  t248 = (v19363 >> 0xe)
  t249 = (v19389 >> 0x20)
  t250 = zext<?>(v19398)
  t251 = (v19391 >> (zext<64>(extract<7:0>(v19367)) & 0x3f))
  t252 = (v19401 ^ v19359)
  t253 = (v19408 * v19348)
  t254 = (v19415 ^ v19084)
  t255 = (v19437 - v19050)
  t256 = (v19499 + v19473)
  t257 = zext<?>(v19782)
  t258 = (v20252 * v20254)
  t259 = (v20274 - v20270)
  t260 = (v20260 - v20270)
  t261 = (v20434 ^ v20508)
  t262 = (v20532 - v20510)
  t263 = (v20576 + v20569)
  t264 = (v20598 - v20510)
  t265 = (v20600 - v20594)
  t266 = (v20620 + v20510)
  t267 = (v20735 & v20508)
  t268 = (v20739 * 0x2)
  t269 = (v20727 + v20508)
  t270 = (v20750 - v20748)
  t271 = (v20737 >> 0x22)
  t272 = zext<?>(v20780)
  t273 = (v20508 & v20519)
  t274 = (v20752 & v20519)
  t275 = (v20762 >> 0x23)
  t276 = zext<?>(v20838)
  t277 = (v20754 & v20519)
  t278 = zext<?>(v20862)
  t279 = (v20863 << 0x23)
  t280 = (v20886 + v20879)
  t281 = (v20906 * v20908)
  t282 = (v20914 - v20902)
  t283 = (v20930 - v20902)
  t284 = (v21162 * v21164)
  t285 = (v21164 + v21170)
  t286 = (v21166 + v21170)
  t287 = (v21180 - v21188)
  t288 = (v21172 - v21188)
  t289 = (v21188 + v15469)
  t290 = (v22210 + v19419)
  t291 = (v22599 * v22597)
  t292 = (v22605 >> 0x20)
  t293 = (v22614 >> 0x3c)
  t294 = (v22607 >> (zext<64>(extract<7:0>(v22616)) & 0x3f))
  t295 = (v22623 ^ v22601)
  t296 = (v22630 * v22597)
  t297 = (v22637 ^ v22439)
  t298 = (v22665 * v22641)
  t299 = (v22671 ^ v22439)
  t300 = (v22673 ^ v22667)
  t301 = (v22687 * v22641)
  t302 = (v22693 ^ v22689)
  t303 = (v22641 * v22595)
  t304 = (v22732 - v22728)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2247)
  t362 = extract<55:48>(v2247)
  t363 = extract<47:40>(v2247)
  t364 = extract<39:32>(v2247)
  t365 = extract<31:24>(v2247)
  t366 = extract<23:16>(v2247)
  t367 = extract<15:8>(v2247)
  t368 = extract<63:56>(v2058)
  t369 = extract<55:48>(v2058)
  t370 = extract<47:40>(v2058)
  t371 = extract<39:32>(v2058)
  t372 = extract<31:24>(v2058)
  t373 = extract<23:16>(v2058)
  t374 = extract<15:8>(v2058)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<31:0>(v3397)
  t390 = extract<31:0>(v3436)
  t391 = extract<31:0>(v3491)
  t392 = extract<31:0>(v3579)
  t393 = extract<31:0>(v3653)
  t394 = (v3794 >> 0x1c)
  t395 = (v3805 >> 0xe)
  t396 = (extract<31:0>(v3397) & 0x3fff)
  t397 = extract<63:56>(v3397)
  t398 = extract<55:48>(v3397)
  t399 = extract<47:40>(v3397)
  t400 = extract<39:32>(v3397)
  t401 = extract<31:24>(v3397)
  t402 = extract<23:16>(v3397)
  t403 = extract<15:8>(v3397)
  t404 = (v3808 + extract<31:0>(v3841))
  t405 = (0x2 - v3843)
  t406 = -(v3843)
  t407 = (v3863 & 0x3fff)
  t408 = (v3854 & 0x3fff)
  t409 = (extract<15:0>(v3882) - extract<15:0>(v3874))
  t410 = (v3961 >> 0x1f)
  t411 = extract<63:56>(v4053)
  t412 = extract<55:48>(v4053)
  t413 = extract<47:40>(v4053)
  t414 = extract<39:32>(v4053)
  t415 = extract<31:24>(v4053)
  t416 = extract<23:16>(v4053)
  t417 = extract<15:8>(v4053)
  t418 = extract<63:56>(v4066)
  t419 = extract<55:48>(v4066)
  t420 = extract<47:40>(v4066)
  t421 = extract<39:32>(v4066)
  t422 = extract<31:24>(v4066)
  t423 = extract<23:16>(v4066)
  t424 = extract<15:8>(v4066)
  t425 = extract<63:56>(v4092)
  t426 = extract<55:48>(v4092)
  t427 = extract<47:40>(v4092)
  t428 = extract<39:32>(v4092)
  t429 = extract<31:24>(v4092)
  t430 = extract<23:16>(v4092)
  t431 = extract<15:8>(v4092)
  t432 = extract<63:56>(v4105)
  t433 = extract<55:48>(v4105)
  t434 = extract<47:40>(v4105)
  t435 = extract<39:32>(v4105)
  t436 = extract<31:24>(v4105)
  t437 = extract<23:16>(v4105)
  t438 = extract<15:8>(v4105)
  t439 = extract<63:56>(v4118)
  t440 = extract<55:48>(v4118)
  t441 = extract<47:40>(v4118)
  t442 = extract<39:32>(v4118)
  t443 = extract<31:24>(v4118)
  t444 = extract<23:16>(v4118)
  t445 = extract<15:8>(v4118)
  t446 = extract<63:56>(v4157)
  t447 = extract<55:48>(v4157)
  t448 = extract<47:40>(v4157)
  t449 = extract<39:32>(v4157)
  t450 = extract<31:24>(v4157)
  t451 = extract<23:16>(v4157)
  t452 = extract<15:8>(v4157)
  t453 = (((0x80 ^ (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3964)) ^ (~(((extract<7:0>(v3964) & ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3)) ^ ((-(((((((v3828 == 0) ? 0x1 : 0x0) & ((v3895 == 1) ? 0x1 : 0x0)) | ((v3895 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3797)) - zext<?>(v3925))) & 0x8) >> 0x3))) & ((v3790 == 0) ? 0x1 : 0x0)))
  t454 = zext<?>(v4237)
  t455 = extract<63:56>(v4239)
  t456 = extract<55:48>(v4239)
  t457 = extract<47:40>(v4239)
  t458 = extract<39:32>(v4239)
  t459 = extract<31:24>(v4238)
  t460 = extract<23:16>(v4238)
  t461 = extract<15:8>(v4238)
  t462 = extract<31:0>(v4311)
  t463 = extract<31:0>((0x3 + v4324))
  t464 = extract<31:0>(v4355)
  t465 = (extract<7:0>((0x3 + v4324)) - 0x3)
  t466 = ((((extract<7:0>((0x3 + v4324)) - 0x1) + 0x5) & 0x7) - extract<7:0>((0x3 + v4324)))
  t467 = extract<31:0>(v6574)
  t468 = (v6576 & 0xffffff)
  t469 = (v6589 & 0xffffff)
  t470 = (v6613 >> 0x18)
  t471 = (v6618 & 0xffffff)
  t472 = (v6618 - v6669)
  t473 = extract<31:0>(v6701)
  t474 = extract<31:0>(v6616)
  t475 = extract<31:0>((0x3 + v6616))
  t476 = extract<31:0>(v6846)
  t477 = ((extract<7:0>(v6616) & 0x7) - (extract<7:0>((0x3 + v6616)) & 0x7))
  t478 = ((extract<7:0>((0x3 + v6616)) & 0x7) - ((extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)) & 0x7))
  t479 = (0xa21bbfe9 >> (zext<32>(((((extract<7:0>((0x3 + v6616)) - (extract<7:0>(v6616) | 0x3)) << 0x3) & 0x38) | (((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) - zext<?>(v6927)) << 0x6))) & 0x1f))
  t480 = (v6973 >> 0x3)
  t481 = -((extract<7:0>(v6973) & 0x7))
  t482 = extract<31:0>(v7110)
  t483 = extract<31:0>(v7129)
  t484 = -(((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) & 0x7))
  t485 = ((extract<7:0>(v7046) + (((~(v7085) & ~(v7089)) == 1) ? 0x1 : 0x0)) & 0x7)
  t486 = concat(v6967, v6968, v6969, v7337)
  t487 = (v7351 & 0x3fff)
  t488 = (v7351 >> 0xe)
  t489 = -(extract<15:0>(v7381))
  t490 = (v7401 + extract<31:0>(v7424))
  t491 = (v7426 & 0x3fff)
  t492 = extract<31:0>(v7453)
  t493 = (extract<31:0>(v7453) << 0xe)
  t494 = (v7464 | v7389)
  t495 = (v7461 & 0x3fff)
  t496 = (v7351 >> 0x1c)
  t497 = (extract<15:0>(v7437) - extract<15:0>(v7480))
  t498 = ((((((~(v7418) & ~(v7422)) == 1) ? 0x1 : 0x0) & ((v7501 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7488)) - zext<?>(v7522))
  t499 = zext<?>(v7536)
  t500 = (v7537 << 0x1c)
  t501 = (v7472 & 0xfffffff)
  t502 = (v7550 | v7540)
  t503 = extract<31:24>(v7558)
  t504 = extract<23:16>(v7558)
  t505 = extract<15:8>(v7558)
  t506 = (0x1 | v4237)
  t507 = zext<?>(v10250)
  t508 = extract<63:56>(v10357)
  t509 = extract<55:48>(v10357)
  t510 = extract<47:40>(v10357)
  t511 = extract<39:32>(v10357)
  t512 = extract<31:24>(v10357)
  t513 = extract<23:16>(v10357)
  t514 = extract<15:8>(v10357)
  t515 = extract<63:56>(v11711)
  t516 = extract<55:48>(v11711)
  t517 = extract<47:40>(v11711)
  t518 = extract<39:32>(v11711)
  t519 = extract<31:24>(v11711)
  t520 = extract<23:16>(v11711)
  t521 = extract<15:8>(v11711)
  t522 = extract<63:56>(v11834)
  t523 = extract<55:48>(v11834)
  t524 = extract<47:40>(v11834)
  t525 = extract<39:32>(v11834)
  t526 = extract<31:24>(v11834)
  t527 = extract<23:16>(v11834)
  t528 = extract<15:8>(v11834)
  t529 = extract<63:56>(v12322)
  t530 = extract<55:48>(v12322)
  t531 = extract<47:40>(v12322)
  t532 = extract<39:32>(v12322)
  t533 = extract<31:24>(v12322)
  t534 = extract<23:16>(v12322)
  t535 = extract<15:8>(v12322)
  t536 = extract<63:56>(v13030)
  t537 = extract<55:48>(v13030)
  t538 = extract<47:40>(v13030)
  t539 = extract<39:32>(v13030)
  t540 = extract<31:24>(v13030)
  t541 = extract<23:16>(v13030)
  t542 = extract<15:8>(v13030)
  t543 = extract<63:56>(v13326)
  t544 = extract<55:48>(v13326)
  t545 = extract<47:40>(v13326)
  t546 = extract<39:32>(v13326)
  t547 = extract<31:24>(v13326)
  t548 = extract<23:16>(v13326)
  t549 = extract<15:8>(v13326)
  t550 = extract<63:56>(v14313)
  t551 = extract<55:48>(v14313)
  t552 = extract<47:40>(v14313)
  t553 = extract<39:32>(v14313)
  t554 = extract<31:24>(v14313)
  t555 = extract<23:16>(v14313)
  t556 = extract<15:8>(v14313)
  t557 = extract<63:56>(v14326)
  t558 = extract<55:48>(v14326)
  t559 = extract<47:40>(v14326)
  t560 = extract<39:32>(v14326)
  t561 = extract<31:24>(v14326)
  t562 = extract<23:16>(v14326)
  t563 = extract<15:8>(v14326)
  t564 = extract<63:56>(v14339)
  t565 = extract<55:48>(v14339)
  t566 = extract<47:40>(v14339)
  t567 = extract<39:32>(v14339)
  t568 = extract<31:24>(v14339)
  t569 = extract<23:16>(v14339)
  t570 = extract<15:8>(v14339)
  t571 = extract<63:56>(v14365)
  t572 = extract<55:48>(v14365)
  t573 = extract<47:40>(v14365)
  t574 = extract<39:32>(v14365)
  t575 = extract<31:24>(v14365)
  t576 = extract<23:16>(v14365)
  t577 = extract<15:8>(v14365)
  t578 = extract<63:56>(v13277)
  t579 = extract<55:48>(v13277)
  t580 = extract<47:40>(v13277)
  t581 = extract<39:32>(v13277)
  t582 = extract<31:24>(v13277)
  t583 = extract<23:16>(v13277)
  t584 = extract<15:8>(v13277)
  t585 = extract<63:56>(v14389)
  t586 = extract<55:48>(v14389)
  t587 = extract<47:40>(v14389)
  t588 = extract<39:32>(v14389)
  t589 = extract<31:24>(v14389)
  t590 = extract<23:16>(v14389)
  t591 = extract<15:8>(v14389)
  t592 = extract<63:56>(v15296)
  t593 = extract<55:48>(v15296)
  t594 = extract<47:40>(v15296)
  t595 = extract<39:32>(v15296)
  t596 = extract<31:24>(v15296)
  t597 = extract<23:16>(v15296)
  t598 = extract<15:8>(v15296)
  t599 = extract<63:56>(v15631)
  t600 = extract<55:48>(v15631)
  t601 = extract<47:40>(v15631)
  t602 = extract<39:32>(v15631)
  t603 = extract<31:24>(v15631)
  t604 = extract<23:16>(v15631)
  t605 = extract<15:8>(v15631)
  t606 = extract<63:56>(v15670)
  t607 = extract<55:48>(v15670)
  t608 = extract<47:40>(v15670)
  t609 = extract<39:32>(v15670)
  t610 = extract<31:24>(v15670)
  t611 = extract<23:16>(v15670)
  t612 = extract<15:8>(v15670)
  t613 = extract<63:56>(v15696)
  t614 = extract<55:48>(v15696)
  t615 = extract<47:40>(v15696)
  t616 = extract<39:32>(v15696)
  t617 = extract<31:24>(v15696)
  t618 = extract<23:16>(v15696)
  t619 = extract<15:8>(v15696)
  t620 = extract<63:56>(v15709)
  t621 = extract<55:48>(v15709)
  t622 = extract<47:40>(v15709)
  t623 = extract<39:32>(v15709)
  t624 = extract<31:24>(v15709)
  t625 = extract<23:16>(v15709)
  t626 = extract<15:8>(v15709)
  t627 = extract<63:56>(v15722)
  t628 = extract<55:48>(v15722)
  t629 = extract<47:40>(v15722)
  t630 = extract<39:32>(v15722)
  t631 = extract<31:24>(v15722)
  t632 = extract<23:16>(v15722)
  t633 = extract<15:8>(v15722)
  t634 = extract<63:56>(v15735)
  t635 = extract<55:48>(v15735)
  t636 = extract<47:40>(v15735)
  t637 = extract<39:32>(v15735)
  t638 = extract<31:24>(v15735)
  t639 = extract<23:16>(v15735)
  t640 = extract<15:8>(v15735)
  t641 = extract<63:56>(v15748)
  t642 = extract<55:48>(v15748)
  t643 = extract<47:40>(v15748)
  t644 = extract<39:32>(v15748)
  t645 = extract<31:24>(v15748)
  t646 = extract<23:16>(v15748)
  t647 = extract<15:8>(v15748)
  t648 = extract<31:0>(v18982)
  t649 = extract<31:0>(v19039)
  t650 = (v19135 - v19142)
  t651 = extract<31:0>(v19180)
  t652 = (v19217 - v19224)
  t653 = extract<31:0>(v19262)
  t654 = extract<31:0>(v19159)
  t655 = (v19316 - v19323)
  t656 = extract<31:0>(v19367)
  t657 = extract<63:56>(v19419)
  t658 = extract<55:48>(v19419)
  t659 = extract<47:40>(v19419)
  t660 = extract<39:32>(v19419)
  t661 = extract<31:24>(v19419)
  t662 = extract<23:16>(v19419)
  t663 = extract<15:8>(v19419)
  t664 = (extract<31:0>(v19241) & extract<31:0>(v19159))
  t665 = extract<63:56>(v20360)
  t666 = extract<55:48>(v20360)
  t667 = extract<47:40>(v20360)
  t668 = extract<39:32>(v20360)
  t669 = extract<31:24>(v20360)
  t670 = extract<23:16>(v20360)
  t671 = extract<15:8>(v20360)
  t672 = extract<63:56>(v20628)
  t673 = extract<55:48>(v20628)
  t674 = extract<47:40>(v20628)
  t675 = extract<39:32>(v20628)
  t676 = extract<31:24>(v20628)
  t677 = extract<23:16>(v20628)
  t678 = extract<15:8>(v20628)
  t679 = (extract<31:0>(v20764) & 0xc0eee0b)
  t680 = (v20809 - v20802)
  t681 = ((0x6077705 + extract<31:0>(v20816)) + zext<?>(v20832))
  t682 = (v20809 - v20847)
  t683 = (v20838 - (v20780 + zext<?>(v20856)))
  t684 = extract<63:56>(v21012)
  t685 = extract<55:48>(v21012)
  t686 = extract<47:40>(v21012)
  t687 = extract<39:32>(v21012)
  t688 = extract<31:24>(v21012)
  t689 = extract<23:16>(v21012)
  t690 = extract<15:8>(v21012)
  t691 = extract<63:56>(v21242)
  t692 = extract<55:48>(v21242)
  t693 = extract<47:40>(v21242)
  t694 = extract<39:32>(v21242)
  t695 = extract<31:24>(v21242)
  t696 = extract<23:16>(v21242)
  t697 = extract<15:8>(v21242)
  t698 = extract<63:56>(v22218)
  t699 = extract<55:48>(v22218)
  t700 = extract<47:40>(v22218)
  t701 = extract<39:32>(v22218)
  t702 = extract<31:24>(v22218)
  t703 = extract<23:16>(v22218)
  t704 = extract<15:8>(v22218)
  t705 = extract<63:56>(v22445)
  t706 = extract<55:48>(v22445)
  t707 = extract<47:40>(v22445)
  t708 = extract<39:32>(v22445)
  t709 = extract<31:24>(v22445)
  t710 = extract<23:16>(v22445)
  t711 = extract<15:8>(v22445)
  t712 = extract<63:56>(v22449)
  t713 = extract<55:48>(v22449)
  t714 = extract<47:40>(v22449)
  t715 = extract<39:32>(v22449)
  t716 = extract<31:24>(v22449)
  t717 = extract<23:16>(v22449)
  t718 = extract<15:8>(v22449)
  t719 = extract<63:56>(v22469)
  t720 = extract<55:48>(v22469)
  t721 = extract<47:40>(v22469)
  t722 = extract<39:32>(v22469)
  t723 = extract<31:24>(v22469)
  t724 = extract<23:16>(v22469)
  t725 = extract<15:8>(v22469)
  t726 = extract<63:56>(v22465)
  t727 = extract<55:48>(v22465)
  t728 = extract<47:40>(v22465)
  t729 = extract<39:32>(v22465)
  t730 = extract<31:24>(v22465)
  t731 = extract<23:16>(v22465)
  t732 = extract<15:8>(v22465)
  t733 = extract<63:56>(v22457)
  t734 = extract<55:48>(v22457)
  t735 = extract<47:40>(v22457)
  t736 = extract<39:32>(v22457)
  t737 = extract<31:24>(v22457)
  t738 = extract<23:16>(v22457)
  t739 = extract<15:8>(v22457)
  t740 = extract<7:0>(v22734)
  t741 = (0x2 * extract<7:0>(v22734))
  t742 = (0x3 * extract<7:0>(v22734))
  t743 = (0x4 * extract<7:0>(v22734))
  t744 = (0x5 * extract<7:0>(v22734))
  t745 = (0x6 * extract<7:0>(v22734))
  t746 = (0x7 * extract<7:0>(v22734))
  t747 = (0x8 * extract<7:0>(v22734))
  t748 = (0x9 * extract<7:0>(v22734))
  t749 = (0xa * extract<7:0>(v22734))
  t750 = (0xb * extract<7:0>(v22734))
  t751 = (0xc * extract<7:0>(v22734))
  t752 = (0xd * extract<7:0>(v22734))
  t753 = (0xe * extract<7:0>(v22734))
  t754 = (0xf * extract<7:0>(v22734))
  t755 = (0x10 * extract<7:0>(v22734))
  t756 = (0x11 * extract<7:0>(v22734))
  t757 = (0x12 * extract<7:0>(v22734))
  t758 = (0x13 * extract<7:0>(v22734))
  t759 = (0x14 * extract<7:0>(v22734))
  t760 = (0x15 * extract<7:0>(v22734))
  t761 = (0x16 * extract<7:0>(v22734))
  t762 = (0x17 * extract<7:0>(v22734))
  t763 = (0x18 * extract<7:0>(v22734))
  t764 = (0x19 * extract<7:0>(v22734))
  t765 = (0x1a * extract<7:0>(v22734))
  t766 = (0x1b * extract<7:0>(v22734))
  t767 = (0x1c * extract<7:0>(v22734))
  t768 = (0x1d * extract<7:0>(v22734))
  t769 = (0x1e * extract<7:0>(v22734))
  t770 = (0x1f * extract<7:0>(v22734))
  t771 = (0x20 * extract<7:0>(v22734))
  t772 = (0x21 * extract<7:0>(v22734))
  t773 = (0x22 * extract<7:0>(v22734))
  t774 = (0x23 * extract<7:0>(v22734))
  t775 = (0x24 * extract<7:0>(v22734))
  t776 = (0x25 * extract<7:0>(v22734))
  t777 = (0x26 * extract<7:0>(v22734))
  t778 = (0x27 * extract<7:0>(v22734))
  t779 = (0x28 * extract<7:0>(v22734))
  t780 = (0x29 * extract<7:0>(v22734))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813220f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815d6fb1: mov rbp, rsp
    rbp = v2770;

    // 0x1815d6fbb: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1815d6fca: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1815d6fd2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1815d6ff6: mov rax, rdx
    rax = v2792;

    // 0x1815d6ffc: mov r8, rax
    r8 = v2843;

    // 0x1815d701a: mov rdi, r9
    rdi = v2805;

    // 0x1815d701d: mov r11, r9
    r11 = v2805;

    // 0x1815d7020: xor rdi, rsi
    rdi = v2873;

    // 0x1815d7030: mov rax, rdi
    rax = v2886;

    // 0x1815d703b: mov r8, rdi
    r8 = v2886;

    // 0x1815d7051: mov r10, r11
    r10 = v2877;

    // 0x1815d7054: xor r10, r9
    r10 = v2944;

    // 0x1815d705b: mov rax, r10
    rax = v2955;

    // 0x1815d7070: mov r13, rcx
    r13 = v2972;

    // 0x1815d7073: mov rdx, r10
    rdx = v2955;

    // 0x1815d7093: mov r10, r11
    r10 = v2877;

    // 0x1815d709d: xor r10, rdi
    r10 = v3018;

    // 0x1815d70a4: mov rax, r10
    rax = v3040;

    // 0x1815d70b6: mov rsi, r10
    rsi = v3040;

    // 0x1815d70cc: xor r11, r9
    r11 = v3081;

    // 0x1815d70d3: mov rax, r11
    rax = v3090;

    // 0x1815d70e2: mov rdi, r11
    rdi = v3090;

    // 0x1815d712a: mov rdi, rcx
    rdi = v3229;

    // 0x1815d71a4: mov rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x1815d71ae: mov rdx, rax
    rdx = v3376;

    // 0x1815d71b8: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x1815d71bd: mov eax, r8d
    rax = t1;

    // 0x1815d71ca: mov r11, rax
    r11 = v3400;

    // 0x1815d71cd: xor r11, r10
    r11 = t2;

    // 0x1815d71d0: imul r11, r10
    r11 = t3;

    // 0x1815d71dc: mov rsi, r11
    rsi = v3413;

    // 0x1815d71e2: shr rsi, cl
    rsi = t4;

    // 0x1815d71e8: mov r9, r11
    r9 = v3413;

    // 0x1815d71eb: shr r9, 0x20
    r9 = t5;

    // 0x1815d71ef: mov ecx, esi
    rcx = t6;

    // 0x1815d71f1: shr r9, cl
    r9 = t7;

    // 0x1815d71fe: mov r14, rax
    r14 = v3400;

    // 0x1815d7201: xor r14, rbx
    r14 = t8;

    // 0x1815d7204: imul r14, rbx
    r14 = t9;

    // 0x1815d7208: mov rsi, r14
    rsi = v3481;

    // 0x1815d7211: shr rsi, cl
    rsi = t10;

    // 0x1815d7225: mov rdi, r14
    rdi = v3481;

    // 0x1815d7228: shr rdi, 0x20
    rdi = t11;

    // 0x1815d722c: mov ecx, esi
    rcx = t12;

    // 0x1815d722e: shr rdi, cl
    rdi = t13;

    // 0x1815d7231: xor r9, r11
    r9 = t14;

    // 0x1815d7234: imul r9, r10
    r9 = t15;

    // 0x1815d7238: xor rdi, r14
    rdi = t16;

    // 0x1815d7245: mov r15, rax
    r15 = v3400;

    // 0x1815d7248: xor r15, r14
    r15 = t17;

    // 0x1815d724b: imul r15, r14
    r15 = t18;

    // 0x1815d724f: mov rsi, r15
    rsi = v3567;

    // 0x1815d725a: shr rsi, cl
    rsi = t19;

    // 0x1815d725d: imul rdi, rbx
    rdi = t20;

    // 0x1815d7261: xor r9, rdi
    r9 = t21;

    // 0x1815d7264: mov r10, r15
    r10 = v3567;

    // 0x1815d7267: shr r10, 0x20
    r10 = t22;

    // 0x1815d726b: mov ecx, esi
    rcx = t23;

    // 0x1815d726d: shr r10, cl
    r10 = t24;

    // 0x1815d727a: xor r11, r9
    r11 = t25;

    // 0x1815d727d: xor r10, r15
    r10 = t26;

    // 0x1815d7280: imul r10, r14
    r10 = t27;

    // 0x1815d728e: xor rax, r9
    rax = t28;

    // 0x1815d7291: imul rax, r9
    rax = t29;

    // 0x1815d7295: mov rsi, rax
    rsi = v3645;

    // 0x1815d729a: shr rsi, cl
    rsi = t30;

    // 0x1815d729d: xor r10, rdi
    r10 = t31;

    // 0x1815d72a0: mov rbx, rax
    rbx = v3645;

    // 0x1815d72a3: shr rbx, 0x20
    rbx = t32;

    // 0x1815d72a7: mov ecx, esi
    rcx = t33;

    // 0x1815d72a9: shr rbx, cl
    rbx = t34;

    // 0x1815d72b6: xor rcx, r10
    rcx = t35;

    // 0x1815d72b9: or rcx, r11
    rcx = t36;

    // 0x1815d72bc: xor rbx, rax
    rbx = t37;

    // 0x1815d72bf: imul rbx, r9
    rbx = t38;

    // 0x1815d72c3: xor rbx, rdi
    rbx = t39;

    // 0x1815d72d0: xor rax, rbx
    rax = t40;

    // 0x1815d72e2: add rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1815d72ee: mov r11, qword ptr [rbp - 0x30]
    r11 = v2826;

    // 0x1815d7304: mov r14, rdx
    r14 = v3764;

    // 0x1815d730b: or rax, rcx
    rax = t41;

    // 0x1815d730e: setne al
    rax = t42;

    // 0x1815d7311: mov esi, r8d
    rsi = t43;

    // 0x1815d7314: shr esi, 0x1c
    rsi = t44;

    // 0x1815d7317: mov edi, r8d
    rdi = t45;

    // 0x1815d731a: shr edi, 0xe
    rdi = t46;

    // 0x1815d732a: setne cl
    rcx = t47;

    // 0x1815d732d: add edi, ecx
    rdi = t48;

    // 0x1815d7334: sub ebx, edi
    rbx = t49;

    // 0x1815d7336: neg edi
    rdi = t50;

    // 0x1815d733d: and edi, edx
    rdi = t51;

    // 0x1815d733f: and ebx, edx
    rbx = t52;

    // 0x1815d7343: setne r9b
    r9 = t53;

    // 0x1815d7347: sete r10b
    r10 = t54;

    // 0x1815d734b: and cl, r10b
    rcx = t55;

    // 0x1815d734e: or cl, r9b
    rcx = t56;

    // 0x1815d7351: add cl, sil
    rcx = t57;

    // 0x1815d7357: sbb cl, 0
    rcx = t58;

    // 0x1815d735a: neg cl
    rcx = t59;

    // 0x1815d735c: and cl, 8
    rcx = t60;

    // 0x1815d735f: shr cl, 3
    rcx = t61;

    // 0x1815d7362: mov esi, r8d
    rsi = t62;

    // 0x1815d7365: shr esi, 0x1f
    rsi = t63;

    // 0x1815d7368: mov ebx, esi
    rbx = t63;

    // 0x1815d736a: and bl, cl
    rbx = t64;

    // 0x1815d736c: xor bl, cl
    rbx = t65;

    // 0x1815d736e: not bl
    rbx = t66;

    // 0x1815d7370: and bl, al
    rbx = t67;

    // 0x1815d7372: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x1815d737a: xor cl, bl
    rcx = t68;

    // 0x1815d737c: and cl, sil
    rcx = t69;

    // 0x1815d737f: xor cl, bl
    rcx = t70;

    // 0x1815d7388: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1815d7393: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1815d739f: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1815d73bd: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1815d73cc: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1815d73db: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1815d7408: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1815d7444: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3145;

    // 0x1815d745f: movzx ecx, cl
    rcx = t71;

    // 0x1815d7466: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3500;

    // 0x1815d746a: imul rdx, rcx
    rdx = t72;

    // 0x1815d746e: add rdx, r14
    rdx = t73;

    // 0x1815d7490: setne bl
    rbx = t74;

    // 0x1815d7496: mov edi, ebx
    rdi = t75;

    // 0x1815d7498: adc dil, 0
    rdi = t76;

    // 0x1815d74a2: lea r8d, [rdi + 3]
    r8 = t77;

    // 0x1815d74a6: mov ecx, r8d
    rcx = t77;

    // 0x1815d74a9: sub cl, dl
    rcx = t78;

    // 0x1815d74ab: add cl, 5
    rcx = t79;

    // 0x1815d74ae: mov r9d, ecx
    r9 = t80;

    // 0x1815d74b1: shl cl, 3
    rcx = t81;

    // 0x1815d74b4: or cl, sil
    rcx = t82;

    // 0x1815d74b7: and r9b, 7
    r9 = t83;

    // 0x1815d74bf: setb sil
    rsi = t84;

    // 0x1815d74c6: sete dil
    rdi = t85;

    // 0x1815d74ca: and dil, bl
    rdi = t85;

    // 0x1815d74cd: or dil, sil
    rdi = t86;

    // 0x1815d74d3: seta bl
    rbx = t87;

    // 0x1815d74e0: or sil, bl
    rsi = t88;

    // 0x1815d74e3: sub dil, sil
    rdi = t89;

    // 0x1815d74e6: shl dil, 6
    rdi = t90;

    // 0x1815d74ea: and cl, 0x3f
    rcx = t91;

    // 0x1815d74ed: or cl, dil
    rcx = t92;

    // 0x1815d751c: mov r8, rcx
    r8 = v4532;

    // 0x1815d7676: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4281;

    // 0x1815d7682: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4485;

    // 0x1815d768c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4532;

    // 0x1815d7703: mov rax, qword ptr [rbp - 0x88]
    rax = v4916;

    // 0x1815d7749: mov r11, qword ptr [rbp - 0x68]
    r11 = v4896;

    // 0x1815d7798: mov rsi, r11
    rsi = v5345;

    // 0x1815d77bc: mov rsi, qword ptr [rbp - 8]
    rsi = v4512;

    // 0x1815d77ee: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2807;

    // 0x1815d78d9: mov rdx, qword ptr [rbp - 8]
    rdx = v4512;

    // 0x1815d7a40: mov r8, qword ptr [rbp - 0x70]
    r8 = v3397;

    // 0x1815d7a44: mov edx, r8d
    rdx = t93;

    // 0x1815d7a47: and edx, edi
    rdx = t94;

    // 0x1815d7a49: mov rax, qword ptr [rbp - 0xb8]
    rax = v2877;

    // 0x1815d7a50: lea esi, [rax + r8]
    rsi = t95;

    // 0x1815d7a54: and esi, edi
    rsi = t96;

    // 0x1815d7a5c: mov rcx, rax
    rcx = v6587;

    // 0x1815d7a5f: mov r9, rax
    r9 = v6587;

    // 0x1815d7a66: mov edi, r8d
    rdi = t97;

    // 0x1815d7a69: mov r10, r8
    r10 = v6574;

    // 0x1815d7a6c: shr edi, 0x18
    rdi = t98;

    // 0x1815d7a78: lea r8d, [rcx + rdi]
    r8 = t98;

    // 0x1815d7a7c: mov edx, r8d
    rdx = t98;

    // 0x1815d7a7f: shl r8, 0x18
    r8 = t99;

    // 0x1815d7a83: or r8, rsi
    r8 = t100;

    // 0x1815d7a86: and edx, r11d
    rdx = t101;

    // 0x1815d7a89: mov rsi, r9
    rsi = v6604;

    // 0x1815d7a94: seta bl
    rbx = t102;

    // 0x1815d7a97: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x1815d7ac2: or edx, ebx
    rdx = t103;

    // 0x1815d7ac4: add edx, esi
    rdx = t103;

    // 0x1815d7ac6: shl rdx, 0x30
    rdx = t104;

    // 0x1815d7ad4: and r8, rax
    r8 = t105;

    // 0x1815d7ade: sub r8, rax
    r8 = t106;

    // 0x1815d7ae1: add r8, rdx
    r8 = t107;

    // 0x1815d7ae4: mov eax, r10d
    rax = t108;

    // 0x1815d7ae7: or al, 3
    rax = t109;

    // 0x1815d7ae9: lea ecx, [r10 + 3]
    rcx = t110;

    // 0x1815d7aed: mov ebx, ecx
    rbx = t110;

    // 0x1815d7aef: sub cl, al
    rcx = t111;

    // 0x1815d7af1: imul r8, qword ptr [rbp - 0x50]
    r8 = t112;

    // 0x1815d7af6: add r8, qword ptr [rbp - 0x20]
    r8 = t113;

    // 0x1815d7aff: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4211;

    // 0x1815d7b0b: mov eax, r10d
    rax = t114;

    // 0x1815d7b0e: and al, 7
    rax = t115;

    // 0x1815d7b10: and bl, 7
    rbx = t116;

    // 0x1815d7b13: mov esi, ecx
    rsi = t117;

    // 0x1815d7b15: and sil, 7
    rsi = t118;

    // 0x1815d7b19: shl cl, 3
    rcx = t119;

    // 0x1815d7b1e: seta al
    rax = t120;

    // 0x1815d7b24: sbb al, 0
    rax = t121;

    // 0x1815d7b26: shl al, 6
    rax = t122;

    // 0x1815d7b29: and cl, 0x38
    rcx = t123;

    // 0x1815d7b2c: or cl, al
    rcx = t124;

    // 0x1815d7b2e: mov r13, qword ptr [rbp - 0x10]
    r13 = v4266;

    // 0x1815d7b3b: shr r14d, cl
    r14 = t125;

    // 0x1815d7b3e: mov eax, r14d
    rax = t125;

    // 0x1815d7b41: mov rsi, rdi
    rsi = v6870;

    // 0x1815d7b44: and al, sil
    rax = t126;

    // 0x1815d7b47: add al, al
    rax = t126;

    // 0x1815d7b51: lea ebx, [r14 + rdi]
    rbx = t125;

    // 0x1815d7b55: mov r11d, ebx
    r11 = t125;

    // 0x1815d7b58: sub bl, cl
    rbx = t127;

    // 0x1815d7b5a: and r11b, 7
    r11 = t128;

    // 0x1815d7b65: mov esi, r14d
    rsi = t125;

    // 0x1815d7b68: shr esi, 3
    rsi = t129;

    // 0x1815d7b6b: lea eax, [rsi + r9]
    rax = t129;

    // 0x1815d7b73: mov ecx, r14d
    rcx = t125;

    // 0x1815d7b78: mov r12, rdi
    r12 = v6870;

    // 0x1815d7b83: seta r10b
    r10 = t130;

    // 0x1815d7b87: and bl, 7
    rbx = t131;

    // 0x1815d7b90: add al, r10b
    rax = t132;

    // 0x1815d7b93: mov r11d, eax
    r11 = t133;

    // 0x1815d7b96: sub al, dil
    rax = t132;

    // 0x1815d7b99: sub al, dl
    rax = t132;

    // 0x1815d7b9b: mov r15d, eax
    r15 = t134;

    // 0x1815d7b9e: shl al, 3
    rax = t135;

    // 0x1815d7ba1: or al, bl
    rax = t136;

    // 0x1815d7ba3: and r11b, 7
    r11 = t137;

    // 0x1815d7ba7: and r15b, 7
    r15 = t138;

    // 0x1815d7bb1: shr r14b, 6
    r14 = t139;

    // 0x1815d7bbb: seta r9b
    r9 = t140;

    // 0x1815d7bbf: add sil, r10b
    rsi = t141;

    // 0x1815d7bc6: sete sil
    rsi = t142;

    // 0x1815d7bca: and sil, r10b
    rsi = t143;

    // 0x1815d7bcd: or sil, r9b
    rsi = t144;

    // 0x1815d7bee: add r14b, bl
    r14 = t139;

    // 0x1815d7bf1: add r14b, sil
    r14 = t145;

    // 0x1815d7bf4: sub r14b, dil
    r14 = t145;

    // 0x1815d7bf7: shl r14b, 6
    r14 = t146;

    // 0x1815d7bfb: and al, 0x3f
    rax = t147;

    // 0x1815d7bfd: or al, r14b
    rax = t148;

    // 0x1815d7c12: mov eax, dword ptr [r13 + r14]
    rax = t149;

    // 0x1815d7c1b: mov rdx, qword ptr [rbp - 8]
    rdx = v4512;

    // 0x1815d7c22: lea esi, [rax + rdi]
    rsi = t149;

    // 0x1815d7c25: mov ebx, esi
    rbx = t149;

    // 0x1815d7c27: sub esi, ecx
    rsi = t149;

    // 0x1815d7c2e: and ebx, ecx
    rbx = t150;

    // 0x1815d7c30: and esi, ecx
    rsi = t151;

    // 0x1815d7c38: mov ecx, eax
    rcx = t149;

    // 0x1815d7c3a: shr ecx, 0xe
    rcx = t152;

    // 0x1815d7c42: seta dl
    rdx = t153;

    // 0x1815d7c45: add ecx, edx
    rcx = t154;

    // 0x1815d7c47: mov edi, ecx
    rdi = t154;

    // 0x1815d7c49: and edi, r15d
    rdi = t155;

    // 0x1815d7c4f: sbb cx, 0
    rcx = t156;

    // 0x1815d7c53: mov ebx, ecx
    rbx = t157;

    // 0x1815d7c55: shl ecx, 0xe
    rcx = t158;

    // 0x1815d7c58: or ecx, esi
    rcx = t159;

    // 0x1815d7c5a: and ebx, r15d
    rbx = t160;

    // 0x1815d7c5d: shr eax, 0x1c
    rax = t161;

    // 0x1815d7c62: sete sil
    rsi = t162;

    // 0x1815d7c66: and dl, sil
    rdx = t163;

    // 0x1815d7c69: add dl, al
    rdx = t164;

    // 0x1815d7c6e: sbb dl, 0
    rdx = t165;

    // 0x1815d7c71: movzx edx, dl
    rdx = t166;

    // 0x1815d7c74: shl edx, 0x1c
    rdx = t167;

    // 0x1815d7c7c: and ecx, eax
    rcx = t168;

    // 0x1815d7c7e: or ecx, edx
    rcx = t169;

    // 0x1815d7c8f: mov r10, qword ptr [rbp - 0x58]
    r10 = v2807;

    // 0x1815d7c96: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3376;

    // 0x1815d7cba: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x1815d7ccb: mov rsi, rdi
    rsi = v7617;

    // 0x1815d7cce: mov r13, rdi
    r13 = v7617;

    // 0x1815d7ce5: mov r11, qword ptr [rbp - 0x50]
    r11 = v4239;

    // 0x1815d7ce9: imul rcx, r11
    rcx = t170;

    // 0x1815d7ced: add rdi, rcx
    rdi = t171;

    // 0x1815d7cf0: mov r9, qword ptr [rbp - 0x30]
    r9 = v2826;

    // 0x1815d7cfb: add rdx, rdi
    rdx = v7678;

    // 0x1815d7d0b: mov r12, qword ptr [rbp - 0x20]
    r12 = v3764;

    // 0x1815d7d0f: add rcx, r12
    rcx = t172;

    // 0x1815d7d16: mov rdi, rdx
    rdi = v7696;

    // 0x1815d7d76: mov rcx, rbx
    rcx = v7584;

    // 0x1815d7d89: imul rcx, r11
    rcx = t173;

    // 0x1815d7d8d: add rcx, r12
    rcx = t174;

    // 0x1815d7da5: mov rax, rcx
    rax = v7909;

    // 0x1815d7db6: mov r9, r8
    r9 = v7905;

    // 0x1815d7dc0: mov rsi, r9
    rsi = v7940;

    // 0x1815d7dd0: mov rbx, r13
    rbx = v7627;

    // 0x1815d7dd6: mov rdi, r9
    rdi = v7940;

    // 0x1815d7e00: mov rbx, r8
    rbx = v7905;

    // 0x1815d7e0a: mov rsi, rbx
    rsi = v8024;

    // 0x1815d7e17: mov rdx, rbx
    rdx = v8024;

    // 0x1815d7e37: mov r14, r8
    r14 = v7905;

    // 0x1815d7e41: mov rsi, r14
    rsi = v8090;

    // 0x1815d7e57: mov rdi, r14
    rdi = v8090;

    // 0x1815d7e77: mov r14, r8
    r14 = v7905;

    // 0x1815d7e81: mov rsi, r14
    rsi = v8161;

    // 0x1815d7e9a: mov rdi, r14
    rdi = v8161;

    // 0x1815d7ea6: xor rdi, r14
    rdi = v8161;

    // 0x1815d7ec4: mov rdx, r8
    rdx = v7905;

    // 0x1815d7ecb: mov rbx, r8
    rbx = v7905;

    // 0x1815d7ef9: mov rax, qword ptr [rbp - 0xd8]
    rax = v6705;

    // 0x1815d7f94: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7909;

    // 0x1815d7fb1: mov r11, qword ptr [rbp - 0x20]
    r11 = v7987;

    // 0x1815d7fb5: imul rax, r11
    rax = v8650;

    // 0x1815d7fbc: mov rax, qword ptr [rbp - 0x28]
    rax = v2843;

    // 0x1815d7fd0: imul rsi, qword ptr [rbp - 0x50]
    rsi = t175;

    // 0x1815d7fd5: add r15, rsi
    r15 = t176;

    // 0x1815d7fef: mov rdi, r9
    rdi = v8702;

    // 0x1815d7ff9: mov rsi, rdi
    rsi = v8715;

    // 0x1815d8005: mov rdx, rdi
    rdx = v8715;

    // 0x1815d801b: mov rbx, r9
    rbx = v8702;

    // 0x1815d8025: mov rsi, rbx
    rsi = v8761;

    // 0x1815d8031: mov rdi, rbx
    rdi = v8761;

    // 0x1815d8041: xor rdi, rbx
    rdi = v8761;

    // 0x1815d8052: mov r15, r9
    r15 = v8702;

    // 0x1815d805c: mov rsi, r15
    rsi = v8827;

    // 0x1815d8068: mov rax, r15
    rax = v8827;

    // 0x1815d8092: mov r8, r9
    r8 = v8702;

    // 0x1815d809c: mov rsi, r8
    rsi = v8898;

    // 0x1815d80a8: mov r15, r8
    r15 = v8898;

    // 0x1815d80c4: xor r15, r8
    r15 = v8898;

    // 0x1815d80e1: mov rdx, r9
    rdx = v8702;

    // 0x1815d80e8: mov rdi, r9
    rdi = v8702;

    // 0x1815d81b0: imul r11, rax
    r11 = v8650;

    // 0x1815d81be: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x1815d81c5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7909;

    // 0x1815d81dc: mov rax, rsi
    rax = v9385;

    // 0x1815d81f3: mov r11, qword ptr [rbp - 0x50]
    r11 = v4239;

    // 0x1815d81f7: imul rcx, r11
    rcx = t177;

    // 0x1815d81fb: add rbx, rcx
    rbx = t178;

    // 0x1815d8210: mov rdi, r12
    rdi = v9455;

    // 0x1815d8213: xor rdi, rax
    rdi = v9457;

    // 0x1815d821a: mov rsi, rdi
    rsi = v9468;

    // 0x1815d8234: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7617;

    // 0x1815d823b: mov r14, rdi
    r14 = v9468;

    // 0x1815d8265: mov r8, r12
    r8 = v9455;

    // 0x1815d8268: xor r8, rdi
    r8 = v9559;

    // 0x1815d826f: mov rsi, r8
    rsi = v9570;

    // 0x1815d827c: mov rax, r8
    rax = v9570;

    // 0x1815d82ba: mov r8, r12
    r8 = v9455;

    // 0x1815d82bd: xor r8, rax
    r8 = v9658;

    // 0x1815d82c4: mov rdi, r8
    rdi = v9669;

    // 0x1815d82cd: mov r10, r8
    r10 = v9669;

    // 0x1815d8302: mov r10, r12
    r10 = v9455;

    // 0x1815d8305: xor r10, r8
    r10 = v9745;

    // 0x1815d830c: mov rdi, r10
    rdi = v9756;

    // 0x1815d8315: mov r15, r10
    r15 = v9756;

    // 0x1815d8324: xor r15, r10
    r15 = v9756;

    // 0x1815d835d: mov r8, rax
    r8 = v9848;

    // 0x1815d8360: mov rdx, rax
    rdx = v9848;

    // 0x1815d836a: mov rdi, r8
    rdi = v9865;

    // 0x1815d8373: mov rax, r8
    rax = v9865;

    // 0x1815d838c: mov r15, rdx
    r15 = v9856;

    // 0x1815d838f: mov rbx, rdx
    rbx = v9856;

    // 0x1815d8399: mov rdi, r15
    rdi = v9918;

    // 0x1815d83a6: mov rdx, r15
    rdx = v9918;

    // 0x1815d83b9: or r10b, r11b
    r10 = t179;

    // 0x1815d83e5: mov rsi, rbx
    rsi = v9909;

    // 0x1815d83e8: mov rax, rbx
    rax = v9909;

    // 0x1815d83f9: mov rdi, rsi
    rdi = v10032;

    // 0x1815d8402: mov r8, rsi
    r8 = v10032;

    // 0x1815d8418: mov rbx, rdx
    rbx = v9962;

    // 0x1815d844a: mov rdi, rax
    rdi = v10133;

    // 0x1815d8453: mov r8, rax
    r8 = v10133;

    // 0x1815d845f: xor r8, rax
    r8 = v10133;

    // 0x1815d8495: mov r15, qword ptr [rbp - 8]
    r15 = v8637;

    // 0x1815d849c: movzx eax, r10b
    rax = t180;

    // 0x1815d84a0: or r15, rax
    r15 = v10252;

    // 0x1815d84a3: imul r15, qword ptr [rbp - 0x10]
    r15 = t181;

    // 0x1815d84a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9485;

    // 0x1815d84ba: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2877;

    // 0x1815d84c1: xor r13, rsi
    r13 = v10275;

    // 0x1815d84c8: mov rdi, r13
    rdi = v10286;

    // 0x1815d84e1: mov r10, rax
    r10 = v10303;

    // 0x1815d84e4: mov r8, r13
    r8 = v10286;

    // 0x1815d84fa: xor r12, rax
    r12 = v10331;

    // 0x1815d8501: mov rdx, r12
    rdx = v10340;

    // 0x1815d850f: add r10, r15
    r10 = t182;

    // 0x1815d851c: mov rdi, r12
    rdi = v10340;

    // 0x1815d8537: xor rdi, r12
    rdi = v10340;

    // 0x1815d8541: mov rdx, rdi
    rdx = v10434;

    // 0x1815d855d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2826;

    // 0x1815d8570: mov rdi, r15
    rdi = v10479;

    // 0x1815d8573: sub rdi, rax
    rdi = v10481;

    // 0x1815d8581: add rdi, rax
    rdi = v10464;

    // 0x1815d8584: mov rax, rdx
    rax = v10441;

    // 0x1815d8587: sub rax, rdi
    rax = v10516;

    // 0x1815d8597: mov rax, qword ptr [rbp - 0xd0]
    rax = v9645;

    // 0x1815d85a4: mov r10, rsi
    r10 = v10468;

    // 0x1815d85ad: mov rcx, r9
    rcx = v10528;

    // 0x1815d85b4: mov rdx, rax
    rdx = v10556;

    // 0x1815d85c6: mov r8, rcx
    r8 = v10565;

    // 0x1815d85cd: mov rax, rsi
    rax = v10582;

    // 0x1815d85d3: sub r15, rsi
    r15 = v10479;

    // 0x1815d85d6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9357;

    // 0x1815d85f8: sub r9, r8
    r9 = v10528;

    // 0x1815d85fb: sub r9, r15
    r9 = v10674;

    // 0x1815d860d: sub rax, rcx
    rax = v10610;

    // 0x1815d861a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9909;

    // 0x1815d8621: mov r12, rsi
    r12 = v10717;

    // 0x1815d862b: mov rdx, r12
    rdx = v10728;

    // 0x1815d863d: add r13, rax
    r13 = v10743;

    // 0x1815d8640: mov rax, r12
    rax = v10728;

    // 0x1815d8656: mov rdx, rsi
    rdx = v10717;

    // 0x1815d8659: mov r14, rsi
    r14 = v10717;

    // 0x1815d8663: mov rsi, rdx
    rsi = v10784;

    // 0x1815d8672: mov r12, rdx
    r12 = v10784;

    // 0x1815d8692: mov r10, r14
    r10 = v10775;

    // 0x1815d8695: mov r8, r14
    r8 = v10775;

    // 0x1815d869f: mov rdx, r10
    rdx = v10859;

    // 0x1815d86b7: mov rax, r10
    rax = v10859;

    // 0x1815d86c3: xor rax, r10
    rax = v10859;

    // 0x1815d86d7: mov r10, r8
    r10 = v10850;

    // 0x1815d86da: mov rbx, r8
    rbx = v10850;

    // 0x1815d86e4: mov rdx, r10
    rdx = v10934;

    // 0x1815d86fa: mov rax, r10
    rax = v10934;

    // 0x1815d8720: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2826;

    // 0x1815d8724: mov rax, qword ptr [rbp - 0x98]
    rax = v10357;

    // 0x1815d8736: mov rax, qword ptr [rbp - 0x50]
    rax = v4239;

    // 0x1815d873a: and al, dl
    rax = t183;

    // 0x1815d873f: mov r12, r13
    r12 = v10745;

    // 0x1815d8746: mov r10, rax
    r10 = v11038;

    // 0x1815d8764: mov rsi, rbx
    rsi = v10925;

    // 0x1815d876e: mov rdx, rsi
    rdx = v11084;

    // 0x1815d8777: mov r8, rsi
    r8 = v11084;

    // 0x1815d8795: mov rax, r8
    rax = v11128;

    // 0x1815d8798: sub rax, qword ptr [rbp - 0x148]
    rax = v11146;

    // 0x1815d879f: sub rax, r15
    rax = v11148;

    // 0x1815d87a2: sub rax, r9
    rax = v11156;

    // 0x1815d87a5: sub rax, r12
    rax = v11164;

    // 0x1815d87cc: mov rsi, rdx
    rsi = v11208;

    // 0x1815d87cf: add rdi, qword ptr [rbp - 0x140]
    rdi = v4040;

    // 0x1815d87d6: add rdi, qword ptr [rbp - 0x60]
    rdi = v11217;

    // 0x1815d87da: add rdi, qword ptr [rbp - 0x150]
    rdi = v11225;

    // 0x1815d87e1: sub r13, r12
    r13 = v10745;

    // 0x1815d87e4: add rdi, r12
    rdi = v11233;

    // 0x1815d87e7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10223;

    // 0x1815d87f1: mov rax, rcx
    rax = v11182;

    // 0x1815d87f8: mov r9, rdx
    r9 = v11266;

    // 0x1815d87fb: sub r13, rax
    r13 = v11241;

    // 0x1815d87fe: sub rcx, rax
    rcx = v11182;

    // 0x1815d8801: add rdi, rax
    rdi = v11249;

    // 0x1815d8804: mov rax, qword ptr [rbp - 8]
    rax = v8637;

    // 0x1815d8815: sub rcx, r13
    rcx = v11289;

    // 0x1815d8818: add rdi, r13
    rdi = v11297;

    // 0x1815d882c: mov r13, rsi
    r13 = v11307;

    // 0x1815d882f: add rax, rcx
    rax = v11354;

    // 0x1815d8836: mov rax, qword ptr [rbp - 0x78]
    rax = v3307;

    // 0x1815d883a: mov r8, qword ptr [rbp - 0x70]
    r8 = v3397;

    // 0x1815d885e: add rcx, r8
    rcx = v11389;

    // 0x1815d886b: imul rdi, r8
    rdi = t184;

    // 0x1815d886f: add rdi, rdx
    rdi = v11417;

    // 0x1815d8872: mov rax, rdi
    rax = v11421;

    // 0x1815d8875: mov r12, qword ptr [rbp - 0x20]
    r12 = v10491;

    // 0x1815d887d: add rcx, rax
    rcx = v11407;

    // 0x1815d888a: imul r11, r8
    r11 = t185;

    // 0x1815d888e: sub rdx, rax
    rdx = v11403;

    // 0x1815d8891: add r11, rdx
    r11 = v11447;

    // 0x1815d8894: mov rsi, r11
    rsi = v11459;

    // 0x1815d8897: mov r14, qword ptr [rbp - 0x38]
    r14 = v10556;

    // 0x1815d889f: add rax, rsi
    rax = v11471;

    // 0x1815d88a2: sub rdi, rax
    rdi = v11421;

    // 0x1815d88a5: mov r15, qword ptr [rbp - 0x88]
    r15 = v10637;

    // 0x1815d88b4: add rcx, rax
    rcx = v11437;

    // 0x1815d88b7: sub r11, rax
    r11 = v11459;

    // 0x1815d88ba: sub rdx, r8
    rdx = t186;

    // 0x1815d88bd: sub rdx, rsi
    rdx = v11515;

    // 0x1815d88ca: mov rax, qword ptr [rbp - 0xe8]
    rax = v7835;

    // 0x1815d88d1: imul rbx, rax
    rbx = v11531;

    // 0x1815d88df: imul rsi, rax
    rsi = v11539;

    // 0x1815d88e3: add rbx, rdx
    rbx = t187;

    // 0x1815d88e6: add rsi, rdx
    rsi = t188;

    // 0x1815d88e9: sub rbx, rdi
    rbx = v11545;

    // 0x1815d88ec: sub rsi, rdi
    rsi = v11553;

    // 0x1815d88f4: add rcx, r11
    rcx = v11499;

    // 0x1815d88f7: sub rbx, r11
    rbx = v11561;

    // 0x1815d88fa: sub rsi, r11
    rsi = v11569;

    // 0x1815d88fd: mov rax, rbx
    rax = v11589;

    // 0x1815d8908: add rcx, rax
    rcx = v11581;

    // 0x1815d890b: sub rsi, rax
    rsi = v11597;

    // 0x1815d890e: sub rbx, rax
    rbx = v11589;

    // 0x1815d8911: mov rax, rsi
    rax = v11630;

    // 0x1815d891c: add rcx, rax
    rcx = v11622;

    // 0x1815d891f: sub rbx, rax
    rbx = v11638;

    // 0x1815d8922: sub rsi, rax
    rsi = v11630;

    // 0x1815d892a: add rcx, rbx
    rcx = v11663;

    // 0x1815d892d: sub rsi, rbx
    rsi = v11679;

    // 0x1815d8934: add rsi, rcx
    rsi = v11691;

    // 0x1815d893e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3249;

    // 0x1815d894c: mov rax, qword ptr [rbp - 0x190]
    rax = v3278;

    // 0x1815d8956: or r9, r10
    r9 = v11046;

    // 0x1815d895d: mov rsi, r9
    rsi = v11748;

    // 0x1815d8960: or rsi, r12
    rsi = v11431;

    // 0x1815d896a: mov r11, r12
    r11 = v11431;

    // 0x1815d896d: or rax, r14
    rax = v11741;

    // 0x1815d8970: or rax, r13
    rax = v11788;

    // 0x1815d8973: or rax, r15
    rax = v11795;

    // 0x1815d8976: or rax, rsi
    rax = v11802;

    // 0x1815d8979: mov rcx, rax
    rcx = v11809;

    // 0x1815d8986: imul rax, rcx
    rax = v11818;

    // 0x1815d8997: imul rcx, qword ptr [rbp - 0x180]
    rcx = v4053;

    // 0x1815d89a6: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4211;

    // 0x1815d89f3: or rcx, rsi
    rcx = v11969;

    // 0x1815d89f9: mov rsi, r9
    rsi = v11849;

    // 0x1815d8a3b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11014;

    // 0x1815d8a59: or rcx, rsi
    rcx = v12128;

    // 0x1815d8a6a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4066;

    // 0x1815d8a71: sub rdx, rsi
    rdx = t189;

    // 0x1815d8a74: mov rcx, rdx
    rcx = v12159;

    // 0x1815d8a77: mov rdi, r11
    rdi = v11786;

    // 0x1815d8a7e: add rsi, rcx
    rsi = v12157;

    // 0x1815d8a81: mov rax, r12
    rax = v12118;

    // 0x1815d8a84: sub rax, rsi
    rax = t190;

    // 0x1815d8a87: mov r8, rsi
    r8 = v12175;

    // 0x1815d8a8a: mov rsi, rax
    rsi = v12185;

    // 0x1815d8a8d: mov r11, r14
    r11 = v11469;

    // 0x1815d8a94: add rcx, rsi
    rcx = v12199;

    // 0x1815d8a97: sub rdx, rcx
    rdx = v12159;

    // 0x1815d8a9e: sub r9, r8
    r9 = t191;

    // 0x1815d8aa1: sub r9, rsi
    r9 = v12223;

    // 0x1815d8aa8: sub r9, rdx
    r9 = v12231;

    // 0x1815d8aab: sub rax, rcx
    rax = v12185;

    // 0x1815d8aae: add r8, rcx
    r8 = v12193;

    // 0x1815d8ab1: mov r10, qword ptr [rbp - 0x28]
    r10 = v10656;

    // 0x1815d8ab9: sub r9, rax
    r9 = v12241;

    // 0x1815d8abc: add r8, rax
    r8 = v12257;

    // 0x1815d8abf: mov r14, qword ptr [rbp - 0x70]
    r14 = v11748;

    // 0x1815d8ac7: or r14, r13
    r14 = v11366;

    // 0x1815d8ad2: add r8, r9
    r8 = v12279;

    // 0x1815d8adc: mov rcx, rdi
    rcx = v12169;

    // 0x1815d8adf: mov r9, rdi
    r9 = v12169;

    // 0x1815d8ae2: mov r8, qword ptr [rbp - 0x188]
    r8 = v4079;

    // 0x1815d8b09: add rcx, r8
    rcx = v12345;

    // 0x1815d8b1a: add rax, rdx
    rax = v12353;

    // 0x1815d8b1d: mov rdi, r11
    rdi = v12197;

    // 0x1815d8b28: sub rdx, rdi
    rdx = v12353;

    // 0x1815d8b2b: add rsi, rdx
    rsi = v12395;

    // 0x1815d8b32: mov r14, r15
    r14 = v11491;

    // 0x1815d8b35: add rdi, rsi
    rdi = v12411;

    // 0x1815d8b38: add rcx, rdi
    rcx = v12417;

    // 0x1815d8b3b: sub rax, rdi
    rax = v12377;

    // 0x1815d8b3e: sub rdx, rsi
    rdx = v12395;

    // 0x1815d8b45: add rcx, rax
    rcx = v12449;

    // 0x1815d8b48: sub rdx, rax
    rdx = v12441;

    // 0x1815d8b59: mov rax, rdx
    rax = v12461;

    // 0x1815d8b61: add rcx, rax
    rcx = v12477;

    // 0x1815d8b64: add rsi, rdx
    rsi = v12461;

    // 0x1815d8b67: sub rsi, rax
    rsi = v12489;

    // 0x1815d8b6a: sub rdx, rax
    rdx = v12461;

    // 0x1815d8b6d: mov rax, rsi
    rax = v12497;

    // 0x1815d8b75: add rcx, rax
    rcx = v12515;

    // 0x1815d8b78: sub rdx, rax
    rdx = v12505;

    // 0x1815d8b7b: sub rsi, rax
    rsi = v12497;

    // 0x1815d8b83: add rcx, rdx
    rcx = v12543;

    // 0x1815d8b86: sub rsi, rdx
    rsi = v12535;

    // 0x1815d8b8d: add rsi, rcx
    rsi = v12547;

    // 0x1815d8b9e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9909;

    // 0x1815d8ba5: mov rsi, rdx
    rsi = v12588;

    // 0x1815d8ba8: imul rsi, rax
    rsi = v12586;

    // 0x1815d8bac: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4092;

    // 0x1815d8bb3: sub rsi, rcx
    rsi = t192;

    // 0x1815d8bba: add rsi, rcx
    rsi = v12596;

    // 0x1815d8bbd: sub r12, rsi
    r12 = t193;

    // 0x1815d8bc0: mov rbx, r11
    rbx = v12197;

    // 0x1815d8bc7: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2792;

    // 0x1815d8bd2: lea r8, [rsi + rbx]
    r8 = v12610;

    // 0x1815d8bd6: sub rax, r8
    rax = t194;

    // 0x1815d8be3: add r11, rax
    r11 = t195;

    // 0x1815d8bf4: mov rax, rdx
    rax = v12588;

    // 0x1815d8bf7: mov r13, rdx
    r13 = v12588;

    // 0x1815d8c01: mov rdx, r13
    rdx = v12675;

    // 0x1815d8c11: add rbx, r11
    rbx = v12658;

    // 0x1815d8c14: mov rdi, r13
    rdi = v12675;

    // 0x1815d8c2a: mov rdx, rax
    rdx = v12664;

    // 0x1815d8c34: mov rax, rdx
    rax = v12729;

    // 0x1815d8c3d: add rsi, rbx
    rsi = v12610;

    // 0x1815d8c40: sub r12, rbx
    r12 = v12618;

    // 0x1815d8c43: mov rbx, rdx
    rbx = v12729;

    // 0x1815d8c56: xor rbx, rdx
    rbx = v12729;

    // 0x1815d8c7b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10656;

    // 0x1815d8c8d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8702;

    // 0x1815d8c94: imul rdx, rax
    rdx = v12828;

    // 0x1815d8c98: sub rdx, r8
    rdx = t196;

    // 0x1815d8c9b: sub rdx, r11
    rdx = v12836;

    // 0x1815d8c9e: sub rdx, r12
    rdx = v12844;

    // 0x1815d8ca1: mov r13, qword ptr [rbp - 0x10]
    r13 = v11046;

    // 0x1815d8ca9: sub rcx, r8
    rcx = t197;

    // 0x1815d8cac: sub rcx, r11
    rcx = v12866;

    // 0x1815d8caf: sub rcx, r12
    rcx = v12874;

    // 0x1815d8cb2: sub rcx, rdx
    rcx = v12882;

    // 0x1815d8cbf: add rdi, rcx
    rdi = t198;

    // 0x1815d8cc6: sub r15, r8
    r15 = t199;

    // 0x1815d8cc9: sub r15, r11
    r15 = v12912;

    // 0x1815d8ccc: add rsi, r12
    rsi = v12744;

    // 0x1815d8ccf: sub r15, r12
    r15 = v12920;

    // 0x1815d8cd2: add rsi, rdx
    rsi = v12928;

    // 0x1815d8cd5: sub r15, rdx
    r15 = v12936;

    // 0x1815d8cd8: mov rax, rdi
    rax = v12900;

    // 0x1815d8cdb: mov r11, qword ptr [rbp - 0x18]
    r11 = v11279;

    // 0x1815d8ce3: sub r15, rax
    r15 = v12952;

    // 0x1815d8cf0: add rcx, r15
    rcx = t200;

    // 0x1815d8cf3: add rsi, rax
    rsi = v12944;

    // 0x1815d8cf6: sub rdi, rax
    rdi = v12900;

    // 0x1815d8cf9: mov r10, qword ptr [rbp - 8]
    r10 = v11314;

    // 0x1815d8d01: add rsi, rcx
    rsi = v12986;

    // 0x1815d8d04: sub rdi, rcx
    rdi = v12994;

    // 0x1815d8d07: mov r12, qword ptr [rbp - 0x60]
    r12 = v11366;

    // 0x1815d8d0f: add rdi, rsi
    rdi = v13008;

    // 0x1815d8d19: mov rax, qword ptr [rbp - 0x20]
    rax = v10491;

    // 0x1815d8d1d: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4105;

    // 0x1815d8d44: add rax, r8
    rax = v13051;

    // 0x1815d8d51: imul rdx, r8
    rdx = t201;

    // 0x1815d8d55: add rdx, rcx
    rdx = v13079;

    // 0x1815d8d58: mov r14, qword ptr [rbp - 0x38]
    r14 = v10556;

    // 0x1815d8d5c: mov rdi, r14
    rdi = v13091;

    // 0x1815d8d63: imul rsi, r8
    rsi = t202;

    // 0x1815d8d67: sub rcx, rdi
    rcx = v13059;

    // 0x1815d8d6a: add rsi, rcx
    rsi = v13099;

    // 0x1815d8d6d: mov r9, qword ptr [rbp - 0x88]
    r9 = v10637;

    // 0x1815d8d78: add rdi, rsi
    rdi = v13121;

    // 0x1815d8d7b: add rax, rdi
    rax = v13069;

    // 0x1815d8d7e: sub rdx, rdi
    rdx = v13083;

    // 0x1815d8d81: sub rcx, rsi
    rcx = v13103;

    // 0x1815d8d88: add rax, rdx
    rax = v13133;

    // 0x1815d8d8b: sub rcx, rdx
    rcx = v13149;

    // 0x1815d8d98: imul rbx, r8
    rbx = t203;

    // 0x1815d8d9c: mov rdx, rcx
    rdx = v13169;

    // 0x1815d8da3: mov rsi, r13
    rsi = v12860;

    // 0x1815d8da6: add rax, rdx
    rax = v13161;

    // 0x1815d8da9: add rbx, rcx
    rbx = v13179;

    // 0x1815d8dac: sub rbx, rdx
    rbx = v13199;

    // 0x1815d8daf: sub rcx, rdx
    rcx = v13169;

    // 0x1815d8db2: mov rdx, rbx
    rdx = v13207;

    // 0x1815d8db9: add rax, rdx
    rax = v13191;

    // 0x1815d8dbc: sub rcx, rdx
    rcx = v13215;

    // 0x1815d8dbf: sub rbx, rdx
    rbx = v13207;

    // 0x1815d8dc6: add rax, rcx
    rax = v13229;

    // 0x1815d8dc9: sub rbx, rcx
    rbx = v13245;

    // 0x1815d8dd0: add rbx, rax
    rbx = v13257;

    // 0x1815d8dd3: mov rdx, r14
    rdx = v13091;

    // 0x1815d8dd6: mov r13, r14
    r13 = v13091;

    // 0x1815d8dd9: or rdx, r12
    rdx = v13024;

    // 0x1815d8ddc: or rdx, r9
    rdx = v13119;

    // 0x1815d8ddf: or rdx, qword ptr [rbp - 0xf0]
    rdx = v11768;

    // 0x1815d8de6: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4118;

    // 0x1815d8ded: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4224;

    // 0x1815d8df4: sub rcx, rax
    rcx = t204;

    // 0x1815d8dfb: add rdx, rax
    rdx = v13310;

    // 0x1815d8e05: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9645;

    // 0x1815d8e13: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2826;

    // 0x1815d8e1c: mov r10, qword ptr [rbp - 0x58]
    r10 = v2807;

    // 0x1815d8e25: mov rdx, rcx
    rdx = v13356;

    // 0x1815d8e28: mov r8, qword ptr [rbp - 0x78]
    r8 = v3307;

    // 0x1815d8e52: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9357;

    // 0x1815d8e5d: mov r14, rsi
    r14 = v13189;

    // 0x1815d8e60: or r11, rsi
    r11 = v13189;

    // 0x1815d8e63: or r11, r12
    r11 = v13024;

    // 0x1815d8e66: or r11, rcx
    r11 = v13437;

    // 0x1815d8e69: or r11, rax
    r11 = v13444;

    // 0x1815d8e84: mov rax, r11
    rax = v13474;

    // 0x1815d8e8a: add rdx, rcx
    rdx = v13483;

    // 0x1815d8e97: add rax, rcx
    rax = v13504;

    // 0x1815d8ea4: adc rcx, rdx
    rcx = v13514;

    // 0x1815d8ea7: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4144;

    // 0x1815d8eb2: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4131;

    // 0x1815d8ec4: add rdx, rsi
    rdx = v13532;

    // 0x1815d8ec7: add rdx, rcx
    rdx = v13526;

    // 0x1815d8edc: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2877;

    // 0x1815d8ee7: mov r15, qword ptr [rbp - 0x20]
    r15 = v10491;

    // 0x1815d8eeb: mov rdi, r15
    rdi = v13589;

    // 0x1815d8eee: or rdi, r8
    rdi = v13385;

    // 0x1815d8ef1: mov r10, r13
    r10 = v13287;

    // 0x1815d8ef4: or rdi, r13
    rdi = v13287;

    // 0x1815d8ef7: or rdi, r9
    rdi = v13119;

    // 0x1815d8efa: mov r13, r9
    r13 = v13119;

    // 0x1815d8efd: mov r8, rdi
    r8 = v13609;

    // 0x1815d8f0e: mov rax, r8
    rax = v13620;

    // 0x1815d8f15: add rax, rdx
    rax = v13585;

    // 0x1815d8f24: add rdx, r8
    rdx = v13640;

    // 0x1815d8f27: add rdx, qword ptr [rbp - 0x90]
    rdx = v9909;

    // 0x1815d8f32: add rsi, r8
    rsi = v13640;

    // 0x1815d8f35: mov rcx, rdx
    rcx = v13658;

    // 0x1815d8f3c: add rax, rcx
    rax = v13680;

    // 0x1815d8f3f: sub rsi, rcx
    rsi = v13670;

    // 0x1815d8f42: sub rdx, rcx
    rdx = v13658;

    // 0x1815d8f45: mov rcx, rsi
    rcx = v13692;

    // 0x1815d8f4d: add rax, rcx
    rax = v13710;

    // 0x1815d8f50: sub rdx, rcx
    rdx = v13700;

    // 0x1815d8f53: sub rsi, rcx
    rsi = v13692;

    // 0x1815d8f5b: add rax, rdx
    rax = v13738;

    // 0x1815d8f5e: mov rcx, rsi
    rcx = v13730;

    // 0x1815d8f61: sub rcx, rdx
    rcx = v13750;

    // 0x1815d8f68: add rcx, rax
    rcx = v13742;

    // 0x1815d8f7c: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7712;

    // 0x1815d8f95: add rcx, qword ptr [rbp - 0x1c8]
    rcx = v4157;

    // 0x1815d8f9c: or rdi, qword ptr [rbp - 0x70]
    rdi = v12300;

    // 0x1815d8fa4: add rdi, rax
    rdi = v13787;

    // 0x1815d8fbf: mov rax, r11
    rax = v13474;

    // 0x1815d8fc5: add rdx, rcx
    rdx = v13826;

    // 0x1815d8fd2: add rax, rcx
    rax = v13847;

    // 0x1815d8fdf: adc rcx, rdx
    rcx = v13857;

    // 0x1815d8fe2: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v4183;

    // 0x1815d8fed: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v4170;

    // 0x1815d9002: mov r12, rdx
    r12 = v13880;

    // 0x1815d9005: add r12, r9
    r12 = v13875;

    // 0x1815d9008: add r12, rcx
    r12 = v13869;

    // 0x1815d9019: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v4196;

    // 0x1815d9020: sub rcx, r9
    rcx = v13915;

    // 0x1815d9030: mov rdx, r15
    rdx = v13589;

    // 0x1815d9045: add r9, rdx
    r9 = v13944;

    // 0x1815d9048: sub rcx, rdx
    rcx = v13950;

    // 0x1815d904b: sub rax, rdx
    rax = v13934;

    // 0x1815d904e: mov r14, r10
    r14 = v13600;

    // 0x1815d9055: sub rax, r14
    rax = v13970;

    // 0x1815d9060: sub rcx, r11
    rcx = v13962;

    // 0x1815d9063: add r11, r9
    r11 = v13954;

    // 0x1815d9066: add r14, r9
    r14 = v13954;

    // 0x1815d9069: add r14, rax
    r14 = v13992;

    // 0x1815d9071: add r11, rcx
    r11 = v14030;

    // 0x1815d9074: add r14, rcx
    r14 = v14030;

    // 0x1815d9077: mov r13, qword ptr [rbp - 0x130]
    r13 = v4281;

    // 0x1815d9090: mov r10, qword ptr [rbp - 0x110]
    r10 = v4576;

    // 0x1815d909e: mov rax, qword ptr [rbp - 0x138]
    rax = v4485;

    // 0x1815d90a8: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4532;

    // 0x1815d90da: mov r9, rcx
    r9 = v14171;

    // 0x1815d90e1: or r10, r9
    r10 = v14181;

    // 0x1815d90f5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6705;

    // 0x1815d9124: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x1815d912b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11368;

    // 0x1815d9132: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11711;

    // 0x1815d913d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11834;

    // 0x1815d9148: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12322;

    // 0x1815d9156: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12567;

    // 0x1815d9161: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13030;

    // 0x1815d9176: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13326;

    // 0x1815d9184: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13536;

    // 0x1815d918f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13560;

    // 0x1815d919a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13764;

    // 0x1815d91af: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13879;

    // 0x1815d91c4: mov rdi, rax
    rdi = v14298;

    // 0x1815d91cb: mov rax, qword ptr [rbp - 0xe0]
    rax = v14099;

    // 0x1815d91df: mov rcx, rax
    rcx = v14500;

    // 0x1815d91f5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v14188;

    // 0x1815d920d: or rcx, r13
    rcx = v14559;

    // 0x1815d921e: mov rdx, rcx
    rdx = v14566;

    // 0x1815d922f: sub rax, r14
    rax = v14575;

    // 0x1815d9232: sub rcx, r14
    rcx = v14583;

    // 0x1815d9235: mov rdx, rax
    rdx = v14587;

    // 0x1815d923d: add r11, rdx
    r11 = v14605;

    // 0x1815d9240: sub rcx, rdx
    rcx = v14595;

    // 0x1815d9243: sub rax, rdx
    rax = v14587;

    // 0x1815d9246: mov rdx, rcx
    rdx = v14617;

    // 0x1815d924e: add r11, rdx
    r11 = v14635;

    // 0x1815d9251: sub rax, rdx
    rax = v14625;

    // 0x1815d9254: sub rcx, rdx
    rcx = v14617;

    // 0x1815d925c: add r11, rax
    r11 = v14663;

    // 0x1815d925f: sub rcx, rax
    rcx = v14655;

    // 0x1815d9267: add rcx, r11
    rcx = v14667;

    // 0x1815d927b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4040;

    // 0x1815d929e: sub rdx, rax
    rdx = v14708;

    // 0x1815d92af: mov r15, qword ptr [rbp - 0x20]
    r15 = v10491;

    // 0x1815d92b7: mov r8, qword ptr [rbp - 0x170]
    r8 = v10434;

    // 0x1815d92c1: sub r8, rdi
    r8 = v14760;

    // 0x1815d92c4: mov r9, r8
    r9 = v14768;

    // 0x1815d92d4: mov r9, r8
    r9 = v14780;

    // 0x1815d92d7: mov r12, qword ptr [rbp - 0x38]
    r12 = v10556;

    // 0x1815d92e3: mov r11, rdx
    r11 = v14740;

    // 0x1815d92e6: sub r11, r10
    r11 = v14798;

    // 0x1815d92ec: mov r13, qword ptr [rbp - 0x88]
    r13 = v10637;

    // 0x1815d92f7: sub r8, r9
    r8 = v14780;

    // 0x1815d92fa: sub r8, rsi
    r8 = v14822;

    // 0x1815d9306: sub r11, rbx
    r11 = v14800;

    // 0x1815d931d: sub rdx, rdi
    rdx = v14862;

    // 0x1815d9320: sub rdx, r9
    rdx = v14870;

    // 0x1815d9323: sub rdx, rsi
    rdx = v14878;

    // 0x1815d9326: sub rdx, r8
    rdx = v14886;

    // 0x1815d9329: mov rsi, r14
    rsi = v14854;

    // 0x1815d932c: mov r11, qword ptr [rbp - 0x10]
    r11 = v11046;

    // 0x1815d9334: sub rdx, rsi
    rdx = v14894;

    // 0x1815d9344: add rax, r10
    rax = v14796;

    // 0x1815d9347: add rax, rbx
    rax = v14842;

    // 0x1815d934a: sub r14, rsi
    r14 = v14854;

    // 0x1815d934d: add rax, rsi
    rax = v14906;

    // 0x1815d9350: mov rdx, rdi
    rdx = v14920;

    // 0x1815d9353: mov r10, qword ptr [rbp - 0x18]
    r10 = v11279;

    // 0x1815d935b: sub r14, rdx
    r14 = v14944;

    // 0x1815d935e: sub rdi, rdx
    rdi = v14920;

    // 0x1815d9361: add rax, rdx
    rax = v14964;

    // 0x1815d9364: mov rbx, qword ptr [rbp - 8]
    rbx = v11314;

    // 0x1815d936c: sub rdi, r14
    rdi = v14976;

    // 0x1815d936f: add rax, r14
    rax = v14994;

    // 0x1815d937c: add rdx, rax
    rdx = v15014;

    // 0x1815d937f: mov r14, qword ptr [rbp - 0x60]
    r14 = v11366;

    // 0x1815d9387: add rdx, rdi
    rdx = v15016;

    // 0x1815d938a: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x1815d93b8: lea rcx, [rax + rdx]
    rcx = v15068;

    // 0x1815d93c0: sub rax, rcx
    rax = v15064;

    // 0x1815d93cd: lea rdi, [rax + rsi]
    rdi = v15084;

    // 0x1815d93d5: sub rax, rdi
    rax = v15076;

    // 0x1815d93d8: add rdx, rax
    rdx = v15068;

    // 0x1815d93df: sub rax, rdx
    rax = v15092;

    // 0x1815d93e2: add rsi, rax
    rsi = v15084;

    // 0x1815d93ea: sub rax, rsi
    rax = v15112;

    // 0x1815d93f7: lea r9, [rax + r8]
    r9 = v15140;

    // 0x1815d93ff: sub rax, r9
    rax = v15132;

    // 0x1815d940c: lea r11, [rax + r15]
    r11 = v15156;

    // 0x1815d9414: sub rax, r11
    rax = v15148;

    // 0x1815d9417: add r8, rax
    r8 = v15140;

    // 0x1815d941e: sub rax, r8
    rax = v15164;

    // 0x1815d9421: add rax, r15
    rax = v15156;

    // 0x1815d9428: add rcx, qword ptr [rbp - 0x1e8]
    rcx = v3735;

    // 0x1815d942f: add rcx, rdi
    rcx = v15204;

    // 0x1815d9432: add rcx, rdx
    rcx = v15212;

    // 0x1815d9435: add rcx, rsi
    rcx = v15220;

    // 0x1815d9438: add rcx, r9
    rcx = v15228;

    // 0x1815d943b: add rcx, r11
    rcx = v15236;

    // 0x1815d943e: add rcx, r8
    rcx = v15244;

    // 0x1815d9445: add rcx, rax
    rcx = v15260;

    // 0x1815d9455: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1815d9463: pop rbp
    rbp = v2057;

    // 0x180c43ecf: mov rbp, rsp
    rbp = v15301;

    // 0x180c43ed9: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c43ee1: mov r8, qword ptr [r12 + 0x198]
    r8 = v15030;

    // 0x180c43ee9: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v14732;

    // 0x180c43f2b: mov r9, rsi
    r9 = v15385;

    // 0x180c43f2e: mov rdx, rdi
    rdx = v15323;

    // 0x180c43f34: mov rax, rdx
    rax = v15391;

    // 0x180c43f5c: mov r10, r9
    r10 = v15387;

    // 0x180c43f70: mov r15, rdi
    r15 = v15323;

    // 0x180c43f76: mov r9, rsi
    r9 = v15469;

    // 0x180c43f8d: mov rdi, r8
    rdi = v15325;

    // 0x180c43fd4: mov rdx, qword ptr [r12]
    rdx = v14300;

    // 0x180c43fe6: add rcx, rsi
    rcx = v15615;

    // 0x180c43fe9: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180c4400d: mov rdx, qword ptr [r12 + 0x38]
    rdx = v14313;

    // 0x180c44019: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180c44025: mov rsi, qword ptr [r12 + 0x78]
    rsi = v14326;

    // 0x180c44031: mov rsi, qword ptr [r12 + 0x80]
    rsi = v14339;

    // 0x180c44040: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180c4404f: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v14365;

    // 0x180c4405e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v13277;

    // 0x180c4406d: mov rsi, qword ptr [r12 + 0x148]
    rsi = v14415;

    // 0x180c4407c: mov rsi, qword ptr [r12 + 0x140]
    rsi = v14402;

    // 0x180c4408b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v14428;

    // 0x180c44093: mov rsi, qword ptr [r12 + 0x178]
    rsi = v13816;

    // 0x180c440a2: mov rsi, qword ptr [r12 + 0x188]
    rsi = v13905;

    // 0x180c440b1: mov rsi, qword ptr [r12 + 0x180]
    rsi = v14452;

    // 0x180c440ea: mov rcx, rdx
    rcx = v15683;

    // 0x180c44113: mov rsi, rdi
    rsi = v15787;

    // 0x180c4415d: mov r10, rsi
    r10 = v16035;

    // 0x180c44160: mov rbx, rsi
    rbx = v16035;

    // 0x180c44163: xor r10, rdx
    r10 = v16042;

    // 0x180c44171: mov r8, r10
    r8 = v16055;

    // 0x180c44179: mov rdi, r10
    rdi = v16055;

    // 0x180c44193: mov r11, rsi
    r11 = v16035;

    // 0x180c44196: xor r11, r10
    r11 = v16112;

    // 0x180c4419d: mov r8, r11
    r8 = v16123;

    // 0x180c441a9: mov rdx, r11
    rdx = v16123;

    // 0x180c441b6: xor rdx, r11
    rdx = v16123;

    // 0x180c441c0: mov rsi, rdx
    rsi = v16167;

    // 0x180c441e3: mov r10, rbx
    r10 = v16046;

    // 0x180c441ed: xor r10, rdi
    r10 = v16203;

    // 0x180c441f4: mov r8, r10
    r8 = v16225;

    // 0x180c441ff: mov r11, r10
    r11 = v16225;

    // 0x180c4420c: xor r11, r10
    r11 = v16225;

    // 0x180c44216: mov rdi, rsi
    rdi = v16178;

    // 0x180c44244: xor rbx, r9
    rbx = v16316;

    // 0x180c4424b: mov r8, rbx
    r8 = v16325;

    // 0x180c4425e: mov rdx, rbx
    rdx = v16325;

    // 0x180c44288: mov rax, rsi
    rax = v16409;

    // 0x180c442a4: mov rsi, r15
    rsi = v15467;

    // 0x180c442ef: mov rax, qword ptr [rbp - 0x10]
    rax = v15876;

    // 0x180c442f7: add rax, r14
    rax = v15897;

    // 0x180c44302: add rdi, r14
    rdi = v15897;

    // 0x180c44309: add rbx, r14
    rbx = v15897;

    // 0x180c4431d: mov rax, rdx
    rax = v16450;

    // 0x180c44323: mov r15, rax
    r15 = v16618;

    // 0x180c44337: mov r12, qword ptr [rbp - 0x70]
    r12 = v15828;

    // 0x180c4433b: mov r11, r12
    r11 = v16641;

    // 0x180c4433e: xor r11, rax
    r11 = v16639;

    // 0x180c4434d: mov r10, r11
    r10 = v16652;

    // 0x180c44359: mov rdx, r11
    rdx = v16652;

    // 0x180c44380: mov r15, r12
    r15 = v16641;

    // 0x180c44383: xor r15, r11
    r15 = v16725;

    // 0x180c4438a: mov r10, r15
    r10 = v16736;

    // 0x180c4439a: mov rax, r15
    rax = v16736;

    // 0x180c443b1: mov r13, rdx
    r13 = v16753;

    // 0x180c443be: mov r15, r12
    r15 = v16641;

    // 0x180c443c1: xor r15, r11
    r15 = v16795;

    // 0x180c443c8: mov r10, r15
    r10 = v16806;

    // 0x180c443e2: mov rax, r15
    rax = v16806;

    // 0x180c443f6: mov r15, r13
    r15 = v16793;

    // 0x180c44410: mov r13, qword ptr [rbp - 0x20]
    r13 = v15387;

    // 0x180c44414: mov r10, qword ptr [rbp - 0x10]
    r10 = v16553;

    // 0x180c44424: mov rsi, qword ptr [rbp - 0x58]
    rsi = v15327;

    // 0x180c4443b: or rcx, rdx
    rcx = v16827;

    // 0x180c4445b: mov rdi, r12
    rdi = v16641;

    // 0x180c4445e: xor rdi, rdx
    rdi = v16966;

    // 0x180c44465: mov r10, rdi
    r10 = v16977;

    // 0x180c44479: mov r9, rdi
    r9 = v16977;

    // 0x180c444a7: mov rdx, rcx
    rdx = v17051;

    // 0x180c444cc: mov rax, rdx
    rax = v17058;

    // 0x180c444cf: imul rax, r14
    rax = v16710;

    // 0x180c444db: add r14, rcx
    r14 = v17104;

    // 0x180c444e9: add r8, r14
    r8 = v17132;

    // 0x180c444f6: mov r9, qword ptr [rax + r8]
    r9 = v4131;

    // 0x180c444fa: mov rax, r12
    rax = v16641;

    // 0x180c44514: add rdx, r12
    rdx = v17167;

    // 0x180c4451a: mov rcx, r12
    rcx = v16641;

    // 0x180c44538: mov rbx, r9
    rbx = v17154;

    // 0x180c4453f: mov rdx, r9
    rdx = v17154;

    // 0x180c44548: mov r8, rdx
    r8 = v17272;

    // 0x180c44552: mov rdx, r12
    rdx = v16641;

    // 0x180c44555: sub rdx, r9
    rdx = v17292;

    // 0x180c44558: mov rdi, rdx
    rdi = v17294;

    // 0x180c4457d: add rdx, rax
    rdx = v17356;

    // 0x180c44595: mov rdx, r12
    rdx = v16641;

    // 0x180c4459e: mov rsi, r9
    rsi = v17154;

    // 0x180c445a1: sub rsi, r12
    rsi = v17422;

    // 0x180c445d8: or r11, rdi
    r11 = v17304;

    // 0x180c445f7: mov rdx, r11
    rdx = v17531;

    // 0x180c445fa: xor rdx, rax
    rdx = v17567;

    // 0x180c44601: mov r10, rdx
    r10 = v17578;

    // 0x180c44613: mov r14, rdx
    r14 = v17578;

    // 0x180c4462a: mov rax, r11
    rax = v17531;

    // 0x180c4462d: xor rax, rsi
    rax = v17622;

    // 0x180c44634: mov r10, rax
    r10 = v17633;

    // 0x180c44643: mov r8, rax
    r8 = v17633;

    // 0x180c4466f: mov r12, r11
    r12 = v17531;

    // 0x180c44672: xor r12, rax
    r12 = v17697;

    // 0x180c44679: mov r10, r12
    r10 = v17708;

    // 0x180c44685: mov rsi, r12
    rsi = v17708;

    // 0x180c446b3: xor r11, rax
    r11 = v17775;

    // 0x180c446ba: mov r10, r11
    r10 = v17784;

    // 0x180c446d0: mov rsi, r11
    rsi = v17784;

    // 0x180c44701: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15327;

    // 0x180c4471b: or rax, qword ptr [rbp - 0x10]
    rax = v17914;

    // 0x180c44735: mov rax, qword ptr [rbp - 0x88]
    rax = v16618;

    // 0x180c44751: sub rax, r9
    rax = v17978;

    // 0x180c44781: mov r11, r9
    r11 = v17154;

    // 0x180c44784: xor r11, rsi
    r11 = v18035;

    // 0x180c4478b: mov r10, r11
    r10 = v18046;

    // 0x180c44798: mov rax, r9
    rax = v17154;

    // 0x180c4479f: mov rdi, r11
    rdi = v18046;

    // 0x180c447b4: xor rdi, r11
    rdi = v18046;

    // 0x180c447c1: mov r14, r9
    r14 = v17154;

    // 0x180c447c4: xor r14, r11
    r14 = v18113;

    // 0x180c447cb: mov r10, r14
    r10 = v18124;

    // 0x180c447d8: mov rsi, r14
    rsi = v18124;

    // 0x180c447f9: mov r15, r9
    r15 = v17154;

    // 0x180c447fc: xor r15, r14
    r15 = v18179;

    // 0x180c44803: mov r10, r15
    r10 = v18190;

    // 0x180c44819: mov rdi, r15
    rdi = v18190;

    // 0x180c44826: xor rdi, r15
    rdi = v18190;

    // 0x180c4483a: mov r15, r9
    r15 = v17154;

    // 0x180c4483d: xor r15, r14
    r15 = v18250;

    // 0x180c44844: mov r10, r15
    r10 = v18261;

    // 0x180c4485d: mov rdi, r15
    rdi = v18261;

    // 0x180c44867: shr rdi, cl
    rdi = v18294;

    // 0x180c448af: imul rbx, rdx
    rbx = v17970;

    // 0x180c448bd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v15828;

    // 0x180c448c1: xor rdi, rdx
    rdi = v18423;

    // 0x180c448c8: mov r10, rdi
    r10 = v18434;

    // 0x180c448dd: mov rax, rdi
    rax = v18434;

    // 0x180c448fb: mov r14, r9
    r14 = v17154;

    // 0x180c448fe: xor r14, rbx
    r14 = v18501;

    // 0x180c44905: mov r10, r14
    r10 = v18512;

    // 0x180c4491b: mov r12, rcx
    r12 = v18529;

    // 0x180c44921: mov rdi, r14
    rdi = v18512;

    // 0x180c44943: mov r11, r9
    r11 = v17154;

    // 0x180c44946: xor r11, r8
    r11 = v18575;

    // 0x180c4494d: mov r10, r11
    r10 = v18586;

    // 0x180c44966: mov rax, r11
    rax = v18586;

    // 0x180c44988: mov r11, r9
    r11 = v17154;

    // 0x180c4498b: xor r11, r8
    r11 = v18651;

    // 0x180c44992: mov r10, r11
    r10 = v18662;

    // 0x180c4499e: mov rbx, r11
    rbx = v18662;

    // 0x180c449cf: mov r13, qword ptr [rbp - 0x20]
    r13 = v15387;

    // 0x180c449db: imul rsi, qword ptr [rbp - 0x10]
    rsi = v18603;

    // 0x180c449f3: mov r11, r9
    r11 = v17154;

    // 0x180c449f6: xor r11, r8
    r11 = v18775;

    // 0x180c449fd: mov r10, r11
    r10 = v18786;

    // 0x180c44a06: mov rbx, r11
    rbx = v18786;

    // 0x180c44a31: mov r11, r8
    r11 = v18854;

    // 0x180c44a3e: xor r9, r8
    r9 = v18858;

    // 0x180c44a45: mov r10, r9
    r10 = v18867;

    // 0x180c44a4e: mov rdx, r9
    rdx = v18867;

    // 0x180c44a5e: mov r14, r11
    r14 = v18900;

    // 0x180c44a76: mov rax, rdx
    rax = v18931;

    // 0x180c44a86: mov r15, qword ptr [rbp - 0x98]
    r15 = v15631;

    // 0x180c44a8d: mov r9, r15
    r9 = v18961;

    // 0x180c44a90: xor r9, rdi
    r9 = t205;

    // 0x180c44a93: imul r9, rdi
    r9 = t206;

    // 0x180c44a97: mov r10, r9
    r10 = v18972;

    // 0x180c44aa1: shr r10, cl
    r10 = t207;

    // 0x180c44ab1: mov rax, r9
    rax = v18972;

    // 0x180c44ab4: shr rax, 0x20
    rax = t208;

    // 0x180c44ab8: mov ecx, r10d
    rcx = t209;

    // 0x180c44abb: shr rax, cl
    rax = t210;

    // 0x180c44ac8: mov rbx, r15
    rbx = v18961;

    // 0x180c44acb: xor rbx, r11
    rbx = t211;

    // 0x180c44ace: imul rbx, r11
    rbx = t212;

    // 0x180c44ad2: mov r10, rbx
    r10 = v19029;

    // 0x180c44adb: shr r10, cl
    r10 = t213;

    // 0x180c44ae2: add rdx, rsi
    rdx = v18755;

    // 0x180c44ae5: mov r14, rbx
    r14 = v19029;

    // 0x180c44ae8: shr r14, 0x20
    r14 = t214;

    // 0x180c44aec: mov ecx, r10d
    rcx = t215;

    // 0x180c44aef: shr r14, cl
    r14 = t216;

    // 0x180c44af2: xor rax, r9
    rax = t217;

    // 0x180c44af5: imul rax, rdi
    rax = t218;

    // 0x180c44af9: xor r14, rbx
    r14 = t219;

    // 0x180c44afc: imul r14, r11
    r14 = t220;

    // 0x180c44b1e: xor r14, rax
    r14 = t221;

    // 0x180c44b30: sete sil
    rsi = t222;

    // 0x180c44b3e: mov r11, r15
    r11 = v18961;

    // 0x180c44b41: xor r11, r9
    r11 = t223;

    // 0x180c44b44: imul r11, r9
    r11 = t224;

    // 0x180c44b48: mov r10, r11
    r10 = v19172;

    // 0x180c44b4e: shr r10, cl
    r10 = t225;

    // 0x180c44b51: mov rbx, r11
    rbx = v19172;

    // 0x180c44b54: shr rbx, 0x20
    rbx = t226;

    // 0x180c44b58: mov ecx, r10d
    rcx = t227;

    // 0x180c44b5b: shr rbx, cl
    rbx = t228;

    // 0x180c44b5e: xor rbx, r11
    rbx = t229;

    // 0x180c44b61: imul rbx, r9
    rbx = t230;

    // 0x180c44b65: xor rbx, rax
    rbx = t231;

    // 0x180c44b78: sete r9b
    r9 = t232;

    // 0x180c44b86: mov rbx, r15
    rbx = v18961;

    // 0x180c44b89: xor rbx, r11
    rbx = t233;

    // 0x180c44b8c: imul rbx, r11
    rbx = t234;

    // 0x180c44b90: mov r10, rbx
    r10 = v19254;

    // 0x180c44b96: shr r10, cl
    r10 = t235;

    // 0x180c44b99: mov r12, rbx
    r12 = v19254;

    // 0x180c44b9c: shr r12, 0x20
    r12 = t236;

    // 0x180c44ba0: mov ecx, r10d
    rcx = t237;

    // 0x180c44ba3: shr r12, cl
    r12 = t238;

    // 0x180c44ba6: xor r12, rbx
    r12 = t239;

    // 0x180c44ba9: imul r12, r11
    r12 = t240;

    // 0x180c44bad: mov ebx, esi
    rbx = t241;

    // 0x180c44baf: and bl, r9b
    rbx = t242;

    // 0x180c44bb2: and bl, r13b
    rbx = t243;

    // 0x180c44bb5: xor r12, rax
    r12 = t244;

    // 0x180c44bc8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v17218;

    // 0x180c44bcc: mov r10, qword ptr [rbp - 0x38]
    r10 = v17934;

    // 0x180c44bd4: sete r14b
    r14 = t245;

    // 0x180c44be2: mov r13, r15
    r13 = v18961;

    // 0x180c44be5: xor r13, r12
    r13 = t246;

    // 0x180c44be8: imul r13, r12
    r13 = t247;

    // 0x180c44bec: mov r10, r13
    r10 = v19359;

    // 0x180c44bf2: shr r10, cl
    r10 = t248;

    // 0x180c44bf5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18740;

    // 0x180c44bf9: mov rcx, qword ptr [rcx + r11]
    rcx = v4131;

    // 0x180c44c01: mov r11, r13
    r11 = v19359;

    // 0x180c44c04: shr r11, 0x20
    r11 = t249;

    // 0x180c44c08: mov ecx, r10d
    rcx = t250;

    // 0x180c44c0b: shr r11, cl
    r11 = t251;

    // 0x180c44c0e: xor r11, r13
    r11 = t252;

    // 0x180c44c11: imul r11, r12
    r11 = t253;

    // 0x180c44c15: xor r11, rax
    r11 = t254;

    // 0x180c44c1c: mov rax, r11
    rax = v19419;

    // 0x180c44c1f: sub rax, rdx
    rax = t255;

    // 0x180c44c2c: mov r12, qword ptr [rbp - 0x90]
    r12 = v16046;

    // 0x180c44c33: xor r12, r11
    r12 = v19447;

    // 0x180c44c3a: mov r10, r12
    r10 = v19458;

    // 0x180c44c43: sub rax, rdi
    rax = v19439;

    // 0x180c44c46: mov r8, r12
    r8 = v19458;

    // 0x180c44c5d: add rcx, rax
    rcx = t256;

    // 0x180c44c7f: mov r11, rax
    r11 = v19540;

    // 0x180c44c86: mov rax, r8
    rax = v19520;

    // 0x180c44c8c: sub rax, rdi
    rax = v19566;

    // 0x180c44c8f: sub rax, rcx
    rax = v19574;

    // 0x180c44ca6: add rdx, rdi
    rdx = v19600;

    // 0x180c44ca9: add rdx, rcx
    rdx = v19608;

    // 0x180c44cac: mov rax, qword ptr [rbp - 0x78]
    rax = v16529;

    // 0x180c44cb0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15387;

    // 0x180c44cba: mov r8, rax
    r8 = v19628;

    // 0x180c44cca: add rdx, r10
    rdx = v19643;

    // 0x180c44cd4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v15843;

    // 0x180c44cdb: sub r15, rcx
    r15 = v18961;

    // 0x180c44cde: mov rbx, r8
    rbx = v19639;

    // 0x180c44ce1: mov r10, r8
    r10 = v19639;

    // 0x180c44ce8: or rbx, r11
    rbx = v19551;

    // 0x180c44ceb: mov r11, rbx
    r11 = v19695;

    // 0x180c44cee: mov r12, rbx
    r12 = v19695;

    // 0x180c44cf8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v19118;

    // 0x180c44cfc: or r11, rbx
    r11 = v19717;

    // 0x180c44cff: mov r8, qword ptr [rbp - 0x18]
    r8 = v18900;

    // 0x180c44d03: or r11, r8
    r11 = v19726;

    // 0x180c44d0e: add r15, rcx
    r15 = v19670;

    // 0x180c44d11: mov r11, qword ptr [rbp - 0xe8]
    r11 = v15286;

    // 0x180c44d1f: and r9d, esi
    r9 = t257;

    // 0x180c44d22: mov rcx, rdi
    rcx = v19626;

    // 0x180c44d2b: mov rax, qword ptr [rbp - 0x50]
    rax = v16409;

    // 0x180c44d65: mov rcx, qword ptr [rbp - 0x128]
    rcx = v15355;

    // 0x180c44d6c: or rcx, rsi
    rcx = v19900;

    // 0x180c44d6f: or rcx, rax
    rcx = v19902;

    // 0x180c44d72: or rcx, rdx
    rcx = v19909;

    // 0x180c44d7f: imul rsi, rcx
    rsi = v19923;

    // 0x180c44d83: mov rax, rcx
    rax = v19916;

    // 0x180c44d90: mul rcx
    rax = v19931;

    // 0x180c44d93: mov rcx, rax
    rcx = v19933;

    // 0x180c44d96: add rdx, rsi
    rdx = v19925;

    // 0x180c44db3: mov rdx, qword ptr [rbp - 0x118]
    rdx = v15657;

    // 0x180c44dbe: mov rax, rcx
    rax = v19950;

    // 0x180c44dc4: mov rdi, qword ptr [rbp - 0x120]
    rdi = v15644;

    // 0x180c44dcf: add rdx, rdi
    rdx = v19983;

    // 0x180c44dd2: add rdx, rsi
    rdx = v19970;

    // 0x180c44dd5: mov r10, r11
    r10 = v19758;

    // 0x180c44de4: mov rdx, rcx
    rdx = v20016;

    // 0x180c44de7: or rdx, rsi
    rdx = v20018;

    // 0x180c44ded: add rdx, rcx
    rdx = v20029;

    // 0x180c44df7: lea rdi, [rcx + rsi]
    rdi = v20018;

    // 0x180c44e1d: or rdx, r9
    rdx = v20088;

    // 0x180c44e20: mov r11, qword ptr [rbp - 0x70]
    r11 = v15828;

    // 0x180c44e27: mov rcx, rdi
    rcx = v20113;

    // 0x180c44e2a: or rcx, rsi
    rcx = v20018;

    // 0x180c44e2d: add rsi, rdi
    rsi = v20018;

    // 0x180c44e33: add rcx, rdi
    rcx = v20132;

    // 0x180c44e59: or rcx, r9
    rcx = v20200;

    // 0x180c44e5c: sub rcx, rdx
    rcx = v20214;

    // 0x180c44e64: add rcx, rdx
    rcx = v20104;

    // 0x180c44e67: mov rdx, r8
    rdx = v19726;

    // 0x180c44e6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v17051;

    // 0x180c44e6e: or rdx, r15
    rdx = v20243;

    // 0x180c44e7b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v15670;

    // 0x180c44e82: imul rax, rsi
    rax = t258;

    // 0x180c44e86: sub rsi, rcx
    rsi = v20254;

    // 0x180c44e89: mov r9, rsi
    r9 = v20260;

    // 0x180c44e8c: imul r9, rdx
    r9 = v20268;

    // 0x180c44e90: sub rax, rcx
    rax = v20256;

    // 0x180c44e93: sub rax, r9
    rax = t259;

    // 0x180c44e96: sub rsi, r9
    rsi = t260;

    // 0x180c44e99: add r9, rcx
    r9 = v20270;

    // 0x180c44ea0: sub rsi, rax
    rsi = v20290;

    // 0x180c44ea3: add r9, rax
    r9 = v20298;

    // 0x180c44eb4: mov rdi, r11
    rdi = v20111;

    // 0x180c44eb7: mov rax, r11
    rax = v20111;

    // 0x180c44eba: xor rax, r8
    rax = v20330;

    // 0x180c44ec1: mov rbx, rax
    rbx = v20343;

    // 0x180c44ece: add r9, rsi
    r9 = v20318;

    // 0x180c44ed5: mov r14, rax
    r14 = v20343;

    // 0x180c44ef9: mov rbx, rdi
    rbx = v20332;

    // 0x180c44efc: xor rbx, r12
    rbx = v20406;

    // 0x180c44f03: mov rdi, rbx
    rdi = v20417;

    // 0x180c44f1c: mov r9, rbx
    r9 = v20417;

    // 0x180c44f50: mov r11, qword ptr [rbp - 0x138]
    r11 = v15722;

    // 0x180c44f57: xor rsi, r11
    rsi = t261;

    // 0x180c44f5a: mov rax, rcx
    rax = v20500;

    // 0x180c44f5d: mov r12, r13
    r12 = v20095;

    // 0x180c44f63: mov r8, qword ptr [rbp - 0x80]
    r8 = v15467;

    // 0x180c44f80: sub rdi, rsi
    rdi = t262;

    // 0x180c44f83: add rdi, rcx
    rdi = t263;

    // 0x180c44f86: mov rbx, r15
    rbx = v20243;

    // 0x180c44f89: imul rdi, r15
    rdi = v20584;

    // 0x180c44f8d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v15696;

    // 0x180c44f94: sub rcx, rsi
    rcx = t264;

    // 0x180c44f97: sub rcx, rdi
    rcx = t265;

    // 0x180c44f9f: add rcx, rdi
    rcx = v20594;

    // 0x180c44fa2: add rcx, rsi
    rcx = t266;

    // 0x180c44fa9: mov r14, r10
    r14 = v20003;

    // 0x180c44fac: mov rax, qword ptr [rbp - 0x108]
    rax = v17424;

    // 0x180c44fba: mov rcx, qword ptr [rbp - 0x110]
    rcx = v17443;

    // 0x180c44fc4: mov r10, qword ptr [rbp - 0xf0]
    r10 = v17505;

    // 0x180c44fd6: or r10, rax
    r10 = v20659;

    // 0x180c44fd9: mov r13, qword ptr [rbp - 0x100]
    r13 = v17538;

    // 0x180c44fe4: or r13, rcx
    r13 = v20666;

    // 0x180c45001: mov rax, rdi
    rax = v20727;

    // 0x180c45004: mov r8, r11
    r8 = v20508;

    // 0x180c45007: and rax, r11
    rax = t267;

    // 0x180c4500a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v19882;

    // 0x180c4500e: lea rsi, [rcx + rax*2]
    rsi = t268;

    // 0x180c45012: lea rax, [rdi + r11]
    rax = t269;

    // 0x180c45016: mov rcx, rax
    rcx = v20750;

    // 0x180c45019: sub rax, rsi
    rax = t270;

    // 0x180c4501c: mov r9, r11
    r9 = v20508;

    // 0x180c4501f: shr r8, 0x22
    r8 = t271;

    // 0x180c45023: mov rsi, rdi
    rsi = v20727;

    // 0x180c4502a: and r8d, edi
    r8 = t272;

    // 0x180c45030: mov r15, qword ptr [rbp - 0x68]
    r15 = v17914;

    // 0x180c45034: imul r13, r15
    r13 = v20788;

    // 0x180c45038: and r11, r12
    r11 = t273;

    // 0x180c4503b: and rcx, r12
    rcx = t274;

    // 0x180c4503e: shr r9, 0x23
    r9 = t275;

    // 0x180c45049: adc esi, r9d
    rsi = t276;

    // 0x180c4504c: and rax, r12
    rax = t277;

    // 0x180c45052: sbb esi, r8d
    rsi = t278;

    // 0x180c45058: shl rsi, 0x23
    rsi = t279;

    // 0x180c4505c: sub rax, r13
    rax = v20847;

    // 0x180c4505f: add rax, rsi
    rax = t280;

    // 0x180c45062: imul rax, rbx
    rax = v20894;

    // 0x180c45070: mov rcx, qword ptr [rbp - 0x148]
    rcx = v15709;

    // 0x180c45077: imul rsi, rcx
    rsi = t281;

    // 0x180c4507b: sub rcx, r13
    rcx = v20908;

    // 0x180c4507e: sub rcx, rax
    rcx = t282;

    // 0x180c45081: sub rsi, r13
    rsi = v20910;

    // 0x180c45084: sub rsi, rax
    rsi = t283;

    // 0x180c45087: add rax, r13
    rax = v20902;

    // 0x180c4508a: mov rdi, rcx
    rdi = v20922;

    // 0x180c45092: sub rsi, rdi
    rsi = v20938;

    // 0x180c45095: sub rcx, rdi
    rcx = v20922;

    // 0x180c45098: add rax, rdi
    rax = v20946;

    // 0x180c4509b: mov r9, qword ptr [rbp - 0x48]
    r9 = v19118;

    // 0x180c450a3: sub rcx, rsi
    rcx = v20968;

    // 0x180c450a6: add rax, rsi
    rax = v20976;

    // 0x180c450a9: mov r11, qword ptr [rbp - 0x98]
    r11 = v19695;

    // 0x180c450b4: add rax, rcx
    rax = v20998;

    // 0x180c450b7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15327;

    // 0x180c450bb: mov r10, qword ptr [rbp - 0x20]
    r10 = v15387;

    // 0x180c450c8: mov r13, qword ptr [rbp - 0x38]
    r13 = v19376;

    // 0x180c450cc: mov rsi, r13
    rsi = v21046;

    // 0x180c450d2: mov r8, qword ptr [rbp - 0x70]
    r8 = v15828;

    // 0x180c450d6: mov rdi, r8
    rdi = v21057;

    // 0x180c450e3: sub rdi, rsi
    rdi = v21061;

    // 0x180c450ea: add rdi, rsi
    rdi = v21050;

    // 0x180c450ed: mov rcx, r8
    rcx = v21057;

    // 0x180c450f0: sub rcx, rdi
    rcx = v21099;

    // 0x180c450f7: mov rax, qword ptr [rbp - 0x150]
    rax = v15735;

    // 0x180c450fe: sub rax, rdi
    rax = v21113;

    // 0x180c45101: sub rax, rcx
    rax = v21115;

    // 0x180c45109: add rcx, rdi
    rcx = v21091;

    // 0x180c4510c: add rcx, rax
    rcx = v21131;

    // 0x180c45120: mov rcx, qword ptr [rbp - 0x158]
    rcx = v15748;

    // 0x180c45127: imul rax, rcx
    rax = t284;

    // 0x180c4512b: mov rsi, qword ptr [rbp - 0x178]
    rsi = v15411;

    // 0x180c45132: add rcx, rsi
    rcx = t285;

    // 0x180c45135: add rax, rsi
    rax = t286;

    // 0x180c45138: imul rdx, rcx
    rdx = v21172;

    // 0x180c4513c: sub rax, rdx
    rax = t287;

    // 0x180c45143: mov r15, r9
    r15 = v20984;

    // 0x180c45146: sub rcx, rdx
    rcx = t288;

    // 0x180c45149: sub rcx, rax
    rcx = v21206;

    // 0x180c45150: add rdx, qword ptr [rbp - 0x160]
    rdx = t289;

    // 0x180c45157: add rdx, rax
    rdx = v21226;

    // 0x180c4515a: add rdx, rcx
    rdx = v21234;

    // 0x180c4516e: mov r12, qword ptr [rbp - 0x168]
    r12 = v15774;

    // 0x180c45183: mov rax, r12
    rax = v21263;

    // 0x180c45189: mov r11, rax
    r11 = v21273;

    // 0x180c4518c: add rdx, rcx
    rdx = v21265;

    // 0x180c4518f: mov rbx, qword ptr [rbp - 0x170]
    rbx = v15761;

    // 0x180c4519a: add r9, rdx
    r9 = v21280;

    // 0x180c4519d: mov rsi, r10
    rsi = v21024;

    // 0x180c451b2: mov rax, r10
    rax = v21315;

    // 0x180c451b8: mov rcx, rax
    rcx = v21323;

    // 0x180c451c9: add rdx, rax
    rdx = v21332;

    // 0x180c451d4: add rdi, rdx
    rdi = v21336;

    // 0x180c451d7: add rcx, r11
    rcx = v21278;

    // 0x180c451e7: mov rax, r12
    rax = v21263;

    // 0x180c451ed: mov r11, rax
    r11 = v21380;

    // 0x180c451fe: add rdx, rax
    rdx = v21389;

    // 0x180c45201: mov rax, rbx
    rax = v21288;

    // 0x180c45208: add rax, rdx
    rax = v21393;

    // 0x180c4520b: mov r12, rax
    r12 = v21407;

    // 0x180c45226: mov rax, r10
    rax = v21315;

    // 0x180c4522c: mov r9, rax
    r9 = v21427;

    // 0x180c4522f: add rdx, r8
    rdx = v21419;

    // 0x180c45236: add rsi, rdx
    rsi = v21434;

    // 0x180c45239: add r9, r11
    r9 = v21385;

    // 0x180c4523f: mov r8, qword ptr [rbp - 0x50]
    r8 = v19862;

    // 0x180c45243: or r8, qword ptr [rbp - 0xa8]
    r8 = v19844;

    // 0x180c4524e: mov rax, r8
    rax = v21472;

    // 0x180c45258: or rdx, rsi
    rdx = v21497;

    // 0x180c4525b: add rax, rcx
    rax = v21360;

    // 0x180c4526f: mov r12, r14
    r12 = v20647;

    // 0x180c4527c: mov rdi, qword ptr [rbp - 0x180]
    rdi = v15787;

    // 0x180c45287: mov rdx, r15
    rdx = v21204;

    // 0x180c4529c: add rax, rcx
    rax = v21552;

    // 0x180c452c3: add rcx, rsi
    rcx = v21578;

    // 0x180c452c6: add rdi, rsi
    rdi = v21578;

    // 0x180c452d3: mov r9, r13
    r9 = v21046;

    // 0x180c452da: mov rsi, qword ptr [rbp - 0x80]
    rsi = v15467;

    // 0x180c452e2: add r9, rdi
    r9 = v21602;

    // 0x180c452e5: add rsi, rdi
    rsi = v21620;

    // 0x180c452e8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v19540;

    // 0x180c452f0: add rax, rcx
    rax = v21642;

    // 0x180c452f3: sub r9, rcx
    r9 = v21624;

    // 0x180c452f6: sub rsi, rcx
    rsi = v21632;

    // 0x180c452f9: mov r13, qword ptr [rbp - 0x78]
    r13 = v19639;

    // 0x180c45301: add rax, r9
    rax = v21672;

    // 0x180c45304: sub rsi, r9
    rsi = v21662;

    // 0x180c4531c: add rcx, rax
    rcx = v21676;

    // 0x180c45334: mov rdx, qword ptr [rbp - 0x188]
    rdx = v15789;

    // 0x180c4533f: mov rsi, rdi
    rsi = v21640;

    // 0x180c45342: or rsi, r15
    rsi = v21204;

    // 0x180c45349: mov rdi, rdx
    rdi = v21729;

    // 0x180c4535a: add rdx, rcx
    rdx = v21731;

    // 0x180c4536f: add rsi, rcx
    rsi = v21766;

    // 0x180c45376: add rsi, rdx
    rsi = v21756;

    // 0x180c45383: mov r14, qword ptr [rbp - 0x190]
    r14 = v15815;

    // 0x180c45398: mov rax, r14
    rax = v21796;

    // 0x180c4539e: mov r9, rax
    r9 = v21806;

    // 0x180c453a1: add rdx, rcx
    rdx = v21798;

    // 0x180c453a4: mov rbx, qword ptr [rbp - 0x198]
    rbx = v15802;

    // 0x180c453af: add rdi, rdx
    rdi = v21813;

    // 0x180c453b2: mov r15, qword ptr [rbp - 0x20]
    r15 = v21024;

    // 0x180c453b6: mov r10, r15
    r10 = v21835;

    // 0x180c453d5: mov rax, r15
    rax = v21839;

    // 0x180c453db: mov rcx, rax
    rcx = v21853;

    // 0x180c453de: add rdx, r8
    rdx = v21845;

    // 0x180c453e9: add r11, rdx
    r11 = v21860;

    // 0x180c453ec: add rcx, r9
    rcx = v21811;

    // 0x180c45412: mov rax, r14
    rax = v21796;

    // 0x180c45418: mov rdi, rax
    rdi = v21921;

    // 0x180c4541b: add rdx, rsi
    rdx = v21913;

    // 0x180c4541e: mov rax, rbx
    rax = v21821;

    // 0x180c45425: add rax, rdx
    rax = v21928;

    // 0x180c45428: mov rbx, rax
    rbx = v21942;

    // 0x180c45443: mov rax, r15
    rax = v21839;

    // 0x180c45449: mov rsi, rax
    rsi = v21962;

    // 0x180c4544c: add rdx, r8
    rdx = v21954;

    // 0x180c45453: add r10, rdx
    r10 = v21969;

    // 0x180c45456: add rsi, rdi
    rsi = v21926;

    // 0x180c4545c: mov rax, qword ptr [rbp - 0x50]
    rax = v21472;

    // 0x180c45467: or rdx, r10
    rdx = v22007;

    // 0x180c4546a: add rax, rcx
    rax = v21884;

    // 0x180c4548a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v18931;

    // 0x180c45494: mov r9, qword ptr [rbp - 0x48]
    r9 = v19118;

    // 0x180c4549c: add rax, rcx
    rax = v22063;

    // 0x180c454b0: mov rdx, rax
    rdx = v22079;

    // 0x180c454b6: mov rsi, rdx
    rsi = v22099;

    // 0x180c454b9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v15598;

    // 0x180c454d7: mov r8, qword ptr [rbp - 0x40]
    r8 = v19540;

    // 0x180c454df: sub rdx, rcx
    rdx = v22099;

    // 0x180c454e8: add rax, rcx
    rax = v22159;

    // 0x180c454fc: add rcx, rsi
    rcx = v22177;

    // 0x180c45514: add rax, qword ptr [rbp - 0x28]
    rax = t290;

    // 0x180c4552a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17051;

    // 0x180c4552e: imul rax, rdx
    rax = v22237;

    // 0x180c4553c: imul rcx, rdx
    rcx = v22245;

    // 0x180c45552: sub rcx, rdx
    rcx = v22247;

    // 0x180c45566: sub rcx, rsi
    rcx = v22265;

    // 0x180c45581: sub rcx, rdi
    rcx = v22287;

    // 0x180c4559c: add rax, rdx
    rax = v22339;

    // 0x180c4559f: add rax, rsi
    rax = v22347;

    // 0x180c455a2: add rax, rdi
    rax = v22355;

    // 0x180c455a5: add rax, r8
    rax = v22363;

    // 0x180c455c3: pop rbp
    rbp = v15296;

    // 0x180400018: mov rsp, r12
    rsp = v21546;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v19750;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20360;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20628;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v21012;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14352;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v21143;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v21242;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14389;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21706;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v21786;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14687;

    // 0x18006d77f: mov rsi, rcx
    rsi = v22437;

    // 0x18006d796: mov r8, rdx
    r8 = v22439;

    // 0x18006d799: imul r8, rax
    r8 = t291;

    // 0x18006d79d: mov r15, r8
    r15 = v22601;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t292;

    // 0x18006d7a4: mov rcx, r8
    rcx = v22601;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t293;

    // 0x18006d7ab: shr r15, cl
    r15 = t294;

    // 0x18006d7ae: xor r15, r8
    r15 = t295;

    // 0x18006d7b1: imul r15, rax
    r15 = t296;

    // 0x18006d7b5: xor r15, rdx
    r15 = t297;

    // 0x18006d7d3: imul rax, r15
    rax = t298;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t299;

    // 0x18006d7e4: xor rdi, rax
    rdi = t300;

    // 0x18006d7f1: imul rax, r15
    rax = t301;

    // 0x18006d7ff: xor rbx, rax
    rbx = t302;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t303;

    // 0x18006d855: sub rax, r15
    rax = t304;

    // 0x18006d858: mov rcx, rdi
    rcx = v22680;

    // 0x18006d85b: mov rdx, rbx
    rdx = v22695;

    // 0x18006d862: pop rbx
    rbx = v22457;

    // 0x18006d863: pop rdi
    rdi = v22423;

    // 0x18006d864: pop rsi
    rsi = v22465;

    // 0x18006d865: pop r12
    r12 = v22459;

    // 0x18006d867: pop r13
    r13 = v22469;

    // 0x18006d869: pop r14
    r14 = v22449;

    // 0x18006d86b: pop r15
    r15 = v22445;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee7f = t312;
    *(uint8_t*)0x7fff001fee7e = t313;
    *(uint8_t*)0x7fff001fee7d = t314;
    *(uint8_t*)0x7fff001fee7c = t315;
    *(uint8_t*)0x7fff001fee7b = t316;
    *(uint8_t*)0x7fff001fee7a = t317;
    *(uint8_t*)0x7fff001fee79 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001feebf = t326;
    *(uint8_t*)0x7fff001feebe = t327;
    *(uint8_t*)0x7fff001feebd = t328;
    *(uint8_t*)0x7fff001feebc = t329;
    *(uint8_t*)0x7fff001feebb = t330;
    *(uint8_t*)0x7fff001feeba = t331;
    *(uint8_t*)0x7fff001feeb9 = t332;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t333;
    *(uint8_t*)0x7fff001feec6 = t334;
    *(uint8_t*)0x7fff001feec5 = t335;
    *(uint8_t*)0x7fff001feec4 = t336;
    *(uint8_t*)0x7fff001feec3 = t337;
    *(uint8_t*)0x7fff001feec2 = t338;
    *(uint8_t*)0x7fff001feec1 = t339;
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
    *(uint8_t*)0x7fff001feee7 = t340;
    *(uint8_t*)0x7fff001feee6 = t341;
    *(uint8_t*)0x7fff001feee5 = t342;
    *(uint8_t*)0x7fff001feee4 = t343;
    *(uint8_t*)0x7fff001feee3 = t344;
    *(uint8_t*)0x7fff001feee2 = t345;
    *(uint8_t*)0x7fff001feee1 = t346;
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
    *(uint8_t*)0x7fff001feeff = t347;
    *(uint8_t*)0x7fff001feefe = t348;
    *(uint8_t*)0x7fff001feefd = t349;
    *(uint8_t*)0x7fff001feefc = t350;
    *(uint8_t*)0x7fff001feefb = t351;
    *(uint8_t*)0x7fff001feefa = t352;
    *(uint8_t*)0x7fff001feef9 = t353;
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
    *(uint8_t*)0x7fff001fef0f = t354;
    *(uint8_t*)0x7fff001fef0e = t355;
    *(uint8_t*)0x7fff001fef0d = t356;
    *(uint8_t*)0x7fff001fef0c = t357;
    *(uint8_t*)0x7fff001fef0b = t358;
    *(uint8_t*)0x7fff001fef0a = t359;
    *(uint8_t*)0x7fff001fef09 = t360;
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
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef7f = t375;
    *(uint8_t*)0x7fff001fef7e = t376;
    *(uint8_t*)0x7fff001fef7d = t377;
    *(uint8_t*)0x7fff001fef7c = t378;
    *(uint8_t*)0x7fff001fef7b = t379;
    *(uint8_t*)0x7fff001fef7a = t380;
    *(uint8_t*)0x7fff001fef79 = t381;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t382;
    *(uint8_t*)0x7fff001fefbe = t383;
    *(uint8_t*)0x7fff001fefbd = t384;
    *(uint8_t*)0x7fff001fefbc = t385;
    *(uint8_t*)0x7fff001fefbb = t386;
    *(uint8_t*)0x7fff001fefba = t387;
    *(uint8_t*)0x7fff001fefb9 = t388;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ffcea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181322108: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181322119: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815d6fb0: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815d6fc3: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1815d6fe7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8c96d5bd9e8c16a0;

    // 0x1815d6fee: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x1815d6fff: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2843;

    // 0x1815d7096: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v2877;

    // 0x1815d70f9: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3145;

    // 0x1815d70fd: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x1815d7119: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd9e30f3f30fb0393;

    // 0x1815d7120: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3216;

    // 0x1815d713f: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3249;

    // 0x1815d7159: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v3278;

    // 0x1815d716a: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3307;

    // 0x1815d7199: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1815d71b1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3376;

    // 0x1815d71bd: mov eax, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x1815d71ef: mov ecx, esi
    *(bytes<0>*)<sym> = t390;

    // 0x1815d7221: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3500;

    // 0x1815d722c: mov ecx, esi
    *(bytes<0>*)<sym> = t391;

    // 0x1815d726b: mov ecx, esi
    *(bytes<0>*)<sym> = t392;

    // 0x1815d72a7: mov ecx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x1815d72e7: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x7f;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xb6;
    *(uint64_t*)0x7fff001fec48 = v3735;

    // 0x1815d7307: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3764;

    // 0x1815d7311: mov esi, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x1815d7314: shr esi, 0x1c
    *(bytes<0>*)<sym> = t394;

    // 0x1815d7317: mov edi, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x1815d731a: shr edi, 0xe
    *(bytes<0>*)<sym> = t395;

    // 0x1815d731f: test r8d, 0x3fff
    *(bytes<0>*)<sym> = t396;

    // 0x1815d7326: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t397;
    *(uint8_t*)0x7fff001fedc6 = t398;
    *(uint8_t*)0x7fff001fedc5 = t399;
    *(uint8_t*)0x7fff001fedc4 = t400;
    *(uint8_t*)0x7fff001fedc3 = t401;
    *(uint8_t*)0x7fff001fedc2 = t402;
    *(uint8_t*)0x7fff001fedc1 = t403;
    *(uint64_t*)0x7fff001fedc0 = v3397;

    // 0x1815d732d: add edi, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x1815d7334: sub ebx, edi
    *(bytes<0>*)<sym> = t405;

    // 0x1815d7336: neg edi
    *(bytes<0>*)<sym> = t406;

    // 0x1815d733d: and edi, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1815d733f: and ebx, edx
    *(bytes<0>*)<sym> = t408;

    // 0x1815d7341: test edi, edi
    *(bytes<0>*)<sym> = v3874;

    // 0x1815d7354: cmp bx, di
    *(bytes<0>*)<sym> = t409;

    // 0x1815d7362: mov esi, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x1815d7365: shr esi, 0x1f
    *(bytes<0>*)<sym> = t410;

    // 0x1815d7381: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1815d738c: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v4040;

    // 0x1815d7398: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t411;
    *(uint8_t*)0x7fff001fecb6 = t412;
    *(uint8_t*)0x7fff001fecb5 = t413;
    *(uint8_t*)0x7fff001fecb4 = t414;
    *(uint8_t*)0x7fff001fecb3 = t415;
    *(uint8_t*)0x7fff001fecb2 = t416;
    *(uint8_t*)0x7fff001fecb1 = t417;
    *(uint64_t*)0x7fff001fecb0 = v4053;

    // 0x1815d73a7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v4066;

    // 0x1815d73b6: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v4079;

    // 0x1815d73c5: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t425;
    *(uint8_t*)0x7fff001fec9e = t426;
    *(uint8_t*)0x7fff001fec9d = t427;
    *(uint8_t*)0x7fff001fec9c = t428;
    *(uint8_t*)0x7fff001fec9b = t429;
    *(uint8_t*)0x7fff001fec9a = t430;
    *(uint8_t*)0x7fff001fec99 = t431;
    *(uint64_t*)0x7fff001fec98 = v4092;

    // 0x1815d73d4: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t432;
    *(uint8_t*)0x7fff001fec96 = t433;
    *(uint8_t*)0x7fff001fec95 = t434;
    *(uint8_t*)0x7fff001fec94 = t435;
    *(uint8_t*)0x7fff001fec93 = t436;
    *(uint8_t*)0x7fff001fec92 = t437;
    *(uint8_t*)0x7fff001fec91 = t438;
    *(uint64_t*)0x7fff001fec90 = v4105;

    // 0x1815d73e3: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t439;
    *(uint8_t*)0x7fff001fec86 = t440;
    *(uint8_t*)0x7fff001fec85 = t441;
    *(uint8_t*)0x7fff001fec84 = t442;
    *(uint8_t*)0x7fff001fec83 = t443;
    *(uint8_t*)0x7fff001fec82 = t444;
    *(uint8_t*)0x7fff001fec81 = t445;
    *(uint64_t*)0x7fff001fec80 = v4118;

    // 0x1815d73f2: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4131;

    // 0x1815d7401: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4144;

    // 0x1815d7410: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t446;
    *(uint8_t*)0x7fff001fec6e = t447;
    *(uint8_t*)0x7fff001fec6d = t448;
    *(uint8_t*)0x7fff001fec6c = t449;
    *(uint8_t*)0x7fff001fec6b = t450;
    *(uint8_t*)0x7fff001fec6a = t451;
    *(uint8_t*)0x7fff001fec69 = t452;
    *(uint64_t*)0x7fff001fec68 = v4157;

    // 0x1815d741f: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4170;

    // 0x1815d742e: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4183;

    // 0x1815d743d: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4196;

    // 0x1815d744c: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4211;

    // 0x1815d7458: mov qword ptr [rbp - 0x1a8], rdx
    *(uint64_t*)0x7fff001fec88 = v4224;

    // 0x1815d745f: movzx ecx, cl
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x1815d7462: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t455;
    *(uint8_t*)0x7fff001fede6 = t456;
    *(uint8_t*)0x7fff001fede5 = t457;
    *(uint8_t*)0x7fff001fede4 = t458;
    *(uint8_t*)0x7fff001fede3 = t459;
    *(uint8_t*)0x7fff001fede2 = t460;
    *(uint8_t*)0x7fff001fede1 = t461;
    *(uint64_t*)0x7fff001fede0 = v4239;

    // 0x1815d7475: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4266;

    // 0x1815d748d: cmp dl, 7
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1815d7493: cmp sil, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1815d7496: mov edi, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x1815d749c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815d74a2: lea r8d, [rdi + 3]
    *(bytes<0>*)<sym> = t463;

    // 0x1815d74ae: mov r9d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1815d74bb: cmp r8b, 3
    *(bytes<0>*)<sym> = t465;

    // 0x1815d74c3: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1815d74d0: cmp r9b, r8b
    *(bytes<0>*)<sym> = t466;

    // 0x1815d74d6: cmp dl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x1815d74f5: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v4485;

    // 0x1815d74ff: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x80;

    // 0x1815d7505: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4512;

    // 0x1815d7512: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v4281;

    // 0x1815d751f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4532;

    // 0x1815d7526: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1815d7530: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v4576;

    // 0x1815d756d: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7577: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d760f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4896;

    // 0x1815d761a: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4916;

    // 0x1815d762a: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7631: mov dword ptr [rbp - 0xd8], r11d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1815d765f: cmp dword ptr [rbp - 0x48], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7666: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d769c: cmp word ptr [rbp - 0x40], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d76a7: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d76b8: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d76c5: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d774d: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x2dfa;

    // 0x1815d775e: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d776b: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d77e2: cmp bx, cx
    *(bytes<0>*)<sym> = 0x3c00;

    // 0x1815d783e: mov dword ptr [rbp - 0x38], r12d
    *(uint32_t*)0x7fff001fedf8 = 0xc96;

    // 0x1815d7849: test r10w, r10w
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1815d7860: cmp r14w, dx
    *(bytes<0>*)<sym> = 0xffe4;

    // 0x1815d786e: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x1815d78b1: cmp si, cx
    *(bytes<0>*)<sym> = 0xf800;

    // 0x1815d78bb: cmp si, r13w
    *(bytes<0>*)<sym> = 0x2004;

    // 0x1815d78ed: cmp dx, word ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1815d78ff: cmp dx, cx
    *(bytes<0>*)<sym> = 0x34;

    // 0x1815d799e: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xff1b7000;

    // 0x1815d79aa: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d79b2: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d79cd: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xff465000;

    // 0x1815d79e3: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xf7a7;

    // 0x1815d7a01: cmp si, dx
    *(bytes<0>*)<sym> = 0xfa44;

    // 0x1815d7a44: mov edx, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x1815d7a47: and edx, edi
    *(bytes<0>*)<sym> = t468;

    // 0x1815d7a50: lea esi, [rax + r8]
    *(bytes<0>*)<sym> = t467;

    // 0x1815d7a54: and esi, edi
    *(bytes<0>*)<sym> = t469;

    // 0x1815d7a66: mov edi, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x1815d7a6c: shr edi, 0x18
    *(bytes<0>*)<sym> = t470;

    // 0x1815d7a71: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7a86: and edx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x1815d7a92: cmp edi, edx
    *(bytes<0>*)<sym> = t472;

    // 0x1815d7aa1: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6705;

    // 0x1815d7aac: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x67ed6045;

    // 0x1815d7abb: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xa5f084;

    // 0x1815d7ac2: or edx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1815d7ae4: mov eax, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x1815d7ae9: lea ecx, [r10 + 3]
    *(bytes<0>*)<sym> = t475;

    // 0x1815d7b0b: mov eax, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x1815d7b13: mov esi, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1815d7b1c: cmp al, bl
    *(bytes<0>*)<sym> = t477;

    // 0x1815d7b21: cmp bl, sil
    *(bytes<0>*)<sym> = t478;

    // 0x1815d7b3b: shr r14d, cl
    *(bytes<0>*)<sym> = t479;

    // 0x1815d7b68: shr esi, 3
    *(bytes<0>*)<sym> = t480;

    // 0x1815d7b80: cmp dl, r11b
    *(bytes<0>*)<sym> = t481;

    // 0x1815d7b8a: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7b93: mov r11d, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1815d7b9b: mov r15d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1815d7bb8: cmp r9b, r11b
    *(bytes<0>*)<sym> = t484;

    // 0x1815d7bc2: test sil, 7
    *(bytes<0>*)<sym> = t485;

    // 0x1815d7bd0: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7bdd: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7c12: mov eax, dword ptr [r13 + r14]
    *(bytes<0>*)<sym> = t486;

    // 0x1815d7c2e: and ebx, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1815d7c30: and esi, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1815d7c3a: shr ecx, 0xe
    *(bytes<0>*)<sym> = t488;

    // 0x1815d7c3f: cmp di, bx
    *(bytes<0>*)<sym> = t489;

    // 0x1815d7c45: add ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1815d7c49: and edi, r15d
    *(bytes<0>*)<sym> = t491;

    // 0x1815d7c4c: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7c53: mov ebx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1815d7c55: shl ecx, 0xe
    *(bytes<0>*)<sym> = t493;

    // 0x1815d7c58: or ecx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1815d7c5a: and ebx, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x1815d7c5d: shr eax, 0x1c
    *(bytes<0>*)<sym> = t496;

    // 0x1815d7c60: test edi, edi
    *(bytes<0>*)<sym> = v7437;

    // 0x1815d7c6b: cmp di, bx
    *(bytes<0>*)<sym> = t497;

    // 0x1815d7c71: movzx edx, dl
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x1815d7c74: shl edx, 0x1c
    *(bytes<0>*)<sym> = t500;

    // 0x1815d7c7c: and ecx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1815d7c7e: or ecx, edx
    *(bytes<0>*)<sym> = t502;

    // 0x1815d7c80: mov dword ptr [r13 + r14], ecx
    *(uint8_t*)0x7fff001fedb3 = t503;
    *(uint8_t*)0x7fff001fedb2 = t504;
    *(uint8_t*)0x7fff001fedb1 = t505;
    *(uint32_t*)0x7fff001fedb0 = v7558;

    // 0x1815d7cd1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7617;

    // 0x1815d7d23: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v7712;

    // 0x1815d7d2e: cmp si, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7d49: cmp dx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d7d5e: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v7835;

    // 0x1815d7d65: mov dword ptr [rcx + r14], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1815d7da8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7909;

    // 0x1815d7def: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7987;

    // 0x1815d7ef2: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1815d7f0f: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xa5f083;

    // 0x1815d7f2b: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x5a0f7c;

    // 0x1815d7f49: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0xa5f084;

    // 0x1815d7f5b: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xa5f083;

    // 0x1815d7f63: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xa5f083;

    // 0x1815d7fad: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8637;

    // 0x1815d80fa: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v8702;

    // 0x1815d8114: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1815d811c: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xa5f083;

    // 0x1815d8137: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x5a0f7c;

    // 0x1815d815c: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xa5f084;

    // 0x1815d816a: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xa5f083;

    // 0x1815d8172: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xa5f083;

    // 0x1815d81a9: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v9357;

    // 0x1815d8230: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9485;

    // 0x1815d8254: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9533;

    // 0x1815d82a9: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9645;

    // 0x1815d82f5: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1815d8341: mov dword ptr [rbp - 0x44], esi
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1815d83cb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa1207be524d6337b;

    // 0x1815d83d5: mov dword ptr [rbp - 0xc4], esi
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1815d83eb: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v9909;

    // 0x1815d841b: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v9962;

    // 0x1815d842b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7c9bbc2a8bbc7f12;

    // 0x1815d8433: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1815d8473: cmp r8, rax
    *(bytes<0>*)<sym> = 0x613324a85368eb80;

    // 0x1815d847e: mov dword ptr [rbp - 0xbc], ecx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1815d8491: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10223;

    // 0x1815d849c: movzx eax, r10b
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x1815d8512: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t508;
    *(uint8_t*)0x7fff001fed9e = t509;
    *(uint8_t*)0x7fff001fed9d = t510;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint8_t*)0x7fff001fed9b = t512;
    *(uint8_t*)0x7fff001fed9a = t513;
    *(uint8_t*)0x7fff001fed99 = t514;
    *(uint64_t*)0x7fff001fed98 = v10357;

    // 0x1815d8530: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v10405;

    // 0x1815d8544: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v10434;

    // 0x1815d8579: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10491;

    // 0x1815d85b7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10556;

    // 0x1815d85bf: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v10582;

    // 0x1815d85c9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10565;

    // 0x1815d85e5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10637;

    // 0x1815d85f4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10656;

    // 0x1815d8606: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v10694;

    // 0x1815d872f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v11014;

    // 0x1815d8754: mov dword ptr [rbp - 0x11c], eax
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1815d878e: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v11128;

    // 0x1815d880d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11314;

    // 0x1815d8832: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11368;

    // 0x1815d8900: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11046;

    // 0x1815d8914: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v11279;

    // 0x1815d8937: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t515;
    *(uint8_t*)0x7fff001fed4e = t516;
    *(uint8_t*)0x7fff001fed4d = t517;
    *(uint8_t*)0x7fff001fed4c = t518;
    *(uint8_t*)0x7fff001fed4b = t519;
    *(uint8_t*)0x7fff001fed4a = t520;
    *(uint8_t*)0x7fff001fed49 = t521;
    *(uint64_t*)0x7fff001fed48 = v11711;

    // 0x1815d8959: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v11748;

    // 0x1815d8963: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v11768;

    // 0x1815d899f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t522;
    *(uint8_t*)0x7fff001fed3e = t523;
    *(uint8_t*)0x7fff001fed3d = t524;
    *(uint8_t*)0x7fff001fed3c = t525;
    *(uint8_t*)0x7fff001fed3b = t526;
    *(uint8_t*)0x7fff001fed3a = t527;
    *(uint8_t*)0x7fff001fed39 = t528;
    *(uint64_t*)0x7fff001fed38 = v11834;

    // 0x1815d89dd: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x1815d89e4: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffffff01;

    // 0x1815d8a0d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d8a25: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xa5f084;

    // 0x1815d8a31: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d8ac3: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v11366;

    // 0x1815d8aca: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v12300;

    // 0x1815d8ad5: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t529;
    *(uint8_t*)0x7fff001fed36 = t530;
    *(uint8_t*)0x7fff001fed35 = t531;
    *(uint8_t*)0x7fff001fed34 = t532;
    *(uint8_t*)0x7fff001fed33 = t533;
    *(uint8_t*)0x7fff001fed32 = t534;
    *(uint8_t*)0x7fff001fed31 = t535;
    *(uint64_t*)0x7fff001fed30 = v12322;

    // 0x1815d8b90: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v12567;

    // 0x1815d8d12: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t536;
    *(uint8_t*)0x7fff001fed86 = t537;
    *(uint8_t*)0x7fff001fed85 = t538;
    *(uint8_t*)0x7fff001fed84 = t539;
    *(uint8_t*)0x7fff001fed83 = t540;
    *(uint8_t*)0x7fff001fed82 = t541;
    *(uint8_t*)0x7fff001fed81 = t542;
    *(uint64_t*)0x7fff001fed80 = v13030;

    // 0x1815d8dfe: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t543;
    *(uint8_t*)0x7fff001fed8e = t544;
    *(uint8_t*)0x7fff001fed8d = t545;
    *(uint8_t*)0x7fff001fed8c = t546;
    *(uint8_t*)0x7fff001fed8b = t547;
    *(uint8_t*)0x7fff001fed8a = t548;
    *(uint8_t*)0x7fff001fed89 = t549;
    *(uint64_t*)0x7fff001fed88 = v13326;

    // 0x1815d8ec0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13536;

    // 0x1815d8eca: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v13560;

    // 0x1815d8f6b: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v13764;

    // 0x1815d8ffb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v13879;

    // 0x1815d90b3: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v14099;

    // 0x1815d90bc: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d90c5: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d90e4: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v14188;

    // 0x1815d90ee: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d9113: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xa5f084;

    // 0x1815d9122: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d912f: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v14300;

    // 0x1815d9139: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t550;
    *(uint8_t*)0x7fff001fee7e = t551;
    *(uint8_t*)0x7fff001fee7d = t552;
    *(uint8_t*)0x7fff001fee7c = t553;
    *(uint8_t*)0x7fff001fee7b = t554;
    *(uint8_t*)0x7fff001fee7a = t555;
    *(uint8_t*)0x7fff001fee79 = t556;
    *(uint64_t*)0x7fff001fee78 = v14313;

    // 0x1815d9144: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t557;
    *(uint8_t*)0x7fff001feebe = t558;
    *(uint8_t*)0x7fff001feebd = t559;
    *(uint8_t*)0x7fff001feebc = t560;
    *(uint8_t*)0x7fff001feebb = t561;
    *(uint8_t*)0x7fff001feeba = t562;
    *(uint8_t*)0x7fff001feeb9 = t563;
    *(uint64_t*)0x7fff001feeb8 = v14326;

    // 0x1815d914f: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t564;
    *(uint8_t*)0x7fff001feec6 = t565;
    *(uint8_t*)0x7fff001feec5 = t566;
    *(uint8_t*)0x7fff001feec4 = t567;
    *(uint8_t*)0x7fff001feec3 = t568;
    *(uint8_t*)0x7fff001feec2 = t569;
    *(uint8_t*)0x7fff001feec1 = t570;
    *(uint64_t*)0x7fff001feec0 = v14339;

    // 0x1815d915a: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14352;

    // 0x1815d9168: mov qword ptr [rax + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t571;
    *(uint8_t*)0x7fff001fef0e = t572;
    *(uint8_t*)0x7fff001fef0d = t573;
    *(uint8_t*)0x7fff001fef0c = t574;
    *(uint8_t*)0x7fff001fef0b = t575;
    *(uint8_t*)0x7fff001fef0a = t576;
    *(uint8_t*)0x7fff001fef09 = t577;
    *(uint64_t*)0x7fff001fef08 = v14365;

    // 0x1815d916f: mov qword ptr [rax + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t578;
    *(uint8_t*)0x7fff001fef66 = t579;
    *(uint8_t*)0x7fff001fef65 = t580;
    *(uint8_t*)0x7fff001fef64 = t581;
    *(uint8_t*)0x7fff001fef63 = t582;
    *(uint8_t*)0x7fff001fef62 = t583;
    *(uint8_t*)0x7fff001fef61 = t584;
    *(uint64_t*)0x7fff001fef60 = v13277;

    // 0x1815d917d: mov qword ptr [rax + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t585;
    *(uint8_t*)0x7fff001fef7e = t586;
    *(uint8_t*)0x7fff001fef7d = t587;
    *(uint8_t*)0x7fff001fef7c = t588;
    *(uint8_t*)0x7fff001fef7b = t589;
    *(uint8_t*)0x7fff001fef7a = t590;
    *(uint8_t*)0x7fff001fef79 = t591;
    *(uint64_t*)0x7fff001fef78 = v14389;

    // 0x1815d9188: mov qword ptr [rax + 0x140], rcx
    *(uint64_t*)0x7fff001fef80 = v14402;

    // 0x1815d9193: mov qword ptr [rax + 0x148], rcx
    *(uint64_t*)0x7fff001fef88 = v14415;

    // 0x1815d91a1: mov qword ptr [rax + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v14428;

    // 0x1815d91a8: mov qword ptr [rax + 0x178], rdi
    *(uint64_t*)0x7fff001fefb8 = v13816;

    // 0x1815d91b6: mov qword ptr [rax + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v14452;

    // 0x1815d91bd: mov qword ptr [rax + 0x188], r12
    *(uint64_t*)0x7fff001fefc8 = v13905;

    // 0x1815d91e4: cmp ecx, 0xb8903f
    *(bytes<0>*)<sym> = 0xff5a0f7c;

    // 0x1815d926a: mov qword ptr [rdi + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v14687;

    // 0x1815d9391: mov qword ptr [rax + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15030;

    // 0x1815d9398: mov qword ptr [rax + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14732;

    // 0x180c43ece: push rbp
    *(uint8_t*)0x7fff001fee37 = t592;
    *(uint8_t*)0x7fff001fee36 = t593;
    *(uint8_t*)0x7fff001fee35 = t594;
    *(uint8_t*)0x7fff001fee34 = t595;
    *(uint8_t*)0x7fff001fee33 = t596;
    *(uint8_t*)0x7fff001fee32 = t597;
    *(uint8_t*)0x7fff001fee31 = t598;
    *(uint64_t*)0x7fff001fee30 = v15296;

    // 0x180c43f0a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe7ccda74090d899d;

    // 0x180c43f11: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15355;

    // 0x180c43f24: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe7ccda74090d899e;

    // 0x180c43f47: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0x80;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xe0;
    *(uint8_t*)0x7fff001fecb9 = 0xc;
    *(uint64_t*)0x7fff001fecb8 = v15411;

    // 0x180c43f5f: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v15387;

    // 0x180c43f79: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf3;
    *(uint64_t*)0x7fff001fecd0 = v15469;

    // 0x180c43f90: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0xa2;
    *(uint8_t*)0x7fff001fec96 = 0x74;
    *(uint8_t*)0x7fff001fec95 = 0xe9;
    *(uint8_t*)0x7fff001fec94 = 0xde;
    *(uint8_t*)0x7fff001fec93 = 0xba;
    *(uint8_t*)0x7fff001fec92 = 0x95;
    *(uint8_t*)0x7fff001fec91 = 0x55;
    *(uint64_t*)0x7fff001fec90 = v15325;

    // 0x180c43fac: cmp rsi, 0x40
    *(bytes<0>*)<sym> = 0x6ba9555b6;

    // 0x180c43fcd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v15286;

    // 0x180c43fd8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x92;
    *(uint8_t*)0x7fff001fed75 = 0x20;
    *(uint8_t*)0x7fff001fed74 = 0x97;
    *(uint8_t*)0x7fff001fed73 = 0x4d;
    *(uint8_t*)0x7fff001fed72 = 0x30;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v15598;

    // 0x180c43fee: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t599;
    *(uint8_t*)0x7fff001fed9e = t600;
    *(uint8_t*)0x7fff001fed9d = t601;
    *(uint8_t*)0x7fff001fed9c = t602;
    *(uint8_t*)0x7fff001fed9b = t603;
    *(uint8_t*)0x7fff001fed9a = t604;
    *(uint8_t*)0x7fff001fed99 = t605;
    *(uint64_t*)0x7fff001fed98 = v15631;

    // 0x180c43ffa: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15644;

    // 0x180c44006: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15657;

    // 0x180c44012: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t606;
    *(uint8_t*)0x7fff001fed06 = t607;
    *(uint8_t*)0x7fff001fed05 = t608;
    *(uint8_t*)0x7fff001fed04 = t609;
    *(uint8_t*)0x7fff001fed03 = t610;
    *(uint8_t*)0x7fff001fed02 = t611;
    *(uint8_t*)0x7fff001fed01 = t612;
    *(uint64_t*)0x7fff001fed00 = v15670;

    // 0x180c4401e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v15683;

    // 0x180c4402a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t613;
    *(uint8_t*)0x7fff001fecf6 = t614;
    *(uint8_t*)0x7fff001fecf5 = t615;
    *(uint8_t*)0x7fff001fecf4 = t616;
    *(uint8_t*)0x7fff001fecf3 = t617;
    *(uint8_t*)0x7fff001fecf2 = t618;
    *(uint8_t*)0x7fff001fecf1 = t619;
    *(uint64_t*)0x7fff001fecf0 = v15696;

    // 0x180c44039: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t620;
    *(uint8_t*)0x7fff001fecee = t621;
    *(uint8_t*)0x7fff001feced = t622;
    *(uint8_t*)0x7fff001fecec = t623;
    *(uint8_t*)0x7fff001feceb = t624;
    *(uint8_t*)0x7fff001fecea = t625;
    *(uint8_t*)0x7fff001fece9 = t626;
    *(uint64_t*)0x7fff001fece8 = v15709;

    // 0x180c44048: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t627;
    *(uint8_t*)0x7fff001fecfe = t628;
    *(uint8_t*)0x7fff001fecfd = t629;
    *(uint8_t*)0x7fff001fecfc = t630;
    *(uint8_t*)0x7fff001fecfb = t631;
    *(uint8_t*)0x7fff001fecfa = t632;
    *(uint8_t*)0x7fff001fecf9 = t633;
    *(uint64_t*)0x7fff001fecf8 = v15722;

    // 0x180c44057: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t634;
    *(uint8_t*)0x7fff001fece6 = t635;
    *(uint8_t*)0x7fff001fece5 = t636;
    *(uint8_t*)0x7fff001fece4 = t637;
    *(uint8_t*)0x7fff001fece3 = t638;
    *(uint8_t*)0x7fff001fece2 = t639;
    *(uint8_t*)0x7fff001fece1 = t640;
    *(uint64_t*)0x7fff001fece0 = v15735;

    // 0x180c44066: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t641;
    *(uint8_t*)0x7fff001fecde = t642;
    *(uint8_t*)0x7fff001fecdd = t643;
    *(uint8_t*)0x7fff001fecdc = t644;
    *(uint8_t*)0x7fff001fecdb = t645;
    *(uint8_t*)0x7fff001fecda = t646;
    *(uint8_t*)0x7fff001fecd9 = t647;
    *(uint64_t*)0x7fff001fecd8 = v15748;

    // 0x180c44075: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15761;

    // 0x180c44084: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15774;

    // 0x180c4409b: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v15789;

    // 0x180c440aa: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15802;

    // 0x180c440b9: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15815;

    // 0x180c440c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15828;

    // 0x180c44100: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15876;

    // 0x180c44116: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15787;

    // 0x180c44121: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v15843;

    // 0x180c4413b: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180c44145: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c441cf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8d01edd8b3a52265;

    // 0x180c441e6: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v16046;

    // 0x180c44219: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v16178;

    // 0x180c4422c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2f6b530506601611;

    // 0x180c44258: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180c44281: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd9f3dad7a00d92be;

    // 0x180c4428b: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v16409;

    // 0x180c442a0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v15467;

    // 0x180c442ae: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v16450;

    // 0x180c442b8: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v16463;

    // 0x180c442eb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v16529;

    // 0x180c442fa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16553;

    // 0x180c44316: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0xc9;
    *(uint8_t*)0x7fff001fedde = 0xc4;
    *(uint8_t*)0x7fff001feddd = 0xd;
    *(uint8_t*)0x7fff001feddc = 0xa;
    *(uint8_t*)0x7fff001feddb = 0x42;
    *(uint8_t*)0x7fff001fedda = 0x5c;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v15327;

    // 0x180c44326: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xfc;
    *(uint64_t*)0x7fff001feda8 = v16618;

    // 0x180c443ce: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x3c;

    // 0x180c443f9: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0xfc;
    *(uint8_t*)0x7fff001fed56 = 0xb;
    *(uint8_t*)0x7fff001fed55 = 0x51;
    *(uint8_t*)0x7fff001fed54 = 0xee;
    *(uint8_t*)0x7fff001fed53 = 0x5c;
    *(uint8_t*)0x7fff001fed52 = 0x8a;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v16793;

    // 0x180c4444a: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x180c44475: mov dword ptr [rbx + rcx], r11d
    *(uint8_t*)0x7fff001fed63 = 0x1a;
    *(uint8_t*)0x7fff001fed62 = 0x76;
    *(uint8_t*)0x7fff001fed61 = 0xb9;
    *(uint32_t*)0x7fff001fed60 = 0x1a76b983;

    // 0x180c4449a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c444aa: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17051;

    // 0x180c44521: cmp rdx, rax
    *(bytes<0>*)<sym> = v17177;

    // 0x180c44530: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v17218;

    // 0x180c4454b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17272;

    // 0x180c44560: cmp rax, rdi
    *(bytes<0>*)<sym> = v17160;

    // 0x180c44567: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c44583: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c445a4: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v17424;

    // 0x180c445ae: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17443;

    // 0x180c445b7: cmp rdx, rsi
    *(bytes<0>*)<sym> = v17415;

    // 0x180c445bd: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17476;

    // 0x180c445c4: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c445cd: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17505;

    // 0x180c445de: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v17538;

    // 0x180c44717: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17914;

    // 0x180c44724: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v17934;

    // 0x180c44761: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = v17990;

    // 0x180c449d7: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v18740;

    // 0x180c44a2a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd430d15dff628f08;

    // 0x180c44a61: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18900;

    // 0x180c44a6f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0xe4;
    *(uint8_t*)0x7fff001fed84 = 0x68;
    *(uint8_t*)0x7fff001fed83 = 0x29;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0x79;
    *(uint64_t*)0x7fff001fed80 = v18931;

    // 0x180c44ab8: mov ecx, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x180c44aec: mov ecx, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x180c44b16: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19118;

    // 0x180c44b2d: cmp r14, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x180c44b58: mov ecx, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x180c44b75: cmp rbx, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x180c44ba0: mov ecx, r10d
    *(bytes<0>*)<sym> = t653;

    // 0x180c44bad: mov ebx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x180c44bc5: cmp r12, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x180c44bfd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19376;

    // 0x180c44c08: mov ecx, r10d
    *(bytes<0>*)<sym> = t656;

    // 0x180c44c18: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t657;
    *(uint8_t*)0x7fff001fee0e = t658;
    *(uint8_t*)0x7fff001fee0d = t659;
    *(uint8_t*)0x7fff001fee0c = t660;
    *(uint8_t*)0x7fff001fee0b = t661;
    *(uint8_t*)0x7fff001fee0a = t662;
    *(uint8_t*)0x7fff001fee09 = t663;
    *(uint64_t*)0x7fff001fee08 = v19419;

    // 0x180c44c6e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x19;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0x71;
    *(uint8_t*)0x7fff001feda4 = 0x66;
    *(uint8_t*)0x7fff001feda3 = 0x2f;
    *(uint8_t*)0x7fff001feda2 = 0x97;
    *(uint8_t*)0x7fff001feda1 = 0xde;
    *(uint64_t*)0x7fff001feda0 = v19520;

    // 0x180c44c82: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19540;

    // 0x180c44ccd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x8e;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x63;
    *(uint8_t*)0x7fff001fed94 = 0xfb;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0xe1;
    *(uint8_t*)0x7fff001fed91 = 0x94;
    *(uint64_t*)0x7fff001fed90 = v19651;

    // 0x180c44ce4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19639;

    // 0x180c44cf1: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19695;

    // 0x180c44d06: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19728;

    // 0x180c44d18: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0x8e;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0x63;
    *(uint8_t*)0x7fff001fee44 = 0xfb;
    *(uint8_t*)0x7fff001fee43 = 0x26;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x94;
    *(uint64_t*)0x7fff001fee40 = v19651;

    // 0x180c44d1b: mov qword ptr [r11 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v19750;

    // 0x180c44d1f: and r9d, esi
    *(bytes<0>*)<sym> = t664;

    // 0x180c44d43: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19826;

    // 0x180c44d4c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19844;

    // 0x180c44d56: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v19862;

    // 0x180c44d61: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19882;

    // 0x180c44dd8: mov qword ptr [r11 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v19995;

    // 0x180c44dfe: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c44e05: cmp rdi, rdx
    *(bytes<0>*)<sym> = v20053;

    // 0x180c44e40: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c44e47: cmp rsi, rcx
    *(bytes<0>*)<sym> = v20124;

    // 0x180c44e4e: mov qword ptr [r10 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v19976;

    // 0x180c44ed1: mov qword ptr [r10 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t665;
    *(uint8_t*)0x7fff001fee7e = t666;
    *(uint8_t*)0x7fff001fee7d = t667;
    *(uint8_t*)0x7fff001fee7c = t668;
    *(uint8_t*)0x7fff001fee7b = t669;
    *(uint8_t*)0x7fff001fee7a = t670;
    *(uint8_t*)0x7fff001fee79 = t671;
    *(uint64_t*)0x7fff001fee78 = v20360;

    // 0x180c44f76: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7001ff000;

    // 0x180c44fa5: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t672;
    *(uint8_t*)0x7fff001feebe = t673;
    *(uint8_t*)0x7fff001feebd = t674;
    *(uint8_t*)0x7fff001feebc = t675;
    *(uint8_t*)0x7fff001feebb = t676;
    *(uint8_t*)0x7fff001feeba = t677;
    *(uint8_t*)0x7fff001feeb9 = t678;
    *(uint64_t*)0x7fff001feeb8 = v20628;

    // 0x180c44fc1: cmp rax, rcx
    *(bytes<0>*)<sym> = v20659;

    // 0x180c4502a: and r8d, edi
    *(bytes<0>*)<sym> = t679;

    // 0x180c45046: cmp rcx, r11
    *(bytes<0>*)<sym> = t680;

    // 0x180c45049: adc esi, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x180c4504f: cmp rcx, rax
    *(bytes<0>*)<sym> = t682;

    // 0x180c45052: sbb esi, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x180c450dc: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t684;
    *(uint8_t*)0x7fff001feec6 = t685;
    *(uint8_t*)0x7fff001feec5 = t686;
    *(uint8_t*)0x7fff001feec4 = t687;
    *(uint8_t*)0x7fff001feec3 = t688;
    *(uint8_t*)0x7fff001feec2 = t689;
    *(uint8_t*)0x7fff001feec1 = t690;
    *(uint64_t*)0x7fff001feec0 = v21012;

    // 0x180c4510f: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v21143;

    // 0x180c4515d: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t691;
    *(uint8_t*)0x7fff001fef66 = t692;
    *(uint8_t*)0x7fff001fef65 = t693;
    *(uint8_t*)0x7fff001fef64 = t694;
    *(uint8_t*)0x7fff001fef63 = t695;
    *(uint8_t*)0x7fff001fef62 = t696;
    *(uint8_t*)0x7fff001fef61 = t697;
    *(uint64_t*)0x7fff001fef60 = v21242;

    // 0x180c451a0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21024;

    // 0x180c4524a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21472;

    // 0x180c45261: mov qword ptr [r14 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v21516;

    // 0x180c45268: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v21508;

    // 0x180c4531f: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21706;

    // 0x180c453f2: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v21786;

    // 0x180c45470: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v22031;

    // 0x180c45478: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v22023;

    // 0x180c454ff: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v22189;

    // 0x180c45518: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v22218;

    // 0x18040001b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x180400020;

    // 0x180400028: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x18040002d;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t705;
    *(uint8_t*)0x7fff001feff6 = t706;
    *(uint8_t*)0x7fff001feff5 = t707;
    *(uint8_t*)0x7fff001feff4 = t708;
    *(uint8_t*)0x7fff001feff3 = t709;
    *(uint8_t*)0x7fff001feff2 = t710;
    *(uint8_t*)0x7fff001feff1 = t711;
    *(uint64_t*)0x7fff001feff0 = v22445;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t712;
    *(uint8_t*)0x7fff001fefee = t713;
    *(uint8_t*)0x7fff001fefed = t714;
    *(uint8_t*)0x7fff001fefec = t715;
    *(uint8_t*)0x7fff001fefeb = t716;
    *(uint8_t*)0x7fff001fefea = t717;
    *(uint8_t*)0x7fff001fefe9 = t718;
    *(uint64_t*)0x7fff001fefe8 = v22449;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t719;
    *(uint8_t*)0x7fff001fefe6 = t720;
    *(uint8_t*)0x7fff001fefe5 = t721;
    *(uint8_t*)0x7fff001fefe4 = t722;
    *(uint8_t*)0x7fff001fefe3 = t723;
    *(uint8_t*)0x7fff001fefe2 = t724;
    *(uint8_t*)0x7fff001fefe1 = t725;
    *(uint64_t*)0x7fff001fefe0 = v22469;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v22459;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t726;
    *(uint8_t*)0x7fff001fefd6 = t727;
    *(uint8_t*)0x7fff001fefd5 = t728;
    *(uint8_t*)0x7fff001fefd4 = t729;
    *(uint8_t*)0x7fff001fefd3 = t730;
    *(uint8_t*)0x7fff001fefd2 = t731;
    *(uint8_t*)0x7fff001fefd1 = t732;
    *(uint64_t*)0x7fff001fefd0 = v22465;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v22423;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t733;
    *(uint8_t*)0x7fff001fefc6 = t734;
    *(uint8_t*)0x7fff001fefc5 = t735;
    *(uint8_t*)0x7fff001fefc4 = t736;
    *(uint8_t*)0x7fff001fefc3 = t737;
    *(uint8_t*)0x7fff001fefc2 = t738;
    *(uint8_t*)0x7fff001fefc1 = t739;
    *(uint64_t*)0x7fff001fefc0 = v22457;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xae0cea6c12c975a1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t740;
    *(uint8_t*)0xae0cea6c12c975a1 = t740;

    // 0xae0cea6c12c975a3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t741;
    *(uint8_t*)0xae0cea6c12c975a1 = t741;

    // 0xae0cea6c12c975a5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t742;
    *(uint8_t*)0xae0cea6c12c975a1 = t742;

    // 0xae0cea6c12c975a7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t743;
    *(uint8_t*)0xae0cea6c12c975a1 = t743;

    // 0xae0cea6c12c975a9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t744;
    *(uint8_t*)0xae0cea6c12c975a1 = t744;

    // 0xae0cea6c12c975ab: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t745;
    *(uint8_t*)0xae0cea6c12c975a1 = t745;

    // 0xae0cea6c12c975ad: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t746;
    *(uint8_t*)0xae0cea6c12c975a1 = t746;

    // 0xae0cea6c12c975af: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t747;
    *(uint8_t*)0xae0cea6c12c975a1 = t747;

    // 0xae0cea6c12c975b1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t748;
    *(uint8_t*)0xae0cea6c12c975a1 = t748;

    // 0xae0cea6c12c975b3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t749;
    *(uint8_t*)0xae0cea6c12c975a1 = t749;

    // 0xae0cea6c12c975b5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t750;
    *(uint8_t*)0xae0cea6c12c975a1 = t750;

    // 0xae0cea6c12c975b7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t751;
    *(uint8_t*)0xae0cea6c12c975a1 = t751;

    // 0xae0cea6c12c975b9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t752;
    *(uint8_t*)0xae0cea6c12c975a1 = t752;

    // 0xae0cea6c12c975bb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t753;
    *(uint8_t*)0xae0cea6c12c975a1 = t753;

    // 0xae0cea6c12c975bd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t754;
    *(uint8_t*)0xae0cea6c12c975a1 = t754;

    // 0xae0cea6c12c975bf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t755;
    *(uint8_t*)0xae0cea6c12c975a1 = t755;

    // 0xae0cea6c12c975c1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t756;
    *(uint8_t*)0xae0cea6c12c975a1 = t756;

    // 0xae0cea6c12c975c3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t757;
    *(uint8_t*)0xae0cea6c12c975a1 = t757;

    // 0xae0cea6c12c975c5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t758;
    *(uint8_t*)0xae0cea6c12c975a1 = t758;

    // 0xae0cea6c12c975c7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t759;
    *(uint8_t*)0xae0cea6c12c975a1 = t759;

    // 0xae0cea6c12c975c9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t760;
    *(uint8_t*)0xae0cea6c12c975a1 = t760;

    // 0xae0cea6c12c975cb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t761;
    *(uint8_t*)0xae0cea6c12c975a1 = t761;

    // 0xae0cea6c12c975cd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t762;
    *(uint8_t*)0xae0cea6c12c975a1 = t762;

    // 0xae0cea6c12c975cf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t763;
    *(uint8_t*)0xae0cea6c12c975a1 = t763;

    // 0xae0cea6c12c975d1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t764;
    *(uint8_t*)0xae0cea6c12c975a1 = t764;

    // 0xae0cea6c12c975d3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t765;
    *(uint8_t*)0xae0cea6c12c975a1 = t765;

    // 0xae0cea6c12c975d5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t766;
    *(uint8_t*)0xae0cea6c12c975a1 = t766;

    // 0xae0cea6c12c975d7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t767;
    *(uint8_t*)0xae0cea6c12c975a1 = t767;

    // 0xae0cea6c12c975d9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t768;
    *(uint8_t*)0xae0cea6c12c975a1 = t768;

    // 0xae0cea6c12c975db: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t769;
    *(uint8_t*)0xae0cea6c12c975a1 = t769;

    // 0xae0cea6c12c975dd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t770;
    *(uint8_t*)0xae0cea6c12c975a1 = t770;

    // 0xae0cea6c12c975df: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t771;
    *(uint8_t*)0xae0cea6c12c975a1 = t771;

    // 0xae0cea6c12c975e1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t772;
    *(uint8_t*)0xae0cea6c12c975a1 = t772;

    // 0xae0cea6c12c975e3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t773;
    *(uint8_t*)0xae0cea6c12c975a1 = t773;

    // 0xae0cea6c12c975e5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t774;
    *(uint8_t*)0xae0cea6c12c975a1 = t774;

    // 0xae0cea6c12c975e7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t775;
    *(uint8_t*)0xae0cea6c12c975a1 = t775;

    // 0xae0cea6c12c975e9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t776;
    *(uint8_t*)0xae0cea6c12c975a1 = t776;

    // 0xae0cea6c12c975eb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t777;
    *(uint8_t*)0xae0cea6c12c975a1 = t777;

    // 0xae0cea6c12c975ed: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t778;
    *(uint8_t*)0xae0cea6c12c975a1 = t778;

    // 0xae0cea6c12c975ef: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t779;
    *(uint8_t*)0xae0cea6c12c975a1 = t779;

    // 0xae0cea6c12c975f1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t780;
    *(uint8_t*)0xae0cea6c12c975a1 = t780;
```
