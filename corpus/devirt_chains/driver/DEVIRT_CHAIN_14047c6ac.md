# Devirtualized pseudocode — chain driver_14047c6ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c6ac` |
| seed | `0x42ffdcf4bd1874ee` |
| insns_emulated | `3701` |
| expected_insns | `1047` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1440` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 974 |
| raw mem_writes | 6507 |
| stmts after lifting | 2381 |
| constant-only writes before fold | 896 |
| constant-only writes after fold  | 896 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 420 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1403356e8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1442
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2812)
    t3 = (v2822 >> 0x1c)
    t4 = concat(0x0, ((v2851 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2859)
    t6 = (v2868 << 0x1c)
    t7 = (v2813 | v2870)
    t8 = (v2820 >> 0x38)
    t9 = concat(extract<63:8>(v2860), ((v2907 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2851 == 1) ? 0x1 : 0x0) & ((v2907 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2851 == 1) ? 0x1 : 0x0) & ((v2907 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2884)))
   t12 = zext<?>(v2927)
   t13 = (v2928 << 0x38)
   t14 = (v2877 & v2937)
   t15 = (v2939 | v2930)
   t16 = (v3080 - v2946)
   t17 = (v3116 * v3129)
   t18 = (v3146 + v3131)
   t19 = zext<?>(v3171)
   t20 = zext<?>(v3174)
   t21 = zext<?>(v3191)
   t22 = zext<?>(v3194)
   t23 = zext<?>(v3202)
   t24 = zext<?>(v3211)
   t25 = zext<?>(v3214)
   t26 = zext<?>(v3222)
   t27 = zext<?>(v3231)
   t28 = zext<?>(v3234)
   t29 = zext<?>(v3243)
   t30 = (v3251 >> 0x1e)
   t31 = zext<?>(v3260)
   t32 = zext<?>(v3263)
   t33 = (v3278 >> 0x1d)
   t34 = zext<?>(v3287)
   t35 = zext<?>(v3290)
   t36 = concat(0x0, ((v3307 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, (((~(v3324) & ~(v3328)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3332)
   t39 = zext<?>(v3337)
   t40 = zext<?>(v3342)
   t41 = zext<?>(v3351)
   t42 = (v3352 << 0x1e)
   t43 = (v3244 | v3362)
   t44 = zext<?>(v3376)
   t45 = zext<?>(v3384)
   t46 = (v3392 >> 0x3c)
   t47 = (v3401 >> 0x3b)
   t48 = concat(0x269666, ((v3412 == 1) ? 0x1 : 0x0))
   t49 = concat(extract<63:8>(v3333), ((v3425 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, (((v3307 == 1) ? 0x1 : 0x0) & ((v3425 == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((((v3307 == 1) ? 0x1 : 0x0) & ((v3425 == 1) ? 0x1 : 0x0)) | ((v3412 == 1) ? 0x1 : 0x0)))
   t52 = zext<?>(v3443)
   t53 = concat(extract<63:8>(v3444), ((v3449 == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((((~(v3324) & ~(v3328)) == 1) ? 0x1 : 0x0) & ((v3449 == 1) ? 0x1 : 0x0)))
   t55 = concat(extract<63:8>(v3377), (((~(v3462) & ~(v3466)) == 1) ? 0x1 : 0x0))
   t56 = concat(extract<63:8>(v3377), ((((~(v3462) & ~(v3466)) == 1) ? 0x1 : 0x0) | ((((~(v3324) & ~(v3328)) == 1) ? 0x1 : 0x0) & ((v3449 == 1) ? 0x1 : 0x0))))
   t57 = concat(0x0, (((((v3307 == 1) ? 0x1 : 0x0) & ((v3425 == 1) ? 0x1 : 0x0)) | ((v3412 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3394)))
   t58 = concat(0x0, ((((((v3307 == 1) ? 0x1 : 0x0) & ((v3425 == 1) ? 0x1 : 0x0)) | ((v3412 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3394)) - (((((~(v3462) & ~(v3466)) == 1) ? 0x1 : 0x0) | ((((~(v3324) & ~(v3328)) == 1) ? 0x1 : 0x0) & ((v3449 == 1) ? 0x1 : 0x0))) + zext<?>(v3485))))
   t59 = concat(0x0, (((((((v3307 == 1) ? 0x1 : 0x0) & ((v3425 == 1) ? 0x1 : 0x0)) | ((v3412 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3394)) - (((((~(v3462) & ~(v3466)) == 1) ? 0x1 : 0x0) | ((((~(v3324) & ~(v3328)) == 1) ? 0x1 : 0x0) & ((v3449 == 1) ? 0x1 : 0x0))) + zext<?>(v3485))) + 0x8))
   t60 = zext<?>(v3504)
   t61 = (v3505 << 0x3c)
   t62 = (v3369 & v3514)
   t63 = (v3516 | v3507)
   t64 = (v3541 * v3523)
   t65 = (v3543 + v2403)
   t66 = zext<?>(v3581)
   t67 = zext<?>(v3584)
   t68 = zext<?>(v3592)
   t69 = zext<?>(v3601)
   t70 = zext<?>(v3610)
   t71 = zext<?>(v3618)
   t72 = zext<?>(v3627)
   t73 = zext<?>(v3630)
   t74 = zext<?>(v3639)
   t75 = zext<?>(v3647)
   t76 = concat(0x0, (((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v3680)
   t78 = zext<?>(v3691)
   t79 = zext<?>(v3700)
   t80 = (v3701 << 0x1e)
   t81 = (v3640 | v3711)
   t82 = zext<?>(v3725)
   t83 = zext<?>(v3733)
   t84 = concat(extract<63:8>(v3403), (extract<7:0>(v3403) & 0xd))
   t85 = zext<?>(v3748)
   t86 = zext<?>(v3756)
   t87 = concat(extract<63:8>(v3711), ((v3770 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, ((((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0) & ((v3770 == 1) ? 0x1 : 0x0)))
   t89 = concat(extract<63:8>(v3711), (((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0))
   t90 = concat(extract<63:8>(v3711), ((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) | ((((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0) & ((v3770 == 1) ? 0x1 : 0x0))))
   t91 = concat(extract<63:8>(v3711), (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) | ((((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0) & ((v3770 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3403) & 0xd)))
   t92 = concat(extract<63:8>(v3394), (extract<7:0>(v3394) + zext<?>(v3808)))
   t93 = (v3718 & v3514)
   t94 = concat(extract<63:8>(v3394), ((extract<7:0>(v3394) + zext<?>(v3808)) - (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) | ((((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0) & ((v3770 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3403) & 0xd))))
   t95 = concat(extract<63:8>(v3394), (((extract<7:0>(v3394) + zext<?>(v3808)) - (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) | ((((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0) & ((v3770 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3403) & 0xd))) + 0x6))
   t96 = zext<?>(v3846)
   t97 = (v3847 << 0x3c)
   t98 = (v3822 | v3849)
   t99 = (v3874 * v3856)
  t100 = (v3876 + v2059)
  t101 = zext<?>(v3967)
  t102 = zext<?>(v3972)
  t103 = concat(0x0, ((v3989 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4001)
  t105 = (v4010 << 0x1c)
  t106 = (v3995 | v4012)
  t107 = concat(extract<63:8>(v4012), ((v4031 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, (((v3989 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, ((((v3989 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)) + v2899))
  t110 = (v4019 & v4050)
  t111 = zext<?>(v4060)
  t112 = (v4061 << 0x38)
  t113 = (v4052 | v4063)
  t114 = (v4419 - v4077)
  t115 = (v4470 - v4077)
  t116 = (v4472 - v4440)
  t117 = (v4852 >> 0x21)
  t118 = (v4819 & v4877)
  t119 = (v4806 >> 0x22)
  t120 = zext<?>(v4908)
  t121 = (v4821 & v4877)
  t122 = (v4932 << 0x22)
  t123 = (v4940 | v4917)
  t124 = (v4973 - v4965)
  t125 = (v4983 + v4975)
  t126 = (v4995 + v5003)
  t127 = (v5030 ^ v5026)
  t128 = (v5032 * v5026)
  t129 = (v5043 >> 0x3c)
  t130 = (v5052 >> 0x20)
  t131 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
  t132 = (v5061 ^ v5039)
  t133 = (v5077 ^ v5075)
  t134 = (v5079 * v5075)
  t135 = (v5090 >> 0x3c)
  t136 = (v5099 >> 0x20)
  t137 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
  t138 = (v5068 * v5026)
  t139 = (v5108 ^ v5086)
  t140 = (v5119 * v5075)
  t141 = (v5115 ^ v5126)
  t142 = (v5139 ^ v5137)
  t143 = (v5141 * v5137)
  t144 = (v5152 >> 0x3c)
  t145 = (v5161 >> 0x20)
  t146 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
  t147 = (v5177 + v5130)
  t148 = (v5170 ^ v5148)
  t149 = (v5187 * v5137)
  t150 = (v5194 ^ v5126)
  t151 = (v5205 ^ v5198)
  t152 = (v5216 ^ v5214)
  t153 = (v5218 * v5214)
  t154 = (v5229 >> 0x3c)
  t155 = (v5238 >> 0x20)
  t156 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
  t157 = (v5247 ^ v5225)
  t158 = (v5254 * v5214)
  t159 = (v5261 ^ v5126)
  t160 = (v5272 ^ v5265)
  t161 = (v5274 | v5207)
  t162 = concat(0x0, ((v5293 == 1) ? 0x1 : 0x0))
  t163 = (v5299 ^ v5297)
  t164 = (v5301 * v5297)
  t165 = (v5312 >> 0x3c)
  t166 = (v5321 >> 0x20)
  t167 = (v5323 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
  t168 = (v5330 ^ v5308)
  t169 = (v5337 * v5297)
  t170 = (v5344 ^ v5126)
  t171 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5369)
  t173 = zext<?>(v5390)
  t174 = (v5395 ^ v5393)
  t175 = (v5397 * v5393)
  t176 = (v5408 >> 0x3c)
  t177 = (v5417 >> 0x20)
  t178 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t179 = (v5435 ^ v5433)
  t180 = (v5437 * v5433)
  t181 = (v5448 >> 0x3c)
  t182 = (v5457 >> 0x20)
  t183 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
  t184 = (v5426 ^ v5404)
  t185 = (v5473 * v5393)
  t186 = (v5466 ^ v5444)
  t187 = (v5484 * v5433)
  t188 = (v5491 ^ v5480)
  t189 = (v5502 ^ v5495)
  t190 = (v5513 ^ v5511)
  t191 = (v5515 * v5511)
  t192 = (v5526 >> 0x3c)
  t193 = (v5535 >> 0x20)
  t194 = (v5537 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
  t195 = (v5544 ^ v5522)
  t196 = (v5551 * v5511)
  t197 = (v5558 ^ v5480)
  t198 = (v5569 ^ v5562)
  t199 = (v5179 * v5377)
  t200 = (v5571 | v5504)
  t201 = concat(0x0, ((v5594 == 1) ? 0x1 : 0x0))
  t202 = (v5600 ^ v5598)
  t203 = (v5602 * v5598)
  t204 = (v5613 >> 0x3c)
  t205 = (v5622 >> 0x20)
  t206 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
  t207 = (v5631 ^ v5609)
  t208 = (v5638 * v5598)
  t209 = (v5645 ^ v5480)
  t210 = concat(0x0, ((v5671 == 1) ? 0x1 : 0x0))
  t211 = (v5391 ^ v5675)
  t212 = (v5677 * v5675)
  t213 = (v5688 >> 0x3c)
  t214 = (v5697 >> 0x20)
  t215 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t216 = zext<?>(v5713)
  t217 = (v5706 ^ v5684)
  t218 = (v5732 * v5675)
  t219 = (v5739 ^ v5480)
  t220 = (v5761 - v5578)
  t221 = (v5771 + v5763)
  t222 = (v5773 * v5714)
  t223 = (v5785 * v3933)
  t224 = (v5793 ^ v5791)
  t225 = (v5797 * v5791)
  t226 = (v5808 >> 0x3c)
  t227 = (v5817 >> 0x20)
  t228 = (v5819 >> (zext<64>(extract<7:0>(v5810)) & 0x3f))
  t229 = (v5781 + v5578)
  t230 = (v5826 ^ v5804)
  t231 = (v5841 * v5791)
  t232 = (v5854 ^ v5852)
  t233 = (v5856 * v5852)
  t234 = (v5867 >> 0x3c)
  t235 = (v5876 >> 0x20)
  t236 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
  t237 = (v5885 ^ v5863)
  t238 = (v5892 * v5852)
  t239 = (v5925 - v5833)
  t240 = (v5899 ^ v5848)
  t241 = (v5948 ^ v5941)
  t242 = concat(0x0, ((v5962 == 1) ? 0x1 : 0x0))
  t243 = (v5979 ^ v5977)
  t244 = (v5981 * v5977)
  t245 = (v5992 >> 0x3c)
  t246 = (v6001 >> 0x20)
  t247 = (v6003 >> (zext<64>(extract<7:0>(v5994)) & 0x3f))
  t248 = (v6010 ^ v5988)
  t249 = (v6017 * v5977)
  t250 = zext<?>(v6028)
  t251 = (v6024 ^ v5848)
  t252 = (v6043 ^ v6036)
  t253 = concat(0x0, ((v6057 == 1) ? 0x1 : 0x0))
  t254 = (v6074 ^ v6072)
  t255 = (v6087 * v6072)
  t256 = (v6098 >> 0x3c)
  t257 = (v6107 >> 0x20)
  t258 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
  t259 = (v6116 ^ v6094)
  t260 = (v6123 * v6072)
  t261 = (v6130 ^ v5848)
  t262 = (v6141 ^ v6134)
  t263 = concat(0x0, ((v6148 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v6165)
  t265 = zext<?>(v6173)
  t266 = (v6196 ^ v6194)
  t267 = (v6198 * v6194)
  t268 = (v6209 >> 0x3c)
  t269 = (v6218 >> 0x20)
  t270 = (v6220 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
  t271 = (v6227 ^ v6205)
  t272 = (v6234 * v6194)
  t273 = (v6241 ^ v5848)
  t274 = (v6245 - v5833)
  t275 = (v6252 - v5939)
  t276 = (v6268 + v6260)
  t277 = (v6270 * v6181)
  t278 = (v6369 - v5833)
  t279 = (v6371 - v5939)
  t280 = (v6390 - v6365)
  t281 = (v6417 + v6398)
  t282 = (v6365 + v5939)
  t283 = (v6442 + v5833)
  t284 = (v6455 + v6427)
  t285 = (v6471 - v6463)
  t286 = (v6485 ^ v6481)
  t287 = (v6487 * v6481)
  t288 = (v6498 >> 0x3c)
  t289 = (v6507 >> 0x20)
  t290 = (v6509 >> (zext<64>(extract<7:0>(v6500)) & 0x3f))
  t291 = (v6516 ^ v6494)
  t292 = (v6532 ^ v6530)
  t293 = (v6534 * v6530)
  t294 = (v6545 >> 0x3c)
  t295 = (v6554 >> 0x20)
  t296 = (v6556 >> (zext<64>(extract<7:0>(v6547)) & 0x3f))
  t297 = (v6523 * v6481)
  t298 = (v6563 ^ v6541)
  t299 = (v6574 * v6530)
  t300 = (v6570 ^ v6581)
  t301 = (v6594 ^ v6592)
  t302 = (v6596 * v6592)
  t303 = (v6607 >> 0x3c)
  t304 = (v6616 >> 0x20)
  t305 = (v6618 >> (zext<64>(extract<7:0>(v6609)) & 0x3f))
  t306 = (v6632 ^ v6585)
  t307 = (v6625 ^ v6603)
  t308 = (v6641 * v6592)
  t309 = (v6648 ^ v6581)
  t310 = (v6659 ^ v6652)
  t311 = (v6661 | v6634)
  t312 = (v6677 ^ v6675)
  t313 = (v6679 * v6675)
  t314 = (v6690 >> 0x3c)
  t315 = (v6699 >> 0x20)
  t316 = (v6701 >> (zext<64>(extract<7:0>(v6692)) & 0x3f))
  t317 = (v6708 ^ v6686)
  t318 = (v6715 * v6675)
  t319 = (v6722 ^ v6581)
  t320 = (v6733 ^ v6726)
  t321 = (v6735 | v6668)
  t322 = (v6786 + v6784)
  t323 = concat(0x0, ((v6782 == 1) ? 0x1 : 0x0))
  t324 = (v6483 ^ v6807)
  t325 = (v6809 * v6807)
  t326 = (v6820 >> 0x3c)
  t327 = (v6829 >> 0x20)
  t328 = (v6831 >> (zext<64>(extract<7:0>(v6822)) & 0x3f))
  t329 = zext<?>(v6862)
  t330 = (v6838 ^ v6816)
  t331 = (v6870 * v6807)
  t332 = (v6877 ^ v6581)
  t333 = (v6881 - v5833)
  t334 = (v6888 - v5939)
  t335 = (v6896 - v6365)
  t336 = (v6904 - v6912)
  t337 = (v6914 - v6766)
  t338 = (v6930 + v6922)
  t339 = (v5833 + v3899)
  t340 = (v6940 + v6442)
  t341 = (v6948 + v6912)
  t342 = (v6956 + v6766)
  t343 = (v6972 + v6964)
  t344 = (v6932 * v6863)
  t345 = (v6974 + v6982)
  t346 = (v7027 | v7029)
  t347 = (v7049 * v3148)
  t348 = (v6863 | v6764)
  t349 = (v7078 + v3131)
  t350 = (v7086 - v7056)
  t351 = (v7102 + v7094)
  t352 = (v7112 * v7114)
  t353 = (v7056 + v7116)
  t354 = (v7104 * v7060)
  t355 = (v7128 + v7120)
  t356 = (v7140 | v6052)
  t357 = (v7142 | v5957)
  t358 = concat(extract<63:8>(v7149), ((v7154 == 0) ? 0x1 : 0x0))
  t359 = concat(0x0, (0xa8 & ((v7154 == 0) ? 0x1 : 0x0)))
  t360 = zext<?>(v7273)
  t361 = (v7292 * v7285)
  t362 = (v7311 + v7294)
  t363 = (v7313 * v3912)
  t364 = (v7338 * v7114)
  t365 = (v7345 * v7298)
  t366 = (v7349 + v7116)
  t367 = (v7381 + v5743)
  t368 = (v7393 - v7374)
  t369 = (v7395 + v7403)
  t370 = (v7415 | v7417)
  t371 = (v7419 | v7182)
  t372 = (v7437 | v7029)
  t373 = (v7444 | v7451)
  t374 = (v7460 * v7451)
  t375 = (v7477 * v7451)
  t376 = (v7391 * v7451)
  t377 = (v7498 * v7413)
  t378 = (v7504 + v7500)
  t379 = (v7506 * v7451)
  t380 = (v7451 | v7413)
  t381 = (v7518 * v7405)
  t382 = -(v7525)
  t383 = (v7531 - v7374)
  t384 = (v7539 + v7403)
  t385 = (v7559 | v7182)
  t386 = (v7405 - v7555)
  t387 = (v7568 - v7525)
  t388 = (v7576 * v7561)
  t389 = (v7525 + v7374)
  t390 = (v7588 + v7555)
  t391 = (v7604 + v7596)
  t392 = (v7606 + v7584)
  t393 = (v7500 - v7514)
  t394 = (v7641 + v7633)
  t395 = (v7633 - v7651)
  t396 = (v7663 + v7655)
  t397 = (v7665 * v7029)
  t398 = (v7673 | v7417)
  t399 = (v7479 + v3899)
  t400 = (v7694 + v7686)
  t401 = (v7696 + v6347)
  t402 = (v7679 * v7712)
  t403 = (v7718 * v7712)
  t404 = (v7724 * v7714)
  t405 = (v7720 + v7726)
  t406 = (v7453 | v7738)
  t407 = (v7655 - v7675)
  t408 = (v7763 + v7755)
  t409 = (v7815 * v7823)
  t410 = (v7850 * v7714)
  t411 = (v7852 + v3931)
  t412 = (v7856 + v7740)
  t413 = (v7726 - v7740)
  t414 = (v7872 * v7823)
  t415 = (v7880 + v7864)
  t416 = (v7907 * v3933)
  t417 = (v7909 * v7285)
  t418 = (v7913 + v5795)
  t419 = (v7936 * v3523)
  t420 = (v7942 * v7744)
  t421 = (v7944 + v7938)
  t422 = (v7967 * v3856)
  t423 = (v7744 * v3880)
  t424 = (v7973 + v7969)
  t425 = (v8005 * v7998)
  t426 = (v8011 + v8007)
  t427 = (v8013 * v3946)
  t428 = (v8036 + v7462)
  t429 = (v8038 + v7751)
  t430 = (v8067 + v7483)
  t431 = (v8094 * v5370)
  t432 = (v7755 - v7773)
  t433 = (v8108 + v8100)
  t434 = (v8110 * v7884)
  t435 = (v8096 + v3916)
  t436 = (v8122 + v7514)
  t437 = (v8130 + v7651)
  t438 = (v8138 + v7675)
  t439 = (v8146 + v7773)
  t440 = (v8154 + v8118)
  t441 = (v8170 + v8162)
  t442 = (v8172 + v6986)
  t443 = extract<63:56>(v2048)
  t444 = extract<55:48>(v2048)
  t445 = extract<47:40>(v2048)
  t446 = extract<39:32>(v2048)
  t447 = extract<31:24>(v2048)
  t448 = extract<23:16>(v2048)
  t449 = extract<15:8>(v2048)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2054)
  t458 = extract<55:48>(v2054)
  t459 = extract<47:40>(v2054)
  t460 = extract<39:32>(v2054)
  t461 = extract<31:24>(v2054)
  t462 = extract<23:16>(v2054)
  t463 = extract<15:8>(v2054)
  t464 = extract<63:56>(v2058)
  t465 = extract<55:48>(v2058)
  t466 = extract<47:40>(v2058)
  t467 = extract<39:32>(v2058)
  t468 = extract<31:24>(v2058)
  t469 = extract<23:16>(v2058)
  t470 = extract<15:8>(v2058)
  t471 = extract<63:56>(v2056)
  t472 = extract<55:48>(v2056)
  t473 = extract<47:40>(v2056)
  t474 = extract<39:32>(v2056)
  t475 = extract<31:24>(v2056)
  t476 = extract<23:16>(v2056)
  t477 = extract<15:8>(v2056)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2055)
  t493 = extract<55:48>(v2055)
  t494 = extract<47:40>(v2055)
  t495 = extract<39:32>(v2055)
  t496 = extract<31:24>(v2055)
  t497 = extract<23:16>(v2055)
  t498 = extract<15:8>(v2055)
  t499 = extract<63:56>(v2057)
  t500 = extract<55:48>(v2057)
  t501 = extract<47:40>(v2057)
  t502 = extract<39:32>(v2057)
  t503 = extract<31:24>(v2057)
  t504 = extract<23:16>(v2057)
  t505 = extract<15:8>(v2057)
  t506 = extract<63:56>(v2403)
  t507 = extract<55:48>(v2403)
  t508 = extract<47:40>(v2403)
  t509 = extract<39:32>(v2403)
  t510 = extract<31:24>(v2403)
  t511 = extract<23:16>(v2403)
  t512 = extract<15:8>(v2403)
  t513 = extract<63:56>(v2059)
  t514 = extract<55:48>(v2059)
  t515 = extract<47:40>(v2059)
  t516 = extract<39:32>(v2059)
  t517 = extract<31:24>(v2059)
  t518 = extract<23:16>(v2059)
  t519 = extract<15:8>(v2059)
  t520 = extract<63:56>(v2049)
  t521 = extract<55:48>(v2049)
  t522 = extract<47:40>(v2049)
  t523 = extract<39:32>(v2049)
  t524 = extract<31:24>(v2049)
  t525 = extract<23:16>(v2049)
  t526 = extract<15:8>(v2049)
  t527 = extract<31:0>((0x20 + v2792))
  t528 = extract<63:56>(v2792)
  t529 = extract<55:48>(v2792)
  t530 = extract<47:40>(v2792)
  t531 = extract<39:32>(v2792)
  t532 = extract<31:24>(v2792)
  t533 = extract<23:16>(v2792)
  t534 = extract<15:8>(v2792)
  t535 = (v2796 & 0xfffffff)
  t536 = extract<63:56>(v2824)
  t537 = extract<55:48>(v2824)
  t538 = extract<47:40>(v2824)
  t539 = extract<39:32>(v2824)
  t540 = extract<31:24>(v2824)
  t541 = extract<23:16>(v2824)
  t542 = extract<15:8>(v2824)
  t543 = (v2812 - 0x20)
  t544 = (extract<31:0>(v2824) + extract<31:0>(v2857))
  t545 = extract<63:56>(v2884)
  t546 = extract<55:48>(v2884)
  t547 = extract<47:40>(v2884)
  t548 = extract<39:32>(v2884)
  t549 = extract<31:24>(v2884)
  t550 = extract<23:16>(v2884)
  t551 = extract<15:8>(v2884)
  t552 = (v2859 & 0xfffffff)
  t553 = ((((v2851 == 1) ? 0x1 : 0x0) & ((v2907 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2884))
  t554 = zext<?>(v2926)
  t555 = extract<63:56>(v2946)
  t556 = extract<55:48>(v2946)
  t557 = extract<47:40>(v2946)
  t558 = extract<39:32>(v2946)
  t559 = extract<31:24>(v2946)
  t560 = extract<23:16>(v2946)
  t561 = extract<15:8>(v2946)
  t562 = extract<63:56>(v3090)
  t563 = extract<55:48>(v3090)
  t564 = extract<47:40>(v3090)
  t565 = extract<39:32>(v3090)
  t566 = extract<31:24>(v3090)
  t567 = extract<23:16>(v3090)
  t568 = extract<15:8>(v3090)
  t569 = extract<63:56>(v3116)
  t570 = extract<55:48>(v3116)
  t571 = extract<47:40>(v3116)
  t572 = extract<39:32>(v3116)
  t573 = extract<31:24>(v3116)
  t574 = extract<23:16>(v3116)
  t575 = extract<15:8>(v3116)
  t576 = extract<63:56>(v3131)
  t577 = extract<55:48>(v3131)
  t578 = extract<47:40>(v3131)
  t579 = extract<39:32>(v3131)
  t580 = extract<31:24>(v3131)
  t581 = extract<23:16>(v3131)
  t582 = extract<15:8>(v3131)
  t583 = extract<63:56>(v3148)
  t584 = extract<55:48>(v3148)
  t585 = extract<47:40>(v3148)
  t586 = extract<39:32>(v3148)
  t587 = extract<31:24>(v3148)
  t588 = extract<23:16>(v3148)
  t589 = extract<15:8>(v3148)
  t590 = extract<31:0>(v3167)
  t591 = (v3171 & 0x3fffffff)
  t592 = extract<31:24>(v3174)
  t593 = extract<23:16>(v3174)
  t594 = extract<15:8>(v3174)
  t595 = (v3191 & 0x127401db)
  t596 = (v3194 + v3194)
  t597 = extract<31:0>((v3167 + v3189))
  t598 = (v3211 & 0x3fffffff)
  t599 = -(v3202)
  t600 = extract<31:0>((v3167 + v3223))
  t601 = (v3231 + 0x127401db)
  t602 = (v3234 & 0x3fffffff)
  t603 = extract<31:0>(v3253)
  t604 = (v3260 & 0x3fffffff)
  t605 = extract<31:24>(v3263)
  t606 = extract<23:16>(v3263)
  t607 = extract<15:8>(v3263)
  t608 = extract<31:0>(v3280)
  t609 = (v3287 & 0xd2cccac)
  t610 = (v3214 - 0x127401db)
  t611 = (v3243 - v3214)
  t612 = extract<31:0>((v3313 + v3253))
  t613 = extract<31:0>((v3333 + v3335))
  t614 = (v3337 - v3290)
  t615 = (v3342 - extract<31:0>(v3330))
  t616 = (v3337 & 0x3fffffff)
  t617 = (v3351 & 0x3fffffff)
  t618 = (v3376 - 0x26966656)
  t619 = (v3332 & 0x3fffffff)
  t620 = (v3290 | extract<31:0>(v3330))
  t621 = (v3384 - v3376)
  t622 = (((((((v3307 == 1) ? 0x1 : 0x0) & ((v3425 == 1) ? 0x1 : 0x0)) | ((v3412 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3394)) - (((((~(v3462) & ~(v3466)) == 1) ? 0x1 : 0x0) | ((((~(v3324) & ~(v3328)) == 1) ? 0x1 : 0x0) & ((v3449 == 1) ? 0x1 : 0x0))) + zext<?>(v3485))) + 0x8)
  t623 = zext<?>(v3503)
  t624 = extract<63:56>(v3523)
  t625 = extract<55:48>(v3523)
  t626 = extract<47:40>(v3523)
  t627 = extract<39:32>(v3523)
  t628 = extract<31:24>(v3523)
  t629 = extract<23:16>(v3523)
  t630 = extract<15:8>(v3523)
  t631 = extract<63:56>(v3549)
  t632 = extract<55:48>(v3549)
  t633 = extract<47:40>(v3549)
  t634 = extract<39:32>(v3549)
  t635 = extract<31:24>(v3549)
  t636 = extract<23:16>(v3549)
  t637 = extract<15:8>(v3549)
  t638 = extract<63:56>(v3167)
  t639 = extract<55:48>(v3167)
  t640 = extract<47:40>(v3167)
  t641 = extract<39:32>(v3167)
  t642 = extract<31:24>(v3167)
  t643 = extract<23:16>(v3167)
  t644 = extract<15:8>(v3167)
  t645 = (v3581 & 0xd45e338)
  t646 = (v3584 + v3584)
  t647 = (0xd45e338 + extract<31:0>(v3167))
  t648 = (v3601 & 0x3fffffff)
  t649 = -(v3592)
  t650 = extract<31:0>((v3167 + v3619))
  t651 = (v3627 + 0xd45e338)
  t652 = (v3630 & 0x3fffffff)
  t653 = (extract<31:0>(v3280) & 0x3c848d8e)
  t654 = (v3639 - v3610)
  t655 = (v3610 - v3174)
  t656 = ((extract<31:0>(v3253) + 0x3e4246c7) + zext<?>(v3674))
  t657 = (v3680 - v3647)
  t658 = (v3691 - extract<31:0>(v3670))
  t659 = (v3700 & 0x3fffffff)
  t660 = (v3680 & 0x3fffffff)
  t661 = (v3647 | extract<31:0>(v3670))
  t662 = -(v3748)
  t663 = (v3756 & 0x3fffffff)
  t664 = (v3725 - v3733)
  t665 = (v3733 - v3263)
  t666 = (((extract<7:0>(v3394) + zext<?>(v3808)) - (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) | ((((~(v3664) & ~(v3668)) == 1) ? 0x1 : 0x0) & ((v3770 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v3403) & 0xd))) + 0x6)
  t667 = zext<?>(v3845)
  t668 = extract<63:56>(v3856)
  t669 = extract<55:48>(v3856)
  t670 = extract<47:40>(v3856)
  t671 = extract<39:32>(v3856)
  t672 = extract<31:24>(v3856)
  t673 = extract<23:16>(v3856)
  t674 = extract<15:8>(v3856)
  t675 = extract<63:56>(v3880)
  t676 = extract<55:48>(v3880)
  t677 = extract<47:40>(v3880)
  t678 = extract<39:32>(v3880)
  t679 = extract<31:24>(v3880)
  t680 = extract<23:16>(v3880)
  t681 = extract<15:8>(v3880)
  t682 = extract<63:56>(v3933)
  t683 = extract<55:48>(v3933)
  t684 = extract<47:40>(v3933)
  t685 = extract<39:32>(v3933)
  t686 = extract<31:24>(v3933)
  t687 = extract<23:16>(v3933)
  t688 = extract<15:8>(v3933)
  t689 = extract<63:56>(v3946)
  t690 = extract<55:48>(v3946)
  t691 = extract<47:40>(v3946)
  t692 = extract<39:32>(v3946)
  t693 = extract<31:24>(v3946)
  t694 = extract<23:16>(v3946)
  t695 = extract<15:8>(v3946)
  t696 = extract<31:0>((0x28 + v3965))
  t697 = (v3967 & 0xfffffff)
  t698 = (v3972 - 0x28)
  t699 = (extract<31:0>(v3999) + extract<31:0>(v3997))
  t700 = (v4001 & 0xfffffff)
  t701 = ((((v3989 == 1) ? 0x1 : 0x0) & ((v4031 == 1) ? 0x1 : 0x0)) + v2899)
  t702 = zext<?>(v4059)
  t703 = extract<63:56>(v4077)
  t704 = extract<55:48>(v4077)
  t705 = extract<47:40>(v4077)
  t706 = extract<39:32>(v4077)
  t707 = extract<31:24>(v4077)
  t708 = extract<23:16>(v4077)
  t709 = extract<15:8>(v4077)
  t710 = extract<63:56>(v4440)
  t711 = extract<55:48>(v4440)
  t712 = extract<47:40>(v4440)
  t713 = extract<39:32>(v4440)
  t714 = extract<31:24>(v4440)
  t715 = extract<23:16>(v4440)
  t716 = extract<15:8>(v4440)
  t717 = extract<63:56>(v4488)
  t718 = extract<55:48>(v4488)
  t719 = extract<47:40>(v4488)
  t720 = extract<39:32>(v4488)
  t721 = extract<31:24>(v4488)
  t722 = extract<23:16>(v4488)
  t723 = extract<15:8>(v4488)
  t724 = extract<63:56>(v3931)
  t725 = extract<55:48>(v3931)
  t726 = extract<47:40>(v3931)
  t727 = extract<39:32>(v3931)
  t728 = extract<31:24>(v3931)
  t729 = extract<23:16>(v3931)
  t730 = extract<15:8>(v3931)
  t731 = (extract<31:0>(v4893) + zext<?>(v4902))
  t732 = extract<63:56>(v4947)
  t733 = extract<55:48>(v4947)
  t734 = extract<47:40>(v4947)
  t735 = extract<39:32>(v4947)
  t736 = extract<31:24>(v4947)
  t737 = extract<23:16>(v4947)
  t738 = extract<15:8>(v4947)
  t739 = extract<63:56>(v5007)
  t740 = extract<55:48>(v5007)
  t741 = extract<47:40>(v5007)
  t742 = extract<39:32>(v5007)
  t743 = extract<31:24>(v5007)
  t744 = extract<23:16>(v5007)
  t745 = extract<15:8>(v5007)
  t746 = (v5348 - v5355)
  t747 = (extract<31:0>(v5367) & extract<31:0>(v5295))
  t748 = extract<63:56>(v5370)
  t749 = extract<55:48>(v5370)
  t750 = extract<47:40>(v5370)
  t751 = extract<39:32>(v5370)
  t752 = extract<31:24>(v5369)
  t753 = extract<23:16>(v5369)
  t754 = extract<15:8>(v5369)
  t755 = zext<?>(v2807)
  t756 = (v5649 - v5656)
  t757 = (extract<31:0>(v5673) & extract<31:0>(v5596))
  t758 = extract<63:56>(v5714)
  t759 = extract<55:48>(v5714)
  t760 = extract<47:40>(v5714)
  t761 = extract<39:32>(v5714)
  t762 = extract<31:24>(v5713)
  t763 = extract<23:16>(v5713)
  t764 = extract<15:8>(v5713)
  t765 = extract<63:56>(v5743)
  t766 = extract<55:48>(v5743)
  t767 = extract<47:40>(v5743)
  t768 = extract<39:32>(v5743)
  t769 = extract<31:24>(v5743)
  t770 = extract<23:16>(v5743)
  t771 = extract<15:8>(v5743)
  t772 = extract<63:56>(v5957)
  t773 = extract<55:48>(v5957)
  t774 = extract<47:40>(v5957)
  t775 = extract<39:32>(v5957)
  t776 = extract<31:24>(v5957)
  t777 = extract<23:16>(v5957)
  t778 = extract<15:8>(v5957)
  t779 = (extract<31:0>(v5975) & 0x1)
  t780 = extract<63:56>(v6052)
  t781 = extract<55:48>(v6052)
  t782 = extract<47:40>(v6052)
  t783 = extract<39:32>(v6052)
  t784 = extract<31:24>(v6052)
  t785 = extract<23:16>(v6052)
  t786 = extract<15:8>(v6052)
  t787 = extract<63:56>(v5795)
  t788 = extract<55:48>(v5795)
  t789 = extract<47:40>(v5795)
  t790 = extract<39:32>(v5795)
  t791 = extract<31:24>(v5795)
  t792 = extract<23:16>(v5795)
  t793 = extract<15:8>(v5795)
  t794 = extract<63:56>(v6143)
  t795 = extract<55:48>(v6143)
  t796 = extract<47:40>(v6143)
  t797 = extract<39:32>(v6143)
  t798 = extract<31:24>(v6143)
  t799 = extract<23:16>(v6143)
  t800 = extract<15:8>(v6143)
  t801 = (extract<31:0>(v6163) & extract<31:0>(v6070))
  t802 = (v6165 & v6028)
  t803 = extract<63:56>(v6174)
  t804 = extract<55:48>(v6174)
  t805 = extract<47:40>(v6174)
  t806 = extract<39:32>(v6174)
  t807 = extract<31:24>(v6173)
  t808 = extract<23:16>(v6173)
  t809 = extract<15:8>(v6173)
  t810 = extract<63:56>(v5939)
  t811 = extract<55:48>(v5939)
  t812 = extract<47:40>(v5939)
  t813 = extract<39:32>(v5939)
  t814 = extract<31:24>(v5939)
  t815 = extract<23:16>(v5939)
  t816 = extract<15:8>(v5939)
  t817 = extract<63:56>(v6365)
  t818 = extract<55:48>(v6365)
  t819 = extract<47:40>(v6365)
  t820 = extract<39:32>(v6365)
  t821 = extract<31:24>(v6365)
  t822 = extract<23:16>(v6365)
  t823 = extract<15:8>(v6365)
  t824 = extract<63:56>(v6427)
  t825 = extract<55:48>(v6427)
  t826 = extract<47:40>(v6427)
  t827 = extract<39:32>(v6427)
  t828 = extract<31:24>(v6427)
  t829 = extract<23:16>(v6427)
  t830 = extract<15:8>(v6427)
  t831 = extract<63:56>(v6442)
  t832 = extract<55:48>(v6442)
  t833 = extract<47:40>(v6442)
  t834 = extract<39:32>(v6442)
  t835 = extract<31:24>(v6442)
  t836 = extract<23:16>(v6442)
  t837 = extract<15:8>(v6442)
  t838 = extract<63:56>(v6849)
  t839 = extract<55:48>(v6849)
  t840 = extract<47:40>(v6849)
  t841 = extract<39:32>(v6849)
  t842 = extract<31:24>(v6849)
  t843 = extract<23:16>(v6849)
  t844 = extract<15:8>(v6849)
  t845 = (extract<31:0>(v6805) & 0x1)
  t846 = extract<63:56>(v6986)
  t847 = extract<55:48>(v6986)
  t848 = extract<47:40>(v6986)
  t849 = extract<39:32>(v6986)
  t850 = extract<31:24>(v6986)
  t851 = extract<23:16>(v6986)
  t852 = extract<15:8>(v6986)
  t853 = extract<63:56>(v7031)
  t854 = extract<55:48>(v7031)
  t855 = extract<47:40>(v7031)
  t856 = extract<39:32>(v7031)
  t857 = extract<31:24>(v7031)
  t858 = extract<23:16>(v7031)
  t859 = extract<15:8>(v7031)
  t860 = extract<63:56>(v6994)
  t861 = extract<55:48>(v6994)
  t862 = extract<47:40>(v6994)
  t863 = extract<39:32>(v6994)
  t864 = extract<31:24>(v6994)
  t865 = extract<23:16>(v6994)
  t866 = extract<15:8>(v6994)
  t867 = extract<63:56>(v7132)
  t868 = extract<55:48>(v7132)
  t869 = extract<47:40>(v7132)
  t870 = extract<39:32>(v7132)
  t871 = extract<31:24>(v7132)
  t872 = extract<23:16>(v7132)
  t873 = extract<15:8>(v7132)
  t874 = extract<63:56>(v7195)
  t875 = extract<55:48>(v7195)
  t876 = extract<47:40>(v7195)
  t877 = extract<39:32>(v7195)
  t878 = extract<31:24>(v7195)
  t879 = extract<23:16>(v7195)
  t880 = extract<15:8>(v7195)
  t881 = (0xa8 & ((v7154 == 0) ? 0x1 : 0x0))
  t882 = zext<?>(v7272)
  t883 = extract<63:56>(v7285)
  t884 = extract<55:48>(v7285)
  t885 = extract<47:40>(v7285)
  t886 = extract<39:32>(v7285)
  t887 = extract<31:24>(v7285)
  t888 = extract<23:16>(v7285)
  t889 = extract<15:8>(v7285)
  t890 = extract<63:56>(v7321)
  t891 = extract<55:48>(v7321)
  t892 = extract<47:40>(v7321)
  t893 = extract<39:32>(v7321)
  t894 = extract<31:24>(v7321)
  t895 = extract<23:16>(v7321)
  t896 = extract<15:8>(v7321)
  t897 = extract<63:56>(v7353)
  t898 = extract<55:48>(v7353)
  t899 = extract<47:40>(v7353)
  t900 = extract<39:32>(v7353)
  t901 = extract<31:24>(v7353)
  t902 = extract<23:16>(v7353)
  t903 = extract<15:8>(v7353)
  t904 = extract<63:56>(v7182)
  t905 = extract<55:48>(v7182)
  t906 = extract<47:40>(v7182)
  t907 = extract<39:32>(v7182)
  t908 = extract<31:24>(v7182)
  t909 = extract<23:16>(v7182)
  t910 = extract<15:8>(v7182)
  t911 = extract<63:56>(v7462)
  t912 = extract<55:48>(v7462)
  t913 = extract<47:40>(v7462)
  t914 = extract<39:32>(v7462)
  t915 = extract<31:24>(v7462)
  t916 = extract<23:16>(v7462)
  t917 = extract<15:8>(v7462)
  t918 = extract<63:56>(v7483)
  t919 = extract<55:48>(v7483)
  t920 = extract<47:40>(v7483)
  t921 = extract<39:32>(v7483)
  t922 = extract<31:24>(v7483)
  t923 = extract<23:16>(v7483)
  t924 = extract<15:8>(v7483)
  t925 = extract<63:56>(v7614)
  t926 = extract<55:48>(v7614)
  t927 = extract<47:40>(v7614)
  t928 = extract<39:32>(v7614)
  t929 = extract<31:24>(v7614)
  t930 = extract<23:16>(v7614)
  t931 = extract<15:8>(v7614)
  t932 = extract<63:56>(v7829)
  t933 = extract<55:48>(v7829)
  t934 = extract<47:40>(v7829)
  t935 = extract<39:32>(v7829)
  t936 = extract<31:24>(v7829)
  t937 = extract<23:16>(v7829)
  t938 = extract<15:8>(v7829)
  t939 = extract<63:56>(v7886)
  t940 = extract<55:48>(v7886)
  t941 = extract<47:40>(v7886)
  t942 = extract<39:32>(v7886)
  t943 = extract<31:24>(v7886)
  t944 = extract<23:16>(v7886)
  t945 = extract<15:8>(v7886)
  t946 = extract<63:56>(v7917)
  t947 = extract<55:48>(v7917)
  t948 = extract<47:40>(v7917)
  t949 = extract<39:32>(v7917)
  t950 = extract<31:24>(v7917)
  t951 = extract<23:16>(v7917)
  t952 = extract<15:8>(v7917)
  t953 = extract<63:56>(v7948)
  t954 = extract<55:48>(v7948)
  t955 = extract<47:40>(v7948)
  t956 = extract<39:32>(v7948)
  t957 = extract<31:24>(v7948)
  t958 = extract<23:16>(v7948)
  t959 = extract<15:8>(v7948)
  t960 = extract<63:56>(v7977)
  t961 = extract<55:48>(v7977)
  t962 = extract<47:40>(v7977)
  t963 = extract<39:32>(v7977)
  t964 = extract<31:24>(v7977)
  t965 = extract<23:16>(v7977)
  t966 = extract<15:8>(v7977)
  t967 = extract<63:56>(v8021)
  t968 = extract<55:48>(v8021)
  t969 = extract<47:40>(v8021)
  t970 = extract<39:32>(v8021)
  t971 = extract<31:24>(v8021)
  t972 = extract<23:16>(v8021)
  t973 = extract<15:8>(v8021)
  t974 = extract<63:56>(v8046)
  t975 = extract<55:48>(v8046)
  t976 = extract<47:40>(v8046)
  t977 = extract<39:32>(v8046)
  t978 = extract<31:24>(v8046)
  t979 = extract<23:16>(v8046)
  t980 = extract<15:8>(v8046)
  t981 = extract<63:56>(v8075)
  t982 = extract<55:48>(v8075)
  t983 = extract<47:40>(v8075)
  t984 = extract<39:32>(v8075)
  t985 = extract<31:24>(v8075)
  t986 = extract<23:16>(v8075)
  t987 = extract<15:8>(v8075)
  t988 = extract<7:0>(v8246)
  t989 = (0x2 * extract<7:0>(v8246))
  t990 = (0x3 * extract<7:0>(v8246))
  t991 = (0x4 * extract<7:0>(v8246))
  t992 = (0x5 * extract<7:0>(v8246))
  t993 = (0x6 * extract<7:0>(v8246))
  t994 = (0x7 * extract<7:0>(v8246))
  t995 = (0x8 * extract<7:0>(v8246))
  t996 = (0x9 * extract<7:0>(v8246))
  t997 = (0xa * extract<7:0>(v8246))
  t998 = (0xb * extract<7:0>(v8246))
  t999 = (0xc * extract<7:0>(v8246))
  t1000 = (0xd * extract<7:0>(v8246))
  t1001 = (0xe * extract<7:0>(v8246))
  t1002 = (0xf * extract<7:0>(v8246))
  t1003 = (0x10 * extract<7:0>(v8246))
  t1004 = (0x11 * extract<7:0>(v8246))
  t1005 = (0x12 * extract<7:0>(v8246))
  t1006 = (0x13 * extract<7:0>(v8246))
  t1007 = (0x14 * extract<7:0>(v8246))
  t1008 = (0x15 * extract<7:0>(v8246))
  t1009 = (0x16 * extract<7:0>(v8246))
  t1010 = (0x17 * extract<7:0>(v8246))
  t1011 = (0x18 * extract<7:0>(v8246))
  t1012 = (0x19 * extract<7:0>(v8246))
  t1013 = (0x1a * extract<7:0>(v8246))
  t1014 = (0x1b * extract<7:0>(v8246))
  t1015 = (0x1c * extract<7:0>(v8246))
  t1016 = (0x1d * extract<7:0>(v8246))
  t1017 = (0x1e * extract<7:0>(v8246))
  t1018 = (0x1f * extract<7:0>(v8246))
  t1019 = (0x20 * extract<7:0>(v8246))
  t1020 = (0x21 * extract<7:0>(v8246))
  t1021 = (0x22 * extract<7:0>(v8246))
  t1022 = (0x23 * extract<7:0>(v8246))
  t1023 = (0x24 * extract<7:0>(v8246))
  t1024 = (0x25 * extract<7:0>(v8246))
  t1025 = (0x26 * extract<7:0>(v8246))
  t1026 = (0x27 * extract<7:0>(v8246))
  t1027 = (0x28 * extract<7:0>(v8246))
  t1028 = (0x29 * extract<7:0>(v8246))
  t1029 = (0x2a * extract<7:0>(v8246))
  t1030 = (0x2b * extract<7:0>(v8246))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425392fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f767f3: mov rbp, rsp
    rbp = v2770;

    // 0x140f767fd: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140f76805: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140f7680d: lea r8d, [rax + 0x20]
    r8 = t1;

    // 0x140f7681a: and r8d, ecx
    r8 = t2;

    // 0x140f7681d: mov rdi, rax
    rdi = v2792;

    // 0x140f76820: mov rcx, rax
    rcx = v2792;

    // 0x140f76823: shr rcx, 0x1c
    rcx = t3;

    // 0x140f76831: setb al
    rax = t4;

    // 0x140f76834: add ecx, eax
    rcx = t5;

    // 0x140f76836: mov rdx, rcx
    rdx = v2860;

    // 0x140f76839: shl rdx, 0x1c
    rdx = t6;

    // 0x140f7683d: or r8, rdx
    r8 = t7;

    // 0x140f76840: shr rdi, 0x38
    rdi = t8;

    // 0x140f7684e: sete cl
    rcx = t9;

    // 0x140f76851: and al, cl
    rax = t10;

    // 0x140f76853: add al, dil
    rax = t11;

    // 0x140f76856: movzx eax, al
    rax = t12;

    // 0x140f76859: shl rax, 0x38
    rax = t13;

    // 0x140f76867: and r8, rcx
    r8 = t14;

    // 0x140f7686a: or r8, rax
    r8 = t15;

    // 0x140f768bd: mov rdx, rax
    rdx = v3047;

    // 0x140f768c0: or rdx, rcx
    rdx = v2992;

    // 0x140f768ce: sub rax, r8
    rax = t16;

    // 0x140f768d1: imul rax, rdx
    rax = v3082;

    // 0x140f768e0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140f768f6: imul rax, rcx
    rax = t17;

    // 0x140f76901: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f76906: add rcx, rax
    rcx = t18;

    // 0x140f7690d: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x140f7691b: mov eax, ebx
    rax = t19;

    // 0x140f7691d: and eax, r12d
    rax = t20;

    // 0x140f76928: mov eax, ebx
    rax = t21;

    // 0x140f7692a: and eax, ecx
    rax = t22;

    // 0x140f7692c: add eax, eax
    rax = t23;

    // 0x140f7692e: lea edx, [rbx + rcx]
    rdx = t24;

    // 0x140f76931: and edx, r12d
    rdx = t25;

    // 0x140f76934: neg eax
    rax = t26;

    // 0x140f76936: lea r10d, [rbx + rax]
    r10 = t27;

    // 0x140f7693a: add r10d, 0x127401db
    r10 = t28;

    // 0x140f76941: and r10d, r12d
    r10 = t29;

    // 0x140f76944: mov r9, rbx
    r9 = v3167;

    // 0x140f76947: shr r9, 0x1e
    r9 = t30;

    // 0x140f7694b: mov eax, r9d
    rax = t31;

    // 0x140f7694e: and eax, r12d
    rax = t32;

    // 0x140f76954: mov r15, rbx
    r15 = v3167;

    // 0x140f76957: shr r15, 0x1d
    r15 = t33;

    // 0x140f7695b: mov esi, r15d
    rsi = t34;

    // 0x140f7695e: and esi, 0xd2cccac
    rsi = t35;

    // 0x140f76968: setb al
    rax = t36;

    // 0x140f76970: seta cl
    rcx = t37;

    // 0x140f76973: lea r8d, [rax + r9]
    r8 = t38;

    // 0x140f7697d: lea r14d, [r8 + r11]
    r14 = t39;

    // 0x140f76981: mov edx, r14d
    rdx = t39;

    // 0x140f76984: sub r14d, esi
    r14 = t40;

    // 0x140f76987: sub r14d, ecx
    r14 = t41;

    // 0x140f7698a: mov edi, r14d
    rdi = t41;

    // 0x140f7698d: shl r14, 0x1e
    r14 = t42;

    // 0x140f76991: or r10, r14
    r10 = t43;

    // 0x140f76994: and edx, r12d
    rdx = t44;

    // 0x140f76997: and edi, r12d
    rdi = t45;

    // 0x140f7699a: mov r13, rbx
    r13 = v3167;

    // 0x140f7699d: shr r13, 0x3c
    r13 = t46;

    // 0x140f769a1: mov r14, rbx
    r14 = v3167;

    // 0x140f769a4: shr r14, 0x3b
    r14 = t47;

    // 0x140f769ab: setb r11b
    r11 = t48;

    // 0x140f769b6: sete r8b
    r8 = t49;

    // 0x140f769ba: and al, r8b
    rax = t50;

    // 0x140f769bd: or al, r11b
    rax = t51;

    // 0x140f769c0: or esi, ecx
    rsi = t52;

    // 0x140f769c2: sete sil
    rsi = t53;

    // 0x140f769c6: and cl, sil
    rcx = t54;

    // 0x140f769cb: seta dl
    rdx = t55;

    // 0x140f769ce: or dl, cl
    rdx = t56;

    // 0x140f769d0: add al, r13b
    rax = t57;

    // 0x140f769d8: sbb al, dl
    rax = t58;

    // 0x140f769da: add al, 8
    rax = t59;

    // 0x140f769dc: movzx ecx, al
    rcx = t60;

    // 0x140f769df: shl rcx, 0x3c
    rcx = t61;

    // 0x140f769ed: and r10, rax
    r10 = t62;

    // 0x140f769f0: or r10, rcx
    r10 = t63;

    // 0x140f76a04: imul rcx, r10
    rcx = t64;

    // 0x140f76a08: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x140f76a0f: add rcx, qword ptr [r8 + 0x150]
    rcx = t65;

    // 0x140f76a26: mov ecx, ebx
    rcx = t66;

    // 0x140f76a28: and ecx, edx
    rcx = t67;

    // 0x140f76a2a: add ecx, ecx
    rcx = t68;

    // 0x140f76a2c: add edx, ebx
    rdx = t69;

    // 0x140f76a2e: and edx, r12d
    rdx = t70;

    // 0x140f76a31: neg ecx
    rcx = t71;

    // 0x140f76a33: lea edi, [rbx + rcx]
    rdi = t72;

    // 0x140f76a36: add edi, 0xd45e338
    rdi = t73;

    // 0x140f76a3c: and edi, r12d
    rdi = t74;

    // 0x140f76a3f: and r15d, 0x3c848d8e
    r15 = t75;

    // 0x140f76a4a: seta cl
    rcx = t76;

    // 0x140f76a50: adc r9d, 0x3e4246c7
    r9 = t77;

    // 0x140f76a57: mov edx, r9d
    rdx = t77;

    // 0x140f76a5a: sub edx, r15d
    rdx = t78;

    // 0x140f76a5d: sub edx, ecx
    rdx = t79;

    // 0x140f76a5f: mov esi, edx
    rsi = t79;

    // 0x140f76a61: shl rdx, 0x1e
    rdx = t80;

    // 0x140f76a65: or rdi, rdx
    rdi = t81;

    // 0x140f76a68: and esi, r12d
    rsi = t82;

    // 0x140f76a6b: and r9d, r12d
    r9 = t83;

    // 0x140f76a6e: and r14b, 0xd
    r14 = t84;

    // 0x140f76a72: or r15d, ecx
    r15 = t85;

    // 0x140f76a75: neg r15d
    r15 = t86;

    // 0x140f76a7f: sete dl
    rdx = t87;

    // 0x140f76a82: and cl, dl
    rcx = t88;

    // 0x140f76a87: seta dl
    rdx = t89;

    // 0x140f76a8a: or dl, cl
    rdx = t90;

    // 0x140f76a8c: add dl, r14b
    rdx = t91;

    // 0x140f76a93: adc r13b, 0
    r13 = t92;

    // 0x140f76a97: and rdi, rax
    rdi = t93;

    // 0x140f76a9a: sub r13b, dl
    r13 = t94;

    // 0x140f76a9d: add r13b, 6
    r13 = t95;

    // 0x140f76aa1: movzx eax, r13b
    rax = t96;

    // 0x140f76aa5: shl rax, 0x3c
    rax = t97;

    // 0x140f76aa9: or rdi, rax
    rdi = t98;

    // 0x140f76abd: imul rcx, rdi
    rcx = t99;

    // 0x140f76ac1: add rcx, qword ptr [r8 + 0x158]
    rcx = t100;

    // 0x140f76acf: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x140f76ada: mov r9, qword ptr [r8 + 0xa8]
    r9 = v2315;

    // 0x140f76ae1: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2390;

    // 0x140f76aec: mov r10, qword ptr [r8 + 0xf0]
    r10 = v2406;

    // 0x140f76af3: mov rbx, qword ptr [r8 + 0xf8]
    rbx = v2053;

    // 0x140f76afa: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x140f76b08: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x140f76b16: mov rax, qword ptr [rbp - 0x70]
    rax = v2946;

    // 0x140f76b1a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3090;

    // 0x140f76b23: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140f76b27: lea ecx, [rax + 0x28]
    rcx = t101;

    // 0x140f76b2f: and ecx, eax
    rcx = t102;

    // 0x140f76b36: mov rdx, rcx
    rdx = v3973;

    // 0x140f76b39: setb al
    rax = t103;

    // 0x140f76b3c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2824;

    // 0x140f76b40: add esi, eax
    rsi = t104;

    // 0x140f76b42: mov rcx, rsi
    rcx = v4002;

    // 0x140f76b45: shl rcx, 0x1c
    rcx = t105;

    // 0x140f76b49: or rdx, rcx
    rdx = t106;

    // 0x140f76b52: sete cl
    rcx = t107;

    // 0x140f76b55: and al, cl
    rax = t108;

    // 0x140f76b57: add al, byte ptr [rbp - 8]
    rax = t109;

    // 0x140f76b64: and rdx, rcx
    rdx = t110;

    // 0x140f76b67: movzx eax, al
    rax = t111;

    // 0x140f76b6a: shl rax, 0x38
    rax = t112;

    // 0x140f76b6e: or rdx, rax
    rdx = t113;

    // 0x140f76b71: mov r13, rdx
    r13 = v4070;

    // 0x140f76b7e: mov rsi, r14
    rsi = v3963;

    // 0x140f76b81: xor rsi, rdx
    rsi = v4079;

    // 0x140f76b88: mov rcx, rsi
    rcx = v4090;

    // 0x140f76b8f: mov rax, rsi
    rax = v4090;

    // 0x140f76ba6: mov r8, r14
    r8 = v3963;

    // 0x140f76ba9: xor r8, rdi
    r8 = v4126;

    // 0x140f76bb0: mov rcx, r8
    rcx = v4137;

    // 0x140f76bb7: mov r12, r8
    r12 = v4137;

    // 0x140f76bef: mov rdi, r14
    rdi = v3963;

    // 0x140f76bf2: xor rdi, rax
    rdi = v4217;

    // 0x140f76bf9: mov rcx, rdi
    rcx = v4228;

    // 0x140f76c00: mov r8, rdi
    r8 = v4228;

    // 0x140f76c2c: or rcx, rdx
    rcx = v4197;

    // 0x140f76c3c: mov rdi, r14
    rdi = v3963;

    // 0x140f76c3f: xor rdi, rdx
    rdi = v4320;

    // 0x140f76c46: mov rcx, rdi
    rcx = v4331;

    // 0x140f76c4d: mov r8, rdi
    r8 = v4331;

    // 0x140f76c8c: sub rax, r13
    rax = t114;

    // 0x140f76c8f: imul rax, rcx
    rax = v4432;

    // 0x140f76c97: mov r8, rcx
    r8 = v4412;

    // 0x140f76ca5: mov rcx, rsi
    rcx = v4468;

    // 0x140f76ca8: sub rcx, r13
    rcx = t115;

    // 0x140f76cab: sub rcx, rax
    rcx = t116;

    // 0x140f76cae: imul rcx, qword ptr [rbp - 0x40]
    rcx = v4480;

    // 0x140f76cc1: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x140f76cf9: imul rdx, r8
    rdx = v4542;

    // 0x140f76d10: imul rcx, qword ptr [rbp - 0x30]
    rcx = v4580;

    // 0x140f76d2f: mov rdx, rcx
    rdx = v4638;

    // 0x140f76d39: mov rax, r10
    rax = v3929;

    // 0x140f76d44: mov rdi, r15
    rdi = v3912;

    // 0x140f76d47: mov rsi, r15
    rsi = v3912;

    // 0x140f76d59: add rdi, rax
    rdi = v4668;

    // 0x140f76d5c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2992;

    // 0x140f76d60: imul rdx, r15
    rdx = v4646;

    // 0x140f76d82: mov rax, r10
    rax = v3929;

    // 0x140f76d8e: mov r8, rdi
    r8 = v4698;

    // 0x140f76d99: add rdi, rax
    rdi = v4750;

    // 0x140f76d9f: mov r9, rdi
    r9 = v4771;

    // 0x140f76da5: add r9, r9
    r9 = v4789;

    // 0x140f76da8: lea rax, [rdi + rbx]
    rax = v3931;

    // 0x140f76dac: mov r10, rbx
    r10 = v3931;

    // 0x140f76db6: mov rdx, rax
    rdx = v4804;

    // 0x140f76db9: sub rax, r9
    rax = v4804;

    // 0x140f76dc0: mov rsi, rdi
    rsi = v4771;

    // 0x140f76dca: mov r8, rbx
    r8 = v3931;

    // 0x140f76dcd: shr r8, 0x21
    r8 = t117;

    // 0x140f76dd1: mov r9, rdi
    r9 = v4771;

    // 0x140f76de8: and rdx, r8
    rdx = t118;

    // 0x140f76deb: shr r10, 0x22
    r10 = t119;

    // 0x140f76df2: adc esi, r10d
    rsi = t120;

    // 0x140f76df5: and rax, r8
    rax = t121;

    // 0x140f76dfb: sbb esi, edi
    rsi = t120;

    // 0x140f76dfd: shl rsi, 0x22
    rsi = t122;

    // 0x140f76e01: or rsi, rax
    rsi = t123;

    // 0x140f76e0e: mov rax, rsi
    rax = v4947;

    // 0x140f76e11: sub rax, rcx
    rax = t124;

    // 0x140f76e1e: add rdx, rax
    rdx = t125;

    // 0x140f76e2e: imul rdx, r15
    rdx = v4985;

    // 0x140f76e32: add rax, rdx
    rax = t126;

    // 0x140f76e46: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3167;

    // 0x140f76e4a: mov rax, rsi
    rax = v5028;

    // 0x140f76e4d: xor rax, rdi
    rax = t127;

    // 0x140f76e50: imul rax, rdi
    rax = t128;

    // 0x140f76e54: mov rcx, rax
    rcx = v5039;

    // 0x140f76e57: shr rcx, 0x3c
    rcx = t129;

    // 0x140f76e5b: mov rdx, rax
    rdx = v5039;

    // 0x140f76e5e: shr rdx, 0x20
    rdx = t130;

    // 0x140f76e62: shr rdx, cl
    rdx = t131;

    // 0x140f76e65: xor rdx, rax
    rdx = t132;

    // 0x140f76e72: mov r9, rsi
    r9 = v5028;

    // 0x140f76e75: xor r9, r8
    r9 = t133;

    // 0x140f76e78: imul r9, r8
    r9 = t134;

    // 0x140f76e7c: mov rcx, r9
    rcx = v5086;

    // 0x140f76e7f: shr rcx, 0x3c
    rcx = t135;

    // 0x140f76e83: mov rax, r9
    rax = v5086;

    // 0x140f76e86: shr rax, 0x20
    rax = t136;

    // 0x140f76e8a: shr rax, cl
    rax = t137;

    // 0x140f76e8d: imul rdx, rdi
    rdx = t138;

    // 0x140f76e91: xor rax, r9
    rax = t139;

    // 0x140f76e94: imul rax, r8
    rax = t140;

    // 0x140f76e98: xor rdx, rax
    rdx = t141;

    // 0x140f76ea5: mov r9, rsi
    r9 = v5028;

    // 0x140f76ea8: xor r9, rdi
    r9 = t142;

    // 0x140f76eab: imul r9, rdi
    r9 = t143;

    // 0x140f76eaf: mov rcx, r9
    rcx = v5148;

    // 0x140f76eb2: shr rcx, 0x3c
    rcx = t144;

    // 0x140f76eb6: mov r10, r9
    r10 = v5148;

    // 0x140f76eb9: shr r10, 0x20
    r10 = t145;

    // 0x140f76ebd: shr r10, cl
    r10 = t146;

    // 0x140f76eca: add r8, rdx
    r8 = t147;

    // 0x140f76ecd: xor r10, r9
    r10 = t148;

    // 0x140f76ed0: imul r10, rdi
    r10 = t149;

    // 0x140f76ed4: xor r10, rax
    r10 = t150;

    // 0x140f76ee1: xor rdi, r10
    rdi = t151;

    // 0x140f76eee: mov r9, rsi
    r9 = v5028;

    // 0x140f76ef1: xor r9, rdx
    r9 = t152;

    // 0x140f76ef4: imul r9, rdx
    r9 = t153;

    // 0x140f76ef8: mov rcx, r9
    rcx = v5225;

    // 0x140f76efb: shr rcx, 0x3c
    rcx = t154;

    // 0x140f76eff: mov r10, r9
    r10 = v5225;

    // 0x140f76f02: shr r10, 0x20
    r10 = t155;

    // 0x140f76f06: shr r10, cl
    r10 = t156;

    // 0x140f76f09: xor r10, r9
    r10 = t157;

    // 0x140f76f0c: imul r10, rdx
    r10 = t158;

    // 0x140f76f10: xor r10, rax
    r10 = t159;

    // 0x140f76f1d: xor rcx, r10
    rcx = t160;

    // 0x140f76f22: or rcx, rdi
    rcx = t161;

    // 0x140f76f25: sete dl
    rdx = t162;

    // 0x140f76f32: mov r9, rsi
    r9 = v5028;

    // 0x140f76f35: xor r9, rdi
    r9 = t163;

    // 0x140f76f38: imul r9, rdi
    r9 = t164;

    // 0x140f76f3c: mov rcx, r9
    rcx = v5308;

    // 0x140f76f3f: shr rcx, 0x3c
    rcx = t165;

    // 0x140f76f43: mov r10, r9
    r10 = v5308;

    // 0x140f76f46: shr r10, 0x20
    r10 = t166;

    // 0x140f76f4a: shr r10, cl
    r10 = t167;

    // 0x140f76f4d: xor r10, r9
    r10 = t168;

    // 0x140f76f50: imul r10, rdi
    r10 = t169;

    // 0x140f76f54: xor r10, rax
    r10 = t170;

    // 0x140f76f69: sete al
    rax = t171;

    // 0x140f76f6c: and eax, edx
    rax = t172;

    // 0x140f76f6e: mov rsi, rax
    rsi = v5370;

    // 0x140f76f75: movzx eax, byte ptr [rbp - 0x38]
    rax = t173;

    // 0x140f76f83: mov r9, rax
    r9 = v5391;

    // 0x140f76f86: xor r9, rdx
    r9 = t174;

    // 0x140f76f89: imul r9, rdx
    r9 = t175;

    // 0x140f76f8d: mov rcx, r9
    rcx = v5404;

    // 0x140f76f90: shr rcx, 0x3c
    rcx = t176;

    // 0x140f76f94: mov rdi, r9
    rdi = v5404;

    // 0x140f76f97: shr rdi, 0x20
    rdi = t177;

    // 0x140f76f9b: shr rdi, cl
    rdi = t178;

    // 0x140f76fa8: mov r11, rax
    r11 = v5391;

    // 0x140f76fab: xor r11, r10
    r11 = t179;

    // 0x140f76fae: imul r11, r10
    r11 = t180;

    // 0x140f76fb2: mov rcx, r11
    rcx = v5444;

    // 0x140f76fb5: shr rcx, 0x3c
    rcx = t181;

    // 0x140f76fb9: mov rbx, r11
    rbx = v5444;

    // 0x140f76fbc: shr rbx, 0x20
    rbx = t182;

    // 0x140f76fc0: shr rbx, cl
    rbx = t183;

    // 0x140f76fc3: xor rdi, r9
    rdi = t184;

    // 0x140f76fc6: imul rdi, rdx
    rdi = t185;

    // 0x140f76fca: xor rbx, r11
    rbx = t186;

    // 0x140f76fcd: imul rbx, r10
    rbx = t187;

    // 0x140f76fd1: xor rbx, rdi
    rbx = t188;

    // 0x140f76fde: xor r9, rbx
    r9 = t189;

    // 0x140f76feb: mov r10, rax
    r10 = v5391;

    // 0x140f76fee: xor r10, rdx
    r10 = t190;

    // 0x140f76ff1: imul r10, rdx
    r10 = t191;

    // 0x140f76ff5: mov rcx, r10
    rcx = v5522;

    // 0x140f76ff8: shr rcx, 0x3c
    rcx = t192;

    // 0x140f76ffc: mov r11, r10
    r11 = v5522;

    // 0x140f76fff: shr r11, 0x20
    r11 = t193;

    // 0x140f77003: shr r11, cl
    r11 = t194;

    // 0x140f77006: xor r11, r10
    r11 = t195;

    // 0x140f77009: imul r11, rdx
    r11 = t196;

    // 0x140f7700d: xor r11, rdi
    r11 = t197;

    // 0x140f7701a: xor rcx, r11
    rcx = t198;

    // 0x140f7701d: imul r8, rsi
    r8 = t199;

    // 0x140f77023: or rcx, r9
    rcx = t200;

    // 0x140f77026: sete dl
    rdx = t201;

    // 0x140f77033: mov r10, rax
    r10 = v5391;

    // 0x140f77036: xor r10, r9
    r10 = t202;

    // 0x140f77039: imul r10, r9
    r10 = t203;

    // 0x140f7703d: mov rcx, r10
    rcx = v5609;

    // 0x140f77040: shr rcx, 0x3c
    rcx = t204;

    // 0x140f77044: mov r11, r10
    r11 = v5609;

    // 0x140f77047: shr r11, 0x20
    r11 = t205;

    // 0x140f7704b: shr r11, cl
    r11 = t206;

    // 0x140f7704e: xor r11, r10
    r11 = t207;

    // 0x140f77051: imul r11, r9
    r11 = t208;

    // 0x140f77055: xor r11, rdi
    r11 = t209;

    // 0x140f77067: sete sil
    rsi = t210;

    // 0x140f77075: xor rax, r9
    rax = t211;

    // 0x140f77078: imul rax, r9
    rax = t212;

    // 0x140f7707c: mov rcx, rax
    rcx = v5684;

    // 0x140f7707f: shr rcx, 0x3c
    rcx = t213;

    // 0x140f77083: mov r10, rax
    r10 = v5684;

    // 0x140f77086: shr r10, 0x20
    r10 = t214;

    // 0x140f7708a: shr r10, cl
    r10 = t215;

    // 0x140f7708d: and esi, edx
    rsi = t216;

    // 0x140f77093: xor r10, rax
    r10 = t217;

    // 0x140f77096: imul r10, r9
    r10 = t218;

    // 0x140f7709a: xor r10, rdi
    r10 = t219;

    // 0x140f770a4: mov rax, r10
    rax = v5743;

    // 0x140f770a7: sub rax, r8
    rax = t220;

    // 0x140f770b4: add r15, rax
    r15 = t221;

    // 0x140f770b7: imul r15, rsi
    r15 = t222;

    // 0x140f770c5: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t223;

    // 0x140f770d7: mov r9, rcx
    r9 = v5787;

    // 0x140f770da: mov rdx, rcx
    rdx = v5787;

    // 0x140f770dd: xor r9, rax
    r9 = t224;

    // 0x140f770e0: imul r9, rax
    r9 = t225;

    // 0x140f770e4: mov rcx, r9
    rcx = v5804;

    // 0x140f770e7: shr rcx, 0x3c
    rcx = t226;

    // 0x140f770eb: mov rdi, r9
    rdi = v5804;

    // 0x140f770ee: shr rdi, 0x20
    rdi = t227;

    // 0x140f770f2: shr rdi, cl
    rdi = t228;

    // 0x140f770f5: add r15, r8
    r15 = t229;

    // 0x140f770f8: xor rdi, r9
    rdi = t230;

    // 0x140f770fb: imul rdi, rax
    rdi = t231;

    // 0x140f77109: mov r8, rdx
    r8 = v5795;

    // 0x140f7710c: xor r8, rax
    r8 = t232;

    // 0x140f7710f: imul r8, rax
    r8 = t233;

    // 0x140f77113: mov rcx, r8
    rcx = v5863;

    // 0x140f77116: shr rcx, 0x3c
    rcx = t234;

    // 0x140f7711a: mov r10, r8
    r10 = v5863;

    // 0x140f7711d: shr r10, 0x20
    r10 = t235;

    // 0x140f77121: shr r10, cl
    r10 = t236;

    // 0x140f77124: xor r10, r8
    r10 = t237;

    // 0x140f77127: imul r10, rax
    r10 = t238;

    // 0x140f7712e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3022;

    // 0x140f77145: sub rcx, r15
    rcx = t239;

    // 0x140f77148: imul rcx, rax
    rcx = v5927;

    // 0x140f7714c: mov r13, rcx
    r13 = v5935;

    // 0x140f7714f: xor r10, rdi
    r10 = t240;

    // 0x140f7715e: xor rcx, r10
    rcx = t241;

    // 0x140f77168: sete al
    rax = t242;

    // 0x140f77175: mov r10, rdx
    r10 = v5795;

    // 0x140f77178: xor r10, r8
    r10 = t243;

    // 0x140f7717b: imul r10, r8
    r10 = t244;

    // 0x140f7717f: mov rcx, r10
    rcx = v5988;

    // 0x140f77182: shr rcx, 0x3c
    rcx = t245;

    // 0x140f77186: mov r11, r10
    r11 = v5988;

    // 0x140f77189: shr r11, 0x20
    r11 = t246;

    // 0x140f7718d: shr r11, cl
    r11 = t247;

    // 0x140f77190: xor r11, r10
    r11 = t248;

    // 0x140f77193: imul r11, r8
    r11 = t249;

    // 0x140f77197: and eax, esi
    rax = t250;

    // 0x140f77199: xor r11, rdi
    r11 = t251;

    // 0x140f771a9: xor rcx, r11
    rcx = t252;

    // 0x140f771b3: sete r8b
    r8 = t253;

    // 0x140f771c1: mov r11, rdx
    r11 = v5795;

    // 0x140f771cb: xor r11, r10
    r11 = t254;

    // 0x140f771ce: imul r11, r10
    r11 = t255;

    // 0x140f771d2: mov rcx, r11
    rcx = v6094;

    // 0x140f771d5: shr rcx, 0x3c
    rcx = t256;

    // 0x140f771d9: mov rbx, r11
    rbx = v6094;

    // 0x140f771dc: shr rbx, 0x20
    rbx = t257;

    // 0x140f771e0: shr rbx, cl
    rbx = t258;

    // 0x140f771e3: xor rbx, r11
    rbx = t259;

    // 0x140f771e6: imul rbx, r10
    rbx = t260;

    // 0x140f771ea: xor rbx, rdi
    rbx = t261;

    // 0x140f771f7: xor rcx, rbx
    rcx = t262;

    // 0x140f77206: sete cl
    rcx = t263;

    // 0x140f77209: and ecx, r8d
    rcx = t264;

    // 0x140f7720c: and ecx, eax
    rcx = t265;

    // 0x140f7720e: mov r9, rcx
    r9 = v6174;

    // 0x140f77222: mov r8, rdx
    r8 = v5795;

    // 0x140f77225: xor r8, rax
    r8 = t266;

    // 0x140f77228: imul r8, rax
    r8 = t267;

    // 0x140f7722c: mov rcx, r8
    rcx = v6205;

    // 0x140f7722f: shr rcx, 0x3c
    rcx = t268;

    // 0x140f77233: mov r11, r8
    r11 = v6205;

    // 0x140f77236: shr r11, 0x20
    r11 = t269;

    // 0x140f7723a: shr r11, cl
    r11 = t270;

    // 0x140f7723d: xor r11, r8
    r11 = t271;

    // 0x140f77240: imul r11, rax
    r11 = t272;

    // 0x140f77244: xor r11, rdi
    r11 = t273;

    // 0x140f77247: sub r11, r15
    r11 = t274;

    // 0x140f7724a: sub r11, r13
    r11 = t275;

    // 0x140f77257: add rdi, r11
    rdi = t276;

    // 0x140f7725a: mov rdx, qword ptr [rbp - 8]
    rdx = v4412;

    // 0x140f7726e: xor r14, rax
    r14 = v6298;

    // 0x140f77275: mov rcx, r14
    rcx = v6307;

    // 0x140f7727c: mov rsi, r14
    rsi = v6307;

    // 0x140f77294: imul rdi, r9
    rdi = t277;

    // 0x140f77298: mov rax, rsi
    rax = v6347;

    // 0x140f7729b: sub rax, r15
    rax = t278;

    // 0x140f772a5: sub rax, r13
    rax = t279;

    // 0x140f772a8: sub rax, rdi
    rax = t280;

    // 0x140f772bc: add rcx, rax
    rcx = t281;

    // 0x140f772bf: imul rcx, rdx
    rcx = v6419;

    // 0x140f772ca: lea rax, [rdi + r13]
    rax = t282;

    // 0x140f772d5: add rax, r15
    rax = t283;

    // 0x140f772d8: add rax, rcx
    rax = t284;

    // 0x140f772e5: sub r13, rax
    r13 = t285;

    // 0x140f772f2: mov r8, qword ptr [rbp - 0x18]
    r8 = v3167;

    // 0x140f772f6: mov rbx, r8
    rbx = v6483;

    // 0x140f772f9: xor rbx, r11
    rbx = t286;

    // 0x140f772fc: imul rbx, r11
    rbx = t287;

    // 0x140f77300: mov rcx, rbx
    rcx = v6494;

    // 0x140f77303: shr rcx, 0x3c
    rcx = t288;

    // 0x140f77307: mov rax, rbx
    rax = v6494;

    // 0x140f7730a: shr rax, 0x20
    rax = t289;

    // 0x140f7730e: shr rax, cl
    rax = t290;

    // 0x140f77311: xor rax, rbx
    rax = t291;

    // 0x140f7731e: mov r14, r8
    r14 = v6483;

    // 0x140f77321: xor r14, rbx
    r14 = t292;

    // 0x140f77324: imul r14, rbx
    r14 = t293;

    // 0x140f77328: mov rcx, r14
    rcx = v6541;

    // 0x140f7732b: shr rcx, 0x3c
    rcx = t294;

    // 0x140f7732f: mov r12, r14
    r12 = v6541;

    // 0x140f77332: shr r12, 0x20
    r12 = t295;

    // 0x140f77336: shr r12, cl
    r12 = t296;

    // 0x140f77339: imul rax, r11
    rax = t297;

    // 0x140f7733d: xor r12, r14
    r12 = t298;

    // 0x140f77340: imul r12, rbx
    r12 = t299;

    // 0x140f77344: xor rax, r12
    rax = t300;

    // 0x140f77351: mov rbx, r8
    rbx = v6483;

    // 0x140f77354: xor rbx, r11
    rbx = t301;

    // 0x140f77357: imul rbx, r11
    rbx = t302;

    // 0x140f7735b: mov rcx, rbx
    rcx = v6603;

    // 0x140f7735e: shr rcx, 0x3c
    rcx = t303;

    // 0x140f77362: mov r14, rbx
    r14 = v6603;

    // 0x140f77365: shr r14, 0x20
    r14 = t304;

    // 0x140f77369: shr r14, cl
    r14 = t305;

    // 0x140f77376: xor rcx, rax
    rcx = t306;

    // 0x140f77379: xor r14, rbx
    r14 = t307;

    // 0x140f7737c: imul r14, r11
    r14 = t308;

    // 0x140f77380: xor r14, r12
    r14 = t309;

    // 0x140f7738d: xor r11, r14
    r11 = t310;

    // 0x140f77390: or r11, rcx
    r11 = t311;

    // 0x140f7739d: mov rbx, r8
    rbx = v6483;

    // 0x140f773a0: xor rbx, rax
    rbx = t312;

    // 0x140f773a3: imul rbx, rax
    rbx = t313;

    // 0x140f773a7: mov rcx, rbx
    rcx = v6686;

    // 0x140f773aa: shr rcx, 0x3c
    rcx = t314;

    // 0x140f773ae: mov r14, rbx
    r14 = v6686;

    // 0x140f773b1: shr r14, 0x20
    r14 = t315;

    // 0x140f773b5: shr r14, cl
    r14 = t316;

    // 0x140f773b8: xor r14, rbx
    r14 = t317;

    // 0x140f773bb: imul r14, rax
    r14 = t318;

    // 0x140f773bf: xor r14, r12
    r14 = t319;

    // 0x140f773cc: xor rcx, r14
    rcx = t320;

    // 0x140f773cf: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x140f773d9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2992;

    // 0x140f773e5: imul r13, r14
    r13 = v6473;

    // 0x140f773ec: or rcx, r11
    rcx = t321;

    // 0x140f773ef: mov rax, qword ptr [rbp - 0x60]
    rax = v4077;

    // 0x140f773f3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4440;

    // 0x140f773f7: lea rcx, [rcx + rax]
    rcx = t322;

    // 0x140f773fb: mov rax, qword ptr [rbp - 0x50]
    rax = v4488;

    // 0x140f77407: sete r10b
    r10 = t323;

    // 0x140f77415: xor r8, r9
    r8 = t324;

    // 0x140f77418: imul r8, r9
    r8 = t325;

    // 0x140f7741c: mov rcx, r8
    rcx = v6816;

    // 0x140f7741f: shr rcx, 0x3c
    rcx = t326;

    // 0x140f77423: mov rax, r8
    rax = v6816;

    // 0x140f77426: shr rax, 0x20
    rax = t327;

    // 0x140f7742a: shr rax, cl
    rax = t328;

    // 0x140f7742d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4609;

    // 0x140f77434: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4708;

    // 0x140f7743b: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5007;

    // 0x140f77446: and r10d, edi
    r10 = t329;

    // 0x140f77449: xor rax, r8
    rax = t330;

    // 0x140f7744c: imul rax, r9
    rax = t331;

    // 0x140f77450: xor rax, r12
    rax = t332;

    // 0x140f77453: sub rax, r15
    rax = t333;

    // 0x140f77456: sub rax, qword ptr [rbp - 0xb0]
    rax = t334;

    // 0x140f7745d: sub rax, qword ptr [rbp - 0xc0]
    rax = t335;

    // 0x140f77464: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6427;

    // 0x140f7746b: sub rax, rdx
    rax = t336;

    // 0x140f7746e: sub rax, r13
    rax = t337;

    // 0x140f7747b: add rcx, rax
    rcx = t338;

    // 0x140f7747e: add r15, qword ptr [rbp - 0x20]
    r15 = t339;

    // 0x140f77482: add r15, qword ptr [rbp - 0xc8]
    r15 = t340;

    // 0x140f77489: add r15, rdx
    r15 = t341;

    // 0x140f7748c: add r15, r13
    r15 = t342;

    // 0x140f77499: add rax, r15
    rax = t343;

    // 0x140f7749c: imul rcx, r10
    rcx = t344;

    // 0x140f774a0: add rax, rcx
    rax = t345;

    // 0x140f774a3: mov r9, rax
    r9 = v6986;

    // 0x140f774aa: mov r8, qword ptr [rbp - 0x88]
    r8 = v3047;

    // 0x140f774bd: mov rcx, qword ptr [rbp - 8]
    rcx = v6280;

    // 0x140f774c1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v6174;

    // 0x140f774c8: or rcx, r15
    rcx = t346;

    // 0x140f774cf: or rax, rcx
    rax = v7031;

    // 0x140f774d2: imul rax, qword ptr [rbp - 0x80]
    rax = t347;

    // 0x140f774d7: or r10, r14
    r10 = t348;

    // 0x140f774e4: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x140f774ef: add rcx, qword ptr [rbp - 0x90]
    rcx = t349;

    // 0x140f774f6: sub rcx, rax
    rcx = t350;

    // 0x140f77503: add rsi, rcx
    rsi = t351;

    // 0x140f77510: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3116;

    // 0x140f77517: imul rcx, rdi
    rcx = t352;

    // 0x140f7751b: add rax, rcx
    rax = t353;

    // 0x140f7751e: imul rsi, r10
    rsi = t354;

    // 0x140f77522: add rsi, rax
    rsi = t355;

    // 0x140f77525: mov rax, qword ptr [rbp - 0xd8]
    rax = v6143;

    // 0x140f7752c: or rax, qword ptr [rbp - 0xe0]
    rax = t356;

    // 0x140f77533: or rax, qword ptr [rbp - 0xe8]
    rax = t357;

    // 0x140f7753a: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x140f7754a: setne al
    rax = t358;

    // 0x140f7754d: mov r11, r10
    r11 = v7060;

    // 0x140f77550: mov r9, r10
    r9 = v7060;

    // 0x140f77553: or r9, r8
    r9 = v7184;

    // 0x140f77556: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4291;

    // 0x140f7755a: or r9, rsi
    r9 = v7186;

    // 0x140f77564: mov r10, qword ptr [rbp - 0x68]
    r10 = v4395;

    // 0x140f7756b: mov r9, qword ptr [rbp - 0x78]
    r9 = v4204;

    // 0x140f7756f: mov r14, r9
    r14 = v7222;

    // 0x140f77572: or r14, r10
    r14 = v7213;

    // 0x140f77579: or al, r8b
    rax = t358;

    // 0x140f7757f: and dl, al
    rdx = t359;

    // 0x140f77584: movzx eax, dl
    rax = t360;

    // 0x140f7758d: or rdx, r11
    rdx = v7182;

    // 0x140f7759a: imul rax, rdx
    rax = t361;

    // 0x140f7759e: mov rsi, rdx
    rsi = v7285;

    // 0x140f775b2: add rdx, rax
    rdx = t362;

    // 0x140f775b5: imul rdx, qword ptr [rbp - 0x120]
    rdx = t363;

    // 0x140f775cf: imul rax, rdi
    rax = t364;

    // 0x140f775d3: imul rax, rsi
    rax = t365;

    // 0x140f775d7: add rax, rcx
    rax = t366;

    // 0x140f775f6: add rax, qword ptr [rbp - 0x108]
    rax = t367;

    // 0x140f775fd: mov r10, rax
    r10 = v7383;

    // 0x140f77600: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3167;

    // 0x140f77604: sub rcx, r14
    rcx = t368;

    // 0x140f77611: add rcx, rax
    rcx = t369;

    // 0x140f77614: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5370;

    // 0x140f77618: mov rdi, rsi
    rdi = v7413;

    // 0x140f7761b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5907;

    // 0x140f77622: or rdi, r9
    rdi = t370;

    // 0x140f77629: or rdi, r11
    rdi = t371;

    // 0x140f7762c: or rdi, r15
    rdi = t372;

    // 0x140f7762f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5714;

    // 0x140f77633: or rdi, rdx
    rdi = t373;

    // 0x140f77640: imul r8, rdx
    r8 = t374;

    // 0x140f77652: imul r8, rdx
    r8 = t375;

    // 0x140f77656: imul r10, rdx
    r10 = t376;

    // 0x140f77668: imul r13, rsi
    r13 = t377;

    // 0x140f77676: add rbx, r13
    rbx = t378;

    // 0x140f77679: imul rbx, rdx
    rbx = t379;

    // 0x140f7767d: or rdx, rsi
    rdx = t380;

    // 0x140f77680: imul rdx, rcx
    rdx = t381;

    // 0x140f77684: mov r10, qword ptr [rbp - 0x60]
    r10 = v6792;

    // 0x140f77688: sub r10, rdx
    r10 = t382;

    // 0x140f7768b: sub r10, r14
    r10 = t383;

    // 0x140f7768e: add r10, rax
    r10 = t384;

    // 0x140f77691: imul r10, r9
    r10 = v7547;

    // 0x140f77695: mov rax, qword ptr [rbp - 0x58]
    rax = v7031;

    // 0x140f77699: or rax, r11
    rax = t385;

    // 0x140f7769c: sub rcx, r10
    rcx = t386;

    // 0x140f7769f: sub rcx, rdx
    rcx = t387;

    // 0x140f776a2: imul rcx, rax
    rcx = t388;

    // 0x140f776a6: add rdx, r14
    rdx = t389;

    // 0x140f776a9: add rdx, r10
    rdx = t390;

    // 0x140f776b6: add rax, rdx
    rax = t391;

    // 0x140f776b9: add rax, rcx
    rax = t392;

    // 0x140f776c4: sub r13, rbx
    r13 = t393;

    // 0x140f776d1: add r10, r13
    r10 = t394;

    // 0x140f776d4: imul r10, r9
    r10 = v7643;

    // 0x140f776d8: sub r13, r10
    r13 = t395;

    // 0x140f776e5: add r11, r13
    r11 = t396;

    // 0x140f776e8: mov r12, r15
    r12 = v7029;

    // 0x140f776eb: imul r11, r15
    r11 = t397;

    // 0x140f776ef: or r12, r9
    r12 = t398;

    // 0x140f776f2: add r8, qword ptr [rbp - 0x20]
    r8 = t399;

    // 0x140f77700: add r14, r8
    r14 = t400;

    // 0x140f77703: add r14, qword ptr [rbp - 0x30]
    r14 = t401;

    // 0x140f77707: mov rax, qword ptr [rbp - 0xa8]
    rax = v3931;

    // 0x140f7770e: imul r12, rax
    r12 = t402;

    // 0x140f7771c: imul rdx, rax
    rdx = t403;

    // 0x140f7772a: imul r15, r12
    r15 = t404;

    // 0x140f7772e: add rdx, r15
    rdx = t405;

    // 0x140f77731: mov rcx, qword ptr [rbp - 8]
    rcx = v6280;

    // 0x140f77735: imul rdx, rcx
    rdx = v7730;

    // 0x140f77739: or rdi, rcx
    rdi = t406;

    // 0x140f7773c: imul r14, rcx
    r14 = v7704;

    // 0x140f77740: sub r13, r11
    r13 = t407;

    // 0x140f7774d: add r9, r13
    r9 = t408;

    // 0x140f77750: imul r9, rcx
    r9 = v7765;

    // 0x140f77754: mov r8, qword ptr [rbp - 0x130]
    r8 = v3929;

    // 0x140f7777b: mov rcx, r8
    rcx = v7777;

    // 0x140f7777e: add rax, r8
    rax = v7777;

    // 0x140f77781: mov r8, qword ptr [rbp - 0x128]
    r8 = v4947;

    // 0x140f77788: sub r8, rcx
    r8 = v7805;

    // 0x140f7778b: add r8, rsi
    r8 = v7807;

    // 0x140f7778e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7182;

    // 0x140f77792: imul r8, rcx
    r8 = t409;

    // 0x140f77796: add r8, rax
    r8 = v7825;

    // 0x140f77799: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2673;

    // 0x140f777b1: imul rax, r12
    rax = t410;

    // 0x140f777b5: add rax, qword ptr [rbp - 0xa8]
    rax = t411;

    // 0x140f777bc: add rax, rdx
    rax = t412;

    // 0x140f777bf: sub r15, rdx
    r15 = t413;

    // 0x140f777c2: imul r15, rcx
    r15 = t414;

    // 0x140f777c6: mov rdx, rcx
    rdx = v7823;

    // 0x140f777c9: add r15, rax
    r15 = t415;

    // 0x140f777cc: mov r12, rsi
    r12 = v7837;

    // 0x140f777e0: imul rax, qword ptr [rbp - 0xa0]
    rax = t416;

    // 0x140f777e8: imul rax, qword ptr [rbp - 0x88]
    rax = t417;

    // 0x140f777f0: add rax, qword ptr [rbp - 0x100]
    rax = t418;

    // 0x140f77808: imul rax, qword ptr [rbp - 0x160]
    rax = t419;

    // 0x140f77810: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3549;

    // 0x140f77817: imul rcx, rdi
    rcx = t420;

    // 0x140f7781b: add rcx, rax
    rcx = t421;

    // 0x140f7782f: imul rax, qword ptr [rbp - 0x150]
    rax = t422;

    // 0x140f77837: imul rdi, qword ptr [rbp - 0x140]
    rdi = t423;

    // 0x140f7783f: add rdi, rax
    rdi = t424;

    // 0x140f77849: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7195;

    // 0x140f77850: or rcx, qword ptr [rbp - 0x80]
    rcx = v7996;

    // 0x140f7785e: imul rax, rcx
    rax = t425;

    // 0x140f7786c: add rcx, rax
    rcx = t426;

    // 0x140f7786f: imul rcx, qword ptr [rbp - 0x148]
    rcx = t427;

    // 0x140f77888: add rax, qword ptr [rbp - 0x10]
    rax = t428;

    // 0x140f7788c: add rax, r14
    rax = t429;

    // 0x140f778a4: add rax, qword ptr [rbp - 0x18]
    rax = t430;

    // 0x140f778b9: imul rax, qword ptr [rbp - 0x40]
    rax = t431;

    // 0x140f778be: sub r13, r9
    r13 = t432;

    // 0x140f778cb: add rcx, r13
    rcx = t433;

    // 0x140f778ce: imul rcx, rdx
    rcx = t434;

    // 0x140f778d2: add rax, qword ptr [rbp - 0x48]
    rax = t435;

    // 0x140f778d6: add rax, rbx
    rax = t436;

    // 0x140f778d9: add rax, r10
    rax = t437;

    // 0x140f778dc: add rax, r11
    rax = t438;

    // 0x140f778df: add rax, r9
    rax = t439;

    // 0x140f778e2: add rax, rcx
    rax = t440;

    // 0x140f778ef: add rcx, rax
    rcx = t441;

    // 0x140f778f2: add rcx, qword ptr [rbp - 0x28]
    rcx = t442;

    // 0x140f778fd: pop rbp
    rbp = v2057;

    // 0x14039607d: mov rsp, r12
    rsp = v7894;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7132;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7321;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7353;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7614;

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
    rax = v7829;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7886;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7917;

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
    rbx = v7948;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7977;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8021;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039608d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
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
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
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
    *(uint8_t*)0x7fff001fee97 = t457;
    *(uint8_t*)0x7fff001fee96 = t458;
    *(uint8_t*)0x7fff001fee95 = t459;
    *(uint8_t*)0x7fff001fee94 = t460;
    *(uint8_t*)0x7fff001fee93 = t461;
    *(uint8_t*)0x7fff001fee92 = t462;
    *(uint8_t*)0x7fff001fee91 = t463;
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
    *(uint8_t*)0x7fff001feecf = t464;
    *(uint8_t*)0x7fff001feece = t465;
    *(uint8_t*)0x7fff001feecd = t466;
    *(uint8_t*)0x7fff001feecc = t467;
    *(uint8_t*)0x7fff001feecb = t468;
    *(uint8_t*)0x7fff001feeca = t469;
    *(uint8_t*)0x7fff001feec9 = t470;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t471;
    *(uint8_t*)0x7fff001fee26 = t472;
    *(uint8_t*)0x7fff001fee25 = t473;
    *(uint8_t*)0x7fff001fee24 = t474;
    *(uint8_t*)0x7fff001fee23 = t475;
    *(uint8_t*)0x7fff001fee22 = t476;
    *(uint8_t*)0x7fff001fee21 = t477;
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
    *(uint8_t*)0x7fff001fef2f = t478;
    *(uint8_t*)0x7fff001fef2e = t479;
    *(uint8_t*)0x7fff001fef2d = t480;
    *(uint8_t*)0x7fff001fef2c = t481;
    *(uint8_t*)0x7fff001fef2b = t482;
    *(uint8_t*)0x7fff001fef2a = t483;
    *(uint8_t*)0x7fff001fef29 = t484;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t485;
    *(uint8_t*)0x7fff001fef3e = t486;
    *(uint8_t*)0x7fff001fef3d = t487;
    *(uint8_t*)0x7fff001fef3c = t488;
    *(uint8_t*)0x7fff001fef3b = t489;
    *(uint8_t*)0x7fff001fef3a = t490;
    *(uint8_t*)0x7fff001fef39 = t491;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t492;
    *(uint8_t*)0x7fff001fef46 = t493;
    *(uint8_t*)0x7fff001fef45 = t494;
    *(uint8_t*)0x7fff001fef44 = t495;
    *(uint8_t*)0x7fff001fef43 = t496;
    *(uint8_t*)0x7fff001fef42 = t497;
    *(uint8_t*)0x7fff001fef41 = t498;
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
    *(uint8_t*)0x7fff001fef67 = t499;
    *(uint8_t*)0x7fff001fef66 = t500;
    *(uint8_t*)0x7fff001fef65 = t501;
    *(uint8_t*)0x7fff001fef64 = t502;
    *(uint8_t*)0x7fff001fef63 = t503;
    *(uint8_t*)0x7fff001fef62 = t504;
    *(uint8_t*)0x7fff001fef61 = t505;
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
    *(uint8_t*)0x7fff001fef97 = t506;
    *(uint8_t*)0x7fff001fef96 = t507;
    *(uint8_t*)0x7fff001fef95 = t508;
    *(uint8_t*)0x7fff001fef94 = t509;
    *(uint8_t*)0x7fff001fef93 = t510;
    *(uint8_t*)0x7fff001fef92 = t511;
    *(uint8_t*)0x7fff001fef91 = t512;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t513;
    *(uint8_t*)0x7fff001fef9e = t514;
    *(uint8_t*)0x7fff001fef9d = t515;
    *(uint8_t*)0x7fff001fef9c = t516;
    *(uint8_t*)0x7fff001fef9b = t517;
    *(uint8_t*)0x7fff001fef9a = t518;
    *(uint8_t*)0x7fff001fef99 = t519;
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
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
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

    // 0x14047c6c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14253930b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14253931c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f767f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t499;
    *(uint8_t*)0x7fff001fee36 = t500;
    *(uint8_t*)0x7fff001fee35 = t501;
    *(uint8_t*)0x7fff001fee34 = t502;
    *(uint8_t*)0x7fff001fee33 = t503;
    *(uint8_t*)0x7fff001fee32 = t504;
    *(uint8_t*)0x7fff001fee31 = t505;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f7680d: lea r8d, [rax + 0x20]
    *(bytes<0>*)<sym> = t527;

    // 0x140f76811: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t528;
    *(uint8_t*)0x7fff001fedfe = t529;
    *(uint8_t*)0x7fff001fedfd = t530;
    *(uint8_t*)0x7fff001fedfc = t531;
    *(uint8_t*)0x7fff001fedfb = t532;
    *(uint8_t*)0x7fff001fedfa = t533;
    *(uint8_t*)0x7fff001fedf9 = t534;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140f7681a: and r8d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x140f76827: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t536;
    *(uint8_t*)0x7fff001fedbe = t537;
    *(uint8_t*)0x7fff001fedbd = t538;
    *(uint8_t*)0x7fff001fedbc = t539;
    *(uint8_t*)0x7fff001fedbb = t540;
    *(uint8_t*)0x7fff001fedba = t541;
    *(uint8_t*)0x7fff001fedb9 = t542;
    *(uint64_t*)0x7fff001fedb8 = v2824;

    // 0x140f7682d: cmp r8d, 0x20
    *(bytes<0>*)<sym> = t543;

    // 0x140f76834: add ecx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x140f76844: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t545;
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2d = t547;
    *(uint8_t*)0x7fff001fee2c = t548;
    *(uint8_t*)0x7fff001fee2b = t549;
    *(uint8_t*)0x7fff001fee2a = t550;
    *(uint8_t*)0x7fff001fee29 = t551;
    *(uint64_t*)0x7fff001fee28 = v2884;

    // 0x140f76848: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t552;

    // 0x140f76856: movzx eax, al
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x140f7686d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t555;
    *(uint8_t*)0x7fff001fedc6 = t556;
    *(uint8_t*)0x7fff001fedc5 = t557;
    *(uint8_t*)0x7fff001fedc4 = t558;
    *(uint8_t*)0x7fff001fedc3 = t559;
    *(uint8_t*)0x7fff001fedc2 = t560;
    *(uint8_t*)0x7fff001fedc1 = t561;
    *(uint64_t*)0x7fff001fedc0 = v2946;

    // 0x140f7687d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x140f76881: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x19a69336d69b833e;

    // 0x140f76887: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2992;

    // 0x140f76897: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x69a44e6718238256;

    // 0x140f7689d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3022;

    // 0x140f768ab: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x69a44e6718238255;

    // 0x140f768b6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3047;

    // 0x140f768c3: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3062;

    // 0x140f768d5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t562;
    *(uint8_t*)0x7fff001fedce = t563;
    *(uint8_t*)0x7fff001fedcd = t564;
    *(uint8_t*)0x7fff001fedcc = t565;
    *(uint8_t*)0x7fff001fedcb = t566;
    *(uint8_t*)0x7fff001fedca = t567;
    *(uint8_t*)0x7fff001fedc9 = t568;
    *(uint64_t*)0x7fff001fedc8 = v3090;

    // 0x140f768d9: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140f768e5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t569;
    *(uint8_t*)0x7fff001fecfe = t570;
    *(uint8_t*)0x7fff001fecfd = t571;
    *(uint8_t*)0x7fff001fecfc = t572;
    *(uint8_t*)0x7fff001fecfb = t573;
    *(uint8_t*)0x7fff001fecfa = t574;
    *(uint8_t*)0x7fff001fecf9 = t575;
    *(uint64_t*)0x7fff001fecf8 = v3116;

    // 0x140f768fa: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t576;
    *(uint8_t*)0x7fff001feda6 = t577;
    *(uint8_t*)0x7fff001feda5 = t578;
    *(uint8_t*)0x7fff001feda4 = t579;
    *(uint8_t*)0x7fff001feda3 = t580;
    *(uint8_t*)0x7fff001feda2 = t581;
    *(uint8_t*)0x7fff001feda1 = t582;
    *(uint64_t*)0x7fff001feda0 = v3131;

    // 0x140f76909: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t583;
    *(uint8_t*)0x7fff001fedb6 = t584;
    *(uint8_t*)0x7fff001fedb5 = t585;
    *(uint8_t*)0x7fff001fedb4 = t586;
    *(uint8_t*)0x7fff001fedb3 = t587;
    *(uint8_t*)0x7fff001fedb2 = t588;
    *(uint8_t*)0x7fff001fedb1 = t589;
    *(uint64_t*)0x7fff001fedb0 = v3148;

    // 0x140f7691b: mov eax, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140f7691d: and eax, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x140f76920: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t592;
    *(uint8_t*)0x7fff001fedea = t593;
    *(uint8_t*)0x7fff001fede9 = t594;
    *(uint32_t*)0x7fff001fede8 = v3174;

    // 0x140f76928: mov eax, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140f7692a: and eax, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x140f7692c: add eax, eax
    *(bytes<0>*)<sym> = t596;

    // 0x140f7692e: lea edx, [rbx + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x140f76931: and edx, r12d
    *(bytes<0>*)<sym> = t598;

    // 0x140f76934: neg eax
    *(bytes<0>*)<sym> = t599;

    // 0x140f76936: lea r10d, [rbx + rax]
    *(bytes<0>*)<sym> = t600;

    // 0x140f7693a: add r10d, 0x127401db
    *(bytes<0>*)<sym> = t601;

    // 0x140f76941: and r10d, r12d
    *(bytes<0>*)<sym> = t602;

    // 0x140f7694b: mov eax, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x140f7694e: and eax, r12d
    *(bytes<0>*)<sym> = t604;

    // 0x140f76951: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t605;
    *(uint8_t*)0x7fff001fee12 = t606;
    *(uint8_t*)0x7fff001fee11 = t607;
    *(uint32_t*)0x7fff001fee10 = v3263;

    // 0x140f7695b: mov esi, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x140f7695e: and esi, 0xd2cccac
    *(bytes<0>*)<sym> = t609;

    // 0x140f76966: cmp edx, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x140f7696d: cmp r10d, edx
    *(bytes<0>*)<sym> = t611;

    // 0x140f76973: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t612;

    // 0x140f7697d: lea r14d, [r8 + r11]
    *(bytes<0>*)<sym> = t613;

    // 0x140f76984: sub r14d, esi
    *(bytes<0>*)<sym> = t614;

    // 0x140f76987: sub r14d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x140f76994: and edx, r12d
    *(bytes<0>*)<sym> = t616;

    // 0x140f76997: and edi, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x140f769a8: cmp edx, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x140f769af: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t619;

    // 0x140f769c0: or esi, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x140f769c9: cmp edi, edx
    *(bytes<0>*)<sym> = t621;

    // 0x140f769dc: movzx ecx, al
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x140f769f3: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t624;
    *(uint8_t*)0x7fff001fecd6 = t625;
    *(uint8_t*)0x7fff001fecd5 = t626;
    *(uint8_t*)0x7fff001fecd4 = t627;
    *(uint8_t*)0x7fff001fecd3 = t628;
    *(uint8_t*)0x7fff001fecd2 = t629;
    *(uint8_t*)0x7fff001fecd1 = t630;
    *(uint64_t*)0x7fff001fecd0 = v3523;

    // 0x140f76a16: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t631;
    *(uint8_t*)0x7fff001fecde = t632;
    *(uint8_t*)0x7fff001fecdd = t633;
    *(uint8_t*)0x7fff001fecdc = t634;
    *(uint8_t*)0x7fff001fecdb = t635;
    *(uint8_t*)0x7fff001fecda = t636;
    *(uint8_t*)0x7fff001fecd9 = t637;
    *(uint64_t*)0x7fff001fecd8 = v3549;

    // 0x140f76a22: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t638;
    *(uint8_t*)0x7fff001fee1e = t639;
    *(uint8_t*)0x7fff001fee1d = t640;
    *(uint8_t*)0x7fff001fee1c = t641;
    *(uint8_t*)0x7fff001fee1b = t642;
    *(uint8_t*)0x7fff001fee1a = t643;
    *(uint8_t*)0x7fff001fee19 = t644;
    *(uint64_t*)0x7fff001fee18 = v3167;

    // 0x140f76a26: mov ecx, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140f76a28: and ecx, edx
    *(bytes<0>*)<sym> = t645;

    // 0x140f76a2a: add ecx, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x140f76a2c: add edx, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x140f76a2e: and edx, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x140f76a31: neg ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140f76a33: lea edi, [rbx + rcx]
    *(bytes<0>*)<sym> = t650;

    // 0x140f76a36: add edi, 0xd45e338
    *(bytes<0>*)<sym> = t651;

    // 0x140f76a3c: and edi, r12d
    *(bytes<0>*)<sym> = t652;

    // 0x140f76a3f: and r15d, 0x3c848d8e
    *(bytes<0>*)<sym> = t653;

    // 0x140f76a48: cmp edi, edx
    *(bytes<0>*)<sym> = t654;

    // 0x140f76a4d: cmp edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t655;

    // 0x140f76a50: adc r9d, 0x3e4246c7
    *(bytes<0>*)<sym> = t656;

    // 0x140f76a5a: sub edx, r15d
    *(bytes<0>*)<sym> = t657;

    // 0x140f76a5d: sub edx, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x140f76a68: and esi, r12d
    *(bytes<0>*)<sym> = t659;

    // 0x140f76a6b: and r9d, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x140f76a72: or r15d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x140f76a75: neg r15d
    *(bytes<0>*)<sym> = t662;

    // 0x140f76a78: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t663;

    // 0x140f76a84: cmp esi, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x140f76a8f: cmp r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t665;

    // 0x140f76aa1: movzx eax, r13b
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x140f76aac: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t668;
    *(uint8_t*)0x7fff001fece6 = t669;
    *(uint8_t*)0x7fff001fece5 = t670;
    *(uint8_t*)0x7fff001fece4 = t671;
    *(uint8_t*)0x7fff001fece3 = t672;
    *(uint8_t*)0x7fff001fece2 = t673;
    *(uint8_t*)0x7fff001fece1 = t674;
    *(uint64_t*)0x7fff001fece0 = v3856;

    // 0x140f76ac8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t675;
    *(uint8_t*)0x7fff001fecf6 = t676;
    *(uint8_t*)0x7fff001fecf5 = t677;
    *(uint8_t*)0x7fff001fecf4 = t678;
    *(uint8_t*)0x7fff001fecf3 = t679;
    *(uint8_t*)0x7fff001fecf2 = t680;
    *(uint8_t*)0x7fff001fecf1 = t681;
    *(uint64_t*)0x7fff001fecf0 = v3880;

    // 0x140f76ad2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x84;
    *(uint8_t*)0x7fff001fee16 = 0x4b;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x22;
    *(uint8_t*)0x7fff001fee13 = 0x22;
    *(uint8_t*)0x7fff001fee12 = 0xc4;
    *(uint8_t*)0x7fff001fee11 = 0x9b;
    *(uint64_t*)0x7fff001fee10 = v3899;

    // 0x140f76ae8: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v3916;

    // 0x140f76b01: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t682;
    *(uint8_t*)0x7fff001fed96 = t683;
    *(uint8_t*)0x7fff001fed95 = t684;
    *(uint8_t*)0x7fff001fed94 = t685;
    *(uint8_t*)0x7fff001fed93 = t686;
    *(uint8_t*)0x7fff001fed92 = t687;
    *(uint8_t*)0x7fff001fed91 = t688;
    *(uint64_t*)0x7fff001fed90 = v3933;

    // 0x140f76b0f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t689;
    *(uint8_t*)0x7fff001fecee = t690;
    *(uint8_t*)0x7fff001feced = t691;
    *(uint8_t*)0x7fff001fecec = t692;
    *(uint8_t*)0x7fff001feceb = t693;
    *(uint8_t*)0x7fff001fecea = t694;
    *(uint8_t*)0x7fff001fece9 = t695;
    *(uint64_t*)0x7fff001fece8 = v3946;

    // 0x140f76b27: lea ecx, [rax + 0x28]
    *(bytes<0>*)<sym> = t696;

    // 0x140f76b2f: and ecx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x140f76b33: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t698;

    // 0x140f76b40: add esi, eax
    *(bytes<0>*)<sym> = t699;

    // 0x140f76b4c: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t700;

    // 0x140f76b67: movzx eax, al
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x140f76be1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4204;

    // 0x140f76c26: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4291;

    // 0x140f76c6d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f76c73: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4395;

    // 0x140f76c88: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t703;
    *(uint8_t*)0x7fff001fedd6 = t704;
    *(uint8_t*)0x7fff001fedd5 = t705;
    *(uint8_t*)0x7fff001fedd4 = t706;
    *(uint8_t*)0x7fff001fedd3 = t707;
    *(uint8_t*)0x7fff001fedd2 = t708;
    *(uint8_t*)0x7fff001fedd1 = t709;
    *(uint64_t*)0x7fff001fedd0 = v4077;

    // 0x140f76c93: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t710;
    *(uint8_t*)0x7fff001fedde = t711;
    *(uint8_t*)0x7fff001feddd = t712;
    *(uint8_t*)0x7fff001feddc = t713;
    *(uint8_t*)0x7fff001feddb = t714;
    *(uint8_t*)0x7fff001fedda = t715;
    *(uint8_t*)0x7fff001fedd9 = t716;
    *(uint64_t*)0x7fff001fedd8 = v4440;

    // 0x140f76c9a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4412;

    // 0x140f76cb3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t717;
    *(uint8_t*)0x7fff001fede6 = t718;
    *(uint8_t*)0x7fff001fede5 = t719;
    *(uint8_t*)0x7fff001fede4 = t720;
    *(uint8_t*)0x7fff001fede3 = t721;
    *(uint8_t*)0x7fff001fede2 = t722;
    *(uint8_t*)0x7fff001fede1 = t723;
    *(uint64_t*)0x7fff001fede0 = v4488;

    // 0x140f76d18: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xec;
    *(uint64_t*)0x7fff001fed18 = v4609;

    // 0x140f76d32: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3929;

    // 0x140f76d4a: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3912;

    // 0x140f76d64: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3;
    *(uint64_t*)0x7fff001fed20 = v4708;

    // 0x140f76daf: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t724;
    *(uint8_t*)0x7fff001fed8e = t725;
    *(uint8_t*)0x7fff001fed8d = t726;
    *(uint8_t*)0x7fff001fed8c = t727;
    *(uint8_t*)0x7fff001fed8b = t728;
    *(uint8_t*)0x7fff001fed8a = t729;
    *(uint8_t*)0x7fff001fed89 = t730;
    *(uint64_t*)0x7fff001fed88 = v3931;

    // 0x140f76def: cmp rdx, r9
    *(bytes<0>*)<sym> = v4886;

    // 0x140f76df2: adc esi, r10d
    *(bytes<0>*)<sym> = t731;

    // 0x140f76df8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f76e04: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t732;
    *(uint8_t*)0x7fff001fed0e = t733;
    *(uint8_t*)0x7fff001fed0d = t734;
    *(uint8_t*)0x7fff001fed0c = t735;
    *(uint8_t*)0x7fff001fed0b = t736;
    *(uint8_t*)0x7fff001fed0a = t737;
    *(uint8_t*)0x7fff001fed09 = t738;
    *(uint64_t*)0x7fff001fed08 = v4947;

    // 0x140f76e35: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t739;
    *(uint8_t*)0x7fff001fed46 = t740;
    *(uint8_t*)0x7fff001fed45 = t741;
    *(uint8_t*)0x7fff001fed44 = t742;
    *(uint8_t*)0x7fff001fed43 = t743;
    *(uint8_t*)0x7fff001fed42 = t744;
    *(uint8_t*)0x7fff001fed41 = t745;
    *(uint64_t*)0x7fff001fed40 = v5007;

    // 0x140f76f61: cmp r10, rax
    *(bytes<0>*)<sym> = t746;

    // 0x140f76f6c: and eax, edx
    *(bytes<0>*)<sym> = t747;

    // 0x140f76f71: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t748;
    *(uint8_t*)0x7fff001fedf6 = t749;
    *(uint8_t*)0x7fff001fedf5 = t750;
    *(uint8_t*)0x7fff001fedf4 = t751;
    *(uint8_t*)0x7fff001fedf3 = t752;
    *(uint8_t*)0x7fff001fedf2 = t753;
    *(uint8_t*)0x7fff001fedf1 = t754;
    *(uint64_t*)0x7fff001fedf0 = v5370;

    // 0x140f76f75: movzx eax, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t755;

    // 0x140f77064: cmp r11, rcx
    *(bytes<0>*)<sym> = t756;

    // 0x140f7708d: and esi, edx
    *(bytes<0>*)<sym> = t757;

    // 0x140f7708f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t758;
    *(uint8_t*)0x7fff001fedfe = t759;
    *(uint8_t*)0x7fff001fedfd = t760;
    *(uint8_t*)0x7fff001fedfc = t761;
    *(uint8_t*)0x7fff001fedfb = t762;
    *(uint8_t*)0x7fff001fedfa = t763;
    *(uint8_t*)0x7fff001fedf9 = t764;
    *(uint64_t*)0x7fff001fedf8 = v5714;

    // 0x140f7709d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t765;
    *(uint8_t*)0x7fff001fed2e = t766;
    *(uint8_t*)0x7fff001fed2d = t767;
    *(uint8_t*)0x7fff001fed2c = t768;
    *(uint8_t*)0x7fff001fed2b = t769;
    *(uint8_t*)0x7fff001fed2a = t770;
    *(uint8_t*)0x7fff001fed29 = t771;
    *(uint64_t*)0x7fff001fed28 = v5743;

    // 0x140f77134: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5907;

    // 0x140f77161: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t772;
    *(uint8_t*)0x7fff001fed4e = t773;
    *(uint8_t*)0x7fff001fed4d = t774;
    *(uint8_t*)0x7fff001fed4c = t775;
    *(uint8_t*)0x7fff001fed4b = t776;
    *(uint8_t*)0x7fff001fed4a = t777;
    *(uint8_t*)0x7fff001fed49 = t778;
    *(uint64_t*)0x7fff001fed48 = v5957;

    // 0x140f77197: and eax, esi
    *(bytes<0>*)<sym> = t779;

    // 0x140f771ac: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t780;
    *(uint8_t*)0x7fff001fed56 = t781;
    *(uint8_t*)0x7fff001fed55 = t782;
    *(uint8_t*)0x7fff001fed54 = t783;
    *(uint8_t*)0x7fff001fed53 = t784;
    *(uint8_t*)0x7fff001fed52 = t785;
    *(uint8_t*)0x7fff001fed51 = t786;
    *(uint64_t*)0x7fff001fed50 = v6052;

    // 0x140f771c4: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t787;
    *(uint8_t*)0x7fff001fed36 = t788;
    *(uint8_t*)0x7fff001fed35 = t789;
    *(uint8_t*)0x7fff001fed34 = t790;
    *(uint8_t*)0x7fff001fed33 = t791;
    *(uint8_t*)0x7fff001fed32 = t792;
    *(uint8_t*)0x7fff001fed31 = t793;
    *(uint64_t*)0x7fff001fed30 = v5795;

    // 0x140f771fa: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t794;
    *(uint8_t*)0x7fff001fed5e = t795;
    *(uint8_t*)0x7fff001fed5d = t796;
    *(uint8_t*)0x7fff001fed5c = t797;
    *(uint8_t*)0x7fff001fed5b = t798;
    *(uint8_t*)0x7fff001fed5a = t799;
    *(uint8_t*)0x7fff001fed59 = t800;
    *(uint64_t*)0x7fff001fed58 = v6143;

    // 0x140f77209: and ecx, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x140f7720c: and ecx, eax
    *(bytes<0>*)<sym> = t802;

    // 0x140f77211: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t803;
    *(uint8_t*)0x7fff001fed66 = t804;
    *(uint8_t*)0x7fff001fed65 = t805;
    *(uint8_t*)0x7fff001fed64 = t806;
    *(uint8_t*)0x7fff001fed63 = t807;
    *(uint8_t*)0x7fff001fed62 = t808;
    *(uint8_t*)0x7fff001fed61 = t809;
    *(uint64_t*)0x7fff001fed60 = v6174;

    // 0x140f77260: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6280;

    // 0x140f77290: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x91;
    *(uint8_t*)0x7fff001fee06 = 0x27;
    *(uint8_t*)0x7fff001fee05 = 0x34;
    *(uint8_t*)0x7fff001fee04 = 0xfc;
    *(uint8_t*)0x7fff001fee03 = 0x9d;
    *(uint8_t*)0x7fff001fee02 = 0x51;
    *(uint8_t*)0x7fff001fee01 = 0x20;
    *(uint64_t*)0x7fff001fee00 = v6347;

    // 0x140f7729e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t810;
    *(uint8_t*)0x7fff001fed86 = t811;
    *(uint8_t*)0x7fff001fed85 = t812;
    *(uint8_t*)0x7fff001fed84 = t813;
    *(uint8_t*)0x7fff001fed83 = t814;
    *(uint8_t*)0x7fff001fed82 = t815;
    *(uint8_t*)0x7fff001fed81 = t816;
    *(uint64_t*)0x7fff001fed80 = v5939;

    // 0x140f772ab: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t817;
    *(uint8_t*)0x7fff001fed76 = t818;
    *(uint8_t*)0x7fff001fed75 = t819;
    *(uint8_t*)0x7fff001fed74 = t820;
    *(uint8_t*)0x7fff001fed73 = t821;
    *(uint8_t*)0x7fff001fed72 = t822;
    *(uint8_t*)0x7fff001fed71 = t823;
    *(uint64_t*)0x7fff001fed70 = v6365;

    // 0x140f772c3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t824;
    *(uint8_t*)0x7fff001fed7e = t825;
    *(uint8_t*)0x7fff001fed7d = t826;
    *(uint8_t*)0x7fff001fed7c = t827;
    *(uint8_t*)0x7fff001fed7b = t828;
    *(uint8_t*)0x7fff001fed7a = t829;
    *(uint8_t*)0x7fff001fed79 = t830;
    *(uint64_t*)0x7fff001fed78 = v6427;

    // 0x140f772ce: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t831;
    *(uint8_t*)0x7fff001fed6e = t832;
    *(uint8_t*)0x7fff001fed6d = t833;
    *(uint8_t*)0x7fff001fed6c = t834;
    *(uint8_t*)0x7fff001fed6b = t835;
    *(uint8_t*)0x7fff001fed6a = t836;
    *(uint8_t*)0x7fff001fed69 = t837;
    *(uint64_t*)0x7fff001fed68 = v6442;

    // 0x140f77403: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6792;

    // 0x140f77442: mov qword ptr [rbx + rcx], r11
    *(uint8_t*)0x7fff001ff00f = t838;
    *(uint8_t*)0x7fff001ff00e = t839;
    *(uint8_t*)0x7fff001ff00d = t840;
    *(uint8_t*)0x7fff001ff00c = t841;
    *(uint8_t*)0x7fff001ff00b = t842;
    *(uint8_t*)0x7fff001ff00a = t843;
    *(uint8_t*)0x7fff001ff009 = t844;
    *(uint64_t*)0x7fff001ff008 = v6849;

    // 0x140f77446: and r10d, edi
    *(bytes<0>*)<sym> = t845;

    // 0x140f774a6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t846;
    *(uint8_t*)0x7fff001fee0e = t847;
    *(uint8_t*)0x7fff001fee0d = t848;
    *(uint8_t*)0x7fff001fee0c = t849;
    *(uint8_t*)0x7fff001fee0b = t850;
    *(uint8_t*)0x7fff001fee0a = t851;
    *(uint8_t*)0x7fff001fee09 = t852;
    *(uint64_t*)0x7fff001fee08 = v6986;

    // 0x140f774cb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t853;
    *(uint8_t*)0x7fff001fedde = t854;
    *(uint8_t*)0x7fff001feddd = t855;
    *(uint8_t*)0x7fff001feddc = t856;
    *(uint8_t*)0x7fff001feddb = t857;
    *(uint8_t*)0x7fff001fedda = t858;
    *(uint8_t*)0x7fff001fedd9 = t859;
    *(uint64_t*)0x7fff001fedd8 = v7031;

    // 0x140f77541: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t860;
    *(uint8_t*)0x7fff001fee46 = t861;
    *(uint8_t*)0x7fff001fee45 = t862;
    *(uint8_t*)0x7fff001fee44 = t863;
    *(uint8_t*)0x7fff001fee43 = t864;
    *(uint8_t*)0x7fff001fee42 = t865;
    *(uint8_t*)0x7fff001fee41 = t866;
    *(uint64_t*)0x7fff001fee40 = v6994;

    // 0x140f77545: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t867;
    *(uint8_t*)0x7fff001fee4e = t868;
    *(uint8_t*)0x7fff001fee4d = t869;
    *(uint8_t*)0x7fff001fee4c = t870;
    *(uint8_t*)0x7fff001fee4b = t871;
    *(uint8_t*)0x7fff001fee4a = t872;
    *(uint8_t*)0x7fff001fee49 = t873;
    *(uint64_t*)0x7fff001fee48 = v7132;

    // 0x140f7755d: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t874;
    *(uint8_t*)0x7fff001feda6 = t875;
    *(uint8_t*)0x7fff001feda5 = t876;
    *(uint8_t*)0x7fff001feda4 = t877;
    *(uint8_t*)0x7fff001feda3 = t878;
    *(uint8_t*)0x7fff001feda2 = t879;
    *(uint8_t*)0x7fff001feda1 = t880;
    *(uint64_t*)0x7fff001feda0 = v7195;

    // 0x140f77575: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7226;

    // 0x140f77584: movzx eax, dl
    *(bytes<0>*)<sym> = t881;
    *(bytes<0>*)<sym> = t882;

    // 0x140f775a1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t883;
    *(uint8_t*)0x7fff001fedae = t884;
    *(uint8_t*)0x7fff001fedad = t885;
    *(uint8_t*)0x7fff001fedac = t886;
    *(uint8_t*)0x7fff001fedab = t887;
    *(uint8_t*)0x7fff001fedaa = t888;
    *(uint8_t*)0x7fff001feda9 = t889;
    *(uint64_t*)0x7fff001feda8 = v7285;

    // 0x140f775bd: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t890;
    *(uint8_t*)0x7fff001fee8e = t891;
    *(uint8_t*)0x7fff001fee8d = t892;
    *(uint8_t*)0x7fff001fee8c = t893;
    *(uint8_t*)0x7fff001fee8b = t894;
    *(uint8_t*)0x7fff001fee8a = t895;
    *(uint8_t*)0x7fff001fee89 = t896;
    *(uint64_t*)0x7fff001fee88 = v7321;

    // 0x140f775da: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t897;
    *(uint8_t*)0x7fff001fee96 = t898;
    *(uint8_t*)0x7fff001fee95 = t899;
    *(uint8_t*)0x7fff001fee94 = t900;
    *(uint8_t*)0x7fff001fee93 = t901;
    *(uint8_t*)0x7fff001fee92 = t902;
    *(uint8_t*)0x7fff001fee91 = t903;
    *(uint64_t*)0x7fff001fee90 = v7353;

    // 0x140f77625: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t904;
    *(uint8_t*)0x7fff001fede6 = t905;
    *(uint8_t*)0x7fff001fede5 = t906;
    *(uint8_t*)0x7fff001fede4 = t907;
    *(uint8_t*)0x7fff001fede3 = t908;
    *(uint8_t*)0x7fff001fede2 = t909;
    *(uint8_t*)0x7fff001fede1 = t910;
    *(uint64_t*)0x7fff001fede0 = v7182;

    // 0x140f77644: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t911;
    *(uint8_t*)0x7fff001fee26 = t912;
    *(uint8_t*)0x7fff001fee25 = t913;
    *(uint8_t*)0x7fff001fee24 = t914;
    *(uint8_t*)0x7fff001fee23 = t915;
    *(uint8_t*)0x7fff001fee22 = t916;
    *(uint8_t*)0x7fff001fee21 = t917;
    *(uint64_t*)0x7fff001fee20 = v7462;

    // 0x140f7765a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t918;
    *(uint8_t*)0x7fff001fee1e = t919;
    *(uint8_t*)0x7fff001fee1d = t920;
    *(uint8_t*)0x7fff001fee1c = t921;
    *(uint8_t*)0x7fff001fee1b = t922;
    *(uint8_t*)0x7fff001fee1a = t923;
    *(uint8_t*)0x7fff001fee19 = t924;
    *(uint64_t*)0x7fff001fee18 = v7483;

    // 0x140f776bc: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t925;
    *(uint8_t*)0x7fff001feece = t926;
    *(uint8_t*)0x7fff001feecd = t927;
    *(uint8_t*)0x7fff001feecc = t928;
    *(uint8_t*)0x7fff001feecb = t929;
    *(uint8_t*)0x7fff001feeca = t930;
    *(uint8_t*)0x7fff001feec9 = t931;
    *(uint64_t*)0x7fff001feec8 = v7614;

    // 0x140f777a0: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t932;
    *(uint8_t*)0x7fff001fef36 = t933;
    *(uint8_t*)0x7fff001fef35 = t934;
    *(uint8_t*)0x7fff001fef34 = t935;
    *(uint8_t*)0x7fff001fef33 = t936;
    *(uint8_t*)0x7fff001fef32 = t937;
    *(uint8_t*)0x7fff001fef31 = t938;
    *(uint64_t*)0x7fff001fef30 = v7829;

    // 0x140f777cf: mov qword ptr [rsi + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t939;
    *(uint8_t*)0x7fff001fef3e = t940;
    *(uint8_t*)0x7fff001fef3d = t941;
    *(uint8_t*)0x7fff001fef3c = t942;
    *(uint8_t*)0x7fff001fef3b = t943;
    *(uint8_t*)0x7fff001fef3a = t944;
    *(uint8_t*)0x7fff001fef39 = t945;
    *(uint64_t*)0x7fff001fef38 = v7886;

    // 0x140f777f7: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t946;
    *(uint8_t*)0x7fff001fef46 = t947;
    *(uint8_t*)0x7fff001fef45 = t948;
    *(uint8_t*)0x7fff001fef44 = t949;
    *(uint8_t*)0x7fff001fef43 = t950;
    *(uint8_t*)0x7fff001fef42 = t951;
    *(uint8_t*)0x7fff001fef41 = t952;
    *(uint64_t*)0x7fff001fef40 = v7917;

    // 0x140f7781e: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t953;
    *(uint8_t*)0x7fff001fef96 = t954;
    *(uint8_t*)0x7fff001fef95 = t955;
    *(uint8_t*)0x7fff001fef94 = t956;
    *(uint8_t*)0x7fff001fef93 = t957;
    *(uint8_t*)0x7fff001fef92 = t958;
    *(uint8_t*)0x7fff001fef91 = t959;
    *(uint64_t*)0x7fff001fef90 = v7948;

    // 0x140f77842: mov qword ptr [rsi + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t960;
    *(uint8_t*)0x7fff001fef9e = t961;
    *(uint8_t*)0x7fff001fef9d = t962;
    *(uint8_t*)0x7fff001fef9c = t963;
    *(uint8_t*)0x7fff001fef9b = t964;
    *(uint8_t*)0x7fff001fef9a = t965;
    *(uint8_t*)0x7fff001fef99 = t966;
    *(uint64_t*)0x7fff001fef98 = v7977;

    // 0x140f77877: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t967;
    *(uint8_t*)0x7fff001fefb6 = t968;
    *(uint8_t*)0x7fff001fefb5 = t969;
    *(uint8_t*)0x7fff001fefb4 = t970;
    *(uint8_t*)0x7fff001fefb3 = t971;
    *(uint8_t*)0x7fff001fefb2 = t972;
    *(uint8_t*)0x7fff001fefb1 = t973;
    *(uint64_t*)0x7fff001fefb0 = v8021;

    // 0x140f7788f: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t974;
    *(uint8_t*)0x7fff001fefde = t975;
    *(uint8_t*)0x7fff001fefdd = t976;
    *(uint8_t*)0x7fff001fefdc = t977;
    *(uint8_t*)0x7fff001fefdb = t978;
    *(uint8_t*)0x7fff001fefda = t979;
    *(uint8_t*)0x7fff001fefd9 = t980;
    *(uint64_t*)0x7fff001fefd8 = v8046;

    // 0x140f778a8: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t981;
    *(uint8_t*)0x7fff001fefe6 = t982;
    *(uint8_t*)0x7fff001fefe5 = t983;
    *(uint8_t*)0x7fff001fefe4 = t984;
    *(uint8_t*)0x7fff001fefe3 = t985;
    *(uint8_t*)0x7fff001fefe2 = t986;
    *(uint8_t*)0x7fff001fefe1 = t987;
    *(uint64_t*)0x7fff001fefe0 = v8075;

    // 0x140396080: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x140396085;

    // 0x14039608d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x140396091;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;
```
