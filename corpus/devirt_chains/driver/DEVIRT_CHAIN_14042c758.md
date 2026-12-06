# Devirtualized pseudocode — chain driver_14042c758

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042c758` |
| seed | `0x1b75a1b405269c88` |
| insns_emulated | `3912` |
| expected_insns | `1254` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x103c1ae4313bde71` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6422 |
| stmts after lifting | 2493 |
| constant-only writes before fold | 1106 |
| constant-only writes after fold  | 1106 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 568 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x103c1ae4313bca29
   rcx = 0x0
   rdx = 0x0
   r12 = 0x103c1ae4313bca29
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x103c1ae4313bde73
```

## CSE common sub-expressions

```
    t1 = (v3470 * v3378)
    t2 = zext<?>(v3476)
    t3 = zext<?>(v3479)
    t4 = zext<?>(v3494)
    t5 = zext<?>(v3497)
    t6 = zext<?>(v3505)
    t7 = zext<?>(v3508)
    t8 = zext<?>(v3519)
    t9 = (v3556 >> 0x1d)
   t10 = zext<?>(v3576)
   t11 = zext<?>(v3579)
   t12 = concat(0x0, (((~(v3603) & ~(v3607)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3611)
   t14 = zext<?>(v3616)
   t15 = zext<?>(v3632)
   t16 = (v3633 << 0x1d)
   t17 = (v3520 | v3643)
   t18 = zext<?>(v3657)
   t19 = (v3517 >> 0x3a)
   t20 = concat(0x0, (extract<7:0>(v3674) + zext<?>(v3683)))
   t21 = concat(0x0, (((~(v3699) & ~(v3703)) == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v3658), ((v3712 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, ((((~(v3603) & ~(v3607)) == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, (((((~(v3603) & ~(v3607)) == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)) | (((~(v3699) & ~(v3703)) == 1) ? 0x1 : 0x0)))
   t25 = concat(0x0, ((((((~(v3603) & ~(v3607)) == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)) | (((~(v3699) & ~(v3703)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3674) + zext<?>(v3683))))
   t26 = zext<?>(v3739)
   t27 = (v3740 << 0x3a)
   t28 = (v3650 & v3749)
   t29 = (v3751 | v3742)
   t30 = (v3776 - v3758)
   t31 = (v3814 * v3285)
   t32 = (v3844 & v3792)
   t33 = (v3862 >> 0x22)
   t34 = zext<?>(v3890)
   t35 = (v3891 << 0x22)
   t36 = (v3846 - v3447)
   t37 = (v3906 + v3899)
   t38 = zext<?>(v4038)
   t39 = zext<?>(v4041)
   t40 = zext<?>(v4049)
   t41 = zext<?>(v4052)
   t42 = zext<?>(v4061)
   t43 = concat(0x0, (((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4108)
   t45 = zext<?>(v4117)
   t46 = zext<?>(v4120)
   t47 = zext<?>(v4136)
   t48 = zext<?>(v4145)
   t49 = (v4137 << 0x1d)
   t50 = (v4062 | v4153)
   t51 = concat(0x0, (extract<7:0>(v3674) + zext<?>(v4178)))
   t52 = concat(extract<63:8>(v4146), (((~(v4194) & ~(v4198)) == 1) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v4109), ((v4207 == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)))
   t55 = concat(0x0, (((((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)) | (((~(v4194) & ~(v4198)) == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, ((((((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)) | (((~(v4194) & ~(v4198)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3674) + zext<?>(v4178))))
   t57 = (v4160 & v4233)
   t58 = zext<?>(v4243)
   t59 = (v4244 << 0x3a)
   t60 = (v4235 | v4246)
   t61 = (v4028 - v4253)
   t62 = (v4283 * v3816)
   t63 = zext<?>(v4298)
   t64 = concat(extract<63:8>(v4299), extract<7:0>(v4285))
   t65 = zext<?>(v4322)
   t66 = zext<?>(v4325)
   t67 = concat(extract<63:8>(v4326), 0x0)
   t68 = concat(extract<63:8>(v4301), (extract<7:0>(v4285) & 0x7))
   t69 = zext<?>(v4374)
   t70 = zext<?>(v4388)
   t71 = concat(0x0, extract<7:0>(v4388))
   t72 = concat(0x0, (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v4299), (extract<7:0>(v4285) & 0x7))
   t74 = concat(extract<63:8>(v3816), 0x0)
   t75 = concat(0x0, (extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v4439)
   t77 = zext<?>(v4458)
   t78 = concat(0x0, ((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) << 0x3))
   t79 = concat(0x0, (((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4285) & 0x7)))
   t80 = concat(extract<63:8>(v4440), ((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) & 0x7))
   t81 = concat(extract<63:8>(v4459), ((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) & 0x7))
   t82 = zext<?>(v4496)
   t83 = concat(extract<63:8>(v4497), (extract<7:0>(v4285) >> 0x6))
   t84 = concat(extract<63:8>(v3674), (((~(v4515) & ~(v4519)) == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v4389), (extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v4389), ((v4536 == 1) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v4389), (((v4536 == 1) ? 0x1 : 0x0) & (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)))
   t88 = concat(extract<63:8>(v4389), ((((v4536 == 1) ? 0x1 : 0x0) & (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) | (((~(v4515) & ~(v4519)) == 1) ? 0x1 : 0x0)))
   t89 = concat(extract<63:8>(v4459), 0x0)
   t90 = (v4634 & v4623)
   t91 = concat(extract<63:8>(v4497), ((extract<7:0>(v4285) >> 0x6) + ((((v4536 == 1) ? 0x1 : 0x0) & (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) | (((~(v4515) & ~(v4519)) == 1) ? 0x1 : 0x0))))
   t92 = concat(extract<63:8>(v4497), (((extract<7:0>(v4285) >> 0x6) + ((((v4536 == 1) ? 0x1 : 0x0) & (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) | (((~(v4515) & ~(v4519)) == 1) ? 0x1 : 0x0))) << 0x6))
   t93 = concat(0x0, ((((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4285) & 0x7)) & 0x3f))
   t94 = concat(0x0, (((((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4285) & 0x7)) & 0x3f) | (((extract<7:0>(v4285) >> 0x6) + ((((v4536 == 1) ? 0x1 : 0x0) & (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) | (((~(v4515) & ~(v4519)) == 1) ? 0x1 : 0x0))) << 0x6)))
   t95 = zext<?>(v4707)
   t96 = (v4708 << 0x22)
   t97 = (v4642 - v4723)
   t98 = (v4725 + v4716)
   t99 = zext<?>(v4743)
  t100 = zext<?>(v4807)
  t101 = zext<?>(v4815)
  t102 = zext<?>(v4856)
  t103 = concat(0x0, (((~(v4890) & ~(v4894)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4915)
  t105 = zext<?>(v4926)
  t106 = zext<?>(v4950)
  t107 = zext<?>(v4958)
  t108 = zext<?>(v4966)
  t109 = zext<?>(v4983)
  t110 = concat(0x0, (((~(v5007) & ~(v5011)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5023)
  t112 = concat(0x0, ((v5044 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v5048)
  t114 = zext<?>(v5056)
  t115 = zext<?>(v5143)
  t116 = zext<?>(v5160)
  t117 = zext<?>(v5168)
  t118 = zext<?>(v5176)
  t119 = (v5236 * v3285)
  t120 = (v5244 ^ v5242)
  t121 = (v5248 * v5242)
  t122 = (v5259 >> 0x3c)
  t123 = (v5268 >> 0x20)
  t124 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t125 = (v5277 ^ v5255)
  t126 = (v5293 ^ v5291)
  t127 = (v5295 * v5291)
  t128 = (v5306 >> 0x3c)
  t129 = (v5315 >> 0x20)
  t130 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t131 = (v5284 * v5242)
  t132 = (v5324 ^ v5302)
  t133 = (v5335 * v5291)
  t134 = (v5342 ^ v5331)
  t135 = (v5355 ^ v5353)
  t136 = (v5368 * v5353)
  t137 = (v5379 >> 0x3c)
  t138 = (v5388 >> 0x20)
  t139 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
  t140 = (v5404 ^ v5346)
  t141 = (v5397 ^ v5375)
  t142 = (v5413 * v5353)
  t143 = (v5420 ^ v5331)
  t144 = (v5431 ^ v5424)
  t145 = (v5433 | v5406)
  t146 = concat(0x0, ((v5460 == 1) ? 0x1 : 0x0))
  t147 = (v5466 ^ v5464)
  t148 = (v5468 * v5464)
  t149 = (v5479 >> 0x3c)
  t150 = (v5488 >> 0x20)
  t151 = (v5490 >> (zext<64>(extract<7:0>(v5481)) & 0x3f))
  t152 = (v5497 ^ v5475)
  t153 = (v5504 * v5464)
  t154 = (v5511 ^ v5331)
  t155 = concat(0x0, ((v5530 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5536)
  t157 = (v5228 * v5544)
  t158 = (v5573 + v5440)
  t159 = (v5634 * v5577)
  t160 = (v5642 + v5440)
  t161 = (v5679 ^ v5675)
  t162 = (v5681 * v5675)
  t163 = (v5692 >> 0x3c)
  t164 = (v5701 >> 0x20)
  t165 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t166 = (v5710 ^ v5688)
  t167 = (v5728 ^ v5726)
  t168 = (v5730 * v5726)
  t169 = (v5741 >> 0x3c)
  t170 = (v5750 >> 0x20)
  t171 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
  t172 = (v5724 * v5675)
  t173 = (v5759 ^ v5737)
  t174 = (v5770 * v5726)
  t175 = (v5783 ^ v5781)
  t176 = (v5785 * v5781)
  t177 = (v5796 >> 0x3c)
  t178 = (v5805 >> 0x20)
  t179 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t180 = (v5814 ^ v5792)
  t181 = (v5821 * v5781)
  t182 = (v5828 ^ v5777)
  t183 = (v5839 ^ v5832)
  t184 = (v5850 ^ v5848)
  t185 = (v5852 * v5848)
  t186 = (v5863 >> 0x3c)
  t187 = (v5872 >> 0x20)
  t188 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
  t189 = (v5881 ^ v5859)
  t190 = (v5888 * v5848)
  t191 = (v5895 ^ v5777)
  t192 = (v5906 ^ v5899)
  t193 = (v5766 ^ v5777)
  t194 = (v5933 + v5915)
  t195 = (v5908 | v5841)
  t196 = concat(0x0, ((v5955 == 1) ? 0x1 : 0x0))
  t197 = (v5961 ^ v5959)
  t198 = (v5963 * v5959)
  t199 = (v5974 >> 0x3c)
  t200 = (v5983 >> 0x20)
  t201 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t202 = (v5992 ^ v5970)
  t203 = (v5999 * v5959)
  t204 = (v6006 ^ v5777)
  t205 = concat(0x0, ((v6025 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6031)
  t207 = (v5935 * v6039)
  t208 = (v6267 - v6241)
  t209 = (v6449 - v6456)
  t210 = (v6476 ^ v6472)
  t211 = (v6478 * v6472)
  t212 = (v6489 >> 0x3c)
  t213 = (v6498 >> 0x20)
  t214 = (v6500 >> (zext<64>(extract<7:0>(v6491)) & 0x3f))
  t215 = (v6514 + v6464)
  t216 = (v6507 ^ v6485)
  t217 = (v6524 * v6472)
  t218 = (v6537 ^ v6535)
  t219 = (v6539 * v6535)
  t220 = (v6550 >> 0x3c)
  t221 = (v6559 >> 0x20)
  t222 = (v6561 >> (zext<64>(extract<7:0>(v6552)) & 0x3f))
  t223 = (v6568 ^ v6546)
  t224 = (v6575 * v6535)
  t225 = (v6531 ^ v6582)
  t226 = (v6597 ^ v6590)
  t227 = concat(0x0, ((v6611 == 0) ? 0x1 : 0x0))
  t228 = (v6628 ^ v6626)
  t229 = (v6632 * v6626)
  t230 = (v6643 >> 0x3c)
  t231 = (v6652 >> 0x20)
  t232 = (v6654 >> (zext<64>(extract<7:0>(v6645)) & 0x3f))
  t233 = (v6661 ^ v6639)
  t234 = (v6668 * v6626)
  t235 = (v6675 ^ v6582)
  t236 = (v6686 ^ v6679)
  t237 = concat(0x0, ((v6700 == 0) ? 0x1 : 0x0))
  t238 = (v6695 | v6606)
  t239 = concat(extract<63:8>(v6606), ((v6720 == 1) ? 0x1 : 0x0))
  t240 = (v6726 ^ v6724)
  t241 = (v6730 * v6724)
  t242 = (v6741 >> 0x3c)
  t243 = (v6750 >> 0x20)
  t244 = (v6752 >> (zext<64>(extract<7:0>(v6743)) & 0x3f))
  t245 = concat(extract<63:8>(v6606), 0x0)
  t246 = (v6759 ^ v6737)
  t247 = (v6773 * v6724)
  t248 = (v6780 ^ v6582)
  t249 = concat(0x0, ((v6806 == 0) ? 0x1 : 0x0))
  t250 = concat(0x0, ((v6806 == 1) ? 0x1 : 0x0))
  t251 = (v6728 ^ v6847)
  t252 = (v6849 * v6847)
  t253 = (v6860 >> 0x3c)
  t254 = (v6869 >> 0x20)
  t255 = (v6871 >> (zext<64>(extract<7:0>(v6862)) & 0x3f))
  t256 = (v6878 ^ v6856)
  t257 = (v6885 * v6847)
  t258 = (v6892 ^ v6582)
  t259 = (v6922 - v6914)
  t260 = (v6932 + v6924)
  t261 = (v6944 ^ v6942)
  t262 = (v6946 * v6942)
  t263 = (v6957 >> 0x3c)
  t264 = (v6966 >> 0x20)
  t265 = (v6968 >> (zext<64>(extract<7:0>(v6959)) & 0x3f))
  t266 = (v6975 ^ v6953)
  t267 = (v6982 * v6942)
  t268 = (v6989 ^ v5331)
  t269 = (v7043 - v7030)
  t270 = (v7070 - v6914)
  t271 = (v7096 + v7088)
  t272 = (v5677 ^ v7106)
  t273 = (v7110 * v7106)
  t274 = (v7121 >> 0x3c)
  t275 = (v7130 >> 0x20)
  t276 = (v7132 >> (zext<64>(extract<7:0>(v7123)) & 0x3f))
  t277 = (v7148 ^ v7146)
  t278 = (v7150 * v7146)
  t279 = (v7161 >> 0x3c)
  t280 = (v7170 >> 0x20)
  t281 = (v7172 >> (zext<64>(extract<7:0>(v7163)) & 0x3f))
  t282 = (v7139 ^ v7117)
  t283 = (v7186 * v7106)
  t284 = (v7179 ^ v7157)
  t285 = (v7197 * v7146)
  t286 = (v7204 ^ v7193)
  t287 = (v7215 ^ v7208)
  t288 = (v7226 ^ v7224)
  t289 = (v7228 * v7224)
  t290 = (v7239 >> 0x3c)
  t291 = (v7248 >> 0x20)
  t292 = (v7250 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
  t293 = (v7257 ^ v7235)
  t294 = (v7264 * v7224)
  t295 = (v7271 ^ v7193)
  t296 = (v7282 ^ v7275)
  t297 = (v7284 | v7217)
  t298 = concat(extract<63:8>(v7235), ((v7320 == 1) ? 0x1 : 0x0))
  t299 = (v7326 ^ v7324)
  t300 = (v7328 * v7324)
  t301 = (v7339 >> 0x3c)
  t302 = (v7348 >> 0x20)
  t303 = (v7350 >> (zext<64>(extract<7:0>(v7341)) & 0x3f))
  t304 = concat(extract<63:8>(v7235), 0x0)
  t305 = (v7357 ^ v7335)
  t306 = (v7371 * v7324)
  t307 = (v7378 ^ v7193)
  t308 = concat(0x0, ((v7404 == 1) ? 0x1 : 0x0))
  t309 = (v7108 ^ v7410)
  t310 = (v7412 * v7410)
  t311 = (v7423 >> 0x3c)
  t312 = (v7432 >> 0x20)
  t313 = (v7434 >> (zext<64>(extract<7:0>(v7425)) & 0x3f))
  t314 = (v7441 ^ v7419)
  t315 = (v7468 * v7410)
  t316 = (v7475 ^ v7193)
  t317 = (v7479 - v6914)
  t318 = (v7518 + v7510)
  t319 = (v7528 + v3272)
  t320 = zext<?>(v7587)
  t321 = zext<?>(v7590)
  t322 = (v7602 ^ v7598)
  t323 = (v7604 * v7598)
  t324 = (v7615 >> 0x3c)
  t325 = (v7624 >> 0x20)
  t326 = (v7626 >> (zext<64>(extract<7:0>(v7617)) & 0x3f))
  t327 = (v7640 * v7591)
  t328 = (v7600 ^ v7646)
  t329 = (v7648 * v7646)
  t330 = (v7659 >> 0x3c)
  t331 = (v7668 >> 0x20)
  t332 = (v7670 >> (zext<64>(extract<7:0>(v7661)) & 0x3f))
  t333 = (v7633 ^ v7611)
  t334 = (v7684 * v7598)
  t335 = (v7677 ^ v7655)
  t336 = (v7695 * v7646)
  t337 = (v7702 ^ v7691)
  t338 = (v7713 ^ v7706)
  t339 = zext<?>(v7733)
  t340 = concat(extract<63:8>(v7734), (extract<7:0>(v7706) ^ 0xa9))
  t341 = concat(extract<63:8>(v7734), ((extract<7:0>(v7706) ^ 0xa9) + 0x9))
  t342 = zext<?>(v7755)
  t343 = (v7765 * v7763)
  t344 = (v7773 - v7771)
  t345 = (v7805 * v7796)
  t346 = (v7822 * v7796)
  t347 = (v7796 * v7775)
  t348 = (v7771 + v7828)
  t349 = (v7642 - v7832)
  t350 = (v7753 - v7832)
  t351 = (v7876 - v7828)
  t352 = (v7767 - v7892)
  t353 = (v7916 + v7908)
  t354 = (v7926 - v7832)
  t355 = (v7990 - v7974)
  t356 = (v8036 + v7566)
  t357 = (v8038 + 0xfffffffffff92808)
  t358 = zext<?>(v8093)
  t359 = (v8112 | v8105)
  t360 = (v8121 | v6613)
  t361 = (v8123 | v8114)
  t362 = (v8137 * v8096)
  t363 = (v8143 * v8096)
  t364 = (v8145 + v3287)
  t365 = (v8149 * v8168)
  t366 = (v8175 + v8139)
  t367 = (v8283 * v8266)
  t368 = (v8295 - v8291)
  t369 = (v8315 * v8317)
  t370 = (v8331 * v8219)
  t371 = (v8344 + v8338)
  t372 = (v8377 * v8168)
  t373 = (v8408 + v8281)
  t374 = (v8496 * v7715)
  t375 = (v8502 * v8504)
  t376 = (v8498 + v8506)
  t377 = (v8534 * v8504)
  t378 = (v8576 + v8510)
  t379 = zext<?>(v8605)
  t380 = zext<?>(v8626)
  t381 = zext<?>(v8635)
  t382 = zext<?>(v8644)
  t383 = (v8649 * v8645)
  t384 = (v8663 * v8504)
  t385 = -(v8504)
  t386 = (v8651 + v8677)
  t387 = (v8612 + v8677)
  t388 = (v8737 + v8729)
  t389 = (v8826 - v8828)
  t390 = (v8850 - v8842)
  t391 = (v8860 + v8852)
  t392 = (v8876 - v8842)
  t393 = (v8898 - v8842)
  t394 = (v8926 + v8924)
  t395 = (v8842 + v3272)
  t396 = (v8960 + v8952)
  t397 = (v7824 + v8993)
  t398 = (v9009 + v9001)
  t399 = (v9031 + v9023)
  t400 = (v8993 + v9054)
  t401 = (v9084 + v9074)
  t402 = (v9098 + v3300)
  t403 = (v9148 + v9140)
  t404 = (v9150 + v8040)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2050)
  t413 = extract<55:48>(v2050)
  t414 = extract<47:40>(v2050)
  t415 = extract<39:32>(v2050)
  t416 = extract<31:24>(v2050)
  t417 = extract<23:16>(v2050)
  t418 = extract<15:8>(v2050)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2058)
  t427 = extract<55:48>(v2058)
  t428 = extract<47:40>(v2058)
  t429 = extract<39:32>(v2058)
  t430 = extract<31:24>(v2058)
  t431 = extract<23:16>(v2058)
  t432 = extract<15:8>(v2058)
  t433 = extract<63:56>(v2056)
  t434 = extract<55:48>(v2056)
  t435 = extract<47:40>(v2056)
  t436 = extract<39:32>(v2056)
  t437 = extract<31:24>(v2056)
  t438 = extract<23:16>(v2056)
  t439 = extract<15:8>(v2056)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2055)
  t455 = extract<55:48>(v2055)
  t456 = extract<47:40>(v2055)
  t457 = extract<39:32>(v2055)
  t458 = extract<31:24>(v2055)
  t459 = extract<23:16>(v2055)
  t460 = extract<15:8>(v2055)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = extract<63:56>(v2403)
  t469 = extract<55:48>(v2403)
  t470 = extract<47:40>(v2403)
  t471 = extract<39:32>(v2403)
  t472 = extract<31:24>(v2403)
  t473 = extract<23:16>(v2403)
  t474 = extract<15:8>(v2403)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2049)
  t483 = extract<55:48>(v2049)
  t484 = extract<47:40>(v2049)
  t485 = extract<39:32>(v2049)
  t486 = extract<31:24>(v2049)
  t487 = extract<23:16>(v2049)
  t488 = extract<15:8>(v2049)
  t489 = extract<63:56>(v3287)
  t490 = extract<55:48>(v3287)
  t491 = extract<47:40>(v3287)
  t492 = extract<39:32>(v3287)
  t493 = extract<31:24>(v3287)
  t494 = extract<23:16>(v3287)
  t495 = extract<15:8>(v3287)
  t496 = extract<63:56>(v3313)
  t497 = extract<55:48>(v3313)
  t498 = extract<47:40>(v3313)
  t499 = extract<39:32>(v3313)
  t500 = extract<31:24>(v3313)
  t501 = extract<23:16>(v3313)
  t502 = extract<15:8>(v3313)
  t503 = extract<63:56>(v3326)
  t504 = extract<55:48>(v3326)
  t505 = extract<47:40>(v3326)
  t506 = extract<39:32>(v3326)
  t507 = extract<31:24>(v3326)
  t508 = extract<23:16>(v3326)
  t509 = extract<15:8>(v3326)
  t510 = extract<63:56>(v3352)
  t511 = extract<55:48>(v3352)
  t512 = extract<47:40>(v3352)
  t513 = extract<39:32>(v3352)
  t514 = extract<31:24>(v3352)
  t515 = extract<23:16>(v3352)
  t516 = extract<15:8>(v3352)
  t517 = extract<63:56>(v3365)
  t518 = extract<55:48>(v3365)
  t519 = extract<47:40>(v3365)
  t520 = extract<39:32>(v3365)
  t521 = extract<31:24>(v3365)
  t522 = extract<23:16>(v3365)
  t523 = extract<15:8>(v3365)
  t524 = extract<63:56>(v3378)
  t525 = extract<55:48>(v3378)
  t526 = extract<47:40>(v3378)
  t527 = extract<39:32>(v3378)
  t528 = extract<31:24>(v3378)
  t529 = extract<23:16>(v3378)
  t530 = extract<15:8>(v3378)
  t531 = extract<31:0>(v3472)
  t532 = (v3476 & 0x1fffffff)
  t533 = extract<31:24>(v3479)
  t534 = extract<23:16>(v3479)
  t535 = extract<15:8>(v3479)
  t536 = (v3494 & 0x1fffffff)
  t537 = (v3505 + 0x38)
  t538 = (v3508 & 0x1fffffff)
  t539 = extract<63:56>(v3472)
  t540 = extract<55:48>(v3472)
  t541 = extract<47:40>(v3472)
  t542 = extract<39:32>(v3472)
  t543 = extract<31:24>(v3472)
  t544 = extract<23:16>(v3472)
  t545 = extract<15:8>(v3472)
  t546 = extract<31:0>(v3569)
  t547 = (v3576 & 0x1fffffff)
  t548 = extract<31:24>(v3579)
  t549 = extract<23:16>(v3579)
  t550 = extract<15:8>(v3579)
  t551 = extract<7:0>(v3579)
  t552 = -(v3497)
  t553 = extract<31:0>((v3609 + v3569))
  t554 = (v3611 & 0x1fffffff)
  t555 = (v3519 - v3497)
  t556 = (v3611 + zext<?>(v3626))
  t557 = (v3632 & 0x1fffffff)
  t558 = (v3657 - v3616)
  t559 = -(v3616)
  t560 = ((((((~(v3603) & ~(v3607)) == 1) ? 0x1 : 0x0) & ((v3712 == 1) ? 0x1 : 0x0)) | (((~(v3699) & ~(v3703)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3674) + zext<?>(v3683)))
  t561 = zext<?>(v3738)
  t562 = extract<63:56>(v3285)
  t563 = extract<55:48>(v3285)
  t564 = extract<47:40>(v3285)
  t565 = extract<39:32>(v3285)
  t566 = extract<31:24>(v3285)
  t567 = extract<23:16>(v3285)
  t568 = extract<15:8>(v3285)
  t569 = extract<63:56>(v3829)
  t570 = extract<55:48>(v3829)
  t571 = extract<47:40>(v3829)
  t572 = extract<39:32>(v3829)
  t573 = extract<31:24>(v3829)
  t574 = extract<23:16>(v3829)
  t575 = extract<15:8>(v3829)
  t576 = extract<63:56>(v3864)
  t577 = extract<55:48>(v3864)
  t578 = extract<47:40>(v3864)
  t579 = extract<39:32>(v3864)
  t580 = extract<31:24>(v3864)
  t581 = extract<23:16>(v3864)
  t582 = extract<15:8>(v3864)
  t583 = (extract<31:0>(v3864) + zext<?>(v3884))
  t584 = extract<31:0>(v4036)
  t585 = (v4038 & 0x1fffffff)
  t586 = (v4049 + 0x38)
  t587 = (v4052 & 0x1fffffff)
  t588 = (v3479 - v4041)
  t589 = extract<31:0>(v4106)
  t590 = extract<31:0>((v4109 + v3569))
  t591 = (v4117 & 0x1fffffff)
  t592 = (v4061 - v4041)
  t593 = ((extract<31:0>(v3569) + v4108) + zext<?>(v4130))
  t594 = (0x1fffffff & v4136)
  t595 = (v4145 - v4120)
  t596 = (v3579 - v4120)
  t597 = (v4108 & 0x1fffffff)
  t598 = ((((((~(v4100) & ~(v4104)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)) | (((~(v4194) & ~(v4198)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3674) + zext<?>(v4178)))
  t599 = zext<?>(v4242)
  t600 = extract<63:56>(v4268)
  t601 = extract<55:48>(v4268)
  t602 = extract<47:40>(v4268)
  t603 = extract<39:32>(v4268)
  t604 = extract<31:24>(v4268)
  t605 = extract<23:16>(v4268)
  t606 = extract<15:8>(v4268)
  t607 = extract<31:0>(v4285)
  t608 = (v4322 >> 0x2)
  t609 = extract<63:56>(v4285)
  t610 = extract<55:48>(v4285)
  t611 = extract<47:40>(v4285)
  t612 = extract<39:32>(v4285)
  t613 = extract<31:24>(v4285)
  t614 = extract<23:16>(v4285)
  t615 = extract<15:8>(v4285)
  t616 = (v4374 >> 0x3)
  t617 = -((extract<7:0>(v4285) & 0x7))
  t618 = extract<31:0>(v4431)
  t619 = extract<31:0>(v4450)
  t620 = -(((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) & 0x7))
  t621 = ((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) & 0x7)
  t622 = (((((extract<7:0>(v4388) + (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v4285) & 0x7)) & 0x3f) | (((extract<7:0>(v4285) >> 0x6) + ((((v4536 == 1) ? 0x1 : 0x0) & (((~(v4406) & ~(v4410)) == 1) ? 0x1 : 0x0)) | (((~(v4515) & ~(v4519)) == 1) ? 0x1 : 0x0))) << 0x6))
  t623 = (extract<31:0>(v3864) + zext<?>(v4701))
  t624 = (extract<31:0>(v3378) * 0x32905521)
  t625 = (v4743 & 0x7ff)
  t626 = extract<63:56>(v4761)
  t627 = extract<55:48>(v4761)
  t628 = extract<47:40>(v4761)
  t629 = extract<39:32>(v4761)
  t630 = extract<31:24>(v4743)
  t631 = extract<23:16>(v4743)
  t632 = extract<15:8>(v4743)
  t633 = (v4743 >> 0xb)
  t634 = -(extract<15:0>(v4807))
  t635 = (v4856 + extract<31:0>(v4896))
  t636 = (v4915 & 0x7ff)
  t637 = (0x7ff & v4915)
  t638 = (v4915 << 0xb)
  t639 = (v4958 | v4815)
  t640 = (v4743 >> 0x16)
  t641 = -(extract<15:0>(v4926))
  t642 = (v5023 & 0x7ff)
  t643 = (extract<31:0>(v5046) & extract<31:0>(v4896))
  t644 = (v5048 | extract<31:0>(v5013))
  t645 = (v4983 + v5056)
  t646 = (v5143 << 0x16)
  t647 = (v4966 & 0x3fffff)
  t648 = (v5168 | v5160)
  t649 = extract<31:24>(v5176)
  t650 = extract<23:16>(v5176)
  t651 = extract<15:8>(v5176)
  t652 = extract<63:56>(v5246)
  t653 = extract<55:48>(v5246)
  t654 = extract<47:40>(v5246)
  t655 = extract<39:32>(v5246)
  t656 = extract<31:24>(v5246)
  t657 = extract<23:16>(v5246)
  t658 = extract<15:8>(v5246)
  t659 = (v5515 - v5522)
  t660 = (extract<31:0>(v5534) & extract<31:0>(v5462))
  t661 = extract<63:56>(v5544)
  t662 = extract<55:48>(v5544)
  t663 = extract<47:40>(v5544)
  t664 = extract<39:32>(v5544)
  t665 = extract<31:24>(v5536)
  t666 = extract<23:16>(v5536)
  t667 = extract<15:8>(v5536)
  t668 = extract<63:56>(v5915)
  t669 = extract<55:48>(v5915)
  t670 = extract<47:40>(v5915)
  t671 = extract<39:32>(v5915)
  t672 = extract<31:24>(v5915)
  t673 = extract<23:16>(v5915)
  t674 = extract<15:8>(v5915)
  t675 = (v6010 - v6017)
  t676 = (extract<31:0>(v6029) & extract<31:0>(v5957))
  t677 = extract<63:56>(v6032)
  t678 = extract<55:48>(v6032)
  t679 = extract<47:40>(v6032)
  t680 = extract<39:32>(v6032)
  t681 = extract<31:24>(v6031)
  t682 = extract<23:16>(v6031)
  t683 = extract<15:8>(v6031)
  t684 = (v6784 - v6791)
  t685 = extract<63:56>(v6896)
  t686 = extract<55:48>(v6896)
  t687 = extract<47:40>(v6896)
  t688 = extract<39:32>(v6896)
  t689 = extract<31:24>(v6896)
  t690 = extract<23:16>(v6896)
  t691 = extract<15:8>(v6896)
  t692 = extract<63:56>(v6993)
  t693 = extract<55:48>(v6993)
  t694 = extract<47:40>(v6993)
  t695 = extract<39:32>(v6993)
  t696 = extract<31:24>(v6993)
  t697 = extract<23:16>(v6993)
  t698 = extract<15:8>(v6993)
  t699 = extract<63:56>(v7030)
  t700 = extract<55:48>(v7030)
  t701 = extract<47:40>(v7030)
  t702 = extract<39:32>(v7030)
  t703 = extract<31:24>(v7030)
  t704 = extract<23:16>(v7030)
  t705 = extract<15:8>(v7030)
  t706 = (v7382 - v7389)
  t707 = extract<31:0>(v7585)
  t708 = (v7587 >> 0x8)
  t709 = extract<63:56>(v7715)
  t710 = extract<55:48>(v7715)
  t711 = extract<47:40>(v7715)
  t712 = extract<39:32>(v7715)
  t713 = extract<31:24>(v7715)
  t714 = extract<23:16>(v7715)
  t715 = extract<15:8>(v7715)
  t716 = extract<31:0>(v7706)
  t717 = (extract<31:0>(v7751) >> (zext<32>(((extract<7:0>(v7706) ^ 0xa9) + 0x9)) & 0x1f))
  t718 = extract<63:56>(v7807)
  t719 = extract<55:48>(v7807)
  t720 = extract<47:40>(v7807)
  t721 = extract<39:32>(v7807)
  t722 = extract<31:24>(v7807)
  t723 = extract<23:16>(v7807)
  t724 = extract<15:8>(v7807)
  t725 = extract<63:56>(v8040)
  t726 = extract<55:48>(v8040)
  t727 = extract<47:40>(v8040)
  t728 = extract<39:32>(v8040)
  t729 = extract<31:24>(v8040)
  t730 = extract<23:16>(v8040)
  t731 = extract<15:8>(v8040)
  t732 = extract<63:56>(v8028)
  t733 = extract<55:48>(v8028)
  t734 = extract<47:40>(v8028)
  t735 = extract<39:32>(v8028)
  t736 = extract<31:24>(v8028)
  t737 = extract<23:16>(v8028)
  t738 = extract<15:8>(v8028)
  t739 = zext<?>(v8092)
  t740 = extract<63:56>(v8179)
  t741 = extract<55:48>(v8179)
  t742 = extract<47:40>(v8179)
  t743 = extract<39:32>(v8179)
  t744 = extract<31:24>(v8179)
  t745 = extract<23:16>(v8179)
  t746 = extract<15:8>(v8179)
  t747 = extract<63:56>(v8352)
  t748 = extract<55:48>(v8352)
  t749 = extract<47:40>(v8352)
  t750 = extract<39:32>(v8352)
  t751 = extract<31:24>(v8352)
  t752 = extract<23:16>(v8352)
  t753 = extract<15:8>(v8352)
  t754 = extract<63:56>(v8389)
  t755 = extract<55:48>(v8389)
  t756 = extract<47:40>(v8389)
  t757 = extract<39:32>(v8389)
  t758 = extract<31:24>(v8389)
  t759 = extract<23:16>(v8389)
  t760 = extract<15:8>(v8389)
  t761 = extract<63:56>(v8416)
  t762 = extract<55:48>(v8416)
  t763 = extract<47:40>(v8416)
  t764 = extract<39:32>(v8416)
  t765 = extract<31:24>(v8416)
  t766 = extract<23:16>(v8416)
  t767 = extract<15:8>(v8416)
  t768 = extract<63:56>(v8435)
  t769 = extract<55:48>(v8435)
  t770 = extract<47:40>(v8435)
  t771 = extract<39:32>(v8435)
  t772 = extract<31:24>(v8435)
  t773 = extract<23:16>(v8435)
  t774 = extract<15:8>(v8435)
  t775 = (0x21d9413 * v4743)
  t776 = (v8605 + 0xb969474e)
  t777 = (v8626 + 0x6402e95)
  t778 = extract<63:56>(v8807)
  t779 = extract<55:48>(v8807)
  t780 = extract<47:40>(v8807)
  t781 = extract<39:32>(v8807)
  t782 = extract<31:24>(v8807)
  t783 = extract<23:16>(v8807)
  t784 = extract<15:8>(v8807)
  t785 = extract<63:56>(v8974)
  t786 = extract<55:48>(v8974)
  t787 = extract<47:40>(v8974)
  t788 = extract<39:32>(v8974)
  t789 = extract<31:24>(v8974)
  t790 = extract<23:16>(v8974)
  t791 = extract<15:8>(v8974)
  t792 = extract<7:0>(v9224)
  t793 = (0x2 * extract<7:0>(v9224))
  t794 = (0x3 * extract<7:0>(v9224))
  t795 = (0x4 * extract<7:0>(v9224))
  t796 = (0x5 * extract<7:0>(v9224))
  t797 = (0x6 * extract<7:0>(v9224))
  t798 = (0x7 * extract<7:0>(v9224))
  t799 = (0x8 * extract<7:0>(v9224))
  t800 = (0x9 * extract<7:0>(v9224))
  t801 = (0xa * extract<7:0>(v9224))
  t802 = (0xb * extract<7:0>(v9224))
  t803 = (0xc * extract<7:0>(v9224))
  t804 = (0xd * extract<7:0>(v9224))
  t805 = (0xe * extract<7:0>(v9224))
  t806 = (0xf * extract<7:0>(v9224))
  t807 = (0x10 * extract<7:0>(v9224))
  t808 = (0x11 * extract<7:0>(v9224))
  t809 = (0x12 * extract<7:0>(v9224))
  t810 = (0x13 * extract<7:0>(v9224))
  t811 = (0x14 * extract<7:0>(v9224))
  t812 = (0x15 * extract<7:0>(v9224))
  t813 = (0x16 * extract<7:0>(v9224))
  t814 = (0x17 * extract<7:0>(v9224))
  t815 = (0x18 * extract<7:0>(v9224))
  t816 = (0x19 * extract<7:0>(v9224))
  t817 = (0x1a * extract<7:0>(v9224))
  t818 = (0x1b * extract<7:0>(v9224))
  t819 = (0x1c * extract<7:0>(v9224))
  t820 = (0x1d * extract<7:0>(v9224))
  t821 = (0x1e * extract<7:0>(v9224))
  t822 = (0x1f * extract<7:0>(v9224))
  t823 = (0x20 * extract<7:0>(v9224))
  t824 = (0x21 * extract<7:0>(v9224))
  t825 = (0x22 * extract<7:0>(v9224))
  t826 = (0x23 * extract<7:0>(v9224))
  t827 = (0x24 * extract<7:0>(v9224))
  t828 = (0x25 * extract<7:0>(v9224))
  t829 = (0x26 * extract<7:0>(v9224))
  t830 = (0x27 * extract<7:0>(v9224))
  t831 = (0x28 * extract<7:0>(v9224))
  t832 = (0x29 * extract<7:0>(v9224))
  t833 = (0x2a * extract<7:0>(v9224))
  t834 = (0x2b * extract<7:0>(v9224))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140061210: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141551450: mov rbp, rsp
    rbp = v2770;

    // 0x14155145f: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141551467: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14155146f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1415514ae: mov rdx, rsi
    rdx = v2856;

    // 0x1415514bf: mov rcx, rsi
    rcx = v2879;

    // 0x1415514c2: mov r15, rsi
    r15 = v2879;

    // 0x1415514d9: mov rbx, rdx
    rbx = v2858;

    // 0x1415514e0: add rsi, rax
    rsi = v2860;

    // 0x1415514ed: mov rax, rdi
    rax = v2796;

    // 0x1415514f9: mov r9, rdi
    r9 = v2796;

    // 0x141551504: mov rcx, r8
    rcx = v2792;

    // 0x14155151a: add rcx, rdi
    rcx = v2984;

    // 0x14155151d: mov r8, rcx
    r8 = v2999;

    // 0x141551528: add rcx, rax
    rcx = v2946;

    // 0x141551545: add rdx, rdx
    rdx = v3043;

    // 0x141551548: lea rax, [rcx + rdi]
    rax = v3031;

    // 0x14155154c: mov r9, rax
    r9 = v3058;

    // 0x14155154f: sub rax, rdx
    rax = v3058;

    // 0x141551556: mov r10, rcx
    r10 = v3023;

    // 0x14155159c: mov rdi, r15
    rdi = v2883;

    // 0x1415515dd: mov r9, rdx
    r9 = v3268;

    // 0x1415515e0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1415515eb: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x1415515f0: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1415515fc: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14155160b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14155161a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141551635: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141551644: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141551653: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141551680: sub rcx, rax
    rcx = v3413;

    // 0x141551690: add rax, rdi
    rax = v3188;

    // 0x141551693: mov r11, rdi
    r11 = v3188;

    // 0x14155169a: mov r13, r9
    r13 = v3270;

    // 0x1415516ba: imul rcx, r8
    rcx = t1;

    // 0x1415516be: mov eax, ecx
    rax = t2;

    // 0x1415516c0: and eax, ebx
    rax = t3;

    // 0x1415516c5: lea r9d, [rdi + rcx]
    r9 = t4;

    // 0x1415516c9: and r9d, ebx
    r9 = t5;

    // 0x1415516cc: lea eax, [rdi + rcx]
    rax = t6;

    // 0x1415516cf: add eax, 0x38
    rax = t7;

    // 0x1415516d2: mov r8, rcx
    r8 = v3472;

    // 0x1415516d5: and eax, ebx
    rax = t8;

    // 0x1415516d7: mov rsi, rdi
    rsi = v3455;

    // 0x1415516e6: mov r12, rcx
    r12 = v3472;

    // 0x1415516ed: shr r12, 0x1d
    r12 = t9;

    // 0x1415516f1: mov ecx, r12d
    rcx = t10;

    // 0x1415516f4: and ecx, ebx
    rcx = t11;

    // 0x1415516fe: seta cl
    rcx = t12;

    // 0x141551701: lea r10d, [rcx + r12]
    r10 = t13;

    // 0x141551705: lea r14d, [r10 + rsi]
    r14 = t13;

    // 0x141551709: and r14d, ebx
    r14 = t14;

    // 0x14155170f: adc esi, r10d
    rsi = t15;

    // 0x141551712: mov r9d, esi
    r9 = t15;

    // 0x141551715: shl rsi, 0x1d
    rsi = t16;

    // 0x141551719: or rax, rsi
    rax = t17;

    // 0x14155171c: and r9d, ebx
    r9 = t18;

    // 0x14155171f: mov rsi, rdi
    rsi = v3455;

    // 0x141551726: shr r8, 0x3a
    r8 = t19;

    // 0x14155172d: adc sil, r8b
    rsi = t20;

    // 0x141551733: seta dl
    rdx = t21;

    // 0x14155173d: sete r9b
    r9 = t22;

    // 0x141551741: and cl, r9b
    rcx = t23;

    // 0x141551744: or cl, dl
    rcx = t24;

    // 0x141551746: add cl, sil
    rcx = t25;

    // 0x141551749: movzx edx, cl
    rdx = t26;

    // 0x14155174c: shl rdx, 0x3a
    rdx = t27;

    // 0x14155175a: and rax, rcx
    rax = t28;

    // 0x14155175d: or rax, rdx
    rax = t29;

    // 0x141551760: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2826;

    // 0x141551764: mov r14, r13
    r14 = v3453;

    // 0x141551767: or rsi, r13
    rsi = v3765;

    // 0x14155176a: mov rdx, r11
    rdx = v3447;

    // 0x14155176d: sub rdx, rax
    rdx = t30;

    // 0x141551770: imul rdx, rsi
    rdx = v3778;

    // 0x141551789: mov rax, rdi
    rax = v3455;

    // 0x141551799: mov r9, r15
    r9 = v3285;

    // 0x1415517a0: imul r10, r15
    r10 = t31;

    // 0x1415517a8: lea rdx, [rdi + r10]
    rdx = v3829;

    // 0x1415517ac: and rdx, rcx
    rdx = t32;

    // 0x1415517af: mov r15, rdi
    r15 = v3455;

    // 0x1415517b6: mov rcx, r10
    rcx = v3829;

    // 0x1415517b9: shr rcx, 0x22
    rcx = t33;

    // 0x1415517c4: adc r15d, ecx
    r15 = t34;

    // 0x1415517c7: shl r15, 0x22
    r15 = t35;

    // 0x1415517cb: sub rdx, r11
    rdx = t36;

    // 0x1415517ce: add rdx, r15
    rdx = t37;

    // 0x1415517db: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2798;

    // 0x1415517e2: mov r10, qword ptr [rbp - 0x58]
    r10 = v3190;

    // 0x14155180b: sub rax, r15
    rax = v3962;

    // 0x14155182b: add r15, r11
    r15 = v3447;

    // 0x14155182e: mov r10, r11
    r10 = v3447;

    // 0x141551839: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3472;

    // 0x14155183d: lea ecx, [rax + rdx]
    rcx = t38;

    // 0x141551840: and ecx, ebx
    rcx = t39;

    // 0x141551842: lea r15d, [rax + rdx]
    r15 = t40;

    // 0x141551846: add r15d, 0x38
    r15 = t41;

    // 0x14155184a: and r15d, ebx
    r15 = t42;

    // 0x14155184d: mov rdx, rax
    rdx = v4034;

    // 0x141551850: mov r11, rax
    r11 = v4034;

    // 0x141551860: seta al
    rax = t43;

    // 0x141551863: add edx, eax
    rdx = t44;

    // 0x141551865: lea edi, [rdx + r12]
    rdi = t45;

    // 0x141551869: and edi, ebx
    rdi = t46;

    // 0x14155186e: adc r12d, edx
    r12 = t47;

    // 0x141551871: and ebx, r12d
    rbx = t48;

    // 0x141551874: shl r12, 0x1d
    r12 = t49;

    // 0x141551878: or r15, r12
    r15 = t50;

    // 0x14155187b: mov rcx, r11
    rcx = v4071;

    // 0x141551884: adc cl, r8b
    rcx = t51;

    // 0x14155188a: seta bl
    rbx = t52;

    // 0x141551893: sete dl
    rdx = t53;

    // 0x141551896: and al, dl
    rax = t54;

    // 0x141551898: or al, bl
    rax = t55;

    // 0x14155189a: add al, cl
    rax = t56;

    // 0x1415518a6: and r15, rcx
    r15 = t57;

    // 0x1415518a9: movzx eax, al
    rax = t58;

    // 0x1415518ac: shl rax, 0x3a
    rax = t59;

    // 0x1415518b0: or r15, rax
    r15 = t60;

    // 0x1415518b3: sub r10, r15
    r10 = t61;

    // 0x1415518b6: imul r10, rsi
    r10 = v4260;

    // 0x1415518c8: imul r14, r9
    r14 = t62;

    // 0x1415518d2: lea ebx, [r14 + r13]
    rbx = t63;

    // 0x1415518d6: mov eax, ebx
    rax = t63;

    // 0x1415518dc: sub bl, cl
    rbx = t64;

    // 0x1415518e4: mov edi, r14d
    rdi = t65;

    // 0x1415518e7: shr edi, 2
    rdi = t66;

    // 0x1415518ea: and dil, cl
    rdi = t67;

    // 0x1415518f3: and al, 7
    rax = t68;

    // 0x141551903: mov ecx, r14d
    rcx = t69;

    // 0x14155190d: shr ecx, 3
    rcx = t70;

    // 0x141551910: add r12b, cl
    r12 = t71;

    // 0x141551915: seta dl
    rdx = t72;

    // 0x141551918: and bl, 7
    rbx = t73;

    // 0x14155191d: seta r9b
    r9 = t74;

    // 0x141551921: add r12b, dl
    r12 = t75;

    // 0x141551924: mov r11d, r12d
    r11 = t76;

    // 0x141551927: sub r12b, dil
    r12 = t75;

    // 0x14155192a: sub r12b, r9b
    r12 = t75;

    // 0x14155192d: mov eax, r12d
    rax = t77;

    // 0x141551930: shl r12b, 3
    r12 = t78;

    // 0x141551934: or r12b, bl
    r12 = t79;

    // 0x141551937: and r11b, 7
    r11 = t80;

    // 0x14155193b: and al, 7
    rax = t81;

    // 0x141551941: mov ebx, r14d
    rbx = t82;

    // 0x141551944: shr bl, 6
    rbx = t83;

    // 0x14155194e: seta r8b
    r8 = t84;

    // 0x141551952: add cl, dl
    rcx = t85;

    // 0x141551957: sete cl
    rcx = t86;

    // 0x14155195a: and cl, dl
    rcx = t87;

    // 0x14155195c: or cl, r8b
    rcx = t88;

    // 0x141551962: seta al
    rax = t89;

    // 0x141551965: add dil, r9b
    rdi = t67;

    // 0x141551968: neg dil
    rdi = t67;

    // 0x14155197a: add bl, r13b
    rbx = t83;

    // 0x14155197d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4034;

    // 0x141551981: mov rax, rsi
    rax = v4619;

    // 0x141551991: mov r14, qword ptr [rbp - 0x10]
    r14 = v3829;

    // 0x141551995: add r14, rsi
    r14 = v4632;

    // 0x141551998: and r14, rdi
    r14 = t90;

    // 0x14155199b: add bl, cl
    rbx = t91;

    // 0x14155199d: sub bl, dl
    rbx = t91;

    // 0x14155199f: shl bl, 6
    rbx = t92;

    // 0x1415519a2: and r12b, 0x3f
    r12 = t93;

    // 0x1415519a6: or r12b, bl
    r12 = t94;

    // 0x1415519ad: mov rcx, rsi
    rcx = v4619;

    // 0x1415519b7: adc ecx, dword ptr [rbp - 0x40]
    rcx = t95;

    // 0x1415519ba: shl rcx, 0x22
    rcx = t96;

    // 0x1415519c5: sub r14, rax
    r14 = t97;

    // 0x1415519c8: add r14, rcx
    r14 = t98;

    // 0x1415519cb: mov rdx, r14
    rdx = v4733;

    // 0x1415519ce: imul eax, dword ptr [rbp - 0x88], 0x32905521
    rax = t99;

    // 0x1415519d8: mov r14, qword ptr [rbp - 0x20]
    r14 = v4007;

    // 0x1415519e2: lea r10d, [r14 + rax]
    r10 = t99;

    // 0x1415519e6: mov rsi, rax
    rsi = v4744;

    // 0x1415519e9: mov ecx, r10d
    rcx = t99;

    // 0x1415519ec: sub r10d, r13d
    r10 = t99;

    // 0x1415519ef: sub r10d, r13d
    r10 = t99;

    // 0x141551a06: and ecx, ebx
    rcx = t100;

    // 0x141551a08: and r10d, ebx
    r10 = t101;

    // 0x141551a15: mov r11d, esi
    r11 = t99;

    // 0x141551a18: mov rax, rsi
    rax = v4761;

    // 0x141551a22: shr r11d, 0xb
    r11 = t102;

    // 0x141551a26: add edi, r11d
    rdi = t102;

    // 0x141551a36: seta sil
    rsi = t103;

    // 0x141551a45: add edi, esi
    rdi = t104;

    // 0x141551a47: mov ecx, edi
    rcx = t104;

    // 0x141551a49: and ecx, ebx
    rcx = t105;

    // 0x141551a4b: sub edi, r8d
    rdi = t104;

    // 0x141551a4e: sub edi, r9d
    rdi = t104;

    // 0x141551a51: and ebx, edi
    rbx = t106;

    // 0x141551a53: shl edi, 0xb
    rdi = t107;

    // 0x141551a56: or edi, r10d
    rdi = t108;

    // 0x141551a5d: mov r10d, eax
    r10 = t99;

    // 0x141551a60: shr r10d, 0x16
    r10 = t109;

    // 0x141551a6d: seta al
    rax = t110;

    // 0x141551a70: mov dl, byte ptr [rbp - 4]
    rdx = t94;

    // 0x141551a73: mov r12, qword ptr [rbp - 0x18]
    r12 = v4268;

    // 0x141551a7b: add r11d, esi
    r11 = t111;

    // 0x141551a87: sete dl
    rdx = t112;

    // 0x141551a8a: and edx, esi
    rdx = t113;

    // 0x141551a8c: or edx, eax
    rdx = t114;

    // 0x141551ab0: add r10d, r14d
    r10 = t109;

    // 0x141551ab3: add r10d, edx
    r10 = t115;

    // 0x141551ab6: sub r10d, ecx
    r10 = t115;

    // 0x141551ab9: shl r10d, 0x16
    r10 = t116;

    // 0x141551abd: and edi, 0x3fffff
    rdi = t117;

    // 0x141551ac3: or edi, r10d
    rdi = t118;

    // 0x141551acd: mov rax, qword ptr [rbp - 0x10]
    rax = v4781;

    // 0x141551adf: mov r13, qword ptr [rbp - 0x60]
    r13 = v2798;

    // 0x141551aed: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x141551b0e: imul rcx, qword ptr [rbp - 0x50]
    rcx = t119;

    // 0x141551b1d: mov rdi, rcx
    rdi = v5238;

    // 0x141551b20: mov r9, rcx
    r9 = v5238;

    // 0x141551b23: xor rdi, rsi
    rdi = t120;

    // 0x141551b26: imul rdi, rsi
    rdi = t121;

    // 0x141551b2a: mov rcx, rdi
    rcx = v5255;

    // 0x141551b2d: shr rcx, 0x3c
    rcx = t122;

    // 0x141551b31: mov rbx, rdi
    rbx = v5255;

    // 0x141551b34: shr rbx, 0x20
    rbx = t123;

    // 0x141551b38: shr rbx, cl
    rbx = t124;

    // 0x141551b3b: xor rbx, rdi
    rbx = t125;

    // 0x141551b48: mov r10, r9
    r10 = v5246;

    // 0x141551b4b: xor r10, r8
    r10 = t126;

    // 0x141551b4e: imul r10, r8
    r10 = t127;

    // 0x141551b52: mov rcx, r10
    rcx = v5302;

    // 0x141551b55: shr rcx, 0x3c
    rcx = t128;

    // 0x141551b59: mov rdi, r10
    rdi = v5302;

    // 0x141551b5c: shr rdi, 0x20
    rdi = t129;

    // 0x141551b60: shr rdi, cl
    rdi = t130;

    // 0x141551b63: imul rbx, rsi
    rbx = t131;

    // 0x141551b67: xor rdi, r10
    rdi = t132;

    // 0x141551b6a: imul rdi, r8
    rdi = t133;

    // 0x141551b6e: xor rdi, rbx
    rdi = t134;

    // 0x141551b7b: mov r8, r9
    r8 = v5246;

    // 0x141551b82: xor r8, rsi
    r8 = t135;

    // 0x141551b85: imul r8, rsi
    r8 = t136;

    // 0x141551b89: mov rcx, r8
    rcx = v5375;

    // 0x141551b8c: shr rcx, 0x3c
    rcx = t137;

    // 0x141551b90: mov r10, r8
    r10 = v5375;

    // 0x141551b93: shr r10, 0x20
    r10 = t138;

    // 0x141551b97: shr r10, cl
    r10 = t139;

    // 0x141551ba4: xor rcx, rdi
    rcx = t140;

    // 0x141551ba7: xor r10, r8
    r10 = t141;

    // 0x141551baa: imul r10, rsi
    r10 = t142;

    // 0x141551bae: xor r10, rbx
    r10 = t143;

    // 0x141551bbb: xor rdi, r10
    rdi = t144;

    // 0x141551bc3: or rdi, rcx
    rdi = t145;

    // 0x141551bc6: sete sil
    rsi = t146;

    // 0x141551bd4: mov r8, r9
    r8 = v5246;

    // 0x141551bd7: xor r8, rdi
    r8 = t147;

    // 0x141551bda: imul r8, rdi
    r8 = t148;

    // 0x141551bde: mov rcx, r8
    rcx = v5475;

    // 0x141551be1: shr rcx, 0x3c
    rcx = t149;

    // 0x141551be5: mov r10, r8
    r10 = v5475;

    // 0x141551be8: shr r10, 0x20
    r10 = t150;

    // 0x141551bec: shr r10, cl
    r10 = t151;

    // 0x141551bef: xor r10, r8
    r10 = t152;

    // 0x141551bf2: imul r10, rdi
    r10 = t153;

    // 0x141551bf6: xor r10, rbx
    r10 = t154;

    // 0x141551c0b: sete cl
    rcx = t155;

    // 0x141551c0e: and ecx, esi
    rcx = t156;

    // 0x141551c10: mov r8, rcx
    r8 = v5537;

    // 0x141551c34: imul rdx, r8
    rdx = t157;

    // 0x141551c38: mov r9, r8
    r9 = v5544;

    // 0x141551c3f: add rdx, rax
    rdx = t158;

    // 0x141551c42: mov r8, qword ptr [rbp - 0x28]
    r8 = v3767;

    // 0x141551c6b: imul rdx, r9
    rdx = t159;

    // 0x141551c6f: add rdx, rax
    rdx = t160;

    // 0x141551c93: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3365;

    // 0x141551c9a: mov rdx, r12
    rdx = v5677;

    // 0x141551c9d: xor rdx, rax
    rdx = t161;

    // 0x141551ca0: imul rdx, rax
    rdx = t162;

    // 0x141551ca4: mov rcx, rdx
    rcx = v5688;

    // 0x141551ca7: shr rcx, 0x3c
    rcx = t163;

    // 0x141551cab: mov rsi, rdx
    rsi = v5688;

    // 0x141551cae: shr rsi, 0x20
    rsi = t164;

    // 0x141551cb2: shr rsi, cl
    rsi = t165;

    // 0x141551cb5: xor rsi, rdx
    rsi = t166;

    // 0x141551cb8: mov r9, rsi
    r9 = v5717;

    // 0x141551cc5: mov rdi, r12
    rdi = v5677;

    // 0x141551cc8: xor rdi, rsi
    rdi = t167;

    // 0x141551ccb: imul rdi, rsi
    rdi = t168;

    // 0x141551ccf: mov rcx, rdi
    rcx = v5737;

    // 0x141551cd2: shr rcx, 0x3c
    rcx = t169;

    // 0x141551cd6: mov rdx, rdi
    rdx = v5737;

    // 0x141551cd9: shr rdx, 0x20
    rdx = t170;

    // 0x141551cdd: shr rdx, cl
    rdx = t171;

    // 0x141551ce0: imul r9, rax
    r9 = t172;

    // 0x141551ce4: xor rdx, rdi
    rdx = t173;

    // 0x141551ce7: imul rdx, rsi
    rdx = t174;

    // 0x141551cf5: mov rsi, r12
    rsi = v5677;

    // 0x141551cf8: xor rsi, rax
    rsi = t175;

    // 0x141551cfb: imul rsi, rax
    rsi = t176;

    // 0x141551cff: mov rcx, rsi
    rcx = v5792;

    // 0x141551d02: shr rcx, 0x3c
    rcx = t177;

    // 0x141551d06: mov r8, rsi
    r8 = v5792;

    // 0x141551d09: shr r8, 0x20
    r8 = t178;

    // 0x141551d0d: shr r8, cl
    r8 = t179;

    // 0x141551d10: xor r8, rsi
    r8 = t180;

    // 0x141551d13: imul r8, rax
    r8 = t181;

    // 0x141551d17: xor r8, rdx
    r8 = t182;

    // 0x141551d24: xor rdi, r8
    rdi = t183;

    // 0x141551d31: mov rsi, r12
    rsi = v5677;

    // 0x141551d34: xor rsi, rax
    rsi = t184;

    // 0x141551d37: imul rsi, rax
    rsi = t185;

    // 0x141551d3b: mov rcx, rsi
    rcx = v5859;

    // 0x141551d3e: shr rcx, 0x3c
    rcx = t186;

    // 0x141551d42: mov r8, rsi
    r8 = v5859;

    // 0x141551d45: shr r8, 0x20
    r8 = t187;

    // 0x141551d49: shr r8, cl
    r8 = t188;

    // 0x141551d4c: xor r8, rsi
    r8 = t189;

    // 0x141551d4f: imul r8, rax
    r8 = t190;

    // 0x141551d53: xor r8, rdx
    r8 = t191;

    // 0x141551d60: xor rcx, r8
    rcx = t192;

    // 0x141551d63: xor r9, rdx
    r9 = t193;

    // 0x141551d77: add rax, r9
    rax = t194;

    // 0x141551d7c: or rcx, rdi
    rcx = t195;

    // 0x141551d7f: sete sil
    rsi = t196;

    // 0x141551d8d: mov r8, r12
    r8 = v5677;

    // 0x141551d90: xor r8, rdi
    r8 = t197;

    // 0x141551d93: imul r8, rdi
    r8 = t198;

    // 0x141551d97: mov rcx, r8
    rcx = v5970;

    // 0x141551d9a: shr rcx, 0x3c
    rcx = t199;

    // 0x141551d9e: mov r10, r8
    r10 = v5970;

    // 0x141551da1: shr r10, 0x20
    r10 = t200;

    // 0x141551da5: shr r10, cl
    r10 = t201;

    // 0x141551da8: xor r10, r8
    r10 = t202;

    // 0x141551dab: imul r10, rdi
    r10 = t203;

    // 0x141551daf: xor r10, rdx
    r10 = t204;

    // 0x141551dc4: sete cl
    rcx = t205;

    // 0x141551dc7: and ecx, esi
    rcx = t206;

    // 0x141551dc9: mov r11, rcx
    r11 = v6032;

    // 0x141551ddd: mov r9, qword ptr [rbp - 0x68]
    r9 = v2796;

    // 0x141551de1: mov rdx, r9
    rdx = v6054;

    // 0x141551de4: xor rdx, rdi
    rdx = v6052;

    // 0x141551deb: mov rcx, rdx
    rcx = v6065;

    // 0x141551df2: mov rsi, rdx
    rsi = v6065;

    // 0x141551e09: mov r10, r9
    r10 = v6054;

    // 0x141551e0c: xor r10, r8
    r10 = v6101;

    // 0x141551e13: mov rcx, r10
    rcx = v6112;

    // 0x141551e1a: mov rdx, r10
    rdx = v6112;

    // 0x141551e3c: mov r8, r9
    r8 = v6054;

    // 0x141551e3f: mov r14, r9
    r14 = v6054;

    // 0x141551e42: xor r8, rdi
    r8 = v6163;

    // 0x141551e49: mov rcx, r8
    rcx = v6176;

    // 0x141551e50: mov r10, r8
    r10 = v6176;

    // 0x141551e7e: imul rax, r11
    rax = t207;

    // 0x141551e85: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2858;

    // 0x141551e9a: sub rdi, rax
    rdi = t208;

    // 0x141551eb2: mov r11, r14
    r11 = v6167;

    // 0x141551eb5: mov r15, r14
    r15 = v6167;

    // 0x141551eb8: xor r11, r10
    r11 = v6290;

    // 0x141551ebf: mov rcx, r11
    rcx = v6303;

    // 0x141551ec6: mov r14, r11
    r14 = v6303;

    // 0x141551efb: mov r14, r15
    r14 = v6294;

    // 0x141551efe: xor r14, r11
    r14 = v6376;

    // 0x141551f05: mov rcx, r14
    rcx = v6387;

    // 0x141551f0c: mov r10, r14
    r10 = v6387;

    // 0x141551f1d: mov r15, r9
    r15 = v6418;

    // 0x141551f2e: add rdi, rax
    rdi = v6241;

    // 0x141551f31: sub r10, rdi
    r10 = t209;

    // 0x141551f3e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3472;

    // 0x141551f42: mov r11, rdx
    r11 = v6474;

    // 0x141551f45: xor r11, rax
    r11 = t210;

    // 0x141551f48: imul r11, rax
    r11 = t211;

    // 0x141551f4c: mov rcx, r11
    rcx = v6485;

    // 0x141551f4f: shr rcx, 0x3c
    rcx = t212;

    // 0x141551f53: mov r8, r11
    r8 = v6485;

    // 0x141551f56: shr r8, 0x20
    r8 = t213;

    // 0x141551f5a: shr r8, cl
    r8 = t214;

    // 0x141551f67: add r9, r10
    r9 = t215;

    // 0x141551f6a: xor r8, r11
    r8 = t216;

    // 0x141551f6d: imul r8, rax
    r8 = t217;

    // 0x141551f7b: mov r11, rdx
    r11 = v6474;

    // 0x141551f7e: xor r11, r10
    r11 = t218;

    // 0x141551f81: imul r11, r10
    r11 = t219;

    // 0x141551f85: mov rcx, r11
    rcx = v6546;

    // 0x141551f88: shr rcx, 0x3c
    rcx = t220;

    // 0x141551f8c: mov rax, r11
    rax = v6546;

    // 0x141551f8f: shr rax, 0x20
    rax = t221;

    // 0x141551f93: shr rax, cl
    rax = t222;

    // 0x141551f96: xor rax, r11
    rax = t223;

    // 0x141551f99: imul rax, r10
    rax = t224;

    // 0x141551fa1: xor r8, rax
    r8 = t225;

    // 0x141551fb0: xor r10, r8
    r10 = t226;

    // 0x141551fb3: setne cl
    rcx = t227;

    // 0x141551fc7: mov r11, rdx
    r11 = v6474;

    // 0x141551fca: mov r15, rdx
    r15 = v6474;

    // 0x141551fcd: xor r11, r8
    r11 = t228;

    // 0x141551fd0: imul r11, r8
    r11 = t229;

    // 0x141551fd4: mov rcx, r11
    rcx = v6639;

    // 0x141551fd7: shr rcx, 0x3c
    rcx = t230;

    // 0x141551fdb: mov r14, r11
    r14 = v6639;

    // 0x141551fde: shr r14, 0x20
    r14 = t231;

    // 0x141551fe2: shr r14, cl
    r14 = t232;

    // 0x141551fe5: xor r14, r11
    r14 = t233;

    // 0x141551fe8: imul r14, r8
    r14 = t234;

    // 0x141551fec: xor r14, rax
    r14 = t235;

    // 0x141551ffb: xor rcx, r14
    rcx = t236;

    // 0x141551ffe: setne dl
    rdx = t237;

    // 0x141552008: or rcx, r10
    rcx = t238;

    // 0x14155200b: sete r10b
    r10 = t239;

    // 0x141552019: mov r14, r15
    r14 = v6630;

    // 0x14155201c: mov r8, r15
    r8 = v6630;

    // 0x14155201f: xor r14, r11
    r14 = t240;

    // 0x141552022: imul r14, r11
    r14 = t241;

    // 0x141552026: mov rcx, r14
    rcx = v6737;

    // 0x141552029: shr rcx, 0x3c
    rcx = t242;

    // 0x14155202d: mov r15, r14
    r15 = v6737;

    // 0x141552030: shr r15, 0x20
    r15 = t243;

    // 0x141552034: shr r15, cl
    r15 = t244;

    // 0x141552037: and r10b, sil
    r10 = t245;

    // 0x14155203a: xor r15, r14
    r15 = t246;

    // 0x14155203d: imul r15, r11
    r15 = t247;

    // 0x141552041: xor r15, rax
    r15 = t248;

    // 0x141552053: setne dl
    rdx = t249;

    // 0x141552062: sete dl
    rdx = t250;

    // 0x14155206b: mov r10, rdx
    r10 = v6827;

    // 0x14155207c: xor r8, r11
    r8 = t251;

    // 0x14155207f: imul r8, r11
    r8 = t252;

    // 0x141552083: mov rcx, r8
    rcx = v6856;

    // 0x141552086: shr rcx, 0x3c
    rcx = t253;

    // 0x14155208a: mov rdx, r8
    rdx = v6856;

    // 0x14155208d: shr rdx, 0x20
    rdx = t254;

    // 0x141552091: shr rdx, cl
    rdx = t255;

    // 0x141552094: xor rdx, r8
    rdx = t256;

    // 0x141552097: imul rdx, r11
    rdx = t257;

    // 0x14155209b: xor rdx, rax
    rdx = t258;

    // 0x1415520a5: add r9, rdi
    r9 = v6456;

    // 0x1415520a8: mov rcx, rdx
    rcx = v6896;

    // 0x1415520ab: sub rcx, r9
    rcx = t259;

    // 0x1415520b8: add rsi, rcx
    rsi = t260;

    // 0x1415520c5: mov r14, qword ptr [rbp - 0x20]
    r14 = v5246;

    // 0x1415520c9: xor r14, r11
    r14 = t261;

    // 0x1415520cc: imul r14, r11
    r14 = t262;

    // 0x1415520d0: mov rcx, r14
    rcx = v6953;

    // 0x1415520d3: shr rcx, 0x3c
    rcx = t263;

    // 0x1415520d7: mov rax, r14
    rax = v6953;

    // 0x1415520da: shr rax, 0x20
    rax = t264;

    // 0x1415520de: shr rax, cl
    rax = t265;

    // 0x1415520e1: xor rax, r14
    rax = t266;

    // 0x1415520e4: imul rax, r11
    rax = t267;

    // 0x1415520e8: xor rax, rbx
    rax = t268;

    // 0x1415520eb: mov rdx, rax
    rdx = v6993;

    // 0x1415520f9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3767;

    // 0x1415520ff: mov r10, r13
    r10 = v5197;

    // 0x141552105: lea rax, [r9 + rsi]
    rax = v6914;

    // 0x14155211a: sub rbx, rax
    rbx = t269;

    // 0x141552128: mov rcx, rdx
    rcx = v7000;

    // 0x14155212b: sub rcx, r9
    rcx = t270;

    // 0x14155212e: sub rcx, rsi
    rcx = v7072;

    // 0x141552131: sub rcx, rbx
    rcx = v7080;

    // 0x14155213e: add r15, rcx
    r15 = t271;

    // 0x14155214b: mov r8, r12
    r8 = v5677;

    // 0x14155214e: xor r12, r14
    r12 = t272;

    // 0x141552151: imul r12, r14
    r12 = t273;

    // 0x141552155: mov rcx, r12
    rcx = v7117;

    // 0x141552158: shr rcx, 0x3c
    rcx = t274;

    // 0x14155215c: mov r11, r12
    r11 = v7117;

    // 0x14155215f: shr r11, 0x20
    r11 = t275;

    // 0x141552163: shr r11, cl
    r11 = t276;

    // 0x141552170: mov rdx, r8
    rdx = v7108;

    // 0x141552173: xor rdx, r13
    rdx = t277;

    // 0x141552176: imul rdx, r13
    rdx = t278;

    // 0x14155217a: mov rcx, rdx
    rcx = v7157;

    // 0x14155217d: shr rcx, 0x3c
    rcx = t279;

    // 0x141552181: mov rax, rdx
    rax = v7157;

    // 0x141552184: shr rax, 0x20
    rax = t280;

    // 0x141552188: shr rax, cl
    rax = t281;

    // 0x14155218b: xor r11, r12
    r11 = t282;

    // 0x14155218e: imul r11, r14
    r11 = t283;

    // 0x141552192: xor rax, rdx
    rax = t284;

    // 0x141552195: imul rax, r13
    rax = t285;

    // 0x141552199: xor rax, r11
    rax = t286;

    // 0x1415521a6: xor rdx, rax
    rdx = t287;

    // 0x1415521b3: mov r14, r8
    r14 = v7108;

    // 0x1415521b6: xor r14, rax
    r14 = t288;

    // 0x1415521b9: imul r14, rax
    r14 = t289;

    // 0x1415521bd: mov rcx, r14
    rcx = v7235;

    // 0x1415521c0: shr rcx, 0x3c
    rcx = t290;

    // 0x1415521c4: mov r12, r14
    r12 = v7235;

    // 0x1415521c7: shr r12, 0x20
    r12 = t291;

    // 0x1415521cb: shr r12, cl
    r12 = t292;

    // 0x1415521ce: xor r12, r14
    r12 = t293;

    // 0x1415521d1: imul r12, rax
    r12 = t294;

    // 0x1415521d5: xor r12, r11
    r12 = t295;

    // 0x1415521e2: xor rax, r12
    rax = t296;

    // 0x1415521e5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5544;

    // 0x1415521f3: or rax, rdx
    rax = t297;

    // 0x1415521f6: sete r14b
    r14 = t298;

    // 0x141552204: mov rdx, r8
    rdx = v7108;

    // 0x141552207: xor rdx, rax
    rdx = t299;

    // 0x14155220a: imul rdx, rax
    rdx = t300;

    // 0x14155220e: mov rcx, rdx
    rcx = v7335;

    // 0x141552211: shr rcx, 0x3c
    rcx = t301;

    // 0x141552215: mov r12, rdx
    r12 = v7335;

    // 0x141552218: shr r12, 0x20
    r12 = t302;

    // 0x14155221c: shr r12, cl
    r12 = t303;

    // 0x14155221f: and r14b, dil
    r14 = t304;

    // 0x141552222: xor r12, rdx
    r12 = t305;

    // 0x141552225: imul r12, rax
    r12 = t306;

    // 0x141552229: xor r12, r11
    r12 = t307;

    // 0x14155223b: sete cl
    rcx = t308;

    // 0x14155223e: mov r12, rcx
    r12 = v7406;

    // 0x14155224b: xor r8, rax
    r8 = t309;

    // 0x14155224e: imul r8, rax
    r8 = t310;

    // 0x141552252: mov rcx, r8
    rcx = v7419;

    // 0x141552255: shr rcx, 0x3c
    rcx = t311;

    // 0x141552259: mov rdx, r8
    rdx = v7419;

    // 0x14155225c: shr rdx, 0x20
    rdx = t312;

    // 0x141552260: shr rdx, cl
    rdx = t313;

    // 0x14155226e: xor rdx, r8
    rdx = t314;

    // 0x141552271: imul rdx, rax
    rdx = t315;

    // 0x141552275: xor rdx, r11
    rdx = t316;

    // 0x141552278: sub rdx, r9
    rdx = t317;

    // 0x14155227b: sub rdx, rsi
    rdx = v7486;

    // 0x14155227e: sub rdx, rbx
    rdx = v7494;

    // 0x141552281: sub rdx, r15
    rdx = v7502;

    // 0x14155228e: add rax, rdx
    rax = t318;

    // 0x141552291: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7030;

    // 0x141552298: add rcx, qword ptr [rbp - 0x90]
    rcx = t319;

    // 0x14155229f: add rcx, rbx
    rcx = v7530;

    // 0x1415522a2: add rcx, r15
    rcx = v7538;

    // 0x1415522a9: add rcx, rax
    rcx = v7546;

    // 0x1415522ac: mov rbx, rcx
    rbx = v7558;

    // 0x1415522b8: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4285;

    // 0x1415522bf: mov eax, edi
    rax = t320;

    // 0x1415522c1: shr eax, cl
    rax = t321;

    // 0x1415522cd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3472;

    // 0x1415522d1: mov r15, rsi
    r15 = v7600;

    // 0x1415522d4: xor r15, rdx
    r15 = t322;

    // 0x1415522d7: imul r15, rdx
    r15 = t323;

    // 0x1415522db: mov rcx, r15
    rcx = v7611;

    // 0x1415522de: shr rcx, 0x3c
    rcx = t324;

    // 0x1415522e2: mov r11, r15
    r11 = v7611;

    // 0x1415522e5: shr r11, 0x20
    r11 = t325;

    // 0x1415522e9: shr r11, cl
    r11 = t326;

    // 0x1415522f6: imul r8, rax
    r8 = t327;

    // 0x141552304: xor rsi, rax
    rsi = t328;

    // 0x141552307: imul rsi, rax
    rsi = t329;

    // 0x14155230b: mov rcx, rsi
    rcx = v7655;

    // 0x14155230e: shr rcx, 0x3c
    rcx = t330;

    // 0x141552312: mov r14, rsi
    r14 = v7655;

    // 0x141552315: shr r14, 0x20
    r14 = t331;

    // 0x141552319: shr r14, cl
    r14 = t332;

    // 0x14155231c: xor r11, r15
    r11 = t333;

    // 0x14155231f: imul r11, rdx
    r11 = t334;

    // 0x141552323: xor r14, rsi
    r14 = t335;

    // 0x141552326: imul r14, rax
    r14 = t336;

    // 0x14155232a: xor r14, r11
    r14 = t337;

    // 0x141552337: xor rax, r14
    rax = t338;

    // 0x14155233e: mov ecx, r14d
    rcx = t339;

    // 0x141552341: xor cl, 0xa9
    rcx = t340;

    // 0x141552344: add cl, 9
    rcx = t341;

    // 0x141552347: mov rax, rdi
    rax = v7585;

    // 0x14155234a: mov r13, rdi
    r13 = v7585;

    // 0x14155234d: shr eax, cl
    rax = t342;

    // 0x14155234f: mov rcx, rax
    rcx = v7756;

    // 0x14155235c: imul rax, rcx
    rax = t343;

    // 0x141552360: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3352;

    // 0x141552367: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3285;

    // 0x14155236b: sub rcx, rdx
    rcx = t344;

    // 0x14155236e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6249;

    // 0x141552372: mov r15, rsi
    r15 = v7783;

    // 0x141552375: mov r10, qword ptr [rbp - 0x18]
    r10 = v7053;

    // 0x141552379: or r15, r10
    r15 = v7787;

    // 0x14155237c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6032;

    // 0x141552383: or r15, r9
    r15 = v7796;

    // 0x141552390: imul rdi, r9
    rdi = t345;

    // 0x1415523a2: imul r11, r9
    r11 = t346;

    // 0x1415523a6: imul r9, rcx
    r9 = t347;

    // 0x1415523aa: add rdx, r9
    rdx = t348;

    // 0x1415523ad: sub r8, rdx
    r8 = t349;

    // 0x1415523b4: sub r13, rdx
    r13 = t350;

    // 0x1415523b7: sub r13, r8
    r13 = v7852;

    // 0x1415523ba: mov r14, qword ptr [rbp - 0x48]
    r14 = v6418;

    // 0x1415523c6: sub rcx, r12
    rcx = v7775;

    // 0x1415523c9: sub rcx, r9
    rcx = t351;

    // 0x1415523cc: lea r9, [r12 + rdx]
    r9 = v7832;

    // 0x1415523d0: sub rax, r9
    rax = t352;

    // 0x1415523d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6827;

    // 0x1415523db: sub rcx, rax
    rcx = v7884;

    // 0x1415523e8: add r12, rcx
    r12 = t353;

    // 0x1415523eb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5246;

    // 0x1415523ef: sub rcx, rdx
    rcx = t354;

    // 0x1415523f2: sub rcx, r8
    rcx = v7928;

    // 0x1415523f5: sub rcx, r13
    rcx = v7936;

    // 0x1415523f8: add r9, rax
    r9 = v7892;

    // 0x1415523fb: sub rcx, rax
    rcx = v7944;

    // 0x1415523fe: mov r8, r10
    r8 = v7787;

    // 0x141552405: add r9, r12
    r9 = v7952;

    // 0x141552408: sub rcx, r12
    rcx = v7960;

    // 0x141552415: sub rax, r9
    rax = t355;

    // 0x141552418: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7293;

    // 0x141552420: add r9, rax
    r9 = v7974;

    // 0x141552423: sub rcx, rax
    rcx = v7982;

    // 0x141552426: mov r13, qword ptr [rbp - 0x28]
    r13 = v7450;

    // 0x14155242e: add rcx, r9
    rcx = v8006;

    // 0x14155243b: lea rsi, [rax + rbx]
    rsi = t356;

    // 0x14155243f: add rsi, -0x6d7f8
    rsi = t357;

    // 0x14155244a: mov r10, qword ptr [rbp - 0x70]
    r10 = v2673;

    // 0x141552455: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3455;

    // 0x141552463: movzx eax, byte ptr [rbp - 4]
    rax = t358;

    // 0x141552467: or rax, rcx
    rax = v8094;

    // 0x14155246a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2826;

    // 0x14155246e: or rcx, r8
    rcx = v8103;

    // 0x141552471: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6808;

    // 0x141552478: or r8, rcx
    r8 = t359;

    // 0x14155247b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6702;

    // 0x141552482: or rsi, qword ptr [rbp - 0xd8]
    rsi = t360;

    // 0x141552489: or rsi, r8
    rsi = t361;

    // 0x141552496: imul r9, rax
    r9 = t362;

    // 0x1415524a4: imul r12, rax
    r12 = t363;

    // 0x1415524a8: add r12, qword ptr [rbp - 0x110]
    r12 = t364;

    // 0x1415524af: mov rbx, r13
    rbx = v8022;

    // 0x1415524b2: or rbx, rdx
    rbx = v8000;

    // 0x1415524b5: mov r8, rbx
    r8 = v8159;

    // 0x1415524b8: or r8, rsi
    r8 = v8130;

    // 0x1415524bb: imul r12, r8
    r12 = t365;

    // 0x1415524bf: add r12, r9
    r12 = t366;

    // 0x1415524d4: mov rax, qword ptr [rbp - 0x130]
    rax = v2792;

    // 0x1415524eb: mov r12, qword ptr [rbp - 0x80]
    r12 = v3339;

    // 0x14155251d: add rsi, rax
    rsi = v8241;

    // 0x141552520: or r15, r14
    r15 = v7798;

    // 0x141552523: or r15, rdi
    r15 = v8259;

    // 0x141552530: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2796;

    // 0x141552538: mov r14, qword ptr [rbp - 0x118]
    r14 = v3170;

    // 0x141552542: imul rdi, r15
    rdi = t367;

    // 0x141552549: sub rax, rdi
    rax = t368;

    // 0x14155255a: mov r10, qword ptr [rbp - 0x120]
    r10 = v3326;

    // 0x141552561: imul rcx, r10
    rcx = t369;

    // 0x14155256d: or rbx, r15
    rbx = v8266;

    // 0x141552570: imul rbx, rdx
    rbx = t370;

    // 0x141552581: add rdx, rbx
    rdx = t371;

    // 0x141552584: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x14155258c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3313;

    // 0x141552593: mov r15, qword ptr [rbp - 0x58]
    r15 = v4034;

    // 0x141552597: sub rdx, r15
    rdx = v8373;

    // 0x14155259a: imul rdx, r8
    rdx = t372;

    // 0x14155259e: add rdx, r15
    rdx = v8385;

    // 0x1415525a8: add rax, rdi
    rax = v8291;

    // 0x1415525ab: add rax, r14
    rax = t373;

    // 0x1415525b5: add rcx, r10
    rcx = v8317;

    // 0x1415525d0: add r9, rax
    r9 = v8463;

    // 0x1415525d3: add rsi, r9
    rsi = v8467;

    // 0x1415525dd: mov r12, rbx
    r12 = v8360;

    // 0x1415525ea: imul rcx, qword ptr [rbp - 0x38]
    rcx = t374;

    // 0x1415525f9: mov r9, qword ptr [rbp - 0x88]
    r9 = v3378;

    // 0x141552600: imul rax, r9
    rax = t375;

    // 0x141552604: add rcx, rax
    rcx = t376;

    // 0x141552611: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6249;

    // 0x141552619: add rax, r9
    rax = v8504;

    // 0x141552626: imul rsi, r9
    rsi = t377;

    // 0x141552638: add rsi, rdx
    rsi = v8536;

    // 0x14155263b: mov r13, qword ptr [rbp - 0x48]
    r13 = v6418;

    // 0x141552643: add rax, rsi
    rax = v8526;

    // 0x141552646: sub rdx, rsi
    rdx = v8542;

    // 0x141552653: add r8, rcx
    r8 = t378;

    // 0x141552656: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2798;

    // 0x141552668: imul ecx, dword ptr [rbp - 0xf8]
    rcx = t379;

    // 0x141552682: add ecx, edi
    rcx = t380;

    // 0x141552684: add ecx, 0x6402e95
    rcx = t381;

    // 0x14155268a: rol ecx, 1
    rcx = t382;

    // 0x141552696: imul rdi, rcx
    rdi = t383;

    // 0x14155269a: add r8, rdx
    r8 = v8578;

    // 0x1415526a7: imul rcx, r9
    rcx = t384;

    // 0x1415526ab: add rcx, rdx
    rcx = v8665;

    // 0x1415526ae: sub rdx, r9
    rdx = t385;

    // 0x1415526b1: add rdi, rdx
    rdi = t386;

    // 0x1415526b4: add rsi, rdx
    rsi = t387;

    // 0x1415526b7: mov r9, qword ptr [rbp - 0x30]
    r9 = v6827;

    // 0x1415526bf: sub rdi, r8
    rdi = v8685;

    // 0x1415526c2: mov r14, qword ptr [rbp - 0x18]
    r14 = v7053;

    // 0x1415526ca: sub rsi, r8
    rsi = v8693;

    // 0x1415526cd: sub rsi, rdi
    rsi = v8721;

    // 0x1415526da: add rdx, rsi
    rdx = t388;

    // 0x1415526dd: add rax, r8
    rax = v8560;

    // 0x1415526e0: sub rcx, r8
    rcx = v8669;

    // 0x1415526e3: add rax, rdi
    rax = v8747;

    // 0x1415526e6: sub rcx, rdi
    rcx = v8755;

    // 0x1415526e9: mov r15, qword ptr [rbp - 0x10]
    r15 = v7293;

    // 0x1415526f1: add rax, rdx
    rax = v8763;

    // 0x1415526f4: sub rcx, rdx
    rcx = v8771;

    // 0x1415526f7: mov r10, qword ptr [rbp - 0x28]
    r10 = v7450;

    // 0x1415526ff: add rcx, rax
    rcx = v8785;

    // 0x141552714: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5915;

    // 0x14155271b: sub rax, rcx
    rax = t389;

    // 0x141552722: add rax, rcx
    rax = v8828;

    // 0x141552725: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6896;

    // 0x14155272c: sub rdx, rax
    rdx = t390;

    // 0x141552739: add rcx, rdx
    rcx = t391;

    // 0x141552740: mov r8, r9
    r8 = v8701;

    // 0x14155274d: sub rsi, rax
    rsi = t392;

    // 0x141552750: sub rsi, rcx
    rsi = v8878;

    // 0x141552757: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6993;

    // 0x14155275e: sub rdx, rax
    rdx = t393;

    // 0x141552761: sub rdx, rcx
    rdx = v8900;

    // 0x141552764: sub rdx, rsi
    rdx = v8908;

    // 0x141552767: mov rdi, rdx
    rdi = v8916;

    // 0x141552774: add rdx, rdi
    rdx = t394;

    // 0x141552777: add rax, qword ptr [rbp - 0x90]
    rax = t395;

    // 0x14155277e: add rax, rcx
    rax = v8936;

    // 0x141552781: add rax, rsi
    rax = v8944;

    // 0x14155278e: add rcx, rax
    rcx = t396;

    // 0x141552795: add rcx, rdx
    rcx = v8962;

    // 0x1415527aa: lea rax, [r11 + rsi]
    rax = t397;

    // 0x1415527b2: sub r11, rax
    r11 = v7824;

    // 0x1415527bf: add rdi, r11
    rdi = t398;

    // 0x1415527c6: sub r11, rdi
    r11 = v9001;

    // 0x1415527d3: add rcx, r11
    rcx = t399;

    // 0x1415527da: mov rdx, r15
    rdx = v8779;

    // 0x1415527dd: or rdx, r14
    rdx = v8715;

    // 0x1415527e0: sub r11, rcx
    r11 = v9023;

    // 0x1415527e3: add rsi, r11
    rsi = t400;

    // 0x1415527ea: sub r11, rsi
    r11 = v9054;

    // 0x1415527ed: mov r8, rsi
    r8 = v9070;

    // 0x1415527fa: add rdx, r11
    rdx = t401;

    // 0x141552801: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7807;

    // 0x141552805: add rsi, qword ptr [rbp - 0x98]
    rsi = t402;

    // 0x14155280c: add rsi, rax
    rsi = v9100;

    // 0x14155280f: add rsi, rdi
    rsi = v9108;

    // 0x141552812: add rsi, rcx
    rsi = v9116;

    // 0x141552815: add rsi, r8
    rsi = v9124;

    // 0x141552818: add rsi, rdx
    rsi = v9132;

    // 0x141552825: add rax, rsi
    rax = t403;

    // 0x141552828: add rax, qword ptr [rbp - 0x20]
    rax = t404;

    // 0x141552833: pop rbp
    rbp = v2057;

    // 0x14039d418: mov rsp, r12
    rsp = v8494;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8028;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8179;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8352;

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
    r9 = v8389;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8416;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8435;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8475;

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
    rdx = v8807;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039d428: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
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
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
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
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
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
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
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
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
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
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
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
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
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
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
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

    // 0x14042c76f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140061221: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140061232: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14155144f: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141551490: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfb990f8802fd9a77;

    // 0x141551497: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2826;

    // 0x1415514a7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfb990f8802fd9a78;

    // 0x1415514b4: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1415514dc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2858;

    // 0x1415514fc: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x141551507: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x141551577: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551581: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551595: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x10;
    *(uint8_t*)0x7fff001fed1e = 0x3c;
    *(uint8_t*)0x7fff001fed1d = 0x1a;
    *(uint8_t*)0x7fff001fed1c = 0xe4;
    *(uint8_t*)0x7fff001fed1b = 0x31;
    *(uint8_t*)0x7fff001fed1a = 0x3b;
    *(uint8_t*)0x7fff001fed19 = 0xca;
    *(uint64_t*)0x7fff001fed18 = v3170;

    // 0x1415515b2: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3190;

    // 0x1415515d3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9cf60705e4223b6;

    // 0x1415515d6: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x40;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0x14;
    *(uint8_t*)0x7fff001fedd4 = 0xf0;
    *(uint8_t*)0x7fff001fedd3 = 0x8a;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0xb7;
    *(uint64_t*)0x7fff001fedd0 = v2798;

    // 0x1415515e4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0xef;
    *(uint8_t*)0x7fff001feda5 = 0x18;
    *(uint8_t*)0x7fff001feda4 = 0xb4;
    *(uint8_t*)0x7fff001feda3 = 0xad;
    *(uint8_t*)0x7fff001feda2 = 0xb3;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3272;

    // 0x1415515f5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t489;
    *(uint8_t*)0x7fff001fed26 = t490;
    *(uint8_t*)0x7fff001fed25 = t491;
    *(uint8_t*)0x7fff001fed24 = t492;
    *(uint8_t*)0x7fff001fed23 = t493;
    *(uint8_t*)0x7fff001fed22 = t494;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v3287;

    // 0x141551604: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3300;

    // 0x141551613: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t496;
    *(uint8_t*)0x7fff001fed0e = t497;
    *(uint8_t*)0x7fff001fed0d = t498;
    *(uint8_t*)0x7fff001fed0c = t499;
    *(uint8_t*)0x7fff001fed0b = t500;
    *(uint8_t*)0x7fff001fed0a = t501;
    *(uint8_t*)0x7fff001fed09 = t502;
    *(uint64_t*)0x7fff001fed08 = v3313;

    // 0x141551622: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t503;
    *(uint8_t*)0x7fff001fed16 = t504;
    *(uint8_t*)0x7fff001fed15 = t505;
    *(uint8_t*)0x7fff001fed14 = t506;
    *(uint8_t*)0x7fff001fed13 = t507;
    *(uint8_t*)0x7fff001fed12 = t508;
    *(uint8_t*)0x7fff001fed11 = t509;
    *(uint64_t*)0x7fff001fed10 = v3326;

    // 0x141551631: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x14155163d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t510;
    *(uint8_t*)0x7fff001fed36 = t511;
    *(uint8_t*)0x7fff001fed35 = t512;
    *(uint8_t*)0x7fff001fed34 = t513;
    *(uint8_t*)0x7fff001fed33 = t514;
    *(uint8_t*)0x7fff001fed32 = t515;
    *(uint8_t*)0x7fff001fed31 = t516;
    *(uint64_t*)0x7fff001fed30 = v3352;

    // 0x14155164c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t517;
    *(uint8_t*)0x7fff001fed86 = t518;
    *(uint8_t*)0x7fff001fed85 = t519;
    *(uint8_t*)0x7fff001fed84 = t520;
    *(uint8_t*)0x7fff001fed83 = t521;
    *(uint8_t*)0x7fff001fed82 = t522;
    *(uint8_t*)0x7fff001fed81 = t523;
    *(uint64_t*)0x7fff001fed80 = v3365;

    // 0x14155165b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t524;
    *(uint8_t*)0x7fff001fedae = t525;
    *(uint8_t*)0x7fff001fedad = t526;
    *(uint8_t*)0x7fff001fedac = t527;
    *(uint8_t*)0x7fff001fedab = t528;
    *(uint8_t*)0x7fff001fedaa = t529;
    *(uint8_t*)0x7fff001feda9 = t530;
    *(uint64_t*)0x7fff001feda8 = v3378;

    // 0x14155166c: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x10;
    *(uint8_t*)0x7fff001ff00e = 0x3c;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xe4;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v3170;

    // 0x1415516be: mov eax, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1415516c0: and eax, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x1415516c2: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint32_t*)0x7fff001fee18 = v3479;

    // 0x1415516c5: lea r9d, [rdi + rcx]
    *(bytes<0>*)<sym> = t531;

    // 0x1415516c9: and r9d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1415516cc: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t531;

    // 0x1415516cf: add eax, 0x38
    *(bytes<0>*)<sym> = t537;

    // 0x1415516d5: and eax, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x1415516e2: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1415516e9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t539;
    *(uint8_t*)0x7fff001fedfe = t540;
    *(uint8_t*)0x7fff001fedfd = t541;
    *(uint8_t*)0x7fff001fedfc = t542;
    *(uint8_t*)0x7fff001fedfb = t543;
    *(uint8_t*)0x7fff001fedfa = t544;
    *(uint8_t*)0x7fff001fedf9 = t545;
    *(uint64_t*)0x7fff001fedf8 = v3472;

    // 0x1415516f1: mov ecx, r12d
    *(bytes<0>*)<sym> = t546;

    // 0x1415516f4: and ecx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1415516f6: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t548;
    *(uint8_t*)0x7fff001fee2e = t549;
    *(uint8_t*)0x7fff001fee2d = t550;
    *(uint8_t*)0x7fff001fee2c = t551;
    *(uint32_t*)0x7fff001fee2c = v3579;

    // 0x1415516fb: cmp r10d, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x141551701: lea r10d, [rcx + r12]
    *(bytes<0>*)<sym> = t553;

    // 0x141551709: and r14d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x14155170c: cmp eax, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x14155170f: adc esi, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x14155171c: and r9d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x14155172a: cmp r9d, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x141551730: cmp edx, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x141551736: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x141551749: movzx edx, cl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x141551782: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3455;

    // 0x14155179c: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t562;
    *(uint8_t*)0x7fff001fede6 = t563;
    *(uint8_t*)0x7fff001fede5 = t564;
    *(uint8_t*)0x7fff001fede4 = t565;
    *(uint8_t*)0x7fff001fede3 = t566;
    *(uint8_t*)0x7fff001fede2 = t567;
    *(uint8_t*)0x7fff001fede1 = t568;
    *(uint64_t*)0x7fff001fede0 = v3285;

    // 0x1415517a4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v3829;

    // 0x1415517bd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v3864;

    // 0x1415517c1: cmp rdx, rax
    *(bytes<0>*)<sym> = v3846;

    // 0x1415517c4: adc r15d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x14155181b: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3767;

    // 0x141551827: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4007;

    // 0x14155183d: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t584;

    // 0x141551840: and ecx, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x141551842: lea r15d, [rax + rdx]
    *(bytes<0>*)<sym> = t584;

    // 0x141551846: add r15d, 0x38
    *(bytes<0>*)<sym> = t586;

    // 0x14155184a: and r15d, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x141551853: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4034;

    // 0x14155185d: cmp dword ptr [rbp - 0x18], ecx
    *(bytes<0>*)<sym> = t588;

    // 0x141551863: add edx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x141551865: lea edi, [rdx + r12]
    *(bytes<0>*)<sym> = t590;

    // 0x141551869: and edi, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x14155186b: cmp r15d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x14155186e: adc r12d, edx
    *(bytes<0>*)<sym> = t593;

    // 0x141551871: and ebx, r12d
    *(bytes<0>*)<sym> = t594;

    // 0x141551882: cmp ebx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x141551887: cmp dword ptr [rbp - 4], edi
    *(bytes<0>*)<sym> = t596;

    // 0x14155188d: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x1415518a9: movzx eax, al
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x1415518ba: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t600;
    *(uint8_t*)0x7fff001fee1e = t601;
    *(uint8_t*)0x7fff001fee1d = t602;
    *(uint8_t*)0x7fff001fee1c = t603;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v4268;

    // 0x1415518d2: lea ebx, [r14 + r13]
    *(bytes<0>*)<sym> = t607;

    // 0x1415518e4: mov edi, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1415518e7: shr edi, 2
    *(bytes<0>*)<sym> = t608;

    // 0x141551903: mov ecx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x141551906: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t609;
    *(uint8_t*)0x7fff001fed4e = t610;
    *(uint8_t*)0x7fff001fed4d = t611;
    *(uint8_t*)0x7fff001fed4c = t612;
    *(uint8_t*)0x7fff001fed4b = t613;
    *(uint8_t*)0x7fff001fed4a = t614;
    *(uint8_t*)0x7fff001fed49 = t615;
    *(uint64_t*)0x7fff001fed48 = v4285;

    // 0x14155190d: shr ecx, 3
    *(bytes<0>*)<sym> = t616;

    // 0x141551913: cmp dl, al
    *(bytes<0>*)<sym> = t617;

    // 0x14155191b: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551924: mov r11d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x14155192d: mov eax, r12d
    *(bytes<0>*)<sym> = t619;

    // 0x141551941: mov ebx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x14155194b: cmp sil, r11b
    *(bytes<0>*)<sym> = t620;

    // 0x141551954: test cl, 7
    *(bytes<0>*)<sym> = t621;

    // 0x14155195f: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14155196b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415519a9: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t622;
    *(uint8_t*)0x7fff001fee2c = t622;

    // 0x1415519b4: cmp r14, rax
    *(bytes<0>*)<sym> = v4642;

    // 0x1415519b7: adc ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t623;

    // 0x1415519ce: imul eax, dword ptr [rbp - 0x88], 0x32905521
    *(bytes<0>*)<sym> = t624;

    // 0x1415519f7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4781;

    // 0x141551a06: and ecx, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x141551a08: and r10d, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x141551a1b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t626;
    *(uint8_t*)0x7fff001fed3e = t627;
    *(uint8_t*)0x7fff001fed3d = t628;
    *(uint8_t*)0x7fff001fed3c = t629;
    *(uint8_t*)0x7fff001fed3b = t630;
    *(uint8_t*)0x7fff001fed3a = t631;
    *(uint8_t*)0x7fff001fed39 = t632;
    *(uint64_t*)0x7fff001fed38 = v4761;

    // 0x141551a22: shr r11d, 0xb
    *(bytes<0>*)<sym> = t633;

    // 0x141551a32: cmp r9w, cx
    *(bytes<0>*)<sym> = t634;

    // 0x141551a3d: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551a45: add edi, esi
    *(bytes<0>*)<sym> = t635;

    // 0x141551a49: and ecx, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x141551a51: and ebx, edi
    *(bytes<0>*)<sym> = t637;

    // 0x141551a53: shl edi, 0xb
    *(bytes<0>*)<sym> = t638;

    // 0x141551a56: or edi, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x141551a60: shr r10d, 0x16
    *(bytes<0>*)<sym> = t640;

    // 0x141551a6a: cmp dx, cx
    *(bytes<0>*)<sym> = t641;

    // 0x141551a7b: add r11d, esi
    *(bytes<0>*)<sym> = t635;

    // 0x141551a80: test r11d, 0x7ff
    *(bytes<0>*)<sym> = t642;

    // 0x141551a8a: and edx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x141551a8c: or edx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x141551a90: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551a9e: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551ab3: add r10d, edx
    *(bytes<0>*)<sym> = t645;

    // 0x141551ab9: shl r10d, 0x16
    *(bytes<0>*)<sym> = t646;

    // 0x141551abd: and edi, 0x3fffff
    *(bytes<0>*)<sym> = t647;

    // 0x141551ac3: or edi, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x141551ad1: mov dword ptr [rax + r15], edi
    *(uint8_t*)0x7fff001fed93 = t649;
    *(uint8_t*)0x7fff001fed92 = t650;
    *(uint8_t*)0x7fff001fed91 = t651;
    *(uint32_t*)0x7fff001fed90 = v5176;

    // 0x141551b7e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t652;
    *(uint8_t*)0x7fff001fee16 = t653;
    *(uint8_t*)0x7fff001fee15 = t654;
    *(uint8_t*)0x7fff001fee14 = t655;
    *(uint8_t*)0x7fff001fee13 = t656;
    *(uint8_t*)0x7fff001fee12 = t657;
    *(uint8_t*)0x7fff001fee11 = t658;
    *(uint64_t*)0x7fff001fee10 = v5246;

    // 0x141551c03: cmp r10, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x141551c0e: and ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x141551c3b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t661;
    *(uint8_t*)0x7fff001fee26 = t662;
    *(uint8_t*)0x7fff001fee25 = t663;
    *(uint8_t*)0x7fff001fee24 = t664;
    *(uint8_t*)0x7fff001fee23 = t665;
    *(uint8_t*)0x7fff001fee22 = t666;
    *(uint8_t*)0x7fff001fee21 = t667;
    *(uint64_t*)0x7fff001fee20 = v5544;

    // 0x141551c4a: mov qword ptr [rdx + r15], rsi
    *(uint64_t*)0x7fff001fed90 = v5565;

    // 0x141551c85: mov qword ptr [rdx + r15], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5660;

    // 0x141551d66: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t668;
    *(uint8_t*)0x7fff001fed46 = t669;
    *(uint8_t*)0x7fff001fed45 = t670;
    *(uint8_t*)0x7fff001fed44 = t671;
    *(uint8_t*)0x7fff001fed43 = t672;
    *(uint8_t*)0x7fff001fed42 = t673;
    *(uint8_t*)0x7fff001fed41 = t674;
    *(uint64_t*)0x7fff001fed40 = v5915;

    // 0x141551dbc: cmp r10, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x141551dc7: and ecx, esi
    *(bytes<0>*)<sym> = t676;

    // 0x141551dcc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t677;
    *(uint8_t*)0x7fff001fed76 = t678;
    *(uint8_t*)0x7fff001fed75 = t679;
    *(uint8_t*)0x7fff001fed74 = t680;
    *(uint8_t*)0x7fff001fed73 = t681;
    *(uint8_t*)0x7fff001fed72 = t682;
    *(uint8_t*)0x7fff001fed71 = t683;
    *(uint64_t*)0x7fff001fed70 = v6032;

    // 0x141551e8c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6249;

    // 0x141551eea: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1de6dfa982bb91c;

    // 0x141551f20: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6418;

    // 0x141551fb6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6613;

    // 0x141552001: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6702;

    // 0x141552050: cmp r15, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x141552056: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6808;

    // 0x14155206e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6827;

    // 0x14155209e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t685;
    *(uint8_t*)0x7fff001fed56 = t686;
    *(uint8_t*)0x7fff001fed55 = t687;
    *(uint8_t*)0x7fff001fed54 = t688;
    *(uint8_t*)0x7fff001fed53 = t689;
    *(uint8_t*)0x7fff001fed52 = t690;
    *(uint8_t*)0x7fff001fed51 = t691;
    *(uint64_t*)0x7fff001fed50 = v6896;

    // 0x1415520ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t692;
    *(uint8_t*)0x7fff001fed66 = t693;
    *(uint8_t*)0x7fff001fed65 = t694;
    *(uint8_t*)0x7fff001fed64 = t695;
    *(uint8_t*)0x7fff001fed63 = t696;
    *(uint8_t*)0x7fff001fed62 = t697;
    *(uint8_t*)0x7fff001fed61 = t698;
    *(uint64_t*)0x7fff001fed60 = v6993;

    // 0x141552109: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t699;
    *(uint8_t*)0x7fff001fed8e = t700;
    *(uint8_t*)0x7fff001fed8d = t701;
    *(uint8_t*)0x7fff001fed8c = t702;
    *(uint8_t*)0x7fff001fed8b = t703;
    *(uint8_t*)0x7fff001fed8a = t704;
    *(uint8_t*)0x7fff001fed89 = t705;
    *(uint64_t*)0x7fff001fed88 = v7030;

    // 0x141552120: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7053;

    // 0x1415521eb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7293;

    // 0x141552238: cmp r12, rax
    *(bytes<0>*)<sym> = t706;

    // 0x14155226a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7450;

    // 0x1415522bf: mov eax, edi
    *(bytes<0>*)<sym> = t707;

    // 0x1415522c1: shr eax, cl
    *(bytes<0>*)<sym> = t708;

    // 0x14155233a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t709;
    *(uint8_t*)0x7fff001fedfe = t710;
    *(uint8_t*)0x7fff001fedfd = t711;
    *(uint8_t*)0x7fff001fedfc = t712;
    *(uint8_t*)0x7fff001fedfb = t713;
    *(uint8_t*)0x7fff001fedfa = t714;
    *(uint8_t*)0x7fff001fedf9 = t715;
    *(uint64_t*)0x7fff001fedf8 = v7715;

    // 0x14155233e: mov ecx, r14d
    *(bytes<0>*)<sym> = t716;

    // 0x14155234d: shr eax, cl
    *(bytes<0>*)<sym> = t717;

    // 0x141552394: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t718;
    *(uint8_t*)0x7fff001fede6 = t719;
    *(uint8_t*)0x7fff001fede5 = t720;
    *(uint8_t*)0x7fff001fede4 = t721;
    *(uint8_t*)0x7fff001fede3 = t722;
    *(uint8_t*)0x7fff001fede2 = t723;
    *(uint8_t*)0x7fff001fede1 = t724;
    *(uint64_t*)0x7fff001fede0 = v7807;

    // 0x141552446: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t725;
    *(uint8_t*)0x7fff001fee16 = t726;
    *(uint8_t*)0x7fff001fee15 = t727;
    *(uint8_t*)0x7fff001fee14 = t728;
    *(uint8_t*)0x7fff001fee13 = t729;
    *(uint8_t*)0x7fff001fee12 = t730;
    *(uint8_t*)0x7fff001fee11 = t731;
    *(uint64_t*)0x7fff001fee10 = v8040;

    // 0x14155244e: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = t725;
    *(uint8_t*)0x7fff001fee46 = t726;
    *(uint8_t*)0x7fff001fee45 = t727;
    *(uint8_t*)0x7fff001fee44 = t728;
    *(uint8_t*)0x7fff001fee43 = t729;
    *(uint8_t*)0x7fff001fee42 = t730;
    *(uint8_t*)0x7fff001fee41 = t731;
    *(uint64_t*)0x7fff001fee40 = v8040;

    // 0x141552451: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t732;
    *(uint8_t*)0x7fff001fee4e = t733;
    *(uint8_t*)0x7fff001fee4d = t734;
    *(uint8_t*)0x7fff001fee4c = t735;
    *(uint8_t*)0x7fff001fee4b = t736;
    *(uint8_t*)0x7fff001fee4a = t737;
    *(uint8_t*)0x7fff001fee49 = t738;
    *(uint64_t*)0x7fff001fee48 = v8028;

    // 0x141552463: movzx eax, byte ptr [rbp - 4]
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t739;

    // 0x1415524c2: mov qword ptr [r10 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t740;
    *(uint8_t*)0x7fff001fee76 = t741;
    *(uint8_t*)0x7fff001fee75 = t742;
    *(uint8_t*)0x7fff001fee74 = t743;
    *(uint8_t*)0x7fff001fee73 = t744;
    *(uint8_t*)0x7fff001fee72 = t745;
    *(uint8_t*)0x7fff001fee71 = t746;
    *(uint64_t*)0x7fff001fee70 = v8179;

    // 0x141552588: mov qword ptr [rbx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t747;
    *(uint8_t*)0x7fff001fee8e = t748;
    *(uint8_t*)0x7fff001fee8d = t749;
    *(uint8_t*)0x7fff001fee8c = t750;
    *(uint8_t*)0x7fff001fee8b = t751;
    *(uint8_t*)0x7fff001fee8a = t752;
    *(uint8_t*)0x7fff001fee89 = t753;
    *(uint64_t*)0x7fff001fee88 = v8352;

    // 0x1415525a1: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t754;
    *(uint8_t*)0x7fff001fef2e = t755;
    *(uint8_t*)0x7fff001fef2d = t756;
    *(uint8_t*)0x7fff001fef2c = t757;
    *(uint8_t*)0x7fff001fef2b = t758;
    *(uint8_t*)0x7fff001fef2a = t759;
    *(uint8_t*)0x7fff001fef29 = t760;
    *(uint64_t*)0x7fff001fef28 = v8389;

    // 0x1415525ae: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t761;
    *(uint8_t*)0x7fff001fef36 = t762;
    *(uint8_t*)0x7fff001fef35 = t763;
    *(uint8_t*)0x7fff001fef34 = t764;
    *(uint8_t*)0x7fff001fef33 = t765;
    *(uint8_t*)0x7fff001fef32 = t766;
    *(uint8_t*)0x7fff001fef31 = t767;
    *(uint64_t*)0x7fff001fef30 = v8416;

    // 0x1415525b8: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t768;
    *(uint8_t*)0x7fff001fef66 = t769;
    *(uint8_t*)0x7fff001fef65 = t770;
    *(uint8_t*)0x7fff001fef64 = t771;
    *(uint8_t*)0x7fff001fef63 = t772;
    *(uint8_t*)0x7fff001fef62 = t773;
    *(uint8_t*)0x7fff001fef61 = t774;
    *(uint64_t*)0x7fff001fef60 = v8435;

    // 0x1415525d6: mov qword ptr [rbx + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8475;

    // 0x141552668: imul ecx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t775;

    // 0x141552682: add ecx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x141552684: add ecx, 0x6402e95
    *(bytes<0>*)<sym> = t777;

    // 0x141552702: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t778;
    *(uint8_t*)0x7fff001fefb6 = t779;
    *(uint8_t*)0x7fff001fefb5 = t780;
    *(uint8_t*)0x7fff001fefb4 = t781;
    *(uint8_t*)0x7fff001fefb3 = t782;
    *(uint8_t*)0x7fff001fefb2 = t783;
    *(uint8_t*)0x7fff001fefb1 = t784;
    *(uint64_t*)0x7fff001fefb0 = v8807;

    // 0x141552798: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v8974;

    // 0x14039d41b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14039d420;

    // 0x14039d428: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x14039d42c;

    // 0x103c1ae4313bca29: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t792;
    *(uint8_t*)0x103c1ae4313bca29 = t792;

    // 0x103c1ae4313bca2b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t793;
    *(uint8_t*)0x103c1ae4313bca29 = t793;

    // 0x103c1ae4313bca2d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t794;
    *(uint8_t*)0x103c1ae4313bca29 = t794;

    // 0x103c1ae4313bca2f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t795;
    *(uint8_t*)0x103c1ae4313bca29 = t795;

    // 0x103c1ae4313bca31: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t796;
    *(uint8_t*)0x103c1ae4313bca29 = t796;

    // 0x103c1ae4313bca33: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t797;
    *(uint8_t*)0x103c1ae4313bca29 = t797;

    // 0x103c1ae4313bca35: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t798;
    *(uint8_t*)0x103c1ae4313bca29 = t798;

    // 0x103c1ae4313bca37: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t799;
    *(uint8_t*)0x103c1ae4313bca29 = t799;

    // 0x103c1ae4313bca39: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t800;
    *(uint8_t*)0x103c1ae4313bca29 = t800;

    // 0x103c1ae4313bca3b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t801;
    *(uint8_t*)0x103c1ae4313bca29 = t801;

    // 0x103c1ae4313bca3d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t802;
    *(uint8_t*)0x103c1ae4313bca29 = t802;

    // 0x103c1ae4313bca3f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t803;
    *(uint8_t*)0x103c1ae4313bca29 = t803;

    // 0x103c1ae4313bca41: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t804;
    *(uint8_t*)0x103c1ae4313bca29 = t804;

    // 0x103c1ae4313bca43: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t805;
    *(uint8_t*)0x103c1ae4313bca29 = t805;

    // 0x103c1ae4313bca45: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t806;
    *(uint8_t*)0x103c1ae4313bca29 = t806;

    // 0x103c1ae4313bca47: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t807;
    *(uint8_t*)0x103c1ae4313bca29 = t807;

    // 0x103c1ae4313bca49: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t808;
    *(uint8_t*)0x103c1ae4313bca29 = t808;

    // 0x103c1ae4313bca4b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t809;
    *(uint8_t*)0x103c1ae4313bca29 = t809;

    // 0x103c1ae4313bca4d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t810;
    *(uint8_t*)0x103c1ae4313bca29 = t810;

    // 0x103c1ae4313bca4f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t811;
    *(uint8_t*)0x103c1ae4313bca29 = t811;

    // 0x103c1ae4313bca51: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t812;
    *(uint8_t*)0x103c1ae4313bca29 = t812;

    // 0x103c1ae4313bca53: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t813;
    *(uint8_t*)0x103c1ae4313bca29 = t813;

    // 0x103c1ae4313bca55: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t814;
    *(uint8_t*)0x103c1ae4313bca29 = t814;

    // 0x103c1ae4313bca57: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t815;
    *(uint8_t*)0x103c1ae4313bca29 = t815;

    // 0x103c1ae4313bca59: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t816;
    *(uint8_t*)0x103c1ae4313bca29 = t816;

    // 0x103c1ae4313bca5b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t817;
    *(uint8_t*)0x103c1ae4313bca29 = t817;

    // 0x103c1ae4313bca5d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t818;
    *(uint8_t*)0x103c1ae4313bca29 = t818;

    // 0x103c1ae4313bca5f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t819;
    *(uint8_t*)0x103c1ae4313bca29 = t819;

    // 0x103c1ae4313bca61: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t820;
    *(uint8_t*)0x103c1ae4313bca29 = t820;

    // 0x103c1ae4313bca63: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t821;
    *(uint8_t*)0x103c1ae4313bca29 = t821;

    // 0x103c1ae4313bca65: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t822;
    *(uint8_t*)0x103c1ae4313bca29 = t822;

    // 0x103c1ae4313bca67: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t823;
    *(uint8_t*)0x103c1ae4313bca29 = t823;

    // 0x103c1ae4313bca69: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t824;
    *(uint8_t*)0x103c1ae4313bca29 = t824;

    // 0x103c1ae4313bca6b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t825;
    *(uint8_t*)0x103c1ae4313bca29 = t825;

    // 0x103c1ae4313bca6d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t826;
    *(uint8_t*)0x103c1ae4313bca29 = t826;

    // 0x103c1ae4313bca6f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t827;
    *(uint8_t*)0x103c1ae4313bca29 = t827;

    // 0x103c1ae4313bca71: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t828;
    *(uint8_t*)0x103c1ae4313bca29 = t828;

    // 0x103c1ae4313bca73: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t829;
    *(uint8_t*)0x103c1ae4313bca29 = t829;

    // 0x103c1ae4313bca75: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t830;
    *(uint8_t*)0x103c1ae4313bca29 = t830;

    // 0x103c1ae4313bca77: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t831;
    *(uint8_t*)0x103c1ae4313bca29 = t831;

    // 0x103c1ae4313bca79: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t832;
    *(uint8_t*)0x103c1ae4313bca29 = t832;

    // 0x103c1ae4313bca7b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t833;
    *(uint8_t*)0x103c1ae4313bca29 = t833;

    // 0x103c1ae4313bca7d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t834;
    *(uint8_t*)0x103c1ae4313bca29 = t834;
```
