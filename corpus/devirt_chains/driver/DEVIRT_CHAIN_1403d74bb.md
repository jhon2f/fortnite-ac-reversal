# Devirtualized pseudocode — chain driver_1403d74bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d74bb` |
| seed | `0xf458f2d2b26e29df` |
| insns_emulated | `4000` |
| expected_insns | `1189` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeeaac18776152aa4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1136 |
| raw mem_writes | 6859 |
| stmts after lifting | 7995 |
| constant-only writes before fold | 6602 |
| constant-only writes after fold  | 6602 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 5994 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0xd3ab0edbe334e108
   rcx = 0x7eeeef83b4868d96
   rdx = 0xeeaac18776151560
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xeeaac18776152aa6
```

## CSE common sub-expressions

```
    t1 = (v3005 ^ v3003)
    t2 = (v3007 * v3003)
    t3 = (v3018 >> 0x3c)
    t4 = (v3027 >> 0x20)
    t5 = (v3029 >> (zext<64>(extract<7:0>(v3020)) & 0x3f))
    t6 = (v3036 ^ v3014)
    t7 = (v3052 ^ v3050)
    t8 = (v3054 * v3050)
    t9 = (v3065 >> 0x3c)
   t10 = (v3074 >> 0x20)
   t11 = (v3076 >> (zext<64>(extract<7:0>(v3067)) & 0x3f))
   t12 = (v3043 * v3003)
   t13 = (v3083 ^ v3061)
   t14 = (v3094 * v3050)
   t15 = (v3101 ^ v3090)
   t16 = (v3112 ^ v3105)
   t17 = concat(0x0, ((v3126 == 0) ? 0x1 : 0x0))
   t18 = (v3143 ^ v3141)
   t19 = (v3145 * v3141)
   t20 = (v3156 >> 0x3c)
   t21 = (v3165 >> 0x20)
   t22 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t23 = (v3174 ^ v3152)
   t24 = (v3181 * v3141)
   t25 = (v3188 ^ v3090)
   t26 = (v3210 ^ v3192)
   t27 = concat(0x0, ((v3224 == 0) ? 0x1 : 0x0))
   t28 = (v3252 ^ v3250)
   t29 = (v3254 * v3250)
   t30 = (v3265 >> 0x3c)
   t31 = (v3274 >> 0x20)
   t32 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t33 = (v3283 ^ v3261)
   t34 = (v3290 * v3250)
   t35 = (v3297 ^ v3090)
   t36 = (v3308 ^ v3301)
   t37 = concat(0x0, ((v3322 == 0) ? 0x1 : 0x0))
   t38 = (v3352 ^ v3348)
   t39 = (v3354 * v3348)
   t40 = (v3365 >> 0x3c)
   t41 = (v3374 >> 0x20)
   t42 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t43 = (v3383 ^ v3361)
   t44 = (v3390 * v3348)
   t45 = (v3416 ^ v3401)
   t46 = (v3418 * v3401)
   t47 = (v3429 >> 0x3c)
   t48 = (v3438 >> 0x20)
   t49 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t50 = (v3447 ^ v3425)
   t51 = (v3454 * v3401)
   t52 = (v3461 ^ v3397)
   t53 = (v3474 ^ v3472)
   t54 = (v3487 * v3472)
   t55 = (v3498 >> 0x3c)
   t56 = (v3507 >> 0x20)
   t57 = (v3509 >> (zext<64>(extract<7:0>(v3500)) & 0x3f))
   t58 = (v3523 ^ v3465)
   t59 = (v3516 ^ v3494)
   t60 = (v3532 * v3472)
   t61 = (v3539 ^ v3397)
   t62 = (v3550 ^ v3543)
   t63 = (v3552 | v3525)
   t64 = (v3579 ^ v3577)
   t65 = (v3581 * v3577)
   t66 = (v3592 >> 0x3c)
   t67 = (v3601 >> 0x20)
   t68 = (v3603 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t69 = (v3610 ^ v3588)
   t70 = (v3617 * v3577)
   t71 = (v3624 ^ v3397)
   t72 = (v3635 ^ v3628)
   t73 = concat(0x0, ((v3649 == 1) ? 0x1 : 0x0))
   t74 = (v3668 ^ v3666)
   t75 = (v3670 * v3666)
   t76 = (v3681 >> 0x3c)
   t77 = (v3690 >> 0x20)
   t78 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t79 = (v3699 ^ v3677)
   t80 = (v3715 ^ v3713)
   t81 = (v3717 * v3713)
   t82 = (v3728 >> 0x3c)
   t83 = (v3737 >> 0x20)
   t84 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t85 = (v3706 * v3666)
   t86 = (v3746 ^ v3724)
   t87 = (v3757 * v3713)
   t88 = (v3753 ^ v3764)
   t89 = (v3777 ^ v3775)
   t90 = (v3790 * v3775)
   t91 = (v3801 >> 0x3c)
   t92 = (v3810 >> 0x20)
   t93 = (v3812 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
   t94 = (v3826 ^ v3768)
   t95 = (v3819 ^ v3797)
   t96 = (v3835 * v3775)
   t97 = (v3842 ^ v3764)
   t98 = (v3864 ^ v3846)
   t99 = (v3866 | v3828)
  t100 = concat(extract<63:8>(v3884), ((v3889 == 1) ? 0x1 : 0x0))
  t101 = (v3664 ^ v3893)
  t102 = (v3895 * v3893)
  t103 = (v3906 >> 0x3c)
  t104 = (v3915 >> 0x20)
  t105 = (v3917 >> (zext<64>(extract<7:0>(v3908)) & 0x3f))
  t106 = (v3924 ^ v3902)
  t107 = (v3931 * v3893)
  t108 = concat(extract<63:8>(v3884), 0x0)
  t109 = (v3938 ^ v3764)
  t110 = concat(0x0, ((v3964 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4039)
  t113 = (v3139 | v3335)
  t114 = (v4047 | v3237)
  t115 = (v4054 | v4040)
  t116 = (v4068 | v2952)
  t117 = (v4082 * v4075)
  t118 = (v4088 + v4084)
  t119 = (v4090 * v2051)
  t120 = (v4822 - v4820)
  t121 = (v4824 - v4780)
  t122 = (v4851 + v4843)
  t123 = (v4895 - v4820)
  t124 = (v4897 - v4780)
  t125 = (v4921 + v4913)
  t126 = (v4780 + v4820)
  t127 = (v5267 - v5260)
  t128 = (v5277 + v5269)
  t129 = concat(extract<63:8>(v5269), 0x1)
  t130 = (v5306 ^ v5302)
  t131 = (v5308 * v5302)
  t132 = (v5319 >> 0x3c)
  t133 = (v5328 >> 0x20)
  t134 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t135 = (v5260 + v4212)
  t136 = (v5344 + v5298)
  t137 = (v5337 ^ v5315)
  t138 = (v5371 * v5302)
  t139 = (v5384 ^ v5382)
  t140 = (v5388 * v5382)
  t141 = (v5399 >> 0x3c)
  t142 = (v5408 >> 0x20)
  t143 = (v5410 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
  t144 = (v5304 ^ v5424)
  t145 = (v5426 * v5424)
  t146 = (v5437 >> 0x3c)
  t147 = (v5446 >> 0x20)
  t148 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
  t149 = (v5417 ^ v5395)
  t150 = (v5462 * v5382)
  t151 = (v5455 ^ v5433)
  t152 = (v5473 * v5424)
  t153 = (v5480 ^ v5469)
  t154 = (v5491 ^ v5484)
  t155 = (v5502 ^ v5500)
  t156 = (v5504 * v5500)
  t157 = (v5515 >> 0x3c)
  t158 = (v5524 >> 0x20)
  t159 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t160 = (v5533 ^ v5511)
  t161 = (v5540 * v5500)
  t162 = (v5547 ^ v5469)
  t163 = (v5558 ^ v5551)
  t164 = (v5378 ^ v5469)
  t165 = (v5599 + v5581)
  t166 = (v5560 | v5493)
  t167 = concat(0x0, ((v5621 == 1) ? 0x1 : 0x0))
  t168 = (v5386 ^ v5625)
  t169 = (v5627 * v5625)
  t170 = (v5638 >> 0x3c)
  t171 = (v5647 >> 0x20)
  t172 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t173 = (v5656 ^ v5634)
  t174 = (v5663 * v5625)
  t175 = (v5670 ^ v5469)
  t176 = concat(0x0, ((v5696 == 1) ? 0x1 : 0x0))
  t177 = (v5706 ^ v5702)
  t178 = (v5708 * v5702)
  t179 = (v5719 >> 0x3c)
  t180 = (v5728 >> 0x20)
  t181 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
  t182 = zext<?>(v5757)
  t183 = (v5737 ^ v5715)
  t184 = (v5776 * v5702)
  t185 = (v5789 ^ v5787)
  t186 = (v5791 * v5787)
  t187 = (v5802 >> 0x3c)
  t188 = (v5811 >> 0x20)
  t189 = (v5813 >> (zext<64>(extract<7:0>(v5804)) & 0x3f))
  t190 = (v5820 ^ v5798)
  t191 = (v5827 * v5787)
  t192 = (v5834 ^ v5783)
  t193 = (v5847 ^ v5845)
  t194 = (v5849 * v5845)
  t195 = (v5860 >> 0x3c)
  t196 = (v5869 >> 0x20)
  t197 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
  t198 = (v5885 ^ v5838)
  t199 = (v5878 ^ v5856)
  t200 = (v5907 * v5845)
  t201 = (v5914 ^ v5783)
  t202 = (v5927 ^ v5925)
  t203 = (v5929 * v5925)
  t204 = (v5940 >> 0x3c)
  t205 = (v5949 >> 0x20)
  t206 = (v5951 >> (zext<64>(extract<7:0>(v5942)) & 0x3f))
  t207 = (v5965 ^ v5918)
  t208 = (v5958 ^ v5936)
  t209 = (v5985 * v5925)
  t210 = (v5992 ^ v5783)
  t211 = (v6003 ^ v5996)
  t212 = (v5601 * v5758)
  t213 = (v6057 - v6025)
  t214 = (v6084 | v5894)
  t215 = (v6086 | v6012)
  t216 = concat(0x0, ((v6105 == 1) ? 0x1 : 0x0))
  t217 = (v5704 ^ v6111)
  t218 = (v6113 * v6111)
  t219 = (v6124 >> 0x3c)
  t220 = (v6133 >> 0x20)
  t221 = (v6135 >> (zext<64>(extract<7:0>(v6126)) & 0x3f))
  t222 = (v6142 ^ v6120)
  t223 = (v6171 * v6111)
  t224 = (v6178 ^ v5783)
  t225 = (v6182 - v6189)
  t226 = (v6205 + v6197)
  t227 = (v6249 - v6232)
  t228 = concat(extract<63:8>(v6265), ((v6281 == 0) ? 0x1 : 0x0))
  t229 = (v6285 | v3121)
  t230 = (v6287 | v3317)
  t231 = concat(extract<63:8>(v5783), ((v6299 == 1) ? 0x1 : 0x0))
  t232 = concat(extract<63:8>(v5783), (((v6299 == 1) ? 0x1 : 0x0) & ((v6281 == 0) ? 0x1 : 0x0)))
  t233 = zext<?>(v6311)
  t234 = (v6327 ^ v6323)
  t235 = (v6329 * v6323)
  t236 = (v6340 >> 0x3c)
  t237 = (v6349 >> 0x20)
  t238 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
  t239 = (v6358 ^ v6336)
  t240 = (v6365 * v6323)
  t241 = (v6372 ^ v3090)
  t242 = (v6394 - v6232)
  t243 = (v6412 + v6404)
  t244 = (v6424 ^ v6422)
  t245 = (v6426 * v6422)
  t246 = (v6437 >> 0x3c)
  t247 = (v6446 >> 0x20)
  t248 = (v6448 >> (zext<64>(extract<7:0>(v6439)) & 0x3f))
  t249 = (v6455 ^ v6433)
  t250 = (v6462 * v6422)
  t251 = (v6469 ^ v3764)
  t252 = (v6505 - v6232)
  t253 = (v6531 - v6497)
  t254 = (v6533 + 0x6861f)
  t255 = (v6563 + v6555)
  t256 = (v6497 + v4117)
  t257 = (v6589 + v6581)
  t258 = (v6626 - v6628)
  t259 = (v6688 * v6624)
  t260 = (v6690 - v6680)
  t261 = (v6717 * v6624)
  t262 = (v6719 - v6680)
  t263 = (v6832 * v6812)
  t264 = (v6624 ^ v6969)
  t265 = (v6973 * v6969)
  t266 = (v6984 >> 0x3c)
  t267 = (v6993 >> 0x20)
  t268 = (v6995 >> (zext<64>(extract<7:0>(v6986)) & 0x3f))
  t269 = (v7002 ^ v6980)
  t270 = (v6971 ^ v7016)
  t271 = (v7018 * v7016)
  t272 = (v7029 >> 0x3c)
  t273 = (v7038 >> 0x20)
  t274 = (v7040 >> (zext<64>(extract<7:0>(v7031)) & 0x3f))
  t275 = (v7009 * v6969)
  t276 = (v7047 ^ v7025)
  t277 = (v7058 * v7016)
  t278 = (v7065 ^ v7054)
  t279 = (v7076 ^ v7069)
  t280 = (v7085 + v7078)
  t281 = zext<?>(v7101)
  t282 = zext<?>(v7104)
  t283 = zext<?>(v7112)
  t284 = zext<?>(v7115)
  t285 = (v7145 >> 0x15)
  t286 = zext<?>(v7154)
  t287 = zext<?>(v7157)
  t288 = concat(0x0, (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v7182)
  t290 = zext<?>(v7185)
  t291 = (v7186 << 0x15)
  t292 = (v7116 | v7196)
  t293 = zext<?>(v7210)
  t294 = (v7238 >> 0x2a)
  t295 = zext<?>(v7247)
  t296 = zext<?>(v7250)
  t297 = concat(0x0, (((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0))
  t298 = concat(0x0, ((v7287 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v7291)
  t300 = zext<?>(v7294)
  t301 = zext<?>(v7302)
  t302 = zext<?>(v7310)
  t303 = zext<?>(v7319)
  t304 = (v7320 << 0x2a)
  t305 = (v7203 & v7337)
  t306 = (v7339 | v7330)
  t307 = zext<?>(v7353)
  t308 = (v7087 >> 0x3f)
  t309 = zext<?>(v7390)
  t310 = concat(0x3b4ebe3dacd5f9, (((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0))
  t311 = concat(0x0, (((v7287 == 1) ? 0x1 : 0x0) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))
  t312 = concat(0x0, ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) | (((v7287 == 1) ? 0x1 : 0x0) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0))))
  t313 = concat(extract<63:8>(v7311), ((v7433 == 1) ? 0x1 : 0x0))
  t314 = concat(extract<63:8>(v7311), (((v7433 == 1) ? 0x1 : 0x0) & ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) | (((v7287 == 1) ? 0x1 : 0x0) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))))
  t315 = concat(extract<63:8>(v7311), ((((v7433 == 1) ? 0x1 : 0x0) & ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) | (((v7287 == 1) ? 0x1 : 0x0) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))) | (((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0)))
  t316 = concat(extract<63:8>(v7311), (((((v7433 == 1) ? 0x1 : 0x0) & ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) | (((v7287 == 1) ? 0x1 : 0x0) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))) | (((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7383)))
  t317 = zext<?>(v7459)
  t318 = (v7460 << 0x3f)
  t319 = ((extract<0:0>((v7346 >> 0x3f)) == 0) ? v7346 : (v7346 & (v7346 - 0x8000000000000000)))
  t320 = (v7470 | v7462)
  t321 = (v7479 * v7472)
  t322 = (v7481 - v7485)
  t323 = (v7541 | v5887)
  t324 = concat(extract<63:8>(v7311), 0x1)
  t325 = (v7543 | v5967)
  t326 = concat(extract<63:8>(v7573), ((v7578 == 0) ? 0x1 : 0x0))
  t327 = concat(extract<63:8>(v7573), (((v7578 == 0) ? 0x1 : 0x0) | 0x1))
  t328 = concat(extract<63:8>(v7573), ((((v7578 == 0) ? 0x1 : 0x0) | 0x1) & 0xf9))
  t329 = zext<?>(v7608)
  t330 = (v7639 - v7643)
  t331 = (v7653 + v7645)
  t332 = (v7663 ^ v7069)
  t333 = (v7672 + v7665)
  t334 = zext<?>(v7705)
  t335 = zext<?>(v7708)
  t336 = zext<?>(v7716)
  t337 = zext<?>(v7719)
  t338 = (v7727 >> 0x15)
  t339 = zext<?>(v7736)
  t340 = zext<?>(v7739)
  t341 = concat(0x0, (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v7766)
  t343 = zext<?>(v7775)
  t344 = (v7776 << 0x15)
  t345 = (v7720 | v7788)
  t346 = zext<?>(v7802)
  t347 = (v7810 >> 0x2a)
  t348 = zext<?>(v7819)
  t349 = zext<?>(v7822)
  t350 = concat(0x0, (((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0))
  t351 = concat(0x0, ((v7859 == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v7863)
  t353 = zext<?>(v7866)
  t354 = zext<?>(v7874)
  t355 = zext<?>(v7882)
  t356 = (v7795 & v7891)
  t357 = zext<?>(v7900)
  t358 = zext<?>(v7909)
  t359 = (v7901 << 0x2a)
  t360 = (v7893 | v7917)
  t361 = (v7674 >> 0x3f)
  t362 = zext<?>(v7938)
  t363 = concat(extract<63:8>(v8019), (((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0))
  t364 = concat(0x0, (((v7859 == 1) ? 0x1 : 0x0) & (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))
  t365 = concat(0x0, ((((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0) | (((v7859 == 1) ? 0x1 : 0x0) & (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0))))
  t366 = concat(0x0, ((v8064 == 1) ? 0x1 : 0x0))
  t367 = concat(0x0, (((v8064 == 1) ? 0x1 : 0x0) & ((((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0) | (((v7859 == 1) ? 0x1 : 0x0) & (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))))
  t368 = concat(0x0, ((((v8064 == 1) ? 0x1 : 0x0) & ((((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0) | (((v7859 == 1) ? 0x1 : 0x0) & (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))) | (((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0)))
  t369 = concat(0x0, (((((v8064 == 1) ? 0x1 : 0x0) & ((((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0) | (((v7859 == 1) ? 0x1 : 0x0) & (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))) | (((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7931)))
  t370 = zext<?>(v8090)
  t371 = (v8091 << 0x3f)
  t372 = ((extract<0:0>((v7924 >> 0x3f)) == 0) ? v7924 : (v7924 & (v7924 - 0x8000000000000000)))
  t373 = (v8101 | v8093)
  t374 = (v8110 * v8103)
  t375 = (v8112 - v8116)
  t376 = (v8181 ^ v7069)
  t377 = (v8190 * v8183)
  t378 = (v8232 + v8224)
  t379 = (v8303 * v8305)
  t380 = (v8305 - v8311)
  t381 = (v8307 - v8311)
  t382 = (v8413 - v8415)
  t383 = -(v8439)
  t384 = (v8449 - v8431)
  t385 = (v8465 - v8467)
  t386 = (v8485 + v8477)
  t387 = (v8509 + v8501)
  t388 = (v8519 - v8431)
  t389 = (v8559 + v8557)
  t390 = (v8431 + v8467)
  t391 = (v8593 + v8585)
  t392 = (v8654 + v6376)
  t393 = (v8681 * v8685)
  t394 = (v8691 + v8687)
  t395 = (v8713 + v8705)
  t396 = (v8735 + v8727)
  t397 = (v8757 + v8749)
  t398 = (v8683 * v8771)
  t399 = (v8771 + v8777)
  t400 = (v8807 + v8805)
  t401 = (v8773 + v4171)
  t402 = (v8877 + v8869)
  t403 = (v8879 + v6605)
  t404 = concat(extract<63:8>(v8973), 0x0)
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
  t489 = extract<63:56>(v3121)
  t490 = extract<55:48>(v3121)
  t491 = extract<47:40>(v3121)
  t492 = extract<39:32>(v3121)
  t493 = extract<31:24>(v3121)
  t494 = extract<23:16>(v3121)
  t495 = extract<15:8>(v3121)
  t496 = extract<63:56>(v3090)
  t497 = extract<55:48>(v3090)
  t498 = extract<47:40>(v3090)
  t499 = extract<39:32>(v3090)
  t500 = extract<31:24>(v3090)
  t501 = extract<23:16>(v3090)
  t502 = extract<15:8>(v3090)
  t503 = extract<63:56>(v3219)
  t504 = extract<55:48>(v3219)
  t505 = extract<47:40>(v3219)
  t506 = extract<39:32>(v3219)
  t507 = extract<31:24>(v3219)
  t508 = extract<23:16>(v3219)
  t509 = extract<15:8>(v3219)
  t510 = extract<63:56>(v3317)
  t511 = extract<55:48>(v3317)
  t512 = extract<47:40>(v3317)
  t513 = extract<39:32>(v3317)
  t514 = extract<31:24>(v3317)
  t515 = extract<23:16>(v3317)
  t516 = extract<15:8>(v3317)
  t517 = extract<63:56>(v3350)
  t518 = extract<55:48>(v3350)
  t519 = extract<47:40>(v3350)
  t520 = extract<39:32>(v3350)
  t521 = extract<31:24>(v3350)
  t522 = extract<23:16>(v3350)
  t523 = extract<15:8>(v3350)
  t524 = extract<63:56>(v3559)
  t525 = extract<55:48>(v3559)
  t526 = extract<47:40>(v3559)
  t527 = extract<39:32>(v3559)
  t528 = extract<31:24>(v3559)
  t529 = extract<23:16>(v3559)
  t530 = extract<15:8>(v3559)
  t531 = extract<63:56>(v3644)
  t532 = extract<55:48>(v3644)
  t533 = extract<47:40>(v3644)
  t534 = extract<39:32>(v3644)
  t535 = extract<31:24>(v3644)
  t536 = extract<23:16>(v3644)
  t537 = extract<15:8>(v3644)
  t538 = extract<63:56>(v3664)
  t539 = extract<55:48>(v3664)
  t540 = extract<47:40>(v3664)
  t541 = extract<39:32>(v3664)
  t542 = extract<31:24>(v3664)
  t543 = extract<23:16>(v3664)
  t544 = extract<15:8>(v3664)
  t545 = extract<63:56>(v3764)
  t546 = extract<55:48>(v3764)
  t547 = extract<47:40>(v3764)
  t548 = extract<39:32>(v3764)
  t549 = extract<31:24>(v3764)
  t550 = extract<23:16>(v3764)
  t551 = extract<15:8>(v3764)
  t552 = (v3949 - v3956)
  t553 = (extract<31:0>(v3662) & extract<31:0>(v4037))
  t554 = extract<63:56>(v4102)
  t555 = extract<55:48>(v4102)
  t556 = extract<47:40>(v4102)
  t557 = extract<39:32>(v4102)
  t558 = extract<31:24>(v4102)
  t559 = extract<23:16>(v4102)
  t560 = extract<15:8>(v4102)
  t561 = extract<63:56>(v4130)
  t562 = extract<55:48>(v4130)
  t563 = extract<47:40>(v4130)
  t564 = extract<39:32>(v4130)
  t565 = extract<31:24>(v4130)
  t566 = extract<23:16>(v4130)
  t567 = extract<15:8>(v4130)
  t568 = extract<63:56>(v4145)
  t569 = extract<55:48>(v4145)
  t570 = extract<47:40>(v4145)
  t571 = extract<39:32>(v4145)
  t572 = extract<31:24>(v4145)
  t573 = extract<23:16>(v4145)
  t574 = extract<15:8>(v4145)
  t575 = extract<63:56>(v4158)
  t576 = extract<55:48>(v4158)
  t577 = extract<47:40>(v4158)
  t578 = extract<39:32>(v4158)
  t579 = extract<31:24>(v4158)
  t580 = extract<23:16>(v4158)
  t581 = extract<15:8>(v4158)
  t582 = extract<63:56>(v4199)
  t583 = extract<55:48>(v4199)
  t584 = extract<47:40>(v4199)
  t585 = extract<39:32>(v4199)
  t586 = extract<31:24>(v4199)
  t587 = extract<23:16>(v4199)
  t588 = extract<15:8>(v4199)
  t589 = extract<63:56>(v4212)
  t590 = extract<55:48>(v4212)
  t591 = extract<47:40>(v4212)
  t592 = extract<39:32>(v4212)
  t593 = extract<31:24>(v4212)
  t594 = extract<23:16>(v4212)
  t595 = extract<15:8>(v4212)
  t596 = extract<63:56>(v4227)
  t597 = extract<55:48>(v4227)
  t598 = extract<47:40>(v4227)
  t599 = extract<39:32>(v4227)
  t600 = extract<31:24>(v4227)
  t601 = extract<23:16>(v4227)
  t602 = extract<15:8>(v4227)
  t603 = extract<63:56>(v4197)
  t604 = extract<55:48>(v4197)
  t605 = extract<47:40>(v4197)
  t606 = extract<39:32>(v4197)
  t607 = extract<31:24>(v4197)
  t608 = extract<23:16>(v4197)
  t609 = extract<15:8>(v4197)
  t610 = extract<63:56>(v4633)
  t611 = extract<55:48>(v4633)
  t612 = extract<47:40>(v4633)
  t613 = extract<39:32>(v4633)
  t614 = extract<31:24>(v4633)
  t615 = extract<23:16>(v4633)
  t616 = extract<15:8>(v4633)
  t617 = extract<63:56>(v4225)
  t618 = extract<55:48>(v4225)
  t619 = extract<47:40>(v4225)
  t620 = extract<39:32>(v4225)
  t621 = extract<31:24>(v4225)
  t622 = extract<23:16>(v4225)
  t623 = extract<15:8>(v4225)
  t624 = extract<63:56>(v4824)
  t625 = extract<55:48>(v4824)
  t626 = extract<47:40>(v4824)
  t627 = extract<39:32>(v4824)
  t628 = extract<31:24>(v4824)
  t629 = extract<23:16>(v4824)
  t630 = extract<15:8>(v4824)
  t631 = extract<63:56>(v5352)
  t632 = extract<55:48>(v5352)
  t633 = extract<47:40>(v5352)
  t634 = extract<39:32>(v5352)
  t635 = extract<31:24>(v5352)
  t636 = extract<23:16>(v5352)
  t637 = extract<15:8>(v5352)
  t638 = extract<63:56>(v5581)
  t639 = extract<55:48>(v5581)
  t640 = extract<47:40>(v5581)
  t641 = extract<39:32>(v5581)
  t642 = extract<31:24>(v5581)
  t643 = extract<23:16>(v5581)
  t644 = extract<15:8>(v5581)
  t645 = (v5674 - v5681)
  t646 = (extract<31:0>(v5700) & extract<31:0>(v5623))
  t647 = extract<63:56>(v5758)
  t648 = extract<55:48>(v5758)
  t649 = extract<47:40>(v5758)
  t650 = extract<39:32>(v5758)
  t651 = extract<31:24>(v5757)
  t652 = extract<23:16>(v5757)
  t653 = extract<15:8>(v5757)
  t654 = extract<63:56>(v5887)
  t655 = extract<55:48>(v5887)
  t656 = extract<47:40>(v5887)
  t657 = extract<39:32>(v5887)
  t658 = extract<31:24>(v5887)
  t659 = extract<23:16>(v5887)
  t660 = extract<15:8>(v5887)
  t661 = extract<63:56>(v5967)
  t662 = extract<55:48>(v5967)
  t663 = extract<47:40>(v5967)
  t664 = extract<39:32>(v5967)
  t665 = extract<31:24>(v5967)
  t666 = extract<23:16>(v5967)
  t667 = extract<15:8>(v5967)
  t668 = extract<63:56>(v6005)
  t669 = extract<55:48>(v6005)
  t670 = extract<47:40>(v6005)
  t671 = extract<39:32>(v6005)
  t672 = extract<31:24>(v6005)
  t673 = extract<23:16>(v6005)
  t674 = extract<15:8>(v6005)
  t675 = extract<63:56>((v3644 | v6265))
  t676 = extract<55:48>((v3644 | v6265))
  t677 = extract<47:40>((v3644 | v6265))
  t678 = extract<39:32>((v3644 | v6265))
  t679 = extract<31:24>((v3644 | v6265))
  t680 = extract<23:16>((v3644 | v6265))
  t681 = extract<15:8>((v3644 | v6265))
  t682 = (v3644 | v6265)
  t683 = (((v6299 == 1) ? 0x1 : 0x0) & ((v6281 == 0) ? 0x1 : 0x0))
  t684 = zext<?>(v6310)
  t685 = extract<63:56>(v6376)
  t686 = extract<55:48>(v6376)
  t687 = extract<47:40>(v6376)
  t688 = extract<39:32>(v6376)
  t689 = extract<31:24>(v6376)
  t690 = extract<23:16>(v6376)
  t691 = extract<15:8>(v6376)
  t692 = extract<63:56>(v6473)
  t693 = extract<55:48>(v6473)
  t694 = extract<47:40>(v6473)
  t695 = extract<39:32>(v6473)
  t696 = extract<31:24>(v6473)
  t697 = extract<23:16>(v6473)
  t698 = extract<15:8>(v6473)
  t699 = extract<63:56>(v6605)
  t700 = extract<55:48>(v6605)
  t701 = extract<47:40>(v6605)
  t702 = extract<39:32>(v6605)
  t703 = extract<31:24>(v6605)
  t704 = extract<23:16>(v6605)
  t705 = extract<15:8>(v6605)
  t706 = extract<63:56>(v6791)
  t707 = extract<55:48>(v6791)
  t708 = extract<47:40>(v6791)
  t709 = extract<39:32>(v6791)
  t710 = extract<31:24>(v6791)
  t711 = extract<23:16>(v6791)
  t712 = extract<15:8>(v6791)
  t713 = extract<63:56>(v6876)
  t714 = extract<55:48>(v6876)
  t715 = extract<47:40>(v6876)
  t716 = extract<39:32>(v6876)
  t717 = extract<31:24>(v6876)
  t718 = extract<23:16>(v6876)
  t719 = extract<15:8>(v6876)
  t720 = extract<63:56>(v6936)
  t721 = extract<55:48>(v6936)
  t722 = extract<47:40>(v6936)
  t723 = extract<39:32>(v6936)
  t724 = extract<31:24>(v6936)
  t725 = extract<23:16>(v6936)
  t726 = extract<15:8>(v6936)
  t727 = extract<31:0>(v7087)
  t728 = (v7101 & 0x1fffff)
  t729 = extract<31:0>((v7087 + v6953))
  t730 = (v7112 & 0x1fffff)
  t731 = extract<31:0>(v7147)
  t732 = (v7154 & 0x1fffff)
  t733 = (v7104 - v7115)
  t734 = extract<31:0>((v7180 + v7127))
  t735 = (extract<31:0>(v7147) + v7182)
  t736 = (v7185 & 0x1fffff)
  t737 = extract<31:0>(v7240)
  t738 = (v7247 & 0x1fffff)
  t739 = (v7157 - v7210)
  t740 = (v7182 & 0x1fffff)
  t741 = extract<31:0>(v7289)
  t742 = (v7291 & extract<31:0>(v7180))
  t743 = (v7294 | extract<31:0>(v7273))
  t744 = (v7302 + 0x1f)
  t745 = (extract<31:0>(v7240) + v7310)
  t746 = (v7319 & 0x1fffff)
  t747 = extract<31:0>(v7383)
  t748 = (v7250 - v7353)
  t749 = (v7310 & 0x1fffff)
  t750 = (((((v7433 == 1) ? 0x1 : 0x0) & ((((~(v7267) & ~(v7271)) == 1) ? 0x1 : 0x0) | (((v7287 == 1) ? 0x1 : 0x0) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))) | (((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7383))
  t751 = zext<?>(v7458)
  t752 = ((((v7578 == 0) ? 0x1 : 0x0) | 0x1) & 0xf9)
  t753 = zext<?>(v7607)
  t754 = extract<63:56>(v7686)
  t755 = extract<55:48>(v7686)
  t756 = extract<47:40>(v7686)
  t757 = extract<39:32>(v7686)
  t758 = extract<31:24>(v7686)
  t759 = extract<23:16>(v7686)
  t760 = extract<15:8>(v7686)
  t761 = extract<31:0>(v7674)
  t762 = (v7705 & 0x1fffff)
  t763 = extract<31:0>((v7674 + v7487))
  t764 = (v7716 & 0x1fffff)
  t765 = extract<31:0>(v7729)
  t766 = (v7736 & 0x1fffff)
  t767 = (v7708 - v7719)
  t768 = (0x3fff800 + extract<31:0>(v7762))
  t769 = (extract<31:0>(v7729) + v7766)
  t770 = (v7775 & 0x1fffff)
  t771 = extract<31:0>(v7812)
  t772 = (v7819 & 0x1fffff)
  t773 = (v7739 - v7802)
  t774 = (v7766 & 0x1fffff)
  t775 = extract<31:0>(v7861)
  t776 = (v7863 & extract<31:0>(v7762))
  t777 = (v7866 | extract<31:0>(v7845))
  t778 = (v7874 + 0x1f)
  t779 = (extract<31:0>(v7812) + v7882)
  t780 = (0x1fffff & v7900)
  t781 = extract<31:0>(v7931)
  t782 = (v7822 - v7909)
  t783 = extract<63:56>(v7956)
  t784 = extract<55:48>(v7956)
  t785 = extract<47:40>(v7956)
  t786 = extract<39:32>(v7956)
  t787 = extract<31:24>(v7956)
  t788 = extract<23:16>(v7956)
  t789 = extract<15:8>(v7956)
  t790 = extract<63:56>(v7969)
  t791 = extract<55:48>(v7969)
  t792 = extract<47:40>(v7969)
  t793 = extract<39:32>(v7969)
  t794 = extract<31:24>(v7969)
  t795 = extract<23:16>(v7969)
  t796 = extract<15:8>(v7969)
  t797 = extract<63:56>(v7982)
  t798 = extract<55:48>(v7982)
  t799 = extract<47:40>(v7982)
  t800 = extract<39:32>(v7982)
  t801 = extract<31:24>(v7982)
  t802 = extract<23:16>(v7982)
  t803 = extract<15:8>(v7982)
  t804 = extract<63:56>(v7995)
  t805 = extract<55:48>(v7995)
  t806 = extract<47:40>(v7995)
  t807 = extract<39:32>(v7995)
  t808 = extract<31:24>(v7995)
  t809 = extract<23:16>(v7995)
  t810 = extract<15:8>(v7995)
  t811 = extract<63:56>(v8019)
  t812 = extract<55:48>(v8019)
  t813 = extract<47:40>(v8019)
  t814 = extract<39:32>(v8019)
  t815 = extract<31:24>(v8019)
  t816 = extract<23:16>(v8019)
  t817 = extract<15:8>(v8019)
  t818 = (v7882 & 0x1fffff)
  t819 = (((((v8064 == 1) ? 0x1 : 0x0) & ((((~(v7839) & ~(v7843)) == 1) ? 0x1 : 0x0) | (((v7859 == 1) ? 0x1 : 0x0) & (((~(v7756) & ~(v7760)) == 1) ? 0x1 : 0x0)))) | (((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7931))
  t820 = zext<?>(v8089)
  t821 = extract<63:56>(v8162)
  t822 = extract<55:48>(v8162)
  t823 = extract<47:40>(v8162)
  t824 = extract<39:32>(v8162)
  t825 = extract<31:24>(v8162)
  t826 = extract<23:16>(v8162)
  t827 = extract<15:8>(v8162)
  t828 = extract<63:56>(v8607)
  t829 = extract<55:48>(v8607)
  t830 = extract<47:40>(v8607)
  t831 = extract<39:32>(v8607)
  t832 = extract<31:24>(v8607)
  t833 = extract<23:16>(v8607)
  t834 = extract<15:8>(v8607)
  t835 = extract<63:56>(v8662)
  t836 = extract<55:48>(v8662)
  t837 = extract<47:40>(v8662)
  t838 = extract<39:32>(v8662)
  t839 = extract<31:24>(v8662)
  t840 = extract<23:16>(v8662)
  t841 = extract<15:8>(v8662)
  t842 = extract<63:56>(v8943)
  t843 = extract<55:48>(v8943)
  t844 = extract<47:40>(v8943)
  t845 = extract<39:32>(v8943)
  t846 = extract<31:24>(v8943)
  t847 = extract<23:16>(v8943)
  t848 = extract<15:8>(v8943)
  t849 = extract<63:56>(v8973)
  t850 = extract<55:48>(v8973)
  t851 = extract<47:40>(v8973)
  t852 = extract<39:32>(v8973)
  t853 = extract<31:24>(v8973)
  t854 = extract<23:16>(v8973)
  t855 = extract<15:8>(v8973)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007d6ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14171402b: mov rbp, rsp
    rbp = v2770;

    // 0x141714035: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14171403d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141714067: mov rax, rcx
    rax = v2807;

    // 0x1417140a0: mov rdi, rdx
    rdi = v2888;

    // 0x1417140a7: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1417140de: or r15, rdi
    r15 = v2952;

    // 0x1417140e1: imul rcx, r15
    rcx = v2849;

    // 0x1417140f9: mov r8, rdx
    r8 = v2903;

    // 0x1417140fc: xor r8, rdi
    r8 = t1;

    // 0x1417140ff: imul r8, rdi
    r8 = t2;

    // 0x141714103: mov rcx, r8
    rcx = v3014;

    // 0x141714106: shr rcx, 0x3c
    rcx = t3;

    // 0x14171410a: mov rax, r8
    rax = v3014;

    // 0x14171410d: shr rax, 0x20
    rax = t4;

    // 0x141714111: shr rax, cl
    rax = t5;

    // 0x141714114: xor rax, r8
    rax = t6;

    // 0x141714121: mov r9, rdx
    r9 = v2903;

    // 0x141714124: xor r9, r8
    r9 = t7;

    // 0x141714127: imul r9, r8
    r9 = t8;

    // 0x14171412b: mov rcx, r9
    rcx = v3061;

    // 0x14171412e: shr rcx, 0x3c
    rcx = t9;

    // 0x141714132: mov rbx, r9
    rbx = v3061;

    // 0x141714135: shr rbx, 0x20
    rbx = t10;

    // 0x141714139: shr rbx, cl
    rbx = t11;

    // 0x14171413c: imul rax, rdi
    rax = t12;

    // 0x141714140: xor rbx, r9
    rbx = t13;

    // 0x141714143: imul rbx, r8
    rbx = t14;

    // 0x141714147: xor rbx, rax
    rbx = t15;

    // 0x141714157: xor rcx, rbx
    rcx = t16;

    // 0x14171415e: setne r10b
    r10 = t17;

    // 0x14171416c: mov r9, rdx
    r9 = v2903;

    // 0x14171416f: xor r9, r8
    r9 = t18;

    // 0x141714172: imul r9, r8
    r9 = t19;

    // 0x141714176: mov rcx, r9
    rcx = v3152;

    // 0x141714179: shr rcx, 0x3c
    rcx = t20;

    // 0x14171417d: mov rbx, r9
    rbx = v3152;

    // 0x141714180: shr rbx, 0x20
    rbx = t21;

    // 0x141714184: shr rbx, cl
    rbx = t22;

    // 0x141714187: xor rbx, r9
    rbx = t23;

    // 0x14171418a: imul rbx, r8
    rbx = t24;

    // 0x14171418e: xor rbx, rax
    rbx = t25;

    // 0x1417141a4: xor rcx, rbx
    rcx = t26;

    // 0x1417141ae: setne sil
    rsi = t27;

    // 0x1417141c0: mov r9, rdx
    r9 = v2903;

    // 0x1417141c3: xor r9, r8
    r9 = t28;

    // 0x1417141c6: imul r9, r8
    r9 = t29;

    // 0x1417141ca: mov rcx, r9
    rcx = v3261;

    // 0x1417141cd: shr rcx, 0x3c
    rcx = t30;

    // 0x1417141d1: mov rbx, r9
    rbx = v3261;

    // 0x1417141d4: shr rbx, 0x20
    rbx = t31;

    // 0x1417141d8: shr rbx, cl
    rbx = t32;

    // 0x1417141db: xor rbx, r9
    rbx = t33;

    // 0x1417141de: imul rbx, r8
    rbx = t34;

    // 0x1417141e2: xor rbx, rax
    rbx = t35;

    // 0x1417141f1: xor rax, rbx
    rax = t36;

    // 0x1417141fb: setne cl
    rcx = t37;

    // 0x14171420c: mov rax, rdx
    rax = v2903;

    // 0x14171420f: mov r14, rdx
    r14 = v2903;

    // 0x141714212: xor r14, rbx
    r14 = t38;

    // 0x141714215: imul r14, rbx
    r14 = t39;

    // 0x141714219: mov rcx, r14
    rcx = v3361;

    // 0x14171421c: shr rcx, 0x3c
    rcx = t40;

    // 0x141714220: mov r8, r14
    r8 = v3361;

    // 0x141714223: shr r8, 0x20
    r8 = t41;

    // 0x141714227: shr r8, cl
    r8 = t42;

    // 0x14171422a: xor r8, r14
    r8 = t43;

    // 0x14171422d: imul r8, rbx
    r8 = t44;

    // 0x14171423b: mov rdx, r12
    rdx = v2673;

    // 0x141714245: mov r12, rax
    r12 = v3350;

    // 0x141714248: xor r12, r14
    r12 = t45;

    // 0x14171424b: imul r12, r14
    r12 = t46;

    // 0x14171424f: mov rcx, r12
    rcx = v3425;

    // 0x141714252: shr rcx, 0x3c
    rcx = t47;

    // 0x141714256: mov rbx, r12
    rbx = v3425;

    // 0x141714259: shr rbx, 0x20
    rbx = t48;

    // 0x14171425d: shr rbx, cl
    rbx = t49;

    // 0x141714260: xor rbx, r12
    rbx = t50;

    // 0x141714263: imul rbx, r14
    rbx = t51;

    // 0x141714267: xor rbx, r8
    rbx = t52;

    // 0x141714274: mov r12, rax
    r12 = v3350;

    // 0x14171427b: xor r12, r14
    r12 = t53;

    // 0x14171427e: imul r12, r14
    r12 = t54;

    // 0x141714282: mov rcx, r12
    rcx = v3494;

    // 0x141714285: shr rcx, 0x3c
    rcx = t55;

    // 0x141714289: mov r13, r12
    r13 = v3494;

    // 0x14171428c: shr r13, 0x20
    r13 = t56;

    // 0x141714290: shr r13, cl
    r13 = t57;

    // 0x14171429d: xor rcx, rbx
    rcx = t58;

    // 0x1417142a0: xor r13, r12
    r13 = t59;

    // 0x1417142a3: imul r13, r14
    r13 = t60;

    // 0x1417142a7: xor r13, r8
    r13 = t61;

    // 0x1417142b4: xor r9, r13
    r9 = t62;

    // 0x1417142b7: or r9, rcx
    r9 = t63;

    // 0x1417142cb: mov r14, rax
    r14 = v3350;

    // 0x1417142ce: xor r14, rbx
    r14 = t64;

    // 0x1417142d1: imul r14, rbx
    r14 = t65;

    // 0x1417142d5: mov rcx, r14
    rcx = v3588;

    // 0x1417142d8: shr rcx, 0x3c
    rcx = t66;

    // 0x1417142dc: mov r12, r14
    r12 = v3588;

    // 0x1417142df: shr r12, 0x20
    r12 = t67;

    // 0x1417142e3: shr r12, cl
    r12 = t68;

    // 0x1417142e6: xor r12, r14
    r12 = t69;

    // 0x1417142e9: imul r12, rbx
    r12 = t70;

    // 0x1417142ed: xor r12, r8
    r12 = t71;

    // 0x1417142fc: xor rax, r12
    rax = t72;

    // 0x141714303: sete bl
    rbx = t73;

    // 0x141714306: mov rdi, qword ptr [rdx + 0x158]
    rdi = v2059;

    // 0x141714317: mov r8, rdi
    r8 = v3664;

    // 0x14171431a: xor r8, r12
    r8 = t74;

    // 0x14171431d: imul r8, r12
    r8 = t75;

    // 0x141714321: mov rcx, r8
    rcx = v3677;

    // 0x141714324: shr rcx, 0x3c
    rcx = t76;

    // 0x141714328: mov r14, r8
    r14 = v3677;

    // 0x14171432b: shr r14, 0x20
    r14 = t77;

    // 0x14171432f: shr r14, cl
    r14 = t78;

    // 0x141714332: xor r14, r8
    r14 = t79;

    // 0x14171433f: mov r8, rdi
    r8 = v3664;

    // 0x141714342: xor r8, r13
    r8 = t80;

    // 0x141714345: imul r8, r13
    r8 = t81;

    // 0x141714349: mov rcx, r8
    rcx = v3724;

    // 0x14171434c: shr rcx, 0x3c
    rcx = t82;

    // 0x141714350: mov rsi, r8
    rsi = v3724;

    // 0x141714353: shr rsi, 0x20
    rsi = t83;

    // 0x141714357: shr rsi, cl
    rsi = t84;

    // 0x14171435a: imul r14, r12
    r14 = t85;

    // 0x14171435e: xor rsi, r8
    rsi = t86;

    // 0x141714361: imul rsi, r13
    rsi = t87;

    // 0x141714365: xor r14, rsi
    r14 = t88;

    // 0x141714372: mov r12, rdi
    r12 = v3664;

    // 0x141714379: xor r12, r8
    r12 = t89;

    // 0x14171437c: imul r12, r8
    r12 = t90;

    // 0x141714380: mov rcx, r12
    rcx = v3797;

    // 0x141714383: shr rcx, 0x3c
    rcx = t91;

    // 0x141714387: mov r13, r12
    r13 = v3797;

    // 0x14171438a: shr r13, 0x20
    r13 = t92;

    // 0x14171438e: shr r13, cl
    r13 = t93;

    // 0x14171439b: xor rcx, r14
    rcx = t94;

    // 0x14171439e: xor r13, r12
    r13 = t95;

    // 0x1417143a1: imul r13, r8
    r13 = t96;

    // 0x1417143a5: xor r13, rsi
    r13 = t97;

    // 0x1417143b6: xor r8, r13
    r8 = t98;

    // 0x1417143bc: mov rdx, qword ptr [rbp - 8]
    rdx = v2888;

    // 0x1417143c3: or r8, rcx
    r8 = t99;

    // 0x1417143c6: sete r8b
    r8 = t100;

    // 0x1417143d4: xor rdi, r12
    rdi = t101;

    // 0x1417143d7: imul rdi, r12
    rdi = t102;

    // 0x1417143db: mov rcx, rdi
    rcx = v3902;

    // 0x1417143de: shr rcx, 0x3c
    rcx = t103;

    // 0x1417143e2: mov r13, rdi
    r13 = v3902;

    // 0x1417143e5: shr r13, 0x20
    r13 = t104;

    // 0x1417143e9: shr r13, cl
    r13 = t105;

    // 0x1417143ec: xor r13, rdi
    r13 = t106;

    // 0x1417143ef: imul r13, r12
    r13 = t107;

    // 0x1417143f3: and r8b, dl
    r8 = t108;

    // 0x1417143f6: xor r13, rsi
    r13 = t109;

    // 0x14171440b: sete cl
    rcx = t110;

    // 0x141714426: mov r8, rcx
    r8 = v3972;

    // 0x141714429: or r8, rax
    r8 = v3990;

    // 0x141714438: sete al
    rax = t111;

    // 0x14171443b: and ebx, eax
    rbx = t112;

    // 0x14171443d: or r10, qword ptr [rbp - 0x38]
    r10 = t113;

    // 0x141714441: or r10, qword ptr [rbp - 0x40]
    r10 = t114;

    // 0x141714445: or r10, rbx
    r10 = t115;

    // 0x141714448: or r10, r8
    r10 = v4061;

    // 0x14171444b: or r10, qword ptr [rbp - 0x10]
    r10 = t116;

    // 0x141714459: imul rax, r10
    rax = t117;

    // 0x141714467: add rcx, rax
    rcx = t118;

    // 0x14171446a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x141714478: imul rcx, qword ptr [rdx + 0xe8]
    rcx = t119;

    // 0x141714487: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14171448e: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x14171449a: mov rdi, qword ptr [rdx + 0x50]
    rdi = v2054;

    // 0x1417144a2: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x1417144ad: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x1417144bb: mov rax, qword ptr [rdx + 0xf0]
    rax = v2406;

    // 0x1417144c6: mov rsi, qword ptr [rdx + 0xf8]
    rsi = v2053;

    // 0x1417144cd: mov r8, qword ptr [rdx + 0x100]
    r8 = v2055;

    // 0x1417144db: mov r9, qword ptr [rdx + 0x120]
    r9 = v2057;

    // 0x1417144e6: mov r10, qword ptr [rdx + 0x150]
    r10 = v2403;

    // 0x1417144ed: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x141714505: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2984;

    // 0x14171451a: mov r13, qword ptr [rbp - 0x28]
    r13 = v2807;

    // 0x14171451e: mov r9, r13
    r9 = v4264;

    // 0x141714531: imul rbx, r15
    rbx = v4278;

    // 0x141714535: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2792;

    // 0x14171455d: mov r9, r13
    r9 = v4264;

    // 0x141714560: mov r8, r13
    r8 = v4264;

    // 0x141714573: imul rbx, r15
    rbx = v4344;

    // 0x141714598: mov r9, r13
    r9 = v4264;

    // 0x1417145ab: imul rbx, r15
    rbx = v4406;

    // 0x1417145d0: mov rsi, r13
    rsi = v4264;

    // 0x1417145e3: imul r9, r15
    r9 = v4468;

    // 0x14171460f: mov rsi, r13
    rsi = v4264;

    // 0x141714622: imul r9, r15
    r9 = v4541;

    // 0x141714647: mov rsi, r13
    rsi = v4264;

    // 0x14171465a: imul r9, r15
    r9 = v4603;

    // 0x14171466e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3664;

    // 0x141714683: mov rsi, r13
    rsi = v4264;

    // 0x141714696: imul r9, r15
    r9 = v4667;

    // 0x1417146bb: mov rcx, r13
    rcx = v4264;

    // 0x1417146ce: imul rsi, r15
    rsi = v4729;

    // 0x141714718: mov r15, qword ptr [rbp - 0x10]
    r15 = v4212;

    // 0x141714723: sub rcx, r15
    rcx = t120;

    // 0x14171472a: sub rcx, r10
    rcx = t121;

    // 0x141714737: add rax, rcx
    rax = t122;

    // 0x14171473a: mov rsi, rax
    rsi = v4853;

    // 0x141714755: mov r9, rcx
    r9 = v4887;

    // 0x141714758: sub r9, r15
    r9 = t123;

    // 0x14171475b: sub r9, r10
    r9 = t124;

    // 0x14171475e: sub r9, rsi
    r9 = v4905;

    // 0x14171476b: add rbx, r9
    rbx = t125;

    // 0x14171476e: sub rax, rsi
    rax = v4853;

    // 0x141714771: add r10, r15
    r10 = t126;

    // 0x141714774: add r10, rsi
    r10 = v4939;

    // 0x141714777: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2922;

    // 0x141714782: sub rax, rbx
    rax = v4931;

    // 0x141714785: add r10, rbx
    r10 = v4947;

    // 0x141714788: mov rdi, qword ptr [rbp - 8]
    rdi = v2888;

    // 0x141714790: add r10, rax
    r10 = v4969;

    // 0x14171479d: mov rbx, r11
    rbx = v2794;

    // 0x1417147e4: mov r8, rbx
    r8 = v4993;

    // 0x1417147e7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4171;

    // 0x1417147ee: mov rbx, r12
    rbx = v5069;

    // 0x1417147f7: mov r11, r9
    r11 = v5050;

    // 0x141714801: sub rbx, r11
    rbx = v5095;

    // 0x141714815: sub r9, r11
    r9 = v5050;

    // 0x141714818: sub r9, r15
    r9 = v5125;

    // 0x141714822: add r14, r11
    r14 = v5145;

    // 0x141714825: add r14, r15
    r14 = v5153;

    // 0x141714828: add r14, r9
    r14 = v5161;

    // 0x14171485f: mov rdi, rsi
    rdi = v4955;

    // 0x141714866: add rcx, rbx
    rcx = v5225;

    // 0x14171487a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4824;

    // 0x14171487e: sub rcx, rdx
    rcx = t127;

    // 0x14171488b: add r11, rcx
    r11 = t128;

    // 0x14171488e: mov cl, byte ptr [rbp - 0x30]
    rcx = t129;

    // 0x141714891: or cl, dil
    rcx = t129;

    // 0x141714897: imul r11, rcx
    r11 = v5279;

    // 0x1417148a5: mov rax, qword ptr [rbp - 0x48]
    rax = v3664;

    // 0x1417148a9: mov r15, rax
    r15 = v5304;

    // 0x1417148ac: xor r15, rbx
    r15 = t130;

    // 0x1417148af: imul r15, rbx
    r15 = t131;

    // 0x1417148b3: mov rcx, r15
    rcx = v5315;

    // 0x1417148b6: shr rcx, 0x3c
    rcx = t132;

    // 0x1417148ba: mov r9, r15
    r9 = v5315;

    // 0x1417148bd: shr r9, 0x20
    r9 = t133;

    // 0x1417148c1: shr r9, cl
    r9 = t134;

    // 0x1417148c4: add rdx, qword ptr [rbp - 0x10]
    rdx = t135;

    // 0x1417148c8: add rdx, r11
    rdx = t136;

    // 0x1417148d2: xor r9, r15
    r9 = t137;

    // 0x1417148d5: imul r9, rbx
    r9 = t138;

    // 0x1417148e3: mov r12, rax
    r12 = v5304;

    // 0x1417148e6: mov rdx, rax
    rdx = v5304;

    // 0x1417148e9: xor r12, r11
    r12 = t139;

    // 0x1417148ec: imul r12, r11
    r12 = t140;

    // 0x1417148f0: mov rcx, r12
    rcx = v5395;

    // 0x1417148f3: shr rcx, 0x3c
    rcx = t141;

    // 0x1417148f7: mov rbx, r12
    rbx = v5395;

    // 0x1417148fa: shr rbx, 0x20
    rbx = t142;

    // 0x1417148fe: shr rbx, cl
    rbx = t143;

    // 0x14171490b: xor rax, r15
    rax = t144;

    // 0x14171490e: imul rax, r15
    rax = t145;

    // 0x141714912: mov rcx, rax
    rcx = v5433;

    // 0x141714915: shr rcx, 0x3c
    rcx = t146;

    // 0x141714919: mov r13, rax
    r13 = v5433;

    // 0x14171491c: shr r13, 0x20
    r13 = t147;

    // 0x141714920: shr r13, cl
    r13 = t148;

    // 0x141714923: xor rbx, r12
    rbx = t149;

    // 0x141714926: imul rbx, r11
    rbx = t150;

    // 0x14171492a: xor r13, rax
    r13 = t151;

    // 0x14171492d: imul r13, r15
    r13 = t152;

    // 0x141714931: xor r13, rbx
    r13 = t153;

    // 0x14171493e: xor rax, r13
    rax = t154;

    // 0x14171494b: mov r15, rdx
    r15 = v5386;

    // 0x14171494e: xor r15, r11
    r15 = t155;

    // 0x141714951: imul r15, r11
    r15 = t156;

    // 0x141714955: mov rcx, r15
    rcx = v5511;

    // 0x141714958: shr rcx, 0x3c
    rcx = t157;

    // 0x14171495c: mov r12, r15
    r12 = v5511;

    // 0x14171495f: shr r12, 0x20
    r12 = t158;

    // 0x141714963: shr r12, cl
    r12 = t159;

    // 0x141714966: xor r12, r15
    r12 = t160;

    // 0x141714969: imul r12, r11
    r12 = t161;

    // 0x14171496d: xor r12, rbx
    r12 = t162;

    // 0x14171497a: xor rcx, r12
    rcx = t163;

    // 0x14171497d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5012;

    // 0x141714988: add rsi, qword ptr [rbp - 0xd0]
    rsi = v4143;

    // 0x14171498f: xor r9, rbx
    r9 = t164;

    // 0x1417149a3: add r11, r9
    r11 = t165;

    // 0x1417149a9: or rcx, rax
    rcx = t166;

    // 0x1417149ac: sete r12b
    r12 = t167;

    // 0x1417149ba: xor rdx, rax
    rdx = t168;

    // 0x1417149bd: imul rdx, rax
    rdx = t169;

    // 0x1417149c1: mov rcx, rdx
    rcx = v5634;

    // 0x1417149c4: shr rcx, 0x3c
    rcx = t170;

    // 0x1417149c8: mov r13, rdx
    r13 = v5634;

    // 0x1417149cb: shr r13, 0x20
    r13 = t171;

    // 0x1417149cf: shr r13, cl
    r13 = t172;

    // 0x1417149d2: xor r13, rdx
    r13 = t173;

    // 0x1417149d5: imul r13, rax
    r13 = t174;

    // 0x1417149d9: xor r13, rbx
    r13 = t175;

    // 0x1417149eb: sete cl
    rcx = t176;

    // 0x1417149ee: mov r9, rcx
    r9 = v5698;

    // 0x1417149fb: mov r8, qword ptr [rbp - 0x18]
    r8 = v4158;

    // 0x1417149ff: mov r15, r8
    r15 = v5704;

    // 0x141714a02: xor r15, rax
    r15 = t177;

    // 0x141714a05: imul r15, rax
    r15 = t178;

    // 0x141714a09: mov rcx, r15
    rcx = v5715;

    // 0x141714a0c: shr rcx, 0x3c
    rcx = t179;

    // 0x141714a10: mov rbx, r15
    rbx = v5715;

    // 0x141714a13: shr rbx, 0x20
    rbx = t180;

    // 0x141714a17: shr rbx, cl
    rbx = t181;

    // 0x141714a28: and r9d, r12d
    r9 = t182;

    // 0x141714a2f: xor rbx, r15
    rbx = t183;

    // 0x141714a32: imul rbx, rax
    rbx = t184;

    // 0x141714a40: mov rsi, r8
    rsi = v5704;

    // 0x141714a43: xor rsi, rax
    rsi = t185;

    // 0x141714a46: imul rsi, rax
    rsi = t186;

    // 0x141714a4a: mov rcx, rsi
    rcx = v5798;

    // 0x141714a4d: shr rcx, 0x3c
    rcx = t187;

    // 0x141714a51: mov r10, rsi
    r10 = v5798;

    // 0x141714a54: shr r10, 0x20
    r10 = t188;

    // 0x141714a58: shr r10, cl
    r10 = t189;

    // 0x141714a5b: xor r10, rsi
    r10 = t190;

    // 0x141714a5e: imul r10, rax
    r10 = t191;

    // 0x141714a62: xor r10, rbx
    r10 = t192;

    // 0x141714a6f: mov r15, r8
    r15 = v5704;

    // 0x141714a72: xor r15, rax
    r15 = t193;

    // 0x141714a75: imul r15, rax
    r15 = t194;

    // 0x141714a79: mov rcx, r15
    rcx = v5856;

    // 0x141714a7c: shr rcx, 0x3c
    rcx = t195;

    // 0x141714a80: mov rsi, r15
    rsi = v5856;

    // 0x141714a83: shr rsi, 0x20
    rsi = t196;

    // 0x141714a87: shr rsi, cl
    rsi = t197;

    // 0x141714a94: xor rcx, r10
    rcx = t198;

    // 0x141714a97: mov rdx, rcx
    rdx = v5887;

    // 0x141714aa1: xor rsi, r15
    rsi = t199;

    // 0x141714aa4: imul rsi, rax
    rsi = t200;

    // 0x141714aa8: xor rsi, rbx
    rsi = t201;

    // 0x141714ab5: mov r10, r8
    r10 = v5704;

    // 0x141714ab8: xor r10, rax
    r10 = t202;

    // 0x141714abb: imul r10, rax
    r10 = t203;

    // 0x141714abf: mov rcx, r10
    rcx = v5936;

    // 0x141714ac2: shr rcx, 0x3c
    rcx = t204;

    // 0x141714ac6: mov r15, r10
    r15 = v5936;

    // 0x141714ac9: shr r15, 0x20
    r15 = t205;

    // 0x141714acd: shr r15, cl
    r15 = t206;

    // 0x141714ada: xor rcx, rsi
    rcx = t207;

    // 0x141714ae4: xor r15, r10
    r15 = t208;

    // 0x141714ae7: imul r15, rax
    r15 = t209;

    // 0x141714aeb: xor r15, rbx
    r15 = t210;

    // 0x141714af8: xor rax, r15
    rax = t211;

    // 0x141714afb: mov r10, rax
    r10 = v6005;

    // 0x141714b05: imul r11, r9
    r11 = t212;

    // 0x141714b09: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5067;

    // 0x141714b19: mov r9, rsi
    r9 = v6029;

    // 0x141714b1c: mov r12, qword ptr [rbp - 0x50]
    r12 = v4818;

    // 0x141714b2d: sub rsi, r11
    rsi = t213;

    // 0x141714b34: mov r13, rax
    r13 = v6050;

    // 0x141714b3e: mov rax, rcx
    rax = v5967;

    // 0x141714b41: or rax, rdx
    rax = t214;

    // 0x141714b46: or rax, r10
    rax = t215;

    // 0x141714b49: sete cl
    rcx = t216;

    // 0x141714b4c: mov rdx, rcx
    rdx = v6107;

    // 0x141714b59: xor r8, rax
    r8 = t217;

    // 0x141714b5c: imul r8, rax
    r8 = t218;

    // 0x141714b60: mov rcx, r8
    rcx = v6120;

    // 0x141714b63: shr rcx, 0x3c
    rcx = t219;

    // 0x141714b67: mov r10, r8
    r10 = v6120;

    // 0x141714b6a: shr r10, 0x20
    r10 = t220;

    // 0x141714b6e: shr r10, cl
    r10 = t221;

    // 0x141714b7b: mov r15, qword ptr [rbp - 8]
    r15 = v5239;

    // 0x141714b86: xor r10, r8
    r10 = t222;

    // 0x141714b89: imul r10, rax
    r10 = t223;

    // 0x141714b8d: xor r10, rbx
    r10 = t224;

    // 0x141714b90: add rsi, r11
    rsi = v6025;

    // 0x141714b93: sub r10, rsi
    r10 = t225;

    // 0x141714ba0: add rax, r10
    rax = t226;

    // 0x141714ba7: mov r10, rdx
    r10 = v6164;

    // 0x141714bae: add rax, rsi
    rax = v6189;

    // 0x141714bc2: sub rdx, rax
    rdx = t227;

    // 0x141714bc9: mov r12, rcx
    r12 = v6247;

    // 0x141714bcc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3559;

    // 0x141714bd7: setne cl
    rcx = t228;

    // 0x141714bda: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3219;

    // 0x141714be1: or rsi, qword ptr [rbp - 0x20]
    rsi = t229;

    // 0x141714be5: or rsi, qword ptr [rbp - 0x90]
    rsi = t230;

    // 0x141714bec: sete bl
    rbx = t231;

    // 0x141714bef: and bl, cl
    rbx = t232;

    // 0x141714bf1: movzx ecx, bl
    rcx = t233;

    // 0x141714bf6: mov rbx, rcx
    rbx = v6314;

    // 0x141714c03: mov r8, qword ptr [rbp - 0x80]
    r8 = v3350;

    // 0x141714c07: mov rdi, r8
    rdi = v6325;

    // 0x141714c0a: xor rdi, rsi
    rdi = t234;

    // 0x141714c0d: imul rdi, rsi
    rdi = t235;

    // 0x141714c11: mov rcx, rdi
    rcx = v6336;

    // 0x141714c14: shr rcx, 0x3c
    rcx = t236;

    // 0x141714c18: mov r9, rdi
    r9 = v6336;

    // 0x141714c1b: shr r9, 0x20
    r9 = t237;

    // 0x141714c1f: shr r9, cl
    r9 = t238;

    // 0x141714c22: xor r9, rdi
    r9 = t239;

    // 0x141714c25: imul r9, rsi
    r9 = t240;

    // 0x141714c29: xor r9, qword ptr [rbp - 0xa0]
    r9 = t241;

    // 0x141714c37: mov rcx, r9
    rcx = v6376;

    // 0x141714c3a: sub rcx, rax
    rcx = t242;

    // 0x141714c3d: sub rcx, rdx
    rcx = v6396;

    // 0x141714c4a: add rsi, rcx
    rsi = t243;

    // 0x141714c57: mov r9, qword ptr [rbp - 0x48]
    r9 = v3664;

    // 0x141714c5b: xor r9, rdi
    r9 = t244;

    // 0x141714c5e: imul r9, rdi
    r9 = t245;

    // 0x141714c62: mov rcx, r9
    rcx = v6433;

    // 0x141714c65: shr rcx, 0x3c
    rcx = t246;

    // 0x141714c69: mov r11, r9
    r11 = v6433;

    // 0x141714c6c: shr r11, 0x20
    r11 = t247;

    // 0x141714c70: shr r11, cl
    r11 = t248;

    // 0x141714c73: xor r11, r9
    r11 = t249;

    // 0x141714c76: imul r11, rdi
    r11 = t250;

    // 0x141714c7a: xor r11, qword ptr [rbp - 0x58]
    r11 = t251;

    // 0x141714c8d: add rcx, rax
    rcx = v6232;

    // 0x141714c90: mov rdi, r11
    rdi = v6473;

    // 0x141714c93: sub rdi, rax
    rdi = t252;

    // 0x141714c96: sub rdi, rdx
    rdi = v6507;

    // 0x141714c99: sub rdi, rsi
    rdi = v6515;

    // 0x141714ca6: sub rax, rcx
    rax = t253;

    // 0x141714ca9: add rax, 0x6861f
    rax = t254;

    // 0x141714caf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3990;

    // 0x141714cba: sub rdi, rax
    rdi = v6523;

    // 0x141714cc7: add rdx, rdi
    rdx = t255;

    // 0x141714cca: add rcx, qword ptr [rbp - 0x40]
    rcx = t256;

    // 0x141714cce: add rcx, rax
    rcx = v6573;

    // 0x141714cdb: add rax, rcx
    rax = t257;

    // 0x141714cde: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3972;

    // 0x141714ce9: add rax, rdx
    rax = v6591;

    // 0x141714cf0: mov rdi, r8
    rdi = v6325;

    // 0x141714cf3: mov r11, r8
    r11 = v6325;

    // 0x141714cf6: mov r8, qword ptr [rbp - 0x128]
    r8 = v4199;

    // 0x141714cfd: sub r11, r8
    r11 = t258;

    // 0x141714d00: mov rax, r13
    rax = v6071;

    // 0x141714d03: or rax, r12
    rax = v6263;

    // 0x141714d0a: or rax, r10
    rax = v6219;

    // 0x141714d18: add r8, rax
    r8 = v6628;

    // 0x141714d25: imul rcx, rdi
    rcx = t259;

    // 0x141714d29: sub rcx, r8
    rcx = t260;

    // 0x141714d3e: imul rdx, rdi
    rdx = t261;

    // 0x141714d42: sub rdx, r8
    rdx = t262;

    // 0x141714d45: add r8, rcx
    r8 = v6680;

    // 0x141714d48: mov r10, r8
    r10 = v6731;

    // 0x141714d4b: sub rdx, rcx
    rdx = v6723;

    // 0x141714d4e: add rcx, rax
    rcx = v6676;

    // 0x141714d51: sub r11, rcx
    r11 = v6630;

    // 0x141714d58: add r10, rdx
    r10 = v6739;

    // 0x141714d5b: sub r11, rdx
    r11 = v6757;

    // 0x141714d62: mov r8, r9
    r8 = v6599;

    // 0x141714d65: add r11, r10
    r11 = v6769;

    // 0x141714d6c: mov rax, rbx
    rax = v6321;

    // 0x141714d6f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4130;

    // 0x141714d85: add rcx, r9
    rcx = v6812;

    // 0x141714d92: imul rdx, r9
    rdx = t263;

    // 0x141714da4: add rdx, r9
    rdx = v6834;

    // 0x141714dab: add rcx, rdx
    rcx = v6824;

    // 0x141714dae: sub r9, rdx
    r9 = v6840;

    // 0x141714db5: add r9, rcx
    r9 = v6856;

    // 0x141714dcb: or rax, r8
    rax = v6906;

    // 0x141714dd8: imul rcx, rax
    rcx = v6920;

    // 0x141714de9: imul rax, qword ptr [rbp - 0x60]
    rax = v4145;

    // 0x141714dff: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2792;

    // 0x141714e21: mov rsi, rdi
    rsi = v6624;

    // 0x141714e24: xor rdi, rax
    rdi = t264;

    // 0x141714e27: imul rdi, rax
    rdi = t265;

    // 0x141714e2b: mov rcx, rdi
    rcx = v6980;

    // 0x141714e2e: shr rcx, 0x3c
    rcx = t266;

    // 0x141714e32: mov rdx, rdi
    rdx = v6980;

    // 0x141714e35: shr rdx, 0x20
    rdx = t267;

    // 0x141714e39: shr rdx, cl
    rdx = t268;

    // 0x141714e3c: xor rdx, rdi
    rdx = t269;

    // 0x141714e49: xor rsi, rdi
    rsi = t270;

    // 0x141714e4c: imul rsi, rdi
    rsi = t271;

    // 0x141714e50: mov rcx, rsi
    rcx = v7025;

    // 0x141714e53: shr rcx, 0x3c
    rcx = t272;

    // 0x141714e57: mov r13, rsi
    r13 = v7025;

    // 0x141714e5a: shr r13, 0x20
    r13 = t273;

    // 0x141714e5e: shr r13, cl
    r13 = t274;

    // 0x141714e61: imul rdx, rax
    rdx = t275;

    // 0x141714e65: xor r13, rsi
    r13 = t276;

    // 0x141714e68: imul r13, rdi
    r13 = t277;

    // 0x141714e6c: xor r13, rdx
    r13 = t278;

    // 0x141714e79: xor rcx, r13
    rcx = t279;

    // 0x141714e86: add rdx, rcx
    rdx = t280;

    // 0x141714e93: mov edi, edx
    rdi = t281;

    // 0x141714e95: and edi, r12d
    rdi = t282;

    // 0x141714e98: lea ecx, [rdx + r8]
    rcx = t283;

    // 0x141714e9c: and ecx, r12d
    rcx = t284;

    // 0x141714e9f: mov rsi, r8
    rsi = v6953;

    // 0x141714ea2: mov r9, r8
    r9 = v6953;

    // 0x141714ead: mov r8, rdx
    r8 = v7087;

    // 0x141714eb0: shr r8, 0x15
    r8 = t285;

    // 0x141714eb4: mov ebx, r8d
    rbx = t286;

    // 0x141714eb7: and ebx, r12d
    rbx = t287;

    // 0x141714ebf: seta r10b
    r10 = t288;

    // 0x141714ec3: lea r15d, [r10 + rsi]
    r15 = t289;

    // 0x141714ec7: add r8d, r15d
    r8 = t290;

    // 0x141714eca: mov eax, r8d
    rax = t290;

    // 0x141714ecd: shl r8, 0x15
    r8 = t291;

    // 0x141714ed1: or rcx, r8
    rcx = t292;

    // 0x141714ed4: and eax, r12d
    rax = t293;

    // 0x141714ed7: mov rsi, r9
    rsi = v7125;

    // 0x141714ee2: mov r9, rdx
    r9 = v7087;

    // 0x141714ee5: shr r9, 0x2a
    r9 = t294;

    // 0x141714ee9: mov r11d, r9d
    r11 = t295;

    // 0x141714eec: and r11d, r12d
    r11 = t296;

    // 0x141714ef3: seta dil
    rdi = t297;

    // 0x141714f01: sete r8b
    r8 = t298;

    // 0x141714f05: mov ebx, r8d
    rbx = t299;

    // 0x141714f08: and ebx, r10d
    rbx = t300;

    // 0x141714f0b: or ebx, edi
    rbx = t301;

    // 0x141714f0d: add ebx, esi
    rbx = t302;

    // 0x141714f0f: add r9d, ebx
    r9 = t303;

    // 0x141714f12: mov eax, r9d
    rax = t303;

    // 0x141714f15: shl r9, 0x2a
    r9 = t304;

    // 0x141714f23: and rcx, rsi
    rcx = t305;

    // 0x141714f26: or rcx, r9
    rcx = t306;

    // 0x141714f29: and eax, r12d
    rax = t307;

    // 0x141714f2c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2792;

    // 0x141714f33: mov rsi, r15
    rsi = v7361;

    // 0x141714f3e: shr rdx, 0x3f
    rdx = t308;

    // 0x141714f42: xor edx, esi
    rdx = t309;

    // 0x141714f51: mov r9, qword ptr [rbp - 0x118]
    r9 = v5352;

    // 0x141714f5c: seta al
    rax = t310;

    // 0x141714f5f: and r8b, r10b
    r8 = t311;

    // 0x141714f62: or dil, r8b
    rdi = t312;

    // 0x141714f6b: sete bl
    rbx = t313;

    // 0x141714f6e: and bl, dil
    rbx = t314;

    // 0x141714f71: or bl, al
    rbx = t315;

    // 0x141714f73: xor bl, dl
    rbx = t316;

    // 0x141714f75: movzx eax, bl
    rax = t317;

    // 0x141714f78: shl rax, 0x3f
    rax = t318;

    // 0x141714f7c: btr rcx, 0x3f
    rcx = t319;

    // 0x141714f81: or rcx, rax
    rcx = t320;

    // 0x141714f8e: imul rdx, rcx
    rdx = t321;

    // 0x141714f92: lea rax, [r14 + r15]
    rax = v7361;

    // 0x141714f96: mov r10, r15
    r10 = v7361;

    // 0x141714f99: sub rdx, rax
    rdx = t322;

    // 0x141714f9c: mov r11, qword ptr [rbp - 0x20]
    r11 = v6321;

    // 0x141714fa4: add rax, rdx
    rax = v7485;

    // 0x141714fa7: add rdx, r14
    rdx = v7095;

    // 0x141714fad: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4005;

    // 0x141714fb8: add rdx, rax
    rdx = v7503;

    // 0x141714fbb: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6005;

    // 0x141714fc2: or rcx, qword ptr [rbp - 0xf8]
    rcx = t323;

    // 0x141714fc9: mov rax, qword ptr [rbp - 0x38]
    rax = v4184;

    // 0x141714fcd: mov r14, rsi
    r14 = v7410;

    // 0x141714fd0: sub rax, rsi
    rax = v7550;

    // 0x141714fd3: mov bl, byte ptr [rbp - 0x30]
    rbx = t324;

    // 0x141714fdd: or rcx, qword ptr [rbp - 0x100]
    rcx = t325;

    // 0x141714fe4: setne cl
    rcx = t326;

    // 0x141714fe7: or cl, bl
    rcx = t327;

    // 0x141714fe9: and cl, sil
    rcx = t328;

    // 0x141714fec: mov rsi, rdi
    rsi = v7527;

    // 0x141714fef: mov r9, qword ptr [rbp - 0x18]
    r9 = v6263;

    // 0x141714ff3: or rsi, r9
    rsi = v7598;

    // 0x141714ff6: movzx r8d, cl
    r8 = t329;

    // 0x141714ffa: or r8, r11
    r8 = v7609;

    // 0x141714ffd: or r8, rsi
    r8 = v7611;

    // 0x141715004: add r8, r14
    r8 = v7552;

    // 0x141715015: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4212;

    // 0x141715019: sub rax, rcx
    rax = t330;

    // 0x141715026: add r15, rax
    r15 = t331;

    // 0x141715033: xor rax, r13
    rax = t332;

    // 0x141715040: add rdi, rax
    rdi = t333;

    // 0x141715047: add rcx, r15
    rcx = v7643;

    // 0x14171504e: mov ecx, edi
    rcx = t334;

    // 0x141715050: and ecx, r12d
    rcx = t335;

    // 0x141715053: lea eax, [rdi + r10]
    rax = t336;

    // 0x141715057: and eax, r12d
    rax = t337;

    // 0x14171505a: mov rsi, rdi
    rsi = v7674;

    // 0x14171505d: shr rsi, 0x15
    rsi = t338;

    // 0x141715061: mov r14d, esi
    r14 = t339;

    // 0x141715064: and r14d, r12d
    r14 = t340;

    // 0x14171506c: seta r10b
    r10 = t341;

    // 0x141715070: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7127;

    // 0x141715074: add ecx, r10d
    rcx = t342;

    // 0x141715077: add esi, ecx
    rsi = t343;

    // 0x141715079: mov r11, rcx
    r11 = v7767;

    // 0x14171507c: mov ecx, esi
    rcx = t343;

    // 0x14171507e: shl rsi, 0x15
    rsi = t344;

    // 0x141715082: or rax, rsi
    rax = t345;

    // 0x141715085: and ecx, r12d
    rcx = t346;

    // 0x141715088: mov rsi, rdi
    rsi = v7674;

    // 0x14171508b: shr rsi, 0x2a
    rsi = t347;

    // 0x14171508f: mov r9d, esi
    r9 = t348;

    // 0x141715092: and r9d, r12d
    r9 = t349;

    // 0x14171509a: seta bl
    rbx = t350;

    // 0x1417150a6: sete cl
    rcx = t351;

    // 0x1417150a9: mov r14d, ecx
    r14 = t352;

    // 0x1417150ac: and r14d, r10d
    r14 = t353;

    // 0x1417150af: or r14d, ebx
    r14 = t354;

    // 0x1417150b2: add r14d, dword ptr [rbp - 0x60]
    r14 = t355;

    // 0x1417150c0: and rax, r11
    rax = t356;

    // 0x1417150c3: add esi, r14d
    rsi = t357;

    // 0x1417150c6: and r12d, esi
    r12 = t358;

    // 0x1417150c9: shl rsi, 0x2a
    rsi = t359;

    // 0x1417150cd: or rax, rsi
    rax = t360;

    // 0x1417150d0: shr rdi, 0x3f
    rdi = t361;

    // 0x1417150d4: xor edi, dword ptr [rbp - 0x58]
    rdi = t362;

    // 0x1417150da: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2673;

    // 0x1417150e1: mov rsi, qword ptr [rbp - 8]
    rsi = v6605;

    // 0x1417150e8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6791;

    // 0x1417150f0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6876;

    // 0x1417150f8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6936;

    // 0x14171510a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4102;

    // 0x14171511f: seta dl
    rdx = t363;

    // 0x141715122: and cl, r10b
    rcx = t364;

    // 0x141715125: or bl, cl
    rbx = t365;

    // 0x14171512e: sete cl
    rcx = t366;

    // 0x141715131: and cl, bl
    rcx = t367;

    // 0x141715133: or cl, dl
    rcx = t368;

    // 0x141715135: xor cl, dil
    rcx = t369;

    // 0x141715138: movzx ecx, cl
    rcx = t370;

    // 0x14171513b: shl rcx, 0x3f
    rcx = t371;

    // 0x14171513f: btr rax, 0x3f
    rax = t372;

    // 0x141715144: or rax, rcx
    rax = t373;

    // 0x141715151: imul rcx, rax
    rcx = t374;

    // 0x141715155: mov rax, qword ptr [rbp - 0x10]
    rax = v7686;

    // 0x141715159: sub rcx, rax
    rcx = t375;

    // 0x14171515c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6321;

    // 0x141715164: add rax, rcx
    rax = v8116;

    // 0x141715167: add rcx, r15
    rcx = v7682;

    // 0x14171516d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4005;

    // 0x141715178: add rcx, rax
    rcx = v8132;

    // 0x14171518c: xor rax, r13
    rax = t376;

    // 0x141715199: imul rcx, rax
    rcx = t377;

    // 0x1417151a0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3664;

    // 0x1417151a4: sub rdi, rax
    rdi = v8198;

    // 0x1417151a7: mov r8, qword ptr [rbp - 0x90]
    r8 = v6658;

    // 0x1417151ae: mov rdx, r8
    rdx = v8208;

    // 0x1417151b5: sub rcx, rax
    rcx = v8192;

    // 0x1417151b8: sub rcx, rdx
    rcx = v8216;

    // 0x1417151c5: add rsi, rcx
    rsi = t378;

    // 0x1417151c8: add rax, rdx
    rax = v8212;

    // 0x1417151cb: mov rcx, rdi
    rcx = v8200;

    // 0x1417151ce: sub rcx, rdx
    rcx = v8250;

    // 0x1417151d5: add rax, rsi
    rax = v8260;

    // 0x1417151d8: sub rcx, rsi
    rcx = v8252;

    // 0x1417151df: add rcx, rax
    rcx = v8264;

    // 0x1417151f3: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4227;

    // 0x1417151fa: imul rax, rcx
    rax = t379;

    // 0x1417151fe: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4143;

    // 0x141715205: sub rcx, rdx
    rcx = t380;

    // 0x141715208: mov rsi, r8
    rsi = v8208;

    // 0x14171520b: or rsi, rbx
    rsi = v8126;

    // 0x141715212: sub rax, rdx
    rax = t381;

    // 0x141715215: add rdx, rsi
    rdx = v8311;

    // 0x141715218: sub rax, rsi
    rax = v8334;

    // 0x14171521b: sub rcx, rsi
    rcx = v8313;

    // 0x14171521e: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3990;

    // 0x141715229: add rdx, rax
    rdx = v8342;

    // 0x14171522c: sub rcx, rax
    rcx = v8358;

    // 0x14171522f: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3972;

    // 0x14171523a: add rcx, rdx
    rcx = v8372;

    // 0x14171524e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5581;

    // 0x141715255: sub rax, rcx
    rax = t382;

    // 0x141715258: mov r10, qword ptr [rbp - 0x108]
    r10 = v6050;

    // 0x141715263: add rax, rcx
    rax = v8415;

    // 0x141715266: mov rcx, rax
    rcx = v8431;

    // 0x141715269: neg rcx
    rcx = t383;

    // 0x141715276: sub rdx, rax
    rdx = t384;

    // 0x141715279: mov r12, qword ptr [rbp - 0x18]
    r12 = v6263;

    // 0x141715281: mov rsi, rcx
    rsi = v8441;

    // 0x141715284: mov r9, qword ptr [rbp - 0x40]
    r9 = v4117;

    // 0x141715288: sub rsi, r9
    rsi = t385;

    // 0x14171528b: sub rsi, rdx
    rsi = v8469;

    // 0x141715298: add rdi, rsi
    rdi = t386;

    // 0x1417152a3: sub rcx, rsi
    rcx = v8441;

    // 0x1417152b0: add r8, rcx
    r8 = t387;

    // 0x1417152b3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6473;

    // 0x1417152ba: sub rcx, rax
    rcx = t388;

    // 0x1417152bd: sub rcx, rdx
    rcx = v8521;

    // 0x1417152c0: sub rcx, rdi
    rcx = v8529;

    // 0x1417152c7: sub rcx, r8
    rcx = v8537;

    // 0x1417152ca: mov rdx, rcx
    rdx = v8549;

    // 0x1417152d7: add rcx, rdx
    rcx = t389;

    // 0x1417152da: add rax, r9
    rax = t390;

    // 0x1417152dd: add rax, rsi
    rax = v8569;

    // 0x1417152e0: add rax, r8
    rax = v8577;

    // 0x1417152ed: add rdx, rax
    rdx = t391;

    // 0x1417152f4: add rdx, rcx
    rdx = v8595;

    // 0x14171532d: add rax, qword ptr [rbp - 0xa0]
    rax = t392;

    // 0x14171533b: mov r9, qword ptr [rbp - 0x78]
    r9 = v5758;

    // 0x14171533f: mov rax, r9
    rax = v8681;

    // 0x14171534c: imul r9, rcx
    r9 = t393;

    // 0x14171535a: add rcx, r9
    rcx = t394;

    // 0x141715361: sub r9, rcx
    r9 = v8687;

    // 0x14171536e: add rdx, r9
    rdx = t395;

    // 0x141715376: sub r9, rdx
    r9 = v8705;

    // 0x141715383: add rsi, r9
    rsi = t396;

    // 0x14171538a: sub r9, rsi
    r9 = v8727;

    // 0x141715397: add rdi, r9
    rdi = t397;

    // 0x1417153a8: imul rax, r8
    rax = t398;

    // 0x1417153ac: sub r9, rdi
    r9 = v8749;

    // 0x1417153af: add r8, r9
    r8 = t399;

    // 0x1417153b6: sub r9, r8
    r9 = v8777;

    // 0x1417153b9: mov r10, r9
    r10 = v8797;

    // 0x1417153c6: add r9, r10
    r9 = t400;

    // 0x1417153cd: add rax, qword ptr [rbp - 0xd8]
    rax = t401;

    // 0x1417153d4: add rax, rcx
    rax = v8821;

    // 0x1417153d7: add rax, rdx
    rax = v8829;

    // 0x1417153da: add rax, rsi
    rax = v8837;

    // 0x1417153dd: add rax, rdi
    rax = v8845;

    // 0x1417153e0: add rax, r8
    rax = v8853;

    // 0x1417153e3: add rax, r9
    rax = v8861;

    // 0x1417153f0: add rcx, rax
    rcx = t402;

    // 0x1417153f3: add rcx, qword ptr [rbp - 8]
    rcx = t403;

    // 0x1417153f7: mov r12, r11
    r12 = v7954;

    // 0x141715401: pop rbp
    rbp = v2057;

    // 0x140409073: mov rsp, r12
    rsp = v8895;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7969;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7982;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7995;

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
    r9 = v8019;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7629;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8162;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8284;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8394;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v8923;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v8979;

    // 0x14000b692: imul r9, r8
    r9 = 0x5b8c3fb556333400;

    // 0x14000b696: mov r10, r9
    r10 = v9039;

    // 0x14000b69d: mov rcx, r9
    rcx = v9039;

    // 0x14000b6ae: xor r10, rdx
    r10 = 0x31d37f35acaf3399;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t404;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6d8: xor rcx, rax
    rcx = 0x7eeeef83b4868d96;

    // 0x14000b6e5: imul rax, r10
    rax = 0xd3ab0edbe334e108;

    // 0x14000b6f0: sub rdx, rax
    rdx = 0xeeaac18776151560;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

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

    // 0x1403d74d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007d6fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007d70c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14171402a: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14171405c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xfc;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x141714060: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141714084: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37aa02b4876d7923;

    // 0x14171409a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37aa02b4876d7924;

    // 0x1417140a3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2888;

    // 0x1417140b8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6160a59138a4e68;

    // 0x1417140bf: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2922;

    // 0x1417140d3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6160a59138a4e67;

    // 0x1417140da: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x1417140eb: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x32;
    *(uint8_t*)0x7fff001fee05 = 0x29;
    *(uint8_t*)0x7fff001fee04 = 0x72;
    *(uint8_t*)0x7fff001fee03 = 0xae;
    *(uint8_t*)0x7fff001fee02 = 0xca;
    *(uint8_t*)0x7fff001fee01 = 0x75;
    *(uint64_t*)0x7fff001fee00 = v2984;

    // 0x14171415a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t489;
    *(uint8_t*)0x7fff001fee16 = t490;
    *(uint8_t*)0x7fff001fee15 = t491;
    *(uint8_t*)0x7fff001fee14 = t492;
    *(uint8_t*)0x7fff001fee13 = t493;
    *(uint8_t*)0x7fff001fee12 = t494;
    *(uint8_t*)0x7fff001fee11 = t495;
    *(uint64_t*)0x7fff001fee10 = v3121;

    // 0x141714191: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t496;
    *(uint8_t*)0x7fff001fed96 = t497;
    *(uint8_t*)0x7fff001fed95 = t498;
    *(uint8_t*)0x7fff001fed94 = t499;
    *(uint8_t*)0x7fff001fed93 = t500;
    *(uint8_t*)0x7fff001fed92 = t501;
    *(uint8_t*)0x7fff001fed91 = t502;
    *(uint64_t*)0x7fff001fed90 = v3090;

    // 0x1417141a7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t503;
    *(uint8_t*)0x7fff001fed9e = t504;
    *(uint8_t*)0x7fff001fed9d = t505;
    *(uint8_t*)0x7fff001fed9c = t506;
    *(uint8_t*)0x7fff001fed9b = t507;
    *(uint8_t*)0x7fff001fed9a = t508;
    *(uint8_t*)0x7fff001fed99 = t509;
    *(uint64_t*)0x7fff001fed98 = v3219;

    // 0x1417141b2: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3237;

    // 0x1417141f4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t510;
    *(uint8_t*)0x7fff001feda6 = t511;
    *(uint8_t*)0x7fff001feda5 = t512;
    *(uint8_t*)0x7fff001feda4 = t513;
    *(uint8_t*)0x7fff001feda3 = t514;
    *(uint8_t*)0x7fff001feda2 = t515;
    *(uint8_t*)0x7fff001feda1 = t516;
    *(uint64_t*)0x7fff001feda0 = v3317;

    // 0x1417141fe: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3335;

    // 0x14171423e: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141714277: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t517;
    *(uint8_t*)0x7fff001fedb6 = t518;
    *(uint8_t*)0x7fff001fedb5 = t519;
    *(uint8_t*)0x7fff001fedb4 = t520;
    *(uint8_t*)0x7fff001fedb3 = t521;
    *(uint8_t*)0x7fff001fedb2 = t522;
    *(uint8_t*)0x7fff001fedb1 = t523;
    *(uint64_t*)0x7fff001fedb0 = v3350;

    // 0x1417142ba: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t524;
    *(uint8_t*)0x7fff001fed16 = t525;
    *(uint8_t*)0x7fff001fed15 = t526;
    *(uint8_t*)0x7fff001fed14 = t527;
    *(uint8_t*)0x7fff001fed13 = t528;
    *(uint8_t*)0x7fff001fed12 = t529;
    *(uint8_t*)0x7fff001fed11 = t530;
    *(uint64_t*)0x7fff001fed10 = v3559;

    // 0x1417142ff: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v3644;

    // 0x141714375: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t538;
    *(uint8_t*)0x7fff001fedee = t539;
    *(uint8_t*)0x7fff001feded = t540;
    *(uint8_t*)0x7fff001fedec = t541;
    *(uint8_t*)0x7fff001fedeb = t542;
    *(uint8_t*)0x7fff001fedea = t543;
    *(uint8_t*)0x7fff001fede9 = t544;
    *(uint64_t*)0x7fff001fede8 = v3664;

    // 0x1417143a8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t545;
    *(uint8_t*)0x7fff001fedde = t546;
    *(uint8_t*)0x7fff001feddd = t547;
    *(uint8_t*)0x7fff001feddc = t548;
    *(uint8_t*)0x7fff001feddb = t549;
    *(uint8_t*)0x7fff001fedda = t550;
    *(uint8_t*)0x7fff001fedd9 = t551;
    *(uint64_t*)0x7fff001fedd8 = v3764;

    // 0x141714403: cmp r13, rax
    *(bytes<0>*)<sym> = t552;

    // 0x141714414: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3972;

    // 0x14171441f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3990;

    // 0x14171442c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4005;

    // 0x141714435: test r9, r9
    *(bytes<0>*)<sym> = v3559;

    // 0x14171443b: and ebx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x141714480: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t554;
    *(uint8_t*)0x7fff001fed06 = t555;
    *(uint8_t*)0x7fff001fed05 = t556;
    *(uint8_t*)0x7fff001fed04 = t557;
    *(uint8_t*)0x7fff001fed03 = t558;
    *(uint8_t*)0x7fff001fed02 = t559;
    *(uint8_t*)0x7fff001fed01 = t560;
    *(uint64_t*)0x7fff001fed00 = v4102;

    // 0x14171448a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xc6;
    *(uint8_t*)0x7fff001fedf6 = 0x13;
    *(uint8_t*)0x7fff001fedf5 = 0x9a;
    *(uint8_t*)0x7fff001fedf4 = 0xf6;
    *(uint8_t*)0x7fff001fedf3 = 0xca;
    *(uint8_t*)0x7fff001fedf2 = 0xed;
    *(uint8_t*)0x7fff001fedf1 = 0x48;
    *(uint64_t*)0x7fff001fedf0 = v4117;

    // 0x141714492: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t561;
    *(uint8_t*)0x7fff001fedce = t562;
    *(uint8_t*)0x7fff001fedcd = t563;
    *(uint8_t*)0x7fff001fedcc = t564;
    *(uint8_t*)0x7fff001fedcb = t565;
    *(uint8_t*)0x7fff001fedca = t566;
    *(uint8_t*)0x7fff001fedc9 = t567;
    *(uint64_t*)0x7fff001fedc8 = v4130;

    // 0x14171449e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t568;
    *(uint8_t*)0x7fff001fedd6 = t569;
    *(uint8_t*)0x7fff001fedd5 = t570;
    *(uint8_t*)0x7fff001fedd4 = t571;
    *(uint8_t*)0x7fff001fedd3 = t572;
    *(uint8_t*)0x7fff001fedd2 = t573;
    *(uint8_t*)0x7fff001fedd1 = t574;
    *(uint64_t*)0x7fff001fedd0 = v4145;

    // 0x1417144a9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t575;
    *(uint8_t*)0x7fff001fee1e = t576;
    *(uint8_t*)0x7fff001fee1d = t577;
    *(uint8_t*)0x7fff001fee1c = t578;
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint64_t*)0x7fff001fee18 = v4158;

    // 0x1417144b4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v4171;

    // 0x1417144c2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4184;

    // 0x1417144d4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t582;
    *(uint8_t*)0x7fff001fed0e = t583;
    *(uint8_t*)0x7fff001fed0d = t584;
    *(uint8_t*)0x7fff001fed0c = t585;
    *(uint8_t*)0x7fff001fed0b = t586;
    *(uint8_t*)0x7fff001fed0a = t587;
    *(uint8_t*)0x7fff001fed09 = t588;
    *(uint64_t*)0x7fff001fed08 = v4199;

    // 0x1417144e2: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
    *(uint64_t*)0x7fff001fee20 = v4212;

    // 0x1417144f4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t596;
    *(uint8_t*)0x7fff001fecfe = t597;
    *(uint8_t*)0x7fff001fecfd = t598;
    *(uint8_t*)0x7fff001fecfc = t599;
    *(uint8_t*)0x7fff001fecfb = t600;
    *(uint8_t*)0x7fff001fecfa = t601;
    *(uint8_t*)0x7fff001fecf9 = t602;
    *(uint64_t*)0x7fff001fecf8 = v4227;

    // 0x141714509: mov qword ptr [rax + rdx], r9
    *(uint8_t*)0x7fff001fece7 = t589;
    *(uint8_t*)0x7fff001fece6 = t590;
    *(uint8_t*)0x7fff001fece5 = t591;
    *(uint8_t*)0x7fff001fece4 = t592;
    *(uint8_t*)0x7fff001fece3 = t593;
    *(uint8_t*)0x7fff001fece2 = t594;
    *(uint8_t*)0x7fff001fece1 = t595;
    *(uint64_t*)0x7fff001fece0 = v4212;

    // 0x14171454c: mov qword ptr [r9 + rax], r8
    *(uint8_t*)0x7fff001fece7 = t582;
    *(uint8_t*)0x7fff001fece6 = t583;
    *(uint8_t*)0x7fff001fece5 = t584;
    *(uint8_t*)0x7fff001fece4 = t585;
    *(uint8_t*)0x7fff001fece3 = t586;
    *(uint8_t*)0x7fff001fece2 = t587;
    *(uint8_t*)0x7fff001fece1 = t588;
    *(uint64_t*)0x7fff001fece0 = v4199;

    // 0x141714587: mov qword ptr [r9 + rax], rdi
    *(uint8_t*)0x7fff001fece7 = t568;
    *(uint8_t*)0x7fff001fece6 = t569;
    *(uint8_t*)0x7fff001fece5 = t570;
    *(uint8_t*)0x7fff001fece4 = t571;
    *(uint8_t*)0x7fff001fece3 = t572;
    *(uint8_t*)0x7fff001fece2 = t573;
    *(uint8_t*)0x7fff001fece1 = t574;
    *(uint64_t*)0x7fff001fece0 = v4145;

    // 0x1417145bf: mov qword ptr [r9 + rax], rsi
    *(uint8_t*)0x7fff001fece7 = t603;
    *(uint8_t*)0x7fff001fece6 = t604;
    *(uint8_t*)0x7fff001fece5 = t605;
    *(uint8_t*)0x7fff001fece4 = t606;
    *(uint8_t*)0x7fff001fece3 = t607;
    *(uint8_t*)0x7fff001fece2 = t608;
    *(uint8_t*)0x7fff001fece1 = t609;
    *(uint64_t*)0x7fff001fece0 = v4197;

    // 0x1417145f7: mov qword ptr [rsi + rax], r12
    *(uint64_t*)0x7fff001fece0 = v4143;

    // 0x1417145fb: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v4143;

    // 0x141714636: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t575;
    *(uint8_t*)0x7fff001fece6 = t576;
    *(uint8_t*)0x7fff001fece5 = t577;
    *(uint8_t*)0x7fff001fece4 = t578;
    *(uint8_t*)0x7fff001fece3 = t579;
    *(uint8_t*)0x7fff001fece2 = t580;
    *(uint8_t*)0x7fff001fece1 = t581;
    *(uint64_t*)0x7fff001fece0 = v4158;

    // 0x141714672: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t610;
    *(uint8_t*)0x7fff001fece6 = t611;
    *(uint8_t*)0x7fff001fece5 = t612;
    *(uint8_t*)0x7fff001fece4 = t613;
    *(uint8_t*)0x7fff001fece3 = t614;
    *(uint8_t*)0x7fff001fece2 = t615;
    *(uint8_t*)0x7fff001fece1 = t616;
    *(uint64_t*)0x7fff001fece0 = v4633;

    // 0x1417146aa: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fece7 = t617;
    *(uint8_t*)0x7fff001fece6 = t618;
    *(uint8_t*)0x7fff001fece5 = t619;
    *(uint8_t*)0x7fff001fece4 = t620;
    *(uint8_t*)0x7fff001fece3 = t621;
    *(uint8_t*)0x7fff001fece2 = t622;
    *(uint8_t*)0x7fff001fece1 = t623;
    *(uint64_t*)0x7fff001fece0 = v4225;

    // 0x1417146e2: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x1417146fd: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbf6cf88bc53a43ff;

    // 0x141714711: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbf6cf88bc53a4400;

    // 0x141714726: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t624;
    *(uint8_t*)0x7fff001fedbe = t625;
    *(uint8_t*)0x7fff001fedbd = t626;
    *(uint8_t*)0x7fff001fedbc = t627;
    *(uint8_t*)0x7fff001fedbb = t628;
    *(uint8_t*)0x7fff001fedba = t629;
    *(uint8_t*)0x7fff001fedb9 = t630;
    *(uint64_t*)0x7fff001fedb8 = v4824;

    // 0x141714741: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4818;

    // 0x1417147b3: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5012;

    // 0x141714835: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xe;
    *(uint8_t*)0x7fff001fed4e = 0x28;
    *(uint8_t*)0x7fff001fed4d = 0x63;
    *(uint8_t*)0x7fff001fed4c = 0xc3;
    *(uint8_t*)0x7fff001fed4b = 0xe1;
    *(uint8_t*)0x7fff001fed4a = 0xcc;
    *(uint8_t*)0x7fff001fed49 = 0x1c;
    *(uint64_t*)0x7fff001fed48 = v5067;

    // 0x141714869: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5239;

    // 0x1417148cb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t631;
    *(uint8_t*)0x7fff001fed1e = t632;
    *(uint8_t*)0x7fff001fed1d = t633;
    *(uint8_t*)0x7fff001fed1c = t634;
    *(uint8_t*)0x7fff001fed1b = t635;
    *(uint8_t*)0x7fff001fed1a = t636;
    *(uint8_t*)0x7fff001fed19 = t637;
    *(uint64_t*)0x7fff001fed18 = v5352;

    // 0x141714992: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t638;
    *(uint8_t*)0x7fff001fedae = t639;
    *(uint8_t*)0x7fff001fedad = t640;
    *(uint8_t*)0x7fff001fedac = t641;
    *(uint8_t*)0x7fff001fedab = t642;
    *(uint8_t*)0x7fff001fedaa = t643;
    *(uint8_t*)0x7fff001feda9 = t644;
    *(uint64_t*)0x7fff001feda8 = v5581;

    // 0x1417149e8: cmp r13, rax
    *(bytes<0>*)<sym> = t645;

    // 0x141714a24: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x60;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x4;
    *(uint64_t*)0xc8 = v5573;

    // 0x141714a28: and r9d, r12d
    *(bytes<0>*)<sym> = t646;

    // 0x141714a2b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v5758;

    // 0x141714a9a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t654;
    *(uint8_t*)0x7fff001fed3e = t655;
    *(uint8_t*)0x7fff001fed3d = t656;
    *(uint8_t*)0x7fff001fed3c = t657;
    *(uint8_t*)0x7fff001fed3b = t658;
    *(uint8_t*)0x7fff001fed3a = t659;
    *(uint8_t*)0x7fff001fed39 = t660;
    *(uint64_t*)0x7fff001fed38 = v5887;

    // 0x141714add: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t661;
    *(uint8_t*)0x7fff001fed36 = t662;
    *(uint8_t*)0x7fff001fed35 = t663;
    *(uint8_t*)0x7fff001fed34 = t664;
    *(uint8_t*)0x7fff001fed33 = t665;
    *(uint8_t*)0x7fff001fed32 = t666;
    *(uint8_t*)0x7fff001fed31 = t667;
    *(uint64_t*)0x7fff001fed30 = v5967;

    // 0x141714afe: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t668;
    *(uint8_t*)0x7fff001fed46 = t669;
    *(uint8_t*)0x7fff001fed45 = t670;
    *(uint8_t*)0x7fff001fed44 = t671;
    *(uint8_t*)0x7fff001fed43 = t672;
    *(uint8_t*)0x7fff001fed42 = t673;
    *(uint8_t*)0x7fff001fed41 = t674;
    *(uint64_t*)0x7fff001fed40 = v6005;

    // 0x141714b37: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6050;

    // 0x141714b7f: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v6151;

    // 0x141714baa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6164;

    // 0x141714bd3: or qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t675;
    *(uint8_t*)0x7fff001fedc6 = t676;
    *(uint8_t*)0x7fff001fedc5 = t677;
    *(uint8_t*)0x7fff001fedc4 = t678;
    *(uint8_t*)0x7fff001fedc3 = t679;
    *(uint8_t*)0x7fff001fedc2 = t680;
    *(uint8_t*)0x7fff001fedc1 = t681;
    *(uint64_t*)0x7fff001fedc0 = t682;

    // 0x141714bf1: movzx ecx, bl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x141714c30: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t685;
    *(uint8_t*)0x7fff001fed96 = t686;
    *(uint8_t*)0x7fff001fed95 = t687;
    *(uint8_t*)0x7fff001fed94 = t688;
    *(uint8_t*)0x7fff001fed93 = t689;
    *(uint8_t*)0x7fff001fed92 = t690;
    *(uint8_t*)0x7fff001fed91 = t691;
    *(uint64_t*)0x7fff001fed90 = v6376;

    // 0x141714c7e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t692;
    *(uint8_t*)0x7fff001fed9e = t693;
    *(uint8_t*)0x7fff001fed9d = t694;
    *(uint8_t*)0x7fff001fed9c = t695;
    *(uint8_t*)0x7fff001fed9b = t696;
    *(uint8_t*)0x7fff001fed9a = t697;
    *(uint8_t*)0x7fff001fed99 = t698;
    *(uint64_t*)0x7fff001fed98 = v6473;

    // 0x141714cec: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t699;
    *(uint8_t*)0x7fff001fee2e = t700;
    *(uint8_t*)0x7fff001fee2d = t701;
    *(uint8_t*)0x7fff001fee2c = t702;
    *(uint8_t*)0x7fff001fee2b = t703;
    *(uint8_t*)0x7fff001fee2a = t704;
    *(uint8_t*)0x7fff001fee29 = t705;
    *(uint64_t*)0x7fff001fee28 = v6605;

    // 0x141714d06: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6263;

    // 0x141714d0d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6658;

    // 0x141714d2c: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6321;

    // 0x141714d68: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t706;
    *(uint8_t*)0x7fff001fedc6 = t707;
    *(uint8_t*)0x7fff001fedc5 = t708;
    *(uint8_t*)0x7fff001fedc4 = t709;
    *(uint8_t*)0x7fff001fedc3 = t710;
    *(uint8_t*)0x7fff001fedc2 = t711;
    *(uint8_t*)0x7fff001fedc1 = t712;
    *(uint64_t*)0x7fff001fedc0 = v6791;

    // 0x141714db8: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t713;
    *(uint8_t*)0x7fff001fedce = t714;
    *(uint8_t*)0x7fff001fedcd = t715;
    *(uint8_t*)0x7fff001fedcc = t716;
    *(uint8_t*)0x7fff001fedcb = t717;
    *(uint8_t*)0x7fff001fedca = t718;
    *(uint8_t*)0x7fff001fedc9 = t719;
    *(uint64_t*)0x7fff001fedc8 = v6876;

    // 0x141714dee: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t720;
    *(uint8_t*)0x7fff001fed8e = t721;
    *(uint8_t*)0x7fff001fed8d = t722;
    *(uint8_t*)0x7fff001fed8c = t723;
    *(uint8_t*)0x7fff001fed8b = t724;
    *(uint8_t*)0x7fff001fed8a = t725;
    *(uint8_t*)0x7fff001fed89 = t726;
    *(uint64_t*)0x7fff001fed88 = v6936;

    // 0x141714e93: mov edi, edx
    *(bytes<0>*)<sym> = t727;

    // 0x141714e95: and edi, r12d
    *(bytes<0>*)<sym> = t728;

    // 0x141714e98: lea ecx, [rdx + r8]
    *(bytes<0>*)<sym> = t729;

    // 0x141714e9c: and ecx, r12d
    *(bytes<0>*)<sym> = t730;

    // 0x141714ea9: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xf8;
    *(uint64_t*)0x7fff001fedb0 = v7127;

    // 0x141714eb4: mov ebx, r8d
    *(bytes<0>*)<sym> = t731;

    // 0x141714eb7: and ebx, r12d
    *(bytes<0>*)<sym> = t732;

    // 0x141714ebd: cmp edi, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x141714ec3: lea r15d, [r10 + rsi]
    *(bytes<0>*)<sym> = t734;

    // 0x141714ec7: add r8d, r15d
    *(bytes<0>*)<sym> = t735;

    // 0x141714ed4: and eax, r12d
    *(bytes<0>*)<sym> = t736;

    // 0x141714ede: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7220;

    // 0x141714ee9: mov r11d, r9d
    *(bytes<0>*)<sym> = t737;

    // 0x141714eec: and r11d, r12d
    *(bytes<0>*)<sym> = t738;

    // 0x141714ef1: cmp ebx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x141714efa: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t740;

    // 0x141714f05: mov ebx, r8d
    *(bytes<0>*)<sym> = t741;

    // 0x141714f08: and ebx, r10d
    *(bytes<0>*)<sym> = t742;

    // 0x141714f0b: or ebx, edi
    *(bytes<0>*)<sym> = t743;

    // 0x141714f0d: add ebx, esi
    *(bytes<0>*)<sym> = t744;

    // 0x141714f0f: add r9d, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x141714f29: and eax, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x141714f3a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7365;

    // 0x141714f42: xor edx, esi
    *(bytes<0>*)<sym> = t747;

    // 0x141714f44: cmp r11d, eax
    *(bytes<0>*)<sym> = t748;

    // 0x141714f65: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t749;

    // 0x141714f75: movzx eax, bl
    *(bytes<0>*)<sym> = t750;
    *(bytes<0>*)<sym> = t751;

    // 0x141714ff6: movzx r8d, cl
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x14171504a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t754;
    *(uint8_t*)0x7fff001fee26 = t755;
    *(uint8_t*)0x7fff001fee25 = t756;
    *(uint8_t*)0x7fff001fee24 = t757;
    *(uint8_t*)0x7fff001fee23 = t758;
    *(uint8_t*)0x7fff001fee22 = t759;
    *(uint8_t*)0x7fff001fee21 = t760;
    *(uint64_t*)0x7fff001fee20 = v7686;

    // 0x14171504e: mov ecx, edi
    *(bytes<0>*)<sym> = t761;

    // 0x141715050: and ecx, r12d
    *(bytes<0>*)<sym> = t762;

    // 0x141715053: lea eax, [rdi + r10]
    *(bytes<0>*)<sym> = t763;

    // 0x141715057: and eax, r12d
    *(bytes<0>*)<sym> = t764;

    // 0x141715061: mov r14d, esi
    *(bytes<0>*)<sym> = t765;

    // 0x141715064: and r14d, r12d
    *(bytes<0>*)<sym> = t766;

    // 0x14171506a: cmp ecx, eax
    *(bytes<0>*)<sym> = t767;

    // 0x141715074: add ecx, r10d
    *(bytes<0>*)<sym> = t768;

    // 0x141715077: add esi, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x141715085: and ecx, r12d
    *(bytes<0>*)<sym> = t770;

    // 0x14171508f: mov r9d, esi
    *(bytes<0>*)<sym> = t771;

    // 0x141715092: and r9d, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x141715097: cmp r14d, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x14171509f: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t774;

    // 0x1417150a9: mov r14d, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x1417150ac: and r14d, r10d
    *(bytes<0>*)<sym> = t776;

    // 0x1417150af: or r14d, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x1417150b2: add r14d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t778;

    // 0x1417150c3: add esi, r14d
    *(bytes<0>*)<sym> = t779;

    // 0x1417150c6: and r12d, esi
    *(bytes<0>*)<sym> = t780;

    // 0x1417150d4: xor edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t781;

    // 0x1417150d7: cmp r9d, r12d
    *(bytes<0>*)<sym> = t782;

    // 0x1417150e5: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t783;
    *(uint8_t*)0x7fff001fee46 = t784;
    *(uint8_t*)0x7fff001fee45 = t785;
    *(uint8_t*)0x7fff001fee44 = t786;
    *(uint8_t*)0x7fff001fee43 = t787;
    *(uint8_t*)0x7fff001fee42 = t788;
    *(uint8_t*)0x7fff001fee41 = t789;
    *(uint64_t*)0x7fff001fee40 = v7956;

    // 0x1417150ec: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t790;
    *(uint8_t*)0x7fff001fee4e = t791;
    *(uint8_t*)0x7fff001fee4d = t792;
    *(uint8_t*)0x7fff001fee4c = t793;
    *(uint8_t*)0x7fff001fee4b = t794;
    *(uint8_t*)0x7fff001fee4a = t795;
    *(uint8_t*)0x7fff001fee49 = t796;
    *(uint64_t*)0x7fff001fee48 = v7969;

    // 0x1417150f4: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t797;
    *(uint8_t*)0x7fff001fee76 = t798;
    *(uint8_t*)0x7fff001fee75 = t799;
    *(uint8_t*)0x7fff001fee74 = t800;
    *(uint8_t*)0x7fff001fee73 = t801;
    *(uint8_t*)0x7fff001fee72 = t802;
    *(uint8_t*)0x7fff001fee71 = t803;
    *(uint64_t*)0x7fff001fee70 = v7982;

    // 0x1417150ff: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t804;
    *(uint8_t*)0x7fff001fee96 = t805;
    *(uint8_t*)0x7fff001fee95 = t806;
    *(uint8_t*)0x7fff001fee94 = t807;
    *(uint8_t*)0x7fff001fee93 = t808;
    *(uint8_t*)0x7fff001fee92 = t809;
    *(uint8_t*)0x7fff001fee91 = t810;
    *(uint64_t*)0x7fff001fee90 = v7995;

    // 0x141715103: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7533;

    // 0x141715111: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t811;
    *(uint8_t*)0x7fff001fef2e = t812;
    *(uint8_t*)0x7fff001fef2d = t813;
    *(uint8_t*)0x7fff001fef2c = t814;
    *(uint8_t*)0x7fff001fef2b = t815;
    *(uint8_t*)0x7fff001fef2a = t816;
    *(uint8_t*)0x7fff001fef29 = t817;
    *(uint64_t*)0x7fff001fef28 = v8019;

    // 0x141715118: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7629;

    // 0x141715127: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t818;

    // 0x141715138: movzx ecx, cl
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x14171517b: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t821;
    *(uint8_t*)0x7fff001fef66 = t822;
    *(uint8_t*)0x7fff001fef65 = t823;
    *(uint8_t*)0x7fff001fef64 = t824;
    *(uint8_t*)0x7fff001fef63 = t825;
    *(uint8_t*)0x7fff001fef62 = t826;
    *(uint8_t*)0x7fff001fef61 = t827;
    *(uint64_t*)0x7fff001fef60 = v8162;

    // 0x1417151e2: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8284;

    // 0x14171523d: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v8394;

    // 0x1417152f7: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t828;
    *(uint8_t*)0x7fff001fefde = t829;
    *(uint8_t*)0x7fff001fefdd = t830;
    *(uint8_t*)0x7fff001fefdc = t831;
    *(uint8_t*)0x7fff001fefdb = t832;
    *(uint8_t*)0x7fff001fefda = t833;
    *(uint8_t*)0x7fff001fefd9 = t834;
    *(uint64_t*)0x7fff001fefd8 = v8607;

    // 0x141715308: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xac;
    *(uint8_t*)0x7fff001fefe6 = 0x5e;
    *(uint8_t*)0x7fff001fefe5 = 0x58;
    *(uint8_t*)0x7fff001fefe4 = 0x20;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0x26;
    *(uint64_t*)0x7fff001fefe0 = v8626;

    // 0x141715319: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8639;

    // 0x141715334: mov qword ptr [r11 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t835;
    *(uint8_t*)0x7fff001feff6 = t836;
    *(uint8_t*)0x7fff001feff5 = t837;
    *(uint8_t*)0x7fff001feff4 = t838;
    *(uint8_t*)0x7fff001feff3 = t839;
    *(uint8_t*)0x7fff001feff2 = t840;
    *(uint8_t*)0x7fff001feff1 = t841;
    *(uint64_t*)0x7fff001feff0 = v8662;

    // 0x140409076: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x14040907b;

    // 0x140409083: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x140409087;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t842;
    *(uint8_t*)0x7fff001feff6 = t843;
    *(uint8_t*)0x7fff001feff5 = t844;
    *(uint8_t*)0x7fff001feff4 = t845;
    *(uint8_t*)0x7fff001feff3 = t846;
    *(uint8_t*)0x7fff001feff2 = t847;
    *(uint8_t*)0x7fff001feff1 = t848;
    *(uint64_t*)0x7fff001feff0 = v8943;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t849;
    *(uint8_t*)0x7fff001fefee = t850;
    *(uint8_t*)0x7fff001fefed = t851;
    *(uint8_t*)0x7fff001fefec = t852;
    *(uint8_t*)0x7fff001fefeb = t853;
    *(uint8_t*)0x7fff001fefea = t854;
    *(uint8_t*)0x7fff001fefe9 = t855;
    *(uint64_t*)0x7fff001fefe8 = v8973;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xeeaac18776152aa4: add byte ptr [rax], al
    *(uint8_t*)0xd3ab0edbe334e108 = 0x18;
```
