# Devirtualized pseudocode — chain driver_1403d2a17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2a17` |
| seed | `0x2c47c0657302c8eb` |
| insns_emulated | `2454` |
| expected_insns | `2267` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2199 |
| raw mem_writes | 2488 |
| stmts after lifting | 4687 |
| constant-only writes before fold | 2556 |
| constant-only writes after fold  | 2556 |
| byte-stores coalesced | 261 |
| stmts killed by DCE | 1788 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2993 ^ v2991)
    t2 = (v2995 * v2991)
    t3 = (v3006 >> 0x3c)
    t4 = (v3015 >> 0x20)
    t5 = (v3017 >> (zext<64>(extract<7:0>(v3008)) & 0x3f))
    t6 = (v3033 ^ v3031)
    t7 = (v3035 * v3031)
    t8 = (v3046 >> 0x3c)
    t9 = (v3055 >> 0x20)
   t10 = (v3057 >> (zext<64>(extract<7:0>(v3048)) & 0x3f))
   t11 = (v3024 ^ v3002)
   t12 = (v3071 * v2991)
   t13 = (v3064 ^ v3042)
   t14 = (v3082 * v3031)
   t15 = (v3106 * v3093)
   t16 = (v3089 ^ v3078)
   t17 = (v3119 ^ v3112)
   t18 = concat(0x0, ((v3133 == 0) ? 0x1 : 0x0))
   t19 = (v3172 ^ v3159)
   t20 = (v3174 * v3159)
   t21 = (v3185 >> 0x3c)
   t22 = (v3194 >> 0x20)
   t23 = (v3196 >> (zext<64>(extract<7:0>(v3187)) & 0x3f))
   t24 = (v3203 ^ v3181)
   t25 = (v3210 * v3159)
   t26 = (v3217 ^ v3078)
   t27 = (v3239 ^ v3221)
   t28 = concat(0x0, ((v3253 == 0) ? 0x1 : 0x0))
   t29 = (v3270 ^ v3268)
   t30 = (v3272 * v3268)
   t31 = (v3283 >> 0x3c)
   t32 = (v3292 >> 0x20)
   t33 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t34 = (v3301 ^ v3279)
   t35 = (v3308 * v3268)
   t36 = (v3315 ^ v3078)
   t37 = concat(0x0, ((v3348 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((v3348 == 0) ? 0x1 : 0x0))
   t39 = (v3378 ^ v3376)
   t40 = (v3380 * v3376)
   t41 = (v3391 >> 0x3c)
   t42 = (v3400 >> 0x20)
   t43 = (v3402 >> (zext<64>(extract<7:0>(v3393)) & 0x3f))
   t44 = (v3409 ^ v3387)
   t45 = (v3416 * v3376)
   t46 = (v3429 ^ v3427)
   t47 = (v3431 * v3427)
   t48 = (v3442 >> 0x3c)
   t49 = (v3451 >> 0x20)
   t50 = (v3453 >> (zext<64>(extract<7:0>(v3444)) & 0x3f))
   t51 = (v3460 ^ v3438)
   t52 = (v3467 * v3427)
   t53 = (v3474 ^ v3423)
   t54 = (v3487 ^ v3485)
   t55 = (v3489 * v3485)
   t56 = (v3500 >> 0x3c)
   t57 = (v3509 >> 0x20)
   t58 = (v3511 >> (zext<64>(extract<7:0>(v3502)) & 0x3f))
   t59 = (v3525 ^ v3478)
   t60 = (v3518 ^ v3496)
   t61 = (v3534 * v3485)
   t62 = (v3541 ^ v3423)
   t63 = (v3563 ^ v3545)
   t64 = (v3565 | v3527)
   t65 = concat(extract<63:8>(v3572), ((v3577 == 1) ? 0x1 : 0x0))
   t66 = (v3583 ^ v3581)
   t67 = (v3585 * v3581)
   t68 = (v3596 >> 0x3c)
   t69 = (v3605 >> 0x20)
   t70 = (v3607 >> (zext<64>(extract<7:0>(v3598)) & 0x3f))
   t71 = (v3614 ^ v3592)
   t72 = (v3621 * v3581)
   t73 = concat(extract<63:8>(v3572), 0x0)
   t74 = (v3628 ^ v3423)
   t75 = concat(0x0, ((v3654 == 1) ? 0x1 : 0x0))
   t76 = (v3266 | v3146)
   t77 = (v4038 | v3363)
   t78 = (v4052 | v3993)
   t79 = (v4066 * v4059)
   t80 = (v4083 + v4068)
   t81 = (v4093 * v4059)
   t82 = (v4099 + v4095)
   t83 = (v4109 * v4059)
   t84 = (v4115 + v4111)
   t85 = (v4125 * v4059)
   t86 = (v4131 + v4127)
   t87 = (v4141 * v4059)
   t88 = (v4147 + v4143)
   t89 = (v4085 * v2054)
   t90 = (v4101 * v2051)
   t91 = (v4117 * v2053)
   t92 = (v4323 + v4355)
   t93 = (v4325 + v4355)
   t94 = zext<?>(v4416)
   t95 = zext<?>(v4419)
   t96 = zext<?>(v4427)
   t97 = zext<?>(v4430)
   t98 = zext<?>(v4438)
   t99 = zext<?>(v4441)
  t100 = zext<?>(v4450)
  t101 = (v3108 >> 0x18)
  t102 = zext<?>(v4496)
  t103 = zext<?>(v4499)
  t104 = concat(0x0, (((~(v4516) & ~(v4520)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4524)
  t106 = zext<?>(v4533)
  t107 = zext<?>(v4536)
  t108 = zext<?>(v4554)
  t109 = (v4555 << 0x18)
  t110 = (v4565 | v4451)
  t111 = zext<?>(v4579)
  t112 = (v4414 >> 0x30)
  t113 = zext<?>(v4622)
  t114 = concat(extract<63:16>(v4623), (extract<15:0>(v4596) + zext<?>(v4616)))
  t115 = concat(0x0, (((~(v4642) & ~(v4646)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4666)
  t118 = zext<?>(v4674)
  t119 = zext<?>(v4682)
  t120 = (v4683 << 0x30)
  t121 = (v4572 & v4698)
  t122 = (v4700 | v4691)
  t123 = (v4714 - v4707)
  t124 = concat(extract<63:8>(v4724), 0x0)
  t125 = zext<?>(v5456)
  t126 = zext<?>(v5459)
  t127 = zext<?>(v5467)
  t128 = zext<?>(v5476)
  t129 = zext<?>(v5485)
  t130 = concat(0x0, (((~(v5533) & ~(v5537)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5541)
  t132 = zext<?>(v5558)
  t133 = concat(0x0, ((v5575 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5583)
  t135 = (v5592 << 0x18)
  t136 = (v5594 | v5486)
  t137 = zext<?>(v5617)
  t138 = concat(0x0, (((~(v5635) & ~(v5639)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((v5655 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5659)
  t141 = zext<?>(v5667)
  t142 = concat(0x0, ((v5687 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5691)
  t144 = zext<?>(v5699)
  t145 = zext<?>(v5708)
  t146 = (v5601 & v5717)
  t147 = (v5709 << 0x30)
  t148 = (v5719 | v5726)
  t149 = (v5740 - v5733)
  t150 = (v5765 * v4297)
  t151 = zext<?>(v5773)
  t152 = concat(extract<63:8>(v5774), 0x0)
  t153 = zext<?>(v5783)
  t154 = zext<?>(v5790)
  t155 = concat(extract<63:8>(v5784), (extract<7:0>((v5771 + v5767)) - extract<7:0>((v5776 + v5776))))
  t156 = zext<?>(v5801)
  t157 = concat(extract<63:8>(v5802), 0x0)
  t158 = zext<?>(v5811)
  t159 = zext<?>(v5814)
  t160 = concat(extract<63:8>(v5815), 0x0)
  t161 = zext<?>(v5829)
  t162 = concat(extract<63:8>(v5830), (extract<7:0>(v5786) & 0x7))
  t163 = concat(extract<63:8>(v5788), (extract<7:0>((v5771 + v5767)) & 0x7))
  t164 = zext<?>(v5846)
  t165 = concat(extract<63:8>(v5847), 0x0)
  t166 = zext<?>(v5856)
  t167 = zext<?>(v5872)
  t168 = zext<?>(v5880)
  t169 = concat(extract<63:8>(v5873), (extract<7:0>(v5872) & 0x7))
  t170 = concat(extract<63:8>(v5486), (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v5784), ((extract<7:0>((v5771 + v5767)) - extract<7:0>((v5776 + v5776))) & 0x7))
  t172 = concat(extract<63:8>(v5788), (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v5881), (extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)))
  t174 = zext<?>(v5925)
  t175 = concat(extract<63:8>(v5881), ((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)))
  t176 = zext<?>(v5944)
  t177 = concat(extract<63:8>(v5881), (((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) << 0x3))
  t178 = concat(extract<63:8>(v5881), ((((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v5771 + v5767)) - extract<7:0>((v5776 + v5776))) & 0x7)))
  t179 = concat(extract<63:8>(v5926), ((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) & 0x7))
  t180 = concat(extract<63:8>(v5945), (((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) & 0x7))
  t181 = zext<?>(v5993)
  t182 = concat(extract<63:8>(v5994), (extract<7:0>(v5859) >> 0x6))
  t183 = concat(extract<63:8>(v5873), (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))
  t184 = concat(extract<63:8>(v5847), (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v5847), ((v6033 == 1) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v5847), (((v6033 == 1) ? 0x1 : 0x0) & (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)))
  t187 = concat(extract<63:8>(v5847), ((((v6033 == 1) ? 0x1 : 0x0) & (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) | (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v5926), (((~(v6053) & ~(v6057)) == 1) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v5815), (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v5815), -((((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)))
  t191 = concat(0x1400890, ((v6097 == 1) ? 0x1 : 0x0))
  t192 = concat(0x1400890, (((v6097 == 1) ? 0x1 : 0x0) & (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)))
  t193 = concat(0x1400890, ((((v6097 == 1) ? 0x1 : 0x0) & (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) | (((~(v6053) & ~(v6057)) == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v5994), ((extract<7:0>(v5859) >> 0x6) + ((((v6033 == 1) ? 0x1 : 0x0) & (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) | (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))))
  t195 = concat(extract<63:8>(v5994), (((extract<7:0>(v5859) >> 0x6) + ((((v6033 == 1) ? 0x1 : 0x0) & (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) | (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))) - ((((v6097 == 1) ? 0x1 : 0x0) & (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) | (((~(v6053) & ~(v6057)) == 1) ? 0x1 : 0x0))))
  t196 = concat(extract<63:8>(v5994), ((((extract<7:0>(v5859) >> 0x6) + ((((v6033 == 1) ? 0x1 : 0x0) & (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) | (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))) - ((((v6097 == 1) ? 0x1 : 0x0) & (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) | (((~(v6053) & ~(v6057)) == 1) ? 0x1 : 0x0))) << 0x6))
  t197 = concat(extract<63:8>(v5881), (((((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v5771 + v5767)) - extract<7:0>((v5776 + v5776))) & 0x7)) & 0x3f))
  t198 = concat(extract<63:8>(v5881), ((((((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v5771 + v5767)) - extract<7:0>((v5776 + v5776))) & 0x7)) & 0x3f) | ((((extract<7:0>(v5859) >> 0x6) + ((((v6033 == 1) ? 0x1 : 0x0) & (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) | (((~(v6012) & ~(v6016)) == 1) ? 0x1 : 0x0))) - ((((v6097 == 1) ? 0x1 : 0x0) & (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) | (((~(v6053) & ~(v6057)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t199 = (v6697 | v3128)
  t200 = concat(extract<63:8>(v6699), ((v6704 == 1) ? 0x1 : 0x0))
  t201 = (v6728 ^ v6726)
  t202 = (v6730 * v6726)
  t203 = (v6741 >> 0x3c)
  t204 = (v6750 >> 0x20)
  t205 = (v6752 >> (zext<64>(extract<7:0>(v6743)) & 0x3f))
  t206 = (v6759 ^ v6737)
  t207 = (v6766 * v6726)
  t208 = (v6773 ^ v3078)
  t209 = (v6795 - v6651)
  t210 = (v6813 + v6805)
  t211 = (v6825 ^ v6823)
  t212 = (v6827 * v6823)
  t213 = (v6838 >> 0x3c)
  t214 = (v6847 >> 0x20)
  t215 = (v6849 >> (zext<64>(extract<7:0>(v6840)) & 0x3f))
  t216 = (v6856 ^ v6834)
  t217 = (v6863 * v6823)
  t218 = (v6870 ^ v3423)
  t219 = (v6896 - v6651)
  t220 = (v6922 + v6914)
  t221 = (v6960 * v4059)
  t222 = (v6966 + v6962)
  t223 = (v7247 - v7230)
  t224 = (v7263 + v7255)
  t225 = (v7273 - v7230)
  t226 = (v7343 - v7336)
  t227 = (v7353 + v7345)
  t228 = (v7602 * v7604)
  t229 = (v7614 ^ v7610)
  t230 = (v7616 * v7610)
  t231 = (v7627 >> 0x3c)
  t232 = (v7636 >> 0x20)
  t233 = (v7638 >> (zext<64>(extract<7:0>(v7629)) & 0x3f))
  t234 = (v7652 + v7606)
  t235 = (v7612 ^ v7662)
  t236 = (v7664 * v7662)
  t237 = (v7675 >> 0x3c)
  t238 = (v7684 >> 0x20)
  t239 = (v7686 >> (zext<64>(extract<7:0>(v7677)) & 0x3f))
  t240 = (v7645 ^ v7623)
  t241 = (v7693 ^ v7671)
  t242 = (v7707 * v7662)
  t243 = (v7700 * v7610)
  t244 = (v7722 ^ v7714)
  t245 = (v7731 ^ v7724)
  t246 = (v7740 * v7733)
  t247 = -(v7604)
  t248 = (v7796 + v7742)
  t249 = (v7798 + v7788)
  t250 = zext<?>(v7875)
  t251 = zext<?>(v7878)
  t252 = zext<?>(v7886)
  t253 = (v7894 * v7879)
  t254 = concat(extract<63:8>(v7887), (extract<7:0>(v7886) + 0x2c))
  t255 = zext<?>(v7908)
  t256 = zext<?>(v7911)
  t257 = (v7919 * v7879)
  t258 = (v7925 * v7912)
  t259 = (v7896 - v7931)
  t260 = (v7921 - v7945)
  t261 = (v7927 - v7945)
  t262 = (v8167 & v8165)
  t263 = (v8176 | v8169)
  t264 = (v7577 + v7583)
  t265 = (v8193 * v8178)
  t266 = (v8382 * v8178)
  t267 = (v8388 * v8165)
  t268 = (v8384 + v8165)
  t269 = (v8390 + v8384)
  t270 = (v8495 * v8497)
  t271 = (v8503 + v8497)
  t272 = (v8559 - v8555)
  t273 = (v8515 - v8555)
  t274 = (v8642 - v8638)
  t275 = (v8634 - v8638)
  t276 = (v8638 + v7583)
  t277 = (v8785 - v8739)
  t278 = (v8813 + v8811)
  t279 = (v8952 + v6777)
  t280 = (v9402 ^ v9400)
  t281 = (v9404 * v9400)
  t282 = (v9415 >> 0x3c)
  t283 = (v9424 >> 0x20)
  t284 = (v9426 >> (zext<64>(extract<7:0>(v9417)) & 0x3f))
  t285 = (v9433 ^ v9411)
  t286 = (v9451 ^ v9449)
  t287 = (v9453 * v9449)
  t288 = (v9464 >> 0x3c)
  t289 = (v9473 >> 0x20)
  t290 = (v9475 >> (zext<64>(extract<7:0>(v9466)) & 0x3f))
  t291 = (v9447 * v9400)
  t292 = (v9482 ^ v9460)
  t293 = (v9493 * v9449)
  t294 = (v9500 ^ v9489)
  t295 = (v9511 ^ v9504)
  t296 = concat(0x0, ((v9525 == 0) ? 0x1 : 0x0))
  t297 = (v9553 ^ v9540)
  t298 = (v9555 * v9540)
  t299 = (v9566 >> 0x3c)
  t300 = (v9575 >> 0x20)
  t301 = (v9577 >> (zext<64>(extract<7:0>(v9568)) & 0x3f))
  t302 = (v9584 ^ v9562)
  t303 = (v9591 * v9540)
  t304 = (v9598 ^ v9489)
  t305 = (v9620 ^ v9602)
  t306 = concat(0x0, ((v9634 == 0) ? 0x1 : 0x0))
  t307 = (v9651 ^ v9649)
  t308 = (v9653 * v9649)
  t309 = (v9664 >> 0x3c)
  t310 = (v9673 >> 0x20)
  t311 = (v9675 >> (zext<64>(extract<7:0>(v9666)) & 0x3f))
  t312 = (v9682 ^ v9660)
  t313 = (v9689 * v9649)
  t314 = (v9696 ^ v9489)
  t315 = concat(0x0, ((v9729 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((v9729 == 0) ? 0x1 : 0x0))
  t317 = (v9761 ^ v9748)
  t318 = (v9763 * v9748)
  t319 = (v9774 >> 0x3c)
  t320 = (v9783 >> 0x20)
  t321 = (v9785 >> (zext<64>(extract<7:0>(v9776)) & 0x3f))
  t322 = (v9792 ^ v9770)
  t323 = (v9799 * v9748)
  t324 = (v9812 ^ v9810)
  t325 = (v9814 * v9810)
  t326 = (v9825 >> 0x3c)
  t327 = (v9834 >> 0x20)
  t328 = (v9836 >> (zext<64>(extract<7:0>(v9827)) & 0x3f))
  t329 = (v9843 ^ v9821)
  t330 = (v9850 * v9810)
  t331 = (v9806 ^ v9857)
  t332 = (v9868 ^ v9861)
  t333 = (v9879 ^ v9877)
  t334 = (v9892 * v9877)
  t335 = (v9903 >> 0x3c)
  t336 = (v9912 >> 0x20)
  t337 = (v9914 >> (zext<64>(extract<7:0>(v9905)) & 0x3f))
  t338 = (v9921 ^ v9899)
  t339 = (v9928 * v9877)
  t340 = (v9935 ^ v9857)
  t341 = (v9746 ^ v9957)
  t342 = (v9959 * v9957)
  t343 = (v9970 >> 0x3c)
  t344 = (v9979 >> 0x20)
  t345 = (v9981 >> (zext<64>(extract<7:0>(v9972)) & 0x3f))
  t346 = (v9995 ^ v9939)
  t347 = (v9997 | v9870)
  t348 = (v9988 ^ v9966)
  t349 = (v10011 * v9957)
  t350 = (v10018 ^ v9857)
  t351 = (v10029 ^ v10022)
  t352 = (v10031 | v10004)
  t353 = concat(0x0, ((v10061 == 1) ? 0x1 : 0x0))
  t354 = (v9538 | v9357)
  t355 = (v9647 | v10065)
  t356 = (v9744 | v10072)
  t357 = (v10142 * v10135)
  t358 = (v10148 + v10144)
  t359 = (v10150 * v7848)
  t360 = (v10889 * v10294)
  t361 = (v12663 | v9520)
  t362 = concat(0x0, ((v12670 == 1) ? 0x1 : 0x0))
  t363 = (v12683 ^ v12681)
  t364 = (v12685 * v12681)
  t365 = (v12696 >> 0x3c)
  t366 = (v12705 >> 0x20)
  t367 = (v12707 >> (zext<64>(extract<7:0>(v12698)) & 0x3f))
  t368 = (v12714 ^ v12692)
  t369 = (v12743 * v12681)
  t370 = (v12750 ^ v9489)
  t371 = (v12772 - v12619)
  t372 = (v12792 ^ v12790)
  t373 = (v12794 * v12790)
  t374 = (v12805 >> 0x3c)
  t375 = (v12814 >> 0x20)
  t376 = (v12816 >> (zext<64>(extract<7:0>(v12807)) & 0x3f))
  t377 = (v12830 + v12782)
  t378 = (v12823 ^ v12801)
  t379 = (v12840 * v12790)
  t380 = (v12847 ^ v9857)
  t381 = (v12969 + v12851)
  t382 = (v12851 - v12619)
  t383 = (v13053 + v13045)
  t384 = (v13334 - v13315)
  t385 = (v13336 + v13344)
  t386 = (v13395 - v13133)
  t387 = (v13416 + v13408)
  t388 = (v13535 - v13502)
  t389 = (v13537 + v13512)
  t390 = (v12754 + v12882)
  t391 = (v13627 + v13619)
  t392 = (v13648 - v10390)
  t393 = (v13779 * v13781)
  t394 = (v13781 - v13787)
  t395 = (v13783 - v13787)
  t396 = (v13801 - v13797)
  t397 = (v14095 - v14097)
  t398 = (v14107 + v14097)
  t399 = (v14130 - v14132)
  t400 = (v14142 + v14132)
  t401 = (v14297 - v14299)
  t402 = (v14309 + v14299)
  t403 = (v14345 + v13797)
  t404 = (v13789 - v13797)
  t405 = (v14404 - v14406)
  t406 = (v14406 + v14416)
  t407 = (v14408 - v14416)
  t408 = (v14466 - v14468)
  t409 = (v14478 + v14468)
  t410 = (v14641 + v14633)
  t411 = extract<63:56>(v2048)
  t412 = extract<55:48>(v2048)
  t413 = extract<47:40>(v2048)
  t414 = extract<39:32>(v2048)
  t415 = extract<31:24>(v2048)
  t416 = extract<23:16>(v2048)
  t417 = extract<15:8>(v2048)
  t418 = extract<63:56>(v2050)
  t419 = extract<55:48>(v2050)
  t420 = extract<47:40>(v2050)
  t421 = extract<39:32>(v2050)
  t422 = extract<31:24>(v2050)
  t423 = extract<23:16>(v2050)
  t424 = extract<15:8>(v2050)
  t425 = extract<63:56>(v2054)
  t426 = extract<55:48>(v2054)
  t427 = extract<47:40>(v2054)
  t428 = extract<39:32>(v2054)
  t429 = extract<31:24>(v2054)
  t430 = extract<23:16>(v2054)
  t431 = extract<15:8>(v2054)
  t432 = extract<63:56>(v2058)
  t433 = extract<55:48>(v2058)
  t434 = extract<47:40>(v2058)
  t435 = extract<39:32>(v2058)
  t436 = extract<31:24>(v2058)
  t437 = extract<23:16>(v2058)
  t438 = extract<15:8>(v2058)
  t439 = extract<63:56>(v2056)
  t440 = extract<55:48>(v2056)
  t441 = extract<47:40>(v2056)
  t442 = extract<39:32>(v2056)
  t443 = extract<31:24>(v2056)
  t444 = extract<23:16>(v2056)
  t445 = extract<15:8>(v2056)
  t446 = extract<63:56>(v2051)
  t447 = extract<55:48>(v2051)
  t448 = extract<47:40>(v2051)
  t449 = extract<39:32>(v2051)
  t450 = extract<31:24>(v2051)
  t451 = extract<23:16>(v2051)
  t452 = extract<15:8>(v2051)
  t453 = extract<63:56>(v2053)
  t454 = extract<55:48>(v2053)
  t455 = extract<47:40>(v2053)
  t456 = extract<39:32>(v2053)
  t457 = extract<31:24>(v2053)
  t458 = extract<23:16>(v2053)
  t459 = extract<15:8>(v2053)
  t460 = extract<63:56>(v2055)
  t461 = extract<55:48>(v2055)
  t462 = extract<47:40>(v2055)
  t463 = extract<39:32>(v2055)
  t464 = extract<31:24>(v2055)
  t465 = extract<23:16>(v2055)
  t466 = extract<15:8>(v2055)
  t467 = extract<63:56>(v2057)
  t468 = extract<55:48>(v2057)
  t469 = extract<47:40>(v2057)
  t470 = extract<39:32>(v2057)
  t471 = extract<31:24>(v2057)
  t472 = extract<23:16>(v2057)
  t473 = extract<15:8>(v2057)
  t474 = extract<63:56>(v2403)
  t475 = extract<55:48>(v2403)
  t476 = extract<47:40>(v2403)
  t477 = extract<39:32>(v2403)
  t478 = extract<31:24>(v2403)
  t479 = extract<23:16>(v2403)
  t480 = extract<15:8>(v2403)
  t481 = extract<63:56>(v2059)
  t482 = extract<55:48>(v2059)
  t483 = extract<47:40>(v2059)
  t484 = extract<39:32>(v2059)
  t485 = extract<31:24>(v2059)
  t486 = extract<23:16>(v2059)
  t487 = extract<15:8>(v2059)
  t488 = extract<63:56>(v2049)
  t489 = extract<55:48>(v2049)
  t490 = extract<47:40>(v2049)
  t491 = extract<39:32>(v2049)
  t492 = extract<31:24>(v2049)
  t493 = extract<23:16>(v2049)
  t494 = extract<15:8>(v2049)
  t495 = extract<63:56>(v3093)
  t496 = extract<55:48>(v3093)
  t497 = extract<47:40>(v3093)
  t498 = extract<39:32>(v3093)
  t499 = extract<31:24>(v3093)
  t500 = extract<23:16>(v3093)
  t501 = extract<15:8>(v3093)
  t502 = extract<63:56>(v3128)
  t503 = extract<55:48>(v3128)
  t504 = extract<47:40>(v3128)
  t505 = extract<39:32>(v3128)
  t506 = extract<31:24>(v3128)
  t507 = extract<23:16>(v3128)
  t508 = extract<15:8>(v3128)
  t509 = extract<63:56>(v2794)
  t510 = extract<55:48>(v2794)
  t511 = extract<47:40>(v2794)
  t512 = extract<39:32>(v2794)
  t513 = extract<31:24>(v2794)
  t514 = extract<23:16>(v2794)
  t515 = extract<15:8>(v2794)
  t516 = extract<63:56>(v3078)
  t517 = extract<55:48>(v3078)
  t518 = extract<47:40>(v3078)
  t519 = extract<39:32>(v3078)
  t520 = extract<31:24>(v3078)
  t521 = extract<23:16>(v3078)
  t522 = extract<15:8>(v3078)
  t523 = extract<63:56>(v3248)
  t524 = extract<55:48>(v3248)
  t525 = extract<47:40>(v3248)
  t526 = extract<39:32>(v3248)
  t527 = extract<31:24>(v3248)
  t528 = extract<23:16>(v3248)
  t529 = extract<15:8>(v3248)
  t530 = (v3319 - v3326)
  t531 = extract<63:56>(v3423)
  t532 = extract<55:48>(v3423)
  t533 = extract<47:40>(v3423)
  t534 = extract<39:32>(v3423)
  t535 = extract<31:24>(v3423)
  t536 = extract<23:16>(v3423)
  t537 = extract<15:8>(v3423)
  t538 = (v3639 - v3646)
  t539 = extract<63:56>(v4059)
  t540 = extract<55:48>(v4059)
  t541 = extract<47:40>(v4059)
  t542 = extract<39:32>(v4059)
  t543 = extract<31:24>(v4059)
  t544 = extract<23:16>(v4059)
  t545 = extract<15:8>(v4059)
  t546 = extract<63:56>(v4157)
  t547 = extract<55:48>(v4157)
  t548 = extract<47:40>(v4157)
  t549 = extract<39:32>(v4157)
  t550 = extract<31:24>(v4157)
  t551 = extract<23:16>(v4157)
  t552 = extract<15:8>(v4157)
  t553 = extract<63:56>(v4172)
  t554 = extract<55:48>(v4172)
  t555 = extract<47:40>(v4172)
  t556 = extract<39:32>(v4172)
  t557 = extract<31:24>(v4172)
  t558 = extract<23:16>(v4172)
  t559 = extract<15:8>(v4172)
  t560 = extract<63:56>(v4187)
  t561 = extract<55:48>(v4187)
  t562 = extract<47:40>(v4187)
  t563 = extract<39:32>(v4187)
  t564 = extract<31:24>(v4187)
  t565 = extract<23:16>(v4187)
  t566 = extract<15:8>(v4187)
  t567 = extract<63:56>(v4245)
  t568 = extract<55:48>(v4245)
  t569 = extract<47:40>(v4245)
  t570 = extract<39:32>(v4245)
  t571 = extract<31:24>(v4245)
  t572 = extract<23:16>(v4245)
  t573 = extract<15:8>(v4245)
  t574 = extract<63:56>(v4258)
  t575 = extract<55:48>(v4258)
  t576 = extract<47:40>(v4258)
  t577 = extract<39:32>(v4258)
  t578 = extract<31:24>(v4258)
  t579 = extract<23:16>(v4258)
  t580 = extract<15:8>(v4258)
  t581 = extract<63:56>(v4297)
  t582 = extract<55:48>(v4297)
  t583 = extract<47:40>(v4297)
  t584 = extract<39:32>(v4297)
  t585 = extract<31:24>(v4297)
  t586 = extract<23:16>(v4297)
  t587 = extract<15:8>(v4297)
  t588 = extract<63:56>(v4310)
  t589 = extract<55:48>(v4310)
  t590 = extract<47:40>(v4310)
  t591 = extract<39:32>(v4310)
  t592 = extract<31:24>(v4310)
  t593 = extract<23:16>(v4310)
  t594 = extract<15:8>(v4310)
  t595 = extract<63:56>(v4374)
  t596 = extract<55:48>(v4374)
  t597 = extract<47:40>(v4374)
  t598 = extract<39:32>(v4374)
  t599 = extract<31:24>(v4374)
  t600 = extract<23:16>(v4374)
  t601 = extract<15:8>(v4374)
  t602 = extract<63:56>(v4393)
  t603 = extract<55:48>(v4393)
  t604 = extract<47:40>(v4393)
  t605 = extract<39:32>(v4393)
  t606 = extract<31:24>(v4393)
  t607 = extract<23:16>(v4393)
  t608 = extract<15:8>(v4393)
  t609 = extract<31:0>(v4414)
  t610 = (v4416 & 0xffffff)
  t611 = extract<31:0>(v3108)
  t612 = (v4427 & 0xffffff)
  t613 = (v4438 + 0xc)
  t614 = (v4441 & 0xffffff)
  t615 = extract<63:56>(v3108)
  t616 = extract<55:48>(v3108)
  t617 = extract<47:40>(v3108)
  t618 = extract<39:32>(v3108)
  t619 = extract<31:24>(v3108)
  t620 = extract<23:16>(v3108)
  t621 = extract<15:8>(v3108)
  t622 = extract<31:0>(v4489)
  t623 = (v4496 & 0xffffff)
  t624 = (v4419 - v4430)
  t625 = extract<31:0>(v4522)
  t626 = extract<31:0>((v4525 + v4489))
  t627 = (v4533 & 0xffffff)
  t628 = (v4450 - v4430)
  t629 = ((v4524 + extract<31:0>(v4489)) + zext<?>(v4546))
  t630 = (v4554 & 0xffffff)
  t631 = extract<63:56>(v4596)
  t632 = extract<55:48>(v4596)
  t633 = extract<47:40>(v4596)
  t634 = extract<39:32>(v4596)
  t635 = extract<31:24>(v4596)
  t636 = extract<23:16>(v4596)
  t637 = extract<15:8>(v4596)
  t638 = (v4579 - v4536)
  t639 = extract<31:0>(v4596)
  t640 = (v4499 - v4536)
  t641 = (v4524 & 0xffffff)
  t642 = (extract<31:0>(v4664) & extract<31:0>(v4522))
  t643 = (v4666 | extract<31:0>(v4648))
  t644 = (v4674 + extract<31:0>(v4625))
  t645 = extract<63:56>(v4724)
  t646 = extract<55:48>(v4724)
  t647 = extract<47:40>(v4724)
  t648 = extract<39:32>(v4724)
  t649 = extract<31:24>(v4724)
  t650 = extract<23:16>(v4724)
  t651 = extract<15:8>(v4724)
  t652 = extract<31:0>(v5454)
  t653 = (v5456 & 0xffffff)
  t654 = (v5467 + 0xc)
  t655 = (v5476 & 0xffffff)
  t656 = -(v5459)
  t657 = (extract<31:0>(v4489) + extract<31:0>(v5539))
  t658 = (0xffffff & v5541)
  t659 = (v5485 - 0xc)
  t660 = (v5541 + extract<31:0>(v5581))
  t661 = -(v5558)
  t662 = (v5541 & 0xffffff)
  t663 = (extract<31:0>(v5657) & extract<31:0>(v5539))
  t664 = (v5659 | extract<31:0>(v5641))
  t665 = (v5583 & 0xffffff)
  t666 = (extract<31:0>(v5689) & extract<31:0>(v5581))
  t667 = (v5691 + v5617)
  t668 = (v5699 + v5667)
  t669 = extract<63:56>(v5750)
  t670 = extract<55:48>(v5750)
  t671 = extract<47:40>(v5750)
  t672 = extract<39:32>(v5750)
  t673 = extract<31:24>(v5750)
  t674 = extract<23:16>(v5750)
  t675 = extract<15:8>(v5750)
  t676 = extract<31:0>(v5771)
  t677 = extract<31:0>((v5771 + v5767))
  t678 = extract<31:0>((v5776 + v5776))
  t679 = extract<31:0>(v5786)
  t680 = (v5811 >> 0x2)
  t681 = extract<63:56>(v5786)
  t682 = extract<55:48>(v5786)
  t683 = extract<47:40>(v5786)
  t684 = extract<39:32>(v5786)
  t685 = extract<31:24>(v5786)
  t686 = extract<23:16>(v5786)
  t687 = extract<15:8>(v5786)
  t688 = (v5856 >> 0x3)
  t689 = extract<31:0>((v5849 + v5873))
  t690 = ((extract<7:0>(v5786) & 0x7) - (extract<7:0>((v5771 + v5767)) & 0x7))
  t691 = (((extract<7:0>((v5771 + v5767)) - extract<7:0>((v5776 + v5776))) & 0x7) - (extract<7:0>((v5771 + v5767)) & 0x7))
  t692 = extract<31:0>(v5917)
  t693 = extract<31:0>(v5936)
  t694 = extract<31:0>(v5859)
  t695 = ((extract<7:0>(v5872) & 0x7) - ((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) & 0x7))
  t696 = ((((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0) & 0x7)
  t697 = ((((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) - (((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) & 0x7) - ((extract<7:0>((v5849 + v5873)) + (((~(v5892) & ~(v5896)) == 1) ? 0x1 : 0x0)) & 0x7))
  t698 = (-((((~(v5909) & ~(v5913)) == 1) ? 0x1 : 0x0)) & 0x7)
  t699 = extract<63:56>(v6777)
  t700 = extract<55:48>(v6777)
  t701 = extract<47:40>(v6777)
  t702 = extract<39:32>(v6777)
  t703 = extract<31:24>(v6777)
  t704 = extract<23:16>(v6777)
  t705 = extract<15:8>(v6777)
  t706 = extract<63:56>(v6874)
  t707 = extract<55:48>(v6874)
  t708 = extract<47:40>(v6874)
  t709 = extract<39:32>(v6874)
  t710 = extract<31:24>(v6874)
  t711 = extract<23:16>(v6874)
  t712 = extract<15:8>(v6874)
  t713 = extract<63:56>(v7315)
  t714 = extract<55:48>(v7315)
  t715 = extract<47:40>(v7315)
  t716 = extract<39:32>(v7315)
  t717 = extract<31:24>(v7315)
  t718 = extract<23:16>(v7315)
  t719 = extract<15:8>(v7315)
  t720 = extract<63:56>(v7413)
  t721 = extract<55:48>(v7413)
  t722 = extract<47:40>(v7413)
  t723 = extract<39:32>(v7413)
  t724 = extract<31:24>(v7413)
  t725 = extract<23:16>(v7413)
  t726 = extract<15:8>(v7413)
  t727 = extract<31:0>(v7873)
  t728 = (v7875 >> 0x4)
  t729 = (extract<31:0>(v7714) ^ extract<31:0>(v7718))
  t730 = extract<31:0>(v7900)
  t731 = (extract<31:0>(v7873) >> (zext<32>((extract<7:0>(v7886) + 0x2c)) & 0x1f))
  t732 = extract<63:56>(v8230)
  t733 = extract<55:48>(v8230)
  t734 = extract<47:40>(v8230)
  t735 = extract<39:32>(v8230)
  t736 = extract<31:24>(v8230)
  t737 = extract<23:16>(v8230)
  t738 = extract<15:8>(v8230)
  t739 = extract<63:56>(v8243)
  t740 = extract<55:48>(v8243)
  t741 = extract<47:40>(v8243)
  t742 = extract<39:32>(v8243)
  t743 = extract<31:24>(v8243)
  t744 = extract<23:16>(v8243)
  t745 = extract<15:8>(v8243)
  t746 = extract<63:56>(v8267)
  t747 = extract<55:48>(v8267)
  t748 = extract<47:40>(v8267)
  t749 = extract<39:32>(v8267)
  t750 = extract<31:24>(v8267)
  t751 = extract<23:16>(v8267)
  t752 = extract<15:8>(v8267)
  t753 = extract<63:56>(v8185)
  t754 = extract<55:48>(v8185)
  t755 = extract<47:40>(v8185)
  t756 = extract<39:32>(v8185)
  t757 = extract<31:24>(v8185)
  t758 = extract<23:16>(v8185)
  t759 = extract<15:8>(v8185)
  t760 = extract<63:56>(v8291)
  t761 = extract<55:48>(v8291)
  t762 = extract<47:40>(v8291)
  t763 = extract<39:32>(v8291)
  t764 = extract<31:24>(v8291)
  t765 = extract<23:16>(v8291)
  t766 = extract<15:8>(v8291)
  t767 = extract<63:56>(v8317)
  t768 = extract<55:48>(v8317)
  t769 = extract<47:40>(v8317)
  t770 = extract<39:32>(v8317)
  t771 = extract<31:24>(v8317)
  t772 = extract<23:16>(v8317)
  t773 = extract<15:8>(v8317)
  t774 = extract<63:56>(v7848)
  t775 = extract<55:48>(v7848)
  t776 = extract<47:40>(v7848)
  t777 = extract<39:32>(v7848)
  t778 = extract<31:24>(v7848)
  t779 = extract<23:16>(v7848)
  t780 = extract<15:8>(v7848)
  t781 = extract<63:56>(v8033)
  t782 = extract<55:48>(v8033)
  t783 = extract<47:40>(v8033)
  t784 = extract<39:32>(v8033)
  t785 = extract<31:24>(v8033)
  t786 = extract<23:16>(v8033)
  t787 = extract<15:8>(v8033)
  t788 = extract<63:56>(v8476)
  t789 = extract<55:48>(v8476)
  t790 = extract<47:40>(v8476)
  t791 = extract<39:32>(v8476)
  t792 = extract<31:24>(v8476)
  t793 = extract<23:16>(v8476)
  t794 = extract<15:8>(v8476)
  t795 = extract<63:56>(v8615)
  t796 = extract<55:48>(v8615)
  t797 = extract<47:40>(v8615)
  t798 = extract<39:32>(v8615)
  t799 = extract<31:24>(v8615)
  t800 = extract<23:16>(v8615)
  t801 = extract<15:8>(v8615)
  t802 = extract<63:56>(v8694)
  t803 = extract<55:48>(v8694)
  t804 = extract<47:40>(v8694)
  t805 = extract<39:32>(v8694)
  t806 = extract<31:24>(v8694)
  t807 = extract<23:16>(v8694)
  t808 = extract<15:8>(v8694)
  t809 = extract<63:56>(v8960)
  t810 = extract<55:48>(v8960)
  t811 = extract<47:40>(v8960)
  t812 = extract<39:32>(v8960)
  t813 = extract<31:24>(v8960)
  t814 = extract<23:16>(v8960)
  t815 = extract<15:8>(v8960)
  t816 = extract<63:56>(v9163)
  t817 = extract<55:48>(v9163)
  t818 = extract<47:40>(v9163)
  t819 = extract<39:32>(v9163)
  t820 = extract<31:24>(v9163)
  t821 = extract<23:16>(v9163)
  t822 = extract<15:8>(v9163)
  t823 = extract<63:56>(v9520)
  t824 = extract<55:48>(v9520)
  t825 = extract<47:40>(v9520)
  t826 = extract<39:32>(v9520)
  t827 = extract<31:24>(v9520)
  t828 = extract<23:16>(v9520)
  t829 = extract<15:8>(v9520)
  t830 = extract<63:56>(v9192)
  t831 = extract<55:48>(v9192)
  t832 = extract<47:40>(v9192)
  t833 = extract<39:32>(v9192)
  t834 = extract<31:24>(v9192)
  t835 = extract<23:16>(v9192)
  t836 = extract<15:8>(v9192)
  t837 = extract<63:56>(v9489)
  t838 = extract<55:48>(v9489)
  t839 = extract<47:40>(v9489)
  t840 = extract<39:32>(v9489)
  t841 = extract<31:24>(v9489)
  t842 = extract<23:16>(v9489)
  t843 = extract<15:8>(v9489)
  t844 = extract<63:56>(v9629)
  t845 = extract<55:48>(v9629)
  t846 = extract<47:40>(v9629)
  t847 = extract<39:32>(v9629)
  t848 = extract<31:24>(v9629)
  t849 = extract<23:16>(v9629)
  t850 = extract<15:8>(v9629)
  t851 = (v9700 - v9707)
  t852 = extract<63:56>(v9746)
  t853 = extract<55:48>(v9746)
  t854 = extract<47:40>(v9746)
  t855 = extract<39:32>(v9746)
  t856 = extract<31:24>(v9746)
  t857 = extract<23:16>(v9746)
  t858 = extract<15:8>(v9746)
  t859 = extract<63:56>(v9857)
  t860 = extract<55:48>(v9857)
  t861 = extract<47:40>(v9857)
  t862 = extract<39:32>(v9857)
  t863 = extract<31:24>(v9857)
  t864 = extract<23:16>(v9857)
  t865 = extract<15:8>(v9857)
  t866 = extract<63:56>(v10160)
  t867 = extract<55:48>(v10160)
  t868 = extract<47:40>(v10160)
  t869 = extract<39:32>(v10160)
  t870 = extract<31:24>(v10160)
  t871 = extract<23:16>(v10160)
  t872 = extract<15:8>(v10160)
  t873 = extract<63:56>(v10188)
  t874 = extract<55:48>(v10188)
  t875 = extract<47:40>(v10188)
  t876 = extract<39:32>(v10188)
  t877 = extract<31:24>(v10188)
  t878 = extract<23:16>(v10188)
  t879 = extract<15:8>(v10188)
  t880 = extract<63:56>(v10214)
  t881 = extract<55:48>(v10214)
  t882 = extract<47:40>(v10214)
  t883 = extract<39:32>(v10214)
  t884 = extract<31:24>(v10214)
  t885 = extract<23:16>(v10214)
  t886 = extract<15:8>(v10214)
  t887 = extract<63:56>(v10227)
  t888 = extract<55:48>(v10227)
  t889 = extract<47:40>(v10227)
  t890 = extract<39:32>(v10227)
  t891 = extract<31:24>(v10227)
  t892 = extract<23:16>(v10227)
  t893 = extract<15:8>(v10227)
  t894 = extract<63:56>(v10242)
  t895 = extract<55:48>(v10242)
  t896 = extract<47:40>(v10242)
  t897 = extract<39:32>(v10242)
  t898 = extract<31:24>(v10242)
  t899 = extract<23:16>(v10242)
  t900 = extract<15:8>(v10242)
  t901 = extract<63:56>(v10268)
  t902 = extract<55:48>(v10268)
  t903 = extract<47:40>(v10268)
  t904 = extract<39:32>(v10268)
  t905 = extract<31:24>(v10268)
  t906 = extract<23:16>(v10268)
  t907 = extract<15:8>(v10268)
  t908 = extract<63:56>(v10281)
  t909 = extract<55:48>(v10281)
  t910 = extract<47:40>(v10281)
  t911 = extract<39:32>(v10281)
  t912 = extract<31:24>(v10281)
  t913 = extract<23:16>(v10281)
  t914 = extract<15:8>(v10281)
  t915 = extract<63:56>(v10294)
  t916 = extract<55:48>(v10294)
  t917 = extract<47:40>(v10294)
  t918 = extract<39:32>(v10294)
  t919 = extract<31:24>(v10294)
  t920 = extract<23:16>(v10294)
  t921 = extract<15:8>(v10294)
  t922 = extract<63:56>(v10307)
  t923 = extract<55:48>(v10307)
  t924 = extract<47:40>(v10307)
  t925 = extract<39:32>(v10307)
  t926 = extract<31:24>(v10307)
  t927 = extract<23:16>(v10307)
  t928 = extract<15:8>(v10307)
  t929 = extract<63:56>(v10891)
  t930 = extract<55:48>(v10891)
  t931 = extract<47:40>(v10891)
  t932 = extract<39:32>(v10891)
  t933 = extract<31:24>(v10891)
  t934 = extract<23:16>(v10891)
  t935 = extract<15:8>(v10891)
  t936 = extract<7:0>(v10891)
  t937 = extract<63:56>(v12754)
  t938 = extract<55:48>(v12754)
  t939 = extract<47:40>(v12754)
  t940 = extract<39:32>(v12754)
  t941 = extract<31:24>(v12754)
  t942 = extract<23:16>(v12754)
  t943 = extract<15:8>(v12754)
  t944 = extract<63:56>((v12754 + v12882))
  t945 = extract<55:48>((v12754 + v12882))
  t946 = extract<47:40>((v12754 + v12882))
  t947 = extract<39:32>((v12754 + v12882))
  t948 = extract<31:24>((v12754 + v12882))
  t949 = extract<23:16>((v12754 + v12882))
  t950 = extract<15:8>((v12754 + v12882))
  t951 = extract<63:56>(v12998)
  t952 = extract<55:48>(v12998)
  t953 = extract<47:40>(v12998)
  t954 = extract<39:32>(v12998)
  t955 = extract<31:24>(v12998)
  t956 = extract<23:16>(v12998)
  t957 = extract<15:8>(v12998)
  t958 = extract<63:56>(v13277)
  t959 = extract<55:48>(v13277)
  t960 = extract<47:40>(v13277)
  t961 = extract<39:32>(v13277)
  t962 = extract<31:24>(v13277)
  t963 = extract<23:16>(v13277)
  t964 = extract<15:8>(v13277)
  t965 = extract<63:56>(v13346)
  t966 = extract<55:48>(v13346)
  t967 = extract<47:40>(v13346)
  t968 = extract<39:32>(v13346)
  t969 = extract<31:24>(v13346)
  t970 = extract<23:16>(v13346)
  t971 = extract<15:8>(v13346)
  t972 = extract<63:56>(v13545)
  t973 = extract<55:48>(v13545)
  t974 = extract<47:40>(v13545)
  t975 = extract<39:32>(v13545)
  t976 = extract<31:24>(v13545)
  t977 = extract<23:16>(v13545)
  t978 = extract<15:8>(v13545)
  t979 = extract<63:56>(v13629)
  t980 = extract<55:48>(v13629)
  t981 = extract<47:40>(v13629)
  t982 = extract<39:32>(v13629)
  t983 = extract<31:24>(v13629)
  t984 = extract<23:16>(v13629)
  t985 = extract<15:8>(v13629)
  t986 = extract<63:56>(v13658)
  t987 = extract<55:48>(v13658)
  t988 = extract<47:40>(v13658)
  t989 = extract<39:32>(v13658)
  t990 = extract<31:24>(v13658)
  t991 = extract<23:16>(v13658)
  t992 = extract<15:8>(v13658)
  t993 = extract<63:56>(v14111)
  t994 = extract<55:48>(v14111)
  t995 = extract<47:40>(v14111)
  t996 = extract<39:32>(v14111)
  t997 = extract<31:24>(v14111)
  t998 = extract<23:16>(v14111)
  t999 = extract<15:8>(v14111)
  t1000 = extract<63:56>(v14146)
  t1001 = extract<55:48>(v14146)
  t1002 = extract<47:40>(v14146)
  t1003 = extract<39:32>(v14146)
  t1004 = extract<31:24>(v14146)
  t1005 = extract<23:16>(v14146)
  t1006 = extract<15:8>(v14146)
  t1007 = extract<63:56>(v14313)
  t1008 = extract<55:48>(v14313)
  t1009 = extract<47:40>(v14313)
  t1010 = extract<39:32>(v14313)
  t1011 = extract<31:24>(v14313)
  t1012 = extract<23:16>(v14313)
  t1013 = extract<15:8>(v14313)
  t1014 = extract<63:56>(v14332)
  t1015 = extract<55:48>(v14332)
  t1016 = extract<47:40>(v14332)
  t1017 = extract<39:32>(v14332)
  t1018 = extract<31:24>(v14332)
  t1019 = extract<23:16>(v14332)
  t1020 = extract<15:8>(v14332)
  t1021 = extract<63:56>(v14385)
  t1022 = extract<55:48>(v14385)
  t1023 = extract<47:40>(v14385)
  t1024 = extract<39:32>(v14385)
  t1025 = extract<31:24>(v14385)
  t1026 = extract<23:16>(v14385)
  t1027 = extract<15:8>(v14385)
  t1028 = extract<63:56>(v14447)
  t1029 = extract<55:48>(v14447)
  t1030 = extract<47:40>(v14447)
  t1031 = extract<39:32>(v14447)
  t1032 = extract<31:24>(v14447)
  t1033 = extract<23:16>(v14447)
  t1034 = extract<15:8>(v14447)
  t1035 = extract<63:56>(v14482)
  t1036 = extract<55:48>(v14482)
  t1037 = extract<47:40>(v14482)
  t1038 = extract<39:32>(v14482)
  t1039 = extract<31:24>(v14482)
  t1040 = extract<23:16>(v14482)
  t1041 = extract<15:8>(v14482)
  t1042 = extract<63:56>(v14855)
  t1043 = extract<55:48>(v14855)
  t1044 = extract<47:40>(v14855)
  t1045 = extract<39:32>(v14855)
  t1046 = extract<31:24>(v14855)
  t1047 = extract<23:16>(v14855)
  t1048 = extract<15:8>(v14855)
  t1049 = extract<63:56>(v14831)
  t1050 = extract<55:48>(v14831)
  t1051 = extract<47:40>(v14831)
  t1052 = extract<39:32>(v14831)
  t1053 = extract<31:24>(v14831)
  t1054 = extract<23:16>(v14831)
  t1055 = extract<15:8>(v14831)
  t1056 = extract<63:56>(v14853)
  t1057 = extract<55:48>(v14853)
  t1058 = extract<47:40>(v14853)
  t1059 = extract<39:32>(v14853)
  t1060 = extract<31:24>(v14853)
  t1061 = extract<23:16>(v14853)
  t1062 = extract<15:8>(v14853)
  t1063 = extract<63:56>(v14839)
  t1064 = extract<55:48>(v14839)
  t1065 = extract<47:40>(v14839)
  t1066 = extract<39:32>(v14839)
  t1067 = extract<31:24>(v14839)
  t1068 = extract<23:16>(v14839)
  t1069 = extract<15:8>(v14839)
  t1070 = extract<63:56>(v14871)
  t1071 = extract<55:48>(v14871)
  t1072 = extract<47:40>(v14871)
  t1073 = extract<39:32>(v14871)
  t1074 = extract<31:24>(v14871)
  t1075 = extract<23:16>(v14871)
  t1076 = extract<15:8>(v14871)
  t1077 = extract<63:56>(v14861)
  t1078 = extract<55:48>(v14861)
  t1079 = extract<47:40>(v14861)
  t1080 = extract<39:32>(v14861)
  t1081 = extract<31:24>(v14861)
  t1082 = extract<23:16>(v14861)
  t1083 = extract<15:8>(v14861)
  t1084 = extract<63:56>(v14869)
  t1085 = extract<55:48>(v14869)
  t1086 = extract<47:40>(v14869)
  t1087 = extract<39:32>(v14869)
  t1088 = extract<31:24>(v14869)
  t1089 = extract<23:16>(v14869)
  t1090 = extract<15:8>(v14869)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414072b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d70d5f: mov rbp, rsp
    rbp = v2770;

    // 0x141d70d69: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141d70d71: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141d70d79: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141d70dc6: mov r8, rdx
    r8 = v2885;

    // 0x141d70ddf: mov r9, rdx
    r9 = v2917;

    // 0x141d70dfa: mov rax, r13
    rax = v2949;

    // 0x141d70dfd: or rax, r8
    rax = v2951;

    // 0x141d70e04: imul rcx, rax
    rcx = v2860;

    // 0x141d70e18: mov rdx, rbx
    rdx = v2794;

    // 0x141d70e1b: xor rdx, rax
    rdx = t1;

    // 0x141d70e1e: imul rdx, rax
    rdx = t2;

    // 0x141d70e22: mov rcx, rdx
    rcx = v3002;

    // 0x141d70e25: shr rcx, 0x3c
    rcx = t3;

    // 0x141d70e29: mov r8, rdx
    r8 = v3002;

    // 0x141d70e2c: shr r8, 0x20
    r8 = t4;

    // 0x141d70e30: shr r8, cl
    r8 = t5;

    // 0x141d70e3d: mov rdi, rbx
    rdi = v2794;

    // 0x141d70e40: xor rdi, rsi
    rdi = t6;

    // 0x141d70e43: imul rdi, rsi
    rdi = t7;

    // 0x141d70e47: mov rcx, rdi
    rcx = v3042;

    // 0x141d70e4a: shr rcx, 0x3c
    rcx = t8;

    // 0x141d70e4e: mov r11, rdi
    r11 = v3042;

    // 0x141d70e51: shr r11, 0x20
    r11 = t9;

    // 0x141d70e55: shr r11, cl
    r11 = t10;

    // 0x141d70e58: xor r8, rdx
    r8 = t11;

    // 0x141d70e5b: imul r8, rax
    r8 = t12;

    // 0x141d70e5f: xor r11, rdi
    r11 = t13;

    // 0x141d70e62: imul r11, rsi
    r11 = t14;

    // 0x141d70e66: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141d70e7f: imul r15, rax
    r15 = t15;

    // 0x141d70e83: xor r11, r8
    r11 = t16;

    // 0x141d70e92: xor rax, r11
    rax = t17;

    // 0x141d70e99: setne cl
    rcx = t18;

    // 0x141d70eb1: mov rsi, rbx
    rsi = v2794;

    // 0x141d70eb4: xor rsi, rdx
    rsi = t19;

    // 0x141d70eb7: imul rsi, rdx
    rsi = t20;

    // 0x141d70ebb: mov rcx, rsi
    rcx = v3181;

    // 0x141d70ebe: shr rcx, 0x3c
    rcx = t21;

    // 0x141d70ec2: mov rdi, rsi
    rdi = v3181;

    // 0x141d70ec5: shr rdi, 0x20
    rdi = t22;

    // 0x141d70ec9: shr rdi, cl
    rdi = t23;

    // 0x141d70ecc: xor rdi, rsi
    rdi = t24;

    // 0x141d70ecf: imul rdi, rdx
    rdi = t25;

    // 0x141d70ed3: xor rdi, r8
    rdi = t26;

    // 0x141d70ee7: xor rax, rdi
    rax = t27;

    // 0x141d70eee: setne r11b
    r11 = t28;

    // 0x141d70efc: mov rsi, rbx
    rsi = v2794;

    // 0x141d70eff: xor rsi, rdx
    rsi = t29;

    // 0x141d70f02: imul rsi, rdx
    rsi = t30;

    // 0x141d70f06: mov rcx, rsi
    rcx = v3279;

    // 0x141d70f09: shr rcx, 0x3c
    rcx = t31;

    // 0x141d70f0d: mov rdi, rsi
    rdi = v3279;

    // 0x141d70f10: shr rdi, 0x20
    rdi = t32;

    // 0x141d70f14: shr rdi, cl
    rdi = t33;

    // 0x141d70f17: xor rdi, rsi
    rdi = t34;

    // 0x141d70f1a: imul rdi, rdx
    rdi = t35;

    // 0x141d70f1e: xor rdi, r8
    rdi = t36;

    // 0x141d70f32: sete al
    rax = t37;

    // 0x141d70f3c: setne dl
    rdx = t38;

    // 0x141d70f4d: mov rsi, r15
    rsi = v3108;

    // 0x141d70f50: xor rsi, rdx
    rsi = t39;

    // 0x141d70f53: imul rsi, rdx
    rsi = t40;

    // 0x141d70f57: mov rcx, rsi
    rcx = v3387;

    // 0x141d70f5a: shr rcx, 0x3c
    rcx = t41;

    // 0x141d70f5e: mov rax, rsi
    rax = v3387;

    // 0x141d70f61: shr rax, 0x20
    rax = t42;

    // 0x141d70f65: shr rax, cl
    rax = t43;

    // 0x141d70f68: xor rax, rsi
    rax = t44;

    // 0x141d70f6b: imul rax, rdx
    rax = t45;

    // 0x141d70f79: mov rdi, r15
    rdi = v3108;

    // 0x141d70f7c: xor rdi, rsi
    rdi = t46;

    // 0x141d70f7f: imul rdi, rsi
    rdi = t47;

    // 0x141d70f83: mov rcx, rdi
    rcx = v3438;

    // 0x141d70f86: shr rcx, 0x3c
    rcx = t48;

    // 0x141d70f8a: mov rdx, rdi
    rdx = v3438;

    // 0x141d70f8d: shr rdx, 0x20
    rdx = t49;

    // 0x141d70f91: shr rdx, cl
    rdx = t50;

    // 0x141d70f94: xor rdx, rdi
    rdx = t51;

    // 0x141d70f97: imul rdx, rsi
    rdx = t52;

    // 0x141d70f9b: xor rdx, rax
    rdx = t53;

    // 0x141d70fa8: mov rdi, r15
    rdi = v3108;

    // 0x141d70fab: xor rdi, rsi
    rdi = t54;

    // 0x141d70fae: imul rdi, rsi
    rdi = t55;

    // 0x141d70fb2: mov rcx, rdi
    rcx = v3496;

    // 0x141d70fb5: shr rcx, 0x3c
    rcx = t56;

    // 0x141d70fb9: mov r14, rdi
    r14 = v3496;

    // 0x141d70fbc: shr r14, 0x20
    r14 = t57;

    // 0x141d70fc0: shr r14, cl
    r14 = t58;

    // 0x141d70fcd: xor rcx, rdx
    rcx = t59;

    // 0x141d70fd0: xor r14, rdi
    r14 = t60;

    // 0x141d70fd3: imul r14, rsi
    r14 = t61;

    // 0x141d70fd7: xor r14, rax
    r14 = t62;

    // 0x141d70feb: xor rdx, r14
    rdx = t63;

    // 0x141d70fee: or rdx, rcx
    rdx = t64;

    // 0x141d70ff1: sete dl
    rdx = t65;

    // 0x141d70ffe: mov rdi, r15
    rdi = v3108;

    // 0x141d71001: xor rdi, rsi
    rdi = t66;

    // 0x141d71004: imul rdi, rsi
    rdi = t67;

    // 0x141d71008: mov rcx, rdi
    rcx = v3592;

    // 0x141d7100b: shr rcx, 0x3c
    rcx = t68;

    // 0x141d7100f: mov r14, rdi
    r14 = v3592;

    // 0x141d71012: shr r14, 0x20
    r14 = t69;

    // 0x141d71016: shr r14, cl
    r14 = t70;

    // 0x141d71019: xor r14, rdi
    r14 = t71;

    // 0x141d7101c: imul r14, rsi
    r14 = t72;

    // 0x141d71020: and dl, r9b
    rdx = t73;

    // 0x141d71023: xor r14, rax
    r14 = t74;

    // 0x141d71038: sete bl
    rbx = t75;

    // 0x141d71044: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141d71056: mov rsi, r8
    rsi = v3680;

    // 0x141d71059: xor rsi, rdx
    rsi = v3682;

    // 0x141d71060: mov rcx, rsi
    rcx = v3693;

    // 0x141d71067: mov rax, rsi
    rax = v3693;

    // 0x141d7107e: mov r14, r8
    r14 = v3680;

    // 0x141d71081: xor r14, rsi
    r14 = v3729;

    // 0x141d71088: mov rcx, r14
    rcx = v3740;

    // 0x141d7108f: mov rdi, r14
    rdi = v3740;

    // 0x141d710a7: mov rdx, rax
    rdx = v3769;

    // 0x141d710b4: mov rax, r8
    rax = v3680;

    // 0x141d710bb: mov rsi, r8
    rsi = v3680;

    // 0x141d710be: xor rsi, r9
    rsi = v3793;

    // 0x141d710c5: mov rcx, rsi
    rcx = v3817;

    // 0x141d710cc: mov r14, rsi
    r14 = v3817;

    // 0x141d710ed: mov r8, rdx
    r8 = v3791;

    // 0x141d71111: mov rdi, rax
    rdi = v3795;

    // 0x141d71114: xor rdi, rsi
    rdi = v3902;

    // 0x141d7111b: mov rcx, rdi
    rcx = v3913;

    // 0x141d71122: mov r14, rdi
    r14 = v3913;

    // 0x141d71143: mov rdi, qword ptr [rbp - 8]
    rdi = v2885;

    // 0x141d71149: mov r14, qword ptr [rbp - 0x40]
    r14 = v2796;

    // 0x141d7115b: or r11, qword ptr [rbp - 0x38]
    r11 = t76;

    // 0x141d71168: or r13, rax
    r13 = v2949;

    // 0x141d71173: or r13, rax
    r13 = v4018;

    // 0x141d71176: or r13, qword ptr [rbp - 0x30]
    r13 = t77;

    // 0x141d7117a: or r13, rbx
    r13 = v4045;

    // 0x141d7117d: or r13, r11
    r13 = t78;

    // 0x141d7118a: imul rax, r13
    rax = t79;

    // 0x141d7119f: add rcx, rax
    rcx = t80;

    // 0x141d711ac: imul rax, r13
    rax = t81;

    // 0x141d711ba: add rdx, rax
    rdx = t82;

    // 0x141d711c7: imul rax, r13
    rax = t83;

    // 0x141d711d5: add rsi, rax
    rsi = t84;

    // 0x141d711e2: imul rax, r13
    rax = t85;

    // 0x141d711f0: add rdi, rax
    rdi = t86;

    // 0x141d711fd: imul rax, r13
    rax = t87;

    // 0x141d7120b: add r11, rax
    r11 = t88;

    // 0x141d7120e: imul rcx, qword ptr [r12 + 0x50]
    rcx = t89;

    // 0x141d7121b: imul rdx, qword ptr [r12 + 0xe8]
    rdx = t90;

    // 0x141d7122b: imul rsi, qword ptr [r12 + 0xf8]
    rsi = t91;

    // 0x141d7125b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d71266: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d7126f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d71284: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141d71293: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141d712a2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141d712b1: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141d712b9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d712dc: mov r13, r14
    r13 = v3973;

    // 0x141d712fa: add rdx, rax
    rdx = t92;

    // 0x141d71304: add rcx, rax
    rcx = t93;

    // 0x141d71313: mov r9, r15
    r9 = v3108;

    // 0x141d71316: mov ecx, r9d
    rcx = t94;

    // 0x141d71319: and ecx, ebx
    rcx = t95;

    // 0x141d7131b: lea edx, [r8 + r15]
    rdx = t96;

    // 0x141d7131f: and edx, ebx
    rdx = t97;

    // 0x141d71321: lea eax, [r8 + r15]
    rax = t98;

    // 0x141d71325: add eax, 0xc
    rax = t99;

    // 0x141d71328: and eax, ebx
    rax = t100;

    // 0x141d7132a: mov rdi, r8
    rdi = v4329;

    // 0x141d7133f: shr r15, 0x18
    r15 = t101;

    // 0x141d71343: mov r11d, r15d
    r11 = t102;

    // 0x141d71346: and r11d, ebx
    r11 = t103;

    // 0x141d7134e: seta r10b
    r10 = t104;

    // 0x141d71352: add edi, r10d
    rdi = t105;

    // 0x141d71355: lea esi, [rdi + r15]
    rsi = t106;

    // 0x141d71359: and esi, ebx
    rsi = t107;

    // 0x141d7135d: mov ecx, edi
    rcx = t105;

    // 0x141d7135f: adc ecx, r15d
    rcx = t108;

    // 0x141d71362: mov r14d, ecx
    r14 = t108;

    // 0x141d71365: shl rcx, 0x18
    rcx = t109;

    // 0x141d71369: or rcx, rax
    rcx = t110;

    // 0x141d7136c: and r14d, ebx
    r14 = t111;

    // 0x141d7136f: mov rax, r8
    rax = v4329;

    // 0x141d71376: shr r9, 0x30
    r9 = t112;

    // 0x141d71381: mov r14d, r9d
    r14 = t113;

    // 0x141d71384: adc r14w, ax
    r14 = t114;

    // 0x141d7138d: seta al
    rax = t115;

    // 0x141d71398: sete sil
    rsi = t116;

    // 0x141d7139c: and esi, r10d
    rsi = t117;

    // 0x141d7139f: or esi, eax
    rsi = t118;

    // 0x141d713a1: add esi, r14d
    rsi = t119;

    // 0x141d713a4: shl rsi, 0x30
    rsi = t120;

    // 0x141d713b2: and rcx, rax
    rcx = t121;

    // 0x141d713b5: or rcx, rsi
    rcx = t122;

    // 0x141d713bf: sub rax, rcx
    rax = t123;

    // 0x141d713c2: imul rax, qword ptr [rbp - 0x10]
    rax = v4716;

    // 0x141d713c7: mov al, byte ptr [rax + rcx]
    rax = t124;

    // 0x141d713d3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3680;

    // 0x141d713e4: mov rdi, rdx
    rdi = v4745;

    // 0x141d713e7: xor rdi, rax
    rdi = v4752;

    // 0x141d713ee: mov rcx, rdi
    rcx = v4763;

    // 0x141d713f5: mov r11, rdi
    r11 = v4763;

    // 0x141d7140c: mov r14, rdx
    r14 = v4745;

    // 0x141d7140f: xor r14, r10
    r14 = v4799;

    // 0x141d71416: mov rcx, r14
    rcx = v4810;

    // 0x141d7141d: mov rsi, r14
    rsi = v4810;

    // 0x141d7143f: mov r10, rdx
    r10 = v4745;

    // 0x141d71449: xor r10, rax
    r10 = v4861;

    // 0x141d71450: mov rcx, r10
    rcx = v4883;

    // 0x141d71457: mov r14, r10
    r14 = v4883;

    // 0x141d71478: mov r9, rsi
    r9 = v4850;

    // 0x141d714a3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2792;

    // 0x141d714c0: or rax, rcx
    rax = v4914;

    // 0x141d714d8: xor rdx, r10
    rdx = v5030;

    // 0x141d714df: mov rcx, rdx
    rcx = v5039;

    // 0x141d714e6: mov rax, rdx
    rax = v5039;

    // 0x141d71519: imul rax, rcx
    rax = v5122;

    // 0x141d7151d: mov rsi, rcx
    rsi = v5115;

    // 0x141d71534: mov r10, r13
    r10 = v4340;

    // 0x141d7154a: mov r9, qword ptr [rbp - 0x60]
    r9 = v2820;

    // 0x141d71554: mov r8, qword ptr [rbp - 0x20]
    r8 = v2917;

    // 0x141d7155c: sub r12, rdx
    r12 = v5188;

    // 0x141d71562: add r11, rdx
    r11 = v5210;

    // 0x141d71565: mov r13, qword ptr [rbp - 8]
    r13 = v2885;

    // 0x141d7156d: add r11, r12
    r11 = v5218;

    // 0x141d7159e: imul r14, rsi
    r14 = v5263;

    // 0x141d715bc: sub rax, rcx
    rax = v5312;

    // 0x141d715cf: add r14, rcx
    r14 = v5338;

    // 0x141d715d6: add r14, rdx
    r14 = v5346;

    // 0x141d7161b: add rcx, rdx
    rcx = v5416;

    // 0x141d71622: mov rax, r11
    rax = v5242;

    // 0x141d71629: mov r13, qword ptr [rbp - 0x90]
    r13 = v3108;

    // 0x141d71630: lea esi, [r11 + r13]
    rsi = t125;

    // 0x141d71634: and esi, ebx
    rsi = t126;

    // 0x141d71636: add r13d, r11d
    r13 = t127;

    // 0x141d71639: add r13d, 0xc
    r13 = t128;

    // 0x141d7163d: and r13d, ebx
    r13 = t129;

    // 0x141d71640: mov r9, r11
    r9 = v5242;

    // 0x141d71643: mov rdi, r11
    rdi = v5242;

    // 0x141d7165b: seta r11b
    r11 = t130;

    // 0x141d7165f: add r15d, r11d
    r15 = t131;

    // 0x141d71662: add r9d, r15d
    r9 = t131;

    // 0x141d71665: and ebx, r9d
    rbx = t132;

    // 0x141d7166f: setb r12b
    r12 = t133;

    // 0x141d71673: add r9d, r12d
    r9 = t134;

    // 0x141d71676: mov r8, r9
    r8 = v5584;

    // 0x141d71679: shl r8, 0x18
    r8 = t135;

    // 0x141d7167d: or r8, r13
    r8 = t136;

    // 0x141d71680: mov rdx, rdi
    rdx = v5495;

    // 0x141d71687: add edx, dword ptr [rbp - 0x50]
    rdx = t137;

    // 0x141d7168e: seta sil
    rsi = t138;

    // 0x141d7169b: sete al
    rax = t139;

    // 0x141d7169e: and eax, r11d
    rax = t140;

    // 0x141d716a1: or eax, esi
    rax = t141;

    // 0x141d716ac: sete sil
    rsi = t142;

    // 0x141d716b0: and esi, r12d
    rsi = t143;

    // 0x141d716b3: add esi, edx
    rsi = t144;

    // 0x141d716b5: add esi, eax
    rsi = t145;

    // 0x141d716c1: and r8, rax
    r8 = t146;

    // 0x141d716c4: shl rsi, 0x30
    rsi = t147;

    // 0x141d716c8: or r8, rsi
    r8 = t148;

    // 0x141d716d2: sub rax, r8
    rax = t149;

    // 0x141d716d5: imul rax, qword ptr [rbp - 0x10]
    rax = v5742;

    // 0x141d716e8: imul rax, qword ptr [rbp - 0xc8]
    rax = t150;

    // 0x141d716f0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4728;

    // 0x141d716f4: mov r10d, ecx
    r10 = t151;

    // 0x141d716f7: and r10b, al
    r10 = t152;

    // 0x141d716fa: lea r11d, [rcx + rax]
    r11 = t153;

    // 0x141d716fe: mov rsi, rax
    rsi = v5767;

    // 0x141d71701: mov r15d, r11d
    r15 = t153;

    // 0x141d71704: lea eax, [r10 + r10]
    rax = t154;

    // 0x141d71708: sub r11b, al
    r11 = t155;

    // 0x141d7170b: mov eax, ecx
    rax = t156;

    // 0x141d7170d: shr al, 2
    rax = t157;

    // 0x141d71710: mov r9d, esi
    r9 = t158;

    // 0x141d71713: shr r9d, 2
    r9 = t159;

    // 0x141d71717: and r9b, al
    r9 = t160;

    // 0x141d7171a: mov eax, esi
    rax = t161;

    // 0x141d7171c: and al, 7
    rax = t162;

    // 0x141d7171e: and r15b, 7
    r15 = t163;

    // 0x141d71722: mov r12d, ecx
    r12 = t164;

    // 0x141d71725: shr r12b, 3
    r12 = t165;

    // 0x141d71729: mov edx, esi
    rdx = t166;

    // 0x141d7172b: mov rdi, rsi
    rdi = v5786;

    // 0x141d71732: shr edx, 3
    rdx = t167;

    // 0x141d71735: lea ebx, [r12 + rdx]
    rbx = t168;

    // 0x141d71739: and dl, 7
    rdx = t169;

    // 0x141d7173f: seta r13b
    r13 = t170;

    // 0x141d71743: and r11b, 7
    r11 = t171;

    // 0x141d7174a: seta r15b
    r15 = t172;

    // 0x141d7174e: add bl, r13b
    rbx = t173;

    // 0x141d71751: mov eax, ebx
    rax = t174;

    // 0x141d71753: sub bl, r9b
    rbx = t173;

    // 0x141d71756: sub bl, r15b
    rbx = t175;

    // 0x141d71759: mov esi, ebx
    rsi = t176;

    // 0x141d7175b: shl bl, 3
    rbx = t177;

    // 0x141d7175e: or bl, r11b
    rbx = t178;

    // 0x141d71761: and al, 7
    rax = t179;

    // 0x141d71763: and sil, 7
    rsi = t180;

    // 0x141d71767: shr cl, 6
    rcx = t124;

    // 0x141d7176e: mov r11d, edi
    r11 = t181;

    // 0x141d71771: shr r11b, 6
    r11 = t182;

    // 0x141d71775: shr r10b, 5
    r10 = t152;

    // 0x141d7177b: seta dl
    rdx = t183;

    // 0x141d7177e: add r12b, r13b
    r12 = t184;

    // 0x141d71785: sete r12b
    r12 = t185;

    // 0x141d71789: and r12b, r13b
    r12 = t186;

    // 0x141d7178c: or r12b, dl
    r12 = t187;

    // 0x141d71792: seta al
    rax = t188;

    // 0x141d7179f: mov rcx, qword ptr [rbp - 8]
    rcx = v5424;

    // 0x141d717a7: add r9b, r15b
    r9 = t189;

    // 0x141d717aa: neg r9b
    r9 = t190;

    // 0x141d717b1: sete cl
    rcx = t191;

    // 0x141d717b4: and cl, r15b
    rcx = t192;

    // 0x141d717b7: or cl, al
    rcx = t193;

    // 0x141d717b9: add cl, r10b
    rcx = t193;

    // 0x141d717bc: add r11b, byte ptr [rbp - 0x18]
    r11 = t182;

    // 0x141d717c0: add r11b, r12b
    r11 = t194;

    // 0x141d717c3: sub r11b, cl
    r11 = t195;

    // 0x141d717c6: shl r11b, 6
    r11 = t196;

    // 0x141d717ca: and bl, 0x3f
    rbx = t197;

    // 0x141d717cd: or bl, r11b
    rbx = t198;

    // 0x141d717d0: mov rax, qword ptr [rbp - 0x10]
    rax = v5750;

    // 0x141d717e2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5242;

    // 0x141d717e9: mov rax, rdi
    rax = v6176;

    // 0x141d717ec: xor rax, rdx
    rax = v6174;

    // 0x141d717f3: mov rcx, rax
    rcx = v6187;

    // 0x141d717fa: mov rsi, rax
    rsi = v6187;

    // 0x141d71807: mov r10, rsi
    r10 = v6216;

    // 0x141d71814: mov r8, rdi
    r8 = v6176;

    // 0x141d71817: mov r13, rdi
    r13 = v6176;

    // 0x141d7181a: xor r8, rsi
    r8 = v6225;

    // 0x141d71821: mov rcx, r8
    rcx = v6238;

    // 0x141d71828: mov rax, r8
    rax = v6238;

    // 0x141d71847: mov rsi, rdi
    rsi = v6176;

    // 0x141d7184a: xor rsi, rdx
    rsi = v6282;

    // 0x141d71851: mov rcx, rsi
    rcx = v6293;

    // 0x141d71858: mov r9, rsi
    r9 = v6293;

    // 0x141d71883: mov rsi, rdi
    rsi = v6176;

    // 0x141d71886: xor rsi, rdx
    rsi = v6349;

    // 0x141d7188d: mov rcx, rsi
    rcx = v6360;

    // 0x141d71894: mov r9, rsi
    r9 = v6360;

    // 0x141d718db: mov r9, rdi
    r9 = v6176;

    // 0x141d718de: xor r9, r8
    r9 = v6460;

    // 0x141d718e5: mov rcx, r9
    rcx = v6471;

    // 0x141d718ec: mov r10, r9
    r10 = v6471;

    // 0x141d71917: mov rdi, rax
    rdi = v6532;

    // 0x141d71928: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4745;

    // 0x141d7192f: xor rdx, rax
    rdx = v6552;

    // 0x141d71936: mov rcx, rdx
    rcx = v6563;

    // 0x141d7193d: mov r8, rdx
    r8 = v6563;

    // 0x141d7195d: mov rax, r8
    rax = v6603;

    // 0x141d71960: sub rax, rsi
    rax = v6625;

    // 0x141d71970: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5115;

    // 0x141d71977: imul r14, r15
    r14 = v6637;

    // 0x141d7197b: add r14, rsi
    r14 = v6647;

    // 0x141d7197e: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x141d71984: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2917;

    // 0x141d7199f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3248;

    // 0x141d719a3: or rcx, qword ptr [rbp - 0x80]
    rcx = t199;

    // 0x141d719a7: sete cl
    rcx = t200;

    // 0x141d719af: mov r11, qword ptr [rbp - 0x98]
    r11 = v3350;

    // 0x141d719c3: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2794;

    // 0x141d719ca: xor rsi, rdx
    rsi = t201;

    // 0x141d719cd: imul rsi, rdx
    rsi = t202;

    // 0x141d719d1: mov rcx, rsi
    rcx = v6737;

    // 0x141d719d4: shr rcx, 0x3c
    rcx = t203;

    // 0x141d719d8: mov rdi, rsi
    rdi = v6737;

    // 0x141d719db: shr rdi, 0x20
    rdi = t204;

    // 0x141d719df: shr rdi, cl
    rdi = t205;

    // 0x141d719e2: xor rdi, rsi
    rdi = t206;

    // 0x141d719e5: imul rdi, rdx
    rdi = t207;

    // 0x141d719e9: xor rdi, qword ptr [rbp - 0x78]
    rdi = t208;

    // 0x141d719f1: mov rcx, rdi
    rcx = v6777;

    // 0x141d719f4: sub rcx, r14
    rcx = t209;

    // 0x141d719f7: sub rcx, rax
    rcx = v6797;

    // 0x141d71a04: add rsi, rcx
    rsi = t210;

    // 0x141d71a11: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3108;

    // 0x141d71a18: xor rdi, rdx
    rdi = t211;

    // 0x141d71a1b: imul rdi, rdx
    rdi = t212;

    // 0x141d71a1f: mov rcx, rdi
    rcx = v6834;

    // 0x141d71a22: shr rcx, 0x3c
    rcx = t213;

    // 0x141d71a26: mov r8, rdi
    r8 = v6834;

    // 0x141d71a29: shr r8, 0x20
    r8 = t214;

    // 0x141d71a2d: shr r8, cl
    r8 = t215;

    // 0x141d71a30: xor r8, rdi
    r8 = t216;

    // 0x141d71a33: imul r8, rdx
    r8 = t217;

    // 0x141d71a37: xor r8, qword ptr [rbp - 0x108]
    r8 = t218;

    // 0x141d71a46: mov rcx, r8
    rcx = v6874;

    // 0x141d71a49: sub rcx, r14
    rcx = t219;

    // 0x141d71a4c: sub rcx, rax
    rcx = v6898;

    // 0x141d71a4f: sub rcx, rsi
    rcx = v6906;

    // 0x141d71a5c: add rdi, rcx
    rdi = t220;

    // 0x141d71a5f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3662;

    // 0x141d71a6b: lea rcx, [r8 + r14]
    rcx = v6651;

    // 0x141d71a6f: add rcx, rdi
    rcx = v6940;

    // 0x141d71a89: imul rcx, qword ptr [rbp - 0x100]
    rcx = t221;

    // 0x141d71a9b: add r9, rcx
    r9 = t222;

    // 0x141d71a9e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3680;

    // 0x141d71ab4: xor rdx, r9
    rdx = v6993;

    // 0x141d71abb: mov rcx, rdx
    rcx = v7002;

    // 0x141d71ac2: mov r12, rdx
    r12 = v7002;

    // 0x141d71ada: mov rcx, r12
    rcx = v7042;

    // 0x141d71add: mov rdx, r14
    rdx = v6651;

    // 0x141d71ae3: sub rcx, rax
    rcx = v7053;

    // 0x141d71ae6: sub rcx, rsi
    rcx = v7061;

    // 0x141d71ae9: mov r9, qword ptr [rbp - 0x38]
    r9 = v4025;

    // 0x141d71af1: sub rcx, rdi
    rcx = v7069;

    // 0x141d71af4: sub rcx, r10
    rcx = v7083;

    // 0x141d71b0b: add rdx, r8
    rdx = v7109;

    // 0x141d71b0e: add rdx, rdi
    rdx = v7117;

    // 0x141d71b11: add rdx, r10
    rdx = v7125;

    // 0x141d71b14: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4000;

    // 0x141d71b2c: add rdx, rax
    rdx = v7149;

    // 0x141d71b33: mov r10, r13
    r10 = v6229;

    // 0x141d71b36: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4245;

    // 0x141d71b3a: sub rdx, r13
    rdx = v7178;

    // 0x141d71b3d: mov rdi, rbx
    rdi = v6932;

    // 0x141d71b40: mov rax, rbx
    rax = v6932;

    // 0x141d71b43: or rax, r15
    rax = v6645;

    // 0x141d71b46: mov r13, qword ptr [rbp - 8]
    r13 = v6665;

    // 0x141d71b4a: mov rcx, r13
    rcx = v7199;

    // 0x141d71b4d: mov r8, r11
    r8 = v6719;

    // 0x141d71b50: or rcx, r11
    rcx = v6719;

    // 0x141d71b53: or rcx, rax
    rcx = v7192;

    // 0x141d71b5d: imul rcx, rdx
    rcx = v7180;

    // 0x141d71b61: mov r11, rdx
    r11 = v7180;

    // 0x141d71b6e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2796;

    // 0x141d71b75: sub rdx, r10
    rdx = v7240;

    // 0x141d71b78: sub rdx, rcx
    rdx = t223;

    // 0x141d71b85: add rsi, rdx
    rsi = t224;

    // 0x141d71b88: mov rdx, r11
    rdx = v7234;

    // 0x141d71b8b: sub rdx, rcx
    rdx = t225;

    // 0x141d71b8e: add rcx, r10
    rcx = v7230;

    // 0x141d71b95: add rcx, rsi
    rcx = v7283;

    // 0x141d71b98: sub rdx, rsi
    rdx = v7275;

    // 0x141d71b9f: add rdx, rcx
    rdx = v7295;

    // 0x141d71bb3: mov r10, qword ptr [rbp - 0x68]
    r10 = v4258;

    // 0x141d71bb7: sub r10, rcx
    r10 = t226;

    // 0x141d71bc4: add rdx, r10
    rdx = t227;

    // 0x141d71bc7: mov rbx, r13
    rbx = v7199;

    // 0x141d71bca: or rbx, r9
    rbx = v7077;

    // 0x141d71bcd: mov r10, r9
    r10 = v7077;

    // 0x141d71bd0: or rbx, r14
    rbx = v7141;

    // 0x141d71bd3: mov r9, r14
    r9 = v7141;

    // 0x141d71bd6: mov r14, r8
    r14 = v7203;

    // 0x141d71bd9: or rbx, r8
    rbx = v7203;

    // 0x141d71bdc: or rbx, rax
    rbx = v7192;

    // 0x141d71bec: imul rdx, rbx
    rdx = v7355;

    // 0x141d71bf0: add rax, rdx
    rax = v7409;

    // 0x141d71bfe: mov rax, qword ptr [rbp - 0xf8]
    rax = v4329;

    // 0x141d71c08: mov r8, qword ptr [rbp - 0x110]
    r8 = v4271;

    // 0x141d71c17: or rcx, rax
    rcx = v7436;

    // 0x141d71c28: mov rcx, r14
    rcx = v7383;

    // 0x141d71c44: add rdx, r8
    rdx = v7443;

    // 0x141d71c58: add rax, r15
    rax = v7498;

    // 0x141d71c5f: add rdx, rax
    rdx = v7490;

    // 0x141d71c62: sub r15, rax
    r15 = v7508;

    // 0x141d71c65: or r9, r10
    r9 = v7372;

    // 0x141d71c70: add r15, rdx
    r15 = v7524;

    // 0x141d71c73: or rbx, qword ptr [rbp - 0x18]
    rbx = v7392;

    // 0x141d71c77: imul rbx, qword ptr [rbp - 0x118]
    rbx = v4374;

    // 0x141d71c9e: mov rax, qword ptr [rbp - 0x170]
    rax = v3093;

    // 0x141d71ca5: imul rdx, rax
    rdx = t228;

    // 0x141d71cb3: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3108;

    // 0x141d71cba: mov rsi, rdi
    rsi = v7612;

    // 0x141d71cbd: xor rsi, r9
    rsi = t229;

    // 0x141d71cc0: imul rsi, r9
    rsi = t230;

    // 0x141d71cc4: mov rcx, rsi
    rcx = v7623;

    // 0x141d71cc7: shr rcx, 0x3c
    rcx = t231;

    // 0x141d71ccb: mov r8, rsi
    r8 = v7623;

    // 0x141d71cce: shr r8, 0x20
    r8 = t232;

    // 0x141d71cd2: shr r8, cl
    r8 = t233;

    // 0x141d71cdf: add r11, rdx
    r11 = t234;

    // 0x141d71cec: xor rdi, r10
    rdi = t235;

    // 0x141d71cef: imul rdi, r10
    rdi = t236;

    // 0x141d71cf3: mov rcx, rdi
    rcx = v7671;

    // 0x141d71cf6: shr rcx, 0x3c
    rcx = t237;

    // 0x141d71cfa: mov rdx, rdi
    rdx = v7671;

    // 0x141d71cfd: shr rdx, 0x20
    rdx = t238;

    // 0x141d71d01: shr rdx, cl
    rdx = t239;

    // 0x141d71d04: xor r8, rsi
    r8 = t240;

    // 0x141d71d07: xor rdx, rdi
    rdx = t241;

    // 0x141d71d0a: imul rdx, r10
    rdx = t242;

    // 0x141d71d0e: imul r8, r9
    r8 = t243;

    // 0x141d71d12: mov rcx, r8
    rcx = v7718;

    // 0x141d71d15: xor rcx, rdx
    rcx = t244;

    // 0x141d71d22: xor rsi, rcx
    rsi = t245;

    // 0x141d71d2f: imul rdi, rsi
    rdi = t246;

    // 0x141d71d41: add rsi, rax
    rsi = v7604;

    // 0x141d71d52: add r11, r10
    r11 = v7654;

    // 0x141d71d59: sub r10, r11
    r10 = v7762;

    // 0x141d71d5c: mov rcx, r10
    rcx = v7778;

    // 0x141d71d5f: sub rcx, rax
    rcx = t247;

    // 0x141d71d6c: add rax, rdi
    rax = t248;

    // 0x141d71d6f: add rax, rcx
    rax = t249;

    // 0x141d71d72: add r11, rsi
    r11 = v7752;

    // 0x141d71d7a: sub r10, rax
    r10 = v7778;

    // 0x141d71d7d: add r11, rax
    r11 = v7814;

    // 0x141d71d80: mov r14, qword ptr [rbp - 0x20]
    r14 = v7540;

    // 0x141d71d88: add r11, r10
    r11 = v7834;

    // 0x141d71d8b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2796;

    // 0x141d71d95: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5786;

    // 0x141d71d99: mov esi, edi
    rsi = t250;

    // 0x141d71d9b: shr esi, cl
    rsi = t251;

    // 0x141d71d9d: xor edx, r8d
    rdx = t252;

    // 0x141d71daa: imul rax, rsi
    rax = t253;

    // 0x141d71dae: add dl, 0x2c
    rdx = t254;

    // 0x141d71db1: mov ecx, edx
    rcx = t255;

    // 0x141d71db3: shr edi, cl
    rdi = t256;

    // 0x141d71dbf: imul rdx, rsi
    rdx = t257;

    // 0x141d71dcd: imul rcx, rdi
    rcx = t258;

    // 0x141d71dd1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4297;

    // 0x141d71dd8: sub rax, rsi
    rax = t259;

    // 0x141d71ddf: add rsi, rax
    rsi = v7931;

    // 0x141d71de2: sub rdx, rsi
    rdx = t260;

    // 0x141d71de5: mov r10, qword ptr [rbp - 0x98]
    r10 = v7383;

    // 0x141d71df0: sub rcx, rsi
    rcx = t261;

    // 0x141d71df3: add rsi, rdx
    rsi = v7945;

    // 0x141d71df6: sub rcx, rdx
    rcx = v7967;

    // 0x141d71df9: add rdx, rax
    rdx = v7941;

    // 0x141d71dfc: mov r13, qword ptr [rbp - 0x48]
    r13 = v3662;

    // 0x141d71e04: add rsi, rcx
    rsi = v7975;

    // 0x141d71e07: add rdx, rcx
    rdx = v8001;

    // 0x141d71e11: add rdx, rsi
    rdx = v8005;

    // 0x141d71e1e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4745;

    // 0x141d71e25: mov rsi, r8
    rsi = v8043;

    // 0x141d71e28: xor rsi, rax
    rsi = v8041;

    // 0x141d71e2f: mov rcx, rsi
    rcx = v8054;

    // 0x141d71e36: mov rdi, rsi
    rdi = v8054;

    // 0x141d71e45: mov rdi, r8
    rdi = v8043;

    // 0x141d71e48: xor rdi, r9
    rdi = v7610;

    // 0x141d71e4f: mov rcx, rdi
    rcx = v8103;

    // 0x141d71e56: mov rsi, rdi
    rsi = v8103;

    // 0x141d71e71: mov r8, qword ptr [rbp - 0x138]
    r8 = v4310;

    // 0x141d71e7f: and rax, r8
    rax = t262;

    // 0x141d71e86: or rsi, rax
    rsi = t263;

    // 0x141d71e89: add rbx, qword ptr [rbp - 0x10]
    rbx = t264;

    // 0x141d71e97: imul rax, rsi
    rax = t265;

    // 0x141d71e9d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5095;

    // 0x141d71ea4: or rdi, qword ptr [rbp - 0x130]
    rdi = v5010;

    // 0x141d71eab: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x141d71eb2: mov r9, qword ptr [rbp - 0x28]
    r9 = v7157;

    // 0x141d71eb9: mov r9, qword ptr [rbp - 0x30]
    r9 = v7315;

    // 0x141d71ec1: mov r9, qword ptr [rbp - 0x68]
    r9 = v7413;

    // 0x141d71ecd: mov r9, qword ptr [rbp - 0x140]
    r9 = v4157;

    // 0x141d71edf: mov r9, qword ptr [rbp - 0x148]
    r9 = v4172;

    // 0x141d71eed: mov r9, qword ptr [rbp - 0x70]
    r9 = v6978;

    // 0x141d71ef8: mov r9, qword ptr [rbp - 0x150]
    r9 = v4187;

    // 0x141d71f0d: mov r9, qword ptr [rbp - 0x160]
    r9 = v4202;

    // 0x141d71f22: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4217;

    // 0x141d71f30: mov r15, rdi
    r15 = v8215;

    // 0x141d71f40: imul rdx, rsi
    rdx = t266;

    // 0x141d71f4e: imul rsi, r8
    rsi = t267;

    // 0x141d71f52: lea rdi, [rdx + r8]
    rdi = t268;

    // 0x141d71f56: add rsi, rdx
    rsi = t269;

    // 0x141d71f59: mov rbx, qword ptr [rbp - 8]
    rbx = v6665;

    // 0x141d71f5d: or rcx, rbx
    rcx = v8404;

    // 0x141d71f64: add rax, rcx
    rax = v8195;

    // 0x141d71f67: sub rsi, rcx
    rsi = v8396;

    // 0x141d71f6a: sub rdi, rcx
    rdi = v8394;

    // 0x141d71f71: mov r14, r10
    r14 = v7961;

    // 0x141d71f74: add rax, rsi
    rax = v8417;

    // 0x141d71f77: sub rdi, rsi
    rdi = v8433;

    // 0x141d71f7a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7540;

    // 0x141d71f7e: or r11, r13
    r11 = v7999;

    // 0x141d71f85: add rdi, rax
    rdi = v8447;

    // 0x141d71f99: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2794;

    // 0x141d71fa0: imul rax, rdx
    rax = t270;

    // 0x141d71fa4: mov r9, qword ptr [rbp - 0x168]
    r9 = v4355;

    // 0x141d71fab: add r9, rdx
    r9 = t271;

    // 0x141d71fae: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5242;

    // 0x141d71fb5: sub rdx, r8
    rdx = v8497;

    // 0x141d71fb8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5115;

    // 0x141d71fbf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6532;

    // 0x141d71fc3: or rdi, r10
    rdi = v8523;

    // 0x141d71fd0: imul rcx, rdi
    rcx = v8534;

    // 0x141d71fde: imul rsi, rdi
    rsi = v8540;

    // 0x141d71fe2: mov r13, rbx
    r13 = v8404;

    // 0x141d71fe5: or rdi, rbx
    rdi = v8527;

    // 0x141d71fe8: imul rdi, rdx
    rdi = v8515;

    // 0x141d71fec: sub rax, r8
    rax = v8499;

    // 0x141d71fef: add r8, rdi
    r8 = v8555;

    // 0x141d71ff2: sub rax, rdi
    rax = t272;

    // 0x141d71ff5: sub rdx, rdi
    rdx = t273;

    // 0x141d71ffc: add r8, rax
    r8 = v8567;

    // 0x141d71fff: sub rdx, rax
    rdx = v8583;

    // 0x141d72006: add rdx, r8
    rdx = v8595;

    // 0x141d72010: mov rax, qword ptr [rbp - 0x178]
    rax = v4393;

    // 0x141d72017: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7212;

    // 0x141d7201e: imul rdi, rax
    rdi = v8634;

    // 0x141d72022: mov rdx, r9
    rdx = v8505;

    // 0x141d72025: sub rdx, rdi
    rdx = t274;

    // 0x141d72028: sub rax, rdi
    rax = t275;

    // 0x141d7202b: add rdi, qword ptr [rbp - 0x10]
    rdi = t276;

    // 0x141d72034: sub rax, rdx
    rax = v8652;

    // 0x141d72037: add rdi, rdx
    rdi = v8660;

    // 0x141d7203a: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4000;

    // 0x141d72045: add rdi, rax
    rdi = v8680;

    // 0x141d7204f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6416;

    // 0x141d72053: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6603;

    // 0x141d72067: imul rax, r10
    rax = v8727;

    // 0x141d72080: mov r15, r13
    r15 = v8546;

    // 0x141d72083: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4232;

    // 0x141d7208e: add r8, rdi
    r8 = v8759;

    // 0x141d720a2: mov r13, r14
    r13 = v8445;

    // 0x141d720a5: mov r8, qword ptr [rbp - 0x78]
    r8 = v6874;

    // 0x141d720a9: sub r8, rdx
    r8 = t277;

    // 0x141d720ac: sub r8, rdi
    r8 = v8787;

    // 0x141d720af: sub r8, r9
    r8 = v8795;

    // 0x141d720b2: mov r14, r8
    r14 = v8803;

    // 0x141d720bf: add r8, r14
    r8 = t278;

    // 0x141d720c5: mov r14, qword ptr [rbp - 0x48]
    r14 = v3662;

    // 0x141d720cd: sub r12, rdi
    r12 = v8823;

    // 0x141d720d0: sub r12, r9
    r12 = v8837;

    // 0x141d720d3: sub r12, r8
    r12 = v8845;

    // 0x141d720e9: mov rax, rbx
    rax = v8879;

    // 0x141d720ec: add rax, rdi
    rax = v8887;

    // 0x141d720ef: add rax, r9
    rax = v8889;

    // 0x141d720f2: add rax, r8
    rax = v8897;

    // 0x141d720f5: mov rdi, rax
    rdi = v8905;

    // 0x141d72109: add rax, rdx
    rax = v8917;

    // 0x141d7210c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x141d72128: add rax, qword ptr [rbp - 0x80]
    rax = t279;

    // 0x141d7214b: sub rsi, rax
    rsi = v8542;

    // 0x141d7215f: sub rsi, rdx
    rsi = v9001;

    // 0x141d72173: sub rsi, rdi
    rsi = v9023;

    // 0x141d72188: sub rsi, r8
    rsi = v9045;

    // 0x141d721a3: add rcx, rax
    rcx = v9089;

    // 0x141d721a6: add rcx, rdx
    rcx = v9097;

    // 0x141d721a9: add rcx, rdi
    rcx = v9105;

    // 0x141d721ac: add rcx, r8
    rcx = v9113;

    // 0x141d721af: add rcx, r9
    rcx = v9121;

    // 0x141d721ca: pop rbp
    rbp = v2057;

    // 0x1420e05ed: mov rbp, rsp
    rbp = v9168;

    // 0x1420e05f7: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1420e05ff: mov rsi, qword ptr [r12 + 0x158]
    rsi = v8615;

    // 0x1420e0607: mov r15, qword ptr [r12 + 0x198]
    r15 = v8929;

    // 0x1420e063f: mov rdx, rcx
    rdx = v9236;

    // 0x1420e0661: imul rcx, rdx
    rcx = v9282;

    // 0x1420e06bf: mov rdx, rsi
    rdx = v9192;

    // 0x1420e06c2: xor rdx, rax
    rdx = t280;

    // 0x1420e06c5: imul rdx, rax
    rdx = t281;

    // 0x1420e06c9: mov rcx, rdx
    rcx = v9411;

    // 0x1420e06cc: shr rcx, 0x3c
    rcx = t282;

    // 0x1420e06d0: mov rdi, rdx
    rdi = v9411;

    // 0x1420e06d3: shr rdi, 0x20
    rdi = t283;

    // 0x1420e06d7: shr rdi, cl
    rdi = t284;

    // 0x1420e06da: xor rdi, rdx
    rdi = t285;

    // 0x1420e06dd: mov r8, rdi
    r8 = v9440;

    // 0x1420e06ea: mov rdi, rsi
    rdi = v9192;

    // 0x1420e06ed: xor rdi, rdx
    rdi = t286;

    // 0x1420e06f0: imul rdi, rdx
    rdi = t287;

    // 0x1420e06f4: mov rcx, rdi
    rcx = v9460;

    // 0x1420e06f7: shr rcx, 0x3c
    rcx = t288;

    // 0x1420e06fb: mov r10, rdi
    r10 = v9460;

    // 0x1420e06fe: shr r10, 0x20
    r10 = t289;

    // 0x1420e0702: shr r10, cl
    r10 = t290;

    // 0x1420e0705: imul r8, rax
    r8 = t291;

    // 0x1420e0709: xor r10, rdi
    r10 = t292;

    // 0x1420e070c: imul r10, rdx
    r10 = t293;

    // 0x1420e0710: xor r10, r8
    r10 = t294;

    // 0x1420e0720: xor rax, r10
    rax = t295;

    // 0x1420e0727: setne r11b
    r11 = t296;

    // 0x1420e073c: mov rdx, rsi
    rdx = v9192;

    // 0x1420e073f: xor rdx, rax
    rdx = t297;

    // 0x1420e0742: imul rdx, rax
    rdx = t298;

    // 0x1420e0746: mov rcx, rdx
    rcx = v9562;

    // 0x1420e0749: shr rcx, 0x3c
    rcx = t299;

    // 0x1420e074d: mov r10, rdx
    r10 = v9562;

    // 0x1420e0750: shr r10, 0x20
    r10 = t300;

    // 0x1420e0754: shr r10, cl
    r10 = t301;

    // 0x1420e0757: xor r10, rdx
    r10 = t302;

    // 0x1420e075a: imul r10, rax
    r10 = t303;

    // 0x1420e075e: xor r10, r8
    r10 = t304;

    // 0x1420e0772: xor rax, r10
    rax = t305;

    // 0x1420e0779: setne r13b
    r13 = t306;

    // 0x1420e0787: mov rdx, rsi
    rdx = v9192;

    // 0x1420e078a: xor rdx, rax
    rdx = t307;

    // 0x1420e078d: imul rdx, rax
    rdx = t308;

    // 0x1420e0791: mov rcx, rdx
    rcx = v9660;

    // 0x1420e0794: shr rcx, 0x3c
    rcx = t309;

    // 0x1420e0798: mov r10, rdx
    r10 = v9660;

    // 0x1420e079b: shr r10, 0x20
    r10 = t310;

    // 0x1420e079f: shr r10, cl
    r10 = t311;

    // 0x1420e07a2: xor r10, rdx
    r10 = t312;

    // 0x1420e07a5: imul r10, rax
    r10 = t313;

    // 0x1420e07a9: xor r10, r8
    r10 = t314;

    // 0x1420e07bd: sete cl
    rcx = t315;

    // 0x1420e07c7: setne sil
    rsi = t316;

    // 0x1420e07cb: mov rdi, qword ptr [r12 + 8]
    rdi = v8230;

    // 0x1420e07e1: mov r12, rdi
    r12 = v9746;

    // 0x1420e07e4: xor r12, r10
    r12 = t317;

    // 0x1420e07e7: imul r12, r10
    r12 = t318;

    // 0x1420e07eb: mov rcx, r12
    rcx = v9770;

    // 0x1420e07ee: shr rcx, 0x3c
    rcx = t319;

    // 0x1420e07f2: mov rax, r12
    rax = v9770;

    // 0x1420e07f5: shr rax, 0x20
    rax = t320;

    // 0x1420e07f9: shr rax, cl
    rax = t321;

    // 0x1420e07fc: xor rax, r12
    rax = t322;

    // 0x1420e07ff: imul rax, r10
    rax = t323;

    // 0x1420e080d: mov r10, rdi
    r10 = v9746;

    // 0x1420e0810: xor r10, r12
    r10 = t324;

    // 0x1420e0813: imul r10, r12
    r10 = t325;

    // 0x1420e0817: mov rcx, r10
    rcx = v9821;

    // 0x1420e081a: shr rcx, 0x3c
    rcx = t326;

    // 0x1420e081e: mov r8, r10
    r8 = v9821;

    // 0x1420e0821: shr r8, 0x20
    r8 = t327;

    // 0x1420e0825: shr r8, cl
    r8 = t328;

    // 0x1420e0828: xor r8, r10
    r8 = t329;

    // 0x1420e082b: imul r8, r12
    r8 = t330;

    // 0x1420e082f: xor rax, r8
    rax = t331;

    // 0x1420e083c: xor r12, rax
    r12 = t332;

    // 0x1420e0849: mov rdx, rdi
    rdx = v9746;

    // 0x1420e0850: xor rdx, r10
    rdx = t333;

    // 0x1420e0853: imul rdx, r10
    rdx = t334;

    // 0x1420e0857: mov rcx, rdx
    rcx = v9899;

    // 0x1420e085a: shr rcx, 0x3c
    rcx = t335;

    // 0x1420e085e: mov rax, rdx
    rax = v9899;

    // 0x1420e0861: shr rax, 0x20
    rax = t336;

    // 0x1420e0865: shr rax, cl
    rax = t337;

    // 0x1420e0868: xor rax, rdx
    rax = t338;

    // 0x1420e086b: imul rax, r10
    rax = t339;

    // 0x1420e086f: xor rax, r8
    rax = t340;

    // 0x1420e0880: xor rdi, r9
    rdi = t341;

    // 0x1420e0883: imul rdi, r9
    rdi = t342;

    // 0x1420e0887: mov rcx, rdi
    rcx = v9966;

    // 0x1420e088a: shr rcx, 0x3c
    rcx = t343;

    // 0x1420e088e: mov r10, rdi
    r10 = v9966;

    // 0x1420e0891: shr r10, 0x20
    r10 = t344;

    // 0x1420e0895: shr r10, cl
    r10 = t345;

    // 0x1420e08a2: xor rcx, rax
    rcx = t346;

    // 0x1420e08a5: or rcx, r12
    rcx = t347;

    // 0x1420e08a8: xor r10, rdi
    r10 = t348;

    // 0x1420e08ab: imul r10, r9
    r10 = t349;

    // 0x1420e08af: xor r10, r8
    r10 = t350;

    // 0x1420e08bc: xor rdx, r10
    rdx = t351;

    // 0x1420e08bf: mov r8, qword ptr [rbp - 8]
    r8 = v9387;

    // 0x1420e08cb: or rdx, rcx
    rdx = t352;

    // 0x1420e08ce: sete dil
    rdi = t353;

    // 0x1420e08d2: or r11, qword ptr [rbp - 0x30]
    r11 = t354;

    // 0x1420e08d6: or r13, r11
    r13 = t355;

    // 0x1420e08d9: or rsi, r13
    rsi = t356;

    // 0x1420e08f0: or rdi, rcx
    rdi = v10104;

    // 0x1420e08fa: or rsi, rdi
    rsi = v10079;

    // 0x1420e0907: imul rax, rsi
    rax = t357;

    // 0x1420e0915: add rcx, rax
    rcx = t358;

    // 0x1420e0918: mov rax, qword ptr [rbp - 0xe8]
    rax = v8937;

    // 0x1420e091f: imul rcx, qword ptr [rax + 0x100]
    rcx = t359;

    // 0x1420e092e: mov rcx, qword ptr [rax]
    rcx = v8217;

    // 0x1420e0935: mov rcx, qword ptr [rax + 0x30]
    rcx = v8243;

    // 0x1420e0940: mov rcx, qword ptr [rax + 0x48]
    rcx = v7562;

    // 0x1420e094b: mov rcx, qword ptr [rax + 0x50]
    rcx = v8267;

    // 0x1420e0956: mov rcx, qword ptr [rax + 0x88]
    rcx = v8185;

    // 0x1420e0964: mov r13, qword ptr [rax + 0xc0]
    r13 = v2390;

    // 0x1420e096b: mov rcx, qword ptr [rax + 0xe8]
    rcx = v8291;

    // 0x1420e0979: mov rcx, qword ptr [rax + 0xf0]
    rcx = v8304;

    // 0x1420e0984: mov rcx, qword ptr [rax + 0xf8]
    rcx = v8317;

    // 0x1420e0992: mov rcx, qword ptr [rax + 0x120]
    rcx = v8033;

    // 0x1420e09a0: mov r9, qword ptr [rax + 0x150]
    r9 = v8476;

    // 0x1420e09ae: mov rax, qword ptr [rax + 0x170]
    rax = v8694;

    // 0x1420e09c6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9321;

    // 0x1420e09db: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9253;

    // 0x1420e09df: mov rcx, rbx
    rcx = v10344;

    // 0x1420e09f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v9236;

    // 0x1420e09f6: imul rdx, r10
    rdx = v10358;

    // 0x1420e0a0a: mov rax, qword ptr [rcx + rax]
    rax = v10322;

    // 0x1420e0a22: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0a35: imul rdx, r10
    rdx = v10424;

    // 0x1420e0a49: mov rax, qword ptr [rcx + rax]
    rax = v10322;

    // 0x1420e0a61: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0a74: imul rdx, r10
    rdx = v10488;

    // 0x1420e0a88: mov rax, qword ptr [rcx + rax]
    rax = v10322;

    // 0x1420e0aa0: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0ab3: imul rdx, r10
    rdx = v10552;

    // 0x1420e0ac7: mov rax, qword ptr [rcx + rax]
    rax = v10322;

    // 0x1420e0adf: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0af2: imul rdx, r10
    rdx = v10616;

    // 0x1420e0b06: mov rax, qword ptr [rcx + rax]
    rax = v10322;

    // 0x1420e0b1e: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0b31: imul rdx, r10
    rdx = v10680;

    // 0x1420e0b45: mov rax, qword ptr [rcx + rax]
    rax = v10322;

    // 0x1420e0b5d: mov rax, rbx
    rax = v10344;

    // 0x1420e0b70: imul rdx, r10
    rdx = v10744;

    // 0x1420e0b8b: mov rdx, r11
    rdx = v10781;

    // 0x1420e0bbf: mov rcx, qword ptr [rdi + rcx]
    rcx = v10322;

    // 0x1420e0bd7: mov rdi, rcx
    rdi = v10854;

    // 0x1420e0be1: add rax, rsi
    rax = v10873;

    // 0x1420e0bee: imul rsi, r9
    rsi = t360;

    // 0x1420e0c11: mov rcx, r13
    rcx = v10240;

    // 0x1420e0c37: mov rdx, r10
    rdx = v10366;

    // 0x1420e0c3a: imul rsi, r10
    rsi = v10958;

    // 0x1420e0c3e: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0c5e: add rax, r8
    rax = v11008;

    // 0x1420e0c83: mov rcx, rbx
    rcx = v10344;

    // 0x1420e0c9d: add rax, rsi
    rax = v11076;

    // 0x1420e0cc8: mov r9, r14
    r9 = v9190;

    // 0x1420e0ccb: mov r10, r14
    r10 = v9190;

    // 0x1420e0cf5: imul rcx, rdx
    rcx = v11166;

    // 0x1420e0d25: add rax, rcx
    rax = v11174;

    // 0x1420e0d45: mov r11, rsi
    r11 = v11232;

    // 0x1420e0d60: mov rdi, qword ptr [rbp - 8]
    rdi = v9387;

    // 0x1420e0d79: mov r14, r11
    r14 = v11256;

    // 0x1420e0d80: add rsi, r8
    rsi = v11298;

    // 0x1420e0dab: imul rcx, rdx
    rcx = v11368;

    // 0x1420e0dd3: add rax, rcx
    rax = v11376;

    // 0x1420e0e2d: add r11, r8
    r11 = v11298;

    // 0x1420e0e41: mov rdx, rbx
    rdx = v10344;

    // 0x1420e0e5c: add rax, rcx
    rax = v11596;

    // 0x1420e0ea8: mov r14, qword ptr [rbp - 0x18]
    r14 = v9236;

    // 0x1420e0eac: imul rcx, r14
    rcx = v11657;

    // 0x1420e0ec4: add rax, rcx
    rax = v11684;

    // 0x1420e0f14: add rdi, r8
    rdi = v11786;

    // 0x1420e0f25: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10518;

    // 0x1420e0f2c: mov rsi, r8
    rsi = v11819;

    // 0x1420e0f36: mov rcx, rsi
    rcx = v11830;

    // 0x1420e0f3d: mov rax, rsi
    rax = v11830;

    // 0x1420e0f54: mov r9, r8
    r9 = v11819;

    // 0x1420e0f57: mov r10, r8
    r10 = v11819;

    // 0x1420e0f61: mov rcx, r9
    rcx = v11879;

    // 0x1420e0f68: mov r8, r9
    r8 = v11879;

    // 0x1420e0f8a: mov r9, r10
    r9 = v11870;

    // 0x1420e0f8d: mov r11, r10
    r11 = v11870;

    // 0x1420e0f97: mov rcx, r9
    rcx = v11943;

    // 0x1420e0f9e: mov r10, r9
    r10 = v11943;

    // 0x1420e0fd6: mov r9, r11
    r9 = v11934;

    // 0x1420e0fe0: mov rcx, r9
    rcx = v12020;

    // 0x1420e0fe7: mov r10, r9
    r10 = v12020;

    // 0x1420e101a: mov r8, r11
    r8 = v11934;

    // 0x1420e1024: mov rcx, r8
    rcx = v12103;

    // 0x1420e102b: mov r9, r8
    r9 = v12103;

    // 0x1420e105a: mov rdx, rax
    rdx = v12171;

    // 0x1420e1067: mov rax, qword ptr [rbp - 0xc8]
    rax = v10201;

    // 0x1420e106e: mov r9, rax
    r9 = v12179;

    // 0x1420e1078: mov rcx, r9
    rcx = v12190;

    // 0x1420e107f: mov r8, r9
    r8 = v12190;

    // 0x1420e1093: mov r10, rax
    r10 = v12179;

    // 0x1420e1096: mov r11, rax
    r11 = v12179;

    // 0x1420e10a0: mov rcx, r10
    rcx = v12232;

    // 0x1420e10a7: mov rax, r10
    rax = v12232;

    // 0x1420e10d9: mov r8, r11
    r8 = v12223;

    // 0x1420e10e3: mov rcx, r8
    rcx = v12310;

    // 0x1420e10ea: mov r9, r8
    r9 = v12310;

    // 0x1420e1115: mov r9, r11
    r9 = v12223;

    // 0x1420e111f: mov rcx, r9
    rcx = v12377;

    // 0x1420e1126: mov r10, r9
    r10 = v12377;

    // 0x1420e114d: mov r10, r14
    r10 = v11682;

    // 0x1420e1165: sub rdi, rdx
    rdi = v12462;

    // 0x1420e116f: imul rdi, rsi
    rdi = v12483;

    // 0x1420e117c: mov rbx, rsi
    rbx = v12509;

    // 0x1420e1189: mov r8, r11
    r8 = v12223;

    // 0x1420e1193: mov rcx, r8
    rcx = v12524;

    // 0x1420e119a: mov r9, r8
    r9 = v12524;

    // 0x1420e11b5: add rdi, rdx
    rdi = v12491;

    // 0x1420e11cc: add rax, rdi
    rax = v12589;

    // 0x1420e11f0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9629;

    // 0x1420e11f4: or rcx, qword ptr [rbp - 0x38]
    rcx = t361;

    // 0x1420e11f8: sete bl
    rbx = t362;

    // 0x1420e1208: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9192;

    // 0x1420e120f: xor rdi, rsi
    rdi = t363;

    // 0x1420e1212: imul rdi, rsi
    rdi = t364;

    // 0x1420e1216: mov rcx, rdi
    rcx = v12692;

    // 0x1420e1219: shr rcx, 0x3c
    rcx = t365;

    // 0x1420e121d: mov rdx, rdi
    rdx = v12692;

    // 0x1420e1220: shr rdx, 0x20
    rdx = t366;

    // 0x1420e1224: shr rdx, cl
    rdx = t367;

    // 0x1420e122a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9731;

    // 0x1420e123b: xor rdx, rdi
    rdx = t368;

    // 0x1420e123e: imul rdx, rsi
    rdx = t369;

    // 0x1420e1242: xor rdx, qword ptr [rbp - 0x10]
    rdx = t370;

    // 0x1420e124a: mov rdi, rdx
    rdi = v12754;

    // 0x1420e124d: sub rdi, rax
    rdi = t371;

    // 0x1420e1250: sub rdi, r9
    rdi = v12774;

    // 0x1420e125d: mov r8, qword ptr [rbp - 0x40]
    r8 = v9746;

    // 0x1420e1261: xor r8, rsi
    r8 = t372;

    // 0x1420e1264: imul r8, rsi
    r8 = t373;

    // 0x1420e1268: mov rcx, r8
    rcx = v12801;

    // 0x1420e126b: shr rcx, 0x3c
    rcx = t374;

    // 0x1420e126f: mov r14, r8
    r14 = v12801;

    // 0x1420e1272: shr r14, 0x20
    r14 = t375;

    // 0x1420e1276: shr r14, cl
    r14 = t376;

    // 0x1420e1283: add rdx, rdi
    rdx = t377;

    // 0x1420e1286: xor r14, r8
    r14 = t378;

    // 0x1420e1289: imul r14, rsi
    r14 = t379;

    // 0x1420e128d: xor r14, qword ptr [rbp - 0x68]
    r14 = t380;

    // 0x1420e1299: add r10, rax
    r10 = v12619;

    // 0x1420e12a9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10175;

    // 0x1420e12f7: add rsi, r14
    rsi = t381;

    // 0x1420e12fe: sub r14, rax
    r14 = t382;

    // 0x1420e1301: sub r14, r9
    r14 = v13017;

    // 0x1420e1304: sub r14, rdx
    r14 = v13025;

    // 0x1420e130f: sub r14, rcx
    r14 = v13033;

    // 0x1420e131c: add rax, r14
    rax = t383;

    // 0x1420e131f: add r10, rcx
    r10 = v12884;

    // 0x1420e1337: add rcx, rax
    rcx = v13073;

    // 0x1420e139b: mov r10, qword ptr [rbp - 0x40]
    r10 = v9746;

    // 0x1420e139f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11030;

    // 0x1420e13a6: sub r10, rdx
    r10 = v13180;

    // 0x1420e13b1: mov rbx, qword ptr [rbp - 8]
    rbx = v12553;

    // 0x1420e13b5: or r14, rbx
    r14 = v13201;

    // 0x1420e13b8: mov r8, r10
    r8 = v13184;

    // 0x1420e13bf: sub rax, rdx
    rax = v13106;

    // 0x1420e13c2: sub rax, r8
    rax = v13216;

    // 0x1420e13d2: sub r10, r8
    r10 = v13184;

    // 0x1420e13d9: mov rsi, qword ptr [rbp - 0x140]
    rsi = v12646;

    // 0x1420e13e4: add rax, r9
    rax = v13254;

    // 0x1420e13ee: sub r10, r9
    r10 = v13242;

    // 0x1420e1406: mov rax, r11
    rax = v13115;

    // 0x1420e1413: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10188;

    // 0x1420e141a: sub r8, rax
    r8 = t384;

    // 0x1420e1427: add r8, rdi
    r8 = t385;

    // 0x1420e1431: mov r11, r14
    r11 = v13203;

    // 0x1420e143b: sub rdx, r11
    rdx = v13371;

    // 0x1420e1441: mov rax, qword ptr [rbp - 0x90]
    rax = v10242;

    // 0x1420e144f: sub rax, r12
    rax = t386;

    // 0x1420e145c: add r15, rax
    r15 = t387;

    // 0x1420e145f: mov rax, r14
    rax = v13203;

    // 0x1420e146d: sub rcx, rax
    rcx = v13443;

    // 0x1420e147d: mov r13, rsi
    r13 = v13252;

    // 0x1420e1480: mov r9, rsi
    r9 = v13252;

    // 0x1420e1483: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12444;

    // 0x1420e1487: or r13, rcx
    r13 = v13473;

    // 0x1420e148a: mov rax, rbx
    rax = v13201;

    // 0x1420e148d: or r13, rbx
    r13 = v13475;

    // 0x1420e1490: or rax, rcx
    rax = v13473;

    // 0x1420e1493: mov rbx, rax
    rbx = v13491;

    // 0x1420e1496: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10255;

    // 0x1420e149a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11256;

    // 0x1420e14ae: mov r10, rcx
    r10 = v13514;

    // 0x1420e14b5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10307;

    // 0x1420e14bc: sub rcx, rsi
    rcx = t388;

    // 0x1420e14bf: add rcx, rdi
    rcx = t389;

    // 0x1420e14c9: mov rax, qword ptr [rbp - 0x88]
    rax = v11180;

    // 0x1420e14da: mov rdi, r14
    rdi = v13203;

    // 0x1420e14e1: sub rax, r14
    rax = v13574;

    // 0x1420e14f5: mov rax, qword ptr [rbp - 0x10]
    rax = t390;

    // 0x1420e14f9: sub rax, qword ptr [rbp - 0xb0]
    rax = v13617;

    // 0x1420e150a: add rcx, rax
    rcx = t391;

    // 0x1420e1511: mov rax, qword ptr [rbp - 0x28]
    rax = v10891;

    // 0x1420e1515: sub rax, qword ptr [rbp - 0xf0]
    rax = t392;

    // 0x1420e151c: imul rax, rbx
    rax = v13650;

    // 0x1420e152e: imul rax, rbx
    rax = v13673;

    // 0x1420e1540: imul rbx, rax
    rbx = v13690;

    // 0x1420e1548: mov rcx, r9
    rcx = v13471;

    // 0x1420e154f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v10117;

    // 0x1420e1556: mov rbx, r12
    rbx = v13713;

    // 0x1420e1559: or rbx, r13
    rbx = v13484;

    // 0x1420e155c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v12725;

    // 0x1420e1563: or rbx, r9
    rbx = v13717;

    // 0x1420e1572: mov rax, qword ptr [rbp - 0xa8]
    rax = v11521;

    // 0x1420e1579: sub rax, rdi
    rax = v13752;

    // 0x1420e1587: mov r10, rcx
    r10 = v13707;

    // 0x1420e1594: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10281;

    // 0x1420e159b: imul r8, rsi
    r8 = t393;

    // 0x1420e159f: mov rax, qword ptr [rbp - 0xd8]
    rax = v10454;

    // 0x1420e15a6: sub rsi, rax
    rsi = t394;

    // 0x1420e15a9: imul r13, rsi
    r13 = v13789;

    // 0x1420e15ad: sub r8, rax
    r8 = t395;

    // 0x1420e15b0: sub r8, r13
    r8 = t396;

    // 0x1420e15b7: mov rax, qword ptr [rbp - 0x18]
    rax = v13598;

    // 0x1420e15cd: mov rcx, qword ptr [rbp - 8]
    rcx = v13692;

    // 0x1420e15df: or r10, r9
    r10 = v13724;

    // 0x1420e15e9: mov r10, qword ptr [rbp - 0x20]
    r10 = v13629;

    // 0x1420e15f5: sub rcx, rax
    rcx = v13840;

    // 0x1420e1614: or r9, r12
    r9 = v13713;

    // 0x1420e1617: mov rax, qword ptr [rbp - 0x40]
    rax = v13277;

    // 0x1420e161f: add rax, qword ptr [rbp - 0x118]
    rax = v13258;

    // 0x1420e1626: mov rcx, rax
    rcx = v13957;

    // 0x1420e1629: mov r12, qword ptr [rbp - 0xe8]
    r12 = v8937;

    // 0x1420e1630: mov rax, qword ptr [rbp - 0x38]
    rax = v13085;

    // 0x1420e163d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13346;

    // 0x1420e1644: sub rcx, r11
    rcx = v13993;

    // 0x1420e1647: add r11, qword ptr [rbp - 0x110]
    r11 = v13315;

    // 0x1420e164e: sub rcx, rdx
    rcx = v13995;

    // 0x1420e1651: add r11, rdx
    r11 = v14003;

    // 0x1420e1665: add rax, rcx
    rax = v14029;

    // 0x1420e166d: mov rax, qword ptr [rbp - 0xc8]
    rax = v10201;

    // 0x1420e1674: mov rdx, qword ptr [rbp - 0x168]
    rdx = v10646;

    // 0x1420e167e: imul rax, rbx
    rax = v14064;

    // 0x1420e168a: mov rax, qword ptr [rbp - 0x180]
    rax = v10214;

    // 0x1420e1691: mov rdx, qword ptr [rbp - 0x158]
    rdx = v10832;

    // 0x1420e1698: sub rax, rdx
    rax = t397;

    // 0x1420e169b: imul rax, rbx
    rax = v14099;

    // 0x1420e169f: add rax, rdx
    rax = t398;

    // 0x1420e16a7: mov rax, qword ptr [rbp - 0x188]
    rax = v10227;

    // 0x1420e16ae: mov rdx, qword ptr [rbp - 0x178]
    rdx = v10582;

    // 0x1420e16b5: sub rax, rdx
    rax = t399;

    // 0x1420e16b8: imul rax, rbx
    rax = v14134;

    // 0x1420e16bc: add rax, rdx
    rax = t400;

    // 0x1420e16c7: mov rax, qword ptr [rbp - 0x70]
    rax = v13428;

    // 0x1420e16cb: sub r15, rax
    r15 = v13418;

    // 0x1420e16ce: add rax, qword ptr [rbp - 0x120]
    rax = v13133;

    // 0x1420e16d5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13733;

    // 0x1420e16d9: sub r15, rcx
    r15 = v14167;

    // 0x1420e16dc: add rax, rcx
    rax = v14175;

    // 0x1420e16df: mov rcx, rax
    rcx = v14193;

    // 0x1420e16f3: add rax, r15
    rax = v14205;

    // 0x1420e16fe: mov rax, qword ptr [rbp - 0x30]
    rax = v13514;

    // 0x1420e1702: sub rax, rdi
    rax = v14236;

    // 0x1420e1705: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13762;

    // 0x1420e170c: sub rax, rcx
    rax = v14238;

    // 0x1420e170f: mov r10, qword ptr [rbp - 0x150]
    r10 = v11298;

    // 0x1420e1716: add rdi, r10
    rdi = v14256;

    // 0x1420e1719: add rdi, rcx
    rdi = v14246;

    // 0x1420e1720: add rdi, rax
    rdi = v14274;

    // 0x1420e172b: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10268;

    // 0x1420e1732: mov rdx, qword ptr [rbp - 0x170]
    rdx = v10710;

    // 0x1420e1739: sub rdi, rdx
    rdi = t401;

    // 0x1420e173c: imul rdi, rbx
    rdi = v14301;

    // 0x1420e1740: add rdi, rdx
    rdi = t402;

    // 0x1420e174b: mov rdi, qword ptr [rbp - 0x198]
    rdi = v10160;

    // 0x1420e175a: mov rax, qword ptr [rbp - 0xd8]
    rax = v10454;

    // 0x1420e1761: add rax, r13
    rax = t403;

    // 0x1420e1764: sub rsi, r13
    rsi = t404;

    // 0x1420e1767: add rax, r8
    rax = v14347;

    // 0x1420e176a: sub rsi, r8
    rsi = v14355;

    // 0x1420e176d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10117;

    // 0x1420e1778: add rsi, rax
    rsi = v14363;

    // 0x1420e1783: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10294;

    // 0x1420e178a: mov rax, qword ptr [rbp - 0xf0]
    rax = v10390;

    // 0x1420e1791: sub rcx, rax
    rcx = t405;

    // 0x1420e1794: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13658;

    // 0x1420e1798: add rax, rsi
    rax = t406;

    // 0x1420e179b: sub rcx, rsi
    rcx = t407;

    // 0x1420e179e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13865;

    // 0x1420e17a5: or rsi, rdx
    rsi = v14379;

    // 0x1420e17ac: add rcx, rax
    rcx = v14418;

    // 0x1420e17b7: mov rax, qword ptr [rbp - 0x108]
    rax = v9192;

    // 0x1420e17be: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10518;

    // 0x1420e17c5: sub rax, rcx
    rax = t408;

    // 0x1420e17c8: imul rax, rbx
    rax = v14470;

    // 0x1420e17cc: add rax, rcx
    rax = t409;

    // 0x1420e17d7: mov rax, qword ptr [rbp - 0xc0]
    rax = v13545;

    // 0x1420e17de: sub rax, r14
    rax = v14501;

    // 0x1420e17e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13823;

    // 0x1420e17e5: sub rax, rcx
    rax = v14503;

    // 0x1420e17ec: add r14, r10
    r14 = v14256;

    // 0x1420e17ef: add r14, rcx
    r14 = v14511;

    // 0x1420e17f2: add r14, rax
    r14 = v14521;

    // 0x1420e17fd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v13151;

    // 0x1420e1804: mov rax, qword ptr [rbp - 0xb0]
    rax = v11030;

    // 0x1420e180b: sub rcx, rax
    rcx = v14560;

    // 0x1420e180e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13885;

    // 0x1420e1812: add rax, rsi
    rax = v14572;

    // 0x1420e1815: sub rcx, rsi
    rcx = v14564;

    // 0x1420e1818: mov rsi, rcx
    rsi = v14582;

    // 0x1420e182c: add rcx, rax
    rcx = v14574;

    // 0x1420e1837: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12979;

    // 0x1420e1846: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12998;

    // 0x1420e184a: sub rsi, rcx
    rsi = v14631;

    // 0x1420e1857: add rax, rsi
    rax = t410;

    // 0x1420e1862: add rcx, qword ptr [rbp - 0x68]
    rcx = v12911;

    // 0x1420e1866: mov rsi, rcx
    rsi = v14655;

    // 0x1420e1876: add rcx, rax
    rcx = v14667;

    // 0x1420e1881: mov rax, qword ptr [rbp - 0x80]
    rax = v12950;

    // 0x1420e1885: add rax, qword ptr [rbp - 0x58]
    rax = v14694;

    // 0x1420e1891: mov rsi, qword ptr [rbp - 0x90]
    rsi = v13929;

    // 0x1420e1898: mov rcx, qword ptr [rbp - 8]
    rcx = v13900;

    // 0x1420e189c: sub rcx, rsi
    rcx = v14717;

    // 0x1420e18b0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13675;

    // 0x1420e18bb: add rcx, qword ptr [rbp - 0x98]
    rcx = v14743;

    // 0x1420e18c2: add rcx, rsi
    rcx = v14751;

    // 0x1420e18c5: add rcx, rax
    rcx = v14759;

    // 0x1420e18e0: pop rbp
    rbp = v9163;

    // 0x140417956: mov rsp, r12
    rsp = v13967;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13965;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14041;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14076;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14111;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14146;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14217;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14278;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14313;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14332;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8341;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14385;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8365;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14447;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14482;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14541;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v14849;

    // 0x1401c07ec: mov rsi, r8
    rsi = v14825;

    // 0x1401c07f4: mov r15, rcx
    r15 = v14819;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11103;

    // 0x1401c0824: mov r8, rbx
    r8 = v15020;

    // 0x1401c082b: mov r13, r8
    r13 = v15030;

    // 0x1401c0832: mov rcx, r8
    rcx = v15030;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v15112;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v15147;

    // 0x14014ff78: mov rsi, r8
    rsi = v15184;

    // 0x14014ff7b: mov rax, rcx
    rax = v15163;

    // 0x14014ff88: mov r10, rsi
    r10 = v15254;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15262;

    // 0x14014ff96: mov rcx, r10
    rcx = v15262;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15130;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v15156;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v15318;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v15381;

    // 0x140097d94: mov rax, rcx
    rax = v15358;

    // 0x140097da1: mov r10, rcx
    r10 = v15358;

    // 0x140097da8: mov rsi, r10
    rsi = v15439;

    // 0x140097daf: mov rcx, r10
    rcx = v15439;

    // 0x140097db6: shr rsi, cl
    rsi = v15445;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v15494;

    // 0x140097e1c: mov rax, r10
    rax = v15531;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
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
    *(uint8_t*)0x7fff001fee77 = t418;
    *(uint8_t*)0x7fff001fee76 = t419;
    *(uint8_t*)0x7fff001fee75 = t420;
    *(uint8_t*)0x7fff001fee74 = t421;
    *(uint8_t*)0x7fff001fee73 = t422;
    *(uint8_t*)0x7fff001fee72 = t423;
    *(uint8_t*)0x7fff001fee71 = t424;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t425;
    *(uint8_t*)0x7fff001fee96 = t426;
    *(uint8_t*)0x7fff001fee95 = t427;
    *(uint8_t*)0x7fff001fee94 = t428;
    *(uint8_t*)0x7fff001fee93 = t429;
    *(uint8_t*)0x7fff001fee92 = t430;
    *(uint8_t*)0x7fff001fee91 = t431;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t432;
    *(uint8_t*)0x7fff001feece = t433;
    *(uint8_t*)0x7fff001feecd = t434;
    *(uint8_t*)0x7fff001feecc = t435;
    *(uint8_t*)0x7fff001feecb = t436;
    *(uint8_t*)0x7fff001feeca = t437;
    *(uint8_t*)0x7fff001feec9 = t438;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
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
    *(uint8_t*)0x7fff001fef2f = t446;
    *(uint8_t*)0x7fff001fef2e = t447;
    *(uint8_t*)0x7fff001fef2d = t448;
    *(uint8_t*)0x7fff001fef2c = t449;
    *(uint8_t*)0x7fff001fef2b = t450;
    *(uint8_t*)0x7fff001fef2a = t451;
    *(uint8_t*)0x7fff001fef29 = t452;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t453;
    *(uint8_t*)0x7fff001fef3e = t454;
    *(uint8_t*)0x7fff001fef3d = t455;
    *(uint8_t*)0x7fff001fef3c = t456;
    *(uint8_t*)0x7fff001fef3b = t457;
    *(uint8_t*)0x7fff001fef3a = t458;
    *(uint8_t*)0x7fff001fef39 = t459;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t460;
    *(uint8_t*)0x7fff001fef46 = t461;
    *(uint8_t*)0x7fff001fef45 = t462;
    *(uint8_t*)0x7fff001fef44 = t463;
    *(uint8_t*)0x7fff001fef43 = t464;
    *(uint8_t*)0x7fff001fef42 = t465;
    *(uint8_t*)0x7fff001fef41 = t466;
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
    *(uint8_t*)0x7fff001fef67 = t467;
    *(uint8_t*)0x7fff001fef66 = t468;
    *(uint8_t*)0x7fff001fef65 = t469;
    *(uint8_t*)0x7fff001fef64 = t470;
    *(uint8_t*)0x7fff001fef63 = t471;
    *(uint8_t*)0x7fff001fef62 = t472;
    *(uint8_t*)0x7fff001fef61 = t473;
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
    *(uint8_t*)0x7fff001fef97 = t474;
    *(uint8_t*)0x7fff001fef96 = t475;
    *(uint8_t*)0x7fff001fef95 = t476;
    *(uint8_t*)0x7fff001fef94 = t477;
    *(uint8_t*)0x7fff001fef93 = t478;
    *(uint8_t*)0x7fff001fef92 = t479;
    *(uint8_t*)0x7fff001fef91 = t480;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t481;
    *(uint8_t*)0x7fff001fef9e = t482;
    *(uint8_t*)0x7fff001fef9d = t483;
    *(uint8_t*)0x7fff001fef9c = t484;
    *(uint8_t*)0x7fff001fef9b = t485;
    *(uint8_t*)0x7fff001fef9a = t486;
    *(uint8_t*)0x7fff001fef99 = t487;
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
    *(uint8_t*)0x7fff001fefb7 = t488;
    *(uint8_t*)0x7fff001fefb6 = t489;
    *(uint8_t*)0x7fff001fefb5 = t490;
    *(uint8_t*)0x7fff001fefb4 = t491;
    *(uint8_t*)0x7fff001fefb3 = t492;
    *(uint8_t*)0x7fff001fefb2 = t493;
    *(uint8_t*)0x7fff001fefb1 = t494;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d2a2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414072c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414072d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d70d5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t467;
    *(uint8_t*)0x7fff001fee36 = t468;
    *(uint8_t*)0x7fff001fee35 = t469;
    *(uint8_t*)0x7fff001fee34 = t470;
    *(uint8_t*)0x7fff001fee33 = t471;
    *(uint8_t*)0x7fff001fee32 = t472;
    *(uint8_t*)0x7fff001fee31 = t473;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d70d81: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x141d70d9c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x141d70da0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141d70dc0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x63da8c7c5c6f282e;

    // 0x141d70dc9: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x141d70dd9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xce5fae0ec6332338;

    // 0x141d70de2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x141d70df3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xce5fae0ec6332337;

    // 0x141d70e00: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x141d70e6e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t495;
    *(uint8_t*)0x7fff001fecc6 = t496;
    *(uint8_t*)0x7fff001fecc5 = t497;
    *(uint8_t*)0x7fff001fecc4 = t498;
    *(uint8_t*)0x7fff001fecc3 = t499;
    *(uint8_t*)0x7fff001fecc2 = t500;
    *(uint8_t*)0x7fff001fecc1 = t501;
    *(uint64_t*)0x7fff001fecc0 = v3093;

    // 0x141d70e95: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t502;
    *(uint8_t*)0x7fff001fedb6 = t503;
    *(uint8_t*)0x7fff001fedb5 = t504;
    *(uint8_t*)0x7fff001fedb4 = t505;
    *(uint8_t*)0x7fff001fedb3 = t506;
    *(uint8_t*)0x7fff001fedb2 = t507;
    *(uint8_t*)0x7fff001fedb1 = t508;
    *(uint64_t*)0x7fff001fedb0 = v3128;

    // 0x141d70e9c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3146;

    // 0x141d70eaa: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t509;
    *(uint8_t*)0x7fff001fed56 = t510;
    *(uint8_t*)0x7fff001fed55 = t511;
    *(uint8_t*)0x7fff001fed54 = t512;
    *(uint8_t*)0x7fff001fed53 = t513;
    *(uint8_t*)0x7fff001fed52 = t514;
    *(uint8_t*)0x7fff001fed51 = t515;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x141d70ed6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t516;
    *(uint8_t*)0x7fff001fedbe = t517;
    *(uint8_t*)0x7fff001fedbd = t518;
    *(uint8_t*)0x7fff001fedbc = t519;
    *(uint8_t*)0x7fff001fedbb = t520;
    *(uint8_t*)0x7fff001fedba = t521;
    *(uint8_t*)0x7fff001fedb9 = t522;
    *(uint64_t*)0x7fff001fedb8 = v3078;

    // 0x141d70eea: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t523;
    *(uint8_t*)0x7fff001fedc6 = t524;
    *(uint8_t*)0x7fff001fedc5 = t525;
    *(uint8_t*)0x7fff001fedc4 = t526;
    *(uint8_t*)0x7fff001fedc3 = t527;
    *(uint8_t*)0x7fff001fedc2 = t528;
    *(uint8_t*)0x7fff001fedc1 = t529;
    *(uint64_t*)0x7fff001fedc0 = v3248;

    // 0x141d70f2f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x141d70f35: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3350;

    // 0x141d70f3f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3363;

    // 0x141d70fda: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t531;
    *(uint8_t*)0x7fff001fed2e = t532;
    *(uint8_t*)0x7fff001fed2d = t533;
    *(uint8_t*)0x7fff001fed2c = t534;
    *(uint8_t*)0x7fff001fed2b = t535;
    *(uint8_t*)0x7fff001fed2a = t536;
    *(uint8_t*)0x7fff001fed29 = t537;
    *(uint64_t*)0x7fff001fed28 = v3423;

    // 0x141d71030: cmp r14, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x141d71040: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3662;

    // 0x141d710b7: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3680;

    // 0x141d710f0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3791;

    // 0x141d71161: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4000;

    // 0x141d7116f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4025;

    // 0x141d7118e: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v4059;

    // 0x141d71214: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t546;
    *(uint8_t*)0x7fff001fecf6 = t547;
    *(uint8_t*)0x7fff001fecf5 = t548;
    *(uint8_t*)0x7fff001fecf4 = t549;
    *(uint8_t*)0x7fff001fecf3 = t550;
    *(uint8_t*)0x7fff001fecf2 = t551;
    *(uint8_t*)0x7fff001fecf1 = t552;
    *(uint64_t*)0x7fff001fecf0 = v4157;

    // 0x141d71224: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t553;
    *(uint8_t*)0x7fff001fecee = t554;
    *(uint8_t*)0x7fff001feced = t555;
    *(uint8_t*)0x7fff001fecec = t556;
    *(uint8_t*)0x7fff001feceb = t557;
    *(uint8_t*)0x7fff001fecea = t558;
    *(uint8_t*)0x7fff001fece9 = t559;
    *(uint64_t*)0x7fff001fece8 = v4172;

    // 0x141d71234: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t560;
    *(uint8_t*)0x7fff001fece6 = t561;
    *(uint8_t*)0x7fff001fece5 = t562;
    *(uint8_t*)0x7fff001fece4 = t563;
    *(uint8_t*)0x7fff001fece3 = t564;
    *(uint8_t*)0x7fff001fece2 = t565;
    *(uint8_t*)0x7fff001fece1 = t566;
    *(uint64_t*)0x7fff001fece0 = v4187;

    // 0x141d71244: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v4202;

    // 0x141d71254: mov qword ptr [rbp - 0x158], r11
    *(uint64_t*)0x7fff001fecd8 = v4217;

    // 0x141d7125f: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4232;

    // 0x141d7126b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t567;
    *(uint8_t*)0x7fff001fee06 = t568;
    *(uint8_t*)0x7fff001fee05 = t569;
    *(uint8_t*)0x7fff001fee04 = t570;
    *(uint8_t*)0x7fff001fee03 = t571;
    *(uint8_t*)0x7fff001fee02 = t572;
    *(uint8_t*)0x7fff001fee01 = t573;
    *(uint64_t*)0x7fff001fee00 = v4245;

    // 0x141d71274: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t574;
    *(uint8_t*)0x7fff001fedce = t575;
    *(uint8_t*)0x7fff001fedcd = t576;
    *(uint8_t*)0x7fff001fedcc = t577;
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint64_t*)0x7fff001fedc8 = v4258;

    // 0x141d7127d: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4271;

    // 0x141d7128c: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4284;

    // 0x141d7129b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t581;
    *(uint8_t*)0x7fff001fed6e = t582;
    *(uint8_t*)0x7fff001fed6d = t583;
    *(uint8_t*)0x7fff001fed6c = t584;
    *(uint8_t*)0x7fff001fed6b = t585;
    *(uint8_t*)0x7fff001fed6a = t586;
    *(uint8_t*)0x7fff001fed69 = t587;
    *(uint64_t*)0x7fff001fed68 = v4297;

    // 0x141d712aa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t588;
    *(uint8_t*)0x7fff001fecfe = t589;
    *(uint8_t*)0x7fff001fecfd = t590;
    *(uint8_t*)0x7fff001fecfc = t591;
    *(uint8_t*)0x7fff001fecfb = t592;
    *(uint8_t*)0x7fff001fecfa = t593;
    *(uint8_t*)0x7fff001fecf9 = t594;
    *(uint64_t*)0x7fff001fecf8 = v4310;

    // 0x141d712df: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4333;

    // 0x141d712f3: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v4355;

    // 0x141d712fd: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t595;
    *(uint8_t*)0x7fff001fed1e = t596;
    *(uint8_t*)0x7fff001fed1d = t597;
    *(uint8_t*)0x7fff001fed1c = t598;
    *(uint8_t*)0x7fff001fed1b = t599;
    *(uint8_t*)0x7fff001fed1a = t600;
    *(uint8_t*)0x7fff001fed19 = t601;
    *(uint64_t*)0x7fff001fed18 = v4374;

    // 0x141d71307: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t602;
    *(uint8_t*)0x7fff001fecbe = t603;
    *(uint8_t*)0x7fff001fecbd = t604;
    *(uint8_t*)0x7fff001fecbc = t605;
    *(uint8_t*)0x7fff001fecbb = t606;
    *(uint8_t*)0x7fff001fecba = t607;
    *(uint8_t*)0x7fff001fecb9 = t608;
    *(uint64_t*)0x7fff001fecb8 = v4393;

    // 0x141d71316: mov ecx, r9d
    *(bytes<0>*)<sym> = t609;

    // 0x141d71319: and ecx, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x141d7131b: lea edx, [r8 + r15]
    *(bytes<0>*)<sym> = t611;

    // 0x141d7131f: and edx, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x141d71321: lea eax, [r8 + r15]
    *(bytes<0>*)<sym> = t611;

    // 0x141d71325: add eax, 0xc
    *(bytes<0>*)<sym> = t613;

    // 0x141d71328: and eax, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x141d7132d: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4329;

    // 0x141d71338: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t615;
    *(uint8_t*)0x7fff001feda6 = t616;
    *(uint8_t*)0x7fff001feda5 = t617;
    *(uint8_t*)0x7fff001feda4 = t618;
    *(uint8_t*)0x7fff001feda3 = t619;
    *(uint8_t*)0x7fff001feda2 = t620;
    *(uint8_t*)0x7fff001feda1 = t621;
    *(uint64_t*)0x7fff001feda0 = v3108;

    // 0x141d71343: mov r11d, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x141d71346: and r11d, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x141d7134c: cmp ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141d71352: add edi, r10d
    *(bytes<0>*)<sym> = t625;

    // 0x141d71355: lea esi, [rdi + r15]
    *(bytes<0>*)<sym> = t626;

    // 0x141d71359: and esi, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x141d7135b: cmp eax, edx
    *(bytes<0>*)<sym> = t628;

    // 0x141d7135f: adc ecx, r15d
    *(bytes<0>*)<sym> = t629;

    // 0x141d7136c: and r14d, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x141d7137a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t631;
    *(uint8_t*)0x7fff001fede6 = t632;
    *(uint8_t*)0x7fff001fede5 = t633;
    *(uint8_t*)0x7fff001fede4 = t634;
    *(uint8_t*)0x7fff001fede3 = t635;
    *(uint8_t*)0x7fff001fede2 = t636;
    *(uint8_t*)0x7fff001fede1 = t637;
    *(uint64_t*)0x7fff001fede0 = v4596;

    // 0x141d7137e: cmp r14d, esi
    *(bytes<0>*)<sym> = t638;

    // 0x141d71381: mov r14d, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x141d7138a: cmp r11d, esi
    *(bytes<0>*)<sym> = t640;

    // 0x141d71392: test edi, 0xffffff
    *(bytes<0>*)<sym> = t641;

    // 0x141d7139c: and esi, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x141d7139f: or esi, eax
    *(bytes<0>*)<sym> = t643;

    // 0x141d713a1: add esi, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x141d713ca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t645;
    *(uint8_t*)0x7fff001fee1e = t646;
    *(uint8_t*)0x7fff001fee1d = t647;
    *(uint8_t*)0x7fff001fee1c = t648;
    *(uint8_t*)0x7fff001fee1b = t649;
    *(uint8_t*)0x7fff001fee1a = t650;
    *(uint8_t*)0x7fff001fee19 = t651;
    *(uint64_t*)0x7fff001fee18 = v4728;

    // 0x141d71442: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4745;

    // 0x141d7147b: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4850;

    // 0x141d714aa: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141d714c3: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5010;

    // 0x141d71509: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5095;

    // 0x141d71520: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5115;

    // 0x141d7161e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5424;

    // 0x141d71630: lea esi, [r11 + r13]
    *(bytes<0>*)<sym> = t652;

    // 0x141d71634: and esi, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x141d71636: add r13d, r11d
    *(bytes<0>*)<sym> = t652;

    // 0x141d71639: add r13d, 0xc
    *(bytes<0>*)<sym> = t654;

    // 0x141d7163d: and r13d, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x141d71646: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5242;

    // 0x141d71659: cmp edx, esi
    *(bytes<0>*)<sym> = t656;

    // 0x141d7165f: add r15d, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x141d71665: and ebx, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x141d7166b: cmp r13d, 0xc
    *(bytes<0>*)<sym> = t659;

    // 0x141d71673: add r9d, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x141d71687: add edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t639;

    // 0x141d7168c: cmp eax, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x141d71694: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t662;

    // 0x141d7169e: and eax, r11d
    *(bytes<0>*)<sym> = t663;

    // 0x141d716a1: or eax, esi
    *(bytes<0>*)<sym> = t664;

    // 0x141d716a5: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t665;

    // 0x141d716b0: and esi, r12d
    *(bytes<0>*)<sym> = t666;

    // 0x141d716b3: add esi, edx
    *(bytes<0>*)<sym> = t667;

    // 0x141d716b5: add esi, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141d716da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t669;
    *(uint8_t*)0x7fff001fee26 = t670;
    *(uint8_t*)0x7fff001fee25 = t671;
    *(uint8_t*)0x7fff001fee24 = t672;
    *(uint8_t*)0x7fff001fee23 = t673;
    *(uint8_t*)0x7fff001fee22 = t674;
    *(uint8_t*)0x7fff001fee21 = t675;
    *(uint64_t*)0x7fff001fee20 = v5750;

    // 0x141d716f4: mov r10d, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x141d716fa: lea r11d, [rcx + rax]
    *(bytes<0>*)<sym> = t677;

    // 0x141d71704: lea eax, [r10 + r10]
    *(bytes<0>*)<sym> = t678;

    // 0x141d7170b: mov eax, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x141d71710: mov r9d, esi
    *(bytes<0>*)<sym> = t679;

    // 0x141d71713: shr r9d, 2
    *(bytes<0>*)<sym> = t680;

    // 0x141d7171a: mov eax, esi
    *(bytes<0>*)<sym> = t679;

    // 0x141d71722: mov r12d, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x141d71729: mov edx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x141d7172e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t681;
    *(uint8_t*)0x7fff001fede6 = t682;
    *(uint8_t*)0x7fff001fede5 = t683;
    *(uint8_t*)0x7fff001fede4 = t684;
    *(uint8_t*)0x7fff001fede3 = t685;
    *(uint8_t*)0x7fff001fede2 = t686;
    *(uint8_t*)0x7fff001fede1 = t687;
    *(uint64_t*)0x7fff001fede0 = v5786;

    // 0x141d71732: shr edx, 3
    *(bytes<0>*)<sym> = t688;

    // 0x141d71735: lea ebx, [r12 + rdx]
    *(bytes<0>*)<sym> = t689;

    // 0x141d7173c: cmp al, r15b
    *(bytes<0>*)<sym> = t690;

    // 0x141d71747: cmp r11b, r15b
    *(bytes<0>*)<sym> = t691;

    // 0x141d71751: mov eax, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x141d71759: mov esi, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x141d7176a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t645;
    *(uint8_t*)0x7fff001fee1e = t646;
    *(uint8_t*)0x7fff001fee1d = t647;
    *(uint8_t*)0x7fff001fee1c = t648;
    *(uint8_t*)0x7fff001fee1b = t649;
    *(uint8_t*)0x7fff001fee1a = t650;
    *(uint8_t*)0x7fff001fee19 = t651;
    *(uint64_t*)0x7fff001fee18 = v5975;

    // 0x141d7176e: mov r11d, edi
    *(bytes<0>*)<sym> = t694;

    // 0x141d71779: cmp dl, al
    *(bytes<0>*)<sym> = t695;

    // 0x141d71781: test r12b, 7
    *(bytes<0>*)<sym> = t696;

    // 0x141d7178f: cmp sil, al
    *(bytes<0>*)<sym> = t697;

    // 0x141d717a3: mov qword ptr [rdx + r14], rcx
    *(uint64_t*)0x7fff001fecb0 = v6063;

    // 0x141d717ad: test r9b, 7
    *(bytes<0>*)<sym> = t698;

    // 0x141d718b8: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6416;

    // 0x141d7190a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6b0068ee62607a63;

    // 0x141d7191a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6532;

    // 0x141d71955: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v6603;

    // 0x141d7198a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6665;

    // 0x141d719ed: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t699;
    *(uint8_t*)0x7fff001fedb6 = t700;
    *(uint8_t*)0x7fff001fedb5 = t701;
    *(uint8_t*)0x7fff001fedb4 = t702;
    *(uint8_t*)0x7fff001fedb3 = t703;
    *(uint8_t*)0x7fff001fedb2 = t704;
    *(uint8_t*)0x7fff001fedb1 = t705;
    *(uint64_t*)0x7fff001fedb0 = v6777;

    // 0x141d71a3e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t706;
    *(uint8_t*)0x7fff001fedbe = t707;
    *(uint8_t*)0x7fff001fedbd = t708;
    *(uint8_t*)0x7fff001fedbc = t709;
    *(uint8_t*)0x7fff001fedbb = t710;
    *(uint8_t*)0x7fff001fedba = t711;
    *(uint8_t*)0x7fff001fedb9 = t712;
    *(uint64_t*)0x7fff001fedb8 = v6874;

    // 0x141d71aa6: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6978;

    // 0x141d71b2f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7157;

    // 0x141d71b56: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7212;

    // 0x141d71ba2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t713;
    *(uint8_t*)0x7fff001fee06 = t714;
    *(uint8_t*)0x7fff001fee05 = t715;
    *(uint8_t*)0x7fff001fee04 = t716;
    *(uint8_t*)0x7fff001fee03 = t717;
    *(uint8_t*)0x7fff001fee02 = t718;
    *(uint8_t*)0x7fff001fee01 = t719;
    *(uint64_t*)0x7fff001fee00 = v7315;

    // 0x141d71bf3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t720;
    *(uint8_t*)0x7fff001fedce = t721;
    *(uint8_t*)0x7fff001fedcd = t722;
    *(uint8_t*)0x7fff001fedcc = t723;
    *(uint8_t*)0x7fff001fedcb = t724;
    *(uint8_t*)0x7fff001fedca = t725;
    *(uint8_t*)0x7fff001fedc9 = t726;
    *(uint64_t*)0x7fff001fedc8 = v7413;

    // 0x141d71c2b: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v7383;

    // 0x141d71c68: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7540;

    // 0x141d71c90: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7583;

    // 0x141d71d99: mov esi, edi
    *(bytes<0>*)<sym> = t727;

    // 0x141d71d9b: shr esi, cl
    *(bytes<0>*)<sym> = t728;

    // 0x141d71d9d: xor edx, r8d
    *(bytes<0>*)<sym> = t729;

    // 0x141d71db1: mov ecx, edx
    *(bytes<0>*)<sym> = t730;

    // 0x141d71db3: shr edi, cl
    *(bytes<0>*)<sym> = t731;

    // 0x141d71eb6: mov qword ptr [rdi], r9
    *(uint64_t*)0x7fff001fee40 = v8217;

    // 0x141d71ebd: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t732;
    *(uint8_t*)0x7fff001fee4e = t733;
    *(uint8_t*)0x7fff001fee4d = t734;
    *(uint8_t*)0x7fff001fee4c = t735;
    *(uint8_t*)0x7fff001fee4b = t736;
    *(uint8_t*)0x7fff001fee4a = t737;
    *(uint8_t*)0x7fff001fee49 = t738;
    *(uint64_t*)0x7fff001fee48 = v8230;

    // 0x141d71ec5: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t739;
    *(uint8_t*)0x7fff001fee76 = t740;
    *(uint8_t*)0x7fff001fee75 = t741;
    *(uint8_t*)0x7fff001fee74 = t742;
    *(uint8_t*)0x7fff001fee73 = t743;
    *(uint8_t*)0x7fff001fee72 = t744;
    *(uint8_t*)0x7fff001fee71 = t745;
    *(uint64_t*)0x7fff001fee70 = v8243;

    // 0x141d71ec9: mov qword ptr [rdi + 0x48], r15
    *(uint64_t*)0x7fff001fee88 = v7562;

    // 0x141d71ed4: mov qword ptr [rdi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t746;
    *(uint8_t*)0x7fff001fee96 = t747;
    *(uint8_t*)0x7fff001fee95 = t748;
    *(uint8_t*)0x7fff001fee94 = t749;
    *(uint8_t*)0x7fff001fee93 = t750;
    *(uint8_t*)0x7fff001fee92 = t751;
    *(uint8_t*)0x7fff001fee91 = t752;
    *(uint64_t*)0x7fff001fee90 = v8267;

    // 0x141d71ed8: mov qword ptr [rdi + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t753;
    *(uint8_t*)0x7fff001feece = t754;
    *(uint8_t*)0x7fff001feecd = t755;
    *(uint8_t*)0x7fff001feecc = t756;
    *(uint8_t*)0x7fff001feecb = t757;
    *(uint8_t*)0x7fff001feeca = t758;
    *(uint8_t*)0x7fff001feec9 = t759;
    *(uint64_t*)0x7fff001feec8 = v8185;

    // 0x141d71ee6: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t760;
    *(uint8_t*)0x7fff001fef2e = t761;
    *(uint8_t*)0x7fff001fef2d = t762;
    *(uint8_t*)0x7fff001fef2c = t763;
    *(uint8_t*)0x7fff001fef2b = t764;
    *(uint8_t*)0x7fff001fef2a = t765;
    *(uint8_t*)0x7fff001fef29 = t766;
    *(uint64_t*)0x7fff001fef28 = v8291;

    // 0x141d71ef1: mov qword ptr [rdi + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v8304;

    // 0x141d71eff: mov qword ptr [rdi + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t767;
    *(uint8_t*)0x7fff001fef3e = t768;
    *(uint8_t*)0x7fff001fef3d = t769;
    *(uint8_t*)0x7fff001fef3c = t770;
    *(uint8_t*)0x7fff001fef3b = t771;
    *(uint8_t*)0x7fff001fef3a = t772;
    *(uint8_t*)0x7fff001fef39 = t773;
    *(uint64_t*)0x7fff001fef38 = v8317;

    // 0x141d71f06: mov qword ptr [rdi + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t774;
    *(uint8_t*)0x7fff001fef46 = t775;
    *(uint8_t*)0x7fff001fef45 = t776;
    *(uint8_t*)0x7fff001fef44 = t777;
    *(uint8_t*)0x7fff001fef43 = t778;
    *(uint8_t*)0x7fff001fef42 = t779;
    *(uint8_t*)0x7fff001fef41 = t780;
    *(uint64_t*)0x7fff001fef40 = v7848;

    // 0x141d71f14: mov qword ptr [rdi + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8341;

    // 0x141d71f1b: mov qword ptr [rdi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t781;
    *(uint8_t*)0x7fff001fef66 = t782;
    *(uint8_t*)0x7fff001fef65 = t783;
    *(uint8_t*)0x7fff001fef64 = t784;
    *(uint8_t*)0x7fff001fef63 = t785;
    *(uint8_t*)0x7fff001fef62 = t786;
    *(uint8_t*)0x7fff001fef61 = t787;
    *(uint64_t*)0x7fff001fef60 = v8033;

    // 0x141d71f29: mov qword ptr [rdi + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8365;

    // 0x141d71f88: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t788;
    *(uint8_t*)0x7fff001fef96 = t789;
    *(uint8_t*)0x7fff001fef95 = t790;
    *(uint8_t*)0x7fff001fef94 = t791;
    *(uint8_t*)0x7fff001fef93 = t792;
    *(uint8_t*)0x7fff001fef92 = t793;
    *(uint8_t*)0x7fff001fef91 = t794;
    *(uint64_t*)0x7fff001fef90 = v8476;

    // 0x141d72009: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t795;
    *(uint8_t*)0x7fff001fef9e = t796;
    *(uint8_t*)0x7fff001fef9d = t797;
    *(uint8_t*)0x7fff001fef9c = t798;
    *(uint8_t*)0x7fff001fef9b = t799;
    *(uint8_t*)0x7fff001fef9a = t800;
    *(uint8_t*)0x7fff001fef99 = t801;
    *(uint64_t*)0x7fff001fef98 = v8615;

    // 0x141d72048: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t802;
    *(uint8_t*)0x7fff001fefb6 = t803;
    *(uint8_t*)0x7fff001fefb5 = t804;
    *(uint8_t*)0x7fff001fefb4 = t805;
    *(uint8_t*)0x7fff001fefb3 = t806;
    *(uint8_t*)0x7fff001fefb2 = t807;
    *(uint8_t*)0x7fff001fefb1 = t808;
    *(uint64_t*)0x7fff001fefb0 = v8694;

    // 0x141d72113: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8929;

    // 0x141d7212c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t809;
    *(uint8_t*)0x7fff001fefe6 = t810;
    *(uint8_t*)0x7fff001fefe5 = t811;
    *(uint8_t*)0x7fff001fefe4 = t812;
    *(uint8_t*)0x7fff001fefe3 = t813;
    *(uint8_t*)0x7fff001fefe2 = t814;
    *(uint8_t*)0x7fff001fefe1 = t815;
    *(uint64_t*)0x7fff001fefe0 = v8960;

    // 0x1420e05ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t816;
    *(uint8_t*)0x7fff001fee36 = t817;
    *(uint8_t*)0x7fff001fee35 = t818;
    *(uint8_t*)0x7fff001fee34 = t819;
    *(uint8_t*)0x7fff001fee33 = t820;
    *(uint8_t*)0x7fff001fee32 = t821;
    *(uint8_t*)0x7fff001fee31 = t822;
    *(uint64_t*)0x7fff001fee30 = v9163;

    // 0x1420e0626: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1d04b022066913bb;

    // 0x1420e0639: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1d04b022066913bc;

    // 0x1420e0642: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9236;

    // 0x1420e064d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9253;

    // 0x1420e0685: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9321;

    // 0x1420e0695: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf5df649dc5ee6ae9;

    // 0x1420e069b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9357;

    // 0x1420e06ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd33817f90f449f86;

    // 0x1420e06b1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9387;

    // 0x1420e0723: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t823;
    *(uint8_t*)0x7fff001fedfe = t824;
    *(uint8_t*)0x7fff001fedfd = t825;
    *(uint8_t*)0x7fff001fedfc = t826;
    *(uint8_t*)0x7fff001fedfb = t827;
    *(uint8_t*)0x7fff001fedfa = t828;
    *(uint8_t*)0x7fff001fedf9 = t829;
    *(uint64_t*)0x7fff001fedf8 = v9520;

    // 0x1420e0735: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t830;
    *(uint8_t*)0x7fff001fed2e = t831;
    *(uint8_t*)0x7fff001fed2d = t832;
    *(uint8_t*)0x7fff001fed2c = t833;
    *(uint8_t*)0x7fff001fed2b = t834;
    *(uint8_t*)0x7fff001fed2a = t835;
    *(uint8_t*)0x7fff001fed29 = t836;
    *(uint64_t*)0x7fff001fed28 = v9192;

    // 0x1420e0761: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t837;
    *(uint8_t*)0x7fff001fee26 = t838;
    *(uint8_t*)0x7fff001fee25 = t839;
    *(uint8_t*)0x7fff001fee24 = t840;
    *(uint8_t*)0x7fff001fee23 = t841;
    *(uint8_t*)0x7fff001fee22 = t842;
    *(uint8_t*)0x7fff001fee21 = t843;
    *(uint64_t*)0x7fff001fee20 = v9489;

    // 0x1420e0775: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t844;
    *(uint8_t*)0x7fff001fedb6 = t845;
    *(uint8_t*)0x7fff001fedb5 = t846;
    *(uint8_t*)0x7fff001fedb4 = t847;
    *(uint8_t*)0x7fff001fedb3 = t848;
    *(uint8_t*)0x7fff001fedb2 = t849;
    *(uint8_t*)0x7fff001fedb1 = t850;
    *(uint64_t*)0x7fff001fedb0 = v9629;

    // 0x1420e07ba: cmp r10, rax
    *(bytes<0>*)<sym> = t851;

    // 0x1420e07c0: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9731;

    // 0x1420e07da: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v8937;

    // 0x1420e084c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t852;
    *(uint8_t*)0x7fff001fedf6 = t853;
    *(uint8_t*)0x7fff001fedf5 = t854;
    *(uint8_t*)0x7fff001fedf4 = t855;
    *(uint8_t*)0x7fff001fedf3 = t856;
    *(uint8_t*)0x7fff001fedf2 = t857;
    *(uint8_t*)0x7fff001fedf1 = t858;
    *(uint64_t*)0x7fff001fedf0 = v9746;

    // 0x1420e0872: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t859;
    *(uint8_t*)0x7fff001fedce = t860;
    *(uint8_t*)0x7fff001fedcd = t861;
    *(uint8_t*)0x7fff001fedcc = t862;
    *(uint8_t*)0x7fff001fedcb = t863;
    *(uint8_t*)0x7fff001fedca = t864;
    *(uint8_t*)0x7fff001fedc9 = t865;
    *(uint64_t*)0x7fff001fedc8 = v9857;

    // 0x1420e08df: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10086;

    // 0x1420e08e9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10104;

    // 0x1420e08f3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10117;

    // 0x1420e0927: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t866;
    *(uint8_t*)0x7fff001fec9e = t867;
    *(uint8_t*)0x7fff001fec9d = t868;
    *(uint8_t*)0x7fff001fec9c = t869;
    *(uint8_t*)0x7fff001fec9b = t870;
    *(uint8_t*)0x7fff001fec9a = t871;
    *(uint8_t*)0x7fff001fec99 = t872;
    *(uint64_t*)0x7fff001fec98 = v10160;

    // 0x1420e0931: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10175;

    // 0x1420e0939: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t873;
    *(uint8_t*)0x7fff001fed7e = t874;
    *(uint8_t*)0x7fff001fed7d = t875;
    *(uint8_t*)0x7fff001fed7c = t876;
    *(uint8_t*)0x7fff001fed7b = t877;
    *(uint8_t*)0x7fff001fed7a = t878;
    *(uint8_t*)0x7fff001fed79 = t879;
    *(uint64_t*)0x7fff001fed78 = v10188;

    // 0x1420e0944: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v10201;

    // 0x1420e094f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t880;
    *(uint8_t*)0x7fff001fecb6 = t881;
    *(uint8_t*)0x7fff001fecb5 = t882;
    *(uint8_t*)0x7fff001fecb4 = t883;
    *(uint8_t*)0x7fff001fecb3 = t884;
    *(uint8_t*)0x7fff001fecb2 = t885;
    *(uint8_t*)0x7fff001fecb1 = t886;
    *(uint64_t*)0x7fff001fecb0 = v10214;

    // 0x1420e095d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t887;
    *(uint8_t*)0x7fff001fecae = t888;
    *(uint8_t*)0x7fff001fecad = t889;
    *(uint8_t*)0x7fff001fecac = t890;
    *(uint8_t*)0x7fff001fecab = t891;
    *(uint8_t*)0x7fff001fecaa = t892;
    *(uint8_t*)0x7fff001feca9 = t893;
    *(uint64_t*)0x7fff001feca8 = v10227;

    // 0x1420e0972: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t894;
    *(uint8_t*)0x7fff001feda6 = t895;
    *(uint8_t*)0x7fff001feda5 = t896;
    *(uint8_t*)0x7fff001feda4 = t897;
    *(uint8_t*)0x7fff001feda3 = t898;
    *(uint8_t*)0x7fff001feda2 = t899;
    *(uint8_t*)0x7fff001feda1 = t900;
    *(uint64_t*)0x7fff001feda0 = v10242;

    // 0x1420e0980: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10255;

    // 0x1420e098b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t901;
    *(uint8_t*)0x7fff001feca6 = t902;
    *(uint8_t*)0x7fff001feca5 = t903;
    *(uint8_t*)0x7fff001feca4 = t904;
    *(uint8_t*)0x7fff001feca3 = t905;
    *(uint8_t*)0x7fff001feca2 = t906;
    *(uint8_t*)0x7fff001feca1 = t907;
    *(uint64_t*)0x7fff001feca0 = v10268;

    // 0x1420e0999: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t908;
    *(uint8_t*)0x7fff001fed9e = t909;
    *(uint8_t*)0x7fff001fed9d = t910;
    *(uint8_t*)0x7fff001fed9c = t911;
    *(uint8_t*)0x7fff001fed9b = t912;
    *(uint8_t*)0x7fff001fed9a = t913;
    *(uint8_t*)0x7fff001fed99 = t914;
    *(uint64_t*)0x7fff001fed98 = v10281;

    // 0x1420e09a7: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t915;
    *(uint8_t*)0x7fff001fecd6 = t916;
    *(uint8_t*)0x7fff001fecd5 = t917;
    *(uint8_t*)0x7fff001fecd4 = t918;
    *(uint8_t*)0x7fff001fecd3 = t919;
    *(uint8_t*)0x7fff001fecd2 = t920;
    *(uint8_t*)0x7fff001fecd1 = t921;
    *(uint64_t*)0x7fff001fecd0 = v10294;

    // 0x1420e09b5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t922;
    *(uint8_t*)0x7fff001fed76 = t923;
    *(uint8_t*)0x7fff001fed75 = t924;
    *(uint8_t*)0x7fff001fed74 = t925;
    *(uint8_t*)0x7fff001fed73 = t926;
    *(uint8_t*)0x7fff001fed72 = t927;
    *(uint8_t*)0x7fff001fed71 = t928;
    *(uint64_t*)0x7fff001fed70 = v10307;

    // 0x1420e09ca: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fedef = 0x12;
    *(uint8_t*)0x7fff001fedee = 0x2c;
    *(uint8_t*)0x7fff001feded = 0x72;
    *(uint8_t*)0x7fff001fedec = 0xb6;
    *(uint8_t*)0x7fff001fedeb = 0x2f;
    *(uint8_t*)0x7fff001fedea = 0xa7;
    *(uint8_t*)0x7fff001fede9 = 0x2a;
    *(uint64_t*)0x7fff001fede8 = v10322;

    // 0x1420e0a0e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x12;
    *(uint8_t*)0x7fff001fed46 = 0x2c;
    *(uint8_t*)0x7fff001fed45 = 0x72;
    *(uint8_t*)0x7fff001fed44 = 0xb6;
    *(uint8_t*)0x7fff001fed43 = 0x2f;
    *(uint8_t*)0x7fff001fed42 = 0xa7;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v10390;

    // 0x1420e0a4d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x12;
    *(uint8_t*)0x7fff001fed5e = 0x2c;
    *(uint8_t*)0x7fff001fed5d = 0x72;
    *(uint8_t*)0x7fff001fed5c = 0xb6;
    *(uint8_t*)0x7fff001fed5b = 0x2f;
    *(uint8_t*)0x7fff001fed5a = 0xa7;
    *(uint8_t*)0x7fff001fed59 = 0x2a;
    *(uint64_t*)0x7fff001fed58 = v10454;

    // 0x1420e0a8c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x2c;
    *(uint8_t*)0x7fff001fed65 = 0x72;
    *(uint8_t*)0x7fff001fed64 = 0xb6;
    *(uint8_t*)0x7fff001fed63 = 0x2f;
    *(uint8_t*)0x7fff001fed62 = 0xa7;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v10518;

    // 0x1420e0acb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x12;
    *(uint8_t*)0x7fff001fecbe = 0x2c;
    *(uint8_t*)0x7fff001fecbd = 0x72;
    *(uint8_t*)0x7fff001fecbc = 0xb6;
    *(uint8_t*)0x7fff001fecbb = 0x2f;
    *(uint8_t*)0x7fff001fecba = 0xa7;
    *(uint8_t*)0x7fff001fecb9 = 0x2a;
    *(uint64_t*)0x7fff001fecb8 = v10582;

    // 0x1420e0b0a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x12;
    *(uint8_t*)0x7fff001fecce = 0x2c;
    *(uint8_t*)0x7fff001feccd = 0x72;
    *(uint8_t*)0x7fff001feccc = 0xb6;
    *(uint8_t*)0x7fff001feccb = 0x2f;
    *(uint8_t*)0x7fff001fecca = 0xa7;
    *(uint8_t*)0x7fff001fecc9 = 0x2a;
    *(uint64_t*)0x7fff001fecc8 = v10646;

    // 0x1420e0b49: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x12;
    *(uint8_t*)0x7fff001fecc6 = 0x2c;
    *(uint8_t*)0x7fff001fecc5 = 0x72;
    *(uint8_t*)0x7fff001fecc4 = 0xb6;
    *(uint8_t*)0x7fff001fecc3 = 0x2f;
    *(uint8_t*)0x7fff001fecc2 = 0xa7;
    *(uint8_t*)0x7fff001fecc1 = 0x2a;
    *(uint64_t*)0x7fff001fecc0 = v10710;

    // 0x1420e0bae: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf5df649dc5ee6aea;

    // 0x1420e0bc3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x12;
    *(uint8_t*)0x7fff001fecde = 0x2c;
    *(uint8_t*)0x7fff001fecdd = 0x72;
    *(uint8_t*)0x7fff001fecdc = 0xb6;
    *(uint8_t*)0x7fff001fecdb = 0x2f;
    *(uint8_t*)0x7fff001fecda = 0xa7;
    *(uint8_t*)0x7fff001fecd9 = 0x2a;
    *(uint64_t*)0x7fff001fecd8 = v10832;

    // 0x1420e0bda: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10854;

    // 0x1420e0bf2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t929;
    *(uint8_t*)0x7fff001fee0e = t930;
    *(uint8_t*)0x7fff001fee0d = t931;
    *(uint8_t*)0x7fff001fee0c = t932;
    *(uint8_t*)0x7fff001fee0b = t933;
    *(uint8_t*)0x7fff001fee0a = t934;
    *(uint8_t*)0x7fff001fee09 = t935;
    *(uint64_t*)0x7fff001fee08 = v10891;

    // 0x1420e0c00: mov byte ptr [rcx + rax], sil
    *(uint8_t*)0x140328ea0 = t936;
    *(uint8_t*)0x140328ea0 = t936;

    // 0x1420e0c6f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11030;

    // 0x1420e0cc4: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v11103;

    // 0x1420e0cce: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v9190;

    // 0x1420e0d06: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11180;

    // 0x1420e0d7c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v11256;

    // 0x1420e0d83: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11298;

    // 0x1420e0d8a: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v11319;

    // 0x1420e0df3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v11446;

    // 0x1420e0e22: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v11521;

    // 0x1420e0e30: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v11544;

    // 0x1420e0e78: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1420e0f17: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v11798;

    // 0x1420e1049: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1461e430b03b460a;

    // 0x1420e1153: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12444;

    // 0x1420e1161: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12175;

    // 0x1420e11a7: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v12553;

    // 0x1420e11e5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12646;

    // 0x1420e1234: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12725;

    // 0x1420e1246: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t937;
    *(uint8_t*)0x7fff001fee26 = t938;
    *(uint8_t*)0x7fff001fee25 = t939;
    *(uint8_t*)0x7fff001fee24 = t940;
    *(uint8_t*)0x7fff001fee23 = t941;
    *(uint8_t*)0x7fff001fee22 = t942;
    *(uint8_t*)0x7fff001fee21 = t943;
    *(uint64_t*)0x7fff001fee20 = v12754;

    // 0x1420e12b0: add qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t944;
    *(uint8_t*)0x7fff001fee26 = t945;
    *(uint8_t*)0x7fff001fee25 = t946;
    *(uint8_t*)0x7fff001fee24 = t947;
    *(uint8_t*)0x7fff001fee23 = t948;
    *(uint8_t*)0x7fff001fee22 = t949;
    *(uint8_t*)0x7fff001fee21 = t950;
    *(uint64_t*)0x7fff001fee20 = t390;

    // 0x1420e12c1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x25;
    *(uint8_t*)0x7fff001fedce = 0x43;
    *(uint8_t*)0x7fff001fedcd = 0xe7;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0xf9;
    *(uint64_t*)0x7fff001fedc8 = v12911;

    // 0x1420e12c5: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v10240;

    // 0x1420e12dc: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0xbd;
    *(uint64_t*)0x7fff001fedb0 = v12950;

    // 0x1420e12f0: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x26;
    *(uint8_t*)0x7fff001fecfe = 0x2c;
    *(uint8_t*)0x7fff001fecfd = 0x80;
    *(uint8_t*)0x7fff001fecfc = 0x56;
    *(uint8_t*)0x7fff001fecfb = 0xee;
    *(uint8_t*)0x7fff001fecfa = 0xe2;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v12979;

    // 0x1420e12fa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t951;
    *(uint8_t*)0x7fff001fedd6 = t952;
    *(uint8_t*)0x7fff001fedd5 = t953;
    *(uint8_t*)0x7fff001fedd4 = t954;
    *(uint8_t*)0x7fff001fedd3 = t955;
    *(uint8_t*)0x7fff001fedd2 = t956;
    *(uint8_t*)0x7fff001fedd1 = t957;
    *(uint64_t*)0x7fff001fedd0 = v12998;

    // 0x1420e133a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x3e;
    *(uint8_t*)0x7fff001fedfe = 0x25;
    *(uint8_t*)0x7fff001fedfd = 0x4d;
    *(uint8_t*)0x7fff001fedfc = 0xde;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0xb9;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v13085;

    // 0x1420e138c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xb;
    *(uint8_t*)0x7fff001fed0e = 0xa5;
    *(uint8_t*)0x7fff001fed0d = 0xed;
    *(uint8_t*)0x7fff001fed0c = 0xef;
    *(uint8_t*)0x7fff001fed0b = 0xa3;
    *(uint8_t*)0x7fff001fed0a = 0x57;
    *(uint8_t*)0x7fff001fed09 = 0x9c;
    *(uint64_t*)0x7fff001fed08 = v13151;

    // 0x1420e13e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13258;

    // 0x1420e13f1: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t958;
    *(uint8_t*)0x7fff001fedf6 = t959;
    *(uint8_t*)0x7fff001fedf5 = t960;
    *(uint8_t*)0x7fff001fedf4 = t961;
    *(uint8_t*)0x7fff001fedf3 = t962;
    *(uint8_t*)0x7fff001fedf2 = t963;
    *(uint8_t*)0x7fff001fedf1 = t964;
    *(uint64_t*)0x7fff001fedf0 = v13277;

    // 0x1420e140c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x2;
    *(uint8_t*)0x7fff001fed26 = 0xdd;
    *(uint8_t*)0x7fff001fed25 = 0xf0;
    *(uint8_t*)0x7fff001fed24 = 0xf7;
    *(uint8_t*)0x7fff001fed23 = 0xaa;
    *(uint8_t*)0x7fff001fed22 = 0x3;
    *(uint8_t*)0x7fff001fed21 = 0xfc;
    *(uint64_t*)0x7fff001fed20 = v13315;

    // 0x1420e142a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t965;
    *(uint8_t*)0x7fff001fed7e = t966;
    *(uint8_t*)0x7fff001fed7d = t967;
    *(uint8_t*)0x7fff001fed7c = t968;
    *(uint8_t*)0x7fff001fed7b = t969;
    *(uint8_t*)0x7fff001fed7a = t970;
    *(uint8_t*)0x7fff001fed79 = t971;
    *(uint64_t*)0x7fff001fed78 = v13346;

    // 0x1420e1448: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0x19;
    *(uint8_t*)0x7fff001fed15 = 0x4a;
    *(uint8_t*)0x7fff001fed14 = 0x16;
    *(uint8_t*)0x7fff001fed13 = 0x1b;
    *(uint8_t*)0x7fff001fed12 = 0xfb;
    *(uint8_t*)0x7fff001fed11 = 0xa6;
    *(uint64_t*)0x7fff001fed10 = v13133;

    // 0x1420e1466: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13428;

    // 0x1420e14b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13514;

    // 0x1420e14c2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t972;
    *(uint8_t*)0x7fff001fed76 = t973;
    *(uint8_t*)0x7fff001fed75 = t974;
    *(uint8_t*)0x7fff001fed74 = t975;
    *(uint8_t*)0x7fff001fed73 = t976;
    *(uint8_t*)0x7fff001fed72 = t977;
    *(uint8_t*)0x7fff001fed71 = t978;
    *(uint64_t*)0x7fff001fed70 = v13545;

    // 0x1420e14f1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13598;

    // 0x1420e150d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t979;
    *(uint8_t*)0x7fff001fee16 = t980;
    *(uint8_t*)0x7fff001fee15 = t981;
    *(uint8_t*)0x7fff001fee14 = t982;
    *(uint8_t*)0x7fff001fee13 = t983;
    *(uint8_t*)0x7fff001fee12 = t984;
    *(uint8_t*)0x7fff001fee11 = t985;
    *(uint64_t*)0x7fff001fee10 = v13629;

    // 0x1420e1520: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t986;
    *(uint8_t*)0x7fff001fee0e = t987;
    *(uint8_t*)0x7fff001fee0d = t988;
    *(uint8_t*)0x7fff001fee0c = t989;
    *(uint8_t*)0x7fff001fee0b = t990;
    *(uint8_t*)0x7fff001fee0a = t991;
    *(uint8_t*)0x7fff001fee09 = t992;
    *(uint64_t*)0x7fff001fee08 = v13658;

    // 0x1420e1532: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xf9;
    *(uint8_t*)0x7fff001fee26 = 0xaa;
    *(uint8_t*)0x7fff001fee25 = 0x96;
    *(uint8_t*)0x7fff001fee24 = 0xe9;
    *(uint8_t*)0x7fff001fee23 = 0x6e;
    *(uint8_t*)0x7fff001fee22 = 0x37;
    *(uint8_t*)0x7fff001fee21 = 0x92;
    *(uint64_t*)0x7fff001fee20 = v13675;

    // 0x1420e1544: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v13692;

    // 0x1420e156a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13733;

    // 0x1420e1580: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13762;

    // 0x1420e15bf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13823;

    // 0x1420e15d8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13850;

    // 0x1420e15e2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13865;

    // 0x1420e15f1: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13885;

    // 0x1420e15f8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x6;
    *(uint8_t*)0x7fff001fee2e = 0x55;
    *(uint8_t*)0x7fff001fee2d = 0x69;
    *(uint8_t*)0x7fff001fee2c = 0x16;
    *(uint8_t*)0x7fff001fee2b = 0x91;
    *(uint8_t*)0x7fff001fee2a = 0xc8;
    *(uint8_t*)0x7fff001fee29 = 0x6d;
    *(uint64_t*)0x7fff001fee28 = v13900;

    // 0x1420e160d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13929;

    // 0x1420e1634: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x3e;
    *(uint8_t*)0x7fff001fee46 = 0x25;
    *(uint8_t*)0x7fff001fee45 = 0x4d;
    *(uint8_t*)0x7fff001fee44 = 0xde;
    *(uint8_t*)0x7fff001fee43 = 0x73;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v13969;

    // 0x1420e1638: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13965;

    // 0x1420e1668: mov qword ptr [r12 + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v14041;

    // 0x1420e1685: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v14076;

    // 0x1420e16a2: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t993;
    *(uint8_t*)0x7fff001fee96 = t994;
    *(uint8_t*)0x7fff001fee95 = t995;
    *(uint8_t*)0x7fff001fee94 = t996;
    *(uint8_t*)0x7fff001fee93 = t997;
    *(uint8_t*)0x7fff001fee92 = t998;
    *(uint8_t*)0x7fff001fee91 = t999;
    *(uint64_t*)0x7fff001fee90 = v14111;

    // 0x1420e16bf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1000;
    *(uint8_t*)0x7fff001feece = t1001;
    *(uint8_t*)0x7fff001feecd = t1002;
    *(uint8_t*)0x7fff001feecc = t1003;
    *(uint8_t*)0x7fff001feecb = t1004;
    *(uint8_t*)0x7fff001feeca = t1005;
    *(uint8_t*)0x7fff001feec9 = t1006;
    *(uint64_t*)0x7fff001feec8 = v14146;

    // 0x1420e16f6: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0xd2;
    *(uint8_t*)0x7fff001fef2e = 0x90;
    *(uint8_t*)0x7fff001fef2d = 0x8e;
    *(uint8_t*)0x7fff001fef2c = 0x65;
    *(uint8_t*)0x7fff001fef2b = 0x7a;
    *(uint8_t*)0x7fff001fef2a = 0x73;
    *(uint8_t*)0x7fff001fef29 = 0xeb;
    *(uint64_t*)0x7fff001fef28 = v14217;

    // 0x1420e1723: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14278;

    // 0x1420e1743: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t1007;
    *(uint8_t*)0x7fff001fef3e = t1008;
    *(uint8_t*)0x7fff001fef3d = t1009;
    *(uint8_t*)0x7fff001fef3c = t1010;
    *(uint8_t*)0x7fff001fef3b = t1011;
    *(uint8_t*)0x7fff001fef3a = t1012;
    *(uint8_t*)0x7fff001fef39 = t1013;
    *(uint64_t*)0x7fff001fef38 = v14313;

    // 0x1420e1752: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t1014;
    *(uint8_t*)0x7fff001fef46 = t1015;
    *(uint8_t*)0x7fff001fef45 = t1016;
    *(uint8_t*)0x7fff001fef44 = t1017;
    *(uint8_t*)0x7fff001fef43 = t1018;
    *(uint8_t*)0x7fff001fef42 = t1019;
    *(uint8_t*)0x7fff001fef41 = t1020;
    *(uint64_t*)0x7fff001fef40 = v14332;

    // 0x1420e177b: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1021;
    *(uint8_t*)0x7fff001fef66 = t1022;
    *(uint8_t*)0x7fff001fef65 = t1023;
    *(uint8_t*)0x7fff001fef64 = t1024;
    *(uint8_t*)0x7fff001fef63 = t1025;
    *(uint8_t*)0x7fff001fef62 = t1026;
    *(uint8_t*)0x7fff001fef61 = t1027;
    *(uint64_t*)0x7fff001fef60 = v14385;

    // 0x1420e17af: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1028;
    *(uint8_t*)0x7fff001fef96 = t1029;
    *(uint8_t*)0x7fff001fef95 = t1030;
    *(uint8_t*)0x7fff001fef94 = t1031;
    *(uint8_t*)0x7fff001fef93 = t1032;
    *(uint8_t*)0x7fff001fef92 = t1033;
    *(uint8_t*)0x7fff001fef91 = t1034;
    *(uint64_t*)0x7fff001fef90 = v14447;

    // 0x1420e17cf: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1035;
    *(uint8_t*)0x7fff001fef9e = t1036;
    *(uint8_t*)0x7fff001fef9d = t1037;
    *(uint8_t*)0x7fff001fef9c = t1038;
    *(uint8_t*)0x7fff001fef9b = t1039;
    *(uint8_t*)0x7fff001fef9a = t1040;
    *(uint8_t*)0x7fff001fef99 = t1041;
    *(uint64_t*)0x7fff001fef98 = v14482;

    // 0x1420e17f5: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14541;

    // 0x1420e182f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14606;

    // 0x1420e1879: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14675;

    // 0x1420e1889: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14696;

    // 0x140417959: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x14041795e;

    // 0x140417966: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x14041796a;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t1042;
    *(uint8_t*)0x7fff001feff6 = t1043;
    *(uint8_t*)0x7fff001feff5 = t1044;
    *(uint8_t*)0x7fff001feff4 = t1045;
    *(uint8_t*)0x7fff001feff3 = t1046;
    *(uint8_t*)0x7fff001feff2 = t1047;
    *(uint8_t*)0x7fff001feff1 = t1048;
    *(uint64_t*)0x7fff001feff0 = v14855;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t1049;
    *(uint8_t*)0x7fff001fefee = t1050;
    *(uint8_t*)0x7fff001fefed = t1051;
    *(uint8_t*)0x7fff001fefec = t1052;
    *(uint8_t*)0x7fff001fefeb = t1053;
    *(uint8_t*)0x7fff001fefea = t1054;
    *(uint8_t*)0x7fff001fefe9 = t1055;
    *(uint64_t*)0x7fff001fefe8 = v14831;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t1056;
    *(uint8_t*)0x7fff001fefe6 = t1057;
    *(uint8_t*)0x7fff001fefe5 = t1058;
    *(uint8_t*)0x7fff001fefe4 = t1059;
    *(uint8_t*)0x7fff001fefe3 = t1060;
    *(uint8_t*)0x7fff001fefe2 = t1061;
    *(uint8_t*)0x7fff001fefe1 = t1062;
    *(uint64_t*)0x7fff001fefe0 = v14853;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14829;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1063;
    *(uint8_t*)0x7fff001fefd6 = t1064;
    *(uint8_t*)0x7fff001fefd5 = t1065;
    *(uint8_t*)0x7fff001fefd4 = t1066;
    *(uint8_t*)0x7fff001fefd3 = t1067;
    *(uint8_t*)0x7fff001fefd2 = t1068;
    *(uint8_t*)0x7fff001fefd1 = t1069;
    *(uint64_t*)0x7fff001fefd0 = v14839;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t1070;
    *(uint8_t*)0x7fff001fefce = t1071;
    *(uint8_t*)0x7fff001fefcd = t1072;
    *(uint8_t*)0x7fff001fefcc = t1073;
    *(uint8_t*)0x7fff001fefcb = t1074;
    *(uint8_t*)0x7fff001fefca = t1075;
    *(uint8_t*)0x7fff001fefc9 = t1076;
    *(uint64_t*)0x7fff001fefc8 = v14871;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1077;
    *(uint8_t*)0x7fff001fefc6 = t1078;
    *(uint8_t*)0x7fff001fefc5 = t1079;
    *(uint8_t*)0x7fff001fefc4 = t1080;
    *(uint8_t*)0x7fff001fefc3 = t1081;
    *(uint8_t*)0x7fff001fefc2 = t1082;
    *(uint8_t*)0x7fff001fefc1 = t1083;
    *(uint64_t*)0x7fff001fefc0 = v14861;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t1084;
    *(uint8_t*)0x7fff001fefbe = t1085;
    *(uint8_t*)0x7fff001fefbd = t1086;
    *(uint8_t*)0x7fff001fefbc = t1087;
    *(uint8_t*)0x7fff001fefbb = t1088;
    *(uint8_t*)0x7fff001fefba = t1089;
    *(uint8_t*)0x7fff001fefb9 = t1090;
    *(uint64_t*)0x7fff001fefb8 = v14869;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v14875;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v15092;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x16;
    *(uint8_t*)0x7fff001feec9 = 0x3e;
    *(uint64_t*)0x7fff001feec8 = v15003;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = 0xd2;
    *(uint8_t*)0x7fff001feec6 = 0x90;
    *(uint8_t*)0x7fff001feec5 = 0x8e;
    *(uint8_t*)0x7fff001feec4 = 0x65;
    *(uint8_t*)0x7fff001feec3 = 0x7a;
    *(uint8_t*)0x7fff001feec2 = 0x73;
    *(uint8_t*)0x7fff001feec1 = 0xeb;
    *(uint64_t*)0x7fff001feec0 = v15001;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v15020;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v15254;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v15291;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v15304;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
