# Devirtualized pseudocode — chain bdll_180398662

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180398662` |
| seed | `0x8b929f74221a5a84` |
| insns_emulated | `3588` |
| expected_insns | `1141` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6818ef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1098 |
| raw mem_writes | 6249 |
| stmts after lifting | 2803 |
| constant-only writes before fold | 1351 |
| constant-only writes after fold  | 1351 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 725 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x600000000400
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6818f1
```

## CSE common sub-expressions

```
    t1 = (v3146 ^ v3144)
    t2 = (v3150 * v3144)
    t3 = (v3161 >> 0x3c)
    t4 = (v3170 >> 0x20)
    t5 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
    t6 = (v3179 ^ v3157)
    t7 = (v3195 ^ v3193)
    t8 = (v3197 * v3193)
    t9 = (v3208 >> 0x3c)
   t10 = (v3217 >> 0x20)
   t11 = (v3219 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t12 = (v3186 * v3144)
   t13 = (v3226 ^ v3204)
   t14 = (v3237 * v3193)
   t15 = (v3233 ^ v3244)
   t16 = (v3255 ^ v3248)
   t17 = concat(0x0, ((v3269 == 0) ? 0x1 : 0x0))
   t18 = (v3286 ^ v3284)
   t19 = (v3299 * v3284)
   t20 = (v3310 >> 0x3c)
   t21 = (v3319 >> 0x20)
   t22 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t23 = (v3328 ^ v3306)
   t24 = (v3335 * v3284)
   t25 = (v3342 ^ v3244)
   t26 = (v3364 ^ v3346)
   t27 = concat(0x0, ((v3378 == 0) ? 0x1 : 0x0))
   t28 = (v3395 ^ v3393)
   t29 = (v3397 * v3393)
   t30 = (v3408 >> 0x3c)
   t31 = (v3417 >> 0x20)
   t32 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t33 = (v3426 ^ v3404)
   t34 = (v3433 * v3393)
   t35 = (v3440 ^ v3244)
   t36 = (v3451 ^ v3444)
   t37 = concat(0x0, ((v3465 == 0) ? 0x1 : 0x0))
   t38 = (v3495 ^ v3493)
   t39 = (v3499 * v3493)
   t40 = (v3510 >> 0x3c)
   t41 = (v3519 >> 0x20)
   t42 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t43 = (v3528 ^ v3506)
   t44 = (v3535 * v3493)
   t45 = (v3548 ^ v3546)
   t46 = (v3552 * v3546)
   t47 = (v3563 >> 0x3c)
   t48 = (v3572 >> 0x20)
   t49 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t50 = (v3581 ^ v3559)
   t51 = (v3588 * v3546)
   t52 = (v3595 ^ v3542)
   t53 = (v3606 ^ v3599)
   t54 = (v3617 ^ v3615)
   t55 = (v3630 * v3615)
   t56 = (v3641 >> 0x3c)
   t57 = (v3650 >> 0x20)
   t58 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t59 = (v3659 ^ v3637)
   t60 = (v3666 * v3615)
   t61 = (v3673 ^ v3542)
   t62 = (v3697 ^ v3695)
   t63 = (v3699 * v3695)
   t64 = (v3710 >> 0x3c)
   t65 = (v3719 >> 0x20)
   t66 = (v3721 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
   t67 = (v3735 ^ v3677)
   t68 = (v3737 | v3608)
   t69 = (v3728 ^ v3706)
   t70 = (v3751 * v3695)
   t71 = (v3758 ^ v3542)
   t72 = (v3769 ^ v3762)
   t73 = (v3771 | v3744)
   t74 = concat(0x0, ((v3810 == 1) ? 0x1 : 0x0))
   t75 = (v3478 | v3391)
   t76 = (v3282 | v3814)
   t77 = zext<?>(v3828)
   t78 = (v3860 | v3847)
   t79 = (v3880 | v3862)
   t80 = (v3894 * v3887)
   t81 = (v3900 + v3896)
   t82 = (v4906 & v4904)
   t83 = (v4915 + v4891)
   t84 = (v4928 & v4904)
   t85 = (v4937 + 0x8)
   t86 = (v4939 & v4904)
   t87 = (v4954 >> 0x24)
   t88 = (v4891 >> 0x24)
   t89 = zext<?>(v4970)
   t90 = concat(0x0, (((~(v4988) & ~(v4992)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5140)
   t92 = (v5141 << 0x24)
   t93 = (v4947 - v4839)
   t94 = (v5156 + v5149)
   t95 = (v5164 - v4856)
   t96 = (v5498 ^ v5494)
   t97 = (v5500 * v5494)
   t98 = (v5511 >> 0x3c)
   t99 = (v5520 >> 0x20)
  t100 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
  t101 = (v5529 ^ v5507)
  t102 = (v5545 ^ v5543)
  t103 = (v5547 * v5543)
  t104 = (v5558 >> 0x3c)
  t105 = (v5567 >> 0x20)
  t106 = (v5569 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
  t107 = (v5536 * v5494)
  t108 = (v5576 ^ v5554)
  t109 = (v5587 * v5543)
  t110 = (v5583 ^ v5594)
  t111 = (v5607 ^ v5605)
  t112 = (v5609 * v5605)
  t113 = (v5620 >> 0x3c)
  t114 = (v5629 >> 0x20)
  t115 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t116 = (v5645 + v5598)
  t117 = (v5638 ^ v5616)
  t118 = (v5655 * v5605)
  t119 = (v5662 ^ v5594)
  t120 = (v5673 ^ v5666)
  t121 = (v5048 ^ v5682)
  t122 = (v5695 * v5682)
  t123 = (v5706 >> 0x3c)
  t124 = (v5715 >> 0x20)
  t125 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
  t126 = (v5724 ^ v5702)
  t127 = (v5731 * v5682)
  t128 = (v5738 ^ v5594)
  t129 = (v5749 ^ v5742)
  t130 = (v5751 | v5675)
  t131 = concat(0x0, ((v5770 == 1) ? 0x1 : 0x0))
  t132 = (v5496 ^ v5774)
  t133 = (v5776 * v5774)
  t134 = (v5787 >> 0x3c)
  t135 = (v5796 >> 0x20)
  t136 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
  t137 = (v5805 ^ v5783)
  t138 = (v5812 * v5774)
  t139 = (v5819 ^ v5594)
  t140 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5844)
  t142 = (v5845 * v5647)
  t143 = (v5871 ^ v5867)
  t144 = (v5873 * v5867)
  t145 = (v5884 >> 0x3c)
  t146 = (v5893 >> 0x20)
  t147 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
  t148 = (v5911 ^ v5909)
  t149 = (v5913 * v5909)
  t150 = (v5924 >> 0x3c)
  t151 = (v5933 >> 0x20)
  t152 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
  t153 = (v5902 ^ v5880)
  t154 = (v5949 * v5867)
  t155 = (v5942 ^ v5920)
  t156 = (v5960 * v5909)
  t157 = (v5967 ^ v5956)
  t158 = (v5978 ^ v5971)
  t159 = (v5989 ^ v5987)
  t160 = (v5991 * v5987)
  t161 = (v6002 >> 0x3c)
  t162 = (v6011 >> 0x20)
  t163 = (v6013 >> (zext<64>(extract<7:0>(v6004)) & 0x3f))
  t164 = (v6020 ^ v5998)
  t165 = (v6027 * v5987)
  t166 = (v6034 ^ v5956)
  t167 = (v6045 ^ v6038)
  t168 = (v6056 ^ v6054)
  t169 = (v6058 * v6054)
  t170 = (v6069 >> 0x3c)
  t171 = (v6078 >> 0x20)
  t172 = (v6080 >> (zext<64>(extract<7:0>(v6071)) & 0x3f))
  t173 = (v6047 | v5980)
  t174 = (v6087 ^ v6065)
  t175 = (v6101 * v6054)
  t176 = (v6108 ^ v5956)
  t177 = (v6119 ^ v6112)
  t178 = (v6163 - v6165)
  t179 = (v6121 | v6094)
  t180 = concat(0x0, ((v6191 == 1) ? 0x1 : 0x0))
  t181 = (v6350 ^ v6348)
  t182 = (v6352 * v6348)
  t183 = (v6363 >> 0x3c)
  t184 = (v6372 >> 0x20)
  t185 = (v6374 >> (zext<64>(extract<7:0>(v6365)) & 0x3f))
  t186 = zext<?>(v6403)
  t187 = (v6381 ^ v6359)
  t188 = (v6411 * v6348)
  t189 = (v6418 ^ v5956)
  t190 = (v6175 + v6165)
  t191 = (v6437 - v6429)
  t192 = (v6447 + v6439)
  t193 = (v6449 * v6404)
  t194 = (v6457 + v6429)
  t195 = (v6488 | v3264)
  t196 = (v6510 - v6480)
  t197 = (v6490 | v3460)
  t198 = concat(0x0, ((v6538 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6542)
  t200 = (v6552 ^ v6550)
  t201 = (v6554 * v6550)
  t202 = (v6565 >> 0x3c)
  t203 = (v6574 >> 0x20)
  t204 = (v6576 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
  t205 = (v6583 ^ v6561)
  t206 = (v6590 * v6550)
  t207 = (v6597 ^ v3244)
  t208 = (v6619 - v6480)
  t209 = (v6621 - v6522)
  t210 = (v6637 + v6629)
  t211 = (v6651 ^ v6647)
  t212 = (v6653 * v6647)
  t213 = (v6664 >> 0x3c)
  t214 = (v6673 >> 0x20)
  t215 = (v6675 >> (zext<64>(extract<7:0>(v6666)) & 0x3f))
  t216 = (v6682 ^ v6660)
  t217 = (v6689 * v6647)
  t218 = (v6696 ^ v3542)
  t219 = (v6639 * v6543)
  t220 = (v6522 + v6707)
  t221 = (v6713 + v6480)
  t222 = (v6700 - v6480)
  t223 = (v6723 - v6522)
  t224 = (v6731 - v6707)
  t225 = (v6747 - v6715)
  t226 = (v6739 - v6757)
  t227 = (v6769 + v6761)
  t228 = (v6715 + v6779)
  t229 = (v6781 + v6757)
  t230 = (v6797 + v6789)
  t231 = (v6771 * v3829)
  t232 = (v6799 + v6807)
  t233 = (v6937 + v6422)
  t234 = (v6966 | v6711)
  t235 = (v6973 | v6980)
  t236 = (v6982 | v6404)
  t237 = (v6945 * v6404)
  t238 = (v6989 | v6899)
  t239 = (v7061 - v7063)
  t240 = (v7073 * v7065)
  t241 = (v7063 + v7075)
  t242 = (v7081 - v7075)
  t243 = (v7065 - v7075)
  t244 = (v7089 + v7113)
  t245 = (v7105 - v7113)
  t246 = (v7149 | v6520)
  t247 = (v7180 * v7162)
  t248 = (v7186 * v7135)
  t249 = (v7192 - v7182)
  t250 = (v7202 * v6711)
  t251 = (v7141 - v7182)
  t252 = (v7216 - v7212)
  t253 = (v7224 * v6980)
  t254 = (v7232 | v6711)
  t255 = (v7133 * v7238)
  t256 = (v7256 + v7117)
  t257 = (v7305 - v7307)
  t258 = (v7328 * v7309)
  t259 = (v7335 + v7307)
  t260 = (v7393 * v7024)
  t261 = (v7407 - v7405)
  t262 = (v7417 * v7409)
  t263 = (v7409 - v7424)
  t264 = (v7424 + v7405)
  t265 = -(v7436)
  t266 = (v7436 + v7464)
  t267 = (v7428 - v7464)
  t268 = (v7476 * v7326)
  t269 = (v7484 + v7468)
  t270 = (v7507 * v7405)
  t271 = (v7515 * v7511)
  t272 = (v7521 * v7511)
  t273 = (v7517 + v7405)
  t274 = (v7535 - v7405)
  t275 = (v7537 + v5188)
  t276 = (v7545 + v7523)
  t277 = (v7527 + v7561)
  t278 = (v7523 - v7561)
  t279 = (v7573 * v7326)
  t280 = (v7581 + v7565)
  t281 = (v7604 + v7212)
  t282 = (v7234 + v7606)
  t283 = (v7635 * v6991)
  t284 = (v7639 + v2811)
  t285 = (v7681 * v7683)
  t286 = (v7685 + v7689)
  t287 = (v7689 - v7444)
  t288 = (v7673 + v7710)
  t289 = (v7726 - v7444)
  t290 = (v7728 + v6601)
  t291 = (v7736 - v7746)
  t292 = (v7769 + v7761)
  t293 = (v7771 * v7509)
  t294 = (v7832 * v7683)
  t295 = (v7844 + v7840)
  t296 = (v7840 - v7856)
  t297 = (v7868 + v7860)
  t298 = (v7870 * v7820)
  t299 = (v7820 | v7854)
  t300 = (v7884 * v7893)
  t301 = (v7899 * v7895)
  t302 = (v7901 + v7893)
  t303 = (v7913 - v7893)
  t304 = (v7923 * v7895)
  t305 = (v7915 + v7925)
  t306 = (v7905 + v7937)
  t307 = (v7925 - v7937)
  t308 = (v7949 * v3829)
  t309 = (v7957 + v7941)
  t310 = (v7982 - v7984)
  t311 = (v7683 * v7986)
  t312 = (v7984 + v7994)
  t313 = (v8000 - v7994)
  t314 = (v7986 - v7994)
  t315 = (v8008 + v8032)
  t316 = (v8024 - v8032)
  t317 = (v8044 * v7238)
  t318 = (v8052 + v8036)
  t319 = (v8083 * v8091)
  t320 = (v8093 + v8081)
  t321 = (v8116 - v8118)
  t322 = (v8120 * v8091)
  t323 = (v8128 + v8118)
  t324 = (v8151 - v8153)
  t325 = (v8155 * v8091)
  t326 = (v8163 + v8153)
  t327 = (v8312 - v8314)
  t328 = (v8316 * v8091)
  t329 = (v8324 + v8314)
  t330 = (v8360 + v7746)
  t331 = (v7826 + v8362)
  t332 = (v8389 - v8391)
  t333 = (v8393 + v8401)
  t334 = (v8419 + v8391)
  t335 = (v8437 + v8435)
  t336 = (v8439 + v8415)
  t337 = (v8466 + v5852)
  t338 = (v7878 - v7880)
  t339 = (v8495 + v8487)
  t340 = (v8487 - v8505)
  t341 = (v8517 + v8509)
  t342 = (v8519 * v8287)
  t343 = (v7691 + v7856)
  t344 = (v8531 + v7880)
  t345 = (v8539 + v8505)
  t346 = (v8547 + v8527)
  t347 = (v8563 + v8555)
  t348 = (v8565 + v6811)
  t349 = (v8801 * v8799)
  t350 = (v8807 >> 0x20)
  t351 = (v8816 >> 0x3c)
  t352 = (v8809 >> (zext<64>(extract<7:0>(v8818)) & 0x3f))
  t353 = (v8803 ^ v8825)
  t354 = (v8863 * v8799)
  t355 = (v8870 ^ v8637)
  t356 = (v8925 * v8874)
  t357 = (v8931 ^ v8927)
  t358 = zext<?>(v8953)
  t359 = (v8963 * v8874)
  t360 = (v8969 ^ v8965)
  t361 = (((~(v9018) & ~(v9022)) == 1) ? v8971 : v9014)
  t362 = (v9026 * v8874)
  t363 = (v9032 ^ v8637)
  t364 = (v9045 ^ v9028)
  t365 = (v9059 * v8874)
  t366 = (v9065 - v9061)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2247)
  t424 = extract<55:48>(v2247)
  t425 = extract<47:40>(v2247)
  t426 = extract<39:32>(v2247)
  t427 = extract<31:24>(v2247)
  t428 = extract<23:16>(v2247)
  t429 = extract<15:8>(v2247)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v3264)
  t452 = extract<55:48>(v3264)
  t453 = extract<47:40>(v3264)
  t454 = extract<39:32>(v3264)
  t455 = extract<31:24>(v3264)
  t456 = extract<23:16>(v3264)
  t457 = extract<15:8>(v3264)
  t458 = extract<63:56>(v3148)
  t459 = extract<55:48>(v3148)
  t460 = extract<47:40>(v3148)
  t461 = extract<39:32>(v3148)
  t462 = extract<31:24>(v3148)
  t463 = extract<23:16>(v3148)
  t464 = extract<15:8>(v3148)
  t465 = extract<63:56>(v3244)
  t466 = extract<55:48>(v3244)
  t467 = extract<47:40>(v3244)
  t468 = extract<39:32>(v3244)
  t469 = extract<31:24>(v3244)
  t470 = extract<23:16>(v3244)
  t471 = extract<15:8>(v3244)
  t472 = extract<63:56>(v3373)
  t473 = extract<55:48>(v3373)
  t474 = extract<47:40>(v3373)
  t475 = extract<39:32>(v3373)
  t476 = extract<31:24>(v3373)
  t477 = extract<23:16>(v3373)
  t478 = extract<15:8>(v3373)
  t479 = extract<63:56>(v3460)
  t480 = extract<55:48>(v3460)
  t481 = extract<47:40>(v3460)
  t482 = extract<39:32>(v3460)
  t483 = extract<31:24>(v3460)
  t484 = extract<23:16>(v3460)
  t485 = extract<15:8>(v3460)
  t486 = extract<63:56>(v3550)
  t487 = extract<55:48>(v3550)
  t488 = extract<47:40>(v3550)
  t489 = extract<39:32>(v3550)
  t490 = extract<31:24>(v3550)
  t491 = extract<23:16>(v3550)
  t492 = extract<15:8>(v3550)
  t493 = extract<63:56>(v3542)
  t494 = extract<55:48>(v3542)
  t495 = extract<47:40>(v3542)
  t496 = extract<39:32>(v3542)
  t497 = extract<31:24>(v3542)
  t498 = extract<23:16>(v3542)
  t499 = extract<15:8>(v3542)
  t500 = (extract<31:0>(v3812) & 0x1)
  t501 = extract<63:56>(v3829)
  t502 = extract<55:48>(v3829)
  t503 = extract<47:40>(v3829)
  t504 = extract<39:32>(v3829)
  t505 = extract<31:24>(v3828)
  t506 = extract<23:16>(v3828)
  t507 = extract<15:8>(v3828)
  t508 = extract<63:56>(v3862)
  t509 = extract<55:48>(v3862)
  t510 = extract<47:40>(v3862)
  t511 = extract<39:32>(v3862)
  t512 = extract<31:24>(v3862)
  t513 = extract<23:16>(v3862)
  t514 = extract<15:8>(v3862)
  t515 = extract<63:56>(v4891)
  t516 = extract<55:48>(v4891)
  t517 = extract<47:40>(v4891)
  t518 = extract<39:32>(v4891)
  t519 = extract<31:24>(v4891)
  t520 = extract<23:16>(v4891)
  t521 = extract<15:8>(v4891)
  t522 = extract<63:56>(v4915)
  t523 = extract<55:48>(v4915)
  t524 = extract<47:40>(v4915)
  t525 = extract<39:32>(v4915)
  t526 = extract<31:24>(v4915)
  t527 = extract<23:16>(v4915)
  t528 = extract<15:8>(v4915)
  t529 = (extract<31:0>(v4963) + extract<31:0>(v4956))
  t530 = (v4908 - v4930)
  t531 = extract<63:56>(v5009)
  t532 = extract<55:48>(v5009)
  t533 = extract<47:40>(v5009)
  t534 = extract<39:32>(v5009)
  t535 = extract<31:24>(v5009)
  t536 = extract<23:16>(v5009)
  t537 = extract<15:8>(v5009)
  t538 = extract<63:56>(v5035)
  t539 = extract<55:48>(v5035)
  t540 = extract<47:40>(v5035)
  t541 = extract<39:32>(v5035)
  t542 = extract<31:24>(v5035)
  t543 = extract<23:16>(v5035)
  t544 = extract<15:8>(v5035)
  t545 = extract<63:56>(v5050)
  t546 = extract<55:48>(v5050)
  t547 = extract<47:40>(v5050)
  t548 = extract<39:32>(v5050)
  t549 = extract<31:24>(v5050)
  t550 = extract<23:16>(v5050)
  t551 = extract<15:8>(v5050)
  t552 = extract<63:56>(v5063)
  t553 = extract<55:48>(v5063)
  t554 = extract<47:40>(v5063)
  t555 = extract<39:32>(v5063)
  t556 = extract<31:24>(v5063)
  t557 = extract<23:16>(v5063)
  t558 = extract<15:8>(v5063)
  t559 = extract<63:56>(v5089)
  t560 = extract<55:48>(v5089)
  t561 = extract<47:40>(v5089)
  t562 = extract<39:32>(v5089)
  t563 = extract<31:24>(v5089)
  t564 = extract<23:16>(v5089)
  t565 = extract<15:8>(v5089)
  t566 = (v4947 - v4930)
  t567 = ((extract<31:0>(v4994) + v4970) + zext<?>(v5134))
  t568 = extract<63:56>(v5048)
  t569 = extract<55:48>(v5048)
  t570 = extract<47:40>(v5048)
  t571 = extract<39:32>(v5048)
  t572 = extract<31:24>(v5048)
  t573 = extract<23:16>(v5048)
  t574 = extract<15:8>(v5048)
  t575 = (v5823 - v5830)
  t576 = (extract<31:0>(v5842) & extract<31:0>(v5772))
  t577 = extract<63:56>(v5852)
  t578 = extract<55:48>(v5852)
  t579 = extract<47:40>(v5852)
  t580 = extract<39:32>(v5852)
  t581 = extract<31:24>(v5852)
  t582 = extract<23:16>(v5852)
  t583 = extract<15:8>(v5852)
  t584 = (extract<31:0>(v6346) & 0x1)
  t585 = (0x1 & extract<31:0>(v6540))
  t586 = extract<63:56>(v6601)
  t587 = extract<55:48>(v6601)
  t588 = extract<47:40>(v6601)
  t589 = extract<39:32>(v6601)
  t590 = extract<31:24>(v6601)
  t591 = extract<23:16>(v6601)
  t592 = extract<15:8>(v6601)
  t593 = extract<63:56>(v6811)
  t594 = extract<55:48>(v6811)
  t595 = extract<47:40>(v6811)
  t596 = extract<39:32>(v6811)
  t597 = extract<31:24>(v6811)
  t598 = extract<23:16>(v6811)
  t599 = extract<15:8>(v6811)
  t600 = extract<63:56>(v6991)
  t601 = extract<55:48>(v6991)
  t602 = extract<47:40>(v6991)
  t603 = extract<39:32>(v6991)
  t604 = extract<31:24>(v6991)
  t605 = extract<23:16>(v6991)
  t606 = extract<15:8>(v6991)
  t607 = extract<63:56>(v7009)
  t608 = extract<55:48>(v7009)
  t609 = extract<47:40>(v7009)
  t610 = extract<39:32>(v7009)
  t611 = extract<31:24>(v7009)
  t612 = extract<23:16>(v7009)
  t613 = extract<15:8>(v7009)
  t614 = extract<63:56>(v7024)
  t615 = extract<55:48>(v7024)
  t616 = extract<47:40>(v7024)
  t617 = extract<39:32>(v7024)
  t618 = extract<31:24>(v7024)
  t619 = extract<23:16>(v7024)
  t620 = extract<15:8>(v7024)
  t621 = extract<63:56>(v7162)
  t622 = extract<55:48>(v7162)
  t623 = extract<47:40>(v7162)
  t624 = extract<39:32>(v7162)
  t625 = extract<31:24>(v7162)
  t626 = extract<23:16>(v7162)
  t627 = extract<15:8>(v7162)
  t628 = extract<63:56>(v7238)
  t629 = extract<55:48>(v7238)
  t630 = extract<47:40>(v7238)
  t631 = extract<39:32>(v7238)
  t632 = extract<31:24>(v7238)
  t633 = extract<23:16>(v7238)
  t634 = extract<15:8>(v7238)
  t635 = extract<63:56>(v7270)
  t636 = extract<55:48>(v7270)
  t637 = extract<47:40>(v7270)
  t638 = extract<39:32>(v7270)
  t639 = extract<31:24>(v7270)
  t640 = extract<23:16>(v7270)
  t641 = extract<15:8>(v7270)
  t642 = extract<63:56>(v7260)
  t643 = extract<55:48>(v7260)
  t644 = extract<47:40>(v7260)
  t645 = extract<39:32>(v7260)
  t646 = extract<31:24>(v7260)
  t647 = extract<23:16>(v7260)
  t648 = extract<15:8>(v7260)
  t649 = extract<63:56>(v7339)
  t650 = extract<55:48>(v7339)
  t651 = extract<47:40>(v7339)
  t652 = extract<39:32>(v7339)
  t653 = extract<31:24>(v7339)
  t654 = extract<23:16>(v7339)
  t655 = extract<15:8>(v7339)
  t656 = extract<63:56>(v7488)
  t657 = extract<55:48>(v7488)
  t658 = extract<47:40>(v7488)
  t659 = extract<39:32>(v7488)
  t660 = extract<31:24>(v7488)
  t661 = extract<23:16>(v7488)
  t662 = extract<15:8>(v7488)
  t663 = extract<63:56>(v7585)
  t664 = extract<55:48>(v7585)
  t665 = extract<47:40>(v7585)
  t666 = extract<39:32>(v7585)
  t667 = extract<31:24>(v7585)
  t668 = extract<23:16>(v7585)
  t669 = extract<15:8>(v7585)
  t670 = extract<63:56>(v7614)
  t671 = extract<55:48>(v7614)
  t672 = extract<47:40>(v7614)
  t673 = extract<39:32>(v7614)
  t674 = extract<31:24>(v7614)
  t675 = extract<23:16>(v7614)
  t676 = extract<15:8>(v7614)
  t677 = extract<63:56>(v7643)
  t678 = extract<55:48>(v7643)
  t679 = extract<47:40>(v7643)
  t680 = extract<39:32>(v7643)
  t681 = extract<31:24>(v7643)
  t682 = extract<23:16>(v7643)
  t683 = extract<15:8>(v7643)
  t684 = extract<63:56>(v7444)
  t685 = extract<55:48>(v7444)
  t686 = extract<47:40>(v7444)
  t687 = extract<39:32>(v7444)
  t688 = extract<31:24>(v7444)
  t689 = extract<23:16>(v7444)
  t690 = extract<15:8>(v7444)
  t691 = extract<63:56>(v7746)
  t692 = extract<55:48>(v7746)
  t693 = extract<47:40>(v7746)
  t694 = extract<39:32>(v7746)
  t695 = extract<31:24>(v7746)
  t696 = extract<23:16>(v7746)
  t697 = extract<15:8>(v7746)
  t698 = extract<63:56>(v7961)
  t699 = extract<55:48>(v7961)
  t700 = extract<47:40>(v7961)
  t701 = extract<39:32>(v7961)
  t702 = extract<31:24>(v7961)
  t703 = extract<23:16>(v7961)
  t704 = extract<15:8>(v7961)
  t705 = extract<63:56>(v8064)
  t706 = extract<55:48>(v8064)
  t707 = extract<47:40>(v8064)
  t708 = extract<39:32>(v8064)
  t709 = extract<31:24>(v8064)
  t710 = extract<23:16>(v8064)
  t711 = extract<15:8>(v8064)
  t712 = extract<63:56>(v8097)
  t713 = extract<55:48>(v8097)
  t714 = extract<47:40>(v8097)
  t715 = extract<39:32>(v8097)
  t716 = extract<31:24>(v8097)
  t717 = extract<23:16>(v8097)
  t718 = extract<15:8>(v8097)
  t719 = extract<63:56>(v8132)
  t720 = extract<55:48>(v8132)
  t721 = extract<47:40>(v8132)
  t722 = extract<39:32>(v8132)
  t723 = extract<31:24>(v8132)
  t724 = extract<23:16>(v8132)
  t725 = extract<15:8>(v8132)
  t726 = extract<63:56>(v8167)
  t727 = extract<55:48>(v8167)
  t728 = extract<47:40>(v8167)
  t729 = extract<39:32>(v8167)
  t730 = extract<31:24>(v8167)
  t731 = extract<23:16>(v8167)
  t732 = extract<15:8>(v8167)
  t733 = extract<63:56>(v8328)
  t734 = extract<55:48>(v8328)
  t735 = extract<47:40>(v8328)
  t736 = extract<39:32>(v8328)
  t737 = extract<31:24>(v8328)
  t738 = extract<23:16>(v8328)
  t739 = extract<15:8>(v8328)
  t740 = extract<63:56>(v8370)
  t741 = extract<55:48>(v8370)
  t742 = extract<47:40>(v8370)
  t743 = extract<39:32>(v8370)
  t744 = extract<31:24>(v8370)
  t745 = extract<23:16>(v8370)
  t746 = extract<15:8>(v8370)
  t747 = extract<63:56>(v8447)
  t748 = extract<55:48>(v8447)
  t749 = extract<47:40>(v8447)
  t750 = extract<39:32>(v8447)
  t751 = extract<31:24>(v8447)
  t752 = extract<23:16>(v8447)
  t753 = extract<15:8>(v8447)
  t754 = extract<63:56>(v8468)
  t755 = extract<55:48>(v8468)
  t756 = extract<47:40>(v8468)
  t757 = extract<39:32>(v8468)
  t758 = extract<31:24>(v8468)
  t759 = extract<23:16>(v8468)
  t760 = extract<15:8>(v8468)
  t761 = extract<63:56>(v8631)
  t762 = extract<55:48>(v8631)
  t763 = extract<47:40>(v8631)
  t764 = extract<39:32>(v8631)
  t765 = extract<31:24>(v8631)
  t766 = extract<23:16>(v8631)
  t767 = extract<15:8>(v8631)
  t768 = extract<63:56>(v8635)
  t769 = extract<55:48>(v8635)
  t770 = extract<47:40>(v8635)
  t771 = extract<39:32>(v8635)
  t772 = extract<31:24>(v8635)
  t773 = extract<23:16>(v8635)
  t774 = extract<15:8>(v8635)
  t775 = extract<63:56>(v8655)
  t776 = extract<55:48>(v8655)
  t777 = extract<47:40>(v8655)
  t778 = extract<39:32>(v8655)
  t779 = extract<31:24>(v8655)
  t780 = extract<23:16>(v8655)
  t781 = extract<15:8>(v8655)
  t782 = extract<63:56>(v8645)
  t783 = extract<55:48>(v8645)
  t784 = extract<47:40>(v8645)
  t785 = extract<39:32>(v8645)
  t786 = extract<31:24>(v8645)
  t787 = extract<23:16>(v8645)
  t788 = extract<15:8>(v8645)
  t789 = extract<63:56>(v8651)
  t790 = extract<55:48>(v8651)
  t791 = extract<47:40>(v8651)
  t792 = extract<39:32>(v8651)
  t793 = extract<31:24>(v8651)
  t794 = extract<23:16>(v8651)
  t795 = extract<15:8>(v8651)
  t796 = extract<63:56>(v8609)
  t797 = extract<55:48>(v8609)
  t798 = extract<47:40>(v8609)
  t799 = extract<39:32>(v8609)
  t800 = extract<31:24>(v8609)
  t801 = extract<23:16>(v8609)
  t802 = extract<15:8>(v8609)
  t803 = extract<63:56>(v8665)
  t804 = extract<55:48>(v8665)
  t805 = extract<47:40>(v8665)
  t806 = extract<39:32>(v8665)
  t807 = extract<31:24>(v8665)
  t808 = extract<23:16>(v8665)
  t809 = extract<15:8>(v8665)
  t810 = extract<63:56>(v8643)
  t811 = extract<55:48>(v8643)
  t812 = extract<47:40>(v8643)
  t813 = extract<39:32>(v8643)
  t814 = extract<31:24>(v8643)
  t815 = extract<23:16>(v8643)
  t816 = extract<15:8>(v8643)
  t817 = extract<63:56>(v8791)
  t818 = extract<55:48>(v8791)
  t819 = extract<47:40>(v8791)
  t820 = extract<39:32>(v8791)
  t821 = extract<31:24>(v8791)
  t822 = extract<23:16>(v8791)
  t823 = extract<15:8>(v8791)
  t824 = extract<63:56>(v8793)
  t825 = extract<55:48>(v8793)
  t826 = extract<47:40>(v8793)
  t827 = extract<39:32>(v8793)
  t828 = extract<31:24>(v8793)
  t829 = extract<23:16>(v8793)
  t830 = extract<15:8>(v8793)
  t831 = extract<31:0>(v8933)
  t832 = -(v8980)
  t833 = extract<63:56>(v8637)
  t834 = extract<55:48>(v8637)
  t835 = extract<47:40>(v8637)
  t836 = extract<39:32>(v8637)
  t837 = extract<31:24>(v8637)
  t838 = extract<23:16>(v8637)
  t839 = extract<15:8>(v8637)
  t840 = extract<7:0>(v9061)
  t841 = (0x2 * extract<7:0>(v9061))
  t842 = (0x3 * extract<7:0>(v9061))
  t843 = (0x4 * extract<7:0>(v9061))
  t844 = (0x5 * extract<7:0>(v9061))
  t845 = (0x6 * extract<7:0>(v9061))
  t846 = (0x7 * extract<7:0>(v9061))
  t847 = (0x8 * extract<7:0>(v9061))
  t848 = (0x9 * extract<7:0>(v9061))
  t849 = (0xa * extract<7:0>(v9061))
  t850 = (0xb * extract<7:0>(v9061))
  t851 = (0xc * extract<7:0>(v9061))
  t852 = (0xd * extract<7:0>(v9061))
  t853 = (0xe * extract<7:0>(v9061))
  t854 = (0xf * extract<7:0>(v9061))
  t855 = (0x10 * extract<7:0>(v9061))
  t856 = (0x11 * extract<7:0>(v9061))
  t857 = (0x12 * extract<7:0>(v9061))
  t858 = (0x13 * extract<7:0>(v9061))
  t859 = (0x14 * extract<7:0>(v9061))
  t860 = (0x15 * extract<7:0>(v9061))
  t861 = (0x16 * extract<7:0>(v9061))
  t862 = (0x17 * extract<7:0>(v9061))
  t863 = (0x18 * extract<7:0>(v9061))
  t864 = (0x19 * extract<7:0>(v9061))
  t865 = (0x1a * extract<7:0>(v9061))
  t866 = (0x1b * extract<7:0>(v9061))
  t867 = (0x1c * extract<7:0>(v9061))
  t868 = (0x1d * extract<7:0>(v9061))
  t869 = (0x1e * extract<7:0>(v9061))
  t870 = (0x1f * extract<7:0>(v9061))
  t871 = (0x20 * extract<7:0>(v9061))
  t872 = (0x21 * extract<7:0>(v9061))
  t873 = (0x22 * extract<7:0>(v9061))
  t874 = (0x23 * extract<7:0>(v9061))
  t875 = (0x24 * extract<7:0>(v9061))
  t876 = (0x25 * extract<7:0>(v9061))
  t877 = (0x26 * extract<7:0>(v9061))
  t878 = (0x27 * extract<7:0>(v9061))
  t879 = (0x28 * extract<7:0>(v9061))
  t880 = (0x29 * extract<7:0>(v9061))
  t881 = (0x2a * extract<7:0>(v9061))
  t882 = (0x2b * extract<7:0>(v9061))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bda720: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181517b5c: mov rbp, rsp
    rbp = v2770;

    // 0x181517b66: mov r11, r12
    r11 = v2673;

    // 0x181517b69: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181517b78: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x181517ba7: mov r12, rcx
    r12 = v2811;

    // 0x181517baa: mov rdx, rcx
    rdx = v2811;

    // 0x181517bd3: mov rax, rdx
    rax = v2846;

    // 0x181517c4a: imul rdx, rcx
    rdx = v3070;

    // 0x181517c7d: mov rcx, qword ptr [r11 + 0x38]
    rcx = v2050;

    // 0x181517c8b: mov rsi, rcx
    rsi = v3142;

    // 0x181517c8e: mov r8, rcx
    r8 = v3142;

    // 0x181517c91: xor rsi, rax
    rsi = t1;

    // 0x181517c94: imul rsi, rax
    rsi = t2;

    // 0x181517c98: mov rcx, rsi
    rcx = v3157;

    // 0x181517c9b: shr rcx, 0x3c
    rcx = t3;

    // 0x181517c9f: mov rdx, rsi
    rdx = v3157;

    // 0x181517ca2: shr rdx, 0x20
    rdx = t4;

    // 0x181517ca6: shr rdx, cl
    rdx = t5;

    // 0x181517ca9: xor rdx, rsi
    rdx = t6;

    // 0x181517cb6: mov rdi, r8
    rdi = v3148;

    // 0x181517cb9: xor rdi, rsi
    rdi = t7;

    // 0x181517cbc: imul rdi, rsi
    rdi = t8;

    // 0x181517cc0: mov rcx, rdi
    rcx = v3204;

    // 0x181517cc3: shr rcx, 0x3c
    rcx = t9;

    // 0x181517cc7: mov r10, rdi
    r10 = v3204;

    // 0x181517cca: shr r10, 0x20
    r10 = t10;

    // 0x181517cce: shr r10, cl
    r10 = t11;

    // 0x181517cd1: imul rdx, rax
    rdx = t12;

    // 0x181517cd5: xor r10, rdi
    r10 = t13;

    // 0x181517cd8: imul r10, rsi
    r10 = t14;

    // 0x181517cdc: xor rdx, r10
    rdx = t15;

    // 0x181517cec: xor rcx, rdx
    rcx = t16;

    // 0x181517cf3: setne r9b
    r9 = t17;

    // 0x181517d01: mov rsi, r8
    rsi = v3148;

    // 0x181517d0b: xor rsi, rdx
    rsi = t18;

    // 0x181517d0e: imul rsi, rdx
    rsi = t19;

    // 0x181517d12: mov rcx, rsi
    rcx = v3306;

    // 0x181517d15: shr rcx, 0x3c
    rcx = t20;

    // 0x181517d19: mov rdi, rsi
    rdi = v3306;

    // 0x181517d1c: shr rdi, 0x20
    rdi = t21;

    // 0x181517d20: shr rdi, cl
    rdi = t22;

    // 0x181517d23: xor rdi, rsi
    rdi = t23;

    // 0x181517d26: imul rdi, rdx
    rdi = t24;

    // 0x181517d2a: xor rdi, r10
    rdi = t25;

    // 0x181517d40: xor rcx, rdi
    rcx = t26;

    // 0x181517d4a: setne dl
    rdx = t27;

    // 0x181517d57: mov rdi, r8
    rdi = v3148;

    // 0x181517d5a: xor rdi, rsi
    rdi = t28;

    // 0x181517d5d: imul rdi, rsi
    rdi = t29;

    // 0x181517d61: mov rcx, rdi
    rcx = v3404;

    // 0x181517d64: shr rcx, 0x3c
    rcx = t30;

    // 0x181517d68: mov r8, rdi
    r8 = v3404;

    // 0x181517d6b: shr r8, 0x20
    r8 = t31;

    // 0x181517d6f: shr r8, cl
    r8 = t32;

    // 0x181517d72: xor r8, rdi
    r8 = t33;

    // 0x181517d75: imul r8, rsi
    r8 = t34;

    // 0x181517d79: xor r8, r10
    r8 = t35;

    // 0x181517d88: xor rcx, r8
    rcx = t36;

    // 0x181517d92: setne sil
    rsi = t37;

    // 0x181517d96: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x181517dae: mov r8, rcx
    r8 = v3480;

    // 0x181517db1: mov r10, rcx
    r10 = v3480;

    // 0x181517db4: xor r8, rdi
    r8 = t38;

    // 0x181517db7: imul r8, rdi
    r8 = t39;

    // 0x181517dbb: mov rcx, r8
    rcx = v3506;

    // 0x181517dbe: shr rcx, 0x3c
    rcx = t40;

    // 0x181517dc2: mov rax, r8
    rax = v3506;

    // 0x181517dc5: shr rax, 0x20
    rax = t41;

    // 0x181517dc9: shr rax, cl
    rax = t42;

    // 0x181517dcc: xor rax, r8
    rax = t43;

    // 0x181517dcf: imul rax, rdi
    rax = t44;

    // 0x181517ddd: mov r8, r10
    r8 = v3497;

    // 0x181517de0: mov r15, r10
    r15 = v3497;

    // 0x181517de3: xor r8, rdi
    r8 = t45;

    // 0x181517de6: imul r8, rdi
    r8 = t46;

    // 0x181517dea: mov rcx, r8
    rcx = v3559;

    // 0x181517ded: shr rcx, 0x3c
    rcx = t47;

    // 0x181517df1: mov r10, r8
    r10 = v3559;

    // 0x181517df4: shr r10, 0x20
    r10 = t48;

    // 0x181517df8: shr r10, cl
    r10 = t49;

    // 0x181517dfb: xor r10, r8
    r10 = t50;

    // 0x181517dfe: imul r10, rdi
    r10 = t51;

    // 0x181517e02: xor r10, rax
    r10 = t52;

    // 0x181517e0f: xor rdi, r10
    rdi = t53;

    // 0x181517e1c: mov r14, r15
    r14 = v3550;

    // 0x181517e26: xor r14, r10
    r14 = t54;

    // 0x181517e29: imul r14, r10
    r14 = t55;

    // 0x181517e2d: mov rcx, r14
    rcx = v3637;

    // 0x181517e30: shr rcx, 0x3c
    rcx = t56;

    // 0x181517e34: mov r8, r14
    r8 = v3637;

    // 0x181517e37: shr r8, 0x20
    r8 = t57;

    // 0x181517e3b: shr r8, cl
    r8 = t58;

    // 0x181517e3e: xor r8, r14
    r8 = t59;

    // 0x181517e41: imul r8, r10
    r8 = t60;

    // 0x181517e45: xor r8, rax
    r8 = t61;

    // 0x181517e59: mov r14, r15
    r14 = v3550;

    // 0x181517e5c: xor r14, r10
    r14 = t62;

    // 0x181517e5f: imul r14, r10
    r14 = t63;

    // 0x181517e63: mov rcx, r14
    rcx = v3706;

    // 0x181517e66: shr rcx, 0x3c
    rcx = t64;

    // 0x181517e6a: mov r15, r14
    r15 = v3706;

    // 0x181517e6d: shr r15, 0x20
    r15 = t65;

    // 0x181517e71: shr r15, cl
    r15 = t66;

    // 0x181517e7e: xor r13, r8
    r13 = t67;

    // 0x181517e81: or r13, rdi
    r13 = t68;

    // 0x181517e84: xor r15, r14
    r15 = t69;

    // 0x181517e87: imul r15, r10
    r15 = t70;

    // 0x181517e8b: xor r15, rax
    r15 = t71;

    // 0x181517e98: xor rdi, r15
    rdi = t72;

    // 0x181517ead: or rdi, r13
    rdi = t73;

    // 0x181517eb0: sete r8b
    r8 = t74;

    // 0x181517eb4: or rsi, rdx
    rsi = t75;

    // 0x181517eb7: or r9, rsi
    r9 = t76;

    // 0x181517eba: and r8d, ebx
    r8 = t77;

    // 0x181517ec8: mov rdx, r8
    rdx = v3829;

    // 0x181517ecb: or rdx, rcx
    rdx = t78;

    // 0x181517ed5: or r9, qword ptr [rbp - 0x40]
    r9 = v3821;

    // 0x181517ed9: or r9, rdx
    r9 = t79;

    // 0x181517ee6: imul rcx, r9
    rcx = t80;

    // 0x181517ef4: add rax, rcx
    rax = t81;

    // 0x181517f0b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2811;

    // 0x181517f27: mov rdx, rax
    rdx = v3957;

    // 0x181517f3d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2927;

    // 0x181517f65: mov rax, r13
    rax = v4042;

    // 0x181517f6b: mov r15, qword ptr [rbp - 0x18]
    r15 = v3025;

    // 0x181517f6f: imul rax, r15
    rax = v4046;

    // 0x181517f91: mov rdx, rax
    rdx = v4099;

    // 0x181517fba: mov rax, r13
    rax = v4042;

    // 0x181517fc0: mov rdx, r15
    rdx = v4054;

    // 0x181517fc3: imul rax, r15
    rax = v4182;

    // 0x181518005: mov r9, rbx
    r9 = v3998;

    // 0x18151801d: mov rbx, r13
    rbx = v4042;

    // 0x181518020: mov rax, r13
    rax = v4042;

    // 0x181518026: imul rax, rdx
    rax = v4323;

    // 0x18151802e: mov r8, rdx
    r8 = v4190;

    // 0x18151804e: mov rdx, rax
    rdx = v4378;

    // 0x181518075: mov rax, rbx
    rax = v4319;

    // 0x181518078: mov r15, rbx
    r15 = v4319;

    // 0x18151807e: imul rax, r8
    rax = v4463;

    // 0x18151808f: mov rsi, r11
    rsi = v3927;

    // 0x1815180a0: mov rdx, rax
    rdx = v4516;

    // 0x1815180c7: mov rax, r15
    rax = v4461;

    // 0x1815180ca: mov r11, r15
    r11 = v4461;

    // 0x1815180d0: imul rax, r8
    rax = v4601;

    // 0x1815180f3: mov rdx, rax
    rdx = v4652;

    // 0x18151810c: mov r13, r9
    r13 = v4275;

    // 0x181518119: mov rdx, r11
    rdx = v4599;

    // 0x18151811c: mov rax, r11
    rax = v4599;

    // 0x181518122: imul rax, r8
    rax = v4728;

    // 0x18151812d: mov r11, r8
    r11 = v4346;

    // 0x181518167: mov r8, rdx
    r8 = v4724;

    // 0x18151816d: imul r8, r11
    r8 = v4848;

    // 0x181518178: mov r9, r11
    r9 = v4751;

    // 0x181518185: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2807;

    // 0x181518193: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2792;

    // 0x18151819a: mov r13, qword ptr [rsi + 0x120]
    r13 = v2058;

    // 0x1815181b2: mov rdx, r13
    rdx = v4891;

    // 0x1815181b5: and rdx, rcx
    rdx = t82;

    // 0x1815181b8: mov rdi, qword ptr [rsi + 0x178]
    rdi = v2057;

    // 0x1815181c6: lea rax, [rdi + r13]
    rax = t83;

    // 0x1815181ca: and rax, rcx
    rax = t84;

    // 0x1815181cd: lea r11, [rdi + r13]
    r11 = t83;

    // 0x1815181d1: add r11, 8
    r11 = t85;

    // 0x1815181d5: and r11, rcx
    r11 = t86;

    // 0x1815181d8: mov rcx, rdi
    rcx = v4915;

    // 0x1815181db: shr rcx, 0x24
    rcx = t87;

    // 0x1815181df: shr r13, 0x24
    r13 = t88;

    // 0x1815181e3: add r13d, ecx
    r13 = t89;

    // 0x1815181eb: seta cl
    rcx = t90;

    // 0x1815181ee: mov rdx, qword ptr [rsi]
    rdx = v2710;

    // 0x1815181f8: mov rdx, qword ptr [rsi + 8]
    rdx = v2059;

    // 0x181518203: mov rdx, qword ptr [rsi + 0x50]
    rdx = v2234;

    // 0x18151820e: mov rdx, qword ptr [rsi + 0x78]
    rdx = v2048;

    // 0x181518219: mov rdi, qword ptr [rsi + 0x80]
    rdi = v2049;

    // 0x181518220: mov rdx, qword ptr [rsi + 0xc8]
    rdx = v2051;

    // 0x18151822e: mov rdx, qword ptr [rsi + 0xf0]
    rdx = v2247;

    // 0x18151824a: mov rdx, qword ptr [rsi + 0x138]
    rdx = v2053;

    // 0x181518258: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2411;

    // 0x181518266: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3049;

    // 0x18151826d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2979;

    // 0x181518274: mov r14, qword ptr [rbp - 0x90]
    r14 = v3078;

    // 0x181518282: adc ecx, r13d
    rcx = t91;

    // 0x181518285: shl rcx, 0x24
    rcx = t92;

    // 0x181518289: sub r11, rbx
    r11 = t93;

    // 0x18151828c: add r11, rcx
    r11 = t94;

    // 0x18151828f: sub r11, r8
    r11 = t95;

    // 0x181518292: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3110;

    // 0x181518299: imul r11, rsi
    r11 = v5172;

    // 0x1815182aa: mov rdx, r10
    rdx = v4875;

    // 0x1815182be: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2794;

    // 0x1815182dc: imul r14, rsi
    r14 = v5241;

    // 0x1815182e7: mov rax, qword ptr [rbp - 0x30]
    rax = v2811;

    // 0x18151830f: mov rax, qword ptr [rbp - 0x20]
    rax = v2927;

    // 0x18151832e: mov rax, r13
    rax = v5231;

    // 0x181518334: imul rax, r9
    rax = v5359;

    // 0x181518338: mov r8, rax
    r8 = v5367;

    // 0x18151834c: mov r14, rdx
    r14 = v5195;

    // 0x181518388: imul r8, rsi
    r8 = v5421;

    // 0x181518393: imul rdx, rsi
    rdx = v5456;

    // 0x1815183a8: mov r8, rdi
    r8 = v5048;

    // 0x1815183ab: mov r12, rdi
    r12 = v5048;

    // 0x1815183ae: xor r12, r13
    r12 = t96;

    // 0x1815183b1: imul r12, r13
    r12 = t97;

    // 0x1815183b5: mov rcx, r12
    rcx = v5507;

    // 0x1815183b8: shr rcx, 0x3c
    rcx = t98;

    // 0x1815183bc: mov rdx, r12
    rdx = v5507;

    // 0x1815183bf: shr rdx, 0x20
    rdx = t99;

    // 0x1815183c3: shr rdx, cl
    rdx = t100;

    // 0x1815183c6: xor rdx, r12
    rdx = t101;

    // 0x1815183d3: mov r12, rdi
    r12 = v5048;

    // 0x1815183d6: xor r12, rax
    r12 = t102;

    // 0x1815183d9: imul r12, rax
    r12 = t103;

    // 0x1815183dd: mov rcx, r12
    rcx = v5554;

    // 0x1815183e0: shr rcx, 0x3c
    rcx = t104;

    // 0x1815183e4: mov rsi, r12
    rsi = v5554;

    // 0x1815183e7: shr rsi, 0x20
    rsi = t105;

    // 0x1815183eb: shr rsi, cl
    rsi = t106;

    // 0x1815183ee: imul rdx, r13
    rdx = t107;

    // 0x1815183f2: xor rsi, r12
    rsi = t108;

    // 0x1815183f5: imul rsi, rax
    rsi = t109;

    // 0x1815183f9: xor rdx, rsi
    rdx = t110;

    // 0x181518406: mov rax, rdi
    rax = v5048;

    // 0x181518409: xor rax, r9
    rax = t111;

    // 0x18151840c: imul rax, r9
    rax = t112;

    // 0x181518410: mov rcx, rax
    rcx = v5616;

    // 0x181518413: shr rcx, 0x3c
    rcx = t113;

    // 0x181518417: mov r12, rax
    r12 = v5616;

    // 0x18151841a: shr r12, 0x20
    r12 = t114;

    // 0x18151841e: shr r12, cl
    r12 = t115;

    // 0x18151842b: add r13, rdx
    r13 = t116;

    // 0x18151842e: xor r12, rax
    r12 = t117;

    // 0x181518431: imul r12, r9
    r12 = t118;

    // 0x181518435: xor r12, rsi
    r12 = t119;

    // 0x181518442: xor rdx, r12
    rdx = t120;

    // 0x181518456: xor rdi, rax
    rdi = t121;

    // 0x181518459: imul rdi, rax
    rdi = t122;

    // 0x18151845d: mov rcx, rdi
    rcx = v5702;

    // 0x181518460: shr rcx, 0x3c
    rcx = t123;

    // 0x181518464: mov r12, rdi
    r12 = v5702;

    // 0x181518467: shr r12, 0x20
    r12 = t124;

    // 0x18151846b: shr r12, cl
    r12 = t125;

    // 0x18151846e: xor r12, rdi
    r12 = t126;

    // 0x181518471: imul r12, rax
    r12 = t127;

    // 0x181518475: xor r12, rsi
    r12 = t128;

    // 0x181518482: xor rcx, r12
    rcx = t129;

    // 0x181518487: or rcx, rdx
    rcx = t130;

    // 0x18151848a: sete al
    rax = t131;

    // 0x181518497: xor r8, rdx
    r8 = t132;

    // 0x18151849a: imul r8, rdx
    r8 = t133;

    // 0x18151849e: mov rcx, r8
    rcx = v5783;

    // 0x1815184a1: shr rcx, 0x3c
    rcx = t134;

    // 0x1815184a5: mov r12, r8
    r12 = v5783;

    // 0x1815184a8: shr r12, 0x20
    r12 = t135;

    // 0x1815184ac: shr r12, cl
    r12 = t136;

    // 0x1815184af: xor r12, r8
    r12 = t137;

    // 0x1815184b2: imul r12, rdx
    r12 = t138;

    // 0x1815184b6: xor r12, rsi
    r12 = t139;

    // 0x1815184cb: sete cl
    rcx = t140;

    // 0x1815184ce: and ecx, eax
    rcx = t141;

    // 0x1815184d0: imul rcx, r13
    rcx = t142;

    // 0x1815184e2: mov r9, qword ptr [rbp - 0x110]
    r9 = v5050;

    // 0x1815184e9: mov r13, r9
    r13 = v5869;

    // 0x1815184ec: xor r13, rax
    r13 = t143;

    // 0x1815184ef: imul r13, rax
    r13 = t144;

    // 0x1815184f3: mov rcx, r13
    rcx = v5880;

    // 0x1815184f6: shr rcx, 0x3c
    rcx = t145;

    // 0x1815184fa: mov r12, r13
    r12 = v5880;

    // 0x1815184fd: shr r12, 0x20
    r12 = t146;

    // 0x181518501: shr r12, cl
    r12 = t147;

    // 0x18151850e: mov rsi, r9
    rsi = v5869;

    // 0x181518511: xor rsi, rdx
    rsi = t148;

    // 0x181518514: imul rsi, rdx
    rsi = t149;

    // 0x181518518: mov rcx, rsi
    rcx = v5920;

    // 0x18151851b: shr rcx, 0x3c
    rcx = t150;

    // 0x18151851f: mov rdi, rsi
    rdi = v5920;

    // 0x181518522: shr rdi, 0x20
    rdi = t151;

    // 0x181518526: shr rdi, cl
    rdi = t152;

    // 0x181518529: xor r12, r13
    r12 = t153;

    // 0x18151852c: imul r12, rax
    r12 = t154;

    // 0x181518530: xor rdi, rsi
    rdi = t155;

    // 0x181518533: imul rdi, rdx
    rdi = t156;

    // 0x181518537: xor rdi, r12
    rdi = t157;

    // 0x181518544: xor r13, rdi
    r13 = t158;

    // 0x181518551: mov rdx, r9
    rdx = v5869;

    // 0x181518554: xor rdx, rax
    rdx = t159;

    // 0x181518557: imul rdx, rax
    rdx = t160;

    // 0x18151855b: mov rcx, rdx
    rcx = v5998;

    // 0x18151855e: shr rcx, 0x3c
    rcx = t161;

    // 0x181518562: mov rsi, rdx
    rsi = v5998;

    // 0x181518565: shr rsi, 0x20
    rsi = t162;

    // 0x181518569: shr rsi, cl
    rsi = t163;

    // 0x18151856c: xor rsi, rdx
    rsi = t164;

    // 0x18151856f: imul rsi, rax
    rsi = t165;

    // 0x181518573: xor rsi, r12
    rsi = t166;

    // 0x181518580: xor rax, rsi
    rax = t167;

    // 0x18151858d: mov rsi, r9
    rsi = v5869;

    // 0x181518590: xor rsi, rdx
    rsi = t168;

    // 0x181518593: imul rsi, rdx
    rsi = t169;

    // 0x181518597: mov rcx, rsi
    rcx = v6065;

    // 0x18151859a: shr rcx, 0x3c
    rcx = t170;

    // 0x18151859e: mov rdi, rsi
    rdi = v6065;

    // 0x1815185a1: shr rdi, 0x20
    rdi = t171;

    // 0x1815185a5: shr rdi, cl
    rdi = t172;

    // 0x1815185a8: or rax, r13
    rax = t173;

    // 0x1815185ab: xor rdi, rsi
    rdi = t174;

    // 0x1815185ae: imul rdi, rdx
    rdi = t175;

    // 0x1815185b2: xor rdi, r12
    rdi = t176;

    // 0x1815185bf: xor rcx, rdi
    rcx = t177;

    // 0x1815185d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v3025;

    // 0x1815185e8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5852;

    // 0x1815185ec: sub r13, rdi
    r13 = t178;

    // 0x1815185ef: imul r13, rsi
    r13 = v6167;

    // 0x1815185f5: or rcx, rax
    rcx = t179;

    // 0x1815185f8: mov rax, qword ptr [rbp - 0xb0]
    rax = v4024;

    // 0x1815185ff: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4056;

    // 0x181518606: mov rax, qword ptr [rcx + rax]
    rax = v5115;

    // 0x181518611: mov rax, qword ptr [rbp - 0xa0]
    rax = v4162;

    // 0x181518618: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4192;

    // 0x18151861f: mov rax, qword ptr [rcx + rax]
    rax = v5115;

    // 0x18151862a: mov rax, qword ptr [rbp - 0x80]
    rax = v4301;

    // 0x18151862e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4331;

    // 0x181518632: mov rax, qword ptr [rcx + rax]
    rax = v5115;

    // 0x18151863a: mov rax, qword ptr [rbp - 0x68]
    rax = v4441;

    // 0x18151863e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4471;

    // 0x181518642: mov rax, qword ptr [rcx + rax]
    rax = v5115;

    // 0x18151864d: mov rax, qword ptr [rbp - 0x58]
    rax = v4579;

    // 0x181518651: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4609;

    // 0x181518658: mov rax, qword ptr [rcx + rax]
    rax = v5115;

    // 0x181518663: mov rax, qword ptr [rbp - 0x178]
    rax = v4736;

    // 0x18151866a: mov rax, qword ptr [rax + r15]
    rax = v5115;

    // 0x181518675: mov rax, qword ptr [rbp - 0x170]
    rax = v4856;

    // 0x181518688: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5249;

    // 0x18151869a: mov rax, qword ptr [rbp - 0x160]
    rax = v5367;

    // 0x1815186a5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5464;

    // 0x1815186b4: sete dl
    rdx = t180;

    // 0x1815186b7: mov r15, rdx
    r15 = v6344;

    // 0x1815186c4: mov rdx, r9
    rdx = v5869;

    // 0x1815186c7: xor rdx, rax
    rdx = t181;

    // 0x1815186ca: imul rdx, rax
    rdx = t182;

    // 0x1815186ce: mov rcx, rdx
    rcx = v6359;

    // 0x1815186d1: shr rcx, 0x3c
    rcx = t183;

    // 0x1815186d5: mov rsi, rdx
    rsi = v6359;

    // 0x1815186d8: shr rsi, 0x20
    rsi = t184;

    // 0x1815186dc: shr rsi, cl
    rsi = t185;

    // 0x1815186df: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5076;

    // 0x1815186e6: mov r9, qword ptr [rbp - 0x158]
    r9 = v5479;

    // 0x1815186f1: and r15d, r8d
    r15 = t186;

    // 0x1815186f4: xor rsi, rdx
    rsi = t187;

    // 0x1815186f7: imul rsi, rax
    rsi = t188;

    // 0x1815186fb: xor rsi, r12
    rsi = t189;

    // 0x1815186fe: add r13, rdi
    r13 = t190;

    // 0x181518701: mov rcx, rsi
    rcx = v6422;

    // 0x181518704: sub rcx, r13
    rcx = t191;

    // 0x181518711: add rax, rcx
    rax = t192;

    // 0x181518714: imul rax, r15
    rax = t193;

    // 0x18151872a: add rax, r13
    rax = t194;

    // 0x18151872d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3373;

    // 0x181518734: or rdi, qword ptr [rbp - 0x38]
    rdi = t195;

    // 0x18151873b: mov r11, r14
    r11 = v5386;

    // 0x18151873e: mov r13, rdx
    r13 = v6478;

    // 0x18151874e: sub rdx, rax
    rdx = t196;

    // 0x181518754: imul rdx, rbx
    rdx = v6512;

    // 0x18151875a: or rdi, qword ptr [rbp - 0xc0]
    rdi = t197;

    // 0x181518761: sete cl
    rcx = t198;

    // 0x181518764: and r13d, ecx
    r13 = t199;

    // 0x181518771: mov r8, qword ptr [rbp - 0x128]
    r8 = v3148;

    // 0x181518778: xor r8, rdi
    r8 = t200;

    // 0x18151877b: imul r8, rdi
    r8 = t201;

    // 0x18151877f: mov rcx, r8
    rcx = v6561;

    // 0x181518782: shr rcx, 0x3c
    rcx = t202;

    // 0x181518786: mov r9, r8
    r9 = v6561;

    // 0x181518789: shr r9, 0x20
    r9 = t203;

    // 0x18151878d: shr r9, cl
    r9 = t204;

    // 0x181518790: xor r9, r8
    r9 = t205;

    // 0x181518793: imul r9, rdi
    r9 = t206;

    // 0x181518797: xor r9, qword ptr [rbp - 0xd0]
    r9 = t207;

    // 0x1815187a5: mov rcx, r9
    rcx = v6601;

    // 0x1815187a8: sub rcx, rax
    rcx = t208;

    // 0x1815187ab: sub rcx, rdx
    rcx = t209;

    // 0x1815187b8: add rdi, rcx
    rdi = t210;

    // 0x1815187c5: mov r14, qword ptr [rbp - 0x118]
    r14 = v3550;

    // 0x1815187cc: mov r9, r14
    r9 = v6649;

    // 0x1815187cf: xor r9, r8
    r9 = t211;

    // 0x1815187d2: imul r9, r8
    r9 = t212;

    // 0x1815187d6: mov rcx, r9
    rcx = v6660;

    // 0x1815187d9: shr rcx, 0x3c
    rcx = t213;

    // 0x1815187dd: mov r10, r9
    r10 = v6660;

    // 0x1815187e0: shr r10, 0x20
    r10 = t214;

    // 0x1815187e4: shr r10, cl
    r10 = t215;

    // 0x1815187e7: xor r10, r9
    r10 = t216;

    // 0x1815187ea: imul r10, r8
    r10 = t217;

    // 0x1815187ee: xor r10, qword ptr [rbp - 0xb8]
    r10 = t218;

    // 0x1815187f5: imul rdi, r13
    rdi = t219;

    // 0x1815187f9: mov r9, r13
    r9 = v6543;

    // 0x1815187fc: lea rcx, [rdx + rdi]
    rcx = t220;

    // 0x181518800: add rcx, rax
    rcx = t221;

    // 0x181518803: sub r10, rax
    r10 = t222;

    // 0x181518806: sub r10, rdx
    r10 = t223;

    // 0x181518809: sub r10, rdi
    r10 = t224;

    // 0x181518816: sub rax, rcx
    rax = t225;

    // 0x181518819: imul rax, qword ptr [rbp - 0x50]
    rax = v6749;

    // 0x18151881e: sub r10, rax
    r10 = t226;

    // 0x18151882b: add rdx, r10
    rdx = t227;

    // 0x18151882e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4996;

    // 0x181518835: add rcx, rdi
    rcx = t228;

    // 0x181518838: add rcx, rax
    rcx = t229;

    // 0x181518845: add rax, rcx
    rax = t230;

    // 0x181518848: imul rdx, qword ptr [rbp - 0x48]
    rdx = t231;

    // 0x18151884d: add rax, rdx
    rax = t232;

    // 0x18151885e: mov r13, r11
    r13 = v6499;

    // 0x181518864: mov rcx, rax
    rcx = v6834;

    // 0x18151886e: mov rax, qword ptr [rbp - 0x138]
    rax = v5022;

    // 0x1815188a5: mov rax, qword ptr [rbp - 0x78]
    rax = v6145;

    // 0x1815188a9: imul rcx, rax
    rcx = v6891;

    // 0x1815188c8: add rdx, rsi
    rdx = t233;

    // 0x1815188cb: mov rsi, rax
    rsi = v6899;

    // 0x1815188d5: or rsi, r9
    rsi = t234;

    // 0x1815188d8: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3862;

    // 0x1815188df: or rsi, r8
    rsi = t235;

    // 0x1815188e2: mov r12, r15
    r12 = v6404;

    // 0x1815188e5: or rsi, r15
    rsi = t236;

    // 0x1815188ec: imul rdx, r15
    rdx = t237;

    // 0x1815188f4: or r12, rax
    r12 = t238;

    // 0x181518915: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5009;

    // 0x18151891c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6231;

    // 0x181518920: sub rdx, rsi
    rdx = t239;

    // 0x181518923: mov rax, r12
    rax = v7024;

    // 0x181518926: imul rax, rdx
    rax = t240;

    // 0x18151892a: mov rcx, rdi
    rcx = v7042;

    // 0x181518930: add rsi, rax
    rsi = t241;

    // 0x181518933: sub rcx, rax
    rcx = t242;

    // 0x181518936: sub rdx, rax
    rdx = t243;

    // 0x181518939: imul rcx, rbx
    rcx = v7097;

    // 0x18151893d: add rsi, rcx
    rsi = t244;

    // 0x181518940: sub rdx, rcx
    rdx = t245;

    // 0x181518943: mov r11, rdx
    r11 = v7125;

    // 0x181518946: mov rdi, r14
    rdi = v6649;

    // 0x181518949: mov rax, r14
    rax = v6649;

    // 0x18151894c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6297;

    // 0x181518950: sub rax, r14
    rax = v7137;

    // 0x181518953: mov rcx, r12
    rcx = v7024;

    // 0x18151895a: or rcx, rbx
    rcx = t246;

    // 0x181518961: mov r10, rax
    r10 = v7141;

    // 0x181518964: imul r10, rcx
    r10 = t247;

    // 0x181518972: imul rdx, rdi
    rdx = t248;

    // 0x181518976: sub rdx, r14
    rdx = v7188;

    // 0x181518979: mov rbx, r14
    rbx = v7139;

    // 0x18151897c: sub rdx, r10
    rdx = t249;

    // 0x18151897f: mov rcx, r9
    rcx = v6711;

    // 0x181518982: imul rdx, r9
    rdx = t250;

    // 0x181518986: sub rax, r10
    rax = t251;

    // 0x181518989: sub rax, rdx
    rax = t252;

    // 0x18151898c: mov rdi, r8
    rdi = v6980;

    // 0x18151898f: imul rax, r8
    rax = t253;

    // 0x181518993: or rdi, r9
    rdi = t254;

    // 0x18151899d: imul r11, rdi
    r11 = t255;

    // 0x1815189a1: add r11, rsi
    r11 = t256;

    // 0x1815189a4: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2792;

    // 0x1815189ab: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6811;

    // 0x1815189c3: mov r8, qword ptr [rbp - 0x128]
    r8 = v3148;

    // 0x1815189ca: mov r14, qword ptr [rbp - 0x130]
    r14 = v5063;

    // 0x1815189d1: sub r8, r14
    r8 = t257;

    // 0x1815189db: mov r11, qword ptr [rbp - 0x48]
    r11 = v3829;

    // 0x1815189df: or rsi, r11
    rsi = v7326;

    // 0x1815189e2: imul rsi, r8
    rsi = t258;

    // 0x1815189e6: add rsi, r14
    rsi = t259;

    // 0x1815189f0: or rdi, qword ptr [rbp - 0x40]
    rdi = v3129;

    // 0x181518a01: mov r8, qword ptr [rbp - 0x80]
    r8 = v6331;

    // 0x181518a05: sub r15, r8
    r15 = v7374;

    // 0x181518a15: imul r14, r12
    r14 = t260;

    // 0x181518a19: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5048;

    // 0x181518a20: mov r13, qword ptr [rbp - 0x198]
    r13 = v5035;

    // 0x181518a27: sub r13, rsi
    r13 = t261;

    // 0x181518a2a: or rdi, rcx
    rdi = v7210;

    // 0x181518a2d: imul rdi, r13
    rdi = t262;

    // 0x181518a31: sub r13, rdi
    r13 = t263;

    // 0x181518a34: add rdi, rsi
    rdi = t264;

    // 0x181518a37: add r14, r8
    r14 = v7401;

    // 0x181518a3a: mov r15, r8
    r15 = v7381;

    // 0x181518a3d: sub r15, rdi
    r15 = t265;

    // 0x181518a40: mov r8, qword ptr [rbp - 0x50]
    r8 = v3847;

    // 0x181518a44: imul r15, r8
    r15 = v7454;

    // 0x181518a48: add rdi, r15
    rdi = t266;

    // 0x181518a4b: sub r13, r15
    r13 = t267;

    // 0x181518a4e: imul r13, r11
    r13 = t268;

    // 0x181518a52: add r13, rdi
    r13 = t269;

    // 0x181518a59: mov rdi, rcx
    rdi = v7210;

    // 0x181518a5c: mov r12, rcx
    r12 = v7210;

    // 0x181518a5f: imul rdi, rsi
    rdi = t270;

    // 0x181518a6d: imul r15, rdi
    r15 = t271;

    // 0x181518a7b: imul r13, rdi
    r13 = t272;

    // 0x181518a7f: add r15, rsi
    r15 = t273;

    // 0x181518a82: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5212;

    // 0x181518a89: sub rdi, rsi
    rdi = t274;

    // 0x181518a8c: add rdi, qword ptr [rbp - 0xd8]
    rdi = t275;

    // 0x181518a93: add rdi, r13
    rdi = t276;

    // 0x181518a96: imul rdi, r8
    rdi = v7553;

    // 0x181518a9a: add r15, rdi
    r15 = t277;

    // 0x181518a9d: sub r13, rdi
    r13 = t278;

    // 0x181518aa0: imul r13, r11
    r13 = t279;

    // 0x181518aa4: add r13, r15
    r13 = t280;

    // 0x181518aae: lea rcx, [r10 + rbx]
    rcx = v7182;

    // 0x181518ab2: add rcx, rdx
    rcx = t281;

    // 0x181518ab5: add rax, rcx
    rax = t282;

    // 0x181518ad1: imul rax, qword ptr [rbp - 0x38]
    rax = t283;

    // 0x181518ad6: add rax, qword ptr [rbp - 0x30]
    rax = t284;

    // 0x181518b09: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7024;

    // 0x181518b0d: imul r9, rbx
    r9 = t285;

    // 0x181518b11: mov rax, qword ptr [rbp - 0x138]
    rax = v5022;

    // 0x181518b18: add r9, rax
    r9 = t286;

    // 0x181518b1f: sub rax, r14
    rax = t287;

    // 0x181518b22: add rcx, rax
    rcx = t288;

    // 0x181518b25: mov rax, qword ptr [rbp - 0x108]
    rax = v4996;

    // 0x181518b2c: sub rax, r14
    rax = t289;

    // 0x181518b2f: add rax, qword ptr [rbp - 0xd0]
    rax = t290;

    // 0x181518b36: mov r11, qword ptr [rbp - 0x60]
    r11 = v6520;

    // 0x181518b3a: imul rcx, r11
    rcx = v7718;

    // 0x181518b42: sub rax, rcx
    rax = t291;

    // 0x181518b4f: add r14, rax
    r14 = t292;

    // 0x181518b52: mov rax, qword ptr [rbp - 0x140]
    rax = v5102;

    // 0x181518b59: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7162;

    // 0x181518b79: mov r15, rcx
    r15 = v7783;

    // 0x181518b84: add rdi, rcx
    rdi = v7797;

    // 0x181518b87: mov rdx, r12
    rdx = v7509;

    // 0x181518b8e: imul r14, r12
    r14 = t293;

    // 0x181518ba3: imul r10, rbx
    r10 = t294;

    // 0x181518bb1: add r13, r10
    r13 = t295;

    // 0x181518bb4: mov rax, r11
    rax = v7744;

    // 0x181518bb7: imul r13, r11
    r13 = v7846;

    // 0x181518bbb: sub r10, r13
    r10 = t296;

    // 0x181518bc8: add r12, r10
    r12 = t297;

    // 0x181518bcb: mov r11, r10
    r11 = v7860;

    // 0x181518bce: imul r12, rdx
    r12 = t298;

    // 0x181518bd2: or rdx, rax
    rdx = t299;

    // 0x181518bd5: mov r10, rax
    r10 = v7854;

    // 0x181518bd8: mov rax, qword ptr [rbp - 0x110]
    rax = v5050;

    // 0x181518bdf: imul rdx, rax
    rdx = t300;

    // 0x181518bed: imul rcx, rdx
    rcx = t301;

    // 0x181518bf1: add rcx, rax
    rcx = t302;

    // 0x181518bf4: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3550;

    // 0x181518bfb: sub rsi, rax
    rsi = t303;

    // 0x181518c08: imul rax, rdx
    rax = t304;

    // 0x181518c0c: add rsi, rax
    rsi = t305;

    // 0x181518c0f: imul rsi, r8
    rsi = v7929;

    // 0x181518c13: add rcx, rsi
    rcx = t306;

    // 0x181518c16: sub rax, rsi
    rax = t307;

    // 0x181518c19: imul rax, qword ptr [rbp - 0x48]
    rax = t308;

    // 0x181518c1e: add rax, rcx
    rax = t309;

    // 0x181518c21: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2792;

    // 0x181518c2f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5063;

    // 0x181518c36: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6197;

    // 0x181518c3d: sub rdx, rsi
    rdx = t310;

    // 0x181518c40: imul rbx, rdx
    rbx = t311;

    // 0x181518c44: mov rax, qword ptr [rbp - 0x78]
    rax = v7042;

    // 0x181518c4b: add rsi, rbx
    rsi = t312;

    // 0x181518c4e: sub rax, rbx
    rax = t313;

    // 0x181518c51: sub rdx, rbx
    rdx = t314;

    // 0x181518c54: imul rax, r10
    rax = v8016;

    // 0x181518c58: add rsi, rax
    rsi = t315;

    // 0x181518c5b: sub rdx, rax
    rdx = t316;

    // 0x181518c5e: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t317;

    // 0x181518c66: add rdx, rsi
    rdx = t318;

    // 0x181518c69: mov rax, rdx
    rax = v8056;

    // 0x181518c6c: mov rdx, r8
    rdx = v7969;

    // 0x181518c76: mov rax, qword ptr [rbp - 0x148]
    rax = v5076;

    // 0x181518c7d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6265;

    // 0x181518c87: mov r8, qword ptr [rbp - 0x38]
    r8 = v6991;

    // 0x181518c8b: imul rax, r8
    rax = t319;

    // 0x181518c8f: add rax, rcx
    rax = t320;

    // 0x181518c99: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4891;

    // 0x181518ca0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6248;

    // 0x181518ca7: sub rax, rcx
    rax = t321;

    // 0x181518caa: imul rax, r8
    rax = t322;

    // 0x181518cae: add rax, rcx
    rax = t323;

    // 0x181518cb8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5089;

    // 0x181518cbf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6280;

    // 0x181518cc6: sub rax, rcx
    rax = t324;

    // 0x181518cc9: imul rax, r8
    rax = t325;

    // 0x181518ccd: add rax, rcx
    rax = t326;

    // 0x181518ce4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5102;

    // 0x181518cfd: add r15, rax
    r15 = v8197;

    // 0x181518d00: add r15, rdi
    r15 = v7822;

    // 0x181518d03: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7797;

    // 0x181518d07: sub rsi, rdi
    rsi = v8223;

    // 0x181518d12: add rax, qword ptr [rbp - 0x20]
    rax = v6297;

    // 0x181518d1a: add rax, rsi
    rax = v8225;

    // 0x181518d1d: add rbx, rsi
    rbx = v8225;

    // 0x181518d25: add r15, rax
    r15 = v8267;

    // 0x181518d28: sub rbx, rax
    rbx = v8259;

    // 0x181518d2b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3829;

    // 0x181518d33: add rbx, r15
    rbx = v8271;

    // 0x181518d3d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v4915;

    // 0x181518d44: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6214;

    // 0x181518d4b: sub rax, rcx
    rax = t327;

    // 0x181518d4e: imul rax, r8
    rax = t328;

    // 0x181518d52: add rax, rcx
    rax = t329;

    // 0x181518d5c: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3910;

    // 0x181518d6a: mov rax, qword ptr [rbp - 0x40]
    rax = v7444;

    // 0x181518d6e: add rax, qword ptr [rbp - 0x30]
    rax = t330;

    // 0x181518d72: add r14, rax
    r14 = t331;

    // 0x181518d7c: mov rax, qword ptr [rbp - 0x70]
    rax = v6916;

    // 0x181518d80: mov r8, qword ptr [rbp - 0x68]
    r8 = v7009;

    // 0x181518d84: sub rax, r8
    rax = t332;

    // 0x181518d91: add rax, rcx
    rax = t333;

    // 0x181518d94: imul rax, r10
    rax = v8403;

    // 0x181518d98: mov rsi, rax
    rsi = v8411;

    // 0x181518d9b: mov rax, qword ptr [rbp - 0xb8]
    rax = v6901;

    // 0x181518da9: add rax, r8
    rax = t334;

    // 0x181518dac: mov rcx, rax
    rcx = v8427;

    // 0x181518db9: add rax, rcx
    rax = t335;

    // 0x181518dbc: add rax, rsi
    rax = t336;

    // 0x181518dc6: mov rax, qword ptr [rbp - 0xc8]
    rax = v6860;

    // 0x181518dcd: add rax, qword ptr [rbp - 0x28]
    rax = t337;

    // 0x181518dd8: sub r11, r12
    r11 = t338;

    // 0x181518de5: add rax, r11
    rax = t339;

    // 0x181518de8: imul rax, qword ptr [rbp - 0x50]
    rax = v8497;

    // 0x181518ded: sub r11, rax
    r11 = t340;

    // 0x181518dfa: add rcx, r11
    rcx = t341;

    // 0x181518dfd: imul rcx, rdi
    rcx = t342;

    // 0x181518e01: add r9, r13
    r9 = t343;

    // 0x181518e04: add r9, r12
    r9 = t344;

    // 0x181518e07: add r9, rax
    r9 = t345;

    // 0x181518e0a: add r9, rcx
    r9 = t346;

    // 0x181518e17: add rax, r9
    rax = t347;

    // 0x181518e1a: add rax, qword ptr [rbp - 0x18]
    rax = t348;

    // 0x181518e1e: mov r12, rdx
    r12 = v8066;

    // 0x181518e28: pop rbp
    rbp = v2057;

    // 0x1803c4827: mov rsp, r12
    rsp = v8581;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7260;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7339;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7488;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7585;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7614;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7961;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8064;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8097;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8132;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8167;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8293;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8328;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8347;

    // 0x180019c50: mov r15, r8
    r15 = v8615;

    // 0x180019c53: mov rbp, rdx
    rbp = v8625;

    // 0x180019c56: mov rsi, rcx
    rsi = v8623;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6388;

    // 0x180019c6b: mov rdi, r9
    rdi = v8637;

    // 0x180019c6e: imul rdi, rdx
    rdi = t349;

    // 0x180019c72: mov r8, rdi
    r8 = v8803;

    // 0x180019c75: shr r8, 0x20
    r8 = t350;

    // 0x180019c79: mov rcx, rdi
    rcx = v8803;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t351;

    // 0x180019c80: shr r8, cl
    r8 = t352;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8842;

    // 0x180019c97: sub rcx, r12
    rcx = v8844;

    // 0x180019ca3: xor rdi, r8
    rdi = t353;

    // 0x180019ca6: imul rdi, rdx
    rdi = t354;

    // 0x180019caa: xor rdi, r9
    rdi = t355;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8840;

    // 0x180019cb8: sub rcx, r13
    rcx = v8894;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8797;

    // 0x180019cc4: sub rax, r13
    rax = v8842;

    // 0x180019cd1: imul rcx, rdi
    rcx = t356;

    // 0x180019cdf: xor r15, rcx
    r15 = t357;

    // 0x180019ce7: mov rbp, rax
    rbp = v8917;

    // 0x180019cea: mov ecx, r15d
    rcx = t358;

    // 0x180019cfa: imul rcx, rdi
    rcx = t359;

    // 0x180019d08: xor rdx, rcx
    rdx = t360;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8971;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8978;

    // 0x180019d11: add rbp, rax
    rbp = v8917;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v8915;

    // 0x180019d23: cmova rbp, rdx
    rbp = t361;

    // 0x180019d31: imul rax, rdi
    rax = t362;

    // 0x180019d44: xor rcx, r9
    rcx = t363;

    // 0x180019d47: xor rcx, rax
    rcx = t364;

    // 0x180019d54: imul rax, rdi
    rax = t365;

    // 0x180019d5f: sub r8, rax
    r8 = t366;

    // 0x180019d62: mov rdx, rbp
    rdx = v9024;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee7f = t374;
    *(uint8_t*)0x7fff001fee7e = t375;
    *(uint8_t*)0x7fff001fee7d = t376;
    *(uint8_t*)0x7fff001fee7c = t377;
    *(uint8_t*)0x7fff001fee7b = t378;
    *(uint8_t*)0x7fff001fee7a = t379;
    *(uint8_t*)0x7fff001fee79 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001feebf = t388;
    *(uint8_t*)0x7fff001feebe = t389;
    *(uint8_t*)0x7fff001feebd = t390;
    *(uint8_t*)0x7fff001feebc = t391;
    *(uint8_t*)0x7fff001feebb = t392;
    *(uint8_t*)0x7fff001feeba = t393;
    *(uint8_t*)0x7fff001feeb9 = t394;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t395;
    *(uint8_t*)0x7fff001feec6 = t396;
    *(uint8_t*)0x7fff001feec5 = t397;
    *(uint8_t*)0x7fff001feec4 = t398;
    *(uint8_t*)0x7fff001feec3 = t399;
    *(uint8_t*)0x7fff001feec2 = t400;
    *(uint8_t*)0x7fff001feec1 = t401;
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
    *(uint8_t*)0x7fff001feee7 = t402;
    *(uint8_t*)0x7fff001feee6 = t403;
    *(uint8_t*)0x7fff001feee5 = t404;
    *(uint8_t*)0x7fff001feee4 = t405;
    *(uint8_t*)0x7fff001feee3 = t406;
    *(uint8_t*)0x7fff001feee2 = t407;
    *(uint8_t*)0x7fff001feee1 = t408;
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
    *(uint8_t*)0x7fff001feeff = t409;
    *(uint8_t*)0x7fff001feefe = t410;
    *(uint8_t*)0x7fff001feefd = t411;
    *(uint8_t*)0x7fff001feefc = t412;
    *(uint8_t*)0x7fff001feefb = t413;
    *(uint8_t*)0x7fff001feefa = t414;
    *(uint8_t*)0x7fff001feef9 = t415;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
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
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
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
    *(uint8_t*)0x7fff001fef7f = t437;
    *(uint8_t*)0x7fff001fef7e = t438;
    *(uint8_t*)0x7fff001fef7d = t439;
    *(uint8_t*)0x7fff001fef7c = t440;
    *(uint8_t*)0x7fff001fef7b = t441;
    *(uint8_t*)0x7fff001fef7a = t442;
    *(uint8_t*)0x7fff001fef79 = t443;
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
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180398679: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bda731: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bda742: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181517b5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181517b71: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x181517b9a: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x6f65000;

    // 0x181517bad: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x181517bbc: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x17b8c34;

    // 0x181517bbf: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xa8;

    // 0x181517bda: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x181517bde: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181517bfb: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v2979;

    // 0x181517c0e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0x41;
    *(uint8_t*)0x7fff001fed45 = 0x4;
    *(uint8_t*)0x7fff001fed44 = 0x32;
    *(uint8_t*)0x7fff001fed43 = 0xfb;
    *(uint8_t*)0x7fff001fed42 = 0x38;
    *(uint8_t*)0x7fff001fed41 = 0x54;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x181517c15: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x93e65ef54ac105aa;

    // 0x181517c1b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3025;

    // 0x181517c39: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3049;

    // 0x181517c4e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3078;

    // 0x181517c61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x145aeddd3b1edce0;

    // 0x181517c73: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4c51c14fe4f8f347;

    // 0x181517c79: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3129;

    // 0x181517cef: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t451;
    *(uint8_t*)0x7fff001fedfe = t452;
    *(uint8_t*)0x7fff001fedfd = t453;
    *(uint8_t*)0x7fff001fedfc = t454;
    *(uint8_t*)0x7fff001fedfb = t455;
    *(uint8_t*)0x7fff001fedfa = t456;
    *(uint8_t*)0x7fff001fedf9 = t457;
    *(uint64_t*)0x7fff001fedf8 = v3264;

    // 0x181517d04: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t458;
    *(uint8_t*)0x7fff001fed0e = t459;
    *(uint8_t*)0x7fff001fed0d = t460;
    *(uint8_t*)0x7fff001fed0c = t461;
    *(uint8_t*)0x7fff001fed0b = t462;
    *(uint8_t*)0x7fff001fed0a = t463;
    *(uint8_t*)0x7fff001fed09 = t464;
    *(uint64_t*)0x7fff001fed08 = v3148;

    // 0x181517d2d: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t465;
    *(uint8_t*)0x7fff001fed66 = t466;
    *(uint8_t*)0x7fff001fed65 = t467;
    *(uint8_t*)0x7fff001fed64 = t468;
    *(uint8_t*)0x7fff001fed63 = t469;
    *(uint8_t*)0x7fff001fed62 = t470;
    *(uint8_t*)0x7fff001fed61 = t471;
    *(uint64_t*)0x7fff001fed60 = v3244;

    // 0x181517d43: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t472;
    *(uint8_t*)0x7fff001fed6e = t473;
    *(uint8_t*)0x7fff001fed6d = t474;
    *(uint8_t*)0x7fff001fed6c = t475;
    *(uint8_t*)0x7fff001fed6b = t476;
    *(uint8_t*)0x7fff001fed6a = t477;
    *(uint8_t*)0x7fff001fed69 = t478;
    *(uint64_t*)0x7fff001fed68 = v3373;

    // 0x181517d8b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t479;
    *(uint8_t*)0x7fff001fed76 = t480;
    *(uint8_t*)0x7fff001fed75 = t481;
    *(uint8_t*)0x7fff001fed74 = t482;
    *(uint8_t*)0x7fff001fed73 = t483;
    *(uint8_t*)0x7fff001fed72 = t484;
    *(uint8_t*)0x7fff001fed71 = t485;
    *(uint64_t*)0x7fff001fed70 = v3460;

    // 0x181517d9d: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x181517e1f: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t486;
    *(uint8_t*)0x7fff001fed1e = t487;
    *(uint8_t*)0x7fff001fed1d = t488;
    *(uint8_t*)0x7fff001fed1c = t489;
    *(uint8_t*)0x7fff001fed1b = t490;
    *(uint8_t*)0x7fff001fed1a = t491;
    *(uint8_t*)0x7fff001fed19 = t492;
    *(uint64_t*)0x7fff001fed18 = v3550;

    // 0x181517e48: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v3542;

    // 0x181517e9b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3110;

    // 0x181517eba: and r8d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x181517ebd: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t501;
    *(uint8_t*)0x7fff001fedee = t502;
    *(uint8_t*)0x7fff001feded = t503;
    *(uint8_t*)0x7fff001fedec = t504;
    *(uint8_t*)0x7fff001fedeb = t505;
    *(uint8_t*)0x7fff001fedea = t506;
    *(uint8_t*)0x7fff001fede9 = t507;
    *(uint64_t*)0x7fff001fede8 = v3829;

    // 0x181517ec4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3847;

    // 0x181517ece: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t508;
    *(uint8_t*)0x7fff001fed4e = t509;
    *(uint8_t*)0x7fff001fed4d = t510;
    *(uint8_t*)0x7fff001fed4c = t511;
    *(uint8_t*)0x7fff001fed4b = t512;
    *(uint8_t*)0x7fff001fed4a = t513;
    *(uint8_t*)0x7fff001fed49 = t514;
    *(uint64_t*)0x7fff001fed48 = v3862;

    // 0x181517eff: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3910;

    // 0x181517f1e: cmp esi, eax
    *(bytes<0>*)<sym> = 0x6f65000;

    // 0x181517f33: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x17b8c34;

    // 0x181517f57: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4024;

    // 0x181517f73: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4056;

    // 0x181517f88: cmp edi, eax
    *(bytes<0>*)<sym> = 0x6f65000;

    // 0x181517f9d: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x17b8c34;

    // 0x181517fb3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4162;

    // 0x181517fc7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4192;

    // 0x181517fe1: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x2c8;

    // 0x181518000: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181518019: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4301;

    // 0x18151802a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4331;

    // 0x181518045: cmp esi, eax
    *(bytes<0>*)<sym> = 0x6f65000;

    // 0x18151805a: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x17b8c34;

    // 0x181518071: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4441;

    // 0x181518082: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4471;

    // 0x181518097: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x6f65000;

    // 0x1815180ac: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x17b8c34;

    // 0x1815180c3: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4579;

    // 0x1815180d4: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x57;
    *(uint8_t*)0x7fff001fecb6 = 0xb4;
    *(uint8_t*)0x7fff001fecb5 = 0xa3;
    *(uint8_t*)0x7fff001fecb4 = 0x9d;
    *(uint8_t*)0x7fff001fecb3 = 0x59;
    *(uint8_t*)0x7fff001fecb2 = 0x29;
    *(uint8_t*)0x7fff001fecb1 = 0x9a;
    *(uint64_t*)0x7fff001fecb0 = v4609;

    // 0x1815180e9: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x6f65000;

    // 0x1815180ff: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x17b8c34;

    // 0x181518126: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x57;
    *(uint8_t*)0x7fff001fecbe = 0xb4;
    *(uint8_t*)0x7fff001fecbd = 0xa3;
    *(uint8_t*)0x7fff001fecbc = 0x9d;
    *(uint8_t*)0x7fff001fecbb = 0x59;
    *(uint8_t*)0x7fff001fecba = 0x29;
    *(uint8_t*)0x7fff001fecb9 = 0x9a;
    *(uint64_t*)0x7fff001fecb8 = v4736;

    // 0x18151813d: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x2e8;

    // 0x181518150: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181518171: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x57;
    *(uint8_t*)0x7fff001fecc6 = 0xb4;
    *(uint8_t*)0x7fff001fecc5 = 0xa3;
    *(uint8_t*)0x7fff001fecc4 = 0x9d;
    *(uint8_t*)0x7fff001fecc3 = 0x59;
    *(uint8_t*)0x7fff001fecc2 = 0x29;
    *(uint8_t*)0x7fff001fecc1 = 0x9a;
    *(uint64_t*)0x7fff001fecc0 = v4856;

    // 0x18151818c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x145aeddd3b1edcdf;

    // 0x18151818f: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815181a1: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t515;
    *(uint8_t*)0x7fff001fec8e = t516;
    *(uint8_t*)0x7fff001fec8d = t517;
    *(uint8_t*)0x7fff001fec8c = t518;
    *(uint8_t*)0x7fff001fec8b = t519;
    *(uint8_t*)0x7fff001fec8a = t520;
    *(uint8_t*)0x7fff001fec89 = t521;
    *(uint64_t*)0x7fff001fec88 = v4891;

    // 0x1815181bf: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t522;
    *(uint8_t*)0x7fff001fec86 = t523;
    *(uint8_t*)0x7fff001fec85 = t524;
    *(uint8_t*)0x7fff001fec84 = t525;
    *(uint8_t*)0x7fff001fec83 = t526;
    *(uint8_t*)0x7fff001fec82 = t527;
    *(uint8_t*)0x7fff001fec81 = t528;
    *(uint64_t*)0x7fff001fec80 = v4915;

    // 0x1815181e3: add r13d, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x1815181e8: cmp rdx, rax
    *(bytes<0>*)<sym> = t530;

    // 0x1815181f1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0x5;
    *(uint8_t*)0x7fff001fed2d = 0x26;
    *(uint8_t*)0x7fff001fed2c = 0x43;
    *(uint8_t*)0x7fff001fed2b = 0x19;
    *(uint8_t*)0x7fff001fed2a = 0xc9;
    *(uint8_t*)0x7fff001fed29 = 0x26;
    *(uint64_t*)0x7fff001fed28 = v4996;

    // 0x1815181fc: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t531;
    *(uint8_t*)0x7fff001feca6 = t532;
    *(uint8_t*)0x7fff001feca5 = t533;
    *(uint8_t*)0x7fff001feca4 = t534;
    *(uint8_t*)0x7fff001feca3 = t535;
    *(uint8_t*)0x7fff001feca2 = t536;
    *(uint8_t*)0x7fff001feca1 = t537;
    *(uint64_t*)0x7fff001feca0 = v5009;

    // 0x181518207: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v5022;

    // 0x181518212: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t538;
    *(uint8_t*)0x7fff001fec9e = t539;
    *(uint8_t*)0x7fff001fec9d = t540;
    *(uint8_t*)0x7fff001fec9c = t541;
    *(uint8_t*)0x7fff001fec9b = t542;
    *(uint8_t*)0x7fff001fec9a = t543;
    *(uint8_t*)0x7fff001fec99 = t544;
    *(uint64_t*)0x7fff001fec98 = v5035;

    // 0x181518227: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t545;
    *(uint8_t*)0x7fff001fed26 = t546;
    *(uint8_t*)0x7fff001fed25 = t547;
    *(uint8_t*)0x7fff001fed24 = t548;
    *(uint8_t*)0x7fff001fed23 = t549;
    *(uint8_t*)0x7fff001fed22 = t550;
    *(uint8_t*)0x7fff001fed21 = t551;
    *(uint64_t*)0x7fff001fed20 = v5050;

    // 0x181518235: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t552;
    *(uint8_t*)0x7fff001fed06 = t553;
    *(uint8_t*)0x7fff001fed05 = t554;
    *(uint8_t*)0x7fff001fed04 = t555;
    *(uint8_t*)0x7fff001fed03 = t556;
    *(uint8_t*)0x7fff001fed02 = t557;
    *(uint8_t*)0x7fff001fed01 = t558;
    *(uint64_t*)0x7fff001fed00 = v5063;

    // 0x181518243: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v5076;

    // 0x181518251: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t559;
    *(uint8_t*)0x7fff001fec96 = t560;
    *(uint8_t*)0x7fff001fec95 = t561;
    *(uint8_t*)0x7fff001fec94 = t562;
    *(uint8_t*)0x7fff001fec93 = t563;
    *(uint8_t*)0x7fff001fec92 = t564;
    *(uint8_t*)0x7fff001fec91 = t565;
    *(uint64_t*)0x7fff001fec90 = v5089;

    // 0x18151825f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5102;

    // 0x18151827b: mov qword ptr [r14 + rsi], rdx
    *(uint8_t*)0x7fff001fed37 = 0xb4;
    *(uint8_t*)0x7fff001fed36 = 0xa0;
    *(uint8_t*)0x7fff001fed35 = 0x4d;
    *(uint8_t*)0x7fff001fed34 = 0x46;
    *(uint8_t*)0x7fff001fed33 = 0x9c;
    *(uint8_t*)0x7fff001fed32 = 0x61;
    *(uint8_t*)0x7fff001fed31 = 0x8d;
    *(uint64_t*)0x7fff001fed30 = v5115;

    // 0x18151827f: cmp r11, rax
    *(bytes<0>*)<sym> = t566;

    // 0x181518282: adc ecx, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x1815182ad: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xe8;
    *(uint8_t*)0x7fff001fed5e = 0x43;
    *(uint8_t*)0x7fff001fed5d = 0x1b;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x12;
    *(uint8_t*)0x7fff001fed5a = 0x6b;
    *(uint8_t*)0x7fff001fed59 = 0x42;
    *(uint64_t*)0x7fff001fed58 = v5188;

    // 0x1815182c8: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x17;
    *(uint8_t*)0x7fff001fed56 = 0xbd;
    *(uint8_t*)0x7fff001fed55 = 0x64;
    *(uint8_t*)0x7fff001fed54 = 0x56;
    *(uint8_t*)0x7fff001fed53 = 0xed;
    *(uint8_t*)0x7fff001fed52 = 0xb4;
    *(uint8_t*)0x7fff001fed51 = 0xad;
    *(uint64_t*)0x7fff001fed50 = v5212;

    // 0x1815182e0: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3;
    *(uint64_t*)0x7fff001fecc8 = v5249;

    // 0x1815182fa: cmp r10d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x2f0;

    // 0x18151830c: cmp eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18151833b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x57;
    *(uint8_t*)0x7fff001fecd6 = 0xb4;
    *(uint8_t*)0x7fff001fecd5 = 0xa3;
    *(uint8_t*)0x7fff001fecd4 = 0x9d;
    *(uint8_t*)0x7fff001fecd3 = 0x59;
    *(uint8_t*)0x7fff001fecd2 = 0x29;
    *(uint8_t*)0x7fff001fecd1 = 0x9a;
    *(uint64_t*)0x7fff001fecd0 = v5367;

    // 0x18151838c: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3;
    *(uint64_t*)0x7fff001fece0 = v5464;

    // 0x181518397: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x2;
    *(uint64_t*)0x7fff001fecd8 = v5479;

    // 0x18151844f: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t568;
    *(uint8_t*)0x7fff001fecae = t569;
    *(uint8_t*)0x7fff001fecad = t570;
    *(uint8_t*)0x7fff001fecac = t571;
    *(uint8_t*)0x7fff001fecab = t572;
    *(uint8_t*)0x7fff001fecaa = t573;
    *(uint8_t*)0x7fff001feca9 = t574;
    *(uint64_t*)0x7fff001feca8 = v5048;

    // 0x1815184c3: cmp r12, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x1815184ce: and ecx, eax
    *(bytes<0>*)<sym> = t576;

    // 0x1815184d4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t577;
    *(uint8_t*)0x7fff001fee0e = t578;
    *(uint8_t*)0x7fff001fee0d = t579;
    *(uint8_t*)0x7fff001fee0c = t580;
    *(uint8_t*)0x7fff001fee0b = t581;
    *(uint8_t*)0x7fff001fee0a = t582;
    *(uint8_t*)0x7fff001fee09 = t583;
    *(uint64_t*)0x7fff001fee08 = v5852;

    // 0x1815185da: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6145;

    // 0x18151860a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0x4d;
    *(uint8_t*)0x7fff001feda4 = 0x46;
    *(uint8_t*)0x7fff001feda3 = 0x9c;
    *(uint8_t*)0x7fff001feda2 = 0x61;
    *(uint8_t*)0x7fff001feda1 = 0x8d;
    *(uint64_t*)0x7fff001feda0 = v6197;

    // 0x181518623: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb4;
    *(uint8_t*)0x7fff001fed86 = 0xa0;
    *(uint8_t*)0x7fff001fed85 = 0x4d;
    *(uint8_t*)0x7fff001fed84 = 0x46;
    *(uint8_t*)0x7fff001fed83 = 0x9c;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0x8d;
    *(uint64_t*)0x7fff001fed80 = v6214;

    // 0x181518636: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6231;

    // 0x181518646: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0xa0;
    *(uint8_t*)0x7fff001fed95 = 0x4d;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0x9c;
    *(uint8_t*)0x7fff001fed92 = 0x61;
    *(uint8_t*)0x7fff001fed91 = 0x8d;
    *(uint64_t*)0x7fff001fed90 = v6248;

    // 0x18151865c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0xa0;
    *(uint8_t*)0x7fff001fed9d = 0x4d;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0x61;
    *(uint8_t*)0x7fff001fed99 = 0x8d;
    *(uint64_t*)0x7fff001fed98 = v6265;

    // 0x18151866e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0xa0;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x46;
    *(uint8_t*)0x7fff001fed8b = 0x9c;
    *(uint8_t*)0x7fff001fed8a = 0x61;
    *(uint8_t*)0x7fff001fed89 = 0x8d;
    *(uint64_t*)0x7fff001fed88 = v6280;

    // 0x181518684: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6297;

    // 0x181518696: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v6297;

    // 0x1815186b0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6331;

    // 0x1815186ed: mov qword ptr [r9 + r11], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v6388;

    // 0x1815186f1: and r15d, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x181518724: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c51c14fe4f8f348;

    // 0x181518764: and r13d, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x18151879e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t586;
    *(uint8_t*)0x7fff001fed66 = t587;
    *(uint8_t*)0x7fff001fed65 = t588;
    *(uint8_t*)0x7fff001fed64 = t589;
    *(uint8_t*)0x7fff001fed63 = t590;
    *(uint8_t*)0x7fff001fed62 = t591;
    *(uint8_t*)0x7fff001fed61 = t592;
    *(uint64_t*)0x7fff001fed60 = v6601;

    // 0x181518850: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t593;
    *(uint8_t*)0x7fff001fee1e = t594;
    *(uint8_t*)0x7fff001fee1d = t595;
    *(uint8_t*)0x7fff001fee1c = t596;
    *(uint8_t*)0x7fff001fee1b = t597;
    *(uint8_t*)0x7fff001fee1a = t598;
    *(uint8_t*)0x7fff001fee19 = t599;
    *(uint64_t*)0x7fff001fee18 = v6811;

    // 0x181518867: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0x69;
    *(uint8_t*)0x7fff001fed75 = 0x42;
    *(uint8_t*)0x7fff001fed74 = 0x7;
    *(uint8_t*)0x7fff001fed73 = 0xa2;
    *(uint8_t*)0x7fff001fed72 = 0xa4;
    *(uint8_t*)0x7fff001fed71 = 0xf6;
    *(uint64_t*)0x7fff001fed70 = v6834;

    // 0x181518886: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x80;
    *(uint8_t*)0x7fff001fed6a = 0x3e;
    *(uint8_t*)0x7fff001fed69 = 0xf7;
    *(uint64_t*)0x7fff001fed68 = v6860;

    // 0x1815188ad: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5a;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0x4b;
    *(uint8_t*)0x7fff001fed7c = 0x78;
    *(uint8_t*)0x7fff001fed7b = 0xa4;
    *(uint8_t*)0x7fff001fed7a = 0xa2;
    *(uint8_t*)0x7fff001fed79 = 0x34;
    *(uint64_t*)0x7fff001fed78 = v6901;

    // 0x1815188b7: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xda;
    *(uint8_t*)0x7fff001fedc6 = 0xfb;
    *(uint8_t*)0x7fff001fedc5 = 0x98;
    *(uint8_t*)0x7fff001fedc4 = 0xc4;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0xb1;
    *(uint64_t*)0x7fff001fedc0 = v6916;

    // 0x1815188ce: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6520;

    // 0x1815188e8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t600;
    *(uint8_t*)0x7fff001fedfe = t601;
    *(uint8_t*)0x7fff001fedfd = t602;
    *(uint8_t*)0x7fff001fedfc = t603;
    *(uint8_t*)0x7fff001fedfb = t604;
    *(uint8_t*)0x7fff001fedfa = t605;
    *(uint8_t*)0x7fff001fedf9 = t606;
    *(uint64_t*)0x7fff001fedf8 = v6991;

    // 0x1815188f0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t607;
    *(uint8_t*)0x7fff001fedce = t608;
    *(uint8_t*)0x7fff001fedcd = t609;
    *(uint8_t*)0x7fff001fedcc = t610;
    *(uint8_t*)0x7fff001fedcb = t611;
    *(uint8_t*)0x7fff001fedca = t612;
    *(uint8_t*)0x7fff001fedc9 = t613;
    *(uint64_t*)0x7fff001fedc8 = v7009;

    // 0x181518911: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x33;
    *(uint8_t*)0x7fff001fedbe = 0x5f;
    *(uint8_t*)0x7fff001fedbd = 0xfb;
    *(uint8_t*)0x7fff001fedbc = 0x3a;
    *(uint8_t*)0x7fff001fedbb = 0xee;
    *(uint8_t*)0x7fff001fedba = 0xcb;
    *(uint8_t*)0x7fff001fedb9 = 0x4f;
    *(uint64_t*)0x7fff001fedb8 = v7042;

    // 0x181518956: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v7024;

    // 0x18151895d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v7162;

    // 0x181518996: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t628;
    *(uint8_t*)0x7fff001fed4e = t629;
    *(uint8_t*)0x7fff001fed4d = t630;
    *(uint8_t*)0x7fff001fed4c = t631;
    *(uint8_t*)0x7fff001fed4b = t632;
    *(uint8_t*)0x7fff001fed4a = t633;
    *(uint8_t*)0x7fff001fed49 = t634;
    *(uint64_t*)0x7fff001fed48 = v7238;

    // 0x1815189af: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = t635;
    *(uint8_t*)0x7fff001fee46 = t636;
    *(uint8_t*)0x7fff001fee45 = t637;
    *(uint8_t*)0x7fff001fee44 = t638;
    *(uint8_t*)0x7fff001fee43 = t639;
    *(uint8_t*)0x7fff001fee42 = t640;
    *(uint8_t*)0x7fff001fee41 = t641;
    *(uint64_t*)0x7fff001fee40 = v7270;

    // 0x1815189b2: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t642;
    *(uint8_t*)0x7fff001fee4e = t643;
    *(uint8_t*)0x7fff001fee4d = t644;
    *(uint8_t*)0x7fff001fee4c = t645;
    *(uint8_t*)0x7fff001fee4b = t646;
    *(uint8_t*)0x7fff001fee4a = t647;
    *(uint8_t*)0x7fff001fee49 = t648;
    *(uint64_t*)0x7fff001fee48 = v7260;

    // 0x1815189e9: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t649;
    *(uint8_t*)0x7fff001fee7e = t650;
    *(uint8_t*)0x7fff001fee7d = t651;
    *(uint8_t*)0x7fff001fee7c = t652;
    *(uint8_t*)0x7fff001fee7b = t653;
    *(uint8_t*)0x7fff001fee7a = t654;
    *(uint8_t*)0x7fff001fee79 = t655;
    *(uint64_t*)0x7fff001fee78 = v7339;

    // 0x181518a55: mov qword ptr [r9 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t656;
    *(uint8_t*)0x7fff001feebe = t657;
    *(uint8_t*)0x7fff001feebd = t658;
    *(uint8_t*)0x7fff001feebc = t659;
    *(uint8_t*)0x7fff001feebb = t660;
    *(uint8_t*)0x7fff001feeba = t661;
    *(uint8_t*)0x7fff001feeb9 = t662;
    *(uint64_t*)0x7fff001feeb8 = v7488;

    // 0x181518aa7: mov qword ptr [r9 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t663;
    *(uint8_t*)0x7fff001feec6 = t664;
    *(uint8_t*)0x7fff001feec5 = t665;
    *(uint8_t*)0x7fff001feec4 = t666;
    *(uint8_t*)0x7fff001feec3 = t667;
    *(uint8_t*)0x7fff001feec2 = t668;
    *(uint8_t*)0x7fff001feec1 = t669;
    *(uint64_t*)0x7fff001feec0 = v7585;

    // 0x181518ab8: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t670;
    *(uint8_t*)0x7fff001feefe = t671;
    *(uint8_t*)0x7fff001feefd = t672;
    *(uint8_t*)0x7fff001feefc = t673;
    *(uint8_t*)0x7fff001feefb = t674;
    *(uint8_t*)0x7fff001feefa = t675;
    *(uint8_t*)0x7fff001feef9 = t676;
    *(uint64_t*)0x7fff001feef8 = v7614;

    // 0x181518ada: mov qword ptr [r9 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t677;
    *(uint8_t*)0x7fff001fef06 = t678;
    *(uint8_t*)0x7fff001fef05 = t679;
    *(uint8_t*)0x7fff001fef04 = t680;
    *(uint8_t*)0x7fff001fef03 = t681;
    *(uint8_t*)0x7fff001fef02 = t682;
    *(uint8_t*)0x7fff001fef01 = t683;
    *(uint64_t*)0x7fff001fef00 = v7643;

    // 0x181518b1b: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t684;
    *(uint8_t*)0x7fff001fedf6 = t685;
    *(uint8_t*)0x7fff001fedf5 = t686;
    *(uint8_t*)0x7fff001fedf4 = t687;
    *(uint8_t*)0x7fff001fedf3 = t688;
    *(uint8_t*)0x7fff001fedf2 = t689;
    *(uint8_t*)0x7fff001fedf1 = t690;
    *(uint64_t*)0x7fff001fedf0 = v7444;

    // 0x181518b3e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t691;
    *(uint8_t*)0x7fff001fee06 = t692;
    *(uint8_t*)0x7fff001fee05 = t693;
    *(uint8_t*)0x7fff001fee04 = t694;
    *(uint8_t*)0x7fff001fee03 = t695;
    *(uint8_t*)0x7fff001fee02 = t696;
    *(uint8_t*)0x7fff001fee01 = t697;
    *(uint64_t*)0x7fff001fee00 = v7746;

    // 0x181518b80: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7797;

    // 0x181518c28: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t698;
    *(uint8_t*)0x7fff001fef0e = t699;
    *(uint8_t*)0x7fff001fef0d = t700;
    *(uint8_t*)0x7fff001fef0c = t701;
    *(uint8_t*)0x7fff001fef0b = t702;
    *(uint8_t*)0x7fff001fef0a = t703;
    *(uint8_t*)0x7fff001fef09 = t704;
    *(uint64_t*)0x7fff001fef08 = v7961;

    // 0x181518c6f: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v8064;

    // 0x181518c92: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t712;
    *(uint8_t*)0x7fff001fef3e = t713;
    *(uint8_t*)0x7fff001fef3d = t714;
    *(uint8_t*)0x7fff001fef3c = t715;
    *(uint8_t*)0x7fff001fef3b = t716;
    *(uint8_t*)0x7fff001fef3a = t717;
    *(uint8_t*)0x7fff001fef39 = t718;
    *(uint64_t*)0x7fff001fef38 = v8097;

    // 0x181518cb1: mov qword ptr [rdx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t719;
    *(uint8_t*)0x7fff001fef66 = t720;
    *(uint8_t*)0x7fff001fef65 = t721;
    *(uint8_t*)0x7fff001fef64 = t722;
    *(uint8_t*)0x7fff001fef63 = t723;
    *(uint8_t*)0x7fff001fef62 = t724;
    *(uint8_t*)0x7fff001fef61 = t725;
    *(uint64_t*)0x7fff001fef60 = v8132;

    // 0x181518cd0: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t726;
    *(uint8_t*)0x7fff001fef7e = t727;
    *(uint8_t*)0x7fff001fef7d = t728;
    *(uint8_t*)0x7fff001fef7c = t729;
    *(uint8_t*)0x7fff001fef7b = t730;
    *(uint8_t*)0x7fff001fef7a = t731;
    *(uint8_t*)0x7fff001fef79 = t732;
    *(uint64_t*)0x7fff001fef78 = v8167;

    // 0x181518d36: mov qword ptr [rdx + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v8293;

    // 0x181518d55: mov qword ptr [rdx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t733;
    *(uint8_t*)0x7fff001fefbe = t734;
    *(uint8_t*)0x7fff001fefbd = t735;
    *(uint8_t*)0x7fff001fefbc = t736;
    *(uint8_t*)0x7fff001fefbb = t737;
    *(uint8_t*)0x7fff001fefba = t738;
    *(uint8_t*)0x7fff001fefb9 = t739;
    *(uint64_t*)0x7fff001fefb8 = v8328;

    // 0x181518d63: mov qword ptr [rdx + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8347;

    // 0x181518d75: mov qword ptr [rdx + 0x198], r14
    *(uint8_t*)0x7fff001fefdf = t740;
    *(uint8_t*)0x7fff001fefde = t741;
    *(uint8_t*)0x7fff001fefdd = t742;
    *(uint8_t*)0x7fff001fefdc = t743;
    *(uint8_t*)0x7fff001fefdb = t744;
    *(uint8_t*)0x7fff001fefda = t745;
    *(uint8_t*)0x7fff001fefd9 = t746;
    *(uint64_t*)0x7fff001fefd8 = v8370;

    // 0x181518dbf: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t747;
    *(uint8_t*)0x7fff001fefe6 = t748;
    *(uint8_t*)0x7fff001fefe5 = t749;
    *(uint8_t*)0x7fff001fefe4 = t750;
    *(uint8_t*)0x7fff001fefe3 = t751;
    *(uint8_t*)0x7fff001fefe2 = t752;
    *(uint8_t*)0x7fff001fefe1 = t753;
    *(uint64_t*)0x7fff001fefe0 = v8447;

    // 0x181518dd1: mov qword ptr [rdx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t754;
    *(uint8_t*)0x7fff001fefee = t755;
    *(uint8_t*)0x7fff001fefed = t756;
    *(uint8_t*)0x7fff001fefec = t757;
    *(uint8_t*)0x7fff001fefeb = t758;
    *(uint8_t*)0x7fff001fefea = t759;
    *(uint8_t*)0x7fff001fefe9 = t760;
    *(uint64_t*)0x7fff001fefe8 = v8468;

    // 0x1803c482a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1803c482f;

    // 0x1803c4837: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x48;
    *(uint64_t*)0x7fff001feff8 = 0x1803c483c;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t761;
    *(uint8_t*)0x7fff001feff6 = t762;
    *(uint8_t*)0x7fff001feff5 = t763;
    *(uint8_t*)0x7fff001feff4 = t764;
    *(uint8_t*)0x7fff001feff3 = t765;
    *(uint8_t*)0x7fff001feff2 = t766;
    *(uint8_t*)0x7fff001feff1 = t767;
    *(uint64_t*)0x7fff001feff0 = v8631;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t768;
    *(uint8_t*)0x7fff001fefee = t769;
    *(uint8_t*)0x7fff001fefed = t770;
    *(uint8_t*)0x7fff001fefec = t771;
    *(uint8_t*)0x7fff001fefeb = t772;
    *(uint8_t*)0x7fff001fefea = t773;
    *(uint8_t*)0x7fff001fefe9 = t774;
    *(uint64_t*)0x7fff001fefe8 = v8635;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t775;
    *(uint8_t*)0x7fff001fefe6 = t776;
    *(uint8_t*)0x7fff001fefe5 = t777;
    *(uint8_t*)0x7fff001fefe4 = t778;
    *(uint8_t*)0x7fff001fefe3 = t779;
    *(uint8_t*)0x7fff001fefe2 = t780;
    *(uint8_t*)0x7fff001fefe1 = t781;
    *(uint64_t*)0x7fff001fefe0 = v8655;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t782;
    *(uint8_t*)0x7fff001fefde = t783;
    *(uint8_t*)0x7fff001fefdd = t784;
    *(uint8_t*)0x7fff001fefdc = t785;
    *(uint8_t*)0x7fff001fefdb = t786;
    *(uint8_t*)0x7fff001fefda = t787;
    *(uint8_t*)0x7fff001fefd9 = t788;
    *(uint64_t*)0x7fff001fefd8 = v8645;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t789;
    *(uint8_t*)0x7fff001fefd6 = t790;
    *(uint8_t*)0x7fff001fefd5 = t791;
    *(uint8_t*)0x7fff001fefd4 = t792;
    *(uint8_t*)0x7fff001fefd3 = t793;
    *(uint8_t*)0x7fff001fefd2 = t794;
    *(uint8_t*)0x7fff001fefd1 = t795;
    *(uint64_t*)0x7fff001fefd0 = v8651;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t796;
    *(uint8_t*)0x7fff001fefce = t797;
    *(uint8_t*)0x7fff001fefcd = t798;
    *(uint8_t*)0x7fff001fefcc = t799;
    *(uint8_t*)0x7fff001fefcb = t800;
    *(uint8_t*)0x7fff001fefca = t801;
    *(uint8_t*)0x7fff001fefc9 = t802;
    *(uint64_t*)0x7fff001fefc8 = v8609;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t803;
    *(uint8_t*)0x7fff001fefc6 = t804;
    *(uint8_t*)0x7fff001fefc5 = t805;
    *(uint8_t*)0x7fff001fefc4 = t806;
    *(uint8_t*)0x7fff001fefc3 = t807;
    *(uint8_t*)0x7fff001fefc2 = t808;
    *(uint8_t*)0x7fff001fefc1 = t809;
    *(uint64_t*)0x7fff001fefc0 = v8665;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t810;
    *(uint8_t*)0x7fff001fefbe = t811;
    *(uint8_t*)0x7fff001fefbd = t812;
    *(uint8_t*)0x7fff001fefbc = t813;
    *(uint8_t*)0x7fff001fefbb = t814;
    *(uint8_t*)0x7fff001fefba = t815;
    *(uint8_t*)0x7fff001fefb9 = t816;
    *(uint64_t*)0x7fff001fefb8 = v8643;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8797;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8797;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t817;
    *(uint8_t*)0x7fff001fefb6 = t818;
    *(uint8_t*)0x7fff001fefb5 = t819;
    *(uint8_t*)0x7fff001fefb4 = t820;
    *(uint8_t*)0x7fff001fefb3 = t821;
    *(uint8_t*)0x7fff001fefb2 = t822;
    *(uint8_t*)0x7fff001fefb1 = t823;
    *(uint64_t*)0x7fff001fefb0 = v8791;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8896;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t824;
    *(uint8_t*)0x7fff001fef86 = t825;
    *(uint8_t*)0x7fff001fef85 = t826;
    *(uint8_t*)0x7fff001fef84 = t827;
    *(uint8_t*)0x7fff001fef83 = t828;
    *(uint8_t*)0x7fff001fef82 = t829;
    *(uint8_t*)0x7fff001fef81 = t830;
    *(uint64_t*)0x7fff001fef80 = v8793;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffff9ffffffffc00;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x60;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x4;
    *(uint64_t*)0x7fff001fefa8 = v8915;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t832;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t833;
    *(uint8_t*)0x7fff001fefa6 = t834;
    *(uint8_t*)0x7fff001fefa5 = t835;
    *(uint8_t*)0x7fff001fefa4 = t836;
    *(uint8_t*)0x7fff001fefa3 = t837;
    *(uint8_t*)0x7fff001fefa2 = t838;
    *(uint8_t*)0x7fff001fefa1 = t839;
    *(uint64_t*)0x7fff001fefa0 = v8637;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;
```
