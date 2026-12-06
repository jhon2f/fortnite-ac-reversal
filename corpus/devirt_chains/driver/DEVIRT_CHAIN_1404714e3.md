# Devirtualized pseudocode — chain driver_1404714e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404714e3` |
| seed | `0x384afeef79e84131` |
| insns_emulated | `1355` |
| expected_insns | `1210` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1170 |
| raw mem_writes | 1940 |
| stmts after lifting | 3110 |
| constant-only writes before fold | 1545 |
| constant-only writes after fold  | 1545 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 875 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3156 * v3154)
    t2 = (v3164 ^ v3162)
    t3 = (v3168 * v3162)
    t4 = (v3179 >> 0x3c)
    t5 = (v3188 >> 0x20)
    t6 = (v3190 >> (zext<64>(extract<7:0>(v3181)) & 0x3f))
    t7 = (v3197 ^ v3175)
    t8 = (v3204 * v3162)
    t9 = (v3217 ^ v3215)
   t10 = (v3219 * v3215)
   t11 = (v3230 >> 0x3c)
   t12 = (v3239 >> 0x20)
   t13 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t14 = (v3257 ^ v3255)
   t15 = (v3272 * v3255)
   t16 = (v3283 >> 0x3c)
   t17 = (v3292 >> 0x20)
   t18 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t19 = (v3248 ^ v3226)
   t20 = (v3308 * v3215)
   t21 = (v3301 ^ v3279)
   t22 = (v3319 * v3255)
   t23 = (v3332 ^ v3330)
   t24 = (v3334 * v3330)
   t25 = (v3345 >> 0x3c)
   t26 = (v3354 >> 0x20)
   t27 = (v3356 >> (zext<64>(extract<7:0>(v3347)) & 0x3f))
   t28 = (v3363 ^ v3341)
   t29 = (v3370 * v3330)
   t30 = (v3211 ^ v3315)
   t31 = (v3326 ^ v3315)
   t32 = (v3377 ^ v3315)
   t33 = (v3426 ^ v3419)
   t34 = (v3439 ^ v3412)
   t35 = (v3452 ^ v3405)
   t36 = (v3467 ^ v3465)
   t37 = (v3469 * v3465)
   t38 = (v3480 >> 0x3c)
   t39 = (v3489 >> 0x20)
   t40 = (v3491 >> (zext<64>(extract<7:0>(v3482)) & 0x3f))
   t41 = (v3498 ^ v3476)
   t42 = (v3505 * v3465)
   t43 = (v3518 ^ v3516)
   t44 = (v3522 * v3516)
   t45 = (v3533 >> 0x3c)
   t46 = (v3542 >> 0x20)
   t47 = (v3544 >> (zext<64>(extract<7:0>(v3535)) & 0x3f))
   t48 = (v3551 ^ v3529)
   t49 = (v3558 * v3516)
   t50 = (v3512 ^ v3565)
   t51 = concat(extract<63:8>(v3578), ((v3595 == 1) ? 0x1 : 0x0))
   t52 = (v3601 ^ v3599)
   t53 = (v3616 * v3599)
   t54 = (v3627 >> 0x3c)
   t55 = (v3636 >> 0x20)
   t56 = (v3638 >> (zext<64>(extract<7:0>(v3629)) & 0x3f))
   t57 = (v3645 ^ v3623)
   t58 = (v3652 * v3599)
   t59 = (v3659 ^ v3585)
   t60 = concat(extract<63:8>(v3623), ((v3691 == 1) ? 0x1 : 0x0))
   t61 = (v3603 ^ v3695)
   t62 = (v3697 * v3695)
   t63 = (v3708 >> 0x3c)
   t64 = (v3717 >> 0x20)
   t65 = (v3719 >> (zext<64>(extract<7:0>(v3710)) & 0x3f))
   t66 = (v3726 ^ v3704)
   t67 = (v3733 * v3695)
   t68 = (v3740 ^ v3670)
   t69 = concat(0x172c9538a33896, ((v3759 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v3763)
   t71 = concat(extract<63:8>(v3764), (((v3691 == 1) ? 0x1 : 0x0) & ((v3595 == 1) ? 0x1 : 0x0)))
   t72 = concat(extract<63:8>(v3764), ((((v3691 == 1) ? 0x1 : 0x0) & ((v3595 == 1) ? 0x1 : 0x0)) & ((v3759 == 1) ? 0x1 : 0x0)))
   t73 = concat(0x172c9538a33896, (((v3759 == 1) ? 0x1 : 0x0) & ((v3691 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x172c9538a33896, ((((v3759 == 1) ? 0x1 : 0x0) & ((v3691 == 1) ? 0x1 : 0x0)) & ((v3595 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v3822)
   t76 = zext<?>(v3825)
   t77 = zext<?>(v3833)
   t78 = (v3454 | v3428)
   t79 = zext<?>(v3860)
   t80 = zext<?>(v3863)
   t81 = concat(extract<63:8>(v3864), 0x1a)
   t82 = concat(extract<63:8>(v3704), 0x0)
   t83 = (v3852 | v3441)
   t84 = concat(0x0, ((v3900 == 0) ? 0x1 : 0x0))
   t85 = zext<?>(v3911)
   t86 = concat(0x0, (((v3900 == 0) ? 0x1 : 0x0) & 0x1a))
   t87 = zext<?>(v3922)
   t88 = zext<?>(v3927)
   t89 = (v3935 * v3928)
   t90 = (v3943 * v3941)
   t91 = extract<127:64>((zext<?>(v3943) * 0x979c5d7f6cd0837c))
   t92 = (v3952 | v3937)
   t93 = (v3961 * v3928)
   t94 = (v3969 * v3967)
   t95 = extract<127:64>((zext<?>(v3969) * 0xf4e78afbf40034ec))
   t96 = (v3972 | v3963)
   t97 = (v3971 + v3983)
   t98 = ((v4004 + v3976) + zext<?>(v3987))
   t99 = (v4025 + v3950)
  t100 = ((v4046 + v3954) + zext<?>(v4029))
  t101 = (v4080 | v4067)
  t102 = (v3923 | v4082)
  t103 = (v4118 * v4100)
  t104 = (v4124 + v4120)
  t105 = (v4136 * v4100)
  t106 = (v4142 + v4138)
  t107 = (v4154 * v4100)
  t108 = (v4160 + v4156)
  t109 = (v4172 * v4100)
  t110 = (v4178 + v4174)
  t111 = (v4134 * v2054)
  t112 = (v4152 * v2057)
  t113 = (v4170 * v2403)
  t114 = (v4180 * v2059)
  t115 = (v4714 * v4375)
  t116 = (v4716 + v4720)
  t117 = concat(extract<63:8>(v3912), v3151)
  t118 = (v5052 ^ v5048)
  t119 = (v5054 * v5048)
  t120 = (v5065 >> 0x3c)
  t121 = (v5074 >> 0x20)
  t122 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
  t123 = (v5092 ^ v5090)
  t124 = (v5094 * v5090)
  t125 = (v5105 >> 0x3c)
  t126 = (v5114 >> 0x20)
  t127 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t128 = (v5083 ^ v5061)
  t129 = (v5130 * v5048)
  t130 = (v5123 ^ v5101)
  t131 = (v5141 * v5090)
  t132 = (v5148 ^ v5137)
  t133 = (v5159 ^ v5152)
  t134 = (v5170 ^ v5168)
  t135 = (v5172 * v5168)
  t136 = (v5183 >> 0x3c)
  t137 = (v5192 >> 0x20)
  t138 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
  t139 = (v5201 ^ v5179)
  t140 = (v5208 * v5168)
  t141 = (v5215 ^ v5137)
  t142 = (v5226 ^ v5219)
  t143 = (v5286 * v5288)
  t144 = (v5228 | v5161)
  t145 = concat(0x0, ((v5306 == 1) ? 0x1 : 0x0))
  t146 = (v5335 ^ v5333)
  t147 = (v5337 * v5333)
  t148 = (v5348 >> 0x3c)
  t149 = (v5357 >> 0x20)
  t150 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t151 = (v5366 ^ v5344)
  t152 = (v5395 * v5333)
  t153 = (v5402 ^ v5137)
  t154 = concat(0x0, ((v5428 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5462)
  t156 = (v5288 - v5497)
  t157 = (v5522 * v5507)
  t158 = (v5530 + v5526)
  t159 = (v5050 ^ v5838)
  t160 = (v5840 * v5838)
  t161 = (v5851 >> 0x3c)
  t162 = (v5860 >> 0x20)
  t163 = (v5862 >> (zext<64>(extract<7:0>(v5853)) & 0x3f))
  t164 = (v5869 ^ v5847)
  t165 = (v5889 ^ v5885)
  t166 = (v5891 * v5885)
  t167 = (v5902 >> 0x3c)
  t168 = (v5911 >> 0x20)
  t169 = (v5913 >> (zext<64>(extract<7:0>(v5904)) & 0x3f))
  t170 = (v5883 * v5838)
  t171 = (v5927 ^ v5137)
  t172 = (v5920 ^ v5898)
  t173 = (v5949 * v5885)
  t174 = (v5962 ^ v5960)
  t175 = (v5966 * v5960)
  t176 = (v5977 >> 0x3c)
  t177 = (v5986 >> 0x20)
  t178 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
  t179 = (v5995 ^ v5973)
  t180 = (v6002 * v5960)
  t181 = (v6013 + v5542)
  t182 = (v6026 * v5463)
  t183 = (v5542 - v6056)
  t184 = (v6107 + v5931)
  t185 = (v6109 * v5463)
  t186 = (v6143 - v6117)
  t187 = (v5956 ^ v6009)
  t188 = (v6164 ^ v6157)
  t189 = concat(extract<63:8>(v5887), ((v6171 == 1) ? 0x1 : 0x0))
  t190 = (v6194 ^ v6190)
  t191 = (v6196 * v6190)
  t192 = (v6207 >> 0x3c)
  t193 = (v6216 >> 0x20)
  t194 = (v6218 >> (zext<64>(extract<7:0>(v6209)) & 0x3f))
  t195 = (v6225 ^ v6203)
  t196 = (v6232 * v6190)
  t197 = (v6239 ^ v6009)
  t198 = (v6250 ^ v6243)
  t199 = concat(extract<63:8>(v5964), ((v6257 == 1) ? 0x1 : 0x0))
  t200 = (v6278 ^ v6276)
  t201 = (v6280 * v6276)
  t202 = (v6291 >> 0x3c)
  t203 = (v6300 >> 0x20)
  t204 = (v6302 >> (zext<64>(extract<7:0>(v6293)) & 0x3f))
  t205 = (v6309 ^ v6287)
  t206 = (v6316 * v6276)
  t207 = (v6323 ^ v6009)
  t208 = (v6334 ^ v6327)
  t209 = concat(0xf8dfdc7dc1b5c6, ((v6341 == 1) ? 0x1 : 0x0))
  t210 = (v6362 ^ v6360)
  t211 = (v6364 * v6360)
  t212 = (v6375 >> 0x3c)
  t213 = (v6384 >> 0x20)
  t214 = (v6386 >> (zext<64>(extract<7:0>(v6377)) & 0x3f))
  t215 = (v6393 ^ v6371)
  t216 = (v6430 * v6360)
  t217 = (v6437 ^ v6009)
  t218 = (v6153 + v6117)
  t219 = (v6441 - v6448)
  t220 = (v6464 + v6456)
  t221 = concat(extract<63:8>(v5964), (((v6257 == 1) ? 0x1 : 0x0) & ((v6171 == 1) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v5964), ((((v6257 == 1) ? 0x1 : 0x0) & ((v6171 == 1) ? 0x1 : 0x0)) & ((v6341 == 1) ? 0x1 : 0x0)))
  t223 = zext<?>(v6489)
  t224 = zext<?>(v6492)
  t225 = (v6466 * v6493)
  t226 = (v6500 + v6448)
  t227 = (v6514 * v6516)
  t228 = (v6518 * v4100)
  t229 = (v6522 + v6526)
  t230 = (v6526 ^ v6547)
  t231 = (v6549 * v6547)
  t232 = (v6560 >> 0x3c)
  t233 = (v6569 >> 0x20)
  t234 = (v6571 >> (zext<64>(extract<7:0>(v6562)) & 0x3f))
  t235 = (v6578 ^ v6556)
  t236 = (v6585 * v6547)
  t237 = (v6592 ^ v3315)
  t238 = (v6629 - v6506)
  t239 = (v6603 - v6506)
  t240 = (v6647 - v6641)
  t241 = (v6665 ^ v6663)
  t242 = (v6667 * v6663)
  t243 = (v6678 >> 0x3c)
  t244 = (v6687 >> 0x20)
  t245 = (v6689 >> (zext<64>(extract<7:0>(v6680)) & 0x3f))
  t246 = (v6703 + v6655)
  t247 = (v6696 ^ v6674)
  t248 = (v6713 * v6663)
  t249 = (v6720 ^ v3585)
  t250 = concat(extract<63:8>(v6655), ((v3446 == 1) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v6655), (((v3446 == 1) ? 0x1 : 0x0) & ((v3459 == 1) ? 0x1 : 0x0)))
  t252 = concat(extract<63:8>(v6655), ((((v3446 == 1) ? 0x1 : 0x0) & ((v3459 == 1) ? 0x1 : 0x0)) & ((v3433 == 1) ? 0x1 : 0x0)))
  t253 = zext<?>(v6748)
  t254 = zext<?>(v6751)
  t255 = (v6705 * v6752)
  t256 = (v6641 + v6759)
  t257 = (v6776 + v6506)
  t258 = (v6786 - v6506)
  t259 = (v6788 - v6641)
  t260 = (v6796 - v6759)
  t261 = (v6812 - v6778)
  t262 = (v6804 - v6824)
  t263 = (v6836 + v6828)
  t264 = (v6778 + v4254)
  t265 = (v6846 + v6824)
  t266 = (v6862 + v6854)
  t267 = (v6838 * v6872)
  t268 = (v6864 + v6874)
  t269 = (v6899 - v6903)
  t270 = (v6913 + v6905)
  t271 = (v6903 + v6925)
  t272 = (v6937 - v6929)
  t273 = (v6939 * v6504)
  t274 = (v6929 + v6958)
  t275 = (v6958 + v6925)
  t276 = (v6980 | v6645)
  t277 = (v7023 - v6962)
  t278 = (v7030 * v6982)
  t279 = (v6978 - v6962)
  t280 = (v6962 + v7038)
  t281 = (v7053 - v7038)
  t282 = (v6970 + v7038)
  t283 = (v7061 + v7085)
  t284 = (v7077 + v7085)
  t285 = -(v7097)
  t286 = (v7105 * v6872)
  t287 = (v7113 + v7089)
  t288 = (v7169 - v7171)
  t289 = (v7171 + v7181)
  t290 = (v7195 - v7185)
  t291 = (v7210 + v7202)
  t292 = (v7212 * v6504)
  t293 = (v7185 + v7220)
  t294 = (v7220 + v7181)
  t295 = (v7240 - v7224)
  t296 = (v7242 * v6982)
  t297 = (v7254 - v7224)
  t298 = (v7224 + v7250)
  t299 = (v7256 - v7250)
  t300 = (v7232 + v7250)
  t301 = (v7264 + v7288)
  t302 = (v7280 + v7288)
  t303 = -(v7300)
  t304 = (v7308 * v6872)
  t305 = (v7316 + v7292)
  t306 = (v7328 | v6166)
  t307 = concat(extract<63:8>(v7292), 0x0)
  t308 = concat(extract<63:8>(v6982), 0x1a)
  t309 = (v7330 | v6336)
  t310 = concat(extract<63:8>(v7348), ((v7353 == 0) ? 0x1 : 0x0))
  t311 = concat(extract<63:8>(v7348), (((v7353 == 0) ? 0x1 : 0x0) & 0x1a))
  t312 = (v7371 | v6989)
  t313 = zext<?>(v7381)
  t314 = (v7373 | v7382)
  t315 = (v7384 | v6752)
  t316 = (v7400 * v7391)
  t317 = (v7404 + v5584)
  t318 = concat(extract<63:8>(v7674), 0x0)
  t319 = (v7740 - v7733)
  t320 = (v7742 * v7750)
  t321 = (v7752 + v7733)
  t322 = (v7858 | v6125)
  t323 = (v7897 * v6982)
  t324 = -(v7913)
  t325 = (v7927 * v4082)
  t326 = (v7963 + v7939)
  t327 = (v7990 * v7750)
  t328 = (v7996 + v7992)
  t329 = (v7998 * v4323)
  t330 = (v8021 - v8023)
  t331 = (v8025 * v7750)
  t332 = (v8033 + v8023)
  t333 = concat(extract<63:8>(v8069), ((v6341 == 1) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v8069), (((v6341 == 1) ? 0x1 : 0x0) & ((v6171 == 1) ? 0x1 : 0x0)))
  t335 = concat(extract<63:8>(v8069), ((((v6341 == 1) ? 0x1 : 0x0) & ((v6171 == 1) ? 0x1 : 0x0)) & ((v6257 == 1) ? 0x1 : 0x0)))
  t336 = zext<?>(v8134)
  t337 = zext<?>(v8137)
  t338 = zext<?>(v8145)
  t339 = (v8098 * v8146)
  t340 = (v8086 * v8146)
  t341 = (v8171 + zext<?>(v8165))
  t342 = concat(extract<63:8>(v8146), ((v3459 == 1) ? 0x1 : 0x0))
  t343 = concat(extract<63:8>(v8146), (((v3459 == 1) ? 0x1 : 0x0) & ((v3433 == 1) ? 0x1 : 0x0)))
  t344 = concat(extract<63:8>(v8146), ((((v3459 == 1) ? 0x1 : 0x0) & ((v3433 == 1) ? 0x1 : 0x0)) & ((v3446 == 1) ? 0x1 : 0x0)))
  t345 = zext<?>(v8200)
  t346 = zext<?>(v8203)
  t347 = zext<?>(v8211)
  t348 = -(v8254)
  t349 = -((v8173 + zext<?>(v8258)))
  t350 = -(v8157)
  t351 = -((v8173 + zext<?>(v8276)))
  t352 = (v8282 * v8212)
  t353 = (v8274 * v8212)
  t354 = (v8163 + v8294)
  t355 = ((v8175 + v8290) + zext<?>(v8300))
  t356 = (v8256 - v8294)
  t357 = (v8322 - (v8290 + zext<?>(v8316)))
  t358 = (v8324 * v8332)
  t359 = (v8314 * v8332)
  t360 = (v8338 + v8298)
  t361 = ((v8334 + v8306) + zext<?>(v8344))
  t362 = (v8404 + v6071)
  t363 = (v8412 * v7860)
  t364 = (v5546 + v6071)
  t365 = (v8424 - v8420)
  t366 = (v8426 * v6982)
  t367 = (v8447 + v5542)
  t368 = (v8455 - v8463)
  t369 = (v8465 - v8420)
  t370 = (v8473 - v8434)
  t371 = (v8489 + v8481)
  t372 = (v8420 + v8463)
  t373 = (v8507 + v4414)
  t374 = (v8517 * v8509)
  t375 = (v8523 - v8499)
  t376 = (v8519 + v8499)
  t377 = (v8525 - v8434)
  t378 = (v8533 + v8434)
  t379 = (v8541 - v8559)
  t380 = (v8549 + v8559)
  t381 = (v8563 * v8579)
  t382 = (v8571 + v8581)
  t383 = (v8671 * v8679)
  t384 = (v8685 - v8681)
  t385 = (v8697 + v8681)
  t386 = (v8709 - v8701)
  t387 = (v8719 + v8711)
  t388 = (v8721 * v8729)
  t389 = (v6724 - v8701)
  t390 = (v8735 - v8731)
  t391 = (v8751 + v8743)
  t392 = (v8701 + v8657)
  t393 = (v8761 + v8731)
  t394 = (v8777 + v8769)
  t395 = (v8753 * v8579)
  t396 = (v8779 + v8787)
  t397 = (v8812 + v5931)
  t398 = (v8839 * v8679)
  t399 = (v8845 * v8679)
  t400 = (v8851 + v8847)
  t401 = (v8847 - v8861)
  t402 = (v8873 + v8865)
  t403 = (v8875 * v6504)
  t404 = (v8865 - v8883)
  t405 = (v8895 + v8887)
  t406 = (v8887 - v8905)
  t407 = (v8909 + v8917)
  t408 = (v8919 * v8729)
  t409 = (v8909 - v8921)
  t410 = (v8933 + v8925)
  t411 = (v8925 - v8943)
  t412 = (v8947 + v8917)
  t413 = (v8955 * v8579)
  t414 = (v8841 + v4308)
  t415 = (v8967 + v8861)
  t416 = (v8975 + v8883)
  t417 = (v8983 + v8905)
  t418 = (v8991 + v8921)
  t419 = (v8999 + v8943)
  t420 = (v9007 + v8963)
  t421 = (v9023 + v9015)
  t422 = (v9025 + v6878)
  t423 = zext<?>(v9121)
  t424 = (v9341 * v9339)
  t425 = (v9347 >> 0x20)
  t426 = (v9356 >> 0x3c)
  t427 = (v9349 >> (zext<64>(extract<7:0>(v9358)) & 0x3f))
  t428 = (v9365 ^ v9343)
  t429 = (v9374 * v9339)
  t430 = (v9381 ^ v9337)
  t431 = (v9392 * v9385)
  t432 = (v9398 ^ v9394)
  t433 = concat(extract<63:8>(v9400), 0x0)
  t434 = concat(extract<63:8>(v9400), 0x8)
  t435 = extract<63:56>(v2048)
  t436 = extract<55:48>(v2048)
  t437 = extract<47:40>(v2048)
  t438 = extract<39:32>(v2048)
  t439 = extract<31:24>(v2048)
  t440 = extract<23:16>(v2048)
  t441 = extract<15:8>(v2048)
  t442 = extract<63:56>(v2050)
  t443 = extract<55:48>(v2050)
  t444 = extract<47:40>(v2050)
  t445 = extract<39:32>(v2050)
  t446 = extract<31:24>(v2050)
  t447 = extract<23:16>(v2050)
  t448 = extract<15:8>(v2050)
  t449 = extract<63:56>(v2054)
  t450 = extract<55:48>(v2054)
  t451 = extract<47:40>(v2054)
  t452 = extract<39:32>(v2054)
  t453 = extract<31:24>(v2054)
  t454 = extract<23:16>(v2054)
  t455 = extract<15:8>(v2054)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2056)
  t464 = extract<55:48>(v2056)
  t465 = extract<47:40>(v2056)
  t466 = extract<39:32>(v2056)
  t467 = extract<31:24>(v2056)
  t468 = extract<23:16>(v2056)
  t469 = extract<15:8>(v2056)
  t470 = extract<63:56>(v2051)
  t471 = extract<55:48>(v2051)
  t472 = extract<47:40>(v2051)
  t473 = extract<39:32>(v2051)
  t474 = extract<31:24>(v2051)
  t475 = extract<23:16>(v2051)
  t476 = extract<15:8>(v2051)
  t477 = extract<63:56>(v2053)
  t478 = extract<55:48>(v2053)
  t479 = extract<47:40>(v2053)
  t480 = extract<39:32>(v2053)
  t481 = extract<31:24>(v2053)
  t482 = extract<23:16>(v2053)
  t483 = extract<15:8>(v2053)
  t484 = extract<63:56>(v2055)
  t485 = extract<55:48>(v2055)
  t486 = extract<47:40>(v2055)
  t487 = extract<39:32>(v2055)
  t488 = extract<31:24>(v2055)
  t489 = extract<23:16>(v2055)
  t490 = extract<15:8>(v2055)
  t491 = extract<63:56>(v2057)
  t492 = extract<55:48>(v2057)
  t493 = extract<47:40>(v2057)
  t494 = extract<39:32>(v2057)
  t495 = extract<31:24>(v2057)
  t496 = extract<23:16>(v2057)
  t497 = extract<15:8>(v2057)
  t498 = extract<63:56>(v2403)
  t499 = extract<55:48>(v2403)
  t500 = extract<47:40>(v2403)
  t501 = extract<39:32>(v2403)
  t502 = extract<31:24>(v2403)
  t503 = extract<23:16>(v2403)
  t504 = extract<15:8>(v2403)
  t505 = extract<63:56>(v2059)
  t506 = extract<55:48>(v2059)
  t507 = extract<47:40>(v2059)
  t508 = extract<39:32>(v2059)
  t509 = extract<31:24>(v2059)
  t510 = extract<23:16>(v2059)
  t511 = extract<15:8>(v2059)
  t512 = extract<63:56>(v2049)
  t513 = extract<55:48>(v2049)
  t514 = extract<47:40>(v2049)
  t515 = extract<39:32>(v2049)
  t516 = extract<31:24>(v2049)
  t517 = extract<23:16>(v2049)
  t518 = extract<15:8>(v2049)
  t519 = extract<63:56>(v3166)
  t520 = extract<55:48>(v3166)
  t521 = extract<47:40>(v3166)
  t522 = extract<39:32>(v3166)
  t523 = extract<31:24>(v3166)
  t524 = extract<23:16>(v3166)
  t525 = extract<15:8>(v3166)
  t526 = extract<63:56>(v3315)
  t527 = extract<55:48>(v3315)
  t528 = extract<47:40>(v3315)
  t529 = extract<39:32>(v3315)
  t530 = extract<31:24>(v3315)
  t531 = extract<23:16>(v3315)
  t532 = extract<15:8>(v3315)
  t533 = ((v3433 == 1) ? 0x1 : 0x0)
  t534 = ((v3446 == 1) ? 0x1 : 0x0)
  t535 = ((v3459 == 1) ? 0x1 : 0x0)
  t536 = (v3578 - v3587)
  t537 = extract<63:56>(v3520)
  t538 = extract<55:48>(v3520)
  t539 = extract<47:40>(v3520)
  t540 = extract<39:32>(v3520)
  t541 = extract<31:24>(v3520)
  t542 = extract<23:16>(v3520)
  t543 = extract<15:8>(v3520)
  t544 = extract<63:56>(v3585)
  t545 = extract<55:48>(v3585)
  t546 = extract<47:40>(v3585)
  t547 = extract<39:32>(v3585)
  t548 = extract<31:24>(v3585)
  t549 = extract<23:16>(v3585)
  t550 = extract<15:8>(v3585)
  t551 = (v3663 - v3683)
  t552 = (v3744 - v3751)
  t553 = extract<31:0>(v3693)
  t554 = ((((v3759 == 1) ? 0x1 : 0x0) & ((v3691 == 1) ? 0x1 : 0x0)) & ((v3595 == 1) ? 0x1 : 0x0))
  t555 = zext<?>(v3821)
  t556 = (v3822 & 0x1)
  t557 = (v3825 | 0x1)
  t558 = extract<63:56>(v3834)
  t559 = extract<55:48>(v3834)
  t560 = extract<47:40>(v3834)
  t561 = extract<39:32>(v3834)
  t562 = extract<31:24>(v3833)
  t563 = extract<23:16>(v3833)
  t564 = extract<15:8>(v3833)
  t565 = ((((v3691 == 1) ? 0x1 : 0x0) & ((v3595 == 1) ? 0x1 : 0x0)) & ((v3759 == 1) ? 0x1 : 0x0))
  t566 = zext<?>(v3859)
  t567 = (v3860 & 0x1)
  t568 = extract<63:56>(v3864)
  t569 = extract<55:48>(v3864)
  t570 = extract<47:40>(v3864)
  t571 = extract<39:32>(v3864)
  t572 = extract<31:24>(v3863)
  t573 = extract<23:16>(v3863)
  t574 = extract<15:8>(v3863)
  t575 = extract<31:0>(v3886)
  t576 = (((v3900 == 0) ? 0x1 : 0x0) & 0x1a)
  t577 = zext<?>(v3921)
  t578 = (v3922 | v3833)
  t579 = extract<63:56>(v3985)
  t580 = extract<55:48>(v3985)
  t581 = extract<47:40>(v3985)
  t582 = extract<39:32>(v3985)
  t583 = extract<31:24>(v3985)
  t584 = extract<23:16>(v3985)
  t585 = extract<15:8>(v3985)
  t586 = extract<63:56>(v4006)
  t587 = extract<55:48>(v4006)
  t588 = extract<47:40>(v4006)
  t589 = extract<39:32>(v4006)
  t590 = extract<31:24>(v4006)
  t591 = extract<23:16>(v4006)
  t592 = extract<15:8>(v4006)
  t593 = extract<63:56>(v4027)
  t594 = extract<55:48>(v4027)
  t595 = extract<47:40>(v4027)
  t596 = extract<39:32>(v4027)
  t597 = extract<31:24>(v4027)
  t598 = extract<23:16>(v4027)
  t599 = extract<15:8>(v4027)
  t600 = extract<63:56>(v4048)
  t601 = extract<55:48>(v4048)
  t602 = extract<47:40>(v4048)
  t603 = extract<39:32>(v4048)
  t604 = extract<31:24>(v4048)
  t605 = extract<23:16>(v4048)
  t606 = extract<15:8>(v4048)
  t607 = extract<63:56>(v4082)
  t608 = extract<55:48>(v4082)
  t609 = extract<47:40>(v4082)
  t610 = extract<39:32>(v4082)
  t611 = extract<31:24>(v4082)
  t612 = extract<23:16>(v4082)
  t613 = extract<15:8>(v4082)
  t614 = extract<63:56>(v4100)
  t615 = extract<55:48>(v4100)
  t616 = extract<47:40>(v4100)
  t617 = extract<39:32>(v4100)
  t618 = extract<31:24>(v4100)
  t619 = extract<23:16>(v4100)
  t620 = extract<15:8>(v4100)
  t621 = extract<63:56>(v4192)
  t622 = extract<55:48>(v4192)
  t623 = extract<47:40>(v4192)
  t624 = extract<39:32>(v4192)
  t625 = extract<31:24>(v4192)
  t626 = extract<23:16>(v4192)
  t627 = extract<15:8>(v4192)
  t628 = extract<63:56>(v4207)
  t629 = extract<55:48>(v4207)
  t630 = extract<47:40>(v4207)
  t631 = extract<39:32>(v4207)
  t632 = extract<31:24>(v4207)
  t633 = extract<23:16>(v4207)
  t634 = extract<15:8>(v4207)
  t635 = extract<63:56>(v4222)
  t636 = extract<55:48>(v4222)
  t637 = extract<47:40>(v4222)
  t638 = extract<39:32>(v4222)
  t639 = extract<31:24>(v4222)
  t640 = extract<23:16>(v4222)
  t641 = extract<15:8>(v4222)
  t642 = extract<63:56>(v4239)
  t643 = extract<55:48>(v4239)
  t644 = extract<47:40>(v4239)
  t645 = extract<39:32>(v4239)
  t646 = extract<31:24>(v4239)
  t647 = extract<23:16>(v4239)
  t648 = extract<15:8>(v4239)
  t649 = extract<63:56>(v4267)
  t650 = extract<55:48>(v4267)
  t651 = extract<47:40>(v4267)
  t652 = extract<39:32>(v4267)
  t653 = extract<31:24>(v4267)
  t654 = extract<23:16>(v4267)
  t655 = extract<15:8>(v4267)
  t656 = extract<63:56>(v4293)
  t657 = extract<55:48>(v4293)
  t658 = extract<47:40>(v4293)
  t659 = extract<39:32>(v4293)
  t660 = extract<31:24>(v4293)
  t661 = extract<23:16>(v4293)
  t662 = extract<15:8>(v4293)
  t663 = extract<63:56>(v4310)
  t664 = extract<55:48>(v4310)
  t665 = extract<47:40>(v4310)
  t666 = extract<39:32>(v4310)
  t667 = extract<31:24>(v4310)
  t668 = extract<23:16>(v4310)
  t669 = extract<15:8>(v4310)
  t670 = extract<63:56>(v4323)
  t671 = extract<55:48>(v4323)
  t672 = extract<47:40>(v4323)
  t673 = extract<39:32>(v4323)
  t674 = extract<31:24>(v4323)
  t675 = extract<23:16>(v4323)
  t676 = extract<15:8>(v4323)
  t677 = extract<63:56>(v4336)
  t678 = extract<55:48>(v4336)
  t679 = extract<47:40>(v4336)
  t680 = extract<39:32>(v4336)
  t681 = extract<31:24>(v4336)
  t682 = extract<23:16>(v4336)
  t683 = extract<15:8>(v4336)
  t684 = extract<63:56>(v4375)
  t685 = extract<55:48>(v4375)
  t686 = extract<47:40>(v4375)
  t687 = extract<39:32>(v4375)
  t688 = extract<31:24>(v4375)
  t689 = extract<23:16>(v4375)
  t690 = extract<15:8>(v4375)
  t691 = extract<63:56>(v4730)
  t692 = extract<55:48>(v4730)
  t693 = extract<47:40>(v4730)
  t694 = extract<39:32>(v4730)
  t695 = extract<31:24>(v4730)
  t696 = extract<23:16>(v4730)
  t697 = extract<15:8>(v4730)
  t698 = (v5406 - v5413)
  t699 = (extract<31:0>(v5460) & extract<31:0>(v5331))
  t700 = extract<63:56>(v5507)
  t701 = extract<55:48>(v5507)
  t702 = extract<47:40>(v5507)
  t703 = extract<39:32>(v5507)
  t704 = extract<31:24>(v5507)
  t705 = extract<23:16>(v5507)
  t706 = extract<15:8>(v5507)
  t707 = extract<63:56>(v5931)
  t708 = extract<55:48>(v5931)
  t709 = extract<47:40>(v5931)
  t710 = extract<39:32>(v5931)
  t711 = extract<31:24>(v5931)
  t712 = extract<23:16>(v5931)
  t713 = extract<15:8>(v5931)
  t714 = extract<63:56>(v5542)
  t715 = extract<55:48>(v5542)
  t716 = extract<47:40>(v5542)
  t717 = extract<39:32>(v5542)
  t718 = extract<31:24>(v5542)
  t719 = extract<23:16>(v5542)
  t720 = extract<15:8>(v5542)
  t721 = extract<63:56>(v6026)
  t722 = extract<55:48>(v6026)
  t723 = extract<47:40>(v6026)
  t724 = extract<39:32>(v6026)
  t725 = extract<31:24>(v6026)
  t726 = extract<23:16>(v6026)
  t727 = extract<15:8>(v6026)
  t728 = extract<63:56>(v5463)
  t729 = extract<55:48>(v5463)
  t730 = extract<47:40>(v5463)
  t731 = extract<39:32>(v5463)
  t732 = extract<31:24>(v5462)
  t733 = extract<23:16>(v5462)
  t734 = extract<15:8>(v5462)
  t735 = extract<63:56>(v6056)
  t736 = extract<55:48>(v6056)
  t737 = extract<47:40>(v6056)
  t738 = extract<39:32>(v6056)
  t739 = extract<31:24>(v6056)
  t740 = extract<23:16>(v6056)
  t741 = extract<15:8>(v6056)
  t742 = extract<63:56>(v6071)
  t743 = extract<55:48>(v6071)
  t744 = extract<47:40>(v6071)
  t745 = extract<39:32>(v6071)
  t746 = extract<31:24>(v6071)
  t747 = extract<23:16>(v6071)
  t748 = extract<15:8>(v6071)
  t749 = extract<63:56>((v5546 + v6071))
  t750 = extract<55:48>((v5546 + v6071))
  t751 = extract<47:40>((v5546 + v6071))
  t752 = extract<39:32>((v5546 + v6071))
  t753 = extract<31:24>((v5546 + v6071))
  t754 = extract<23:16>((v5546 + v6071))
  t755 = extract<15:8>((v5546 + v6071))
  t756 = extract<63:56>(v6166)
  t757 = extract<55:48>(v6166)
  t758 = extract<47:40>(v6166)
  t759 = extract<39:32>(v6166)
  t760 = extract<31:24>(v6166)
  t761 = extract<23:16>(v6166)
  t762 = extract<15:8>(v6166)
  t763 = ((v6171 == 1) ? 0x1 : 0x0)
  t764 = extract<63:56>(v6252)
  t765 = extract<55:48>(v6252)
  t766 = extract<47:40>(v6252)
  t767 = extract<39:32>(v6252)
  t768 = extract<31:24>(v6252)
  t769 = extract<23:16>(v6252)
  t770 = extract<15:8>(v6252)
  t771 = ((v6257 == 1) ? 0x1 : 0x0)
  t772 = extract<63:56>(v6336)
  t773 = extract<55:48>(v6336)
  t774 = extract<47:40>(v6336)
  t775 = extract<39:32>(v6336)
  t776 = extract<31:24>(v6336)
  t777 = extract<23:16>(v6336)
  t778 = extract<15:8>(v6336)
  t779 = ((v6341 == 1) ? 0x1 : 0x0)
  t780 = ((((v6257 == 1) ? 0x1 : 0x0) & ((v6171 == 1) ? 0x1 : 0x0)) & ((v6341 == 1) ? 0x1 : 0x0))
  t781 = zext<?>(v6488)
  t782 = (v6489 & 0x1)
  t783 = extract<63:56>(v6528)
  t784 = extract<55:48>(v6528)
  t785 = extract<47:40>(v6528)
  t786 = extract<39:32>(v6528)
  t787 = extract<31:24>(v6528)
  t788 = extract<23:16>(v6528)
  t789 = extract<15:8>(v6528)
  t790 = extract<63:56>(v6596)
  t791 = extract<55:48>(v6596)
  t792 = extract<47:40>(v6596)
  t793 = extract<39:32>(v6596)
  t794 = extract<31:24>(v6596)
  t795 = extract<23:16>(v6596)
  t796 = extract<15:8>(v6596)
  t797 = ((((v3446 == 1) ? 0x1 : 0x0) & ((v3459 == 1) ? 0x1 : 0x0)) & ((v3433 == 1) ? 0x1 : 0x0))
  t798 = zext<?>(v6747)
  t799 = (v6748 & 0x1)
  t800 = extract<63:56>(v6752)
  t801 = extract<55:48>(v6752)
  t802 = extract<47:40>(v6752)
  t803 = extract<39:32>(v6752)
  t804 = extract<31:24>(v6751)
  t805 = extract<23:16>(v6751)
  t806 = extract<15:8>(v6751)
  t807 = extract<63:56>(v6878)
  t808 = extract<55:48>(v6878)
  t809 = extract<47:40>(v6878)
  t810 = extract<39:32>(v6878)
  t811 = extract<31:24>(v6878)
  t812 = extract<23:16>(v6878)
  t813 = extract<15:8>(v6878)
  t814 = extract<63:56>(v6504)
  t815 = extract<55:48>(v6504)
  t816 = extract<47:40>(v6504)
  t817 = extract<39:32>(v6504)
  t818 = extract<31:24>(v6492)
  t819 = extract<23:16>(v6492)
  t820 = extract<15:8>(v6492)
  t821 = extract<63:56>(v6982)
  t822 = extract<55:48>(v6982)
  t823 = extract<47:40>(v6982)
  t824 = extract<39:32>(v6982)
  t825 = extract<31:24>(v6982)
  t826 = extract<23:16>(v6982)
  t827 = extract<15:8>(v6982)
  t828 = (((v7353 == 0) ? 0x1 : 0x0) & 0x1a)
  t829 = zext<?>(v7380)
  t830 = extract<63:56>(v7602)
  t831 = extract<55:48>(v7602)
  t832 = extract<47:40>(v7602)
  t833 = extract<39:32>(v7602)
  t834 = extract<31:24>(v7602)
  t835 = extract<23:16>(v7602)
  t836 = extract<15:8>(v7602)
  t837 = extract<63:56>(v7117)
  t838 = extract<55:48>(v7117)
  t839 = extract<47:40>(v7117)
  t840 = extract<39:32>(v7117)
  t841 = extract<31:24>(v7117)
  t842 = extract<23:16>(v7117)
  t843 = extract<15:8>(v7117)
  t844 = extract<63:56>(v7320)
  t845 = extract<55:48>(v7320)
  t846 = extract<47:40>(v7320)
  t847 = extract<39:32>(v7320)
  t848 = extract<31:24>(v7320)
  t849 = extract<23:16>(v7320)
  t850 = extract<15:8>(v7320)
  t851 = extract<63:56>(v7661)
  t852 = extract<55:48>(v7661)
  t853 = extract<47:40>(v7661)
  t854 = extract<39:32>(v7661)
  t855 = extract<31:24>(v7661)
  t856 = extract<23:16>(v7661)
  t857 = extract<15:8>(v7661)
  t858 = extract<63:56>(v7674)
  t859 = extract<55:48>(v7674)
  t860 = extract<47:40>(v7674)
  t861 = extract<39:32>(v7674)
  t862 = extract<31:24>(v7674)
  t863 = extract<23:16>(v7674)
  t864 = extract<15:8>(v7674)
  t865 = extract<63:56>(v7408)
  t866 = extract<55:48>(v7408)
  t867 = extract<47:40>(v7408)
  t868 = extract<39:32>(v7408)
  t869 = extract<31:24>(v7408)
  t870 = extract<23:16>(v7408)
  t871 = extract<15:8>(v7408)
  t872 = extract<63:56>(v7756)
  t873 = extract<55:48>(v7756)
  t874 = extract<47:40>(v7756)
  t875 = extract<39:32>(v7756)
  t876 = extract<31:24>(v7756)
  t877 = extract<23:16>(v7756)
  t878 = extract<15:8>(v7756)
  t879 = extract<63:56>(v7971)
  t880 = extract<55:48>(v7971)
  t881 = extract<47:40>(v7971)
  t882 = extract<39:32>(v7971)
  t883 = extract<31:24>(v7971)
  t884 = extract<23:16>(v7971)
  t885 = extract<15:8>(v7971)
  t886 = extract<63:56>(v8006)
  t887 = extract<55:48>(v8006)
  t888 = extract<47:40>(v8006)
  t889 = extract<39:32>(v8006)
  t890 = extract<31:24>(v8006)
  t891 = extract<23:16>(v8006)
  t892 = extract<15:8>(v8006)
  t893 = extract<63:56>(v8037)
  t894 = extract<55:48>(v8037)
  t895 = extract<47:40>(v8037)
  t896 = extract<39:32>(v8037)
  t897 = extract<31:24>(v8037)
  t898 = extract<23:16>(v8037)
  t899 = extract<15:8>(v8037)
  t900 = extract<63:56>(v8056)
  t901 = extract<55:48>(v8056)
  t902 = extract<47:40>(v8056)
  t903 = extract<39:32>(v8056)
  t904 = extract<31:24>(v8056)
  t905 = extract<23:16>(v8056)
  t906 = extract<15:8>(v8056)
  t907 = extract<63:56>(v8069)
  t908 = extract<55:48>(v8069)
  t909 = extract<47:40>(v8069)
  t910 = extract<39:32>(v8069)
  t911 = extract<31:24>(v8069)
  t912 = extract<23:16>(v8069)
  t913 = extract<15:8>(v8069)
  t914 = ((((v6341 == 1) ? 0x1 : 0x0) & ((v6171 == 1) ? 0x1 : 0x0)) & ((v6257 == 1) ? 0x1 : 0x0))
  t915 = zext<?>(v8133)
  t916 = (v8134 & 0x1)
  t917 = (v8137 | 0x1)
  t918 = ((((v3459 == 1) ? 0x1 : 0x0) & ((v3433 == 1) ? 0x1 : 0x0)) & ((v3446 == 1) ? 0x1 : 0x0))
  t919 = zext<?>(v8199)
  t920 = (v8200 | 0xc1b5c61b)
  t921 = (v8203 & 0x1)
  t922 = extract<63:56>(v8358)
  t923 = extract<55:48>(v8358)
  t924 = extract<47:40>(v8358)
  t925 = extract<39:32>(v8358)
  t926 = extract<31:24>(v8358)
  t927 = extract<23:16>(v8358)
  t928 = extract<15:8>(v8358)
  t929 = extract<63:56>(v8350)
  t930 = extract<55:48>(v8350)
  t931 = extract<47:40>(v8350)
  t932 = extract<39:32>(v8350)
  t933 = extract<31:24>(v8350)
  t934 = extract<23:16>(v8350)
  t935 = extract<15:8>(v8350)
  t936 = extract<63:56>(v8342)
  t937 = extract<55:48>(v8342)
  t938 = extract<47:40>(v8342)
  t939 = extract<39:32>(v8342)
  t940 = extract<31:24>(v8342)
  t941 = extract<23:16>(v8342)
  t942 = extract<15:8>(v8342)
  t943 = extract<63:56>(v8585)
  t944 = extract<55:48>(v8585)
  t945 = extract<47:40>(v8585)
  t946 = extract<39:32>(v8585)
  t947 = extract<31:24>(v8585)
  t948 = extract<23:16>(v8585)
  t949 = extract<15:8>(v8585)
  t950 = extract<63:56>(v8791)
  t951 = extract<55:48>(v8791)
  t952 = extract<47:40>(v8791)
  t953 = extract<39:32>(v8791)
  t954 = extract<31:24>(v8791)
  t955 = extract<23:16>(v8791)
  t956 = extract<15:8>(v8791)
  t957 = extract<63:56>(v8820)
  t958 = extract<55:48>(v8820)
  t959 = extract<47:40>(v8820)
  t960 = extract<39:32>(v8820)
  t961 = extract<31:24>(v8820)
  t962 = extract<23:16>(v8820)
  t963 = extract<15:8>(v8820)
  t964 = concat(v8372, v8373, v8374, v8375, v8376, v8377, v8378, v8379, v8383, v8384, v8385, v8386, v8387, v8388, v8389, v8390)
  t965 = extract<63:56>(v9103)
  t966 = extract<55:48>(v9103)
  t967 = extract<47:40>(v9103)
  t968 = extract<39:32>(v9103)
  t969 = extract<31:24>(v9103)
  t970 = extract<23:16>(v9103)
  t971 = extract<15:8>(v9103)
  t972 = extract<63:56>(v9079)
  t973 = extract<55:48>(v9079)
  t974 = extract<47:40>(v9079)
  t975 = extract<39:32>(v9079)
  t976 = extract<31:24>(v9079)
  t977 = extract<23:16>(v9079)
  t978 = extract<15:8>(v9079)
  t979 = extract<63:56>(v9101)
  t980 = extract<55:48>(v9101)
  t981 = extract<47:40>(v9101)
  t982 = extract<39:32>(v9101)
  t983 = extract<31:24>(v9101)
  t984 = extract<23:16>(v9101)
  t985 = extract<15:8>(v9101)
  t986 = extract<63:56>(v9087)
  t987 = extract<55:48>(v9087)
  t988 = extract<47:40>(v9087)
  t989 = extract<39:32>(v9087)
  t990 = extract<31:24>(v9087)
  t991 = extract<23:16>(v9087)
  t992 = extract<15:8>(v9087)
  t993 = extract<63:56>(v9119)
  t994 = extract<55:48>(v9119)
  t995 = extract<47:40>(v9119)
  t996 = extract<39:32>(v9119)
  t997 = extract<31:24>(v9119)
  t998 = extract<23:16>(v9119)
  t999 = extract<15:8>(v9119)
  t1000 = extract<63:56>(v9117)
  t1001 = extract<55:48>(v9117)
  t1002 = extract<47:40>(v9117)
  t1003 = extract<39:32>(v9117)
  t1004 = extract<31:24>(v9117)
  t1005 = extract<23:16>(v9117)
  t1006 = extract<15:8>(v9117)
  t1007 = (v9400 - 0x40)
  t1008 = (v9400 - 0x320)
  t1009 = extract<63:56>(v9335)
  t1010 = extract<55:48>(v9335)
  t1011 = extract<47:40>(v9335)
  t1012 = extract<39:32>(v9335)
  t1013 = extract<31:24>(v9335)
  t1014 = extract<23:16>(v9335)
  t1015 = extract<15:8>(v9335)
  t1016 = extract<63:56>(v9400)
  t1017 = extract<55:48>(v9400)
  t1018 = extract<47:40>(v9400)
  t1019 = extract<39:32>(v9400)
  t1020 = extract<31:24>(v9400)
  t1021 = extract<23:16>(v9400)
  t1022 = extract<15:8>(v9400)
  t1023 = extract<63:56>(v9337)
  t1024 = extract<55:48>(v9337)
  t1025 = extract<47:40>(v9337)
  t1026 = extract<39:32>(v9337)
  t1027 = extract<31:24>(v9337)
  t1028 = extract<23:16>(v9337)
  t1029 = extract<15:8>(v9337)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab4fb4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c2add1: mov rbp, rsp
    rbp = v2809;

    // 0x141c2addb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c2adf8: mov r8, rax
    r8 = v2846;

    // 0x141c2adff: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x141c2ae2d: add rcx, rax
    rcx = v2891;

    // 0x141c2aea6: imul rax, rcx
    rax = v2922;

    // 0x141c2aeaa: add r9, r8
    r9 = v2867;

    // 0x141c2aef7: mov r13, rcx
    r13 = v3139;

    // 0x141c2aefe: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141c2af10: imul rcx, rbx
    rcx = t1;

    // 0x141c2af1e: mov rdx, rcx
    rdx = v3158;

    // 0x141c2af21: mov rsi, rcx
    rsi = v3158;

    // 0x141c2af24: xor rdx, rax
    rdx = t2;

    // 0x141c2af27: imul rdx, rax
    rdx = t3;

    // 0x141c2af2b: mov rcx, rdx
    rcx = v3175;

    // 0x141c2af2e: shr rcx, 0x3c
    rcx = t4;

    // 0x141c2af32: mov rdi, rdx
    rdi = v3175;

    // 0x141c2af35: shr rdi, 0x20
    rdi = t5;

    // 0x141c2af39: shr rdi, cl
    rdi = t6;

    // 0x141c2af3c: xor rdi, rdx
    rdi = t7;

    // 0x141c2af3f: imul rdi, rax
    rdi = t8;

    // 0x141c2af4d: mov rdx, rsi
    rdx = v3166;

    // 0x141c2af50: xor rdx, rax
    rdx = t9;

    // 0x141c2af53: imul rdx, rax
    rdx = t10;

    // 0x141c2af57: mov rcx, rdx
    rcx = v3226;

    // 0x141c2af5a: shr rcx, 0x3c
    rcx = t11;

    // 0x141c2af5e: mov r14, rdx
    r14 = v3226;

    // 0x141c2af61: shr r14, 0x20
    r14 = t12;

    // 0x141c2af65: shr r14, cl
    r14 = t13;

    // 0x141c2af72: mov r11, rsi
    r11 = v3166;

    // 0x141c2af75: mov r8, rsi
    r8 = v3166;

    // 0x141c2af7c: xor r11, r9
    r11 = t14;

    // 0x141c2af7f: imul r11, r9
    r11 = t15;

    // 0x141c2af83: mov rcx, r11
    rcx = v3279;

    // 0x141c2af86: shr rcx, 0x3c
    rcx = t16;

    // 0x141c2af8a: mov rsi, r11
    rsi = v3279;

    // 0x141c2af8d: shr rsi, 0x20
    rsi = t17;

    // 0x141c2af91: shr rsi, cl
    rsi = t18;

    // 0x141c2af94: xor r14, rdx
    r14 = t19;

    // 0x141c2af97: imul r14, rax
    r14 = t20;

    // 0x141c2af9b: xor rsi, r11
    rsi = t21;

    // 0x141c2af9e: imul rsi, r9
    rsi = t22;

    // 0x141c2afac: mov rdx, r8
    rdx = v3259;

    // 0x141c2afaf: xor rdx, rax
    rdx = t23;

    // 0x141c2afb2: imul rdx, rax
    rdx = t24;

    // 0x141c2afb6: mov rcx, rdx
    rcx = v3341;

    // 0x141c2afb9: shr rcx, 0x3c
    rcx = t25;

    // 0x141c2afbd: mov r9, rdx
    r9 = v3341;

    // 0x141c2afc0: shr r9, 0x20
    r9 = t26;

    // 0x141c2afc4: shr r9, cl
    r9 = t27;

    // 0x141c2afc7: xor r9, rdx
    r9 = t28;

    // 0x141c2afca: imul r9, rax
    r9 = t29;

    // 0x141c2afda: xor rdi, r14
    rdi = t30;

    // 0x141c2afdd: xor rsi, r14
    rsi = t31;

    // 0x141c2afe0: xor r9, r14
    r9 = t32;

    // 0x141c2afed: xor r8, r9
    r8 = t33;

    // 0x141c2affe: xor r10, rsi
    r10 = t34;

    // 0x141c2b00f: xor rsi, rdi
    rsi = t35;

    // 0x141c2b020: mov r11, rbx
    r11 = v3154;

    // 0x141c2b023: xor r11, r9
    r11 = t36;

    // 0x141c2b026: imul r11, r9
    r11 = t37;

    // 0x141c2b02a: mov rcx, r11
    rcx = v3476;

    // 0x141c2b02d: shr rcx, 0x3c
    rcx = t38;

    // 0x141c2b031: mov rdi, r11
    rdi = v3476;

    // 0x141c2b034: shr rdi, 0x20
    rdi = t39;

    // 0x141c2b038: shr rdi, cl
    rdi = t40;

    // 0x141c2b03b: xor rdi, r11
    rdi = t41;

    // 0x141c2b03e: imul rdi, r9
    rdi = t42;

    // 0x141c2b04c: mov r11, rbx
    r11 = v3154;

    // 0x141c2b04f: mov rax, rbx
    rax = v3154;

    // 0x141c2b052: xor r11, r9
    r11 = t43;

    // 0x141c2b055: imul r11, r9
    r11 = t44;

    // 0x141c2b059: mov rcx, r11
    rcx = v3529;

    // 0x141c2b05c: shr rcx, 0x3c
    rcx = t45;

    // 0x141c2b060: mov r14, r11
    r14 = v3529;

    // 0x141c2b063: shr r14, 0x20
    r14 = t46;

    // 0x141c2b067: shr r14, cl
    r14 = t47;

    // 0x141c2b06a: xor r14, r11
    r14 = t48;

    // 0x141c2b06d: imul r14, r9
    r14 = t49;

    // 0x141c2b077: xor rdi, r14
    rdi = t50;

    // 0x141c2b07a: mov r13, r14
    r13 = v3565;

    // 0x141c2b08a: sete dil
    rdi = t51;

    // 0x141c2b098: mov r11, rax
    r11 = v3520;

    // 0x141c2b09b: mov rdx, rax
    rdx = v3520;

    // 0x141c2b0a5: xor r11, r9
    r11 = t52;

    // 0x141c2b0a8: imul r11, r9
    r11 = t53;

    // 0x141c2b0ac: mov rcx, r11
    rcx = v3623;

    // 0x141c2b0af: shr rcx, 0x3c
    rcx = t54;

    // 0x141c2b0b3: mov r14, r11
    r14 = v3623;

    // 0x141c2b0b6: shr r14, 0x20
    r14 = t55;

    // 0x141c2b0ba: shr r14, cl
    r14 = t56;

    // 0x141c2b0bd: xor r14, r11
    r14 = t57;

    // 0x141c2b0c0: imul r14, r9
    r14 = t58;

    // 0x141c2b0c4: xor r14, r13
    r14 = t59;

    // 0x141c2b0c7: mov rax, r13
    rax = v3585;

    // 0x141c2b0de: sete r11b
    r11 = t60;

    // 0x141c2b0ec: xor rdx, r9
    rdx = t61;

    // 0x141c2b0ef: imul rdx, r9
    rdx = t62;

    // 0x141c2b0f3: mov rcx, rdx
    rcx = v3704;

    // 0x141c2b0f6: shr rcx, 0x3c
    rcx = t63;

    // 0x141c2b0fa: mov r13, rdx
    r13 = v3704;

    // 0x141c2b0fd: shr r13, 0x20
    r13 = t64;

    // 0x141c2b101: shr r13, cl
    r13 = t65;

    // 0x141c2b104: xor r13, rdx
    r13 = t66;

    // 0x141c2b107: imul r13, r9
    r13 = t67;

    // 0x141c2b10b: xor r13, rax
    r13 = t68;

    // 0x141c2b11b: sete r9b
    r9 = t69;

    // 0x141c2b11f: mov ecx, r11d
    rcx = t70;

    // 0x141c2b122: and cl, dil
    rcx = t71;

    // 0x141c2b125: and cl, r9b
    rcx = t72;

    // 0x141c2b128: and r9b, r11b
    r9 = t73;

    // 0x141c2b12b: and r9b, dil
    r9 = t74;

    // 0x141c2b13c: mov rax, qword ptr [rbp - 0x18]
    rax = v3139;

    // 0x141c2b145: movzx r9d, r9b
    r9 = t75;

    // 0x141c2b149: and r9d, eax
    r9 = t76;

    // 0x141c2b14c: or r9d, edi
    r9 = t77;

    // 0x141c2b156: or rsi, r8
    rsi = t78;

    // 0x141c2b159: movzx ecx, cl
    rcx = t79;

    // 0x141c2b15c: and ecx, eax
    rcx = t80;

    // 0x141c2b15e: mov r8, rcx
    r8 = v3864;

    // 0x141c2b168: mov cl, byte ptr [rbp - 1]
    rcx = t81;

    // 0x141c2b16b: mov dl, byte ptr [rbp - 0x48]
    rdx = t82;

    // 0x141c2b16e: or cl, dl
    rcx = t81;

    // 0x141c2b170: or rsi, r10
    rsi = t83;

    // 0x141c2b173: setne al
    rax = t84;

    // 0x141c2b176: or al, dl
    rax = t84;

    // 0x141c2b178: mov r10d, edx
    r10 = t85;

    // 0x141c2b17b: and al, cl
    rax = t86;

    // 0x141c2b17d: movzx r11d, al
    r11 = t87;

    // 0x141c2b181: mov esi, r11d
    rsi = t87;

    // 0x141c2b184: or esi, r9d
    rsi = t88;

    // 0x141c2b191: imul r9, rsi
    r9 = t89;

    // 0x141c2b19f: mov rax, rsi
    rax = v3928;

    // 0x141c2b1a2: mul rcx
    rax = t90;
    rdx = t91;

    // 0x141c2b1a5: mov rdi, rax
    rdi = v3945;

    // 0x141c2b1a8: mov rcx, rdx
    rcx = v3946;

    // 0x141c2b1ab: or rcx, r9
    rcx = t92;

    // 0x141c2b1b8: imul r9, rsi
    r9 = t93;

    // 0x141c2b1c6: mov rax, rsi
    rax = v3928;

    // 0x141c2b1c9: mul rdx
    rax = t94;
    rdx = t95;

    // 0x141c2b1cc: or rdx, r9
    rdx = t96;

    // 0x141c2b1d9: add rax, rsi
    rax = t97;

    // 0x141c2b1ed: adc rax, rdx
    rax = t98;

    // 0x141c2b201: add rax, rdi
    rax = t99;

    // 0x141c2b212: adc rax, rcx
    rax = t100;

    // 0x141c2b226: mov rcx, r8
    rcx = v3871;

    // 0x141c2b229: or rcx, rax
    rcx = t101;

    // 0x141c2b233: or r11, rcx
    r11 = t102;

    // 0x141c2b247: imul rax, r11
    rax = t103;

    // 0x141c2b255: add rcx, rax
    rcx = t104;

    // 0x141c2b258: mov rdi, rcx
    rdi = v4126;

    // 0x141c2b265: imul rax, r11
    rax = t105;

    // 0x141c2b273: add rcx, rax
    rcx = t106;

    // 0x141c2b276: mov rdx, rcx
    rdx = v4144;

    // 0x141c2b283: imul rax, r11
    rax = t107;

    // 0x141c2b291: add rcx, rax
    rcx = t108;

    // 0x141c2b294: mov rsi, rcx
    rsi = v4162;

    // 0x141c2b2a1: imul rax, r11
    rax = t109;

    // 0x141c2b2af: add rcx, rax
    rcx = t110;

    // 0x141c2b2c2: imul rdi, qword ptr [r12 + 0x50]
    rdi = t111;

    // 0x141c2b2cf: imul rdx, qword ptr [r12 + 0x120]
    rdx = t112;

    // 0x141c2b2df: imul rsi, qword ptr [r12 + 0x150]
    rsi = t113;

    // 0x141c2b2f2: imul rcx, qword ptr [r12 + 0x158]
    rcx = t114;

    // 0x141c2b302: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c2b30d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c2b325: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c2b331: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141c2b339: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141c2b341: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141c2b350: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141c2b35f: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141c2b38c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c2b3a7: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141c2b3b6: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x141c2b3f9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3052;

    // 0x141c2b40e: mov r8, qword ptr [rbp - 0x28]
    r8 = v2893;

    // 0x141c2b412: mov rcx, r8
    rcx = v4498;

    // 0x141c2b425: mov r9, qword ptr [rbp - 0x10]
    r9 = v3027;

    // 0x141c2b429: imul rdx, r9
    rdx = v4512;

    // 0x141c2b42d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2846;

    // 0x141c2b431: add rax, rsi
    rax = v4491;

    // 0x141c2b452: mov rcx, r8
    rcx = v4498;

    // 0x141c2b465: imul rdx, r9
    rdx = v4586;

    // 0x141c2b469: add rax, rsi
    rax = v4567;

    // 0x141c2b47d: mov rcx, r9
    rcx = v4520;

    // 0x141c2b480: mov rax, r8
    rax = v4498;

    // 0x141c2b483: imul rcx, r8
    rcx = v4498;

    // 0x141c2b49b: mov rcx, rax
    rcx = v4663;

    // 0x141c2b4ab: imul rax, r9
    rax = v4675;

    // 0x141c2b4af: add r13, rsi
    r13 = v4656;

    // 0x141c2b4c6: imul rax, rdi
    rax = t115;

    // 0x141c2b4d1: add rax, rdi
    rax = t116;

    // 0x141c2b4d4: imul rax, r9
    rax = v4722;

    // 0x141c2b50a: mov rcx, rdi
    rcx = v4720;

    // 0x141c2b510: mov rax, rcx
    rax = v4794;

    // 0x141c2b523: or r10b, byte ptr [rbp - 0x18]
    r10 = t117;

    // 0x141c2b52b: imul rdx, rsi
    rdx = v4814;

    // 0x141c2b549: mov rax, rdi
    rax = v4720;

    // 0x141c2b54f: mov r8, rax
    r8 = v4873;

    // 0x141c2b562: imul r10, rsi
    r10 = v4893;

    // 0x141c2b58d: imul r8, rsi
    r8 = v4951;

    // 0x141c2b5b8: imul rax, rsi
    rax = v5009;

    // 0x141c2b5d0: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4310;

    // 0x141c2b5d7: mov rsi, r11
    rsi = v5050;

    // 0x141c2b5da: xor rsi, r14
    rsi = t118;

    // 0x141c2b5dd: imul rsi, r14
    rsi = t119;

    // 0x141c2b5e1: mov rcx, rsi
    rcx = v5061;

    // 0x141c2b5e4: shr rcx, 0x3c
    rcx = t120;

    // 0x141c2b5e8: mov r12, rsi
    r12 = v5061;

    // 0x141c2b5eb: shr r12, 0x20
    r12 = t121;

    // 0x141c2b5ef: shr r12, cl
    r12 = t122;

    // 0x141c2b5fc: mov rdx, r11
    rdx = v5050;

    // 0x141c2b5ff: xor rdx, r8
    rdx = t123;

    // 0x141c2b602: imul rdx, r8
    rdx = t124;

    // 0x141c2b606: mov rcx, rdx
    rcx = v5101;

    // 0x141c2b609: shr rcx, 0x3c
    rcx = t125;

    // 0x141c2b60d: mov rax, rdx
    rax = v5101;

    // 0x141c2b610: shr rax, 0x20
    rax = t126;

    // 0x141c2b614: shr rax, cl
    rax = t127;

    // 0x141c2b617: xor r12, rsi
    r12 = t128;

    // 0x141c2b61a: imul r12, r14
    r12 = t129;

    // 0x141c2b61e: xor rax, rdx
    rax = t130;

    // 0x141c2b621: imul rax, r8
    rax = t131;

    // 0x141c2b625: xor rax, r12
    rax = t132;

    // 0x141c2b632: xor rdx, rax
    rdx = t133;

    // 0x141c2b63f: mov rsi, r11
    rsi = v5050;

    // 0x141c2b642: xor rsi, rax
    rsi = t134;

    // 0x141c2b645: imul rsi, rax
    rsi = t135;

    // 0x141c2b649: mov rcx, rsi
    rcx = v5179;

    // 0x141c2b64c: shr rcx, 0x3c
    rcx = t136;

    // 0x141c2b650: mov r8, rsi
    r8 = v5179;

    // 0x141c2b653: shr r8, 0x20
    r8 = t137;

    // 0x141c2b657: shr r8, cl
    r8 = t138;

    // 0x141c2b65a: xor r8, rsi
    r8 = t139;

    // 0x141c2b65d: imul r8, rax
    r8 = t140;

    // 0x141c2b661: xor r8, r12
    r8 = t141;

    // 0x141c2b66e: xor rax, r8
    rax = t142;

    // 0x141c2b671: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4440;

    // 0x141c2b684: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4453;

    // 0x141c2b6b5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4375;

    // 0x141c2b6b9: imul r14, rdi
    r14 = t143;

    // 0x141c2b6bf: or rax, rdx
    rax = t144;

    // 0x141c2b6c2: mov rax, qword ptr [rbp - 0x20]
    rax = v4639;

    // 0x141c2b6c6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2846;

    // 0x141c2b6ce: sete sil
    rsi = t145;

    // 0x141c2b6dc: mov rax, r11
    rax = v5050;

    // 0x141c2b6df: xor rax, r15
    rax = t146;

    // 0x141c2b6e2: imul rax, r15
    rax = t147;

    // 0x141c2b6e6: mov rcx, rax
    rcx = v5344;

    // 0x141c2b6e9: shr rcx, 0x3c
    rcx = t148;

    // 0x141c2b6ed: mov rdx, rax
    rdx = v5344;

    // 0x141c2b6f0: shr rdx, 0x20
    rdx = t149;

    // 0x141c2b6f4: shr rdx, cl
    rdx = t150;

    // 0x141c2b706: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4764;

    // 0x141c2b70a: mov r8, qword ptr [rbp - 0x28]
    r8 = v4730;

    // 0x141c2b712: xor rdx, rax
    rdx = t151;

    // 0x141c2b715: imul rdx, r15
    rdx = t152;

    // 0x141c2b719: xor rdx, r12
    rdx = t153;

    // 0x141c2b736: mov rax, qword ptr [rax + rbx]
    rax = v5380;

    // 0x141c2b74b: mov rax, qword ptr [rax + r9]
    rax = v5380;

    // 0x141c2b753: sete r8b
    r8 = t154;

    // 0x141c2b757: and r8d, esi
    r8 = t155;

    // 0x141c2b75a: mov rax, qword ptr [rbp - 0x90]
    rax = v4427;

    // 0x141c2b76e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4414;

    // 0x141c2b775: sub rdi, rcx
    rdi = t156;

    // 0x141c2b778: imul rdi, rax
    rdi = v5499;

    // 0x141c2b78d: mov rax, rcx
    rax = v5497;

    // 0x141c2b794: imul rsi, rdi
    rsi = t157;

    // 0x141c2b798: add rsi, rax
    rsi = t158;

    // 0x141c2b79b: mov r9, rsi
    r9 = v5534;

    // 0x141c2b7a8: mov rax, qword ptr [rax + r10]
    rax = v5380;

    // 0x141c2b7ba: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2863;

    // 0x141c2b7d8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4306;

    // 0x141c2b7f7: imul rax, qword ptr [rbp - 0x98]
    rax = v5609;

    // 0x141c2b839: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2961;

    // 0x141c2b840: imul rsi, rdi
    rsi = v5656;

    // 0x141c2b875: mov rax, qword ptr [rbp - 0x38]
    rax = v2876;

    // 0x141c2b879: add rax, qword ptr [rbp - 0x80]
    rax = v4308;

    // 0x141c2b880: mov rsi, rax
    rsi = v5755;

    // 0x141c2b893: imul rcx, rdi
    rcx = v5763;

    // 0x141c2b8a7: mov rax, qword ptr [rbp - 0x18]
    rax = v3139;

    // 0x141c2b8ab: imul r14, rax
    r14 = v5726;

    // 0x141c2b8af: imul rsi, rax
    rsi = v5804;

    // 0x141c2b8b3: add rcx, qword ptr [rbp - 0x60]
    rcx = v5790;

    // 0x141c2b8c4: xor r11, rax
    r11 = t159;

    // 0x141c2b8c7: imul r11, rax
    r11 = t160;

    // 0x141c2b8cb: mov rcx, r11
    rcx = v5847;

    // 0x141c2b8ce: shr rcx, 0x3c
    rcx = t161;

    // 0x141c2b8d2: mov rdi, r11
    rdi = v5847;

    // 0x141c2b8d5: shr rdi, 0x20
    rdi = t162;

    // 0x141c2b8d9: shr rdi, cl
    rdi = t163;

    // 0x141c2b8dc: xor rdi, r11
    rdi = t164;

    // 0x141c2b8df: mov r11, rdi
    r11 = v5876;

    // 0x141c2b8ec: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4293;

    // 0x141c2b8f3: mov rdi, r13
    rdi = v5887;

    // 0x141c2b8f6: xor rdi, rdx
    rdi = t165;

    // 0x141c2b8f9: imul rdi, rdx
    rdi = t166;

    // 0x141c2b8fd: mov rcx, rdi
    rcx = v5898;

    // 0x141c2b900: shr rcx, 0x3c
    rcx = t167;

    // 0x141c2b904: mov r10, rdi
    r10 = v5898;

    // 0x141c2b907: shr r10, 0x20
    r10 = t168;

    // 0x141c2b90b: shr r10, cl
    r10 = t169;

    // 0x141c2b90e: imul r11, rax
    r11 = t170;

    // 0x141c2b912: xor r11, r12
    r11 = t171;

    // 0x141c2b91c: xor r10, rdi
    r10 = t172;

    // 0x141c2b91f: imul r10, rdx
    r10 = t173;

    // 0x141c2b92d: mov rdx, r13
    rdx = v5887;

    // 0x141c2b930: mov r15, r13
    r15 = v5887;

    // 0x141c2b933: xor rdx, rax
    rdx = t174;

    // 0x141c2b936: imul rdx, rax
    rdx = t175;

    // 0x141c2b93a: mov rcx, rdx
    rcx = v5973;

    // 0x141c2b93d: shr rcx, 0x3c
    rcx = t176;

    // 0x141c2b941: mov rdi, rdx
    rdi = v5973;

    // 0x141c2b944: shr rdi, 0x20
    rdi = t177;

    // 0x141c2b948: shr rdi, cl
    rdi = t178;

    // 0x141c2b94b: xor rdi, rdx
    rdi = t179;

    // 0x141c2b94e: imul rdi, rax
    rdi = t180;

    // 0x141c2b952: mov rax, qword ptr [rbp - 0x68]
    rax = v4375;

    // 0x141c2b95d: add rax, r9
    rax = t181;

    // 0x141c2b968: imul rax, r8
    rax = t182;

    // 0x141c2b973: sub r9, rax
    r9 = t183;

    // 0x141c2b98b: add rax, r11
    rax = t184;

    // 0x141c2b98e: imul rax, r8
    rax = t185;

    // 0x141c2b994: mov r12, qword ptr [rbp - 0x98]
    r12 = v2991;

    // 0x141c2b9ac: sub rdx, rax
    rdx = t186;

    // 0x141c2b9af: imul rdx, rcx
    rdx = v6145;

    // 0x141c2b9b3: xor r10, rdi
    r10 = t187;

    // 0x141c2b9c0: xor rcx, r10
    rcx = t188;

    // 0x141c2b9ca: sete r13b
    r13 = t189;

    // 0x141c2b9dc: mov r11, r15
    r11 = v5964;

    // 0x141c2b9df: mov r9, r15
    r9 = v5964;

    // 0x141c2b9e2: xor r9, r8
    r9 = t190;

    // 0x141c2b9e5: imul r9, r8
    r9 = t191;

    // 0x141c2b9e9: mov rcx, r9
    rcx = v6203;

    // 0x141c2b9ec: shr rcx, 0x3c
    rcx = t192;

    // 0x141c2b9f0: mov r10, r9
    r10 = v6203;

    // 0x141c2b9f3: shr r10, 0x20
    r10 = t193;

    // 0x141c2b9f7: shr r10, cl
    r10 = t194;

    // 0x141c2b9fa: xor r10, r9
    r10 = t195;

    // 0x141c2b9fd: imul r10, r8
    r10 = t196;

    // 0x141c2ba01: xor r10, rdi
    r10 = t197;

    // 0x141c2ba0e: xor rcx, r10
    rcx = t198;

    // 0x141c2ba18: sete r15b
    r15 = t199;

    // 0x141c2ba2a: mov r9, r11
    r9 = v6192;

    // 0x141c2ba2d: xor r9, r8
    r9 = t200;

    // 0x141c2ba30: imul r9, r8
    r9 = t201;

    // 0x141c2ba34: mov rcx, r9
    rcx = v6287;

    // 0x141c2ba37: shr rcx, 0x3c
    rcx = t202;

    // 0x141c2ba3b: mov r10, r9
    r10 = v6287;

    // 0x141c2ba3e: shr r10, 0x20
    r10 = t203;

    // 0x141c2ba42: shr r10, cl
    r10 = t204;

    // 0x141c2ba45: xor r10, r9
    r10 = t205;

    // 0x141c2ba48: imul r10, r8
    r10 = t206;

    // 0x141c2ba4c: xor r10, rdi
    r10 = t207;

    // 0x141c2ba59: xor rcx, r10
    rcx = t208;

    // 0x141c2ba63: sete bl
    rbx = t209;

    // 0x141c2ba73: mov r9, r11
    r9 = v6192;

    // 0x141c2ba76: xor r9, r8
    r9 = t210;

    // 0x141c2ba79: imul r9, r8
    r9 = t211;

    // 0x141c2ba7d: mov rcx, r9
    rcx = v6371;

    // 0x141c2ba80: shr rcx, 0x3c
    rcx = t212;

    // 0x141c2ba84: mov r11, r9
    r11 = v6371;

    // 0x141c2ba87: shr r11, 0x20
    r11 = t213;

    // 0x141c2ba8b: shr r11, cl
    r11 = t214;

    // 0x141c2ba98: mov r10, qword ptr [rbp - 0x78]
    r10 = v5029;

    // 0x141c2ba9c: mov rcx, qword ptr [rcx + r10]
    rcx = v5380;

    // 0x141c2baa7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5697;

    // 0x141c2baaf: xor r11, r9
    r11 = t215;

    // 0x141c2bab2: imul r11, r8
    r11 = t216;

    // 0x141c2bab6: xor r11, rdi
    r11 = t217;

    // 0x141c2bab9: add rdx, rax
    rdx = t218;

    // 0x141c2babc: sub r11, rdx
    r11 = t219;

    // 0x141c2bac9: add r14, r11
    r14 = t220;

    // 0x141c2bacc: and r15b, r13b
    r15 = t221;

    // 0x141c2bacf: and r15b, bl
    r15 = t222;

    // 0x141c2bad2: movzx eax, r15b
    rax = t223;

    // 0x141c2bad6: and eax, r12d
    rax = t224;

    // 0x141c2bad9: imul r14, rax
    r14 = t225;

    // 0x141c2badd: mov r12, rax
    r12 = v6493;

    // 0x141c2bae0: add r14, rdx
    r14 = t226;

    // 0x141c2baed: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v3520;

    // 0x141c2baf4: imul rcx, rbx
    rcx = t227;

    // 0x141c2baf8: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t228;

    // 0x141c2bb00: mov rax, qword ptr [rbp - 0x40]
    rax = v3166;

    // 0x141c2bb04: add rcx, rax
    rcx = t229;

    // 0x141c2bb18: xor rax, rdx
    rax = t230;

    // 0x141c2bb1b: imul rax, rdx
    rax = t231;

    // 0x141c2bb1f: mov rcx, rax
    rcx = v6556;

    // 0x141c2bb22: shr rcx, 0x3c
    rcx = t232;

    // 0x141c2bb26: mov rsi, rax
    rsi = v6556;

    // 0x141c2bb29: shr rsi, 0x20
    rsi = t233;

    // 0x141c2bb2d: shr rsi, cl
    rsi = t234;

    // 0x141c2bb30: xor rsi, rax
    rsi = t235;

    // 0x141c2bb33: imul rsi, rdx
    rsi = t236;

    // 0x141c2bb37: xor rsi, qword ptr [rbp - 0x30]
    rsi = t237;

    // 0x141c2bb3b: mov rdx, rsi
    rdx = v6596;

    // 0x141c2bb42: mov rax, qword ptr [rbp - 0x58]
    rax = v2863;

    // 0x141c2bb48: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2961;

    // 0x141c2bb5c: sub rax, r14
    rax = t238;

    // 0x141c2bb62: imul rax, rcx
    rax = v6631;

    // 0x141c2bb66: mov r8, rcx
    r8 = v6639;

    // 0x141c2bb69: sub rdx, r14
    rdx = t239;

    // 0x141c2bb6c: sub rdx, rax
    rdx = t240;

    // 0x141c2bb79: mov r11, rbx
    r11 = v6516;

    // 0x141c2bb7c: xor r11, r9
    r11 = t241;

    // 0x141c2bb7f: imul r11, r9
    r11 = t242;

    // 0x141c2bb83: mov rcx, r11
    rcx = v6674;

    // 0x141c2bb86: shr rcx, 0x3c
    rcx = t243;

    // 0x141c2bb8a: mov r13, r11
    r13 = v6674;

    // 0x141c2bb8d: shr r13, 0x20
    r13 = t244;

    // 0x141c2bb91: shr r13, cl
    r13 = t245;

    // 0x141c2bb9e: add rcx, rdx
    rcx = t246;

    // 0x141c2bba1: xor r13, r11
    r13 = t247;

    // 0x141c2bba4: imul r13, r9
    r13 = t248;

    // 0x141c2bba8: xor r13, qword ptr [rbp - 0x1b0]
    r13 = t249;

    // 0x141c2bbaf: mov dl, byte ptr [rbp - 3]
    rdx = t250;

    // 0x141c2bbb2: and dl, byte ptr [rbp - 2]
    rdx = t251;

    // 0x141c2bbb5: and dl, byte ptr [rbp - 4]
    rdx = t252;

    // 0x141c2bbb8: movzx edx, dl
    rdx = t253;

    // 0x141c2bbbb: and edx, esi
    rdx = t254;

    // 0x141c2bbbd: imul rcx, rdx
    rcx = t255;

    // 0x141c2bbc1: mov r10, rdx
    r10 = v6752;

    // 0x141c2bbc8: lea rdx, [rax + rcx]
    rdx = t256;

    // 0x141c2bbcc: add rdx, r14
    rdx = t257;

    // 0x141c2bbcf: mov r9, r13
    r9 = v6724;

    // 0x141c2bbd2: sub r9, r14
    r9 = t258;

    // 0x141c2bbd5: sub r9, rax
    r9 = t259;

    // 0x141c2bbd8: sub r9, rcx
    r9 = t260;

    // 0x141c2bbe5: sub rax, rdx
    rax = t261;

    // 0x141c2bbe8: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4067;

    // 0x141c2bbef: imul rax, rdi
    rax = v6814;

    // 0x141c2bbf3: sub r9, rax
    r9 = t262;

    // 0x141c2bc00: add rcx, r9
    rcx = t263;

    // 0x141c2bc03: add rdx, qword ptr [rbp - 0x110]
    rdx = t264;

    // 0x141c2bc0a: add rdx, rax
    rdx = t265;

    // 0x141c2bc17: add rax, rdx
    rax = t266;

    // 0x141c2bc1a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3864;

    // 0x141c2bc21: imul rcx, rsi
    rcx = t267;

    // 0x141c2bc25: add rax, rcx
    rax = t268;

    // 0x141c2bc3b: mov r9, qword ptr [rbp - 0x180]
    r9 = v4267;

    // 0x141c2bc42: sub rax, r9
    rax = t269;

    // 0x141c2bc4f: add rcx, rax
    rcx = t270;

    // 0x141c2bc52: mov r15, qword ptr [rbp - 0x18]
    r15 = v6125;

    // 0x141c2bc56: imul rcx, r15
    rcx = v6915;

    // 0x141c2bc5a: add r9, rcx
    r9 = t271;

    // 0x141c2bc5d: mov r14, qword ptr [rbp - 0x10]
    r14 = v4764;

    // 0x141c2bc61: sub r14, r9
    r14 = t272;

    // 0x141c2bc68: imul r14, r12
    r14 = t273;

    // 0x141c2bc6c: add r9, r14
    r9 = t274;

    // 0x141c2bc6f: add r14, rcx
    r14 = t275;

    // 0x141c2bc72: mov rax, rbx
    rax = v6516;

    // 0x141c2bc75: mov rbx, r10
    rbx = v6763;

    // 0x141c2bc78: or rbx, r8
    rbx = t276;

    // 0x141c2bc7b: mov r10, r8
    r10 = v6645;

    // 0x141c2bc82: mov r11, qword ptr [rbp - 0x58]
    r11 = v2863;

    // 0x141c2bc8f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5447;

    // 0x141c2bc96: sub rdx, r9
    rdx = t277;

    // 0x141c2bc99: imul rdx, rbx
    rdx = t278;

    // 0x141c2bca1: sub rax, r9
    rax = t279;

    // 0x141c2bca4: add r9, rdx
    r9 = t280;

    // 0x141c2bca7: sub rax, rdx
    rax = t281;

    // 0x141c2bcaa: add r14, rdx
    r14 = t282;

    // 0x141c2bcad: imul rax, rdi
    rax = v7069;

    // 0x141c2bcb1: add r9, rax
    r9 = t283;

    // 0x141c2bcb4: add r14, rax
    r14 = t284;

    // 0x141c2bcb7: neg r14
    r14 = t285;

    // 0x141c2bcba: imul r14, rsi
    r14 = t286;

    // 0x141c2bcbe: add r14, r9
    r14 = t287;

    // 0x141c2bcc1: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4048;

    // 0x141c2bcc8: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4280;

    // 0x141c2bcd3: mov rax, qword ptr [rbp - 0x50]
    rax = v4027;

    // 0x141c2bcde: mov r8, rdx
    r8 = v7136;

    // 0x141c2bce1: add r8, rcx
    r8 = v7129;

    // 0x141c2bce4: add r8, qword ptr [rbp - 0xa0]
    r8 = v5237;

    // 0x141c2bcf5: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4293;

    // 0x141c2bcfc: sub rax, rdx
    rax = t288;

    // 0x141c2bcff: imul rax, r15
    rax = v7173;

    // 0x141c2bd03: add rdx, rax
    rdx = t289;

    // 0x141c2bd13: sub r9, rdx
    r9 = t290;

    // 0x141c2bd20: add rcx, r9
    rcx = t291;

    // 0x141c2bd23: imul rcx, r12
    rcx = t292;

    // 0x141c2bd27: add rdx, rcx
    rdx = t293;

    // 0x141c2bd2a: add rcx, rax
    rcx = t294;

    // 0x141c2bd2d: mov r9, qword ptr [rbp - 0x130]
    r9 = v6404;

    // 0x141c2bd34: sub r9, rdx
    r9 = t295;

    // 0x141c2bd37: imul r9, rbx
    r9 = t296;

    // 0x141c2bd3b: mov rax, qword ptr [rbp - 0xf8]
    rax = v4323;

    // 0x141c2bd42: sub rax, rdx
    rax = t297;

    // 0x141c2bd45: add rdx, r9
    rdx = t298;

    // 0x141c2bd48: sub rax, r9
    rax = t299;

    // 0x141c2bd4b: add rcx, r9
    rcx = t300;

    // 0x141c2bd4e: imul rax, rdi
    rax = v7272;

    // 0x141c2bd52: add rdx, rax
    rdx = t301;

    // 0x141c2bd55: add rcx, rax
    rcx = t302;

    // 0x141c2bd58: neg rcx
    rcx = t303;

    // 0x141c2bd5b: imul rcx, rsi
    rcx = t304;

    // 0x141c2bd5f: add rcx, rdx
    rcx = t305;

    // 0x141c2bd62: mov rax, qword ptr [rbp - 0x140]
    rax = v6252;

    // 0x141c2bd69: or rax, qword ptr [rbp - 0x148]
    rax = t306;

    // 0x141c2bd70: mov dl, byte ptr [rbp - 8]
    rdx = t307;

    // 0x141c2bd73: mov bl, byte ptr [rbp - 1]
    rbx = t308;

    // 0x141c2bd76: or bl, dl
    rbx = t308;

    // 0x141c2bd78: or rax, qword ptr [rbp - 0x138]
    rax = t309;

    // 0x141c2bd7f: setne al
    rax = t310;

    // 0x141c2bd82: or al, dl
    rax = t310;

    // 0x141c2bd84: and al, bl
    rax = t311;

    // 0x141c2bd86: mov r9, qword ptr [rbp - 0x100]
    r9 = v4082;

    // 0x141c2bd8d: or r9, r10
    r9 = t312;

    // 0x141c2bd90: movzx eax, al
    rax = t313;

    // 0x141c2bd93: or r9, rax
    r9 = t314;

    // 0x141c2bd96: or r9, qword ptr [rbp - 0x30]
    r9 = t315;

    // 0x141c2bdac: imul r10, r9
    r10 = t316;

    // 0x141c2bdb0: add r10, qword ptr [rbp - 0x150]
    r10 = t317;

    // 0x141c2bdbd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5447;

    // 0x141c2bdc7: mov r15, rdi
    r15 = v7418;

    // 0x141c2be26: mov r12, qword ptr [rbp - 0x190]
    r12 = v2673;

    // 0x141c2be2d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6878;

    // 0x141c2be3f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7135;

    // 0x141c2be4d: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4192;

    // 0x141c2be59: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6528;

    // 0x141c2be70: seta cl
    rcx = t318;

    // 0x141c2be8b: or rcx, rax
    rcx = v7719;

    // 0x141c2be8e: mov rax, qword ptr [rbp - 0xc8]
    rax = v4310;

    // 0x141c2be95: sub rax, rcx
    rax = t319;

    // 0x141c2be98: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4100;

    // 0x141c2be9f: imul rax, r11
    rax = t320;

    // 0x141c2bea3: add rax, rcx
    rax = t321;

    // 0x141c2beae: mov r10, qword ptr [rbp - 0x208]
    r10 = v2831;

    // 0x141c2beb5: mov rax, r10
    rax = v7775;

    // 0x141c2beb8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4401;

    // 0x141c2bec2: imul rax, qword ptr [rbp - 0x90]
    rax = v7781;

    // 0x141c2bed4: mov rdx, rsi
    rdx = v7779;

    // 0x141c2bed7: mov rbx, rsi
    rbx = v7779;

    // 0x141c2bee5: add r10, rcx
    r10 = v7807;

    // 0x141c2bee8: mov r9, qword ptr [rbp - 0x60]
    r9 = v2846;

    // 0x141c2beec: add r9, rcx
    r9 = v7807;

    // 0x141c2bef9: mov r8, qword ptr [rbp - 0x58]
    r8 = v2863;

    // 0x141c2bf00: add rdx, rcx
    rdx = v7837;

    // 0x141c2bf03: mov rsi, r10
    rsi = v7815;

    // 0x141c2bf0b: mov r14, qword ptr [rbp - 0x38]
    r14 = v6504;

    // 0x141c2bf0f: or r14, qword ptr [rbp - 0x18]
    r14 = t322;

    // 0x141c2bf13: sub r9, rsi
    r9 = v7825;

    // 0x141c2bf1a: sub rdx, rsi
    rdx = v7844;

    // 0x141c2bf1d: sub rdx, r9
    rdx = v7879;

    // 0x141c2bf2d: add r9, rsi
    r9 = v7854;

    // 0x141c2bf30: imul rdi, qword ptr [rbp - 0x10]
    rdi = t323;

    // 0x141c2bf35: mov rdx, r10
    rdx = v7815;

    // 0x141c2bf38: sub rdx, r9
    rdx = v7917;

    // 0x141c2bf3b: sub rdx, rdi
    rdx = t324;

    // 0x141c2bf3e: imul rdx, qword ptr [rbp - 0x100]
    rdx = t325;

    // 0x141c2bf46: mov rsi, rdx
    rsi = v7935;

    // 0x141c2bf5a: add rdx, r9
    rdx = v7905;

    // 0x141c2bf5d: add rdx, rdi
    rdx = v7913;

    // 0x141c2bf60: add rdx, rsi
    rdx = t326;

    // 0x141c2bf75: imul rax, r11
    rax = t327;

    // 0x141c2bf83: add rdx, rax
    rdx = t328;

    // 0x141c2bf86: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t329;

    // 0x141c2bf96: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4336;

    // 0x141c2bf9d: mov rdx, qword ptr [rbp - 0x170]
    rdx = v5432;

    // 0x141c2bfa4: sub rax, rdx
    rax = t330;

    // 0x141c2bfa7: imul rax, r11
    rax = t331;

    // 0x141c2bfab: add rax, rdx
    rax = t332;

    // 0x141c2bfb6: mov rax, qword ptr [rbp - 0x1e0]
    rax = v4207;

    // 0x141c2bfc5: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4222;

    // 0x141c2bfd4: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3082;

    // 0x141c2bfdb: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v4362;

    // 0x141c2bfe2: sub rbx, r11
    rbx = v8082;

    // 0x141c2bfe5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3103;

    // 0x141c2bfec: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v4349;

    // 0x141c2bff3: sbb rdx, rcx
    rdx = v8094;

    // 0x141c2bff6: mov al, byte ptr [rbp - 5]
    rax = t333;

    // 0x141c2bff9: and al, byte ptr [rbp - 6]
    rax = t334;

    // 0x141c2bffc: and al, byte ptr [rbp - 7]
    rax = t335;

    // 0x141c2bfff: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2991;

    // 0x141c2c00e: movzx eax, al
    rax = t336;

    // 0x141c2c011: and eax, esi
    rax = t337;

    // 0x141c2c013: or eax, edi
    rax = t338;

    // 0x141c2c015: imul rdx, rax
    rdx = t339;

    // 0x141c2c019: imul rbx, rax
    rbx = t340;

    // 0x141c2c01d: mov rdi, rbx
    rdi = v8157;

    // 0x141c2c020: add rdi, r11
    rdi = v8161;

    // 0x141c2c023: mov r9, rdx
    r9 = v8153;

    // 0x141c2c026: mov r15, rdx
    r15 = v8153;

    // 0x141c2c029: adc r9, rcx
    r9 = t341;

    // 0x141c2c02c: mov al, byte ptr [rbp - 2]
    rax = t342;

    // 0x141c2c02f: and al, byte ptr [rbp - 4]
    rax = t343;

    // 0x141c2c032: and al, byte ptr [rbp - 3]
    rax = t344;

    // 0x141c2c035: movzx r10d, al
    r10 = t345;

    // 0x141c2c039: or r10d, r8d
    r10 = t346;

    // 0x141c2c03c: and r10d, dword ptr [rbp - 0x88]
    r10 = t347;

    // 0x141c2c04d: mov rax, r11
    rax = v8084;

    // 0x141c2c061: add rdx, rsi
    rdx = v8223;

    // 0x141c2c068: add rcx, rdx
    rcx = v8234;

    // 0x141c2c06b: mov rdx, rbx
    rdx = v8157;

    // 0x141c2c06e: neg rdx
    rdx = t348;

    // 0x141c2c076: sbb rsi, r15
    rsi = t349;

    // 0x141c2c079: sub rax, rbx
    rax = t350;

    // 0x141c2c07c: sbb rcx, r15
    rcx = t351;

    // 0x141c2c07f: imul rcx, r10
    rcx = t352;

    // 0x141c2c083: imul rax, r10
    rax = t353;

    // 0x141c2c087: add rdi, rax
    rdi = t354;

    // 0x141c2c08a: adc r9, rcx
    r9 = t355;

    // 0x141c2c08d: sub rdx, rax
    rdx = t356;

    // 0x141c2c090: mov rax, rsi
    rax = v8266;

    // 0x141c2c093: sbb rax, rcx
    rax = t357;

    // 0x141c2c096: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3834;

    // 0x141c2c09d: imul rax, rsi
    rax = t358;

    // 0x141c2c0a1: imul rdx, rsi
    rdx = t359;

    // 0x141c2c0a5: add rdx, rdi
    rdx = t360;

    // 0x141c2c0a8: adc rax, r9
    rax = t361;

    // 0x141c2c0ab: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v4239;

    // 0x141c2c0e4: add rax, qword ptr [rbp - 0x158]
    rax = t362;

    // 0x141c2c0eb: imul rax, r14
    rax = t363;

    // 0x141c2c0ef: mov rdi, qword ptr [rbp - 0x20]
    rdi = t364;

    // 0x141c2c0f3: sub rdi, rax
    rdi = t365;

    // 0x141c2c0f6: imul rdi, qword ptr [rbp - 0x10]
    rdi = t366;

    // 0x141c2c10f: add rdx, qword ptr [rbp - 0x160]
    rdx = t367;

    // 0x141c2c116: mov rsi, qword ptr [rbp - 0x168]
    rsi = v6056;

    // 0x141c2c11d: sub rdx, rsi
    rdx = t368;

    // 0x141c2c120: sub rdx, rax
    rdx = t369;

    // 0x141c2c123: sub rdx, rdi
    rdx = t370;

    // 0x141c2c130: add rcx, rdx
    rcx = t371;

    // 0x141c2c133: add rax, rsi
    rax = t372;

    // 0x141c2c136: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v5507;

    // 0x141c2c13d: add rsi, qword ptr [rbp - 0xe0]
    rsi = t373;

    // 0x141c2c14e: imul rdx, rsi
    rdx = t374;

    // 0x141c2c152: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6026;

    // 0x141c2c156: sub rsi, rax
    rsi = t375;

    // 0x141c2c159: add rdx, rax
    rdx = t376;

    // 0x141c2c15c: sub rsi, rdi
    rsi = t377;

    // 0x141c2c15f: add rdx, rdi
    rdx = t378;

    // 0x141c2c162: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4067;

    // 0x141c2c169: imul rcx, rbx
    rcx = v8491;

    // 0x141c2c16d: sub rsi, rcx
    rsi = t379;

    // 0x141c2c170: add rdx, rcx
    rdx = t380;

    // 0x141c2c173: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3864;

    // 0x141c2c17a: imul rsi, r11
    rsi = t381;

    // 0x141c2c17e: add rdx, rsi
    rdx = t382;

    // 0x141c2c189: mov rcx, qword ptr [rbp - 0x200]
    rcx = v4006;

    // 0x141c2c190: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v4388;

    // 0x141c2c19b: mov rax, qword ptr [rbp - 0x108]
    rax = v3985;

    // 0x141c2c1a5: add rdx, rcx
    rdx = v8608;

    // 0x141c2c1a8: add rdx, qword ptr [rbp - 0xb0]
    rdx = v5254;

    // 0x141c2c1bf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4254;

    // 0x141c2c1c6: mov rax, qword ptr [rbp - 0xe8]
    rax = v4401;

    // 0x141c2c1dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5463;

    // 0x141c2c1e1: imul rcx, rdi
    rcx = t383;

    // 0x141c2c1ef: sub rax, rcx
    rax = t384;

    // 0x141c2c1f2: mov r8, qword ptr [rbp - 0x18]
    r8 = v6125;

    // 0x141c2c1f6: imul rax, r8
    rax = v8687;

    // 0x141c2c1fa: add rax, rcx
    rax = t385;

    // 0x141c2c1fd: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6596;

    // 0x141c2c201: sub rdx, rax
    rdx = t386;

    // 0x141c2c20e: add rcx, rdx
    rcx = t387;

    // 0x141c2c211: mov r10, qword ptr [rbp - 0x30]
    r10 = v6752;

    // 0x141c2c215: imul rcx, r10
    rcx = t388;

    // 0x141c2c219: sub r13, rax
    r13 = t389;

    // 0x141c2c21c: sub r13, rcx
    r13 = t390;

    // 0x141c2c229: add rdx, r13
    rdx = t391;

    // 0x141c2c22c: add rax, rsi
    rax = t392;

    // 0x141c2c22f: add rax, rcx
    rax = t393;

    // 0x141c2c23c: add rcx, rax
    rcx = t394;

    // 0x141c2c23f: imul rdx, r11
    rdx = t395;

    // 0x141c2c243: add rcx, rdx
    rcx = t396;

    // 0x141c2c25b: add rax, qword ptr [rbp - 0x178]
    rax = t397;

    // 0x141c2c274: imul rax, rdi
    rax = t398;

    // 0x141c2c282: imul rcx, rdi
    rcx = t399;

    // 0x141c2c290: add rdx, rcx
    rdx = t400;

    // 0x141c2c293: imul rdx, r8
    rdx = v8853;

    // 0x141c2c297: sub rcx, rdx
    rcx = t401;

    // 0x141c2c2a4: add rsi, rcx
    rsi = t402;

    // 0x141c2c2a7: imul rsi, qword ptr [rbp - 0x38]
    rsi = t403;

    // 0x141c2c2ac: sub rcx, rsi
    rcx = t404;

    // 0x141c2c2b9: add rdi, rcx
    rdi = t405;

    // 0x141c2c2bc: imul rdi, qword ptr [rbp - 0x70]
    rdi = v8897;

    // 0x141c2c2c1: sub rcx, rdi
    rcx = t406;

    // 0x141c2c2ce: lea r9, [rcx + r8]
    r9 = t407;

    // 0x141c2c2d2: imul r9, r10
    r9 = t408;

    // 0x141c2c2d6: sub rcx, r9
    rcx = t409;

    // 0x141c2c2e3: add r10, rcx
    r10 = t410;

    // 0x141c2c2e6: imul r10, rbx
    r10 = v8935;

    // 0x141c2c2ea: sub rcx, r10
    rcx = t411;

    // 0x141c2c2ed: add rcx, r8
    rcx = t412;

    // 0x141c2c2f0: imul rcx, r11
    rcx = t413;

    // 0x141c2c2f4: add rax, qword ptr [rbp - 0x80]
    rax = t414;

    // 0x141c2c2f8: add rax, rdx
    rax = t415;

    // 0x141c2c2fb: add rax, rsi
    rax = t416;

    // 0x141c2c2fe: add rax, rdi
    rax = t417;

    // 0x141c2c301: add rax, r9
    rax = t418;

    // 0x141c2c304: add rax, r10
    rax = t419;

    // 0x141c2c307: add rax, rcx
    rax = t420;

    // 0x141c2c314: add rcx, rax
    rcx = t421;

    // 0x141c2c317: add rcx, qword ptr [rbp - 0x40]
    rcx = t422;

    // 0x141c2c322: pop rbp
    rbp = v2057;

    // 0x14049b19a: mov rsp, r12
    rsp = v7600;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7117;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7320;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7661;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7674;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7756;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7971;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8006;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8037;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8056;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8069;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8358;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t423;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8585;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v9073;

    // 0x140043b5b: mov rdi, rdx
    rdi = v9124;

    // 0x140043b5e: mov rbx, rcx
    rbx = v9067;

    // 0x140043b6b: mov rdx, rcx
    rdx = v9067;

    // 0x140043b6e: imul rdx, rax
    rdx = t424;

    // 0x140043b72: mov r15, rdx
    r15 = v9343;

    // 0x140043b75: shr r15, 0x20
    r15 = t425;

    // 0x140043b79: mov rcx, rdx
    rcx = v9343;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t426;

    // 0x140043b80: shr r15, cl
    r15 = t427;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t428;

    // 0x140043b90: imul r15, rax
    r15 = t429;

    // 0x140043b94: xor r15, rbx
    r15 = t430;

    // 0x140043ba1: imul rax, r15
    rax = t431;

    // 0x140043baf: xor r8, rax
    r8 = t432;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v9414;

    // 0x14027c200: mov rax, rcx
    rax = v9416;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t433;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t434;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t449;
    *(uint8_t*)0x7fff001fee96 = t450;
    *(uint8_t*)0x7fff001fee95 = t451;
    *(uint8_t*)0x7fff001fee94 = t452;
    *(uint8_t*)0x7fff001fee93 = t453;
    *(uint8_t*)0x7fff001fee92 = t454;
    *(uint8_t*)0x7fff001fee91 = t455;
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
    *(uint8_t*)0x7fff001feecf = t456;
    *(uint8_t*)0x7fff001feece = t457;
    *(uint8_t*)0x7fff001feecd = t458;
    *(uint8_t*)0x7fff001feecc = t459;
    *(uint8_t*)0x7fff001feecb = t460;
    *(uint8_t*)0x7fff001feeca = t461;
    *(uint8_t*)0x7fff001feec9 = t462;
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
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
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
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t484;
    *(uint8_t*)0x7fff001fef46 = t485;
    *(uint8_t*)0x7fff001fef45 = t486;
    *(uint8_t*)0x7fff001fef44 = t487;
    *(uint8_t*)0x7fff001fef43 = t488;
    *(uint8_t*)0x7fff001fef42 = t489;
    *(uint8_t*)0x7fff001fef41 = t490;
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
    *(uint8_t*)0x7fff001fef67 = t491;
    *(uint8_t*)0x7fff001fef66 = t492;
    *(uint8_t*)0x7fff001fef65 = t493;
    *(uint8_t*)0x7fff001fef64 = t494;
    *(uint8_t*)0x7fff001fef63 = t495;
    *(uint8_t*)0x7fff001fef62 = t496;
    *(uint8_t*)0x7fff001fef61 = t497;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t498;
    *(uint8_t*)0x7fff001fef96 = t499;
    *(uint8_t*)0x7fff001fef95 = t500;
    *(uint8_t*)0x7fff001fef94 = t501;
    *(uint8_t*)0x7fff001fef93 = t502;
    *(uint8_t*)0x7fff001fef92 = t503;
    *(uint8_t*)0x7fff001fef91 = t504;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t505;
    *(uint8_t*)0x7fff001fef9e = t506;
    *(uint8_t*)0x7fff001fef9d = t507;
    *(uint8_t*)0x7fff001fef9c = t508;
    *(uint8_t*)0x7fff001fef9b = t509;
    *(uint8_t*)0x7fff001fef9a = t510;
    *(uint8_t*)0x7fff001fef99 = t511;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404714fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab4fc5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab4fd3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ab4fe5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141ab4ff7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141ab500c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141c2add0: push rbp
    *(uint8_t*)0x7fff001fee37 = t491;
    *(uint8_t*)0x7fff001fee36 = t492;
    *(uint8_t*)0x7fff001fee35 = t493;
    *(uint8_t*)0x7fff001fee34 = t494;
    *(uint8_t*)0x7fff001fee33 = t495;
    *(uint8_t*)0x7fff001fee32 = t496;
    *(uint8_t*)0x7fff001fee31 = t497;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c2ade3: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2831;

    // 0x141c2adfb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x141c2ae22: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2876;

    // 0x141c2ae30: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2893;

    // 0x141c2ae4e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8854f994c03601af;

    // 0x141c2ae61: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8854f994c03601b0;

    // 0x141c2ae68: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2961;

    // 0x141c2ae7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5bf2152db148578;

    // 0x141c2ae82: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2991;

    // 0x141c2ae93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5bf2152db148577;

    // 0x141c2aea2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3027;

    // 0x141c2aeb0: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x141c2aece: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc4;
    *(uint8_t*)0x7fff001fed16 = 0x29;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0x1;
    *(uint8_t*)0x7fff001fed12 = 0xbd;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3082;

    // 0x141c2aede: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v3103;

    // 0x141c2aef1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x548371d839323448;

    // 0x141c2aefa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3139;

    // 0x141c2af78: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t519;
    *(uint8_t*)0x7fff001fedf6 = t520;
    *(uint8_t*)0x7fff001fedf5 = t521;
    *(uint8_t*)0x7fff001fedf4 = t522;
    *(uint8_t*)0x7fff001fedf3 = t523;
    *(uint8_t*)0x7fff001fedf2 = t524;
    *(uint8_t*)0x7fff001fedf1 = t525;
    *(uint64_t*)0x7fff001fedf0 = v3166;

    // 0x141c2afd3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x141c2afd6: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v3315;

    // 0x141c2aff0: sete byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t533;
    *(uint8_t*)0x7fff001fee2c = t533;

    // 0x141c2b001: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t534;
    *(uint8_t*)0x7fff001fee2d = t534;

    // 0x141c2b012: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t535;
    *(uint8_t*)0x7fff001fee2e = t535;

    // 0x141c2b087: cmp rdi, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x141c2b09e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t537;
    *(uint8_t*)0x7fff001fec96 = t538;
    *(uint8_t*)0x7fff001fec95 = t539;
    *(uint8_t*)0x7fff001fec94 = t540;
    *(uint8_t*)0x7fff001fec93 = t541;
    *(uint8_t*)0x7fff001fec92 = t542;
    *(uint8_t*)0x7fff001fec91 = t543;
    *(uint64_t*)0x7fff001fec90 = v3520;

    // 0x141c2b0ca: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = t544;
    *(uint8_t*)0x7fff001fec86 = t545;
    *(uint8_t*)0x7fff001fec85 = t546;
    *(uint8_t*)0x7fff001fec84 = t547;
    *(uint8_t*)0x7fff001fec83 = t548;
    *(uint8_t*)0x7fff001fec82 = t549;
    *(uint8_t*)0x7fff001fec81 = t550;
    *(uint64_t*)0x7fff001fec80 = v3585;

    // 0x141c2b0db: cmp r14, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x141c2b118: cmp r13, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x141c2b11f: mov ecx, r11d
    *(bytes<0>*)<sym> = t553;

    // 0x141c2b135: mov dword ptr [rbp - 0xb4], r11d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x141c2b145: movzx r9d, r9b
    *(bytes<0>*)<sym> = t554;
    *(bytes<0>*)<sym> = t555;

    // 0x141c2b149: and r9d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x141c2b14c: or r9d, edi
    *(bytes<0>*)<sym> = t557;

    // 0x141c2b14f: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = t558;
    *(uint8_t*)0x7fff001fec3e = t559;
    *(uint8_t*)0x7fff001fec3d = t560;
    *(uint8_t*)0x7fff001fec3c = t561;
    *(uint8_t*)0x7fff001fec3b = t562;
    *(uint8_t*)0x7fff001fec3a = t563;
    *(uint8_t*)0x7fff001fec39 = t564;
    *(uint64_t*)0x7fff001fec38 = v3834;

    // 0x141c2b159: movzx ecx, cl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x141c2b15c: and ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x141c2b161: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t568;
    *(uint8_t*)0x7fff001fed5e = t569;
    *(uint8_t*)0x7fff001fed5d = t570;
    *(uint8_t*)0x7fff001fed5c = t571;
    *(uint8_t*)0x7fff001fed5b = t572;
    *(uint8_t*)0x7fff001fed5a = t573;
    *(uint8_t*)0x7fff001fed59 = t574;
    *(uint64_t*)0x7fff001fed58 = v3864;

    // 0x141c2b178: mov r10d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x141c2b17d: movzx r11d, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x141c2b184: or esi, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x141c2b1dc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t579;
    *(uint8_t*)0x7fff001fed2e = t580;
    *(uint8_t*)0x7fff001fed2d = t581;
    *(uint8_t*)0x7fff001fed2c = t582;
    *(uint8_t*)0x7fff001fed2b = t583;
    *(uint8_t*)0x7fff001fed2a = t584;
    *(uint8_t*)0x7fff001fed29 = t585;
    *(uint64_t*)0x7fff001fed28 = v3985;

    // 0x141c2b1f0: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t586;
    *(uint8_t*)0x7fff001fec36 = t587;
    *(uint8_t*)0x7fff001fec35 = t588;
    *(uint8_t*)0x7fff001fec34 = t589;
    *(uint8_t*)0x7fff001fec33 = t590;
    *(uint8_t*)0x7fff001fec32 = t591;
    *(uint8_t*)0x7fff001fec31 = t592;
    *(uint64_t*)0x7fff001fec30 = v4006;

    // 0x141c2b204: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t593;
    *(uint8_t*)0x7fff001fede6 = t594;
    *(uint8_t*)0x7fff001fede5 = t595;
    *(uint8_t*)0x7fff001fede4 = t596;
    *(uint8_t*)0x7fff001fede3 = t597;
    *(uint8_t*)0x7fff001fede2 = t598;
    *(uint8_t*)0x7fff001fede1 = t599;
    *(uint64_t*)0x7fff001fede0 = v4027;

    // 0x141c2b215: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t600;
    *(uint8_t*)0x7fff001fec9e = t601;
    *(uint8_t*)0x7fff001fec9d = t602;
    *(uint8_t*)0x7fff001fec9c = t603;
    *(uint8_t*)0x7fff001fec9b = t604;
    *(uint8_t*)0x7fff001fec9a = t605;
    *(uint8_t*)0x7fff001fec99 = t606;
    *(uint64_t*)0x7fff001fec98 = v4048;

    // 0x141c2b21f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4067;

    // 0x141c2b22c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t607;
    *(uint8_t*)0x7fff001fed36 = t608;
    *(uint8_t*)0x7fff001fed35 = t609;
    *(uint8_t*)0x7fff001fed34 = t610;
    *(uint8_t*)0x7fff001fed33 = t611;
    *(uint8_t*)0x7fff001fed32 = t612;
    *(uint8_t*)0x7fff001fed31 = t613;
    *(uint64_t*)0x7fff001fed30 = v4082;

    // 0x141c2b236: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t614;
    *(uint8_t*)0x7fff001fed46 = t615;
    *(uint8_t*)0x7fff001fed45 = t616;
    *(uint8_t*)0x7fff001fed44 = t617;
    *(uint8_t*)0x7fff001fed43 = t618;
    *(uint8_t*)0x7fff001fed42 = t619;
    *(uint8_t*)0x7fff001fed41 = t620;
    *(uint64_t*)0x7fff001fed40 = v4100;

    // 0x141c2b2c8: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t621;
    *(uint8_t*)0x7fff001fec7e = t622;
    *(uint8_t*)0x7fff001fec7d = t623;
    *(uint8_t*)0x7fff001fec7c = t624;
    *(uint8_t*)0x7fff001fec7b = t625;
    *(uint8_t*)0x7fff001fec7a = t626;
    *(uint8_t*)0x7fff001fec79 = t627;
    *(uint64_t*)0x7fff001fec78 = v4192;

    // 0x141c2b2d8: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t628;
    *(uint8_t*)0x7fff001fec56 = t629;
    *(uint8_t*)0x7fff001fec55 = t630;
    *(uint8_t*)0x7fff001fec54 = t631;
    *(uint8_t*)0x7fff001fec53 = t632;
    *(uint8_t*)0x7fff001fec52 = t633;
    *(uint8_t*)0x7fff001fec51 = t634;
    *(uint64_t*)0x7fff001fec50 = v4207;

    // 0x141c2b2e8: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t635;
    *(uint8_t*)0x7fff001fec5e = t636;
    *(uint8_t*)0x7fff001fec5d = t637;
    *(uint8_t*)0x7fff001fec5c = t638;
    *(uint8_t*)0x7fff001fec5b = t639;
    *(uint8_t*)0x7fff001fec5a = t640;
    *(uint8_t*)0x7fff001fec59 = t641;
    *(uint64_t*)0x7fff001fec58 = v4222;

    // 0x141c2b2fb: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t642;
    *(uint8_t*)0x7fff001fec4e = t643;
    *(uint8_t*)0x7fff001fec4d = t644;
    *(uint8_t*)0x7fff001fec4c = t645;
    *(uint8_t*)0x7fff001fec4b = t646;
    *(uint8_t*)0x7fff001fec4a = t647;
    *(uint8_t*)0x7fff001fec49 = t648;
    *(uint64_t*)0x7fff001fec48 = v4239;

    // 0x141c2b306: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x25;
    *(uint8_t*)0x7fff001fed26 = 0xe;
    *(uint8_t*)0x7fff001fed25 = 0x66;
    *(uint8_t*)0x7fff001fed24 = 0x40;
    *(uint8_t*)0x7fff001fed23 = 0x9d;
    *(uint8_t*)0x7fff001fed22 = 0xce;
    *(uint8_t*)0x7fff001fed21 = 0xc6;
    *(uint64_t*)0x7fff001fed20 = v4254;

    // 0x141c2b312: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t649;
    *(uint8_t*)0x7fff001fecb6 = t650;
    *(uint8_t*)0x7fff001fecb5 = t651;
    *(uint8_t*)0x7fff001fecb4 = t652;
    *(uint8_t*)0x7fff001fecb3 = t653;
    *(uint8_t*)0x7fff001fecb2 = t654;
    *(uint8_t*)0x7fff001fecb1 = t655;
    *(uint64_t*)0x7fff001fecb0 = v4267;

    // 0x141c2b31e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4280;

    // 0x141c2b32a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t656;
    *(uint8_t*)0x7fff001fed76 = t657;
    *(uint8_t*)0x7fff001fed75 = t658;
    *(uint8_t*)0x7fff001fed74 = t659;
    *(uint8_t*)0x7fff001fed73 = t660;
    *(uint8_t*)0x7fff001fed72 = t661;
    *(uint8_t*)0x7fff001fed71 = t662;
    *(uint64_t*)0x7fff001fed70 = v4293;

    // 0x141c2b349: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t663;
    *(uint8_t*)0x7fff001fed6e = t664;
    *(uint8_t*)0x7fff001fed6d = t665;
    *(uint8_t*)0x7fff001fed6c = t666;
    *(uint8_t*)0x7fff001fed6b = t667;
    *(uint8_t*)0x7fff001fed6a = t668;
    *(uint8_t*)0x7fff001fed69 = t669;
    *(uint64_t*)0x7fff001fed68 = v4310;

    // 0x141c2b358: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t670;
    *(uint8_t*)0x7fff001fed3e = t671;
    *(uint8_t*)0x7fff001fed3d = t672;
    *(uint8_t*)0x7fff001fed3c = t673;
    *(uint8_t*)0x7fff001fed3b = t674;
    *(uint8_t*)0x7fff001fed3a = t675;
    *(uint8_t*)0x7fff001fed39 = t676;
    *(uint64_t*)0x7fff001fed38 = v4323;

    // 0x141c2b367: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t677;
    *(uint8_t*)0x7fff001fec76 = t678;
    *(uint8_t*)0x7fff001fec75 = t679;
    *(uint8_t*)0x7fff001fec74 = t680;
    *(uint8_t*)0x7fff001fec73 = t681;
    *(uint8_t*)0x7fff001fec72 = t682;
    *(uint8_t*)0x7fff001fec71 = t683;
    *(uint64_t*)0x7fff001fec70 = v4336;

    // 0x141c2b376: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4349;

    // 0x141c2b385: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4362;

    // 0x141c2b394: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t684;
    *(uint8_t*)0x7fff001fedce = t685;
    *(uint8_t*)0x7fff001fedcd = t686;
    *(uint8_t*)0x7fff001fedcc = t687;
    *(uint8_t*)0x7fff001fedcb = t688;
    *(uint8_t*)0x7fff001fedca = t689;
    *(uint8_t*)0x7fff001fedc9 = t690;
    *(uint64_t*)0x7fff001fedc8 = v4375;

    // 0x141c2b3a0: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4388;

    // 0x141c2b3af: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x17;
    *(uint8_t*)0x7fff001fed4e = 0x5a;
    *(uint8_t*)0x7fff001fed4d = 0x7a;
    *(uint8_t*)0x7fff001fed4c = 0xdf;
    *(uint8_t*)0x7fff001fed4b = 0x80;
    *(uint8_t*)0x7fff001fed4a = 0xda;
    *(uint8_t*)0x7fff001fed49 = 0xc;
    *(uint64_t*)0x7fff001fed48 = v4401;

    // 0x141c2b3be: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x4e;
    *(uint8_t*)0x7fff001fed56 = 0x3c;
    *(uint8_t*)0x7fff001fed55 = 0x5e;
    *(uint8_t*)0x7fff001fed54 = 0x9c;
    *(uint8_t*)0x7fff001fed53 = 0xfe;
    *(uint8_t*)0x7fff001fed52 = 0x80;
    *(uint8_t*)0x7fff001fed51 = 0x2;
    *(uint64_t*)0x7fff001fed50 = v4414;

    // 0x141c2b3cd: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4427;

    // 0x141c2b3d9: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4440;

    // 0x141c2b3e8: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4453;

    // 0x141c2b487: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4639;

    // 0x141c2b4b5: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x141c2b4d8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t691;
    *(uint8_t*)0x7fff001fee0e = t692;
    *(uint8_t*)0x7fff001fee0d = t693;
    *(uint8_t*)0x7fff001fee0c = t694;
    *(uint8_t*)0x7fff001fee0b = t695;
    *(uint8_t*)0x7fff001fee0a = t696;
    *(uint8_t*)0x7fff001fee09 = t697;
    *(uint64_t*)0x7fff001fee08 = v4730;

    // 0x141c2b4f9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4764;

    // 0x141c2b532: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v4306;

    // 0x141c2b569: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v4308;

    // 0x141c2b5a4: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xf8;
    *(uint8_t*)0x7fff001fedde = 0xdf;
    *(uint8_t*)0x7fff001feddd = 0xdc;
    *(uint8_t*)0x7fff001feddc = 0x7d;
    *(uint8_t*)0x7fff001feddb = 0xc1;
    *(uint8_t*)0x7fff001fedda = 0xb5;
    *(uint8_t*)0x7fff001fedd9 = 0xc6;
    *(uint64_t*)0x7fff001fedd8 = v2863;

    // 0x141c2b5c2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5029;

    // 0x141c2b67d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5237;

    // 0x141c2b693: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5254;

    // 0x141c2b6ca: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0xff;
    *(uint8_t*)0x7fff001fec1d = 0xff;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xff;
    *(uint8_t*)0x7fff001fec18 = 0xff;
    *(uint128_t*)0x7fff001fec10 = 0xffffffffffffffffc429808101bd04c6;

    // 0x141c2b701: mov word ptr [rcx + r13], r8w
    *(uint16_t*)0x7fff001fec10 = 0xfb56;

    // 0x141c2b70e: mov qword ptr [r8 + r14], rcx
    *(uint8_t*)0x7fff001fec17 = 0x44;
    *(uint8_t*)0x7fff001fec16 = 0x54;
    *(uint8_t*)0x7fff001fec15 = 0x9e;
    *(uint8_t*)0x7fff001fec14 = 0x82;
    *(uint8_t*)0x7fff001fec13 = 0x42;
    *(uint8_t*)0x7fff001fec12 = 0x67;
    *(uint8_t*)0x7fff001fec11 = 0xf;
    *(uint64_t*)0x7fff001fec10 = v5380;

    // 0x141c2b729: cmp rdx, rax
    *(bytes<0>*)<sym> = t698;

    // 0x141c2b73a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x44;
    *(uint8_t*)0x7fff001fecc6 = 0x54;
    *(uint8_t*)0x7fff001fecc5 = 0x9e;
    *(uint8_t*)0x7fff001fecc4 = 0x82;
    *(uint8_t*)0x7fff001fecc3 = 0x42;
    *(uint8_t*)0x7fff001fecc2 = 0x67;
    *(uint8_t*)0x7fff001fecc1 = 0xf;
    *(uint64_t*)0x7fff001fecc0 = v5432;

    // 0x141c2b74f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x44;
    *(uint8_t*)0x7fff001fedee = 0x54;
    *(uint8_t*)0x7fff001feded = 0x9e;
    *(uint8_t*)0x7fff001fedec = 0x82;
    *(uint8_t*)0x7fff001fedeb = 0x42;
    *(uint8_t*)0x7fff001fedea = 0x67;
    *(uint8_t*)0x7fff001fede9 = 0xf;
    *(uint64_t*)0x7fff001fede8 = v5447;

    // 0x141c2b757: and r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x141c2b767: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5479;

    // 0x141c2b77c: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t700;
    *(uint8_t*)0x7fff001fec8e = t701;
    *(uint8_t*)0x7fff001fec8d = t702;
    *(uint8_t*)0x7fff001fec8c = t703;
    *(uint8_t*)0x7fff001fec8b = t704;
    *(uint8_t*)0x7fff001fec8a = t705;
    *(uint8_t*)0x7fff001fec89 = t706;
    *(uint64_t*)0x7fff001fec88 = v5507;

    // 0x141c2b7ac: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5546;

    // 0x141c2b7e3: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x55;
    *(uint8_t*)0x7fff001fece6 = 0xb0;
    *(uint8_t*)0x7fff001fece5 = 0xec;
    *(uint8_t*)0x7fff001fece4 = 0x9b;
    *(uint8_t*)0x7fff001fece3 = 0x2d;
    *(uint8_t*)0x7fff001fece2 = 0xbd;
    *(uint8_t*)0x7fff001fece1 = 0x10;
    *(uint64_t*)0x7fff001fece0 = v5584;

    // 0x141c2b847: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5697;

    // 0x141c2b915: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t707;
    *(uint8_t*)0x7fff001fecbe = t708;
    *(uint8_t*)0x7fff001fecbd = t709;
    *(uint8_t*)0x7fff001fecbc = t710;
    *(uint8_t*)0x7fff001fecbb = t711;
    *(uint8_t*)0x7fff001fecba = t712;
    *(uint8_t*)0x7fff001fecb9 = t713;
    *(uint64_t*)0x7fff001fecb8 = v5931;

    // 0x141c2b956: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t714;
    *(uint8_t*)0x7fff001fecd6 = t715;
    *(uint8_t*)0x7fff001fecd5 = t716;
    *(uint8_t*)0x7fff001fecd4 = t717;
    *(uint8_t*)0x7fff001fecd3 = t718;
    *(uint8_t*)0x7fff001fecd2 = t719;
    *(uint8_t*)0x7fff001fecd1 = t720;
    *(uint64_t*)0x7fff001fecd0 = v5542;

    // 0x141c2b960: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t721;
    *(uint8_t*)0x7fff001fedce = t722;
    *(uint8_t*)0x7fff001fedcd = t723;
    *(uint8_t*)0x7fff001fedcc = t724;
    *(uint8_t*)0x7fff001fedcb = t725;
    *(uint8_t*)0x7fff001fedca = t726;
    *(uint8_t*)0x7fff001fedc9 = t727;
    *(uint64_t*)0x7fff001fedc8 = v6026;

    // 0x141c2b964: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t728;
    *(uint8_t*)0x7fff001fee0e = t729;
    *(uint8_t*)0x7fff001fee0d = t730;
    *(uint8_t*)0x7fff001fee0c = t731;
    *(uint8_t*)0x7fff001fee0b = t732;
    *(uint8_t*)0x7fff001fee0a = t733;
    *(uint8_t*)0x7fff001fee09 = t734;
    *(uint64_t*)0x7fff001fee08 = v5463;

    // 0x141c2b96c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t735;
    *(uint8_t*)0x7fff001fecce = t736;
    *(uint8_t*)0x7fff001feccd = t737;
    *(uint8_t*)0x7fff001feccc = t738;
    *(uint8_t*)0x7fff001feccb = t739;
    *(uint8_t*)0x7fff001fecca = t740;
    *(uint8_t*)0x7fff001fecc9 = t741;
    *(uint64_t*)0x7fff001fecc8 = v6056;

    // 0x141c2b976: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t742;
    *(uint8_t*)0x7fff001fecde = t743;
    *(uint8_t*)0x7fff001fecdd = t744;
    *(uint8_t*)0x7fff001fecdc = t745;
    *(uint8_t*)0x7fff001fecdb = t746;
    *(uint8_t*)0x7fff001fecda = t747;
    *(uint8_t*)0x7fff001fecd9 = t748;
    *(uint64_t*)0x7fff001fecd8 = v6071;

    // 0x141c2b97d: add qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t753;
    *(uint8_t*)0x7fff001fee12 = t754;
    *(uint8_t*)0x7fff001fee11 = t755;
    *(uint64_t*)0x7fff001fee10 = t364;

    // 0x141c2b99e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6125;

    // 0x141c2b9c3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t756;
    *(uint8_t*)0x7fff001fecee = t757;
    *(uint8_t*)0x7fff001feced = t758;
    *(uint8_t*)0x7fff001fecec = t759;
    *(uint8_t*)0x7fff001feceb = t760;
    *(uint8_t*)0x7fff001fecea = t761;
    *(uint8_t*)0x7fff001fece9 = t762;
    *(uint64_t*)0x7fff001fece8 = v6166;

    // 0x141c2b9ce: mov byte ptr [rbp - 6], r13b
    *(uint8_t*)0x7fff001fee2a = t763;
    *(uint8_t*)0x7fff001fee2a = t763;

    // 0x141c2ba11: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t764;
    *(uint8_t*)0x7fff001fecf6 = t765;
    *(uint8_t*)0x7fff001fecf5 = t766;
    *(uint8_t*)0x7fff001fecf4 = t767;
    *(uint8_t*)0x7fff001fecf3 = t768;
    *(uint8_t*)0x7fff001fecf2 = t769;
    *(uint8_t*)0x7fff001fecf1 = t770;
    *(uint64_t*)0x7fff001fecf0 = v6252;

    // 0x141c2ba1c: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = t771;
    *(uint8_t*)0x7fff001fee29 = t771;

    // 0x141c2ba5c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t772;
    *(uint8_t*)0x7fff001fecfe = t773;
    *(uint8_t*)0x7fff001fecfd = t774;
    *(uint8_t*)0x7fff001fecfc = t775;
    *(uint8_t*)0x7fff001fecfb = t776;
    *(uint8_t*)0x7fff001fecfa = t777;
    *(uint8_t*)0x7fff001fecf9 = t778;
    *(uint64_t*)0x7fff001fecf8 = v6336;

    // 0x141c2ba66: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t779;
    *(uint8_t*)0x7fff001fee2b = t779;

    // 0x141c2baa0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x44;
    *(uint8_t*)0x7fff001fed06 = 0x54;
    *(uint8_t*)0x7fff001fed05 = 0x9e;
    *(uint8_t*)0x7fff001fed04 = 0x82;
    *(uint8_t*)0x7fff001fed03 = 0x42;
    *(uint8_t*)0x7fff001fed02 = 0x67;
    *(uint8_t*)0x7fff001fed01 = 0xf;
    *(uint64_t*)0x7fff001fed00 = v6404;

    // 0x141c2baab: mov qword ptr [r14 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5830;

    // 0x141c2bad2: movzx eax, r15b
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x141c2bad6: and eax, r12d
    *(bytes<0>*)<sym> = t782;

    // 0x141c2bb07: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t783;
    *(uint8_t*)0x7fff001fed0e = t784;
    *(uint8_t*)0x7fff001fed0d = t785;
    *(uint8_t*)0x7fff001fed0c = t786;
    *(uint8_t*)0x7fff001fed0b = t787;
    *(uint8_t*)0x7fff001fed0a = t788;
    *(uint8_t*)0x7fff001fed09 = t789;
    *(uint64_t*)0x7fff001fed08 = v6528;

    // 0x141c2bb3e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t790;
    *(uint8_t*)0x7fff001fedbe = t791;
    *(uint8_t*)0x7fff001fedbd = t792;
    *(uint8_t*)0x7fff001fedbc = t793;
    *(uint8_t*)0x7fff001fedbb = t794;
    *(uint8_t*)0x7fff001fedba = t795;
    *(uint8_t*)0x7fff001fedb9 = t796;
    *(uint64_t*)0x7fff001fedb8 = v6596;

    // 0x141c2bbb8: movzx edx, dl
    *(bytes<0>*)<sym> = t797;
    *(bytes<0>*)<sym> = t798;

    // 0x141c2bbbb: and edx, esi
    *(bytes<0>*)<sym> = t799;

    // 0x141c2bbc4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t800;
    *(uint8_t*)0x7fff001fee06 = t801;
    *(uint8_t*)0x7fff001fee05 = t802;
    *(uint8_t*)0x7fff001fee04 = t803;
    *(uint8_t*)0x7fff001fee03 = t804;
    *(uint8_t*)0x7fff001fee02 = t805;
    *(uint8_t*)0x7fff001fee01 = t806;
    *(uint64_t*)0x7fff001fee00 = v6752;

    // 0x141c2bc28: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t807;
    *(uint8_t*)0x7fff001fedf6 = t808;
    *(uint8_t*)0x7fff001fedf5 = t809;
    *(uint8_t*)0x7fff001fedf4 = t810;
    *(uint8_t*)0x7fff001fedf3 = t811;
    *(uint8_t*)0x7fff001fedf2 = t812;
    *(uint8_t*)0x7fff001fedf1 = t813;
    *(uint64_t*)0x7fff001fedf0 = v6878;

    // 0x141c2bc64: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t814;
    *(uint8_t*)0x7fff001fedfe = t815;
    *(uint8_t*)0x7fff001fedfd = t816;
    *(uint8_t*)0x7fff001fedfc = t817;
    *(uint8_t*)0x7fff001fedfb = t818;
    *(uint8_t*)0x7fff001fedfa = t819;
    *(uint8_t*)0x7fff001fedf9 = t820;
    *(uint64_t*)0x7fff001fedf8 = v6504;

    // 0x141c2bc7e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6645;

    // 0x141c2bc9d: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t821;
    *(uint8_t*)0x7fff001fee26 = t822;
    *(uint8_t*)0x7fff001fee25 = t823;
    *(uint8_t*)0x7fff001fee24 = t824;
    *(uint8_t*)0x7fff001fee23 = t825;
    *(uint8_t*)0x7fff001fee22 = t826;
    *(uint8_t*)0x7fff001fee21 = t827;
    *(uint64_t*)0x7fff001fee20 = v6982;

    // 0x141c2bcda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7135;

    // 0x141c2bd90: movzx eax, al
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x141c2bdd7: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xff670f86;

    // 0x141c2bde0: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c2be04: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x9e8243;

    // 0x141c2be1b: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xff9e8243;

    // 0x141c2be23: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c2be31: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t830;
    *(uint8_t*)0x7fff001fee46 = t831;
    *(uint8_t*)0x7fff001fee45 = t832;
    *(uint8_t*)0x7fff001fee44 = t833;
    *(uint8_t*)0x7fff001fee43 = t834;
    *(uint8_t*)0x7fff001fee42 = t835;
    *(uint8_t*)0x7fff001fee41 = t836;
    *(uint64_t*)0x7fff001fee40 = v7602;

    // 0x141c2be35: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v7117;

    // 0x141c2be3a: mov qword ptr [r12 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v7161;

    // 0x141c2be43: mov qword ptr [r12 + 0x10], rdx
    *(uint64_t*)0x7fff001fee50 = v7637;

    // 0x141c2be48: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t844;
    *(uint8_t*)0x7fff001fee76 = t845;
    *(uint8_t*)0x7fff001fee75 = t846;
    *(uint8_t*)0x7fff001fee74 = t847;
    *(uint8_t*)0x7fff001fee73 = t848;
    *(uint8_t*)0x7fff001fee72 = t849;
    *(uint8_t*)0x7fff001fee71 = t850;
    *(uint64_t*)0x7fff001fee70 = v7320;

    // 0x141c2be54: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t851;
    *(uint8_t*)0x7fff001fee96 = t852;
    *(uint8_t*)0x7fff001fee95 = t853;
    *(uint8_t*)0x7fff001fee94 = t854;
    *(uint8_t*)0x7fff001fee93 = t855;
    *(uint8_t*)0x7fff001fee92 = t856;
    *(uint8_t*)0x7fff001fee91 = t857;
    *(uint64_t*)0x7fff001fee90 = v7661;

    // 0x141c2be60: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t858;
    *(uint8_t*)0x7fff001feece = t859;
    *(uint8_t*)0x7fff001feecd = t860;
    *(uint8_t*)0x7fff001feecc = t861;
    *(uint8_t*)0x7fff001feecb = t862;
    *(uint8_t*)0x7fff001feeca = t863;
    *(uint8_t*)0x7fff001feec9 = t864;
    *(uint64_t*)0x7fff001feec8 = v7674;

    // 0x141c2be68: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t865;
    *(uint8_t*)0x7fff001feeee = t866;
    *(uint8_t*)0x7fff001feeed = t867;
    *(uint8_t*)0x7fff001feeec = t868;
    *(uint8_t*)0x7fff001feeeb = t869;
    *(uint8_t*)0x7fff001feeea = t870;
    *(uint8_t*)0x7fff001feee9 = t871;
    *(uint64_t*)0x7fff001feee8 = v7408;

    // 0x141c2bea6: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t872;
    *(uint8_t*)0x7fff001fef2e = t873;
    *(uint8_t*)0x7fff001fef2d = t874;
    *(uint8_t*)0x7fff001fef2c = t875;
    *(uint8_t*)0x7fff001fef2b = t876;
    *(uint8_t*)0x7fff001fef2a = t877;
    *(uint8_t*)0x7fff001fef29 = t878;
    *(uint64_t*)0x7fff001fef28 = v7756;

    // 0x141c2bf63: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t879;
    *(uint8_t*)0x7fff001fef36 = t880;
    *(uint8_t*)0x7fff001fef35 = t881;
    *(uint8_t*)0x7fff001fef34 = t882;
    *(uint8_t*)0x7fff001fef33 = t883;
    *(uint8_t*)0x7fff001fef32 = t884;
    *(uint8_t*)0x7fff001fef31 = t885;
    *(uint64_t*)0x7fff001fef30 = v7971;

    // 0x141c2bf8e: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t886;
    *(uint8_t*)0x7fff001fef3e = t887;
    *(uint8_t*)0x7fff001fef3d = t888;
    *(uint8_t*)0x7fff001fef3c = t889;
    *(uint8_t*)0x7fff001fef3b = t890;
    *(uint8_t*)0x7fff001fef3a = t891;
    *(uint8_t*)0x7fff001fef39 = t892;
    *(uint64_t*)0x7fff001fef38 = v8006;

    // 0x141c2bfae: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t893;
    *(uint8_t*)0x7fff001fef46 = t894;
    *(uint8_t*)0x7fff001fef45 = t895;
    *(uint8_t*)0x7fff001fef44 = t896;
    *(uint8_t*)0x7fff001fef43 = t897;
    *(uint8_t*)0x7fff001fef42 = t898;
    *(uint8_t*)0x7fff001fef41 = t899;
    *(uint64_t*)0x7fff001fef40 = v8037;

    // 0x141c2bfbd: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t900;
    *(uint8_t*)0x7fff001fef66 = t901;
    *(uint8_t*)0x7fff001fef65 = t902;
    *(uint8_t*)0x7fff001fef64 = t903;
    *(uint8_t*)0x7fff001fef63 = t904;
    *(uint8_t*)0x7fff001fef62 = t905;
    *(uint8_t*)0x7fff001fef61 = t906;
    *(uint64_t*)0x7fff001fef60 = v8056;

    // 0x141c2bfcc: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t907;
    *(uint8_t*)0x7fff001fef96 = t908;
    *(uint8_t*)0x7fff001fef95 = t909;
    *(uint8_t*)0x7fff001fef94 = t910;
    *(uint8_t*)0x7fff001fef93 = t911;
    *(uint8_t*)0x7fff001fef92 = t912;
    *(uint8_t*)0x7fff001fef91 = t913;
    *(uint64_t*)0x7fff001fef90 = v8069;

    // 0x141c2c00e: movzx eax, al
    *(bytes<0>*)<sym> = t914;
    *(bytes<0>*)<sym> = t915;

    // 0x141c2c011: and eax, esi
    *(bytes<0>*)<sym> = t916;

    // 0x141c2c013: or eax, edi
    *(bytes<0>*)<sym> = t917;

    // 0x141c2c035: movzx r10d, al
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x141c2c039: or r10d, r8d
    *(bytes<0>*)<sym> = t920;

    // 0x141c2c03c: and r10d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t921;

    // 0x141c2c0b2: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t922;
    *(uint8_t*)0x7fff001fef9e = t923;
    *(uint8_t*)0x7fff001fef9d = t924;
    *(uint8_t*)0x7fff001fef9c = t925;
    *(uint8_t*)0x7fff001fef9b = t926;
    *(uint8_t*)0x7fff001fef9a = t927;
    *(uint8_t*)0x7fff001fef99 = t928;
    *(uint64_t*)0x7fff001fef98 = v8358;

    // 0x141c2c0ba: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t929;
    *(uint8_t*)0x7fff001fefae = t930;
    *(uint8_t*)0x7fff001fefad = t931;
    *(uint8_t*)0x7fff001fefac = t932;
    *(uint8_t*)0x7fff001fefab = t933;
    *(uint8_t*)0x7fff001fefaa = t934;
    *(uint8_t*)0x7fff001fefa9 = t935;
    *(uint64_t*)0x7fff001fefa8 = v8350;

    // 0x141c2c0c2: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t936;
    *(uint8_t*)0x7fff001fefa6 = t937;
    *(uint8_t*)0x7fff001fefa5 = t938;
    *(uint8_t*)0x7fff001fefa4 = t939;
    *(uint8_t*)0x7fff001fefa3 = t940;
    *(uint8_t*)0x7fff001fefa2 = t941;
    *(uint8_t*)0x7fff001fefa1 = t942;
    *(uint64_t*)0x7fff001fefa0 = v8342;

    // 0x141c2c181: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t943;
    *(uint8_t*)0x7fff001fefb6 = t944;
    *(uint8_t*)0x7fff001fefb5 = t945;
    *(uint8_t*)0x7fff001fefb4 = t946;
    *(uint8_t*)0x7fff001fefb3 = t947;
    *(uint8_t*)0x7fff001fefb2 = t948;
    *(uint8_t*)0x7fff001fefb1 = t949;
    *(uint64_t*)0x7fff001fefb0 = v8585;

    // 0x141c2c1af: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8627;

    // 0x141c2c1b7: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8614;

    // 0x141c2c246: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t950;
    *(uint8_t*)0x7fff001fefde = t951;
    *(uint8_t*)0x7fff001fefdd = t952;
    *(uint8_t*)0x7fff001fefdc = t953;
    *(uint8_t*)0x7fff001fefdb = t954;
    *(uint8_t*)0x7fff001fefda = t955;
    *(uint8_t*)0x7fff001fefd9 = t956;
    *(uint64_t*)0x7fff001fefd8 = v8791;

    // 0x141c2c262: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t957;
    *(uint8_t*)0x7fff001feff6 = t958;
    *(uint8_t*)0x7fff001feff5 = t959;
    *(uint8_t*)0x7fff001feff4 = t960;
    *(uint8_t*)0x7fff001feff3 = t961;
    *(uint8_t*)0x7fff001feff2 = t962;
    *(uint8_t*)0x7fff001feff1 = t963;
    *(uint64_t*)0x7fff001feff0 = v8820;

    // 0x14049b19d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x14049b1a2;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t964;

    // 0x14049b1aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x14049b1ae;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t965;
    *(uint8_t*)0x7fff001feff6 = t966;
    *(uint8_t*)0x7fff001feff5 = t967;
    *(uint8_t*)0x7fff001feff4 = t968;
    *(uint8_t*)0x7fff001feff3 = t969;
    *(uint8_t*)0x7fff001feff2 = t970;
    *(uint8_t*)0x7fff001feff1 = t971;
    *(uint64_t*)0x7fff001feff0 = v9103;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t972;
    *(uint8_t*)0x7fff001fefee = t973;
    *(uint8_t*)0x7fff001fefed = t974;
    *(uint8_t*)0x7fff001fefec = t975;
    *(uint8_t*)0x7fff001fefeb = t976;
    *(uint8_t*)0x7fff001fefea = t977;
    *(uint8_t*)0x7fff001fefe9 = t978;
    *(uint64_t*)0x7fff001fefe8 = v9079;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t979;
    *(uint8_t*)0x7fff001fefe6 = t980;
    *(uint8_t*)0x7fff001fefe5 = t981;
    *(uint8_t*)0x7fff001fefe4 = t982;
    *(uint8_t*)0x7fff001fefe3 = t983;
    *(uint8_t*)0x7fff001fefe2 = t984;
    *(uint8_t*)0x7fff001fefe1 = t985;
    *(uint64_t*)0x7fff001fefe0 = v9101;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9077;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t986;
    *(uint8_t*)0x7fff001fefd6 = t987;
    *(uint8_t*)0x7fff001fefd5 = t988;
    *(uint8_t*)0x7fff001fefd4 = t989;
    *(uint8_t*)0x7fff001fefd3 = t990;
    *(uint8_t*)0x7fff001fefd2 = t991;
    *(uint8_t*)0x7fff001fefd1 = t992;
    *(uint64_t*)0x7fff001fefd0 = v9087;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t993;
    *(uint8_t*)0x7fff001fefce = t994;
    *(uint8_t*)0x7fff001fefcd = t995;
    *(uint8_t*)0x7fff001fefcc = t996;
    *(uint8_t*)0x7fff001fefcb = t997;
    *(uint8_t*)0x7fff001fefca = t998;
    *(uint8_t*)0x7fff001fefc9 = t999;
    *(uint64_t*)0x7fff001fefc8 = v9119;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1000;
    *(uint8_t*)0x7fff001fefc6 = t1001;
    *(uint8_t*)0x7fff001fefc5 = t1002;
    *(uint8_t*)0x7fff001fefc4 = t1003;
    *(uint8_t*)0x7fff001fefc3 = t1004;
    *(uint8_t*)0x7fff001fefc2 = t1005;
    *(uint8_t*)0x7fff001fefc1 = t1006;
    *(uint64_t*)0x7fff001fefc0 = v9117;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1007;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1008;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t1009;
    *(uint8_t*)0x7fff001fee86 = t1010;
    *(uint8_t*)0x7fff001fee85 = t1011;
    *(uint8_t*)0x7fff001fee84 = t1012;
    *(uint8_t*)0x7fff001fee83 = t1013;
    *(uint8_t*)0x7fff001fee82 = t1014;
    *(uint8_t*)0x7fff001fee81 = t1015;
    *(uint64_t*)0x7fff001fee80 = v9335;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9441;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t1016;
    *(uint8_t*)0x7fff001fee6e = t1017;
    *(uint8_t*)0x7fff001fee6d = t1018;
    *(uint8_t*)0x7fff001fee6c = t1019;
    *(uint8_t*)0x7fff001fee6b = t1020;
    *(uint8_t*)0x7fff001fee6a = t1021;
    *(uint8_t*)0x7fff001fee69 = t1022;
    *(uint64_t*)0x7fff001fee68 = v9400;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9443;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9416;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9437;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t1023;
    *(uint8_t*)0x7fff001fee16 = t1024;
    *(uint8_t*)0x7fff001fee15 = t1025;
    *(uint8_t*)0x7fff001fee14 = t1026;
    *(uint8_t*)0x7fff001fee13 = t1027;
    *(uint8_t*)0x7fff001fee12 = t1028;
    *(uint8_t*)0x7fff001fee11 = t1029;
    *(uint64_t*)0x7fff001fee10 = v9337;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
