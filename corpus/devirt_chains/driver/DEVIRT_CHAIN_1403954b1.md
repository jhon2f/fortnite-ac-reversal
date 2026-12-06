# Devirtualized pseudocode — chain driver_1403954b1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403954b1` |
| seed | `0x934a56d178e17ef5` |
| insns_emulated | `3728` |
| expected_insns | `1227` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x87d2ef0993c84220` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1124 |
| raw mem_writes | 6543 |
| stmts after lifting | 2947 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x87d2ef0993c82f5c
   rcx = 0xaddd1a46da192e84
   rdx = 0x527d77d23d2534df
   r12 = 0xfcade9459325a960
   r13 = 0x7fff001feeb8
   rsp = 0x7fff001fedf0
   rip = 0x87d2ef0993c84222
```

## CSE common sub-expressions

```
    t1 = (v2809 ^ v2807)
    t2 = (v2811 * v2807)
    t3 = (v2822 >> 0x3c)
    t4 = (v2831 >> 0x20)
    t5 = (v2833 >> (zext<64>(extract<7:0>(v2824)) & 0x3f))
    t6 = (v2840 ^ v2818)
    t7 = (v2849 * v2807)
    t8 = (v2862 ^ v2860)
    t9 = (v2864 * v2860)
   t10 = (v2875 >> 0x3c)
   t11 = (v2884 >> 0x20)
   t12 = (v2886 >> (zext<64>(extract<7:0>(v2877)) & 0x3f))
   t13 = (v2893 ^ v2871)
   t14 = (v2900 * v2860)
   t15 = (v2907 ^ v2856)
   t16 = (v2929 + v2911)
   t17 = (v2941 ^ v2939)
   t18 = (v2943 * v2939)
   t19 = (v2954 >> 0x3c)
   t20 = (v2963 >> 0x20)
   t21 = (v2965 >> (zext<64>(extract<7:0>(v2956)) & 0x3f))
   t22 = (v2972 ^ v2950)
   t23 = (v2979 * v2939)
   t24 = (v2986 ^ v2856)
   t25 = (v3001 ^ v2999)
   t26 = (v3003 * v2999)
   t27 = (v3014 >> 0x3c)
   t28 = (v3023 >> 0x20)
   t29 = (v3025 >> (zext<64>(extract<7:0>(v3016)) & 0x3f))
   t30 = (v2997 ^ v2990)
   t31 = (v3032 ^ v3010)
   t32 = (v3046 * v2999)
   t33 = (v3053 ^ v2856)
   t34 = (v3064 ^ v3057)
   t35 = (v3066 | v3039)
   t36 = concat(0x0, ((v3085 == 1) ? 0x1 : 0x0))
   t37 = (v2805 ^ v3089)
   t38 = (v3091 * v3089)
   t39 = (v3102 >> 0x3c)
   t40 = (v3111 >> 0x20)
   t41 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t42 = (v3120 ^ v3098)
   t43 = (v3127 * v3089)
   t44 = (v3134 ^ v2856)
   t45 = concat(0x0, ((v3153 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3159)
   t47 = (v2931 * v3160)
   t48 = (v3236 - v3178)
   t49 = (v3248 ^ v3246)
   t50 = (v3250 * v3246)
   t51 = (v3261 >> 0x3c)
   t52 = (v3270 >> 0x20)
   t53 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
   t54 = (v3279 ^ v3257)
   t55 = (v3290 * v3246)
   t56 = (v3303 ^ v3301)
   t57 = (v3305 * v3301)
   t58 = (v3316 >> 0x3c)
   t59 = (v3325 >> 0x20)
   t60 = (v3327 >> (zext<64>(extract<7:0>(v3318)) & 0x3f))
   t61 = (v3334 ^ v3312)
   t62 = (v3341 * v3301)
   t63 = (v3348 ^ v3297)
   t64 = (v3359 ^ v3352)
   t65 = (v3370 ^ v3368)
   t66 = (v3372 * v3368)
   t67 = (v3383 >> 0x3c)
   t68 = (v3392 >> 0x20)
   t69 = (v3394 >> (zext<64>(extract<7:0>(v3385)) & 0x3f))
   t70 = (v3401 ^ v3379)
   t71 = (v3408 * v3368)
   t72 = (v3415 ^ v3297)
   t73 = (v3426 ^ v3419)
   t74 = (v3428 | v3361)
   t75 = concat(extract<63:8>(v3435), ((v3440 == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, (0x1 & ((v3440 == 1) ? 0x1 : 0x0)))
   t77 = (v3464 ^ v3451)
   t78 = (v3466 * v3451)
   t79 = (v3477 >> 0x3c)
   t80 = (v3486 >> 0x20)
   t81 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t82 = (v3495 ^ v3473)
   t83 = (v3502 * v3451)
   t84 = (v3509 ^ v3297)
   t85 = concat(0x0, ((v3535 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3542)
   t87 = (v3547 ^ v3545)
   t88 = (v3549 * v3545)
   t89 = (v3560 >> 0x3c)
   t90 = (v3569 >> 0x20)
   t91 = (v3571 >> (zext<64>(extract<7:0>(v3562)) & 0x3f))
   t92 = zext<?>(v3585)
   t93 = (v3578 ^ v3556)
   t94 = (v3619 * v3545)
   t95 = (v3626 ^ v3297)
   t96 = (v3286 + v3178)
   t97 = (v3656 - v3648)
   t98 = (v3666 + v3658)
   t99 = (v3668 * v3586)
  t100 = (v3676 + v3648)
  t101 = (v3934 - v3706)
  t102 = (v4134 - v3706)
  t103 = (v4157 + v4149)
  t104 = concat(extract<63:8>(v3630), 0x0)
  t105 = (v4414 - v4406)
  t106 = (v4599 - v3706)
  t107 = (v4633 + v4625)
  t108 = (v4406 + v4645)
  t109 = (v4674 + v4666)
  t110 = concat(extract<63:8>(v4666), 0x1)
  t111 = concat(extract<63:8>(v4666), 0x1b)
  t112 = (v4756 - v4807)
  t113 = (v4880 + v4807)
  t114 = (v4903 * v4905)
  t115 = (v4911 + v4907)
  t116 = (v4921 + v4913)
  t117 = (v4913 + v3630)
  t118 = (v4931 - v4941)
  t119 = (v4953 + v4945)
  t120 = (v4955 * v4963)
  t121 = (v4963 | v4939)
  t122 = (v4995 * v4905)
  t123 = (v4987 + v4997)
  t124 = (v5001 * v4969)
  t125 = (v4997 - v5009)
  t126 = (v5021 + v5013)
  t127 = (v5045 + v5037)
  t128 = (v5055 * v4905)
  t129 = (v5009 + v5057)
  t130 = (v5077 + v5069)
  t131 = (v4907 - v4941)
  t132 = (v5110 - v4965)
  t133 = (v5126 + v5118)
  t134 = (v5148 + v5140)
  t135 = (v5158 * v4905)
  t136 = (v4941 + v5160)
  t137 = (v5164 + v4965)
  t138 = (v5192 + v5184)
  t139 = (v5221 * v4905)
  t140 = (v5229 + v5225)
  t141 = (v5251 + v5243)
  t142 = (v5261 * v4905)
  t143 = (v5275 + v5267)
  t144 = (v5308 + v2911)
  t145 = (v5310 * v4905)
  t146 = (v5322 - v5318)
  t147 = (v4592 - v5318)
  t148 = (v5354 + v5346)
  t149 = (v5318 + v4645)
  t150 = (v5380 + v5372)
  t151 = (v5413 * v4905)
  t152 = (v5419 + v5415)
  t153 = (v5421 * v4969)
  t154 = (v5415 - v5429)
  t155 = (v5450 + v5442)
  t156 = (v5472 + v5464)
  t157 = (v5223 * v5486)
  t158 = (v5492 + v5486)
  t159 = (v5488 + v4743)
  t160 = (v5512 + v5429)
  t161 = (v5552 + v5544)
  t162 = (v5554 + v4688)
  t163 = (v5570 + v5584)
  t164 = (v5590 + v5584)
  t165 = zext<?>(v5617)
  t166 = zext<?>(v5732)
  t167 = zext<?>(v5809)
  t168 = zext<?>(v5924)
  t169 = zext<?>(v6153)
  t170 = zext<?>(v6192)
  t171 = zext<?>(v6231)
  t172 = zext<?>(v6308)
  t173 = zext<?>(v6423)
  t174 = zext<?>(v6500)
  t175 = zext<?>(v6577)
  t176 = (v5602 & 0xfffffffffffffff0)
  t177 = (v6618 - 0x8)
  t178 = (v6637 + v6635)
  t179 = (v6658 + v6635)
  t180 = (v6639 + 0x140003dc3)
  t181 = (v6687 + v6679)
  t182 = (v6625 - 0x8)
  t183 = (v6699 - 0x80)
  t184 = concat(0x0, (((~(v6790) & ~(v6794)) == 1) ? 0x1 : 0x0))
  t185 = (v6798 ^ v6777)
  t186 = (0xffffffffffffff80 + v6711)
  t187 = (v6809 - v6807)
  t188 = (v6800 + v6811)
  t189 = (v6827 + v6819)
  t190 = (v6829 * v6796)
  t191 = (v6973 ^ v6777)
  t192 = (v6975 + v6811)
  t193 = (v6990 + v6982)
  t194 = (v6992 * v6796)
  t195 = (v7015 ^ v6777)
  t196 = (v7017 + v6811)
  t197 = (v7032 + v7024)
  t198 = (v7034 * v6796)
  t199 = (v7057 ^ v6777)
  t200 = (v7059 + v6811)
  t201 = (v7074 + v7066)
  t202 = (v7076 * v6796)
  t203 = (v7099 ^ v6777)
  t204 = (v7101 + v6811)
  t205 = (v7116 + v7108)
  t206 = (v7118 * v6796)
  t207 = (v7141 ^ v6777)
  t208 = (v7143 + v6811)
  t209 = (v7158 + v7150)
  t210 = (v7160 * v6796)
  t211 = (v7183 ^ v6777)
  t212 = (v7185 + v6811)
  t213 = (v7200 + v7192)
  t214 = (v7202 * v6796)
  t215 = (v7227 ^ v6777)
  t216 = (v7229 + v6811)
  t217 = (v7244 + v7236)
  t218 = (v7246 * v6796)
  t219 = (v7271 ^ v6777)
  t220 = (v7280 + v7273)
  t221 = (v7290 ^ v6777)
  t222 = (v7292 + v7299)
  t223 = (v7320 + v7301)
  t224 = (v7330 - v6807)
  t225 = (v7332 * v6796)
  t226 = (v7355 ^ v6777)
  t227 = (v7366 - v6807)
  t228 = (v7368 + v7357)
  t229 = (v7384 + v7376)
  t230 = (v7386 * v6796)
  t231 = (v7409 ^ v6777)
  t232 = (v7420 ^ v7411)
  t233 = (v7422 - v7413)
  t234 = (v7450 + v7442)
  t235 = (v7452 * v6796)
  t236 = (v7413 + v7299)
  t237 = (v7464 + v7460)
  t238 = (v7480 ^ v7429)
  t239 = (v7489 ^ v7429)
  t240 = (v7491 - v7482)
  t241 = (v7506 + v7498)
  t242 = (v7482 + v7364)
  t243 = (v7524 + v7516)
  t244 = (v7508 * v6796)
  t245 = (v7526 + v7534)
  t246 = (v7896 ^ v7892)
  t247 = (v7898 * v7892)
  t248 = (v7909 >> 0x3c)
  t249 = (v7918 >> 0x20)
  t250 = (v7920 >> (zext<64>(extract<7:0>(v7911)) & 0x3f))
  t251 = (v7927 ^ v7905)
  t252 = (v7965 * v7892)
  t253 = (v7978 ^ v7976)
  t254 = (v7980 * v7976)
  t255 = (v7991 >> 0x3c)
  t256 = (v8000 >> 0x20)
  t257 = (v8002 >> (zext<64>(extract<7:0>(v7993)) & 0x3f))
  t258 = (v8009 ^ v7987)
  t259 = (v8016 * v7976)
  t260 = (v7972 ^ v8023)
  t261 = (v8036 ^ v8034)
  t262 = (v8038 * v8034)
  t263 = (v8049 >> 0x3c)
  t264 = (v8058 >> 0x20)
  t265 = (v8060 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
  t266 = (v8074 ^ v8027)
  t267 = (v8067 ^ v8045)
  t268 = (v8083 * v8034)
  t269 = (v8090 ^ v8023)
  t270 = (v8101 ^ v8094)
  t271 = (v8103 | v8076)
  t272 = (v8119 ^ v8117)
  t273 = (v8121 * v8117)
  t274 = (v8132 >> 0x3c)
  t275 = (v8141 >> 0x20)
  t276 = (v8143 >> (zext<64>(extract<7:0>(v8134)) & 0x3f))
  t277 = (v8150 ^ v8128)
  t278 = (v8157 * v8117)
  t279 = (v8164 ^ v8023)
  t280 = (v8175 ^ v8168)
  t281 = zext<?>(v8190)
  t282 = zext<?>(v8193)
  t283 = (v8214 * v8194)
  t284 = (v8177 | v8110)
  t285 = concat(0x0, ((v8238 == 1) ? 0x1 : 0x0))
  t286 = (v8244 ^ v8242)
  t287 = (v8246 * v8242)
  t288 = (v8257 >> 0x3c)
  t289 = (v8266 >> 0x20)
  t290 = (v8268 >> (zext<64>(extract<7:0>(v8259)) & 0x3f))
  t291 = zext<?>(v8282)
  t292 = (v8275 ^ v8253)
  t293 = (v8290 * v8242)
  t294 = (v8297 ^ v8023)
  t295 = (v8310 - v8222)
  t296 = (v8326 + v8318)
  t297 = (v8336 + v8222)
  t298 = (v8352 + v8344)
  t299 = (v8328 * v8283)
  t300 = (v8354 + v8362)
  t301 = (v8389 & v8385)
  t302 = (v8391 + v8391)
  t303 = (v8385 + v8387)
  t304 = (v8406 - v8398)
  t305 = (v8426 & v8424)
  t306 = (v8414 & v8424)
  t307 = (v8416 & v8424)
  t308 = (v8449 >> 0x25)
  t309 = (v8387 >> 0x24)
  t310 = zext<?>(v8465)
  t311 = concat(0x0, (((~(v8482) & ~(v8486)) == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v8490)
  t313 = zext<?>(v8506)
  t314 = zext<?>(v8515)
  t315 = zext<?>(v8524)
  t316 = (v8525 << 0x25)
  t317 = (v8533 | v8442)
  t318 = (v8547 & v8549)
  t319 = (v8551 + v8551)
  t320 = (v8549 + v8566)
  t321 = (v8568 - v8558)
  t322 = (v8580 - v8540)
  t323 = (v8594 | v8194)
  t324 = (v8570 & v8603)
  t325 = (v8612 >> 0x23)
  t326 = (v8621 >> 0x22)
  t327 = zext<?>(v8630)
  t328 = zext<?>(v8646)
  t329 = (v8572 & v8603)
  t330 = zext<?>(v8670)
  t331 = zext<?>(v8679)
  t332 = (v8680 << 0x23)
  t333 = (v8688 | v8655)
  t334 = (v8695 - v8540)
  t335 = (v8710 * v8596)
  t336 = (v8722 + v8540)
  t337 = (v8762 ^ v8764)
  t338 = (v8773 ^ v8764)
  t339 = (v8782 ^ v8764)
  t340 = concat(extract<63:8>(v8764), (extract<7:0>(v8764) ^ 0x5e))
  t341 = concat(extract<63:8>(v8764), ((extract<7:0>(v8764) ^ 0x5e) + 0x70))
  t342 = (v8808 & 0xffffffffffffff00)
  t343 = (v8810 - v8806)
  t344 = zext<?>(v8826)
  t345 = (v8817 + v8827)
  t346 = (v8829 * v8596)
  t347 = (v8837 + v8806)
  t348 = (v8549 - v8860)
  t349 = (v8862 * v8596)
  t350 = (v8870 + v8860)
  t351 = -(v8766)
  t352 = (v8903 + v8895)
  t353 = (v8919 - v8766)
  t354 = (v8939 + v8937)
  t355 = (v8957 + v8949)
  t356 = (v8941 * v8596)
  t357 = (v8959 + v8967)
  t358 = (v8990 - v8992)
  t359 = (v8994 + v8775)
  t360 = (v9012 + v9010)
  t361 = (v9014 * v8596)
  t362 = (v9022 + v8992)
  t363 = (v9047 - v9045)
  t364 = (v8784 - v9045)
  t365 = (v9085 + v9077)
  t366 = (v9087 * v8596)
  t367 = (v9095 + v9069)
  t368 = (v9118 * v8283)
  t369 = (v9124 + v9120)
  t370 = (v8301 - v7782)
  t371 = (v9153 + v9145)
  t372 = (v7782 + v6721)
  t373 = (v9171 + v9163)
  t374 = (v9155 * v8283)
  t375 = (v9173 + v9181)
  t376 = (v9214 * v8194)
  t377 = -(v9222)
  t378 = (v9232 + v9226)
  t379 = (v9240 * v8283)
  t380 = (v9252 + v9222)
  t381 = (v9260 + v9248)
  t382 = (v9268 + v8366)
  t383 = (v9284 + v9276)
  t384 = (v6713 + 0x80)
  t385 = (v9294 + 0x8)
  t386 = (v9306 - 0x8)
  t387 = (v9308 + 0x8)
  t388 = (0x1c0 + v9383)
  t389 = (v9384 - 0x8)
  t390 = (v9386 - 0x8)
  t391 = (v9398 - 0x8)
  t392 = (v9410 - 0x8)
  t393 = (v9422 - 0x8)
  t394 = (v9434 - 0x8)
  t395 = (v9446 - 0x8)
  t396 = (v9458 - 0x8)
  t397 = (v9470 - 0x20)
  t398 = zext<?>(v9490)
  t399 = zext<?>(v9493)
  t400 = (v9500 * v9498)
  t401 = (v9506 >> 0x20)
  t402 = (v9515 >> 0x3c)
  t403 = (v9508 >> (zext<64>(extract<7:0>(v9517)) & 0x3f))
  t404 = (v9524 ^ v9502)
  t405 = (v9533 * v9498)
  t406 = (v9540 ^ v9496)
  t407 = (v9551 * v9544)
  t408 = (v9557 ^ v9496)
  t409 = (v9559 ^ v9553)
  t410 = (v9573 * v9544)
  t411 = (v9579 ^ v9575)
  t412 = (v9531 * v9544)
  t413 = (v9592 - v9588)
  t414 = (v9482 - 0x8)
  t415 = extract<63:56>(v2048)
  t416 = extract<55:48>(v2048)
  t417 = extract<47:40>(v2048)
  t418 = extract<39:32>(v2048)
  t419 = extract<31:24>(v2048)
  t420 = extract<23:16>(v2048)
  t421 = extract<15:8>(v2048)
  t422 = extract<63:56>(v2050)
  t423 = extract<55:48>(v2050)
  t424 = extract<47:40>(v2050)
  t425 = extract<39:32>(v2050)
  t426 = extract<31:24>(v2050)
  t427 = extract<23:16>(v2050)
  t428 = extract<15:8>(v2050)
  t429 = extract<63:56>(v2054)
  t430 = extract<55:48>(v2054)
  t431 = extract<47:40>(v2054)
  t432 = extract<39:32>(v2054)
  t433 = extract<31:24>(v2054)
  t434 = extract<23:16>(v2054)
  t435 = extract<15:8>(v2054)
  t436 = extract<63:56>(v2058)
  t437 = extract<55:48>(v2058)
  t438 = extract<47:40>(v2058)
  t439 = extract<39:32>(v2058)
  t440 = extract<31:24>(v2058)
  t441 = extract<23:16>(v2058)
  t442 = extract<15:8>(v2058)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2051)
  t451 = extract<55:48>(v2051)
  t452 = extract<47:40>(v2051)
  t453 = extract<39:32>(v2051)
  t454 = extract<31:24>(v2051)
  t455 = extract<23:16>(v2051)
  t456 = extract<15:8>(v2051)
  t457 = extract<63:56>(v2053)
  t458 = extract<55:48>(v2053)
  t459 = extract<47:40>(v2053)
  t460 = extract<39:32>(v2053)
  t461 = extract<31:24>(v2053)
  t462 = extract<23:16>(v2053)
  t463 = extract<15:8>(v2053)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2057)
  t472 = extract<55:48>(v2057)
  t473 = extract<47:40>(v2057)
  t474 = extract<39:32>(v2057)
  t475 = extract<31:24>(v2057)
  t476 = extract<23:16>(v2057)
  t477 = extract<15:8>(v2057)
  t478 = extract<63:56>(v2403)
  t479 = extract<55:48>(v2403)
  t480 = extract<47:40>(v2403)
  t481 = extract<39:32>(v2403)
  t482 = extract<31:24>(v2403)
  t483 = extract<23:16>(v2403)
  t484 = extract<15:8>(v2403)
  t485 = extract<63:56>(v2059)
  t486 = extract<55:48>(v2059)
  t487 = extract<47:40>(v2059)
  t488 = extract<39:32>(v2059)
  t489 = extract<31:24>(v2059)
  t490 = extract<23:16>(v2059)
  t491 = extract<15:8>(v2059)
  t492 = extract<63:56>(v2049)
  t493 = extract<55:48>(v2049)
  t494 = extract<47:40>(v2049)
  t495 = extract<39:32>(v2049)
  t496 = extract<31:24>(v2049)
  t497 = extract<23:16>(v2049)
  t498 = extract<15:8>(v2049)
  t499 = extract<63:56>(v2911)
  t500 = extract<55:48>(v2911)
  t501 = extract<47:40>(v2911)
  t502 = extract<39:32>(v2911)
  t503 = extract<31:24>(v2911)
  t504 = extract<23:16>(v2911)
  t505 = extract<15:8>(v2911)
  t506 = (v3138 - v3145)
  t507 = (extract<31:0>(v3157) & extract<31:0>(v3087))
  t508 = extract<63:56>(v3160)
  t509 = extract<55:48>(v3160)
  t510 = extract<47:40>(v3160)
  t511 = extract<39:32>(v3160)
  t512 = extract<31:24>(v3159)
  t513 = extract<23:16>(v3159)
  t514 = extract<15:8>(v3159)
  t515 = extract<63:56>(v2803)
  t516 = extract<55:48>(v2803)
  t517 = extract<47:40>(v2803)
  t518 = extract<39:32>(v2803)
  t519 = extract<31:24>(v2803)
  t520 = extract<23:16>(v2803)
  t521 = extract<15:8>(v2803)
  t522 = (v3513 - v3520)
  t523 = (0x1 & ((v3440 == 1) ? 0x1 : 0x0))
  t524 = zext<?>(v3541)
  t525 = (extract<31:0>(v3539) & v3542)
  t526 = extract<63:56>(v3586)
  t527 = extract<55:48>(v3586)
  t528 = extract<47:40>(v3586)
  t529 = extract<39:32>(v3586)
  t530 = extract<31:24>(v3585)
  t531 = extract<23:16>(v3585)
  t532 = extract<15:8>(v3585)
  t533 = extract<63:56>(v3630)
  t534 = extract<55:48>(v3630)
  t535 = extract<47:40>(v3630)
  t536 = extract<39:32>(v3630)
  t537 = extract<31:24>(v3630)
  t538 = extract<23:16>(v3630)
  t539 = extract<15:8>(v3630)
  t540 = extract<63:56>(v4688)
  t541 = extract<55:48>(v4688)
  t542 = extract<47:40>(v4688)
  t543 = extract<39:32>(v4688)
  t544 = extract<31:24>(v4688)
  t545 = extract<23:16>(v4688)
  t546 = extract<15:8>(v4688)
  t547 = extract<63:56>(v4739)
  t548 = extract<55:48>(v4739)
  t549 = extract<47:40>(v4739)
  t550 = extract<39:32>(v4739)
  t551 = extract<31:24>(v4739)
  t552 = extract<23:16>(v4739)
  t553 = extract<15:8>(v4739)
  t554 = extract<63:56>(v4884)
  t555 = extract<55:48>(v4884)
  t556 = extract<47:40>(v4884)
  t557 = extract<39:32>(v4884)
  t558 = extract<31:24>(v4884)
  t559 = extract<23:16>(v4884)
  t560 = extract<15:8>(v4884)
  t561 = extract<63:56>(v5091)
  t562 = extract<55:48>(v5091)
  t563 = extract<47:40>(v5091)
  t564 = extract<39:32>(v5091)
  t565 = extract<31:24>(v5091)
  t566 = extract<23:16>(v5091)
  t567 = extract<15:8>(v5091)
  t568 = extract<63:56>(v5202)
  t569 = extract<55:48>(v5202)
  t570 = extract<47:40>(v5202)
  t571 = extract<39:32>(v5202)
  t572 = extract<31:24>(v5202)
  t573 = extract<23:16>(v5202)
  t574 = extract<15:8>(v5202)
  t575 = extract<63:56>(v5289)
  t576 = extract<55:48>(v5289)
  t577 = extract<47:40>(v5289)
  t578 = extract<39:32>(v5289)
  t579 = extract<31:24>(v5289)
  t580 = extract<23:16>(v5289)
  t581 = extract<15:8>(v5289)
  t582 = extract<63:56>(v5394)
  t583 = extract<55:48>(v5394)
  t584 = extract<47:40>(v5394)
  t585 = extract<39:32>(v5394)
  t586 = extract<31:24>(v5394)
  t587 = extract<23:16>(v5394)
  t588 = extract<15:8>(v5394)
  t589 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4759, v4760, v4761, v4762, v4763, v4764, v4765, v4766)
  t590 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v4770, v4771, v4772, v4773, v4774, v4775, v4776, v4777)
  t591 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t592 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t593 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t594 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v4845, v4846, v4847, v4848, v4849, v4850, v4851, v4852)
  t595 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v4893, v4894, v4895, v4896, v4897, v4898, v4899, v4900)
  t596 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t597 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t598 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t599 = concat(v5100, v5101, v5102, v5103, v5104, v5105, v5106, v5107, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t600 = extract<63:56>(v6639)
  t601 = extract<55:48>(v6639)
  t602 = extract<47:40>(v6639)
  t603 = extract<39:32>(v6639)
  t604 = extract<31:24>(v6639)
  t605 = extract<23:16>(v6639)
  t606 = extract<15:8>(v6639)
  t607 = extract<63:56>(v6660)
  t608 = extract<55:48>(v6660)
  t609 = extract<47:40>(v6660)
  t610 = extract<39:32>(v6660)
  t611 = extract<31:24>(v6660)
  t612 = extract<23:16>(v6660)
  t613 = extract<15:8>(v6660)
  t614 = extract<63:56>(v5580)
  t615 = extract<55:48>(v5580)
  t616 = extract<47:40>(v5580)
  t617 = extract<39:32>(v5580)
  t618 = extract<31:24>(v5580)
  t619 = extract<23:16>(v5580)
  t620 = extract<15:8>(v5580)
  t621 = extract<63:56>(v6721)
  t622 = extract<55:48>(v6721)
  t623 = extract<47:40>(v6721)
  t624 = extract<39:32>(v6721)
  t625 = extract<31:24>(v6721)
  t626 = extract<23:16>(v6721)
  t627 = extract<15:8>(v6721)
  t628 = extract<63:56>(v6734)
  t629 = extract<55:48>(v6734)
  t630 = extract<47:40>(v6734)
  t631 = extract<39:32>(v6734)
  t632 = extract<31:24>(v6734)
  t633 = extract<23:16>(v6734)
  t634 = extract<15:8>(v6734)
  t635 = extract<63:56>(v6747)
  t636 = extract<55:48>(v6747)
  t637 = extract<47:40>(v6747)
  t638 = extract<39:32>(v6747)
  t639 = extract<31:24>(v6747)
  t640 = extract<23:16>(v6747)
  t641 = extract<15:8>(v6747)
  t642 = (v6777 - v6779)
  t643 = extract<63:56>(v6837)
  t644 = extract<55:48>(v6837)
  t645 = extract<47:40>(v6837)
  t646 = extract<39:32>(v6837)
  t647 = extract<31:24>(v6837)
  t648 = extract<23:16>(v6837)
  t649 = extract<15:8>(v6837)
  t650 = extract<63:56>(v6867)
  t651 = extract<55:48>(v6867)
  t652 = extract<47:40>(v6867)
  t653 = extract<39:32>(v6867)
  t654 = extract<31:24>(v6867)
  t655 = extract<23:16>(v6867)
  t656 = extract<15:8>(v6867)
  t657 = extract<63:56>(v6893)
  t658 = extract<55:48>(v6893)
  t659 = extract<47:40>(v6893)
  t660 = extract<39:32>(v6893)
  t661 = extract<31:24>(v6893)
  t662 = extract<23:16>(v6893)
  t663 = extract<15:8>(v6893)
  t664 = extract<63:56>(v6906)
  t665 = extract<55:48>(v6906)
  t666 = extract<47:40>(v6906)
  t667 = extract<39:32>(v6906)
  t668 = extract<31:24>(v6906)
  t669 = extract<23:16>(v6906)
  t670 = extract<15:8>(v6906)
  t671 = extract<63:56>(v6919)
  t672 = extract<55:48>(v6919)
  t673 = extract<47:40>(v6919)
  t674 = extract<39:32>(v6919)
  t675 = extract<31:24>(v6919)
  t676 = extract<23:16>(v6919)
  t677 = extract<15:8>(v6919)
  t678 = extract<63:56>(v6934)
  t679 = extract<55:48>(v6934)
  t680 = extract<47:40>(v6934)
  t681 = extract<39:32>(v6934)
  t682 = extract<31:24>(v6934)
  t683 = extract<23:16>(v6934)
  t684 = extract<15:8>(v6934)
  t685 = extract<63:56>(v6949)
  t686 = extract<55:48>(v6949)
  t687 = extract<47:40>(v6949)
  t688 = extract<39:32>(v6949)
  t689 = extract<31:24>(v6949)
  t690 = extract<23:16>(v6949)
  t691 = extract<15:8>(v6949)
  t692 = extract<63:56>(v6762)
  t693 = extract<55:48>(v6762)
  t694 = extract<47:40>(v6762)
  t695 = extract<39:32>(v6762)
  t696 = extract<31:24>(v6762)
  t697 = extract<23:16>(v6762)
  t698 = extract<15:8>(v6762)
  t699 = extract<63:56>(v6947)
  t700 = extract<55:48>(v6947)
  t701 = extract<47:40>(v6947)
  t702 = extract<39:32>(v6947)
  t703 = extract<31:24>(v6947)
  t704 = extract<23:16>(v6947)
  t705 = extract<15:8>(v6947)
  t706 = extract<63:56>(v7214)
  t707 = extract<55:48>(v7214)
  t708 = extract<47:40>(v7214)
  t709 = extract<39:32>(v7214)
  t710 = extract<31:24>(v7214)
  t711 = extract<23:16>(v7214)
  t712 = extract<15:8>(v7214)
  t713 = extract<63:56>(v7258)
  t714 = extract<55:48>(v7258)
  t715 = extract<47:40>(v7258)
  t716 = extract<39:32>(v7258)
  t717 = extract<31:24>(v7258)
  t718 = extract<23:16>(v7258)
  t719 = extract<15:8>(v7258)
  t720 = extract<63:56>(v7301)
  t721 = extract<55:48>(v7301)
  t722 = extract<47:40>(v7301)
  t723 = extract<39:32>(v7301)
  t724 = extract<31:24>(v7301)
  t725 = extract<23:16>(v7301)
  t726 = extract<15:8>(v7301)
  t727 = extract<63:56>(v7282)
  t728 = extract<55:48>(v7282)
  t729 = extract<47:40>(v7282)
  t730 = extract<39:32>(v7282)
  t731 = extract<31:24>(v7282)
  t732 = extract<23:16>(v7282)
  t733 = extract<15:8>(v7282)
  t734 = extract<63:56>(v7322)
  t735 = extract<55:48>(v7322)
  t736 = extract<47:40>(v7322)
  t737 = extract<39:32>(v7322)
  t738 = extract<31:24>(v7322)
  t739 = extract<23:16>(v7322)
  t740 = extract<15:8>(v7322)
  t741 = extract<63:56>(v7411)
  t742 = extract<55:48>(v7411)
  t743 = extract<47:40>(v7411)
  t744 = extract<39:32>(v7411)
  t745 = extract<31:24>(v7411)
  t746 = extract<23:16>(v7411)
  t747 = extract<15:8>(v7411)
  t748 = extract<63:56>(v7578)
  t749 = extract<55:48>(v7578)
  t750 = extract<47:40>(v7578)
  t751 = extract<39:32>(v7578)
  t752 = extract<31:24>(v7578)
  t753 = extract<23:16>(v7578)
  t754 = extract<15:8>(v7578)
  t755 = extract<31:0>(v8188)
  t756 = (v8190 & extract<31:0>(v6796))
  t757 = extract<63:56>(v8194)
  t758 = extract<55:48>(v8194)
  t759 = extract<47:40>(v8194)
  t760 = extract<39:32>(v8194)
  t761 = extract<31:24>(v8193)
  t762 = extract<23:16>(v8193)
  t763 = extract<15:8>(v8193)
  t764 = (extract<31:0>(v8240) & extract<31:0>(v6796))
  t765 = extract<63:56>(v8366)
  t766 = extract<55:48>(v8366)
  t767 = extract<47:40>(v8366)
  t768 = extract<39:32>(v8366)
  t769 = extract<31:24>(v8366)
  t770 = extract<23:16>(v8366)
  t771 = extract<15:8>(v8366)
  t772 = (extract<31:0>(v8458) & 0x586f6fc)
  t773 = (v8442 - v8435)
  t774 = (extract<31:0>(v8488) | v8465)
  t775 = (v8435 - v8428)
  t776 = (extract<31:0>(v8451) + zext<?>(v8500))
  t777 = (v8506 - v8490)
  t778 = (v8515 + 0x2c37b7e)
  t779 = (extract<31:0>(v8623) & 0xf2535a3)
  t780 = (v8605 - v8566)
  t781 = (extract<31:0>(v8614) + zext<?>(v8640))
  t782 = (v8605 - v8655)
  t783 = (v8646 - (v8630 + zext<?>(v8664)))
  t784 = (v8670 + 0x17929ad1)
  t785 = extract<63:56>(v8738)
  t786 = extract<55:48>(v8738)
  t787 = extract<47:40>(v8738)
  t788 = extract<39:32>(v8738)
  t789 = extract<31:24>(v8738)
  t790 = extract<23:16>(v8738)
  t791 = extract<15:8>(v8738)
  t792 = extract<63:56>(v8730)
  t793 = extract<55:48>(v8730)
  t794 = extract<47:40>(v8730)
  t795 = extract<39:32>(v8730)
  t796 = extract<31:24>(v8730)
  t797 = extract<23:16>(v8730)
  t798 = extract<15:8>(v8730)
  t799 = ((extract<7:0>(v8764) ^ 0x5e) + 0x70)
  t800 = zext<?>(v8825)
  t801 = extract<63:56>(v8841)
  t802 = extract<55:48>(v8841)
  t803 = extract<47:40>(v8841)
  t804 = extract<39:32>(v8841)
  t805 = extract<31:24>(v8841)
  t806 = extract<23:16>(v8841)
  t807 = extract<15:8>(v8841)
  t808 = extract<63:56>(v8874)
  t809 = extract<55:48>(v8874)
  t810 = extract<47:40>(v8874)
  t811 = extract<39:32>(v8874)
  t812 = extract<31:24>(v8874)
  t813 = extract<23:16>(v8874)
  t814 = extract<15:8>(v8874)
  t815 = extract<63:56>(v8971)
  t816 = extract<55:48>(v8971)
  t817 = extract<47:40>(v8971)
  t818 = extract<39:32>(v8971)
  t819 = extract<31:24>(v8971)
  t820 = extract<23:16>(v8971)
  t821 = extract<15:8>(v8971)
  t822 = extract<63:56>(v9026)
  t823 = extract<55:48>(v9026)
  t824 = extract<47:40>(v9026)
  t825 = extract<39:32>(v9026)
  t826 = extract<31:24>(v9026)
  t827 = extract<23:16>(v9026)
  t828 = extract<15:8>(v9026)
  t829 = extract<63:56>(v9099)
  t830 = extract<55:48>(v9099)
  t831 = extract<47:40>(v9099)
  t832 = extract<39:32>(v9099)
  t833 = extract<31:24>(v9099)
  t834 = extract<23:16>(v9099)
  t835 = extract<15:8>(v9099)
  t836 = extract<63:56>(v9126)
  t837 = extract<55:48>(v9126)
  t838 = extract<47:40>(v9126)
  t839 = extract<39:32>(v9126)
  t840 = extract<31:24>(v9126)
  t841 = extract<23:16>(v9126)
  t842 = extract<15:8>(v9126)
  t843 = extract<63:56>(v9185)
  t844 = extract<55:48>(v9185)
  t845 = extract<47:40>(v9185)
  t846 = extract<39:32>(v9185)
  t847 = extract<31:24>(v9185)
  t848 = extract<23:16>(v9185)
  t849 = extract<15:8>(v9185)
  t850 = extract<63:56>(v9356)
  t851 = extract<55:48>(v9356)
  t852 = extract<47:40>(v9356)
  t853 = extract<39:32>(v9356)
  t854 = extract<31:24>(v9356)
  t855 = extract<23:16>(v9356)
  t856 = extract<15:8>(v9356)
  t857 = extract<63:56>(v9332)
  t858 = extract<55:48>(v9332)
  t859 = extract<47:40>(v9332)
  t860 = extract<39:32>(v9332)
  t861 = extract<31:24>(v9332)
  t862 = extract<23:16>(v9332)
  t863 = extract<15:8>(v9332)
  t864 = extract<63:56>(v9340)
  t865 = extract<55:48>(v9340)
  t866 = extract<47:40>(v9340)
  t867 = extract<39:32>(v9340)
  t868 = extract<31:24>(v9340)
  t869 = extract<23:16>(v9340)
  t870 = extract<15:8>(v9340)
  t871 = extract<63:56>(v9372)
  t872 = extract<55:48>(v9372)
  t873 = extract<47:40>(v9372)
  t874 = extract<39:32>(v9372)
  t875 = extract<31:24>(v9372)
  t876 = extract<23:16>(v9372)
  t877 = extract<15:8>(v9372)
  t878 = extract<63:56>(v9362)
  t879 = extract<55:48>(v9362)
  t880 = extract<47:40>(v9362)
  t881 = extract<39:32>(v9362)
  t882 = extract<31:24>(v9362)
  t883 = extract<23:16>(v9362)
  t884 = extract<15:8>(v9362)
  t885 = extract<63:56>(v9370)
  t886 = extract<55:48>(v9370)
  t887 = extract<47:40>(v9370)
  t888 = extract<39:32>(v9370)
  t889 = extract<31:24>(v9370)
  t890 = extract<23:16>(v9370)
  t891 = extract<15:8>(v9370)
  t892 = extract<31:0>(v9376)
  t893 = extract<31:0>(v9326)
  t894 = extract<7:0>(v9594)
  t895 = (0x2 * extract<7:0>(v9594))
  t896 = (0x3 * extract<7:0>(v9594))
  t897 = (0x4 * extract<7:0>(v9594))
  t898 = (0x5 * extract<7:0>(v9594))
  t899 = (0x6 * extract<7:0>(v9594))
  t900 = (0x7 * extract<7:0>(v9594))
  t901 = (0x8 * extract<7:0>(v9594))
  t902 = (0x9 * extract<7:0>(v9594))
  t903 = (0xa * extract<7:0>(v9594))
  t904 = (0xb * extract<7:0>(v9594))
  t905 = (0xc * extract<7:0>(v9594))
  t906 = (0xd * extract<7:0>(v9594))
  t907 = (0xe * extract<7:0>(v9594))
  t908 = (0xf * extract<7:0>(v9594))
  t909 = (0x10 * extract<7:0>(v9594))
  t910 = (0x11 * extract<7:0>(v9594))
  t911 = (0x12 * extract<7:0>(v9594))
  t912 = (0x13 * extract<7:0>(v9594))
  t913 = (0x14 * extract<7:0>(v9594))
  t914 = (0x15 * extract<7:0>(v9594))
  t915 = (0x16 * extract<7:0>(v9594))
  t916 = (0x17 * extract<7:0>(v9594))
  t917 = (0x18 * extract<7:0>(v9594))
  t918 = (0x19 * extract<7:0>(v9594))
  t919 = (0x1a * extract<7:0>(v9594))
  t920 = (0x1b * extract<7:0>(v9594))
  t921 = (0x1c * extract<7:0>(v9594))
  t922 = (0x1d * extract<7:0>(v9594))
  t923 = (0x1e * extract<7:0>(v9594))
  t924 = (0x1f * extract<7:0>(v9594))
  t925 = (0x20 * extract<7:0>(v9594))
  t926 = (0x21 * extract<7:0>(v9594))
  t927 = (0x22 * extract<7:0>(v9594))
  t928 = (0x23 * extract<7:0>(v9594))
  t929 = (0x24 * extract<7:0>(v9594))
  t930 = (0x25 * extract<7:0>(v9594))
  t931 = (0x26 * extract<7:0>(v9594))
  t932 = (0x27 * extract<7:0>(v9594))
  t933 = (0x28 * extract<7:0>(v9594))
  t934 = (0x29 * extract<7:0>(v9594))
  t935 = (0x2a * extract<7:0>(v9594))
  t936 = (0x2b * extract<7:0>(v9594))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140049a0f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a095d8: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x142a095dd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142a095ec: mov rdi, rdx
    rdi = v2805;

    // 0x142a095ef: xor rdi, rax
    rdi = t1;

    // 0x142a095f2: imul rdi, rax
    rdi = t2;

    // 0x142a095f6: mov rcx, rdi
    rcx = v2818;

    // 0x142a095f9: shr rcx, 0x3c
    rcx = t3;

    // 0x142a095fd: mov rsi, rdi
    rsi = v2818;

    // 0x142a09600: shr rsi, 0x20
    rsi = t4;

    // 0x142a09604: shr rsi, cl
    rsi = t5;

    // 0x142a09607: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x142a0960f: xor rsi, rdi
    rsi = t6;

    // 0x142a09612: imul rsi, rax
    rsi = t7;

    // 0x142a09620: mov rdi, rdx
    rdi = v2805;

    // 0x142a09623: xor rdi, rax
    rdi = t8;

    // 0x142a09626: imul rdi, rax
    rdi = t9;

    // 0x142a0962a: mov rcx, rdi
    rcx = v2871;

    // 0x142a0962d: shr rcx, 0x3c
    rcx = t10;

    // 0x142a09631: mov r8, rdi
    r8 = v2871;

    // 0x142a09634: shr r8, 0x20
    r8 = t11;

    // 0x142a09638: shr r8, cl
    r8 = t12;

    // 0x142a0963b: xor r8, rdi
    r8 = t13;

    // 0x142a0963e: imul r8, rax
    r8 = t14;

    // 0x142a09642: xor r8, rsi
    r8 = t15;

    // 0x142a09654: add rax, r8
    rax = t16;

    // 0x142a09661: mov r8, rdx
    r8 = v2805;

    // 0x142a09664: xor r8, rdi
    r8 = t17;

    // 0x142a09667: imul r8, rdi
    r8 = t18;

    // 0x142a0966b: mov rcx, r8
    rcx = v2950;

    // 0x142a0966e: shr rcx, 0x3c
    rcx = t19;

    // 0x142a09672: mov r9, r8
    r9 = v2950;

    // 0x142a09675: shr r9, 0x20
    r9 = t20;

    // 0x142a09679: shr r9, cl
    r9 = t21;

    // 0x142a0967c: xor r9, r8
    r9 = t22;

    // 0x142a0967f: imul r9, rdi
    r9 = t23;

    // 0x142a09683: xor r9, rsi
    r9 = t24;

    // 0x142a0969a: mov r10, rdx
    r10 = v2805;

    // 0x142a0969d: xor r10, rdi
    r10 = t25;

    // 0x142a096a0: imul r10, rdi
    r10 = t26;

    // 0x142a096a4: mov rcx, r10
    rcx = v3010;

    // 0x142a096a7: shr rcx, 0x3c
    rcx = t27;

    // 0x142a096ab: mov r11, r10
    r11 = v3010;

    // 0x142a096ae: shr r11, 0x20
    r11 = t28;

    // 0x142a096b2: shr r11, cl
    r11 = t29;

    // 0x142a096b5: xor r8, r9
    r8 = t30;

    // 0x142a096b8: xor r11, r10
    r11 = t31;

    // 0x142a096bb: imul r11, rdi
    r11 = t32;

    // 0x142a096bf: xor r11, rsi
    r11 = t33;

    // 0x142a096cc: xor rcx, r11
    rcx = t34;

    // 0x142a096d1: or rcx, r8
    rcx = t35;

    // 0x142a096d4: sete dil
    rdi = t36;

    // 0x142a096e2: xor rdx, r8
    rdx = t37;

    // 0x142a096e5: imul rdx, r8
    rdx = t38;

    // 0x142a096e9: mov rcx, rdx
    rcx = v3098;

    // 0x142a096ec: shr rcx, 0x3c
    rcx = t39;

    // 0x142a096f0: mov r9, rdx
    r9 = v3098;

    // 0x142a096f3: shr r9, 0x20
    r9 = t40;

    // 0x142a096f7: shr r9, cl
    r9 = t41;

    // 0x142a096fa: xor r9, rdx
    r9 = t42;

    // 0x142a096fd: imul r9, r8
    r9 = t43;

    // 0x142a09701: xor r9, rsi
    r9 = t44;

    // 0x142a09716: sete cl
    rcx = t45;

    // 0x142a09719: and ecx, edi
    rcx = t46;

    // 0x142a09720: imul rax, rcx
    rax = t47;

    // 0x142a09744: mov r11, rcx
    r11 = v3216;

    // 0x142a09756: sub rdx, rax
    rdx = t48;

    // 0x142a09763: mov r9, r14
    r9 = v2803;

    // 0x142a09766: xor r9, r8
    r9 = t49;

    // 0x142a09769: imul r9, r8
    r9 = t50;

    // 0x142a0976d: mov rcx, r9
    rcx = v3257;

    // 0x142a09770: shr rcx, 0x3c
    rcx = t51;

    // 0x142a09774: mov rsi, r9
    rsi = v3257;

    // 0x142a09777: shr rsi, 0x20
    rsi = t52;

    // 0x142a0977b: shr rsi, cl
    rsi = t53;

    // 0x142a0977e: imul rdx, r11
    rdx = v3238;

    // 0x142a09782: xor rsi, r9
    rsi = t54;

    // 0x142a09785: imul rsi, r8
    rsi = t55;

    // 0x142a09793: mov r9, r14
    r9 = v2803;

    // 0x142a09796: xor r9, r8
    r9 = t56;

    // 0x142a09799: imul r9, r8
    r9 = t57;

    // 0x142a0979d: mov rcx, r9
    rcx = v3312;

    // 0x142a097a0: shr rcx, 0x3c
    rcx = t58;

    // 0x142a097a4: mov r10, r9
    r10 = v3312;

    // 0x142a097a7: shr r10, 0x20
    r10 = t59;

    // 0x142a097ab: shr r10, cl
    r10 = t60;

    // 0x142a097ae: xor r10, r9
    r10 = t61;

    // 0x142a097b1: imul r10, r8
    r10 = t62;

    // 0x142a097b5: xor r10, rsi
    r10 = t63;

    // 0x142a097c2: xor r8, r10
    r8 = t64;

    // 0x142a097cf: mov r10, r14
    r10 = v2803;

    // 0x142a097d2: xor r10, r9
    r10 = t65;

    // 0x142a097d5: imul r10, r9
    r10 = t66;

    // 0x142a097d9: mov rcx, r10
    rcx = v3379;

    // 0x142a097dc: shr rcx, 0x3c
    rcx = t67;

    // 0x142a097e0: mov r11, r10
    r11 = v3379;

    // 0x142a097e3: shr r11, 0x20
    r11 = t68;

    // 0x142a097e7: shr r11, cl
    r11 = t69;

    // 0x142a097ea: xor r11, r10
    r11 = t70;

    // 0x142a097ed: imul r11, r9
    r11 = t71;

    // 0x142a097f1: xor r11, rsi
    r11 = t72;

    // 0x142a097fe: xor rcx, r11
    rcx = t73;

    // 0x142a09801: or rcx, r8
    rcx = t74;

    // 0x142a09804: sete cl
    rcx = t75;

    // 0x142a09807: and dil, cl
    rdi = t76;

    // 0x142a09819: mov r9, r14
    r9 = v2803;

    // 0x142a0981c: xor r9, r8
    r9 = t77;

    // 0x142a0981f: imul r9, r8
    r9 = t78;

    // 0x142a09823: mov rcx, r9
    rcx = v3473;

    // 0x142a09826: shr rcx, 0x3c
    rcx = t79;

    // 0x142a0982a: mov r10, r9
    r10 = v3473;

    // 0x142a0982d: shr r10, 0x20
    r10 = t80;

    // 0x142a09831: shr r10, cl
    r10 = t81;

    // 0x142a09834: xor r10, r9
    r10 = t82;

    // 0x142a09837: imul r10, r8
    r10 = t83;

    // 0x142a0983b: xor r10, rsi
    r10 = t84;

    // 0x142a0984e: sete r8b
    r8 = t85;

    // 0x142a09852: mov r10, r8
    r10 = v3537;

    // 0x142a09855: movzx edi, dil
    rdi = t86;

    // 0x142a09863: mov r9, r14
    r9 = v2803;

    // 0x142a09866: xor r9, r8
    r9 = t87;

    // 0x142a09869: imul r9, r8
    r9 = t88;

    // 0x142a0986d: mov rcx, r9
    rcx = v3556;

    // 0x142a09870: shr rcx, 0x3c
    rcx = t89;

    // 0x142a09874: mov r14, r9
    r14 = v3556;

    // 0x142a09877: shr r14, 0x20
    r14 = t90;

    // 0x142a0987b: shr r14, cl
    r14 = t91;

    // 0x142a0987e: and r10d, edi
    r10 = t92;

    // 0x142a09886: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142a0988e: mov rbp, r12
    rbp = v2673;

    // 0x142a09896: xor r14, r9
    r14 = t93;

    // 0x142a09899: imul r14, r8
    r14 = t94;

    // 0x142a0989d: xor r14, rsi
    r14 = t95;

    // 0x142a098a5: add rdx, rax
    rdx = t96;

    // 0x142a098a8: mov rax, r14
    rax = v3630;

    // 0x142a098ab: sub rax, rdx
    rax = t97;

    // 0x142a098b8: add r15, rax
    r15 = t98;

    // 0x142a098bb: imul r15, r10
    r15 = t99;

    // 0x142a098e1: add r15, rdx
    r15 = t100;

    // 0x142a098ee: mov r10, rcx
    r10 = v3604;

    // 0x142a098f1: mov rdx, rcx
    rdx = v3604;

    // 0x142a098fb: mov rcx, rdx
    rcx = v3727;

    // 0x142a09902: mov rsi, rdx
    rsi = v3727;

    // 0x142a09919: mov r9, r10
    r9 = v3716;

    // 0x142a09923: mov rcx, r9
    rcx = v3774;

    // 0x142a0992a: mov rdx, r9
    rdx = v3774;

    // 0x142a0994c: mov r8, r10
    r8 = v3716;

    // 0x142a09956: mov rcx, r8
    rcx = v3836;

    // 0x142a0995d: mov r9, r8
    r9 = v3836;

    // 0x142a09974: mov rsi, rcx
    rsi = v3867;

    // 0x142a099a6: sub r12, r15
    r12 = t101;

    // 0x142a099b5: mov rcx, rsi
    rcx = v3874;

    // 0x142a099c9: mov r8, r10
    r8 = v3716;

    // 0x142a099d8: mov rcx, r8
    rcx = v3994;

    // 0x142a099df: mov r9, r8
    r9 = v3994;

    // 0x142a09a11: mov r8, rcx
    r8 = v4063;

    // 0x142a09a23: mov rsi, r10
    rsi = v3716;

    // 0x142a09a2d: mov rcx, rsi
    rcx = v4094;

    // 0x142a09a34: mov rdi, rsi
    rdi = v4094;

    // 0x142a09a48: sub rdi, r15
    rdi = t102;

    // 0x142a09a4b: sub rdi, r12
    rdi = v4141;

    // 0x142a09a58: add r11, rdi
    r11 = t103;

    // 0x142a09a83: seta r14b
    r14 = t104;

    // 0x142a09a95: mov rdi, r9
    rdi = v4208;

    // 0x142a09a9f: mov rcx, rdi
    rcx = v4221;

    // 0x142a09aa6: mov rdx, rdi
    rdx = v4221;

    // 0x142a09ac1: mov r10, r9
    r10 = v4208;

    // 0x142a09acb: mov rcx, r10
    rcx = v4272;

    // 0x142a09ad2: mov rax, r10
    rax = v4272;

    // 0x142a09af0: mov r10, r9
    r10 = v4208;

    // 0x142a09afa: mov rcx, r10
    rcx = v4330;

    // 0x142a09b01: mov rbp, r10
    rbp = v4330;

    // 0x142a09b38: add rdx, r15
    rdx = v3706;

    // 0x142a09b45: sub rdi, rdx
    rdi = t105;

    // 0x142a09b65: mov r8, r9
    r8 = v4208;

    // 0x142a09b6f: mov rcx, r8
    rcx = v4461;

    // 0x142a09b76: mov rsi, r8
    rsi = v4461;

    // 0x142a09bb8: mov rcx, r9
    rcx = v4552;

    // 0x142a09bbf: mov rbx, r9
    rbx = v4552;

    // 0x142a09bd3: mov rax, rbx
    rax = v4592;

    // 0x142a09bd6: sub rax, r15
    rax = t106;

    // 0x142a09bd9: sub rax, r12
    rax = v4601;

    // 0x142a09bdc: sub rax, r11
    rax = v4609;

    // 0x142a09bdf: sub rax, rdi
    rax = v4617;

    // 0x142a09bec: add rsi, rax
    rsi = t107;

    // 0x142a09bef: mov rcx, qword ptr [rsp + 0x28]
    rcx = v2673;

    // 0x142a09bf4: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x142a09bf7: add rdx, rax
    rdx = t108;

    // 0x142a09bff: add rdx, rdi
    rdx = v4647;

    // 0x142a09c0c: add rbp, rdx
    rbp = t109;

    // 0x142a09c13: add rbp, rsi
    rbp = v4676;

    // 0x142a09c1b: mov dl, byte ptr [rsp + 5]
    rdx = t110;

    // 0x142a09c1f: or dl, r8b
    rdx = t111;

    // 0x142a09c28: or rsi, r10
    rsi = v4709;

    // 0x142a09c35: imul rdx, rsi
    rdx = v4723;

    // 0x142a09c46: imul rdi, qword ptr [rsp + 8]
    rdi = v2803;

    // 0x142a09c4c: mov r14, qword ptr [rcx + 0xc0]
    r14 = v2390;

    // 0x142a09c58: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x142a09c70: imul rdi, rsi
    rdi = v4780;

    // 0x142a09c8e: mov r11, qword ptr [rsp + 0x38]
    r11 = v3716;

    // 0x142a09c93: sub rdx, r11
    rdx = t112;

    // 0x142a09c96: mov rdi, r10
    rdi = v4536;

    // 0x142a09c99: mov r15, qword ptr [rsp + 0x18]
    r15 = v4424;

    // 0x142a09c9e: or rdi, r15
    rdi = v4819;

    // 0x142a09cc3: or rsi, rdi
    rsi = v4871;

    // 0x142a09cc6: imul rsi, rdx
    rsi = v4809;

    // 0x142a09cca: add rsi, r11
    rsi = t113;

    // 0x142a09cde: mov r12, qword ptr [rsp + 0x70]
    r12 = v3160;

    // 0x142a09ce3: imul rdi, r12
    rdi = t114;

    // 0x142a09ceb: add rdx, rdi
    rdx = t115;

    // 0x142a09cf8: add rsi, rdx
    rsi = t116;

    // 0x142a09cfb: add rdx, qword ptr [rsp + 0x10]
    rdx = t117;

    // 0x142a09d00: mov r8, qword ptr [rsp + 0x68]
    r8 = v3216;

    // 0x142a09d05: imul rsi, r8
    rsi = v4923;

    // 0x142a09d09: sub rdx, rsi
    rdx = t118;

    // 0x142a09d16: add r9, rdx
    r9 = t119;

    // 0x142a09d19: mov rdx, qword ptr [rsp + 0x58]
    rdx = v3586;

    // 0x142a09d1e: imul r9, rdx
    r9 = t120;

    // 0x142a09d22: or rdx, r8
    rdx = t121;

    // 0x142a09d4b: imul r8, r12
    r8 = t122;

    // 0x142a09d4f: add r11, r8
    r11 = t123;

    // 0x142a09d52: imul r11, rdx
    r11 = t124;

    // 0x142a09d56: sub r8, r11
    r8 = t125;

    // 0x142a09d63: add r14, r8
    r14 = t126;

    // 0x142a09d66: mov rax, r15
    rax = v4819;

    // 0x142a09d6d: sub r8, r14
    r8 = v5013;

    // 0x142a09d7a: add r15, r8
    r15 = t127;

    // 0x142a09d87: imul r8, r12
    r8 = t128;

    // 0x142a09d8b: add r11, r8
    r11 = t129;

    // 0x142a09d8e: add r11, r14
    r11 = v5061;

    // 0x142a09d9b: add r8, r11
    r8 = t130;

    // 0x142a09da2: add r8, r15
    r8 = v5079;

    // 0x142a09dac: sub rdi, rsi
    rdi = t131;

    // 0x142a09daf: sub rdi, r9
    rdi = t132;

    // 0x142a09dbc: add r8, rdi
    r8 = t133;

    // 0x142a09dc3: sub rdi, r8
    rdi = v5118;

    // 0x142a09dd0: add r11, rdi
    r11 = t134;

    // 0x142a09ddd: imul rdi, r12
    rdi = t135;

    // 0x142a09de1: add rsi, rdi
    rsi = t136;

    // 0x142a09de4: add rsi, r9
    rsi = t137;

    // 0x142a09deb: add rsi, r8
    rsi = v5172;

    // 0x142a09df8: add rdi, rsi
    rdi = t138;

    // 0x142a09dfb: add rdi, r11
    rdi = v5194;

    // 0x142a09e0f: mov r9, r12
    r9 = v4905;

    // 0x142a09e12: imul rsi, r12
    rsi = t139;

    // 0x142a09e20: add rdi, rsi
    rdi = t140;

    // 0x142a09e27: sub rsi, rdi
    rsi = v5225;

    // 0x142a09e34: add r8, rsi
    r8 = t141;

    // 0x142a09e41: imul rsi, r12
    rsi = t142;

    // 0x142a09e45: add rdi, rsi
    rdi = v5263;

    // 0x142a09e52: add rsi, rdi
    rsi = t143;

    // 0x142a09e59: add rsi, r8
    rsi = v5277;

    // 0x142a09e6d: add rsi, qword ptr [rsp + 0x78]
    rsi = t144;

    // 0x142a09e72: imul rsi, r12
    rsi = t145;

    // 0x142a09e80: sub rdi, rsi
    rdi = t146;

    // 0x142a09e87: mov r11, rax
    r11 = v5031;

    // 0x142a09e8a: sub rbx, rsi
    rbx = t147;

    // 0x142a09e8d: sub rbx, rdi
    rbx = v5338;

    // 0x142a09e9a: add r8, rbx
    r8 = t148;

    // 0x142a09e9d: add rsi, qword ptr [rsp + 0x20]
    rsi = t149;

    // 0x142a09ea2: add rsi, rdi
    rsi = v5364;

    // 0x142a09eaf: add rax, rsi
    rax = t150;

    // 0x142a09eb6: add rax, r8
    rax = v5382;

    // 0x142a09eca: imul rax, r12
    rax = t151;

    // 0x142a09ed8: add rsi, rax
    rsi = t152;

    // 0x142a09edb: imul rsi, rdx
    rsi = t153;

    // 0x142a09edf: mov rdi, qword ptr [rsp + 0x50]
    rdi = v4063;

    // 0x142a09ee4: or rdi, qword ptr [rsp + 0x60]
    rdi = v3944;

    // 0x142a09ee9: sub rax, rsi
    rax = t154;

    // 0x142a09ef6: add rdx, rax
    rdx = t155;

    // 0x142a09efd: sub rax, rdx
    rax = v5442;

    // 0x142a09f0a: add rdi, rax
    rdi = t156;

    // 0x142a09f1b: imul r9, r8
    r9 = t157;

    // 0x142a09f1f: sub rax, rdi
    rax = v5464;

    // 0x142a09f22: add rax, r8
    rax = t158;

    // 0x142a09f29: add r9, qword ptr [rsp + 8]
    r9 = t159;

    // 0x142a09f2e: add r9, rsi
    r9 = t160;

    // 0x142a09f31: add r9, rdx
    r9 = v5520;

    // 0x142a09f34: add r9, rdi
    r9 = v5528;

    // 0x142a09f37: add r9, rax
    r9 = v5536;

    // 0x142a09f44: add rax, r9
    rax = t161;

    // 0x142a09f47: add rax, rbp
    rax = t162;

    // 0x142a09f4a: mov r12, rcx
    r12 = v4643;

    // 0x142a09f54: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5091;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5202;

    // 0x14038d534: mov rsp, r12
    rsp = v5570;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t163;

    // 0x14038d554: add rsp, rax
    rsp = t164;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;

    // 0x14038d56b: mov r12, rsp
    r12 = v5602;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t176;

    // 0x14038d572: sub rsp, 8
    rsp = t177;

    // 0x1411a741c: mov rax, qword ptr [r12]
    rax = v4688;

    // 0x1411a742a: add rcx, rax
    rcx = t178;

    // 0x1411a743b: add rdx, rax
    rdx = t179;

    // 0x1411a7446: add rcx, qword ptr [r12 + 0xc0]
    rcx = t180;

    // 0x1411a7458: add rax, rcx
    rax = t181;

    // 0x14126318a: push rbp
    rsp = t182;

    // 0x14126318b: mov rbp, rsp
    rbp = v6699;

    // 0x14126318e: sub rsp, 0x80
    rsp = t183;

    // 0x141263195: mov rax, qword ptr [r12]
    rax = v6639;

    // 0x14126319d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412631a6: mov rax, qword ptr [r12 + 0x30]
    rax = v4739;

    // 0x1412631b4: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x1412631c5: mov rax, qword ptr [r12 + 0x198]
    rax = v6660;

    // 0x1412631dd: seta r15b
    r15 = t184;

    // 0x1412631eb: xor rdx, rax
    rdx = t185;

    // 0x1412631ee: lea r9, [rbp - 0x80]
    r9 = t186;

    // 0x1412631f2: mov rcx, rsi
    rcx = v6764;

    // 0x1412631f5: sub rcx, r9
    rcx = t187;

    // 0x1412631f8: add rdx, rcx
    rdx = t188;

    // 0x141263205: add r10, rdx
    r10 = t189;

    // 0x141263208: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141263214: imul r10, r15
    r10 = t190;

    // 0x141263224: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14126323c: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141263248: mov r13, qword ptr [r12 + 0x100]
    r13 = v4884;

    // 0x141263254: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141263268: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141263274: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14126327c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141263296: xor r10, rax
    r10 = t191;

    // 0x141263299: add r10, rcx
    r10 = t192;

    // 0x1412632a6: add r13, r10
    r13 = t193;

    // 0x1412632a9: imul r13, r15
    r13 = t194;

    // 0x1412632bc: xor r10, rax
    r10 = t195;

    // 0x1412632bf: add r10, rcx
    r10 = t196;

    // 0x1412632cc: add r14, r10
    r14 = t197;

    // 0x1412632cf: imul r14, r15
    r14 = t198;

    // 0x1412632e1: xor r10, rax
    r10 = t199;

    // 0x1412632e4: add r10, rcx
    r10 = t200;

    // 0x1412632f1: add r14, r10
    r14 = t201;

    // 0x1412632f4: imul r14, r15
    r14 = t202;

    // 0x141263306: xor rdi, rax
    rdi = t203;

    // 0x141263309: add rdi, rcx
    rdi = t204;

    // 0x141263316: add r10, rdi
    r10 = t205;

    // 0x141263319: imul r10, r15
    r10 = t206;

    // 0x14126332b: xor rdi, rax
    rdi = t207;

    // 0x14126332e: add rdi, rcx
    rdi = t208;

    // 0x14126333b: add r10, rdi
    r10 = t209;

    // 0x14126333e: imul r10, r15
    r10 = t210;

    // 0x141263350: xor rsi, rax
    rsi = t211;

    // 0x141263353: add rsi, rcx
    rsi = t212;

    // 0x141263360: add rdi, rsi
    rdi = t213;

    // 0x141263363: imul rdi, r15
    rdi = t214;

    // 0x141263367: mov rdx, qword ptr [rbp - 8]
    rdx = v6919;

    // 0x141263379: xor rsi, rax
    rsi = t215;

    // 0x14126337c: add rsi, rcx
    rsi = t216;

    // 0x141263389: add rcx, rsi
    rcx = t217;

    // 0x14126338c: imul rcx, r15
    rcx = t218;

    // 0x141263390: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6934;

    // 0x1412633a2: xor rcx, rax
    rcx = t219;

    // 0x1412633af: add rdx, rcx
    rdx = t220;

    // 0x1412633bc: xor rsi, rax
    rsi = t221;

    // 0x1412633bf: mov r10, qword ptr [rbp - 0x30]
    r10 = v6764;

    // 0x1412633c3: add rsi, r10
    rsi = t222;

    // 0x1412633d4: add rcx, rsi
    rcx = t223;

    // 0x1412633d7: mov rsi, rcx
    rsi = v7322;

    // 0x1412633da: sub rsi, r9
    rsi = t224;

    // 0x1412633dd: imul rsi, r15
    rsi = t225;

    // 0x1412633ef: xor rdx, rax
    rdx = t226;

    // 0x1412633f2: mov r8, qword ptr [rbp - 0x38]
    r8 = v6854;

    // 0x1412633f6: mov rsi, r8
    rsi = v7364;

    // 0x1412633f9: sub rsi, r9
    rsi = t227;

    // 0x1412633fc: add rsi, rdx
    rsi = t228;

    // 0x141263409: add rdx, rsi
    rdx = t229;

    // 0x14126340c: imul rdx, r15
    rdx = t230;

    // 0x14126341e: mov rcx, rax
    rcx = v6777;

    // 0x141263421: xor rdi, rax
    rdi = t231;

    // 0x14126342e: xor rax, rcx
    rax = t232;

    // 0x141263431: mov rdx, rcx
    rdx = v7411;

    // 0x141263438: sub rax, rdi
    rax = t233;

    // 0x141263445: add rcx, rax
    rcx = t234;

    // 0x141263448: imul rcx, r15
    rcx = t235;

    // 0x14126344c: add rdi, r10
    rdi = t236;

    // 0x14126344f: add rdi, rcx
    rdi = t237;

    // 0x14126345c: xor rax, rdx
    rax = t238;

    // 0x141263469: xor rcx, rdx
    rcx = t239;

    // 0x14126346c: sub rcx, rax
    rcx = t240;

    // 0x141263479: add rdx, rcx
    rdx = t241;

    // 0x14126347c: add rax, r8
    rax = t242;

    // 0x141263489: add r14, rax
    r14 = t243;

    // 0x14126348c: imul rdx, r15
    rdx = t244;

    // 0x14126349a: mov rsi, rbx
    rsi = v6932;

    // 0x14126349d: xor rsi, rax
    rsi = v7538;

    // 0x1412634a4: mov rcx, rsi
    rcx = v7549;

    // 0x1412634ab: mov r13, rsi
    r13 = v7549;

    // 0x1412634b5: add r14, rdx
    r14 = t245;

    // 0x1412634c9: mov rsi, rbx
    rsi = v6932;

    // 0x1412634cc: xor rsi, rdx
    rsi = v7597;

    // 0x1412634d3: mov rcx, rsi
    rcx = v7608;

    // 0x1412634da: mov rax, rsi
    rax = v7608;

    // 0x1412634f1: mov r11, rbx
    r11 = v6932;

    // 0x1412634f4: xor r11, r10
    r11 = v7644;

    // 0x1412634fb: mov rcx, r11
    rcx = v7655;

    // 0x141263502: mov rsi, r11
    rsi = v7655;

    // 0x141263524: mov r10, rbx
    r10 = v6932;

    // 0x141263527: xor r10, rdx
    r10 = v7706;

    // 0x14126352e: mov rcx, r10
    rcx = v7717;

    // 0x141263535: mov r11, r10
    r11 = v7717;

    // 0x141263585: xor rbx, r10
    rbx = v7815;

    // 0x14126358c: mov rcx, rbx
    rcx = v7824;

    // 0x141263593: mov r8, rbx
    r8 = v7824;

    // 0x1412635b9: mov r11, rcx
    r11 = v7888;

    // 0x1412635c6: mov r10, qword ptr [rbp - 0x10]
    r10 = v6867;

    // 0x1412635ca: mov r9, r10
    r9 = v7894;

    // 0x1412635cd: xor r9, r8
    r9 = t246;

    // 0x1412635d0: imul r9, r8
    r9 = t247;

    // 0x1412635d4: mov rcx, r9
    rcx = v7905;

    // 0x1412635d7: shr rcx, 0x3c
    rcx = t248;

    // 0x1412635db: mov rax, r9
    rax = v7905;

    // 0x1412635de: shr rax, 0x20
    rax = t249;

    // 0x1412635e2: shr rax, cl
    rax = t250;

    // 0x1412635fa: xor rax, r9
    rax = t251;

    // 0x1412635fd: imul rax, r8
    rax = t252;

    // 0x14126360b: mov r8, r10
    r8 = v7894;

    // 0x14126360e: xor r8, rdi
    r8 = t253;

    // 0x141263611: imul r8, rdi
    r8 = t254;

    // 0x141263615: mov rcx, r8
    rcx = v7987;

    // 0x141263618: shr rcx, 0x3c
    rcx = t255;

    // 0x14126361c: mov rdx, r8
    rdx = v7987;

    // 0x14126361f: shr rdx, 0x20
    rdx = t256;

    // 0x141263623: shr rdx, cl
    rdx = t257;

    // 0x141263626: xor rdx, r8
    rdx = t258;

    // 0x141263629: imul rdx, rdi
    rdx = t259;

    // 0x14126362d: xor rax, rdx
    rax = t260;

    // 0x14126363a: mov r8, r10
    r8 = v7894;

    // 0x14126363d: xor r8, rdi
    r8 = t261;

    // 0x141263640: imul r8, rdi
    r8 = t262;

    // 0x141263644: mov rcx, r8
    rcx = v8045;

    // 0x141263647: shr rcx, 0x3c
    rcx = t263;

    // 0x14126364b: mov r9, r8
    r9 = v8045;

    // 0x14126364e: shr r9, 0x20
    r9 = t264;

    // 0x141263652: shr r9, cl
    r9 = t265;

    // 0x14126365f: xor rcx, rax
    rcx = t266;

    // 0x141263662: xor r9, r8
    r9 = t267;

    // 0x141263665: imul r9, rdi
    r9 = t268;

    // 0x141263669: xor r9, rdx
    r9 = t269;

    // 0x141263676: xor rdi, r9
    rdi = t270;

    // 0x141263679: or rdi, rcx
    rdi = t271;

    // 0x141263686: mov r8, r10
    r8 = v7894;

    // 0x141263689: xor r8, rax
    r8 = t272;

    // 0x14126368c: imul r8, rax
    r8 = t273;

    // 0x141263690: mov rcx, r8
    rcx = v8128;

    // 0x141263693: shr rcx, 0x3c
    rcx = t274;

    // 0x141263697: mov r9, r8
    r9 = v8128;

    // 0x14126369a: shr r9, 0x20
    r9 = t275;

    // 0x14126369e: shr r9, cl
    r9 = t276;

    // 0x1412636a1: xor r9, r8
    r9 = t277;

    // 0x1412636a4: imul r9, rax
    r9 = t278;

    // 0x1412636a8: xor r9, rdx
    r9 = t279;

    // 0x1412636b5: xor rcx, r9
    rcx = t280;

    // 0x1412636bc: mov rax, qword ptr [rbp - 0x28]
    rax = v7411;

    // 0x1412636c0: mov r8d, eax
    r8 = t281;

    // 0x1412636c3: and r8d, r15d
    r8 = t282;

    // 0x1412636d4: sub rax, rsi
    rax = v8212;

    // 0x1412636d7: imul rax, r8
    rax = t283;

    // 0x1412636de: or rcx, rdi
    rcx = t284;

    // 0x1412636e1: sete r11b
    r11 = t285;

    // 0x1412636ef: mov r9, r10
    r9 = v7894;

    // 0x1412636f2: xor r9, r8
    r9 = t286;

    // 0x1412636f5: imul r9, r8
    r9 = t287;

    // 0x1412636f9: mov rcx, r9
    rcx = v8253;

    // 0x1412636fc: shr rcx, 0x3c
    rcx = t288;

    // 0x141263700: mov rdi, r9
    rdi = v8253;

    // 0x141263703: shr rdi, 0x20
    rdi = t289;

    // 0x141263707: shr rdi, cl
    rdi = t290;

    // 0x14126370a: and r11d, r15d
    r11 = t291;

    // 0x14126370d: xor rdi, r9
    rdi = t292;

    // 0x141263710: imul rdi, r8
    rdi = t293;

    // 0x141263714: xor rdi, rdx
    rdi = t294;

    // 0x141263717: mov rcx, rdi
    rcx = v8301;

    // 0x14126371a: sub rcx, rsi
    rcx = v8308;

    // 0x14126371d: sub rcx, rax
    rcx = t295;

    // 0x14126372a: add rdx, rcx
    rdx = t296;

    // 0x14126372d: add rsi, qword ptr [rbp - 0x40]
    rsi = v6721;

    // 0x141263731: add rsi, rax
    rsi = t297;

    // 0x14126373e: add rax, rsi
    rax = t298;

    // 0x141263741: imul rdx, r11
    rdx = t299;

    // 0x141263745: add rax, rdx
    rax = t300;

    // 0x141263756: mov r9, qword ptr [rbp - 0x20]
    r9 = v6837;

    // 0x14126375a: mov rdx, r9
    rdx = v8387;

    // 0x14126375d: and rdx, rax
    rdx = t301;

    // 0x141263760: add rdx, rdx
    rdx = t302;

    // 0x141263763: add rax, r9
    rax = t303;

    // 0x141263766: mov rsi, rax
    rsi = v8406;

    // 0x141263769: sub rax, rdx
    rax = t304;

    // 0x141263776: mov r8, r9
    r8 = v8387;

    // 0x141263779: and r8, rdx
    r8 = t305;

    // 0x14126377c: and rsi, rdx
    rsi = t306;

    // 0x14126377f: and rax, rdx
    rax = t307;

    // 0x141263782: mov rdx, r9
    rdx = v8387;

    // 0x141263785: shr rdx, 0x25
    rdx = t308;

    // 0x141263789: shr r9, 0x24
    r9 = t309;

    // 0x14126378d: and r9d, 0x586f6fc
    r9 = t310;

    // 0x141263799: seta bl
    rbx = t311;

    // 0x14126379c: or ebx, r9d
    rbx = t312;

    // 0x1412637a2: adc edx, 0
    rdx = t313;

    // 0x1412637a5: sub edx, ebx
    rdx = t314;

    // 0x1412637a7: add edx, 0x2c37b7e
    rdx = t315;

    // 0x1412637ad: shl rdx, 0x25
    rdx = t316;

    // 0x1412637b1: or rdx, rax
    rdx = t317;

    // 0x1412637be: mov r14, qword ptr [rbp - 0x50]
    r14 = v6734;

    // 0x1412637c2: and rax, r14
    rax = t318;

    // 0x1412637c5: add rax, rax
    rax = t319;

    // 0x1412637d2: lea rsi, [r14 + r9]
    rsi = t320;

    // 0x1412637d6: mov rbx, rsi
    rbx = v8568;

    // 0x1412637d9: sub rsi, rax
    rsi = t321;

    // 0x1412637dc: mov r8, r14
    r8 = v8549;

    // 0x1412637df: sub r8, rdx
    r8 = t322;

    // 0x1412637e7: mov r10, r11
    r10 = v8283;

    // 0x1412637ea: or r10, qword ptr [rbp - 0x18]
    r10 = t323;

    // 0x1412637f8: and rbx, rcx
    rbx = t324;

    // 0x1412637fb: mov r15, r14
    r15 = v8549;

    // 0x1412637fe: shr r15, 0x23
    r15 = t325;

    // 0x141263802: mov rax, r14
    rax = v8549;

    // 0x141263805: shr rax, 0x22
    rax = t326;

    // 0x141263809: and eax, 0xf2535a3
    rax = t327;

    // 0x141263811: adc r15d, 0
    r15 = t328;

    // 0x141263815: and rsi, rcx
    rsi = t329;

    // 0x14126381b: sbb r15d, eax
    r15 = t330;

    // 0x14126381e: add r15d, 0x17929ad1
    r15 = t331;

    // 0x141263825: shl r15, 0x23
    r15 = t332;

    // 0x141263829: or r15, rsi
    r15 = t333;

    // 0x14126382c: sub r15, rdx
    r15 = t334;

    // 0x14126382f: sub r15, r8
    r15 = v8702;

    // 0x141263832: imul r15, r10
    r15 = t335;

    // 0x141263836: add r15, r8
    r15 = v8718;

    // 0x141263839: add r15, rdx
    r15 = t336;

    // 0x14126383c: mov rax, qword ptr [rbp - 0x10]
    rax = v8366;

    // 0x141263853: mov rax, qword ptr [rbp - 0x28]
    rax = v7411;

    // 0x141263857: xor rdx, rax
    rdx = t337;

    // 0x141263864: xor r8, rax
    r8 = t338;

    // 0x141263871: xor rsi, rax
    rsi = t339;

    // 0x141263874: xor al, 0x5e
    rax = t340;

    // 0x141263876: add al, 0x70
    rax = t341;

    // 0x141263878: mov r9, qword ptr [rbp - 0x78]
    r9 = v6747;

    // 0x14126387c: mov rcx, r9
    rcx = v8806;

    // 0x14126387f: and rcx, 0xffffffffffffff00
    rcx = t342;

    // 0x141263886: sub rcx, r9
    rcx = t343;

    // 0x141263889: movzx eax, al
    rax = t344;

    // 0x14126388c: add rcx, rax
    rcx = t345;

    // 0x14126388f: imul rcx, r10
    rcx = t346;

    // 0x141263893: add rcx, r9
    rcx = t347;

    // 0x14126389b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6837;

    // 0x14126389f: sub r14, rcx
    r14 = t348;

    // 0x1412638a2: imul r14, r10
    r14 = t349;

    // 0x1412638a6: add r14, rcx
    r14 = t350;

    // 0x1412638b1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6880;

    // 0x1412638b5: sub rcx, rdx
    rcx = t351;

    // 0x1412638c2: add rax, rcx
    rax = t352;

    // 0x1412638c5: mov rbx, qword ptr [rbp - 8]
    rbx = v7947;

    // 0x1412638cd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7301;

    // 0x1412638d1: sub rcx, rdx
    rcx = t353;

    // 0x1412638d4: sub rcx, rax
    rcx = v8921;

    // 0x1412638d7: mov r9, rcx
    r9 = v8929;

    // 0x1412638e4: add rcx, r9
    rcx = t354;

    // 0x1412638e7: add rax, rdx
    rax = v8766;

    // 0x1412638f4: add rdx, rax
    rdx = t355;

    // 0x1412638f7: imul rcx, r10
    rcx = t356;

    // 0x1412638fb: add rdx, rcx
    rdx = t357;

    // 0x141263906: mov rax, qword ptr [rbp - 0x30]
    rax = v6764;

    // 0x14126390a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6893;

    // 0x14126390e: sub rax, rdx
    rax = t358;

    // 0x141263911: add rax, r8
    rax = t359;

    // 0x141263914: mov rcx, rax
    rcx = v9002;

    // 0x141263921: add rax, rcx
    rax = t360;

    // 0x141263924: imul rax, r10
    rax = t361;

    // 0x141263928: add rax, rdx
    rax = t362;

    // 0x141263933: mov rax, qword ptr [rbp - 0x68]
    rax = v6906;

    // 0x141263937: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6949;

    // 0x14126393b: sub rcx, rax
    rcx = t363;

    // 0x141263942: sub rsi, rax
    rsi = t364;

    // 0x141263945: add rax, rcx
    rax = v9045;

    // 0x141263948: sub rsi, rcx
    rsi = v9061;

    // 0x141263955: add rcx, rsi
    rcx = t365;

    // 0x141263958: imul rcx, r10
    rcx = t366;

    // 0x14126395c: add rcx, rax
    rcx = t367;

    // 0x141263971: imul rax, r11
    rax = t368;

    // 0x14126397f: add rcx, rax
    rcx = t369;

    // 0x14126398a: sub rdi, r13
    rdi = t370;

    // 0x141263997: add rax, rdi
    rax = t371;

    // 0x14126399a: add r13, qword ptr [rbp - 0x40]
    r13 = t372;

    // 0x1412639a8: add rcx, r13
    rcx = t373;

    // 0x1412639ab: imul rax, r11
    rax = t374;

    // 0x1412639af: add rcx, rax
    rcx = t375;

    // 0x1412639c4: mov rsi, rbx
    rsi = v8913;

    // 0x1412639d5: add rcx, rax
    rcx = v9212;

    // 0x1412639d8: imul rcx, qword ptr [rbp - 0x18]
    rcx = t376;

    // 0x1412639eb: sub rax, rcx
    rax = t377;

    // 0x1412639ee: add rax, rdx
    rax = t378;

    // 0x1412639f1: imul rax, r11
    rax = t379;

    // 0x1412639f5: add rsi, qword ptr [rbp - 0x38]
    rsi = v6854;

    // 0x1412639f9: add rsi, rcx
    rsi = t380;

    // 0x1412639fc: add rsi, rax
    rsi = t381;

    // 0x1412639ff: add rsi, qword ptr [rbp - 0x10]
    rsi = t382;

    // 0x141263a0d: add rax, rsi
    rax = t383;

    // 0x141263a10: add rsp, 0x80
    rsp = t384;

    // 0x141263a17: pop rbp
    rbp = v5580;
    rsp = t385;

    // 0x140473eee: mov rsp, r12
    rsp = v6616;

    // 0x140473ef1: call 0x14038d18e
    rsp = t386;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8730;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8841;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8874;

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
    rax = v8971;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9026;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4884;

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
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9099;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t387;

    // 0x140473ef6: lea rsp, [rsp + 0x1c0]
    rsp = t388;

    // 0x140473efe: call qword ptr [rsp + 8]
    rsp = t389;

    // 0x14023c551: push r15
    rsp = t390;

    // 0x14023c553: push r14
    rsp = t391;

    // 0x14023c555: push r12
    rsp = t392;

    // 0x14023c557: push rsi
    rsp = t393;

    // 0x14023c558: push rdi
    rsp = t394;

    // 0x14023c559: push rbp
    rsp = t395;

    // 0x14023c55a: push rbx
    rsp = t396;

    // 0x14023c55b: sub rsp, 0x20
    rsp = t397;

    // 0x14023c55f: mov ebp, edx
    rbp = t398;

    // 0x14023c561: mov ebx, r8d
    rbx = t399;

    // 0x14023c564: mov rsi, rcx
    rsi = v9320;

    // 0x14023c571: mov rdx, rcx
    rdx = v9320;

    // 0x14023c574: imul rdx, rax
    rdx = t400;

    // 0x14023c578: mov r15, rdx
    r15 = v9502;

    // 0x14023c57b: shr r15, 0x20
    r15 = t401;

    // 0x14023c57f: mov rcx, rdx
    rcx = v9502;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t402;

    // 0x14023c586: shr r15, cl
    r15 = t403;

    // 0x14023c593: xor r15, rdx
    r15 = t404;

    // 0x14023c596: imul r15, rax
    r15 = t405;

    // 0x14023c59a: xor r15, rsi
    r15 = t406;

    // 0x14023c5a7: imul rax, r15
    rax = t407;

    // 0x14023c5b5: xor r14, rsi
    r14 = t408;

    // 0x14023c5b8: xor r14, rax
    r14 = t409;

    // 0x14023c5c5: imul rax, r15
    rax = t410;

    // 0x14023c5d3: xor rdx, rax
    rdx = t411;

    // 0x14023c5d6: imul r12, r15
    r12 = t412;

    // 0x14023c5e1: sub rax, r12
    rax = t413;

    // 0x14023c5e4: mov rcx, r14
    rcx = v9566;

    // 0x14023c5e7: call rax
    rsp = t414;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t415;
    *(uint8_t*)0x7fff001fee4e = t416;
    *(uint8_t*)0x7fff001fee4d = t417;
    *(uint8_t*)0x7fff001fee4c = t418;
    *(uint8_t*)0x7fff001fee4b = t419;
    *(uint8_t*)0x7fff001fee4a = t420;
    *(uint8_t*)0x7fff001fee49 = t421;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t422;
    *(uint8_t*)0x7fff001fee76 = t423;
    *(uint8_t*)0x7fff001fee75 = t424;
    *(uint8_t*)0x7fff001fee74 = t425;
    *(uint8_t*)0x7fff001fee73 = t426;
    *(uint8_t*)0x7fff001fee72 = t427;
    *(uint8_t*)0x7fff001fee71 = t428;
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
    *(uint8_t*)0x7fff001fee97 = t429;
    *(uint8_t*)0x7fff001fee96 = t430;
    *(uint8_t*)0x7fff001fee95 = t431;
    *(uint8_t*)0x7fff001fee94 = t432;
    *(uint8_t*)0x7fff001fee93 = t433;
    *(uint8_t*)0x7fff001fee92 = t434;
    *(uint8_t*)0x7fff001fee91 = t435;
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
    *(uint8_t*)0x7fff001feecf = t436;
    *(uint8_t*)0x7fff001feece = t437;
    *(uint8_t*)0x7fff001feecd = t438;
    *(uint8_t*)0x7fff001feecc = t439;
    *(uint8_t*)0x7fff001feecb = t440;
    *(uint8_t*)0x7fff001feeca = t441;
    *(uint8_t*)0x7fff001feec9 = t442;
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
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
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
    *(uint8_t*)0x7fff001fef2f = t450;
    *(uint8_t*)0x7fff001fef2e = t451;
    *(uint8_t*)0x7fff001fef2d = t452;
    *(uint8_t*)0x7fff001fef2c = t453;
    *(uint8_t*)0x7fff001fef2b = t454;
    *(uint8_t*)0x7fff001fef2a = t455;
    *(uint8_t*)0x7fff001fef29 = t456;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t457;
    *(uint8_t*)0x7fff001fef3e = t458;
    *(uint8_t*)0x7fff001fef3d = t459;
    *(uint8_t*)0x7fff001fef3c = t460;
    *(uint8_t*)0x7fff001fef3b = t461;
    *(uint8_t*)0x7fff001fef3a = t462;
    *(uint8_t*)0x7fff001fef39 = t463;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t464;
    *(uint8_t*)0x7fff001fef46 = t465;
    *(uint8_t*)0x7fff001fef45 = t466;
    *(uint8_t*)0x7fff001fef44 = t467;
    *(uint8_t*)0x7fff001fef43 = t468;
    *(uint8_t*)0x7fff001fef42 = t469;
    *(uint8_t*)0x7fff001fef41 = t470;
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
    *(uint8_t*)0x7fff001fef67 = t471;
    *(uint8_t*)0x7fff001fef66 = t472;
    *(uint8_t*)0x7fff001fef65 = t473;
    *(uint8_t*)0x7fff001fef64 = t474;
    *(uint8_t*)0x7fff001fef63 = t475;
    *(uint8_t*)0x7fff001fef62 = t476;
    *(uint8_t*)0x7fff001fef61 = t477;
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
    *(uint8_t*)0x7fff001fef97 = t478;
    *(uint8_t*)0x7fff001fef96 = t479;
    *(uint8_t*)0x7fff001fef95 = t480;
    *(uint8_t*)0x7fff001fef94 = t481;
    *(uint8_t*)0x7fff001fef93 = t482;
    *(uint8_t*)0x7fff001fef92 = t483;
    *(uint8_t*)0x7fff001fef91 = t484;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t485;
    *(uint8_t*)0x7fff001fef9e = t486;
    *(uint8_t*)0x7fff001fef9d = t487;
    *(uint8_t*)0x7fff001fef9c = t488;
    *(uint8_t*)0x7fff001fef9b = t489;
    *(uint8_t*)0x7fff001fef9a = t490;
    *(uint8_t*)0x7fff001fef99 = t491;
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
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403954c8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140049a20: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140049a2e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140049a43: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142a095d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t471;
    *(uint8_t*)0x7fff001fee36 = t472;
    *(uint8_t*)0x7fff001fee35 = t473;
    *(uint8_t*)0x7fff001fee34 = t474;
    *(uint8_t*)0x7fff001fee33 = t475;
    *(uint8_t*)0x7fff001fee32 = t476;
    *(uint8_t*)0x7fff001fee31 = t477;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a09645: mov qword ptr [rsp + 0x78], r8
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2e = t500;
    *(uint8_t*)0x7fff001fee2d = t501;
    *(uint8_t*)0x7fff001fee2c = t502;
    *(uint8_t*)0x7fff001fee2b = t503;
    *(uint8_t*)0x7fff001fee2a = t504;
    *(uint8_t*)0x7fff001fee29 = t505;
    *(uint64_t*)0x7fff001fee28 = v2911;

    // 0x142a0970e: cmp r9, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x142a09719: and ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x142a0971b: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint64_t*)0x7fff001fee20 = v3160;

    // 0x142a09730: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7e98013a3d4ae0c;

    // 0x142a09747: mov qword ptr [rsp + 0x68], rcx
    *(uint64_t*)0x7fff001fee18 = v3216;

    // 0x142a09814: mov qword ptr [rsp + 8], r14
    *(uint8_t*)0x7fff001fedbf = t515;
    *(uint8_t*)0x7fff001fedbe = t516;
    *(uint8_t*)0x7fff001fedbd = t517;
    *(uint8_t*)0x7fff001fedbc = t518;
    *(uint8_t*)0x7fff001fedbb = t519;
    *(uint8_t*)0x7fff001fedba = t520;
    *(uint8_t*)0x7fff001fedb9 = t521;
    *(uint64_t*)0x7fff001fedb8 = v2803;

    // 0x142a0984b: cmp r10, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x142a09855: movzx edi, dil
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x142a0987e: and r10d, edi
    *(bytes<0>*)<sym> = t525;

    // 0x142a09881: mov qword ptr [rsp + 0x58], r10
    *(uint8_t*)0x7fff001fee0f = t526;
    *(uint8_t*)0x7fff001fee0e = t527;
    *(uint8_t*)0x7fff001fee0d = t528;
    *(uint8_t*)0x7fff001fee0c = t529;
    *(uint8_t*)0x7fff001fee0b = t530;
    *(uint8_t*)0x7fff001fee0a = t531;
    *(uint8_t*)0x7fff001fee09 = t532;
    *(uint64_t*)0x7fff001fee08 = v3586;

    // 0x142a09891: mov qword ptr [rsp + 0x28], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x142a098a0: mov qword ptr [rsp + 0x10], r14
    *(uint8_t*)0x7fff001fedc7 = t533;
    *(uint8_t*)0x7fff001fedc6 = t534;
    *(uint8_t*)0x7fff001fedc5 = t535;
    *(uint8_t*)0x7fff001fedc4 = t536;
    *(uint8_t*)0x7fff001fedc3 = t537;
    *(uint8_t*)0x7fff001fedc2 = t538;
    *(uint8_t*)0x7fff001fedc1 = t539;
    *(uint64_t*)0x7fff001fedc0 = v3630;

    // 0x142a098c9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfc5c38202fc953e1;

    // 0x142a098db: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfc5c38202fc953e2;

    // 0x142a09977: mov qword ptr [rsp + 0x48], rcx
    *(uint64_t*)0x7fff001fedf8 = v3867;

    // 0x142a09993: mov qword ptr [rsp + 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3907;

    // 0x142a099ac: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fee10 = v3944;

    // 0x142a099cc: mov qword ptr [rsp + 0x38], r10
    *(uint64_t*)0x7fff001fede8 = v3716;

    // 0x142a09a14: mov qword ptr [rsp + 0x50], rcx
    *(uint64_t*)0x7fff001fee00 = v4063;

    // 0x142a09a69: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa4228e573ba7077f;

    // 0x142a09a7b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa4228e573ba70780;

    // 0x142a09a7e: mov qword ptr [rsp + 0x30], rbx
    *(uint64_t*)0x7fff001fede0 = v2847;

    // 0x142a09b4c: mov qword ptr [rsp + 0x18], rsi
    *(uint64_t*)0x7fff001fedc8 = v4424;

    // 0x142a09b9a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xca62dd38c1d34458;

    // 0x142a09bfa: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fedd0 = v4645;

    // 0x142a09c53: mov qword ptr [rsp + 8], r14
    *(uint64_t*)0x7fff001fedb8 = v4743;

    // 0x142a09c5f: mov qword ptr [rcx], rbp
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v4688;

    // 0x142a09c62: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t547;
    *(uint8_t*)0x7fff001fee76 = t548;
    *(uint8_t*)0x7fff001fee75 = t549;
    *(uint8_t*)0x7fff001fee74 = t550;
    *(uint8_t*)0x7fff001fee73 = t551;
    *(uint8_t*)0x7fff001fee72 = t552;
    *(uint8_t*)0x7fff001fee71 = t553;
    *(uint64_t*)0x7fff001fee70 = v4739;

    // 0x142a09cae: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v4803;

    // 0x142a09ccd: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t554;
    *(uint8_t*)0x7fff001fef46 = t555;
    *(uint8_t*)0x7fff001fef45 = t556;
    *(uint8_t*)0x7fff001fef44 = t557;
    *(uint8_t*)0x7fff001fef43 = t558;
    *(uint8_t*)0x7fff001fef42 = t559;
    *(uint8_t*)0x7fff001fef41 = t560;
    *(uint64_t*)0x7fff001fef40 = v4884;

    // 0x142a09da5: mov qword ptr [rcx + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t561;
    *(uint8_t*)0x7fff001fefde = t562;
    *(uint8_t*)0x7fff001fefdd = t563;
    *(uint8_t*)0x7fff001fefdc = t564;
    *(uint8_t*)0x7fff001fefdb = t565;
    *(uint8_t*)0x7fff001fefda = t566;
    *(uint8_t*)0x7fff001fefd9 = t567;
    *(uint64_t*)0x7fff001fefd8 = v5091;

    // 0x142a09dfe: mov qword ptr [rcx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t568;
    *(uint8_t*)0x7fff001fefe6 = t569;
    *(uint8_t*)0x7fff001fefe5 = t570;
    *(uint8_t*)0x7fff001fefe4 = t571;
    *(uint8_t*)0x7fff001fefe3 = t572;
    *(uint8_t*)0x7fff001fefe2 = t573;
    *(uint8_t*)0x7fff001fefe1 = t574;
    *(uint64_t*)0x7fff001fefe0 = v5202;

    // 0x142a09e5c: mov qword ptr [rcx + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t575;
    *(uint8_t*)0x7fff001fefee = t576;
    *(uint8_t*)0x7fff001fefed = t577;
    *(uint8_t*)0x7fff001fefec = t578;
    *(uint8_t*)0x7fff001fefeb = t579;
    *(uint8_t*)0x7fff001fefea = t580;
    *(uint8_t*)0x7fff001fefe9 = t581;
    *(uint64_t*)0x7fff001fefe8 = v5289;

    // 0x142a09eb9: mov qword ptr [rcx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t582;
    *(uint8_t*)0x7fff001feff6 = t583;
    *(uint8_t*)0x7fff001feff5 = t584;
    *(uint8_t*)0x7fff001feff4 = t585;
    *(uint8_t*)0x7fff001feff3 = t586;
    *(uint8_t*)0x7fff001feff2 = t587;
    *(uint8_t*)0x7fff001feff1 = t588;
    *(uint64_t*)0x7fff001feff0 = v5394;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5584;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t589;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feca7 = v2075;
    *(uint8_t*)0x7fff001feca6 = v2076;
    *(uint8_t*)0x7fff001feca5 = v2077;
    *(uint8_t*)0x7fff001feca4 = v2078;
    *(uint8_t*)0x7fff001feca3 = v2079;
    *(uint8_t*)0x7fff001feca2 = v2080;
    *(uint8_t*)0x7fff001feca1 = v2081;
    *(uint8_t*)0x7fff001fec9f = v4759;
    *(uint8_t*)0x7fff001fec9e = v4760;
    *(uint8_t*)0x7fff001fec9d = v4761;
    *(uint8_t*)0x7fff001fec9c = v4762;
    *(uint8_t*)0x7fff001fec9b = v4763;
    *(uint8_t*)0x7fff001fec9a = v4764;
    *(uint8_t*)0x7fff001fec99 = v4765;
    *(uint128_t*)0x7fff001fec98 = v5617;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint128_t*)0x7fff001feca8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint128_t*)0x7fff001fecb8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t590;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecd7 = v2143;
    *(uint8_t*)0x7fff001fecd6 = v2144;
    *(uint8_t*)0x7fff001fecd5 = v2145;
    *(uint8_t*)0x7fff001fecd4 = v2146;
    *(uint8_t*)0x7fff001fecd3 = v2147;
    *(uint8_t*)0x7fff001fecd2 = v2148;
    *(uint8_t*)0x7fff001fecd1 = v2149;
    *(uint8_t*)0x7fff001fecd0 = v2150;
    *(uint8_t*)0x7fff001feccf = v4770;
    *(uint8_t*)0x7fff001fecce = v4771;
    *(uint8_t*)0x7fff001feccd = v4772;
    *(uint8_t*)0x7fff001feccc = v4773;
    *(uint8_t*)0x7fff001feccb = v4774;
    *(uint8_t*)0x7fff001fecca = v4775;
    *(uint8_t*)0x7fff001fecc9 = v4776;
    *(uint128_t*)0x7fff001fecc8 = v5732;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint128_t*)0x7fff001fecd8 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecf7 = v2184;
    *(uint8_t*)0x7fff001fecf6 = v2185;
    *(uint8_t*)0x7fff001fecf5 = v2186;
    *(uint8_t*)0x7fff001fecf4 = v2187;
    *(uint8_t*)0x7fff001fecf3 = v2188;
    *(uint8_t*)0x7fff001fecf2 = v2189;
    *(uint8_t*)0x7fff001fecf1 = v2190;
    *(uint8_t*)0x7fff001fecf0 = v2191;
    *(uint8_t*)0x7fff001fecef = v2165;
    *(uint8_t*)0x7fff001fecee = v2166;
    *(uint8_t*)0x7fff001feced = v2167;
    *(uint8_t*)0x7fff001fecec = v2168;
    *(uint8_t*)0x7fff001feceb = v2169;
    *(uint8_t*)0x7fff001fecea = v2170;
    *(uint8_t*)0x7fff001fece9 = v2171;
    *(uint128_t*)0x7fff001fece8 = v5809;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint128_t*)0x7fff001fecf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint128_t*)0x7fff001fed08 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t592;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed27 = v2233;
    *(uint8_t*)0x7fff001fed26 = v2234;
    *(uint8_t*)0x7fff001fed25 = v2235;
    *(uint8_t*)0x7fff001fed24 = v2236;
    *(uint8_t*)0x7fff001fed23 = v2237;
    *(uint8_t*)0x7fff001fed22 = v2238;
    *(uint8_t*)0x7fff001fed21 = v2239;
    *(uint8_t*)0x7fff001fed1f = v2214;
    *(uint8_t*)0x7fff001fed1e = v2215;
    *(uint8_t*)0x7fff001fed1d = v2216;
    *(uint8_t*)0x7fff001fed1c = v2217;
    *(uint8_t*)0x7fff001fed1b = v2218;
    *(uint8_t*)0x7fff001fed1a = v2219;
    *(uint8_t*)0x7fff001fed19 = v2220;
    *(uint128_t*)0x7fff001fed18 = v5924;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed28 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint128_t*)0x7fff001fed38 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint128_t*)0x7fff001fed58 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t593;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed87 = v2450;
    *(uint8_t*)0x7fff001fed86 = v2451;
    *(uint8_t*)0x7fff001fed85 = v2452;
    *(uint8_t*)0x7fff001fed84 = v2453;
    *(uint8_t*)0x7fff001fed83 = v2454;
    *(uint8_t*)0x7fff001fed82 = v2455;
    *(uint8_t*)0x7fff001fed81 = v2456;
    *(uint8_t*)0x7fff001fed80 = v2457;
    *(uint8_t*)0x7fff001fed7f = v2431;
    *(uint8_t*)0x7fff001fed7e = v2432;
    *(uint8_t*)0x7fff001fed7d = v2433;
    *(uint8_t*)0x7fff001fed7c = v2434;
    *(uint8_t*)0x7fff001fed7b = v2435;
    *(uint8_t*)0x7fff001fed7a = v2436;
    *(uint8_t*)0x7fff001fed79 = v2437;
    *(uint128_t*)0x7fff001fed78 = v6153;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t594;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = v2472;
    *(uint8_t*)0x7fff001fed96 = v2473;
    *(uint8_t*)0x7fff001fed95 = v2474;
    *(uint8_t*)0x7fff001fed94 = v2475;
    *(uint8_t*)0x7fff001fed93 = v2476;
    *(uint8_t*)0x7fff001fed92 = v2477;
    *(uint8_t*)0x7fff001fed91 = v2478;
    *(uint8_t*)0x7fff001fed8f = v4845;
    *(uint8_t*)0x7fff001fed8e = v4846;
    *(uint8_t*)0x7fff001fed8d = v4847;
    *(uint8_t*)0x7fff001fed8c = v4848;
    *(uint8_t*)0x7fff001fed8b = v4849;
    *(uint8_t*)0x7fff001fed8a = v4850;
    *(uint8_t*)0x7fff001fed89 = v4851;
    *(uint128_t*)0x7fff001fed88 = v6192;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t595;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = v2494;
    *(uint8_t*)0x7fff001feda6 = v2495;
    *(uint8_t*)0x7fff001feda5 = v2496;
    *(uint8_t*)0x7fff001feda4 = v2497;
    *(uint8_t*)0x7fff001feda3 = v2498;
    *(uint8_t*)0x7fff001feda2 = v2499;
    *(uint8_t*)0x7fff001feda1 = v2500;
    *(uint8_t*)0x7fff001feda0 = v2501;
    *(uint8_t*)0x7fff001fed9f = v4893;
    *(uint8_t*)0x7fff001fed9e = v4894;
    *(uint8_t*)0x7fff001fed9d = v4895;
    *(uint8_t*)0x7fff001fed9c = v4896;
    *(uint8_t*)0x7fff001fed9b = v4897;
    *(uint8_t*)0x7fff001fed9a = v4898;
    *(uint8_t*)0x7fff001fed99 = v4899;
    *(uint128_t*)0x7fff001fed98 = v6231;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t596;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = v2535;
    *(uint8_t*)0x7fff001fedc6 = v2536;
    *(uint8_t*)0x7fff001fedc5 = v2537;
    *(uint8_t*)0x7fff001fedc4 = v2538;
    *(uint8_t*)0x7fff001fedc3 = v2539;
    *(uint8_t*)0x7fff001fedc2 = v2540;
    *(uint8_t*)0x7fff001fedc1 = v2541;
    *(uint8_t*)0x7fff001fedbf = v2524;
    *(uint8_t*)0x7fff001fedbe = v2525;
    *(uint8_t*)0x7fff001fedbd = v2526;
    *(uint8_t*)0x7fff001fedbc = v2527;
    *(uint8_t*)0x7fff001fedbb = v2528;
    *(uint8_t*)0x7fff001fedba = v2529;
    *(uint8_t*)0x7fff001fedb9 = v2530;
    *(uint128_t*)0x7fff001fedb8 = v6308;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t597;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = v2595;
    *(uint8_t*)0x7fff001fedf6 = v2596;
    *(uint8_t*)0x7fff001fedf5 = v2597;
    *(uint8_t*)0x7fff001fedf4 = v2598;
    *(uint8_t*)0x7fff001fedf3 = v2599;
    *(uint8_t*)0x7fff001fedf2 = v2600;
    *(uint8_t*)0x7fff001fedf1 = v2601;
    *(uint8_t*)0x7fff001fedef = v2584;
    *(uint8_t*)0x7fff001fedee = v2585;
    *(uint8_t*)0x7fff001feded = v2586;
    *(uint8_t*)0x7fff001fedec = v2587;
    *(uint8_t*)0x7fff001fedeb = v2588;
    *(uint8_t*)0x7fff001fedea = v2589;
    *(uint8_t*)0x7fff001fede9 = v2590;
    *(uint128_t*)0x7fff001fede8 = v6423;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t598;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2644;
    *(uint8_t*)0x7fff001fee16 = v2645;
    *(uint8_t*)0x7fff001fee15 = v2646;
    *(uint8_t*)0x7fff001fee14 = v2647;
    *(uint8_t*)0x7fff001fee13 = v2648;
    *(uint8_t*)0x7fff001fee12 = v2649;
    *(uint8_t*)0x7fff001fee11 = v2650;
    *(uint8_t*)0x7fff001fee0f = v2625;
    *(uint8_t*)0x7fff001fee0e = v2626;
    *(uint8_t*)0x7fff001fee0d = v2627;
    *(uint8_t*)0x7fff001fee0c = v2628;
    *(uint8_t*)0x7fff001fee0b = v2629;
    *(uint8_t*)0x7fff001fee0a = v2630;
    *(uint8_t*)0x7fff001fee09 = v2631;
    *(uint128_t*)0x7fff001fee08 = v6500;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t599;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v5100;
    *(uint8_t*)0x7fff001fee36 = v5101;
    *(uint8_t*)0x7fff001fee35 = v5102;
    *(uint8_t*)0x7fff001fee34 = v5103;
    *(uint8_t*)0x7fff001fee33 = v5104;
    *(uint8_t*)0x7fff001fee32 = v5105;
    *(uint8_t*)0x7fff001fee31 = v5106;
    *(uint8_t*)0x7fff001fee2f = v2655;
    *(uint8_t*)0x7fff001fee2e = v2656;
    *(uint8_t*)0x7fff001fee2d = v2657;
    *(uint8_t*)0x7fff001fee2c = v2658;
    *(uint8_t*)0x7fff001fee2b = v2659;
    *(uint8_t*)0x7fff001fee2a = v2660;
    *(uint8_t*)0x7fff001fee29 = v2661;
    *(uint128_t*)0x7fff001fee28 = v6577;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411a742d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fec9f = t600;
    *(uint8_t*)0x7fff001fec9e = t601;
    *(uint8_t*)0x7fff001fec9d = t602;
    *(uint8_t*)0x7fff001fec9c = t603;
    *(uint8_t*)0x7fff001fec9b = t604;
    *(uint8_t*)0x7fff001fec9a = t605;
    *(uint8_t*)0x7fff001fec99 = t606;
    *(uint64_t*)0x7fff001fec98 = v6639;

    // 0x1411a743e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fee37 = t607;
    *(uint8_t*)0x7fff001fee36 = t608;
    *(uint8_t*)0x7fff001fee35 = t609;
    *(uint8_t*)0x7fff001fee34 = t610;
    *(uint8_t*)0x7fff001fee33 = t611;
    *(uint8_t*)0x7fff001fee32 = t612;
    *(uint8_t*)0x7fff001fee31 = t613;
    *(uint64_t*)0x7fff001fee30 = v6660;

    // 0x14126318a: push rbp
    *(uint8_t*)0x7fff001fec87 = t614;
    *(uint8_t*)0x7fff001fec86 = t615;
    *(uint8_t*)0x7fff001fec85 = t616;
    *(uint8_t*)0x7fff001fec84 = t617;
    *(uint8_t*)0x7fff001fec83 = t618;
    *(uint8_t*)0x7fff001fec82 = t619;
    *(uint8_t*)0x7fff001fec81 = t620;
    *(uint64_t*)0x7fff001fec80 = v5580;

    // 0x141263199: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fec47 = t621;
    *(uint8_t*)0x7fff001fec46 = t622;
    *(uint8_t*)0x7fff001fec45 = t623;
    *(uint8_t*)0x7fff001fec44 = t624;
    *(uint8_t*)0x7fff001fec43 = t625;
    *(uint8_t*)0x7fff001fec42 = t626;
    *(uint8_t*)0x7fff001fec41 = t627;
    *(uint64_t*)0x7fff001fec40 = v6721;

    // 0x1412631a2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fec37 = t628;
    *(uint8_t*)0x7fff001fec36 = t629;
    *(uint8_t*)0x7fff001fec35 = t630;
    *(uint8_t*)0x7fff001fec34 = t631;
    *(uint8_t*)0x7fff001fec33 = t632;
    *(uint8_t*)0x7fff001fec32 = t633;
    *(uint8_t*)0x7fff001fec31 = t634;
    *(uint64_t*)0x7fff001fec30 = v6734;

    // 0x1412631ab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fec0f = t635;
    *(uint8_t*)0x7fff001fec0e = t636;
    *(uint8_t*)0x7fff001fec0d = t637;
    *(uint8_t*)0x7fff001fec0c = t638;
    *(uint8_t*)0x7fff001fec0b = t639;
    *(uint8_t*)0x7fff001fec0a = t640;
    *(uint8_t*)0x7fff001fec09 = t641;
    *(uint64_t*)0x7fff001fec08 = v6747;

    // 0x1412631c1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xf0;
    *(uint64_t*)0x7fff001fec50 = v6764;

    // 0x1412631da: cmp rax, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x141263210: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fec67 = t643;
    *(uint8_t*)0x7fff001fec66 = t644;
    *(uint8_t*)0x7fff001fec65 = t645;
    *(uint8_t*)0x7fff001fec64 = t646;
    *(uint8_t*)0x7fff001fec63 = t647;
    *(uint8_t*)0x7fff001fec62 = t648;
    *(uint8_t*)0x7fff001fec61 = t649;
    *(uint64_t*)0x7fff001fec60 = v6837;

    // 0x141263220: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x40;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x3d;
    *(uint64_t*)0x7fff001fec48 = v6854;

    // 0x14126322c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fec77 = t650;
    *(uint8_t*)0x7fff001fec76 = t651;
    *(uint8_t*)0x7fff001fec75 = t652;
    *(uint8_t*)0x7fff001fec74 = t653;
    *(uint8_t*)0x7fff001fec73 = t654;
    *(uint8_t*)0x7fff001fec72 = t655;
    *(uint8_t*)0x7fff001fec71 = t656;
    *(uint64_t*)0x7fff001fec70 = v6867;

    // 0x141263238: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6880;

    // 0x141263244: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fec2f = t657;
    *(uint8_t*)0x7fff001fec2e = t658;
    *(uint8_t*)0x7fff001fec2d = t659;
    *(uint8_t*)0x7fff001fec2c = t660;
    *(uint8_t*)0x7fff001fec2b = t661;
    *(uint8_t*)0x7fff001fec2a = t662;
    *(uint8_t*)0x7fff001fec29 = t663;
    *(uint64_t*)0x7fff001fec28 = v6893;

    // 0x141263250: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fec1f = t664;
    *(uint8_t*)0x7fff001fec1e = t665;
    *(uint8_t*)0x7fff001fec1d = t666;
    *(uint8_t*)0x7fff001fec1c = t667;
    *(uint8_t*)0x7fff001fec1b = t668;
    *(uint8_t*)0x7fff001fec1a = t669;
    *(uint8_t*)0x7fff001fec19 = t670;
    *(uint64_t*)0x7fff001fec18 = v6906;

    // 0x14126325c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fec7f = t671;
    *(uint8_t*)0x7fff001fec7e = t672;
    *(uint8_t*)0x7fff001fec7d = t673;
    *(uint8_t*)0x7fff001fec7c = t674;
    *(uint8_t*)0x7fff001fec7b = t675;
    *(uint8_t*)0x7fff001fec7a = t676;
    *(uint8_t*)0x7fff001fec79 = t677;
    *(uint64_t*)0x7fff001fec78 = v6919;

    // 0x141263270: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fec6f = t678;
    *(uint8_t*)0x7fff001fec6e = t679;
    *(uint8_t*)0x7fff001fec6d = t680;
    *(uint8_t*)0x7fff001fec6c = t681;
    *(uint8_t*)0x7fff001fec6b = t682;
    *(uint8_t*)0x7fff001fec6a = t683;
    *(uint8_t*)0x7fff001fec69 = t684;
    *(uint64_t*)0x7fff001fec68 = v6934;

    // 0x141263284: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fec17 = t685;
    *(uint8_t*)0x7fff001fec16 = t686;
    *(uint8_t*)0x7fff001fec15 = t687;
    *(uint8_t*)0x7fff001fec14 = t688;
    *(uint8_t*)0x7fff001fec13 = t689;
    *(uint8_t*)0x7fff001fec12 = t690;
    *(uint8_t*)0x7fff001fec11 = t691;
    *(uint64_t*)0x7fff001fec10 = v6949;

    // 0x141263288: mov qword ptr [r10 + r9], r13
    *(uint8_t*)0x7fff001fefff = t664;
    *(uint8_t*)0x7fff001feffe = t665;
    *(uint8_t*)0x7fff001feffd = t666;
    *(uint8_t*)0x7fff001feffc = t667;
    *(uint8_t*)0x7fff001feffb = t668;
    *(uint8_t*)0x7fff001feffa = t669;
    *(uint8_t*)0x7fff001feff9 = t670;
    *(uint64_t*)0x7fff001feff8 = v6906;

    // 0x1412632ad: mov qword ptr [r13 + r9], r14
    *(uint8_t*)0x7fff001feff7 = t692;
    *(uint8_t*)0x7fff001feff6 = t693;
    *(uint8_t*)0x7fff001feff5 = t694;
    *(uint8_t*)0x7fff001feff4 = t695;
    *(uint8_t*)0x7fff001feff3 = t696;
    *(uint8_t*)0x7fff001feff2 = t697;
    *(uint8_t*)0x7fff001feff1 = t698;
    *(uint64_t*)0x7fff001feff0 = v6762;

    // 0x1412632d3: mov qword ptr [r14 + r9], rdx
    *(uint8_t*)0x7fff001fefef = t657;
    *(uint8_t*)0x7fff001fefee = t658;
    *(uint8_t*)0x7fff001fefed = t659;
    *(uint8_t*)0x7fff001fefec = t660;
    *(uint8_t*)0x7fff001fefeb = t661;
    *(uint8_t*)0x7fff001fefea = t662;
    *(uint8_t*)0x7fff001fefe9 = t663;
    *(uint64_t*)0x7fff001fefe8 = v6893;

    // 0x1412632f8: mov qword ptr [r14 + r9], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6760;

    // 0x14126331d: mov qword ptr [r10 + r9], rsi
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v6837;

    // 0x141263342: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001fefd7 = t699;
    *(uint8_t*)0x7fff001fefd6 = t700;
    *(uint8_t*)0x7fff001fefd5 = t701;
    *(uint8_t*)0x7fff001fefd4 = t702;
    *(uint8_t*)0x7fff001fefd3 = t703;
    *(uint8_t*)0x7fff001fefd2 = t704;
    *(uint8_t*)0x7fff001fefd1 = t705;
    *(uint64_t*)0x7fff001fefd0 = v6947;

    // 0x14126336b: mov qword ptr [rdi + r9], rdx
    *(uint8_t*)0x7fff001fefcf = t706;
    *(uint8_t*)0x7fff001fefce = t707;
    *(uint8_t*)0x7fff001fefcd = t708;
    *(uint8_t*)0x7fff001fefcc = t709;
    *(uint8_t*)0x7fff001fefcb = t710;
    *(uint8_t*)0x7fff001fefca = t711;
    *(uint8_t*)0x7fff001fefc9 = t712;
    *(uint64_t*)0x7fff001fefc8 = v7214;

    // 0x141263394: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001fefc7 = t713;
    *(uint8_t*)0x7fff001fefc6 = t714;
    *(uint8_t*)0x7fff001fefc5 = t715;
    *(uint8_t*)0x7fff001fefc4 = t716;
    *(uint8_t*)0x7fff001fefc3 = t717;
    *(uint8_t*)0x7fff001fefc2 = t718;
    *(uint8_t*)0x7fff001fefc1 = t719;
    *(uint64_t*)0x7fff001fefc0 = v7258;

    // 0x1412633c6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fec3f = t720;
    *(uint8_t*)0x7fff001fec3e = t721;
    *(uint8_t*)0x7fff001fec3d = t722;
    *(uint8_t*)0x7fff001fec3c = t723;
    *(uint8_t*)0x7fff001fec3b = t724;
    *(uint8_t*)0x7fff001fec3a = t725;
    *(uint8_t*)0x7fff001fec39 = t726;
    *(uint64_t*)0x7fff001fec38 = v7301;

    // 0x1412633e1: mov qword ptr [rsi + r9], rdx
    *(uint8_t*)0x7fff001feeb7 = t727;
    *(uint8_t*)0x7fff001feeb6 = t728;
    *(uint8_t*)0x7fff001feeb5 = t729;
    *(uint8_t*)0x7fff001feeb4 = t730;
    *(uint8_t*)0x7fff001feeb3 = t731;
    *(uint8_t*)0x7fff001feeb2 = t732;
    *(uint8_t*)0x7fff001feeb1 = t733;
    *(uint64_t*)0x7fff001feeb0 = v7282;

    // 0x141263410: mov qword ptr [rdx + r9], rcx
    *(uint8_t*)0x140377d1f = t734;
    *(uint8_t*)0x140377d1e = t735;
    *(uint8_t*)0x140377d1d = t736;
    *(uint8_t*)0x140377d1c = t737;
    *(uint8_t*)0x140377d1b = t738;
    *(uint8_t*)0x140377d1a = t739;
    *(uint8_t*)0x140377d19 = t740;
    *(uint64_t*)0x140377d18 = v7322;

    // 0x141263434: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fec5f = t741;
    *(uint8_t*)0x7fff001fec5e = t742;
    *(uint8_t*)0x7fff001fec5d = t743;
    *(uint8_t*)0x7fff001fec5c = t744;
    *(uint8_t*)0x7fff001fec5b = t745;
    *(uint8_t*)0x7fff001fec5a = t746;
    *(uint8_t*)0x7fff001fec59 = t747;
    *(uint64_t*)0x7fff001fec58 = v7411;

    // 0x1412635b3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3ea62e5d0cfa9db7;

    // 0x1412635ef: mov qword ptr [rcx + rdi], r14
    *(uint8_t*)0x7fff001fee67 = t748;
    *(uint8_t*)0x7fff001fee66 = t749;
    *(uint8_t*)0x7fff001fee65 = t750;
    *(uint8_t*)0x7fff001fee64 = t751;
    *(uint8_t*)0x7fff001fee63 = t752;
    *(uint8_t*)0x7fff001fee62 = t753;
    *(uint8_t*)0x7fff001fee61 = t754;
    *(uint64_t*)0x7fff001fee60 = v7578;

    // 0x1412635f6: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7947;

    // 0x1412636c0: mov r8d, eax
    *(bytes<0>*)<sym> = t755;

    // 0x1412636c3: and r8d, r15d
    *(bytes<0>*)<sym> = t756;

    // 0x1412636c6: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fec6f = t757;
    *(uint8_t*)0x7fff001fec6e = t758;
    *(uint8_t*)0x7fff001fec6d = t759;
    *(uint8_t*)0x7fff001fec6c = t760;
    *(uint8_t*)0x7fff001fec6b = t761;
    *(uint8_t*)0x7fff001fec6a = t762;
    *(uint8_t*)0x7fff001fec69 = t763;
    *(uint64_t*)0x7fff001fec68 = v8194;

    // 0x14126370a: and r11d, r15d
    *(bytes<0>*)<sym> = t764;

    // 0x141263748: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fec77 = t765;
    *(uint8_t*)0x7fff001fec76 = t766;
    *(uint8_t*)0x7fff001fec75 = t767;
    *(uint8_t*)0x7fff001fec74 = t768;
    *(uint8_t*)0x7fff001fec73 = t769;
    *(uint8_t*)0x7fff001fec72 = t770;
    *(uint8_t*)0x7fff001fec71 = t771;
    *(uint64_t*)0x7fff001fec70 = v8366;

    // 0x14126378d: and r9d, 0x586f6fc
    *(bytes<0>*)<sym> = t772;

    // 0x141263796: cmp rax, rsi
    *(bytes<0>*)<sym> = t773;

    // 0x14126379c: or ebx, r9d
    *(bytes<0>*)<sym> = t774;

    // 0x14126379f: cmp rsi, r8
    *(bytes<0>*)<sym> = t775;

    // 0x1412637a2: adc edx, 0
    *(bytes<0>*)<sym> = t776;

    // 0x1412637a5: sub edx, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x1412637a7: add edx, 0x2c37b7e
    *(bytes<0>*)<sym> = t778;

    // 0x141263809: and eax, 0xf2535a3
    *(bytes<0>*)<sym> = t779;

    // 0x14126380e: cmp rbx, r9
    *(bytes<0>*)<sym> = t780;

    // 0x141263811: adc r15d, 0
    *(bytes<0>*)<sym> = t781;

    // 0x141263818: cmp rbx, rsi
    *(bytes<0>*)<sym> = t782;

    // 0x14126381b: sbb r15d, eax
    *(bytes<0>*)<sym> = t783;

    // 0x14126381e: add r15d, 0x17929ad1
    *(bytes<0>*)<sym> = t784;

    // 0x141263840: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fec9f = t785;
    *(uint8_t*)0x7fff001fec9e = t786;
    *(uint8_t*)0x7fff001fec9d = t787;
    *(uint8_t*)0x7fff001fec9c = t788;
    *(uint8_t*)0x7fff001fec9b = t789;
    *(uint8_t*)0x7fff001fec9a = t790;
    *(uint8_t*)0x7fff001fec99 = t791;
    *(uint64_t*)0x7fff001fec98 = v8738;

    // 0x141263844: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001feca7 = t792;
    *(uint8_t*)0x7fff001feca6 = t793;
    *(uint8_t*)0x7fff001feca5 = t794;
    *(uint8_t*)0x7fff001feca4 = t795;
    *(uint8_t*)0x7fff001feca3 = t796;
    *(uint8_t*)0x7fff001feca2 = t797;
    *(uint8_t*)0x7fff001feca1 = t798;
    *(uint64_t*)0x7fff001feca0 = v8730;

    // 0x141263889: movzx eax, al
    *(bytes<0>*)<sym> = t799;
    *(bytes<0>*)<sym> = t800;

    // 0x141263896: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001feccf = t801;
    *(uint8_t*)0x7fff001fecce = t802;
    *(uint8_t*)0x7fff001feccd = t803;
    *(uint8_t*)0x7fff001feccc = t804;
    *(uint8_t*)0x7fff001feccb = t805;
    *(uint8_t*)0x7fff001fecca = t806;
    *(uint8_t*)0x7fff001fecc9 = t807;
    *(uint64_t*)0x7fff001fecc8 = v8841;

    // 0x1412638a9: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001fed27 = t808;
    *(uint8_t*)0x7fff001fed26 = t809;
    *(uint8_t*)0x7fff001fed25 = t810;
    *(uint8_t*)0x7fff001fed24 = t811;
    *(uint8_t*)0x7fff001fed23 = t812;
    *(uint8_t*)0x7fff001fed22 = t813;
    *(uint8_t*)0x7fff001fed21 = t814;
    *(uint64_t*)0x7fff001fed20 = v8874;

    // 0x1412638fe: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fed8f = t815;
    *(uint8_t*)0x7fff001fed8e = t816;
    *(uint8_t*)0x7fff001fed8d = t817;
    *(uint8_t*)0x7fff001fed8c = t818;
    *(uint8_t*)0x7fff001fed8b = t819;
    *(uint8_t*)0x7fff001fed8a = t820;
    *(uint8_t*)0x7fff001fed89 = t821;
    *(uint64_t*)0x7fff001fed88 = v8971;

    // 0x14126392b: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fed97 = t822;
    *(uint8_t*)0x7fff001fed96 = t823;
    *(uint8_t*)0x7fff001fed95 = t824;
    *(uint8_t*)0x7fff001fed94 = t825;
    *(uint8_t*)0x7fff001fed93 = t826;
    *(uint8_t*)0x7fff001fed92 = t827;
    *(uint8_t*)0x7fff001fed91 = t828;
    *(uint64_t*)0x7fff001fed90 = v9026;

    // 0x14126395f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fee0f = t829;
    *(uint8_t*)0x7fff001fee0e = t830;
    *(uint8_t*)0x7fff001fee0d = t831;
    *(uint8_t*)0x7fff001fee0c = t832;
    *(uint8_t*)0x7fff001fee0b = t833;
    *(uint8_t*)0x7fff001fee0a = t834;
    *(uint8_t*)0x7fff001fee09 = t835;
    *(uint64_t*)0x7fff001fee08 = v9099;

    // 0x141263982: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fee37 = t836;
    *(uint8_t*)0x7fff001fee36 = t837;
    *(uint8_t*)0x7fff001fee35 = t838;
    *(uint8_t*)0x7fff001fee34 = t839;
    *(uint8_t*)0x7fff001fee33 = t840;
    *(uint8_t*)0x7fff001fee32 = t841;
    *(uint8_t*)0x7fff001fee31 = t842;
    *(uint64_t*)0x7fff001fee30 = v9126;

    // 0x1412639b2: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fee3f = t843;
    *(uint8_t*)0x7fff001fee3e = t844;
    *(uint8_t*)0x7fff001fee3d = t845;
    *(uint8_t*)0x7fff001fee3c = t846;
    *(uint8_t*)0x7fff001fee3b = t847;
    *(uint8_t*)0x7fff001fee3a = t848;
    *(uint8_t*)0x7fff001fee39 = t849;
    *(uint64_t*)0x7fff001fee38 = v9185;

    // 0x140473ef1: call 0x14038d18e
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x47;
    *(uint8_t*)0x7fff001fec91 = 0x3e;
    *(uint64_t*)0x7fff001fec90 = 0x140473ef6;

    // 0x140473efe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x47;
    *(uint8_t*)0x7fff001fee51 = 0x3f;
    *(uint64_t*)0x7fff001fee50 = 0x140473f02;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001fee4f = t850;
    *(uint8_t*)0x7fff001fee4e = t851;
    *(uint8_t*)0x7fff001fee4d = t852;
    *(uint8_t*)0x7fff001fee4c = t853;
    *(uint8_t*)0x7fff001fee4b = t854;
    *(uint8_t*)0x7fff001fee4a = t855;
    *(uint8_t*)0x7fff001fee49 = t856;
    *(uint64_t*)0x7fff001fee48 = v9356;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fee47 = t857;
    *(uint8_t*)0x7fff001fee46 = t858;
    *(uint8_t*)0x7fff001fee45 = t859;
    *(uint8_t*)0x7fff001fee44 = t860;
    *(uint8_t*)0x7fff001fee43 = t861;
    *(uint8_t*)0x7fff001fee42 = t862;
    *(uint8_t*)0x7fff001fee41 = t863;
    *(uint64_t*)0x7fff001fee40 = v9332;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x60;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = v9330;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fee37 = t864;
    *(uint8_t*)0x7fff001fee36 = t865;
    *(uint8_t*)0x7fff001fee35 = t866;
    *(uint8_t*)0x7fff001fee34 = t867;
    *(uint8_t*)0x7fff001fee33 = t868;
    *(uint8_t*)0x7fff001fee32 = t869;
    *(uint8_t*)0x7fff001fee31 = t870;
    *(uint64_t*)0x7fff001fee30 = v9340;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fee2f = t871;
    *(uint8_t*)0x7fff001fee2e = t872;
    *(uint8_t*)0x7fff001fee2d = t873;
    *(uint8_t*)0x7fff001fee2c = t874;
    *(uint8_t*)0x7fff001fee2b = t875;
    *(uint8_t*)0x7fff001fee2a = t876;
    *(uint8_t*)0x7fff001fee29 = t877;
    *(uint64_t*)0x7fff001fee28 = v9372;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fee27 = t878;
    *(uint8_t*)0x7fff001fee26 = t879;
    *(uint8_t*)0x7fff001fee25 = t880;
    *(uint8_t*)0x7fff001fee24 = t881;
    *(uint8_t*)0x7fff001fee23 = t882;
    *(uint8_t*)0x7fff001fee22 = t883;
    *(uint8_t*)0x7fff001fee21 = t884;
    *(uint64_t*)0x7fff001fee20 = v9362;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fee1f = t885;
    *(uint8_t*)0x7fff001fee1e = t886;
    *(uint8_t*)0x7fff001fee1d = t887;
    *(uint8_t*)0x7fff001fee1c = t888;
    *(uint8_t*)0x7fff001fee1b = t889;
    *(uint8_t*)0x7fff001fee1a = t890;
    *(uint8_t*)0x7fff001fee19 = t891;
    *(uint64_t*)0x7fff001fee18 = v9370;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t892;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t893;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x23;
    *(uint8_t*)0x7fff001fedf1 = 0xc5;
    *(uint64_t*)0x7fff001fedf0 = 0x14023c5e9;

    // 0x87d2ef0993c82f5c: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t894;
    *(uint8_t*)0x87d2ef0993c82f5c = t894;

    // 0x87d2ef0993c82f5e: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t895;
    *(uint8_t*)0x87d2ef0993c82f5c = t895;

    // 0x87d2ef0993c82f60: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t896;
    *(uint8_t*)0x87d2ef0993c82f5c = t896;

    // 0x87d2ef0993c82f62: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t897;
    *(uint8_t*)0x87d2ef0993c82f5c = t897;

    // 0x87d2ef0993c82f64: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t898;
    *(uint8_t*)0x87d2ef0993c82f5c = t898;

    // 0x87d2ef0993c82f66: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t899;
    *(uint8_t*)0x87d2ef0993c82f5c = t899;

    // 0x87d2ef0993c82f68: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t900;
    *(uint8_t*)0x87d2ef0993c82f5c = t900;

    // 0x87d2ef0993c82f6a: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t901;
    *(uint8_t*)0x87d2ef0993c82f5c = t901;

    // 0x87d2ef0993c82f6c: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t902;
    *(uint8_t*)0x87d2ef0993c82f5c = t902;

    // 0x87d2ef0993c82f6e: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t903;
    *(uint8_t*)0x87d2ef0993c82f5c = t903;

    // 0x87d2ef0993c82f70: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t904;
    *(uint8_t*)0x87d2ef0993c82f5c = t904;

    // 0x87d2ef0993c82f72: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t905;
    *(uint8_t*)0x87d2ef0993c82f5c = t905;

    // 0x87d2ef0993c82f74: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t906;
    *(uint8_t*)0x87d2ef0993c82f5c = t906;

    // 0x87d2ef0993c82f76: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t907;
    *(uint8_t*)0x87d2ef0993c82f5c = t907;

    // 0x87d2ef0993c82f78: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t908;
    *(uint8_t*)0x87d2ef0993c82f5c = t908;

    // 0x87d2ef0993c82f7a: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t909;
    *(uint8_t*)0x87d2ef0993c82f5c = t909;

    // 0x87d2ef0993c82f7c: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t910;
    *(uint8_t*)0x87d2ef0993c82f5c = t910;

    // 0x87d2ef0993c82f7e: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t911;
    *(uint8_t*)0x87d2ef0993c82f5c = t911;

    // 0x87d2ef0993c82f80: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t912;
    *(uint8_t*)0x87d2ef0993c82f5c = t912;

    // 0x87d2ef0993c82f82: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t913;
    *(uint8_t*)0x87d2ef0993c82f5c = t913;

    // 0x87d2ef0993c82f84: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t914;
    *(uint8_t*)0x87d2ef0993c82f5c = t914;

    // 0x87d2ef0993c82f86: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t915;
    *(uint8_t*)0x87d2ef0993c82f5c = t915;

    // 0x87d2ef0993c82f88: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t916;
    *(uint8_t*)0x87d2ef0993c82f5c = t916;

    // 0x87d2ef0993c82f8a: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t917;
    *(uint8_t*)0x87d2ef0993c82f5c = t917;

    // 0x87d2ef0993c82f8c: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t918;
    *(uint8_t*)0x87d2ef0993c82f5c = t918;

    // 0x87d2ef0993c82f8e: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t919;
    *(uint8_t*)0x87d2ef0993c82f5c = t919;

    // 0x87d2ef0993c82f90: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t920;
    *(uint8_t*)0x87d2ef0993c82f5c = t920;

    // 0x87d2ef0993c82f92: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t921;
    *(uint8_t*)0x87d2ef0993c82f5c = t921;

    // 0x87d2ef0993c82f94: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t922;
    *(uint8_t*)0x87d2ef0993c82f5c = t922;

    // 0x87d2ef0993c82f96: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t923;
    *(uint8_t*)0x87d2ef0993c82f5c = t923;

    // 0x87d2ef0993c82f98: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t924;
    *(uint8_t*)0x87d2ef0993c82f5c = t924;

    // 0x87d2ef0993c82f9a: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t925;
    *(uint8_t*)0x87d2ef0993c82f5c = t925;

    // 0x87d2ef0993c82f9c: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t926;
    *(uint8_t*)0x87d2ef0993c82f5c = t926;

    // 0x87d2ef0993c82f9e: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t927;
    *(uint8_t*)0x87d2ef0993c82f5c = t927;

    // 0x87d2ef0993c82fa0: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t928;
    *(uint8_t*)0x87d2ef0993c82f5c = t928;

    // 0x87d2ef0993c82fa2: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t929;
    *(uint8_t*)0x87d2ef0993c82f5c = t929;

    // 0x87d2ef0993c82fa4: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t930;
    *(uint8_t*)0x87d2ef0993c82f5c = t930;

    // 0x87d2ef0993c82fa6: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t931;
    *(uint8_t*)0x87d2ef0993c82f5c = t931;

    // 0x87d2ef0993c82fa8: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t932;
    *(uint8_t*)0x87d2ef0993c82f5c = t932;

    // 0x87d2ef0993c82faa: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t933;
    *(uint8_t*)0x87d2ef0993c82f5c = t933;

    // 0x87d2ef0993c82fac: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t934;
    *(uint8_t*)0x87d2ef0993c82f5c = t934;

    // 0x87d2ef0993c82fae: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t935;
    *(uint8_t*)0x87d2ef0993c82f5c = t935;

    // 0x87d2ef0993c82fb0: add byte ptr [rax], al
    *(uint8_t*)0x87d2ef0993c82f5c = t936;
    *(uint8_t*)0x87d2ef0993c82f5c = t936;
```
