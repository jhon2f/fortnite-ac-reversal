# Devirtualized pseudocode — chain driver_14041f65d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041f65d` |
| seed | `0xcd94ae5f1d9781a5` |
| insns_emulated | `3847` |
| expected_insns | `1182` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1456` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1100 |
| raw mem_writes | 6489 |
| stmts after lifting | 2467 |
| constant-only writes before fold | 1146 |
| constant-only writes after fold  | 1146 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 569 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1388
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1458
```

## CSE common sub-expressions

```
    t1 = (v2980 & v2978)
    t2 = (v3024 >> 0x28)
    t3 = (v3109 ^ v3107)
    t4 = (v3111 * v2930)
    t5 = (v3146 & v3144)
    t6 = (v3155 & v3144)
    t7 = (v3140 >> 0x21)
    t8 = zext<?>(v3201)
    t9 = (v3202 << 0x21)
   t10 = (v3210 | v3157)
   t11 = (v3226 ^ v3224)
   t12 = (v3228 * v3224)
   t13 = (v3239 >> 0x3c)
   t14 = (v3248 >> 0x20)
   t15 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t16 = (v3257 ^ v3235)
   t17 = (v3273 ^ v3271)
   t18 = (v3275 * v3271)
   t19 = (v3286 >> 0x3c)
   t20 = (v3295 >> 0x20)
   t21 = (v3297 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
   t22 = (v3264 * v3224)
   t23 = (v3304 ^ v3282)
   t24 = (v3315 * v3271)
   t25 = (v3311 ^ v3322)
   t26 = concat(extract<63:8>(v3326), ((v3341 == 1) ? 0x1 : 0x0))
   t27 = (v3347 ^ v3345)
   t28 = (v3349 * v3345)
   t29 = (v3360 >> 0x3c)
   t30 = (v3369 >> 0x20)
   t31 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t32 = (v3378 ^ v3356)
   t33 = (v3385 * v3345)
   t34 = (v3392 ^ v3322)
   t35 = concat(extract<63:8>(v3356), ((v3411 == 1) ? 0x1 : 0x0))
   t36 = (v3217 ^ v3415)
   t37 = (v3417 * v3415)
   t38 = (v3428 >> 0x3c)
   t39 = (v3437 >> 0x20)
   t40 = (v3439 >> (zext<64>(extract<7:0>(v3430)) & 0x3f))
   t41 = (v3446 ^ v3424)
   t42 = (v3453 * v3415)
   t43 = (v3460 ^ v3322)
   t44 = concat(extract<63:8>(v3356), (((v3411 == 1) ? 0x1 : 0x0) & ((v3341 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v3486 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3500)
   t47 = zext<?>(v3510)
   t48 = (v2930 * v3107)
   t49 = (v3522 & v3144)
   t50 = (v3531 & v3144)
   t51 = (v3518 >> 0x21)
   t52 = zext<?>(v3555)
   t53 = (v3556 << 0x21)
   t54 = (v3564 | v3533)
   t55 = (v3580 ^ v3578)
   t56 = (v3582 * v3578)
   t57 = (v3593 >> 0x3c)
   t58 = (v3602 >> 0x20)
   t59 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t60 = (v3611 ^ v3589)
   t61 = (v3627 ^ v3625)
   t62 = (v3629 * v3625)
   t63 = (v3640 >> 0x3c)
   t64 = (v3649 >> 0x20)
   t65 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t66 = (v3618 * v3578)
   t67 = (v3658 ^ v3636)
   t68 = (v3669 * v3625)
   t69 = (v3676 ^ v3665)
   t70 = concat(0x0, ((v3695 == 1) ? 0x1 : 0x0))
   t71 = (v3705 ^ v3703)
   t72 = (v3707 * v3703)
   t73 = (v3718 >> 0x3c)
   t74 = (v3727 >> 0x20)
   t75 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t76 = (v3736 ^ v3714)
   t77 = (v3743 * v3703)
   t78 = (v3750 ^ v3665)
   t79 = concat(extract<63:8>(v3754), ((v3769 == 1) ? 0x1 : 0x0))
   t80 = (v3571 ^ v3777)
   t81 = (v3779 * v3777)
   t82 = (v3790 >> 0x3c)
   t83 = (v3799 >> 0x20)
   t84 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t85 = (v3808 ^ v3786)
   t86 = (v3815 * v3777)
   t87 = (v3822 ^ v3665)
   t88 = zext<?>(v3833)
   t89 = concat(extract<63:8>(v3834), (((v3769 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)))
   t90 = concat(0x0, ((v3851 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v3869)
   t92 = zext<?>(v3872)
   t93 = zext<?>(v3880)
   t94 = (v3908 * v3881)
   t95 = (v3900 + v3910)
   t96 = (v4009 * v3914)
   t97 = (v4027 + v4035)
   t98 = (v4330 * v3914)
   t99 = (v4405 + v4413)
  t100 = (v4660 & v4658)
  t101 = (v4648 & v4658)
  t102 = (v4692 >> 0x22)
  t103 = (v4694 >> 0x21)
  t104 = zext<?>(v4901)
  t105 = (v4650 & v4918)
  t106 = (v4935 << 0x22)
  t107 = (v4943 | v4920)
  t108 = (v4978 - v4950)
  t109 = (v4970 + v4980)
  t110 = (v5009 + v4980)
  t111 = (v5038 + v5030)
  t112 = (v5085 ^ v5083)
  t113 = (v5089 * v5083)
  t114 = (v5100 >> 0x3c)
  t115 = (v5109 >> 0x20)
  t116 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t117 = (v5118 ^ v5096)
  t118 = (v5134 ^ v5132)
  t119 = (v5136 * v5132)
  t120 = (v5147 >> 0x3c)
  t121 = (v5156 >> 0x20)
  t122 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
  t123 = (v5125 * v5083)
  t124 = (v5165 ^ v5143)
  t125 = (v5176 * v5132)
  t126 = (v5172 ^ v5183)
  t127 = (v5196 ^ v5194)
  t128 = (v5200 * v5194)
  t129 = (v5211 >> 0x3c)
  t130 = (v5220 >> 0x20)
  t131 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
  t132 = (v5236 + v5187)
  t133 = (v5229 ^ v5207)
  t134 = (v5246 * v5194)
  t135 = (v5253 ^ v5183)
  t136 = (v5264 ^ v5257)
  t137 = (v5275 ^ v5273)
  t138 = (v5288 * v5273)
  t139 = (v5299 >> 0x3c)
  t140 = (v5308 >> 0x20)
  t141 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t142 = (v5317 ^ v5295)
  t143 = (v5324 * v5273)
  t144 = (v5331 ^ v5183)
  t145 = (v5342 ^ v5335)
  t146 = (v5344 | v5266)
  t147 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t148 = (v5369 ^ v5367)
  t149 = (v5371 * v5367)
  t150 = (v5382 >> 0x3c)
  t151 = (v5391 >> 0x20)
  t152 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
  t153 = (v5400 ^ v5378)
  t154 = (v5407 * v5367)
  t155 = (v5414 ^ v5183)
  t156 = concat(0x0, ((v5433 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5439)
  t158 = (v5464 ^ v5460)
  t159 = (v5466 * v5460)
  t160 = (v5477 >> 0x3c)
  t161 = (v5486 >> 0x20)
  t162 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
  t163 = (v5495 ^ v5473)
  t164 = (v5511 ^ v5509)
  t165 = (v5513 * v5509)
  t166 = (v5524 >> 0x3c)
  t167 = (v5533 >> 0x20)
  t168 = (v5535 >> (zext<64>(extract<7:0>(v5526)) & 0x3f))
  t169 = (v5502 * v5460)
  t170 = (v5542 ^ v5520)
  t171 = (v5553 * v5509)
  t172 = (v5560 ^ v5549)
  t173 = (v5573 ^ v5571)
  t174 = (v5575 * v5571)
  t175 = (v5586 >> 0x3c)
  t176 = (v5595 >> 0x20)
  t177 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t178 = (v5611 ^ v5564)
  t179 = (v5604 ^ v5582)
  t180 = (v5633 * v5571)
  t181 = (v5640 ^ v5549)
  t182 = (v5651 ^ v5644)
  t183 = (v5675 ^ v5673)
  t184 = (v5679 * v5673)
  t185 = (v5690 >> 0x3c)
  t186 = (v5699 >> 0x20)
  t187 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t188 = (v5708 ^ v5686)
  t189 = (v5715 * v5673)
  t190 = (v5722 ^ v5549)
  t191 = (v5733 ^ v5726)
  t192 = (v5238 * v5447)
  t193 = (v5781 - v5753)
  t194 = (v5795 | v5620)
  t195 = (v5797 | v5735)
  t196 = concat(0x0, ((v5816 == 1) ? 0x1 : 0x0))
  t197 = (v5824 ^ v5822)
  t198 = (v5826 * v5822)
  t199 = (v5837 >> 0x3c)
  t200 = (v5846 >> 0x20)
  t201 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
  t202 = (v5855 ^ v5833)
  t203 = (v5880 * v5822)
  t204 = (v5887 ^ v5549)
  t205 = (v5917 - v5909)
  t206 = (v5927 + v5919)
  t207 = (v6221 - v5941)
  t208 = (v5779 - v6237)
  t209 = (v5941 + v6267)
  t210 = (v6451 + v6443)
  t211 = -(v6435)
  t212 = (v6474 + v6482)
  t213 = (v6484 + 0x6dc5a)
  t214 = (v6523 - v6525)
  t215 = (v6280 * v6547)
  t216 = (v6549 - v6539)
  t217 = -(v6602)
  t218 = zext<?>(v6640)
  t219 = concat(extract<63:8>(v6641), (((v3486 == 1) ? 0x1 : 0x0) & v3507))
  t220 = (v6652 & v6650)
  t221 = zext<?>(v6662)
  t222 = (v6654 | v6663)
  t223 = (v6676 * v6547)
  t224 = (v6687 + v6632)
  t225 = (v6282 - v6826)
  t226 = (v6860 - v6826)
  t227 = (v6982 | v5613)
  t228 = (v6993 * v6525)
  t229 = (v6984 | v5653)
  t230 = concat(extract<63:8>(v6999), ((v7004 == 0) ? 0x1 : 0x0))
  t231 = concat(0x0, (0x1 | ((v7004 == 0) ? 0x1 : 0x0)))
  t232 = zext<?>(v7025)
  t233 = (v7026 * v6525)
  t234 = (v7034 * v7032)
  t235 = (v7036 + v6995)
  t236 = (v7048 * v6525)
  t237 = (v7056 + v7050)
  t238 = (v7028 * v6991)
  t239 = (v7077 + v7065)
  t240 = (v7079 + v7073)
  t241 = (v7115 * v7032)
  t242 = (v7117 + v7107)
  t243 = (v7189 & v7201)
  t244 = (v7217 >> 0x21)
  t245 = zext<?>(v7237)
  t246 = zext<?>(v7253)
  t247 = zext<?>(v7277)
  t248 = (v7278 << 0x21)
  t249 = (v7322 - v7293)
  t250 = (v7339 + v7293)
  t251 = zext<?>(v7368)
  t252 = zext<?>(v7376)
  t253 = zext<?>(v7387)
  t254 = zext<?>(v7396)
  t255 = zext<?>(v7401)
  t256 = zext<?>(v7409)
  t257 = zext<?>(v7417)
  t258 = (v7425 >> 0x15)
  t259 = zext<?>(v7434)
  t260 = zext<?>(v7437)
  t261 = zext<?>(v7456)
  t262 = zext<?>(v7459)
  t263 = concat(0x0, (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, (((~(v7493) & ~(v7497)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v7508)
  t266 = zext<?>(v7519)
  t267 = zext<?>(v7528)
  t268 = (v7529 << 0x15)
  t269 = (v7418 | v7539)
  t270 = zext<?>(v7553)
  t271 = zext<?>(v7561)
  t272 = (v7366 >> 0x2a)
  t273 = zext<?>(v7583)
  t274 = zext<?>(v7586)
  t275 = zext<?>(v7601)
  t276 = zext<?>(v7604)
  t277 = concat(0x0, (((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v7629)
  t279 = concat(0x0, ((v7650 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v7654)
  t281 = zext<?>(v7657)
  t282 = zext<?>(v7665)
  t283 = concat(0x0, (((~(v7682) & ~(v7686)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v7690)
  t285 = zext<?>(v7700)
  t286 = zext<?>(v7703)
  t287 = zext<?>(v7712)
  t288 = concat(0x0, ((v7733 == 1) ? 0x1 : 0x0))
  t289 = (v7546 & v7737)
  t290 = zext<?>(v7746)
  t291 = zext<?>(v7749)
  t292 = zext<?>(v7757)
  t293 = zext<?>(v7765)
  t294 = zext<?>(v7776)
  t295 = zext<?>(v7784)
  t296 = zext<?>(v7793)
  t297 = zext<?>(v7802)
  t298 = (v7794 << 0x2a)
  t299 = (v7739 | v7810)
  t300 = (v7833 >> 0x3f)
  t301 = zext<?>(v7842)
  t302 = concat(extract<63:8>(v7843), extract<7:0>(v7835))
  t303 = concat(extract<63:8>(v7852), (extract<7:0>(v7852) ^ extract<7:0>(v7835)))
  t304 = concat(extract<63:8>(v7843), (((~(v7868) & ~(v7872)) == 1) ? 0x1 : 0x0))
  t305 = concat(0x0, (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) | (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0))))
  t307 = concat(extract<63:8>(v7890), ((v7903 == 1) ? 0x1 : 0x0))
  t308 = concat(extract<63:8>(v7890), (((v7903 == 1) ? 0x1 : 0x0) & ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) | (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))))
  t309 = concat(extract<63:8>(v7890), ((((v7903 == 1) ? 0x1 : 0x0) & ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) | (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))) | (((~(v7868) & ~(v7872)) == 1) ? 0x1 : 0x0)))
  t310 = concat(extract<63:8>(v7890), (((((v7903 == 1) ? 0x1 : 0x0) & ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) | (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))) | (((~(v7868) & ~(v7872)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7852) ^ extract<7:0>(v7835))))
  t311 = concat(0x7fff001fec, (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0))
  t312 = concat(0x0, (((v7733 == 1) ? 0x1 : 0x0) & v7505))
  t313 = zext<?>(v7951)
  t314 = concat(extract<63:8>(v7952), ((((~(v7682) & ~(v7686)) == 1) ? 0x1 : 0x0) | (((v7733 == 1) ? 0x1 : 0x0) & v7505)))
  t315 = zext<?>(v7961)
  t316 = zext<?>(v7970)
  t317 = concat(0x0, ((v7984 == 1) ? 0x1 : 0x0))
  t318 = concat(0x0, (((v7984 == 1) ? 0x1 : 0x0) & ((((~(v7682) & ~(v7686)) == 1) ? 0x1 : 0x0) | (((v7733 == 1) ? 0x1 : 0x0) & v7505))))
  t319 = concat(0x0, ((((v7984 == 1) ? 0x1 : 0x0) & ((((~(v7682) & ~(v7686)) == 1) ? 0x1 : 0x0) | (((v7733 == 1) ? 0x1 : 0x0) & v7505))) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)))
  t320 = concat(0x0, (((((v7984 == 1) ? 0x1 : 0x0) & ((((~(v7682) & ~(v7686)) == 1) ? 0x1 : 0x0) | (((v7733 == 1) ? 0x1 : 0x0) & v7505))) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)) ^ (((((v7903 == 1) ? 0x1 : 0x0) & ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) | (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))) | (((~(v7868) & ~(v7872)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7852) ^ extract<7:0>(v7835)))))
  t321 = zext<?>(v8010)
  t322 = (v8011 << 0x3f)
  t323 = ((extract<0:0>((v7817 >> 0x3f)) == 0) ? v7817 : (v7817 & (v7817 - 0x8000000000000000)))
  t324 = (v8021 | v8013)
  t325 = (v8030 - v8032)
  t326 = concat(0x0, (((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)))
  t327 = concat(0x0, ((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)))
  t328 = zext<?>(v8072)
  t329 = concat(0x0, (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661))
  t330 = concat(extract<63:8>(v8084), (extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)))
  t331 = -(v8096)
  t332 = concat(extract<63:8>(v8098), (((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0))
  t333 = concat(extract<63:8>(v8084), ((extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)) & 0x7))
  t334 = zext<?>(v8156)
  t335 = concat(extract<63:8>(v8157), ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) - zext<?>(v8150)))
  t336 = zext<?>(v8167)
  t337 = concat(extract<63:8>(v8168), (extract<7:0>((v8159 * 0x8)) | ((extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)) & 0x7)))
  t338 = concat(extract<63:8>(v8046), (((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0))
  t339 = concat(extract<63:8>(v8168), ((extract<7:0>((v8159 * 0x8)) | ((extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)) & 0x7)) & 0x3f))
  t340 = concat(extract<63:8>(v8046), ((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) << 0x6))
  t341 = concat(extract<63:8>(v8168), (((extract<7:0>((v8159 * 0x8)) | ((extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)) & 0x7)) & 0x3f) - ((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) << 0x6)))
  t342 = zext<?>(v8286)
  t343 = (v8297 + v8287)
  t344 = (v8365 * v8369)
  t345 = (v8375 - v8358)
  t346 = (v8390 + v8398)
  t347 = (v8371 + v8408)
  t348 = (v8457 + v5891)
  t349 = (v8485 + v8477)
  t350 = (v8408 + v8537)
  t351 = (v8023 - v8602)
  t352 = (v8367 * v8747)
  t353 = (v8755 + v8747)
  t354 = (v8749 + v2856)
  t355 = (v8815 + v8807)
  t356 = (v8817 + v6504)
  t357 = extract<63:56>(v2048)
  t358 = extract<55:48>(v2048)
  t359 = extract<47:40>(v2048)
  t360 = extract<39:32>(v2048)
  t361 = extract<31:24>(v2048)
  t362 = extract<23:16>(v2048)
  t363 = extract<15:8>(v2048)
  t364 = extract<63:56>(v2050)
  t365 = extract<55:48>(v2050)
  t366 = extract<47:40>(v2050)
  t367 = extract<39:32>(v2050)
  t368 = extract<31:24>(v2050)
  t369 = extract<23:16>(v2050)
  t370 = extract<15:8>(v2050)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2058)
  t379 = extract<55:48>(v2058)
  t380 = extract<47:40>(v2058)
  t381 = extract<39:32>(v2058)
  t382 = extract<31:24>(v2058)
  t383 = extract<23:16>(v2058)
  t384 = extract<15:8>(v2058)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2057)
  t414 = extract<55:48>(v2057)
  t415 = extract<47:40>(v2057)
  t416 = extract<39:32>(v2057)
  t417 = extract<31:24>(v2057)
  t418 = extract<23:16>(v2057)
  t419 = extract<15:8>(v2057)
  t420 = extract<63:56>(v2403)
  t421 = extract<55:48>(v2403)
  t422 = extract<47:40>(v2403)
  t423 = extract<39:32>(v2403)
  t424 = extract<31:24>(v2403)
  t425 = extract<23:16>(v2403)
  t426 = extract<15:8>(v2403)
  t427 = extract<63:56>(v2059)
  t428 = extract<55:48>(v2059)
  t429 = extract<47:40>(v2059)
  t430 = extract<39:32>(v2059)
  t431 = extract<31:24>(v2059)
  t432 = extract<23:16>(v2059)
  t433 = extract<15:8>(v2059)
  t434 = extract<63:56>(v2049)
  t435 = extract<55:48>(v2049)
  t436 = extract<47:40>(v2049)
  t437 = extract<39:32>(v2049)
  t438 = extract<31:24>(v2049)
  t439 = extract<23:16>(v2049)
  t440 = extract<15:8>(v2049)
  t441 = extract<63:56>(v2792)
  t442 = extract<55:48>(v2792)
  t443 = extract<47:40>(v2792)
  t444 = extract<39:32>(v2792)
  t445 = extract<31:24>(v2792)
  t446 = extract<23:16>(v2792)
  t447 = extract<15:8>(v2792)
  t448 = extract<63:56>(v3107)
  t449 = extract<55:48>(v3107)
  t450 = extract<47:40>(v3107)
  t451 = extract<39:32>(v3107)
  t452 = extract<31:24>(v3107)
  t453 = extract<23:16>(v3107)
  t454 = extract<15:8>(v3107)
  t455 = extract<63:56>(v3111)
  t456 = extract<55:48>(v3111)
  t457 = extract<47:40>(v3111)
  t458 = extract<39:32>(v3111)
  t459 = extract<31:24>(v3111)
  t460 = extract<23:16>(v3111)
  t461 = extract<15:8>(v3111)
  t462 = extract<31:0>(v3164)
  t463 = (v3326 - v3333)
  t464 = (v3396 - v3403)
  t465 = (v3464 - v3478)
  t466 = extract<31:0>(v3490)
  t467 = (((v3411 == 1) ? 0x1 : 0x0) & ((v3341 == 1) ? 0x1 : 0x0))
  t468 = zext<?>(v3499)
  t469 = extract<31:24>(v3500)
  t470 = extract<23:16>(v3500)
  t471 = extract<15:8>(v3500)
  t472 = (v3500 & extract<31:0>(v3490))
  t473 = extract<31:0>(v3540)
  t474 = (v3680 - v3687)
  t475 = ((v3695 == 1) ? 0x1 : 0x0)
  t476 = (v3754 - v3761)
  t477 = ((v3769 == 1) ? 0x1 : 0x0)
  t478 = extract<31:0>(v3771)
  t479 = (v3826 - v3843)
  t480 = (((v3769 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v3868)
  t482 = (v3869 & extract<31:0>(v3855))
  t483 = (v3872 | v3510)
  t484 = extract<63:56>(v3914)
  t485 = extract<55:48>(v3914)
  t486 = extract<47:40>(v3914)
  t487 = extract<39:32>(v3914)
  t488 = extract<31:24>(v3880)
  t489 = extract<23:16>(v3880)
  t490 = extract<15:8>(v3880)
  t491 = (v4685 - v4662)
  t492 = (extract<31:0>(v4696) + zext<?>(v4895))
  t493 = extract<63:56>(v4950)
  t494 = extract<55:48>(v4950)
  t495 = extract<47:40>(v4950)
  t496 = extract<39:32>(v4950)
  t497 = extract<31:24>(v4950)
  t498 = extract<23:16>(v4950)
  t499 = extract<15:8>(v4950)
  t500 = extract<63:56>(v5060)
  t501 = extract<55:48>(v5060)
  t502 = extract<47:40>(v5060)
  t503 = extract<39:32>(v5060)
  t504 = extract<31:24>(v5060)
  t505 = extract<23:16>(v5060)
  t506 = extract<15:8>(v5060)
  t507 = extract<63:56>(v5198)
  t508 = extract<55:48>(v5198)
  t509 = extract<47:40>(v5198)
  t510 = extract<39:32>(v5198)
  t511 = extract<31:24>(v5198)
  t512 = extract<23:16>(v5198)
  t513 = extract<15:8>(v5198)
  t514 = (v5418 - v5425)
  t515 = (extract<31:0>(v5437) & extract<31:0>(v5365))
  t516 = extract<63:56>(v5440)
  t517 = extract<55:48>(v5440)
  t518 = extract<47:40>(v5440)
  t519 = extract<39:32>(v5440)
  t520 = extract<31:24>(v5439)
  t521 = extract<23:16>(v5439)
  t522 = extract<15:8>(v5439)
  t523 = extract<63:56>(v5613)
  t524 = extract<55:48>(v5613)
  t525 = extract<47:40>(v5613)
  t526 = extract<39:32>(v5613)
  t527 = extract<31:24>(v5613)
  t528 = extract<23:16>(v5613)
  t529 = extract<15:8>(v5613)
  t530 = extract<63:56>(v5653)
  t531 = extract<55:48>(v5653)
  t532 = extract<47:40>(v5653)
  t533 = extract<39:32>(v5653)
  t534 = extract<31:24>(v5653)
  t535 = extract<23:16>(v5653)
  t536 = extract<15:8>(v5653)
  t537 = extract<63:56>(v5735)
  t538 = extract<55:48>(v5735)
  t539 = extract<47:40>(v5735)
  t540 = extract<39:32>(v5735)
  t541 = extract<31:24>(v5735)
  t542 = extract<23:16>(v5735)
  t543 = extract<15:8>(v5735)
  t544 = extract<63:56>(v5891)
  t545 = extract<55:48>(v5891)
  t546 = extract<47:40>(v5891)
  t547 = extract<39:32>(v5891)
  t548 = extract<31:24>(v5891)
  t549 = extract<23:16>(v5891)
  t550 = extract<15:8>(v5891)
  t551 = extract<63:56>(v6297)
  t552 = extract<55:48>(v6297)
  t553 = extract<47:40>(v6297)
  t554 = extract<39:32>(v6297)
  t555 = extract<31:24>(v6297)
  t556 = extract<23:16>(v6297)
  t557 = extract<15:8>(v6297)
  t558 = extract<63:56>(v6310)
  t559 = extract<55:48>(v6310)
  t560 = extract<47:40>(v6310)
  t561 = extract<39:32>(v6310)
  t562 = extract<31:24>(v6310)
  t563 = extract<23:16>(v6310)
  t564 = extract<15:8>(v6310)
  t565 = extract<63:56>(v6323)
  t566 = extract<55:48>(v6323)
  t567 = extract<47:40>(v6323)
  t568 = extract<39:32>(v6323)
  t569 = extract<31:24>(v6323)
  t570 = extract<23:16>(v6323)
  t571 = extract<15:8>(v6323)
  t572 = extract<63:56>(v6504)
  t573 = extract<55:48>(v6504)
  t574 = extract<47:40>(v6504)
  t575 = extract<39:32>(v6504)
  t576 = extract<31:24>(v6504)
  t577 = extract<23:16>(v6504)
  t578 = extract<15:8>(v6504)
  t579 = (((v3486 == 1) ? 0x1 : 0x0) & v3507)
  t580 = zext<?>(v6661)
  t581 = extract<63:56>(v6663)
  t582 = extract<55:48>(v6663)
  t583 = extract<47:40>(v6663)
  t584 = extract<39:32>(v6663)
  t585 = extract<31:24>(v6662)
  t586 = extract<23:16>(v6662)
  t587 = extract<15:8>(v6662)
  t588 = extract<63:56>(v6807)
  t589 = extract<55:48>(v6807)
  t590 = extract<47:40>(v6807)
  t591 = extract<39:32>(v6807)
  t592 = extract<31:24>(v6807)
  t593 = extract<23:16>(v6807)
  t594 = extract<15:8>(v6807)
  t595 = (0x1 | ((v7004 == 0) ? 0x1 : 0x0))
  t596 = zext<?>(v7024)
  t597 = extract<63:56>(v7155)
  t598 = extract<55:48>(v7155)
  t599 = extract<47:40>(v7155)
  t600 = extract<39:32>(v7155)
  t601 = extract<31:24>(v7155)
  t602 = extract<23:16>(v7155)
  t603 = extract<15:8>(v7155)
  t604 = extract<31:0>(v7219)
  t605 = (extract<31:0>(v7219) + zext<?>(v7247))
  t606 = (v7253 - (v7237 + zext<?>(v7271)))
  t607 = extract<63:56>(v7343)
  t608 = extract<55:48>(v7343)
  t609 = extract<47:40>(v7343)
  t610 = extract<39:32>(v7343)
  t611 = extract<31:24>(v7343)
  t612 = extract<23:16>(v7343)
  t613 = extract<15:8>(v7343)
  t614 = extract<31:0>(v7366)
  t615 = extract<31:0>(v7178)
  t616 = (v7376 - v7368)
  t617 = (v7396 & 0x1fffff)
  t618 = (v7376 & 0x1fffff)
  t619 = (v7387 & 0x1fffff)
  t620 = extract<31:0>(v7427)
  t621 = (v7434 & 0x1fffff)
  t622 = (v7401 - v7409)
  t623 = (v7417 - v7409)
  t624 = extract<31:0>(v7499)
  t625 = (v7456 + extract<31:0>(v7482))
  t626 = (v7508 - v7459)
  t627 = (v7519 - extract<31:0>(v7499))
  t628 = (v7508 & 0x1fffff)
  t629 = (v7528 & 0x1fffff)
  t630 = extract<31:0>(v7576)
  t631 = (v7583 & 0x1fffff)
  t632 = extract<31:24>(v7586)
  t633 = extract<23:16>(v7586)
  t634 = extract<15:8>(v7586)
  t635 = extract<7:0>(v7586)
  t636 = (v7437 - v7553)
  t637 = extract<31:0>(v7482)
  t638 = (v7629 & 0x1fffff)
  t639 = extract<31:0>(v7652)
  t640 = (v7654 & extract<31:0>(v7482))
  t641 = (v7657 | extract<31:0>(v7627))
  t642 = (v7561 - v7553)
  t643 = extract<31:0>(v7688)
  t644 = (v7459 + v7700)
  t645 = -(v7703)
  t646 = (v7712 & 0x1fffff)
  t647 = extract<31:0>(v7735)
  t648 = (v7746 & v7700)
  t649 = (v7749 | v7690)
  t650 = (v7601 + v7665)
  t651 = (v7765 & 0x1fffff)
  t652 = (v7765 - v7604)
  t653 = (v7784 - v7757)
  t654 = (0x1fffff & v7793)
  t655 = extract<31:0>(v7835)
  t656 = (v7586 - v7776)
  t657 = (v7665 & 0x1fffff)
  t658 = (v7802 - v7776)
  t659 = (v7757 + v7604)
  t660 = -(v7961)
  t661 = (v7970 & 0x1fffff)
  t662 = (((((v7984 == 1) ? 0x1 : 0x0) & ((((~(v7682) & ~(v7686)) == 1) ? 0x1 : 0x0) | (((v7733 == 1) ? 0x1 : 0x0) & v7505))) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)) ^ (((((v7903 == 1) ? 0x1 : 0x0) & ((((~(v7621) & ~(v7625)) == 1) ? 0x1 : 0x0) | (((v7650 == 1) ? 0x1 : 0x0) & (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))) | (((~(v7868) & ~(v7872)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7852) ^ extract<7:0>(v7835))))
  t663 = zext<?>(v8009)
  t664 = extract<31:0>((v8070 + v8063))
  t665 = (v6661 - extract<7:0>((v8070 + v8063)))
  t666 = extract<63:56>(v8128)
  t667 = extract<55:48>(v8128)
  t668 = extract<47:40>(v8128)
  t669 = extract<39:32>(v8128)
  t670 = extract<31:24>(v8128)
  t671 = extract<23:16>(v8128)
  t672 = extract<15:8>(v8128)
  t673 = (extract<7:0>((v8070 + v8063)) - ((extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)) & 0x7))
  t674 = extract<31:0>(v8122)
  t675 = extract<31:0>((v8159 * 0x8))
  t676 = (((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) - zext<?>(v8150)) - (((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0))
  t677 = extract<63:56>(v8187)
  t678 = extract<55:48>(v8187)
  t679 = extract<47:40>(v8187)
  t680 = extract<39:32>(v8187)
  t681 = extract<31:24>(v8187)
  t682 = extract<23:16>(v8187)
  t683 = extract<15:8>(v8187)
  t684 = extract<63:56>(v8200)
  t685 = extract<55:48>(v8200)
  t686 = extract<47:40>(v8200)
  t687 = extract<39:32>(v8200)
  t688 = extract<31:24>(v8200)
  t689 = extract<23:16>(v8200)
  t690 = extract<15:8>(v8200)
  t691 = extract<63:56>(v8226)
  t692 = extract<55:48>(v8226)
  t693 = extract<47:40>(v8226)
  t694 = extract<39:32>(v8226)
  t695 = extract<31:24>(v8226)
  t696 = extract<23:16>(v8226)
  t697 = extract<15:8>(v8226)
  t698 = extract<63:56>(v8046)
  t699 = extract<55:48>(v8046)
  t700 = extract<47:40>(v8046)
  t701 = extract<39:32>(v8046)
  t702 = extract<31:24>(v8046)
  t703 = extract<23:16>(v8046)
  t704 = extract<15:8>(v8046)
  t705 = (((extract<7:0>((v8159 * 0x8)) | ((extract<7:0>((v8070 + v8063)) - (((((v3851 == 1) ? 0x1 : 0x0) & ((v3695 == 1) ? 0x1 : 0x0)) & ((v3769 == 1) ? 0x1 : 0x0)) & v6661)) & 0x7)) & 0x3f) - ((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) << 0x6))
  t706 = zext<?>(v8285)
  t707 = extract<63:56>(v8329)
  t708 = extract<55:48>(v8329)
  t709 = extract<47:40>(v8329)
  t710 = extract<39:32>(v8329)
  t711 = extract<31:24>(v8329)
  t712 = extract<23:16>(v8329)
  t713 = extract<15:8>(v8329)
  t714 = extract<63:56>(v8537)
  t715 = extract<55:48>(v8537)
  t716 = extract<47:40>(v8537)
  t717 = extract<39:32>(v8537)
  t718 = extract<31:24>(v8537)
  t719 = extract<23:16>(v8537)
  t720 = extract<15:8>(v8537)
  t721 = extract<63:56>(v8581)
  t722 = extract<55:48>(v8581)
  t723 = extract<47:40>(v8581)
  t724 = extract<39:32>(v8581)
  t725 = extract<31:24>(v8581)
  t726 = extract<23:16>(v8581)
  t727 = extract<15:8>(v8581)
  t728 = extract<63:56>(v8616)
  t729 = extract<55:48>(v8616)
  t730 = extract<47:40>(v8616)
  t731 = extract<39:32>(v8616)
  t732 = extract<31:24>(v8616)
  t733 = extract<23:16>(v8616)
  t734 = extract<15:8>(v8616)
  t735 = extract<7:0>(v8893)
  t736 = (0x2 * extract<7:0>(v8893))
  t737 = (0x3 * extract<7:0>(v8893))
  t738 = (0x4 * extract<7:0>(v8893))
  t739 = (0x5 * extract<7:0>(v8893))
  t740 = (0x6 * extract<7:0>(v8893))
  t741 = (0x7 * extract<7:0>(v8893))
  t742 = (0x8 * extract<7:0>(v8893))
  t743 = (0x9 * extract<7:0>(v8893))
  t744 = (0xa * extract<7:0>(v8893))
  t745 = (0xb * extract<7:0>(v8893))
  t746 = (0xc * extract<7:0>(v8893))
  t747 = (0xd * extract<7:0>(v8893))
  t748 = (0xe * extract<7:0>(v8893))
  t749 = (0xf * extract<7:0>(v8893))
  t750 = (0x10 * extract<7:0>(v8893))
  t751 = (0x11 * extract<7:0>(v8893))
  t752 = (0x12 * extract<7:0>(v8893))
  t753 = (0x13 * extract<7:0>(v8893))
  t754 = (0x14 * extract<7:0>(v8893))
  t755 = (0x15 * extract<7:0>(v8893))
  t756 = (0x16 * extract<7:0>(v8893))
  t757 = (0x17 * extract<7:0>(v8893))
  t758 = (0x18 * extract<7:0>(v8893))
  t759 = (0x19 * extract<7:0>(v8893))
  t760 = (0x1a * extract<7:0>(v8893))
  t761 = (0x1b * extract<7:0>(v8893))
  t762 = (0x1c * extract<7:0>(v8893))
  t763 = (0x1d * extract<7:0>(v8893))
  t764 = (0x1e * extract<7:0>(v8893))
  t765 = (0x1f * extract<7:0>(v8893))
  t766 = (0x20 * extract<7:0>(v8893))
  t767 = (0x21 * extract<7:0>(v8893))
  t768 = (0x22 * extract<7:0>(v8893))
  t769 = (0x23 * extract<7:0>(v8893))
  t770 = (0x24 * extract<7:0>(v8893))
  t771 = (0x25 * extract<7:0>(v8893))
  t772 = (0x26 * extract<7:0>(v8893))
  t773 = (0x27 * extract<7:0>(v8893))
  t774 = (0x28 * extract<7:0>(v8893))
  t775 = (0x29 * extract<7:0>(v8893))
  t776 = (0x2a * extract<7:0>(v8893))
  t777 = (0x2b * extract<7:0>(v8893))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f2ac5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b62dd8: mov rbp, rsp
    rbp = v2770;

    // 0x141b62de2: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141b62de7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141b62e1b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141b62e3e: mov rax, rdx
    rax = v2869;

    // 0x141b62e89: mov rdx, rcx
    rdx = v2856;

    // 0x141b62ea0: mov rcx, rsi
    rcx = v2792;

    // 0x141b62ea3: and rcx, rax
    rcx = t1;

    // 0x141b62ea6: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141b62ebd: mov rcx, rsi
    rcx = v2792;

    // 0x141b62ec0: mov r11, rsi
    r11 = v2792;

    // 0x141b62ec7: shr rcx, 0x28
    rcx = t2;

    // 0x141b62ecf: mov rsi, r9
    rsi = v2989;

    // 0x141b62ee0: add rsi, rax
    rsi = v3020;

    // 0x141b62ef1: mov r12, qword ptr [r12 + 0x120]
    r12 = v2057;

    // 0x141b62ef9: mov rdx, r8
    rdx = v2970;

    // 0x141b62efc: xor rdx, r12
    rdx = t3;

    // 0x141b62f07: imul rdx, r14
    rdx = t4;

    // 0x141b62f15: mov rax, rdx
    rax = v3140;

    // 0x141b62f18: and rax, r9
    rax = t5;

    // 0x141b62f1b: lea rcx, [rdx + rsi]
    rcx = v3140;

    // 0x141b62f1f: and rcx, r9
    rcx = t6;

    // 0x141b62f22: shr rdx, 0x21
    rdx = t7;

    // 0x141b62f26: mov r11, rsi
    r11 = v3078;

    // 0x141b62f29: mov r8, rsi
    r8 = v3078;

    // 0x141b62f3a: adc edx, r11d
    rdx = t8;

    // 0x141b62f3d: shl rdx, 0x21
    rdx = t9;

    // 0x141b62f41: or rdx, rcx
    rdx = t10;

    // 0x141b62f4e: mov r15, rdx
    r15 = v3217;

    // 0x141b62f51: xor r15, r13
    r15 = t11;

    // 0x141b62f54: imul r15, r13
    r15 = t12;

    // 0x141b62f58: mov rcx, r15
    rcx = v3235;

    // 0x141b62f5b: shr rcx, 0x3c
    rcx = t13;

    // 0x141b62f5f: mov rax, r15
    rax = v3235;

    // 0x141b62f62: shr rax, 0x20
    rax = t14;

    // 0x141b62f66: shr rax, cl
    rax = t15;

    // 0x141b62f69: xor rax, r15
    rax = t16;

    // 0x141b62f76: mov rbx, rdx
    rbx = v3217;

    // 0x141b62f79: xor rbx, rsi
    rbx = t17;

    // 0x141b62f7c: imul rbx, rsi
    rbx = t18;

    // 0x141b62f80: mov rcx, rbx
    rcx = v3282;

    // 0x141b62f83: shr rcx, 0x3c
    rcx = t19;

    // 0x141b62f87: mov r15, rbx
    r15 = v3282;

    // 0x141b62f8a: shr r15, 0x20
    r15 = t20;

    // 0x141b62f8e: shr r15, cl
    r15 = t21;

    // 0x141b62f91: imul rax, r13
    rax = t22;

    // 0x141b62f95: xor r15, rbx
    r15 = t23;

    // 0x141b62f98: imul r15, rsi
    r15 = t24;

    // 0x141b62f9c: xor rax, r15
    rax = t25;

    // 0x141b62fac: sete al
    rax = t26;

    // 0x141b62fb9: mov rbx, rdx
    rbx = v3217;

    // 0x141b62fbc: xor rbx, rsi
    rbx = t27;

    // 0x141b62fbf: imul rbx, rsi
    rbx = t28;

    // 0x141b62fc3: mov rcx, rbx
    rcx = v3356;

    // 0x141b62fc6: shr rcx, 0x3c
    rcx = t29;

    // 0x141b62fca: mov r13, rbx
    r13 = v3356;

    // 0x141b62fcd: shr r13, 0x20
    r13 = t30;

    // 0x141b62fd1: shr r13, cl
    r13 = t31;

    // 0x141b62fd4: xor r13, rbx
    r13 = t32;

    // 0x141b62fd7: imul r13, rsi
    r13 = t33;

    // 0x141b62fdb: xor r13, r15
    r13 = t34;

    // 0x141b62feb: sete bl
    rbx = t35;

    // 0x141b62ff8: xor rdx, rsi
    rdx = t36;

    // 0x141b62ffb: imul rdx, rsi
    rdx = t37;

    // 0x141b62fff: mov rcx, rdx
    rcx = v3424;

    // 0x141b63002: shr rcx, 0x3c
    rcx = t38;

    // 0x141b63006: mov r13, rdx
    r13 = v3424;

    // 0x141b63009: shr r13, 0x20
    r13 = t39;

    // 0x141b6300d: shr r13, cl
    r13 = t40;

    // 0x141b63010: xor r13, rdx
    r13 = t41;

    // 0x141b63013: imul r13, rsi
    r13 = t42;

    // 0x141b63017: xor r13, r15
    r13 = t43;

    // 0x141b6301a: and bl, al
    rbx = t44;

    // 0x141b6302e: sete al
    rax = t45;

    // 0x141b63037: movzx ebx, bl
    rbx = t46;

    // 0x141b63040: and ebx, eax
    rbx = t47;

    // 0x141b63042: imul r14, r12
    r14 = t48;

    // 0x141b63046: mov rax, r14
    rax = v3518;

    // 0x141b63049: and rax, r9
    rax = t49;

    // 0x141b6304c: lea rcx, [r14 + r8]
    rcx = v3518;

    // 0x141b63050: and rcx, r9
    rcx = t50;

    // 0x141b63053: shr r14, 0x21
    r14 = t51;

    // 0x141b6305a: adc r14d, r11d
    r14 = t52;

    // 0x141b6305d: shl r14, 0x21
    r14 = t53;

    // 0x141b63061: or r14, rcx
    r14 = t54;

    // 0x141b6306e: mov rdx, r14
    rdx = v3571;

    // 0x141b63071: xor rdx, rax
    rdx = t55;

    // 0x141b63074: imul rdx, rax
    rdx = t56;

    // 0x141b63078: mov rcx, rdx
    rcx = v3589;

    // 0x141b6307b: shr rcx, 0x3c
    rcx = t57;

    // 0x141b6307f: mov r11, rdx
    r11 = v3589;

    // 0x141b63082: shr r11, 0x20
    r11 = t58;

    // 0x141b63086: shr r11, cl
    r11 = t59;

    // 0x141b63089: xor r11, rdx
    r11 = t60;

    // 0x141b63096: mov rsi, r14
    rsi = v3571;

    // 0x141b63099: xor rsi, rdx
    rsi = t61;

    // 0x141b6309c: imul rsi, rdx
    rsi = t62;

    // 0x141b630a0: mov rcx, rsi
    rcx = v3636;

    // 0x141b630a3: shr rcx, 0x3c
    rcx = t63;

    // 0x141b630a7: mov r15, rsi
    r15 = v3636;

    // 0x141b630aa: shr r15, 0x20
    r15 = t64;

    // 0x141b630ae: shr r15, cl
    r15 = t65;

    // 0x141b630b1: imul r11, rax
    r11 = t66;

    // 0x141b630b5: xor r15, rsi
    r15 = t67;

    // 0x141b630b8: imul r15, rdx
    r15 = t68;

    // 0x141b630bc: xor r15, r11
    r15 = t69;

    // 0x141b630cc: sete r8b
    r8 = t70;

    // 0x141b630de: mov rdx, r14
    rdx = v3571;

    // 0x141b630e1: xor rdx, rax
    rdx = t71;

    // 0x141b630e4: imul rdx, rax
    rdx = t72;

    // 0x141b630e8: mov rcx, rdx
    rcx = v3714;

    // 0x141b630eb: shr rcx, 0x3c
    rcx = t73;

    // 0x141b630ef: mov rsi, rdx
    rsi = v3714;

    // 0x141b630f2: shr rsi, 0x20
    rsi = t74;

    // 0x141b630f6: shr rsi, cl
    rsi = t75;

    // 0x141b630f9: xor rsi, rdx
    rsi = t76;

    // 0x141b630fc: imul rsi, rax
    rsi = t77;

    // 0x141b63100: xor rsi, r11
    rsi = t78;

    // 0x141b63110: sete sil
    rsi = t79;

    // 0x141b63122: xor r14, rax
    r14 = t80;

    // 0x141b63125: imul r14, rax
    r14 = t81;

    // 0x141b63129: mov rcx, r14
    rcx = v3786;

    // 0x141b6312c: shr rcx, 0x3c
    rcx = t82;

    // 0x141b63130: mov rdx, r14
    rdx = v3786;

    // 0x141b63133: shr rdx, 0x20
    rdx = t83;

    // 0x141b63137: shr rdx, cl
    rdx = t84;

    // 0x141b6313a: xor rdx, r14
    rdx = t85;

    // 0x141b6313d: imul rdx, rax
    rdx = t86;

    // 0x141b63141: xor rdx, r11
    rdx = t87;

    // 0x141b63144: mov eax, esi
    rax = t88;

    // 0x141b63146: and al, r8b
    rax = t89;

    // 0x141b6315b: sete cl
    rcx = t90;

    // 0x141b63165: movzx eax, al
    rax = t91;

    // 0x141b63168: and eax, ecx
    rax = t92;

    // 0x141b6316a: or eax, ebx
    rax = t93;

    // 0x141b6316c: mov r15, qword ptr [rbp - 0x18]
    r15 = v3088;

    // 0x141b63180: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2900;

    // 0x141b63184: imul rdx, rax
    rdx = t94;

    // 0x141b63188: mov rbx, rax
    rbx = v3881;

    // 0x141b6318b: add rcx, rdx
    rcx = t95;

    // 0x141b6318e: mov r10, qword ptr [rbp - 0x50]
    r10 = v2843;

    // 0x141b631aa: mov rax, qword ptr [rbp - 0xa0]
    rax = v2856;

    // 0x141b631e5: mov r8, qword ptr [rbp - 0x10]
    r8 = v2869;

    // 0x141b63209: imul rsi, rbx
    rsi = t96;

    // 0x141b63211: add r8, rsi
    r8 = t97;

    // 0x141b63231: mov rax, r9
    rax = v3951;

    // 0x141b6323e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2989;

    // 0x141b63249: add r14, rax
    r14 = v4089;

    // 0x141b63250: mov r15, rdx
    r15 = v4099;

    // 0x141b6325a: add rsi, rax
    rsi = v4089;

    // 0x141b6325d: sub r14, rcx
    r14 = v4110;

    // 0x141b63260: mov r13, r11
    r13 = v3947;

    // 0x141b6326f: mov r14, r10
    r14 = v3924;

    // 0x141b63272: sub rsi, r8
    rsi = v4135;

    // 0x141b63275: add r8, r9
    r8 = v4087;

    // 0x141b63298: mov r11, rdi
    r11 = v2794;

    // 0x141b632c1: mov r12, rdx
    r12 = v4269;

    // 0x141b632dc: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141b632e0: mov rax, qword ptr [rax + 0xa8]
    rax = v2315;

    // 0x141b632f1: mov rdi, rdx
    rdi = v4310;

    // 0x141b63304: add rcx, r9
    rcx = v4087;

    // 0x141b63322: add r10, r9
    r10 = v4231;

    // 0x141b63335: imul r8, rbx
    r8 = t98;

    // 0x141b63339: add rcx, r8
    rcx = t99;

    // 0x141b6336d: add rdx, rsi
    rdx = v4470;

    // 0x141b63370: sub rdx, r9
    rdx = v4482;

    // 0x141b63377: sub rdx, rcx
    rdx = v4490;

    // 0x141b6337a: add r10, rcx
    r10 = v4425;

    // 0x141b63381: add r10, rdx
    r10 = v4510;

    // 0x141b63390: mov r14, qword ptr [rbp - 0x28]
    r14 = v2989;

    // 0x141b63394: mov rax, r14
    rax = v4543;

    // 0x141b633a8: mov rcx, rdi
    rcx = v4568;

    // 0x141b633b6: mov r9, r11
    r9 = v4581;

    // 0x141b633c8: add r9, rdx
    r9 = v4594;

    // 0x141b633cb: mov r15, r9
    r15 = v4609;

    // 0x141b633ce: add r9, rcx
    r9 = v4574;

    // 0x141b633d1: mov rdx, r9
    rdx = v4619;

    // 0x141b633d4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3107;

    // 0x141b633d8: lea rsi, [r9 + rbx]
    rsi = v4629;

    // 0x141b633df: add r9, r9
    r9 = v4633;

    // 0x141b633e2: mov r8, rsi
    r8 = v4631;

    // 0x141b633e5: sub rsi, r9
    rsi = v4631;

    // 0x141b633f2: mov r13, rbx
    r13 = v4629;

    // 0x141b633f5: and r13, r9
    r13 = t100;

    // 0x141b63408: and r8, r9
    r8 = t101;

    // 0x141b6340b: mov r12, rbx
    r12 = v4629;

    // 0x141b6340e: mov r9, rbx
    r9 = v4629;

    // 0x141b63411: shr r12, 0x22
    r12 = t102;

    // 0x141b63415: mov r10, rdx
    r10 = v4678;

    // 0x141b6342d: mov rax, qword ptr [rbp - 0x28]
    rax = v2989;

    // 0x141b6347b: shr r9, 0x21
    r9 = t103;

    // 0x141b63488: adc r10d, r12d
    r10 = t104;

    // 0x141b6348b: add r10d, ecx
    r10 = t104;

    // 0x141b63498: and rsi, rax
    rsi = t105;

    // 0x141b6349e: sbb r10d, edx
    r10 = t104;

    // 0x141b634a1: shl r10, 0x22
    r10 = t106;

    // 0x141b634a5: or r10, rsi
    r10 = t107;

    // 0x141b634b2: mov r14, qword ptr [rbp - 0x98]
    r14 = v2794;

    // 0x141b634c9: mov rax, qword ptr [rbp - 0xa0]
    rax = v2856;

    // 0x141b634d0: sub rax, r10
    rax = t108;

    // 0x141b634da: add rcx, rax
    rcx = t109;

    // 0x141b634ea: add rdx, rax
    rdx = t110;

    // 0x141b634ed: mov r13, qword ptr [rbp - 0x50]
    r13 = v2843;

    // 0x141b634f5: sub rdx, rcx
    rdx = v5016;

    // 0x141b63502: add rsi, rdx
    rsi = t111;

    // 0x141b6350a: add rsi, r10
    rsi = v4950;

    // 0x141b6350d: add rsi, rcx
    rsi = v5052;

    // 0x141b63517: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141b6351b: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141b6352c: mov rax, rcx
    rax = v5081;

    // 0x141b6352f: mov r9, rcx
    r9 = v5081;

    // 0x141b63532: xor rax, rsi
    rax = t112;

    // 0x141b63535: imul rax, rsi
    rax = t113;

    // 0x141b63539: mov rcx, rax
    rcx = v5096;

    // 0x141b6353c: shr rcx, 0x3c
    rcx = t114;

    // 0x141b63540: mov rdx, rax
    rdx = v5096;

    // 0x141b63543: shr rdx, 0x20
    rdx = t115;

    // 0x141b63547: shr rdx, cl
    rdx = t116;

    // 0x141b6354a: xor rdx, rax
    rdx = t117;

    // 0x141b63557: mov r8, r9
    r8 = v5087;

    // 0x141b6355a: xor r8, rdi
    r8 = t118;

    // 0x141b6355d: imul r8, rdi
    r8 = t119;

    // 0x141b63561: mov rcx, r8
    rcx = v5143;

    // 0x141b63564: shr rcx, 0x3c
    rcx = t120;

    // 0x141b63568: mov rax, r8
    rax = v5143;

    // 0x141b6356b: shr rax, 0x20
    rax = t121;

    // 0x141b6356f: shr rax, cl
    rax = t122;

    // 0x141b63572: imul rdx, rsi
    rdx = t123;

    // 0x141b63576: xor rax, r8
    rax = t124;

    // 0x141b63579: imul rax, rdi
    rax = t125;

    // 0x141b6357d: xor rdx, rax
    rdx = t126;

    // 0x141b6358a: mov r8, r9
    r8 = v5087;

    // 0x141b6358d: mov r10, r9
    r10 = v5087;

    // 0x141b63590: xor r8, rdi
    r8 = t127;

    // 0x141b63593: imul r8, rdi
    r8 = t128;

    // 0x141b63597: mov rcx, r8
    rcx = v5207;

    // 0x141b6359a: shr rcx, 0x3c
    rcx = t129;

    // 0x141b6359e: mov r9, r8
    r9 = v5207;

    // 0x141b635a1: shr r9, 0x20
    r9 = t130;

    // 0x141b635a5: shr r9, cl
    r9 = t131;

    // 0x141b635b2: add rbx, rdx
    rbx = t132;

    // 0x141b635b5: xor r9, r8
    r9 = t133;

    // 0x141b635b8: imul r9, rdi
    r9 = t134;

    // 0x141b635bc: xor r9, rax
    r9 = t135;

    // 0x141b635c9: xor rdi, r9
    rdi = t136;

    // 0x141b635d6: mov r8, r10
    r8 = v5198;

    // 0x141b635dd: xor r8, rdx
    r8 = t137;

    // 0x141b635e0: imul r8, rdx
    r8 = t138;

    // 0x141b635e4: mov rcx, r8
    rcx = v5295;

    // 0x141b635e7: shr rcx, 0x3c
    rcx = t139;

    // 0x141b635eb: mov r9, r8
    r9 = v5295;

    // 0x141b635ee: shr r9, 0x20
    r9 = t140;

    // 0x141b635f2: shr r9, cl
    r9 = t141;

    // 0x141b635f5: xor r9, r8
    r9 = t142;

    // 0x141b635f8: imul r9, rdx
    r9 = t143;

    // 0x141b635fc: xor r9, rax
    r9 = t144;

    // 0x141b63609: xor rcx, r9
    rcx = t145;

    // 0x141b6360e: or rcx, rdi
    rcx = t146;

    // 0x141b63611: sete dl
    rdx = t147;

    // 0x141b6361e: mov r8, r10
    r8 = v5198;

    // 0x141b63621: xor r8, rdi
    r8 = t148;

    // 0x141b63624: imul r8, rdi
    r8 = t149;

    // 0x141b63628: mov rcx, r8
    rcx = v5378;

    // 0x141b6362b: shr rcx, 0x3c
    rcx = t150;

    // 0x141b6362f: mov r9, r8
    r9 = v5378;

    // 0x141b63632: shr r9, 0x20
    r9 = t151;

    // 0x141b63636: shr r9, cl
    r9 = t152;

    // 0x141b63639: xor r9, r8
    r9 = t153;

    // 0x141b6363c: imul r9, rdi
    r9 = t154;

    // 0x141b63640: xor r9, rax
    r9 = t155;

    // 0x141b63655: sete al
    rax = t156;

    // 0x141b63658: and eax, edx
    rax = t157;

    // 0x141b6365a: mov r10, rax
    r10 = v5440;

    // 0x141b6366b: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x141b6366f: mov rdi, r15
    rdi = v5462;

    // 0x141b63672: xor rdi, rdx
    rdi = t158;

    // 0x141b63675: imul rdi, rdx
    rdi = t159;

    // 0x141b63679: mov rcx, rdi
    rcx = v5473;

    // 0x141b6367c: shr rcx, 0x3c
    rcx = t160;

    // 0x141b63680: mov rax, rdi
    rax = v5473;

    // 0x141b63683: shr rax, 0x20
    rax = t161;

    // 0x141b63687: shr rax, cl
    rax = t162;

    // 0x141b6368a: xor rax, rdi
    rax = t163;

    // 0x141b63697: mov r9, r15
    r9 = v5462;

    // 0x141b6369a: xor r9, r8
    r9 = t164;

    // 0x141b6369d: imul r9, r8
    r9 = t165;

    // 0x141b636a1: mov rcx, r9
    rcx = v5520;

    // 0x141b636a4: shr rcx, 0x3c
    rcx = t166;

    // 0x141b636a8: mov rdi, r9
    rdi = v5520;

    // 0x141b636ab: shr rdi, 0x20
    rdi = t167;

    // 0x141b636af: shr rdi, cl
    rdi = t168;

    // 0x141b636b2: imul rax, rdx
    rax = t169;

    // 0x141b636b6: xor rdi, r9
    rdi = t170;

    // 0x141b636b9: imul rdi, r8
    rdi = t171;

    // 0x141b636bd: xor rdi, rax
    rdi = t172;

    // 0x141b636ca: mov r8, r15
    r8 = v5462;

    // 0x141b636cd: xor r8, rdx
    r8 = t173;

    // 0x141b636d0: imul r8, rdx
    r8 = t174;

    // 0x141b636d4: mov rcx, r8
    rcx = v5582;

    // 0x141b636d7: shr rcx, 0x3c
    rcx = t175;

    // 0x141b636db: mov r9, r8
    r9 = v5582;

    // 0x141b636de: shr r9, 0x20
    r9 = t176;

    // 0x141b636e2: shr r9, cl
    r9 = t177;

    // 0x141b636ef: xor rcx, rdi
    rcx = t178;

    // 0x141b636f2: mov r11, rcx
    r11 = v5613;

    // 0x141b636fc: xor r9, r8
    r9 = t179;

    // 0x141b636ff: imul r9, rdx
    r9 = t180;

    // 0x141b63703: xor r9, rax
    r9 = t181;

    // 0x141b63710: xor rcx, r9
    rcx = t182;

    // 0x141b63713: mov r9, rcx
    r9 = v5653;

    // 0x141b63727: mov rdi, r15
    rdi = v5462;

    // 0x141b6372a: mov r12, r15
    r12 = v5462;

    // 0x141b6372d: xor rdi, rdx
    rdi = t183;

    // 0x141b63730: imul rdi, rdx
    rdi = t184;

    // 0x141b63734: mov rcx, rdi
    rcx = v5686;

    // 0x141b63737: shr rcx, 0x3c
    rcx = t185;

    // 0x141b6373b: mov r8, rdi
    r8 = v5686;

    // 0x141b6373e: shr r8, 0x20
    r8 = t186;

    // 0x141b63742: shr r8, cl
    r8 = t187;

    // 0x141b63745: xor r8, rdi
    r8 = t188;

    // 0x141b63748: imul r8, rdx
    r8 = t189;

    // 0x141b6374c: xor r8, rax
    r8 = t190;

    // 0x141b63759: xor rsi, r8
    rsi = t191;

    // 0x141b63763: imul rbx, r10
    rbx = t192;

    // 0x141b6376a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4269;

    // 0x141b6377e: mov rdx, r15
    rdx = v5779;

    // 0x141b63781: sub rdx, rbx
    rdx = t193;

    // 0x141b63788: mov rcx, r9
    rcx = v5660;

    // 0x141b6378b: or rcx, r11
    rcx = t194;

    // 0x141b63791: or rcx, rsi
    rcx = t195;

    // 0x141b63794: sete r8b
    r8 = t196;

    // 0x141b63798: mov r10, r8
    r10 = v5818;

    // 0x141b637a5: mov r9, r12
    r9 = v5677;

    // 0x141b637a8: xor r9, r8
    r9 = t197;

    // 0x141b637ab: imul r9, r8
    r9 = t198;

    // 0x141b637af: mov rcx, r9
    rcx = v5833;

    // 0x141b637b2: shr rcx, 0x3c
    rcx = t199;

    // 0x141b637b6: mov r11, r9
    r11 = v5833;

    // 0x141b637b9: shr r11, 0x20
    r11 = t200;

    // 0x141b637bd: shr r11, cl
    r11 = t201;

    // 0x141b637ca: xor r11, r9
    r11 = t202;

    // 0x141b637cd: imul r11, r8
    r11 = t203;

    // 0x141b637d1: xor r11, rax
    r11 = t204;

    // 0x141b637db: add rdx, rbx
    rdx = v5753;

    // 0x141b637de: mov rax, r11
    rax = v5891;

    // 0x141b637e1: sub rax, rdx
    rax = t205;

    // 0x141b637ee: add rsi, rax
    rsi = t206;

    // 0x141b637f5: add rsi, rdx
    rsi = v5909;

    // 0x141b63802: mov r11, qword ptr [rbp - 0x28]
    r11 = v2989;

    // 0x141b63806: mov rax, r11
    rax = v5951;

    // 0x141b63809: xor rax, r8
    rax = v5949;

    // 0x141b63810: mov rcx, rax
    rcx = v5962;

    // 0x141b63817: mov rdx, rax
    rdx = v5962;

    // 0x141b6382e: mov r10, r11
    r10 = v5951;

    // 0x141b63831: xor r10, r9
    r10 = v5998;

    // 0x141b63838: mov rcx, r10
    rcx = v6009;

    // 0x141b6383f: mov rax, r10
    rax = v6009;

    // 0x141b63861: mov r9, r11
    r9 = v5951;

    // 0x141b63864: xor r9, r8
    r9 = v6060;

    // 0x141b6386b: mov rcx, r9
    rcx = v6071;

    // 0x141b63872: mov r10, r9
    r10 = v6071;

    // 0x141b638ad: mov r9, r11
    r9 = v5951;

    // 0x141b638b0: xor r9, r8
    r9 = v6143;

    // 0x141b638b7: mov rcx, r9
    rcx = v6154;

    // 0x141b638be: mov r10, r9
    r10 = v6154;

    // 0x141b638df: mov r10, r13
    r10 = v5024;

    // 0x141b638f2: sub r8, rsi
    r8 = t207;

    // 0x141b638fd: lea rcx, [rsi + r8]
    rcx = v5941;

    // 0x141b63901: sub r15, rcx
    r15 = t208;

    // 0x141b63907: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3947;

    // 0x141b63911: mov r9, qword ptr [rbp - 0x68]
    r9 = v2673;

    // 0x141b63915: mov r14, qword ptr [r9]
    r14 = v2710;

    // 0x141b6391f: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x141b63923: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x141b63932: mov r11, qword ptr [r9 + 0xe8]
    r11 = v2051;

    // 0x141b63940: mov r11, qword ptr [r9 + 0x150]
    r11 = v2403;

    // 0x141b6394b: mov r11, qword ptr [r9 + 0x170]
    r11 = v2049;

    // 0x141b63959: mov r9, qword ptr [rbp - 0x80]
    r9 = v4153;

    // 0x141b6395d: mov r11, qword ptr [rbp - 0x78]
    r11 = v4338;

    // 0x141b63974: mov r10, r9
    r10 = v6353;

    // 0x141b6397e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4099;

    // 0x141b63988: add rsi, r14
    rsi = t209;

    // 0x141b6398b: add rsi, r8
    rsi = v6382;

    // 0x141b63996: mov rdi, r10
    rdi = v6360;

    // 0x141b63999: or rdi, r8
    rdi = v6398;

    // 0x141b639a4: add rcx, r15
    rcx = v6237;

    // 0x141b639a7: add rsi, r15
    rsi = v6390;

    // 0x141b639b4: add rdi, rsi
    rdi = t210;

    // 0x141b639bf: neg rcx
    rcx = t211;

    // 0x141b639cc: add rcx, r8
    rcx = t212;

    // 0x141b639cf: add rcx, 0x6dc5a
    rcx = t213;

    // 0x141b639da: add rdi, rcx
    rdi = v6453;

    // 0x141b639e1: mov rdi, rax
    rdi = v6280;

    // 0x141b639e4: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x141b639e8: sub rdi, r15
    rdi = t214;

    // 0x141b639f0: add rdi, r15
    rdi = v6525;

    // 0x141b639fd: imul rax, r14
    rax = t215;

    // 0x141b63a01: sub rax, rdi
    rax = t216;

    // 0x141b63a04: mov r11, qword ptr [rbp - 0x98]
    r11 = v2794;

    // 0x141b63a11: mov r9, r13
    r9 = v6340;

    // 0x141b63a18: mov rbx, r13
    rbx = v6340;

    // 0x141b63a1e: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5862;

    // 0x141b63a25: mov rcx, r10
    rcx = v6594;

    // 0x141b63a2c: lea rsi, [rdi + rcx]
    rsi = v6539;

    // 0x141b63a30: sub rbx, rsi
    rbx = t217;

    // 0x141b63a37: add rcx, rbx
    rcx = v6612;

    // 0x141b63a3a: neg rsi
    rsi = t217;

    // 0x141b63a3d: sub rsi, rbx
    rsi = v6624;

    // 0x141b63a40: mov r13d, dword ptr [rbp - 0x88]
    r13 = t218;

    // 0x141b63a47: and r13b, byte ptr [rbp - 0x90]
    r13 = t219;

    // 0x141b63a55: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3111;

    // 0x141b63a59: and rbx, r8
    rbx = t220;

    // 0x141b63a5c: movzx r8d, r13b
    r8 = t221;

    // 0x141b63a67: or rbx, r8
    rbx = t222;

    // 0x141b63a6a: imul rbx, r14
    rbx = t223;

    // 0x141b63a6e: mov r8, rbx
    r8 = v6683;

    // 0x141b63a71: add rdi, rcx
    rdi = v6539;

    // 0x141b63a74: sub rax, rcx
    rax = v6553;

    // 0x141b63a77: add r8, rsi
    r8 = t224;

    // 0x141b63a7a: mov rbx, r11
    rbx = v6561;

    // 0x141b63a88: add r9, rsi
    r9 = v6632;

    // 0x141b63a8b: mov rcx, r8
    rcx = v6705;

    // 0x141b63a8e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6353;

    // 0x141b63a99: add rdi, rcx
    rdi = v6689;

    // 0x141b63a9c: sub rax, rcx
    rax = v6697;

    // 0x141b63a9f: sub r9, rcx
    r9 = v6739;

    // 0x141b63aa2: mov r11, qword ptr [rbp - 0x48]
    r11 = v6398;

    // 0x141b63aaa: add rdi, rax
    rdi = v6755;

    // 0x141b63aad: sub r9, rax
    r9 = v6771;

    // 0x141b63ab0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6461;

    // 0x141b63ab8: add r9, rdi
    r9 = v6785;

    // 0x141b63ac2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6284;

    // 0x141b63ac9: sub rdx, rcx
    rdx = t225;

    // 0x141b63acc: mov rax, qword ptr [rbp - 0x10]
    rax = v5761;

    // 0x141b63ad0: or rax, r10
    rax = v6594;

    // 0x141b63adb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6310;

    // 0x141b63adf: sub rdi, rcx
    rdi = t226;

    // 0x141b63ae2: add rcx, rax
    rcx = v6826;

    // 0x141b63ae5: sub rdi, rax
    rdi = v6862;

    // 0x141b63ae8: sub rdx, rax
    rdx = v6828;

    // 0x141b63aeb: mov rax, rdi
    rax = v6878;

    // 0x141b63af9: add rcx, rax
    rcx = v6870;

    // 0x141b63afc: sub rdx, rax
    rdx = v6886;

    // 0x141b63aff: sub rdi, rax
    rdi = v6878;

    // 0x141b63b02: mov r14, qword ptr [rbp - 0x80]
    r14 = v6413;

    // 0x141b63b0a: add rcx, rdx
    rcx = v6911;

    // 0x141b63b0d: sub rdi, rdx
    rdi = v6927;

    // 0x141b63b14: mov r9, rsi
    r9 = v6801;

    // 0x141b63b17: add rdi, rcx
    rdi = v6941;

    // 0x141b63b1e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5735;

    // 0x141b63b25: or rax, qword ptr [rbp - 0xd8]
    rax = t227;

    // 0x141b63b3a: imul rdi, r15
    rdi = t228;

    // 0x141b63b3e: or rax, qword ptr [rbp - 0xe0]
    rax = t229;

    // 0x141b63b45: setne al
    rax = t230;

    // 0x141b63b4e: or cl, al
    rcx = t231;

    // 0x141b63b50: movzx ecx, cl
    rcx = t232;

    // 0x141b63b53: imul rcx, r15
    rcx = t233;

    // 0x141b63b61: mov rax, rcx
    rax = v7028;

    // 0x141b63b64: imul rax, rdx
    rax = t234;

    // 0x141b63b68: add rax, rdi
    rax = t235;

    // 0x141b63b6f: imul rdi, r15
    rdi = t236;

    // 0x141b63b80: mov r12, rbx
    r12 = v6713;

    // 0x141b63b83: add r8, rdi
    r8 = t237;

    // 0x141b63b86: imul rcx, rsi
    rcx = t238;

    // 0x141b63b94: add rsi, r8
    rsi = t239;

    // 0x141b63b97: add rsi, rcx
    rsi = t240;

    // 0x141b63b9e: add rax, rsi
    rax = v7040;

    // 0x141b63ba1: sub rcx, rsi
    rcx = v7073;

    // 0x141b63ba4: mov rsi, r15
    rsi = v6525;

    // 0x141b63ba7: imul rsi, rdx
    rsi = t241;

    // 0x141b63bab: mov rdx, r11
    rdx = v6779;

    // 0x141b63bb2: add rsi, rcx
    rsi = t242;

    // 0x141b63bb5: add rax, rdx
    rax = v7099;

    // 0x141b63bb8: sub rsi, rdx
    rsi = v7127;

    // 0x141b63bbf: add rsi, rax
    rsi = v7135;

    // 0x141b63bc6: mov r10, qword ptr [rbp - 0x78]
    r10 = v6340;

    // 0x141b63bca: mov rax, r10
    rax = v7174;

    // 0x141b63bcd: mov r9, qword ptr [rbp - 0x20]
    r9 = v5198;

    // 0x141b63bd1: or rax, r9
    rax = v7178;

    // 0x141b63bd4: lea rcx, [r10 + r9]
    rcx = v7178;

    // 0x141b63bd8: mov rdx, rcx
    rdx = v7187;

    // 0x141b63bde: mov rsi, r10
    rsi = v7174;

    // 0x141b63bee: and rdx, r8
    rdx = t243;

    // 0x141b63bf1: mov rdi, r9
    rdi = v7178;

    // 0x141b63bf4: shr rdi, 0x21
    rdi = t244;

    // 0x141b63bf8: mov rax, r10
    rax = v7174;

    // 0x141b63c01: or ebx, edi
    rbx = t245;

    // 0x141b63c06: adc eax, edi
    rax = t246;

    // 0x141b63c0e: sbb eax, ebx
    rax = t247;

    // 0x141b63c10: shl rax, 0x21
    rax = t248;

    // 0x141b63c14: or rax, rcx
    rax = v7286;

    // 0x141b63c22: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2813;

    // 0x141b63c26: or rdx, rcx
    rdx = v7313;

    // 0x141b63c29: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6297;

    // 0x141b63c30: sub rcx, rax
    rcx = t249;

    // 0x141b63c33: or rdx, r14
    rdx = v7315;

    // 0x141b63c36: imul rdx, rcx
    rdx = v7324;

    // 0x141b63c3a: add rdx, rax
    rdx = t250;

    // 0x141b63c41: mov r14, r10
    r14 = v7174;

    // 0x141b63c47: mov r8, r9
    r8 = v7178;

    // 0x141b63c4a: or eax, r8d
    rax = t251;

    // 0x141b63c4d: add r9d, r10d
    r9 = t252;

    // 0x141b63c50: mov esi, r9d
    rsi = t252;

    // 0x141b63c53: sub r9d, eax
    r9 = t253;

    // 0x141b63c56: mov eax, r8d
    rax = t254;

    // 0x141b63c5e: and eax, edi
    rax = t255;

    // 0x141b63c60: and esi, edi
    rsi = t256;

    // 0x141b63c62: and r9d, edi
    r9 = t257;

    // 0x141b63c65: mov r12, r8
    r12 = v7366;

    // 0x141b63c68: shr r12, 0x15
    r12 = t258;

    // 0x141b63c6c: mov edx, r12d
    rdx = t259;

    // 0x141b63c6f: and edx, edi
    rdx = t260;

    // 0x141b63c77: mov rcx, r10
    rcx = v7174;

    // 0x141b63c7e: lea edi, [rcx + r12]
    rdi = t261;

    // 0x141b63c82: or r12d, ecx
    r12 = t262;

    // 0x141b63c8a: seta r15b
    r15 = t263;

    // 0x141b63c93: seta al
    rax = t264;

    // 0x141b63c99: add edi, r15d
    rdi = t265;

    // 0x141b63c9c: mov ebx, edi
    rbx = t265;

    // 0x141b63c9e: sub edi, r12d
    rdi = t266;

    // 0x141b63ca1: sub edi, eax
    rdi = t267;

    // 0x141b63ca3: mov r10d, edi
    r10 = t267;

    // 0x141b63ca6: shl rdi, 0x15
    rdi = t268;

    // 0x141b63caa: or r9, rdi
    r9 = t269;

    // 0x141b63cad: and ebx, r13d
    rbx = t270;

    // 0x141b63cb0: and r10d, r13d
    r10 = t271;

    // 0x141b63cb7: shr r8, 0x2a
    r8 = t272;

    // 0x141b63cbb: mov eax, r8d
    rax = t273;

    // 0x141b63cbe: and eax, r13d
    rax = t274;

    // 0x141b63cc4: lea eax, [r14 + r8]
    rax = t275;

    // 0x141b63cc8: or r8d, r14d
    r8 = t276;

    // 0x141b63cd0: seta r11b
    r11 = t277;

    // 0x141b63cd4: add ecx, r15d
    rcx = t278;

    // 0x141b63cdf: sete sil
    rsi = t279;

    // 0x141b63ce3: mov edx, esi
    rdx = t280;

    // 0x141b63ce5: and edx, r15d
    rdx = t281;

    // 0x141b63ce8: or edx, r11d
    rdx = t282;

    // 0x141b63cf0: seta cl
    rcx = t283;

    // 0x141b63cf3: mov r10d, ecx
    r10 = t284;

    // 0x141b63cf9: mov ebx, dword ptr [rbp - 0x70]
    rbx = t285;

    // 0x141b63cfc: add r12d, ebx
    r12 = t286;

    // 0x141b63cff: neg r12d
    r12 = t287;

    // 0x141b63d0b: sete dil
    rdi = t288;

    // 0x141b63d19: and r9, rcx
    r9 = t289;

    // 0x141b63d1c: mov r12d, edi
    r12 = t290;

    // 0x141b63d1f: and r12d, ebx
    r12 = t291;

    // 0x141b63d22: or r12d, r10d
    r12 = t292;

    // 0x141b63d25: add eax, edx
    rax = t293;

    // 0x141b63d27: mov ebx, eax
    rbx = t293;

    // 0x141b63d29: and ebx, r13d
    rbx = t294;

    // 0x141b63d2c: sub eax, r8d
    rax = t295;

    // 0x141b63d2f: sub eax, r12d
    rax = t296;

    // 0x141b63d32: and r13d, eax
    r13 = t297;

    // 0x141b63d35: shl rax, 0x2a
    rax = t298;

    // 0x141b63d39: or r9, rax
    r9 = t299;

    // 0x141b63d3c: mov r10, qword ptr [rbp - 0x78]
    r10 = v6340;

    // 0x141b63d44: mov rax, qword ptr [rbp - 0x20]
    rax = v5198;

    // 0x141b63d48: shr rax, 0x3f
    rax = t300;

    // 0x141b63d4c: mov ecx, eax
    rcx = t301;

    // 0x141b63d4e: xor cl, r10b
    rcx = t302;

    // 0x141b63d51: or al, r10b
    rax = v7835;

    // 0x141b63d54: xor al, cl
    rax = t303;

    // 0x141b63d59: seta cl
    rcx = t304;

    // 0x141b63d5c: and sil, r15b
    rsi = t305;

    // 0x141b63d5f: or r11b, sil
    r11 = t306;

    // 0x141b63d62: add edx, r14d
    rdx = t282;

    // 0x141b63d6b: sete dl
    rdx = t307;

    // 0x141b63d6e: and dl, r11b
    rdx = t308;

    // 0x141b63d71: or dl, cl
    rdx = t309;

    // 0x141b63d73: xor dl, al
    rdx = t310;

    // 0x141b63d78: mov rax, qword ptr [rbp - 0x130]
    rax = v4182;

    // 0x141b63d7f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4201;

    // 0x141b63d8a: seta al
    rax = t311;

    // 0x141b63d8d: and dil, byte ptr [rbp - 0x70]
    rdi = t312;

    // 0x141b63d91: mov esi, dword ptr [rbp - 0x48]
    rsi = t313;

    // 0x141b63d94: or sil, dil
    rsi = t314;

    // 0x141b63d97: add r12d, r8d
    r12 = t315;

    // 0x141b63d9a: neg r12d
    r12 = t316;

    // 0x141b63da4: sete cl
    rcx = t317;

    // 0x141b63da7: and cl, sil
    rcx = t318;

    // 0x141b63daa: or cl, al
    rcx = t319;

    // 0x141b63dac: xor cl, dl
    rcx = t320;

    // 0x141b63dae: movzx eax, cl
    rax = t321;

    // 0x141b63db1: shl rax, 0x3f
    rax = t322;

    // 0x141b63db5: btr r9, 0x3f
    r9 = t323;

    // 0x141b63dba: or r9, rax
    r9 = t324;

    // 0x141b63dbd: mov rax, r9
    rax = v8023;

    // 0x141b63dc0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7343;

    // 0x141b63dc4: sub rax, rcx
    rax = t325;

    // 0x141b63dcc: add rax, rcx
    rax = v8032;

    // 0x141b63dcf: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3855;

    // 0x141b63dd6: and cl, byte ptr [rbp - 1]
    rcx = t326;

    // 0x141b63dd9: and cl, byte ptr [rbp - 2]
    rcx = t327;

    // 0x141b63ddc: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6663;

    // 0x141b63de3: lea edx, [rsi + rcx]
    rdx = t328;

    // 0x141b63de6: and cl, sil
    rcx = t329;

    // 0x141b63de9: mov rdi, rsi
    rdi = v8070;

    // 0x141b63dec: mov ebx, edx
    rbx = t328;

    // 0x141b63dee: sub bl, cl
    rbx = t330;

    // 0x141b63df0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2989;

    // 0x141b63df4: mov r10, qword ptr [rbp - 0x110]
    r10 = v4950;

    // 0x141b63dfb: sub rsi, r10
    rsi = t331;

    // 0x141b63dfe: mov rcx, rsi
    rcx = v8098;

    // 0x141b63e01: mov r13, rsi
    r13 = v8098;

    // 0x141b63e0c: seta sil
    rsi = t332;

    // 0x141b63e1a: mov r8, qword ptr [rbp - 0x120]
    r8 = v4522;

    // 0x141b63e21: mov r14, qword ptr [rbp - 0x118]
    r14 = v5060;

    // 0x141b63e2c: and bl, 7
    rbx = t333;

    // 0x141b63e31: mov edx, esi
    rdx = t334;

    // 0x141b63e33: sbb dl, 0
    rdx = t335;

    // 0x141b63e36: lea edi, [rdx*8]
    rdi = t336;

    // 0x141b63e3d: or dil, bl
    rdi = t337;

    // 0x141b63e43: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x141b63e47: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6504;

    // 0x141b63e4e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6807;

    // 0x141b63e59: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6963;

    // 0x141b63e61: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7155;

    // 0x141b63e70: seta al
    rax = t338;

    // 0x141b63e73: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3078;

    // 0x141b63e84: and dil, 0x3f
    rdi = t339;

    // 0x141b63e88: shl al, 6
    rax = t340;

    // 0x141b63e8b: sub dil, al
    rdi = t341;

    // 0x141b63e8e: movzx eax, dil
    rax = t342;

    // 0x141b63e92: sub rdx, r10
    rdx = t331;

    // 0x141b63e95: sub rdx, rcx
    rdx = v8289;

    // 0x141b63e98: add rdx, rax
    rdx = t343;

    // 0x141b63e9b: lea rax, [rcx + r10]
    rax = v8096;

    // 0x141b63e9f: sub r13, rcx
    r13 = v8108;

    // 0x141b63ea2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6231;

    // 0x141b63ead: add rax, rdx
    rax = v8313;

    // 0x141b63eb4: sub r13, rdx
    r13 = v8315;

    // 0x141b63ec8: mov r12, qword ptr [rbp - 0x58]
    r12 = v5440;

    // 0x141b63ecc: mov rdi, r12
    rdi = v8365;

    // 0x141b63ed9: imul r12, rax
    r12 = t344;

    // 0x141b63edd: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6323;

    // 0x141b63ee4: mov rax, rdx
    rax = v8358;

    // 0x141b63eeb: sub r15, rdx
    r15 = t345;

    // 0x141b63ef8: add r15, rsi
    r15 = t346;

    // 0x141b63f05: lea r8, [r12 + rdx]
    r8 = t347;

    // 0x141b63f09: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6838;

    // 0x141b63f1c: sub r11, rbx
    r11 = v8433;

    // 0x141b63f2c: add r10, qword ptr [rbp - 0x108]
    r10 = t348;

    // 0x141b63f3b: mov r14, r11
    r14 = v8449;

    // 0x141b63f42: sub r12, r8
    r12 = v8371;

    // 0x141b63f4f: add rsi, r12
    rsi = t349;

    // 0x141b63f56: sub r15, rbx
    r15 = v8400;

    // 0x141b63f59: sub r15, r14
    r15 = v8499;

    // 0x141b63f5c: mov rax, qword ptr [rbp - 0x80]
    rax = v6413;

    // 0x141b63f64: mov r8, r15
    r8 = v8517;

    // 0x141b63f71: sub r15, r10
    r15 = v8523;

    // 0x141b63f78: sub r12, rsi
    r12 = v8477;

    // 0x141b63f7f: add rdx, r12
    rdx = t350;

    // 0x141b63f86: mov r12, qword ptr [rbp - 0x38]
    r12 = v6461;

    // 0x141b63f8a: or rax, r12
    rax = v8568;

    // 0x141b63f91: add r13, qword ptr [rbp - 0x28]
    r13 = v8329;

    // 0x141b63f95: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141b63fa0: mov r13, qword ptr [rbp - 0x20]
    r13 = v5198;

    // 0x141b63fa4: sub r9, r13
    r9 = t351;

    // 0x141b63fab: add r9, r13
    r9 = v8602;

    // 0x141b63fae: mov r13, rax
    r13 = v8589;

    // 0x141b63fb8: add rbx, qword ptr [rbp - 0x60]
    rbx = v8358;

    // 0x141b63fbc: sub r11, r14
    r11 = v8449;

    // 0x141b63fbf: add rbx, r14
    rbx = v8637;

    // 0x141b63fc2: sub r11, r8
    r11 = v8645;

    // 0x141b63fc5: add rbx, r8
    rbx = v8653;

    // 0x141b63fd9: add rax, r11
    rax = v8679;

    // 0x141b63fe3: add r10, qword ptr [rbp - 0x100]
    r10 = v6267;

    // 0x141b63ff7: add rax, r15
    rax = v8720;

    // 0x141b6400b: imul rdi, rax
    rdi = t352;

    // 0x141b6400f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8537;

    // 0x141b64013: sub rcx, rdx
    rcx = v8753;

    // 0x141b64016: add rcx, rax
    rcx = t353;

    // 0x141b6401d: add rdi, qword ptr [rbp - 0xa0]
    rdi = t354;

    // 0x141b64024: add rdi, qword ptr [rbp - 0x40]
    rdi = v8775;

    // 0x141b64028: add rdi, rsi
    rdi = v8783;

    // 0x141b6402b: add rdi, rdx
    rdi = v8791;

    // 0x141b6402e: add rdi, rcx
    rdi = v8799;

    // 0x141b6403b: add rax, rdi
    rax = t355;

    // 0x141b6403e: add rax, qword ptr [rbp - 0x50]
    rax = t356;

    // 0x141b64042: mov r12, r13
    r12 = v8624;

    // 0x141b6404c: pop rbp
    rbp = v2057;

    // 0x1403e4377: mov rsp, r12
    rsp = v8833;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8200;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8213;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8226;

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
    r9 = v8046;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8581;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8616;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8691;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e4387: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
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
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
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
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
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
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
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
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t406;
    *(uint8_t*)0x7fff001fef46 = t407;
    *(uint8_t*)0x7fff001fef45 = t408;
    *(uint8_t*)0x7fff001fef44 = t409;
    *(uint8_t*)0x7fff001fef43 = t410;
    *(uint8_t*)0x7fff001fef42 = t411;
    *(uint8_t*)0x7fff001fef41 = t412;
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
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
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
    *(uint8_t*)0x7fff001fef97 = t420;
    *(uint8_t*)0x7fff001fef96 = t421;
    *(uint8_t*)0x7fff001fef95 = t422;
    *(uint8_t*)0x7fff001fef94 = t423;
    *(uint8_t*)0x7fff001fef93 = t424;
    *(uint8_t*)0x7fff001fef92 = t425;
    *(uint8_t*)0x7fff001fef91 = t426;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t427;
    *(uint8_t*)0x7fff001fef9e = t428;
    *(uint8_t*)0x7fff001fef9d = t429;
    *(uint8_t*)0x7fff001fef9c = t430;
    *(uint8_t*)0x7fff001fef9b = t431;
    *(uint8_t*)0x7fff001fef9a = t432;
    *(uint8_t*)0x7fff001fef99 = t433;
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
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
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

    // 0x14041f674: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f2ad6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f2ae7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b62dd7: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b62dfb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc173527a20b9928f;

    // 0x141b62e01: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2813;

    // 0x141b62e11: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc173527a20b99290;

    // 0x141b62e17: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2843;

    // 0x141b62e3a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2869;

    // 0x141b62e51: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2900;

    // 0x141b62e8c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2856;

    // 0x141b62eae: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2989;

    // 0x141b62eb2: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141b62ec3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x141b62eed: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3088;

    // 0x141b62eff: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t448;
    *(uint8_t*)0x7fff001fedde = t449;
    *(uint8_t*)0x7fff001feddd = t450;
    *(uint8_t*)0x7fff001feddc = t451;
    *(uint8_t*)0x7fff001feddb = t452;
    *(uint8_t*)0x7fff001fedda = t453;
    *(uint8_t*)0x7fff001fedd9 = t454;
    *(uint64_t*)0x7fff001fedd8 = v3107;

    // 0x141b62f03: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t455;
    *(uint8_t*)0x7fff001fedc6 = t456;
    *(uint8_t*)0x7fff001fedc5 = t457;
    *(uint8_t*)0x7fff001fedc4 = t458;
    *(uint8_t*)0x7fff001fedc3 = t459;
    *(uint8_t*)0x7fff001fedc2 = t460;
    *(uint8_t*)0x7fff001fedc1 = t461;
    *(uint64_t*)0x7fff001fedc0 = v3111;

    // 0x141b62f2c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x141b62f37: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b62f3a: adc edx, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x141b62fa9: cmp rax, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x141b62fe8: cmp r13, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x141b63026: cmp r13, rax
    *(bytes<0>*)<sym> = t465;

    // 0x141b63031: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = t466;

    // 0x141b63037: movzx ebx, bl
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x141b6303a: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = t469;
    *(uint8_t*)0x7fff001feda2 = t470;
    *(uint8_t*)0x7fff001feda1 = t471;
    *(uint32_t*)0x7fff001feda0 = v3500;

    // 0x141b63040: and ebx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x141b63057: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6305a: adc r14d, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x141b630c9: cmp r15, rax
    *(bytes<0>*)<sym> = t474;

    // 0x141b630d0: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t475;
    *(uint8_t*)0x7fff001fee2f = t475;

    // 0x141b6310d: cmp rsi, rax
    *(bytes<0>*)<sym> = t476;

    // 0x141b63114: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t477;
    *(uint8_t*)0x7fff001fee2e = t477;

    // 0x141b63144: mov eax, esi
    *(bytes<0>*)<sym> = t478;

    // 0x141b63153: cmp rdx, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x141b6315e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3855;

    // 0x141b63165: movzx eax, al
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x141b63168: and eax, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x141b6316a: or eax, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x141b631a3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x73af7e278451f316;

    // 0x141b6320d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t484;
    *(uint8_t*)0x7fff001fedee = t485;
    *(uint8_t*)0x7fff001feded = t486;
    *(uint8_t*)0x7fff001fedec = t487;
    *(uint8_t*)0x7fff001fedeb = t488;
    *(uint8_t*)0x7fff001fedea = t489;
    *(uint8_t*)0x7fff001fede9 = t490;
    *(uint64_t*)0x7fff001fede8 = v3914;

    // 0x141b63253: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4099;

    // 0x141b63267: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4153;

    // 0x141b63278: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xec;
    *(uint64_t*)0x7fff001fed00 = v4182;

    // 0x141b63283: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3947;

    // 0x141b63287: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4201;

    // 0x141b632a8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xce7a862ed5a2ba0b;

    // 0x141b632bb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xce7a862ed5a2ba0c;

    // 0x141b632c4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4269;

    // 0x141b632d5: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xc1;
    *(uint8_t*)0x7fff001fed9d = 0x4a;
    *(uint8_t*)0x7fff001fed9c = 0xaf;
    *(uint8_t*)0x7fff001fed9b = 0xb9;
    *(uint8_t*)0x7fff001fed9a = 0xb8;
    *(uint8_t*)0x7fff001fed99 = 0xa;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x141b63307: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4338;

    // 0x141b63384: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x43;
    *(uint8_t*)0x7fff001fed16 = 0x84;
    *(uint8_t*)0x7fff001fed15 = 0xad;
    *(uint8_t*)0x7fff001fed14 = 0x17;
    *(uint8_t*)0x7fff001fed13 = 0xb5;
    *(uint8_t*)0x7fff001fed12 = 0x9c;
    *(uint8_t*)0x7fff001fed11 = 0xd3;
    *(uint64_t*)0x7fff001fed10 = v4522;

    // 0x141b633c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4594;

    // 0x141b63422: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141b63449: cmp qword ptr [rbp - 0x10], r15
    *(bytes<0>*)<sym> = v4594;

    // 0x141b6346b: cmp rdx, r15
    *(bytes<0>*)<sym> = v4678;

    // 0x141b63485: cmp r8, r13
    *(bytes<0>*)<sym> = t491;

    // 0x141b63488: adc r10d, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x141b6349b: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b634d3: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t493;
    *(uint8_t*)0x7fff001fed26 = t494;
    *(uint8_t*)0x7fff001fed25 = t495;
    *(uint8_t*)0x7fff001fed24 = t496;
    *(uint8_t*)0x7fff001fed23 = t497;
    *(uint8_t*)0x7fff001fed22 = t498;
    *(uint8_t*)0x7fff001fed21 = t499;
    *(uint64_t*)0x7fff001fed20 = v4950;

    // 0x141b63510: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t500;
    *(uint8_t*)0x7fff001fed1e = t501;
    *(uint8_t*)0x7fff001fed1d = t502;
    *(uint8_t*)0x7fff001fed1c = t503;
    *(uint8_t*)0x7fff001fed1b = t504;
    *(uint8_t*)0x7fff001fed1a = t505;
    *(uint8_t*)0x7fff001fed19 = t506;
    *(uint64_t*)0x7fff001fed18 = v5060;

    // 0x141b635d9: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v5198;

    // 0x141b6364d: cmp r9, rax
    *(bytes<0>*)<sym> = t514;

    // 0x141b63658: and eax, edx
    *(bytes<0>*)<sym> = t515;

    // 0x141b6365d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t516;
    *(uint8_t*)0x7fff001fedde = t517;
    *(uint8_t*)0x7fff001feddd = t518;
    *(uint8_t*)0x7fff001feddc = t519;
    *(uint8_t*)0x7fff001feddb = t520;
    *(uint8_t*)0x7fff001fedda = t521;
    *(uint8_t*)0x7fff001fedd9 = t522;
    *(uint64_t*)0x7fff001fedd8 = v5440;

    // 0x141b636f5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t523;
    *(uint8_t*)0x7fff001fed5e = t524;
    *(uint8_t*)0x7fff001fed5d = t525;
    *(uint8_t*)0x7fff001fed5c = t526;
    *(uint8_t*)0x7fff001fed5b = t527;
    *(uint8_t*)0x7fff001fed5a = t528;
    *(uint8_t*)0x7fff001fed59 = t529;
    *(uint64_t*)0x7fff001fed58 = v5613;

    // 0x141b63716: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t530;
    *(uint8_t*)0x7fff001fed56 = t531;
    *(uint8_t*)0x7fff001fed55 = t532;
    *(uint8_t*)0x7fff001fed54 = t533;
    *(uint8_t*)0x7fff001fed53 = t534;
    *(uint8_t*)0x7fff001fed52 = t535;
    *(uint8_t*)0x7fff001fed51 = t536;
    *(uint64_t*)0x7fff001fed50 = v5653;

    // 0x141b6375c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t537;
    *(uint8_t*)0x7fff001fed66 = t538;
    *(uint8_t*)0x7fff001fed65 = t539;
    *(uint8_t*)0x7fff001fed64 = t540;
    *(uint8_t*)0x7fff001fed63 = t541;
    *(uint8_t*)0x7fff001fed62 = t542;
    *(uint8_t*)0x7fff001fed61 = t543;
    *(uint64_t*)0x7fff001fed60 = v5735;

    // 0x141b63770: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5761;

    // 0x141b637c3: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5862;

    // 0x141b637d4: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t544;
    *(uint8_t*)0x7fff001fed2e = t545;
    *(uint8_t*)0x7fff001fed2d = t546;
    *(uint8_t*)0x7fff001fed2c = t547;
    *(uint8_t*)0x7fff001fed2b = t548;
    *(uint8_t*)0x7fff001fed2a = t549;
    *(uint8_t*)0x7fff001fed29 = t550;
    *(uint64_t*)0x7fff001fed28 = v5891;

    // 0x141b63918: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x7e;
    *(uint8_t*)0x7fff001fed36 = 0x9c;
    *(uint8_t*)0x7fff001fed35 = 0x4f;
    *(uint8_t*)0x7fff001fed34 = 0xbd;
    *(uint8_t*)0x7fff001fed33 = 0x87;
    *(uint8_t*)0x7fff001fed32 = 0x22;
    *(uint8_t*)0x7fff001fed31 = 0xfa;
    *(uint64_t*)0x7fff001fed30 = v6267;

    // 0x141b6392b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v6284;

    // 0x141b63939: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t551;
    *(uint8_t*)0x7fff001fed6e = t552;
    *(uint8_t*)0x7fff001fed6d = t553;
    *(uint8_t*)0x7fff001fed6c = t554;
    *(uint8_t*)0x7fff001fed6b = t555;
    *(uint8_t*)0x7fff001fed6a = t556;
    *(uint8_t*)0x7fff001fed69 = t557;
    *(uint64_t*)0x7fff001fed68 = v6297;

    // 0x141b63947: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v6310;

    // 0x141b63952: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t565;
    *(uint8_t*)0x7fff001fed3e = t566;
    *(uint8_t*)0x7fff001fed3d = t567;
    *(uint8_t*)0x7fff001fed3c = t568;
    *(uint8_t*)0x7fff001fed3b = t569;
    *(uint8_t*)0x7fff001fed3a = t570;
    *(uint8_t*)0x7fff001fed39 = t571;
    *(uint64_t*)0x7fff001fed38 = v6323;

    // 0x141b63977: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6353;

    // 0x141b63992: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6398;

    // 0x141b6399c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6413;

    // 0x141b639bb: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6461;

    // 0x141b639dd: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t572;
    *(uint8_t*)0x7fff001fede6 = t573;
    *(uint8_t*)0x7fff001fede5 = t574;
    *(uint8_t*)0x7fff001fede4 = t575;
    *(uint8_t*)0x7fff001fede3 = t576;
    *(uint8_t*)0x7fff001fede2 = t577;
    *(uint8_t*)0x7fff001fede1 = t578;
    *(uint64_t*)0x7fff001fede0 = v6504;

    // 0x141b63a14: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6340;

    // 0x141b63a40: mov r13d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t466;

    // 0x141b63a5c: movzx r8d, r13b
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x141b63a60: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t581;
    *(uint8_t*)0x7fff001feda6 = t582;
    *(uint8_t*)0x7fff001feda5 = t583;
    *(uint8_t*)0x7fff001feda4 = t584;
    *(uint8_t*)0x7fff001feda3 = t585;
    *(uint8_t*)0x7fff001feda2 = t586;
    *(uint8_t*)0x7fff001feda1 = t587;
    *(uint64_t*)0x7fff001feda0 = v6663;

    // 0x141b63abb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t588;
    *(uint8_t*)0x7fff001fedae = t589;
    *(uint8_t*)0x7fff001fedad = t590;
    *(uint8_t*)0x7fff001fedac = t591;
    *(uint8_t*)0x7fff001fedab = t592;
    *(uint8_t*)0x7fff001fedaa = t593;
    *(uint8_t*)0x7fff001feda9 = t594;
    *(uint64_t*)0x7fff001feda8 = v6807;

    // 0x141b63ad3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6838;

    // 0x141b63aee: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6231;

    // 0x141b63b1a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v6963;

    // 0x141b63b50: movzx ecx, cl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x141b63bc2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t597;
    *(uint8_t*)0x7fff001fedf6 = t598;
    *(uint8_t*)0x7fff001fedf5 = t599;
    *(uint8_t*)0x7fff001fedf4 = t600;
    *(uint8_t*)0x7fff001fedf3 = t601;
    *(uint8_t*)0x7fff001fedf2 = t602;
    *(uint8_t*)0x7fff001fedf1 = t603;
    *(uint64_t*)0x7fff001fedf0 = v7155;

    // 0x141b63c01: or ebx, edi
    *(bytes<0>*)<sym> = t604;

    // 0x141b63c03: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7210;

    // 0x141b63c06: adc eax, edi
    *(bytes<0>*)<sym> = t605;

    // 0x141b63c0b: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7210;

    // 0x141b63c0e: sbb eax, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x141b63c3d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t607;
    *(uint8_t*)0x7fff001fedd6 = t608;
    *(uint8_t*)0x7fff001fedd5 = t609;
    *(uint8_t*)0x7fff001fedd4 = t610;
    *(uint8_t*)0x7fff001fedd3 = t611;
    *(uint8_t*)0x7fff001fedd2 = t612;
    *(uint8_t*)0x7fff001fedd1 = t613;
    *(uint64_t*)0x7fff001fedd0 = v7343;

    // 0x141b63c4a: or eax, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x141b63c4d: add r9d, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x141b63c53: sub r9d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x141b63c56: mov eax, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x141b63c5e: and eax, edi
    *(bytes<0>*)<sym> = t617;

    // 0x141b63c60: and esi, edi
    *(bytes<0>*)<sym> = t618;

    // 0x141b63c62: and r9d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x141b63c6c: mov edx, r12d
    *(bytes<0>*)<sym> = t620;

    // 0x141b63c6f: and edx, edi
    *(bytes<0>*)<sym> = t621;

    // 0x141b63c7e: lea edi, [rcx + r12]
    *(bytes<0>*)<sym> = t620;

    // 0x141b63c82: or r12d, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x141b63c88: cmp eax, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141b63c90: cmp r9d, esi
    *(bytes<0>*)<sym> = t623;

    // 0x141b63c96: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t624;

    // 0x141b63c99: add edi, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x141b63c9e: sub edi, r12d
    *(bytes<0>*)<sym> = t626;

    // 0x141b63ca1: sub edi, eax
    *(bytes<0>*)<sym> = t627;

    // 0x141b63cad: and ebx, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x141b63cb0: and r10d, r13d
    *(bytes<0>*)<sym> = t629;

    // 0x141b63cbb: mov eax, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x141b63cbe: and eax, r13d
    *(bytes<0>*)<sym> = t631;

    // 0x141b63cc1: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = t632;
    *(uint8_t*)0x7fff001fee06 = t633;
    *(uint8_t*)0x7fff001fee05 = t634;
    *(uint8_t*)0x7fff001fee04 = t635;
    *(uint32_t*)0x7fff001fee04 = v7586;

    // 0x141b63cc4: lea eax, [r14 + r8]
    *(bytes<0>*)<sym> = t630;

    // 0x141b63cc8: or r8d, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x141b63cce: cmp edx, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x141b63cd4: add ecx, r15d
    *(bytes<0>*)<sym> = t637;

    // 0x141b63cd9: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t638;

    // 0x141b63ce3: mov edx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x141b63ce5: and edx, r15d
    *(bytes<0>*)<sym> = t640;

    // 0x141b63ce8: or edx, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x141b63ced: cmp r10d, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x141b63cf3: mov r10d, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x141b63cf6: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t643;

    // 0x141b63cf9: mov ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t624;

    // 0x141b63cfc: add r12d, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x141b63cff: neg r12d
    *(bytes<0>*)<sym> = t645;

    // 0x141b63d04: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t646;

    // 0x141b63d1c: mov r12d, edi
    *(bytes<0>*)<sym> = t647;

    // 0x141b63d1f: and r12d, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x141b63d22: or r12d, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x141b63d25: add eax, edx
    *(bytes<0>*)<sym> = t650;

    // 0x141b63d29: and ebx, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x141b63d2c: sub eax, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x141b63d2f: sub eax, r12d
    *(bytes<0>*)<sym> = t653;

    // 0x141b63d32: and r13d, eax
    *(bytes<0>*)<sym> = t654;

    // 0x141b63d4c: mov ecx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x141b63d56: cmp dword ptr [rbp - 0x2c], ebx
    *(bytes<0>*)<sym> = t656;

    // 0x141b63d65: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t657;

    // 0x141b63d75: cmp r13d, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x141b63d91: mov esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t643;

    // 0x141b63d97: add r12d, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x141b63d9a: neg r12d
    *(bytes<0>*)<sym> = t660;

    // 0x141b63d9d: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t661;

    // 0x141b63dae: movzx eax, cl
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x141b63de3: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x141b63e09: cmp dil, dl
    *(bytes<0>*)<sym> = t665;

    // 0x141b63e28: mov qword ptr [rdi + r8], r14
    *(uint8_t*)0x7fff001ff00f = t666;
    *(uint8_t*)0x7fff001ff00e = t667;
    *(uint8_t*)0x7fff001ff00d = t668;
    *(uint8_t*)0x7fff001ff00c = t669;
    *(uint8_t*)0x7fff001ff00b = t670;
    *(uint8_t*)0x7fff001ff00a = t671;
    *(uint8_t*)0x7fff001ff009 = t672;
    *(uint64_t*)0x7fff001ff008 = v8128;

    // 0x141b63e2f: cmp dl, bl
    *(bytes<0>*)<sym> = t673;

    // 0x141b63e31: mov edx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x141b63e36: lea edi, [rdx*8]
    *(bytes<0>*)<sym> = t675;

    // 0x141b63e40: cmp dl, sil
    *(bytes<0>*)<sym> = t676;

    // 0x141b63e4b: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v8187;

    // 0x141b63e55: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t684;
    *(uint8_t*)0x7fff001fee4e = t685;
    *(uint8_t*)0x7fff001fee4d = t686;
    *(uint8_t*)0x7fff001fee4c = t687;
    *(uint8_t*)0x7fff001fee4b = t688;
    *(uint8_t*)0x7fff001fee4a = t689;
    *(uint8_t*)0x7fff001fee49 = t690;
    *(uint64_t*)0x7fff001fee48 = v8200;

    // 0x141b63e5d: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v8213;

    // 0x141b63e65: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t691;
    *(uint8_t*)0x7fff001fee96 = t692;
    *(uint8_t*)0x7fff001fee95 = t693;
    *(uint8_t*)0x7fff001fee94 = t694;
    *(uint8_t*)0x7fff001fee93 = t695;
    *(uint8_t*)0x7fff001fee92 = t696;
    *(uint8_t*)0x7fff001fee91 = t697;
    *(uint64_t*)0x7fff001fee90 = v8226;

    // 0x141b63e69: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t698;
    *(uint8_t*)0x7fff001fef2e = t699;
    *(uint8_t*)0x7fff001fef2d = t700;
    *(uint8_t*)0x7fff001fef2c = t701;
    *(uint8_t*)0x7fff001fef2b = t702;
    *(uint8_t*)0x7fff001fef2a = t703;
    *(uint8_t*)0x7fff001fef29 = t704;
    *(uint64_t*)0x7fff001fef28 = v8046;

    // 0x141b63e8e: movzx eax, dil
    *(bytes<0>*)<sym> = t705;
    *(bytes<0>*)<sym> = t706;

    // 0x141b63eb0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t707;
    *(uint8_t*)0x7fff001fee0e = t708;
    *(uint8_t*)0x7fff001fee0d = t709;
    *(uint8_t*)0x7fff001fee0c = t710;
    *(uint8_t*)0x7fff001fee0b = t711;
    *(uint8_t*)0x7fff001fee0a = t712;
    *(uint8_t*)0x7fff001fee09 = t713;
    *(uint64_t*)0x7fff001fee08 = v8329;

    // 0x141b63ee7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xb2;
    *(uint8_t*)0x7fff001fedd6 = 0xd;
    *(uint8_t*)0x7fff001fedd5 = 0xda;
    *(uint8_t*)0x7fff001fedd4 = 0x32;
    *(uint8_t*)0x7fff001fedd3 = 0x44;
    *(uint8_t*)0x7fff001fedd2 = 0x1b;
    *(uint8_t*)0x7fff001fedd1 = 0xf2;
    *(uint64_t*)0x7fff001fedd0 = v8358;

    // 0x141b63f11: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8414;

    // 0x141b63f7b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t714;
    *(uint8_t*)0x7fff001fedde = t715;
    *(uint8_t*)0x7fff001feddd = t716;
    *(uint8_t*)0x7fff001feddc = t717;
    *(uint8_t*)0x7fff001feddb = t718;
    *(uint8_t*)0x7fff001fedda = t719;
    *(uint8_t*)0x7fff001fedd9 = t720;
    *(uint64_t*)0x7fff001fedd8 = v8537;

    // 0x141b63f99: mov qword ptr [rax + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t721;
    *(uint8_t*)0x7fff001fef36 = t722;
    *(uint8_t*)0x7fff001fef35 = t723;
    *(uint8_t*)0x7fff001fef34 = t724;
    *(uint8_t*)0x7fff001fef33 = t725;
    *(uint8_t*)0x7fff001fef32 = t726;
    *(uint8_t*)0x7fff001fef31 = t727;
    *(uint64_t*)0x7fff001fef30 = v8581;

    // 0x141b63fb1: mov qword ptr [rax + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t728;
    *(uint8_t*)0x7fff001fef9e = t729;
    *(uint8_t*)0x7fff001fef9d = t730;
    *(uint8_t*)0x7fff001fef9c = t731;
    *(uint8_t*)0x7fff001fef9b = t732;
    *(uint8_t*)0x7fff001fef9a = t733;
    *(uint8_t*)0x7fff001fef99 = t734;
    *(uint64_t*)0x7fff001fef98 = v8616;

    // 0x141b63fdc: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x13;
    *(uint64_t*)0x7fff001fefb0 = v8691;

    // 0x141b63ffa: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0x76;
    *(uint8_t*)0x7fff001fefdd = 0x1f;
    *(uint8_t*)0x7fff001fefdc = 0xe4;
    *(uint8_t*)0x7fff001fefdb = 0x74;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0x2f;
    *(uint64_t*)0x7fff001fefd8 = v8728;

    // 0x1403e437a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x1403e437f;

    // 0x1403e4387: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x1403e438b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;
```
