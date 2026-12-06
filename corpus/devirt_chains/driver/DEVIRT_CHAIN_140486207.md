# Devirtualized pseudocode — chain driver_140486207

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140486207` |
| seed | `0x58ae3f207c387099` |
| insns_emulated | `4000` |
| expected_insns | `1462` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1358` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1363 |
| raw mem_writes | 6310 |
| stmts after lifting | 7673 |
| constant-only writes before fold | 6520 |
| constant-only writes after fold  | 6520 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 5800 |
| CSE duplicate RHS avoided | 46 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x135a
```

## CSE common sub-expressions

```
    t1 = (v3188 * v3089)
    t2 = zext<?>(v3194)
    t3 = zext<?>(v3212)
    t4 = (v3236 >> 0x1d)
    t5 = (v3102 + v3291)
    t6 = zext<?>(v3331)
    t7 = zext<?>(v3334)
    t8 = zext<?>(v3342)
    t9 = zext<?>(v3352)
   t10 = (v3371 >> 0x1e)
   t11 = zext<?>(v3380)
   t12 = zext<?>(v3383)
   t13 = zext<?>(v3400)
   t14 = (v3190 >> 0x3b)
   t15 = zext<?>(v3502)
   t16 = zext<?>(v3528)
   t17 = (v3543 << 0x1e)
   t18 = (v3474 >> 0x3c)
   t19 = concat(extract<63:8>(v3384), 0x0)
   t20 = concat(extract<63:8>(v3503), 0x0)
   t21 = concat(0x0, extract<7:0>(v3552))
   t22 = (v3353 + v3545)
   t23 = zext<?>(v3691)
   t24 = (v3692 << 0x3c)
   t25 = (v3688 & v3712)
   t26 = (v3714 | v3705)
   t27 = (v4083 * v3050)
   t28 = zext<?>(v5021)
   t29 = (v5089 << 0x1e)
   t30 = (v5022 | v5099)
   t31 = zext<?>(v5142)
   t32 = concat(extract<63:8>(v5216), v3690)
   t33 = zext<?>(v5234)
   t34 = (v5235 << 0x3c)
   t35 = (v5244 & v4894)
   t36 = (v5246 | v5237)
   t37 = (v5262 ^ v5260)
   t38 = (v5266 * v5260)
   t39 = (v5277 >> 0x3c)
   t40 = (v5286 >> 0x20)
   t41 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t42 = (v5295 ^ v5273)
   t43 = (v5302 * v5260)
   t44 = (v5315 ^ v5313)
   t45 = (v5317 * v5313)
   t46 = (v5328 >> 0x3c)
   t47 = (v5337 >> 0x20)
   t48 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t49 = (v5346 ^ v5324)
   t50 = (v5353 * v5313)
   t51 = (v5360 ^ v5309)
   t52 = concat(0x0, ((v5386 == 1) ? 0x1 : 0x0))
   t53 = (v5396 ^ v5394)
   t54 = (v5409 * v5394)
   t55 = (v5420 >> 0x3c)
   t56 = (v5429 >> 0x20)
   t57 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t58 = (v5438 ^ v5416)
   t59 = (v5445 * v5394)
   t60 = zext<?>(v5456)
   t61 = (v5452 ^ v5309)
   t62 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
   t63 = (v5496 ^ v5494)
   t64 = (v5498 * v5494)
   t65 = (v5509 >> 0x3c)
   t66 = (v5518 >> 0x20)
   t67 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
   t68 = (v5527 ^ v5505)
   t69 = (v5534 * v5494)
   t70 = (v5541 ^ v5309)
   t71 = concat(0x0, ((v5560 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v5570)
   t73 = zext<?>(v5578)
   t74 = (v5621 * v5586)
   t75 = (v5613 + v5623)
   t76 = concat(extract<63:8>(v5545), 0x1)
   t77 = (v5974 >> 0x21)
   t78 = (v5972 + v5994)
   t79 = (v5996 & v5998)
   t80 = zext<?>(v6015)
   t81 = zext<?>(v6018)
   t82 = (v6019 << 0x21)
   t83 = (v6000 - v6034)
   t84 = (v6036 + v6027)
   t85 = (v6924 ^ v6922)
   t86 = (v6926 * v6922)
   t87 = (v6937 >> 0x3c)
   t88 = (v6946 >> 0x20)
   t89 = (v6948 >> (zext<64>(extract<7:0>(v6939)) & 0x3f))
   t90 = (v6955 ^ v6933)
   t91 = (v6974 * v6922)
   t92 = (v6981 ^ v5309)
   t93 = (v7011 + v7003)
   t94 = (v7049 ^ v7045)
   t95 = (v7051 * v7045)
   t96 = (v7062 >> 0x3c)
   t97 = (v7071 >> 0x20)
   t98 = (v7073 >> (zext<64>(extract<7:0>(v7064)) & 0x3f))
   t99 = (v7080 ^ v7058)
  t100 = (v7105 * v7045)
  t101 = (v7118 ^ v7116)
  t102 = (v7120 * v7116)
  t103 = (v7131 >> 0x3c)
  t104 = (v7140 >> 0x20)
  t105 = (v7142 >> (zext<64>(extract<7:0>(v7133)) & 0x3f))
  t106 = (v7149 ^ v7127)
  t107 = (v7156 * v7116)
  t108 = (v7163 ^ v7112)
  t109 = (v7176 ^ v7174)
  t110 = (v7180 * v7174)
  t111 = (v7191 >> 0x3c)
  t112 = (v7200 >> 0x20)
  t113 = (v7202 >> (zext<64>(extract<7:0>(v7193)) & 0x3f))
  t114 = (v7216 ^ v7167)
  t115 = (v7209 ^ v7187)
  t116 = (v7225 * v7174)
  t117 = (v7232 ^ v7112)
  t118 = (v7243 ^ v7236)
  t119 = (v7245 | v7218)
  t120 = (v7261 ^ v7259)
  t121 = (v7265 * v7259)
  t122 = (v7276 >> 0x3c)
  t123 = (v7285 >> 0x20)
  t124 = (v7287 >> (zext<64>(extract<7:0>(v7278)) & 0x3f))
  t125 = (v7294 ^ v7272)
  t126 = (v7301 * v7259)
  t127 = (v7308 ^ v7112)
  t128 = (v7319 ^ v7312)
  t129 = (v7321 | v7252)
  t130 = concat(0x0, ((v7370 == 1) ? 0x1 : 0x0))
  t131 = (v7376 ^ v7374)
  t132 = (v7378 * v7374)
  t133 = (v7389 >> 0x3c)
  t134 = (v7398 >> 0x20)
  t135 = (v7400 >> (zext<64>(extract<7:0>(v7391)) & 0x3f))
  t136 = zext<?>(v7431)
  t137 = (v7407 ^ v7385)
  t138 = (v7434 * v7374)
  t139 = (v7441 ^ v7112)
  t140 = (v7480 ^ v7476)
  t141 = (v7482 * v7476)
  t142 = (v7493 >> 0x3c)
  t143 = (v7502 >> 0x20)
  t144 = (v7504 >> (zext<64>(extract<7:0>(v7495)) & 0x3f))
  t145 = (v7518 + v7468)
  t146 = (v7511 ^ v7489)
  t147 = (v7528 * v7476)
  t148 = (v7541 ^ v7539)
  t149 = (v7543 * v7539)
  t150 = (v7554 >> 0x3c)
  t151 = (v7563 >> 0x20)
  t152 = (v7565 >> (zext<64>(extract<7:0>(v7556)) & 0x3f))
  t153 = (v7572 ^ v7550)
  t154 = (v7579 * v7539)
  t155 = (v7586 ^ v7535)
  t156 = (v7599 ^ v7597)
  t157 = (v7603 * v7597)
  t158 = (v7614 >> 0x3c)
  t159 = (v7623 >> 0x20)
  t160 = (v7625 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t161 = (v7639 ^ v7590)
  t162 = (v7632 ^ v7610)
  t163 = (v7648 * v7597)
  t164 = (v7655 ^ v7535)
  t165 = (v7666 ^ v7659)
  t166 = (v7668 | v7641)
  t167 = concat(extract<63:8>(v7659), ((v7704 == 1) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v7659), 0x0)
  t169 = (v7717 ^ v7715)
  t170 = (v7730 * v7715)
  t171 = (v7741 >> 0x3c)
  t172 = (v7750 >> 0x20)
  t173 = (v7752 >> (zext<64>(extract<7:0>(v7743)) & 0x3f))
  t174 = (v7759 ^ v7737)
  t175 = (v7766 * v7715)
  t176 = (v7773 ^ v7535)
  t177 = concat(0x0, ((v7792 == 1) ? 0x1 : 0x0))
  t178 = (v7811 ^ v7809)
  t179 = (v7813 * v7809)
  t180 = (v7824 >> 0x3c)
  t181 = (v7833 >> 0x20)
  t182 = (v7835 >> (zext<64>(extract<7:0>(v7826)) & 0x3f))
  t183 = (v7842 ^ v7820)
  t184 = (v7849 * v7809)
  t185 = (v7856 ^ v7535)
  t186 = (v7912 + v7904)
  t187 = (v8070 - v8064)
  t188 = (v8064 + v8080)
  t189 = (v8139 - v8168)
  t190 = (v8178 + v8170)
  t191 = (v8196 ^ v8192)
  t192 = (v8198 * v8192)
  t193 = (v8209 >> 0x3c)
  t194 = (v8218 >> 0x20)
  t195 = (v8220 >> (zext<64>(extract<7:0>(v8211)) & 0x3f))
  t196 = (v8180 + v8188)
  t197 = (v8244 ^ v8242)
  t198 = (v8246 * v8242)
  t199 = (v8257 >> 0x3c)
  t200 = (v8253 >> 0x20)
  t201 = (v8268 >> (zext<64>(extract<7:0>(v8261)) & 0x3f))
  t202 = zext<?>(v8282)
  t203 = zext<?>(v8290)
  t204 = zext<?>(v8295)
  t205 = zext<?>(v8303)
  t206 = zext<?>(v8308)
  t207 = concat(extract<63:8>(v8316), (extract<7:0>(v8308) ^ 0x9b))
  t208 = concat(extract<63:8>(v8316), ((extract<7:0>(v8308) ^ 0x9b) + 0xd3))
  t209 = zext<?>(v8333)
  t210 = concat(extract<63:8>(v8334), ((extract<7:0>(v8308) ^ 0x9b) + 0xd3))
  t211 = zext<?>(v8345)
  t212 = concat(extract<63:8>(v8346), 0x0)
  t213 = concat(extract<63:8>(v8348), (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) & 0x7))
  t214 = concat(extract<63:8>(v8316), (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3))
  t215 = zext<?>(v8395)
  t216 = concat(extract<63:8>(v8396), (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3))
  t217 = concat(extract<63:8>(v8227), (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v8362), (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v8434)
  t220 = concat(extract<63:8>(v8435), ((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)))
  t221 = zext<?>(v8445)
  t222 = concat(extract<63:8>(v8435), (((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)))
  t223 = concat(extract<63:8>(v8435), ((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)) - (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)))
  t224 = zext<?>(v8464)
  t225 = concat(extract<63:8>(v8435), (((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)) - (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) << 0x3))
  t226 = concat(extract<63:8>(v8446), (((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) & 0x7))
  t227 = concat(extract<63:8>(v8465), (((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)) - (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) & 0x7))
  t228 = concat(extract<63:8>(v8346), (((~(v8497) & ~(v8501)) == 1) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v8316), ((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)))
  t230 = concat(extract<63:8>(v8316), ((v8518 == 1) ? 0x1 : 0x0))
  t231 = concat(extract<63:8>(v8316), (((v8518 == 1) ? 0x1 : 0x0) & (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v8316), ((((v8518 == 1) ? 0x1 : 0x0) & (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) | (((~(v8497) & ~(v8501)) == 1) ? 0x1 : 0x0)))
  t233 = concat(extract<63:8>(v8465), (((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v8396), ((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)))
  t235 = concat(extract<63:8>(v8396), -(((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0))))
  t236 = concat(extract<63:8>(v8396), ((v8567 == 1) ? 0x1 : 0x0))
  t237 = concat(extract<63:8>(v8396), (((v8567 == 1) ? 0x1 : 0x0) & (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)))
  t238 = concat(extract<63:8>(v8396), ((((v8567 == 1) ? 0x1 : 0x0) & (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) | (((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v8316), (((((v8518 == 1) ? 0x1 : 0x0) & (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) | (((~(v8497) & ~(v8501)) == 1) ? 0x1 : 0x0)) - ((((v8567 == 1) ? 0x1 : 0x0) & (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) | (((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0))))
  t240 = concat(extract<63:8>(v8316), ((((((v8518 == 1) ? 0x1 : 0x0) & (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) | (((~(v8497) & ~(v8501)) == 1) ? 0x1 : 0x0)) - ((((v8567 == 1) ? 0x1 : 0x0) & (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) | (((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0))) << 0x6))
  t241 = concat(extract<63:8>(v8435), ((((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)) - (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f))
  t242 = concat(extract<63:8>(v8435), (((((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)) - (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | ((((((v8518 == 1) ? 0x1 : 0x0) & (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) | (((~(v8497) & ~(v8501)) == 1) ? 0x1 : 0x0)) - ((((v8567 == 1) ? 0x1 : 0x0) & (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) | (((~(v8538) & ~(v8542)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t243 = concat(extract<63:8>(v8309), (extract<7:0>(v8308) ^ 0xcb))
  t244 = concat(extract<63:8>(v8309), ((extract<7:0>(v8308) ^ 0xcb) + 0xe4))
  t245 = zext<?>(v8633)
  t246 = zext<?>(v8643)
  t247 = -(v9080)
  t248 = concat(extract<63:8>(v9173), 0x1)
  t249 = zext<?>(v9256)
  t250 = concat(extract<63:8>(v9257), (extract<7:0>(v9254) ^ 0x1))
  t251 = concat(extract<63:8>(v9257), ((extract<7:0>(v9254) ^ 0x1) | 0x1))
  t252 = concat(extract<63:8>(v9257), (((extract<7:0>(v9254) ^ 0x1) | 0x1) | ((v5560 == 0) ? 0x1 : 0x0)))
  t253 = concat(0xffde4827c1b7eb, ((v5486 == 0) ? 0x1 : 0x0))
  t254 = concat(0xffde4827c1b7eb, (((v5486 == 0) ? 0x1 : 0x0) | ((v5386 == 0) ? 0x1 : 0x0)))
  t255 = concat(0xffde4827c1b7eb, ((((v5486 == 0) ? 0x1 : 0x0) | ((v5386 == 0) ? 0x1 : 0x0)) | (((extract<7:0>(v9254) ^ 0x1) | 0x1) | ((v5560 == 0) ? 0x1 : 0x0))))
  t256 = zext<?>(v9296)
  t257 = zext<?>(v9302)
  t258 = zext<?>(v9305)
  t259 = (v9320 * v9313)
  t260 = (v9326 + v9322)
  t261 = (v9328 * v3037)
  t262 = (v9476 * v3050)
  t263 = (v9478 * v9313)
  t264 = (v9482 + v9254)
  t265 = (v9534 * v9313)
  t266 = (v9540 + v9536)
  t267 = (v9574 * v9576)
  t268 = (v9576 - v9582)
  t269 = (v9578 - v9582)
  t270 = (v9667 ^ v9663)
  t271 = (v9669 * v9663)
  t272 = (v9680 >> 0x3c)
  t273 = (v9689 >> 0x20)
  t274 = (v9691 >> (zext<64>(extract<7:0>(v9682)) & 0x3f))
  t275 = (v9698 ^ v9676)
  t276 = (v9705 * v9663)
  t277 = (v9718 ^ v9716)
  t278 = (v9720 * v9716)
  t279 = (v9731 >> 0x3c)
  t280 = (v9727 >> 0x20)
  t281 = (v9742 >> (zext<64>(extract<7:0>(v9735)) & 0x3f))
  t282 = (v9749 ^ v9733)
  t283 = (v9756 * v9716)
  t284 = (v9763 ^ v9712)
  t285 = (v9774 ^ v9767)
  t286 = (v9783 + v9776)
  t287 = (v9793 & v9795)
  t288 = (v9804 + v9785)
  t289 = (v9806 & v9795)
  t290 = (v9785 >> 0x21)
  t291 = zext<?>(v9898)
  t292 = (v9899 << 0x21)
  t293 = (v9907 + v9821)
  t294 = (v9922 + v9914)
  t295 = (v10031 - v10023)
  t296 = (v10041 + v10033)
  t297 = (v10069 + v7860)
  t298 = (v10097 + v10089)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2998)
  t384 = extract<55:48>(v2998)
  t385 = extract<47:40>(v2998)
  t386 = extract<39:32>(v2998)
  t387 = extract<31:24>(v2998)
  t388 = extract<23:16>(v2998)
  t389 = extract<15:8>(v2998)
  t390 = extract<63:56>(v3011)
  t391 = extract<55:48>(v3011)
  t392 = extract<47:40>(v3011)
  t393 = extract<39:32>(v3011)
  t394 = extract<31:24>(v3011)
  t395 = extract<23:16>(v3011)
  t396 = extract<15:8>(v3011)
  t397 = extract<63:56>(v3037)
  t398 = extract<55:48>(v3037)
  t399 = extract<47:40>(v3037)
  t400 = extract<39:32>(v3037)
  t401 = extract<31:24>(v3037)
  t402 = extract<23:16>(v3037)
  t403 = extract<15:8>(v3037)
  t404 = extract<63:56>(v3050)
  t405 = extract<55:48>(v3050)
  t406 = extract<47:40>(v3050)
  t407 = extract<39:32>(v3050)
  t408 = extract<31:24>(v3050)
  t409 = extract<23:16>(v3050)
  t410 = extract<15:8>(v3050)
  t411 = extract<63:56>(v3089)
  t412 = extract<55:48>(v3089)
  t413 = extract<47:40>(v3089)
  t414 = extract<39:32>(v3089)
  t415 = extract<31:24>(v3089)
  t416 = extract<23:16>(v3089)
  t417 = extract<15:8>(v3089)
  t418 = extract<31:0>(v3190)
  t419 = extract<63:56>(v3217)
  t420 = extract<55:48>(v3217)
  t421 = extract<47:40>(v3217)
  t422 = extract<39:32>(v3217)
  t423 = extract<31:24>(v3190)
  t424 = extract<23:16>(v3190)
  t425 = extract<15:8>(v3190)
  t426 = extract<63:56>(v3310)
  t427 = extract<55:48>(v3310)
  t428 = extract<47:40>(v3310)
  t429 = extract<39:32>(v3310)
  t430 = extract<31:24>(v3310)
  t431 = extract<23:16>(v3310)
  t432 = extract<15:8>(v3310)
  t433 = (v3331 & 0x3fffffff)
  t434 = (v3212 & 0x3fffffff)
  t435 = extract<31:0>(v3373)
  t436 = (v3380 & 0x3fffffff)
  t437 = extract<63:56>(v3353)
  t438 = extract<55:48>(v3353)
  t439 = extract<47:40>(v3353)
  t440 = extract<39:32>(v3353)
  t441 = extract<31:24>(v3352)
  t442 = extract<23:16>(v3352)
  t443 = extract<15:8>(v3352)
  t444 = (v3400 & 0x3fffffff)
  t445 = extract<31:24>(v3528)
  t446 = extract<23:16>(v3528)
  t447 = extract<15:8>(v3528)
  t448 = extract<7:0>(v3552)
  t449 = zext<?>(v3690)
  t450 = extract<63:56>(v3692)
  t451 = extract<55:48>(v3692)
  t452 = extract<47:40>(v3692)
  t453 = extract<39:32>(v3692)
  t454 = extract<31:24>(v3691)
  t455 = extract<23:16>(v3691)
  t456 = extract<15:8>(v3691)
  t457 = extract<63:56>(v3721)
  t458 = extract<55:48>(v3721)
  t459 = extract<47:40>(v3721)
  t460 = extract<39:32>(v3721)
  t461 = extract<31:24>(v3721)
  t462 = extract<23:16>(v3721)
  t463 = extract<15:8>(v3721)
  t464 = extract<63:56>(v3741)
  t465 = extract<55:48>(v3741)
  t466 = extract<47:40>(v3741)
  t467 = extract<39:32>(v3741)
  t468 = extract<31:24>(v3741)
  t469 = extract<23:16>(v3741)
  t470 = extract<15:8>(v3741)
  t471 = extract<63:56>(v4085)
  t472 = extract<55:48>(v4085)
  t473 = extract<47:40>(v4085)
  t474 = extract<39:32>(v4085)
  t475 = extract<31:24>(v4085)
  t476 = extract<23:16>(v4085)
  t477 = extract<15:8>(v4085)
  t478 = (v5364 - v5371)
  t479 = extract<63:56>(v5264)
  t480 = extract<55:48>(v5264)
  t481 = extract<47:40>(v5264)
  t482 = extract<39:32>(v5264)
  t483 = extract<31:24>(v5264)
  t484 = extract<23:16>(v5264)
  t485 = extract<15:8>(v5264)
  t486 = (extract<31:0>(v5388) & extract<31:0>(v4085))
  t487 = (v5464 - v5471)
  t488 = (v5545 - v5552)
  t489 = ((v5560 == 0) ? 0x1 : 0x0)
  t490 = (extract<31:0>(v5564) & extract<31:0>(v5488))
  t491 = (v5570 & v5456)
  t492 = extract<63:56>(v5579)
  t493 = extract<55:48>(v5579)
  t494 = extract<47:40>(v5579)
  t495 = extract<39:32>(v5579)
  t496 = extract<31:24>(v5578)
  t497 = extract<23:16>(v5578)
  t498 = extract<15:8>(v5578)
  t499 = extract<63:56>(v5976)
  t500 = extract<55:48>(v5976)
  t501 = extract<47:40>(v5976)
  t502 = extract<39:32>(v5976)
  t503 = extract<31:24>(v5976)
  t504 = extract<23:16>(v5976)
  t505 = extract<15:8>(v5976)
  t506 = (v6000 - v5994)
  t507 = extract<31:0>(v5976)
  t508 = (v6015 + zext<?>(v6009))
  t509 = extract<63:56>(v6985)
  t510 = extract<55:48>(v6985)
  t511 = extract<47:40>(v6985)
  t512 = extract<39:32>(v6985)
  t513 = extract<31:24>(v6985)
  t514 = extract<23:16>(v6985)
  t515 = extract<15:8>(v6985)
  t516 = zext<?>(v3817)
  t517 = extract<63:56>(v7601)
  t518 = extract<55:48>(v7601)
  t519 = extract<47:40>(v7601)
  t520 = extract<39:32>(v7601)
  t521 = extract<31:24>(v7431)
  t522 = extract<23:16>(v7431)
  t523 = extract<15:8>(v7431)
  t524 = (v7777 - v7784)
  t525 = extract<63:56>(v7860)
  t526 = extract<55:48>(v7860)
  t527 = extract<47:40>(v7860)
  t528 = extract<39:32>(v7860)
  t529 = extract<31:24>(v7860)
  t530 = extract<23:16>(v7860)
  t531 = extract<15:8>(v7860)
  t532 = (extract<31:0>(v8205) ^ extract<31:0>(v8227))
  t533 = (0x89cad45d * v8282)
  t534 = (extract<31:0>(v8259) ^ extract<31:0>(v8275))
  t535 = (0x4ddc571d * v8295)
  t536 = (v8303 ^ v8290)
  t537 = extract<31:0>(v8325)
  t538 = extract<63:56>(v8362)
  t539 = extract<55:48>(v8362)
  t540 = extract<47:40>(v8362)
  t541 = extract<39:32>(v8362)
  t542 = extract<31:24>(v8362)
  t543 = extract<23:16>(v8362)
  t544 = extract<15:8>(v8362)
  t545 = extract<31:0>(v8388)
  t546 = -((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) & 0x7))
  t547 = extract<31:0>(v8437)
  t548 = extract<31:0>(v8456)
  t549 = -((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) & 0x7))
  t550 = (((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) & 0x7)
  t551 = ((((((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) - (((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3)) - (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0)) & 0x7) - (((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0)) & 0x7))
  t552 = (-(((((extract<7:0>(v8308) ^ 0x9b) + 0xd3) >> 0x3) + (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0))) & 0x7)
  t553 = extract<31:0>(v8621)
  t554 = extract<31:0>(v8607)
  t555 = extract<63:56>(v8108)
  t556 = extract<55:48>(v8108)
  t557 = extract<47:40>(v8108)
  t558 = extract<39:32>(v8108)
  t559 = extract<31:24>(v8108)
  t560 = extract<23:16>(v8108)
  t561 = extract<15:8>(v8108)
  t562 = extract<63:56>(v9173)
  t563 = extract<55:48>(v9173)
  t564 = extract<47:40>(v9173)
  t565 = extract<39:32>(v9173)
  t566 = extract<31:24>(v9173)
  t567 = extract<23:16>(v9173)
  t568 = extract<15:8>(v9173)
  t569 = extract<31:0>(v9254)
  t570 = extract<31:0>(v9289)
  t571 = ((((v5486 == 0) ? 0x1 : 0x0) | ((v5386 == 0) ? 0x1 : 0x0)) | (((extract<7:0>(v9254) ^ 0x1) | 0x1) | ((v5560 == 0) ? 0x1 : 0x0)))
  t572 = zext<?>(v9301)
  t573 = (v9302 & 0x1)
  t574 = extract<63:56>(v9336)
  t575 = extract<55:48>(v9336)
  t576 = extract<47:40>(v9336)
  t577 = extract<39:32>(v9336)
  t578 = extract<31:24>(v9336)
  t579 = extract<23:16>(v9336)
  t580 = extract<15:8>(v9336)
  t581 = extract<63:56>(v9486)
  t582 = extract<55:48>(v9486)
  t583 = extract<47:40>(v9486)
  t584 = extract<39:32>(v9486)
  t585 = extract<31:24>(v9486)
  t586 = extract<23:16>(v9486)
  t587 = extract<15:8>(v9486)
  t588 = extract<63:56>(v9644)
  t589 = extract<55:48>(v9644)
  t590 = extract<47:40>(v9644)
  t591 = extract<39:32>(v9644)
  t592 = extract<31:24>(v9644)
  t593 = extract<23:16>(v9644)
  t594 = extract<15:8>(v9644)
  t595 = (v9821 - v9797)
  t596 = ((extract<31:0>(v9883) + extract<31:0>(v5976)) + zext<?>(v9892))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fffa6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141519e16: mov rbp, rsp
    rbp = v2770;

    // 0x141519e20: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141519e2b: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141519e33: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141519e76: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141519ea5: mov rdx, rsi
    rdx = v2916;

    // 0x141519ea8: mov r10, rsi
    r10 = v2916;

    // 0x141519ec2: imul rsi, rax
    rsi = v2949;

    // 0x141519ec6: mov r14, rax
    r14 = v2957;

    // 0x141519ee1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141519eed: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141519ef9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141519f08: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141519f17: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141519f44: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141519f53: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x141519f77: mov rax, r10
    rax = v2926;

    // 0x141519f8a: imul rdx, r14
    rdx = v3149;

    // 0x141519fa2: imul rdx, rsi
    rdx = t1;

    // 0x141519fa6: mov esi, edx
    rsi = t2;

    // 0x141519fad: lea edi, [rdx + r13]
    rdi = t3;

    // 0x141519fb1: mov eax, edi
    rax = t3;

    // 0x141519fb3: sub edi, esi
    rdi = t3;

    // 0x141519fb9: mov r8, rdx
    r8 = v3190;

    // 0x141519fbc: shr r8, 0x1d
    r8 = t4;

    // 0x141519fc0: mov rsi, r13
    rsi = v2994;

    // 0x141519ff5: add r9, rcx
    r9 = t5;

    // 0x14151a004: mov esi, edx
    rsi = t6;

    // 0x14151a006: and esi, ecx
    rsi = t7;

    // 0x14151a008: and eax, ecx
    rax = t8;

    // 0x14151a00a: mov r15d, edi
    r15 = t3;

    // 0x14151a00d: and r15d, ecx
    r15 = t9;

    // 0x14151a017: mov r12, rdx
    r12 = v3190;

    // 0x14151a01a: shr r12, 0x1e
    r12 = t10;

    // 0x14151a01e: mov r14d, r12d
    r14 = t11;

    // 0x14151a021: and r14d, ecx
    r14 = t12;

    // 0x14151a024: mov r11, r13
    r11 = v2994;

    // 0x14151a02b: add r12d, r11d
    r12 = t13;

    // 0x14151a045: mov rsi, r13
    rsi = v2994;

    // 0x14151a050: mov rdi, rdx
    rdi = v3190;

    // 0x14151a053: shr rdx, 0x3b
    rdx = t14;

    // 0x14151a059: add r12d, r9d
    r12 = t13;

    // 0x14151a05c: mov eax, r12d
    rax = t13;

    // 0x14151a064: and eax, esi
    rax = t15;

    // 0x14151a066: sub r12d, r8d
    r12 = t13;

    // 0x14151a069: sub r12d, r10d
    r12 = t13;

    // 0x14151a06c: mov ecx, r12d
    rcx = t13;

    // 0x14151a06f: and ecx, esi
    rcx = t16;

    // 0x14151a074: mov rsi, r12
    rsi = v3518;

    // 0x14151a077: shl rsi, 0x1e
    rsi = t17;

    // 0x14151a07b: shr rdi, 0x3c
    rdi = t18;

    // 0x14151a086: seta r14b
    r14 = t19;

    // 0x14151a0a0: seta al
    rax = t20;

    // 0x14151a0bd: add r13b, dil
    r13 = t21;

    // 0x14151a0c0: add r13b, r9b
    r13 = t21;

    // 0x14151a0c3: sub r13b, r10b
    r13 = t21;

    // 0x14151a0c6: lea rcx, [r15 + rsi]
    rcx = t22;

    // 0x14151a0ca: movzx eax, r13b
    rax = t23;

    // 0x14151a0d2: shl rax, 0x3c
    rax = t24;

    // 0x14151a0e0: and rcx, rdx
    rcx = t25;

    // 0x14151a0e3: or rcx, rax
    rcx = t26;

    // 0x14151a0f4: mov rsi, rcx
    rsi = v3721;

    // 0x14151a108: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x14151a10f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2916;

    // 0x14151a123: imul rdx, qword ptr [rbp - 0x40]
    rdx = v3777;

    // 0x14151a128: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x14151a167: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3024;

    // 0x14151a18c: sub rsi, rcx
    rsi = v3883;

    // 0x14151a19f: add rax, rcx
    rax = v3913;

    // 0x14151a1a7: add rax, rdx
    rax = v3921;

    // 0x14151a214: mov rcx, rax
    rcx = v4026;

    // 0x14151a217: mov rsi, rax
    rsi = v4026;

    // 0x14151a22b: mov rax, rdi
    rax = v3943;

    // 0x14151a234: mov r8, rax
    r8 = v4074;

    // 0x14151a237: mov rcx, rdx
    rcx = v4075;

    // 0x14151a244: imul rax, qword ptr [rbp - 0xc8]
    rax = t27;

    // 0x14151a253: mov rdx, rsi
    rdx = v4034;

    // 0x14151a268: mov rax, rdi
    rax = v3943;

    // 0x14151a26e: mov r9, rax
    r9 = v4133;

    // 0x14151a271: mov r10, rdx
    r10 = v4134;

    // 0x14151a278: mov rax, rdi
    rax = v4142;

    // 0x14151a27e: add rax, r9
    rax = v4138;

    // 0x14151a28d: add rax, r8
    rax = v4079;

    // 0x14151a298: mov rsi, rax
    rsi = v4186;

    // 0x14151a29b: mov r10, rax
    r10 = v4186;

    // 0x14151a2b1: mov rax, r10
    rax = v4213;

    // 0x14151a2b8: mov rdi, rax
    rdi = v4257;

    // 0x14151a31a: mov r8, r10
    r8 = v4213;

    // 0x14151a348: mov r14, r10
    r14 = v4213;

    // 0x14151a34f: mov r13, r8
    r13 = v4460;

    // 0x14151a366: mov rax, r10
    rax = v4213;

    // 0x14151a369: mov rbx, r10
    rbx = v4213;

    // 0x14151a37e: mov r10, r8
    r10 = v4460;

    // 0x14151a3ab: or rcx, r13
    rcx = v4680;

    // 0x14151a3b7: mov r13, rbx
    r13 = v4708;

    // 0x14151a3cf: mov rdx, r8
    rdx = v4460;

    // 0x14151a435: or rcx, rax
    rcx = v4887;

    // 0x14151a438: mov rax, rcx
    rax = v4903;

    // 0x14151a44f: mov r9, rax
    r9 = v4921;

    // 0x14151a452: mov r8, rdx
    r8 = v4922;

    // 0x14151a455: mov rax, rcx
    rax = v4903;

    // 0x14151a463: mov r10, rdx
    r10 = v4940;

    // 0x14151a466: mov r11, rax
    r11 = v4939;

    // 0x14151a469: mov rax, rcx
    rax = v4903;

    // 0x14151a473: add rax, r11
    rax = v4946;

    // 0x14151a482: add rax, r9
    rax = v4926;

    // 0x14151a488: mov r10, qword ptr [rbp - 0x50]
    r10 = v3217;

    // 0x14151a48c: sub r10d, eax
    r10 = t3;

    // 0x14151a493: and r10d, ebx
    r10 = t28;

    // 0x14151a496: mov rdi, rax
    rdi = v4985;

    // 0x14151a4ba: add r12d, esi
    r12 = t13;

    // 0x14151a4bd: mov r9d, r12d
    r9 = t13;

    // 0x14151a4c0: shl r12, 0x1e
    r12 = t29;

    // 0x14151a4c4: or r10, r12
    r10 = t30;

    // 0x14151a4d2: and r9d, ebx
    r9 = t31;

    // 0x14151a501: mov rax, qword ptr [rbp - 0x70]
    rax = v3692;

    // 0x14151a505: add al, cl
    rax = t32;

    // 0x14151a507: sub al, r8b
    rax = t32;

    // 0x14151a50a: movzx eax, al
    rax = t33;

    // 0x14151a50d: shl rax, 0x3c
    rax = t34;

    // 0x14151a511: mov rcx, r10
    rcx = v5106;

    // 0x14151a514: and rcx, r13
    rcx = t35;

    // 0x14151a517: or rcx, rax
    rcx = t36;

    // 0x14151a524: mov rsi, rcx
    rsi = v5253;

    // 0x14151a527: mov rax, rcx
    rax = v5253;

    // 0x14151a52a: xor rsi, rdx
    rsi = t37;

    // 0x14151a52d: imul rsi, rdx
    rsi = t38;

    // 0x14151a531: mov rcx, rsi
    rcx = v5273;

    // 0x14151a534: shr rcx, 0x3c
    rcx = t39;

    // 0x14151a538: mov r15, rsi
    r15 = v5273;

    // 0x14151a53b: shr r15, 0x20
    r15 = t40;

    // 0x14151a53f: shr r15, cl
    r15 = t41;

    // 0x14151a542: xor r15, rsi
    r15 = t42;

    // 0x14151a545: imul r15, rdx
    r15 = t43;

    // 0x14151a553: mov rsi, rax
    rsi = v5264;

    // 0x14151a556: xor rsi, rdx
    rsi = t44;

    // 0x14151a559: imul rsi, rdx
    rsi = t45;

    // 0x14151a55d: mov rcx, rsi
    rcx = v5324;

    // 0x14151a560: shr rcx, 0x3c
    rcx = t46;

    // 0x14151a564: mov rdi, rsi
    rdi = v5324;

    // 0x14151a567: shr rdi, 0x20
    rdi = t47;

    // 0x14151a56b: shr rdi, cl
    rdi = t48;

    // 0x14151a56e: xor rdi, rsi
    rdi = t49;

    // 0x14151a571: imul rdi, rdx
    rdi = t50;

    // 0x14151a575: xor rdi, r15
    rdi = t51;

    // 0x14151a587: sete dl
    rdx = t52;

    // 0x14151a598: mov rdi, rax
    rdi = v5264;

    // 0x14151a59f: xor rdi, rsi
    rdi = t53;

    // 0x14151a5a2: imul rdi, rsi
    rdi = t54;

    // 0x14151a5a6: mov rcx, rdi
    rcx = v5416;

    // 0x14151a5a9: shr rcx, 0x3c
    rcx = t55;

    // 0x14151a5ad: mov r8, rdi
    r8 = v5416;

    // 0x14151a5b0: shr r8, 0x20
    r8 = t56;

    // 0x14151a5b4: shr r8, cl
    r8 = t57;

    // 0x14151a5b7: xor r8, rdi
    r8 = t58;

    // 0x14151a5ba: imul r8, rsi
    r8 = t59;

    // 0x14151a5be: and edx, dword ptr [rbp - 0xc0]
    rdx = t60;

    // 0x14151a5c4: xor r8, r15
    r8 = t61;

    // 0x14151a5d6: sete sil
    rsi = t62;

    // 0x14151a5e8: mov r8, rax
    r8 = v5264;

    // 0x14151a5eb: xor r8, rdi
    r8 = t63;

    // 0x14151a5ee: imul r8, rdi
    r8 = t64;

    // 0x14151a5f2: mov rcx, r8
    rcx = v5505;

    // 0x14151a5f5: shr rcx, 0x3c
    rcx = t65;

    // 0x14151a5f9: mov r9, r8
    r9 = v5505;

    // 0x14151a5fc: shr r9, 0x20
    r9 = t66;

    // 0x14151a600: shr r9, cl
    r9 = t67;

    // 0x14151a603: xor r9, r8
    r9 = t68;

    // 0x14151a606: imul r9, rdi
    r9 = t69;

    // 0x14151a60a: xor r9, r15
    r9 = t70;

    // 0x14151a61f: sete cl
    rcx = t71;

    // 0x14151a626: and ecx, esi
    rcx = t72;

    // 0x14151a628: and ecx, edx
    rcx = t73;

    // 0x14151a62a: mov rsi, rcx
    rsi = v5579;

    // 0x14151a631: mov rax, qword ptr [rbp - 0x38]
    rax = v4006;

    // 0x14151a635: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3947;

    // 0x14151a649: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3985;

    // 0x14151a64d: imul rdx, rsi
    rdx = t74;

    // 0x14151a651: add rcx, rdx
    rcx = t75;

    // 0x14151a654: mov r12, qword ptr [rbp - 0x30]
    r12 = v2865;

    // 0x14151a65c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2916;

    // 0x14151a663: sub rdx, rcx
    rdx = v5643;

    // 0x14151a666: mov rsi, rdx
    rsi = v5651;

    // 0x14151a67a: add rax, rcx
    rax = v5671;

    // 0x14151a67d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2835;

    // 0x14151a685: add rax, rdx
    rax = v5679;

    // 0x14151a691: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3943;

    // 0x14151a6ae: mov rax, rdi
    rax = v5714;

    // 0x14151a6c7: mov rdi, rsi
    rdi = v5797;

    // 0x14151a6ce: or r10, rdi
    r10 = v5807;

    // 0x14151a6dc: sete r9b
    r9 = t76;

    // 0x14151a702: or r10, rcx
    r10 = v5893;

    // 0x14151a71a: sub rcx, r10
    rcx = v5923;

    // 0x14151a735: add r9, r10
    r9 = v5907;

    // 0x14151a738: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3011;

    // 0x14151a73c: mov rsi, rdx
    rsi = v5972;

    // 0x14151a73f: shr rsi, 0x21
    rsi = t77;

    // 0x14151a74c: lea r8, [rdx + rcx]
    r8 = t78;

    // 0x14151a75a: and r8, rdx
    r8 = t79;

    // 0x14151a760: mov ecx, esi
    rcx = t80;

    // 0x14151a762: adc ecx, 0
    rcx = t81;

    // 0x14151a765: shl rcx, 0x21
    rcx = t82;

    // 0x14151a770: sub r8, rdx
    r8 = t83;

    // 0x14151a773: add r8, rcx
    r8 = t84;

    // 0x14151a780: mov rsi, rax
    rsi = v5752;

    // 0x14151a783: xor rsi, rdx
    rsi = v6052;

    // 0x14151a78a: mov rcx, rsi
    rcx = v6063;

    // 0x14151a791: mov rdi, rsi
    rdi = v6063;

    // 0x14151a7a8: mov r10, rax
    r10 = v5752;

    // 0x14151a7ab: xor r10, rsi
    r10 = v6099;

    // 0x14151a7b2: mov rcx, r10
    rcx = v6110;

    // 0x14151a7b9: mov r11, r10
    r11 = v6110;

    // 0x14151a7ce: mov rbx, r11
    rbx = v6150;

    // 0x14151a7db: mov rsi, rax
    rsi = v5752;

    // 0x14151a7de: xor rsi, rdx
    rsi = v6156;

    // 0x14151a7e5: mov rcx, rsi
    rcx = v6167;

    // 0x14151a7ec: mov r10, rsi
    r10 = v6167;

    // 0x14151a817: mov r10, rax
    r10 = v5752;

    // 0x14151a81a: xor r10, rdx
    r10 = v6223;

    // 0x14151a821: mov rcx, r10
    rcx = v6234;

    // 0x14151a828: mov r11, r10
    r11 = v6234;

    // 0x14151a875: mov r10, rax
    r10 = v5752;

    // 0x14151a878: xor r10, rsi
    r10 = v6338;

    // 0x14151a87f: mov rcx, r10
    rcx = v6349;

    // 0x14151a886: mov r14, r10
    r14 = v6349;

    // 0x14151a8ad: mov rbx, rsi
    rbx = v6413;

    // 0x14151a8ba: mov rax, qword ptr [rbp - 0x58]
    rax = v2994;

    // 0x14151a8be: mov rdi, rax
    rdi = v6419;

    // 0x14151a8c1: xor rdi, rsi
    rdi = v6417;

    // 0x14151a8c8: mov rcx, rdi
    rcx = v6430;

    // 0x14151a8cf: mov r10, rdi
    r10 = v6430;

    // 0x14151a8f4: mov rdi, rax
    rdi = v6419;

    // 0x14151a8f7: xor rdi, rsi
    rdi = v6488;

    // 0x14151a8fe: mov rcx, rdi
    rcx = v6499;

    // 0x14151a905: mov r11, rdi
    r11 = v6499;

    // 0x14151a90c: shr r11, cl
    r11 = v6514;

    // 0x14151a926: mov r13, rcx
    r13 = v6548;

    // 0x14151a93a: mov rdi, rax
    rdi = v6419;

    // 0x14151a93d: xor rdi, rsi
    rdi = v6568;

    // 0x14151a944: mov rcx, rdi
    rcx = v6579;

    // 0x14151a94b: mov r11, rdi
    r11 = v6579;

    // 0x14151a96c: mov r11, rcx
    r11 = v6628;

    // 0x14151a97a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2807;

    // 0x14151a987: mov rbx, r12
    rbx = v5635;

    // 0x14151a99a: sub rdi, rdx
    rdi = v6685;

    // 0x14151a9a1: mov rcx, r13
    rcx = v6555;

    // 0x14151a9b5: mov r12, rax
    r12 = v6419;

    // 0x14151a9b8: xor r12, r11
    r12 = v6710;

    // 0x14151a9bf: mov rcx, r12
    rcx = v6721;

    // 0x14151a9c6: mov r13, r12
    r13 = v6721;

    // 0x14151a9d9: mov r11, rbx
    r11 = v6665;

    // 0x14151aa04: mov r12, rsi
    r12 = v6805;

    // 0x14151aa15: mov rbx, rax
    rbx = v6419;

    // 0x14151aa18: xor rbx, rsi
    rbx = v6825;

    // 0x14151aa1f: mov rcx, rbx
    rcx = v6836;

    // 0x14151aa26: mov rax, rbx
    rax = v6836;

    // 0x14151aa3e: add rdi, rdx
    rdi = v6648;

    // 0x14151aa41: mov rcx, rax
    rcx = v6876;

    // 0x14151aa44: sub rcx, rdi
    rcx = v6902;

    // 0x14151aa5e: mov r10, qword ptr [rbp - 0x50]
    r10 = v5264;

    // 0x14151aa62: xor r10, rdx
    r10 = t85;

    // 0x14151aa65: imul r10, rdx
    r10 = t86;

    // 0x14151aa69: mov rcx, r10
    rcx = v6933;

    // 0x14151aa6c: shr rcx, 0x3c
    rcx = t87;

    // 0x14151aa70: mov rax, r10
    rax = v6933;

    // 0x14151aa73: shr rax, 0x20
    rax = t88;

    // 0x14151aa77: shr rax, cl
    rax = t89;

    // 0x14151aa7e: add rsi, rdi
    rsi = v6894;

    // 0x14151aa81: xor rax, r10
    rax = t90;

    // 0x14151aa84: imul rax, rdx
    rax = t91;

    // 0x14151aa88: xor rax, r15
    rax = t92;

    // 0x14151aa92: sub rax, rsi
    rax = v6985;

    // 0x14151aa9f: add rdx, rax
    rdx = t93;

    // 0x14151aaa2: mov rax, qword ptr [rbp - 0x20]
    rax = v5579;

    // 0x14151aabb: mov r12, qword ptr [rbp - 0x80]
    r12 = v3011;

    // 0x14151aabf: mov r11, r12
    r11 = v7047;

    // 0x14151aac2: xor r11, r10
    r11 = t94;

    // 0x14151aac5: imul r11, r10
    r11 = t95;

    // 0x14151aac9: mov rcx, r11
    rcx = v7058;

    // 0x14151aacc: shr rcx, 0x3c
    rcx = t96;

    // 0x14151aad0: mov rax, r11
    rax = v7058;

    // 0x14151aad3: shr rax, 0x20
    rax = t97;

    // 0x14151aad7: shr rax, cl
    rax = t98;

    // 0x14151aae4: sub rdi, rsi
    rdi = v7087;

    // 0x14151aae7: sub rdi, rdx
    rdi = v7089;

    // 0x14151aaea: xor rax, r11
    rax = t99;

    // 0x14151aaed: imul rax, r10
    rax = t100;

    // 0x14151aafb: mov rbx, r12
    rbx = v7047;

    // 0x14151aafe: xor rbx, r11
    rbx = t101;

    // 0x14151ab01: imul rbx, r11
    rbx = t102;

    // 0x14151ab05: mov rcx, rbx
    rcx = v7127;

    // 0x14151ab08: shr rcx, 0x3c
    rcx = t103;

    // 0x14151ab0c: mov r10, rbx
    r10 = v7127;

    // 0x14151ab0f: shr r10, 0x20
    r10 = t104;

    // 0x14151ab13: shr r10, cl
    r10 = t105;

    // 0x14151ab16: xor r10, rbx
    r10 = t106;

    // 0x14151ab19: imul r10, r11
    r10 = t107;

    // 0x14151ab1d: xor r10, rax
    r10 = t108;

    // 0x14151ab2a: mov rbx, r12
    rbx = v7047;

    // 0x14151ab2d: mov r15, r12
    r15 = v7047;

    // 0x14151ab30: xor rbx, r11
    rbx = t109;

    // 0x14151ab33: imul rbx, r11
    rbx = t110;

    // 0x14151ab37: mov rcx, rbx
    rcx = v7187;

    // 0x14151ab3a: shr rcx, 0x3c
    rcx = t111;

    // 0x14151ab3e: mov r12, rbx
    r12 = v7187;

    // 0x14151ab41: shr r12, 0x20
    r12 = t112;

    // 0x14151ab45: shr r12, cl
    r12 = t113;

    // 0x14151ab52: xor rcx, r10
    rcx = t114;

    // 0x14151ab55: xor r12, rbx
    r12 = t115;

    // 0x14151ab58: imul r12, r11
    r12 = t116;

    // 0x14151ab5c: xor r12, rax
    r12 = t117;

    // 0x14151ab69: xor r10, r12
    r10 = t118;

    // 0x14151ab6c: or r10, rcx
    r10 = t119;

    // 0x14151ab79: mov rbx, r15
    rbx = v7178;

    // 0x14151ab7c: mov r13, r15
    r13 = v7178;

    // 0x14151ab7f: xor rbx, r11
    rbx = t120;

    // 0x14151ab82: imul rbx, r11
    rbx = t121;

    // 0x14151ab86: mov rcx, rbx
    rcx = v7272;

    // 0x14151ab89: shr rcx, 0x3c
    rcx = t122;

    // 0x14151ab8d: mov r12, rbx
    r12 = v7272;

    // 0x14151ab90: shr r12, 0x20
    r12 = t123;

    // 0x14151ab94: shr r12, cl
    r12 = t124;

    // 0x14151ab97: xor r12, rbx
    r12 = t125;

    // 0x14151ab9a: imul r12, r11
    r12 = t126;

    // 0x14151ab9e: xor r12, rax
    r12 = t127;

    // 0x14151abab: xor rcx, r12
    rcx = t128;

    // 0x14151abae: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x14151abb5: mov r12, qword ptr [rbp - 0x10]
    r12 = v2835;

    // 0x14151abcb: or rcx, r10
    rcx = t129;

    // 0x14151abce: sete r15b
    r15 = t130;

    // 0x14151abdc: mov rbx, r13
    rbx = v7263;

    // 0x14151abdf: xor rbx, r11
    rbx = t131;

    // 0x14151abe2: imul rbx, r11
    rbx = t132;

    // 0x14151abe6: mov rcx, rbx
    rcx = v7385;

    // 0x14151abe9: shr rcx, 0x3c
    rcx = t133;

    // 0x14151abed: mov r10, rbx
    r10 = v7385;

    // 0x14151abf0: shr r10, 0x20
    r10 = t134;

    // 0x14151abf4: shr r10, cl
    r10 = t135;

    // 0x14151ac01: mov r13, qword ptr [rbp - 0x38]
    r13 = v5693;

    // 0x14151ac10: movzx ecx, byte ptr [r8 + rcx]
    rcx = t136;

    // 0x14151ac15: xor r10, rbx
    r10 = t137;

    // 0x14151ac18: imul r10, r11
    r10 = t138;

    // 0x14151ac1c: xor r10, rax
    r10 = t139;

    // 0x14151ac1f: sub r10, rsi
    r10 = v7445;

    // 0x14151ac22: sub r10, rdx
    r10 = v7452;

    // 0x14151ac25: sub r10, rdi
    r10 = v7460;

    // 0x14151ac32: mov rbx, rcx
    rbx = v7432;

    // 0x14151ac35: mov r11, rcx
    r11 = v7432;

    // 0x14151ac38: xor r11, r9
    r11 = t140;

    // 0x14151ac3b: imul r11, r9
    r11 = t141;

    // 0x14151ac3f: mov rcx, r11
    rcx = v7489;

    // 0x14151ac42: shr rcx, 0x3c
    rcx = t142;

    // 0x14151ac46: mov rax, r11
    rax = v7489;

    // 0x14151ac49: shr rax, 0x20
    rax = t143;

    // 0x14151ac4d: shr rax, cl
    rax = t144;

    // 0x14151ac5a: add r8, r10
    r8 = t145;

    // 0x14151ac5d: xor rax, r11
    rax = t146;

    // 0x14151ac60: imul rax, r9
    rax = t147;

    // 0x14151ac6e: mov r11, rbx
    r11 = v7478;

    // 0x14151ac71: xor r11, r10
    r11 = t148;

    // 0x14151ac74: imul r11, r10
    r11 = t149;

    // 0x14151ac78: mov rcx, r11
    rcx = v7550;

    // 0x14151ac7b: shr rcx, 0x3c
    rcx = t150;

    // 0x14151ac7f: mov r9, r11
    r9 = v7550;

    // 0x14151ac82: shr r9, 0x20
    r9 = t151;

    // 0x14151ac86: shr r9, cl
    r9 = t152;

    // 0x14151ac89: xor r9, r11
    r9 = t153;

    // 0x14151ac8c: imul r9, r10
    r9 = t154;

    // 0x14151ac90: xor r9, rax
    r9 = t155;

    // 0x14151ac9d: mov r11, rbx
    r11 = v7478;

    // 0x14151aca0: mov r13, rbx
    r13 = v7478;

    // 0x14151aca3: xor r11, r10
    r11 = t156;

    // 0x14151aca6: imul r11, r10
    r11 = t157;

    // 0x14151acaa: mov rcx, r11
    rcx = v7610;

    // 0x14151acad: shr rcx, 0x3c
    rcx = t158;

    // 0x14151acb1: mov rbx, r11
    rbx = v7610;

    // 0x14151acb4: shr rbx, 0x20
    rbx = t159;

    // 0x14151acb8: shr rbx, cl
    rbx = t160;

    // 0x14151acc5: xor rcx, r9
    rcx = t161;

    // 0x14151acc8: xor rbx, r11
    rbx = t162;

    // 0x14151accb: imul rbx, r10
    rbx = t163;

    // 0x14151accf: xor rbx, rax
    rbx = t164;

    // 0x14151acdc: xor r9, rbx
    r9 = t165;

    // 0x14151acdf: mov r10, r12
    r10 = v7332;

    // 0x14151acf0: or r9, rcx
    r9 = t166;

    // 0x14151acf3: sete bl
    rbx = t167;

    // 0x14151acf6: and bl, r10b
    rbx = t168;

    // 0x14151ad03: mov r10, r13
    r10 = v7601;

    // 0x14151ad0d: xor r10, r9
    r10 = t169;

    // 0x14151ad10: imul r10, r9
    r10 = t170;

    // 0x14151ad14: mov rcx, r10
    rcx = v7737;

    // 0x14151ad17: shr rcx, 0x3c
    rcx = t171;

    // 0x14151ad1b: mov r11, r10
    r11 = v7737;

    // 0x14151ad1e: shr r11, 0x20
    r11 = t172;

    // 0x14151ad22: shr r11, cl
    r11 = t173;

    // 0x14151ad25: xor r11, r10
    r11 = t174;

    // 0x14151ad28: imul r11, r9
    r11 = t175;

    // 0x14151ad2c: xor r11, rax
    r11 = t176;

    // 0x14151ad42: sete r9b
    r9 = t177;

    // 0x14151ad4c: mov r11, r9
    r11 = v7800;

    // 0x14151ad59: mov r10, r13
    r10 = v7601;

    // 0x14151ad5c: xor r10, r9
    r10 = t178;

    // 0x14151ad5f: imul r10, r9
    r10 = t179;

    // 0x14151ad63: mov rcx, r10
    rcx = v7820;

    // 0x14151ad66: shr rcx, 0x3c
    rcx = t180;

    // 0x14151ad6a: mov rbx, r10
    rbx = v7820;

    // 0x14151ad6d: shr rbx, 0x20
    rbx = t181;

    // 0x14151ad71: shr rbx, cl
    rbx = t182;

    // 0x14151ad74: xor rbx, r10
    rbx = t183;

    // 0x14151ad77: imul rbx, r9
    rbx = t184;

    // 0x14151ad7b: xor rbx, rax
    rbx = t185;

    // 0x14151ad82: mov rax, rbx
    rax = v7860;

    // 0x14151ad85: sub rax, rsi
    rax = v7878;

    // 0x14151ad88: sub rax, rdx
    rax = v7880;

    // 0x14151ad8b: sub rax, rdi
    rax = v7888;

    // 0x14151ad8e: sub rax, r8
    rax = v7896;

    // 0x14151ad9b: add rcx, rax
    rcx = t186;

    // 0x14151ad9e: add rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x14151ada5: add rsi, rdx
    rsi = v7922;

    // 0x14151ada8: add rsi, rdi
    rsi = v7930;

    // 0x14151adab: add rsi, r8
    rsi = v7938;

    // 0x14151adc6: add rax, rcx
    rax = v7956;

    // 0x14151ade0: or r15, qword ptr [rbp - 0x30]
    r15 = v7341;

    // 0x14151adeb: or r14, r15
    r14 = v8018;

    // 0x14151adee: or r14, qword ptr [rbp - 0x28]
    r14 = v8043;

    // 0x14151adf2: or r14, qword ptr [rbp - 0x20]
    r14 = v8050;

    // 0x14151adf6: imul r14, qword ptr [rbp - 0x160]
    r14 = v3310;

    // 0x14151adfe: mov rax, qword ptr [rbp - 0x168]
    rax = v3291;

    // 0x14151ae05: add rax, qword ptr [rbp - 0x98]
    rax = v8068;

    // 0x14151ae1d: sub rax, r14
    rax = t187;

    // 0x14151ae24: add r14, r12
    r14 = t188;

    // 0x14151ae27: add r14, rax
    r14 = v8100;

    // 0x14151ae34: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x14151ae64: mov r9, qword ptr [rbp - 0x88]
    r9 = v2998;

    // 0x14151ae6b: sub rcx, r9
    rcx = t189;

    // 0x14151ae78: add r13, rcx
    r13 = t190;

    // 0x14151ae89: mov r10, qword ptr [rbp - 0x50]
    r10 = v5264;

    // 0x14151ae8d: mov rsi, r10
    rsi = v8194;

    // 0x14151ae90: xor rsi, rdx
    rsi = t191;

    // 0x14151ae93: imul rsi, rdx
    rsi = t192;

    // 0x14151ae97: mov rcx, rsi
    rcx = v8205;

    // 0x14151ae9a: shr rcx, 0x3c
    rcx = t193;

    // 0x14151ae9e: mov r8, rsi
    r8 = v8205;

    // 0x14151aea1: shr r8, 0x20
    r8 = t194;

    // 0x14151aea5: shr r8, cl
    r8 = t195;

    // 0x14151aea8: add r13, rax
    r13 = t196;

    // 0x14151aeb5: mov rax, r10
    rax = v8194;

    // 0x14151aeb8: xor rax, rdi
    rax = t197;

    // 0x14151aebb: imul rax, rdi
    rax = t198;

    // 0x14151aebf: mov rcx, rax
    rcx = v8253;

    // 0x14151aec2: mov r10, rax
    r10 = v8253;

    // 0x14151aec5: shr rcx, 0x3c
    rcx = t199;

    // 0x14151aec9: shr rax, 0x20
    rax = t200;

    // 0x14151aecd: shr rax, cl
    rax = t201;

    // 0x14151aed0: xor esi, r8d
    rsi = t202;

    // 0x14151aed3: imul edx, esi
    rdx = t203;

    // 0x14151aed6: xor r10d, eax
    r10 = t204;

    // 0x14151aed9: imul edi, r10d
    rdi = t205;

    // 0x14151aedd: xor edi, edx
    rdi = t206;

    // 0x14151aedf: mov ecx, edi
    rcx = t206;

    // 0x14151aee1: xor cl, 0x9b
    rcx = t207;

    // 0x14151aee4: add cl, 0xd3
    rcx = t208;

    // 0x14151aee7: mov eax, ecx
    rax = t209;

    // 0x14151aee9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4222;

    // 0x14151aeed: or al, dl
    rax = t210;

    // 0x14151aeef: lea esi, [rcx + rdx]
    rsi = t211;

    // 0x14151aef2: mov edx, esi
    rdx = t211;

    // 0x14151aef4: sub sil, al
    rsi = t212;

    // 0x14151aefc: add r9, r13
    r9 = v8168;

    // 0x14151af06: and dl, 7
    rdx = t213;

    // 0x14151af09: shr cl, 3
    rcx = t214;

    // 0x14151af0c: mov eax, ecx
    rax = t215;

    // 0x14151af0e: mov r10, qword ptr [rbp - 0x148]
    r10 = v4257;

    // 0x14151af15: or al, r10b
    rax = t216;

    // 0x14151af1b: seta r8b
    r8 = t217;

    // 0x14151af1f: and sil, 7
    rsi = t212;

    // 0x14151af26: seta r9b
    r9 = t218;

    // 0x14151af2a: lea edx, [rcx + r10]
    rdx = t219;

    // 0x14151af2e: add dl, r8b
    rdx = t220;

    // 0x14151af31: mov r15d, edx
    r15 = t221;

    // 0x14151af34: sub dl, al
    rdx = t222;

    // 0x14151af36: sub dl, r9b
    rdx = t223;

    // 0x14151af39: mov ebx, edx
    rbx = t224;

    // 0x14151af3b: shl dl, 3
    rdx = t225;

    // 0x14151af3e: or dl, sil
    rdx = t225;

    // 0x14151af41: and r15b, 7
    r15 = t226;

    // 0x14151af45: and bl, 7
    rbx = t227;

    // 0x14151af4b: seta sil
    rsi = t228;

    // 0x14151af4f: add cl, r8b
    rcx = t229;

    // 0x14151af55: sete cl
    rcx = t230;

    // 0x14151af58: and cl, r8b
    rcx = t231;

    // 0x14151af5b: or cl, sil
    rcx = t232;

    // 0x14151af61: seta bl
    rbx = t233;

    // 0x14151af64: add al, r9b
    rax = t234;

    // 0x14151af67: neg al
    rax = t235;

    // 0x14151af6b: sete al
    rax = t236;

    // 0x14151af6e: and al, r9b
    rax = t237;

    // 0x14151af71: or al, bl
    rax = t238;

    // 0x14151af73: sub cl, al
    rcx = t239;

    // 0x14151af75: shl cl, 6
    rcx = t240;

    // 0x14151af78: and dl, 0x3f
    rdx = t241;

    // 0x14151af7b: or dl, cl
    rdx = t242;

    // 0x14151af7d: xor dil, 0xcb
    rdi = t243;

    // 0x14151af81: add dil, 0xe4
    rdi = t244;

    // 0x14151af85: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4213;

    // 0x14151af8c: mov rax, rsi
    rax = v8629;

    // 0x14151af8f: mov ecx, edi
    rcx = t245;

    // 0x14151af94: mov ecx, edx
    rcx = t246;

    // 0x14151af9b: mov rdx, rsi
    rdx = v8629;

    // 0x14151afac: mov rcx, rax
    rcx = v8646;

    // 0x14151afc9: mov rdi, rax
    rdi = v8646;

    // 0x14151afdb: mov r11, qword ptr [rbp - 0x140]
    r11 = v4525;

    // 0x14151b008: or r8, rdi
    r8 = v8829;

    // 0x14151b00b: mov rdi, rax
    rdi = v8646;

    // 0x14151b072: or rcx, rax
    rcx = v8990;

    // 0x14151b08a: mov rdx, rax
    rdx = v9022;

    // 0x14151b091: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4034;

    // 0x14151b09e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4113;

    // 0x14151b0af: add rcx, rdx
    rcx = v9026;

    // 0x14151b0b2: mov rax, rcx
    rax = v9064;

    // 0x14151b0c3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8362;

    // 0x14151b0ca: sub rax, rdx
    rax = t247;

    // 0x14151b0cd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6805;

    // 0x14151b0d5: sub rcx, rdx
    rcx = t247;

    // 0x14151b0d8: add rdx, rax
    rdx = v9080;

    // 0x14151b0db: sub rcx, rax
    rcx = v9096;

    // 0x14151b0de: add rax, r13
    rax = v8358;

    // 0x14151b0e1: mov r15, qword ptr [rbp - 0x20]
    r15 = v7023;

    // 0x14151b0e9: add rdx, rcx
    rdx = v9104;

    // 0x14151b0ec: add rax, rcx
    rax = v9130;

    // 0x14151b0ef: mov r13, qword ptr [rbp - 0xe8]
    r13 = v7807;

    // 0x14151b0f6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8025;

    // 0x14151b0fd: or r10, r13
    r10 = v9150;

    // 0x14151b107: add rax, rdx
    rax = v9134;

    // 0x14151b10a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6781;

    // 0x14151b11f: mov r11, qword ptr [rbp - 0x180]
    r11 = v2673;

    // 0x14151b126: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7979;

    // 0x14151b135: setne al
    rax = t248;

    // 0x14151b13b: or al, cl
    rax = t248;

    // 0x14151b13d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8005;

    // 0x14151b146: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4085;

    // 0x14151b14d: mov eax, r8d
    rax = t249;

    // 0x14151b150: xor al, 1
    rax = t250;

    // 0x14151b152: or al, cl
    rax = t251;

    // 0x14151b154: or al, byte ptr [rbp - 2]
    rax = t252;

    // 0x14151b157: mov cl, byte ptr [rbp - 0x68]
    rcx = t253;

    // 0x14151b15a: or cl, byte ptr [rbp - 0x70]
    rcx = t254;

    // 0x14151b15d: or cl, al
    rcx = t255;

    // 0x14151b15f: mov eax, ecx
    rax = t256;

    // 0x14151b164: movzx eax, al
    rax = t257;

    // 0x14151b167: and eax, ecx
    rax = t258;

    // 0x14151b169: or rax, r10
    rax = v9306;

    // 0x14151b176: imul rcx, rax
    rcx = t259;

    // 0x14151b184: add rdx, rcx
    rdx = t260;

    // 0x14151b187: imul rdx, qword ptr [rbp - 0x188]
    rdx = t261;

    // 0x14151b196: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5907;

    // 0x14151b19d: sub r12, rcx
    r12 = v8161;

    // 0x14151b1a0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6667;

    // 0x14151b1a8: add r12, rcx
    r12 = v9351;

    // 0x14151b1b5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4213;

    // 0x14151b1c0: sub rdx, r12
    rdx = v9377;

    // 0x14151b1c3: mov r14, rsi
    r14 = v9090;

    // 0x14151b1ca: sub rcx, r12
    rcx = v9379;

    // 0x14151b1cd: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2878;

    // 0x14151b1d4: sub rdi, r12
    rdi = v9405;

    // 0x14151b1db: sub rcx, rdx
    rcx = v9397;

    // 0x14151b1de: sub rdi, rdx
    rdi = v9407;

    // 0x14151b1e5: add rsi, rcx
    rsi = v9433;

    // 0x14151b1e8: sub rdi, rcx
    rdi = v9425;

    // 0x14151b1ef: add rdi, rsi
    rdi = v9437;

    // 0x14151b203: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t262;

    // 0x14151b20b: imul rcx, rax
    rcx = t263;

    // 0x14151b20f: add rcx, r8
    rcx = t264;

    // 0x14151b22f: add rcx, r9
    rcx = v9035;

    // 0x14151b243: imul rcx, rax
    rcx = t265;

    // 0x14151b251: add rax, rcx
    rax = t266;

    // 0x14151b263: mov rax, r14
    rax = v9391;

    // 0x14151b266: or rax, rbx
    rax = v9361;

    // 0x14151b273: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3721;

    // 0x14151b27a: imul rcx, rdx
    rcx = t267;

    // 0x14151b27e: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3089;

    // 0x14151b285: sub rdx, rsi
    rdx = t268;

    // 0x14151b28c: sub rcx, rsi
    rcx = t269;

    // 0x14151b28f: sub rcx, rdx
    rcx = v9596;

    // 0x14151b296: add rcx, rdx
    rcx = v9592;

    // 0x14151b299: add rsi, rcx
    rsi = v9582;

    // 0x14151b2a3: add rcx, rsi
    rcx = v9624;

    // 0x14151b2b7: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7601;

    // 0x14151b2be: mov rdx, rdi
    rdx = v9665;

    // 0x14151b2c1: xor rdx, rax
    rdx = t270;

    // 0x14151b2c4: imul rdx, rax
    rdx = t271;

    // 0x14151b2c8: mov rcx, rdx
    rcx = v9676;

    // 0x14151b2cb: shr rcx, 0x3c
    rcx = t272;

    // 0x14151b2cf: mov rsi, rdx
    rsi = v9676;

    // 0x14151b2d2: shr rsi, 0x20
    rsi = t273;

    // 0x14151b2d6: shr rsi, cl
    rsi = t274;

    // 0x14151b2d9: xor rsi, rdx
    rsi = t275;

    // 0x14151b2dc: imul rsi, rax
    rsi = t276;

    // 0x14151b2ea: mov rdx, rdi
    rdx = v9665;

    // 0x14151b2ed: xor rdx, rax
    rdx = t277;

    // 0x14151b2f0: imul rdx, rax
    rdx = t278;

    // 0x14151b2f4: mov rcx, rdx
    rcx = v9727;

    // 0x14151b2f7: mov rdi, rdx
    rdi = v9727;

    // 0x14151b2fa: shr rcx, 0x3c
    rcx = t279;

    // 0x14151b2fe: shr rdx, 0x20
    rdx = t280;

    // 0x14151b302: shr rdx, cl
    rdx = t281;

    // 0x14151b305: xor rdx, rdi
    rdx = t282;

    // 0x14151b308: imul rdx, rax
    rdx = t283;

    // 0x14151b30c: xor rdx, rsi
    rdx = t284;

    // 0x14151b319: xor rcx, rdx
    rcx = t285;

    // 0x14151b326: add rax, rcx
    rax = t286;

    // 0x14151b329: mov rsi, rax
    rsi = v9785;

    // 0x14151b336: and rsi, rdx
    rsi = t287;

    // 0x14151b339: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3011;

    // 0x14151b33d: add rcx, rax
    rcx = t288;

    // 0x14151b340: and rcx, rdx
    rcx = t289;

    // 0x14151b343: mov r10, rcx
    r10 = v9814;

    // 0x14151b36c: add rcx, rdi
    rcx = v9835;

    // 0x14151b373: sub rdi, rcx
    rdi = v9831;

    // 0x14151b380: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2792;

    // 0x14151b38a: add r8, rdi
    r8 = v9861;

    // 0x14151b38d: mov r12, qword ptr [rbp - 0x30]
    r12 = v7341;

    // 0x14151b395: shr rax, 0x21
    rax = t290;

    // 0x14151b39c: adc eax, dword ptr [rbp - 0x78]
    rax = t291;

    // 0x14151b39f: shl rax, 0x21
    rax = t292;

    // 0x14151b3a3: add rax, r10
    rax = t293;

    // 0x14151b3b0: add rsi, rax
    rsi = t294;

    // 0x14151b3b3: sub rdi, r8
    rdi = v9849;

    // 0x14151b3b6: add rsi, rdi
    rsi = v9924;

    // 0x14151b3b9: add rcx, rdx
    rcx = v9825;

    // 0x14151b3bc: add rcx, r8
    rcx = v9879;

    // 0x14151b3c9: add rax, rcx
    rax = v9964;

    // 0x14151b3d0: add rax, rsi
    rax = v9966;

    // 0x14151b3da: mov rax, qword ptr [rbp - 0x60]
    rax = v6294;

    // 0x14151b3de: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6876;

    // 0x14151b3f6: add rcx, rax
    rcx = v9997;

    // 0x14151b3f9: mov rax, qword ptr [rbp - 0x128]
    rax = v6985;

    // 0x14151b400: sub rax, rcx
    rax = t295;

    // 0x14151b40d: add rdx, rax
    rdx = t296;

    // 0x14151b41a: mov r8, qword ptr [rbp - 0x138]
    r8 = v6459;

    // 0x14151b425: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3024;

    // 0x14151b42c: add rax, rsi
    rax = v10059;

    // 0x14151b432: add rsi, qword ptr [rbp - 0x38]
    rsi = t297;

    // 0x14151b43a: sub rsi, rdx
    rsi = v10077;

    // 0x14151b447: add rdi, rsi
    rdi = t298;

    // 0x14151b44d: add rcx, rdx
    rcx = v10107;

    // 0x14151b461: add rdx, rdi
    rdx = v10125;

    // 0x14151b483: add rdx, rcx
    rdx = v10162;

    // 0x14151b48b: sub rcx, rdx
    rcx = v10158;

    // 0x14151b498: add rsi, rcx
    rsi = v10184;

    // 0x14151b49f: sub rcx, rsi
    rcx = v10176;

    // 0x14151b4ac: add rdi, rcx
    rdi = v10206;

    // 0x14151b4b3: sub rcx, rdi
    rcx = v10198;

    // 0x14151b4c0: add r8, rcx
    r8 = v10228;

    // 0x14151b4c7: sub rcx, r8
    rcx = v10220;

    // 0x14151b4d4: add r9, rcx
    r9 = v10250;

    // 0x14151b4df: sub rcx, r9
    rcx = v10242;

    // 0x14151b4ec: add r10, rcx
    r10 = v10272;

    // 0x14151b4f3: add rax, rdx
    rax = v10061;

    // 0x14151b4f6: add rax, rsi
    rax = v10286;

    // 0x14151b4f9: add rax, rdi
    rax = v10294;

    // 0x14151b4fc: add rax, r8
    rax = v10302;

    // 0x14151b4ff: add rax, r9
    rax = v10310;

    // 0x14151b502: add rax, r10
    rax = v10318;

    // 0x14151b516: mov r12, r11
    r12 = v9197;

    // 0x14151b520: pop rbp
    rbp = v2057;

    // 0x14045d578: mov rsp, r12
    rsp = v10352;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8108;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9173;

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
    r9 = v9336;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9457;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9486;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9515;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9550;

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
    rdx = v9644;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045d588: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x14048621e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fffb7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fffc8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141519e15: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141519e24: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xb;
    *(uint8_t*)0x7fff001fed5e = 0x2a;
    *(uint8_t*)0x7fff001fed5d = 0xa8;
    *(uint8_t*)0x7fff001fed5c = 0xa;
    *(uint8_t*)0x7fff001fed5b = 0x5c;
    *(uint8_t*)0x7fff001fed5a = 0xb8;
    *(uint8_t*)0x7fff001fed59 = 0xd6;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141519e54: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa5deec62cf930e80;

    // 0x141519e5b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x141519e6b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb9562534a975698;

    // 0x141519e72: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x141519e7e: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2878;

    // 0x141519e8f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb9562534a975697;

    // 0x141519e95: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141519eab: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x141519ec9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2957;

    // 0x141519ee6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v2998;

    // 0x141519ef5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t390;
    *(uint8_t*)0x7fff001fedb6 = t391;
    *(uint8_t*)0x7fff001fedb5 = t392;
    *(uint8_t*)0x7fff001fedb4 = t393;
    *(uint8_t*)0x7fff001fedb3 = t394;
    *(uint8_t*)0x7fff001fedb2 = t395;
    *(uint8_t*)0x7fff001fedb1 = t396;
    *(uint64_t*)0x7fff001fedb0 = v3011;

    // 0x141519f01: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3024;

    // 0x141519f10: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t397;
    *(uint8_t*)0x7fff001fecae = t398;
    *(uint8_t*)0x7fff001fecad = t399;
    *(uint8_t*)0x7fff001fecac = t400;
    *(uint8_t*)0x7fff001fecab = t401;
    *(uint8_t*)0x7fff001fecaa = t402;
    *(uint8_t*)0x7fff001feca9 = t403;
    *(uint64_t*)0x7fff001feca8 = v3037;

    // 0x141519f1f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t404;
    *(uint8_t*)0x7fff001fed6e = t405;
    *(uint8_t*)0x7fff001fed6d = t406;
    *(uint8_t*)0x7fff001fed6c = t407;
    *(uint8_t*)0x7fff001fed6b = t408;
    *(uint8_t*)0x7fff001fed6a = t409;
    *(uint8_t*)0x7fff001fed69 = t410;
    *(uint64_t*)0x7fff001fed68 = v3050;

    // 0x141519f2e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3063;

    // 0x141519f3d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3076;

    // 0x141519f4c: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t411;
    *(uint8_t*)0x7fff001fec9e = t412;
    *(uint8_t*)0x7fff001fec9d = t413;
    *(uint8_t*)0x7fff001fec9c = t414;
    *(uint8_t*)0x7fff001fec9b = t415;
    *(uint8_t*)0x7fff001fec9a = t416;
    *(uint8_t*)0x7fff001fec99 = t417;
    *(uint64_t*)0x7fff001fec98 = v3089;

    // 0x141519f62: mov qword ptr [rax + rcx], r13
    *(uint64_t*)0x7fff001fed50 = v2994;

    // 0x141519f73: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x21;
    *(uint8_t*)0x7fff001fedee = 0x2f;
    *(uint8_t*)0x7fff001feded = 0x93;
    *(uint8_t*)0x7fff001fedec = 0xef;
    *(uint8_t*)0x7fff001fedeb = 0x93;
    *(uint8_t*)0x7fff001fedea = 0x63;
    *(uint8_t*)0x7fff001fede9 = 0xd6;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x141519f8e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141519fa6: mov esi, edx
    *(bytes<0>*)<sym> = t418;

    // 0x141519fad: lea edi, [rdx + r13]
    *(bytes<0>*)<sym> = t418;

    // 0x141519fb5: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t419;
    *(uint8_t*)0x7fff001fede6 = t420;
    *(uint8_t*)0x7fff001fede5 = t421;
    *(uint8_t*)0x7fff001fede4 = t422;
    *(uint8_t*)0x7fff001fede3 = t423;
    *(uint8_t*)0x7fff001fede2 = t424;
    *(uint8_t*)0x7fff001fede1 = t425;
    *(uint64_t*)0x7fff001fede0 = v3217;

    // 0x141519fda: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x14;
    *(uint8_t*)0x7fff001fecc6 = 0x34;
    *(uint8_t*)0x7fff001fecc5 = 0x95;
    *(uint8_t*)0x7fff001fecc4 = 0x64;
    *(uint8_t*)0x7fff001fecc3 = 0x9;
    *(uint8_t*)0x7fff001fecc2 = 0x5;
    *(uint8_t*)0x7fff001fecc1 = 0x2d;
    *(uint64_t*)0x7fff001fecc0 = v3270;

    // 0x141519fee: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xf6;
    *(uint8_t*)0x7fff001fecce = 0x1b;
    *(uint8_t*)0x7fff001feccd = 0x41;
    *(uint8_t*)0x7fff001feccc = 0x88;
    *(uint8_t*)0x7fff001feccb = 0x30;
    *(uint8_t*)0x7fff001fecca = 0x99;
    *(uint8_t*)0x7fff001fecc9 = 0x96;
    *(uint64_t*)0x7fff001fecc8 = v3291;

    // 0x141519ff8: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t426;
    *(uint8_t*)0x7fff001fecd6 = t427;
    *(uint8_t*)0x7fff001fecd5 = t428;
    *(uint8_t*)0x7fff001fecd4 = t429;
    *(uint8_t*)0x7fff001fecd3 = t430;
    *(uint8_t*)0x7fff001fecd2 = t431;
    *(uint8_t*)0x7fff001fecd1 = t432;
    *(uint64_t*)0x7fff001fecd0 = v3310;

    // 0x14151a004: mov esi, edx
    *(bytes<0>*)<sym> = t418;

    // 0x14151a006: and esi, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x14151a008: and eax, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14151a00d: and r15d, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14151a010: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x14151a01e: mov r14d, r12d
    *(bytes<0>*)<sym> = t435;

    // 0x14151a021: and r14d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x14151a02b: add r12d, r11d
    *(bytes<0>*)<sym> = t435;

    // 0x14151a031: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a03a: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a03d: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t437;
    *(uint8_t*)0x7fff001fedce = t438;
    *(uint8_t*)0x7fff001fedcd = t439;
    *(uint8_t*)0x7fff001fedcc = t440;
    *(uint8_t*)0x7fff001fedcb = t441;
    *(uint8_t*)0x7fff001fedca = t442;
    *(uint8_t*)0x7fff001fedc9 = t443;
    *(uint64_t*)0x7fff001fedc8 = v3353;

    // 0x14151a048: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2994;

    // 0x14151a064: and eax, esi
    *(bytes<0>*)<sym> = t444;

    // 0x14151a06f: and ecx, esi
    *(bytes<0>*)<sym> = t444;

    // 0x14151a071: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t445;
    *(uint8_t*)0x7fff001fee12 = t446;
    *(uint8_t*)0x7fff001fee11 = t447;
    *(uint32_t*)0x7fff001fee10 = v3528;

    // 0x14151a083: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a08d: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a09e: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a0a9: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a0ca: movzx eax, r13b
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x14151a0ce: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t450;
    *(uint8_t*)0x7fff001fedc6 = t451;
    *(uint8_t*)0x7fff001fedc5 = t452;
    *(uint8_t*)0x7fff001fedc4 = t453;
    *(uint8_t*)0x7fff001fedc3 = t454;
    *(uint8_t*)0x7fff001fedc2 = t455;
    *(uint8_t*)0x7fff001fedc1 = t456;
    *(uint64_t*)0x7fff001fedc0 = v3692;

    // 0x14151a0f0: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x7fff001fed57 = t457;
    *(uint8_t*)0x7fff001fed56 = t458;
    *(uint8_t*)0x7fff001fed55 = t459;
    *(uint8_t*)0x7fff001fed54 = t460;
    *(uint8_t*)0x7fff001fed53 = t461;
    *(uint8_t*)0x7fff001fed52 = t462;
    *(uint8_t*)0x7fff001fed51 = t463;
    *(uint64_t*)0x7fff001fed50 = v3721;

    // 0x14151a0f7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t457;
    *(uint8_t*)0x7fff001fecbe = t458;
    *(uint8_t*)0x7fff001fecbd = t459;
    *(uint8_t*)0x7fff001fecbc = t460;
    *(uint8_t*)0x7fff001fecbb = t461;
    *(uint8_t*)0x7fff001fecba = t462;
    *(uint8_t*)0x7fff001fecb9 = t463;
    *(uint64_t*)0x7fff001fecb8 = v3721;

    // 0x14151a13c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed57 = t464;
    *(uint8_t*)0x7fff001fed56 = t465;
    *(uint8_t*)0x7fff001fed55 = t466;
    *(uint8_t*)0x7fff001fed54 = t467;
    *(uint8_t*)0x7fff001fed53 = t468;
    *(uint8_t*)0x7fff001fed52 = t469;
    *(uint8_t*)0x7fff001fed51 = t470;
    *(uint64_t*)0x7fff001fed50 = v3741;

    // 0x14151a1c5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3947;

    // 0x14151a1e3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3985;

    // 0x14151a1f4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4006;

    // 0x14151a21d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4036;

    // 0x14151a224: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3943;

    // 0x14151a24c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t471;
    *(uint8_t*)0x7fff001fed76 = t472;
    *(uint8_t*)0x7fff001fed75 = t473;
    *(uint8_t*)0x7fff001fed74 = t474;
    *(uint8_t*)0x7fff001fed73 = t475;
    *(uint8_t*)0x7fff001fed72 = t476;
    *(uint8_t*)0x7fff001fed71 = t477;
    *(uint64_t*)0x7fff001fed70 = v4085;

    // 0x14151a256: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4034;

    // 0x14151a261: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4113;

    // 0x14151a2a4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4222;

    // 0x14151a2ae: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14151a2bb: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4257;

    // 0x14151a2c7: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a2cc: cmp bl, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14151a2e5: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a2f6: cmp dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a300: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14151a35f: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4525;

    // 0x14151a36c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4213;

    // 0x14151a377: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4584;

    // 0x14151a38a: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a392: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a3ba: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4708;

    // 0x14151a3dd: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a3e8: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a3f9: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a405: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a493: and r10d, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x14151a49f: cmp dword ptr [rbp - 0x68], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a4a9: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a4d2: and r9d, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x14151a4d5: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a4e8: cmp dword ptr [rbp - 0x20], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a4ef: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a50a: movzx eax, al
    *(bytes<0>*)<sym> = t449;

    // 0x14151a584: cmp rdi, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x14151a59b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t479;
    *(uint8_t*)0x7fff001fede6 = t480;
    *(uint8_t*)0x7fff001fede5 = t481;
    *(uint8_t*)0x7fff001fede4 = t482;
    *(uint8_t*)0x7fff001fede3 = t483;
    *(uint8_t*)0x7fff001fede2 = t484;
    *(uint8_t*)0x7fff001fede1 = t485;
    *(uint64_t*)0x7fff001fede0 = v5264;

    // 0x14151a5be: and edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t486;

    // 0x14151a5d3: cmp r8, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x14151a617: cmp r9, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x14151a622: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t489;
    *(uint8_t*)0x7fff001fee2e = t489;

    // 0x14151a626: and ecx, esi
    *(bytes<0>*)<sym> = t490;

    // 0x14151a628: and ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14151a62d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t492;
    *(uint8_t*)0x7fff001fee16 = t493;
    *(uint8_t*)0x7fff001fee15 = t494;
    *(uint8_t*)0x7fff001fee14 = t495;
    *(uint8_t*)0x7fff001fee13 = t496;
    *(uint8_t*)0x7fff001fee12 = t497;
    *(uint8_t*)0x7fff001fee11 = t498;
    *(uint64_t*)0x7fff001fee10 = v5579;

    // 0x14151a688: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5693;

    // 0x14151a6b6: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a6bd: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x14151a6e3: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151a71d: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5907;

    // 0x14151a743: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t499;
    *(uint8_t*)0x7fff001fedbe = t500;
    *(uint8_t*)0x7fff001fedbd = t501;
    *(uint8_t*)0x7fff001fedbc = t502;
    *(uint8_t*)0x7fff001fedbb = t503;
    *(uint8_t*)0x7fff001fedba = t504;
    *(uint8_t*)0x7fff001fedb9 = t505;
    *(uint64_t*)0x7fff001fedb8 = v5976;

    // 0x14151a75d: cmp r8, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x14151a760: mov ecx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x14151a762: adc ecx, 0
    *(bytes<0>*)<sym> = t508;

    // 0x14151a850: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x8f;
    *(uint8_t*)0x7fff001fedd6 = 0x9e;
    *(uint8_t*)0x7fff001fedd5 = 0x3;
    *(uint8_t*)0x7fff001fedd4 = 0xc8;
    *(uint8_t*)0x7fff001fedd3 = 0x6d;
    *(uint8_t*)0x7fff001fedd2 = 0xb0;
    *(uint8_t*)0x7fff001fedd1 = 0x6c;
    *(uint64_t*)0x7fff001fedd0 = v6294;

    // 0x14151a8a6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa3fc0341c690ca3;

    // 0x14151a8dc: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6459;

    // 0x14151a929: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x69;
    *(uint8_t*)0x7fff001fed1e = 0xf0;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xb;
    *(uint8_t*)0x7fff001fed1b = 0xe2;
    *(uint8_t*)0x7fff001fed1a = 0xe6;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6548;

    // 0x14151a96f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xae;
    *(uint8_t*)0x7fff001fed16 = 0x9c;
    *(uint8_t*)0x7fff001fed15 = 0x65;
    *(uint8_t*)0x7fff001fed14 = 0x92;
    *(uint8_t*)0x7fff001fed13 = 0x46;
    *(uint8_t*)0x7fff001fed12 = 0x74;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v6628;

    // 0x14151a98c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6667;

    // 0x14151a9ef: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x85;
    *(uint8_t*)0x7fff001fed26 = 0xed;
    *(uint8_t*)0x7fff001fed25 = 0x48;
    *(uint8_t*)0x7fff001fed24 = 0x14;
    *(uint8_t*)0x7fff001fed23 = 0x96;
    *(uint8_t*)0x7fff001fed22 = 0xd8;
    *(uint8_t*)0x7fff001fed21 = 0x8d;
    *(uint64_t*)0x7fff001fed20 = v6781;

    // 0x14151aa07: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6805;

    // 0x14151aa3a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x6;
    *(uint8_t*)0x7fff001fedde = 0xb;
    *(uint8_t*)0x7fff001feddd = 0xa0;
    *(uint8_t*)0x7fff001feddc = 0x3a;
    *(uint8_t*)0x7fff001feddb = 0x49;
    *(uint8_t*)0x7fff001fedda = 0xaf;
    *(uint8_t*)0x7fff001fedd9 = 0x64;
    *(uint64_t*)0x7fff001fedd8 = v6876;

    // 0x14151aa8b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t509;
    *(uint8_t*)0x7fff001fed0e = t510;
    *(uint8_t*)0x7fff001fed0d = t511;
    *(uint8_t*)0x7fff001fed0c = t512;
    *(uint8_t*)0x7fff001fed0b = t513;
    *(uint8_t*)0x7fff001fed0a = t514;
    *(uint8_t*)0x7fff001fed09 = t515;
    *(uint64_t*)0x7fff001fed08 = v6985;

    // 0x14151aaa9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7023;

    // 0x14151abc0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7341;

    // 0x14151ac05: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5964;

    // 0x14151ac10: movzx ecx, byte ptr [r8 + rcx]
    *(bytes<0>*)<sym> = t516;

    // 0x14151ace9: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7677;

    // 0x14151ad06: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t517;
    *(uint8_t*)0x7fff001fed36 = t518;
    *(uint8_t*)0x7fff001fed35 = t519;
    *(uint8_t*)0x7fff001fed34 = t520;
    *(uint8_t*)0x7fff001fed33 = t521;
    *(uint8_t*)0x7fff001fed32 = t522;
    *(uint8_t*)0x7fff001fed31 = t523;
    *(uint64_t*)0x7fff001fed30 = v7601;

    // 0x14151ad39: cmp r11, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x14151ad7e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t525;
    *(uint8_t*)0x7fff001fedfe = t526;
    *(uint8_t*)0x7fff001fedfd = t527;
    *(uint8_t*)0x7fff001fedfc = t528;
    *(uint8_t*)0x7fff001fedfb = t529;
    *(uint8_t*)0x7fff001fedfa = t530;
    *(uint8_t*)0x7fff001fedf9 = t531;
    *(uint64_t*)0x7fff001fedf8 = v7860;

    // 0x14151adbb: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7807;

    // 0x14151adc9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xde;
    *(uint8_t*)0x7fff001fee25 = 0x48;
    *(uint8_t*)0x7fff001fee24 = 0x27;
    *(uint8_t*)0x7fff001fee23 = 0xc1;
    *(uint8_t*)0x7fff001fee22 = 0xb7;
    *(uint8_t*)0x7fff001fee21 = 0xeb;
    *(uint64_t*)0x7fff001fee20 = v7979;

    // 0x14151add5: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8005;

    // 0x14151ade4: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8025;

    // 0x14151aed0: xor esi, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x14151aed3: imul edx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x14151aed6: xor r10d, eax
    *(bytes<0>*)<sym> = t534;

    // 0x14151aed9: imul edi, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x14151aedd: xor edi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x14151aee7: mov eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x14151aeef: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t537;

    // 0x14151aeff: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t538;
    *(uint8_t*)0x7fff001fedae = t539;
    *(uint8_t*)0x7fff001fedad = t540;
    *(uint8_t*)0x7fff001fedac = t541;
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint64_t*)0x7fff001feda8 = v8362;

    // 0x14151af0c: mov eax, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x14151af18: cmp byte ptr [rbp - 3], dl
    *(bytes<0>*)<sym> = t546;

    // 0x14151af23: cmp sil, dl
    *(bytes<0>*)<sym> = t546;

    // 0x14151af2a: lea edx, [rcx + r10]
    *(bytes<0>*)<sym> = t545;

    // 0x14151af31: mov r15d, edx
    *(bytes<0>*)<sym> = t547;

    // 0x14151af39: mov ebx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x14151af48: cmp r10b, r15b
    *(bytes<0>*)<sym> = t549;

    // 0x14151af52: test cl, 7
    *(bytes<0>*)<sym> = t550;

    // 0x14151af5e: cmp bl, r15b
    *(bytes<0>*)<sym> = t551;

    // 0x14151af69: test al, 7
    *(bytes<0>*)<sym> = t552;

    // 0x14151af8f: mov ecx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x14151af94: mov ecx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x14151afe7: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151aff0: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151b01c: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151b026: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151b037: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151b041: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14151b12a: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0xde;
    *(uint8_t*)0x7fff001fee45 = 0x48;
    *(uint8_t*)0x7fff001fee44 = 0x27;
    *(uint8_t*)0x7fff001fee43 = 0xc1;
    *(uint8_t*)0x7fff001fee42 = 0xb7;
    *(uint8_t*)0x7fff001fee41 = 0xeb;
    *(uint64_t*)0x7fff001fee40 = v9199;

    // 0x14151b12d: mov qword ptr [r11 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t555;
    *(uint8_t*)0x7fff001fee4e = t556;
    *(uint8_t*)0x7fff001fee4d = t557;
    *(uint8_t*)0x7fff001fee4c = t558;
    *(uint8_t*)0x7fff001fee4b = t559;
    *(uint8_t*)0x7fff001fee4a = t560;
    *(uint8_t*)0x7fff001fee49 = t561;
    *(uint64_t*)0x7fff001fee48 = v8108;

    // 0x14151b131: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t562;
    *(uint8_t*)0x7fff001fee76 = t563;
    *(uint8_t*)0x7fff001fee75 = t564;
    *(uint8_t*)0x7fff001fee74 = t565;
    *(uint8_t*)0x7fff001fee73 = t566;
    *(uint8_t*)0x7fff001fee72 = t567;
    *(uint8_t*)0x7fff001fee71 = t568;
    *(uint64_t*)0x7fff001fee70 = v9173;

    // 0x14151b14d: mov eax, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x14151b15f: mov eax, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x14151b164: movzx eax, al
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x14151b167: and eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14151b18f: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t574;
    *(uint8_t*)0x7fff001fef2e = t575;
    *(uint8_t*)0x7fff001fef2d = t576;
    *(uint8_t*)0x7fff001fef2c = t577;
    *(uint8_t*)0x7fff001fef2b = t578;
    *(uint8_t*)0x7fff001fef2a = t579;
    *(uint8_t*)0x7fff001fef29 = t580;
    *(uint64_t*)0x7fff001fef28 = v9336;

    // 0x14151b1f2: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9457;

    // 0x14151b212: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t581;
    *(uint8_t*)0x7fff001fef3e = t582;
    *(uint8_t*)0x7fff001fef3d = t583;
    *(uint8_t*)0x7fff001fef3c = t584;
    *(uint8_t*)0x7fff001fef3b = t585;
    *(uint8_t*)0x7fff001fef3a = t586;
    *(uint8_t*)0x7fff001fef39 = t587;
    *(uint64_t*)0x7fff001fef38 = v9486;

    // 0x14151b232: mov qword ptr [r11 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9515;

    // 0x14151b25c: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9550;

    // 0x14151b2a6: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v9644;

    // 0x14151b399: cmp r10, rsi
    *(bytes<0>*)<sym> = t595;

    // 0x14151b39c: adc eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t596;

    // 0x14151b3d3: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x16;
    *(uint8_t*)0x7fff001fefde = 0xb5;
    *(uint8_t*)0x7fff001fefdd = 0x3c;
    *(uint8_t*)0x7fff001fefdc = 0xf1;
    *(uint8_t*)0x7fff001fefdb = 0x98;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0x6b;
    *(uint64_t*)0x7fff001fefd8 = v9978;

    // 0x14151b464: mov qword ptr [r11 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x3;
    *(uint8_t*)0x7fff001fefe6 = 0x9c;
    *(uint8_t*)0x7fff001fefe5 = 0x90;
    *(uint8_t*)0x7fff001fefe4 = 0xc8;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0x5b;
    *(uint8_t*)0x7fff001fefe1 = 0x1f;
    *(uint64_t*)0x7fff001fefe0 = v10137;

    // 0x14045d57b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14045d580;

    // 0x14045d588: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14045d58c;

    // 0x1358: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
