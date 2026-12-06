# Devirtualized pseudocode — chain bdll_1803a666a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a666a` |
| seed | `0x6de37beb0d508d41` |
| insns_emulated | `3588` |
| expected_insns | `1055` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9d677872196797bb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6197 |
| stmts after lifting | 2524 |
| constant-only writes before fold | 980 |
| constant-only writes after fold  | 980 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xb9eac30525931914
   rcx = 0xc5b0a714d3deb7f3
   rdx = 0x4
   r12 = 0x0
   r13 = 0x35e3022818320da5
   rsp = 0x7fff001fef48
   rip = 0x9d677872196797bd
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2909 ^ v2907)
    t3 = (v2911 * v2907)
    t4 = (v2922 >> 0x3c)
    t5 = (v2931 >> 0x20)
    t6 = (v2933 >> (zext<64>(extract<7:0>(v2924)) & 0x3f))
    t7 = (v2940 ^ v2918)
    t8 = (v2947 * v2907)
    t9 = (v2960 ^ v2958)
   t10 = (v2962 * v2958)
   t11 = (v2973 >> 0x3c)
   t12 = (v2982 >> 0x20)
   t13 = (v2984 >> (zext<64>(extract<7:0>(v2975)) & 0x3f))
   t14 = (v2991 ^ v2969)
   t15 = (v2998 * v2958)
   t16 = (v3005 ^ v2954)
   t17 = (v3016 ^ v3009)
   t18 = (v3027 ^ v3025)
   t19 = (v3029 * v3025)
   t20 = (v3040 >> 0x3c)
   t21 = (v3049 >> 0x20)
   t22 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t23 = (v3058 ^ v3036)
   t24 = (v3065 * v3025)
   t25 = (v3072 ^ v2954)
   t26 = (v3094 ^ v3076)
   t27 = (v3096 | v3018)
   t28 = concat(0x0, ((v3128 == 1) ? 0x1 : 0x0))
   t29 = (v3134 ^ v3132)
   t30 = (v3136 * v3132)
   t31 = (v3147 >> 0x3c)
   t32 = (v3156 >> 0x20)
   t33 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t34 = (v3165 ^ v3143)
   t35 = (v3172 * v3132)
   t36 = (v3179 ^ v2954)
   t37 = concat(0x0, ((v3198 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3204)
   t39 = (v3249 - v3234)
   t40 = (v3227 + v3251)
   t41 = (v3267 + v3259)
   t42 = (v3277 * v3212)
   t43 = (v3279 + v2234)
   t44 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t45 = (v3466 - v3234)
   t46 = (v3476 - v3462)
   t47 = (v3462 + v3234)
   t48 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
   t49 = (v3515 + v3251)
   t50 = (v3522 - v3532)
   t51 = (v3547 + v3539)
   t52 = (v3468 - v3532)
   t53 = (v3561 - v3557)
   t54 = (v3577 + v3569)
   t55 = (v3532 + v3234)
   t56 = (v3587 + v3557)
   t57 = zext<?>(v3819)
   t58 = zext<?>(v3828)
   t59 = zext<?>(v3841)
   t60 = (v3852 & v3850)
   t61 = (0x8 + v2889)
   t62 = (v3861 & v3850)
   t63 = (v3870 >> 0x23)
   t64 = zext<?>(v3887)
   t65 = (v3888 << 0x23)
   t66 = (v3896 | v3863)
   t67 = zext<?>(v3914)
   t68 = zext<?>(v3917)
   t69 = zext<?>(v3925)
   t70 = zext<?>(v3930)
   t71 = (v3940 >> 0x1e)
   t72 = zext<?>(v3949)
   t73 = zext<?>(v3952)
   t74 = zext<?>(v3968)
   t75 = (v3969 << 0x1e)
   t76 = (v3931 | v3979)
   t77 = zext<?>(v3993)
   t78 = (v4001 >> 0x3c)
   t79 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073)
   t80 = concat(extract<63:8>(v4003), (extract<7:0>(v4003) + zext<?>(v4012)))
   t81 = (v4030 & v3986)
   t82 = zext<?>(v4040)
   t83 = (v4041 << 0x3c)
   t84 = (v4032 - v3903)
   t85 = (v4050 + v4043)
   t86 = zext<?>(v4072)
   t87 = (v4091 >> 0x1f)
   t88 = concat(0x0, ((v4109 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4117)
   t90 = (v4126 << 0x1f)
   t91 = (v4073 | v4128)
   t92 = (v3912 >> 0x3e)
   t93 = concat(extract<63:8>(v4118), ((v4154 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((v4109 == 1) ? 0x1 : 0x0) & ((v4154 == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, ((((v4109 == 1) ? 0x1 : 0x0) & ((v4154 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4142)))
   t96 = (v4173 & v4135)
   t97 = zext<?>(v4183)
   t98 = (v4184 << 0x3e)
   t99 = (v4175 - v3903)
  t100 = (v4193 + v4186)
  t101 = (v4201 - v4068)
  t102 = -(v4414)
  t103 = (v4416 & v4424)
  t104 = (v4435 - v4412)
  t105 = (v4437 & v4424)
  t106 = (v3903 + v4454)
  t107 = -(v4454)
  t108 = (v4500 >> 0x23)
  t109 = (v4445 >> 0x23)
  t110 = zext<?>(v4524)
  t111 = zext<?>(v4541)
  t112 = zext<?>(v4550)
  t113 = (v4551 << 0x23)
  t114 = (v4559 | v4447)
  t115 = (v4586 - v4566)
  t116 = (v4602 + v4594)
  t117 = (v3746 - v4573)
  t118 = (v4635 - v4573)
  t119 = (v4637 - v4631)
  t120 = (v4604 - v4631)
  t121 = (v4573 + v4631)
  t122 = (v4714 ^ v4712)
  t123 = (v4716 * v4712)
  t124 = (v4727 >> 0x3c)
  t125 = (v4736 >> 0x20)
  t126 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
  t127 = (v4745 ^ v4723)
  t128 = (v4761 ^ v4759)
  t129 = (v4763 * v4759)
  t130 = (v4774 >> 0x3c)
  t131 = (v4783 >> 0x20)
  t132 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
  t133 = (v4752 * v4712)
  t134 = (v4799 ^ v2954)
  t135 = (v4792 ^ v4770)
  t136 = (v4823 * v4759)
  t137 = (v4836 ^ v4834)
  t138 = (v4838 * v4834)
  t139 = (v4849 >> 0x3c)
  t140 = (v4858 >> 0x20)
  t141 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
  t142 = (v4867 ^ v4845)
  t143 = (v4874 * v4834)
  t144 = (v4830 ^ v4881)
  t145 = (v4894 ^ v4892)
  t146 = (v4896 * v4892)
  t147 = (v4907 >> 0x3c)
  t148 = (v4916 >> 0x20)
  t149 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
  t150 = (v4932 ^ v4885)
  t151 = (v4925 ^ v4903)
  t152 = (v4954 * v4892)
  t153 = (v4961 ^ v4881)
  t154 = (v4972 ^ v4965)
  t155 = (v4994 + v4810)
  t156 = (v4996 * v3205)
  t157 = (v5021 - v5004)
  t158 = (v5048 | v4981)
  t159 = concat(extract<63:8>(v4981), ((v5055 == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v4981), (((v5055 == 1) ? 0x1 : 0x0) & 0x1))
  t161 = (v5068 ^ v5066)
  t162 = (v5081 * v5066)
  t163 = (v5092 >> 0x3c)
  t164 = (v5101 >> 0x20)
  t165 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
  t166 = (v5110 ^ v5088)
  t167 = (v5117 * v5066)
  t168 = (v5124 ^ v4881)
  t169 = (v5135 ^ v5128)
  t170 = concat(0x0, ((v5142 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v5160)
  t172 = zext<?>(v5163)
  t173 = (v5186 ^ v5184)
  t174 = (v5188 * v5184)
  t175 = (v5199 >> 0x3c)
  t176 = (v5208 >> 0x20)
  t177 = (v5210 >> (zext<64>(extract<7:0>(v5201)) & 0x3f))
  t178 = (v5217 ^ v5195)
  t179 = (v5224 * v5184)
  t180 = (v5231 ^ v4881)
  t181 = (v5044 + v5004)
  t182 = (v5235 - v5242)
  t183 = (v5258 + v5250)
  t184 = (v5260 * v5171)
  t185 = (v5276 ^ v5272)
  t186 = (v5278 * v5272)
  t187 = (v5289 >> 0x3c)
  t188 = (v5298 >> 0x20)
  t189 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t190 = (v5268 + v5242)
  t191 = (v5307 ^ v5285)
  t192 = (v5322 * v5272)
  t193 = (v5335 ^ v5333)
  t194 = (v5339 * v5333)
  t195 = (v5350 >> 0x3c)
  t196 = (v5359 >> 0x20)
  t197 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t198 = (v5368 ^ v5346)
  t199 = (v5375 * v5333)
  t200 = (v5395 - v5314)
  t201 = (v5382 ^ v5329)
  t202 = (v5431 ^ v5424)
  t203 = concat(0x0, ((v5445 == 0) ? 0x1 : 0x0))
  t204 = (v5462 ^ v5460)
  t205 = (v5464 * v5460)
  t206 = (v5475 >> 0x3c)
  t207 = (v5484 >> 0x20)
  t208 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
  t209 = (v5493 ^ v5471)
  t210 = (v5511 * v5460)
  t211 = (v5518 ^ v5329)
  t212 = (v5529 ^ v5522)
  t213 = concat(0x0, ((v5543 == 0) ? 0x1 : 0x0))
  t214 = (v5538 | v5440)
  t215 = concat(0x0, ((v5563 == 1) ? 0x1 : 0x0))
  t216 = (v5576 ^ v5574)
  t217 = (v5578 * v5574)
  t218 = (v5589 >> 0x3c)
  t219 = (v5598 >> 0x20)
  t220 = (v5600 >> (zext<64>(extract<7:0>(v5591)) & 0x3f))
  t221 = (v5607 ^ v5585)
  t222 = (v5614 * v5574)
  t223 = (v5621 ^ v5329)
  t224 = concat(0x0, ((v5647 == 0) ? 0x1 : 0x0))
  t225 = concat(0x0, ((v5647 == 1) ? 0x1 : 0x0))
  t226 = (v5690 ^ v5688)
  t227 = (v5692 * v5688)
  t228 = (v5703 >> 0x3c)
  t229 = (v5712 >> 0x20)
  t230 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
  t231 = (v5721 ^ v5699)
  t232 = (v5728 * v5688)
  t233 = (v5735 ^ v5329)
  t234 = (v5757 - v5314)
  t235 = (v5786 + v5778)
  t236 = (v5940 - v5932)
  t237 = (v6248 - v5314)
  t238 = (v6287 + v6279)
  t239 = (v5932 + v3302)
  t240 = (v6313 + v6305)
  t241 = (v6361 - v6368)
  t242 = (v6378 + v6370)
  t243 = (v6390 | v6392)
  t244 = (v6380 * v6394)
  t245 = (v6412 + v6368)
  t246 = (v6424 - v6416)
  t247 = (v6440 - v6416)
  t248 = (v6468 - v6416)
  t249 = (v6499 + v6491)
  t250 = (v6544 | v2825)
  t251 = (v6553 | v6546)
  t252 = (v6562 | v6555)
  t253 = -(v6571)
  t254 = (v6583 * v6575)
  t255 = (v6590 + v6571)
  t256 = (v6613 - v6615)
  t257 = (v6627 | v6392)
  t258 = (v6645 * v6617)
  t259 = (v6656 - v6615)
  t260 = (v6658 - v6652)
  t261 = (v6617 - v6652)
  t262 = (v6652 + v6615)
  t263 = (v6752 | v4974)
  t264 = (v6744 ^ v6761)
  t265 = (v6772 - v6763)
  t266 = concat(extract<63:8>(v6615), 0x0)
  t267 = (v6754 | v4934)
  t268 = concat(extract<63:8>(v6824), ((v6829 == 0) ? 0x1 : 0x0))
  t269 = (v6844 ^ v6761)
  t270 = concat(extract<63:8>(v6824), (((v6829 == 0) ? 0x1 : 0x0) & 0x26))
  t271 = zext<?>(v6874)
  t272 = (v6774 * v6877)
  t273 = (v6895 + v6763)
  t274 = (v6763 - v6852)
  t275 = (v6907 * v6394)
  t276 = (v6915 + v6852)
  t277 = (v6927 - v6919)
  t278 = (v6943 - v6919)
  t279 = (v7015 ^ v7011)
  t280 = (v7017 * v7011)
  t281 = (v7028 >> 0x3c)
  t282 = (v7037 >> 0x20)
  t283 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
  t284 = (v7055 ^ v7053)
  t285 = (v7057 * v7053)
  t286 = (v7068 >> 0x3c)
  t287 = (v7077 >> 0x20)
  t288 = (v7079 >> (zext<64>(extract<7:0>(v7070)) & 0x3f))
  t289 = (v7046 ^ v7024)
  t290 = (v7093 * v7011)
  t291 = (v7086 ^ v7064)
  t292 = (v7104 * v7053)
  t293 = (v7100 ^ v7111)
  t294 = (v7122 ^ v7115)
  t295 = (v7133 ^ v7131)
  t296 = (v7135 * v7131)
  t297 = (v7146 >> 0x3c)
  t298 = (v7155 >> 0x20)
  t299 = (v7157 >> (zext<64>(extract<7:0>(v7148)) & 0x3f))
  t300 = (v7164 ^ v7142)
  t301 = (v7171 * v7131)
  t302 = (v7178 ^ v7111)
  t303 = (v7189 ^ v7182)
  t304 = (v7200 ^ v7198)
  t305 = (v7202 * v7198)
  t306 = (v7213 >> 0x3c)
  t307 = (v7222 >> 0x20)
  t308 = (v7224 >> (zext<64>(extract<7:0>(v7215)) & 0x3f))
  t309 = (v7191 | v7124)
  t310 = (v7231 ^ v7209)
  t311 = (v7245 * v7198)
  t312 = (v7252 ^ v7111)
  t313 = (v7263 ^ v7256)
  t314 = (v7272 - v7013)
  t315 = (v7276 * v7284)
  t316 = (v7286 + v7013)
  t317 = (v7300 - v7298)
  t318 = (v7302 * v7284)
  t319 = (v7310 + v7298)
  t320 = (v7324 - v7298)
  t321 = (v7265 | v7238)
  t322 = concat(extract<63:8>(v7380), ((v7339 == 0) ? 0x1 : 0x0))
  t323 = zext<?>(v7443)
  t324 = zext<?>(v7454)
  t325 = (v7462 >> 0x3c)
  t326 = (v7274 >> 0x1e)
  t327 = zext<?>(v7478)
  t328 = zext<?>(v7483)
  t329 = concat(0x0, ((v7501 == 1) ? 0x1 : 0x0))
  t330 = concat(0x0, ((v7521 == 0) ? 0x1 : 0x0))
  t331 = zext<?>(v7525)
  t332 = zext<?>(v7534)
  t333 = zext<?>(v7537)
  t334 = zext<?>(v7546)
  t335 = concat(extract<63:8>(v7538), ((v7560 == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, (((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)))
  t337 = concat(extract<63:8>(v7538), ((v7576 == 0) ? 0x1 : 0x0))
  t338 = concat(extract<63:8>(v7547), ((v7576 == 1) ? 0x1 : 0x0))
  t339 = concat(0x0, (((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)))
  t340 = concat(0x0, ((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)))
  t341 = concat(0x0, (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464)))
  t342 = concat(0x0, ((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))))
  t343 = concat(0x0, (((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8))
  t344 = concat(0x0, ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3))
  t345 = (v7481 >> 0x3f)
  t346 = zext<?>(v7633)
  t347 = concat(extract<63:8>(v7634), (extract<7:0>(v7626) & ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)))
  t348 = concat(extract<63:8>(v7634), ((extract<7:0>(v7626) & ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)))
  t349 = concat(extract<63:8>(v7634), (((extract<7:0>(v7626) & ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ 0x1))
  t350 = concat(extract<63:8>(v7634), ((((extract<7:0>(v7626) & ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ 0x1) & ((v7339 == 0) ? 0x1 : 0x0)))
  t351 = concat(extract<63:8>(v7626), (extract<7:0>(v7626) & ((((extract<7:0>(v7626) & ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ ((((((v7501 == 1) ? 0x1 : 0x0) & ((v7560 == 1) ? 0x1 : 0x0)) - (((((v7521 == 0) ? 0x1 : 0x0) & ((v7576 == 1) ? 0x1 : 0x0)) | ((v7576 == 0) ? 0x1 : 0x0)) + extract<7:0>(v7464))) & 0x8) >> 0x3)) ^ 0x1) & ((v7339 == 0) ? 0x1 : 0x0))))
  t352 = zext<?>(v7679)
  t353 = concat(extract<63:8>(v7682), (v7678 | 0x26))
  t354 = zext<?>(v7692)
  t355 = zext<?>(v7695)
  t356 = (v7696 * v7326)
  t357 = (v7680 * v7326)
  t358 = (v7707 - v7703)
  t359 = (v7711 * v5164)
  t360 = (v7298 + v7703)
  t361 = (v7326 - v7703)
  t362 = (v7723 + v7719)
  t363 = (v7731 - v7719)
  t364 = zext<?>(v7780)
  t365 = (v7783 - v7781)
  t366 = (v7785 * v7284)
  t367 = (v7793 + v7781)
  t368 = -(v7818)
  t369 = (v7828 * v7832)
  t370 = (v7838 - v7818)
  t371 = (v7840 - v7834)
  t372 = (v7848 * v6394)
  t373 = (v7856 + v7834)
  t374 = (v7818 + v7862)
  t375 = (v7830 - v7862)
  t376 = (v7899 - v7834)
  t377 = (v7901 - v7860)
  t378 = (v7958 - v7956)
  t379 = (v7968 + v7960)
  t380 = (v7956 + v3302)
  t381 = (v7988 + v7986)
  t382 = (v8021 * v7832)
  t383 = (v8027 + v8023)
  t384 = (v8023 - v8037)
  t385 = (v8049 + v8041)
  t386 = (v8051 * v6627)
  t387 = (v8041 - v8059)
  t388 = (v8071 + v8063)
  t389 = (v8093 + v8085)
  t390 = (v8115 + v8107)
  t391 = (v8037 + v3283)
  t392 = (v8129 + v8059)
  t393 = (v8169 + v8161)
  t394 = (v8171 + v6338)
  t395 = (v8405 * v8403)
  t396 = (v8411 >> 0x20)
  t397 = (v8420 >> 0x3c)
  t398 = (v8413 >> (zext<64>(extract<7:0>(v8422)) & 0x3f))
  t399 = (v8407 ^ v8429)
  t400 = (v8469 * v8403)
  t401 = (v8476 ^ v8243)
  t402 = (v8531 * v8480)
  t403 = (v8548 ^ v8533)
  t404 = zext<?>(v8559)
  t405 = (v8569 * v8480)
  t406 = (v8575 ^ v8571)
  t407 = (((v8603 | v8607) == 1) ? v8521 : v8593)
  t408 = (((~(v8624) & ~(v8628)) == 1) ? v8577 : v8620)
  t409 = (v8632 * v8480)
  t410 = (v8638 ^ v8243)
  t411 = (v8651 ^ v8634)
  t412 = (v8665 * v8480)
  t413 = (v8671 - v8667)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2050)
  t422 = extract<55:48>(v2050)
  t423 = extract<47:40>(v2050)
  t424 = extract<39:32>(v2050)
  t425 = extract<31:24>(v2050)
  t426 = extract<23:16>(v2050)
  t427 = extract<15:8>(v2050)
  t428 = extract<63:56>(v2056)
  t429 = extract<55:48>(v2056)
  t430 = extract<47:40>(v2056)
  t431 = extract<39:32>(v2056)
  t432 = extract<31:24>(v2056)
  t433 = extract<23:16>(v2056)
  t434 = extract<15:8>(v2056)
  t435 = extract<63:56>(v2048)
  t436 = extract<55:48>(v2048)
  t437 = extract<47:40>(v2048)
  t438 = extract<39:32>(v2048)
  t439 = extract<31:24>(v2048)
  t440 = extract<23:16>(v2048)
  t441 = extract<15:8>(v2048)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v2055)
  t450 = extract<55:48>(v2055)
  t451 = extract<47:40>(v2055)
  t452 = extract<39:32>(v2055)
  t453 = extract<31:24>(v2055)
  t454 = extract<23:16>(v2055)
  t455 = extract<15:8>(v2055)
  t456 = extract<63:56>(v2054)
  t457 = extract<55:48>(v2054)
  t458 = extract<47:40>(v2054)
  t459 = extract<39:32>(v2054)
  t460 = extract<31:24>(v2054)
  t461 = extract<23:16>(v2054)
  t462 = extract<15:8>(v2054)
  t463 = extract<63:56>(v2051)
  t464 = extract<55:48>(v2051)
  t465 = extract<47:40>(v2051)
  t466 = extract<39:32>(v2051)
  t467 = extract<31:24>(v2051)
  t468 = extract<23:16>(v2051)
  t469 = extract<15:8>(v2051)
  t470 = extract<63:56>(v2247)
  t471 = extract<55:48>(v2247)
  t472 = extract<47:40>(v2247)
  t473 = extract<39:32>(v2247)
  t474 = extract<31:24>(v2247)
  t475 = extract<23:16>(v2247)
  t476 = extract<15:8>(v2247)
  t477 = extract<63:56>(v2058)
  t478 = extract<55:48>(v2058)
  t479 = extract<47:40>(v2058)
  t480 = extract<39:32>(v2058)
  t481 = extract<31:24>(v2058)
  t482 = extract<23:16>(v2058)
  t483 = extract<15:8>(v2058)
  t484 = extract<63:56>(v2053)
  t485 = extract<55:48>(v2053)
  t486 = extract<47:40>(v2053)
  t487 = extract<39:32>(v2053)
  t488 = extract<31:24>(v2053)
  t489 = extract<23:16>(v2053)
  t490 = extract<15:8>(v2053)
  t491 = extract<63:56>(v2057)
  t492 = extract<55:48>(v2057)
  t493 = extract<47:40>(v2057)
  t494 = extract<39:32>(v2057)
  t495 = extract<31:24>(v2057)
  t496 = extract<23:16>(v2057)
  t497 = extract<15:8>(v2057)
  t498 = extract<63:56>(v2954)
  t499 = extract<55:48>(v2954)
  t500 = extract<47:40>(v2954)
  t501 = extract<39:32>(v2954)
  t502 = extract<31:24>(v2954)
  t503 = extract<23:16>(v2954)
  t504 = extract<15:8>(v2954)
  t505 = (v3183 - v3190)
  t506 = (extract<31:0>(v3202) & extract<31:0>(v3130))
  t507 = extract<63:56>(v3205)
  t508 = extract<55:48>(v3205)
  t509 = extract<47:40>(v3205)
  t510 = extract<39:32>(v3205)
  t511 = extract<31:24>(v3204)
  t512 = extract<23:16>(v3204)
  t513 = extract<15:8>(v3204)
  t514 = extract<63:56>(v3283)
  t515 = extract<55:48>(v3283)
  t516 = extract<47:40>(v3283)
  t517 = extract<39:32>(v3283)
  t518 = extract<31:24>(v3283)
  t519 = extract<23:16>(v3283)
  t520 = extract<15:8>(v3283)
  t521 = extract<63:56>(v3315)
  t522 = extract<55:48>(v3315)
  t523 = extract<47:40>(v3315)
  t524 = extract<39:32>(v3315)
  t525 = extract<31:24>(v3315)
  t526 = extract<23:16>(v3315)
  t527 = extract<15:8>(v3315)
  t528 = extract<63:56>(v3328)
  t529 = extract<55:48>(v3328)
  t530 = extract<47:40>(v3328)
  t531 = extract<39:32>(v3328)
  t532 = extract<31:24>(v3328)
  t533 = extract<23:16>(v3328)
  t534 = extract<15:8>(v3328)
  t535 = extract<63:56>(v3341)
  t536 = extract<55:48>(v3341)
  t537 = extract<47:40>(v3341)
  t538 = extract<39:32>(v3341)
  t539 = extract<31:24>(v3341)
  t540 = extract<23:16>(v3341)
  t541 = extract<15:8>(v3341)
  t542 = extract<63:56>(v3354)
  t543 = extract<55:48>(v3354)
  t544 = extract<47:40>(v3354)
  t545 = extract<39:32>(v3354)
  t546 = extract<31:24>(v3354)
  t547 = extract<23:16>(v3354)
  t548 = extract<15:8>(v3354)
  t549 = extract<63:56>(v3367)
  t550 = extract<55:48>(v3367)
  t551 = extract<47:40>(v3367)
  t552 = extract<39:32>(v3367)
  t553 = extract<31:24>(v3367)
  t554 = extract<23:16>(v3367)
  t555 = extract<15:8>(v3367)
  t556 = extract<63:56>(v3382)
  t557 = extract<55:48>(v3382)
  t558 = extract<47:40>(v3382)
  t559 = extract<39:32>(v3382)
  t560 = extract<31:24>(v3382)
  t561 = extract<23:16>(v3382)
  t562 = extract<15:8>(v3382)
  t563 = extract<63:56>(v3395)
  t564 = extract<55:48>(v3395)
  t565 = extract<47:40>(v3395)
  t566 = extract<39:32>(v3395)
  t567 = extract<31:24>(v3395)
  t568 = extract<23:16>(v3395)
  t569 = extract<15:8>(v3395)
  t570 = extract<63:56>(v3408)
  t571 = extract<55:48>(v3408)
  t572 = extract<47:40>(v3408)
  t573 = extract<39:32>(v3408)
  t574 = extract<31:24>(v3408)
  t575 = extract<23:16>(v3408)
  t576 = extract<15:8>(v3408)
  t577 = extract<63:56>(v3421)
  t578 = extract<55:48>(v3421)
  t579 = extract<47:40>(v3421)
  t580 = extract<39:32>(v3421)
  t581 = extract<31:24>(v3421)
  t582 = extract<23:16>(v3421)
  t583 = extract<15:8>(v3421)
  t584 = (0xf2c1f9bf - extract<31:0>(v3511))
  t585 = (v3819 + 0xa53d18f7)
  t586 = extract<31:0>(v3511)
  t587 = (v3863 - v3854)
  t588 = (extract<31:0>(v3872) + zext<?>(v3881))
  t589 = extract<31:0>(v3912)
  t590 = (v3914 & 0x3fffffff)
  t591 = extract<31:0>((0x8 + v2889))
  t592 = (v3925 & 0x3fffffff)
  t593 = extract<31:0>(v3942)
  t594 = (v3949 & 0x3fffffff)
  t595 = (v3930 - v3917)
  t596 = (extract<31:0>(v3942) + zext<?>(v3962))
  t597 = (v3968 & 0x3fffffff)
  t598 = (v3993 - v3952)
  t599 = (extract<7:0>(v4003) + zext<?>(v4012))
  t600 = zext<?>(v4039)
  t601 = (v3925 & 0x7fffffff)
  t602 = extract<63:56>(v3912)
  t603 = extract<55:48>(v3912)
  t604 = extract<47:40>(v3912)
  t605 = extract<39:32>(v3912)
  t606 = extract<31:24>(v3912)
  t607 = extract<23:16>(v3912)
  t608 = extract<15:8>(v3912)
  t609 = (v4072 - 0x8)
  t610 = (extract<31:0>(v4093) + extract<31:0>(v4115))
  t611 = (v4117 & 0x7fffffff)
  t612 = ((((v4109 == 1) ? 0x1 : 0x0) & ((v4154 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4142))
  t613 = zext<?>(v4182)
  t614 = extract<63:56>(v4223)
  t615 = extract<55:48>(v4223)
  t616 = extract<47:40>(v4223)
  t617 = extract<39:32>(v4223)
  t618 = extract<31:24>(v4223)
  t619 = extract<23:16>(v4223)
  t620 = extract<15:8>(v4223)
  t621 = extract<63:56>(v4456)
  t622 = extract<55:48>(v4456)
  t623 = extract<47:40>(v4456)
  t624 = extract<39:32>(v4456)
  t625 = extract<31:24>(v4456)
  t626 = extract<23:16>(v4456)
  t627 = extract<15:8>(v4456)
  t628 = (v4447 - v4426)
  t629 = (extract<31:0>(v4502) + zext<?>(v4518))
  t630 = (v4426 - 0x1)
  t631 = ((v4524 + 0xffffffff) + zext<?>(v4535))
  t632 = (v4541 - extract<31:0>(v4509))
  t633 = extract<63:56>(v4566)
  t634 = extract<55:48>(v4566)
  t635 = extract<47:40>(v4566)
  t636 = extract<39:32>(v4566)
  t637 = extract<31:24>(v4566)
  t638 = extract<23:16>(v4566)
  t639 = extract<15:8>(v4566)
  t640 = extract<63:56>(v4604)
  t641 = extract<55:48>(v4604)
  t642 = extract<47:40>(v4604)
  t643 = extract<39:32>(v4604)
  t644 = extract<31:24>(v4604)
  t645 = extract<23:16>(v4604)
  t646 = extract<15:8>(v4604)
  t647 = extract<63:56>(v4693)
  t648 = extract<55:48>(v4693)
  t649 = extract<47:40>(v4693)
  t650 = extract<39:32>(v4693)
  t651 = extract<31:24>(v4693)
  t652 = extract<23:16>(v4693)
  t653 = extract<15:8>(v4693)
  t654 = extract<63:56>(v4803)
  t655 = extract<55:48>(v4803)
  t656 = extract<47:40>(v4803)
  t657 = extract<39:32>(v4803)
  t658 = extract<31:24>(v4803)
  t659 = extract<23:16>(v4803)
  t660 = extract<15:8>(v4803)
  t661 = extract<63:56>(v4934)
  t662 = extract<55:48>(v4934)
  t663 = extract<47:40>(v4934)
  t664 = extract<39:32>(v4934)
  t665 = extract<31:24>(v4934)
  t666 = extract<23:16>(v4934)
  t667 = extract<15:8>(v4934)
  t668 = extract<63:56>(v4974)
  t669 = extract<55:48>(v4974)
  t670 = extract<47:40>(v4974)
  t671 = extract<39:32>(v4974)
  t672 = extract<31:24>(v4974)
  t673 = extract<23:16>(v4974)
  t674 = extract<15:8>(v4974)
  t675 = extract<63:56>(v5137)
  t676 = extract<55:48>(v5137)
  t677 = extract<47:40>(v5137)
  t678 = extract<39:32>(v5137)
  t679 = extract<31:24>(v5137)
  t680 = extract<23:16>(v5137)
  t681 = extract<15:8>(v5137)
  t682 = (((v5055 == 1) ? 0x1 : 0x0) & 0x1)
  t683 = zext<?>(v5159)
  t684 = (extract<31:0>(v5157) & v5160)
  t685 = extract<63:56>(v5164)
  t686 = extract<55:48>(v5164)
  t687 = extract<47:40>(v5164)
  t688 = extract<39:32>(v5164)
  t689 = extract<31:24>(v5163)
  t690 = extract<23:16>(v5163)
  t691 = extract<15:8>(v5163)
  t692 = (v5625 - v5632)
  t693 = extract<63:56>(v5739)
  t694 = extract<55:48>(v5739)
  t695 = extract<47:40>(v5739)
  t696 = extract<39:32>(v5739)
  t697 = extract<31:24>(v5739)
  t698 = extract<23:16>(v5739)
  t699 = extract<15:8>(v5739)
  t700 = extract<63:56>(v6140)
  t701 = extract<55:48>(v6140)
  t702 = extract<47:40>(v6140)
  t703 = extract<39:32>(v6140)
  t704 = extract<31:24>(v6140)
  t705 = extract<23:16>(v6140)
  t706 = extract<15:8>(v6140)
  t707 = extract<63:56>(v6338)
  t708 = extract<55:48>(v6338)
  t709 = extract<47:40>(v6338)
  t710 = extract<39:32>(v6338)
  t711 = extract<31:24>(v6338)
  t712 = extract<23:16>(v6338)
  t713 = extract<15:8>(v6338)
  t714 = extract<63:56>(v6394)
  t715 = extract<55:48>(v6394)
  t716 = extract<47:40>(v6394)
  t717 = extract<39:32>(v6394)
  t718 = extract<31:24>(v6394)
  t719 = extract<23:16>(v6394)
  t720 = extract<15:8>(v6394)
  t721 = extract<63:56>(v6594)
  t722 = extract<55:48>(v6594)
  t723 = extract<47:40>(v6594)
  t724 = extract<39:32>(v6594)
  t725 = extract<31:24>(v6594)
  t726 = extract<23:16>(v6594)
  t727 = extract<15:8>(v6594)
  t728 = extract<63:56>(v6627)
  t729 = extract<55:48>(v6627)
  t730 = extract<47:40>(v6627)
  t731 = extract<39:32>(v6627)
  t732 = extract<63:56>(v6714)
  t733 = extract<55:48>(v6714)
  t734 = extract<47:40>(v6714)
  t735 = extract<39:32>(v6714)
  t736 = extract<31:24>(v6714)
  t737 = extract<23:16>(v6714)
  t738 = extract<15:8>(v6714)
  t739 = (((v6829 == 0) ? 0x1 : 0x0) & 0x26)
  t740 = zext<?>(v6873)
  t741 = extract<63:56>(v6877)
  t742 = extract<55:48>(v6877)
  t743 = extract<47:40>(v6877)
  t744 = extract<39:32>(v6877)
  t745 = extract<31:24>(v6874)
  t746 = extract<23:16>(v6874)
  t747 = extract<15:8>(v6874)
  t748 = extract<63:56>(v7343)
  t749 = extract<55:48>(v7343)
  t750 = extract<47:40>(v7343)
  t751 = extract<39:32>(v7343)
  t752 = extract<31:24>(v7343)
  t753 = extract<23:16>(v7343)
  t754 = extract<15:8>(v7343)
  t755 = extract<63:56>(v6536)
  t756 = extract<55:48>(v6536)
  t757 = extract<47:40>(v6536)
  t758 = extract<39:32>(v6536)
  t759 = extract<31:24>(v6536)
  t760 = extract<23:16>(v6536)
  t761 = extract<15:8>(v6536)
  t762 = extract<63:56>(v7367)
  t763 = extract<55:48>(v7367)
  t764 = extract<47:40>(v7367)
  t765 = extract<39:32>(v7367)
  t766 = extract<31:24>(v7367)
  t767 = extract<23:16>(v7367)
  t768 = extract<15:8>(v7367)
  t769 = extract<63:56>(v7380)
  t770 = extract<55:48>(v7380)
  t771 = extract<47:40>(v7380)
  t772 = extract<39:32>(v7380)
  t773 = extract<31:24>(v7380)
  t774 = extract<23:16>(v7380)
  t775 = extract<15:8>(v7380)
  t776 = extract<63:56>(v6899)
  t777 = extract<55:48>(v6899)
  t778 = extract<47:40>(v6899)
  t779 = extract<39:32>(v6899)
  t780 = extract<31:24>(v6899)
  t781 = extract<23:16>(v6899)
  t782 = extract<15:8>(v6899)
  t783 = extract<63:56>(v7290)
  t784 = extract<55:48>(v7290)
  t785 = extract<47:40>(v7290)
  t786 = extract<39:32>(v7290)
  t787 = extract<31:24>(v7290)
  t788 = extract<23:16>(v7290)
  t789 = extract<15:8>(v7290)
  t790 = extract<63:56>(v7003)
  t791 = extract<55:48>(v7003)
  t792 = extract<47:40>(v7003)
  t793 = extract<39:32>(v7003)
  t794 = extract<31:24>(v7003)
  t795 = extract<23:16>(v7003)
  t796 = extract<15:8>(v7003)
  t797 = extract<63:56>(v7322)
  t798 = extract<55:48>(v7322)
  t799 = extract<47:40>(v7322)
  t800 = extract<39:32>(v7322)
  t801 = extract<31:24>(v7322)
  t802 = extract<23:16>(v7322)
  t803 = extract<15:8>(v7322)
  t804 = (0x10 - extract<31:0>(v7441))
  t805 = (v7443 & 0x3fffffff)
  t806 = extract<31:0>(v7441)
  t807 = -(v7478)
  t808 = (v7454 - 0x10)
  t809 = (v7483 & 0x3fffffff)
  t810 = (extract<31:0>(v7471) + extract<31:0>(v7523))
  t811 = extract<31:0>(v7507)
  t812 = (v7534 - v7525)
  t813 = -(v7525)
  t814 = (v7537 & 0x3fffffff)
  t815 = (v7546 & 0x3fffffff)
  t816 = extract<31:0>(v7626)
  t817 = zext<?>(v7678)
  t818 = (v7678 | 0x26)
  t819 = zext<?>(v7691)
  t820 = (v7692 & 0x1)
  t821 = extract<63:56>(v7759)
  t822 = extract<55:48>(v7759)
  t823 = extract<47:40>(v7759)
  t824 = extract<39:32>(v7759)
  t825 = extract<31:24>(v7759)
  t826 = extract<23:16>(v7759)
  t827 = extract<15:8>(v7759)
  t828 = extract<31:0>(v7778)
  t829 = extract<63:56>(v7797)
  t830 = extract<55:48>(v7797)
  t831 = extract<47:40>(v7797)
  t832 = extract<39:32>(v7797)
  t833 = extract<31:24>(v7797)
  t834 = extract<23:16>(v7797)
  t835 = extract<15:8>(v7797)
  t836 = extract<63:56>(v7937)
  t837 = extract<55:48>(v7937)
  t838 = extract<47:40>(v7937)
  t839 = extract<39:32>(v7937)
  t840 = extract<31:24>(v7937)
  t841 = extract<23:16>(v7937)
  t842 = extract<15:8>(v7937)
  t843 = extract<63:56>(v8002)
  t844 = extract<55:48>(v8002)
  t845 = extract<47:40>(v8002)
  t846 = extract<39:32>(v8002)
  t847 = extract<31:24>(v8002)
  t848 = extract<23:16>(v8002)
  t849 = extract<15:8>(v8002)
  t850 = extract<63:56>(v8237)
  t851 = extract<55:48>(v8237)
  t852 = extract<47:40>(v8237)
  t853 = extract<39:32>(v8237)
  t854 = extract<31:24>(v8237)
  t855 = extract<23:16>(v8237)
  t856 = extract<15:8>(v8237)
  t857 = extract<63:56>(v8241)
  t858 = extract<55:48>(v8241)
  t859 = extract<47:40>(v8241)
  t860 = extract<39:32>(v8241)
  t861 = extract<31:24>(v8241)
  t862 = extract<23:16>(v8241)
  t863 = extract<15:8>(v8241)
  t864 = extract<63:56>(v8261)
  t865 = extract<55:48>(v8261)
  t866 = extract<47:40>(v8261)
  t867 = extract<39:32>(v8261)
  t868 = extract<31:24>(v8261)
  t869 = extract<23:16>(v8261)
  t870 = extract<15:8>(v8261)
  t871 = extract<63:56>(v8251)
  t872 = extract<55:48>(v8251)
  t873 = extract<47:40>(v8251)
  t874 = extract<39:32>(v8251)
  t875 = extract<31:24>(v8251)
  t876 = extract<23:16>(v8251)
  t877 = extract<15:8>(v8251)
  t878 = extract<63:56>(v8257)
  t879 = extract<55:48>(v8257)
  t880 = extract<47:40>(v8257)
  t881 = extract<39:32>(v8257)
  t882 = extract<31:24>(v8257)
  t883 = extract<23:16>(v8257)
  t884 = extract<15:8>(v8257)
  t885 = extract<63:56>(v8215)
  t886 = extract<55:48>(v8215)
  t887 = extract<47:40>(v8215)
  t888 = extract<39:32>(v8215)
  t889 = extract<31:24>(v8215)
  t890 = extract<23:16>(v8215)
  t891 = extract<15:8>(v8215)
  t892 = extract<63:56>(v8271)
  t893 = extract<55:48>(v8271)
  t894 = extract<47:40>(v8271)
  t895 = extract<39:32>(v8271)
  t896 = extract<31:24>(v8271)
  t897 = extract<23:16>(v8271)
  t898 = extract<15:8>(v8271)
  t899 = extract<63:56>(v8249)
  t900 = extract<55:48>(v8249)
  t901 = extract<47:40>(v8249)
  t902 = extract<39:32>(v8249)
  t903 = extract<31:24>(v8249)
  t904 = extract<23:16>(v8249)
  t905 = extract<15:8>(v8249)
  t906 = extract<63:56>(v8399)
  t907 = extract<55:48>(v8399)
  t908 = extract<47:40>(v8399)
  t909 = extract<39:32>(v8399)
  t910 = extract<31:24>(v8399)
  t911 = extract<23:16>(v8399)
  t912 = extract<15:8>(v8399)
  t913 = extract<63:56>(v8444)
  t914 = extract<55:48>(v8444)
  t915 = extract<47:40>(v8444)
  t916 = extract<39:32>(v8444)
  t917 = extract<31:24>(v8444)
  t918 = extract<23:16>(v8444)
  t919 = extract<15:8>(v8444)
  t920 = extract<31:0>(v8550)
  t921 = -(v8521)
  t922 = extract<63:56>(v8521)
  t923 = extract<55:48>(v8521)
  t924 = extract<47:40>(v8521)
  t925 = extract<39:32>(v8521)
  t926 = extract<31:24>(v8521)
  t927 = extract<23:16>(v8521)
  t928 = extract<15:8>(v8521)
  t929 = -(v8586)
  t930 = extract<63:56>(v8243)
  t931 = extract<55:48>(v8243)
  t932 = extract<47:40>(v8243)
  t933 = extract<39:32>(v8243)
  t934 = extract<31:24>(v8243)
  t935 = extract<23:16>(v8243)
  t936 = extract<15:8>(v8243)
  t937 = extract<7:0>(v8667)
  t938 = (0x2 * extract<7:0>(v8667))
  t939 = (0x3 * extract<7:0>(v8667))
  t940 = (0x4 * extract<7:0>(v8667))
  t941 = (0x5 * extract<7:0>(v8667))
  t942 = (0x6 * extract<7:0>(v8667))
  t943 = (0x7 * extract<7:0>(v8667))
  t944 = (0x8 * extract<7:0>(v8667))
  t945 = (0x9 * extract<7:0>(v8667))
  t946 = (0xa * extract<7:0>(v8667))
  t947 = (0xb * extract<7:0>(v8667))
  t948 = (0xc * extract<7:0>(v8667))
  t949 = (0xd * extract<7:0>(v8667))
  t950 = (0xe * extract<7:0>(v8667))
  t951 = (0xf * extract<7:0>(v8667))
  t952 = (0x10 * extract<7:0>(v8667))
  t953 = (0x11 * extract<7:0>(v8667))
  t954 = (0x12 * extract<7:0>(v8667))
  t955 = (0x13 * extract<7:0>(v8667))
  t956 = (0x14 * extract<7:0>(v8667))
  t957 = (0x15 * extract<7:0>(v8667))
  t958 = (0x16 * extract<7:0>(v8667))
  t959 = (0x17 * extract<7:0>(v8667))
  t960 = (0x18 * extract<7:0>(v8667))
  t961 = (0x19 * extract<7:0>(v8667))
  t962 = (0x1a * extract<7:0>(v8667))
  t963 = (0x1b * extract<7:0>(v8667))
  t964 = (0x1c * extract<7:0>(v8667))
  t965 = (0x1d * extract<7:0>(v8667))
  t966 = (0x1e * extract<7:0>(v8667))
  t967 = (0x1f * extract<7:0>(v8667))
  t968 = (0x20 * extract<7:0>(v8667))
  t969 = (0x21 * extract<7:0>(v8667))
  t970 = (0x22 * extract<7:0>(v8667))
  t971 = (0x23 * extract<7:0>(v8667))
  t972 = (0x24 * extract<7:0>(v8667))
  t973 = (0x25 * extract<7:0>(v8667))
  t974 = (0x26 * extract<7:0>(v8667))
  t975 = (0x27 * extract<7:0>(v8667))
  t976 = (0x28 * extract<7:0>(v8667))
  t977 = (0x29 * extract<7:0>(v8667))
  t978 = (0x2a * extract<7:0>(v8667))
  t979 = (0x2b * extract<7:0>(v8667))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c0b55: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d9d952: mov rbp, rsp
    rbp = v2770;

    // 0x180d9d964: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d9d973: mov rsi, rdx
    rsi = v2796;

    // 0x180d9d9a1: mov r13, rcx
    r13 = v2855;

    // 0x180d9d9ba: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180d9d9cc: setb bl
    rbx = t1;

    // 0x180d9d9dc: mov r8, r14
    r8 = v2889;

    // 0x180d9d9df: xor r8, rdi
    r8 = t2;

    // 0x180d9d9e2: imul r8, rdi
    r8 = t3;

    // 0x180d9d9e6: mov rcx, r8
    rcx = v2918;

    // 0x180d9d9e9: shr rcx, 0x3c
    rcx = t4;

    // 0x180d9d9ed: mov rax, r8
    rax = v2918;

    // 0x180d9d9f0: shr rax, 0x20
    rax = t5;

    // 0x180d9d9f4: shr rax, cl
    rax = t6;

    // 0x180d9d9f7: xor rax, r8
    rax = t7;

    // 0x180d9d9fa: imul rax, rdi
    rax = t8;

    // 0x180d9da08: mov r8, r14
    r8 = v2889;

    // 0x180d9da0b: xor r8, rdi
    r8 = t9;

    // 0x180d9da0e: imul r8, rdi
    r8 = t10;

    // 0x180d9da12: mov rcx, r8
    rcx = v2969;

    // 0x180d9da15: shr rcx, 0x3c
    rcx = t11;

    // 0x180d9da19: mov r9, r8
    r9 = v2969;

    // 0x180d9da1c: shr r9, 0x20
    r9 = t12;

    // 0x180d9da20: shr r9, cl
    r9 = t13;

    // 0x180d9da23: xor r9, r8
    r9 = t14;

    // 0x180d9da26: imul r9, rdi
    r9 = t15;

    // 0x180d9da2a: xor r9, rax
    r9 = t16;

    // 0x180d9da37: xor r8, r9
    r8 = t17;

    // 0x180d9da44: mov r9, r14
    r9 = v2889;

    // 0x180d9da47: xor r9, rdi
    r9 = t18;

    // 0x180d9da4a: imul r9, rdi
    r9 = t19;

    // 0x180d9da4e: mov rcx, r9
    rcx = v3036;

    // 0x180d9da51: shr rcx, 0x3c
    rcx = t20;

    // 0x180d9da55: mov r10, r9
    r10 = v3036;

    // 0x180d9da58: shr r10, 0x20
    r10 = t21;

    // 0x180d9da5c: shr r10, cl
    r10 = t22;

    // 0x180d9da5f: xor r10, r9
    r10 = t23;

    // 0x180d9da62: imul r10, rdi
    r10 = t24;

    // 0x180d9da66: xor r10, rax
    r10 = t25;

    // 0x180d9da77: xor rcx, r10
    rcx = t26;

    // 0x180d9da7a: or bl, r13b
    rbx = t1;

    // 0x180d9da86: or rcx, r8
    rcx = t27;

    // 0x180d9da89: sete bl
    rbx = t28;

    // 0x180d9da96: mov r9, r14
    r9 = v2889;

    // 0x180d9da99: xor r9, r8
    r9 = t29;

    // 0x180d9da9c: imul r9, r8
    r9 = t30;

    // 0x180d9daa0: mov rcx, r9
    rcx = v3143;

    // 0x180d9daa3: shr rcx, 0x3c
    rcx = t31;

    // 0x180d9daa7: mov r10, r9
    r10 = v3143;

    // 0x180d9daaa: shr r10, 0x20
    r10 = t32;

    // 0x180d9daae: shr r10, cl
    r10 = t33;

    // 0x180d9dab1: xor r10, r9
    r10 = t34;

    // 0x180d9dab4: imul r10, r8
    r10 = t35;

    // 0x180d9dab8: xor r10, rax
    r10 = t36;

    // 0x180d9dacd: sete cl
    rcx = t37;

    // 0x180d9dad0: and ecx, ebx
    rcx = t38;

    // 0x180d9dad2: mov rbx, rcx
    rbx = v3205;

    // 0x180d9dae9: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180d9daf1: mov r10, r11
    r10 = v2792;

    // 0x180d9dafb: mov r9, r11
    r9 = v2792;

    // 0x180d9dafe: sub r9, r8
    r9 = t39;

    // 0x180d9db01: add rcx, r9
    rcx = t40;

    // 0x180d9db0e: add r11, rcx
    r11 = t41;

    // 0x180d9db1b: imul rcx, rbx
    rcx = t42;

    // 0x180d9db1f: add rcx, qword ptr [r12 + 0x50]
    rcx = t43;

    // 0x180d9db2b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d9db36: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d9db42: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d9db4e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d9db5a: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180d9db69: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d9db78: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180d9db80: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d9db8f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x180d9db9e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d9dbad: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x180d9dbbc: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180d9dbcb: mov rsi, qword ptr [rsi + r10]
    rsi = t44;

    // 0x180d9dbd6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2876;

    // 0x180d9dbda: imul r11, rbx
    r11 = v3269;

    // 0x180d9dbde: mov r10, rdx
    r10 = v2796;

    // 0x180d9dbe1: sub r10, r8
    r10 = t45;

    // 0x180d9dbe4: mov rsi, r10
    rsi = v3468;

    // 0x180d9dbe7: sub rsi, r11
    rsi = t46;

    // 0x180d9dbea: add r11, r8
    r11 = t47;

    // 0x180d9dbed: mov rax, r13
    rax = v2857;

    // 0x180d9dbf8: mov r13, qword ptr [rsi + r11]
    r13 = t48;

    // 0x180d9dc09: add r11, r9
    r11 = t49;

    // 0x180d9dc19: sub r11, rsi
    r11 = t50;

    // 0x180d9dc26: add r9, r11
    r9 = t51;

    // 0x180d9dc29: imul r9, rbx
    r9 = v3549;

    // 0x180d9dc2d: sub r10, rsi
    r10 = t52;

    // 0x180d9dc30: sub r10, r9
    r10 = t53;

    // 0x180d9dc3d: add r11, r10
    r11 = t54;

    // 0x180d9dc40: add rsi, r8
    rsi = t55;

    // 0x180d9dc43: add rsi, r9
    rsi = t56;

    // 0x180d9dc4a: add rsi, r11
    rsi = v3595;

    // 0x180d9dc5a: mov r9, rcx
    r9 = v3380;

    // 0x180d9dc78: mov rcx, rax
    rcx = v3663;

    // 0x180d9dc9a: mov rdx, r10
    rdx = v3690;

    // 0x180d9dca0: sub rdx, rcx
    rdx = v3699;

    // 0x180d9dcd3: add rcx, r12
    rcx = v3746;

    // 0x180d9dce7: sub edx, r13d
    rdx = t57;

    // 0x180d9dcea: add edx, 0xa53d18f7
    rdx = t58;

    // 0x180d9dcf3: add edx, r13d
    rdx = t59;

    // 0x180d9dd00: mov r8, r14
    r8 = v2889;

    // 0x180d9dd03: and r8, rax
    r8 = t60;

    // 0x180d9dd06: lea r9, [r14 + 8]
    r9 = t61;

    // 0x180d9dd0a: and r9, rax
    r9 = t62;

    // 0x180d9dd0d: mov r13, r14
    r13 = v2889;

    // 0x180d9dd10: shr r13, 0x23
    r13 = t63;

    // 0x180d9dd17: adc r13d, 0
    r13 = t64;

    // 0x180d9dd1b: shl r13, 0x23
    r13 = t65;

    // 0x180d9dd1f: or r13, r9
    r13 = t66;

    // 0x180d9dd28: mov rax, r14
    rax = v2889;

    // 0x180d9dd2b: mov ebx, eax
    rbx = t67;

    // 0x180d9dd2d: and ebx, r11d
    rbx = t68;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    r8 = t69;

    // 0x180d9dd34: mov r9d, r8d
    r9 = t69;

    // 0x180d9dd37: and r9d, r11d
    r9 = t70;

    // 0x180d9dd3f: mov r11, r14
    r11 = v2889;

    // 0x180d9dd42: shr r11, 0x1e
    r11 = t71;

    // 0x180d9dd46: mov r14d, r11d
    r14 = t72;

    // 0x180d9dd49: and r14d, edi
    r14 = t73;

    // 0x180d9dd4f: adc r11d, 0
    r11 = t74;

    // 0x180d9dd53: mov ebx, r11d
    rbx = t74;

    // 0x180d9dd56: shl r11, 0x1e
    r11 = t75;

    // 0x180d9dd5a: or r9, r11
    r9 = t76;

    // 0x180d9dd5d: and ebx, edi
    rbx = t77;

    // 0x180d9dd5f: mov r11, rax
    r11 = v3912;

    // 0x180d9dd62: shr r11, 0x3c
    r11 = t78;

    // 0x180d9dd73: mov rdi, qword ptr [rbx + rsi]
    rdi = t79;

    // 0x180d9dd77: adc r11b, 0
    r11 = t80;

    // 0x180d9dd85: and rsi, r9
    rsi = t81;

    // 0x180d9dd88: movzx r9d, r11b
    r9 = t82;

    // 0x180d9dd8c: shl r9, 0x3c
    r9 = t83;

    // 0x180d9dd90: sub rsi, r13
    rsi = t84;

    // 0x180d9dd93: add rsi, r9
    rsi = t85;

    // 0x180d9dd96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2876;

    // 0x180d9dd9a: imul rsi, rcx
    rsi = v4058;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    r8 = t86;

    // 0x180d9dda9: mov r9, rax
    r9 = v3912;

    // 0x180d9ddac: shr r9, 0x1f
    r9 = t87;

    // 0x180d9ddb6: setb bl
    rbx = t88;

    // 0x180d9ddb9: add r9d, ebx
    r9 = t89;

    // 0x180d9ddbc: mov r11, r9
    r11 = v4118;

    // 0x180d9ddbf: shl r11, 0x1f
    r11 = t90;

    // 0x180d9ddc3: or r8, r11
    r8 = t91;

    // 0x180d9ddc6: shr rax, 0x3e
    rax = t92;

    // 0x180d9ddd1: sete r9b
    r9 = t93;

    // 0x180d9ddd5: and bl, r9b
    rbx = t94;

    // 0x180d9ddd8: add bl, al
    rbx = t95;

    // 0x180d9dde4: and rax, r8
    rax = t96;

    // 0x180d9dde7: movzx r8d, bl
    r8 = t97;

    // 0x180d9ddeb: shl r8, 0x3e
    r8 = t98;

    // 0x180d9ddef: sub rax, r13
    rax = t99;

    // 0x180d9ddf2: add rax, r8
    rax = t100;

    // 0x180d9ddf5: sub rax, rsi
    rax = t101;

    // 0x180d9ddf8: mov r14, qword ptr [rbp - 0x68]
    r14 = v2857;

    // 0x180d9de00: add rax, rsi
    rax = v4068;

    // 0x180d9de35: mov rbx, rcx
    rbx = v4066;

    // 0x180d9de38: imul r11, rcx
    r11 = v4281;

    // 0x180d9de70: sub rsi, r8
    rsi = v4343;

    // 0x180d9de80: mov r15, qword ptr [rbp - 0x38]
    r15 = v3380;

    // 0x180d9de87: add r11, r8
    r11 = v4371;

    // 0x180d9de8a: mov rax, qword ptr [rbp - 0x58]
    rax = v3686;

    // 0x180d9de92: add r11, r9
    r11 = v4379;

    // 0x180d9de99: mov r9, qword ptr [rbp - 0x80]
    r9 = v3511;

    // 0x180d9de9d: mov r8, r9
    r8 = v4412;

    // 0x180d9dea0: neg r8
    r8 = t102;

    // 0x180d9dead: and r8, rcx
    r8 = t103;

    // 0x180d9deb0: mov r11, rdi
    r11 = v4020;

    // 0x180d9deb3: mov rsi, rdi
    rsi = v4020;

    // 0x180d9deb6: sub rsi, r9
    rsi = t104;

    // 0x180d9deb9: mov rdi, r9
    rdi = v4412;

    // 0x180d9debc: and rsi, rcx
    rsi = t105;

    // 0x180d9debf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4223;

    // 0x180d9dec3: add r13, rcx
    r13 = t106;

    // 0x180d9deca: neg rcx
    rcx = t107;

    // 0x180d9ded5: mov r13, rax
    r13 = v4387;

    // 0x180d9ded8: mov rax, r11
    rax = v4433;

    // 0x180d9dedb: shr rax, 0x23
    rax = t108;

    // 0x180d9dedf: shr rdi, 0x23
    rdi = t109;

    // 0x180d9dee6: adc eax, 0
    rax = t110;

    // 0x180d9deed: adc eax, -1
    rax = t111;

    // 0x180d9def0: sub eax, edi
    rax = t112;

    // 0x180d9def2: shl rax, 0x23
    rax = t113;

    // 0x180d9def6: or rax, rsi
    rax = t114;

    // 0x180d9def9: mov rsi, rax
    rsi = v4566;

    // 0x180d9df06: sub r10, rax
    r10 = t115;

    // 0x180d9df13: add rax, r10
    rax = t116;

    // 0x180d9df1d: sub r12, rsi
    r12 = t117;

    // 0x180d9df20: imul r12, rbx
    r12 = v4623;

    // 0x180d9df24: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x180d9df2b: sub rcx, rsi
    rcx = t118;

    // 0x180d9df2e: sub rcx, r12
    rcx = t119;

    // 0x180d9df31: sub rax, r12
    rax = t120;

    // 0x180d9df34: add rsi, r12
    rsi = t121;

    // 0x180d9df3b: add rsi, rcx
    rsi = v4661;

    // 0x180d9df3e: sub rax, rcx
    rax = v4653;

    // 0x180d9df45: add rax, rsi
    rax = v4673;

    // 0x180d9df59: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3912;

    // 0x180d9df5d: xor rdi, rsi
    rdi = t122;

    // 0x180d9df60: imul rdi, rsi
    rdi = t123;

    // 0x180d9df64: mov rcx, rdi
    rcx = v4723;

    // 0x180d9df67: shr rcx, 0x3c
    rcx = t124;

    // 0x180d9df6b: mov rax, rdi
    rax = v4723;

    // 0x180d9df6e: shr rax, 0x20
    rax = t125;

    // 0x180d9df72: shr rax, cl
    rax = t126;

    // 0x180d9df75: xor rax, rdi
    rax = t127;

    // 0x180d9df82: mov r9, r11
    r9 = v4433;

    // 0x180d9df85: xor r9, r8
    r9 = t128;

    // 0x180d9df88: imul r9, r8
    r9 = t129;

    // 0x180d9df8c: mov rcx, r9
    rcx = v4770;

    // 0x180d9df8f: shr rcx, 0x3c
    rcx = t130;

    // 0x180d9df93: mov rdi, r9
    rdi = v4770;

    // 0x180d9df96: shr rdi, 0x20
    rdi = t131;

    // 0x180d9df9a: shr rdi, cl
    rdi = t132;

    // 0x180d9df9d: imul rax, rsi
    rax = t133;

    // 0x180d9dfa1: xor rax, qword ptr [rbp - 0x40]
    rax = t134;

    // 0x180d9dfa5: mov r10, rax
    r10 = v4803;

    // 0x180d9dfaf: xor rdi, r9
    rdi = t135;

    // 0x180d9dfb2: imul rdi, r8
    rdi = t136;

    // 0x180d9dfc0: mov r8, r11
    r8 = v4433;

    // 0x180d9dfc3: xor r8, rsi
    r8 = t137;

    // 0x180d9dfc6: imul r8, rsi
    r8 = t138;

    // 0x180d9dfca: mov rcx, r8
    rcx = v4845;

    // 0x180d9dfcd: shr rcx, 0x3c
    rcx = t139;

    // 0x180d9dfd1: mov rax, r8
    rax = v4845;

    // 0x180d9dfd4: shr rax, 0x20
    rax = t140;

    // 0x180d9dfd8: shr rax, cl
    rax = t141;

    // 0x180d9dfdb: xor rax, r8
    rax = t142;

    // 0x180d9dfde: imul rax, rsi
    rax = t143;

    // 0x180d9dfe2: xor rdi, rax
    rdi = t144;

    // 0x180d9dfef: mov r8, r11
    r8 = v4433;

    // 0x180d9dff2: xor r8, rsi
    r8 = t145;

    // 0x180d9dff5: imul r8, rsi
    r8 = t146;

    // 0x180d9dff9: mov rcx, r8
    rcx = v4903;

    // 0x180d9dffc: shr rcx, 0x3c
    rcx = t147;

    // 0x180d9e000: mov r9, r8
    r9 = v4903;

    // 0x180d9e003: shr r9, 0x20
    r9 = t148;

    // 0x180d9e007: shr r9, cl
    r9 = t149;

    // 0x180d9e014: xor rcx, rdi
    rcx = t150;

    // 0x180d9e017: mov r15, rcx
    r15 = v4934;

    // 0x180d9e021: xor r9, r8
    r9 = t151;

    // 0x180d9e024: imul r9, rsi
    r9 = t152;

    // 0x180d9e028: xor r9, rax
    r9 = t153;

    // 0x180d9e035: xor rcx, r9
    rcx = t154;

    // 0x180d9e038: mov r8, rcx
    r8 = v4974;

    // 0x180d9e04c: add rdi, r10
    rdi = t155;

    // 0x180d9e04f: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t156;

    // 0x180d9e057: mov r9, rbx
    r9 = v4289;

    // 0x180d9e05d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x180d9e06d: sub rsi, rdi
    rsi = t157;

    // 0x180d9e077: imul rsi, rcx
    rsi = v5023;

    // 0x180d9e07b: mov rcx, r15
    rcx = v4941;

    // 0x180d9e07e: or rcx, r8
    rcx = t158;

    // 0x180d9e081: sete r8b
    r8 = t159;

    // 0x180d9e085: and r8b, r9b
    r8 = t160;

    // 0x180d9e092: mov r10, r11
    r10 = v4433;

    // 0x180d9e09c: xor r10, r9
    r10 = t161;

    // 0x180d9e09f: imul r10, r9
    r10 = t162;

    // 0x180d9e0a3: mov rcx, r10
    rcx = v5088;

    // 0x180d9e0a6: shr rcx, 0x3c
    rcx = t163;

    // 0x180d9e0aa: mov r12, r10
    r12 = v5088;

    // 0x180d9e0ad: shr r12, 0x20
    r12 = t164;

    // 0x180d9e0b1: shr r12, cl
    r12 = t165;

    // 0x180d9e0b4: xor r12, r10
    r12 = t166;

    // 0x180d9e0b7: imul r12, r9
    r12 = t167;

    // 0x180d9e0bb: xor r12, rax
    r12 = t168;

    // 0x180d9e0c8: xor rcx, r12
    rcx = t169;

    // 0x180d9e0d8: sete r9b
    r9 = t170;

    // 0x180d9e0dc: movzx ecx, r8b
    rcx = t171;

    // 0x180d9e0e0: and r9d, ecx
    r9 = t172;

    // 0x180d9e0e3: mov r10, r9
    r10 = v5164;

    // 0x180d9e0f4: mov r9, r11
    r9 = v4433;

    // 0x180d9e0f7: xor r9, r8
    r9 = t173;

    // 0x180d9e0fa: imul r9, r8
    r9 = t174;

    // 0x180d9e0fe: mov rcx, r9
    rcx = v5195;

    // 0x180d9e101: shr rcx, 0x3c
    rcx = t175;

    // 0x180d9e105: mov r12, r9
    r12 = v5195;

    // 0x180d9e108: shr r12, 0x20
    r12 = t176;

    // 0x180d9e10c: shr r12, cl
    r12 = t177;

    // 0x180d9e10f: xor r12, r9
    r12 = t178;

    // 0x180d9e112: imul r12, r8
    r12 = t179;

    // 0x180d9e116: xor r12, rax
    r12 = t180;

    // 0x180d9e119: add rsi, rdi
    rsi = t181;

    // 0x180d9e11c: sub r12, rsi
    r12 = t182;

    // 0x180d9e129: add r15, r12
    r15 = t183;

    // 0x180d9e12c: imul r15, r10
    r15 = t184;

    // 0x180d9e13a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3408;

    // 0x180d9e141: mov r8, r9
    r8 = v5274;

    // 0x180d9e144: xor r8, rdi
    r8 = t185;

    // 0x180d9e147: imul r8, rdi
    r8 = t186;

    // 0x180d9e14b: mov rcx, r8
    rcx = v5285;

    // 0x180d9e14e: shr rcx, 0x3c
    rcx = t187;

    // 0x180d9e152: mov rax, r8
    rax = v5285;

    // 0x180d9e155: shr rax, 0x20
    rax = t188;

    // 0x180d9e159: shr rax, cl
    rax = t189;

    // 0x180d9e15c: add r15, rsi
    r15 = t190;

    // 0x180d9e15f: xor rax, r8
    rax = t191;

    // 0x180d9e162: imul rax, rdi
    rax = t192;

    // 0x180d9e170: mov rdi, r9
    rdi = v5274;

    // 0x180d9e173: mov r11, r9
    r11 = v5274;

    // 0x180d9e176: xor rdi, rsi
    rdi = t193;

    // 0x180d9e179: imul rdi, rsi
    rdi = t194;

    // 0x180d9e17d: mov rcx, rdi
    rcx = v5346;

    // 0x180d9e180: shr rcx, 0x3c
    rcx = t195;

    // 0x180d9e184: mov r8, rdi
    r8 = v5346;

    // 0x180d9e187: shr r8, 0x20
    r8 = t196;

    // 0x180d9e18b: shr r8, cl
    r8 = t197;

    // 0x180d9e18e: xor r8, rdi
    r8 = t198;

    // 0x180d9e191: imul r8, rsi
    r8 = t199;

    // 0x180d9e1a4: sub rsi, r15
    rsi = t200;

    // 0x180d9e1b5: mov r12, rsi
    r12 = v5418;

    // 0x180d9e1b8: xor r8, rax
    r8 = t201;

    // 0x180d9e1c7: xor rsi, r8
    rsi = t202;

    // 0x180d9e1ca: setne cl
    rcx = t203;

    // 0x180d9e1db: mov r8, r9
    r8 = v5274;

    // 0x180d9e1de: xor r8, rdi
    r8 = t204;

    // 0x180d9e1e1: imul r8, rdi
    r8 = t205;

    // 0x180d9e1e5: mov rcx, r8
    rcx = v5471;

    // 0x180d9e1e8: shr rcx, 0x3c
    rcx = t206;

    // 0x180d9e1ec: mov r9, r8
    r9 = v5471;

    // 0x180d9e1ef: shr r9, 0x20
    r9 = t207;

    // 0x180d9e1f3: shr r9, cl
    r9 = t208;

    // 0x180d9e1f6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3765;

    // 0x180d9e1fa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3780;

    // 0x180d9e202: xor r9, r8
    r9 = t209;

    // 0x180d9e205: imul r9, rdi
    r9 = t210;

    // 0x180d9e209: xor r9, rax
    r9 = t211;

    // 0x180d9e218: xor rcx, r9
    rcx = t212;

    // 0x180d9e21b: setne dl
    rdx = t213;

    // 0x180d9e225: or rcx, rsi
    rcx = t214;

    // 0x180d9e228: sete dl
    rdx = t215;

    // 0x180d9e238: mov rdi, r11
    rdi = v5337;

    // 0x180d9e23b: xor rdi, rsi
    rdi = t216;

    // 0x180d9e23e: imul rdi, rsi
    rdi = t217;

    // 0x180d9e242: mov rcx, rdi
    rcx = v5585;

    // 0x180d9e245: shr rcx, 0x3c
    rcx = t218;

    // 0x180d9e249: mov r8, rdi
    r8 = v5585;

    // 0x180d9e24c: shr r8, 0x20
    r8 = t219;

    // 0x180d9e250: shr r8, cl
    r8 = t220;

    // 0x180d9e253: xor r8, rdi
    r8 = t221;

    // 0x180d9e256: imul r8, rsi
    r8 = t222;

    // 0x180d9e25a: xor r8, rax
    r8 = t223;

    // 0x180d9e26c: setne sil
    rsi = t224;

    // 0x180d9e27c: sete sil
    rsi = t225;

    // 0x180d9e285: mov r9, rsi
    r9 = v5668;

    // 0x180d9e299: mov rsi, r11
    rsi = v5337;

    // 0x180d9e29c: xor rsi, rdx
    rsi = t226;

    // 0x180d9e29f: imul rsi, rdx
    rsi = t227;

    // 0x180d9e2a3: mov rcx, rsi
    rcx = v5699;

    // 0x180d9e2a6: shr rcx, 0x3c
    rcx = t228;

    // 0x180d9e2aa: mov rdi, rsi
    rdi = v5699;

    // 0x180d9e2ad: shr rdi, 0x20
    rdi = t229;

    // 0x180d9e2b1: shr rdi, cl
    rdi = t230;

    // 0x180d9e2b4: xor rdi, rsi
    rdi = t231;

    // 0x180d9e2b7: imul rdi, rdx
    rdi = t232;

    // 0x180d9e2bb: xor rdi, rax
    rdi = t233;

    // 0x180d9e2c2: mov rax, rdi
    rax = v5739;

    // 0x180d9e2c5: sub rax, r15
    rax = t234;

    // 0x180d9e2cf: sub rax, r12
    rax = v5759;

    // 0x180d9e2dc: add r11, rax
    r11 = t235;

    // 0x180d9e2e9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3434;

    // 0x180d9e2f0: mov rsi, r14
    rsi = v5798;

    // 0x180d9e2f3: xor rsi, rax
    rsi = v5796;

    // 0x180d9e2fa: mov rcx, rsi
    rcx = v5809;

    // 0x180d9e301: mov rdx, rsi
    rdx = v5809;

    // 0x180d9e318: mov r8, r14
    r8 = v5798;

    // 0x180d9e31b: xor r8, rsi
    r8 = v5845;

    // 0x180d9e322: mov rcx, r8
    rcx = v5856;

    // 0x180d9e329: mov rdi, r8
    rdi = v5856;

    // 0x180d9e342: mov rsi, rbx
    rsi = v5012;

    // 0x180d9e34c: mov r10, r13
    r10 = v4498;

    // 0x180d9e359: add r8, r15
    r8 = v5314;

    // 0x180d9e366: sub r9, r8
    r9 = t236;

    // 0x180d9e397: mov rax, r14
    rax = v5798;

    // 0x180d9e39a: xor rax, r10
    rax = v6000;

    // 0x180d9e3a1: mov rcx, rax
    rcx = v6011;

    // 0x180d9e3a8: mov rdi, rax
    rdi = v6011;

    // 0x180d9e3cb: mov rax, qword ptr [rbp - 0x60]
    rax = v4456;

    // 0x180d9e3cf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4483;

    // 0x180d9e3e8: mov rdi, r14
    rdi = v5798;

    // 0x180d9e3eb: mov rax, r14
    rax = v5798;

    // 0x180d9e3ee: xor rax, r10
    rax = v6094;

    // 0x180d9e3f5: mov rcx, rax
    rcx = v6107;

    // 0x180d9e3fc: mov r14, rax
    r14 = v6107;

    // 0x180d9e410: mov r12, qword ptr [rbp - 0x30]
    r12 = v4393;

    // 0x180d9e414: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4693;

    // 0x180d9e450: xor rdi, rax
    rdi = v6199;

    // 0x180d9e457: mov rcx, rdi
    rcx = v6208;

    // 0x180d9e45e: mov r10, rdi
    r10 = v6208;

    // 0x180d9e472: sub r10, r15
    r10 = t237;

    // 0x180d9e475: sub r10, qword ptr [rbp - 0xc0]
    r10 = v6255;

    // 0x180d9e47c: sub r10, r11
    r10 = v6263;

    // 0x180d9e47f: sub r10, r9
    r10 = v6271;

    // 0x180d9e48c: add rax, r10
    rax = t238;

    // 0x180d9e48f: add r8, qword ptr [rbp - 0xb8]
    r8 = t239;

    // 0x180d9e496: add r8, r9
    r8 = v6297;

    // 0x180d9e4a3: add rcx, r8
    rcx = t240;

    // 0x180d9e4ae: add rcx, rax
    rcx = v6315;

    // 0x180d9e4bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x180d9e4c6: mov r9, qword ptr [rbp - 0x50]
    r9 = v3912;

    // 0x180d9e4ca: sub rcx, r9
    rcx = t241;

    // 0x180d9e4d7: add rax, rcx
    rax = t242;

    // 0x180d9e4da: mov r10, qword ptr [rbp - 0x38]
    r10 = v5164;

    // 0x180d9e4de: mov rcx, r10
    rcx = v6388;

    // 0x180d9e4e1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5031;

    // 0x180d9e4e5: or rcx, rsi
    rcx = t243;

    // 0x180d9e4ec: imul rax, rcx
    rax = t244;

    // 0x180d9e4f0: add rax, r9
    rax = t245;

    // 0x180d9e4f3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3421;

    // 0x180d9e4fa: sub r14, rax
    r14 = t246;

    // 0x180d9e4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5405;

    // 0x180d9e508: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3315;

    // 0x180d9e50f: sub rcx, rax
    rcx = t247;

    // 0x180d9e512: sub rcx, r14
    rcx = v6442;

    // 0x180d9e515: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5668;

    // 0x180d9e520: mov rdx, rcx
    rdx = v6460;

    // 0x180d9e530: sub rcx, rax
    rcx = t248;

    // 0x180d9e533: sub rcx, r14
    rcx = v6475;

    // 0x180d9e536: sub rcx, rdx
    rcx = v6483;

    // 0x180d9e543: add r8, rcx
    r8 = t249;

    // 0x180d9e546: add r14, rax
    r14 = v6416;

    // 0x180d9e549: add r14, rdx
    r14 = v6509;

    // 0x180d9e54c: or r12, qword ptr [rbp - 0x48]
    r12 = v5950;

    // 0x180d9e554: add r14, r8
    r14 = v6517;

    // 0x180d9e557: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5649;

    // 0x180d9e55e: or rcx, qword ptr [rbp - 0x78]
    rcx = t250;

    // 0x180d9e562: mov rax, qword ptr [rbp - 0xd8]
    rax = v5545;

    // 0x180d9e569: or rax, rcx
    rax = t251;

    // 0x180d9e56c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5447;

    // 0x180d9e570: or rcx, rax
    rcx = t252;

    // 0x180d9e573: mov rax, qword ptr [rbp - 0x118]
    rax = v3328;

    // 0x180d9e57a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6079;

    // 0x180d9e57e: sub rdx, rax
    rdx = t253;

    // 0x180d9e581: or rcx, r12
    rcx = v6564;

    // 0x180d9e584: imul rcx, rdx
    rcx = t254;

    // 0x180d9e588: add rcx, rax
    rcx = t255;

    // 0x180d9e58f: mov rcx, r9
    rcx = v6368;

    // 0x180d9e592: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3511;

    // 0x180d9e596: sub rcx, rdx
    rcx = t256;

    // 0x180d9e599: mov rax, r10
    rax = v6388;

    // 0x180d9e59c: or rax, rdi
    rax = v6625;

    // 0x180d9e5a3: or rax, rsi
    rax = t257;

    // 0x180d9e5a6: imul rax, rcx
    rax = t258;

    // 0x180d9e5aa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3341;

    // 0x180d9e5ae: sub rsi, rdx
    rsi = t259;

    // 0x180d9e5b1: sub rsi, rax
    rsi = t260;

    // 0x180d9e5b4: sub rcx, rax
    rcx = t261;

    // 0x180d9e5b7: add rax, rdx
    rax = t262;

    // 0x180d9e5be: add rax, rsi
    rax = v6682;

    // 0x180d9e5c1: sub rcx, rsi
    rcx = v6674;

    // 0x180d9e5c8: add rcx, rax
    rcx = v6694;

    // 0x180d9e5e9: mov rax, qword ptr [rbp - 0xe8]
    rax = v5137;

    // 0x180d9e5f0: or rax, qword ptr [rbp - 0xf0]
    rax = t263;

    // 0x180d9e5f7: mov r10, qword ptr [rbp - 0x90]
    r10 = v3408;

    // 0x180d9e5fe: xor rcx, r10
    rcx = t264;

    // 0x180d9e601: mov r13, qword ptr [rbp - 0x130]
    r13 = v3354;

    // 0x180d9e608: mov r15, r13
    r15 = v6770;

    // 0x180d9e60b: sub r15, rcx
    r15 = t265;

    // 0x180d9e60e: mov rsi, r12
    rsi = v6525;

    // 0x180d9e611: or rsi, rdi
    rsi = v6434;

    // 0x180d9e614: or rsi, r11
    rsi = v6458;

    // 0x180d9e61b: mov dl, byte ptr [rbp - 1]
    rdx = t266;

    // 0x180d9e626: or rax, qword ptr [rbp - 0xf8]
    rax = t267;

    // 0x180d9e62d: setne al
    rax = t268;

    // 0x180d9e64b: xor r9, r10
    r9 = t269;

    // 0x180d9e64e: or al, dl
    rax = t268;

    // 0x180d9e650: and al, bl
    rax = t270;

    // 0x180d9e652: movzx eax, al
    rax = t271;

    // 0x180d9e655: or rax, rsi
    rax = v6875;

    // 0x180d9e65c: imul r15, rax
    r15 = t272;

    // 0x180d9e660: add r15, rcx
    r15 = t273;

    // 0x180d9e663: sub rcx, r9
    rcx = t274;

    // 0x180d9e666: imul rcx, qword ptr [rbp - 0x30]
    rcx = t275;

    // 0x180d9e66b: add rcx, r9
    rcx = t276;

    // 0x180d9e66e: mov rax, r13
    rax = v6770;

    // 0x180d9e671: sub rax, rcx
    rax = t277;

    // 0x180d9e674: mov rdx, rax
    rdx = v6929;

    // 0x180d9e67b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3382;

    // 0x180d9e682: sub rsi, rcx
    rsi = t278;

    // 0x180d9e685: sub rsi, rdx
    rsi = v6945;

    // 0x180d9e688: sub rax, rdx
    rax = v6929;

    // 0x180d9e68b: add rdx, rcx
    rdx = v6919;

    // 0x180d9e692: mov r13, r11
    r13 = v6458;

    // 0x180d9e695: sub rax, rsi
    rax = v6961;

    // 0x180d9e698: add rdx, rsi
    rdx = v6969;

    // 0x180d9e69f: add rdx, rax
    rdx = v6991;

    // 0x180d9e6ac: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4433;

    // 0x180d9e6b3: mov rbx, rsi
    rbx = v7013;

    // 0x180d9e6b6: xor rbx, r9
    rbx = t279;

    // 0x180d9e6b9: imul rbx, r9
    rbx = t280;

    // 0x180d9e6bd: mov rcx, rbx
    rcx = v7024;

    // 0x180d9e6c0: shr rcx, 0x3c
    rcx = t281;

    // 0x180d9e6c4: mov r10, rbx
    r10 = v7024;

    // 0x180d9e6c7: shr r10, 0x20
    r10 = t282;

    // 0x180d9e6cb: shr r10, cl
    r10 = t283;

    // 0x180d9e6d8: mov r8, rsi
    r8 = v7013;

    // 0x180d9e6db: xor r8, r11
    r8 = t284;

    // 0x180d9e6de: imul r8, r11
    r8 = t285;

    // 0x180d9e6e2: mov rcx, r8
    rcx = v7064;

    // 0x180d9e6e5: shr rcx, 0x3c
    rcx = t286;

    // 0x180d9e6e9: mov rax, r8
    rax = v7064;

    // 0x180d9e6ec: shr rax, 0x20
    rax = t287;

    // 0x180d9e6f0: shr rax, cl
    rax = t288;

    // 0x180d9e6f3: xor r10, rbx
    r10 = t289;

    // 0x180d9e6f6: imul r10, r9
    r10 = t290;

    // 0x180d9e6fa: xor rax, r8
    rax = t291;

    // 0x180d9e6fd: imul rax, r11
    rax = t292;

    // 0x180d9e701: xor r10, rax
    r10 = t293;

    // 0x180d9e70e: xor r9, r10
    r9 = t294;

    // 0x180d9e71b: mov r10, rsi
    r10 = v7013;

    // 0x180d9e71e: xor r10, r8
    r10 = t295;

    // 0x180d9e721: imul r10, r8
    r10 = t296;

    // 0x180d9e725: mov rcx, r10
    rcx = v7142;

    // 0x180d9e728: shr rcx, 0x3c
    rcx = t297;

    // 0x180d9e72c: mov r11, r10
    r11 = v7142;

    // 0x180d9e72f: shr r11, 0x20
    r11 = t298;

    // 0x180d9e733: shr r11, cl
    r11 = t299;

    // 0x180d9e736: xor r11, r10
    r11 = t300;

    // 0x180d9e739: imul r11, r8
    r11 = t301;

    // 0x180d9e73d: xor r11, rax
    r11 = t302;

    // 0x180d9e74a: xor rbx, r11
    rbx = t303;

    // 0x180d9e757: mov r10, rsi
    r10 = v7013;

    // 0x180d9e75a: xor r10, r8
    r10 = t304;

    // 0x180d9e75d: imul r10, r8
    r10 = t305;

    // 0x180d9e761: mov rcx, r10
    rcx = v7209;

    // 0x180d9e764: shr rcx, 0x3c
    rcx = t306;

    // 0x180d9e768: mov r11, r10
    r11 = v7209;

    // 0x180d9e76b: shr r11, 0x20
    r11 = t307;

    // 0x180d9e76f: shr r11, cl
    r11 = t308;

    // 0x180d9e772: or rbx, r9
    rbx = t309;

    // 0x180d9e775: xor r11, r10
    r11 = t310;

    // 0x180d9e778: imul r11, r8
    r11 = t311;

    // 0x180d9e77c: xor r11, rax
    r11 = t312;

    // 0x180d9e789: xor rax, r11
    rax = t313;

    // 0x180d9e78c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3367;

    // 0x180d9e793: mov r9, rsi
    r9 = v7013;

    // 0x180d9e796: sub rcx, rsi
    rcx = t314;

    // 0x180d9e799: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6877;

    // 0x180d9e79d: imul rcx, rdi
    rcx = t315;

    // 0x180d9e7a1: add rcx, rsi
    rcx = t316;

    // 0x180d9e7a4: mov r11, qword ptr [rbp - 0x148]
    r11 = v3447;

    // 0x180d9e7ab: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3395;

    // 0x180d9e7b2: sub rsi, r11
    rsi = t317;

    // 0x180d9e7b5: imul rsi, rdi
    rsi = t318;

    // 0x180d9e7b9: add rsi, r11
    rsi = t319;

    // 0x180d9e7bc: mov r8, rsi
    r8 = v7314;

    // 0x180d9e7bf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x180d9e7c6: sub rsi, r11
    rsi = t320;

    // 0x180d9e7c9: or rax, rbx
    rax = t321;

    // 0x180d9e7cc: mov r10, qword ptr [rbp - 0x140]
    r10 = v2673;

    // 0x180d9e7d3: mov rax, qword ptr [rbp - 0x18]
    rax = v6338;

    // 0x180d9e7de: mov rax, qword ptr [rbp - 0x10]
    rax = v6594;

    // 0x180d9e7e6: mov rax, qword ptr [rbp - 0x50]
    rax = v6714;

    // 0x180d9e80d: setne al
    rax = t322;

    // 0x180d9e815: mov rcx, r9
    rcx = v7274;

    // 0x180d9e818: sub edx, ecx
    rdx = t323;

    // 0x180d9e81f: and edx, ebx
    rdx = t324;

    // 0x180d9e821: mov r8, r9
    r8 = v7274;

    // 0x180d9e824: shr r8, 0x3c
    r8 = t325;

    // 0x180d9e828: shr r9, 0x1e
    r9 = t326;

    // 0x180d9e82c: mov ebx, ecx
    rbx = t327;

    // 0x180d9e82e: mov r14, rcx
    r14 = v7441;

    // 0x180d9e831: neg ebx
    rbx = t328;

    // 0x180d9e838: setb cl
    rcx = t329;

    // 0x180d9e843: setne dl
    rdx = t330;

    // 0x180d9e846: add r9d, edx
    r9 = t331;

    // 0x180d9e849: mov ebx, ecx
    rbx = t332;

    // 0x180d9e84b: sub ebx, r9d
    rbx = t333;

    // 0x180d9e84e: neg r9d
    r9 = t334;

    // 0x180d9e857: sete bl
    rbx = t335;

    // 0x180d9e85a: and cl, bl
    rcx = t336;

    // 0x180d9e863: setne bl
    rbx = t337;

    // 0x180d9e866: sete r9b
    r9 = t338;

    // 0x180d9e86a: and dl, r9b
    rdx = t339;

    // 0x180d9e86d: or dl, bl
    rdx = t340;

    // 0x180d9e86f: add dl, r8b
    rdx = t341;

    // 0x180d9e872: sub cl, dl
    rcx = t342;

    // 0x180d9e874: and cl, 8
    rcx = t343;

    // 0x180d9e877: shr cl, 3
    rcx = t344;

    // 0x180d9e87a: shr r14, 0x3f
    r14 = t345;

    // 0x180d9e87e: mov edx, r14d
    rdx = t346;

    // 0x180d9e881: and dl, cl
    rdx = t347;

    // 0x180d9e883: xor dl, cl
    rdx = t348;

    // 0x180d9e885: xor dl, 1
    rdx = t349;

    // 0x180d9e888: and dl, al
    rdx = t350;

    // 0x180d9e88a: and r14b, dl
    r14 = t351;

    // 0x180d9e890: movzx eax, r14b
    rax = t352;

    // 0x180d9e894: mov ecx, eax
    rcx = t352;

    // 0x180d9e896: or cl, byte ptr [rbp - 0x28]
    rcx = t353;

    // 0x180d9e899: movzx ecx, cl
    rcx = t354;

    // 0x180d9e89c: and ecx, 1
    rcx = t355;

    // 0x180d9e89f: imul rcx, rsi
    rcx = t356;

    // 0x180d9e8a3: imul rax, rsi
    rax = t357;

    // 0x180d9e8a7: sub rax, rcx
    rax = t358;

    // 0x180d9e8aa: imul rax, qword ptr [rbp - 0x38]
    rax = t359;

    // 0x180d9e8af: add r11, rcx
    r11 = t360;

    // 0x180d9e8b2: sub rsi, rcx
    rsi = t361;

    // 0x180d9e8b5: add r11, rax
    r11 = t362;

    // 0x180d9e8b8: sub rsi, rax
    rsi = t363;

    // 0x180d9e8c0: add rsi, r11
    rsi = v7739;

    // 0x180d9e8ca: mov r8, qword ptr [rbp - 0x80]
    r8 = v3511;

    // 0x180d9e8ce: mov eax, r8d
    rax = t364;

    // 0x180d9e8d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3421;

    // 0x180d9e8d8: sub rcx, rax
    rcx = t365;

    // 0x180d9e8db: imul rcx, rdi
    rcx = t366;

    // 0x180d9e8df: add rcx, rax
    rcx = t367;

    // 0x180d9e8e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3434;

    // 0x180d9e8f0: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4566;

    // 0x180d9e8f7: sub rcx, rsi
    rcx = t368;

    // 0x180d9e8fa: mov rax, rcx
    rax = v7820;

    // 0x180d9e8fd: mov rdi, rcx
    rdi = v7820;

    // 0x180d9e900: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3205;

    // 0x180d9e907: imul rax, rdx
    rax = t369;

    // 0x180d9e90b: mov rcx, r8
    rcx = v7778;

    // 0x180d9e90e: sub rcx, rsi
    rcx = t370;

    // 0x180d9e911: sub rcx, rax
    rcx = t371;

    // 0x180d9e914: imul rcx, qword ptr [rbp - 0x30]
    rcx = t372;

    // 0x180d9e919: mov r8, rcx
    r8 = v7856;

    // 0x180d9e91c: add rcx, rax
    rcx = t373;

    // 0x180d9e91f: add rsi, rcx
    rsi = t374;

    // 0x180d9e922: sub rdi, rcx
    rdi = t375;

    // 0x180d9e925: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5405;

    // 0x180d9e92c: or rcx, r13
    rcx = v6981;

    // 0x180d9e933: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4604;

    // 0x180d9e93a: sub rcx, rax
    rcx = t376;

    // 0x180d9e93d: sub rcx, r8
    rcx = t377;

    // 0x180d9e940: add rsi, rdi
    rsi = v7870;

    // 0x180d9e943: sub rcx, rdi
    rcx = v7909;

    // 0x180d9e94a: add rcx, rsi
    rcx = v7917;

    // 0x180d9e954: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4803;

    // 0x180d9e95b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5739;

    // 0x180d9e95f: sub rsi, rcx
    rsi = t378;

    // 0x180d9e96c: add rax, rsi
    rax = t379;

    // 0x180d9e96f: add rcx, qword ptr [rbp - 0xb8]
    rcx = t380;

    // 0x180d9e976: mov rsi, rcx
    rsi = v7978;

    // 0x180d9e983: add rcx, rsi
    rcx = t381;

    // 0x180d9e98a: add rcx, rax
    rcx = v7990;

    // 0x180d9e99e: imul rcx, rdx
    rcx = t382;

    // 0x180d9e9ac: add rax, rcx
    rax = t383;

    // 0x180d9e9af: imul rax, qword ptr [rbp - 0x40]
    rax = v8029;

    // 0x180d9e9b4: sub rcx, rax
    rcx = t384;

    // 0x180d9e9c1: add rdx, rcx
    rdx = t385;

    // 0x180d9e9c4: imul rdx, qword ptr [rbp - 0x78]
    rdx = t386;

    // 0x180d9e9c9: sub rcx, rdx
    rcx = t387;

    // 0x180d9e9d6: add rsi, rcx
    rsi = t388;

    // 0x180d9e9dd: sub rcx, rsi
    rcx = v8063;

    // 0x180d9e9ea: add rdi, rcx
    rdi = t389;

    // 0x180d9e9f2: sub rcx, rdi
    rcx = v8085;

    // 0x180d9e9ff: add r8, rcx
    r8 = t390;

    // 0x180d9ea07: add rax, qword ptr [rbp - 0x160]
    rax = t391;

    // 0x180d9ea0e: add rax, rdx
    rax = t392;

    // 0x180d9ea11: add rax, rsi
    rax = v8137;

    // 0x180d9ea14: add rax, rdi
    rax = v8145;

    // 0x180d9ea17: add rax, r8
    rax = v8153;

    // 0x180d9ea24: add rcx, rax
    rcx = t393;

    // 0x180d9ea27: add rcx, qword ptr [rbp - 0x18]
    rcx = t394;

    // 0x180d9ea2b: mov r12, r10
    r12 = v7341;

    // 0x180d9ea35: pop rbp
    rbp = v2057;

    // 0x1804018b0: mov rsp, r12
    rsp = v8187;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6536;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7367;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7380;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6899;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7290;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7003;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7322;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7759;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7797;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7937;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v8221;

    // 0x18006d4e7: mov r12, rdx
    r12 = v8231;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v8229;

    // 0x18006d4f7: mov rdi, r9
    rdi = v8243;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t395;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8407;

    // 0x18006d501: shr r8, 0x20
    r8 = t396;

    // 0x18006d505: mov rcx, rdi
    rcx = v8407;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t397;

    // 0x18006d50c: shr r8, cl
    r8 = t398;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v6140;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v8448;

    // 0x18006d52d: sub rcx, r15
    rcx = v8450;

    // 0x18006d539: xor rdi, r8
    rdi = t399;

    // 0x18006d53c: imul rdi, rdx
    rdi = t400;

    // 0x18006d540: xor rdi, r9
    rdi = t401;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v8446;

    // 0x18006d54f: sub rcx, r12
    rcx = v8500;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v8397;

    // 0x18006d55b: sub rax, r12
    rax = v8448;

    // 0x18006d568: imul rcx, rdi
    rcx = t402;

    // 0x18006d57b: xor r13, rcx
    r13 = t403;

    // 0x18006d57e: mov rbp, rax
    rbp = v8523;

    // 0x18006d581: mov ecx, r13d
    rcx = t404;

    // 0x18006d591: imul rcx, rdi
    rcx = t405;

    // 0x18006d59f: xor rdx, rcx
    rdx = t406;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v8577;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v8584;

    // 0x18006d5a8: add rbp, rax
    rbp = v8523;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t407;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t408;

    // 0x18006d5c8: imul rax, rdi
    rax = t409;

    // 0x18006d5db: xor rcx, r9
    rcx = t410;

    // 0x18006d5de: xor rcx, rax
    rcx = t411;

    // 0x18006d5eb: imul rax, rdi
    rax = t412;

    // 0x18006d5f6: sub r8, rax
    r8 = t413;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8630;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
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
    *(uint8_t*)0x7fff001fee7f = t421;
    *(uint8_t*)0x7fff001fee7e = t422;
    *(uint8_t*)0x7fff001fee7d = t423;
    *(uint8_t*)0x7fff001fee7c = t424;
    *(uint8_t*)0x7fff001fee7b = t425;
    *(uint8_t*)0x7fff001fee7a = t426;
    *(uint8_t*)0x7fff001fee79 = t427;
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
    *(uint8_t*)0x7fff001fee27 = t428;
    *(uint8_t*)0x7fff001fee26 = t429;
    *(uint8_t*)0x7fff001fee25 = t430;
    *(uint8_t*)0x7fff001fee24 = t431;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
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
    *(uint8_t*)0x7fff001feebf = t435;
    *(uint8_t*)0x7fff001feebe = t436;
    *(uint8_t*)0x7fff001feebd = t437;
    *(uint8_t*)0x7fff001feebc = t438;
    *(uint8_t*)0x7fff001feebb = t439;
    *(uint8_t*)0x7fff001feeba = t440;
    *(uint8_t*)0x7fff001feeb9 = t441;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t442;
    *(uint8_t*)0x7fff001feec6 = t443;
    *(uint8_t*)0x7fff001feec5 = t444;
    *(uint8_t*)0x7fff001feec4 = t445;
    *(uint8_t*)0x7fff001feec3 = t446;
    *(uint8_t*)0x7fff001feec2 = t447;
    *(uint8_t*)0x7fff001feec1 = t448;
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
    *(uint8_t*)0x7fff001feee7 = t449;
    *(uint8_t*)0x7fff001feee6 = t450;
    *(uint8_t*)0x7fff001feee5 = t451;
    *(uint8_t*)0x7fff001feee4 = t452;
    *(uint8_t*)0x7fff001feee3 = t453;
    *(uint8_t*)0x7fff001feee2 = t454;
    *(uint8_t*)0x7fff001feee1 = t455;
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
    *(uint8_t*)0x7fff001feeff = t456;
    *(uint8_t*)0x7fff001feefe = t457;
    *(uint8_t*)0x7fff001feefd = t458;
    *(uint8_t*)0x7fff001feefc = t459;
    *(uint8_t*)0x7fff001feefb = t460;
    *(uint8_t*)0x7fff001feefa = t461;
    *(uint8_t*)0x7fff001feef9 = t462;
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
    *(uint8_t*)0x7fff001fef0f = t463;
    *(uint8_t*)0x7fff001fef0e = t464;
    *(uint8_t*)0x7fff001fef0d = t465;
    *(uint8_t*)0x7fff001fef0c = t466;
    *(uint8_t*)0x7fff001fef0b = t467;
    *(uint8_t*)0x7fff001fef0a = t468;
    *(uint8_t*)0x7fff001fef09 = t469;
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
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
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
    *(uint8_t*)0x7fff001fef7f = t484;
    *(uint8_t*)0x7fff001fef7e = t485;
    *(uint8_t*)0x7fff001fef7d = t486;
    *(uint8_t*)0x7fff001fef7c = t487;
    *(uint8_t*)0x7fff001fef7b = t488;
    *(uint8_t*)0x7fff001fef7a = t489;
    *(uint8_t*)0x7fff001fef79 = t490;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t491;
    *(uint8_t*)0x7fff001fefbe = t492;
    *(uint8_t*)0x7fff001fefbd = t493;
    *(uint8_t*)0x7fff001fefbc = t494;
    *(uint8_t*)0x7fff001fefbb = t495;
    *(uint8_t*)0x7fff001fefba = t496;
    *(uint8_t*)0x7fff001fefb9 = t497;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a6681: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c0b66: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c0b77: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d9d951: push rbp
    *(uint8_t*)0x7fff001fee37 = t491;
    *(uint8_t*)0x7fff001fee36 = t492;
    *(uint8_t*)0x7fff001fee35 = t493;
    *(uint8_t*)0x7fff001fee34 = t494;
    *(uint8_t*)0x7fff001fee33 = t495;
    *(uint8_t*)0x7fff001fee32 = t496;
    *(uint8_t*)0x7fff001fee31 = t497;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d9d985: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe80ac86333d278a7;

    // 0x180d9d98b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2825;

    // 0x180d9d99b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe80ac86333d278a8;

    // 0x180d9d9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3092aacd20e314;

    // 0x180d9d9b6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x180d9d9c9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3092aacd20e313;

    // 0x180d9d9cf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d9da69: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t498;
    *(uint8_t*)0x7fff001fedf6 = t499;
    *(uint8_t*)0x7fff001fedf5 = t500;
    *(uint8_t*)0x7fff001fedf4 = t501;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x180d9dac5: cmp r10, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x180d9dad0: and ecx, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x180d9dad5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t507;
    *(uint8_t*)0x7fff001fed8e = t508;
    *(uint8_t*)0x7fff001fed8d = t509;
    *(uint8_t*)0x7fff001fed8c = t510;
    *(uint8_t*)0x7fff001fed8b = t511;
    *(uint8_t*)0x7fff001fed8a = t512;
    *(uint8_t*)0x7fff001fed89 = t513;
    *(uint64_t*)0x7fff001fed88 = v3205;

    // 0x180d9daf4: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x180d9db24: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t514;
    *(uint8_t*)0x7fff001fecd6 = t515;
    *(uint8_t*)0x7fff001fecd5 = t516;
    *(uint8_t*)0x7fff001fecd4 = t517;
    *(uint8_t*)0x7fff001fecd3 = t518;
    *(uint8_t*)0x7fff001fecd2 = t519;
    *(uint8_t*)0x7fff001fecd1 = t520;
    *(uint64_t*)0x7fff001fecd0 = v3283;

    // 0x180d9db2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x20;
    *(uint8_t*)0x7fff001fed7e = 0x4c;
    *(uint8_t*)0x7fff001fed7d = 0x29;
    *(uint8_t*)0x7fff001fed7c = 0x4;
    *(uint8_t*)0x7fff001fed7b = 0x3c;
    *(uint8_t*)0x7fff001fed7a = 0xea;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v3302;

    // 0x180d9db3b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t521;
    *(uint8_t*)0x7fff001fed26 = t522;
    *(uint8_t*)0x7fff001fed25 = t523;
    *(uint8_t*)0x7fff001fed24 = t524;
    *(uint8_t*)0x7fff001fed23 = t525;
    *(uint8_t*)0x7fff001fed22 = t526;
    *(uint8_t*)0x7fff001fed21 = t527;
    *(uint64_t*)0x7fff001fed20 = v3315;

    // 0x180d9db47: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t528;
    *(uint8_t*)0x7fff001fed1e = t529;
    *(uint8_t*)0x7fff001fed1d = t530;
    *(uint8_t*)0x7fff001fed1c = t531;
    *(uint8_t*)0x7fff001fed1b = t532;
    *(uint8_t*)0x7fff001fed1a = t533;
    *(uint8_t*)0x7fff001fed19 = t534;
    *(uint64_t*)0x7fff001fed18 = v3328;

    // 0x180d9db56: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t535;
    *(uint8_t*)0x7fff001fedc6 = t536;
    *(uint8_t*)0x7fff001fedc5 = t537;
    *(uint8_t*)0x7fff001fedc4 = t538;
    *(uint8_t*)0x7fff001fedc3 = t539;
    *(uint8_t*)0x7fff001fedc2 = t540;
    *(uint8_t*)0x7fff001fedc1 = t541;
    *(uint64_t*)0x7fff001fedc0 = v3341;

    // 0x180d9db62: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t542;
    *(uint8_t*)0x7fff001fed06 = t543;
    *(uint8_t*)0x7fff001fed05 = t544;
    *(uint8_t*)0x7fff001fed04 = t545;
    *(uint8_t*)0x7fff001fed03 = t546;
    *(uint8_t*)0x7fff001fed02 = t547;
    *(uint8_t*)0x7fff001fed01 = t548;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x180d9db71: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t549;
    *(uint8_t*)0x7fff001fece6 = t550;
    *(uint8_t*)0x7fff001fece5 = t551;
    *(uint8_t*)0x7fff001fece4 = t552;
    *(uint8_t*)0x7fff001fece3 = t553;
    *(uint8_t*)0x7fff001fece2 = t554;
    *(uint8_t*)0x7fff001fece1 = t555;
    *(uint64_t*)0x7fff001fece0 = v3367;

    // 0x180d9db88: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t556;
    *(uint8_t*)0x7fff001fecfe = t557;
    *(uint8_t*)0x7fff001fecfd = t558;
    *(uint8_t*)0x7fff001fecfc = t559;
    *(uint8_t*)0x7fff001fecfb = t560;
    *(uint8_t*)0x7fff001fecfa = t561;
    *(uint8_t*)0x7fff001fecf9 = t562;
    *(uint64_t*)0x7fff001fecf8 = v3382;

    // 0x180d9db97: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t563;
    *(uint8_t*)0x7fff001fecde = t564;
    *(uint8_t*)0x7fff001fecdd = t565;
    *(uint8_t*)0x7fff001fecdc = t566;
    *(uint8_t*)0x7fff001fecdb = t567;
    *(uint8_t*)0x7fff001fecda = t568;
    *(uint8_t*)0x7fff001fecd9 = t569;
    *(uint64_t*)0x7fff001fecd8 = v3395;

    // 0x180d9dba6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t570;
    *(uint8_t*)0x7fff001feda6 = t571;
    *(uint8_t*)0x7fff001feda5 = t572;
    *(uint8_t*)0x7fff001feda4 = t573;
    *(uint8_t*)0x7fff001feda3 = t574;
    *(uint8_t*)0x7fff001feda2 = t575;
    *(uint8_t*)0x7fff001feda1 = t576;
    *(uint64_t*)0x7fff001feda0 = v3408;

    // 0x180d9dbb5: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t577;
    *(uint8_t*)0x7fff001fed86 = t578;
    *(uint8_t*)0x7fff001fed85 = t579;
    *(uint8_t*)0x7fff001fed84 = t580;
    *(uint8_t*)0x7fff001fed83 = t581;
    *(uint8_t*)0x7fff001fed82 = t582;
    *(uint8_t*)0x7fff001fed81 = t583;
    *(uint64_t*)0x7fff001fed80 = v3421;

    // 0x180d9dbc4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3434;

    // 0x180d9dbcf: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = v1039;
    *(uint8_t*)0x7fff001fecee = v1037;
    *(uint8_t*)0x7fff001feced = v1035;
    *(uint8_t*)0x7fff001fecec = v1033;
    *(uint8_t*)0x7fff001feceb = v1031;
    *(uint8_t*)0x7fff001fecea = v1029;
    *(uint8_t*)0x7fff001fece9 = v1027;
    *(uint64_t*)0x7fff001fece8 = v3447;

    // 0x180d9dbf0: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2857;

    // 0x180d9dc5d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3380;

    // 0x180d9dc87: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xbb50729ea73c8d1a;

    // 0x180d9dcb0: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x180d9dcc7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3686;

    // 0x180d9dccf: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3765;

    // 0x180d9dcd6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3780;

    // 0x180d9dce3: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = v1071;
    *(uint8_t*)0x7fff001fedb6 = v1069;
    *(uint8_t*)0x7fff001fedb5 = v1067;
    *(uint8_t*)0x7fff001fedb4 = v1065;
    *(uint8_t*)0x7fff001fedb3 = v1063;
    *(uint8_t*)0x7fff001fedb2 = v1061;
    *(uint8_t*)0x7fff001fedb1 = v1059;
    *(uint64_t*)0x7fff001fedb0 = v3511;

    // 0x180d9dce7: sub edx, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x180d9dcea: add edx, 0xa53d18f7
    *(bytes<0>*)<sym> = t585;

    // 0x180d9dcf3: add edx, r13d
    *(bytes<0>*)<sym> = t586;

    // 0x180d9dd14: cmp r9, r8
    *(bytes<0>*)<sym> = t587;

    // 0x180d9dd17: adc r13d, 0
    *(bytes<0>*)<sym> = t588;

    // 0x180d9dd2b: mov ebx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x180d9dd2d: and ebx, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x180d9dd30: lea r8d, [r14 + 8]
    *(bytes<0>*)<sym> = t591;

    // 0x180d9dd37: and r9d, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x180d9dd46: mov r14d, r11d
    *(bytes<0>*)<sym> = t593;

    // 0x180d9dd49: and r14d, edi
    *(bytes<0>*)<sym> = t594;

    // 0x180d9dd4c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x180d9dd4f: adc r11d, 0
    *(bytes<0>*)<sym> = t596;

    // 0x180d9dd5d: and ebx, edi
    *(bytes<0>*)<sym> = t597;

    // 0x180d9dd66: cmp ebx, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x180d9dd88: movzx r9d, r11b
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x180d9dd9e: and r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t601;

    // 0x180d9dda5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t602;
    *(uint8_t*)0x7fff001fede6 = t603;
    *(uint8_t*)0x7fff001fede5 = t604;
    *(uint8_t*)0x7fff001fede4 = t605;
    *(uint8_t*)0x7fff001fede3 = t606;
    *(uint8_t*)0x7fff001fede2 = t607;
    *(uint8_t*)0x7fff001fede1 = t608;
    *(uint64_t*)0x7fff001fede0 = v3912;

    // 0x180d9ddb2: cmp r8d, 8
    *(bytes<0>*)<sym> = t609;

    // 0x180d9ddb9: add r9d, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x180d9ddca: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t611;

    // 0x180d9dde7: movzx r8d, bl
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x180d9de03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint8_t*)0x7fff001fee1b = t618;
    *(uint8_t*)0x7fff001fee1a = t619;
    *(uint8_t*)0x7fff001fee19 = t620;
    *(uint64_t*)0x7fff001fee18 = v4223;

    // 0x180d9de21: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x180d9de95: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4393;

    // 0x180d9dec6: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t621;
    *(uint8_t*)0x7fff001fedd6 = t622;
    *(uint8_t*)0x7fff001fedd5 = t623;
    *(uint8_t*)0x7fff001fedd4 = t624;
    *(uint8_t*)0x7fff001fedd3 = t625;
    *(uint8_t*)0x7fff001fedd2 = t626;
    *(uint8_t*)0x7fff001fedd1 = t627;
    *(uint64_t*)0x7fff001fedd0 = v4456;

    // 0x180d9ded1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4483;

    // 0x180d9dee3: cmp rsi, r8
    *(bytes<0>*)<sym> = t628;

    // 0x180d9dee6: adc eax, 0
    *(bytes<0>*)<sym> = t629;

    // 0x180d9dee9: cmp r8, 1
    *(bytes<0>*)<sym> = t630;

    // 0x180d9deed: adc eax, -1
    *(bytes<0>*)<sym> = t631;

    // 0x180d9def0: sub eax, edi
    *(bytes<0>*)<sym> = t632;

    // 0x180d9defc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t633;
    *(uint8_t*)0x7fff001fed16 = t634;
    *(uint8_t*)0x7fff001fed15 = t635;
    *(uint8_t*)0x7fff001fed14 = t636;
    *(uint8_t*)0x7fff001fed13 = t637;
    *(uint8_t*)0x7fff001fed12 = t638;
    *(uint8_t*)0x7fff001fed11 = t639;
    *(uint64_t*)0x7fff001fed10 = v4566;

    // 0x180d9df16: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t640;
    *(uint8_t*)0x7fff001fed0e = t641;
    *(uint8_t*)0x7fff001fed0d = t642;
    *(uint8_t*)0x7fff001fed0c = t643;
    *(uint8_t*)0x7fff001fed0b = t644;
    *(uint8_t*)0x7fff001fed0a = t645;
    *(uint8_t*)0x7fff001fed09 = t646;
    *(uint64_t*)0x7fff001fed08 = v4604;

    // 0x180d9df48: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t647;
    *(uint8_t*)0x7fff001fed56 = t648;
    *(uint8_t*)0x7fff001fed55 = t649;
    *(uint8_t*)0x7fff001fed54 = t650;
    *(uint8_t*)0x7fff001fed53 = t651;
    *(uint8_t*)0x7fff001fed52 = t652;
    *(uint8_t*)0x7fff001fed51 = t653;
    *(uint64_t*)0x7fff001fed50 = v4693;

    // 0x180d9dfa8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t654;
    *(uint8_t*)0x7fff001fed2e = t655;
    *(uint8_t*)0x7fff001fed2d = t656;
    *(uint8_t*)0x7fff001fed2c = t657;
    *(uint8_t*)0x7fff001fed2b = t658;
    *(uint8_t*)0x7fff001fed2a = t659;
    *(uint8_t*)0x7fff001fed29 = t660;
    *(uint64_t*)0x7fff001fed28 = v4803;

    // 0x180d9e01a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t661;
    *(uint8_t*)0x7fff001fed3e = t662;
    *(uint8_t*)0x7fff001fed3d = t663;
    *(uint8_t*)0x7fff001fed3c = t664;
    *(uint8_t*)0x7fff001fed3b = t665;
    *(uint8_t*)0x7fff001fed3a = t666;
    *(uint8_t*)0x7fff001fed39 = t667;
    *(uint64_t*)0x7fff001fed38 = v4934;

    // 0x180d9e03b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t668;
    *(uint8_t*)0x7fff001fed46 = t669;
    *(uint8_t*)0x7fff001fed45 = t670;
    *(uint8_t*)0x7fff001fed44 = t671;
    *(uint8_t*)0x7fff001fed43 = t672;
    *(uint8_t*)0x7fff001fed42 = t673;
    *(uint8_t*)0x7fff001fed41 = t674;
    *(uint64_t*)0x7fff001fed40 = v4974;

    // 0x180d9e073: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5031;

    // 0x180d9e095: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = v1087;
    *(uint8_t*)0x7fff001fed36 = v1085;
    *(uint8_t*)0x7fff001fed35 = v1083;
    *(uint8_t*)0x7fff001fed34 = v1081;
    *(uint8_t*)0x7fff001fed33 = v1079;
    *(uint8_t*)0x7fff001fed32 = v1077;
    *(uint8_t*)0x7fff001fed31 = v1075;
    *(uint64_t*)0x7fff001fed30 = v4433;

    // 0x180d9e0cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t675;
    *(uint8_t*)0x7fff001fed4e = t676;
    *(uint8_t*)0x7fff001fed4d = t677;
    *(uint8_t*)0x7fff001fed4c = t678;
    *(uint8_t*)0x7fff001fed4b = t679;
    *(uint8_t*)0x7fff001fed4a = t680;
    *(uint8_t*)0x7fff001fed49 = t681;
    *(uint64_t*)0x7fff001fed48 = v5137;

    // 0x180d9e0dc: movzx ecx, r8b
    *(bytes<0>*)<sym> = t682;
    *(bytes<0>*)<sym> = t683;

    // 0x180d9e0e0: and r9d, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x180d9e0e6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t685;
    *(uint8_t*)0x7fff001fedfe = t686;
    *(uint8_t*)0x7fff001fedfd = t687;
    *(uint8_t*)0x7fff001fedfc = t688;
    *(uint8_t*)0x7fff001fedfb = t689;
    *(uint8_t*)0x7fff001fedfa = t690;
    *(uint8_t*)0x7fff001fedf9 = t691;
    *(uint64_t*)0x7fff001fedf8 = v5164;

    // 0x180d9e1aa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5405;

    // 0x180d9e1cd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5447;

    // 0x180d9e1fe: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001ff043 = v1063;
    *(uint8_t*)0x7fff001ff042 = v1061;
    *(uint8_t*)0x7fff001ff041 = v1059;
    *(uint8_t*)0x7fff001ff040 = v1057;
    *(uint32_t*)0x7fff001ff040 = v3841;

    // 0x180d9e21e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5545;

    // 0x180d9e269: cmp r8, rcx
    *(bytes<0>*)<sym> = t692;

    // 0x180d9e270: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5649;

    // 0x180d9e288: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5668;

    // 0x180d9e2be: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t693;
    *(uint8_t*)0x7fff001fedce = t694;
    *(uint8_t*)0x7fff001fedcd = t695;
    *(uint8_t*)0x7fff001fedcc = t696;
    *(uint8_t*)0x7fff001fedcb = t697;
    *(uint8_t*)0x7fff001fedca = t698;
    *(uint8_t*)0x7fff001fedc9 = t699;
    *(uint64_t*)0x7fff001fedc8 = v5739;

    // 0x180d9e2c8: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5422;

    // 0x180d9e36c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5950;

    // 0x180d9e383: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9951470a061120cd;

    // 0x180d9e3c8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcf1a498c5f141a99;

    // 0x180d9e3d7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6079;

    // 0x180d9e41b: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff027 = t700;
    *(uint8_t*)0x7fff001ff026 = t701;
    *(uint8_t*)0x7fff001ff025 = t702;
    *(uint8_t*)0x7fff001ff024 = t703;
    *(uint8_t*)0x7fff001ff023 = t704;
    *(uint8_t*)0x7fff001ff022 = t705;
    *(uint8_t*)0x7fff001ff021 = t706;
    *(uint64_t*)0x7fff001ff020 = v6140;

    // 0x180d9e433: cmp r14, rax
    *(bytes<0>*)<sym> = 0x163071fc0b54f45a;

    // 0x180d9e4a6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6192;

    // 0x180d9e4b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t707;
    *(uint8_t*)0x7fff001fee1e = t708;
    *(uint8_t*)0x7fff001fee1d = t709;
    *(uint8_t*)0x7fff001fee1c = t710;
    *(uint8_t*)0x7fff001fee1b = t711;
    *(uint8_t*)0x7fff001fee1a = t712;
    *(uint8_t*)0x7fff001fee19 = t713;
    *(uint64_t*)0x7fff001fee18 = v6338;

    // 0x180d9e4e8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t714;
    *(uint8_t*)0x7fff001fee06 = t715;
    *(uint8_t*)0x7fff001fee05 = t716;
    *(uint8_t*)0x7fff001fee04 = t717;
    *(uint8_t*)0x7fff001fee03 = t718;
    *(uint8_t*)0x7fff001fee02 = t719;
    *(uint8_t*)0x7fff001fee01 = t720;
    *(uint64_t*)0x7fff001fee00 = v6394;

    // 0x180d9e58b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t721;
    *(uint8_t*)0x7fff001fee26 = t722;
    *(uint8_t*)0x7fff001fee25 = t723;
    *(uint8_t*)0x7fff001fee24 = t724;
    *(uint8_t*)0x7fff001fee23 = t725;
    *(uint8_t*)0x7fff001fee22 = t726;
    *(uint8_t*)0x7fff001fee21 = t727;
    *(uint64_t*)0x7fff001fee20 = v6594;

    // 0x180d9e59f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t728;
    *(uint8_t*)0x7fff001fedbe = t729;
    *(uint8_t*)0x7fff001fedbd = t730;
    *(uint8_t*)0x7fff001fedbc = t731;
    *(uint8_t*)0x7fff001fedbb = t689;
    *(uint8_t*)0x7fff001fedba = t690;
    *(uint8_t*)0x7fff001fedb9 = t691;
    *(uint64_t*)0x7fff001fedb8 = v6627;

    // 0x180d9e5cb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t732;
    *(uint8_t*)0x7fff001fede6 = t733;
    *(uint8_t*)0x7fff001fede5 = t734;
    *(uint8_t*)0x7fff001fede4 = t735;
    *(uint8_t*)0x7fff001fede3 = t736;
    *(uint8_t*)0x7fff001fede2 = t737;
    *(uint8_t*)0x7fff001fede1 = t738;
    *(uint64_t*)0x7fff001fede0 = v6714;

    // 0x180d9e617: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6791;

    // 0x180d9e652: movzx eax, al
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x180d9e658: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t741;
    *(uint8_t*)0x7fff001fee16 = t742;
    *(uint8_t*)0x7fff001fee15 = t743;
    *(uint8_t*)0x7fff001fee14 = t744;
    *(uint8_t*)0x7fff001fee13 = t745;
    *(uint8_t*)0x7fff001fee12 = t746;
    *(uint8_t*)0x7fff001fee11 = t747;
    *(uint64_t*)0x7fff001fee10 = v6877;

    // 0x180d9e7d7: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t748;
    *(uint8_t*)0x7fff001fee46 = t749;
    *(uint8_t*)0x7fff001fee45 = t750;
    *(uint8_t*)0x7fff001fee44 = t751;
    *(uint8_t*)0x7fff001fee43 = t752;
    *(uint8_t*)0x7fff001fee42 = t753;
    *(uint8_t*)0x7fff001fee41 = t754;
    *(uint64_t*)0x7fff001fee40 = v7343;

    // 0x180d9e7da: mov qword ptr [r10 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t755;
    *(uint8_t*)0x7fff001fee7e = t756;
    *(uint8_t*)0x7fff001fee7d = t757;
    *(uint8_t*)0x7fff001fee7c = t758;
    *(uint8_t*)0x7fff001fee7b = t759;
    *(uint8_t*)0x7fff001fee7a = t760;
    *(uint8_t*)0x7fff001fee79 = t761;
    *(uint64_t*)0x7fff001fee78 = v6536;

    // 0x180d9e7e2: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t762;
    *(uint8_t*)0x7fff001feebe = t763;
    *(uint8_t*)0x7fff001feebd = t764;
    *(uint8_t*)0x7fff001feebc = t765;
    *(uint8_t*)0x7fff001feebb = t766;
    *(uint8_t*)0x7fff001feeba = t767;
    *(uint8_t*)0x7fff001feeb9 = t768;
    *(uint64_t*)0x7fff001feeb8 = v7367;

    // 0x180d9e7ea: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t769;
    *(uint8_t*)0x7fff001feec6 = t770;
    *(uint8_t*)0x7fff001feec5 = t771;
    *(uint8_t*)0x7fff001feec4 = t772;
    *(uint8_t*)0x7fff001feec3 = t773;
    *(uint8_t*)0x7fff001feec2 = t774;
    *(uint8_t*)0x7fff001feec1 = t775;
    *(uint64_t*)0x7fff001feec0 = v7380;

    // 0x180d9e7f1: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t776;
    *(uint8_t*)0x7fff001feee6 = t777;
    *(uint8_t*)0x7fff001feee5 = t778;
    *(uint8_t*)0x7fff001feee4 = t779;
    *(uint8_t*)0x7fff001feee3 = t780;
    *(uint8_t*)0x7fff001feee2 = t781;
    *(uint8_t*)0x7fff001feee1 = t782;
    *(uint64_t*)0x7fff001feee0 = v6899;

    // 0x180d9e7f8: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t783;
    *(uint8_t*)0x7fff001feefe = t784;
    *(uint8_t*)0x7fff001feefd = t785;
    *(uint8_t*)0x7fff001feefc = t786;
    *(uint8_t*)0x7fff001feefb = t787;
    *(uint8_t*)0x7fff001feefa = t788;
    *(uint8_t*)0x7fff001feef9 = t789;
    *(uint64_t*)0x7fff001feef8 = v7290;

    // 0x180d9e7ff: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t790;
    *(uint8_t*)0x7fff001fef0e = t791;
    *(uint8_t*)0x7fff001fef0d = t792;
    *(uint8_t*)0x7fff001fef0c = t793;
    *(uint8_t*)0x7fff001fef0b = t794;
    *(uint8_t*)0x7fff001fef0a = t795;
    *(uint8_t*)0x7fff001fef09 = t796;
    *(uint64_t*)0x7fff001fef08 = v7003;

    // 0x180d9e806: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t797;
    *(uint8_t*)0x7fff001fef36 = t798;
    *(uint8_t*)0x7fff001fef35 = t799;
    *(uint8_t*)0x7fff001fef34 = t800;
    *(uint8_t*)0x7fff001fef33 = t801;
    *(uint8_t*)0x7fff001fef32 = t802;
    *(uint8_t*)0x7fff001fef31 = t803;
    *(uint64_t*)0x7fff001fef30 = v7322;

    // 0x180d9e818: sub edx, ecx
    *(bytes<0>*)<sym> = t804;

    // 0x180d9e81f: and edx, ebx
    *(bytes<0>*)<sym> = t805;

    // 0x180d9e82c: mov ebx, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x180d9e831: neg ebx
    *(bytes<0>*)<sym> = t807;

    // 0x180d9e835: cmp edx, 0x10
    *(bytes<0>*)<sym> = t808;

    // 0x180d9e83d: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t809;

    // 0x180d9e846: add r9d, edx
    *(bytes<0>*)<sym> = t810;

    // 0x180d9e849: mov ebx, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x180d9e84b: sub ebx, r9d
    *(bytes<0>*)<sym> = t812;

    // 0x180d9e84e: neg r9d
    *(bytes<0>*)<sym> = t813;

    // 0x180d9e851: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t814;

    // 0x180d9e85c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t815;

    // 0x180d9e87e: mov edx, r14d
    *(bytes<0>*)<sym> = t816;

    // 0x180d9e890: movzx eax, r14b
    *(bytes<0>*)<sym> = t817;

    // 0x180d9e899: movzx ecx, cl
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x180d9e89c: and ecx, 1
    *(bytes<0>*)<sym> = t820;

    // 0x180d9e8c3: mov qword ptr [r10 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t821;
    *(uint8_t*)0x7fff001fef3e = t822;
    *(uint8_t*)0x7fff001fef3d = t823;
    *(uint8_t*)0x7fff001fef3c = t824;
    *(uint8_t*)0x7fff001fef3b = t825;
    *(uint8_t*)0x7fff001fef3a = t826;
    *(uint8_t*)0x7fff001fef39 = t827;
    *(uint64_t*)0x7fff001fef38 = v7759;

    // 0x180d9e8ce: mov eax, r8d
    *(bytes<0>*)<sym> = t828;

    // 0x180d9e8e2: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t829;
    *(uint8_t*)0x7fff001fef7e = t830;
    *(uint8_t*)0x7fff001fef7d = t831;
    *(uint8_t*)0x7fff001fef7c = t832;
    *(uint8_t*)0x7fff001fef7b = t833;
    *(uint8_t*)0x7fff001fef7a = t834;
    *(uint8_t*)0x7fff001fef79 = t835;
    *(uint64_t*)0x7fff001fef78 = v7797;

    // 0x180d9e94d: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v7937;

    // 0x180d9e98d: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t843;
    *(uint8_t*)0x7fff001fefde = t844;
    *(uint8_t*)0x7fff001fefdd = t845;
    *(uint8_t*)0x7fff001fefdc = t846;
    *(uint8_t*)0x7fff001fefdb = t847;
    *(uint8_t*)0x7fff001fefda = t848;
    *(uint8_t*)0x7fff001fefd9 = t849;
    *(uint64_t*)0x7fff001fefd8 = v8002;

    // 0x1804018b3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1804018b8;

    // 0x1804018c0: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1804018c5;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t850;
    *(uint8_t*)0x7fff001feff6 = t851;
    *(uint8_t*)0x7fff001feff5 = t852;
    *(uint8_t*)0x7fff001feff4 = t853;
    *(uint8_t*)0x7fff001feff3 = t854;
    *(uint8_t*)0x7fff001feff2 = t855;
    *(uint8_t*)0x7fff001feff1 = t856;
    *(uint64_t*)0x7fff001feff0 = v8237;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t857;
    *(uint8_t*)0x7fff001fefee = t858;
    *(uint8_t*)0x7fff001fefed = t859;
    *(uint8_t*)0x7fff001fefec = t860;
    *(uint8_t*)0x7fff001fefeb = t861;
    *(uint8_t*)0x7fff001fefea = t862;
    *(uint8_t*)0x7fff001fefe9 = t863;
    *(uint64_t*)0x7fff001fefe8 = v8241;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t864;
    *(uint8_t*)0x7fff001fefe6 = t865;
    *(uint8_t*)0x7fff001fefe5 = t866;
    *(uint8_t*)0x7fff001fefe4 = t867;
    *(uint8_t*)0x7fff001fefe3 = t868;
    *(uint8_t*)0x7fff001fefe2 = t869;
    *(uint8_t*)0x7fff001fefe1 = t870;
    *(uint64_t*)0x7fff001fefe0 = v8261;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = t871;
    *(uint8_t*)0x7fff001fefde = t872;
    *(uint8_t*)0x7fff001fefdd = t873;
    *(uint8_t*)0x7fff001fefdc = t874;
    *(uint8_t*)0x7fff001fefdb = t875;
    *(uint8_t*)0x7fff001fefda = t876;
    *(uint8_t*)0x7fff001fefd9 = t877;
    *(uint64_t*)0x7fff001fefd8 = v8251;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t878;
    *(uint8_t*)0x7fff001fefd6 = t879;
    *(uint8_t*)0x7fff001fefd5 = t880;
    *(uint8_t*)0x7fff001fefd4 = t881;
    *(uint8_t*)0x7fff001fefd3 = t882;
    *(uint8_t*)0x7fff001fefd2 = t883;
    *(uint8_t*)0x7fff001fefd1 = t884;
    *(uint64_t*)0x7fff001fefd0 = v8257;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t885;
    *(uint8_t*)0x7fff001fefce = t886;
    *(uint8_t*)0x7fff001fefcd = t887;
    *(uint8_t*)0x7fff001fefcc = t888;
    *(uint8_t*)0x7fff001fefcb = t889;
    *(uint8_t*)0x7fff001fefca = t890;
    *(uint8_t*)0x7fff001fefc9 = t891;
    *(uint64_t*)0x7fff001fefc8 = v8215;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t892;
    *(uint8_t*)0x7fff001fefc6 = t893;
    *(uint8_t*)0x7fff001fefc5 = t894;
    *(uint8_t*)0x7fff001fefc4 = t895;
    *(uint8_t*)0x7fff001fefc3 = t896;
    *(uint8_t*)0x7fff001fefc2 = t897;
    *(uint8_t*)0x7fff001fefc1 = t898;
    *(uint64_t*)0x7fff001fefc0 = v8271;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t899;
    *(uint8_t*)0x7fff001fefbe = t900;
    *(uint8_t*)0x7fff001fefbd = t901;
    *(uint8_t*)0x7fff001fefbc = t902;
    *(uint8_t*)0x7fff001fefbb = t903;
    *(uint8_t*)0x7fff001fefba = t904;
    *(uint8_t*)0x7fff001fefb9 = t905;
    *(uint64_t*)0x7fff001fefb8 = v8249;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v8397;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v8397;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t906;
    *(uint8_t*)0x7fff001fefb6 = t907;
    *(uint8_t*)0x7fff001fefb5 = t908;
    *(uint8_t*)0x7fff001fefb4 = t909;
    *(uint8_t*)0x7fff001fefb3 = t910;
    *(uint8_t*)0x7fff001fefb2 = t911;
    *(uint8_t*)0x7fff001fefb1 = t912;
    *(uint64_t*)0x7fff001fefb0 = v8399;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8502;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t913;
    *(uint8_t*)0x7fff001fef86 = t914;
    *(uint8_t*)0x7fff001fef85 = t915;
    *(uint8_t*)0x7fff001fef84 = t916;
    *(uint8_t*)0x7fff001fef83 = t917;
    *(uint8_t*)0x7fff001fef82 = t918;
    *(uint8_t*)0x7fff001fef81 = t919;
    *(uint64_t*)0x7fff001fef80 = v8444;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t920;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t921;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t922;
    *(uint8_t*)0x7fff001fefae = t923;
    *(uint8_t*)0x7fff001fefad = t924;
    *(uint8_t*)0x7fff001fefac = t925;
    *(uint8_t*)0x7fff001fefab = t926;
    *(uint8_t*)0x7fff001fefaa = t927;
    *(uint8_t*)0x7fff001fefa9 = t928;
    *(uint64_t*)0x7fff001fefa8 = v8521;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t929;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t930;
    *(uint8_t*)0x7fff001fefa6 = t931;
    *(uint8_t*)0x7fff001fefa5 = t932;
    *(uint8_t*)0x7fff001fefa4 = t933;
    *(uint8_t*)0x7fff001fefa3 = t934;
    *(uint8_t*)0x7fff001fefa2 = t935;
    *(uint8_t*)0x7fff001fefa1 = t936;
    *(uint64_t*)0x7fff001fefa0 = v8243;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x9d677872196784fb: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t937;
    *(uint8_t*)0xb9eac30525931914 = t937;

    // 0x9d677872196784fd: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t938;
    *(uint8_t*)0xb9eac30525931914 = t938;

    // 0x9d677872196784ff: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t939;
    *(uint8_t*)0xb9eac30525931914 = t939;

    // 0x9d67787219678501: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t940;
    *(uint8_t*)0xb9eac30525931914 = t940;

    // 0x9d67787219678503: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t941;
    *(uint8_t*)0xb9eac30525931914 = t941;

    // 0x9d67787219678505: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t942;
    *(uint8_t*)0xb9eac30525931914 = t942;

    // 0x9d67787219678507: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t943;
    *(uint8_t*)0xb9eac30525931914 = t943;

    // 0x9d67787219678509: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t944;
    *(uint8_t*)0xb9eac30525931914 = t944;

    // 0x9d6778721967850b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t945;
    *(uint8_t*)0xb9eac30525931914 = t945;

    // 0x9d6778721967850d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t946;
    *(uint8_t*)0xb9eac30525931914 = t946;

    // 0x9d6778721967850f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t947;
    *(uint8_t*)0xb9eac30525931914 = t947;

    // 0x9d67787219678511: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t948;
    *(uint8_t*)0xb9eac30525931914 = t948;

    // 0x9d67787219678513: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t949;
    *(uint8_t*)0xb9eac30525931914 = t949;

    // 0x9d67787219678515: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t950;
    *(uint8_t*)0xb9eac30525931914 = t950;

    // 0x9d67787219678517: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t951;
    *(uint8_t*)0xb9eac30525931914 = t951;

    // 0x9d67787219678519: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t952;
    *(uint8_t*)0xb9eac30525931914 = t952;

    // 0x9d6778721967851b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t953;
    *(uint8_t*)0xb9eac30525931914 = t953;

    // 0x9d6778721967851d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t954;
    *(uint8_t*)0xb9eac30525931914 = t954;

    // 0x9d6778721967851f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t955;
    *(uint8_t*)0xb9eac30525931914 = t955;

    // 0x9d67787219678521: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t956;
    *(uint8_t*)0xb9eac30525931914 = t956;

    // 0x9d67787219678523: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t957;
    *(uint8_t*)0xb9eac30525931914 = t957;

    // 0x9d67787219678525: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t958;
    *(uint8_t*)0xb9eac30525931914 = t958;

    // 0x9d67787219678527: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t959;
    *(uint8_t*)0xb9eac30525931914 = t959;

    // 0x9d67787219678529: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t960;
    *(uint8_t*)0xb9eac30525931914 = t960;

    // 0x9d6778721967852b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t961;
    *(uint8_t*)0xb9eac30525931914 = t961;

    // 0x9d6778721967852d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t962;
    *(uint8_t*)0xb9eac30525931914 = t962;

    // 0x9d6778721967852f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t963;
    *(uint8_t*)0xb9eac30525931914 = t963;

    // 0x9d67787219678531: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t964;
    *(uint8_t*)0xb9eac30525931914 = t964;

    // 0x9d67787219678533: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t965;
    *(uint8_t*)0xb9eac30525931914 = t965;

    // 0x9d67787219678535: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t966;
    *(uint8_t*)0xb9eac30525931914 = t966;

    // 0x9d67787219678537: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t967;
    *(uint8_t*)0xb9eac30525931914 = t967;

    // 0x9d67787219678539: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t968;
    *(uint8_t*)0xb9eac30525931914 = t968;

    // 0x9d6778721967853b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t969;
    *(uint8_t*)0xb9eac30525931914 = t969;

    // 0x9d6778721967853d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t970;
    *(uint8_t*)0xb9eac30525931914 = t970;

    // 0x9d6778721967853f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t971;
    *(uint8_t*)0xb9eac30525931914 = t971;

    // 0x9d67787219678541: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t972;
    *(uint8_t*)0xb9eac30525931914 = t972;

    // 0x9d67787219678543: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t973;
    *(uint8_t*)0xb9eac30525931914 = t973;

    // 0x9d67787219678545: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t974;
    *(uint8_t*)0xb9eac30525931914 = t974;

    // 0x9d67787219678547: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t975;
    *(uint8_t*)0xb9eac30525931914 = t975;

    // 0x9d67787219678549: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t976;
    *(uint8_t*)0xb9eac30525931914 = t976;

    // 0x9d6778721967854b: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t977;
    *(uint8_t*)0xb9eac30525931914 = t977;

    // 0x9d6778721967854d: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t978;
    *(uint8_t*)0xb9eac30525931914 = t978;

    // 0x9d6778721967854f: add byte ptr [rax], al
    *(uint8_t*)0xb9eac30525931914 = t979;
    *(uint8_t*)0xb9eac30525931914 = t979;
```
