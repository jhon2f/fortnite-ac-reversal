# Devirtualized pseudocode — chain bdll_1803e58e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e58e3` |
| seed | `0x7687ef74fe2ce909` |
| insns_emulated | `1275` |
| expected_insns | `1214` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f94a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1109 |
| raw mem_writes | 1558 |
| stmts after lifting | 2667 |
| constant-only writes before fold | 1174 |
| constant-only writes after fold  | 1174 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 834 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2968 ^ v2964)
    t2 = (v2970 * v2964)
    t3 = (v2981 >> 0x3c)
    t4 = (v2990 >> 0x20)
    t5 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
    t6 = (v3008 ^ v3006)
    t7 = (v3012 * v3006)
    t8 = (v3023 >> 0x3c)
    t9 = (v3032 >> 0x20)
   t10 = (v3034 >> (zext<64>(extract<7:0>(v3025)) & 0x3f))
   t11 = (v2999 ^ v2977)
   t12 = (v3048 * v2964)
   t13 = (v3041 ^ v3019)
   t14 = (v3059 * v3006)
   t15 = (v3055 ^ v3066)
   t16 = (v3077 + v3070)
   t17 = (v3089 ^ v3087)
   t18 = (v3091 * v3087)
   t19 = (v3102 >> 0x3c)
   t20 = (v3111 >> 0x20)
   t21 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t22 = (v3120 ^ v3098)
   t23 = (v3127 * v3087)
   t24 = (v3134 ^ v3066)
   t25 = (v3145 ^ v3138)
   t26 = (v3156 ^ v3154)
   t27 = (v3169 * v3154)
   t28 = (v3180 >> 0x3c)
   t29 = (v3189 >> 0x20)
   t30 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t31 = (v3198 ^ v3176)
   t32 = (v3205 * v3154)
   t33 = (v3212 ^ v3066)
   t34 = (v3223 ^ v3216)
   t35 = (v3225 | v3147)
   t36 = concat(0x0, ((v3244 == 1) ? 0x1 : 0x0))
   t37 = (v3250 ^ v3248)
   t38 = (v3252 * v3248)
   t39 = (v3263 >> 0x3c)
   t40 = (v3272 >> 0x20)
   t41 = (v3274 >> (zext<64>(extract<7:0>(v3265)) & 0x3f))
   t42 = (v3281 ^ v3259)
   t43 = (v3288 * v3248)
   t44 = (v3297 ^ v3066)
   t45 = concat(0x0, ((v3316 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3322)
   t47 = (v3345 ^ v3343)
   t48 = (v3347 * v3343)
   t49 = (v3358 >> 0x3c)
   t50 = (v3367 >> 0x20)
   t51 = (v3369 >> (zext<64>(extract<7:0>(v3360)) & 0x3f))
   t52 = (v3376 ^ v3354)
   t53 = (v3392 ^ v3390)
   t54 = (v3394 * v3390)
   t55 = (v3405 >> 0x3c)
   t56 = (v3414 >> 0x20)
   t57 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t58 = (v3383 * v3343)
   t59 = (v3423 ^ v3401)
   t60 = (v3434 * v3390)
   t61 = (v3441 ^ v3430)
   t62 = (v3454 ^ v3452)
   t63 = (v3458 * v3452)
   t64 = (v3469 >> 0x3c)
   t65 = (v3478 >> 0x20)
   t66 = (v3480 >> (zext<64>(extract<7:0>(v3471)) & 0x3f))
   t67 = (v3494 ^ v3445)
   t68 = (v3487 ^ v3465)
   t69 = (v3503 * v3452)
   t70 = (v3510 ^ v3430)
   t71 = (v3521 ^ v3514)
   t72 = (v3079 * v3330)
   t73 = (v3554 - v3530)
   t74 = (v3523 | v3496)
   t75 = concat(extract<63:8>(v3295), ((v3573 == 1) ? 0x1 : 0x0))
   t76 = (v3579 ^ v3577)
   t77 = (v3592 * v3577)
   t78 = (v3603 >> 0x3c)
   t79 = (v3612 >> 0x20)
   t80 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t81 = (v3621 ^ v3599)
   t82 = (v3628 * v3577)
   t83 = concat(0x0, (0x1 & ((v3573 == 1) ? 0x1 : 0x0)))
   t84 = (v3635 ^ v3430)
   t85 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3668)
   t87 = zext<?>(v3671)
   t88 = (v3694 ^ v3692)
   t89 = (v3696 * v3692)
   t90 = (v3707 >> 0x3c)
   t91 = (v3716 >> 0x20)
   t92 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t93 = (v3725 ^ v3703)
   t94 = (v3732 * v3692)
   t95 = (v3739 ^ v3430)
   t96 = (v3564 + v3530)
   t97 = (v3769 - v3761)
   t98 = (v3779 + v3771)
   t99 = (v3781 * v3679)
  t100 = (v3793 + v3761)
  t101 = (v4033 - v3822)
  t102 = (v4221 - v3822)
  t103 = (v4228 - v4058)
  t104 = (v4257 + v4236)
  t105 = concat(extract<63:8>(v3330), 0x1)
  t106 = (v4555 + v3822)
  t107 = (v4565 - v4557)
  t108 = (v4765 - v3822)
  t109 = (v4767 - v4058)
  t110 = (v4783 - v4588)
  t111 = (v4799 + v4791)
  t112 = (v4557 + v4345)
  t113 = (v4809 + v4588)
  t114 = (v4825 + v4817)
  t115 = (v4851 | v3323)
  t116 = (v4880 - v4882)
  t117 = (v4892 | v4894)
  t118 = (v4905 | v4896)
  t119 = (v4884 * v4919)
  t120 = (v4926 + v4882)
  t121 = -(v4882)
  t122 = (v4951 * v4919)
  t123 = (v4959 + v4882)
  t124 = (v4949 - v4384)
  t125 = (v4971 * v4919)
  t126 = (v4979 + v4384)
  t127 = zext<?>(v5002)
  t128 = (v4384 - v5003)
  t129 = (v5005 * v4919)
  t130 = (v5013 + v5003)
  t131 = (v5047 - v5040)
  t132 = (v5057 + v5049)
  t133 = (v5059 * v4919)
  t134 = (v5073 + v5067)
  t135 = (v5147 + v3743)
  t136 = (v5149 * v4894)
  t137 = (v5161 - v5157)
  t138 = (v4758 - v5157)
  t139 = (v5175 - v5171)
  t140 = (v5191 + v5183)
  t141 = (v5249 + v5157)
  t142 = (v5257 + v5171)
  t143 = (v5275 + v5273)
  t144 = (v5313 * v4896)
  t145 = (v5321 * v4896)
  t146 = (v5333 + v5329)
  t147 = (v5329 - v5343)
  t148 = (v5357 + v5355)
  t149 = (v5315 + v5245)
  t150 = (v5371 + v5343)
  t151 = (v5379 + v5367)
  t152 = (v5395 + v5387)
  t153 = (v5397 + v4839)
  t154 = zext<?>(v5511)
  t155 = zext<?>(v5632)
  t156 = zext<?>(v5663)
  t157 = zext<?>(v5754)
  t158 = zext<?>(v5845)
  t159 = zext<?>(v5876)
  t160 = zext<?>(v5907)
  t161 = zext<?>(v5968)
  t162 = zext<?>(v5999)
  t163 = zext<?>(v6120)
  t164 = zext<?>(v6211)
  t165 = (v6264 + v6262)
  t166 = (v6285 + v6262)
  t167 = (v6266 + 0x17fffb669)
  t168 = (v6314 + v6306)
  t169 = (v6354 ^ v6352)
  t170 = concat(0x0, (((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0))
  t171 = (v6392 - v6356)
  t172 = (v6402 + v6394)
  t173 = (v6404 * v6380)
  t174 = (v6356 + v6350)
  t175 = (v6416 + v6412)
  t176 = (v6432 ^ v6352)
  t177 = (v6441 + v6434)
  t178 = (v6462 ^ v6352)
  t179 = (v6384 - v6464)
  t180 = (v6479 + v6471)
  t181 = (v6481 * v6380)
  t182 = (v6464 + v6350)
  t183 = (v6493 + v6489)
  t184 = (v6524 ^ v6520)
  t185 = (v6526 * v6520)
  t186 = (v6537 >> 0x3c)
  t187 = (v6546 >> 0x20)
  t188 = (v6548 >> (zext<64>(extract<7:0>(v6539)) & 0x3f))
  t189 = (v6564 ^ v6562)
  t190 = (v6568 * v6562)
  t191 = (v6579 >> 0x3c)
  t192 = (v6588 >> 0x20)
  t193 = (v6590 >> (zext<64>(extract<7:0>(v6581)) & 0x3f))
  t194 = (v6555 ^ v6533)
  t195 = (v6604 * v6520)
  t196 = (v6597 ^ v6575)
  t197 = (v6615 * v6562)
  t198 = (v6611 ^ v6622)
  t199 = (v6633 + v6626)
  t200 = (v6645 ^ v6643)
  t201 = (v6647 * v6643)
  t202 = (v6658 >> 0x3c)
  t203 = (v6667 >> 0x20)
  t204 = (v6669 >> (zext<64>(extract<7:0>(v6660)) & 0x3f))
  t205 = (v6676 ^ v6654)
  t206 = (v6683 * v6643)
  t207 = (v6690 ^ v6622)
  t208 = (v6701 ^ v6694)
  t209 = (v6712 ^ v6710)
  t210 = (v6725 * v6710)
  t211 = (v6736 >> 0x3c)
  t212 = (v6745 >> 0x20)
  t213 = (v6747 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
  t214 = (v6754 ^ v6732)
  t215 = (v6761 * v6710)
  t216 = (v6768 ^ v6622)
  t217 = (v6779 ^ v6772)
  t218 = (v6781 | v6703)
  t219 = concat(0x0, ((v6800 == 1) ? 0x1 : 0x0))
  t220 = (v6806 ^ v6804)
  t221 = (v6808 * v6804)
  t222 = (v6819 >> 0x3c)
  t223 = (v6828 >> 0x20)
  t224 = (v6830 >> (zext<64>(extract<7:0>(v6821)) & 0x3f))
  t225 = (v6837 ^ v6815)
  t226 = (v6844 * v6804)
  t227 = (v6853 ^ v6622)
  t228 = concat(0x0, ((v6872 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6878)
  t230 = (v6901 ^ v6899)
  t231 = (v6903 * v6899)
  t232 = (v6914 >> 0x3c)
  t233 = (v6923 >> 0x20)
  t234 = (v6925 >> (zext<64>(extract<7:0>(v6916)) & 0x3f))
  t235 = (v6932 ^ v6910)
  t236 = (v6948 ^ v6946)
  t237 = (v6950 * v6946)
  t238 = (v6961 >> 0x3c)
  t239 = (v6970 >> 0x20)
  t240 = (v6972 >> (zext<64>(extract<7:0>(v6963)) & 0x3f))
  t241 = (v6939 * v6899)
  t242 = (v6979 ^ v6957)
  t243 = (v6990 * v6946)
  t244 = (v6997 ^ v6986)
  t245 = (v7010 ^ v7008)
  t246 = (v7014 * v7008)
  t247 = (v7025 >> 0x3c)
  t248 = (v7034 >> 0x20)
  t249 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
  t250 = (v7050 ^ v7001)
  t251 = (v7043 ^ v7021)
  t252 = (v7059 * v7008)
  t253 = (v7066 ^ v6986)
  t254 = (v7077 ^ v7070)
  t255 = (v6635 * v6886)
  t256 = zext<?>(v7090)
  t257 = zext<?>(v7093)
  t258 = (v7112 - v7086)
  t259 = (v7114 * v7094)
  t260 = (v7079 | v7052)
  t261 = concat(extract<63:8>(v6851), ((v7131 == 1) ? 0x1 : 0x0))
  t262 = (v7137 ^ v7135)
  t263 = (v7150 * v7135)
  t264 = (v7161 >> 0x3c)
  t265 = (v7170 >> 0x20)
  t266 = (v7172 >> (zext<64>(extract<7:0>(v7163)) & 0x3f))
  t267 = (v7179 ^ v7157)
  t268 = (v7186 * v7135)
  t269 = concat(0x0, ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) & ((v7131 == 1) ? 0x1 : 0x0)))
  t270 = (v7193 ^ v6986)
  t271 = concat(0x0, ((v7219 == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7226)
  t273 = zext<?>(v7229)
  t274 = (v7252 ^ v7250)
  t275 = (v7254 * v7250)
  t276 = (v7265 >> 0x3c)
  t277 = (v7274 >> 0x20)
  t278 = (v7276 >> (zext<64>(extract<7:0>(v7267)) & 0x3f))
  t279 = (v7283 ^ v7261)
  t280 = (v7290 * v7250)
  t281 = (v7297 ^ v6986)
  t282 = (v7122 + v7086)
  t283 = (v7327 - v7319)
  t284 = (v7337 + v7329)
  t285 = (v7339 * v7237)
  t286 = concat(0x0, (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0))
  t287 = (v7351 + v7319)
  t288 = (v7386 ^ v7384)
  t289 = (v7388 * v7384)
  t290 = (v7399 >> 0x3c)
  t291 = (v7408 >> 0x20)
  t292 = (v7410 >> (zext<64>(extract<7:0>(v7401)) & 0x3f))
  t293 = (v7426 ^ v7424)
  t294 = (v7428 * v7424)
  t295 = (v7439 >> 0x3c)
  t296 = (v7448 >> 0x20)
  t297 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
  t298 = (v7417 ^ v7395)
  t299 = (v7464 * v7384)
  t300 = (v7457 ^ v7435)
  t301 = (v7475 * v7424)
  t302 = (v7482 ^ v7471)
  t303 = (v7493 ^ v7486)
  t304 = (v7504 ^ v7502)
  t305 = (v7506 * v7502)
  t306 = (v7517 >> 0x3c)
  t307 = (v7526 >> 0x20)
  t308 = (v7528 >> (zext<64>(extract<7:0>(v7519)) & 0x3f))
  t309 = (v7535 ^ v7513)
  t310 = (v7542 * v7502)
  t311 = (v7549 ^ v7471)
  t312 = (v7560 ^ v7553)
  t313 = zext<?>(v7569)
  t314 = zext<?>(v7572)
  t315 = zext<?>(v7581)
  t316 = (v7595 - v7380)
  t317 = (v7597 * v7582)
  t318 = (v7562 | v7495)
  t319 = concat(extract<63:8>(v7495), ((v7627 == 1) ? 0x1 : 0x0))
  t320 = (v7633 ^ v7631)
  t321 = (v7635 * v7631)
  t322 = (v7646 >> 0x3c)
  t323 = (v7655 >> 0x20)
  t324 = (v7657 >> (zext<64>(extract<7:0>(v7648)) & 0x3f))
  t325 = (v7664 ^ v7642)
  t326 = (v7671 * v7631)
  t327 = concat(0x0, ((((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0) & ((v7627 == 1) ? 0x1 : 0x0)))
  t328 = (v7678 ^ v7471)
  t329 = concat(0x0, ((v7704 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v7711)
  t331 = zext<?>(v7714)
  t332 = (v7737 ^ v7735)
  t333 = (v7739 * v7735)
  t334 = (v7750 >> 0x3c)
  t335 = (v7759 >> 0x20)
  t336 = (v7761 >> (zext<64>(extract<7:0>(v7752)) & 0x3f))
  t337 = (v7768 ^ v7746)
  t338 = (v7775 * v7735)
  t339 = (v7782 ^ v7471)
  t340 = (v7786 - v7380)
  t341 = (v7793 - v7620)
  t342 = (v7822 + v7801)
  t343 = (v7824 * v7722)
  t344 = concat(extract<63:8>(v6886), (((~(v7851) & ~(v7855)) == 1) ? 0x1 : 0x0))
  t345 = (v7861 ^ v7859)
  t346 = (v7863 * v7859)
  t347 = (v7874 >> 0x3c)
  t348 = (v7883 >> 0x20)
  t349 = (v7885 >> (zext<64>(extract<7:0>(v7876)) & 0x3f))
  t350 = (v7892 ^ v7870)
  t351 = (v7966 * v7859)
  t352 = (v7979 ^ v7977)
  t353 = (v7981 * v7977)
  t354 = (v7992 >> 0x3c)
  t355 = (v8001 >> 0x20)
  t356 = (v8003 >> (zext<64>(extract<7:0>(v7994)) & 0x3f))
  t357 = (v8010 ^ v7988)
  t358 = (v8017 * v7977)
  t359 = (v8024 ^ v7973)
  t360 = (v8037 ^ v8035)
  t361 = (v8039 * v8035)
  t362 = (v8050 >> 0x3c)
  t363 = (v8059 >> 0x20)
  t364 = (v8061 >> (zext<64>(extract<7:0>(v8052)) & 0x3f))
  t365 = (v8075 ^ v8028)
  t366 = (v8068 ^ v8046)
  t367 = (v8084 * v8035)
  t368 = (v8091 ^ v7973)
  t369 = (v8102 ^ v8095)
  t370 = zext<?>(v8111)
  t371 = concat(extract<63:8>(v8112), (extract<7:0>(v6352) & (((~(v7851) & ~(v7855)) == 1) ? 0x1 : 0x0)))
  t372 = (v7809 + v7832)
  t373 = (v8121 + v7380)
  t374 = (v8131 - v8123)
  t375 = zext<?>(v8142)
  t376 = (v8133 * v8143)
  t377 = (v8104 | v8077)
  t378 = concat(extract<63:8>(v8160), ((v8165 == 1) ? 0x1 : 0x0))
  t379 = (v8171 ^ v8169)
  t380 = (v8173 * v8169)
  t381 = (v8184 >> 0x3c)
  t382 = (v8193 >> 0x20)
  t383 = (v8195 >> (zext<64>(extract<7:0>(v8186)) & 0x3f))
  t384 = (v8202 ^ v8180)
  t385 = (v8222 * v8169)
  t386 = concat(extract<63:8>(v8160), (((v8165 == 1) ? 0x1 : 0x0) & (((~(v7851) & ~(v7855)) == 1) ? 0x1 : 0x0)))
  t387 = (v8229 ^ v7973)
  t388 = concat(0x0, ((v8262 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v8267)
  t390 = zext<?>(v8270)
  t391 = (v8280 ^ v8278)
  t392 = (v8282 * v8278)
  t393 = (v8293 >> 0x3c)
  t394 = (v8302 >> 0x20)
  t395 = (v8304 >> (zext<64>(extract<7:0>(v8295)) & 0x3f))
  t396 = (v8311 ^ v8289)
  t397 = (v8318 * v8278)
  t398 = (v8325 ^ v7973)
  t399 = (v8336 - v7380)
  t400 = (v8338 - v7620)
  t401 = (v8346 - v7832)
  t402 = (v8354 - v8156)
  t403 = (v8370 + v8362)
  t404 = (v8123 + v7910)
  t405 = (v8380 + v8156)
  t406 = (v8396 + v8388)
  t407 = (v8372 * v8271)
  t408 = (v8398 + v8406)
  t409 = (v8418 | v8420)
  t410 = (v8422 | v6879)
  t411 = (v8451 - v8453)
  t412 = (v8463 | v8465)
  t413 = (v8429 | v8474)
  t414 = (v8476 | v8467)
  t415 = (v8483 | v8271)
  t416 = (v8455 * v8490)
  t417 = (v8497 + v8453)
  t418 = (v7382 - v8453)
  t419 = (v8522 * v8490)
  t420 = (v8530 + v8453)
  t421 = (v8520 - v7949)
  t422 = (v8542 * v8490)
  t423 = (v8550 + v7949)
  t424 = zext<?>(v8573)
  t425 = (v7949 - v8574)
  t426 = (v8576 * v8490)
  t427 = (v8584 + v8574)
  t428 = (v8607 ^ v8609)
  t429 = (v8618 - v8611)
  t430 = (v8628 + v8620)
  t431 = (v8630 * v8490)
  t432 = (v8642 + v8611)
  t433 = (v8644 + v8638)
  t434 = (v8682 ^ v8609)
  t435 = (v8691 ^ v8609)
  t436 = (v8693 - v8684)
  t437 = (v8708 + v8700)
  t438 = (v8718 + v7301)
  t439 = (v8720 * v8465)
  t440 = (v8732 - v8728)
  t441 = (v8734 * v8420)
  t442 = (v8329 - v8728)
  t443 = (v8746 - v8742)
  t444 = (v8762 + v8754)
  t445 = (v8764 * v8271)
  t446 = (v8271 | v8420)
  t447 = (v8783 + v8684)
  t448 = (v8710 * v8776)
  t449 = (v8785 + v8793)
  t450 = (v8818 + v8816)
  t451 = (v8820 + v8728)
  t452 = (v8828 + v8742)
  t453 = (v8846 + v8844)
  t454 = (v8848 + v8772)
  t455 = (v8875 | v7582)
  t456 = (v8884 * v8467)
  t457 = (v8892 * v8467)
  t458 = (v8904 + v8900)
  t459 = (v8906 * v8877)
  t460 = (v8900 - v8914)
  t461 = (v8928 + v8926)
  t462 = (v8930 * v8776)
  t463 = (v8886 + v8816)
  t464 = (v8942 + v8914)
  t465 = (v8950 + v8938)
  t466 = (v8966 + v8958)
  t467 = (v8968 + v8410)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2050)
  t476 = extract<55:48>(v2050)
  t477 = extract<47:40>(v2050)
  t478 = extract<39:32>(v2050)
  t479 = extract<31:24>(v2050)
  t480 = extract<23:16>(v2050)
  t481 = extract<15:8>(v2050)
  t482 = extract<63:56>(v2056)
  t483 = extract<55:48>(v2056)
  t484 = extract<47:40>(v2056)
  t485 = extract<39:32>(v2056)
  t486 = extract<31:24>(v2056)
  t487 = extract<23:16>(v2056)
  t488 = extract<15:8>(v2056)
  t489 = extract<63:56>(v2048)
  t490 = extract<55:48>(v2048)
  t491 = extract<47:40>(v2048)
  t492 = extract<39:32>(v2048)
  t493 = extract<31:24>(v2048)
  t494 = extract<23:16>(v2048)
  t495 = extract<15:8>(v2048)
  t496 = extract<63:56>(v2049)
  t497 = extract<55:48>(v2049)
  t498 = extract<47:40>(v2049)
  t499 = extract<39:32>(v2049)
  t500 = extract<31:24>(v2049)
  t501 = extract<23:16>(v2049)
  t502 = extract<15:8>(v2049)
  t503 = extract<63:56>(v2055)
  t504 = extract<55:48>(v2055)
  t505 = extract<47:40>(v2055)
  t506 = extract<39:32>(v2055)
  t507 = extract<31:24>(v2055)
  t508 = extract<23:16>(v2055)
  t509 = extract<15:8>(v2055)
  t510 = extract<63:56>(v2054)
  t511 = extract<55:48>(v2054)
  t512 = extract<47:40>(v2054)
  t513 = extract<39:32>(v2054)
  t514 = extract<31:24>(v2054)
  t515 = extract<23:16>(v2054)
  t516 = extract<15:8>(v2054)
  t517 = extract<63:56>(v2051)
  t518 = extract<55:48>(v2051)
  t519 = extract<47:40>(v2051)
  t520 = extract<39:32>(v2051)
  t521 = extract<31:24>(v2051)
  t522 = extract<23:16>(v2051)
  t523 = extract<15:8>(v2051)
  t524 = extract<63:56>(v2247)
  t525 = extract<55:48>(v2247)
  t526 = extract<47:40>(v2247)
  t527 = extract<39:32>(v2247)
  t528 = extract<31:24>(v2247)
  t529 = extract<23:16>(v2247)
  t530 = extract<15:8>(v2247)
  t531 = extract<63:56>(v2058)
  t532 = extract<55:48>(v2058)
  t533 = extract<47:40>(v2058)
  t534 = extract<39:32>(v2058)
  t535 = extract<31:24>(v2058)
  t536 = extract<23:16>(v2058)
  t537 = extract<15:8>(v2058)
  t538 = extract<63:56>(v2053)
  t539 = extract<55:48>(v2053)
  t540 = extract<47:40>(v2053)
  t541 = extract<39:32>(v2053)
  t542 = extract<31:24>(v2053)
  t543 = extract<23:16>(v2053)
  t544 = extract<15:8>(v2053)
  t545 = extract<63:56>(v2057)
  t546 = extract<55:48>(v2057)
  t547 = extract<47:40>(v2057)
  t548 = extract<39:32>(v2057)
  t549 = extract<31:24>(v2057)
  t550 = extract<23:16>(v2057)
  t551 = extract<15:8>(v2057)
  t552 = extract<63:56>(v3010)
  t553 = extract<55:48>(v3010)
  t554 = extract<47:40>(v3010)
  t555 = extract<39:32>(v3010)
  t556 = extract<31:24>(v3010)
  t557 = extract<23:16>(v3010)
  t558 = extract<15:8>(v3010)
  t559 = (v3301 - v3308)
  t560 = (extract<31:0>(v3320) & extract<31:0>(v3246))
  t561 = extract<63:56>(v3323)
  t562 = extract<55:48>(v3323)
  t563 = extract<47:40>(v3323)
  t564 = extract<39:32>(v3323)
  t565 = extract<31:24>(v3322)
  t566 = extract<23:16>(v3322)
  t567 = extract<15:8>(v3322)
  t568 = extract<63:56>(v3456)
  t569 = extract<55:48>(v3456)
  t570 = extract<47:40>(v3456)
  t571 = extract<39:32>(v3456)
  t572 = extract<31:24>(v3456)
  t573 = extract<23:16>(v3456)
  t574 = extract<15:8>(v3456)
  t575 = (v3646 - v3653)
  t576 = (0x1 & ((v3573 == 1) ? 0x1 : 0x0))
  t577 = zext<?>(v3667)
  t578 = (extract<31:0>(v3665) & v3668)
  t579 = extract<63:56>(v3672)
  t580 = extract<55:48>(v3672)
  t581 = extract<47:40>(v3672)
  t582 = extract<39:32>(v3672)
  t583 = extract<31:24>(v3671)
  t584 = extract<23:16>(v3671)
  t585 = extract<15:8>(v3671)
  t586 = extract<63:56>(v3743)
  t587 = extract<55:48>(v3743)
  t588 = extract<47:40>(v3743)
  t589 = extract<39:32>(v3743)
  t590 = extract<31:24>(v3743)
  t591 = extract<23:16>(v3743)
  t592 = extract<15:8>(v3743)
  t593 = extract<63:56>(v3822)
  t594 = extract<55:48>(v3822)
  t595 = extract<47:40>(v3822)
  t596 = extract<39:32>(v3822)
  t597 = extract<31:24>(v3822)
  t598 = extract<23:16>(v3822)
  t599 = extract<15:8>(v3822)
  t600 = extract<63:56>(v4058)
  t601 = extract<55:48>(v4058)
  t602 = extract<47:40>(v4058)
  t603 = extract<39:32>(v4058)
  t604 = extract<31:24>(v4058)
  t605 = extract<23:16>(v4058)
  t606 = extract<15:8>(v4058)
  t607 = extract<63:56>(v4358)
  t608 = extract<55:48>(v4358)
  t609 = extract<47:40>(v4358)
  t610 = extract<39:32>(v4358)
  t611 = extract<31:24>(v4358)
  t612 = extract<23:16>(v4358)
  t613 = extract<15:8>(v4358)
  t614 = extract<31:24>(v4645)
  t615 = extract<23:16>(v4645)
  t616 = extract<15:8>(v4645)
  t617 = extract<31:0>(v4645)
  t618 = extract<63:56>(v4839)
  t619 = extract<55:48>(v4839)
  t620 = extract<47:40>(v4839)
  t621 = extract<39:32>(v4839)
  t622 = extract<31:24>(v4839)
  t623 = extract<23:16>(v4839)
  t624 = extract<15:8>(v4839)
  t625 = extract<63:56>(v4930)
  t626 = extract<55:48>(v4930)
  t627 = extract<47:40>(v4930)
  t628 = extract<39:32>(v4930)
  t629 = extract<31:24>(v4930)
  t630 = extract<23:16>(v4930)
  t631 = extract<15:8>(v4930)
  t632 = extract<63:56>(v4983)
  t633 = extract<55:48>(v4983)
  t634 = extract<47:40>(v4983)
  t635 = extract<39:32>(v4983)
  t636 = extract<31:24>(v4983)
  t637 = extract<23:16>(v4983)
  t638 = extract<15:8>(v4983)
  t639 = extract<31:0>(v4878)
  t640 = extract<63:56>(v5017)
  t641 = extract<55:48>(v5017)
  t642 = extract<47:40>(v5017)
  t643 = extract<39:32>(v5017)
  t644 = extract<31:24>(v5017)
  t645 = extract<23:16>(v5017)
  t646 = extract<15:8>(v5017)
  t647 = extract<63:56>(v5081)
  t648 = extract<55:48>(v5081)
  t649 = extract<47:40>(v5081)
  t650 = extract<39:32>(v5081)
  t651 = extract<31:24>(v5081)
  t652 = extract<23:16>(v5081)
  t653 = extract<15:8>(v5081)
  t654 = extract<63:56>(v4963)
  t655 = extract<55:48>(v4963)
  t656 = extract<47:40>(v4963)
  t657 = extract<39:32>(v4963)
  t658 = extract<31:24>(v4963)
  t659 = extract<23:16>(v4963)
  t660 = extract<15:8>(v4963)
  t661 = extract<63:56>(v5285)
  t662 = extract<55:48>(v5285)
  t663 = extract<47:40>(v5285)
  t664 = extract<39:32>(v5285)
  t665 = extract<31:24>(v5285)
  t666 = extract<23:16>(v5285)
  t667 = extract<15:8>(v5285)
  t668 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5101, v5102, v5103, v5104, v5105, v5106, v5107, v5108)
  t669 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t670 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t671 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t672 = concat(v5090, v5091, v5092, v5093, v5094, v5095, v5096, v5097, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t673 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t674 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t675 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5026, v5027, v5028, v5029, v5030, v5031, v5032, v5033)
  t676 = concat(v4992, v4993, v4994, v4995, v4996, v4997, v4998, v4999, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t677 = concat(v4939, v4940, v4941, v4942, v4943, v4944, v4945, v4946, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t678 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4868, v4869, v4870, v4871, v4872, v4873, v4874, v4875)
  t679 = extract<63:56>(v6266)
  t680 = extract<55:48>(v6266)
  t681 = extract<47:40>(v6266)
  t682 = extract<39:32>(v6266)
  t683 = extract<31:24>(v6266)
  t684 = extract<23:16>(v6266)
  t685 = extract<15:8>(v6266)
  t686 = extract<63:56>(v6287)
  t687 = extract<55:48>(v6287)
  t688 = extract<47:40>(v6287)
  t689 = extract<39:32>(v6287)
  t690 = extract<31:24>(v6287)
  t691 = extract<23:16>(v6287)
  t692 = extract<15:8>(v6287)
  t693 = extract<63:56>(v5421)
  t694 = extract<55:48>(v5421)
  t695 = extract<47:40>(v5421)
  t696 = extract<39:32>(v5421)
  t697 = extract<31:24>(v5421)
  t698 = extract<23:16>(v5421)
  t699 = extract<15:8>(v5421)
  t700 = (v6352 - v6363)
  t701 = extract<63:56>(v6443)
  t702 = extract<55:48>(v6443)
  t703 = extract<47:40>(v6443)
  t704 = extract<39:32>(v6443)
  t705 = extract<31:24>(v6443)
  t706 = extract<23:16>(v6443)
  t707 = extract<15:8>(v6443)
  t708 = extract<63:56>(v6501)
  t709 = extract<55:48>(v6501)
  t710 = extract<47:40>(v6501)
  t711 = extract<39:32>(v6501)
  t712 = extract<31:24>(v6501)
  t713 = extract<23:16>(v6501)
  t714 = extract<15:8>(v6501)
  t715 = extract<63:56>(v6566)
  t716 = extract<55:48>(v6566)
  t717 = extract<47:40>(v6566)
  t718 = extract<39:32>(v6566)
  t719 = extract<31:24>(v6566)
  t720 = extract<23:16>(v6566)
  t721 = extract<15:8>(v6566)
  t722 = (v6857 - v6864)
  t723 = (extract<31:0>(v6876) & extract<31:0>(v6802))
  t724 = extract<63:56>(v6879)
  t725 = extract<55:48>(v6879)
  t726 = extract<47:40>(v6879)
  t727 = extract<39:32>(v6879)
  t728 = extract<31:24>(v6878)
  t729 = extract<23:16>(v6878)
  t730 = extract<15:8>(v6878)
  t731 = extract<31:0>(v6352)
  t732 = (v7090 & extract<31:0>(v6380))
  t733 = extract<63:56>(v7094)
  t734 = extract<55:48>(v7094)
  t735 = extract<47:40>(v7094)
  t736 = extract<39:32>(v7094)
  t737 = extract<31:24>(v7093)
  t738 = extract<23:16>(v7093)
  t739 = extract<15:8>(v7093)
  t740 = extract<63:56>(v7012)
  t741 = extract<55:48>(v7012)
  t742 = extract<47:40>(v7012)
  t743 = extract<39:32>(v7012)
  t744 = extract<31:24>(v7012)
  t745 = extract<23:16>(v7012)
  t746 = extract<15:8>(v7012)
  t747 = (v7204 - v7211)
  t748 = ((((~(v6374) & ~(v6378)) == 1) ? 0x1 : 0x0) & ((v7131 == 1) ? 0x1 : 0x0))
  t749 = zext<?>(v7225)
  t750 = (extract<31:0>(v7223) & v7226)
  t751 = extract<63:56>(v7230)
  t752 = extract<55:48>(v7230)
  t753 = extract<47:40>(v7230)
  t754 = extract<39:32>(v7230)
  t755 = extract<31:24>(v7229)
  t756 = extract<23:16>(v7229)
  t757 = extract<15:8>(v7229)
  t758 = extract<63:56>(v7301)
  t759 = extract<55:48>(v7301)
  t760 = extract<47:40>(v7301)
  t761 = extract<39:32>(v7301)
  t762 = extract<31:24>(v7301)
  t763 = extract<23:16>(v7301)
  t764 = extract<15:8>(v7301)
  t765 = (v6352 - v7353)
  t766 = (v7569 & extract<31:0>(v7370))
  t767 = extract<7:0>(v7572)
  t768 = zext<?>(v7580)
  t769 = extract<63:56>(v7582)
  t770 = extract<55:48>(v7582)
  t771 = extract<47:40>(v7582)
  t772 = extract<39:32>(v7582)
  t773 = extract<31:24>(v7581)
  t774 = extract<23:16>(v7581)
  t775 = extract<15:8>(v7581)
  t776 = extract<63:56>(v7380)
  t777 = extract<55:48>(v7380)
  t778 = extract<47:40>(v7380)
  t779 = extract<39:32>(v7380)
  t780 = extract<31:24>(v7380)
  t781 = extract<23:16>(v7380)
  t782 = extract<15:8>(v7380)
  t783 = (v7689 - v7696)
  t784 = ((((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0) & ((v7627 == 1) ? 0x1 : 0x0))
  t785 = zext<?>(v7710)
  t786 = (extract<31:0>(v7708) & v7711)
  t787 = extract<63:56>(v7715)
  t788 = extract<55:48>(v7715)
  t789 = extract<47:40>(v7715)
  t790 = extract<39:32>(v7715)
  t791 = extract<31:24>(v7714)
  t792 = extract<23:16>(v7714)
  t793 = extract<15:8>(v7714)
  t794 = extract<63:56>(v7620)
  t795 = extract<55:48>(v7620)
  t796 = extract<47:40>(v7620)
  t797 = extract<39:32>(v7620)
  t798 = extract<31:24>(v7620)
  t799 = extract<23:16>(v7620)
  t800 = extract<15:8>(v7620)
  t801 = extract<63:56>(v6352)
  t802 = extract<55:48>(v6352)
  t803 = extract<47:40>(v6352)
  t804 = extract<39:32>(v6352)
  t805 = extract<31:24>(v6352)
  t806 = extract<23:16>(v6352)
  t807 = extract<15:8>(v6352)
  t808 = (v6352 - v7836)
  t809 = extract<63:56>(v7910)
  t810 = extract<55:48>(v7910)
  t811 = extract<47:40>(v7910)
  t812 = extract<39:32>(v7910)
  t813 = extract<31:24>(v7910)
  t814 = extract<23:16>(v7910)
  t815 = extract<15:8>(v7910)
  t816 = extract<63:56>(v7923)
  t817 = extract<55:48>(v7923)
  t818 = extract<47:40>(v7923)
  t819 = extract<39:32>(v7923)
  t820 = extract<31:24>(v7923)
  t821 = extract<23:16>(v7923)
  t822 = extract<15:8>(v7923)
  t823 = extract<63:56>(v7953)
  t824 = extract<55:48>(v7953)
  t825 = extract<47:40>(v7953)
  t826 = extract<39:32>(v7953)
  t827 = extract<31:24>(v7953)
  t828 = extract<23:16>(v7953)
  t829 = extract<15:8>(v7953)
  t830 = (extract<7:0>(v6352) & (((~(v7851) & ~(v7855)) == 1) ? 0x1 : 0x0))
  t831 = zext<?>(v8141)
  t832 = extract<63:56>(v8143)
  t833 = extract<55:48>(v8143)
  t834 = extract<47:40>(v8143)
  t835 = extract<39:32>(v8143)
  t836 = extract<31:24>(v8142)
  t837 = extract<23:16>(v8142)
  t838 = extract<15:8>(v8142)
  t839 = extract<31:24>(v8213)
  t840 = extract<23:16>(v8213)
  t841 = extract<15:8>(v8213)
  t842 = extract<31:0>(v8213)
  t843 = (v8240 - v8247)
  t844 = (((v8165 == 1) ? 0x1 : 0x0) & (((~(v7851) & ~(v7855)) == 1) ? 0x1 : 0x0))
  t845 = zext<?>(v8266)
  t846 = (extract<31:0>(v8264) & v8267)
  t847 = extract<63:56>(v8410)
  t848 = extract<55:48>(v8410)
  t849 = extract<47:40>(v8410)
  t850 = extract<39:32>(v8410)
  t851 = extract<31:24>(v8410)
  t852 = extract<23:16>(v8410)
  t853 = extract<15:8>(v8410)
  t854 = extract<63:56>(v8501)
  t855 = extract<55:48>(v8501)
  t856 = extract<47:40>(v8501)
  t857 = extract<39:32>(v8501)
  t858 = extract<31:24>(v8501)
  t859 = extract<23:16>(v8501)
  t860 = extract<15:8>(v8501)
  t861 = extract<63:56>(v8554)
  t862 = extract<55:48>(v8554)
  t863 = extract<47:40>(v8554)
  t864 = extract<39:32>(v8554)
  t865 = extract<31:24>(v8554)
  t866 = extract<23:16>(v8554)
  t867 = extract<15:8>(v8554)
  t868 = extract<31:0>(v8449)
  t869 = extract<63:56>(v8588)
  t870 = extract<55:48>(v8588)
  t871 = extract<47:40>(v8588)
  t872 = extract<39:32>(v8588)
  t873 = extract<31:24>(v8588)
  t874 = extract<23:16>(v8588)
  t875 = extract<15:8>(v8588)
  t876 = extract<63:56>(v8652)
  t877 = extract<55:48>(v8652)
  t878 = extract<47:40>(v8652)
  t879 = extract<39:32>(v8652)
  t880 = extract<31:24>(v8652)
  t881 = extract<23:16>(v8652)
  t882 = extract<15:8>(v8652)
  t883 = extract<63:56>(v8534)
  t884 = extract<55:48>(v8534)
  t885 = extract<47:40>(v8534)
  t886 = extract<39:32>(v8534)
  t887 = extract<31:24>(v8534)
  t888 = extract<23:16>(v8534)
  t889 = extract<15:8>(v8534)
  t890 = extract<63:56>(v8797)
  t891 = extract<55:48>(v8797)
  t892 = extract<47:40>(v8797)
  t893 = extract<39:32>(v8797)
  t894 = extract<31:24>(v8797)
  t895 = extract<23:16>(v8797)
  t896 = extract<15:8>(v8797)
  t897 = extract<63:56>(v8856)
  t898 = extract<55:48>(v8856)
  t899 = extract<47:40>(v8856)
  t900 = extract<39:32>(v8856)
  t901 = extract<31:24>(v8856)
  t902 = extract<23:16>(v8856)
  t903 = extract<15:8>(v8856)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816cded5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c95e92: mov rbp, rsp
    rbp = v2770;

    // 0x180c95e9c: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x180c95ea1: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180c95ea9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180c95eda: mov rsi, rdx
    rsi = v2828;

    // 0x180c95eed: imul rdi, rax
    rdi = v2848;

    // 0x180c95f32: imul rsi, rax
    rsi = v2925;

    // 0x180c95f4d: mov rsi, r9
    rsi = v2792;

    // 0x180c95f50: mov r8, r9
    r8 = v2792;

    // 0x180c95f53: xor r8, rdx
    r8 = t1;

    // 0x180c95f56: imul r8, rdx
    r8 = t2;

    // 0x180c95f5a: mov rcx, r8
    rcx = v2977;

    // 0x180c95f5d: shr rcx, 0x3c
    rcx = t3;

    // 0x180c95f61: mov rdi, r8
    rdi = v2977;

    // 0x180c95f64: shr rdi, 0x20
    rdi = t4;

    // 0x180c95f68: shr rdi, cl
    rdi = t5;

    // 0x180c95f75: mov r10, rsi
    r10 = v2966;

    // 0x180c95f78: mov rbx, rsi
    rbx = v2966;

    // 0x180c95f7b: xor r10, r9
    r10 = t6;

    // 0x180c95f7e: imul r10, r9
    r10 = t7;

    // 0x180c95f82: mov rcx, r10
    rcx = v3019;

    // 0x180c95f85: shr rcx, 0x3c
    rcx = t8;

    // 0x180c95f89: mov rsi, r10
    rsi = v3019;

    // 0x180c95f8c: shr rsi, 0x20
    rsi = t9;

    // 0x180c95f90: shr rsi, cl
    rsi = t10;

    // 0x180c95f93: xor rdi, r8
    rdi = t11;

    // 0x180c95f96: imul rdi, rdx
    rdi = t12;

    // 0x180c95f9a: xor rsi, r10
    rsi = t13;

    // 0x180c95f9d: imul rsi, r9
    rsi = t14;

    // 0x180c95fa1: xor rdi, rsi
    rdi = t15;

    // 0x180c95fae: add rdx, rdi
    rdx = t16;

    // 0x180c95fbb: mov r8, rbx
    r8 = v3010;

    // 0x180c95fbe: xor r8, rdi
    r8 = t17;

    // 0x180c95fc1: imul r8, rdi
    r8 = t18;

    // 0x180c95fc5: mov rcx, r8
    rcx = v3098;

    // 0x180c95fc8: shr rcx, 0x3c
    rcx = t19;

    // 0x180c95fcc: mov r9, r8
    r9 = v3098;

    // 0x180c95fcf: shr r9, 0x20
    r9 = t20;

    // 0x180c95fd3: shr r9, cl
    r9 = t21;

    // 0x180c95fd6: xor r9, r8
    r9 = t22;

    // 0x180c95fd9: imul r9, rdi
    r9 = t23;

    // 0x180c95fdd: xor r9, rsi
    r9 = t24;

    // 0x180c95fea: xor r8, r9
    r8 = t25;

    // 0x180c95ff7: mov r9, rbx
    r9 = v3010;

    // 0x180c95ffe: xor r9, rdi
    r9 = t26;

    // 0x180c96001: imul r9, rdi
    r9 = t27;

    // 0x180c96005: mov rcx, r9
    rcx = v3176;

    // 0x180c96008: shr rcx, 0x3c
    rcx = t28;

    // 0x180c9600c: mov r10, r9
    r10 = v3176;

    // 0x180c9600f: shr r10, 0x20
    r10 = t29;

    // 0x180c96013: shr r10, cl
    r10 = t30;

    // 0x180c96016: xor r10, r9
    r10 = t31;

    // 0x180c96019: imul r10, rdi
    r10 = t32;

    // 0x180c9601d: xor r10, rsi
    r10 = t33;

    // 0x180c9602a: xor rcx, r10
    rcx = t34;

    // 0x180c9602f: or rcx, r8
    rcx = t35;

    // 0x180c96032: sete dil
    rdi = t36;

    // 0x180c96040: mov r9, rbx
    r9 = v3010;

    // 0x180c96043: xor r9, r8
    r9 = t37;

    // 0x180c96046: imul r9, r8
    r9 = t38;

    // 0x180c9604a: mov rcx, r9
    rcx = v3259;

    // 0x180c9604d: shr rcx, 0x3c
    rcx = t39;

    // 0x180c96051: mov r10, r9
    r10 = v3259;

    // 0x180c96054: shr r10, 0x20
    r10 = t40;

    // 0x180c96058: shr r10, cl
    r10 = t41;

    // 0x180c9605b: xor r10, r9
    r10 = t42;

    // 0x180c9605e: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v2051;

    // 0x180c96066: imul r10, r8
    r10 = t43;

    // 0x180c9606a: xor r10, rsi
    r10 = t44;

    // 0x180c9607f: sete cl
    rcx = t45;

    // 0x180c96082: and ecx, edi
    rcx = t46;

    // 0x180c96084: mov r15, rcx
    r15 = v3323;

    // 0x180c96095: mov r8, rbx
    r8 = v3295;

    // 0x180c96098: xor r8, rdi
    r8 = t47;

    // 0x180c9609b: imul r8, rdi
    r8 = t48;

    // 0x180c9609f: mov rcx, r8
    rcx = v3354;

    // 0x180c960a2: shr rcx, 0x3c
    rcx = t49;

    // 0x180c960a6: mov rsi, r8
    rsi = v3354;

    // 0x180c960a9: shr rsi, 0x20
    rsi = t50;

    // 0x180c960ad: shr rsi, cl
    rsi = t51;

    // 0x180c960b0: xor rsi, r8
    rsi = t52;

    // 0x180c960bd: mov r10, rbx
    r10 = v3295;

    // 0x180c960c0: xor r10, r9
    r10 = t53;

    // 0x180c960c3: imul r10, r9
    r10 = t54;

    // 0x180c960c7: mov rcx, r10
    rcx = v3401;

    // 0x180c960ca: shr rcx, 0x3c
    rcx = t55;

    // 0x180c960ce: mov r8, r10
    r8 = v3401;

    // 0x180c960d1: shr r8, 0x20
    r8 = t56;

    // 0x180c960d5: shr r8, cl
    r8 = t57;

    // 0x180c960d8: imul rsi, rdi
    rsi = t58;

    // 0x180c960dc: xor r8, r10
    r8 = t59;

    // 0x180c960df: imul r8, r9
    r8 = t60;

    // 0x180c960e3: xor r8, rsi
    r8 = t61;

    // 0x180c960f0: mov r9, rbx
    r9 = v3295;

    // 0x180c960f3: mov r14, rbx
    r14 = v3295;

    // 0x180c960f6: xor r9, rdi
    r9 = t62;

    // 0x180c960f9: imul r9, rdi
    r9 = t63;

    // 0x180c960fd: mov rcx, r9
    rcx = v3465;

    // 0x180c96100: shr rcx, 0x3c
    rcx = t64;

    // 0x180c96104: mov r10, r9
    r10 = v3465;

    // 0x180c96107: shr r10, 0x20
    r10 = t65;

    // 0x180c9610b: shr r10, cl
    r10 = t66;

    // 0x180c96118: xor rcx, r8
    rcx = t67;

    // 0x180c9611b: xor r10, r9
    r10 = t68;

    // 0x180c9611e: imul r10, rdi
    r10 = t69;

    // 0x180c96122: xor r10, rsi
    r10 = t70;

    // 0x180c9612f: xor r8, r10
    r8 = t71;

    // 0x180c96132: imul rdx, r15
    rdx = t72;

    // 0x180c9614a: sub rdi, rdx
    rdi = t73;

    // 0x180c9614d: imul rdi, r9
    rdi = v3556;

    // 0x180c96151: or r8, rcx
    r8 = t74;

    // 0x180c96154: sete bl
    rbx = t75;

    // 0x180c96161: mov r9, r14
    r9 = v3456;

    // 0x180c96168: xor r9, r8
    r9 = t76;

    // 0x180c9616b: imul r9, r8
    r9 = t77;

    // 0x180c9616f: mov rcx, r9
    rcx = v3599;

    // 0x180c96172: shr rcx, 0x3c
    rcx = t78;

    // 0x180c96176: mov r10, r9
    r10 = v3599;

    // 0x180c96179: shr r10, 0x20
    r10 = t79;

    // 0x180c9617d: shr r10, cl
    r10 = t80;

    // 0x180c96180: xor r10, r9
    r10 = t81;

    // 0x180c96183: imul r10, r8
    r10 = t82;

    // 0x180c96187: and al, bl
    rax = t83;

    // 0x180c96189: xor r10, rsi
    r10 = t84;

    // 0x180c9619e: sete cl
    rcx = t85;

    // 0x180c961a1: movzx eax, al
    rax = t86;

    // 0x180c961a4: and ecx, eax
    rcx = t87;

    // 0x180c961a6: mov r9, rcx
    r9 = v3672;

    // 0x180c961b7: mov r8, r14
    r8 = v3456;

    // 0x180c961ba: xor r8, rax
    r8 = t88;

    // 0x180c961bd: imul r8, rax
    r8 = t89;

    // 0x180c961c1: mov rcx, r8
    rcx = v3703;

    // 0x180c961c4: shr rcx, 0x3c
    rcx = t90;

    // 0x180c961c8: mov r10, r8
    r10 = v3703;

    // 0x180c961cb: shr r10, 0x20
    r10 = t91;

    // 0x180c961cf: shr r10, cl
    r10 = t92;

    // 0x180c961d2: xor r10, r8
    r10 = t93;

    // 0x180c961d5: imul r10, rax
    r10 = t94;

    // 0x180c961d9: xor r10, rsi
    r10 = t95;

    // 0x180c961e0: add rdi, rdx
    rdi = t96;

    // 0x180c961e3: mov rax, r10
    rax = v3743;

    // 0x180c961e6: sub rax, rdi
    rax = t97;

    // 0x180c961f3: add rcx, rax
    rcx = t98;

    // 0x180c961f6: imul rcx, r9
    rcx = t99;

    // 0x180c961fa: mov rdx, rcx
    rdx = v3789;

    // 0x180c9620f: add rdx, rdi
    rdx = t100;

    // 0x180c96212: mov rbx, rdx
    rbx = v3814;

    // 0x180c96215: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180c96227: mov rdi, r14
    rdi = v3824;

    // 0x180c9622a: xor rdi, rsi
    rdi = v3826;

    // 0x180c96231: mov rcx, rdi
    rcx = v3837;

    // 0x180c96238: mov rdx, rdi
    rdx = v3837;

    // 0x180c9624c: mov r9, r14
    r9 = v3824;

    // 0x180c9624f: xor r9, r8
    r9 = v3866;

    // 0x180c96256: mov rcx, r9
    rcx = v3877;

    // 0x180c9625d: mov r10, r9
    r10 = v3877;

    // 0x180c9628f: mov r8, r14
    r8 = v3824;

    // 0x180c96292: xor r8, rdi
    r8 = v3944;

    // 0x180c96299: mov rcx, r8
    rcx = v3955;

    // 0x180c962a0: mov r9, r8
    r9 = v3955;

    // 0x180c962d8: sub r8, rbx
    r8 = t101;

    // 0x180c962df: imul r8, rdi
    r8 = v4035;

    // 0x180c962e3: mov r10, r8
    r10 = v4054;

    // 0x180c962f7: mov r8, r14
    r8 = v3824;

    // 0x180c962fa: xor r8, rdi
    r8 = v4069;

    // 0x180c96301: mov rcx, r8
    rcx = v4080;

    // 0x180c96308: mov r9, r8
    r9 = v4080;

    // 0x180c96339: mov r8, rcx
    r8 = v4150;

    // 0x180c9634a: mov rsi, r14
    rsi = v3824;

    // 0x180c9634d: xor rsi, rax
    rsi = v4170;

    // 0x180c96354: mov rcx, rsi
    rcx = v4181;

    // 0x180c9635b: mov rdi, rsi
    rdi = v4181;

    // 0x180c9636f: sub rdi, rbx
    rdi = t102;

    // 0x180c96372: sub rdi, r10
    rdi = t103;

    // 0x180c96375: mov rbx, r10
    rbx = v4058;

    // 0x180c96386: add r10, rdi
    r10 = t104;

    // 0x180c9639e: seta r15b
    r15 = t105;

    // 0x180c963ac: mov rsi, r14
    rsi = v3824;

    // 0x180c963af: xor rsi, rax
    rsi = v4294;

    // 0x180c963b6: mov rcx, rsi
    rcx = v4305;

    // 0x180c963bd: mov rdx, rsi
    rdx = v4305;

    // 0x180c963cb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c963d3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c963dc: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c963e5: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x180c963f7: mov rdi, qword ptr [rbp - 8]
    rdi = v2887;

    // 0x180c96410: mov rdi, r14
    rdi = v3824;

    // 0x180c96413: xor rdi, rax
    rdi = v4412;

    // 0x180c9641a: mov rcx, rdi
    rcx = v4423;

    // 0x180c96421: mov rsi, rdi
    rsi = v4423;

    // 0x180c9643f: mov r13, r14
    r13 = v3824;

    // 0x180c96442: xor r13, rax
    r13 = v4470;

    // 0x180c96449: mov rcx, r13
    rcx = v4481;

    // 0x180c96450: mov rdi, r13
    rdi = v4481;

    // 0x180c96484: lea rsi, [rbx + r10]
    rsi = v4244;

    // 0x180c96488: add rsi, qword ptr [rbp - 0x10]
    rsi = t106;

    // 0x180c96496: sub rdi, rsi
    rdi = t107;

    // 0x180c964a1: imul rdi, r8
    rdi = v4567;

    // 0x180c964b5: mov rbx, r14
    rbx = v3824;

    // 0x180c964b8: xor rbx, r13
    rbx = v4601;

    // 0x180c964bf: mov rcx, rbx
    rcx = v4612;

    // 0x180c964c6: mov r11, rbx
    r11 = v4612;

    // 0x180c964da: mov r8, qword ptr [rbp - 0x88]
    r8 = v2945;

    // 0x180c964e1: mov r12, qword ptr [rbp - 0x28]
    r12 = v3456;

    // 0x180c9651a: mov rbx, r14
    rbx = v3824;

    // 0x180c9651d: xor rbx, r11
    rbx = v4707;

    // 0x180c96524: mov rcx, rbx
    rcx = v4718;

    // 0x180c9652b: mov rax, rbx
    rax = v4718;

    // 0x180c9653f: mov rcx, rax
    rcx = v4758;

    // 0x180c96542: sub rcx, qword ptr [rbp - 0x10]
    rcx = t108;

    // 0x180c96546: sub rcx, qword ptr [rbp - 0x30]
    rcx = t109;

    // 0x180c9654a: sub rcx, r10
    rcx = v4775;

    // 0x180c9654d: sub rcx, rdi
    rcx = t110;

    // 0x180c9655a: add rdx, rcx
    rdx = t111;

    // 0x180c9655d: add rsi, qword ptr [rbp - 0x20]
    rsi = t112;

    // 0x180c96561: add rsi, rdi
    rsi = t113;

    // 0x180c9656e: add rcx, rsi
    rcx = t114;

    // 0x180c96575: add rcx, rdx
    rcx = v4827;

    // 0x180c96578: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4020;

    // 0x180c9657c: mov r15, qword ptr [rbp - 8]
    r15 = v4575;

    // 0x180c96580: or rdx, r15
    rdx = v4847;

    // 0x180c96583: or rdx, qword ptr [rbp - 0x70]
    rdx = t115;

    // 0x180c96587: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x180c9658f: mov r10, qword ptr [rbp - 0x40]
    r10 = v4358;

    // 0x180c96593: mov rsi, r10
    rsi = v4878;

    // 0x180c96596: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3010;

    // 0x180c9659a: sub rsi, rdi
    rsi = t116;

    // 0x180c9659d: mov r11, qword ptr [rbp - 0x68]
    r11 = v3536;

    // 0x180c965a1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3672;

    // 0x180c965a5: or r11, rbx
    r11 = t117;

    // 0x180c965a8: mov r13, qword ptr [rbp - 0x50]
    r13 = v4150;

    // 0x180c965ac: or rdx, r13
    rdx = v4858;

    // 0x180c965af: or rdx, r11
    rdx = t118;

    // 0x180c965b2: or rdx, r8
    rdx = v4912;

    // 0x180c965b5: imul rsi, rdx
    rsi = t119;

    // 0x180c965b9: add rsi, rdi
    rsi = t120;

    // 0x180c965c1: mov rsi, rdi
    rsi = v4882;

    // 0x180c965c4: sub r14, rdi
    r14 = t121;

    // 0x180c965c7: imul r14, rdx
    r14 = t122;

    // 0x180c965cb: add r14, rdi
    r14 = t123;

    // 0x180c965ce: sub rsi, r9
    rsi = t124;

    // 0x180c965d1: imul rsi, rdx
    rsi = t125;

    // 0x180c965d5: add rsi, r9
    rsi = t126;

    // 0x180c965dd: mov esi, r10d
    rsi = t127;

    // 0x180c965e0: sub r9, rsi
    r9 = t128;

    // 0x180c965e3: imul r9, rdx
    r9 = t129;

    // 0x180c965e7: add r9, rsi
    r9 = t130;

    // 0x180c965fc: mov r9, qword ptr [rbp - 0x48]
    r9 = v2796;

    // 0x180c96603: mov r10, qword ptr [rbp - 0x28]
    r10 = v3456;

    // 0x180c96607: sub r10, rsi
    r10 = t131;

    // 0x180c96614: add rdi, r10
    rdi = t132;

    // 0x180c96617: imul rdi, rdx
    rdi = t133;

    // 0x180c96628: add rdx, rdi
    rdx = t134;

    // 0x180c9666f: add rdi, qword ptr [rbp - 0x78]
    rdi = t135;

    // 0x180c96673: imul rdi, rbx
    rdi = t136;

    // 0x180c9667d: sub r9, rdi
    r9 = t137;

    // 0x180c96680: imul r9, r15
    r9 = v5163;

    // 0x180c96684: sub rax, rdi
    rax = t138;

    // 0x180c96687: sub rax, r9
    rax = t139;

    // 0x180c96694: add r10, rax
    r10 = t140;

    // 0x180c9669b: or r8, r15
    r8 = v4849;

    // 0x180c966ab: imul rsi, r8
    rsi = v5139;

    // 0x180c966ba: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4371;

    // 0x180c966be: mov rax, qword ptr [rbp - 0x20]
    rax = v4345;

    // 0x180c966c5: add rax, rdi
    rax = t141;

    // 0x180c966c8: add rax, r9
    rax = t142;

    // 0x180c966cb: mov rdx, rax
    rdx = v5265;

    // 0x180c966d8: add rax, rdx
    rax = t143;

    // 0x180c966db: add rax, r10
    rax = v5277;

    // 0x180c966e6: mov rdi, r13
    rdi = v4903;

    // 0x180c966e9: or rdi, qword ptr [rbp - 0x18]
    rdi = v4020;

    // 0x180c966f7: imul rax, r11
    rax = t144;

    // 0x180c9670c: imul rsi, r11
    rsi = t145;

    // 0x180c9671a: add rdx, rsi
    rdx = t146;

    // 0x180c9671d: imul rdx, rdi
    rdx = v5335;

    // 0x180c96721: sub rsi, rdx
    rsi = t147;

    // 0x180c96724: mov rdi, rsi
    rdi = v5347;

    // 0x180c96731: add rsi, rdi
    rsi = t148;

    // 0x180c96734: imul rsi, r8
    rsi = v5359;

    // 0x180c96738: add rax, rbx
    rax = t149;

    // 0x180c9673b: add rax, rdx
    rax = t150;

    // 0x180c9673e: add rax, rsi
    rax = t151;

    // 0x180c9674b: add rdx, rax
    rdx = t152;

    // 0x180c9674e: add rdx, rcx
    rdx = t153;

    // 0x180c96758: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5226;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5285;

    // 0x18039059f: mov rsp, r12
    rsp = v4865;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;

    // 0x1803905d6: mov r12, rsp
    r12 = v6234;

    // 0x1817404b1: mov rax, qword ptr [r12]
    rax = v4839;

    // 0x1817404bf: add rcx, rax
    rcx = t165;

    // 0x1817404d0: add rdx, rax
    rdx = t166;

    // 0x1817404db: add rcx, qword ptr [r12 + 0x50]
    rcx = t167;

    // 0x1817404ea: add rax, rcx
    rax = t168;

    // 0x180c95e92: mov rbp, rsp
    rbp = v6326;

    // 0x180c95e9c: mov r9, qword ptr [r12 + 0x78]
    r9 = v4983;

    // 0x180c95ea9: mov r11, qword ptr [r12 + 0x198]
    r11 = v6287;

    // 0x180c95ebb: xor r13, r11
    r13 = t169;

    // 0x180c95ecd: seta al
    rax = t170;

    // 0x180c95eda: mov rsi, rdx
    rsi = v6384;

    // 0x180c95edd: sub rsi, r13
    rsi = t171;

    // 0x180c95eea: add rdi, rsi
    rdi = t172;

    // 0x180c95eed: imul rdi, rax
    rdi = t173;

    // 0x180c95ef1: add r13, rcx
    r13 = t174;

    // 0x180c95ef4: add r13, rdi
    r13 = t175;

    // 0x180c95f01: xor rsi, r11
    rsi = t176;

    // 0x180c95f0e: add rdi, rsi
    rdi = t177;

    // 0x180c95f1f: xor rdi, r11
    rdi = t178;

    // 0x180c95f22: sub rdx, rdi
    rdx = t179;

    // 0x180c95f2f: add rsi, rdx
    rsi = t180;

    // 0x180c95f32: imul rsi, rax
    rsi = t181;

    // 0x180c95f36: add rdi, rcx
    rdi = t182;

    // 0x180c95f39: add rdi, rsi
    rdi = t183;

    // 0x180c95f4d: mov rsi, r9
    rsi = v6348;

    // 0x180c95f50: mov r8, r9
    r8 = v6348;

    // 0x180c95f53: xor r8, rdx
    r8 = t184;

    // 0x180c95f56: imul r8, rdx
    r8 = t185;

    // 0x180c95f5a: mov rcx, r8
    rcx = v6533;

    // 0x180c95f5d: shr rcx, 0x3c
    rcx = t186;

    // 0x180c95f61: mov rdi, r8
    rdi = v6533;

    // 0x180c95f64: shr rdi, 0x20
    rdi = t187;

    // 0x180c95f68: shr rdi, cl
    rdi = t188;

    // 0x180c95f75: mov r10, rsi
    r10 = v6522;

    // 0x180c95f78: mov rbx, rsi
    rbx = v6522;

    // 0x180c95f7b: xor r10, r9
    r10 = t189;

    // 0x180c95f7e: imul r10, r9
    r10 = t190;

    // 0x180c95f82: mov rcx, r10
    rcx = v6575;

    // 0x180c95f85: shr rcx, 0x3c
    rcx = t191;

    // 0x180c95f89: mov rsi, r10
    rsi = v6575;

    // 0x180c95f8c: shr rsi, 0x20
    rsi = t192;

    // 0x180c95f90: shr rsi, cl
    rsi = t193;

    // 0x180c95f93: xor rdi, r8
    rdi = t194;

    // 0x180c95f96: imul rdi, rdx
    rdi = t195;

    // 0x180c95f9a: xor rsi, r10
    rsi = t196;

    // 0x180c95f9d: imul rsi, r9
    rsi = t197;

    // 0x180c95fa1: xor rdi, rsi
    rdi = t198;

    // 0x180c95fae: add rdx, rdi
    rdx = t199;

    // 0x180c95fbb: mov r8, rbx
    r8 = v6566;

    // 0x180c95fbe: xor r8, rdi
    r8 = t200;

    // 0x180c95fc1: imul r8, rdi
    r8 = t201;

    // 0x180c95fc5: mov rcx, r8
    rcx = v6654;

    // 0x180c95fc8: shr rcx, 0x3c
    rcx = t202;

    // 0x180c95fcc: mov r9, r8
    r9 = v6654;

    // 0x180c95fcf: shr r9, 0x20
    r9 = t203;

    // 0x180c95fd3: shr r9, cl
    r9 = t204;

    // 0x180c95fd6: xor r9, r8
    r9 = t205;

    // 0x180c95fd9: imul r9, rdi
    r9 = t206;

    // 0x180c95fdd: xor r9, rsi
    r9 = t207;

    // 0x180c95fea: xor r8, r9
    r8 = t208;

    // 0x180c95ff7: mov r9, rbx
    r9 = v6566;

    // 0x180c95ffe: xor r9, rdi
    r9 = t209;

    // 0x180c96001: imul r9, rdi
    r9 = t210;

    // 0x180c96005: mov rcx, r9
    rcx = v6732;

    // 0x180c96008: shr rcx, 0x3c
    rcx = t211;

    // 0x180c9600c: mov r10, r9
    r10 = v6732;

    // 0x180c9600f: shr r10, 0x20
    r10 = t212;

    // 0x180c96013: shr r10, cl
    r10 = t213;

    // 0x180c96016: xor r10, r9
    r10 = t214;

    // 0x180c96019: imul r10, rdi
    r10 = t215;

    // 0x180c9601d: xor r10, rsi
    r10 = t216;

    // 0x180c9602a: xor rcx, r10
    rcx = t217;

    // 0x180c9602f: or rcx, r8
    rcx = t218;

    // 0x180c96032: sete dil
    rdi = t219;

    // 0x180c96040: mov r9, rbx
    r9 = v6566;

    // 0x180c96043: xor r9, r8
    r9 = t220;

    // 0x180c96046: imul r9, r8
    r9 = t221;

    // 0x180c9604a: mov rcx, r9
    rcx = v6815;

    // 0x180c9604d: shr rcx, 0x3c
    rcx = t222;

    // 0x180c96051: mov r10, r9
    r10 = v6815;

    // 0x180c96054: shr r10, 0x20
    r10 = t223;

    // 0x180c96058: shr r10, cl
    r10 = t224;

    // 0x180c9605b: xor r10, r9
    r10 = t225;

    // 0x180c9605e: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v5081;

    // 0x180c96066: imul r10, r8
    r10 = t226;

    // 0x180c9606a: xor r10, rsi
    r10 = t227;

    // 0x180c9607f: sete cl
    rcx = t228;

    // 0x180c96082: and ecx, edi
    rcx = t229;

    // 0x180c96084: mov r15, rcx
    r15 = v6879;

    // 0x180c96095: mov r8, rbx
    r8 = v6851;

    // 0x180c96098: xor r8, rdi
    r8 = t230;

    // 0x180c9609b: imul r8, rdi
    r8 = t231;

    // 0x180c9609f: mov rcx, r8
    rcx = v6910;

    // 0x180c960a2: shr rcx, 0x3c
    rcx = t232;

    // 0x180c960a6: mov rsi, r8
    rsi = v6910;

    // 0x180c960a9: shr rsi, 0x20
    rsi = t233;

    // 0x180c960ad: shr rsi, cl
    rsi = t234;

    // 0x180c960b0: xor rsi, r8
    rsi = t235;

    // 0x180c960bd: mov r10, rbx
    r10 = v6851;

    // 0x180c960c0: xor r10, r9
    r10 = t236;

    // 0x180c960c3: imul r10, r9
    r10 = t237;

    // 0x180c960c7: mov rcx, r10
    rcx = v6957;

    // 0x180c960ca: shr rcx, 0x3c
    rcx = t238;

    // 0x180c960ce: mov r8, r10
    r8 = v6957;

    // 0x180c960d1: shr r8, 0x20
    r8 = t239;

    // 0x180c960d5: shr r8, cl
    r8 = t240;

    // 0x180c960d8: imul rsi, rdi
    rsi = t241;

    // 0x180c960dc: xor r8, r10
    r8 = t242;

    // 0x180c960df: imul r8, r9
    r8 = t243;

    // 0x180c960e3: xor r8, rsi
    r8 = t244;

    // 0x180c960f0: mov r9, rbx
    r9 = v6851;

    // 0x180c960f3: mov r14, rbx
    r14 = v6851;

    // 0x180c960f6: xor r9, rdi
    r9 = t245;

    // 0x180c960f9: imul r9, rdi
    r9 = t246;

    // 0x180c960fd: mov rcx, r9
    rcx = v7021;

    // 0x180c96100: shr rcx, 0x3c
    rcx = t247;

    // 0x180c96104: mov r10, r9
    r10 = v7021;

    // 0x180c96107: shr r10, 0x20
    r10 = t248;

    // 0x180c9610b: shr r10, cl
    r10 = t249;

    // 0x180c96118: xor rcx, r8
    rcx = t250;

    // 0x180c9611b: xor r10, r9
    r10 = t251;

    // 0x180c9611e: imul r10, rdi
    r10 = t252;

    // 0x180c96122: xor r10, rsi
    r10 = t253;

    // 0x180c9612f: xor r8, r10
    r8 = t254;

    // 0x180c96132: imul rdx, r15
    rdx = t255;

    // 0x180c96136: mov r9d, r11d
    r9 = t256;

    // 0x180c96139: and r9d, eax
    r9 = t257;

    // 0x180c9614a: sub rdi, rdx
    rdi = t258;

    // 0x180c9614d: imul rdi, r9
    rdi = t259;

    // 0x180c96151: or r8, rcx
    r8 = t260;

    // 0x180c96154: sete bl
    rbx = t261;

    // 0x180c96161: mov r9, r14
    r9 = v7012;

    // 0x180c96168: xor r9, r8
    r9 = t262;

    // 0x180c9616b: imul r9, r8
    r9 = t263;

    // 0x180c9616f: mov rcx, r9
    rcx = v7157;

    // 0x180c96172: shr rcx, 0x3c
    rcx = t264;

    // 0x180c96176: mov r10, r9
    r10 = v7157;

    // 0x180c96179: shr r10, 0x20
    r10 = t265;

    // 0x180c9617d: shr r10, cl
    r10 = t266;

    // 0x180c96180: xor r10, r9
    r10 = t267;

    // 0x180c96183: imul r10, r8
    r10 = t268;

    // 0x180c96187: and al, bl
    rax = t269;

    // 0x180c96189: xor r10, rsi
    r10 = t270;

    // 0x180c9619e: sete cl
    rcx = t271;

    // 0x180c961a1: movzx eax, al
    rax = t272;

    // 0x180c961a4: and ecx, eax
    rcx = t273;

    // 0x180c961a6: mov r9, rcx
    r9 = v7230;

    // 0x180c961b7: mov r8, r14
    r8 = v7012;

    // 0x180c961ba: xor r8, rax
    r8 = t274;

    // 0x180c961bd: imul r8, rax
    r8 = t275;

    // 0x180c961c1: mov rcx, r8
    rcx = v7261;

    // 0x180c961c4: shr rcx, 0x3c
    rcx = t276;

    // 0x180c961c8: mov r10, r8
    r10 = v7261;

    // 0x180c961cb: shr r10, 0x20
    r10 = t277;

    // 0x180c961cf: shr r10, cl
    r10 = t278;

    // 0x180c961d2: xor r10, r8
    r10 = t279;

    // 0x180c961d5: imul r10, rax
    r10 = t280;

    // 0x180c961d9: xor r10, rsi
    r10 = t281;

    // 0x180c961e0: add rdi, rdx
    rdi = t282;

    // 0x180c961e3: mov rax, r10
    rax = v7301;

    // 0x180c961e6: sub rax, rdi
    rax = t283;

    // 0x180c961f3: add rcx, rax
    rcx = t284;

    // 0x180c961f6: imul rcx, r9
    rcx = t285;

    // 0x180c961fa: mov rdx, rcx
    rdx = v7347;

    // 0x180c9620c: seta al
    rax = t286;

    // 0x180c9620f: add rdx, rdi
    rdx = t287;

    // 0x180c96212: mov rbx, rdx
    rbx = v7372;

    // 0x180c96215: mov r14, qword ptr [r12 + 0x170]
    r14 = v4963;

    // 0x180c96227: mov rdi, r14
    rdi = v7382;

    // 0x180c9622a: xor rdi, rsi
    rdi = t288;

    // 0x180c9622d: imul rdi, rsi
    rdi = t289;

    // 0x180c96231: mov rcx, rdi
    rcx = v7395;

    // 0x180c96234: shr rcx, 0x3c
    rcx = t290;

    // 0x180c96238: mov rdx, rdi
    rdx = v7395;

    // 0x180c9623b: shr rdx, 0x20
    rdx = t291;

    // 0x180c9623f: shr rdx, cl
    rdx = t292;

    // 0x180c9624c: mov r9, r14
    r9 = v7382;

    // 0x180c9624f: xor r9, r8
    r9 = t293;

    // 0x180c96252: imul r9, r8
    r9 = t294;

    // 0x180c96256: mov rcx, r9
    rcx = v7435;

    // 0x180c96259: shr rcx, 0x3c
    rcx = t295;

    // 0x180c9625d: mov r10, r9
    r10 = v7435;

    // 0x180c96260: shr r10, 0x20
    r10 = t296;

    // 0x180c96264: shr r10, cl
    r10 = t297;

    // 0x180c96267: xor rdx, rdi
    rdx = t298;

    // 0x180c9626a: imul rdx, rsi
    rdx = t299;

    // 0x180c9626e: xor r10, r9
    r10 = t300;

    // 0x180c96271: imul r10, r8
    r10 = t301;

    // 0x180c96275: xor r10, rdx
    r10 = t302;

    // 0x180c96282: xor rsi, r10
    rsi = t303;

    // 0x180c9628f: mov r8, r14
    r8 = v7382;

    // 0x180c96292: xor r8, rdi
    r8 = t304;

    // 0x180c96295: imul r8, rdi
    r8 = t305;

    // 0x180c96299: mov rcx, r8
    rcx = v7513;

    // 0x180c9629c: shr rcx, 0x3c
    rcx = t306;

    // 0x180c962a0: mov r9, r8
    r9 = v7513;

    // 0x180c962a3: shr r9, 0x20
    r9 = t307;

    // 0x180c962a7: shr r9, cl
    r9 = t308;

    // 0x180c962aa: xor r9, r8
    r9 = t309;

    // 0x180c962ad: imul r9, rdi
    r9 = t310;

    // 0x180c962b1: xor r9, rdx
    r9 = t311;

    // 0x180c962be: xor rcx, r9
    rcx = t312;

    // 0x180c962c1: mov edi, r11d
    rdi = t313;

    // 0x180c962c4: and edi, eax
    rdi = t314;

    // 0x180c962c6: movzx edi, dil
    rdi = t315;

    // 0x180c962d8: sub r8, rbx
    r8 = t316;

    // 0x180c962df: imul r8, rdi
    r8 = t317;

    // 0x180c962e3: mov r10, r8
    r10 = v7616;

    // 0x180c962e6: or rcx, rsi
    rcx = t318;

    // 0x180c962e9: sete sil
    rsi = t319;

    // 0x180c962f7: mov r8, r14
    r8 = v7382;

    // 0x180c962fa: xor r8, rdi
    r8 = t320;

    // 0x180c962fd: imul r8, rdi
    r8 = t321;

    // 0x180c96301: mov rcx, r8
    rcx = v7642;

    // 0x180c96304: shr rcx, 0x3c
    rcx = t322;

    // 0x180c96308: mov r9, r8
    r9 = v7642;

    // 0x180c9630b: shr r9, 0x20
    r9 = t323;

    // 0x180c9630f: shr r9, cl
    r9 = t324;

    // 0x180c96312: xor r9, r8
    r9 = t325;

    // 0x180c96315: imul r9, rdi
    r9 = t326;

    // 0x180c96319: and al, sil
    rax = t327;

    // 0x180c9631c: xor r9, rdx
    r9 = t328;

    // 0x180c96331: sete cl
    rcx = t329;

    // 0x180c96334: movzx eax, al
    rax = t330;

    // 0x180c96337: and ecx, eax
    rcx = t331;

    // 0x180c96339: mov r8, rcx
    r8 = v7715;

    // 0x180c9634a: mov rsi, r14
    rsi = v7382;

    // 0x180c9634d: xor rsi, rax
    rsi = t332;

    // 0x180c96350: imul rsi, rax
    rsi = t333;

    // 0x180c96354: mov rcx, rsi
    rcx = v7746;

    // 0x180c96357: shr rcx, 0x3c
    rcx = t334;

    // 0x180c9635b: mov rdi, rsi
    rdi = v7746;

    // 0x180c9635e: shr rdi, 0x20
    rdi = t335;

    // 0x180c96362: shr rdi, cl
    rdi = t336;

    // 0x180c96365: xor rdi, rsi
    rdi = t337;

    // 0x180c96368: imul rdi, rax
    rdi = t338;

    // 0x180c9636c: xor rdi, rdx
    rdi = t339;

    // 0x180c9636f: sub rdi, rbx
    rdi = t340;

    // 0x180c96372: sub rdi, r10
    rdi = t341;

    // 0x180c96375: mov rbx, r10
    rbx = v7620;

    // 0x180c96386: add r10, rdi
    r10 = t342;

    // 0x180c96389: imul r10, r8
    r10 = t343;

    // 0x180c9639e: seta r15b
    r15 = t344;

    // 0x180c963ac: mov rsi, r14
    rsi = v7382;

    // 0x180c963af: xor rsi, rax
    rsi = t345;

    // 0x180c963b2: imul rsi, rax
    rsi = t346;

    // 0x180c963b6: mov rcx, rsi
    rcx = v7870;

    // 0x180c963b9: shr rcx, 0x3c
    rcx = t347;

    // 0x180c963bd: mov rdx, rsi
    rdx = v7870;

    // 0x180c963c0: shr rdx, 0x20
    rdx = t348;

    // 0x180c963c4: shr rdx, cl
    rdx = t349;

    // 0x180c963cb: mov rcx, qword ptr [r12]
    rcx = v6266;

    // 0x180c963d3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v4930;

    // 0x180c963e5: mov r9, qword ptr [r12 + 0x80]
    r9 = v5017;

    // 0x180c963f7: mov rdi, qword ptr [rbp - 8]
    rdi = v6443;

    // 0x180c963ff: xor rdx, rsi
    rdx = t350;

    // 0x180c96402: imul rdx, rax
    rdx = t351;

    // 0x180c96410: mov rdi, r14
    rdi = v7382;

    // 0x180c96413: xor rdi, rax
    rdi = t352;

    // 0x180c96416: imul rdi, rax
    rdi = t353;

    // 0x180c9641a: mov rcx, rdi
    rcx = v7988;

    // 0x180c9641d: shr rcx, 0x3c
    rcx = t354;

    // 0x180c96421: mov rsi, rdi
    rsi = v7988;

    // 0x180c96424: shr rsi, 0x20
    rsi = t355;

    // 0x180c96428: shr rsi, cl
    rsi = t356;

    // 0x180c9642b: xor rsi, rdi
    rsi = t357;

    // 0x180c9642e: imul rsi, rax
    rsi = t358;

    // 0x180c96432: xor rsi, rdx
    rsi = t359;

    // 0x180c9643f: mov r13, r14
    r13 = v7382;

    // 0x180c96442: xor r13, rax
    r13 = t360;

    // 0x180c96445: imul r13, rax
    r13 = t361;

    // 0x180c96449: mov rcx, r13
    rcx = v8046;

    // 0x180c9644c: shr rcx, 0x3c
    rcx = t362;

    // 0x180c96450: mov rdi, r13
    rdi = v8046;

    // 0x180c96453: shr rdi, 0x20
    rdi = t363;

    // 0x180c96457: shr rdi, cl
    rdi = t364;

    // 0x180c96464: xor rcx, rsi
    rcx = t365;

    // 0x180c96467: xor rdi, r13
    rdi = t366;

    // 0x180c9646a: imul rdi, rax
    rdi = t367;

    // 0x180c9646e: xor rdi, rdx
    rdi = t368;

    // 0x180c9647b: xor rax, rdi
    rax = t369;

    // 0x180c9647e: mov r13d, r11d
    r13 = t370;

    // 0x180c96481: and r13b, r15b
    r13 = t371;

    // 0x180c96484: lea rsi, [rbx + r10]
    rsi = t372;

    // 0x180c96488: add rsi, qword ptr [rbp - 0x10]
    rsi = t373;

    // 0x180c96496: sub rdi, rsi
    rdi = t374;

    // 0x180c96499: movzx r8d, r13b
    r8 = t375;

    // 0x180c964a1: imul rdi, r8
    rdi = t376;

    // 0x180c964a5: or rax, rcx
    rax = t377;

    // 0x180c964a8: sete al
    rax = t378;

    // 0x180c964b5: mov rbx, r14
    rbx = v7382;

    // 0x180c964b8: xor rbx, r13
    rbx = t379;

    // 0x180c964bb: imul rbx, r13
    rbx = t380;

    // 0x180c964bf: mov rcx, rbx
    rcx = v8180;

    // 0x180c964c2: shr rcx, 0x3c
    rcx = t381;

    // 0x180c964c6: mov r11, rbx
    r11 = v8180;

    // 0x180c964c9: shr r11, 0x20
    r11 = t382;

    // 0x180c964cd: shr r11, cl
    r11 = t383;

    // 0x180c964da: mov r8, qword ptr [rbp - 0x88]
    r8 = v6501;

    // 0x180c964e1: mov r12, qword ptr [rbp - 0x28]
    r12 = v7012;

    // 0x180c964e9: xor r11, rbx
    r11 = t384;

    // 0x180c964ec: imul r11, r13
    r11 = t385;

    // 0x180c964f0: and al, r15b
    rax = t386;

    // 0x180c964f3: xor r11, rdx
    r11 = t387;

    // 0x180c96506: sete r8b
    r8 = t388;

    // 0x180c9650a: movzx eax, al
    rax = t389;

    // 0x180c9650d: and r8d, eax
    r8 = t390;

    // 0x180c9651a: mov rbx, r14
    rbx = v7382;

    // 0x180c9651d: xor rbx, r11
    rbx = t391;

    // 0x180c96520: imul rbx, r11
    rbx = t392;

    // 0x180c96524: mov rcx, rbx
    rcx = v8289;

    // 0x180c96527: shr rcx, 0x3c
    rcx = t393;

    // 0x180c9652b: mov rax, rbx
    rax = v8289;

    // 0x180c9652e: shr rax, 0x20
    rax = t394;

    // 0x180c96532: shr rax, cl
    rax = t395;

    // 0x180c96535: xor rax, rbx
    rax = t396;

    // 0x180c96538: imul rax, r11
    rax = t397;

    // 0x180c9653c: xor rax, rdx
    rax = t398;

    // 0x180c9653f: mov rcx, rax
    rcx = v8329;

    // 0x180c96542: sub rcx, qword ptr [rbp - 0x10]
    rcx = t399;

    // 0x180c96546: sub rcx, qword ptr [rbp - 0x30]
    rcx = t400;

    // 0x180c9654a: sub rcx, r10
    rcx = t401;

    // 0x180c9654d: sub rcx, rdi
    rcx = t402;

    // 0x180c9655a: add rdx, rcx
    rdx = t403;

    // 0x180c9655d: add rsi, qword ptr [rbp - 0x20]
    rsi = t404;

    // 0x180c96561: add rsi, rdi
    rsi = t405;

    // 0x180c9656e: add rcx, rsi
    rcx = t406;

    // 0x180c96571: imul rdx, r8
    rdx = t407;

    // 0x180c96575: add rcx, rdx
    rcx = t408;

    // 0x180c96578: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7582;

    // 0x180c9657c: mov r15, qword ptr [rbp - 8]
    r15 = v8143;

    // 0x180c96580: or rdx, r15
    rdx = t409;

    // 0x180c96583: or rdx, qword ptr [rbp - 0x70]
    rdx = t410;

    // 0x180c96587: mov r12, qword ptr [rbp - 0x38]
    r12 = v6243;

    // 0x180c9658f: mov r10, qword ptr [rbp - 0x40]
    r10 = v7923;

    // 0x180c96593: mov rsi, r10
    rsi = v8449;

    // 0x180c96596: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6566;

    // 0x180c9659a: sub rsi, rdi
    rsi = t411;

    // 0x180c9659d: mov r11, qword ptr [rbp - 0x68]
    r11 = v7094;

    // 0x180c965a1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7230;

    // 0x180c965a5: or r11, rbx
    r11 = t412;

    // 0x180c965a8: mov r13, qword ptr [rbp - 0x50]
    r13 = v7715;

    // 0x180c965ac: or rdx, r13
    rdx = t413;

    // 0x180c965af: or rdx, r11
    rdx = t414;

    // 0x180c965b2: or rdx, r8
    rdx = t415;

    // 0x180c965b5: imul rsi, rdx
    rsi = t416;

    // 0x180c965b9: add rsi, rdi
    rsi = t417;

    // 0x180c965c1: mov rsi, rdi
    rsi = v8453;

    // 0x180c965c4: sub r14, rdi
    r14 = t418;

    // 0x180c965c7: imul r14, rdx
    r14 = t419;

    // 0x180c965cb: add r14, rdi
    r14 = t420;

    // 0x180c965ce: sub rsi, r9
    rsi = t421;

    // 0x180c965d1: imul rsi, rdx
    rsi = t422;

    // 0x180c965d5: add rsi, r9
    rsi = t423;

    // 0x180c965dd: mov esi, r10d
    rsi = t424;

    // 0x180c965e0: sub r9, rsi
    r9 = t425;

    // 0x180c965e3: imul r9, rdx
    r9 = t426;

    // 0x180c965e7: add r9, rsi
    r9 = t427;

    // 0x180c965fc: mov r9, qword ptr [rbp - 0x48]
    r9 = v6352;

    // 0x180c96600: xor rsi, r9
    rsi = t428;

    // 0x180c96603: mov r10, qword ptr [rbp - 0x28]
    r10 = v7012;

    // 0x180c96607: sub r10, rsi
    r10 = t429;

    // 0x180c96614: add rdi, r10
    rdi = t430;

    // 0x180c96617: imul rdi, rdx
    rdi = t431;

    // 0x180c96625: add rdx, rsi
    rdx = t432;

    // 0x180c96628: add rdx, rdi
    rdx = t433;

    // 0x180c96645: xor rdx, r9
    rdx = t434;

    // 0x180c96652: xor rdi, r9
    rdi = t435;

    // 0x180c96655: sub rdi, rdx
    rdi = t436;

    // 0x180c96662: add rsi, rdi
    rsi = t437;

    // 0x180c9666f: add rdi, qword ptr [rbp - 0x78]
    rdi = t438;

    // 0x180c96673: imul rdi, rbx
    rdi = t439;

    // 0x180c9667d: sub r9, rdi
    r9 = t440;

    // 0x180c96680: imul r9, r15
    r9 = t441;

    // 0x180c96684: sub rax, rdi
    rax = t442;

    // 0x180c96687: sub rax, r9
    rax = t443;

    // 0x180c96694: add r10, rax
    r10 = t444;

    // 0x180c96697: imul r10, r8
    r10 = t445;

    // 0x180c9669b: or r8, r15
    r8 = t446;

    // 0x180c966a8: add rax, rdx
    rax = t447;

    // 0x180c966ab: imul rsi, r8
    rsi = t448;

    // 0x180c966af: add rax, rsi
    rax = t449;

    // 0x180c966ba: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7936;

    // 0x180c966be: mov rax, qword ptr [rbp - 0x20]
    rax = v7910;

    // 0x180c966c2: add rax, rbx
    rax = t450;

    // 0x180c966c5: add rax, rdi
    rax = t451;

    // 0x180c966c8: add rax, r9
    rax = t452;

    // 0x180c966cb: mov rdx, rax
    rdx = v8836;

    // 0x180c966d8: add rax, rdx
    rax = t453;

    // 0x180c966db: add rax, r10
    rax = t454;

    // 0x180c966e6: mov rdi, r13
    rdi = v8474;

    // 0x180c966e9: or rdi, qword ptr [rbp - 0x18]
    rdi = t455;

    // 0x180c966f7: imul rax, r11
    rax = t456;

    // 0x180c9670c: imul rsi, r11
    rsi = t457;

    // 0x180c9671a: add rdx, rsi
    rdx = t458;

    // 0x180c9671d: imul rdx, rdi
    rdx = t459;

    // 0x180c96721: sub rsi, rdx
    rsi = t460;

    // 0x180c96724: mov rdi, rsi
    rdi = v8918;

    // 0x180c96731: add rsi, rdi
    rsi = t461;

    // 0x180c96734: imul rsi, r8
    rsi = t462;

    // 0x180c96738: add rax, rbx
    rax = t463;

    // 0x180c9673b: add rax, rdx
    rax = t464;

    // 0x180c9673e: add rax, rsi
    rax = t465;

    // 0x180c9674b: add rdx, rax
    rdx = t466;

    // 0x180c9674e: add rdx, rcx
    rdx = t467;

    // 0x180c96758: pop rbp
    rbp = v5421;

    // 0x1803f9494: mov rsp, r12
    rsp = v8436;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8501;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8554;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8588;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8652;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8534;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f94a4: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t475;
    *(uint8_t*)0x7fff001fee7e = t476;
    *(uint8_t*)0x7fff001fee7d = t477;
    *(uint8_t*)0x7fff001fee7c = t478;
    *(uint8_t*)0x7fff001fee7b = t479;
    *(uint8_t*)0x7fff001fee7a = t480;
    *(uint8_t*)0x7fff001fee79 = t481;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t489;
    *(uint8_t*)0x7fff001feebe = t490;
    *(uint8_t*)0x7fff001feebd = t491;
    *(uint8_t*)0x7fff001feebc = t492;
    *(uint8_t*)0x7fff001feebb = t493;
    *(uint8_t*)0x7fff001feeba = t494;
    *(uint8_t*)0x7fff001feeb9 = t495;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t496;
    *(uint8_t*)0x7fff001feec6 = t497;
    *(uint8_t*)0x7fff001feec5 = t498;
    *(uint8_t*)0x7fff001feec4 = t499;
    *(uint8_t*)0x7fff001feec3 = t500;
    *(uint8_t*)0x7fff001feec2 = t501;
    *(uint8_t*)0x7fff001feec1 = t502;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t503;
    *(uint8_t*)0x7fff001feee6 = t504;
    *(uint8_t*)0x7fff001feee5 = t505;
    *(uint8_t*)0x7fff001feee4 = t506;
    *(uint8_t*)0x7fff001feee3 = t507;
    *(uint8_t*)0x7fff001feee2 = t508;
    *(uint8_t*)0x7fff001feee1 = t509;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t510;
    *(uint8_t*)0x7fff001feefe = t511;
    *(uint8_t*)0x7fff001feefd = t512;
    *(uint8_t*)0x7fff001feefc = t513;
    *(uint8_t*)0x7fff001feefb = t514;
    *(uint8_t*)0x7fff001feefa = t515;
    *(uint8_t*)0x7fff001feef9 = t516;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t517;
    *(uint8_t*)0x7fff001fef0e = t518;
    *(uint8_t*)0x7fff001fef0d = t519;
    *(uint8_t*)0x7fff001fef0c = t520;
    *(uint8_t*)0x7fff001fef0b = t521;
    *(uint8_t*)0x7fff001fef0a = t522;
    *(uint8_t*)0x7fff001fef09 = t523;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t524;
    *(uint8_t*)0x7fff001fef36 = t525;
    *(uint8_t*)0x7fff001fef35 = t526;
    *(uint8_t*)0x7fff001fef34 = t527;
    *(uint8_t*)0x7fff001fef33 = t528;
    *(uint8_t*)0x7fff001fef32 = t529;
    *(uint8_t*)0x7fff001fef31 = t530;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t538;
    *(uint8_t*)0x7fff001fef7e = t539;
    *(uint8_t*)0x7fff001fef7d = t540;
    *(uint8_t*)0x7fff001fef7c = t541;
    *(uint8_t*)0x7fff001fef7b = t542;
    *(uint8_t*)0x7fff001fef7a = t543;
    *(uint8_t*)0x7fff001fef79 = t544;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t545;
    *(uint8_t*)0x7fff001fefbe = t546;
    *(uint8_t*)0x7fff001fefbd = t547;
    *(uint8_t*)0x7fff001fefbc = t548;
    *(uint8_t*)0x7fff001fefbb = t549;
    *(uint8_t*)0x7fff001fefba = t550;
    *(uint8_t*)0x7fff001fefb9 = t551;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e58fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816cdee6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816cdef7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c95e91: push rbp
    *(uint8_t*)0x7fff001fee37 = t545;
    *(uint8_t*)0x7fff001fee36 = t546;
    *(uint8_t*)0x7fff001fee35 = t547;
    *(uint8_t*)0x7fff001fee34 = t548;
    *(uint8_t*)0x7fff001fee33 = t549;
    *(uint8_t*)0x7fff001fee32 = t550;
    *(uint8_t*)0x7fff001fee31 = t551;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c95eca: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x6b568b005b7c5128;

    // 0x180c95f11: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2887;

    // 0x180c95f3c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x3e;
    *(uint8_t*)0x7fff001fedae = 0xb7;
    *(uint8_t*)0x7fff001fedad = 0x95;
    *(uint8_t*)0x7fff001fedac = 0xda;
    *(uint8_t*)0x7fff001fedab = 0xc6;
    *(uint8_t*)0x7fff001fedaa = 0x93;
    *(uint8_t*)0x7fff001feda9 = 0xaa;
    *(uint64_t*)0x7fff001feda8 = v2945;

    // 0x180c95ffa: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t552;
    *(uint8_t*)0x7fff001fedb6 = t553;
    *(uint8_t*)0x7fff001fedb5 = t554;
    *(uint8_t*)0x7fff001fedb4 = t555;
    *(uint8_t*)0x7fff001fedb3 = t556;
    *(uint8_t*)0x7fff001fedb2 = t557;
    *(uint8_t*)0x7fff001fedb1 = t558;
    *(uint64_t*)0x7fff001fedb0 = v3010;

    // 0x180c96077: cmp r10, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x180c96082: and ecx, edi
    *(bytes<0>*)<sym> = t560;

    // 0x180c96087: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t561;
    *(uint8_t*)0x7fff001fedc6 = t562;
    *(uint8_t*)0x7fff001fedc5 = t563;
    *(uint8_t*)0x7fff001fedc4 = t564;
    *(uint8_t*)0x7fff001fedc3 = t565;
    *(uint8_t*)0x7fff001fedc2 = t566;
    *(uint8_t*)0x7fff001fedc1 = t567;
    *(uint64_t*)0x7fff001fedc0 = v3323;

    // 0x180c9613c: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3536;

    // 0x180c96164: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t568;
    *(uint8_t*)0x7fff001fee0e = t569;
    *(uint8_t*)0x7fff001fee0d = t570;
    *(uint8_t*)0x7fff001fee0c = t571;
    *(uint8_t*)0x7fff001fee0b = t572;
    *(uint8_t*)0x7fff001fee0a = t573;
    *(uint8_t*)0x7fff001fee09 = t574;
    *(uint64_t*)0x7fff001fee08 = v3456;

    // 0x180c96196: cmp r10, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x180c961a1: movzx eax, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x180c961a4: and ecx, eax
    *(bytes<0>*)<sym> = t578;

    // 0x180c961a9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t579;
    *(uint8_t*)0x7fff001fedd6 = t580;
    *(uint8_t*)0x7fff001fedd5 = t581;
    *(uint8_t*)0x7fff001fedd4 = t582;
    *(uint8_t*)0x7fff001fedd3 = t583;
    *(uint8_t*)0x7fff001fedd2 = t584;
    *(uint8_t*)0x7fff001fedd1 = t585;
    *(uint64_t*)0x7fff001fedd0 = v3672;

    // 0x180c961dc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v3743;

    // 0x180c96209: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4eb2e1380cc6c806;

    // 0x180c962ca: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4020;

    // 0x180c962db: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v3822;

    // 0x180c96329: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x14c4bff2aab1a8d0;

    // 0x180c9633c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4150;

    // 0x180c96378: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t600;
    *(uint8_t*)0x7fff001fee06 = t601;
    *(uint8_t*)0x7fff001fee05 = t602;
    *(uint8_t*)0x7fff001fee04 = t603;
    *(uint8_t*)0x7fff001fee03 = t604;
    *(uint8_t*)0x7fff001fee02 = t605;
    *(uint8_t*)0x7fff001fee01 = t606;
    *(uint64_t*)0x7fff001fee00 = v4058;

    // 0x180c96397: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x180c9639b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2f2bd545cff5a340;

    // 0x180c963c7: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x180c963cf: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4345;

    // 0x180c963d8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t607;
    *(uint8_t*)0x7fff001fedf6 = t608;
    *(uint8_t*)0x7fff001fedf5 = t609;
    *(uint8_t*)0x7fff001fedf4 = t610;
    *(uint8_t*)0x7fff001fedf3 = t611;
    *(uint8_t*)0x7fff001fedf2 = t612;
    *(uint8_t*)0x7fff001fedf1 = t613;
    *(uint64_t*)0x7fff001fedf0 = v4358;

    // 0x180c963e1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4371;

    // 0x180c963fb: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001feda7 = 0x91;
    *(uint8_t*)0x7fff001feda6 = 0xe1;
    *(uint8_t*)0x7fff001feda5 = 0x98;
    *(uint8_t*)0x7fff001feda4 = 0x33;
    *(uint64_t*)0x7fff001feda0 = v4388;

    // 0x180c9649d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4575;

    // 0x180c964e5: mov dword ptr [rcx + r8], r12d
    *(uint8_t*)0x7fff001feda3 = t614;
    *(uint8_t*)0x7fff001feda2 = t615;
    *(uint8_t*)0x7fff001feda1 = t616;
    *(uint32_t*)0x7fff001feda0 = t617;

    // 0x180c96503: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf04011e4a7e773ba;

    // 0x180c9658b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t618;
    *(uint8_t*)0x7fff001fee46 = t619;
    *(uint8_t*)0x7fff001fee45 = t620;
    *(uint8_t*)0x7fff001fee44 = t621;
    *(uint8_t*)0x7fff001fee43 = t622;
    *(uint8_t*)0x7fff001fee42 = t623;
    *(uint8_t*)0x7fff001fee41 = t624;
    *(uint64_t*)0x7fff001fee40 = v4839;

    // 0x180c965bc: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t625;
    *(uint8_t*)0x7fff001fee7e = t626;
    *(uint8_t*)0x7fff001fee7d = t627;
    *(uint8_t*)0x7fff001fee7c = t628;
    *(uint8_t*)0x7fff001fee7b = t629;
    *(uint8_t*)0x7fff001fee7a = t630;
    *(uint8_t*)0x7fff001fee79 = t631;
    *(uint64_t*)0x7fff001fee78 = v4930;

    // 0x180c965d8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t632;
    *(uint8_t*)0x7fff001feebe = t633;
    *(uint8_t*)0x7fff001feebd = t634;
    *(uint8_t*)0x7fff001feebc = t635;
    *(uint8_t*)0x7fff001feebb = t636;
    *(uint8_t*)0x7fff001feeba = t637;
    *(uint8_t*)0x7fff001feeb9 = t638;
    *(uint64_t*)0x7fff001feeb8 = v4983;

    // 0x180c965dd: mov esi, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x180c965ea: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t640;
    *(uint8_t*)0x7fff001feec6 = t641;
    *(uint8_t*)0x7fff001feec5 = t642;
    *(uint8_t*)0x7fff001feec4 = t643;
    *(uint8_t*)0x7fff001feec3 = t644;
    *(uint8_t*)0x7fff001feec2 = t645;
    *(uint8_t*)0x7fff001feec1 = t646;
    *(uint64_t*)0x7fff001feec0 = v5017;

    // 0x180c9662b: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t647;
    *(uint8_t*)0x7fff001fef0e = t648;
    *(uint8_t*)0x7fff001fef0d = t649;
    *(uint8_t*)0x7fff001fef0c = t650;
    *(uint8_t*)0x7fff001fef0b = t651;
    *(uint8_t*)0x7fff001fef0a = t652;
    *(uint8_t*)0x7fff001fef09 = t653;
    *(uint64_t*)0x7fff001fef08 = v5081;

    // 0x180c96633: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t654;
    *(uint8_t*)0x7fff001fefb6 = t655;
    *(uint8_t*)0x7fff001fefb5 = t656;
    *(uint8_t*)0x7fff001fefb4 = t657;
    *(uint8_t*)0x7fff001fefb3 = t658;
    *(uint8_t*)0x7fff001fefb2 = t659;
    *(uint8_t*)0x7fff001fefb1 = t660;
    *(uint64_t*)0x7fff001fefb0 = v4963;

    // 0x180c966b2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5226;

    // 0x180c966de: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v5285;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5425;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5101;
    *(uint8_t*)0x7fff001fefee = v5102;
    *(uint8_t*)0x7fff001fefed = v5103;
    *(uint8_t*)0x7fff001fefec = v5104;
    *(uint8_t*)0x7fff001fefeb = v5105;
    *(uint8_t*)0x7fff001fefea = v5106;
    *(uint8_t*)0x7fff001fefe9 = v5107;
    *(uint128_t*)0x7fff001fefe8 = v5511;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5632;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t670;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5663;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t671;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v5754;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5090;
    *(uint8_t*)0x7fff001fef46 = v5091;
    *(uint8_t*)0x7fff001fef45 = v5092;
    *(uint8_t*)0x7fff001fef44 = v5093;
    *(uint8_t*)0x7fff001fef43 = v5094;
    *(uint8_t*)0x7fff001fef42 = v5095;
    *(uint8_t*)0x7fff001fef41 = v5096;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v5845;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v5876;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t674;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v5907;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t675;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5026;
    *(uint8_t*)0x7fff001feefe = v5027;
    *(uint8_t*)0x7fff001feefd = v5028;
    *(uint8_t*)0x7fff001feefc = v5029;
    *(uint8_t*)0x7fff001feefb = v5030;
    *(uint8_t*)0x7fff001feefa = v5031;
    *(uint8_t*)0x7fff001feef9 = v5032;
    *(uint128_t*)0x7fff001feef8 = v5968;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t676;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v4992;
    *(uint8_t*)0x7fff001feef6 = v4993;
    *(uint8_t*)0x7fff001feef5 = v4994;
    *(uint8_t*)0x7fff001feef4 = v4995;
    *(uint8_t*)0x7fff001feef3 = v4996;
    *(uint8_t*)0x7fff001feef2 = v4997;
    *(uint8_t*)0x7fff001feef1 = v4998;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v5999;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t677;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v4939;
    *(uint8_t*)0x7fff001feeb6 = v4940;
    *(uint8_t*)0x7fff001feeb5 = v4941;
    *(uint8_t*)0x7fff001feeb4 = v4942;
    *(uint8_t*)0x7fff001feeb3 = v4943;
    *(uint8_t*)0x7fff001feeb2 = v4944;
    *(uint8_t*)0x7fff001feeb1 = v4945;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6120;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t678;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v4868;
    *(uint8_t*)0x7fff001fee7e = v4869;
    *(uint8_t*)0x7fff001fee7d = v4870;
    *(uint8_t*)0x7fff001fee7c = v4871;
    *(uint8_t*)0x7fff001fee7b = v4872;
    *(uint8_t*)0x7fff001fee7a = v4873;
    *(uint8_t*)0x7fff001fee79 = v4874;
    *(uint128_t*)0x7fff001fee78 = v6211;

    // 0x1817404c2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t679;
    *(uint8_t*)0x7fff001fee7e = t680;
    *(uint8_t*)0x7fff001fee7d = t681;
    *(uint8_t*)0x7fff001fee7c = t682;
    *(uint8_t*)0x7fff001fee7b = t683;
    *(uint8_t*)0x7fff001fee7a = t684;
    *(uint8_t*)0x7fff001fee79 = t685;
    *(uint64_t*)0x7fff001fee78 = v6266;

    // 0x1817404d3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t686;
    *(uint8_t*)0x7fff001ff016 = t687;
    *(uint8_t*)0x7fff001ff015 = t688;
    *(uint8_t*)0x7fff001ff014 = t689;
    *(uint8_t*)0x7fff001ff013 = t690;
    *(uint8_t*)0x7fff001ff012 = t691;
    *(uint8_t*)0x7fff001ff011 = t692;
    *(uint64_t*)0x7fff001ff010 = v6287;

    // 0x180c95e91: push rbp
    *(uint8_t*)0x7fff001fee67 = t693;
    *(uint8_t*)0x7fff001fee66 = t694;
    *(uint8_t*)0x7fff001fee65 = t695;
    *(uint8_t*)0x7fff001fee64 = t696;
    *(uint8_t*)0x7fff001fee63 = t697;
    *(uint8_t*)0x7fff001fee62 = t698;
    *(uint8_t*)0x7fff001fee61 = t699;
    *(uint64_t*)0x7fff001fee60 = v5421;

    // 0x180c95eca: cmp r11, rdx
    *(bytes<0>*)<sym> = t700;

    // 0x180c95f11: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee5f = t701;
    *(uint8_t*)0x7fff001fee5e = t702;
    *(uint8_t*)0x7fff001fee5d = t703;
    *(uint8_t*)0x7fff001fee5c = t704;
    *(uint8_t*)0x7fff001fee5b = t705;
    *(uint8_t*)0x7fff001fee5a = t706;
    *(uint8_t*)0x7fff001fee59 = t707;
    *(uint64_t*)0x7fff001fee58 = v6443;

    // 0x180c95f3c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001feddf = t708;
    *(uint8_t*)0x7fff001fedde = t709;
    *(uint8_t*)0x7fff001feddd = t710;
    *(uint8_t*)0x7fff001feddc = t711;
    *(uint8_t*)0x7fff001feddb = t712;
    *(uint8_t*)0x7fff001fedda = t713;
    *(uint8_t*)0x7fff001fedd9 = t714;
    *(uint64_t*)0x7fff001fedd8 = v6501;

    // 0x180c95ffa: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fede7 = t715;
    *(uint8_t*)0x7fff001fede6 = t716;
    *(uint8_t*)0x7fff001fede5 = t717;
    *(uint8_t*)0x7fff001fede4 = t718;
    *(uint8_t*)0x7fff001fede3 = t719;
    *(uint8_t*)0x7fff001fede2 = t720;
    *(uint8_t*)0x7fff001fede1 = t721;
    *(uint64_t*)0x7fff001fede0 = v6566;

    // 0x180c96077: cmp r10, rcx
    *(bytes<0>*)<sym> = t722;

    // 0x180c96082: and ecx, edi
    *(bytes<0>*)<sym> = t723;

    // 0x180c96087: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedf7 = t724;
    *(uint8_t*)0x7fff001fedf6 = t725;
    *(uint8_t*)0x7fff001fedf5 = t726;
    *(uint8_t*)0x7fff001fedf4 = t727;
    *(uint8_t*)0x7fff001fedf3 = t728;
    *(uint8_t*)0x7fff001fedf2 = t729;
    *(uint8_t*)0x7fff001fedf1 = t730;
    *(uint64_t*)0x7fff001fedf0 = v6879;

    // 0x180c96136: mov r9d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180c96139: and r9d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x180c9613c: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedff = t733;
    *(uint8_t*)0x7fff001fedfe = t734;
    *(uint8_t*)0x7fff001fedfd = t735;
    *(uint8_t*)0x7fff001fedfc = t736;
    *(uint8_t*)0x7fff001fedfb = t737;
    *(uint8_t*)0x7fff001fedfa = t738;
    *(uint8_t*)0x7fff001fedf9 = t739;
    *(uint64_t*)0x7fff001fedf8 = v7094;

    // 0x180c96164: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee3f = t740;
    *(uint8_t*)0x7fff001fee3e = t741;
    *(uint8_t*)0x7fff001fee3d = t742;
    *(uint8_t*)0x7fff001fee3c = t743;
    *(uint8_t*)0x7fff001fee3b = t744;
    *(uint8_t*)0x7fff001fee3a = t745;
    *(uint8_t*)0x7fff001fee39 = t746;
    *(uint64_t*)0x7fff001fee38 = v7012;

    // 0x180c96196: cmp r10, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x180c961a1: movzx eax, al
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x180c961a4: and ecx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x180c961a9: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t751;
    *(uint8_t*)0x7fff001fee06 = t752;
    *(uint8_t*)0x7fff001fee05 = t753;
    *(uint8_t*)0x7fff001fee04 = t754;
    *(uint8_t*)0x7fff001fee03 = t755;
    *(uint8_t*)0x7fff001fee02 = t756;
    *(uint8_t*)0x7fff001fee01 = t757;
    *(uint64_t*)0x7fff001fee00 = v7230;

    // 0x180c961dc: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedef = t758;
    *(uint8_t*)0x7fff001fedee = t759;
    *(uint8_t*)0x7fff001feded = t760;
    *(uint8_t*)0x7fff001fedec = t761;
    *(uint8_t*)0x7fff001fedeb = t762;
    *(uint8_t*)0x7fff001fedea = t763;
    *(uint8_t*)0x7fff001fede9 = t764;
    *(uint64_t*)0x7fff001fede8 = v7301;

    // 0x180c96209: cmp r11, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x180c962c1: mov edi, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180c962c4: and edi, eax
    *(bytes<0>*)<sym> = t766;

    // 0x180c962c6: movzx edi, dil
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x180c962ca: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee4f = t769;
    *(uint8_t*)0x7fff001fee4e = t770;
    *(uint8_t*)0x7fff001fee4d = t771;
    *(uint8_t*)0x7fff001fee4c = t772;
    *(uint8_t*)0x7fff001fee4b = t773;
    *(uint8_t*)0x7fff001fee4a = t774;
    *(uint8_t*)0x7fff001fee49 = t775;
    *(uint64_t*)0x7fff001fee48 = v7582;

    // 0x180c962db: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee57 = t776;
    *(uint8_t*)0x7fff001fee56 = t777;
    *(uint8_t*)0x7fff001fee55 = t778;
    *(uint8_t*)0x7fff001fee54 = t779;
    *(uint8_t*)0x7fff001fee53 = t780;
    *(uint8_t*)0x7fff001fee52 = t781;
    *(uint8_t*)0x7fff001fee51 = t782;
    *(uint64_t*)0x7fff001fee50 = v7380;

    // 0x180c96329: cmp r9, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x180c96334: movzx eax, al
    *(bytes<0>*)<sym> = t784;
    *(bytes<0>*)<sym> = t785;

    // 0x180c96337: and ecx, eax
    *(bytes<0>*)<sym> = t786;

    // 0x180c9633c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee17 = t787;
    *(uint8_t*)0x7fff001fee16 = t788;
    *(uint8_t*)0x7fff001fee15 = t789;
    *(uint8_t*)0x7fff001fee14 = t790;
    *(uint8_t*)0x7fff001fee13 = t791;
    *(uint8_t*)0x7fff001fee12 = t792;
    *(uint8_t*)0x7fff001fee11 = t793;
    *(uint64_t*)0x7fff001fee10 = v7715;

    // 0x180c96378: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee37 = t794;
    *(uint8_t*)0x7fff001fee36 = t795;
    *(uint8_t*)0x7fff001fee35 = t796;
    *(uint8_t*)0x7fff001fee34 = t797;
    *(uint8_t*)0x7fff001fee33 = t798;
    *(uint8_t*)0x7fff001fee32 = t799;
    *(uint8_t*)0x7fff001fee31 = t800;
    *(uint64_t*)0x7fff001fee30 = v7620;

    // 0x180c96397: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee1f = t801;
    *(uint8_t*)0x7fff001fee1e = t802;
    *(uint8_t*)0x7fff001fee1d = t803;
    *(uint8_t*)0x7fff001fee1c = t804;
    *(uint8_t*)0x7fff001fee1b = t805;
    *(uint8_t*)0x7fff001fee1a = t806;
    *(uint8_t*)0x7fff001fee19 = t807;
    *(uint64_t*)0x7fff001fee18 = v6352;

    // 0x180c9639b: cmp r11, rax
    *(bytes<0>*)<sym> = t808;

    // 0x180c963c7: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v6243;

    // 0x180c963cf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t809;
    *(uint8_t*)0x7fff001fee46 = t810;
    *(uint8_t*)0x7fff001fee45 = t811;
    *(uint8_t*)0x7fff001fee44 = t812;
    *(uint8_t*)0x7fff001fee43 = t813;
    *(uint8_t*)0x7fff001fee42 = t814;
    *(uint8_t*)0x7fff001fee41 = t815;
    *(uint64_t*)0x7fff001fee40 = v7910;

    // 0x180c963d8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = t816;
    *(uint8_t*)0x7fff001fee26 = t817;
    *(uint8_t*)0x7fff001fee25 = t818;
    *(uint8_t*)0x7fff001fee24 = t819;
    *(uint8_t*)0x7fff001fee23 = t820;
    *(uint8_t*)0x7fff001fee22 = t821;
    *(uint8_t*)0x7fff001fee21 = t822;
    *(uint64_t*)0x7fff001fee20 = v7923;

    // 0x180c963e1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v7936;

    // 0x180c963fb: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001fedd7 = t823;
    *(uint8_t*)0x7fff001fedd6 = t824;
    *(uint8_t*)0x7fff001fedd5 = t825;
    *(uint8_t*)0x7fff001fedd4 = t826;
    *(uint8_t*)0x7fff001fedd3 = t827;
    *(uint8_t*)0x7fff001fedd2 = t828;
    *(uint8_t*)0x7fff001fedd1 = t829;
    *(uint64_t*)0x7fff001fedd0 = v7953;

    // 0x180c9647e: mov r13d, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180c96499: movzx r8d, r13b
    *(bytes<0>*)<sym> = t830;
    *(bytes<0>*)<sym> = t831;

    // 0x180c9649d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee5f = t832;
    *(uint8_t*)0x7fff001fee5e = t833;
    *(uint8_t*)0x7fff001fee5d = t834;
    *(uint8_t*)0x7fff001fee5c = t835;
    *(uint8_t*)0x7fff001fee5b = t836;
    *(uint8_t*)0x7fff001fee5a = t837;
    *(uint8_t*)0x7fff001fee59 = t838;
    *(uint64_t*)0x7fff001fee58 = v8143;

    // 0x180c964e5: mov dword ptr [rcx + r8], r12d
    *(uint8_t*)0x7fff001fedd3 = t839;
    *(uint8_t*)0x7fff001fedd2 = t840;
    *(uint8_t*)0x7fff001fedd1 = t841;
    *(uint32_t*)0x7fff001fedd0 = t842;

    // 0x180c96503: cmp r11, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x180c9650a: movzx eax, al
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x180c9650d: and r8d, eax
    *(bytes<0>*)<sym> = t846;

    // 0x180c9658b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t847;
    *(uint8_t*)0x7fff001fee7e = t848;
    *(uint8_t*)0x7fff001fee7d = t849;
    *(uint8_t*)0x7fff001fee7c = t850;
    *(uint8_t*)0x7fff001fee7b = t851;
    *(uint8_t*)0x7fff001fee7a = t852;
    *(uint8_t*)0x7fff001fee79 = t853;
    *(uint64_t*)0x7fff001fee78 = v8410;

    // 0x180c965bc: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001feeb7 = t854;
    *(uint8_t*)0x7fff001feeb6 = t855;
    *(uint8_t*)0x7fff001feeb5 = t856;
    *(uint8_t*)0x7fff001feeb4 = t857;
    *(uint8_t*)0x7fff001feeb3 = t858;
    *(uint8_t*)0x7fff001feeb2 = t859;
    *(uint8_t*)0x7fff001feeb1 = t860;
    *(uint64_t*)0x7fff001feeb0 = v8501;

    // 0x180c965d8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feef7 = t861;
    *(uint8_t*)0x7fff001feef6 = t862;
    *(uint8_t*)0x7fff001feef5 = t863;
    *(uint8_t*)0x7fff001feef4 = t864;
    *(uint8_t*)0x7fff001feef3 = t865;
    *(uint8_t*)0x7fff001feef2 = t866;
    *(uint8_t*)0x7fff001feef1 = t867;
    *(uint64_t*)0x7fff001feef0 = v8554;

    // 0x180c965dd: mov esi, r10d
    *(bytes<0>*)<sym> = t868;

    // 0x180c965ea: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feeff = t869;
    *(uint8_t*)0x7fff001feefe = t870;
    *(uint8_t*)0x7fff001feefd = t871;
    *(uint8_t*)0x7fff001feefc = t872;
    *(uint8_t*)0x7fff001feefb = t873;
    *(uint8_t*)0x7fff001feefa = t874;
    *(uint8_t*)0x7fff001feef9 = t875;
    *(uint64_t*)0x7fff001feef8 = v8588;

    // 0x180c9662b: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef47 = t876;
    *(uint8_t*)0x7fff001fef46 = t877;
    *(uint8_t*)0x7fff001fef45 = t878;
    *(uint8_t*)0x7fff001fef44 = t879;
    *(uint8_t*)0x7fff001fef43 = t880;
    *(uint8_t*)0x7fff001fef42 = t881;
    *(uint8_t*)0x7fff001fef41 = t882;
    *(uint64_t*)0x7fff001fef40 = v8652;

    // 0x180c96633: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefef = t883;
    *(uint8_t*)0x7fff001fefee = t884;
    *(uint8_t*)0x7fff001fefed = t885;
    *(uint8_t*)0x7fff001fefec = t886;
    *(uint8_t*)0x7fff001fefeb = t887;
    *(uint8_t*)0x7fff001fefea = t888;
    *(uint8_t*)0x7fff001fefe9 = t889;
    *(uint64_t*)0x7fff001fefe8 = v8534;

    // 0x180c966b2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff017 = t890;
    *(uint8_t*)0x7fff001ff016 = t891;
    *(uint8_t*)0x7fff001ff015 = t892;
    *(uint8_t*)0x7fff001ff014 = t893;
    *(uint8_t*)0x7fff001ff013 = t894;
    *(uint8_t*)0x7fff001ff012 = t895;
    *(uint8_t*)0x7fff001ff011 = t896;
    *(uint64_t*)0x7fff001ff010 = v8797;

    // 0x180c966de: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t897;
    *(uint8_t*)0x7fff001ff01e = t898;
    *(uint8_t*)0x7fff001ff01d = t899;
    *(uint8_t*)0x7fff001ff01c = t900;
    *(uint8_t*)0x7fff001ff01b = t901;
    *(uint8_t*)0x7fff001ff01a = t902;
    *(uint8_t*)0x7fff001ff019 = t903;
    *(uint64_t*)0x7fff001ff018 = v8856;

    // 0x1803f9497: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3f;
    *(uint8_t*)0x7fff001fee71 = 0x94;
    *(uint64_t*)0x7fff001fee70 = 0x1803f949c;
```
