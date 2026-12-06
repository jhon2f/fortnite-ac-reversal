# Devirtualized pseudocode — chain driver_1403b1ea6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1ea6` |
| seed | `0x77dbc8ffffbc8e36` |
| insns_emulated | `4000` |
| expected_insns | `1609` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1544 |
| raw mem_writes | 6138 |
| stmts after lifting | 3178 |
| constant-only writes before fold | 1341 |
| constant-only writes after fold  | 1341 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 869 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257fc
```

## CSE common sub-expressions

```
    t1 = (v3018 * v2928)
    t2 = (v3026 ^ v3024)
    t3 = (v3030 * v3024)
    t4 = (v3041 >> 0x3c)
    t5 = (v3063 >> 0x20)
    t6 = (v3065 >> (zext<64>(extract<7:0>(v3043)) & 0x3f))
    t7 = (v3072 ^ v3037)
    t8 = (v3088 ^ v3086)
    t9 = (v3090 * v3086)
   t10 = (v3101 >> 0x3c)
   t11 = (v3110 >> 0x20)
   t12 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t13 = (v3079 * v3024)
   t14 = (v3119 ^ v3097)
   t15 = (v3130 * v3086)
   t16 = (v3137 ^ v3126)
   t17 = (v3150 ^ v3148)
   t18 = (v3163 * v3148)
   t19 = (v3174 >> 0x3c)
   t20 = (v3183 >> 0x20)
   t21 = (v3185 >> (zext<64>(extract<7:0>(v3176)) & 0x3f))
   t22 = (v3199 ^ v3141)
   t23 = (v3192 ^ v3170)
   t24 = (v3219 * v3148)
   t25 = (v3226 ^ v3126)
   t26 = (v3237 ^ v3230)
   t27 = (v3259 ^ v3257)
   t28 = (v3261 * v3257)
   t29 = (v3272 >> 0x3c)
   t30 = (v3281 >> 0x20)
   t31 = (v3283 >> (zext<64>(extract<7:0>(v3274)) & 0x3f))
   t32 = (v3290 ^ v3268)
   t33 = (v3297 * v3257)
   t34 = (v3304 ^ v3126)
   t35 = (v3315 ^ v3308)
   t36 = concat(0x0, ((v3329 == 1) ? 0x1 : 0x0))
   t37 = (v3348 ^ v3346)
   t38 = (v3350 * v3346)
   t39 = (v3361 >> 0x3c)
   t40 = (v3370 >> 0x20)
   t41 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t42 = (v3379 ^ v3357)
   t43 = (v3395 ^ v3393)
   t44 = (v3397 * v3393)
   t45 = (v3408 >> 0x3c)
   t46 = (v3417 >> 0x20)
   t47 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t48 = (v3386 * v3346)
   t49 = (v3426 ^ v3404)
   t50 = (v3437 * v3393)
   t51 = (v3433 ^ v3444)
   t52 = (v3457 ^ v3455)
   t53 = (v3459 * v3455)
   t54 = (v3470 >> 0x3c)
   t55 = (v3479 >> 0x20)
   t56 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t57 = (v3495 ^ v3448)
   t58 = (v3488 ^ v3466)
   t59 = (v3504 * v3455)
   t60 = (v3511 ^ v3444)
   t61 = (v3533 ^ v3515)
   t62 = (v3535 | v3497)
   t63 = (v3551 ^ v3549)
   t64 = (v3553 * v3549)
   t65 = (v3564 >> 0x3c)
   t66 = (v3573 >> 0x20)
   t67 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
   t68 = (v3582 ^ v3560)
   t69 = (v3589 * v3549)
   t70 = (v3596 ^ v3444)
   t71 = (v3607 ^ v3600)
   t72 = (v3609 | v3542)
   t73 = concat(0x0, ((v3641 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v3647)
   t75 = (v3687 ^ v3685)
   t76 = (v3689 * v3685)
   t77 = (v3700 >> 0x3c)
   t78 = (v3709 >> 0x20)
   t79 = (v3711 >> (zext<64>(extract<7:0>(v3702)) & 0x3f))
   t80 = (v3718 ^ v3696)
   t81 = (v3725 * v3685)
   t82 = (v3738 ^ v3736)
   t83 = (v3740 * v3736)
   t84 = (v3751 >> 0x3c)
   t85 = (v3760 >> 0x20)
   t86 = (v3762 >> (zext<64>(extract<7:0>(v3753)) & 0x3f))
   t87 = (v3769 ^ v3747)
   t88 = (v3776 * v3736)
   t89 = (v3732 ^ v3783)
   t90 = (v3796 ^ v3794)
   t91 = (v3798 * v3794)
   t92 = (v3809 >> 0x3c)
   t93 = (v3818 >> 0x20)
   t94 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t95 = (v3834 ^ v3787)
   t96 = (v3827 ^ v3805)
   t97 = (v3843 * v3794)
   t98 = (v3850 ^ v3783)
   t99 = (v3872 ^ v3854)
  t100 = (v3874 | v3836)
  t101 = (v3890 ^ v3888)
  t102 = (v3892 * v3888)
  t103 = (v3903 >> 0x3c)
  t104 = (v3912 >> 0x20)
  t105 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
  t106 = (v3921 ^ v3899)
  t107 = (v3928 * v3888)
  t108 = (v3935 ^ v3783)
  t109 = (v3946 ^ v3939)
  t110 = (v3948 | v3881)
  t111 = concat(0x0, ((v3969 == 1) ? 0x1 : 0x0))
  t112 = (v4019 | v4006)
  t113 = (v3324 | v3239)
  t114 = (v4106 | v3201)
  t115 = concat(0x906e88, ((v4118 == 0) ? 0x1 : 0x0))
  t116 = zext<?>(v4130)
  t117 = (v4158 * v4140)
  t118 = (v4164 + v4160)
  t119 = (v4174 * v2059)
  t120 = (v4938 | v3201)
  t121 = concat(0xea9185cd8705ad, ((v4945 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (0x1 & ((v4945 == 1) ? 0x1 : 0x0)))
  t123 = zext<?>(v5034)
  t124 = zext<?>(v5039)
  t125 = (v5049 ^ v5047)
  t126 = (v5051 * v5047)
  t127 = (v5062 >> 0x3c)
  t128 = (v5071 >> 0x20)
  t129 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
  t130 = (v5080 ^ v5058)
  t131 = (v5087 * v5047)
  t132 = (v5094 ^ v3126)
  t133 = (v5124 - v5116)
  t134 = (v5134 + v5126)
  t135 = (v5136 * v5040)
  t136 = (v5150 ^ v5148)
  t137 = (v5152 * v5148)
  t138 = (v5163 >> 0x3c)
  t139 = (v5172 >> 0x20)
  t140 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
  t141 = (v5144 + v5116)
  t142 = (v5181 ^ v5159)
  t143 = (v5196 * v5148)
  t144 = (v5203 ^ v3444)
  t145 = (v5214 - v5188)
  t146 = (v5207 - v5188)
  t147 = (v5228 - v5224)
  t148 = (v3344 ^ v5244)
  t149 = (v5246 * v5244)
  t150 = (v5257 >> 0x3c)
  t151 = (v5266 >> 0x20)
  t152 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
  t153 = (v5282 + v5236)
  t154 = (v5275 ^ v5253)
  t155 = (v5292 * v5244)
  t156 = (v5299 ^ v3783)
  t157 = (v5284 * v3648)
  t158 = (v5224 + v5321)
  t159 = (v5325 + v5188)
  t160 = (v5335 - v5188)
  t161 = (v5337 - v5224)
  t162 = (v5345 - v5321)
  t163 = (v5361 - v5327)
  t164 = (v5385 + v5377)
  t165 = (v5327 + v4949)
  t166 = (v5556 | v5558)
  t167 = (v5546 * v5560)
  t168 = (v5633 - v5003)
  t169 = (v5626 | v5554)
  t170 = (v5635 * v5643)
  t171 = (v5674 + v5003)
  t172 = (v5731 | v5661)
  t173 = (v5738 * v5709)
  t174 = (v5751 + v5745)
  t175 = (0x20d03 + (v6345 + v5417))
  t176 = (v6490 * v5560)
  t177 = (v6698 * v2928)
  t178 = (v6700 * v4140)
  t179 = (v6704 + v3028)
  t180 = (v6742 * v5643)
  t181 = (v6775 - v6773)
  t182 = (v6785 + v6777)
  t183 = (v6787 * v6585)
  t184 = (v6795 + v6773)
  t185 = (v6807 - v6799)
  t186 = (v6823 - v6799)
  t187 = (v6799 + v6819)
  t188 = (v6825 - v6819)
  t189 = (v6849 - v6833)
  t190 = (v6873 + v6871)
  t191 = (v6833 + v4949)
  t192 = (v6899 + v6891)
  t193 = (v6948 * v6585)
  t194 = (v6938 - v6956)
  t195 = (v6968 + v6960)
  t196 = (v6960 - v6978)
  t197 = (v6990 + v6982)
  t198 = (v6992 * v3648)
  t199 = (v6982 - v7000)
  t200 = (v7012 + v7004)
  t201 = (v7026 + v6345)
  t202 = (v7054 + v6956)
  t203 = (v7062 + v6978)
  t204 = (v7070 + v7000)
  t205 = (v7102 + v7094)
  t206 = (v7104 + v6347)
  t207 = concat(0x0, (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0))
  t208 = (v7207 ^ v7161)
  t209 = (v7209 + v7199)
  t210 = (v7224 + v7216)
  t211 = (v7226 * v7180)
  t212 = concat(0x0, ((v7260 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))
  t214 = (v7311 ^ v7161)
  t215 = (v7320 - v7182)
  t216 = (v7335 + v7313)
  t217 = (v7351 + v7343)
  t218 = (v7353 * v7298)
  t219 = (v7365 ^ v7161)
  t220 = (v7367 + v7199)
  t221 = (v7374 - v7361)
  t222 = (v7390 + v7382)
  t223 = (v7400 ^ v7161)
  t224 = (v7420 + v7413)
  t225 = (v7436 + v7428)
  t226 = (v7446 ^ v7161)
  t227 = (v7457 + v7448)
  t228 = (v7361 + v7752)
  t229 = (v7392 * v7180)
  t230 = (v7438 * v7180)
  t231 = zext<?>(v7903)
  t232 = (v7908 ^ v7906)
  t233 = (v7910 * v7906)
  t234 = (v7921 >> 0x3c)
  t235 = (v7930 >> 0x20)
  t236 = (v7932 >> (zext<64>(extract<7:0>(v7923)) & 0x3f))
  t237 = (v7948 ^ v7946)
  t238 = (v7950 * v7946)
  t239 = (v7961 >> 0x3c)
  t240 = (v7970 >> 0x20)
  t241 = (v7972 >> (zext<64>(extract<7:0>(v7963)) & 0x3f))
  t242 = (v7939 ^ v7917)
  t243 = (v7986 * v7906)
  t244 = (v7979 ^ v7957)
  t245 = (v7997 * v7946)
  t246 = (v8004 ^ v7993)
  t247 = (v8015 ^ v8008)
  t248 = (v8026 ^ v8024)
  t249 = (v8028 * v8024)
  t250 = (v8039 >> 0x3c)
  t251 = (v8048 >> 0x20)
  t252 = (v8050 >> (zext<64>(extract<7:0>(v8041)) & 0x3f))
  t253 = (v8057 ^ v8035)
  t254 = (v8064 * v8024)
  t255 = (v8071 ^ v7993)
  t256 = (v8082 ^ v8075)
  t257 = (v8084 | v8017)
  t258 = concat(0x0, ((v8107 == 1) ? 0x1 : 0x0))
  t259 = (v8113 ^ v8111)
  t260 = (v8115 * v8111)
  t261 = (v8126 >> 0x3c)
  t262 = (v8135 >> 0x20)
  t263 = (v8137 >> (zext<64>(extract<7:0>(v8128)) & 0x3f))
  t264 = (v8144 ^ v8122)
  t265 = (v8151 * v8111)
  t266 = (v8158 ^ v7993)
  t267 = concat(0x0, ((v8184 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v8302)
  t269 = (v7904 ^ v8323)
  t270 = (v8325 * v8323)
  t271 = (v8336 >> 0x3c)
  t272 = (v8345 >> 0x20)
  t273 = (v8347 >> (zext<64>(extract<7:0>(v8338)) & 0x3f))
  t274 = (v8354 ^ v8332)
  t275 = (v8361 * v8323)
  t276 = (v8368 ^ v7993)
  t277 = (v8400 + v8392)
  t278 = (v8402 * v8310)
  t279 = zext<?>(v8437)
  t280 = (v8456 - v8414)
  t281 = (v8458 * v8438)
  t282 = zext<?>(v8472)
  t283 = zext<?>(v8475)
  t284 = zext<?>(v8483)
  t285 = zext<?>(v8486)
  t286 = (v8494 >> 0x19)
  t287 = zext<?>(v8503)
  t288 = zext<?>(v8506)
  t289 = zext<?>(v8559)
  t290 = zext<?>(v8568)
  t291 = (v8560 << 0x19)
  t292 = (v8487 | v8576)
  t293 = (v8264 >> 0x32)
  t294 = zext<?>(v8606)
  t295 = (v8670 & v8583)
  t296 = (v8662 << 0x32)
  t297 = (v8672 | v8679)
  t298 = (v8695 ^ v8693)
  t299 = (v8699 * v8693)
  t300 = (v8710 >> 0x3c)
  t301 = (v8719 >> 0x20)
  t302 = (v8721 >> (zext<64>(extract<7:0>(v8712)) & 0x3f))
  t303 = (v8728 ^ v8706)
  t304 = (v8735 * v8693)
  t305 = (v8748 ^ v8746)
  t306 = (v8750 * v8746)
  t307 = (v8761 >> 0x3c)
  t308 = (v8770 >> 0x20)
  t309 = (v8772 >> (zext<64>(extract<7:0>(v8763)) & 0x3f))
  t310 = (v8779 ^ v8757)
  t311 = (v8786 * v8746)
  t312 = (v8742 ^ v8793)
  t313 = (v8804 ^ v8797)
  t314 = concat(0x0, ((v8818 == 0) ? 0x1 : 0x0))
  t315 = (v8835 ^ v8833)
  t316 = (v8837 * v8833)
  t317 = (v8848 >> 0x3c)
  t318 = (v8857 >> 0x20)
  t319 = (v8859 >> (zext<64>(extract<7:0>(v8850)) & 0x3f))
  t320 = (v8866 ^ v8844)
  t321 = (v8873 * v8833)
  t322 = (v8880 ^ v8793)
  t323 = (v8891 ^ v8884)
  t324 = concat(0x0, ((v8905 == 0) ? 0x1 : 0x0))
  t325 = (v8900 | v8813)
  t326 = concat(extract<63:8>(v8607), ((v8925 == 1) ? 0x1 : 0x0))
  t327 = (v8942 ^ v8929)
  t328 = (v8944 * v8929)
  t329 = (v8955 >> 0x3c)
  t330 = (v8964 >> 0x20)
  t331 = (v8966 >> (zext<64>(extract<7:0>(v8957)) & 0x3f))
  t332 = (v8973 ^ v8951)
  t333 = (v8980 * v8929)
  t334 = zext<?>(v8991)
  t335 = concat(extract<63:8>(v8992), ((((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0) & ((v8925 == 1) ? 0x1 : 0x0)))
  t336 = (v8987 ^ v8793)
  t337 = concat(0x0, ((v9023 == 0) ? 0x1 : 0x0))
  t338 = concat(0x0, ((v9023 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v9043)
  t340 = zext<?>(v9046)
  t341 = (v9069 ^ v9067)
  t342 = (v9071 * v9067)
  t343 = (v9082 >> 0x3c)
  t344 = (v9091 >> 0x20)
  t345 = (v9093 >> (zext<64>(extract<7:0>(v9084)) & 0x3f))
  t346 = (v9100 ^ v9078)
  t347 = (v9107 * v9067)
  t348 = (v9114 ^ v8793)
  t349 = (v9147 + v8466)
  t350 = (v9151 - v9149)
  t351 = (v9161 + v9153)
  t352 = (v9173 ^ v9171)
  t353 = (v9175 * v9171)
  t354 = (v9186 >> 0x3c)
  t355 = (v9195 >> 0x20)
  t356 = (v9197 >> (zext<64>(extract<7:0>(v9188)) & 0x3f))
  t357 = (v9204 ^ v9182)
  t358 = (v9220 ^ v9218)
  t359 = (v9222 * v9218)
  t360 = (v9233 >> 0x3c)
  t361 = (v9242 >> 0x20)
  t362 = (v9244 >> (zext<64>(extract<7:0>(v9235)) & 0x3f))
  t363 = (v9211 * v9171)
  t364 = (v9251 ^ v9229)
  t365 = (v9262 * v9218)
  t366 = (v9258 ^ v9269)
  t367 = (v9282 ^ v9280)
  t368 = (v9284 * v9280)
  t369 = (v9295 >> 0x3c)
  t370 = (v9304 >> 0x20)
  t371 = (v9306 >> (zext<64>(extract<7:0>(v9297)) & 0x3f))
  t372 = (v9320 ^ v9273)
  t373 = (v9313 ^ v9291)
  t374 = (v9329 * v9280)
  t375 = (v9336 ^ v9269)
  t376 = (v9347 ^ v9340)
  t377 = (v9349 | v9322)
  t378 = (v9365 ^ v9363)
  t379 = (v9367 * v9363)
  t380 = (v9378 >> 0x3c)
  t381 = (v9387 >> 0x20)
  t382 = (v9389 >> (zext<64>(extract<7:0>(v9380)) & 0x3f))
  t383 = (v9396 ^ v9374)
  t384 = (v9403 * v9363)
  t385 = (v9410 ^ v9269)
  t386 = (v9421 ^ v9414)
  t387 = (v9163 * v9054)
  t388 = (v9423 | v9356)
  t389 = concat(0x0, ((v9446 == 1) ? 0x1 : 0x0))
  t390 = (v8249 ^ v9452)
  t391 = (v9454 * v9452)
  t392 = (v9465 >> 0x3c)
  t393 = (v9474 >> 0x20)
  t394 = (v9476 >> (zext<64>(extract<7:0>(v9467)) & 0x3f))
  t395 = zext<?>(v9507)
  t396 = (v9483 ^ v9461)
  t397 = (v9528 * v9452)
  t398 = (v9535 ^ v9269)
  t399 = (v9546 - v9147)
  t400 = (v9548 - v8466)
  t401 = (v9556 - v9430)
  t402 = (v9572 + v9564)
  t403 = (v9574 * v9515)
  t404 = zext<?>(v9773)
  t405 = concat(extract<63:8>(v9774), (extract<7:0>(v9771) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0)))
  t406 = (v9149 + v9430)
  t407 = (v9785 + v9767)
  t408 = (v9801 - v9793)
  t409 = zext<?>(v9812)
  t410 = (v9803 * v9813)
  t411 = (v9969 - v8414)
  t412 = (v9976 - v8466)
  t413 = (v9984 - v9430)
  t414 = (v9992 - v9767)
  t415 = (v10000 - v9815)
  t416 = (v10016 + v10008)
  t417 = (v9793 + v10026)
  t418 = (v10028 + v9815)
  t419 = (v10044 + v10036)
  t420 = concat(extract<63:8>(v9771), (extract<7:0>(v9771) ^ 0xfa))
  t421 = concat(extract<63:8>(v9771), ((extract<7:0>(v9771) ^ 0xfa) + 0xe1))
  t422 = zext<?>(v10094)
  t423 = -(v10104)
  t424 = (v10106 * v10114)
  t425 = (v10123 + v10104)
  t426 = (v10161 - v10163)
  t427 = (v10165 * v10114)
  t428 = (v10173 + v10163)
  t429 = (v10221 & v10219)
  t430 = (v10209 & v10219)
  t431 = (v10198 >> 0x29)
  t432 = zext<?>(v10253)
  t433 = zext<?>(v10269)
  t434 = zext<?>(v10293)
  t435 = (v10294 << 0x29)
  t436 = -(v10309)
  t437 = (v10311 + v10302)
  t438 = (v10319 * v10114)
  t439 = (v10327 + v10309)
  t440 = (v10350 | v9025)
  t441 = (v10359 | v10361)
  t442 = (v10363 | v10114)
  t443 = (v10370 | v8907)
  t444 = (v10377 | v10352)
  t445 = (v10391 * v10384)
  t446 = (v10399 + v10393)
  t447 = (v10424 * v10397)
  t448 = (v10430 + v10426)
  t449 = (v10432 * v10159)
  t450 = (v10455 * v10457)
  t451 = (v10463 * v10457)
  t452 = (v10469 * v10457)
  t453 = (v10459 - v10475)
  t454 = (v10477 * v10485)
  t455 = (v10475 + v10487)
  t456 = (v10465 - v10491)
  t457 = (v10499 * v10507)
  t458 = (v10471 - v10491)
  t459 = (v10491 + v10509)
  t460 = (v10513 - v10509)
  t461 = (v10509 + v10487)
  t462 = (v10529 * v10361)
  t463 = (v10521 + v10545)
  t464 = (v10537 + v10545)
  t465 = -(v10557)
  t466 = (v10565 * v10114)
  t467 = (v10573 + v10549)
  t468 = -(v10596)
  t469 = (v10600 * v10114)
  t470 = (v10608 + v10596)
  t471 = (v10631 + v8372)
  t472 = (v10633 * v10641)
  t473 = (v10647 - v10643)
  t474 = (v10649 * v10485)
  t475 = (v10643 + v10026)
  t476 = (v10663 + v10657)
  t477 = (v10679 - v10671)
  t478 = (v10681 * v10507)
  t479 = (v10689 + v10671)
  t480 = (v10701 - v10693)
  t481 = (v10711 + v10693)
  t482 = (v10703 * v10361)
  t483 = (v10713 + v10721)
  t484 = (v10744 + v10661)
  t485 = (v10746 + v9539)
  t486 = (v10754 * v10361)
  t487 = (v10766 + v10762)
  t488 = (v10787 + v10661)
  t489 = (v10789 + v9118)
  t490 = (v10832 * v10641)
  t491 = -(v10840)
  t492 = (v10852 + v10844)
  t493 = (v10854 * v10485)
  t494 = (v10844 - v10862)
  t495 = (v10874 + v10866)
  t496 = (v10876 * v10507)
  t497 = (v10866 - v10884)
  t498 = (v10896 + v10888)
  t499 = (v10898 * v10361)
  t500 = (v10888 - v10906)
  t501 = (v10918 + v10910)
  t502 = (v10920 * v10121)
  t503 = (v10910 - v10928)
  t504 = (v10940 + v10932)
  t505 = (v10954 + v10840)
  t506 = (v10962 + v10862)
  t507 = (v10970 + v10884)
  t508 = (v10978 + v10906)
  t509 = (v10986 + v10928)
  t510 = (v11002 + v10069)
  t511 = (v11018 + v11010)
  t512 = (v11196 * v11194)
  t513 = (v11202 >> 0x20)
  t514 = (v11211 >> 0x3c)
  t515 = (v11204 >> (zext<64>(extract<7:0>(v11213)) & 0x3f))
  t516 = (v11220 ^ v11198)
  t517 = (v11229 * v11194)
  t518 = (v11236 ^ v11190)
  t519 = (v11192 << 0x30)
  t520 = (v11247 | v11086)
  t521 = (v11261 * v11240)
  t522 = -(v11263)
  t523 = (v11279 * v11240)
  t524 = (v11285 ^ v11190)
  t525 = (v11287 ^ v11281)
  t526 = (v11301 * v11240)
  t527 = (v11307 - v11303)
  t528 = extract<63:56>(v2048)
  t529 = extract<55:48>(v2048)
  t530 = extract<47:40>(v2048)
  t531 = extract<39:32>(v2048)
  t532 = extract<31:24>(v2048)
  t533 = extract<23:16>(v2048)
  t534 = extract<15:8>(v2048)
  t535 = extract<63:56>(v2050)
  t536 = extract<55:48>(v2050)
  t537 = extract<47:40>(v2050)
  t538 = extract<39:32>(v2050)
  t539 = extract<31:24>(v2050)
  t540 = extract<23:16>(v2050)
  t541 = extract<15:8>(v2050)
  t542 = extract<63:56>(v2054)
  t543 = extract<55:48>(v2054)
  t544 = extract<47:40>(v2054)
  t545 = extract<39:32>(v2054)
  t546 = extract<31:24>(v2054)
  t547 = extract<23:16>(v2054)
  t548 = extract<15:8>(v2054)
  t549 = extract<63:56>(v2058)
  t550 = extract<55:48>(v2058)
  t551 = extract<47:40>(v2058)
  t552 = extract<39:32>(v2058)
  t553 = extract<31:24>(v2058)
  t554 = extract<23:16>(v2058)
  t555 = extract<15:8>(v2058)
  t556 = extract<63:56>(v2056)
  t557 = extract<55:48>(v2056)
  t558 = extract<47:40>(v2056)
  t559 = extract<39:32>(v2056)
  t560 = extract<31:24>(v2056)
  t561 = extract<23:16>(v2056)
  t562 = extract<15:8>(v2056)
  t563 = extract<63:56>(v2051)
  t564 = extract<55:48>(v2051)
  t565 = extract<47:40>(v2051)
  t566 = extract<39:32>(v2051)
  t567 = extract<31:24>(v2051)
  t568 = extract<23:16>(v2051)
  t569 = extract<15:8>(v2051)
  t570 = extract<63:56>(v2053)
  t571 = extract<55:48>(v2053)
  t572 = extract<47:40>(v2053)
  t573 = extract<39:32>(v2053)
  t574 = extract<31:24>(v2053)
  t575 = extract<23:16>(v2053)
  t576 = extract<15:8>(v2053)
  t577 = extract<63:56>(v2055)
  t578 = extract<55:48>(v2055)
  t579 = extract<47:40>(v2055)
  t580 = extract<39:32>(v2055)
  t581 = extract<31:24>(v2055)
  t582 = extract<23:16>(v2055)
  t583 = extract<15:8>(v2055)
  t584 = extract<63:56>(v2057)
  t585 = extract<55:48>(v2057)
  t586 = extract<47:40>(v2057)
  t587 = extract<39:32>(v2057)
  t588 = extract<31:24>(v2057)
  t589 = extract<23:16>(v2057)
  t590 = extract<15:8>(v2057)
  t591 = extract<63:56>(v2403)
  t592 = extract<55:48>(v2403)
  t593 = extract<47:40>(v2403)
  t594 = extract<39:32>(v2403)
  t595 = extract<31:24>(v2403)
  t596 = extract<23:16>(v2403)
  t597 = extract<15:8>(v2403)
  t598 = extract<63:56>(v2059)
  t599 = extract<55:48>(v2059)
  t600 = extract<47:40>(v2059)
  t601 = extract<39:32>(v2059)
  t602 = extract<31:24>(v2059)
  t603 = extract<23:16>(v2059)
  t604 = extract<15:8>(v2059)
  t605 = extract<63:56>(v2049)
  t606 = extract<55:48>(v2049)
  t607 = extract<47:40>(v2049)
  t608 = extract<39:32>(v2049)
  t609 = extract<31:24>(v2049)
  t610 = extract<23:16>(v2049)
  t611 = extract<15:8>(v2049)
  t612 = extract<63:56>(v2928)
  t613 = extract<55:48>(v2928)
  t614 = extract<47:40>(v2928)
  t615 = extract<39:32>(v2928)
  t616 = extract<31:24>(v2928)
  t617 = extract<23:16>(v2928)
  t618 = extract<15:8>(v2928)
  t619 = extract<63:56>(v3028)
  t620 = extract<55:48>(v3028)
  t621 = extract<47:40>(v3028)
  t622 = extract<39:32>(v3028)
  t623 = extract<31:24>(v3028)
  t624 = extract<23:16>(v3028)
  t625 = extract<15:8>(v3028)
  t626 = extract<63:56>(v3201)
  t627 = extract<55:48>(v3201)
  t628 = extract<47:40>(v3201)
  t629 = extract<39:32>(v3201)
  t630 = extract<31:24>(v3201)
  t631 = extract<23:16>(v3201)
  t632 = extract<15:8>(v3201)
  t633 = extract<63:56>(v3239)
  t634 = extract<55:48>(v3239)
  t635 = extract<47:40>(v3239)
  t636 = extract<39:32>(v3239)
  t637 = extract<31:24>(v3239)
  t638 = extract<23:16>(v3239)
  t639 = extract<15:8>(v3239)
  t640 = extract<63:56>(v3444)
  t641 = extract<55:48>(v3444)
  t642 = extract<47:40>(v3444)
  t643 = extract<39:32>(v3444)
  t644 = extract<31:24>(v3444)
  t645 = extract<23:16>(v3444)
  t646 = extract<15:8>(v3444)
  t647 = (extract<31:0>(v3645) & 0x1)
  t648 = extract<63:56>(v3648)
  t649 = extract<55:48>(v3648)
  t650 = extract<47:40>(v3648)
  t651 = extract<39:32>(v3648)
  t652 = extract<31:24>(v3647)
  t653 = extract<23:16>(v3647)
  t654 = extract<15:8>(v3647)
  t655 = extract<63:56>(v3783)
  t656 = extract<55:48>(v3783)
  t657 = extract<47:40>(v3783)
  t658 = extract<39:32>(v3783)
  t659 = extract<31:24>(v3783)
  t660 = extract<23:16>(v3783)
  t661 = extract<15:8>(v3783)
  t662 = extract<63:56>(v4021)
  t663 = extract<55:48>(v4021)
  t664 = extract<47:40>(v4021)
  t665 = extract<39:32>(v4021)
  t666 = extract<31:24>(v4021)
  t667 = extract<23:16>(v4021)
  t668 = extract<15:8>(v4021)
  t669 = extract<63:56>(v4048)
  t670 = extract<55:48>(v4048)
  t671 = extract<47:40>(v4048)
  t672 = extract<39:32>(v4048)
  t673 = extract<31:24>(v4048)
  t674 = extract<23:16>(v4048)
  t675 = extract<15:8>(v4048)
  t676 = ((v4118 == 0) ? 0x1 : 0x0)
  t677 = zext<?>(v4129)
  t678 = extract<63:56>(v4140)
  t679 = extract<55:48>(v4140)
  t680 = extract<47:40>(v4140)
  t681 = extract<39:32>(v4140)
  t682 = extract<31:24>(v4140)
  t683 = extract<23:16>(v4140)
  t684 = extract<15:8>(v4140)
  t685 = extract<63:56>(v4737)
  t686 = extract<55:48>(v4737)
  t687 = extract<47:40>(v4737)
  t688 = extract<39:32>(v4737)
  t689 = extract<31:24>(v4737)
  t690 = extract<23:16>(v4737)
  t691 = extract<15:8>(v4737)
  t692 = extract<63:56>(v4962)
  t693 = extract<55:48>(v4962)
  t694 = extract<47:40>(v4962)
  t695 = extract<39:32>(v4962)
  t696 = extract<31:24>(v4962)
  t697 = extract<23:16>(v4962)
  t698 = extract<15:8>(v4962)
  t699 = extract<63:56>(v4975)
  t700 = extract<55:48>(v4975)
  t701 = extract<47:40>(v4975)
  t702 = extract<39:32>(v4975)
  t703 = extract<31:24>(v4975)
  t704 = extract<23:16>(v4975)
  t705 = extract<15:8>(v4975)
  t706 = extract<63:56>(v4990)
  t707 = extract<55:48>(v4990)
  t708 = extract<47:40>(v4990)
  t709 = extract<39:32>(v4990)
  t710 = extract<31:24>(v4990)
  t711 = extract<23:16>(v4990)
  t712 = extract<15:8>(v4990)
  t713 = extract<63:56>(v5005)
  t714 = extract<55:48>(v5005)
  t715 = extract<47:40>(v5005)
  t716 = extract<39:32>(v5005)
  t717 = extract<31:24>(v5005)
  t718 = extract<23:16>(v5005)
  t719 = extract<15:8>(v5005)
  t720 = (0x1 & ((v4945 == 1) ? 0x1 : 0x0))
  t721 = zext<?>(v5033)
  t722 = (extract<31:0>(v5037) & v5034)
  t723 = extract<63:56>(v5098)
  t724 = extract<55:48>(v5098)
  t725 = extract<47:40>(v5098)
  t726 = extract<39:32>(v5098)
  t727 = extract<31:24>(v5098)
  t728 = extract<23:16>(v5098)
  t729 = extract<15:8>(v5098)
  t730 = extract<63:56>(v5303)
  t731 = extract<55:48>(v5303)
  t732 = extract<47:40>(v5303)
  t733 = extract<39:32>(v5303)
  t734 = extract<31:24>(v5303)
  t735 = extract<23:16>(v5303)
  t736 = extract<15:8>(v5303)
  t737 = extract<63:56>(v5560)
  t738 = extract<55:48>(v5560)
  t739 = extract<47:40>(v5560)
  t740 = extract<39:32>(v5560)
  t741 = extract<31:24>(v5560)
  t742 = extract<23:16>(v5560)
  t743 = extract<15:8>(v5560)
  t744 = extract<63:56>(v5582)
  t745 = extract<55:48>(v5582)
  t746 = extract<47:40>(v5582)
  t747 = extract<39:32>(v5582)
  t748 = extract<31:24>(v5582)
  t749 = extract<23:16>(v5582)
  t750 = extract<15:8>(v5582)
  t751 = extract<63:56>(v5643)
  t752 = extract<55:48>(v5643)
  t753 = extract<47:40>(v5643)
  t754 = extract<39:32>(v5643)
  t755 = extract<31:24>(v5643)
  t756 = extract<23:16>(v5643)
  t757 = extract<15:8>(v5643)
  t758 = extract<63:56>(v5554)
  t759 = extract<55:48>(v5554)
  t760 = extract<47:40>(v5554)
  t761 = extract<39:32>(v5554)
  t762 = extract<31:24>(v5039)
  t763 = extract<23:16>(v5039)
  t764 = extract<15:8>(v5039)
  t765 = extract<63:56>(v5678)
  t766 = extract<55:48>(v5678)
  t767 = extract<47:40>(v5678)
  t768 = extract<39:32>(v5678)
  t769 = extract<31:24>(v5678)
  t770 = extract<23:16>(v5678)
  t771 = extract<15:8>(v5678)
  t772 = extract<63:56>(v6176)
  t773 = extract<55:48>(v6176)
  t774 = extract<47:40>(v6176)
  t775 = extract<39:32>(v6176)
  t776 = extract<31:24>(v6176)
  t777 = extract<23:16>(v6176)
  t778 = extract<15:8>(v6176)
  t779 = extract<63:56>(v6347)
  t780 = extract<55:48>(v6347)
  t781 = extract<47:40>(v6347)
  t782 = extract<39:32>(v6347)
  t783 = extract<31:24>(v6347)
  t784 = extract<23:16>(v6347)
  t785 = extract<15:8>(v6347)
  t786 = extract<63:56>(v6362)
  t787 = extract<55:48>(v6362)
  t788 = extract<47:40>(v6362)
  t789 = extract<39:32>(v6362)
  t790 = extract<31:24>(v6362)
  t791 = extract<23:16>(v6362)
  t792 = extract<15:8>(v6362)
  t793 = extract<63:56>(v6375)
  t794 = extract<55:48>(v6375)
  t795 = extract<47:40>(v6375)
  t796 = extract<39:32>(v6375)
  t797 = extract<31:24>(v6375)
  t798 = extract<23:16>(v6375)
  t799 = extract<15:8>(v6375)
  t800 = extract<63:56>(v5759)
  t801 = extract<55:48>(v5759)
  t802 = extract<47:40>(v5759)
  t803 = extract<39:32>(v5759)
  t804 = extract<31:24>(v5759)
  t805 = extract<23:16>(v5759)
  t806 = extract<15:8>(v5759)
  t807 = extract<63:56>(v6502)
  t808 = extract<55:48>(v6502)
  t809 = extract<47:40>(v6502)
  t810 = extract<39:32>(v6502)
  t811 = extract<31:24>(v6502)
  t812 = extract<23:16>(v6502)
  t813 = extract<15:8>(v6502)
  t814 = extract<63:56>(v6708)
  t815 = extract<55:48>(v6708)
  t816 = extract<47:40>(v6708)
  t817 = extract<39:32>(v6708)
  t818 = extract<31:24>(v6708)
  t819 = extract<23:16>(v6708)
  t820 = extract<15:8>(v6708)
  t821 = extract<63:56>(v6727)
  t822 = extract<55:48>(v6727)
  t823 = extract<47:40>(v6727)
  t824 = extract<39:32>(v6727)
  t825 = extract<31:24>(v6727)
  t826 = extract<23:16>(v6727)
  t827 = extract<15:8>(v6727)
  t828 = extract<63:56>(v6754)
  t829 = extract<55:48>(v6754)
  t830 = extract<47:40>(v6754)
  t831 = extract<39:32>(v6754)
  t832 = extract<31:24>(v6754)
  t833 = extract<23:16>(v6754)
  t834 = extract<15:8>(v6754)
  t835 = extract<63:56>(v6913)
  t836 = extract<55:48>(v6913)
  t837 = extract<47:40>(v6913)
  t838 = extract<39:32>(v6913)
  t839 = extract<31:24>(v6913)
  t840 = extract<23:16>(v6913)
  t841 = extract<15:8>(v6913)
  t842 = extract<63:56>(v7128)
  t843 = extract<55:48>(v7128)
  t844 = extract<47:40>(v7128)
  t845 = extract<39:32>(v7128)
  t846 = extract<31:24>(v7128)
  t847 = extract<23:16>(v7128)
  t848 = extract<15:8>(v7128)
  t849 = (v7161 - v7163)
  t850 = extract<63:56>(v7234)
  t851 = extract<55:48>(v7234)
  t852 = extract<47:40>(v7234)
  t853 = extract<39:32>(v7234)
  t854 = extract<31:24>(v7234)
  t855 = extract<23:16>(v7234)
  t856 = extract<15:8>(v7234)
  t857 = (v7161 - v7249)
  t858 = (v7161 - v7279)
  t859 = extract<63:56>(v7159)
  t860 = extract<55:48>(v7159)
  t861 = extract<47:40>(v7159)
  t862 = extract<39:32>(v7159)
  t863 = extract<31:24>(v7159)
  t864 = extract<23:16>(v7159)
  t865 = extract<15:8>(v7159)
  t866 = extract<63:56>(v7161)
  t867 = extract<55:48>(v7161)
  t868 = extract<47:40>(v7161)
  t869 = extract<39:32>(v7161)
  t870 = extract<31:24>(v7161)
  t871 = extract<23:16>(v7161)
  t872 = extract<15:8>(v7161)
  t873 = extract<63:56>(v7465)
  t874 = extract<55:48>(v7465)
  t875 = extract<47:40>(v7465)
  t876 = extract<39:32>(v7465)
  t877 = extract<31:24>(v7465)
  t878 = extract<23:16>(v7465)
  t879 = extract<15:8>(v7465)
  t880 = extract<63:56>(v7777)
  t881 = extract<55:48>(v7777)
  t882 = extract<47:40>(v7777)
  t883 = extract<39:32>(v7777)
  t884 = extract<31:24>(v7777)
  t885 = extract<23:16>(v7777)
  t886 = extract<15:8>(v7777)
  t887 = extract<7:0>(v7322)
  t888 = zext<?>(v7902)
  t889 = (v8162 - v8169)
  t890 = extract<63:56>(v8197)
  t891 = extract<55:48>(v8197)
  t892 = extract<47:40>(v8197)
  t893 = extract<39:32>(v8197)
  t894 = extract<31:24>(v8197)
  t895 = extract<23:16>(v8197)
  t896 = extract<15:8>(v8197)
  t897 = extract<63:56>(v8210)
  t898 = extract<55:48>(v8210)
  t899 = extract<47:40>(v8210)
  t900 = extract<39:32>(v8210)
  t901 = extract<31:24>(v8210)
  t902 = extract<23:16>(v8210)
  t903 = extract<15:8>(v8210)
  t904 = extract<63:56>(v8223)
  t905 = extract<55:48>(v8223)
  t906 = extract<47:40>(v8223)
  t907 = extract<39:32>(v8223)
  t908 = extract<31:24>(v8223)
  t909 = extract<23:16>(v8223)
  t910 = extract<15:8>(v8223)
  t911 = extract<63:56>(v8236)
  t912 = extract<55:48>(v8236)
  t913 = extract<47:40>(v8236)
  t914 = extract<39:32>(v8236)
  t915 = extract<31:24>(v8236)
  t916 = extract<23:16>(v8236)
  t917 = extract<15:8>(v8236)
  t918 = extract<63:56>(v8251)
  t919 = extract<55:48>(v8251)
  t920 = extract<47:40>(v8251)
  t921 = extract<39:32>(v8251)
  t922 = extract<31:24>(v8251)
  t923 = extract<23:16>(v8251)
  t924 = extract<15:8>(v8251)
  t925 = extract<63:56>(v8266)
  t926 = extract<55:48>(v8266)
  t927 = extract<47:40>(v8266)
  t928 = extract<39:32>(v8266)
  t929 = extract<31:24>(v8266)
  t930 = extract<23:16>(v8266)
  t931 = extract<15:8>(v8266)
  t932 = extract<63:56>(v8279)
  t933 = extract<55:48>(v8279)
  t934 = extract<47:40>(v8279)
  t935 = extract<39:32>(v8279)
  t936 = extract<31:24>(v8279)
  t937 = extract<23:16>(v8279)
  t938 = extract<15:8>(v8279)
  t939 = (extract<31:0>(v8300) & extract<31:0>(v8109))
  t940 = extract<63:56>(v8303)
  t941 = extract<55:48>(v8303)
  t942 = extract<47:40>(v8303)
  t943 = extract<39:32>(v8303)
  t944 = extract<31:24>(v8302)
  t945 = extract<23:16>(v8302)
  t946 = extract<15:8>(v8302)
  t947 = extract<63:56>(v8372)
  t948 = extract<55:48>(v8372)
  t949 = extract<47:40>(v8372)
  t950 = extract<39:32>(v8372)
  t951 = extract<31:24>(v8372)
  t952 = extract<23:16>(v8372)
  t953 = extract<15:8>(v8372)
  t954 = extract<63:56>(v8414)
  t955 = extract<55:48>(v8414)
  t956 = extract<47:40>(v8414)
  t957 = extract<39:32>(v8414)
  t958 = extract<31:24>(v8414)
  t959 = extract<23:16>(v8414)
  t960 = extract<15:8>(v8414)
  t961 = (extract<31:0>(v8433) & extract<31:0>(v8435))
  t962 = extract<63:56>(v8438)
  t963 = extract<55:48>(v8438)
  t964 = extract<47:40>(v8438)
  t965 = extract<39:32>(v8438)
  t966 = extract<31:24>(v8437)
  t967 = extract<23:16>(v8437)
  t968 = extract<15:8>(v8437)
  t969 = extract<31:0>(v8264)
  t970 = (v8472 & 0x1ffffff)
  t971 = (v8483 & 0x1ffffff)
  t972 = extract<31:0>(v8496)
  t973 = (v8503 & 0x1ffffff)
  t974 = (0x1ffffff & v8559)
  t975 = extract<31:0>(v8599)
  t976 = extract<63:56>(v8697)
  t977 = extract<55:48>(v8697)
  t978 = extract<47:40>(v8697)
  t979 = extract<39:32>(v8697)
  t980 = extract<31:24>(v8697)
  t981 = extract<23:16>(v8697)
  t982 = extract<15:8>(v8697)
  t983 = extract<31:0>(v8435)
  t984 = (v9001 - v9008)
  t985 = ((((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0) & ((v8925 == 1) ? 0x1 : 0x0))
  t986 = zext<?>(v9042)
  t987 = (extract<31:0>(v9040) & v9043)
  t988 = extract<63:56>(v9047)
  t989 = extract<55:48>(v9047)
  t990 = extract<47:40>(v9047)
  t991 = extract<39:32>(v9047)
  t992 = extract<31:24>(v9046)
  t993 = extract<23:16>(v9046)
  t994 = extract<15:8>(v9046)
  t995 = extract<63:56>(v9118)
  t996 = extract<55:48>(v9118)
  t997 = extract<47:40>(v9118)
  t998 = extract<39:32>(v9118)
  t999 = extract<31:24>(v9118)
  t1000 = extract<23:16>(v9118)
  t1001 = extract<15:8>(v9118)
  t1002 = extract<63:56>(v8466)
  t1003 = extract<55:48>(v8466)
  t1004 = extract<47:40>(v8466)
  t1005 = extract<39:32>(v8466)
  t1006 = extract<31:24>(v8466)
  t1007 = extract<23:16>(v8466)
  t1008 = extract<15:8>(v8466)
  t1009 = extract<63:56>(v9490)
  t1010 = extract<55:48>(v9490)
  t1011 = extract<47:40>(v9490)
  t1012 = extract<39:32>(v9490)
  t1013 = extract<31:24>(v9490)
  t1014 = extract<23:16>(v9490)
  t1015 = extract<15:8>(v9490)
  t1016 = (extract<31:0>(v9450) & concat(v7305, v7306, v7307, v7308))
  t1017 = extract<63:56>(v9508)
  t1018 = extract<55:48>(v9508)
  t1019 = extract<47:40>(v9508)
  t1020 = extract<39:32>(v9508)
  t1021 = extract<31:24>(v9507)
  t1022 = extract<23:16>(v9507)
  t1023 = extract<15:8>(v9507)
  t1024 = extract<31:0>(v9771)
  t1025 = (extract<7:0>(v9771) & (((~(v7174) & ~(v7178)) == 1) ? 0x1 : 0x0))
  t1026 = zext<?>(v9811)
  t1027 = extract<31:0>(v10084)
  t1028 = extract<63:56>(v10069)
  t1029 = extract<55:48>(v10069)
  t1030 = extract<47:40>(v10069)
  t1031 = extract<39:32>(v10069)
  t1032 = extract<31:24>(v10069)
  t1033 = extract<23:16>(v10069)
  t1034 = extract<15:8>(v10069)
  t1035 = extract<63:56>(v10127)
  t1036 = extract<55:48>(v10127)
  t1037 = extract<47:40>(v10127)
  t1038 = extract<39:32>(v10127)
  t1039 = extract<31:24>(v10127)
  t1040 = extract<23:16>(v10127)
  t1041 = extract<15:8>(v10127)
  t1042 = extract<63:56>(v10177)
  t1043 = extract<55:48>(v10177)
  t1044 = extract<47:40>(v10177)
  t1045 = extract<39:32>(v10177)
  t1046 = extract<31:24>(v10177)
  t1047 = extract<23:16>(v10177)
  t1048 = extract<15:8>(v10177)
  t1049 = extract<31:0>(v10244)
  t1050 = (v10230 - v10223)
  t1051 = (extract<31:0>(v10244) + zext<?>(v10263))
  t1052 = (v10269 - (v10253 + zext<?>(v10287)))
  t1053 = extract<63:56>(v10331)
  t1054 = extract<55:48>(v10331)
  t1055 = extract<47:40>(v10331)
  t1056 = extract<39:32>(v10331)
  t1057 = extract<31:24>(v10331)
  t1058 = extract<23:16>(v10331)
  t1059 = extract<15:8>(v10331)
  t1060 = extract<63:56>(v10440)
  t1061 = extract<55:48>(v10440)
  t1062 = extract<47:40>(v10440)
  t1063 = extract<39:32>(v10440)
  t1064 = extract<31:24>(v10440)
  t1065 = extract<23:16>(v10440)
  t1066 = extract<15:8>(v10440)
  t1067 = extract<63:56>(v10577)
  t1068 = extract<55:48>(v10577)
  t1069 = extract<47:40>(v10577)
  t1070 = extract<39:32>(v10577)
  t1071 = extract<31:24>(v10577)
  t1072 = extract<23:16>(v10577)
  t1073 = extract<15:8>(v10577)
  t1074 = extract<63:56>(v10612)
  t1075 = extract<55:48>(v10612)
  t1076 = extract<47:40>(v10612)
  t1077 = extract<39:32>(v10612)
  t1078 = extract<31:24>(v10612)
  t1079 = extract<23:16>(v10612)
  t1080 = extract<15:8>(v10612)
  t1081 = extract<63:56>(v10725)
  t1082 = extract<55:48>(v10725)
  t1083 = extract<47:40>(v10725)
  t1084 = extract<39:32>(v10725)
  t1085 = extract<31:24>(v10725)
  t1086 = extract<23:16>(v10725)
  t1087 = extract<15:8>(v10725)
  t1088 = extract<63:56>(v10768)
  t1089 = extract<55:48>(v10768)
  t1090 = extract<47:40>(v10768)
  t1091 = extract<39:32>(v10768)
  t1092 = extract<31:24>(v10768)
  t1093 = extract<23:16>(v10768)
  t1094 = extract<15:8>(v10768)
  t1095 = extract<63:56>(v10797)
  t1096 = extract<55:48>(v10797)
  t1097 = extract<47:40>(v10797)
  t1098 = extract<39:32>(v10797)
  t1099 = extract<31:24>(v10797)
  t1100 = extract<23:16>(v10797)
  t1101 = extract<15:8>(v10797)
  t1102 = extract<63:56>(v11068)
  t1103 = extract<55:48>(v11068)
  t1104 = extract<47:40>(v11068)
  t1105 = extract<39:32>(v11068)
  t1106 = extract<31:24>(v11068)
  t1107 = extract<23:16>(v11068)
  t1108 = extract<15:8>(v11068)
  t1109 = extract<63:56>(v11076)
  t1110 = extract<55:48>(v11076)
  t1111 = extract<47:40>(v11076)
  t1112 = extract<39:32>(v11076)
  t1113 = extract<31:24>(v11076)
  t1114 = extract<23:16>(v11076)
  t1115 = extract<15:8>(v11076)
  t1116 = extract<63:56>(v11108)
  t1117 = extract<55:48>(v11108)
  t1118 = extract<47:40>(v11108)
  t1119 = extract<39:32>(v11108)
  t1120 = extract<31:24>(v11108)
  t1121 = extract<23:16>(v11108)
  t1122 = extract<15:8>(v11108)
  t1123 = extract<63:56>(v11106)
  t1124 = extract<55:48>(v11106)
  t1125 = extract<47:40>(v11106)
  t1126 = extract<39:32>(v11106)
  t1127 = extract<31:24>(v11106)
  t1128 = extract<23:16>(v11106)
  t1129 = extract<15:8>(v11106)
  t1130 = extract<7:0>(v11254)
  t1131 = (0x2 * extract<7:0>(v11254))
  t1132 = (0x3 * extract<7:0>(v11254))
  t1133 = (0x4 * extract<7:0>(v11254))
  t1134 = (0x5 * extract<7:0>(v11254))
  t1135 = (0x6 * extract<7:0>(v11254))
  t1136 = (0x7 * extract<7:0>(v11254))
  t1137 = (0x8 * extract<7:0>(v11254))
  t1138 = (0x9 * extract<7:0>(v11254))
  t1139 = (0xa * extract<7:0>(v11254))
  t1140 = (0xb * extract<7:0>(v11254))
  t1141 = (0xc * extract<7:0>(v11254))
  t1142 = (0xd * extract<7:0>(v11254))
  t1143 = (0xe * extract<7:0>(v11254))
  t1144 = (0xf * extract<7:0>(v11254))
  t1145 = (0x10 * extract<7:0>(v11254))
  t1146 = (0x11 * extract<7:0>(v11254))
  t1147 = (0x12 * extract<7:0>(v11254))
  t1148 = (0x13 * extract<7:0>(v11254))
  t1149 = (0x14 * extract<7:0>(v11254))
  t1150 = (0x15 * extract<7:0>(v11254))
  t1151 = (0x16 * extract<7:0>(v11254))
  t1152 = (0x17 * extract<7:0>(v11254))
  t1153 = (0x18 * extract<7:0>(v11254))
  t1154 = (0x19 * extract<7:0>(v11254))
  t1155 = (0x1a * extract<7:0>(v11254))
  t1156 = (0x1b * extract<7:0>(v11254))
  t1157 = (0x1c * extract<7:0>(v11254))
  t1158 = (0x1d * extract<7:0>(v11254))
  t1159 = (0x1e * extract<7:0>(v11254))
  t1160 = (0x1f * extract<7:0>(v11254))
  t1161 = (0x20 * extract<7:0>(v11254))
  t1162 = (0x21 * extract<7:0>(v11254))
  t1163 = (0x22 * extract<7:0>(v11254))
  t1164 = (0x23 * extract<7:0>(v11254))
  t1165 = (0x24 * extract<7:0>(v11254))
  t1166 = (0x25 * extract<7:0>(v11254))
  t1167 = (0x26 * extract<7:0>(v11254))
  t1168 = (0x27 * extract<7:0>(v11254))
  t1169 = (0x28 * extract<7:0>(v11254))
  t1170 = (0x29 * extract<7:0>(v11254))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419fff8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417cd999: mov rbp, rsp
    rbp = v2770;

    // 0x1417cd9a3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1417cd9e0: mov rsi, rcx
    rsi = v2850;

    // 0x1417cd9ea: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1417cda16: imul rcx, rsi
    rcx = v2897;

    // 0x1417cda2e: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1417cda47: mov rax, r11
    rax = v2943;

    // 0x1417cda5d: imul rsi, r15
    rsi = v2971;

    // 0x1417cda78: imul rcx, r8
    rcx = t1;

    // 0x1417cda86: mov rsi, rcx
    rsi = v3020;

    // 0x1417cda89: mov rdi, rcx
    rdi = v3020;

    // 0x1417cda8c: xor rsi, rax
    rsi = t2;

    // 0x1417cda8f: imul rsi, rax
    rsi = t3;

    // 0x1417cda93: mov rcx, rsi
    rcx = v3037;

    // 0x1417cda96: shr rcx, 0x3c
    rcx = t4;

    // 0x1417cda9a: mov rbx, r12
    rbx = v2673;

    // 0x1417cdaa1: mov r12, rsi
    r12 = v3037;

    // 0x1417cdaa4: shr r12, 0x20
    r12 = t5;

    // 0x1417cdaa8: shr r12, cl
    r12 = t6;

    // 0x1417cdaab: xor r12, rsi
    r12 = t7;

    // 0x1417cdab8: mov r10, rdi
    r10 = v3028;

    // 0x1417cdabb: xor r10, r8
    r10 = t8;

    // 0x1417cdabe: imul r10, r8
    r10 = t9;

    // 0x1417cdac2: mov rcx, r10
    rcx = v3097;

    // 0x1417cdac5: shr rcx, 0x3c
    rcx = t10;

    // 0x1417cdac9: mov rsi, r10
    rsi = v3097;

    // 0x1417cdacc: shr rsi, 0x20
    rsi = t11;

    // 0x1417cdad0: shr rsi, cl
    rsi = t12;

    // 0x1417cdad3: imul r12, rax
    r12 = t13;

    // 0x1417cdad7: xor rsi, r10
    rsi = t14;

    // 0x1417cdada: imul rsi, r8
    rsi = t15;

    // 0x1417cdade: xor rsi, r12
    rsi = t16;

    // 0x1417cdaeb: mov r8, rdi
    r8 = v3028;

    // 0x1417cdaf5: xor r8, rax
    r8 = t17;

    // 0x1417cdaf8: imul r8, rax
    r8 = t18;

    // 0x1417cdafc: mov rcx, r8
    rcx = v3170;

    // 0x1417cdaff: shr rcx, 0x3c
    rcx = t19;

    // 0x1417cdb03: mov r10, r8
    r10 = v3170;

    // 0x1417cdb06: shr r10, 0x20
    r10 = t20;

    // 0x1417cdb0a: shr r10, cl
    r10 = t21;

    // 0x1417cdb17: xor rcx, rsi
    rcx = t22;

    // 0x1417cdb1e: xor r10, r8
    r10 = t23;

    // 0x1417cdb21: imul r10, rax
    r10 = t24;

    // 0x1417cdb25: xor r10, r12
    r10 = t25;

    // 0x1417cdb32: xor r9, r10
    r9 = t26;

    // 0x1417cdb43: mov rsi, rdi
    rsi = v3028;

    // 0x1417cdb46: xor rsi, rax
    rsi = t27;

    // 0x1417cdb49: imul rsi, rax
    rsi = t28;

    // 0x1417cdb4d: mov rcx, rsi
    rcx = v3268;

    // 0x1417cdb50: shr rcx, 0x3c
    rcx = t29;

    // 0x1417cdb54: mov r8, rsi
    r8 = v3268;

    // 0x1417cdb57: shr r8, 0x20
    r8 = t30;

    // 0x1417cdb5b: shr r8, cl
    r8 = t31;

    // 0x1417cdb5e: xor r8, rsi
    r8 = t32;

    // 0x1417cdb61: imul r8, rax
    r8 = t33;

    // 0x1417cdb65: xor r8, r12
    r8 = t34;

    // 0x1417cdb74: xor r10, r8
    r10 = t35;

    // 0x1417cdb77: sete al
    rax = t36;

    // 0x1417cdb7e: mov rbx, qword ptr [rbx + 0x88]
    rbx = v2058;

    // 0x1417cdb8f: mov r8, rbx
    r8 = v3344;

    // 0x1417cdb92: xor r8, rsi
    r8 = t37;

    // 0x1417cdb95: imul r8, rsi
    r8 = t38;

    // 0x1417cdb99: mov rcx, r8
    rcx = v3357;

    // 0x1417cdb9c: shr rcx, 0x3c
    rcx = t39;

    // 0x1417cdba0: mov rax, r8
    rax = v3357;

    // 0x1417cdba3: shr rax, 0x20
    rax = t40;

    // 0x1417cdba7: shr rax, cl
    rax = t41;

    // 0x1417cdbaa: xor rax, r8
    rax = t42;

    // 0x1417cdbb7: mov r14, rbx
    r14 = v3344;

    // 0x1417cdbba: xor r14, r8
    r14 = t43;

    // 0x1417cdbbd: imul r14, r8
    r14 = t44;

    // 0x1417cdbc1: mov rcx, r14
    rcx = v3404;

    // 0x1417cdbc4: shr rcx, 0x3c
    rcx = t45;

    // 0x1417cdbc8: mov rdi, r14
    rdi = v3404;

    // 0x1417cdbcb: shr rdi, 0x20
    rdi = t46;

    // 0x1417cdbcf: shr rdi, cl
    rdi = t47;

    // 0x1417cdbd2: imul rax, rsi
    rax = t48;

    // 0x1417cdbd6: xor rdi, r14
    rdi = t49;

    // 0x1417cdbd9: imul rdi, r8
    rdi = t50;

    // 0x1417cdbdd: xor rax, rdi
    rax = t51;

    // 0x1417cdbea: mov r8, rbx
    r8 = v3344;

    // 0x1417cdbed: xor r8, rsi
    r8 = t52;

    // 0x1417cdbf0: imul r8, rsi
    r8 = t53;

    // 0x1417cdbf4: mov rcx, r8
    rcx = v3466;

    // 0x1417cdbf7: shr rcx, 0x3c
    rcx = t54;

    // 0x1417cdbfb: mov r14, r8
    r14 = v3466;

    // 0x1417cdbfe: shr r14, 0x20
    r14 = t55;

    // 0x1417cdc02: shr r14, cl
    r14 = t56;

    // 0x1417cdc0f: xor rcx, rax
    rcx = t57;

    // 0x1417cdc12: xor r14, r8
    r14 = t58;

    // 0x1417cdc15: imul r14, rsi
    r14 = t59;

    // 0x1417cdc19: xor r14, rdi
    r14 = t60;

    // 0x1417cdc2a: xor rax, r14
    rax = t61;

    // 0x1417cdc2d: or rax, rcx
    rax = t62;

    // 0x1417cdc3a: mov r8, rbx
    r8 = v3344;

    // 0x1417cdc3d: xor r8, rsi
    r8 = t63;

    // 0x1417cdc40: imul r8, rsi
    r8 = t64;

    // 0x1417cdc44: mov rcx, r8
    rcx = v3560;

    // 0x1417cdc47: shr rcx, 0x3c
    rcx = t65;

    // 0x1417cdc4b: mov r14, r8
    r14 = v3560;

    // 0x1417cdc4e: shr r14, 0x20
    r14 = t66;

    // 0x1417cdc52: shr r14, cl
    r14 = t67;

    // 0x1417cdc55: xor r14, r8
    r14 = t68;

    // 0x1417cdc58: imul r14, rsi
    r14 = t69;

    // 0x1417cdc5c: xor r14, rdi
    r14 = t70;

    // 0x1417cdc69: xor rcx, r14
    rcx = t71;

    // 0x1417cdc6c: mov rsi, r15
    rsi = v2926;

    // 0x1417cdc76: or rcx, rax
    rcx = t72;

    // 0x1417cdc7e: sete al
    rax = t73;

    // 0x1417cdc81: and eax, esi
    rax = t74;

    // 0x1417cdca3: mov r14, rbx
    r14 = v3344;

    // 0x1417cdca6: xor r14, r8
    r14 = t75;

    // 0x1417cdca9: imul r14, r8
    r14 = t76;

    // 0x1417cdcad: mov rcx, r14
    rcx = v3696;

    // 0x1417cdcb0: shr rcx, 0x3c
    rcx = t77;

    // 0x1417cdcb4: mov rsi, r14
    rsi = v3696;

    // 0x1417cdcb7: shr rsi, 0x20
    rsi = t78;

    // 0x1417cdcbb: shr rsi, cl
    rsi = t79;

    // 0x1417cdcbe: xor rsi, r14
    rsi = t80;

    // 0x1417cdcc1: imul rsi, r8
    rsi = t81;

    // 0x1417cdccf: mov r8, rbx
    r8 = v3344;

    // 0x1417cdcd2: xor r8, r14
    r8 = t82;

    // 0x1417cdcd5: imul r8, r14
    r8 = t83;

    // 0x1417cdcd9: mov rcx, r8
    rcx = v3747;

    // 0x1417cdcdc: shr rcx, 0x3c
    rcx = t84;

    // 0x1417cdce0: mov rdi, r8
    rdi = v3747;

    // 0x1417cdce3: shr rdi, 0x20
    rdi = t85;

    // 0x1417cdce7: shr rdi, cl
    rdi = t86;

    // 0x1417cdcea: xor rdi, r8
    rdi = t87;

    // 0x1417cdced: imul rdi, r14
    rdi = t88;

    // 0x1417cdcf1: xor rsi, rdi
    rsi = t89;

    // 0x1417cdcfe: mov r13, rbx
    r13 = v3344;

    // 0x1417cdd01: xor r13, r8
    r13 = t90;

    // 0x1417cdd04: imul r13, r8
    r13 = t91;

    // 0x1417cdd08: mov rcx, r13
    rcx = v3805;

    // 0x1417cdd0b: shr rcx, 0x3c
    rcx = t92;

    // 0x1417cdd0f: mov r14, r13
    r14 = v3805;

    // 0x1417cdd12: shr r14, 0x20
    r14 = t93;

    // 0x1417cdd16: shr r14, cl
    r14 = t94;

    // 0x1417cdd23: xor rcx, rsi
    rcx = t95;

    // 0x1417cdd26: xor r14, r13
    r14 = t96;

    // 0x1417cdd29: imul r14, r8
    r14 = t97;

    // 0x1417cdd2d: xor r14, rdi
    r14 = t98;

    // 0x1417cdd41: xor rsi, r14
    rsi = t99;

    // 0x1417cdd44: or rsi, rcx
    rsi = t100;

    // 0x1417cdd51: mov r14, rbx
    r14 = v3344;

    // 0x1417cdd54: xor r14, r8
    r14 = t101;

    // 0x1417cdd57: imul r14, r8
    r14 = t102;

    // 0x1417cdd5b: mov rcx, r14
    rcx = v3899;

    // 0x1417cdd5e: shr rcx, 0x3c
    rcx = t103;

    // 0x1417cdd62: mov r13, r14
    r13 = v3899;

    // 0x1417cdd65: shr r13, 0x20
    r13 = t104;

    // 0x1417cdd69: shr r13, cl
    r13 = t105;

    // 0x1417cdd6c: xor r13, r14
    r13 = t106;

    // 0x1417cdd6f: imul r13, r8
    r13 = t107;

    // 0x1417cdd73: xor r13, rdi
    r13 = t108;

    // 0x1417cdd80: xor rcx, r13
    rcx = t109;

    // 0x1417cdd89: or rcx, rsi
    rcx = t110;

    // 0x1417cdd91: sete cl
    rcx = t111;

    // 0x1417cddad: mov r8, qword ptr [rbp - 0x50]
    r8 = v3648;

    // 0x1417cddb1: or r8, rsi
    r8 = t112;

    // 0x1417cddbb: mov rsi, rcx
    rsi = v3975;

    // 0x1417cddbe: or rsi, rax
    rsi = v3993;

    // 0x1417cddc1: or rsi, r8
    rsi = v4021;

    // 0x1417cddc4: mov rdi, rsi
    rdi = v4048;

    // 0x1417cddd5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x1417cdde4: or r10, r9
    r10 = t113;

    // 0x1417cdde7: or r10, qword ptr [rbp - 0x10]
    r10 = t114;

    // 0x1417cddeb: setne al
    rax = t115;

    // 0x1417cddee: or al, cl
    rax = t115;

    // 0x1417cddf0: movzx ecx, al
    rcx = t116;

    // 0x1417cddf5: or rcx, rdi
    rcx = v4055;

    // 0x1417cde09: imul rax, rcx
    rax = t117;

    // 0x1417cde17: add rcx, rax
    rcx = t118;

    // 0x1417cde1a: mov r15, rcx
    r15 = v4166;

    // 0x1417cde47: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2850;

    // 0x1417cde4e: imul rcx, r14
    rcx = v4204;

    // 0x1417cde65: mov r8, qword ptr [rbp - 0x90]
    r8 = v2865;

    // 0x1417cde72: mov r11, qword ptr [rbp - 0x18]
    r11 = v2926;

    // 0x1417cde76: imul rax, r11
    rax = v4236;

    // 0x1417cdeae: imul rcx, r14
    rcx = v4315;

    // 0x1417cdebc: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x1417cdec0: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x1417cdeda: imul rsi, r11
    rsi = v4359;

    // 0x1417cdef8: mov rax, rdx
    rax = v2792;

    // 0x1417cdf2f: mov rdi, rdx
    rdi = v4465;

    // 0x1417cdf32: imul rax, r14
    rax = v4447;

    // 0x1417cdf36: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x1417cdf47: mov rsi, rcx
    rsi = v4479;

    // 0x1417cdf4a: mov r10, rcx
    r10 = v4479;

    // 0x1417cdf4d: xor rsi, rdx
    rsi = v4481;

    // 0x1417cdf54: mov rcx, rsi
    rcx = v4494;

    // 0x1417cdf5b: mov r8, rsi
    r8 = v4494;

    // 0x1417cdf76: mov r11, r8
    r11 = v4549;

    // 0x1417cdf83: mov rsi, r10
    rsi = v4485;

    // 0x1417cdf86: mov rdx, r10
    rdx = v4485;

    // 0x1417cdf89: xor rsi, rdi
    rsi = v4555;

    // 0x1417cdf90: mov rcx, rsi
    rcx = v4568;

    // 0x1417cdf97: mov rax, rsi
    rax = v4568;

    // 0x1417cdfae: xor r10, r8
    r10 = v4604;

    // 0x1417cdfb5: mov rcx, r10
    rcx = v4613;

    // 0x1417cdfbc: mov rsi, r10
    rsi = v4613;

    // 0x1417cdfde: mov r8, rdx
    r8 = v4559;

    // 0x1417cdfe1: mov rdi, rdx
    rdi = v4559;

    // 0x1417cdfeb: xor r8, r9
    r8 = v4664;

    // 0x1417cdff2: mov rcx, r8
    rcx = v4688;

    // 0x1417cdff9: mov r10, r8
    r10 = v4688;

    // 0x1417ce017: imul r15, qword ptr [r13 + 0x158]
    r15 = t119;

    // 0x1417ce05f: xor rdi, r8
    rdi = v4812;

    // 0x1417ce066: mov rcx, rdi
    rcx = v4821;

    // 0x1417ce06d: mov r11, rdi
    r11 = v4821;

    // 0x1417ce0a0: mov rax, qword ptr [rbp - 0x28]
    rax = v2792;

    // 0x1417ce0b5: sub rdx, rsi
    rdx = v4924;

    // 0x1417ce0b8: imul rdx, rax
    rdx = v4926;

    // 0x1417ce0bc: mov rax, qword ptr [rbp - 0x20]
    rax = v3239;

    // 0x1417ce0c0: or rax, qword ptr [rbp - 0x10]
    rax = t120;

    // 0x1417ce0c4: mov rax, r13
    rax = v4337;

    // 0x1417ce0c7: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x1417ce0d2: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1417ce0da: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1417ce0e6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1417ce0f1: mov r11, qword ptr [rax + 0x150]
    r11 = v2403;

    // 0x1417ce0f8: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1417ce110: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2999;

    // 0x1417ce118: sete al
    rax = t121;

    // 0x1417ce11b: and r14b, al
    r14 = t122;

    // 0x1417ce11e: movzx eax, r14b
    rax = t123;

    // 0x1417ce122: mov r10, qword ptr [rbp - 0x48]
    r10 = v3331;

    // 0x1417ce126: and r10d, eax
    r10 = t124;

    // 0x1417ce133: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3028;

    // 0x1417ce13a: xor r8, rax
    r8 = t125;

    // 0x1417ce13d: imul r8, rax
    r8 = t126;

    // 0x1417ce141: mov rcx, r8
    rcx = v5058;

    // 0x1417ce144: shr rcx, 0x3c
    rcx = t127;

    // 0x1417ce148: mov r9, r8
    r9 = v5058;

    // 0x1417ce14b: shr r9, 0x20
    r9 = t128;

    // 0x1417ce14f: shr r9, cl
    r9 = t129;

    // 0x1417ce152: xor r9, r8
    r9 = t130;

    // 0x1417ce155: imul r9, rax
    r9 = t131;

    // 0x1417ce159: xor r9, r12
    r9 = t132;

    // 0x1417ce160: add rdx, rsi
    rdx = v4934;

    // 0x1417ce163: mov rcx, r9
    rcx = v5098;

    // 0x1417ce166: sub rcx, rdx
    rcx = t133;

    // 0x1417ce173: add rax, rcx
    rax = t134;

    // 0x1417ce176: imul rax, r10
    rax = t135;

    // 0x1417ce184: mov r8, rbx
    r8 = v3344;

    // 0x1417ce187: xor r8, rsi
    r8 = t136;

    // 0x1417ce18a: imul r8, rsi
    r8 = t137;

    // 0x1417ce18e: mov rcx, r8
    rcx = v5159;

    // 0x1417ce191: shr rcx, 0x3c
    rcx = t138;

    // 0x1417ce195: mov r12, r8
    r12 = v5159;

    // 0x1417ce198: shr r12, 0x20
    r12 = t139;

    // 0x1417ce19c: shr r12, cl
    r12 = t140;

    // 0x1417ce19f: add rax, rdx
    rax = t141;

    // 0x1417ce1a2: xor r12, r8
    r12 = t142;

    // 0x1417ce1a5: imul r12, rsi
    r12 = t143;

    // 0x1417ce1a9: xor r12, qword ptr [rbp - 0x38]
    r12 = t144;

    // 0x1417ce1b7: sub rdx, rax
    rdx = t145;

    // 0x1417ce1ba: imul rdx, qword ptr [rbp - 0x88]
    rdx = v5216;

    // 0x1417ce1c2: sub r12, rax
    r12 = t146;

    // 0x1417ce1c5: sub r12, rdx
    r12 = t147;

    // 0x1417ce1d2: xor rbx, rsi
    rbx = t148;

    // 0x1417ce1d5: imul rbx, rsi
    rbx = t149;

    // 0x1417ce1d9: mov rcx, rbx
    rcx = v5253;

    // 0x1417ce1dc: shr rcx, 0x3c
    rcx = t150;

    // 0x1417ce1e0: mov r8, rbx
    r8 = v5253;

    // 0x1417ce1e3: shr r8, 0x20
    r8 = t151;

    // 0x1417ce1e7: shr r8, cl
    r8 = t152;

    // 0x1417ce1f4: add rcx, r12
    rcx = t153;

    // 0x1417ce1f7: xor r8, rbx
    r8 = t154;

    // 0x1417ce1fa: imul r8, rsi
    r8 = t155;

    // 0x1417ce1fe: xor r8, qword ptr [rbp - 0xb0]
    r8 = t156;

    // 0x1417ce209: imul rcx, qword ptr [rbp - 0x50]
    rcx = t157;

    // 0x1417ce20e: lea r14, [rdx + rcx]
    r14 = t158;

    // 0x1417ce212: add r14, rax
    r14 = t159;

    // 0x1417ce215: mov rsi, r8
    rsi = v5303;

    // 0x1417ce218: sub rsi, rax
    rsi = t160;

    // 0x1417ce21b: sub rsi, rdx
    rsi = t161;

    // 0x1417ce21e: sub rsi, rcx
    rsi = t162;

    // 0x1417ce22b: sub rax, r14
    rax = t163;

    // 0x1417ce22e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3993;

    // 0x1417ce236: sub rsi, rax
    rsi = v5353;

    // 0x1417ce243: add rcx, rsi
    rcx = t164;

    // 0x1417ce246: add r14, rdi
    r14 = t165;

    // 0x1417ce249: add r14, rax
    r14 = v5395;

    // 0x1417ce24c: mov r8, qword ptr [rbp - 0x70]
    r8 = v3975;

    // 0x1417ce254: add r14, rcx
    r14 = v5403;

    // 0x1417ce261: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x1417ce26a: mov rsi, rdx
    rsi = v5427;

    // 0x1417ce273: mov rdx, r15
    rdx = v5022;

    // 0x1417ce27b: mov r12, qword ptr [rbp - 0x18]
    r12 = v4962;

    // 0x1417ce27f: sub r12, rdx
    r12 = v5466;

    // 0x1417ce282: mov rsi, r12
    rsi = v5468;

    // 0x1417ce285: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4882;

    // 0x1417ce293: mov rdi, r15
    rdi = v5022;

    // 0x1417ce299: sub rdi, rdx
    rdi = v5501;

    // 0x1417ce2a0: sub rdi, rsi
    rdi = v5508;

    // 0x1417ce2a3: sub r12, rsi
    r12 = v5468;

    // 0x1417ce2ab: add rcx, rdi
    rcx = v5534;

    // 0x1417ce2ae: sub r12, rdi
    r12 = v5526;

    // 0x1417ce2b1: mov rdx, r10
    rdx = v5040;

    // 0x1417ce2b4: mov rdi, r10
    rdi = v5040;

    // 0x1417ce2b7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4048;

    // 0x1417ce2be: or rdi, rsi
    rdi = t166;

    // 0x1417ce2c5: imul r12, rdi
    r12 = t167;

    // 0x1417ce2c9: add r12, rcx
    r12 = v5578;

    // 0x1417ce2d7: or rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x1417ce2e2: or r10, rsi
    r10 = v5558;

    // 0x1417ce2e5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4975;

    // 0x1417ce2e9: sub rsi, r11
    rsi = t168;

    // 0x1417ce2ec: or r10, rdx
    r10 = t169;

    // 0x1417ce2f3: mov rdi, rdx
    rdi = v5554;

    // 0x1417ce2fa: imul rsi, r10
    rsi = t170;

    // 0x1417ce2fe: add rsi, r11
    rsi = t171;

    // 0x1417ce305: mov rdx, r13
    rdx = v4988;

    // 0x1417ce318: or rcx, r9
    rcx = v5371;

    // 0x1417ce31b: or rcx, r8
    rcx = v5411;

    // 0x1417ce31e: or rcx, qword ptr [rbp - 0x98]
    rcx = v4021;

    // 0x1417ce325: or rcx, rdi
    rcx = t172;

    // 0x1417ce328: imul rcx, rsi
    rcx = t173;

    // 0x1417ce339: add r12, rcx
    r12 = t174;

    // 0x1417ce33f: mov r11, r13
    r11 = v4988;

    // 0x1417ce35b: mov rcx, r15
    rcx = v5022;

    // 0x1417ce398: or rsi, r9
    rsi = v5923;

    // 0x1417ce39f: mov r9, r15
    r9 = v5022;

    // 0x1417ce401: or rcx, rax
    rcx = v6095;

    // 0x1417ce404: mov rsi, r15
    rsi = v5022;

    // 0x1417ce428: or rdx, rax
    rdx = v6147;

    // 0x1417ce432: mov rax, qword ptr [rbp - 0x10]
    rax = v4990;

    // 0x1417ce436: sub rax, rcx
    rax = v6174;

    // 0x1417ce43d: mov r11, qword ptr [rbp - 0x60]
    r11 = v4882;

    // 0x1417ce469: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4268;

    // 0x1417ce4a3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4387;

    // 0x1417ce4aa: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4523;

    // 0x1417ce4c4: lea r8, [rsi + r14 + 0x20d03]
    r8 = t175;

    // 0x1417ce4cc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x1417ce4d3: mov r10, qword ptr [rbp - 0x18]
    r10 = v5582;

    // 0x1417ce4db: mov r10, qword ptr [rbp - 0x20]
    r10 = v5678;

    // 0x1417ce4e7: mov r12, rdi
    r12 = v6349;

    // 0x1417ce503: or rdi, rdx
    rdi = v6428;

    // 0x1417ce506: sub rdi, rcx
    rdi = v6435;

    // 0x1417ce509: add rcx, rax
    rcx = v6197;

    // 0x1417ce50c: sub rdi, rax
    rdi = v6442;

    // 0x1417ce50f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6176;

    // 0x1417ce513: sub rdx, rax
    rdx = v6466;

    // 0x1417ce516: mov r10, qword ptr [rbp - 0x80]
    r10 = v4906;

    // 0x1417ce51e: add rcx, rdi
    rcx = v6478;

    // 0x1417ce521: sub rdx, rdi
    rdx = v6468;

    // 0x1417ce524: imul rdx, qword ptr [rbp - 0x28]
    rdx = t176;

    // 0x1417ce529: add rdx, rcx
    rdx = v6498;

    // 0x1417ce53e: mov r15, r11
    r15 = v6195;

    // 0x1417ce54f: add rax, rdx
    rax = v6529;

    // 0x1417ce552: mov rcx, r10
    rcx = v6476;

    // 0x1417ce555: imul rax, r10
    rax = v6531;

    // 0x1417ce559: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4559;

    // 0x1417ce580: add rdi, rbx
    rdi = v6545;

    // 0x1417ce591: add rcx, r10
    rcx = v6559;

    // 0x1417ce594: mov r13, qword ptr [rbp - 0x48]
    r13 = v5554;

    // 0x1417ce59c: add rdi, rcx
    rdi = v6587;

    // 0x1417ce59f: sub r10, rcx
    r10 = v6559;

    // 0x1417ce5b0: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4021;

    // 0x1417ce5bb: add rdi, rbx
    rdi = v6615;

    // 0x1417ce5be: add rcx, r10
    rcx = v6599;

    // 0x1417ce5c1: sub rcx, rbx
    rcx = v6627;

    // 0x1417ce5c4: sub r10, rbx
    r10 = v6599;

    // 0x1417ce5c7: mov r14, qword ptr [rbp - 0x68]
    r14 = v3993;

    // 0x1417ce5cf: add rdi, rcx
    rdi = v6653;

    // 0x1417ce5d2: sub r10, rcx
    r10 = v6643;

    // 0x1417ce5d5: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3975;

    // 0x1417ce5dd: add r10, rdi
    r10 = v6657;

    // 0x1417ce5f2: imul rcx, qword ptr [rbp - 0x108]
    rcx = t177;

    // 0x1417ce5fa: imul rcx, qword ptr [rbp - 0x100]
    rcx = t178;

    // 0x1417ce602: add rcx, qword ptr [rbp - 0xa0]
    rcx = t179;

    // 0x1417ce611: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4737;

    // 0x1417ce620: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5005;

    // 0x1417ce627: sub rcx, r9
    rcx = v6740;

    // 0x1417ce62a: imul rcx, qword ptr [rbp - 0x30]
    rcx = t180;

    // 0x1417ce62f: add rcx, r9
    rcx = v6750;

    // 0x1417ce63a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4768;

    // 0x1417ce641: mov r9, qword ptr [rbp - 0x40]
    r9 = v5098;

    // 0x1417ce645: sub r9, rdi
    r9 = t181;

    // 0x1417ce652: add rcx, r9
    rcx = t182;

    // 0x1417ce655: imul rcx, r13
    rcx = t183;

    // 0x1417ce659: add rcx, rdi
    rcx = t184;

    // 0x1417ce666: sub rdi, rcx
    rdi = t185;

    // 0x1417ce669: mov r10, qword ptr [rbp - 0x88]
    r10 = v4006;

    // 0x1417ce670: imul rdi, r10
    rdi = v6809;

    // 0x1417ce674: mov r9, qword ptr [rbp - 0x38]
    r9 = v5303;

    // 0x1417ce678: sub r9, rcx
    r9 = t186;

    // 0x1417ce67b: add rcx, rdi
    rcx = t187;

    // 0x1417ce67e: sub r9, rdi
    r9 = t188;

    // 0x1417ce68b: sub rdi, rcx
    rdi = t189;

    // 0x1417ce692: sub r9, rdi
    r9 = v6841;

    // 0x1417ce695: mov r11, r9
    r11 = v6863;

    // 0x1417ce6a2: add r9, r11
    r9 = t190;

    // 0x1417ce6a5: add rcx, qword ptr [rbp - 0xc0]
    rcx = t191;

    // 0x1417ce6ac: add rcx, rdi
    rcx = v6883;

    // 0x1417ce6b9: add rdi, rcx
    rdi = t192;

    // 0x1417ce6c0: add rdi, r9
    rdi = v6901;

    // 0x1417ce6e9: imul rdi, r13
    rdi = t193;

    // 0x1417ce6ed: sub rdx, rdi
    rdx = t194;

    // 0x1417ce6fa: add r9, rdx
    r9 = t195;

    // 0x1417ce6fd: imul r9, r10
    r9 = v6970;

    // 0x1417ce701: sub rdx, r9
    rdx = t196;

    // 0x1417ce70e: add r10, rdx
    r10 = t197;

    // 0x1417ce711: imul r10, qword ptr [rbp - 0x50]
    r10 = t198;

    // 0x1417ce716: sub rdx, r10
    rdx = t199;

    // 0x1417ce723: add r11, rdx
    r11 = t200;

    // 0x1417ce72a: sub rdx, r11
    rdx = v7004;

    // 0x1417ce72d: add rdx, rsi
    rdx = t201;

    // 0x1417ce734: add rcx, qword ptr [rbp - 0x90]
    rcx = v2865;

    // 0x1417ce73e: add rcx, rdi
    rcx = t202;

    // 0x1417ce741: add rcx, r9
    rcx = t203;

    // 0x1417ce744: add rcx, r10
    rcx = t204;

    // 0x1417ce747: add rcx, r11
    rcx = v7078;

    // 0x1417ce74a: add rcx, rdx
    rcx = v7086;

    // 0x1417ce757: add rax, rcx
    rax = t205;

    // 0x1417ce75a: add rax, r8
    rax = t206;

    // 0x1417ce764: pop rbp
    rbp = v2057;

    // 0x14113e909: mov rbp, rsp
    rbp = v7133;

    // 0x14113e913: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14113e91b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14113e923: mov r8, qword ptr [r12 + 0x158]
    r8 = v6727;

    // 0x14113e92b: mov r10, qword ptr [r12 + 0x198]
    r10 = v6913;

    // 0x14113e943: seta r13b
    r13 = t207;

    // 0x14113e94b: mov rcx, rdx
    rcx = v7157;

    // 0x14113e94e: mov r9, rdx
    r9 = v7157;

    // 0x14113e965: xor rdx, r10
    rdx = t208;

    // 0x14113e968: add rdx, rcx
    rdx = t209;

    // 0x14113e975: add rsi, rdx
    rsi = t210;

    // 0x14113e978: imul rsi, r13
    rsi = t211;

    // 0x14113e98f: setb dil
    rdi = t212;

    // 0x14113e9a9: seta dil
    rdi = t213;

    // 0x14113e9ad: mov rbx, rdi
    rbx = v7296;

    // 0x14113e9be: xor rdx, r10
    rdx = t214;

    // 0x14113e9c1: mov rdi, r8
    rdi = v7159;

    // 0x14113e9c4: mov r14, r8
    r14 = v7159;

    // 0x14113e9ce: sub rdi, r11
    rdi = t215;

    // 0x14113e9d1: add rdi, rdx
    rdi = t216;

    // 0x14113e9de: add rsi, rdi
    rsi = t217;

    // 0x14113e9e1: imul rsi, rbx
    rsi = t218;

    // 0x14113e9ef: xor r8, r10
    r8 = t219;

    // 0x14113e9f2: add r8, rcx
    r8 = t220;

    // 0x14113e9f5: sub r8, rsi
    r8 = t221;

    // 0x14113ea02: add rdi, r8
    rdi = t222;

    // 0x14113ea13: xor rcx, r10
    rcx = t223;

    // 0x14113ea19: add rax, rcx
    rax = t224;

    // 0x14113ea26: add rdx, rax
    rdx = t225;

    // 0x14113ea33: xor rax, r10
    rax = t226;

    // 0x14113ea43: add rcx, rax
    rcx = t227;

    // 0x14113ea4a: mov rax, qword ptr [r12 + 0xf0]
    rax = v6679;

    // 0x14113ea5c: mov r10, rax
    r10 = v7484;

    // 0x14113ea5f: mov r15, rax
    r15 = v7484;

    // 0x14113ea62: xor r10, r8
    r10 = v7486;

    // 0x14113ea69: mov rcx, r10
    rcx = v7499;

    // 0x14113ea70: mov r9, r10
    r9 = v7499;

    // 0x14113ea84: mov rbx, rax
    rbx = v7484;

    // 0x14113ea87: xor rbx, r11
    rbx = v7528;

    // 0x14113ea8e: mov rcx, rbx
    rcx = v7539;

    // 0x14113ea95: mov rax, rbx
    rax = v7539;

    // 0x14113eac7: mov r10, r15
    r10 = v7490;

    // 0x14113eaca: xor r10, r9
    r10 = v7607;

    // 0x14113ead1: mov rcx, r10
    rcx = v7618;

    // 0x14113ead8: mov r11, r10
    r11 = v7618;

    // 0x14113eb03: mov r11, r15
    r11 = v7490;

    // 0x14113eb0d: xor r11, r10
    r11 = v7674;

    // 0x14113eb14: mov rcx, r11
    rcx = v7696;

    // 0x14113eb1b: mov rbx, r11
    rbx = v7696;

    // 0x14113eb40: add rsi, r10
    rsi = t228;

    // 0x14113eb4a: imul rdi, r13
    rdi = t229;

    // 0x14113eb4e: imul rdx, r13
    rdx = t230;

    // 0x14113eb68: mov r10, r15
    r10 = v7490;

    // 0x14113eb6b: xor r10, r9
    r10 = v7808;

    // 0x14113eb72: mov rcx, r10
    rcx = v7819;

    // 0x14113eb79: mov r11, r10
    r11 = v7819;

    // 0x14113eba4: mov r13, r12
    r13 = v6399;

    // 0x14113eba7: mov r12, rax
    r12 = v7880;

    // 0x14113ebb1: movzx r10d, r14b
    r10 = t231;

    // 0x14113ebbf: mov r9, r10
    r9 = v7904;

    // 0x14113ebc2: xor r9, rax
    r9 = t232;

    // 0x14113ebc5: imul r9, rax
    r9 = t233;

    // 0x14113ebc9: mov rcx, r9
    rcx = v7917;

    // 0x14113ebcc: shr rcx, 0x3c
    rcx = t234;

    // 0x14113ebd0: mov r11, r9
    r11 = v7917;

    // 0x14113ebd3: shr r11, 0x20
    r11 = t235;

    // 0x14113ebd7: shr r11, cl
    r11 = t236;

    // 0x14113ebe4: mov r14, r10
    r14 = v7904;

    // 0x14113ebe7: xor r14, rbx
    r14 = t237;

    // 0x14113ebea: imul r14, rbx
    r14 = t238;

    // 0x14113ebee: mov rcx, r14
    rcx = v7957;

    // 0x14113ebf1: shr rcx, 0x3c
    rcx = t239;

    // 0x14113ebf5: mov r15, r14
    r15 = v7957;

    // 0x14113ebf8: shr r15, 0x20
    r15 = t240;

    // 0x14113ebfc: shr r15, cl
    r15 = t241;

    // 0x14113ebff: xor r11, r9
    r11 = t242;

    // 0x14113ec02: imul r11, rax
    r11 = t243;

    // 0x14113ec06: xor r15, r14
    r15 = t244;

    // 0x14113ec09: imul r15, rbx
    r15 = t245;

    // 0x14113ec0d: xor r15, r11
    r15 = t246;

    // 0x14113ec1a: xor rax, r15
    rax = t247;

    // 0x14113ec27: mov rbx, r10
    rbx = v7904;

    // 0x14113ec2a: xor rbx, r9
    rbx = t248;

    // 0x14113ec2d: imul rbx, r9
    rbx = t249;

    // 0x14113ec31: mov rcx, rbx
    rcx = v8035;

    // 0x14113ec34: shr rcx, 0x3c
    rcx = t250;

    // 0x14113ec38: mov r14, rbx
    r14 = v8035;

    // 0x14113ec3b: shr r14, 0x20
    r14 = t251;

    // 0x14113ec3f: shr r14, cl
    r14 = t252;

    // 0x14113ec42: xor r14, rbx
    r14 = t253;

    // 0x14113ec45: imul r14, r9
    r14 = t254;

    // 0x14113ec49: xor r14, r11
    r14 = t255;

    // 0x14113ec56: xor rcx, r14
    rcx = t256;

    // 0x14113ec60: or rcx, rax
    rcx = t257;

    // 0x14113ec63: sete r14b
    r14 = t258;

    // 0x14113ec71: mov r9, r10
    r9 = v7904;

    // 0x14113ec74: xor r9, rax
    r9 = t259;

    // 0x14113ec77: imul r9, rax
    r9 = t260;

    // 0x14113ec7b: mov rcx, r9
    rcx = v8122;

    // 0x14113ec7e: shr rcx, 0x3c
    rcx = t261;

    // 0x14113ec82: mov rbx, r9
    rbx = v8122;

    // 0x14113ec85: shr rbx, 0x20
    rbx = t262;

    // 0x14113ec89: shr rbx, cl
    rbx = t263;

    // 0x14113ec8c: xor rbx, r9
    rbx = t264;

    // 0x14113ec8f: imul rbx, rax
    rbx = t265;

    // 0x14113ec93: xor rbx, r11
    rbx = t266;

    // 0x14113eca9: mov rax, qword ptr [r13]
    rax = v6347;

    // 0x14113ecb1: mov rax, qword ptr [r13 + 8]
    rax = v6362;

    // 0x14113ecb9: mov rax, qword ptr [r13 + 0x30]
    rax = v6375;

    // 0x14113ecc4: mov rax, qword ptr [r13 + 0x48]
    rax = v5759;

    // 0x14113eccf: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x14113ecd6: mov r9, qword ptr [r13 + 0xe8]
    r9 = v6502;

    // 0x14113ece4: mov rbx, qword ptr [r13 + 0x120]
    rbx = v2057;

    // 0x14113eceb: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x14113ecf9: mov r9, qword ptr [r13 + 0x170]
    r9 = v6754;

    // 0x14113ed0b: mov r9, qword ptr [rbp - 8]
    r9 = v7234;

    // 0x14113ed17: sete cl
    rcx = t267;

    // 0x14113ed1a: and ecx, r14d
    rcx = t268;

    // 0x14113ed1d: mov rsi, rcx
    rsi = v8303;

    // 0x14113ed31: xor r10, rdx
    r10 = t269;

    // 0x14113ed34: imul r10, rdx
    r10 = t270;

    // 0x14113ed38: mov rcx, r10
    rcx = v8332;

    // 0x14113ed3b: shr rcx, 0x3c
    rcx = t271;

    // 0x14113ed3f: mov r9, r10
    r9 = v8332;

    // 0x14113ed42: shr r9, 0x20
    r9 = t272;

    // 0x14113ed46: shr r9, cl
    r9 = t273;

    // 0x14113ed49: xor r9, r10
    r9 = t274;

    // 0x14113ed4c: imul r9, rdx
    r9 = t275;

    // 0x14113ed50: xor r9, r11
    r9 = t276;

    // 0x14113ed5a: mov rcx, r9
    rcx = v8372;

    // 0x14113ed5d: sub rcx, r8
    rcx = v8390;

    // 0x14113ed6a: add rdx, rcx
    rdx = t277;

    // 0x14113ed6d: imul rdx, rsi
    rdx = t278;

    // 0x14113ed71: add rdx, r8
    rdx = v8410;

    // 0x14113ed78: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7161;

    // 0x14113ed7c: mov r14, qword ptr [rbp - 0x10]
    r14 = v7296;

    // 0x14113ed80: and ecx, r14d
    rcx = t279;

    // 0x14113ed94: sub r13, rdx
    r13 = t280;

    // 0x14113ed97: imul r13, rcx
    r13 = t281;

    // 0x14113eda0: mov r10d, ebx
    r10 = t282;

    // 0x14113eda3: and r10d, edx
    r10 = t283;

    // 0x14113eda6: lea ecx, [rdi + rbx]
    rcx = t284;

    // 0x14113eda9: and ecx, edx
    rcx = t285;

    // 0x14113edab: mov r11, rbx
    r11 = v8264;

    // 0x14113edae: shr r11, 0x19
    r11 = t286;

    // 0x14113edb2: mov r8d, r11d
    r8 = t287;

    // 0x14113edb5: and r8d, edx
    r8 = t288;

    // 0x14113edb8: mov r9, rdi
    r9 = v8298;

    // 0x14113edd1: add r11d, edi
    r11 = t289;

    // 0x14113edd4: and edx, r11d
    rdx = t290;

    // 0x14113edd7: shl r11, 0x19
    r11 = t291;

    // 0x14113eddb: or rcx, r11
    rcx = t292;

    // 0x14113edde: mov r10, r9
    r10 = v8514;

    // 0x14113ede5: shr rbx, 0x32
    rbx = t293;

    // 0x14113ede9: add ebx, r10d
    rbx = t294;

    // 0x14113ee06: add edx, ebx
    rdx = t294;

    // 0x14113ee12: and rsi, rcx
    rsi = t295;

    // 0x14113ee15: shl rdx, 0x32
    rdx = t296;

    // 0x14113ee19: or rsi, rdx
    rsi = t297;

    // 0x14113ee26: mov rdi, rsi
    rdi = v8686;

    // 0x14113ee29: mov r9, rsi
    r9 = v8686;

    // 0x14113ee2c: xor rdi, rdx
    rdi = t298;

    // 0x14113ee2f: imul rdi, rdx
    rdi = t299;

    // 0x14113ee33: mov rcx, rdi
    rcx = v8706;

    // 0x14113ee36: shr rcx, 0x3c
    rcx = t300;

    // 0x14113ee3a: mov rsi, rdi
    rsi = v8706;

    // 0x14113ee3d: shr rsi, 0x20
    rsi = t301;

    // 0x14113ee41: shr rsi, cl
    rsi = t302;

    // 0x14113ee44: xor rsi, rdi
    rsi = t303;

    // 0x14113ee47: imul rsi, rdx
    rsi = t304;

    // 0x14113ee55: mov r8, r9
    r8 = v8697;

    // 0x14113ee58: xor r8, rdi
    r8 = t305;

    // 0x14113ee5b: imul r8, rdi
    r8 = t306;

    // 0x14113ee5f: mov rcx, r8
    rcx = v8757;

    // 0x14113ee62: shr rcx, 0x3c
    rcx = t307;

    // 0x14113ee66: mov rdx, r8
    rdx = v8757;

    // 0x14113ee69: shr rdx, 0x20
    rdx = t308;

    // 0x14113ee6d: shr rdx, cl
    rdx = t309;

    // 0x14113ee70: xor rdx, r8
    rdx = t310;

    // 0x14113ee73: imul rdx, rdi
    rdx = t311;

    // 0x14113ee77: xor rsi, rdx
    rsi = t312;

    // 0x14113ee86: xor rdi, rsi
    rdi = t313;

    // 0x14113ee89: setne cl
    rcx = t314;

    // 0x14113ee9a: mov r8, r9
    r8 = v8697;

    // 0x14113ee9d: xor r8, rsi
    r8 = t315;

    // 0x14113eea0: imul r8, rsi
    r8 = t316;

    // 0x14113eea4: mov rcx, r8
    rcx = v8844;

    // 0x14113eea7: shr rcx, 0x3c
    rcx = t317;

    // 0x14113eeab: mov r10, r8
    r10 = v8844;

    // 0x14113eeae: shr r10, 0x20
    r10 = t318;

    // 0x14113eeb2: shr r10, cl
    r10 = t319;

    // 0x14113eeb5: xor r10, r8
    r10 = t320;

    // 0x14113eeb8: imul r10, rsi
    r10 = t321;

    // 0x14113eebc: xor r10, rdx
    r10 = t322;

    // 0x14113eecb: xor rcx, r10
    rcx = t323;

    // 0x14113eece: setne sil
    rsi = t324;

    // 0x14113eed6: or rcx, rdi
    rcx = t325;

    // 0x14113eed9: sete bl
    rbx = t326;

    // 0x14113eeea: mov rdi, r9
    rdi = v8697;

    // 0x14113eeed: xor rdi, rsi
    rdi = t327;

    // 0x14113eef0: imul rdi, rsi
    rdi = t328;

    // 0x14113eef4: mov rcx, rdi
    rcx = v8951;

    // 0x14113eef7: shr rcx, 0x3c
    rcx = t329;

    // 0x14113eefb: mov r8, rdi
    r8 = v8951;

    // 0x14113eefe: shr r8, 0x20
    r8 = t330;

    // 0x14113ef02: shr r8, cl
    r8 = t331;

    // 0x14113ef05: xor r8, rdi
    r8 = t332;

    // 0x14113ef08: imul r8, rsi
    r8 = t333;

    // 0x14113ef0c: mov ecx, r14d
    rcx = t334;

    // 0x14113ef0f: and cl, bl
    rcx = t335;

    // 0x14113ef11: xor r8, rdx
    r8 = t336;

    // 0x14113ef23: setne dil
    rdi = t337;

    // 0x14113ef30: sete sil
    rsi = t338;

    // 0x14113ef34: movzx ecx, cl
    rcx = t339;

    // 0x14113ef37: and esi, ecx
    rsi = t340;

    // 0x14113ef39: mov r10, rsi
    r10 = v9047;

    // 0x14113ef4a: mov rdi, r9
    rdi = v8697;

    // 0x14113ef4d: xor rdi, rsi
    rdi = t341;

    // 0x14113ef50: imul rdi, rsi
    rdi = t342;

    // 0x14113ef54: mov rcx, rdi
    rcx = v9078;

    // 0x14113ef57: shr rcx, 0x3c
    rcx = t343;

    // 0x14113ef5b: mov r8, rdi
    r8 = v9078;

    // 0x14113ef5e: shr r8, 0x20
    r8 = t344;

    // 0x14113ef62: shr r8, cl
    r8 = t345;

    // 0x14113ef65: xor r8, rdi
    r8 = t346;

    // 0x14113ef68: imul r8, rsi
    r8 = t347;

    // 0x14113ef6c: xor r8, rdx
    r8 = t348;

    // 0x14113ef77: mov rbx, qword ptr [rbp - 8]
    rbx = v8414;

    // 0x14113ef7b: lea r9, [rbx + r13]
    r9 = t349;

    // 0x14113ef7f: mov rcx, r8
    rcx = v9118;

    // 0x14113ef82: sub rcx, r9
    rcx = t350;

    // 0x14113ef8f: add r12, rcx
    r12 = t351;

    // 0x14113ef9c: mov rdx, rax
    rdx = v8249;

    // 0x14113ef9f: xor rdx, r8
    rdx = t352;

    // 0x14113efa2: imul rdx, r8
    rdx = t353;

    // 0x14113efa6: mov rcx, rdx
    rcx = v9182;

    // 0x14113efa9: shr rcx, 0x3c
    rcx = t354;

    // 0x14113efad: mov rsi, rdx
    rsi = v9182;

    // 0x14113efb0: shr rsi, 0x20
    rsi = t355;

    // 0x14113efb4: shr rsi, cl
    rsi = t356;

    // 0x14113efb7: xor rsi, rdx
    rsi = t357;

    // 0x14113efc4: mov r14, rax
    r14 = v8249;

    // 0x14113efc7: xor r14, r11
    r14 = t358;

    // 0x14113efca: imul r14, r11
    r14 = t359;

    // 0x14113efce: mov rcx, r14
    rcx = v9229;

    // 0x14113efd1: shr rcx, 0x3c
    rcx = t360;

    // 0x14113efd5: mov rdx, r14
    rdx = v9229;

    // 0x14113efd8: shr rdx, 0x20
    rdx = t361;

    // 0x14113efdc: shr rdx, cl
    rdx = t362;

    // 0x14113efdf: imul rsi, r8
    rsi = t363;

    // 0x14113efe3: xor rdx, r14
    rdx = t364;

    // 0x14113efe6: imul rdx, r11
    rdx = t365;

    // 0x14113efea: xor rsi, rdx
    rsi = t366;

    // 0x14113eff7: mov r11, rax
    r11 = v8249;

    // 0x14113effa: xor r11, r8
    r11 = t367;

    // 0x14113effd: imul r11, r8
    r11 = t368;

    // 0x14113f001: mov rcx, r11
    rcx = v9291;

    // 0x14113f004: shr rcx, 0x3c
    rcx = t369;

    // 0x14113f008: mov r14, r11
    r14 = v9291;

    // 0x14113f00b: shr r14, 0x20
    r14 = t370;

    // 0x14113f00f: shr r14, cl
    r14 = t371;

    // 0x14113f01c: xor rcx, rsi
    rcx = t372;

    // 0x14113f01f: xor r14, r11
    r14 = t373;

    // 0x14113f022: imul r14, r8
    r14 = t374;

    // 0x14113f026: xor r14, rdx
    r14 = t375;

    // 0x14113f033: xor rsi, r14
    rsi = t376;

    // 0x14113f036: or rsi, rcx
    rsi = t377;

    // 0x14113f043: mov r11, rax
    r11 = v8249;

    // 0x14113f046: xor r11, r8
    r11 = t378;

    // 0x14113f049: imul r11, r8
    r11 = t379;

    // 0x14113f04d: mov rcx, r11
    rcx = v9374;

    // 0x14113f050: shr rcx, 0x3c
    rcx = t380;

    // 0x14113f054: mov r14, r11
    r14 = v9374;

    // 0x14113f057: shr r14, 0x20
    r14 = t381;

    // 0x14113f05b: shr r14, cl
    r14 = t382;

    // 0x14113f05e: xor r14, r11
    r14 = t383;

    // 0x14113f061: imul r14, r8
    r14 = t384;

    // 0x14113f065: xor r14, rdx
    r14 = t385;

    // 0x14113f072: xor rcx, r14
    rcx = t386;

    // 0x14113f075: imul r12, r10
    r12 = t387;

    // 0x14113f07b: or rcx, rsi
    rcx = t388;

    // 0x14113f07e: sete dil
    rdi = t389;

    // 0x14113f082: mov r11, rdi
    r11 = v9448;

    // 0x14113f08f: xor rax, rsi
    rax = t390;

    // 0x14113f092: imul rax, rsi
    rax = t391;

    // 0x14113f096: mov rcx, rax
    rcx = v9461;

    // 0x14113f099: shr rcx, 0x3c
    rcx = t392;

    // 0x14113f09d: mov r10, rax
    r10 = v9461;

    // 0x14113f0a0: shr r10, 0x20
    r10 = t393;

    // 0x14113f0a4: shr r10, cl
    r10 = t394;

    // 0x14113f0a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7465;

    // 0x14113f0ab: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7777;

    // 0x14113f0b7: and r11d, dword ptr [rbp - 0x10]
    r11 = t395;

    // 0x14113f0bb: mov r14, r11
    r14 = v9508;

    // 0x14113f0c2: xor r10, rax
    r10 = t396;

    // 0x14113f0c5: imul r10, rsi
    r10 = t397;

    // 0x14113f0c9: xor r10, rdx
    r10 = t398;

    // 0x14113f0cc: mov rax, r10
    rax = v9539;

    // 0x14113f0cf: sub rax, rbx
    rax = t399;

    // 0x14113f0d2: sub rax, r13
    rax = t400;

    // 0x14113f0d5: sub rax, r12
    rax = t401;

    // 0x14113f0e2: add r8, rax
    r8 = t402;

    // 0x14113f0ef: mov rax, r15
    rax = v8296;

    // 0x14113f0f2: xor rax, r11
    rax = v9582;

    // 0x14113f0f9: mov rcx, rax
    rcx = v9593;

    // 0x14113f100: mov rdx, rax
    rdx = v9593;

    // 0x14113f117: mov rax, r15
    rax = v8296;

    // 0x14113f11a: xor rax, rdi
    rax = v9629;

    // 0x14113f121: mov rcx, rax
    rcx = v9640;

    // 0x14113f128: mov rsi, rax
    rsi = v9640;

    // 0x14113f14a: mov rdi, r15
    rdi = v8296;

    // 0x14113f14d: xor rdi, rax
    rdi = v9691;

    // 0x14113f154: mov rcx, rdi
    rcx = v9702;

    // 0x14113f15b: mov r11, rdi
    r11 = v9702;

    // 0x14113f189: imul r8, r14
    r8 = t403;

    // 0x14113f18d: mov r13, qword ptr [rbp - 0x28]
    r13 = v7161;

    // 0x14113f191: mov edi, r13d
    rdi = t404;

    // 0x14113f194: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7180;

    // 0x14113f19b: and dil, r11b
    rdi = t405;

    // 0x14113f19e: add r9, r12
    r9 = t406;

    // 0x14113f1a1: add r9, r8
    r9 = t407;

    // 0x14113f1ae: sub rdx, r9
    rdx = t408;

    // 0x14113f1b1: movzx edi, dil
    rdi = t409;

    // 0x14113f1b5: imul rdx, rdi
    rdx = t410;

    // 0x14113f1b9: mov rbx, rdi
    rbx = v9813;

    // 0x14113f1cf: mov r14, r15
    r14 = v8296;

    // 0x14113f1d2: xor r14, rdi
    r14 = v9837;

    // 0x14113f1d9: mov rcx, r14
    rcx = v9848;

    // 0x14113f1e0: mov r11, r14
    r11 = v9848;

    // 0x14113f21b: mov rdi, r15
    rdi = v8296;

    // 0x14113f21e: xor rdi, rax
    rdi = v9918;

    // 0x14113f225: mov rcx, rdi
    rcx = v9929;

    // 0x14113f22c: mov r11, rdi
    r11 = v9929;

    // 0x14113f240: sub r11, qword ptr [rbp - 8]
    r11 = t411;

    // 0x14113f244: sub r11, qword ptr [rbp - 0x30]
    r11 = t412;

    // 0x14113f248: sub r11, r12
    r11 = t413;

    // 0x14113f24b: sub r11, r8
    r11 = t414;

    // 0x14113f24e: sub r11, rdx
    r11 = t415;

    // 0x14113f25b: add rax, r11
    rax = t416;

    // 0x14113f25e: mov r11, qword ptr [rbp - 0x70]
    r11 = v8197;

    // 0x14113f262: add r9, r11
    r9 = t417;

    // 0x14113f265: add r9, rdx
    r9 = t418;

    // 0x14113f272: add rdx, r9
    rdx = t419;

    // 0x14113f27d: add rdx, rax
    rdx = v10046;

    // 0x14113f280: xor r13b, 0xfa
    r13 = t420;

    // 0x14113f284: add r13b, 0xe1
    r13 = t421;

    // 0x14113f288: mov rsi, r15
    rsi = v8296;

    // 0x14113f28b: mov ecx, r13d
    rcx = t422;

    // 0x14113f291: mov rax, qword ptr [rbp - 0x80]
    rax = v8210;

    // 0x14113f295: sub rsi, rax
    rsi = t423;

    // 0x14113f298: or r14, rbx
    r14 = v9819;

    // 0x14113f29b: mov r12, rbx
    r12 = v9819;

    // 0x14113f29e: imul rsi, r14
    rsi = t424;

    // 0x14113f2a2: add rsi, rax
    rsi = t425;

    // 0x14113f2a5: mov r13, qword ptr [rbp - 0x78]
    r13 = v7887;

    // 0x14113f2b1: mov r9, qword ptr [rbp - 0x88]
    r9 = v8266;

    // 0x14113f2b8: mov rcx, r9
    rcx = v10159;

    // 0x14113f2bb: mov rax, qword ptr [rbp - 0x90]
    rax = v8223;

    // 0x14113f2c2: sub rcx, rax
    rcx = t426;

    // 0x14113f2c5: imul rcx, r14
    rcx = t427;

    // 0x14113f2c9: add rcx, rax
    rcx = t428;

    // 0x14113f2d0: mov rsi, r15
    rsi = v8296;

    // 0x14113f2d3: mov rax, qword ptr [rbp - 0x98]
    rax = v8236;

    // 0x14113f2da: or rsi, rax
    rsi = v10198;

    // 0x14113f2dd: lea rcx, [r15 + rax]
    rcx = v10198;

    // 0x14113f2e1: mov rdi, rcx
    rdi = v10207;

    // 0x14113f2f1: mov r8, rax
    r8 = v10198;

    // 0x14113f2f4: and r8, rsi
    r8 = t429;

    // 0x14113f2f7: and rdi, rsi
    rdi = t430;

    // 0x14113f2fe: shr rax, 0x29
    rax = t431;

    // 0x14113f305: or ebx, eax
    rbx = t432;

    // 0x14113f30a: adc r15d, eax
    r15 = t433;

    // 0x14113f313: sbb r15d, ebx
    r15 = t434;

    // 0x14113f316: shl r15, 0x29
    r15 = t435;

    // 0x14113f31a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8251;

    // 0x14113f321: sub rcx, rsi
    rcx = t436;

    // 0x14113f324: add rcx, r15
    rcx = t437;

    // 0x14113f327: imul rcx, r14
    rcx = t438;

    // 0x14113f32b: add rcx, rsi
    rcx = t439;

    // 0x14113f335: mov rax, qword ptr [rbp - 0x58]
    rax = v8820;

    // 0x14113f339: or rax, qword ptr [rbp - 0x40]
    rax = t440;

    // 0x14113f33d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7266;

    // 0x14113f344: mov r15, qword ptr [rbp - 0x18]
    r15 = v9508;

    // 0x14113f348: or rsi, r15
    rsi = t441;

    // 0x14113f34b: or rsi, r14
    rsi = t442;

    // 0x14113f34e: or rsi, qword ptr [rbp - 0x50]
    rsi = t443;

    // 0x14113f352: or rsi, rax
    rsi = t444;

    // 0x14113f35f: imul rcx, rsi
    rcx = t445;

    // 0x14113f363: mov rdi, rsi
    rdi = v10384;

    // 0x14113f370: add rsi, rcx
    rsi = t446;

    // 0x14113f38c: imul rcx, rdi
    rcx = t447;

    // 0x14113f39a: add rsi, rcx
    rsi = t448;

    // 0x14113f39d: imul rsi, r9
    rsi = t449;

    // 0x14113f3b2: mov rax, qword ptr [rbp - 0x48]
    rax = v8697;

    // 0x14113f3b6: imul rsi, rax
    rsi = t450;

    // 0x14113f3c4: imul rcx, rax
    rcx = t451;

    // 0x14113f3d2: imul rdi, rax
    rdi = t452;

    // 0x14113f3d6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7159;

    // 0x14113f3dd: sub rsi, r8
    rsi = t453;

    // 0x14113f3e0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8438;

    // 0x14113f3e7: imul rsi, r9
    rsi = t454;

    // 0x14113f3eb: add r8, rsi
    r8 = t455;

    // 0x14113f3ee: sub rcx, r8
    rcx = t456;

    // 0x14113f3f1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v9047;

    // 0x14113f3f5: imul rcx, rbx
    rcx = t457;

    // 0x14113f3f9: sub rdi, r8
    rdi = t458;

    // 0x14113f3fc: add r8, rcx
    r8 = t459;

    // 0x14113f3ff: sub rdi, rcx
    rdi = t460;

    // 0x14113f402: add rcx, rsi
    rcx = t461;

    // 0x14113f405: imul rdi, r15
    rdi = t462;

    // 0x14113f409: add r8, rdi
    r8 = t463;

    // 0x14113f40c: add rcx, rdi
    rcx = t464;

    // 0x14113f40f: neg rcx
    rcx = t465;

    // 0x14113f412: imul rcx, r14
    rcx = t466;

    // 0x14113f416: add rcx, r8
    rcx = t467;

    // 0x14113f420: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8279;

    // 0x14113f427: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8298;

    // 0x14113f42e: sub rsi, rcx
    rsi = t468;

    // 0x14113f431: imul rsi, r14
    rsi = t469;

    // 0x14113f435: add rsi, rcx
    rsi = t470;

    // 0x14113f449: add rax, qword ptr [rbp - 0xc8]
    rax = t471;

    // 0x14113f450: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8303;

    // 0x14113f457: imul rax, r8
    rax = t472;

    // 0x14113f465: sub rcx, rax
    rcx = t473;

    // 0x14113f468: imul rcx, r9
    rcx = t474;

    // 0x14113f46c: mov rdi, r11
    rdi = v10026;

    // 0x14113f46f: add rax, r11
    rax = t475;

    // 0x14113f472: add rax, rcx
    rax = t476;

    // 0x14113f47f: sub rcx, rax
    rcx = t477;

    // 0x14113f482: imul rcx, rbx
    rcx = t478;

    // 0x14113f486: add rcx, rax
    rcx = t479;

    // 0x14113f493: sub rax, rcx
    rax = t480;

    // 0x14113f4a0: add rsi, rcx
    rsi = t481;

    // 0x14113f4a3: imul rax, r15
    rax = t482;

    // 0x14113f4a7: add rsi, rax
    rsi = t483;

    // 0x14113f4bb: add rax, rdi
    rax = t484;

    // 0x14113f4be: add rax, r10
    rax = t485;

    // 0x14113f4c1: imul rax, r15
    rax = t486;

    // 0x14113f4cf: add rcx, rax
    rcx = t487;

    // 0x14113f4e3: add rax, rdi
    rax = t488;

    // 0x14113f4e6: add rax, qword ptr [rbp - 0x68]
    rax = t489;

    // 0x14113f4fb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7880;

    // 0x14113f51e: add rcx, rsi
    rcx = v10830;

    // 0x14113f521: imul rcx, r8
    rcx = t490;

    // 0x14113f525: sub rsi, rcx
    rsi = t491;

    // 0x14113f532: add rdi, rsi
    rdi = t492;

    // 0x14113f535: imul rdi, r9
    rdi = t493;

    // 0x14113f539: sub rsi, rdi
    rsi = t494;

    // 0x14113f546: add r8, rsi
    r8 = t495;

    // 0x14113f549: imul r8, rbx
    r8 = t496;

    // 0x14113f54d: sub rsi, r8
    rsi = t497;

    // 0x14113f55a: add r9, rsi
    r9 = t498;

    // 0x14113f55d: imul r9, r15
    r9 = t499;

    // 0x14113f561: sub rsi, r9
    rsi = t500;

    // 0x14113f56e: add r10, rsi
    r10 = t501;

    // 0x14113f571: imul r10, r12
    r10 = t502;

    // 0x14113f575: sub rsi, r10
    rsi = t503;

    // 0x14113f582: add r11, rsi
    r11 = t504;

    // 0x14113f58a: add rax, qword ptr [rbp - 0xf8]
    rax = v7157;

    // 0x14113f591: add rax, rcx
    rax = t505;

    // 0x14113f594: add rax, rdi
    rax = t506;

    // 0x14113f597: add rax, r8
    rax = t507;

    // 0x14113f59a: add rax, r9
    rax = t508;

    // 0x14113f59d: add rax, r10
    rax = t509;

    // 0x14113f5a0: add rax, r11
    rax = v10994;

    // 0x14113f5a3: add rax, rdx
    rax = t510;

    // 0x14113f5b0: add rcx, rax
    rcx = t511;

    // 0x14113f5b3: mov r12, r13
    r12 = v10135;

    // 0x14113f5bd: pop rbp
    rbp = v7128;

    // 0x1403a32ce: mov rsp, r12
    rsp = v11028;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10127;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10177;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5759;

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
    r9 = v10331;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10409;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6708;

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
    rbx = v10440;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10577;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10612;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11062;

    // 0x14014ff7b: mov rax, rcx
    rax = v11056;

    // 0x14014ff88: mov r10, rsi
    r10 = v11190;

    // 0x14014ff8b: imul r10, r8
    r10 = t512;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11198;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t513;

    // 0x14014ff96: mov rcx, r10
    rcx = v11198;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t514;

    // 0x14014ff9d: shr rbx, cl
    rbx = t515;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11112;

    // 0x14014ffa3: xor rbx, r10
    rbx = t516;

    // 0x14014ffa6: imul rbx, r8
    rbx = t517;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t518;

    // 0x14014ffad: shl rax, 0x30
    rax = t519;

    // 0x14014ffb1: or rax, r9
    rax = t520;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t521;

    // 0x14014ffc9: neg rcx
    rcx = t522;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t523;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t524;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t525;

    // 0x14014fff8: imul rdx, rbx
    rdx = t526;

    // 0x140150003: sub r9, rdx
    r9 = t527;

    // 0x140150006: mov rdx, rax
    rdx = v11254;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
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
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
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
    *(uint8_t*)0x7fff001fee97 = t542;
    *(uint8_t*)0x7fff001fee96 = t543;
    *(uint8_t*)0x7fff001fee95 = t544;
    *(uint8_t*)0x7fff001fee94 = t545;
    *(uint8_t*)0x7fff001fee93 = t546;
    *(uint8_t*)0x7fff001fee92 = t547;
    *(uint8_t*)0x7fff001fee91 = t548;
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
    *(uint8_t*)0x7fff001feecf = t549;
    *(uint8_t*)0x7fff001feece = t550;
    *(uint8_t*)0x7fff001feecd = t551;
    *(uint8_t*)0x7fff001feecc = t552;
    *(uint8_t*)0x7fff001feecb = t553;
    *(uint8_t*)0x7fff001feeca = t554;
    *(uint8_t*)0x7fff001feec9 = t555;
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
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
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
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t570;
    *(uint8_t*)0x7fff001fef3e = t571;
    *(uint8_t*)0x7fff001fef3d = t572;
    *(uint8_t*)0x7fff001fef3c = t573;
    *(uint8_t*)0x7fff001fef3b = t574;
    *(uint8_t*)0x7fff001fef3a = t575;
    *(uint8_t*)0x7fff001fef39 = t576;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t577;
    *(uint8_t*)0x7fff001fef46 = t578;
    *(uint8_t*)0x7fff001fef45 = t579;
    *(uint8_t*)0x7fff001fef44 = t580;
    *(uint8_t*)0x7fff001fef43 = t581;
    *(uint8_t*)0x7fff001fef42 = t582;
    *(uint8_t*)0x7fff001fef41 = t583;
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
    *(uint8_t*)0x7fff001fef67 = t584;
    *(uint8_t*)0x7fff001fef66 = t585;
    *(uint8_t*)0x7fff001fef65 = t586;
    *(uint8_t*)0x7fff001fef64 = t587;
    *(uint8_t*)0x7fff001fef63 = t588;
    *(uint8_t*)0x7fff001fef62 = t589;
    *(uint8_t*)0x7fff001fef61 = t590;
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
    *(uint8_t*)0x7fff001fef97 = t591;
    *(uint8_t*)0x7fff001fef96 = t592;
    *(uint8_t*)0x7fff001fef95 = t593;
    *(uint8_t*)0x7fff001fef94 = t594;
    *(uint8_t*)0x7fff001fef93 = t595;
    *(uint8_t*)0x7fff001fef92 = t596;
    *(uint8_t*)0x7fff001fef91 = t597;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t598;
    *(uint8_t*)0x7fff001fef9e = t599;
    *(uint8_t*)0x7fff001fef9d = t600;
    *(uint8_t*)0x7fff001fef9c = t601;
    *(uint8_t*)0x7fff001fef9b = t602;
    *(uint8_t*)0x7fff001fef9a = t603;
    *(uint8_t*)0x7fff001fef99 = t604;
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
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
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

    // 0x1403b1ebd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419fff9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419fffb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417cd998: push rbp
    *(uint8_t*)0x7fff001fee37 = t584;
    *(uint8_t*)0x7fff001fee36 = t585;
    *(uint8_t*)0x7fff001fee35 = t586;
    *(uint8_t*)0x7fff001fee34 = t587;
    *(uint8_t*)0x7fff001fee33 = t588;
    *(uint8_t*)0x7fff001fee32 = t589;
    *(uint8_t*)0x7fff001fee31 = t590;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417cd9c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x618512f8eb5d8bd1;

    // 0x1417cd9ca: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1417cd9da: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x618512f8eb5d8bd2;

    // 0x1417cd9e3: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2850;

    // 0x1417cd9f2: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2865;

    // 0x1417cda27: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x40446529700475a0;

    // 0x1417cda36: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t612;
    *(uint8_t*)0x7fff001fed2e = t613;
    *(uint8_t*)0x7fff001fed2d = t614;
    *(uint8_t*)0x7fff001fed2c = t615;
    *(uint8_t*)0x7fff001fed2b = t616;
    *(uint8_t*)0x7fff001fed2a = t617;
    *(uint8_t*)0x7fff001fed29 = t618;
    *(uint64_t*)0x7fff001fed28 = v2928;

    // 0x1417cda6a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2999;

    // 0x1417cda9d: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1417cdaee: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t619;
    *(uint8_t*)0x7fff001fed96 = t620;
    *(uint8_t*)0x7fff001fed95 = t621;
    *(uint8_t*)0x7fff001fed94 = t622;
    *(uint8_t*)0x7fff001fed93 = t623;
    *(uint8_t*)0x7fff001fed92 = t624;
    *(uint8_t*)0x7fff001fed91 = t625;
    *(uint64_t*)0x7fff001fed90 = v3028;

    // 0x1417cdb1a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t626;
    *(uint8_t*)0x7fff001fee26 = t627;
    *(uint8_t*)0x7fff001fee25 = t628;
    *(uint8_t*)0x7fff001fee24 = t629;
    *(uint8_t*)0x7fff001fee23 = t630;
    *(uint8_t*)0x7fff001fee22 = t631;
    *(uint8_t*)0x7fff001fee21 = t632;
    *(uint64_t*)0x7fff001fee20 = v3201;

    // 0x1417cdb35: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t633;
    *(uint8_t*)0x7fff001fee16 = t634;
    *(uint8_t*)0x7fff001fee15 = t635;
    *(uint8_t*)0x7fff001fee14 = t636;
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint64_t*)0x7fff001fee10 = v3239;

    // 0x1417cdb7a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3331;

    // 0x1417cdc1c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t640;
    *(uint8_t*)0x7fff001fedfe = t641;
    *(uint8_t*)0x7fff001fedfd = t642;
    *(uint8_t*)0x7fff001fedfc = t643;
    *(uint8_t*)0x7fff001fedfb = t644;
    *(uint8_t*)0x7fff001fedfa = t645;
    *(uint8_t*)0x7fff001fedf9 = t646;
    *(uint64_t*)0x7fff001fedf8 = v3444;

    // 0x1417cdc6f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x1417cdc81: and eax, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1417cdc83: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t648;
    *(uint8_t*)0x7fff001fede6 = t649;
    *(uint8_t*)0x7fff001fede5 = t650;
    *(uint8_t*)0x7fff001fede4 = t651;
    *(uint8_t*)0x7fff001fede3 = t652;
    *(uint8_t*)0x7fff001fede2 = t653;
    *(uint8_t*)0x7fff001fede1 = t654;
    *(uint64_t*)0x7fff001fede0 = v3648;

    // 0x1417cdc93: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xda7bfbce6a9b2258;

    // 0x1417cdd30: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t655;
    *(uint8_t*)0x7fff001fed86 = t656;
    *(uint8_t*)0x7fff001fed85 = t657;
    *(uint8_t*)0x7fff001fed84 = t658;
    *(uint8_t*)0x7fff001fed83 = t659;
    *(uint8_t*)0x7fff001fed82 = t660;
    *(uint8_t*)0x7fff001fed81 = t661;
    *(uint64_t*)0x7fff001fed80 = v3783;

    // 0x1417cdd96: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3975;

    // 0x1417cdd9e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3993;

    // 0x1417cdda6: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4006;

    // 0x1417cddb4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t662;
    *(uint8_t*)0x7fff001fed9e = t663;
    *(uint8_t*)0x7fff001fed9d = t664;
    *(uint8_t*)0x7fff001fed9c = t665;
    *(uint8_t*)0x7fff001fed9b = t666;
    *(uint8_t*)0x7fff001fed9a = t667;
    *(uint8_t*)0x7fff001fed99 = t668;
    *(uint64_t*)0x7fff001fed98 = v4021;

    // 0x1417cddc7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t669;
    *(uint8_t*)0x7fff001fed7e = t670;
    *(uint8_t*)0x7fff001fed7d = t671;
    *(uint8_t*)0x7fff001fed7c = t672;
    *(uint8_t*)0x7fff001fed7b = t673;
    *(uint8_t*)0x7fff001fed7a = t674;
    *(uint8_t*)0x7fff001fed79 = t675;
    *(uint64_t*)0x7fff001fed78 = v4048;

    // 0x1417cdde1: mov dword ptr [rbp - 0x54], esi
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1417cddf0: movzx ecx, al
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x1417cddf8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t678;
    *(uint8_t*)0x7fff001fed36 = t679;
    *(uint8_t*)0x7fff001fed35 = t680;
    *(uint8_t*)0x7fff001fed34 = t681;
    *(uint8_t*)0x7fff001fed33 = t682;
    *(uint8_t*)0x7fff001fed32 = t683;
    *(uint8_t*)0x7fff001fed31 = t684;
    *(uint64_t*)0x7fff001fed30 = v4140;

    // 0x1417cde7d: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4268;

    // 0x1417cdee7: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v4387;

    // 0x1417cdefb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1417cdf68: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v4523;

    // 0x1417cdfe4: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4559;

    // 0x1417ce01f: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t685;
    *(uint8_t*)0x7fff001fed3e = t686;
    *(uint8_t*)0x7fff001fed3d = t687;
    *(uint8_t*)0x7fff001fed3c = t688;
    *(uint8_t*)0x7fff001fed3b = t689;
    *(uint8_t*)0x7fff001fed3a = t690;
    *(uint8_t*)0x7fff001fed39 = t691;
    *(uint64_t*)0x7fff001fed38 = v4737;

    // 0x1417ce039: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v4768;

    // 0x1417ce08b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc59390cb92cf58f1;

    // 0x1417ce098: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4882;

    // 0x1417ce0a7: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4906;

    // 0x1417ce0cb: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x1417ce0d6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t692;
    *(uint8_t*)0x7fff001fee1e = t693;
    *(uint8_t*)0x7fff001fee1d = t694;
    *(uint8_t*)0x7fff001fee1c = t695;
    *(uint8_t*)0x7fff001fee1b = t696;
    *(uint8_t*)0x7fff001fee1a = t697;
    *(uint8_t*)0x7fff001fee19 = t698;
    *(uint64_t*)0x7fff001fee18 = v4962;

    // 0x1417ce0de: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t699;
    *(uint8_t*)0x7fff001fee16 = t700;
    *(uint8_t*)0x7fff001fee15 = t701;
    *(uint8_t*)0x7fff001fee14 = t702;
    *(uint8_t*)0x7fff001fee13 = t703;
    *(uint8_t*)0x7fff001fee12 = t704;
    *(uint8_t*)0x7fff001fee11 = t705;
    *(uint64_t*)0x7fff001fee10 = v4975;

    // 0x1417ce0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t706;
    *(uint8_t*)0x7fff001fee26 = t707;
    *(uint8_t*)0x7fff001fee25 = t708;
    *(uint8_t*)0x7fff001fee24 = t709;
    *(uint8_t*)0x7fff001fee23 = t710;
    *(uint8_t*)0x7fff001fee22 = t711;
    *(uint8_t*)0x7fff001fee21 = t712;
    *(uint64_t*)0x7fff001fee20 = v4990;

    // 0x1417ce0ff: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t713;
    *(uint8_t*)0x7fff001fed56 = t714;
    *(uint8_t*)0x7fff001fed55 = t715;
    *(uint8_t*)0x7fff001fed54 = t716;
    *(uint8_t*)0x7fff001fed53 = t717;
    *(uint8_t*)0x7fff001fed52 = t718;
    *(uint8_t*)0x7fff001fed51 = t719;
    *(uint64_t*)0x7fff001fed50 = v5005;

    // 0x1417ce11e: movzx eax, r14b
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x1417ce126: and r10d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1417ce15c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t723;
    *(uint8_t*)0x7fff001fedf6 = t724;
    *(uint8_t*)0x7fff001fedf5 = t725;
    *(uint8_t*)0x7fff001fedf4 = t726;
    *(uint8_t*)0x7fff001fedf3 = t727;
    *(uint8_t*)0x7fff001fedf2 = t728;
    *(uint8_t*)0x7fff001fedf1 = t729;
    *(uint64_t*)0x7fff001fedf0 = v5098;

    // 0x1417ce205: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t730;
    *(uint8_t*)0x7fff001fedfe = t731;
    *(uint8_t*)0x7fff001fedfd = t732;
    *(uint8_t*)0x7fff001fedfc = t733;
    *(uint8_t*)0x7fff001fedfb = t734;
    *(uint8_t*)0x7fff001fedfa = t735;
    *(uint8_t*)0x7fff001fedf9 = t736;
    *(uint64_t*)0x7fff001fedf8 = v5303;

    // 0x1417ce2c1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t737;
    *(uint8_t*)0x7fff001fee0e = t738;
    *(uint8_t*)0x7fff001fee0d = t739;
    *(uint8_t*)0x7fff001fee0c = t740;
    *(uint8_t*)0x7fff001fee0b = t741;
    *(uint8_t*)0x7fff001fee0a = t742;
    *(uint8_t*)0x7fff001fee09 = t743;
    *(uint64_t*)0x7fff001fee08 = v5560;

    // 0x1417ce2cc: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t744;
    *(uint8_t*)0x7fff001fee1e = t745;
    *(uint8_t*)0x7fff001fee1d = t746;
    *(uint8_t*)0x7fff001fee1c = t747;
    *(uint8_t*)0x7fff001fee1b = t748;
    *(uint8_t*)0x7fff001fee1a = t749;
    *(uint8_t*)0x7fff001fee19 = t750;
    *(uint64_t*)0x7fff001fee18 = v5582;

    // 0x1417ce2ef: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t751;
    *(uint8_t*)0x7fff001fee06 = t752;
    *(uint8_t*)0x7fff001fee05 = t753;
    *(uint8_t*)0x7fff001fee04 = t754;
    *(uint8_t*)0x7fff001fee03 = t755;
    *(uint8_t*)0x7fff001fee02 = t756;
    *(uint8_t*)0x7fff001fee01 = t757;
    *(uint64_t*)0x7fff001fee00 = v5643;

    // 0x1417ce2f6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t758;
    *(uint8_t*)0x7fff001fedee = t759;
    *(uint8_t*)0x7fff001feded = t760;
    *(uint8_t*)0x7fff001fedec = t761;
    *(uint8_t*)0x7fff001fedeb = t762;
    *(uint8_t*)0x7fff001fedea = t763;
    *(uint8_t*)0x7fff001fede9 = t764;
    *(uint64_t*)0x7fff001fede8 = v5554;

    // 0x1417ce301: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t765;
    *(uint8_t*)0x7fff001fee16 = t766;
    *(uint8_t*)0x7fff001fee15 = t767;
    *(uint8_t*)0x7fff001fee14 = t768;
    *(uint8_t*)0x7fff001fee13 = t769;
    *(uint8_t*)0x7fff001fee12 = t770;
    *(uint8_t*)0x7fff001fee11 = t771;
    *(uint64_t*)0x7fff001fee10 = v5678;

    // 0x1417ce375: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1417ce37d: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1417ce3ac: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1417ce3b6: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1417ce3c7: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1417ce3d1: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffe8000;

    // 0x1417ce439: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t772;
    *(uint8_t*)0x7fff001fee26 = t773;
    *(uint8_t*)0x7fff001fee25 = t774;
    *(uint8_t*)0x7fff001fee24 = t775;
    *(uint8_t*)0x7fff001fee23 = t776;
    *(uint8_t*)0x7fff001fee22 = t777;
    *(uint8_t*)0x7fff001fee21 = t778;
    *(uint64_t*)0x7fff001fee20 = v6176;

    // 0x1417ce45c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1417ce487: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1417ce493: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1417ce4b1: mov qword ptr [r8 + r10], r15
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0x8b;
    *(uint8_t*)0x7fff001fed25 = 0xbc;
    *(uint8_t*)0x7fff001fed24 = 0x4d;
    *(uint8_t*)0x7fff001fed23 = 0x18;
    *(uint8_t*)0x7fff001fed22 = 0x25;
    *(uint8_t*)0x7fff001fed21 = 0x6;
    *(uint64_t*)0x7fff001fed20 = v6317;

    // 0x1417ce4b8: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1417ce4d0: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t779;
    *(uint8_t*)0x7fff001fee46 = t780;
    *(uint8_t*)0x7fff001fee45 = t781;
    *(uint8_t*)0x7fff001fee44 = t782;
    *(uint8_t*)0x7fff001fee43 = t783;
    *(uint8_t*)0x7fff001fee42 = t784;
    *(uint8_t*)0x7fff001fee41 = t785;
    *(uint64_t*)0x7fff001fee40 = v6347;

    // 0x1417ce4d7: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t786;
    *(uint8_t*)0x7fff001fee4e = t787;
    *(uint8_t*)0x7fff001fee4d = t788;
    *(uint8_t*)0x7fff001fee4c = t789;
    *(uint8_t*)0x7fff001fee4b = t790;
    *(uint8_t*)0x7fff001fee4a = t791;
    *(uint8_t*)0x7fff001fee49 = t792;
    *(uint64_t*)0x7fff001fee48 = v6362;

    // 0x1417ce4df: mov qword ptr [rdi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t793;
    *(uint8_t*)0x7fff001fee76 = t794;
    *(uint8_t*)0x7fff001fee75 = t795;
    *(uint8_t*)0x7fff001fee74 = t796;
    *(uint8_t*)0x7fff001fee73 = t797;
    *(uint8_t*)0x7fff001fee72 = t798;
    *(uint8_t*)0x7fff001fee71 = t799;
    *(uint64_t*)0x7fff001fee70 = v6375;

    // 0x1417ce4e3: mov qword ptr [rdi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t800;
    *(uint8_t*)0x7fff001fee8e = t801;
    *(uint8_t*)0x7fff001fee8d = t802;
    *(uint8_t*)0x7fff001fee8c = t803;
    *(uint8_t*)0x7fff001fee8b = t804;
    *(uint8_t*)0x7fff001fee8a = t805;
    *(uint8_t*)0x7fff001fee89 = t806;
    *(uint64_t*)0x7fff001fee88 = v5759;

    // 0x1417ce52c: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t807;
    *(uint8_t*)0x7fff001fef2e = t808;
    *(uint8_t*)0x7fff001fef2d = t809;
    *(uint8_t*)0x7fff001fef2c = t810;
    *(uint8_t*)0x7fff001fef2b = t811;
    *(uint8_t*)0x7fff001fef2a = t812;
    *(uint8_t*)0x7fff001fef29 = t813;
    *(uint64_t*)0x7fff001fef28 = v6502;

    // 0x1417ce5e0: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6679;

    // 0x1417ce609: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t814;
    *(uint8_t*)0x7fff001fef46 = t815;
    *(uint8_t*)0x7fff001fef45 = t816;
    *(uint8_t*)0x7fff001fef44 = t817;
    *(uint8_t*)0x7fff001fef43 = t818;
    *(uint8_t*)0x7fff001fef42 = t819;
    *(uint8_t*)0x7fff001fef41 = t820;
    *(uint64_t*)0x7fff001fef40 = v6708;

    // 0x1417ce618: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t821;
    *(uint8_t*)0x7fff001fef9e = t822;
    *(uint8_t*)0x7fff001fef9d = t823;
    *(uint8_t*)0x7fff001fef9c = t824;
    *(uint8_t*)0x7fff001fef9b = t825;
    *(uint8_t*)0x7fff001fef9a = t826;
    *(uint8_t*)0x7fff001fef99 = t827;
    *(uint64_t*)0x7fff001fef98 = v6727;

    // 0x1417ce632: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t828;
    *(uint8_t*)0x7fff001fefb6 = t829;
    *(uint8_t*)0x7fff001fefb5 = t830;
    *(uint8_t*)0x7fff001fefb4 = t831;
    *(uint8_t*)0x7fff001fefb3 = t832;
    *(uint8_t*)0x7fff001fefb2 = t833;
    *(uint8_t*)0x7fff001fefb1 = t834;
    *(uint64_t*)0x7fff001fefb0 = v6754;

    // 0x1417ce6c3: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t835;
    *(uint8_t*)0x7fff001fefde = t836;
    *(uint8_t*)0x7fff001fefdd = t837;
    *(uint8_t*)0x7fff001fefdc = t838;
    *(uint8_t*)0x7fff001fefdb = t839;
    *(uint8_t*)0x7fff001fefda = t840;
    *(uint8_t*)0x7fff001fefd9 = t841;
    *(uint64_t*)0x7fff001fefd8 = v6913;

    // 0x14113e908: push rbp
    *(uint8_t*)0x7fff001fee37 = t842;
    *(uint8_t*)0x7fff001fee36 = t843;
    *(uint8_t*)0x7fff001fee35 = t844;
    *(uint8_t*)0x7fff001fee34 = t845;
    *(uint8_t*)0x7fff001fee33 = t846;
    *(uint8_t*)0x7fff001fee32 = t847;
    *(uint8_t*)0x7fff001fee31 = t848;
    *(uint64_t*)0x7fff001fee30 = v7128;

    // 0x14113e940: cmp r10, rcx
    *(bytes<0>*)<sym> = t849;

    // 0x14113e951: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v7157;

    // 0x14113e97c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t850;
    *(uint8_t*)0x7fff001fee2e = t851;
    *(uint8_t*)0x7fff001fee2d = t852;
    *(uint8_t*)0x7fff001fee2c = t853;
    *(uint8_t*)0x7fff001fee2b = t854;
    *(uint8_t*)0x7fff001fee2a = t855;
    *(uint8_t*)0x7fff001fee29 = t856;
    *(uint64_t*)0x7fff001fee28 = v7234;

    // 0x14113e98c: cmp r10, rdx
    *(bytes<0>*)<sym> = t857;

    // 0x14113e993: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7266;

    // 0x14113e9a6: cmp r10, rdx
    *(bytes<0>*)<sym> = t858;

    // 0x14113e9b0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7296;

    // 0x14113e9c7: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t859;
    *(uint8_t*)0x7fff001fed5e = t860;
    *(uint8_t*)0x7fff001fed5d = t861;
    *(uint8_t*)0x7fff001fed5c = t862;
    *(uint8_t*)0x7fff001fed5b = t863;
    *(uint8_t*)0x7fff001fed5a = t864;
    *(uint8_t*)0x7fff001fed59 = t865;
    *(uint64_t*)0x7fff001fed58 = v7159;

    // 0x14113ea0f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t866;
    *(uint8_t*)0x7fff001fee0e = t867;
    *(uint8_t*)0x7fff001fee0d = t868;
    *(uint8_t*)0x7fff001fee0c = t869;
    *(uint8_t*)0x7fff001fee0b = t870;
    *(uint8_t*)0x7fff001fee0a = t871;
    *(uint8_t*)0x7fff001fee09 = t872;
    *(uint64_t*)0x7fff001fee08 = v7161;

    // 0x14113ea46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t873;
    *(uint8_t*)0x7fff001fee1e = t874;
    *(uint8_t*)0x7fff001fee1d = t875;
    *(uint8_t*)0x7fff001fee1c = t876;
    *(uint8_t*)0x7fff001fee1b = t877;
    *(uint8_t*)0x7fff001fee1a = t878;
    *(uint8_t*)0x7fff001fee19 = t879;
    *(uint64_t*)0x7fff001fee18 = v7465;

    // 0x14113eb06: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7490;

    // 0x14113eb43: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7180;

    // 0x14113eb52: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t880;
    *(uint8_t*)0x7fff001fedd6 = t881;
    *(uint8_t*)0x7fff001fedd5 = t882;
    *(uint8_t*)0x7fff001fedd4 = t883;
    *(uint8_t*)0x7fff001fedd3 = t884;
    *(uint8_t*)0x7fff001fedd2 = t885;
    *(uint8_t*)0x7fff001fedd1 = t886;
    *(uint64_t*)0x7fff001fedd0 = v7777;

    // 0x14113eb97: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff2b640eeede6be0;

    // 0x14113ebaa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7880;

    // 0x14113ebb1: movzx r10d, r14b
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x14113eca2: cmp rbx, rax
    *(bytes<0>*)<sym> = t889;

    // 0x14113eca5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v7887;

    // 0x14113ecad: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t890;
    *(uint8_t*)0x7fff001fedc6 = t891;
    *(uint8_t*)0x7fff001fedc5 = t892;
    *(uint8_t*)0x7fff001fedc4 = t893;
    *(uint8_t*)0x7fff001fedc3 = t894;
    *(uint8_t*)0x7fff001fedc2 = t895;
    *(uint8_t*)0x7fff001fedc1 = t896;
    *(uint64_t*)0x7fff001fedc0 = v8197;

    // 0x14113ecb5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t897;
    *(uint8_t*)0x7fff001fedb6 = t898;
    *(uint8_t*)0x7fff001fedb5 = t899;
    *(uint8_t*)0x7fff001fedb4 = t900;
    *(uint8_t*)0x7fff001fedb3 = t901;
    *(uint8_t*)0x7fff001fedb2 = t902;
    *(uint8_t*)0x7fff001fedb1 = t903;
    *(uint64_t*)0x7fff001fedb0 = v8210;

    // 0x14113ecbd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t904;
    *(uint8_t*)0x7fff001feda6 = t905;
    *(uint8_t*)0x7fff001feda5 = t906;
    *(uint8_t*)0x7fff001feda4 = t907;
    *(uint8_t*)0x7fff001feda3 = t908;
    *(uint8_t*)0x7fff001feda2 = t909;
    *(uint8_t*)0x7fff001feda1 = t910;
    *(uint64_t*)0x7fff001feda0 = v8223;

    // 0x14113ecc8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t911;
    *(uint8_t*)0x7fff001fed9e = t912;
    *(uint8_t*)0x7fff001fed9d = t913;
    *(uint8_t*)0x7fff001fed9c = t914;
    *(uint8_t*)0x7fff001fed9b = t915;
    *(uint8_t*)0x7fff001fed9a = t916;
    *(uint8_t*)0x7fff001fed99 = t917;
    *(uint64_t*)0x7fff001fed98 = v8236;

    // 0x14113ecdd: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t918;
    *(uint8_t*)0x7fff001fed8e = t919;
    *(uint8_t*)0x7fff001fed8d = t920;
    *(uint8_t*)0x7fff001fed8c = t921;
    *(uint8_t*)0x7fff001fed8b = t922;
    *(uint8_t*)0x7fff001fed8a = t923;
    *(uint8_t*)0x7fff001fed89 = t924;
    *(uint64_t*)0x7fff001fed88 = v8251;

    // 0x14113ecf2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t925;
    *(uint8_t*)0x7fff001fedae = t926;
    *(uint8_t*)0x7fff001fedad = t927;
    *(uint8_t*)0x7fff001fedac = t928;
    *(uint8_t*)0x7fff001fedab = t929;
    *(uint8_t*)0x7fff001fedaa = t930;
    *(uint8_t*)0x7fff001feda9 = t931;
    *(uint64_t*)0x7fff001feda8 = v8266;

    // 0x14113ed00: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t932;
    *(uint8_t*)0x7fff001fed66 = t933;
    *(uint8_t*)0x7fff001fed65 = t934;
    *(uint8_t*)0x7fff001fed64 = t935;
    *(uint8_t*)0x7fff001fed63 = t936;
    *(uint8_t*)0x7fff001fed62 = t937;
    *(uint8_t*)0x7fff001fed61 = t938;
    *(uint64_t*)0x7fff001fed60 = v8279;

    // 0x14113ed1a: and ecx, r14d
    *(bytes<0>*)<sym> = t939;

    // 0x14113ed20: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t940;
    *(uint8_t*)0x7fff001fed76 = t941;
    *(uint8_t*)0x7fff001fed75 = t942;
    *(uint8_t*)0x7fff001fed74 = t943;
    *(uint8_t*)0x7fff001fed73 = t944;
    *(uint8_t*)0x7fff001fed72 = t945;
    *(uint8_t*)0x7fff001fed71 = t946;
    *(uint64_t*)0x7fff001fed70 = v8303;

    // 0x14113ed53: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t947;
    *(uint8_t*)0x7fff001fed6e = t948;
    *(uint8_t*)0x7fff001fed6d = t949;
    *(uint8_t*)0x7fff001fed6c = t950;
    *(uint8_t*)0x7fff001fed6b = t951;
    *(uint8_t*)0x7fff001fed6a = t952;
    *(uint8_t*)0x7fff001fed69 = t953;
    *(uint64_t*)0x7fff001fed68 = v8372;

    // 0x14113ed74: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t954;
    *(uint8_t*)0x7fff001fee2e = t955;
    *(uint8_t*)0x7fff001fee2d = t956;
    *(uint8_t*)0x7fff001fee2c = t957;
    *(uint8_t*)0x7fff001fee2b = t958;
    *(uint8_t*)0x7fff001fee2a = t959;
    *(uint8_t*)0x7fff001fee29 = t960;
    *(uint64_t*)0x7fff001fee28 = v8414;

    // 0x14113ed80: and ecx, r14d
    *(bytes<0>*)<sym> = t961;

    // 0x14113ed83: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t962;
    *(uint8_t*)0x7fff001fed7e = t963;
    *(uint8_t*)0x7fff001fed7d = t964;
    *(uint8_t*)0x7fff001fed7c = t965;
    *(uint8_t*)0x7fff001fed7b = t966;
    *(uint8_t*)0x7fff001fed7a = t967;
    *(uint8_t*)0x7fff001fed79 = t968;
    *(uint64_t*)0x7fff001fed78 = v8438;

    // 0x14113eda0: mov r10d, ebx
    *(bytes<0>*)<sym> = t969;

    // 0x14113eda3: and r10d, edx
    *(bytes<0>*)<sym> = t970;

    // 0x14113eda6: lea ecx, [rdi + rbx]
    *(bytes<0>*)<sym> = t969;

    // 0x14113eda9: and ecx, edx
    *(bytes<0>*)<sym> = t971;

    // 0x14113edb2: mov r8d, r11d
    *(bytes<0>*)<sym> = t972;

    // 0x14113edb5: and r8d, edx
    *(bytes<0>*)<sym> = t973;

    // 0x14113edbb: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8298;

    // 0x14113edc8: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113edd1: add r11d, edi
    *(bytes<0>*)<sym> = t972;

    // 0x14113edd4: and edx, r11d
    *(bytes<0>*)<sym> = t974;

    // 0x14113ede9: add ebx, r10d
    *(bytes<0>*)<sym> = t975;

    // 0x14113edef: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113edf8: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113ee8c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8820;

    // 0x14113eed2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8907;

    // 0x14113eee6: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t976;
    *(uint8_t*)0x7fff001fedee = t977;
    *(uint8_t*)0x7fff001feded = t978;
    *(uint8_t*)0x7fff001fedec = t979;
    *(uint8_t*)0x7fff001fedeb = t980;
    *(uint8_t*)0x7fff001fedea = t981;
    *(uint8_t*)0x7fff001fede9 = t982;
    *(uint64_t*)0x7fff001fede8 = v8697;

    // 0x14113ef0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t983;

    // 0x14113ef20: cmp r8, rsi
    *(bytes<0>*)<sym> = t984;

    // 0x14113ef27: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9025;

    // 0x14113ef34: movzx ecx, cl
    *(bytes<0>*)<sym> = t985;
    *(bytes<0>*)<sym> = t986;

    // 0x14113ef37: and esi, ecx
    *(bytes<0>*)<sym> = t987;

    // 0x14113ef3c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t988;
    *(uint8_t*)0x7fff001fedfe = t989;
    *(uint8_t*)0x7fff001fedfd = t990;
    *(uint8_t*)0x7fff001fedfc = t991;
    *(uint8_t*)0x7fff001fedfb = t992;
    *(uint8_t*)0x7fff001fedfa = t993;
    *(uint8_t*)0x7fff001fedf9 = t994;
    *(uint64_t*)0x7fff001fedf8 = v9047;

    // 0x14113ef6f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t995;
    *(uint8_t*)0x7fff001fedce = t996;
    *(uint8_t*)0x7fff001fedcd = t997;
    *(uint8_t*)0x7fff001fedcc = t998;
    *(uint8_t*)0x7fff001fedcb = t999;
    *(uint8_t*)0x7fff001fedca = t1000;
    *(uint8_t*)0x7fff001fedc9 = t1001;
    *(uint64_t*)0x7fff001fedc8 = v9118;

    // 0x14113ef73: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t1002;
    *(uint8_t*)0x7fff001fee06 = t1003;
    *(uint8_t*)0x7fff001fee05 = t1004;
    *(uint8_t*)0x7fff001fee04 = t1005;
    *(uint8_t*)0x7fff001fee03 = t1006;
    *(uint8_t*)0x7fff001fee02 = t1007;
    *(uint8_t*)0x7fff001fee01 = t1008;
    *(uint64_t*)0x7fff001fee00 = v8466;

    // 0x14113f0b3: mov qword ptr [rdi + r8], rcx
    *(uint8_t*)0x7fff001ff00f = t1009;
    *(uint8_t*)0x7fff001ff00e = t1010;
    *(uint8_t*)0x7fff001ff00d = t1011;
    *(uint8_t*)0x7fff001ff00c = t1012;
    *(uint8_t*)0x7fff001ff00b = t1013;
    *(uint8_t*)0x7fff001ff00a = t1014;
    *(uint8_t*)0x7fff001ff009 = t1015;
    *(uint64_t*)0x7fff001ff008 = v9490;

    // 0x14113f0b7: and r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1016;

    // 0x14113f0be: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t1017;
    *(uint8_t*)0x7fff001fee1e = t1018;
    *(uint8_t*)0x7fff001fee1d = t1019;
    *(uint8_t*)0x7fff001fee1c = t1020;
    *(uint8_t*)0x7fff001fee1b = t1021;
    *(uint8_t*)0x7fff001fee1a = t1022;
    *(uint8_t*)0x7fff001fee19 = t1023;
    *(uint64_t*)0x7fff001fee18 = v9508;

    // 0x14113f191: mov edi, r13d
    *(bytes<0>*)<sym> = t1024;

    // 0x14113f1b1: movzx edi, dil
    *(bytes<0>*)<sym> = t1025;
    *(bytes<0>*)<sym> = t1026;

    // 0x14113f1fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3a2064f91d49bb87;

    // 0x14113f275: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9911;

    // 0x14113f28b: mov ecx, r13d
    *(bytes<0>*)<sym> = t1027;

    // 0x14113f2a9: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t1028;
    *(uint8_t*)0x7fff001fee46 = t1029;
    *(uint8_t*)0x7fff001fee45 = t1030;
    *(uint8_t*)0x7fff001fee44 = t1031;
    *(uint8_t*)0x7fff001fee43 = t1032;
    *(uint8_t*)0x7fff001fee42 = t1033;
    *(uint8_t*)0x7fff001fee41 = t1034;
    *(uint64_t*)0x7fff001fee40 = v10069;

    // 0x14113f2ad: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1035;
    *(uint8_t*)0x7fff001fee4e = t1036;
    *(uint8_t*)0x7fff001fee4d = t1037;
    *(uint8_t*)0x7fff001fee4c = t1038;
    *(uint8_t*)0x7fff001fee4b = t1039;
    *(uint8_t*)0x7fff001fee4a = t1040;
    *(uint8_t*)0x7fff001fee49 = t1041;
    *(uint64_t*)0x7fff001fee48 = v10127;

    // 0x14113f2cc: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1042;
    *(uint8_t*)0x7fff001fee76 = t1043;
    *(uint8_t*)0x7fff001fee75 = t1044;
    *(uint8_t*)0x7fff001fee74 = t1045;
    *(uint8_t*)0x7fff001fee73 = t1046;
    *(uint8_t*)0x7fff001fee72 = t1047;
    *(uint8_t*)0x7fff001fee71 = t1048;
    *(uint64_t*)0x7fff001fee70 = v10177;

    // 0x14113f305: or ebx, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x14113f307: cmp rdi, r8
    *(bytes<0>*)<sym> = t1050;

    // 0x14113f30a: adc r15d, eax
    *(bytes<0>*)<sym> = t1051;

    // 0x14113f310: cmp rdi, rcx
    *(bytes<0>*)<sym> = v10230;

    // 0x14113f313: sbb r15d, ebx
    *(bytes<0>*)<sym> = t1052;

    // 0x14113f32e: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1053;
    *(uint8_t*)0x7fff001fef2e = t1054;
    *(uint8_t*)0x7fff001fef2d = t1055;
    *(uint8_t*)0x7fff001fef2c = t1056;
    *(uint8_t*)0x7fff001fef2b = t1057;
    *(uint8_t*)0x7fff001fef2a = t1058;
    *(uint8_t*)0x7fff001fef29 = t1059;
    *(uint64_t*)0x7fff001fef28 = v10331;

    // 0x14113f37b: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10409;

    // 0x14113f3a1: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1060;
    *(uint8_t*)0x7fff001fef96 = t1061;
    *(uint8_t*)0x7fff001fef95 = t1062;
    *(uint8_t*)0x7fff001fef94 = t1063;
    *(uint8_t*)0x7fff001fef93 = t1064;
    *(uint8_t*)0x7fff001fef92 = t1065;
    *(uint8_t*)0x7fff001fef91 = t1066;
    *(uint64_t*)0x7fff001fef90 = v10440;

    // 0x14113f419: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1067;
    *(uint8_t*)0x7fff001fef9e = t1068;
    *(uint8_t*)0x7fff001fef9d = t1069;
    *(uint8_t*)0x7fff001fef9c = t1070;
    *(uint8_t*)0x7fff001fef9b = t1071;
    *(uint8_t*)0x7fff001fef9a = t1072;
    *(uint8_t*)0x7fff001fef99 = t1073;
    *(uint64_t*)0x7fff001fef98 = v10577;

    // 0x14113f438: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1074;
    *(uint8_t*)0x7fff001fefb6 = t1075;
    *(uint8_t*)0x7fff001fefb5 = t1076;
    *(uint8_t*)0x7fff001fefb4 = t1077;
    *(uint8_t*)0x7fff001fefb3 = t1078;
    *(uint8_t*)0x7fff001fefb2 = t1079;
    *(uint8_t*)0x7fff001fefb1 = t1080;
    *(uint64_t*)0x7fff001fefb0 = v10612;

    // 0x14113f4aa: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1081;
    *(uint8_t*)0x7fff001fefde = t1082;
    *(uint8_t*)0x7fff001fefdd = t1083;
    *(uint8_t*)0x7fff001fefdc = t1084;
    *(uint8_t*)0x7fff001fefdb = t1085;
    *(uint8_t*)0x7fff001fefda = t1086;
    *(uint8_t*)0x7fff001fefd9 = t1087;
    *(uint64_t*)0x7fff001fefd8 = v10725;

    // 0x14113f4d2: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1088;
    *(uint8_t*)0x7fff001fefe6 = t1089;
    *(uint8_t*)0x7fff001fefe5 = t1090;
    *(uint8_t*)0x7fff001fefe4 = t1091;
    *(uint8_t*)0x7fff001fefe3 = t1092;
    *(uint8_t*)0x7fff001fefe2 = t1093;
    *(uint8_t*)0x7fff001fefe1 = t1094;
    *(uint64_t*)0x7fff001fefe0 = v10768;

    // 0x14113f4ea: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1095;
    *(uint8_t*)0x7fff001fefee = t1096;
    *(uint8_t*)0x7fff001fefed = t1097;
    *(uint8_t*)0x7fff001fefec = t1098;
    *(uint8_t*)0x7fff001fefeb = t1099;
    *(uint8_t*)0x7fff001fefea = t1100;
    *(uint8_t*)0x7fff001fefe9 = t1101;
    *(uint64_t*)0x7fff001fefe8 = v10797;

    // 0x1403a32d1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403a32d6;

    // 0x1403a32de: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403a32e2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1102;
    *(uint8_t*)0x7fff001feff6 = t1103;
    *(uint8_t*)0x7fff001feff5 = t1104;
    *(uint8_t*)0x7fff001feff4 = t1105;
    *(uint8_t*)0x7fff001feff3 = t1106;
    *(uint8_t*)0x7fff001feff2 = t1107;
    *(uint8_t*)0x7fff001feff1 = t1108;
    *(uint64_t*)0x7fff001feff0 = v11068;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1109;
    *(uint8_t*)0x7fff001fefee = t1110;
    *(uint8_t*)0x7fff001fefed = t1111;
    *(uint8_t*)0x7fff001fefec = t1112;
    *(uint8_t*)0x7fff001fefeb = t1113;
    *(uint8_t*)0x7fff001fefea = t1114;
    *(uint8_t*)0x7fff001fefe9 = t1115;
    *(uint64_t*)0x7fff001fefe8 = v11076;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1116;
    *(uint8_t*)0x7fff001fefe6 = t1117;
    *(uint8_t*)0x7fff001fefe5 = t1118;
    *(uint8_t*)0x7fff001fefe4 = t1119;
    *(uint8_t*)0x7fff001fefe3 = t1120;
    *(uint8_t*)0x7fff001fefe2 = t1121;
    *(uint8_t*)0x7fff001fefe1 = t1122;
    *(uint64_t*)0x7fff001fefe0 = v11108;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1123;
    *(uint8_t*)0x7fff001fefde = t1124;
    *(uint8_t*)0x7fff001fefdd = t1125;
    *(uint8_t*)0x7fff001fefdc = t1126;
    *(uint8_t*)0x7fff001fefdb = t1127;
    *(uint8_t*)0x7fff001fefda = t1128;
    *(uint8_t*)0x7fff001fefd9 = t1129;
    *(uint64_t*)0x7fff001fefd8 = v11106;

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
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;
```
