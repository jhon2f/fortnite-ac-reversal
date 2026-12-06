# Devirtualized pseudocode — chain driver_1403afcc6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403afcc6` |
| seed | `0x782bc9098cae394e` |
| insns_emulated | `3615` |
| expected_insns | `1145` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd63` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1058 |
| raw mem_writes | 6231 |
| stmts after lifting | 2557 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.91 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd65
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2792)
    t2 = (v2869 - v2822)
    t3 = (v2879 + v2871)
    t4 = (v2921 * v2805)
    t5 = (v2929 ^ v2927)
    t6 = (v2933 * v2927)
    t7 = (v2944 >> 0x3c)
    t8 = (v2953 >> 0x20)
    t9 = (v2955 >> (zext<64>(extract<7:0>(v2946)) & 0x3f))
   t10 = (v2962 ^ v2940)
   t11 = (v2980 ^ v2976)
   t12 = (v2982 * v2976)
   t13 = (v2993 >> 0x3c)
   t14 = (v3002 >> 0x20)
   t15 = (v3004 >> (zext<64>(extract<7:0>(v2995)) & 0x3f))
   t16 = (v2969 * v2927)
   t17 = (v3011 ^ v2989)
   t18 = (v3022 * v2976)
   t19 = (v3035 ^ v3033)
   t20 = (v3050 * v3033)
   t21 = (v3061 >> 0x3c)
   t22 = (v3070 >> 0x20)
   t23 = (v3072 >> (zext<64>(extract<7:0>(v3063)) & 0x3f))
   t24 = (v3079 ^ v3057)
   t25 = (v3037 ^ v3093)
   t26 = (v3095 * v3093)
   t27 = (v3106 >> 0x3c)
   t28 = (v3115 >> 0x20)
   t29 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t30 = (v3086 * v3033)
   t31 = (v3124 ^ v3102)
   t32 = (v3135 * v3093)
   t33 = zext<?>(v3193)
   t34 = zext<?>(v3198)
   t35 = (v3018 ^ v3029)
   t36 = (v3131 ^ v3029)
   t37 = (v3142 ^ v3029)
   t38 = concat(0x0, ((v3268 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3268 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3285)
   t41 = concat(0x0, ((v3310 == 0) ? 0x1 : 0x0))
   t42 = concat(extract<63:8>(v3232), ((v3310 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3353 == 0) ? 0x1 : 0x0))
   t44 = concat(0x0, ((v3353 == 1) ? 0x1 : 0x0))
   t45 = (v3545 + v3547)
   t46 = zext<?>(v3563)
   t47 = concat(extract<63:8>(v3564), (((v3310 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)))
   t48 = zext<?>(v3574)
   t49 = zext<?>(v3577)
   t50 = zext<?>(v3596)
   t51 = zext<?>(v3599)
   t52 = (v3619 * v3600)
   t53 = (v3625 + v3621)
   t54 = (v3627 * v3578)
   t55 = (v3621 - v3635)
   t56 = (v3557 + v3650)
   t57 = (v3559 + v3650)
   t58 = (v3707 * v2805)
   t59 = (v3713 & v3709)
   t60 = (v3722 & v3724)
   t61 = (v3740 >> 0x29)
   t62 = zext<?>(v3757)
   t63 = (v3758 << 0x29)
   t64 = (v3766 | v3726)
   t65 = (v3780 - v3773)
   t66 = (v2861 - v3800)
   t67 = (v3815 + v3807)
   t68 = (v3827 + v3547)
   t69 = (v3863 & v3724)
   t70 = zext<?>(v3893)
   t71 = (v3894 << 0x29)
   t72 = (v3902 | v3871)
   t73 = zext<?>(v3916)
   t74 = zext<?>(v3927)
   t75 = zext<?>(v3976)
   t76 = zext<?>(v3984)
   t77 = (v3994 - v3909)
   t78 = zext<?>(v4017)
   t79 = concat(extract<63:16>(v4018), (extract<15:0>(v4017) + zext<?>(v4050)))
   t80 = zext<?>(v4064)
   t81 = zext<?>(v4073)
   t82 = zext<?>(v4081)
   t83 = (v3547 - v4096)
   t84 = (v4108 + v4098)
   t85 = (v4125 + v4115)
   t86 = (v4127 * v4135)
   t87 = (v4151 - v4137)
   t88 = (v4137 + v4096)
   t89 = (v4267 + v4123)
   t90 = (v4282 + v4274)
   t91 = (v4284 * v4135)
   t92 = (v4296 - v4292)
   t93 = (v4292 + v4096)
   t94 = (v4339 + v4123)
   t95 = (v4354 + v4346)
   t96 = (v4356 * v4135)
   t97 = (v4370 - v4364)
   t98 = (v4364 + v4096)
   t99 = (v4493 + v4123)
  t100 = (v4495 * v4368)
  t101 = (v4509 - v4503)
  t102 = (v4523 - v4096)
  t103 = (v4525 - v4519)
  t104 = (v4519 + v4096)
  t105 = (v4541 + v4549)
  t106 = (v4533 - v4549)
  t107 = (v4521 - v4756)
  t108 = (v4758 + v4749)
  t109 = (v4774 + v4766)
  t110 = (v4786 + v4123)
  t111 = (v4798 + v4123)
  t112 = (v4813 + v4805)
  t113 = (v4788 * v4507)
  t114 = (v4827 - v4823)
  t115 = (v4823 + v4839)
  t116 = (v4815 * v4507)
  t117 = (v4883 - v4870)
  t118 = (v4899 + v4891)
  t119 = (v5008 - v4870)
  t120 = (v4870 + v4963)
  t121 = (v5016 - v4963)
  t122 = (v4143 - v5024)
  t123 = (v5024 + v2782)
  t124 = (v5048 + 0xfffffffffffffe30)
  t125 = (v5095 + v5087)
  t126 = (v5379 - v5381)
  t127 = (v5383 + v5370)
  t128 = (v5399 - v5381)
  t129 = (v5381 + v5409)
  t130 = (v5391 - v5409)
  t131 = (v5429 + v5421)
  t132 = (v5445 ^ v5443)
  t133 = (v5447 * v5443)
  t134 = (v5458 >> 0x3c)
  t135 = (v5467 >> 0x20)
  t136 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
  t137 = (v5476 ^ v5454)
  t138 = (v5491 * v5443)
  t139 = (v5498 ^ v3029)
  t140 = (v5526 ^ v5522)
  t141 = (v5528 * v5522)
  t142 = (v5539 >> 0x3c)
  t143 = (v5548 >> 0x20)
  t144 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
  t145 = (v5566 ^ v5564)
  t146 = (v5570 * v5564)
  t147 = (v5581 >> 0x3c)
  t148 = (v5590 >> 0x20)
  t149 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
  t150 = (v5557 ^ v5535)
  t151 = (v5606 * v5522)
  t152 = (v5599 ^ v5577)
  t153 = (v5617 * v5564)
  t154 = (v5628 + v5509)
  t155 = (v5630 * v3578)
  t156 = (v5675 - v5638)
  t157 = (v5624 ^ v5613)
  t158 = concat(extract<63:8>(v5509), ((v5704 == 1) ? 0x1 : 0x0))
  t159 = (v5714 ^ v5712)
  t160 = (v5718 * v5712)
  t161 = (v5729 >> 0x3c)
  t162 = (v5738 >> 0x20)
  t163 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
  t164 = (v5747 ^ v5725)
  t165 = (v5754 * v5712)
  t166 = (v5761 ^ v5613)
  t167 = concat(extract<63:8>(v5568), ((v5780 == 1) ? 0x1 : 0x0))
  t168 = (v5790 ^ v5788)
  t169 = (v5794 * v5788)
  t170 = (v5805 >> 0x3c)
  t171 = (v5814 >> 0x20)
  t172 = (v5816 >> (zext<64>(extract<7:0>(v5807)) & 0x3f))
  t173 = (v5823 ^ v5801)
  t174 = (v5830 * v5788)
  t175 = zext<?>(v5841)
  t176 = concat(extract<63:8>(v5842), (((v5704 == 1) ? 0x1 : 0x0) & ((v5780 == 1) ? 0x1 : 0x0)))
  t177 = concat(extract<63:8>(v5842), ((((v5704 == 1) ? 0x1 : 0x0) & ((v5780 == 1) ? 0x1 : 0x0)) & 0x1))
  t178 = (v5837 ^ v5613)
  t179 = concat(0x0, ((v5880 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v5884)
  t181 = (v5896 ^ v5894)
  t182 = (v5898 * v5894)
  t183 = (v5909 >> 0x3c)
  t184 = (v5918 >> 0x20)
  t185 = (v5920 >> (zext<64>(extract<7:0>(v5911)) & 0x3f))
  t186 = (v5927 ^ v5905)
  t187 = (v5934 * v5894)
  t188 = (v5941 ^ v5613)
  t189 = (v5685 + v5638)
  t190 = (v5971 - v5963)
  t191 = (v5981 + v5973)
  t192 = zext<?>(v5992)
  t193 = zext<?>(v5995)
  t194 = (v5983 * v5996)
  t195 = (v6014 + v5963)
  t196 = (v6143 - v6026)
  t197 = concat(extract<63:8>(v5509), 0x0)
  t198 = (v6464 - v6153)
  t199 = (v6562 + v6514)
  t200 = (v6854 - v6833)
  t201 = (v6833 + v3402)
  t202 = (v7070 - v6153)
  t203 = (v7109 + v7101)
  t204 = (v7146 * v3600)
  t205 = (v7152 + v3180)
  t206 = (v7148 + v3635)
  t207 = (v7154 - v7174)
  t208 = (v7186 - v7174)
  t209 = (v7162 + v7174)
  t210 = (v7253 * v7246)
  t211 = (v7188 - v7255)
  t212 = (v7178 - v7255)
  t213 = (v7196 + v7255)
  t214 = (v7339 - v7341)
  t215 = (v7351 + v7341)
  t216 = (v7393 * v7401)
  t217 = (v7410 + v7385)
  t218 = (v7462 | v3270)
  t219 = (v7493 | v7464)
  t220 = (v7507 | v7408)
  t221 = (v7509 | v7500)
  t222 = (v7523 * v7454)
  t223 = (v7525 * v7446)
  t224 = extract<127:64>((zext<?>(v7525) * 0x62fb2834ee35e312))
  t225 = (v7532 + v7527)
  t226 = -(v7531)
  t227 = -((v7536 + zext<?>(v7557)))
  t228 = (v7446 - v7531)
  t229 = (v7591 - (v7536 + zext<?>(v7585)))
  t230 = (v7593 - zext<?>(v7603))
  t231 = (v7627 + v7531)
  t232 = (v7536 + zext<?>(v7631))
  t233 = (v7637 + zext<?>(v7660))
  t234 = (v7666 + zext<?>(v7687))
  t235 = (v7736 - v7738)
  t236 = (v7740 * v3578)
  t237 = (v7752 - v7748)
  t238 = (v7762 + v7754)
  t239 = (v7764 - v7738)
  t240 = (v7748 + v7738)
  t241 = (v7246 | v7383)
  t242 = (v7788 * v7754)
  t243 = (v7799 - v7795)
  t244 = (v7754 - v7795)
  t245 = (v7780 + v7795)
  t246 = (v7845 + v7837)
  t247 = concat(extract<63:8>(v7859), 0x87)
  t248 = concat(extract<63:8>(v7859), 0x86)
  t249 = zext<?>(v7900)
  t250 = concat(extract<63:8>(v7903), (((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)))
  t251 = concat(0x0, ((v3310 == 1) ? 0x1 : 0x0))
  t252 = concat(extract<63:8>(v7903), ((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0)))
  t253 = concat(extract<63:16>(v7903), (zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86))
  t254 = zext<?>(v7927)
  t255 = zext<?>(v7930)
  t256 = concat(extract<63:8>(v7931), (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, (0x1 & ((v5780 == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, ((0x1 & ((v5780 == 1) ? 0x1 : 0x0)) & (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0))))
  t259 = (v7956 + v5945)
  t260 = concat(extract<63:8>(v7928), (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))
  t261 = zext<?>(v7980)
  t262 = concat(extract<63:8>(v7981), (extract<7:0>(v7964) - (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1)))
  t263 = zext<?>(v7991)
  t264 = concat(extract<63:16>(v7992), (zext<16>(((0x1 & ((v5780 == 1) ? 0x1 : 0x0)) & (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v7964) - (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1)))))
  t265 = zext<?>(v7998)
  t266 = zext<?>(v8001)
  t267 = concat(extract<63:8>(v8002), (((v3310 == 1) ? 0x1 : 0x0) & ((v3268 == 1) ? 0x1 : 0x0)))
  t268 = zext<?>(v8012)
  t269 = zext<?>(v8015)
  t270 = (v8016 * v8032)
  t271 = (v8044 + v8023)
  t272 = (v7964 >> 0x8)
  t273 = (v8054 - v8046)
  t274 = (v8061 * v8069)
  t275 = (v8071 + v8046)
  t276 = (v8106 - v8075)
  t277 = concat(extract<63:8>(v7901), 0x0)
  t278 = zext<?>(v8154)
  t279 = concat(extract<63:8>(v8155), 0x0)
  t280 = -(v8173)
  t281 = (v8191 + v8183)
  t282 = concat(extract<63:8>(v7999), (extract<7:0>((zext<16>(((0x1 & ((v5780 == 1) ? 0x1 : 0x0)) & (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v7964) - (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))))) + (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1)))
  t283 = concat(0x55e587, (0xc7 - (extract<7:0>((zext<16>(((0x1 & ((v5780 == 1) ? 0x1 : 0x0)) & (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v7964) - (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))))) + (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))))
  t284 = zext<?>(v8244)
  t285 = concat(extract<63:8>(v8245), -((extract<7:0>((zext<16>(((0x1 & ((v5780 == 1) ? 0x1 : 0x0)) & (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v7964) - (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))))) + (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))))
  t286 = concat(extract<63:8>(v8245), (-((extract<7:0>((zext<16>(((0x1 & ((v5780 == 1) ? 0x1 : 0x0)) & (((v5880 == 1) ? 0x1 : 0x0) & ((v5704 == 1) ? 0x1 : 0x0)))) * zext<16>((extract<7:0>(v7964) - (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))))) + (extract<7:0>((zext<16>(((((v3268 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0)) & ((v3310 == 1) ? 0x1 : 0x0))) * 0x86)) + 0x1))) + 0x34))
  t287 = zext<?>(v8287)
  t288 = concat(extract<63:16>(v8288), 0x0)
  t289 = (v8306 >> 0x30)
  t290 = (v8213 >> 0x20)
  t291 = (v8385 - v8383)
  t292 = (v8395 + v8387)
  t293 = (v8383 + v3402)
  t294 = (v8415 + v8413)
  t295 = (v8448 * v8450)
  t296 = (v8456 * v8450)
  t297 = (v8462 + v8458)
  t298 = (v8458 - v8472)
  t299 = (v8484 + v8476)
  t300 = (v8486 * v8069)
  t301 = (v8476 - v8494)
  t302 = (v8506 + v8498)
  t303 = (v8528 + v8520)
  t304 = (v8550 + v8542)
  t305 = (v8572 + v8564)
  t306 = (v8452 + v3454)
  t307 = (v8586 + v8472)
  t308 = (v8594 + v8494)
  t309 = (v8642 + v8634)
  t310 = (v8644 + v7125)
  t311 = zext<?>(v8740)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2792)
  t397 = extract<55:48>(v2792)
  t398 = extract<47:40>(v2792)
  t399 = extract<39:32>(v2792)
  t400 = extract<31:24>(v2792)
  t401 = extract<23:16>(v2792)
  t402 = extract<15:8>(v2792)
  t403 = extract<63:56>(v2805)
  t404 = extract<55:48>(v2805)
  t405 = extract<47:40>(v2805)
  t406 = extract<39:32>(v2805)
  t407 = extract<31:24>(v2805)
  t408 = extract<23:16>(v2805)
  t409 = extract<15:8>(v2805)
  t410 = extract<63:56>(v2978)
  t411 = extract<55:48>(v2978)
  t412 = extract<47:40>(v2978)
  t413 = extract<39:32>(v2978)
  t414 = extract<31:24>(v2978)
  t415 = extract<23:16>(v2978)
  t416 = extract<15:8>(v2978)
  t417 = extract<63:56>(v3180)
  t418 = extract<55:48>(v3180)
  t419 = extract<47:40>(v3180)
  t420 = extract<39:32>(v3180)
  t421 = extract<31:24>(v3180)
  t422 = extract<23:16>(v3180)
  t423 = extract<15:8>(v3180)
  t424 = (0xcc4d1cc1 * extract<31:0>(v3180))
  t425 = (v3193 * 0xc9763aab)
  t426 = extract<63:56>(v3199)
  t427 = extract<55:48>(v3199)
  t428 = extract<47:40>(v3199)
  t429 = extract<39:32>(v3199)
  t430 = extract<31:24>(v3198)
  t431 = extract<23:16>(v3198)
  t432 = extract<15:8>(v3198)
  t433 = extract<63:56>(v3029)
  t434 = extract<55:48>(v3029)
  t435 = extract<47:40>(v3029)
  t436 = extract<39:32>(v3029)
  t437 = extract<31:24>(v3029)
  t438 = extract<23:16>(v3029)
  t439 = extract<15:8>(v3029)
  t440 = (v3239 - v3246)
  t441 = extract<31:0>(v3283)
  t442 = ((v3268 == 1) ? 0x1 : 0x0)
  t443 = (v3232 - v3295)
  t444 = ((v3310 == 1) ? 0x1 : 0x0)
  t445 = (v3225 - v3331)
  t446 = extract<63:56>(v3415)
  t447 = extract<55:48>(v3415)
  t448 = extract<47:40>(v3415)
  t449 = extract<39:32>(v3415)
  t450 = extract<31:24>(v3415)
  t451 = extract<23:16>(v3415)
  t452 = extract<15:8>(v3415)
  t453 = extract<63:56>(v3428)
  t454 = extract<55:48>(v3428)
  t455 = extract<47:40>(v3428)
  t456 = extract<39:32>(v3428)
  t457 = extract<31:24>(v3428)
  t458 = extract<23:16>(v3428)
  t459 = extract<15:8>(v3428)
  t460 = extract<63:56>(v3480)
  t461 = extract<55:48>(v3480)
  t462 = extract<47:40>(v3480)
  t463 = extract<39:32>(v3480)
  t464 = extract<31:24>(v3480)
  t465 = extract<23:16>(v3480)
  t466 = extract<15:8>(v3480)
  t467 = extract<63:56>(v3493)
  t468 = extract<55:48>(v3493)
  t469 = extract<47:40>(v3493)
  t470 = extract<39:32>(v3493)
  t471 = extract<31:24>(v3493)
  t472 = extract<23:16>(v3493)
  t473 = extract<15:8>(v3493)
  t474 = extract<63:56>(v3506)
  t475 = extract<55:48>(v3506)
  t476 = extract<47:40>(v3506)
  t477 = extract<39:32>(v3506)
  t478 = extract<31:24>(v3506)
  t479 = extract<23:16>(v3506)
  t480 = extract<15:8>(v3506)
  t481 = extract<31:0>(v3325)
  t482 = (((v3310 == 1) ? 0x1 : 0x0) & ((v3353 == 1) ? 0x1 : 0x0))
  t483 = zext<?>(v3573)
  t484 = (v3574 & v3285)
  t485 = extract<63:56>(v3578)
  t486 = extract<55:48>(v3578)
  t487 = extract<47:40>(v3578)
  t488 = extract<39:32>(v3578)
  t489 = extract<31:24>(v3577)
  t490 = extract<23:16>(v3577)
  t491 = extract<15:8>(v3577)
  t492 = extract<31:0>((v3154 + v3199))
  t493 = (v3596 + 0x4f7e3af6)
  t494 = extract<63:56>(v3600)
  t495 = extract<55:48>(v3600)
  t496 = extract<47:40>(v3600)
  t497 = extract<39:32>(v3600)
  t498 = extract<31:24>(v3599)
  t499 = extract<23:16>(v3599)
  t500 = extract<15:8>(v3599)
  t501 = extract<63:56>(v3635)
  t502 = extract<55:48>(v3635)
  t503 = extract<47:40>(v3635)
  t504 = extract<39:32>(v3635)
  t505 = extract<31:24>(v3635)
  t506 = extract<23:16>(v3635)
  t507 = extract<15:8>(v3635)
  t508 = extract<63:56>(v3650)
  t509 = extract<55:48>(v3650)
  t510 = extract<47:40>(v3650)
  t511 = extract<39:32>(v3650)
  t512 = extract<31:24>(v3650)
  t513 = extract<23:16>(v3650)
  t514 = extract<15:8>(v3650)
  t515 = extract<63:56>(v3669)
  t516 = extract<55:48>(v3669)
  t517 = extract<47:40>(v3669)
  t518 = extract<39:32>(v3669)
  t519 = extract<31:24>(v3669)
  t520 = extract<23:16>(v3669)
  t521 = extract<15:8>(v3669)
  t522 = extract<63:56>(v3688)
  t523 = extract<55:48>(v3688)
  t524 = extract<47:40>(v3688)
  t525 = extract<39:32>(v3688)
  t526 = extract<31:24>(v3688)
  t527 = extract<23:16>(v3688)
  t528 = extract<15:8>(v3688)
  t529 = (v3726 - v3715)
  t530 = (extract<31:0>(v3742) + zext<?>(v3751))
  t531 = (extract<31:0>(v3742) + zext<?>(v3887))
  t532 = (0xa2b47be2 + v3198)
  t533 = (v3916 + 0x4f7e3af6)
  t534 = (v3927 & 0xfffff)
  t535 = (v3599 >> 0x14)
  t536 = extract<31:0>(v4056)
  t537 = (v4064 << 0x14)
  t538 = (v4073 | v3984)
  t539 = extract<31:24>(v4081)
  t540 = extract<23:16>(v4081)
  t541 = extract<15:8>(v4081)
  t542 = extract<63:56>(v4555)
  t543 = extract<55:48>(v4555)
  t544 = extract<47:40>(v4555)
  t545 = extract<39:32>(v4555)
  t546 = extract<31:24>(v4555)
  t547 = extract<23:16>(v4555)
  t548 = extract<15:8>(v4555)
  t549 = extract<63:56>(v4841)
  t550 = extract<55:48>(v4841)
  t551 = extract<47:40>(v4841)
  t552 = extract<39:32>(v4841)
  t553 = extract<31:24>(v4841)
  t554 = extract<23:16>(v4841)
  t555 = extract<15:8>(v4841)
  t556 = extract<63:56>(v4909)
  t557 = extract<55:48>(v4909)
  t558 = extract<47:40>(v4909)
  t559 = extract<39:32>(v4909)
  t560 = extract<31:24>(v4909)
  t561 = extract<23:16>(v4909)
  t562 = extract<15:8>(v4909)
  t563 = extract<63:56>(v5068)
  t564 = extract<55:48>(v5068)
  t565 = extract<47:40>(v5068)
  t566 = extract<39:32>(v5068)
  t567 = extract<31:24>(v5068)
  t568 = extract<23:16>(v5068)
  t569 = extract<15:8>(v5068)
  t570 = extract<63:56>(v5502)
  t571 = extract<55:48>(v5502)
  t572 = extract<47:40>(v5502)
  t573 = extract<39:32>(v5502)
  t574 = extract<31:24>(v5502)
  t575 = extract<23:16>(v5502)
  t576 = extract<15:8>(v5502)
  t577 = (v5689 - v5696)
  t578 = ((v5704 == 1) ? 0x1 : 0x0)
  t579 = (v5765 - v5772)
  t580 = ((v5780 == 1) ? 0x1 : 0x0)
  t581 = extract<31:0>(v5706)
  t582 = (v5858 - v5865)
  t583 = extract<31:0>(v5882)
  t584 = ((v5880 == 1) ? 0x1 : 0x0)
  t585 = extract<63:56>(v5945)
  t586 = extract<55:48>(v5945)
  t587 = extract<47:40>(v5945)
  t588 = extract<39:32>(v5945)
  t589 = extract<31:24>(v5945)
  t590 = extract<23:16>(v5945)
  t591 = extract<15:8>(v5945)
  t592 = ((((v5704 == 1) ? 0x1 : 0x0) & ((v5780 == 1) ? 0x1 : 0x0)) & 0x1)
  t593 = zext<?>(v5991)
  t594 = (v5992 & v5884)
  t595 = extract<63:56>(v5996)
  t596 = extract<55:48>(v5996)
  t597 = extract<47:40>(v5996)
  t598 = extract<39:32>(v5996)
  t599 = extract<31:24>(v5995)
  t600 = extract<23:16>(v5995)
  t601 = extract<15:8>(v5995)
  t602 = extract<63:56>(v5483)
  t603 = extract<55:48>(v5483)
  t604 = extract<47:40>(v5483)
  t605 = extract<39:32>(v5483)
  t606 = extract<31:24>(v5483)
  t607 = extract<23:16>(v5483)
  t608 = extract<15:8>(v5483)
  t609 = extract<63:56>(v6153)
  t610 = extract<55:48>(v6153)
  t611 = extract<47:40>(v6153)
  t612 = extract<39:32>(v6153)
  t613 = extract<31:24>(v6153)
  t614 = extract<23:16>(v6153)
  t615 = extract<15:8>(v6153)
  t616 = extract<63:56>(v7040)
  t617 = extract<55:48>(v7040)
  t618 = extract<47:40>(v7040)
  t619 = extract<39:32>(v7040)
  t620 = extract<31:24>(v7040)
  t621 = extract<23:16>(v7040)
  t622 = extract<15:8>(v7040)
  t623 = extract<63:56>(v7125)
  t624 = extract<55:48>(v7125)
  t625 = extract<47:40>(v7125)
  t626 = extract<39:32>(v7125)
  t627 = extract<31:24>(v7125)
  t628 = extract<23:16>(v7125)
  t629 = extract<15:8>(v7125)
  t630 = extract<63:56>(v7133)
  t631 = extract<55:48>(v7133)
  t632 = extract<47:40>(v7133)
  t633 = extract<39:32>(v7133)
  t634 = extract<31:24>(v7133)
  t635 = extract<23:16>(v7133)
  t636 = extract<15:8>(v7133)
  t637 = extract<63:56>(v7307)
  t638 = extract<55:48>(v7307)
  t639 = extract<47:40>(v7307)
  t640 = extract<39:32>(v7307)
  t641 = extract<31:24>(v7307)
  t642 = extract<23:16>(v7307)
  t643 = extract<15:8>(v7307)
  t644 = extract<63:56>(v7355)
  t645 = extract<55:48>(v7355)
  t646 = extract<47:40>(v7355)
  t647 = extract<39:32>(v7355)
  t648 = extract<31:24>(v7355)
  t649 = extract<23:16>(v7355)
  t650 = extract<15:8>(v7355)
  t651 = extract<63:56>(v7414)
  t652 = extract<55:48>(v7414)
  t653 = extract<47:40>(v7414)
  t654 = extract<39:32>(v7414)
  t655 = extract<31:24>(v7414)
  t656 = extract<23:16>(v7414)
  t657 = extract<15:8>(v7414)
  t658 = extract<63:56>(v7701)
  t659 = extract<55:48>(v7701)
  t660 = extract<47:40>(v7701)
  t661 = extract<39:32>(v7701)
  t662 = extract<31:24>(v7701)
  t663 = extract<23:16>(v7701)
  t664 = extract<15:8>(v7701)
  t665 = extract<63:56>(v7693)
  t666 = extract<55:48>(v7693)
  t667 = extract<47:40>(v7693)
  t668 = extract<39:32>(v7693)
  t669 = extract<31:24>(v7693)
  t670 = extract<23:16>(v7693)
  t671 = extract<15:8>(v7693)
  t672 = extract<63:56>(v7685)
  t673 = extract<55:48>(v7685)
  t674 = extract<47:40>(v7685)
  t675 = extract<39:32>(v7685)
  t676 = extract<31:24>(v7685)
  t677 = extract<23:16>(v7685)
  t678 = extract<15:8>(v7685)
  t679 = extract<63:56>(v7859)
  t680 = extract<55:48>(v7859)
  t681 = extract<47:40>(v7859)
  t682 = extract<39:32>(v7859)
  t683 = extract<31:24>(v7859)
  t684 = extract<23:16>(v7859)
  t685 = extract<15:8>(v7859)
  t686 = extract<31:0>(v7923)
  t687 = extract<31:0>(v7964)
  t688 = extract<31:0>(v7947)
  t689 = extract<31:0>(v7994)
  t690 = extract<31:0>(v7914)
  t691 = (((v3310 == 1) ? 0x1 : 0x0) & ((v3268 == 1) ? 0x1 : 0x0))
  t692 = zext<?>(v8011)
  t693 = (extract<31:0>(v7905) & v8012)
  t694 = extract<31:0>(v8138)
  t695 = extract<31:0>(v8221)
  t696 = extract<31:0>(v8277)
  t697 = extract<7:0>(v8308)
  t698 = extract<31:24>(v8213)
  t699 = extract<23:16>(v8213)
  t700 = extract<15:8>(v8213)
  t701 = extract<7:0>(v8213)
  t702 = extract<31:0>(v8213)
  t703 = extract<15:8>(v8326)
  t704 = extract<7:0>(v8326)
  t705 = extract<15:0>(v8326)
  t706 = extract<63:56>(v8429)
  t707 = extract<55:48>(v8429)
  t708 = extract<47:40>(v8429)
  t709 = extract<39:32>(v8429)
  t710 = extract<31:24>(v8429)
  t711 = extract<23:16>(v8429)
  t712 = extract<15:8>(v8429)
  t713 = concat(v7715, v7716, v7717, v7718, v7719, v7720, v7721, v7722, v7726, v7727, v7728, v7729, v7730, v7731, v7732, v7733)
  t714 = extract<7:0>(v8718)
  t715 = (0x2 * extract<7:0>(v8718))
  t716 = (0x3 * extract<7:0>(v8718))
  t717 = (0x4 * extract<7:0>(v8718))
  t718 = (0x5 * extract<7:0>(v8718))
  t719 = (0x6 * extract<7:0>(v8718))
  t720 = (0x7 * extract<7:0>(v8718))
  t721 = (0x8 * extract<7:0>(v8718))
  t722 = (0x9 * extract<7:0>(v8718))
  t723 = (0xa * extract<7:0>(v8718))
  t724 = (0xb * extract<7:0>(v8718))
  t725 = (0xc * extract<7:0>(v8718))
  t726 = (0xd * extract<7:0>(v8718))
  t727 = (0xe * extract<7:0>(v8718))
  t728 = (0xf * extract<7:0>(v8718))
  t729 = (0x10 * extract<7:0>(v8718))
  t730 = (0x11 * extract<7:0>(v8718))
  t731 = (0x12 * extract<7:0>(v8718))
  t732 = (0x13 * extract<7:0>(v8718))
  t733 = (0x14 * extract<7:0>(v8718))
  t734 = (0x15 * extract<7:0>(v8718))
  t735 = (0x16 * extract<7:0>(v8718))
  t736 = (0x17 * extract<7:0>(v8718))
  t737 = (0x18 * extract<7:0>(v8718))
  t738 = (0x19 * extract<7:0>(v8718))
  t739 = (0x1a * extract<7:0>(v8718))
  t740 = (0x1b * extract<7:0>(v8718))
  t741 = (0x1c * extract<7:0>(v8718))
  t742 = (0x1d * extract<7:0>(v8718))
  t743 = (0x1e * extract<7:0>(v8718))
  t744 = (0x1f * extract<7:0>(v8718))
  t745 = (0x20 * extract<7:0>(v8718))
  t746 = (0x21 * extract<7:0>(v8718))
  t747 = (0x22 * extract<7:0>(v8718))
  t748 = (0x23 * extract<7:0>(v8718))
  t749 = (0x24 * extract<7:0>(v8718))
  t750 = (0x25 * extract<7:0>(v8718))
  t751 = (0x26 * extract<7:0>(v8718))
  t752 = (0x27 * extract<7:0>(v8718))
  t753 = (0x28 * extract<7:0>(v8718))
  t754 = (0x29 * extract<7:0>(v8718))
  t755 = (0x2a * extract<7:0>(v8718))
  t756 = (0x2b * extract<7:0>(v8718))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181fae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140725a61: mov rbp, rsp
    rbp = v2770;

    // 0x140725a6b: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140725a77: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140725a86: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140725abc: sub r15, r8
    r15 = t1;

    // 0x140725abf: mov rcx, r15
    rcx = v2861;

    // 0x140725ac2: sub rcx, rax
    rcx = t2;

    // 0x140725acf: add r8, rcx
    r8 = t3;

    // 0x140725af4: imul rcx, rdi
    rcx = t4;

    // 0x140725b02: mov r10, rcx
    r10 = v2923;

    // 0x140725b05: mov rsi, rcx
    rsi = v2923;

    // 0x140725b08: xor r10, rax
    r10 = t5;

    // 0x140725b0b: imul r10, rax
    r10 = t6;

    // 0x140725b0f: mov rcx, r10
    rcx = v2940;

    // 0x140725b12: shr rcx, 0x3c
    rcx = t7;

    // 0x140725b16: mov r9, r10
    r9 = v2940;

    // 0x140725b19: shr r9, 0x20
    r9 = t8;

    // 0x140725b1d: shr r9, cl
    r9 = t9;

    // 0x140725b20: xor r9, r10
    r9 = t10;

    // 0x140725b2d: mov rdi, rsi
    rdi = v2931;

    // 0x140725b30: mov rbx, rsi
    rbx = v2931;

    // 0x140725b33: xor rbx, r11
    rbx = t11;

    // 0x140725b36: imul rbx, r11
    rbx = t12;

    // 0x140725b3a: mov rcx, rbx
    rcx = v2989;

    // 0x140725b3d: shr rcx, 0x3c
    rcx = t13;

    // 0x140725b41: mov rsi, rbx
    rsi = v2989;

    // 0x140725b44: shr rsi, 0x20
    rsi = t14;

    // 0x140725b48: shr rsi, cl
    rsi = t15;

    // 0x140725b4b: imul r9, rax
    r9 = t16;

    // 0x140725b4f: xor rsi, rbx
    rsi = t17;

    // 0x140725b52: imul rsi, r11
    rsi = t18;

    // 0x140725b60: mov r11, rdi
    r11 = v2978;

    // 0x140725b63: mov r14, rdi
    r14 = v2978;

    // 0x140725b6a: xor r11, rax
    r11 = t19;

    // 0x140725b6d: imul r11, rax
    r11 = t20;

    // 0x140725b71: mov rcx, r11
    rcx = v3057;

    // 0x140725b74: shr rcx, 0x3c
    rcx = t21;

    // 0x140725b78: mov rbx, r11
    rbx = v3057;

    // 0x140725b7b: shr rbx, 0x20
    rbx = t22;

    // 0x140725b7f: shr rbx, cl
    rbx = t23;

    // 0x140725b82: xor rbx, r11
    rbx = t24;

    // 0x140725b8f: xor r14, r11
    r14 = t25;

    // 0x140725b92: imul r14, r11
    r14 = t26;

    // 0x140725b96: mov rcx, r14
    rcx = v3102;

    // 0x140725b99: shr rcx, 0x3c
    rcx = t27;

    // 0x140725b9d: mov r13, r14
    r13 = v3102;

    // 0x140725ba0: shr r13, 0x20
    r13 = t28;

    // 0x140725ba4: shr r13, cl
    r13 = t29;

    // 0x140725ba7: imul rbx, rax
    rbx = t30;

    // 0x140725bab: xor r13, r14
    r13 = t31;

    // 0x140725bae: imul r13, r11
    r13 = t32;

    // 0x140725bb2: imul r8, qword ptr [rbp - 0x90]
    r8 = v2881;

    // 0x140725bba: mov r12, rdx
    r12 = v2818;

    // 0x140725bd4: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x140725bdb: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x140725be6: imul eax, ecx
    rax = t33;

    // 0x140725be9: imul r10d, eax, 0xc9763aab
    r10 = t34;

    // 0x140725bf8: xor r9, rsi
    r9 = t35;

    // 0x140725bfb: xor rbx, rsi
    rbx = t36;

    // 0x140725bfe: xor r13, rsi
    r13 = t37;

    // 0x140725c12: setne dl
    rdx = t38;

    // 0x140725c1c: sete cl
    rcx = t39;

    // 0x140725c1f: mov r14d, ecx
    r14 = t40;

    // 0x140725c37: setne cl
    rcx = t41;

    // 0x140725c41: sete bl
    rbx = t42;

    // 0x140725c58: setne dl
    rdx = t43;

    // 0x140725c62: sete cl
    rcx = t44;

    // 0x140725c86: mov rdx, rdi
    rdx = v3178;

    // 0x140725c89: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x140725c93: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x140725c9e: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x140725ca9: mov rax, qword ptr [rdi + 0xa8]
    rax = v2315;

    // 0x140725cb4: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x140725cc2: mov rax, qword ptr [rdi + 0xf0]
    rax = v2406;

    // 0x140725ccd: mov rax, qword ptr [rdi + 0xf8]
    rax = v2053;

    // 0x140725cdb: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x140725ce9: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x140725d13: mov rax, qword ptr [rbp - 0x18]
    rax = v2891;

    // 0x140725d17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2792;

    // 0x140725d1b: add rax, rdi
    rax = t45;

    // 0x140725d1e: mov r13, qword ptr [rdx + 0x150]
    r13 = v2403;

    // 0x140725d25: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x140725d2d: mov eax, ebx
    rax = t46;

    // 0x140725d2f: and al, cl
    rax = t47;

    // 0x140725d31: movzx eax, al
    rax = t48;

    // 0x140725d34: and eax, r14d
    rax = t49;

    // 0x140725d3b: lea ecx, [r11 + r10]
    rcx = t50;

    // 0x140725d3f: add ecx, 0x4f7e3af6
    rcx = t51;

    // 0x140725d56: imul rdx, rcx
    rdx = t52;

    // 0x140725d5a: mov rcx, r9
    rcx = v3392;

    // 0x140725d5d: add rcx, rdx
    rcx = t53;

    // 0x140725d60: imul rcx, rax
    rcx = t54;

    // 0x140725d6b: sub rdx, rcx
    rdx = t55;

    // 0x140725d75: add r13, rdx
    r13 = t56;

    // 0x140725d7f: add rsi, rdx
    rsi = t57;

    // 0x140725d93: imul rbx, qword ptr [rbp - 0xf0]
    rbx = t58;

    // 0x140725da5: and r14, rbx
    r14 = t59;

    // 0x140725da8: lea rax, [r8 + rbx]
    rax = v3709;

    // 0x140725db6: and rax, r13
    rax = t60;

    // 0x140725dbd: mov rdx, rbx
    rdx = v3709;

    // 0x140725dc0: shr rdx, 0x29
    rdx = t61;

    // 0x140725dc7: adc r8d, edx
    r8 = t62;

    // 0x140725dca: shl r8, 0x29
    r8 = t63;

    // 0x140725dce: or r8, rax
    r8 = t64;

    // 0x140725dd8: sub rax, r8
    rax = t65;

    // 0x140725ddb: mov r14, qword ptr [rbp - 0x90]
    r14 = v2846;

    // 0x140725de2: imul rax, r14
    rax = v3782;

    // 0x140725df7: sub r15, rcx
    r15 = t66;

    // 0x140725e04: add rax, r15
    rax = t67;

    // 0x140725e18: imul rax, r14
    rax = v3817;

    // 0x140725e1c: lea rcx, [rsi + rdi]
    rcx = t68;

    // 0x140725e24: mov rax, rsi
    rax = v3852;

    // 0x140725e2a: add rbx, rsi
    rbx = v3709;

    // 0x140725e2d: and rbx, r13
    rbx = t69;

    // 0x140725e37: adc esi, edx
    rsi = t70;

    // 0x140725e39: shl rsi, 0x29
    rsi = t71;

    // 0x140725e3d: or rsi, rbx
    rsi = t72;

    // 0x140725e40: add r11d, dword ptr [rbp - 0x70]
    r11 = t73;

    // 0x140725e44: lea ebx, [r8 + r11]
    rbx = t73;

    // 0x140725e48: add ebx, 0x4f7e3af6
    rbx = t74;

    // 0x140725e4e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3600;

    // 0x140725e55: mov eax, r15d
    rax = t51;

    // 0x140725e5b: mov r11d, ebx
    r11 = t74;

    // 0x140725e5e: sub ebx, eax
    rbx = t74;

    // 0x140725e60: sub ebx, eax
    rbx = t74;

    // 0x140725e6c: and r11d, ecx
    r11 = t75;

    // 0x140725e6f: and ebx, ecx
    rbx = t76;

    // 0x140725e78: mov rcx, r10
    rcx = v3992;

    // 0x140725e7b: sub rcx, rsi
    rcx = t77;

    // 0x140725e7e: imul rcx, r14
    rcx = v3996;

    // 0x140725e86: mov r13d, r15d
    r13 = t51;

    // 0x140725e89: shr r13d, 0x14
    r13 = t78;

    // 0x140725e9a: adc r13w, r8w
    r13 = t79;

    // 0x140725e9e: sub r13d, eax
    r13 = t80;

    // 0x140725ea1: shl r13d, 0x14
    r13 = t81;

    // 0x140725ea5: or r13d, ebx
    r13 = t82;

    // 0x140725eb3: sub rdi, r15
    rdi = t83;

    // 0x140725ec3: add rax, rdi
    rax = t84;

    // 0x140725ec6: mov r9, rdi
    r9 = v4098;

    // 0x140725ed3: add rcx, rax
    rcx = t85;

    // 0x140725ed6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3578;

    // 0x140725eda: imul rcx, rdi
    rcx = t86;

    // 0x140725ede: mov rsi, r10
    rsi = v3992;

    // 0x140725ee4: mov rax, rsi
    rax = v4143;

    // 0x140725ee7: sub rax, rcx
    rax = t87;

    // 0x140725eea: add rcx, r15
    rcx = t88;

    // 0x140725eed: imul rax, r14
    rax = v4153;

    // 0x140725f43: add rax, r9
    rax = t89;

    // 0x140725f50: add rcx, rax
    rcx = t90;

    // 0x140725f53: imul rcx, rdi
    rcx = t91;

    // 0x140725f57: mov rax, rsi
    rax = v4143;

    // 0x140725f5a: sub rax, rcx
    rax = t92;

    // 0x140725f5d: add rcx, r15
    rcx = t93;

    // 0x140725f60: imul rax, r14
    rax = v4298;

    // 0x140725f76: add rax, r9
    rax = t94;

    // 0x140725f83: add rcx, rax
    rcx = t95;

    // 0x140725f86: imul rcx, rdi
    rcx = t96;

    // 0x140725f8a: mov r11, rdi
    r11 = v4135;

    // 0x140725f8d: mov rax, rsi
    rax = v4143;

    // 0x140725f90: sub rax, rcx
    rax = t97;

    // 0x140725f93: add rcx, r15
    rcx = t98;

    // 0x140725f96: imul rax, r14
    rax = v4372;

    // 0x140725fd1: mov rdi, r12
    rdi = v3150;

    // 0x140725fd4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3454;

    // 0x140725fdb: mov rcx, r8
    rcx = v4455;

    // 0x140726001: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2891;

    // 0x140726005: add rcx, r9
    rcx = t99;

    // 0x140726008: imul rcx, r11
    rcx = t100;

    // 0x14072600c: mov r12, r11
    r12 = v4368;

    // 0x14072600f: mov rax, rsi
    rax = v4143;

    // 0x140726012: sub rax, rcx
    rax = t101;

    // 0x140726015: mov rdx, rcx
    rdx = v4503;

    // 0x140726018: mov r11, qword ptr [rbp - 0x98]
    r11 = v3506;

    // 0x14072601f: mov rcx, r11
    rcx = v4521;

    // 0x140726022: sub rcx, r15
    rcx = t102;

    // 0x140726025: sub rcx, rdx
    rcx = t103;

    // 0x140726028: add rdx, r15
    rdx = t104;

    // 0x14072602b: imul rax, r14
    rax = v4511;

    // 0x14072602f: mov r15, r14
    r15 = v3790;

    // 0x140726032: add rdx, rax
    rdx = t105;

    // 0x140726039: sub rcx, rax
    rcx = t106;

    // 0x140726089: add rcx, r10
    rcx = v4191;

    // 0x1407260b5: mov rbx, r8
    rbx = v4455;

    // 0x1407260d3: sub r11, rdx
    r11 = t107;

    // 0x1407260d6: add r11, rax
    r11 = t108;

    // 0x1407260e3: add rax, r11
    rax = t109;

    // 0x1407260e6: mov r8, rax
    r8 = v4776;

    // 0x1407260e9: mov r14, qword ptr [rbp - 0x10]
    r14 = v3827;

    // 0x1407260ed: add r14, r9
    r14 = t110;

    // 0x1407260fd: add rcx, r9
    rcx = t111;

    // 0x14072610a: add rax, rcx
    rax = t112;

    // 0x14072610d: imul r14, r12
    r14 = t113;

    // 0x140726111: mov rcx, rsi
    rcx = v4143;

    // 0x140726114: sub rcx, r14
    rcx = t114;

    // 0x140726117: mov r10, rcx
    r10 = v4829;

    // 0x140726121: add r14, rcx
    r14 = t115;

    // 0x140726128: mov r11, qword ptr [rbp - 0x60]
    r11 = v3441;

    // 0x14072612f: imul rax, r12
    rax = t116;

    // 0x140726143: sub rcx, rax
    rcx = t117;

    // 0x140726150: add rdx, rcx
    rdx = t118;

    // 0x140726153: imul r10, r15
    r10 = v4837;

    // 0x140726181: imul rdx, r15
    rdx = v4901;

    // 0x1407261aa: mov r9, rdi
    r9 = v4453;

    // 0x1407261b0: sub rcx, rax
    rcx = t119;

    // 0x1407261b3: add rax, rdx
    rax = t120;

    // 0x1407261b6: sub rcx, rdx
    rcx = t121;

    // 0x1407261b9: sub rsi, rax
    rsi = t122;

    // 0x1407261bc: add rax, rbp
    rax = t123;

    // 0x1407261bf: add rax, -0x1d0
    rax = t124;

    // 0x1407261c9: add rax, rsi
    rax = v5056;

    // 0x1407261d3: sub rcx, rsi
    rcx = v5032;

    // 0x1407261e0: add rax, rcx
    rax = t125;

    // 0x1407261e3: mov rdi, rax
    rdi = v5097;

    // 0x1407261e6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3467;

    // 0x1407261ea: mov rcx, rsi
    rcx = v5107;

    // 0x1407261fb: mov rax, rcx
    rax = v5111;

    // 0x140726201: mov r8, rax
    r8 = v5122;

    // 0x140726236: add rax, r8
    rax = v5127;

    // 0x140726245: add rcx, rax
    rcx = v5204;

    // 0x140726255: add rsi, rsi
    rsi = v5216;

    // 0x140726258: mov rdi, rcx
    rdi = v5206;

    // 0x14072625b: sub rcx, rsi
    rcx = v5206;

    // 0x14072625e: mov rsi, rax
    rsi = v5188;

    // 0x140726274: mov r8, rax
    r8 = v5188;

    // 0x1407262b2: mov r11, r9
    r11 = v5006;

    // 0x1407262b5: mov rcx, rbx
    rcx = v4726;

    // 0x1407262b8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3428;

    // 0x1407262bc: sub rcx, rsi
    rcx = t126;

    // 0x1407262bf: add rcx, rax
    rcx = t127;

    // 0x1407262c2: mov rax, rdx
    rax = v5350;

    // 0x1407262c5: sub rax, rsi
    rax = t128;

    // 0x1407262c8: imul rax, r15
    rax = v5401;

    // 0x1407262cc: add rsi, rax
    rsi = t129;

    // 0x1407262cf: sub rcx, rax
    rcx = t130;

    // 0x1407262dc: add r14, rcx
    r14 = t131;

    // 0x1407262ed: mov rax, qword ptr [rbp - 0x68]
    rax = v2978;

    // 0x1407262f1: xor rax, rdi
    rax = t132;

    // 0x1407262f4: imul rax, rdi
    rax = t133;

    // 0x1407262f8: mov rcx, rax
    rcx = v5454;

    // 0x1407262fb: shr rcx, 0x3c
    rcx = t134;

    // 0x1407262ff: mov rdx, rax
    rdx = v5454;

    // 0x140726302: shr rdx, 0x20
    rdx = t135;

    // 0x140726306: shr rdx, cl
    rdx = t136;

    // 0x140726309: add r14, rsi
    r14 = v5413;

    // 0x14072630c: xor rdx, rax
    rdx = t137;

    // 0x14072630f: imul rdx, rdi
    rdx = t138;

    // 0x140726313: xor rdx, qword ptr [rbp - 0x20]
    rdx = t139;

    // 0x140726317: mov r12, rdx
    r12 = v5502;

    // 0x14072632b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3506;

    // 0x140726332: mov r8, rdx
    r8 = v5524;

    // 0x140726335: xor r8, rdi
    r8 = t140;

    // 0x140726338: imul r8, rdi
    r8 = t141;

    // 0x14072633c: mov rcx, r8
    rcx = v5535;

    // 0x14072633f: shr rcx, 0x3c
    rcx = t142;

    // 0x140726343: mov rsi, r8
    rsi = v5535;

    // 0x140726346: shr rsi, 0x20
    rsi = t143;

    // 0x14072634a: shr rsi, cl
    rsi = t144;

    // 0x140726357: mov r10, rdx
    r10 = v5524;

    // 0x14072635a: mov rax, rdx
    rax = v5524;

    // 0x14072635d: xor r10, r9
    r10 = t145;

    // 0x140726360: imul r10, r9
    r10 = t146;

    // 0x140726364: mov rcx, r10
    rcx = v5577;

    // 0x140726367: shr rcx, 0x3c
    rcx = t147;

    // 0x14072636b: mov rbx, r10
    rbx = v5577;

    // 0x14072636e: shr rbx, 0x20
    rbx = t148;

    // 0x140726372: shr rbx, cl
    rbx = t149;

    // 0x140726375: xor rsi, r8
    rsi = t150;

    // 0x140726378: imul rsi, rdi
    rsi = t151;

    // 0x14072637c: xor rbx, r10
    rbx = t152;

    // 0x14072637f: imul rbx, r9
    rbx = t153;

    // 0x14072638d: add r8, r12
    r8 = t154;

    // 0x140726390: imul r8, qword ptr [rbp - 0x30]
    r8 = t155;

    // 0x14072639f: mov rdx, r15
    rdx = v4553;

    // 0x1407263b2: sub rdi, r8
    rdi = t156;

    // 0x1407263b5: imul rdi, rcx
    rdi = v5677;

    // 0x1407263b9: xor rbx, rsi
    rbx = t157;

    // 0x1407263c9: sete r12b
    r12 = t158;

    // 0x1407263db: mov r10, rax
    r10 = v5568;

    // 0x1407263de: mov r15, rax
    r15 = v5568;

    // 0x1407263e1: xor r10, r9
    r10 = t159;

    // 0x1407263e4: imul r10, r9
    r10 = t160;

    // 0x1407263e8: mov rcx, r10
    rcx = v5725;

    // 0x1407263eb: shr rcx, 0x3c
    rcx = t161;

    // 0x1407263ef: mov rbx, r10
    rbx = v5725;

    // 0x1407263f2: shr rbx, 0x20
    rbx = t162;

    // 0x1407263f6: shr rbx, cl
    rbx = t163;

    // 0x1407263f9: xor rbx, r10
    rbx = t164;

    // 0x1407263fc: imul rbx, r9
    rbx = t165;

    // 0x140726400: xor rbx, rsi
    rbx = t166;

    // 0x140726410: sete al
    rax = t167;

    // 0x140726420: mov r10, r15
    r10 = v5716;

    // 0x140726423: mov r13, r15
    r13 = v5716;

    // 0x140726426: xor r10, r9
    r10 = t168;

    // 0x140726429: imul r10, r9
    r10 = t169;

    // 0x14072642d: mov rcx, r10
    rcx = v5801;

    // 0x140726430: shr rcx, 0x3c
    rcx = t170;

    // 0x140726434: mov r15, r10
    r15 = v5801;

    // 0x140726437: shr r15, 0x20
    r15 = t171;

    // 0x14072643b: shr r15, cl
    r15 = t172;

    // 0x14072643e: xor r15, r10
    r15 = t173;

    // 0x140726441: imul r15, r9
    r15 = t174;

    // 0x140726445: mov ebx, r12d
    rbx = t175;

    // 0x140726448: and bl, al
    rbx = t176;

    // 0x14072644a: and bl, dl
    rbx = t177;

    // 0x14072644c: xor r15, rsi
    r15 = t178;

    // 0x14072645e: sete al
    rax = t179;

    // 0x140726461: mov edx, eax
    rdx = t180;

    // 0x140726473: mov r10, r13
    r10 = v5792;

    // 0x140726476: xor r10, r9
    r10 = t181;

    // 0x140726479: imul r10, r9
    r10 = t182;

    // 0x14072647d: mov rcx, r10
    rcx = v5905;

    // 0x140726480: shr rcx, 0x3c
    rcx = t183;

    // 0x140726484: mov rax, r10
    rax = v5905;

    // 0x140726487: shr rax, 0x20
    rax = t184;

    // 0x14072648b: shr rax, cl
    rax = t185;

    // 0x14072648e: xor rax, r10
    rax = t186;

    // 0x140726491: imul rax, r9
    rax = t187;

    // 0x140726495: xor rax, rsi
    rax = t188;

    // 0x14072649f: add rdi, r8
    rdi = t189;

    // 0x1407264a2: mov rcx, rax
    rcx = v5945;

    // 0x1407264a5: sub rcx, rdi
    rcx = t190;

    // 0x1407264b2: add rsi, rcx
    rsi = t191;

    // 0x1407264b5: movzx eax, bl
    rax = t192;

    // 0x1407264b8: and eax, edx
    rax = t193;

    // 0x1407264c1: imul rsi, rax
    rsi = t194;

    // 0x1407264c5: add rsi, rdi
    rsi = t195;

    // 0x1407264c8: mov rax, rsi
    rax = v6018;

    // 0x1407264d5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3467;

    // 0x1407264d9: mov r10, rsi
    r10 = v6030;

    // 0x1407264dc: xor r10, r9
    r10 = v6028;

    // 0x1407264e3: mov rcx, r10
    rcx = v6041;

    // 0x1407264ea: mov rdi, r10
    rdi = v6041;

    // 0x1407264fe: mov r15, rsi
    r15 = v6030;

    // 0x140726501: xor r15, rbx
    r15 = v6070;

    // 0x140726508: mov rcx, r15
    rcx = v6081;

    // 0x14072650f: mov r8, r15
    r8 = v6081;

    // 0x140726516: shr r8, cl
    r8 = v6096;

    // 0x14072652a: mov r13, qword ptr [rbp - 0x18]
    r13 = v4984;

    // 0x14072653b: sub rdx, rax
    rdx = t196;

    // 0x14072653e: mov r15, rax
    r15 = v6026;

    // 0x140726577: mov r10, rsi
    r10 = v6030;

    // 0x14072657a: xor r10, rdi
    r10 = v6197;

    // 0x140726581: mov rcx, r10
    rcx = v6208;

    // 0x140726588: mov rbx, r10
    rbx = v6208;

    // 0x140726595: mov rax, qword ptr [rbp - 0x50]
    rax = v4555;

    // 0x140726599: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4584;

    // 0x1407265c6: mov r10, rsi
    r10 = v6030;

    // 0x1407265c9: xor r10, rdi
    r10 = v6294;

    // 0x1407265d0: mov rcx, r10
    rcx = v6305;

    // 0x1407265d7: mov r11, r10
    r11 = v6305;

    // 0x1407265e1: mov rax, qword ptr [rbp - 0x78]
    rax = v4728;

    // 0x1407265e5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4841;

    // 0x1407265e9: mov r9, qword ptr [rbp - 0x120]
    r9 = v4909;

    // 0x1407265fb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4924;

    // 0x140726622: sete r12b
    r12 = t197;

    // 0x140726634: mov r11, rsi
    r11 = v6030;

    // 0x140726637: xor r11, r10
    r11 = v6398;

    // 0x14072663e: mov rcx, r11
    rcx = v6409;

    // 0x140726645: mov rax, r11
    rax = v6409;

    // 0x14072664c: shr rax, cl
    rax = v6424;

    // 0x14072664f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5068;

    // 0x140726656: mov r9, qword ptr [rbp - 0x108]
    r9 = v5146;

    // 0x14072666f: sub rax, r15
    rax = t198;

    // 0x140726672: mov rdi, r15
    rdi = v6153;

    // 0x140726683: sub rax, rdx
    rax = v6482;

    // 0x140726690: mov rbx, rsi
    rbx = v6030;

    // 0x140726693: xor rbx, r10
    rbx = v6522;

    // 0x14072669a: mov rcx, rbx
    rcx = v6533;

    // 0x1407266a1: mov r8, rbx
    r8 = v6533;

    // 0x1407266a8: shr r8, cl
    r8 = v6548;

    // 0x1407266b5: add r9, rax
    r9 = t199;

    // 0x1407266c9: mov r10, rsi
    r10 = v6030;

    // 0x1407266cc: xor r10, rax
    r10 = v6583;

    // 0x1407266d3: mov rcx, r10
    rcx = v6594;

    // 0x1407266da: mov r14, r10
    r14 = v6594;

    // 0x140726705: mov rbx, rsi
    rbx = v6030;

    // 0x140726708: xor rbx, r10
    rbx = v6650;

    // 0x14072670f: mov rcx, rbx
    rcx = v6661;

    // 0x140726716: mov r8, rbx
    r8 = v6661;

    // 0x140726734: mov rbx, rsi
    rbx = v6030;

    // 0x140726737: xor rbx, r10
    rbx = v6708;

    // 0x14072673e: mov rcx, rbx
    rcx = v6719;

    // 0x140726745: mov r15, rbx
    r15 = v6719;

    // 0x140726791: add r15, rdi
    r15 = v6490;

    // 0x140726794: mov rax, qword ptr [rbp - 0x28]
    rax = v4442;

    // 0x14072679a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5377;

    // 0x1407267ad: sub r8, r15
    r8 = t200;

    // 0x1407267b0: add r15, qword ptr [rbp - 0xb0]
    r15 = t201;

    // 0x1407267c2: add r15, r8
    r15 = v6864;

    // 0x1407267d9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3578;

    // 0x1407267dd: mov rdi, rsi
    rdi = v6030;

    // 0x1407267f2: add r13, rsi
    r13 = v6030;

    // 0x1407267f9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3493;

    // 0x140726800: sub rsi, rdi
    rsi = v6963;

    // 0x14072680d: mov rdx, rdi
    rdx = v6926;

    // 0x140726810: xor rdx, r10
    rdx = v6973;

    // 0x140726817: mov rcx, rdx
    rcx = v6984;

    // 0x14072681e: mov rax, rdx
    rax = v6984;

    // 0x140726834: or r12, r11
    r12 = v7022;

    // 0x140726837: imul rsi, r12
    rsi = v6965;

    // 0x14072683b: add rsi, rdi
    rsi = v7036;

    // 0x14072684f: sub rax, qword ptr [rbp - 0xf8]
    rax = t202;

    // 0x140726856: sub rax, qword ptr [rbp - 0x100]
    rax = v7077;

    // 0x14072685d: sub rax, r9
    rax = v7085;

    // 0x140726860: sub rax, r8
    rax = v7093;

    // 0x14072686d: add rcx, rax
    rcx = t203;

    // 0x140726870: mov rsi, r11
    rsi = v7013;

    // 0x140726877: add rcx, r15
    rcx = v6889;

    // 0x14072687a: mov r11, rcx
    r11 = v7125;

    // 0x14072688b: imul rax, qword ptr [rbp - 0xe0]
    rax = t204;

    // 0x140726893: mov r10, qword ptr [rbp - 0x160]
    r10 = v3650;

    // 0x14072689a: add r10, qword ptr [rbp - 0x1a0]
    r10 = t205;

    // 0x1407268a1: add rax, qword ptr [rbp - 0x170]
    rax = t206;

    // 0x1407268a8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3669;

    // 0x1407268af: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5657;

    // 0x1407268b3: imul rcx, rdi
    rcx = v7170;

    // 0x1407268b7: sub r10, rcx
    r10 = t207;

    // 0x1407268ba: mov r9, qword ptr [rbp - 0x178]
    r9 = v3688;

    // 0x1407268c1: sub r9, rcx
    r9 = t208;

    // 0x1407268c4: add rax, rcx
    rax = t209;

    // 0x1407268c7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6809;

    // 0x1407268cb: or rcx, qword ptr [rbp - 0x68]
    rcx = v6155;

    // 0x1407268cf: mov r14, qword ptr [rbp - 0x20]
    r14 = v6872;

    // 0x1407268d3: mov rdx, r14
    rdx = v7213;

    // 0x1407268d6: or rdx, rsi
    rdx = v7119;

    // 0x1407268d9: mov r15, rsi
    r15 = v7119;

    // 0x1407268e0: or rdx, rcx
    rdx = v7206;

    // 0x1407268e3: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5996;

    // 0x1407268ea: or rcx, r8
    rcx = v7244;

    // 0x1407268ed: mov rsi, r10
    rsi = v7178;

    // 0x1407268f0: imul rsi, rcx
    rsi = t210;

    // 0x1407268f4: sub r9, rsi
    r9 = t211;

    // 0x1407268f7: sub r10, rsi
    r10 = t212;

    // 0x1407268fa: add rax, rsi
    rax = t213;

    // 0x140726901: sub r10, r9
    r10 = v7267;

    // 0x140726904: add rax, r9
    rax = v7275;

    // 0x14072690b: add rax, r10
    rax = v7295;

    // 0x14072690e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x14072691c: mov r15, qword ptr [rbp - 0x188]
    r15 = v3415;

    // 0x140726923: mov rax, qword ptr [rbp - 0x180]
    rax = v3480;

    // 0x14072692a: sub r15, rax
    r15 = t214;

    // 0x14072692d: imul r15, r12
    r15 = v7343;

    // 0x140726931: add r15, rax
    r15 = t215;

    // 0x140726942: mov rax, qword ptr [rbp - 0x60]
    rax = v5350;

    // 0x140726946: add rax, rsi
    rax = v7369;

    // 0x140726949: imul rax, rdi
    rax = v7371;

    // 0x14072694d: mov r10, rdi
    r10 = v7172;

    // 0x140726950: add r13, rax
    r13 = v7379;

    // 0x140726956: or rdx, r8
    rdx = v7244;

    // 0x140726959: mov rdi, r8
    rdi = v7244;

    // 0x14072695c: imul rsi, rdx
    rsi = t216;

    // 0x140726960: add rsi, r13
    rsi = t217;

    // 0x140726963: mov r11, qword ptr [rbp - 0x190]
    r11 = v3532;

    // 0x140726971: mov rbx, qword ptr [rbp - 0x198]
    rbx = v3519;

    // 0x140726995: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3312;

    // 0x14072699c: or rdx, qword ptr [rbp - 0x1b0]
    rdx = t218;

    // 0x1407269a3: mov r14, qword ptr [rbp - 0x90]
    r14 = v2846;

    // 0x1407269b3: mov r8, qword ptr [rbp - 0x88]
    r8 = v5377;

    // 0x1407269c0: or rax, rdx
    rax = t219;

    // 0x1407269c3: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3355;

    // 0x1407269ca: or rdx, rdi
    rdx = t220;

    // 0x1407269cd: or rdx, rax
    rdx = t221;

    // 0x1407269d0: mov r9, rdx
    r9 = v7516;

    // 0x1407269d3: mov rax, rdx
    rax = v7516;

    // 0x1407269d6: imul r9, rbx
    r9 = t222;

    // 0x1407269da: mul r11
    rax = t223;
    rdx = t224;

    // 0x1407269dd: add rdx, r9
    rdx = t225;

    // 0x1407269e0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4442;

    // 0x1407269e7: mov r8, qword ptr [rbp - 0x148]
    r8 = v4623;

    // 0x1407269ee: sub r8, rax
    r8 = t226;

    // 0x1407269f1: mov r9, qword ptr [rbp - 0x150]
    r9 = v4642;

    // 0x1407269f8: sbb r9, rdx
    r9 = t227;

    // 0x1407269ff: mov r13, r9
    r13 = v7573;

    // 0x140726a06: sub r11, rax
    r11 = t228;

    // 0x140726a09: mov r9, rbx
    r9 = v7454;

    // 0x140726a0c: sbb r9, rdx
    r9 = t229;

    // 0x140726a0f: sub r11, r8
    r11 = v7583;

    // 0x140726a12: sbb r9, r13
    r9 = t230;

    // 0x140726a15: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7119;

    // 0x140726a21: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4191;

    // 0x140726a28: add rdi, rax
    rdi = t231;

    // 0x140726a2b: adc rdx, qword ptr [rbp - 0x70]
    rdx = t232;

    // 0x140726a2f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x140726a3b: add rdi, r8
    rdi = v7629;

    // 0x140726a3e: adc rdx, r13
    rdx = t233;

    // 0x140726a49: add rdi, r11
    rdi = v7658;

    // 0x140726a4c: adc rdx, r9
    rdx = t234;

    // 0x140726a4f: mov rax, qword ptr [rbp - 0xa0]
    rax = v7040;

    // 0x140726a78: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2805;

    // 0x140726a7f: sub rax, rsi
    rax = t235;

    // 0x140726a82: imul rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x140726a91: sub rdx, rax
    rdx = t237;

    // 0x140726a94: mov r9, qword ptr [rbp - 0x98]
    r9 = v3506;

    // 0x140726a9b: add r9, rdx
    r9 = t238;

    // 0x140726a9e: sub r9, rsi
    r9 = t239;

    // 0x140726aa1: add rax, rsi
    rax = t240;

    // 0x140726aa4: or rcx, r10
    rcx = t241;

    // 0x140726aa7: imul rcx, rdx
    rcx = t242;

    // 0x140726aab: mov rsi, r9
    rsi = v7772;

    // 0x140726aae: sub rsi, rcx
    rsi = t243;

    // 0x140726ab1: sub rdx, rcx
    rdx = t244;

    // 0x140726ab4: add rax, rcx
    rax = t245;

    // 0x140726abc: sub rdx, rsi
    rdx = v7809;

    // 0x140726abf: add rax, rsi
    rax = v7817;

    // 0x140726acc: add rcx, rax
    rcx = t246;

    // 0x140726ad3: add rcx, rdx
    rcx = v7847;

    // 0x140726ae8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3402;

    // 0x140726af2: mov cl, 0x87
    rcx = t247;

    // 0x140726af4: sub cl, r9b
    rcx = t248;

    // 0x140726af7: mov r11d, dword ptr [rbp - 0xbc]
    r11 = t249;

    // 0x140726afe: mov eax, r11d
    rax = t249;

    // 0x140726b01: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v3368;

    // 0x140726b08: and al, r10b
    rax = t250;

    // 0x140726b0b: mov bl, byte ptr [rbp - 3]
    rbx = t251;

    // 0x140726b0e: and al, bl
    rax = t252;

    // 0x140726b10: mul cl
    rax = t253;

    // 0x140726b12: mov ecx, eax
    rcx = t254;

    // 0x140726b14: mov esi, dword ptr [rbp - 0xb8]
    rsi = t255;

    // 0x140726b1a: and sil, byte ptr [rbp - 1]
    rsi = t256;

    // 0x140726b1e: and r14b, byte ptr [rbp - 2]
    r14 = t257;

    // 0x140726b22: and r14b, sil
    r14 = t258;

    // 0x140726b32: add rsi, qword ptr [rbp - 0x130]
    rsi = t259;

    // 0x140726b39: add cl, r9b
    rcx = t260;

    // 0x140726b3c: mov edx, esi
    rdx = t261;

    // 0x140726b3e: sub dl, cl
    rdx = t262;

    // 0x140726b40: mov eax, r14d
    rax = t263;

    // 0x140726b43: mul dl
    rax = t264;

    // 0x140726b45: mov edx, eax
    rdx = t265;

    // 0x140726b47: mov eax, ebx
    rax = t266;

    // 0x140726b49: and al, r11b
    rax = t267;

    // 0x140726b4c: movzx eax, al
    rax = t268;

    // 0x140726b4f: and r10d, eax
    r10 = t269;

    // 0x140726b63: imul r10, rax
    r10 = t270;

    // 0x140726b67: mov rax, r10
    rax = v8040;

    // 0x140726b6a: add rax, r9
    rax = t271;

    // 0x140726b6d: shr rsi, 8
    rsi = t272;

    // 0x140726b71: sub rsi, rax
    rsi = t273;

    // 0x140726b74: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5996;

    // 0x140726b7b: imul rsi, r8
    rsi = t274;

    // 0x140726b7f: add rsi, rax
    rsi = t275;

    // 0x140726b8f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4984;

    // 0x140726b93: mov r10, qword ptr [rbp - 0x88]
    r10 = v5377;

    // 0x140726ba4: sub r9, rsi
    r9 = t276;

    // 0x140726bb8: mov r11b, byte ptr [rbp - 0x50]
    r11 = t277;

    // 0x140726bc2: mov ebx, r11d
    rbx = t278;

    // 0x140726bc5: and bl, dil
    rbx = t279;

    // 0x140726bcf: mov r15, rsi
    r15 = v8075;

    // 0x140726bd2: neg r15
    r15 = t280;

    // 0x140726bd5: sub r15, r9
    r15 = v8175;

    // 0x140726be2: add r13, r15
    r13 = t281;

    // 0x140726be9: add r9, rsi
    r9 = v8075;

    // 0x140726bec: add r9, r13
    r9 = v8205;

    // 0x140726bef: add dl, cl
    rdx = t282;

    // 0x140726bf1: and bl, r10b
    rbx = t279;

    // 0x140726bf4: sub al, dl
    rax = t283;

    // 0x140726bf6: mov ecx, edx
    rcx = t284;

    // 0x140726bf8: neg cl
    rcx = t285;

    // 0x140726bfa: mov r10, qword ptr [rbp - 0x68]
    r10 = v6155;

    // 0x140726c01: sub cl, al
    rcx = t285;

    // 0x140726c03: add dl, al
    rdx = t282;

    // 0x140726c05: add cl, 0x34
    rcx = t286;

    // 0x140726c0b: mov eax, ecx
    rax = t287;

    // 0x140726c0d: mul sil
    rax = t288;

    // 0x140726c10: add dl, al
    rdx = t282;

    // 0x140726c1a: mov rax, r9
    rax = v8213;

    // 0x140726c1d: shr rax, 0x30
    rax = t289;

    // 0x140726c31: shr r9, 0x20
    r9 = t290;

    // 0x140726c55: mov r11, qword ptr [rbp - 0x10]
    r11 = v6809;

    // 0x140726c67: add rcx, rax
    rcx = v8362;

    // 0x140726c72: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5502;

    // 0x140726c79: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6464;

    // 0x140726c7d: sub rdx, rcx
    rdx = t291;

    // 0x140726c8a: add rax, rdx
    rax = t292;

    // 0x140726c8d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t293;

    // 0x140726c94: mov rdx, rcx
    rdx = v8405;

    // 0x140726ca1: add rcx, rdx
    rcx = t294;

    // 0x140726ca8: add rcx, rax
    rcx = v8417;

    // 0x140726cbd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3578;

    // 0x140726cc1: imul rax, rcx
    rax = t295;

    // 0x140726ccf: imul rdx, rcx
    rdx = t296;

    // 0x140726cdd: add rcx, rdx
    rcx = t297;

    // 0x140726ce0: imul rcx, qword ptr [rbp - 0x58]
    rcx = v8464;

    // 0x140726ce5: sub rdx, rcx
    rdx = t298;

    // 0x140726cf2: add rsi, rdx
    rsi = t299;

    // 0x140726cf5: imul rsi, r8
    rsi = t300;

    // 0x140726cf9: sub rdx, rsi
    rdx = t301;

    // 0x140726d06: add rdi, rdx
    rdi = t302;

    // 0x140726d0d: sub rdx, rdi
    rdx = v8498;

    // 0x140726d1a: add r9, rdx
    r9 = t303;

    // 0x140726d21: sub rdx, r9
    rdx = v8520;

    // 0x140726d2e: add r10, rdx
    r10 = t304;

    // 0x140726d36: sub rdx, r10
    rdx = v8542;

    // 0x140726d43: add r11, rdx
    r11 = t305;

    // 0x140726d4b: add rax, qword ptr [rbp - 0xe8]
    rax = t306;

    // 0x140726d52: add rax, rcx
    rax = t307;

    // 0x140726d55: add rax, rsi
    rax = t308;

    // 0x140726d58: add rax, rdi
    rax = v8602;

    // 0x140726d5b: add rax, r9
    rax = v8610;

    // 0x140726d5e: add rax, r10
    rax = v8618;

    // 0x140726d61: add rax, r11
    rax = v8626;

    // 0x140726d6e: add rcx, rax
    rcx = t309;

    // 0x140726d71: add rcx, qword ptr [rbp - 0x40]
    rcx = t310;

    // 0x140726d7c: pop rbp
    rbp = v2057;

    // 0x1403cfae6: mov rsp, r12
    rsp = v7645;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7307;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7355;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7414;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7701;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t311;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7859;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cfaf6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x1403afcdd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181fbf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181fd0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140725a60: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140725a73: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140725a7f: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t403;
    *(uint8_t*)0x7fff001fed46 = t404;
    *(uint8_t*)0x7fff001fed45 = t405;
    *(uint8_t*)0x7fff001fed44 = t406;
    *(uint8_t*)0x7fff001fed43 = t407;
    *(uint8_t*)0x7fff001fed42 = t408;
    *(uint8_t*)0x7fff001fed41 = t409;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140725aa7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4351eaf10ba3f950;

    // 0x140725aae: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2846;

    // 0x140725adf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140725ae3: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140725b66: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t410;
    *(uint8_t*)0x7fff001fedce = t411;
    *(uint8_t*)0x7fff001fedcd = t412;
    *(uint8_t*)0x7fff001fedcc = t413;
    *(uint8_t*)0x7fff001fedcb = t414;
    *(uint8_t*)0x7fff001fedca = t415;
    *(uint8_t*)0x7fff001fedc9 = t416;
    *(uint64_t*)0x7fff001fedc8 = v2978;

    // 0x140725bdf: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t417;
    *(uint8_t*)0x7fff001fec96 = t418;
    *(uint8_t*)0x7fff001fec95 = t419;
    *(uint8_t*)0x7fff001fec94 = t420;
    *(uint8_t*)0x7fff001fec93 = t421;
    *(uint8_t*)0x7fff001fec92 = t422;
    *(uint8_t*)0x7fff001fec91 = t423;
    *(uint64_t*)0x7fff001fec90 = v3180;

    // 0x140725be6: imul eax, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x140725be9: imul r10d, eax, 0xc9763aab
    *(bytes<0>*)<sym> = t425;

    // 0x140725bf0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t426;
    *(uint8_t*)0x7fff001fedc6 = t427;
    *(uint8_t*)0x7fff001fedc5 = t428;
    *(uint8_t*)0x7fff001fedc4 = t429;
    *(uint8_t*)0x7fff001fedc3 = t430;
    *(uint8_t*)0x7fff001fedc2 = t431;
    *(uint8_t*)0x7fff001fedc1 = t432;
    *(uint64_t*)0x7fff001fedc0 = v3199;

    // 0x140725bf4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v3029;

    // 0x140725c0f: cmp r13, rax
    *(bytes<0>*)<sym> = t440;

    // 0x140725c15: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3270;

    // 0x140725c1f: mov r14d, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x140725c22: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t442;
    *(uint32_t*)0x7fff001fed74 = t441;

    // 0x140725c34: cmp rbx, rax
    *(bytes<0>*)<sym> = t443;

    // 0x140725c3a: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3312;

    // 0x140725c44: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t444;
    *(uint8_t*)0x7fff001fee2d = t444;

    // 0x140725c55: cmp r9, rax
    *(bytes<0>*)<sym> = t445;

    // 0x140725c5b: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3355;

    // 0x140725c65: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3368;

    // 0x140725c8c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7c;
    *(uint8_t*)0x7fff001fed86 = 0x92;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0x13;
    *(uint8_t*)0x7fff001fed83 = 0xb4;
    *(uint8_t*)0x7fff001fed82 = 0x33;
    *(uint8_t*)0x7fff001fed81 = 0x13;
    *(uint64_t*)0x7fff001fed80 = v3402;

    // 0x140725c97: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t446;
    *(uint8_t*)0x7fff001fecae = t447;
    *(uint8_t*)0x7fff001fecad = t448;
    *(uint8_t*)0x7fff001fecac = t449;
    *(uint8_t*)0x7fff001fecab = t450;
    *(uint8_t*)0x7fff001fecaa = t451;
    *(uint8_t*)0x7fff001feca9 = t452;
    *(uint64_t*)0x7fff001feca8 = v3415;

    // 0x140725ca5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v3428;

    // 0x140725cb0: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3441;

    // 0x140725cbb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3454;

    // 0x140725cc9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3467;

    // 0x140725cd4: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t460;
    *(uint8_t*)0x7fff001fecb6 = t461;
    *(uint8_t*)0x7fff001fecb5 = t462;
    *(uint8_t*)0x7fff001fecb4 = t463;
    *(uint8_t*)0x7fff001fecb3 = t464;
    *(uint8_t*)0x7fff001fecb2 = t465;
    *(uint8_t*)0x7fff001fecb1 = t466;
    *(uint64_t*)0x7fff001fecb0 = v3480;

    // 0x140725ce2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t467;
    *(uint8_t*)0x7fff001fed96 = t468;
    *(uint8_t*)0x7fff001fed95 = t469;
    *(uint8_t*)0x7fff001fed94 = t470;
    *(uint8_t*)0x7fff001fed93 = t471;
    *(uint8_t*)0x7fff001fed92 = t472;
    *(uint8_t*)0x7fff001fed91 = t473;
    *(uint64_t*)0x7fff001fed90 = v3493;

    // 0x140725cf0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t474;
    *(uint8_t*)0x7fff001fed9e = t475;
    *(uint8_t*)0x7fff001fed9d = t476;
    *(uint8_t*)0x7fff001fed9c = t477;
    *(uint8_t*)0x7fff001fed9b = t478;
    *(uint8_t*)0x7fff001fed9a = t479;
    *(uint8_t*)0x7fff001fed99 = t480;
    *(uint64_t*)0x7fff001fed98 = v3506;

    // 0x140725cfe: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3519;

    // 0x140725d0c: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3532;

    // 0x140725d2d: mov eax, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x140725d31: movzx eax, al
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x140725d34: and eax, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x140725d37: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t485;
    *(uint8_t*)0x7fff001fee06 = t486;
    *(uint8_t*)0x7fff001fee05 = t487;
    *(uint8_t*)0x7fff001fee04 = t488;
    *(uint8_t*)0x7fff001fee03 = t489;
    *(uint8_t*)0x7fff001fee02 = t490;
    *(uint8_t*)0x7fff001fee01 = t491;
    *(uint64_t*)0x7fff001fee00 = v3578;

    // 0x140725d3b: lea ecx, [r11 + r10]
    *(bytes<0>*)<sym> = t492;

    // 0x140725d3f: add ecx, 0x4f7e3af6
    *(bytes<0>*)<sym> = t493;

    // 0x140725d45: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t494;
    *(uint8_t*)0x7fff001fed56 = t495;
    *(uint8_t*)0x7fff001fed55 = t496;
    *(uint8_t*)0x7fff001fed54 = t497;
    *(uint8_t*)0x7fff001fed53 = t498;
    *(uint8_t*)0x7fff001fed52 = t499;
    *(uint8_t*)0x7fff001fed51 = t500;
    *(uint64_t*)0x7fff001fed50 = v3600;

    // 0x140725d64: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t501;
    *(uint8_t*)0x7fff001fecc6 = t502;
    *(uint8_t*)0x7fff001fecc5 = t503;
    *(uint8_t*)0x7fff001fecc4 = t504;
    *(uint8_t*)0x7fff001fecc3 = t505;
    *(uint8_t*)0x7fff001fecc2 = t506;
    *(uint8_t*)0x7fff001fecc1 = t507;
    *(uint64_t*)0x7fff001fecc0 = v3635;

    // 0x140725d6e: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t508;
    *(uint8_t*)0x7fff001fecd6 = t509;
    *(uint8_t*)0x7fff001fecd5 = t510;
    *(uint8_t*)0x7fff001fecd4 = t511;
    *(uint8_t*)0x7fff001fecd3 = t512;
    *(uint8_t*)0x7fff001fecd2 = t513;
    *(uint8_t*)0x7fff001fecd1 = t514;
    *(uint64_t*)0x7fff001fecd0 = v3650;

    // 0x140725d78: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t515;
    *(uint8_t*)0x7fff001fecce = t516;
    *(uint8_t*)0x7fff001feccd = t517;
    *(uint8_t*)0x7fff001feccc = t518;
    *(uint8_t*)0x7fff001feccb = t519;
    *(uint8_t*)0x7fff001fecca = t520;
    *(uint8_t*)0x7fff001fecc9 = t521;
    *(uint64_t*)0x7fff001fecc8 = v3669;

    // 0x140725d82: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t522;
    *(uint8_t*)0x7fff001fecbe = t523;
    *(uint8_t*)0x7fff001fecbd = t524;
    *(uint8_t*)0x7fff001fecbc = t525;
    *(uint8_t*)0x7fff001fecbb = t526;
    *(uint8_t*)0x7fff001fecba = t527;
    *(uint8_t*)0x7fff001fecb9 = t528;
    *(uint64_t*)0x7fff001fecb8 = v3688;

    // 0x140725dc4: cmp rax, r14
    *(bytes<0>*)<sym> = t529;

    // 0x140725dc7: adc r8d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x140725e14: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3827;

    // 0x140725e34: cmp rbx, rax
    *(bytes<0>*)<sym> = v3871;

    // 0x140725e37: adc esi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x140725e40: add r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t532;

    // 0x140725e48: add ebx, 0x4f7e3af6
    *(bytes<0>*)<sym> = t533;

    // 0x140725e6c: and r11d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x140725e6f: and ebx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x140725e89: shr r13d, 0x14
    *(bytes<0>*)<sym> = t535;

    // 0x140725e90: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140725e97: cmp r11d, edx
    *(bytes<0>*)<sym> = v3976;

    // 0x140725e9e: sub r13d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x140725ea1: shl r13d, 0x14
    *(bytes<0>*)<sym> = t537;

    // 0x140725ea5: or r13d, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x140725ea8: mov dword ptr [rcx + rsi], r13d
    *(uint8_t*)0x7fff001fed63 = t539;
    *(uint8_t*)0x7fff001fed62 = t540;
    *(uint8_t*)0x7fff001fed61 = t541;
    *(uint32_t*)0x7fff001fed60 = v4081;

    // 0x140725f0d: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0xb8;
    *(uint8_t*)0x7fff001fecfe = 0x16;
    *(uint8_t*)0x7fff001fecfd = 0x12;
    *(uint8_t*)0x7fff001fecfc = 0x2;
    *(uint8_t*)0x7fff001fecfb = 0x73;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0x16;
    *(uint64_t*)0x7fff001fecf8 = v4175;

    // 0x140725f18: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4210;

    // 0x140725f21: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x9d;
    *(uint8_t*)0x7fff001fecde = 0x4;
    *(uint8_t*)0x7fff001fecdd = 0xd7;
    *(uint8_t*)0x7fff001fecdc = 0xcb;
    *(uint8_t*)0x7fff001fecdb = 0x11;
    *(uint8_t*)0x7fff001fecda = 0xca;
    *(uint8_t*)0x7fff001fecd9 = 0x1c;
    *(uint64_t*)0x7fff001fecd8 = v4191;

    // 0x140725fa9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa8529df1a8cac5a3;

    // 0x140725fbd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa8529df1a8cac5a4;

    // 0x140726035: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v4555;

    // 0x140726045: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4584;

    // 0x140726070: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4623;

    // 0x14072607a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4642;

    // 0x14072608c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x9d;
    *(uint8_t*)0x7fff001fedee = 0x4;
    *(uint8_t*)0x7fff001feded = 0xd7;
    *(uint8_t*)0x7fff001fedec = 0xcb;
    *(uint8_t*)0x7fff001fedeb = 0x11;
    *(uint8_t*)0x7fff001fedea = 0xca;
    *(uint8_t*)0x7fff001fede9 = 0x1c;
    *(uint64_t*)0x7fff001fede8 = v4669;

    // 0x140726094: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4688;

    // 0x1407260bb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x5e;
    *(uint8_t*)0x7fff001fedbe = 0xfc;
    *(uint8_t*)0x7fff001fedbd = 0xe7;
    *(uint8_t*)0x7fff001fedbc = 0xd6;
    *(uint8_t*)0x7fff001fedbb = 0x52;
    *(uint8_t*)0x7fff001fedba = 0x24;
    *(uint8_t*)0x7fff001fedb9 = 0x95;
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x140726124: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v4841;

    // 0x140726157: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t556;
    *(uint8_t*)0x7fff001fed16 = t557;
    *(uint8_t*)0x7fff001fed15 = t558;
    *(uint8_t*)0x7fff001fed14 = t559;
    *(uint8_t*)0x7fff001fed13 = t560;
    *(uint8_t*)0x7fff001fed12 = t561;
    *(uint8_t*)0x7fff001fed11 = t562;
    *(uint64_t*)0x7fff001fed10 = v4909;

    // 0x140726162: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4924;

    // 0x14072617a: mov dword ptr [rbp - 0xb4], r8d
    *(uint8_t*)0x7fff001fed7f = 0xa2;
    *(uint8_t*)0x7fff001fed7e = 0x50;
    *(uint8_t*)0x7fff001fed7d = 0x86;
    *(uint8_t*)0x7fff001fed7c = 0x12;
    *(uint32_t*)0x7fff001fed7c = 0xa2508612;

    // 0x140726192: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf3c6ca66157642c0;

    // 0x140726199: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4984;

    // 0x1407261cc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t563;
    *(uint8_t*)0x7fff001fed26 = t564;
    *(uint8_t*)0x7fff001fed25 = t565;
    *(uint8_t*)0x7fff001fed24 = t566;
    *(uint8_t*)0x7fff001fed23 = t567;
    *(uint8_t*)0x7fff001fed22 = t568;
    *(uint8_t*)0x7fff001fed21 = t569;
    *(uint64_t*)0x7fff001fed20 = v5068;

    // 0x140726211: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5146;

    // 0x140726218: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4442;

    // 0x140726286: cmp rdi, r8
    *(bytes<0>*)<sym> = v5275;

    // 0x14072628f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407262a1: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5350;

    // 0x14072631a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t570;
    *(uint8_t*)0x7fff001fecf6 = t571;
    *(uint8_t*)0x7fff001fecf5 = t572;
    *(uint8_t*)0x7fff001fecf4 = t573;
    *(uint8_t*)0x7fff001fecf3 = t574;
    *(uint8_t*)0x7fff001fecf2 = t575;
    *(uint8_t*)0x7fff001fecf1 = t576;
    *(uint64_t*)0x7fff001fecf0 = v5502;

    // 0x140726398: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x80;
    *(uint8_t*)0x7fff001fedae = 0x32;
    *(uint8_t*)0x7fff001fedad = 0x41;
    *(uint8_t*)0x7fff001fedac = 0x52;
    *(uint8_t*)0x7fff001fedab = 0x8;
    *(uint8_t*)0x7fff001fedaa = 0xa4;
    *(uint8_t*)0x7fff001feda9 = 0x1c;
    *(uint64_t*)0x7fff001feda8 = v5377;

    // 0x1407263a4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5657;

    // 0x1407263c6: cmp rbx, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x1407263cd: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t578;
    *(uint8_t*)0x7fff001fee2f = t578;

    // 0x14072640d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x140726413: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t580;
    *(uint8_t*)0x7fff001fee2e = t580;

    // 0x140726445: mov ebx, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x14072645b: cmp r15, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x140726461: mov edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x140726463: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t584;
    *(uint32_t*)0x7fff001fed78 = t583;

    // 0x140726498: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t585;
    *(uint8_t*)0x7fff001fed06 = t586;
    *(uint8_t*)0x7fff001fed05 = t587;
    *(uint8_t*)0x7fff001fed04 = t588;
    *(uint8_t*)0x7fff001fed03 = t589;
    *(uint8_t*)0x7fff001fed02 = t590;
    *(uint8_t*)0x7fff001fed01 = t591;
    *(uint64_t*)0x7fff001fed00 = v5945;

    // 0x1407264b5: movzx eax, bl
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x1407264b8: and eax, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1407264ba: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t595;
    *(uint8_t*)0x7fff001fed5e = t596;
    *(uint8_t*)0x7fff001fed5d = t597;
    *(uint8_t*)0x7fff001fed5c = t598;
    *(uint8_t*)0x7fff001fed5b = t599;
    *(uint8_t*)0x7fff001fed5a = t600;
    *(uint8_t*)0x7fff001fed59 = t601;
    *(uint64_t*)0x7fff001fed58 = v5996;

    // 0x140726544: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6155;

    // 0x140726559: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2907119d538905;

    // 0x14072659d: movups xmmword ptr [rcx + rax], xmm1
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x9d04d7cb11ca1cee;

    // 0x1407265b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x78cc222c585b649f;

    // 0x1407265f0: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001fed67 = 0x5e;
    *(uint8_t*)0x7fff001fed66 = 0xfc;
    *(uint8_t*)0x7fff001fed65 = 0xe7;
    *(uint8_t*)0x7fff001fed64 = 0xd6;
    *(uint64_t*)0x7fff001fed60 = v6334;

    // 0x140726608: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0x50;
    *(uint8_t*)0x7fff001fed61 = 0x86;
    *(uint32_t*)0x7fff001fed60 = 0xa2508612;

    // 0x14072661f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x354d5c079a464342;

    // 0x14072665d: mov qword ptr [r9 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = t602;
    *(uint8_t*)0x7fff001ff00e = t603;
    *(uint8_t*)0x7fff001ff00d = t604;
    *(uint8_t*)0x7fff001ff00c = t605;
    *(uint8_t*)0x7fff001ff00b = t606;
    *(uint8_t*)0x7fff001ff00a = t607;
    *(uint8_t*)0x7fff001ff009 = t608;
    *(uint64_t*)0x7fff001ff008 = v5483;

    // 0x14072666b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x3e;
    *(uint8_t*)0x7fff001fedb6 = 0xa5;
    *(uint8_t*)0x7fff001fedb5 = 0x84;
    *(uint8_t*)0x7fff001fedb4 = 0x2b;
    *(uint8_t*)0x7fff001fedb3 = 0x74;
    *(uint8_t*)0x7fff001fedb2 = 0x1d;
    *(uint8_t*)0x7fff001fedb1 = 0xe6;
    *(uint64_t*)0x7fff001fedb0 = v6464;

    // 0x140726675: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t609;
    *(uint8_t*)0x7fff001fed3e = t610;
    *(uint8_t*)0x7fff001fed3d = t611;
    *(uint8_t*)0x7fff001fed3c = t612;
    *(uint8_t*)0x7fff001fed3b = t613;
    *(uint8_t*)0x7fff001fed3a = t614;
    *(uint8_t*)0x7fff001fed39 = t615;
    *(uint64_t*)0x7fff001fed38 = v6153;

    // 0x14072667c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6168;

    // 0x140726785: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6809;

    // 0x1407267ba: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6872;

    // 0x1407267f5: sub qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xb4;
    *(uint8_t*)0x7fff001fedd6 = 0x73;
    *(uint8_t*)0x7fff001fedd5 = 0xee;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0xba;
    *(uint64_t*)0x7fff001fedd0 = v5350;

    // 0x14072683e: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t616;
    *(uint8_t*)0x7fff001fed96 = t617;
    *(uint8_t*)0x7fff001fed95 = t618;
    *(uint8_t*)0x7fff001fed94 = t619;
    *(uint8_t*)0x7fff001fed93 = t620;
    *(uint8_t*)0x7fff001fed92 = t621;
    *(uint8_t*)0x7fff001fed91 = t622;
    *(uint64_t*)0x7fff001fed90 = v7040;

    // 0x14072687d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t627;
    *(uint8_t*)0x7fff001fedf2 = t628;
    *(uint8_t*)0x7fff001fedf1 = t629;
    *(uint64_t*)0x7fff001fedf0 = v7125;

    // 0x1407268dc: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7119;

    // 0x140726915: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v7133;

    // 0x140726918: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v7307;

    // 0x140726a36: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t644;
    *(uint8_t*)0x7fff001fee76 = t645;
    *(uint8_t*)0x7fff001fee75 = t646;
    *(uint8_t*)0x7fff001fee74 = t647;
    *(uint8_t*)0x7fff001fee73 = t648;
    *(uint8_t*)0x7fff001fee72 = t649;
    *(uint8_t*)0x7fff001fee71 = t650;
    *(uint64_t*)0x7fff001fee70 = v7355;

    // 0x140726a41: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t651;
    *(uint8_t*)0x7fff001fef36 = t652;
    *(uint8_t*)0x7fff001fef35 = t653;
    *(uint8_t*)0x7fff001fef34 = t654;
    *(uint8_t*)0x7fff001fef33 = t655;
    *(uint8_t*)0x7fff001fef32 = t656;
    *(uint8_t*)0x7fff001fef31 = t657;
    *(uint64_t*)0x7fff001fef30 = v7414;

    // 0x140726a56: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t658;
    *(uint8_t*)0x7fff001fef46 = t659;
    *(uint8_t*)0x7fff001fef45 = t660;
    *(uint8_t*)0x7fff001fef44 = t661;
    *(uint8_t*)0x7fff001fef43 = t662;
    *(uint8_t*)0x7fff001fef42 = t663;
    *(uint8_t*)0x7fff001fef41 = t664;
    *(uint64_t*)0x7fff001fef40 = v7701;

    // 0x140726a5e: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t665;
    *(uint8_t*)0x7fff001fefae = t666;
    *(uint8_t*)0x7fff001fefad = t667;
    *(uint8_t*)0x7fff001fefac = t668;
    *(uint8_t*)0x7fff001fefab = t669;
    *(uint8_t*)0x7fff001fefaa = t670;
    *(uint8_t*)0x7fff001fefa9 = t671;
    *(uint64_t*)0x7fff001fefa8 = v7693;

    // 0x140726a66: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = t672;
    *(uint8_t*)0x7fff001fefa6 = t673;
    *(uint8_t*)0x7fff001fefa5 = t674;
    *(uint8_t*)0x7fff001fefa4 = t675;
    *(uint8_t*)0x7fff001fefa3 = t676;
    *(uint8_t*)0x7fff001fefa2 = t677;
    *(uint8_t*)0x7fff001fefa1 = t678;
    *(uint64_t*)0x7fff001fefa0 = v7685;

    // 0x140726ad6: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t679;
    *(uint8_t*)0x7fff001fefb6 = t680;
    *(uint8_t*)0x7fff001fefb5 = t681;
    *(uint8_t*)0x7fff001fefb4 = t682;
    *(uint8_t*)0x7fff001fefb3 = t683;
    *(uint8_t*)0x7fff001fefb2 = t684;
    *(uint8_t*)0x7fff001fefb1 = t685;
    *(uint64_t*)0x7fff001fefb0 = v7859;

    // 0x140726af7: mov r11d, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t441;

    // 0x140726b12: mov ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x140726b14: mov esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t583;

    // 0x140726b3c: mov edx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x140726b40: mov eax, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x140726b45: mov edx, eax
    *(bytes<0>*)<sym> = t689;

    // 0x140726b47: mov eax, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x140726b4c: movzx eax, al
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x140726b4f: and r10d, eax
    *(bytes<0>*)<sym> = t693;

    // 0x140726bc2: mov ebx, r11d
    *(bytes<0>*)<sym> = t694;

    // 0x140726bf6: mov ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x140726c0b: mov eax, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x140726c21: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t697;
    *(uint8_t*)0x7fff001fefdf = t697;

    // 0x140726c29: mov dword ptr [r12 + 0x199], r9d
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint32_t*)0x7fff001fefd9 = t702;

    // 0x140726c35: mov word ptr [r12 + 0x19d], r9w
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint16_t*)0x7fff001fefdd = t705;

    // 0x140726c43: mov byte ptr [r12 + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = 0x48;

    // 0x140726c6a: mov qword ptr [r12 + 0x1a1], rcx
    *(uint8_t*)0x7fff001fefe8 = 0x2b;
    *(uint8_t*)0x7fff001fefe7 = 0x27;
    *(uint8_t*)0x7fff001fefe6 = 0xd4;
    *(uint8_t*)0x7fff001fefe5 = 0x2b;
    *(uint8_t*)0x7fff001fefe4 = 0xd2;
    *(uint8_t*)0x7fff001fefe3 = 0x4;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint64_t*)0x7fff001fefe1 = v8364;

    // 0x140726cab: mov qword ptr [r12 + 0x1a9], rcx
    *(uint8_t*)0x7fff001feff0 = t706;
    *(uint8_t*)0x7fff001fefef = t707;
    *(uint8_t*)0x7fff001fefee = t708;
    *(uint8_t*)0x7fff001fefed = t709;
    *(uint8_t*)0x7fff001fefec = t710;
    *(uint8_t*)0x7fff001fefeb = t711;
    *(uint8_t*)0x7fff001fefea = t712;
    *(uint64_t*)0x7fff001fefe9 = v8429;

    // 0x1403cfae9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x1403cfaee;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t713;

    // 0x1403cfaf6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x1403cfafa;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t714;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t714;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t715;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t715;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t716;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t716;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t717;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t717;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t718;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t718;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t719;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t719;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t720;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t720;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t721;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t721;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t722;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t722;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t723;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t723;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t724;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t724;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t725;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t725;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t726;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t726;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;
```
