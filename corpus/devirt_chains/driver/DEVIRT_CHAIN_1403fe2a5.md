# Devirtualized pseudocode — chain driver_1403fe2a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fe2a5` |
| seed | `0x1cb656bde4dba43f` |
| insns_emulated | `3746` |
| expected_insns | `1174` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801ab45c9e3cd19e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6672 |
| stmts after lifting | 2891 |
| constant-only writes before fold | 1552 |
| constant-only writes after fold  | 1552 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 811 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x801ab45c9e3cbe40
   rcx = 0xf38590e8aa055b4b
   rdx = 0x93ac86566e213664
   r12 = 0x7fff001ff090
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x801ab45c9e3cd1a0
```

## CSE common sub-expressions

```
    t1 = (v3042 ^ v3040)
    t2 = (v3044 * v3040)
    t3 = (v3055 >> 0x3c)
    t4 = (v3064 >> 0x20)
    t5 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
    t6 = (v3073 ^ v3051)
    t7 = (v3091 ^ v3089)
    t8 = (v3093 * v3089)
    t9 = (v3104 >> 0x3c)
   t10 = (v3113 >> 0x20)
   t11 = (v3115 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t12 = (v3087 * v3040)
   t13 = (v3122 ^ v3100)
   t14 = (v3133 * v3089)
   t15 = (v3140 ^ v3129)
   t16 = (v3151 ^ v3144)
   t17 = concat(0x0, ((v3165 == 0) ? 0x1 : 0x0))
   t18 = (v3193 ^ v3191)
   t19 = (v3195 * v3191)
   t20 = (v3206 >> 0x3c)
   t21 = (v3215 >> 0x20)
   t22 = (v3217 >> (zext<64>(extract<7:0>(v3208)) & 0x3f))
   t23 = (v3224 ^ v3202)
   t24 = (v3231 * v3191)
   t25 = (v3238 ^ v3129)
   t26 = (v3260 ^ v3253)
   t27 = concat(0x0, ((v3274 == 0) ? 0x1 : 0x0))
   t28 = (v3291 ^ v3289)
   t29 = (v3293 * v3289)
   t30 = (v3304 >> 0x3c)
   t31 = (v3313 >> 0x20)
   t32 = (v3315 >> (zext<64>(extract<7:0>(v3306)) & 0x3f))
   t33 = (v3322 ^ v3300)
   t34 = (v3329 * v3289)
   t35 = (v3336 ^ v3129)
   t36 = concat(0x0, ((v3369 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3369 == 0) ? 0x1 : 0x0))
   t38 = (v3401 ^ v3399)
   t39 = (v3403 * v3399)
   t40 = (v3414 >> 0x3c)
   t41 = (v3423 >> 0x20)
   t42 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t43 = (v3441 ^ v3439)
   t44 = (v3443 * v3439)
   t45 = (v3454 >> 0x3c)
   t46 = (v3463 >> 0x20)
   t47 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t48 = (v3432 ^ v3410)
   t49 = (v3479 * v3399)
   t50 = (v3472 ^ v3450)
   t51 = (v3490 * v3439)
   t52 = (v3497 ^ v3486)
   t53 = (v3508 ^ v3501)
   t54 = (v3532 ^ v3517)
   t55 = (v3534 * v3517)
   t56 = (v3545 >> 0x3c)
   t57 = (v3554 >> 0x20)
   t58 = (v3556 >> (zext<64>(extract<7:0>(v3547)) & 0x3f))
   t59 = (v3563 ^ v3541)
   t60 = (v3570 * v3517)
   t61 = (v3577 ^ v3486)
   t62 = (v3599 ^ v3592)
   t63 = (v3601 | v3510)
   t64 = concat(extract<63:8>(v3510), ((v3644 == 1) ? 0x1 : 0x0))
   t65 = (v3650 ^ v3648)
   t66 = (v3652 * v3648)
   t67 = (v3663 >> 0x3c)
   t68 = (v3672 >> 0x20)
   t69 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t70 = (v3681 ^ v3659)
   t71 = (v3688 * v3648)
   t72 = concat(0x0, (0x1 & ((v3644 == 1) ? 0x1 : 0x0)))
   t73 = (v3695 ^ v3486)
   t74 = concat(0x0, ((v3730 == 1) ? 0x1 : 0x0))
   t75 = (v3738 ^ v3736)
   t76 = (v3740 * v3736)
   t77 = (v3751 >> 0x3c)
   t78 = (v3760 >> 0x20)
   t79 = (v3762 >> (zext<64>(extract<7:0>(v3753)) & 0x3f))
   t80 = zext<?>(v3777)
   t81 = zext<?>(v3780)
   t82 = (v3769 ^ v3747)
   t83 = (v3799 * v3736)
   t84 = (v3812 ^ v3810)
   t85 = (v3814 * v3810)
   t86 = (v3825 >> 0x3c)
   t87 = (v3834 >> 0x20)
   t88 = (v3836 >> (zext<64>(extract<7:0>(v3827)) & 0x3f))
   t89 = (v3843 ^ v3821)
   t90 = (v3850 * v3810)
   t91 = (v3857 ^ v3806)
   t92 = (v3868 ^ v3861)
   t93 = (v3890 ^ v3877)
   t94 = (v3903 * v3877)
   t95 = (v3914 >> 0x3c)
   t96 = (v3923 >> 0x20)
   t97 = (v3925 >> (zext<64>(extract<7:0>(v3916)) & 0x3f))
   t98 = (v3932 ^ v3910)
   t99 = (v3939 * v3877)
  t100 = (v3946 ^ v3806)
  t101 = (v3970 ^ v3968)
  t102 = (v3972 * v3968)
  t103 = (v3983 >> 0x3c)
  t104 = (v3992 >> 0x20)
  t105 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
  t106 = (v4008 ^ v3961)
  t107 = (v4010 | v3870)
  t108 = (v4001 ^ v3979)
  t109 = (v4024 * v3968)
  t110 = (v4031 ^ v3806)
  t111 = (v4042 ^ v4035)
  t112 = (v4044 | v4017)
  t113 = concat(0x0, ((v4076 == 1) ? 0x1 : 0x0))
  t114 = (v4082 ^ v4080)
  t115 = (v4084 * v4080)
  t116 = (v4095 >> 0x3c)
  t117 = (v4104 >> 0x20)
  t118 = (v4106 >> (zext<64>(extract<7:0>(v4097)) & 0x3f))
  t119 = (v4113 ^ v4091)
  t120 = (v4120 * v4080)
  t121 = (v4133 ^ v4131)
  t122 = (v4137 * v4131)
  t123 = (v4148 >> 0x3c)
  t124 = (v4157 >> 0x20)
  t125 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
  t126 = (v4166 ^ v4144)
  t127 = (v4173 * v4131)
  t128 = (v4127 ^ v4180)
  t129 = concat(extract<63:8>(v3007), ((v4230 == 1) ? 0x1 : 0x0))
  t130 = (v4240 ^ v4238)
  t131 = (v4255 * v4238)
  t132 = (v4266 >> 0x3c)
  t133 = (v4275 >> 0x20)
  t134 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
  t135 = (v4284 ^ v4262)
  t136 = (v4291 * v4238)
  t137 = (v4298 ^ v4220)
  t138 = concat(extract<63:8>(v4135), ((v4328 == 1) ? 0x1 : 0x0))
  t139 = (v4338 ^ v4336)
  t140 = (v4340 * v4336)
  t141 = (v4351 >> 0x3c)
  t142 = (v4360 >> 0x20)
  t143 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
  t144 = (v4369 ^ v4347)
  t145 = (v4376 * v4336)
  t146 = (v4383 ^ v4220)
  t147 = concat(extract<63:8>(v4347), ((v4402 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v4135), (((v4328 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v4135), ((((v4328 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)) & ((v4402 == 1) ? 0x1 : 0x0)))
  t150 = zext<?>(v4429)
  t151 = (v4551 | v3178)
  t152 = (v3287 | v4553)
  t153 = (v4560 | v3621)
  t154 = (v4603 | v4594)
  t155 = (v4617 * v4610)
  t156 = (v4623 + v4619)
  t157 = (v4851 - v4853)
  t158 = (v4865 + v4855)
  t159 = (v4880 + v4872)
  t160 = (v4892 + v4855)
  t161 = (v4907 + v4899)
  t162 = (v4919 + v4855)
  t163 = (v4934 + v4926)
  t164 = (v5083 + v4855)
  t165 = (v5098 + v5090)
  t166 = (v5129 * v2403)
  t167 = (v5559 ^ v5555)
  t168 = (v5561 * v5555)
  t169 = (v5572 >> 0x3c)
  t170 = (v5581 >> 0x20)
  t171 = (v5583 >> (zext<64>(extract<7:0>(v5574)) & 0x3f))
  t172 = (v5590 ^ v5568)
  t173 = (v5597 * v5555)
  t174 = (v5604 ^ v3129)
  t175 = (v5701 + v5608)
  t176 = (v5718 | v3160)
  t177 = concat(0x0, ((v5725 == 1) ? 0x1 : 0x0))
  t178 = (v5731 ^ v5729)
  t179 = (v5733 * v5729)
  t180 = (v5744 >> 0x3c)
  t181 = (v5753 >> 0x20)
  t182 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
  t183 = zext<?>(v5771)
  t184 = (v5762 ^ v5740)
  t185 = (v5790 * v5729)
  t186 = (v5797 ^ v3486)
  t187 = (v5703 * v5772)
  t188 = (v5825 - v5821)
  t189 = (v5835 + v5821)
  t190 = (v5808 - v5839)
  t191 = (v5855 + v5847)
  t192 = (v5857 * v3781)
  t193 = (v5865 + v5839)
  t194 = (v5879 ^ v5877)
  t195 = (v5881 * v5877)
  t196 = (v5892 >> 0x3c)
  t197 = (v5901 >> 0x20)
  t198 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
  t199 = (v5910 ^ v5888)
  t200 = (v5917 * v5877)
  t201 = (v5924 ^ v3806)
  t202 = (v5935 - v5869)
  t203 = (v5928 - v5869)
  t204 = (v5967 ^ v5965)
  t205 = (v5969 * v5965)
  t206 = (v5980 >> 0x3c)
  t207 = (v5989 >> 0x20)
  t208 = (v5991 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
  t209 = (v6005 + v5957)
  t210 = (v5998 ^ v5976)
  t211 = (v6015 * v5965)
  t212 = (v6022 ^ v4220)
  t213 = (v6058 - v5869)
  t214 = (v6084 - v6050)
  t215 = (v6106 + v6098)
  t216 = (v6050 + v6118)
  t217 = (v6147 + v6139)
  t218 = zext<?>(v6184)
  t219 = zext<?>(v6187)
  t220 = zext<?>(v6195)
  t221 = zext<?>(v6204)
  t222 = zext<?>(v6211)
  t223 = zext<?>(v6222)
  t224 = zext<?>(v6225)
  t225 = zext<?>(v6233)
  t226 = zext<?>(v6241)
  t227 = (v6249 >> 0x1c)
  t228 = zext<?>(v6258)
  t229 = zext<?>(v6261)
  t230 = (v6278 >> 0x1b)
  t231 = zext<?>(v6305)
  t232 = concat(0x0, (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((~(v6339) & ~(v6343)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6347)
  t235 = zext<?>(v6350)
  t236 = zext<?>(v6361)
  t237 = zext<?>(v6370)
  t238 = (v6371 << 0x1c)
  t239 = (v6242 | v6381)
  t240 = (v6415 >> 0x37)
  t241 = zext<?>(v6435)
  t242 = zext<?>(v6447)
  t243 = zext<?>(v6455)
  t244 = (v6472 >> 0x38)
  t245 = concat(extract<63:8>(v6262), (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6504)
  t247 = concat(extract<63:8>(v6505), ((v6518 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6518 == 1) ? 0x1 : 0x0)))
  t249 = concat(0x0, (((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6518 == 1) ? 0x1 : 0x0)) | (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0)))
  t250 = concat(0x1317155022eb7d, (((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v6684)
  t252 = zext<?>(v6693)
  t253 = concat(0x0, ((v6707 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((((~(v6339) & ~(v6343)) == 1) ? 0x1 : 0x0) & ((v6707 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v6339) & ~(v6343)) == 1) ? 0x1 : 0x0) & ((v6707 == 1) ? 0x1 : 0x0)) | (((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, extract<7:0>(v6481))
  t257 = concat(0x0, (extract<7:0>(v6481) + (((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6518 == 1) ? 0x1 : 0x0)) | (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))))
  t258 = concat(0x0, ((extract<7:0>(v6481) + (((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6518 == 1) ? 0x1 : 0x0)) | (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))) - (((((~(v6339) & ~(v6343)) == 1) ? 0x1 : 0x0) & ((v6707 == 1) ? 0x1 : 0x0)) | (((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0))))
  t259 = zext<?>(v6758)
  t260 = (v6759 << 0x38)
  t261 = (v6388 & v6768)
  t262 = (v6770 | v6761)
  t263 = (v6546 - v6777)
  t264 = (v6792 * v5772)
  t265 = zext<?>(v6798)
  t266 = zext<?>(v6801)
  t267 = zext<?>(v6809)
  t268 = zext<?>(v6818)
  t269 = zext<?>(v6827)
  t270 = zext<?>(v6836)
  t271 = zext<?>(v6847)
  t272 = zext<?>(v6852)
  t273 = zext<?>(v6860)
  t274 = zext<?>(v6872)
  t275 = concat(0x0, ((v6889 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v6931)
  t278 = zext<?>(v6942)
  t279 = zext<?>(v6947)
  t280 = zext<?>(v6956)
  t281 = (v6957 << 0x1c)
  t282 = (v6861 | v6967)
  t283 = zext<?>(v6981)
  t284 = zext<?>(v6989)
  t285 = concat(0x8948d, ((v6999 == 1) ? 0x1 : 0x0))
  t286 = concat(0xfffff, ((v7012 == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((v6889 == 1) ? 0x1 : 0x0) & ((v7012 == 1) ? 0x1 : 0x0)))
  t288 = concat(0x0, ((((v6889 == 1) ? 0x1 : 0x0) & ((v7012 == 1) ? 0x1 : 0x0)) | ((v6999 == 1) ? 0x1 : 0x0)))
  t289 = concat(0x0, (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v7142)
  t291 = concat(0x7fff001fed, ((v7149 == 1) ? 0x1 : 0x0))
  t292 = concat(0x0, ((((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)))
  t293 = concat(0x0, (((((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)) | (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0)))
  t294 = concat(0x0, ((((((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)) | (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0)) + v6432))
  t295 = concat(0x0, (((((v6889 == 1) ? 0x1 : 0x0) & ((v7012 == 1) ? 0x1 : 0x0)) | ((v6999 == 1) ? 0x1 : 0x0)) + v6491))
  t296 = concat(0x0, ~(((((((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)) | (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0)) + v6432)))
  t297 = concat(0x0, (~(((((((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)) | (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0)) + v6432)) + (((((v6889 == 1) ? 0x1 : 0x0) & ((v7012 == 1) ? 0x1 : 0x0)) | ((v6999 == 1) ? 0x1 : 0x0)) + v6491)))
  t298 = zext<?>(v7194)
  t299 = (v7195 << 0x38)
  t300 = (v6974 & v7204)
  t301 = (v7206 | v7197)
  t302 = (v7213 - v6777)
  t303 = (v6794 + v6777)
  t304 = (v7220 - v6794)
  t305 = (v6784 - v6794)
  t306 = (v7228 + v7246)
  t307 = (v7238 - v7246)
  t308 = (v7258 * v7282)
  t309 = (v7300 + v7250)
  t310 = concat(extract<63:8>(v7282), ((v4328 == 1) ? 0x1 : 0x0))
  t311 = concat(extract<63:8>(v7282), (((v4328 == 1) ? 0x1 : 0x0) & ((v4402 == 1) ? 0x1 : 0x0)))
  t312 = concat(extract<63:8>(v7282), ((((v4328 == 1) ? 0x1 : 0x0) & ((v4402 == 1) ? 0x1 : 0x0)) & ((v4230 == 1) ? 0x1 : 0x0)))
  t313 = zext<?>(v7366)
  t314 = (v8212 - v8162)
  t315 = (v8214 * v8205)
  t316 = (v8222 + v8162)
  t317 = (v8256 * v8258)
  t318 = (v8264 * v8260)
  t319 = (v8270 * v8260)
  t320 = (v8266 + v8258)
  t321 = (v8304 + v8272)
  t322 = (v8294 + v8322)
  t323 = (v8272 - v8322)
  t324 = (v8334 * v8342)
  t325 = (v8344 + v8326)
  t326 = (v8479 * v8254)
  t327 = (v8485 - v8481)
  t328 = (v8471 - v8481)
  t329 = (v8493 + v8517)
  t330 = (v8509 - v8517)
  t331 = (v8531 * v8342)
  t332 = (v8539 + v8523)
  t333 = (v8636 - v8634)
  t334 = (v8646 + v8638)
  t335 = (v8648 * v8203)
  t336 = (v8658 + v8634)
  t337 = (v8670 - v8662)
  t338 = (v8686 - v8662)
  t339 = (v8712 - v8696)
  t340 = (v8738 + v8736)
  t341 = (v8696 + v6118)
  t342 = (v8764 + v8756)
  t343 = (v8799 * v8254)
  t344 = (v8813 + v8809)
  t345 = (v8809 - v8823)
  t346 = (v8835 + v8827)
  t347 = (v8837 * v8656)
  t348 = (v8807 * v8849)
  t349 = (v8827 - v8845)
  t350 = (v8849 + v8855)
  t351 = (v8883 + v8875)
  t352 = (v8905 + v8897)
  t353 = (v8927 + v8919)
  t354 = (v8851 + v4801)
  t355 = (v8941 + v8823)
  t356 = (v8949 + v8845)
  t357 = (v8997 + v8989)
  t358 = (v8999 + v8066)
  t359 = (v9183 * v9181)
  t360 = (v9189 >> 0x20)
  t361 = (v9198 >> 0x3c)
  t362 = (v9191 >> (zext<64>(extract<7:0>(v9200)) & 0x3f))
  t363 = (v9207 ^ v9185)
  t364 = (v9214 * v9181)
  t365 = (v9221 ^ v9177)
  t366 = (v9245 * v9225)
  t367 = (v9251 ^ v9177)
  t368 = (v9253 ^ v9247)
  t369 = (v9225 * v9179)
  t370 = (v9271 - v9267)
  t371 = extract<63:56>(v2048)
  t372 = extract<55:48>(v2048)
  t373 = extract<47:40>(v2048)
  t374 = extract<39:32>(v2048)
  t375 = extract<31:24>(v2048)
  t376 = extract<23:16>(v2048)
  t377 = extract<15:8>(v2048)
  t378 = extract<63:56>(v2050)
  t379 = extract<55:48>(v2050)
  t380 = extract<47:40>(v2050)
  t381 = extract<39:32>(v2050)
  t382 = extract<31:24>(v2050)
  t383 = extract<23:16>(v2050)
  t384 = extract<15:8>(v2050)
  t385 = extract<63:56>(v2054)
  t386 = extract<55:48>(v2054)
  t387 = extract<47:40>(v2054)
  t388 = extract<39:32>(v2054)
  t389 = extract<31:24>(v2054)
  t390 = extract<23:16>(v2054)
  t391 = extract<15:8>(v2054)
  t392 = extract<63:56>(v2058)
  t393 = extract<55:48>(v2058)
  t394 = extract<47:40>(v2058)
  t395 = extract<39:32>(v2058)
  t396 = extract<31:24>(v2058)
  t397 = extract<23:16>(v2058)
  t398 = extract<15:8>(v2058)
  t399 = extract<63:56>(v2056)
  t400 = extract<55:48>(v2056)
  t401 = extract<47:40>(v2056)
  t402 = extract<39:32>(v2056)
  t403 = extract<31:24>(v2056)
  t404 = extract<23:16>(v2056)
  t405 = extract<15:8>(v2056)
  t406 = extract<63:56>(v2051)
  t407 = extract<55:48>(v2051)
  t408 = extract<47:40>(v2051)
  t409 = extract<39:32>(v2051)
  t410 = extract<31:24>(v2051)
  t411 = extract<23:16>(v2051)
  t412 = extract<15:8>(v2051)
  t413 = extract<63:56>(v2053)
  t414 = extract<55:48>(v2053)
  t415 = extract<47:40>(v2053)
  t416 = extract<39:32>(v2053)
  t417 = extract<31:24>(v2053)
  t418 = extract<23:16>(v2053)
  t419 = extract<15:8>(v2053)
  t420 = extract<63:56>(v2055)
  t421 = extract<55:48>(v2055)
  t422 = extract<47:40>(v2055)
  t423 = extract<39:32>(v2055)
  t424 = extract<31:24>(v2055)
  t425 = extract<23:16>(v2055)
  t426 = extract<15:8>(v2055)
  t427 = extract<63:56>(v2057)
  t428 = extract<55:48>(v2057)
  t429 = extract<47:40>(v2057)
  t430 = extract<39:32>(v2057)
  t431 = extract<31:24>(v2057)
  t432 = extract<23:16>(v2057)
  t433 = extract<15:8>(v2057)
  t434 = extract<63:56>(v2403)
  t435 = extract<55:48>(v2403)
  t436 = extract<47:40>(v2403)
  t437 = extract<39:32>(v2403)
  t438 = extract<31:24>(v2403)
  t439 = extract<23:16>(v2403)
  t440 = extract<15:8>(v2403)
  t441 = extract<63:56>(v2059)
  t442 = extract<55:48>(v2059)
  t443 = extract<47:40>(v2059)
  t444 = extract<39:32>(v2059)
  t445 = extract<31:24>(v2059)
  t446 = extract<23:16>(v2059)
  t447 = extract<15:8>(v2059)
  t448 = extract<63:56>(v2049)
  t449 = extract<55:48>(v2049)
  t450 = extract<47:40>(v2049)
  t451 = extract<39:32>(v2049)
  t452 = extract<31:24>(v2049)
  t453 = extract<23:16>(v2049)
  t454 = extract<15:8>(v2049)
  t455 = extract<63:56>(v3160)
  t456 = extract<55:48>(v3160)
  t457 = extract<47:40>(v3160)
  t458 = extract<39:32>(v3160)
  t459 = extract<31:24>(v3160)
  t460 = extract<23:16>(v3160)
  t461 = extract<15:8>(v3160)
  t462 = extract<63:56>(v3129)
  t463 = extract<55:48>(v3129)
  t464 = extract<47:40>(v3129)
  t465 = extract<39:32>(v3129)
  t466 = extract<31:24>(v3129)
  t467 = extract<23:16>(v3129)
  t468 = extract<15:8>(v3129)
  t469 = extract<63:56>(v3269)
  t470 = extract<55:48>(v3269)
  t471 = extract<47:40>(v3269)
  t472 = extract<39:32>(v3269)
  t473 = extract<31:24>(v3269)
  t474 = extract<23:16>(v3269)
  t475 = extract<15:8>(v3269)
  t476 = (v3340 - v3347)
  t477 = extract<63:56>(v3397)
  t478 = extract<55:48>(v3397)
  t479 = extract<47:40>(v3397)
  t480 = extract<39:32>(v3397)
  t481 = extract<31:24>(v3397)
  t482 = extract<23:16>(v3397)
  t483 = extract<15:8>(v3397)
  t484 = extract<63:56>(v3486)
  t485 = extract<55:48>(v3486)
  t486 = extract<47:40>(v3486)
  t487 = extract<39:32>(v3486)
  t488 = extract<31:24>(v3486)
  t489 = extract<23:16>(v3486)
  t490 = extract<15:8>(v3486)
  t491 = (v3708 - v3715)
  t492 = (0x1 & ((v3644 == 1) ? 0x1 : 0x0))
  t493 = zext<?>(v3776)
  t494 = (extract<31:0>(v3732) & v3777)
  t495 = extract<63:56>(v3781)
  t496 = extract<55:48>(v3781)
  t497 = extract<47:40>(v3781)
  t498 = extract<39:32>(v3781)
  t499 = extract<31:24>(v3780)
  t500 = extract<23:16>(v3780)
  t501 = extract<15:8>(v3780)
  t502 = extract<63:56>(v3734)
  t503 = extract<55:48>(v3734)
  t504 = extract<47:40>(v3734)
  t505 = extract<39:32>(v3734)
  t506 = extract<31:24>(v3734)
  t507 = extract<23:16>(v3734)
  t508 = extract<15:8>(v3734)
  t509 = extract<63:56>(v3806)
  t510 = extract<55:48>(v3806)
  t511 = extract<47:40>(v3806)
  t512 = extract<39:32>(v3806)
  t513 = extract<31:24>(v3806)
  t514 = extract<23:16>(v3806)
  t515 = extract<15:8>(v3806)
  t516 = (v4213 - v4222)
  t517 = extract<63:56>(v4135)
  t518 = extract<55:48>(v4135)
  t519 = extract<47:40>(v4135)
  t520 = extract<39:32>(v4135)
  t521 = extract<31:24>(v4135)
  t522 = extract<23:16>(v4135)
  t523 = extract<15:8>(v4135)
  t524 = extract<63:56>(v4220)
  t525 = extract<55:48>(v4220)
  t526 = extract<47:40>(v4220)
  t527 = extract<39:32>(v4220)
  t528 = extract<31:24>(v4220)
  t529 = extract<23:16>(v4220)
  t530 = extract<15:8>(v4220)
  t531 = (v4302 - v4320)
  t532 = ((v4328 == 1) ? 0x1 : 0x0)
  t533 = (v4387 - v4394)
  t534 = ((v4402 == 1) ? 0x1 : 0x0)
  t535 = ((((v4328 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)) & ((v4402 == 1) ? 0x1 : 0x0))
  t536 = zext<?>(v4428)
  t537 = extract<63:56>(v4625)
  t538 = extract<55:48>(v4625)
  t539 = extract<47:40>(v4625)
  t540 = extract<39:32>(v4625)
  t541 = extract<31:24>(v4625)
  t542 = extract<23:16>(v4625)
  t543 = extract<15:8>(v4625)
  t544 = extract<63:56>(v5114)
  t545 = extract<55:48>(v5114)
  t546 = extract<47:40>(v5114)
  t547 = extract<39:32>(v5114)
  t548 = extract<31:24>(v5114)
  t549 = extract<23:16>(v5114)
  t550 = extract<15:8>(v5114)
  t551 = extract<63:56>(v5131)
  t552 = extract<55:48>(v5131)
  t553 = extract<47:40>(v5131)
  t554 = extract<39:32>(v5131)
  t555 = extract<31:24>(v5131)
  t556 = extract<23:16>(v5131)
  t557 = extract<15:8>(v5131)
  t558 = extract<63:56>(v5608)
  t559 = extract<55:48>(v5608)
  t560 = extract<47:40>(v5608)
  t561 = extract<39:32>(v5608)
  t562 = extract<31:24>(v5608)
  t563 = extract<23:16>(v5608)
  t564 = extract<15:8>(v5608)
  t565 = (extract<31:0>(v5769) & extract<31:0>(v5727))
  t566 = extract<63:56>(v5772)
  t567 = extract<55:48>(v5772)
  t568 = extract<47:40>(v5772)
  t569 = extract<39:32>(v5772)
  t570 = extract<31:24>(v5771)
  t571 = extract<23:16>(v5771)
  t572 = extract<15:8>(v5771)
  t573 = extract<63:56>(v5801)
  t574 = extract<55:48>(v5801)
  t575 = extract<47:40>(v5801)
  t576 = extract<39:32>(v5801)
  t577 = extract<31:24>(v5801)
  t578 = extract<23:16>(v5801)
  t579 = extract<15:8>(v5801)
  t580 = extract<63:56>(v6026)
  t581 = extract<55:48>(v6026)
  t582 = extract<47:40>(v6026)
  t583 = extract<39:32>(v6026)
  t584 = extract<31:24>(v6026)
  t585 = extract<23:16>(v6026)
  t586 = extract<15:8>(v6026)
  t587 = extract<63:56>(v6161)
  t588 = extract<55:48>(v6161)
  t589 = extract<47:40>(v6161)
  t590 = extract<39:32>(v6161)
  t591 = extract<31:24>(v6161)
  t592 = extract<23:16>(v6161)
  t593 = extract<15:8>(v6161)
  t594 = extract<31:0>(v6182)
  t595 = (v6184 & 0x400)
  t596 = (v6187 + v6187)
  t597 = extract<31:0>((v5557 + v6180))
  t598 = (v6204 - v6195)
  t599 = (v6222 & 0xfffffff)
  t600 = (v6204 & 0xfffffff)
  t601 = (v6211 & 0xfffffff)
  t602 = extract<31:0>(v6251)
  t603 = (v6258 & 0xfffffff)
  t604 = extract<63:56>(v6280)
  t605 = extract<55:48>(v6280)
  t606 = extract<47:40>(v6280)
  t607 = extract<39:32>(v6280)
  t608 = extract<31:24>(v6280)
  t609 = extract<23:16>(v6280)
  t610 = extract<15:8>(v6280)
  t611 = (0xc0000 & extract<31:0>(v6280))
  t612 = (v6225 - v6233)
  t613 = (v6241 - v6233)
  t614 = extract<31:0>((v6251 + v6271))
  t615 = (v6347 + extract<31:0>(v6328))
  t616 = (v6350 - v6305)
  t617 = (v6361 - extract<31:0>(v6345))
  t618 = extract<63:56>(v6417)
  t619 = extract<55:48>(v6417)
  t620 = extract<47:40>(v6417)
  t621 = extract<39:32>(v6417)
  t622 = extract<31:24>(v6417)
  t623 = extract<23:16>(v6417)
  t624 = extract<15:8>(v6417)
  t625 = extract<31:0>(v6417)
  t626 = (v6350 & 0xfffffff)
  t627 = (v6370 & 0xfffffff)
  t628 = extract<63:56>(v6474)
  t629 = extract<55:48>(v6474)
  t630 = extract<47:40>(v6474)
  t631 = extract<39:32>(v6474)
  t632 = extract<31:24>(v6474)
  t633 = extract<23:16>(v6474)
  t634 = extract<15:8>(v6474)
  t635 = (v6261 - v6447)
  t636 = (0x60000 + extract<31:0>(v6328))
  t637 = (v6504 & 0xfffffff)
  t638 = (v6455 - v6447)
  t639 = extract<63:56>(v6574)
  t640 = extract<55:48>(v6574)
  t641 = extract<47:40>(v6574)
  t642 = extract<39:32>(v6574)
  t643 = extract<31:24>(v6574)
  t644 = extract<23:16>(v6574)
  t645 = extract<15:8>(v6574)
  t646 = extract<63:56>(v6626)
  t647 = extract<55:48>(v6626)
  t648 = extract<47:40>(v6626)
  t649 = extract<39:32>(v6626)
  t650 = extract<31:24>(v6626)
  t651 = extract<23:16>(v6626)
  t652 = extract<15:8>(v6626)
  t653 = (v6305 + extract<31:0>(v6345))
  t654 = -(v6684)
  t655 = (v6693 & 0xfffffff)
  t656 = ((extract<7:0>(v6481) + (((((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0) & ((v6518 == 1) ? 0x1 : 0x0)) | (((~(v6496) & ~(v6500)) == 1) ? 0x1 : 0x0))) - (((((~(v6339) & ~(v6343)) == 1) ? 0x1 : 0x0) & ((v6707 == 1) ? 0x1 : 0x0)) | (((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0)))
  t657 = zext<?>(v6757)
  t658 = (v6798 & 0x7f812a4)
  t659 = (v6801 + v6801)
  t660 = -(v6809)
  t661 = (v6818 + extract<31:0>(v6182))
  t662 = (v6827 + 0xff812a4)
  t663 = extract<31:0>((v6182 + v6845))
  t664 = (v6847 & 0xfffffff)
  t665 = (v6836 & 0xfffffff)
  t666 = (extract<31:0>(v6870) & 0x1291aaf)
  t667 = (v6852 - 0xff812a4)
  t668 = (v6860 - v6852)
  t669 = (extract<31:0>(v6251) + extract<31:0>(v6895))
  t670 = extract<31:0>((v6932 + v6940))
  t671 = (v6942 - v6872)
  t672 = (v6947 - extract<31:0>(v6912))
  t673 = (v6942 & 0xfffffff)
  t674 = (v6956 & 0xfffffff)
  t675 = (v6981 - 0x8948d57)
  t676 = (v6931 & 0xfffffff)
  t677 = (v6989 - v6981)
  t678 = (v6872 + extract<31:0>(v6912))
  t679 = (~(((((((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0) & ((v7149 == 1) ? 0x1 : 0x0)) | (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0)) + v6432)) + (((((v6889 == 1) ? 0x1 : 0x0) & ((v7012 == 1) ? 0x1 : 0x0)) | ((v6999 == 1) ? 0x1 : 0x0)) + v6491))
  t680 = zext<?>(v7193)
  t681 = extract<63:56>(v7282)
  t682 = extract<55:48>(v7282)
  t683 = extract<47:40>(v7282)
  t684 = extract<39:32>(v7282)
  t685 = extract<63:56>(v7304)
  t686 = extract<55:48>(v7304)
  t687 = extract<47:40>(v7304)
  t688 = extract<39:32>(v7304)
  t689 = extract<31:24>(v7304)
  t690 = extract<23:16>(v7304)
  t691 = extract<15:8>(v7304)
  t692 = ((((v4328 == 1) ? 0x1 : 0x0) & ((v4402 == 1) ? 0x1 : 0x0)) & ((v4230 == 1) ? 0x1 : 0x0))
  t693 = zext<?>(v7365)
  t694 = extract<63:56>(v8066)
  t695 = extract<55:48>(v8066)
  t696 = extract<47:40>(v8066)
  t697 = extract<39:32>(v8066)
  t698 = extract<31:24>(v8066)
  t699 = extract<23:16>(v8066)
  t700 = extract<15:8>(v8066)
  t701 = extract<63:56>(v8081)
  t702 = extract<55:48>(v8081)
  t703 = extract<47:40>(v8081)
  t704 = extract<39:32>(v8081)
  t705 = extract<31:24>(v8081)
  t706 = extract<23:16>(v8081)
  t707 = extract<15:8>(v8081)
  t708 = extract<63:56>(v8226)
  t709 = extract<55:48>(v8226)
  t710 = extract<47:40>(v8226)
  t711 = extract<39:32>(v8226)
  t712 = extract<31:24>(v8226)
  t713 = extract<23:16>(v8226)
  t714 = extract<15:8>(v8226)
  t715 = extract<63:56>(v8348)
  t716 = extract<55:48>(v8348)
  t717 = extract<47:40>(v8348)
  t718 = extract<39:32>(v8348)
  t719 = extract<31:24>(v8348)
  t720 = extract<23:16>(v8348)
  t721 = extract<15:8>(v8348)
  t722 = extract<63:56>(v8441)
  t723 = extract<55:48>(v8441)
  t724 = extract<47:40>(v8441)
  t725 = extract<39:32>(v8441)
  t726 = extract<31:24>(v8441)
  t727 = extract<23:16>(v8441)
  t728 = extract<15:8>(v8441)
  t729 = extract<63:56>(v8454)
  t730 = extract<55:48>(v8454)
  t731 = extract<47:40>(v8454)
  t732 = extract<39:32>(v8454)
  t733 = extract<31:24>(v8454)
  t734 = extract<23:16>(v8454)
  t735 = extract<15:8>(v8454)
  t736 = extract<63:56>(v8543)
  t737 = extract<55:48>(v8543)
  t738 = extract<47:40>(v8543)
  t739 = extract<39:32>(v8543)
  t740 = extract<31:24>(v8543)
  t741 = extract<23:16>(v8543)
  t742 = extract<15:8>(v8543)
  t743 = extract<63:56>(v8778)
  t744 = extract<55:48>(v8778)
  t745 = extract<47:40>(v8778)
  t746 = extract<39:32>(v8778)
  t747 = extract<31:24>(v8778)
  t748 = extract<23:16>(v8778)
  t749 = extract<15:8>(v8778)
  t750 = extract<63:56>(v9053)
  t751 = extract<55:48>(v9053)
  t752 = extract<47:40>(v9053)
  t753 = extract<39:32>(v9053)
  t754 = extract<31:24>(v9053)
  t755 = extract<23:16>(v9053)
  t756 = extract<15:8>(v9053)
  t757 = extract<63:56>(v9061)
  t758 = extract<55:48>(v9061)
  t759 = extract<47:40>(v9061)
  t760 = extract<39:32>(v9061)
  t761 = extract<31:24>(v9061)
  t762 = extract<23:16>(v9061)
  t763 = extract<15:8>(v9061)
  t764 = extract<63:56>(v9093)
  t765 = extract<55:48>(v9093)
  t766 = extract<47:40>(v9093)
  t767 = extract<39:32>(v9093)
  t768 = extract<31:24>(v9093)
  t769 = extract<23:16>(v9093)
  t770 = extract<15:8>(v9093)
  t771 = extract<63:56>(v9091)
  t772 = extract<55:48>(v9091)
  t773 = extract<47:40>(v9091)
  t774 = extract<39:32>(v9091)
  t775 = extract<31:24>(v9091)
  t776 = extract<23:16>(v9091)
  t777 = extract<15:8>(v9091)
  t778 = extract<63:56>(v9047)
  t779 = extract<55:48>(v9047)
  t780 = extract<47:40>(v9047)
  t781 = extract<39:32>(v9047)
  t782 = extract<31:24>(v9047)
  t783 = extract<23:16>(v9047)
  t784 = extract<15:8>(v9047)
  t785 = extract<7:0>(v9273)
  t786 = (0x2 * extract<7:0>(v9273))
  t787 = (0x3 * extract<7:0>(v9273))
  t788 = (0x4 * extract<7:0>(v9273))
  t789 = (0x5 * extract<7:0>(v9273))
  t790 = (0x6 * extract<7:0>(v9273))
  t791 = (0x7 * extract<7:0>(v9273))
  t792 = (0x8 * extract<7:0>(v9273))
  t793 = (0x9 * extract<7:0>(v9273))
  t794 = (0xa * extract<7:0>(v9273))
  t795 = (0xb * extract<7:0>(v9273))
  t796 = (0xc * extract<7:0>(v9273))
  t797 = (0xd * extract<7:0>(v9273))
  t798 = (0xe * extract<7:0>(v9273))
  t799 = (0xf * extract<7:0>(v9273))
  t800 = (0x10 * extract<7:0>(v9273))
  t801 = (0x11 * extract<7:0>(v9273))
  t802 = (0x12 * extract<7:0>(v9273))
  t803 = (0x13 * extract<7:0>(v9273))
  t804 = (0x14 * extract<7:0>(v9273))
  t805 = (0x15 * extract<7:0>(v9273))
  t806 = (0x16 * extract<7:0>(v9273))
  t807 = (0x17 * extract<7:0>(v9273))
  t808 = (0x18 * extract<7:0>(v9273))
  t809 = (0x19 * extract<7:0>(v9273))
  t810 = (0x1a * extract<7:0>(v9273))
  t811 = (0x1b * extract<7:0>(v9273))
  t812 = (0x1c * extract<7:0>(v9273))
  t813 = (0x1d * extract<7:0>(v9273))
  t814 = (0x1e * extract<7:0>(v9273))
  t815 = (0x1f * extract<7:0>(v9273))
  t816 = (0x20 * extract<7:0>(v9273))
  t817 = (0x21 * extract<7:0>(v9273))
  t818 = (0x22 * extract<7:0>(v9273))
  t819 = (0x23 * extract<7:0>(v9273))
  t820 = (0x24 * extract<7:0>(v9273))
  t821 = (0x25 * extract<7:0>(v9273))
  t822 = (0x26 * extract<7:0>(v9273))
  t823 = (0x27 * extract<7:0>(v9273))
  t824 = (0x28 * extract<7:0>(v9273))
  t825 = (0x29 * extract<7:0>(v9273))
  t826 = (0x2a * extract<7:0>(v9273))
  t827 = (0x2b * extract<7:0>(v9273))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142724c03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c0a387: mov rbp, rsp
    rbp = v2770;

    // 0x141c0a391: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141c0a3f4: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141c0a416: mov r9, rsi
    r9 = v2944;

    // 0x141c0a44e: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141c0a456: imul rcx, r9
    rcx = v2999;

    // 0x141c0a471: mov rdx, r11
    rdx = v3007;

    // 0x141c0a474: xor rdx, rax
    rdx = t1;

    // 0x141c0a477: imul rdx, rax
    rdx = t2;

    // 0x141c0a47b: mov rcx, rdx
    rcx = v3051;

    // 0x141c0a47e: shr rcx, 0x3c
    rcx = t3;

    // 0x141c0a482: mov rsi, rdx
    rsi = v3051;

    // 0x141c0a485: shr rsi, 0x20
    rsi = t4;

    // 0x141c0a489: shr rsi, cl
    rsi = t5;

    // 0x141c0a48c: xor rsi, rdx
    rsi = t6;

    // 0x141c0a48f: mov rdi, rsi
    rdi = v3080;

    // 0x141c0a49c: mov rsi, r11
    rsi = v3007;

    // 0x141c0a49f: xor rsi, rdx
    rsi = t7;

    // 0x141c0a4a2: imul rsi, rdx
    rsi = t8;

    // 0x141c0a4a6: mov rcx, rsi
    rcx = v3100;

    // 0x141c0a4a9: shr rcx, 0x3c
    rcx = t9;

    // 0x141c0a4ad: mov r8, rsi
    r8 = v3100;

    // 0x141c0a4b0: shr r8, 0x20
    r8 = t10;

    // 0x141c0a4b4: shr r8, cl
    r8 = t11;

    // 0x141c0a4b7: imul rdi, rax
    rdi = t12;

    // 0x141c0a4bb: xor r8, rsi
    r8 = t13;

    // 0x141c0a4be: imul r8, rdx
    r8 = t14;

    // 0x141c0a4c2: xor r8, rdi
    r8 = t15;

    // 0x141c0a4d1: xor rax, r8
    rax = t16;

    // 0x141c0a4db: setne cl
    rcx = t17;

    // 0x141c0a4ec: mov rdx, r11
    rdx = v3007;

    // 0x141c0a4ef: xor rdx, rax
    rdx = t18;

    // 0x141c0a4f2: imul rdx, rax
    rdx = t19;

    // 0x141c0a4f6: mov rcx, rdx
    rcx = v3202;

    // 0x141c0a4f9: shr rcx, 0x3c
    rcx = t20;

    // 0x141c0a4fd: mov rsi, rdx
    rsi = v3202;

    // 0x141c0a500: shr rsi, 0x20
    rsi = t21;

    // 0x141c0a504: shr rsi, cl
    rsi = t22;

    // 0x141c0a507: xor rsi, rdx
    rsi = t23;

    // 0x141c0a50a: imul rsi, rax
    rsi = t24;

    // 0x141c0a515: xor rsi, rdi
    rsi = t25;

    // 0x141c0a525: xor rcx, rsi
    rcx = t26;

    // 0x141c0a52f: setne r10b
    r10 = t27;

    // 0x141c0a53d: mov rsi, r11
    rsi = v3007;

    // 0x141c0a540: xor rsi, rdx
    rsi = t28;

    // 0x141c0a543: imul rsi, rdx
    rsi = t29;

    // 0x141c0a547: mov rcx, rsi
    rcx = v3300;

    // 0x141c0a54a: shr rcx, 0x3c
    rcx = t30;

    // 0x141c0a54e: mov r8, rsi
    r8 = v3300;

    // 0x141c0a551: shr r8, 0x20
    r8 = t31;

    // 0x141c0a555: shr r8, cl
    r8 = t32;

    // 0x141c0a558: xor r8, rsi
    r8 = t33;

    // 0x141c0a55b: imul r8, rdx
    r8 = t34;

    // 0x141c0a55f: xor r8, rdi
    r8 = t35;

    // 0x141c0a573: sete al
    rax = t36;

    // 0x141c0a57a: setne dl
    rdx = t37;

    // 0x141c0a584: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141c0a596: mov rsi, rax
    rsi = v3397;

    // 0x141c0a599: xor rsi, rdx
    rsi = t38;

    // 0x141c0a59c: imul rsi, rdx
    rsi = t39;

    // 0x141c0a5a0: mov rcx, rsi
    rcx = v3410;

    // 0x141c0a5a3: shr rcx, 0x3c
    rcx = t40;

    // 0x141c0a5a7: mov rdi, rsi
    rdi = v3410;

    // 0x141c0a5aa: shr rdi, 0x20
    rdi = t41;

    // 0x141c0a5ae: shr rdi, cl
    rdi = t42;

    // 0x141c0a5bb: mov r14, rax
    r14 = v3397;

    // 0x141c0a5be: xor r14, rbx
    r14 = t43;

    // 0x141c0a5c1: imul r14, rbx
    r14 = t44;

    // 0x141c0a5c5: mov rcx, r14
    rcx = v3450;

    // 0x141c0a5c8: shr rcx, 0x3c
    rcx = t45;

    // 0x141c0a5cc: mov r15, r14
    r15 = v3450;

    // 0x141c0a5cf: shr r15, 0x20
    r15 = t46;

    // 0x141c0a5d3: shr r15, cl
    r15 = t47;

    // 0x141c0a5d6: xor rdi, rsi
    rdi = t48;

    // 0x141c0a5d9: imul rdi, rdx
    rdi = t49;

    // 0x141c0a5dd: xor r15, r14
    r15 = t50;

    // 0x141c0a5e0: imul r15, rbx
    r15 = t51;

    // 0x141c0a5e4: xor r15, rdi
    r15 = t52;

    // 0x141c0a5f1: xor rdx, r15
    rdx = t53;

    // 0x141c0a5fe: mov r8, rax
    r8 = v3397;

    // 0x141c0a605: mov rbx, rax
    rbx = v3397;

    // 0x141c0a608: xor rbx, rsi
    rbx = t54;

    // 0x141c0a60b: imul rbx, rsi
    rbx = t55;

    // 0x141c0a60f: mov rcx, rbx
    rcx = v3541;

    // 0x141c0a612: shr rcx, 0x3c
    rcx = t56;

    // 0x141c0a616: mov r14, rbx
    r14 = v3541;

    // 0x141c0a619: shr r14, 0x20
    r14 = t57;

    // 0x141c0a61d: shr r14, cl
    r14 = t58;

    // 0x141c0a620: xor r14, rbx
    r14 = t59;

    // 0x141c0a623: imul r14, rsi
    r14 = t60;

    // 0x141c0a62b: xor r14, rdi
    r14 = t61;

    // 0x141c0a638: xor rcx, r14
    rcx = t62;

    // 0x141c0a64c: or rcx, rdx
    rcx = t63;

    // 0x141c0a64f: sete dl
    rdx = t64;

    // 0x141c0a65c: mov rbx, r8
    rbx = v3519;

    // 0x141c0a65f: xor rbx, rsi
    rbx = t65;

    // 0x141c0a662: imul rbx, rsi
    rbx = t66;

    // 0x141c0a666: mov rcx, rbx
    rcx = v3659;

    // 0x141c0a669: shr rcx, 0x3c
    rcx = t67;

    // 0x141c0a66d: mov r14, rbx
    r14 = v3659;

    // 0x141c0a670: shr r14, 0x20
    r14 = t68;

    // 0x141c0a674: shr r14, cl
    r14 = t69;

    // 0x141c0a677: xor r14, rbx
    r14 = t70;

    // 0x141c0a67a: imul r14, rsi
    r14 = t71;

    // 0x141c0a681: and bl, dl
    rbx = t72;

    // 0x141c0a683: xor r14, rdi
    r14 = t73;

    // 0x141c0a695: sete al
    rax = t74;

    // 0x141c0a698: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141c0a6a7: mov r15, rdx
    r15 = v3734;

    // 0x141c0a6aa: xor r15, r14
    r15 = t75;

    // 0x141c0a6ad: imul r15, r14
    r15 = t76;

    // 0x141c0a6b1: mov rcx, r15
    rcx = v3747;

    // 0x141c0a6b4: shr rcx, 0x3c
    rcx = t77;

    // 0x141c0a6b8: mov rsi, r15
    rsi = v3747;

    // 0x141c0a6bb: shr rsi, 0x20
    rsi = t78;

    // 0x141c0a6bf: shr rsi, cl
    rsi = t79;

    // 0x141c0a6c2: movzx ecx, bl
    rcx = t80;

    // 0x141c0a6c5: and eax, ecx
    rax = t81;

    // 0x141c0a6cb: xor rsi, r15
    rsi = t82;

    // 0x141c0a6ce: imul rsi, r14
    rsi = t83;

    // 0x141c0a6dc: mov r14, rdx
    r14 = v3734;

    // 0x141c0a6df: xor r14, rbx
    r14 = t84;

    // 0x141c0a6e2: imul r14, rbx
    r14 = t85;

    // 0x141c0a6e6: mov rcx, r14
    rcx = v3821;

    // 0x141c0a6e9: shr rcx, 0x3c
    rcx = t86;

    // 0x141c0a6ed: mov r15, r14
    r15 = v3821;

    // 0x141c0a6f0: shr r15, 0x20
    r15 = t87;

    // 0x141c0a6f4: shr r15, cl
    r15 = t88;

    // 0x141c0a6f7: xor r15, r14
    r15 = t89;

    // 0x141c0a6fa: imul r15, rbx
    r15 = t90;

    // 0x141c0a6fe: xor r15, rsi
    r15 = t91;

    // 0x141c0a70b: xor rbx, r15
    rbx = t92;

    // 0x141c0a71c: mov r12, rdx
    r12 = v3734;

    // 0x141c0a723: xor r12, r15
    r12 = t93;

    // 0x141c0a726: imul r12, r15
    r12 = t94;

    // 0x141c0a72a: mov rcx, r12
    rcx = v3910;

    // 0x141c0a72d: shr rcx, 0x3c
    rcx = t95;

    // 0x141c0a731: mov r14, r12
    r14 = v3910;

    // 0x141c0a734: shr r14, 0x20
    r14 = t96;

    // 0x141c0a738: shr r14, cl
    r14 = t97;

    // 0x141c0a73b: xor r14, r12
    r14 = t98;

    // 0x141c0a73e: imul r14, r15
    r14 = t99;

    // 0x141c0a746: xor r14, rsi
    r14 = t100;

    // 0x141c0a753: mov r12, rdx
    r12 = v3734;

    // 0x141c0a756: xor r12, r15
    r12 = t101;

    // 0x141c0a759: imul r12, r15
    r12 = t102;

    // 0x141c0a75d: mov rcx, r12
    rcx = v3979;

    // 0x141c0a760: shr rcx, 0x3c
    rcx = t103;

    // 0x141c0a764: mov r13, r12
    r13 = v3979;

    // 0x141c0a767: shr r13, 0x20
    r13 = t104;

    // 0x141c0a76b: shr r13, cl
    r13 = t105;

    // 0x141c0a778: xor rcx, r14
    rcx = t106;

    // 0x141c0a77b: or rcx, rbx
    rcx = t107;

    // 0x141c0a77e: xor r13, r12
    r13 = t108;

    // 0x141c0a781: imul r13, r15
    r13 = t109;

    // 0x141c0a785: xor r13, rsi
    r13 = t110;

    // 0x141c0a792: xor r14, r13
    r14 = t111;

    // 0x141c0a795: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2901;

    // 0x141c0a79b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2792;

    // 0x141c0a7a7: or r14, rcx
    r14 = t112;

    // 0x141c0a7aa: sete dil
    rdi = t113;

    // 0x141c0a7b8: mov r12, r11
    r12 = v3007;

    // 0x141c0a7bb: xor r12, r14
    r12 = t114;

    // 0x141c0a7be: imul r12, r14
    r12 = t115;

    // 0x141c0a7c2: mov rcx, r12
    rcx = v4091;

    // 0x141c0a7c5: shr rcx, 0x3c
    rcx = t116;

    // 0x141c0a7c9: mov r15, r12
    r15 = v4091;

    // 0x141c0a7cc: shr r15, 0x20
    r15 = t117;

    // 0x141c0a7d0: shr r15, cl
    r15 = t118;

    // 0x141c0a7d3: xor r15, r12
    r15 = t119;

    // 0x141c0a7d6: imul r15, r14
    r15 = t120;

    // 0x141c0a7e4: mov r12, r11
    r12 = v3007;

    // 0x141c0a7e7: mov rdx, r11
    rdx = v3007;

    // 0x141c0a7ea: xor r12, r14
    r12 = t121;

    // 0x141c0a7ed: imul r12, r14
    r12 = t122;

    // 0x141c0a7f1: mov rcx, r12
    rcx = v4144;

    // 0x141c0a7f4: shr rcx, 0x3c
    rcx = t123;

    // 0x141c0a7f8: mov r8, r12
    r8 = v4144;

    // 0x141c0a7fb: shr r8, 0x20
    r8 = t124;

    // 0x141c0a7ff: shr r8, cl
    r8 = t125;

    // 0x141c0a802: xor r8, r12
    r8 = t126;

    // 0x141c0a805: imul r8, r14
    r8 = t127;

    // 0x141c0a812: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2871;

    // 0x141c0a81c: xor r15, r8
    r15 = t128;

    // 0x141c0a81f: mov r13, r8
    r13 = v4180;

    // 0x141c0a82f: sete r11b
    r11 = t129;

    // 0x141c0a844: mov rax, rdx
    rax = v4135;

    // 0x141c0a847: mov r8, rdx
    r8 = v4135;

    // 0x141c0a851: xor rax, r15
    rax = t130;

    // 0x141c0a854: imul rax, r15
    rax = t131;

    // 0x141c0a858: mov rcx, rax
    rcx = v4262;

    // 0x141c0a85b: shr rcx, 0x3c
    rcx = t132;

    // 0x141c0a85f: mov r12, rax
    r12 = v4262;

    // 0x141c0a862: shr r12, 0x20
    r12 = t133;

    // 0x141c0a866: shr r12, cl
    r12 = t134;

    // 0x141c0a869: xor r12, rax
    r12 = t135;

    // 0x141c0a86c: imul r12, r15
    r12 = t136;

    // 0x141c0a870: xor r12, r13
    r12 = t137;

    // 0x141c0a884: sete dl
    rdx = t138;

    // 0x141c0a894: mov r15, r8
    r15 = v4242;

    // 0x141c0a897: xor r15, rax
    r15 = t139;

    // 0x141c0a89a: imul r15, rax
    r15 = t140;

    // 0x141c0a89e: mov rcx, r15
    rcx = v4347;

    // 0x141c0a8a1: shr rcx, 0x3c
    rcx = t141;

    // 0x141c0a8a5: mov r12, r15
    r12 = v4347;

    // 0x141c0a8a8: shr r12, 0x20
    r12 = t142;

    // 0x141c0a8ac: shr r12, cl
    r12 = t143;

    // 0x141c0a8af: xor r12, r15
    r12 = t144;

    // 0x141c0a8b2: imul r12, rax
    r12 = t145;

    // 0x141c0a8b6: xor r12, r13
    r12 = t146;

    // 0x141c0a8cb: sete r15b
    r15 = t147;

    // 0x141c0a8d3: and dl, r11b
    rdx = t148;

    // 0x141c0a8d6: and dl, r15b
    rdx = t149;

    // 0x141c0a8d9: movzx ecx, dl
    rcx = t150;

    // 0x141c0a8e9: or rdi, rdx
    rdi = v4439;

    // 0x141c0a8f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2841;

    // 0x141c0a8fd: or rdx, rax
    rdx = v4479;

    // 0x141c0a900: or rdx, rcx
    rdx = v4481;

    // 0x141c0a90a: or rdx, rdi
    rdx = v4488;

    // 0x141c0a91e: imul rax, rdx
    rax = v4524;

    // 0x141c0a936: mov rax, qword ptr [rbp - 0x90]
    rax = v3384;

    // 0x141c0a93d: or rax, qword ptr [rbp - 0x20]
    rax = t151;

    // 0x141c0a941: or r10, rax
    r10 = t152;

    // 0x141c0a944: or r10, qword ptr [rbp - 0x48]
    r10 = t153;

    // 0x141c0a94f: or r10, rax
    r10 = v4567;

    // 0x141c0a952: or r10, rdi
    r10 = v4587;

    // 0x141c0a955: mov rax, rcx
    rax = v4432;

    // 0x141c0a958: or rax, qword ptr [rbp - 0x40]
    rax = v3781;

    // 0x141c0a95c: or rax, r10
    rax = t154;

    // 0x141c0a969: imul rcx, rax
    rcx = t155;

    // 0x141c0a977: add rax, rcx
    rax = t156;

    // 0x141c0a998: mov r15, r9
    r15 = v4055;

    // 0x141c0a9ab: mov r8, qword ptr [rbp - 0x88]
    r8 = v2946;

    // 0x141c0a9b2: imul rcx, r8
    rcx = v4674;

    // 0x141c0a9b6: mov rax, qword ptr [rbp - 0xc0]
    rax = v2970;

    // 0x141c0a9c3: mov rdx, rax
    rdx = v4698;

    // 0x141c0a9d8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2914;

    // 0x141c0a9e5: add rsi, rax
    rsi = v4732;

    // 0x141c0aa16: imul rdi, r8
    rdi = v4787;

    // 0x141c0aa1a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x141c0aa1e: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x141c0aa43: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3734;

    // 0x141c0aa4e: sub rcx, rdx
    rcx = t157;

    // 0x141c0aa5e: add rax, rcx
    rax = t158;

    // 0x141c0aa6b: add r13, rax
    r13 = t159;

    // 0x141c0aa7b: add rax, rcx
    rax = t160;

    // 0x141c0aa88: add r12, rax
    r12 = t161;

    // 0x141c0aa98: add rax, rcx
    rax = t162;

    // 0x141c0aaa5: add r14, rax
    r14 = t163;

    // 0x141c0aab5: mov rax, r10
    rax = v4722;

    // 0x141c0ab22: mov r10, qword ptr [rbp - 0x18]
    r10 = v2871;

    // 0x141c0ab26: mov rsi, r10
    rsi = v5062;

    // 0x141c0ab3e: add rdi, rcx
    rdi = t164;

    // 0x141c0ab4b: add rcx, rdi
    rcx = t165;

    // 0x141c0ab4e: mov rsi, rcx
    rsi = v5100;

    // 0x141c0ab51: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x141c0ab55: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4532;

    // 0x141c0ab5c: imul rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x141c0ab6b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4625;

    // 0x141c0ab6f: imul rdx, qword ptr [rcx + 0x150]
    rdx = t166;

    // 0x141c0ac05: mov rbx, r10
    rbx = v5062;

    // 0x141c0ac90: mov r9, rdx
    r9 = v5460;

    // 0x141c0acb0: mov r10, rdx
    r10 = v5489;

    // 0x141c0aced: mov r11, rax
    r11 = v5545;

    // 0x141c0acfa: mov r14, qword ptr [rbp - 0x148]
    r14 = v4135;

    // 0x141c0ad01: mov rdi, r14
    rdi = v5557;

    // 0x141c0ad04: xor rdi, rax
    rdi = t167;

    // 0x141c0ad07: imul rdi, rax
    rdi = t168;

    // 0x141c0ad0b: mov rcx, rdi
    rcx = v5568;

    // 0x141c0ad0e: shr rcx, 0x3c
    rcx = t169;

    // 0x141c0ad12: mov rdx, rdi
    rdx = v5568;

    // 0x141c0ad15: shr rdx, 0x20
    rdx = t170;

    // 0x141c0ad19: shr rdx, cl
    rdx = t171;

    // 0x141c0ad1c: xor rdx, rdi
    rdx = t172;

    // 0x141c0ad1f: imul rdx, rax
    rdx = t173;

    // 0x141c0ad23: xor rdx, qword ptr [rbp - 0xa8]
    rdx = t174;

    // 0x141c0ad72: add rax, rdx
    rax = t175;

    // 0x141c0ad77: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3269;

    // 0x141c0ad7e: or rcx, qword ptr [rbp - 0xa0]
    rcx = t176;

    // 0x141c0ad85: sete dil
    rdi = t177;

    // 0x141c0ad93: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3397;

    // 0x141c0ad97: xor rsi, r10
    rsi = t178;

    // 0x141c0ad9a: imul rsi, r10
    rsi = t179;

    // 0x141c0ad9e: mov rcx, rsi
    rcx = v5740;

    // 0x141c0ada1: shr rcx, 0x3c
    rcx = t180;

    // 0x141c0ada5: mov rdx, rsi
    rdx = v5740;

    // 0x141c0ada8: shr rdx, 0x20
    rdx = t181;

    // 0x141c0adac: shr rdx, cl
    rdx = t182;

    // 0x141c0adaf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3371;

    // 0x141c0adb3: and ecx, edi
    rcx = t183;

    // 0x141c0adb9: xor rdx, rsi
    rdx = t184;

    // 0x141c0adbc: imul rdx, r10
    rdx = t185;

    // 0x141c0adc0: xor rdx, qword ptr [rbp - 0x78]
    rdx = t186;

    // 0x141c0adc4: mov rdi, rdx
    rdi = v5801;

    // 0x141c0adce: imul rax, rcx
    rax = t187;

    // 0x141c0addc: sub rcx, rax
    rcx = t188;

    // 0x141c0addf: imul rcx, qword ptr [rbp - 0x48]
    rcx = v5827;

    // 0x141c0ade4: add rcx, rax
    rcx = t189;

    // 0x141c0ade7: sub rdi, rcx
    rdi = t190;

    // 0x141c0adf4: add rax, rdi
    rax = t191;

    // 0x141c0adf7: imul rax, qword ptr [rbp - 0x40]
    rax = t192;

    // 0x141c0adfc: add rax, rcx
    rax = t193;

    // 0x141c0ae09: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3734;

    // 0x141c0ae0d: xor rdx, r8
    rdx = t194;

    // 0x141c0ae10: imul rdx, r8
    rdx = t195;

    // 0x141c0ae14: mov rcx, rdx
    rcx = v5888;

    // 0x141c0ae17: shr rcx, 0x3c
    rcx = t196;

    // 0x141c0ae1b: mov rdi, rdx
    rdi = v5888;

    // 0x141c0ae1e: shr rdi, 0x20
    rdi = t197;

    // 0x141c0ae22: shr rdi, cl
    rdi = t198;

    // 0x141c0ae25: xor rdi, rdx
    rdi = t199;

    // 0x141c0ae28: imul rdi, r8
    rdi = t200;

    // 0x141c0ae2c: xor rdi, qword ptr [rbp - 0x60]
    rdi = t201;

    // 0x141c0ae3a: sub rdx, rax
    rdx = t202;

    // 0x141c0ae42: sub rdi, rax
    rdi = t203;

    // 0x141c0ae45: sub rdi, rdx
    rdi = v5949;

    // 0x141c0ae52: mov r8, r14
    r8 = v5557;

    // 0x141c0ae55: xor r8, rsi
    r8 = t204;

    // 0x141c0ae58: imul r8, rsi
    r8 = t205;

    // 0x141c0ae5c: mov rcx, r8
    rcx = v5976;

    // 0x141c0ae5f: shr rcx, 0x3c
    rcx = t206;

    // 0x141c0ae63: mov r9, r8
    r9 = v5976;

    // 0x141c0ae66: shr r9, 0x20
    r9 = t207;

    // 0x141c0ae6a: shr r9, cl
    r9 = t208;

    // 0x141c0ae77: add rcx, rdi
    rcx = t209;

    // 0x141c0ae7a: xor r9, r8
    r9 = t210;

    // 0x141c0ae7d: imul r9, rsi
    r9 = t211;

    // 0x141c0ae81: xor r9, qword ptr [rbp - 0x58]
    r9 = t212;

    // 0x141c0ae95: add rsi, rax
    rsi = v5869;

    // 0x141c0ae98: mov rdi, r9
    rdi = v6026;

    // 0x141c0ae9b: sub rdi, rax
    rdi = t213;

    // 0x141c0ae9e: sub rdi, rdx
    rdi = v6060;

    // 0x141c0aea1: sub rdi, rcx
    rdi = v6068;

    // 0x141c0aeae: sub rax, rsi
    rax = t214;

    // 0x141c0aeb9: sub rdi, rax
    rdi = v6076;

    // 0x141c0aec6: add rcx, rdi
    rcx = t215;

    // 0x141c0aec9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2673;

    // 0x141c0aecd: mov rdx, qword ptr [rdi]
    rdx = v2710;

    // 0x141c0aed7: add rsi, rdx
    rsi = t216;

    // 0x141c0aeda: add rsi, rax
    rsi = v6131;

    // 0x141c0aee7: add rax, rsi
    rax = t217;

    // 0x141c0aef2: add rax, rcx
    rax = v6149;

    // 0x141c0aefd: mov r9, r14
    r9 = v5557;

    // 0x141c0af00: mov eax, r9d
    rax = t218;

    // 0x141c0af03: and eax, ecx
    rax = t219;

    // 0x141c0af05: add eax, eax
    rax = t220;

    // 0x141c0af07: lea ebx, [r14 + rcx]
    rbx = t221;

    // 0x141c0af0b: mov r10, rcx
    r10 = v6180;

    // 0x141c0af0e: mov edi, ebx
    rdi = t221;

    // 0x141c0af10: sub ebx, eax
    rbx = t222;

    // 0x141c0af17: mov esi, r9d
    rsi = t223;

    // 0x141c0af1a: and esi, eax
    rsi = t224;

    // 0x141c0af1c: and edi, eax
    rdi = t225;

    // 0x141c0af1e: and ebx, eax
    rbx = t226;

    // 0x141c0af20: mov r15, r14
    r15 = v5557;

    // 0x141c0af23: shr r15, 0x1c
    r15 = t227;

    // 0x141c0af27: mov r14d, r15d
    r14 = t228;

    // 0x141c0af2a: and r14d, eax
    r14 = t229;

    // 0x141c0af2d: mov r11, rcx
    r11 = v6180;

    // 0x141c0af34: mov rax, r9
    rax = v6182;

    // 0x141c0af37: shr rax, 0x1b
    rax = t230;

    // 0x141c0af46: and ecx, eax
    rcx = t231;

    // 0x141c0af4c: seta dl
    rdx = t232;

    // 0x141c0af53: seta sil
    rsi = t233;

    // 0x141c0af57: lea edi, [r15 + r11]
    rdi = t234;

    // 0x141c0af5b: add edi, edx
    rdi = t235;

    // 0x141c0af5d: mov r12d, edi
    r12 = t235;

    // 0x141c0af60: sub edi, ecx
    rdi = t236;

    // 0x141c0af62: sub edi, esi
    rdi = t237;

    // 0x141c0af64: mov r13d, edi
    r13 = t237;

    // 0x141c0af67: shl rdi, 0x1c
    rdi = t238;

    // 0x141c0af6b: or rbx, rdi
    rbx = t239;

    // 0x141c0af6e: mov rax, r10
    rax = v6207;

    // 0x141c0af7c: mov rdi, r9
    rdi = v6182;

    // 0x141c0af7f: shr rdi, 0x37
    rdi = t240;

    // 0x141c0af8a: mov r8d, edi
    r8 = t241;

    // 0x141c0af96: and r12d, r10d
    r12 = t242;

    // 0x141c0af99: and r13d, r10d
    r13 = t243;

    // 0x141c0af9c: mov r10, rax
    r10 = v6395;

    // 0x141c0afa3: mov rax, r9
    rax = v6182;

    // 0x141c0afa6: shr rax, 0x38
    rax = t244;

    // 0x141c0afaa: mov rdi, rax
    rdi = v6474;

    // 0x141c0afb7: seta r14b
    r14 = t245;

    // 0x141c0afbb: add r11d, edx
    r11 = t246;

    // 0x141c0afc5: sete r11b
    r11 = t247;

    // 0x141c0afc9: and dl, r11b
    rdx = t248;

    // 0x141c0afcc: or dl, r14b
    rdx = t249;

    // 0x141c0afd2: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x141c0afd6: mov r13, qword ptr [r11 + 8]
    r13 = v2048;

    // 0x141c0aff0: mov rax, qword ptr [r11 + 0x30]
    rax = v2050;

    // 0x141c0b011: mov rax, qword ptr [r11 + 0xf0]
    rax = v2406;

    // 0x141c0b01f: mov rax, qword ptr [r11 + 0x170]
    rax = v2049;

    // 0x141c0b04a: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3021;

    // 0x141c0b05c: seta r11b
    r11 = t250;

    // 0x141c0b060: add ecx, esi
    rcx = t251;

    // 0x141c0b062: neg ecx
    rcx = t252;

    // 0x141c0b06a: sete al
    rax = t253;

    // 0x141c0b06d: and sil, al
    rsi = t254;

    // 0x141c0b070: or sil, r11b
    rsi = t255;

    // 0x141c0b073: add sil, r8b
    rsi = t255;

    // 0x141c0b076: add r10b, dil
    r10 = t256;

    // 0x141c0b079: add r10b, dl
    r10 = t257;

    // 0x141c0b07c: sub r10b, sil
    r10 = t258;

    // 0x141c0b07f: movzx eax, r10b
    rax = t259;

    // 0x141c0b083: shl rax, 0x38
    rax = t260;

    // 0x141c0b091: and rbx, rcx
    rbx = t261;

    // 0x141c0b094: or rbx, rax
    rbx = t262;

    // 0x141c0b097: sub r13, rbx
    r13 = t263;

    // 0x141c0b09a: mov rsi, r13
    rsi = v6784;

    // 0x141c0b09d: imul rsi, qword ptr [rbp - 0x50]
    rsi = t264;

    // 0x141c0b0a2: mov eax, r9d
    rax = t265;

    // 0x141c0b0a5: and eax, 0x7f812a4
    rax = t266;

    // 0x141c0b0aa: add eax, eax
    rax = t267;

    // 0x141c0b0ac: neg eax
    rax = t268;

    // 0x141c0b0ae: add eax, r9d
    rax = t269;

    // 0x141c0b0b1: add eax, 0xff812a4
    rax = t270;

    // 0x141c0b0bb: lea r10d, [r9 + rdi]
    r10 = t271;

    // 0x141c0b0c4: and r10d, ecx
    r10 = t272;

    // 0x141c0b0c7: and eax, ecx
    rax = t273;

    // 0x141c0b0cf: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6280;

    // 0x141c0b0d6: and edx, 0x1291aaf
    rdx = t274;

    // 0x141c0b0e1: setb cl
    rcx = t275;

    // 0x141c0b0ea: seta r11b
    r11 = t276;

    // 0x141c0b0f8: mov r9, qword ptr [rbp - 0x70]
    r9 = v4740;

    // 0x141c0b0fc: mov r10, qword ptr [rbp - 0x68]
    r10 = v4832;

    // 0x141c0b104: add r15d, ecx
    r15 = t277;

    // 0x141c0b10c: lea r10d, [r15 + rdi]
    r10 = t278;

    // 0x141c0b110: mov r14d, r10d
    r14 = t278;

    // 0x141c0b113: sub r10d, edx
    r10 = t279;

    // 0x141c0b116: sub r10d, r11d
    r10 = t280;

    // 0x141c0b119: mov r12d, r10d
    r12 = t280;

    // 0x141c0b11c: shl r10, 0x1c
    r10 = t281;

    // 0x141c0b120: or rax, r10
    rax = t282;

    // 0x141c0b123: and r14d, r8d
    r14 = t283;

    // 0x141c0b126: and r12d, r8d
    r12 = t284;

    // 0x141c0b12c: setb dil
    rdi = t285;

    // 0x141c0b137: sete r8b
    r8 = t286;

    // 0x141c0b13b: and cl, r8b
    rcx = t287;

    // 0x141c0b13e: or cl, dil
    rcx = t288;

    // 0x141c0b14b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5066;

    // 0x141c0b154: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5173;

    // 0x141c0b161: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5188;

    // 0x141c0b16e: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5203;

    // 0x141c0b17b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v5218;

    // 0x141c0b188: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5233;

    // 0x141c0b195: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5248;

    // 0x141c0b1a2: seta dil
    rdi = t289;

    // 0x141c0b1a6: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v5263;

    // 0x141c0b1b2: add edx, r11d
    rdx = t290;

    // 0x141c0b1b5: sete r8b
    r8 = t291;

    // 0x141c0b1b9: and r11b, r8b
    r11 = t292;

    // 0x141c0b1bc: or r11b, dil
    r11 = t293;

    // 0x141c0b1bf: add r11b, byte ptr [rbp - 0x128]
    r11 = t294;

    // 0x141c0b1c6: add cl, byte ptr [rbp - 0x118]
    rcx = t295;

    // 0x141c0b1cc: not r11b
    r11 = t296;

    // 0x141c0b1cf: add r11b, cl
    r11 = t297;

    // 0x141c0b1d2: movzx ecx, r11b
    rcx = t298;

    // 0x141c0b1d6: shl rcx, 0x38
    rcx = t299;

    // 0x141c0b1e4: and rax, rdx
    rax = t300;

    // 0x141c0b1e7: or rax, rcx
    rax = t301;

    // 0x141c0b1ea: sub rax, rbx
    rax = t302;

    // 0x141c0b1ed: lea rcx, [rsi + rbx]
    rcx = t303;

    // 0x141c0b1f1: sub rax, rsi
    rax = t304;

    // 0x141c0b1f4: sub r13, rsi
    r13 = t305;

    // 0x141c0b1f7: imul rax, qword ptr [rbp - 0x48]
    rax = v7230;

    // 0x141c0b1fc: add rcx, rax
    rcx = t306;

    // 0x141c0b1ff: sub r13, rax
    r13 = t307;

    // 0x141c0b202: mov rax, qword ptr [rbp - 0x28]
    rax = v4574;

    // 0x141c0b206: or rax, qword ptr [rbp - 0xd8]
    rax = v4432;

    // 0x141c0b20d: or rax, qword ptr [rbp - 0xf8]
    rax = v4452;

    // 0x141c0b214: or rax, qword ptr [rbp - 0x40]
    rax = v3781;

    // 0x141c0b21c: imul r13, rax
    r13 = t308;

    // 0x141c0b220: add r13, rcx
    r13 = t309;

    // 0x141c0b231: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6561;

    // 0x141c0b238: sub rsi, rdx
    rsi = v7325;

    // 0x141c0b240: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6548;

    // 0x141c0b247: sbb r12, rcx
    r12 = v7337;

    // 0x141c0b24a: mov al, byte ptr [rbp - 2]
    rax = t310;

    // 0x141c0b24d: and al, byte ptr [rbp - 1]
    rax = t311;

    // 0x141c0b250: and al, byte ptr [rbp - 0xb0]
    rax = t312;

    // 0x141c0b256: movzx eax, al
    rax = t313;

    // 0x141c0b25c: or rax, qword ptr [rbp - 0xc8]
    rax = v4439;

    // 0x141c0b26f: add rsi, rdx
    rsi = v7327;

    // 0x141c0b281: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6613;

    // 0x141c0b288: mov r8, rdx
    r8 = v7431;

    // 0x141c0b28e: mov rax, rdx
    rax = v7431;

    // 0x141c0b291: mov r13, rdx
    r13 = v7431;

    // 0x141c0b2a2: mov r10, r11
    r10 = v7460;

    // 0x141c0b2b0: add r10, rbx
    r10 = v7473;

    // 0x141c0b2ba: mov rsi, rcx
    rsi = v7485;

    // 0x141c0b2c1: add rsi, r10
    rsi = v7477;

    // 0x141c0b33c: mov rcx, rdi
    rcx = v7515;

    // 0x141c0b34b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5066;

    // 0x141c0b368: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v5302;

    // 0x141c0b3b5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5343;

    // 0x141c0b3c0: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5626;

    // 0x141c0b3cb: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v5641;

    // 0x141c0b3d6: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v5656;

    // 0x141c0b3e1: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5671;

    // 0x141c0b3ec: mov r11, rbx
    r11 = v7712;

    // 0x141c0b418: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v5686;

    // 0x141c0b436: mov r15, qword ptr [rbp - 0x60]
    r15 = v6161;

    // 0x141c0b43a: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x141c0b441: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7304;

    // 0x141c0b450: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7402;

    // 0x141c0b45b: mov r12, rax
    r12 = v8068;

    // 0x141c0b47b: mov rax, qword ptr [rbp - 0x1e8]
    rax = v2811;

    // 0x141c0b482: or rax, qword ptr [rbp - 0x1e0]
    rax = v4461;

    // 0x141c0b489: mov r11, qword ptr [rbp - 0x28]
    r11 = v4574;

    // 0x141c0b48d: or rax, r11
    rax = v8178;

    // 0x141c0b490: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4432;

    // 0x141c0b497: or rax, r10
    rax = v8187;

    // 0x141c0b49a: or rax, qword ptr [rbp - 0xf8]
    rax = v4452;

    // 0x141c0b4a1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3781;

    // 0x141c0b4a5: or rax, r8
    rax = v8203;

    // 0x141c0b4a8: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6574;

    // 0x141c0b4af: sub rcx, r9
    rcx = t314;

    // 0x141c0b4b2: imul rcx, rax
    rcx = t315;

    // 0x141c0b4b6: add rcx, r9
    rcx = t316;

    // 0x141c0b4cf: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5772;

    // 0x141c0b4d3: mov rax, rbx
    rax = v8254;

    // 0x141c0b4d6: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6207;

    // 0x141c0b4dd: imul rax, rdi
    rax = t317;

    // 0x141c0b4eb: imul rdx, rax
    rdx = t318;

    // 0x141c0b4f9: imul rsi, rax
    rsi = t319;

    // 0x141c0b511: add rdx, rdi
    rdx = t320;

    // 0x141c0b514: mov rcx, rax
    rcx = v8286;

    // 0x141c0b51a: add rcx, rsi
    rcx = t321;

    // 0x141c0b51d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3621;

    // 0x141c0b521: imul rcx, rdi
    rcx = v8312;

    // 0x141c0b525: add rdx, rcx
    rdx = t322;

    // 0x141c0b528: sub rsi, rcx
    rsi = t323;

    // 0x141c0b52b: mov r14, qword ptr [rbp - 0x70]
    r14 = v7282;

    // 0x141c0b52f: imul rsi, r14
    rsi = t324;

    // 0x141c0b533: add rsi, rdx
    rsi = t325;

    // 0x141c0b545: mov r9, qword ptr [rbp - 0x160]
    r9 = v6600;

    // 0x141c0b54c: sub rcx, r9
    rcx = v8369;

    // 0x141c0b554: mov rsi, qword ptr [rbp - 0x168]
    rsi = v6587;

    // 0x141c0b55b: sbb rdx, rsi
    rdx = v8381;

    // 0x141c0b55e: mov r13, qword ptr [rbp - 0x18]
    r13 = v7376;

    // 0x141c0b56a: add rcx, r9
    rcx = v8371;

    // 0x141c0b57a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5114;

    // 0x141c0b589: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5131;

    // 0x141c0b595: mov r9, qword ptr [rbp - 0x58]
    r9 = v6626;

    // 0x141c0b599: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6669;

    // 0x141c0b5a0: sub r9, rdx
    r9 = v8467;

    // 0x141c0b5a3: mov rcx, r9
    rcx = v8471;

    // 0x141c0b5a6: imul rcx, rbx
    rcx = t326;

    // 0x141c0b5aa: sub rax, rdx
    rax = v8286;

    // 0x141c0b5ad: add rdx, rcx
    rdx = v8481;

    // 0x141c0b5b0: sub rax, rcx
    rax = t327;

    // 0x141c0b5b3: sub r9, rcx
    r9 = t328;

    // 0x141c0b5b6: imul rax, rdi
    rax = v8501;

    // 0x141c0b5ba: mov rsi, rdi
    rsi = v8320;

    // 0x141c0b5bd: add rdx, rax
    rdx = t329;

    // 0x141c0b5c0: sub r9, rax
    r9 = t330;

    // 0x141c0b5c3: imul r9, r14
    r9 = t331;

    // 0x141c0b5c7: add r9, rdx
    r9 = t332;

    // 0x141c0b5dc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6652;

    // 0x141c0b5e0: sub rax, rdi
    rax = v8564;

    // 0x141c0b5e8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6639;

    // 0x141c0b5ec: sbb rcx, rdx
    rcx = v8576;

    // 0x141c0b5f7: add rax, rdi
    rax = v8566;

    // 0x141c0b60d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5608;

    // 0x141c0b614: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5801;

    // 0x141c0b61b: sub rdx, rcx
    rdx = t333;

    // 0x141c0b628: add rax, rdx
    rax = t334;

    // 0x141c0b62b: mov rdi, r8
    rdi = v8203;

    // 0x141c0b62e: imul rax, r8
    rax = t335;

    // 0x141c0b632: add rax, rcx
    rax = t336;

    // 0x141c0b63f: sub rcx, rax
    rcx = t337;

    // 0x141c0b642: mov r8, r11
    r8 = v8178;

    // 0x141c0b649: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6026;

    // 0x141c0b64d: sub rdx, rax
    rdx = t338;

    // 0x141c0b650: add rax, rcx
    rax = v8662;

    // 0x141c0b653: sub rdx, rcx
    rdx = v8688;

    // 0x141c0b660: sub rcx, rax
    rcx = t339;

    // 0x141c0b663: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4439;

    // 0x141c0b66e: sub rdx, rcx
    rdx = v8704;

    // 0x141c0b671: mov r11, rdx
    r11 = v8728;

    // 0x141c0b67e: add rdx, r11
    rdx = t340;

    // 0x141c0b681: add rax, qword ptr [rbp - 0x98]
    rax = t341;

    // 0x141c0b688: add rax, rcx
    rax = v8748;

    // 0x141c0b695: add rcx, rax
    rcx = t342;

    // 0x141c0b69c: add rcx, rdx
    rcx = v8766;

    // 0x141c0b6b8: mov rcx, rbx
    rcx = v8254;

    // 0x141c0b6bb: imul r11, rbx
    r11 = t343;

    // 0x141c0b6c9: add rax, r11
    rax = t344;

    // 0x141c0b6cc: imul rax, rsi
    rax = v8815;

    // 0x141c0b6d0: sub r11, rax
    r11 = t345;

    // 0x141c0b6dd: add rdx, r11
    rdx = t346;

    // 0x141c0b6e0: imul rdx, rdi
    rdx = t347;

    // 0x141c0b6ee: imul rcx, rsi
    rcx = t348;

    // 0x141c0b6f2: sub r11, rdx
    r11 = t349;

    // 0x141c0b6f5: add rsi, r11
    rsi = t350;

    // 0x141c0b6fc: sub r11, rsi
    r11 = v8855;

    // 0x141c0b709: add rdi, r11
    rdi = t351;

    // 0x141c0b714: sub r11, rdi
    r11 = v8875;

    // 0x141c0b721: add r8, r11
    r8 = t352;

    // 0x141c0b728: sub r11, r8
    r11 = v8897;

    // 0x141c0b735: add r9, r11
    r9 = t353;

    // 0x141c0b73c: add rcx, qword ptr [rbp - 0xc0]
    rcx = t354;

    // 0x141c0b743: add rcx, rax
    rcx = t355;

    // 0x141c0b746: add rcx, rdx
    rcx = t356;

    // 0x141c0b749: add rcx, rsi
    rcx = v8957;

    // 0x141c0b74c: add rcx, rdi
    rcx = v8965;

    // 0x141c0b74f: add rcx, r8
    rcx = v8973;

    // 0x141c0b752: add rcx, r9
    rcx = v8981;

    // 0x141c0b75f: add rax, rcx
    rax = t357;

    // 0x141c0b762: add rax, r15
    rax = t358;

    // 0x141c0b76c: pop rbp
    rbp = v2057;

    // 0x1403ce99f: mov rsp, r12
    rsp = v8126;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8081;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8226;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8348;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8441;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8454;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8543;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002569f: mov rsi, rdx
    rsi = v9097;

    // 0x1400256a2: mov rax, rcx
    rax = v9041;

    // 0x1400256a5: movabs rdx, 0x93ac86566e213664
    rdx = 0x93ac86566e213664;

    // 0x1400256af: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400256b9: mov r10, rcx
    r10 = v9041;

    // 0x1400256bc: imul r10, r9
    r10 = t359;

    // 0x1400256c0: mov rbx, r10
    rbx = v9185;

    // 0x1400256c3: shr rbx, 0x20
    rbx = t360;

    // 0x1400256c7: mov rcx, r10
    rcx = v9185;

    // 0x1400256ca: shr rcx, 0x3c
    rcx = t361;

    // 0x1400256ce: shr rbx, cl
    rbx = t362;

    // 0x1400256d1: xor rbx, r10
    rbx = t363;

    // 0x1400256d4: imul rbx, r9
    rbx = t364;

    // 0x1400256d8: xor rbx, rax
    rbx = t365;

    // 0x1400256de: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400256f1: imul rcx, rbx
    rcx = t366;

    // 0x1400256ff: xor rdi, rax
    rdi = t367;

    // 0x140025702: xor rdi, rcx
    rdi = t368;

    // 0x140025705: imul rbx, rdx
    rbx = t369;

    // 0x140025710: sub rax, rbx
    rax = t370;

    // 0x140025713: mov rcx, rdi
    rcx = v9260;

    // 0x140025716: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t378;
    *(uint8_t*)0x7fff001fee76 = t379;
    *(uint8_t*)0x7fff001fee75 = t380;
    *(uint8_t*)0x7fff001fee74 = t381;
    *(uint8_t*)0x7fff001fee73 = t382;
    *(uint8_t*)0x7fff001fee72 = t383;
    *(uint8_t*)0x7fff001fee71 = t384;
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
    *(uint8_t*)0x7fff001fee97 = t385;
    *(uint8_t*)0x7fff001fee96 = t386;
    *(uint8_t*)0x7fff001fee95 = t387;
    *(uint8_t*)0x7fff001fee94 = t388;
    *(uint8_t*)0x7fff001fee93 = t389;
    *(uint8_t*)0x7fff001fee92 = t390;
    *(uint8_t*)0x7fff001fee91 = t391;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t392;
    *(uint8_t*)0x7fff001feece = t393;
    *(uint8_t*)0x7fff001feecd = t394;
    *(uint8_t*)0x7fff001feecc = t395;
    *(uint8_t*)0x7fff001feecb = t396;
    *(uint8_t*)0x7fff001feeca = t397;
    *(uint8_t*)0x7fff001feec9 = t398;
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
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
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
    *(uint8_t*)0x7fff001fef2f = t406;
    *(uint8_t*)0x7fff001fef2e = t407;
    *(uint8_t*)0x7fff001fef2d = t408;
    *(uint8_t*)0x7fff001fef2c = t409;
    *(uint8_t*)0x7fff001fef2b = t410;
    *(uint8_t*)0x7fff001fef2a = t411;
    *(uint8_t*)0x7fff001fef29 = t412;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t413;
    *(uint8_t*)0x7fff001fef3e = t414;
    *(uint8_t*)0x7fff001fef3d = t415;
    *(uint8_t*)0x7fff001fef3c = t416;
    *(uint8_t*)0x7fff001fef3b = t417;
    *(uint8_t*)0x7fff001fef3a = t418;
    *(uint8_t*)0x7fff001fef39 = t419;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t420;
    *(uint8_t*)0x7fff001fef46 = t421;
    *(uint8_t*)0x7fff001fef45 = t422;
    *(uint8_t*)0x7fff001fef44 = t423;
    *(uint8_t*)0x7fff001fef43 = t424;
    *(uint8_t*)0x7fff001fef42 = t425;
    *(uint8_t*)0x7fff001fef41 = t426;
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
    *(uint8_t*)0x7fff001fef67 = t427;
    *(uint8_t*)0x7fff001fef66 = t428;
    *(uint8_t*)0x7fff001fef65 = t429;
    *(uint8_t*)0x7fff001fef64 = t430;
    *(uint8_t*)0x7fff001fef63 = t431;
    *(uint8_t*)0x7fff001fef62 = t432;
    *(uint8_t*)0x7fff001fef61 = t433;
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
    *(uint8_t*)0x7fff001fef97 = t434;
    *(uint8_t*)0x7fff001fef96 = t435;
    *(uint8_t*)0x7fff001fef95 = t436;
    *(uint8_t*)0x7fff001fef94 = t437;
    *(uint8_t*)0x7fff001fef93 = t438;
    *(uint8_t*)0x7fff001fef92 = t439;
    *(uint8_t*)0x7fff001fef91 = t440;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t441;
    *(uint8_t*)0x7fff001fef9e = t442;
    *(uint8_t*)0x7fff001fef9d = t443;
    *(uint8_t*)0x7fff001fef9c = t444;
    *(uint8_t*)0x7fff001fef9b = t445;
    *(uint8_t*)0x7fff001fef9a = t446;
    *(uint8_t*)0x7fff001fef99 = t447;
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
    *(uint8_t*)0x7fff001fefb7 = t448;
    *(uint8_t*)0x7fff001fefb6 = t449;
    *(uint8_t*)0x7fff001fefb5 = t450;
    *(uint8_t*)0x7fff001fefb4 = t451;
    *(uint8_t*)0x7fff001fefb3 = t452;
    *(uint8_t*)0x7fff001fefb2 = t453;
    *(uint8_t*)0x7fff001fefb1 = t454;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403fe2bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142724c14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142724c25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c0a386: push rbp
    *(uint8_t*)0x7fff001fee37 = t427;
    *(uint8_t*)0x7fff001fee36 = t428;
    *(uint8_t*)0x7fff001fee35 = t429;
    *(uint8_t*)0x7fff001fee34 = t430;
    *(uint8_t*)0x7fff001fee33 = t431;
    *(uint8_t*)0x7fff001fee32 = t432;
    *(uint8_t*)0x7fff001fee31 = t433;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c0a3a5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7829ff82514b90f;

    // 0x141c0a3ab: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2811;

    // 0x141c0a3be: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb715901789ef66b;

    // 0x141c0a3c4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2841;

    // 0x141c0a3d4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc335ebaa0a7dd5d2;

    // 0x141c0a3da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x141c0a3ea: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdb715901789ef66c;

    // 0x141c0a3f0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x141c0a3fc: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2914;

    // 0x141c0a40f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7829ff82514b910;

    // 0x141c0a426: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x84;
    *(uint8_t*)0x7fff001fed4e = 0x7d;
    *(uint8_t*)0x7fff001fed4d = 0x66;
    *(uint8_t*)0x7fff001fed4c = 0xde;
    *(uint8_t*)0x7fff001fed4b = 0x3a;
    *(uint8_t*)0x7fff001fed4a = 0x46;
    *(uint8_t*)0x7fff001fed49 = 0x89;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141c0a437: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2970;

    // 0x141c0a460: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3021;

    // 0x141c0a4d4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v3160;

    // 0x141c0a4de: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3178;

    // 0x141c0a50e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v3129;

    // 0x141c0a528: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t469;
    *(uint8_t*)0x7fff001fed9e = t470;
    *(uint8_t*)0x7fff001fed9d = t471;
    *(uint8_t*)0x7fff001fed9c = t472;
    *(uint8_t*)0x7fff001fed9b = t473;
    *(uint8_t*)0x7fff001fed9a = t474;
    *(uint8_t*)0x7fff001fed99 = t475;
    *(uint64_t*)0x7fff001fed98 = v3269;

    // 0x141c0a570: cmp r8, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x141c0a576: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3371;

    // 0x141c0a57d: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3384;

    // 0x141c0a601: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t477;
    *(uint8_t*)0x7fff001fedb6 = t478;
    *(uint8_t*)0x7fff001fedb5 = t479;
    *(uint8_t*)0x7fff001fedb4 = t480;
    *(uint8_t*)0x7fff001fedb3 = t481;
    *(uint8_t*)0x7fff001fedb2 = t482;
    *(uint8_t*)0x7fff001fedb1 = t483;
    *(uint64_t*)0x7fff001fedb0 = v3397;

    // 0x141c0a627: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t484;
    *(uint8_t*)0x7fff001fedbe = t485;
    *(uint8_t*)0x7fff001fedbd = t486;
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint8_t*)0x7fff001fedbb = t488;
    *(uint8_t*)0x7fff001fedba = t489;
    *(uint8_t*)0x7fff001fedb9 = t490;
    *(uint64_t*)0x7fff001fedb8 = v3486;

    // 0x141c0a63e: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2946;

    // 0x141c0a648: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3621;

    // 0x141c0a692: cmp r14, rcx
    *(bytes<0>*)<sym> = t491;

    // 0x141c0a6c2: movzx ecx, bl
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x141c0a6c5: and eax, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x141c0a6c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t495;
    *(uint8_t*)0x7fff001fedf6 = t496;
    *(uint8_t*)0x7fff001fedf5 = t497;
    *(uint8_t*)0x7fff001fedf4 = t498;
    *(uint8_t*)0x7fff001fedf3 = t499;
    *(uint8_t*)0x7fff001fedf2 = t500;
    *(uint8_t*)0x7fff001fedf1 = t501;
    *(uint64_t*)0x7fff001fedf0 = v3781;

    // 0x141c0a718: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141c0a71f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t502;
    *(uint8_t*)0x7fff001fedfe = t503;
    *(uint8_t*)0x7fff001fedfd = t504;
    *(uint8_t*)0x7fff001fedfc = t505;
    *(uint8_t*)0x7fff001fedfb = t506;
    *(uint8_t*)0x7fff001fedfa = t507;
    *(uint8_t*)0x7fff001fedf9 = t508;
    *(uint64_t*)0x7fff001fedf8 = v3734;

    // 0x141c0a742: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t509;
    *(uint8_t*)0x7fff001fedd6 = t510;
    *(uint8_t*)0x7fff001fedd5 = t511;
    *(uint8_t*)0x7fff001fedd4 = t512;
    *(uint8_t*)0x7fff001fedd3 = t513;
    *(uint8_t*)0x7fff001fedd2 = t514;
    *(uint8_t*)0x7fff001fedd1 = t515;
    *(uint64_t*)0x7fff001fedd0 = v3806;

    // 0x141c0a80b: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4184;

    // 0x141c0a82c: cmp r15, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x141c0a84a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t517;
    *(uint8_t*)0x7fff001fecee = t518;
    *(uint8_t*)0x7fff001feced = t519;
    *(uint8_t*)0x7fff001fecec = t520;
    *(uint8_t*)0x7fff001feceb = t521;
    *(uint8_t*)0x7fff001fecea = t522;
    *(uint8_t*)0x7fff001fece9 = t523;
    *(uint64_t*)0x7fff001fece8 = v4135;

    // 0x141c0a873: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t524;
    *(uint8_t*)0x7fff001fedde = t525;
    *(uint8_t*)0x7fff001feddd = t526;
    *(uint8_t*)0x7fff001feddc = t527;
    *(uint8_t*)0x7fff001feddb = t528;
    *(uint8_t*)0x7fff001fedda = t529;
    *(uint8_t*)0x7fff001fedd9 = t530;
    *(uint64_t*)0x7fff001fedd8 = v4220;

    // 0x141c0a881: cmp r12, rax
    *(bytes<0>*)<sym> = t531;

    // 0x141c0a887: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t532;
    *(uint8_t*)0x7fff001fee2e = t532;

    // 0x141c0a8c3: cmp r12, rax
    *(bytes<0>*)<sym> = t533;

    // 0x141c0a8cf: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t534;
    *(uint8_t*)0x7fff001fee2f = t534;

    // 0x141c0a8d9: movzx ecx, dl
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x141c0a8e2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4439;

    // 0x141c0a8f2: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4461;

    // 0x141c0a903: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4432;

    // 0x141c0a90d: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4452;

    // 0x141c0a92f: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4532;

    // 0x141c0a94b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4574;

    // 0x141c0a97a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v4625;

    // 0x141c0a9e8: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4740;

    // 0x141c0aa25: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v4801;

    // 0x141c0aa3f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4832;

    // 0x141c0ab2d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5066;

    // 0x141c0ab64: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t544;
    *(uint8_t*)0x7fff001fed66 = t545;
    *(uint8_t*)0x7fff001fed65 = t546;
    *(uint8_t*)0x7fff001fed64 = t547;
    *(uint8_t*)0x7fff001fed63 = t548;
    *(uint8_t*)0x7fff001fed62 = t549;
    *(uint8_t*)0x7fff001fed61 = t550;
    *(uint64_t*)0x7fff001fed60 = v5114;

    // 0x141c0ab77: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t551;
    *(uint8_t*)0x7fff001fee16 = t552;
    *(uint8_t*)0x7fff001fee15 = t553;
    *(uint8_t*)0x7fff001fee14 = t554;
    *(uint8_t*)0x7fff001fee13 = t555;
    *(uint8_t*)0x7fff001fee12 = t556;
    *(uint8_t*)0x7fff001fee11 = t557;
    *(uint64_t*)0x7fff001fee10 = v5131;

    // 0x141c0ab9c: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5173;

    // 0x141c0aba7: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5188;

    // 0x141c0abb2: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5203;

    // 0x141c0abbd: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5218;

    // 0x141c0abc8: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5233;

    // 0x141c0abd3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5248;

    // 0x141c0abde: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5263;

    // 0x141c0abf4: mov dword ptr [rbp - 0xdc], edi
    *(uint8_t*)0x7fff001fed57 = 0x3a;
    *(uint8_t*)0x7fff001fed56 = 0x46;
    *(uint8_t*)0x7fff001fed55 = 0x49;
    *(uint8_t*)0x7fff001fed54 = 0xe2;
    *(uint32_t*)0x7fff001fed54 = 0x3a4649e2;

    // 0x141c0abfe: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5302;

    // 0x141c0ac17: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x3a;
    *(uint8_t*)0x7fff001fed52 = 0x46;
    *(uint8_t*)0x7fff001fed51 = 0x25;
    *(uint8_t*)0x7fff001fed50 = 0xdc;
    *(uint32_t*)0x7fff001fed50 = 0x3a4625dc;

    // 0x141c0ac21: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5343;

    // 0x141c0ac44: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xae;
    *(uint8_t*)0x7fff001fedae = 0x68;
    *(uint8_t*)0x7fff001fedad = 0xd7;
    *(uint8_t*)0x7fff001fedac = 0xe3;
    *(uint8_t*)0x7fff001fedab = 0x61;
    *(uint8_t*)0x7fff001fedaa = 0xed;
    *(uint8_t*)0x7fff001feda9 = 0x35;
    *(uint64_t*)0x7fff001feda8 = v5376;

    // 0x141c0ac4f: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v5395;

    // 0x141c0ad2a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t558;
    *(uint8_t*)0x7fff001fed8e = t559;
    *(uint8_t*)0x7fff001fed8d = t560;
    *(uint8_t*)0x7fff001fed8c = t561;
    *(uint8_t*)0x7fff001fed8b = t562;
    *(uint8_t*)0x7fff001fed8a = t563;
    *(uint8_t*)0x7fff001fed89 = t564;
    *(uint64_t*)0x7fff001fed88 = v5608;

    // 0x141c0ad35: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5626;

    // 0x141c0ad40: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5641;

    // 0x141c0ad4b: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5656;

    // 0x141c0ad56: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5671;

    // 0x141c0ad61: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5686;

    // 0x141c0adb3: and ecx, edi
    *(bytes<0>*)<sym> = t565;

    // 0x141c0adb5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t566;
    *(uint8_t*)0x7fff001fede6 = t567;
    *(uint8_t*)0x7fff001fede5 = t568;
    *(uint8_t*)0x7fff001fede4 = t569;
    *(uint8_t*)0x7fff001fede3 = t570;
    *(uint8_t*)0x7fff001fede2 = t571;
    *(uint8_t*)0x7fff001fede1 = t572;
    *(uint64_t*)0x7fff001fede0 = v5772;

    // 0x141c0adc7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t573;
    *(uint8_t*)0x7fff001fed96 = t574;
    *(uint8_t*)0x7fff001fed95 = t575;
    *(uint8_t*)0x7fff001fed94 = t576;
    *(uint8_t*)0x7fff001fed93 = t577;
    *(uint8_t*)0x7fff001fed92 = t578;
    *(uint8_t*)0x7fff001fed91 = t579;
    *(uint64_t*)0x7fff001fed90 = v5801;

    // 0x141c0ae85: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t580;
    *(uint8_t*)0x7fff001fedfe = t581;
    *(uint8_t*)0x7fff001fedfd = t582;
    *(uint8_t*)0x7fff001fedfc = t583;
    *(uint8_t*)0x7fff001fedfb = t584;
    *(uint8_t*)0x7fff001fedfa = t585;
    *(uint8_t*)0x7fff001fedf9 = t586;
    *(uint64_t*)0x7fff001fedf8 = v6026;

    // 0x141c0aed0: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xb3;
    *(uint8_t*)0x7fff001fed9e = 0x30;
    *(uint8_t*)0x7fff001fed9d = 0x5;
    *(uint8_t*)0x7fff001fed9c = 0xb7;
    *(uint8_t*)0x7fff001fed9b = 0xc5;
    *(uint8_t*)0x7fff001fed9a = 0xcb;
    *(uint8_t*)0x7fff001fed99 = 0x4c;
    *(uint64_t*)0x7fff001fed98 = v6118;

    // 0x141c0aef5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t587;
    *(uint8_t*)0x7fff001fedd6 = t588;
    *(uint8_t*)0x7fff001fedd5 = t589;
    *(uint8_t*)0x7fff001fedd4 = t590;
    *(uint8_t*)0x7fff001fedd3 = t591;
    *(uint8_t*)0x7fff001fedd2 = t592;
    *(uint8_t*)0x7fff001fedd1 = t593;
    *(uint64_t*)0x7fff001fedd0 = v6161;

    // 0x141c0af00: mov eax, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x141c0af03: and eax, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x141c0af05: add eax, eax
    *(bytes<0>*)<sym> = t596;

    // 0x141c0af07: lea ebx, [r14 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x141c0af10: sub ebx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x141c0af17: mov esi, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x141c0af1a: and esi, eax
    *(bytes<0>*)<sym> = t599;

    // 0x141c0af1c: and edi, eax
    *(bytes<0>*)<sym> = t600;

    // 0x141c0af1e: and ebx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x141c0af27: mov r14d, r15d
    *(bytes<0>*)<sym> = t602;

    // 0x141c0af2a: and r14d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x141c0af3b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t604;
    *(uint8_t*)0x7fff001fed16 = t605;
    *(uint8_t*)0x7fff001fed15 = t606;
    *(uint8_t*)0x7fff001fed14 = t607;
    *(uint8_t*)0x7fff001fed13 = t608;
    *(uint8_t*)0x7fff001fed12 = t609;
    *(uint8_t*)0x7fff001fed11 = t610;
    *(uint64_t*)0x7fff001fed10 = v6280;

    // 0x141c0af46: and ecx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x141c0af4a: cmp esi, edi
    *(bytes<0>*)<sym> = t612;

    // 0x141c0af51: cmp ebx, edi
    *(bytes<0>*)<sym> = t613;

    // 0x141c0af57: lea edi, [r15 + r11]
    *(bytes<0>*)<sym> = t614;

    // 0x141c0af5b: add edi, edx
    *(bytes<0>*)<sym> = t615;

    // 0x141c0af60: sub edi, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x141c0af62: sub edi, esi
    *(bytes<0>*)<sym> = t617;

    // 0x141c0af71: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v6207;

    // 0x141c0af83: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t618;
    *(uint8_t*)0x7fff001fed0e = t619;
    *(uint8_t*)0x7fff001fed0d = t620;
    *(uint8_t*)0x7fff001fed0c = t621;
    *(uint8_t*)0x7fff001fed0b = t622;
    *(uint8_t*)0x7fff001fed0a = t623;
    *(uint8_t*)0x7fff001fed09 = t624;
    *(uint64_t*)0x7fff001fed08 = v6417;

    // 0x141c0af8a: mov r8d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x141c0af96: and r12d, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x141c0af99: and r13d, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x141c0afad: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t628;
    *(uint8_t*)0x7fff001fed1e = t629;
    *(uint8_t*)0x7fff001fed1d = t630;
    *(uint8_t*)0x7fff001fed1c = t631;
    *(uint8_t*)0x7fff001fed1b = t632;
    *(uint8_t*)0x7fff001fed1a = t633;
    *(uint8_t*)0x7fff001fed19 = t634;
    *(uint64_t*)0x7fff001fed18 = v6474;

    // 0x141c0afb4: cmp r14d, r12d
    *(bytes<0>*)<sym> = t635;

    // 0x141c0afbb: add r11d, edx
    *(bytes<0>*)<sym> = t636;

    // 0x141c0afbe: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t637;

    // 0x141c0afcf: cmp r13d, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x141c0afde: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6548;

    // 0x141c0afe9: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6561;

    // 0x141c0aff4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t639;
    *(uint8_t*)0x7fff001fece6 = t640;
    *(uint8_t*)0x7fff001fece5 = t641;
    *(uint8_t*)0x7fff001fece4 = t642;
    *(uint8_t*)0x7fff001fece3 = t643;
    *(uint8_t*)0x7fff001fece2 = t644;
    *(uint8_t*)0x7fff001fece1 = t645;
    *(uint64_t*)0x7fff001fece0 = v6574;

    // 0x141c0afff: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6587;

    // 0x141c0b00a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6600;

    // 0x141c0b018: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6613;

    // 0x141c0b026: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t646;
    *(uint8_t*)0x7fff001fedde = t647;
    *(uint8_t*)0x7fff001feddd = t648;
    *(uint8_t*)0x7fff001feddc = t649;
    *(uint8_t*)0x7fff001feddb = t650;
    *(uint8_t*)0x7fff001fedda = t651;
    *(uint8_t*)0x7fff001fedd9 = t652;
    *(uint64_t*)0x7fff001fedd8 = v6626;

    // 0x141c0b031: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6639;

    // 0x141c0b03c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6652;

    // 0x141c0b055: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6669;

    // 0x141c0b060: add ecx, esi
    *(bytes<0>*)<sym> = t653;

    // 0x141c0b062: neg ecx
    *(bytes<0>*)<sym> = t654;

    // 0x141c0b064: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t655;

    // 0x141c0b07f: movzx eax, r10b
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x141c0b0a2: mov eax, r9d
    *(bytes<0>*)<sym> = t594;

    // 0x141c0b0a5: and eax, 0x7f812a4
    *(bytes<0>*)<sym> = t658;

    // 0x141c0b0aa: add eax, eax
    *(bytes<0>*)<sym> = t659;

    // 0x141c0b0ac: neg eax
    *(bytes<0>*)<sym> = t660;

    // 0x141c0b0ae: add eax, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x141c0b0b1: add eax, 0xff812a4
    *(bytes<0>*)<sym> = t662;

    // 0x141c0b0bb: lea r10d, [r9 + rdi]
    *(bytes<0>*)<sym> = t663;

    // 0x141c0b0c4: and r10d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141c0b0c7: and eax, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x141c0b0d6: and edx, 0x1291aaf
    *(bytes<0>*)<sym> = t666;

    // 0x141c0b0de: cmp r10d, edi
    *(bytes<0>*)<sym> = t667;

    // 0x141c0b0e7: cmp eax, r10d
    *(bytes<0>*)<sym> = t668;

    // 0x141c0b100: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v6918;

    // 0x141c0b104: add r15d, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x141c0b10c: lea r10d, [r15 + rdi]
    *(bytes<0>*)<sym> = t670;

    // 0x141c0b113: sub r10d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x141c0b116: sub r10d, r11d
    *(bytes<0>*)<sym> = t672;

    // 0x141c0b123: and r14d, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x141c0b126: and r12d, r8d
    *(bytes<0>*)<sym> = t674;

    // 0x141c0b129: cmp r14d, edi
    *(bytes<0>*)<sym> = t675;

    // 0x141c0b130: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = t676;

    // 0x141c0b141: cmp r12d, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x141c0b1b2: add edx, r11d
    *(bytes<0>*)<sym> = t678;

    // 0x141c0b1d2: movzx ecx, r11b
    *(bytes<0>*)<sym> = t679;
    *(bytes<0>*)<sym> = t680;

    // 0x141c0b218: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t681;
    *(uint8_t*)0x7fff001fedc6 = t682;
    *(uint8_t*)0x7fff001fedc5 = t683;
    *(uint8_t*)0x7fff001fedc4 = t684;
    *(uint8_t*)0x7fff001fedc3 = t499;
    *(uint8_t*)0x7fff001fedc2 = t500;
    *(uint8_t*)0x7fff001fedc1 = t501;
    *(uint64_t*)0x7fff001fedc0 = v7282;

    // 0x141c0b223: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t685;
    *(uint8_t*)0x7fff001fedce = t686;
    *(uint8_t*)0x7fff001fedcd = t687;
    *(uint8_t*)0x7fff001fedcc = t688;
    *(uint8_t*)0x7fff001fedcb = t689;
    *(uint8_t*)0x7fff001fedca = t690;
    *(uint8_t*)0x7fff001fedc9 = t691;
    *(uint64_t*)0x7fff001fedc8 = v7304;

    // 0x141c0b256: movzx eax, al
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x141c0b263: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7376;

    // 0x141c0b272: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7402;

    // 0x141c0b309: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c0b345: cmp rbx, r10
    *(bytes<0>*)<sym> = v7473;

    // 0x141c0b362: cmp rdi, r10
    *(bytes<0>*)<sym> = v7515;

    // 0x141c0b376: mov word ptr [r8 + rbx], r10w
    *(uint16_t*)0x7fff001fed20 = 0x25dc;

    // 0x141c0b39f: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x7a7568d;

    // 0x141c0b412: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c0b41f: movups xmmword ptr [r10 + r11], xmm2
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint8_t*)0x7fff001fed28 = 0xff;
    *(uint8_t*)0x7fff001fed27 = 0xae;
    *(uint8_t*)0x7fff001fed26 = 0x68;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0xe3;
    *(uint8_t*)0x7fff001fed23 = 0x61;
    *(uint8_t*)0x7fff001fed22 = 0xed;
    *(uint8_t*)0x7fff001fed21 = 0x35;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffffae68d7e361ed359e;

    // 0x141c0b433: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x19a84ba;

    // 0x141c0b43e: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t694;
    *(uint8_t*)0x7fff001fee46 = t695;
    *(uint8_t*)0x7fff001fee45 = t696;
    *(uint8_t*)0x7fff001fee44 = t697;
    *(uint8_t*)0x7fff001fee43 = t698;
    *(uint8_t*)0x7fff001fee42 = t699;
    *(uint8_t*)0x7fff001fee41 = t700;
    *(uint64_t*)0x7fff001fee40 = v8066;

    // 0x141c0b445: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t701;
    *(uint8_t*)0x7fff001fee4e = t702;
    *(uint8_t*)0x7fff001fee4d = t703;
    *(uint8_t*)0x7fff001fee4c = t704;
    *(uint8_t*)0x7fff001fee4b = t705;
    *(uint8_t*)0x7fff001fee4a = t706;
    *(uint8_t*)0x7fff001fee49 = t707;
    *(uint64_t*)0x7fff001fee48 = v8081;

    // 0x141c0b449: mov qword ptr [rax + 0x18], r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7421;

    // 0x141c0b457: mov qword ptr [rax + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8113;

    // 0x141c0b4b9: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t708;
    *(uint8_t*)0x7fff001fee76 = t709;
    *(uint8_t*)0x7fff001fee75 = t710;
    *(uint8_t*)0x7fff001fee74 = t711;
    *(uint8_t*)0x7fff001fee73 = t712;
    *(uint8_t*)0x7fff001fee72 = t713;
    *(uint8_t*)0x7fff001fee71 = t714;
    *(uint64_t*)0x7fff001fee70 = v8226;

    // 0x141c0b536: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t715;
    *(uint8_t*)0x7fff001fee8e = t716;
    *(uint8_t*)0x7fff001fee8d = t717;
    *(uint8_t*)0x7fff001fee8c = t718;
    *(uint8_t*)0x7fff001fee8b = t719;
    *(uint8_t*)0x7fff001fee8a = t720;
    *(uint8_t*)0x7fff001fee89 = t721;
    *(uint64_t*)0x7fff001fee88 = v8348;

    // 0x141c0b570: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8411;

    // 0x141c0b575: mov qword ptr [r12 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8403;

    // 0x141c0b581: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v8441;

    // 0x141c0b58d: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t729;
    *(uint8_t*)0x7fff001fef96 = t730;
    *(uint8_t*)0x7fff001fef95 = t731;
    *(uint8_t*)0x7fff001fef94 = t732;
    *(uint8_t*)0x7fff001fef93 = t733;
    *(uint8_t*)0x7fff001fef92 = t734;
    *(uint8_t*)0x7fff001fef91 = t735;
    *(uint64_t*)0x7fff001fef90 = v8454;

    // 0x141c0b5ca: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t736;
    *(uint8_t*)0x7fff001fefb6 = t737;
    *(uint8_t*)0x7fff001fefb5 = t738;
    *(uint8_t*)0x7fff001fefb4 = t739;
    *(uint8_t*)0x7fff001fefb3 = t740;
    *(uint8_t*)0x7fff001fefb2 = t741;
    *(uint8_t*)0x7fff001fefb1 = t742;
    *(uint64_t*)0x7fff001fefb0 = v8543;

    // 0x141c0b5fd: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8604;

    // 0x141c0b605: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8596;

    // 0x141c0b69f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v8778;

    // 0x1403ce9a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ce9a7;

    // 0x1403ce9af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ce9b3;

    // 0x140025696: push r14
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v9053;

    // 0x140025698: push rsi
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v9061;

    // 0x140025699: push rdi
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v9093;

    // 0x14002569a: push rbx
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v9091;

    // 0x1400256db: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff097 = t778;
    *(uint8_t*)0x7fff001ff096 = t779;
    *(uint8_t*)0x7fff001ff095 = t780;
    *(uint8_t*)0x7fff001ff094 = t781;
    *(uint8_t*)0x7fff001ff093 = t782;
    *(uint8_t*)0x7fff001ff092 = t783;
    *(uint8_t*)0x7fff001ff091 = t784;
    *(uint64_t*)0x7fff001ff090 = v9047;

    // 0x140025716: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x140025718;

    // 0x801ab45c9e3cbe40: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t785;
    *(uint8_t*)0x801ab45c9e3cbe40 = t785;

    // 0x801ab45c9e3cbe42: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t786;
    *(uint8_t*)0x801ab45c9e3cbe40 = t786;

    // 0x801ab45c9e3cbe44: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t787;
    *(uint8_t*)0x801ab45c9e3cbe40 = t787;

    // 0x801ab45c9e3cbe46: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t788;
    *(uint8_t*)0x801ab45c9e3cbe40 = t788;

    // 0x801ab45c9e3cbe48: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t789;
    *(uint8_t*)0x801ab45c9e3cbe40 = t789;

    // 0x801ab45c9e3cbe4a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t790;
    *(uint8_t*)0x801ab45c9e3cbe40 = t790;

    // 0x801ab45c9e3cbe4c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t791;
    *(uint8_t*)0x801ab45c9e3cbe40 = t791;

    // 0x801ab45c9e3cbe4e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t792;
    *(uint8_t*)0x801ab45c9e3cbe40 = t792;

    // 0x801ab45c9e3cbe50: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t793;
    *(uint8_t*)0x801ab45c9e3cbe40 = t793;

    // 0x801ab45c9e3cbe52: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t794;
    *(uint8_t*)0x801ab45c9e3cbe40 = t794;

    // 0x801ab45c9e3cbe54: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t795;
    *(uint8_t*)0x801ab45c9e3cbe40 = t795;

    // 0x801ab45c9e3cbe56: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t796;
    *(uint8_t*)0x801ab45c9e3cbe40 = t796;

    // 0x801ab45c9e3cbe58: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t797;
    *(uint8_t*)0x801ab45c9e3cbe40 = t797;

    // 0x801ab45c9e3cbe5a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t798;
    *(uint8_t*)0x801ab45c9e3cbe40 = t798;

    // 0x801ab45c9e3cbe5c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t799;
    *(uint8_t*)0x801ab45c9e3cbe40 = t799;

    // 0x801ab45c9e3cbe5e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t800;
    *(uint8_t*)0x801ab45c9e3cbe40 = t800;

    // 0x801ab45c9e3cbe60: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t801;
    *(uint8_t*)0x801ab45c9e3cbe40 = t801;

    // 0x801ab45c9e3cbe62: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t802;
    *(uint8_t*)0x801ab45c9e3cbe40 = t802;

    // 0x801ab45c9e3cbe64: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t803;
    *(uint8_t*)0x801ab45c9e3cbe40 = t803;

    // 0x801ab45c9e3cbe66: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t804;
    *(uint8_t*)0x801ab45c9e3cbe40 = t804;

    // 0x801ab45c9e3cbe68: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t805;
    *(uint8_t*)0x801ab45c9e3cbe40 = t805;

    // 0x801ab45c9e3cbe6a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t806;
    *(uint8_t*)0x801ab45c9e3cbe40 = t806;

    // 0x801ab45c9e3cbe6c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t807;
    *(uint8_t*)0x801ab45c9e3cbe40 = t807;

    // 0x801ab45c9e3cbe6e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t808;
    *(uint8_t*)0x801ab45c9e3cbe40 = t808;

    // 0x801ab45c9e3cbe70: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t809;
    *(uint8_t*)0x801ab45c9e3cbe40 = t809;

    // 0x801ab45c9e3cbe72: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t810;
    *(uint8_t*)0x801ab45c9e3cbe40 = t810;

    // 0x801ab45c9e3cbe74: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t811;
    *(uint8_t*)0x801ab45c9e3cbe40 = t811;

    // 0x801ab45c9e3cbe76: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t812;
    *(uint8_t*)0x801ab45c9e3cbe40 = t812;

    // 0x801ab45c9e3cbe78: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t813;
    *(uint8_t*)0x801ab45c9e3cbe40 = t813;

    // 0x801ab45c9e3cbe7a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t814;
    *(uint8_t*)0x801ab45c9e3cbe40 = t814;

    // 0x801ab45c9e3cbe7c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t815;
    *(uint8_t*)0x801ab45c9e3cbe40 = t815;

    // 0x801ab45c9e3cbe7e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t816;
    *(uint8_t*)0x801ab45c9e3cbe40 = t816;

    // 0x801ab45c9e3cbe80: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t817;
    *(uint8_t*)0x801ab45c9e3cbe40 = t817;

    // 0x801ab45c9e3cbe82: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t818;
    *(uint8_t*)0x801ab45c9e3cbe40 = t818;

    // 0x801ab45c9e3cbe84: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t819;
    *(uint8_t*)0x801ab45c9e3cbe40 = t819;

    // 0x801ab45c9e3cbe86: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t820;
    *(uint8_t*)0x801ab45c9e3cbe40 = t820;

    // 0x801ab45c9e3cbe88: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t821;
    *(uint8_t*)0x801ab45c9e3cbe40 = t821;

    // 0x801ab45c9e3cbe8a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t822;
    *(uint8_t*)0x801ab45c9e3cbe40 = t822;

    // 0x801ab45c9e3cbe8c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t823;
    *(uint8_t*)0x801ab45c9e3cbe40 = t823;

    // 0x801ab45c9e3cbe8e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t824;
    *(uint8_t*)0x801ab45c9e3cbe40 = t824;

    // 0x801ab45c9e3cbe90: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t825;
    *(uint8_t*)0x801ab45c9e3cbe40 = t825;

    // 0x801ab45c9e3cbe92: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t826;
    *(uint8_t*)0x801ab45c9e3cbe40 = t826;

    // 0x801ab45c9e3cbe94: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t827;
    *(uint8_t*)0x801ab45c9e3cbe40 = t827;
```
