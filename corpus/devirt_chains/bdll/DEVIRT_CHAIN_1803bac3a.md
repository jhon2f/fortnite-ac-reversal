# Devirtualized pseudocode — chain bdll_1803bac3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bac3a` |
| seed | `0x33ba119680c16e0f` |
| insns_emulated | `4000` |
| expected_insns | `1716` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x115c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1596 |
| raw mem_writes | 5928 |
| stmts after lifting | 3160 |
| constant-only writes before fold | 1687 |
| constant-only writes after fold  | 1687 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 1058 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x115e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2829)
    t4 = zext<?>(v2832)
    t5 = (v2840 >> 0x1a)
    t6 = zext<?>(v2862)
    t7 = zext<?>(v2876)
    t8 = concat(0x0, ((v2900 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2908)
   t10 = (v2911 << 0x1a)
   t11 = (v2833 | v2913)
   t12 = (v2927 >> 0x34)
   t13 = concat(0x0, ((v2959 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2963)
   t15 = zext<?>(v2971)
   t16 = (v2972 << 0x34)
   t17 = (v2920 & v2987)
   t18 = (v2989 | v2980)
   t19 = (v3003 - v2996)
   t20 = (v3542 - v2996)
   t21 = (v3638 ^ v3636)
   t22 = (v3642 * v3636)
   t23 = (v3653 >> 0x3c)
   t24 = (v3679 >> 0x3e)
   t25 = zext<?>(v3690)
   t26 = (v3683 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t27 = (v3693 ^ v3649)
   t28 = (v3700 * v3636)
   t29 = (v3713 ^ v3711)
   t30 = (v3717 * v3711)
   t31 = (v3728 >> 0x3c)
   t32 = (v3737 >> 0x3e)
   t33 = zext<?>(v3748)
   t34 = (v3741 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t35 = (v3751 ^ v3724)
   t36 = (v3758 * v3711)
   t37 = (v3707 ^ v3765)
   t38 = (v3778 ^ v3769)
   t39 = (v3800 ^ v3798)
   t40 = (v3813 * v3798)
   t41 = (v3824 >> 0x3c)
   t42 = (v3833 >> 0x3e)
   t43 = zext<?>(v3848)
   t44 = (v3841 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t45 = (v3851 ^ v3820)
   t46 = (v3858 * v3798)
   t47 = (v3865 ^ v3765)
   t48 = (v3887 ^ v3880)
   t49 = (v3898 ^ v3896)
   t50 = (v3900 * v3896)
   t51 = (v3911 >> 0x3c)
   t52 = (v3920 >> 0x3e)
   t53 = zext<?>(v3931)
   t54 = (v3924 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t55 = (v3934 ^ v3907)
   t56 = (v3941 * v3896)
   t57 = (v3978 ^ v3776)
   t58 = (v3989 ^ v3982)
   t59 = concat(0x0, ((v4003 == 1) ? 0x1 : 0x0))
   t60 = (v3889 | v3780)
   t61 = (v3998 | v4445)
   t62 = concat(0x0, ((v4481 == 0) ? 0x1 : 0x0))
   t63 = concat(0x0, (((v4481 == 0) ? 0x1 : 0x0) | 0x1))
   t64 = concat(0x0, ((((v4481 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf))
   t65 = zext<?>(v4500)
   t66 = (v4510 * v4503)
   t67 = (v4503 * v4516)
   t68 = extract<127:64>((zext<?>(v4503) * 0x87528b7526c3f540))
   t69 = (v4519 | v4512)
   t70 = (v4518 + v4530)
   t71 = ((v4551 + v4523) + zext<?>(v4534))
   t72 = concat(extract<63:8>(v4376), 0x1)
   t73 = concat(extract<63:8>(v4376), 0x0)
   t74 = (v5963 * v5965)
   t75 = (v5982 * v5965)
   t76 = (v5984 - v5988)
   t77 = (v5988 + v5967)
   t78 = (v6006 + v5990)
   t79 = (v5990 + v6043)
   t80 = (v6121 - v6123)
   t81 = (v6133 - v6084)
   t82 = (v6143 + v6135)
   t83 = (v6153 + v6123)
   t84 = (v6155 + v6084)
   t85 = concat(extract<63:8>(v6182), 0x1)
   t86 = concat(extract<63:8>(v6182), v6190)
   t87 = (v6249 - v6242)
   t88 = (v6259 + v6251)
   t89 = (v6242 + v6123)
   t90 = (v6273 + v6269)
   t91 = (v6343 - v6336)
   t92 = (v6353 + v6345)
   t93 = (v6336 + v6123)
   t94 = (v6367 + v6363)
   t95 = (v6426 - v6419)
   t96 = (v6436 + v6428)
   t97 = (v6419 + v6123)
   t98 = (v6450 + v6446)
   t99 = (v6488 - v6481)
  t100 = (v6498 + v6490)
  t101 = (v6508 + v6123)
  t102 = (v6510 + v6481)
  t103 = (v6125 - v6564)
  t104 = (v6579 + v6571)
  t105 = (v6564 + v6123)
  t106 = (v6593 + v6589)
  t107 = zext<?>(v6673)
  t108 = zext<?>(v6680)
  t109 = concat(0x0, ((v6697 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6707)
  t111 = (v6710 << 0x1a)
  t112 = (v6712 | v6681)
  t113 = concat(0x0, ((v6738 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6742)
  t115 = zext<?>(v6750)
  t116 = (v6751 << 0x34)
  t117 = (v6719 & v6766)
  t118 = (v6768 | v6759)
  t119 = (v6782 - v6775)
  t120 = (v6825 - v6798)
  t121 = (v6817 + v6827)
  t122 = (v6845 + v6827)
  t123 = (v6852 - v6860)
  t124 = (v6874 + v6866)
  t125 = (v6884 - v6798)
  t126 = (v6886 - v6860)
  t127 = (v6860 + v6798)
  t128 = (v7178 + v7169)
  t129 = (v7186 - v7204)
  t130 = (v7224 + v7216)
  t131 = zext<?>(v7265)
  t132 = concat(extract<63:8>(v7266), 0x3)
  t133 = zext<?>(v7390)
  t134 = concat(extract<63:8>(v7391), (extract<7:0>((v7354 + v7263)) - 0x56))
  t135 = concat(extract<63:8>(v7393), (extract<7:0>((v7354 + v7263)) & 0x7))
  t136 = zext<?>(v7410)
  t137 = concat(extract<63:8>(v7411), 0x5)
  t138 = zext<?>(v7429)
  t139 = concat(0x0, (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v7391), ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7))
  t141 = concat(extract<63:8>(v7266), (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v7430), (extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v7483)
  t144 = concat(extract<63:8>(v7430), ((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa))
  t145 = concat(extract<63:8>(v7430), (((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)))
  t146 = zext<?>(v7502)
  t147 = concat(extract<63:8>(v7430), ((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3))
  t148 = concat(extract<63:8>(v7430), (((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)))
  t149 = concat(extract<63:8>(v7484), ((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) & 0x7))
  t150 = concat(extract<63:8>(v7503), ((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) & 0x7))
  t151 = concat(extract<63:8>(v6182), 0x0)
  t152 = concat(extract<63:8>(v7391), (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0))
  t153 = concat(0x10980d, (0xc5 + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0x10980d, ((v7577 == 1) ? 0x1 : 0x0))
  t155 = concat(0x10980d, (((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x10980d, ((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)))
  t157 = concat(extract<63:8>(v7391), (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x84c06e, (0xa + (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)))
  t159 = concat(0x84c06e, -((0xa + (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0))))
  t160 = concat(extract<63:8>(v7484), ((v7626 == 1) ? 0x1 : 0x0))
  t161 = concat(extract<63:8>(v7484), (((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)))
  t162 = concat(extract<63:8>(v7484), ((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)))
  t163 = concat(extract<63:8>(v7484), (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1))
  t164 = concat(0x84c06e, ((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)))
  t165 = concat(0x84c06e, (((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)))
  t166 = concat(0x84c06e, ((((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)) << 0x6))
  t167 = concat(extract<63:8>(v7430), ((((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)) & 0x3f))
  t168 = concat(extract<63:8>(v7430), (((((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)) & 0x3f) | ((((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)) << 0x6)))
  t169 = concat(0x9d6e8a, (0xad - (((((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)) & 0x3f) | ((((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)) << 0x6))))
  t170 = concat(0x9d6e8a, ((0xad - (((((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)) & 0x3f) | ((((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)) << 0x6))) + 0x7d))
  t171 = concat(0x9d6e00, (((((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)) & 0x3f) | ((((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)) << 0x6)))
  t172 = zext<?>(v7747)
  t173 = zext<?>(v7754)
  t174 = zext<?>(v7759)
  t175 = zext<?>(v7769)
  t176 = zext<?>(v7772)
  t177 = zext<?>(v7777)
  t178 = zext<?>(v7788)
  t179 = zext<?>(v7798)
  t180 = concat(extract<63:16>(v7799), (extract<15:0>(v7798) + zext<?>(v7808)))
  t181 = zext<?>(v7822)
  t182 = concat(extract<63:16>(v7799), ((extract<15:0>(v7798) + zext<?>(v7808)) - zext<?>(v7832)))
  t183 = zext<?>(v7846)
  t184 = zext<?>(v7854)
  t185 = zext<?>(v7871)
  t186 = zext<?>(v7876)
  t187 = zext<?>(v7894)
  t188 = zext<?>(v7905)
  t189 = (v7895 << 0x1a)
  t190 = (v7913 | v7877)
  t191 = concat(extract<63:16>(v7935), (extract<15:0>(v7935) + zext<?>(v7929)))
  t192 = (v7920 & v7945)
  t193 = zext<?>(v7955)
  t194 = (v7956 << 0x34)
  t195 = (v7947 | v7958)
  t196 = (v7972 - v7965)
  t197 = (v8003 - v7986)
  t198 = (v8007 + v7996)
  t199 = (v8025 - v7986)
  t200 = (v7986 + v8035)
  t201 = (v8015 - v8035)
  t202 = (v8068 + v8060)
  t203 = zext<?>(v8078)
  t204 = zext<?>(v8081)
  t205 = zext<?>(v8093)
  t206 = concat(extract<63:16>(v8094), (extract<15:0>(v8093) + zext<?>(v8103)))
  t207 = zext<?>(v8117)
  t208 = zext<?>(v8125)
  t209 = (v8146 - v8023)
  t210 = (v8148 + v8139)
  t211 = (v8164 + v8156)
  t212 = (v8187 ^ v8185)
  t213 = (v8189 * v8185)
  t214 = (v8200 >> 0x3c)
  t215 = concat(extract<63:8>(v7430), 0x3e)
  t216 = zext<?>(v8213)
  t217 = (v8209 >> 0x3e)
  t218 = zext<?>(v8223)
  t219 = (v8216 >> (zext<64>(extract<7:0>(v8202)) & 0x3f))
  t220 = (v8226 ^ v8196)
  t221 = (v8254 * v8185)
  t222 = (v8267 ^ v8265)
  t223 = (v8269 * v8265)
  t224 = (v8280 >> 0x3c)
  t225 = zext<?>(v8291)
  t226 = (v8289 >> 0x3e)
  t227 = zext<?>(v8301)
  t228 = (v8294 >> (zext<64>(extract<7:0>(v8282)) & 0x3f))
  t229 = (v8304 ^ v8276)
  t230 = (v8311 * v8265)
  t231 = (v8318 ^ v8261)
  t232 = (v8329 ^ v8322)
  t233 = (v8340 ^ v8338)
  t234 = (v8342 * v8338)
  t235 = (v8353 >> 0x3c)
  t236 = zext<?>(v8364)
  t237 = (v8362 >> 0x3e)
  t238 = zext<?>(v8374)
  t239 = (v8367 >> (zext<64>(extract<7:0>(v8355)) & 0x3f))
  t240 = (v8377 ^ v8349)
  t241 = (v8384 * v8338)
  t242 = (v8391 ^ v8261)
  t243 = (v8402 ^ v8395)
  t244 = zext<?>(v8431)
  t245 = zext<?>(v8440)
  t246 = (v8404 | v8331)
  t247 = concat(0x0, ((v8479 == 1) ? 0x1 : 0x0))
  t248 = (v7755 ^ v8494)
  t249 = (v8496 * v8494)
  t250 = (v8507 >> 0x3c)
  t251 = zext<?>(v8518)
  t252 = (v8516 >> 0x3e)
  t253 = zext<?>(v8528)
  t254 = (v8521 >> (zext<64>(extract<7:0>(v8509)) & 0x3f))
  t255 = (v8531 ^ v8503)
  t256 = (v8538 * v8494)
  t257 = (v8545 ^ v8261)
  t258 = (v8556 ^ v8549)
  t259 = concat(0x0, ((v8570 == 1) ? 0x1 : 0x0))
  t260 = (v8589 ^ v8585)
  t261 = (v8591 * v8585)
  t262 = (v8602 >> 0x3c)
  t263 = zext<?>(v8613)
  t264 = (v8611 >> 0x3e)
  t265 = zext<?>(v8623)
  t266 = (v8616 >> (zext<64>(extract<7:0>(v8604)) & 0x3f))
  t267 = zext<?>(v8633)
  t268 = (v8643 ^ v8641)
  t269 = (v8645 * v8641)
  t270 = (v8656 >> 0x3c)
  t271 = zext<?>(v8667)
  t272 = (v8665 >> 0x3e)
  t273 = zext<?>(v8677)
  t274 = (v8670 >> (zext<64>(extract<7:0>(v8658)) & 0x3f))
  t275 = (v8626 ^ v8598)
  t276 = (v8687 * v8585)
  t277 = (v8680 ^ v8652)
  t278 = (v8698 * v8641)
  t279 = (v8705 ^ v8694)
  t280 = (v8718 ^ v8716)
  t281 = (v8720 * v8716)
  t282 = (v8731 >> 0x3c)
  t283 = zext<?>(v8742)
  t284 = (v8740 >> 0x3e)
  t285 = zext<?>(v8752)
  t286 = (v8745 >> (zext<64>(extract<7:0>(v8733)) & 0x3f))
  t287 = (v8762 ^ v8709)
  t288 = (v8755 ^ v8727)
  t289 = (v8771 * v8716)
  t290 = (v8778 ^ v8694)
  t291 = (v8789 ^ v8782)
  t292 = (v8791 | v8764)
  t293 = concat(0x0, ((v8810 == 1) ? 0x1 : 0x0))
  t294 = (v8587 ^ v8825)
  t295 = (v8827 * v8825)
  t296 = (v8838 >> 0x3c)
  t297 = zext<?>(v8849)
  t298 = (v8847 >> 0x3e)
  t299 = zext<?>(v8859)
  t300 = (v8852 >> (zext<64>(extract<7:0>(v8840)) & 0x3f))
  t301 = (v8862 ^ v8834)
  t302 = (v8893 * v8825)
  t303 = (v8900 ^ v8694)
  t304 = (v8911 ^ v8904)
  t305 = concat(0x0, ((v8925 == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v8940)
  t307 = (v9013 | v8634)
  t308 = (v9184 * v9020)
  t309 = (v9192 + v4593)
  t310 = (v9217 * v9215)
  t311 = (v9223 + v9219)
  t312 = (v9196 + v9246)
  t313 = (v9219 - v9246)
  t314 = (v9444 + v9434)
  t315 = (v9491 + v9472)
  t316 = concat(0x0, ((v9515 == 1) ? 0x1 : 0x0))
  t317 = (v9539 ^ v9537)
  t318 = (v9541 * v9537)
  t319 = (v9552 >> 0x3c)
  t320 = concat(extract<63:8>(v9548), 0xbe)
  t321 = (v9561 >> 0x3e)
  t322 = zext<?>(v9574)
  t323 = (v9567 >> (zext<64>(extract<7:0>(v9554)) & 0x3f))
  t324 = (v9577 ^ v9563)
  t325 = (v9584 * v9537)
  t326 = (v9591 ^ v3765)
  t327 = (v9472 + v9595)
  t328 = concat(extract<63:8>(v9575), 0xfa)
  t329 = (v9667 + v9615)
  t330 = (v9688 + v9472)
  t331 = (v9727 + v9719)
  t332 = (v9826 + v9818)
  t333 = -(v9872)
  t334 = (v9970 - v9968)
  t335 = (v9986 * v9988)
  t336 = (v9990 - v9968)
  t337 = (v10010 + v10002)
  t338 = (v10071 * v10069)
  t339 = (v10073 + v10077)
  t340 = (v10079 * v9020)
  t341 = (v10111 - v10087)
  t342 = (v10121 + v10087)
  t343 = (v10062 + v9988)
  t344 = (v10141 + v10133)
  t345 = -(v10151)
  t346 = (v10161 - v10069)
  t347 = (v10143 + v10163)
  t348 = (v10179 * v9988)
  t349 = (v10181 + v10163)
  t350 = (v10216 + v10208)
  t351 = (v10249 + v10077)
  t352 = (v10265 * v10069)
  t353 = (v10125 + v10069)
  t354 = (v10267 + v10257)
  t355 = (v10323 + v10315)
  t356 = (v10415 * v10417)
  t357 = (v10423 * v10417)
  t358 = (v10495 * v9020)
  t359 = (v10419 + v10503)
  t360 = (v10425 - v10503)
  t361 = (v10696 * v2805)
  t362 = (v10702 + v10651)
  t363 = (v10704 - v10692)
  t364 = (v10698 + v10651)
  t365 = (v10724 - v10692)
  t366 = (v10750 + v10740)
  t367 = (v10507 + v10692)
  t368 = (v10760 - v10692)
  t369 = (v10882 | v8474)
  t370 = concat(0x0, ((v10889 == 0) ? 0x1 : 0x0))
  t371 = (v10893 | v8805)
  t372 = concat(0x0, ((v10900 == 0) ? 0x1 : 0x0))
  t373 = zext<?>(v11010)
  t374 = zext<?>(v11013)
  t375 = (v11023 | v11014)
  t376 = (v11147 + v9595)
  t377 = (v11157 * v9020)
  t378 = (v11149 + v11159)
  t379 = (v11177 - v11175)
  t380 = (v11193 + v11185)
  t381 = (v11203 * v9020)
  t382 = (v11205 + v11175)
  t383 = (v11225 + v11217)
  t384 = (v11296 * v9020)
  t385 = (v11304 + v4619)
  t386 = (v9020 * v11316)
  t387 = (v11322 + v11318)
  t388 = (v11318 - v11332)
  t389 = (v11344 + v11336)
  t390 = (v11366 + v11358)
  t391 = (v11388 + v11380)
  t392 = (v11410 + v11402)
  t393 = (v11432 + v11424)
  t394 = (v11332 + v11308)
  t395 = (v11494 + v11486)
  t396 = (v11496 + v9851)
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
  t481 = extract<31:0>(v2805)
  t482 = (v2809 & 0x3ffffff)
  t483 = extract<31:24>(v2812)
  t484 = extract<23:16>(v2812)
  t485 = extract<15:8>(v2812)
  t486 = extract<31:0>((v2805 + v2827))
  t487 = (v2829 & 0x3ffffff)
  t488 = extract<63:56>(v2805)
  t489 = extract<55:48>(v2805)
  t490 = extract<47:40>(v2805)
  t491 = extract<39:32>(v2805)
  t492 = extract<31:24>(v2805)
  t493 = extract<23:16>(v2805)
  t494 = extract<15:8>(v2805)
  t495 = extract<31:0>(v2855)
  t496 = extract<63:56>(v2855)
  t497 = extract<55:48>(v2855)
  t498 = extract<47:40>(v2855)
  t499 = extract<39:32>(v2855)
  t500 = extract<31:24>(v2855)
  t501 = extract<23:16>(v2855)
  t502 = extract<15:8>(v2855)
  t503 = (v2862 & 0x3ffffff)
  t504 = extract<31:24>(v2876)
  t505 = extract<23:16>(v2876)
  t506 = extract<15:8>(v2876)
  t507 = (v2832 - 0x127c)
  t508 = extract<31:0>((v2906 + v2855))
  t509 = extract<63:56>(v2929)
  t510 = extract<55:48>(v2929)
  t511 = extract<47:40>(v2929)
  t512 = extract<39:32>(v2929)
  t513 = extract<31:24>(v2929)
  t514 = extract<23:16>(v2929)
  t515 = extract<15:8>(v2929)
  t516 = (v2908 & 0x3ffffff)
  t517 = (extract<31:0>(v2961) & extract<31:0>(v2906))
  t518 = (v2963 + extract<31:0>(v2929))
  t519 = extract<63:56>(v3005)
  t520 = extract<55:48>(v3005)
  t521 = extract<47:40>(v3005)
  t522 = extract<39:32>(v3005)
  t523 = extract<31:24>(v3005)
  t524 = extract<23:16>(v3005)
  t525 = extract<15:8>(v3005)
  t526 = extract<63:56>(v3560)
  t527 = extract<55:48>(v3560)
  t528 = extract<47:40>(v3560)
  t529 = extract<39:32>(v3560)
  t530 = extract<31:24>(v3560)
  t531 = extract<23:16>(v3560)
  t532 = extract<15:8>(v3560)
  t533 = extract<31:0>(v3655)
  t534 = extract<31:0>(v3730)
  t535 = extract<63:56>(v3780)
  t536 = extract<55:48>(v3780)
  t537 = extract<47:40>(v3780)
  t538 = extract<39:32>(v3780)
  t539 = extract<31:24>(v3780)
  t540 = extract<23:16>(v3780)
  t541 = extract<15:8>(v3780)
  t542 = extract<63:56>(v3715)
  t543 = extract<55:48>(v3715)
  t544 = extract<47:40>(v3715)
  t545 = extract<39:32>(v3715)
  t546 = extract<31:24>(v3715)
  t547 = extract<23:16>(v3715)
  t548 = extract<15:8>(v3715)
  t549 = extract<31:0>(v3826)
  t550 = extract<63:56>(v3765)
  t551 = extract<55:48>(v3765)
  t552 = extract<47:40>(v3765)
  t553 = extract<39:32>(v3765)
  t554 = extract<31:24>(v3765)
  t555 = extract<23:16>(v3765)
  t556 = extract<15:8>(v3765)
  t557 = extract<31:0>(v3913)
  t558 = extract<63:56>(v4376)
  t559 = extract<55:48>(v4376)
  t560 = extract<47:40>(v4376)
  t561 = extract<39:32>(v4376)
  t562 = extract<31:24>(v4376)
  t563 = extract<23:16>(v4376)
  t564 = extract<15:8>(v4376)
  t565 = extract<63:56>(v4445)
  t566 = extract<55:48>(v4445)
  t567 = extract<47:40>(v4445)
  t568 = extract<39:32>(v4445)
  t569 = extract<31:24>(v4445)
  t570 = extract<23:16>(v4445)
  t571 = extract<15:8>(v4445)
  t572 = ((((v4481 == 0) ? 0x1 : 0x0) | 0x1) & 0xaf)
  t573 = zext<?>(v4499)
  t574 = extract<63:56>(v4532)
  t575 = extract<55:48>(v4532)
  t576 = extract<47:40>(v4532)
  t577 = extract<39:32>(v4532)
  t578 = extract<31:24>(v4532)
  t579 = extract<23:16>(v4532)
  t580 = extract<15:8>(v4532)
  t581 = extract<63:56>(v4553)
  t582 = extract<55:48>(v4553)
  t583 = extract<47:40>(v4553)
  t584 = extract<39:32>(v4553)
  t585 = extract<31:24>(v4553)
  t586 = extract<23:16>(v4553)
  t587 = extract<15:8>(v4553)
  t588 = extract<63:56>(v4606)
  t589 = extract<55:48>(v4606)
  t590 = extract<47:40>(v4606)
  t591 = extract<39:32>(v4606)
  t592 = extract<31:24>(v4606)
  t593 = extract<23:16>(v4606)
  t594 = extract<15:8>(v4606)
  t595 = extract<63:56>(v4632)
  t596 = extract<55:48>(v4632)
  t597 = extract<47:40>(v4632)
  t598 = extract<39:32>(v4632)
  t599 = extract<31:24>(v4632)
  t600 = extract<23:16>(v4632)
  t601 = extract<15:8>(v4632)
  t602 = extract<63:56>(v4645)
  t603 = extract<55:48>(v4645)
  t604 = extract<47:40>(v4645)
  t605 = extract<39:32>(v4645)
  t606 = extract<31:24>(v4645)
  t607 = extract<23:16>(v4645)
  t608 = extract<15:8>(v4645)
  t609 = extract<63:56>(v4671)
  t610 = extract<55:48>(v4671)
  t611 = extract<47:40>(v4671)
  t612 = extract<39:32>(v4671)
  t613 = extract<31:24>(v4671)
  t614 = extract<23:16>(v4671)
  t615 = extract<15:8>(v4671)
  t616 = extract<63:56>(v5967)
  t617 = extract<55:48>(v5967)
  t618 = extract<47:40>(v5967)
  t619 = extract<39:32>(v5967)
  t620 = extract<31:24>(v5967)
  t621 = extract<23:16>(v5967)
  t622 = extract<15:8>(v5967)
  t623 = extract<63:56>(v6022)
  t624 = extract<55:48>(v6022)
  t625 = extract<47:40>(v6022)
  t626 = extract<39:32>(v6022)
  t627 = extract<31:24>(v6022)
  t628 = extract<23:16>(v6022)
  t629 = extract<15:8>(v6022)
  t630 = extract<63:56>(v6063)
  t631 = extract<55:48>(v6063)
  t632 = extract<47:40>(v6063)
  t633 = extract<39:32>(v6063)
  t634 = extract<31:24>(v6063)
  t635 = extract<23:16>(v6063)
  t636 = extract<15:8>(v6063)
  t637 = extract<63:56>(v6163)
  t638 = extract<55:48>(v6163)
  t639 = extract<47:40>(v6163)
  t640 = extract<39:32>(v6163)
  t641 = extract<31:24>(v6163)
  t642 = extract<23:16>(v6163)
  t643 = extract<15:8>(v6163)
  t644 = extract<63:56>(v6182)
  t645 = extract<55:48>(v6182)
  t646 = extract<47:40>(v6182)
  t647 = extract<39:32>(v6182)
  t648 = extract<31:24>(v6182)
  t649 = extract<23:16>(v6182)
  t650 = extract<15:8>(v6182)
  t651 = extract<63:56>(v6518)
  t652 = extract<55:48>(v6518)
  t653 = extract<47:40>(v6518)
  t654 = extract<39:32>(v6518)
  t655 = extract<31:24>(v6518)
  t656 = extract<23:16>(v6518)
  t657 = extract<15:8>(v6518)
  t658 = extract<63:56>(v6549)
  t659 = extract<55:48>(v6549)
  t660 = extract<47:40>(v6549)
  t661 = extract<39:32>(v6549)
  t662 = extract<31:24>(v6549)
  t663 = extract<23:16>(v6549)
  t664 = extract<15:8>(v6549)
  t665 = extract<31:0>((v6123 + v6671))
  t666 = (v6673 & 0x3ffffff)
  t667 = (v6680 - 0x1270)
  t668 = extract<31:0>((v6703 + v6705))
  t669 = (v6707 & 0x3ffffff)
  t670 = (extract<31:0>(v6740) & extract<31:0>(v6703))
  t671 = (v6742 + extract<31:0>(v2929))
  t672 = extract<31:0>(v7263)
  t673 = extract<31:0>((v7354 + v7263))
  t674 = extract<31:0>((v7422 + v7413))
  t675 = (0x3 - (extract<7:0>((v7354 + v7263)) & 0x7))
  t676 = (((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7) - (extract<7:0>((v7354 + v7263)) & 0x7))
  t677 = extract<31:0>(v7475)
  t678 = extract<31:0>(v7494)
  t679 = (0x5 - ((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) & 0x7))
  t680 = ((0xc5 + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) & 0x7)
  t681 = (((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) & 0x7))
  t682 = (-((0xa + (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0))) & 0x7)
  t683 = (((((((extract<7:0>((v7422 + v7413)) + (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) - 0xa) - (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v7354 + v7263)) - 0x56) & 0x7)) & 0x3f) | ((((((v7577 == 1) ? 0x1 : 0x0) & (((~(v7450) & ~(v7454)) == 1) ? 0x1 : 0x0)) | (((~(v7556) & ~(v7560)) == 1) ? 0x1 : 0x0)) - (((((v7626 == 1) ? 0x1 : 0x0) & (((~(v7467) & ~(v7471)) == 1) ? 0x1 : 0x0)) | (((~(v7597) & ~(v7601)) == 1) ? 0x1 : 0x0)) + 0x1)) << 0x6))
  t684 = zext<?>(v7746)
  t685 = concat(v6665, v6666, v6667, v7739)
  t686 = (v7754 & v7747)
  t687 = extract<31:0>((v7760 * 0x2))
  t688 = extract<31:0>((v7755 + v7748))
  t689 = (v7772 - v7769)
  t690 = (v7772 & 0x7ffff)
  t691 = (v7754 >> 0x13)
  t692 = (v7788 - v7747)
  t693 = (v7777 & 0x7ffff)
  t694 = (v7788 - v7822)
  t695 = (extract<31:0>(v7838) << 0x13)
  t696 = (v7846 | v7822)
  t697 = extract<31:24>(v7854)
  t698 = extract<23:16>(v7854)
  t699 = extract<15:8>(v7854)
  t700 = extract<31:0>((0x1278 + v7869))
  t701 = (v7871 & 0x3ffffff)
  t702 = (v7876 - v2812)
  t703 = (extract<31:0>(v7892) + zext<?>(v7886))
  t704 = (v7894 & 0x3ffffff)
  t705 = (v7905 - v2876)
  t706 = (extract<15:0>(v7935) + zext<?>(v7929))
  t707 = zext<?>(v7954)
  t708 = extract<63:56>(v8041)
  t709 = extract<55:48>(v8041)
  t710 = extract<47:40>(v8041)
  t711 = extract<39:32>(v8041)
  t712 = extract<31:24>(v8041)
  t713 = extract<23:16>(v8041)
  t714 = extract<15:8>(v8041)
  t715 = extract<31:0>((0x1 + v8039))
  t716 = (v8078 & 0x7ffff)
  t717 = (v7854 >> 0x13)
  t718 = (v8081 - 0x1)
  t719 = (extract<31:0>(v8109) << 0x13)
  t720 = (v8117 | v8081)
  t721 = extract<31:0>(v8211)
  t722 = extract<31:0>(v8202)
  t723 = extract<31:0>(v8282)
  t724 = extract<31:0>(v8355)
  t725 = extract<63:56>(v8133)
  t726 = extract<55:48>(v8133)
  t727 = extract<47:40>(v8133)
  t728 = extract<39:32>(v8133)
  t729 = extract<31:24>(v8125)
  t730 = extract<23:16>(v8125)
  t731 = extract<15:8>(v8125)
  t732 = (0x932f49a4 - v8125)
  t733 = (v8431 + 0x83711c76)
  t734 = extract<63:56>(v8474)
  t735 = extract<55:48>(v8474)
  t736 = extract<47:40>(v8474)
  t737 = extract<39:32>(v8474)
  t738 = extract<31:24>(v8474)
  t739 = extract<23:16>(v8474)
  t740 = extract<15:8>(v8474)
  t741 = extract<31:0>(v8509)
  t742 = extract<63:56>(v8565)
  t743 = extract<55:48>(v8565)
  t744 = extract<47:40>(v8565)
  t745 = extract<39:32>(v8565)
  t746 = extract<31:24>(v8565)
  t747 = extract<23:16>(v8565)
  t748 = extract<15:8>(v8565)
  t749 = extract<31:0>(v8604)
  t750 = (extract<31:0>(v8583) & extract<31:0>(v8492))
  t751 = extract<31:0>(v8658)
  t752 = extract<31:0>(v8733)
  t753 = extract<63:56>(v8805)
  t754 = extract<55:48>(v8805)
  t755 = extract<47:40>(v8805)
  t756 = extract<39:32>(v8805)
  t757 = extract<31:24>(v8805)
  t758 = extract<23:16>(v8805)
  t759 = extract<15:8>(v8805)
  t760 = extract<31:0>(v8840)
  t761 = extract<63:56>(v8920)
  t762 = extract<55:48>(v8920)
  t763 = extract<47:40>(v8920)
  t764 = extract<39:32>(v8920)
  t765 = extract<31:24>(v8920)
  t766 = extract<23:16>(v8920)
  t767 = extract<15:8>(v8920)
  t768 = (extract<31:0>(v8938) & extract<31:0>(v8823))
  t769 = extract<31:0>(v9554)
  t770 = extract<63:56>(v9595)
  t771 = extract<55:48>(v9595)
  t772 = extract<47:40>(v9595)
  t773 = extract<39:32>(v9595)
  t774 = extract<31:24>(v9595)
  t775 = extract<23:16>(v9595)
  t776 = extract<15:8>(v9595)
  t777 = extract<63:56>(v9851)
  t778 = extract<55:48>(v9851)
  t779 = extract<47:40>(v9851)
  t780 = extract<39:32>(v9851)
  t781 = extract<31:24>(v9851)
  t782 = extract<23:16>(v9851)
  t783 = extract<15:8>(v9851)
  t784 = extract<63:56>(v10337)
  t785 = extract<55:48>(v10337)
  t786 = extract<47:40>(v10337)
  t787 = extract<39:32>(v10337)
  t788 = extract<31:24>(v10337)
  t789 = extract<23:16>(v10337)
  t790 = extract<15:8>(v10337)
  t791 = extract<63:56>(v10904)
  t792 = extract<55:48>(v10904)
  t793 = extract<47:40>(v10904)
  t794 = extract<39:32>(v10904)
  t795 = extract<31:24>(v10904)
  t796 = extract<23:16>(v10904)
  t797 = extract<15:8>(v10904)
  t798 = extract<63:56>(v9960)
  t799 = extract<55:48>(v9960)
  t800 = extract<47:40>(v9960)
  t801 = extract<39:32>(v9960)
  t802 = extract<31:24>(v9960)
  t803 = extract<23:16>(v9960)
  t804 = extract<15:8>(v9960)
  t805 = extract<63:56>(v10052)
  t806 = extract<55:48>(v10052)
  t807 = extract<47:40>(v10052)
  t808 = extract<39:32>(v10052)
  t809 = extract<31:24>(v10052)
  t810 = extract<23:16>(v10052)
  t811 = extract<15:8>(v10052)
  t812 = extract<63:56>(v10939)
  t813 = extract<55:48>(v10939)
  t814 = extract<47:40>(v10939)
  t815 = extract<39:32>(v10939)
  t816 = extract<31:24>(v10939)
  t817 = extract<23:16>(v10939)
  t818 = extract<15:8>(v10939)
  t819 = extract<63:56>(v10826)
  t820 = extract<55:48>(v10826)
  t821 = extract<47:40>(v10826)
  t822 = extract<39:32>(v10826)
  t823 = extract<31:24>(v10826)
  t824 = extract<23:16>(v10826)
  t825 = extract<15:8>(v10826)
  t826 = ((v10900 == 0) ? 0x1 : 0x0)
  t827 = zext<?>(v11009)
  t828 = (v11010 & extract<31:0>(v10891))
  t829 = extract<63:56>(v11239)
  t830 = extract<55:48>(v11239)
  t831 = extract<47:40>(v11239)
  t832 = extract<39:32>(v11239)
  t833 = extract<31:24>(v11239)
  t834 = extract<23:16>(v11239)
  t835 = extract<15:8>(v11239)
  t836 = extract<7:0>(v11592)
  t837 = (0x2 * extract<7:0>(v11592))
  t838 = (0x3 * extract<7:0>(v11592))
  t839 = (0x4 * extract<7:0>(v11592))
  t840 = (0x5 * extract<7:0>(v11592))
  t841 = (0x6 * extract<7:0>(v11592))
  t842 = (0x7 * extract<7:0>(v11592))
  t843 = (0x8 * extract<7:0>(v11592))
  t844 = (0x9 * extract<7:0>(v11592))
  t845 = (0xa * extract<7:0>(v11592))
  t846 = (0xb * extract<7:0>(v11592))
  t847 = (0xc * extract<7:0>(v11592))
  t848 = (0xd * extract<7:0>(v11592))
  t849 = (0xe * extract<7:0>(v11592))
  t850 = (0xf * extract<7:0>(v11592))
  t851 = (0x10 * extract<7:0>(v11592))
  t852 = (0x11 * extract<7:0>(v11592))
  t853 = (0x12 * extract<7:0>(v11592))
  t854 = (0x13 * extract<7:0>(v11592))
  t855 = (0x14 * extract<7:0>(v11592))
  t856 = (0x15 * extract<7:0>(v11592))
  t857 = (0x16 * extract<7:0>(v11592))
  t858 = (0x17 * extract<7:0>(v11592))
  t859 = (0x18 * extract<7:0>(v11592))
  t860 = (0x19 * extract<7:0>(v11592))
  t861 = (0x1a * extract<7:0>(v11592))
  t862 = (0x1b * extract<7:0>(v11592))
  t863 = (0x1c * extract<7:0>(v11592))
  t864 = (0x1d * extract<7:0>(v11592))
  t865 = (0x1e * extract<7:0>(v11592))
  t866 = (0x1f * extract<7:0>(v11592))
  t867 = (0x20 * extract<7:0>(v11592))
  t868 = (0x21 * extract<7:0>(v11592))
  t869 = (0x22 * extract<7:0>(v11592))
  t870 = (0x23 * extract<7:0>(v11592))
  t871 = (0x24 * extract<7:0>(v11592))
  t872 = (0x25 * extract<7:0>(v11592))
  t873 = (0x26 * extract<7:0>(v11592))
  t874 = (0x27 * extract<7:0>(v11592))
  t875 = (0x28 * extract<7:0>(v11592))
  t876 = (0x29 * extract<7:0>(v11592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18009a7b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18060ea98: mov rbp, rsp
    rbp = v2770;

    // 0x18060eaa2: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x18060eab1: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18060eabe: mov eax, ecx
    rax = t1;

    // 0x18060eac0: and eax, edx
    rax = t2;

    // 0x18060eacd: lea r13d, [rcx + rax]
    r13 = t3;

    // 0x18060ead1: and r13d, edx
    r13 = t4;

    // 0x18060ead4: mov rsi, rcx
    rsi = v2805;

    // 0x18060ead7: mov rdi, rcx
    rdi = v2805;

    // 0x18060eade: shr rsi, 0x1a
    rsi = t5;

    // 0x18060eae2: mov ecx, esi
    rcx = t6;

    // 0x18060eae8: and ecx, edx
    rcx = t7;

    // 0x18060eaf5: setb cl
    rcx = t8;

    // 0x18060eaf8: lea eax, [rcx + rsi]
    rax = t9;

    // 0x18060eafb: mov rsi, rax
    rsi = v2909;

    // 0x18060eafe: shl rsi, 0x1a
    rsi = t10;

    // 0x18060eb02: or r13, rsi
    r13 = t11;

    // 0x18060eb05: mov rdx, rdi
    rdx = v2842;

    // 0x18060eb08: shr rdx, 0x34
    rdx = t12;

    // 0x18060eb17: sete sil
    rsi = t13;

    // 0x18060eb1b: and esi, ecx
    rsi = t14;

    // 0x18060eb1d: add esi, edx
    rsi = t15;

    // 0x18060eb1f: shl rsi, 0x34
    rsi = t16;

    // 0x18060eb2d: and r13, rax
    r13 = t17;

    // 0x18060eb30: or r13, rsi
    r13 = t18;

    // 0x18060eb37: sub rax, r13
    rax = t19;

    // 0x18060eb6e: mov rax, rdi
    rax = v3026;

    // 0x18060eb91: mov r9, r11
    r9 = v3125;

    // 0x18060eb94: xor r9, r8
    r9 = v3127;

    // 0x18060eb9b: mov rax, r9
    rax = v3138;

    // 0x18060eba2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18060ebb2: mov r15, r9
    r15 = v3138;

    // 0x18060ebd3: mov r12, r11
    r12 = v3125;

    // 0x18060ebd6: xor r12, rbx
    r12 = v3197;

    // 0x18060ebdd: mov rax, r12
    rax = v3219;

    // 0x18060ebe4: mov r14, r12
    r14 = v3219;

    // 0x18060ebf1: xor r15, r9
    r15 = v3138;

    // 0x18060ebf8: xor r14, r12
    r14 = v3219;

    // 0x18060ec0c: mov r12, r11
    r12 = v3125;

    // 0x18060ec0f: xor r12, rbx
    r12 = v3281;

    // 0x18060ec16: mov rax, r12
    rax = v3292;

    // 0x18060ec1d: mov r8, r12
    r8 = v3292;

    // 0x18060ec3d: xor r8, r12
    r8 = v3292;

    // 0x18060ec51: xor r11, r15
    r11 = v3356;

    // 0x18060ec58: mov rax, r11
    rax = v3365;

    // 0x18060ec5f: mov rbx, r11
    rbx = v3365;

    // 0x18060ec7c: xor rbx, r11
    rbx = v3365;

    // 0x18060ecaf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3005;

    // 0x18060ecd8: sub rax, r13
    rax = t20;

    // 0x18060ecdb: sub rax, rdx
    rax = v3544;

    // 0x18060ecde: imul rax, rcx
    rax = v3552;

    // 0x18060ed14: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x18060ed1b: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x18060ed29: mov r9, rax
    r9 = v3634;

    // 0x18060ed2c: mov r10, rax
    r10 = v3634;

    // 0x18060ed2f: xor r9, r8
    r9 = t21;

    // 0x18060ed32: imul r9, r8
    r9 = t22;

    // 0x18060ed36: mov rax, r9
    rax = v3649;

    // 0x18060ed39: shr rax, 0x3c
    rax = t23;

    // 0x18060ed45: mov rdi, r9
    rdi = v3649;

    // 0x18060ed4a: shr rdi, cl
    rdi = t24;

    // 0x18060ed4d: mov ecx, eax
    rcx = t25;

    // 0x18060ed4f: shr rdi, cl
    rdi = t26;

    // 0x18060ed52: xor rdi, r9
    rdi = t27;

    // 0x18060ed55: imul rdi, r8
    rdi = t28;

    // 0x18060ed63: mov r9, r10
    r9 = v3640;

    // 0x18060ed66: mov r11, r10
    r11 = v3640;

    // 0x18060ed69: xor r9, r8
    r9 = t29;

    // 0x18060ed6c: imul r9, r8
    r9 = t30;

    // 0x18060ed70: mov rax, r9
    rax = v3724;

    // 0x18060ed73: shr rax, 0x3c
    rax = t31;

    // 0x18060ed77: mov r10, r9
    r10 = v3724;

    // 0x18060ed7c: shr r10, cl
    r10 = t32;

    // 0x18060ed7f: mov ecx, eax
    rcx = t33;

    // 0x18060ed81: shr r10, cl
    r10 = t34;

    // 0x18060ed84: xor r10, r9
    r10 = t35;

    // 0x18060ed87: imul r10, r8
    r10 = t36;

    // 0x18060ed8b: xor rdi, r10
    rdi = t37;

    // 0x18060ed8e: mov r15, r10
    r15 = v3765;

    // 0x18060ed9b: xor rax, rdi
    rax = t38;

    // 0x18060edac: mov r8, r11
    r8 = v3715;

    // 0x18060edb6: xor r8, rdi
    r8 = t39;

    // 0x18060edb9: imul r8, rdi
    r8 = t40;

    // 0x18060edbd: mov rax, r8
    rax = v3820;

    // 0x18060edc0: shr rax, 0x3c
    rax = t41;

    // 0x18060edc4: mov r9, r8
    r9 = v3820;

    // 0x18060edcf: shr r9, cl
    r9 = t42;

    // 0x18060edd2: mov ecx, eax
    rcx = t43;

    // 0x18060edd4: shr r9, cl
    r9 = t44;

    // 0x18060edd7: xor r9, r8
    r9 = t45;

    // 0x18060edda: imul r9, rdi
    r9 = t46;

    // 0x18060ede5: xor r9, r10
    r9 = t47;

    // 0x18060edf2: xor r14, r9
    r14 = t48;

    // 0x18060edff: mov r8, r11
    r8 = v3715;

    // 0x18060ee02: xor r8, rdi
    r8 = t49;

    // 0x18060ee05: imul r8, rdi
    r8 = t50;

    // 0x18060ee09: mov rax, r8
    rax = v3907;

    // 0x18060ee0c: shr rax, 0x3c
    rax = t51;

    // 0x18060ee10: mov r9, r8
    r9 = v3907;

    // 0x18060ee15: shr r9, cl
    r9 = t52;

    // 0x18060ee18: mov ecx, eax
    rcx = t53;

    // 0x18060ee1a: shr r9, cl
    r9 = t54;

    // 0x18060ee1d: xor r9, r8
    r9 = t55;

    // 0x18060ee2a: mov r10, rsi
    r10 = v3151;

    // 0x18060ee3e: imul r9, rdi
    r9 = t56;

    // 0x18060ee42: xor r9, r15
    r9 = t57;

    // 0x18060ee51: xor r15, r9
    r15 = t58;

    // 0x18060ee54: sete al
    rax = t59;

    // 0x18060ee68: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x18060ee6f: mov r8, r12
    r8 = v4020;

    // 0x18060ee72: xor r8, rdi
    r8 = v4018;

    // 0x18060ee79: mov rax, r8
    rax = v4031;

    // 0x18060ee8d: mov r9, r8
    r9 = v4031;

    // 0x18060eea4: mov rax, r12
    rax = v4020;

    // 0x18060eea7: xor rax, r11
    rax = v4092;

    // 0x18060eeae: mov rdx, rax
    rdx = v4103;

    // 0x18060eeb5: mov rbx, rax
    rbx = v4103;

    // 0x18060eed3: mov r11, rbx
    r11 = v4154;

    // 0x18060eefa: mov r8, r12
    r8 = v4020;

    // 0x18060eefd: xor r8, rdi
    r8 = v4195;

    // 0x18060ef04: mov rax, r8
    rax = v4206;

    // 0x18060ef0b: mov r9, r8
    r9 = v4206;

    // 0x18060ef1e: xor r9, r8
    r9 = v4206;

    // 0x18060ef53: mov r8, r12
    r8 = v4020;

    // 0x18060ef56: xor r8, rdi
    r8 = v4302;

    // 0x18060ef5d: mov rax, r8
    rax = v4313;

    // 0x18060ef64: mov r9, r8
    r9 = v4313;

    // 0x18060ef88: mov rax, qword ptr [rbp - 0x20]
    rax = v3497;

    // 0x18060ef8c: lea rdi, [rax + r13]
    rdi = v2996;

    // 0x18060efa3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3605;

    // 0x18060efb4: or r14, qword ptr [rbp - 0x10]
    r14 = t60;

    // 0x18060efcb: or r15, r14
    r15 = t61;

    // 0x18060efce: setne dl
    rdx = t62;

    // 0x18060efd1: or dl, bl
    rdx = t63;

    // 0x18060efd3: and dl, al
    rdx = t64;

    // 0x18060efd5: movzx eax, dl
    rax = t65;

    // 0x18060efd8: or rax, rcx
    rax = v4501;

    // 0x18060efe5: imul rcx, rax
    rcx = t66;

    // 0x18060eff3: mul rdx
    rax = t67;
    rdx = t68;

    // 0x18060eff6: or rdx, rcx
    rdx = t69;

    // 0x18060f003: add rax, rcx
    rax = t70;

    // 0x18060f017: adc rcx, rdx
    rcx = t71;

    // 0x18060f021: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x18060f042: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x18060f04d: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x18060f058: mov rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x18060f063: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x18060f06e: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x18060f08a: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x18060f0b1: mov rax, qword ptr [rbp - 0x18]
    rax = v3560;

    // 0x18060f0dd: seta dil
    rdi = t72;

    // 0x18060f107: seta dil
    rdi = t73;

    // 0x18060f10b: or dil, sil
    rdi = t73;

    // 0x18060f111: sbb dil, 0
    rdi = t73;

    // 0x18060f115: neg dil
    rdi = t73;

    // 0x18060f118: shl dil, 6
    rdi = t73;

    // 0x18060f141: mov r13, r9
    r13 = v4926;

    // 0x18060f3b7: mov rax, qword ptr [rbp - 0xd0]
    rax = v4645;

    // 0x18060f3be: imul rdx, rax
    rdx = t74;

    // 0x18060f3d3: imul rdi, rax
    rdi = t75;

    // 0x18060f3d7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4671;

    // 0x18060f3db: sub rdi, rcx
    rdi = t76;

    // 0x18060f3de: add rcx, rdx
    rcx = t77;

    // 0x18060f3e5: add rax, rdi
    rax = t78;

    // 0x18060f3e8: mov r11, qword ptr [rbp - 0x70]
    r11 = v3482;

    // 0x18060f3f0: add rcx, rax
    rcx = v5998;

    // 0x18060f3f3: mov rbx, rcx
    rbx = v6022;

    // 0x18060f401: add rdi, r13
    rdi = t79;

    // 0x18060f404: sub rdi, rax
    rdi = v6045;

    // 0x18060f407: mov r8, qword ptr [rbp - 0x40]
    r8 = v3529;

    // 0x18060f40b: imul rdi, r8
    rdi = v6053;

    // 0x18060f40f: mov r12, rdi
    r12 = v6063;

    // 0x18060f423: mov r14, qword ptr [rbp - 0x30]
    r14 = v3151;

    // 0x18060f441: mov rcx, r13
    rcx = v6043;

    // 0x18060f444: mov r9, qword ptr [rbp - 0x60]
    r9 = v2805;

    // 0x18060f448: sub rcx, r9
    rcx = t80;

    // 0x18060f44b: mov rdx, rcx
    rdx = v6125;

    // 0x18060f44e: sub rdx, rax
    rdx = t81;

    // 0x18060f45b: add rsi, rdx
    rsi = t82;

    // 0x18060f468: add rdx, r9
    rdx = t83;

    // 0x18060f46b: add rdx, rax
    rdx = t84;

    // 0x18060f475: mov rax, qword ptr [rbp - 0x68]
    rax = v4376;

    // 0x18060f479: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3560;

    // 0x18060f481: mov al, byte ptr [rbp - 0x48]
    rax = t85;

    // 0x18060f484: or al, byte ptr [rbp - 0x28]
    rax = t85;

    // 0x18060f48b: imul rsi, r10
    rsi = v6145;

    // 0x18060f48f: mov al, byte ptr [r12 + rbx]
    rax = t86;

    // 0x18060f4ab: mov rdx, rcx
    rdx = v6125;

    // 0x18060f4ae: sub rdx, rax
    rdx = t87;

    // 0x18060f4bb: add rsi, rdx
    rsi = t88;

    // 0x18060f4be: imul rsi, r10
    rsi = v6261;

    // 0x18060f4c2: add rax, r9
    rax = t89;

    // 0x18060f4c5: add rax, rsi
    rax = t90;

    // 0x18060f4f0: mov rbx, rsi
    rbx = v6300;

    // 0x18060f507: mov rdx, rcx
    rdx = v6125;

    // 0x18060f50a: sub rdx, rax
    rdx = t91;

    // 0x18060f517: add rsi, rdx
    rsi = t92;

    // 0x18060f51a: imul rsi, r10
    rsi = v6355;

    // 0x18060f51e: add rax, r9
    rax = t93;

    // 0x18060f521: add rax, rsi
    rax = t94;

    // 0x18060f52e: mov r12, r14
    r12 = v6082;

    // 0x18060f55c: mov rdx, rcx
    rdx = v6125;

    // 0x18060f55f: sub rdx, rax
    rdx = t95;

    // 0x18060f56c: add rsi, rdx
    rsi = t96;

    // 0x18060f56f: imul rsi, r10
    rsi = v6438;

    // 0x18060f573: add rax, r9
    rax = t97;

    // 0x18060f576: add rax, rsi
    rax = t98;

    // 0x18060f594: mov rdx, rcx
    rdx = v6125;

    // 0x18060f597: sub rdx, rax
    rdx = t99;

    // 0x18060f5a4: add rsi, rdx
    rsi = t100;

    // 0x18060f5b1: add rdx, r9
    rdx = t101;

    // 0x18060f5b4: add rdx, rax
    rdx = t102;

    // 0x18060f5b7: imul rsi, r10
    rsi = v6500;

    // 0x18060f5bf: mov rsi, rdx
    rsi = v6518;

    // 0x18060f5d6: sub rcx, rax
    rcx = t103;

    // 0x18060f5e3: add rdx, rcx
    rdx = t104;

    // 0x18060f5e6: imul rdx, r10
    rdx = v6581;

    // 0x18060f5ea: add rax, r9
    rax = t105;

    // 0x18060f5ed: add rax, rdx
    rax = t106;

    // 0x18060f5fe: mov rdi, r13
    rdi = v6043;

    // 0x18060f601: mov rax, r13
    rax = v6043;

    // 0x18060f604: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3959;

    // 0x18060f61b: imul rcx, r10
    rcx = v6638;

    // 0x18060f635: lea ecx, [r9 + rax]
    rcx = t107;

    // 0x18060f639: mov rbx, r9
    rbx = v6123;

    // 0x18060f641: and ecx, edx
    rcx = t108;

    // 0x18060f647: setb dl
    rdx = t109;

    // 0x18060f64a: mov rax, qword ptr [rbp - 0x58]
    rax = v2855;

    // 0x18060f64e: lea esi, [rdx + rax]
    rsi = t110;

    // 0x18060f651: mov rax, rsi
    rax = v6708;

    // 0x18060f654: shl rax, 0x1a
    rax = t111;

    // 0x18060f658: or rax, rcx
    rax = t112;

    // 0x18060f663: sete cl
    rcx = t113;

    // 0x18060f666: and ecx, edx
    rcx = t114;

    // 0x18060f668: add ecx, dword ptr [rbp - 0x50]
    rcx = t115;

    // 0x18060f66b: shl rcx, 0x34
    rcx = t116;

    // 0x18060f679: and rax, r9
    rax = t117;

    // 0x18060f67c: or rax, rcx
    rax = t118;

    // 0x18060f683: sub rcx, rax
    rcx = t119;

    // 0x18060f686: mov r10, r11
    r10 = v6016;

    // 0x18060f68d: add rcx, rax
    rcx = v6775;

    // 0x18060f6aa: mov rdx, rbx
    rdx = v6676;

    // 0x18060f6ad: sub rdx, rcx
    rdx = t120;

    // 0x18060f6b0: add rax, rdx
    rax = t121;

    // 0x18060f6c0: add rsi, rdx
    rsi = t122;

    // 0x18060f6c3: imul rax, r8
    rax = v6835;

    // 0x18060f6c7: mov r13, r8
    r13 = v6061;

    // 0x18060f6ca: sub rsi, rax
    rsi = t123;

    // 0x18060f6d7: add rdx, rsi
    rdx = t124;

    // 0x18060f6da: mov rsi, rdi
    rsi = v6622;

    // 0x18060f6dd: sub rsi, rcx
    rsi = t125;

    // 0x18060f6e0: sub rsi, rax
    rsi = t126;

    // 0x18060f6e3: add rax, rcx
    rax = t127;

    // 0x18060f6eb: sub rsi, rdx
    rsi = v6894;

    // 0x18060f6ee: add rax, rdx
    rax = v6902;

    // 0x18060f6f1: mov r14, qword ptr [rbp - 0x28]
    r14 = v3605;

    // 0x18060f706: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3026;

    // 0x18060f713: mov rcx, rax
    rcx = v6936;

    // 0x18060f716: mov r8, rax
    r8 = v6936;

    // 0x18060f742: or rcx, rdi
    rcx = v6953;

    // 0x18060f748: mov rdi, r8
    rdi = v6962;

    // 0x18060f778: or rcx, rsi
    rcx = v7122;

    // 0x18060f77f: sub r9, rcx
    r9 = v7145;

    // 0x18060f786: add r9, rcx
    r9 = v7138;

    // 0x18060f796: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x18060f79a: sub rcx, r9
    rcx = v7176;

    // 0x18060f79d: add rcx, rax
    rcx = t128;

    // 0x18060f7a7: sub rax, r9
    rax = v7194;

    // 0x18060f7aa: imul rax, r13
    rax = v7196;

    // 0x18060f7ae: add r9, rax
    r9 = v7204;

    // 0x18060f7b1: sub rcx, rax
    rcx = t129;

    // 0x18060f7be: add r12, rcx
    r12 = t130;

    // 0x18060f7c1: mov rdx, r11
    rdx = v6949;

    // 0x18060f7cc: mov rsi, r11
    rsi = v6949;

    // 0x18060f7d7: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6208;

    // 0x18060f7de: mov r13d, r10d
    r13 = t131;

    // 0x18060f7e1: and r13b, 7
    r13 = t132;

    // 0x18060f81b: lea eax, [r15 + r10]
    rax = t133;

    // 0x18060f81f: mov ecx, eax
    rcx = t133;

    // 0x18060f821: sub al, dl
    rax = t134;

    // 0x18060f823: and cl, 7
    rcx = t135;

    // 0x18060f826: mov r11d, r10d
    r11 = t136;

    // 0x18060f829: shr r11b, 3
    r11 = t137;

    // 0x18060f834: lea r14d, [r8 + r11]
    r14 = t138;

    // 0x18060f838: and r11b, 7
    r11 = t137;

    // 0x18060f844: seta dil
    rdi = t139;

    // 0x18060f848: and al, 7
    rax = t140;

    // 0x18060f84c: seta r13b
    r13 = t141;

    // 0x18060f850: add r14b, dil
    r14 = t142;

    // 0x18060f853: mov ecx, r14d
    rcx = t143;

    // 0x18060f856: sub r14b, bl
    r14 = t144;

    // 0x18060f859: sub r14b, r13b
    r14 = t145;

    // 0x18060f85c: mov edx, r14d
    rdx = t146;

    // 0x18060f85f: shl r14b, 3
    r14 = t147;

    // 0x18060f863: or r14b, al
    r14 = t148;

    // 0x18060f866: and cl, 7
    rcx = t149;

    // 0x18060f869: and dl, 7
    rdx = t150;

    // 0x18060f86c: shr r10b, 6
    r10 = t151;

    // 0x18060f87b: seta al
    rax = t152;

    // 0x18060f87e: add r8b, dil
    r8 = t153;

    // 0x18060f885: sete r8b
    r8 = t154;

    // 0x18060f889: and r8b, dil
    r8 = t155;

    // 0x18060f88c: or r8b, al
    r8 = t156;

    // 0x18060f891: seta al
    rax = t157;

    // 0x18060f894: add bl, r13b
    rbx = t158;

    // 0x18060f897: neg bl
    rbx = t159;

    // 0x18060f89c: sete cl
    rcx = t160;

    // 0x18060f89f: and cl, r13b
    rcx = t161;

    // 0x18060f8a2: or cl, al
    rcx = t162;

    // 0x18060f8a4: add cl, sil
    rcx = t163;

    // 0x18060f8aa: add r15b, r8b
    r15 = t164;

    // 0x18060f8ad: sub r15b, cl
    r15 = t165;

    // 0x18060f8b0: shl r15b, 6
    r15 = t166;

    // 0x18060f8b4: and r14b, 0x3f
    r14 = t167;

    // 0x18060f8b8: or r14b, r15b
    r14 = t168;

    // 0x18060f8bb: mov r11, qword ptr [rbp - 0x30]
    r11 = v3151;

    // 0x18060f8c4: sub al, r14b
    rax = t169;

    // 0x18060f8c7: add al, 0x7d
    rax = t170;

    // 0x18060f8c9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3605;

    // 0x18060f8cf: add al, r14b
    rax = t171;

    // 0x18060f8d6: mov rax, qword ptr [rbp - 0x10]
    rax = v6022;

    // 0x18060f8da: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6063;

    // 0x18060f8e1: movzx eax, byte ptr [rcx + rax]
    rax = t172;

    // 0x18060f8e5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3560;

    // 0x18060f8e9: mov r9, qword ptr [rbp - 0x68]
    r9 = v4376;

    // 0x18060f8ed: mov edi, dword ptr [r8 + r9]
    rdi = t173;

    // 0x18060f8f1: mov ecx, edi
    rcx = t173;

    // 0x18060f8f3: and ecx, eax
    rcx = t174;

    // 0x18060f8f5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4948;

    // 0x18060f8fc: lea ecx, [rdx + rcx*2]
    rcx = t175;

    // 0x18060f8ff: lea edx, [rdi + rax]
    rdx = t176;

    // 0x18060f902: mov esi, edx
    rsi = t176;

    // 0x18060f904: sub edx, ecx
    rdx = t177;

    // 0x18060f90c: and esi, r10d
    rsi = t178;

    // 0x18060f90f: mov ecx, edi
    rcx = t173;

    // 0x18060f911: shr ecx, 0x13
    rcx = t179;

    // 0x18060f916: adc cx, 0
    rcx = t180;

    // 0x18060f91a: and edx, r10d
    rdx = t181;

    // 0x18060f91f: sbb cx, 0
    rcx = t182;

    // 0x18060f923: shl ecx, 0x13
    rcx = t183;

    // 0x18060f926: or ecx, edx
    rcx = t184;

    // 0x18060f92c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x18060f930: lea eax, [r8 + 0x1278]
    rax = t185;

    // 0x18060f93c: and eax, edx
    rax = t186;

    // 0x18060f944: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2855;

    // 0x18060f948: adc esi, 0
    rsi = t187;

    // 0x18060f94b: mov ecx, esi
    rcx = t187;

    // 0x18060f94d: and ecx, edx
    rcx = t188;

    // 0x18060f94f: shl rsi, 0x1a
    rsi = t189;

    // 0x18060f953: or rsi, rax
    rsi = t190;

    // 0x18060f95c: mov rax, qword ptr [rbp - 0x50]
    rax = v2929;

    // 0x18060f960: adc ax, 0
    rax = t191;

    // 0x18060f96e: and rsi, rcx
    rsi = t192;

    // 0x18060f971: movzx eax, ax
    rax = t193;

    // 0x18060f974: shl rax, 0x34
    rax = t194;

    // 0x18060f978: or rsi, rax
    rsi = t195;

    // 0x18060f97f: sub rdx, rsi
    rdx = t196;

    // 0x18060f987: add rdx, rsi
    rdx = v7965;

    // 0x18060f997: mov rcx, r8
    rcx = v7869;

    // 0x18060f99a: mov r9, r8
    r9 = v7869;

    // 0x18060f99d: sub rcx, rdx
    rcx = t197;

    // 0x18060f9a0: add rcx, rax
    rcx = t198;

    // 0x18060f9aa: mov rax, rsi
    rax = v8023;

    // 0x18060f9ad: sub rax, rdx
    rax = t199;

    // 0x18060f9b0: imul rax, qword ptr [rbp - 0x40]
    rax = v8027;

    // 0x18060f9b5: mov r8d, dword ptr [rax + rdx]
    r8 = t184;

    // 0x18060f9b9: add rdx, rax
    rdx = t200;

    // 0x18060f9c0: sub rcx, rax
    rcx = t201;

    // 0x18060f9cd: add r12, rcx
    r12 = t202;

    // 0x18060f9d0: lea eax, [r8 + 1]
    rax = t203;

    // 0x18060f9d4: and eax, r10d
    rax = t204;

    // 0x18060f9db: shr r8d, 0x13
    r8 = t205;

    // 0x18060f9e2: adc r8w, 0
    r8 = t206;

    // 0x18060f9e7: shl r8d, 0x13
    r8 = t207;

    // 0x18060f9eb: or r8d, eax
    r8 = t208;

    // 0x18060f9ee: mov rdx, r8
    rdx = v8126;

    // 0x18060f9fb: mov r8, r11
    r8 = v7697;

    // 0x18060fa01: mov rcx, r9
    rcx = v8005;

    // 0x18060fa04: sub rcx, rsi
    rcx = t209;

    // 0x18060fa07: add rcx, rax
    rcx = t210;

    // 0x18060fa14: add r11, rcx
    r11 = t211;

    // 0x18060fa24: mov r15, r8
    r15 = v8137;

    // 0x18060fa31: mov r9, rdi
    r9 = v7755;

    // 0x18060fa34: xor r9, r8
    r9 = t212;

    // 0x18060fa37: imul r9, r8
    r9 = t213;

    // 0x18060fa3b: mov rax, r9
    rax = v8196;

    // 0x18060fa3e: shr rax, 0x3c
    rax = t214;

    // 0x18060fa42: mov r13, r9
    r13 = v8196;

    // 0x18060fa45: mov r14b, byte ptr [rbp - 0x88]
    r14 = t215;

    // 0x18060fa4c: mov ecx, r14d
    rcx = t216;

    // 0x18060fa4f: shr r13, cl
    r13 = t217;

    // 0x18060fa52: mov ecx, eax
    rcx = t218;

    // 0x18060fa54: shr r13, cl
    r13 = t219;

    // 0x18060fa68: xor r13, r9
    r13 = t220;

    // 0x18060fa6b: imul r13, r8
    r13 = t221;

    // 0x18060fa79: mov r8, rdi
    r8 = v7755;

    // 0x18060fa7c: xor r8, rsi
    r8 = t222;

    // 0x18060fa7f: imul r8, rsi
    r8 = t223;

    // 0x18060fa83: mov rax, r8
    rax = v8276;

    // 0x18060fa86: shr rax, 0x3c
    rax = t224;

    // 0x18060fa8a: mov r9, r8
    r9 = v8276;

    // 0x18060fa8d: mov ecx, r14d
    rcx = t225;

    // 0x18060fa90: shr r9, cl
    r9 = t226;

    // 0x18060fa93: mov ecx, eax
    rcx = t227;

    // 0x18060fa95: shr r9, cl
    r9 = t228;

    // 0x18060fa98: xor r9, r8
    r9 = t229;

    // 0x18060fa9b: imul r9, rsi
    r9 = t230;

    // 0x18060fa9f: xor r9, r13
    r9 = t231;

    // 0x18060faac: xor rsi, r9
    rsi = t232;

    // 0x18060fab9: mov r9, rdi
    r9 = v7755;

    // 0x18060fabc: xor r9, r8
    r9 = t233;

    // 0x18060fabf: imul r9, r8
    r9 = t234;

    // 0x18060fac3: mov rax, r9
    rax = v8349;

    // 0x18060fac6: shr rax, 0x3c
    rax = t235;

    // 0x18060faca: mov r10, r9
    r10 = v8349;

    // 0x18060facd: mov ecx, r14d
    rcx = t236;

    // 0x18060fad0: shr r10, cl
    r10 = t237;

    // 0x18060fad3: mov ecx, eax
    rcx = t238;

    // 0x18060fad5: shr r10, cl
    r10 = t239;

    // 0x18060fad8: xor r10, r9
    r10 = t240;

    // 0x18060fadb: imul r10, r8
    r10 = t241;

    // 0x18060fadf: xor r10, r13
    r10 = t242;

    // 0x18060faec: xor rcx, r10
    rcx = t243;

    // 0x18060fafd: sub r10d, edx
    r10 = t244;

    // 0x18060fb00: add r10d, 0x83711c76
    r10 = t245;

    // 0x18060fb07: mov rax, rbx
    rax = v7724;

    // 0x18060fb0e: add r10d, edx
    r10 = t208;

    // 0x18060fb17: or rcx, rsi
    rcx = t246;

    // 0x18060fb1e: sete bl
    rbx = t247;

    // 0x18060fb2b: xor rdi, rsi
    rdi = t248;

    // 0x18060fb2e: imul rdi, rsi
    rdi = t249;

    // 0x18060fb32: mov rax, rdi
    rax = v8503;

    // 0x18060fb35: shr rax, 0x3c
    rax = t250;

    // 0x18060fb39: mov r8, rdi
    r8 = v8503;

    // 0x18060fb3c: mov ecx, r14d
    rcx = t251;

    // 0x18060fb3f: shr r8, cl
    r8 = t252;

    // 0x18060fb42: mov ecx, eax
    rcx = t253;

    // 0x18060fb44: shr r8, cl
    r8 = t254;

    // 0x18060fb47: xor r8, rdi
    r8 = t255;

    // 0x18060fb4a: imul r8, rsi
    r8 = t256;

    // 0x18060fb4e: xor r8, r13
    r8 = t257;

    // 0x18060fb5d: xor rax, r8
    rax = t258;

    // 0x18060fb67: sete dil
    rdi = t259;

    // 0x18060fb75: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5967;

    // 0x18060fb7c: mov r8, rdx
    r8 = v8587;

    // 0x18060fb7f: xor r8, rsi
    r8 = t260;

    // 0x18060fb82: imul r8, rsi
    r8 = t261;

    // 0x18060fb86: mov rax, r8
    rax = v8598;

    // 0x18060fb89: shr rax, 0x3c
    rax = t262;

    // 0x18060fb8d: mov r13, r8
    r13 = v8598;

    // 0x18060fb90: mov ecx, r14d
    rcx = t263;

    // 0x18060fb93: shr r13, cl
    r13 = t264;

    // 0x18060fb96: mov ecx, eax
    rcx = t265;

    // 0x18060fb98: shr r13, cl
    r13 = t266;

    // 0x18060fb9b: and edi, ebx
    rdi = t267;

    // 0x18060fba7: mov r15, rdx
    r15 = v8587;

    // 0x18060fbaa: xor r15, rbx
    r15 = t268;

    // 0x18060fbad: imul r15, rbx
    r15 = t269;

    // 0x18060fbb1: mov rax, r15
    rax = v8652;

    // 0x18060fbb4: shr rax, 0x3c
    rax = t270;

    // 0x18060fbb8: mov r9, r15
    r9 = v8652;

    // 0x18060fbbb: mov ecx, r14d
    rcx = t271;

    // 0x18060fbbe: shr r9, cl
    r9 = t272;

    // 0x18060fbc1: mov ecx, eax
    rcx = t273;

    // 0x18060fbc3: shr r9, cl
    r9 = t274;

    // 0x18060fbc6: xor r13, r8
    r13 = t275;

    // 0x18060fbc9: imul r13, rsi
    r13 = t276;

    // 0x18060fbcd: xor r9, r15
    r9 = t277;

    // 0x18060fbd0: imul r9, rbx
    r9 = t278;

    // 0x18060fbd4: xor r9, r13
    r9 = t279;

    // 0x18060fbe1: mov r8, rdx
    r8 = v8587;

    // 0x18060fbe4: xor r8, rsi
    r8 = t280;

    // 0x18060fbe7: imul r8, rsi
    r8 = t281;

    // 0x18060fbeb: mov rax, r8
    rax = v8727;

    // 0x18060fbee: shr rax, 0x3c
    rax = t282;

    // 0x18060fbf2: mov rbx, r8
    rbx = v8727;

    // 0x18060fbf5: mov ecx, r14d
    rcx = t283;

    // 0x18060fbf8: shr rbx, cl
    rbx = t284;

    // 0x18060fbfb: mov ecx, eax
    rcx = t285;

    // 0x18060fbfd: shr rbx, cl
    rbx = t286;

    // 0x18060fc0a: xor rax, r9
    rax = t287;

    // 0x18060fc0d: xor rbx, r8
    rbx = t288;

    // 0x18060fc10: imul rbx, rsi
    rbx = t289;

    // 0x18060fc14: xor rbx, r13
    rbx = t290;

    // 0x18060fc21: xor rcx, rbx
    rcx = t291;

    // 0x18060fc26: or rcx, rax
    rcx = t292;

    // 0x18060fc30: sete sil
    rsi = t293;

    // 0x18060fc3e: xor rdx, r8
    rdx = t294;

    // 0x18060fc41: imul rdx, r8
    rdx = t295;

    // 0x18060fc45: mov rax, rdx
    rax = v8834;

    // 0x18060fc48: shr rax, 0x3c
    rax = t296;

    // 0x18060fc4c: mov rbx, rdx
    rbx = v8834;

    // 0x18060fc4f: mov ecx, r14d
    rcx = t297;

    // 0x18060fc52: shr rbx, cl
    rbx = t298;

    // 0x18060fc55: mov ecx, eax
    rcx = t299;

    // 0x18060fc57: shr rbx, cl
    rbx = t300;

    // 0x18060fc5a: mov rax, qword ptr [rbp - 0x18]
    rax = v8041;

    // 0x18060fc69: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8235;

    // 0x18060fc71: xor rbx, rdx
    rbx = t301;

    // 0x18060fc74: imul rbx, r8
    rbx = t302;

    // 0x18060fc78: xor rbx, r13
    rbx = t303;

    // 0x18060fc88: xor rax, rbx
    rax = t304;

    // 0x18060fc92: sete r13b
    r13 = t305;

    // 0x18060fc96: and r13d, esi
    r13 = t306;

    // 0x18060fca3: mov r12, qword ptr [rbp - 0x48]
    r12 = v6936;

    // 0x18060fca7: mov r10, r12
    r10 = v8950;

    // 0x18060fcaa: xor r10, rsi
    r10 = v8948;

    // 0x18060fcb1: mov rdx, r10
    rdx = v8961;

    // 0x18060fcb8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3151;

    // 0x18060fcc2: mov r8, r10
    r8 = v8961;

    // 0x18060fccf: or r13, qword ptr [rbp - 0x70]
    r13 = v8941;

    // 0x18060fcd3: or r13, rdi
    r13 = t307;

    // 0x18060fce7: mov rdi, r12
    rdi = v8950;

    // 0x18060fcea: xor rdi, rsi
    rdi = v9038;

    // 0x18060fcf1: mov rdx, rdi
    rdx = v9049;

    // 0x18060fcf8: mov r10, rdi
    r10 = v9049;

    // 0x18060fd26: mov rdi, r12
    rdi = v8950;

    // 0x18060fd29: xor rdi, rsi
    rdi = v9109;

    // 0x18060fd30: mov rdx, rdi
    rdx = v9120;

    // 0x18060fd37: mov r10, rdi
    r10 = v9120;

    // 0x18060fd6d: imul rsi, r13
    rsi = t308;

    // 0x18060fd71: add rsi, qword ptr [rbp - 0xd8]
    rsi = t309;

    // 0x18060fd78: mov r9, qword ptr [rbp - 0x40]
    r9 = v3529;

    // 0x18060fd8b: mov rdi, r13
    rdi = v9020;

    // 0x18060fd8e: imul rdi, r10
    rdi = t310;

    // 0x18060fd9c: add r10, rdi
    r10 = t311;

    // 0x18060fda6: imul r10, rdx
    r10 = v9225;

    // 0x18060fdaa: add rsi, r10
    rsi = t312;

    // 0x18060fdbd: mov r14, r12
    r14 = v8950;

    // 0x18060fdc0: xor r14, r11
    r14 = v9267;

    // 0x18060fdc7: mov rdx, r14
    rdx = v9278;

    // 0x18060fdce: mov r15, r14
    r15 = v9278;

    // 0x18060fe02: mov r14, rdx
    r14 = v9352;

    // 0x18060fe09: mov r11, r12
    r11 = v8950;

    // 0x18060fe16: xor r11, r9
    r11 = v9374;

    // 0x18060fe1d: mov rdx, r11
    rdx = v9383;

    // 0x18060fe24: mov rbx, r11
    rbx = v9383;

    // 0x18060fe3b: sub rdi, r10
    rdi = t313;

    // 0x18060fe4b: add rax, rdi
    rax = t314;

    // 0x18060fe52: add rsi, rax
    rsi = v9250;

    // 0x18060fe55: sub rdi, rax
    rdi = v9434;

    // 0x18060fe58: mov rax, qword ptr [rbp - 0x30]
    rax = v3151;

    // 0x18060fe5c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6108;

    // 0x18060fe6c: add rdx, rdi
    rdx = t315;

    // 0x18060fe76: mov r15, rax
    r15 = v9501;

    // 0x18060fe81: sete al
    rax = t316;

    // 0x18060fe89: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4005;

    // 0x18060fe9d: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3715;

    // 0x18060fea4: xor rcx, r8
    rcx = t317;

    // 0x18060fea7: imul rcx, r8
    rcx = t318;

    // 0x18060feab: mov rax, rcx
    rax = v9548;

    // 0x18060feae: shr rax, 0x3c
    rax = t319;

    // 0x18060feb2: mov r10, rcx
    r10 = v9548;

    // 0x18060feb5: mov r9, rcx
    r9 = v9548;

    // 0x18060feb8: mov cl, byte ptr [rbp - 0xa0]
    rcx = t320;

    // 0x18060febe: shr r10, cl
    r10 = t321;

    // 0x18060fec1: mov ecx, eax
    rcx = t322;

    // 0x18060fec3: shr r10, cl
    r10 = t323;

    // 0x18060fec6: xor r10, r9
    r10 = t324;

    // 0x18060fec9: imul r10, r8
    r10 = t325;

    // 0x18060fecd: xor r10, qword ptr [rbp - 0x158]
    r10 = t326;

    // 0x18060fed8: lea r8, [rdi + r10]
    r8 = t327;

    // 0x18060fedc: sub r8, rdx
    r8 = v9613;

    // 0x18060fee9: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2792;

    // 0x18060fef0: xor r14, rbx
    r14 = v9623;

    // 0x18060fef7: mov rax, r14
    rax = v9634;

    // 0x18060fefe: mov r10, r14
    r10 = v9634;

    // 0x18060ff01: mov cl, byte ptr [rbp - 1]
    rcx = t328;

    // 0x18060ff16: add rax, r8
    rax = t329;

    // 0x18060ff19: xor r10, r14
    r10 = v9634;

    // 0x18060ff27: mov r8, r11
    r8 = v9530;

    // 0x18060ff32: add rsi, rcx
    rsi = v9464;

    // 0x18060ff35: add r10, rdi
    r10 = t330;

    // 0x18060ff38: sub rdi, rcx
    rdi = v9472;

    // 0x18060ff45: add rcx, rdi
    rcx = t331;

    // 0x18060ff48: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4391;

    // 0x18060ff58: mov r9, qword ptr [rbp - 0x28]
    r9 = v3605;

    // 0x18060ff61: sub r10, rdx
    r10 = v9711;

    // 0x18060ff64: sub r10, rax
    r10 = v9764;

    // 0x18060ff6a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3151;

    // 0x18060ff77: mov r11, rax
    r11 = v9791;

    // 0x18060ff7e: add rsi, rcx
    rsi = v9703;

    // 0x18060ff81: sub r10, rcx
    r10 = v9772;

    // 0x18060ff8e: add rax, r10
    rax = t332;

    // 0x18060ff99: add rax, rsi
    rax = v9810;

    // 0x18060ffa0: mov rax, r12
    rax = v8950;

    // 0x18060ffa3: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4606;

    // 0x18060ffaa: sub rax, rdx
    rax = t333;

    // 0x18060ffbf: sub r9, rdx
    r9 = t333;

    // 0x18060ffc2: sub r9, rax
    r9 = v9892;

    // 0x18060ffc5: mov r12, r8
    r12 = v9695;

    // 0x18060ffcc: add r9, rax
    r9 = v9882;

    // 0x18060ffcf: add rdx, r9
    rdx = v9872;

    // 0x18060ffd2: or rdi, r11
    rdi = v9797;

    // 0x18060ffe0: add r9, rdx
    r9 = v9922;

    // 0x18060ffe3: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4632;

    // 0x18060ffea: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6163;

    // 0x18060fff1: sub rsi, rdx
    rsi = t334;

    // 0x18060fff8: mov r11, r15
    r11 = v9507;

    // 0x180610005: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x180610009: imul rax, r8
    rax = t335;

    // 0x18061000d: sub rax, rdx
    rax = t336;

    // 0x180610010: sub rax, rsi
    rax = v9994;

    // 0x18061001d: add r14, rax
    r14 = t337;

    // 0x180610024: add r14, rsi
    r14 = v9980;

    // 0x180610027: add rdx, r14
    rdx = v9968;

    // 0x180610031: add r14, rdx
    r14 = v10032;

    // 0x180610041: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4645;

    // 0x180610052: imul rdx, rdi
    rdx = t338;

    // 0x180610060: add rdx, rsi
    rdx = t339;

    // 0x180610063: imul rdx, r13
    rdx = t340;

    // 0x180610067: mov r10, qword ptr [rbp - 0x40]
    r10 = v9352;

    // 0x18061006b: or r10, qword ptr [rbp - 0x18]
    r10 = v9233;

    // 0x180610076: mov rax, rsi
    rax = v10077;

    // 0x180610079: sub rax, rdx
    rax = t341;

    // 0x18061007c: imul rax, r10
    rax = v10113;

    // 0x180610080: add rax, rdx
    rax = t342;

    // 0x180610083: add rcx, r8
    rcx = t343;

    // 0x180610090: add r10, rcx
    r10 = t344;

    // 0x180610093: mov rcx, rax
    rcx = v10125;

    // 0x180610096: neg rcx
    rcx = t345;

    // 0x180610099: mov rdx, rcx
    rdx = v10153;

    // 0x18061009c: sub rdx, rdi
    rdx = t346;

    // 0x18061009f: add r10, rdx
    r10 = t347;

    // 0x1806100ac: imul r15, r8
    r15 = t348;

    // 0x1806100b0: add r15, rdx
    r15 = t349;

    // 0x1806100bb: sub r15, r10
    r15 = v10185;

    // 0x1806100c8: add rbx, r15
    rbx = t350;

    // 0x1806100d6: sub rcx, r10
    rcx = v10153;

    // 0x1806100d9: sub rcx, rbx
    rcx = v10241;

    // 0x1806100dc: add rcx, rsi
    rcx = t351;

    // 0x1806100e9: imul rdx, rdi
    rdx = t352;

    // 0x1806100ed: add rax, rdi
    rax = t353;

    // 0x1806100f0: add rax, r10
    rax = v10271;

    // 0x1806100f3: add rax, rbx
    rax = v10279;

    // 0x1806100f6: add rdx, rcx
    rdx = t354;

    // 0x1806100fe: sub rcx, rdx
    rcx = v10257;

    // 0x180610101: add rax, rdx
    rax = v10287;

    // 0x18061010e: add rdx, rax
    rdx = t355;

    // 0x180610116: add rdx, rcx
    rdx = v10325;

    // 0x18061011d: mov rax, qword ptr [rbp - 0x168]
    rax = v4658;

    // 0x180610124: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6300;

    // 0x18061012e: mov rbx, r12
    rbx = v9908;

    // 0x180610131: or rbx, r11
    rbx = v9984;

    // 0x180610146: add rax, rcx
    rax = v10356;

    // 0x180610149: sub r11, rcx
    r11 = v10383;

    // 0x180610151: add r11, rax
    r11 = v10387;

    // 0x18061015e: mov rax, qword ptr [rbp - 0x80]
    rax = v8133;

    // 0x180610162: imul r8, rax
    r8 = t356;

    // 0x180610170: imul rsi, rax
    rsi = t357;

    // 0x18061017a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6936;

    // 0x1806101a0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3026;

    // 0x1806101a7: add r10, rsi
    r10 = v10425;

    // 0x1806101aa: imul r10, r13
    r10 = t358;

    // 0x1806101ae: add r8, r10
    r8 = t359;

    // 0x1806101ca: mov rax, rcx
    rax = v10551;

    // 0x1806101d1: or rax, rdx
    rax = v10486;

    // 0x180610202: sub rsi, r10
    rsi = t360;

    // 0x180610210: add r15, rsi
    r15 = v10651;

    // 0x180610213: add r15, rax
    r15 = v10676;

    // 0x180610216: imul r15, qword ptr [rbp - 0xa0]
    r15 = v10684;

    // 0x180610228: imul rax, qword ptr [rbp - 0x60]
    rax = t361;

    // 0x18061022d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6518;

    // 0x180610234: add rcx, rsi
    rcx = t362;

    // 0x180610237: sub rcx, r15
    rcx = t363;

    // 0x18061023f: add rax, rsi
    rax = t364;

    // 0x180610242: sub rax, r15
    rax = t365;

    // 0x180610245: sub rax, rcx
    rax = v10732;

    // 0x180610248: mov rdx, rcx
    rdx = v10720;

    // 0x180610255: add rcx, rax
    rcx = t366;

    // 0x180610258: add rsi, qword ptr [rbp - 0xb8]
    rsi = v10651;

    // 0x18061025f: add r8, r15
    r8 = t367;

    // 0x180610262: sub rsi, r15
    rsi = t368;

    // 0x180610265: add r8, rdx
    r8 = v10768;

    // 0x180610268: sub rsi, rdx
    rsi = v10776;

    // 0x18061026b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v9908;

    // 0x180610276: add r8, rcx
    r8 = v10784;

    // 0x180610279: sub rsi, rcx
    rsi = v10792;

    // 0x180610281: add rsi, r8
    rsi = v10806;

    // 0x180610284: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4553;

    // 0x18061028b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4684;

    // 0x180610296: mov rax, qword ptr [rbp - 0x178]
    rax = v4532;

    // 0x1806102a0: add rdx, rcx
    rdx = v10838;

    // 0x1806102a3: add rdx, qword ptr [rbp - 0x190]
    rdx = v4578;

    // 0x1806102b8: mov r10, qword ptr [rbp - 0x188]
    r10 = v4697;

    // 0x1806102c5: mov r8, qword ptr [rbp - 0x98]
    r8 = v8565;

    // 0x1806102cc: or r8, qword ptr [rbp - 0x68]
    r8 = t369;

    // 0x1806102d0: setne cl
    rcx = t370;

    // 0x1806102d3: mov r8, qword ptr [rbp - 0x88]
    r8 = v8920;

    // 0x1806102da: or r8, qword ptr [rbp - 0x90]
    r8 = t371;

    // 0x1806102e1: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1806102e8: mov r8, qword ptr [rbp - 0x28]
    r8 = v9851;

    // 0x1806102fa: mov r8, qword ptr [rbp - 0x30]
    r8 = v10337;

    // 0x180610326: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3482;

    // 0x18061032c: setne al
    rax = t372;

    // 0x18061032f: and dl, al
    rdx = t372;

    // 0x180610331: movzx eax, dl
    rax = t373;

    // 0x180610334: and eax, ecx
    rax = t374;

    // 0x180610336: mov r8, qword ptr [rbp - 0x18]
    r8 = v9233;

    // 0x18061033a: or rbx, r8
    rbx = v11021;

    // 0x18061033d: or rbx, rax
    rbx = t375;

    // 0x180610340: mov r11, qword ptr [rbp - 0x40]
    r11 = v9352;

    // 0x180610344: or rbx, r11
    rbx = v11030;

    // 0x180610347: mov rsi, r10
    rsi = v10869;

    // 0x180610358: mov rax, rbx
    rax = v11048;

    // 0x18061035f: add rax, r15
    rax = v10871;

    // 0x180610382: add rdx, rbx
    rdx = v11070;

    // 0x180610385: add rsi, rbx
    rsi = v11070;

    // 0x180610388: mov r10, qword ptr [rbp - 0x10]
    r10 = v9791;

    // 0x180610390: add rax, rdx
    rax = v11102;

    // 0x180610393: sub rsi, rdx
    rsi = v11092;

    // 0x180610396: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9757;

    // 0x18061039e: add rsi, rax
    rsi = v11106;

    // 0x1806103b3: add rax, qword ptr [rbp - 0x38]
    rax = t376;

    // 0x1806103c1: imul rcx, r13
    rcx = t377;

    // 0x1806103c5: add rax, rcx
    rax = t378;

    // 0x1806103cc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4593;

    // 0x1806103d3: sub rcx, rax
    rcx = v11159;

    // 0x1806103d6: sub rcx, rsi
    rcx = t379;

    // 0x1806103e3: add rdx, rcx
    rdx = t380;

    // 0x1806103f0: imul rcx, r13
    rcx = t381;

    // 0x1806103f4: add rcx, rsi
    rcx = t382;

    // 0x1806103f7: add rcx, rax
    rcx = v11209;

    // 0x180610404: add rax, rcx
    rax = t383;

    // 0x18061040b: add rax, rdx
    rax = v11227;

    // 0x18061044f: imul r9, r13
    r9 = t384;

    // 0x180610453: add r9, qword ptr [rbp - 0x198]
    r9 = t385;

    // 0x180610464: imul r13, rax
    r13 = t386;

    // 0x180610472: add rax, r13
    rax = t387;

    // 0x180610475: imul rax, r8
    rax = v11324;

    // 0x180610479: sub r13, rax
    r13 = t388;

    // 0x180610486: add rcx, r13
    rcx = t389;

    // 0x18061048d: sub r13, rcx
    r13 = v11336;

    // 0x18061049a: add rdx, r13
    rdx = t390;

    // 0x1806104a2: sub r13, rdx
    r13 = v11358;

    // 0x1806104af: add rsi, r13
    rsi = t391;

    // 0x1806104b6: sub r13, rsi
    r13 = v11380;

    // 0x1806104c3: add rdi, r13
    rdi = t392;

    // 0x1806104ca: sub r13, rdi
    r13 = v11402;

    // 0x1806104d7: add r8, r13
    r8 = t393;

    // 0x1806104de: add rax, r9
    rax = t394;

    // 0x1806104e1: add rax, rcx
    rax = v11446;

    // 0x1806104e4: add rax, rdx
    rax = v11454;

    // 0x1806104e7: add rax, rsi
    rax = v11462;

    // 0x1806104ea: add rax, rdi
    rax = v11470;

    // 0x1806104ed: add rax, r8
    rax = v11478;

    // 0x1806104fa: add rcx, rax
    rcx = t395;

    // 0x1806104fd: add rcx, qword ptr [rbp - 0x28]
    rcx = t396;

    // 0x180610508: pop rbp
    rbp = v2057;

    // 0x1803b7570: mov rsp, r12
    rsp = v10902;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9960;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10052;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10939;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10407;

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
    rax = v10826;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11128;

    // 0x1803b7580: call rax
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bac51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18009a7c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18009a7d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18060ea97: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18060eaaa: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x18060eabe: mov eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x18060eac0: and eax, edx
    *(bytes<0>*)<sym> = t482;

    // 0x18060eac2: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t483;
    *(uint8_t*)0x7fff001fed9a = t484;
    *(uint8_t*)0x7fff001fed99 = t485;
    *(uint32_t*)0x7fff001fed98 = v2812;

    // 0x18060eacd: lea r13d, [rcx + rax]
    *(bytes<0>*)<sym> = t486;

    // 0x18060ead1: and r13d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x18060eada: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t488;
    *(uint8_t*)0x7fff001fedd6 = t489;
    *(uint8_t*)0x7fff001fedd5 = t490;
    *(uint8_t*)0x7fff001fedd4 = t491;
    *(uint8_t*)0x7fff001fedd3 = t492;
    *(uint8_t*)0x7fff001fedd2 = t493;
    *(uint8_t*)0x7fff001fedd1 = t494;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x18060eae2: mov ecx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x18060eae4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t496;
    *(uint8_t*)0x7fff001fedde = t497;
    *(uint8_t*)0x7fff001feddd = t498;
    *(uint8_t*)0x7fff001feddc = t499;
    *(uint8_t*)0x7fff001feddb = t500;
    *(uint8_t*)0x7fff001fedda = t501;
    *(uint8_t*)0x7fff001fedd9 = t502;
    *(uint64_t*)0x7fff001fedd8 = v2855;

    // 0x18060eae8: and ecx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x18060eaea: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = t504;
    *(uint8_t*)0x7fff001feda2 = t505;
    *(uint8_t*)0x7fff001feda1 = t506;
    *(uint32_t*)0x7fff001feda0 = v2876;

    // 0x18060eaf2: cmp r13d, eax
    *(bytes<0>*)<sym> = t507;

    // 0x18060eaf8: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t508;

    // 0x18060eb0c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t509;
    *(uint8_t*)0x7fff001fede6 = t510;
    *(uint8_t*)0x7fff001fede5 = t511;
    *(uint8_t*)0x7fff001fede4 = t512;
    *(uint8_t*)0x7fff001fede3 = t513;
    *(uint8_t*)0x7fff001fede2 = t514;
    *(uint8_t*)0x7fff001fede1 = t515;
    *(uint64_t*)0x7fff001fede0 = v2929;

    // 0x18060eb12: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t516;

    // 0x18060eb1b: and esi, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x18060eb1d: add esi, edx
    *(bytes<0>*)<sym> = t518;

    // 0x18060eb3a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t519;
    *(uint8_t*)0x7fff001fee16 = t520;
    *(uint8_t*)0x7fff001fee15 = t521;
    *(uint8_t*)0x7fff001fee14 = t522;
    *(uint8_t*)0x7fff001fee13 = t523;
    *(uint8_t*)0x7fff001fee12 = t524;
    *(uint8_t*)0x7fff001fee11 = t525;
    *(uint64_t*)0x7fff001fee10 = v3005;

    // 0x18060eb60: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060eb71: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3026;

    // 0x18060ebcc: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18060ecab: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3482;

    // 0x18060ecb7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3497;

    // 0x18060ecc7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x16aad95ac178ea80;

    // 0x18060eccd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3529;

    // 0x18060ece2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t526;
    *(uint8_t*)0x7fff001fee1e = t527;
    *(uint8_t*)0x7fff001fee1d = t528;
    *(uint8_t*)0x7fff001fee1c = t529;
    *(uint8_t*)0x7fff001fee1b = t530;
    *(uint8_t*)0x7fff001fee1a = t531;
    *(uint8_t*)0x7fff001fee19 = t532;
    *(uint64_t*)0x7fff001fee18 = v3560;

    // 0x18060ecf9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb522aa3b35961f32;

    // 0x18060ecff: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3605;

    // 0x18060ed0d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf5a0c36dc60db0a7;

    // 0x18060ed4d: mov ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x18060ed7f: mov ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x18060ed9e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t535;
    *(uint8_t*)0x7fff001fee26 = t536;
    *(uint8_t*)0x7fff001fee25 = t537;
    *(uint8_t*)0x7fff001fee24 = t538;
    *(uint8_t*)0x7fff001fee23 = t539;
    *(uint8_t*)0x7fff001fee22 = t540;
    *(uint8_t*)0x7fff001fee21 = t541;
    *(uint64_t*)0x7fff001fee20 = v3780;

    // 0x18060edaf: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t542;
    *(uint8_t*)0x7fff001fecd6 = t543;
    *(uint8_t*)0x7fff001fecd5 = t544;
    *(uint8_t*)0x7fff001fecd4 = t545;
    *(uint8_t*)0x7fff001fecd3 = t546;
    *(uint8_t*)0x7fff001fecd2 = t547;
    *(uint8_t*)0x7fff001fecd1 = t548;
    *(uint64_t*)0x7fff001fecd0 = v3715;

    // 0x18060edd2: mov ecx, eax
    *(bytes<0>*)<sym> = t549;

    // 0x18060edde: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t550;
    *(uint8_t*)0x7fff001fecde = t551;
    *(uint8_t*)0x7fff001fecdd = t552;
    *(uint8_t*)0x7fff001fecdc = t553;
    *(uint8_t*)0x7fff001fecdb = t554;
    *(uint8_t*)0x7fff001fecda = t555;
    *(uint8_t*)0x7fff001fecd9 = t556;
    *(uint64_t*)0x7fff001fecd8 = v3765;

    // 0x18060ee18: mov ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x18060ee37: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xa;
    *(uint8_t*)0x7fff001fed26 = 0xd9;
    *(uint8_t*)0x7fff001fed25 = 0x66;
    *(uint8_t*)0x7fff001fed24 = 0xad;
    *(uint8_t*)0x7fff001fed23 = 0x39;
    *(uint8_t*)0x7fff001fed22 = 0xbf;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v3959;

    // 0x18060ee57: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4005;

    // 0x18060ee83: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3151;

    // 0x18060eee2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x689e2ca5ce5158ed;

    // 0x18060eeea: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18060ef10: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xfa;

    // 0x18060ef28: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x53;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xc4;
    *(uint8_t*)0x7fff001fece4 = 0x37;
    *(uint8_t*)0x7fff001fece3 = 0x1b;
    *(uint8_t*)0x7fff001fece2 = 0x63;
    *(uint8_t*)0x7fff001fece1 = 0x98;
    *(uint64_t*)0x7fff001fece0 = v4165;

    // 0x18060ef3b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd22240425b120f58;

    // 0x18060ef43: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18060ef85: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd35a171c2248e4ef;

    // 0x18060ef90: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t558;
    *(uint8_t*)0x7fff001fedce = t559;
    *(uint8_t*)0x7fff001fedcd = t560;
    *(uint8_t*)0x7fff001fedcc = t561;
    *(uint8_t*)0x7fff001fedcb = t562;
    *(uint8_t*)0x7fff001fedca = t563;
    *(uint8_t*)0x7fff001fedc9 = t564;
    *(uint64_t*)0x7fff001fedc8 = v4376;

    // 0x18060ef9c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4391;

    // 0x18060efb8: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t565;
    *(uint8_t*)0x7fff001fecfe = t566;
    *(uint8_t*)0x7fff001fecfd = t567;
    *(uint8_t*)0x7fff001fecfc = t568;
    *(uint8_t*)0x7fff001fecfb = t569;
    *(uint8_t*)0x7fff001fecfa = t570;
    *(uint8_t*)0x7fff001fecf9 = t571;
    *(uint64_t*)0x7fff001fecf8 = v4445;

    // 0x18060efd5: movzx eax, dl
    *(bytes<0>*)<sym> = t572;
    *(bytes<0>*)<sym> = t573;

    // 0x18060f006: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t574;
    *(uint8_t*)0x7fff001fecbe = t575;
    *(uint8_t*)0x7fff001fecbd = t576;
    *(uint8_t*)0x7fff001fecbc = t577;
    *(uint8_t*)0x7fff001fecbb = t578;
    *(uint8_t*)0x7fff001fecba = t579;
    *(uint8_t*)0x7fff001fecb9 = t580;
    *(uint64_t*)0x7fff001fecb8 = v4532;

    // 0x18060f01a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t581;
    *(uint8_t*)0x7fff001fecb6 = t582;
    *(uint8_t*)0x7fff001fecb5 = t583;
    *(uint8_t*)0x7fff001fecb4 = t584;
    *(uint8_t*)0x7fff001fecb3 = t585;
    *(uint8_t*)0x7fff001fecb2 = t586;
    *(uint8_t*)0x7fff001fecb1 = t587;
    *(uint64_t*)0x7fff001fecb0 = v4553;

    // 0x18060f03b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4578;

    // 0x18060f046: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xa4;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x14;
    *(uint8_t*)0x7fff001fed5c = 0x36;
    *(uint8_t*)0x7fff001fed5b = 0xe4;
    *(uint8_t*)0x7fff001fed5a = 0x13;
    *(uint8_t*)0x7fff001fed59 = 0x53;
    *(uint64_t*)0x7fff001fed58 = v4593;

    // 0x18060f051: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t588;
    *(uint8_t*)0x7fff001fecf6 = t589;
    *(uint8_t*)0x7fff001fecf5 = t590;
    *(uint8_t*)0x7fff001fecf4 = t591;
    *(uint8_t*)0x7fff001fecf3 = t592;
    *(uint8_t*)0x7fff001fecf2 = t593;
    *(uint8_t*)0x7fff001fecf1 = t594;
    *(uint64_t*)0x7fff001fecf0 = v4606;

    // 0x18060f05c: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v4619;

    // 0x18060f067: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t595;
    *(uint8_t*)0x7fff001fecee = t596;
    *(uint8_t*)0x7fff001feced = t597;
    *(uint8_t*)0x7fff001fecec = t598;
    *(uint8_t*)0x7fff001feceb = t599;
    *(uint8_t*)0x7fff001fecea = t600;
    *(uint8_t*)0x7fff001fece9 = t601;
    *(uint64_t*)0x7fff001fece8 = v4632;

    // 0x18060f075: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t602;
    *(uint8_t*)0x7fff001fed66 = t603;
    *(uint8_t*)0x7fff001fed65 = t604;
    *(uint8_t*)0x7fff001fed64 = t605;
    *(uint8_t*)0x7fff001fed63 = t606;
    *(uint8_t*)0x7fff001fed62 = t607;
    *(uint8_t*)0x7fff001fed61 = t608;
    *(uint64_t*)0x7fff001fed60 = v4645;

    // 0x18060f083: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v4658;

    // 0x18060f091: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t609;
    *(uint8_t*)0x7fff001fee26 = t610;
    *(uint8_t*)0x7fff001fee25 = t611;
    *(uint8_t*)0x7fff001fee24 = t612;
    *(uint8_t*)0x7fff001fee23 = t613;
    *(uint8_t*)0x7fff001fee22 = t614;
    *(uint8_t*)0x7fff001fee21 = t615;
    *(uint64_t*)0x7fff001fee20 = v4671;

    // 0x18060f09c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4684;

    // 0x18060f0aa: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4697;

    // 0x18060f0cd: cmp ecx, 7
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x18060f0d3: cmp sil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f0da: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18060f0f9: cmp dil, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18060f104: cmp r8b, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18060f10e: cmp bl, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x18060f12a: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0xae;

    // 0x18060f15c: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f162: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f20e: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f214: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f21c: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x39aed;

    // 0x18060f240: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4948;

    // 0x18060f29f: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x23052;

    // 0x18060f2a6: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x17839;

    // 0x18060f2e5: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x2e2d4;

    // 0x18060f2f5: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x28;

    // 0x18060f375: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfc7d8000;

    // 0x18060f386: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfecee000;

    // 0x18060f392: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfffa58a3;

    // 0x18060f3c2: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t616;
    *(uint8_t*)0x7fff001fed1e = t617;
    *(uint8_t*)0x7fff001fed1d = t618;
    *(uint8_t*)0x7fff001fed1c = t619;
    *(uint8_t*)0x7fff001fed1b = t620;
    *(uint8_t*)0x7fff001fed1a = t621;
    *(uint8_t*)0x7fff001fed19 = t622;
    *(uint64_t*)0x7fff001fed18 = v5967;

    // 0x18060f3f6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t623;
    *(uint8_t*)0x7fff001fee26 = t624;
    *(uint8_t*)0x7fff001fee25 = t625;
    *(uint8_t*)0x7fff001fee24 = t626;
    *(uint8_t*)0x7fff001fee23 = t627;
    *(uint8_t*)0x7fff001fee22 = t628;
    *(uint8_t*)0x7fff001fee21 = t629;
    *(uint64_t*)0x7fff001fee20 = v6022;

    // 0x18060f412: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t630;
    *(uint8_t*)0x7fff001fed36 = t631;
    *(uint8_t*)0x7fff001fed35 = t632;
    *(uint8_t*)0x7fff001fed34 = t633;
    *(uint8_t*)0x7fff001fed33 = t634;
    *(uint8_t*)0x7fff001fed32 = t635;
    *(uint8_t*)0x7fff001fed31 = t636;
    *(uint64_t*)0x7fff001fed30 = v6063;

    // 0x18060f436: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5a0c36dc60db0a8;

    // 0x18060f43d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6108;

    // 0x18060f46e: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t637;
    *(uint8_t*)0x7fff001fed16 = t638;
    *(uint8_t*)0x7fff001fed15 = t639;
    *(uint8_t*)0x7fff001fed14 = t640;
    *(uint8_t*)0x7fff001fed13 = t641;
    *(uint8_t*)0x7fff001fed12 = t642;
    *(uint8_t*)0x7fff001fed11 = t643;
    *(uint64_t*)0x7fff001fed10 = v6163;

    // 0x18060f493: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t644;
    *(uint8_t*)0x7fff001fed3e = t645;
    *(uint8_t*)0x7fff001fed3d = t646;
    *(uint8_t*)0x7fff001fed3c = t647;
    *(uint8_t*)0x7fff001fed3b = t648;
    *(uint8_t*)0x7fff001fed3a = t649;
    *(uint8_t*)0x7fff001fed39 = t650;
    *(uint64_t*)0x7fff001fed38 = v6208;

    // 0x18060f4ec: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed40 = v6300;

    // 0x18060f4f3: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x42;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0x2a;
    *(uint8_t*)0x7fff001fed0c = 0x7b;
    *(uint8_t*)0x7fff001fed0b = 0xc2;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0x49;
    *(uint64_t*)0x7fff001fed08 = v6300;

    // 0x18060f54b: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed40 = v6396;

    // 0x18060f583: mov qword ptr [rdx + rax], rbx
    *(uint64_t*)0x7fff001fed40 = v6321;

    // 0x18060f5bb: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x18060f5c2: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t651;
    *(uint8_t*)0x7fff001fed06 = t652;
    *(uint8_t*)0x7fff001fed05 = t653;
    *(uint8_t*)0x7fff001fed04 = t654;
    *(uint8_t*)0x7fff001fed03 = t655;
    *(uint8_t*)0x7fff001fed02 = t656;
    *(uint8_t*)0x7fff001fed01 = t657;
    *(uint64_t*)0x7fff001fed00 = v6518;

    // 0x18060f5fa: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed40 = v6396;

    // 0x18060f62c: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fed47 = t658;
    *(uint8_t*)0x7fff001fed46 = t659;
    *(uint8_t*)0x7fff001fed45 = t660;
    *(uint8_t*)0x7fff001fed44 = t661;
    *(uint8_t*)0x7fff001fed43 = t662;
    *(uint8_t*)0x7fff001fed42 = t663;
    *(uint8_t*)0x7fff001fed41 = t664;
    *(uint64_t*)0x7fff001fed40 = v6549;

    // 0x18060f635: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t665;

    // 0x18060f641: and ecx, edx
    *(bytes<0>*)<sym> = t666;

    // 0x18060f645: cmp ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x18060f64e: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t668;

    // 0x18060f65d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t669;

    // 0x18060f666: and ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x18060f668: add ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t671;

    // 0x18060f719: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6936;

    // 0x18060f733: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f752: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f75a: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060f7de: mov r13d, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x18060f7f4: cmp al, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18060f7f9: cmp dl, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x18060f81b: lea eax, [r15 + r10]
    *(bytes<0>*)<sym> = t673;

    // 0x18060f826: mov r11d, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x18060f834: lea r14d, [r8 + r11]
    *(bytes<0>*)<sym> = t674;

    // 0x18060f841: cmp r13b, cl
    *(bytes<0>*)<sym> = t675;

    // 0x18060f84a: cmp al, cl
    *(bytes<0>*)<sym> = t676;

    // 0x18060f853: mov ecx, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x18060f85c: mov edx, r14d
    *(bytes<0>*)<sym> = t678;

    // 0x18060f878: cmp r11b, cl
    *(bytes<0>*)<sym> = t679;

    // 0x18060f881: test r8b, 7
    *(bytes<0>*)<sym> = t680;

    // 0x18060f88f: cmp dl, cl
    *(bytes<0>*)<sym> = t681;

    // 0x18060f899: test bl, 7
    *(bytes<0>*)<sym> = t682;

    // 0x18060f8e1: movzx eax, byte ptr [rcx + rax]
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x18060f8ed: mov edi, dword ptr [r8 + r9]
    *(bytes<0>*)<sym> = t685;

    // 0x18060f8f3: and ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x18060f8fc: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t687;

    // 0x18060f8ff: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t688;

    // 0x18060f904: sub edx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x18060f90c: and esi, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x18060f911: shr ecx, 0x13
    *(bytes<0>*)<sym> = t691;

    // 0x18060f914: cmp esi, eax
    *(bytes<0>*)<sym> = t692;

    // 0x18060f91a: and edx, r10d
    *(bytes<0>*)<sym> = t693;

    // 0x18060f91d: cmp esi, edx
    *(bytes<0>*)<sym> = t694;

    // 0x18060f923: shl ecx, 0x13
    *(bytes<0>*)<sym> = t695;

    // 0x18060f926: or ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x18060f928: mov dword ptr [r8 + r9], ecx
    *(uint8_t*)0x7fff001fed43 = t697;
    *(uint8_t*)0x7fff001fed42 = t698;
    *(uint8_t*)0x7fff001fed41 = t699;
    *(uint32_t*)0x7fff001fed40 = v7854;

    // 0x18060f930: lea eax, [r8 + 0x1278]
    *(bytes<0>*)<sym> = t700;

    // 0x18060f93c: and eax, edx
    *(bytes<0>*)<sym> = t701;

    // 0x18060f93e: cmp eax, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t702;

    // 0x18060f948: adc esi, 0
    *(bytes<0>*)<sym> = t703;

    // 0x18060f94d: and ecx, edx
    *(bytes<0>*)<sym> = t704;

    // 0x18060f956: cmp ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t705;

    // 0x18060f971: movzx eax, ax
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x18060f9bc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t708;
    *(uint8_t*)0x7fff001fee1e = t709;
    *(uint8_t*)0x7fff001fee1d = t710;
    *(uint8_t*)0x7fff001fee1c = t711;
    *(uint8_t*)0x7fff001fee1b = t712;
    *(uint8_t*)0x7fff001fee1a = t713;
    *(uint8_t*)0x7fff001fee19 = t714;
    *(uint64_t*)0x7fff001fee18 = v8041;

    // 0x18060f9d0: lea eax, [r8 + 1]
    *(bytes<0>*)<sym> = t715;

    // 0x18060f9d4: and eax, r10d
    *(bytes<0>*)<sym> = t716;

    // 0x18060f9db: shr r8d, 0x13
    *(bytes<0>*)<sym> = t717;

    // 0x18060f9df: cmp eax, 1
    *(bytes<0>*)<sym> = t718;

    // 0x18060f9e7: shl r8d, 0x13
    *(bytes<0>*)<sym> = t719;

    // 0x18060f9eb: or r8d, eax
    *(bytes<0>*)<sym> = t720;

    // 0x18060fa4c: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fa52: mov ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x18060fa64: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8235;

    // 0x18060fa8d: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fa93: mov ecx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x18060facd: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fad3: mov ecx, eax
    *(bytes<0>*)<sym> = t724;

    // 0x18060faf9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t725;
    *(uint8_t*)0x7fff001fedb6 = t726;
    *(uint8_t*)0x7fff001fedb5 = t727;
    *(uint8_t*)0x7fff001fedb4 = t728;
    *(uint8_t*)0x7fff001fedb3 = t729;
    *(uint8_t*)0x7fff001fedb2 = t730;
    *(uint8_t*)0x7fff001fedb1 = t731;
    *(uint64_t*)0x7fff001fedb0 = v8133;

    // 0x18060fafd: sub r10d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x18060fb00: add r10d, 0x83711c76
    *(bytes<0>*)<sym> = t733;

    // 0x18060fb1a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t734;
    *(uint8_t*)0x7fff001fedce = t735;
    *(uint8_t*)0x7fff001fedcd = t736;
    *(uint8_t*)0x7fff001fedcc = t737;
    *(uint8_t*)0x7fff001fedcb = t738;
    *(uint8_t*)0x7fff001fedca = t739;
    *(uint8_t*)0x7fff001fedc9 = t740;
    *(uint64_t*)0x7fff001fedc8 = v8474;

    // 0x18060fb3c: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fb42: mov ecx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x18060fb60: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t742;
    *(uint8_t*)0x7fff001fed9e = t743;
    *(uint8_t*)0x7fff001fed9d = t744;
    *(uint8_t*)0x7fff001fed9c = t745;
    *(uint8_t*)0x7fff001fed9b = t746;
    *(uint8_t*)0x7fff001fed9a = t747;
    *(uint8_t*)0x7fff001fed99 = t748;
    *(uint64_t*)0x7fff001fed98 = v8565;

    // 0x18060fb90: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fb96: mov ecx, eax
    *(bytes<0>*)<sym> = t749;

    // 0x18060fb9b: and edi, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x18060fbbb: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fbc1: mov ecx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x18060fbf5: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fbfb: mov ecx, eax
    *(bytes<0>*)<sym> = t752;

    // 0x18060fc29: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t753;
    *(uint8_t*)0x7fff001feda6 = t754;
    *(uint8_t*)0x7fff001feda5 = t755;
    *(uint8_t*)0x7fff001feda4 = t756;
    *(uint8_t*)0x7fff001feda3 = t757;
    *(uint8_t*)0x7fff001feda2 = t758;
    *(uint8_t*)0x7fff001feda1 = t759;
    *(uint64_t*)0x7fff001feda0 = v8805;

    // 0x18060fc4f: mov ecx, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18060fc55: mov ecx, eax
    *(bytes<0>*)<sym> = t760;

    // 0x18060fc5e: mov dword ptr [r12 + rax], r10d
    *(uint8_t*)0x7fff001fed43 = t729;
    *(uint8_t*)0x7fff001fed42 = t730;
    *(uint8_t*)0x7fff001fed41 = t731;
    *(uint32_t*)0x7fff001fed40 = v8125;

    // 0x18060fc6d: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x1;
    *(uint8_t*)0x7fff001fed45 = 0x14;
    *(uint8_t*)0x7fff001fed44 = 0x4b;
    *(uint8_t*)0x7fff001fed43 = 0xea;
    *(uint8_t*)0x7fff001fed42 = 0x5e;
    *(uint8_t*)0x7fff001fed41 = 0xa9;
    *(uint64_t*)0x7fff001fed40 = v8880;

    // 0x18060fc8b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t761;
    *(uint8_t*)0x7fff001fedae = t762;
    *(uint8_t*)0x7fff001fedad = t763;
    *(uint8_t*)0x7fff001fedac = t764;
    *(uint8_t*)0x7fff001fedab = t765;
    *(uint8_t*)0x7fff001fedaa = t766;
    *(uint8_t*)0x7fff001feda9 = t767;
    *(uint64_t*)0x7fff001feda8 = v8920;

    // 0x18060fc96: and r13d, esi
    *(bytes<0>*)<sym> = t768;

    // 0x18060fda2: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9233;

    // 0x18060fdf2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5bdb11cb8a9e9e40;

    // 0x18060fe05: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9352;

    // 0x18060fe79: cmp qword ptr [rbp - 0x138], 0
    *(bytes<0>*)<sym> = v4445;

    // 0x18060fec1: mov ecx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x18060fed4: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t770;
    *(uint8_t*)0x7fff001fedfe = t771;
    *(uint8_t*)0x7fff001fedfd = t772;
    *(uint8_t*)0x7fff001fedfc = t773;
    *(uint8_t*)0x7fff001fedfb = t774;
    *(uint8_t*)0x7fff001fedfa = t775;
    *(uint8_t*)0x7fff001fedf9 = t776;
    *(uint64_t*)0x7fff001fedf8 = v9595;

    // 0x18060ff7a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9791;

    // 0x18060ff91: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9757;

    // 0x18060ff9c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t777;
    *(uint8_t*)0x7fff001fee0e = t778;
    *(uint8_t*)0x7fff001fee0d = t779;
    *(uint8_t*)0x7fff001fee0c = t780;
    *(uint8_t*)0x7fff001fee0b = t781;
    *(uint8_t*)0x7fff001fee0a = t782;
    *(uint8_t*)0x7fff001fee09 = t783;
    *(uint64_t*)0x7fff001fee08 = v9851;

    // 0x18060ffdc: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9930;

    // 0x18061006f: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10093;

    // 0x1806100b3: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9984;

    // 0x1806100cb: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9908;

    // 0x180610119: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t784;
    *(uint8_t*)0x7fff001fee06 = t785;
    *(uint8_t*)0x7fff001fee05 = t786;
    *(uint8_t*)0x7fff001fee04 = t787;
    *(uint8_t*)0x7fff001fee03 = t788;
    *(uint8_t*)0x7fff001fee02 = t789;
    *(uint8_t*)0x7fff001fee01 = t790;
    *(uint64_t*)0x7fff001fee00 = v10337;

    // 0x1806101b4: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1806101be: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1806101da: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806101ee: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806102ec: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t791;
    *(uint8_t*)0x7fff001fee46 = t792;
    *(uint8_t*)0x7fff001fee45 = t793;
    *(uint8_t*)0x7fff001fee44 = t794;
    *(uint8_t*)0x7fff001fee43 = t795;
    *(uint8_t*)0x7fff001fee42 = t796;
    *(uint8_t*)0x7fff001fee41 = t797;
    *(uint64_t*)0x7fff001fee40 = v10904;

    // 0x1806102f0: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t798;
    *(uint8_t*)0x7fff001fee7e = t799;
    *(uint8_t*)0x7fff001fee7d = t800;
    *(uint8_t*)0x7fff001fee7c = t801;
    *(uint8_t*)0x7fff001fee7b = t802;
    *(uint8_t*)0x7fff001fee7a = t803;
    *(uint8_t*)0x7fff001fee79 = t804;
    *(uint64_t*)0x7fff001fee78 = v9960;

    // 0x1806102f5: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t805;
    *(uint8_t*)0x7fff001feebe = t806;
    *(uint8_t*)0x7fff001feebd = t807;
    *(uint8_t*)0x7fff001feebc = t808;
    *(uint8_t*)0x7fff001feebb = t809;
    *(uint8_t*)0x7fff001feeba = t810;
    *(uint8_t*)0x7fff001feeb9 = t811;
    *(uint64_t*)0x7fff001feeb8 = v10052;

    // 0x1806102fe: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t812;
    *(uint8_t*)0x7fff001feec6 = t813;
    *(uint8_t*)0x7fff001feec5 = t814;
    *(uint8_t*)0x7fff001feec4 = t815;
    *(uint8_t*)0x7fff001feec3 = t816;
    *(uint8_t*)0x7fff001feec2 = t817;
    *(uint8_t*)0x7fff001feec1 = t818;
    *(uint64_t*)0x7fff001feec0 = v10939;

    // 0x180610306: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10407;

    // 0x18061030e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t819;
    *(uint8_t*)0x7fff001fefb6 = t820;
    *(uint8_t*)0x7fff001fefb5 = t821;
    *(uint8_t*)0x7fff001fefb4 = t822;
    *(uint8_t*)0x7fff001fefb3 = t823;
    *(uint8_t*)0x7fff001fefb2 = t824;
    *(uint8_t*)0x7fff001fefb1 = t825;
    *(uint64_t*)0x7fff001fefb0 = v10826;

    // 0x180610316: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10857;

    // 0x18061031e: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10844;

    // 0x180610331: movzx eax, dl
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x180610334: and eax, ecx
    *(bytes<0>*)<sym> = t828;

    // 0x1806103a1: mov qword ptr [r12 + 0x190], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11128;

    // 0x18061040e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t829;
    *(uint8_t*)0x7fff001fefde = t830;
    *(uint8_t*)0x7fff001fefdd = t831;
    *(uint8_t*)0x7fff001fefdc = t832;
    *(uint8_t*)0x7fff001fefdb = t833;
    *(uint8_t*)0x7fff001fefda = t834;
    *(uint8_t*)0x7fff001fefd9 = t835;
    *(uint64_t*)0x7fff001fefd8 = v11239;

    // 0x180610420: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xb4;
    *(uint8_t*)0x7fff001fefe6 = 0x69;
    *(uint8_t*)0x7fff001fefe5 = 0xe5;
    *(uint8_t*)0x7fff001fefe4 = 0xb2;
    *(uint8_t*)0x7fff001fefe3 = 0x22;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0x68;
    *(uint64_t*)0x7fff001fefe0 = v11258;

    // 0x180610435: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x28;
    *(uint8_t*)0x7fff001fefee = 0xd4;
    *(uint8_t*)0x7fff001fefed = 0x1e;
    *(uint8_t*)0x7fff001fefec = 0x22;
    *(uint8_t*)0x7fff001fefeb = 0x10;
    *(uint8_t*)0x7fff001fefea = 0xcb;
    *(uint8_t*)0x7fff001fefe9 = 0x69;
    *(uint64_t*)0x7fff001fefe8 = v11273;

    // 0x1803b7573: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1803b7578;

    // 0x1803b7580: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1803b7582;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;
```
