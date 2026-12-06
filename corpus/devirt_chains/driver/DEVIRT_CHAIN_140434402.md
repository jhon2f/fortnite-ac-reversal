# Devirtualized pseudocode — chain driver_140434402

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434402` |
| seed | `0xb13088b4918610ef` |
| insns_emulated | `3337` |
| expected_insns | `1163` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x322b831fd4ac64e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1101 |
| raw mem_writes | 5565 |
| stmts after lifting | 2586 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 673 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.08 |

## Final register state (meta.final_regs)

```
   rax = 0x322b831fd4ac54a4
   rcx = 0xf96f93eb97ea3ef0
   rdx = 0x7bd83e88fbbe3c01
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x322b831fd4ac64ea
```

## CSE common sub-expressions

```
    t1 = (v3018 * v3005)
    t2 = (v3026 ^ v3024)
    t3 = (v3030 * v3024)
    t4 = (v3041 >> 0x3c)
    t5 = (v3050 >> 0x20)
    t6 = (v3052 >> (zext<64>(extract<7:0>(v3043)) & 0x3f))
    t7 = (v3059 ^ v3037)
    t8 = (v3075 ^ v3073)
    t9 = (v3079 * v3073)
   t10 = (v3090 >> 0x3c)
   t11 = (v3099 >> 0x20)
   t12 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t13 = (v3066 * v3024)
   t14 = (v3108 ^ v3086)
   t15 = (v3119 * v3073)
   t16 = (v3126 ^ v3115)
   t17 = concat(0x0, ((v3154 == 1) ? 0x1 : 0x0))
   t18 = (v3178 ^ v3165)
   t19 = (v3180 * v3165)
   t20 = (v3191 >> 0x3c)
   t21 = (v3200 >> 0x20)
   t22 = (v3202 >> (zext<64>(extract<7:0>(v3193)) & 0x3f))
   t23 = (v3209 ^ v3187)
   t24 = (v3216 * v3165)
   t25 = (v3223 ^ v3137)
   t26 = concat(0x0, ((v3260 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3264)
   t28 = (v3276 ^ v3274)
   t29 = (v3278 * v3274)
   t30 = (v3289 >> 0x3c)
   t31 = (v3298 >> 0x20)
   t32 = (v3300 >> (zext<64>(extract<7:0>(v3291)) & 0x3f))
   t33 = (v3307 ^ v3285)
   t34 = (v3314 * v3274)
   t35 = zext<?>(v3327)
   t36 = (v3321 ^ v3137)
   t37 = concat(0x0, ((v3359 == 1) ? 0x1 : 0x0))
   t38 = (v3378 ^ v3376)
   t39 = (v3382 * v3376)
   t40 = (v3393 >> 0x3c)
   t41 = (v3402 >> 0x20)
   t42 = (v3404 >> (zext<64>(extract<7:0>(v3395)) & 0x3f))
   t43 = (v3411 ^ v3389)
   t44 = (v3418 * v3376)
   t45 = (v3431 ^ v3429)
   t46 = (v3435 * v3429)
   t47 = (v3446 >> 0x3c)
   t48 = (v3455 >> 0x20)
   t49 = (v3457 >> (zext<64>(extract<7:0>(v3448)) & 0x3f))
   t50 = (v3464 ^ v3442)
   t51 = (v3471 * v3429)
   t52 = zext<?>(v3482)
   t53 = (v3478 ^ v3425)
   t54 = (v3508 ^ v3501)
   t55 = concat(0x0, ((v3522 == 0) ? 0x1 : 0x0))
   t56 = (v3539 ^ v3537)
   t57 = (v3554 * v3537)
   t58 = (v3565 >> 0x3c)
   t59 = (v3574 >> 0x20)
   t60 = (v3576 >> (zext<64>(extract<7:0>(v3567)) & 0x3f))
   t61 = (v3583 ^ v3561)
   t62 = (v3590 * v3537)
   t63 = (v3597 ^ v3425)
   t64 = (v3619 ^ v3601)
   t65 = concat(0x0, ((v3633 == 0) ? 0x1 : 0x0))
   t66 = (v3628 | v3517)
   t67 = concat(0x0, ((v3660 == 1) ? 0x1 : 0x0))
   t68 = (v3666 ^ v3664)
   t69 = (v3668 * v3664)
   t70 = (v3679 >> 0x3c)
   t71 = (v3688 >> 0x20)
   t72 = (v3690 >> (zext<64>(extract<7:0>(v3681)) & 0x3f))
   t73 = (v3697 ^ v3675)
   t74 = (v3704 * v3664)
   t75 = (v3711 ^ v3425)
   t76 = concat(0x0, ((v3744 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, ((v3744 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3794)
   t79 = (v4544 | v3635)
   t80 = (v3746 | v4546)
   t81 = (v4553 | v4646)
   t82 = (v4685 * v4678)
   t83 = (v4691 + v4687)
   t84 = (v4693 * 0x600000000400)
   t85 = (v4856 * v4858)
   t86 = (v4864 * v4858)
   t87 = (v4866 + v4870)
   t88 = (v4906 * v3795)
   t89 = (v4929 - v4914)
   t90 = (v4802 + v4931)
   t91 = concat(extract<63:8>(v4880), 0x1)
   t92 = zext<?>(v5091)
   t93 = zext<?>(v5094)
   t94 = zext<?>(v5102)
   t95 = zext<?>(v5105)
   t96 = zext<?>(v5113)
   t97 = zext<?>(v5116)
   t98 = zext<?>(v5125)
   t99 = (v5142 >> 0x19)
  t100 = zext<?>(v5162)
  t101 = zext<?>(v5165)
  t102 = concat(0x0, (((~(v5182) & ~(v5186)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5190)
  t104 = zext<?>(v5199)
  t105 = zext<?>(v5202)
  t106 = zext<?>(v5220)
  t107 = (v5221 << 0x19)
  t108 = (v5126 | v5231)
  t109 = zext<?>(v5245)
  t110 = (v5260 >> 0x32)
  t111 = zext<?>(v5277)
  t112 = concat(extract<63:16>(v5278), ((extract<15:0>(v5262) + 0x316a) + zext<?>(v5271)))
  t113 = concat(0x0, (((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, ((v5317 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5321)
  t116 = zext<?>(v5329)
  t117 = zext<?>(v5337)
  t118 = (v5338 << 0x32)
  t119 = (v5238 & v5353)
  t120 = (v5355 | v5346)
  t121 = (v5369 - v5362)
  t122 = concat(extract<63:8>(v5346), v4892)
  t123 = zext<?>(v5438)
  t124 = zext<?>(v5441)
  t125 = zext<?>(v5449)
  t126 = zext<?>(v5452)
  t127 = zext<?>(v5461)
  t128 = concat(0x0, (((~(v5487) & ~(v5491)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5495)
  t130 = zext<?>(v5504)
  t131 = zext<?>(v5513)
  t132 = concat(0x0, ((v5530 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5538)
  t134 = (v5547 << 0x19)
  t135 = (v5462 | v5549)
  t136 = zext<?>(v5570)
  t137 = concat(0x0, (((~(v5588) & ~(v5592)) == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v5608 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5612)
  t140 = zext<?>(v5620)
  t141 = concat(0x0, ((v5640 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5644)
  t143 = zext<?>(v5652)
  t144 = zext<?>(v5661)
  t145 = (v5556 & v5670)
  t146 = (v5662 << 0x32)
  t147 = (v5672 | v5679)
  t148 = (v5693 - v5686)
  t149 = (v5718 * v4735)
  t150 = zext<?>(v5724)
  t151 = concat(extract<63:8>(v5725), (v4892 & extract<7:0>(v5720)))
  t152 = zext<?>(v5734)
  t153 = zext<?>(v5741)
  t154 = concat(extract<63:8>(v5735), (extract<7:0>((v5385 + v5720)) - extract<7:0>((v5727 + v5727))))
  t155 = zext<?>(v5752)
  t156 = concat(extract<63:8>(v5753), 0x1b)
  t157 = zext<?>(v5762)
  t158 = zext<?>(v5765)
  t159 = concat(extract<63:8>(v5766), (extract<7:0>(v5765) & 0x1b))
  t160 = zext<?>(v5780)
  t161 = concat(extract<63:8>(v5781), (extract<7:0>(v5737) & 0x7))
  t162 = concat(extract<63:8>(v5739), (extract<7:0>((v5385 + v5720)) & 0x7))
  t163 = zext<?>(v5797)
  t164 = concat(extract<63:8>(v5798), 0xd)
  t165 = zext<?>(v5807)
  t166 = zext<?>(v5823)
  t167 = zext<?>(v5831)
  t168 = concat(extract<63:8>(v5824), (extract<7:0>(v5823) & 0x7))
  t169 = concat(0x0, (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v5735), ((extract<7:0>((v5385 + v5720)) - extract<7:0>((v5727 + v5727))) & 0x7))
  t171 = concat(extract<63:8>(v5739), (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0))
  t172 = concat(extract<63:8>(v5832), (extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)))
  t173 = zext<?>(v5876)
  t174 = concat(extract<63:8>(v5832), ((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)))
  t175 = concat(extract<63:8>(v5832), (((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)))
  t176 = zext<?>(v5895)
  t177 = concat(extract<63:8>(v5832), ((((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) << 0x3))
  t178 = concat(extract<63:8>(v5832), (((((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v5385 + v5720)) - extract<7:0>((v5727 + v5727))) & 0x7)))
  t179 = concat(extract<63:8>(v5877), ((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) & 0x7))
  t180 = concat(extract<63:8>(v5896), ((((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) & 0x7))
  t181 = concat(extract<63:8>(v5346), 0x1)
  t182 = zext<?>(v5933)
  t183 = concat(extract<63:8>(v5934), (extract<7:0>(v5810) >> 0x6))
  t184 = concat(extract<63:8>(v5725), ((v4892 & extract<7:0>(v5720)) >> 0x5))
  t185 = concat(extract<63:8>(v5824), (((~(v5952) & ~(v5956)) == 1) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v5798), (0xd + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)))
  t187 = concat(extract<63:8>(v5798), ((v5973 == 1) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v5798), (((v5973 == 1) ? 0x1 : 0x0) & (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)))
  t189 = concat(extract<63:8>(v5798), ((((v5973 == 1) ? 0x1 : 0x0) & (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) | (((~(v5952) & ~(v5956)) == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v5877), (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0))
  t191 = concat(extract<63:8>(v5766), ((extract<7:0>(v5765) & 0x1b) + (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v5766), -(((extract<7:0>(v5765) & 0x1b) + (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0))))
  t193 = concat(extract<63:8>(v5766), ((v6022 == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v5766), (((v6022 == 1) ? 0x1 : 0x0) & (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v5766), ((((v6022 == 1) ? 0x1 : 0x0) & (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) | (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v5766), (((((v6022 == 1) ? 0x1 : 0x0) & (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) | (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0)) + ((v4892 & extract<7:0>(v5720)) >> 0x5)))
  t197 = concat(extract<63:8>(v5934), ((extract<7:0>(v5810) >> 0x6) + 0x1))
  t198 = concat(extract<63:8>(v5934), (((extract<7:0>(v5810) >> 0x6) + 0x1) + ((((v5973 == 1) ? 0x1 : 0x0) & (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) | (((~(v5952) & ~(v5956)) == 1) ? 0x1 : 0x0))))
  t199 = concat(extract<63:8>(v5934), ((((extract<7:0>(v5810) >> 0x6) + 0x1) + ((((v5973 == 1) ? 0x1 : 0x0) & (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) | (((~(v5952) & ~(v5956)) == 1) ? 0x1 : 0x0))) - (((((v6022 == 1) ? 0x1 : 0x0) & (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) | (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0)) + ((v4892 & extract<7:0>(v5720)) >> 0x5))))
  t200 = concat(extract<63:8>(v5934), (((((extract<7:0>(v5810) >> 0x6) + 0x1) + ((((v5973 == 1) ? 0x1 : 0x0) & (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) | (((~(v5952) & ~(v5956)) == 1) ? 0x1 : 0x0))) - (((((v6022 == 1) ? 0x1 : 0x0) & (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) | (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0)) + ((v4892 & extract<7:0>(v5720)) >> 0x5))) << 0x6))
  t201 = concat(extract<63:8>(v5832), ((((((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v5385 + v5720)) - extract<7:0>((v5727 + v5727))) & 0x7)) & 0x3f))
  t202 = concat(extract<63:8>(v5832), (((((((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v5385 + v5720)) - extract<7:0>((v5727 + v5727))) & 0x7)) & 0x3f) | (((((extract<7:0>(v5810) >> 0x6) + 0x1) + ((((v5973 == 1) ? 0x1 : 0x0) & (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) | (((~(v5952) & ~(v5956)) == 1) ? 0x1 : 0x0))) - (((((v6022 == 1) ? 0x1 : 0x0) & (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) | (((~(v5993) & ~(v5997)) == 1) ? 0x1 : 0x0)) + ((v4892 & extract<7:0>(v5720)) >> 0x5))) << 0x6)))
  t203 = (v6176 * v6168)
  t204 = (v6227 + v6178)
  t205 = (v6451 ^ v6470)
  t206 = (v6472 * v6470)
  t207 = (v6483 >> 0x3c)
  t208 = (v6492 >> 0x20)
  t209 = (v6494 >> (zext<64>(extract<7:0>(v6485)) & 0x3f))
  t210 = (v6501 ^ v6479)
  t211 = (v6508 * v6470)
  t212 = (v6557 ^ v3425)
  t213 = (v6597 + v6561)
  t214 = (v6599 * v6607)
  t215 = (v6613 - v6609)
  t216 = (v6625 + v6609)
  t217 = (v6590 - v6629)
  t218 = (v6645 + v6637)
  t219 = (v6663 ^ v6661)
  t220 = (v6665 * v6661)
  t221 = (v6676 >> 0x3c)
  t222 = (v6685 >> 0x20)
  t223 = (v6687 >> (zext<64>(extract<7:0>(v6678)) & 0x3f))
  t224 = (v6694 ^ v6672)
  t225 = (v6709 * v6661)
  t226 = (v6716 ^ v3137)
  t227 = (v6738 - v6701)
  t228 = (v6754 - v6701)
  t229 = (v6772 + v6764)
  t230 = (v6867 - v6701)
  t231 = (v6893 - v6859)
  t232 = (v6917 + v6909)
  t233 = (v6859 + v4722)
  t234 = (v6935 + v6949)
  t235 = zext<?>(v7007)
  t236 = (v7025 * v7008)
  t237 = (v7017 * v6607)
  t238 = (v7043 - v7037)
  t239 = (v7057 + v7049)
  t240 = (v7033 + v7049)
  t241 = (v7084 + v7059)
  t242 = (v7027 + v7059)
  t243 = (v7111 - v7094)
  t244 = (v7067 - v7094)
  t245 = (v7147 + v7139)
  t246 = (v7059 + v4735)
  t247 = (v7037 + v7167)
  t248 = (v7157 - v7094)
  t249 = (v7171 + v7094)
  t250 = (v7231 + v7223)
  t251 = (v4931 + v6451)
  t252 = (v7290 - v7286)
  t253 = (v7286 + v4914)
  t254 = (v7308 + v7300)
  t255 = concat(extract<63:8>(v7841), 0x0)
  t256 = zext<?>(v8052)
  t257 = zext<?>(v8163)
  t258 = (v8255 + v3077)
  t259 = (v8291 - v8283)
  t260 = (v8301 + v8293)
  t261 = (v8317 - v8271)
  t262 = (v8347 + v8251)
  t263 = (v8412 + v6561)
  t264 = (v8414 * v8422)
  t265 = (v8428 - v8424)
  t266 = (v8452 - v8444)
  t267 = (v8462 + v8454)
  t268 = (v8476 - v8444)
  t269 = (v8500 - v8444)
  t270 = (v8528 + v8526)
  t271 = (v8444 + v4722)
  t272 = (v8562 + v8554)
  t273 = (v8597 * v8422)
  t274 = (v8603 * v8422)
  t275 = (v8609 + v8605)
  t276 = (v8605 - v8619)
  t277 = (v8631 + v8623)
  t278 = (v8653 + v8645)
  t279 = (v8655 + 0xc73fb)
  t280 = (v8690 + v8682)
  t281 = (v8712 + v8704)
  t282 = (v8599 + v4763)
  t283 = (v8726 + v8619)
  t284 = (v8774 + v8766)
  t285 = (v8776 + v6959)
  t286 = (v8960 * v8958)
  t287 = (v8966 >> 0x20)
  t288 = (v8975 >> 0x3c)
  t289 = (v8968 >> (zext<64>(extract<7:0>(v8977)) & 0x3f))
  t290 = (v8984 ^ v8962)
  t291 = (v8991 * v8958)
  t292 = (v8998 ^ v8826)
  t293 = (v9022 * v9002)
  t294 = (v9028 ^ v8826)
  t295 = (v9030 ^ v9024)
  t296 = (v9002 * v8956)
  t297 = (v9048 - v9044)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<63:56>(v3005)
  t383 = extract<55:48>(v3005)
  t384 = extract<47:40>(v3005)
  t385 = extract<39:32>(v3005)
  t386 = extract<31:24>(v3005)
  t387 = extract<23:16>(v3005)
  t388 = extract<15:8>(v3005)
  t389 = (v3130 - v3139)
  t390 = ((v3154 == 1) ? 0x1 : 0x0)
  t391 = extract<31:0>(v3156)
  t392 = extract<63:56>(v3077)
  t393 = extract<55:48>(v3077)
  t394 = extract<47:40>(v3077)
  t395 = extract<39:32>(v3077)
  t396 = extract<31:24>(v3077)
  t397 = extract<23:16>(v3077)
  t398 = extract<15:8>(v3077)
  t399 = extract<63:56>(v3137)
  t400 = extract<55:48>(v3137)
  t401 = extract<47:40>(v3137)
  t402 = extract<39:32>(v3137)
  t403 = extract<31:24>(v3137)
  t404 = extract<23:16>(v3137)
  t405 = extract<15:8>(v3137)
  t406 = (v3238 - v3245)
  t407 = extract<31:0>(v3262)
  t408 = ((v3260 == 1) ? 0x1 : 0x0)
  t409 = (v3264 & extract<31:0>(v3156))
  t410 = (v3337 - v3344)
  t411 = (v3327 & extract<31:0>(v3361))
  t412 = extract<63:56>(v3483)
  t413 = extract<55:48>(v3483)
  t414 = extract<47:40>(v3483)
  t415 = extract<39:32>(v3483)
  t416 = extract<31:24>(v3482)
  t417 = extract<23:16>(v3482)
  t418 = extract<15:8>(v3482)
  t419 = extract<63:56>(v3433)
  t420 = extract<55:48>(v3433)
  t421 = extract<47:40>(v3433)
  t422 = extract<39:32>(v3433)
  t423 = extract<31:24>(v3433)
  t424 = extract<23:16>(v3433)
  t425 = extract<15:8>(v3433)
  t426 = extract<63:56>(v3425)
  t427 = extract<55:48>(v3425)
  t428 = extract<47:40>(v3425)
  t429 = extract<39:32>(v3425)
  t430 = extract<31:24>(v3425)
  t431 = extract<23:16>(v3425)
  t432 = extract<15:8>(v3425)
  t433 = (v3715 - v3722)
  t434 = (extract<31:0>(v3750) & extract<31:0>(v3662))
  t435 = extract<63:56>(v3795)
  t436 = extract<55:48>(v3795)
  t437 = extract<47:40>(v3795)
  t438 = extract<39:32>(v3795)
  t439 = extract<31:24>(v3794)
  t440 = extract<23:16>(v3794)
  t441 = extract<15:8>(v3794)
  t442 = extract<63:56>(v4705)
  t443 = extract<55:48>(v4705)
  t444 = extract<47:40>(v4705)
  t445 = extract<39:32>(v4705)
  t446 = extract<31:24>(v4705)
  t447 = extract<23:16>(v4705)
  t448 = extract<15:8>(v4705)
  t449 = extract<63:56>(v4735)
  t450 = extract<55:48>(v4735)
  t451 = extract<47:40>(v4735)
  t452 = extract<39:32>(v4735)
  t453 = extract<31:24>(v4735)
  t454 = extract<23:16>(v4735)
  t455 = extract<15:8>(v4735)
  t456 = extract<63:56>(v4748)
  t457 = extract<55:48>(v4748)
  t458 = extract<47:40>(v4748)
  t459 = extract<39:32>(v4748)
  t460 = extract<31:24>(v4748)
  t461 = extract<23:16>(v4748)
  t462 = extract<15:8>(v4748)
  t463 = extract<63:56>(v4914)
  t464 = extract<55:48>(v4914)
  t465 = extract<47:40>(v4914)
  t466 = extract<39:32>(v4914)
  t467 = extract<31:24>(v4914)
  t468 = extract<23:16>(v4914)
  t469 = extract<15:8>(v4914)
  t470 = extract<63:56>(v4931)
  t471 = extract<55:48>(v4931)
  t472 = extract<47:40>(v4931)
  t473 = extract<39:32>(v4931)
  t474 = extract<31:24>(v4931)
  t475 = extract<23:16>(v4931)
  t476 = extract<15:8>(v4931)
  t477 = extract<63:56>(v4950)
  t478 = extract<55:48>(v4950)
  t479 = extract<47:40>(v4950)
  t480 = extract<39:32>(v4950)
  t481 = extract<31:24>(v4950)
  t482 = extract<23:16>(v4950)
  t483 = extract<15:8>(v4950)
  t484 = extract<31:0>(v5089)
  t485 = (v5091 & 0x1ffffff)
  t486 = extract<31:0>((v5085 + v5089))
  t487 = (v5102 & 0x1ffffff)
  t488 = (v5113 + 0x3c)
  t489 = (v5116 & 0x1ffffff)
  t490 = extract<31:0>(v5144)
  t491 = (v5162 & 0x1ffffff)
  t492 = (v5094 - v5105)
  t493 = (0xd4c6209c + extract<31:0>(v5188))
  t494 = extract<31:0>((v5191 + v5144))
  t495 = (v5199 & 0x1ffffff)
  t496 = (v5125 - v5105)
  t497 = ((v5190 + extract<31:0>(v5144)) + zext<?>(v5212))
  t498 = (v5220 & 0x1ffffff)
  t499 = (v5245 - v5202)
  t500 = extract<31:0>(v5262)
  t501 = (v5165 - v5202)
  t502 = (v5190 & 0x1ffffff)
  t503 = (extract<31:0>(v5319) & extract<31:0>(v5188))
  t504 = (v5321 | extract<31:0>(v5303))
  t505 = (v5329 + extract<31:0>(v5280))
  t506 = extract<31:0>((v5436 + v5089))
  t507 = (v5438 & 0x1ffffff)
  t508 = (v5449 + 0x3c)
  t509 = (v5452 & 0x1ffffff)
  t510 = (v5094 - v5441)
  t511 = (0xd4c6209c + extract<31:0>(v5493))
  t512 = (extract<31:0>(v5144) + v5495)
  t513 = (0x1ffffff & v5504)
  t514 = (v5461 - 0x3c)
  t515 = (v5504 + extract<31:0>(v5536))
  t516 = (0x316a + extract<31:0>(v5262))
  t517 = (v5165 - v5513)
  t518 = (v5495 & 0x1ffffff)
  t519 = (extract<31:0>(v5610) & extract<31:0>(v5493))
  t520 = (v5612 | extract<31:0>(v5594))
  t521 = (v5538 & 0x1ffffff)
  t522 = (extract<31:0>(v5642) & extract<31:0>(v5536))
  t523 = (v5644 + v5570)
  t524 = (v5652 + v5620)
  t525 = extract<63:56>(v5703)
  t526 = extract<55:48>(v5703)
  t527 = extract<47:40>(v5703)
  t528 = extract<39:32>(v5703)
  t529 = extract<31:24>(v5703)
  t530 = extract<23:16>(v5703)
  t531 = extract<15:8>(v5703)
  t532 = extract<31:0>(v5385)
  t533 = extract<31:0>((v5385 + v5720))
  t534 = extract<31:0>((v5727 + v5727))
  t535 = extract<31:0>(v5737)
  t536 = (v5762 >> 0x2)
  t537 = extract<63:56>(v5737)
  t538 = extract<55:48>(v5737)
  t539 = extract<47:40>(v5737)
  t540 = extract<39:32>(v5737)
  t541 = extract<31:24>(v5737)
  t542 = extract<23:16>(v5737)
  t543 = extract<15:8>(v5737)
  t544 = (v5807 >> 0x3)
  t545 = extract<31:0>((v5800 + v5824))
  t546 = ((extract<7:0>(v5737) & 0x7) - (extract<7:0>((v5385 + v5720)) & 0x7))
  t547 = (((extract<7:0>((v5385 + v5720)) - extract<7:0>((v5727 + v5727))) & 0x7) - (extract<7:0>((v5385 + v5720)) & 0x7))
  t548 = extract<31:0>(v5868)
  t549 = extract<31:0>(v5887)
  t550 = extract<31:0>(v5810)
  t551 = ((extract<7:0>(v5823) & 0x7) - ((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) & 0x7))
  t552 = ((0xd + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) & 0x7)
  t553 = (((((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) - (extract<7:0>(v5765) & 0x1b)) - (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v5800 + v5824)) + (((~(v5843) & ~(v5847)) == 1) ? 0x1 : 0x0)) & 0x7))
  t554 = (-(((extract<7:0>(v5765) & 0x1b) + (((~(v5860) & ~(v5864)) == 1) ? 0x1 : 0x0))) & 0x7)
  t555 = extract<63:56>((v4931 + v6451))
  t556 = extract<55:48>((v4931 + v6451))
  t557 = extract<47:40>((v4931 + v6451))
  t558 = extract<39:32>((v4931 + v6451))
  t559 = extract<31:24>((v4931 + v6451))
  t560 = extract<23:16>((v4931 + v6451))
  t561 = extract<15:8>((v4931 + v6451))
  t562 = extract<63:56>(v6561)
  t563 = extract<55:48>(v6561)
  t564 = extract<47:40>(v6561)
  t565 = extract<39:32>(v6561)
  t566 = extract<31:24>(v6561)
  t567 = extract<23:16>(v6561)
  t568 = extract<15:8>(v6561)
  t569 = extract<63:56>(v6720)
  t570 = extract<55:48>(v6720)
  t571 = extract<47:40>(v6720)
  t572 = extract<39:32>(v6720)
  t573 = extract<31:24>(v6720)
  t574 = extract<23:16>(v6720)
  t575 = extract<15:8>(v6720)
  t576 = extract<63:56>(v6959)
  t577 = extract<55:48>(v6959)
  t578 = extract<47:40>(v6959)
  t579 = extract<39:32>(v6959)
  t580 = extract<31:24>(v6959)
  t581 = extract<23:16>(v6959)
  t582 = extract<15:8>(v6959)
  t583 = (extract<31:0>(v7005) >> 0xc)
  t584 = extract<63:56>(v7265)
  t585 = extract<55:48>(v7265)
  t586 = extract<47:40>(v7265)
  t587 = extract<39:32>(v7265)
  t588 = extract<31:24>(v7265)
  t589 = extract<23:16>(v7265)
  t590 = extract<15:8>(v7265)
  t591 = extract<63:56>(v7344)
  t592 = extract<55:48>(v7344)
  t593 = extract<47:40>(v7344)
  t594 = extract<39:32>(v7344)
  t595 = extract<31:24>(v7344)
  t596 = extract<23:16>(v7344)
  t597 = extract<15:8>(v7344)
  t598 = extract<63:56>(v7802)
  t599 = extract<55:48>(v7802)
  t600 = extract<47:40>(v7802)
  t601 = extract<39:32>(v7802)
  t602 = extract<31:24>(v7802)
  t603 = extract<23:16>(v7802)
  t604 = extract<15:8>(v7802)
  t605 = extract<63:56>(v7815)
  t606 = extract<55:48>(v7815)
  t607 = extract<47:40>(v7815)
  t608 = extract<39:32>(v7815)
  t609 = extract<31:24>(v7815)
  t610 = extract<23:16>(v7815)
  t611 = extract<15:8>(v7815)
  t612 = extract<63:56>(v7828)
  t613 = extract<55:48>(v7828)
  t614 = extract<47:40>(v7828)
  t615 = extract<39:32>(v7828)
  t616 = extract<31:24>(v7828)
  t617 = extract<23:16>(v7828)
  t618 = extract<15:8>(v7828)
  t619 = extract<63:56>(v7841)
  t620 = extract<55:48>(v7841)
  t621 = extract<47:40>(v7841)
  t622 = extract<39:32>(v7841)
  t623 = extract<31:24>(v7841)
  t624 = extract<23:16>(v7841)
  t625 = extract<15:8>(v7841)
  t626 = extract<63:56>(v7406)
  t627 = extract<55:48>(v7406)
  t628 = extract<47:40>(v7406)
  t629 = extract<39:32>(v7406)
  t630 = extract<31:24>(v7406)
  t631 = extract<23:16>(v7406)
  t632 = extract<15:8>(v7406)
  t633 = (extract<31:0>(v8161) & extract<31:0>(v3156))
  t634 = extract<63:56>(v8578)
  t635 = extract<55:48>(v8578)
  t636 = extract<47:40>(v8578)
  t637 = extract<39:32>(v8578)
  t638 = extract<31:24>(v8578)
  t639 = extract<23:16>(v8578)
  t640 = extract<15:8>(v8578)
  t641 = extract<63:56>(v8832)
  t642 = extract<55:48>(v8832)
  t643 = extract<47:40>(v8832)
  t644 = extract<39:32>(v8832)
  t645 = extract<31:24>(v8832)
  t646 = extract<23:16>(v8832)
  t647 = extract<15:8>(v8832)
  t648 = extract<63:56>(v8840)
  t649 = extract<55:48>(v8840)
  t650 = extract<47:40>(v8840)
  t651 = extract<39:32>(v8840)
  t652 = extract<31:24>(v8840)
  t653 = extract<23:16>(v8840)
  t654 = extract<15:8>(v8840)
  t655 = extract<63:56>(v8872)
  t656 = extract<55:48>(v8872)
  t657 = extract<47:40>(v8872)
  t658 = extract<39:32>(v8872)
  t659 = extract<31:24>(v8872)
  t660 = extract<23:16>(v8872)
  t661 = extract<15:8>(v8872)
  t662 = extract<63:56>(v8870)
  t663 = extract<55:48>(v8870)
  t664 = extract<47:40>(v8870)
  t665 = extract<39:32>(v8870)
  t666 = extract<31:24>(v8870)
  t667 = extract<23:16>(v8870)
  t668 = extract<15:8>(v8870)
  t669 = extract<7:0>(v9050)
  t670 = (0x2 * extract<7:0>(v9050))
  t671 = (0x3 * extract<7:0>(v9050))
  t672 = (0x4 * extract<7:0>(v9050))
  t673 = (0x5 * extract<7:0>(v9050))
  t674 = (0x6 * extract<7:0>(v9050))
  t675 = (0x7 * extract<7:0>(v9050))
  t676 = (0x8 * extract<7:0>(v9050))
  t677 = (0x9 * extract<7:0>(v9050))
  t678 = (0xa * extract<7:0>(v9050))
  t679 = (0xb * extract<7:0>(v9050))
  t680 = (0xc * extract<7:0>(v9050))
  t681 = (0xd * extract<7:0>(v9050))
  t682 = (0xe * extract<7:0>(v9050))
  t683 = (0xf * extract<7:0>(v9050))
  t684 = (0x10 * extract<7:0>(v9050))
  t685 = (0x11 * extract<7:0>(v9050))
  t686 = (0x12 * extract<7:0>(v9050))
  t687 = (0x13 * extract<7:0>(v9050))
  t688 = (0x14 * extract<7:0>(v9050))
  t689 = (0x15 * extract<7:0>(v9050))
  t690 = (0x16 * extract<7:0>(v9050))
  t691 = (0x17 * extract<7:0>(v9050))
  t692 = (0x18 * extract<7:0>(v9050))
  t693 = (0x19 * extract<7:0>(v9050))
  t694 = (0x1a * extract<7:0>(v9050))
  t695 = (0x1b * extract<7:0>(v9050))
  t696 = (0x1c * extract<7:0>(v9050))
  t697 = (0x1d * extract<7:0>(v9050))
  t698 = (0x1e * extract<7:0>(v9050))
  t699 = (0x1f * extract<7:0>(v9050))
  t700 = (0x20 * extract<7:0>(v9050))
  t701 = (0x21 * extract<7:0>(v9050))
  t702 = (0x22 * extract<7:0>(v9050))
  t703 = (0x23 * extract<7:0>(v9050))
  t704 = (0x24 * extract<7:0>(v9050))
  t705 = (0x25 * extract<7:0>(v9050))
  t706 = (0x26 * extract<7:0>(v9050))
  t707 = (0x27 * extract<7:0>(v9050))
  t708 = (0x28 * extract<7:0>(v9050))
  t709 = (0x29 * extract<7:0>(v9050))
  t710 = (0x2a * extract<7:0>(v9050))
  t711 = (0x2b * extract<7:0>(v9050))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427338c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428a4506: mov rbp, rsp
    rbp = v2770;

    // 0x1428a4510: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1428a4531: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1428a4555: mov rax, rdx
    rax = v2792;

    // 0x1428a456a: add rax, rdx
    rax = v2862;

    // 0x1428a456d: imul rax, rcx
    rax = v2864;

    // 0x1428a4575: mov r11, rcx
    r11 = v2841;

    // 0x1428a45da: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428a45f3: imul rax, rcx
    rax = t1;

    // 0x1428a4601: mov rsi, rax
    rsi = v3020;

    // 0x1428a4604: mov r8, rax
    r8 = v3020;

    // 0x1428a4607: xor rsi, rdx
    rsi = t2;

    // 0x1428a460a: imul rsi, rdx
    rsi = t3;

    // 0x1428a460e: mov rcx, rsi
    rcx = v3037;

    // 0x1428a4611: shr rcx, 0x3c
    rcx = t4;

    // 0x1428a4615: mov rax, rsi
    rax = v3037;

    // 0x1428a4618: shr rax, 0x20
    rax = t5;

    // 0x1428a461c: shr rax, cl
    rax = t6;

    // 0x1428a461f: xor rax, rsi
    rax = t7;

    // 0x1428a462c: mov rdi, r8
    rdi = v3028;

    // 0x1428a462f: mov r10, r8
    r10 = v3028;

    // 0x1428a4632: xor rdi, rsi
    rdi = t8;

    // 0x1428a4635: imul rdi, rsi
    rdi = t9;

    // 0x1428a4639: mov rcx, rdi
    rcx = v3086;

    // 0x1428a463c: shr rcx, 0x3c
    rcx = t10;

    // 0x1428a4640: mov r8, rdi
    r8 = v3086;

    // 0x1428a4643: shr r8, 0x20
    r8 = t11;

    // 0x1428a4647: shr r8, cl
    r8 = t12;

    // 0x1428a464a: imul rax, rdx
    rax = t13;

    // 0x1428a464e: xor r8, rdi
    r8 = t14;

    // 0x1428a4651: imul r8, rsi
    r8 = t15;

    // 0x1428a4655: xor r8, rax
    r8 = t16;

    // 0x1428a4658: mov r9, rax
    r9 = v3115;

    // 0x1428a466a: sete al
    rax = t17;

    // 0x1428a4684: mov rsi, r10
    rsi = v3077;

    // 0x1428a4687: xor rsi, rdx
    rsi = t18;

    // 0x1428a468a: imul rsi, rdx
    rsi = t19;

    // 0x1428a468e: mov rcx, rsi
    rcx = v3187;

    // 0x1428a4691: shr rcx, 0x3c
    rcx = t20;

    // 0x1428a4695: mov rdi, rsi
    rdi = v3187;

    // 0x1428a4698: shr rdi, 0x20
    rdi = t21;

    // 0x1428a469c: shr rdi, cl
    rdi = t22;

    // 0x1428a469f: xor rdi, rsi
    rdi = t23;

    // 0x1428a46a2: imul rdi, rdx
    rdi = t24;

    // 0x1428a46aa: xor rdi, r9
    rdi = t25;

    // 0x1428a46bc: sete dl
    rdx = t26;

    // 0x1428a46bf: mov ebx, edx
    rbx = t27;

    // 0x1428a46d1: mov rsi, r10
    rsi = v3077;

    // 0x1428a46d4: xor rsi, rdx
    rsi = t28;

    // 0x1428a46d7: imul rsi, rdx
    rsi = t29;

    // 0x1428a46db: mov rcx, rsi
    rcx = v3285;

    // 0x1428a46de: shr rcx, 0x3c
    rcx = t30;

    // 0x1428a46e2: mov rdi, rsi
    rdi = v3285;

    // 0x1428a46e5: shr rdi, 0x20
    rdi = t31;

    // 0x1428a46e9: shr rdi, cl
    rdi = t32;

    // 0x1428a46ec: xor rdi, rsi
    rdi = t33;

    // 0x1428a46ef: imul rdi, rdx
    rdi = t34;

    // 0x1428a46f3: mov ecx, ebx
    rcx = t27;

    // 0x1428a46f5: and ecx, eax
    rcx = t35;

    // 0x1428a46f7: mov r10, rcx
    r10 = v3328;

    // 0x1428a46fa: xor rdi, r9
    rdi = t36;

    // 0x1428a470c: sete al
    rax = t37;

    // 0x1428a4716: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428a4725: mov rsi, rcx
    rsi = v3374;

    // 0x1428a4728: mov r8, rcx
    r8 = v3374;

    // 0x1428a472b: xor rsi, rdx
    rsi = t38;

    // 0x1428a472e: imul rsi, rdx
    rsi = t39;

    // 0x1428a4732: mov rcx, rsi
    rcx = v3389;

    // 0x1428a4735: shr rcx, 0x3c
    rcx = t40;

    // 0x1428a4739: mov rdi, rsi
    rdi = v3389;

    // 0x1428a473c: shr rdi, 0x20
    rdi = t41;

    // 0x1428a4740: shr rdi, cl
    rdi = t42;

    // 0x1428a4743: xor rdi, rsi
    rdi = t43;

    // 0x1428a4746: imul rdi, rdx
    rdi = t44;

    // 0x1428a4754: mov rsi, r8
    rsi = v3380;

    // 0x1428a4757: mov r9, r8
    r9 = v3380;

    // 0x1428a475a: xor rsi, rdx
    rsi = t45;

    // 0x1428a475d: imul rsi, rdx
    rsi = t46;

    // 0x1428a4761: mov rcx, rsi
    rcx = v3442;

    // 0x1428a4764: shr rcx, 0x3c
    rcx = t47;

    // 0x1428a4768: mov r8, rsi
    r8 = v3442;

    // 0x1428a476b: shr r8, 0x20
    r8 = t48;

    // 0x1428a476f: shr r8, cl
    r8 = t49;

    // 0x1428a4772: xor r8, rsi
    r8 = t50;

    // 0x1428a4775: imul r8, rdx
    r8 = t51;

    // 0x1428a4779: and r10d, eax
    r10 = t52;

    // 0x1428a4780: xor r8, rdi
    r8 = t53;

    // 0x1428a478f: xor rsi, r8
    rsi = t54;

    // 0x1428a4792: setne cl
    rcx = t55;

    // 0x1428a47a3: mov r8, r9
    r8 = v3433;

    // 0x1428a47a6: mov r10, r9
    r10 = v3433;

    // 0x1428a47ad: xor r8, rdx
    r8 = t56;

    // 0x1428a47b0: imul r8, rdx
    r8 = t57;

    // 0x1428a47b4: mov rcx, r8
    rcx = v3561;

    // 0x1428a47b7: shr rcx, 0x3c
    rcx = t58;

    // 0x1428a47bb: mov r9, r8
    r9 = v3561;

    // 0x1428a47be: shr r9, 0x20
    r9 = t59;

    // 0x1428a47c2: shr r9, cl
    r9 = t60;

    // 0x1428a47c5: xor r9, r8
    r9 = t61;

    // 0x1428a47c8: imul r9, rdx
    r9 = t62;

    // 0x1428a47cc: xor r9, rdi
    r9 = t63;

    // 0x1428a47df: xor rcx, r9
    rcx = t64;

    // 0x1428a47e2: setne dl
    rdx = t65;

    // 0x1428a47eb: or rcx, rsi
    rcx = t66;

    // 0x1428a47ee: sete dl
    rdx = t67;

    // 0x1428a47fb: mov r8, r10
    r8 = v3541;

    // 0x1428a47fe: xor r8, rsi
    r8 = t68;

    // 0x1428a4801: imul r8, rsi
    r8 = t69;

    // 0x1428a4805: mov rcx, r8
    rcx = v3675;

    // 0x1428a4808: shr rcx, 0x3c
    rcx = t70;

    // 0x1428a480c: mov r9, r8
    r9 = v3675;

    // 0x1428a480f: shr r9, 0x20
    r9 = t71;

    // 0x1428a4813: shr r9, cl
    r9 = t72;

    // 0x1428a4816: xor r9, r8
    r9 = t73;

    // 0x1428a4819: imul r9, rsi
    r9 = t74;

    // 0x1428a481d: xor r9, rdi
    r9 = t75;

    // 0x1428a4832: setne r13b
    r13 = t76;

    // 0x1428a4836: sete sil
    rsi = t77;

    // 0x1428a483a: mov rax, rsi
    rax = v3748;

    // 0x1428a4847: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2792;

    // 0x1428a484b: mov r9, rbx
    r9 = v3754;

    // 0x1428a484e: xor r9, r8
    r9 = v3752;

    // 0x1428a4855: mov rcx, r9
    rcx = v3765;

    // 0x1428a485c: mov rsi, r9
    rsi = v3765;

    // 0x1428a4866: and eax, edx
    rax = t78;

    // 0x1428a4880: mov r8, rbx
    r8 = v3754;

    // 0x1428a4883: mov rax, rbx
    rax = v3754;

    // 0x1428a4886: xor r8, rdx
    r8 = v3824;

    // 0x1428a488d: mov rcx, r8
    rcx = v3837;

    // 0x1428a4894: mov r9, r8
    r9 = v3837;

    // 0x1428a48a8: mov rdi, r11
    rdi = v2887;

    // 0x1428a48d8: mov rsi, rax
    rsi = v3828;

    // 0x1428a48db: mov r11, rax
    r11 = v3828;

    // 0x1428a48de: xor rsi, rdx
    rsi = v3933;

    // 0x1428a48e5: mov rcx, rsi
    rcx = v3946;

    // 0x1428a48ec: mov r8, rsi
    r8 = v3946;

    // 0x1428a4900: mov r10, r9
    r10 = v3873;

    // 0x1428a492c: mov rsi, rax
    rsi = v3828;

    // 0x1428a492f: xor rsi, rdx
    rsi = v4034;

    // 0x1428a4936: mov rcx, rsi
    rcx = v4045;

    // 0x1428a493d: mov r8, rsi
    r8 = v4045;

    // 0x1428a497c: mov r9, r11
    r9 = v3937;

    // 0x1428a497f: xor r9, rax
    r9 = v4134;

    // 0x1428a4986: mov rcx, r9
    rcx = v4145;

    // 0x1428a498d: mov r8, r9
    r8 = v4145;

    // 0x1428a49a1: mov rbx, r11
    rbx = v3937;

    // 0x1428a49a4: xor rbx, r10
    rbx = v4174;

    // 0x1428a49ab: mov rcx, rbx
    rcx = v4185;

    // 0x1428a49b2: mov rdi, rbx
    rdi = v4185;

    // 0x1428a49d3: mov rax, r14
    rax = v2822;

    // 0x1428a49e6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3483;

    // 0x1428a49ea: mov r14d, ecx
    r14 = t52;

    // 0x1428a49f9: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2973;

    // 0x1428a4a23: mov r9, r11
    r9 = v3937;

    // 0x1428a4a26: xor r9, r8
    r9 = v4345;

    // 0x1428a4a2d: mov rcx, r9
    rcx = v4356;

    // 0x1428a4a34: mov r10, r9
    r10 = v4356;

    // 0x1428a4a77: xor r11, r8
    r11 = v4442;

    // 0x1428a4a7e: mov rcx, r11
    rcx = v4451;

    // 0x1428a4a85: mov r10, r11
    r10 = v4451;

    // 0x1428a4a9d: mov r9, rbx
    r9 = v4313;

    // 0x1428a4abd: mov rax, qword ptr [rbp - 0x38]
    rax = v3524;

    // 0x1428a4ac1: or rax, qword ptr [rbp - 0x30]
    rax = t79;

    // 0x1428a4ac5: or r13, rax
    r13 = t80;

    // 0x1428a4ad4: or r14, rax
    r14 = v4562;

    // 0x1428a4af3: mov rdx, rcx
    rdx = v4598;

    // 0x1428a4af6: or rdx, rax
    rdx = v4611;

    // 0x1428a4afd: mov rax, rdx
    rax = v4626;

    // 0x1428a4b00: or rax, qword ptr [rbp - 0x90]
    rax = v3892;

    // 0x1428a4b0e: or r13, rax
    r13 = t81;

    // 0x1428a4b11: or r13, qword ptr [rbp - 0x80]
    r13 = v4664;

    // 0x1428a4b15: or r13, r14
    r13 = v4671;

    // 0x1428a4b22: imul rcx, r13
    rcx = t82;

    // 0x1428a4b30: add rax, rcx
    rax = t83;

    // 0x1428a4b43: imul rax, qword ptr [r12 + 0x48]
    rax = t84;

    // 0x1428a4b53: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1428a4b5e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428a4b67: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1428a4b76: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1428a4b7e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428a4ba8: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1428a4bb0: mov rax, qword ptr [rbp - 0xa8]
    rax = v2807;

    // 0x1428a4bb7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2872;

    // 0x1428a4bc9: mov r11, qword ptr [rbp - 0x40]
    r11 = v2822;

    // 0x1428a4bea: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3005;

    // 0x1428a4bf1: imul rax, rsi
    rax = t85;

    // 0x1428a4bff: imul rdx, rsi
    rdx = t86;

    // 0x1428a4c0a: add rdx, r10
    rdx = t87;

    // 0x1428a4c0d: imul rdx, qword ptr [rbp - 0x78]
    rdx = v4872;

    // 0x1428a4c30: imul rcx, qword ptr [rbp - 0x98]
    rcx = t88;

    // 0x1428a4c49: sub rax, rcx
    rax = t89;

    // 0x1428a4c50: add rdi, rax
    rdi = t90;

    // 0x1428a4c85: setb dl
    rdx = t91;

    // 0x1428a4c8f: mov rsi, r10
    rsi = v5015;

    // 0x1428a4ca2: or dl, r9b
    rdx = t91;

    // 0x1428a4cac: imul rdi, rax
    rdi = v5035;

    // 0x1428a4cc0: mov rdi, qword ptr [rdx + rcx]
    rdi = v4848;

    // 0x1428a4cca: mov r13, qword ptr [rbp - 0x88]
    r13 = v3077;

    // 0x1428a4cd1: mov ebx, r13d
    rbx = t92;

    // 0x1428a4cd4: and ebx, r9d
    rbx = t93;

    // 0x1428a4cd7: lea ecx, [rdi + r13]
    rcx = t94;

    // 0x1428a4cdb: and ecx, r9d
    rcx = t95;

    // 0x1428a4cde: lea esi, [rdi + r13]
    rsi = t96;

    // 0x1428a4ce2: add esi, 0x3c
    rsi = t97;

    // 0x1428a4ce5: and esi, r9d
    rsi = t98;

    // 0x1428a4ce8: mov r11, rdi
    r11 = v5085;

    // 0x1428a4cef: mov r15, r13
    r15 = v5089;

    // 0x1428a4cf2: shr r15, 0x19
    r15 = t99;

    // 0x1428a4cfd: mov r12d, r15d
    r12 = t100;

    // 0x1428a4d00: and r12d, r9d
    r12 = t101;

    // 0x1428a4d08: seta r14b
    r14 = t102;

    // 0x1428a4d0c: add r11d, r14d
    r11 = t103;

    // 0x1428a4d0f: lea r8d, [r11 + r15]
    r8 = t104;

    // 0x1428a4d13: and r8d, r9d
    r8 = t105;

    // 0x1428a4d18: mov ecx, r11d
    rcx = t103;

    // 0x1428a4d1b: adc ecx, r15d
    rcx = t106;

    // 0x1428a4d1e: mov eax, ecx
    rax = t106;

    // 0x1428a4d20: shl rcx, 0x19
    rcx = t107;

    // 0x1428a4d24: or rsi, rcx
    rsi = t108;

    // 0x1428a4d27: and eax, r9d
    rax = t109;

    // 0x1428a4d2e: mov rdx, r13
    rdx = v5089;

    // 0x1428a4d31: shr rdx, 0x32
    rdx = t110;

    // 0x1428a4d38: mov eax, edx
    rax = t111;

    // 0x1428a4d3a: adc ax, di
    rax = t112;

    // 0x1428a4d42: seta cl
    rcx = t113;

    // 0x1428a4d4e: sete dil
    rdi = t114;

    // 0x1428a4d52: and edi, r14d
    rdi = t115;

    // 0x1428a4d55: or edi, ecx
    rdi = t116;

    // 0x1428a4d57: add edi, eax
    rdi = t117;

    // 0x1428a4d59: shl rdi, 0x32
    rdi = t118;

    // 0x1428a4d67: and rsi, rax
    rsi = t119;

    // 0x1428a4d6a: or rsi, rdi
    rsi = t120;

    // 0x1428a4d74: sub rax, rsi
    rax = t121;

    // 0x1428a4d77: mov r11, qword ptr [rbp - 0x18]
    r11 = v5050;

    // 0x1428a4d7b: imul rax, r11
    rax = v5371;

    // 0x1428a4d7f: mov dil, byte ptr [rax + rsi]
    rdi = t122;

    // 0x1428a4db2: imul rcx, r11
    rcx = v5406;

    // 0x1428a4db6: mov rcx, qword ptr [rcx + r8]
    rcx = v4848;

    // 0x1428a4dba: lea r10d, [rcx + r13]
    r10 = t123;

    // 0x1428a4dbe: and r10d, r9d
    r10 = t124;

    // 0x1428a4dc1: lea esi, [rcx + r13]
    rsi = t125;

    // 0x1428a4dc5: add esi, 0x3c
    rsi = t126;

    // 0x1428a4dc8: and esi, r9d
    rsi = t127;

    // 0x1428a4dcb: mov rax, rcx
    rax = v5436;

    // 0x1428a4dd8: seta r14b
    r14 = t128;

    // 0x1428a4ddc: add eax, r14d
    rax = t129;

    // 0x1428a4ddf: add r15d, eax
    r15 = t130;

    // 0x1428a4de2: and r9d, r15d
    r9 = t131;

    // 0x1428a4dea: setb bl
    rbx = t132;

    // 0x1428a4ded: add r15d, ebx
    r15 = t133;

    // 0x1428a4df0: mov r10, r15
    r10 = v5539;

    // 0x1428a4df3: shl r10, 0x19
    r10 = t134;

    // 0x1428a4df7: or rsi, r10
    rsi = t135;

    // 0x1428a4dfe: add ecx, edx
    rcx = t136;

    // 0x1428a4e05: seta dl
    rdx = t137;

    // 0x1428a4e10: sete r9b
    r9 = t138;

    // 0x1428a4e14: and r9d, r14d
    r9 = t139;

    // 0x1428a4e17: or r9d, edx
    r9 = t140;

    // 0x1428a4e23: sete al
    rax = t141;

    // 0x1428a4e26: and eax, ebx
    rax = t142;

    // 0x1428a4e28: add eax, ecx
    rax = t143;

    // 0x1428a4e2a: add eax, r9d
    rax = t144;

    // 0x1428a4e37: and rsi, rcx
    rsi = t145;

    // 0x1428a4e3a: shl rax, 0x32
    rax = t146;

    // 0x1428a4e3e: or rsi, rax
    rsi = t147;

    // 0x1428a4e48: sub rax, rsi
    rax = t148;

    // 0x1428a4e4b: imul rax, r11
    rax = v5695;

    // 0x1428a4e5d: imul rax, qword ptr [rbp - 0x48]
    rax = t149;

    // 0x1428a4e62: mov r11d, edi
    r11 = t150;

    // 0x1428a4e65: and r11b, al
    r11 = t151;

    // 0x1428a4e68: lea ebx, [rdi + rax]
    rbx = t152;

    // 0x1428a4e6b: mov rdx, rax
    rdx = v5720;

    // 0x1428a4e6e: mov r9d, ebx
    r9 = t152;

    // 0x1428a4e71: lea eax, [r11 + r11]
    rax = t153;

    // 0x1428a4e75: sub bl, al
    rbx = t154;

    // 0x1428a4e77: mov ecx, edi
    rcx = t155;

    // 0x1428a4e79: shr cl, 2
    rcx = t156;

    // 0x1428a4e7c: mov eax, edx
    rax = t157;

    // 0x1428a4e7e: shr eax, 2
    rax = t158;

    // 0x1428a4e81: and al, cl
    rax = t159;

    // 0x1428a4e83: mov ecx, edx
    rcx = t160;

    // 0x1428a4e85: and cl, 7
    rcx = t161;

    // 0x1428a4e88: and r9b, 7
    r9 = t162;

    // 0x1428a4e8c: mov r10d, edi
    r10 = t163;

    // 0x1428a4e8f: shr r10b, 3
    r10 = t164;

    // 0x1428a4e93: mov r15d, edx
    r15 = t165;

    // 0x1428a4e96: mov r12, rdx
    r12 = v5737;

    // 0x1428a4ea0: shr r15d, 3
    r15 = t166;

    // 0x1428a4ea4: lea edx, [r10 + r15]
    rdx = t167;

    // 0x1428a4ea8: and r15b, 7
    r15 = t168;

    // 0x1428a4eaf: seta r14b
    r14 = t169;

    // 0x1428a4eb3: and bl, 7
    rbx = t170;

    // 0x1428a4eb9: seta r9b
    r9 = t171;

    // 0x1428a4ebd: add dl, r14b
    rdx = t172;

    // 0x1428a4ec0: mov ecx, edx
    rcx = t173;

    // 0x1428a4ec2: sub dl, al
    rdx = t174;

    // 0x1428a4ec4: sub dl, r9b
    rdx = t175;

    // 0x1428a4ec7: mov r13d, edx
    r13 = t176;

    // 0x1428a4eca: shl dl, 3
    rdx = t177;

    // 0x1428a4ecd: or dl, bl
    rdx = t178;

    // 0x1428a4ecf: and cl, 7
    rcx = t179;

    // 0x1428a4ed2: and r13b, 7
    r13 = t180;

    // 0x1428a4ed6: shr dil, 6
    rdi = t181;

    // 0x1428a4eda: mov ebx, r12d
    rbx = t182;

    // 0x1428a4edd: shr bl, 6
    rbx = t183;

    // 0x1428a4ee0: shr r11b, 5
    r11 = t184;

    // 0x1428a4ee7: seta r15b
    r15 = t185;

    // 0x1428a4eeb: add r10b, r14b
    r10 = t186;

    // 0x1428a4ef2: sete r10b
    r10 = t187;

    // 0x1428a4ef6: and r10b, r14b
    r10 = t188;

    // 0x1428a4ef9: or r10b, r15b
    r10 = t189;

    // 0x1428a4eff: seta cl
    rcx = t190;

    // 0x1428a4f02: add al, r9b
    rax = t191;

    // 0x1428a4f05: neg al
    rax = t192;

    // 0x1428a4f09: sete al
    rax = t193;

    // 0x1428a4f0c: and al, r9b
    rax = t194;

    // 0x1428a4f0f: or al, cl
    rax = t195;

    // 0x1428a4f11: add al, r11b
    rax = t196;

    // 0x1428a4f14: add bl, dil
    rbx = t197;

    // 0x1428a4f17: add bl, r10b
    rbx = t198;

    // 0x1428a4f1a: sub bl, al
    rbx = t199;

    // 0x1428a4f1c: shl bl, 6
    rbx = t200;

    // 0x1428a4f1f: and dl, 0x3f
    rdx = t201;

    // 0x1428a4f22: or dl, bl
    rdx = t202;

    // 0x1428a4f24: mov rax, qword ptr [rbp - 0x18]
    rax = v5703;

    // 0x1428a4f35: mov r10, qword ptr [rbp - 0x40]
    r10 = v2822;

    // 0x1428a4f53: mov r11, qword ptr [rbp - 0x28]
    r11 = v4761;

    // 0x1428a4f57: mov rcx, r11
    rcx = v6121;

    // 0x1428a4f7f: mov r9, qword ptr [rbp - 0x20]
    r9 = v3483;

    // 0x1428a4f83: imul r9, r8
    r9 = t203;

    // 0x1428a4f9b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2887;

    // 0x1428a4f9f: imul rcx, rdi
    rcx = v6158;

    // 0x1428a4fb4: add rsi, r9
    rsi = t204;

    // 0x1428a4fe2: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3003;

    // 0x1428a4fed: sub rdx, rsi
    rdx = v6284;

    // 0x1428a4ff0: add rax, rsi
    rax = v6300;

    // 0x1428a4ffb: add rax, rdx
    rax = v6322;

    // 0x1428a501c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2847;

    // 0x1428a5023: add rdx, rsi
    rdx = v6361;

    // 0x1428a5026: imul rdx, rdi
    rdx = v6371;

    // 0x1428a5037: add rcx, rsi
    rcx = v6385;

    // 0x1428a504a: add rdx, qword ptr [rbp - 0xa8]
    rdx = v6379;

    // 0x1428a5055: add rsi, rdx
    rsi = v6418;

    // 0x1428a5066: mov rax, qword ptr [rbp - 0x60]
    rax = v3433;

    // 0x1428a5078: xor rax, rdx
    rax = t205;

    // 0x1428a507b: imul rax, rdx
    rax = t206;

    // 0x1428a507f: mov rcx, rax
    rcx = v6479;

    // 0x1428a5082: shr rcx, 0x3c
    rcx = t207;

    // 0x1428a5086: mov r8, rax
    r8 = v6479;

    // 0x1428a5089: shr r8, 0x20
    r8 = t208;

    // 0x1428a508d: shr r8, cl
    r8 = t209;

    // 0x1428a5090: xor r8, rax
    r8 = t210;

    // 0x1428a509d: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x1428a50a1: mov rsi, r11
    rsi = v6517;

    // 0x1428a50a4: xor rsi, rax
    rsi = v6515;

    // 0x1428a50ab: mov rcx, rsi
    rcx = v6528;

    // 0x1428a50b2: mov rdi, rsi
    rdi = v6528;

    // 0x1428a50b9: shr rdi, cl
    rdi = v6543;

    // 0x1428a50bc: imul r8, rdx
    r8 = t211;

    // 0x1428a50c0: xor r8, qword ptr [rbp - 0x68]
    r8 = t212;

    // 0x1428a50dd: add rax, r8
    rax = t213;

    // 0x1428a50e0: mov r9, qword ptr [rbp - 0x98]
    r9 = v3795;

    // 0x1428a50e7: imul rax, r9
    rax = t214;

    // 0x1428a50f5: sub rdx, rax
    rdx = t215;

    // 0x1428a50f8: mov r10, qword ptr [rbp - 0x90]
    r10 = v3892;

    // 0x1428a50ff: imul rdx, r10
    rdx = v6615;

    // 0x1428a5103: add rdx, rax
    rdx = t216;

    // 0x1428a5106: sub rdi, rdx
    rdi = t217;

    // 0x1428a5113: add rax, rdi
    rax = t218;

    // 0x1428a5116: mov r12, qword ptr [rbp - 0x80]
    r12 = v4238;

    // 0x1428a5128: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3077;

    // 0x1428a512f: xor rdi, rsi
    rdi = t219;

    // 0x1428a5132: imul rdi, rsi
    rdi = t220;

    // 0x1428a5136: mov rcx, rdi
    rcx = v6672;

    // 0x1428a5139: shr rcx, 0x3c
    rcx = t221;

    // 0x1428a513d: mov r8, rdi
    r8 = v6672;

    // 0x1428a5140: shr r8, 0x20
    r8 = t222;

    // 0x1428a5144: shr r8, cl
    r8 = t223;

    // 0x1428a5147: add rax, rdx
    rax = v6629;

    // 0x1428a514a: xor r8, rdi
    r8 = t224;

    // 0x1428a514d: imul r8, rsi
    r8 = t225;

    // 0x1428a5151: xor r8, qword ptr [rbp - 0x70]
    r8 = t226;

    // 0x1428a5163: sub rdx, rax
    rdx = t227;

    // 0x1428a5166: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4598;

    // 0x1428a5171: mov rcx, r8
    rcx = v6720;

    // 0x1428a5174: sub rcx, rax
    rcx = t228;

    // 0x1428a5177: sub rcx, rdx
    rcx = v6756;

    // 0x1428a5184: add rsi, rcx
    rsi = t229;

    // 0x1428a5191: mov r8, r11
    r8 = v6517;

    // 0x1428a5194: xor r8, rdi
    r8 = v6782;

    // 0x1428a519b: mov rcx, r8
    rcx = v6793;

    // 0x1428a51a2: mov r11, r8
    r11 = v6793;

    // 0x1428a51a9: shr r11, cl
    r11 = v6808;

    // 0x1428a51be: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4293;

    // 0x1428a51cd: add rdi, rax
    rdi = v6701;

    // 0x1428a51d0: mov rcx, r11
    rcx = v6833;

    // 0x1428a51d3: sub rcx, rax
    rcx = t230;

    // 0x1428a51d6: sub rcx, rdx
    rcx = v6869;

    // 0x1428a51d9: sub rcx, rsi
    rcx = v6877;

    // 0x1428a51e6: sub rax, rdi
    rax = t231;

    // 0x1428a51e9: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4611;

    // 0x1428a51f4: sub rcx, rax
    rcx = v6885;

    // 0x1428a5201: add rdx, rcx
    rdx = t232;

    // 0x1428a5204: add rdi, qword ptr [rbp - 0x108]
    rdi = t233;

    // 0x1428a520b: add rdi, rax
    rdi = v6927;

    // 0x1428a520e: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4562;

    // 0x1428a5223: add rdi, rax
    rdi = t234;

    // 0x1428a5226: add rdi, rdx
    rdi = v6951;

    // 0x1428a5237: mov r8, qword ptr [rbp - 0x30]
    r8 = v4763;

    // 0x1428a523f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2822;

    // 0x1428a524c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5737;

    // 0x1428a5253: shr esi, cl
    rsi = t235;

    // 0x1428a526c: imul rdx, rsi
    rdx = t236;

    // 0x1428a527f: imul rax, r9
    rax = t237;

    // 0x1428a5291: mov r9, r8
    r9 = v6980;

    // 0x1428a5294: sub rdi, rax
    rdi = t238;

    // 0x1428a52a1: add rcx, rdi
    rcx = t239;

    // 0x1428a52a4: add rsi, rdi
    rsi = t240;

    // 0x1428a52a7: mov r8, r12
    r8 = v6655;

    // 0x1428a52aa: or r8, r10
    r8 = v6623;

    // 0x1428a52ad: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4748;

    // 0x1428a52b4: add rdi, rcx
    rdi = t241;

    // 0x1428a52b7: imul rdi, r8
    rdi = v7086;

    // 0x1428a52bb: mov r10, r8
    r10 = v7077;

    // 0x1428a52c2: add rdx, rcx
    rdx = t242;

    // 0x1428a52c5: sub rdx, rdi
    rdx = t243;

    // 0x1428a52cc: sub rsi, rdi
    rsi = t244;

    // 0x1428a52cf: sub rsi, rdx
    rsi = v7131;

    // 0x1428a52dc: add r8, rsi
    r8 = t245;

    // 0x1428a52df: add rcx, qword ptr [rbp - 0x48]
    rcx = t246;

    // 0x1428a52f1: add rax, rsi
    rax = t247;

    // 0x1428a52f4: sub rcx, rdi
    rcx = t248;

    // 0x1428a52f7: add rax, rdi
    rax = t249;

    // 0x1428a52fa: sub rcx, rdx
    rcx = v7179;

    // 0x1428a52fd: add rax, rdx
    rax = v7187;

    // 0x1428a5304: sub rcx, r8
    rcx = v7195;

    // 0x1428a5307: add rax, r8
    rax = v7203;

    // 0x1428a5314: add rsi, rax
    rsi = t250;

    // 0x1428a5317: mov rax, r13
    rax = v6943;

    // 0x1428a531a: or rax, r14
    rax = v6903;

    // 0x1428a5325: add rsi, rcx
    rsi = v7233;

    // 0x1428a532c: mov rax, qword ptr [rbp - 0x148]
    rax = v4950;

    // 0x1428a5333: imul rax, r10
    rax = v7284;

    // 0x1428a5337: mov rcx, qword ptr [rbp - 0x10]
    rcx = t251;

    // 0x1428a533b: sub rcx, rax
    rcx = t252;

    // 0x1428a533e: add rax, qword ptr [rbp - 0x150]
    rax = t253;

    // 0x1428a534f: add rdi, rax
    rdi = t254;

    // 0x1428a5352: mov rax, qword ptr [rbp - 0x38]
    rax = v4626;

    // 0x1428a5356: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4580;

    // 0x1428a535d: or rax, rsi
    rax = v7320;

    // 0x1428a5368: add rdi, rcx
    rdi = v7310;

    // 0x1428a537d: or rax, r13
    rax = v7376;

    // 0x1428a538a: imul rcx, rax
    rcx = v7390;

    // 0x1428a539b: imul r15, qword ptr [rbp - 0xf0]
    r15 = v4748;

    // 0x1428a53a3: mov r13, qword ptr [rbp - 0x168]
    r13 = v4646;

    // 0x1428a53aa: or r13, r12
    r13 = v7410;

    // 0x1428a53ad: or r13, rsi
    r13 = v7412;

    // 0x1428a53b0: imul r13, qword ptr [rbp - 0x18]
    r13 = v6125;

    // 0x1428a53b5: mov r8, qword ptr [rbp - 0x50]
    r8 = v2792;

    // 0x1428a53b9: mov rcx, r8
    rcx = v7430;

    // 0x1428a53ca: mov rax, rcx
    rax = v7434;

    // 0x1428a53d0: mov rdi, rax
    rdi = v7445;

    // 0x1428a53f9: mov r10, rdx
    r10 = v7484;

    // 0x1428a53fc: mov rcx, rax
    rcx = v7483;

    // 0x1428a53ff: add rcx, rdi
    rcx = v7450;

    // 0x1428a542f: mov rdx, rcx
    rdx = v7492;

    // 0x1428a5436: mov rax, rcx
    rax = v7492;

    // 0x1428a547a: mov r8, rcx
    r8 = v7492;

    // 0x1428a54b7: mov r14, qword ptr [rbp - 0x170]
    r14 = v2673;

    // 0x1428a54be: mov rax, qword ptr [rbp - 0x20]
    rax = v6959;

    // 0x1428a54c5: mov rax, qword ptr [rbp - 0x48]
    rax = v7265;

    // 0x1428a54cd: mov rax, qword ptr [rbp - 0x10]
    rax = v7344;

    // 0x1428a54d5: mov rax, qword ptr [rbp - 0x178]
    rax = v4705;

    // 0x1428a54ee: seta al
    rax = t255;

    // 0x1428a54f1: or al, r12b
    rax = t255;

    // 0x1428a54f4: add al, cl
    rax = t255;

    // 0x1428a5527: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2847;

    // 0x1428a552e: add rsi, rcx
    rsi = v7935;

    // 0x1428a5531: mov r11, qword ptr [rbp - 0x58]
    r11 = v7077;

    // 0x1428a5535: imul rsi, r11
    rsi = v7957;

    // 0x1428a5539: mov rax, qword ptr [rbp - 0xa8]
    rax = v2807;

    // 0x1428a5540: add rax, rsi
    rax = v7967;

    // 0x1428a554b: add rdx, rax
    rdx = v7973;

    // 0x1428a5555: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4789;

    // 0x1428a556d: mov r9, qword ptr [rbp - 0x188]
    r9 = v4776;

    // 0x1428a5587: mov ebx, dword ptr [rbp - 0xbc]
    rbx = t256;

    // 0x1428a558d: mov rax, qword ptr [rbp - 0xc8]
    rax = v3003;

    // 0x1428a55a1: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2973;

    // 0x1428a55ab: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2887;

    // 0x1428a55c6: mov r10, qword ptr [rbp - 0x40]
    r10 = v2822;

    // 0x1428a55ea: mov rax, qword ptr [rbp - 0x190]
    rax = v3361;

    // 0x1428a55f1: and eax, dword ptr [rbp - 0xc0]
    rax = t257;

    // 0x1428a55fb: mov rsi, rax
    rsi = v8178;

    // 0x1428a55fe: mul rdx
    rax = v8036;

    // 0x1428a5605: add rdx, r9
    rdx = v8192;

    // 0x1428a563b: mov rdx, rsi
    rdx = v8251;

    // 0x1428a5644: imul rcx, r11
    rcx = v8263;

    // 0x1428a5648: add rdx, qword ptr [rbp - 0x88]
    rdx = t258;

    // 0x1428a5652: mov r8, qword ptr [rbp - 0x100]
    r8 = v3005;

    // 0x1428a5659: sub r8, rax
    r8 = t259;

    // 0x1428a5666: add rdi, r8
    rdi = t260;

    // 0x1428a5669: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4598;

    // 0x1428a5674: sub rdx, rdi
    rdx = v8275;

    // 0x1428a5677: sub rdx, rcx
    rdx = t261;

    // 0x1428a567a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4293;

    // 0x1428a5685: sub r8, rdi
    r8 = v8293;

    // 0x1428a5688: sub r8, rdx
    r8 = v8339;

    // 0x1428a568b: add r8, rsi
    r8 = t262;

    // 0x1428a5693: add rdi, rax
    rdi = v8283;

    // 0x1428a5696: add rdi, rdx
    rdi = v8367;

    // 0x1428a56a6: add rax, r8
    rax = v8385;

    // 0x1428a56ba: add rcx, qword ptr [rbp - 0x68]
    rcx = t263;

    // 0x1428a56be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3795;

    // 0x1428a56c5: imul rcx, rdi
    rcx = t264;

    // 0x1428a56d3: sub rax, rcx
    rax = t265;

    // 0x1428a56da: mov r8, r10
    r8 = v8311;

    // 0x1428a56dd: add rax, rcx
    rax = v8424;

    // 0x1428a56e0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6720;

    // 0x1428a56e4: sub rdx, rax
    rdx = t266;

    // 0x1428a56f1: add rcx, rdx
    rcx = t267;

    // 0x1428a5702: sub rsi, rax
    rsi = t268;

    // 0x1428a5705: sub rsi, rcx
    rsi = v8478;

    // 0x1428a5708: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4611;

    // 0x1428a5713: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6833;

    // 0x1428a5717: sub rdx, rax
    rdx = t269;

    // 0x1428a571a: sub rdx, rcx
    rdx = v8502;

    // 0x1428a571d: sub rdx, rsi
    rdx = v8510;

    // 0x1428a5720: mov r11, rdx
    r11 = v8518;

    // 0x1428a572d: add rdx, r11
    rdx = t270;

    // 0x1428a5730: add rax, qword ptr [rbp - 0x108]
    rax = t271;

    // 0x1428a5737: add rax, rcx
    rax = v8538;

    // 0x1428a573a: add rax, rsi
    rax = v8546;

    // 0x1428a5747: add rcx, rax
    rcx = t272;

    // 0x1428a574a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4562;

    // 0x1428a5755: add rcx, rdx
    rcx = v8564;

    // 0x1428a5769: imul rax, rdi
    rax = t273;

    // 0x1428a5777: imul rdx, rdi
    rdx = t274;

    // 0x1428a5785: add rcx, rdx
    rcx = t275;

    // 0x1428a5788: imul rcx, qword ptr [rbp - 0x90]
    rcx = v8611;

    // 0x1428a5790: sub rdx, rcx
    rdx = t276;

    // 0x1428a579d: add rsi, rdx
    rsi = t277;

    // 0x1428a57a5: sub rdx, rsi
    rdx = v8623;

    // 0x1428a57b2: add rdi, rdx
    rdi = t278;

    // 0x1428a57b5: add rdi, 0xc73fb
    rdi = t279;

    // 0x1428a57c0: or r9, r10
    r9 = v8494;

    // 0x1428a57c3: sub rdx, rdi
    rdx = v8645;

    // 0x1428a57d0: add r8, rdx
    r8 = t280;

    // 0x1428a57d7: sub rdx, r8
    rdx = v8682;

    // 0x1428a57e4: add r9, rdx
    r9 = t281;

    // 0x1428a57eb: add rax, qword ptr [rbp - 0x30]
    rax = t282;

    // 0x1428a57ef: add rax, rcx
    rax = t283;

    // 0x1428a57f2: add rax, rsi
    rax = v8734;

    // 0x1428a57f5: add rax, rdi
    rax = v8742;

    // 0x1428a57f8: add rax, r8
    rax = v8750;

    // 0x1428a57fb: add rax, r9
    rax = v8758;

    // 0x1428a5808: add rcx, rax
    rcx = t284;

    // 0x1428a580b: add rcx, qword ptr [rbp - 0x20]
    rcx = t285;

    // 0x1428a580f: mov r12, r14
    r12 = v7800;

    // 0x1428a5819: pop rbp
    rbp = v2057;

    // 0x1403c6ce9: mov rsp, r12
    rsp = v8792;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7815;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7828;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7841;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7406;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7993;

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
    rdx = v8393;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026dc3: mov rsi, rcx
    rsi = v8820;

    // 0x140026dd0: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140026dda: mov r10, r8
    r10 = v8826;

    // 0x140026ddd: imul r10, r9
    r10 = t286;

    // 0x140026de1: mov rbx, r10
    rbx = v8962;

    // 0x140026de4: shr rbx, 0x20
    rbx = t287;

    // 0x140026de8: mov rcx, r10
    rcx = v8962;

    // 0x140026deb: shr rcx, 0x3c
    rcx = t288;

    // 0x140026def: shr rbx, cl
    rbx = t289;

    // 0x140026df2: xor rbx, r10
    rbx = t290;

    // 0x140026df5: imul rbx, r9
    rbx = t291;

    // 0x140026df9: xor rbx, r8
    rbx = t292;

    // 0x140026dff: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140026e12: imul rcx, rbx
    rcx = t293;

    // 0x140026e20: xor rdi, r8
    rdi = t294;

    // 0x140026e23: xor rdi, rcx
    rdi = t295;

    // 0x140026e26: imul rbx, rax
    rbx = t296;

    // 0x140026e31: sub rax, rbx
    rax = t297;

    // 0x140026e34: mov rcx, rdi
    rcx = v9037;

    // 0x140026e37: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x140434419: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427338d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427338e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428a4505: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428a4518: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1428a452a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x1428a4545: cmp r14, rax
    *(bytes<0>*)<sym> = 0x433b33dbaf92c4c;

    // 0x1428a455c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2847;

    // 0x1428a4571: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2872;

    // 0x1428a4585: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x4;
    *(uint8_t*)0x7fff001fec9e = 0x71;
    *(uint8_t*)0x7fff001fec9d = 0xd1;
    *(uint8_t*)0x7fff001fec9c = 0xfd;
    *(uint8_t*)0x7fff001fec9b = 0x1;
    *(uint8_t*)0x7fff001fec9a = 0x71;
    *(uint8_t*)0x7fff001fec99 = 0x44;
    *(uint64_t*)0x7fff001fec98 = v2891;

    // 0x1428a459b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xc2;
    *(uint8_t*)0x7fff001fed1e = 0xa9;
    *(uint8_t*)0x7fff001fed1d = 0x74;
    *(uint8_t*)0x7fff001fed1c = 0x3f;
    *(uint8_t*)0x7fff001fed1b = 0xf9;
    *(uint8_t*)0x7fff001fed1a = 0xd2;
    *(uint8_t*)0x7fff001fed19 = 0x9c;
    *(uint64_t*)0x7fff001fed18 = v2918;

    // 0x1428a45a6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v2937;

    // 0x1428a45b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa26699c1a1c2a9e0;

    // 0x1428a45bf: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2973;

    // 0x1428a45d3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe26641a2cf89f3cc;

    // 0x1428a45e2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t382;
    *(uint8_t*)0x7fff001fed36 = t383;
    *(uint8_t*)0x7fff001fed35 = t384;
    *(uint8_t*)0x7fff001fed34 = t385;
    *(uint8_t*)0x7fff001fed33 = t386;
    *(uint8_t*)0x7fff001fed32 = t387;
    *(uint8_t*)0x7fff001fed31 = t388;
    *(uint64_t*)0x7fff001fed30 = v3005;

    // 0x1428a4667: cmp r8, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x1428a466d: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = t390;
    *(uint32_t*)0x7fff001fed70 = t391;

    // 0x1428a467d: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
    *(uint64_t*)0x7fff001feda8 = v3077;

    // 0x1428a46a6: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v3137;

    // 0x1428a46b9: cmp rdi, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x1428a46bf: mov ebx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1428a46c1: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint32_t*)0x7fff001fed74 = t407;

    // 0x1428a46f5: and ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x1428a4709: cmp rdi, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x1428a470f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3361;

    // 0x1428a4779: and r10d, eax
    *(bytes<0>*)<sym> = t411;

    // 0x1428a477c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t412;
    *(uint8_t*)0x7fff001fee16 = t413;
    *(uint8_t*)0x7fff001fee15 = t414;
    *(uint8_t*)0x7fff001fee14 = t415;
    *(uint8_t*)0x7fff001fee13 = t416;
    *(uint8_t*)0x7fff001fee12 = t417;
    *(uint8_t*)0x7fff001fee11 = t418;
    *(uint64_t*)0x7fff001fee10 = v3483;

    // 0x1428a4795: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3524;

    // 0x1428a47a9: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t419;
    *(uint8_t*)0x7fff001fedd6 = t420;
    *(uint8_t*)0x7fff001fedd5 = t421;
    *(uint8_t*)0x7fff001fedd4 = t422;
    *(uint8_t*)0x7fff001fedd3 = t423;
    *(uint8_t*)0x7fff001fedd2 = t424;
    *(uint8_t*)0x7fff001fedd1 = t425;
    *(uint64_t*)0x7fff001fedd0 = v3433;

    // 0x1428a47cf: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v3425;

    // 0x1428a47e5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3635;

    // 0x1428a482f: cmp r9, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x1428a4866: and eax, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1428a4868: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t435;
    *(uint8_t*)0x7fff001fed9e = t436;
    *(uint8_t*)0x7fff001fed9d = t437;
    *(uint8_t*)0x7fff001fed9c = t438;
    *(uint8_t*)0x7fff001fed9b = t439;
    *(uint8_t*)0x7fff001fed9a = t440;
    *(uint8_t*)0x7fff001fed99 = t441;
    *(uint64_t*)0x7fff001fed98 = v3795;

    // 0x1428a48ab: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2887;

    // 0x1428a48b1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3892;

    // 0x1428a48c5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5b18c5d6567fa869;

    // 0x1428a48cb: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1428a4903: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3873;

    // 0x1428a4913: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbb527f7f1884dd58;

    // 0x1428a491c: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1428a4965: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7461ffa0d5f99eba;

    // 0x1428a496c: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1428a49cf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4238;

    // 0x1428a49d6: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x66;
    *(uint8_t*)0x7fff001fedf6 = 0x47;
    *(uint8_t*)0x7fff001fedf5 = 0x8e;
    *(uint8_t*)0x7fff001fedf4 = 0x3a;
    *(uint8_t*)0x7fff001fedf3 = 0x34;
    *(uint8_t*)0x7fff001fedf2 = 0xd0;
    *(uint8_t*)0x7fff001fedf1 = 0xed;
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x1428a49dc: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3003;

    // 0x1428a49f0: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4293;

    // 0x1428a4a10: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xaf79a3eedb1ded9;

    // 0x1428a4a16: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1428a4a48: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xbb;
    *(uint8_t*)0x7fff001fecde = 0x32;
    *(uint8_t*)0x7fff001fecdd = 0x45;
    *(uint8_t*)0x7fff001fecdc = 0xe3;
    *(uint8_t*)0x7fff001fecdb = 0x8a;
    *(uint8_t*)0x7fff001fecda = 0x73;
    *(uint8_t*)0x7fff001fecd9 = 0xe9;
    *(uint64_t*)0x7fff001fecd8 = v4232;

    // 0x1428a4a5c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1bea7f0413640ce1;

    // 0x1428a4a66: mov dword ptr [rbp - 0xb0], r8d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1428a4aaf: cmp r10, r8
    *(bytes<0>*)<sym> = 0x57516941c2a98985;

    // 0x1428a4ab7: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1428a4acd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4562;

    // 0x1428a4ad7: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4580;

    // 0x1428a4ae1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4598;

    // 0x1428a4aec: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4611;

    // 0x1428a4af9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4626;

    // 0x1428a4b07: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4646;

    // 0x1428a4b49: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t442;
    *(uint8_t*)0x7fff001fecbe = t443;
    *(uint8_t*)0x7fff001fecbd = t444;
    *(uint8_t*)0x7fff001fecbc = t445;
    *(uint8_t*)0x7fff001fecbb = t446;
    *(uint8_t*)0x7fff001fecba = t447;
    *(uint8_t*)0x7fff001fecb9 = t448;
    *(uint64_t*)0x7fff001fecb8 = v4705;

    // 0x1428a4b57: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xe5;
    *(uint8_t*)0x7fff001fed2e = 0xb0;
    *(uint8_t*)0x7fff001fed2d = 0xe3;
    *(uint8_t*)0x7fff001fed2c = 0xa5;
    *(uint8_t*)0x7fff001fed2b = 0x27;
    *(uint8_t*)0x7fff001fed2a = 0xc3;
    *(uint8_t*)0x7fff001fed29 = 0x31;
    *(uint64_t*)0x7fff001fed28 = v4722;

    // 0x1428a4b63: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t449;
    *(uint8_t*)0x7fff001fedee = t450;
    *(uint8_t*)0x7fff001feded = t451;
    *(uint8_t*)0x7fff001fedec = t452;
    *(uint8_t*)0x7fff001fedeb = t453;
    *(uint8_t*)0x7fff001fedea = t454;
    *(uint8_t*)0x7fff001fede9 = t455;
    *(uint64_t*)0x7fff001fede8 = v4735;

    // 0x1428a4b6f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t456;
    *(uint8_t*)0x7fff001fed46 = t457;
    *(uint8_t*)0x7fff001fed45 = t458;
    *(uint8_t*)0x7fff001fed44 = t459;
    *(uint8_t*)0x7fff001fed43 = t460;
    *(uint8_t*)0x7fff001fed42 = t461;
    *(uint8_t*)0x7fff001fed41 = t462;
    *(uint64_t*)0x7fff001fed40 = v4748;

    // 0x1428a4b86: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v4763;

    // 0x1428a4b92: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4776;

    // 0x1428a4ba1: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4789;

    // 0x1428a4bbb: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffffc2a9743ff9d29ca4;

    // 0x1428a4c12: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed07 = 0xc5;
    *(uint8_t*)0x7fff001fed06 = 0xa9;
    *(uint8_t*)0x7fff001fed05 = 0x8c;
    *(uint8_t*)0x7fff001fed04 = 0x41;
    *(uint8_t*)0x7fff001fed03 = 0x39;
    *(uint8_t*)0x7fff001fed02 = 0x83;
    *(uint8_t*)0x7fff001fed01 = 0xd6;
    *(uint64_t*)0x7fff001fed00 = v4848;

    // 0x1428a4c38: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t463;
    *(uint8_t*)0x7fff001fece6 = t464;
    *(uint8_t*)0x7fff001fece5 = t465;
    *(uint8_t*)0x7fff001fece4 = t466;
    *(uint8_t*)0x7fff001fece3 = t467;
    *(uint8_t*)0x7fff001fece2 = t468;
    *(uint8_t*)0x7fff001fece1 = t469;
    *(uint64_t*)0x7fff001fece0 = v4914;

    // 0x1428a4c4c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v4931;

    // 0x1428a4c53: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t477;
    *(uint8_t*)0x7fff001fecee = t478;
    *(uint8_t*)0x7fff001feced = t479;
    *(uint8_t*)0x7fff001fecec = t480;
    *(uint8_t*)0x7fff001feceb = t481;
    *(uint8_t*)0x7fff001fecea = t482;
    *(uint8_t*)0x7fff001fece9 = t483;
    *(uint64_t*)0x7fff001fece8 = v4950;

    // 0x1428a4c71: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa26699c1a1c2a9df;

    // 0x1428a4c74: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1428a4c82: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe26641a2cf89f3cb;

    // 0x1428a4c88: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4761;

    // 0x1428a4ca8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x1428a4cd1: mov ebx, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x1428a4cd4: and ebx, r9d
    *(bytes<0>*)<sym> = t485;

    // 0x1428a4cd7: lea ecx, [rdi + r13]
    *(bytes<0>*)<sym> = t486;

    // 0x1428a4cdb: and ecx, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x1428a4cde: lea esi, [rdi + r13]
    *(bytes<0>*)<sym> = t486;

    // 0x1428a4ce2: add esi, 0x3c
    *(bytes<0>*)<sym> = t488;

    // 0x1428a4ce5: and esi, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x1428a4cf6: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1428a4cfd: mov r12d, r15d
    *(bytes<0>*)<sym> = t490;

    // 0x1428a4d00: and r12d, r9d
    *(bytes<0>*)<sym> = t491;

    // 0x1428a4d06: cmp ebx, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1428a4d0c: add r11d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x1428a4d0f: lea r8d, [r11 + r15]
    *(bytes<0>*)<sym> = t494;

    // 0x1428a4d13: and r8d, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x1428a4d16: cmp esi, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x1428a4d1b: adc ecx, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1428a4d27: and eax, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x1428a4d35: cmp eax, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1428a4d38: mov eax, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1428a4d3f: cmp r12d, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x1428a4d47: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t502;

    // 0x1428a4d52: and edi, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x1428a4d55: or edi, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x1428a4d57: add edi, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1428a4dba: lea r10d, [rcx + r13]
    *(bytes<0>*)<sym> = t506;

    // 0x1428a4dbe: and r10d, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1428a4dc1: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t506;

    // 0x1428a4dc5: add esi, 0x3c
    *(bytes<0>*)<sym> = t508;

    // 0x1428a4dc8: and esi, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x1428a4dd5: cmp ebx, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1428a4ddc: add eax, r14d
    *(bytes<0>*)<sym> = t511;

    // 0x1428a4ddf: add r15d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1428a4de2: and r9d, r15d
    *(bytes<0>*)<sym> = t513;

    // 0x1428a4de7: cmp esi, 0x3c
    *(bytes<0>*)<sym> = t514;

    // 0x1428a4ded: add r15d, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x1428a4dfe: add ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1428a4e02: cmp r12d, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x1428a4e0b: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t518;

    // 0x1428a4e14: and r9d, r14d
    *(bytes<0>*)<sym> = t519;

    // 0x1428a4e17: or r9d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1428a4e1c: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = t521;

    // 0x1428a4e26: and eax, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x1428a4e28: add eax, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1428a4e2a: add eax, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x1428a4e4f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v5703;

    // 0x1428a4e62: mov r11d, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1428a4e68: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t533;

    // 0x1428a4e71: lea eax, [r11 + r11]
    *(bytes<0>*)<sym> = t534;

    // 0x1428a4e77: mov ecx, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1428a4e7c: mov eax, edx
    *(bytes<0>*)<sym> = t535;

    // 0x1428a4e7e: shr eax, 2
    *(bytes<0>*)<sym> = t536;

    // 0x1428a4e83: mov ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x1428a4e8c: mov r10d, edi
    *(bytes<0>*)<sym> = t532;

    // 0x1428a4e93: mov r15d, edx
    *(bytes<0>*)<sym> = t535;

    // 0x1428a4e99: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t537;
    *(uint8_t*)0x7fff001fecf6 = t538;
    *(uint8_t*)0x7fff001fecf5 = t539;
    *(uint8_t*)0x7fff001fecf4 = t540;
    *(uint8_t*)0x7fff001fecf3 = t541;
    *(uint8_t*)0x7fff001fecf2 = t542;
    *(uint8_t*)0x7fff001fecf1 = t543;
    *(uint64_t*)0x7fff001fecf0 = v5737;

    // 0x1428a4ea0: shr r15d, 3
    *(bytes<0>*)<sym> = t544;

    // 0x1428a4ea4: lea edx, [r10 + r15]
    *(bytes<0>*)<sym> = t545;

    // 0x1428a4eac: cmp cl, r9b
    *(bytes<0>*)<sym> = t546;

    // 0x1428a4eb6: cmp bl, r9b
    *(bytes<0>*)<sym> = t547;

    // 0x1428a4ec0: mov ecx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x1428a4ec7: mov r13d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1428a4eda: mov ebx, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x1428a4ee4: cmp r15b, cl
    *(bytes<0>*)<sym> = t551;

    // 0x1428a4eee: test r10b, 7
    *(bytes<0>*)<sym> = t552;

    // 0x1428a4efc: cmp r13b, cl
    *(bytes<0>*)<sym> = t553;

    // 0x1428a4f07: test al, 7
    *(bytes<0>*)<sym> = t554;

    // 0x1428a4f5e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x68;
    *(uint8_t*)0x7fff001fee1e = 0xc9;
    *(uint8_t*)0x7fff001fee1d = 0x48;
    *(uint8_t*)0x7fff001fee1c = 0xbb;
    *(uint8_t*)0x7fff001fee1b = 0x20;
    *(uint8_t*)0x7fff001fee1a = 0x92;
    *(uint8_t*)0x7fff001fee19 = 0x60;
    *(uint64_t*)0x7fff001fee18 = v6125;

    // 0x1428a4fc5: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x97;
    *(uint8_t*)0x7fff001fecfe = 0x37;
    *(uint8_t*)0x7fff001fecfd = 0x37;
    *(uint8_t*)0x7fff001fecfc = 0x43;
    *(uint8_t*)0x7fff001fecfb = 0xdf;
    *(uint8_t*)0x7fff001fecfa = 0x8d;
    *(uint8_t*)0x7fff001fecf9 = 0x90;
    *(uint64_t*)0x7fff001fecf8 = v6245;

    // 0x1428a5062: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6d;
    *(uint64_t*)0x7fff001ff008 = v6430;

    // 0x1428a506a: add qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = t251;

    // 0x1428a50c4: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t562;
    *(uint8_t*)0x7fff001fedce = t563;
    *(uint8_t*)0x7fff001fedcd = t564;
    *(uint8_t*)0x7fff001fedcc = t565;
    *(uint8_t*)0x7fff001fedcb = t566;
    *(uint8_t*)0x7fff001fedca = t567;
    *(uint8_t*)0x7fff001fedc9 = t568;
    *(uint64_t*)0x7fff001fedc8 = v6561;

    // 0x1428a5155: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v6720;

    // 0x1428a51ba: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x49;
    *(uint8_t*)0x7fff001fedd6 = 0x77;
    *(uint8_t*)0x7fff001fedd5 = 0xf0;
    *(uint8_t*)0x7fff001fedd4 = 0x13;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0xde;
    *(uint8_t*)0x7fff001fedd1 = 0x54;
    *(uint64_t*)0x7fff001fedd0 = v6833;

    // 0x1428a5229: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t576;
    *(uint8_t*)0x7fff001fee16 = t577;
    *(uint8_t*)0x7fff001fee15 = t578;
    *(uint8_t*)0x7fff001fee14 = t579;
    *(uint8_t*)0x7fff001fee13 = t580;
    *(uint8_t*)0x7fff001fee12 = t581;
    *(uint8_t*)0x7fff001fee11 = t582;
    *(uint64_t*)0x7fff001fee10 = v6959;

    // 0x1428a5253: shr esi, cl
    *(bytes<0>*)<sym> = t583;

    // 0x1428a52be: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7077;

    // 0x1428a531d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7243;

    // 0x1428a5328: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t584;
    *(uint8_t*)0x7fff001fedee = t585;
    *(uint8_t*)0x7fff001feded = t586;
    *(uint8_t*)0x7fff001fedec = t587;
    *(uint8_t*)0x7fff001fedeb = t588;
    *(uint8_t*)0x7fff001fedea = t589;
    *(uint8_t*)0x7fff001fede9 = t590;
    *(uint64_t*)0x7fff001fede8 = v7265;

    // 0x1428a5360: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7322;

    // 0x1428a536b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v7344;

    // 0x1428a5444: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a544d: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a548f: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a549b: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a54a9: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a54b4: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a54c2: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t598;
    *(uint8_t*)0x7fff001fee46 = t599;
    *(uint8_t*)0x7fff001fee45 = t600;
    *(uint8_t*)0x7fff001fee44 = t601;
    *(uint8_t*)0x7fff001fee43 = t602;
    *(uint8_t*)0x7fff001fee42 = t603;
    *(uint8_t*)0x7fff001fee41 = t604;
    *(uint64_t*)0x7fff001fee40 = v7802;

    // 0x1428a54c9: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v7815;

    // 0x1428a54d1: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t612;
    *(uint8_t*)0x7fff001fee76 = t613;
    *(uint8_t*)0x7fff001fee75 = t614;
    *(uint8_t*)0x7fff001fee74 = t615;
    *(uint8_t*)0x7fff001fee73 = t616;
    *(uint8_t*)0x7fff001fee72 = t617;
    *(uint8_t*)0x7fff001fee71 = t618;
    *(uint64_t*)0x7fff001fee70 = v7828;

    // 0x1428a54dc: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t619;
    *(uint8_t*)0x7fff001fee8e = t620;
    *(uint8_t*)0x7fff001fee8d = t621;
    *(uint8_t*)0x7fff001fee8c = t622;
    *(uint8_t*)0x7fff001fee8b = t623;
    *(uint8_t*)0x7fff001fee8a = t624;
    *(uint8_t*)0x7fff001fee89 = t625;
    *(uint64_t*)0x7fff001fee88 = v7841;

    // 0x1428a54e0: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t626;
    *(uint8_t*)0x7fff001feece = t627;
    *(uint8_t*)0x7fff001feecd = t628;
    *(uint8_t*)0x7fff001feecc = t629;
    *(uint8_t*)0x7fff001feecb = t630;
    *(uint8_t*)0x7fff001feeca = t631;
    *(uint8_t*)0x7fff001feec9 = t632;
    *(uint64_t*)0x7fff001feec8 = v7406;

    // 0x1428a54e7: mov qword ptr [r14 + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7452;

    // 0x1428a554e: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x7b;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0x3e;
    *(uint8_t*)0x7fff001fef34 = 0x88;
    *(uint8_t*)0x7fff001fef33 = 0xfb;
    *(uint8_t*)0x7fff001fef32 = 0xbe;
    *(uint8_t*)0x7fff001fef31 = 0x3c;
    *(uint64_t*)0x7fff001fef30 = v7993;

    // 0x1428a5587: mov ebx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t407;

    // 0x1428a55f1: and eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t633;

    // 0x1428a5616: mov qword ptr [r14 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8212;

    // 0x1428a561d: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8204;

    // 0x1428a56a9: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x7b;
    *(uint8_t*)0x7fff001fefb6 = 0xd8;
    *(uint8_t*)0x7fff001fefb5 = 0x3e;
    *(uint8_t*)0x7fff001fefb4 = 0x88;
    *(uint8_t*)0x7fff001fefb3 = 0xfb;
    *(uint8_t*)0x7fff001fefb2 = 0xbe;
    *(uint8_t*)0x7fff001fefb1 = 0x3c;
    *(uint64_t*)0x7fff001fefb0 = v8393;

    // 0x1428a5758: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v8578;

    // 0x1403c6cec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6cf1;

    // 0x1403c6cf9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1403c6cfd;

    // 0x140026dba: push r14
    *(uint8_t*)0x7fff001feff7 = t641;
    *(uint8_t*)0x7fff001feff6 = t642;
    *(uint8_t*)0x7fff001feff5 = t643;
    *(uint8_t*)0x7fff001feff4 = t644;
    *(uint8_t*)0x7fff001feff3 = t645;
    *(uint8_t*)0x7fff001feff2 = t646;
    *(uint8_t*)0x7fff001feff1 = t647;
    *(uint64_t*)0x7fff001feff0 = v8832;

    // 0x140026dbc: push rsi
    *(uint8_t*)0x7fff001fefef = t648;
    *(uint8_t*)0x7fff001fefee = t649;
    *(uint8_t*)0x7fff001fefed = t650;
    *(uint8_t*)0x7fff001fefec = t651;
    *(uint8_t*)0x7fff001fefeb = t652;
    *(uint8_t*)0x7fff001fefea = t653;
    *(uint8_t*)0x7fff001fefe9 = t654;
    *(uint64_t*)0x7fff001fefe8 = v8840;

    // 0x140026dbd: push rdi
    *(uint8_t*)0x7fff001fefe7 = t655;
    *(uint8_t*)0x7fff001fefe6 = t656;
    *(uint8_t*)0x7fff001fefe5 = t657;
    *(uint8_t*)0x7fff001fefe4 = t658;
    *(uint8_t*)0x7fff001fefe3 = t659;
    *(uint8_t*)0x7fff001fefe2 = t660;
    *(uint8_t*)0x7fff001fefe1 = t661;
    *(uint64_t*)0x7fff001fefe0 = v8872;

    // 0x140026dbe: push rbx
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v8870;

    // 0x140026dfc: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7 = 0x7b;
    *(uint8_t*)0x6 = 0xd8;
    *(uint8_t*)0x5 = 0x3e;
    *(uint8_t*)0x4 = 0x88;
    *(uint8_t*)0x3 = 0xfb;
    *(uint8_t*)0x2 = 0xbe;
    *(uint8_t*)0x1 = 0x3c;
    *(uint64_t*)0x0 = v8876;

    // 0x140026e37: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x6e;
    *(uint64_t*)0x7fff001fefa8 = 0x140026e39;

    // 0x322b831fd4ac54a4: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t669;
    *(uint8_t*)0x322b831fd4ac54a4 = t669;

    // 0x322b831fd4ac54a6: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t670;
    *(uint8_t*)0x322b831fd4ac54a4 = t670;

    // 0x322b831fd4ac54a8: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t671;
    *(uint8_t*)0x322b831fd4ac54a4 = t671;

    // 0x322b831fd4ac54aa: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t672;
    *(uint8_t*)0x322b831fd4ac54a4 = t672;

    // 0x322b831fd4ac54ac: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t673;
    *(uint8_t*)0x322b831fd4ac54a4 = t673;

    // 0x322b831fd4ac54ae: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t674;
    *(uint8_t*)0x322b831fd4ac54a4 = t674;

    // 0x322b831fd4ac54b0: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t675;
    *(uint8_t*)0x322b831fd4ac54a4 = t675;

    // 0x322b831fd4ac54b2: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t676;
    *(uint8_t*)0x322b831fd4ac54a4 = t676;

    // 0x322b831fd4ac54b4: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t677;
    *(uint8_t*)0x322b831fd4ac54a4 = t677;

    // 0x322b831fd4ac54b6: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t678;
    *(uint8_t*)0x322b831fd4ac54a4 = t678;

    // 0x322b831fd4ac54b8: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t679;
    *(uint8_t*)0x322b831fd4ac54a4 = t679;

    // 0x322b831fd4ac54ba: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t680;
    *(uint8_t*)0x322b831fd4ac54a4 = t680;

    // 0x322b831fd4ac54bc: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t681;
    *(uint8_t*)0x322b831fd4ac54a4 = t681;

    // 0x322b831fd4ac54be: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t682;
    *(uint8_t*)0x322b831fd4ac54a4 = t682;

    // 0x322b831fd4ac54c0: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t683;
    *(uint8_t*)0x322b831fd4ac54a4 = t683;

    // 0x322b831fd4ac54c2: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t684;
    *(uint8_t*)0x322b831fd4ac54a4 = t684;

    // 0x322b831fd4ac54c4: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t685;
    *(uint8_t*)0x322b831fd4ac54a4 = t685;

    // 0x322b831fd4ac54c6: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t686;
    *(uint8_t*)0x322b831fd4ac54a4 = t686;

    // 0x322b831fd4ac54c8: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t687;
    *(uint8_t*)0x322b831fd4ac54a4 = t687;

    // 0x322b831fd4ac54ca: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t688;
    *(uint8_t*)0x322b831fd4ac54a4 = t688;

    // 0x322b831fd4ac54cc: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t689;
    *(uint8_t*)0x322b831fd4ac54a4 = t689;

    // 0x322b831fd4ac54ce: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t690;
    *(uint8_t*)0x322b831fd4ac54a4 = t690;

    // 0x322b831fd4ac54d0: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t691;
    *(uint8_t*)0x322b831fd4ac54a4 = t691;

    // 0x322b831fd4ac54d2: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t692;
    *(uint8_t*)0x322b831fd4ac54a4 = t692;

    // 0x322b831fd4ac54d4: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t693;
    *(uint8_t*)0x322b831fd4ac54a4 = t693;

    // 0x322b831fd4ac54d6: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t694;
    *(uint8_t*)0x322b831fd4ac54a4 = t694;

    // 0x322b831fd4ac54d8: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t695;
    *(uint8_t*)0x322b831fd4ac54a4 = t695;

    // 0x322b831fd4ac54da: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t696;
    *(uint8_t*)0x322b831fd4ac54a4 = t696;

    // 0x322b831fd4ac54dc: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t697;
    *(uint8_t*)0x322b831fd4ac54a4 = t697;

    // 0x322b831fd4ac54de: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t698;
    *(uint8_t*)0x322b831fd4ac54a4 = t698;

    // 0x322b831fd4ac54e0: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t699;
    *(uint8_t*)0x322b831fd4ac54a4 = t699;

    // 0x322b831fd4ac54e2: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t700;
    *(uint8_t*)0x322b831fd4ac54a4 = t700;

    // 0x322b831fd4ac54e4: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t701;
    *(uint8_t*)0x322b831fd4ac54a4 = t701;

    // 0x322b831fd4ac54e6: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t702;
    *(uint8_t*)0x322b831fd4ac54a4 = t702;

    // 0x322b831fd4ac54e8: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t703;
    *(uint8_t*)0x322b831fd4ac54a4 = t703;

    // 0x322b831fd4ac54ea: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t704;
    *(uint8_t*)0x322b831fd4ac54a4 = t704;

    // 0x322b831fd4ac54ec: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t705;
    *(uint8_t*)0x322b831fd4ac54a4 = t705;

    // 0x322b831fd4ac54ee: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t706;
    *(uint8_t*)0x322b831fd4ac54a4 = t706;

    // 0x322b831fd4ac54f0: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t707;
    *(uint8_t*)0x322b831fd4ac54a4 = t707;

    // 0x322b831fd4ac54f2: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t708;
    *(uint8_t*)0x322b831fd4ac54a4 = t708;

    // 0x322b831fd4ac54f4: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t709;
    *(uint8_t*)0x322b831fd4ac54a4 = t709;

    // 0x322b831fd4ac54f6: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t710;
    *(uint8_t*)0x322b831fd4ac54a4 = t710;

    // 0x322b831fd4ac54f8: add byte ptr [rax], al
    *(uint8_t*)0x322b831fd4ac54a4 = t711;
    *(uint8_t*)0x322b831fd4ac54a4 = t711;
```
