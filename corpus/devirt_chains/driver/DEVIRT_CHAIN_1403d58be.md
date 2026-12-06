# Devirtualized pseudocode — chain driver_1403d58be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d58be` |
| seed | `0xf6ad462fad0574e8` |
| insns_emulated | `3831` |
| expected_insns | `1380` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25872` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1329 |
| raw mem_writes | 6041 |
| stmts after lifting | 2746 |
| constant-only writes before fold | 1386 |
| constant-only writes after fold  | 1386 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 102 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25874
```

## CSE common sub-expressions

```
    t1 = (v3568 ^ v3564)
    t2 = (v3570 * v3564)
    t3 = (v3581 >> 0x3c)
    t4 = (v3590 >> 0x20)
    t5 = (v3592 >> (zext<64>(extract<7:0>(v3583)) & 0x3f))
    t6 = (v3599 ^ v3577)
    t7 = (v3006 ^ v3613)
    t8 = (v3615 * v3613)
    t9 = (v3626 >> 0x3c)
   t10 = (v3635 >> 0x20)
   t11 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t12 = (v3606 * v3564)
   t13 = (v3644 ^ v3622)
   t14 = (v3655 * v3613)
   t15 = (v3651 ^ v3662)
   t16 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t17 = (v3719 ^ v3704)
   t18 = (v3721 * v3704)
   t19 = (v3732 >> 0x3c)
   t20 = (v3741 >> 0x20)
   t21 = (v3743 >> (zext<64>(extract<7:0>(v3734)) & 0x3f))
   t22 = (v3750 ^ v3728)
   t23 = (v3757 * v3704)
   t24 = (v3764 ^ v3662)
   t25 = concat(extract<63:8>(v3566), ((v3783 == 1) ? 0x1 : 0x0))
   t26 = (v3800 ^ v3798)
   t27 = (v3802 * v3798)
   t28 = (v3813 >> 0x3c)
   t29 = (v3822 >> 0x20)
   t30 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t31 = (v3831 ^ v3809)
   t32 = (v3838 * v3798)
   t33 = (v3845 ^ v3662)
   t34 = zext<?>(v3856)
   t35 = concat(extract<63:8>(v3857), (((v3783 == 1) ? 0x1 : 0x0) & ((v3696 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((v3881 == 1) ? 0x1 : 0x0))
   t37 = (v3896 ^ v3892)
   t38 = (v3898 * v3892)
   t39 = (v3909 >> 0x3c)
   t40 = (v3918 >> 0x20)
   t41 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t42 = (v3927 ^ v3905)
   t43 = (v3934 * v3892)
   t44 = (v3947 ^ v3945)
   t45 = (v3949 * v3945)
   t46 = (v3960 >> 0x3c)
   t47 = (v3969 >> 0x20)
   t48 = (v3971 >> (zext<64>(extract<7:0>(v3962)) & 0x3f))
   t49 = (v3978 ^ v3956)
   t50 = (v3985 * v3945)
   t51 = (v3992 ^ v3941)
   t52 = (v4005 ^ v4003)
   t53 = (v4007 * v4003)
   t54 = (v4018 >> 0x3c)
   t55 = (v4038 >> 0x20)
   t56 = (v4040 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t57 = (v4054 ^ v3996)
   t58 = (v4047 ^ v4014)
   t59 = (v4063 * v4003)
   t60 = (v4070 ^ v3941)
   t61 = (v4081 ^ v4074)
   t62 = zext<?>(v4091)
   t63 = zext<?>(v4101)
   t64 = (v4083 | v4056)
   t65 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t66 = (v3894 ^ v4132)
   t67 = (v4134 * v4132)
   t68 = (v4145 >> 0x3c)
   t69 = (v4154 >> 0x20)
   t70 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t71 = (v4163 ^ v4141)
   t72 = (v4170 * v4132)
   t73 = (v4177 ^ v3941)
   t74 = concat(0x0, ((v4196 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4213)
   t76 = zext<?>(v4216)
   t77 = zext<?>(v4224)
   t78 = (v4260 * v4225)
   t79 = (v4252 + v4262)
   t80 = (v4408 * v4266)
   t81 = (v4440 + v4459)
   t82 = (v4598 * v4266)
   t83 = (v4606 - v4578)
   t84 = (v4620 + v4618)
   t85 = (v5533 ^ v5529)
   t86 = (v5535 * v5529)
   t87 = (v5546 >> 0x3c)
   t88 = (v5555 >> 0x20)
   t89 = (v5557 >> (zext<64>(extract<7:0>(v5548)) & 0x3f))
   t90 = (v5564 ^ v5542)
   t91 = (v5604 * v5529)
   t92 = (v5617 ^ v5615)
   t93 = (v5619 * v5615)
   t94 = (v5630 >> 0x3c)
   t95 = (v5639 >> 0x20)
   t96 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t97 = (v5648 ^ v5626)
   t98 = (v5655 * v5615)
   t99 = (v5662 ^ v5611)
  t100 = (v5675 ^ v5673)
  t101 = (v5677 * v5673)
  t102 = (v5688 >> 0x3c)
  t103 = (v5697 >> 0x20)
  t104 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t105 = (v5713 ^ v5666)
  t106 = (v5706 ^ v5684)
  t107 = (v5722 * v5673)
  t108 = (v5729 ^ v5611)
  t109 = (v5740 ^ v5733)
  t110 = (v5742 | v5715)
  t111 = (v5758 ^ v5756)
  t112 = (v5760 * v5756)
  t113 = (v5771 >> 0x3c)
  t114 = (v5780 >> 0x20)
  t115 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
  t116 = (v5789 ^ v5767)
  t117 = (v5796 * v5756)
  t118 = (v5803 ^ v5611)
  t119 = (v5814 ^ v5807)
  t120 = (v5816 | v5749)
  t121 = concat(0x0, ((v5870 == 1) ? 0x1 : 0x0))
  t122 = (v5898 ^ v5896)
  t123 = (v5900 * v5896)
  t124 = (v5911 >> 0x3c)
  t125 = (v5920 >> 0x20)
  t126 = (v5922 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
  t127 = (v5929 ^ v5907)
  t128 = (v5936 * v5896)
  t129 = (v5943 ^ v5611)
  t130 = (v5983 + v5975)
  t131 = (v5995 ^ v5993)
  t132 = (v5997 * v5993)
  t133 = (v6008 >> 0x3c)
  t134 = (v6017 >> 0x20)
  t135 = (v6019 >> (zext<64>(extract<7:0>(v6010)) & 0x3f))
  t136 = (v6026 ^ v6004)
  t137 = (v6045 * v5993)
  t138 = (v6058 ^ v6056)
  t139 = (v6060 * v6056)
  t140 = (v6071 >> 0x3c)
  t141 = (v6080 >> 0x20)
  t142 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
  t143 = (v6089 ^ v6067)
  t144 = (v6096 * v6056)
  t145 = (v6052 ^ v6103)
  t146 = (v6116 ^ v6114)
  t147 = (v6118 * v6114)
  t148 = (v6129 >> 0x3c)
  t149 = (v6138 >> 0x20)
  t150 = (v6140 >> (zext<64>(extract<7:0>(v6131)) & 0x3f))
  t151 = (v6154 ^ v6107)
  t152 = (v6147 ^ v6125)
  t153 = (v6163 * v6114)
  t154 = (v6170 ^ v6103)
  t155 = (v6181 ^ v6174)
  t156 = (v6183 | v6156)
  t157 = (v6199 ^ v6197)
  t158 = (v6201 * v6197)
  t159 = (v6212 >> 0x3c)
  t160 = (v6221 >> 0x20)
  t161 = (v6223 >> (zext<64>(extract<7:0>(v6214)) & 0x3f))
  t162 = (v6230 ^ v6208)
  t163 = (v6237 * v6197)
  t164 = (v6244 ^ v6103)
  t165 = (v6255 ^ v6248)
  t166 = (v6257 | v6190)
  t167 = concat(0x0, ((v6320 == 1) ? 0x1 : 0x0))
  t168 = (v6337 ^ v6335)
  t169 = (v6339 * v6335)
  t170 = (v6350 >> 0x3c)
  t171 = (v6359 >> 0x20)
  t172 = (v6361 >> (zext<64>(extract<7:0>(v6352)) & 0x3f))
  t173 = (v6368 ^ v6346)
  t174 = (v6375 * v6335)
  t175 = (v6382 ^ v6103)
  t176 = (v6409 + v6401)
  t177 = concat(0x0, (((v4196 == 1) ? 0x1 : 0x0) & v4129))
  t178 = concat(extract<63:8>(v3566), (((v3783 == 1) ? 0x1 : 0x0) & v3889))
  t179 = concat(extract<63:8>(v3566), ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v7137)
  t181 = concat(0x0, ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0))))
  t182 = concat(extract<63:8>(v7147), (extract<7:0>((v7130 + v7086)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))))
  t183 = concat(extract<63:8>(v3566), (((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0))
  t184 = concat(extract<63:8>(v3566), ((((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0) - zext<?>(v7197)))
  t185 = concat(extract<63:8>(v3566), (((((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0) - zext<?>(v7197)) << 0x5))
  t186 = concat(extract<63:8>(v7147), ((extract<7:0>((v7130 + v7086)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t187 = concat(extract<63:8>(v7147), (((extract<7:0>((v7130 + v7086)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0) - zext<?>(v7197)) << 0x5)))
  t188 = (v7234 & v7232)
  t189 = zext<?>(v7244)
  t190 = (v7245 | v7236)
  t191 = (v7254 * v7247)
  t192 = (v7301 - v7303)
  t193 = (v7321 - v7328)
  t194 = (v7344 + v7336)
  t195 = zext<?>(v7392)
  t196 = zext<?>(v7395)
  t197 = zext<?>(v7403)
  t198 = zext<?>(v7406)
  t199 = zext<?>(v7414)
  t200 = zext<?>(v7423)
  t201 = zext<?>(v7426)
  t202 = zext<?>(v7434)
  t203 = zext<?>(v7443)
  t204 = zext<?>(v7446)
  t205 = zext<?>(v7455)
  t206 = (v7463 >> 0x1c)
  t207 = zext<?>(v7472)
  t208 = zext<?>(v7475)
  t209 = (v7483 >> 0x1b)
  t210 = zext<?>(v7492)
  t211 = concat(0x0, (((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7525)
  t213 = zext<?>(v7536)
  t214 = zext<?>(v7545)
  t215 = (v7546 << 0x1c)
  t216 = (v7456 | v7556)
  t217 = zext<?>(v7570)
  t218 = (v7578 >> 0x38)
  t219 = (v7299 >> 0x37)
  t220 = concat(extract<63:8>(v7587), (extract<7:0>(v7587) & 0xfe))
  t221 = zext<?>(v7601)
  t222 = zext<?>(v7609)
  t223 = zext<?>(v7618)
  t224 = concat(extract<63:8>(v7619), ((v7632 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0) & ((v7632 == 1) ? 0x1 : 0x0)))
  t226 = concat(extract<63:8>(v7571), (((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v7571), ((((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0) | ((((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0) & ((v7632 == 1) ? 0x1 : 0x0))))
  t228 = concat(extract<63:8>(v7571), (((((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0) | ((((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0) & ((v7632 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7587) & 0xfe)))
  t229 = concat(extract<63:8>(v7580), (extract<7:0>(v7580) + zext<?>(v7669)))
  t230 = concat(extract<63:8>(v7580), ((extract<7:0>(v7580) + zext<?>(v7669)) - (((((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0) | ((((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0) & ((v7632 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7587) & 0xfe))))
  t231 = concat(extract<63:8>(v7580), (((extract<7:0>(v7580) + zext<?>(v7669)) - (((((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0) | ((((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0) & ((v7632 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7587) & 0xfe))) + 0x7f))
  t232 = zext<?>(v7700)
  t233 = (v7701 << 0x38)
  t234 = (v7563 & v7710)
  t235 = (v7712 | v7703)
  t236 = (v7737 - v7382)
  t237 = zext<?>(v7831)
  t238 = zext<?>(v7839)
  t239 = zext<?>(v7883)
  t240 = (v7916 >> 0x17)
  t241 = zext<?>(v7927)
  t242 = zext<?>(v7930)
  t243 = concat(0x0, (((~(v7947) & ~(v7951)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((~(v7964) & ~(v7968)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v7972)
  t246 = zext<?>(v7983)
  t247 = zext<?>(v7991)
  t248 = zext<?>(v8000)
  t249 = zext<?>(v8009)
  t250 = (v8001 << 0x17)
  t251 = (v8031 >> 0x2e)
  t252 = zext<?>(v8053)
  t253 = concat(0x0, (((~(v8070) & ~(v8074)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v8078)
  t255 = concat(0x0, ((v8099 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8103)
  t257 = zext<?>(v8111)
  t258 = concat(0x0, (((~(v8128) & ~(v8132)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8136)
  t260 = zext<?>(v8145)
  t261 = concat(0x0, ((v8166 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v8170)
  t263 = zext<?>(v8178)
  t264 = zext<?>(v8186)
  t265 = zext<?>(v8195)
  t266 = zext<?>(v8204)
  t267 = zext<?>(v8213)
  t268 = (v8222 & v8024)
  t269 = (v8214 << 0x2e)
  t270 = (v8224 | v8231)
  t271 = (v8033 - v8238)
  t272 = (v8315 - v8238)
  t273 = (v8322 - v8311)
  t274 = (v8338 + v8330)
  t275 = (v8299 - v8311)
  t276 = (v8311 + v8238)
  t277 = (v8399 - v8401)
  t278 = (v8438 + v8401)
  t279 = zext<?>(v8517)
  t280 = (v8552 >> 0x1e)
  t281 = zext<?>(v8561)
  t282 = zext<?>(v8564)
  t283 = concat(0x0, (((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0))
  t284 = concat(0x0, (((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v8608)
  t286 = zext<?>(v8619)
  t287 = zext<?>(v8627)
  t288 = zext<?>(v8636)
  t289 = zext<?>(v8645)
  t290 = (v8637 << 0x1e)
  t291 = (v8676 >> 0x3c)
  t292 = concat(0x0, extract<7:0>(v8678))
  t293 = concat(0x0, (((~(v8696) & ~(v8700)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8704)
  t295 = concat(extract<63:8>(v8705), ((v8718 == 1) ? 0x1 : 0x0))
  t296 = concat(0x0, ((((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0) & ((v8718 == 1) ? 0x1 : 0x0)))
  t297 = concat(0x0, (((((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0) & ((v8718 == 1) ? 0x1 : 0x0)) | (((~(v8696) & ~(v8700)) == 1) ? 0x1 : 0x0)))
  t298 = concat(extract<63:8>(v8705), (((~(v8738) & ~(v8742)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v8746)
  t300 = zext<?>(v8755)
  t301 = concat(extract<63:8>(v8620), ((v8769 == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, (extract<7:0>(v8678) + (((((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0) & ((v8718 == 1) ? 0x1 : 0x0)) | (((~(v8696) & ~(v8700)) == 1) ? 0x1 : 0x0))))
  t303 = concat(0x0, ((((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0) & ((v8769 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x0, (((((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0) & ((v8769 == 1) ? 0x1 : 0x0)) | (((~(v8738) & ~(v8742)) == 1) ? 0x1 : 0x0)))
  t305 = concat(0x0, ((((((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0) & ((v8769 == 1) ? 0x1 : 0x0)) | (((~(v8738) & ~(v8742)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8678)))
  t306 = concat(0x0, ((extract<7:0>(v8678) + (((((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0) & ((v8718 == 1) ? 0x1 : 0x0)) | (((~(v8696) & ~(v8700)) == 1) ? 0x1 : 0x0))) - ((((((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0) & ((v8769 == 1) ? 0x1 : 0x0)) | (((~(v8738) & ~(v8742)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8678))))
  t307 = (v8819 & v8660)
  t308 = zext<?>(v8829)
  t309 = (v8830 << 0x3c)
  t310 = (v8821 | v8832)
  t311 = (v8238 - v8839)
  t312 = (v8882 - v8858)
  t313 = -(v8858)
  t314 = concat(extract<63:8>(v9370), (v4090 & v3889))
  t315 = zext<?>(v9391)
  t316 = (v9392 | v9383)
  t317 = (v9401 * v9394)
  t318 = (v9460 - v9458)
  t319 = (v9472 + v9458)
  t320 = (v9495 - v9497)
  t321 = (v9507 + v9497)
  t322 = (v9696 - v9698)
  t323 = (v9698 + v2792)
  t324 = (v9718 + v9716)
  t325 = (v10106 * v10104)
  t326 = (v10112 >> 0x20)
  t327 = (v10121 >> 0x3c)
  t328 = (v10114 >> (zext<64>(extract<7:0>(v10123)) & 0x3f))
  t329 = (v10130 ^ v10108)
  t330 = (v10139 * v10104)
  t331 = (v10146 ^ v10100)
  t332 = (v10171 * v10150)
  t333 = -(v10173)
  t334 = (v10189 * v10150)
  t335 = (v10195 ^ v10100)
  t336 = (v10197 ^ v10191)
  t337 = (v10211 * v10150)
  t338 = (v10217 - v10213)
  t339 = extract<63:56>(v2048)
  t340 = extract<55:48>(v2048)
  t341 = extract<47:40>(v2048)
  t342 = extract<39:32>(v2048)
  t343 = extract<31:24>(v2048)
  t344 = extract<23:16>(v2048)
  t345 = extract<15:8>(v2048)
  t346 = extract<63:56>(v2050)
  t347 = extract<55:48>(v2050)
  t348 = extract<47:40>(v2050)
  t349 = extract<39:32>(v2050)
  t350 = extract<31:24>(v2050)
  t351 = extract<23:16>(v2050)
  t352 = extract<15:8>(v2050)
  t353 = extract<63:56>(v2054)
  t354 = extract<55:48>(v2054)
  t355 = extract<47:40>(v2054)
  t356 = extract<39:32>(v2054)
  t357 = extract<31:24>(v2054)
  t358 = extract<23:16>(v2054)
  t359 = extract<15:8>(v2054)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2056)
  t368 = extract<55:48>(v2056)
  t369 = extract<47:40>(v2056)
  t370 = extract<39:32>(v2056)
  t371 = extract<31:24>(v2056)
  t372 = extract<23:16>(v2056)
  t373 = extract<15:8>(v2056)
  t374 = extract<63:56>(v2051)
  t375 = extract<55:48>(v2051)
  t376 = extract<47:40>(v2051)
  t377 = extract<39:32>(v2051)
  t378 = extract<31:24>(v2051)
  t379 = extract<23:16>(v2051)
  t380 = extract<15:8>(v2051)
  t381 = extract<63:56>(v2053)
  t382 = extract<55:48>(v2053)
  t383 = extract<47:40>(v2053)
  t384 = extract<39:32>(v2053)
  t385 = extract<31:24>(v2053)
  t386 = extract<23:16>(v2053)
  t387 = extract<15:8>(v2053)
  t388 = extract<63:56>(v2055)
  t389 = extract<55:48>(v2055)
  t390 = extract<47:40>(v2055)
  t391 = extract<39:32>(v2055)
  t392 = extract<31:24>(v2055)
  t393 = extract<23:16>(v2055)
  t394 = extract<15:8>(v2055)
  t395 = extract<63:56>(v2057)
  t396 = extract<55:48>(v2057)
  t397 = extract<47:40>(v2057)
  t398 = extract<39:32>(v2057)
  t399 = extract<31:24>(v2057)
  t400 = extract<23:16>(v2057)
  t401 = extract<15:8>(v2057)
  t402 = extract<63:56>(v2403)
  t403 = extract<55:48>(v2403)
  t404 = extract<47:40>(v2403)
  t405 = extract<39:32>(v2403)
  t406 = extract<31:24>(v2403)
  t407 = extract<23:16>(v2403)
  t408 = extract<15:8>(v2403)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2049)
  t417 = extract<55:48>(v2049)
  t418 = extract<47:40>(v2049)
  t419 = extract<39:32>(v2049)
  t420 = extract<31:24>(v2049)
  t421 = extract<23:16>(v2049)
  t422 = extract<15:8>(v2049)
  t423 = extract<63:56>(v2805)
  t424 = extract<55:48>(v2805)
  t425 = extract<47:40>(v2805)
  t426 = extract<39:32>(v2805)
  t427 = extract<31:24>(v2805)
  t428 = extract<23:16>(v2805)
  t429 = extract<15:8>(v2805)
  t430 = extract<63:56>(v2818)
  t431 = extract<55:48>(v2818)
  t432 = extract<47:40>(v2818)
  t433 = extract<39:32>(v2818)
  t434 = extract<31:24>(v2818)
  t435 = extract<23:16>(v2818)
  t436 = extract<15:8>(v2818)
  t437 = extract<63:56>(v2831)
  t438 = extract<55:48>(v2831)
  t439 = extract<47:40>(v2831)
  t440 = extract<39:32>(v2831)
  t441 = extract<31:24>(v2831)
  t442 = extract<23:16>(v2831)
  t443 = extract<15:8>(v2831)
  t444 = extract<63:56>(v2935)
  t445 = extract<55:48>(v2935)
  t446 = extract<47:40>(v2935)
  t447 = extract<39:32>(v2935)
  t448 = extract<31:24>(v2935)
  t449 = extract<23:16>(v2935)
  t450 = extract<15:8>(v2935)
  t451 = extract<63:56>(v2954)
  t452 = extract<55:48>(v2954)
  t453 = extract<47:40>(v2954)
  t454 = extract<39:32>(v2954)
  t455 = extract<31:24>(v2954)
  t456 = extract<23:16>(v2954)
  t457 = extract<15:8>(v2954)
  t458 = extract<63:56>(v2980)
  t459 = extract<55:48>(v2980)
  t460 = extract<47:40>(v2980)
  t461 = extract<39:32>(v2980)
  t462 = extract<31:24>(v2980)
  t463 = extract<23:16>(v2980)
  t464 = extract<15:8>(v2980)
  t465 = extract<63:56>(v2993)
  t466 = extract<55:48>(v2993)
  t467 = extract<47:40>(v2993)
  t468 = extract<39:32>(v2993)
  t469 = extract<31:24>(v2993)
  t470 = extract<23:16>(v2993)
  t471 = extract<15:8>(v2993)
  t472 = (v3681 - v3688)
  t473 = extract<63:56>(v3566)
  t474 = extract<55:48>(v3566)
  t475 = extract<47:40>(v3566)
  t476 = extract<39:32>(v3566)
  t477 = extract<31:24>(v3566)
  t478 = extract<23:16>(v3566)
  t479 = extract<15:8>(v3566)
  t480 = (v3768 - v3775)
  t481 = extract<31:0>(v3785)
  t482 = (v3849 - v3866)
  t483 = ((v3881 == 1) ? 0x1 : 0x0)
  t484 = extract<31:0>(v3883)
  t485 = (((v3783 == 1) ? 0x1 : 0x0) & ((v3696 == 1) ? 0x1 : 0x0))
  t486 = zext<?>(v4090)
  t487 = extract<31:24>(v4091)
  t488 = extract<23:16>(v4091)
  t489 = extract<15:8>(v4091)
  t490 = (v4091 & extract<31:0>(v3883))
  t491 = extract<31:0>(v4123)
  t492 = (v4181 - v4188)
  t493 = (v4213 & extract<31:0>(v4200))
  t494 = (v4216 | v4101)
  t495 = extract<63:56>(v4266)
  t496 = extract<55:48>(v4266)
  t497 = extract<47:40>(v4266)
  t498 = extract<39:32>(v4266)
  t499 = extract<31:24>(v4224)
  t500 = extract<23:16>(v4224)
  t501 = extract<15:8>(v4224)
  t502 = extract<63:56>(v5947)
  t503 = extract<55:48>(v5947)
  t504 = extract<47:40>(v5947)
  t505 = extract<39:32>(v5947)
  t506 = extract<31:24>(v5947)
  t507 = extract<23:16>(v5947)
  t508 = extract<15:8>(v5947)
  t509 = extract<31:0>((v7130 + v7086))
  t510 = (((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)) - extract<7:0>((v7130 + v7086)))
  t511 = (extract<7:0>((v7130 + v7086)) - (extract<7:0>((v7130 + v7086)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))))
  t512 = (((extract<7:0>((v7130 + v7086)) - ((((v4196 == 1) ? 0x1 : 0x0) & v4129) & ((((v3783 == 1) ? 0x1 : 0x0) & v3889) & ((v3696 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v7187) & ~(v7191)) == 1) ? 0x1 : 0x0) - zext<?>(v7197)) << 0x5))
  t513 = zext<?>(v7243)
  t514 = extract<31:0>(v7299)
  t515 = (v7392 & 0xfffffff)
  t516 = (v7403 & 0x2a35908)
  t517 = (v7406 + v7406)
  t518 = extract<31:0>((0xaa35908 + v7299))
  t519 = (v7423 & 0xfffffff)
  t520 = -(v7414)
  t521 = extract<31:0>((v7299 + v7435))
  t522 = (v7443 + 0xaa35908)
  t523 = (v7446 & 0xfffffff)
  t524 = extract<31:0>(v7465)
  t525 = (v7472 & 0xfffffff)
  t526 = (extract<31:0>(v7485) & 0x6801905)
  t527 = (v7455 - v7426)
  t528 = (v7426 - v7395)
  t529 = ((extract<31:0>(v7465) + 0x3400c82) + zext<?>(v7519))
  t530 = (v7525 - v7492)
  t531 = (v7536 - extract<31:0>(v7515))
  t532 = (v7545 & 0xfffffff)
  t533 = (v7525 & 0xfffffff)
  t534 = (v7492 + extract<31:0>(v7515))
  t535 = -(v7609)
  t536 = (v7618 & 0xfffffff)
  t537 = (v7570 - v7601)
  t538 = (v7601 - v7475)
  t539 = (((extract<7:0>(v7580) + zext<?>(v7669)) - (((((~(v7645) & ~(v7649)) == 1) ? 0x1 : 0x0) | ((((~(v7509) & ~(v7513)) == 1) ? 0x1 : 0x0) & ((v7632 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7587) & 0xfe))) + 0x7f)
  t540 = zext<?>(v7699)
  t541 = extract<63:56>(v7719)
  t542 = extract<55:48>(v7719)
  t543 = extract<47:40>(v7719)
  t544 = extract<39:32>(v7719)
  t545 = extract<31:24>(v7719)
  t546 = extract<23:16>(v7719)
  t547 = extract<15:8>(v7719)
  t548 = extract<63:56>(v7806)
  t549 = extract<55:48>(v7806)
  t550 = extract<47:40>(v7806)
  t551 = extract<39:32>(v7806)
  t552 = extract<31:24>(v7806)
  t553 = extract<23:16>(v7806)
  t554 = extract<15:8>(v7806)
  t555 = extract<31:0>(v7829)
  t556 = extract<31:24>(v7829)
  t557 = extract<23:16>(v7829)
  t558 = extract<15:8>(v7829)
  t559 = extract<7:0>(v7829)
  t560 = (v7839 & 0x7fffff)
  t561 = extract<31:0>(v7920)
  t562 = -(v7883)
  t563 = (v7927 + extract<31:0>(v7953))
  t564 = (v7972 & 0x7fffff)
  t565 = (v7972 - v7930)
  t566 = (v7991 - extract<31:0>(v7970))
  t567 = (0x7fffff & v8000)
  t568 = extract<31:0>(v8035)
  t569 = -(v7983)
  t570 = (extract<31:0>(v7920) + extract<31:0>(v7953))
  t571 = (v8078 & 0x7fffff)
  t572 = (extract<31:0>(v8101) & extract<31:0>(v7953))
  t573 = (v8103 | extract<31:0>(v8076))
  t574 = (v8009 - v7983)
  t575 = (v7930 + extract<31:0>(v7970))
  t576 = -(v8136)
  t577 = (v8145 & 0x7fffff)
  t578 = (extract<31:0>(v8168) & extract<31:0>(v7970))
  t579 = (v8170 | extract<31:0>(v8134))
  t580 = (v8178 + v8053)
  t581 = (v8195 + v8111)
  t582 = (v8204 - v8186)
  t583 = extract<63:56>(v8442)
  t584 = extract<55:48>(v8442)
  t585 = extract<47:40>(v8442)
  t586 = extract<39:32>(v8442)
  t587 = extract<31:24>(v8442)
  t588 = extract<23:16>(v8442)
  t589 = extract<15:8>(v8442)
  t590 = (v7839 & 0x3fffffff)
  t591 = extract<31:0>(v8554)
  t592 = -(v8517)
  t593 = (v8561 + extract<31:0>(v8589))
  t594 = (v8608 & 0x3fffffff)
  t595 = (v8608 - v8564)
  t596 = (v8627 - extract<31:0>(v8606))
  t597 = (0x3fffffff & v8636)
  t598 = -(v8619)
  t599 = (extract<31:0>(v8554) + extract<31:0>(v8589))
  t600 = (v8704 & 0x3fffffff)
  t601 = (v8645 - v8619)
  t602 = (v8564 + extract<31:0>(v8606))
  t603 = -(v8746)
  t604 = (v8755 & 0x3fffffff)
  t605 = ((extract<7:0>(v8678) + (((((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0) & ((v8718 == 1) ? 0x1 : 0x0)) | (((~(v8696) & ~(v8700)) == 1) ? 0x1 : 0x0))) - ((((((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0) & ((v8769 == 1) ? 0x1 : 0x0)) | (((~(v8738) & ~(v8742)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8678)))
  t606 = zext<?>(v8828)
  t607 = extract<63:56>(v9104)
  t608 = extract<55:48>(v9104)
  t609 = extract<47:40>(v9104)
  t610 = extract<39:32>(v9104)
  t611 = extract<31:24>(v9104)
  t612 = extract<23:16>(v9104)
  t613 = extract<15:8>(v9104)
  t614 = extract<63:56>(v8384)
  t615 = extract<55:48>(v8384)
  t616 = extract<47:40>(v8384)
  t617 = extract<39:32>(v8384)
  t618 = extract<31:24>(v8384)
  t619 = extract<23:16>(v8384)
  t620 = extract<15:8>(v8384)
  t621 = extract<63:56>(v9128)
  t622 = extract<55:48>(v9128)
  t623 = extract<47:40>(v9128)
  t624 = extract<39:32>(v9128)
  t625 = extract<31:24>(v9128)
  t626 = extract<23:16>(v9128)
  t627 = extract<15:8>(v9128)
  t628 = extract<63:56>(v9287)
  t629 = extract<55:48>(v9287)
  t630 = extract<47:40>(v9287)
  t631 = extract<39:32>(v9287)
  t632 = extract<31:24>(v9287)
  t633 = extract<23:16>(v9287)
  t634 = extract<15:8>(v9287)
  t635 = (v4090 & v3889)
  t636 = zext<?>(v9390)
  t637 = extract<63:56>(v9476)
  t638 = extract<55:48>(v9476)
  t639 = extract<47:40>(v9476)
  t640 = extract<39:32>(v9476)
  t641 = extract<31:24>(v9476)
  t642 = extract<23:16>(v9476)
  t643 = extract<15:8>(v9476)
  t644 = extract<63:56>(v9511)
  t645 = extract<55:48>(v9511)
  t646 = extract<47:40>(v9511)
  t647 = extract<39:32>(v9511)
  t648 = extract<31:24>(v9511)
  t649 = extract<23:16>(v9511)
  t650 = extract<15:8>(v9511)
  t651 = extract<63:56>(v9732)
  t652 = extract<55:48>(v9732)
  t653 = extract<47:40>(v9732)
  t654 = extract<39:32>(v9732)
  t655 = extract<31:24>(v9732)
  t656 = extract<23:16>(v9732)
  t657 = extract<15:8>(v9732)
  t658 = extract<63:56>(v9978)
  t659 = extract<55:48>(v9978)
  t660 = extract<47:40>(v9978)
  t661 = extract<39:32>(v9978)
  t662 = extract<31:24>(v9978)
  t663 = extract<23:16>(v9978)
  t664 = extract<15:8>(v9978)
  t665 = extract<63:56>(v9986)
  t666 = extract<55:48>(v9986)
  t667 = extract<47:40>(v9986)
  t668 = extract<39:32>(v9986)
  t669 = extract<31:24>(v9986)
  t670 = extract<23:16>(v9986)
  t671 = extract<15:8>(v9986)
  t672 = extract<63:56>(v10018)
  t673 = extract<55:48>(v10018)
  t674 = extract<47:40>(v10018)
  t675 = extract<39:32>(v10018)
  t676 = extract<31:24>(v10018)
  t677 = extract<23:16>(v10018)
  t678 = extract<15:8>(v10018)
  t679 = extract<63:56>(v10016)
  t680 = extract<55:48>(v10016)
  t681 = extract<47:40>(v10016)
  t682 = extract<39:32>(v10016)
  t683 = extract<31:24>(v10016)
  t684 = extract<23:16>(v10016)
  t685 = extract<15:8>(v10016)
  t686 = extract<7:0>(v10164)
  t687 = (0x2 * extract<7:0>(v10164))
  t688 = (0x3 * extract<7:0>(v10164))
  t689 = (0x4 * extract<7:0>(v10164))
  t690 = (0x5 * extract<7:0>(v10164))
  t691 = (0x6 * extract<7:0>(v10164))
  t692 = (0x7 * extract<7:0>(v10164))
  t693 = (0x8 * extract<7:0>(v10164))
  t694 = (0x9 * extract<7:0>(v10164))
  t695 = (0xa * extract<7:0>(v10164))
  t696 = (0xb * extract<7:0>(v10164))
  t697 = (0xc * extract<7:0>(v10164))
  t698 = (0xd * extract<7:0>(v10164))
  t699 = (0xe * extract<7:0>(v10164))
  t700 = (0xf * extract<7:0>(v10164))
  t701 = (0x10 * extract<7:0>(v10164))
  t702 = (0x11 * extract<7:0>(v10164))
  t703 = (0x12 * extract<7:0>(v10164))
  t704 = (0x13 * extract<7:0>(v10164))
  t705 = (0x14 * extract<7:0>(v10164))
  t706 = (0x15 * extract<7:0>(v10164))
  t707 = (0x16 * extract<7:0>(v10164))
  t708 = (0x17 * extract<7:0>(v10164))
  t709 = (0x18 * extract<7:0>(v10164))
  t710 = (0x19 * extract<7:0>(v10164))
  t711 = (0x1a * extract<7:0>(v10164))
  t712 = (0x1b * extract<7:0>(v10164))
  t713 = (0x1c * extract<7:0>(v10164))
  t714 = (0x1d * extract<7:0>(v10164))
  t715 = (0x1e * extract<7:0>(v10164))
  t716 = (0x1f * extract<7:0>(v10164))
  t717 = (0x20 * extract<7:0>(v10164))
  t718 = (0x21 * extract<7:0>(v10164))
  t719 = (0x22 * extract<7:0>(v10164))
  t720 = (0x23 * extract<7:0>(v10164))
  t721 = (0x24 * extract<7:0>(v10164))
  t722 = (0x25 * extract<7:0>(v10164))
  t723 = (0x26 * extract<7:0>(v10164))
  t724 = (0x27 * extract<7:0>(v10164))
  t725 = (0x28 * extract<7:0>(v10164))
  t726 = (0x29 * extract<7:0>(v10164))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b8808: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414db69a: mov rbp, rsp
    rbp = v2770;

    // 0x1414db6a4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414db6af: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414db6b8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1414db6c4: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1414db6d0: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1414db6d8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1414db706: mov r11, rcx
    r11 = v2879;

    // 0x1414db71d: mov rax, rdx
    rax = v2844;

    // 0x1414db720: mov rbx, rdx
    rbx = v2844;

    // 0x1414db73d: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1414db74d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1414db755: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1414db764: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1414db773: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1414db782: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1414db791: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x1414db82d: mov rdx, rcx
    rdx = v3175;

    // 0x1414db84a: mov rax, rdx
    rax = v3183;

    // 0x1414db84d: mov rdi, rdx
    rdi = v3183;

    // 0x1414db86f: mov rcx, rsi
    rcx = v2952;

    // 0x1414db919: mov rdi, rdx
    rdi = v3441;

    // 0x1414db920: add r10, rax
    r10 = v3285;

    // 0x1414db92a: mov rax, r14
    rax = v3475;

    // 0x1414db93d: mov r8, rcx
    r8 = v3495;

    // 0x1414db979: mov r9, r15
    r9 = v3006;

    // 0x1414db97c: mov rax, r15
    rax = v3006;

    // 0x1414db97f: xor rax, rsi
    rax = t1;

    // 0x1414db982: imul rax, rsi
    rax = t2;

    // 0x1414db986: mov rcx, rax
    rcx = v3577;

    // 0x1414db989: shr rcx, 0x3c
    rcx = t3;

    // 0x1414db98d: mov rdx, rax
    rdx = v3577;

    // 0x1414db990: shr rdx, 0x20
    rdx = t4;

    // 0x1414db994: shr rdx, cl
    rdx = t5;

    // 0x1414db997: xor rdx, rax
    rdx = t6;

    // 0x1414db9a4: xor r15, rbx
    r15 = t7;

    // 0x1414db9a7: imul r15, rbx
    r15 = t8;

    // 0x1414db9ab: mov rcx, r15
    rcx = v3622;

    // 0x1414db9ae: shr rcx, 0x3c
    rcx = t9;

    // 0x1414db9b2: mov rax, r15
    rax = v3622;

    // 0x1414db9b5: shr rax, 0x20
    rax = t10;

    // 0x1414db9b9: shr rax, cl
    rax = t11;

    // 0x1414db9bc: imul rdx, rsi
    rdx = t12;

    // 0x1414db9c0: xor rax, r15
    rax = t13;

    // 0x1414db9c3: imul rax, rbx
    rax = t14;

    // 0x1414db9cf: xor rdx, rax
    rdx = t15;

    // 0x1414db9df: sete dil
    rdi = t16;

    // 0x1414db9f1: mov r15, r9
    r15 = v3566;

    // 0x1414db9fb: mov rsi, r9
    rsi = v3566;

    // 0x1414db9fe: xor rsi, rdx
    rsi = t17;

    // 0x1414dba01: imul rsi, rdx
    rsi = t18;

    // 0x1414dba05: mov rcx, rsi
    rcx = v3728;

    // 0x1414dba08: shr rcx, 0x3c
    rcx = t19;

    // 0x1414dba0c: mov rbx, rsi
    rbx = v3728;

    // 0x1414dba0f: shr rbx, 0x20
    rbx = t20;

    // 0x1414dba13: shr rbx, cl
    rbx = t21;

    // 0x1414dba16: xor rbx, rsi
    rbx = t22;

    // 0x1414dba19: imul rbx, rdx
    rbx = t23;

    // 0x1414dba1d: xor rbx, rax
    rbx = t24;

    // 0x1414dba2d: sete r9b
    r9 = t25;

    // 0x1414dba3f: mov rsi, r15
    rsi = v3706;

    // 0x1414dba42: xor rsi, rdx
    rsi = t26;

    // 0x1414dba45: imul rsi, rdx
    rsi = t27;

    // 0x1414dba49: mov rcx, rsi
    rcx = v3809;

    // 0x1414dba4c: shr rcx, 0x3c
    rcx = t28;

    // 0x1414dba50: mov rbx, rsi
    rbx = v3809;

    // 0x1414dba53: shr rbx, 0x20
    rbx = t29;

    // 0x1414dba57: shr rbx, cl
    rbx = t30;

    // 0x1414dba5a: xor rbx, rsi
    rbx = t31;

    // 0x1414dba5d: imul rbx, rdx
    rbx = t32;

    // 0x1414dba61: xor rbx, rax
    rbx = t33;

    // 0x1414dba64: mov r15d, r9d
    r15 = t34;

    // 0x1414dba67: and r15b, dil
    r15 = t35;

    // 0x1414dba7a: sete r9b
    r9 = t36;

    // 0x1414dba8c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1414dba90: mov rdx, r8
    rdx = v3894;

    // 0x1414dba93: xor rdx, rsi
    rdx = t37;

    // 0x1414dba96: imul rdx, rsi
    rdx = t38;

    // 0x1414dba9a: mov rcx, rdx
    rcx = v3905;

    // 0x1414dba9d: shr rcx, 0x3c
    rcx = t39;

    // 0x1414dbaa1: mov rbx, rdx
    rbx = v3905;

    // 0x1414dbaa4: shr rbx, 0x20
    rbx = t40;

    // 0x1414dbaa8: shr rbx, cl
    rbx = t41;

    // 0x1414dbaab: xor rbx, rdx
    rbx = t42;

    // 0x1414dbaae: imul rbx, rsi
    rbx = t43;

    // 0x1414dbabc: mov rsi, r8
    rsi = v3894;

    // 0x1414dbabf: xor rsi, rdi
    rsi = t44;

    // 0x1414dbac2: imul rsi, rdi
    rsi = t45;

    // 0x1414dbac6: mov rcx, rsi
    rcx = v3956;

    // 0x1414dbac9: shr rcx, 0x3c
    rcx = t46;

    // 0x1414dbacd: mov rax, rsi
    rax = v3956;

    // 0x1414dbad0: shr rax, 0x20
    rax = t47;

    // 0x1414dbad4: shr rax, cl
    rax = t48;

    // 0x1414dbad7: xor rax, rsi
    rax = t49;

    // 0x1414dbada: imul rax, rdi
    rax = t50;

    // 0x1414dbade: xor rax, rbx
    rax = t51;

    // 0x1414dbaeb: mov rsi, r8
    rsi = v3894;

    // 0x1414dbaee: xor rsi, rdi
    rsi = t52;

    // 0x1414dbaf1: imul rsi, rdi
    rsi = t53;

    // 0x1414dbaf5: mov rcx, rsi
    rcx = v4014;

    // 0x1414dbaf8: shr rcx, 0x3c
    rcx = t54;

    // 0x1414dbb03: mov r12, rsi
    r12 = v4014;

    // 0x1414dbb06: shr r12, 0x20
    r12 = t55;

    // 0x1414dbb0a: shr r12, cl
    r12 = t56;

    // 0x1414dbb17: xor rcx, rax
    rcx = t57;

    // 0x1414dbb1a: xor r12, rsi
    r12 = t58;

    // 0x1414dbb1d: imul r12, rdi
    r12 = t59;

    // 0x1414dbb21: xor r12, rbx
    r12 = t60;

    // 0x1414dbb2e: xor rdx, r12
    rdx = t61;

    // 0x1414dbb31: movzx eax, r15b
    rax = t62;

    // 0x1414dbb3b: and eax, r9d
    rax = t63;

    // 0x1414dbb40: or rdx, rcx
    rdx = t64;

    // 0x1414dbb43: sete sil
    rsi = t65;

    // 0x1414dbb54: xor r8, rdx
    r8 = t66;

    // 0x1414dbb57: imul r8, rdx
    r8 = t67;

    // 0x1414dbb5b: mov rcx, r8
    rcx = v4141;

    // 0x1414dbb5e: shr rcx, 0x3c
    rcx = t68;

    // 0x1414dbb62: mov r15, r8
    r15 = v4141;

    // 0x1414dbb65: shr r15, 0x20
    r15 = t69;

    // 0x1414dbb69: shr r15, cl
    r15 = t70;

    // 0x1414dbb6c: xor r15, r8
    r15 = t71;

    // 0x1414dbb6f: imul r15, rdx
    r15 = t72;

    // 0x1414dbb73: xor r15, rbx
    r15 = t73;

    // 0x1414dbb88: sete cl
    rcx = t74;

    // 0x1414dbb8f: mov edx, esi
    rdx = t75;

    // 0x1414dbb91: and edx, ecx
    rdx = t76;

    // 0x1414dbb93: or edx, eax
    rdx = t77;

    // 0x1414dbb98: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3666;

    // 0x1414dbb9c: sub r11, rcx
    r11 = v4232;

    // 0x1414dbbac: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3545;

    // 0x1414dbbb0: imul rsi, rdx
    rsi = t78;

    // 0x1414dbbb4: mov rdi, rdx
    rdi = v4225;

    // 0x1414dbbb7: add rax, rsi
    rax = t79;

    // 0x1414dbbba: mov r11, qword ptr [rbp - 0x60]
    r11 = v2952;

    // 0x1414dbbc1: add r10, rcx
    r10 = v4278;

    // 0x1414dbbc4: mov r15, qword ptr [rbp - 0x30]
    r15 = v2881;

    // 0x1414dbbcc: add r10, rax
    r10 = v4286;

    // 0x1414dbbfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v3339;

    // 0x1414dbc05: add rbx, rax
    rbx = v4321;

    // 0x1414dbc25: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3516;

    // 0x1414dbc39: mov r8, qword ptr [rbp - 0x10]
    r8 = v3441;

    // 0x1414dbc44: sub rcx, rax
    rcx = v4422;

    // 0x1414dbc58: imul rdx, rdi
    rdx = t80;

    // 0x1414dbc5c: add rsi, rdx
    rsi = t81;

    // 0x1414dbc62: add rbx, rax
    rbx = v4471;

    // 0x1414dbc69: add rbx, rsi
    rbx = v4479;

    // 0x1414dbc9a: add rdx, rax
    rdx = v4501;

    // 0x1414dbcbe: add r12, rdx
    r12 = v4539;

    // 0x1414dbcc1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x1414dbcd6: imul rax, rdi
    rax = t82;

    // 0x1414dbcda: sub rax, r12
    rax = t83;

    // 0x1414dbcdd: mov rdx, rax
    rdx = v4610;

    // 0x1414dbcea: add rax, rdx
    rax = t84;

    // 0x1414dbcf4: add r12, rax
    r12 = v4634;

    // 0x1414dbd31: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2967;

    // 0x1414dbd38: mov rsi, r9
    rsi = v4710;

    // 0x1414dbd3e: mov rcx, r9
    rcx = v4710;

    // 0x1414dbd4f: mov r14, r10
    r14 = v4737;

    // 0x1414dbd5d: mov r11, rdx
    r11 = v4750;

    // 0x1414dbd6b: add r11, r13
    r11 = v4763;

    // 0x1414dbd6e: mov rdi, r11
    rdi = v4767;

    // 0x1414dbd71: add r11, r14
    r11 = v4743;

    // 0x1414dbd81: add rax, rax
    rax = v4787;

    // 0x1414dbd8e: add r14, r11
    r14 = v4802;

    // 0x1414dbd91: mov r15, r14
    r15 = v4804;

    // 0x1414dbd94: sub r14, rax
    r14 = v4804;

    // 0x1414dbdde: mov rdx, r11
    rdx = v4777;

    // 0x1414dbde7: mov r9, rax
    r9 = v4900;

    // 0x1414dbe07: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4300;

    // 0x1414dbe29: mov rcx, r9
    rcx = v5002;

    // 0x1414dbe43: add r8, qword ptr [rbp - 0x18]
    r8 = v4663;

    // 0x1414dbe47: mov rax, qword ptr [rbp - 0x60]
    rax = v2952;

    // 0x1414dbe68: mov r13, qword ptr [rbp - 0x98]
    r13 = v2846;

    // 0x1414dbe7a: sub rcx, rdx
    rcx = v5115;

    // 0x1414dbe8a: add rdx, rax
    rdx = v5078;

    // 0x1414dbe9f: add rdi, rsi
    rdi = v5155;

    // 0x1414dbeac: mov r15, r10
    r15 = v4971;

    // 0x1414dbeaf: mov rdx, r10
    rdx = v4971;

    // 0x1414dbeb2: xor rdx, rax
    rdx = v5175;

    // 0x1414dbeb9: mov rcx, rdx
    rcx = v5188;

    // 0x1414dbec0: mov r11, rdx
    r11 = v5188;

    // 0x1414dbed4: mov r8, r10
    r8 = v4971;

    // 0x1414dbed7: xor r8, rsi
    r8 = v5217;

    // 0x1414dbede: mov rcx, r8
    rcx = v5228;

    // 0x1414dbee5: mov r10, r8
    r10 = v5228;

    // 0x1414dbf17: mov rsi, r15
    rsi = v5177;

    // 0x1414dbf1a: xor rsi, rax
    rsi = v5296;

    // 0x1414dbf21: mov rcx, rsi
    rcx = v5307;

    // 0x1414dbf28: mov r8, rsi
    r8 = v5307;

    // 0x1414dbf53: mov r8, r15
    r8 = v5177;

    // 0x1414dbf56: xor r8, rsi
    r8 = v5363;

    // 0x1414dbf5d: mov rcx, r8
    rcx = v5374;

    // 0x1414dbf64: mov r10, r8
    r10 = v5374;

    // 0x1414dbf99: mov rsi, r15
    rsi = v5177;

    // 0x1414dbf9c: xor rsi, rax
    rsi = v5446;

    // 0x1414dbfa3: mov rcx, rsi
    rcx = v5457;

    // 0x1414dbfaa: mov r8, rsi
    r8 = v5457;

    // 0x1414dbfde: mov r8, rcx
    r8 = v5525;

    // 0x1414dbfeb: mov r14, qword ptr [rbp - 0x58]
    r14 = v2935;

    // 0x1414dbfef: mov rsi, r14
    rsi = v5531;

    // 0x1414dbff2: xor rsi, rax
    rsi = t85;

    // 0x1414dbff5: imul rsi, rax
    rsi = t86;

    // 0x1414dbff9: mov rcx, rsi
    rcx = v5542;

    // 0x1414dbffc: shr rcx, 0x3c
    rcx = t87;

    // 0x1414dc000: mov r9, rsi
    r9 = v5542;

    // 0x1414dc003: shr r9, 0x20
    r9 = t88;

    // 0x1414dc007: shr r9, cl
    r9 = t89;

    // 0x1414dc01b: mov r10, r8
    r10 = v5584;

    // 0x1414dc025: xor r9, rsi
    r9 = t90;

    // 0x1414dc028: imul r9, rax
    r9 = t91;

    // 0x1414dc036: mov rdi, r14
    rdi = v5531;

    // 0x1414dc039: xor rdi, rsi
    rdi = t92;

    // 0x1414dc03c: imul rdi, rsi
    rdi = t93;

    // 0x1414dc040: mov rcx, rdi
    rcx = v5626;

    // 0x1414dc043: shr rcx, 0x3c
    rcx = t94;

    // 0x1414dc047: mov rax, rdi
    rax = v5626;

    // 0x1414dc04a: shr rax, 0x20
    rax = t95;

    // 0x1414dc04e: shr rax, cl
    rax = t96;

    // 0x1414dc051: xor rax, rdi
    rax = t97;

    // 0x1414dc054: imul rax, rsi
    rax = t98;

    // 0x1414dc058: xor rax, r9
    rax = t99;

    // 0x1414dc065: mov rdi, r14
    rdi = v5531;

    // 0x1414dc068: xor rdi, rsi
    rdi = t100;

    // 0x1414dc06b: imul rdi, rsi
    rdi = t101;

    // 0x1414dc06f: mov rcx, rdi
    rcx = v5684;

    // 0x1414dc072: shr rcx, 0x3c
    rcx = t102;

    // 0x1414dc076: mov r8, rdi
    r8 = v5684;

    // 0x1414dc079: shr r8, 0x20
    r8 = t103;

    // 0x1414dc07d: shr r8, cl
    r8 = t104;

    // 0x1414dc08a: xor rcx, rax
    rcx = t105;

    // 0x1414dc08d: xor r8, rdi
    r8 = t106;

    // 0x1414dc090: imul r8, rsi
    r8 = t107;

    // 0x1414dc094: xor r8, r9
    r8 = t108;

    // 0x1414dc0a1: xor rax, r8
    rax = t109;

    // 0x1414dc0a4: or rax, rcx
    rax = t110;

    // 0x1414dc0b1: mov rdi, r14
    rdi = v5531;

    // 0x1414dc0b4: xor rdi, rsi
    rdi = t111;

    // 0x1414dc0b7: imul rdi, rsi
    rdi = t112;

    // 0x1414dc0bb: mov rcx, rdi
    rcx = v5767;

    // 0x1414dc0be: shr rcx, 0x3c
    rcx = t113;

    // 0x1414dc0c2: mov r8, rdi
    r8 = v5767;

    // 0x1414dc0c5: shr r8, 0x20
    r8 = t114;

    // 0x1414dc0c9: shr r8, cl
    r8 = t115;

    // 0x1414dc0cc: xor r8, rdi
    r8 = t116;

    // 0x1414dc0cf: imul r8, rsi
    r8 = t117;

    // 0x1414dc0d3: xor r8, r9
    r8 = t118;

    // 0x1414dc0e0: xor rcx, r8
    rcx = t119;

    // 0x1414dc0e7: mov r8, qword ptr [rbp - 0x20]
    r8 = v3339;

    // 0x1414dc0fb: sub rdi, rdx
    rdi = v5838;

    // 0x1414dc109: or rcx, rax
    rcx = t120;

    // 0x1414dc111: sete al
    rax = t121;

    // 0x1414dc117: mov r10, rax
    r10 = v5876;

    // 0x1414dc128: mov rsi, r14
    rsi = v5531;

    // 0x1414dc12b: xor rsi, rax
    rsi = t122;

    // 0x1414dc12e: imul rsi, rax
    rsi = t123;

    // 0x1414dc132: mov rcx, rsi
    rcx = v5907;

    // 0x1414dc135: shr rcx, 0x3c
    rcx = t124;

    // 0x1414dc139: mov r8, rsi
    r8 = v5907;

    // 0x1414dc13c: shr r8, 0x20
    r8 = t125;

    // 0x1414dc140: shr r8, cl
    r8 = t126;

    // 0x1414dc143: xor r8, rsi
    r8 = t127;

    // 0x1414dc146: imul r8, rax
    r8 = t128;

    // 0x1414dc14a: xor r8, r9
    r8 = t129;

    // 0x1414dc154: add rdi, rdx
    rdi = v5823;

    // 0x1414dc157: mov rax, r8
    rax = v5947;

    // 0x1414dc15a: sub rax, rdi
    rax = v5973;

    // 0x1414dc167: add rsi, rax
    rsi = t130;

    // 0x1414dc174: mov r8, r14
    r8 = v5531;

    // 0x1414dc177: xor r8, rdx
    r8 = t131;

    // 0x1414dc17a: imul r8, rdx
    r8 = t132;

    // 0x1414dc17e: mov rcx, r8
    rcx = v6004;

    // 0x1414dc181: shr rcx, 0x3c
    rcx = t133;

    // 0x1414dc185: mov rax, r8
    rax = v6004;

    // 0x1414dc188: shr rax, 0x20
    rax = t134;

    // 0x1414dc18c: shr rax, cl
    rax = t135;

    // 0x1414dc193: add rsi, rdi
    rsi = v5965;

    // 0x1414dc196: xor rax, r8
    rax = t136;

    // 0x1414dc199: imul rax, rdx
    rax = t137;

    // 0x1414dc1a7: mov r8, r14
    r8 = v5531;

    // 0x1414dc1aa: xor r8, rdx
    r8 = t138;

    // 0x1414dc1ad: imul r8, rdx
    r8 = t139;

    // 0x1414dc1b1: mov rcx, r8
    rcx = v6067;

    // 0x1414dc1b4: shr rcx, 0x3c
    rcx = t140;

    // 0x1414dc1b8: mov rdi, r8
    rdi = v6067;

    // 0x1414dc1bb: shr rdi, 0x20
    rdi = t141;

    // 0x1414dc1bf: shr rdi, cl
    rdi = t142;

    // 0x1414dc1c2: xor rdi, r8
    rdi = t143;

    // 0x1414dc1c5: imul rdi, rdx
    rdi = t144;

    // 0x1414dc1c9: xor rax, rdi
    rax = t145;

    // 0x1414dc1d6: mov r8, r14
    r8 = v5531;

    // 0x1414dc1d9: xor r8, rdx
    r8 = t146;

    // 0x1414dc1dc: imul r8, rdx
    r8 = t147;

    // 0x1414dc1e0: mov rcx, r8
    rcx = v6125;

    // 0x1414dc1e3: shr rcx, 0x3c
    rcx = t148;

    // 0x1414dc1e7: mov r9, r8
    r9 = v6125;

    // 0x1414dc1ea: shr r9, 0x20
    r9 = t149;

    // 0x1414dc1ee: shr r9, cl
    r9 = t150;

    // 0x1414dc1fb: xor rcx, rax
    rcx = t151;

    // 0x1414dc1fe: xor r9, r8
    r9 = t152;

    // 0x1414dc201: imul r9, rdx
    r9 = t153;

    // 0x1414dc205: xor r9, rdi
    r9 = t154;

    // 0x1414dc212: xor rax, r9
    rax = t155;

    // 0x1414dc215: or rax, rcx
    rax = t156;

    // 0x1414dc222: mov r8, r14
    r8 = v5531;

    // 0x1414dc225: xor r8, rdx
    r8 = t157;

    // 0x1414dc228: imul r8, rdx
    r8 = t158;

    // 0x1414dc22c: mov rcx, r8
    rcx = v6208;

    // 0x1414dc22f: shr rcx, 0x3c
    rcx = t159;

    // 0x1414dc233: mov r9, r8
    r9 = v6208;

    // 0x1414dc236: shr r9, 0x20
    r9 = t160;

    // 0x1414dc23a: shr r9, cl
    r9 = t161;

    // 0x1414dc23d: xor r9, r8
    r9 = t162;

    // 0x1414dc240: imul r9, rdx
    r9 = t163;

    // 0x1414dc244: xor r9, rdi
    r9 = t164;

    // 0x1414dc251: xor rcx, r9
    rcx = t165;

    // 0x1414dc25d: mov r9, qword ptr [rbp - 0x10]
    r9 = v3441;

    // 0x1414dc271: sub rdx, rsi
    rdx = v6288;

    // 0x1414dc280: or rcx, rax
    rcx = t166;

    // 0x1414dc288: sete al
    rax = t167;

    // 0x1414dc28e: mov r12, rax
    r12 = v6326;

    // 0x1414dc29b: mov r8, r14
    r8 = v5531;

    // 0x1414dc29e: xor r8, rax
    r8 = t168;

    // 0x1414dc2a1: imul r8, rax
    r8 = t169;

    // 0x1414dc2a5: mov rcx, r8
    rcx = v6346;

    // 0x1414dc2a8: shr rcx, 0x3c
    rcx = t170;

    // 0x1414dc2ac: mov r9, r8
    r9 = v6346;

    // 0x1414dc2af: shr r9, 0x20
    r9 = t171;

    // 0x1414dc2b3: shr r9, cl
    r9 = t172;

    // 0x1414dc2b6: xor r9, r8
    r9 = t173;

    // 0x1414dc2b9: imul r9, rax
    r9 = t174;

    // 0x1414dc2bd: xor r9, rdi
    r9 = t175;

    // 0x1414dc2c0: sub r9, rsi
    r9 = v6386;

    // 0x1414dc2c3: sub r9, rdx
    r9 = v6393;

    // 0x1414dc2d0: add rdi, r9
    rdi = t176;

    // 0x1414dc2dd: mov rbx, r11
    rbx = v5523;

    // 0x1414dc2e0: mov r9, r11
    r9 = v5523;

    // 0x1414dc2e3: xor r9, rax
    r9 = v6419;

    // 0x1414dc2ea: mov rcx, r9
    rcx = v6432;

    // 0x1414dc2f1: mov r8, r9
    r8 = v6432;

    // 0x1414dc308: xor r11, r10
    r11 = v6468;

    // 0x1414dc30f: mov rcx, r11
    rcx = v6477;

    // 0x1414dc316: mov r9, r11
    r9 = v6477;

    // 0x1414dc338: mov r10, rbx
    r10 = v6421;

    // 0x1414dc342: xor r10, rax
    r10 = v6528;

    // 0x1414dc349: mov rcx, r10
    rcx = v6550;

    // 0x1414dc350: mov r11, r10
    r11 = v6550;

    // 0x1414dc38b: mov r10, rbx
    r10 = v6421;

    // 0x1414dc38e: xor r10, r9
    r10 = v6622;

    // 0x1414dc395: mov rcx, r10
    rcx = v6633;

    // 0x1414dc39c: mov r11, r10
    r11 = v6633;

    // 0x1414dc3bd: mov r11, r12
    r11 = v6333;

    // 0x1414dc3c4: mov r10, qword ptr [rbp - 0x30]
    r10 = v2881;

    // 0x1414dc3d2: add r9, rdi
    r9 = v6691;

    // 0x1414dc3df: sub rcx, r9
    rcx = v6716;

    // 0x1414dc3f8: or eax, dword ptr [rbp - 0x50]
    rax = t77;

    // 0x1414dc3fe: mov r10, rax
    r10 = v6761;

    // 0x1414dc401: add r9, rcx
    r9 = v6739;

    // 0x1414dc40e: sub rax, r9
    rax = v6778;

    // 0x1414dc411: add rsi, qword ptr [rbp - 0xd0]
    rsi = v2792;

    // 0x1414dc418: add rsi, rdx
    rsi = v6788;

    // 0x1414dc41b: add rsi, rdi
    rsi = v6796;

    // 0x1414dc41e: add rsi, rcx
    rsi = v6804;

    // 0x1414dc42e: mov rdi, rcx
    rdi = v6822;

    // 0x1414dc43a: mov rsi, r15
    rsi = v5177;

    // 0x1414dc443: mov r14, r13
    r14 = v5106;

    // 0x1414dc44c: mov rdx, r15
    rdx = v5177;

    // 0x1414dc44f: mov rbx, r15
    rbx = v5177;

    // 0x1414dc460: mov r13, r10
    r13 = v6768;

    // 0x1414dc463: add rdi, rax
    rdi = v6830;

    // 0x1414dc46a: sub rdx, rsi
    rdx = v6892;

    // 0x1414dc472: add rdx, rsi
    rdx = v6851;

    // 0x1414dc482: mov r10, r14
    r10 = v6860;

    // 0x1414dc485: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2952;

    // 0x1414dc489: sub rsi, rdx
    rsi = v6955;

    // 0x1414dc48f: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1414dc493: mov rcx, r8
    rcx = v6973;

    // 0x1414dc496: sub rcx, rdx
    rcx = v6975;

    // 0x1414dc499: mov r12, rcx
    r12 = v6977;

    // 0x1414dc49c: mov r9, qword ptr [rbp - 0x20]
    r9 = v5876;

    // 0x1414dc4a4: sub rsi, r12
    rsi = v6965;

    // 0x1414dc4b4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6298;

    // 0x1414dc4c0: sub rcx, rax
    rcx = v6977;

    // 0x1414dc4c3: add rax, rdx
    rax = v6936;

    // 0x1414dc4c6: add r12, rdx
    r12 = v6936;

    // 0x1414dc4c9: add r12, rdi
    r12 = v7013;

    // 0x1414dc4d0: mov r15, r11
    r15 = v6689;

    // 0x1414dc4d7: add rax, rcx
    rax = v7051;

    // 0x1414dc4da: add r12, rcx
    r12 = v7051;

    // 0x1414dc4dd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4200;

    // 0x1414dc4e1: and dil, byte ptr [rbp - 0x70]
    rdi = t177;

    // 0x1414dc4e5: mov r11, r10
    r11 = v6953;

    // 0x1414dc4f1: mov rdx, rbx
    rdx = v6879;

    // 0x1414dc4f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3785;

    // 0x1414dc4fb: and sil, byte ptr [rbp - 0x44]
    rsi = t178;

    // 0x1414dc4ff: and sil, byte ptr [rbp - 0x80]
    rsi = t179;

    // 0x1414dc503: lea ecx, [rsi + rdi]
    rcx = t180;

    // 0x1414dc506: and dil, sil
    rdi = t181;

    // 0x1414dc509: mov ebx, ecx
    rbx = t180;

    // 0x1414dc50b: sub bl, dil
    rbx = t182;

    // 0x1414dc50e: sub rdx, r12
    rdx = v7114;

    // 0x1414dc516: add rax, rdx
    rax = v7165;

    // 0x1414dc51f: seta sil
    rsi = t183;

    // 0x1414dc525: sbb sil, 0
    rsi = t184;

    // 0x1414dc529: shl sil, 5
    rsi = t185;

    // 0x1414dc52d: and bl, 0x1f
    rbx = t186;

    // 0x1414dc530: or bl, sil
    rbx = t187;

    // 0x1414dc53a: mov rcx, r8
    rcx = v6973;

    // 0x1414dc53d: and rcx, rsi
    rcx = t188;

    // 0x1414dc540: movzx esi, bl
    rsi = t189;

    // 0x1414dc543: or rsi, rcx
    rsi = t190;

    // 0x1414dc550: imul rcx, rsi
    rcx = t191;

    // 0x1414dc554: sub r12, rdx
    r12 = v7177;

    // 0x1414dc557: add r12, rcx
    r12 = v7256;

    // 0x1414dc55e: add r12, rax
    r12 = v7169;

    // 0x1414dc565: mov r10, qword ptr [rbp - 0x88]
    r10 = v2818;

    // 0x1414dc56c: mov rax, r10
    rax = v7299;

    // 0x1414dc56f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2993;

    // 0x1414dc576: sub rax, rsi
    rax = t192;

    // 0x1414dc579: mov rcx, r9
    rcx = v6987;

    // 0x1414dc58d: add rsi, rcx
    rsi = v7303;

    // 0x1414dc590: sub rdx, rsi
    rdx = t193;

    // 0x1414dc59d: add rdi, rdx
    rdi = t194;

    // 0x1414dc5a4: add rcx, rdi
    rcx = v7354;

    // 0x1414dc5a7: sub rax, rcx
    rax = v7305;

    // 0x1414dc5aa: add rdi, rsi
    rdi = v7328;

    // 0x1414dc5ad: mov r14, rdi
    r14 = v7374;

    // 0x1414dc5b0: mov rcx, rax
    rcx = v7366;

    // 0x1414dc5bd: mov ebx, r10d
    rbx = t195;

    // 0x1414dc5c0: and ebx, r15d
    rbx = t196;

    // 0x1414dc5c3: mov edx, r10d
    rdx = t197;

    // 0x1414dc5c6: and edx, 0x2a35908
    rdx = t198;

    // 0x1414dc5cc: add edx, edx
    rdx = t199;

    // 0x1414dc5ce: lea r9d, [r10 + 0xaa35908]
    r9 = t200;

    // 0x1414dc5d5: and r9d, r15d
    r9 = t201;

    // 0x1414dc5d8: neg edx
    rdx = t202;

    // 0x1414dc5da: lea r11d, [r10 + rdx]
    r11 = t203;

    // 0x1414dc5de: add r11d, 0xaa35908
    r11 = t204;

    // 0x1414dc5e5: and r11d, r15d
    r11 = t205;

    // 0x1414dc5e8: mov rdx, r10
    rdx = v7299;

    // 0x1414dc5eb: shr rdx, 0x1c
    rdx = t206;

    // 0x1414dc5ef: mov esi, edx
    rsi = t207;

    // 0x1414dc5f1: and esi, r15d
    rsi = t208;

    // 0x1414dc5f4: mov r8, r10
    r8 = v7299;

    // 0x1414dc5f7: shr r8, 0x1b
    r8 = t209;

    // 0x1414dc5fb: and r8d, 0x6801905
    r8 = t210;

    // 0x1414dc607: seta dil
    rdi = t211;

    // 0x1414dc60e: adc edx, 0x3400c82
    rdx = t212;

    // 0x1414dc614: mov r9d, edx
    r9 = t212;

    // 0x1414dc617: sub r9d, r8d
    r9 = t213;

    // 0x1414dc61a: sub r9d, edi
    r9 = t214;

    // 0x1414dc61d: mov ebx, r9d
    rbx = t214;

    // 0x1414dc620: shl r9, 0x1c
    r9 = t215;

    // 0x1414dc624: or r11, r9
    r11 = t216;

    // 0x1414dc627: and ebx, r15d
    rbx = t217;

    // 0x1414dc62a: mov r9, r10
    r9 = v7299;

    // 0x1414dc62d: shr r9, 0x38
    r9 = t218;

    // 0x1414dc631: shr r10, 0x37
    r10 = t219;

    // 0x1414dc635: and r10b, 0xfe
    r10 = t220;

    // 0x1414dc639: and edx, r15d
    rdx = t221;

    // 0x1414dc63c: add r8d, edi
    r8 = t222;

    // 0x1414dc63f: neg r8d
    r8 = t223;

    // 0x1414dc649: sete r8b
    r8 = t224;

    // 0x1414dc64d: and dil, r8b
    rdi = t225;

    // 0x1414dc652: seta bl
    rbx = t226;

    // 0x1414dc655: or bl, dil
    rbx = t227;

    // 0x1414dc658: or bl, r10b
    rbx = t228;

    // 0x1414dc65d: adc r9b, 0
    r9 = t229;

    // 0x1414dc661: sub r9b, bl
    r9 = t230;

    // 0x1414dc664: add r9b, 0x7f
    r9 = t231;

    // 0x1414dc668: movzx edx, r9b
    rdx = t232;

    // 0x1414dc66c: shl rdx, 0x38
    rdx = t233;

    // 0x1414dc67a: and r11, rsi
    r11 = t234;

    // 0x1414dc67d: or r11, rdx
    r11 = t235;

    // 0x1414dc687: mov rdx, r11
    rdx = v7719;

    // 0x1414dc68a: sub rdx, r14
    rdx = t236;

    // 0x1414dc68d: sub rdx, rcx
    rdx = v7739;

    // 0x1414dc690: sub rax, rcx
    rax = v7366;

    // 0x1414dc693: add r14, rcx
    r14 = v7382;

    // 0x1414dc69b: sub rax, rdx
    rax = v7755;

    // 0x1414dc69e: add r14, rdx
    r14 = v7763;

    // 0x1414dc6a9: add r14, rax
    r14 = v7783;

    // 0x1414dc6b0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5177;

    // 0x1414dc6ba: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2831;

    // 0x1414dc6c1: or eax, ecx
    rax = t237;

    // 0x1414dc6c3: lea esi, [rcx + r13]
    rsi = t238;

    // 0x1414dc6cd: mov r8, rcx
    r8 = v7829;

    // 0x1414dc6d0: mov r10d, esi
    r10 = t238;

    // 0x1414dc6e4: and esi, edx
    rsi = t239;

    // 0x1414dc6e9: mov rax, r13
    rax = v7825;

    // 0x1414dc6f6: mov r9, r8
    r9 = v7849;

    // 0x1414dc6f9: mov rbx, r8
    rbx = v7849;

    // 0x1414dc6fc: shr r9, 0x17
    r9 = t240;

    // 0x1414dc700: lea r8d, [rax + r9]
    r8 = t241;

    // 0x1414dc704: or eax, r9d
    rax = t242;

    // 0x1414dc70c: seta r15b
    r15 = t243;

    // 0x1414dc715: seta dil
    rdi = t244;

    // 0x1414dc719: add r8d, r15d
    r8 = t245;

    // 0x1414dc71c: mov ecx, r8d
    rcx = t245;

    // 0x1414dc71f: and ecx, edx
    rcx = t246;

    // 0x1414dc721: sub r8d, eax
    r8 = t247;

    // 0x1414dc724: sub r8d, edi
    r8 = t248;

    // 0x1414dc727: and edx, r8d
    rdx = t249;

    // 0x1414dc72a: shl r8, 0x17
    r8 = t250;

    // 0x1414dc72e: or r10, r8
    r10 = v8017;

    // 0x1414dc731: mov rsi, rbx
    rsi = v7918;

    // 0x1414dc734: mov r12, rbx
    r12 = v7918;

    // 0x1414dc737: shr rsi, 0x2e
    rsi = t251;

    // 0x1414dc73b: mov r8, r13
    r8 = v7825;

    // 0x1414dc745: or ebx, esi
    rbx = t252;

    // 0x1414dc74d: seta r14b
    r14 = t253;

    // 0x1414dc751: add r9d, r15d
    r9 = t254;

    // 0x1414dc75e: sete r11b
    r11 = t255;

    // 0x1414dc762: and r11d, r15d
    r11 = t256;

    // 0x1414dc765: or r11d, r14d
    r11 = t257;

    // 0x1414dc76d: seta r9b
    r9 = t258;

    // 0x1414dc771: add eax, edi
    rax = t259;

    // 0x1414dc773: neg eax
    rax = t260;

    // 0x1414dc77c: sete cl
    rcx = t261;

    // 0x1414dc77f: and ecx, edi
    rcx = t262;

    // 0x1414dc781: or ecx, r9d
    rcx = t263;

    // 0x1414dc784: add ecx, ebx
    rcx = t264;

    // 0x1414dc786: add r8d, esi
    r8 = t265;

    // 0x1414dc789: add r8d, r11d
    r8 = t266;

    // 0x1414dc78c: sub r8d, ecx
    r8 = t267;

    // 0x1414dc799: and r14, r10
    r14 = t268;

    // 0x1414dc79c: shl r8, 0x2e
    r8 = t269;

    // 0x1414dc7a0: or r14, r8
    r14 = t270;

    // 0x1414dc7ac: or rdx, qword ptr [rbp - 0x38]
    rdx = v6689;

    // 0x1414dc7b4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3309;

    // 0x1414dc7bb: or rcx, qword ptr [rbp - 0x18]
    rcx = v8274;

    // 0x1414dc7bf: or rcx, qword ptr [rbp - 0x20]
    rcx = v8276;

    // 0x1414dc7c3: or rcx, rdx
    rcx = v8283;

    // 0x1414dc7c6: mov r11, r12
    r11 = v8033;

    // 0x1414dc7c9: sub r12, r14
    r12 = t271;

    // 0x1414dc7cc: imul rcx, r12
    rcx = v8299;

    // 0x1414dc7d0: mov rsi, rcx
    rsi = v8307;

    // 0x1414dc7e4: sub rcx, r14
    rcx = t272;

    // 0x1414dc7e7: sub rcx, rsi
    rcx = t273;

    // 0x1414dc7f4: add rdx, rcx
    rdx = t274;

    // 0x1414dc7f7: sub r12, rsi
    r12 = t275;

    // 0x1414dc7fa: lea rcx, [rsi + r14]
    rcx = t276;

    // 0x1414dc803: add rcx, rdx
    rcx = v8356;

    // 0x1414dc806: sub r12, rdx
    r12 = v8348;

    // 0x1414dc809: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6903;

    // 0x1414dc811: add r12, rcx
    r12 = v8362;

    // 0x1414dc81a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2935;

    // 0x1414dc81e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x1414dc822: sub rcx, rdx
    rcx = t277;

    // 0x1414dc82b: or rax, rsi
    rax = v8413;

    // 0x1414dc835: imul rcx, rax
    rcx = v8403;

    // 0x1414dc839: add rcx, rdx
    rcx = t278;

    // 0x1414dc84a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2844;

    // 0x1414dc866: add rdx, rcx
    rdx = v8463;

    // 0x1414dc872: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5177;

    // 0x1414dc87e: mov edx, dword ptr [rbp - 0x9c]
    rdx = t238;

    // 0x1414dc884: and edx, edi
    rdx = t279;

    // 0x1414dc886: mov r13, qword ptr [rbp - 0x68]
    r13 = v7853;

    // 0x1414dc88d: mov r15, r9
    r15 = v8504;

    // 0x1414dc89a: mov rcx, r11
    rcx = v8297;

    // 0x1414dc89d: shr rcx, 0x1e
    rcx = t280;

    // 0x1414dc8a1: lea r11d, [r15 + rcx]
    r11 = t281;

    // 0x1414dc8a5: or r15d, ecx
    r15 = t282;

    // 0x1414dc8ac: mov eax, edx
    rax = t279;

    // 0x1414dc8ae: seta sil
    rsi = t283;

    // 0x1414dc8b7: seta dl
    rdx = t284;

    // 0x1414dc8ba: add r11d, esi
    r11 = t285;

    // 0x1414dc8bd: mov ebx, r11d
    rbx = t285;

    // 0x1414dc8c0: and ebx, edi
    rbx = t286;

    // 0x1414dc8c2: sub r11d, r15d
    r11 = t287;

    // 0x1414dc8c5: sub r11d, edx
    r11 = t288;

    // 0x1414dc8c8: and edi, r11d
    rdi = t289;

    // 0x1414dc8cb: shl r11, 0x1e
    r11 = t290;

    // 0x1414dc8cf: or r13, r11
    r13 = v8653;

    // 0x1414dc8d2: mov r11, r9
    r11 = v8504;

    // 0x1414dc8d9: mov rax, qword ptr [rbp - 0xc8]
    rax = v2831;

    // 0x1414dc8e0: shr rax, 0x3c
    rax = t291;

    // 0x1414dc8e7: or r8b, al
    r8 = t292;

    // 0x1414dc8ed: seta r10b
    r10 = t293;

    // 0x1414dc8f1: add ecx, esi
    rcx = t294;

    // 0x1414dc8f9: sete cl
    rcx = t295;

    // 0x1414dc8fc: and sil, cl
    rsi = t296;

    // 0x1414dc8ff: or sil, r10b
    rsi = t297;

    // 0x1414dc904: seta cl
    rcx = t298;

    // 0x1414dc907: add r15d, edx
    r15 = t299;

    // 0x1414dc90a: neg r15d
    r15 = t300;

    // 0x1414dc914: sete bl
    rbx = t301;

    // 0x1414dc917: add r11b, al
    r11 = t292;

    // 0x1414dc91a: add r11b, sil
    r11 = t302;

    // 0x1414dc91d: and dl, bl
    rdx = t303;

    // 0x1414dc91f: or dl, cl
    rdx = t304;

    // 0x1414dc921: add dl, r8b
    rdx = t305;

    // 0x1414dc924: sub r11b, dl
    r11 = t306;

    // 0x1414dc931: and rax, r13
    rax = t307;

    // 0x1414dc934: movzx ecx, r11b
    rcx = t308;

    // 0x1414dc938: shl rcx, 0x3c
    rcx = t309;

    // 0x1414dc93c: or rax, rcx
    rax = t310;

    // 0x1414dc93f: sub r14, rax
    r14 = t311;

    // 0x1414dc947: add r14, rax
    r14 = v8839;

    // 0x1414dc94a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6689;

    // 0x1414dc94e: or rsi, qword ptr [rbp - 0x18]
    rsi = v6298;

    // 0x1414dc952: or rsi, qword ptr [rbp - 0x20]
    rsi = v5876;

    // 0x1414dc956: mov r15, qword ptr [rbp - 0x110]
    r15 = v2954;

    // 0x1414dc95d: sub r15, r14
    r15 = t312;

    // 0x1414dc96e: mov r10, r9
    r10 = v8504;

    // 0x1414dc9bb: or r9, rdi
    r9 = v9014;

    // 0x1414dc9d7: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2673;

    // 0x1414dc9de: mov r10, qword ptr [rbp - 0x30]
    r10 = v6905;

    // 0x1414dc9e5: mov r8, qword ptr [rbp - 0x80]
    r8 = v7280;

    // 0x1414dc9ed: mov r8, qword ptr [rbp - 0x78]
    r8 = v7806;

    // 0x1414dc9f9: mov r8, qword ptr [rbp - 0x58]
    r8 = v8442;

    // 0x1414dca04: mov r8, qword ptr [rbp - 0x40]
    r8 = v8483;

    // 0x1414dca0f: mov r12, rdi
    r12 = v9076;

    // 0x1414dca3b: sub r9, r14
    r9 = t313;

    // 0x1414dca3e: add r9, rax
    r9 = v9223;

    // 0x1414dca41: lea rax, [r14 + rsi]
    rax = v8858;

    // 0x1414dca45: sub r9, rsi
    r9 = v9231;

    // 0x1414dca48: mov rcx, r15
    rcx = v8884;

    // 0x1414dca4b: sub rcx, rsi
    rcx = v9249;

    // 0x1414dca4e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6726;

    // 0x1414dca56: add rax, r9
    rax = v9239;

    // 0x1414dca59: sub rcx, r9
    rcx = v9251;

    // 0x1414dca5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v6903;

    // 0x1414dca64: add rcx, rax
    rcx = v9265;

    // 0x1414dca6e: mov rax, qword ptr [rbp - 0x118]
    rax = v3411;

    // 0x1414dca75: or rax, qword ptr [rbp - 0x70]
    rax = v9306;

    // 0x1414dca79: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2967;

    // 0x1414dca80: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5050;

    // 0x1414dca8a: imul rcx, rax
    rcx = v9319;

    // 0x1414dca9b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2846;

    // 0x1414dcaa5: sub rax, rcx
    rax = v9343;

    // 0x1414dcaa8: mov rsi, rcx
    rsi = v9331;

    // 0x1414dcab8: mov eax, dword ptr [rbp - 0xa0]
    rax = t62;

    // 0x1414dcabe: and al, byte ptr [rbp - 0x44]
    rax = t314;

    // 0x1414dcac1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3183;

    // 0x1414dcad2: movzx eax, al
    rax = t315;

    // 0x1414dcad5: or rax, rdx
    rax = t316;

    // 0x1414dcae2: imul rdx, rax
    rdx = t317;

    // 0x1414dcaea: sub rdx, rsi
    rdx = v9403;

    // 0x1414dcaed: add rsi, rcx
    rsi = v9407;

    // 0x1414dcaf0: sub rdx, rcx
    rdx = v9411;

    // 0x1414dcaf7: add rdx, rsi
    rdx = v9419;

    // 0x1414dcb02: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3566;

    // 0x1414dcb09: mov rax, qword ptr [rbp - 0x128]
    rax = v2980;

    // 0x1414dcb10: sub rax, rsi
    rax = t318;

    // 0x1414dcb13: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8420;

    // 0x1414dcb1a: imul rax, rdx
    rax = v9462;

    // 0x1414dcb1e: add rax, rsi
    rax = t319;

    // 0x1414dcb29: mov rax, qword ptr [rbp - 0xb8]
    rax = v2993;

    // 0x1414dcb30: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7719;

    // 0x1414dcb37: sub rax, rcx
    rax = t320;

    // 0x1414dcb3a: imul rax, rdx
    rax = v9499;

    // 0x1414dcb3e: add rax, rcx
    rax = t321;

    // 0x1414dcb56: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6421;

    // 0x1414dcb5d: sub rsi, rdi
    rsi = v9458;

    // 0x1414dcb60: mov rcx, rsi
    rcx = v9541;

    // 0x1414dcb63: mov r8, qword ptr [rbp - 0x20]
    r8 = v5876;

    // 0x1414dcb6b: sub rax, rdi
    rax = v9532;

    // 0x1414dcb6e: sub rax, rcx
    rax = v9557;

    // 0x1414dcb7e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6298;

    // 0x1414dcb86: add rdx, rcx
    rdx = v9553;

    // 0x1414dcb89: mov rcx, rsi
    rcx = v9541;

    // 0x1414dcb8c: sub rcx, rdx
    rcx = v9597;

    // 0x1414dcb8f: mov rax, rcx
    rax = v9599;

    // 0x1414dcb92: mov r11, qword ptr [rbp - 0x38]
    r11 = v6689;

    // 0x1414dcb9a: add rdx, rax
    rdx = v9611;

    // 0x1414dcb9d: sub rcx, rax
    rcx = v9599;

    // 0x1414dcba0: mov rax, rdi
    rax = v9539;

    // 0x1414dcba3: add rax, rdx
    rax = v9615;

    // 0x1414dcbad: add rax, rdx
    rax = v9649;

    // 0x1414dcbb0: mov rsi, rax
    rsi = v9653;

    // 0x1414dcbb3: mov rax, rcx
    rax = v9623;

    // 0x1414dcbb6: sub rax, rdx
    rax = v9663;

    // 0x1414dcbbd: add rax, rsi
    rax = v9661;

    // 0x1414dcbd2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5947;

    // 0x1414dcbd9: sub rax, rcx
    rax = t322;

    // 0x1414dcbdc: add rcx, qword ptr [rbp - 0xd0]
    rcx = t323;

    // 0x1414dcbe3: mov rdx, rcx
    rdx = v9708;

    // 0x1414dcbf0: add rcx, rdx
    rcx = t324;

    // 0x1414dcbf7: add rcx, rax
    rcx = v9720;

    // 0x1414dcc02: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5584;

    // 0x1414dcc09: or rcx, qword ptr [rbp - 0x28]
    rcx = v5848;

    // 0x1414dcc3a: lea rcx, [r9 + rsi]
    rcx = v9780;

    // 0x1414dcc42: sub r9, rcx
    r9 = v9776;

    // 0x1414dcc4f: add rdx, r9
    rdx = v9796;

    // 0x1414dcc56: sub r9, rdx
    r9 = v9788;

    // 0x1414dcc63: add rdi, r9
    rdi = v9818;

    // 0x1414dcc6a: sub r9, rdi
    r9 = v9810;

    // 0x1414dcc77: add r8, r9
    r8 = v9840;

    // 0x1414dcc7e: sub r9, r8
    r9 = v9832;

    // 0x1414dcc81: add r9, rsi
    r9 = v9780;

    // 0x1414dcc88: add rax, qword ptr [rbp - 0x60]
    rax = v2952;

    // 0x1414dcc8c: add rax, rcx
    rax = v9874;

    // 0x1414dcc8f: add rax, rdx
    rax = v9882;

    // 0x1414dcc92: add rax, rdi
    rax = v9890;

    // 0x1414dcc95: add rax, r8
    rax = v9898;

    // 0x1414dcc98: add rax, r9
    rax = v9906;

    // 0x1414dccb3: pop rbp
    rbp = v2057;

    // 0x140404799: mov rsp, r12
    rsp = v9154;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9091;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9104;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8384;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9128;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9287;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9439;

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
    rbx = v9476;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9511;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9972;

    // 0x14014ff7b: mov rax, rcx
    rax = v9966;

    // 0x14014ff88: mov r10, rsi
    r10 = v10100;

    // 0x14014ff8b: imul r10, r8
    r10 = t325;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10108;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t326;

    // 0x14014ff96: mov rcx, r10
    rcx = v10108;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t327;

    // 0x14014ff9d: shr rbx, cl
    rbx = t328;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10022;

    // 0x14014ffa3: xor rbx, r10
    rbx = t329;

    // 0x14014ffa6: imul rbx, r8
    rbx = t330;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t331;

    // 0x14014ffb1: or rax, r9
    rax = v9996;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t332;

    // 0x14014ffc9: neg rcx
    rcx = t333;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t334;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t335;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t336;

    // 0x14014fff8: imul rdx, rbx
    rdx = t337;

    // 0x140150003: sub r9, rdx
    r9 = t338;

    // 0x140150006: mov rdx, rax
    rdx = v10164;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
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
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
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
    *(uint8_t*)0x7fff001fee97 = t353;
    *(uint8_t*)0x7fff001fee96 = t354;
    *(uint8_t*)0x7fff001fee95 = t355;
    *(uint8_t*)0x7fff001fee94 = t356;
    *(uint8_t*)0x7fff001fee93 = t357;
    *(uint8_t*)0x7fff001fee92 = t358;
    *(uint8_t*)0x7fff001fee91 = t359;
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
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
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
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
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
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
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
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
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

    // 0x1403d58d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b8819: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b882a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414db699: push rbp
    *(uint8_t*)0x7fff001fee37 = t395;
    *(uint8_t*)0x7fff001fee36 = t396;
    *(uint8_t*)0x7fff001fee35 = t397;
    *(uint8_t*)0x7fff001fee34 = t398;
    *(uint8_t*)0x7fff001fee33 = t399;
    *(uint8_t*)0x7fff001fee32 = t400;
    *(uint8_t*)0x7fff001fee31 = t401;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414db6a8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc3;
    *(uint8_t*)0x7fff001fed66 = 0x39;
    *(uint8_t*)0x7fff001fed65 = 0xea;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x23;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x16;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1414db6b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t423;
    *(uint8_t*)0x7fff001fedf6 = t424;
    *(uint8_t*)0x7fff001fedf5 = t425;
    *(uint8_t*)0x7fff001fedf4 = t426;
    *(uint8_t*)0x7fff001fedf3 = t427;
    *(uint8_t*)0x7fff001fedf2 = t428;
    *(uint8_t*)0x7fff001fedf1 = t429;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1414db6bd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t430;
    *(uint8_t*)0x7fff001fedae = t431;
    *(uint8_t*)0x7fff001fedad = t432;
    *(uint8_t*)0x7fff001fedac = t433;
    *(uint8_t*)0x7fff001fedab = t434;
    *(uint8_t*)0x7fff001fedaa = t435;
    *(uint8_t*)0x7fff001feda9 = t436;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1414db6c9: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t437;
    *(uint8_t*)0x7fff001fed6e = t438;
    *(uint8_t*)0x7fff001fed6d = t439;
    *(uint8_t*)0x7fff001fed6c = t440;
    *(uint8_t*)0x7fff001fed6b = t441;
    *(uint8_t*)0x7fff001fed6a = t442;
    *(uint8_t*)0x7fff001fed69 = t443;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1414db6ea: cmp r13, rax
    *(bytes<0>*)<sym> = 0x97166862685aac01;

    // 0x1414db700: cmp r13, rax
    *(bytes<0>*)<sym> = 0x97166862685aac02;

    // 0x1414db723: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x1414db745: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t444;
    *(uint8_t*)0x7fff001fedde = t445;
    *(uint8_t*)0x7fff001feddd = t446;
    *(uint8_t*)0x7fff001feddc = t447;
    *(uint8_t*)0x7fff001feddb = t448;
    *(uint8_t*)0x7fff001fedda = t449;
    *(uint8_t*)0x7fff001fedd9 = t450;
    *(uint64_t*)0x7fff001fedd8 = v2935;

    // 0x1414db75d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t451;
    *(uint8_t*)0x7fff001fed26 = t452;
    *(uint8_t*)0x7fff001fed25 = t453;
    *(uint8_t*)0x7fff001fed24 = t454;
    *(uint8_t*)0x7fff001fed23 = t455;
    *(uint8_t*)0x7fff001fed22 = t456;
    *(uint8_t*)0x7fff001fed21 = t457;
    *(uint64_t*)0x7fff001fed20 = v2954;

    // 0x1414db76c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2967;

    // 0x1414db77b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t458;
    *(uint8_t*)0x7fff001fed0e = t459;
    *(uint8_t*)0x7fff001fed0d = t460;
    *(uint8_t*)0x7fff001fed0c = t461;
    *(uint8_t*)0x7fff001fed0b = t462;
    *(uint8_t*)0x7fff001fed0a = t463;
    *(uint8_t*)0x7fff001fed09 = t464;
    *(uint64_t*)0x7fff001fed08 = v2980;

    // 0x1414db78a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t465;
    *(uint8_t*)0x7fff001fed7e = t466;
    *(uint8_t*)0x7fff001fed7d = t467;
    *(uint8_t*)0x7fff001fed7c = t468;
    *(uint8_t*)0x7fff001fed7b = t469;
    *(uint8_t*)0x7fff001fed7a = t470;
    *(uint8_t*)0x7fff001fed79 = t471;
    *(uint64_t*)0x7fff001fed78 = v2993;

    // 0x1414db799: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fecff = t437;
    *(uint8_t*)0x7fff001fecfe = t438;
    *(uint8_t*)0x7fff001fecfd = t439;
    *(uint8_t*)0x7fff001fecfc = t440;
    *(uint8_t*)0x7fff001fecfb = t441;
    *(uint8_t*)0x7fff001fecfa = t442;
    *(uint8_t*)0x7fff001fecf9 = t443;
    *(uint64_t*)0x7fff001fecf8 = v2831;

    // 0x1414db7be: mov qword ptr [rdx + r14], r8
    *(uint8_t*)0x7fff001fecff = t444;
    *(uint8_t*)0x7fff001fecfe = t445;
    *(uint8_t*)0x7fff001fecfd = t446;
    *(uint8_t*)0x7fff001fecfc = t447;
    *(uint8_t*)0x7fff001fecfb = t448;
    *(uint8_t*)0x7fff001fecfa = t449;
    *(uint8_t*)0x7fff001fecf9 = t450;
    *(uint64_t*)0x7fff001fecf8 = v2935;

    // 0x1414db7e3: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fecff = t465;
    *(uint8_t*)0x7fff001fecfe = t466;
    *(uint8_t*)0x7fff001fecfd = t467;
    *(uint8_t*)0x7fff001fecfc = t468;
    *(uint8_t*)0x7fff001fecfb = t469;
    *(uint8_t*)0x7fff001fecfa = t470;
    *(uint8_t*)0x7fff001fecf9 = t471;
    *(uint64_t*)0x7fff001fecf8 = v2993;

    // 0x1414db808: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x1414db80c: mov qword ptr [rax + r14], rdi
    *(uint8_t*)0x7fff001fecff = t458;
    *(uint8_t*)0x7fff001fecfe = t459;
    *(uint8_t*)0x7fff001fecfd = t460;
    *(uint8_t*)0x7fff001fecfc = t461;
    *(uint8_t*)0x7fff001fecfb = t462;
    *(uint8_t*)0x7fff001fecfa = t463;
    *(uint8_t*)0x7fff001fecf9 = t464;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x1414db850: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x96;
    *(uint8_t*)0x7fff001fed16 = 0xbe;
    *(uint8_t*)0x7fff001fed15 = 0x2b;
    *(uint8_t*)0x7fff001fed14 = 0x75;
    *(uint8_t*)0x7fff001fed13 = 0x78;
    *(uint8_t*)0x7fff001fed12 = 0x1d;
    *(uint8_t*)0x7fff001fed11 = 0x78;
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x1414db85e: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fecf8 = v3196;

    // 0x1414db8a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbf2f276285f43489;

    // 0x1414db8aa: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3309;

    // 0x1414db8be: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbf2f276285f4348a;

    // 0x1414db8c5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3339;

    // 0x1414db8c9: mov qword ptr [rdx + r14], rdi
    *(uint8_t*)0x7fff001fecff = 0x96;
    *(uint8_t*)0x7fff001fecfe = 0xbe;
    *(uint8_t*)0x7fff001fecfd = 0x2b;
    *(uint8_t*)0x7fff001fecfc = 0x75;
    *(uint8_t*)0x7fff001fecfb = 0x78;
    *(uint8_t*)0x7fff001fecfa = 0x1d;
    *(uint8_t*)0x7fff001fecf9 = 0x78;
    *(uint64_t*)0x7fff001fecf8 = v3206;

    // 0x1414db8fa: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xab0366aa65e15ea9;

    // 0x1414db900: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x1414db913: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xab0366aa65e15eaa;

    // 0x1414db91c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3441;

    // 0x1414db923: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2952;

    // 0x1414db957: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3516;

    // 0x1414db96b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3545;

    // 0x1414db9cb: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3666;

    // 0x1414db9dc: cmp rdx, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x1414db9f4: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t473;
    *(uint8_t*)0x7fff001fed2e = t474;
    *(uint8_t*)0x7fff001fed2d = t475;
    *(uint8_t*)0x7fff001fed2c = t476;
    *(uint8_t*)0x7fff001fed2b = t477;
    *(uint8_t*)0x7fff001fed2a = t478;
    *(uint8_t*)0x7fff001fed29 = t479;
    *(uint64_t*)0x7fff001fed28 = v3566;

    // 0x1414dba2a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x1414dba31: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t473;
    *(uint8_t*)0x7fff001fedbe = t474;
    *(uint8_t*)0x7fff001fedbd = t475;
    *(uint8_t*)0x7fff001fedbc = t476;
    *(uint8_t*)0x7fff001fedbb = t477;
    *(uint8_t*)0x7fff001fedba = t478;
    *(uint8_t*)0x7fff001fedb9 = t479;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x1414dba64: mov r15d, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x1414dba77: cmp rbx, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1414dba7e: mov dword ptr [rbp - 0x44], r9d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t483;
    *(uint32_t*)0x7fff001fedec = t484;

    // 0x1414dbafc: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1414dbb31: movzx eax, r15b
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x1414dbb35: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t487;
    *(uint8_t*)0x7fff001fed92 = t488;
    *(uint8_t*)0x7fff001fed91 = t489;
    *(uint8_t*)0x7fff001fed90 = v4090;
    *(uint32_t*)0x7fff001fed90 = v4091;

    // 0x1414dbb3b: and eax, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x1414dbb47: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = t491;

    // 0x1414dbb80: cmp r15, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x1414dbb8b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4200;

    // 0x1414dbb8f: mov edx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1414dbb91: and edx, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x1414dbb93: or edx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1414dbbcf: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4300;

    // 0x1414dbc54: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t495;
    *(uint8_t*)0x7fff001fede6 = t496;
    *(uint8_t*)0x7fff001fede5 = t497;
    *(uint8_t*)0x7fff001fede4 = t498;
    *(uint8_t*)0x7fff001fede3 = t499;
    *(uint8_t*)0x7fff001fede2 = t500;
    *(uint8_t*)0x7fff001fede1 = t501;
    *(uint64_t*)0x7fff001fede0 = v4266;

    // 0x1414dbd01: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x41;
    *(uint8_t*)0x7fff001fed9e = 0xb1;
    *(uint8_t*)0x7fff001fed9d = 0xbc;
    *(uint8_t*)0x7fff001fed9c = 0xb6;
    *(uint8_t*)0x7fff001fed9b = 0xab;
    *(uint8_t*)0x7fff001fed9a = 0x6a;
    *(uint8_t*)0x7fff001fed99 = 0x74;
    *(uint64_t*)0x7fff001fed98 = v2846;

    // 0x1414dbd0b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4663;

    // 0x1414dbdf0: cmp r13, rdi
    *(bytes<0>*)<sym> = v4763;

    // 0x1414dbdf7: cmp rax, rdi
    *(bytes<0>*)<sym> = v4900;

    // 0x1414dbe1d: cmp r15, rdx
    *(bytes<0>*)<sym> = v4918;

    // 0x1414dbe26: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dbe3c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x81;
    *(uint8_t*)0x7fff001fed46 = 0x5b;
    *(uint8_t*)0x7fff001fed45 = 0xcb;
    *(uint8_t*)0x7fff001fed44 = 0x6e;
    *(uint8_t*)0x7fff001fed43 = 0x7c;
    *(uint8_t*)0x7fff001fed42 = 0x38;
    *(uint8_t*)0x7fff001fed41 = 0x24;
    *(uint64_t*)0x7fff001fed40 = v5050;

    // 0x1414dbfca: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc43a5cfdb093f5ca;

    // 0x1414dc014: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5167;

    // 0x1414dc01e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5584;

    // 0x1414dc101: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5848;

    // 0x1414dc11a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5876;

    // 0x1414dc14d: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t502;
    *(uint8_t*)0x7fff001fed56 = t503;
    *(uint8_t*)0x7fff001fed55 = t504;
    *(uint8_t*)0x7fff001fed54 = t505;
    *(uint8_t*)0x7fff001fed53 = t506;
    *(uint8_t*)0x7fff001fed52 = t507;
    *(uint8_t*)0x7fff001fed51 = t508;
    *(uint64_t*)0x7fff001fed50 = v5947;

    // 0x1414dc25a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x2e;

    // 0x1414dc278: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6298;

    // 0x1414dc33b: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6421;

    // 0x1414dc3e5: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6726;

    // 0x1414dc452: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5177;

    // 0x1414dc466: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x9;
    *(uint8_t*)0x7fff001fee06 = 0x32;
    *(uint8_t*)0x7fff001fee05 = 0x28;
    *(uint8_t*)0x7fff001fee04 = 0x6;
    *(uint8_t*)0x7fff001fee03 = 0xc2;
    *(uint8_t*)0x7fff001fee02 = 0xda;
    *(uint8_t*)0x7fff001fee01 = 0x5;
    *(uint64_t*)0x7fff001fee00 = v6905;

    // 0x1414dc4d3: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6689;

    // 0x1414dc503: lea ecx, [rsi + rdi]
    *(bytes<0>*)<sym> = t509;

    // 0x1414dc51c: cmp sil, cl
    *(bytes<0>*)<sym> = t510;

    // 0x1414dc523: cmp cl, bl
    *(bytes<0>*)<sym> = t511;

    // 0x1414dc540: movzx esi, bl
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x1414dc561: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7280;

    // 0x1414dc5bd: mov ebx, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x1414dc5c0: and ebx, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x1414dc5c3: mov edx, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x1414dc5c6: and edx, 0x2a35908
    *(bytes<0>*)<sym> = t516;

    // 0x1414dc5cc: add edx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1414dc5ce: lea r9d, [r10 + 0xaa35908]
    *(bytes<0>*)<sym> = t518;

    // 0x1414dc5d5: and r9d, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x1414dc5d8: neg edx
    *(bytes<0>*)<sym> = t520;

    // 0x1414dc5da: lea r11d, [r10 + rdx]
    *(bytes<0>*)<sym> = t521;

    // 0x1414dc5de: add r11d, 0xaa35908
    *(bytes<0>*)<sym> = t522;

    // 0x1414dc5e5: and r11d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x1414dc5ef: mov esi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x1414dc5f1: and esi, r15d
    *(bytes<0>*)<sym> = t525;

    // 0x1414dc5fb: and r8d, 0x6801905
    *(bytes<0>*)<sym> = t526;

    // 0x1414dc604: cmp r11d, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x1414dc60b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x1414dc60e: adc edx, 0x3400c82
    *(bytes<0>*)<sym> = t529;

    // 0x1414dc617: sub r9d, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x1414dc61a: sub r9d, edi
    *(bytes<0>*)<sym> = t531;

    // 0x1414dc627: and ebx, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x1414dc639: and edx, r15d
    *(bytes<0>*)<sym> = t533;

    // 0x1414dc63c: add r8d, edi
    *(bytes<0>*)<sym> = t534;

    // 0x1414dc63f: neg r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1414dc642: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t536;

    // 0x1414dc650: cmp ebx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1414dc65b: cmp edx, esi
    *(bytes<0>*)<sym> = t538;

    // 0x1414dc668: movzx edx, r9b
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x1414dc680: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t541;
    *(uint8_t*)0x7fff001fedae = t542;
    *(uint8_t*)0x7fff001fedad = t543;
    *(uint8_t*)0x7fff001fedac = t544;
    *(uint8_t*)0x7fff001fedab = t545;
    *(uint8_t*)0x7fff001fedaa = t546;
    *(uint8_t*)0x7fff001feda9 = t547;
    *(uint64_t*)0x7fff001feda8 = v7719;

    // 0x1414dc6a1: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6903;

    // 0x1414dc6ac: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v7806;

    // 0x1414dc6c1: or eax, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1414dc6c3: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t555;

    // 0x1414dc6c7: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = t556;
    *(uint8_t*)0x7fff001fed96 = t557;
    *(uint8_t*)0x7fff001fed95 = t558;
    *(uint8_t*)0x7fff001fed94 = t559;
    *(uint32_t*)0x7fff001fed94 = v7839;

    // 0x1414dc6d6: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7853;

    // 0x1414dc6e4: and esi, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1414dc700: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t561;

    // 0x1414dc704: or eax, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x1414dc70a: cmp ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1414dc712: cmp r10d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1414dc719: add r8d, r15d
    *(bytes<0>*)<sym> = t563;

    // 0x1414dc71f: and ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1414dc721: sub r8d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x1414dc724: sub r8d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x1414dc727: and edx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x1414dc745: or ebx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1414dc74a: cmp r11d, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x1414dc751: add r9d, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x1414dc757: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t571;

    // 0x1414dc762: and r11d, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x1414dc765: or r11d, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x1414dc76b: cmp edx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1414dc771: add eax, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1414dc773: neg eax
    *(bytes<0>*)<sym> = t576;

    // 0x1414dc777: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t577;

    // 0x1414dc77f: and ecx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1414dc781: or ecx, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x1414dc784: add ecx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x1414dc786: add r8d, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1414dc789: add r8d, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x1414dc78c: sub r8d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1414dc7b0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8256;

    // 0x1414dc82e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8420;

    // 0x1414dc83c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t583;
    *(uint8_t*)0x7fff001fedde = t584;
    *(uint8_t*)0x7fff001feddd = t585;
    *(uint8_t*)0x7fff001feddc = t586;
    *(uint8_t*)0x7fff001feddb = t587;
    *(uint8_t*)0x7fff001fedda = t588;
    *(uint8_t*)0x7fff001fedd9 = t589;
    *(uint64_t*)0x7fff001fedd8 = v8442;

    // 0x1414dc869: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v8483;

    // 0x1414dc884: and edx, edi
    *(bytes<0>*)<sym> = t590;

    // 0x1414dc8a1: lea r11d, [r15 + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x1414dc8a5: or r15d, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1414dc8aa: cmp eax, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1414dc8b4: cmp r13d, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1414dc8ba: add r11d, esi
    *(bytes<0>*)<sym> = t593;

    // 0x1414dc8c0: and ebx, edi
    *(bytes<0>*)<sym> = t594;

    // 0x1414dc8c2: sub r11d, r15d
    *(bytes<0>*)<sym> = t595;

    // 0x1414dc8c5: sub r11d, edx
    *(bytes<0>*)<sym> = t596;

    // 0x1414dc8c8: and edi, r11d
    *(bytes<0>*)<sym> = t597;

    // 0x1414dc8ea: cmp r10d, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x1414dc8f1: add ecx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1414dc8f3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t600;

    // 0x1414dc902: cmp edi, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x1414dc907: add r15d, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1414dc90a: neg r15d
    *(bytes<0>*)<sym> = t603;

    // 0x1414dc90d: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t604;

    // 0x1414dc934: movzx ecx, r11b
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x1414dc988: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dc996: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1414dc9be: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dc9cc: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414dc9d4: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1414dc9e2: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0x28;
    *(uint8_t*)0x7fff001fee44 = 0x6;
    *(uint8_t*)0x7fff001fee43 = 0xc2;
    *(uint8_t*)0x7fff001fee42 = 0xda;
    *(uint8_t*)0x7fff001fee41 = 0x5;
    *(uint64_t*)0x7fff001fee40 = v9078;

    // 0x1414dc9e9: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9091;

    // 0x1414dc9f1: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v9104;

    // 0x1414dc9f5: mov qword ptr [rdi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t614;
    *(uint8_t*)0x7fff001fee96 = t615;
    *(uint8_t*)0x7fff001fee95 = t616;
    *(uint8_t*)0x7fff001fee94 = t617;
    *(uint8_t*)0x7fff001fee93 = t618;
    *(uint8_t*)0x7fff001fee92 = t619;
    *(uint8_t*)0x7fff001fee91 = t620;
    *(uint64_t*)0x7fff001fee90 = v8384;

    // 0x1414dc9fd: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t621;
    *(uint8_t*)0x7fff001feece = t622;
    *(uint8_t*)0x7fff001feecd = t623;
    *(uint8_t*)0x7fff001feecc = t624;
    *(uint8_t*)0x7fff001feecb = t625;
    *(uint8_t*)0x7fff001feeca = t626;
    *(uint8_t*)0x7fff001feec9 = t627;
    *(uint64_t*)0x7fff001feec8 = v9128;

    // 0x1414dca08: mov qword ptr [rdi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9141;

    // 0x1414dca19: test eax, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x1414dca67: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v9287;

    // 0x1414dcad2: movzx eax, al
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x1414dcafa: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9439;

    // 0x1414dcb21: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t637;
    *(uint8_t*)0x7fff001fef96 = t638;
    *(uint8_t*)0x7fff001fef95 = t639;
    *(uint8_t*)0x7fff001fef94 = t640;
    *(uint8_t*)0x7fff001fef93 = t641;
    *(uint8_t*)0x7fff001fef92 = t642;
    *(uint8_t*)0x7fff001fef91 = t643;
    *(uint64_t*)0x7fff001fef90 = v9476;

    // 0x1414dcb41: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t644;
    *(uint8_t*)0x7fff001fef9e = t645;
    *(uint8_t*)0x7fff001fef9d = t646;
    *(uint8_t*)0x7fff001fef9c = t647;
    *(uint8_t*)0x7fff001fef9b = t648;
    *(uint8_t*)0x7fff001fef9a = t649;
    *(uint8_t*)0x7fff001fef99 = t650;
    *(uint64_t*)0x7fff001fef98 = v9511;

    // 0x1414dcbc0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9677;

    // 0x1414dcbfa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v9732;

    // 0x14040479c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1404047a1;

    // 0x1404047a9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1404047ad;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t658;
    *(uint8_t*)0x7fff001feff6 = t659;
    *(uint8_t*)0x7fff001feff5 = t660;
    *(uint8_t*)0x7fff001feff4 = t661;
    *(uint8_t*)0x7fff001feff3 = t662;
    *(uint8_t*)0x7fff001feff2 = t663;
    *(uint8_t*)0x7fff001feff1 = t664;
    *(uint64_t*)0x7fff001feff0 = v9978;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t665;
    *(uint8_t*)0x7fff001fefee = t666;
    *(uint8_t*)0x7fff001fefed = t667;
    *(uint8_t*)0x7fff001fefec = t668;
    *(uint8_t*)0x7fff001fefeb = t669;
    *(uint8_t*)0x7fff001fefea = t670;
    *(uint8_t*)0x7fff001fefe9 = t671;
    *(uint64_t*)0x7fff001fefe8 = v9986;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe4 = t675;
    *(uint8_t*)0x7fff001fefe3 = t676;
    *(uint8_t*)0x7fff001fefe2 = t677;
    *(uint8_t*)0x7fff001fefe1 = t678;
    *(uint64_t*)0x7fff001fefe0 = v10018;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v10016;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;
```
